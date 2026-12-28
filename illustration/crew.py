"""People at sea on Hokule'a in 1976: no likeness of any real person.

Everyone is a silhouette. The two who swap places in beat 17 wear one plain coloured top each,
which marks who is who and is not a record of what the crew wore.
Units as in characters.py: a standing figure is 400 high, origin at the feet, facing right.
"""
from shapely import affinity
from shapely.ops import unary_union

from characters import hand
from svgkit import DETAIL, INK, OUTLINE, SHELL, Part, blob, ellipse, limb, line, rect


def head(look_down=False, asleep=False):
    face = blob([(-36, -372), (-38, -340), (-24, -312), (6, -302), (28, -310), (33, -328), (44, -337), (35, -350), (34, -374), (0, -396)])
    hair = blob([(-20, -322), (-44, -334), (-50, -372), (-30, -404), (8, -410), (40, -392), (40, -372), (10, -378), (-8, -362), (-12, -336)])
    eye = line((14, -345), (21, -341), (28, -345), smooth=True) if asleep else line((21, -352), (21, -341))
    return [Part("head_face", face, details=[(eye, DETAIL, INK)]), Part("head_hair", hair, fill=INK, stroke=DETAIL),
            Part("head_ear", ellipse(-8, -340, 8, 12), stroke=DETAIL)]


def steering(shirt, shorts=SHELL):
    """Standing, both hands on the sweep handle in front of the chest."""
    far = limb([(4, -262), (44, -226), (92, -232)], 26, 22)
    near_sleeve = limb([(-8, -262), (22, -222)], 40, 40)
    near = limb([(10, -238), (36, -206), (84, -214)], 26, 22)
    legs = [Part("leg_back", limb([(-14, -130), (-24, -70), (-34, -12)], 34, 26)), Part("leg_front", limb([(12, -130), (22, -70), (20, -12)], 34, 26))]
    feet = [Part(f"foot_{i}", blob([(x - 14, 0), (x - 12, -16), (x + 10, -16), (x + 32, -4), (x + 32, 0)]), stroke=OUTLINE) for i, x in enumerate((-36, 18))]
    body = blob([(-14, -304, 1), (-42, -284), (-42, -200), (-40, -140, 1), (36, -140, 1), (36, -210), (32, -284), (14, -304, 1)])
    pants = blob([(-42, -160, 1), (38, -160, 1), (46, -84, 1), (0, -88), (-4, -96), (-10, -88), (-50, -84, 1)])
    return ([Part("arm_far", far), Part("arm_far_hand", hand(98, -232, -90, True, .9))] + legs[:1] + feet[:1] + legs[1:] + feet[1:]
            + [Part("shorts", pants, fill=shorts), Part("shirt", body, fill=shirt)] + head()
            + [Part("arm_near", near), Part("arm_near_sleeve", near_sleeve, fill=shirt), Part("arm_near_hand", hand(92, -212, -90, True, .95))])


def sleeping(shirt):
    """On the back under a cover, head to the left. Origin: middle of the bunk, at the pad."""
    h = [p.moved(lambda g: affinity.translate(affinity.rotate(affinity.translate(g, 0, 345), -90, origin=(0, 0)), -150, -48)) for p in head(asleep=True)]
    body = blob([(-112, -4, 1), (-112, -56), (-70, -74), (0, -66), (80, -58), (168, -66), (186, -40), (188, -4, 1)])
    arm = limb([(-84, -56), (-40, -34), (4, -50)], 28, 22)
    cover = blob([(-24, -2, 1), (-28, -40), (-16, -74), (60, -64), (150, -62), (184, -76), (200, -44), (200, -2, 1)])
    folds = [(line((20, -62), (36, -6)), DETAIL, INK), (line((96, -58), (110, -6)), DETAIL, INK)]
    return h + [Part("shirt", body, fill=shirt), Part("arm", arm), Part("cover", cover, fill=SHELL, details=folds)]


def navigator_drawn(shirt, shorts=SHELL):
    """The seated navigator in the drawn style, head turned away so there is no face. Origin: the seat."""
    hair = blob([(-30, -178), (-40, -212), (-34, -246), (0, -262), (36, -248), (44, -214), (34, -180), (4, -168)])
    neck = rect(-12, -178, 28, 26)
    body = blob([(-14, -164, 1), (-42, -146), (-46, -70), (-36, 0, 1), (32, 0, 1), (38, -70), (36, -146), (16, -164, 1)])
    thigh = blob([(-34, -46, 1), (30, -48), (92, -42), (96, 2, 1), (-34, 2, 1)])
    shin = limb([(76, -8), (80, 74)], 32, 26)
    foot = blob([(62, 92, 1), (66, 70), (90, 70), (116, 86), (116, 92, 1)])
    back_arm = limb([(-30, -132), (-52, -96), (-80, -74)], 28, 22)
    arm = limb([(20, -128), (44, -88), (72, -54)], 28, 22)
    sleeve = lambda a, b: limb([a, b], 42, 40)
    return [Part("arm_back", back_arm), Part("arm_back_sleeve", sleeve((-28, -138), (-46, -108)), fill=shirt), Part("shin", shin), Part("foot", foot),
            Part("neck", neck), Part("shirt", body, fill=shirt), Part("shorts", thigh, fill=shorts),
            Part("arm", arm), Part("arm_sleeve", sleeve((18, -134), (36, -104)), fill=shirt), Part("hair", hair, fill=INK, stroke=DETAIL)]


def silhouette(parts, pid):
    """One solid shape from a drawn figure. Everyone on a boat gets the same treatment."""
    return Part(pid, unary_union([p.shape.buffer(0) for p in parts]).buffer(5).buffer(-3), fill=INK, stroke=0)


def navigator(pid="navigator"):
    """Seated silhouette, facing forward, one hand resting on the rail. Origin: the seat."""
    return silhouette(navigator_drawn(SHELL), pid)


def steering_top(shirt):
    """At the sweep: a silhouette with one coloured top, so two people who swap can be told apart."""
    parts = steering(shirt)
    flat = lambda p, fill: Part(p.id, p.shape.buffer(0), fill=fill, stroke=0)
    pick = {p.id: p for p in parts}
    return [silhouette(parts, "figure"), flat(pick["shirt"], shirt), silhouette([pick["arm_near"], pick["arm_near_hand"]], "arm_near"), flat(pick["arm_near_sleeve"], shirt)]


def sleeping_top(shirt):
    """Asleep: the same treatment, under a cover."""
    pick = {p.id: p for p in sleeping(shirt)}
    return [silhouette([p for k, p in pick.items() if k.startswith("head")] + [pick["shirt"]], "figure"), Part("shirt", pick["shirt"].shape, fill=shirt, stroke=0),
            Part("arm", pick["arm"].shape, fill=INK, stroke=0), pick["cover"]]


def standing_silhouette(pid="person"):
    """Standing at rest, side view. Origin at the feet, 400 high."""
    keep = [p for p in steering(SHELL) if not p.id.startswith("arm")]
    arm = limb([(-6, -262), (-14, -206), (6, -156)], 34, 24)
    return silhouette(keep + [Part("arm", arm)], pid)


def plain_silhouette(pid="person"):
    """Standing, side view, arms and legs clear of the body, with no clothing to read."""
    top = [p.shape for p in steering(SHELL) if p.id.startswith("head") or p.id.startswith("hair") or p.id.startswith("face")]
    neck = rect(-12, -318, 26, 30)
    body = blob([(-14, -304, 1), (-38, -286), (-36, -220), (-32, -140, 1), (32, -140, 1), (34, -220), (32, -286), (14, -304, 1)])
    legs = [limb([(-14, -150), (-20, -78), (-24, -12)], 36, 26), limb([(14, -150), (22, -78), (24, -12)], 36, 26)]
    feet = [ellipse(-15, -7, 23, 8), ellipse(34, -7, 23, 8)]
    arms = [limb([(-22, -276), (-58, -216), (-60, -152)], 28, 20), limb([(18, -276), (54, -220), (70, -162)], 28, 20)]
    return Part(pid, unary_union([g.buffer(0) for g in top] + [neck, body] + legs + feet + arms), fill=INK, stroke=0)


def back_silhouette(pid="person"):
    """Standing, seen from behind: nothing to tell one person from another."""
    legs = [limb([(s * 20, -140), (s * 24, -70), (s * 24, -8)], 36, 28) for s in (-1, 1)]
    feet = [ellipse(s * 27, -6, 20, 8) for s in (-1, 1)]
    body = blob([(-22, -306, 1), (-60, -286), (-52, -200), (-48, -84, 1), (48, -84, 1), (52, -200), (60, -286), (22, -306, 1)])
    arms = [limb([(s * 54, -272), (s * 70, -206), (s * 64, -146)], 32, 24) for s in (-1, 1)]
    return Part(pid, unary_union(legs + feet + arms + [body, rect(-14, -330, 28, 34), ellipse(0, -358, 40, 46)]), fill=INK, stroke=0)


def steering_silhouette(pid="helm"):
    return silhouette(steering(SHELL), pid)
