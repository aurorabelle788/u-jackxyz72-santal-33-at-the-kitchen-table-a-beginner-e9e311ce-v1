"""Santal 33-inspired beginner perfume recipe (100 g batch)."""
import os

TEXT = """Santal 33 at the Kitchen Table (100 g, ~20% parfum)
Creamy sandalwood, powdery iris, soft leather, cardamom sparkle on top. Need: 0.01 g scale, glass spray bottle, pipettes, gloves; get accords/ambroxan from a perfumery shop.

Perfumer's alcohol 80.0 g
Sandalwood fragrance oil 7.5 g
Cedarwood oil 3.0 g
Iris accord 3.0 g
Leather accord 2.5 g
Ambroxan crystals 1.0 g
Cardamom oil 1.0 g
Violet accord 1.0 g
Papyrus accord/cypriol 1.0 g
Total 100.0 g.

1. Alcohol into the bottle; add ambroxan, swirl till dissolved (rest 10 minutes if cloudy).
2. Weigh in the rest, re-zeroing each time: sandalwood, cedar, iris, leather, cardamom, violet, papyrus. Cap, shake 1 minute.
3. Macerate/cure 4 weeks, cool and dark: shake daily in week 1, then leave alone. Label/date it. Paper-test; expect creamy, powdery, dry-woody.

Safety: patch-test first - dab a little on a small inner-elbow patch, wait 24 hours; do not wear if red, itchy or burning. Avoid broken skin/eyes. Flammable: keep from flames/children."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
