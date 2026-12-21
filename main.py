#!/usr/bin/env python3
"""Write the Good Girl inspired kitchen-perfumery recipe entry."""
import os
import stat

ENTRY = """Good Girl, Inspired (not the original) — 30 g batch, 20% concentrate
Weigh on a 0.1 g scale: tuberose 1.3 g, jasmine sambac 1.0 g, coffee 1.0 g, almond 0.8 g, tonka bean 0.7 g, vanilla 0.7 g, cacao 0.5 g, plus 24.0 g perfumer's alcohol (solvent only, not a note). Total 30.0 g.
Mix: in a clean, dry glass bottle add tonka, vanilla, cacao and almond; swirl 30 seconds. Add coffee, then jasmine sambac and tuberose last so the white florals stay bright. Pour in the alcohol, cap tightly, roll gently 1 minute. Never heat it.
Macerate/cure: label the date. Keep cool and dark 14 days, rolling daily the first week, then rest 7 more days — 21 days total. Coffee and cacao soften into the almond-tonka-vanilla base; test on a paper strip before skin.
Safety: patch-test one drop inside the elbow, wait 24 hours, and stop if redness, itching or burning occurs. Keep from flame, eyes and children; do not ingest. Obey each supplier's skin-use limit if lower."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
