"""Two checks of finished parts against our own OCR of the pages (for the reviewer and for the editor before a
letter's parts are published). They point at places to look at on the scan; they prove nothing by themselves.

  py -3.13 -I scripts/check_ocr.py coverage ד       is every entry of Sefaria's list in the reader?
  py -3.13 -I scripts/check_ocr.py words 29         where does a part agree with Sefaria AGAINST the page?

COVERAGE. For each entry of Sefaria's list of the letter, between the first and the last entry that the parts have:
if no row of a part points at it, the share of its word pairs that stand in the Hebrew of the parts. A high share:
Kohut has its text inside another entry (said so). A low share: the entry is not in the reader; the OCR of the
pages then says on which leaf it most likely stands, so it can be looked at. This finds an entry that was passed over at a join of two parts, or in the middle of a part;
`check_joins.py` only knows which Sefaria number each row was given.

WORDS. Each row of the part is laid beside the OCR of its pages and beside Sefaria's text of its entry. Listed are
the words where the part has Sefaria's word and the page (by the OCR) has another word: the mark of a text that
was typed from Sefaria and not from the print. Differences that are only letters the OCR confuses (ג/נ, ב/כ, ד/ר,
ה/ח, ט/מ, ו/ז/י/ן, ס/ם) are left out. A listed word is a question, not a fault: the OCR is wrong in many of them.

The OCR: scripts/ocr_draft.py for single leaves, or a Kaggle batch (see scripts/ocr_split.py, which reads both)."""
import difflib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
import ocr_split as S  # noqa: E402

SEF = json.loads(S.SEF.read_text(encoding="utf-8"))["text"]
CONF = str.maketrans("נכרחמזין" + "םפ", "גבדהטוווסס")       # letters that the OCR (and the eye) take for each other


def conf(w):
    return w.translate(CONF)


def blocks(num):
    f = ROOT / "data" / "he" / f"part-{num:02d}.he.txt"
    return [b for b in re.split(r"\n\s*\n", f.read_text(encoding="utf-8").strip()) if b.strip()] if f.exists() else []


def nathan(b):
    """The words of a block that are Nathan's or Mussafia's: no page marks, no references of Kohut, no additions."""
    b = re.sub(r"\{page:l\d+\}|<<|>>|☞|[「」]", " ", b)
    b = re.sub(r"‹[^›]*›|『[^』]*』", " ", b)
    return [n for _, n in S.tokens(b)]


def sef_words(key, n):
    return [x for _, x in S.tokens(re.sub(r"<[^>]+>", " ", SEF[key][n - 1]))]


def has_ocr(leaf):
    return (S.OCR / f"l{leaf}.json").exists() or (S.KAGGLE / f"l{leaf}a.txt").exists()


def coverage(letter):
    key = next(k for h, _, k in C.LETTERS if h == letter)
    parts = sorted(k for k, v in C.PARTS.items() if v[0] == letter and blocks(k))
    text, leaves, nums = [], set(), []
    for p in parts:
        for b in blocks(p):
            text += nathan(b)
            leaves.update(int(x) for x in re.findall(r"\{page:l(\d+)\}", b))
        leaves.add(C.PARTS[p][2])
        sf = ROOT / "data" / "sefaria" / f"part-{p:02d}.json"
        if sf.exists():
            nums += list(json.loads(sf.read_text(encoding="utf-8"))["rows"].values())
    if not nums:
        sys.exit("no parts with a Sefaria map for this letter")
    have = {(a, b) for a, b in zip(text, text[1:])}
    pages = {l: {(a, b) for a, b in zip(w, w[1:])} for l in range(min(leaves) - 1, max(leaves) + 3) if has_ocr(l)
             for w in [[n for _, n in S.page_words(l)]]}
    lo, hi = min(nums), max(nums)
    print(f"letter {letter}: parts {parts[0]}–{parts[-1]}, Sefaria {lo}–{hi}; OCR for {len(pages)} of the leaves")
    mapped, missing, inside = set(nums), 0, 0
    for n in range(lo, hi + 1):
        if n in mapped:
            continue
        w = sef_words(key, n)
        pr = {(x, y) for x, y in zip(w, w[1:])} or {(x, x) for x in w}
        share = len(pr & have) / len(pr)
        head = re.sub(r"<[^>]+>", "", SEF[key][n - 1])[:40]
        if share >= 0.5:
            inside += 1
            print(f"  Sefaria {n}: no row of its own, but {share:.0%} of its word pairs are in the reader (inside another row) | {head}")
            continue
        missing += 1
        best = max(pages, key=lambda l: len(pr & pages[l]), default=None)
        on = f"leaf {best} ({len(pr & pages[best]) / len(pr):.0%} of its word pairs in the OCR)" if best else "no OCR"
        print(f"  Sefaria {n}: NO ROW and only {share:.0%} of its word pairs in the reader: LOOK AT THE SCAN, most likely {on} | {head}")
    print(f"{inside} entries inside another row; {missing} to look at on the scan"
          + ("" if missing or inside else ": every entry of Sefaria's list in this range has a row"))


def words(num):
    letter = C.PARTS[num][0]
    key = next(k for h, _, k in C.LETTERS if h == letter)
    rows = json.loads((ROOT / "data" / "sefaria" / f"part-{num:02d}.json").read_text(encoding="utf-8"))["rows"]
    bl = blocks(num)
    leaf = C.PARTS[num][2]
    found = total = 0
    for r, b in enumerate(bl, 1):
        ls = [int(x) for x in re.findall(r"\{page:l(\d+)\}", b)]
        row_leaves = sorted({leaf} | set(ls))
        if ls:
            leaf = max(ls)
        if str(r) not in rows or b.startswith("#"):
            continue
        part = nathan(b)
        sef = sef_words(key, rows[str(r)])
        page = [n for l in row_leaves if has_ocr(l) for _, n in S.page_words(l)]
        if not page or len(part) < 4:
            continue
        ps = {i: j for a, bb, size in difflib.SequenceMatcher(None, part, sef, autojunk=False).get_matching_blocks()
              for i, j in zip(range(a, a + size), range(bb, bb + size))}
        pc, gc = [conf(x) for x in part], [conf(x) for x in page]
        sm = difflib.SequenceMatcher(None, pc, gc, autojunk=False)
        total += len(part)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            # a word or two of the part against a word or two of the page, with matching text on both sides
            if tag == "replace" and i2 - i1 == j2 - j1 <= 2 and all(i in ps for i in range(i1, i2)):
                if any(len(page[j]) < 2 or abs(len(page[j]) - len(part[i])) > 1 for i, j in zip(range(i1, i2), range(j1, j2))):
                    continue
                found += 1
                ctx = " ".join(part[max(0, i1 - 4):i1]) + " [" + " ".join(part[i1:i2]) + "] " + " ".join(part[i2:i2 + 4])
                print(f"  row {r} (leaf {row_leaves[-1]}): the part and Sefaria: {' '.join(part[i1:i2])} | the OCR: "
                      f"{' '.join(page[j1:j2])} | {ctx}")
    print(f"part {num}: {found} places to look at, in {total} words")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "coverage":
        coverage(a[1])
    elif len(a) == 2 and a[0] == "words":
        words(int(a[1]))
    else:
        sys.exit(__doc__)
