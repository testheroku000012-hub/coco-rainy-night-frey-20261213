"""Write the rainy-night inspired-by perfume recipe to /output/entry.txt."""

import os

RECIPE_LINES = [
    "Rainy-Night Mademoiselle (inspired by Coco Mademoiselle, not its formula)",
    "Makes 30 ml, 10.5% spray for coat and scarf. Need a 30 ml glass spray bottle, funnel and pipettes.",
    "1) Base: patchouli 0.40 ml, vanilla 0.25, white musk 0.25, vetiver 0.15.",
    "2) Heart: May rose 0.45, jasmine 0.35, lychee accord 0.15.",
    "3) Top: bergamot FCF 0.50, Sicilian orange 0.35, grapefruit 0.25, coriander seed 0.05. Oils total 3.15 ml.",
    "4) Add perfumer's alcohol to 30 ml (26.85 ml), cap, roll gently 1 minute.",
    "5) Rest dark 7 days, shake daily. Test on a blotter, then one spray on a coat hem; the patchouli-vanilla drydown is made for cloth.",
    "Patch-test skin 24 hours first. Allergens: citrus, rose, jasmine. Keep from eyes, broken skin and flame.",
]


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("\n".join(RECIPE_LINES) + "\n")


if __name__ == "__main__":
    main()
