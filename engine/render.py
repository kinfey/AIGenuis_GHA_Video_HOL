"""EdgeTTS -> deterministic Hyperframes frames -> FFmpeg final delivery."""
import argparse
import asyncio
import hashlib
import html
import json
import math
import shutil
import struct
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("zh-CN", "zh-TW", "en")
PROJECTS = ("baseline", "science", "cinematic", "future")
VOICES = {"zh-CN": "zh-CN-XiaoxiaoNeural", "zh-TW": "zh-TW-HsiaoChenNeural", "en": "en-US-AriaNeural"}


def run(command):
    subprocess.run([str(x) for x in command], check=True)


def probe(path):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)
    ], text=True))


def validate_plan(plan):
    if plan.get("project") not in PROJECTS or plan.get("lang") not in LANGS:
        raise ValueError("Invalid project/language")
    scenes = plan.get("scenes", [])
    if len(scenes) != 6:
        raise ValueError("Exactly six scenes are required")
    for scene in scenes:
        if scene.get("duration") != 5:
            raise ValueError("Every scene must be five seconds")
        for key in ("title", "narration", "caption"):
            if not isinstance(scene.get(key), str) or not scene[key].strip() or len(scene[key]) > 180:
                raise ValueError(f"Invalid {key}")
    return plan


def score(path):
    """Original 30s ambient cue. No samples or copied melody."""
    rate = 24000
    with wave.open(str(path), "wb") as out:
        out.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        audio = bytearray()
        chords = ((130.81, 164.81, 196.00), (110, 130.81, 164.81),
                  (87.31, 110, 130.81), (98, 123.47, 146.83))
        for i in range(30 * rate):
            t = i / rate
            chord = chords[min(3, int(t / 7.5))]
            pad = sum(math.sin(2 * math.pi * f * t) for f in chord) / 3
            beat = t % .625
            note = chord[int(t / .625) % 3] * 4
            arp = math.sin(2 * math.pi * note * t) * math.exp(-beat * 12)
            fade = min(1, t / 2, (30 - t) / 3)
            quiet = .28 if 10 <= t < 15 else 1
            sample = (pad * .12 + arp * .08) * fade * quiet
            audio.extend(struct.pack("<h", round(sample * 32767)))
        out.writeframes(audio)


def timestamp(seconds, vtt=False):
    ms = round(seconds * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02}{'.' if vtt else ','}{ms:03}"


async def speech(plan, folder):
    import edge_tts
    chunks = []
    for i, scene in enumerate(plan["scenes"]):
        digest = hashlib.sha256((VOICES[plan["lang"]] + scene["narration"]).encode()).hexdigest()[:16]
        raw = ROOT / "work/tts" / f"{digest}.mp3"
        raw.parent.mkdir(parents=True, exist_ok=True)
        if not raw.exists():
            temporary = raw.with_suffix(".partial.mp3")
            await edge_tts.Communicate(scene["narration"], VOICES[plan["lang"]], rate="+15%").save(str(temporary))
            if not temporary.exists() or temporary.stat().st_size == 0:
                raise RuntimeError("EdgeTTS returned empty audio; no silent substitute is used")
            temporary.replace(raw)
        duration = float(probe(raw)["format"]["duration"])
        speed = max(1, duration / 4.65)
        if speed > 1.4:
            raise ValueError(f"Scene {i + 1} is too long ({duration:.2f}s); shorten narration.")
        segment = folder / f"voice-{i}.wav"
        run(["ffmpeg", "-v", "error", "-y", "-i", raw,
             "-af", f"atempo={speed:.6f},apad,atrim=duration=5",
             "-ar", "48000", "-ac", "1", segment])
        chunks.append(segment)
    concat = folder / "voices.txt"
    concat.write_text("".join(f"file '{p.name}'\n" for p in chunks))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", concat,
         "-c:a", "pcm_s16le", folder / "voice.wav"])


def composition(plan, folder):
    assets = folder / "assets"
    assets.mkdir(exist_ok=True)
    shutil.copy(ROOT / "engine/player.js", assets / "player.js")
    shutil.copy(ROOT / "node_modules/gsap/dist/gsap.min.js", assets / "gsap.min.js")
    font = ROOT / "engine/assets/NotoSansCJKsc-Regular.otf"
    if not font.exists():
        raise FileNotFoundError("Bundled Noto font missing; restore engine/assets before rendering.")
    shutil.copy(font, assets / font.name)
    font_css = "@font-face{font-family:LabSans;src:url('assets/NotoSansCJKsc-Regular.otf')}"
    labels = {
        "en": ("ILLUSTRATED / TIME COMPRESSED", "FICTION / 2046"),
        "zh-CN": ("示意动画 / 时间压缩", "科幻想象 / 2046"),
        "zh-TW": ("示意動畫 / 時間壓縮", "科幻想像 / 2046")
    }[plan["lang"]]
    label = labels[1 if plan["project"] == "future" else 0]
    data = json.dumps(plan, ensure_ascii=False).replace("<", "\\u003c")
    markup = f"""<!doctype html><html lang="{plan['lang']}"><meta charset="utf-8">
<style>{font_css}
*{{box-sizing:border-box}}html,body{{margin:0;width:540px;height:960px;overflow:hidden;background:#030a18}}
body{{font-family:LabSans,Arial,sans-serif;color:#eef6f4}}
canvas{{position:absolute;inset:0}}.layer{{position:absolute;inset:0}}
header{{position:absolute;left:54px;right:54px;top:82px;display:flex;justify-content:space-between;font:11px monospace;letter-spacing:2px;color:#75e0cc}}
.titlebox{{position:absolute;top:132px;left:54px;right:54px}}
#phase{{font:12px monospace;color:#e5a56c;letter-spacing:3px}}
h1{{font-size:34px;line-height:1.26;letter-spacing:-1px;margin:12px 0;overflow-wrap:anywhere;max-width:432px}}
.captions{{position:absolute;left:54px;right:54px;top:672px;background:#06101cde;padding:15px 16px;border-left:2px solid #65dfc5}}
#narration{{font-size:19px;line-height:1.55;margin:0 0 8px;overflow-wrap:anywhere}}
#caption{{font-size:11px;color:#8fb2c4;line-height:1.6;margin:0;letter-spacing:.3px}}
footer{{position:absolute;left:54px;right:54px;bottom:72px;font:10px monospace;display:flex;justify-content:space-between;color:#91acbc}}
.bar{{position:absolute;bottom:54px;left:54px;right:54px;height:2px;background:#294358}}#progress{{height:100%;background:#65dfc5}}
</style><main id="mission" data-composition-id="mission" data-width="540" data-height="960" data-duration="30" data-fps="24">
<canvas width="540" height="960" aria-label="Illustrated space mission"></canvas>
<div class="clip layer" data-start="0" data-duration="30" data-track-index="0">
<header><span>MOONSHOT / {html.escape(plan['project'].upper())}</span><span id="clock"></span></header>
<div class="titlebox"><span id="phase"></span><h1 id="title"></h1></div>
<div class="captions"><p id="narration"></p><p id="caption"></p></div>
<footer><span>{label}</span><span>COPILOT VIDEO LAB</span></footer><div class="bar"><div id="progress"></div></div></div>
</main><script>window.PLAN={data};</script><script src="assets/gsap.min.js"></script>
<script src="assets/player.js"></script><script>
const tl=gsap.timeline({{paused:true}});tl.to({{}},{{duration:30}});
window.__timelines=window.__timelines||{{}};window.__timelines.mission=tl;
</script></html>"""
    (folder / "index.html").write_text(markup, encoding="utf-8")


def render(plan, prepare_only=False):
    name = f"{plan['project']}.{plan['lang']}"
    folder = ROOT / "work/compositions" / name
    folder.mkdir(parents=True, exist_ok=True)
    composition(plan, folder)
    if prepare_only:
        print(folder)
        return
    asyncio.run(speech(plan, folder))
    bgm = ROOT / "work/original-score.wav"
    if not bgm.exists():
        score(bgm)
    frames = folder / "silent.mp4"
    run([ROOT / "node_modules/.bin/hyperframes", "render", folder,
         "--output", frames, "--fps", "24", "--quality", "standard",
         "--workers", "2", "--no-best-effort", "--quiet"])
    out = ROOT / "docs/media"
    out.mkdir(parents=True, exist_ok=True)
    target = out / f"{name}.mp4"
    music = plan["project"] in ("cinematic", "future")
    if music:
        shutil.copy(bgm, out / "original-score.wav")
    inputs = ["-i", frames, "-i", folder / "voice.wav"]
    if music:
        inputs += ["-i", bgm]
        mix = "[1:a]volume=1.0[v];[2:a]volume=0.32[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]"
    else:
        mix = "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11[a]"
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", mix,
         "-map", "0:v:0", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "128k", "-ar", "48000", "-t", "30", "-movflags", "+faststart", target])
    run(["ffmpeg", "-v", "error", "-y", "-ss", "17.5", "-i", target,
         "-frames:v", "1", "-update", "1", out / f"{name}.jpg"])
    srt, vtt = [], ["WEBVTT\n"]
    for i, scene in enumerate(plan["scenes"]):
        start, end = i * 5, (i + 1) * 5
        srt.append(f"{i+1}\n{timestamp(start)} --> {timestamp(end)}\n{scene['narration']}\n")
        vtt.append(f"{timestamp(start, True)} --> {timestamp(end, True)}\n{scene['narration']}\n")
    (out / f"{name}.srt").write_text("\n".join(srt), encoding="utf-8")
    (out / f"{name}.vtt").write_text("\n".join(vtt), encoding="utf-8")
    metadata = {
        "project": plan["project"], "language": plan["lang"], "duration": 30,
        "renderer": "Hyperframes 0.10.15 / HTML Canvas / FFmpeg",
        "voice": f"EdgeTTS 7.4.2 / {VOICES[plan['lang']]}",
        "music": "Original procedural score by this workshop" if music else "None",
        "visuals": "Original deterministic illustrated animation; not native model video",
        "planSha256": hashlib.sha256(json.dumps(plan, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
        "videoSha256": hashlib.sha256(target.read_bytes()).hexdigest(),
        "streams": [{"codec": s.get("codec_name"), "type": s.get("codec_type"),
                     "width": s.get("width"), "height": s.get("height")} for s in probe(target)["streams"]]
    }
    (out / f"{name}.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
    print(f"Delivered {target.relative_to(ROOT)}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", choices=(*PROJECTS, "all"), default="science")
    parser.add_argument("--lang", choices=(*LANGS, "all"), default="zh-TW")
    parser.add_argument("--plan", type=Path, help="Reviewed SDK JSON; overrides project/lang")
    parser.add_argument("--prepare-only", action="store_true")
    args = parser.parse_args()
    if args.plan:
        render(validate_plan(json.loads(args.plan.read_text())), args.prepare_only)
        return
    for project in PROJECTS if args.project == "all" else (args.project,):
        for lang in LANGS if args.lang == "all" else (args.lang,):
            path = ROOT / "content/plans" / f"{project}.{lang}.json"
            render(validate_plan(json.loads(path.read_text())), args.prepare_only)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, subprocess.CalledProcessError) as error:
        print(f"Render failed: {error}", file=sys.stderr)
        sys.exit(1)
