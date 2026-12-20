"""Build the local production-engine branch from committed workshop files without switching checkouts."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
BRANCH = "production-engine"
MESSAGE = "Build the production-engine workshop starter"
FILES = (
    ".gitignore", ".npmrc", "LICENSE", "package-lock.json", "tools/python.mjs",
    ".github/skills/environment-check/SKILL.md", "engine/director.mjs", "engine/doctor.py",
    ".github/skills/environment-check/scripts/check.py", ".github/skills/environment-check/scripts/models.py",
    "engine/player.js", "engine/recap.py", "engine/render.py", "engine/shotlist.py", "engine/assets/OFL.txt",
    "engine/assets/NotoSansCJKsc-Regular.otf", "docs/assets/site.css", "docs/assets/moon.svg",
)


def git(*args, data=None, env=None):
    return subprocess.check_output(["git", *args], cwd=ROOT, input=data, text=True, env=env).strip()


def build():
    source = git("rev-parse", "HEAD")
    ref = f"refs/heads/{BRANCH}"
    previous = git("for-each-ref", "--format=%(objectname)", ref)
    if previous and (git("log", "-1", "--format=%s", previous) != MESSAGE
                     or f"branch {ref}" in git("worktree", "list", "--porcelain").splitlines()):
        raise SystemExit("Starter branch has local work or is checked out. Leave it intact.")
    manifest = json.loads(git("show", f"{source}:package.json"))
    manifest["scripts"] = {k: manifest["scripts"][k] for k in ("doctor", "plan", "render")}
    manifest.pop("devDependencies")
    lock = json.loads(git("show", f"{source}:package-lock.json"))
    lock["packages"][""].pop("devDependencies")
    lock["packages"] = {k: v for k, v in lock["packages"].items() if not v.get("dev")}
    requirements = git("show", f"{source}:requirements.txt").splitlines()
    generated = {
        "package.json": json.dumps(manifest, indent=2),
        "package-lock.json": json.dumps(lock, indent=2),
        "requirements.txt": "\n".join(line for line in requirements if line.startswith(("--index-url ", "edge-tts=="))),
        ".github/github-app.yml": git("show", f"{source}:tools/starter-instructions.yml"),
    }
    with tempfile.TemporaryDirectory() as folder:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(folder) / "index"))
        entries = [git("ls-tree", "-r", source, "--", *FILES)]
        if len(entries[0].splitlines()) != len(FILES):
            raise SystemExit("Missing starter input in HEAD.")
        for path, body in generated.items():
            blob = git("hash-object", "-w", "--stdin", data=body + "\n")
            entries.append(f"100644 blob {blob}\t{path}")
        git("update-index", "--index-info", data="\n".join(entries) + "\n", env=env)
        tree = git("write-tree", env=env)
    if previous and git("rev-parse", f"{previous}^{{tree}}") == tree:
        print(f"{BRANCH} is current: {previous}")
        return
    parents = ["-p", previous] if previous else []
    commit = git("commit-tree", tree, *parents, "-m", MESSAGE, "-m", f"Workshop source: {source}",
                 "-m", "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>")
    git("update-ref", ref, commit, previous)
    print(f"{BRANCH}: {commit}")


if __name__ == "__main__":
    build()
