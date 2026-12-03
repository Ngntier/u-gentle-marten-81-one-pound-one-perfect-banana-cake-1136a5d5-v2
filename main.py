"""One Pound, One Perfect Banana Cake — v2 entry.

Writes the recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic.
"""

import os

RECIPE = (
    "ONE-POUND BANANA CAKE\n"
    "Flour, soft butter, soft brown sugar, eggs, very ripe bananas: 1 lb "
    "(454 g) each. Mash the bananas.\n"
    "Heat oven 170C (150C fan). Line a 2 lb loaf tin. Beat butter and sugar "
    "4 min until pale. Beat in eggs one at a time, then the bananas. Fold "
    "in flour and 1 tsp baking powder until no streaks show. Top with "
    "2 tbsp demerara for crunch. Bake 65-75 min, middle shelf; a skewer "
    "comes out with moist crumbs, never wet batter. Cool 10 min in the tin, "
    "then on a rack. Soft for days, deep caramel banana.\n"
    "VARIATIONS: (1) Chocolate-hazelnut: fold in 100 g dark chocolate "
    "chunks and 75 g toasted hazelnuts. (2) Spiced rum-raisin: soak 100 g "
    "raisins in 2 tbsp rum 30 min; add with cinnamon and nutmeg.\n"
    "TIPS: Moist crumb: weigh the eggs — too little egg dries the cake. "
    "Even rise: stop folding when the flour disappears; overmixed batter "
    "sinks in the middle. Banana flavour: use black-all-over bananas — "
    "yellow fruit tastes of flour, not banana."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path}: {len(RECIPE)} chars")


if __name__ == "__main__":
    main()
