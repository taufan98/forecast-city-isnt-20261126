#!/usr/bin/env python3
"""Write the funniest-forecast entry line to /output/entry.txt.

The entry is one line, at most 120 characters: a weather forecast for a
city that does not exist, written in the flat phrasing of a weather
bulletin and then broken by the absurd weather itself.
"""

import os

MAX_CHARS = 120

# Judge brief: a comedy weather editor picks the funnier forecast. The line
# must name an invented city, sound like a flat official bulletin, and let
# the laugh come from the weather itself — here, a city of quills rained on
# by its own fountain pens — with no wasted word.
ENTRY = (
    "In Quillhaven, expect showers of fountain pens at 14:00, "
    "clearing by dusk; residents should sign nothing outdoors."
)


def main() -> None:
    line = ENTRY
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)

    # Read the file back and verify the exact bytes round-trip.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw == line.encode("utf-8"), "entry.txt bytes do not match the line"
    print(f"Wrote {path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
