"""First stills of the tooth-blackening set: two smiles, white teeth in mist, a doorway, the red strip, soldiers."""
import math

from shapely import affinity
from shapely.ops import unary_union

from smiles import BLACK, LIP, WHITE, bowl, bust, head, mouth, seated
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL, W, Part, blob,
                    curve, ellipse, limb, line, place, poly, rect, write)


def scene(name, parts, amp=1.0):
    for p in parts:  # skin is bare paper, but it must still hide what is behind it
        if not p.fill and p.stroke and p.shape.area > 1 and not p.dashed:
            p.fill = PAPER
    write(name, parts, amp, folder="frames/teeth")


# ---------- 1: two smiles ----------

def two_smiles():
    out = []
    for i, (x, teeth) in enumerate(((500, WHITE), (1420, BLACK))):
        out += place(bust() + head(teeth), x, 510, 1.62, prefix=f"w{i}_")
    return out


# ---------- 5: long white teeth in mist ----------

def tooth(cx, top, w, h, up=False):
    """A long rounded tooth, not a fang. up: root at the bottom."""
    g = blob([(-w * .40, 0, 1), (-w * .5, h * .5), (-w * .47, h * .86), (-w * .2, h), (w * .2, h), (w * .47, h * .86), (w * .5, h * .5), (w * .40, 0, 1)])
    if up:
        g = affinity.scale(g, 1, -1, origin=(0, 0))
    return affinity.translate(g, cx, top)


def mist(streaks, fill, pid):
    """Flat drifting streaks with round ends, as woodblock prints draw mist. streaks: (x0, x1, y, thickness)."""
    g = unary_union([limb([(a, y), (b, y)], t) for a, b, y, t in streaks])
    return Part(pid, g.buffer(9).buffer(-18).buffer(9), fill=fill, stroke=0)


def spirit_teeth():
    ps = [Part("night", rect(-10, -10, W + 20, H + 20), fill=INDIGO, stroke=0),
          mist([(90, 700, 130, 44), (260, 980, 170, 40), (-60, 330, 210, 34)], INDIGO_L, "mist_far_a"),
          mist([(1290, 1830, 300, 40), (1500, 2000, 338, 40), (1600, 1790, 262, 34)], INDIGO_L, "mist_far_b"),
          mist([(-60, 250, 610, 40), (40, 360, 648, 34)], INDIGO_L, "mist_far_c"),
          mist([(1560, 1840, 700, 40), (1650, 2000, 738, 40)], INDIGO_L, "mist_far_d")]
    n = 8
    for i in range(n):
        u = (i - (n - 1) / 2) / ((n - 1) / 2)
        ps.append(Part(f"upper{i}", tooth(960 + u * 440, 190 - 26 * u * u, 134 - 22 * abs(u), 448 - 110 * u * u), fill=SHELL, stroke=OUTLINE))
    for i in range(n):
        u = (i - (n - 1) / 2) / ((n - 1) / 2)
        ps.append(Part(f"lower{i}", tooth(960 + u * 376, 960 - 54 * u * u, 112 - 18 * abs(u), 272 - 40 * u * u, True), fill=SHELL, stroke=OUTLINE))
    ps += [mist([(300, 1420, 190, 74), (440, 1660, 238, 66), (700, 1180, 282, 44), (900, 1560, 160, 56)], PAPER, "mist_top"),
           mist([(420, 1500, 930, 64), (240, 1120, 976, 56), (900, 1700, 884, 50), (1180, 1420, 842, 34)], PAPER, "mist_low")]
    return ps


# ---------- 9: the girl in the doorway ----------

def thatch():
    edge = [(-20, 236)]
    for i in range(0, 78):  # bundles of straw cut roughly level
        x, y = i * 25.5, 236 + 9 * math.sin(i * 2.3) + 5 * math.sin(i * 5.1)
        edge += [(x, y), (x + 22, y + 3), (x + 24, y - 4)]
    roof = poly([(-20, -20)] + edge + [(W + 60, -20)])
    straw = [(line((x, 18 + (x * 7) % 60), (x - 8, 96 + (x * 5) % 50)), DETAIL, INK) for x in range(20, W, 62)]
    straw += [(line((x, 158), (x - 6, 226)), DETAIL, INK) for x in range(40, W, 48)]
    return Part("thatch", roof, fill=OCHRE, details=straw)


def doorway():
    step, ground = 838, 984
    wall = [Part("wall", rect(-20, 200, W + 40, step - 190), fill=PAPER, stroke=0,
                 details=[(line((x, y), (x + 26, y - 7)), DETAIL, INK) for x, y in ((130, 330), (250, 560), (90, 700), (300, 340), (210, 770), (1600, 330), (1740, 520), (1640, 690), (1820, 760), (1810, 360))])]
    room = [Part("room", rect(570, 200, 920, step - 200), fill=INDIGO_L, stroke=OUTLINE)]
    posts = [Part(f"post_{i}", rect(x, 200, 44, step - 200), fill=OCHRE, stroke=OUTLINE, details=[(line((x, y), (x + 44, y)), DETAIL, INK) for y in (400, 610)]) for i, x in enumerate((538, 1478))]
    base = [Part("step", rect(-20, step, W + 40, ground - step), fill=OCHRE_L, stroke=OUTLINE),
            Part("yard", rect(-20, ground, W + 40, H), fill=PAPER, stroke=OUTLINE, details=[(line((x, y), (x + 34, y)), DETAIL, INK) for x, y in ((150, 1040), (520, 1052), (1310, 1046), (1700, 1036))])]
    girl = seated(OCHRE, INK, head(None, wrap=INK, small=True, tail=True), tilt=4, prefix="girl_")
    older = seated(INK_L, INK, head(BLACK, eye="smile", small=True, kerchief=True, older=True, smile=.72), tilt=-5, arms="bowl", prefix="older_")
    older += [p.moved(lambda g: g) for p in bowl(0, -96)]
    k = 1.42
    return wall + room + posts + [thatch()] + base + place(older, 1230, step + 4, k) + place(girl, 860, step + 4, k * .94)


# ---------- 11: the red strip ----------

def pinch(gx, gy, flip=False):
    """A hand coming up from below, holding something flat at (gx, gy): finger behind, thumb in front. Returns (behind, front)."""
    f = lambda g: affinity.translate(affinity.scale(g, -1 if flip else 1, 1, origin=(0, 0)), gx, gy)
    fist = unary_union([ellipse(150, 150, 112, 98, 30), limb([(160, 180), (240, 330), (300, 480)], 146, 168), limb([(150, 90), (110, -20), (6, -48)], 82, 58)]).buffer(16).buffer(-16)
    curled = [(line((104 + 42 * i, 232 + 12 * i), (72 + 46 * i, 202 + 16 * i), (88 + 46 * i, 168 + 20 * i), smooth=True), DETAIL, INK) for i in range(2)]
    sleeve = poly([(140, 420), (390, 300), (620, 760), (240, 760)])
    s = "l" if flip else "r"
    return ([Part(f"hand_{s}", fist, fill=PAPER, stroke=OUTLINE, details=curled).moved(f)],
            [Part(f"thumb_{s}", limb([(150, 138), (76, 92), (-6, 26)], 82, 60), fill=PAPER, stroke=OUTLINE).moved(f), Part(f"sleeve_{s}", sleeve, fill=OCHRE, stroke=OUTLINE).moved(f)])


def red_strip():
    """The whole row is one even pale red. The leaf is held level in front of it, pasted side to us, about to be pressed on."""
    s, cx, cy = 3.2, 960, 30
    face = place(bust() + head([LIP] * 8, wrap=INK, eye="down", smile=.88, drop=14, lip=PAPER), cx, cy, s)
    sky = [Part("night", rect(-10, -10, W + 20, H + 20), fill=INDIGO, stroke=0)]
    moon = Part("moon", ellipse(1790, 170, 78, 78).difference(ellipse(1826, 144, 72, 72)), fill=SHELL, stroke=OUTLINE)
    y, half = 700, 430
    sag = lambda x: y + 44 * (1 - (x / half) ** 2)  # bends a little, like the row it is meant for
    xs = [-half + i * half / 8 for i in range(17)]
    edge = lambda d: [(cx + x, sag(x) + d) for x in xs]
    leaf = Part("leaf", poly(edge(-70) + edge(70)[::-1]), fill=OCHRE_L, stroke=OUTLINE,
                details=[(line(*edge(0), smooth=True), OUTLINE, INK)] + [(line(*edge(d), smooth=True), DETAIL, INK) for d in (-52, 52)])
    # brushed on flat from edge to edge, with streaked ends: a rounded, outlined blob reads as food
    top, low = [(cx + x, sag(x) - 58) for x in range(-300, 301, 50)], [(cx + x, sag(x) + 58) for x in range(-300, 301, 50)]
    ends = lambda s: [(cx + s * (300 + e), sag(300) - 58 + 116 * k / 7) for k, e in enumerate((0, 34, 6, 46, 12, 38, 4, 0))]
    coat = poly(top + ends(1) + low[::-1] + ends(-1)[::-1])
    paste = Part("paste", coat, fill=RED, stroke=0, details=[(line(*edge(0), smooth=True), OUTLINE, INK)])
    back_r, front_r = pinch(cx + half - 34, y + 14)
    back_l, front_l = pinch(cx - half + 34, y + 14, True)
    return sky + [moon] + face + back_r + back_l + [leaf, paste] + front_r + front_l


# ---------- 3: jet beads, custard apple ----------

def shine(x, y, r):
    return (affinity.rotate(ellipse(x - r * .36, y - r * .36, r * .2, r * .11), -45, origin=(x - r * .36, y - r * .36)), 0, SHELL)


def custard_apple(cx, cy, r):
    """Whole fruit behind, half in front: knobbly rind, pale flesh in segments, glossy black seeds."""
    def rind(x, y, r):
        bumps = [ellipse(x + r * .93 * math.cos(a), y + r * .93 * math.sin(a), r * .2, r * .2) for a in [2 * math.pi * k / 15 for k in range(15)]]
        return unary_union([ellipse(x, y, r, r)] + bumps)
    wx, wy = cx - r * .95, cy - r * .55
    scales = []
    for row in range(-3, 4):
        for col in range(-3, 4):
            x, y = wx + (col + (row % 2) / 2) * r * .42, wy + row * r * .34
            scales.append((line((x - r * .2, y - r * .06), (x - r * .12, y + r * .14), (x + r * .12, y + r * .14), (x + r * .2, y - r * .06), smooth=True), DETAIL, INK))
    whole = Part("fruit", rind(wx, wy, r * .92), fill=OCHRE, stroke=OUTLINE, details=scales)
    stalk = Part("stalk", limb([(wx, wy - r * .9), (wx + r * .08, wy - r * 1.22)], r * .13, r * .09), fill=INK, stroke=0)
    half = Part("half_rind", rind(cx, cy, r), fill=OCHRE, stroke=OUTLINE)
    flesh = Part("half_flesh", ellipse(cx, cy, r * .84, r * .84), fill=SHELL, stroke=DETAIL,
                 details=[(line((cx + r * .2 * math.cos(a), cy + r * .2 * math.sin(a)), (cx + r * .84 * math.cos(a), cy + r * .84 * math.sin(a))), DETAIL, OCHRE) for a in [2 * math.pi * (k + .5) / 9 - math.pi / 2 for k in range(9)]])
    seeds = []
    for k in range(9):
        a = 2 * math.pi * k / 9 - math.pi / 2
        x, y = cx + r * .53 * math.cos(a), cy + r * .53 * math.sin(a)
        g = affinity.rotate(ellipse(x, y, r * .175, r * .095), math.degrees(a), origin=(x, y))
        seeds.append(Part(f"seed{k}", g, fill=INK, stroke=0, details=[(affinity.translate(affinity.rotate(ellipse(x, y, r * .06, r * .018), math.degrees(a), origin=(x, y)), -r * .025, -r * .03), 0, SHELL)]))
    return [stalk, whole, half, flesh] + seeds


def matching_shine():
    n, beads, thread = 9, [], []
    for i in range(n):
        u = (i - (n - 1) / 2) / ((n - 1) / 2)
        thread.append((500 + u * 350, 330 - 120 * u * u))
    cord = Part("cord", rect(0, 0, .1, .1), stroke=0, details=[(line((96, 130), *thread, (904, 130), smooth=True), DETAIL, INK, "free")])
    for i, (x, y) in enumerate(thread):
        beads.append(Part(f"bead{i}", ellipse(x, y, 42, 42), fill=INK, stroke=0, details=[shine(x, y, 42)]))
    smile = place(mouth(BLACK, lip=LIP), 1440, 500, 2.75)
    return [cord] + beads + custard_apple(610, 760, 190) + smile


# ---------- 8: betel or dye ----------

def leaf_and_nut():
    leaf = blob([(0, -230, 1), (-64, -268), (-176, -240), (-238, -120), (-206, 30), (-96, 150), (-26, 206), (22, 272, 1), (40, 200), (110, 140), (212, 20), (238, -120), (176, -240), (64, -268)])
    veins = [(line((0, -230), (4, 40), (20, 262), smooth=True), OUTLINE, INK)]
    for s in (-1, 1):
        veins += [(line((0, -224), (s * 88, -120), (s * 100, 30), (s * 40, 150), smooth=True), DETAIL, INK), (line((0, -226), (s * 146, -170), (s * 186, -70), (s * 150, 50), smooth=True), DETAIL, INK)]
    stalk = Part("betel_stalk", limb([(0, -226), (14, -290), (54, -336)], 16, 12), fill=INK, stroke=0)
    out = place([stalk, Part("betel", leaf, fill=INDIGO_L, stroke=OUTLINE, details=veins)], 330, 520, 1.12)
    nut = blob([(0, -150, 1), (-70, -120), (-104, -20), (-86, 90), (0, 146), (86, 90), (104, -20), (70, -120)])
    fibre = [(line((x * .6, -112), (x, 0), (x * .7, 104), smooth=True), DETAIL, INK) for x in (-54, 0, 54)]
    cap = blob([(-14, -186, 1), (14, -186, 1), (30, -150), (84, -128), (78, -84), (34, -104), (0, -78), (-34, -104), (-78, -84), (-84, -128), (-30, -150)])
    return out + place([Part("areca", nut, fill=OCHRE, stroke=OUTLINE, details=fibre), Part("areca_cap", cap, fill=OCHRE_L, stroke=OUTLINE)], 740, 640, 1.05)


def big_tooth(x, y, fill, pid, details=()):
    """An upper front tooth: narrow at the gum, broad at the biting edge."""
    g = blob([(-92, -240), (-104, -120), (-128, 60), (-124, 176), (-84, 204), (0, 208), (84, 204), (124, 176), (128, 60), (104, -120), (92, -240)])
    return place([Part(pid, g, fill=fill, stroke=OUTLINE, details=list(details))], x, y, 1.0)


def betel_or_dye():
    # darkest at the gum and along the sides, where stain gathers
    stain = [(blob([(-150, -260), (150, -260), (150, 90), (112, 130), (92, 30), (62, -84), (12, -116), (-40, -96), (-78, -10), (-100, 100), (-150, 130)]), 0, INK_L)]
    gloss = [(limb([(-66, -60), (-82, 40), (-80, 110)], 22, 13), 0, SHELL), (ellipse(-74, 150, 8, 12), 0, SHELL)]
    x1, x2, y = 1276, 1548, 500
    arch = lambda x: [(x - 132, 372), (x - 110, 330), (x - 60, 302), (x, 292), (x + 60, 302), (x + 110, 330), (x + 132, 372)]
    gum = Part("gum", blob([(1060, 170), (1412, 150), (1764, 170), (1790, 280), (1700, 390, 1)] + arch(x2)[::-1] + arch(x1)[::-1] + [(1124, 390, 1), (1034, 280)]), fill=LIP, stroke=OUTLINE)
    return leaf_and_nut() + big_tooth(x1, y, OCHRE, "tooth_betel", stain) + big_tooth(x2, y, INK, "tooth_dye", gloss) + [gum]


# ---------- 12: iron and tannins ----------

def crystal(x, y, s, rot=0):
    """A blocky crystal: three flat faces."""
    f = lambda g: affinity.translate(affinity.rotate(affinity.scale(g, s, s, origin=(0, 0)), rot, origin=(0, 0)), x, y)
    top, left, right = poly([(-46, -40), (6, -92), (44, -60), (0, -20)]), poly([(-46, -40), (0, -20), (-8, 74), (-52, 40)]), poly([(44, -60), (0, -20), (-8, 74), (40, 34)])
    return [Part(f"cr_{x}_{i}", f(g), fill=c, stroke=DETAIL) for i, (g, c) in enumerate(((top, SHELL), (left, INDIGO_L), (right, PAPER)))]


def gall(x, y, s, flip=False):
    """The horned gall of the Asian sumac: a hollow lump with blunt points."""
    g = blob([(-84, 16), (-96, -14), (-74, -30), (-58, -34), (-50, -72), (-30, -76), (-18, -50), (2, -58), (20, -88), (42, -80), (42, -48), (66, -42), (92, -48), (98, -24), (80, 4), (86, 34), (54, 48), (0, 58), (-54, 48)])
    return place([Part(f"gall_{x}", g, fill=OCHRE, stroke=OUTLINE, details=[(line((-40, 10), (-10, 22), (24, 16), smooth=True), DETAIL, INK), (line((-14, -50), (-6, -20)), DETAIL, INK), (line((50, -34), (34, -10)), DETAIL, INK)])], x, y, s, flip=flip)


def cup(x, y, tilt, fill, pid):
    f = lambda g: affinity.translate(affinity.rotate(g, tilt, origin=(0, 0)), x, y)
    body = blob([(-92, -60, 1), (92, -60, 1), (66, 60), (40, 78, 1), (-40, 78, 1), (-66, 60)])
    return [Part(pid, body, fill=SHELL, stroke=OUTLINE).moved(f), Part(pid + "_liquid", ellipse(0, -60, 92, 20), fill=fill, stroke=DETAIL).moved(f)]


def black_mix():
    bowl_g = blob([(610, 640, 1), (1310, 640, 1), (1240, 830), (1090, 940, 1), (830, 940, 1), (680, 830)])
    stream = lambda pts, c, pid: Part(pid, limb(pts, 30, 24), fill=c, stroke=DETAIL)
    ps = [Part("bowl", bowl_g, fill=SHELL, stroke=OUTLINE), Part("black", ellipse(960, 640, 350, 74), fill=INK, stroke=OUTLINE, details=[(line((760, 660), (900, 686), (1060, 682), smooth=True), DETAIL, SHELL)])]
    ps += [stream([(722, 330), (800, 400), (838, 520), (846, 632)], INDIGO_L, "pour_iron"), stream([(1198, 330), (1120, 400), (1082, 520), (1074, 632)], OCHRE_L, "pour_tannin")]
    ps += cup(640, 290, 48, INDIGO_L, "cup_iron") + cup(1280, 290, -48, OCHRE_L, "cup_tannin")
    ps += crystal(200, 560, 1.35, -6) + crystal(350, 600, 1.1, 14) + crystal(250, 690, 1.5, 4) + crystal(420, 710, 1.0, -12)
    # a sumac spray: paired toothless leaflets on a winged stem, one gall growing on it
    stem = [Part("sumac_stem", limb([(1500, 700), (1590, 560), (1720, 440)], 12, 8), fill=INK, stroke=0)]
    for i, (x, y, rot) in enumerate(((1535, 545, -8), (1610, 460, -10), (1650, 590, 70), (1740, 510, 72), (1790, 380, 32))):
        g = blob([(-74, 0, 1), (-30, -30), (24, -28), (76, 0, 1), (24, 28), (-30, 30)])
        f = lambda q: affinity.translate(affinity.rotate(q, -rot if i == 4 else rot, origin=(0, 0)), x, y)
        stem.append(Part(f"leaflet{i}", f(g), fill=INDIGO_L, stroke=DETAIL, details=[(f(line((-70, 0), (70, 0))), DETAIL, INK)]))
    return ps + stem + gall(1560, 690, 1.0) + gall(1745, 715, 1.05, True)


# ---------- 14: coconut shell, then the smile ----------

def coconut_finish():
    flame = lambda x, h, w: blob([(x, 850 - h, 1), (x - w * .3, 850 - h * .6), (x - w * .5, 850 - h * .25), (x - w * .3, 850), (x + w * .3, 850), (x + w * .5, 850 - h * .3), (x + w * .22, 850 - h * .55)])
    logs = [Part(f"log{i}", limb(p, 40), fill=INK_L, stroke=OUTLINE) for i, p in enumerate((((250, 880), (690, 850)), ((260, 846), (700, 890))))]
    fire = [Part("flame_l", flame(370, 290, 130), fill=OCHRE, stroke=OUTLINE), Part("flame_r", flame(590, 280, 130), fill=OCHRE, stroke=OUTLINE), Part("flame", flame(480, 240, 150), fill=OCHRE, stroke=OUTLINE), Part("flame_in", flame(480, 120, 70), fill=SHELL, stroke=DETAIL)]
    # half a dry shell on a knife blade: hairy outside, broken rim
    rim = [(290, 326), (316, 318), (338, 330), (372, 322), (398, 296), (436, 290), (452, 308), (496, 312), (520, 326), (566, 320), (584, 300), (622, 306), (646, 324), (670, 330)]
    shell = Part("shell", poly(rim + curve([(670, 330, 1), (652, 440), (570, 526), (480, 540), (390, 526), (308, 440), (290, 330, 1)])), fill=INK_L, stroke=OUTLINE,
                 details=[(line((x, y), (x + 8 * (1 if (x + y) % 3 else -1), y + 26)), DETAIL, INK) for x in range(330, 650, 34) for y in range(384 + (x % 4) * 6, 520, 44)])
    hairs = Part("hairs", rect(0, 0, .1, .1), stroke=0, details=[(line((480 + 188 * c, 350 + 180 * q), (480 + 216 * c, 356 + 196 * q)), DETAIL, INK, "free") for c, q in ((-1, .1), (-.97, .35), (-.86, .6), (-.66, .84), (1, .1), (.97, .35), (.86, .6), (.66, .84))])
    hollow = Part("hollow", poly(rim + curve([(670, 330), (600, 366), (480, 376), (360, 366), (290, 330)])), fill=OCHRE_L, stroke=OUTLINE)
    blade = Part("blade", blob([(200, 540, 1), (640, 540, 1), (770, 556, 1), (690, 584), (200, 588, 1)]), fill=SHELL, stroke=OUTLINE)
    handle = Part("handle", rect(50, 538, 156, 50).buffer(-8).buffer(8), fill=OCHRE, stroke=OUTLINE)
    drop = lambda x, y, r: blob([(x, y - r * 1.9, 1), (x - r * .8, y - r * .3), (x - r * .7, y + r * .6), (x, y + r), (x + r * .7, y + r * .6), (x + r * .8, y - r * .3)])
    drops = [Part("drop_a", drop(772, 624, 24), fill=INK, stroke=0, details=[(ellipse(764, 626, 4, 8), 0, SHELL)]), Part("drop_b", drop(772, 730, 20), fill=INK, stroke=0)]
    dish = [Part("dish", blob([(700, 836, 1), (850, 836, 1), (820, 884), (790, 896, 1), (760, 896, 1), (730, 884)]), fill=SHELL, stroke=OUTLINE), Part("dish_oil", ellipse(775, 836, 75, 13), fill=INK, stroke=DETAIL)]
    ground = Part("ground", rect(-20, 896, W + 40, H), fill=OCHRE_L, stroke=OUTLINE)
    girl = place(bust() + head(BLACK, wrap=INK, eye="smile", tail=True, lip=PAPER), 1420, 500, 1.45)
    return [ground] + logs + fire + [hairs, shell, hollow, blade, handle] + drops + dish + girl


# ---------- 16: soldiers ----------

def soldier(step=0, pole="spear", flag=RED):
    """Marching right. One solid shape: long hair wound into a knot, short jacket, wide trousers to the knee, bare feet."""
    face = blob([(-36, -372), (-38, -340), (-24, -312), (6, -302), (28, -310), (33, -328), (44, -337), (35, -350), (34, -374), (0, -396)])
    skull = blob([(-14, -318), (-40, -326), (-52, -366), (-36, -402), (4, -412), (34, -396), (37, -368), (0, -350)])
    knot = unary_union([ellipse(-54, -404, 25, 20, -38), limb([(-46, -396), (-24, -384)], 22, 34)])
    # a grown man's head is a little smaller against the body than in the seated figures
    small = lambda g: affinity.scale(g, .88, .88, origin=(0, -304))
    face, skull, knot = small(face), small(skull), small(knot)
    neck = rect(-14, -318, 27, 34)
    body = blob([(-14, -304, 1), (-42, -286), (-44, -210), (-54, -138, 1), (46, -138, 1), (38, -210), (34, -284), (14, -304, 1)])
    if step == 0:
        legs = [[(-16, -150), (-34, -92), (-46, -58)], [(16, -150), (38, -98), (44, -58)]]
        shins = [[(-44, -72), (-64, -40), (-82, -14)], [(44, -72), (50, -40), (52, -10)]]
    else:
        legs = [[(-12, -150), (-16, -92), (-20, -60)], [(12, -150), (24, -96), (28, -60)]]
        shins = [[(-20, -72), (-40, -44), (-60, -26)], [(28, -72), (24, -40), (22, -10)]]
    solid = [face, skull, knot, neck, body] + [limb(l, 48, 40) for l in legs] + [limb(l, 23, 16) for l in shins]
    for (x, y), r in ((shins[0][-1], 34), (shins[1][-1], 0)):
        solid.append(affinity.rotate(unary_union([ellipse(x - 2, y, 11, 10), ellipse(x + 13, y + 4, 22, 7)]), r, origin=(x, y)))
    solid += [limb([(8, -270), (44, -222), (76, -236)], 30, 21), limb([(-18, -272), (-26, -206), (72, -186)], 30, 21), ellipse(79, -237, 13, 13), ellipse(75, -187, 13, 13)]
    solid = unary_union([g.buffer(0) for g in solid]).buffer(3).buffer(-3)
    hairline = line((36, -372), (12, -366), (-10, -352), (-16, -326), smooth=True)
    hairline = small(hairline)
    out = [Part("shaft", limb([(74, -120), (88, -640)], 10), fill=INK, stroke=0)]
    if pole == "flag":
        g = blob([(86, -634, 1), (20, -642), (-50, -620), (-128, -630, 1), (-116, -566), (-130, -502, 1), (-50, -494), (16, -514), (84, -506, 1)])
        out.append(Part("flag", g, fill=flag, stroke=OUTLINE, details=[(line((44, -616), (-30, -604), (-100, -604), smooth=True), DETAIL, INK), (line((44, -532), (-30, -518), (-104, -520), smooth=True), DETAIL, INK)]))
    else:
        out.append(Part("blade", blob([(90, -712, 1), (76, -670), (81, -634, 1), (95, -634, 1), (104, -670)]), fill=INK, stroke=0))
    knot_line = small(line((-40, -418), (-30, -400), (-38, -380), smooth=True))
    out.append(Part("figure", solid, fill=INK, stroke=0, details=[(hairline, DETAIL, PAPER), (knot_line, DETAIL, PAPER)]))
    return out


def march():
    ground = 900
    ps = [Part("ground", rect(-20, ground, W + 40, H), fill=OCHRE_L, stroke=OUTLINE)]
    for i, (x, pole) in enumerate(((150, "spear"), (420, "flag"), (690, "spear"), (960, "spear"))):
        ps += place(soldier(i % 2, pole, LIP), x, ground + 6, 1.12, prefix=f"s{i}_")
    return ps + place(soldier(0, "flag"), 1650, ground + 56, 1.42, prefix="front_")


if __name__ == "__main__":
    scene("beat01", two_smiles())
    scene("beat05", spirit_teeth())
    scene("beat09", doorway())
    scene("beat11", red_strip())
    scene("beat16", march())
    scene("beat03", matching_shine())
    scene("beat08", betel_or_dye())
    scene("beat12", black_mix())
    scene("beat14", coconut_finish())
