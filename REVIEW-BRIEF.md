# Brief: the reviewer of one part of the *Arukh* reader

You did not make the part. Root and working rules: `BRIEF.md` (read it in full first; it is short, and its rules for layers, marks and English bind
you too). The task message gives `NN`, the leaves, the Sefaria key and the **kind of review**, "light" or "full". The maker's report,
`data\work\reports\part-NN-make.md`, names the doubtful places. Change the files of your part directly; touch no others.

## The Hebrew

First run `py -3.13 -I scripts\compare_sefaria.py NN` (writes `data\work\compare-NN.txt`: where the part and Sefaria differ) and, where our OCR page is
there, `py -3.13 -I scripts\check_ocr.py words NN` (words typed from Sefaria in place of the print).

- **Light** (since 22-Dec-2026, on test: in 304 entries of ד and ה the full reading found about a dozen faults in the Hebrew). Look at the print for:
  (a) every headword and its points, on a close crop; (b) every place where the part agrees with Sefaria against the OCR page or the text layer, and
  every place of `compare-NN.txt` where the sense changes; (c) every doubtful place of the report and every ⚠; (d) every word on which a correction
  of the English depends; (e) Kohut's references and corrections in the text; (f) the small page of each leaf
  (`data\work\strips\l<leaf>_page.png`): is an entry of Nathan or Mussafia missing, has one of Kohut's (star) got in.
- **Full**: all of the above, and every word of every row against the strips.

## The English (both kinds, all of it)

Sentence by sentence against the Hebrew: sense, omissions, additions, the term list, transliteration, quotation marks. Read each Aramaic phrase in its
passage on disk before you accept it. Run `data\work\refs-NN.tsv` again (`..\tools\corpus_find.py --batch … --not "Sefer HeArukh"`), and read in place
all that is not "at the cited place", and every "near" or "fuzzy" answer. Where Nathan explains (פי'), compare Rabbenu Ḥananel, Rabbenu Gershom and
Rashi on the passage, and report agreement word for word. Settle each ⚠ that you can; number the rest again from 1.

## The sentence pairs, when the text is final

`py -3.13 -I scripts\seg_align.py dump NN`; write `data\seg\part-NN.align.txt` (form: `data\seg\part-48.align.txt`; the head of
`openseforim-kit\src\oskit\seg.py` explains it), then `check NN`, `apply NN`, `refjobs NN` (and `refapply NN`, `apply NN` if it lists jobs).

## Finish

`py -3.13 -I scripts\check_part.py NN` with no fault. The full report goes to `data\work\reports\part-NN-review.md`: every correction in one line (row, old →
new, kind: Hebrew word, headword points, sense, reference, form, note), the ⚠ left, agreement with commentaries, works not on disk. The last message
has at most 150 words: the number of corrections by kind, the three most important, the ⚠ left, the last lines of the check and of `apply`, how the
Hebrew was read, and what the editor must decide.
