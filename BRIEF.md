# Brief: one part of the *Arukh* reader (maker)

Shortened on 22-Dec-2026 from the earlier brief, the task file and the lessons of 51 parts. The task message gives `NN` (the part), the
letter, its key in Sefaria's file and the leaves `FIRST`–`LAST`. Read this file, one model (below) and `CORPORA.md`; nothing more is needed.
The rules for the English that hold for every reader (`openseforim-kit\docs\TRANSLATION-RULES.md`) are already in here.

Work: Nathan ben Jehiel of Rome, *Sefer he-Arukh* (1101), in the text of Kohut's *Aruch Completum*. Root (`.`):
`C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\`. Model of the form: `data\he\part-48.he.txt`, `data\en\part-48.en.txt`,
`data\en\part-48.notes.json`, `data\sefaria\part-48.json` (look at the first 12 rows).

## Working rules

`py -3.13 -I` with a saved script (`data\work\pNN_*.py`, Write tool); never inline Python (`py -c`, a heredoc): it is denied. No git, no build, no
web, no other agent, no file of another part. Up to 8 images in one turn.

## 1. Read the pages

A leaf = the leaf number of the archive.org set, used in the marks `{page:lNNNN}`.

1. `data\work\where\*.txt` says for each leaf which strips have Nathan's text (TEXT), which may have some (beside); all others have only
   Kohut's notes. Look first at the small page `data\work\strips\l<leaf>_page.png` of every leaf: see where entries start, and Kohut's stars.
2. Open the strips marked TEXT and those beside them where the text begins or ends: `data\work\strips\l<leaf>_r1.png` … then `_l1.png` … (the
   order of reading). Do not open the strips that have only notes. If the small page shows an entry in a strip that is not marked, open it.
3. **Type Nathan's words from the strip.** Drafts to save typing: `data\work\ocr\l<leaf>.page.txt` if it is there, else
   `data\work\hb_text\l<leaf>.txt` (the PDF's text layer, 6 or 7 words in 10 right), and Sefaria's text,
   `..\corpora\sefaria\Reference\Sefer HeArukh.json`. They help you find and type; the print decides every word, also a misprint.
- **Never correct a printed letter silently.** A letter that is only worn and can be the right one is the right one; where the print clearly has another letter, keep it and write a short note.
- **Mishnah Tohorot (Kelim to Uktzin):** Nathan often copies the Geonic commentary. Run `py -3.13 -I scripts/geonic.py part NN` once when the English is complete, and `ref "Kelim 11:3"` for a single place. Where it settles a word, names a foreign word or is clearly his source, say so in a note: a few words at most, "(Geonic commentary on Tohorot, ed. Epstein, p. NN)". Its text layer has errors: look at the page of the scan before you quote it. Its footnotes quote the *Arukh* themselves and prove nothing.
4. **Every headword and its points on a close crop** (`py -3.13 -I scripts\crop.py <leaf> <left> <top> <right> <bottom> pNN_name`, percent of the
   page). The points of headwords are the most frequent fault. A headword without points stays without.
5. Letters that look alike here: ג/נ, ב/כ, ד/ר, ה/ח, ט/מ, ס/ם. Decide by the Talmud text, and by Kohut's note.

The part begins with the first entry **of Nathan or Mussafia that starts** on leaf FIRST (the end of an older entry belongs to the part
before), and ends with the entry that starts last on leaf LAST, followed to its end.

## 2. What goes in

| In the print | In the reader |
|---|---|
| Nathan's text | yes |
| Mussafia's `(א"ב …)` in the text | yes, in its parentheses; English `(Benjamin [Mussafia] adds: …)` |
| ☞ before an entry (Mussafia's own) | yes: Hebrew begins `☞ `, English begins `(Mussafia's entry) ` |
| Kohut's references in small type | Hebrew: `‹נדרים ח' רע"ב›` as printed, also when wrong; English: the right place in brackets |
| Kohut's corrections in Nathan's text | his ( ) → `「…」`, his [ ] → `『…』`; the English follows Nathan, or Kohut where only his reading makes sense (say so) |
| Kohut's gloss after the headword `(פי' …)`, his notes `*[אחי"ה …]`, footnotes, and entries with a star `*` | no; list the entries left out |

An entry with no star that Sefaria lacks, with a German gloss and bare references, is Kohut's too: leave it out and report it.

## 3. The files

1. `data\he\part-NN.he.txt`: one block for each entry, a blank line between; `<<headword>>` with the printed points, then the text as printed.
   `{page:lNNNN}` where a leaf begins, also inside an entry; a leaf with only notes gets its mark at the head of the next entry. No mark for
   FIRST when it opens with the end of an older entry. First part of a letter: the first block is the heading (`# אות …`). Last part: the
   closing rhyme is the last block (see the end of `part-51`).
2. `data\en\part-NN.en.txt`: one block for each Hebrew block, beginning `*Headword*: ` in transliteration.
3. `data\en\part-NN.notes.json`: `{"1": {"he": "…", "note": "…"}}` for each `⚠1`, `⚠2` … of the English (only real doubts).
4. `data\sefaria\part-NN.json`: `{"section": "Letter …", "rows": {"1": 2, …}}`, block number → number of the entry in Sefaria's list (entry 1 is the
   letter's title). Match the headword and the first words.
   An entry whose text stands INSIDE a longer Sefaria entry (another number, or a number of the part before) goes in a second list:
   `"inside": {"1": 300}`. Search the letter in Sefaria before you leave an entry without a number.
5. `data\work\refs-NN.tsv`: every reference, one a line: 4 to 8 words of the passage, TAB, the place, TAB, scope or nothing. Check all in one
   call: `py -3.13 -I ..\tools\corpus_find.py --batch data\work\refs-NN.tsv --not "Sefer HeArukh"`. "At the cited place" is enough; read the
   others, and every "near" or "fuzzy" one, in place. The same tool answers single questions (`"words" --in Bavli`, `--work`, `--expect`).
6. `data\work\reports\part-NN-make.md`: first and last headword; Kohut's entries left out; doubtful readings with the leaf; references that did
   not match or were not found; cited works that are not on disk; agreement with a commentary (`scripts\overlap.py NN`).

## 4. The English

Close, literal, academic, in clear modern sentences; the order of the Hebrew where English allows. Translate what Nathan says, not what we know.

- **Short Aramaic phrases: read the passage in its context on disk first.** Most errors of sense were made here.
- References with the full name and Sefaria's numbers: `[Nedarim 8a]`, `[Mishnah Shabbat 6:1]`, `[Yerushalmi Berakhot 2:3]`, `[Genesis Rabbah 12:3]`,
  `[Tosefta Shabbat 4:2]`, `[Num 25:12]`. Every quoted verse has one. Pesikta by Buber's leaves: `..\corpora\pesikta-buber\buber_page_map.csv`.
- A Midrash passage stands in double quotation marks, its verses in single ones; Nathan's own words stay outside. Kohut's own marks „…" are not kept in the Hebrew.
- Arabic, not "the language of Ishmael"; Muslims or Arabs; the Christians for a medieval אדום; Hebrew for לשון הקודש. A Jewish date gets its
  common-era year in brackets. After a quotation in marks, nothing for עכ"ל.

| Hebrew | English |
|---|---|
| בר"ג דפ' X, בס"ג דפ' X, בגמ' X | at the beginning / the end of the Gemara of chapter *X*; in the Gemara on "X" |
| בפ"ק, בפ' ב' ד… | in the first, second … chapter of … (ordinals in words; the chapter's name when Nathan gives it) |
| פי'; פ"א; ס"א; בע' X | Explanation:; Another explanation:; Another version:; in the entry *X* |
| בלע"ז (Nathan); בל"ר (Mussafia); בל"י; בלשון ישמעאל | in the vernacular [Italian]; in the language of Rome [Latin]; in Greek; in Arabic |
| תרג'; תר"י | the Targum renders; the Targum Yerushalmi (the bracket says Pseudo-Jonathan or the Fragment Targum) |
| ר"ח; ת"ר; ש"מ; וכו'; ז"ל | Rabbenu Ḥananel; Our Rabbis taught; Learn from this; etc.; of blessed memory |

A foreign gloss that you cannot identify, an abbreviation that you cannot resolve, a reading that you cannot decide: `⚠n` and a note.

## 5. Finish

`py -3.13 -I scripts\check_part.py NN` until it shows no fault. Then a last message of at most 150 words: rows, Sefaria numbers, first and last headword
and where the part stops, whether an entry starts on FIRST, the last line of the check, and what the editor must decide.
