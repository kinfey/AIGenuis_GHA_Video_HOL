"""Read-only prerequisite check; never installs or changes the host."""
import importlib.util
import json
import shutil
import subprocess
import sys


def main():
    checks = {"python>=3.11": sys.version_info >= (3, 11)}
    for tool in ("node", "npm", "ffmpeg", "ffprobe", "copilot"):
        checks[tool] = shutil.which(tool) is not None
    if checks["node"]:
        version = subprocess.check_output(["node", "--version"], text=True).strip().lstrip("v")
        major, minor = map(int, version.split(".")[:2])
        checks["node>=22.19"] = (major, minor) >= (22, 19)
    checks["edge_tts"] = importlib.util.find_spec("edge_tts") is not None
    checks["hyperframes"] = __import__("pathlib").Path("node_modules/.bin/hyperframes").exists()
    print(json.dumps(checks, indent=2))
    print("Model access and EdgeTTS network access require separate live checks.")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
