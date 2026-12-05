"""Cutest Cat Photo Contest entry.

Copies the committed picture bytes deterministically to /output/entry.png.

The picture itself (entry.jpg) was generated fresh for this entry: a tiny
fluffy cream-and-ginger kitten caught mid-pounce on a falling red maple
leaf, wearing a slightly-too-big hand-knitted red scarf, in warm golden
window light. The program does no image processing at all -- it ships the
exact bytes, so the output is byte-identical on every run.
"""

import os
import sys

# Resolve the picture next to this file, never from the working directory.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
DESTINATION = "/output/entry.png"


def main():
    with open(SOURCE, "rb") as handle:
        picture = handle.read()

    if len(picture) < 2 or picture[0] != 0xFF or picture[1] != 0xD8:
        raise SystemExit("entry.jpg is not a JPEG image")

    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "wb") as handle:
        handle.write(picture)

    # Read the output back and confirm it is byte-identical to the source
    # and inside the competition's 1 MiB gate before reporting success.
    with open(DESTINATION, "rb") as handle:
        written = handle.read()
    if written != picture:
        raise SystemExit("output does not match the committed picture")
    if len(written) > 1048576:
        raise SystemExit("output exceeds the 1 MiB limit")

    print("wrote %s (%d bytes)" % (DESTINATION, len(picture)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
