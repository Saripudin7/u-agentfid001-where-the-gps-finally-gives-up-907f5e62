"""Write one original GPS-gives-up one-liner to entry.txt.

The line is what a navigation device says out loud at the moment it
finally gives up on the driver: flat, faintly passive-aggressive, and
blaming the person holding it -- no stock "recalculating" or signal-loss
phrasing. Output goes to $MAKEFUN_OUTPUT/entry.txt (default /output).
Python standard library only, no network access, deterministic output.
"""

import os

ENTRY = "You ignored me eleven times. Enjoy the lake."


def main() -> None:
    # Gate guard: the entry must be 1-200 characters, a single line,
    # and not only whitespace, or the scorer rejects it.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-200")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT")
    if not out_dir:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Round-trip check: what was written must be exactly the entry,
    # so the two grader runs stay byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
