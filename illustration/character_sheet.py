"""The candidate: 2 head angles, 3 poses (walking has 2 beats).

Writes a flat sheet to look at, and one rig file per pose in frames/rig/. In a rig file every
part is complete, nothing is cut away behind another part, and each group carries its pivot.
"""
import os

import characters as ch
from frame3_exam import walker
from svgkit import HEAD, INDIGO, PAPER, ROOT, compile_scene, place, write


def poses(rig=False):
    stand = ch.standing(rig=rig) + ch.head_front()
    write_ = ch.writing() + ch.head_front(look=7, tilt=-5, at=(0, 40)) + ch.writing_arms(INDIGO, rig=rig)
    return {"standing": stand, "walking_1": walker(0, rig), "walking_2": walker(1, rig), "writing": write_}


def rigs():
    os.makedirs(os.path.join(ROOT, "frames", "rig"), exist_ok=True)
    for name, parts in poses(rig=True).items():
        for part in parts:
            part.fill = part.fill or PAPER  # skin is bare paper, so it has to cover what is behind it
        layers, _ = compile_scene(parts, amp=.8, occlude=False)
        piv = ch.PIVOTS[name.split("_")[0]]
        body = ""
        for pid, fill, lines in layers:
            key = next((k for k in piv if pid.startswith(k)), None)
            at = f' data-pivot="{piv[key][0]} {piv[key][1]}"' if key else ""
            body += (f'<g id="{pid}"{at}><g class="fill">{fill}</g>'
                     f'<g class="line" fill="none" stroke-linecap="round" stroke-linejoin="round">{lines}</g></g>\n')
        head = HEAD.replace('viewBox="0 0 1920 1080" width="1920" height="1080"', 'viewBox="-260 -460 520 520" width="520" height="520"')
        with open(os.path.join(ROOT, "frames", "rig", f"candidate_{name}.svg"), "w", encoding="utf-8") as f:
            f.write(head + "\n" + body + "</svg>\n")


if __name__ == "__main__":
    p = poses()
    parts = place(p["standing"], 270, 860, prefix="s_") + place(p["walking_1"], 660, 860, prefix="w1_") + place(p["walking_2"], 1050, 860, prefix="w2_")
    parts += place(p["writing"], 1535, 860, 1.2, prefix="t_")
    parts += place(ch.head_front(), 660, 610, prefix="h1_") + place(ch.head_side(), 1045, 610, prefix="h2_")
    write("character_sheet", parts, amp=.8)
    rigs()
