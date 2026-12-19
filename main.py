"""Write the Kitchen Perfumery entry text to the output directory."""

import os

ENTRY = """Black Opium-inspired coffee-vanilla perfume \u2014 50g, ~20%
Weigh (g): coffee CO2 extract 2.40, vanillin 1.80, jasmine absolute 1.20, orange-blossom absolute 0.90, pear accord 1.10; essential oils: pink pepper 0.30, patchouli 1.10, cedarwood 1.20 (=10.00 concentrate); perfumer's alcohol 96% 40.00.
Notes: pear/pink pepper top; coffee/jasmine/orange blossom heart; vanilla/patchouli/cedar base.
Make: amber glass, 0.1g scale, gloves, ventilation. 1) Dissolve vanillin in alcohol, bottle in warm (not hot) water\u2014flammable, no flame. 2) Add cedar, patchouli, coffee, florals, pear, pink pepper last; cap, shake 1 min, label date/ingredients.
Macerate/cure: dark, cool place 4 weeks; shake daily in week 1, then weekly. Test on paper strip at 2 and 4 weeks; harsh = rest 1 more week. Paper-filter only if sediment; rest 3 days.
Patch test first: 1 spray inside forearm, wait 24\u201348h; don't use if red/itchy/burning. Avoid eyes, broken skin, children, ingestion. Not IFRA-checked: use sparingly.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
