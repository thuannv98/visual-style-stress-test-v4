"""Joins the clips in order into one silent draft, and a review copy with the narration underneath.

    python3 scripts/build_draft.py <script.md> <output folder>

The script's beat table gives the order, the seconds and the words. A clip whose length differs
from the table stops the build. Subtitle timing is shared out by word count: it is not a voice recording.
"""
import re
import subprocess
import sys
from pathlib import Path

VERSION = {16: "16b", 17: "17b"}                   # which drawing of a beat is in use
STRIP = 200                                        # review copy: height of the band under the picture


def beats(path):
    for row in Path(path).read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in row.split("|")]
        if len(c) > 6 and c[1].isdigit() and c[2].isdigit():
            yield int(c[1]), int(c[2]), c[4]


def chunks(text, most=14):
    """Short pieces that break at sentences, then at commas, then between words."""
    for s in re.findall(r"[^.?!]+[.?!]+", text):
        words = s.split()
        while len(words) > most:
            half = range(4, min(most, len(words) - 3) + 1)
            cut = min(half, key=lambda k: (not words[k - 1].endswith(","), abs(k - len(words) / 2)))
            yield " ".join(words[:cut])
            words = words[cut:]
        yield " ".join(words)


stamp = lambda t: f"{int(t // 3600)}:{int(t // 60 % 60):02d}:{t % 60:05.2f}"
srt = lambda t: f"{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d},{round(t % 1 * 1000) % 1000:03d}"


def ass(events, height):
    style = "Style: {},Liberation Serif,{},&H00201E22,&H0,&H0,&H0,1,0,0,0,100,100,0,0,1,0,0,{},60,60,{},1"
    return "\n".join(["[Script Info]", "PlayResX: 1920", f"PlayResY: {height}", "WrapStyle: 0", "[V4+ Styles]",
                      "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
                      style.format("Draft", 34, 9, 12), style.format("Words", 50, 8, 1096), style.format("Beat", 32, 1, 14),
                      "[Events]", "Format: Layer,Start,End,Style,Text"] + [f"Dialogue: 0,{stamp(a)},{stamp(b)},{s},{t}" for a, b, s, t in events])


def main(script, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    t, clips, words, tags = 0, [], [], []
    for n, sec, text in beats(script):
        f = Path(f"out/beat{VERSION.get(n, f'{n:02d}')}.mp4").resolve()
        frames = int(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", f]).decode().strip(",\n "))
        assert frames == sec * 30, f"beat {n}: {frames} frames, the script says {sec} s"
        clips.append(f)
        tags.append((t, t + sec, "Beat", f"Beat {n}   from {t // 60}:{t % 60:02d}"))
        parts = list(chunks(text))
        total, at = sum(len(p.split()) for p in parts), t + .3
        for p in parts:
            d = (sec - .6) * len(p.split()) / total
            words.append((at, at + d, "Words", p))
            at += d
        t += sec
    print(len(clips), "clips", f"{t // 60}:{t % 60:02d}")
    work = Path("/tmp/draft")
    work.mkdir(exist_ok=True)
    (work / "list.txt").write_text("".join(f"file '{f}'\n" for f in clips))
    mark = lambda s: [(0, t, "Draft", s)]
    (work / "silent.ass").write_text(ass(mark("DRAFT 4"), 1080), encoding="utf-8")
    (work / "review.ass").write_text(ass(mark("DRAFT 4 for review. Subtitle timing is estimated.") + tags + words, 1080 + STRIP), encoding="utf-8")
    (out / "narration-estimated.srt").write_text("\n".join(f"{i}\n{srt(a)} --> {srt(b)}\n{x}\n" for i, (a, b, _, x) in enumerate(words, 1)), encoding="utf-8")
    src = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt")]
    enc = ["-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    rng = "scale=in_range=full:out_range=tv"
    jobs = [subprocess.Popen(src + ["-vf", f"{rng},ass={work}/silent.ass", *enc, str(out / "DRAFT4-video-silent.mp4")]),
            subprocess.Popen(src + ["-vf", f"{rng},pad=1920:{1080 + STRIP}:0:0:color=0xEFE6D2,ass={work}/review.ass", *enc, str(out / "DRAFT4-video-review-subtitles.mp4")])]
    sys.exit(max(j.wait() for j in jobs))


if __name__ == "__main__":
    main(*sys.argv[1:3])
