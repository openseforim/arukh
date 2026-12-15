"""Reduced greyscale copies of the scan pages for the Scan panel: docs/scans/lNNNN.jpg, 900 px wide.

  py -3.13 -I scripts/make_scans.py [image folder]

The page images (leaf_NNNN.jpg, archive.org's JPEG of each leaf) are kept outside the repo, by default in
openseforim-scans/scans/arukh/img next to the reader's folder."""
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402

src = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "openseforim-scans" / "scans" / "arukh" / "img"
out = ROOT / "docs" / "scans"
out.mkdir(parents=True, exist_ok=True)
for num, (_, _, _, leaves) in C.PARTS.items():
    for leaf in leaves:
        dst = out / f"l{leaf}.jpg"
        if dst.exists():
            continue
        im = Image.open(src / f"leaf_{leaf}.jpg").convert("L")
        im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
        im.save(dst, quality=72, optimize=True)
        print("wrote", dst.name)
