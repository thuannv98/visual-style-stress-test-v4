"""Build every SVG, then check the style rules on the files.

    python3 scripts/build_and_validate.py
"""
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "validator"))
from validate_svg import TOKENS, check  # noqa: E402

from shapely.geometry import LineString, Point, Polygon  # noqa: E402

PAL, ST = TOKENS["palette"], TOKENS["strokes"]
MAPS = {"data/map_austronesia.json": "frames/frame1_austronesia", "data/map_zheng_he.json": "frames/demo_zheng_he"}


def project(lon, lat, p):
    m = TOKENS["layout"]["frame_margin"]
    lon = lon + 360 if lon < 0 and p["lon_max"] > 180 else lon
    return (round(m + (lon - p["lon_min"]) / (p["lon_max"] - p["lon_min"]) * (p["canvas_width"] - 2 * m), 1),
            round(m + (p["lat_max"] - lat) / (p["lat_max"] - p["lat_min"]) * (p["canvas_height"] - 2 * m), 1))


def build_map(data, stem):
    """The still artwork of a map. Hatch and labels are added by MapScene."""
    p, wb = data["projection"], TOKENS["woodblock"]
    w, h, m = p["canvas_width"], p["canvas_height"], TOKENS["layout"]["frame_margin"]
    d = lambda pts, end="": "M" + "L".join(f"{x} {y}" for x, y in (project(*q, p) for q in pts)) + end
    fills = "".join(f'<path id="fill_{l["id"]}" d="{d(l["coords"], "Z")}" fill="{PAL["shell_white"]}"/>\n' for l in data["landmasses"])
    lines = f'<rect x="{m}" y="{m}" width="{w - 2 * m}" height="{h - 2 * m}" stroke="{PAL["ink_black"]}" stroke-width="{ST["primary"]}"/>\n'
    lines += "".join(f'<path id="land_{l["id"]}" d="{d(l["coords"], "Z")}" stroke="{PAL["ink_black"]}" stroke-width="{ST["detail" if l["size"] == "small" else "primary"]}"/>\n'
                     for l in data["landmasses"])
    for r in data["routes"]:
        dash = f' stroke-dasharray="{TOKENS["motion"]["dash_pattern"]}"' if r.get("is_dashed", True) else ""
        lines += f'<path id="{r["id"]}" d="{d(r["waypoints"])}" stroke="{PAL["vermilion"]}" stroke-width="{ST["primary"]}"{dash}/>\n'
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
    lg = '<g id="line" fill="none" stroke-linecap="round" stroke-linejoin="round">\n'
    out = {"_fill": f'<g id="fill">\n{fills}</g>\n', "_line": f"{lg}{lines}</g>\n",
           "": f'<rect width="{w}" height="{h}" fill="{PAL["paper"]}"/>\n<g id="fill" transform="translate({wb["offset_x"]} {wb["offset_y"]})">\n{fills}</g>\n{lg}{lines}</g>\n'}
    for suffix, body in out.items():
        with open(stem + suffix + ".svg", "w", encoding="utf-8") as f:
            f.write(head + body + "</svg>\n")


def route_on_land(data):
    """How far each route runs over land, ignoring 45 px around the named stops."""
    p = data["projection"]
    stops = [Point(project(m["lon"], m["lat"], p)).buffer(45) for m in data["milestones"]]
    ok = True
    for r in data["routes"]:
        path = LineString([project(*q, p) for q in r["waypoints"]])
        for s in stops:
            path = path.difference(s)
        n = sum(path.intersection(Polygon([project(*q, p) for q in l["coords"]]).buffer(0)).length
                for l in data["landmasses"] if len(l["coords"]) > 8)
        ok = ok and n < 12
        print(f"  [{'ĐẠT' if n < 12 else 'TRƯỢT'}] Tuyến '{r['id']}' chạy trên đất liền {n:.0f} px")
    return ok


if __name__ == "__main__":
    good = True
    for src, stem in MAPS.items():
        data = json.load(open(src, encoding="utf-8"))
        build_map(data, stem)
        print(f"=== DỮ LIỆU BẢN ĐỒ: {src} ===")
        good = route_on_land(data) and good
    for script in sorted(glob.glob("illustration/frame*.py") + glob.glob("illustration/beat*.py") + ["illustration/hokulea.py"] + glob.glob("illustration/character_sheet.py")):
        subprocess.run([sys.executable, script], check=True)
    for svg in sorted(glob.glob("frames/**/*.svg", recursive=True)):
        good = check(os.path.abspath(svg)) and good
    print("\n=> TỔNG KẾT:", "ĐẠT" if good else "TRƯỢT")
    sys.exit(0 if good else 1)
