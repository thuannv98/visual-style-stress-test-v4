"""Rebuild the coastlines in a map file from Natural Earth (public domain, via world-atlas).

    python3 scripts/build_land.py data/map_austronesia.json

Everything comes from the map file: the projection decides the area and the optional
"land" block sets the detail. Labels, routes and camera are left alone.
"""
import json
import sys

from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

MARGIN = 60


def natural_earth(res):
    topo = json.load(open(f"node_modules/world-atlas/land-{res}.json"))
    (sx, sy), (tx, ty) = topo["transform"]["scale"], topo["transform"]["translate"]
    arcs = []
    for a in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in a:
            x, y = x + dx, y + dy
            pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)

    def ring(ids):
        out = []
        for i in ids:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out += a[1:] if out else a
        return out
    for g in topo["objects"]["land"]["geometries"]:
        for p in ([g["arcs"]] if g["type"] == "Polygon" else g["arcs"]):
            r = ring(p[0])
            # unroll rings that cross the 180 degree line, such as Fiji
            for i in range(1, len(r)):
                while r[i][0] - r[i - 1][0] > 180:
                    r[i] = (r[i][0] - 360, r[i][1])
                while r[i][0] - r[i - 1][0] < -180:
                    r[i] = (r[i][0] + 360, r[i][1])
            if len(r) >= 4:
                yield Polygon(r).buffer(0)


def main(path):
    data = json.load(open(path, encoding="utf-8"))
    p, opt = data["projection"], data.get("land", {})
    kx = (p["canvas_width"] - 2 * MARGIN) / (p["lon_max"] - p["lon_min"])
    top = p.get("frame_top", MARGIN)
    ky = (p["canvas_height"] - top - p.get("frame_bottom", MARGIN)) / (p["lat_max"] - p["lat_min"])
    view = box(p["lon_min"], p["lat_min"], p["lon_max"], p["lat_max"])
    raw = list(natural_earth(opt.get("resolution", "50m")))
    raw += [affinity.translate(g, dx, 0) for g in raw for dx in (-360, 360)]
    # work in canvas pixels, so "too small to draw" means the same thing on every map
    to_px = lambda g: affinity.affine_transform(g, [kx, 0, 0, -ky, MARGIN - p["lon_min"] * kx, top + p["lat_max"] * ky])
    land = unary_union([to_px(g.intersection(view)) for g in raw if g.intersects(view)])
    tol, min_area = opt.get("simplify_px", 3), opt.get("min_area_px", 60)
    keep = [Point(MARGIN + ((lon + 360 if lon < 0 and p["lon_max"] > 180 else lon) - p["lon_min"]) * kx, top + (p["lat_max"] - lat) * ky)
            for lon, lat in opt.get("small_islands", [])]
    keep = [q for q in keep if to_px(view).buffer(-12).contains(q)]      # not outside a cropped frame
    items = []
    for g in getattr(land, "geoms", [land]):
        g = Polygon(g.exterior)
        # Fill inlets and drop spits narrower than the outline, or the line clots into black.
        close, open_ = opt.get("close_px", 0), opt.get("open_px", 0)
        if close and g.area > 4000:
            g = g.buffer(close, join_style=2).buffer(-close, join_style=2).buffer(-open_).buffer(open_)
            g = max(getattr(g, "geoms", [g]), key=lambda q: q.area)
            g = Polygon(g.exterior).intersection(to_px(view))
            g = max(getattr(g, "geoms", [g]), key=lambda q: q.area)
        if g.area < min_area:
            continue
        s = g.simplify(tol)
        if s.geom_type != "Polygon" or s.area < min_area * .5:
            continue
        # the 8 px outline is only for shapes that survive it
        size = "large" if s.buffer(-opt.get("outline_min_px", 14)).area > 0 else "small"
        items.append((s, size))
    for q in keep:
        # islands the video talks about but the scale would lose: a small dot-sized shape
        if not any(s.distance(q) < 6 for s, _ in items):
            items.append((q.buffer(opt.get("small_island_px", 7), 2), "small"))
    items.sort(key=lambda t: -t[0].area)
    back = lambda x, y: [round(p["lon_min"] + (x - MARGIN) / kx, 2), round(p["lat_max"] - (y - top) / ky, 2)]
    data["landmasses"] = [{"id": f"ne_{i:02d}", "size": size, "coords": [back(x, y) for x, y in list(s.exterior.coords)[:-1]]}
                          for i, (s, size) in enumerate(items)]
    dump(data, path)
    print(path, len(items), "shapes,", sum(len(s.exterior.coords) for s, _ in items), "points")


def dump(data, path):
    """Readable JSON: one line per landmass instead of one line per number."""
    land = data.pop("landmasses")
    text = json.dumps(data, ensure_ascii=False, indent=2)[:-2]
    text += ',\n  "landmasses": [\n' + ",\n".join("    " + json.dumps(l) for l in land) + "\n  ]\n}\n"
    open(path, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    for f in sys.argv[1:]:
        main(f)
