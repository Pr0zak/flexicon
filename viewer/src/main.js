// The page and the embeddable view. Embed: embed.html?e=<exercise id>&theme=dark&data=<folder on the same site>
// Every element the embed does not have is optional here, so an older embed.html keeps working with this file.
import { Figure, ROLE } from "./figure.js";
const $ = (id) => document.getElementById(id), q = new URLSearchParams(location.search), embed = document.body.dataset.mode === "embed", root = document.documentElement;
const el = (tag, props, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const LABEL = { drives: "Main work", assists: "Helping", holds: "Steadying", stretched: "Stretched" };
const MARK = { good: ["is-good", "m-dot"], warn: ["is-warn", "m-tri"], bad: ["is-bad", "m-dia"], info: ["is-info", "m-ring"] };
const VIEW_MARK = { ready: "good", faults: "warn", redraw: "bad" };
const base = new URL((q.get("data") ?? "./").replace(/\/?$/, "/"), location.href);
if (q.get("theme")) root.dataset.theme = q.get("theme") === "dark" ? "dark" : "light";
let playing = !matchMedia("(prefers-reduced-motion: reduce)").matches, slow = false, t = 0, last = 0, on = null, side = 0, catalog, figure, asked = 0, clock = "", only = null;

const play = (v) => { playing = v; const b = $("play"); (b.querySelector("span") ?? b).textContent = v ? "Pause" : "Play"; b.dataset.playing = v ? "1" : "0"; };
const get = async (path, kind) => { const r = await fetch(new URL(path, base)); if (!r.ok) throw new Error(`${path}: ${r.status}`); return r[kind](); };
const items = (id, texts) => $(id).replaceChildren(...texts.map((x) => el("li", {}, x)));
const mark = (kind) => el("span", { className: `m ${MARK[kind][1]} ${MARK[kind][0]}` });
function link(url) { const a = document.createElement("a"), u = new URL(url); a.href = /^https?:$/.test(u.protocol) ? u.href : "#"; a.textContent = u.hostname.replace(/^www\./, "") + (u.pathname + u.search).slice(0, 80); a.rel = "noopener nofollow"; return a; }
const views = () => { const [a, e, ...r] = on.camera; return [on.camera, [0, 8, ...r], [a < 0 ? -90 : 90, 8, ...r], [180, 8, ...r]]; };

// The player: time, the four views, the two checked positions
function seek(x) { if (on) { play(false); t = Math.min(Math.max(x, 0), on.duration); } }
function shown() {
  const p = t / on.duration, s = $("t"), text = `${t.toFixed(1)} / ${on.duration.toFixed(1)} s`; s.value = p; s.style.setProperty("--p", p);
  if (text !== clock) { clock = text; if ($("time")) $("time").textContent = text; s.setAttribute("aria-valuetext", `${t.toFixed(1)} of ${on.duration.toFixed(1)} seconds`); }
}
const pressed = (i) => { for (const b of document.querySelectorAll("[data-v]")) b.setAttribute("aria-pressed", +b.dataset.v === i); };
function look(i) { if (on) { const v = views(); side = ((i % v.length) + v.length) % v.length; figure.view(v[side]); pressed(side); } }
function colour(role) {                     // one role only, or all of them
  only = role; figure.roles(role ? { [role]: on.use[role] } : on.use);
  if ($("roles")) { $("roles").toggleAttribute("data-only", !!role); for (const b of $("roles").querySelectorAll("button")) b.setAttribute("aria-pressed", b.dataset.role === role); }
}

function describe(x) {
  $("name").textContent = x.title; $("group").textContent = x.group; $("movement").textContent = x.movement; document.title = `${x.title} · Flexicon`;
  $("roles").removeAttribute("data-only");
  $("roles").replaceChildren(...Object.keys(LABEL).filter((r) => x.muscle_names[r]).map((r) => {
    const i = el("span", { className: "swatch" }), b = el("button", { type: "button", className: "role" }, i, el("span", {}, el("b", {}, LABEL[r] + ": "), x.muscle_names[r]));
    i.style.background = `rgb(${ROLE[r]})`; b.dataset.role = r; b.setAttribute("aria-pressed", "false"); b.onclick = () => { if (on?.id === x.id) colour(only === r ? null : r); }; return el("li", {}, b); }));
  const review = x.reviews.at(-1), said = { ok: "no fault found", minor: "small fault", wrong: "objection" }, failed = x.checks.failed;
  const facts = [
    ["3D view", x.status.view_text, VIEW_MARK[x.status.view]],
    ["Sources", x.status.verification_text, { agree: "good", unconfirmed: "warn" }[x.status.verification]],
    ["Last review", review ? `${review.by === "person" ? "Person" : "AI model"}: ${said[review.verdict]}${review.answer ? ", not upheld" : ""} ` : "None", review && !review.answer ? { ok: "good", minor: "warn", wrong: "bad" }[review.verdict] : "info", review && el("span", { className: "nb" }, `(${review.date})`)],
    ["Qualified person", x.status.person_reviewed ? "Reviewed" : "Not reviewed yet", x.status.person_reviewed ? "good" : "info"],
    ["Model checks", failed.length ? `Failed: ${failed.join(", ")}` : "All passed", failed.length ? "warn" : "good"]];
  $("status").replaceChildren(...facts.flatMap(([k, v, kind = "info", more = ""]) => [el("dt", {}, k), el("dd", { className: MARK[kind][0] }, mark(kind), el("span", {}, v, more || ""))]));
  for (const k of ["open", "disputed"]) { $(k + "box").hidden = !x[k].length; items(k, x[k]); }
  $("disputedbox").firstElementChild.textContent = x.verification === "unconfirmed" ? "Not confirmed" : "Where sources disagree";
  items("sources", x.sources.length ? x.sources.map((s) => link(s.url)) : ["None found"]); $("report").href = x.report_url;
  $("pick").value = x.id;
  for (const a of $("list").querySelectorAll("a")) { const now = a.hash === "#" + x.id; a.toggleAttribute("aria-current", now); if (now) a.scrollIntoView({ block: "nearest" }); }
}
// Exercises that are listed but have no figure yet: the page says so in place of the figure
const slug = (title) => "todo-" + title.toLowerCase().replace(/[^a-z0-9]+/g, "_").replace(/^_|_$/g, "");
function absent(p) {
  $("name").textContent = p.title; $("group").textContent = "Not made yet"; document.title = `${p.title} · Flexicon`;
  $("movement").textContent = "This exercise has no 3D figure yet. Nothing about it has been checked here and it has no sources.";
  $("roles").replaceChildren();
  const facts = [["3D view", "Not made yet"], ["Sources", "None yet"], ["Last review", "None"], ["Qualified person", "Not reviewed yet"], ["Model checks", "None yet"]];
  $("status").replaceChildren(...facts.flatMap(([k, v]) => [el("dt", {}, k), el("dd", { className: MARK.info[0] }, mark("info"), el("span", {}, v))]));
  for (const k of ["open", "disputed"]) $(k + "box").hidden = true;
  items("sources", ["None yet"]); $("report").textContent = "Ask for this exercise";
  $("report").href = `${catalog.home}/issues/new?template=request.yml&title=${encodeURIComponent("Exercise: " + p.title)}`;
  $("pick").value = p.id; for (const a of $("list").querySelectorAll("a")) { const now = a.hash === "#" + p.id; a.toggleAttribute("aria-current", now); if (now) a.scrollIntoView({ block: "nearest" }); }
  play(false); document.body.dataset.todo = "1";
  if (!$("none")) $("c").after(el("div", { id: "none", role: "status" }, "No 3D figure yet"));
}
async function pick(id) {
  const todo = embed ? null : catalog.planned.find((p) => p.id === id), mine = ++asked;
  if (todo) { if (!on) await pick(catalog.exercises[0].id); asked = mine; absent(todo); return; }
  const x = catalog.exercises.find((e) => e.id === id) ?? (embed ? null : catalog.exercises[0]);
  if (!x) throw new Error("this exercise is not in the catalogue");
  if (!embed) { describe(x); $("none")?.remove(); delete document.body.dataset.todo; $("report").textContent = "Report a problem"; }
  const motion = await get(x.motion, "json"); if (mine !== asked) return;
  on = { ...motion, id: x.id, use: x.muscles, camera: [...x.view, motion.reach * 1.75, ...motion.centre] }; on.view = on.camera; t = 0; side = 0; only = null; figure.open(on); pressed(0);
  const at = on.checkAt ?? []; $("marks")?.replaceChildren(...at.map((s) => { const i = document.createElement("i"); i.style.setProperty("--x", s / on.duration); return i; }));
  for (const [k, b] of [$("to0"), $("to1")].entries()) if (b) b.hidden = at[k] == null;
  $("wait")?.remove();
}
function list() {
  const words = $("find").value.toLowerCase().split(/\s+/).filter(Boolean), groups = Map.groupBy ? Map.groupBy(catalog.exercises, (e) => e.group) : new Map([...new Set(catalog.exercises.map((e) => e.group))].map((g) => [g, catalog.exercises.filter((e) => e.group === g)]));
  const text = (e) => [e.title, e.group, ...Object.values(e.muscle_names)].join(" ").toLowerCase(), said = { ready: "no known faults", faults: "small faults listed", redraw: "needs redrawing" };
  const rows = [...groups].flatMap(([g, all]) => { const hit = all.filter((e) => words.every((w) => text(e).includes(w))); if (!hit.length) return [];
    return [el("h3", {}, g, el("span", {}, String(hit.length))), ...hit.map((e) => { const a = el("a", { href: "#" + e.id }, mark(VIEW_MARK[e.status.view] ?? "info"), e.title, el("span", { className: "sr" }, ", " + (said[e.status.view] ?? e.status.view_text))); a.toggleAttribute("aria-current", e.id === $("pick").value); return a; })]; });
  const todo = catalog.planned.filter((p) => words.every((w) => (p.title + " not made yet").toLowerCase().includes(w)));
  if (todo.length) rows.push(el("h3", {}, "Not made yet", el("span", {}, String(todo.length))), ...todo.map((p) => { const a = el("a", { href: "#" + p.id }, mark("info"), p.title, el("span", { className: "sr" }, ", not made yet")); a.toggleAttribute("aria-current", p.id === $("pick").value); return a; }));
  $("list").replaceChildren(...(rows.length ? rows : [el("p", { className: "none" }, `No exercise matches “${$("find").value.trim()}”.`)]));
}
const fail = (e) => { let w = $("wait"); if (!w) { w = el("div", { id: "wait" }); $("c").after(w); } w.setAttribute("role", "alert"); w.dataset.error = "1"; w.textContent = "The 3D figure could not be shown: " + e.message; };
const open = (id) => pick(id).catch(fail);

$("play").onclick = () => play(!playing);
$("slow").onclick = () => { slow = !slow; $("slow").setAttribute("aria-pressed", slow); };
$("turn").onclick = () => look(side + 1);
$("t").oninput = (e) => { if (on) { play(false); t = e.target.value * on.duration; } };
for (const b of document.querySelectorAll("[data-v]")) b.onclick = () => look(+b.dataset.v);
for (const [k, b] of [$("to0"), $("to1")].entries()) if (b) b.onclick = () => seek(on?.checkAt?.[k] ?? 0);
addEventListener("keydown", (e) => {        // Space plays, the arrows step one frame; the slider steps by frames too
  if (!on || e.ctrlKey || e.metaKey || e.altKey) return;
  const tag = e.target.tagName, step = { ArrowLeft: -1, ArrowRight: 1, ArrowDown: -1, ArrowUp: 1, PageDown: -10, PageUp: 10 }[e.key];
  if (e.target.id === "t") { if (step) { e.preventDefault(); seek(t + step / on.fps); } return; }
  if (/^(INPUT|SELECT|TEXTAREA)$/.test(tag)) return;
  if (e.key === " " && !/^(BUTTON|A)$/.test(tag)) { e.preventDefault(); play(!playing); }
  else if ((e.key === "ArrowLeft" || e.key === "ArrowRight") && !/^(BUTTON|A)$/.test(tag)) { e.preventDefault(); seek(t + step / on.fps); }
  else if (e.key === "/" && $("find")?.offsetParent) { e.preventDefault(); $("find").focus(); }
});

function page() {                           // everything the embed does not have
  const dark = () => root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  const themed = () => { $("theme").dataset.now = dark() ? "dark" : "light"; $("theme").setAttribute("aria-label", dark() ? "Switch to the light theme" : "Switch to the dark theme"); };
  $("theme").onclick = () => { const to = dark() ? "light" : "dark"; delete root.dataset.theme;
    try { if (dark() === (to === "dark")) localStorage.removeItem("flexicon-theme"); else { root.dataset.theme = to; localStorage.setItem("flexicon-theme", to); } } catch { root.dataset.theme = to; }
    themed(); };
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", themed); themed();
  $("credit").textContent = catalog.credit; for (const e of catalog.exercises) { let g = [...$("pick").children].find((o) => o.label === e.group); if (!g) $("pick").append(g = el("optgroup", { label: e.group })); g.append(new Option(e.title, e.id)); }
  if (catalog.planned.length) { const g = el("optgroup", { label: "Not made yet" }); $("pick").append(g); for (const p of catalog.planned) g.append(new Option(p.title, p.id)); }
  const go = (id) => { location.hash = id; }, near = (d) => { const all = catalog.exercises, i = all.findIndex((e) => e.id === $("pick").value); go(all[(i + d + all.length) % all.length].id); };
  $("pick").onchange = (e) => go(e.target.value); $("prev").onclick = () => near(-1); $("next").onclick = () => near(1);
  $("find").oninput = list; list();
  $("find").closest("nav").addEventListener("keydown", (e) => {   // up and down walk the list, Enter in the box opens the first match
    const links = [...$("list").querySelectorAll("a")], i = links.indexOf(document.activeElement), box = e.target === $("find");
    if (box && e.key === "Enter" && links[0]) go(links[0].hash.slice(1));
    else if (box && e.key === "Escape" && $("find").value) { e.preventDefault(); $("find").value = ""; list(); }
    else if ((box || i >= 0) && (e.key === "ArrowDown" || e.key === "ArrowUp")) { const to = e.key === "ArrowDown" ? links[i + 1] : i > 0 ? links[i - 1] : $("find"); if (to) { e.preventDefault(); to.focus(); } }
  });
  if (navigator.clipboard) { let back; $("share").hidden = false; $("share").onclick = async () => { const u = new URL(location.href); u.hash = $("pick").value;
    try { await navigator.clipboard.writeText(u.href); $("share").textContent = "Link copied"; } catch { $("share").textContent = "The link could not be copied"; }
    clearTimeout(back); back = setTimeout(() => { $("share").textContent = "Copy link"; }, 2500); }; }
  figure.ctl.addEventListener("start", () => { pressed(-1); $("hint").hidden = true; });
  addEventListener("hashchange", () => open(location.hash.slice(1)));
}

try {
  if (base.origin !== location.origin) throw new Error("data must come from the same site");
  const [c, meta, glb] = await Promise.all([get("catalog.json", "json"), get("model/meta.json", "json"), get("model/figure.glb", "arrayBuffer")]);
  catalog = c; const taken = new Set(); catalog.planned = (c.planned ?? []).map((p) => { let id = slug(p.title); while (taken.has(id)) id += "_2"; taken.add(id); return { ...p, id }; }); figure = new Figure($("c"), meta); await figure.load(glb);
  new ResizeObserver(() => { const r = $("c").parentElement.getBoundingClientRect(); if (r.width && r.height) figure.size(r.width, r.height); }).observe($("c").parentElement);
  if (!embed) page();
  await pick(embed ? q.get("e") : location.hash.slice(1)); $("wait")?.remove(); play(playing); if ($("hint")) $("hint").hidden = false; document.body.dataset.ready = "1";
  const loop = (now) => { const dt = Math.min((now - last) / 1000, .1); last = now; if (playing) t = (t + dt * (slow ? .5 : 1)) % on.duration; shown(); figure.seek(t); figure.draw(); requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
} catch (e) { fail(e); }
