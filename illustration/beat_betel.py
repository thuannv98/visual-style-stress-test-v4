"""First stills of the betel set: the offer, the refusal, the three parts, the tray in Java, the short stack.

    python3 illustration/beat_betel.py [--green]
"""
import math

import math

from shapely import affinity
from shapely.ops import unary_union

from betel import (GREEN_ON, LEAF, areca_half, areca_whole, leaf, lime_dab, lime_pot, open_hand, parcel, pile,
                   pointing_hand, tray, turn)
from smiles import head
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W, Part, blob,
                    ellipse, limb, line, place, poly, rect, write, curve)

FOLDER = "frames/betel-green" if GREEN_ON else "frames/betel"


def scene(name, parts, amp=1.0):
    for p in parts:
        if not p.fill and p.stroke and p.shape.area > 1 and not p.dashed:
            p.fill = PAPER
    write(name, parts, amp, folder=FOLDER)


# ---------- 1 and 2: the offer, the refusal ----------

def offering(x, y, k, tilt=0):
    """Two palms side by side, little fingers touching, reaching right with the parcel across them."""
    out = []
    for name, s in (("far", 1), ("near", -1)):
        hand = open_hand(name, thumb=.35, curl=.12, sleeve=INDIGO)
        out += [p.moved(lambda g: affinity.translate(affinity.rotate(affinity.scale(g, s, 1, origin=(0, 0)), -s * 3, origin=(0, 0)), -s * 192, 0)) for p in hand]
    held = place(turn(parcel(), -90 - tilt), 0, -90, 1.3)
    return place(turn(out + held, 90 + tilt), x, y, k)


def refusing(x, y, k, tilt):
    return place(turn(open_hand("no", thumb=.9, sleeve=INK_L, arm=1500), tilt), x, y, k)


WALL = Part("wall", rect(-20, -20, W + 40, H + 40), fill=OCHRE_L, stroke=0)  # skin is bare paper, so the hands need a colour behind them


def offer():
    return [WALL] + offering(560, 560, .86) + refusing(1470, 700, .84, 12)


def refusal():
    return [WALL] + offering(430, 705, .68, 12) + refusing(1300, 670, 1.08, 6)


# ---------- 5: what it is ----------

def vine():
    """Betel climbing a pole: leaves on alternate sides."""
    out = [Part("pole", rect(-13, -230, 26, 460), fill=OCHRE_L)]
    out.append(Part("vine", limb([(0, 224), (-22, 150), (22, 70), (-22, -10), (22, -90), (-18, -170), (4, -226)], 11), fill=LEAF, stroke=DETAIL))
    for i, (x, y, deg) in enumerate(((-84, 140, 30), (86, 72, -32), (-86, -10, 30), (86, -84, -32), (-72, -160, 34))):
        out += place(turn(leaf(), deg), x, y, .30, prefix=f"v{i}_", stroke=DETAIL)
    return out


def areca_palm():
    """Slender ringed trunk, a short crown, fruit hanging below it."""
    trunk = poly([(-15, -96), (15, -96), (19, 250), (-19, 250)])
    rings = [(line((-22, y), (22, y)), DETAIL, INK) for y in range(-30, 250, 40)]
    out = []
    for i, (dx, dy) in enumerate(((-176, 20), (176, 20), (-188, -74), (188, -74), (-116, -150), (116, -150), (0, -176))):
        spine = [(0, -130), (dx * .55, -130 + dy * .9 - 34), (dx, -130 + dy)]
        c = curve(spine, step=6)
        up, low = [], []  # a feathered blade: saw-toothed on both edges
        for j in range(0, len(c) - 1, 3):
            a, b = c[max(0, j - 1)], c[j + 1]
            n = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
            ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
            size = 26 * math.sin(math.pi * min(1, j / len(c) * .86 + .14)) + 4
            for edge, s in ((up, 1), (low, -1)):
                edge += [(c[j][0] - uy * s * 5, c[j][1] + ux * s * 5), (c[j][0] + ux * 20 - uy * s * size, c[j][1] + uy * 20 + ux * s * size)]
        out.append(Part(f"frond{i}", poly(up + [c[-1]] + low[::-1]), fill=INK_L, stroke=DETAIL, details=[(line(*c), DETAIL, INK)]))
    out.append(Part("trunk", trunk, fill=OCHRE_L, details=rings))
    out.append(Part("crownshaft", blob([(-17, -150, 1), (17, -150, 1), (24, -110), (16, -76, 1), (-16, -76, 1), (-24, -110)]), fill=INK_L, stroke=DETAIL))
    for i, (x, y) in enumerate(((-58, -24), (-36, -14), (-48, 8), (-26, -40), (-70, -2), (58, -24), (36, -14), (48, 8), (26, -40), (70, -2))):
        out.append(Part(f"fruit{i}", ellipse(x, y, 12, 15), fill=OCHRE, stroke=DETAIL))
    return out


def three_parts():
    xs = (690, 1170, 1650)
    out = place(parcel(), 235, 560, 1.06)
    out.append(Part("arrow", rect(0, 0, .1, .1), stroke=0, details=[(line((448, 560), (520, 560)), OUTLINE, INK, "free"), (line((494, 534), (522, 560), (494, 586)), OUTLINE, INK, "free")]))
    out += place(vine(), xs[0], 246, .9, prefix="plant_") + place(leaf(), xs[0], 690, .66)
    out += place(areca_palm(), xs[1], 312, .86, prefix="palm_") + place(areca_whole(), xs[1] - 124, 700, .84) + place(areca_half(), xs[1] + 82, 695, 1.0)
    out += place(lime_pot(), xs[2], 340, .96) + place(lime_dab(), xs[2], 720, 1.1)
    return out


# ---------- 8: Java ----------

def sitter(pid, x, seat, jacket, cloth, k):
    """Cross-legged, cropped at the chest: the source gives an upper garment and a wrapped cloth, and no more."""
    lap = blob([(-176, 4), (-206, -30), (-182, -78), (-120, -92), (-40, -74), (40, -74), (120, -92), (182, -78), (206, -30), (176, 4), (60, 10), (-60, 10)])
    pale = PAPER if cloth in (INDIGO, INK, INK_L) else INK
    # crossed shins under the cloth, and the two bare feet that show they are crossed
    folds = [(line((-188, -24), (-120, -16), (-20, -36), (60, -50), smooth=True), DETAIL, pale), (line((188, -24), (130, -14), (50, -22), smooth=True), DETAIL, pale)]
    feet = [Part(f"foot{s}", blob([(s * 4, 10), (s * 8, -8), (s * 30, -17), (s * 54, -10), (s * 58, 6), (s * 32, 13)]), stroke=OUTLINE, details=[(line((s * q, -2), (s * (q + 2), 8)), DETAIL, INK) for q in (36, 43, 50)]) for s in (-1, 1)]
    body = poly([(-96, -400), (96, -400), (80, -170), (80, -58), (-80, -58), (-80, -170)]).buffer(-6).buffer(6)
    return place([Part("lap", lap, fill=cloth, details=folds), Part("body", body, fill=jacket)] + feet, x, seat, k, prefix=pid + "_")


def sleeve(pid, pts, w0, w1, fill):
    return Part(pid, limb(pts, w0, w1), fill=fill)


def java():
    floor, k = 560, 2.9
    out = [Part("floor", rect(-20, floor, W + 40, H), fill=OCHRE_L)]
    mat = poly([(70, 690), (1850, 690), (1990, 1010), (-70, 1010)])
    out.append(Part("mat", mat, fill=SHELL, details=[(line((70 + 89 * i, 690), (-70 + 103 * i, 1010)), DETAIL, INK) for i in range(1, 20)]))
    gx, hx = 350, 1590
    out += sitter("guest", gx, 890, INDIGO_L, OCHRE, k) + sitter("host", hx, 890, INDIGO, INK_L, k)
    def resting(pid, x, side, fill):  # hand flat on a knee; side -1 on our left
        h = place(turn(open_hand(pid, thumb=.4, sleeve=None, back=True), 180), x + side * 214, 790, .34, flip=side > 0)
        return h + [sleeve(pid + "_arm", [(x + side * 262, -70), (x + side * 318, 330), (x + side * 222, 660)], 176, 112, fill)]
    out += resting("guest_l", gx, -1, INDIGO_L) + resting("guest_r", gx, 1, INDIGO_L) + resting("host_l", hx, 1, INDIGO)
    # the host's right hand, on our left, sets the tray down: fingers under the rim, thumb over it
    fingers = Part("hand_under", limb([(1330, 800), (1250, 850), (1150, 866)], 96, 54), stroke=OUTLINE)
    wrist = unary_union([limb([(1400, 700), (1352, 772), (1318, 806)], 92, 108), limb([(1350, 764), (1290, 776), (1206, 790)], 74, 48)]).buffer(10).buffer(-10)
    out.append(fingers)
    out += place(tray(), 950, 838, 1.5)
    return out + [Part("hand_over", wrist, stroke=OUTLINE), sleeve("host_arm_r", [(hx - 262, -70), (hx - 250, 330), (hx - 180, 650)], 176, 120, INDIGO)]


# ---------- 12: one piece short ----------

def short_stack():
    out = [Part("mat", rect(-20, 560, W + 40, H), fill=OCHRE_L, details=[(line((0, y), (W, y)), DETAIL, INK) for y in range(620, 1080, 62)])]
    out += pile(150, 560, "left") + pile(1690, 560, "right")
    out += place(pile(0, 0, "mine", n=5, gap=RED), 890, 560, 1.28)
    rest = place(turn(open_hand("rest", thumb=.5, sleeve=INDIGO, arm=900, back=True), -10), 590, 950, .6, flip=True)
    return out + rest + place(pointing_hand(), 1024, 566, .8)


if __name__ == "__main__":
    scene("beat01", offer())
    scene("beat02", refusal())
    scene("beat05", three_parts())
    scene("beat08", java())
    scene("beat12", short_stack())
    scene("parcel", place(parcel(), 960, 540, 2.6))
