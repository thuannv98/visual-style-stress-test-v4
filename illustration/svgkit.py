"""Small drawing kit for the illustrated frames (cutaway, people, architecture).

Parts are painted back to front, but the output is planar like a real woodblock set:
every fill and every line is clipped by whatever stands in front of it. That is why the
colour block and the line block can be delivered as two independent files and shifted
against each other without hidden lines showing through.
"""
import json
import math
import os

from shapely import affinity
from shapely.geometry import (GeometryCollection, LineString, MultiLineString,
                              MultiPolygon, Point, Polygon, box)
from shapely.ops import unary_union

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "config", "style-tokens.json"), encoding="utf-8") as f:
    TOKENS = json.load(f)

PAL = TOKENS["palette"]
OUTLINE = TOKENS["strokes"]["primary"]
DETAIL = TOKENS["strokes"]["detail"]
W, H = TOKENS["canvas"]["viewportWidth"], TOKENS["canvas"]["viewportHeight"]


def tint(name):
    """The flat 60% version of a palette colour, resolved over paper to a solid hex."""
    c, p = PAL[name], PAL["paper"]
    mix = [round(int(c[i:i + 2], 16) * .6 + int(p[i:i + 2], 16) * .4) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(mix)


PAPER, INK, RED = PAL["paper"], PAL["ink_black"], PAL["vermilion"]
OCHRE, INDIGO, SHELL = PAL["ochre"], PAL["indigo"], PAL["shell_white"]
OCHRE_L, INDIGO_L, INK_L = tint("ochre"), tint("indigo"), tint("ink_black")


# ---------- shapes ----------

def curve(pts, closed=False, step=3):
    """Catmull-Rom through pts. A point given as (x, y, 'c') is a hard corner."""
    corner = [len(p) > 2 for p in pts]
    p = [(float(q[0]), float(q[1])) for q in pts]
    n, out = len(p), []
    for i in range(n if closed else n - 1):
        a, b = p[i], p[(i + 1) % n]
        before = p[i - 1] if (i or closed) and not corner[i] else a
        after = p[(i + 2) % n] if (i + 2 < n or closed) and not corner[(i + 1) % n] else b
        k = max(2, int(math.dist(a, b) / step))
        for j in range(k):
            t = j / k
            out.append(tuple(
                .5 * (2 * a[d] + (b[d] - before[d]) * t
                      + (2 * before[d] - 5 * a[d] + 4 * b[d] - after[d]) * t * t
                      + (3 * a[d] - before[d] - 3 * b[d] + after[d]) * t ** 3) for d in (0, 1)))
    if not closed:
        out.append(p[-1])
    return out


def blob(pts):
    return Polygon(curve(pts, closed=True)).buffer(0)


def poly(pts):
    return Polygon(pts).buffer(0)


def rect(x, y, w, h):
    return box(x, y, x + w, y + h)


def ellipse(cx, cy, rx, ry, rot=0):
    return affinity.rotate(affinity.scale(Point(cx, cy).buffer(1, 32), rx, ry), rot, origin=(cx, cy))


def limb(pts, w0, w1=None):
    """A tapering tube along pts, for sleeves and legs."""
    w1 = w0 if w1 is None else w1
    c = curve(pts, step=6)
    n = len(c) - 1
    discs = [Point(q).buffer((w0 + (w1 - w0) * i / n) / 2, 12) for i, q in enumerate(c)]
    return unary_union([unary_union([a, b]).convex_hull for a, b in zip(discs, discs[1:])])


def line(*pts, smooth=False):
    return LineString(curve(pts) if smooth else pts)


def hatch(shape, gap=22, angle=45):
    """Parallel detail lines at 45 degrees, the only shading the style guide allows."""
    x0, y0, x1, y1 = shape.bounds
    cx, cy, r = (x0 + x1) / 2, (y0 + y1) / 2, math.hypot(x1 - x0, y1 - y0) / 2 + gap
    rows = [LineString([(cx - r, cy + k * gap), (cx + r, cy + k * gap)])
            for k in range(-int(r / gap) - 1, int(r / gap) + 2)]
    return affinity.rotate(MultiLineString(rows), -angle, origin=(cx, cy)).intersection(shape)


# ---------- hand wobble ----------

def _field(x, y):
    dx = math.sin(x * .021 + y * .013) + .6 * math.sin(x * .047 - y * .058 + 1.7)
    dy = math.sin(y * .019 - x * .015 + .8) + .6 * math.sin(y * .053 + x * .041 + 3.1)
    return dx, dy


def wobble(g, amp):
    """One displacement field for the whole frame, so shared edges stay shared."""
    if not amp or g.is_empty:
        return g
    from shapely import segmentize, transform
    import numpy as np
    return transform(segmentize(g, 14), lambda a: a + amp * np.array([_field(x, y) for x, y in a]))


# ---------- scene ----------

class Part:
    def __init__(self, pid, shape, fill=None, stroke=OUTLINE, details=(), dashed=False, color=INK):
        self.id, self.shape, self.fill, self.stroke = pid, shape, fill, stroke
        # details: (geometry, width, colour[, "free"]); clipped to the part unless "free"
        self.details, self.dashed, self.color = list(details), dashed, color

    def moved(self, fn):
        q = Part(self.id, fn(self.shape), self.fill, self.stroke, [], self.dashed, self.color)
        q.details = [(fn(d[0]),) + tuple(d[1:]) for d in self.details]
        return q


def fuse(parts, pid, details=()):
    """Join parts that share a fill into one silhouette, e.g. a sleeve across the elbow."""
    q = Part(pid, unary_union([p.shape for p in parts]), parts[0].fill, parts[0].stroke)
    q.details = [d for p in parts for d in p.details] + list(details)
    return q


def place(parts, x=0, y=0, scale=1, flip=False, prefix="", stroke=None):
    """Move a group drawn around a local origin. Stroke widths do not scale; small or
    far figures can be switched to the detail width with `stroke`."""
    def fn(g):
        g = affinity.scale(g, -scale if flip else scale, scale, origin=(0, 0))
        return affinity.translate(g, x, y)
    out = [p.moved(fn) for p in parts]
    for p in out:
        p.id = prefix + p.id
        if stroke and p.stroke:
            p.stroke = stroke
    return out


def _polys(g):
    if g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    return [q for s in getattr(g, "geoms", []) for q in _polys(s)]


def _lines(g):
    if g.is_empty:
        return []
    if g.geom_type in ("LineString", "LinearRing"):
        return [g] if g.length > 1.5 else []
    if g.geom_type in ("MultiLineString", "GeometryCollection"):
        from shapely.ops import linemerge
        ls = [s for s in g.geoms if s.geom_type in ("LineString", "LinearRing")]
        m = linemerge(ls) if len(ls) > 1 else (ls[0] if ls else GeometryCollection())
        return [q for q in getattr(m, "geoms", [m]) if q.length > 1.5]
    return []


def _d(coords, close=False):
    s = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in coords)
    return s + ("Z" if close else "")


def _poly_d(g):
    out = []
    # Trap by .8 px, as printers do, so neighbouring flat colours never show a hairline gap.
    for q in _polys(g.buffer(.8).simplify(.25)):
        if q.area < 5:
            continue
        for ring in [q.exterior, *q.interiors]:
            out.append(_d(list(ring.coords)[:-1], True))
    return "".join(out)


def _line_d(g):
    out = []
    for q in _lines(g.simplify(.25)):
        c = list(q.coords)
        closed = c[0] == c[-1] and len(c) > 3
        out.append(_d(c[:-1] if closed else c, closed))
    return "".join(out)


def compile_scene(parts, amp=1.3, occlude=True):
    """Return [(part id, fill svg, line svg)] back to front, plus the planar geometry."""
    front, out, geo = GeometryCollection(), [], []
    for p in reversed(parts):
        shape = wobble(p.shape, amp)
        if p.shape.area > 0 and not shape.is_valid:  # the wobble can fold a very fine coastline over itself
            shape = shape.buffer(0)
        cut = (lambda g: g.difference(front)) if occlude else (lambda g: g)
        fills, lines = [], []
        vis = cut(shape)
        if p.fill:
            d = _poly_d(vis)
            if d:
                fills.append(f'<path d="{d}" fill="{p.fill}" fill-rule="evenodd"/>')
                geo.append((p.id, p.fill, vis))
        for det in p.details:
            g, width, color = wobble(det[0], amp), det[1], det[2]
            free = len(det) > 3
            if g.geom_type in ("Polygon", "MultiPolygon"):
                g = cut(g if free else g.intersection(shape))
                d = _poly_d(g)
                if d:
                    fills.append(f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>')
                    geo.append((p.id, color, g))
                continue
            d = _line_d(cut(g if free else g.intersection(shape)))
            if d:
                lines.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}"/>')
        if p.stroke:
            d = _line_d(cut(shape.boundary))
            if d:
                dash = f' stroke-dasharray="{TOKENS["motion"]["dash_pattern"]}"' if p.dashed else ""
                lines.append(f'<path d="{d}" stroke="{p.color}" stroke-width="{p.stroke}"{dash}/>')
        out.append((p.id, "".join(fills), "".join(lines)))
        if occlude and not shape.is_empty and shape.geom_type in ("Polygon", "MultiPolygon"):
            front = unary_union([front, shape])
    return out[::-1], geo


HEAD = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
LINE_G = '<g id="line" fill="none" stroke-linecap="round" stroke-linejoin="round">'


def write(name, parts, amp=1.3, folder="frames", pad=0):
    """pad: extra pixels drawn round the frame, for artwork that moves."""
    layers, geo = compile_scene(parts, amp)
    fill = "".join(f'<g id="{i}_fill">{f}</g>\n' for i, f, _ in layers if f)
    lin = "".join(f'<g id="{i}_line">{s}</g>\n' for i, _, s in layers if s)
    wb = TOKENS["woodblock"]
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    path = os.path.join(ROOT, folder, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    files = {
        "_fill": f'{HEAD}\n<g id="fill">\n{fill}</g>\n</svg>\n',
        "_line": f'{HEAD}\n<style>path{{vector-effect:non-scaling-stroke}}</style>\n{LINE_G}\n{lin}</g>\n</svg>\n',
        "": f'{HEAD}\n<rect id="paper" width="{W}" height="{H}" fill="{PAPER}"/>\n'
            f'<g id="fill" transform="translate({wb["offset_x"]} {wb["offset_y"]})">\n{fill}</g>\n{LINE_G}\n{lin}</g>\n</svg>\n',
    }
    for suffix, text in files.items():
        if pad:
            text = text.replace(f'viewBox="0 0 {W} {H}"', f'viewBox="{-pad} {-pad} {W + 2 * pad} {H + 2 * pad}"')
            text = text.replace(f'width="{W}" height="{H}">', f'width="{W + 2 * pad}" height="{H + 2 * pad}">', 1)
        with open(path + suffix + ".svg", "w", encoding="utf-8") as f:
            f.write(text)
    return geo


def write_layers(folder, layers, amp=1.0, pad=None):
    """Separate artwork for things that move or appear on their own.

    Each layer is planar inside itself. Bare paper areas (skin) are filled with paper so a
    layer hides what is behind it.
    """
    for name, parts in layers.items():
        for p in parts:
            if not p.fill and p.stroke and p.shape.area > 0:
                p.fill = PAPER
        write(f"{folder}/{name}", parts, amp, pad=(pad or {}).get(name, 0))
