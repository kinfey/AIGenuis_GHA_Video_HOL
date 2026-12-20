import { test } from "node:test";
import assert from "node:assert/strict";
import { mkdir, mkdtemp, readFile, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { startServer } from "../.github/extensions/video-studio/server.mjs";
import { produce } from "../.github/extensions/video-studio/workflow.mjs";

async function fixture(t) {
  const root = await mkdtemp(join(tmpdir(), "video-studio-"));
  t.after(() => rm(root, { recursive: true, force: true }));
  const calls = [];
  const ctx = { phase() {}, signal: new AbortController().signal, step: (_, fn) => fn() };
  const entry = await startServer(root, async () => {
    await produce(ctx, entry.studio, async (_, args) => {
      calls.push(args);
      if (args[0] !== "engine/director.mjs") return;
      const plan = JSON.parse(await readFile("content/plans/future.en.json", "utf8"));
      if (args.includes("--revision")) plan.scenes[0].narration = "Coffee, stay in your cup!";
      await writeFile(args[args.indexOf("--output") + 1], JSON.stringify(plan));
    });
    return { status: "completed" };
  });
  t.after(entry.close);
  const get = async path => (await fetch(entry.url + path)).json();
  const send = (path, body) => fetch(entry.url + path, {
    method: "POST", headers: { Origin: new URL(entry.url).origin, "Content-Type": "application/json" },
    body: JSON.stringify(body)
  });
  const wait = async predicate => {
    for (let i = 0; i < 100; i++) {
      const state = await get("state");
      if (state.error) assert.fail(state.error);
      if (predicate(state)) return state;
      await new Promise(resolve => setTimeout(resolve, 10));
    }
    assert.fail("Workflow did not reach the expected state");
  };
  assert.match((await get("setup")).error, /produce-video/);
  for (const name of ["produce-video", "reference-style"]) {
    const folder = join(root, ".github/skills", name);
    await mkdir(folder, { recursive: true });
    await writeFile(join(folder, "SKILL.md"), `---\nname: ${name}\ndescription: Test\n---\n${name} guidance`);
  }
  await mkdir(join(root, "work"));
  await writeFile(join(root, "work/style.md"), "Quiet");
  await writeFile(join(root, "work/model.txt"), "test-model");
  const setup = await get("setup");
  assert.equal((await send("start", { ...setup, lang: "en", request: "Coffee" })).status, 200);
  const first = await wait(state => state.reviewing);
  return { calls, first, send, wait, entry };
}

test("Studio revises the current draft, rejects stale approval and checks only the approved cut", async t => {
  const { first, calls, send, wait, entry } = await fixture(t);
  assert.equal(calls.length, 1);
  assert.match(await readFile(join(entry.studio.dir, "guidance.md"), "utf8"), /produce-video guidance\n.*reference-style/s);
  await send("revise", { ...first, feedback: "Funnier" });
  const latest = await wait(state => state.reviewing && state.version === 2);
  assert.equal((await send("approve", first)).status, 409);
  assert.equal(calls.length, 2);
  assert.ok(calls[1].includes("--feedback=Funnier"));
  await send("approve", latest);
  await wait(state => state.phase === "Ready");
  const plan = JSON.parse(await readFile(calls[2][2], "utf8"));
  assert.deepEqual(plan, latest.plan);
  assert.ok(calls[3].includes("--verify-only"));
});

test("Studio cancellation does not start rendering", async t => {
  const { first, calls, send, wait } = await fixture(t);
  await send("cancel", first);
  await wait(state => state.phase === "Cancelled");
  assert.equal(calls.length, 1);
});
