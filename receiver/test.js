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
assert.equal(made.body.body.match(/```/g).length, 2, "the visitor's fences are taken out, so the text stays inside its block"); assert.ok(!made.body.body.includes("physiotherapist"), "a plain report carries no profession");

assert.equal((await send(good, { origin: "https://elsewhere.example" })).status, 403); assert.equal((await send(good, { origin: null })).status, 403);
assert.equal((await send(null, { method: "OPTIONS" })).status, 204); assert.equal((await send(null, { method: "GET" })).status, 405);
assert.equal((await send("{not json")).status, 400); assert.equal((await send({ ...good, exercise: "nope" })).status, 400); assert.equal((await send({ ...good, kinds: [], note: " " })).status, 400);
assert.equal((await send({ ...good, note: "x".repeat(5000) })).status, 413);
r = await send({ ...good, website: "http://spam" }); assert.equal(r.status, 200); assert.equal(calls.length, 1, "a bot is told ok and nothing is filed");
for (let i = 0; i < 4; i++) assert.equal((await send(good)).status, 200);
assert.equal((await send(good)).status, 429, "the sixth report of one sender in an hour is refused"); assert.equal((await send(good, { ip: "203.0.113.9" })).status, 200);
assert.ok(![...env.LIMITS.m.keys()].some((k) => k.includes("203.0.113")), "no address is kept");
assert.deepEqual(check({ exercise: "goblet_squat", kinds: ["The text"], moment: "x" }, catalog).seen, "");
// a review: verdict from the fixed list, the profession and the name as one plain line, the texts in code blocks
const rv = { type: "review", exercise: "goblet_squat", verdict: "Small fault", who: " Physio @someone [x](https://spam.example) **DPT**\n# h ", name: "A. <b>Name</b>", movement: "Heels lift.", muscles: "", proof: "https://register.example/123", website: "" };
const ri = issue(check(rv, catalog)); assert.equal(ri.title, "Review: Goblet squat"); assert.deepEqual(ri.labels, ["review", "from the viewer"]);
assert.ok(ri.body.startsWith("### Exercise\n\ngoblet_squat\n\n### Your profession or qualification\n\nPhysio someone x DPT h\n\n### Verdict\n\nSmall fault\n\n### The movement\n\n```text\nHeels lift.\n```\n\n### The muscles\n\n_No response_\n\n### Name to show\n\nA. bName/b\n\n"), ri.body);
assert.ok(ri.body.includes("```text\nhttps://register.example/123\n```"));
assert.equal(check({ ...rv, verdict: "Great" }, catalog).error, "a review needs a verdict"); assert.equal(check({ ...rv, who: "@@ https://x.example" }, catalog).error, "a review needs your profession or qualification");
assert.equal(issue(check({ exercise: "goblet_squat", kinds: ["The text"] }, catalog)).body.includes("```"), false);

// a request: the name as one plain line, an exercise that has a figure is refused, the listed spelling is kept
const cat2 = { exercises: catalog.exercises, planned: [{ title: "Air Bike" }] };
assert.equal(check({ type: "request", title: "goblet SQUAT" }, cat2).error, "this exercise already has a figure"); assert.equal(check({ type: "request", title: " @ " }, cat2).error, "a request needs the name of the exercise");
const rq = check({ type: "request", title: "air bike", how: "Pedal in the air. ```", source: "https://example.org/x" }, cat2); assert.equal(rq.title, "Air Bike"); assert.equal(rq.listed, true);
const qi = issue(rq); assert.equal(qi.title, "Exercise: Air Bike"); assert.deepEqual(qi.labels, ["new exercise", "from the viewer"]); assert.ok(qi.body.startsWith("### Exercise\n\nAir Bike\n\n### How is it done?\n\n```text\nPedal in the air. '''\n```\n\n### Sources\n\n```text\nhttps://example.org/x\n```"));
assert.equal(issue(check({ type: "request", title: "Brand [New](x) Move" }, cat2)).title, "Exercise: Brand Newx Move");
// a second request for the same exercise becomes a comment on the open issue
{ const seen = []; const keep = globalThis.fetch;
  globalThis.fetch = async (url, init = {}) => { url = String(url); seen.push([init.method ?? "GET", url]);
    if (url === env.CATALOG) return new Response(JSON.stringify(cat2));
    if (url.includes("/issues?state=open")) return new Response(JSON.stringify([{ number: 12, title: "Exercise: air bike" }]));
    return new Response("{}", { status: 201 }); };
  const e2 = { ...env, CATALOG: env.CATALOG, LIMITS: undefined };
  const res = await worker.fetch(new Request("https://receiver.example/flag", { method: "POST", headers: { Origin: e2.ALLOWED_ORIGIN, "Content-Type": "application/json" }, body: JSON.stringify({ type: "request", title: "Air Bike" }) }), e2);
  assert.equal(res.status, 200); assert.deepEqual(seen.at(-1), ["POST", "https://api.github.com/repos/owner/name/issues/12/comments"]); globalThis.fetch = keep; }

// signing in as a GitHub App: a signed pass, the installation looked up, a token limited to issues of the one repository
const { generateKeyPairSync, createVerify } = await import("node:crypto"), { appToken } = await import("./worker.js");
const pair = generateKeyPairSync("rsa", { modulusLength: 2048 }), app = { ...env, APP_ID: "42", APP_KEY: pair.privateKey.export({ type: "pkcs8", format: "pem" }), LIMITS: undefined }, asked = [];
globalThis.fetch = async (url, init = {}) => {
  url = String(url); asked.push({ url, init });
  if (url === app.CATALOG) return new Response(JSON.stringify(catalog));
  if (url.endsWith("/repos/owner/name/installation")) return new Response(JSON.stringify({ id: 7 }));
  if (url.endsWith("/app/installations/7/access_tokens")) return new Response(JSON.stringify({ token: "inst", expires_at: new Date(Date.now() + 3600000).toISOString() }), { status: 201 });
  return new Response("{}", { status: 201 });
};
r = await worker.fetch(new Request("https://receiver.example/flag", { method: "POST", headers: { Origin: app.ALLOWED_ORIGIN, "Content-Type": "application/json" }, body: JSON.stringify(good) }), app); assert.equal(r.status, 200);
const jwt = asked.find((a) => a.url.endsWith("/installation")).init.headers.Authorization.slice(7), [h, p, sig] = jwt.split("."), claims = JSON.parse(Buffer.from(p, "base64url"));
assert.ok(createVerify("RSA-SHA256").update(`${h}.${p}`).verify(pair.publicKey, Buffer.from(sig, "base64url")), "the pass is signed with the app's key");
assert.equal(claims.iss, "42"); assert.ok(claims.exp - claims.iat <= 600);
assert.deepEqual(JSON.parse(asked.find((a) => a.url.endsWith("/access_tokens")).init.body), { repositories: ["name"], permissions: { issues: "write" } });
assert.equal(asked.at(-1).url, "https://api.github.com/repos/owner/name/issues"); assert.equal(asked.at(-1).init.headers.Authorization, "Bearer inst");
const before = asked.length; assert.equal(await appToken(app), "inst"); assert.equal(asked.length, before, "the token is reused until it is about to end");
console.log("receiver: all checks passed");
