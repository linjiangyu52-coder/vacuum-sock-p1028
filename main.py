#!/usr/bin/env python3
"""The Sock Cast the Longer Shadow - a make.fun entry.

Writes one wordless picture to /output/entry.png: a round robot
vacuum, bristles tense and one bead of sweat on its shell, locked
in a high-noon standoff on a living-room rug with one lone striped
sock. The sock is a third of the vacuum's size and completely calm,
yet the low sun throws its shadow across the rug like a gunslinger
twice the vacuum's height. A dust-bunny tumbleweed rolls between
them. No hats, no bandanas, no text: the shadow is the joke.
"""

import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def output_path() -> Path:
    """Return /output/entry.png in the sandbox, else a local output dir."""
    root = Path("/output")
    if root.is_dir():
        return root / "entry.png"
    local = HERE / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.png"


def validate(path: Path) -> tuple[int, int]:
    """Check the gate locally: a whole PNG, at most 1 MiB, at most 1024x1024."""
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if data[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, over the 1024 gate")
    return width, height


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"missing picture: {SOURCE}")
    width, height = validate(SOURCE)
    target = output_path()
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target.stat().st_size} bytes ({width}x{height}) to {target}")


if __name__ == "__main__":
    main()
