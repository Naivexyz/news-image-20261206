#!/usr/bin/env python3
"""Entry point for news-image-20261206.

Copies the pre-rendered front page (entry.png, 1024x1024, drawn by
render.py from the verified news of Sunday 6 December 2026) into the
grader's output directory. Standard library only, no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    # Only ever chmod the file we created ourselves, never the output
    # directory: in the grader sandbox /output is a root-owned mount
    # and chmod on it fails with EPERM. The copy is byte-identical to
    # the source on every run, so the two grader runs agree.
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
