import { test } from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { validatePlan, creativeBrief } from "../engine/director.mjs";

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
