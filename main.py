#!/usr/bin/env python3
"""Copy the Copper Vale entry image to the output directory (stdlib only)."""
import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)  # byte-identical on every run

if __name__ == "__main__":
    main()
