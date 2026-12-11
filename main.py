#!/usr/bin/env python3
"""3 A.M. Chive-Rope Cake Heist Past the Sleepy Milk Guard.

One-image entry for the make.fun bounty "One Image: The Fridge at 3 A.M.".
The scene: two panicked broccoli hold a chive rope from the top shelf while
a masked carrot dangles upside down in the fridge bulb's beam, spooning pink
frosting off a cherry birthday cake right behind a sleepy milk carton guard
whose flashlight points the wrong way.

The artwork ships beside this program as artwork.jpg (1024x1024 JPEG).
Running the program validates the image bytes and writes them, unchanged,
to entry.png in the output directory ($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import stat
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "artwork.jpg"
MAX_BYTES = 1_048_576  # 1 MiB gate; artwork is 1024x1024, inside the 1024px cap


def read_artwork() -> bytes:
    data = ARTWORK.read_bytes()
    if not data:
        raise ValueError("artwork.jpg is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"artwork.jpg is {len(data)} bytes, over the 1 MiB gate")
    is_jpeg = data[:3] == b"\xff\xd8\xff" and data[-2:] == b"\xff\xd9"
    is_png = data[:8] == b"\x89PNG\r\n\x1a\n"
    if not (is_jpeg or is_png):
        raise ValueError("artwork.jpg is neither a whole JPEG nor a PNG")
    return data


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.png"


def main() -> int:
    data = read_artwork()
    target = output_path()
    target.write_bytes(data)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
