"""Whole canoes, drawn from one small 3D model so every view agrees with the others.

Metres: x runs along the hull, y across it, z up from the water. The camera is a parallel one:
no vanishing point, so equal hulls stay equal.
General shapes, not a particular vessel. What is sourced and what is a guess is in frames/NOTES.md.
"""
import math

from shapely.geometry import MultiPoint, Polygon
from shapely.ops import unary_union

import crew
from svgkit import DETAIL, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, SHELL, Part, curve, limb, line, place, poly


class View:
    """turn: degrees the hull is swung from level. tilt: degrees the camera looks down."""

    def __init__(self, cx, cy, scale, turn=28, tilt=42, roll=0):
        self.c, self.s = (cx, cy), scale
        self.ca, self.sa = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        self.ce, self.se = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
        self.cr, self.sr = math.cos(math.radians(roll)), math.sin(math.radians(roll))

    def __call__(self, x, y, z=0.0):
        y, z = y * self.cr - z * self.sr, y * self.sr + z * self.cr      # roll about the keel
        across, away = x * self.ca - y * self.sa, x * self.sa + y * self.ca
        return self.c[0] + across * self.s, self.c[1] - (away * self.se + z * self.ce) * self.s


def tube(v, a, b, w, pid, fill, stroke=OUTLINE, w1=None):
    """A round pole between two points in space, w metres thick."""
    p, q = v(*a), v(*b)
    return Part(pid, limb([p, q], w * v.s, (w1 or w) * v.s), fill=fill, stroke=stroke)


class Hull:
    """A long narrow hull, pointed at both ends, whose ends lift clear of the water."""

    def __init__(self, length, beam, y=0.0, rise=.62, depth=.5, floor=0.0):
        """floor: how far down to draw. Below 0 only where a sea layer will cover it."""
        self.L, self.B, self.y, self.rise, self.depth, self.floor = length, beam, y, rise, depth, floor

    def half(self, t):
        return self.B / 2 * (1 - abs(t) ** 2.6) ** .8

    def rim(self, t):
        return self.depth + self.rise * abs(t) ** 3.2

    def body(self, v):
        """The outside of the hull, as the camera sees it."""
        cuts = []
        for i in range(61):
            t = -1 + i / 30
            x, b, top = t * self.L / 2, self.half(t), self.rim(t)
            low = max(self.floor, top - .1 - 1.0 * (1 - abs(t) ** 5))
            cuts.append([v(x, self.y + s * b, top) for s in (-1, 1)] + [v(x, self.y + s * b * .78, low) for s in (-1, 1)] + [v(x, self.y, low)])
        return unary_union([MultiPoint(a + b).convex_hull.buffer(.4) for a, b in zip(cuts, cuts[1:])])

    def loop(self, v, k, end, drop=0.0):
        ts = [-end + 2 * end * i / 40 for i in range(41)]
        side = lambda s: [v(t * self.L / 2, self.y + s * self.half(t) * k, self.rim(t) - drop) for t in ts]
        return Polygon(side(-1) + side(1)[::-1]).buffer(0)

    def parts(self, v, pid, fill=OCHRE):
        """Outside, rim, and a dark hollow, so it reads as something you sit in."""
        hollow = self.loop(v, .72, .86)
        seats = []
        for i, t in enumerate((-.62, -.31, 0, .31, .62)):
            x, b = t * self.L / 2, self.half(t) * .74
            q = Polygon([v(x - .1, self.y - b, self.rim(t)), v(x + .1, self.y - b, self.rim(t)), v(x + .1, self.y + b, self.rim(t)), v(x - .1, self.y + b, self.rim(t))])
            seats.append(Part(f"{pid}_seat_{i}", q, fill=OCHRE_L, stroke=DETAIL))
        edge = self.loop(v, 1, .97)
        return [Part(pid, self.body(v), fill=fill, details=[(edge.boundary, DETAIL, INK)]), Part(pid + "_hollow", hollow, fill=INK_L, stroke=DETAIL)] + seats


def lashing(v, x, y, z, pid, w=.34):
    """Cord wound around a pole where it crosses a rim. The pole runs across the canoe."""
    a, b = v(x, y - w / 2, z), v(x, y + w / 2, z)
    n = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    r = .13 * v.s
    turns = [(line((a[0] + ux * n * k - uy * r, a[1] + uy * n * k + ux * r), (a[0] + ux * n * k + uy * r + ux * 4, a[1] + uy * n * k - ux * r + uy * 4)), DETAIL, INK) for k in (.12, .37, .62, .87)]
    return Part(pid, Polygon([(a[0] - uy * r, a[1] + ux * r), (b[0] - uy * r, b[1] + ux * r), (b[0] + uy * r, b[1] - ux * r), (a[0] + uy * r, a[1] - ux * r)]), fill=SHELL, stroke=DETAIL, details=turns)


def float_and_poles(v, hull, out, length, fill, at=(-1.35, 1.35)):
    """Two poles tied across the hull, and a long thin float tied under their ends, level with the hull."""
    zp = hull.rim(.3) + .07
    log = []
    for i in range(41):
        t = -1 + i / 20
        r = .17 * (1 - abs(t) ** 3) ** .6 + .015
        x, y = t * length / 2 , out
        log.append([v(x, y - r, .06 + .22 * abs(t) ** 3), v(x, y + r, .06 + .22 * abs(t) ** 3), v(x, y, .22 + .22 * abs(t) ** 3)])
    body = unary_union([MultiPoint(a + b).convex_hull.buffer(.4) for a, b in zip(log, log[1:])])
    s = 1 if out > 0 else -1
    thin = DETAIL if v.s < 150 else OUTLINE     # small poles would clot into black under the heavy line
    ps = [Part("float", body, fill=fill)]
    for i, x in enumerate(at):
        ps += [tube(v, (x, -s * .72, zp), (x, out - s * .55, zp), .15, f"pole_{i}", fill, thin), tube(v, (x, out - s * .55, zp), (x, out + s * .12, .3), .15, f"pole_end_{i}", fill, thin)]
        ps += [lashing(v, x, hull.y + q * hull.half(.3) * .95, zp, f"lash_{i}_{q}", .2) for q in (-1, 1)]
        ps.append(lashing(v, x, out - s * .02, .33, f"lash_float_{i}", .2))
    return ps


def slab(v, x0, x1, y0, y1, z, thick, pid, fill, plank=.36):
    """The deck: a flat box with planks running along the canoe."""
    top = [v(x0, y0, z), v(x1, y0, z), v(x1, y1, z), v(x0, y1, z)]
    low = [v(x0, y0, z - thick), v(x1, y0, z - thick), v(x1, y1, z - thick), v(x0, y1, z - thick)]
    n = round((y1 - y0) / plank)
    seams = [(line(v(x0, y0 + (y1 - y0) * k / n, z), v(x1, y0 + (y1 - y0) * k / n, z)), DETAIL, INK) for k in range(1, n)]
    return [Part(pid + "_edge", MultiPoint(top + low).convex_hull, fill=OCHRE), Part(pid, Polygon(top), fill=fill, details=seams)]


def standing(v, x, y, z, parts, tall, unit=400, flip=False, prefix=""):
    """Something upright on the deck. Drawn face on, at the model's scale."""
    px, py = v(x, y, z)
    return place(parts, px, py, tall * v.s / unit, flip=flip, prefix=prefix)


# ---------- the sailing canoe, from the side ----------

def pair(v, y=1.35, length=9.4, floor=-.45):
    """Two equal hulls with poles and a deck across them, seen from a little above, so both show."""
    near, far = Hull(length, .8, -y, floor=floor), Hull(length, .8, y, floor=floor)
    zb = near.rim(.3) + .07
    beams = [tube(v, (x, -y - .55, zb), (x, y + .55, zb), .15, f"beam_{i}", OCHRE, DETAIL) for i, x in enumerate((-2.9, -1.45, 0, 1.45, 2.9))]
    return far.parts(v, "far_hull", OCHRE_L) + beams + slab(v, -3.4, 3.3, -.95, .95, zb + .16, .1, "deck", OCHRE_L, .6), near.parts(v, "near_hull"), zb + .16


def rig(v, z):
    """Sail point down. A standing mast; the straight spar tied up along it; a curved boom on the other side.

    Forestay and shrouds hold the mast. One sheet runs from the boom to the stern.
    """
    free = lambda pid, *ls: Part(pid, poly([(0, 0), (1, 0), (1, 1)]), stroke=0, details=[(g, DETAIL, INK, "free") for g in ls])
    foot, head = v(1.02, 0, z), v(1.12, 0, 5.75)
    tack, peak = v(.66, 0, z + .16), v(.86, 0, 6.75)
    boom = curve([tack, v(-1.35, 0, 2.05), v(-2.45, 0, 4.2), v(-2.85, 0, 6.35)])
    tip = boom[-1]
    leech = curve([tip, v(-1.15, 0, 5.55), peak])
    # the cloth is matting sewn from strips; the seams bow out where the wind fills it
    seams = [line(v(.5, 0, z + .7), v(.5 + a, 0, 2.9), v(b, 0, c), smooth=True) for a, b, c in ((-.42, .02, 5.95), (-1.1, -.95, 5.6), (-1.75, -1.95, 5.8))]
    back = [free("stays", line(head, v(4.4, 1.35, 1.0)), line(head, v(1.95, 1.35, .6)))]
    cloth = [Part("sail", poly(boom + leech), fill=OCHRE_L, details=[(g, DETAIL, INK) for g in seams])]
    w = .15 * v.s
    poles = [Part("boom", limb(boom[::14] + [tip], w), fill=OCHRE, stroke=DETAIL), Part("spar", limb([tack, peak], w), fill=OCHRE, stroke=DETAIL),
             Part("mast", limb([foot, head], w * 1.25), fill=OCHRE, stroke=DETAIL)]
    ties = []
    for i, k in enumerate((.12, .36, .6, .86)):
        mx, my = foot[0] + (head[0] - foot[0]) * k, foot[1] + (head[1] - foot[1]) * k
        q = (tack[1] - my) / (tack[1] - peak[1])
        sx = tack[0] + (peak[0] - tack[0]) * q
        a, b, r = sx - w * .75, mx + w * .85, .13 * v.s
        turns = [(line((a - 2, my - r + r * j * .5 + 5), (b + 2, my - r + r * j * .5 - 1)), DETAIL, INK) for j in (1, 2, 3)]
        ties.append(Part(f"tie_{i}", poly([(a, my - r), (b, my - r), (b, my + r), (a, my + r)]), fill=SHELL, stroke=DETAIL, details=turns))
    stern = v(-4.2, -1.35, .9)
    mid = boom[int(len(boom) * .66)]
    front = [free("sheet", line(mid, stern), line(head, v(1.95, -1.35, .6)), line(head, v(4.4, -1.35, 1.0))), Part("tack", limb([v(.5, 0, z + .16), v(1.1, 0, z + .16)], .2 * v.s), fill=SHELL, stroke=DETAIL)]
    return back + cloth + poles + ties + front


def sailing_canoe(cx, water, scale=70):
    """The voyaging canoe of beats 4, 9, 13, 14 and 27. The near hull floats at the given water line."""
    v = View(cx, water, scale, turn=0, tilt=25)
    v.c = (cx, water - 1.35 * v.se * scale)
    under, near, z = pair(v)
    man = standing(v, -2.35, 0, z, [crew.steering_silhouette()], 2.4)
    sweep = [tube(v, (-5.6, -.3, -.7), (-1.35, 0, z + 1.55), .17, "sweep", OCHRE_L, DETAIL)]
    return under + rig(v, z) + sweep + man + near
