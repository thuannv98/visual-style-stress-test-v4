"""Beats 20, 21 and 22: Madagascar's links to southern Borneo, and a voyage nobody can trace."""
import math
import os
import sys

from shapely import affinity
from shapely.geometry import box
from shapely.ops import unary_union

from geo import projector
from svgkit import DETAIL, INDIGO, INK, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, ROOT, SHELL, Part, blob, ellipse, hatch, limb, line, place, poly, rect, write_layers

sys.path.insert(0, os.path.join(ROOT, "scripts"))
from build_land import natural_earth  # noqa: E402

free = lambda pid, *ds: Part(pid, rect(0, 0, 1, 1), stroke=0, details=[(*d, "free") for d in ds])


# ---------- beat 21 ----------
PANEL = (1010, 150, 820, 780)                      # x, y, width, height of the Borneo window
SCALE, LON0, LAT0 = 120, 111.4, 1.5                # pixels per degree and the window's top left corner
borneo = lambda lon, lat: (PANEL[0] + (lon - LON0) * SCALE, PANEL[1] + (LAT0 - lat) * SCALE)
LANGUAGE, DNA = borneo(115.1, -2.0), borneo(114.6, -3.32)      # Ma'anyan country, roughly; Banjarmasin
START = (430, 560)


def land(view, fn, tol):
    g = unary_union([p.intersection(box(*view)) for p in natural_earth("50m") if p.intersects(box(*view))])
    big = max(getattr(g, "geoms", [g]), key=lambda q: q.area)
    return poly(fn(big).exterior.coords).simplify(tol)


def madagascar():
    k = 44
    g = land((42, -27, 52, -11), lambda s: affinity.affine_transform(s, [k, 0, 0, -k, 330 - 46.7 * k, 560 - 18.8 * k]), 4)
    return [Part("madagascar", g, fill=SHELL)]


def window():
    x, y, w, h = PANEL
    frame = rect(x, y, w, h)
    g = land((LON0 - 1, LAT0 - h / SCALE - 1, LON0 + w / SCALE + 1, LAT0 + 1),
             lambda s: affinity.affine_transform(s, [SCALE, 0, 0, -SCALE, x - LON0 * SCALE, y + LAT0 * SCALE]), 4).intersection(frame)
    return [Part("sea", frame, fill=PAPER, details=[(hatch(frame, 34), DETAIL, INDIGO)]), Part("borneo", g, fill=SHELL),
            free("frame", (frame.boundary, OUTLINE, INK))]


def thread(end, bend):
    mid = ((START[0] + end[0]) / 2, (START[1] + end[1]) / 2 + bend)
    return [free("thread", (line(START, mid, end, smooth=True), OUTLINE, INK)), Part("end", ellipse(*end, 14, 14), fill=OCHRE, stroke=DETAIL)]


def speech(x, y):
    g = unary_union([ellipse(x, y, 62, 42), poly([(x - 46, y + 16), (x - 66, y + 56), (x - 10, y + 38)])])
    return [Part("speech", g, fill=OCHRE_L, details=[(line((x - 34, y + d), (x + e, y + d)), DETAIL, INK) for d, e in ((-14, 34), (0, 34), (14, 14))])]


def helix(x, y):
    a, b = ([(x + s * 30 * math.sin(t / 60 * 2 * math.pi), y - 75 + t * 1.5) for t in range(0, 101, 4)] for s in (1, -1))
    rungs = [(line(p, q), DETAIL, INK) for p, q in list(zip(a, b))[1::2] if abs(p[0] - q[0]) > 14]
    back = rect(x - 54, y - 90, 108, 180).buffer(8)
    return [Part("helix_card", back, fill=OCHRE_L, details=rungs + [(line(*a), OUTLINE, INK), (line(*b), OUTLINE, INK)])]


def gap():
    """The distance between the two answers: the one red thing in the scene."""
    (x0, y0), (x1, y1) = LANGUAGE, DNA
    n = math.dist(LANGUAGE, DNA)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    a, b = (x0 + ux * 28, y0 + uy * 28), (x1 - ux * 28, y1 - uy * 28)
    tick = lambda p: line((p[0] - uy * 20, p[1] + ux * 20), (p[0] + uy * 20, p[1] - ux * 20))
    return [free("gap", (line(a, b), OUTLINE, RED), (tick(a), OUTLINE, RED), (tick(b), OUTLINE, RED))]


# ---------- beat 22 ----------
def ship():
    """A sailing ship in the manner of the Borobudur reliefs, bow to the right, nobody on deck.

    From published descriptions: canted square sails with a lower boom, two-legged masts, a bowsprit
    sail, an outrigger shorter than the hull, a deckhouse and a quarter rudder. The hull's own lines are a guess.
    """
    hull = blob([(-178, -64, 1), (-120, -26), (0, -14), (120, -28), (186, -78, 1), (146, 14), (70, 36), (-96, 36), (-146, 12)])
    sail = lambda x, y, k: poly([(x - 62 * k, y + 40 * k), (x - 34 * k, y - 84 * k), (x + 70 * k, y - 40 * k), (x + 42 * k, y + 84 * k)])
    mast = lambda x, h: [line((x - 16, -14), (x, -h)).buffer(4), line((x + 16, -14), (x, -h)).buffer(4)]
    out = [Part("rudder", limb([(-128, -30), (-160, 62)], 12, 24), fill=OCHRE_L, stroke=DETAIL)]
    out += [Part("mast", g, fill=OCHRE, stroke=DETAIL) for g in mast(-62, 214) + mast(66, 190)]
    out += [Part("bowsprit", line((150, -50), (236, -122)).buffer(4), fill=OCHRE, stroke=DETAIL), Part("spritsail", poly([(192, -108), (200, -160), (252, -140), (242, -88)]), fill=OCHRE_L, stroke=DETAIL)]
    out += [Part("house", poly([(-34, -16), (-34, -48), (-42, -48), (0, -70), (42, -48), (34, -48), (34, -16)]), fill=SHELL, stroke=DETAIL)]
    out += [Part("sail_aft", sail(-62, -130, 1), fill=OCHRE_L, stroke=DETAIL), Part("sail_fore", sail(66, -118, .86), fill=OCHRE_L, stroke=DETAIL)]
    out += [Part("hull", hull, fill=OCHRE, stroke=DETAIL)]
    out += [Part("strut", line((x, 0), (x + 6, 52)).buffer(4), fill=OCHRE_L, stroke=DETAIL) for x in (-70, 0, 70)]
    return out + [Part("outrigger", limb([(-104, 50), (0, 58), (112, 48)], 15), fill=OCHRE_L, stroke=DETAIL)]


# canvas pixels: the sea south of Borneo, the Sunda Strait, then open ocean
COURSE = [(1625, 302), (1558, 308), (1495, 309), (1457, 316), (1426, 340), (1344, 388), (1194, 450), (945, 512), (696, 548), (522, 560)]


def broken():
    """Even dashes that thin out, tilt and stop in open sea, well short of land."""
    pts = line(*COURSE, smooth=True)
    out, s, i = [], 0, 0
    while s < pts.length:
        a, b = pts.interpolate(s), pts.interpolate(min(pts.length, s + 26))
        loose = max(0, (s - 400) / (pts.length - 400))
        g = line((a.x, a.y), (b.x, b.y))
        out.append(affinity.translate(affinity.rotate(g, loose * (46 if i % 2 else -38)), 0, loose * (30 if i % 3 else -34)))
        s += 44 + 90 * loose
        i += 1
    return [free("broken", (unary_union(out), OUTLINE, RED))]


if __name__ == "__main__":
    P = projector("beat20")
    a, b = P(46.8, -19), P(114.4, -3)
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 90)
    write_layers("beats/beat20", {"thread": [free("thread", (line(a, mid, b, smooth=True), OUTLINE, RED))],
                                  "end_west": [Part("end", ellipse(*a, 13, 13), fill=RED, stroke=DETAIL)], "end_east": [Part("end", ellipse(*b, 13, 13), fill=RED, stroke=DETAIL)]})
    print("beat 20 ends", a, b, "| beat 21 points", LANGUAGE, DNA)
    write_layers("beats/beat21", {"madagascar": madagascar(), "window": window(), "thread_language": thread(LANGUAGE, -60), "thread_dna": thread(DNA, -8),
                                  "start": [Part("start", ellipse(*START, 14, 14), fill=OCHRE, stroke=DETAIL)],
                                  "speech": speech(LANGUAGE[0] + 116, LANGUAGE[1] + 6), "helix": place(helix(0, 0), DNA[0] - 110, DNA[1] + 108, .8), "gap": gap()})
    k = .3
    craft = [p.moved(lambda g: affinity.translate(affinity.scale(g, -k, k, origin=(0, 0)), 960, 540)) for p in ship()]
    write_layers("beats/beat22", {"line": broken(), "ship": craft}, amp=.4, pad={"ship": 700})
    from geo import projector as _p  # the course must stay off the land
    import json
    lands = [poly([_p("beat22")(*c) for c in l["coords"]]) for l in json.load(open(os.path.join(ROOT, "data", "beat22.json")))["landmasses"]]
    print("beat 22 course over land, px:", round(sum(line(*COURSE, smooth=True).intersection(g).length for g in lands), 1))
