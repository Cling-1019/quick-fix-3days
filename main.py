"""quick-fix-3days: writes the entry line to entry.txt and echoes it."""

import os

LINE = (
    'Quick fix shipped (day three): the one-line patch now has its own config '
    'file, a migration, and strong opinions and a fan club. The bug is gone. So is the '
    'original feature, but honestly it looks happier this way.'
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
