"""The teeth thumbnail: the film's face with black teeth beside two words. No text smaller than the title words.

    python3 illustration/teeth_thumbnail.py <output .svg>      (then draw it at 1280 x 720)
"""
import base64
import glob
import os
import sys

from smiles import BLACK, bust, head
from svgkit import H, INK, PAPER, ROOT, W, compile_scene, place

font = base64.b64encode(open(glob.glob(os.path.join(ROOT, "node_modules/@fontsource/gelasio/files/gelasio-latin-700-normal.woff2"))[0], "rb").read()).decode()
K, X, Y = 2.25, 475, 430
parts = place(bust(), X, Y, K) + place(head(BLACK, eye="smile", smile=.92), X, Y, K)
for p in parts:
    if not p.fill and p.stroke and p.shape.area > 1:
        p.fill = PAPER
    p.stroke *= 1.5                                        # seen at 120 px wide, so heavier lines than the film
    p.details = [(d[0], d[1] * 1.5, *d[2:]) for d in p.details]
layers, _ = compile_scene(parts, 1.0)
fills, lines = "".join(x for _, x, _ in layers), "".join(x for _, _, x in layers)
words = "".join(f'<text x="1452" y="{y}" font-family="Gelasio" font-weight="700" font-size="{s}" fill="{INK}" text-anchor="middle">{t}</text>' for t, y, s in (("On", 440, 230), ("purpose", 655, 195)))
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs><style>@font-face{{font-family:Gelasio;font-weight:700;src:url(data:font/woff2;base64,{font})}}</style></defs>'
            f'<rect width="{W}" height="{H}" fill="{PAPER}"/><g>{fills}</g><g fill="none" stroke-linecap="round" stroke-linejoin="round">{lines}</g>{words}</svg>')
