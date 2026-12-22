"""Kitchen perfumery entry: writes the recipe to /output/entry.txt."""

import os

ENTRY = (
    "Golden Hour, a beginner's 10 ml inspired-by blend (not the original). "
    "Base: 2 drops musk oil, 2 vanilla, 1 cedar, 1 blackberry. "
    "Heart: 3 jasmine, 2 rose, 2 freesia, 1 each lily-of-the-valley, "
    "tuberose, orchid, plum and violet. "
    "Top: 3 pear, 2 melon, 2 peach, 2 mandarin, 1 bergamot, 1 magnolia. "
    "Add 8 ml perfumer's alcohol. Mix the base into the alcohol first and "
    "rest 10 minutes, stir in the heart, then add the top notes last so "
    "the fruit stays bright. Cap, shake gently, and macerate 14 days in "
    "a dark cupboard, shaking daily for the first week. Patch-test one "
    "drop inside the elbow for 24 hours; skip it if it stings, and keep "
    "away from eyes and broken skin."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 900, "recipe must fit 900 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
