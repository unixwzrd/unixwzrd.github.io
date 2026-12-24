#!/usr/bin/env python3
"""Report selected privacy-sensitive fields in site images without changing them."""

import argparse
import hashlib
import json
import os
import stat
import tempfile
import warnings
from pathlib import Path

from PIL import ExifTags, Image, __version__ as PILLOW_VERSION


ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "utils/output/image-privacy.json"
CACHE_VERSION = [1, PILLOW_VERSION]
FORMATS = {".png": "PNG", ".jpg": "JPEG", ".jpeg": "JPEG", ".webp": "WEBP"}
IDENTITY_FIELDS = {
    315: "EXIF Artist",
    42032: "EXIF Camera Owner",
    42033: "EXIF Camera Serial",
    42037: "EXIF Lens Serial",
    40093: "EXIF XP Author",
}
PNG_FIELDS = {"artist", "author", "creator"}


def inspect_fields(handle, image_format):
    with warnings.catch_warnings(record=True) as notes:
        warnings.simplefilter("always")
        with Image.open(handle, formats=[image_format]) as image:
            exif = image.getexif()
            detail = exif.get_ifd(ExifTags.IFD.Exif)
            findings = {label for tag, label in IDENTITY_FIELDS.items() if exif.get(tag) or detail.get(tag)}
            if any(tag != 0 for tag in exif.get_ifd(ExifTags.IFD.GPSInfo)):
                findings.add("EXIF GPS")
            if image_format == "PNG":
                findings.update(f"PNG {key.casefold()}" for key, value in image.text.items()
                                if key.casefold() in PNG_FIELDS and value.strip())
    if notes:
        raise ValueError("Image parser warning")
    return sorted(findings)


def load_cache(path):
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("version") == CACHE_VERSION and isinstance(payload.get("files"), dict):
            return {name: item for name, item in payload["files"].items()
                    if isinstance(item, dict) and isinstance(item.get("stamp"), list)
                    and isinstance(item.get("digest"), str) and isinstance(item.get("fields"), list)}
    except (FileNotFoundError, ValueError, AttributeError):
        pass
    return {}


def save_cache(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as handle:
            temporary = Path(handle.name)
            json.dump({"version": CACHE_VERSION, "files": records}, handle, indent=2, sort_keys=True)
            handle.write("\n")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def file_stamp(info):
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns]


def audit(root, old):
    records, errors, skipped = {}, {}, []
    checked = 0
    by_digest = {(Path(name).suffix.lower(), item["digest"]): item["fields"] for name, item in old.items()}

    def record_walk_error(error):
        errors[Path(error.filename).relative_to(root).as_posix()] = type(error).__name__

    for folder, dirs, names in os.walk(root, onerror=record_walk_error):
        dirs[:] = sorted(name for name in dirs if not name.startswith(".") and name != "_site")
        for name in sorted(names):
            path = Path(folder, name)
            suffix = path.suffix.lower()
            if suffix not in FORMATS or name.startswith("."):
                continue
            relative = path.relative_to(root).as_posix()
            try:
                info = path.lstat()
                if not stat.S_ISREG(info.st_mode):
                    if stat.S_ISLNK(info.st_mode):
                        skipped.append(relative)
                    else:
                        errors[relative] = "Not a regular file"
                    continue
                stamp = file_stamp(info)
                previous = old.get(relative)
                if previous is not None and previous["stamp"] == stamp:
                    records[relative] = previous
                    continue
                with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as handle:
                    if file_stamp(os.fstat(handle.fileno())) != stamp:
                        raise OSError("Image changed during scan")
                    digest = hashlib.file_digest(handle, "sha256").hexdigest()
                    key = suffix, digest
                    if key in by_digest:
                        fields = by_digest[key]
                    else:
                        handle.seek(0)
                        fields = inspect_fields(handle, FORMATS[suffix])
                        checked += 1
                    if file_stamp(os.fstat(handle.fileno())) != stamp or file_stamp(path.lstat()) != stamp:
                        raise OSError("Image changed during scan")
                by_digest[key] = fields
                records[relative] = {"stamp": stamp, "digest": digest, "fields": fields}
            except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as error:
                errors[relative] = type(error).__name__
    return records, errors, skipped, checked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="also list files with none of the checked fields")
    parser.add_argument("--full", action="store_true", help="ignore results from previous runs")
    args = parser.parse_args()
    try:
        old = {} if args.full else load_cache(CACHE)
        records, errors, skipped, checked = audit(ROOT / "html", old)
        if args.full or records != old or not CACHE.exists():
            save_cache(CACHE, records)
    except OSError as error:
        parser.exit(1, f"Image privacy audit could not access its source or local cache: {error}\n")
    flagged = sum(bool(item["fields"]) for item in records.values())
    for name, item in sorted(records.items()):
        if item["fields"] or args.all:
            status = ", ".join(item["fields"]) or "none of the checked fields"
            print(f"{status}\t{('html/' + name)!r}")
    for name, problem in sorted(errors.items()):
        print(f"not checked ({problem})\t{('html/' + name)!r}")
    for name in sorted(skipped):
        print(f"symlink skipped\t{('html/' + name)!r}")
    print(f"{len(records)} images inventoried: {checked} parsed, {len(records) - checked} reused; "
          f"{flagged} with checked privacy fields, {len(records) - flagged} without; "
          f"{len(skipped)} symlinks skipped, {len(errors)} errors.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())

