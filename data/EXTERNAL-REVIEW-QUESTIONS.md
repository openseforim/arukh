# Questions for an outside review: the *Arukh* reader, letters ו, ז and ח (parts 1–20)

Written 16-Dec-2026. The Hebrew of the reader was read against the scan of Kohut's edition two or three times, so a
further look at the page will not settle these points. Each question below needs **research outside the scan**: a
dictionary, a critical edition, a manuscript catalogue, a text that is not on Sefaria. Each can be answered alone.

**How to read an item.** `14.9` = part 14, row 9 of `data/he/part-14.he.txt` (the reader:
`https://openseforim.org/arukh/part-14.html`). The 139 open ⚠ notes of parts 1–20 are in
`data/en/part-NN.notes.json`; the works that the *Arukh* cites and that we could not open are in
`data/MISSING-SOURCES.md`; the places where Nathan's words agree with a commentary are in `data/sources/overlap.csv`.

**What an answer should give:** the source (edition, page, or manuscript and folio), the reading or identification,
and how sure it is. "Not found in X" is a useful answer too, if X is named. A row number can be one off after a
review; the headword beside it decides.

**Books named below are suggestions from memory, not checked:** verify the title before you rely on it.

**Round 1 (16-Dec-2026):** a first set of answers, with what was checked and what was changed, is in
`EXTERNAL-REVIEW-ANSWERS.md`. Items settled there are marked **[settled]** below; items it corrected are marked
**[corrected]**. Everything else is still open.

---

## A. Nathan's vernacular (Italian) glosses that we could not identify

Nathan's בלע"ז is the Judeo-Italian of 11th-century Rome. The standard collections should have most of these
(suggested: the studies of the *Arukh*'s vernacular glosses by L. Cuomo; D. S. Blondheim, *Les parlers
judéo-romans*; Kohut's own index volume).

| # | Place | Gloss as Kohut prints it | What we have |
|---|---|---|---|
| A1 | 1.6 וַטְיַב | "בלע' כן שם האבר להפך" | Nathan says the vernacular name of the member is the word "read backwards". Which word? |
| A2 | 2.2 זאזא | "עץ ששמו רידא" (first print: דירא) | A tree. Not identified |
| A3 | 8.4 זַרְדְּתָא | "פי' ייזבא" | Kohut: service tree or jujube; Rashi: hawthorn. Is ייזבא Italian (*giuggiola*?) or Aramaic? |
| A4 | 9.4 חָבַט | "דהיא טבא בקילטא" | **[corrected]** Not a gloss of Nathan: the Aramaic of the Pesikta (4:3) and of Genesis Rabbah 7:2. Open: what קילטא means there |
| A5 | 9.21 חַבָּק | "ומשימין בה קוצה ומגביא גילי" | **[settled in part]** מגביא גילי = alum (Menaḥot 42b, Rashi). Open: קוצה |
| A6 | 12.1 חֲזִינָא | "דשטולצ"ו" (Sefaria: רושטול"נו) | Not identified |
| A7 | 14.10 חַכָן | "וינינ"ו" (Sefaria: וילי"נן) | Kohut: *veneno*, poison. Is *venino* an attested form? |
| A8 | 15.13 חל | "דנטא" (Sefaria: רוט"ה) | We read *danza*; Sefaria's form looks like *rota* (a round dance). Which did Nathan write? |
| A9 | 15.20 | "ובלע"ז פורקקלי" | **[settled]** *porcacchie*, purslane (the reader had it; Rashi has the same gloss on Megillah 18a) |
| A10 | 17.1 חלף | "קרטקא" (MS: קטרטא) | Kohut thinks of *cortex* / *corteccia* or *carta* |
| A11 | 18.22 חמט | "קומפלינו" | Kohut reads *complico* and says Nathan misunderstood Rav Hai's Arabic *ḥamīṭa* |
| A12 | 19.5 חָמַס | "טורמסין בלעז עוגה" | **[corrected]** The words are the Gaon's, not Nathan's. Open: which language, and the word *turmos* |
| A13 | 18.10 חִלְתִּית | "לזרו פודולינטו" | Kohut corrects to *laserpitium*. What do the manuscripts read? |
| A14 | 11 חוור | "קטארט"א" | We give *cataratta* after Kohut. Attested in this sense (a white film on the eye)? |

**One general question (A15):** Mussafia writes בל"ר, "in the language of Rome". We render it "Latin" for him and
"Italian" for Nathan's בלע"ז. Is that division right for every gloss of Mussafia, or does he also mean Italian?

## B. "בטיית": Nathan's word for Arabic

Three entries call a word "בטיית" (6.1 זן: מנטקא, a belt; 12.1 חזינא: "שמו זוג בט"ית"; 19.14 חמר: "נקרא בטיית חמאר").
We read it as "in the language of the Ṭayyāyē", that is Arabic, and Rapoport (note 17) takes it as everyday Arabic.

- **B1.** Is the form בטיית (or בטייעא) the usage of Rav Hai Gaon, and does Nathan have these three glosses from a
  Geonic source? J. N. Epstein's edition of the Geonic commentary on Tohorot (1921–24) and his study of 1915 compare
  each gloss with the *Arukh*: do these three stand there?
- **B2.** 18.10 חלתית: Kohut says that the words "הם הכי" are a corruption of words from Rav Hai's commentary on
  Tohorot ("הס הכי בטיי…"). What is the full sentence in Epstein's edition?
- **B3.** 16.15 חלם: "ובלש' ארמי הרני" for the mallow. Which Aramaic or Syriac word is this (Löw, *Flora der Juden*;
  Payne Smith)?

## C. Is the agreement with Rabbenu Ḥananel independent evidence?

Our strongest finding: in at least 42 entries of ו–ח Nathan has a run of 7 to 110 words of Rabbenu Ḥananel's
commentary, nearly always without his name (`data/sources/overlap.csv`). The risk is that the printed commentary
was itself made up, in places, from the *Arukh*.

- **C1.** For each tractate of the Vilna Rabbenu Ḥananel (Shabbat, Eruvin, Pesaḥim, Yoma, Sukkah, Beitzah, Rosh
  Hashanah, Ta'anit, Megillah, Mo'ed Katan, Ḥagigah, Bava Kamma, Bava Metzia, Sanhedrin, Makkot, Shevu'ot, Avodah
  Zarah, Horayot): from which manuscript was it printed, and did the editors fill gaps from the *Arukh* or from
  other quotations? (The Vilna editors' notes; the Metzger and Lev Sameaḥ editions' introductions.)
- **C2.** The printed "Rabbenu Gershom" on Bekhorot 7b says in the edition that its text was filled in from the
  *Arukh*. Where else in that commentary (Bekhorot, Ḥullin, Keritot, Bava Batra, Ta'anit, Tamid, Menaḥot, Arakhin,
  Temurah, Me'ilah, Makkot) is this so? And which of these commentaries are held today to be Rabbenu Gershom's own,
  and which the "Mainz commentary"? (**Abraham** Epstein, "Der Gerschom Meor ha-Golah zugeschriebene Talmud-Commentar",
  Steinschneider Festschrift 1896; later work of A. Grossman and I. Ta-Shma.)
- **C3.** What did Kohut himself say, in the introduction to *Aruch Completum*, about Nathan's use of Rabbenu
  Ḥananel's written commentary? Do our 42 entries add to his list, or repeat it?
- **C4.** Nathan names "פי' מגנצא" (9.2, on Menaḥot 18a) and "ר' ניסים" (9.8, on Eruvin 42b). Neither is in the
  printed commentaries. Are they known from elsewhere? **[settled for Menaḥot 18a:** Tosafot there has both
  readings, Rav Nissim's and "some explain"**]**; the Eruvin place is open.

## D. Rav Hai Gaon and other Geonim: find the passage

Each of these is cited by name and is not in the Geonic responsa on Sefaria. B. M. Lewin's *Otsar ha-Geonim*
gathers such citations by tractate (often from the *Arukh* itself: say so if the *Arukh* is the only source).

| # | Entry | Words | Tractate |
|---|---|---|---|
| D1 | 4 זיידן | "ורב האי גאון ז"ל היה שונה סוסא דבאזיאראן" | Shabbat 94a–95b |
| D2 | 7 זק, זר | Rav Hai's explanations | Berakhot 54a, 58b; Shabbat 155a |
| D3 | 10.10 חַג | "ואמר רב האי גאון הכל חייבין בראייה…"; "פי' גאון לשון חג כמו ריקוד" | Ḥagigah 2a, 10b |
| D4 | 10.17 חַד | "פי' רב האי" | Berakhot 28a |
| D5 | 12.4 חזר | "פי' רב האי גאון חיזרא" | Berakhot 12a in Kohut (12b in Sefaria's text) |
| D6 | 14.15 חַל | "ורב האי פי' מוהל ושותה" | Eruvin 37a? |
| D7 | 19.5 חמס | the Gaon's "סרמיטין לשון סירמוט" (Sefaria: סירטוט) | ? |
| D8 | 4 זין | "this is the explanation of a Gaon" | Bava Batra 4a |

## E. "Targum Yerushalmi" readings that are in no Targum we have

Nathan (and Kohut, who adds [א'] for Pseudo-Jonathan and [ב'] for the Fragment Targum) quotes these forms. They are
not in Pseudo-Jonathan or in the Fragment Targum of Sefaria (Venice 1591). **Please look in Targum Neofiti, its
marginal glosses, the Genizah fragments of the Palestinian Targum (Klein) and the manuscripts of the Fragment Targum
(Paris 110, Vatican 440)**; the Comprehensive Aramaic Lexicon has all of them.

| # | Entry | Verse | Nathan's form | What the texts on disk have |
|---|---|---|---|---|
| E1 | 3.14 זהר | Gen 37:9; Deut 17:3 | שימשא וזיהרא | סיהרא |
| E2 | 7.8 זק | Gen 21:14 | זיקין דמיא | קרווא דמיא  **[close parallel:** Neofiti "וזיק דמיין"; Exod 15:8 "היך זיקיא"**]** |
| E3 | 8.5 זרז | Exod 12:33 | למזרזא | לשלחותהון |
| E4 | 9.5 חב | Lev 20:20 | חביבאה | אחבוי |
| E5 | 10.5 חברבר | Gen 19:11 | מחו בחברברי | בחדברה; בחוודרוריא |
| E6 | 10.15 חגר | Exod 6:12, 6:30 | חגר ממלל | קשי ממלל  **[settled:** Neofiti has חגר ממלל at both verses, margin קשי; read in the Aramaic Lexicon, 17-Dec-2026**]** |
| E7 | 10.18 חד | Lev 19:26 | חדודי עיינין | אחודי עיינין |
| E8 | 11.25 חז | Lev 21:20 | חזוייה חשיך | דחסר כולייא |
| E9 | 12.11 חט | Num 31:50; Gen 33:13 | מפרנקיתא ומחטיתא; מתחטיין | חטייתא מפרנקתא; חטין |
| E10 | 14.9 חכם | Gen 4:1; 19:5; 27:23 | ואדם חכים ית חוה; ונחכם; ולא חכים | ידע |
| E11 | 16.2, 16.4 חלזון | Lev 21:20; Deut 28:42 | חלזונא | דחילזון; חלנונא |
| E12 | 10.13 חגס; 14.11 חכן | Prov 30:26, Ps 104:18; Prov 18:8 | חגסי; דחכיננא | חנסי, לטפזיא; דשגושא. **[corrected]** These are the Targum to the Writings, not a Targum of the Torah: look in the editions of Targum Proverbs and Psalms, not in Neofiti |

**E13.** If Neofiti or its margins have a good share of these, that is evidence on which Palestinian Targum was
read in Rome about 1100. Has this been studied (for example in the editions of Neofiti's glosses)? **[lead:** S.
Speier, "היחס שבין ערוך ובין תרגום ניאופיטי 1", *Leshonenu* 31 and 34; not yet opened**]**

## F. Passages of the lost *Yelamdenu*

Nathan quotes "ילמדנו" in these entries; the passage is not in either printed Tanḥuma. Please check the collections
of *Yelamdenu* fragments (suggested: the Genizah fragments published by L. Ginzberg and J. Mann; Grünhut's *Sefer
ha-Likkutim*; the *Yalkut Talmud Torah*; M. Bregman's work on the Tanḥuma-Yelamdenu literature) and Buber's list of
the *Arukh*'s Yelamdenu citations in the introduction to his Tanḥuma.

| # | Entry | Section named by Nathan | Key words |
|---|---|---|---|
| F1 | 5 זמיון | end of *Aḥarei mot* | זמיון |
| F2 | 5 זמר (the entry on Zimri) | (none) | **[corrected]** "למה נקרא שמו זמרי … עד שהזמיר בשרו כביצה מוזרת". ("התחיל לזמרה להן" is another entry, from the Pesikta of *Zakhor*, not *Yelamdenu*) |
| F3 | 6.1 זן | *Ve-attah tetsavveh*; *Va-etḥannan* | "אהרן התיר זוני שלו והעמידו בבימה" |
| F4 | 8 זרוע | beginning of *Pinḥas* | **[corrected]** "אתה למדת סניגורא על בני בלשונך טול את הלחי …" ("מניין לזרוע שהוא יד" is the Tosefta) |
| F5 | 14.7 חך | *Kedoshim* | found only in Otzar Midrashim, "Yelamdenu" 45 |
| F6 | 19.5 חמס | "ותדבר מרים ואהרן" | אסטסינות (the list of women's traits; cf. Genesis Rabbah 45:5) |
| F7 | 20.1 חמש | beginning of *Emor* | (Kohut: not in the Tanḥuma) |

## G. Nathan's readings of the Talmud against the printed text

In each place Nathan's wording differs from the Vilna text on Sefaria. **Is his reading in a manuscript?** (R. N.
Rabbinovicz, *Dikdukei Soferim*; the Friedberg "Hachi Garsinan" site; for Ḥullin, the Hamburg and Vatican
manuscripts.) A yes gives the reader a note of real value; a no may mean a slip of Nathan or of his copyists.

| # | Entry | Place | Nathan | Vilna |
|---|---|---|---|---|
| G1 | 2.22 זג | Bava Kamma 10b | לא צריכא דיזגא מיזגא | דבהדי דסמיך בהו תבר |
| G2 | 2.24 זג | Pesaḥim 74b | כזוגא חיוורא | כזוזא |
| G3 | 5.1 זכורו | Tosefta Shabbat 7:14; Sifrei Deut 171 | המעביר ז' מיני זמר זכורו על העין | זה המעביר על העין |
| G4 | 9.3 חב | Menaḥot 63a | קא מבחבוחי | מנבח נבוחי |
| G5 | 9 חב, חבס | Bava Kamma 81a; Bava Metzia 80b | חובו של אילן; בשחבסו | אובו; בשחבטו |
| G6 | 10.7 חבש | Ḥullin 52a | כל דחביש / דחביט חיישינן | כל מידי דמשריק… |
| G7 | 10.19 חד | Kiddushin 81b | אנא חדוותא | חרותא |
| G8 | 11, 13.1 | Ḥullin 93a | חוורתא; חמשה חוטי אית בחיותא | תרבא; חמשא חוטי הוו |
| G9 | 11 חזז | Ḥullin 47b | כחזוותא דאופתא | בחזותא |
| G10 | 11 חוור | Pesaḥim 42b; Kiddushin 39a | דחיזרא; "לא חיורתי" | דחיורי; (not there) |
| G11 | 13 חט | Zevaḥim 68b; Bekhorot 35a | שנחטטה עינה; רב פפא | שנסמית; רבא |
| G12 | 15.3, 15.14 חל | Ḥullin 95b; Ḥullin 120a; Bava Metzia 83b | מחליל רישא במיא; חלא דקריש; חלא בר חמרא | מחוור רישא; חלב דקריש; חומץ בן יין |
| G13 | 20.1 חמש | Horayot 13b | האוכל פת חיטין | פת פחמין |
| G14 | 11.29, 13 | Mishnah Kilayim 6:4; Menaḥot 8:6; Kelim 14:1 | חזיז; קרוחים וחטולים; חטפא | עזיז; קרותים והטולים; חטיפה |

## H. Midrash passages that our texts do not have

Please check the critical editions and their apparatus (Theodor–Albeck for Genesis Rabbah, Margulies for Leviticus
Rabbah, Buber for Lamentations Rabbah, Mandelbaum and Buber for the Pesikta).

- **H1.** 10.12 חגל: Genesis Rabbah 17:3, "והות חגלת נגידה לה" (Sefaria has only Nathan's "other version").
- **H2.** 11.3 חדל: Genesis Rabbah 48:16, the word שְׁרִי.
- **H3.** 9.10 חבט: Lamentations Rabbah 1:4, "נסב חבוטא ומעיא" (Sefaria: בני מעיה, the reading Mussafia reports).
- **H4.** 13.6 חט: Leviticus Rabbah 29, the words on the sin-offering of Shavuot (we found them only in Yerushalmi
  Rosh Hashanah 4:8). Did Nathan's Leviticus Rabbah have them, or does he cite from memory?
- **H5.** 4 זיטייטוס: "ובמדרש מגילת אסתר". Which of the Esther midrashim (Abba Gorion, Panim Aḥerim, Lekaḥ Tov)?
- **H6.** 8 זרת: "the Pesikta, section *Zakhor*", not in Pesikta de-Rav Kahana. In Pesikta Rabbati?
- **H7.** 16.19 חלון: Leviticus Rabbah 24:7 reads "כהן גדול" where Nathan has "לכהן גבור". A variant?

## I. Words of realia: what is the thing?

For each, please check Löw (*Flora der Juden*, *Aramäische Pflanzennamen*), Krauss (*Lehnwörter*, *Talmudische
Archäologie*), Sokoloff's dictionaries and Kohut's own note (which the reader leaves out).

- **I1.** 2.2 זאזא: "ופרישים ודורמסקנין" (quinces and damask plums?).
- **I2.** 5.6 זלח: "טפקי בדראתא" (Kohut: Persian, raised floors).
- **I3.** 5.22 זמלסטר: "כוורדיקא", a dish.
- **I4.** 11.27 חזז: "שב חיטי ארזנייתא", a kind of wheat.
- **I5.** 16.6 חלט: "בחלוטין" (Genesis Rabbah 42:2 בחליטין): scalded cakes?
- **I6.** 16.9 חליטר: Mussafia calls it Greek, "those in charge of the dishes"; Kohut: Persian, a confectioner.
- **I7.** 13.1 חט: Nathan's "חיותא" in "five threads are in the ḥayuta": the kidney, the spleen, the womb?
  **[settled as probable:** the plain word for "the animal"**]**
- **I8.** 3.12 זהר: "חוטא דזהוריתא דשדתיה דומה בת דומה": is Dumah a name? **[settled:** no; Rashi: a suspected
  woman, daughter of a suspected woman**]**

## J. Two points on the edition itself

- **J1.** Kohut prints small drawings in two entries (12.4 חזר, two bent figures "from the Paris manuscript"; 16.3
  חלזון, a ring that Nathan drew). Which manuscript is it (BnF hébr. 1218–1221?), and is it online, so that the
  reader can link to the folio?
- **J2.** Kohut writes that he did not find the verse of "ולא חבלוני" (9.12 חבל). It is Dan 6:23. Is this already
  in the list of corrections to Kohut (S. Krauss, *Additamenta ad Librum Aruch Completum*, 1937)? If Krauss's volume
  has corrections for the entries of ו–ח, a list of them would let us check all 20 parts at once.
