"""Write the vanilla coffee room scent recipe to the entry file.

A simmer pot, not a solvent: coffee for depth,
vanilla for warmth, cocoa and orange to keep either
one from taking over, and exact amounts throughout.
Water carries the scent, so nothing flammable and
nothing meant for skin ever enters the recipe.
"""

import os

TITLE = "Vanilla Coffee Simmer Pot (room scent only)\n"
INGREDIENTS = (
    "500ml water, 2 tbsp ground coffee, 1 tsp vanilla extract, "
    "1 tsp cocoa powder, 2 strips orange peel, 2 crushed cardamom pods, "
    "1 tsp brown sugar, pinch of salt.\n"
)
STEPS = (
    "1. Add everything to a small pan and bring just to a boil.\n"
    "2. Turn to the lowest simmer, uncovered, 45 minutes; "
    "top up with 100ml hot water every 15 minutes.\n"
    "3. Keep the pan where steam drifts through the room; "
    "never leave it unattended or let it boil dry.\n"
)
SCENT = (
    "Scent: warm vanilla first, then dark coffee and cocoa, "
    "with orange and cardamom lifting the finish like a "
    "quiet hotel lobby after espresso service."
)
RECIPE = TITLE + INGREDIENTS + STEPS + SCENT


def main() -> None:
    """Write the recipe with no trailing newline."""
    # The gate allows 1 to 800 characters of real text.
    assert 1 <= len(RECIPE) <= 800 and RECIPE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
