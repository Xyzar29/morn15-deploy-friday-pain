#!/usr/bin/env python3
"""Write one funny line about deploying code on a Friday.

The make.fun gate reads /output/entry.txt and requires UTF-8 text of
1 to 140 characters, not only white space. MAKEFUN_OUTPUT_DIR, when
set, overrides the output directory (used for local verification).
"""

import os

LINE = (
    "Friday 4:47pm: 'tiny tweak' deployed. 2:13am: suited up, laptop "
    "balanced on a wedding-bathroom sink, rolling back prod to muffled DJ bass."
)


def main() -> None:
    # Guard the gate's cap in code so an edited line can never ship over it.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line must fit the 140-char gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
