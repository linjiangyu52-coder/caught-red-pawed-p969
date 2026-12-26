#!/usr/bin/env python3
"""His Place Card Said GOOD BOY.

Entry for make.fun's Caught Red-Pawed: The Guilty Dog Christmas
Picture Contest. The picture ships beside this program as dog.jpg:
a golden retriever who reserved his own seat at Christmas dinner,
place card and all, and is now doing his best innocent face over
the wreckage. Running the program writes the picture to
/output/entry.png, where the competition's gate scorer reads one
PNG or JPEG of at most 1024 by 1024 pixels and 1 MiB.
"""

import os
import sys

TITLE = "His Place Card Said GOOD BOY"
SOURCE_NAME = "dog.jpg"
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
JPEG_SOI = b"\xff\xd8"  # start-of-image marker
JPEG_EOI = b"\xff\xd9"  # end-of-image marker


def source_path():
    """The picture sits in the same folder as this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def output_path():
    """Prefer the grader's /output, fall back to the working folder."""
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "entry.png")


def read_picture(path):
    """Read the picture and refuse anything the gate would refuse."""
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(JPEG_SOI) or not data.endswith(JPEG_EOI):
        raise ValueError(f"{path} is not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB cap")
    return data


def main():
    source = source_path()
    if not os.path.isfile(source):
        print(f"missing picture: {source}", file=sys.stderr)
        return 1
    try:
        picture = read_picture(source)
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 1
    destination = output_path()
    with open(destination, "wb") as handle:
        handle.write(picture)
    print(f"{TITLE}: wrote {destination} ({len(picture)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
