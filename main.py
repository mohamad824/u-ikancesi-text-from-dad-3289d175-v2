"""Text from Dad: one line, fired back, no wasted words."""

import os
import sys

LINE = (
    "Your sister mentioned the tattoo. Send a photo — if I'm going to be "
    "disappointed, I want to be disappointed accurately."
)
OUTPUT = "/output/entry.txt"
LIMIT = 160


def main() -> int:
    if "\n" in LINE or not LINE.strip():
        print("line must be a single non-empty line", file=sys.stderr)
        return 1
    if len(LINE) > LIMIT:
        print(f"line is {len(LINE)} chars, limit {LIMIT}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {OUTPUT} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
