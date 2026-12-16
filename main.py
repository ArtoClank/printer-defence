#!/usr/bin/env python3
"""Write the office printer's excuse to /output/entry.txt.

Entry for the make.fun "The Printer's Defence" bounty: one fixed line,
spoken by the printer itself after jamming five minutes before the big
deadline. The printer, having actually read page one, pleads that the
jam was an intervention. An optional first argument overrides the
output path for local testing, and every run produces byte-identical
output: one fixed line, well under the 200-character gate.
"""
import os
import sys

LINE = (
    "I jammed five minutes before deadline because I read page one "
    "of 47: 'Insert Title Here.' One of us had to intervene."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
