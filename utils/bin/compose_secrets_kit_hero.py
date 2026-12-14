#!/usr/bin/env python3
"""Composite original Secrets Kit artwork into a separate hero PNG."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[2]
BANNER = ROOT / "html/assets/images/projects/Secrets-Kit-Banner.png"
BANNER_SIZE = (1536, 1024)
BANNER_CROP = (124, 108, 1468, 780)


def placement(size):
    width, height = size
    scale = min(width / 1672, height / 941)
    frame_width, frame_height = round(408 * scale), round(176 * scale)
    padding = max(1, round(4 * scale))
    if min(frame_width, frame_height) <= 2 * padding:
        raise ValueError("Hero is too small for the branding frame.")
    left = round(width - (40 + 408) * scale)
    top = round(height - (32 + 176) * scale)
    return (left, top, left + frame_width, top + frame_height), padding, max(1, round(2 * scale))


def compose(input_path, output_path, banner_path=BANNER):
    input_path, output_path, banner_path = map(Path, (input_path, output_path, banner_path))
    for original in (input_path, banner_path):
        if output_path.resolve() == original.resolve() or (
            output_path.exists() and output_path.samefile(original)
        ):
            raise ValueError("Use a separate output path to preserve the input hero and original banner.")

    with Image.open(input_path) as source:
        hero = source.convert("RGBA")
    with Image.open(banner_path) as original:
        if original.size != BANNER_SIZE:
            raise ValueError("The original Secrets Kit banner dimensions changed; review the crop before compositing.")
        badge = original.crop(BANNER_CROP).convert("RGBA")

    frame, padding, border = placement(hero.size)
    left, top, right, bottom = frame
    fit = min((right - left - 2 * padding) / badge.width, (bottom - top - 2 * padding) / badge.height)
    badge = badge.resize((max(1, round(badge.width * fit)), max(1, round(badge.height * fit))), Image.Resampling.LANCZOS)
    artwork = (left + (right - left - badge.width) // 2, top + (bottom - top - badge.height) // 2)

    # Replace only the reserved corner; keep the original scene and canvas intact.
    ImageDraw.Draw(hero).rectangle((left, top, right - 1, bottom - 1), fill="black", outline="white", width=border)
    hero.alpha_composite(badge, artwork)
    hero.save(output_path, format="PNG")
    return hero.size, frame


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_hero", type=Path)
    parser.add_argument("output_png", type=Path)
    args = parser.parse_args()
    try:
        size, frame = compose(args.input_hero, args.output_png)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Saved {size[0]}x{size[1]} hero: {args.output_png}")
    print(f"Original artwork crop: 1344x672 (2:1), aspect-fit without stretching. Frame: {frame}")


if __name__ == "__main__":
    main()

