import { CopilotClient, RuntimeConnection } from "@github/copilot-sdk";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { parseArgs } from "node:util";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

export function validatePlan(plan) {
  if (!plan || !["baseline", "science", "cinematic", "future"].includes(plan.project))
    throw new Error("Invalid project");
  if (!["zh-CN", "zh-TW", "en"].includes(plan.lang)) throw new Error("Invalid language");
  if (!Array.isArray(plan.scenes) || plan.scenes.length !== 6)
    throw new Error("Expected six scenes");
  for (const scene of plan.scenes) {
    if (scene.duration !== 5) throw new Error("Each scene must last exactly five seconds");
    for (const key of ["title", "narration", "caption"]) {
      if (typeof scene[key] !== "string" || !scene[key].trim() || scene[key].length > 180)
        throw new Error(`Invalid ${key}`);
    }
  }
  return plan;
}

export function creativeBrief(project) {
  const briefs = {
    baseline: "生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻",
    science: "Create a 30-second public-science lunar journey. Preserve the seed's six scientific concepts.",
    cinematic: "Create a 30-second fictional lunar landing with mission chapter cards, quiet coasting and original art direction. Do not copy NASA footage or music.",
    future: "Create a funny 30-second story about daily space life in 2046: sealed coffee at an orbital station, lunar hopping, a greenhouse, communication delay, goodnight Earth. Preserve these seed topics; do NOT replace them with a rocket launch."
  };
  if (!briefs[project]) throw new Error("Invalid project");
  return briefs[project];
}

async function main() {
  const { values } = parseArgs({ options: {
    list: { type: "boolean" }, project: { type: "string", default: "science" },
    lang: { type: "string", default: "zh-TW" },
    model: { type: "string", default: "gemini-4-neon" },
    output: { type: "string" }
  } });
  if (!["baseline", "science", "cinematic", "future"].includes(values.project))
    throw new Error("Invalid project");
  if (!["zh-CN", "zh-TW", "en"].includes(values.lang))
    throw new Error("Invalid language");
  const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
  const client = new CopilotClient({
    runtime: RuntimeConnection.forStdio({ path: process.env.COPILOT_CLI_PATH || "copilot" }),
    logLevel: "error"
  });
  try {
    await client.start();
    const models = await client.listModels();
    if (values.list) {
      console.log(JSON.stringify(models.map(m => ({ id: m.id, name: m.name })), null, 2));
      return;
    }
    if (!models.some(m => m.id === values.model))
      throw new Error(`Model ${values.model} is unavailable. Use --list; no model is substituted.`);
    const seed = validatePlan(JSON.parse(await readFile(
      resolve(root, `content/plans/${values.project}.${values.lang}.json`), "utf8")));
    const original = creativeBrief(values.project);
    const prompt = `${original}
You are the public-science editor in a GitHub Copilot App video workshop.
Task: revise the seed storyboard below in language ${values.lang}.
Return ONLY JSON with exactly project, lang, scenes. Each of six scenes has
duration:5, title, narration, caption. Keep the seed's project and lang.
Titles <=18 characters (Chinese) or 32 (English); narration <=24 Chinese
characters or 13 English words, for a 5-second voiceover; captions <=65 characters.
Do not claim to generate video pixels. The deterministic local engine renders them.
Science constraints: thrust exchanges momentum, orbits are falling around Earth,
Moon distance averages 384400 km, real transfers take days, Moon gravity ~1/6 Earth,
vacuum does not carry sound. Artemis II is a FLYBY, not a landing.
For baseline use a first-person fictional lunar landing compressed to 30 seconds.
For cinematic use a fictional landing, mission chapter cards and quiet coasting.
For future label 2046 as fiction, no guaranteed technology. No NASA endorsement.
Do not copy the linked NASA film's narration, score, or shot sequence.
Seed:\n${JSON.stringify(seed)}`;
    const session = await client.createSession({
      model: values.model,
      availableTools: [],
      onPermissionRequest: async () => ({ kind: "denied-interactively-by-user" })
    });
    try {
      const response = await session.sendAndWait({ prompt }, 180000);
      if (!response?.data?.content) throw new Error("Model returned no storyboard");
      const text = response.data.content.trim().replace(/^```(?:json)?\s*/, "").replace(/\s*```$/, "");
      const plan = validatePlan(JSON.parse(text));
      if (plan.lang !== values.lang || plan.project !== values.project)
        throw new Error("Model changed the requested language or project");
      const output = resolve(values.output || `work/plans/${values.project}.${values.lang}.json`);
      await mkdir(dirname(output), { recursive: true });
      await writeFile(output, JSON.stringify(plan, null, 2) + "\n");
      await writeFile(output.replace(/\.json$/, ".provenance.json"), JSON.stringify({
        model: values.model, source: "GitHub Copilot SDK", generatedAt: new Date().toISOString(),
        inputPrompt: original, reviewed: false, note: "Human science review required before rendering."
      }, null, 2) + "\n");
      console.log(`Storyboard saved: ${output}. Review facts before rendering.`);
    } finally { await session.disconnect(); }
  } finally { await client.stop(); }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url))
  main().catch(error => { console.error(error.message); process.exitCode = 1; });
