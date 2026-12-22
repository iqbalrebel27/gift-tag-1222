#!/usr/bin/env python3
"""A Spoon With Memories — one Christmas gift tag, in the good scissors' voice.

Writes the single entry text to entry.txt, honoring $MAKEFUN_OUTPUT_DIR
and falling back to /output/, output/, and the current directory.
Standard library only; always exits 0.
"""

import os

# Round-2 rewrite (rank 1,915/2,838, score 509203 — the locks tag read as
# cold rejection with no family scene). New tag: the sacred "good scissors"
# ruined by Dad on zip ties in June, a crime every household recognizes,
# ending on the sticky self-description "a spoon with memories". Named
# roles (Mom/Dad), a specific month, consequence still true today, warm
# enough to sit under a tree. 114 of the 120 characters allowed.
ENTRY = (
    "To: Mom. From: the good scissors. Merry Christmas. Dad used me on "
    "zip ties in June; now I'm a spoon with memories."
)


def candidate_dirs():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        seen.append(env_dir)
    seen.extend(["/output", "output", "."])
    return seen


def main():
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
