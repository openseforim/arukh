# Works that the *Arukh* cites and that are not in the Sefaria texts

A running list (started 16-Dec-2026, at the owner's request). The agent and the reviewer of each part report the
references that they could not check; the editor adds them here. The list has three different cases, and a record of
what was fetched:

- **A. Known works that are not on Sefaria.** The work exists in print or in a critical edition, but Sefaria's export
  (`gs://sefaria-export/json/`) does not have it, or has only a piece of it.
- **B. Works that scholars do not have.** The work is lost, or is known only from quotations such as Nathan's own.
  The *Arukh* is then itself a witness of the text.
- **C. The work is on the disk, but the words that Nathan quotes are not in our text of it.** Nathan had another
  reading, another recension, or a longer text. These are the places where the *Arukh* is evidence for the history
  of a text. A wrong reference of Kohut that was corrected is not listed here (see `data\REVIEW.md`).
- **D. Fetched from Sefaria since** (was "on Sefaria, not on the disk").

"Cited in" gives the part number and the headword. "Not found" means: searched in the texts on the disk by a phrase.
A doubt about the group of an item is said in its line.

## A. Known works that are not on Sefaria

| Work | What Sefaria lacks | Cited in |
|---|---|---|
| Pesikta de-Rav Kahana, ed. Buber (Lyck 1868) | Buber's page numbers, by which Kohut cites; Sefaria has the text by piska only (the piska was found each time) | 1 וה; 3 זהיין, זחל; 5 זמיון, זמר; 6 זן, זנם, זנס |
| Targum Neofiti | **On disk since 22-Dec-2026** (`corpora\targum-etcbc`, whole, with its margin; results in `data/sources/other-witnesses.csv`). Before: Sefaria has only Genesis 1 (fetched and looked at, 16-Dec-2026). Needed to test Nathan's "Targum Yerushalmi" words that are in no printed Targum (group C) | 6 זעטוטי; 5 זמרגד; 8 זרז |
| Rabbenu Ḥananel on Bava Batra and on Berakhot | Sefaria has Rabbenu Ḥananel on 18 tractates (fetched); these two are not among them | 4 זין (Bava Batra 4a); 7 זק, זקן (Berakhot) |
| *Halakhot Pesukot*; *Seder Tannaim ve-Amoraim* | Not in Sefaria's export (listing of 16-Dec-2026). Named by Rapoport among the works of Nathan's time; not yet met in an entry | — |
| Kohut's Yerushalmi references by leaf and column of the Venice print | Sefaria numbers the Yerushalmi by chapter and halakhah; the leaf was not checked, the passage was found by its words | 2 and later, passim |
| A commentary on the Yerushalmi that Mussafia calls "המפרש" | Not identified, so not looked for | 8 זרזיר |

## B. Works that scholars do not have

| Work | What is known | Cited in |
|---|---|---|
| *Yelamdenu* | The lost Midrash that Nathan cites by this name. Parts survive in the two Tanhumas and in the Yalkut; where a passage was found there, the place is given | 1 וה (found: Tanhuma ed. Buber, Bereshit 33); 5 זמיון ("end of Aḥarei mot"; Kohut: quoted without its source in the Yalkut on Song of Songs, remez 985; the word was not found in the Yalkut on the disk); 5 זמר (Zimri: only a short form in Tanhuma, Pinḥas 2 and Numbers Rabbah 21:3; Midrash Lekaḥ Tov on Num 25:11 has it with "מרוב בעילות שבעל אותה", nearer to Nathan's words); 6 זן (on *Ve-attah tetsavveh* and on *Va-etḥannan*: not found); 8 זרוע (beginning of Pinḥas: only the second half, from "Resh Lakish said", is in Yalkut Shimoni on the Torah, remez 771) |
| A Midrash on the Scroll of Esther | Nathan: "ובמדרש מגילת אסתר"; Kohut: not in our texts; not in Esther Rabbah on the disk. Perhaps one of the smaller Esther midrashim (then group A); not looked for | 4 זיטייטוס |
| Explanations and readings of the Geonim | Rav Hai Gaon's reading "סוסא דבאזיאראן"; "this is the explanation of a Gaon" on Bava Batra 4a; "תשובות" on דארציני. Searched in the three collections of Geonic responsa on the disk (*Teshuvot ha-Geonim*, Harkavy, *Sha'arei Teshuvah*): not found. Most of Rav Hai's commentaries are lost. Found 16-Dec-2026 for זיידן: the explanation that follows Rav Hai's reading ("הנץ וכיוצא בו שהמלכים צדין בהן עופות") is in Rabbenu Ḥananel on Shabbat 95b, without Rav Hai's name (see `RAPOPORT-NOTES.md`, point 9) | 4 זיידן, זין; 6 זנגביל; 7 זק, זר (Rav Hai on Berakhot 54a, 58b and on Shabbat 155a) |

## C. On the disk, but Nathan's words are not in our text

| Work and place | What Nathan (or Mussafia) quotes, and what our text has | Cited in |
|---|---|---|
| Midrash Tehillim 22 | The word קונעתך is not in Sefaria's Midrash Tehillim; it is in Yalkut Shimoni on Nach, remez 687 (on Psalm 22), found 16-Dec-2026 | 4 זיטייטוס |
| Sifra, end of *Kedoshim* | A baraita on the necromancer "by his *zakhur*"; Kohut: not in our texts; not in the Sifra on the disk | 5 זכורו |
| Tosefta Shabbat (the ways of the Amorite) and Sifrei Devarim 171 | Nathan: "מעונן זה המעביר ז' מיני זמר זכורו על העין". Tosefta Shabbat 7:14 (Lieberman) and the Sifrei have only "זה המעביר על העין"; the words "שבעה מיני זכור" are in Sanhedrin 65b (checked 16-Dec-2026) | 5 זכורו |
| Sifrei Bamidbar 1 | "אין מזרזין אלא למזורזין": not in Sefaria's Sifrei; but Yalkut Shimoni on the Torah, remez 377, quotes the Sifrei with "ואין מזרזין אלא המזרזין", and the saying is in Makkot 23a and in Midrash Lekaḥ Tov on Exod 4:21 (found 16-Dec-2026). So Nathan's Sifrei had the words | 8 זרז |
| Pesikta, the section *Zakhor* | Not in Pesikta de-Rav Kahana (Kohut says so too); Kohut's Yalkut parallel (Ki Tetse, remez 938): the phrase is not in the Yalkut on the disk | 8 זרת |
| Tanhuma, Balak 17 (Kohut's reference) | The phrase was not found in either Tanhuma | 8 זרק |
| "Midrash Rabbah, section 2" (Kohut: במד"ר פ"ב) | Not identified | 8 זרק |
| Targum Yerushalmi, Exod 15:8 and Gen 21:14 | "זיקא", "זיקין דמיא": Pseudo-Jonathan has כזיקין and קרווא דמיא; the Fragment Targum on the disk does not have these verses | 7 זק |
| Leviticus Rabbah 12:1 | "נפרוק אילין זיקא בהדין משכבא": not in our text | 7 זק |
| Bavli, Berakhot 37a | "חילקא חיטי דמתברי באסיתא ב' ב'…": not in the Bavli; a like list is in Yerushalmi Sotah 2:1 and Nedarim 6:2 | 7 זריד |
| Rabbenu Ḥananel on Yoma 80b | Kohut's note says Nathan's words are Rabbenu Ḥananel's "in the Vilna Talmud"; not in the text on the disk | 7 זק |
| Targum Yerushalmi, Exod 24:11 | "זעטוטי": not in Pseudo-Jonathan or the Fragment Targum | 6 זעטוטי |
| Targum Yerushalmi, Num 31:50 | "זמרגדין" for *kumaz*: Pseudo-Jonathan has מחוכיא. **Found 22-Dec-2026** in Neofiti at Exod 35:22 | 5 זמרגד |
| Targum, Exod 12:33 | "למזרזא": in no Targum on the disk | 8 זרז |
| Targum Yerushalmi, Lev 8:21 | "שזג": the words שזג במיא are in the Fragment Targum at Deut 23:12 | 2 זג |
| Targum Yerushalmi, Gen 37:9 | "זיהרא": Pseudo-Jonathan has סיהרא there (and at Deut 17:3) | 3 זהר |
| Targum to the Writings | Job 28:17 וזגוגיתא (ours וזכוכיתא); Job 36:13 זחוחי (ours זהוהי); Job 32:19 זרנוקין (ours לגינין חדתין); Job 6:19 מלכותא (ours הליכתא); 2 Sam 18:16 (ours has Mussafia's variant מנע); Isa 60:11 זקוקין (ours זקיקין). Also Lam 1:2 and Job 40:4 in part 5 | 2 זג; 3 זח; 8 זרנק; 5 (three entries); 6 זער; 7 זק |
| Onkelos, Exod 27:19 and 35:18 | Nathan סיכי, ours סכי | 4 זיז |
| Bavli, single words | Eruvin 11b "דבי זיינא" (not in our text); Ketubot 67b זיינקי (ours סיאנקי); Bava Kamma 10b דיזגא מיזגא (ours differs); Bekhorot 44a זגדוס (ours זגדום); Makkot 5a "Rava" (ours Rav Ada); Sotah 48a דגלדאי (ours דגרדאי); כזוגא in the entry זג (ours כזוזא; note ⚠9 of part 2) | 4 זין, זיינקי; 2 זג, זגדוס; 5 זמם, זמר |
| Leviticus Rabbah 34:12 | Nathan: Rabban Yoḥanan ben Zakkai and 700 denarii; ours: R. Shimon ben Yoḥai and 600 (Bava Batra 10a tells it of Rabban Yoḥanan ben Zakkai, with 700) | 5 זמן |
| Mishnah Ma'aser Sheni 1:2 | Nathan as printed: "ולא בעל מום שחוט"; the Mishnah: ובעל מום חי ושחוט | 4 זכר |

## D. Fetched from Sefaria since (now on the disk)

| Work | Fetched | What it settled |
|---|---|---|
| Pesikta de-Rav Kahana; Tanhuma (both editions); the Targums | 15-Dec-2026 | the references of part 1 |
| Yalkut Shimoni on the Prophets and Writings (`Midrash Aggadah\Yalkut Shimoni on Nach.json`, by remez) | 16-Dec-2026 | 8 זרזיר: remez 67 (Judges) and 794 confirmed; 4 זיטייטוס: קונעתך found at remez 687. Not yet compared: 4 זכר (Psalms, remez 873); 5 זמיון (remez 985: the word was not found) |
| Rabbenu Ḥananel on 18 tractates, Rabbenu Gershom on 11 (`Bavli commentary\Rabbeinu Chananel on ….json`) | 16-Dec-2026 | 7 זקן, זרד and others: Nathan's explanations are Rabbenu Ḥananel's, word for word or nearly (Sanhedrin 42a, 30b; Yoma 47a, 72b; Rosh Hashanah 18a); 6 זנר: Nathan's quotation is Rabbenu Ḥananel on Sanhedrin 49a, word for word ("הדין זונרא והדין כלינרין. פי' כלי זיין ורסן הסוס בלשון יון") |
| Rashi and Tosafot on the whole Bavli (fetched the same day by another session) | 16-Dec-2026 | 4 זאטוטי: Rashi and Tosafot on Megillah 9a; 3 זהב: Rashi on Ḥullin 22b; 8 זרוע: Rashi on Bava Metzia 114b, "לאו כהן מר" |
| Targum Neofiti (`Targum\Targum Neofiti.json`) | 16-Dec-2026 | nothing: the file has Genesis 1 only (see group A) |
| Fetched ahead (63 files): Halakhot Gedolot; the minor tractates (Avot de-Rabbi Natan in both recensions, Semaḥot, Kallah, Derekh Erets and the others); Midrash Mishlei, Midrash Shemuel, Aggadat Bereshit, Bereshit Rabbati, Tanna de-Vei Eliyahu, Seder Olam Zuta, Mishnat Rabbi Eliezer, Midrash Lekaḥ Tov, Otzar Midrashim, *Sifrei Aggadah* on Esther, "Midrash Yelamdenu" (selections from *Yalkut Talmud Torah*); Midrash Tannaim, Sifrei Zuta; Rav Nissim Gaon on three tractates; Rabbenu Ḥananel on the Torah; Megillat Ta'anit, Ben Sira and the other Apocrypha | 16-Dec-2026 | chosen from the works that Rapoport's *Toladot* names and from what a dictionary of the Talmud and Midrash is likely to quote, before they are met. First searches: the two finds in group C (Sifrei, Zimri). Not found in them: זיטייטוס in an Esther midrash, the *Yelamdenu* sayings of 5 זמיון and 6 זן |


## Added from the letter ח, parts 9–15 (16-Dec-2026)

**A. Known works not on Sefaria**
- Rav Hai Gaon's explanations, cited by name: 10 חג (on Ḥagigah; also an unnamed Gaon, "חג כמו ריקוד"), 10 חד
  (Berakhot 28a), 12 חזר (חיזרא, Berakhot), 14 חל ("מוהל ושותה"). Collected in Lewin's *Otsar ha-Geonim*: not on
  Sefaria, no free typed text found (16-Dec-2026).
- A full Palestinian Targum (Neofiti; Sefaria has Genesis 1 only). Nathan's "Targum Yerushalmi" readings that are in
  neither Pseudo-Jonathan nor the Fragment Targum on disk: 10 חברבר (Gen 19:11 "מחו בחברברי"), 10 חגר (Exod 6:12, 6:30
  "חגר ממלל"), 10 חד (Lev 19:26 "חדודי עיינין"), 11 חז (Lev 21:20 "חזוייה חשיך"), 14 חכם (Gen 4:1, 19:5, 27:23, forms
  with חכים), 9 חב (Lev 20:20 חביבאה), 12 חט (Num 31:50, Gen 33:13).
- Rabbenu Ḥananel on Berakhot (14 חל, by Kohut's note), on Bava Batra (15 חלד, "פי' ר"ח") and on Ketubot (15, Kohut's
  footnote); the Mainz commentary ("פי' מגנצא") on Menaḥot 18a (9 חב) and Rabbenu Gershom on Megillah (12 חט): the
  printed commentaries have no text there, or do not exist for the tractate. Rav Nissim on Eruvin 42b (9 חבט).
- Buber's page numbers of the Pesikta (every part): Sefaria's text is Mandelbaum's edition, without Buber's leaves.

**B. Works that scholars do not have**
- *Yelamdenu* on *Kedoshim* (14 חך): found in Otzar Midrashim, "Midrash Yelamdenu" 45; Kohut: not in the Tanḥuma.

**C. On the disk, but Nathan's words are not in our text**
- Targum to Prov 30:26 and Ps 104:18 חגסי (10; disk חנסי, לטפזיא); Targum Prov 18:8 דחכיננא (14; disk דשגושא).
- Ḥullin 52a "כל דחביש / דחביט" (10 חבש; the Rif has the wording); Genesis Rabbah 17:3 "חגלת נגידה" (10 חגל);
  Genesis Rabbah 48:16 שרי (11 חדל); Lamentations Rabbah חבוטא (9 חבט; 1:4 has בני מעיה).
- Leviticus Rabbah 29, the sin-offering of Shavuot (13 חט): only in Yerushalmi Rosh Hashanah 4:8.
- Bavli readings: Ḥullin 93a חוורתא / "חמשה חוטי אית בחיותא" (11, 13); Ḥullin 47b "כחזוותא דאופתא" (11); Kiddushin
  39a "לא חיורתי" (11); Pesaḥim 42b דחיזרא (11); Ḥullin 95a "מחליל רישא", Ḥullin 120a "חלא דקריש", Bava Metzia 83b
  "חלא בר חמרא" (15); Bava Kamma 81a חובו, Bava Metzia 80b בשחבסו (9); Zevaḥim 68b שנחטטה (13; Nathan's own entry גף
  gives it as "another version"); Kilayim 6:4 חזיז (11); Menaḥot 8:6 "קרוחים וחטולים" (13).

**D. Fetched since:** *Hafla'ah she-ba-Arakhin* on the *Arukh*, *Maḥberet Menaḥem*, *Otsar La'azei Rashi*, *Midrash
Aggadah*, *Sekhel Tov*, *Seder Olam Rabbah*, Rashbam, Ri Migash (`fetch_sefaria_texts.py arukh-het`). The list of all
Hebrew texts of Sefaria's export: `corpora\sefaria\export_index.txt`.


## Targum Neofiti: parallels to Nathan's "Targum Yerushalmi" (17-Dec-2026)

An outside reviewer (GPT) pointed to the text of Codex Neofiti 1 in the Comprehensive Aramaic Lexicon
(`https://cal.huc.edu/showsubtexts.php?cset=H&subtext=54001`; the whole Pentateuch, with the marginal readings marked
`/…#2#/`). The three places were read there on 17-Dec-2026. They are **parallels**: they do not change Kohut's text,
and they do not prove which Targum Nathan had.

| Entry | Verse | Nathan (Kohut) | Neofiti (the Lexicon's text) | Kind |
|---|---|---|---|---|
| חגר (part 10) | Exod 6:12 | חגר ממלל | "ואנה חגר ממלל", margin: קשי | exact; the margin has Pseudo-Jonathan's word |
| חגר (part 10) | Exod 6:30 | חגר ממלל | "אנה חגר ממלל", margin: קשי | exact |
| זק (part 7) | Gen 21:14 | זיקין דמיא | "וזיק דמיין", margin: "וקרבה דמים"; 21:15 "מן זיקא", margin: קרבתיה | close (singular; the same word) |
| זק (part 7) | Exod 15:8 | זיקא (for נד) | "היך זיקיא", margin: כזקיי' | close (plural) |

Read there on 18-Dec-2026 (questions E7 and E10 of `EXTERNAL-REVIEW-QUESTIONS.md`), in the same way:

| Entry | Verse | Nathan (Kohut) | Neofiti (the Lexicon's text) | Kind |
|---|---|---|---|---|
| חד (part 10; E7) | Lev 19:26 | חדודי עיינין | "ולא ח{ר}<ד>ודי עיינין": the manuscript has חרודי, and the Lexicon's editors correct it to חדודי | Nathan's word agrees with the **corrected** text, not with what the manuscript has. It supports חדודי as an emendation of Neofiti; it is not a witness of the manuscript for it |
| חכם (part 14; E10) | Gen 4:1 | ואדם חכים ית חוה | "והאדם חכם ית חוה" | the same root for "know" (Onkelos: ידע); Nathan's form חכים is not Neofiti's חכם |
| חכם (part 14; E10) | Gen 19:5 | ונחכם | "ונחכם יתהון" | exact |
| חכם (part 14; E10) | Gen 27:23 | ולא חכים | "ולא חכם ית<י>ה" | the same root; the form differs as in 4:1 |

Neofiti has the same verb in Gen 4:17 ("וחכם קין ית אתתיה") and 4:25. So for E10 the root agrees with Nathan in
all three verses and the form in one of them.

So group A's item "a full Palestinian Targum (Neofiti)" has a source that can be read page by page. Not yet looked
up there: the other readings of question group E (`EXTERNAL-REVIEW-QUESTIONS.md`: E1, E3–E5, E8, E9, E11). The site
states no terms for copying, so we read and cite single verses and do not copy the text.

## Added from the letter ד, parts 33–37 (18-Dec-2026)

**A. Known works that are not on Sefaria**
- Rav Hai Gaon: the responsum on Shabbat 108a (דל, part 34) and the commentary on Tohorot, Nega'im (דלדולין, part
  34; Kohut's note). Rabbenu Ḥananel on Bava Batra 107b (דם, part 35, named) and on Bava Metzia 109b (דנק, part 37).
- The "commentator" (המפרש) on the Yerushalmi, Bava Metzia (part 35, row 2). "פי' הגאון" on Ketubot 103b (דם, part
  35): unnamed.
- A full Palestinian Targum: the readings of דיין and דיתק (part 33).

**B. Works that scholars do not have**
- *Yelamdenu* as Nathan had it: דיתק, דכי, דכן, דכסן (part 33; for חלי דכסן Kohut says it is in none of the Tanḥuma,
  the Yalkut on *Ḥayyei Sarah* and Yalkut 1 Kings 195); דם (part 35: on ויאמר משה לחובב and on נקום נקמת); דמס (part
  36: the beginning of אלה הדברים); דנטיב (part 37: the beginning of ואתחנן); דנסטס (part 37: the end of אשה כי תזריע,
  אל תצר את מואב, בצר לך).

**C. On the disk, but Nathan's words are not in our text**
- Eikhah Rabbah on Lam 1:5, "ביבי דומינו אמפרטור" (דומיני, part 36).
- Pesikta de-Rav Kahana 4, "פותח לכם דימוסיות"; Leviticus Rabbah 29, "נותן לו דימוס"; Leviticus Rabbah 1, "עד שתפרש
  להן בדימוסיא" (only in Yalkut on the Torah 432); Pesikta 11, "אייתי גולגלתיך אייתי דימוסיך" (in Yalkut on the Torah
  386 and Ruth Rabbah, Petiḥta 3) (the entries דמס, part 36).
- Bava Metzia 118b, "העלוה ע"ג דימוס" (part 36): not in the Bavli on disk; Or Zarua III, Bava Metzia 383 quotes it.
- "ואין בהן דלוס" (דליס, part 35): not in the Bavli on disk (Rabbenu Ḥananel: בלי דלם).
- Genesis Rabbah, the end of section 10, in Nathan's words (דנטיב, part 37): the passage is 10:9 in other words.
- Leviticus Rabbah 30 and the Pesikta of Ve-zot ha-Berakhah by Buber's p. 196 (part 33): not compared.

**Found after a second search (not missing):** "ות"י תיהי וקיים ליה" (part 34) is Pseudo-Jonathan on Gen 25:33.

## Found after an outside review (GPT, batch 1, 22-Dec-2026; each point checked by us)

- **Yelamdenu, beginning of Pinḥas** (part 8, זרוע): the whole passage is in *Midrash Aggadah* (ed. Buber) on Numbers 25:13, nearly word for word. No other Yelamdenu passage of
  parts 1–81 has a long agreement with that midrash (runs of four words compared).
- **חמיטה** (part 18): מלה בטיי"ת is the Arabic *malla*, not "a word with *tet*": so the Geonic commentary on Tevul Yom 1:1.
- **"Wheat bread and not barley bread"** (part 43, דרס): Mishnah Negaim 13:9.
- **The Italian glosses:** L. Ferretti Cuomo, *Le glosse volgari contenute nell'Arukh di Rabbi Natan Ben Yeḥiˀel di Roma* (libreriauniversitaria.it, 2025, 518 pp., ISBN 9788833598116).
  Not seen by us. It is the first book to look in for every doubtful בלעז.
- **Batch 2 (glosses, the same day):** compare Nathan's own later entries before a gloss is called unknown: עדלר (Ayin 52) settles הטני, עלש (Ayin 137) supports סינצוני in הנדבי,
  סתר (Samekh 445) supports מעזלה in דל. For an old Italian form: the *Tesoro della Lingua Italiana delle Origini* (tlio.ovi.cnr.it), open to all.
- **Batch 3 (the same day):** הרני (part 16) may be the אדאני of Shabbat 35b; לזירנא ולבוטנא (part 44) is "swelling" in Nathan's entry בט; the third Temple (part 47) is also in Tosafot on Nazir 32b;
  אסקוטלא (part 61) is described by Rabbenu Ḥananel on Ta'anit 25a. Not yet checked: that Epstein lists "Panim aḥerim of Va-yishlaḥu" (part 53) as a name of *Sifrei Zuta*.
- **Second search of all "not found" passages (22-Dec-2026):** 25 notes against 239 midrash, Targum, Yerushalmi and Tosefta texts, by runs of four words: no new source.
- **Batch 4 (the same day):** דוולא (part 30): בענן is בעינן, "we require" (so *Hafla'ah*, Dalet 14; the explanation is Rabbenu Ḥananel's in Tosafot on Bava Batra 12a);
  פולח (part 38) is a soldier or guard (Nathan's entries פגן and פלח); ענבי דכדום at Nazir 38b (part 67) is quoted also in Tosafot on Chullin 58b.

## Added from the letter מ, parts 88–107 (23-Dec-2026)

- **On the disk, not yet compared with Nathan's words:** the Geonic commentary on Tohorot (Epstein's edition; `openseforim-scans\scans\arukh\pdf\Hebrewbooks_org_69850.pdf`).
  It matters for the entries of Kelim, Oholot, Parah and Uktzin in ל and מ, whose notes call it missing (for example part 105, rows 4, 5, 20, 21, 24, 30; part 106, rows 14, 28).
- **Not on the disk:** Rabbenu Ḥananel on Chullin, Bava Batra and Niddah; Rabbenu Gershom on Avodah Zarah, Niddah, Eruvin and Bava Metzia; Ibn Ghiyyat; Levita's *Meturgeman*.
- **Not found:** passages that Nathan quotes from *Yelamdenu* (parts 92–95, 97–99, 106, 107); "Targum Yerushalmi" on Gen 42:12 (part 101; the Fragment Targum is to be looked at).
- **Found:** the "masters of Scripture" on אפר (part 101, *Ma'aforet*) are Menaḥem ben Saruk, *Maḥberet*, root אפר (`corpora\sefaria\Reference`).

## Added from the letter נ, parts 108–117 (23-Dec-2026)

- **On the disk, not yet compared with Nathan's words:** the Geonic commentary on Tohorot (Epstein's edition). Rows: part 108: 25; 109: 14, 16; 110: 4; 111: 12, 32; 112: 5, 27; 113: 12, 24, 25, 26;
  114: 2, 10, 20, 26; 115: 8, 16, 21, 25, 29, 33; 116: 1, 7, 16; 117: 7, 8, 15, 46.
- **Not on the disk:** Rabbenu Ḥananel on Bava Batra 10b, Chullin 51b, Berakhot 8a, 12b, 28b, Ketubot 75a, Yevamot 118b and Gittin 19b; Rabbenu Gershom on Niddah and on Berakhot 8a;
  Rav Sherira on Eruvin 29b; Levita's *Meturgeman*.
- **Not found:** Yelamdenu passages (part 116, row 7; part 117, rows 2 and 25); "Targum Yerushalmi" on Deut 21:3 (part 108, row 5).

## Added from the letter ס, parts 118–134 (23-Dec-2026)

- **Fetched for this letter:** Nahmanides on the Talmud, *Magen Avot* on Avot, Mizraḥi on Rashi (`corpora\sefaria`).
- **Done:** the Geonic commentary on Tohorot is compared for parts 83–134 (the lists above of rows in נ and מ are out of date).
- **Not on the disk:** Rabbenu Ḥananel on Gittin, Ketubot, Yevamot, Berakhot 44a, Niddah, Chullin, Bava Batra, and on Bava Metzia chapters 6–8; Rabbenu Gershom on Gittin and Avodah Zarah; the Mainz commentary on
  Pesachim 94b; *Ḥemdah Genuzah* no. 1; *Teshuvot ha-Geonim*, ed. Lyck, no. 33; Rav Hai's *Sefer ha-Mekaḥ ve-ha-Mimkar*; *Baraita de-Melekhet ha-Mishkan*; *Midrash Hashkem*; *Paḥad Yitzḥak*, entry בת קול.
- **Not found:** Yelamdenu passages (121, row 2; 122; 125, row 20; 126, row 14; 130, rows 6 and 20); "העבירו דרך סטיו" (122, row 15); the fish story (129, row 10); the saying in 128, row 12
  (*Magen Avot* 3:16 quotes it as a midrash).
- **Foreign words not identified:** קוילא / קיולא (119), אנינו and מטסדו (124), ספונזולי (129), רונצי"ר (128).

## Added from the letter ע, parts 135–147 (23-Dec-2026)

- **Fetched for this letter:** Bartenura on the whole Mishnah (`corpora\sefaria\Mishnah commentary`).
- **Not on the disk:** Rabbenu Ḥananel on Gittin, Sotah, Kiddushin, Yevamot, Ketubot, Bava Batra, Chullin 19b, Berakhot, and on Bava Kamma 72b in full; Rabbenu Gershom on Sotah, Gittin, Ketubot, Yevamot; Raavan
  (136, row 26); Saadiah on Bava Batra 115b (141).
- **Not found:** the Geonic responsum on עססיות (142, row 18); a Yelamdenu passage (144, leaf 2406).
- **Foreign words not identified:** רומזי"ש (139, row 4), פורשטקי and סינצונ"י (140).

## Added from the letter פ, parts 148–169 (24-Dec-2026)

- **Not on the disk:** Rabbenu Ḥananel on Gittin (28a, 89b), Kiddushin, Ketubot, Yevamot, Berakhot (25a and others), Niddah (21b), Sotah, Bava Batra (144b), and on Bava Kamma 113b; Rabbenu Gershom on Sukkah;
  the Geonic responsum on Yevamot 115b (157); Rav Amram on Bava Metzia 117b (158, row 6).
- **Not found:** Yelamdenu passages (151, row 8; 152, row 13; 158, rows 7 and 9; 159, row 22; 167, row 26); the "new version" of Genesis Rabbah on Gen 49 (167, row 26).
- **Words not explained:** פלחיה (154, row 16), פרושת פירא (163, note 3), פרסטקולין (166, row 18).

## Added from the letter צ, parts 170–175 (24-Dec-2026)

- **Not on the disk:** Rabbenu Ḥananel on Kiddushin (170), Berakhot (171, row 29), Bava Batra (172, row 11), Niddah 23a (175); Rabbenu Gershom on Nedarim (171, rows 20 and 33); the Geonic responsa on Shabbat 21a (172, row 3)
  and 137a (174, row 13); the commentator on the Yerushalmi whom Mussafia quotes (172, row 26).
- **Not found:** Yelamdenu passages (170, row 32; 172, row 36; 173, row 26; 175, on Exodus 10 and Deuteronomy 2); Mussafia's Targum on Esther 4:1 (175).
- **Words whose sense is not certain:** *tzudnaita* (170, row 17), *plushtri* (172, row 11), סובלוני (174, row 9).

## Added from the letter ק, parts 176–194 (24-Dec-2026)

- **Not on the disk:** Rabbenu Ḥananel on Kiddushin (177, row 2; 186), on Bava Metzia 52b and Bava Kamma 61a (178), on Bava Kamma 55a and 119b (190, rows 28 and 23), on Yevamot (176, 178, 191), and on Berakhot, Chullin, Gittin and Bava Batra (191, 193); Rabbenu Gershom on Pesachim (188, row 14); Ra'avan on Pesachim (189, row 5); the commentary on the *She'iltot*, section 42 (179, row 5); *Panim Aḥerim* on Naso (179, row 29; 180); *Midrash ha-Gadol* on Genesis (181, row 7); responsa of Rav Sherira, Rav Sar Shalom and Rav Hai (185, rows 32, 35 and 36).
- **Not found:** Yelamdenu passages (187, four; 189, rows 4, 13 and 18; 191, rows 28 and 41; 192, row 11; 193, row 26; 194, rows 39 and 41); a Pesikta passage of *Shuvah* (186); קופליות in the Pesikta (189, row 7).
- **Words whose sense is not certain:** קנמיא (186, row 33), קוראפסה and דיוויו (193, rows 26 and 54), קתרין (194, row 41).

## Added from the letter ר, parts 195–202 (24-Dec-2026)

- **Not on the disk:** Rabbenu Ḥananel on Berakhot, Niddah, Sotah, Ketubot, Yevamot, Kiddushin, Gittin, Chullin and Bava Batra, and on Sanhedrin 101a (a gap in our file); Rabbenu Gershom on Yevamot; Rabbenu Nissim on *merkav* and *moshav* (199, row 8); the responsum of the Rashba I 267 (196, row 14).
- **Not found:** Yelamdenu passages (195, rows 5, 6 and 11; 198, rows 18 and 38; 199, rows 2 and 16); the *tarbukhot* that drowned the voices by day (196, row 12); the sentence on *ronkin* (199, row 41); the sentence on Shikmonah in Berakhot 40b (199, row 26); the saying of Rabbi Bena'ah, for which Kohut gives the Pesikta (202, row 33).
- **Words whose sense is not certain:** אונא מאנו and ארד"ו (197, row 24), *printa* (198, row 49), *poltzraki* (199, row 26); the sense of the closing rhyme (202).

## Added from the letter ש, parts 203–217 (24-Dec-2026)

- **Not on the disk:** Rabbenu Ḥananel on Berakhot, Niddah, Ketubot, Gittin, Sotah, Yevamot, Bekhorot, Chullin and Bava Batra, and on Bava Metzia 69a and 99b and Bava Kamma 67b–68a (no text there in our file); the commentary of Mainz and *Otzar ha-Geonim* on Berakhot (203); *Josippon* and *Ḥemdah genuzah* 75 (204); the Geonic responsum on שיכא (208); Rav Hai Gaon on Pesachim 68a (216).
- **Not found:** Yelamdenu passages (203, row 32; 210, row 3; 211, row 4; 217); Genesis Rabbah on *Vayechi*, the three decrees (210, row 2); the end of the story of the gnat of Titus (206, row 13); Targum Esther 3:6 (207); the responsa on שברא and שיבתא (204, rows 12 and 20) and on שתות (217).
- **Words whose sense is not certain:** דעדק (207), בצבוץ and עבין וקלין (208, rows 13 and 18), זולח and שמגז (210, rows 4 and 14), משתרגין (216, row 26).

## Added from the letter ת, parts 218–226 (24-Dec-2026)

- **Not on the disk:** Rabbenu Ḥananel on Berakhot, Niddah, Sotah, Gittin, Ketubot, Yevamot, Chullin and Bava Batra; the Baraita of the Work of the Tabernacle (219); the *Meturgeman* of Elijah Levita (222).
- **Not found:** Yelamdenu passages (219, on *Aḥarei mot*; 223, notes 8 and 11; 226, row 21); "read not *ha-atarim*" (220, row 9); תמה הוא עדבא (222, row 11); the responsa on *tuvalya* (218, row 21) and on תלא אילן (221, row 4).
- **Not identified:** מאל"ו (225, note 15); the Gaon quoted in 219, row 13.

## Added from the letter ב, parts 227–243 (24-Dec-2026)

- **Downloaded for this letter:** Radak on Ezekiel; Nahmanides, *Torat ha-Adam*.
- **Not on the disk:** Rabbenu Ḥananel on Berakhot, Ketubot, Chullin, Bava Batra, and on Bava Metzia from leaf 100; *Sefer ha-Eshkol*; Ibn Ghiyyat, *Sha'arei Simḥah*; the Geonic responsa of part 236, rows 2 and 5.
- **Not found:** Yelamdenu passages (227, row 11; 230, row 26; 234, rows 2 and 11; 240, row 15; 242, row 30); "baheret that precedes white hair" in Shevuot (228); "מי שנוצח נוטל ביין" (231, row 14).

## Added from the letter ג, parts 244–261 (24-Dec-2026)

- **Not on the disk:** Rabbenu Ḥananel on Berakhot, Gittin, Ketubot, Kiddushin, Niddah, Chullin, Bava Batra and on Bava Kamma chapter 7; Rabbenu Gershom on Niddah, Bava Metzia; Rashba on Shabbat (103a, for Rav Hai's words in part 245, row 13) and on Bava Kamma 81a, both in Sefaria's export; the Geonic responsa, ed. Lyck, nos. 26 and 98; Levita's *Meturgeman* (part 259, row 11).
- **Found:** Yelamdenu on Gen 30:22 (253, row 13) in *Midrash Aggadah*; the sentence of 256, row 27, nearly the same in Yalkut Shimoni on Nach 988.
- **Not found:** Yelamdenu passages (244, block 6; 250, *Kedoshim*; 251, row 3; 252, row 6; 254, row 35; 255, rows 22 and 23); *gayefa* (Targum, Lev 20:10; 250); "וגלימא דבוץ" (253, row 3); the last quotation of 248, row 16; the wording of Leviticus Rabbah 15 (256, row 10).

## Added from the letter א, parts 262–297 (24-Dec-2026)

- **Not on the disk:** a full Yelamdenu; Rabbenu Ḥananel on Berakhot, Ketubot, Kiddushin, Gittin, Yevamot, Niddah, Chullin, Bava Batra; Otzar ha-Geonim on Berakhot; Teshuvot ha-Geonim Kadmonim (Berlin); *Ḥofes Matmonim*; Heikhalot Zutarti; *Sefer Yuḥasin ha-Shalem*.
- **Found:** Yelamdenu on Num 8:2 in *Otzar Midrashim* (264); on Num 16:1 in Tanḥuma Buber, Appendix to Korah 2 (278); *benei amrei* in Esther Rabbah 1:5 (277); *alkafta* in Targum II Chronicles 28:7 and Pseudo-Jonathan Genesis 41:44 (275).
- **Not found:** 273: Yelamdenu סנדל יחיד, Lev 23:40; 276: Aharei mot (Ambuniya); 274: Rav Hai's own text; 275: Yelamdenu on Lev 26:3, Num 10:29; 277: Yelamdenu on Bereshit; two vernacular words; 278: Yelamdenu on Num 11:16; 280: Yelamdenu on Num 14:17; 279: Yelamdenu on Va-ethanan; responsum on the andarta; 281: Yelamdenu on Num 8:6; Mussafia's Targum of Isa 55:13; 283: Yelamdenu on Num 13:2/15:2; Rabbi Nissim's text on asla; 284: ispaka in the Targums; 285: Yelamdenu on Lev 19:2; 286: Yelamdenu, row 26 (near: Yalkut Shimoni, Torah 825); 282: eight Yelamdenu passages; 287: six Yelamdenu passages; 288: two Yelamdenu passages; 290: Yelamdenu, rows 16 and 22; 292: Yelamdenu on Num 8:6; Rav Hai's full answer; 293: Yelamdenu on Deut 2:9, Num 10:2, Gen 3:14; 297: Yelamdenu on Num 31:2, Deut 7:12, Lev 23:40.
