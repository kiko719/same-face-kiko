# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/kiko719/same-face-kiko/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/kiko719/same-face-kiko/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

One reusable AI image formula that locks face, style, and light: named slots with defaults, one named character (Mira Vale) shown in three scenes, and a checkable quality checklist for likeness drift, light mismatch, and palette creep.

## Output

986 / 1000 characters:

```
ONE FORMULA, SAME FACE
LOCK: [FACE]=Mira Vale,34, oval, amber eyes, left-cheek mole; [HAIR]=black bob, blunt fringe, silver streak right; [MARK]=scar through right brow; [OUTFIT]=mustard trench, teal scarf, brass key pendant; [PALETTE]=mustard/teal/rust/cream.
PIN: [MEDIUM]=35mm film, fine grain, matte skin; [LIGHT]=3200K warm key left 45deg, teal rim right; [CONTRAST]=low, lifted blacks, no HDR.
USE: '[FACE],[HAIR],[MARK], wearing [OUTFIT], [SCENE=rainy Lisbon tram stop], [ACTION=holding ticket, gaze left], [LENS=50mm f/2.8], [MEDIUM],[LIGHT],[PALETTE]. Same person always.'
3 SCENES (swap SCENE/ACTION only): 1 Lisbon tram, ticket in hand. 2 Night market, tasting skewer. 3 Snowy cabin porch, lantern in hand.
NEGATIVE: new/younger face, long hair, missing mole/scar, blue coat, extra fingers, plastic skin, harsh flash, oversaturated.
CHECK: 1 drift mole+scar? 2 bob/streak side? 3 palette creep/new hues? 4 light key left/rim right? 5 grain=scene1? NO=regenerate, 1 slot only.
```

## Run

Stdlib only, Python 3:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/same-face-test python3 -P -s main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`), validates 1-1000 characters, reads it back, and prints the entry with its character count.
