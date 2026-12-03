#!/usr/bin/env python3
"""make.fun news-image-20261203 entry (Python 3.13, standard library only).

The image beside this file, entry.png, sums up the world news of
Thursday 3 December 2026 in one page: a tanker blows up on a mine in the
Strait of Hormuz, Russian strikes kill 25 across Ukraine, Nepal declares
nearly 4,000 flood missing dead, Eisenkot moves to unseat Netanyahu,
Nvidia's Huang faces the Senate, the Epstein files bill passes, and a
migrant boat sinks off Mauritania. This program copies it to the output
directory, exactly like the kit's starter: outside the grader's
container, MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BYTES = 1_048_576  # competition cap: image at most 1 MiB


def check_png(path: Path) -> None:
    """Fail loudly if the shipped image breaks the competition's limits."""
    data = path.read_bytes()
    assert len(data) <= MAX_BYTES, f"entry.png is {len(data)} bytes, over 1 MiB"
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"


def main() -> None:
    check_png(HERE / "entry.png")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # copyfile is byte-for-byte, so two runs write identical bytes.
    shutil.copyfile(HERE / "entry.png", out / "entry.png")


if __name__ == "__main__":
    main()
