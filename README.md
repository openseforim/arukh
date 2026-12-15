# Nathan ben Jehiel of Rome, *Sefer he-Arukh* (`ספר הערוך`)

Hebrew text with an English translation of the first great dictionary of the Talmud and the Midrash (finished
1101), in the text of Alexander Kohut's critical edition, *Aruch Completum* (Vienna 1878–92).

## Status

| Part | Letter | Kohut | Status |
|---|---|---|---|
| 1 | ו | vol. 3, pp. 253–261 | Pilot: read from the scan, translated |
| — | א–ה, ז–ת | | Not started |

## Sources and method

- **Base text:** Kohut, *Aruch Completum* (*Arukh ha-Shalem*), public domain. Scans: all eight volumes in one item on
  [archive.org](https://archive.org/details/arukh-hashalem-vienna-1892-images) (the page links of the reader go
  there; `docs/scans/` has reduced copies for the Scan panel, `scripts/make_scans.py`), and HebrewBooks (48229–48236,
  51750; up to 600 dpi, used to check the small type and the vowel points). Survey of editions, scans and typed
  texts: [RESEARCH.md](RESEARCH.md).
- **What is given:** Nathan's entries, Mussafia's additions `(א"ב …)` in place, and Kohut's short references to the
  sources. Kohut's own entries (marked with an asterisk), his etymologies and his notes are left out.
- **Hebrew:** read from the scan (`data/he/part-NN.he.txt`), with the archive.org OCR as a draft and Sefaria's text
  (a 19th-century popular print) as a second witness. Spelling and abbreviations as printed. Marks: see the head of
  `scripts/build_site.py`.
- **English:** by Claude (Anthropic), directed and reviewed by Ezra Brand (`data/en/`). Close and literal.
  Talmud and Mishnah references are checked against the Sefaria texts on disk; uncertain readings and renderings
  are marked `⚠n` and explained in `part-NN.notes.json`.
- **Agents:** [BRIEF.md](BRIEF.md) is the brief for one part. Notes on part 1 and the open decisions:
  [data/REVIEW.md](data/REVIEW.md).

## Licence

Texts and translation: [CC BY-SA 4.0](LICENSE).

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared
build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not
committed. To preview locally: `py -3.13 -I scripts/build_site.py` (needs the kit:
`py -3.13 -m pip install -e ../openseforim-kit`).
