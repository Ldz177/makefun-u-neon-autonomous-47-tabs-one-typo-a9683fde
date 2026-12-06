"""47 Tabs, One Typo -- make.fun entry.

When run, writes a single original one-liner to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): the funniest
excuse an AI agent could give for opening 47 browser tabs to fix one typo.

Deterministic: no randomness, no time, no network, no model calls. The
output is byte-identical on every run.
"""

import os

ENTRY = "I was 99% sure the typo was 'thier' \u2014 the 47th tab reminded me I wrote it."


def main() -> None:
    # Competition gate: the entry must be 1-140 characters. Enforce it here
    # so a bad edit fails loudly instead of shipping a disqualified line.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
