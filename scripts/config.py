"""Settings of the Arukh reader, used by build_site.py and make_scans.py."""

SHORT = "Nathan of Rome, Arukh"
TITLE_HE = "ספר הערוך"
TITLE_HTML = "Nathan ben Jehiel of Rome, <i>Sefer he-Arukh</i>"
SUBTITLE = ("The first great dictionary of the Talmud and the Midrash (1101), in the text of Kohut's critical "
            "edition, with an English translation")
EDITION = "Kohut, Aruch Completum"
SCAN_NAME = "the scan of Kohut's edition (archive.org)"
REST = "The letters א–ה and ז–ת"

IA = "https://archive.org/details/arukh-hashalem-vienna-1892-images"
# Page images: the item's leaves (archive.org counts from 0; file Arukh_Hashalem_Vienna_1892_NNNN.jp2 = leaf NNNN).
# docs/scans/lNNNN.jpg are reduced copies for the Scan panel (scripts/make_scans.py).


def scan_url(stem):
    """The page in the archive.org viewer; stem 'l1086' = leaf 1086."""
    return f"{IA}/page/n{int(stem[1:])}/mode/1up"


# number: (title, subtitle, volume of Kohut, leaves)
PARTS = {
    1: ("The letter Vav",
        "Nathan's entries of the letter ו, from ואלי to ותר, with the additions of Benjamin Mussafia",
        3, list(range(1086, 1095))),
}

# The same entry in Sefaria's text (the Lublin print): part -> (Sefaria section, {row: entry number}).
# Checked 15-Dec-2026 by headword: Sefaria has Kohut's order, but for ותס, which it has as ותש at the end.
SEFARIA = {
    1: ("Letter Vav", {**{r: r for r in range(2, 21)}, 21: 25, 22: 21, 23: 22, 24: 23, 25: 24}),
}
SEFARIA_URL = "https://www.sefaria.org/Sefer_HeArukh%2C_{sec}.{n}"

ABOUT = """Nathan ben Jehiel of Rome (c. 1035–1106) finished his <i>Arukh</i> in 1101: a dictionary of the words
of the Babylonian and Jerusalem Talmuds, the Targums and the Midrash, in the order of the alphabet. Its entries quote the
passages they explain, often in readings that are lost elsewhere, and they hand down the explanations of the
Geonim, of Rabbenu Ḥananel and of the scholars of Mainz and Narbonne; where a word is foreign, Nathan gives its
meaning in Greek, Latin, Arabic, Persian or the Italian of his own city. Benjamin Mussafia added his
<i>Musaf he-Arukh</i> (Amsterdam 1655), mostly on Greek and Latin words. Alexander Kohut's <i>Aruch Completum</i>
(Vienna 1878–92) gives the text from the Venice print of 1531, compared with manuscripts and early prints. This
reader gives Nathan's text and Mussafia's additions as Kohut prints them, beside a close English translation."""

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> Alexander Kohut, <i>Aruch Completum</i> (<i>Arukh ha-Shalem</i>), 8 vols., Vienna
1878–92, the text of Nathan with the additions of Mussafia. Scan: all eight volumes on
<a href="https://archive.org/details/arukh-hashalem-vienna-1892-images">archive.org</a> (public domain). The page
boxes in the Hebrew link to the page of that scan.</li>
<li><b>What is given:</b> Nathan's entries, in the order of the print; Mussafia's additions in their place, in
parentheses that begin <span lang="he" dir="rtl">א"ב</span> ("Benjamin says"); and Kohut's short references to the
sources (in small type in the Hebrew). <b>Not given:</b> the entries that Kohut added (marked with an asterisk in his
edition), his etymologies and his long notes. They are on the scan of each page.</li>
<li><b>Checked against the scan:</b> every page was read from the scan; the OCR of archive.org was only a draft.
The text of <a href="https://www.sefaria.org/Sefer_HeArukh">Sefaria</a> (a 19th-century popular print with
Mussafia's additions and a German gloss) was compared as a second witness. Spelling and abbreviations are as
printed; a reading that looks wrong is kept and has a ⚠ note.</li>
<li><b>Rows:</b> one row for each entry. Each entry has its own address (for example
<a href="part-01.html#valei">part-01.html#valei</a>) and a link to the same entry in Sefaria's text.</li>
<li><b>Kohut's corrections</b> of Nathan's words stand in the Hebrew as he prints them: the words he would delete
in gray parentheses, the words he would add in green square brackets.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>English.</b> Close to the Hebrew and the Aramaic, and literal. The passages that Nathan quotes are
identified in gray brackets, each compared with the text of the Talmud or Midrash; a reference opens the passage
from Sefaria. The names of languages are given in their plain modern form: "Latin" for Mussafia's "language of
Rome", "Italian" for Nathan's <i>la'az</i>.</li>
<li><b>Uncertain renderings and readings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>

<h2>Editions, studies and translations</h2>
<ul>
<li>No translation of the <i>Arukh</i> into any language was found. The site also has S. J. L. Rapoport's
biography of Nathan, <a href="/rapoport-toladot/"><i>Toladot</i></a>, in English.</li>
<li>Kohut's edition is still the scholarly standard; its Persian etymologies and some of its Greek ones were
corrected by later scholars, and S. Abramson called for a new edition from more manuscripts. The supplement
<i>Tosefet he-Arukh ha-Shalem</i> (S. Krauss and others, Vienna 1937) is in copyright and is not used.</li>
</ul>"""

WORK = {"schema": 1, "slug": "arukh", "order": 40, "kind": "translation",
        "title": "Nathan ben Jehiel of Rome, *Sefer he-Arukh*", "short_title": "*Arukh*", "title_he": TITLE_HE,
        "author": "Nathan ben Jehiel of Rome (c. 1035–1106)",
        "source_lang": "Hebrew and Aramaic",
        "status_label": "Pilot · the letter Vav (Kohut, vol. 3)",
        "start": "part-01.html", "start_label": "The letter Vav",
        "summary": "The first great dictionary of the Talmud and the Midrash, in the text of Kohut's critical "
                   "edition, with an English translation.",
        "base_edition": {"label": "Kohut, Aruch Completum, Vienna 1878–92; scan on archive.org",
                         "scan_url": IA,
                         "scan_rights": {"name": "public domain"}},
        "method": "Hebrew and English in aligned rows, one row for each entry; Hebrew read from the scan, with the "
                  "archive.org OCR as a draft and Sefaria's text as a second witness.",
        "cite": "Nathan ben Jehiel of Rome, *Sefer he-Arukh*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/arukh/", "repo": "https://github.com/openseforim/arukh",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
