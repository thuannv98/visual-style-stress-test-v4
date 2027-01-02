"""First stills of the betel set: the offer, the refusal, the three parts, the tray in Java, the short stack.

    python3 illustration/beat_betel.py
"""
import math

import math

from shapely import affinity
from shapely.ops import unary_union

from betel import (LEAF, areca_half, areca_whole, leaf, lime_dab, lime_pot, open_hand, parcel, pile,
                   pointing_hand, tray, turn)
from smiles import head
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W, Part, blob,
                    ellipse, limb, line, place, poly, rect, write, curve)

FOLDER = "frames/betel"


def scene(name, parts, amp=1.0):
    for p in parts:
        if not p.fill and p.stroke and p.shape.area > 1 and not p.dashed:
            p.fill = PAPER
    write(name, parts, amp, folder=FOLDER)


# ---------- 1 and 2: the offer, the refusal ----------

def offering(x, y, k, tilt=0, gift=None, sleeve=INDIGO):
    """Two palms side by side, little fingers touching, reaching right with the parcel across them."""
    out = []
    for name, s in (("far", 1), ("near", -1)):
        hand = open_hand(name, thumb=.35, curl=.12, sleeve=sleeve)
        out += [p.moved(lambda g: affinity.translate(affinity.rotate(affinity.scale(g, s, 1, origin=(0, 0)), -s * 3, origin=(0, 0)), -s * 192, 0)) for p in hand]
    held = place(turn(parcel() if gift is None else gift, -90 - tilt), 0, -90, 1.3)
    return place(turn(out + held, 90 + tilt), x, y, k)


def refusing(x, y, k, tilt, spread=0.0):
    """A right hand, palm to us: thumb on our right. A left hand would add a second rudeness in Indonesia."""
    return place(turn(place(open_hand("no", spread, .9, sleeve=INK_L, arm=1500), flip=True), tilt), x, y, k)


WALL = Part("wall", rect(-20, -20, W + 40, H + 40), fill=OCHRE_L, stroke=0)  # skin is bare paper, so the hands need a colour behind them


def offer():
    return [WALL] + offering(560, 560, .86) + refusing(1440, 700, .84, 8)


def refusal():
    return [WALL] + offering(430, 705, .68, 12) + refusing(1330, 690, 1.08, 5)


# ---------- 5: what it is ----------

def vine():
    """Betel climbing a pole: leaves on alternate sides."""
    out = [Part("pole", rect(-13, -230, 26, 460), fill=OCHRE_L)]
    out.append(Part("vine", limb([(0, 224), (-22, 150), (22, 70), (-22, -10), (22, -90), (-18, -170), (4, -226)], 11), fill=LEAF, stroke=DETAIL))
    for i, (x, y, deg) in enumerate(((-84, 140, 30), (86, 72, -32), (-86, -10, 30), (86, -84, -32), (-72, -160, 34))):
        out += place(turn(leaf(), deg), x, y, .30, prefix=f"v{i}_", stroke=DETAIL)
    return out


def areca_palm():
    """Thin ringed trunk, a small crown of arching fronds, fruit hanging below the smooth green shaft."""
    out = []
    for i, (dx, dy, lift) in enumerate(((-168, 34, 70), (168, 34, 70), (-170, -50, 70), (170, -50, 70), (-92, -120, 40), (92, -120, 40))):
        spine = [(0, -150), (dx * .5, -150 + dy * .5 - lift), (dx, -150 + dy)]
        c = curve(spine, step=6)
        n = len(c) - 1
        up, low = [], []
        for j, (x, y) in enumerate(c):
            a, b = c[max(0, j - 1)], c[min(n, j + 1)]
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            w = 27 * math.sin(math.pi * (.06 + .92 * j / n)) ** .7
            nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
            up.append((x + nx * w, y + ny * w)), low.append((x - nx * w, y - ny * w))
        ribs = [(line(up[min(n, j + 3)], c[j], low[min(n, j + 3)]), DETAIL, INK) for j in range(4, n - 2, 5)]
        out.append(Part(f"frond{i}", poly(up + low[::-1]), fill=INK_L, stroke=DETAIL, details=[(line(*c), DETAIL, INK)] + ribs))
    out.append(Part("trunk", poly([(-9, -96), (9, -96), (12, 250), (-12, 250)]), fill=OCHRE_L, stroke=DETAIL, details=[(line((-14, y), (14, y)), DETAIL, INK) for y in range(-20, 250, 34)]))
    out.append(Part("crownshaft", blob([(-10, -160, 1), (10, -160, 1), (17, -120), (11, -66, 1), (-11, -66, 1), (-17, -120)]), fill=INK_L, stroke=DETAIL))
    for i, (x, y) in enumerate(((-50, -26), (-28, -18), (-40, 4), (-20, -44), (-60, -4), (50, -26), (28, -18), (40, 4), (20, -44), (60, -4))):
        out.append(Part(f"fruit{i}", ellipse(x, y, 11, 14), fill=OCHRE, stroke=DETAIL))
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

def sitter(pid, x, seat, jacket, cloth, k, trousers=False):
    """Cross-legged, cropped at the chest: the source gives an upper garment and one cloth wrapped round the lower body.
    The cloth is a single piece stretched from knee to knee; only the bare feet come out below it."""
    pale = PAPER if cloth in (INDIGO, INK, INK_L) else INK
    torso = Part("body", poly([(-78, -400), (78, -400), (76, -60), (-76, -60)]), fill=jacket)
    wrap = blob([(-78, -84, 1), (-130, -82), (-170, -56), (-172, -24), (-140, -4), (-70, -6), (0, -14), (70, -6), (140, -4), (172, -24), (170, -56), (130, -82), (78, -84, 1), (0, -76)])
    folds = [(line((34, -78), (14, -50), (-30, -14), smooth=True), OUTLINE, pale),   # the free edge, lapped over the front
             (line((-58, -66), (-100, -50), (-146, -48), smooth=True), DETAIL, pale), (line((62, -62), (104, -48), (148, -46), smooth=True), DETAIL, pale),
             (line((-44, -40), (-84, -24), (-126, -20), smooth=True), DETAIL, pale)]
    def foot(s):  # crossed at the ankle: each foot points away from the middle
        g = blob([(-s * 14, 2), (s * 4, -24), (s * 50, -20), (s * 88, -2), (s * 98, 8), (s * 92, 17), (s * 40, 19), (-s * 6, 16)])
        return Part(f"foot{s}", g, details=[(line((s * q, 2), (s * (q - 3), 13)), DETAIL, INK) for q in (76, 84)])
    if trousers:
        leg = lambda s: Part(f"shin{s}", limb([(s * 140, -50), (s * 60, -32), (-s * 62, 6)], 54, 32), fill=cloth)
        thighs = Part("thighs", unary_union([limb([(0, -52), (s * 76, -62), (s * 132, -52)], 66, 62) for s in (-1, 1)]), fill=cloth)
        out = [affinity.translate(f.shape, s * 48, 8) for f, s in ((foot(-1), -1), (foot(1), 1))]
        return place([torso, thighs, Part("foot_r", out[1]), leg(-1), Part("foot_l", out[0]), leg(1)], x, seat, k, prefix=pid + "_")
    return place([torso, foot(-1), foot(1), Part("wrap", wrap, fill=cloth, details=folds)], x, seat, k, prefix=pid + "_")


def sleeve(pid, pts, w0, w1, fill):
    return Part(pid, limb(pts, w0, w1), fill=fill)


def java():
    floor, k = 600, 2.7
    out = [Part("floor", rect(-20, floor, W + 40, H), fill=OCHRE_L)]
    mat = poly([(70, 740), (1850, 740), (1990, 1040), (-70, 1040)])
    out.append(Part("mat", mat, fill=SHELL, details=[(line((70 + 89 * i, 740), (-70 + 103 * i, 1040)), DETAIL, INK) for i in range(1, 20)]))
    gx, hx, seat = 372, 1600, 900
    out += sitter("guest", gx, seat, INDIGO_L, OCHRE, k) + sitter("host", hx, seat, INDIGO, INK_L, k)

    def resting(pid, x, side, fill):  # elbow bent, hand laid over the knee; side -1 on our left
        h = place(turn(place(open_hand(pid, thumb=.5, sleeve=None, back=True), flip=side > 0), 180 - side * 24), x + side * 322, 712, .25)
        return h + [sleeve(pid + "_arm", [(x + side * 196, -60), (x + side * 280, 330), (x + side * 294, 400), (x + side * 296, 590)], 146, 92, fill)]
    out += resting("guest_l", gx, -1, INDIGO_L) + resting("guest_r", gx, 1, INDIGO_L) + resting("host_l", hx, 1, INDIGO)
    # the host's right hand, on our left, sets the tray down: fingers under the rim, thumb over it
    dx, dy = -22, 104
    at = lambda pts: [(a + dx, b + dy) for a, b in pts]
    fingers = Part("hand_under", limb(at([(1330, 800), (1250, 850), (1150, 866)]), 92, 52))
    grip = unary_union([limb(at([(1374, 690), (1352, 772), (1318, 806)]), 88, 104), limb(at([(1350, 764), (1290, 776), (1206, 790)]), 72, 46)]).buffer(10).buffer(-10)
    out.append(fingers)
    out += place(tray(), 1018, 930, 1.1)
    return out + [Part("hand_over", grip), sleeve("host_arm_r", [(hx - 196, -60), (hx - 268, 330), (hx - 272, 430), (1350, 730)], 146, 104, INDIGO)]


# ---------- 12: one piece short ----------

def short_stack():
    out = [Part("mat", rect(-20, 560, W + 40, H), fill=OCHRE_L, details=[(line((0, y), (W, y)), DETAIL, INK) for y in range(620, 1080, 62)])]
    # by rank: one neighbour is due more, the other less, and the middle man is short of his own share
    out += pile(150, 560, "left", base=4) + pile(1690, 560, "right", base=2)
    out += place(pile(0, 0, "mine", missing=1, gap=RED), 920, 560, 1.28)
    rest = place(turn(open_hand("rest", thumb=.5, sleeve=INDIGO, arm=900, back=True), -10), 640, 960, .6, flip=True)
    return out + rest + place(pointing_hand(), 1054, 566, .8)


if __name__ == "__main__":
    scene("beat01", offer())
    scene("beat02", refusal())
    scene("beat05", three_parts())
    scene("beat08", java())
    scene("beat12", short_stack())
    scene("parcel", place(parcel(), 960, 540, 2.6))
