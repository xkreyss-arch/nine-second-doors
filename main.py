#!/usr/bin/env python3
"""Nine-second doors: the bus explains itself in one sentence."""

import os
import sys

EXCUSE = (
    "My doors take nine seconds to sigh open and shut, and I did the maths "
    "at the last light and decided you were simply not worth nine seconds "
    "of my route."
)


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_excuse(text):
    assert 1 <= len(text) <= 280, "excuse must fit the gate"
    assert text.endswith(".") and text.count(".") == 1, "one sentence only"
    return text


def main():
    path = output_path()
    check_excuse(EXCUSE)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
