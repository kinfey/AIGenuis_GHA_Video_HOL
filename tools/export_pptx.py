"""Create local workshop decks from a user-supplied template without removing labels."""
import argparse
import hashlib
import io
import json
import re
from pathlib import Path
from zipfile import ZipFile

from PIL import Image, ImageFont
from functools import lru_cache
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.xmlchemy import OxmlElement
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from build_slides import DECKS, SCREENSHOTS

ROOT = Path(__file__).resolve().parents[1]
PAGES = "https://kinfey.github.io/AIGenuis_GHA_Video_HOL/"
REPO = "https://github.com/kinfey/AIGenuis_GHA_Video_HOL"
PURPLE = "C3B1E1"
INK = "EDF4F8"
BRANDS = ROOT / "docs/assets/brands"


@lru_cache(maxsize=16)
def measure_font(size):
    return ImageFont.truetype(str(ROOT / "engine/assets/NotoSansCJKsc-Regular.otf"), round(size * 4))


def wrap_text(value, width, size):
    font = measure_font(size)
    limit = width * 72 * .91
    tokens = re.findall(
        r"GitHub Copilot App|Copilot SDK|Gemini 4 Neon|[A-Za-z0-9_.,:/+×\\()'-]+|"
        r"\s+|[^\x00-\x7F][，。；：！？、）】》”’]?|.", value)
    lines, line = [], ""
    for token in tokens:
        candidate = line + token
        if line.strip() and font.getlength(candidate) / 4 > limit:
            lines.append(line.rstrip())
            line = token.lstrip()
        else:
            line = candidate
    if line.strip():
        lines.append(line.rstrip())
    return "\n".join(lines)


def product_mark(slide, product, x, y, w, h):
    path = BRANDS / f"{product}.png"
    if not path.exists():
        raise ValueError("Official product assets missing; run node tools/render_brand_assets.mjs")
    with Image.open(path) as image:
        ratio = min(w / image.width, h / image.height)
        width, height = image.width * ratio, image.height * ratio
    shape = slide.shapes.add_picture(str(path), Inches(x), Inches(y + (h - height) / 2),
                                     width=Inches(width), height=Inches(height))
    shape.name = f"Official {product} mark"
    return shape


def emphasize(shape):
    terms = re.compile(r"(GitHub Copilot App|Copilot SDK|Hyperframes|EdgeTTS|FFmpeg|Gemini 4 Neon|"
                       r"540×960|384,400 km|24 fps|H\.264|AAC|hf-seek|2046|30 seconds|30 秒|720)")
    for paragraph in shape.text_frame.paragraphs:
        value = paragraph.text
        paragraph.clear()
        for part in terms.split(value):
            if not part:
                continue
            run = paragraph.add_run()
            run.text = part
            if terms.fullmatch(part):
                run.font.bold = True
                run.font.color.rgb = RGBColor.from_string("B9DBD0")


def text(slide, value, x, y, w, h, size=24, color=INK, bold=False):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.word_wrap = True
    frame.auto_size = MSO_AUTO_SIZE.NONE
    frame.vertical_anchor = MSO_ANCHOR.TOP
    frame.margin_left = frame.margin_right = 0
    frame.margin_top = frame.margin_bottom = 0
    for i, line in enumerate(value.split("\n")):
        paragraph = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        paragraph.text = line
        paragraph.space_after = Pt(16)
        paragraph.font.name = "Segoe UI"
        paragraph.font.size = Pt(size)
        paragraph.font.bold = bold
        paragraph.font.color.rgb = RGBColor.from_string(color)
        paragraph.line_spacing = 1.16
    return shape


def fit_image(slide, path, x, y, w, h, placeholder=None):
    with Image.open(path) as image:
        scale = min(w / image.width, h / image.height)
        width, height = image.width * scale, image.height * scale
    left, top = Inches(x + (w - width) / 2), Inches(y + (h - height) / 2)
    if placeholder is not None:
        # Insertion replaces the placeholder and otherwise re-inherits its full-page geometry.
        picture = placeholder.insert_picture(str(path))
        picture.left, picture.top = left, top
        picture.width, picture.height = Inches(width), Inches(height)
        picture.crop_left = picture.crop_right = picture.crop_top = picture.crop_bottom = 0
    else:
        picture = slide.shapes.add_picture(str(path), left, top,
                                          width=Inches(width), height=Inches(height))
    picture.name = "Experiment screenshot"
    tree = slide.shapes._spTree
    tree.remove(picture._element)
    tree.insert_element_before(picture._element, "p:extLst")
    return picture


def add_template_mark(slide, source):
    width = Inches(2.1)
    height = round(width * source.height / source.width)
    mark = slide.shapes.add_picture(io.BytesIO(source.image.blob), Inches(10.55),
                                    Inches(.4), width=width, height=height)
    mark.name = "AI Genius template mark"
    mark.crop_left, mark.crop_top = source.crop_left, source.crop_top
    mark.crop_right, mark.crop_bottom = source.crop_right, source.crop_bottom
    return mark


def panel(slide, x, y, w, h, name):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                                   Inches(w), Inches(h))
    shape.name = name
    shape.adjustments[0] = .035
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string("102A39")
    shape.line.color.rgb = RGBColor.from_string("294652")
    shape.line.width = Pt(.75)
    return shape


def insights(slide, items, screenshot=False):
    if screenshot:
        y = 2.13
        for size in (18, 17.5, 17):
            wrapped = [wrap_text(item, 4.99, size) for item in items]
            heights = [(size * 1.45 + (item.count("\n")) * size * 1.1) / 72 + .26
                       for item in wrapped]
            spare = 4.4 - .28 - sum(heights)
            if spare >= 0:
                heights = [height + spare / 3 for height in heights]
                break
        else:
            raise ValueError("Screenshot-column text exceeds the readable layout budget")
        for i, (item, height) in enumerate(zip(wrapped, heights), 1):
            panel(slide, .64, y, 5.88, height, f"Insight {i:02} panel")
            text(slide, f"{i:02}", .82, y + .14, .43, .35, 14, "B9DBD0", True).name = f"Insight {i:02} number"
            body = text(slide, item, 1.34, y + .13, 4.99, height - .22, size)
            body.name = f"Insight {i:02} text"
            for p in body.text_frame.paragraphs:
                p.line_spacing = 1.1
                p.space_after = Pt(0)
            emphasize(body)
            y += height + .14
    else:
        width, gap = 3.83, .28
        for i, item in enumerate(items, 1):
            x = .64 + (i - 1) * (width + gap)
            panel(slide, x, 2.18, width, 4.12, f"Insight {i:02} panel")
            text(slide, f"{i:02}", x + .25, 2.47, .65, .43, 23, "B9DBD0", True).name = f"Insight {i:02} number"
            body = text(slide, wrap_text(item, width - .5, 20), x + .25, 3.04,
                        width - .5, 3.03, 20)
            body.name = f"Insight {i:02} text"
            for p in body.text_frame.paragraphs:
                p.line_spacing = 1.18
                p.space_after = Pt(0)
            emphasize(body)


def validate_layout(prs):
    for number, slide in enumerate(prs.slides, 1):
        pictures = [shape for shape in slide.shapes if shape.name == "Experiment screenshot"]
        for picture in pictures:
            if (picture.left < 0 or picture.top < 0 or picture.left + picture.width > prs.slide_width
                    or picture.top + picture.height > prs.slide_height):
                raise ValueError(f"Screenshot outside slide {number}")
            for shape in slide.shapes:
                if not shape.has_text_frame or not shape.text.strip():
                    continue
                overlap_w = min(shape.left + shape.width, picture.left + picture.width) - max(shape.left, picture.left)
                overlap_h = min(shape.top + shape.height, picture.top + picture.height) - max(shape.top, picture.top)
                if overlap_w > 0 and overlap_h > 0:
                    raise ValueError(f"Screenshot overlaps {shape.name} on slide {number}")


def diagram(slide, labels):
    step = 12 / len(labels)
    for i, label in enumerate(labels):
        x = .64 + i * step
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(4.65),
                                     Inches(step - .34), Inches(1.05))
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor.from_string("183140")
        box.line.color.rgb = RGBColor.from_string(PURPLE)
        box.text_frame.word_wrap = True
        box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        box.text = label
        for p in box.text_frame.paragraphs:
            p.font.size = Pt(16)
            p.font.color.rgb = RGBColor.from_string(INK)
        if i < len(labels) - 1:
            arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + step - .28),
                                           Inches(5.04), Inches(.22), Inches(.22))
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = RGBColor.from_string(PURPLE)
            arrow.line.fill.background()


def architecture(slide):
    nodes = [(.64, 5.0, 2.1, 1.05, "Brief / review"),
             (3.05, 5.0, 2.1, 1.05, "Copilot SDK\nReviewed JSON"),
             (5.8, 4.42, 2.48, .92, "Hyperframes\nCanvas frames"),
             (5.8, 5.62, 2.48, .92, "EdgeTTS\nVoice clips"),
             (9.12, 5.0, 3.0, 1.05, "FFmpeg\nMP4 + captions")]
    for index, (x, y, w, h, label) in enumerate(nodes):
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                                     Inches(w), Inches(h))
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor.from_string("183140")
        box.line.color.rgb = RGBColor.from_string(PURPLE)
        box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        box.text_frame.word_wrap = True
        if index in (1, 2, 4):
            product = {1: "copilot", 2: "hyperframes", 4: "ffmpeg"}[index]
            if product == "hyperframes":
                product_mark(slide, product, x + .18, y + .12, w - .36, .22)
                text(slide, "Canvas frames", x + .18, y + .5, w - .36, .3, 14)
            else:
                product_mark(slide, product, x + .16, y + .13, .3, .3)
                title, detail = label.split("\n")
                text(slide, title, x + .57, y + .17, w - .72, .3, 14, INK, True)
                text(slide, detail, x + .18, y + .56, w - .36, .3, 14)
        else:
            box.text = label
            for p in box.text_frame.paragraphs:
                p.font.size = Pt(16)
                p.font.color.rgb = RGBColor.from_string(INK)
    for x1, y1, x2, y2 in [(2.74, 5.525, 3.05, 5.525), (5.15, 5.525, 5.8, 4.88),
                           (5.15, 5.525, 5.8, 6.08), (8.28, 4.88, 9.12, 5.525),
                           (8.28, 6.08, 9.12, 5.525)]:
        connector = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
                                               Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        connector.line.color.rgb = RGBColor.from_string(PURPLE)
        connector.line.width = Pt(2)
        arrow = OxmlElement("a:tailEnd")
        arrow.set("type", "triangle")
        connector._element.spPr.get_or_add_ln().append(arrow)


def duration_chart(slide, categories, values, unit, y):
    data = CategoryChartData()
    data.categories = categories
    data.add_series(unit, values)
    chart = slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,
                                   Inches(.85), Inches(y), Inches(11.55), Inches(2.48),
                                   data).chart
    chart.has_legend = False
    chart.has_title = False
    chart.value_axis.minimum_scale = 0
    chart.category_axis.tick_labels.font.size = Pt(13)
    chart.value_axis.tick_labels.font.size = Pt(12)
    chart.category_axis.tick_labels.font.color.rgb = RGBColor.from_string(INK)
    chart.value_axis.tick_labels.font.color.rgb = RGBColor.from_string(INK)
    chart.value_axis.major_gridlines.format.line.color.rgb = RGBColor.from_string("38515E")
    chart.value_axis.major_gridlines.format.line.width = Pt(.6)
    chart.plots[0].has_data_labels = True
    labels = chart.plots[0].data_labels
    labels.position = XL_LABEL_POSITION.OUTSIDE_END
    labels.font.size = Pt(16)
    labels.font.color.rgb = RGBColor.from_string(INK)
    series = chart.series[0]
    series.format.fill.solid()
    series.format.fill.fore_color.rgb = RGBColor.from_string(PURPLE)
    series.format.line.fill.background()
    properties = OxmlElement("c:spPr")
    fill = OxmlElement("a:solidFill")
    color = OxmlElement("a:srgbClr")
    color.set("val", "091F2E")
    fill.append(color)
    properties.append(fill)
    external = chart._chartSpace.xpath("./c:externalData")
    if external:
        chart._chartSpace.insert(chart._chartSpace.index(external[0]), properties)
    else:
        chart._chartSpace.append(properties)
    text(slide, unit, .85, y - .33, 10, .25, 12, "B9DBD0").name = "Chart unit"


def export(template, out, portrait):
    template_hash = hashlib.sha256(template.read_bytes()).hexdigest()
    with ZipFile(template) as package:
        labels = {name: package.read(name) for name in package.namelist()
                  if name.startswith("docMetadata/")}
        themes = {name: package.read(name) for name in package.namelist()
                  if name.startswith("ppt/theme/") and name.endswith(".xml")}
    out.mkdir(parents=True, exist_ok=True)
    records = []
    for lang in ("en", "zh-CN", "zh-TW"):
        prs = Presentation(template)
        for relationship in list(prs.part.package._rels.values()):
            if relationship.reltype.endswith("/metadata/thumbnail"):
                prs.part.package._rels.pop(relationship.rId)
        for slide_id in list(prs.slides._sldIdLst):
            prs.part.drop_rel(slide_id.rId)
            prs.slides._sldIdLst.remove(slide_id)
        _, dark = prs.slide_masters
        body_layout = next(layout for layout in dark.slide_layouts
                           if layout.name == "Blank_with Head")
        text_layout = next(layout for layout in dark.slide_layouts
                           if layout.name == "1-column_Text")
        image_layout = next(layout for layout in dark.slide_layouts
                            if layout.name == "1-column_Text_with Image")
        cover_layout = next(layout for layout in dark.slide_layouts
                            if layout.name == "1_Title_Illustration_Soft focus")
        brand = next(shape for shape in cover_layout.shapes if shape.name == "Picture 27")
        prs.core_properties.title = f"MOONSHOT — AI Genius workshop ({lang})"
        prs.core_properties.author = "AI Genius Workshop"
        prs.core_properties.last_modified_by = "AI Genius Workshop"
        prs.core_properties.subject = "GitHub Copilot App video production"
        prs.core_properties.keywords = "AI Genius, MOONSHOT, GitHub Copilot App"
        for number, (title, bullets, notes) in enumerate(DECKS[lang], 1):
            screenshot = SCREENSHOTS.get(number)
            has_diagram = number in (7, 15, 26, 27, 29)
            has_chart = number in (8, 28)
            layout = (cover_layout if number == 1 else image_layout if screenshot
                      else body_layout if has_diagram or has_chart else text_layout)
            slide = prs.slides.add_slide(layout)
            for placeholder in slide.placeholders:
                if placeholder.has_text_frame:
                    placeholder.text = ""
            if number == 1:
                title_shape = slide.shapes.title
                title_shape.text = {
                    "en": "Using GitHub Copilot App as Your Video Production Tool",
                    "zh-CN": "使用 GitHub Copilot App 作为您的视频制作工具",
                    "zh-TW": "使用 GitHub Copilot App 作為您的視頻製作工具",
                }[lang]
                title_shape.left, title_shape.top = Inches(.64), Inches(2.48)
                title_shape.width, title_shape.height = Inches(6.3), Inches(1.83)
                title_shape.text_frame.word_wrap = True
                title_shape.text_frame.paragraphs[0].font.size = Pt(30)
                title_shape.text_frame.paragraphs[0].font.name = "Segoe UI Semibold"
                title_shape.text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
                for idx, value, top, size in (
                    (44, "Kinfey Lo", 4.55, 24),
                    (45, "Solution Engineer", 5.06, 18),
                ):
                    speaker = slide.placeholders[idx]
                    speaker.left, speaker.top = Inches(.64), Inches(top)
                    speaker.width, speaker.height = Inches(6.3), Inches(.43)
                    speaker.text = value
                    p = speaker.text_frame.paragraphs[0]
                    p.font.name, p.font.size = "Segoe UI", Pt(size)
                    p.font.color.rgb = RGBColor(255, 255, 255)
                text(slide, "AI Genius · 60 min · 5 labs · 3 languages", .64, 5.65,
                     6.2, .4, 16, "C3B1E1")
                product_mark(slide, "gemini", .64, 6.18, .27, .27)
                text(slide, "Gemini 4 Neon", 1.0, 6.22, 1.4, .24, 11, "B9DBD0")
                product_mark(slide, "hyperframes", 2.56, 6.17, 1.55, .27)
                text(slide, "EdgeTTS", 4.26, 6.22, .8, .24, 11, "B9DBD0")
                product_mark(slide, "copilot", 5.16, 6.18, .27, .27)
                text(slide, "Copilot SDK", 5.56, 6.22, 1.2, .24, 11, "B9DBD0")
                with Image.open(portrait) as image:
                    stream = io.BytesIO()
                    image.save(stream, format="PNG")
                    stream.seek(0)
                    slide.placeholders[21].insert_picture(stream)
                slide.placeholders[13].text = "AI Genius"
                slide.placeholders[14].text = "MOONSHOT · GitHub Copilot App workshop"
            else:
                heading = slide.shapes.title
                heading.left, heading.top = Inches(.64), Inches(.86)
                heading.width, heading.height = Inches(9.35), Inches(.92)
                heading.text_frame.word_wrap = True
                heading.text_frame.auto_size = MSO_AUTO_SIZE.NONE
                heading.text_frame.margin_left = heading.text_frame.margin_right = 0
                heading.text_frame.margin_top = heading.text_frame.margin_bottom = 0
                heading.text_frame.vertical_anchor = MSO_ANCHOR.TOP
                heading.text = title
                p = heading.text_frame.paragraphs[0]
                p.font.name, p.font.size, p.font.bold = "Segoe UI Semibold", Pt(27), True
                p.font.color.rgb = RGBColor.from_string(PURPLE)
                p.line_spacing = 1.08
                p.space_after = Pt(0)
                add_template_mark(slide, brand)
                product = {12: "gemini", 13: "gemini", 19: "hyperframes"}.get(number, "copilot")
                product_mark(slide, product, .64, .35, .47 if product != "hyperframes" else 1.25, .36)
                label_x = 1.23 if product != "hyperframes" else 2.08
                label = {"gemini": "GEMINI  /  STORY DRAFTING",
                         "hyperframes": "DETERMINISTIC FRAME ENGINE",
                         "copilot": "GITHUB COPILOT APP  /  VIDEO PRODUCTION LAB"}[product]
                text(slide, label, label_x, .43, 9.9 - label_x,
                     .23, 10, "B9DBD0").name = "Section label"
                rule = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(.64), Inches(1.91),
                                                  Inches(12.69), Inches(1.91))
                rule.name = "Header rule"
                rule.line.color.rgb = RGBColor.from_string("294652")
                rule.line.width = Pt(.75)
                lines = "\n".join("• " + item for item in bullets.split("|"))
                if has_diagram or has_chart:
                    summary = text(slide, lines, .72, 2.15, 11.8, 1.6, 18.5)
                    summary.name = "Technical summary"
                    for p in summary.text_frame.paragraphs:
                        p.line_spacing = 1.12
                        p.space_after = Pt(7)
                    emphasize(summary)
                else:
                    insights(slide, bullets.split("|"), screenshot=bool(screenshot))
                    if number in (3, 18, 19):
                        product_mark(slide, "hyperframes" if number == 19 else "copilot",
                                     1.9, 2.43, 2.15 if number == 19 else .53, .43)
                if number in (7, 15, 26):
                    architecture(slide)
                elif number == 27:
                    diagram(slide, ["model\nGemini 4 Neon", "scenes = 6",
                                    "duration = 5 s", "title / caption", "narration"])
                elif number == 29:
                    diagram(slide, ["EdgeTTS\n+15% voice", "atempo\n≤ 1.4", "apad\n5 s per shot",
                                    "Original score\nmix", "FFmpeg\nAAC audio"])
                if number == 8:
                    duration_chart(slide, ["01", "02", "03", "04", "05"],
                                   [10, 8, 17, 15, 10], "Lab duration / min · total 60", 4.08)
                elif number == 28:
                    duration_chart(slide, [f"{i:02}" for i in range(1, 7)],
                                   [5] * 6, "Scene duration / s · 120 frames per scene", 4.08)
                if screenshot:
                    panel(slide, 6.94, 2.13, 5.75, 4.4, "Screenshot frame")
                    fit_image(slide, ROOT / f"docs/assets/screenshots/lab-{screenshot:02}.{lang}.png",
                              7.1, 2.28, 5.43, 4.08, placeholder=slide.placeholders[19])
                    caption = {"en": f"LAB {screenshot:02}  /  REAL OUTPUT INSPECTION",
                               "zh-CN": f"实验 {screenshot:02}  /  真实产物检查",
                               "zh-TW": f"實驗 {screenshot:02}  /  真實產物檢查"}[lang]
                    text(slide, caption, 7.1, 6.64, 5.43, .24, 11, "B9DBD0").name = "Screenshot caption"
                footer = text(slide, "AI Genius  ·  GitHub Copilot App", .64, 7.05,
                              10, .24, 11, PURPLE)
                footer.text_frame.paragraphs[0].runs[0].hyperlink.address = PAGES + lang + "/"
                text(slide, f"{number:02} / {len(DECKS[lang])}", 11.5, 7.05, 1.12, .24, 11, PURPLE)
            for shape in slide.shapes:
                if not shape.has_text_frame:
                    continue
                for paragraph in shape.text_frame.paragraphs:
                    face = "Segoe UI" if lang == "en" else "Microsoft YaHei"
                    paragraph.font.name = face
                    properties = paragraph._p.get_or_add_pPr()
                    properties.set("marL", "0")
                    properties.set("indent", "0")
                    for tag in ("a:buNone", "a:buAutoNum", "a:buChar", "a:buBlip"):
                        for existing in properties.findall(qn(tag)):
                            properties.remove(existing)
                    properties.append(OxmlElement("a:buNone"))
                    for font in (paragraph.font, *(run.font for run in paragraph.runs)):
                        font.name = face
                        east_asian = OxmlElement("a:ea")
                        east_asian.set("typeface", face)
                        for existing in font._rPr.findall(qn("a:ea")):
                            font._rPr.remove(existing)
                        font._rPr.append(east_asian)
            for shape in slide.shapes:
                if shape.has_chart:
                    chart = shape.chart
                    for font in (chart.category_axis.tick_labels.font,
                                 chart.value_axis.tick_labels.font, chart.plots[0].data_labels.font):
                        font.name = "Segoe UI" if lang == "en" else "Microsoft YaHei"
            slide.notes_slide.notes_text_frame.text = (
                notes + f"\n\nWorkshop: {PAGES}{lang}/\nRepository: {REPO}\n"
                "AI Genius template: original masters, layouts, themes and classification metadata retained."
                "\nProduct mark sources: docs/assets/brands/SOURCES.md; no endorsement is implied."
            )
            for paragraph in slide.notes_slide.notes_text_frame.paragraphs:
                paragraph.font.name = "Segoe UI" if lang == "en" else "Microsoft YaHei"
            transition = OxmlElement("p:transition")
            transition.set("spd", "med")
            transition.set("advClick", "1")
            transition.append(OxmlElement("p:fade"))
            slide._element.append(transition)
        validate_layout(prs)
        target = out / f"moonshot.{lang}.pptx"
        prs.save(target)
        with ZipFile(target) as package:
            if package.testzip():
                raise ValueError(f"Invalid PowerPoint package: {target.name}")
            for name, content in {**labels, **themes}.items():
                if package.read(name) != content:
                    raise ValueError(f"Template metadata/theme changed: {name}")
            charts = [name for name in package.namelist()
                      if name.startswith("ppt/charts/chart") and name.endswith(".xml")]
            if len(charts) != 2:
                raise ValueError(f"Expected two editable native charts: {target.name}")
            if any(not slide._element.xpath("./p:transition/p:fade") for slide in prs.slides):
                raise ValueError(f"Native fade transition missing: {target.name}")
            for slide in list(prs.slides)[1:]:
                mark = next(shape for shape in slide.shapes if shape.name == "AI Genius template mark")
                if abs(mark.width / mark.height - brand.width / brand.height) > .00001:
                    raise ValueError(f"Template logo aspect ratio changed: {target.name}")
                if (mark.crop_left, mark.crop_top, mark.crop_right, mark.crop_bottom) != (
                        brand.crop_left, brand.crop_top, brand.crop_right, brand.crop_bottom):
                    raise ValueError(f"Template logo crop changed: {target.name}")
        records.append({"language": lang, "file": target.name, "slides": len(prs.slides),
                        "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                        "templateThemesPreserved": True, "classificationMetadataPreserved": bool(labels),
                        "contentMaster": "Original AI Genius DARK MODE",
                        "templateMarkAspectAndCropPreserved": True,
                        "chineseFont": "Microsoft YaHei" if lang != "en" else None,
                        "nativeCharts": len(charts), "editableDiagrams": 5,
                        "experimentScreenshots": len(SCREENSHOTS),
                        "layout": "Three insight cards; dedicated screenshot column; compact technical summaries",
                        "screenshotTextOverlap": False,
                        "officialProductMarks": ["GitHub Copilot", "Google Gemini", "Hyperframes", "FFmpeg"],
                        "nativeFadeTransitions": len(prs.slides)})
    if hashlib.sha256(template.read_bytes()).hexdigest() != template_hash:
        raise ValueError("Original template changed")
    evidence = {"template": template.name, "templateSha256": template_hash,
                "method": "Local python-pptx; original template unchanged",
                "publication": "User-directed release of generated decks; original template and classification metadata retained",
                "decks": records}
    (out / "presentations.json").write_text(json.dumps(evidence, indent=2) + "\n")
    print(json.dumps(evidence, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True,
                        help="Local output directory; labeled templates must not be published without permission")
    parser.add_argument("--portrait", type=Path, required=True,
                        help="User-supplied speaker photo; stays local")
    args = parser.parse_args()
    export(args.template.resolve(), args.output.resolve(), args.portrait.resolve())
