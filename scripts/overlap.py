"""Where does Nathan use the words of a commentary? For each entry of the given parts, the runs of words that
Nathan's text shares with Rabbenu Hananel, Rabbenu Gershom, Rashi, the Rif, Rashbam, Ri Migash or Rav Nissim on the
Bavli, and that are NOT in the Bavli, the Mishnah or the Yerushalmi (so the shared words are the commentator's own,
not a quotation that both have).

  py -3.13 -I scripts/overlap.py 9 10 11          parts 9-11, runs of 7 words or more
  py -3.13 -I scripts/overlap.py all --min 10     every part, runs of 10 words or more

With "all" it writes data/sources/overlap.csv (utf-8-sig); for single parts, data/work/overlap-NN.csv: part, row, headword, commentary, place, words, the shared run, and
"named" (does the entry name Rabbenu Hananel, Rabbenu Gershom / Mainz, Rashi or Rav Hai?). A run is a chain of
4-word pieces; a piece that is also in the Talmud text breaks the chain. Read each run beside the commentary before
you cite it: the printed Rabbenu Gershom was in places filled in from the Arukh itself (Bekhorot 7b), so agreement
with it is not always independent evidence. The search tool behind this is tools\\corpus_find.py."""
import csv
import pickle
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
import corpus_find as cf  # noqa: E402
import config as C  # noqa: E402

N = 4
COMMENTARIES = [("RH", "Rabbeinu Chananel on"), ("RG", "Rabbeinu Gershom on"), ("Rashi", "Rashi on"), ("Rif", "Rif "),
                ("Rashbam", "Rashbam on"), ("RiMigash", "Ri Migash on"), ("RavNissim", "Rav Nissim Gaon on")]
NAMED = {"RH": r'ר"ח|רבינו חננאל|ר\' חננאל', "RG": r'גרש|מגנצ', "Rashi": r'רש"י|פירש"י', "RavHai": r"רב האי|ר' האי"}
GRAMS = cf.CACHE / f"arukh_overlap_grams_{N}.pkl"


def fin(w):
    return [x.translate(cf.FINALS) for x in w]


def build():
    """The 4-word pieces of the Talmud texts (a set) and of the commentaries (piece -> commentary, file, address)."""
    if GRAMS.exists():
        return pickle.loads(GRAMS.read_bytes())
    src = set()
    for folder in ("Bavli", "Mishnah", "Yerushalmi"):
        for f in cf.files([folder]):
            w = fin([x for _, ws in cf.segments(f) for x in ws])
            src.update(hash(" ".join(w[i:i + N])) for i in range(len(w) - N + 1))
        print(f"  {folder}: {len(src)} pieces", flush=True)
    com = {}
    for key, prefix in COMMENTARIES:
        fs = [f for f in cf.files(["Bavli commentary"]) if f.stem.startswith(prefix)]
        for f in fs:
            for addr, ws in cf.segments(f):
                w = fin(ws)
                for i in range(len(w) - N + 1):
                    g = " ".join(w[i:i + N])
                    if hash(g) not in src:
                        com.setdefault(g, (key, f.stem, addr))
        print(f"  {key}: {len(fs)} files, {len(com)} pieces so far", flush=True)
    GRAMS.parent.mkdir(parents=True, exist_ok=True)
    GRAMS.write_bytes(pickle.dumps((src, com)))
    return src, com


def nathan(block):
    """Nathan's own words of an entry block: without Mussafia's (א"ב …), Kohut's ‹ › and the marks."""
    b = re.sub(r"\{page:l\d+\}|<<|>>|☞", " ", block)
    b = re.sub(r"‹[^›]*›", " ", b)
    b = re.sub(r'\(א"ב[^)]*\)', " ", b)
    return b


if __name__ == "__main__":
    a = sys.argv[1:]
    mn = 7
    if "--min" in a:
        i = a.index("--min"); mn = int(a[i + 1]); del a[i:i + 2]
    whole = a == ["all"]
    parts = sorted(C.PARTS) if a == ["all"] else [int(x) for x in a]
    src, com = build()
    rows = []
    for num in parts:
        f = ROOT / "data" / "he" / f"part-{num:02d}.he.txt"
        if not f.exists():
            continue
        blocks = [b for b in re.split(r"\n\s*\n", f.read_text(encoding="utf-8").strip()) if b.strip()]
        for r, b in enumerate(blocks, 1):
            if b.startswith("#") or b.lstrip().startswith("☞"):
                continue
            hw = (re.search(r"<<(.+?)>>", b) or [None, ""])[1]
            text = nathan(b)
            w = fin(cf.plain_words(text))
            hit = [com.get(" ".join(w[i:i + N])) for i in range(len(w) - N + 1)]
            i = 0
            while i < len(hit):
                if hit[i]:
                    j = i
                    while j + 1 < len(hit) and hit[j + 1] and hit[j + 1][0] == hit[i][0]:
                        j += 1
                    n = j - i + N
                    if n >= mn:
                        key, stem, addr = hit[i]
                        named = ", ".join(k for k, pat in NAMED.items() if re.search(pat, b))
                        rows.append({"part": num, "row": r, "headword": hw, "commentary": key,
                                     "place": f"{stem} {addr}", "words": n, "run": " ".join(w[i:j + N]),
                                     "named_in_entry": named})
                    i = j + 1
                else:
                    i += 1
    # only "all" writes the table of the repository; a run for some parts writes a work file (not in git), so an
    # agent that checks its own part does not replace the whole table
    out = (ROOT / "data" / "sources" / "overlap.csv") if whole else (
        ROOT / "data" / "work" / f"overlap-{'-'.join(f'{n:02d}' for n in parts)}.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8-sig", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=["part", "row", "headword", "commentary", "place", "words", "run",
                                            "named_in_entry"])
        wr.writeheader()
        wr.writerows(rows)
    from collections import Counter
    ent = {(r["part"], r["row"], r["commentary"]) for r in rows}
    print(f"parts {parts[0]}-{parts[-1]}: {len(rows)} runs of {mn}+ words; entries by commentary:",
          dict(Counter(k for _, _, k in ent)))
    for r in sorted(rows, key=lambda r: -r["words"])[:12]:
        print(f"  {r['part']}:{r['row']} {r['headword']} | {r['commentary']} {r['place']} | {r['words']} words | named: {r['named_in_entry'] or '-'}")
    print("wrote", out)
