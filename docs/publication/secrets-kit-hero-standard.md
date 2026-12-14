# Secrets Kit Hero Branding

Use the actual `html/assets/images/projects/Secrets-Kit-Banner.png` artwork for the lower-right inset. Do not regenerate, approximate, or redraw the badge with an image model. In particular, do not substitute colored lines or a new terminal/key wordmark for the original artwork. Generate the article illustration separately and reserve the bottom-right area for compositing.

## Geometry

The reference hero canvas is 1672 x 941 pixels, approximately 16:9. Keep the supplied hero's canvas size unchanged.

The original banner is 1536 x 1024 pixels. Trim its empty surround with the rectangle `x=124, y=108, width=1344, height=672`, using top-left source coordinates. This produces a 2:1 artwork crop without stretching or cutting the lettering, padlock, keys, or terminal. The terminal lettering belongs to the original brand artwork; never invent a real or simulated credential for the article scene.

On the reference hero, use a black 408 x 176 pixel frame, a 2 pixel white border, a 40 pixel right margin, and a 32 pixel bottom margin. In top-left coordinates the frame begins at `(1224, 733)`. Aspect-fit the artwork into the frame with a minimum 4 pixel inner margin. The artwork itself is 336 x 168 pixels at `(1260, 737)`; its proportions remain 2:1. The black side padding is intentional, not an instruction to stretch the image to fill the frame.

For another canvas size, scale these dimensions and margins uniformly by `min(width / 1672, height / 941)` and keep the frame bottom-right anchored. Reserve this entire frame area when composing the main scene. Do not cover the headline, objects, or article labels with the inset.

## Compositing

Use the deterministic Python/Pillow compositor, which reads the original banner and does not call an image-generation API. Pillow is included in the website's `requirements.txt`; use the normal website Python environment. No Swift toolchain or macOS-specific frameworks are required:

```bash
python utils/bin/compose_secrets_kit_hero.py input-hero.png output-hero.png
```

The input and output must be different files. Preserve the original hero until the new version is reviewed, then replace only the intended asset. This compositor is for a clean, reserved corner or for replacing an existing generated inset wholly contained by the frame; it does not remove graphics outside that rectangle. Check those boundaries before applying it to a different hero.

Verify the result at full resolution and in the real post at desktop and phone widths. Keep the original branding image unchanged, and retain the image-generation prompt separately from the compositing specifications. The article text and publication state are not changed by an image revision.


