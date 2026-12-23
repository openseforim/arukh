"""The Geonic commentary on Mishnah Tohorot (J. N. Epstein's edition, Berlin 1924), beside the entries of a part.

Nathan often takes his words on Mishnah Tohorot from it. Its text is not in the repository: `build` makes a private working
file (data/work/geonic.json, not in git) from the text layer of the scan HebrewBooks 69850 (<scans>/pdf).

  py -3.13 -I scripts/geonic.py build
  py -3.13 -I scripts/geonic.py part 119              each row that quotes Mishnah Tohorot: the words that both have
  py -3.13 -I scripts/geonic.py ref "Kelim 11:3" [words]   the text of the pages for a reference (with words: only around them)
  py -3.13 -I scripts/geonic.py find "<words>"        the words in the whole commentary

What to know: the text layer has reading errors (ט for מ, ם for פ and others): read a word on the scan (the PDF page is
given) before a note quotes it. The matching allows one wrong letter in a word. [notes] = Epstein's footnotes: they quote the Arukh
themselves, so they do not show that Nathan used the commentary. The references are those of the page heads: a page covers all from its
first to the first of the next page. Pages 148-152 are a second manuscript, parallel to pages 10-22."""
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT.parent / "openseforim-scans" / "scans" / "arukh" / "pdf" / "Hebrewbooks_org_69850.pdf"
OUT = ROOT / "data" / "work" / "geonic.json"
SHIFT = 12      # PDF index = printed page + 12
TRACTATES = ["Kelim", "Oholot", "Negaim", "Parah", "Niddah", "Mikvaot", "Tohorot", "Makhshirin", "Zavim", "Yadayim", "Tevul Yom", "Uktzin"]
# The first reference of each page, read from the page heads (23-Dec-2026): tractate, first page, the references.
HEADS = [("Kelim", 7, "1.1 1.2 2.2 2.3 2.5 2.6 2.8 3.6 5.1 5.10 8.3 9.8 10.2 10.6 11.3 11.3 11.4 11.7 11.8 12.3 12.8 12.8 13.2 13.2 13.4 "
          "13.5 13.6 13.8 14.3 14.4 14.8 15.2 15.2 15.6 15.6 16.1 16.2 16.3 16.4 16.5 16.7 16.7 16.7 17.5 18.2 18.3 19.3 20.1 20.3 20.7 "
          "21.1 21.2 21.2 21.2 21.2 22.3 23.1 23.2 24.1 24.9 24.17 25.4 26.3 26.3 27.6 28.3 28.8 29.1 29.1 29.1 29.3 29.7 30.1 30.4"),
         ("Oholot", 81, "1.3 1.8 2.2 3.7 6.1 7.2 8.1 8.2 9.15 13.1 15.1 17.3 18.1 18.8"),
         ("Negaim", 95, "2.1 6.7 9.1 11.7 11.10 12.4 13.2 14.6"),
         ("Parah", 103, "1.3 3.3 6.5 9.2 11.2 11.9 12.8 12.9"),
         ("Niddah", 111, "2.5 3.2 4.1 5.1 9.6 9.7 10.7"),
         ("Mikvaot", 118, "2.8 4.3 5.6 6.11 8.4 9.2 9.4 10.1"),
         ("Tohorot", 126, "1.4 9.8"), ("Makhshirin", 128, "1.3 5.7 5.9 6.5"),
         ("Zavim", 132, "3.1 4.1 4.2 5.12"), ("Yadayim", 136, "4.6"), ("Tevul Yom", 137, "1.3 4.2"),
         ("Uktzin", 139, "1.3 1.8 2.2 2.5 2.6 3.2 3.8")]
ALIAS = {"Oktzin": "Uktzin", "Nega'im": "Negaim", "Mikva'ot": "Mikvaot", "Teharot": "Tohorot", "Ohalot": "Oholot"}
REF = re.compile(r"\b(" + "|".join(map(re.escape, TRACTATES + list(ALIAS))) + r") (\d+):(\d+)(?!\d|[ab])")


def starts():
    out = []
    for t, first, refs in HEADS:
        for k, r in enumerate(refs.split()):
            c, m = r.split(".")
            out.append((first + k, (TRACTATES.index(t), int(c), int(m))))
    assert [p for p, _ in out] == list(range(7, 146)), "a page is missing in HEADS"
    assert all(a[1] <= b[1] for a, b in zip(out, out[1:])), "the references do not go up"
    return out


S = starts()


def pages_of(tractate, ch, m):
    r = (TRACTATES.index(ALIAS.get(tractate, tractate)), ch, m)
    ends = [b for _, b in S[1:]] + [(99, 0, 0)]
    return [p for (p, a), b in zip(S, ends) if a <= r <= b]


def letters(w):
    return re.sub(r"[^\u05D0-\u05EA]", "", re.sub(r"[\u0591-\u05C7]", "", w))


def words(s):
    return [w for w in (letters(x) for x in re.sub("\u05BE", " ", s).split()) if w]


def foot(ys):
    """Where the footnotes begin: after a gap, and from there the lines stand closer together (about 14 points, the text 17)."""
    lines = []
    for y in ys:
        if not lines or y - lines[-1] > 5:
            lines.append(y)
    gaps = [b - a for a, b in zip(lines, lines[1:])]
    best = (0, 10 ** 6)
    for k in range(1, len(gaps) - 1):
        up, down = sorted(gaps[:k]), sorted(gaps[k + 1:])
        gain = up[len(up) // 2] - down[len(down) // 2]
        if gaps[k] > 17.5 and gain > 1:
            best = max(best, (gaps[k] + 4 * gain, lines[k + 1]))
    return best[1]


def build():
    import pymupdf
    doc, out = pymupdf.open(PDF), {}
    for p in [*range(1, 146), *range(148, 153)]:
        spans = [(ln["bbox"][1], sp["text"]) for b in doc[p + SHIFT].get_text("dict")["blocks"]
                 for ln in b.get("lines", []) for sp in ln["spans"] if ln["bbox"][1] > 62 and letters(sp["text"])]
        spans.sort(key=lambda x: x[0])      # (a stable sort: the order inside a line stays)
        cut = foot(sorted(y for y, _ in spans))
        text, notes = [w for y, w in spans if y < cut], [w for y, w in spans if y >= cut]
        out[p] = {k: re.sub(r"\s+", " ", " ".join(v)).strip() for k, v in (("text", text), ("notes", notes))}
    OUT.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    print(len(out), "pages,", sum(len(words(x["text"])) for x in out.values()), "words of text ->", OUT)


def load():
    if not OUT.exists():
        build()
    return {int(k): v for k, v in json.loads(OUT.read_text(encoding="utf-8")).items()}


def like(a, b):
    """The same word, with ו and י free and, from four letters on, one other letter."""
    if a == b:
        return True
    x, y = re.sub("[וי]", "", a), re.sub("[וי]", "", b)
    if x == y and len(x) > 1:
        return True
    return len(a) == len(b) >= 4 and sum(p != q for p, q in zip(a, b)) == 1


def runs(n, g, least=3):
    """Runs of words that both texts have, in any place: [(length, place in n, place in g)]."""
    found, i = [], 0
    while i < len(n):
        best = (0, 0)
        for j in range(len(g)):
            if like(n[i], g[j]):
                k = 1
                while i + k < len(n) and j + k < len(g) and like(n[i + k], g[j + k]):
                    k += 1
                best = max(best, (k, j))
        if best[0] >= least:
            found.append((best[0], i, best[1]))
            i += best[0]
        else:
            i += 1
    return found


def part(num):
    data = load()
    he = (ROOT / "data" / "he" / f"part-{num:02d}.he.txt").read_text(encoding="utf-8").split("\n")
    en = (ROOT / "data" / "en" / f"part-{num:02d}.en.txt").read_text(encoding="utf-8").split("\n")
    row = 0
    for h, e in zip(he, en):
        if not h.strip():
            continue
        row += 1
        refs = sorted(set(REF.findall(e)))
        if not refs:
            continue
        n = words(re.sub(r"‹[^›]*›|\{page:[^}]*\}|「[^」]*」", " ", h))
        head = re.search(r"\*([^*]+)\*", e)
        print(f"\n## row {row} {head.group(1) if head else ''}")
        seen = set()
        for t, c, m in refs:
            ps = pages_of(t, int(c), int(m))
            print(f"  {t} {c}:{m}: page {', '.join(map(str, ps)) or 'none'}" + (f" (PDF page {ps[0] + SHIFT + 1})" if ps else ""))
            for p in ps:
                if p in seen:
                    continue
                seen.add(p)
                raw = [w for w in data[p]["text"].split() if letters(w)]
                got = runs(n, [letters(w) for w in raw])
                total = sum(r[0] for r in got)
                if total < 6:
                    continue
                # the densest place: the runs that stand near the longest one
                far = max(got)
                near = [r for r in got if abs(r[2] - far[2]) < 70]
                a, b = max(0, min(r[2] for r in near) - 6), max(r[2] + r[0] for r in near) + 12
                print(f"    p. {p}: {sum(r[0] for r in near)} words in {len(near)} runs: " + " | ".join(" ".join(n[i:i + k]) for k, i, _ in near))
                print("      Geonic: … " + " ".join(raw[a:b]) + " …")


def around(text, ask, width=45):
    raw = [w for w in text.split() if letters(w)]
    g, q = [letters(w) for w in raw], words(ask)
    best = max(range(len(g)), key=lambda j: sum(like(a, b) for a, b in zip(q, g[j:j + len(q)])), default=0)
    score = sum(like(a, b) for a, b in zip(q, g[best:best + len(q)]))
    ratio = max([SequenceMatcher(None, " ".join(q), " ".join(g[best:best + len(q)])).ratio()]) if g else 0
    return score, ratio, " ".join(raw[max(0, best - width):best + width])


def main():
    a = sys.argv[1:]
    if a[:1] == ["build"]:
        build()
    elif a[:1] == ["part"] and len(a) == 2:
        part(int(a[1]))
    elif a[:1] == ["ref"] and len(a) > 1:
        m = REF.search(a[1])
        if not m:
            sys.exit("write the reference like this: \"Kelim 11:3\"")
        data = load()
        for p in pages_of(m[1], int(m[2]), int(m[3])):
            for k in ("text", "notes"):
                if len(a) > 2:
                    s, _, t = around(data[p][k], " ".join(a[2:]))
                    if s:
                        print(f"p. {p} (PDF page {p + SHIFT + 1}) [{k}] {s} word(s): … {t} …")
                else:
                    print(f"p. {p} (PDF page {p + SHIFT + 1}) [{k}] {data[p][k]}\n")
    elif a[:1] == ["find"] and len(a) > 1:
        q = words(" ".join(a[1:]))
        hits = [(*around(v[k], " ".join(a[1:]), 20), p, k) for p, v in load().items() for k in ("text", "notes")]
        for s, r, t, p, k in sorted(hits, key=lambda x: (-x[0], x[4], x[3]))[:8]:
            if s >= max(1, len(q) - 1):
                print(f"p. {p} (PDF page {p + SHIFT + 1}) [{k}] {s} of {len(q)} words: … {t} …")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
