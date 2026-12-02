#!/usr/bin/env python3
"""Entry generator: The Seriously Upgraded Fried Rice Recipe.

Writes the chosen recipe (Candidate A: Smoky Gochujang-Brown Butter
Fried Rice) to /output/entry.txt. Python stdlib only, deterministic.
"""

import os

RECIPE = (
    "SMOKY GOCHUJANG-BROWN BUTTER FRIED RICE (serves 2)\n"
    "Sauce: 1 tbsp gochujang, 1 tbsp light soy, 1 tsp dark soy, 1 tsp honey, 1 tsp sesame oil.\n"
    "Rice: 400 g cold day-old jasmine rice. Protein: 150 g chicken thigh, diced 1 cm. Veg: 80 g peas, 1 carrot diced. Egg: 2, beaten. Aromatics: 4 garlic cloves sliced, 3 spring onions, 1 tsp ginger.\n"
    "1. Wok on high 1 min, 1 tbsp oil; fry chicken 3 min, set aside.\n"
    "2. Melt 20 g butter until nutty, 1 min; fry garlic 30 sec until golden.\n"
    "3. Scramble eggs 40 sec into ribbons, set aside.\n"
    "4. Add rice, press flat, leave 90 sec to char; toss, add sauce, fry 2 min.\n"
    "5. Return chicken, peas, carrot, ginger; fry 2 min. Fold in eggs and onions. Serve.\n"
    "Variations: 150 g prawns instead of chicken (90 sec a side); or veggie with 150 g smoked tofu and extra chilli.\n"
    "Tips: 1) Cold rice only \u2014 warm rice steams and clumps. 2) Leave rice untouched for the char; stirring kills wok hei. 3) Sauce around the wok edge, not on rice, so grains stay dry and smoky.\n"
)


def output_path():
    """Preferred grader path, with a local fallback."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        return preferred
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def validate_round_trip(path):
    """Re-read the written file and check the competition gate:
    UTF-8 text, 1-1000 characters, not only whitespace."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"gate FAIL: {len(text)} chars (need 1-1000)")
    if not text.strip():
        raise SystemExit("gate FAIL: entry is only whitespace")
    return text


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    text = validate_round_trip(path)
    print(f"wrote {path}: {len(text)} chars, gate OK")


if __name__ == "__main__":
    main()
