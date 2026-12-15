"""Build the Arukh reader: docs/part-NN.html per part (one letter or a run of entries), docs/index.html,
docs/background.html (if BACKGROUND.md is there), docs/work.json. Settings: scripts/config.py.

  py -3.13 -I scripts/build_site.py

Hebrew: data/he/part-NN.he.txt, one block per row (a blank line between blocks):
  '# text'        a heading
  '<<word>> text' an entry: the headword, then Nathan's text as Kohut prints it
  '☞ '            at the start: an entry of Mussafia's own
  '(א"ב …)'       Mussafia's addition, in place (shown in its own colour)
  '‹ref›'         Kohut's reference to the source (shown in small type)
  '{page:l1087}'  where leaf 1087 of the scan begins
English: data/en/part-NN.en.txt, one block per Hebrew block; ⚠n = uncertain, explained in data/en/part-NN.notes.json.
Printed page numbers: data/pages.json (leaf -> page as printed)."""
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import cite, oslib, talmud_seg  # noqa: E402  (the shared build kit, openseforim/kit)

DOCS = ROOT / "docs"
e = html.escape
TOK = re.compile(r"\{page:(l\d{4})\}")
PARTS = C.PARTS
PRINTED = json.loads((ROOT / "data" / "pages.json").read_text(encoding="utf-8")) if (ROOT / "data" / "pages.json").exists() else {}
HEAD = oslib.HEAD_OWN_CSS


def page_label(stem):
    return PRINTED.get(stem) or f"leaf {int(stem[1:])}"


def scan_box(m):
    stem = m.group(1)
    lab = page_label(stem)
    return (f'<a class="scanlink" href="{C.scan_url(stem)}" data-scan-img="scans/{stem}.jpg" '
            f'data-scan-label="p. {lab}" title="Page {lab} ({C.SCAN_NAME})">p. {lab}</a>')


def balanced_musaf(text, start='(א"ב'):
    """Wrap each '(א"ב …)' (Hebrew) or '(Benjamin [Mussafia] adds: …)' (English), with nested parentheses, in a span."""
    out, i = [], 0
    while True:
        j = text.find(start, i)
        if j < 0:
            out.append(text[i:]); break
        depth, k = 0, j
        while k < len(text):
            if text[k] == "(":
                depth += 1
            elif text[k] == ")":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        out.append(text[i:j]); out.append('<span class="musaf">' + text[j:k + 1] + "</span>")
        i = k + 1
    return "".join(out)


def fmt_he(text):
    out = e(text, quote=False)
    out = re.sub(r"&lt;&lt;(.+?)&gt;&gt;", r'<b class="hw">\1</b>', out)
    out = out.replace("‹", '<span class="kref">(').replace("›", ")</span>")
    # Kohut's corrections of Nathan's words, as he prints them: 「…」 = ( ) to delete, 『…』 = [ ] to add
    out = re.sub(r"「(.+?)」", r'<span class="kdel" title="Kohut: delete">(\1)</span>', out)
    out = re.sub(r"『(.+?)』", r'<span class="kadd" title="Kohut: add"><bdi>[\1]</bdi></span>', out)
    out = balanced_musaf(out)
    out = re.sub(r"^☞\s*", '<span class="hand" title="An entry of Mussafia">☞</span> ', out)
    return TOK.sub(scan_box, out)


def fmt_en(text):
    text = cite.link_outside_osv(oslib.italics(e(text, quote=False)), "")
    text = balanced_musaf(text, "(Benjamin [Mussafia] adds:")
    text = re.sub(r"\[(?!Mussafia\])([^\]]+)\]", r'<span class="ref">[\1]</span>', text)
    return re.sub(r"\s*⚠(\d+)", r' <a class="warn" href="#n\1" id="r\1" title="uncertain rendering">⚠\1</a>', text)


def slugify(text):
    """A short ASCII address for an entry from its transliterated headword: "Ḥelek" -> "helek"."""
    s = unicodedata.normalize("NFKD", text)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s.replace("'", "").replace("’", "")).strip("-")


SEG_REPORT = {}   # row -> the Talmud segment matches (printed with --seg-report)
SEG_STATS = {}
ENTRIES = []   # (part, slug, Hebrew headword, transliteration) for the list on the index page


def entry_slug(en_block, used):
    m = re.match(r"(?:\(Mussafia's entry\)\s*)?\*([^*]+)\*", en_block)
    if not m:
        return None, None
    base = slugify(m.group(1))
    slug, k = base, 2
    while slug in used:
        slug, k = f"{base}-{k}", k + 1
    used.add(slug)
    return slug, m.group(1)


def part_page(num):
    title, subtitle, vol, leaves = PARTS[num]
    he = oslib.read_blocks(ROOT / "data" / "he" / f"part-{num:02d}.he.txt")
    en = oslib.read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    warn = json.loads((ROOT / "data" / "en" / f"part-{num:02d}.notes.json").read_text(encoding="utf-8"))
    if len(he) != len(en):
        sys.exit(f"part {num}: Hebrew {len(he)} rows, English {len(en)}")
    found = [m.group(1) for m in TOK.finditer(" ".join(he))]
    want = [f"l{x}" for x in leaves]
    if found != want:
        sys.exit(f"part {num}: page marks {found}, expected {want}")
    for stem in want:
        if not (DOCS / "scans" / f"{stem}.jpg").exists():
            sys.exit(f"part {num}: no page image docs/scans/{stem}.jpg; run scripts/make_scans.py")
    marks = set(re.findall(r"⚠(\d+)", " ".join(en)))
    if marks - set(warn):
        sys.exit(f"part {num}: notes missing for ⚠{sorted(marks - set(warn))}")
    rows, cur, used = [], None, set()
    segs = oslib.seg_rows(ROOT, num)
    sef_sec, sef_map = getattr(C, "SEFARIA", {}).get(num, (None, {}))
    for i, (h, x) in enumerate(zip(he, en), 1):
        raw = h
        head = h.startswith("#")
        if head:
            h = h.lstrip("# ").strip()
        starts = TOK.findall(h)
        pg = ([cur] if cur and not h.lstrip().startswith("{page:") else []) + starts
        cur = starts[-1] if starts else cur
        nums = [page_label(s) for s in pg] if pg else []
        hw = re.search(r"<<(.+?)>>", h)
        lab = (f"entry {hw.group(1)}" if hw else f"row {i}") + (
            (f", p. {nums[0]}" if len(nums) == 1 else f", pp. {nums[0]}–{nums[-1]}") if nums else "")
        cls = "row head" if head else "row"
        sg = None if head else segs.get(f"u{i}")
        if sg and (sg["he"] != oslib.seg_hash(raw) or sg["en"] != oslib.seg_hash(x)):
            print(f"part {num}: row u{i} changed since it was aligned; shown as one paragraph (run scripts/seg_align.py)")
            sg = None
        if sg:  # the sentence view: Hebrew and English pieces with the same number (data/seg, scripts/seg_align.py)
            hp, ep = oslib.seg_split(raw, sg["he_cuts"]), oslib.seg_split(x, sg["en_cuts"])
            he_html = " ".join(f'<span class="s" data-s="{k}">{fmt_he(s)}</span>' for k, s in enumerate(hp, 1))
            en_html = " ".join(f'<span class="s" data-s="{k}">{fmt_en(s)}</span>' for k, s in enumerate(ep, 1))
            cls += " segd"
        else:
            he_html, en_html = fmt_he(h), fmt_en(x)
        if not head:  # Talmud links to the segment of Nathan's quotation (oskit.talmud_seg); here, and not only in
            # the post-build pass, because the raw text has Kohut's references apart (‹…›), and they must not match
            en_html = talmud_seg.point(en_html, raw, SEG_STATS, SEG_REPORT.setdefault(f"{num}|{i}", []))
        slug, translit = (None, None) if head else entry_slug(x, used)
        anchor = ""
        if slug:
            anchor = f'<a class="anc" id="{slug}" aria-hidden="true"></a>'
            ENTRIES.append((num, slug, re.sub(r"[\u0591-\u05C7]", "", hw.group(1)) if hw else "", translit))
        if i in sef_map:
            ref = f"Sefer HeArukh, {sef_sec} {sef_map[i]}"
            badge = (f' <a class="sef-entry" href="{C.SEFARIA_URL.format(sec=sef_sec.replace(" ", "_"), n=sef_map[i])}"'
                     f' title="{e(ref)}: the same entry in the Lublin print, on Sefaria">Sefaria</a>')
            # in a sentence row the reader rebuilds the row from the pieces: the badge goes inside the last piece
            en_html = en_html[:-len("</span>")] + badge + "</span>" if sg else en_html + badge
        rows.append(f'{anchor}<div class="{cls}" id="u{i}" data-label="{e(lab)}"><a class="ln" href="#u{i}">{i}</a>'
                    f'<p class="en">{en_html}</p><p class="he" lang="he" dir="rtl">{he_html}</p></div>')
    warn_rows = "\n".join(f'<li id="n{k}"><a href="#r{k}">⚠{k}</a> <span lang="he" dir="rtl" class="he-inline">{e(v["he"])}</span>'
                          f' — {cite.link(oslib.italics(e(v["note"], quote=False)))}</li>' for k, v in warn.items())
    pages = [page_label(f"l{x}") for x in leaves]
    page = HEAD.format(title=f"{e(title)} — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Part {num}</span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>{e(title)}</h1>
<p class="sub">{e(subtitle)}</p>
<details class="about"><summary>About this text</summary>
<p class="meta">Kohut's edition, vol. {vol}, pp. {pages[0]}–{pages[-1]}. One row is one entry of Nathan. The
headword is in bold; <span class="musaf">Mussafia's additions</span> (<span lang="he" dir="rtl">א"ב</span>,
"Benjamin says") are in their own colour; Kohut's references to the sources are in small type in the Hebrew and in
<span class="ref">[gray brackets]</span> in the English. Not given: the entries that Kohut added, his etymologies
and his notes (see the scan). Boxes marked "p. N" in the Hebrew show where a printed page begins; they link to
{C.SCAN_NAME}, and the <b>Scan</b> button at the top shows the page beside the text.
<a class="warn" href="#notes">⚠</a> marks an uncertain rendering or reading. The Hebrew was read from the scan;
spelling and abbreviations are as printed.</p>
</details>
</header>
<main class="prose">
{chr(10).join(rows)}
</main>
<footer id="notes">
{('<h2>Uncertain renderings</h2>' + chr(10) + '<ul class="notes">' + chr(10) + warn_rows + chr(10) + '</ul>') if warn_rows else ''}
<nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span></nav>
</footer>
</body>
</html>
"""
    (DOCS / f"part-{num:02d}.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/part-{num:02d}.html: {len(he)} rows")


def main():
    DOCS.mkdir(exist_ok=True)
    for k in sorted(PARTS):
        part_page(k)
    items = "\n".join(f'<li><a href="part-{p:02d}.html#{s}"><span lang="he" dir="rtl">{e(h)}</span> '
                        f'<i>{e(t)}</i></a></li>' for p, s, h, t in ENTRIES)
    entries = f'<h2 id="entries">Entries</h2>\n<ul class="entries">\n{items}\n</ul>' if ENTRIES else ""
    oslib.index_page(ROOT, DOCS, C, oslib.toc_parts(PARTS, C.REST) + entries)
    oslib.background_page(ROOT, DOCS, C)
    oslib.work_json(DOCS, C.WORK)
    g = SEG_STATS.get
    print(f"Talmud links: Bavli {g('bt links', 0)}, to a segment {g('bt segment', 0)}; "
          f"Yerushalmi {g('jt links', 0)}, to a segment {g('jt segment', 0)}")
    if "--seg-report" in sys.argv:
        for row, lines in SEG_REPORT.items():
            for ln in lines:
                print(f"  row {row}: {ln}")


if __name__ == "__main__":
    main()
    oslib.postbuild(C.WORK["slug"], DOCS)
