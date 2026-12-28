"""Beat 9: two readings of the same evidence, drawn with the same weight."""
from shapely import affinity

import crew
from beat12_star_path import affine, small_canoe
from svgkit import (DETAIL, H, INDIGO, INK, OCHRE, OCHRE_L, OUTLINE, PAPER, SHELL, W, Part, blob, ellipse, hatch, limb, line, place, poly, rect, unary_union, write_layers)

SEA = 760


def ground():
    return [Part("divider", rect(0, 0, 1, 1), stroke=0, details=[(line((960, 60), (960, 1020)), DETAIL, INK, "free")])]


def sea(x0):
    r = rect(x0, SEA, 900, H - 60 - SEA)
    return [Part(f"sea_{x0}", r, stroke=0, details=[(hatch(r, 34), DETAIL, INDIGO), (line((x0, SEA), (x0 + 900, SEA)), OUTLINE, INDIGO, "free")])]


def house(x, y, k, pid):
    """A plain raised house. Not the house of any one people."""
    posts = [Part(f"{pid}_post_{i}", rect(x + a * k, y - 62 * k, 9 * k, 62 * k), fill=OCHRE, stroke=DETAIL) for i, a in enumerate((-60, -4, 52))]
    wall = Part(f"{pid}_wall", rect(x - 66 * k, y - 118 * k, 132 * k, 58 * k), fill=OCHRE_L, stroke=DETAIL)
    roof = Part(f"{pid}_roof", poly([(x - 96 * k, y - 114 * k), (x - 46 * k, y - 196 * k), (x + 46 * k, y - 196 * k), (x + 96 * k, y - 114 * k)]), fill=OCHRE,
                details=[(line((x + a * .5 * k, y - 196 * k), (x + a * k, y - 114 * k)), DETAIL, INK) for a in (-70, -35, 0, 35, 70)])
    return posts + [wall, roof]


PEOPLE = (560, 625, 848)


def village(x0):
    land = blob([(x0 + 470, SEA + 40, 1), (x0 + 520, SEA - 18), (x0 + 640, SEA - 44), (x0 + 800, SEA - 46), (x0 + 900, SEA - 46, 1), (x0 + 900, SEA + 40, 1)])
    parts = [Part("land", land, fill=OCHRE_L)] + house(x0 + 745, SEA - 40, 1.05, "house")
    for i, x in enumerate(PEOPLE):
        parts += place([crew.standing_silhouette()], x0 + x, SEA - (22 if x == 560 else 38), 118 / 400, flip=True, prefix=f"p{i}_")
    # water in front of the island's foot
    r = rect(x0 + 440, SEA, 460, 60)
    return parts + [Part("shore", r, fill=PAPER, stroke=0, details=[(hatch(rect(x0, SEA, 900, H - 60 - SEA), 34).intersection(r), DETAIL, INDIGO), (line((x0 + 440, SEA), (x0 + 900, SEA)), OUTLINE, INDIGO, "free")])]


def boat(x, y, k, pid):
    return [p.moved(lambda g: g) for p in place(affine(small_canoe(0, 0), k, (0, 0), 0), x, y, 1, prefix=pid)]


def bubble(x, y, pid):
    """A speech mark: the language, passed from one person to the next."""
    g = unary_union([ellipse(x, y, 34, 25), poly([(x - 14, y + 16), (x + 6, y + 20), (x - 10, y + 44)])])
    return Part(pid, g, fill=SHELL, stroke=DETAIL, details=[(line((x - 16, y - 6), (x + 16, y - 6)), DETAIL, INK), (line((x - 16, y + 7), (x + 8, y + 7)), DETAIL, INK)])


if __name__ == "__main__":
    R = 960
    fleet = [(190, 838, .24), (400, 826, .24), (300, 912, .26), (540, 906, .26), (180, 990, .28), (430, 996, .28), (700, 980, .28)]
    layers = {"ground": ground() + sea(60) + sea(R), "village_left": village(60), "village_right": village(R),
              "one": boat(R + 260, 900, .28, "one_")}
    for i, f in enumerate(fleet):
        layers[f"fleet_{i}"] = boat(60 + f[0] - 40, f[1], f[2], f"b{i}_")
    layers["word_0"] = [bubble(R + 206, 742, "word_0")]
    for i, x in enumerate(PEOPLE):
        layers[f"word_{i + 1}"] = [bubble(R + x + 14, SEA - 190 - (0 if x == 560 else 14), f"word_{i + 1}")]
    write_layers("beats/beat09", layers)
