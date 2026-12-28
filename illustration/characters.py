"""Vietnamese exam candidates and officials, built from separate parts so they can be posed.

Local coordinates: origin between the feet, y up is negative, a standing figure is 4 heads
(400 units) tall. Skin is never filled. Every joint has its own part and a pivot in PIVOTS.
"""
import math

from shapely import affinity
from shapely.ops import unary_union

from svgkit import (DETAIL, INDIGO, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, SHELL,
                    Part, blob, ellipse, fuse, limb, line, poly, rect)

# In part names, l and r are the left and right of the picture, not of the person.
# Where each part turns, per pose. The key is the start of the part id.
PIVOTS = {
    "standing": {"head": (0, -304), "arm_l_upper": (-52, -272), "arm_l_fore": (-84, -212), "arm_l_hand": (-92, -156),
                 "arm_r_upper": (52, -272), "arm_r_fore": (84, -212), "arm_r_hand": (92, -156),
                 "leg_l": (-28, -110), "leg_r": (28, -110)},
    "walking": {"head": (0, -304), "arm_far_upper": (6, -268), "arm_far_fore": (44, -222), "arm_far_hand": (84, -178),
                "arm_near_upper": (-10, -266), "arm_near_fore": (-34, -192), "arm_near_hand": (16, -164),
                "leg_back": (-4, -120), "leg_front": (4, -120)},
    "writing": {"head": (0, -264), "arm_l_upper": (-60, -222), "arm_l_fore": (-130, -164), "arm_l_hand": (-74, -122),
                "arm_r_upper": (60, -222), "arm_r_fore": (118, -148), "arm_r_hand": (94, -104)},
}


def head_front(look=0, tilt=0, turban=INK, at=(0, 0)):
    """Front view. look > 0 lowers the gaze, tilt turns the head in degrees."""
    face = blob([(-41, -372), (-42, -345), (-33, -315), (0, -300), (33, -315), (42, -345), (41, -372), (0, -392)])
    # Two strokes and nothing else: upright when looking ahead, a soft arc when looking down.
    # Never slanted, so the face cannot read as a caricature.
    if look:
        eyes = [(line((sx - 10, -345 + look), (sx, -340 + look), (sx + 10, -345 + look), smooth=True), DETAIL, INK) for sx in (-18, 18)]
    else:
        eyes = [(line((sx, -350), (sx, -340)), DETAIL, INK) for sx in (-17, 17)]
    ears = unary_union([ellipse(-43, -343, 9, 13), ellipse(43, -343, 9, 13)])
    band = blob([(-47, -364), (-49, -384), (-30, -402), (0, -408), (30, -402), (49, -384), (47, -364), (22, -371), (0, -373), (-22, -371)])
    folds = [(line((-46, -374), (-12, -390), (30, -401), smooth=True), DETAIL, PAPER),
             (line((46, -374), (18, -386), (2, -390), smooth=True), DETAIL, PAPER)]
    ps = [Part("head_ears", ears, stroke=DETAIL), Part("head_face", face, stroke=OUTLINE, details=eyes),
          Part("head_turban", band, fill=turban, stroke=DETAIL, details=folds)]
    return _turn(ps, tilt, (0, -304), at)


def head_side(look=0, tilt=0, turban=INK, at=(0, 0), hat=False):
    """Profile facing right."""
    face = blob([(-36, -372), (-38, -340), (-24, -312), (6, -302), (28, -310), (33, -328),
                 (44, -337), (35, -350), (34, -374), (0, -392)])
    eye = [(line((21, -352 + look), (21, -341 + look)), DETAIL, INK)]
    ear = Part("head_ear", ellipse(-8, -342, 8, 12), stroke=DETAIL)
    ps = [Part("head_face", face, details=eye), ear]
    if hat:
        cone = blob([(-88, -366, 1), (0, -432, 1), (88, -366, 1), (0, -358)])
        ribs = [(line((0, -432), (x, -350)), DETAIL, INK) for x in (-52, -18, 18, 52)]
        ribs += [(line((-46, -396), (0, -391), (46, -396), smooth=True), DETAIL, INK)]
        strap = [(line((-30, -366), (-12, -322), (8, -301), smooth=True), DETAIL, INK, "free")]
        ps[0].details += strap
        ps.append(Part("head_hat", cone, fill=OCHRE_L, details=ribs))
    else:
        band = blob([(-42, -362), (-46, -384), (-26, -404), (6, -407), (36, -394), (40, -374), (16, -372), (-14, -366)])
        ps.append(Part("head_turban", band, fill=turban, stroke=DETAIL, details=[
            (line((-42, -372), (-6, -392), (32, -399), smooth=True), DETAIL, PAPER),
            (line((-20, -368), (14, -380), (40, -384), smooth=True), DETAIL, PAPER)]))
    return _turn(ps, tilt, (0, -304), at)


def _turn(ps, deg, pivot, at):
    out = []
    for p in ps:
        out.append(p.moved(lambda g: affinity.translate(affinity.rotate(g, deg, origin=pivot), *at)))
    return out


def hand(x, y, rot=0, right=True, size=1.0):
    """Mitten hand: palm and thumb, no separate fingers. At rot 0 the hand points down."""
    s = 1 if right else -1
    g = unary_union([blob([(-13, -18), (-17, 2), (-10, 22), (6, 24), (16, 8), (13, -18)]),
                     affinity.rotate(ellipse(-17 * s, -2, 6.5, 13), 28 * s, origin=(-14 * s, -8))])
    g = affinity.scale(g, size, size, origin=(0, 0))
    return affinity.translate(affinity.rotate(g, rot, origin=(0, 0)), x, y)


def arm(side, shoulder, elbow, wrist, fill, rot=0, w=(44, 40, 54), prefix="arm", rig=False, hand_size=1.0):
    """Hand, then sleeve. For a still the sleeve is one silhouette with a fold at the elbow;
    with rig=True upper and forearm stay separate so the elbow can turn."""
    s = "r" if side > 0 else "l"
    ang = math.degrees(math.atan2(wrist[1] - elbow[1], wrist[0] - elbow[0]))
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    h = Part(f"{prefix}_{s}_hand", hand(wrist[0] + 16 * hand_size * ux, wrist[1] + 16 * hand_size * uy, ang - 90 + rot, side > 0, hand_size))
    upper = Part(f"{prefix}_{s}_upper", limb([shoulder, elbow], w[0], w[1]), fill=fill)
    # the forearm flares into a flat, open cuff
    nx, ny = -uy, ux
    a, b = w[1] / 2, w[2] / 2
    cuff = poly([(elbow[0] + nx * a, elbow[1] + ny * a), (wrist[0] + nx * b, wrist[1] + ny * b),
                 (wrist[0] - nx * b, wrist[1] - ny * b), (elbow[0] - nx * a, elbow[1] - ny * a)])
    fore = Part(f"{prefix}_{s}_fore", unary_union([ellipse(*elbow, a, a), cuff]), fill=fill)
    hem = line((wrist[0] + nx * b - 9 * ux, wrist[1] + ny * b - 9 * uy), (wrist[0] - nx * b - 9 * ux, wrist[1] - ny * b - 9 * uy))
    if rig:
        fore.details = [(hem, DETAIL, PAPER)]
        return [h, upper, fore]
    mx, my = (shoulder[0] + wrist[0]) / 2 - elbow[0], (shoulder[1] + wrist[1]) / 2 - elbow[1]
    n = math.hypot(mx, my) or 1
    fold = line((elbow[0] + mx / n * a * 1.1, elbow[1] + my / n * a * 1.1), (elbow[0] - mx / n * 2, elbow[1] - my / n * 2))
    sleeve = fuse([upper, fore], f"{prefix}_{s}_sleeve", [(hem, DETAIL, PAPER), (fold, DETAIL, PAPER)])
    sleeve.shape = sleeve.shape.buffer(9).buffer(-9)  # no pinched sliver inside a tight elbow
    return [h, sleeve]


def shoulder_seam(body, sleeve, at, r=40):
    """Hide the round top of a sleeve so it runs into the robe instead of looking bolted on."""
    joined = unary_union([body.shape, sleeve.shape]).buffer(-3.4)
    return Part(sleeve.id + "_seam", joined.intersection(ellipse(*at, r, r)), fill=sleeve.fill, stroke=0, details=body.details)


def with_seams(body, left, right, at):
    x, y = at
    return left + right + [shoulder_seam(body, left[-1], (-x, y)), shoulder_seam(body, right[-1], (x, y))]


def standing(robe=INDIGO, trousers=SHELL, arms="sides", rig=False):
    """Pose 1: standing, front view, five-panel long robe closed on the wearer's right."""
    leg = lambda x: limb([(x, -110), (x, -20)], 42, 38)
    shoe = lambda x, s: blob([(x - 20, -4), (x - 18, -20), (x + 18, -20), (x + 20 + 4 * s, -4), (x, 0)])
    body = blob([(-30, -302, 1), (-62, -286), (-66, -230), (-74, -150), (-90, -84, 1), (0, -76), (90, -84, 1),
                 (74, -150), (66, -230), (62, -286), (30, -302, 1), (0, -296)])
    flap = [(line((0, -298), (-22, -272), (-58, -248), smooth=True), DETAIL, PAPER),
            (line((-58, -246), (-60, -170), (-72, -84), smooth=True), DETAIL, PAPER),
            (line((60, -190), (74, -84), smooth=True), DETAIL, PAPER)]
    flap += [(ellipse(x, y, 4, 4), 0, OCHRE) for x, y in ((-2, -288), (-26, -266), (-54, -244), (-56, -212))]
    collar = blob([(-20, -314), (20, -314), (26, -298), (0, -288), (-26, -298)])
    ps = [Part("leg_l", leg(-28), fill=trousers), Part("leg_r", leg(28), fill=trousers),
          Part("shoe_l", shoe(-28, -1), fill=INK, stroke=DETAIL), Part("shoe_r", shoe(28, 1), fill=INK, stroke=DETAIL)]
    if arms == "sides":
        ps += arm(-1, (-52, -272), (-84, -212), (-92, -156), robe, rig=rig) + arm(1, (52, -272), (84, -212), (92, -156), robe, rig=rig)
        ps += [Part("body", body, fill=robe, details=flap)]
    else:  # hands joined in front
        ps += [Part("body", body, fill=robe, details=flap)]
        ps += with_seams(ps[-1], arm(-1, (-52, -272), (-82, -208), (-30, -186), robe), arm(1, (52, -272), (82, -208), (30, -186), robe), (40, -274))
    return ps + [Part("collar", collar, fill=SHELL, stroke=DETAIL)]


def walking(step=0, robe=INK_L, trousers=SHELL):
    """Pose 2: walking right, profile. step 0 and 1 are the two beats of the stride."""
    if step == 0:
        back, frontl = [(-4, -120), (-34, -66), (-66, -26)], [(4, -120), (34, -66), (50, -16)]
        sway = 12
    else:
        back, frontl = [(-2, -120), (-4, -62), (-28, -34)], [(2, -120), (6, -62), (4, -16)]
        sway = 2

    def shoe(p, lift):
        g = blob([(-16, 2), (-16, -14), (6, -14), (30, -2), (30, 8), (0, 10)])
        return affinity.translate(affinity.rotate(g, lift, origin=(0, 0)), p[0], p[1] + 6)
    body = blob([(-14, -304, 1), (-46, -282), (-46, -210), (-52 - sway, -130), (-60 - sway, -86, 1),
                 (0, -78), (58 + sway, -90, 1), (44, -150), (40, -220), (36, -284), (14, -304, 1)])
    slit = [(line((-4, -190), (-2, -130), (-6 + sway, -80), smooth=True), DETAIL, PAPER)]
    return [Part("leg_back", limb(back, 42, 34), fill=trousers), Part("shoe_back", shoe(back[-1], 28 if step == 0 else 38), fill=INK, stroke=DETAIL),
            Part("leg_front", limb(frontl, 42, 36), fill=trousers), Part("shoe_front", shoe(frontl[-1], -6 if step == 0 else 0), fill=INK, stroke=DETAIL),
            Part("body", body, fill=robe, details=slit)]


def luggage():
    """What a candidate carried in: rolled tent, bamboo bed, tube for papers, water gourd."""
    bed = poly([(-104, -330), (-58, -338), (-30, -128), (-76, -122)])
    slats = [(line((-104 + 4.7 * k, -331), (-76 + 4.7 * k, -120)), DETAIL, INK) for k in range(2, 10, 2)]
    roll = limb([(-122, -300), (-92, -140)], 46, 46)
    ties = [(line((-150, -262), (-84, -276)), DETAIL, INK), (line((-134, -174), (-66, -188)), DETAIL, INK)]
    back = [Part("bed_carried", bed, fill=OCHRE, details=slats), Part("tent_rolled", roll, fill=OCHRE_L, details=ties)]
    tube = affinity.rotate(rect(20, -274, 26, 92), -10, origin=(33, -274))
    front = [Part("paper_tube", tube, fill=OCHRE, stroke=OUTLINE,
                  details=[(line((10, -254), (70, -262)), DETAIL, INK), (line((20, -198), (90, -208)), DETAIL, INK)])]
    return back, front


def writing(robe=INDIGO):
    """Pose 3: seated cross-legged, writing. Origin is the middle of the seat."""
    lap = blob([(-150, -8), (-158, -40), (-118, -72), (-50, -84), (50, -84), (118, -72), (158, -40), (150, -8), (0, 0)])
    knees = [(line((-120, -10), (-70, -44), (10, -36), smooth=True), DETAIL, PAPER),
             (line((124, -12), (72, -40), (24, -34), smooth=True), DETAIL, PAPER)]
    body = blob([(-30, -262, 1), (-68, -244), (-74, -170), (-84, -50, 1), (84, -50, 1), (74, -170), (68, -244), (30, -262, 1), (0, -256)])
    flap = [(line((0, -258), (-22, -232), (-60, -208), smooth=True), DETAIL, PAPER),
            (line((-60, -206), (-66, -140), (-70, -60), smooth=True), DETAIL, PAPER)]
    flap += [(ellipse(x, y, 4, 4), 0, OCHRE) for x, y in ((-2, -248), (-26, -226), (-56, -204), (-60, -168))]
    collar = blob([(-20, -274), (20, -274), (26, -258), (0, -248), (-26, -258)])
    return ([Part("lap", lap, fill=robe, details=knees), Part("body", body, fill=robe, details=flap),
             Part("collar", collar, fill=SHELL, stroke=DETAIL)])


def writing_arms(robe=INDIGO, rig=False):
    """Arms of the writing pose. The brush is in the writer's right hand, on our left;
    the other hand flattens the page."""
    brush_arm = arm(-1, (-60, -222), (-130, -164), (-74, -122), robe, w=(48, 46, 60), hand_size=1.25, rig=rig)
    flat_arm = arm(1, (60, -222), (118, -148), (94, -104), robe, w=(48, 46, 60), hand_size=1.25, rig=rig)
    brush = [Part("brush", limb([(-80, -200), (-30, -88)], 9), fill=OCHRE, stroke=DETAIL),
             Part("brush_tip", limb([(-31, -90), (-23, -72)], 11, 2), fill=INK, stroke=0)]
    hold = Part("hand_thumb", limb([(-58, -106), (-44, -122)], 13), stroke=DETAIL)
    body = [p for p in writing(robe) if p.id == "body"][0]
    sleeves = brush_arm + flat_arm if rig else with_seams(body, brush_arm, flat_arm, (46, -226))
    if not rig:  # the bent elbow would leave a loop of outline right beside the brush
        closed = unary_union([body.shape, brush_arm[-1].shape]).buffer(24).buffer(-28)
        sleeves.append(Part("arm_l_fold", closed.intersection(ellipse(-76, -170, 36, 44)), fill=robe, stroke=0, details=body.details))
    # the brush passes behind the thumb and in front of the palm
    return sleeves + brush + [hold]
