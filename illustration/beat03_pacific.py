"""Beat 3: the outline of North America laid over East Polynesia, at the same true scale.

Both are drawn with an equal-area projection (Lambert azimuthal), each centred on itself, so
the areas can be compared. A flat world map would make North America far too large.
"""
import math
import os
import sys

from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.ops import transform, unary_union

from svgkit import DETAIL, H, INDIGO, INK, OUTLINE, PAPER, RED, SHELL, W, Part, hatch, rect, write_layers

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
from build_land import natural_earth  # noqa: E402

KM = 1 / 9.4                    # pixels per kilometre, for both
SEA_AT, SEA_PX = (-151, -13), (960, 560)
NA_AT, NA_PX = (-97, 47), (960, 540)
MARGIN = 60


def laea(at, px):
    lo0, la0 = math.radians(at[0]), math.radians(at[1])

    def f(lon, lat, z=None):
        lo, la = math.radians(lon), math.radians(lat)
        c = 1 + math.sin(la0) * math.sin(la) + math.cos(la0) * math.cos(la) * math.cos(lo - lo0)
        k = 6371 * math.sqrt(2 / max(c, 1e-6)) * KM
        return (px[0] + k * math.cos(la) * math.sin(lo - lo0), px[1] - k * (math.cos(la0) * math.sin(la) - math.sin(la0) * math.cos(la) * math.cos(lo - lo0)))
    return f


def far(g, at):
    """Angle in degrees between a shape's middle and a point."""
    c = g.representative_point()
    a, b, d = math.radians(c.y), math.radians(at[1]), math.radians(c.x - at[0])
    return math.degrees(math.acos(max(-1, min(1, math.sin(a) * math.sin(b) + math.cos(a) * math.cos(b) * math.cos(d)))))


def project(g, f):
    pts = []
    ring = list(g.exterior.coords)
    for a, b in zip(ring, ring[1:]):
        n = max(1, int(math.dist(a, b) / 2))
        pts += [f(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    return Polygon(pts).buffer(0)


def tidy(g, close, open_, tol):
    g = g.buffer(close, join_style=2).buffer(-close, join_style=2).buffer(-open_).buffer(open_)
    g = max(getattr(g, "geoms", [g]), key=lambda q: q.area)
    return Polygon(g.exterior).simplify(tol)


def polys(g):
    return [q for q in getattr(g, "geoms", [g]) if q.geom_type == "Polygon" and q.area > 0]


def pacific():
    f, frame = laea(SEA_AT, SEA_PX), rect(MARGIN, MARGIN, W - 2 * MARGIN, H - 2 * MARGIN)
    coast, dots = [], []
    for g in natural_earth("10m"):
        if g.is_empty or far(g, SEA_AT) > 75 and g.area < 400:
            continue
        if g.area > 400:        # a continent: keep only the part near the frame, or it wraps round
            g = g.intersection(unary_union([box(-180, -60, -60, 72), box(110, -60, 180, 72)]))
        for q in polys(g):
            p = project(q, f)
            if not p.intersects(frame):
                continue
            c = q.representative_point()
# Hawaii, then the Line, Cook, Society, Austral, Tuamotu, Marquesas and Pitcairn groups, and Rapa Nui
            east = (c.y >= 15 and -180 <= c.x < -154) or (-30 < c.y < 15 and -168 < c.x < -108 and not (c.y > 7 and c.x > -150) and not (c.y < -8 and c.x < -167) and not (c.y < 0 and c.x < -163.5 and c.y > -17))
            if p.area > 700:
                coast += polys(tidy(p, 4, 2, 2).intersection(frame))
            elif p.area > 60:
                coast += polys(p.simplify(1).intersection(frame))
            elif frame.buffer(-20).contains(p.centroid):
                dots.append((p.centroid, east))
    # one dot for islands that would print on top of each other
    kept = []
    for c, east in sorted(dots, key=lambda d: not d[1]):
        if all(c.distance(k) > 13 for k, _ in kept):
            kept.append((c, east))
    print("islands in the data:", len(dots), "dots drawn:", len(kept))
    parts = [Part("sea", frame, details=[(hatch(frame, 34), DETAIL, INDIGO)])]
    parts += [Part(f"coast_{i}", g, fill=SHELL, stroke=OUTLINE if g.buffer(-11).area > 0 else DETAIL) for i, g in enumerate(coast)]
# small islands outside East Polynesia are left out, so every dot on screen is one the script counts
    return parts, [Part(f"island_{i}", c.buffer(5), fill=INK, stroke=0) for i, (c, e) in enumerate(kept) if e]


def north_america():
    f = laea(NA_AT, NA_PX)
    out = []
    for g in natural_earth("50m"):
        mid = None if g.is_empty else g.representative_point()
        if mid is None or (mid.x > -60 and mid.y > 59):      # Greenland is left out, and the area below says so
            continue
        if g.area > 400 and far(g, NA_AT) < 60:
            # cut at the Panama and Colombia border
            g = g.intersection(Polygon([(-179, 80), (-50, 80), (-50, 25), (-76, 12), (-77.3, 8.6), (-78.2, 7), (-90, 5), (-179, 40)]))
        elif not (far(g, NA_AT) < 45 and g.area > 12 and -170 < g.representative_point().x < -15 and g.representative_point().y > 17):
            continue
        for q in polys(g):
            p = project(q, f)
            if p.area > 500:
                out.append(tidy(p, 7, 5, 2.5))
    print("North America without Greenland, million km2:", round(sum(p.area for p in out) / KM ** 2 / 1e6, 1))
    return [Part(f"north_america_{i}", g.buffer(0), stroke=0, details=[(g.boundary, OUTLINE, RED, "free")]) for i, g in enumerate(out)]


if __name__ == "__main__":
    sea, islands = pacific()
    write_layers("beats/beat03", {"sea": sea, "islands": islands, "north_america": north_america()}, amp=.4, pad={"north_america": 300})
