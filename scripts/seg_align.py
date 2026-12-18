"""Sentence alignment of a part: the reader can show each row as sentence pairs, the Hebrew beside the
English that translates it. The code is in the build kit (openseforim/kit, module oskit.seg: its first lines
describe the commands, the file data/seg/part-NN.align.txt and the settings).

  py -3.13 -I scripts/seg_align.py dump NN | check NN | apply NN | refjobs NN | refapply NN

This reader: a Hebrew piece also ends at a colon; ‹ › are brackets with no cut inside; only a dash after a
sentence end begins a piece. The rows are the entries of a letter (the heading is left out).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
import build_site as B  # noqa: E402
from oskit import seg  # noqa: E402


class Align(seg.Aligner):
    DASH = "sentence"
    STOPS_SRC = ".?!:"
    OPEN, CLOSE = seg.OPEN + "‹", seg.CLOSE + "›"

    def title(self, num):
        return f"the letter {B.PARTS[num][0]}"

    def rows_of(self, num):
        """[(row id, Hebrew block, English block)] for the entry rows of a part."""
        he = B.oslib.read_blocks(ROOT / "data" / "he" / f"part-{num:02d}.he.txt")
        en = B.oslib.read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
        if len(en) != len(he):
            sys.exit(f"part {num}: {len(he)} Hebrew blocks, {len(en)} English blocks")
        return [(f"u{i}", h_, x) for i, (h_, x) in enumerate(zip(he, en), 1) if not h_.startswith("#")]


A = Align(ROOT, B)

if __name__ == "__main__":
    A.cli()
