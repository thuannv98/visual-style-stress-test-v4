"""The stern half of Hokule'a as she looked in the 1970s, side view, used by beats 16 and 17.

Checked against two photographs, used only as references for facts (see frames/NOTES.md): tall upright stern
pieces, pale upper hull over a brown lower hull with a zigzag lashing between them, square crossbeam ends tied
to the hull, a pole rail over low covers, a standing mast with the sail's own spar tied along it, a curved
boom, tan sails, a thatched shelter forward of this mast. She has two masts; only the after one is in frame.

Sizes in metres from published plans: hull about 19 m, draft 0.76 m, sweep about 5.5 m,
sleeping spaces about 1.8 m long beside the deck, under canvas. Navigator's seat at the rear.
"""
import math

from shapely.geometry import box

import crew
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W,
                    Part, blob, curve, ellipse, hatch, limb, line, place, poly, rect, unary_union, write_layers)

M, X0, WATER = 185, 170, 830
K = 1.75 * M / 400             # crew scale: 1.75 m standing


def P(x, y, *c):
    return (X0 + x * M, WATER - y * M, *c)


BEAMS = [2.4, 3.6, 4.8, 6.0, 7.2, 8.4, 9.6]
HULL = poly(curve([P(-.06, 2.42, 1), P(.02, 1.5), P(.1, .82), P(.42, .3), P(1.2, -.14), P(2.8, -.6), P(5.5, -.76), P(11, -.76, 1)])
            + curve([P(11, .7, 1), P(4, .74), P(2.0, .82), P(1.1, .96), P(.52, 1.3), P(.24, 1.8), P(.07, 2.42, 1)]))
PAINT = curve([P(-.3, .66), P(.6, .5), P(2.0, .38), P(5, .3), P(11, .28)])      # pale above, brown below


def hull():
    lower = poly(PAINT + [P(11.5, -2), P(-1, -2)]).intersection(HULL.buffer(-4))
    teeth = [(x, WATER - (.62 if i % 2 else .47) * M + max(0, 5 - (x - X0) / M) * -4) for i, x in enumerate(range(int(P(1.5, 0)[0]), int(P(11, 0)[0]), 22))]
    return [Part("hull", HULL, fill=SHELL, details=[(line(*teeth), DETAIL, INK)]), Part("hull_lower", lower, fill=OCHRE, stroke=0, details=[(line(*PAINT).intersection(HULL), DETAIL, INK, "free")])]


def far_stern():
    """The second hull's stern piece, just showing behind the first."""
    from shapely import affinity
    return [Part("far_stern", affinity.translate(HULL, 44, -12), fill=SHELL)]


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
    """Square ends of the crossbeams, tied down to the side of the hull."""
    ps = []
    for i, x in enumerate(BEAMS):
        cx, cy = P(x, .60)
        cords = [(line((cx + a, cy - 17), (cx + b, cy + 40)), DETAIL, INK, "free") for a, b in ((-14, 10), (-2, 14), (14, -10), (2, -14))]
        ps.append(Part(f"beam_{i}", rect(cx - 27, cy - 16, 54, 32), fill=OCHRE_L, stroke=DETAIL, details=cords))
    return ps


COVER = 1.04


def covers(x0, x1):
    """Low canvas over the sleeping spaces, below the open rail."""
    top = [P(x0, .82), P(x0 + .12, COVER - .04)] + [P(x, COVER + (.03 if i % 2 else -.02)) for i, x in enumerate(BEAMS) if x > x0 + .3] + [P(x1, COVER)]
    shape = poly(curve(top) + [P(x1, .72), P(x0, .76)])
    return Part("covers", shape, fill=SHELL, details=[(line(P(x + .5, COVER + .1), P(x + .44, .7)), DETAIL, INK) for x in BEAMS if x > x0])


def shelter():
    """The near end of the thatched shelter that stands between the masts."""
    x0 = P(8.95, 0)[0]
    top, eave = P(0, 2.12)[1], P(0, 1.2)[1]
    g = blob([(x0 - 26, eave + 8, 1), (x0 - 12, top + 60), (x0 + 50, top), (W + 60, top - 8, 1), (W + 60, eave + 8, 1)])
    return [Part("shelter", g, fill=OCHRE_L, details=[(line((x, top - 10), (x - 9, eave + 10)), DETAIL, INK) for x in range(int(x0) - 10, W + 60, 17)])]


def seat(red=True):
    """The navigator's platform over the last two hatches."""
    return [Part("seat_leg_1", rect(*P(2.35, 1.2), 12, .4 * M), fill=OCHRE, stroke=DETAIL), Part("seat_leg_2", rect(*P(3.35, 1.2), 12, .4 * M), fill=OCHRE, stroke=DETAIL),
            Part("seat", rect(*P(2.1, 1.27), 1.45 * M, 20), fill=RED if red else OCHRE)]


def rig():
    foot, peak = P(8.22, 1.12), (1716, -60)                 # the sail's own spar
    step, head = P(8.52, .94), (1764, -60)                  # the mast it is tied to
    at = lambda a, b, y: a[0] + (b[0] - a[0]) * (a[1] - y) / (a[1] - b[1])
    boom = curve([foot, (1455, 505), (1210, 300), (1080, 60), (1040, -60)])
    sail = poly(boom + [peak])
    # broad panels run across the sail and hang a little in the middle
    seams = [(line((x, y), ((x + 1700) / 2, y + 44), (1720, y + 6), smooth=True), DETAIL, INK) for x, y in ((1070, 40), (1150, 190), (1290, 340))]
    free = lambda pid, *g: Part(pid, rect(0, 0, 1, 1), stroke=0, details=[(l, DETAIL, INK, "free") for l in g])
    ps = shelter() + [Part("sail", sail, fill=OCHRE_L, details=seams), Part("boom", limb([boom[i] for i in range(0, len(boom), 12)] + [boom[-1]], 20), fill=OCHRE),
                      Part("spar", limb([foot, peak], 20), fill=OCHRE), Part("mast", limb([step, head], 28), fill=OCHRE)]
    for i, y in enumerate((90, 300, 500)):
        a, b = at(foot, peak, y) - 16, at(step, head, y) + 20
        ps.append(Part(f"tie_{i}", poly([(a, y - 19), (b, y - 19), (b, y + 19), (a, y + 19)]), fill=SHELL, stroke=DETAIL, details=[(line((a - 2, y + d + 4), (b + 2, y + d - 4)), DETAIL, INK) for d in (-9, 0, 9)]))
    return ps + [free("ropes", line((1210, 300), P(5.75, 1.62)))]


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
    return {"sea_back": sea(), "canoe": far_stern() + rig() + sweep() + helm + deck() + seat() + nav + hull() + [covers(4.55, 11)] + beam_ends(), "sea_front": sea(True)}


def cut_open():
    """The cut: hull side and canvas removed between two crossbeams to show the bunk."""
    x0, x1 = 4.9, 7.1
    shell = HULL.buffer(-16)
    zig = [P(x0, COVER), P(x0 - .05, .8), P(x0 + .05, .4), P(x0 - .04, 0), P(x0 + .05, -.8), P(x1 - .05, -.8), P(x1 + .05, -.3), P(x1 - .06, .1), P(x1 + .05, .5), P(x1 - .05, .9), P(x1, COVER)]
    hole = poly(zig).intersection(unary_union([shell, box(P(x0 - 1, 0)[0], P(0, COVER)[1], P(x1 + 1, 0)[0], P(0, .6)[1])]))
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
    helm = lambda c: place(crew.steering_top(c), *P(3.86, .94)[:2], K, prefix="helm_")
    bed = lambda c: place(crew.sleeping_top(c), *P(5.93, .52)[:2], K * .98, prefix="sleeper_")
    moon = Part("moon", ellipse(420, 200, 74, 74).difference(ellipse(460, 180, 66, 66)), fill=SHELL, stroke=0)
    stars = [Part(f"star_{i}", ellipse(x, y, 6, 6), fill=SHELL, stroke=0) for i, (x, y) in enumerate(((150, 130), (270, 330), (600, 110), (820, 190), (90, 420), (1850, 90), (1820, 330)))]
    night = [Part("night_sky", rect(-20, -20, W + 40, WATER + 14), fill=INDIGO_L, stroke=0), moon] + stars
    sun = [Part("sun", ellipse(400, 210, 72, 72), fill=OCHRE)]
    canoe = hull() + [covers(4.55, 11)] + beam_ends()
    nav = place([crew.navigator()], *P(2.62, 1.28)[:2], K)
    return {"sun": sun, "night": night, "sea_back": sea(), "sea_night": [Part("sea_night", rect(-20, WATER - 8, W + 40, H), fill=INDIGO, stroke=0)], "rig": far_stern() + rig() + sweep(), "helm_a": helm(INDIGO), "helm_b": helm(OCHRE), "deck": deck() + seat(False), "deck_navigator": deck() + seat(False) + nav, "canoe": canoe, "sea_front": sea(True), "cut": cut_open(),
            "bed_a": bed(OCHRE), "bed_b": bed(INDIGO)}


if __name__ == "__main__":
    write_layers("beats/beat16", beat16(), pad={"canoe": 120, "sea_front": 240})
    write_layers("beats/beat17", beat17(), pad={"sea_front": 240})
