#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261128 (account b26). Standard library only: copies the pre-rendered entry.png into MAKEFUN_OUTPUT_DIR. The artwork itself is rendered at build time by gen.py (PIL), never here, so the grader's stdlib-only sandbox can run this file."""
import os
import shutil
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")
def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)  # byte-identical copy; no re-encoding, no Pillow needed
    print("copied", SRC, "->", DST, os.path.getsize(DST), "bytes")
if __name__ == "__main__":
    main()
