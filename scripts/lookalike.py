"""Letters that look alike in the print (ה/ח, ד/ר, ב/כ, ג/נ, ס/final ם): words of our text that are probably misread.

  py -3.13 -I scripts/lookalike.py [first last] [--context]

A word is shown when the texts on disk (the index of tools/corpus_index.py) have the same word pair (this word and its neighbour) with the
look-alike letter, at least twice, and never with ours. With --context, print the words around it. A finding is only a lead: look at
the scan (scripts/crop.py); when the print really has the letter, it stays.
Run on parts 1-127 on 23-Dec-2026: 92 leads without a note, 3 of them our errors (parts 4, 9, 16), the others misprints of the edition.
Run it on a new letter before it is published, with scripts/samekh_mem.py (the measure of ס and final ם on the scan). "note" = the block has a note that names the word already."""
import re
import sqlite3
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
INDEX = "file:D:/Claude/judaica/corpus-index/index.sqlite?mode=ro"
SWAP = {}
for a, b in ("הח", "דר", "בכ", "גנ", "סם"):
    SWAP.setdefault(a, []).append(b)
    SWAP.setdefault(b, []).append(a)
bare = lambda s: re.sub(r"[\u0591-\u05C7]", "", s.replace("\u05BE", " "))


def variants(w):
    for i, c in enumerate(w):
        for d in SWAP.get(c, ()):
            if "ם" in (c, d) and i != len(w) - 1:
                continue
            yield w[:i] + d + w[i + 1:]


def main():
    num = [int(x) for x in sys.argv[1:] if x.isdigit()] or [1, 999]
    occ = []
    for f in sorted((ROOT / "data/he").glob("part-*.he.txt")):
        p = int(f.name[5:-7])
        if not num[0] <= p <= num[-1]:
            continue
        nf = ROOT / "data/en" / f"part-{p:02d}.notes.json"
        notes = bare(nf.read_text(encoding="utf-8")) if nf.exists() else ""
        leaf = "?"
        for n, line in enumerate(f.read_text(encoding="utf-8").split("\n"), 1):
            run = []
            for m in re.finditer(r"\{page:l(\d+)\}|([א-ת]+(?:[\"'״׳][א-ת]*)*)|([.:;,\[\]()‹›<>「」])", bare(line)):
                if m[1]:
                    leaf = m[1]
                elif m[3]:
                    run.append(None)
                else:
                    run.append((m[2], leaf))
            for i, x in enumerate(run):
                if x and len(x[0]) > 2 and re.fullmatch("[א-ת]+", x[0]):
                    lo = run[i - 1][0] if i and run[i - 1] else None
                    hi = run[i + 1][0] if i + 1 < len(run) and run[i + 1] else None
                    around = " ".join(z[0] for z in run[max(0, i - 4):i + 5] if z)
                    occ.append((p, n, x[1], lo, x[0], hi, around, x[0] in notes))
    need, words = set(), set()
    for _, _, _, lo, w, hi, _, _ in occ:
        for v in (w, *variants(w)):
            words.add(v)
            if lo:
                need.add((lo, v))
            if hi:
                need.add((v, hi))
    pair, one = Counter(), Counter()
    for (s,) in sqlite3.connect(INDEX, uri=True).execute("select words from segs"):
        t = s.split()
        one.update(words.intersection(t)) if len(t) > 40 else [one.update((x,)) for x in t if x in words]
        for q in zip(t, t[1:]):
            if q in need:
                pair[q] += 1
    shown = 0
    for p, n, leaf, lo, w, hi, around, noted in occ:
        mine = pair[(lo, w)] + pair[(w, hi)]
        if mine:
            continue
        best = max(((pair[(lo, v)] + pair[(v, hi)], v) for v in variants(w)), default=(0, ""))
        if best[0] >= 2 and one[best[1]] > one[w]:
            shown += 1
            print(f"part {p} line {n} l{leaf}: {w} ({one[w]}) -> {best[1]} ({one[best[1]]}; pair {best[0]}){' note' if noted else ''}"
                  + (f" | {around}" if "--context" in sys.argv else ""))
    print(shown, "leads in", len(occ), "words")


if __name__ == "__main__":
    main()
