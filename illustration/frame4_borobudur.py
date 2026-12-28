"""Frame 4, architecture: front elevation of Borobudur, simplified to its repeating parts.

Counts follow the monument: 6 square levels including the base, 3 round ones, 32/24/16 small
stupas (the front half of each ring is what an elevation shows), and the published number of
niches per side. Level heights and widths above the base are approximations.
"""
import math

from scale_figure import scale_figure
from svgkit import (DETAIL, H, INDIGO_L, INK, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W,
                    Part, blob, curve, line, poly, rect, unary_union, write)

CX, GROUND, M = 960, 890, 13.6            # M = pixels per metre
# (width m, height m, niches on this side)
SQUARE = [(123, 4.0, 0), (109, 4.2, 26), (99, 3.9, 26), (89, 3.6, 22), (79, 3.4, 18), (69, 3.2, 16)]
ROUND = [(51, 1.7, 32), (38, 1.7, 24), (26, 1.7, 16)]


def far():
    hills = poly(curve([(-20, 700), (180, 610), (420, 668), (700, 660), (980, 680), (1260, 670), (1560, 655), (1780, 600), (1960, 690), (1960, 900, 1), (-20, 900, 1)], closed=False))
    return [Part("far_hills", hills, fill=INDIGO_L, stroke=DETAIL)]


def niche(x, base, h):
    w = h * .52
    arch = poly(curve([(x - w / 2, base, 1), (x - w / 2, base - h * .55), (x, base - h), (x + w / 2, base - h * .55), (x + w / 2, base, 1)]))
    # the statue is only a sign: a small seated outline, no features
    sign = blob([(x - w * .3, base - 1), (x - w * .16, base - h * .36), (x, base - h * .66), (x + w * .16, base - h * .36), (x + w * .3, base - 1)])
    return arch, sign


def stupa(x, base, w, h, pid, stroke, lattice=True):
    bell = poly(curve([(x - w / 2, base, 1), (x - w * .47, base - h * .30), (x - w * .30, base - h * .60), (x - w * .10, base - h * .70, 1),
                       (x - w * .07, base - h, 1), (x + w * .07, base - h, 1), (x + w * .10, base - h * .70, 1), (x + w * .30, base - h * .60),
                       (x + w * .47, base - h * .30), (x + w / 2, base, 1)]))
    det = []
    if lattice:
        for k in (-1, 1):
            det += [(line((x + k * w * .34, base - h * .04), (x - k * w * .14, base - h * .52)), DETAIL, INK)]
    return Part(pid, bell, fill=SHELL, stroke=stroke, details=det)


def temple():
    ps, y = [], GROUND
    levels = []
    for i, (wm, hm, n) in enumerate(SQUARE):
        levels.append((wm * M, y, hm * M, n))
        y -= hm * M
    square_top = y
    # back to front: the narrow top levels first
    rounds, ry = [], square_top
    for wm, hm, n in ROUND:
        rounds.append((wm * M, ry, hm * M, n))
        ry -= hm * M
    ps.append(stupa(CX, ry + 14, 12.5 * M, ry + 14 - (GROUND - 35 * M), "main_stupa", OUTLINE, lattice=False))
    drum = [(line((CX - 200, ry - 40), (CX + 200, ry - 40)), DETAIL, INK)]
    ps[-1].details += drum
    for j in (2, 1, 0):
        w, base, h, n = rounds[j]
        ps.append(Part(f"round_{j + 1}", rect(CX - w / 2, base - h, w, h), fill=OCHRE_L, stroke=DETAIL))
        r = w / 2 - 26
        half = n // 2
        order = sorted(range(half), key=lambda k: -abs(k - (half - 1) / 2))
        for k in order:
            a = math.pi * (k + .5) / half
            ps.append(stupa(CX + r * math.cos(a), base - h + 5, 40, 50, f"stupa_{j + 1}_{k}", DETAIL, lattice=False))
    for i in range(5, -1, -1):
        w, base, h, n = levels[i]
        det = []
        if n:
            gap = 74
            span = (w / 2 - gap - 20) / (n / 2)
            for k in range(n // 2):
                for s in (-1, 1):
                    x = CX + s * (gap + span * (k + .5))
                    a, g = niche(x, base - 9, h * .62)
                    det += [(a, 0, INK), (g, 0, OCHRE_L)]
        else:
            det = [(line((0, base - h * .5), (W, base - h * .5)), DETAIL, INK)]
        ps.append(Part(f"square_{i + 1}", rect(CX - w / 2, base - h, w, h), fill=OCHRE if i % 2 else OCHRE_L, details=det))
        ps.append(Part(f"square_{i + 1}_cornice", rect(CX - w / 2 - 6, base - h - 5, w + 12, 9), fill=SHELL, stroke=DETAIL))
    # central stair with its gates, from the ground to the round platforms
    sw = 62
    steps = [(line((CX - 60, yy), (CX + 60, yy)), DETAIL, INK) for yy in range(int(square_top) + 10, GROUND, 13)]
    ps.append(Part("stair", rect(CX - sw / 2, square_top, sw, GROUND - square_top), fill=SHELL, details=steps))
    return ps, square_top, ry


def gates(square_top):
    ps, y = [], GROUND
    for i, (wm, hm, n) in enumerate(SQUARE):
        h = hm * M
        if i in (1, 3, 5):
            b = y
            g = poly(curve([(CX - 48, b, 1), (CX - 48, b - h * .9), (CX, b - h * 1.45), (CX + 48, b - h * .9), (CX + 48, b, 1)]))
            hole = poly(curve([(CX - 24, b + 2, 1), (CX - 24, b - h * .5), (CX, b - h * .86), (CX + 24, b - h * .5), (CX + 24, b + 2, 1)]))
            ps.append(Part(f"gate_{i}", g.difference(hole), fill=OCHRE, stroke=DETAIL))
        y -= h
    return ps


def scene():
    ps = far()
    ps.append(Part("ground", rect(-20, GROUND, W + 40, H), fill=OCHRE_L))
    t, square_top, ry = temple()
    ps += t
    # focal point: the climb, as one route line. It passes under the gates and stops below
    # the round platforms, so no mark crosses the sacred top of the monument.
    ps.append(Part("route_climb", rect(CX, 100, 1, 1), stroke=0, details=[(line((CX, GROUND + 84), (CX, square_top + 14)), OUTLINE, RED, "free")]))
    ps += gates(square_top)
    ps.append(scale_figure(CX - 118, GROUND + 26, 1.7 * M + 2))
    return ps


if __name__ == "__main__":
    write("frame4_borobudur", scene(), amp=.8)
