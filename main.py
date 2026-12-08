"""Entry for the make.fun bounty "Viral AI One-Line Jokes".

The program below writes one approved joke line to /output/entry.txt.
Standard library only, deterministic, and it never touches the network.
"""

from pathlib import Path

LINE = "I asked an AI to write me a joke, and now it won't stop explaining why it's funny."

DESTINATION = Path("/output/entry.txt")


def main():
    # Create /output first so the write never fails on a fresh machine.
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    # Exactly the line and nothing else — no trailing newline at the end.
    DESTINATION.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
