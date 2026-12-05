#!/usr/bin/env python3
"""Fridge Raid Breakfast entry.

Writes one complete 10-minute, high-protein student breakfast recipe
to /output/entry.txt. Deterministic: fixed text, no clock, no network,
standard library only.
"""

import os

RECIPE = """Golden Fridge-Raid Scramble Bowl
10 minutes, one pan, about 32 g protein per serving.

Ingredients (1 serving):
- 2 eggs
- 40 g rolled oats
- 100 g Greek yogurt
- 1 slice bread
- 60 g frozen peas and sweetcorn
- 20 g cheddar, grated
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

Steps:
1. Boil the kettle. Put the oats in a bowl with 100 ml boiling water, stir once and leave to soak.
2. Melt the butter in a pan over medium heat. Tip in the frozen veg and cook for 2 minutes until hot.
3. Beat the eggs with a pinch of salt. Pour into the pan and stir gently until just set and glossy, then fold in the cheddar off the heat so it melts into the eggs.
4. Toast the bread. Spoon the yogurt over the creamy oats, lay the scramble on the toast, and season everything with pepper and chilli flakes.
5. Eat at once, with the toast on the side.

Protein: about 32 g per serving (eggs 12 g, yogurt 10 g, oats 5 g, cheddar 5 g). Cost: roughly $1.20.
"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
