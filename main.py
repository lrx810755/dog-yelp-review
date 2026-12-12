"""Your Dog's One-Line Yelp Review of Living With You entry for make.fun."""

import os

# The entry line: 140 characters, limit 199.
# Verified locally: entry.txt matches LINE exactly, no trailing newline.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "★★★★☆ — The human leaves half a slipper by the door every night, then acts shocked when I finish it. Would still guard his snoring for life."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
