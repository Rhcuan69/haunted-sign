#!/usr/bin/env python3
"""Write the haunted server-room door sign to $OUTPUT_DIR/entry.txt.

Pure standard library. Deterministic: the same line every run.

The sign itself: a warning taped to the door. The joke is that the ghost
is load-bearing IT staff -- reboot the rack and nobody can log back in,
because the only one who still knows the root password is dead.
"""

import os

ENTRY = "DO NOT REBOOT RACK 4: the ghost inside is the only one who still knows the root password."

MAX_CHARS = 120


def validate_entry(text: str) -> None:
    """Enforce the bounty gate: 1-120 chars, a single non-blank line."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
