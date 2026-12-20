"""Verify the exact workshop output shapes and local publication links."""
import argparse
import hashlib
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
LANGS = ("zh-CN", "zh-TW", "en")
PROJECTS = ("baseline", "science", "cinematic", "future")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.slides = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for name in ("href", "src", "poster"):
            if attrs.get(name):
                self.urls.append(attrs[name])
        if tag == "section" and "slide" in attrs.get("class", "").split():
            self.slides += 1


def verify(static=False):
    failures = []
    report = {"languages": list(LANGS), "expectedVideos": 12, "checks": []}

    def check(condition, message):
        report["checks"].append({"check": message, "passed": bool(condition)})
        if not condition:
            failures.append(message)

    manifest = ROOT / "ppt/presentations.json"
    entries = {row["language"]: row for row in json.loads(manifest.read_text())["decks"]} if manifest.exists() else {}
    ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main"}
    for lang in LANGS:
        source = ROOT / "ppt" / f"moonshot.{lang}.pptx"
        staged = DOCS / "ppt" / source.name
        check(source.exists() and staged.exists(), f"{lang} canonical and Pages PPTX downloads exist")
        if not source.exists() or not staged.exists():
            continue
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        check(digest == hashlib.sha256(staged.read_bytes()).hexdigest(), f"{lang} Pages PPTX matches the canonical file")
        check(digest == entries.get(lang, {}).get("sha256"), f"{lang} PPTX matches its provenance manifest")
        with ZipFile(source) as package:
            check(package.testzip() is None, f"{lang} PPTX ZIP integrity")
            names = package.namelist()
            slides = [name for name in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)]
            check(len(slides) == 31, f"{lang} PPTX has 31 slides")
            check(sum(bool(re.fullmatch(r"ppt/notesSlides/notesSlide\d+\.xml", name)) for name in names) == 31,
                  f"{lang} PPTX has 31 presenter-note pages")
            check(sum(bool(re.fullmatch(r"ppt/charts/chart\d+\.xml", name)) for name in names) == 2,
                  f"{lang} PPTX has two editable native charts")
            roots = [ET.fromstring(package.read(name)) for name in slides]
            check(all(root.find("p:transition/p:fade", ns) is not None for root in roots),
                  f"{lang} all 31 PPTX slides have native fade transitions")
            check(sum(len(root.findall(".//p:pic/p:nvPicPr/p:cNvPr[@name='Experiment screenshot']", ns))
                      for root in roots) == 6, f"{lang} PPTX includes six real experiment screenshots")
            if lang != "en":
                check(all(b"Microsoft YaHei" in package.read(name) for name in slides),
                      f"{lang} all PPTX slides explicitly specify Microsoft YaHei")

    for project in PROJECTS:
        for lang in LANGS:
            name = f"{project}.{lang}"
            for ext in ("mp4", "jpg", "json", "srt", "vtt"):
                path = DOCS / "media" / f"{name}.{ext}"
                check(path.exists() and path.stat().st_size > 0, f"{name}.{ext} exists and is nonempty")
            video = DOCS / "media" / f"{name}.mp4"
            metadata_file = DOCS / "media" / f"{name}.json"
            plan_file = ROOT / "content/plans" / f"{name}.json"
            if metadata_file.exists() and plan_file.exists():
                metadata = json.loads(metadata_file.read_text())
                plan = json.loads(plan_file.read_text())
                digest = hashlib.sha256(json.dumps(plan, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
                check(metadata["planSha256"] == digest, f"{name} metadata matches the actual storyboard")
                check(metadata["videoSha256"] == hashlib.sha256(video.read_bytes()).hexdigest(),
                      f"{name} video hash matches metadata")
            if video.exists() and not static:
                info = json.loads(subprocess.check_output([
                    "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)
                ], text=True))
                streams = info["streams"]
                visual = next((s for s in streams if s["codec_type"] == "video"), {})
                sound = next((s for s in streams if s["codec_type"] == "audio"), {})
                check(abs(float(info["format"]["duration"]) - 30) <= .05, f"{name} is exactly 30 seconds")
                check((visual.get("width"), visual.get("height")) == (540, 960), f"{name} is 9:16 at 540x960")
                check(visual.get("codec_name") == "h264" and sound.get("codec_name") == "aac", f"{name} has H.264 and AAC")
                check(visual.get("r_frame_rate") == "24/1" and int(visual.get("nb_frames", 0)) == 720,
                      f"{name} contains exactly 720 frames at 24fps")
                volume = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vn",
                                         "-af", "volumedetect", "-f", "null", "-"],
                                        capture_output=True, text=True, check=True)
                match = re.search(r"mean_volume:\s*(-?[\d.]+) dB", volume.stderr)
                check(match is not None and float(match.group(1)) > -40, f"{name} has measurable non-silent audio")
            subtitle = DOCS / "media" / f"{name}.vtt"
            if subtitle.exists():
                cues = subtitle.read_text()
                check(cues.startswith("WEBVTT") and cues.count(" --> ") == 6
                      and "00:00:30.000" in cues, f"{name} has six VTT cues ending at 30 seconds")

    with ZipFile(DOCS / "assets/video-studio.zip") as bundle:
        for file in ("extension.mjs", "server.mjs", "workflow.mjs", "index.html"):
            path = f"video-studio/{file}"
            check(bundle.read(path) == (ROOT / ".github/extensions" / path).read_bytes(),
                  f"Lab 5 download matches {path}")
    for lang in LANGS:
        copy = json.loads((ROOT / f"content/{lang}.json").read_text())
        request = copy["labs"][1]["prompt"]
        for number, prompt in ((2, request), (3, f"{copy['comparison']['prefix']} {request}")):
            check(f">{prompt}\n</code>" in (DOCS / lang / f"lab-{number:02}.html").read_text(),
                  f"{lang} lab {number} uses the comparison request")
        for index in range(1, 6):
            check((DOCS / lang / f"lab-{index:02}.html").exists(), f"{lang} lab {index} is published")
            shot = DOCS / "assets/screenshots" / f"lab-{index:02}.{lang}.png"
            check(shot.exists() and shot.stat().st_size > 1000, f"{lang} lab {index} has a real screenshot")
        deck = DOCS / "slides" / f"moonshot.{lang}.html"
        parser = Links()
        if deck.exists():
            parser.feed(deck.read_text())
        check(parser.slides >= 20, f"{lang} teaching deck contains at least 20 pages")

    html_paths = list(DOCS.rglob("*.html"))
    for path in html_paths:
        parser = Links()
        parser.feed(path.read_text())
        for url in parser.urls:
            parts = urlsplit(url)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            local = (path.parent / unquote(parts.path)).resolve()
            check(local.is_relative_to(DOCS.resolve()) and local.exists(),
                  f"Local link resolves: {path.relative_to(DOCS)} → {url}")
    for lang, filename in (("en","README.md"),("zh-CN","README.zh-CN.md"),("zh-TW","README.zh-TW.md")):
        for number, path in ((3, "03-science-engine/produce-video"), (4, "04-cinematic-mission/reference-style")):
            folder, name = path.split("/")
            lab = ROOT / "labs" / folder
            prompt = (lab / f"prompt.{lang}.txt").read_text()
            guide = (lab / filename).read_text()
            check(prompt.endswith((ROOT / "content/skills" / f"{name}.md").read_text()) and f"```text\n{prompt}```" in guide,
                  f"{lang} lab {number} includes the complete {name} skill")
        check((ROOT / filename).exists(), f"{lang} root README exists")
        for folder in (ROOT / "labs").iterdir():
            if folder.is_dir():
                check((folder / filename).exists(), f"{lang} guide exists in {folder.name}")
    check((ROOT / "README.md").read_text() == (ROOT / "README.en.md").read_text(),
          "GitHub README defaults to English and its alias matches")
    check('<html lang="en">' in (DOCS / "index.html").read_text()
          and '0;url=en/' in (DOCS / "index.html").read_text(), "Pages root defaults to English")
    for folder in (ROOT / "labs").iterdir():
        if folder.is_dir():
            check((folder / "README.md").read_text() == (folder / "README.en.md").read_text(),
                  f"Default guide in {folder.name} is English")
    minutes = json.loads((ROOT / "content/workshop.json").read_text())["minutes"]
    check(len(minutes) == 5 and sum(minutes) == 60, "Five documented timeboxes sum to sixty minutes")
    report["passed"] = not failures
    report["failures"] = failures
    evidence = DOCS / "evidence"
    evidence.mkdir(exist_ok=True)
    (evidence / "verification.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(report['checks'])} checks, {len(failures)} failures.")
    for failure in failures[:30]:
        print(f"FAIL: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--static", action="store_true", help="Skip ffprobe/audio checks in Pages CI")
    args = parser.parse_args()
    raise SystemExit(verify(args.static))
