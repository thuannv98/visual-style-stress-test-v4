"""Beats 12, 13 and 14: finding the way by stars, swell, birds and clouds."""
import math

from shapely import affinity
from shapely.ops import substring, unary_union

from canoe import sailing_above, sailing_side
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W,
                    Part, blob, ellipse, hatch, line, poly, rect, write_layers)

# ---------- beat 12 ----------
HORIZON, RISE = 430, (1510, 430)      # where every star on this path comes up, just beyond the bow
CANOE = (830, 740)                    # beats 12 and 13 are one shot: same boat, sea and sky
LEAN = math.tan(math.radians(15))     # near the equator stars rise steeply


def star(x, y, r, colour, pid="star"):
    pts = [(x + math.cos(math.radians(a)) * k, y + math.sin(math.radians(a)) * k) for i, a in enumerate(range(-90, 270, 36)) for k in (r if i % 2 == 0 else r * .45,)]
    return Part(pid, poly(pts), fill=colour, stroke=DETAIL if colour == RED else 0)


def night(extra=()):
    few = [Part(f"far_star_{i}", ellipse(x, y, 5, 5), fill=SHELL, stroke=0) for i, (x, y) in enumerate(extra)]
    return [Part("night_sky", rect(-20, -20, W + 40, H + 40), fill=INDIGO_L, stroke=0)] + few


STARS = ((120, 90), (330, 210), (520, 70), (250, 290), (1130, 90), (1300, 60), (1720, 120), (1790, 230))


def far_island():
    """Dashed: the island is still out of sight, the star says where it is."""
    isle = blob([(RISE[0] - 92, HORIZON + 4, 1), (RISE[0] - 50, HORIZON - 26), (RISE[0] - 14, HORIZON - 54), (RISE[0] + 18, HORIZON - 44), (RISE[0] + 60, HORIZON - 14), (RISE[0] + 96, HORIZON + 4, 1)])
    edge = line(*list(isle.exterior.coords))
    gaps = unary_union([substring(edge, i * 26, i * 26 + 13) for i in range(int(edge.length // 26))])
    return [Part("island", isle, stroke=0, details=[(gaps, DETAIL, SHELL, "free")])]


# ---------- beats 12 and 13: the sea ----------
LONG = 960


def swell_sea():
    """Long level swells seen from above the canoe, with a far horizon. All repeat every LONG pixels."""
    crest = lambda y, a: line(*[(x, y + a * math.cos(2 * math.pi * (x - 960) / LONG)) for x in range(-LONG, W + LONG + 1, 20)], smooth=True)
    top = crest(430, 8)
    sea = Part("swell_sea", poly(list(top.coords) + [(W + LONG, H + 400), (-LONG, H + 400)]), fill=INDIGO,
               details=[(crest(y, a), DETAIL, INDIGO_L) for y, a in ((505, 14), (600, 20), (720, 26), (860, 32), (1000, 38))])
    return [sea], [Part("swell_line", rect(0, 0, 1, 1), stroke=0, details=[(crest(720, 26), OUTLINE, RED, "free")])]


def cloud(x, y, k, pid, fill):
    g = unary_union([ellipse(x + a * k, y + b * k, r * k, r * k * .7) for a, b, r in ((-230, 24, 92), (-100, -30, 128), (60, -40, 140), (220, 16, 104), (-60, 40, 130), (110, 42, 130))])
    return Part(pid, g.buffer(8).buffer(-8), fill=fill)


def cloud_bank():
    """Two banks that close over the stars from the left and from the right."""
    def bank(pid, x0, x1, first, second):
        """One dark mass, solid up to the top of the frame, so no sky shows through."""
        solid = rect(x0, -60, x1 - x0, 150)
        return Part(pid, unary_union([cloud(*first, pid, INK_L).shape, cloud(*second, pid, INK_L).shape, solid]).buffer(8).buffer(-8), fill=INK_L)

    return ([bank("bank_left", -60, 1040, (120, 90, 1.2), (740, 70, 1.25)), cloud(390, 190, 1.1, "cloud_3", SHELL)],
            [bank("bank_right", 1100, 1980, (1250, 80, 1.25), (1820, 100, 1.2)), cloud(1530, 200, 1.12, "cloud_6", SHELL)])


# ---------- beat 14 ----------
EARTH = (960, 2240, 1500)             # a much tighter curve than the real one, so the island can hide behind it


def sea_level(x):
    cx, cy, r = EARTH
    return cy - math.sqrt(r * r - (x - cx) ** 2)


def curved_sea():
    top = [(x, sea_level(x)) for x in range(-20, W + 21, 20)]
    region = poly(top + [(W + 20, H + 30), (-20, H + 30)])
    return [Part("sea", region, fill=PAPER, stroke=0, details=[(hatch(region, 34), DETAIL, INDIGO), (line(*top), OUTLINE, INDIGO, "free")])]


ISLE, EYE = 1600, (203, 765)          # the steersman's eye


def sight_line(x):
    """Height of the line from the steersman's eye that just grazes the sea."""
    (ex, ey), (cx, cy, r) = EYE, EARTH
    dx, dy = cx - ex, cy - ey
    a = math.atan2(dy, dx) - math.asin(r / math.hypot(dx, dy))
    return ey + math.tan(a) * (x - ex)


def high_island():
    y = sea_level(ISLE)
    top = sight_line(ISLE) + 26                    # the whole island is below the line of sight
    g = blob([(ISLE - 200, y + 20, 1), (ISLE - 130, y - 40), (ISLE - 60, top + 30), (ISLE - 10, top), (ISLE + 50, top + 44), (ISLE + 120, y - 20), (ISLE + 210, y + 130, 1)])
    folds = [(line((ISLE - 14, top + 2), (ISLE - 34, y - 80), (ISLE - 84, y - 6), smooth=True), DETAIL, INK), (line((ISLE + 4, top + 6), (ISLE + 40, y - 62), (ISLE + 60, y + 4), smooth=True), DETAIL, INK)]
    return [Part("island", g, fill=OCHRE_L, details=folds)]


def island_cloud():
    y = sight_line(ISLE) - 150
    g = unary_union([ellipse(ISLE + a, y + b, r, r * .72) for a, b, r in ((-150, 26, 74), (-56, -14, 104), (64, -24, 112), (160, 22, 76))] + [rect(ISLE - 160, y + 10, 330, 66)])
    return [Part("cloud", g.buffer(6).buffer(-6), fill=SHELL)]


def bird(x, y, k, pid, right=False):
    """A tern in flight: long bent wings and a forked tail."""
    g = unary_union([blob([(-44, 2, 1), (-20, -9), (18, -8), (44, 0), (62, -5, 1), (92, -12, 1), (68, 5), (92, 14, 1), (56, 10), (16, 12), (-20, 10)]),
                     blob([(-14, -4, 1), (6, -48), (54, -84, 1), (36, -40), (22, 0, 1)]), blob([(-10, 4, 1), (-2, 32), (30, 62, 1), (24, 28), (18, 6, 1)])])
    g = affinity.scale(g, -k if right else k, k, origin=(0, 0))
    return Part(pid, affinity.translate(g, x, y), fill=RED, stroke=DETAIL)


def flock(right):
    return [bird(ISLE + x, 430 + y, k, f"bird_{i}", right) for i, (x, y, k) in enumerate(((0, 0, .95), (-130, -74, .8), (120, -88, .8), (-160, 70, .72)))]


def watcher():
    x = 400
    return affine(sailing_side(x, sea_level(x), 52), 1, (x, sea_level(x)), math.degrees(math.atan((sea_level(x + 5) - sea_level(x - 5)) / 10)))


def affine(parts, k, at, turn):
    return [p.moved(lambda g: affinity.rotate(affinity.scale(g, k, k, origin=at), turn, origin=at)) for p in parts]


if __name__ == "__main__":
    track = Part("track", rect(0, 0, 1, 1), stroke=0, details=[(unary_union([line((RISE[0] + 48 * i * LEAN, RISE[1] - 48 * i), (RISE[0] + (48 * i + 20) * LEAN, RISE[1] - 48 * i - 20)) for i in range(1, 9)]), DETAIL, SHELL, "free")])
    write_layers("beats/beat12", {"sky": night(STARS), "track": [track], "star": [star(*RISE, 30, SHELL)], "star_lit": [star(*RISE, 44, RED)],
                                  "island": far_island(), "sea": swell_sea()[0], "canoe": sailing_above(*CANOE)}, pad={"sea": 960, "canoe": 160})
    write_layers("beats/beat13", {"clouds_left": cloud_bank()[0], "clouds_right": cloud_bank()[1], "swell": swell_sea()[1]},
                 pad={"clouds_left": 1100, "clouds_right": 1100, "swell": 960})
    # from the steersman's eye, over the curve of the sea, to the cloud
    end = (ISLE - 30, sight_line(ISLE) - 96)
    at = lambda x: (x, EYE[1] + (end[1] - EYE[1]) * (x - EYE[0]) / (end[0] - EYE[0]))
    dashes = unary_union([line(at(x), at(x + 16)) for x in range(EYE[0] + 40, end[0], 34)])
    sight = [Part("sight", rect(0, 0, 1, 1), stroke=0, details=[(dashes, DETAIL, INK, "free")])]
    print("eye", EYE, "sight at island", round(sight_line(ISLE)), "sea at island", round(sea_level(ISLE)))
    write_layers("beats/beat14", {"island": high_island(), "sea": curved_sea(), "canoe": watcher(), "sun": [Part("sun", ellipse(960, 170, 62, 62), fill=OCHRE)],
                                  "birds_out": flock(False), "birds_home": flock(True), "cloud": island_cloud(), "sight": sight}, pad={"birds_out": 400, "birds_home": 400, "sun": 400})
