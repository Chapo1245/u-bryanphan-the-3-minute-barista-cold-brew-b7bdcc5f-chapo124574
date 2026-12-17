"""Cold brew concentrate recipe entry.

Writes the final recipe text to /output/entry.txt, creating the
output directory when the harness has not prepared one.
"""

import os

RECIPE = (
    "100g coarse coffee (sea-salt grit) + 600g cold water (1:6) in jar; "
    "stir 10s, lid, steep 14h. Paper-strain, never squeeze grounds: "
    "bitterness lives there. Serve 1:1 cold water, ice."
)


def main():
    # The gate allows 1-180 characters; fail loudly rather than
    # silently shipping an over-length recipe.
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
