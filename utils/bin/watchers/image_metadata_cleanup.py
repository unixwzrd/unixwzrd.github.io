#!/usr/bin/env python3
"""
Strip image metadata when a site image is created or modified.

Runs cleanup_site_images.py for the single changed file so new assets are
cleaned without waiting for a full-tree pass.
"""

import os
import subprocess
import sys
from pathlib import Path

FORMATS = {".png", ".jpg", ".jpeg", ".webp"}


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit(0)
    file_path = Path(sys.argv[1])
    event_type = sys.argv[2]
    if event_type == "deleted":
        return
    if file_path.suffix.lower() not in FORMATS:
        return
    root = Path(os.getcwd())
    try:
        file_path.resolve().relative_to((root / "html").resolve())
    except ValueError:
        return
    script = root / "utils/bin/cleanup_site_images.py"
    result = subprocess.run(
        [sys.executable, str(script), "--restage", str(file_path)],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "cleanup failed").strip()
        print(detail.splitlines()[-1] if detail else "image metadata cleanup failed")
        sys.exit(result.returncode)
    if result.stdout.strip():
        print(result.stdout.strip())


if __name__ == "__main__":
    main()

