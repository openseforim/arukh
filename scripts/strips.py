"""Cut every page of a range into fixed strips, once, so that the agents need not choose crop coordinates.

  py -3.13 -I scripts/strips.py 1362 1463

Each page is cut at the gutter into its right column (r) and its left column (l), and each column into strips that overlap by a
few lines: data/work/strips/l<leaf>_r1.png …, _l1.png …, at the scan's own resolution (about 2,200 x 620 px). Read r1…, then
l1…: that is the reading order of the page. Empty strips (white margin only) are not written. For a headword's points or a
doubtful letter, cut a closer piece with crop.py.

Since 22-Dec-2026 only the text ABOVE the rule of Kohut's footnotes is cut (the footnotes are his, and Nathan's text is
never there), and a small view of the whole page is written beside the strips: l<leaf>_page.png (1,000 px wide), to see the
plan of the page and Kohut's stars. `geometry()` gives the same places to scripts/where.py."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[1]
HB = ROOT.parent / "openseforim-scans" / "scans" / "arukh" / "hb"
OUT = ROOT / "data" / "work" / "strips"
STRIP, OVER = 0.093, 0.022      # height of a strip without its overlap, and the overlap, as shares of the page height


def text_width(body, g):
    """Left and right edge of the text: outward from the gutter to the first wide white margin. So a black bar at the
    edge of a scan (volume 4) does not count."""
    on = np.convolve(body.mean(axis=0), np.ones(15) / 15, "same") > .02
    gap = body.shape[1] // 45
    edges = []
    for step in (-1, 1):
        x = last = g + step * 60
        while 0 <= x < len(on) and abs(x - last) < gap:
            if on[x]:
                last = x
            x += step
        edges.append(last)
    return max(0, edges[0]), min(len(on), edges[1])


def rule_of(ink, top, bot, x0, x1):
    """The y of the rule above the footnotes, or None: a thin line of ink over most of the text's width."""
    h = ink.shape[0]
    a = top + int((bot - top) * .12)
    body = ink[a:bot, x0:x1]
    n = 26                                   # the rule can be a little askew: look at bands of 26 rows
    best = None
    for y in range(0, body.shape[0] - n, 7):
        cover = body[y:y + n].any(axis=0).mean()
        if cover > .80:
            # a line of text also covers much of a band; a rule has white above and below it
            up = body[max(0, y - 26):max(1, y - 4)].mean() if y > 40 else 1
            down = body[y + n + 4:y + n + 20].mean()
            if up < .05 and down < .06 and body[y:y + n].mean() < .45:
                best = a + y if best is None else best
    return best


def geometry(leaf, ink=None):
    if ink is None:
        ink = np.asarray(Image.open(HB / f"leaf_{leaf}_hb.png").convert("L")) < 128
    h, w = ink.shape
    prof = ink[:, int(w * .1):int(w * .9)].sum(axis=1)
    rows = np.where(np.convolve(prof, np.ones(25), "same") > 25 * w * .012)[0]
    top, bot = (int(rows.min()), int(rows.max()) + 1) if len(rows) else (0, h)
    cols = ink[int(h * .05):int(h * .95)].sum(axis=0)
    lo, hi = int(w * .38), int(w * .62)
    g = lo + int(np.convolve(cols[lo:hi], np.ones(30), "valid").argmin()) + 15
    x0, x1 = text_width(ink[top:bot], g)
    rule = rule_of(ink, top, bot, x0, x1)
    end = rule if rule else bot
    n = max(1, round((end - top) / (STRIP * h)))
    step = (end - top) / n
    cuts = [(max(0, int(top + k * step - OVER * h)), min(h, int(top + (k + 1) * step + (OVER * h if k + 1 < n or not rule else 45))))
            for k in range(n)]
    return {"size": (w, h), "top": top, "bottom": end, "rule": rule, "gutter": g,
            "columns": [("r", g - 10, w, cuts), ("l", 0, g + 10, cuts)]}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    a, b = int(sys.argv[1]), int(sys.argv[2])
    made = ruled = 0
    for leaf in range(a, b + 1):
        src = HB / f"leaf_{leaf}_hb.png"
        if not src.exists():
            print(f"leaf {leaf}: no render (run prep_part.py)", flush=True)
            continue
        im = Image.open(src).convert("L")
        ink = np.asarray(im) < 128
        geo = geometry(leaf, ink)
        ruled += geo["rule"] is not None
        w, h = geo["size"]
        for old in OUT.glob(f"l{leaf}_[rl]*.png"):
            old.unlink()                     # strips of an older cutting
        im.resize((1000, round(h * 1000 / w)), Image.LANCZOS).save(OUT / f"l{leaf}_page.png")
        for side, x0, x1, cuts in geo["columns"]:
            for k, (y0, y1) in enumerate(cuts, 1):
                if ink[y0:y1, x0:x1].sum() < 400:
                    continue
                xs = np.where(ink[y0:y1, x0:x1].sum(axis=0) > 0)[0]
                im.crop((max(0, x0 + int(xs.min()) - 20), y0, min(w, x0 + int(xs.max()) + 20), y1)).save(OUT / f"l{leaf}_{side}{k}.png")
                made += 1
        if (leaf - a + 1) % 10 == 0 or leaf == b:
            print(f"{leaf - a + 1}/{b - a + 1} leaves, {made} strips, footnote rule found on {ruled}", flush=True)


if __name__ == "__main__":
    main()
