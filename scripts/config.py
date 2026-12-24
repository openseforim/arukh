"""Settings of the Arukh reader, used by build_site.py, prep_part.py and the checks."""
from pathlib import Path

SHORT = "Nathan of Rome, Arukh"
TITLE_HE = "ספר הערוך"
TITLE_HTML = "Nathan ben Jehiel of Rome, <i>Sefer he-Arukh</i>"
SUBTITLE = ("The first great dictionary of the Talmud and the Midrash (1101), in the text of Kohut's critical "
            "edition, with an English translation")
EDITION = "Kohut, Aruch Completum"
SCAN_NAME = "the scan of Kohut's edition (archive.org)"

IA = "https://archive.org/details/arukh-hashalem-vienna-1892-images"
# Page images: the item's leaves (archive.org counts from 0; file Arukh_Hashalem_Vienna_1892_NNNN.jp2 = leaf NNNN).
# The Scan panel of the site makes the image address from the link below (archive.org .../page/nNNNN_w900.jpg).


def scan_url(stem):
    """The page in the archive.org viewer; stem 'l1086' = leaf 1086."""
    return f"{IA}/page/n{int(stem[1:])}/mode/1up"


# Kohut's volumes on HebrewBooks (600 dpi; scripts/prep_part.py renders the pages from them). A leaf is the leaf of
# the archive.org item. PDF page index = leaf - index_offset; printed page = leaf - page_offset. Add a volume when its
# first part is started, and check one page: the printed number must match (RESEARCH.md has the list of the PDFs).
VOLUMES = [
    # ו and ז, checked. The PDF lacks pp. 313-320 (leaves 1146-1153): these are read from the archive.org images
    # (<scans>/img/leaf_NNNN.jpg). After the gap the PDF page index is 8 lower. The PDF also has ד, ה and ח: not
    # checked there. ח = pp. 328-523 (leaves 1161-1356): the page numbers were checked on every tenth page, 16-Dec-2026.
    {"vol": 3, "pdf": 51750, "leaves": (831, 1145), "index_offset": 831, "page_offset": 833},
    {"vol": 3, "pdf": 51750, "leaves": (1154, 1357), "index_offset": 839, "page_offset": 833},
    # vol. 4 = ט (pp. 1-), י (pp. 103-), כ (pp. 177-366), checked 22-Dec-2026: the PDF (printed page = PDF index - 1) on every
    # 14th page (scripts/pdf_heads.py), the archive.org leaves on every third leaf of 1462-1561 and on 12 others. The archive.org
    # set has a new binding before כ (leaves 1539-1545 are blank or covers): from there the leaf is 8 higher.
    {"vol": 4, "pdf": 48231, "leaves": (1362, 1537), "index_offset": 1360, "page_offset": 1361},
    {"vol": 4, "pdf": 48231, "leaves": (1546, 1737), "index_offset": 1368, "page_offset": 1369},
    # vol. 5 = ל (pp. 1-), מ, נ (to p. 400), checked 23-Dec-2026: the PDF (printed page = PDF index - 4) on every 14th page, the
    # archive.org leaves on every 15th leaf of 1746-2140 and on all of 1808-1828. The archive.org set has a second title and
    # the dedication after p. 72 (leaves 1816-1823): from p. 73 the leaf is 8 higher.
    {"vol": 5, "pdf": 48232, "leaves": (1744, 1815), "index_offset": 1739, "page_offset": 1743},
    {"vol": 5, "pdf": 48232, "leaves": (1824, 2151), "index_offset": 1747, "page_offset": 1751},
    # vol. 6 = ס (pp. 1-152), ע (pp. 153-284) and פ (pp. 285-468), checked 23-Dec-2026: the PDF (printed page = PDF index - 109; it begins with the last pages of
    # vol. 5) on every 14th page, the archive.org leaves on every 14th leaf of 2175-2301, to 2313, and on
    # every 7th leaf of 2320-2452. The PDF 48234 is a second scan of vol. 6 (printed page = PDF index - 4).
    # The archive.org set has a blank page and a second title after p. 400 (leaves 2568-2569): from p. 401 the leaf is 2 higher.
    {"vol": 6, "pdf": 48233, "leaves": (2168, 2567), "index_offset": 2058, "page_offset": 2167},
    {"vol": 6, "pdf": 48233, "leaves": (2570, 2637), "index_offset": 2060, "page_offset": 2169},
    # vol. 7 = צ (pp. 1-52), ק (pp. 53-230), ר (from p. 231, leaf 2872), checked 24-Dec-2026: the PDF (printed page = PDF index - 4) on every 12th page,
    # the archive.org leaves on 2642-2648 and on every 5th to 8th leaf to 2873. Check the leaves before the range is made longer.
    {"vol": 7, "pdf": 48235, "leaves": (2642, 2957), "index_offset": 2637, "page_offset": 2641},
    # vol. 8 = ש (pp. 1-188), ת (pp. 189-293, leaf 3158) and Nathan's closing poems (from p. 295), checked 24-Dec-2026: the PDF
    # (printed page = PDF index - 1) on every 12th page, the archive.org leaves on every 10th leaf of 2979-3269. A new binding before p. 1.
    {"vol": 8, "pdf": 48236, "leaves": (2970, 3271), "index_offset": 2968, "page_offset": 2969},
    # vol. 2 = ב (from p. 1, leaf 432) and ג; vol. 1 = א (from p. 1, leaf 84), checked 24-Dec-2026: the PDFs (printed page = PDF
    # index - 4 and - 239) on every 14th-16th page, the archive.org leaves on ten leaves of 440-820 and seven of 100-420.
    {"vol": 2, "pdf": 48230, "leaves": (432, 820), "index_offset": 427, "page_offset": 431},
    {"vol": 1, "pdf": 48229, "leaves": (84, 427), "index_offset": -156, "page_offset": 83},
]

# Leaves of the archive.org set that are no pages of Kohut's text: covers, a second title, a dedication.
NO_PAGE = {*range(1539, 1546), *range(1816, 1824), *range(2152, 2168), 2568, 2569, *range(2638, 2642), *range(2958, 2970)}


def leaf_run(first, last):
    """The leaves of the text from first to last, without NO_PAGE."""
    return [n for n in range(first, last + 1) if n not in NO_PAGE]


def volume_of(leaf):
    return next((v for v in VOLUMES if v["leaves"][0] <= leaf <= v["leaves"][1]), None)


# The 22 letters: (letter, name in the titles, key of the letter in Sefaria's file)
LETTERS = [("א", "Alef", "Letter Alef"), ("ב", "Bet", "Letter Bet"), ("ג", "Gimel", "Letter Gimel"),
           ("ד", "Dalet", "Letter Daled"), ("ה", "He", "Letter Heh"), ("ו", "Vav", "Letter Vav"),
           ("ז", "Zayin", "Letter Zayin"), ("ח", "Ḥet", "Letter Chet"), ("ט", "Tet", "Letter Tet"),
           ("י", "Yod", "Letter Yod"), ("כ", "Kaf", "Letter Kaf"), ("ל", "Lamed", "Letter Lamed"),
           ("מ", "Mem", "Letter Mem"), ("נ", "Nun", "Letter Nun"), ("ס", "Samekh", "Letter Samekh"),
           ("ע", "Ayin", "Letter Ayin"), ("פ", "Pe", "Letter Peh"), ("צ", "Tsadi", "Letter Tzadi"),
           ("ק", "Kof", "Letter Kof"), ("ר", "Resh", "Letter Resh"), ("ש", "Shin", "Letter Shin"),
           ("ת", "Tav", "Letter Tav")]
LETTER_NAME = {h: n for h, n, _ in LETTERS}
END = "END"      # the "letter" of a part that stands after the last letter: Nathan's closing poems

# The parts, in the order in which they were made (the number is the address, part-NN.html, and does not change).
# A part is a letter, or a run of pages of a long letter: number: (letter, volume of Kohut, first leaf).
# The build reads the rest from the text of the part: its leaves (the {page:…} marks), its first and last entry
# (the title), and data/sefaria/part-NN.json (the same entries in Sefaria's text). The contents list of the reader
# is in the order of the alphabet, by letter. A new part: BRIEF.md and the README ("A new part").
PARTS = {
    1: ("ו", 3, 1086),
    2: ("ז", 3, 1095), 3: ("ז", 3, 1105), 4: ("ז", 3, 1115), 5: ("ז", 3, 1125), 6: ("ז", 3, 1135), 7: ("ז", 3, 1144), 8: ("ז", 3, 1154),
    9: ("ח", 3, 1161), 10: ("ח", 3, 1172), 11: ("ח", 3, 1181), 12: ("ח", 3, 1191), 13: ("ח", 3, 1201), 14: ("ח", 3, 1211),
    15: ("ח", 3, 1221), 16: ("ח", 3, 1231), 17: ("ח", 3, 1241), 18: ("ח", 3, 1251), 19: ("ח", 3, 1261), 20: ("ח", 3, 1271),
    21: ("ח", 3, 1281), 22: ("ח", 3, 1291),
    23: ("ח", 3, 1301), 24: ("ח", 3, 1313), 25: ("ח", 3, 1324), 26: ("ח", 3, 1335), 27: ("ח", 3, 1346),
    # ד = pp. 1-169 of vol. 3 (leaves 834-1002), 306 entries in Sefaria's list
    28: ("ד", 3, 834), 29: ("ד", 3, 844), 30: ("ד", 3, 854), 31: ("ד", 3, 864), 32: ("ד", 3, 874),
    33: ("ד", 3, 884), 34: ("ד", 3, 894), 35: ("ד", 3, 904), 36: ("ד", 3, 914), 37: ("ד", 3, 923),
    38: ("ד", 3, 934), 39: ("ד", 3, 945), 40: ("ד", 3, 954), 41: ("ד", 3, 964), 42: ("ד", 3, 974),
    43: ("ד", 3, 983), 44: ("ד", 3, 994),
    # ה = pp. 170-252 of vol. 3 (leaves 1003-1085), 193 entries in Sefaria's list
    45: ("ה", 3, 1004), 46: ("ה", 3, 1016), 47: ("ה", 3, 1031), 48: ("ה", 3, 1042), 49: ("ה", 3, 1052),
    50: ("ה", 3, 1064), 51: ("ה", 3, 1074),
    # ט = pp. 1-102 of vol. 4 (leaves 1362-1463), 265 entries in Sefaria's list
    52: ("ט", 4, 1362), 53: ("ט", 4, 1371), 54: ("ט", 4, 1381), 55: ("ט", 4, 1391), 56: ("ט", 4, 1401),
    57: ("ט", 4, 1414), 58: ("ט", 4, 1423), 59: ("ט", 4, 1432), 60: ("ט", 4, 1441), 61: ("ט", 4, 1453),
    # י = pp. 103-176 of vol. 4 (leaves 1464-1537), 117 entries in Sefaria's list
    62: ("י", 4, 1464), 63: ("י", 4, 1482), 64: ("י", 4, 1513),
    # כ = pp. 177-368 of vol. 4 (leaves 1546-1737), 426 entries in Sefaria's list
    65: ("כ", 4, 1546), 66: ("כ", 4, 1554), 67: ("כ", 4, 1561), 68: ("כ", 4, 1572), 69: ("כ", 4, 1580),
    70: ("כ", 4, 1592), 71: ("כ", 4, 1600), 72: ("כ", 4, 1612), 73: ("כ", 4, 1623), 74: ("כ", 4, 1635),
    75: ("כ", 4, 1647), 76: ("כ", 4, 1660), 77: ("כ", 4, 1672), 78: ("כ", 4, 1677), 79: ("כ", 4, 1694),
    80: ("כ", 4, 1709), 81: ("כ", 4, 1721),
    # ל = pp. 1-63 of vol. 5 (leaves 1744-1806), 202 entries in Sefaria's list
    82: ("ל", 5, 1744), 83: ("ל", 5, 1752), 84: ("ל", 5, 1763), 85: ("ל", 5, 1777), 86: ("ל", 5, 1786),
    87: ("ל", 5, 1797),
    # מ = pp. 64-294 of vol. 5 (leaves 1807-2045), 643 entries in Sefaria's list
    88: ("מ", 5, 1807), 89: ("מ", 5, 1826), 90: ("מ", 5, 1833), 91: ("מ", 5, 1842), 92: ("מ", 5, 1852),
    93: ("מ", 5, 1863), 94: ("מ", 5, 1873), 95: ("מ", 5, 1884), 96: ("מ", 5, 1893), 97: ("מ", 5, 1900),
    98: ("מ", 5, 1909), 99: ("מ", 5, 1922), 100: ("מ", 5, 1936), 101: ("מ", 5, 1947), 102: ("מ", 5, 1962),
    103: ("מ", 5, 1978), 104: ("מ", 5, 1990), 105: ("מ", 5, 2003), 106: ("מ", 5, 2016), 107: ("מ", 5, 2031),
    # נ = pp. 295-400 of vol. 5 (leaves 2046-2151), 326 entries in Sefaria's list
    108: ("נ", 5, 2046), 109: ("נ", 5, 2055), 110: ("נ", 5, 2064), 111: ("נ", 5, 2079), 112: ("נ", 5, 2094),
    113: ("נ", 5, 2103), 114: ("נ", 5, 2112), 115: ("נ", 5, 2123), 116: ("נ", 5, 2133), 117: ("נ", 5, 2139),
    # ס = pp. 1-152 of vol. 6 (leaves 2168-2319), 447 entries in Sefaria's list
    118: ("ס", 6, 2168), 119: ("ס", 6, 2174), 120: ("ס", 6, 2181), 121: ("ס", 6, 2190), 122: ("ס", 6, 2199),
    123: ("ס", 6, 2208), 124: ("ס", 6, 2220), 125: ("ס", 6, 2229), 126: ("ס", 6, 2241), 127: ("ס", 6, 2250),
    128: ("ס", 6, 2258), 129: ("ס", 6, 2264), 130: ("ס", 6, 2270), 131: ("ס", 6, 2277), 132: ("ס", 6, 2286),
    133: ("ס", 6, 2296), 134: ("ס", 6, 2306),
    # ע = pp. 153-284 of vol. 6 (leaves 2320-2451), 340 entries in Sefaria's list
    135: ("ע", 6, 2320), 136: ("ע", 6, 2326), 137: ("ע", 6, 2338), 138: ("ע", 6, 2350), 139: ("ע", 6, 2361),
    140: ("ע", 6, 2367), 141: ("ע", 6, 2383), 142: ("ע", 6, 2391), 143: ("ע", 6, 2399), 144: ("ע", 6, 2406),
    145: ("ע", 6, 2421), 146: ("ע", 6, 2433), 147: ("ע", 6, 2441),
    # פ = pp. 285-468 of vol. 6 (leaves 2452-2637), 680 entries in Sefaria's list
    148: ("פ", 6, 2452), 149: ("פ", 6, 2457), 150: ("פ", 6, 2464), 151: ("פ", 6, 2476), 152: ("פ", 6, 2485),
    153: ("פ", 6, 2495), 154: ("פ", 6, 2502), 155: ("פ", 6, 2511), 156: ("פ", 6, 2521), 157: ("פ", 6, 2530),
    158: ("פ", 6, 2543), 159: ("פ", 6, 2553), 160: ("פ", 6, 2560), 161: ("פ", 6, 2565), 162: ("פ", 6, 2575),
    163: ("פ", 6, 2581), 164: ("פ", 6, 2587), 165: ("פ", 6, 2596), 166: ("פ", 6, 2603), 167: ("פ", 6, 2613),
    168: ("פ", 6, 2619), 169: ("פ", 6, 2630),
    # צ = pp. 1-52 of vol. 7 (leaves 2642-2693), 210 entries in Sefaria's list
    170: ("צ", 7, 2642), 171: ("צ", 7, 2651), 172: ("צ", 7, 2660), 173: ("צ", 7, 2668), 174: ("צ", 7, 2678), 175: ("צ", 7, 2684),
    # ק = pp. 53-230 of vol. 7 (leaves 2694-2871), 646 entries in Sefaria's list
    176: ("ק", 7, 2694), 177: ("ק", 7, 2700), 178: ("ק", 7, 2706), 179: ("ק", 7, 2714), 180: ("ק", 7, 2722), 181: ("ק", 7, 2732),
    182: ("ק", 7, 2737), 183: ("ק", 7, 2744), 184: ("ק", 7, 2751), 185: ("ק", 7, 2759), 186: ("ק", 7, 2770), 187: ("ק", 7, 2781),
    188: ("ק", 7, 2794), 189: ("ק", 7, 2803), 190: ("ק", 7, 2813), 191: ("ק", 7, 2823), 192: ("ק", 7, 2836), 193: ("ק", 7, 2846),
    194: ("ק", 7, 2859),
    # ר = pp. 231-316 of vol. 7 (leaves 2872-2957), 253 entries in Sefaria's list
    195: ("ר", 7, 2872), 196: ("ר", 7, 2880), 197: ("ר", 7, 2889), 198: ("ר", 7, 2898), 199: ("ר", 7, 2913), 200: ("ר", 7, 2926),
    201: ("ר", 7, 2939), 202: ("ר", 7, 2946),
    # ש = pp. 1-188 of vol. 8 (leaves 2970-3157), 510 entries in Sefaria's list
    203: ("ש", 8, 2970), 204: ("ש", 8, 2983), 205: ("ש", 8, 2996), 206: ("ש", 8, 3010), 207: ("ש", 8, 3021), 208: ("ש", 8, 3033),
    209: ("ש", 8, 3049), 210: ("ש", 8, 3059), 211: ("ש", 8, 3069), 212: ("ש", 8, 3081), 213: ("ש", 8, 3095), 214: ("ש", 8, 3106),
    215: ("ש", 8, 3119), 216: ("ש", 8, 3133), 217: ("ש", 8, 3144),
    # ת = pp. 189-293 of vol. 8 (leaves 3158-3262), 262 entries in Sefaria's list
    218: ("ת", 8, 3158), 219: ("ת", 8, 3170), 220: ("ת", 8, 3186), 221: ("ת", 8, 3198), 222: ("ת", 8, 3207), 223: ("ת", 8, 3217),
    224: ("ת", 8, 3229), 225: ("ת", 8, 3241), 226: ("ת", 8, 3251),
    # ב = pp. 1-216 of vol. 2 (leaves 432-647), 462 entries in Sefaria's list
    227: ("ב", 2, 432), 228: ("ב", 2, 445), 229: ("ב", 2, 458), 230: ("ב", 2, 468), 231: ("ב", 2, 480), 232: ("ב", 2, 497),
    233: ("ב", 2, 522), 234: ("ב", 2, 533), 235: ("ב", 2, 542), 236: ("ב", 2, 560), 237: ("ב", 2, 572), 238: ("ב", 2, 589),
    239: ("ב", 2, 597), 240: ("ב", 2, 609), 241: ("ב", 2, 617), 242: ("ב", 2, 623), 243: ("ב", 2, 636),
    # ג = pp. 217-387 of vol. 2 (leaves 648-818), 416 entries in Sefaria's list
    244: ("ג", 2, 648), 245: ("ג", 2, 657), 246: ("ג", 2, 665), 247: ("ג", 2, 673), 248: ("ג", 2, 683), 249: ("ג", 2, 692),
    250: ("ג", 2, 698), 251: ("ג", 2, 709), 252: ("ג", 2, 719), 253: ("ג", 2, 728), 254: ("ג", 2, 737), 255: ("ג", 2, 748),
    256: ("ג", 2, 758), 257: ("ג", 2, 768), 258: ("ג", 2, 779), 259: ("ג", 2, 788), 260: ("ג", 2, 798), 261: ("ג", 2, 806),
    # א = pp. 1-337 of vol. 1 (leaves 84-420), 1017 entries in Sefaria's list
    262: ("א", 1, 84), 263: ("א", 1, 88), 264: ("א", 1, 95), 265: ("א", 1, 100), 266: ("א", 1, 107), 267: ("א", 1, 114),
    268: ("א", 1, 123), 269: ("א", 1, 130), 270: ("א", 1, 138), 271: ("א", 1, 146), 272: ("א", 1, 160), 273: ("א", 1, 167),
    274: ("א", 1, 177), 275: ("א", 1, 187), 276: ("א", 1, 196), 277: ("א", 1, 206), 278: ("א", 1, 214), 279: ("א", 1, 223),
    280: ("א", 1, 232), 281: ("א", 1, 241), 282: ("א", 1, 251), 283: ("א", 1, 262), 284: ("א", 1, 270), 285: ("א", 1, 282),
    286: ("א", 1, 290), 287: ("א", 1, 299), 288: ("א", 1, 312), 289: ("א", 1, 323), 290: ("א", 1, 334), 291: ("א", 1, 343),
    292: ("א", 1, 352), 293: ("א", 1, 362), 294: ("א", 1, 374), 295: ("א", 1, 386), 296: ("א", 1, 393), 297: ("א", 1, 407),
    # the two poems at the end of the work: vol. 8, pp. 295-302 (leaves 3264-3271); verse, no entries
    298: ("END", 8, 3264),
}
# Letters of which only the first parts are published: letter -> (its last entry now, the words of Sefaria's text that the
# parts cover: data/work/partial_words.py). Take a letter out when it is whole. A part in PARTS with no files is passed over.
PARTIAL = {}
SEFARIA_URL = "https://www.sefaria.org/Sefer_HeArukh%2C_{sec}.{n}"


def letters_done():
    """The letters of which every part has its English file, and those in PARTIAL, in the order of the alphabet. So the parts
    of a letter in work can stand in PARTS before they are made."""
    en = Path(__file__).resolve().parents[1] / "data" / "en"
    have = {v[0] for v in PARTS.values()}
    open_ = {v[0] for k, v in PARTS.items() if not (en / f"part-{k:02d}.en.txt").exists()}
    return [h for h, _, _ in LETTERS if h in have and (h not in open_ or h in PARTIAL)]


def letter_runs(letters):
    """'ו–ז' for a run of letters, 'א–ה, ח–ת' for more runs."""
    order = [h for h, _, _ in LETTERS]
    runs, cur = [], []
    for h in order:
        if h in letters:
            cur.append(h)
        elif cur:
            runs.append(cur); cur = []
    if cur:
        runs.append(cur)
    return ", ".join(r[0] if len(r) == 1 else f"{r[0]}–{r[-1]}" for r in runs)


_done = letters_done()
_rest = [h for h, _, _ in LETTERS if h not in _done]
_whole = [h for h in _done if h not in PARTIAL]
REST = " ".join(x for x in [("The letters " + letter_runs(_rest)) if _rest else "",
                             ", ".join(f"and {h} after the entry {w}" for h, (w, _) in PARTIAL.items())] if x)

# Words of each letter in Sefaria's text (tags taken off), to say how much of the work is done.
LETTER_WORDS = {"א": 52574, "ב": 25329, "ג": 27198, "ד": 20446, "ה": 8121, "ו": 1325, "ז": 10041, "ח": 26846, "ט": 13903,
                "י": 4530, "כ": 22407, "ל": 8014, "מ": 25280, "נ": 12925, "ס": 21261, "ע": 18103, "פ": 30701, "צ": 10199,
                "ק": 31994, "ר": 13073, "ש": 23471, "ת": 12991}


def percent_done():
    """The share of the words that is published: the whole letters, and the published part of a letter in work."""
    done = sum(LETTER_WORDS[h] for h in _whole) + sum(n for _, n in PARTIAL.values())
    return round(100 * done / sum(LETTER_WORDS.values()))


_first = min(k for k, v in PARTS.items() if v[0] == _done[0])   # where "Start reading" goes

ABOUT = """Nathan ben Jehiel of Rome (c. 1035–1106) finished his <i>Arukh</i> in 1101: a dictionary of the words
of the Babylonian and Jerusalem Talmuds, the Targums and the Midrash, in the order of the alphabet. Its entries quote the
passages they explain, often in readings that are lost elsewhere, and they hand down the explanations of the
Geonim, of Rabbenu Ḥananel and of the scholars of Mainz and Narbonne; where a word is foreign, Nathan gives its
meaning in Greek, Latin, Arabic, Persian or the Italian of his own city. Benjamin Mussafia added his
<i>Musaf he-Arukh</i> (Amsterdam 1655), mostly on Greek and Latin words. Alexander Kohut's <i>Aruch Completum</i>
(Vienna 1878–92) gives the text from the Venice print of 1531, compared with manuscripts and early prints. This
reader gives Nathan's text and Mussafia's additions as Kohut prints them, beside a close English translation."""

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> Alexander Kohut, <i>Aruch Completum</i> (<i>Arukh ha-Shalem</i>), 8 vols., Vienna
1878–92, the text of Nathan with the additions of Mussafia. Scan: all eight volumes on
<a href="https://archive.org/details/arukh-hashalem-vienna-1892-images">archive.org</a> (public domain). The page
boxes in the Hebrew link to the page of that scan, and the Scan button shows a clear image of the page beside the
text.</li>
<li><b>What is given:</b> Nathan's entries, in the order of the print; Mussafia's additions in their place, in
parentheses that begin <span lang="he" dir="rtl">א"ב</span> ("Benjamin says"); and Kohut's short references to the
sources (in small type in the Hebrew). <b>Not given:</b> the entries that Kohut added (marked with an asterisk in his
edition), his etymologies and his long notes. They are on the scan of each page.</li>
<li><b>Checked against the print:</b> each part was read twice against the printed page, the headwords and their
vowel points from close views. The text of <a href="https://www.sefaria.org/Sefer_HeArukh">Sefaria</a> (a 19th-century popular print with
Mussafia's additions and a German gloss) was compared as a second witness. Spelling and abbreviations are as
printed; a reading that looks wrong is kept and has a ⚠ note.</li>
<li><b>Nathan's Talmud and ours:</b> Nathan quotes a Talmud that is centuries older than the printed one, and his words
often differ from it. In many of these places the note says whether a manuscript of the Talmud has his reading. The
manuscript readings are from the transcriptions of the Friedberg Jewish Manuscript Society (Hachi Garsinan), as
<a href="https://shas.alhatorah.org/">AlHaTorah</a> shows them.</li>
<li><b>Nathan's Targum:</b> many of his quotations from the "Targum Yerushalmi" are not in the printed Targums. The notes
give the readings of Targum Neofiti, the Fragment Targums and the Cairo Genizah, from the texts of the
<a href="https://cal.huc.edu/">Comprehensive Aramaic Lexicon</a> in the <a href="https://github.com/ETCBC/targum">ETCBC Targum
corpus</a> (CC BY-NC 4.0). Some notes also compare AlHaTorah's edition of the <i>Arukh</i>, which is in
preparation from a manuscript in London, and the Geonic commentary on Tohorot (edition of Rabbi Ezra Korach, on AlHaTorah).</li>
<li><b>Rows:</b> one row for each entry. Each entry has its own address (for example
<a href="part-01.html#valei">part-01.html#valei</a>) and a link to the same entry in Sefaria's text.</li>
<li><b>Kohut's corrections</b> of Nathan's words stand in the Hebrew as he prints them: the words he would delete
in gray parentheses, the words he would add in green square brackets.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>English.</b> Close to the Hebrew and the Aramaic, and literal. The passages that Nathan quotes are
identified in gray brackets, each compared with the text of the Talmud or Midrash; a reference opens the passage
from Sefaria. The names of languages are given in their plain modern form: "Latin" for Mussafia's "language of
Rome", "Italian" for Nathan's <i>la'az</i>.</li>
<li><b>Uncertain renderings and readings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Order of the work.</b> The reader grows letter by letter; a long letter is in several parts. The
contents list shows what is there. The work began in December 2026 with the third volume of Kohut
(<span lang="he" dir="rtl">ד–ח</span>), which is complete. It goes on from <span lang="he" dir="rtl">ט</span> to the end of
the alphabet, and <span lang="he" dir="rtl">א–ג</span> come last.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>

<h2>Editions, studies and translations</h2>
<ul>
<li>No translation of the <i>Arukh</i> into any language was found. The site also has S. J. L. Rapoport's
biography of Nathan, <a href="/rapoport-toladot/"><i>Toladot</i></a>, in English.</li>
<li>Kohut's edition is still the scholarly standard. The supplement
<i>Tosefet he-Arukh ha-Shalem</i> (S. Krauss and others, Vienna 1937) is in copyright and is not used.</li>
</ul>"""

WORK = {"schema": 1, "slug": "arukh", "order": 40, "kind": "translation",
        "title": "Nathan ben Jehiel of Rome, *Sefer he-Arukh*", "short_title": "*Arukh*", "title_he": TITLE_HE,
        "author": "Nathan ben Jehiel of Rome (c. 1035–1106)",
        "source_lang": "Hebrew and Aramaic",
        "status_label": (f"In progress · {len(_whole)} of 22 letters ({letter_runs(_whole)})"
                         + (f", part of {letter_runs(list(PARTIAL))}" if PARTIAL else "") if (_rest or PARTIAL)
                         else f"Complete · {len(_whole)} letters ({letter_runs(_whole)})"),
        "start": f"part-{_first:02d}.html", "start_label": f"The letter {LETTER_NAME[_done[0]]}",
        "summary": "The first great dictionary of the Talmud and the Midrash, in the text of Kohut's critical "
                   "edition, with an English translation.",
        "base_edition": {"label": "Kohut, Aruch Completum, Vienna 1878–92; scan on archive.org",
                         "scan_url": IA,
                         "scan_rights": {"name": "public domain"}},
        "method": "Hebrew and English in aligned rows, one row for each entry; Hebrew read from the scan, with the "
                  "OCR text as a draft and Sefaria's text as a second witness. Published letter by letter.",
        "cite": "Nathan ben Jehiel of Rome, *Sefer he-Arukh*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/arukh/", "repo": "https://github.com/openseforim/arukh", "doi": "10.5281/zenodo.25419196",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
