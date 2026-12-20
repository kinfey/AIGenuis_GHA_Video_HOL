"""Static, base-path-safe GitHub Pages site. No framework or CDN required."""
import html
import json
import re
import shutil
from zipfile import ZipFile, ZipInfo
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DATA = json.loads((ROOT / "content/workshop.json").read_text())
LANGS = DATA["languages"]
FILES = {"en": "README.md", "zh-CN": "README.zh-CN.md", "zh-TW": "README.zh-TW.md"}
REPO = "https://github.com/kinfey/AIGenuis_GHA_Video_HOL"
LABELS = {
 "en": {
  "skip":"Skip to content", "nav":["The missions","Screening room","Resources"], "eyebrow":"A HANDS-ON MISSION / GITHUB COPILOT APP",
  "start":"Start the mission", "watch":"Watch the films", "stats":["minutes, five missions","hands-on stations","languages, one story","seconds per film"],
  "mission":"Your five labs", "missiontext":"Create one worktree from production-engine in Lab 1. Keep it for all five labs.",
  "team":"Your role in production", "teamtext":"You choose the facts, approve the script and check the finished video.",
  "teamcards":[("PRODUCER","Turn a brief into a plan","Define an audience, set a timebox, choose deliverables and review permissions."),
               ("SCIENCE EDITOR","Make wonder trustworthy","Verify facts, identify compressed time, and separate a lunar flyby from a landing."),
               ("STORYTELLER","Find a human point of view","Write a hook, shape six shots, and imagine everyday life in 2046."),
               ("MOTION DESIGNER","Build editable moving scenes","Describe motion and inspect real frames. Keep animation deterministic."),
               ("VOICE PRODUCER","Let the story travel","Localize captions and synthetic narration without changing the science."),
               ("QUALITY ENGINEER","Deliver evidence, not promises","Inspect codecs, timing, audio, rights and provenance before publishing.")],
  "pipeline":["Workspace","Storyboards","Orchestration","Frames","Narration","Delivery"],
  "screening":"Pre-rendered examples", "screeningtext":"Choose a language to compare these examples with the cuts you made in the App.",
  "language":"Film language", "films":["First launch","Science aboard","Cinematic mission","Life in 2046"],
  "notice":"These are original illustrated programmatic animations, not native text-to-video outputs. Each is 30 seconds, 9:16, with synthetic narration and captions.",
  "reference":"Inspired by exploration.<br>Grounded in honesty.",
  "reftext":"NASA's Artemis II animation is our linked discussion reference. Artemis II flies around the Moon; our landing is fictional. We do not claim a shot-by-shot or musical analysis we could not perform.",
  "refitems":[("REFERENCE","NASA / Artemis II to the Moon: Launch to Splashdown"),("OUR ART DIRECTION","Mission chapters, a cool HUD, quiet coasting, and room at arrival."),("OUR SOUND","Original procedural ambient score. No extracted soundtrack."),("OUR BOUNDARY","No NASA insignia, copied footage or implied endorsement.")],
  "refbutton":"Open NASA reference", "resources":"Take the studio with you", "restext":"Step-by-step guides, editable storyboards, teaching-slide sources and production evidence.",
  "guides":"Five lab guides", "source":"Earlier workshop slides", "evidence":"Example video details", "view":"Open",
  "progress":"Your mission log", "reset":"Reset local progress", "privacy":"Progress is saved only in this browser.",
  "footer":"Independent educational workshop. Not affiliated with or endorsed by NASA. Model availability and App controls may vary. All visuals are illustrations; time and geometry are simplified.",
  "complete":"Mark mission complete", "back":"Mission overview", "inspector":"Production inspection", "capture":"REAL OUTPUT / NOT COPILOT APP UI", "storyboard":"Reviewed storyboard", "metadata":"Actual delivery metadata", "doctor":"Recorded environment check",
  "studiointro":"A real inspection view built by this workshop. Use it to compare output, timings and provenance.",
 },
 "zh-TW": {
  "skip":"跳至主要內容", "nav":["五站任務","作品放映室","課程資源"],"eyebrow":"一場動手做的太空任務 / GITHUB COPILOT APP",
  "start":"開始你的任務", "watch":"先看成品", "stats":["分鐘完成五站","動手實驗","語言，同一個故事","秒直式短片"],
  "mission":"五個實作", "missiontext":"在實作 1 從 production-engine 建立工作樹。五個實作都使用這個工作樹。",
  "team":"製作時的分工", "teamtext":"你負責挑選資料、核准腳本和檢查成品。",
  "teamcards":[("製片","把需求變成製作計畫","定義觀眾、時限與交付物，審核工具的操作權限。"),("科學編輯","讓驚奇有可信的根據","查證知識、標記時間壓縮，分清繞月與登月。"),("編劇","找到人的視角","設計開場與六個鏡頭，想像 2046 的太空日常。"),("動態設計師","做出能繼續修改的畫面","描述運動、檢查真實畫格，保留確定性的時間軸。"),("配音製作","讓故事跨越語言","翻譯字幕與合成旁白，不改變科學含義。"),("品質工程師","交付證據，不是成功宣言","核對編碼、時長、聲音、授權及素材來源。")],
  "pipeline":["人的工作台","分鏡編輯","模型編排","動態畫面","合成旁白","編碼與混音"],
  "screening":"預先算繪的範例", "screeningtext":"選擇語言，將範例與你在 App 中製作的影片做比較。",
  "language":"影片語言", "films":["第一次發射","讓科學上船","電影感任務","2046 太空生活"],
  "notice":"影片是本實驗原創的插畫式程式動畫，不是原生文生影片。每支 30 秒、9:16，包含合成旁白與字幕。",
  "reference":"因探索而啟發，<br>以誠實為底線。",
  "reftext":"NASA 的 Artemis II 任務動畫是連結參考。Artemis II 繞月而不登月，本實驗的登月是假想情節。不把未完成的逐鏡或聽覺分析當成已完成。",
  "refitems":[("參考","NASA / Artemis II to the Moon: Launch to Splashdown"),("我們的美術方向","任務章節、冷色 HUD、寧靜滑行、抵達後留白。"),("我們的聲音","原創程序合成氛圍配樂，不擷取原片音軌。"),("我們的界線","不用 NASA 標誌、不複製原片、不暗示官方背書。")],
  "refbutton":"開啟 NASA 參考片", "resources":"把整間工作室帶走", "restext":"逐步教材、可編輯分鏡、簡報講義與真實製作證據。",
  "guides":"五個實作指南", "source":"舊版工作坊簡報", "evidence":"範例影片詳細資料", "view":"開啟",
  "progress":"你的任務紀錄", "reset":"清除本機進度", "privacy":"進度只存在此瀏覽器。",
  "footer":"獨立教育工作坊，與 NASA 無隸屬或背書關係。模型供應與 App 介面依帳號、版本而異。畫面均為插畫示意，時間與幾何皆經簡化。",
  "complete":"標記本關完成", "back":"任務總覽", "inspector":"製作檢查台", "capture":"真實產物 / 非 COPILOT APP 介面", "storyboard":"已審核分鏡", "metadata":"實際交付資料", "doctor":"已執行的環境檢查",
  "studiointro":"這是本工作坊建立的真實檢查頁，可對照影片、時序與製作來源。",
 },
 "zh-CN": {
  "skip":"跳到主要内容", "nav":["五站任务","作品放映室","课程资源"],"eyebrow":"一场动手做的太空任务 / GITHUB COPILOT APP",
  "start":"开始你的任务", "watch":"先看成品", "stats":["分钟完成五站","动手实验","语言，同一个故事","秒竖屏短片"],
  "mission":"五个实验", "missiontext":"在实验 1 从 production-engine 创建工作树。五个实验都使用这个工作树。",
  "team":"制作时的分工", "teamtext":"你负责挑选资料、批准脚本和检查成片。",
  "teamcards":[("制片","把需求变成制作计划","定义观众、时限、交付物，审核工具操作权限。"),("科学编辑","让惊奇有可信的根据","查证知识、标记时间压缩，分清绕月与登月。"),("编剧","找到人的视角","设计开场与六个镜头，想象 2046 太空日常。"),("动效设计师","做能继续修改的画面","描述运动、检查真实画帧，保留确定性时间轴。"),("配音制作","让故事跨越语言","翻译字幕与合成旁白，不改变科学含义。"),("质量工程师","交付证据而非成功宣言","核对编码、时长、声音、许可与素材来源。")],
  "pipeline":["人的工作台","分镜编辑","模型编排","动画画面","合成旁白","编码与混音"],
  "screening":"预渲染示例", "screeningtext":"选择语言，将示例与你在 App 中制作的视频进行比较。",
  "language":"视频语言", "films":["第一次发射","让科学上船","电影感任务","2046 太空生活"],
  "notice":"影片是本实验原创插画式程序动画，不是原生文生视频。每支 30 秒、9:16，包含合成旁白与字幕。",
  "reference":"因探索而启发，<br>以诚实为底线。",
  "reftext":"NASA 的 Artemis II 动画是链接参考。Artemis II 绕月不登月，本实验登月为虚构。不把未完成的逐镜或听觉分析说成已完成。",
  "refitems":[("参考","NASA / Artemis II to the Moon: Launch to Splashdown"),("我们的美术方向","任务章节、冷色 HUD、安静滑行、抵达后留白。"),("我们的声音","原创程序合成氛围配乐，不提取原片音轨。"),("我们的边界","不用 NASA 标志、不复制原片、不暗示官方背书。")],
  "refbutton":"打开 NASA 参考片", "resources":"把整间工作室带走", "restext":"逐步教材、可编辑分镜、课件讲义与真实制作证据。",
  "guides":"五个实验指南", "source":"旧版工作坊幻灯片", "evidence":"示例视频详情", "view":"打开",
  "progress":"你的任务记录", "reset":"清除本机进度", "privacy":"进度只存在此浏览器。",
  "footer":"独立教育工作坊，与 NASA 无隶属或背书关系。模型供应和 App 界面因账号与版本而异。画面为插画示意，时间与几何经过简化。",
  "complete":"标记本关完成", "back":"任务总览", "inspector":"制作检查台", "capture":"真实产物 / 非 COPILOT APP 界面", "storyboard":"已审核分镜", "metadata":"实际交付数据", "doctor":"已执行的环境检查",
  "studiointro":"这是工作坊建立的真实检查页，用于对照影片、时序与制作来源。",
 }
}


def esc(text):
    return html.escape(str(text), quote=True)


def language_nav(lang, page):
    return '<div class="language" aria-label="Language">' + "".join(
        f'<a href="../{key}/{page}" lang="{key}" {"""aria-current="page" """ if key == lang else ""}>{name}</a>'
        for key, name in (("en","EN"),("zh-CN","简"),("zh-TW","繁"))) + "</div>"


def shell(lang, title, body, page="index.html"):
    l = LABELS[lang]
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(LANGS[lang]['tagline'])}">
<meta name="theme-color" content="#070b10"><title>{esc(title)} · MOONSHOT</title>
<link rel="icon" href="../assets/moon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/site.css"><script defer src="../assets/site.js"></script>
</head><body><a class="skip" href="#main">{l['skip']}</a>
<header class="nav"><div class="wrap"><a class="brand" href="index.html" aria-label="Moonshot home">
<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="13" fill="none" stroke="#e9eee5"/>
<ellipse cx="20" cy="20" rx="23" ry="7" transform="rotate(-35 20 20)" fill="none" stroke="#e8815c"/>
<circle cx="20" cy="20" r="3" fill="#9edfd0"/></svg>MOONSHOT<span style="color:#6b7f91">/ LAB</span></a>
<nav class="navlinks" aria-label="Main"><a href="index.html#missions">{l['nav'][0]}</a><a href="index.html#screening">{l['nav'][1]}</a>
<a href="index.html#resources">{l['nav'][2]}</a>{language_nav(lang,page)}</nav></div></header>
{body}
<footer class="site-footer"><div class="wrap footer-row"><p>{l['footer']}</p><a class="mono" href="{REPO}">GITHUB ↗</a></div></footer>
</body></html>"""


def film_card(project, index, lang):
    l = LABELS[lang]
    return f"""<article class="film-card" data-project="{project}">
<video controls playsinline preload="none" poster="../media/{project}.{lang}.jpg" aria-label="{esc(l['films'][index])}">
<source src="../media/{project}.{lang}.mp4" type="video/mp4">
<track kind="captions" src="../media/{project}.{lang}.vtt" srclang="{lang}" label="{LANGS[lang]['name']}">
</video><h3>{l['films'][index]}</h3><div class="metadata">0{index+1} / 00:30 / 9:16 / 24 FPS</div>
<div class="downloads"><a data-extension="mp4" href="../media/{project}.{lang}.mp4" download>MP4 ↓</a>
<a data-extension="srt" href="../media/{project}.{lang}.srt" download>SRT ↓</a>
<a data-extension="json" href="../media/{project}.{lang}.json">INFO ↗</a></div></article>"""


def homepage(lang):
    c, l = LANGS[lang], LABELS[lang]
    missions = "".join(f"""<a class="mission" href="lab-{i+1:02}.html">
<span class="number">0{i+1}</span><div><h3>{esc(c['titles'][i])}</h3><span class="role">{esc(c['roles'][i])}</span></div>
<p>{esc(c['labs'][i]['objective'])}</p><span class="time">{DATA['minutes'][i]} MIN</span><span class="round">↗</span></a>"""
                       for i in range(5))
    teams = "".join(f'<article class="team-card"><span class="tag">{esc(tag)}</span><h3>{esc(title)}</h3><p>{esc(text)}</p></article>'
                    for tag, title, text in l["teamcards"])
    stages = "".join(f'<div>{name}<span>{sub}</span></div>' for name, sub in zip(
        ("Copilot App", "director.mjs", "Copilot SDK", "Hyperframes", "EdgeTTS", "FFmpeg"), l["pipeline"]))
    films = "".join(film_card(p, i, lang) for i, p in enumerate(DATA["projects"][1:]))
    ref = "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in l["refitems"])
    options = "".join(f'<option value="{key}" {"selected" if key == lang else ""}>{value["name"]}</option>'
                      for key, value in LANGS.items())
    stats = "".join(f'<div class="stat"><strong>{value}</strong><span>{esc(label)}</span></div>'
                    for value, label in zip(("60","05","03","30"),l["stats"]))
    pptx_links = "".join(
        f'<a class="pptx-link" href="../ppt/moonshot.{key}.pptx" download="moonshot.{key}.pptx">'
        f'<span>{LANGS[key]["name"]}</span><span>PPTX ↓</span></a>' for key in FILES
        if (ROOT / f"ppt/moonshot.{key}.pptx").exists())
    return shell(lang, c["title"], f"""<main id="main"><div class="wrap">
<section class="hero"><div class="hero-copy"><div class="eyebrow"><span class="dot"></span>{l['eyebrow']}</div>
<h1 class="display">MOONSHOT.</h1><h2>{esc(c['tagline'])}</h2><p>{esc(c['intro'])}</p>
<div class="cta-row"><a class="button primary" href="lab-01.html">{l['start']}<span class="arrow">↗</span></a>
<a class="button" href="#screening">{l['watch']}<span class="arrow">▷</span></a></div></div>
<div class="hero-art"><img src="../assets/moon.svg" alt="" width="720" height="720"></div>
<span class="hero-caption">EST. 2026 &nbsp; / &nbsp; DESTINATION: POSSIBILITY</span></section>
<div class="stats">{stats}</div>
<section class="block" id="missions"><div class="section-head"><div><span class="section-index">01 / FLIGHT PLAN</span><h2>{l['mission']}</h2></div><p>{l['missiontext']}</p></div>
<div class="mission-list">{missions}</div><div class="progress-box"><span>{l['progress']} · <span id="progress-count" aria-live="polite">0 / 5</span></span><span>{l['privacy']}</span><button id="reset-progress">{l['reset']}</button></div></section>
<section class="block" id="team"><div class="section-head"><div><span class="section-index">02 / MEET YOUR CREW</span><h2>{l['team']}</h2></div><p>{l['teamtext']}</p></div>
<div class="team-grid">{teams}</div><div class="pipeline">{stages}</div></section>
<section class="block" id="screening"><div class="section-head"><div><span class="section-index">03 / NOW PLAYING</span><h2>{l['screening']}</h2></div><p>{l['screeningtext']}</p></div>
<div class="screening-tools"><label for="film-language">{l['language']}</label><select id="film-language">{options}</select><span class="mono">H.264 / AAC / CAPTIONS</span></div><br>
<div class="film-grid">{films}</div><div class="callout">{l['notice']}</div></section>
<section class="block"><div class="reference"><div><span class="section-index">04 / REFERENCE ≠ REPLICATION</span><h3>{l['reference']}</h3><p>{l['reftext']}</p>
<a class="button" href="https://www.youtube.com/watch?v=Ke6XX8FHOHM" target="_blank" rel="noopener noreferrer">{l['refbutton']} ↗</a></div><dl>{ref}</dl></div></section>
<section class="block" id="resources"><div class="section-head"><div><span class="section-index">05 / MISSION ASSETS</span><h2>{l['resources']}</h2></div><p>{l['restext']}</p></div>
<div class="download-grid"><article class="download-card"><h3>{l['guides']}</h3><a href="lab-01.html">{l['view']} ↗</a> · <a href="{REPO}/blob/main/{FILES[lang]}">README ↗</a></article>
<article class="download-card"><h3>{l['source']}</h3><div class="pptx-downloads">{pptx_links}</div>
<a href="../slides/moonshot.{lang}.html">31 SLIDES ↗</a> · <a href="../slides/moonshot.{lang}.md">MARKDOWN ↓</a></article>
<article class="download-card"><h3>{l['evidence']}</h3><a href="studio-03.html">{l['view']} ↗</a> · <a href="../evidence/production.json">JSON ↓</a></article></div></section>
</div></main>""")


def localized_lesson(lang, index):
    c, l = LANGS[lang], LABELS[lang]
    source = (ROOT / "labs" / DATA["folders"][index] / FILES[lang]).read_text()
    for i, folder in enumerate(DATA["folders"]):
        for key, name in FILES.items():
            source = source.replace(f"../{folder}/{name}", f"../{key}/lab-{i+1:02}.html")
    for key, name in FILES.items():
        source = source.replace(f"../../{name}", "../" + key + "/index.html")
        source = source.replace(f"]({name})", f"](../{key}/lab-{index+1:02}.html)")
    source = source.replace("../../docs/", "../").replace("../../content/plans/", "../data/plans/")
    body = markdown.markdown(source, extensions=["fenced_code", "tables", "sane_lists"])
    side = "".join(f'<a href="lab-{i+1:02}.html" {"aria-current=page" if i == index else ""}>0{i+1} / {esc(title)}</a>'
                   for i, title in enumerate(c["titles"]))
    return shell(lang, c["titles"][index], f"""<main id="main" class="wrap lesson-grid">
<aside class="lesson-sidebar"><div class="tag">MISSION LOG / 60 MIN</div><a href="index.html">{l['back']} ↗</a>{side}</aside>
<article class="prose">{body}<button class="complete-button" data-complete="{index+1:02}" aria-pressed="false">{l['complete']}</button>
<p id="progress-count" aria-live="polite"></p></article></main>""", f"lab-{index+1:02}.html")


def studio(lang, index):
    c, l = LANGS[lang], LABELS[lang]
    project = DATA["projects"][index]
    if project:
        plan = json.loads((ROOT / f"content/plans/{project}.{lang}.json").read_text())
        metadata_path = DOCS / f"media/{project}.{lang}.json"
        metadata = json.loads(metadata_path.read_text()) if metadata_path.exists() else {"status":"not rendered"}
        rows = "".join(f"<tr><td>{i*5:02}–{(i+1)*5:02}s</td><td>{esc(scene['title'])}</td><td>{esc(scene['narration'])}</td></tr>"
                       for i, scene in enumerate(plan["scenes"]))
        left = f'<video controls playsinline preload="metadata" poster="../media/{project}.{lang}.jpg" src="../media/{project}.{lang}.mp4"></video>'
        right = f"""<h2>{l['storyboard']}</h2><table><thead><tr><th>TIME</th><th>SHOT</th><th>VOICE</th></tr></thead><tbody>{rows}</tbody></table>
<h2 style="margin-top:24px">{l['metadata']}</h2><pre>{esc(json.dumps(metadata,ensure_ascii=False,indent=2))}</pre>"""
    else:
        path = DOCS / "evidence/environment.json"
        env = json.loads(path.read_text()) if path.exists() else {"status":"pending"}
        left = '<img src="../assets/moon.svg" alt="Original lunar illustration">'
        right = f'<h2>{l["doctor"]}</h2><pre>{esc(json.dumps(env,ensure_ascii=False,indent=2))}</pre><p class="studio-notice">App → Gemini → Copilot SDK → Hyperframes → EdgeTTS → FFmpeg</p>'
    return shell(lang, l["inspector"], f"""<main id="main" class="wrap studio"><div class="studio-heading"><div><span class="label">{l['capture']}</span>
<h1>0{index+1} / {esc(c['titles'][index])}</h1></div><a class="button" href="lab-{index+1:02}.html">{l['view']} LAB ↗</a></div>
<p class="studio-notice">{l['studiointro']}</p><div class="studio-grid">{left}<section class="inspect-panel">{right}</section></div></main>""",
                  f"studio-{index+1:02}.html")


def main():
    assets = DOCS / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    extension = ROOT / ".github/extensions/video-studio"
    with ZipFile(assets / "video-studio.zip", "w") as archive:
        for name in ("extension.mjs", "server.mjs", "workflow.mjs", "index.html"):
            archive.writestr(ZipInfo(f"video-studio/{name}"), (extension / name).read_bytes())
    shutil.copy(ROOT / "engine/assets/NotoSansCJKsc-Regular.otf", assets)
    shutil.copy(ROOT / "engine/assets/OFL.txt", assets / "OFL.txt")
    presentations = DOCS / "ppt"
    presentations.mkdir(exist_ok=True)
    for path in (ROOT / "ppt").glob("moonshot.*.pptx"):
        shutil.copy2(path, presentations / path.name)
    for kind in ("plans", "drafts"):
        target = DOCS / "data" / kind
        target.mkdir(parents=True, exist_ok=True)
        for path in (ROOT / "content" / kind).glob("*.json"):
            shutil.copy(path, target)
    for lang in LANGS:
        folder = DOCS / lang
        folder.mkdir(exist_ok=True)
        (folder / "index.html").write_text(homepage(lang))
        for index in range(5):
            (folder / f"lab-{index+1:02}.html").write_text(localized_lesson(lang,index))
            (folder / f"studio-{index+1:02}.html").write_text(studio(lang,index))
    (DOCS / "index.html").write_text("""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url=en/"><title>MOONSHOT / Video production workshop</title><body style="background:#070b10;color:#fff;font:20px sans-serif;padding:30px"><h1>MOONSHOT.</h1><p>Opening the English workshop…</p><a style="color:#9edfd0" href="en/">English</a> · <a style="color:#9edfd0" href="zh-CN/">简体中文</a> · <a style="color:#9edfd0" href="zh-TW/">繁體中文</a></body></html>""")
    (DOCS / ".nojekyll").touch()
    print("Built three homepages, fifteen lab guides and fifteen inspection pages.")


if __name__ == "__main__":
    main()
