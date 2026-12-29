"""Beat 11: whole canoes seen from above at an angle. Stills for approval.

Left, one narrow hull and its float. Right, two equal hulls under one deck. Neither is shown as
coming first. The part being added is red.
"""
import cargo as goods
import crew
from canoe import Hull, View, float_and_poles, lashing, slab, standing, tube
from svgkit import DETAIL, H, INDIGO, OCHRE, OCHRE_L, OUTLINE, RED, W, Part, hatch, rect, write_layers

LONE = Hull(8.4, .78)
OUT = -2.35                                         # the float's distance from the hull's middle line
TWINS = (Hull(9.4, .82, -1.35), Hull(9.4, .82, 1.35))
BEAMS = (-2.9, -1.45, 0, 1.45, 2.9)


def sea():
    r = rect(-20, -20, W + 40, H + 40)
    return [Part("sea", r, stroke=0, details=[(hatch(r, 34), DETAIL, INDIGO)])]


def outrigger(v, fill=OCHRE):
    return LONE.parts(v, "hull"), float_and_poles(v, LONE, OUT, 5.2, fill)


def double(v, deck_fill=OCHRE_L):
    far, near = TWINS[1], TWINS[0]
    zb = near.rim(.3) + .07
    beams = [tube(v, (x, -2.0, zb), (x, 2.0, zb), .16, f"beam_{i}", OCHRE, DETAIL) for i, x in enumerate(BEAMS)]
    ties = [lashing(v, x, h.y + q * .3, zb, f"tie_{i}_{j}_{q}", .2) for i, x in enumerate(BEAMS) for j, h in enumerate(TWINS) for q in (-1, 1)]
    return far.parts(v, "far_hull") + near.parts(v, "near_hull"), beams + ties, slab(v, -3.3, 3.3, -.82, .82, zb + .16, .1, "deck", deck_fill)


def load(v):
    z = TWINS[0].rim(.3) + .25
    return (standing(v, -2.3, .1, z, goods.basket(goods.taro_roots()), .95, 170, prefix="basket_")
            + standing(v, -.75, 0, z, goods.pig(), .95, 170, prefix="pig_")
            + standing(v, .75, 0, z, goods.taro_shoot(), .95, 170, prefix="shoot_")
            + standing(v, 2.3, .05, z, [crew.standing_silhouette()], 1.72, flip=True, prefix="crew_"))


if __name__ == "__main__":
    big = View(960, 560, 190)
    left, right = View(455, 480, 98), View(1400, 480, 102)
    write_layers("studies/beat11_1", {"sea": sea(), "hull": LONE.parts(big, "hull")})
    hull, arm = outrigger(big)
    write_layers("studies/beat11_2", {"sea": sea(), "hull": hull, "float": outrigger(big, RED)[1]})
    hulls, beams, deck = double(right)
    hull, arm = outrigger(left)
    write_layers("studies/beat11_3", {"sea": sea(), "outrigger": hull + arm, "hulls": hulls, "beams": beams, "deck": double(right, RED)[2], "load": load(right)})

    from beat12_star_path import cloud_bank, night, swell_focal, swell_sea
    from canoe import sailing_canoe
    banks = cloud_bank()
    write_layers("studies/beat13", {"sky": night(()), "clouds": banks[0] + banks[1], "canoe": sailing_canoe(960, 660), "sea": swell_sea(), "swell": swell_focal()}, pad={"canoe": 120, "sea": 960, "swell": 960})

    # the same canoe small, in beat 14, and the second hull raised into view in beat 15
    import math

    from shapely import affinity

    import beat15_cargo as b15
    from beat12_star_path import affine, sea_level
    x = 400
    slope = math.degrees(math.atan((sea_level(x + 5) - sea_level(x - 5)) / 10))
    write_layers("studies/beat14", {"canoe": affine(sailing_canoe(x, sea_level(x)), .62, (x, sea_level(x)), slope)})
    twin, *rest = b15.boat()
    far = Part("far_hull", affinity.translate(rest[0].shape, 0, -104), fill=OCHRE_L)
    poles = [Part(f"pole_{i}", rect(x, 520, 26, 96), fill=OCHRE, stroke=DETAIL) for i, x in enumerate((330, 640, 1000, 1610))]
    write_layers("studies/beat15", {"boat": [far] + poles + rest + b15.hut()})
