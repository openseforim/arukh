# Brief: the *Arukh* reader, pilot = the letter ו (part 1)

Work: Nathan ben Jehiel of Rome, *Sefer he-Arukh* (finished 1101), the first great dictionary of the Talmud and
Midrash. Base: Alexander Kohut's critical edition, *Aruch Completum* (*Arukh ha-Shalem*), vol. 3, Vienna 1882
(scan: archive.org `arukh-hashalem-vienna-1892-images`, all 8 volumes in one item, public domain).

## The scan and the pages

- Page images (1171 × 1940, readable; crop and enlarge for the small type):
  `D:\Claude\judaica\openseforim-scans\scans\arukh\img\leaf_1086.jpg` … `leaf_1094.jpg`. The letter ו is leaves
  1086 (title box "אות הוי"ו", top of page) to 1094 (the ז starts on 1095). Leaves 1085 and 1095 are there for the
  ends.
- Raw OCR of archive.org (Tesseract, Hebrew only), as a draft: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\data\work\ia_ocr_1084-1095.json`
  (key = leaf). About 95% of Hebrew words right; foreign words are noise; columns are in the right order (right
  column first). Never trust it without the image.
- To enlarge: `py -3.13 -I -c` with PIL (`Image.open(...).crop((x0,y0,x1,y1)).resize(...)`), write crops to
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\data\work\crops\`. Read at most ~8 images per turn.
- Second witness: Sefaria's text (a 19th-century popular print, Lublin, with Mussafia's additions inline and a
  German gloss in Hebrew letters after each headword), `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\Reference\Sefer HeArukh.json`,
  key `text["Letter Vav"]` (26 items). Use it to check a doubtful reading of Nathan's words; the scan decides.

## The layers on Kohut's page, and what goes into the reader

| Layer | How it looks in Kohut | In the reader |
|---|---|---|
| Nathan's text | large type; the entry starts with the headword, often pointed | **yes**: the main text |
| Mussafia's *Musaf he-Arukh* | in the text, in parentheses beginning `(א"ב …)` ("אמר בנימין") | **yes**, as printed, in its parentheses; in the English as `(Benjamin [Mussafia] adds: …)` |
| Kohut's source references | small type in parentheses after a quotation, e.g. `(נדרים ח' רע"ב)` | **yes**, kept in the Hebrew between `‹ ›` (the build shows them small); the English gives the reference in gray brackets |
| Kohut's etymology right after the headword | small type in parentheses, `(פי' בל"ס … es geziemt sich)` | **no** (leave out) |
| Kohut's notes | `*[אחי"ה …]` and other bracketed notes, small type | **no** |
| Entries Kohut added | the entry starts with `*` (for example `* ואר עיי"ע וו`, the opening `* ו הוי"ו הוא מן האותיות…`, `* ואקניתא`, `* ודי`) | **no**; but list each one you leave out in the report (headword, leaf) |
| Kohut's marks for Mussafia's own entries | a pointing hand ☞ before the entry, if any | **yes**, as a Nathan row, but begin the Hebrew with `☞ ` and the English with "(Mussafia's entry)" |

If a passage is hard to assign to a layer, keep it out and say so in the report with the leaf and the words.
The test is the type size and the marks, not the content.

## Files to write (only these)

1. `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\data\he\part-01.he.txt`, UTF-8. One block per row, a blank line between blocks:
   - first block: `# אות הוי"ו` (the heading, as in the title box).
   - then one block per entry, in the order of the print. The block starts with the headword between `<<` and
     `>>`, with the points as printed (if the headword has none, none). Then Nathan's text as printed: spelling,
     abbreviations, gershayim (use `"` and `'`), the print's punctuation (`:` `.` `,`). Mussafia's `(א"ב …)` in
     place. Kohut's references as `‹נדרים ח' רע"ב›` in place (no parentheses inside the ‹ ›).
   - A page start: `{page:l1087}` at the exact place where leaf 1087 begins (it can fall inside an entry). The first
     entry block of the letter starts with `{page:l1086} `. Do not mark column changes.
   - Lines can be broken anywhere inside a block (they are joined with a space).
   - A word cut by a line end in the print: join it.
2. `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\data\en\part-01.en.txt`: the English, one block per Hebrew block, same
   order, same count (the heading too: `The Letter Vav`).
3. `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\data\en\part-01.notes.json`: `{"1": {"he": "<the Hebrew words>", "note": "<why uncertain>"}, ...}`
   for each ⚠n in the English. `{}` if none.
4. `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\data\work\pages.json`: `{"l1086": "<printed page number as printed, e.g. 'קפ\"ט' or '189'>", ...}`
   for leaves 1086–1094, read from the top of each page; `""` where the page shows none. Note also the volume
   ("חלק שלישי") if the page shows it.
5. `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\data\work\REPORT-part-01.md`: what you did; the Kohut entries and notes left out
   (headword, leaf); the places where Kohut's text and Sefaria's differ in Nathan's words (only real differences of
   wording, not spelling), with your reading; doubtful readings; typical OCR errors you met.

Do not run git, do not build the site, do not write other files (crops in `data\work\crops\` are fine).

## The English

- Close, literal, academic; keep the order of the Hebrew where English allows. No flourish. (Owner's rule.)
- The headword: transliterated and in italics at the start, e.g. `*Vali*: In the first chapter of Nedarim, in the Gemara on the one under a ban …`.
  Give a short gloss where Nathan's explanation is the point, but translate what he says, not what we know.
- Quotations from the Talmud and Midrash: translate them; put the passage in gray brackets after it, in the form the
  build links: `[b. Ned 8a]`, `[y. Ber 2:3]`, `[m. Shab 6:1]`, `[Gen 1:1]`, `[Genesis Rabbah 12:3]`, `[Tosefta Shab 4:2]`.
  Kohut's reference (the ‹ › in the Hebrew) is the starting point. **Check each Bavli and Mishnah reference against the
  text on disk**, not from memory: `py -3.13 "C:\Users\ezrab\Ezra Brandt\Claude\judaica\.claude\skills\judaica-text-review\scripts\check_refs.py" --phrase Nedarim "לא ואלי"`
  finds a phrase in a Bavli tractate; the corpora (Bible, Mishnah, Bavli, Yerushalmi, Midrash Rabbah) are in
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\`. Sefaria's daf `N`a is index `2N-2`. If Kohut's reference does not
  match, give the right one and say so in the report.
- Nathan's citation of a chapter by name ("בפ"ק דנדרים", "בפרק במה מדליקין"): translate it as such ("in the first chapter
  of Nedarim", "in chapter *Ba-meh madlikin*") and add the bracketed reference.
- Old Italian or other foreign glosses of Nathan ("בלשון רומי", "בלע"ז", "בלשון יון", "בלשון ישמעאל"): give the
  word in transliteration and say "in the language of Rome [Italian]", "in Greek", "in Arabic" (the owner's rule: medieval
  names of languages and peoples get their plain modern name; "לשון ישמעאל" = "Arabic", "ישמעאלים" = "Arabs"/"Muslims",
  "אדום" in a medieval writer = "the Christians"). Mark a gloss you cannot identify with ⚠.
- Abbreviations: resolve them in the English; an abbreviation you cannot resolve gets ⚠.
- The end of a quotation (עכ"ל, ע"כ): if the English has quotation marks, leave it out.
- Credit is added by the build; do not write it.
- Uncertain rendering or reading: `⚠1`, `⚠2` … in the English right after the words, and a note in the JSON.

## Check before you finish

- Count: the number of blocks in the two text files is the same (`py -3.13 -I -c` with a split on blank lines).
- Each `{page:l…}` from l1086 to l1094 appears once, in order.
- Every ⚠n has a note.
- Search the English for "Ishmael", "Edom", "holy tongue": none should remain unless the text asks what the name means.
