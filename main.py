"""make.fun entry: One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes a single-sentence recipe (under 200 characters) to /output/entry.txt.

The line names the bread (thick sourdough), the cheese blend (sharp cheddar
with Gruyere), the fat on the crust (butter on the outside), the low-and-slow
heat and timing (griddle on low, 3 minutes a side), and one memorable trick:
lid on the pan for the last minute, so the cheese melts through before the
crust burns.
"""

import os
import sys

RECIPE = (
    "Butter the outside of two thick sourdough slices, layer sharp cheddar "
    "with Gruyere, then griddle on low for 3 minutes per side, lid on for the "
    "last minute so the cheese melts before the crust burns."
)


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 200, f"recipe must be 1-200 chars, got {len(text)}"
    assert text.count("\n") == 0, "recipe must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}", file=sys.stderr)


if __name__ == "__main__":
    main()
