// The page and the embeddable view. Embed: embed.html?e=<exercise id>&theme=dark&data=<folder on the same site>
import { Figure, ROLE } from "./figure.js";
const $ = (id) => document.getElementById(id), q = new URLSearchParams(location.search), embed = document.body.dataset.mode === "embed";
const LABEL = { drives: "Main work", assists: "Helping", holds: "Steadying", stretched: "Stretched" };
const base = new URL((q.get("data") ?? "./").replace(/\/?$/, "/"), location.href);
if (q.get("theme")) document.documentElement.dataset.theme = q.get("theme") === "dark" ? "dark" : "light";
let playing = !matchMedia("(prefers-reduced-motion: reduce)").matches, slow = false, t = 0, last = 0, on = null, side = 0, catalog, figure, asked = 0;
const play = (v) => { playing = v; $("play").textContent = v ? "Pause" : "Play"; };
const get = async (path, kind) => { const r = await fetch(new URL(path, base)); if (!r.ok) throw new Error(`${path}: ${r.status}`); return r[kind](); };
const items = (id, texts) => $(id).replaceChildren(...texts.map((x) => { const li = document.createElement("li"); li.append(x); return li; }));
function link(url) { const a = document.createElement("a"), u = new URL(url); a.href = /^https?:$/.test(u.protocol) ? u.href : "#"; a.textContent = u.hostname.replace(/^www\./, "") + (u.pathname + u.search).slice(0, 80); a.rel = "noopener nofollow"; return a; }
const views = () => { const [a, e, ...r] = on.camera; return [on.camera, [0, 8, ...r], [a < 0 ? -90 : 90, 8, ...r], [180, 8, ...r]]; };

function describe(x) {
  $("name").textContent = x.title; $("movement").textContent = x.movement; document.title = `${x.title} · Flexicon`;
  $("roles").replaceChildren(...Object.keys(LABEL).filter((r) => x.muscle_names[r]).map((r) => { const li = document.createElement("li"), i = document.createElement("i"), d = document.createElement("div"), b = document.createElement("b"); i.style.background = `rgb(${ROLE[r]})`; b.textContent = LABEL[r] + ": "; d.append(b, x.muscle_names[r]); li.append(i, d); return li; }));
  const review = x.reviews.at(-1), said = { ok: "no fault found", minor: "small fault", wrong: "objection" };
  const facts = [["3D view", x.status.view_text], ["Sources", x.status.verification_text], ["Last review", review ? `${review.by === "person" ? "Person" : "AI model"}: ${said[review.verdict]}${review.answer ? ", not upheld" : ""} (${review.date})` : "None"], ["Qualified person", x.status.person_reviewed ? "Reviewed" : "Not reviewed yet"], ["Model checks", x.checks.failed.length ? `Failed: ${x.checks.failed.join(", ")}` : "All passed"]];
  $("status").replaceChildren(...facts.flatMap(([k, v]) => { const a = document.createElement("dt"), b = document.createElement("dd"); a.textContent = k; b.textContent = v; return [a, b]; }));
  for (const k of ["open", "disputed"]) { $(k + "box").hidden = !x[k].length; items(k, x[k]); }
  $("disputedbox").firstElementChild.textContent = x.verification === "unconfirmed" ? "Not confirmed" : "Where sources disagree";
  items("sources", x.sources.length ? x.sources.map((s) => link(s.url)) : ["None found"]); $("report").href = x.report_url;
  $("pick").value = x.id; for (const a of $("list").querySelectorAll("a")) a.toggleAttribute("aria-current", a.hash === "#" + x.id);
}
async function pick(id) {
  const x = catalog.exercises.find((e) => e.id === id) ?? (embed ? null : catalog.exercises[0]), mine = ++asked;
  if (!x) throw new Error("this exercise is not in the catalogue");
  if (!embed) describe(x);
  const motion = await get(x.motion, "json"); if (mine !== asked) return;
  on = { ...motion, use: x.muscles, camera: [...x.view, motion.reach * 1.75, ...motion.centre] }; on.view = on.camera; t = 0; side = 0; figure.open(on);
}
function list() {
  const words = $("find").value.toLowerCase().split(/\s+/).filter(Boolean), groups = Map.groupBy ? Map.groupBy(catalog.exercises, (e) => e.group) : new Map([...new Set(catalog.exercises.map((e) => e.group))].map((g) => [g, catalog.exercises.filter((e) => e.group === g)]));
  $("list").replaceChildren(...[...groups].flatMap(([g, all]) => { const hit = all.filter((e) => words.every((w) => e.title.toLowerCase().includes(w))); if (!hit.length) return []; const h = document.createElement("h3"); h.textContent = g; return [h, ...hit.map((e) => { const a = document.createElement("a"); a.href = "#" + e.id; a.textContent = e.title; a.toggleAttribute("aria-current", e.id === $("pick").value); return a; })]; }));
}
const fail = (e) => { let w = $("wait"); if (!w) { w = document.createElement("div"); w.id = "wait"; $("c").after(w); } w.textContent = "The 3D figure could not be shown: " + e.message; };
$("play").onclick = () => play(!playing);
$("slow").onclick = () => { slow = !slow; $("slow").setAttribute("aria-pressed", slow); };
$("turn").onclick = () => { if (on) { const v = views(); side = (side + 1) % v.length; figure.view(v[side]); } };
$("t").oninput = (e) => { if (on) { play(false); t = e.target.value * on.duration; } };
try {
  if (base.origin !== location.origin) throw new Error("data must come from the same site");
  const [c, meta, glb] = await Promise.all([get("catalog.json", "json"), get("model/meta.json", "json"), get("model/figure.glb", "arrayBuffer")]);
  catalog = c; figure = new Figure($("c"), meta); await figure.load(glb);
  new ResizeObserver(() => { const r = $("c").parentElement.getBoundingClientRect(); if (r.width && r.height) figure.size(r.width, r.height); }).observe($("c").parentElement);
  if (!embed) {
    $("credit").textContent = catalog.credit; for (const e of catalog.exercises) $("pick").append(new Option(e.title, e.id));
    $("pick").onchange = (e) => { location.hash = e.target.value; }; $("find").oninput = list; list();
    addEventListener("hashchange", () => pick(location.hash.slice(1)).catch(fail));
  }
  await pick(embed ? q.get("e") : location.hash.slice(1)); $("wait").remove(); play(playing); document.body.dataset.ready = "1";
  const loop = (now) => { const dt = Math.min((now - last) / 1000, .1); last = now; if (playing) t = (t + dt * (slow ? .5 : 1)) % on.duration; $("t").value = t / on.duration; figure.seek(t); figure.draw(); requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
} catch (e) { fail(e); }
