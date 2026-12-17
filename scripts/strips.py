"""Cut every page of a range into fixed strips, once, so that the agents need not choose crop coordinates.

  py -3.13 -I scripts/strips.py 884 935

Each page is cut at the gutter into its right column (r) and its left column (l), and each column into 8 strips
that overlap by a few lines: data/work/strips/l<leaf>_r1.png … _r8.png, _l1.png … _l8.png, at the scan's own
resolution (about 2,200 x 620 px). Read r1…r8, then l1…l8: that is the reading order of the page. Empty strips
(white margin only) are not written. For a headword's points or a doubtful letter, cut a closer piece with crop.py."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[1]
HB = ROOT.parent / "openseforim-scans" / "scans" / "arukh" / "hb"
OUT = ROOT / "data" / "work" / "strips"
OUT.mkdir(parents=True, exist_ok=True)
N, OVER = 8, 0.022           # strips a column; overlap as a share of the page height
a, b = int(sys.argv[1]), int(sys.argv[2])
made = 0
for leaf in range(a, b + 1):
    src = HB / f"leaf_{leaf}_hb.png"
    if not src.exists():
        print(f"leaf {leaf}: no render (run prep_part.py)", flush=True)
        continue
    im = Image.open(src).convert("L")
    ink = np.asarray(im) < 128
    h, w = ink.shape
    rows = np.where(ink.sum(axis=1) > 3)[0]
    top, bot = int(rows.min()), int(rows.max()) + 1
    cols = ink[int(h * .05):int(h * .95)].sum(axis=0)
    lo, hi = int(w * .38), int(w * .62)
    g = lo + int(np.convolve(cols[lo:hi], np.ones(30), "valid").argmin()) + 15
    for side, (x0, x1) in (("r", (g - 10, w)), ("l", (0, g + 10))):
        step = (bot - top) / N
        for k in range(N):
            y0 = max(0, int(top + k * step - OVER * h))
            y1 = min(h, int(top + (k + 1) * step + OVER * h))
            if ink[y0:y1, x0:x1].sum() < 400:
                continue
            xs = np.where(ink[y0:y1, x0:x1].sum(axis=0) > 0)[0]
            im.crop((max(0, x0 + int(xs.min()) - 20), y0, min(w, x0 + int(xs.max()) + 20), y1)).save(OUT / f"l{leaf}_{side}{k + 1}.png")
            made += 1
    if (leaf - a + 1) % 10 == 0 or leaf == b:
        print(f"{leaf - a + 1}/{b - a + 1} leaves, {made} strips", flush=True)
