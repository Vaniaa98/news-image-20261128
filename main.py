#!/usr/bin/env python3
"""news-image-20261128 v1 — entry program (standard library only).

Copies the pre-rendered broadsheet image stored in this repository
(entry.png) to /output/entry.png, then verifies the copy is complete
and within the 1 MiB size limit. No rendering happens at grade time:
the image was drawn locally by the build session and is shipped as a
file, so this program needs nothing beyond the standard library.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

# Entry-size ceiling from the bounty rules: PNG/JPEG at most 1 MiB.
MAX_BYTES = 1_048_576


def verify_output(src, dst):
    """Check the copied entry is complete and within the size limit.

    Exits non-zero with a clear message instead of silently leaving a
    truncated or oversized file for the grader to reject.
    """
    if not os.path.exists(dst):
        raise SystemExit("error: output file missing after copy: %s" % dst)
    expected = os.path.getsize(src)
    actual = os.path.getsize(dst)
    if actual != expected:
        raise SystemExit(
            "error: output size %d != source size %d (copy truncated?)"
            % (actual, expected)
        )
    if actual > MAX_BYTES:
        raise SystemExit(
            "error: output size %d exceeds the 1 MiB limit (%d)"
            % (actual, MAX_BYTES)
        )


def main():
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join("/output", "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, dst)
    verify_output(src, dst)


if __name__ == "__main__":
    main()
