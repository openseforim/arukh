"""Write the short Talmud references of the English in full, so that oskit.cite links them to Sefaria:
[b. Ned 8b] -> [Nedarim 8b], [m. Nid 1:1] -> [Mishnah Niddah 1:1], [y. Shev 7:2] -> [Yerushalmi Shevi'it 7:2].
Only inside square brackets. Bible references stay short (the site's os-verses.js reads them).

  py -3.13 -I scripts/full_ref_names.py data/en/part-01.en.txt [...]"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
T = {"Ber": "Berakhot", "Shab": "Shabbat", "Eruv": "Eruvin", "Pes": "Pesaḥim", "Yoma": "Yoma", "Suk": "Sukkah",
     "Betz": "Beitzah", "RH": "Rosh Hashanah", "Ta'an": "Ta'anit", "Meg": "Megillah", "MK": "Mo'ed Katan",
     "Hag": "Ḥagigah", "Ḥag": "Ḥagigah", "Yev": "Yevamot", "Ket": "Ketubbot", "Ned": "Nedarim", "Naz": "Nazir",
     "Sot": "Sotah", "Git": "Gittin", "Kid": "Kiddushin", "BK": "Bava Kamma", "BM": "Bava Metzia", "BB": "Bava Batra",
     "Sanh": "Sanhedrin", "Mak": "Makkot", "Shevu": "Shevu'ot", "AZ": "Avodah Zarah", "Hor": "Horayot",
     "Zev": "Zevaḥim", "Men": "Menaḥot", "Hul": "Ḥullin", "Ḥul": "Ḥullin", "Bekh": "Bekhorot", "Arakh": "Arakhin",
     "Tem": "Temurah", "Ker": "Keritot", "Me'il": "Me'ilah", "Tam": "Tamid", "Nid": "Niddah", "Eduy": "Eduyot",
     "Kel": "Kelim", "Ma'as": "Ma'asrot", "Neg": "Nega'im", "Shev": "Shevi'it", "Pe'ah": "Pe'ah", "Kil": "Kilayim",
     "Ter": "Terumot", "Avot": "Avot", "Oho": "Oholot", "Par": "Parah", "Toh": "Tohorot", "Mikv": "Mikva'ot",
     "Makh": "Makhshirin", "Zav": "Zavim", "Yad": "Yadayim", "Ukts": "Uktsin", "Bik": "Bikkurim", "Hal": "Ḥallah",
     "Orl": "Orlah", "Dem": "Demai", "Shek": "Shekalim", "Mid": "Middot", "Kin": "Kinnim"}
PRE = {"b.": "", "m.": "Mishnah ", "y.": "Yerushalmi "}
ref = re.compile(r"\b([bmy]\.) (" + "|".join(sorted(map(re.escape, T), key=len, reverse=True)) + r") (?=\d)")


def fix(m):
    return "[" + ref.sub(lambda r: PRE[r.group(1)] + T[r.group(2)] + " ", m.group(1)) + "]"


for p in sys.argv[1:]:
    t = open(p, encoding="utf-8").read()
    new = re.sub(r"\[([^\]]+)\]", fix, t)
    left = re.findall(r"\b[bmy]\. [A-Z][\w']*", new)
    open(p, "w", encoding="utf-8", newline="\n").write(new)
    print(p, "changed" if new != t else "unchanged", "| short forms left:", left)
