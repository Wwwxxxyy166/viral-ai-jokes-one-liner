"""Entry for make.fun bounty "Viral AI One-Line Jokes".

Writes the one-line entry to /output/entry.txt.
No network, no input files, no environment secrets: fully deterministic.
"""

import os

LINE = "I asked an AI to write me a joke, and now it won't stop explaining why it's funny."


def main() -> None:
    # The grader provides /output, but creating it if missing keeps the
    # program runnable anywhere without changing its output.
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line: no trailing newline, so the file holds (verified deterministic)
    # precisely the 82 characters of the entry and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
