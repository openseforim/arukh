# Nathan ben Jehiel of Rome, *Sefer he-Arukh* (`ספר הערוך`)

Hebrew text with an English translation of the first great dictionary of the Talmud and the Midrash (finished
1101), in the text of Alexander Kohut's critical edition, *Aruch Completum* (Vienna 1878–92).

## Status

All 22 letters are translated and reviewed (15-Dec-2026 to 24-Dec-2026). The work began with the short letter ו and went on
from ז to ת, then ד and ה, and ב, ג and א last: so the part numbers do not follow the alphabet. A long letter is in several parts of about ten pages of Kohut.

| Letter | Parts | Kohut | Status |
|---|---|---|---|
| ו | 1 | vol. 3, pp. 253–261 | Translated, reviewed twice (15-Dec-2026) |
| ז | 2–8 | vol. 3, pp. 262–327 | Translated and reviewed (16-Dec-2026) |
| ד | 28–44 | vol. 3, pp. 1–170 | Translated and reviewed (17-, 18- and 22-Dec-2026): 302 entries and the closing rhyme. The pages have our own OCR (issue #2); checks: `scripts/check_ocr.py` |
| ה | 45–51 | vol. 3, pp. 171–252 | Translated and reviewed (22-Dec-2026): 188 entries and the closing rhyme. With it volume 3 (ד–ח) is complete |
| ח | 9–27 | vol. 3, pp. 328–523 | Translated and reviewed (16–17-Dec-2026): 431 entries and the closing rhyme. This completes volume 3 from ו on; the letters ד and ה of the same volume (pp. 1–252) are next, with the OCR draft of issue #2 |
| ט | 52–61 | vol. 4, pp. 1–102 | Translated and reviewed (22-Dec-2026): 264 entries and the closing rhyme |
| י | 62–64 | vol. 4, pp. 103–176 | Translated and reviewed (22-Dec-2026): 119 entries and the closing rhyme |
| כ | 65–81 | vol. 4, to its end | Translated and reviewed (22-Dec-2026): 426 entries and the closing rhyme. This completes volume 4 (ט–כ) |
| ל | 82–87 | vol. 5, pp. 1–63 | Translated and reviewed (23-Dec-2026): 199 entries and the closing rhyme |
| מ | 88–107 | vol. 5, pp. 64–294 | Translated and reviewed (23-Dec-2026): 643 entries and the closing rhyme |
| נ | 108–117 | vol. 5, pp. 295–400 | Translated and reviewed (23-Dec-2026): 326 entries and the closing rhyme |
| ס | 118–134 | vol. 6, pp. 1–152 | Translated and reviewed (23-Dec-2026): 446 entries and the closing line |
| ע | 135–147 | vol. 6, pp. 153–284 | Translated and reviewed (23-Dec-2026): 336 entries and the closing line |
| פ | 148–169 | vol. 6, pp. 285–468 | Translated and reviewed (24-Dec-2026): 683 entries and the closing line |
| צ | 170–175 | vol. 7, pp. 1–52 | Translated and reviewed (24-Dec-2026): 207 entries and the closing line |
| ק | 176–194 | vol. 7, pp. 53–230 | Translated and reviewed (24-Dec-2026): 652 entries and the closing line |
| ר | 195–202 | vol. 7, pp. 231–316 | Translated and reviewed (24-Dec-2026): 257 entries and the closing line |
| ש | 203–217 | vol. 8, pp. 1–188 | Translated and reviewed (24-Dec-2026): 510 entries and the closing line |
| ת | 218–226 | vol. 8, pp. 189–293 | Translated and reviewed (24-Dec-2026): 263 entries |
| ב | 227–243 | vol. 2, pp. 1–216 | Translated and reviewed (24-Dec-2026): 464 entries and the closing rhyme |
| ג | 244–261 | vol. 2, pp. 217–387 | Translated and reviewed (24-Dec-2026): 422 entries and the closing rhyme |
| א | 262–297 | vol. 1, pp. 1–337 | Translated and reviewed (24-Dec-2026): 1026 entries and the closing rhyme |
| Closing poems | 298 | vol. 8, pp. 295–302 | Translated and reviewed (24-Dec-2026): two poems, 16 and 69 verses |

The part numbers are in the order of the work and are the addresses (`part-NN.html`); the contents list of the reader
is in the order of the alphabet.

### A new part

1. **Pages** (a new volume, once): `py -3.13 -I scripts/pdf_heads.py <pdf> 0 700 14` makes a sheet of the page heads of the
   HebrewBooks PDF: compare the printed numbers with the PDF index over the whole volume, because a PDF can lack pages (the PDF of
   vol. 3 has no pp. 313–320). Find the leaves of the archive.org set for the same pages (its bindings add blank leaves inside
   vol. 4), and give the volume its lines in `VOLUMES` (`scripts/config.py`). Pages that a PDF lacks come from archive.org as
   `<scans>/img/leaf_<leaf>.jpg` (through the browser, with the owner's OK).
   Then, for each letter: `scripts/prep_part.py <first> <last>` renders the pages (600 dpi) and saves the PDF's text layer;
   `scripts/strips.py <first> <last>` cuts the strips above the footnote rule and a small view of each page;
   `scripts/where.py <first> <last> <letter>` lists the strips that have Nathan's text (`data/work/where/`), so that an agent
   does not open the strips of Kohut's notes.
2. **Plan.** Add the parts to `PARTS` in `scripts/config.py` (letter, volume, first leaf): about 1,200 words of Nathan's text each (count them in Sefaria's text), not a fixed number of leaves. The
   build passes over a part whose text is not there yet.
3. **Text and translation.** One agent per part, with [BRIEF.md](BRIEF.md) and the values of the part (number, letter,
   Sefaria key, leaves, first or last part of the letter). It writes `data/he/part-NN.he.txt`,
   `data/en/part-NN.en.txt`, `data/en/part-NN.notes.json` and `data/sefaria/part-NN.json`, and runs
   `scripts/check_part.py NN`.
4. **Review.** A second agent that did not make the part reads all of it, Hebrew against English, compares the
   quotations with the corpus, corrects the faults, and writes the sentence alignment
   (`scripts/seg_align.py dump NN`, then `data/seg/part-NN.align.txt`, then `check NN`, `apply NN`; for a pair that is too long `refjobs NN` and `refapply NN`; the code is the kit's `oskit.seg`). Part 1 showed that every
   part needs this pass.
5. **Joins.** Where two parts of a letter meet, check that no entry is missing and none is there twice
   (`scripts/check_joins.py`).
6. **Build and publish.** `py -3.13 -I scripts/build_site.py` to preview; a push builds and publishes. Update the
   table above and [data/REVIEW.md](data/REVIEW.md).

## Sources and method

- **Base text:** Kohut, *Aruch Completum* (*Arukh ha-Shalem*), public domain. Scans: all eight volumes in one item on
  [archive.org](https://archive.org/details/arukh-hashalem-vienna-1892-images) (the page links of the reader go
  there), and HebrewBooks (48229–48236, 51750; up to 600 dpi: the pages are read from these, `scripts/prep_part.py`). The Scan panel of the reader shows our own
  page images (`docs/scans/`, black and white, made from the HebrewBooks scans by `scripts/make_scans.py`). Survey of editions, scans and typed
  texts: [RESEARCH.md](RESEARCH.md).
- **What is given:** Nathan's entries, Mussafia's additions `(א"ב …)` in place, and Kohut's short references to the
  sources. Kohut's own entries (marked with an asterisk), his etymologies and his notes are left out.
- **Hebrew:** read from the scan (`data/he/part-NN.he.txt`), with the OCR text as a draft and Sefaria's text
  (a 19th-century popular print) as a second witness. Spelling and abbreviations as printed. Marks: see the head of
  `scripts/build_site.py`.
- **English:** by Claude (Anthropic), directed and reviewed by Ezra Brand (`data/en/`). Close and literal.
  Talmud and Mishnah references are checked against the Sefaria texts on disk; uncertain readings and renderings
  are marked `⚠n` and explained in `part-NN.notes.json`.
- **Agents:** [BRIEF.md](BRIEF.md) is the brief for one part. Notes on each letter and the open decisions:
  [data/REVIEW.md](data/REVIEW.md).

## Licence

Texts and translation: [CC BY-SA 4.0](LICENSE).

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared
build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not
committed. To preview locally: `py -3.13 -I scripts/build_site.py` (needs the kit:
`py -3.13 -m pip install -e ../openseforim-kit`).

**Index by Talmud page:** `scripts/talmud_index.py`, called by `scripts/build_site.py`, writes `docs/talmud.html`: every page of the Bavli that
Nathan quotes, with the entries that quote it. **A long letter in pieces:** `PARTIAL` in `scripts/config.py`.
