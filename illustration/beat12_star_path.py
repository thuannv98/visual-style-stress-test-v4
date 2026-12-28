"""Beats 12, 13 and 14: finding the way by stars, swell, birds and clouds."""
import math

from shapely import affinity
from shapely.ops import unary_union

import crew
from beat11_hulls import B1, B2, RIM, deck, hull
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W,
                    Part, blob, curve, ellipse, hatch, limb, line, place, poly, rect, write_layers)

# ---------- beat 12 ----------
HORIZON, RISE = 640, (1130, 640)      # where every star on this path comes up


def star(x, y, r, colour, pid="star"):
    pts = [(x + math.cos(math.radians(a)) * k, y + math.sin(math.radians(a)) * k) for i, a in enumerate(range(-90, 270, 36)) for k in (r if i % 2 == 0 else r * .45,)]
    return Part(pid, poly(pts), fill=colour, stroke=DETAIL if colour == RED else 0)


def night(extra=()):
    few = [Part(f"far_star_{i}", ellipse(x, y, 5, 5), fill=SHELL, stroke=0) for i, (x, y) in enumerate(extra)]
    return [Part("night_sky", rect(-20, -20, W + 40, H + 40), fill=INDIGO_L, stroke=0)] + few


def star_rows():
    return [(line(*[(x, y + (5 if (x // 90) % 2 else -5)) for x in range(-90, W + 180, 90)], smooth=True), DETAIL, INDIGO_L) for y in (720, 800, 890, 980)]


def star_sea():
    sea = rect(-20, HORIZON, W + 40, H)
    rows = star_rows()
    isle = blob([(RISE[0] - 92, HORIZON + 4, 1), (RISE[0] - 50, HORIZON - 26), (RISE[0] - 14, HORIZON - 54), (RISE[0] + 18, HORIZON - 44), (RISE[0] + 60, HORIZON - 14), (RISE[0] + 96, HORIZON + 4, 1)])
    return [Part("island", isle, fill=INK), Part("sea", sea, fill=INDIGO, details=rows)]


def canoe_from_behind():
    k, x = .92, 420 - (B1 + B2) / 2 * .92
    # seen from the stern: solid ends, not the cross-section of beat 11
    boat = [q for q in hull(B1, "hull_b1") + hull(B2, "hull_b2") if not q.id.endswith("_inside")]
    for q, cx in zip(boat, (B1, B2)):
        q.details = [(line((cx, RIM), (cx, 872)), DETAIL, INK)]
    boat += deck(OCHRE_L)
    who = place([crew.standing_silhouette()], (B1 + B2) / 2 - 20, RIM - 54, 330 / 400)
    return place(boat + who, x, 880 - 730 * k, k)


def water_over(level, x0, x1):
    """Sea in front of a hull, so it sits in the water."""
    top = [(x, level + 7 * math.sin(x / 38)) for x in range(x0, x1 + 1, 8)]
    region = poly(top + [(x1, H + 30), (x0, H + 30)])
    rows = [(g.intersection(region), w, c) for g, w, c in star_rows()]
    return [Part("water", region, fill=INDIGO, stroke=0, details=rows)]


# ---------- beat 13 ----------
SWELL, LONG, AMP = 660, 960, 32


def swell(y=SWELL, amp=AMP):
    return [(x, y + amp * math.cos(2 * math.pi * x / LONG)) for x in range(-2 * LONG, W + 2 * LONG + 1, 16)]


def swell_sea():
    top = swell()
    sea = poly(top + [(W + 2 * LONG, H + 60), (-2 * LONG, H + 60)])
    # movement under the surface dies away with depth
    under = [(line(*swell(SWELL + d, AMP * a)), DETAIL, INDIGO_L) for d, a in ((90, .72), (180, .5), (270, .34), (360, .22))]
    return [Part("swell_sea", sea, fill=INDIGO, stroke=0, details=under + [(line(*top), OUTLINE, INK, "free")])]


def swell_focal():
    return [Part("swell_line", rect(0, 0, 1, 1), stroke=0, details=[(line(*swell()), OUTLINE, RED, "free")])]


def small_canoe(cx=960, y=SWELL, sail=True):
    """A plain voyaging canoe from the side, waterline at y. Not a particular vessel."""
    p = lambda a, b, *c: (cx + a, y + b, *c)
    body = blob([p(-330, -96, 1), p(-240, -44), p(-120, -34), p(120, -34), p(240, -44), p(330, -96, 1), p(262, 18), p(120, 52), p(-120, 52), p(-262, 18)])
    out = []
    if sail:
        foot, top = p(70, -40), p(96, -470)
        edge = curve([foot, p(-90, -170), p(-170, -330), p(-196, -480)])
        out += [Part("sail", poly(edge + curve([p(-196, -480), p(-60, -400), top])), fill=OCHRE_L, details=[(line(foot, p(-70, -404)), DETAIL, INK), (line(foot, p(20, -430)), DETAIL, INK)]),
                Part("boom", limb(edge[::14] + [edge[-1]], 15), fill=OCHRE, stroke=DETAIL), Part("mast", limb([foot, top], 17), fill=OCHRE, stroke=DETAIL)]
    out += [Part("sweep", limb([p(-400, 70), p(-128, -128)], 14), fill=OCHRE_L, stroke=DETAIL)]
    out += place([crew.steering_silhouette()], *p(-196, -40)[:2], 190 / 400)
    return out + [Part("hull", body, fill=OCHRE, details=[(line(p(-300, -70), p(-120, -8), p(120, -8), p(300, -70), smooth=True), DETAIL, INK)])]


def cloud_bank():
    def puff(x, y, k, pid, fill):
        g = unary_union([ellipse(x + a * k, y + b * k, r * k, r * k * .74) for a, b, r in ((-190, 20, 90), (-80, -26, 120), (60, -34, 130), (190, 14, 96))] + [rect(x - 200 * k, y, 400 * k, 80 * k)])
        return Part(pid, g.buffer(6).buffer(-6), fill=fill)
    return [puff(180, 120, 1.25, "cloud_1", INK_L), puff(1720, 100, 1.3, "cloud_3", INK_L), puff(960, 70, 1.5, "cloud_2", INK_L), puff(560, 160, 1.0, "cloud_4", SHELL), puff(1380, 168, 1.05, "cloud_5", SHELL)]


# ---------- beat 14 ----------
EARTH = (960, 2240, 1500)             # a much tighter curve than the real one, so the island can hide behind it


def sea_level(x):
    cx, cy, r = EARTH
    return cy - math.sqrt(r * r - (x - cx) ** 2)


def curved_sea():
    top = [(x, sea_level(x)) for x in range(-20, W + 21, 20)]
    region = poly(top + [(W + 20, H + 30), (-20, H + 30)])
    return [Part("sea", region, fill=PAPER, stroke=0, details=[(hatch(region, 34), DETAIL, INDIGO), (line(*top), OUTLINE, INDIGO, "free")])]


ISLE, EYE = 1600, (262, 772)          # the steersman's eye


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
    return affine(small_canoe(x, sea_level(x)), .62, (x, sea_level(x)), math.degrees(math.atan((sea_level(x + 5) - sea_level(x - 5)) / 10)))


def affine(parts, k, at, turn):
    return [p.moved(lambda g: affinity.rotate(affinity.scale(g, k, k, origin=at), turn, origin=at)) for p in parts]


if __name__ == "__main__":
    track = Part("track", rect(0, 0, 1, 1), stroke=0, details=[(unary_union([line((RISE[0] + 27 * i, RISE[1] - 48 * i), (RISE[0] + 27 * i + 11, RISE[1] - 48 * i - 20)) for i in range(1, 13)]), DETAIL, SHELL, "free")])
    write_layers("beats/beat12", {
        "sky": night(((120, 90), (330, 210), (520, 80), (690, 300), (820, 130), (210, 420), (1700, 120), (1610, 480), (980, 250))),
        "track": [track], "star": [star(*RISE, 30, SHELL)], "star_lit": [star(*RISE, 44, RED)], "sea": star_sea(),
        "canoe": canoe_from_behind(), "water": water_over(880, 90, 760)}, pad={"star": 0})
    write_layers("beats/beat13", {"sky": night(), "clouds": cloud_bank(), "canoe": small_canoe(), "sea": swell_sea(), "swell": swell_focal()},
                 pad={"canoe": 120, "sea": 960, "swell": 960})
    x0, x1 = EYE[0] + 40, 1530
    at = lambda x: (x, sight_line(x))
    dashes = unary_union([line(at(x), at(x + 16)) for x in range(int(x0), x1, 34)])
    sight = [Part("sight", rect(0, 0, 1, 1), stroke=0, details=[(dashes, DETAIL, INK, "free")])]
    print("eye", EYE, "sight at island", round(sight_line(ISLE)), "sea at island", round(sea_level(ISLE)))
    write_layers("beats/beat14", {"island": high_island(), "sea": curved_sea(), "canoe": watcher(), "sun": [Part("sun", ellipse(960, 170, 62, 62), fill=OCHRE)],
                                  "birds_out": flock(False), "birds_home": flock(True), "cloud": island_cloud(), "sight": sight}, pad={"birds_out": 400, "birds_home": 400, "sun": 400})
