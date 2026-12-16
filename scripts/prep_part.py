"""Prepare the pages of a new part: render them from the HebrewBooks PDF of Kohut's volume, save the PDF's text
layer as an OCR draft, and add the printed page numbers.

  py -3.13 -I scripts/prep_part.py 1095 1153 [folder of the PDFs]

Writes, for each leaf of the range (leaf = the leaf number of the archive.org item, as in {page:l1095}):
  <scans>/hb/leaf_<leaf>_hb.png     the page at the PDF's own resolution (grey), for reading and for scripts/crop.py
  data/work/hb_text/l<leaf>.txt     the text layer of the PDF: a draft only (data/work/ is not committed)
  data/pages.json                   leaf -> printed page number
<scans> is openseforim-scans/scans/arukh beside the reader's folder. The PDFs (Hebrewbooks_org_<id>.pdf) are read from
<scans>/pdf if that folder is there, else from the Downloads folder. Which PDF has which leaves: VOLUMES in scripts/config.py. A file that is there is kept."""
import json
import sys
from pathlib import Path

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402

first, last = int(sys.argv[1]), int(sys.argv[2])
hb = ROOT.parent / "openseforim-scans" / "scans" / "arukh" / "hb"
_kept = hb.parent / "pdf"      # the copy of the PDFs beside the scans (kept since 16-Dec-2026)
pdf_dir = Path(sys.argv[3]) if len(sys.argv) > 3 else (_kept if _kept.exists() else Path.home() / "Downloads")
txt = ROOT / "data" / "work" / "hb_text"
for d in (hb, txt):
    d.mkdir(parents=True, exist_ok=True)
pages_file = ROOT / "data" / "pages.json"
pages = json.loads(pages_file.read_text(encoding="utf-8")) if pages_file.exists() else {}
docs = {}
for leaf in range(first, last + 1):
    vol = C.volume_of(leaf)
    if not vol:
        sys.exit(f"leaf {leaf}: no volume in VOLUMES (scripts/config.py)")
    doc = docs.get(vol["pdf"]) or docs.setdefault(vol["pdf"], pymupdf.open(pdf_dir / f"Hebrewbooks_org_{vol['pdf']}.pdf"))
    page = doc[leaf - vol["index_offset"]]
    png = hb / f"leaf_{leaf}_hb.png"
    if not png.exists():
        imgs = page.get_images(full=True)
        if len(imgs) == 1:      # a scanned page: the image as it is in the PDF
            pix = pymupdf.Pixmap(doc, imgs[0][0])
            pix = pymupdf.Pixmap(pymupdf.csGRAY, pix) if pix.colorspace is None or pix.n != 1 else pix
        else:
            pix = page.get_pixmap(dpi=600, colorspace=pymupdf.csGRAY)
        pix.save(png)
    (txt / f"l{leaf}.txt").write_text(page.get_text(), encoding="utf-8")
    pages[f"l{leaf}"] = str(leaf - vol["page_offset"])
    print(f"{leaf - first + 1}/{last - first + 1} leaf {leaf}: p. {pages[f'l{leaf}']}", flush=True)
pages_file.write_text(json.dumps(dict(sorted(pages.items())), ensure_ascii=False, indent=1), encoding="utf-8")
