"""The stern half of Hokule'a, side view, used by beats 16 and 17.

Sizes in metres from published plans: hull about 19 m, draft 0.76 m, sweep about 5.5 m,
sleeping spaces about 1.8 m long beside the deck, under canvas. Navigator's seat at the rear.
"""
import math

from shapely.geometry import box

import crew
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W,
                    Part, blob, curve, ellipse, hatch, limb, line, place, poly, rect, unary_union, write_layers)

M, X0, WATER = 185, 170, 830
K = 1.75 * M / 400             # crew scale: 1.75 m standing


def P(x, y, *c):
    return (X0 + x * M, WATER - y * M, *c)


BEAMS = [2.4, 3.6, 4.8, 6.0, 7.2, 8.4, 9.6]
HULL = poly(curve([P(-.12, 1.62, 1), P(.5, 1.12), P(1.6, .86), P(4, .74), P(11, .7, 1), P(11, -.76, 1), P(5.5, -.76), P(3.0, -.62), P(1.4, -.18), P(.5, .52), P(-.12, 1.62, 1)]))


def hull():
    strake = [(line(P(-.2, 1.30), P(.6, .92), P(1.8, .64), P(4, .54), P(11, .5), smooth=True), DETAIL, INK)]
    return [Part("hull", HULL, fill=OCHRE, details=strake)]


def sweep():
    """Steering sweep: it hangs in the gap between the hulls, so it is drawn behind them."""
    a, b = P(-1.0, -.42), P(4.42, 2.0)
    blade = affine_blade(a, b)
    return [Part("sweep_shaft", limb([a, b], 17), fill=OCHRE_L, stroke=DETAIL), Part("sweep_blade", blade, fill=OCHRE_L)]


def affine_blade(a, b):
    d = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    q = lambda s, t: (a[0] + ux * s - uy * t, a[1] + uy * s + ux * t)
    return blob([q(-30, 0), q(20, -34), q(230, -30), q(300, 0), q(230, 30), q(20, 34)])


def deck():
    ps = [Part("deck", rect(*P(1.9, .94), 10 * M, 15), fill=OCHRE_L, stroke=DETAIL)]
    for i, x in enumerate(BEAMS):
        ps.append(Part(f"post_{i}", rect(P(x, 0)[0] - 6, P(0, 1.62)[1], 12, .7 * M), fill=OCHRE, stroke=DETAIL))
    ps.append(Part("rail", limb([P(2.2, 1.62), P(11, 1.62)], 15), fill=OCHRE, stroke=DETAIL))
    return ps


def beam_ends():
    return [Part(f"beam_{i}", ellipse(*P(x, .80), 15, 15), fill=OCHRE_L, details=[(line(P(x - .05, .85), P(x + .05, .75)), DETAIL, INK)]) for i, x in enumerate(BEAMS)]


def canvas(x0, x1, pid):
    quad = poly([P(x0, 1.56), P(x1, 1.56), P(x1, .78), P(x0, .78)])
    seams = [(line(P(x, 1.6), P(x, .7)), DETAIL, INK) for x in BEAMS if x0 < x < x1]
    return Part(pid, quad, fill=SHELL, details=seams)


def seat(red=True):
    """The navigator's platform over the last two hatches."""
    return [Part("seat_leg_1", rect(*P(2.35, 1.2), 12, .4 * M), fill=OCHRE, stroke=DETAIL), Part("seat_leg_2", rect(*P(3.35, 1.2), 12, .4 * M), fill=OCHRE, stroke=DETAIL),
            Part("seat", rect(*P(2.1, 1.27), 1.45 * M, 20), fill=RED if red else OCHRE)]


def rig():
    foot = P(8.35, 1.0)
    top = (foot[0] + 26, -40)
    mast = Part("mast", limb([foot, top], 26), fill=OCHRE)
    boom = curve([foot, (1440, 500), (1130, 300), (930, 60), (900, -60)])
    sail = poly(boom + [(top[0] - 16, -60)])
    # matting is made in narrow strips, so the seams run up the sail
    seams = [(line((foot[0] - 10, foot[1] - 40), (x, -60)), DETAIL, INK) for x in (1080, 1250, 1420, 1570)]
    return [Part("sail", sail, fill=OCHRE_L, details=seams), Part("boom", limb([boom[i] for i in range(0, len(boom), 12)] + [boom[-1]], 20), fill=OCHRE), mast]


def sea(front=False):
    """Back: hatched sea with an even swell. Front: one swell line that overlaps the hull."""
    amp, wl, y = 11, 240, WATER + (34 if front else 0)
    pts = [(x, y + amp * math.cos(2 * math.pi * x / wl)) for x in range(-2 * wl, W + 2 * wl + 1, 20)]
    region = poly(pts + [(W + 2 * wl, H + 260), (-2 * wl, H + 260)])
    if front:
        return [Part("sea_front", region, fill=PAPER, stroke=0, details=[(hatch(region, 240 / 5 / math.sqrt(2)), DETAIL, INDIGO), (line(*pts), OUTLINE, INDIGO, "free")])]
    return [Part("sea_back", rect(-20, WATER, W + 40, H), fill=PAPER, stroke=0), Part("horizon", rect(0, 0, 1, 1), stroke=0, details=[(line((-20, WATER - 8), (W + 20, WATER - 8)), DETAIL, INDIGO, "free")])]


def beat16():
    # everyone on board is a silhouette, so nobody is set apart by colour
    helm = place([crew.steering_silhouette()], *P(3.86, .94)[:2], K)
    nav = place([crew.navigator()], *P(2.62, 1.28)[:2], K)
    return {"sea_back": sea(), "canoe": rig() + sweep() + helm + deck() + seat() + nav + hull() + [canvas(4.8, 11, "canvas")] + beam_ends(), "sea_front": sea(True)}


def cut_open():
    """The cut: hull side and canvas removed between two crossbeams to show the bunk."""
    x0, x1 = 4.9, 7.1
    shell = HULL.buffer(-16)
    zig = [P(x0, 1.56), P(x0 + .06, 1.2), P(x0 - .05, .8), P(x0 + .05, .4), P(x0 - .04, 0), P(x0 + .05, -.8), P(x1 - .05, -.8), P(x1 + .05, -.3), P(x1 - .06, .1), P(x1 + .05, .5), P(x1 - .05, .9), P(x1 + .04, 1.25), P(x1, 1.56)]
    hole = poly(zig).intersection(unary_union([shell, box(P(x0 - 1, 0)[0], P(0, 1.56)[1], P(x1 + 1, 0)[0], P(0, .6)[1])]))
    ps = [Part("cut", hole, fill=INDIGO_L)]
    y = P(0, -.52)[1]
    for i, x in enumerate((5.1, 5.62, 6.5)):
        b = rect(*P(x, 0), .46 * M, y - WATER)
        ps.append(Part(f"box_{i}", b, fill=OCHRE, stroke=DETAIL, details=[(line(P(x, -.12), P(x + .46, -.12)), DETAIL, INK)]))
    ps.append(Part("water_jug", blob([P(6.14, -.52), P(6.14, -.12), P(6.22, 0), P(6.36, 0), P(6.42, -.12), P(6.42, -.52)]), fill=SHELL, stroke=DETAIL))
    ps.append(Part("hold_floor", rect(*P(5.0, -.52), 2.0 * M, 8), fill=OCHRE, stroke=0))
    ps.append(Part("bunk_board", rect(*P(4.98, .40), 2.04 * M, 12), fill=OCHRE_L, stroke=DETAIL))
    ps.append(Part("bunk", rect(*P(5.02, .52), 1.96 * M, 22), fill=RED))
    return ps


def beat17():
    helm = lambda c: place(crew.steering(c), *P(3.86, .94)[:2], K, prefix="helm_")
    bed = lambda c: place(crew.sleeping(c), *P(5.93, .52)[:2], K * .98, prefix="sleeper_")
    moon = Part("moon", ellipse(420, 200, 74, 74).difference(ellipse(460, 180, 66, 66)), fill=SHELL, stroke=0)
    stars = [Part(f"star_{i}", ellipse(x, y, 6, 6), fill=SHELL, stroke=0) for i, (x, y) in enumerate(((150, 130), (270, 330), (600, 110), (820, 190), (90, 420), (1850, 90), (1820, 330)))]
    night = [Part("night_sky", rect(-20, -20, W + 40, WATER + 14), fill=INDIGO_L, stroke=0), moon] + stars
    sun = [Part("sun", ellipse(400, 210, 72, 72), fill=OCHRE)]
    canoe = hull() + [canvas(4.8, 11, "canvas")] + beam_ends()
    nav = place(crew.navigator_drawn(INK_L), *P(2.62, 1.28)[:2], K, prefix="navigator_")
    return {"sun": sun, "night": night, "sea_back": sea(), "sea_night": [Part("sea_night", rect(-20, WATER - 8, W + 40, H), fill=INDIGO, stroke=0)], "rig": rig() + sweep(), "helm_a": helm(INDIGO), "helm_b": helm(OCHRE), "deck": deck() + seat(False), "deck_navigator": deck() + seat(False) + nav, "canoe": canoe, "sea_front": sea(True), "cut": cut_open(),
            "bed_a": bed(OCHRE), "bed_b": bed(INDIGO)}


if __name__ == "__main__":
    write_layers("beats/beat16", beat16(), pad={"canoe": 120, "sea_front": 240})
    write_layers("beats/beat17", beat17(), pad={"sea_front": 240})
