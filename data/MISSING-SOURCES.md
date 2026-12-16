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
| Targum Neofiti | Sefaria has only Genesis 1 (fetched and looked at, 16-Dec-2026). Needed to test Nathan's "Targum Yerushalmi" words that are in no printed Targum (group C) | 6 זעטוטי; 5 זמרגד; 8 זרז |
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
| Targum Yerushalmi, Num 31:50 | "זמרגדין" for *kumaz*: Pseudo-Jonathan has מחוכיא | 5 זמרגד |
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
