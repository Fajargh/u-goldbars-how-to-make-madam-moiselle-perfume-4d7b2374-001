"""Madam Moiselle perfume — DIY 'inspired by' recipe writer.

Writes one short DIY recipe for making a Madam Moiselle-inspired perfume
at home to /output/entry.txt. The recipe is an original recreation built
from the public scent notes only (the commercial formula is proprietary):

  top:   orange, mandarin, bergamot, orange blossom
  heart: Turkish rose, jasmine, ylang ylang, mimosa
  base:  patchouli, white musk, vanilla, vetiver, tonka, opoponax

The gate requires 1-280 characters of non-whitespace UTF-8 text.
Standard library only; output is fully deterministic.
"""

import os

RECIPE = (
    "DIY Moiselle: 30ml alcohol; top 8 bergamot, 6 orange, 5 mandarin, "
    "3 orange blossom; heart 5 Turkish rose, 4 jasmine, 3 ylang ylang, "
    "2 mimosa; base 3 patchouli, 2 vanilla, 2 vetiver, 1 tonka, "
    "1 opoponax, 2 white musk (drops). Shake, rest 4 wks, filter. "
    "Patch-test; never neat."
)


def validate(text):
    """Enforce the competition gate: 1-280 chars, not only whitespace."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    return text


def main():
    entry = validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)
    print(f"wrote /output/entry.txt ({len(entry)} chars)")


if __name__ == "__main__":
    main()
