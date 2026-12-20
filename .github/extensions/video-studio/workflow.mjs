import { execFile } from "node:child_process";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { promisify } from "node:util";
import { validatePlan } from "../../../engine/director.mjs";

const execute = promisify(execFile);
async function text(path, hint) {
  try {
    return (await readFile(path, "utf8")).trim();
  } catch (error) {
    if (!hint || error.code !== "ENOENT") throw error;
    throw new Error(hint);
  }
}
export const phases = ["Draft", "Review", "Render", "Check", "Ready"];

export async function inputs(root) {
  const skills = [];
  for (const name of ["produce-video", "reference-style"]) {
    const file = join(root, ".github", "skills", name, "SKILL.md");
    const skill = await text(file, `Complete Lab ${name === "produce-video" ? 3 : 4} to create ${name}, then refresh Video Studio.`);
    const header = skill.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/)?.[1];
    if (!header || !new RegExp(`^name: *["']?${name}["']?\\s*$`, "m").test(header)
        || !/^description:\s*\S/m.test(header)) throw new Error(`Check the name and description in ${file}`);
    skills.push(skill);
  }
  const model = await text(join(root, "work/model.txt"), "Run environment-check in Lab 1 to choose a model.");
  const style = await text(join(root, "work/style.md"), "Complete Lab 4 to save work/style.md.");
  if (!model || /\s/.test(model)) throw new Error("Confirm your model with environment-check.");
  if (!style) throw new Error("Approve your style instructions in Lab 4.");
  return { model, style, skills };
}

export async function produce(ctx, studio, run = execute) {
  const { root, request, lang, model, style, skills, dir } = studio;
  const options = { cwd: root, signal: ctx.signal, maxBuffer: 4 * 1024 * 1024 };
  const python = join(root, ".venv", process.platform === "win32" ? "Scripts/python.exe" : "bin/python");
  const phase = title => {
    ctx.signal.throwIfAborted();
    ctx.phase(title);
    studio.phase = title;
  };
  await mkdir(dir, { recursive: true });
  const guidance = join(dir, "guidance.md");
  const styleFile = join(dir, "style.md");
  await writeFile(guidance, `Apply the storyboard and style guidance from these workshop skills. The participant has already reviewed the reference. The canvas handles approval and execution.\n${skills.join("\n")}`);
  await writeFile(styleFile, style);
  let revision;
  for (let i = 1; ; i++) {
    phase("Draft");
    const file = join(dir, `draft-${i}.json`);
    const plan = await ctx.step(`draft-${i}`, async () => {
      await run("node", ["engine/director.mjs", "--model", model, "--project", "future",
        "--lang", lang, `--request=${request}`, "--style", styleFile, "--source-notes", guidance,
        "--output", file, ...(revision ? ["--revision", revision.file, `--feedback=${revision.feedback}`] : [])], options);
      const draft = validatePlan(JSON.parse(await text(file)));
      if (draft.project !== "future" || draft.lang !== lang) throw new Error("Unexpected project or language.");
      return draft;
    });
    studio.previous = revision?.plan;
    studio.plan = plan;
    studio.version = i;
    phase("Review");
    const decision = await ctx.step(`review-${i}`, () => new Promise((resolve, reject) => {
      if (studio.closed) return resolve({ action: "cancel" });
      const abort = () => reject(ctx.signal.reason);
      ctx.signal.addEventListener("abort", abort, { once: true });
      studio.decide = choice => {
        ctx.signal.removeEventListener("abort", abort);
        delete studio.decide;
        resolve(choice);
      };
      if (ctx.signal.aborted) abort();
    }));
    if (decision.action === "cancel") {
      studio.phase = "Cancelled";
      return { cancelled: true };
    }
    if (decision.action === "revise") {
      revision = { file, plan, feedback: decision.feedback };
      continue;
    }
    if (decision.action !== "approve") throw new Error("Approval required.");
    phase("Render");
    const approved = join(dir, "approved.json");
    const args = ["engine/render.py", "--plan", approved, "--output-dir", dir];
    await ctx.step("render", async () => {
      await writeFile(approved, JSON.stringify(plan, null, 2));
      await run(python, args, options);
      return approved;
    });
    phase("Check");
    await run(python, [...args, "--verify-only"], options);
    phase("Ready");
    return { video: join(dir, `future.${lang}.mp4`), approved };
  }
}
