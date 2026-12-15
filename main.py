from pathlib import Path

ENTRY = """ONE FORMULA, SAME FACE
LOCK (never edit): MARA VOSS,34, oval face, strong jaw, left-cheek mole, amber eyes, dark bob+silver streak, right-brow scar. Style: soft 3D manhua, teal/amber palette. Light: warm key 45°L, cool fill, hair rim.
TEMPLATE: [LOCK] POSE={standing,3/4,chin level} WARDROBE={charcoal blazer,white tee} CAMERA={85mm,eye-level,med close-up} SCENE={rainy neon alley}; no redesign/age change.
SAME MARA, 3 SCENES (slots only):
1 Alley, defaults: mole/scar/streak read; teal reflections, warm key holds.
2 Café POSE=seated,hands on cup WARDROBE=cream knit CAMERA=50mm waist-up SCENE=sunlit café: same jaw/eyes, window=warm key, palette fixed.
3 Rooftop POSE=walking to camera WARDROBE=long coat CAMERA=35mm full-body SCENE=dusk rooftop: still Mara far off, amber rim, teal sky.
CHECK: □mole L/scar R/streak side? □jaw/eyes/age vs ref (drift)? □key dir/temp fits source (light mismatch)? □teal/amber/neutrals only (palette creep)? □crop/hands clean? Fail=regenerate, change 1 slot.
"""

def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        local = Path(__file__).parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")
    print(f"[{len(ENTRY)} chars]")

if __name__ == "__main__":
    main()
