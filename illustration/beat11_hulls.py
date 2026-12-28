"""Beat 11: an outrigger canoe and a double canoe, both seen in cross-section, side by side.

Neither is shown as coming first. The part being added is red; it turns to wood colour when
the next part arrives.
"""
from shapely import affinity
from shapely.ops import unary_union

from scale_figure import scale_figure
from svgkit import (DETAIL, H, INDIGO, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, RED, SHELL, W,
                    Part, blob, curve, ellipse, hatch, limb, line, poly, rect, write_layers)

M = 190                        # pixels per metre
WATER, RIM = 730, 606
A, FLOAT = 340, 800            # outrigger hull and float
B1, B2 = 1200, 1700            # the two hulls of the double canoe


def hull(cx, pid, fill=OCHRE):
    """A rounded V, after Herb Kane's description of the Hokule'a hulls."""
    side = lambda s: [(cx + s * 70, RIM, 1), (cx + s * 82, 690), (cx + s * 62, 790), (cx + s * 22, 858)]
    outer = blob(side(-1) + [(cx, 872)] + side(1)[::-1])
    inner = affinity.translate(affinity.scale(outer, .74, .86, origin=(cx, RIM)), 0, -6).intersection(rect(cx - 200, RIM - 20, 400, 400))
    return [Part(pid, outer, fill=fill), Part(pid + "_inside", inner, fill=SHELL, stroke=DETAIL)]


def pole(x0, x1, y, pid, fill):
    return Part(pid, limb([(x0, y), (x1, y)], 24), fill=fill)


def lashing(x, y, pid):
    ls = [(line((x + k * 9, y - 18), (x + k * 9 + 8, y + 18)), DETAIL, INK) for k in (-2, -1, 0, 1)]
    return Part(pid, rect(x - 20, y - 16, 40, 32), fill=OCHRE_L, stroke=DETAIL, details=ls)


def float_arm(fill):
    y = RIM - 10
    pegs = [Part(f"peg_{i}", limb([(FLOAT + s * 44, y + 6), (FLOAT - s * 12, WATER - 12)], 13), fill=OCHRE, stroke=DETAIL) for i, s in enumerate((-1, 1))]
    return pegs + [Part("float", ellipse(FLOAT, WATER + 8, 50, 34), fill=fill), pole(A - 96, FLOAT + 78, y, "boom", fill),
                   lashing(A - 62, y, "lash_1"), lashing(A + 62, y, "lash_2")]


def deck(fill):
    y = RIM - 10
    planks = [(line((x, y - 50), (x, y - 14)), DETAIL, INK) for x in range(B1 - 60, B2 + 100, 62)]
    return [pole(B1 - 104, B2 + 104, y, "crossbeam", OCHRE), lashing(B1, y, "lash_1"), lashing(B2, y, "lash_2"),
            Part("deck", rect(B1 - 78, y - 44, B2 - B1 + 156, 30), fill=fill, details=planks)]


def cargo():
    y = RIM - 56
    basket = poly([(1140, y - 78), (1290, y - 78), (1270, y - 2), (1160, y - 2)])
    weave = [(line((1130 + 24 * k, y - 80), (1150 + 24 * k, y)), DETAIL, INK) for k in range(7)] + [(line((1130, y - 40), (1300, y - 40)), DETAIL, INK)]
    roots = [Part(f"taro_{i}", ellipse(x, y - 88, 25, 30, r), fill=OCHRE_L, stroke=DETAIL,
                  details=[(line((x - 16, y - 98), (x + 16, y - 98)), DETAIL, INK)]) for i, (x, r) in enumerate(((1172, -14), (1216, 8), (1258, 14)))]
    food = roots + [Part("basket", basket, fill=OCHRE, details=weave)]
    body = blob([(1352, y - 62), (1380, y - 96), (1440, y - 100), (1486, y - 84), (1514, y - 78), (1520, y - 58), (1492, y - 46), (1466, y - 30), (1390, y - 28), (1358, y - 40)])
    legs = unary_union([rect(x, y - 44, 20, 42) for x in (1374, 1402, 1440, 1464)])
    ear = poly([(1462, y - 92), (1484, y - 114), (1488, y - 82)])
    pig = [Part("pig_legs", legs, fill=INK_L, stroke=DETAIL),
           Part("pig", body, fill=INK_L, details=[(line((1498, y - 72), (1498, y - 66)), OUTLINE, INK), (line((1352, y - 66), (1338, y - 78), (1342, y - 60), smooth=True), DETAIL, INK, "free")]),
           Part("pig_ear", ear, fill=INK_L, stroke=DETAIL)]
    leaf = lambda dx, dy, r: affinity.rotate(blob([(0, 0, 1), (-20, -34), (0, -84, 1), (20, -34)]), r, origin=(0, 0))
    plant = []
    for i, r in enumerate((-40, 36, -4)):
        g = affinity.translate(leaf(0, 0, r), 1574, y - 58)
        plant.append(Part(f"leaf_{i}", g, fill=INDIGO, stroke=DETAIL))
    wrap = blob([(1536, y - 40), (1550, y - 70), (1598, y - 70), (1612, y - 40), (1594, y - 2), (1554, y - 2)])
    plant.append(Part("wrapped_roots", wrap, fill=OCHRE_L, details=[(line((1534, y - 50), (1614, y - 44)), DETAIL, INK), (line((1536, y - 26), (1614, y - 20)), DETAIL, INK)]))
    return food, pig, plant


def sea():
    r = rect(-20, WATER, W + 40, H - WATER + 40)
    surf = line(*[(x, WATER + (6 if (x // 80) % 2 else -6)) for x in range(-80, W + 120, 80)], smooth=True)
    return [Part("sea", r, stroke=0, details=[(hatch(r, 34), DETAIL, INDIGO)]), Part("surface", rect(-20, WATER - 30, 1, 1), stroke=0, details=[(surf, OUTLINE, INDIGO, "free")])]


if __name__ == "__main__":
    food, pig, plant = cargo()
    write_layers("beats/beat11", {
        "sea": sea(), "hulls": hull(A, "hull_a") + hull(B1, "hull_b1"),
        "float_new": float_arm(RED), "float": float_arm(OCHRE),
        "hull2_new": hull(B2, "hull_b2", RED), "hull2": hull(B2, "hull_b2"),
        "deck_new": deck(RED),
        "person": [scale_figure(1702, RIM - 58, 1.72 * M)],
        "food": food, "pig": pig, "plant": plant,
    })
