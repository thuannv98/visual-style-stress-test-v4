"""Joins the clips in order, lays the recorded narration under them, and writes two review copies.

    python3 scripts/build_draft.py <recording folder> <output folder> <draft number> [frames file] [clip name stem]

The recording folder holds timing.json, voice-track.wav and voice-track.srt. A clip whose length
differs from data/timed/frames.json (written by scripts/retime.py) stops the build.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

VERSION = {16: "16b", 17: "17b"}                   # which drawing of a beat is in use
STRIP = 200                                        # review copy: height of the band under the picture


def subtitles(path):
    sec = lambda x: sum(float(v) * k for v, k in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
    for block in re.split(r"\n\s*\n", Path(path).read_text(encoding="utf-8").strip()):
        rows = block.splitlines()
        a, b = rows[1].split(" --> ")
        yield sec(a), sec(b.split()[0]), " ".join(rows[2:])


stamp = lambda t: f"{int(t // 3600)}:{int(t // 60 % 60):02d}:{t % 60:05.2f}"


def ass(events, height):
    style = "Style: {},Liberation Serif,{},&H00201E22,&H0,&H0,&H0,1,0,0,0,100,100,0,0,1,0,0,{},60,60,{},1"
    return "\n".join(["[Script Info]", "PlayResX: 1920", f"PlayResY: {height}", "WrapStyle: 0", "[V4+ Styles]",
                      "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
                      style.format("Draft", 34, 9, 12), style.format("Words", 50, 8, 1096), style.format("Beat", 32, 1, 14),
                      "[Events]", "Format: Layer,Start,End,Style,Text"] + [f"Dialogue: 0,{stamp(a)},{stamp(b)},{s},{t}" for a, b, s, t in events])


def main(rec, out, number, plan_file="data/timed/frames.json", stem="beat"):
    rec, out = Path(rec), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    plan = json.loads(Path(plan_file).read_text())
    at, clips, tags = 0, [], []
    for n, want in ((int(k), v) for k, v in plan["frames"].items()):
        f = Path(f"out/{stem}{VERSION.get(n, f'{n:02d}') if stem == 'beat' else f'{n:02d}'}.mp4").resolve()
        frames = int(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", f]).decode().strip(",\n "))
        assert frames == want, f"beat {n}: {frames} frames, the narration needs {want}"
        clips.append(f)
        a, b = at / plan["fps"], (at + want) / plan["fps"]
        tags.append((a, b, "Beat", f"Beat {n}   from {int(a // 60)}:{int(a % 60):02d}"))
        at += want
    t = at / plan["fps"]
    words = [(a, b, "Words", x) for a, b, x in subtitles(rec / "voice-track.srt")]
    print(len(clips), "clips", at, "frames", f"{t:.2f} s")
    work = Path("/tmp/draft")
    work.mkdir(exist_ok=True)
    (work / "list.txt").write_text("".join(f"file '{f}'\n" for f in clips))
    mark = lambda s: [(0, t, "Draft", s)]
    (work / "plain.ass").write_text(ass(mark(f"DRAFT {number}"), 1080), encoding="utf-8")
    (work / "review.ass").write_text(ass(mark(f"DRAFT {number} for review") + tags + words, 1080 + STRIP), encoding="utf-8")
    src = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"), "-i", str(rec / "voice-track.wav"), "-map", "0:v", "-map", "1:a"]
    enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{t:.3f}", "-movflags", "+faststart"]
    rng = "scale=in_range=full:out_range=tv"
    jobs = [subprocess.Popen(src + ["-vf", f"{rng},ass={work}/plain.ass", *enc, str(out / f"DRAFT{number}-video-voice.mp4")]),
            subprocess.Popen(src + ["-vf", f"{rng},pad=1920:{1080 + STRIP}:0:0:color=0xEFE6D2,ass={work}/review.ass", *enc, str(out / f"DRAFT{number}-video-voice-subtitles.mp4")])]
    sys.exit(max(j.wait() for j in jobs))


if __name__ == "__main__":
    main(*sys.argv[1:6])
