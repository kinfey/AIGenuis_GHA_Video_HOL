import { test } from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { validatePlan, creativeBrief, prepareDraft } from "../engine/director.mjs";

test("future briefing preserves everyday space life rather than repeating rocket launch", () => {
  assert.match(creativeBrief("future"), /sealed coffee/);
  assert.match(creativeBrief("future"), /2046/);
  assert.doesNotMatch(creativeBrief("future"), /生成一個火箭發射/);
  assert.match(creativeBrief("baseline"), /生成一個火箭發射登月的 30 秒視頻/);
});
test("SDK storyboard gate rejects timing drift and unsupported language", async () => {
  const plan = JSON.parse(await readFile("content/plans/future.en.json", "utf8"));
  assert.equal(validatePlan(plan).scenes.length, 6);
  plan.scenes[0].duration = 8;
  assert.throws(() => validatePlan(plan), /five seconds/);
  plan.scenes[0].duration = 5;
  plan.lang = "fr";
  assert.throws(() => validatePlan(plan), /language/);
});

test("revision translates the current plan and includes supplied inputs without contacting the SDK", async () => {
  const revision = "content/plans/science.en.json";
  const draft = await prepareDraft({
    revision, lang: "zh-CN", request: "Explain coasting", feedback: "Simplify orbit",
    "source-notes": "docs/media/science.en.srt", style: "docs/media/cinematic.en.vtt",
    output: "work/revised.json"
  });
  assert.equal(draft.project, "science");
  assert.match(draft.prompt, /Translate and adapt.*zh-CN/);
  assert.match(draft.prompt, /Current draft:.*\n.*THRUST, NOT MAGIC/);
  assert.match(draft.prompt, /Explain coasting.*Exhaust moves backward.*Upward, carrying.*Simplify orbit/);
  assert.match(draft.provenance, /revised\.provenance\.json$/);
  await assert.rejects(prepareDraft({ revision, output: revision }), /preserve/);
  await assert.rejects(prepareDraft({ revision, project: "future" }), /mismatch/);
});

test("workshop requests opt into matching animation without changing the published defaults", async () => {
  const options = { project: "cinematic", lang: "en" };
  assert.equal((await prepareDraft(options)).sequence, undefined);
  const journey = await prepareDraft({ project: "science", request: "Explain our journey" });
  assert.equal(journey.lang, "en");
  assert.match(journey.prompt, /Write a new storyboard in en/);
  assert.doesNotMatch(journey.prompt, /Seed:|THRUST, NOT MAGIC/);
  assert.equal(journey.sequence, "journey");
  assert.match(journey.prompt, /without landing/);
  const landing = await prepareDraft({ ...options, request: "Continue the journey" });
  assert.equal(landing.sequence, "landing");
  assert.match(landing.prompt, /hypothetical.*braking burn.*touchdown/);
  const future = await prepareDraft({ project: "future", request: "Space comedy" });
  assert.equal(future.sequence, "coffee-first");
});
