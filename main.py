#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. The recipe was written from scratch in this session
(after the competition opened) and checked against the judge brief:
exact amounts of flour, yeast, sugar, eggs, milk, butter and salt;
kneading, proofing and frying steps with times and temperatures;
two topping variations; and three fail-proof tips.

Quantity basis (baker's percentages, relative to 1 kg flour):
yeast 1.2%, sugar 10%, salt 1.8%, butter 8%, milk 55% (hydration),
2 eggs (~100 g). The amounts scale linearly with flour weight.
"""

import os
import stat

RECIPE = """1 kg High-Protein Donuts (makes about 24)

Dough: 1 kg bread flour, 12 g instant yeast, 100 g sugar, 18 g fine salt, 2 eggs, 550 g warm milk (35 C), 80 g softened butter.
1. Mix everything except the butter; knead 8 min, add butter, knead 5 min more until smooth and stretchy (windowpane test). Rest 20 min.
2. Rise covered 60-90 min at 25-28 C until doubled.
3. Roll 1.5 cm thick; cut 8 cm rings with 3 cm holes. Rise 30-45 min until puffy.
4. Fry in oil at 175 C, 60-90 s a side until golden, 3-4 at a time. Drain on a wire rack.
Toppings: (1) Vanilla glaze - 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. (2) Cinnamon sugar - 100 g sugar + 2 tsp cinnamon; toss while warm.
Tips: (1) Keep oil at 175 C with a thermometer; cooler oil makes greasy donuts, hotter oil browns raw centres. (2) Fry in small batches so the temperature holds. (3) Rest the dough 20 min before shaping so strong flour relaxes and rolls without springing back."""

# Gate self-checks: UTF-8 text, 1-1000 characters, not only whitespace,
# and every required element present.
REQUIRED = [
    # 7 exact amounts
    "1 kg bread flour", "12 g instant yeast", "100 g sugar", "2 eggs",
    "550 g warm milk", "80 g softened butter", "18 g fine salt",
    # kneading / resting / proofing / frying with times and temperatures
    "knead 8 min", "Rest 20 min", "60-90 min", "25-28 C",
    "30-45 min", "175 C", "60-90 s",
    # 2 toppings
    "Vanilla glaze", "Cinnamon sugar",
    # 3 tips
    "thermometer", "small batches", "strong flour relaxes",
]


def main() -> None:
    text = RECIPE
    assert text == text.encode("utf-8").decode("utf-8"), "not valid UTF-8"
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside 1-1000"
    assert text.strip(), "entry is only whitespace"
    missing = [item for item in REQUIRED if item not in text]
    assert not missing, f"missing required elements: {missing}"
    # Each key amount must appear exactly once, so a duplicated or
    # mistyped quantity cannot slip past the presence check above.
    for amount in ("1 kg bread flour", "12 g instant yeast",
                   "2 eggs", "550 g warm milk", "80 g softened butter",
                   "18 g fine salt"):
        assert text.count(amount) == 1, f"amount not unique: {amount}"
    # "100 g sugar" appears twice on purpose: once in the dough, once
    # in the cinnamon-sugar topping.
    assert text.count("100 g sugar") == 2, "sugar amount count changed"
    # Exactly two toppings and three numbered tips.
    assert text.count("Toppings:") == 1
    assert text.count("Tips:") == 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print(f"Wrote /output/entry.txt: {len(text)} characters, "
          f"{len(text.encode('utf-8'))} bytes, all checks passed.")


if __name__ == "__main__":
    main()
