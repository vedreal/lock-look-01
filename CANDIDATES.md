# Candidates scored vs judge rubric (each /10: 1 on-topic reusable formula, 2 character consistency, 3 sound/lip-sync, 4 visual quality, 5 reusability/clarity)

| # | Concept | 1 | 2 | 3 | 4 | 5 | Total |
|---|---|---|---|---|---|---|---|
| A | Numbered LOCK/SHOT/CONTINUITY/SOUND/FINISH/FIX checklist, verbatim anchor, defaults (.7-.9 ref, 140wpm, -18dB, export spec) | 10 | 10 | 9 | 9 | 10 | 48 |
| B | Prompt-template-first, slots + negative, thin sound/finish | 9 | 8 | 7 | 6 | 10 | 40 |
| C | Character-bible-first (sheet/anchors deep, workflow light) | 9 | 10 | 7 | 7 | 8 | 41 |
| D | Sound-first (voice clone, timing, mix deep; character thin) | 8 | 7 | 10 | 6 | 7 | 38 |
| E | QC/finish-first (upscale/interpolate/export deep; sound thin) | 8 | 7 | 6 | 10 | 7 | 38 |
| F | Worked story example following Milo through scenes | 7 | 8 | 6 | 5 | 6 | 32 |

Winner: A. It is the only candidate covering every rubric item with checkable defaults inside 1,000 chars: reference sheet + verbatim identity anchor (face/hair/outfit/palette/proportions), shot template with negative prompt, seed/ref/LoRA + wardrobe/prop/bg + last-frame transitions, one voice profile + dialogue timing + lip-sync + cued ambience/music/SFX, deflicker/inpaint/interpolation/upscale/export, and a troubleshooting FIX line. B/C lose on sound or finish (criterion 1: dropping sound/finish loses); D/E each drop a whole criterion; F wastes characters on narrative a first-time creator cannot reuse verbatim.
