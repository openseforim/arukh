"""docs/talmud.html: the entries of the Arukh in the order of the Babylonian Talmud. A reader who studies a page finds
every entry that quotes it. Made by build_site.py from the Talmud links of the built rows: add() for each row, then
write(). An entry with a link to 67b-68a stands on both pages."""
import html
import re

e = html.escape
ORDER = [("Berakhot", "ברכות"), ("Shabbat", "שבת"), ("Eruvin", "עירובין"), ("Pesachim", "פסחים"), ("Rosh Hashanah", "ראש השנה"),
         ("Yoma", "יומא"), ("Sukkah", "סוכה"), ("Beitzah", "ביצה"), ("Taanit", "תענית"), ("Megillah", "מגילה"),
         ("Moed Katan", "מועד קטן"), ("Chagigah", "חגיגה"), ("Yevamot", "יבמות"), ("Ketubot", "כתובות"), ("Nedarim", "נדרים"),
         ("Nazir", "נזיר"), ("Sotah", "סוטה"), ("Gittin", "גיטין"), ("Kiddushin", "קידושין"), ("Bava Kamma", "בבא קמא"),
         ("Bava Metzia", "בבא מציעא"), ("Bava Batra", "בבא בתרא"), ("Sanhedrin", "סנהדרין"), ("Makkot", "מכות"),
         ("Shevuot", "שבועות"), ("Avodah Zarah", "עבודה זרה"), ("Horayot", "הוריות"), ("Zevachim", "זבחים"), ("Menachot", "מנחות"),
         ("Chullin", "חולין"), ("Bekhorot", "בכורות"), ("Arakhin", "ערכין"), ("Temurah", "תמורה"), ("Keritot", "כריתות"),
         ("Meilah", "מעילה"), ("Tamid", "תמיד"), ("Niddah", "נידה")]
NAMES = {t.replace(" ", "_"): t for t, _ in ORDER}
LINK = re.compile(r'sefaria\.org/([A-Z][A-Za-z_]+)\.(\d+)([ab])((?:\.\d+)?(?:-(?:(\d+)([ab])|[\d.]+))?)')
PLACES = {}    # (tractate, leaf, side) -> {address: (Hebrew headword, transliteration)}
UNKNOWN = set()


def add(en_html, address, hebrew, translit):
    for m in LINK.finditer(en_html):
        name = NAMES.get(m.group(1))
        if not name:
            UNKNOWN.add(m.group(1))
            continue
        sides = [(int(m.group(2)), m.group(3))]
        if m.group(5) and (int(m.group(5)), m.group(6)) != sides[0]:
            sides.append((int(m.group(5)), m.group(6)))
        for leaf, side in sides:
            PLACES.setdefault((name, leaf, side), {}).setdefault(address, (hebrew, translit))


SCRIPT = """<script>
(function () {
  var box = document.getElementById('daf-find'), count = document.getElementById('daf-count');
  var lists = Array.prototype.slice.call(document.querySelectorAll('details.daf-list'));
  function norm(s) { return s.toLowerCase().replace(/["'’׳״.]/g, '').replace(/\\s+/g, ' ').trim(); }
  box.addEventListener('input', function () {
    var q = norm(box.value), m = q.match(/^(.*?)\\s*(\\d+[ab]?)?$/), name = m[1], leaf = m[2] || '', n = 0;
    lists.forEach(function (d) {
      var ok = !name || norm(d.dataset.t).indexOf(name) >= 0, hit = 0;
      Array.prototype.forEach.call(d.querySelectorAll('li'), function (li) {
        var v = li.dataset.d, on = ok && (!leaf || v === leaf || v.replace(/[ab]$/, '') === leaf);
        li.hidden = !on; if (on) hit++; });
      d.hidden = !!q && !hit; d.open = !!leaf && hit > 0; n += hit;
    });
    count.textContent = !leaf ? '' : n ? (n === 1 ? '1 page' : n + ' pages') : 'No entry published so far quotes this page.';
  });
  function openHash() {
    var t = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (t) { var d = t.closest('details'); if (d) { d.open = true; t.scrollIntoView(); } }
  }
  addEventListener('hashchange', openHash); openHash();
})();
</script>"""


def write(docs, head, C):
    """Returns (pages of the Talmud, references)."""
    out, nrefs = [], 0
    for name, he in ORDER:
        keys = sorted(k for k in PLACES if k[0] == name)
        if not keys:
            continue
        lines, seen = [], set()
        for k in keys:
            d = f"{k[1]}{k[2]}"
            links = ", ".join(f'<a href="{e(a)}"><span lang="he" dir="rtl">{e(h)}</span> <i>{e(t)}</i></a>' if t else
                              f'<a href="{e(a)}"><span lang="he" dir="rtl">{e(h)}</span></a>' for a, (h, t) in PLACES[k].items())
            seen.update(PLACES[k])
            nrefs += len(PLACES[k])
            slug = name.lower().replace(" ", "-")
            lines.append(f'<li id="{slug}-{d}" data-d="{d}"><b>{d}</b> {links}</li>')
        n = len(seen)
        out.append(f'<details class="daf-list" data-t="{e(name)} {he}"><summary>{e(name)} <span lang="he" dir="rtl">{he}</span>: '
                   f'{n} {"entry" if n == 1 else "entries"}</summary>\n<ul class="daf">\n' + "\n".join(lines) + "\n</ul></details>")
    rest = f" {C.REST} are not translated yet, so their entries are not in the list." if C.REST else ""
    page = head.format(title=f"Index by Talmud page — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All letters</a> · Index by Talmud page</span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>Index by Talmud page</h1>
<p class="sub">The entries of the <i>Arukh</i> in the order of the Babylonian Talmud</p>
</header>
<main class="prose">
<p>Choose a tractate, or type a page, to see which entries of Nathan's dictionary quote it. The page numbers are those of
the references in the translation.{e(rest)}</p>
<p class="hw-find"><label>Find a page: <input id="daf-find" type="search" autocomplete="off" spellcheck="false"
placeholder="Shabbat 67a" dir="auto"></label> <span id="daf-count" role="status"></span></p>
{chr(10).join(out)}
</main>
<footer><nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All letters</a></span></nav></footer>
{SCRIPT}
</body>
</html>
"""
    (docs / "talmud.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/talmud.html: {len(PLACES)} pages of the Talmud, {nrefs} references"
          + (f"; other links with a leaf: {', '.join(sorted(UNKNOWN))}" if UNKNOWN else ""))
    return len(PLACES), nrefs
