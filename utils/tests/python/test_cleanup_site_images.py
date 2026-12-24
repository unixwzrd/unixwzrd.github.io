"""Tests for incremental site image metadata cleanup."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from utils.bin import cleanup_site_images as images


class CleanupSiteImagesTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.html = self.root / "html"
        self.html.mkdir()
        self.cache = self.root / "cache.json"
        self.image = self.html / "sample.png"
        Image.new("RGB", (8, 8), color="red").save(self.image)

    def _stamp(self, path: Path) -> list[int]:
        return images.file_stamp(path.lstat())

    def test_cache_reuse_skips_cleanup_subprocess(self):
        old = {
            "sample.png": {
                "stamp": self._stamp(self.image),
                "digest": images.digest_file(self.image),
                "stripped": True,
            }
        }
        with mock.patch.object(images, "HTML", self.html), mock.patch.object(
            images, "cleanup_one", side_effect=AssertionError("should not run")
        ):
            records, errors, counts = images.process(self.root, old, [self.image], restage=False)
        self.assertEqual({}, errors)
        self.assertEqual(1, counts["reused"])
        self.assertEqual(0, counts["processed"])
        self.assertEqual(old, records)

    def test_git_changed_limits_targets(self):
        second = self.html / "other.jpg"
        Image.new("RGB", (4, 4)).save(second)

        def fake_git(cmd, cwd, capture_output, text, check):
            if "--cached" in cmd:
                return subprocess.CompletedProcess(cmd, 0, "", "")
            return subprocess.CompletedProcess(cmd, 0, "html/other.jpg\n", "")

        with mock.patch.object(images, "HTML", self.html), mock.patch.object(
            images.subprocess, "run", side_effect=fake_git
        ):
            found = images.git_changed_images(self.root)
        self.assertEqual([second.resolve()], found)

    def test_cleanup_one_replaces_when_output_differs(self):
        before = self.image.read_bytes()

        def fake_run(cmd, **kwargs):
            if cmd[0] != "cleanup-text":
                return subprocess.CompletedProcess(cmd, 0, "", "")
            out_path = Path(cmd[cmd.index("-o") + 1])
            out_path.write_bytes(b"DIFFERENT")
            return subprocess.CompletedProcess(cmd, 0, "", "")

        with mock.patch.object(images, "should_skip_git", return_value=None), mock.patch.object(
            images.subprocess, "run", side_effect=fake_run
        ):
            status, detail = images.cleanup_one(self.image, self.root, restage=False)
        self.assertEqual("cleaned", status)
        self.assertIsNone(detail)
        self.assertNotEqual(before, self.image.read_bytes())


if __name__ == "__main__":
    unittest.main()

