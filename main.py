#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete Indonesian recipe — dish, ingredients with amounts, and
clear steps a home cook can follow — to /output/entry.txt (1-1000 chars).
"""
import os

ENTRY = (
    "NASI GORENG, the one perfect plate. Ingredients: 2 cups cold cooked rice, 2 eggs, "
    "3 shallots, 3 garlic cloves, 2 red chillies, 1 tbsp kecap manis, 1 tsp soy sauce, "
    "1/2 tsp shrimp paste, 2 tbsp oil, spring onion, cucumber, krupuk. Steps: 1) Fry "
    "shallots, garlic and chillies in oil for 1 minute. 2) Stir in the shrimp paste, "
    "add the rice, toss on high heat for 3 minutes. 3) Add kecap manis and soy; push "
    "the rice aside, scramble the eggs in the gap, fold through. 4) Serve hot, topped "
    "with spring onion, cucumber and krupuk. The wok must be smoking hot and the rice "
    "a day old: cold rice, fast hands, sweet-salty smoke — that is the whole dish."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
