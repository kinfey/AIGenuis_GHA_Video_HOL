"""Build the repository guides and Pages data from localized participant copy."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = ["01-environment-check", "02-first-launch", "03-science-engine", "04-cinematic-mission", "05-space-life-2046"]
MINUTES = [10, 8, 20, 12, 10]
PROJECTS = [None, "baseline", "science", "cinematic", "future"]
FILES = {"en": "README.md", "zh-CN": "README.zh-CN.md", "zh-TW": "README.zh-TW.md"}
COPY = {lang: json.loads((ROOT / f"content/{lang}.json").read_text(encoding="utf-8")) for lang in FILES}
LANGUAGES = " · ".join(f"[{COPY[key]['name']}]({name})" for key, name in FILES.items())
CANVAS = {"en": "Enter this in Video Studio", "zh-CN": "在 Video Studio 中输入", "zh-TW": "在 Video Studio 中輸入"}
SKILLS = {2: "produce-video", 3: "reference-style"}


def prompt_for(c, i):
    prompt = c["labs"][i]["prompt"]
    if i not in SKILLS:
        return prompt
    skill = ROOT / "content/skills" / f"{SKILLS[i]}.md"
    return f"{prompt}\n\n{skill.read_text(encoding='utf-8').rstrip()}"


def save(folder, lang, body):
    (folder / FILES[lang]).write_text(body, encoding="utf-8")
    if lang == "en":
        (folder / "README.en.md").write_text(body, encoding="utf-8")


def overview(lang, c):
    rows = "\n".join(f"| {i+1:02} | [{c['titles'][i]}](labs/{folder}/{FILES[lang]}) | {MINUTES[i]} | {c['roles'][i]} |"
                     for i, folder in enumerate(FOLDERS))
    examples = "\n".join(f"| {p} | " + " | ".join(f"[MP4](docs/media/{p}.{key}.mp4)" for key in FILES) + " |"
                         for p in PROJECTS[1:])
    return f"""# {c['title']}

{LANGUAGES}

**{c['tagline']}**

{c['intro']}

{c['setup']}

| # | Lab | {c['time']} | {c['check']} |
|---|---|---|---|
{rows}

{c['overview']}

## {c['outputs']}

[{c['browse']}](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/{lang}/#screening)

| MP4 | English | 简体中文 | 繁體中文 |
|---|---|---|---|
{examples}

## License

Original code, teaching text, illustrations and procedural score: [MIT](LICENSE).
Noto subset: SIL OFL, see [OFL.txt](engine/assets/OFL.txt). Dependencies retain their own licenses.
NASA and GitHub names identify referenced products/agencies; no endorsement is implied.
Official product marks retain their owners' rights; see [product-mark sources](docs/assets/brands/SOURCES.md).
"""


def lesson(lang, c, i):
    lab = c["labs"][i]
    project = PROJECTS[i]
    output = ""
    if project:
        media = f"../../docs/media/{project}.{lang}"
        output = f"""
## {c['outputs']}

[MP4]({media}.mp4) · [SRT]({media}.srt) · [VTT]({media}.vtt) · [JSON]({media}.json) · [Storyboard](../../content/plans/{project}.{lang}.json)

<video controls playsinline preload="none" width="270" poster="{media}.jpg" src="{media}.mp4"></video>
"""
        if project == "cinematic":
            output += "\n[Original score / 原创配乐 / 原創配樂](../../docs/media/original-score.wav)\n"
    home = f"[{c['home']}](../../{FILES[lang]})"
    following = f"[{c['next']}](../{FOLDERS[i+1]}/{FILES[lang]})" if i < 4 else home
    checks = "\n".join(f"- [ ] {check}" for check in lab["checks"])
    body = lab["body"]
    if i == 2:
        comparison = c["comparison"]
        request = f"{comparison['prefix']} {c['labs'][1]['prompt']}"
        table = "\n".join(f"| {row} | | |" for row in comparison["rows"])
        body = f"""## {lab['try']}

{comparison['review']}

```text
{request}
```

{comparison['measure']}

| {comparison['header']} | {comparison['plain']} | `produce-video` |
|---|---|---|
{table}

## {comparison['reuse']}

{body}"""
    return f"""# {i+1:02} · {c['titles'][i]}

{LANGUAGES} · {home}

**{MINUTES[i]} {c['time']} · {lab['objective']}**

{lab['before']}

## {CANVAS[lang] if i == 4 else c['prompt']}

```text
{prompt_for(c, i)}
```

{body}

## {c['check']}

{checks}

## {c['trouble']}

{lab['troubles']}
{output}
---

{following}
"""


def main():
    data = dict(languages=COPY, defaultLanguage="en", folders=FOLDERS, minutes=MINUTES, projects=PROJECTS)
    (ROOT / "content/workshop.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for lang, c in COPY.items():
        save(ROOT, lang, overview(lang, c))
        for i, folder in enumerate(FOLDERS):
            directory = ROOT / "labs" / folder
            directory.mkdir(parents=True, exist_ok=True)
            save(directory, lang, lesson(lang, c, i))
            (directory / f"prompt.{lang}.txt").write_text(prompt_for(c, i) + "\n", encoding="utf-8")
    for i, folder in enumerate(FOLDERS):
        (ROOT / "labs" / folder / "deliverables.json").write_text(json.dumps({
            "lab": i + 1, "minutes": MINUTES[i], "project": PROJECTS[i],
            "languages": list(FILES), "mediaDirectory": "../../docs/media/",
            "evidence": "../../docs/evidence/production.json",
            "note": "Pre-rendered examples only. Participant output stays under work/."
        }, indent=2) + "\n")


if __name__ == "__main__":
    main()
