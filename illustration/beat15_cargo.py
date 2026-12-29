"""Beat 15: a double canoe opened from the side, with the plants and animals named in the script."""
from shapely import affinity

import cargo as goods
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W,
                    Part, blob, hatch, limb, line, place, poly, rect, write_layers)

WATER, DECK = 768, 600


def boat():
    hull = blob([(40, 508, 1), (170, 592), (400, 634), (1520, 634), (1750, 592), (1880, 508, 1), (1786, 726), (1600, 862), (1240, 898), (680, 898), (320, 862), (134, 726)])
    zig = [(330, 640), (346, 700), (322, 764), (352, 826), (560, 846), (760, 838), (980, 850), (1200, 838), (1400, 848), (1570, 826), (1590, 764), (1566, 700), (1586, 640)]
    hold = poly(zig)
    # the second hull stands behind the deck, with the poles that join the two
    twin = [Part("far_hull", affinity.translate(hull, 0, -104), fill=OCHRE_L)]
    twin += [Part(f"pole_{i}", rect(x, 520, 26, 96), fill=OCHRE, stroke=DETAIL) for i, x in enumerate((330, 640, 1000, 1610))]
    return twin + [Part("hull", hull, fill=OCHRE), Part("hold", hold, fill=SHELL, details=[(line((x, 640), (x, 850)), DETAIL, INK) for x in (760, 1170)]),
            Part("deck", rect(250, DECK, 1420, 34), fill=OCHRE_L, details=[(line((x, DECK), (x, DECK + 34)), DETAIL, INK) for x in range(330, 1660, 88)])]


def hut():
    """An open shelter on the deck, thatched, front removed."""
    posts = [Part(f"hut_post_{i}", rect(x, 300, 20, 302), fill=OCHRE, stroke=DETAIL) for i, x in enumerate((1090, 1560))]
    back = Part("hut_inside", rect(1100, 300, 470, 300), fill=INDIGO_L, stroke=DETAIL)
    roof = blob([(1030, 318, 1), (1110, 210), (1230, 160), (1440, 160), (1560, 210), (1640, 318, 1)])
    thatch = [(line((1335 + (x - 1335) * .55, 170), (x, 318)), DETAIL, INK) for x in range(1060, 1640, 48)]
    return [back] + posts + [Part("hut_pole", limb([(1100, 332), (1570, 332)], 14), fill=OCHRE, stroke=DETAIL), Part("hut_roof", roof, fill=OCHRE_L, details=thatch)]


def hung(x, red):
    """A wrapped shoot hanging from the pole."""
    cord = Part("cord", limb([(x - 26, 338), (x, 430), (x + 26, 338)], 5), fill=INK, stroke=0)
    return [cord] + place(goods.taro_shoot(RED if red else OCHRE_L), x, 580, .78, prefix=f"hung{x}_")


def sea(front=False):
    pts = [(x, WATER + (8 if (x // 80) % 2 else -8)) for x in range(-80, W + 120, 80)]
    top = line(*pts, smooth=True)
    region = poly(list(top.coords) + [(W + 60, H + 30), (-80, H + 30)])
    return [Part("sea", region, fill=PAPER, stroke=0, details=[(hatch(region, 34), DETAIL, INDIGO), (top, OUTLINE, INDIGO, "free")])]


if __name__ == "__main__":
    write_layers("beats/beat15", {
        "sea": sea(), "boat": boat() + hut(),
        "taro": place(goods.basket(goods.taro_roots()), 550, 838, 1.2), "yams": place(goods.yams(), 965, 838, 1.4), "bananas": place(goods.bananas(), 1375, 836, 1.42),
        "pig": place(goods.pig(), 420, DECK - 2, 1.35), "dog": place(goods.dog(), 690, DECK - 2, 1.3), "chicken": place(goods.chicken(), 920, DECK - 2, 1.15),
        "shoots": hung(1215, False) + hung(1460, False), "shoot": hung(1338, True)})
