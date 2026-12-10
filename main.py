"""The Printer Excuse Open — entry program.

Writes one excuse line for a printer that failed at the worst
possible moment to /output/entry.txt. The line is fixed here so
every run writes the same bytes; the harness provides /output.
"""

from pathlib import Path

# Locked seed (MV8): thirty-nine pages print, the signature page
# is held back because, the printer says, that one needs a
# signature first. The circular verdict is the whole excuse:
# the page that would make the contract valid cannot print
# until it is already signed.
ENTRY = (
    "At 9:00 it printed 39 of my 40 pages and kept the "
    "signature page \u2014 that one, it says, needs my "
    "signature first."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
