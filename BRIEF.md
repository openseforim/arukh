# Brief: the *Arukh* reader, one part (a letter, or a run of pages of a letter)

First written for part 1 (the letter ו, 15-Dec-2026); made general on 16-Dec-2026, when the work went on to the
other letters. The rules are the same for every part. **The task message gives the values of this part:** the part
number `NN`, the letter and its key in Sefaria's file, the leaves `FIRST`–`LAST`, and where the part begins and ends.
The plan of the parts and the state of each: `README.md`. Lessons of the earlier parts: `data\REVIEW.md`.

Work: Nathan ben Jehiel of Rome, *Sefer he-Arukh* (finished 1101), the first great dictionary of the Talmud and
Midrash. Base: Alexander Kohut's critical edition, *Aruch Completum* (*Arukh ha-Shalem*), 8 vols., Vienna 1878–92,
public domain. Root of the reader: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\` (all paths below are from it,
if they do not start with a drive letter).

## The scan and the pages

- A **leaf** is the leaf number of the archive.org item (`arukh-hashalem-vienna-1892-images`); the reader's page
  marks use it (`{page:l1095}`). The printed page number of each leaf is in `data\pages.json`.
- **Read from the 600-dpi HebrewBooks pages** (lesson of part 1: on the archive.org images the vowel points of 7 of
  24 headwords were misread). They are rendered already (`scripts\prep_part.py`):
  `D:\Claude\judaica\openseforim-scans\scans\arukh\hb\leaf_<leaf>_hb.png` (about 4450 × 6800 px, grey; too large to
  read whole). Cut pieces with
  `py -3.13 -I "C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\scripts\crop.py" <leaf> <left> <top> <right> <bottom> [name]`
  (percent of the page; writes `data\work\crops\<name>.png`). A page has two columns; a good piece is one column,
  a quarter of the page high (`50 0 100 27` is the top of the right column; let the pieces overlap by a few lines).
  Read at most ~8 images per turn. Begin each name with `pNN_`, because other agents write crops in the same folder.
  Read the headwords, their points, Kohut's references and every small or worn letter from these pieces. Before
  you start, look at the top of one page: the printed page number must match `data\pages.json`.
- **Draft:** the text layer of the PDF, `data\work\hb_text\l<leaf>.txt` (one word per line; right column first, but
  check; about 90% of the Hebrew words right; points lost; it also has Kohut's notes and entries, which you leave
  out). Never trust it without the image.
- **Second witness:** Sefaria's text (a 19th-century popular print, Lublin, with Mussafia's additions inline and a
  German gloss in Hebrew letters after each headword),
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\Reference\Sefer HeArukh.json`, key
  `text["Letter …"]` (the task message gives the key; item 1 of each letter is only the letter's title). Use it to
  find the entries, to type Nathan's words faster, and to check a doubtful reading; **the scan decides**, word by
  word: Kohut's text differs from Sefaria's in wording, in the order of the entries and in the spelling.
- **Where a part begins and ends**, when a letter has more than one part: the part begins with the first entry
  **of Nathan or Mussafia that starts** on leaf `FIRST` (the end of an entry that began on the leaf before belongs
  to the part before), and it ends with the entry that starts last on leaf `LAST`, **followed to its end** on the
  next leaf or leaves (their pages are rendered too). The task message says if the part is the first of the letter
  (then it begins with the heading block) or the last (then it ends with the closing rhyme of the letter, if Kohut
  prints one in Nathan's type).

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

`NN` is the part number in two digits.

1. `data\he\part-NN.he.txt`, UTF-8. One block per row, a blank line between blocks:
   - only in the first part of a letter, the first block: the heading, as in the title box, e.g. `# אות הוי"ו`.
   - then one block per entry, in the order of the print. The block starts with the headword between `<<` and
     `>>`, with the points as printed (if the headword has none, none). Then Nathan's text as printed: spelling,
     abbreviations, gershayim (use `"` and `'`), the print's punctuation (`:` `.` `,`). Mussafia's `(א"ב …)` in
     place. Kohut's references as `‹נדרים ח' רע"ב›` in place (no parentheses inside the ‹ ›).
   - A page start: `{page:l1087}` at the exact place where leaf 1087 begins (it can fall inside an entry). If the
     first entry of the part starts at the top of leaf `FIRST`, or the part is the first of its letter, the first
     entry block starts with `{page:lFIRST} `; if leaf `FIRST` starts with the end of an older entry (or with
     Kohut's material that belongs to it), the part has no mark for leaf `FIRST`. A leaf on which only Kohut's
     material stands still gets its mark, at the start of the next entry block. If your last entry runs on to the
     next leaf, mark that leaf too. Do not mark column changes.
   - Lines can be broken anywhere inside a block (they are joined with a space).
   - A word cut by a line end in the print: join it.
2. `data\en\part-NN.en.txt`: the English, one block per Hebrew block, same order, same count (the heading too:
   `The Letter Vav`).
3. `data\en\part-NN.notes.json`: `{"1": {"he": "<the Hebrew words>", "note": "<why uncertain>"}, ...}`
   for each ⚠n in the English. `{}` if none.
4. `data\sefaria\part-NN.json`: `{"section": "Letter Zayin", "rows": {"2": 2, "3": 3, …}}`: for each entry row
   (row = number of the block in the file, from 1), the number of the same entry in Sefaria's list
   (`text["Letter …"][n-1]` is entry n). Leave a row out if Sefaria has no such entry. Match by the headword **and**
   the first words, not by position.
5. The report, as your **final message** (a subagent cannot write report files here): what you did; the first and
   the last headword of the part, and the leaf and the words where it stops; the Kohut entries left out (headword,
   leaf; one line per leaf is enough); the places where Kohut's text and Sefaria's differ in Nathan's words (only
   real differences of wording, not spelling), with your reading; doubtful readings; Kohut's ( ) and [ ]
   corrections (leaf, words); references of Kohut that did not match and what you gave; references not checked;
   typical errors of the draft text. **A list of every work cited (by Nathan, Mussafia or Kohut's reference) whose
   text you did not find in `corpora\sefaria\`**, with the headword that cites it and the reference as printed: the
   editor keeps the running list `data\MISSING-SOURCES.md` (works not on Sefaria, or not yet on the disk).

Do not run git, do not build the site, do not write other files (crops in `data\work\crops\` and small scripts in
`data\work\` with a name that begins `pNN_` are fine). Other agents work on other parts at the same time: do not
touch their files.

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

## Lessons of the letter ח, parts 9–15 (16-Dec-2026): read these before you start

- **Type Nathan's words from the scan, not from Sefaria's text.** In part 15 a long entry had Sefaria's wording in 17
  places. Sefaria's text helps you find the entry; each word of the file must be the word of Kohut's page. Where
  Kohut's print and Sefaria differ, the print stands, also when the print has a misprint (keep it, with a ⚠ note or
  a bracket in the English).
- **Read every headword and its points on a close crop** (a strip a few lines high), not on a view of the whole
  page: in part 11, 9 of 33 headwords had wrong points. A headword that the print leaves without points stays
  without. Two entries of one word that the print points differently keep their own points.
- **Letters that look alike in this type:** ג and נ, ט and מ, ב and כ, ד and ר, ה and ח. Decide by the Talmud text and
  by Kohut's notes, and say so.
- **Kohut's notes fill whole pages in this letter.** A leaf can have no entry of Nathan at all; it still gets its
  page mark, at the start of the next entry block. If no entry starts on leaf `FIRST`, say so in the report (the
  editor then changes the first leaf of the part).
- **A Mussafia entry at the start of a leaf:** `☞ {page:lNNNN} <<…>>`.
- **Kohut's low-high quotation marks „…"** inside Nathan's text (words that he found in a commentary): the words
  stay, the marks go.
- **Compare Nathan's explanation (פי') with the commentaries on disk** (`Bavli commentary\Rabbeinu Chananel on …`,
  `Rabbeinu Gershom on …`, `Rashi on …`, `Rif …`) and report word-for-word agreement: Nathan copies Rabbenu Ḥananel
  often, without his name.
- **Pesikta references by Buber's leaves** (Kohut's `‹פסי' דר"כ צ"ו:›`): the map
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\pesikta-buber\buber_page_map.csv` gives, for each piska and
  section of Sefaria's text, the leaf of Buber on which it begins. Give Sefaria's piska and section in the English.
- **Is a work on Sefaria?** Search `corpora\sefaria\export_index.txt`; do not query the network. What is known to be
  missing: `data\MISSING-SOURCES.md`.
- **Yalkut Shimoni on the Prophets and Writings is on disk** (`Midrash Aggadah\Yalkut Shimoni on Nach.json`): check
  Kohut's Yalkut references there.

## Check before you finish

Run `py -3.13 -I "C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\scripts\check_part.py" NN` and read all of its
output. It must show:

- the same number of blocks in the two text files, and each headword beside the start of its English block;
- the page marks in order, with no leaf missing between the first and the last;
- every ⚠n with a note;
- no "Ishmael", "Edom", "Hagar", "holy tongue" (unless the text asks what the name means);
- every entry block starting with `*Transliteration*:` (or `(Mussafia's entry) *…*:`);
- no short reference forms (`[b. `, `[m. `, `[y. `), and balanced `‹ ›` and parentheses;
- the Sefaria rows pointing at entries that exist, each headword beside Sefaria's.

**The search tool (17-Dec-2026): use it, do not write your own search script.**
`py -3.13 -I "C:\Users\ezrab\Ezra Brandt\Claude\judaica\tools\corpus_find.py" "<words>" [--in Bavli] [--work "Rabbeinu Chananel on Shabbat"] [--expect "Shabbat 95b"]`
It answers from an index in well under a second, and it tries by itself, in order: the words as they stand; with ו
and י ignored; with up to 2 other words between; and last the passages that share most of the words (with a score).
The first line of the answer names the step. **An "exact" or "loose" match is a finding; a "near" or "fuzzy" match
is a lead: read the passage before you cite it.** `--expect` says if the words stand at the place that Kohut cites.
**Check all the references of your part in one call:** write a text file, one reference a line, the fields parted
by a TAB (the words, the cited place, the scope: `in:Bavli` or `work:Rashi on Shabbat`), and run
`corpus_find.py --batch <file>`: each line of the answer says "at the cited place", "elsewhere" (with the places),
or "not found". Quote 4 to 8 words of the passage, not the headword alone. **Always add `--not "Sefer HeArukh"`** (also to a batch
call): Sefaria's own text of the *Arukh* and Berlin's notes on it are not evidence for a reading of the *Arukh*. Other options: `--exact`, `--loose`,
`--near N`, `--list <name>` (the files on disk), `--text <folder>` (a reader's own files). For the commentaries:
after your files are written, `py -3.13 -I scripts\overlap.py NN` lists the runs of 7 words or more that an entry
shares with Rabbenu Ḥananel, Rabbenu Gershom, Rashi or the Rif and that are not in the Talmud text; read each run
beside the commentary and report it.
