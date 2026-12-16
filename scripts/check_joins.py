"""Where the parts of a letter meet, and what Sefaria's list of the letter has that the parts do not.

  py -3.13 -I scripts/check_joins.py ז

For each part of the letter: its first and last headword, the page marks, and the Sefaria entries of its rows. Then
the entries of Sefaria's list that no row points at (an entry that was passed over at a join shows here; so does an
entry that Kohut does not have, or has under another letter), and Sefaria entries that two rows point at."""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402

letter = sys.argv[1]
key = next(k for h, _, k in C.LETTERS if h == letter)
corp = json.loads((ROOT.parent / "corpora" / "sefaria" / "Reference" / "Sefer HeArukh.json").read_text(encoding="utf-8"))["text"][key]


def bare(s):
    return re.sub(r"[֑-ׇ]", "", s)


def sef_head(n):
    m = re.search(r"<big>(.*?)</big>", corp[n - 1])
    return bare(m.group(1)) if m else bare(re.sub("<[^>]+>", "", corp[n - 1]))[:16]


seen, heads_all = {}, []
for num in sorted(k for k, v in C.PARTS.items() if v[0] == letter):
    f = ROOT / "data" / "he" / f"part-{num:02d}.he.txt"
    if not f.exists():
        print(f"part {num}: no text"); continue
    blocks = [" ".join(b.split()) for b in re.split(r"\n\s*\n", f.read_text(encoding="utf-8").strip())]
    heads = [(i, bare(m.group(1))) for i, b in enumerate(blocks, 1) for m in [re.search(r"<<(.+?)>>", b)] if m]
    marks = re.findall(r"\{page:l(\d+)\}", " ".join(blocks))
    sf = ROOT / "data" / "sefaria" / f"part-{num:02d}.json"
    rows = json.loads(sf.read_text(encoding="utf-8"))["rows"] if sf.exists() else {}
    vals = [rows[str(i)] for i, _ in heads if str(i) in rows]
    print(f"part {num}: {len(heads)} entries, {heads[0][1]} … {heads[-1][1]}; leaves {marks[0]}–{marks[-1]}; "
          f"Sefaria {min(vals) if vals else '-'}–{max(vals) if vals else '-'}; last words: …{blocks[-1][-50:]}")
    for i, h in heads:
        heads_all.append((num, i, h))
        n = rows.get(str(i))
        if n:
            seen.setdefault(n, []).append((num, i, h))
print()
for n in range(2, len(corp) + 1):
    if n not in seen:
        print(f"Sefaria {n} ({sef_head(n)}): no row")
for n, rs in seen.items():
    if len(rs) > 1:
        print(f"Sefaria {n} ({sef_head(n)}): rows {rs}")
