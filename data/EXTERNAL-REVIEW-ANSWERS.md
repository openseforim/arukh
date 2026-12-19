# Outside review, round 1: answers of Gemini to `EXTERNAL-REVIEW-QUESTIONS.md`, and what we did with them

16-Dec-2026. The owner gave the questions file to a Gemini model with web search and saved its answer
(`C:\Users\ezrab\Desktop\gemini 4 neon hight Analyzed EXTERNAL-REVIEW-QUESTIONS..txt`, 288 lines). This file records
each answer in short form, how far we could check it, and the change made.

**How the answers were weighed.** The model says itself that it could not open Blondheim, Cuomo, Epstein, Lewin,
the Comprehensive Aramaic Lexicon, *Dikdukei Soferim* or Krauss's *Additamenta*. So an answer counts here in one of
three ways:

- **Confirmed on disk:** we found the passage it names in `corpora\sefaria` with `tools\corpus_find.py`.
- **Plausible, not checked:** it rests on a dictionary or a study that neither the model nor we opened. Not used in
  the reader's text; kept here as a lead.
- **Not confirmed:** we looked for what it names and did not find it.

Where the model writes "verified" or "confirmed" for a book it could not open, we read that as "plausible".

## 1. Corrections made in the reader (all confirmed on disk)

| Place | Before | Now | Evidence |
|---|---|---|---|
| 9.21 חַבָּק | "*kotsah* and *magbia gili*", left in transliteration as "obscure, perhaps vernacular" | "*kotsah* and alum (*magbia gili*)" | Menaḥot 42b מגביא גילא; Rashi there: "ובלשון צרפת אלום". Alum dissolves in water, which fits "so that they do not spoil if rain falls". קוצה is still not identified |
| 3.12 זהר | "a scarlet thread that Dumah … has spun" (Dumah as a name; our note cited Rashi wrongly) | "that a woman of ill repute (*dumah*) [Kohut adds: daughter of a woman of ill repute] has spun" | Rashi on Gittin 69b: "אשה חשודה בת חשודה"; Sotah 27a uses דומה and בת דומה so |
| 13.1 חָט | "five threads in the *ḥiyuta*" (our note: perhaps the kidney or the spleen) | "five threads in the animal (*ḥeyuta*)" | Ḥullin 93a counts the five threads of the flank and then five in all ("three on account of the fat and two on account of the blood"). Probable, not certain: the note says so |
| 19.5 חָמַס | "*Turmesin* in the vernacular [Italian]" | "in the vernacular [the Gaon's word for a foreign tongue]" | The words stand inside "כתב גאון …": the gloss is the Gaon's, not Nathan's Roman vernacular |
| 9.8 חָבַט (note only) | קילטא "not identified (a basket or a measure?)" | Not a vernacular word: the Aramaic of the Midrash | Pesikta de-Rav Kahana 4:3 בקלטה; Genesis Rabbah 7:2 "דהיא טבא בקולטא … דהיא טבא באולפנא"; Kohelet Rabbah 7:23 |

## 2. Errors in our own questions that the review found (confirmed in our text)

- **F2** joined two entries. "התחיל לזמרה להן" is from the Pesikta of *Zakhor* (Kohut: Buber 27b), on Amalek; it is
  not *Yelamdenu*. The *Yelamdenu* passage is in the next entry זמר, on Zimri.
- **F4:** "מניין לזרוע שהוא יד" is the Tosefta (Shabbat, ch. 9), not *Yelamdenu*. The *Yelamdenu* of the entry זרוע
  begins after it ("ובילמדנו ריש פנחס …").
- **A4, A5, A12** are not Italian glosses of Nathan (see the table above).
- **A9:** the reader already had *porcacchie* (purslane) for פורקקלי. On disk: Rashi on Megillah 18a glosses the
  same word פרפחיני with "פיקקלי בלעז", and on Rosh Hashanah 26b "ירק שקורין עורקקלי" (the *Otsar La'azei Rashi*
  reads Rashi's word as French *polpier*).
- **E12** is the Targum to Proverbs and Psalms, not a Targum Yerushalmi of the Torah; Neofiti cannot have it.
- **D5:** Kohut's reference is Berakhot 12a; Sefaria's text has the passage on 12b (the reader gives both).

## 3. Confirmed on disk, no change of text needed

- **C4:** Nathan's "פי' מגנצא" at Menaḥot 18a ("עד אחת" without ל). Tosafot on Menaḥot 18a has both traditions:
  "במגילת סתרים דרבינו נסים גריס עד לאחת … וי"מ עד אחת עד הנפש שנקראת יחידה". So the Mainz reading is known from
  outside the *Arukh*.
- **B1:** the Arabic glosses marked בטיית stand in entries on Seder Tohorot: זן (Kelim 26:3, "הזון והבורכייר"), חזינא
  (Kelim 14:2), חמט (bread joined in the oven; חמיטה). This fits a source in the Geonic commentary on Tohorot. The
  fourth (חמר, "נקרא בטיית חמאר") is a general entry. Epstein's edition is still to be opened for the three places.
- **G10:** "מיא דחיזרא" is the reading of Bava Metzia 60b; so Nathan's דחיזרא at Pesaḥim 42b has a parallel.
- **H5:** the saying with קונעתך is in Yalkut Shimoni on Nach, remez 687 (we had it). It is not in the Esther
  midrashim on disk (Abba Gorion, Panim Aḥerim).

## 4. Looked for and not confirmed

- **H6:** "זרתא מתיחא לקיבליה" in Genesis Rabbah 63:5: not found in Sefaria's Genesis Rabbah. It is in Yalkut Shimoni
  on Nach, remez 776 ("זריתיה מתיחא לקיבליה").
- **G5:** a parallel "אי בחבטא נפל אי בחבסא נפל" at Bava Metzia 116b: not in the Bavli on disk.

## 5. Plausible, not checked: leads for the next round

**Italian glosses (to check in Blondheim, *Notes on the Italian Words in the Aruch Completum*, 1933, and in L.
Ferretti Cuomo's study of the *Arukh*'s vernacular glosses):**

| # | Gloss | Proposal |
|---|---|---|
| A1 | וטיב "read backwards" | ביטו, a Romance word for the male member |
| A3 | ייזבא | *zizziba*, jujube (Italian *giuggiola*) |
| A7 | וינינ"ו | *venino*, an old form of *veleno* (said to be in the *Tesoro della Lingua Italiana delle Origini*) |
| A8 | דנטא / רוט"ה | *rota*, a round dance, fits the image of the righteous in a ring |
| A13 | לזרו פודולינטו | *lasero pudolento*, "stinking laser" = asafoetida. Kohut's *laserpitium* leaves the second word out. A strong proposal; supported in round 2 (section 7) |
| A14 | קטארט"א | *cataratta* in the eye sense came into Latin with Constantine the African (d. 1087): Nathan would be an early witness |
| A2, A6, A10, A11 | רידא, דשטולצ"ו, קרטקא, קומפלינו | not solved (A10: a lead in round 2, section 7) |

**Other leads:**
- **A15:** Mussafia's בל"ר = Latin, as we render it.
- **C1:** the Vilna Rabbenu Ḥananel was printed mainly from a Vatican manuscript (the model says Vat. ebr. 127), and
  its editors filled gaps from the *Arukh*, Tosafot and the *Shitah Mekubbetzet*. **This is the control that our
  42 entries in `data/sources/overlap.csv` still need**: the introductions of D. Metzger's edition (Makhon Lev
  Sameaḥ) list the witnesses for each tractate.
- **C2:** the study of the "Rabbenu Gershom" commentary is by **Abraham** Epstein (Steinschneider Festschrift, 1896,
  pp. 115–143), not J. N. Epstein; then A. Grossman, *Ḥakhmei Ashkenaz ha-Rishonim*, and I. Ta-Shma. Our questions
  file named the wrong Epstein.
- **C3:** Kohut's introduction is said to state that Nathan copies Rabbenu Ḥananel without naming him. If so, our
  finding repeats Kohut in principle and adds the list of places. To check in vol. 1.
- **E13:** S. Speier, "היחס שבין ערוך ובין תרגום ניאופיטי 1", *Leshonenu* 31 (1966–67) and 34 (1970), is said to list
  about 250 agreements of Nathan's "Targum Yerushalmi" with Neofiti. **If the article is as described, it answers
  group E as a whole**, and it is the first thing to get. The figure and the page numbers are not checked.
- **E6, E7, E10:** said to be Neofiti's usual wording (חגר ממלל; חדודי עיינין; חכם for "know"). **Checked** in the
  Comprehensive Aramaic Lexicon's text of Neofiti (E6 on 17-Dec-2026; E7 and E10 on 18-Dec-2026; the readings are in
  `MISSING-SOURCES.md`, "Targum Neofiti"), with two limits. E7 (Lev 19:26): the manuscript has חרודי עיינין, and
  the Lexicon corrects it to חדודי; so Neofiti supports Nathan's חדודי only as an emendation. E10 (Gen 4:1, 19:5,
  27:23): Neofiti has the root חכם in all three verses, which agrees with Nathan; but his forms חכים (4:1, 27:23)
  are not Neofiti's חכם, and only ונחכם (19:5) is the same word.
- **G3:** Lieberman, *Tosefta ki-Feshutah* on Shabbat ch. 7, is said to treat Nathan's "seven kinds" as a joining of
  the Tosefta's wording with the Bavli's (Sanhedrin 65b). This agrees with the second reading in
  `RAPOPORT-NOTES.md`, point 5.
- **G13:** "פת חיטין" at Horayot 13b is said to be a known variant (Masoret ha-Shas).
- **I1–I6:** quinces and damsons; טפקי = paving slabs; כוורדיקא = Middle Persian for a cooked dish; ארזנייתא = a
  coarse wheat; חליטר = a baker or seller of cooked food (from חלט with a Latin ending); "בחליטין" in Genesis Rabbah
  42:2 is a crux, not "scalded cakes". All from dictionaries (Sokoloff, Löw, Krauss) that were not opened.
- **J1:** the Paris manuscripts of the *Arukh* are said to be BnF hébreu 1218–1221, one of them online on Gallica.
  Which is Kohut's "Paris manuscript", and the dates given, are not checked.
- **J2:** Krauss's *Additamenta* (Vienna 1937) was not opened; the question stands.
- **D1–D8, F1–F7, H1–H4, H7, G1–G2, G4, G6–G9, G11–G12, G14:** the model gives the place to look (volume of *Otsar
  ha-Geonim*, page of Theodor–Albeck, volume of *Dikdukei Soferim*) and no finding.

## 6. What to get first (from the review's own list, with our order)

1. **Speier's two articles in *Leshonenu*** (group E in one step).
2. **Blondheim 1933** (the Italian glosses; a scan may be online).
3. **Metzger's introductions to Rabbenu Ḥananel** (the control for the overlap table).
4. ***Dikdukei Soferim*** for the readings of group G (public domain, scans on HebrewBooks).
5. **Epstein's Geonic commentary on Tohorot** (already a candidate of ours) for the בטיית glosses, and Lewin's
   *Otsar ha-Geonim* for group D.

## 7. Round 2 (GPT, 19-Dec-2026): sources for two Italian glosses

The owner passed on a note of an outside model (GPT) with links. Checked on 19-Dec-2026: Sekhel Tov on disk with
`tools\corpus_find.py`; the two web pages read in the browser (the Jewish Encyclopedia's
wording below is verbatim). The Jewish Encyclopedia gives its Hebrew words as images, so its entries were tied to ours by Kohut's page numbers: iii. 408a = leaf 1241 (חלף), iii. 421a =
leaf 1254 (Kohut's note on חלתית), by `data\pages.json`. Both notes in the reader were changed (parts 17 and 18).
The printed Hebrew and its transliteration are not changed.

- **A13 חלתית, "לזרו פודולינטו": confirmed on disk, and a printed source.** Menahem ben Solomon, *Sekhel Tov*
  (1139), Sefaria's address Bereshit 37:7: "חלתית בלעז [לזרו] פולאנטו" (the first word is in the editor's
  brackets). E. G. Hirsch and I. Löw, "Plants", *Jewish Encyclopedia* (jewishencyclopedia.com/articles/12203), cite
  that parallel ("Menahem, l.c.") and read *lasero puzzolento* or *purulento*, "not laserpitium (iii. 421a)". This
  supports two words for asafoetida, as round 1 proposed; it does not settle the Italian spelling (*pudolento*,
  *puzzolento*, *purulento*). The same list has "Assafetida (error for 'lasero')", with no page reference; Sefaria's
  text of the *Arukh* reads אס"א פיטי"דא here. "Menahem, l.c." is the list of
  plant names in Buber's introduction to *Sekhel Tov*, p. xi.
- **A10 חלף, "קרטקא": a probable lead.** The same article: "Caretto, not corteccia (iii. 408a)". The *Tesoro della
  Lingua Italiana delle Origini* (tlio.ovi.cnr.it/voci/023279.htm), *caretto* (2): a sedge, "lo stesso che carice"
  (*Carex*), from Latin *carectum*; one witness, Zanobi da Strada's *Moralia* (1361), "quell'altra erba pantanosa".
  The TLIO does not speak of mats or ropes; the fit with Nathan's "a grass, and they make from it rope and mats" is
  ours. Marked in the note as probable.

## 8. Lieberman's review of Krauss's *Additamenta* (read 19-Dec-2026)

S. Lieberman, review of S. Krauss, *Tosefot he-Arukh ha-Shalem* (Vienna: Kohut Foundation, תרצ"ז = 1937; [2] leaves,
X, 438 pp.; Latin title *Additamenta ad librum Aruch completum*, with B. Geiger, L. Ginzberg, I. Löw and
B. Murmelstein), in *Kiryat Sefer*, bibliography item 904, pp. 218–228 (NLI, RAMBI 990005819380705171; the owner's
PDF). The Latin title page has 1937; the Hebrew year תרצ"ז is 1936/37, which explains the two dates in our sources. The review does not name Blondheim. Lieberman's page numbers are
Krauss's; the review is a reader's list, not the volume, so what it says of Krauss is second hand.

What bears on our letters:

| Entry (our part) | Krauss p. | Lieberman |
|---|---|---|
| וה (1, row 7) | 165 | the passage (וה a term of joy; "I said the reverse") is treated in his *Yerushalmi ki-Feshuto* I, p. 83 |
| זיטא (4, row 1) | 170 | Krauss says it is still unexplained; Lieberman holds the best reading is Crusius's, cited by L. Cohn in his review of Krauss's *Lehnwörter* (MGWJ 44, p. 569): ζῇ τὰ ἑπτὰ [μᾶλλον] ἢ τὰ ὀκτώ, "probably near the truth" |
| חזק (12, row 3) | 181 | the whole entry is in *Yerushalmi ki-Feshuto* I, p. 153 |
| חלף, חילפי דימא (17, row 7) | 185 | Krauss calls Rosmarin a mistake; Lieberman adds a gloss in an *Arukh* manuscript (Lewin, *Ginzei Kedem* 5, p. 64 n. 11): Rav Amram bar Sheshna Gaon, חילפי ימא is קרנפל in Arabic (cloves). **Checked on the page** (HebrewBooks 9304): the main text there, a Geonic word list on Berakhot, also has "חלפי דימא בלשון רומנים שפיגא ויש אומרין גירופלו" (*gerofalo*, clove). **Added as note ⚠2 of part 17** |
| דחון (31, row 13) | 140 | Krauss refers to his *Talmudische Archäologie* I, p. 378 and *Kadmoniyot ha-Talmud* II, p. 10; Lieberman: before Kohut, already S. Buber (*Otsar Ḥokhmah*, ed. Kohen Tzedek, III, p. 60) from Rashi, Dunash's *Teshuvot*, Radak and Tosefta Kelim |
| דיו (31–32) | 140 | Krauss drops Kohut's דיו4 altogether; Lieberman: the whole entry should be struck out; later scholars garbled the plain words of the Yerushalmi, which he explained in *Tarbiz* 3, p. 455. Which of our דיו rows is Kohut's דיו4 is still to check |

For the parts of ד still to come (give these to the makers): דרא (Krauss p. 149: Kohut's correction is right; add
Lieberman's *Tosefet Rishonim* I, p. 53); דרבון (p. 150: Krauss finds דרבון "road guard" in Yerushalmi Shabbat 6:9, 8c,
דריבוי; Lieberman, who reads דריבוי as "one blow" (*Yerushalmi ki-Feshuto* I, p. 113), translates Krauss's reading of
the passage into Hebrew to show that it makes no sense); דרך2 (p. 151, Kohut 148a "השערות רחוקות": a scribal error in
Leviticus Rabbah; Radal's and Buber's correction ארכת is right, as in a Leviticus Rabbah manuscript). For ה: הבר[א]
(p. 155, Mekhilta ed. Horovitz–Rabin p. 225), המיין (p. 159), הני (p. 161, Ben Sira in Syriac).

**Found on HebrewBooks (19-Dec-2026):** Lewin's *Ginzei Kedem* I–VI (HebrewBooks 9216, 9301–9304, 9217; and 1370 for
all six). It prints Geonic commentaries and word lists (Lieberman cites vol. 5, p. 2, a word list on *Mi she-aḥazo*
attributed to Rav Sherira Gaon): a source for group D. Not on Sefaria or HebrewBooks: Lieberman's *Yerushalmi
ki-Feshuto* (1934) and *Tosefet Rishonim* (1937–39); Sefaria has only his Tosefta works.
