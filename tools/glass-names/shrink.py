# Shrinks the big PNGs from render.mjs into the small WebP pictures the game uses (glass/),
# and prints the manifest that goes in index.html (const M=...).
import json, sys
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
man = json.load(open(f"{src}/manifest.json")); out = {}
for k, v in man.items():
    im = Image.open(f"{src}/{v['f']}.png").convert('RGBA'); w, h = im.size; s = 72 / 240
    im.resize((max(1, round(w * s)), round(h * s)), Image.LANCZOS).save(f"{dst}/{v['f']}.webp", 'WEBP', quality=85, alpha_quality=90, method=6)
    out[k] = [v['f'], v['h']]
print(json.dumps(out, separators=(',', ':'), ensure_ascii=False))
