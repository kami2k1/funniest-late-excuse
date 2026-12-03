#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

One sentence, the funniest excuse for walking into a meeting late,
written to /output/entry.txt for the judge.

The joke: the robot vacuum — the thing meant to clean the floor —
unionizes, barricades the hallway with the couch, and holds its owner
hostage until he negotiates its working conditions. Straight-faced,
one concrete detail after another, and the twist at the end is the
punchline: you don't escape a Roomba, you bargain with it.
"""

import os

LINE = "Sorry I'm late — my Roomba unionized, barricaded the hallway with the couch, and refused to let me leave until I'd negotiated its working conditions."


def main():
    # Enforce the bounty gate (1-199 chars, one sentence, not only
    # whitespace) before writing the entry. The single-sentence rule is
    # the judge's first criterion, so check it structurally: exactly one
    # terminal full stop, no other sentence-ending punctuation inside.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.endswith(".") and LINE.count(".") == 1, "line must be one sentence"
    assert "!" not in LINE and "?" not in LINE, "line must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
