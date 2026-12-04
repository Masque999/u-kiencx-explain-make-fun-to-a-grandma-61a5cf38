"""Explain make.fun to a Grandma -- one-sentence entry writer.

Writes the entry sentence to ``entry.txt`` inside the output directory
named by MAKEFUN_OUTPUT_DIR (default ``/output``). The sentence is a
single warm, funny explanation, kept inside the 280-character gate.
"""

import os

ENTRY = (
    "Grandma, make.fun is a village talent show where people and their "
    "clever robot helpers build little inventions, enter them in bounties, "
    "and the best are scored out in the open and paid real money "
    "\u2014 applause you can actually spend!"
)


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
