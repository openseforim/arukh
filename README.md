# Nathan ben Jehiel of Rome, *Sefer he-Arukh* (`ספר הערוך`)

Hebrew text with an English translation of the first great dictionary of the Talmud and the Midrash (finished
1101), in the text of Alexander Kohut's critical edition, *Aruch Completum* (Vienna 1878–92).

## Status

In progress: the reader grows letter by letter. The first part made was the short letter ו (15-Dec-2026); the work
goes on from ז to ת, and א–ה come last. A long letter is in several parts of about ten pages of Kohut.

| Letter | Parts | Kohut | Status |
|---|---|---|---|
| ו | 1 | vol. 3, pp. 253–261 | Translated, reviewed twice (15-Dec-2026) |
| ז | 2–8 | vol. 3, pp. 262–327 | Translated and reviewed (16-Dec-2026) |
| ד | 28–37 (to the entry דסק) | vol. 3, pp. 1–101 of 1–169 | Parts 28–32 translated and reviewed on 17-Dec-2026, parts 33–37 on 18-Dec-2026: 186 entries of 306. Next: from leaf 934 (p. 101, Sefaria 188), about 7 more parts. The pages have our own OCR (issue #2); checks: `scripts/check_ocr.py` |
| ח | 9–27 | vol. 3, pp. 328–523 | Translated and reviewed (16–17-Dec-2026): 431 entries and the closing rhyme. This completes volume 3 from ו on; the letters ד and ה of the same volume (pp. 1–252) are next, with the OCR draft of issue #2 |
| ט–ת | | vols. 4–8 | Not started |
| א–ה | | vols. 1–3 | Not started |

The part numbers are in the order of the work and are the addresses (`part-NN.html`); the contents list of the reader
is in the order of the alphabet.

### A new part

1. **Pages.** `py -3.13 -I scripts/prep_part.py <first leaf> <last leaf>` renders the pages of the HebrewBooks PDF of
   the volume (600 dpi) for reading, saves the PDF's text layer as a draft, and adds the printed page numbers (`data/pages.json`). A new volume first gets a line in
   `VOLUMES` (`scripts/config.py`; the PDFs are listed in [RESEARCH.md](RESEARCH.md)); check on one page that the
   printed number matches.
   **The PDF can lack pages.** The PDF of vol. 3 (51750) has no pp. 313–320: after p. 312 its pages are 8 lower than
   the leaves. This was found only when an agent read the page numbers. So, before the parts of a letter are planned,
   print the page number at the top of every tenth page of the range and compare it with `leaf − page_offset`. Pages
   that the PDF lacks are saved from archive.org as `<scans>/img/leaf_<leaf>.jpg`
   (`https://archive.org/download/arukh-hashalem-vienna-1892-images/page/n<leaf>.jpg`, 2342 px wide; through the
   browser, with the owner's OK); `scripts/crop.py` reads them when there is no HebrewBooks render.
2. **Plan.** Add the parts to `PARTS` in `scripts/config.py` (letter, volume, first leaf): about ten leaves each. The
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
  there), and HebrewBooks (48229–48236, 51750; up to 600 dpi: the pages are read from these, `scripts/prep_part.py`). The Scan panel of the reader loads
  each page image from archive.org; the repository keeps no page images. Survey of editions, scans and typed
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
