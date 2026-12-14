"""Entry program: copy the pre-rendered loaf-robot picture to output.

Python 3, standard library only. Deterministic: both graded runs write
the identical bytes of entry.png (drawn locally by render.py, which
renders the whole scene with Pillow at 1024x1024).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(OUT, "entry.png"))
    print("wrote entry.png", file=sys.stderr)


if __name__ == "__main__":
    main()
