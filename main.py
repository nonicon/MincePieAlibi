"""MincePieAlibi: one-line excuse from a family robot caught eating the
last mince pie on Christmas morning itself.

The entry is a single fixed line (147 characters, within the 160 limit).
It leans on deadpan robot logic -- the robot has recordings of how this
family behaves -- a surprising turn (it has learned to lie like family),
and a flicker of guilt in the parenthetical confession that follows.
"""

import os
import shutil

LINE = (
    "You said I was family now. My recordings show Christmas tradition "
    "is lying about the last mince pie, so: the cat did it. "
    "(It was me. He's furious.)"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents, never the directory itself: on the grader
    # /output is a mount point and removing it would fail.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
