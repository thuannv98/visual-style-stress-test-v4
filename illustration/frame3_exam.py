"""Frame 3, scene type C: candidates at a provincial exam (thi Huong), Vietnam, 19th century."""
import math

from shapely import affinity
from shapely.geometry import MultiLineString

import characters as ch
from svgkit import (DETAIL, H, INDIGO, INDIGO_L, INK, INK_L, OCHRE, OCHRE_L, OUTLINE, PAPER, RED, SHELL,
                    TOKENS, W, Part, blob, curve, ellipse, hatch, limb, line, place, poly, rect, write)

GROUND = 850


def arch(cx, half, top, base, squash=1.0):
    pts = [(cx - half, base, 1)]
    for k in range(0, 13):
        a = math.pi * (1 - k / 12)
        pts.append((cx + half * math.cos(a) * squash, top + (base - top) * .62 * (1 - math.sin(a))))
    pts.append((cx + half, base, 1))
    return curve(pts)


def far_layer():
    ps = []
    # watchtower: bamboo legs, thatched roof, an official on the platform
    x = 250
    legs = [(line((x - 62, 540), (x - 96, GROUND)), DETAIL, INK, "free"), (line((x + 62, 540), (x + 96, GROUND)), DETAIL, INK, "free")]
    legs += [(line((x - 72, 630), (x + 84, 740)), DETAIL, INK, "free"), (line((x + 72, 630), (x - 84, 740)), DETAIL, INK, "free"),
             (line((x - 72, 630), (x + 72, 630)), DETAIL, INK, "free"), (line((x - 84, 740), (x + 84, 740)), DETAIL, INK, "free")]
    ps.append(Part("far_tower_legs", rect(x - 1, 700, 2, 2), stroke=0, details=legs))
    ps.append(Part("far_tower_posts", rect(x - 1, 500, 2, 2), stroke=0, details=[
        (line((x - 66, 330), (x - 66, 540)), DETAIL, INK, "free"), (line((x + 66, 330), (x + 66, 540)), DETAIL, INK, "free")]))
    ps += place(ch.standing(robe=INDIGO_L, arms="joined") + ch.head_front(), x, 548, .46, prefix="far_official_", stroke=DETAIL)
    rail = rect(x - 74, 486, 148, 46)
    ps.append(Part("far_tower_rail", rail, fill=OCHRE_L, stroke=DETAIL,
                   details=[(line((x - 74 + k * 21, 486), (x - 74 + k * 21, 532)), DETAIL, INK) for k in range(1, 7)]))
    ps.append(Part("far_tower_floor", rect(x - 84, 532, 168, 14), fill=OCHRE, stroke=DETAIL))
    roof = poly([(x - 112, 344), (x - 40, 262), (x + 40, 262), (x + 112, 344)])
    ps.append(Part("far_tower_roof", roof, fill=OCHRE, stroke=DETAIL,
                   details=[(line((x + k * 14, 262), (x + k * 38, 344)), DETAIL, INK) for k in range(-2, 3)]))
    # a row of tents on the horizon
    for i, cx in enumerate((420, 545, 790)):
        ps.append(Part(f"far_tent_{i}", poly(arch(cx, 58, 768, GROUND)), fill=OCHRE_L, stroke=DETAIL))
        ps.append(Part(f"far_tent_{i}_mouth", poly(arch(cx, 34, 796, GROUND)), fill=INDIGO_L, stroke=DETAIL))
    return ps


def ground():
    g = rect(-20, GROUND, W + 40, H - GROUND + 40)
    tufts = []
    for x, y in ((120, 930), (420, 1000), (760, 940), (860, 1040), (1420, 1010), (1760, 950), (620, 1050), (1640, 1050)):
        tufts += [(line((x + k * 13, y), (x + k * 13 + 16, y - 16)), DETAIL, INK) for k in range(3)]
    return [Part("ground", g, fill=OCHRE_L, details=tufts)]


def tent():
    cx, base = 1310, GROUND + 26
    outer = poly(arch(cx, 420, 226, base))
    inner = poly(arch(cx, 372, 276, base))
    ribs = []
    for k in range(1, 24):
        a = math.pi * k / 24
        c, s = math.cos(a), math.sin(a)
        ribs.append((line((cx + 366 * c, 226 + (base - 226) * .62 * (1 - s) + 56 * s), (cx + 430 * c, 226 + (base - 226) * .62 * (1 - s) - 14 * s)), DETAIL, INK))
    for y in (650, 700, 750, 800, 850):
        ribs += [(line((cx - 440, y), (cx - 360, y)), DETAIL, INK), (line((cx + 360, y), (cx + 440, y)), DETAIL, INK)]
    return [Part("tent_shell", outer, fill=OCHRE, details=ribs),
            Part("tent_inside", inner, fill=INDIGO_L)]


def tent_items():
    # gourd and paper tube hung from a rib, inkstone and brush rest are on the board
    gx, gy = 1560, 430
    gourd = blob([(gx - 10, gy), (gx - 24, gy + 26), (gx - 13, gy + 48), (gx - 40, gy + 84), (gx, gy + 122),
                  (gx + 40, gy + 84), (gx + 13, gy + 48), (gx + 24, gy + 26), (gx + 10, gy)])
    cord = [(line((gx, 352), (gx, gy)), DETAIL, INK, "free"), (line((gx - 14, gy + 48), (gx + 14, gy + 48)), DETAIL, INK)]
    return [Part("gourd", gourd, fill=OCHRE, details=cord)]


def bed():
    x0, x1, top = 1010, 1610, 748
    legs = [Part(f"bed_leg_{i}", rect(x, top + 24, 24, GROUND + 26 - top - 24), fill=OCHRE) for i, x in enumerate((x0 + 30, x1 - 54))]
    slats = [(line((x, top), (x, top + 34)), DETAIL, INK) for x in range(x0 + 24, x1, 24)]
    return legs + [Part("bed_top", rect(x0, top, x1 - x0, 34), fill=OCHRE, details=slats)]


def writer():
    s, ox, oy = 1.24, 1310, 752
    ps = place(ch.writing(robe=INDIGO), ox, oy, s, prefix="writer_")
    head = ch.head_front(look=7, tilt=-5, at=(0, 40))
    ps += place(head, ox, oy, s, prefix="writer_")
    return ps


def board_and_paper():
    ps = []
    # writing board, tipped towards us the way folk prints show a table
    top = poly([(1130, 636), (1490, 636), (1520, 690), (1100, 690)])
    ps.append(Part("board_top", top, fill=OCHRE))
    ps.append(Part("board_leg_l", rect(1116, 694, 22, 54), fill=OCHRE, stroke=DETAIL))
    ps.append(Part("board_leg_r", rect(1482, 694, 22, 54), fill=OCHRE, stroke=DETAIL))
    ps.append(Part("inkstone", poly([(1128, 650), (1160, 650), (1158, 676), (1114, 676)]), fill=INK, stroke=DETAIL))
    # the exam paper: hangs over the edge of the board so the page and its seal face us
    page = poly([(1176, 646), (1392, 646), (1400, 690), (1400, 836), (1168, 836), (1168, 690)])
    rows = [(line((1168, 690), (1400, 690)), DETAIL, INK), (line((1284, 646), (1284, 836)), DETAIL, INK)]
    # writing is suggested by broken strokes, never by readable characters
    for i, x in enumerate((1380, 1358, 1336, 1314)):
        y = 704
        for ln in ((22, 12, 26, 16, 20), (14, 26, 12, 24, 14), (26, 14, 20, 12, 22), (12, 22, 0, 0, 0))[i]:
            if ln:
                rows.append((line((x, y), (x, y + ln)), DETAIL, INK))
            y += ln + 10
    ps.append(Part("exam_paper", page, fill=SHELL, details=rows))
    # focal point: the red seal
    seal = rect(1188, 718, 78, 78)
    # an abstract seal pattern, deliberately not an imitation of real characters
    cut = [(line((1198, 728), (1256, 728), (1256, 786), (1198, 786), (1198, 728)), DETAIL, SHELL),
           (line((1212, 776), (1212, 740), (1227, 740), (1227, 774), (1242, 774), (1242, 738)), DETAIL, SHELL)]
    ps.append(Part("seal", seal, fill=RED, stroke=0, details=cut))
    return ps


def writer_arms():
    return place(ch.writing_arms(INDIGO), 1310, 752, 1.24, prefix="writer_")


def walker(step=0, rig=False):
    back, front = ch.luggage()
    arm_far = ch.arm(1, (6, -268), (44, -222), (84, -178), INK_L, w=(40, 36, 44), rig=rig)
    arm_near = ch.arm(1, (-10, -266), (-34, -192), (16, -164), INK_L, w=(44, 40, 46), rig=rig)
    body = [p for p in ch.walking(step) if p.id == "body"][0]
    seam = ch.shoulder_seam(body, arm_near[-1], (-8, -278), 30)
    for p in arm_far:
        p.id = p.id.replace("arm_r", "arm_far")
    for p in arm_near:
        p.id = p.id.replace("arm_r", "arm_near")
    return arm_far + back + ch.walking(step) + front + ch.head_side(hat=True) + arm_near + ([] if rig else [seam])


def scene():
    ps = far_layer() + ground() + tent() + tent_items() + bed() + writer() + board_and_paper() + writer_arms()
    ps += place(walker(0), 668, 968, 1.02, prefix="walker_")
    return ps


if __name__ == "__main__":
    write("frame3_exam", scene())
