"""The page images of the Scan panel: docs/scans/l<leaf>.png, from the 600-dpi pages (scripts/prep_part.py).

  py -3.13 -I scripts/make_scans.py               every leaf that has a page mark in data/he and no image yet
  py -3.13 -I scripts/make_scans.py 934 1003      the leaves from 934 to 1003 (made again)

The scans of HebrewBooks are pure black and white. Each page is cut to its text and saved as a 1-bit PNG, 1,800 px wide: about
115 KB, sharper than the 900 px image of archive.org (320 KB) that the panel used before, with no yellow ground and no
margins. The whole of Kohut would need about 460 MB (GitHub Pages: 1 GB for a site). A page that the PDF lacks (leaves 1146-1153) is
made from the archive.org photograph, as a grey WebP. The link of the page box still goes to the archive.org viewer."""
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import strips as S  # noqa: E402

OUT = ROOT / "docs" / "scans"
PHOTO = S.HB.parent / "img"
WIDTH, MARGIN = 1800, 70


def one(leaf):
    src = S.HB / f"leaf_{leaf}_hb.png"
    if not src.exists():
        photo = PHOTO / f"leaf_{leaf}.jpg"
        if not photo.exists():
            return leaf, None, "NO IMAGE"
        im = Image.open(photo).convert("L")
        im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        im.save(OUT / f"l{leaf}.webp", quality=60, method=4)
        return leaf, (OUT / f"l{leaf}.webp").stat().st_size, "photo"
    im = Image.open(src).convert("L")
    ink = np.asarray(im) < 128
    h, w = ink.shape
    geo = S.geometry(leaf, ink)
    x0, x1 = S.text_width(ink[geo["top"]:geo["bottom"]], geo["gutter"])
    note = ""
    if not .52 * w < x1 - x0 < .82 * w:          # the text is about two thirds of the page; else keep the page
        x0, x1, note = int(w * .06), int(w * .94), f"width {100 * (x1 - x0) / w:.0f}%: page kept"
    rows = np.where(np.convolve(ink[:, x0:x1].mean(axis=1), np.ones(9) / 9, "same") > .012)[0]
    y0, y1 = max(0, int(rows.min()) - MARGIN), min(h, int(rows.max()) + MARGIN)
    x0, x1 = max(0, x0 - MARGIN), min(w, x1 + MARGIN)
    # ink left outside at the sides, over the height of the text, without the black bars of the scan's edge
    side = np.concatenate([ink[geo["top"]:geo["bottom"], int(w * .05):x0], ink[geo["top"]:geo["bottom"], x1:int(w * .95)]], axis=1)
    if side.size:
        cols = side.mean(axis=0)
        lost = ((cols > .03) & (cols < .6)).sum()
        if lost > 60:
            note += f" {lost} columns with ink outside: page kept"
            x0, x1 = int(w * .05), int(w * .95)
    c = im.crop((x0, y0, x1, y1))
    c = c.resize((WIDTH, round(c.height * WIDTH / c.width)), Image.LANCZOS).point(lambda v: 255 if v > 140 else 0).convert("1")
    f = OUT / f"l{leaf}.png"
    c.save(f, optimize=True)
    return leaf, f.stat().st_size, note


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    if len(sys.argv) > 2:
        leaves = list(range(int(sys.argv[1]), int(sys.argv[2]) + 1))
    else:
        marks = set()
        for f in (ROOT / "data" / "he").glob("part-*.he.txt"):
            marks |= {int(m) for m in re.findall(r"\{page:l(\d+)\}", f.read_text(encoding="utf-8"))}
        leaves = [n for n in sorted(marks) if not any((OUT / f"l{n}.{e}").exists() for e in ("png", "webp"))]
    total = 0
    with ProcessPoolExecutor(4) as ex:
        for i, (leaf, size, note) in enumerate(ex.map(one, leaves, chunksize=4), 1):
            total += size or 0
            if note and note != "photo":
                print(f"leaf {leaf}: {note}", flush=True)
            if i % 50 == 0 or i == len(leaves):
                print(f"{i}/{len(leaves)} pages, {total / 1e6:.0f} MB", flush=True)


if __name__ == "__main__":
    main()
