"""Pitch writer for the 1 kg high-protein pizza bounty.

Writes one short, original pitch for make.fun's
"Pitch the 1 kg High-Protein Pizza" competition to /output/entry.txt.
The pitch names the ingredients and amounts behind the protein
count, sells the eating, and keeps the bake doable in a home oven.
"""

import os

ENTRY = (
    "One kilo of pizza, about 140 g of protein, and not a single sad bite. "
    "Knead 250 g flour with 250 g Greek yogurt — two minutes, no yeast, "
    "no waiting — into a dough that bakes chewy with a golden, blistered "
    "edge. Spread 150 g rich tomato passata, layer 200 g light mozzarella "
    "until it bubbles and pulls in long strings, add 150 g smoky chicken "
    "breast and parmesan. About 50 g of the protein comes from the dough "
    "itself; the cheese and chicken carry the rest, no powders needed. "
    "Twenty minutes at 220°C at home and the tray weighs a full kilo: "
    "Friday-night eating, meal-prep fuel. Bake it tonight."
)


def main():
    """Write the pitch to /output/entry.txt, guarding the 600-char cap."""
    assert 1 <= len(ENTRY) <= 600, "entry must be 1-600 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
