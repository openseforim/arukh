"""A sheet of the page heads of a HebrewBooks PDF of Kohut's volumes: to check, before a volume is planned, which PDF page
has which printed page, and if pages are missing (the PDF of volume 3 lacks pp. 313-320).

  py -3.13 -I scripts/pdf_heads.py 48231 0 40 1        PDF pages 0-39, every page
  py -3.13 -I scripts/pdf_heads.py 48231 0 664 10      every tenth page

Writes data/work/heads_<pdf>_<first>-<last>.png (the PDF page index, counted from 0, is written beside each head) and
prints the size of the pages."""
import sys
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
pdf, a, b, step = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
doc = pymupdf.open(ROOT.parent / "openseforim-scans" / "scans" / "arukh" / "pdf" / f"Hebrewbooks_org_{pdf}.pdf")
W, H, COLS = 620, 74, 3
idx = [i for i in range(a, min(b, len(doc)), step)]
rows = -(-len(idx) // COLS)
sheet = Image.new("L", (COLS * (W + 70), rows * (H + 6)), 255)
draw = ImageDraw.Draw(sheet)
for n, i in enumerate(idx):
    page = doc[i]
    r = page.rect
    clip = pymupdf.Rect(r.x0, r.y0 + r.height * .02, r.x1, r.y0 + r.height * .115)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(W / r.width, W / r.width), clip=clip, colorspace=pymupdf.csGRAY)
    im = Image.frombytes("L", (pix.width, pix.height), pix.samples).crop((0, 0, W, H))
    x, y = (n % COLS) * (W + 70), (n // COLS) * (H + 6)
    sheet.paste(im, (x + 60, y))
    draw.text((x + 4, y + 25), str(i), fill=0, font_size=24)
out = ROOT / "data" / "work" / f"heads_{pdf}_{a}-{b}.png"
sheet.save(out)
info = doc[a].get_images(full=True)
print(len(doc), "pages in the PDF;", out.name, sheet.size, "; image of the first page:", info[0][2:4] if info else "none")
