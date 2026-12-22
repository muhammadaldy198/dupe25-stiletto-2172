"""Write the 30g 25 percent Good Girl recipe to the output file."""

import os

BODY = """30g Good Girl, inspired: 25% aromatics, heart-half, 8-hour wear in 2 sprays.
Cosmetic oils only, these notes only; each must pass its IFRA Cat 4 limit here. Use a 0.01g scale. Top: almond 0.75g, coffee 0.75g. Bright heart: tuberose 2.25g, jasmine sambac 1.50g. Base: tonka bean 0.75g, cacao 0.75g, vanilla 0.75g. Perfumer's alcohol 22.50g. Total 30.00g.
1. Weigh tonka, cacao, vanilla, coffee into the bottle, add 11g alcohol, roll 1 minute, rest 24 hours dark.
2. Add tuberose, jasmine, almond, last 11.50g alcohol, roll clear. Heart last, so it stays bright over dark base.
Cure 28 days dark; roll daily wk1. Blotter day 7, 14, 28: coffee bites, wait 7 days; florals faint, move 0.25g vanilla to jasmine next bottle. Cloudy: chill, filter.
Patch test: 1 spray inner elbow, wait 24-48h; stop if red/itchy. Flammable: no flame/eyes/children; never neat bitter almond or tonka.
Wear: almond-coffee 30 min, tuberose-jasmine 1-2h, tonka-cacao-vanilla 4h+. Beginner: 2 sprays, never 4, or tuberose turns headache."""
PATH = "/output/entry.txt"


def run():
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    with open(PATH, "w", encoding="utf-8") as out:
        out.write(BODY + "\n")


if __name__ == "__main__":
    run()
