"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt.
"""

import os
import shutil

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

RECIPE = """Midnight Fire-Honey Peanut Toast

1 slice white bread, 1 tbsp smooth peanut butter, 1 tsp honey, 1 tsp butter, a pinch of chilli flakes.

1. Toast the bread until deep golden and crisp at the edges.
2. Butter it while hot so it melts into the crumb.
3. Spread the peanut butter thick, then drizzle the honey in slow ribbons.
4. Scatter the chilli flakes and eat at once — salty, sweet and warm, with a slow tingle at the back of the throat."""


def main():
    text = RECIPE.strip()
    if not 1 <= len(text) <= 600 or not text.strip():
        raise ValueError("recipe must be 1-600 characters, not only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} characters")


if __name__ == "__main__":
    main()
