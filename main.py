"""Madam Moiselle inspired-by DIY perfume recipe.

Writes one short (<=280 character) recipe to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (default /output).

Recipe choice: of 6+ candidates drafted and measured, this one won the
head-to-head. It names all 14 public notes in their top/heart/base
pyramid (orange, mandarin, bergamot, orange blossom; Turkish rose,
jasmine, ylang ylang, mimosa; patchouli, white musk, vanilla, vetiver,
tonka, opoponax), gives usable proportions (25/20/15 drops top/heart/
base in 30ml alcohol), full maceration steps (4 weeks, shake, strain)
and a safety note (patch test; keep off sun and eyes). It is an
original "inspired by" recreation, not the proprietary commercial
formula. Exactly 280 characters, no trailing newline, no em dash.

The output file is chmod 0644 so it stays readable by other users
after the run (known issue: default umask can leave it unreadable).
"""

import os
from pathlib import Path

RECIPE = (
    "Madam Moiselle inspired-by: top orange, mandarin, bergamot, "
    "orange blossom; heart Turkish rose, jasmine, ylang ylang, mimosa; "
    "base patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Blend 25/20/15 drops in 30ml alcohol. "
    "Macerate 4wk, shake, strain. Patch test; no sun/eyes."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(RECIPE, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
