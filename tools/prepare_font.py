"""Subset the OFL Noto font for all committed storyboard text."""
import argparse
from pathlib import Path
from fontTools import subset

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("font", type=Path)
args = parser.parse_args()
text = "".join(p.read_text() for p in (ROOT / "content").rglob("*.json"))
text += "".join(p.read_text() for p in (ROOT / "tools").glob("*.py"))
options = subset.Options()
options.layout_features = ["*"]
font = subset.load_font(str(args.font), options)
subsetter = subset.Subsetter(options=options)
subsetter.populate(text=text + "".join(chr(i) for i in range(32, 127)))
subsetter.subset(font)
subset.save_font(font, str(ROOT / "engine/assets/NotoSansCJKsc-Regular.otf"), options)
