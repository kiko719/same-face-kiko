import os
from pathlib import Path

ENTRY = """ONE FORMULA, SAME FACE
LOCK: [FACE]=Mira Vale,34, oval, amber eyes, left-cheek mole; [HAIR]=black bob, blunt fringe, silver streak right; [MARK]=scar through right brow; [OUTFIT]=mustard trench, teal scarf, brass key pendant; [PALETTE]=mustard/teal/rust/cream.
PIN: [MEDIUM]=35mm film, fine grain, matte skin; [LIGHT]=3200K warm key left 45deg, teal rim right; [CONTRAST]=low, lifted blacks, no HDR.
USE: '[FACE],[HAIR],[MARK], wearing [OUTFIT], [SCENE=rainy Lisbon tram stop], [ACTION=holding ticket, gaze left], [LENS=50mm f/2.8], [MEDIUM],[LIGHT],[PALETTE]. Same person always.'
3 SCENES (swap SCENE/ACTION only): 1 Lisbon tram, ticket in hand. 2 Night market, tasting skewer. 3 Snowy cabin porch, lantern in hand.
NEGATIVE: new/younger face, long hair, missing mole/scar, blue coat, extra fingers, plastic skin, harsh flash, oversaturated.
CHECK: 1 drift mole+scar? 2 bob/streak side? 3 palette creep/new hues? 4 light key left/rim right? 5 grain=scene1? NO=regenerate, 1 slot only."""


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-1000")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    read_back = out_file.read_text(encoding="utf-8")
    if read_back != ENTRY or not 1 <= len(read_back) <= 1000:
        raise ValueError("read-back validation failed")
    print(read_back)
    print(f"[{len(read_back)} chars]")


if __name__ == "__main__":
    main()
