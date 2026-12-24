"""Build the Arukh reader: docs/part-NN.html per part (a letter, or a run of pages of a long letter), docs/index.html,
docs/background.html (if BACKGROUND.md is there), docs/work.json. Settings: scripts/config.py.

  py -3.13 -I scripts/build_site.py

Hebrew: data/he/part-NN.he.txt, one block per row (a blank line between blocks):
  '# text'        a heading
  '<<word>> text' an entry: the headword, then Nathan's text as Kohut prints it
  '☞ '            at the start: an entry of Mussafia's own
  '(א"ב …)'       Mussafia's addition, in place (shown in its own colour)
  '‹ref›'         Kohut's reference to the source (shown in small type)
  '{page:l1087}'  where leaf 1087 of the scan begins (the Scan panel shows docs/scans/l1087.png, made by
                  scripts/make_scans.py; without that file it loads the image of archive.org)
English: data/en/part-NN.en.txt, one block per Hebrew block; ⚠n = uncertain, explained in data/en/part-NN.notes.json.
Printed page numbers: data/pages.json (leaf -> page as printed). The same entries in Sefaria's text:
data/sefaria/part-NN.json. The parts and their letters: PARTS in scripts/config.py; a part whose files are not there
yet is passed over with a line on the screen. The title of a part and its leaves are read from its text."""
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
import talmud_index  # noqa: E402
from oskit import cite, oslib, talmud_seg  # noqa: E402  (the shared build kit, openseforim/kit)

DOCS = ROOT / "docs"
e = html.escape
TOK = re.compile(r"\{page:(l\d+)\}")     # the leaf has two digits in vol. 1, three in vol. 2, four from vol. 3 on
PARTS = C.PARTS
PRINTED = json.loads((ROOT / "data" / "pages.json").read_text(encoding="utf-8")) if (ROOT / "data" / "pages.json").exists() else {}
HEAD = oslib.HEAD_OWN_CSS


def page_label(stem):
    return PRINTED.get(stem) or f"leaf {int(stem[1:])}"


def scan_box(m):
    return scan_mark(m.group(1))


def scan_mark(stem):
    lab = page_label(stem)
    own = next((f"scans/{stem}.{x}" for x in ("png", "webp") if (DOCS / "scans" / f"{stem}.{x}").exists()), None)
    img = f'data-scan-img="{own}" ' if own else ""      # else the panel takes the archive.org image
    return (f'<a class="scanlink" href="{C.scan_url(stem)}" {img}'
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


def head_plain(text):
    """A headword as plain text (labels, titles): without the words that Kohut deletes, with those that he adds."""
    text = re.sub(r"『צ\"ל ", "『", re.sub(r"「[^」]*」", "", text))
    return " ".join(re.sub("[「」『』]", "", text).split())


def fmt_he(text):
    out = e(text, quote=False)
    out = re.sub(r"&lt;&lt;(.+?)&gt;&gt;", r'<b class="hw">\1</b>', out)
    out = out.replace("‹", '<span class="kref">(').replace("›", ")</span>")
    # Kohut's corrections of Nathan's words, as he prints them: 「…」 = ( ) to delete, 『…』 = [ ] to add
    out = re.sub(r"「(.+?)」", r'<span class="kdel" title="Kohut: delete">(\1)</span>', out)
    out = re.sub(r"『(.+?)』", r'<span class="kadd" title="Kohut: add"><bdi>[\1]</bdi></span>', out)
    out = balanced_musaf(out)
    out = re.sub(r"^☞\s*", HAND, out)
    return TOK.sub(scan_box, out)


# The mark of an entry of Mussafia's own. The hand points left, to the headword, because the Hebrew runs from right to
# left; style.css draws it as a solid shape (the character of the fonts is too thin on a coarse screen).
HAND = '<span class="hand" title="An entry of Mussafia">☜</span> '


def hand_to_headword(he_html):
    """Put the hand directly before the headword: after the page box and the Sefaria badge, not between them."""
    if HAND not in he_html:
        return he_html
    he_html = he_html.replace(HAND, "", 1)
    k = he_html.find('<b class="hw">')
    if k < 0:
        sys.exit("an entry of Mussafia has no headword, so the hand has no place: " + he_html[:200])
    return he_html[:k] + HAND + he_html[k:]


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


def bare(text):
    return re.sub(r"[\u0591-\u05C7]", "", head_plain(text) or text)


INFO = {}   # part -> title, subtitle, leaves ... (part_info)


def part_info(num):
    """What the text of a part says about it: its leaves, its first and last headword, its title."""
    if num in INFO:
        return INFO[num]
    letter, vol, first_leaf = PARTS[num]
    he = oslib.read_blocks(ROOT / "data" / "he" / f"part-{num:02d}.he.txt")
    marks = [int(m.group(1)[1:]) for m in TOK.finditer(" ".join(he))]
    entries = [b for b in he if not b.startswith("#")]
    # the first entry starts lower on its page: the page has no mark in this part
    leaves = marks if TOK.match(entries[0].lstrip("☞ ")) else [first_leaf] + marks
    if leaves != C.leaf_run(first_leaf, leaves[-1]):
        sys.exit(f"part {num}: page marks {marks}; expected the leaves from {first_leaf} on, in order")
    if letter == C.END:
        INFO[num] = {"letter": letter, "vol": vol, "leaves": leaves, "first": "", "last": "", "seq": 1, "of": 1, "n_entries": 0,
                     "title": "Nathan's closing poems", "subtitle": "The two poems that Nathan of Rome wrote at the end of his book"}
        return INFO[num]
    heads = [bare(m.group(1)) for b in entries for m in [re.search(r"<<(.+?)>>", b)] if m]
    sibs = sorted(k for k, v in PARTS.items() if v[0] == letter)
    name = C.LETTER_NAME[letter]
    seq = sibs.index(num) + 1
    INFO[num] = {"letter": letter, "vol": vol, "leaves": leaves, "first": heads[0], "last": heads[-1], "seq": seq,
                 "of": len(sibs), "n_entries": len(heads),
                 "title": f"The letter {name}" + (f", part {seq}" if len(sibs) > 1 else ""),
                 "subtitle": f"Nathan's entries of the letter {letter}, from {heads[0]} to {heads[-1]}, with the "
                             f"additions of Benjamin Mussafia"}
    return INFO[num]


def part_nav(num):
    """The parts of the same letter, and the letters before and after, for the foot of a part page."""
    info = part_info(num)
    sibs = [k for k in sorted(READY) if PARTS[k][0] == info["letter"]]
    if len(sibs) < 2:
        return ""
    links = " · ".join(f"<b>{part_info(k)['seq']}</b>" if k == num else
                       f'<a href="part-{k:02d}.html" title="{e(part_info(k)["first"])}–{e(part_info(k)["last"])}">'
                       f'{part_info(k)["seq"]}</a>' for k in sibs)
    return f'<p class="letter-parts">The letter {C.LETTER_NAME[info["letter"]]}, parts: {links}</p>'


ABOUT_ENTRIES = """Kohut's edition, vol. {vol}, pp. {first}–{last}. One row is one entry of Nathan. The
headword is in bold; <span class="musaf">Mussafia's additions</span> (<span lang="he" dir="rtl">א"ב</span>,
"Benjamin says") are in their own colour, and a hand <span class="hand">☜</span> stands before an entry that is all
his; Kohut's references to the sources are in small type in the Hebrew and in
<span class="ref">[gray brackets]</span> in the English. Not given: the entries that Kohut added, his etymologies
and his notes (see the scan)."""


def part_page(num):
    info = part_info(num)
    title, subtitle, vol, leaves = info["title"], info["subtitle"], info["vol"], info["leaves"]
    he = oslib.read_blocks(ROOT / "data" / "he" / f"part-{num:02d}.he.txt")
    en = oslib.read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    warn = json.loads((ROOT / "data" / "en" / f"part-{num:02d}.notes.json").read_text(encoding="utf-8"))
    if len(he) != len(en):
        sys.exit(f"part {num}: Hebrew {len(he)} rows, English {len(en)}")
    want = [f"l{x}" for x in leaves]
    marks = set(re.findall(r"⚠(\d+)", " ".join(en)))
    if marks - set(warn):
        sys.exit(f"part {num}: notes missing for ⚠{sorted(marks - set(warn))}")
    rows, cur, used = [], want[0], USED_SLUGS
    segs = oslib.seg_rows(ROOT, num)
    sef_file = ROOT / "data" / "sefaria" / f"part-{num:02d}.json"
    sef = json.loads(sef_file.read_text(encoding="utf-8")) if sef_file.exists() else {"section": None, "rows": {}}
    sef_sec, sef_map = sef["section"], {int(k): v for k, v in sef["rows"].items()}
    # "inside": Nathan's entry stands inside a longer entry of Sefaria's text (the Lublin print), under another number
    sef_in = {int(k): v for k, v in sef.get("inside", {}).items()}
    first_entry = next(k for k, h in enumerate(he, 1) if not h.startswith("#"))
    for i, (h, x) in enumerate(zip(he, en), 1):
        raw = h
        head = h.startswith("#")
        if head:
            h = h.lstrip("# ").strip()
        starts = TOK.findall(h)
        pg = ([cur] if cur and not h.lstrip("☞ ").startswith("{page:") else []) + starts
        cur = starts[-1] if starts else cur
        nums = [page_label(s) for s in pg] if pg else []
        hw = re.search(r"<<(.+?)>>", h)
        lab = (f"entry {head_plain(hw.group(1))}" if hw else f"row {i}") + (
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
            ENTRIES.append((num, slug, bare(hw.group(1)) if hw else "", translit))
        if not head:
            talmud_index.add(en_html, f"part-{num:02d}.html#{slug or f'u{i}'}", bare(hw.group(1)) if hw else f"row {i}", translit)
        if i == first_entry and not TOK.match(raw.lstrip("☞ ")):
            # the page begins in the part before, so the text has no mark here: show the page where the entry starts
            k = he_html.index(">") + 1 if sg else 0
            he_html = he_html[:k] + scan_mark(want[0]) + " " + he_html[k:]
        if i in sef_map or i in sef_in:
            sef_n = sef_map.get(i) or sef_in[i]
            ref = f"Sefer HeArukh, {sef_sec} {sef_n}"
            what = "the same entry" if i in sef_map else "this text is inside that entry"
            badge = (f'<a class="sef-entry" href="{C.SEFARIA_URL.format(sec=sef_sec.replace(" ", "_"), n=sef_n)}"'
                     f' lang="en" dir="ltr" title="{e(ref)}: {what} in the Lublin print, on Sefaria">Sefaria</a> ')
            # at the start of the entry (owner, 16-Dec-2026), and before the Hebrew, not the English: Sefaria has only
            # the Hebrew (owner, 17-Dec-2026). In a sentence row the reader rebuilds the row from the pieces: the
            # badge goes inside the first piece
            k = he_html.index(">") + 1 if sg else 0
            he_html = he_html[:k] + badge + he_html[k:]
        he_html = hand_to_headword(he_html)
        rows.append(f'{anchor}<div class="{cls}" id="u{i}" data-label="{e(lab)}"><a class="ln" href="#u{i}">{i}</a>'
                    f'<p class="en">{en_html}</p><p class="he" lang="he" dir="rtl">{he_html}</p></div>')
    if any("{page:" in r for r in rows):      # a mark that the pattern did not read would show as text
        sys.exit(f"part {num}: a page mark was left in the text (see TOK)")
    warn_rows = "\n".join(f'<li id="n{k}"><a href="#r{k}">⚠{k}</a> <span lang="he" dir="rtl" class="he-inline">{fmt_he(v["he"])}</span>'
                          f' — {cite.link(oslib.italics(e(v["note"], quote=False).replace("‹", "(").replace("›", ")")))}</li>' for k, v in warn.items())
    pages = [page_label(f"l{x}") for x in leaves]
    about = (f"""Kohut's edition, vol. {vol}, pp. {pages[0]}–{pages[-1]}. One row is one verse. Not given: Kohut's notes on the
readings of the manuscripts (see the scan).""" if info["letter"] == C.END else ABOUT_ENTRIES.format(vol=vol, first=pages[0], last=pages[-1]))
    page = HEAD.format(title=f"{e(title)} — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All letters</a> · {e(title)}</span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>{e(title)}</h1>
<p class="sub">{e(subtitle)}</p>
{part_nav(num)}
<details class="about"><summary>About this text</summary>
<p class="meta">{about} Boxes marked "p. N" in the Hebrew show where a printed page begins; they link to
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
{part_nav(num)}
<nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All letters</a></span></nav>
</footer>
</body>
</html>
"""
    (DOCS / f"part-{num:02d}.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/part-{num:02d}.html: {len(he)} rows")


# The lookup box of the index page: type a headword (Hebrew, points or not) or its transliteration (marks or not).
FIND = """<p class="hw-find"><label>Find an entry: <input id="hw-find" type="search" autocomplete="off" spellcheck="false"
placeholder="דבש or devash" dir="auto"></label> <span id="hw-count"></span></p>
<script>
(function () {
  var box = document.getElementById('hw-find'), count = document.getElementById('hw-count');
  function norm(s) { return s.normalize('NFKD').replace(/[\\u0300-\\u036f\\u0591-\\u05c7'’ʿʾ\\-]/g, '').toLowerCase().trim(); }
  var lists = Array.prototype.slice.call(document.querySelectorAll('details.entry-list'));
  var items = lists.map(function (d) {
    return Array.prototype.map.call(d.querySelectorAll('li'), function (li) { return [li, norm(li.textContent)]; }); });
  box.addEventListener('input', function () {
    var q = norm(box.value), n = 0;
    lists.forEach(function (d, i) {
      var hit = 0;
      items[i].forEach(function (p) { var ok = !q || p[1].indexOf(q) >= 0; p[0].hidden = !ok; if (ok) hit++; });
      d.hidden = !!q && !hit; d.open = !!q && hit > 0; n += hit;
    });
    count.textContent = q ? (n === 1 ? '1 entry' : n + ' entries') : '';
  });
  box.addEventListener('keydown', function (ev) {
    if (ev.key !== 'Enter') return;
    for (var i = 0; i < items.length; i++) for (var j = 0; j < items[i].length; j++)
      if (!items[i][j][0].hidden && !lists[i].hidden) { location.href = items[i][j][0].querySelector('a').href; return; }
  });
})();
</script>
"""
USED_SLUGS = set()   # the address of an entry is its own in the whole reader: an entry can move to another part
READY = []


def main():
    DOCS.mkdir(exist_ok=True)
    for k in sorted(PARTS):
        if all((ROOT / "data" / d / f"part-{k:02d}.{x}").exists() for d, x in
               [("he", "he.txt"), ("en", "en.txt"), ("en", "notes.json"), ("sefaria", "json")]):
            READY.append(k)
        else:
            print(f"part {k}: no text yet, passed over")
    order = {h: i for i, (h, _, _) in enumerate(C.LETTERS)}
    READY.sort(key=lambda k: (order.get(PARTS[k][0], 99), k))   # the order of the alphabet: entry addresses, contents, lists
    for k in READY:
        part_page(k)
    groups, lists = [], []
    for h, name, _ in C.LETTERS:
        ks = [k for k in READY if PARTS[k][0] == h]
        if not ks:
            continue
        inf = [part_info(k) for k in ks]
        pp = f"{page_label('l%d' % inf[0]['leaves'][0])}–{page_label('l%d' % inf[-1]['leaves'][-1])}"
        n = sum(i["n_entries"] for i in inf)
        groups.append({"title": f"{h} · The letter {name}", "open": True,
                       "desc": f"{n} entries · Kohut, vol. {inf[0]['vol']}, pp. {pp}",
                       "sections": [{"label": "", "items": [
                           {"href": f"part-{k:02d}.html", "n": i["seq"], "title": f'<span lang="he" dir="rtl">{e(i["first"])}</span>&lrm; – <span lang="he" dir="rtl">{e(i["last"])}</span>'}
                           for k, i in zip(ks, inf)]}]})
        items = "\n".join(f'<li><a href="part-{p:02d}.html#{sl}"><span lang="he" dir="rtl">{e(hw)}</span> '
                            f'<i>{e(t)}</i></a></li>' for p, sl, hw, t in ENTRIES if p in ks)
        lists.append(f'<details class="entry-list"><summary><span lang="he" dir="rtl">{h}</span> {name}: {n} entries</summary>\n'
                     f'<ul class="entries">\n{items}\n</ul></details>')
    for k in (k for k in READY if PARTS[k][0] == C.END):
        inf = part_info(k)
        groups.append({"title": inf["title"], "open": True,
                       "desc": f"Kohut, vol. {inf['vol']}, pp. {page_label('l%d' % inf['leaves'][0])}–{page_label('l%d' % inf['leaves'][-1])}",
                       "sections": [{"label": "", "items": [{"href": f"part-{k:02d}.html", "n": 1, "title": "The two poems at the end of the work"}]}]})
    talmud_index.write(DOCS, HEAD, C)
    entries = ('<h2 id="entries">Entries</h2>\n<p><a href="talmud.html">Index by Talmud page →</a> which entries quote the page you study</p>\n' + FIND + "\n".join(lists)) if lists else ""
    from oskit import toc as toc_mod
    contents = toc_mod.render(groups, note=f"{C.REST}: not yet translated. About {C.percent_done()}% of the work is done, counted in words." if C.REST else None)
    oslib.index_page(ROOT, DOCS, C, contents + entries)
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
