import { createCanvas, defineWorkflow, joinSession } from "@microsoft/copilot-sdk/extension";
import { fileURLToPath } from "node:url";
import { phases, produce } from "./workflow.mjs";
import { startServer } from "./server.mjs";

const root = fileURLToPath(new URL("../../../", import.meta.url));
const servers = new Map();
const workflow = defineWorkflow({
  meta: {
    name: "video-production",
    description: "Match a brief to an animation, review the storyboard and render an approved video in Video Studio.",
    phases: phases.map(title => ({ title })),
    argsSchema: { type: "object", properties: { ticket: { type: "string" } }, required: ["ticket"] }
  },
  async run(ctx) {
    const studio = [...servers.values()].find(entry => entry.studio?.ticket === ctx.args.ticket)?.studio;
    if (!studio || (studio.id && studio.id !== ctx.runId)) throw new Error("Start a new run in Video Studio.");
    studio.id = ctx.runId;
    return produce(ctx, studio);
  }
});

const canvas = createCanvas({
  id: "video-studio",
  displayName: "Video Studio",
  description: "Create a narrated video from a brief, optional notes and a style file.",
  actions: [{
    name: "status", description: "Check the current production phase.",
    inputSchema: { type: "object", properties: {} },
    handler: ctx => ({ phase: servers.get(ctx.instanceId)?.studio?.phase ?? "Idle" })
  }],
  async open(ctx) {
    if (!servers.has(ctx.instanceId)) {
      const entry = await startServer(root,
        ticket => ctx.session.workflow.run(workflow, { args: { ticket } }),
        prompt => ctx.session.send({ prompt }));
      servers.set(ctx.instanceId, entry);
    }
    return { title: "Video Studio", url: servers.get(ctx.instanceId).url };
  },
  onClose(ctx) {
    servers.get(ctx.instanceId)?.close();
    servers.delete(ctx.instanceId);
  }
});

await joinSession({ canvases: { definitions: [canvas] }, workflows: [workflow] });
