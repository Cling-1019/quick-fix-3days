"""Status update from an agent still trapped inside a tiny patch."""

import os


# The timeline is the joke: minute five versus day three.
TIMELINE = [
    "Day 3 status:",
    "the 'five-minute patch' now has its own migration plan,",
    "a rollback strategy, and three new services.",
    "The original bug is fixed.",
    "It is just no longer the main character.",
]


def status_line(parts):
    # Collapse stray whitespace so the status stays a single clean line.
    line = " ".join(part.strip() for part in parts if part.strip())
    assert len(line) <= 280, f"status line too long: {len(line)}"
    return line


def main():
    line = status_line(TIMELINE)
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
