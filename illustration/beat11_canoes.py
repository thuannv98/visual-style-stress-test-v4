"""Beat 11: whole canoes seen from above at an angle. 

Left, one narrow hull and its float. Right, two equal hulls under one deck. Neither is shown as
coming first. The part being added is red.
"""
import json
import math

import cargo as goods
import crew
from canoe import Hull, View, float_and_poles, lashing, slab, standing, tube
from svgkit import DETAIL, H, INDIGO, OCHRE, OCHRE_L, RED, W, Part, hatch, rect, write_layers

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


# ---------- the rocking hull ----------
POLES, FLOAT, STEADY = 2.2, 3.2, 4.6             # seconds: poles reach out, float is tied on, canoe is steady


def lean(t):
    """Degrees the hull leans at t seconds. Wide on its own, then the float stops it."""
    size = 10 if t < POLES else 10 - 4 * (t - POLES) / (FLOAT - POLES) if t < FLOAT else max(0, 5 * (1 - (t - FLOAT) / (STEADY - FLOAT)))
    return round(size * math.sin(2 * math.pi * t / 1.7))


if __name__ == "__main__":
    big = lambda roll: View(960, 560, 190, roll=roll)
    left, right = View(455, 480, 98), View(1400, 480, 102)
    name = lambda a: f"m{-a}" if a < 0 else f"p{a}"
    turns = {k: [lean(i / 10) for i in range(a, b)] for k, (a, b) in {"hull": (0, 47), "poles": (22, 33), "float": (32, 47)}.items()}
    layers = {"sea": sea()}
    for a in set(turns["hull"]):
        layers["hull_" + name(a)] = LONE.parts(big(a), "hull")
    for a in set(turns["poles"]):
        layers["poles_" + name(a)] = [p for p in float_and_poles(big(a), LONE, OUT, 5.2, RED) if "float" not in p.id]
    for a in set(turns["float"]):
        layers["float_" + name(a)] = float_and_poles(big(a), LONE, OUT, 5.2, RED)
    hull, arm = outrigger(left)
    hulls, beams, deck = double(right, RED)
    red_hull = TWINS[1].parts(right, "far_hull", RED)
    far = [p for p in hulls if p.id.startswith("far")]
    near = [p for p in hulls if p.id.startswith("near")]
    goods_ = load(right)
    pick = lambda k: [p for p in goods_ if p.id.startswith(k)]
    layers |= {"outrigger": hull + arm, "far": far, "far_new": red_hull, "near": near, "beams": beams, "deck": deck,
               "person": pick("crew_"), "food": pick("basket_"), "pig": pick("pig_"), "plant": pick("shoot_")}
    write_layers("beats/beat11", layers, pad={k: 40 for k in layers if k != "sea"})
    print(json.dumps({k: [f"beats/beat11/{k}_{name(a)}" for a in v] for k, v in turns.items()}))
