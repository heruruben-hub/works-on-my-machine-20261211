#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes a single excuse line (<= 200 characters) to the output file.
"""

LINE = (
    "It works on my machine: at 02:47 with DEBUG=true it passed while "
    "my cat supervised; in prod, no cat, no DEBUG, and suddenly the "
    "cache is from 2019."
)


def main(argv=None):
    import os
    import sys

    args = list(sys.argv[1:] if argv is None else argv)
    target = args[0] if args else "/output/entry.txt"
    try:
        parent = os.path.dirname(os.path.abspath(target))
        os.makedirs(parent, exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Safe fallback: never crash the entry run; emit the line instead.
        try:
            with open("entry.txt", "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
