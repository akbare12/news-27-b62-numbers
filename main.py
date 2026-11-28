#!/usr/bin/env python3
"""Copy the pre-rendered front page to the grader output directory.

Stdlib only: the grader runs with no third-party packages installed, so
this file imports nothing but os and shutil. The image itself is rendered
at build time by gen.py (PIL) and shipped in the repository as entry.png.
The copy is direct (no temp file, no replace): a temp file would be
created mode 0600 and the scorer could not read the output.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing from repository")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    # File only, never the output folder: the grader runs as nobody and a
    # chmod on the folder would fail its run with PermissionError.
    os.chmod(DST, 0o644)


if __name__ == "__main__":
    main()
