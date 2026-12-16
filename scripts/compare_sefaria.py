"""Compare Nathan's words in a part with the same entries in Sefaria's text (the Lublin print), word by word.

  py -3.13 -I scripts/compare_sefaria.py 2      -> data/work/compare-02.txt, and a summary on the screen

A check with no model: it finds typing errors in our Hebrew (a letter changed, a word lost) and it lists the real
differences between Kohut's text and the popular print. Compared: the text of each row that has a Sefaria entry
(data/sefaria/part-NN.json), without the points, Kohut's references ‹…›, Mussafia's additions, the page marks and
Kohut's [ ] additions; from Sefaria's entry the German gloss and the <small> additions are taken out. Abbreviation
marks are ignored. A row under 50% alike is probably matched with the wrong Sefaria entry.
Each difference: 'ours → Sefaria' with two words of context. The scan decides; this list says where to look."""
import difflib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
n = int(sys.argv[1])
sef = json.loads((ROOT / "data" / "sefaria" / f"part-{n:02d}.json").read_text(encoding="utf-8"))
corp = json.loads((ROOT.parent / "corpora" / "sefaria" / "Reference" / "Sefer HeArukh.json").read_text(encoding="utf-8"))["text"][sef["section"]]
blocks = [" ".join(b.split()) for b in re.split(r"\n\s*\n", (ROOT / "data" / "he" / f"part-{n:02d}.he.txt").read_text(encoding="utf-8").strip())]


def drop_musaf(t):
    """Take out each '(א"ב …)', with the parentheses inside it."""
    out, i = [], 0
    while True:
        j = t.find('(א"ב', i)
        if j < 0:
            return "".join(out) + t[i:]
        d, k = 0, j
        while k < len(t):
            d += (t[k] == "(") - (t[k] == ")")
            if d == 0:
                break
            k += 1
        out.append(t[i:j]); i = k + 1


def words(t):
    t = re.sub(r"[־׀׃]", " ", t)
    t = re.sub(r"[֑-ׇ]", "", t)
    t = re.sub(r"[\"'׳״`]", "", t)
    return re.findall(r"[א-ת]+", t)


def ours(b):
    b = re.sub(r"\{page:l\d+\}", " ", b)
    b = re.sub(r"‹[^›]*›", " ", b)
    b = re.sub(r"『[^』]*』", " ", b)
    b = drop_musaf(b).replace("<<", " ").replace(">>", " ").replace("「", " ").replace("」", " ")
    return words(b)


def theirs(t):
    t = re.sub(r"<small>.*?</small>", " ", t, flags=re.S)
    t = re.sub(r"\(א\"ב.*?\)", " ", t)
    t = re.sub(r"</big></b>\s*[\[(][^\])]*[\])]", " ", t)        # the German gloss after the headword
    t = re.sub(r"\([^)]{0,40}\)", " ", t)                          # short references in parentheses
    return words(re.sub(r"<[^>]+>|&[a-z]+;", " ", t))


out, low, total = [], [], 0
for i, b in enumerate(blocks, 1):
    k = sef["rows"].get(str(i))
    if not k:
        continue
    a, c = ours(b), theirs(corp[k - 1])
    sm = difflib.SequenceMatcher(None, a, c, autojunk=False)
    ratio = sm.ratio()
    diffs = []
    for op, a0, a1, c0, c1 in sm.get_opcodes():
        if op == "equal":
            continue
        diffs.append(f"   {' '.join(a[max(0, a0 - 2):a0])} [{' '.join(a[a0:a1]) or '—'} → {' '.join(c[c0:c1]) or '—'}] {' '.join(a[a1:a1 + 2])}")
    total += len(diffs)
    if ratio < 0.5:
        low.append((i, k, round(ratio, 2)))
    out.append(f"row {i} = Sefaria {k}: {a[0] if a else ''} | {len(a)} words, {len(c)} in Sefaria, {ratio:.0%} alike, {len(diffs)} differences")
    out += diffs
dst = ROOT / "data" / "work" / f"compare-{n:02d}.txt"
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_text("\n".join(out), encoding="utf-8")
print(f"part {n}: {len(sef['rows'])} rows compared, {total} differences -> {dst}")
if low:
    print("under 50% alike (wrong Sefaria entry, or a very different text):", low)
