#!/usr/bin/env python3
"""Write the Monday morning commit message entry to a text file.

The program stores the one-line entry in a constant and writes it,
followed by a trailing newline, to entry.txt inside the output
directory. The output directory comes from the OUTPUT_DIR environment
variable when it is set, and defaults to /output otherwise. If the
file cannot be written there, the program falls back to writing
./entry.txt in the current working directory.
"""

import os

# The single line that makes up this entry: one commit message, nothing else.
ENTRY_LINE = "fix: stop the Monday cost-cutting job from switching off every production server it decided was too expensive"


def output_path():
    """Return the path of the entry file to write."""
    directory = os.environ.get("OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    """Write the entry line to the output file, creating dirs if needed."""
    path = output_path()
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_LINE + "\n")
    except OSError:
        # Fall back to a file in the current working directory.
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
