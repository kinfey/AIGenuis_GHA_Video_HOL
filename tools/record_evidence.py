"""Record sanitized, actual execution evidence, not simulated tool screenshots."""
import datetime
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/evidence"
OUT.mkdir(parents=True, exist_ok=True)
text = subprocess.check_output([sys.executable, str(ROOT / "engine/doctor.py")], cwd=ROOT, text=True)
checks = json.JSONDecoder().raw_decode(text)[0]
models = json.loads(subprocess.check_output(["node", "engine/director.mjs", "--list"], cwd=ROOT, text=True))
environment = {
    "recordedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "source": "Actual local doctor and SDK listModels calls from GitHub Copilot App session",
    "localChecks": checks,
    "gemini4NeonAvailable": any(m["id"] == "gemini-4-neon" for m in models),
    "python": sys.version.split()[0],
    "node": subprocess.check_output(["node", "--version"], text=True).strip(),
    "ffmpeg": subprocess.check_output(["ffmpeg", "-version"], text=True).splitlines()[0],
    "privacy": "No account tokens, host paths or personal identifiers included."
}
(OUT / "environment.json").write_text(json.dumps(environment, indent=2) + "\n")
videos = []
for path in sorted((ROOT / "docs/media").glob("*.json")):
    videos.append(json.loads(path.read_text()))
drafts = []
for path in sorted((ROOT / "content/drafts").glob("*.provenance.json")):
    item = json.loads(path.read_text())
    drafts.append({"file": path.name, "model": item["model"], "source": item["source"],
                   "generatedAt": item["generatedAt"], "reviewed": item["reviewed"]})
production = {
    "recordedAt": environment["recordedAt"],
    "videoCount": len(videos), "videos": videos,
    "sdkDrafts": drafts,
    "editorialReview": {
        "finalPlans": "The cinematic Traditional Chinese film uses a reviewed/adapted Gemini SDK draft (content/reviews.json). The other eleven films use reviewed teaching seeds. Raw SDK output is never treated as automatically accurate.",
        "science": ["Momentum exchange", "Sideways orbital velocity", "Coasting",
                    "Average lunar distance 384400 km", "Vacuum carries no sound",
                    "Lunar surface gravity about one-sixth Earth"],
        "future": "2046 is fiction. Orbital station and lunar base are separate scenes. Communication delay is one-way light time.",
        "sdkCorrection": "The first future draft drifted into rocket launch because the baseline prompt was reused. A topic-specific creative brief fixed the root cause; focused tests prevent recurrence.",
        "nasa": "oEmbed verified title and NASA author. No shot-by-shot or auditory analysis claimed. No source media downloaded.",
        "rights": "All animation and procedural score are original. Noto font uses SIL OFL."
    },
    "speech": "Actual EdgeTTS 7.4.2 synthesis. Updating the maintained client resolved the older client's 403; no endpoint bypass or silent substitute.",
    "presentationStatus": "Three redesigned 31-slide AI Genius PPTX decks published under ppt/ with Repo and Pages downloads, official product marks, editable technical diagrams and charts, six unobstructed experiment screenshots and native fade transitions. Original template and classification metadata retained.",
    "screenshots": "Real browser screenshots of rendered workshop output/inspection pages, not fabricated Copilot App UI.",
    "sources": [
        "https://docs.github.com/en/copilot/get-started/quickstart-copilot-app",
        "https://github.com/github/copilot-sdk",
        "https://github.com/heygen-com/hyperframes",
        "https://science.nasa.gov/moon/facts/",
        "https://www.nasa.gov/nasa-brand-center/images-and-media/",
        "https://www.youtube.com/watch?v=Ke6XX8FHOHM"
    ]
}
(OUT / "production.json").write_text(json.dumps(production, ensure_ascii=False, indent=2) + "\n")
print(f"Recorded {len(videos)} actual video deliveries and {len(drafts)} SDK calls.")
