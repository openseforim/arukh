"""A test of our own OCR draft for a page of Kohut: cut the page into its two columns and their lines, sort the
lines by the height of the type (Nathan's text is in large type, Kohut's notes in small type), read each line with
Kraken, and compare the large-type lines with the reviewed text of the reader.

  py -3.13 -I scripts/ocr_draft.py 1242 1246 1263            read these leaves (slow: 1 to 2 seconds a line)
  py -3.13 -I scripts/ocr_draft.py --score 1242 1246 1263    only compare what is there with the reviewed text

Writes data/work/ocr/l<leaf>.json (every line: column, place, x-height, class, text), l<leaf>.nathan.txt (the large
lines, right column first) and l<leaf>_boxes.png (a small picture of the cut, green = large type, red = small).
The score: of the words of the reviewed Hebrew on that leaf (points and marks off), how many stand in the draft in
the same order (recall), and how much of the draft is such words (precision); the same for the text layer of the
HebrewBooks PDF (data/work/hb_text), which is the draft the agents had until now."""
import difflib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
HB = ROOT.parent / "openseforim-scans" / "scans" / "arukh" / "hb"
OUT = ROOT / "data" / "work" / "ocr"
KRAKEN = Path(r"D:\Claude\judaica\syriac-ocr\.venv\Scripts\kraken.exe")
MODEL = Path(r"C:\Users\ezrab\AppData\Local\htrmopo\htrmopo\1980fa54-b49e-5256-95b6-928290bc48f8\medium.safetensors")
SCALE = 0.5            # the pages are 600 dpi; the model reads 300 dpi lines well


def runs(mask, min_len=1):
    """[(start, end)] of the True runs of a 1-D mask."""
    out, start = [], None
    for i, v in enumerate(mask):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start >= min_len:
                out.append((start, i))
            start = None
    if start is not None and len(mask) - start >= min_len:
        out.append((start, len(mask)))
    return out


def cut(leaf):
    """The lines of the page: [(column 0=right 1=left, top, bottom, left, right, x-height)]."""
    im = Image.open(HB / f"leaf_{leaf}_hb.png").convert("L")
    a = np.asarray(im) < 128
    h, w = a.shape
    # the text block: rows and columns with ink, without the edges of the scan
    cols = a[int(h * .05):int(h * .95)].sum(axis=0)
    # the gutter: the emptiest 30-pixel band in the middle third
    lo, hi = int(w * .38), int(w * .62)
    band = np.convolve(cols[lo:hi], np.ones(30), "valid")
    g = lo + int(band.argmin()) + 15
    lines = []
    for c, (x0, x1) in enumerate([(g, w), (0, g)]):          # right column first
        col = a[:, x0:x1]
        xs = np.where(col.sum(axis=0) > 3)[0]
        if len(xs) == 0:
            continue
        x0b, x1b = x0 + int(xs.min()), x0 + int(xs.max()) + 1
        prof = a[:, x0b:x1b].sum(axis=1)
        rs = runs(prof > (x1b - x0b) * .004, 12)
        hs = sorted(b_ - t_ for t_, b_ in rs if 50 < b_ - t_ < 160)
        med = hs[len(hs) // 2] if hs else 105
        for top, bot in rs:
            # lines that touch (points and descenders close the white row between them): cut the run into
            # round(height / usual height) lines at the weakest row near each expected border
            k = max(1, round((bot - top) / med)) if bot - top > 1.5 * med else 1
            cuts = [top]
            for j in range(1, k):
                c0 = top + int(j * (bot - top) / k)
                lo_, hi_ = max(top + 10, c0 - med // 4), min(bot - 10, c0 + med // 4)
                cuts.append(lo_ + int(prof[lo_:hi_].argmin()) if hi_ > lo_ else c0)
            cuts.append(bot)
            for t, b_ in zip(cuts, cuts[1:]):
                q = prof[t:b_]
                if len(q):
                    lines.append((c, t, b_, x0b, x1b, int((q >= q.max() * .45).sum())))
    return im, lines


def classify(lines):
    """Split the x-heights into two groups (small type, large type) at the widest gap of the sorted values."""
    xs = sorted(l[5] for l in lines if l[2] - l[1] > 25)
    if len(xs) < 4:
        return 10 ** 6
    lo, hi = xs[len(xs) // 10], xs[-max(1, len(xs) // 10)]
    best, thr = 0, (lo + hi) / 2
    for a_, b_ in zip(xs, xs[1:]):
        if lo <= a_ and b_ <= hi and b_ - a_ > best:
            best, thr = b_ - a_, (a_ + b_) / 2
    return thr


def ocr(leaf):
    im, lines = cut(leaf)
    thr = classify(lines)
    d = OUT / f"l{leaf}"
    d.mkdir(parents=True, exist_ok=True)
    small = im.resize((im.width // 6, im.height // 6))
    dr = ImageDraw.Draw(small.convert("RGB"))
    prev = small.convert("RGB")
    dr = ImageDraw.Draw(prev)
    recs, files = [], []
    for n, (c, t, b, x0, x1, xh) in enumerate(lines):
        if b - t < 25:
            continue
        big = xh >= thr
        dr.rectangle([x0 // 6, t // 6, x1 // 6, b // 6], outline=(0, 150, 0) if big else (200, 0, 0))
        crop = im.crop((max(0, x0 - 20), max(0, t - 14), min(im.width, x1 + 20), min(im.height, b + 14)))
        crop = crop.resize((int(crop.width * SCALE), int(crop.height * SCALE)), Image.LANCZOS)
        f = d / f"{n:03d}.png"
        crop.save(f)
        files.append(f)
        recs.append({"n": n, "col": c, "top": t, "bottom": b, "xh": xh, "large": bool(big)})
    prev.save(OUT / f"l{leaf}_boxes.png")
    for k in range(0, len(files), 40):
        # kraken.exe (a uv launcher) does not start from this drive: call the module through the Python of the venv
        cmd = [str(KRAKEN.with_name("python.exe")), "-c", "from kraken.kraken import cli; cli()", "--threads", "8"]
        for f in files[k:k + 40]:
            cmd += ["-i", str(f), str(f.with_suffix(".txt"))]
        cmd += ["ocr", "-m", str(MODEL), "--no-segmentation", "-B", "16", "--base-dir", "R"]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode:
            print(f"leaf {leaf}: kraken failed: {r.stderr[-300:]}", flush=True)
        print(f"  leaf {leaf}: {min(k + 40, len(files))}/{len(files)} lines", flush=True)
    for rec, f in zip(recs, files):
        t = f.with_suffix(".txt")
        rec["text"] = t.read_text(encoding="utf-8").strip() if t.exists() else ""
    (OUT / f"l{leaf}.json").write_text(json.dumps({"threshold": thr, "lines": recs}, ensure_ascii=False, indent=1),
                                       encoding="utf-8")
    (OUT / f"l{leaf}.nathan.txt").write_text("\n".join(r["text"] for r in recs if r["large"]), encoding="utf-8")
    return recs


def words(s):
    s = re.sub("[\u0591-\u05C7]", "", s)
    return re.sub(r"[^\u05D0-\u05EA ]", " ", s.replace('"', "").replace("'", "")).split()


def reviewed(leaf):
    """The reviewed Hebrew between the mark of this leaf and the next mark, Kohut's references ‹ › taken out."""
    cfg = {}
    for f in sorted((ROOT / "data" / "he").glob("part-*.he.txt")):
        t = f.read_text(encoding="utf-8")
        m = re.search(r"\{page:l%d\}(.*?)(\{page:l\d+\}|\Z)" % leaf, t, re.S)
        if m:
            body = m.group(1)
            return words(re.sub(r"‹[^›]*›", " ", body)), words(body)
    return [], []


def score(leaf):
    ref, ref_with = reviewed(leaf)
    recs = json.loads((OUT / f"l{leaf}.json").read_text(encoding="utf-8"))["lines"]
    large = words(" ".join(r["text"] for r in recs if r["large"]))
    every = words(" ".join(r["text"] for r in recs))
    layer = words((ROOT / "data" / "work" / "hb_text" / f"l{leaf}.txt").read_text(encoding="utf-8"))

    def m(draft, target):
        sm = difflib.SequenceMatcher(None, target, draft, autojunk=False)
        hit = sum(b.size for b in sm.get_matching_blocks())
        return hit / max(1, len(target)), hit / max(1, len(draft))
    out = {"leaf": leaf, "reviewed_words": len(ref_with), "lines": len(recs),
           "large_lines": sum(r["large"] for r in recs)}
    for name, draft in (("ocr_large", large), ("ocr_all", every), ("pdf_layer", layer)):
        rc, pr = m(draft, ref_with)
        out[name] = {"words": len(draft), "recall": round(rc, 3), "precision": round(pr, 3)}
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    only = "--score" in a
    leaves = [int(x) for x in a if x.isdigit()]
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    for i, leaf in enumerate(leaves, 1):
        if not only and (OUT / f"l{leaf}.json").exists() and "--again" not in a:
            print(f"{i}/{len(leaves)} leaf {leaf}: already read (give --again to read it anew)", flush=True)
        elif not only:
            recs = ocr(leaf)
            print(f"{i}/{len(leaves)} leaf {leaf}: {len(recs)} lines, {time.time() - t0:.0f} s", flush=True)
        if (OUT / f"l{leaf}.json").exists():
            print(json.dumps(score(leaf), ensure_ascii=False), flush=True)
