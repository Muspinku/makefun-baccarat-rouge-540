import os

ENTRY = "BR540 inspired-by, 10 ml EDP 20%. Notes: saffron, jasmine, amberwood, ambergris, fir balsam, cedar, sugar cane, ambroxan, oakmoss. Concentrate (40 drops = 2 ml): ambroxan 10% 14 (35%), Iso E Super 8 (20%), ethyl maltol 10% 6 (15%), ambergris accord 3 (7.5%), Virginia cedarwood 3 (7.5%), fir balsam 50% 2 (5%), jasmine sambac 10% 2 (5%), safranal 1% 1 (2.5%), oakmoss 10% 1 (2.5%). Dissolve crystals in 2 ml perfumer's alcohol (SDA 40B), warm water 5 min. Add base, then heart, then top; top up with alcohol to 10 ml. Macerate 4 weeks, dark, 18-22C. Dries down to burnt-sugar cotton candy over cold mineral amber. Shake gently 30 sec after topping up. Ready when the raw alcohol smell is gone and it holds 6+ hours on skin. Patch-test on the inner wrist first. Wear 1-2 sprays on pulse points from 15 cm, never rub. Store dark amber glass. Materials: Perfumer's Apprentice. Original inspired-by blend from the public notes."

ENTRY_CHAR_COUNT = 923

NOTES = ("saffron", "jasmine", "amberwood", "ambergris", "fir balsam", "cedar", "sugar cane", "ambroxan", "oakmoss")

def main():
    assert len(ENTRY) == ENTRY_CHAR_COUNT, "entry length drifted"
    if not ENTRY.strip() or len(ENTRY) > 1000:
        raise ValueError("invalid entry")
    for note in NOTES:
        if note not in ENTRY.lower():
            raise ValueError("missing note: " + note)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        saved = f.read()
    if saved != ENTRY:
        raise ValueError("read-back mismatch")

main()
