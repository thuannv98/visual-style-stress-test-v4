"""Style rules that can be read from the SVG files themselves.

    python3 validator/validate_svg.py frames/frame3_exam.svg [more.svg ...]

Label positions are not checked here: scripts/check_motion.mjs measures them on real frames.
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKENS = json.load(open(os.path.join(ROOT, "config", "style-tokens.json"), encoding="utf-8"))
PAL = {k: v.upper() for k, v in TOKENS["palette"].items()}
FORBIDDEN = {"linearGradient", "radialGradient", "filter", "image", "feGaussianBlur", "use", "foreignObject"}


def tint(c):
    k, p = TOKENS["tint_percent"] / 100, PAL["paper"]
    return "#%02X%02X%02X" % tuple(round(int(c[i:i + 2], 16) * k + int(p[i:i + 2], 16) * (1 - k)) for i in (1, 3, 5))


COLOURS = set(PAL.values()) | {tint(c) for c in PAL.values()} | {"NONE"}
STROKES = {float(TOKENS["strokes"]["primary"]), float(TOKENS["strokes"]["detail"])}


def check(path):
    bad = {k: set() for k in ("Bảng màu (6 màu và bản nhạt 60%)", "Hai độ dày nét (8 và 3 px)", "Không gradient, blur, ảnh nhúng",
                              "Không có chữ trong hình", "Lớp nét chỉ có nét, lớp màu chỉ có màu")}
    colour, width, tags, text, split = bad.values()
    for e in ET.parse(path).getroot().iter():
        tag = e.tag.split("}")[-1]
        if tag in FORBIDDEN:
            tags.add(tag)
        if tag in ("text", "tspan"):
            text.add("".join(e.itertext())[:30])
        a = dict(e.attrib)
        a.update(re.findall(r"([\w-]+)\s*:\s*([^;]+)", a.get("style", "")))
        for prop in ("fill", "stroke"):
            c = a.get(prop)
            if c and not c.startswith("url(") and c.upper() not in COLOURS:
                colour.add(c)
        w = a.get("stroke-width")
        if w and float(re.sub("px$", "", w)) not in STROKES:
            width.add(w)
        if path.endswith("_fill.svg") and "stroke" in a or path.endswith("_line.svg") and a.get("fill", "none") != "none":
            split.add(tag)
    print(f"=== LUẬT PHONG CÁCH: {os.path.relpath(path, ROOT)} ===")
    for name, hits in bad.items():
        print(f"  [{'TRƯỢT' if hits else 'ĐẠT'}] {name}" + (f": {', '.join(sorted(hits))}" if hits else ""))
    return not any(bad.values())


if __name__ == "__main__":
    results = [check(os.path.abspath(p)) for p in sys.argv[1:]]
    sys.exit(0 if results and all(results) else 1)
