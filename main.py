#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes one short DIY recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output) and prints it to stdout. Deterministic: same bytes every run.
"""

import os
import sys

RECIPE = """Madam Moiselle, inspired-by (30 ml parfum, 20%)

Top: sweet orange 12 drops, mandarin 8, bergamot (bergaptene-free) 8, orange blossom absolute 4. Heart: Turkish rose absolute 6, jasmine absolute 5, ylang ylang 4, mimosa absolute 3. Base: patchouli 5, white musk 6, vanilla absolute 5, vetiver 3, tonka absolute 2, opoponax 2. Perfumer's alcohol 24 ml.

Blend the oils and rest 24 hours so the heart notes marry, add alcohol, shake daily. Macerate 4 weeks in a cool dark place, then chill 48 hours, filter through coffee paper, bottle in amber glass and label the bottle with the date.

Safety: patch-test on the inner arm for 24 hours before wearing; never apply undiluted oils; bergamot is phototoxic, so keep citrus low and avoid sun on sprayed skin for 12 hours; keep away from eyes and children."""

TEXT = RECIPE.strip() + "\n"

NOTES = [
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
]


def validate(text: str) -> str | None:
    """Check the recipe against the competition gate.

    Returns an error message naming the failing rule, or None if valid.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"recipe is not valid UTF-8: {exc}"
    n = len(text)
    if n < 1 or n > 1000:
        return f"recipe is {n} chars, outside the 1-1000 char gate"
    lower = text.lower()
    missing = [note for note in NOTES if note.lower() not in lower]
    if missing:
        return f"recipe is missing scent notes: {', '.join(missing)}"
    for section in ("Top:", "Heart:", "Base:", "Safety:"):
        if section not in text:
            return f"recipe is missing section: {section}"
    return None


def main() -> int:
    error = validate(TEXT)
    if error is not None:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(TEXT, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
