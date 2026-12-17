# Brief for the reviewer of one part of the *Arukh* reader

You are the reviewer of one part of the Open Seforim reader of Nathan of Rome's *Arukh* (Kohut's edition). Another
agent made the part; you did not. Your task: read all of it, Hebrew against the scan and English against the Hebrew,
correct every fault in the files, then write the sentence alignment. `NN` is the part number in two digits (the task
message gives it, with the leaves). Root: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\arukh\`. Sefaria key of the
letter ח: `Letter Chet`.

Read first, in full: `BRIEF.md` (the rules the maker had; they bind you too: layers, marks, term list, reference
forms), the sections "Parts 2–8" and "Parts 9–15" of `data\REVIEW.md` (the kinds of fault the reviewers found, with
counts: expect the same kinds; above all words typed from Sefaria's text in place of Kohut's, and headword points), and `C:\Users\ezrab\Ezra Brandt\Claude\judaica\AGENTS.md` (texts on disk in
`corpora\sefaria\`; rules for the English). The maker's short report, with the doubtful places and the references
not checked, is in `data\work\reports\part-NN-make.md`: look at each doubtful place on the scan and check the
references the maker left unchecked.

Files of the part (you edit these in place): `data\he\part-NN.he.txt`, `data\en\part-NN.en.txt`,
`data\en\part-NN.notes.json`, `data\sefaria\part-NN.json`. Keep the form `☞ {page:lNNNN} <<…>>` where a Mussafia
entry starts a leaf. Kohut's low-high quotation marks „…" inside Nathan's text are not kept (the words stay).

What to do:
1. **Hebrew against the scan.** Cut pieces of the 600-dpi pages with `scripts\crop.py` (names beginning `rNN_`) and
   compare every entry, **word by word on close crops, every row** (a view of the whole page is not a reading):
   headwords and their points, every word of Nathan, Mussafia's `(א"ב …)`,
   Kohut's references `‹ ›`, his corrections `「」` `『』`, the page marks. `py -3.13 -I scripts\compare_sefaria.py NN`
   writes a word comparison with Sefaria's text to `data\work\compare-NN.txt`: use it to find places to look at on
   the scan (the scan decides). Check that no entry of Nathan or Mussafia on the leaves is missing (also on pages
   that are mostly Kohut's notes) and that no entry of Kohut (marked `*`) got in.
2. **English against the Hebrew**, sentence by sentence: sense, omissions, additions, the term list, names of
   tractates, transliteration of headwords, quotation marks, resolved abbreviations. Short Aramaic phrases: read the
   Talmud passage in context in the corpus before you accept a rendering.
3. **References.** Check every bracketed reference in the English against the texts on disk with a phrase search
   (Bavli, Mishnah, Yerushalmi, Tosefta, Midrash Rabbah, Tanhuma, Pesikta, Yalkut on the Torah and on Nach, Targums,
   verses). Correct wrong ones. Where Nathan gives an explanation (פי'), compare it with Rabbenu Ḥananel, Rabbenu
   Gershom and Rashi on that passage if they are on disk (`Bavli commentary\`), and note word-for-word agreement in
   your report.
4. **⚠ notes:** resolve those you can (then remove the mark and the note, and renumber so that the marks run 1…n in
   order); keep the real doubts.
5. Run `py -3.13 -I scripts\check_part.py NN` until it shows no fault.
6. **Sentence alignment.** `py -3.13 -I scripts\seg_align.py dump NN` writes a draft; read the top of
   `scripts\seg_align.py` and look at `data\seg\part-05.align.txt` for the form; write `data\seg\part-NN.align.txt`
   so that each Hebrew piece stands beside its English piece (in entries long enough to divide), then
   `py -3.13 -I scripts\seg_align.py apply NN` and correct what it reports.

Rules: `py -3.13 -I`, with `sys.stdout.reconfigure(encoding="utf-8")` at the top of every script; write scripts to
files `data\work\rNN_*.py` with the Write tool, not shell heredocs. Do not run `check_refs.py --help`; use only its
`--phrase` form or your own search script. No web requests. No git, no site build. Touch only the files of your part
(other agents work on other parts at the same time).

Final message = your report: the number of faults corrected by kind (Hebrew readings; missing or extra words; sense
errors in the English; wrong references; terms and form), the 5–10 most important corrections with row and words,
the ⚠ notes left and why, places where Nathan's explanation agrees word for word with a commentary on disk (entry,
commentary, place, number of words), cited works or readings not found in `corpora\sefaria\` (work, headword,
words), anything the editor must decide, and the output of the last `check_part.py` and `seg_align.py apply` runs.

**Where the report goes (since the second run of ח, 16-Dec-2026):** write the FULL report described above to
`data\work\reports\part-NN-review.md`. Your FINAL MESSAGE is short, under 250 words: the number of faults corrected
by kind, how many of the Hebrew corrections were Sefaria's wording in place of the print's, the three most important
corrections, the number of ⚠ notes left, the entries where Nathan agrees word for word with a commentary on disk
(entry, commentary, place, about how many words), the last lines of the `check_part.py` and `seg_align.py apply`
runs, and anything the editor must decide now. Say plainly if any row was NOT read word by word on close crops.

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

**Two checks to run FIRST (since 17-Dec-2026), where the pages have our OCR (the letters ד and ה):**
- `py -3.13 -I scripts\check_ocr.py words NN` lists the words where the part has Sefaria's word and the page, by
  the OCR, has another: the mark of a text typed from Sefaria. Look at each of these places on a close crop before
  anything else. Many are only faults of the OCR; some are real.
- `py -3.13 -I scripts\check_ocr.py coverage <letter>` says if an entry of Sefaria's list has no row and is not in
  the reader, and on which leaf it most likely stands. An entry "to look at on the scan" in or beside your part:
  look, and add it if it is Nathan's or Mussafia's.
- If the maker left `data\work\refs-NN.tsv`, run it (`corpus_find.py --batch … --not "Sefer HeArukh"`) and look by
  hand only at the lines that are not "at the cited place". The list of the texts on disk is `CORPORA.md`.
These checks point at places; they do not replace the word-by-word reading of every row.

**The page strips (since 17-Dec-2026).** Every page of your part is already cut into strips:
`data\work\strips\l<leaf>_r1.png` … `_r8.png` (the right column, top to bottom), then `_l1.png` … `_l8.png` (the
left column). That is the reading order. Read the page from these strips (up to 8 images a turn); do not cut your
own strips with `crop.py`. Use `crop.py` only for a closer look: a headword's points, a doubtful letter, small type.
