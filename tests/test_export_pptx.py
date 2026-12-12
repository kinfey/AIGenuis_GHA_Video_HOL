import io
import sys
import unittest
import tempfile
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from export_pptx import add_template_mark, fit_image, validate_layout, wrap_text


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

    def test_inserted_screenshot_keeps_explicit_geometry_after_placeholder_replacement(self):
        deck = Presentation()
        slide = deck.slides.add_slide(deck.slide_layouts[8])
        background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5), Inches(2), Inches(4), Inches(3))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "screenshot.png"
            Image.new("RGB", (800, 600)).save(path)
            fit_image(slide, path, 5, 2, 4, 3, placeholder=slide.placeholders[1])
            stream = io.BytesIO()
            deck.save(stream)
            stream.seek(0)
            restored = Presentation(stream)
        picture = next(s for s in restored.slides[0].shapes if s.name == "Experiment screenshot")
        self.assertEqual((picture.left, picture.top, picture.width, picture.height),
                         (Inches(5), Inches(2), Inches(4), Inches(3)))
        self.assertEqual((picture.crop_left, picture.crop_top, picture.crop_right, picture.crop_bottom),
                         (0, 0, 0, 0))
        self.assertGreater(list(restored.slides[0].shapes).index(picture),
                           next(i for i, shape in enumerate(restored.slides[0].shapes)
                                if shape.shape_id == background.shape_id))
        validate_layout(restored)

    def test_typographic_wrapping_keeps_mixed_language_content_and_product_names(self):
        value = "使用 GitHub Copilot App 製作可重製的影片，保留旁白、字幕與科學審稿。"
        wrapped = wrap_text(value, 4, 20)
        self.assertIn("\n", wrapped)
        self.assertIn("GitHub Copilot App", wrapped)
        self.assertEqual("".join(wrapped.split()), "".join(value.split()))
