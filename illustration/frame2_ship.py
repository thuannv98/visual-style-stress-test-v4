"""Frame 2, scene type B: lengthwise section of a large Ming ship of Zheng He's time.

Solid lines: features known from excavated ships (keel, planked hull, bulkheads, rudder post).
Dashed lines: reconstruction (upper works, masts, sails, rudder blade).
"""
from shapely.geometry import box

from scale_figure import scale_figure
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, TOKENS, W,
                    Part, blob, curve, ellipse, hatch, limb, line, poly, rect, unary_union, write)

WATER = 770
FIG = 54  # figure height; with a hull of 1440 px this implies a ship of about 45 m

HULL = poly(curve([(236, 452, 1), (276, 640), (322, 812), (430, 908), (700, 934), (960, 938), (1240, 928), (1450, 880),
                   (1590, 750), (1704, 446, 1), (1540, 560), (1290, 606), (960, 618), (620, 606), (400, 556), (236, 452, 1)]))
INSIDE = HULL.buffer(-22)
DECK_Y = 706
X0, STEP = 372, 91.5
WALLS = [X0 + STEP * i for i in range(13)]   # 12 bulkheads between 13 holds, plus the last hold's end
FLOODED = 8


def hold(i):
    return box(WALLS[i - 1] if i else 0, DECK_Y, WALLS[i] if i < 12 else W, H).intersection(INSIDE)


def floor_at(x):
    xs = box(x - 1, 0, x + 1, H).intersection(INSIDE)
    return xs.bounds[3]


def sea():
    region = rect(-20, WATER, W + 40, H - WATER + 40)
    surf = line(*[(x, WATER + (7 if (x // 60) % 2 else -7)) for x in range(-60, W + 80, 60)], smooth=True)
    return [Part("sea", region, stroke=0, details=[(hatch(region, 34), DETAIL, INDIGO)]),
            Part("sea_surface", rect(-20, WATER - 20, 1, 1), stroke=0, details=[(surf, OUTLINE, INDIGO, "free")])]


def sail(pid, mast_x, top, foot, wide, rake):
    pts = [(mast_x - wide * .30, top + 34), (mast_x + wide * .52, top + rake), (mast_x + wide * .70, (top + foot) / 2), (mast_x + wide * .60, foot),
           (mast_x - wide * .36, foot - 6), (mast_x - wide * .40, (top + foot) / 2)]
    shape = blob([(x, y, 1) if i in (0, 1, 3, 4) else (x, y) for i, (x, y) in enumerate(pts)])
    battens = []
    n = 6
    for k in range(1, n):
        t = k / n
        yl = top + 34 + (foot - 6 - top - 34) * t
        yr = top + rake + (foot - top - rake) * t
        battens.append((line((mast_x - wide, yl), (mast_x + wide, yr)), DETAIL, INK))
    mast = Part(pid + "_mast", rect(mast_x - 8, top - 26, 16, 640 - top), fill=OCHRE, stroke=DETAIL, dashed=True)
    return [Part(pid, shape, fill=SHELL, stroke=OUTLINE, details=battens, dashed=True), mast]


def upperworks():
    cabin = poly([(262, 372), (470, 392), (470, 588), (300, 500)])
    roof = poly([(236, 372), (262, 340), (474, 360), (500, 394)])
    wins = [(rect(x, 420 + (x - 300) * .1, 26, 34), 0, INDIGO_L) for x in (312, 360, 408)]
    bow = poly([(1540, 570), (1536, 520), (1694, 404), (1712, 450), (1640, 520)])
    return [Part("stern_cabin", cabin, fill=OCHRE_L, stroke=OUTLINE, details=wins, dashed=True),
            Part("stern_roof", roof, fill=OCHRE, stroke=DETAIL, dashed=True),
            Part("bow_rail", bow, fill=OCHRE_L, stroke=DETAIL, dashed=True)]


def rudder():
    blade = poly([(170, 690), (262, 690), (296, 930), (170, 930)])
    planks = [(line((x, 680), (x + 6, 940)), DETAIL, INK) for x in (196, 226)]
    post = limb([(214, 440), (262, 930)], 22)
    return [Part("rudder_blade", blade, fill=OCHRE_L, details=planks, dashed=True), Part("rudder_post", post, fill=OCHRE)]


def hull():
    seams = [(line((0, y), (W, y)), DETAIL, INK) for y in ()]
    ps = [Part("hull_planking", HULL, fill=OCHRE, details=seams)]
    ps.append(Part("hull_inside", INSIDE, fill=SHELL, stroke=DETAIL))
    keel = poly([(470, 928), (1400, 914), (1424, 944), (900, 966), (450, 956)])
    return [Part("keel", keel, fill=OCHRE)] + ps


def sleeper(x, y, i):
    # a person asleep on a bunk, seen from the side
    body = limb([(x + 26, y - 11), (x + 62, y - 9)], 20, 14)
    return [Part(f"bunk_{i}", rect(x, y, 78, 8), fill=OCHRE, stroke=DETAIL),
            Part(f"sleeper_{i}", body, fill=INDIGO, stroke=DETAIL),
            Part(f"sleeper_{i}_head", ellipse(x + 12, y - 11, 9, 9), stroke=DETAIL)]


def between_decks():
    region = box(0, 0, W, DECK_Y).intersection(INSIDE)
    ps = [Part("crew_deck", region, fill=OCHRE_L, stroke=0)]
    for i, x in enumerate((560, 672, 1090, 1202)):
        ps += sleeper(x, 690, f"{i}")
    ps.append(scale_figure(866, DECK_Y - 4, FIG, "crew_standing"))
    # chests and a ladder
    ps.append(Part("chest", rect(930, 668, 54, 34), fill=OCHRE, stroke=DETAIL, details=[(line((930, 680), (984, 680)), DETAIL, INK)]))
    ps.append(Part("chest_2", rect(1340, 664, 58, 38), fill=OCHRE, stroke=DETAIL, details=[(line((1340, 678), (1398, 678)), DETAIL, INK)]))
    ps.append(Part("deck_line", box(200, DECK_Y - 5, 1660, DECK_Y + 5).intersection(INSIDE), fill=OCHRE, stroke=DETAIL))
    return ps


def jar(x, y, i):
    s = blob([(x - 9, y - 50, 1), (x - 22, y - 34), (x - 18, y - 8), (x - 10, y, 1), (x + 10, y, 1), (x + 18, y - 8), (x + 22, y - 34), (x + 9, y - 50, 1)])
    return Part(f"jar_{i}", s, fill=INDIGO_L, stroke=DETAIL)


def holds():
    ps = []
    for i in range(13):
        r = hold(i)
        if r.is_empty:
            continue
        if i == FLOODED:
            wet = r.intersection(rect(0, WATER, W, 400))
            waves = [(line((r.bounds[0], y), (r.bounds[0] + 30, y - 6), (r.bounds[0] + 60, y), (r.bounds[2], y - 6), smooth=True), DETAIL, SHELL)
                     for y in (806, 842, 878)]
            ps.append(Part("flooded_hold", wet, fill=INDIGO, stroke=0, details=waves))
            continue
        x = (r.bounds[0] + r.bounds[2]) / 2
        y = min(floor_at(x - 24), floor_at(x + 24)) - 3
        if i in (0, 12):
            continue
        if i % 3 == 1:
            ps += [jar(x - 21, y, f"{i}a"), jar(x + 22, y, f"{i}b"), jar(x, y - 50, f"{i}c")]
        elif i % 3 == 2:
            for k, (dx, dy) in enumerate(((-37, 0), (3, 0), (-17, -44))):
                b = rect(x + dx, y + dy - 42, 36, 42)
                ps.append(Part(f"crate_{i}_{k}", b, fill=OCHRE, stroke=DETAIL, details=[(line((x + dx, y + dy - 42), (x + dx + 36, y + dy)), DETAIL, INK)]))
        else:
            for k, (dx, dy) in enumerate(((-20, 0), (20, 0), (0, -28))):
                ps.append(Part(f"sack_{i}_{k}", blob([(x + dx - 20, y + dy - 4), (x + dx - 15, y + dy - 28), (x + dx + 15, y + dy - 28), (x + dx + 20, y + dy - 4)]),
                               fill=PAPER, stroke=DETAIL))
    for i, x in enumerate(WALLS[:12]):
        w = 16 if i in (FLOODED - 1, FLOODED) else 12
        shape = box(x - w / 2, DECK_Y + 6, x + w / 2, H).intersection(INSIDE)
        red = i in (FLOODED - 1, FLOODED)
        ps.append(Part(f"bulkhead_{i + 1}", shape, fill=RED if red else OCHRE, stroke=DETAIL))
    # the leak: a broken gap in the planking under the flooded hold
    x = (WALLS[FLOODED - 1] + WALLS[FLOODED]) / 2
    y = floor_at(x)
    ps.append(Part("leak", poly([(x - 15, y - 5), (x - 4, y - 2), (x + 10, y - 6), (x + 16, y + 28), (x + 4, y + 23), (x - 8, y + 29), (x - 18, y + 25)]), fill=INDIGO, stroke=DETAIL))
    return ps


def scene():
    ps = sea()
    for args in (("sail_fore", 1310, 176, 530, 250, 0), ("sail_main", 850, 96, 540, 320, 0), ("sail_mizzen", 545, 214, 516, 190, 0)):
        ps += sail(*args)
    ps += rudder() + upperworks() + hull() + between_decks() + holds()
    ps.append(scale_figure(1130, 612, FIG))
    return ps


if __name__ == "__main__":
    write("frame2_ship", scene(), amp=1.0)
