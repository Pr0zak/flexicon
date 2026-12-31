// node receiver/test.js : the receiver against a pretend catalogue and a pretend GitHub
import assert from "node:assert";
import worker, { check, issue } from "./worker.js";

const catalog = { exercises: [{ id: "goblet_squat", title: "Goblet squat" }] }, calls = [];
const env = { REPO: "owner/name", ALLOWED_ORIGIN: "https://viewer.example", CATALOG: "https://viewer.example/catalog.json", GITHUB_TOKEN: "t",
  LIMITS: { m: new Map(), async get(k) { return this.m.get(k) ?? null; }, async put(k, v) { this.m.set(k, v); } } };
globalThis.fetch = async (url, init) => {
  if (String(url) === env.CATALOG) return new Response(JSON.stringify(catalog));
  calls.push({ url: String(url), init, body: JSON.parse(init.body) }); return new Response("{}", { status: 201 });
};
const send = (body, { origin = env.ALLOWED_ORIGIN, method = "POST", ip = "203.0.113.5" } = {}) =>
  worker.fetch(new Request("https://receiver.example/flag", { method, headers: { ...(origin ? { Origin: origin } : {}), "CF-Connecting-IP": ip, "Content-Type": "application/json" }, body: method === "POST" ? (typeof body === "string" ? body : JSON.stringify(body)) : undefined }), env);
const good = { exercise: "goblet_squat", title: "ignored <b>", kinds: ["The movement", "Made up"], note: "Knees cave in. @someone see https://example.org ```\n# heading", moment: 1.5, duration: 4, view: "Side", who: "physiotherapist\n<script>", website: "", version: "0.3.0" };

let r = await send(good); assert.equal(r.status, 200); assert.equal(r.headers.get("Access-Control-Allow-Origin"), env.ALLOWED_ORIGIN); assert.equal(calls.length, 1);
const made = calls[0]; assert.equal(made.url, "https://api.github.com/repos/owner/name/issues"); assert.equal(made.init.headers.Authorization, "Bearer t");
assert.equal(made.body.title, "Correction: Goblet squat"); assert.deepEqual(made.body.labels, ["correction", "from the viewer"]);
assert.match(made.body.body, /^### Exercise\n\ngoblet_squat\n\n### What is wrong\?\n\nThe movement\n\n### What is wrong, and at which moment\?\n\n```text\n/);
assert.ok(made.body.body.includes("Seen at 1.5 s of 4.0 s, side.")); assert.ok(!made.body.body.includes("Made up")); assert.ok(!made.body.body.includes("ignored"));
assert.equal(made.body.body.match(/```/g).length, 4, "the visitor's fences are taken out, so both texts stay inside their blocks");

assert.equal((await send(good, { origin: "https://elsewhere.example" })).status, 403); assert.equal((await send(good, { origin: null })).status, 403);
assert.equal((await send(null, { method: "OPTIONS" })).status, 204); assert.equal((await send(null, { method: "GET" })).status, 405);
assert.equal((await send("{not json")).status, 400); assert.equal((await send({ ...good, exercise: "nope" })).status, 400); assert.equal((await send({ ...good, kinds: [], note: " " })).status, 400);
assert.equal((await send({ ...good, note: "x".repeat(5000) })).status, 413);
r = await send({ ...good, website: "http://spam" }); assert.equal(r.status, 200); assert.equal(calls.length, 1, "a bot is told ok and nothing is filed");
for (let i = 0; i < 4; i++) assert.equal((await send(good)).status, 200);
assert.equal((await send(good)).status, 429, "the sixth report of one sender in an hour is refused"); assert.equal((await send(good, { ip: "203.0.113.9" })).status, 200);
assert.ok(![...env.LIMITS.m.keys()].some((k) => k.includes("203.0.113")), "no address is kept");
assert.deepEqual(check({ exercise: "goblet_squat", kinds: ["The text"], moment: "x" }, catalog).seen, "");
assert.equal(issue(check({ exercise: "goblet_squat", kinds: ["The text"] }, catalog)).body.includes("```"), false);
console.log("receiver: all checks passed");
