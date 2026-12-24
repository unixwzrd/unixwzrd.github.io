#!/usr/bin/env python3
"""Strip non-rendering image metadata locally via cleanup-text (incremental cache)."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import stat
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "html"


def html_relative(path: Path) -> str:
    return path.resolve().relative_to(HTML.resolve()).as_posix()


CACHE = ROOT / "utils/output/image-metadata-cleanup.json"
STAGING_DIR = ROOT / "utils/output/.image-cleanup-staging"
CACHE_VERSION = 1
FORMATS = {".png", ".jpg", ".jpeg", ".webp"}
CLEANUP_FLAGS = ("--strip-metadata", "--strip-provenance", "--force")


def file_stamp(info: os.stat_result) -> list[int]:
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns]


def load_cache(path: Path) -> dict[str, dict]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("version") != CACHE_VERSION or not isinstance(payload.get("files"), dict):
            return {}
        records: dict[str, dict] = {}
        for name, item in payload["files"].items():
            if not isinstance(item, dict):
                continue
            stamp = item.get("stamp")
            digest = item.get("digest")
            if isinstance(stamp, list) and isinstance(digest, str):
                records[name] = item
        return records
    except (FileNotFoundError, ValueError, OSError):
        return {}


def save_cache(path: Path, records: dict[str, dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            "w", dir=path.parent, encoding="utf-8", delete=False
        ) as handle:
            temporary = Path(handle.name)
            json.dump({"version": CACHE_VERSION, "files": records}, handle, indent=2, sort_keys=True)
            handle.write("\n")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def is_site_image(path: Path) -> bool:
    return path.suffix.lower() in FORMATS and not path.name.startswith(".")


def git_changed_images(root: Path) -> list[Path]:
    names: set[str] = set()
    for args in (["git", "diff", "--name-only", "--cached"], ["git", "diff", "--name-only"]):
        try:
            output = subprocess.run(args, cwd=root, capture_output=True, text=True, check=False)
        except OSError:
            continue
        if output.returncode != 0:
            continue
        names.update(line for line in output.stdout.splitlines() if line.strip())
    paths: list[Path] = []
    for name in sorted(names):
        path = (root / name).resolve()
        try:
            html_relative(path)
        except ValueError:
            continue
        if path.is_file() and is_site_image(path):
            paths.append(path)
    return paths


def should_skip_git(path: Path, root: Path) -> str | None:
    relative = path.relative_to(root).as_posix()
    try:
        if subprocess.run(
            ["git", "diff", "--cached", "--name-status", "--", relative],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        ).stdout.startswith("D"):
            return "staged for deletion"
    except OSError:
        pass
    try:
        if subprocess.run(
            ["git", "check-ignore", "-q", relative],
            cwd=root,
            capture_output=True,
            check=False,
        ).returncode == 0:
            return "ignored by git"
    except OSError:
        pass
    return None


def maybe_git_add(path: Path, root: Path) -> None:
    relative = path.relative_to(root).as_posix()
    try:
        staged = subprocess.run(
            ["git", "diff", "--cached", "--name-only", "--", relative],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        if staged.returncode == 0 and relative in staged.stdout.splitlines():
            subprocess.run(["git", "add", "--", relative], cwd=root, check=False)
    except OSError:
        pass


def digest_file(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def cleanup_one(path: Path, root: Path, *, restage: bool) -> tuple[str, str | None]:
    skip = should_skip_git(path, root)
    if skip:
        return "skipped", skip
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode):
        if stat.S_ISLNK(info.st_mode):
            return "skipped", "symlink"
        return "error", "not a regular file"
    mode = info.st_mode
    temporary: Path | None = None
    try:
        STAGING_DIR.mkdir(parents=True, exist_ok=True)
        descriptor, temporary_name = tempfile.mkstemp(
            suffix=path.suffix, dir=STAGING_DIR
        )
        os.close(descriptor)
        temporary = Path(temporary_name)
        temporary.unlink()
        result = subprocess.run(
            ["cleanup-text", *CLEANUP_FLAGS, "-o", str(temporary), str(path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            detail = (result.stderr or result.stdout).strip()
            if not detail:
                detail = f"cleanup-text exited {result.returncode}"
            return "error", detail.replace("[x] ", "", 1).splitlines()[0]
        if not temporary.is_file() or temporary.stat().st_size == 0:
            return "error", "cleanup-text produced no output"
        if path.read_bytes() == temporary.read_bytes():
            temporary.unlink(missing_ok=True)
            return "unchanged", None
        os.replace(temporary, path)
        temporary = None
        os.chmod(path, mode)
        if restage:
            maybe_git_add(path, root)
        return "cleaned", None
    except OSError as error:
        return "error", type(error).__name__
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def inventory_paths(
    root: Path,
    *,
    paths: list[Path] | None,
    git_changed: bool,
) -> list[Path]:
    if paths:
        resolved: list[Path] = []
        for item in paths:
            path = item if item.is_absolute() else root / item
            if not path.is_file():
                continue
            path = path.resolve()
            try:
                html_relative(path)
            except ValueError:
                continue
            if is_site_image(path):
                resolved.append(path)
        return sorted(set(resolved))
    if git_changed:
        return git_changed_images(root)
    collected: list[Path] = []
    for folder, dirs, names in os.walk(HTML):
        dirs[:] = sorted(
            name for name in dirs if not name.startswith(".") and name != "_site"
        )
        for name in sorted(names):
            path = Path(folder, name)
            if is_site_image(path):
                collected.append(path)
    return collected


def process(
    root: Path,
    old: dict[str, dict],
    targets: list[Path],
    *,
    restage: bool,
) -> tuple[dict[str, dict], dict[str, str], dict[str, int]]:
    records = dict(old)
    errors: dict[str, str] = {}
    counts = {"cleaned": 0, "unchanged": 0, "skipped": 0, "reused": 0, "processed": 0}
    for path in targets:
        relative = html_relative(path)
        try:
            info = path.lstat()
            if not stat.S_ISREG(info.st_mode):
                if stat.S_ISLNK(info.st_mode):
                    counts["skipped"] += 1
                    records.pop(relative, None)
                else:
                    errors[relative] = "Not a regular file"
                continue
            stamp = file_stamp(info)
            previous = old.get(relative)
            if previous is not None and previous.get("stamp") == stamp:
                records[relative] = previous
                counts["reused"] += 1
                continue
            counts["processed"] += 1
            status, detail = cleanup_one(path, root, restage=restage)
            if status == "error":
                errors[relative] = detail or "error"
                continue
            if status == "skipped":
                counts["skipped"] += 1
                records.pop(relative, None)
                continue
            if status == "unchanged":
                counts["unchanged"] += 1
            else:
                counts["cleaned"] += 1
            info = path.lstat()
            records[relative] = {
                "stamp": file_stamp(info),
                "digest": digest_file(path),
                "stripped": True,
            }
        except OSError as error:
            errors[relative] = type(error).__name__
    return records, errors, counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--git-changed",
        action="store_true",
        help="only images under html/ that differ in the git worktree or index",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="ignore the local stamp cache and re-run cleanup-text where needed",
    )
    parser.add_argument(
        "--restage",
        action="store_true",
        help="git add images that were already staged when they are rewritten",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="explicit image paths (optional); limits work to these files",
    )
    args = parser.parse_args()

    if shutil.which("cleanup-text") is None:
        parser.exit(2, "cleanup-text is not on PATH; activate the website Python environment.\n")

    try:
        old = {} if args.full else load_cache(CACHE)
        targets = inventory_paths(
            ROOT,
            paths=[Path(p) for p in args.paths] if args.paths else None,
            git_changed=args.git_changed and not args.paths,
        )
        full_scan = not args.git_changed and not args.paths
        records, errors, counts = process(
            ROOT,
            {} if args.full else old,
            targets,
            restage=args.restage,
        )
        if full_scan:
            # Prune cache entries for deleted images after a tree walk.
            present = {html_relative(p) for p in targets}
            for name in list(records):
                if name not in present:
                    del records[name]
        if args.full or records != old or not CACHE.exists():
            save_cache(CACHE, records)
    except OSError as error:
        parser.exit(1, f"Image metadata cleanup could not access source or cache: {error}\n")

    print(
        f"{len(targets)} image(s) considered: {counts['reused']} reused from cache, "
        f"{counts['processed']} processed, {counts['cleaned']} rewritten, "
        f"{counts['unchanged']} already clean, {counts['skipped']} skipped, "
        f"{len(errors)} error(s)."
    )
    for name, problem in sorted(errors.items()):
        print(f"error ({problem})\t{('html/' + name)!r}")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())


