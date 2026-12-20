import { randomUUID } from "node:crypto";
import { readFile } from "node:fs/promises";
import { createServer } from "node:http";
import { join, relative } from "node:path";
import { inputs, phases } from "./workflow.mjs";

export async function startServer(root, launch) {
  const prefix = `/${randomUUID()}/`;
  const entry = { closed: false };
  const server = createServer(async (req, res) => {
    res.setHeader("Cache-Control", "no-store");
    res.setHeader("Referrer-Policy", "no-referrer");
    res.setHeader("X-Content-Type-Options", "nosniff");
    const reply = (body, status = 200, type = "application/json") => {
      res.writeHead(status, { "Content-Type": type });
      res.end(type === "application/json" ? JSON.stringify(body) : body);
    };
    if (!req.url.startsWith(prefix) || req.headers.host !== entry.host) return reply({}, 404);
    const path = req.url.slice(prefix.length);
    const studio = entry.studio;
    try {
      if (req.method === "GET") {
        if (!path) return reply(await readFile(new URL("index.html", import.meta.url)), 200, "text/html; charset=utf-8");
        if (path === "setup") {
          const { model, style } = await inputs(root);
          return reply({ model, style, phases });
        }
        if (path === "state") {
          if (!studio) return reply({ phase: "Idle" });
          const { phase, plan, previous, version, error, lang, ticket, dir } = studio;
          return reply({ phase, plan, previous, version, error, lang, ticket, dir: relative(root, dir), reviewing: !!studio.decide });
        }
        if (studio?.phase === "Ready") {
          const types = { mp4: "video/mp4", srt: "application/x-subrip", vtt: "text/vtt", json: "application/json; charset=utf-8" };
          for (const [ext, type] of Object.entries(types)) {
            const name = ext === "json" ? "approved.json" : `future.${studio.lang}.${ext}`;
            if (path === `${studio.ticket}/${name}`) return reply(await readFile(join(studio.dir, name)), 200, type);
          }
        }
        return reply({}, 404);
      }
      if (req.method !== "POST" || req.headers.origin !== `http://${entry.host}` ||
          req.headers["content-type"] !== "application/json") return reply({}, 403);
      let body = "";
      req.setEncoding("utf8");
      for await (const chunk of req) {
        body += chunk;
        if (body.length > 32768) return reply({ error: "Shorten your request." }, 413);
      }
      const data = JSON.parse(body);
      if (path === "start") {
        if (typeof data.request !== "string" || !data.request.trim() || !["en", "zh-CN", "zh-TW"].includes(data.lang))
          return reply({ error: "Enter your request and choose a language." }, 400);
        const setup = await inputs(root);
        if (setup.model !== data.model || setup.style !== data.style) return reply({ error: "Setup changed. Refresh Video Studio." }, 409);
        if (entry.closed || entry.studio?.busy) return reply({ error: "Video Studio is closed or busy." }, 409);
        const ticket = randomUUID();
        const current = { ...setup, root, ticket, dir: join(root, "work/runs", ticket), busy: true,
          phase: "Draft", request: data.request.trim(), lang: data.lang };
        entry.studio = current;
        Promise.resolve().then(() => launch(ticket)).then(result => {
          if (result.status !== "completed") throw new Error(result.error?.message || result.error || result.status);
        }).catch(error => {
          current.phase = "Stopped";
          current.error = error.message;
        }).finally(() => {
          delete current.decide;
          current.busy = false;
        });
      } else {
        if (!studio?.decide || data.version !== studio.version || data.ticket !== studio.ticket ||
            !["approve", "revise", "cancel"].includes(path)) return reply({ error: "Refresh the storyboard before deciding." }, 409);
        if (path === "revise" && !data.feedback?.trim()) return reply({ error: "Describe the change first." }, 400);
        studio.decide({ action: path, feedback: data.feedback ?? "" });
      }
      reply({});
    } catch (error) {
      reply({ error: error.message }, 400);
    }
  });
  await new Promise((resolve, reject) => server.once("error", reject).listen(0, "127.0.0.1", resolve));
  entry.host = `127.0.0.1:${server.address().port}`;
  entry.url = `http://${entry.host}${prefix}`;
  entry.close = () => {
    entry.closed = true;
    if (entry.studio) entry.studio.closed = true;
    entry.studio?.decide?.({ action: "cancel" });
    server.close();
  };
  return entry;
}
