#!/usr/bin/env python3
"""Write one midnight pantry rescue recipe card to entry.txt."""
import os

ENTRY = """MIDNIGHT PEANUT-CHILI NOODLES (1 hungry cook, 10 min, no shop)
Need: 100g spaghetti/instant noodles; 2 tbsp peanut butter; 1 tbsp soy sauce; 2 tsp vinegar or lime juice; 1 tsp sugar/honey; 1-2 tsp chili crisp or sriracha; 1 tsp sesame/neutral oil; 1/2 tsp garlic powder; 80g frozen peas (optional).
1. Boil noodles in salted water till just tender (spaghetti 8-9 min, instant 3 min); peas in for last 2 min.
2. Meanwhile whisk everything else in your eating bowl to a thick paste.
3. Reserve 120ml hot noodle water; whisk 60ml into paste till glossy and pourable, like warm custard.
4. Drain, tip noodles into bowl, toss 30 sec, adding splashes of reserved water till strands shine and no sauce pools.
5. Taste: vinegar if flat, sugar if harsh, chili if sleepy. Eat from the bowl.
Pro tip: warm the bowl with noodle water, tip it out, then sauce - a cold bowl makes peanut sauce seize into clumps.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
