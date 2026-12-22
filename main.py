import os
from pathlib import Path

ENTRY_TEXT = (
    "Good Girl, Inspired — 50 g eau de parfum (20% concentrate)\n"
    "Use cosmetic-grade perfume materials only, wear gloves, and follow each supplier's skin-use limit.\n"
    "On a 0.01 g scale, weigh into a clean glass bottle: tuberose 2.4 g, jasmine sambac 2.0 g, coffee 1.3 g, almond 1.3 g, tonka bean 1.1 g, vanilla 1.0 g, cacao 0.9 g (10.0 g total). The white-floral heart leads; coffee and cacao give the dark middle; almond, tonka and vanilla form the sweet base.\n"
    "Add 40.0 g perfumer's alcohol. Cap tightly and shake 1 minute until clear; if cloudy, shake again after 1 hour.\n"
    "Macerate in a cool, dark cupboard for 4 weeks: shake gently daily in week 1, then twice weekly. Cure 1 more week undisturbed, then decant into a spray bottle, leaving any sediment behind.\n"
    "Patch test first: spray once on the inner elbow and wait 24 hours; do not use if it burns, itches or reddens. Avoid eyes and broken or freshly shaved skin. Flammable: keep from flames, heat and children; never ingest. Inspired-by only."
)


def write_entry(text):
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


def main():
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
