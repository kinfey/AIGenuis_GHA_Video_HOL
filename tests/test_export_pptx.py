import io
import sys
import unittest
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.util import Inches

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from export_pptx import add_template_mark


class TemplateMarkTests(unittest.TestCase):
    def test_preserves_cropped_logo_instead_of_stretching_full_image(self):
        deck = Presentation()
        source_slide = deck.slides.add_slide(deck.slide_layouts[6])
        stream = io.BytesIO()
        Image.new("RGB", (1865, 864)).save(stream, "PNG")
        stream.seek(0)
        source = source_slide.shapes.add_picture(stream, 0, 0,
                                                 width=2001138, height=492467)
        source.crop_bottom = .46907
        target_slide = deck.slides.add_slide(deck.slide_layouts[6])
        mark = add_template_mark(target_slide, source)
        self.assertEqual(mark.width, Inches(2.1))
        self.assertAlmostEqual(mark.width / mark.height, source.width / source.height, places=5)
        self.assertEqual((mark.crop_left, mark.crop_top, mark.crop_right, mark.crop_bottom),
                         (source.crop_left, source.crop_top, source.crop_right, source.crop_bottom))
        self.assertEqual(mark.image.blob, source.image.blob)
