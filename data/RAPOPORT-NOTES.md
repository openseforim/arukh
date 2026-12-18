# Rapoport's life of Nathan, tested against the letters ו and ז

Written 16-Dec-2026. S. J. L. Rapoport, *Toladot Rabbenu Natan* (1829; our text: Warsaw 1913), in the English of
`C:\Users\ezrab\Ezra Brandt\Claude\judaica\rapoport-toladot\data\en\` ("main" = `main.en.txt`, paragraphs 1–7;
"note N" = his note N, in the part file named). Tested against Nathan's own words in our *Arukh* reader, parts 1–8
(Kohut's text), with the texts on disk in `corpora\sefaria\`.

**The sample.** 214 rows: 187 entries of Nathan, 25 entries of Mussafia (☞), 2 closing rhymes; about 11,300 words
of Nathan once Mussafia's `(א"ב …)` and Kohut's `‹ ›` references are removed. The letters ו and ז are 217 of the
8,376 entries of Sefaria's whole *Arukh* (2.6%). A sample of this size can confirm a claim or show a counter-case;
it cannot refute a claim about the whole book. Every count below is "in ו–ז" unless it says "whole book".

**Whole-book counts** come from Sefaria's *Arukh* (`Reference\Sefer HeArukh.json`), which is a Lublin print with
Landau's German glosses, not Kohut's text. Mussafia's `<small>` parts were removed. In that print many of Nathan's
own source names stand inside parentheses together with the printers' references, so a whole-book count of source
names (Yelamdenu, Pesikta, Tosefta) is not reliable; the counts of named scholars are.

**Method.** Scripts in `arukh\data\work\` (prefix `rap_`): `rap_parse.py` (entries, Nathan's text only),
`rap_grep.py`, `rap_commentary_overlap.py` (runs of 4-word sequences shared with Rabbenu Ḥananel, Rabbenu Gershom
and Rashi that are **not** in the Bavli, Yerushalmi or Mishnah text, so the shared words are the commentator's own,
not a shared quotation), `rap_rate.py`, `rap_targum.py`, `rap_xref.py`, `rap_cites.py`, `rap_sefaria_counts.py`.
Every overlap of 7 words or more was read side by side with the commentary.

---

## 1. Rabbenu Ḥananel: Nathan names him in 4 entries and copies him without his name in at least 13 more

**(a) Rapoport.** "Most of all he received the greater part of his explanations from the commentaries of … Rabbenu
Ḥananel" (main, paragraph 4; Hebrew p. 12: ביותר קבל רוב פירושיו מפירושי … רבנו חננאל); note 42 (part 5): "The
explanations of Rabbenu Ḥananel are cited in very many entries"; Nathan was not his pupil.

**(b) Evidence.** Nathan names Rabbenu Ḥananel (פי' ר"ח ז"ל) in 4 entries: ורשכי (part 1), זוו (3), זין (4), זנר (6).
The three that can be checked are in Rabbenu Ḥananel's commentary on disk (ורשכי: "פי' ורשכי מרגליות", RḤ Bava
Metzia 51a; זוו: Shabbat 129b; זנר: Sanhedrin 49a, word for word, as `MISSING-SOURCES.md` already records). 95 of
Nathan's entries cite one of the 18 tractates for which Rabbenu Ḥananel is on disk. In 14 of them a run of 7 to 17
words of Rabbenu Ḥananel's own explanation stands in Nathan's text; only one of the 14 (זנר) names him:

| Entry (part) | Rabbenu Ḥananel | Longest run | Name given by Nathan |
|---|---|---|---|
| זקן (7) | Sanhedrin 42a | 17 words: "כמה ימים עד שנעשה זקן דיי כיון שלא נתברר לנו זכות נחתכהו …" | none |
| זירי (4) | Shabbat 123a | 15: "כולן קפיד עליהן שלא יתעוותו או יפגמו …"; then RḤ's "וכך זה מפורשין בתלמוד א"י", in Nathan "וכ"ה מפורש בתלמוד ארץ ישראל" | none |
| וה (1) | Mo'ed Katan 28b | 13 | none; given as "פ"א" (another explanation) |
| זק (7) | Sanhedrin 30b; Yoma 81a | 13 | none |
| זר (7) | Shabbat 155b | 13 | none; the *second* explanation is credited to Rav Hai |
| זג (2) | Sanhedrin 12a | 11 | none |
| ותר (1) | Megillah 8a | 10 | none |
| זוית (3) | Mo'ed Katan 18a | 9 | none |
| זיו (4) | Sanhedrin 31b | 9 | none; RḤ gives it as "יש מי שמפרש" |
| זנר (6) | Sanhedrin 49a | 9 | **ר"ח** |
| זוז (3) | Ḥagigah 5a | 7 | none |
| זמם (5, row 15) | Makkot 5a | 7 | none; RḤ calls it "ואנו קבלנו" |
| זמם (5, row 16) | Shabbat 111b | 7 | none |
| זיידן (4) | Shabbat 95b | 7 | credited to **Rav Hai** (see point 9) |

Two more 7-word runs were set aside: זהר (a variant of a Talmud quotation, not RḤ's words) and זקר (the passage is
inside Kohut's "delete" marks). Control: the same test against Rashi gave no run of 7 words in any of the 95
entries, and against the commentary printed as Rabbenu Gershom's (11 tractates, 39 entries of Nathan) none either.
In זג Kohut's added words (『ביקשו לעבר ולהוסיף חודש על שנה זו』, 『נאספו וקבעו להם נציב אחד』) are exactly Rabbenu
Ḥananel's words.

**(c) Verdict.** Confirms the dependence and adds its form: the named citations are a small part of it. Nathan
copies Rabbenu Ḥananel's written text (runs of 13–17 words, his phrase "תלמוד א"י"), usually without a name,
sometimes as the second explanation, once as RḤ's "some explain", once under Rav Hai's name. Rapoport's picture of
"very many entries" that cite RḤ is right in substance but describes only the visible part. The dependence on a
written copy fits Rapoport's view that Nathan was not his pupil.

**(d) Certainty.** High for the 14 entries (all read side by side). The rate (14 of 95) is a lower limit: Nathan's
short glosses (one or two words) cannot give a 7-word run, and Rabbenu Ḥananel on Bava Batra and Berakhot is not on
disk. One risk: some printed texts of Rabbenu Ḥananel were partly gathered from later quotations, the *Arukh*
among them [from memory, not checked]. Against this, in each of the 14 places the commentary goes on well beyond
the words that Nathan has (for example זירי, זג, זקן), so these passages are not a patchwork of *Arukh* entries. To
be sure: compare a manuscript of Rabbenu Ḥananel, and read the Vilna editor's note on his sources for each tractate.

## 2. Rabbenu Gershom: "cited in very many entries" does not hold, and there is no textual trace of his commentary

**(a) Rapoport.** Note 46 (part 6): "Rabbenu Gershom, the Light of the Exile, is cited in very many entries"
(Hebrew p. 60: מובא בערכים הרבה מאד, the same words as for Rabbenu Ḥananel in note 42). Main, paragraph 1: from
Rabbenu Gershom "he no doubt heard most of the explanations" of R. Makhir's alphabet; paragraph 5: from him "more the
explanations of halakhot and dialectic".

**(b) Evidence.** In ו–ז Rabbenu Gershom is named once (ורשכי, part 1: "ור' גרשום ז"ל פי' מצנפת שנותנין על
הפדחת שקורין פרונט"לי"), against Rabbenu Ḥananel's 4 (and his 14 silent uses, point 1). In the whole book (Lublin
print) "Rabbenu Gershom" stands in 11 entries (Alef 146; Gimel 17, 352; Daled 31, 196, 255; Vav 16; Ḥet 188; Ṭet
224, 250; Samekh 141), against about 105 for Rabbenu Ḥananel (ר"ח ז"ל, פי' ר"ח, רבינו חננאל; ר"ח as "new moon"
left out) and 60 for Rav Hai. The one explanation of his in ו–ז is a word gloss (a headband), not halakhah or
dialectic; Rashi on Bava Metzia 51a and Kiddushin 13a has a similar sense (silk bands, French *bindels*), so it is
close to the Mainz–French tradition; Nathan adds the Italian *frontale*. In the 39
entries that cite a tractate of the commentary printed as Rabbenu Gershom's, no run of his own words was found.

**(c) Verdict.** Contradicts the frequency ("very many entries"): about one tenth of Rabbenu Ḥananel's count in the
whole book. Qualifies the teacher relation: nothing in ו–ז shows a written Mainz source; Samekh 141 of the whole
book ("וכבר פי' הפרק מפי ר' גרשום") still points to oral teaching. That later scholars doubt that Nathan studied
with Rabbenu Gershom himself is already said in `arukh\BACKGROUND.md`; the counts here are new.

**(d) Certainty.** High for the counts (the name is unambiguous; the whole-book count is the Lublin text). The
commentary that Sefaria prints as Rabbenu Gershom's is commonly taken to be a Mainz commentary, not his own work
[from memory, not checked]; the null result shows that Nathan does not copy that text, not that he did not learn
from the man. Test the 11 named places against that commentary when those letters are done.

## 3. Nathan's languages: Rapoport's ranking holds; some of the rarer glosses are Rabbenu Ḥananel's

**(a) Rapoport.** Main, paragraph 3 (part 2): Nathan was "very skilled" in Arabic, learned by study; in Greek he
"did not reach its inner nature", and Mussafia "explained them all"; Latin he knew only through Italian, which he
knew well, "as is seen from all his vernacular glosses"; Persian in note 6 (part 1), mostly "in the name of some
Gaon". Note 17: *bitiyyat* (בטיית) means the common speech, Italian or Arabic.

**(b) Evidence.** Glosses in Nathan's own words in ו–ז (entries):

| Language | Entries | Words |
|---|---|---|
| Italian (בלע"ז, שקורין, והוא) | 9 | וילון *cortina*, זבל *pala*, זן *cingolo*, זונין *gioglio*, זרז *cinghia*, זרניך *orpimento*, זרף *verruca*, ורשכי *frontale*, זנגביל *zenzevero*, *cinnamomo* |
| Arabic (ל' ישמעאל; בטיית) | 7 | זבן *zubb*, זווד *mizwad*, זנגביל *dārṣīnī* (from "the responsa"), זונין *zuwān*, זרדא *zard*, זרניך *zarnīkh*; זן: "ובטיית מנטקא" (*minṭaqa*) |
| Greek (ל"י) | 4 | זמית *zōmos*, זן *zōnē*, זנר (Rabbenu Ḥananel's words), זיטא (the Greek letters) |
| Persian | 2 | זיידן (Rabbenu Ḥananel's words, credited to Rav Hai), זהרא ("וזה השם לשון פרסי הוא") |
| Aramaic (ל' ארמית; ל' כשדי) | 3 | זן *kamra*, זק *zikukin de-nur*, זנגביל *kinnuma* |
| Latin | 0 | |

Mussafia, in the same letters (his additions and his 25 entries): Greek in 19 entries, Latin in 6, Arabic in 3.
In זיטא Nathan explains the Midrash's *zeita / hepta, theta / okto* and adds that "in their letters *theta* stands
in the place of our *ḥet*"; Mussafia corrects it: the eighth number-letter is *eta*, and he explains the Greek
count (part 4). In זן the *bitiyyat* word *mantka* is Arabic (Kohut reads מנטקא), beside the Italian *cingolo*.

**(c) Verdict.** Confirms the ranking (Italian, then Arabic; Greek weak and corrected by Mussafia; no Latin of his
own) and Rapoport's reading of *bitiyyat* as common Arabic (note 17). Adds: two of the six Greek and Persian
glosses are not Nathan's knowledge but Rabbenu Ḥananel's text (זנר, זיידן). The Arabic words are not in Rabbenu
Ḥananel's commentary on disk; they are names of goods and materials (spices, a mineral, a sack, mail, a weed).
Rapoport's own guess in note 57 (part 7), that Rome had its learning and its Arabic partly from North Africa, the
home of Rabbenu Ḥananel, fits the Greek and Persian glosses better than his guess in note 14 that Nathan read Arab
medical books (see point 4).

**(d) Certainty.** Good for the counts (each gloss read in the Hebrew); the identifications of the Italian and
Arabic words are the translator's and Kohut's, not checked in a dictionary here.

## 4. ותן: the entry does not show an Arabic book of medicine

**(a) Rapoport.** Note 14 (part 2): in the entry ותן Nathan wrote "ותן is a sinew, in a book of medicines", and "the
meaning is without doubt some medical book in the Arabic language, for only in that language" is *al-watīn* the
sinew of the heart; so Nathan read Arab medical books (also note 52, part 6).

**(b) Evidence.** Part 1, row 20, the whole entry (12 words): "גידי פחדו ‹איוב מ', י"ז› תרג' וְוִתְנַיָּא דפחדוהי.
פי' וותן הוא גיד בספר רפואות." Rapoport's quotation is exact. But the word is the Targum's own rendering of גידי
("sinews") in the verse that Nathan quotes; the entry names no language and no book.

**(c) Verdict.** Qualifies. The Targum already gives the sense "sinew"; "a book of medicines" can be a book in
Hebrew or Aramaic as well as in Arabic. The entry proves that Nathan used a medical book, not that it was Arabic.

**(d) Certainty.** Medium. Needed: whether ותין / וְתִינָא occurs in the Hebrew medical literature before 1100 (for
example the book ascribed to Asaf) [from memory, not checked], and the reading of ותן in the manuscripts.

## 5. Tosefta: Rapoport's rule holds, and ו–ז gives a second fuller reading in the same chapter of Tosefta Shabbat

**(a) Rapoport.** Note 21 (part 3): "in every place where our master brings a *Tosefet*, he means the Tosefta"; from
the entry מרפא he argues that Nathan's Tosefta Shabbat, in the passage on "the ways of the Amorite", had words that
"the Tosefta of Shabbat that we have" has lost.

**(b) Evidence.** Nathan's four citations of a *Tosefet* in ו–ז are all in the Tosefta on disk: זלח (part 5),
"בסוף תוספת שבת אין מזלחין את הבית" = Tosefta Shabbat 16:3 (Lieberman); זרוע (8), "מניין לזרוע שהוא יד" =
Tosefta Shabbat 8:29 (Lieberman); זכורו (5), the necromancer = Tosefta Sanhedrin 10:3 (this sentence stands inside
Kohut's correction marks, in both his "delete" and his "add" form). The fourth, also in זכורו
(part 5, row 1): "בתוספת שבת ובספרי פ' שפטים ת"ר מעונן זה המעביר ז' מיני זמר זכורו על העין". The passage is
Tosefta Shabbat 7:14 (Lieberman) = 8:6 in the other edition, the chapter on the ways of the Amorite, and Sifrei
Devarim 171; both read only "זה המעביר על העין". The words "שבעה מיני זכור" are in the Bavli (Sanhedrin 65b) and
in Midrash Tannaim on Deut 18:10.

**(c) Verdict.** Confirms note 21 (4 of 4). Adds a second case to Rapoport's argument about מרפא, from the same
chapter of Tosefta Shabbat: Nathan's text of that chapter (and of the Sifrei) had the Bavli's wording. It may also
be Nathan's own harmonising with the Bavli; that he quotes the Tosefta and the Sifrei together, with one wording,
makes this possible. This place is not yet in `MISSING-SOURCES.md` (group C).

**(d) Certainty.** High that the words are not in the Tosefta and Sifrei on disk; open whether Nathan had a
fuller text. Needed: the Tosefta manuscripts (Erfurt, Vienna) and Lieberman's apparatus at Shabbat 7:14.

## 6. Midrash Rabbah of Exodus, Numbers, Deuteronomy: confirmed, but the material is there under another name

**(a) Rapoport.** Note 44 (part 5): "Rabbi Nathan nowhere in his book cites the Midrash Rabbah of Exodus, Numbers
and Deuteronomy … It is plain to see that all the midrashim of books 2, 4 and 5 were not yet before him."

**(b) Evidence.** Nathan's own text in ו–ז cites Genesis Rabbah often, Leviticus Rabbah in about 10 entries,
Lamentations, Midrash Tehillim and "the Midrash of the Scroll of Esther"; Exodus, Numbers or Deuteronomy Rabbah
never (the one "במד"ר" is in Mussafia's entry זיטימא, part 4). But Nathan's "Yelamdenu" on Zimri (זמר, part 5) is,
in a shorter form, Numbers Rabbah 21:3 and Tanhuma Pinḥas 2; in זר (part 7) the words "לזרנא ולבוטנא", which Nathan
quotes without a source, are in Leviticus Rabbah 18:4 and Numbers Rabbah 7:4 (Kohut's references).

**(c) Verdict.** Confirms the fact for ו–ז. Qualifies the inference: some of the material of Numbers Rabbah was
before Nathan, under the name Yelamdenu or as part of Leviticus Rabbah. What was "not yet before him" may be the
compilation and its title, not its contents.

**(d) Certainty.** High for the citations; medium for the inference (two places).

## 7. Yelamdenu and the Pesikta: Rapoport's "lost books" are partly found since; ו–ז has no Pesikta of Be-shallaḥ

**(a) Rapoport.** Note 19 (part 3): Nathan's Yelamdenu "is not our Tanḥuma, for many sayings are cited from it that
are not there". Note 20: Nathan's Pesikta is partly lost; he cites the Pesikta of *Zakhor* and of *Seliḥot* and
a lost Pesikta of *Va-yehi be-shallaḥ*.

**(b) Evidence.** Yelamdenu in 7 entries of ו–ז (8 citations). Found: וה in Tanhuma ed. Buber, Bereshit 33; זקן,
"כי בן זקונים … זיו איקונין", in the printed Tanhuma, Pekudei 11; זמר only in a short form (Tanhuma Pinḥas 2).
Found only in the Yalkut: ו"ו (Vayera, remez 86, "in the name of Yelamdenu", Kohut), זרוע (half, remez 771). Not
found: זמיון, זן (twice). The Pesikta in 9 entries (וה, זהיין, זחל, זמיון, זמר, זן, זנם, זנס, זרת): 8 are in
Pesikta de-Rav Kahana as Buber edited it (1868; Kohut cites its pages); זרת ("Pesikta of *Zakhor*") is not, and
Kohut says so. No citation of the Pesikta of Be-shallaḥ in ו–ז.

**(c) Verdict.** Confirms note 19 for most of the Yelamdenu passages (4 of 7 not in either Tanhuma). The Pesikta
material was largely recovered by Buber's edition, 39 years after Rapoport, and Kohut's references show it; this is
later scholarship, not a finding of ours. The Be-shallaḥ Pesikta is not tested.

**(d) Certainty.** High (searched in the texts on disk; details in `MISSING-SOURCES.md`, groups B and C).

## 8. "Targum Yerushalmi" is not one text

**(a) Rapoport.** Note 44 (part 5): Nathan "nowhere cites the Targum of Jonathan on the Torah; rather, he calls the
Targum that is ascribed among us to Jonathan by the name 'Jerusalem Targum'".

**(b) Evidence.** Nathan never says "Targum Jonathan" in ו–ז (whole book, Lublin: 4 entries). His "Targum
Yerushalmi" readings on the Torah in ו–ז (`rap_targum.py`): in Pseudo-Jonathan 2 (Gen 24:32 זממי גמליא, זמם;
Exod 15:8 זיקין, זק); in the Fragment Targum 3 (Exod 29:17 ותשזג, זג; Gen 14:5 זויתניא, זיו; Num 31:3 אזדינו, זין);
in neither 4 (Lev 8:21 שזג, זג; Gen 37:9 זיהרא, זהר, where Pseudo-Jonathan has סיהרא; Num 31:50 זמרגדין, זמרגד;
Gen 21:14 זיקין דמיא, זק). Kohut already marks Nathan's citations "I" or "II" (『א'』, 『ב'』).

**(c) Verdict.** Confirms the name; qualifies the identification. Nathan's "Targum Yerushalmi" covers the text we
call Pseudo-Jonathan, the Fragment Targum and readings in neither (perhaps of the Neofiti type). Kohut had already
separated I and II; the count of readings in neither is ours.

**(d) Certainty.** High for the searches. Needed: Targum Neofiti and the Genizah fragments (not on disk; Sefaria
has Neofiti for Genesis 1 only).

## 9. Rav Hai and the Geonim come to Nathan through Rabbenu Ḥananel

**(a) Rapoport.** Main, paragraph 4: Rabbenu Ḥananel's words are "words of tradition from the Geonim … and in
particular from Rav Hai, through the responsa that he sent to him" (note 42).

**(b) Evidence.** Geonim named in ו–ז: Rav Hai 3 (זיידן, זק, זר), "a Gaon" 1 (זין), "the responsa" 1 (זנגביל). In
זיידן (part 4) "ורב האי גאון ז"ל היה שונה סוסא דבאזיאראן וכך פי' הנץ וכיוצא בו שהמלכים צדין בהן עופות …" is
the text of Rabbenu Ḥananel on Shabbat 95b ("[דבי וויאדן] הנץ וכיוצא בו שהמלכים צדין בהן עופות … בלשון פרסי
כאזיאר", with כ for ב), which does not name Rav Hai. In זר (part 7) Nathan copies Rabbenu Ḥananel's explanation
without a name and credits the next one to Rav Hai.

**(c) Verdict.** Confirms Rapoport's chain with a concrete case: what Nathan gives as Rav Hai's reading stands in
Rabbenu Ḥananel's commentary. Correction for our own files: `MISSING-SOURCES.md` lists Rav Hai's reading in זיידן
under group B ("not found"); it is in Rabbenu Ḥananel on Shabbat 95b.

**(d) Certainty.** High for the text; which way the name went (Rav Hai → Rabbenu Ḥananel → Nathan, or Nathan
knowing the Gaon's source by another way) is open.

## 10. The order of the roots: confirmed exactly for ז

**(a) Rapoport.** Main, paragraph 6, and note 56 (part 7): Nathan makes "one letter or two the root"; "he set the
letter ז alone after the word זו"; "the letter ו alone for the roots אוה and הוו".

**(b) Evidence.** In Kohut's order the two entries with the headword ז alone (part 3, rows 31–32: אתזון from אזה,
and ניתזין / התיז / מתיזות) stand after the last זו- entry (זוית) and before זח. The Lublin print has here the
headword זז (two letters). Of the 188 entries of the letter ז (Nathan and Mussafia), 2 have a one-letter headword
and 41 a two-letter one (זב, זג ×9, זה ×3, זך, זל, זן ×4, זק ×5, זר ×6 …). In the letter ו the one-letter entry
ו"ו (part 1) is about the letter *vav* itself, with no words of the roots אוה or הוו.

**(c) Verdict.** Confirms the ז case and the method; Kohut's text (from Venice 1531) keeps the old form that
Rapoport describes, and the Landau-type print has changed it. The ו case is not visible in the letter ו.

**(d) Certainty.** High for ז; the ו case needs the entries of אוה / הוו in the letters א and ה.

## 11. How Nathan cites the Talmud: Rapoport names one locator of three

**(a) Rapoport.** Note 65 (part 8): Nathan, "in always adding to the note of the chapter also the Mishnah on which
that passage of the Gemara … stands … and so in nearly all the entries" (Hebrew p. 70: וכן כמעט בכל הערכים).
Notes 7–10 (part 1): many entries give passages without any explanation.

**(b) Evidence.** A rough count of Nathan's locators in ו–ז (`rap_cites.py`, about ±10%): "in chapter X, in the
Gemara on [the mishnah] Y" about 136; "at the beginning / at the end of the Gemara of chapter X" (בר"ג / בס"ג)
about 125; chapter only about 109, most of them citations of the Mishnah itself, where the chapter is enough. 38 of
the 187 entries have no word of explanation (no פי', כלומר, לשון), only passages.

**(c) Verdict.** Qualifies: the mishnah heading is used in about half of the Gemara citations; the other half use
the beginning or the end of the chapter's Gemara, which Rapoport does not describe. Confirms notes 7–10: one entry
in five is a collection of passages.

**(d) Certainty.** Medium (regex count, a sample read by eye).

## 12. Cross-references and the closing rhymes: what the printers did

**(a) Rapoport.** Note 62 (part 8): Nathan's references to other entries are often not found there, a sign that
entries fell out. Note 59 (c): "the printers did their own will, cutting from the introductions and the gates of the
book" (מהקדמות ושערי הספר), and left out Nathan's closing poems.

**(b) Evidence.** All 11 of Nathan's cross-references in ו–ז (בתולה, פיטורי, בסתן, טף, דרך, בב, אדר, גוהא, בטן,
דבר, אצבע) find their word in the target entry of the Lublin print (`rap_xref.py`); two only with a different
spelling (אדר: זבליגא, ס"א זמליגא) or under the two-letter root (בטן → the entry בט). Kohut prints Nathan's
rhymed close of each letter: "ערך וו נשלם. שבח לבורא עולם. וערך זיין להתחיל ולגמור. יסייעני לעורך צרור המור"
(part 1) and "נסדר ערך שביעי, תהלה לצור ישעי, נחוץ ינחצני במהירות, שמיני לערוך בזהירות" (part 8). The Lublin print
has only "נשלם ערך אות הויו", "נשלמה ערך אות הזיין" (and so for every letter).

**(c) Verdict.** Note 62: no counter-case to the claim, but in ו–ז no reference is dead. Note 59 (c): confirmed by
a concrete case Rapoport did not use: the rhymes at the end of each letter survive in Kohut's base text and were cut
to a bare colophon in the later print. The rhymes also show that Nathan called each letter a ערך, counted them (ז is
"the seventh"), and called himself "the arranger" (עורך); Rapoport writes only that "they called" the book
*Arukh* (main, paragraph 1). The rhymes give no date.

**(d) Certainty.** High for ו–ז. Whether Nathan's references are dead elsewhere must be tested letter by letter in
Kohut's text, not the Lublin print.

## 13. Spot-check of Rapoport's list of Landau's errors (part 10): one holds, one does not

**(a) Rapoport.** List of words (part 10): זהרא means fields and orchards, and זהררי the collectors of the orchard
tax, against Landau's "land-tax collector". זבזגא: "our brothers the merchants are examined at their nests", and
"nest" means "when they go to their eternal home" (Hebrew p. 87: בהלכם לבית עולמם); it is linked to "the preceding
entry", where זבזגא דמחוזא is "the small house and nest of the turtle (*Schildkröte*)".

**(b) Evidence.** זהרא (part 3, row 16): Nathan sends זהרא to בסתן, where it covers all the landed property,
orchards included, but not houses and slaves; זהרורי are "those appointed by the government to collect the tax of
the orchards"; "וזה השם לשון פרסי הוא". This agrees with Rapoport. זבזגי (part 2, rows 6–7): Nathan explains the
merchants' "nests" himself: "כלומ' במקום סחורתם נבדקין הנאמנין הן אם לאו", the place of their trade; Rashi on
Mo'ed Katan 28b: "אזבזגי - קיניה". The preceding entry explains זבזגי דמחוזא as "שרצים יבשים" (dried creeping
things; Mussafia: our copies read זבובי). "Turtle" (*Schildkröte*) is the German gloss of Landau's type of print
(Sefaria: [שילדקרעטע]), not Nathan's word.

**(c) Verdict.** זהרא: confirmed. זבזגא: Rapoport rightly rejects "lament", but his "eternal home" goes against
Nathan's own explanation, which he himself quotes, and his support rests on a gloss of Landau, whose glosses he
attacks in the same list.

**(d) Certainty.** High for the texts; medium for the sense of בית עולמם (it can mean only "their home"; the
English translation has "eternal home").

---

## Not tested, and why

- **Dates** (completion 15 Kislev 4861; death after 4866; Rashi's question): nothing in ו–ז dates the work; the
  rhymes have no date.
- **R. Moses ha-Darshan, R. Maẓliaḥ, R. Moses of Pavia, R. Makhir, Rav Ẓemaḥ's *Arukh*:** no mention in ו–ז (whole
  book, Lublin: Moses ha-Darshan 5 entries, Maẓliaḥ 7; "the commentaries of Mainz" are named at Mem 228). Rapoport's lists for Rav Ẓemaḥ and R. Makhir (notes 11–12)
  have no word in ו or ז.
- **The journey to Babylonia (note 58):** ו–ז has no eyewitness statement; Eastern knowledge comes with a source
  ("the responsa" on Chinese cinnamon in זנגביל; Rabbenu Ḥananel on the Persian falconers in זיידן).
- **Latin (note 16)** and **"the masters of Scripture" / Ibn Janaḥ (note 40):** no case in ו–ז.
- **The *She'iltot* and *Halakhot Gedolot* (main, paragraph 1; note 4):** no citation in ו–ז.
- **Nathan's view of aggadah and of charms (notes 54–55):** not examined.
- **Rapoport's critique of Landau** beyond the two words of point 13: it concerns Landau's edition, which is not
  on disk.
- **Kohut's own introduction** on Nathan's sources is not on disk, so what Kohut already said on points 1–3 could
  not be checked.

## What to look at when more letters are done

1. Run `rap_parse.py`, then `rap_commentary_overlap.py 4` and `rap_rate.py 7` on every new part; keep a table of
   named / silent uses of Rabbenu Ḥananel per tractate. Fetch Rabbenu Ḥananel on Berakhot and Bava Batra if a
   source for them appears; check the Vilna editor's notes on how each tractate's text was made.
2. The 11 named citations of Rabbenu Gershom (list in point 2): test each against the commentary printed as his and
   against Rashi.
3. Add each letter to the language table of point 3 (Nathan and Mussafia separately); mark glosses that come from
   Rabbenu Ḥananel or "the responsa".
4. Tally Yelamdenu, Pesikta (watch for *Be-shallaḥ* and *Seliḥot*), Tosefta, and the three kinds of "Targum
   Yerushalmi" readings, letter by letter.
5. Note 56's single-letter entries (ו for אוה / הוו; ד; ט; ר; ש) in the letters א, ד, ה, ט, ר, ש.
6. Every cross-reference of Nathan: resolve it in Kohut's text.
7. Rapoport's lists of words and names (parts 10–11) and his entries in notes 13–18, 47–48, 58, 62: check each
   one when its letter is done (ח: חבר, חירא, חל, חפה; כ: כדיי, כירי, כשת; and so on).
8. The closing rhyme of each letter: collect them; together they may show how Nathan numbered and named the parts.

## Added from the letter ד, parts 33–37 (18-Dec-2026): material for sections 1, 2, 3, 7 and 9

Not yet worked into the sections above; the places are in `data/REVIEW.md` ("Parts 33–37") and in
`data/sources/overlap.csv`.

- **Section 1 (Rabbenu Ḥananel without his name):** דל (Sukkah 56a), דלכון (Sukkah 44a), דלת (Eruvin 101a), דמע
  (Shabbat 142a–b, the whole explanation). Named once: דם (Bava Batra 107b, "אמר ר"ח ז"ל … קבלנו מרבותינו קבלה רב
  מפי רב"). The first explanation of דל on Bava Batra 35b is the one that Rashbam quotes in Rabbenu Ḥananel's name.
- **Section 2 (Rabbenu Gershom):** three unnamed uses with a textual trace, against the section's heading for ו–ז:
  דם (Keritot 4b, four runs of 7–11 words; Kohut's note 9 says so from a manuscript), דלף (Bekhorot 44a), דכן (Bava
  Batra 21a, 8 words; Kohut's note). The printed Rabbenu Gershom was in places filled in from the *Arukh*: weigh
  this before the heading is changed.
- **Section 9 (Rav Hai through Rabbenu Ḥananel):** דוכססטוס names Rav Hai, and the same words (11 runs of 7–14 words)
  stand in Rabbenu Ḥananel on Shabbat 79b, who quotes the Gaon: a clear case. דל has a responsum of Rav Hai on
  Shabbat 108a that Naḥmanides and Rashba quote in Rabbenu Ḥananel's name (Kohut's note).
- **Section 7 (Yelamdenu):** 11 more citations in these five parts (list in `data/MISSING-SOURCES.md`); Kohut marks
  several as not in the Tanḥuma.
- **Section 3 (languages):** Arabic in דליס and one more entry of part 35 and in part 34 (⚠6); Italian in
  דלמטיקיון (קלצי', פדולי, קפא); Mussafia's Latin and Greek in the ☞ entries of דנ (דנסטס, דנר).
