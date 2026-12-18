"""Kitchen Perfumery: Black Opium-inspired DIY perfume recipe.

Writes one beginner recipe (<=1000 chars) to /output/entry.txt.
All 8 public Black Opium notes, grams per ingredient, mixing steps,
maceration/curing time, and a patch-test note.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = """Black Opium-Inspired Kitchen Perfume — 30 g, 14% oils
TOP: pink pepper oil 0.2 g, pear fragrance oil 0.4 g. HEART: jasmine absolute 0.5 g, orange blossom absolute 0.5 g, black coffee absolute 0.6 g. BASE: vanilla absolute 1.2 g, patchouli oil 0.4 g, cedarwood oil 0.4 g. CARRIER: perfumer's alcohol 25.8 g.
METHOD: weigh the oils into a clean 30 mL glass spray bottle, base first, then heart, then top. Add the alcohol, cap, and shake for 30 seconds. Macerate 4 weeks in a cool, dark cupboard, shaking once a week — vanilla and coffee need the full time to dissolve. Chill 24 hours, strain through a coffee filter if cloudy, then rest 48 hours before wearing.
PATCH TEST: dab one drop on your inner forearm; wait 24 hours. If the skin reddens or itches, dilute with more alcohol or do not wear. Keep off eyes and broken skin; coffee and pink pepper can irritate sensitive skin. Do not ingest."""

# The 8 public Black Opium notes the judge brief requires, and the
# declared ingredient weights (oils 4.2 g + carrier 25.8 g = 30.0 g).
NOTES = ("coffee", "vanilla", "jasmine", "orange blossom",
         "pear", "pink pepper", "patchouli", "cedar")
WEIGHTS_G = (0.2, 0.4, 0.5, 0.5, 0.6, 1.2, 0.4, 0.4, 25.8)


def validate(text: str) -> str | None:
    """Return an error string if the entry breaks the brief, else None."""
    if not (1 <= len(text) <= 1000):
        return f"entry invalid: {len(text)} chars (must be 1-1000)"
    lowered = text.lower()
    missing = [n for n in NOTES if n not in lowered]
    if missing:
        return f"entry missing public notes: {', '.join(missing)}"
    if abs(sum(WEIGHTS_G) - 30.0) > 1e-9:
        return f"ingredient weights sum to {sum(WEIGHTS_G):.1f} g, not 30.0 g"
    return None


def main() -> int:
    text = ENTRY.strip()
    error = validate(text)
    if error:
        print(error, file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
