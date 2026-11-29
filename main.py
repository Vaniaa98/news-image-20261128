#!/usr/bin/env python3
"""news-image-20261128 v1 — entry program (standard library only).

Copies the pre-rendered broadsheet image stored in this repository
(entry.png) to /output/entry.png. No rendering happens at grade time:
the image was drawn locally by the build session and is shipped as a
file, so this program needs nothing beyond the standard library.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, os.path.join("/output", "entry.png"))


if __name__ == "__main__":
    main()
