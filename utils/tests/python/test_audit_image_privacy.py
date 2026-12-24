"""Exercise the image privacy audit with synthetic, non-public fixtures."""

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import ExifTags, Image, PngImagePlugin, TiffImagePlugin

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from utils.bin import audit_image_privacy as privacy


class ImagePrivacyAuditTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.image = Image.new("RGB", (16, 16))

    def test_selected_fields_only_and_no_source_changes(self):
        png = self.root / "art.PNG"
        text = PngImagePlugin.PngInfo()
        text.add_text("Author", "Private name")
        text.add_text("Comment", "Unrelated")
        self.image.save(png, pnginfo=text)
        jpeg = self.root / "photo.jpg"
        exif = Image.Exif()
        exif[ExifTags.IFD.GPSInfo] = {1: "N", 2: tuple(TiffImagePlugin.IFDRational(v) for v in (12, 0, 0))}
        exif[ExifTags.IFD.Exif] = {42033: "Private serial"}
        self.image.save(jpeg, exif=exif)
        self.image.save(self.root / "ordinary.webp")
        before = {path: path.read_bytes() for path in self.root.iterdir()}

        reports, errors, skipped, checked = privacy.audit(self.root, {})

        self.assertEqual(3, checked)
        self.assertEqual({}, errors)
        self.assertEqual([], skipped)
        self.assertEqual(["PNG author"], reports["art.PNG"]["fields"])
        self.assertEqual(["EXIF Camera Serial", "EXIF GPS"], reports["photo.jpg"]["fields"])
        self.assertEqual([], reports["ordinary.webp"]["fields"])
        self.assertEqual(before, {path: path.read_bytes() for path in self.root.iterdir()})
        self.assertNotIn("Private", str(reports))

    def test_reuses_unchanged_and_identical_content_and_drops_removed_paths(self):
        one, two = self.root / "one.png", self.root / "two.png"
        self.image.save(one)
        two.write_bytes(one.read_bytes())
        old, _, _, checked = privacy.audit(self.root, {})
        self.assertEqual(1, checked)
        with patch.object(privacy.os, "open", side_effect=AssertionError("unchanged images must not be reopened")):
            self.assertEqual((old, {}, [], 0), privacy.audit(self.root, old))
        two.rename(self.root / "renamed.png")
        os.utime(one, ns=(one.stat().st_atime_ns, one.stat().st_mtime_ns + 1_000_000))
        records, errors, skipped, checked = privacy.audit(self.root, old)
        self.assertEqual(0, checked)
        self.assertEqual({}, errors)
        self.assertEqual([], skipped)
        self.assertEqual({"one.png", "renamed.png"}, set(records))

    def test_changed_file_is_rechecked_even_if_mtime_is_preserved(self):
        path = self.root / "art.png"
        self.image.save(path)
        old, _, _, _ = privacy.audit(self.root, {})
        mtime = path.stat().st_mtime_ns
        tags = PngImagePlugin.PngInfo()
        tags.add_text("Creator", "Private name")
        replacement = self.root / "replacement.png"
        self.image.save(replacement, pnginfo=tags)
        os.utime(replacement, ns=(mtime, mtime))
        replacement.replace(path)
        records, errors, skipped, checked = privacy.audit(self.root, old)
        self.assertEqual(({}, 1), (errors, checked))
        self.assertEqual([], skipped)
        self.assertEqual(["PNG creator"], records["art.png"]["fields"])

    def test_invalid_images_and_symlinks_are_not_reported_as_clear(self):
        (self.root / "broken.jpg").write_text("broken")
        (self.root / "alias.png").symlink_to(self.root / "broken.jpg")
        (self.root / "out-of-scope.svg").write_text("<svg/>")
        reports, errors, skipped, checked = privacy.audit(self.root, {})
        self.assertEqual(({}, 0), (reports, checked))
        self.assertEqual({"broken.jpg"}, set(errors))
        self.assertEqual(["alias.png"], skipped)

    def test_cache_round_trip_and_invalid_cache_fallback(self):
        self.image.save(self.root / "photo.png")
        reports, _, _, _ = privacy.audit(self.root, {})
        cache = self.root / "ignored" / "cache.json"
        privacy.save_cache(cache, reports)
        self.assertEqual(reports, privacy.load_cache(cache))
        self.assertEqual([cache], list(cache.parent.iterdir()))
        cache.write_text("incomplete")
        self.assertEqual({}, privacy.load_cache(cache))


if __name__ == "__main__":
    unittest.main()

