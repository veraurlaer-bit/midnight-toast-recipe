# Entry program for the make.fun Midnight Toast Recipe Contest.
# Writes one short toast recipe to /output/entry.txt.
import os

RECIPE = """Midnight Brulee Toast

One thick slice of white bread. Butter 1 tbsp, dark brown sugar 1 1/2 tsp, ground cinnamon 1/4 tsp, flaky salt one pinch.

Toast the bread until pale gold. Butter it thickly, then shower on the sugar and cinnamon, mixed together. Lay it sugar-side down in a dry hot pan and press gently; in about a minute the sugar melts, bubbles and blisters into a crackling caramel crust. Lift, scatter the salt over the hot glaze, and eat at once, standing in the kitchen at midnight - shattering sugar glass over soft buttery crumb, warm cinnamon rising off the pan."""


def main():
    path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
