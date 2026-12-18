import os

TITLE = "Hotel Cafe Doorway"
RECIPE = """Luxury Vanilla Coffee Room Scent (stovetop simmer, room use only)
Ingredients: 500 ml water, 2 tbsp whole coffee beans (lightly cracked),
1 tsp vanilla extract, 1 cinnamon stick, 2 strips orange peel,
1 tsp brown sugar, a pinch of salt.
Steps:
1. Put everything in a small saucepan and bring just to a simmer.
2. Turn to the lowest heat; never let it boil hard or leave it alone.
3. Simmer 20-30 minutes, topping up with hot water as it reduces.
4. For a stronger throw, crack a few more beans at minute 15.
5. Cool, strain, and refrigerate up to 3 days; re-simmer to reuse.
Scent: warm espresso softened by vanilla, with cinnamon and orange
lifting it like the doorway of a good hotel cafe. No skin use."""


def check(text):
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip() == text
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(RECIPE))
    print(len(RECIPE), "chars")


if __name__ == "__main__":
    main()
