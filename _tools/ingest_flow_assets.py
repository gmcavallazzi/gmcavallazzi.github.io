"""Copy a visualisation package into assets/<name>/.

    python3 _tools/ingest_flow_assets.py /path/to/website_assets                         # -> assets/flow/
    python3 _tools/ingest_flow_assets.py /path/to/website_assets_convection convection 6 # -> assets/convection/, posters at 6 s

MP4s are remuxed with +faststart so they start playing before they finish downloading.
Each video gets a poster (its frame at 1 s, or at the time given) as WebP. Stills become 1800 px WebP.
Only the dark axes and colour bars are used: the flow page has the renders' dark background.
"""
import glob
import os
import shutil
import subprocess
import sys

from PIL import Image

src = sys.argv[1]
name_ = sys.argv[2] if len(sys.argv) > 2 else "flow"
poster_t = sys.argv[3] if len(sys.argv) > 3 else "1"
dst = os.path.join(os.path.dirname(__file__), "..", "assets", name_)
for d in ("video", "poster", "axes", "colorbars", "stills"):
    os.makedirs(os.path.join(dst, d), exist_ok=True)

for mp4 in sorted(glob.glob(os.path.join(src, "*", "mp4", "*.mp4"))):
    name = os.path.splitext(os.path.basename(mp4))[0]
    out = os.path.join(dst, "video", f"{name}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-c", "copy", "-an", "-movflags", "+faststart", out], check=True)
    png = os.path.join(dst, "poster", f"{name}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", poster_t, "-i", mp4, "-frames:v", "1", png], check=True)
    Image.open(png).convert("RGB").save(png[:-4] + ".webp", quality=80)
    os.remove(png)
    print("video", name)

for svg in sorted(glob.glob(os.path.join(src, "*", "axes", "*_dark.svg"))):
    shutil.copy(svg, os.path.join(dst, "axes", os.path.basename(svg)))
    print("axes", os.path.basename(svg))

for svg in sorted(glob.glob(os.path.join(src, "colorbars", "svg", "*_dark.svg"))):
    shutil.copy(svg, os.path.join(dst, "colorbars", os.path.basename(svg)))
    print("bar", os.path.basename(svg))

for png in sorted(glob.glob(os.path.join(src, "stills", "*.png"))):
    im = Image.open(png).convert("RGB")
    if im.width > 1800:
        im = im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS)
    im.save(os.path.join(dst, "stills", os.path.basename(png)[:-4] + ".webp"), quality=86)
    print("still", os.path.basename(png))
