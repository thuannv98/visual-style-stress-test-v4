"""Beat 11: an outrigger canoe and a double canoe, both seen in cross-section, side by side.

Neither is shown as coming first. The part being added is red; it turns to wood colour when
the next part arrives.
"""
from shapely import affinity
from shapely.ops import unary_union

import cargo as goods
import crew
from svgkit import (DETAIL, H, INDIGO, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, RED, SHELL, W,
                    Part, blob, curve, ellipse, hatch, limb, line, place, poly, rect, write_layers)

M = 190                        # pixels per metre
WATER, RIM = 730, 606
A, FLOAT = 340, 800            # outrigger hull and float
CLOSE, CLOSE_WATER = 1.9, 600  # the first shot: scale and waterline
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
    return (place(goods.basket(goods.taro_roots()), 1214, y, 1), place(goods.pig(), 1430, y, .98), place(goods.taro_shoot(), 1586, y, .95))


def sea(level=WATER):
    r = rect(-20, level, W + 40, H - level + 40)
    surf = line(*[(x, level + (6 if (x // 80) % 2 else -6)) for x in range(-80, W + 120, 80)], smooth=True)
    return [Part("sea", r, stroke=0, details=[(hatch(r, 34), DETAIL, INDIGO)]), Part("surface", rect(-20, level - 30, 1, 1), stroke=0, details=[(surf, OUTLINE, INDIGO, "free")])]


if __name__ == "__main__":
    food, pig, plant = cargo()
    # the outrigger canoe alone, drawn larger; lines keep their width
    near = lambda parts: place(parts, 960 - 565 * CLOSE, CLOSE_WATER - WATER * CLOSE, CLOSE)
    write_layers("beats/beat11", {
        "sea_near": sea(CLOSE_WATER), "hull_near": near(hull(A, "hull_a")),
        "float_new_near": near(float_arm(RED)), "float_near": near(float_arm(OCHRE)),
        "sea": sea(), "hulls": hull(A, "hull_a") + hull(B1, "hull_b1"),
        "float_new": float_arm(RED), "float": float_arm(OCHRE),
        "hull2_new": hull(B2, "hull_b2", RED), "hull2": hull(B2, "hull_b2"),
        "deck_new": deck(RED),
        "person": place([crew.standing_silhouette()], 1712, RIM - 54, 1.72 * M / 400, flip=True),
        "food": food, "pig": pig, "plant": plant,
    })
