# Brief: the *Arukh* reader, one letter (or part of a letter) per part

Written for the pilot (part 1, the letter ו, 15-Dec-2026) and revised after it the same day. For a new part, replace
the leaves, the part number and the letter below; the rules stay. Paths for part 1 are kept as the example.

Work: Nathan ben Jehiel of Rome, *Sefer he-Arukh* (finished 1101), the first great dictionary of the Talmud and
Midrash. Base: Alexander Kohut's critical edition, *Aruch Completum* (*Arukh ha-Shalem*), vol. 3, Vienna 1882
(scan: archive.org `arukh-hashalem-vienna-1892-images`, all 8 volumes in one item, public domain).

## The scan and the pages

- **Read from the 600-dpi HebrewBooks pages first** (lesson of the pilot: on the archive.org images the vowel points
  of 7 of 24 headwords were misread, one with a missing letter). HebrewBooks has Kohut's volumes as 1-bit PDFs; the
  table of which PDF has which letters is in `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\RESEARCH.md`
  (PDFs in `C:\Users\ezrab\Downloads\Hebrewbooks_org_<id>.pdf`). Render the pages of the part with pymupdf at their
  native resolution into `D:\Claude\judaica\openseforim-scans\scans\arukh\hb\leaf_<leaf>_hb.png` (part 1: leaves
  1086–1094 = PDF 51750, page index 255–263). Read the headwords, their points, Kohut's references and every small or
  worn letter from these pages. Before you start, check one page: the printed page number must match the leaf.
- archive.org page images (1171 × 1940; colour; the scan panel of the reader uses them; good for layout):
  `D:\Claude\judaica\openseforim-scans\scans\arukh\img\leaf_1086.jpg` … `leaf_1094.jpg` (part 1). The letter ו is leaves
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
  In the report, give for each row the number of the same entry in Sefaria's list (`text["Letter …"][n-1]`, so entry
  n), or "none"; the build links each entry to Sefaria from that list (`SEFARIA` in `scripts\config.py`). Kohut's
  order differs from Sefaria's in places (part 1: ותס = Sefaria's ותש, at the end of the letter).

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
| Kohut's corrections of Nathan's words | `( )` around words to delete, `[ ]` around words to add, in Nathan's type | **yes**, as printed: `「…」` for his ( ), `『…』` for his [ ] (the build shows gray parentheses and green brackets). The English translates Nathan's words; where only Kohut's reading makes sense, follow it and say so in a ⚠ note or a bracket; a short addition of Kohut's as `[Kohut adds: …]` (owner's decision, 15-Dec-2026) |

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
5. The report, as your **final message** (a subagent cannot write report files here): what you did; the Kohut entries and notes left out
   (headword, leaf); the places where Kohut's text and Sefaria's differ in Nathan's words (only real differences of
   wording, not spelling), with your reading; doubtful readings; Kohut's ( ) and [ ] corrections (leaf, words);
   the Sefaria entry number of each row; typical OCR errors you met.

Do not run git, do not build the site, do not write other files (crops in `data\work\crops\` are fine).

## The English

- Close, literal, academic; keep the order of the Hebrew where English allows. No flourish. (Owner's rule.)
- The headword: transliterated and in italics at the very start of the block, e.g. `*Valei*: In the first chapter of Nedarim, in the Gemara on "one under a ban" …`
  (the build makes the entry's address from it: `#valei`; keep one transliteration per headword).
  Give a short gloss where Nathan's explanation is the point, but translate what he says, not what we know.
- Quotations from the Talmud and Midrash: translate them; put the passage in gray brackets after it, in the form the
  build links, **with the full name** (the build does not link short forms like "b. Ned"): `[Nedarim 8a]`,
  `[Yerushalmi Berakhot 2:3]`, `[Mishnah Shabbat 6:1]`, `[Genesis Rabbah 12:3]`, `[Tosefta Shabbat 4:2]`; verses may
  be short (`[Gen 1:1]`, `[Num 25:12]`).
  Kohut's reference (the ‹ › in the Hebrew) is the starting point. **Check each Bavli and Mishnah reference against the
  text on disk**, not from memory: `py -3.13 "C:\Users\ezrab\Ezra Brandt\Claude\judaica\.claude\skills\judaica-text-review\scripts\check_refs.py" --phrase Nedarim "לא ואלי"`
  finds a phrase in a Bavli tractate; the corpora (Bible, Mishnah, Bavli, Yerushalmi, Midrash Rabbah) are in
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\`. Sefaria's daf `N`a is index `2N-2`. If Kohut's reference does not
  match, give the right one and say so in the report.
  **Check the other references too** (the pilot left them unchecked, and one "Yelamdenu" was Tanhuma): Midrash
  Rabbah in `Midrash Rabbah\`; Pesikta de-Rav Kahana, Tanhuma (both editions), Yalkut Shimoni on the Torah in
  `Midrash Aggadah\`; Yerushalmi in `Yerushalmi\`; Onkelos in `Onkelos\`; Targum Jonathan (Pseudo-Jonathan on the
  Torah), the Fragment Targum (`Targum Jerusalem.json`) and the Targums to the Writings in `Targum\`. Nathan's
  "תרגום ירושלמי" is Pseudo-Jonathan or the Fragment Targum: name the one where the words are. Find each passage by a
  phrase search; give Sefaria's numbering. Not on disk: Pesikta Buber's pages, Yalkut on the Prophets and Writings:
  keep Kohut's reference and say "not checked" in the report.
- Nathan's citation of a chapter by name ("בפ"ק דנדרים", "בפרק במה מדליקין"): translate it as such ("in the first chapter
  of Nedarim", "in chapter *Ba-meh madlikin*") and add the bracketed reference.
- Foreign glosses: give the word in transliteration. **Nathan's** "בלע"ז" / "בלשון לעז" = "in the vernacular
  [Italian]"; **Mussafia's** "בל"ר" / "בלשון רומי" = "in the language of Rome [Latin]" (owner's decision, 15-Dec-2026:
  Mussafia's glosses are Latin); "בלשון יון", "בל"י" = "in Greek"; "בלשון ישמעאל" = "in Arabic" (the owner's rule: medieval
  names of languages and peoples get their plain modern name; "לשון ישמעאל" = "Arabic", "ישמעאלים" = "Arabs"/"Muslims",
  "אדום" in a medieval writer = "the Christians"). Mark a gloss you cannot identify with ⚠.
- Abbreviations: resolve them in the English; an abbreviation you cannot resolve gets ⚠.
- The end of a quotation (עכ"ל, ע"כ): if the English has quotation marks, leave it out.
- Credit is added by the build; do not write it.
- Uncertain rendering or reading: `⚠1`, `⚠2` … in the English right after the words, and a note in the JSON.

## Term list (from the review of part 1, 15-Dec-2026; keep these renderings in every part)

| Hebrew | English |
|---|---|
| בר"ג דפ' X | at the beginning of the Gemara of chapter *X* |
| בס"ג דפ' X | at the end of the Gemara of chapter *X* |
| בגמ' / בגמרא X | in the Gemara on "X" |
| בפ"ק / בפ' ב' / בפ"ז ד… | in the first / second / seventh chapter of … (always the ordinal in words, also for high numbers: "the twenty-fourth chapter of Kelim"; with the chapter's name when Nathan gives it: "in *Kol ha-begadim*, the eleventh chapter of Nega'im") |
| פי' / פירוש | Explanation: (פי' ר"ח → "Rabbenu Ḥananel … explained"; פירש"י → "Rashi explained"; פי' בע' X / פירשתי בערך X → "I have explained it in the entry *X*") |
| פ"א | Another explanation: |
| ס"א | Another version: |
| בע' X | in the entry *X* |
| בלע"ז / בלעז (Nathan) | in the vernacular [Italian] |
| בל"ר / בלשון רומי (Mussafia) | in the language of Rome [Latin] |
| בל"י / בלשון יוני | in Greek |
| בלשון ישמעאל | in Arabic |
| (א"ב …) | (Benjamin [Mussafia] adds: …) |
| תרג' / תרגם | the Targum renders; תר"י → "the Targum Yerushalmi" (and name it in the bracket: Pseudo-Jonathan or the Fragment Targum) |
| בב"ר פ' N | in Genesis Rabbah, section N |
| א"ל | He said to him (plural only when the source has a plural) |
| ת"ר / ש"מ / וכו' / ז"ל | Our Rabbis taught / Learn from this / etc. / of blessed memory |
| שחיטת חולין | *Sheḥitat ḥullin* (the old name of Ḥullin) |

- **Names of tractates** in the running English have the spelling of the brackets (`scripts\full_ref_names.py`):
  Beitzah, Ma'asrot, Shevu'ot, Mo'ed Katan.
- **Transliteration of a headword** follows Kohut's points; the same word in the text has the same form (*Varshekei*
  … *varshekei*); two entries with the same headword have the same form (*Vashet*, *Vashet*). A doubled letter with
  dagesh is written double (*vittak*).
- **A Midrash passage that Nathan quotes** stands in double quotation marks as a whole, with the verses inside it in
  single marks; Nathan's own explanation stays outside. Each verse quoted or named gets its reference, also a
  heading verse ("on 'Her adversaries have become the head' [Lam 1:5]").
- **Aramaic phrases from the Talmud:** read the passage in its context in the corpus before translating (the review
  of part 1 found five errors of sense in short Aramaic phrases translated without the context).

## Check before you finish

- Count: the number of blocks in the two text files is the same (`py -3.13 -I -c` with a split on blank lines).
- Each `{page:l…}` from l1086 to l1094 appears once, in order.
- Every ⚠n has a note.
- Search the English for "Ishmael", "Edom", "holy tongue": none should remain unless the text asks what the name means.
- Every block of an entry starts with `*Transliteration*:` (or `(Mussafia's entry) *…*:`).
- No short reference forms remain: search the English for `[b. `, `[m. `, `[y. `.
