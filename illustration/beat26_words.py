"""Beat 26: the hand of beat 1 beside four small map cards. Each finger fills as a place says its word for five.

The cards follow the order of the narration, each at its own scale. There is no map joining them.
"""
import os
import sys

from shapely import affinity
from shapely.geometry import box

from beat01_hand import HAND, creases, filled
from svgkit import DETAIL, INDIGO, INK, OCHRE, OUTLINE, PAPER, RED, ROOT, SHELL, Part, ellipse, hatch, rect, write_layers

sys.path.insert(0, os.path.join(ROOT, "scripts"))
from build_land import natural_earth  # noqa: E402

SHIFT = 300
# name: card x, y, width, height; west edge, north edge, pixels per degree; the place; whether only the main island is drawn
CARDS = {"taiwan": ((90, 90, 330, 330), (118.7, 26.1, 70), (120.8, 23.7), True),
         "malay": ((480, 90, 330, 330), (99.4, 6.3, 56), (102.2, 4.2), False),
         "madagascar": ((130, 570, 310, 330), (40.8, -10.6, 20), (46.8, -19.5), True),
         "rapa_nui": ((1530, 600, 260, 240), (-109.53, -26.98, 720), (-109.35, -27.12), True)}


def moved(parts):
    return [p.moved(lambda g: affinity.translate(g, SHIFT, 0)) for p in parts]


def card(name):
    """A framed window with sea hatching and the coast at that place, and the place's mark."""
    (x, y, w, h), (lon, lat, k), (plon, plat), one = CARDS[name]
    frame = rect(x, y, w, h)
    view = box(lon, lat - h / k, lon + w / k, lat)
    land = []
    raw = list(natural_earth("10m" if name == "rapa_nui" else "50m"))
    for g in raw + [affinity.translate(g, dx, 0) for g in raw for dx in (-360, 360)]:      # Asia's ring is unrolled past 180
        if g.intersects(view):
            q = affinity.affine_transform(g.intersection(view), [k, 0, 0, -k, x - lon * k, y + lat * k])
            land += [p.simplify(2.5) for p in getattr(q, "geoms", [q]) if p.geom_type == "Polygon" and p.area > 250]
    land.sort(key=lambda p: -p.area)
    parts = [Part("sea", frame, fill=PAPER, stroke=0, details=[(hatch(frame, 34), DETAIL, INDIGO)])]
    parts += [Part(f"land_{i}", p, fill=SHELL, stroke=OUTLINE if p.buffer(-11).area > 0 else DETAIL) for i, p in enumerate(land[:1] if one else land)]
    parts.append(Part("frame", rect(0, 0, 1, 1), stroke=0, details=[(frame.boundary, OUTLINE, INK, "free")]))
    return parts, [Part("place", ellipse(x + (plon - lon) * k, y + (lat - plat) * k, 17, 17), fill=OCHRE)]


if __name__ == "__main__":
    layers = {"hand": moved([Part("hand_paper", HAND, fill=PAPER, stroke=0)]),
              "hand_lines": moved([Part("hand", HAND.buffer(-1), stroke=0, details=[(HAND.boundary, OUTLINE, INK, "free")] + creases())])}
    for i in range(5):
        layers[f"finger_{i}_new"] = moved(filled(i, RED))
        layers[f"finger_{i}"] = moved(filled(i, OCHRE))
    layers["cards"] = []
    for name in CARDS:
        window, layers[f"place_{name}"] = card(name)
        layers["cards"] += window
    write_layers("beats/beat26", layers)
