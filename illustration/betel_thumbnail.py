"""The betel thumbnail: the film's first picture with three words. Heavier lines than the film, as it is seen very small.

    python3 illustration/betel_thumbnail.py <output .svg> [--green]      (then draw it at 1280 x 720)
"""
import base64
import glob
import os
import sys

from beat_betel import WALL, offering, refusing
from svgkit import H, INK, PAPER, ROOT, W, compile_scene

font = base64.b64encode(open(glob.glob(os.path.join(ROOT, "node_modules/@fontsource/gelasio/files/gelasio-latin-700-normal.woff2"))[0], "rb").read()).decode()
parts = [WALL] + offering(520, 700, .82) + refusing(1540, 560, 1.06, 8)
for p in parts:
    if not p.fill and p.stroke and p.shape.area > 1:
        p.fill = PAPER
    p.stroke *= 1.5
    p.details = [(d[0], d[1] * 1.5, *d[2:]) for d in p.details]
layers, _ = compile_scene(parts, 1.0)
fills, lines = "".join(x for _, x, _ in layers), "".join(x for _, _, x in layers)
words = f'<text x="60" y="235" font-family="Gelasio" font-weight="700" font-size="196" fill="{INK}">Don\u2019t say no</text>'
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs><style>@font-face{{font-family:Gelasio;font-weight:700;src:url(data:font/woff2;base64,{font})}}</style></defs>'
            f'<rect width="{W}" height="{H}" fill="{PAPER}"/><g>{fills}</g><g fill="none" stroke-linecap="round" stroke-linejoin="round">{lines}</g>{words}</svg>')
