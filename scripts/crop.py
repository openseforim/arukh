"""Cut a piece of a page (the HebrewBooks render; for a page that PDF lacks, the archive.org image) to read small type.

  py -3.13 -I scripts/crop.py 1095 0 0 100 25 [name]

The four numbers are left, top, right, bottom in percent of the page. The piece is saved at the scan's own
resolution, or reduced so that it is at most 2400 px wide, as data/work/crops/<name>.png (default name
l<leaf>_<left>_<top>_<right>_<bottom>). The whole page reduced: 0 0 100 100.

Several pieces in ONE call, with a + between them (much lighter: one program start, and each page is read once):

  py -3.13 -I scripts/crop.py 1095 0 0 50 25 p62_a + 1095 50 0 100 25 p62_b + 1096 0 10 50 20 p62_c"""
import sys
from pathlib import Path

from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[1]
scans = ROOT.parent / "openseforim-scans" / "scans" / "arukh"
jobs = [[]]
for a in sys.argv[1:]:
    if a == "+":
        jobs.append([])
    else:
        jobs[-1].append(a)
last, im = None, None
for job in jobs:
    leaf = job[0]
    x0, y0, x1, y1 = map(float, job[1:5])
    name = job[5] if len(job) > 5 else f"l{leaf}_{x0:g}_{y0:g}_{x1:g}_{y1:g}"
    if leaf != last:
        src = scans / "hb" / f"leaf_{leaf}_hb.png"
        if not src.exists():      # a page that the HebrewBooks PDF lacks: the archive.org image (2342 px wide, colour)
            src = scans / "img" / f"leaf_{leaf}.jpg"
        im, last = Image.open(src).convert("L"), leaf
    c = im.crop((int(im.width * x0 / 100), int(im.height * y0 / 100), int(im.width * x1 / 100), int(im.height * y1 / 100)))
    if c.width > 2400:
        c = c.resize((2400, round(c.height * 2400 / c.width)), Image.LANCZOS)
    elif im.width < 3000:     # the archive.org image is half the resolution: enlarge the piece twice
        c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS)
    out = ROOT / "data" / "work" / "crops" / f"{name}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    c.save(out)
    print(out, c.size)
