import os

ENTRY = """REUSE: 1 LOCK: Sheet front/side/back, 6 expressions, 3 poses, palette. Anchor verbatim: 'Milo,9, round face, teal bob, amber eyes, cheek freckle, mustard hoodie, navy shorts, red sneakers, 4-head proportions, flat 2D.'
2 SHOT: '[anchor]+[action/expression]+[set/props]+[camera/move/framing]+[light]+[style]' Negative:'new face/hair/outfit, extra fingers, morph, text, watermark.'
3 CONTINUITY: Same seed, ref/LoRA-adapter .7-.9, wardrobe/prop/bg plates; start from prior last frame; match eyeline/direction; 1 change/retry; log seed/prompt.
4 SOUND: One voice clone/profile (age/pitch/accent/pace); dialogue first, 140wpm, .3s pauses; lip-sync waveform/visemes; ambience low, music -18dB under voice, SFX on visible contact.
5 FINISH: Deflicker/denoise, inpaint hand/face drift, 24>48fps pans only, upscale 2x last, grade to palette. Export 1080x1920 H.264 24fps 16Mbps, AAC320k, -14LUFS.
FIX: drift>raise ref/lower motion; outfit swap>anchor+still; lip lag>shift ±2f; flicker>lock seed/light."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
