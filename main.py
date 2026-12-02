"""Midnight Honey-Chilli Butter Toast — make.fun entry.

Writes one short toast recipe to /output/entry.txt (or $OUTPUT_PATH).
One slice of bread, four ordinary pantry ingredients, three minutes.
"""

import os


ENTRY_TEXT = (
    "Midnight Honey-Chilli Butter Toast\n"
    "\n"
    "Toast 1 thick slice of white bread until deep golden and crackling "
    "at the edges. While it is still hot, spread 1 tablespoon salted "
    "butter edge to edge and watch it melt into every crumb. Drizzle "
    "1 teaspoon honey in slow ribbons so it pools glossy in the "
    "hollows. Scatter a pinch of chilli flakes and a pinch of flaky "
    "sea salt over the top. Eat at once: buttery, sticky-sweet, then "
    "a warm chilli hum that creeps up after the first bite."
)


def write_entry(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    write_entry(output_path, ENTRY_TEXT)


if __name__ == "__main__":
    main()
