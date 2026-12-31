// The project's own receiver for "Flag this exercise": takes a report from the viewer and opens a GitHub issue, so that
// a visitor needs no account. A Cloudflare Worker; see docs/feedback.md for how to put it online.
//
// Settings (wrangler.toml [vars]): REPO "owner/name", ALLOWED_ORIGIN (the viewer's origin), CATALOG (address of catalog.json).
// Secret: GITHUB_TOKEN, a token that can only create issues in REPO. Optional: a KV namespace bound as LIMITS, which
// turns on the limits per sender and per day.
//
// Everything a visitor writes is data. It goes into the issue inside a code block, so it makes no links, mentions or markup.

const KINDS = ["The movement", "The muscles", "The text", "A source", "Something else"];
const PER_SENDER_PER_HOUR = 5, PER_DAY = 200, MAX_BYTES = 4096;

const cut = (v, max) => String(v ?? "").replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, "").trim().slice(0, max);
const block = (text) => "```text\n" + text.replace(/`{3,}/g, "'''") + "\n```";   // nothing inside is rendered

export function check(data, catalog) {
  if (!data || typeof data !== "object") return { error: "not a report" };
  if (cut(data.website, 10)) return { drop: true };                          // only a bot fills the hidden field
  const x = catalog.exercises.find((e) => e.id === data.exercise);
  if (!x) return { error: "no such exercise" };
  const kinds = Array.isArray(data.kinds) ? [...new Set(data.kinds)].filter((k) => KINDS.includes(k)) : [];
  const note = cut(data.note, 1500), who = cut(data.who, 120).replace(/\s+/g, " ");
  if (!kinds.length && !note) return { error: "nothing to report" };
  const moment = Number(data.moment), duration = Number(data.duration), view = ["Best view", "Front", "Side", "Back", "turned by hand"].find((v) => v === data.view) ?? "";
  const at = Number.isFinite(moment) && Number.isFinite(duration) && moment >= 0 && moment <= duration + .1 ? `${moment.toFixed(1)} s of ${duration.toFixed(1)} s` : "";
  return { x, kinds, note, who, seen: [at, view.toLowerCase()].filter(Boolean).join(", "), version: cut(data.version, 20).replace(/[^0-9a-z.+-]/gi, "") };
}

export function issue(r) {                    // the same headings as the correction form, so the workflows read it the same way
  const none = "_No response_";
  return {
    title: `Correction: ${r.x.title}`, labels: ["correction", "from the viewer"],
    body: [`### Exercise`, r.x.id, `### What is wrong?`, r.kinds.join(", ") || none, `### What is wrong, and at which moment?`,
      [r.note ? block(r.note) : "", r.seen ? `Seen at ${r.seen}.` : ""].filter(Boolean).join("\n\n") || none, `### What should it be?`, none,
      `### Source`, r.who ? "The sender says they are:\n\n" + block(r.who) : none,
      `---\nSent from the viewer without an account${r.version ? ` (catalogue ${r.version})` : ""}. The text in the grey boxes was written by a visitor and has not been checked.`].join("\n\n"),
  };
}

async function limited(env, request) {       // true when this sender or the whole day is over its limit
  if (!env.LIMITS) return false;
  const day = new Date().toISOString().slice(0, 10), hour = new Date().toISOString().slice(0, 13);
  const raw = new TextEncoder().encode(day + "|" + (request.headers.get("CF-Connecting-IP") ?? ""));     // the address itself is never kept
  const who = [...new Uint8Array(await crypto.subtle.digest("SHA-256", raw))].slice(0, 8).map((b) => b.toString(16).padStart(2, "0")).join("");
  const keys = [[`s:${who}:${hour}`, PER_SENDER_PER_HOUR, 3600], [`d:${day}`, PER_DAY, 86400]];
  const counts = await Promise.all(keys.map(([k]) => env.LIMITS.get(k).then((v) => +v || 0)));
  if (counts.some((c, i) => c >= keys[i][1])) return true;
  await Promise.all(keys.map(([k, , ttl], i) => env.LIMITS.put(k, String(counts[i] + 1), { expirationTtl: ttl * 2 })));
  return false;
}

let cached = null;                            // the catalogue, kept for ten minutes
async function catalogue(env) {
  if (cached && Date.now() - cached.at < 600000) return cached.data;
  const r = await fetch(env.CATALOG); if (!r.ok) throw new Error("catalogue " + r.status);
  cached = { at: Date.now(), data: await r.json() }; return cached.data;
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin"), allowed = origin === env.ALLOWED_ORIGIN;
    const headers = { "Content-Type": "application/json", "Vary": "Origin", ...(allowed ? { "Access-Control-Allow-Origin": origin, "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Max-Age": "86400" } : {}) };
    const answer = (status, body) => new Response(JSON.stringify(body), { status, headers });
    if (!allowed) return answer(403, { error: "not from the viewer" });
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers });
    if (request.method !== "POST") return answer(405, { error: "POST only" });
    try {
      const text = await request.text(); if (text.length > MAX_BYTES) return answer(413, { error: "too long" });
      let data; try { data = JSON.parse(text); } catch { return answer(400, { error: "not JSON" }); }
      const r = check(data, await catalogue(env));
      if (r.drop) return answer(200, { ok: true });
      if (r.error) return answer(400, { error: r.error });
      if (await limited(env, request)) return answer(429, { error: "too many reports, try again later" });
      const made = await fetch(`https://api.github.com/repos/${env.REPO}/issues`, { method: "POST", body: JSON.stringify(issue(r)),
        headers: { "Authorization": `Bearer ${env.GITHUB_TOKEN}`, "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "flexicon-feedback", "Content-Type": "application/json" } });
      if (!made.ok) { console.log("github", made.status); return answer(502, { error: "the report could not be filed" }); }
      return answer(200, { ok: true });
    } catch (e) { console.log("error", String(e)); return answer(500, { error: "the report could not be filed" }); }
  },
};
