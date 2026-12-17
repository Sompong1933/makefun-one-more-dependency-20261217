#!/usr/bin/env python3
"""Writes the one-more-dependency entry to /output/entry.txt.

One funny line, at most 280 characters, giving an AI agent's excuse
for needing just one more dependency. The joke treats install bloat
as a workplace: thousands of transitive packages become a night
shift, and the tiny new helper is hired as their flashlight holder.
"""
import os
import pathlib

# Specificity carries the joke: "1,437 transitive packages" sounds
# like a real lockfile audit, "night shift" personifies the bloat,
# and the lockfile refusing to hold the flashlight makes the new
# tiny package feel like a union-mandated hire rather than a choice.
ENTRY = (
    "Just one more: a tiny package to check if my other 1,437 "
    "transitive packages are awake — node_modules has a night shift "
    "now, and the lockfile refuses to hold the flashlight."
)


def main() -> None:
    # Hard limits from the bounty: one line, 280 characters at most.
    assert len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.count("—") == 1
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
