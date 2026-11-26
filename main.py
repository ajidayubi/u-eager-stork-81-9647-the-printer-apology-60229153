"""The Printer Apology — one line from an office printer.

The program writes a single apology line to the output directory.
The line is fixed: no input, no randomness, no network, no time.
"""

import os

LINE = (
    "Sorry I jammed. The Wi-Fi got a name, the coffee machine got a name "
    "\u2014 six years in, I'm still just 'the printer'."
)

MAX_CHARS = 120


def _validate(line):
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError("line is %d chars, over the %d limit" % (len(line), MAX_CHARS))


def main():
    _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != LINE + "\n":
        raise ValueError("entry.txt did not round-trip")
    print(LINE)
    print("(%d chars)" % len(LINE))


if __name__ == "__main__":
    main()
