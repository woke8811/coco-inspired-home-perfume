"""Coco-inspired home perfume recipe entry.

Writes one original inspired-by DIY recipe, built from the public
notes, to /output/entry.txt for the make.fun judge.
"""

import os
from pathlib import Path

RECIPE = (
    "Coco-inspired home perfume (original blend, not the commercial formula). "
    "You need: 30 ml perfumer's alcohol (or 190-proof vodka), 5 ml distilled water, "
    "essential oils - bergamot 12 drops, sweet orange 10, rose 8, jasmine 6, "
    "lychee fragrance oil 4, patchouli 6, vetiver 3, vanilla 5, white musk "
    "fragrance oil 4. 1) Add oils to a clean 50 ml glass spray bottle, darkest "
    "first. 2) Pour in alcohol, cap, shake 30 seconds. 3) Rest in a dark cupboard "
    "7 days, shaking daily, so the bright orange-bergamot opening softens into the "
    "rose-jasmine-lychee heart. 4) Add water, rest 2 more days, strain through a "
    "coffee filter if cloudy. Spray on pulse points; patch-test first. Drydown: "
    "warm patchouli, vetiver, vanilla, white musk. Keep from flame; personal use only."
)
CHAR_CEILING = 800


def check_recipe(text):
    if not text.strip():
        raise ValueError("recipe is empty")
    if len(text) > CHAR_CEILING:
        raise ValueError(f"recipe is {len(text)} chars, over the {CHAR_CEILING} ceiling")
    for note in ("bergamot", "rose", "jasmine", "patchouli", "vanilla"):
        if note not in text:
            raise ValueError(f"recipe lost the {note} note")
    return text


def write_entry(text):
    shelf = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    shelf.parent.mkdir(parents=True, exist_ok=True)
    shelf.write_text(text + "\n", encoding="utf-8")
    return shelf


def main():
    checked = check_recipe(RECIPE)
    write_entry(checked)
    print(checked)
    return checked


if __name__ == "__main__":
    main()
