"""Checks of one part before it is built: py -3.13 -I scripts/check_part.py 2   (see BRIEF.md, "Check before you finish")."""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402

n = int(sys.argv[1])
bad = []


def blocks(p):
    return [" ".join(b.split()) for b in re.split(r"\n\s*\n", p.read_text(encoding="utf-8").strip()) if b.strip()]


def strip(s):
    return re.sub(r"[\u0591-\u05C7]", "", s)


he_raw = (ROOT / "data" / "he" / f"part-{n:02d}.he.txt").read_text(encoding="utf-8")
en_raw = (ROOT / "data" / "en" / f"part-{n:02d}.en.txt").read_text(encoding="utf-8")
hb, eb = blocks(ROOT / "data" / "he" / f"part-{n:02d}.he.txt"), blocks(ROOT / "data" / "en" / f"part-{n:02d}.en.txt")
print("blocks: Hebrew", len(hb), "English", len(eb))
if len(hb) != len(eb):
    bad.append("block counts differ")
sef_file = ROOT / "data" / "sefaria" / f"part-{n:02d}.json"
sef = json.loads(sef_file.read_text(encoding="utf-8")) if sef_file.exists() else None
sef_text = []
if sef:
    corp = ROOT.parent / "corpora" / "sefaria" / "Reference" / "Sefer HeArukh.json"
    sef_text = json.loads(corp.read_text(encoding="utf-8"))["text"].get(sef["section"], []) if corp.exists() else []
else:
    bad.append("no data/sefaria file")
for i, (h, x) in enumerate(zip(hb, eb), 1):
    hw = re.search(r"<<(.+?)>>", h)
    line = f"{i:3} {hw.group(1) if hw else h[:24]} | {x[:44]}"
    if h.startswith("#"):
        print(line); continue
    star = re.match(r"(?:\(Mussafia's entry\) )?\*[^*]+\*(?: ⚠\d+)?:", x)
    if not hw and not star:
        print(line, "| a row with no headword (the closing rhyme of a letter?)"); continue
    if not hw or not star:
        bad.append(f"row {i}: no <<headword>> or the English does not start with *Transliteration*:")
    if h.startswith("☞") != x.startswith("(Mussafia's entry)"):
        bad.append(f"row {i}: the hand and \"(Mussafia's entry)\" do not agree")
    k = sef and sef["rows"].get(str(i))
    if k:
        if not 1 <= k <= len(sef_text):
            bad.append(f"row {i}: Sefaria entry {k} does not exist")
        else:
            m = re.search(r"<big>(.*?)</big>", sef_text[k - 1])
            line += f" | Sefaria {k}: {strip(m.group(1)) if m else strip(re.sub('<[^>]+>', '', sef_text[k - 1]))[:16]}"
    else:
        line += " | Sefaria: none"
    print(line)
if sef:
    vals = [v for v in sef["rows"].values()]
    if len(vals) != len(set(vals)):
        bad.append("two rows point at the same Sefaria entry")
marks = [int(x) for x in re.findall(r"\{page:l(\d+)\}", he_raw)]
print("page marks:", marks)
if not marks or marks != C.leaf_run(marks[0], marks[-1]):
    bad.append("page marks not in order or a leaf missing")
warns = sorted({int(x) for x in re.findall(r"⚠(\d+)", en_raw)})
notes = json.loads((ROOT / "data" / "en" / f"part-{n:02d}.notes.json").read_text(encoding="utf-8"))
print("⚠ marks:", warns, "notes:", sorted(int(k) for k in notes))
if set(warns) != {int(k) for k in notes}:
    bad.append("⚠ marks and notes differ")
for w in [r"\bIshmael", r"\bEdom", r"\bHagar\b", "holy tongue", r"\[b\. ", r"\[m\. ", r"\[y\. ", "thus far"]:
    c = len(re.findall(w, en_raw, re.I))
    if c:
        bad.append(f"English has {c} × {w}")
for a, b in ["‹›", "()", "「」", "『』"]:
    if he_raw.count(a) != he_raw.count(b):
        bad.append(f"Hebrew: {he_raw.count(a)} {a} but {he_raw.count(b)} {b}")
if en_raw.count("(") != en_raw.count(")") or en_raw.count("[") != en_raw.count("]"):
    bad.append("English: parentheses or brackets not balanced")
if re.search(r"[\[\(][^\]\)]*\n\s*\n", he_raw):
    pass
print("\nFAULTS:" if bad else "\nno faults")
for b in bad:
    print(" -", b)
sys.exit(1 if bad else 0)
