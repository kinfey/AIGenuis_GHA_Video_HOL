import { test } from "node:test";
import assert from "node:assert/strict";
import { mkdir, mkdtemp, readFile, rm, writeFile, symlink } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { startServer } from "../.github/extensions/video-studio/server.mjs";
import { loadStyle, produce } from "../.github/extensions/video-studio/workflow.mjs";

async function fixture(t, project = "science") {
  const root = await mkdtemp(join(tmpdir(), "video-studio-"));
  t.after(() => rm(root, { recursive: true, force: true }));
  const calls = [];
  const requests = [];
  const ctx = { phase() {}, signal: new AbortController().signal, step: (_, fn) => fn() };
  const entry = await startServer(root, async () => {
    await produce(ctx, entry.studio, async (command, args, options) => {
      if (args[0].endsWith("workflow.mjs")) {
        assert.equal(command, "node");
        assert.equal(options.cwd, root);
        assert.deepEqual(args.slice(1), ["--model", "test-model", "Ocean tides"]);
        return { stdout: JSON.stringify({ project }) };
      }
      calls.push(args);
      if (args[0] !== "engine/director.mjs") return;
      const plan = JSON.parse(await readFile(`content/plans/${project}.en.json`, "utf8"));
      if (args.includes("--revision")) plan.scenes[0].narration = "Coffee, stay in your cup!";
      await writeFile(args[args.indexOf("--output") + 1], JSON.stringify(plan));
    });
    return { status: "completed" };
  }, async prompt => requests.push(prompt));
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
  assert.match((await get("setup")).error, /model/);
  await mkdir(join(root, "work"));
  await writeFile(join(root, "work/model.txt"), "test-model");
  const setup = await get("setup");
  const start = { model: setup.model, lang: "en", request: "Ocean tides", project: "", notes: "" };
  if (project) {
    start.stylePath = "work/quiet mood.md";
    start.notes = "Check facts";
    await writeFile(join(root, start.stylePath), "Quiet");
    assert.equal((await send("start", start)).status, 409);
    await send("style", start);
    await writeFile(join(root, start.stylePath), "Calm");
    assert.equal((await send("start", start)).status, 409);
    await send("style", start);
    start.request = "Explain lunar transfer";
    start.project = project;
  }
  assert.equal((await send("start", start)).status, 200);
  const first = await wait(state => state.reviewing || state.phase === "No match");
  return { calls, first, send, wait, entry, requests, root };
}

test("Studio revises the current draft, rejects stale approval and checks only the approved cut", async t => {
  const { first, calls, send, wait, entry } = await fixture(t);
  assert.equal(calls.length, 2);
  assert.equal(calls[0][calls[0].indexOf("--project")+1], "science");
  assert.equal(await readFile(join(entry.studio.dir, "style.md"), "utf8"), "Calm");
  assert.equal(await readFile(join(entry.studio.dir, "notes.txt"), "utf8"), "Check facts");
  assert.deepEqual(calls[1], ["engine/shotlist.py", "--plan", join(entry.studio.dir, "v1", "draft.json")]);
  await send("revise", { ...first, feedback: "Funnier" });
  const latest = await wait(state => state.reviewing && state.version === 2);
  assert.equal((await send("approve", first)).status, 409);
  assert.equal(calls.length, 4);
  assert.ok(calls[2].includes("--feedback=Funnier"));
  await send("approve", latest);
  await wait(state => state.phase === "Ready");
  const plan = JSON.parse(await readFile(calls[4][2], "utf8"));
  assert.deepEqual(plan, latest.plan);
  assert.ok(calls[5].includes("--verify-only"));
});

test("Video playback can seek within the approved cut only", async t => {
  const { first, entry, send, wait } = await fixture(t);
  const url = `${entry.url}${first.ticket}/science.en.mp4`;
  await writeFile(join(entry.studio.dir, "science.en.mp4"), "0123456789");
  const seek = range => fetch(url, { headers: { Range: range } });
  assert.equal((await seek("bytes=0-1")).status, 404);
  await send("approve", first);
  await wait(state => state.phase === "Ready");
  const part = await seek("bytes=2-5");
  assert.equal(part.status, 206);
  assert.equal(part.headers.get("Content-Range"), "bytes 2-5/10");
  assert.equal(await part.text(), "2345");
  assert.equal(await (await seek("bytes=-2")).text(), "89");
  assert.equal((await seek("bytes=10-")).status, 416);
});

test("Studio cancellation does not start rendering", async t => {
  const { first, calls, send, wait } = await fixture(t);
  await send("cancel", first);
  await wait(state => state.phase === "Cancelled");
  assert.equal(calls.length, 2);
  assert.ok(calls.every(args => args[0] !== "engine/render.py"));
});

test("An unmatched brief requires a separate, single-use decision before requesting code", async t => {
  const { first, calls, requests, send, root, entry } = await fixture(t, null);
  assert.equal(calls.length, 0);
  assert.equal(requests.length, 0);
  assert.equal((await send("approve", first)).status, 409);
  assert.equal((await send("animate", { ticket: "stale" })).status, 409);
  assert.equal((await send("animate", first)).status, 200);
  assert.equal((await send("animate", first)).status, 409);
  assert.equal(requests.length, 1);
  assert.match(requests[0], /engine\/player.js.*Ocean tides/s);
  assert.equal(calls.length, 0);
  await mkdir(join(root, "engine"));
  await writeFile(join(root, "engine/animations.json"), '{"tides":"Ocean tides"}');
  const setup = await (await fetch(entry.url + "setup")).json();
  assert.equal(setup.animations.tides, "Ocean tides");
  assert.ok(setup.animations.science);
});

test("Declining a new animation leaves the project alone", async t => {
  const { first, requests, send, wait } = await fixture(t, null);
  await send("decline", first);
  await wait(state => state.phase === "Cancelled");
  assert.equal((await send("animate", first)).status, 409);
  assert.deepEqual(requests, []);
});

test("Style files must resolve inside the project", async t => {
  const root = await mkdtemp(join(tmpdir(), "style-test-"));
  t.after(() => rm(root, { recursive: true, force: true }));
  const project = join(root, "project");
  await mkdir(project);
  await writeFile(join(root, "other.md"), "outside");
  await symlink(join(root, "other.md"), join(project, "link.md"));
  await assert.rejects(loadStyle(project, "link.md"), /inside/);
  await assert.rejects(loadStyle(project, "../other.md"), /inside/);
  await assert.rejects(loadStyle(project, join(root, "other.md")), /relative/);
});
