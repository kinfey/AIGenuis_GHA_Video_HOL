"""Check local prerequisites without installing software or calling services."""
import argparse
from dataclasses import dataclass
from html import escape
from importlib import metadata
import importlib.util
import json
import os
from pathlib import Path
import plistlib
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
READY, MISSING, ATTENTION, UNKNOWN = "Ready", "Missing", "Needs attention", "Not checked"


@dataclass
class Check:
    name: str
    version: str
    status: str
    action: str


def command_version(*args):
    result = subprocess.run(args, capture_output=True, text=True, timeout=6, check=True)
    match = re.search(r"\b[vn]?(\d+(?:\.\d+)+)", result.stdout or result.stderr)
    if not match:
        raise ValueError("No version detected")
    return match.group(1)


def browser_version():
    if sys.platform == "darwin":
        for folder in (Path("/Applications"), Path.home() / "Applications"):
            for name in ("Google Chrome", "Chromium"):
                info = folder / f"{name}.app/Contents/Info.plist"
                if info.is_file():
                    return plistlib.loads(info.read_bytes())["CFBundleShortVersionString"]
    if sys.platform == "win32":
        chrome = shutil.which("chrome") or shutil.which("chromium")
        for key in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
            if key in os.environ and not chrome:
                for name in ("Google/Chrome", "Chromium"):
                    path = Path(os.environ[key]) / name / "Application/chrome.exe"
                    if path.is_file():
                        chrome = str(path)
                        break
        if chrome:
            literal = chrome.replace("'", "''")
            return command_version("powershell.exe", "-NoProfile", "-Command",
                                   f"(Get-Item -LiteralPath '{literal}').VersionInfo.ProductVersion")
    else:
        for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
            if path := shutil.which(name):
                return command_version(path, "--version")
    return None


def inspect_version(name, probe, action, minimum=None, expected=None):
    try:
        version = probe()
        if version is None:
            return Check(name, "—", MISSING, action)
        if not isinstance(version, str) or not version:
            raise ValueError("Invalid version")
        if minimum and tuple(map(int, version.split(".")[:2])) < minimum:
            return Check(name, version, ATTENTION, action)
        if expected and version != expected:
            return Check(name, version, ATTENTION, action)
        return Check(name, version, READY, "No action needed.")
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError,
            plistlib.InvalidFileException, metadata.PackageNotFoundError):
        return Check(name, "—", ATTENTION, "Version check failed. " + action)


def npm_version(package):
    manifest = ROOT / "node_modules" / package / "package.json"
    if manifest.is_file():
        return json.loads(manifest.read_text(encoding="utf-8"))["version"]
    return None


def edge_version():
    if not importlib.util.find_spec("edge_tts"):
        return None
    return metadata.version("edge-tts")


def local_checks():
    checks = {
        "python>=3.11": inspect_version("Python ≥3.11", lambda: sys.version.split()[0],
                                        "Use Python 3.11 or later.", minimum=(3, 11)),
        "chrome": inspect_version("Chrome or Chromium", browser_version,
                                  "Check the browser installation and PATH."),
    }
    for tool, label in (("git", "Git"), ("node", "Node.js ≥22.19"), ("npm", "npm"),
                        ("ffmpeg", "FFmpeg"), ("ffprobe", "ffprobe"), ("copilot", "Copilot CLI")):
        executable = os.environ.get("COPILOT_CLI_PATH", tool) if tool == "copilot" else tool
        path = shutil.which(executable)
        flag = "-version" if tool in ("ffmpeg", "ffprobe") else "--version"
        checks[tool] = inspect_version(label, lambda: command_version(path, flag) if path else None,
                                       f"Check PATH or install {label}.",
                                       minimum=(22, 19) if tool == "node" else None)

    if Path(sys.prefix).resolve() == (ROOT / ".venv").resolve():
        checks["venv"] = Check("Project .venv", sys.version.split()[0], READY, "No action needed.")
        checks["edge_tts"] = inspect_version("EdgeTTS", edge_version,
                                             "Install requirements.txt in .venv.", expected="7.4.2")
    else:
        status = ATTENTION if (ROOT / ".venv").exists() else MISSING
        checks["venv"] = Check("Project .venv", "—", status, "Create or use .venv and rerun this check.")
        checks["edge_tts"] = Check("EdgeTTS", "—", UNKNOWN, "Run this check with .venv Python.")

    dependencies = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["dependencies"]
    for package, label in (("hyperframes", "Hyperframes"), ("@github/copilot-sdk", "Copilot SDK")):
        checks[package] = inspect_version(label, lambda: npm_version(package),
                                          "Review npm ci.", expected=dependencies[package])
    binary = "hyperframes.cmd" if os.name == "nt" else "hyperframes"
    if checks["hyperframes"].status == READY and not os.access(ROOT / "node_modules/.bin" / binary, os.X_OK):
        checks["hyperframes"].status = ATTENTION
        checks["hyperframes"].action = "Local executable unavailable. Review npm ci."
    return checks


def report(checks):
    access = [
        ("App sign-in", "Check the App account."),
        ("App model picker", "Inspect the picker separately from the SDK."),
        ("CLI sign-in", "Check the Copilot CLI account."),
        ("SDK model access", "Approve --list and confirm a returned model ID."),
        ("EdgeTTS connectivity", "Ask before testing speech with public text."),
        ("video-studio canvas", "Ask the App to inspect canvas capabilities."),
        ("Lab 5 dynamic workflow", "Ask the App to list registered workflows."),
    ]
    rows = list(checks.values()) + [Check(name, "—", UNKNOWN, action) for name, action in access]
    body = "\n".join(
        f'<tr><th scope="row">{escape(row.name)}</th><td>{escape(row.version)}</td>'
        f'<td data-status="{row.status}">{row.status}</td><td>{escape(row.action)}</td></tr>'
        for row in rows
    )
    return """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Mission Control | Setup</title>
<style>
body{max-width:64rem;margin:4vw auto;padding:0 1rem;font:1rem/1.5 system-ui;color:#132943}
table{border-collapse:collapse;width:100%}th,td{padding:.6rem;text-align:left;border-bottom:1px solid #ccd7de}
thead{background:#132943;color:white}[data-status]{font-weight:bold;color:#983b08}
[data-status="Ready"]{color:#006649}[data-status="Not checked"]{color:#506073}
main{overflow:auto}
</style>
<h1>Mission Control</h1><p>Review the results in chat before approving any installation.
Installed packages don't confirm sign-in, model access or connectivity.</p>
<main><table><thead><tr><th>Requirement</th><th>Detected version</th><th>Status</th>
<th>Suggested action</th></tr></thead><tbody>
""" + body + "\n</tbody></table></main></html>\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", action="store_true", help="Write work/setup.html")
    args = parser.parse_args()
    results = local_checks()
    checks = {key: row.status == READY for key, row in results.items()}
    checks["node>=22.19"] = checks["node"]
    checks["node"] = results["node"].status != MISSING
    print(json.dumps(checks, indent=2))
    if args.html:
        path = ROOT / "work/setup.html"
        path.parent.mkdir(exist_ok=True)
        path.write_text(report(results), encoding="utf-8")
        print("Wrote work/setup.html")
    print("App, account, SDK model access and speech connectivity require separate checks.")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
