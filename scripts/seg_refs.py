"""Bavli links to the exact segment (15-Dec-2026, the owner's idea).

A link "Nedarim 8b" goes to the top of the page side on Sefaria; a page side has 10-30 segments. Here each Bavli
link of one page side is pointed at the segment that holds Nathan's quotation: the build finds the longest run of
words that the row's Hebrew shares with each segment of that page side (corpora\\sefaria\\Bavli). The link gets the
segment ("Nedarim.8b.5", or "8b.5-6" when the run crosses into the next segment) only when the run is at least
MIN_RUN words and no other segment has a run as long; otherwise it stays on the page side. The text of the link
does not change: segment numbers are Sefaria's, not a standard citation.
"""
import json
import re
from pathlib import Path

MIN_RUN = 3
_CACHE = {}
# The matches are saved in data/seg/bavli-segments.json ({"part|row|Tractate.8b": "5" or ""}) when the corpus is on
# disk, and read from there when it is not (the build on GitHub Actions has no corpus).
SAVED, FOUND = {}, {}


def load(root):
    f = root / "data" / "seg" / "bavli-segments.json"
    if f.exists():
        SAVED.update(json.loads(f.read_text(encoding="utf-8")))


def save(root):
    if FOUND and _bavli_dir(root):
        f = root / "data" / "seg" / "bavli-segments.json"
        f.write_text(json.dumps(dict(sorted(FOUND.items())), ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
STATS = {"links": 0, "segment": 0, "page": 0}


def _bavli_dir(root):
    for p in [root, *root.parents]:
        d = p / "corpora" / "sefaria" / "Bavli"
        if d.is_dir():
            return d
    return None


def words(s):
    """Hebrew words, normalized for matching: no tags, points, punctuation or brackets; vav and yod dropped inside
    a word (Nathan writes defectively, the Vilna print plene); final letters as ordinary letters."""
    s = re.sub(r"<[^>]+>|&nbsp;|‹[^›]*›|\{[^}]*\}", " ", s)
    s = re.sub("[־׀׃]", " ", s)
    s = re.sub("[֑-ׇ]", "", s)
    s = s.translate(str.maketrans("ךםןףץ", "כמנפצ"))
    out = []
    for w in re.findall(r"[א-ת'\"]+", s):
        w = w.replace("'", "").replace('"', "")
        if len(w) > 2:
            w = w[0] + re.sub("[וי]", "", w[1:])
        if w:
            out.append(w)
    return out


def longest_run(a, b):
    """The length of the longest common run of words of a and b."""
    best, prev = 0, [0] * (len(b) + 1)
    for x in a:
        cur = [0] * (len(b) + 1)
        for j, y in enumerate(b, 1):
            if x == y:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best = cur[j]
        prev = cur
    return best


def side_segments(root, tractate, daf, side):
    key = (tractate, daf, side)
    if key not in _CACHE:
        d = _bavli_dir(root)
        f = d / f"{tractate}.json" if d else None
        segs = []
        if f and f.exists():
            tx = json.loads(f.read_text(encoding="utf-8"))["text"]
            i = 2 * daf - 2 + (side == "b")
            if i < len(tx):
                segs = [words(x) for x in tx[i]]
        _CACHE[key] = segs
    return _CACHE[key]


LINK = re.compile(r'(<a class="ref" href="https://www\.sefaria\.org/)([A-Z][A-Za-z_]*?)\.(\d+)([ab])(")')


def point(root, en_html, he_text, report=None, where=""):
    """en_html with each single-side Bavli link pointed at its segment, where the match is clear."""
    he = words(he_text)

    def one(m):
        tractate, daf, side = m.group(2).replace("_", " "), int(m.group(3)), m.group(4)
        key = f"{where}|{m.group(2)}.{daf}{side}"
        if not _bavli_dir(root):  # no corpus (CI): use the saved match
            loc = SAVED.get(key, "")
            return f"{m.group(1)}{m.group(2)}.{daf}{side}.{loc}{m.group(5)}" if loc else m.group(0)
        segs = side_segments(root, tractate, daf, side)
        if not segs:  # not a Bavli tractate on disk (a Mishnah or Yerushalmi link has another form)
            return m.group(0)
        STATS["links"] += 1
        runs = [longest_run(he, s) for s in segs]
        best = max(runs)
        idx = [k for k, r in enumerate(runs) if r == best]
        loc = None
        if best >= MIN_RUN:
            if len(idx) == 1:
                loc = f"{idx[0] + 1}"
            elif len(idx) == 2 and idx[1] == idx[0] + 1:
                loc = f"{idx[0] + 1}-{idx[1] + 1}"
        if report is not None:
            report.append(f"{tractate} {daf}{side}: run {best} in segment(s) {[k + 1 for k in idx]} -> {loc or 'page side'}")
        FOUND[key] = loc or ""
        if not loc:
            STATS["page"] += 1
            return m.group(0)
        STATS["segment"] += 1
        return f"{m.group(1)}{m.group(2)}.{daf}{side}.{loc}{m.group(5)}"

    return LINK.sub(one, en_html)
