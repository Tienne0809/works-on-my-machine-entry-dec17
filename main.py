#!/usr/bin/env python3
"""The one-line excuse for a README that says 'works on my machine'.

Writes the line to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable locally.
"""

import os

LINE = (
    'Because "works on my machine" is short for "works on the one '
    "machine holding my secret .env, three mystery global installs, "
    "and six months of tweaks I never wrote down — shipping it "
    'means shipping me."'
)

assert 1 <= len(LINE) <= 280, "entry must be 1 to 280 characters"
assert "\n" not in LINE, "entry must be one line"
assert LINE.strip(), "entry must not be only whitespace"


def main() -> None:
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except OSError:
            continue
        print(f"wrote {len(LINE)} chars to {target}")
        return
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
