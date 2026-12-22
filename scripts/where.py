"""Where Nathan's text stands on Kohut's pages, before a part is made: so that an agent opens only those strips.

  py -3.13 -I scripts/where.py 1362 1463          writes data/work/where/<first>-<last>.txt and .json
  py -3.13 -I scripts/where.py 934 1003 --test    compares the result with the reviewed text of those leaves

Two facts about the page are used:
  1. Kohut's footnotes stand under a rule that crosses both columns. Nathan's text is never under it.
  2. The PDF has a text layer with the place of each word. It is weak (56-74% of the words are right), but pairs of words that
     also stand in Sefaria's text of the letter (or, in a test, in our reviewed text) are Nathan's: Kohut's own notes rarely
     share them.
The strips are those of scripts/strips.py. `marks()` says when a strip is "text", "beside" or "notes".
An aid, not a proof: the first lines of an entry can stand in a strip marked "beside", and a short entry can be missed. So
the agent looks at every strip marked text or beside, and looks for Kohut's stars on the small view of the whole page."""
import json
import re
import sys
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
import strips as S  # noqa: E402

POINTS = re.compile(r"[\u0591-\u05c7]")
HE = re.compile(r"[א-ת]+")
FINAL = str.maketrans("ךםןףץ", "כמנפצ")
STOP = set("של את על לא אלא כל זה הוא היא מן גם אם כי או אין יש וכו פי בפ בר בס בגמ דפ תרג ע פ כ ד א ב ג ה ו ז ח ט י ר ש ת מ נ ל ס ק".split())


def words(t):
    return [w.translate(FINAL) for w in HE.findall(POINTS.sub("", re.sub(r"<[^>]+>|\{page:[^}]*\}", " ", t)))]


def pairs(ws):
    ws = [w for w in ws if len(w) > 1]
    return {(a, b) for a, b in zip(ws, ws[1:]) if not (a in STOP and b in STOP)}


def nathan(letters, test_parts=()):
    """The word pairs of Nathan's text: Sefaria's text of the letters, or the reviewed parts."""
    out = set()
    if test_parts:
        for n in test_parts:
            out |= pairs(words((ROOT / "data/he" / f"part-{n:02d}.he.txt").read_text(encoding="utf-8")))
        return out
    t = json.loads((ROOT.parent / "corpora/sefaria/Reference/Sefer HeArukh.json").read_text(encoding="utf-8"))["text"]
    for h, _, key in C.LETTERS:
        if h in letters:
            for entry in t[key]:
                out |= pairs(words(re.sub(r"\[[^\]]*\]", " ", entry)))
    return out


def page_words(doc, leaf, vol, size):
    """[(x, y, word)] of the text layer, in pixels of the render."""
    page = doc[leaf - vol["index_offset"]]
    kx, ky = size[0] / page.rect.width, size[1] / page.rect.height
    return [((w[0] + w[2]) / 2 * kx, (w[1] + w[3]) / 2 * ky, w[4]) for w in page.get_text("words")]


def score(leaf, doc, vol, known):
    """{strip name: number of word pairs of Nathan's in it} and the geometry."""
    geo = S.geometry(leaf)
    ws = page_words(doc, leaf, vol, geo["size"])
    hits = {}
    for side, x0, x1, cuts in geo["columns"]:
        lines = {}
        for x, y, w in ws:
            if x0 <= x <= x1 and geo["top"] <= y <= geo["bottom"]:
                lines.setdefault(round(y / 40), []).append((x, y, w))
        seq = []                                  # the words of the column in reading order: top to bottom, right to left
        rows = []
        for x, y, w in sorted((p for l in lines.values() for p in l), key=lambda p: p[1]):
            if rows and abs(rows[-1][0] - y) < 45:
                rows[-1][1].append((x, w))
                rows[-1][0] = (rows[-1][0] * (len(rows[-1][1]) - 1) + y) / len(rows[-1][1])
            else:
                rows.append([y, [(x, w)]])
        for y, r in rows:
            for x, w in sorted(r, reverse=True):
                seq += [(y, u) for u in words(w) if len(u) > 1]
        for k, (y0, y1) in enumerate(cuts, 1):
            hits[f"{side}{k}"] = 0
        for (ya, a), (yb, b) in zip(seq, seq[1:]):
            if (a, b) in known or (b, a) in known:
                for k, (y0, y1) in enumerate(cuts, 1):
                    if y0 <= ya <= y1:
                        hits[f"{side}{k}"] += 1
    return hits


def marks(hits, need=4):
    """text: `need` pairs or more, or a gap of one strip between two of these; beside: 2 or 3 pairs, or 1 pair in a strip
    that touches a text strip. Measured on leaves 940-975 (the letter ד): 4 pairs keep 137 of 142 strips that have 8
    pairs of the reviewed text, and 319 of the 367 strips without Nathan's text stay out."""
    names = [n for n in hits if n[0] == "r"] + [n for n in hits if n[0] == "l"]
    text = [hits[n] >= need for n in names]
    for i in range(1, len(names) - 1):
        if text[i - 1] and text[i + 1]:
            text[i] = True
    out = {}
    for i, n in enumerate(names):
        near = (i and text[i - 1]) or (i + 1 < len(names) and text[i + 1])
        out[n] = "text" if text[i] else "beside" if hits[n] >= 2 or (near and hits[n]) else "notes"
    return out


def main():
    a, b = int(sys.argv[1]), int(sys.argv[2])
    test = "--test" in sys.argv
    docs, out = {}, {}
    pdfs = ROOT.parent / "openseforim-scans/scans/arukh/pdf"
    starts = sorted((v[2], k, v[0]) for k, v in C.PARTS.items())
    letters = {h for f, k, h in starts if a <= f <= b} or {sys.argv[3]}
    if not test and len(sys.argv) > 3:
        letters = set(sys.argv[3])
    known = nathan(letters)
    truth = nathan((), [k for f, k, h in starts if a - 12 <= f <= b]) if test else None
    lost = lost_beside = found = opened = every = 0
    for leaf in range(a, b + 1):
        vol = C.volume_of(leaf)
        doc = docs.get(vol["pdf"]) or docs.setdefault(vol["pdf"], pymupdf.open(pdfs / f"Hebrewbooks_org_{vol['pdf']}.pdf"))
        hits = score(leaf, doc, vol, known)
        m = out[leaf] = marks(hits)
        every += len(m)
        opened += sum(v != "notes" for v in m.values())
        if test:
            t = score(leaf, doc, vol, truth)
            for n, c in t.items():
                if c >= 4:
                    found += 1
                    if m[n] == "notes":
                        lost += 1
                        print(f"   lost: leaf {leaf} {n}: {c} pairs of the reviewed text, {hits[n]} of Sefaria's")
                    elif m[n] == "beside":
                        lost_beside += 1
        if (leaf - a + 1) % 20 == 0:
            print(f"{leaf - a + 1}/{b - a + 1}", flush=True)
    folder = ROOT / "data/work/where"
    folder.mkdir(parents=True, exist_ok=True)
    lines = []
    for leaf, m in out.items():
        g = {k: [n for n, v in m.items() if v == k] for k in ("text", "beside", "notes")}
        lines.append(f"l{leaf}  TEXT {' '.join(g['text']) or '-'}  | beside {' '.join(g['beside']) or '-'}")
    (folder / f"{a}-{b}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (folder / f"{a}-{b}.json").write_text(json.dumps(out), encoding="utf-8")
    print(f"{len(out)} leaves; strips to open {opened} of {every} ({100 * opened / every:.0f}%)")
    if test:
        print(f"strips with the reviewed text: {found}; marked text {found - lost - lost_beside}, beside {lost_beside}, LOST {lost}")


if __name__ == "__main__":
    main()
