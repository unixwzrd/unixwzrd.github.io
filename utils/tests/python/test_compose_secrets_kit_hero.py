"""Deterministic branding geometry and original-artwork preservation."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from utils.bin.compose_secrets_kit_hero import BANNER, BANNER_CROP, compose, placement


class HeroCompositorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="hero-compositor-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.input = self.root / "input.png"
        self.output = self.root / "output.png"
        Image.new("RGB", (1672, 941), (30, 60, 90)).save(self.input)

    def test_reference_geometry_and_original_artwork(self):
        before = self.input.read_bytes(), BANNER.read_bytes()
        self.assertEqual(((1224, 733, 1632, 909), 4, 2), placement((1672, 941)))
        compose(self.input, self.output)
        with Image.open(self.output) as output, Image.open(BANNER) as original:
            self.assertEqual((1672, 941), output.size)
            badge = original.crop(BANNER_CROP).convert("RGBA").resize((336, 168), Image.Resampling.LANCZOS)
            self.assertEqual(badge.tobytes(), output.crop((1260, 737, 1596, 905)).tobytes())
            self.assertEqual((255, 255, 255, 255), output.getpixel((1224, 733)))
            self.assertEqual((0, 0, 0, 255), output.getpixel((1230, 740)))
        self.assertEqual(before, (self.input.read_bytes(), BANNER.read_bytes()))

    def test_only_reserved_corner_pixels_change(self):
        compose(self.input, self.output)
        with Image.open(self.input) as original, Image.open(self.output) as output:
            difference = ImageChops.difference(original.convert("RGB"), output.convert("RGB"))
            self.assertEqual((1224, 733, 1632, 909), difference.getbbox())

    def test_uniform_scaling_and_bottom_right_anchor(self):
        for size in ((3344, 1882), (836, 471), (1000, 1000)):
            with self.subTest(size=size):
                Image.new("RGB", size, (30, 60, 90)).save(self.input)
                compose(self.input, self.output)
                frame, _, _ = placement(size)
                scale = min(size[0] / 1672, size[1] / 941)
                self.assertAlmostEqual(40 * scale, size[0] - frame[2], delta=1)
                self.assertAlmostEqual(32 * scale, size[1] - frame[3], delta=1)
                with Image.open(self.output) as output:
                    self.assertEqual(size, output.size)

    def test_rejects_overwriting_originals_and_their_aliases(self):
        before = self.input.read_bytes()
        alias = self.root / "alias.png"
        alias.symlink_to(self.input)
        hardlink = self.root / "hardlink.png"
        hardlink.hardlink_to(self.input)
        for output in (self.input, alias, hardlink, BANNER):
            with self.subTest(output=output), self.assertRaisesRegex(ValueError, "separate output"):
                compose(self.input, output)
        self.assertEqual(before, self.input.read_bytes())

    def test_rejects_changed_banner_dimensions_without_writing(self):
        banner = self.root / "wrong-banner.png"
        Image.new("RGB", (100, 100)).save(banner)
        with self.assertRaisesRegex(ValueError, "dimensions changed"):
            compose(self.input, self.output, banner)
        self.assertFalse(self.output.exists())

    def test_rejects_tiny_canvas_without_writing(self):
        Image.new("RGB", (1, 1)).save(self.input)
        with self.assertRaisesRegex(ValueError, "too small"):
            compose(self.input, self.output)
        self.assertFalse(self.output.exists())

    def test_cli_uses_the_repository_banner_and_a_separate_output(self):
        result = subprocess.run([sys.executable, str(ROOT / "utils/bin/compose_secrets_kit_hero.py"), str(self.input), str(self.output)], capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("Saved 1672x941 hero", result.stdout)
        self.assertTrue(self.output.exists())


if __name__ == "__main__":
    unittest.main()

