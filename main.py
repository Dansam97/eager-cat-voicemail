"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, recorded by a cat, to /output/entry.txt.
Gate: UTF-8 text of 1 to 120 characters, not only white space.
"""

import os

ENTRY = "You've reached Mittens. I'm asleep on your clean laundry. Leave a message after the beep \u2014 or just open the food."


def main() -> None:
    # Enforce the competition gate before writing: 1-120 chars, not
    # only white space, so a bad edit can never produce an invalid entry.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, gate is 1-120"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
