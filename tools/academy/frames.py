"""Scene-change frames -> timestamped contact sheets.

Usage: uv run --with pillow python -I frames.py <video.mp4> <outdir>
Picks frames at scene changes (ffmpeg scene score > 0.22) plus at least one every 15 s, saves them as
<outdir>/f_<seconds>.jpg and builds <outdir>/sheet_NN.jpg grids (4x3) labelled with mm:ss.
"""
import re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

video, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

# 1) scene-change timestamps via showinfo
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", "select='gt(scene,0.22)',showinfo",
                    "-f", "null", "-"], capture_output=True, text=True)
times = sorted({round(float(t), 1) for t in re.findall(r"pts_time:([0-9.]+)", r.stderr)})
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                           capture_output=True, text=True).stdout.strip())
# fill gaps so there's a frame at least every 15 s
pts, last = [0.5], 0.5
for t in times + [dur - 0.5]:
    while t - last > 15:
        last += 15; pts.append(round(last, 1))
    if t - last >= 1.0:
        pts.append(t); last = t

# 2) grab each frame
frames = []
for t in pts:
    f = out / f"f_{t:07.1f}.jpg"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(video),
                    "-frames:v", "1", "-vf", "scale=480:-2", "-q:v", "4", str(f)], check=True)
    if f.exists():
        frames.append((t, f))

# 3) contact sheets
try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 22)
except OSError:
    font = ImageFont.load_default()
cols, rows = 4, 3
for s in range(0, len(frames), cols * rows):
    chunk = frames[s:s + cols * rows]
    w, h = Image.open(chunk[0][1]).size
    sheet = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), "white")
    for i, (t, f) in enumerate(chunk):
        im = Image.open(f)
        d = ImageDraw.Draw(im)
        label = f"{int(t // 60):02d}:{int(t % 60):02d}"
        d.rectangle([4, 4, 80, 32], fill="black")
        d.text((8, 6), label, fill="yellow", font=font)
        sheet.paste(im, ((i % cols) * (w + 4), (i // cols) * (h + 4)))
    sheet.save(out / f"sheet_{s // (cols * rows) + 1:02d}.jpg", quality=80)
print(f"{video.stem}: {len(frames)} frames, {(len(frames) + 11) // 12} sheets, {dur:.0f}s")
