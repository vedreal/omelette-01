"""One Pan, One Perfect Omelette: write the winning recipe to entry.txt.

The recipe is a fixed, deterministic text: Golden Mushroom Omelette,
987 characters, inside the 1-1000 character gate. No input is read,
no network, no randomness, no clock. The output directory comes from
MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

RECIPE = """Golden Mushroom Omelette (serves 1)

You need: 3 eggs, 1 tbsp water, 1/4 tsp salt, pepper, 1 tbsp butter, 4 sliced mushrooms, 2 tbsp Swiss, 1 tsp thyme.

1. Melt half the butter in a 20 cm pan over medium-high heat and fry the mushrooms 2 minutes until golden, then scoop out.
2. Beat the eggs, water, salt and pepper for 30 seconds until pale gold.
3. Melt the rest of the butter in the same pan over medium heat for 1 minute, until it foams. Do not brown it.
4. Pour in the eggs and stir slowly for 20 seconds, pulling the set edges to the centre, until soft curds form.
5. Stop stirring, scatter mushrooms, Swiss and thyme on top and cook 30 seconds more, until just set but still glossy. Fold and serve.

Variations: swap mushrooms for spinach and feta; or for ham and cheddar with spring onion.
Tips: frying the mushrooms first in the same pan flavours the eggs; take the pan off while the centre still looks wet; never use high heat once the eggs are in, browned eggs turn rubbery."""


def main():
    # Gate guard: the entry must be 1-1000 characters of UTF-8 text.
    # Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(RECIPE) + 1 <= 1000, "recipe outside the 1-1000 gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
