"""Take Nathan's text out of the OCR of a page of Kohut (scripts/ocr_draft.py), without his notes.

  py -3.13 -I scripts/ocr_split.py 1242 1246 1263

The type size does not separate the two on Kohut's page (test of 16-Dec-2026), so this uses Sefaria's text of the
Arukh as a LOCATOR: the words of the page are laid beside the stretch of Sefaria's text that they match, and the
page's words are kept where they run parallel to it. The words kept are always the words of the OCR (Kohut's
print), never Sefaria's: a short stretch of the page between two parallel stretches is kept as it stands (that is
where Kohut's text differs from Sefaria's, or where his reference stands), a long one is dropped (his note, his own
entry, the footnotes, the running head).

Writes data/work/ocr/l<leaf>.split.txt: Nathan's draft, with `⟨…⟩` around the short stretches that are not in
Sefaria's text (the places to look at on the scan), and prints the score against the reviewed text of the reader."""
import difflib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
OCR = ROOT / "data" / "work" / "ocr"
SEF = ROOT.parent / "corpora" / "sefaria" / "Reference" / "Sefer HeArukh.json"
FINALS = str.maketrans("ךםןףץ", "כמנפצ")
GAP = 10           # a stretch of the page of up to this many words between two parallel stretches is kept
WINDOW = 14        # a parallel word counts only with company: at least DENSE parallel words in WINDOW words
DENSE = 5


def norm(w):
    w = re.sub("[֑-ׇ]", "", w)
    return re.sub(r"[^א-ת]", "", w).translate(FINALS)


def tokens(text):
    """[(the word as it stands, its plain form)] for the words that have Hebrew letters."""
    out = []
    for w in text.split():
        n = norm(w)
        if n:
            out.append((w, n))
    return out


def page_words(leaf):
    d = json.loads((OCR / f"l{leaf}.json").read_text(encoding="utf-8"))
    lines = sorted(d["lines"], key=lambda l: (l["col"], l["top"]))
    return tokens(" ".join(l["text"] for l in lines))


def sefaria_words(key):
    t = json.loads(SEF.read_text(encoding="utf-8"))["text"][key]
    text = " ".join(re.sub(r"<[^>]+>", " ", e) for e in t)
    return [n for _, n in tokens(text)]


TRI = set()


def split(leaf, sef):
    if not TRI:
        TRI.update(tuple(sef[i:i + 3]) for i in range(len(sef) - 2))
    pw = page_words(leaf)
    pn = [n for _, n in pw]
    # where in Sefaria's letter is this page? the 4-word pieces of the page vote for a place
    pos = {}
    for i in range(len(sef) - 3):
        pos.setdefault(tuple(sef[i:i + 4]), i)
    votes = sorted(pos[g] for g in (tuple(pn[i:i + 4]) for i in range(len(pn) - 3)) if g in pos)
    if not votes:
        return pw, [False] * len(pw), [False] * len(pw)
    lo, hi = max(0, votes[len(votes) // 10] - 400), min(len(sef), votes[-max(1, len(votes) // 10)] + 400)
    sm = difflib.SequenceMatcher(None, pn, sef[lo:hi], autojunk=False)
    par = [False] * len(pn)
    for b in sm.get_matching_blocks():
        for i in range(b.a, b.a + b.size):
            par[i] = True
    # the order of Kohut's page is not always Sefaria's (other order of entries, Mussafia's notes moved): a word
    # also counts as parallel when it stands in a group of three words that is anywhere in Sefaria's letter
    for i in range(len(pn) - 2):
        if tuple(pn[i:i + 3]) in TRI:
            par[i] = par[i + 1] = par[i + 2] = True
    # a parallel word alone in a note of Kohut is chance: keep only the dense stretches
    dense = [par[i] and sum(par[max(0, i - WINDOW // 2):i + WINDOW // 2 + 1]) >= DENSE for i in range(len(pn))]
    keep = dense[:]
    i = 0
    while i < len(pn):
        if not dense[i]:
            j = i
            while j < len(pn) and not dense[j]:
                j += 1
            if 0 < i and j < len(pn) and j - i <= GAP:
                for k in range(i, j):
                    keep[k] = True
            i = j
        else:
            i += 1
    return pw, keep, dense


def reviewed(leaf):
    for f in sorted((ROOT / "data" / "he").glob("part-*.he.txt")):
        t = f.read_text(encoding="utf-8")
        m = re.search(r"\{page:l%d\}(.*?)(\{page:l\d+\}|\Z)" % leaf, t, re.S)
        if m:
            body = re.sub(r"<<|>>|[「」『』☞]", " ", m.group(1))
            return [n for _, n in tokens(body)], [n for _, n in tokens(re.sub(r"‹[^›]*›", " ", body))]
    return [], []


def score(draft, target):
    sm = difflib.SequenceMatcher(None, target, draft, autojunk=False)
    hit = sum(b.size for b in sm.get_matching_blocks())
    return round(hit / max(1, len(target)), 3), round(hit / max(1, len(draft)), 3)


if __name__ == "__main__":
    import config as C
    key = dict((h, k) for h, _, k in C.LETTERS)["ח"]
    sef = sefaria_words(key)
    for leaf in [int(x) for x in sys.argv[1:]]:
        pw, keep, dense = split(leaf, sef)
        out, open_ = [], False
        for (w, _), k, d in zip(pw, keep, dense):
            if not k:
                if open_:
                    out.append("⟩"); open_ = False
                continue
            if not d and not open_:
                out.append("⟨"); open_ = True
            if d and open_:
                out.append("⟩"); open_ = False
            out.append(w)
        (OCR / f"l{leaf}.split.txt").write_text(" ".join(out), encoding="utf-8")
        draft = [n for (_, n), k in zip(pw, keep) if k]
        full, no_refs = reviewed(leaf)
        r1, p1 = score(draft, full)
        r2, p2 = score(draft, no_refs)
        ra, pa = score([n for _, n in pw], full)
        print(json.dumps({"leaf": leaf, "page_words": len(pw), "kept": len(draft), "reviewed_words": len(full),
                          "split": {"recall": r1, "precision": p1}, "split_vs_text_without_refs": {"recall": r2, "precision": p2},
                          "whole_page": {"recall": ra, "precision": pa},
                          "marked_stretches": sum(1 for x in out if x == "⟨")}, ensure_ascii=False))
