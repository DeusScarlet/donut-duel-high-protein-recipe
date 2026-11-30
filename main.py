#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe - make.fun entry.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. Deterministic: no input, no clock, no randomness,
no network. Python 3.13, standard library only.
"""

import os

ENTRY = """High-Protein Donuts (1 kg flour, makes 24)

Whisk 1 kg high-protein flour with 14 g instant yeast, 130 g sugar and 12 g salt. Add 480 ml warm whole milk (38C), 2 large eggs, 2 tsp vanilla and 90 g melted butter, cooled. Knead 8-10 minutes until smooth and stretchy (windowpane test). Cover; rise 60-90 minutes until doubled. Roll 1.5 cm thick, cut rings, rest 30-45 minutes until puffy (poke test: dent springs back slowly). Fry at 175-180C, 60-90 seconds a side, until golden. Drain on a rack: crisp outside, pillowy and soft inside.

Vanilla glaze: whisk 200 g icing sugar with 3 tbsp milk and 1 tsp vanilla. Chocolate glaze: melt 150 g dark chocolate with 80 ml cream. Dip warm donuts and let set.

Tips: 1) Hold oil at 175-180C - cooler oil makes greasy donuts, hotter oil leaves raw centres. 2) Never over-proof the second rise, or the rings collapse and drink oil. 3) If the dough springs back while rolling, rest it 10 minutes - strong flour must relax; go light on bench flour."""

MAX_CHARS = 1000


def main():
    text = ENTRY.strip() + "\n"
    if not 1 <= len(text.strip()) <= MAX_CHARS:
        raise SystemExit("entry length %d outside 1-%d" % (len(text.strip()), MAX_CHARS))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
