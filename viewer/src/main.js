// The page and the embeddable view. Embed: embed.html?e=<exercise id>&theme=dark&data=<folder on the same site>
// Every element the embed does not have is optional here, so an older embed.html keeps working with this file.
import { Figure, ROLE } from "./figure.js";
import { glasses, inSeason } from "./newyear.js";
import { MUSCLES, TYPES, filtered, fits, muscleGroups, sections, stretched } from "./browse.js";
const $ = (id) => document.getElementById(id), q = new URLSearchParams(location.search), embed = document.body.dataset.mode === "embed", root = document.documentElement;
const el = (tag, props, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const LABEL = { drives: "Main work", assists: "Helping", holds: "Steadying", stretched: "Stretched" };
const MARK = { good: ["is-good", "m-dot"], warn: ["is-warn", "m-tri"], bad: ["is-bad", "m-dia"], info: ["is-info", "m-ring"] };
const VIEW_MARK = { ready: "good", faults: "warn", redraw: "bad" };
const base = new URL((q.get("data") ?? "./").replace(/\/?$/, "/"), location.href);
if (q.get("theme")) root.dataset.theme = q.get("theme") === "dark" ? "dark" : "light";
let playing = !matchMedia("(prefers-reduced-motion: reduce)").matches, slow = false, t = 0, last = 0, on = null, side = 0, catalog, figure, asked = 0, clock = "", only = null, need = 2, wanted = "", shownX = null, mix = null;   // need: frames still to draw while nothing moves

const play = (v) => { playing = v; need = 2; const b = $("play"); (b.querySelector("span") ?? b).textContent = v ? "Pause" : "Play"; b.dataset.playing = v ? "1" : "0"; };
const get = async (path, kind) => { const r = await fetch(new URL(path, base)); if (!r.ok) throw new Error(`${path}: ${r.status}`); return r[kind](); };
const items = (id, texts) => $(id).replaceChildren(...texts.map((x) => el("li", {}, x)));
const current = (a, now, kind = "page") => { if (now) a.setAttribute("aria-current", kind); else a.removeAttribute("aria-current"); };
const mark = (kind) => el("span", { className: `m ${MARK[kind][1]} ${MARK[kind][0]}` });
function link(url) { const a = document.createElement("a"), u = new URL(url); a.href = /^https?:$/.test(u.protocol) ? u.href : "#"; a.textContent = u.hostname.replace(/^www\./, "") + (u.pathname + u.search).slice(0, 80); a.rel = "noopener nofollow"; return a; }
const views = () => { const [a, e, ...r] = on.camera; return [on.camera, [0, 8, ...r], [a < 0 ? -90 : 90, 8, ...r], [180, 8, ...r]]; };

// The player: time, the four views, the two checked positions
function seek(x) { if (on) { need = 2; play(false); t = Math.min(Math.max(x, 0), on.duration); } }
function shown() {
  const p = t / on.duration, s = $("t"), text = `${t.toFixed(1)} / ${on.duration.toFixed(1)} s`; s.value = p; s.style.setProperty("--p", p);
  if (text !== clock) { clock = text; if ($("time")) $("time").textContent = text; }
  const say = `${t.toFixed(1)} of ${on.duration.toFixed(1)} seconds`; if (!playing && s.getAttribute("aria-valuetext") !== say) s.setAttribute("aria-valuetext", say);   // not while it plays: a reader would speak every change
}
const pressed = (i) => { for (const b of document.querySelectorAll("[data-v]")) b.setAttribute("aria-pressed", +b.dataset.v === i); };
function look(i) { if (on) { const v = views(); side = ((i % v.length) + v.length) % v.length; figure.view(v[side]); pressed(side); need = 2; } }
function colour(role) {                     // one role only, or all of them
  only = role; need = 2; figure.roles(role ? { [role]: on.use[role] } : on.use);
  if ($("roles")) { $("roles").toggleAttribute("data-only", !!role); for (const b of $("roles").querySelectorAll("button")) b.setAttribute("aria-pressed", b.dataset.role === role); }
}

// A sequence: the step that is on now gives the figure its colours and the page its muscles
let stage = -1; const known = (id) => catalog.exercises.find((e) => e.id === id);
function muscles(x) {
  $("roles").removeAttribute("data-only");
  $("roles").replaceChildren(...Object.keys(LABEL).filter((r) => x.muscle_names[r]).map((r) => {
    const i = el("b", {}, LABEL[r]), b = el("button", { type: "button", className: "role" }, i, el("span", { className: "sr" }, ": "), el("span", {}, x.muscle_names[r]));
    i.style.background = `rgb(${ROLE[r]})`; b.dataset.role = r; b.setAttribute("aria-pressed", "false"); b.onclick = () => { if (on) colour(only === r ? null : r); }; return el("li", {}, b); }));
}
function steps() {                          // the buttons of a sequence, one for each step
  const box = $("steps"); stage = -1; if (!box) return; box.hidden = !on?.steps; if (!on?.steps) { box.replaceChildren(); return; }
  box.replaceChildren(...on.steps.map((s, i) => { const x = known(s.exercise), b = el("button", { type: "button" }, x.title, el("small", {}, [x.also_called?.[0], s.breath && `breathe ${s.breath}`].filter(Boolean).join(" · ")));
    b.onclick = () => seek((on.steps[i + 1]?.time ?? on.duration) - .2); return el("li", {}, b); }));
}
function stepNow() {
  if (!on?.steps) return; let i = on.steps.findLastIndex((s) => t >= s.time); if (i < 0) i = 0; if (i === stage) return;
  stage = i; const x = known(on.steps[i].exercise); on.use = x.muscles; only = null; figure.roles(on.use); if (embed) return;
  muscles(x); for (const [k, b] of [...$("steps").querySelectorAll("button")].entries()) { current(b, k === i, "step"); if (k === i) { const row = $("steps"); if (row.scrollWidth > row.clientWidth) row.scrollTo({ left: b.parentElement.offsetLeft - row.offsetLeft - 12, behavior: "smooth" }); } }
}

const ICON = { good: "M5 12.5l4.5 4.5L19 7.5", warn: "M12 6v7.5M12 17.6v.1", bad: "M7 7l10 10M17 7L7 17", info: "M7 12h10" };
function facts(rows) {                      // [label, what is found, kind, a line below it, a bar of checks]
  $("status").replaceChildren(...rows.map(([name, found, kind = "info", more, bar]) => {
    const icon = el("span", { className: `state ${MARK[kind][0]}` }); icon.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${ICON[kind]}"/></svg>`;
    return el("div", {}, icon, el("dt", {}, name), el("dd", {}, found, ...(bar ? [bar] : []), ...(more ? [el("small", {}, more)] : []))); }));
}
const ALL = 17;                             // model checks made on a figure
const meter = (passed) => { const m = el("span", { className: "meter" }); m.setAttribute("aria-hidden", "true"); for (let i = 0; i < ALL; i++) m.append(el("i", { className: i < passed ? "on" : "" })); return m; };
function tags(x) {                         // the equipment and the muscle groups under the name; each one filters the list by itself
  const tag = (name, value) => { const b = el("button", { type: "button", title: `Show all: ${value}` }, value); b.onclick = () => { for (const k of ["type", "muscle", "bench"]) choose(k, k === name ? value : ""); $("find").value = ""; list(); $("list").scrollTop = 0; if ($("browse").offsetParent) browse(true); }; return b; };
  $("group").replaceChildren(tag("type", x.group), ...muscleGroups(x).map((m) => tag("muscle", m)));
}
function describe(x) {
  shownX = x; feedback(false, true);
  $("name").textContent = x.title; $("also").textContent = x.also_called?.length ? `Also called ${x.also_called.join(", ")}` : ""; tags(x); $("movement").textContent = x.movement; document.title = `${x.title} · Flexicon`;
  muscles(x);
  const review = x.reviews.at(-1), said = { ok: "no fault found", minor: "small fault", wrong: "objection" }, failed = x.checks.failed;
  facts([
    ["3D figure", x.status.view_text, VIEW_MARK[x.status.view]],
    ["Sources", x.status.verification_text, { agree: "good", unconfirmed: "warn" }[x.status.verification], x.sources.length && `${x.sources.length} ${x.sources.length === 1 ? "page" : "pages"} compared`],
    ["Last review", review ? `${review.by === "person" ? "Person" : "AI model"}: ${said[review.verdict]}${review.answer ? ", not upheld" : ""} ` : "Needs a second review", !review ? "warn" : review.answer ? "info" : { ok: "good", minor: "warn", wrong: "bad" }[review.verdict], review?.date],
    ["Model checks", !x.checks.passed ? "Made from checked poses" : failed.length ? `${x.checks.passed} of ${ALL} passed` : `All ${ALL} passed`, !x.checks.passed ? "info" : failed.length ? "warn" : "good", failed.length && `Failed: ${failed.join(", ")}`, x.checks.passed && meter(x.checks.passed)]]);
  for (const k of ["open", "disputed"]) { $(k + "box").hidden = !x[k].length; items(k, x[k]); }
  $("faults").textContent = x.open.length === 1 ? "1 known fault" : `${x.open.length} known faults`;
  $("disputedbox").firstElementChild.textContent = x.verification === "unconfirmed" ? "Not confirmed" : "Where sources disagree";
  items("sources", x.sources.length ? x.sources.map((s) => link(s.url)) : ["None found"]); $("sources").toggleAttribute("data-empty", !x.sources.length); $("report").hidden = true; $("fbopen").hidden = false;
  $("c").removeAttribute("aria-hidden"); $("c").setAttribute("aria-label", `3D figure doing ${x.title}. Use the view buttons or drag to turn it.`);
  $("pick").value = x.id;
  for (const a of $("list").querySelectorAll("a")) { const now = a.hash === "#" + x.id; current(a, now); if (now) a.scrollIntoView({ block: "nearest" }); }
}
// Feedback on an exercise: what is wrong, a note, and the moment and view on screen. It goes to the project's own receiver
// (the feedback-endpoint meta) when there is one, and it can always fill in the form on GitHub.
const endpoint = () => document.querySelector('meta[name="feedback-endpoint"]')?.content.trim();
let held = false;                           // the panel paused the animation, so that the moment stays the one on screen
function feedback(open, clear) {
  if (embed) return;
  if (open && playing) { play(false); held = true; } else if (!open && held) { held = false; play(true); }
  $("feedback").hidden = !open; $("fbopen").setAttribute("aria-expanded", open);
  if (clear) { $("fbsaid").textContent = ""; for (const i of $("feedback").querySelectorAll("input, textarea")) { if (i.type === "checkbox" || i.type === "radio") i.checked = false; else i.value = ""; } }
  if (open) { const own = !!endpoint(); $("fbsend").hidden = !own; $("fbhow").hidden = own; $("fbgit").textContent = own ? "Send on GitHub instead" : "Send on GitHub"; $("fbgit").classList.toggle("quiet", own); collected(); $("feedback").scrollIntoView({ block: "nearest" }); }
}
function collected() {                      // what is filled in right now, with the moment and the view
  const x = shownX; if (!x || !on) return null;
  const q = encodeURIComponent, kinds = [...$("feedback").querySelectorAll(".kinds input:checked")].map((i) => i.value), note = $("fbnote").value.trim();
  const view = document.querySelector("[data-v][aria-pressed=true]")?.textContent ?? "turned by hand", at = `${t.toFixed(1)} s of ${on.duration.toFixed(1)} s, ${view.toLowerCase()}`;
  $("fbat").textContent = `Sent with the report: where the animation is now (${t.toFixed(1)} s, ${view.toLowerCase()}).`;
  const text = [kinds.join(", "), note, `Seen at ${at}.`].filter(Boolean).join("\n\n");
  $("fbgit").href = `${catalog.home}/issues/new?template=correction.yml&title=${q("Correction: " + x.title)}&exercise=${q(x.id)}${kinds[0] ? "&kind=" + q(kinds[0]) : ""}&wrong=${q(text)}`;
  return { exercise: x.id, kinds, note, moment: +t.toFixed(1), duration: on.duration, view, website: $("fbtrap").value, version: catalog.version };
}
async function feedbackSend() {
  const what = collected(), said = $("fbsaid"); if (!what) return;
  if (!what.kinds.length && !what.note) { said.textContent = "A report needs a tick or a line of text."; return; }
  $("fbsend").disabled = true; said.textContent = "Sending…";
  try {
    const r = await fetch(endpoint(), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(what) });
    if (!r.ok) throw new Error((await r.json().catch(() => ({}))).error ?? String(r.status));
    feedback(true, true); said.textContent = "Sent. It is checked against sources before anything changes.";
  } catch (e) { said.textContent = `Not sent: ${e.message}.`; }
  $("fbsend").disabled = false;
}
// Asking for an exercise that has no figure: sent to the receiver when there is one, else the request form on GitHub opens
async function ask(title, button) {
  if (!endpoint()) { window.open(`${catalog.home}/issues/new?template=request.yml&title=${encodeURIComponent("Exercise: " + title)}&exercise=${encodeURIComponent(title)}`, "_blank", "noopener"); return; }
  button.disabled = true; const was = button.textContent; button.textContent = "Sending…";
  try {
    const r = await fetch(endpoint(), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ type: "request", title, website: "", version: catalog.version }) });
    if (!r.ok) throw new Error((await r.json().catch(() => ({}))).error ?? String(r.status));
    button.textContent = "Asked. A maintainer decides what is made next.";
  } catch (e) { button.textContent = `Not sent: ${e.message}.`; setTimeout(() => { button.textContent = was; button.disabled = false; }, 4000); }
}
// The form behind "Ask for an exercise" in the header: a name, and how it is done and a source if the visitor has them
function askFor() {
  const box = $("askbox"), said = $("asksaid"), typed = $("find").value.trim();
  $("askname").value = typed && !$("list").querySelector("a") ? typed.slice(0, 80) : ""; $("askhow").value = ""; $("asksrc").value = ""; said.textContent = ""; $("asksend").disabled = false; box.showModal(); $("askname").focus();
}
async function askSend() {
  const said = $("asksaid"), title = $("askname").value.trim(), same = (e) => e.title.toLowerCase() === title.toLowerCase(), made = catalog.exercises.find(same);
  if (title.length < 3) { said.textContent = "A request needs the name of the exercise."; $("askname").focus(); return; }
  if (made) { said.replaceChildren(`${made.title} already has a figure: `, el("a", { href: "#" + made.id, onclick: () => $("askbox").close() }, "open it"), "."); return; }
  const what = { type: "request", title, how: $("askhow").value.trim(), source: $("asksrc").value.trim(), website: $("asktrap").value, version: catalog.version }, q = encodeURIComponent;
  if (!endpoint()) { window.open(`${catalog.home}/issues/new?template=request.yml&title=${q("Exercise: " + title)}&exercise=${q(title)}&how=${q(what.how)}&source=${q(what.source)}`, "_blank", "noopener"); return; }
  $("asksend").disabled = true; said.textContent = "Sending…";
  try {
    const r = await fetch(endpoint(), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(what) });
    if (!r.ok) throw new Error((await r.json().catch(() => ({}))).error ?? String(r.status));
    said.textContent = `Sent: ${title}. A maintainer decides what is made next.`; $("askname").value = ""; $("askhow").value = ""; $("asksrc").value = "";
  } catch (e) { said.textContent = `Not sent: ${e.message}.`; }
  $("asksend").disabled = false;
}
// Exercises that are listed but have no figure yet: the page says so in place of the figure
const slug = (title) => "todo-" + title.toLowerCase().replace(/[^a-z0-9]+/g, "_").replace(/^_|_$/g, "");
function absent(p) {
  $("name").textContent = p.title; $("also").textContent = ""; $("group").replaceChildren(el("span", {}, "Not made yet")); document.title = `${p.title} · Flexicon`;
  $("movement").textContent = "This exercise has no 3D figure yet. Nothing about it has been checked here and it has no sources.";
  $("roles").replaceChildren(); $("steps").hidden = true;
  facts([["3D figure", "Not made yet"], ["Sources", "None yet"], ["Last review", "None"], ["Model checks", "None yet"]]);
  for (const k of ["open", "disputed"]) $(k + "box").hidden = true;
  shownX = null; feedback(false, true); $("fbopen").hidden = true; $("report").hidden = false;
  items("sources", ["None yet"]); $("sources").setAttribute("data-empty", ""); $("c").setAttribute("aria-hidden", "true"); $("report").textContent = "Ask for this exercise"; $("report").disabled = false; $("report").onclick = () => ask(p.title, $("report"));
  $("pick").value = p.id; for (const a of $("list").querySelectorAll("a")) { const now = a.hash === "#" + p.id; current(a, now); if (now) a.scrollIntoView({ block: "nearest" }); }
  play(false); need = 2; document.body.dataset.todo = "1";
  if (!$("none")) $("c").after(el("div", { id: "none", role: "status" }, "No 3D figure yet"));
}
async function pick(id) {
  const todo = embed ? null : catalog.planned.find((p) => p.id === id), mine = ++asked; wanted = id;
  if (todo) { if (!on) await pick(catalog.exercises[0].id); asked = mine; absent(todo); return; }
  const x = catalog.exercises.find((e) => e.id === id) ?? (embed ? null : catalog.exercises[0]);
  if (!x) throw new Error("this exercise is not in the catalogue");
  if (!embed && id && x.id !== id) $("live").textContent = `No exercise has this address. Showing ${x.title}.`;
  if (!embed) { describe(x); $("none")?.remove(); delete document.body.dataset.todo; }
  const slowly = setTimeout(() => { if (mine === asked && !$("wait")) $("c").after(el("div", { id: "wait", role: "status" }, "Loading the figure…")); }, 250);   // said only when it takes a moment
  let motion; try { motion = await get(x.motion, "json"); } finally { clearTimeout(slowly); }
  if (mine !== asked) return;
  on = { ...motion, id: x.id, use: x.muscles, camera: [...x.view, motion.reach * 1.75, ...motion.centre] }; on.view = on.camera; t = 0; side = 0; only = null; figure.open(on); mix?.(x.id); pressed(0); need = 2; steps(); stepNow();
  const at = on.checkAt ?? []; $("marks")?.replaceChildren(...(on.steps ? on.steps.slice(1).map((s) => s.time) : at).map((s) => { const i = document.createElement("i"); i.style.setProperty("--x", s / on.duration); return i; }));
  for (const [k, b] of [$("to0"), $("to1")].entries()) if (b) b.hidden = at[k] == null || !!on.steps;
  const ends = $("to0")?.parentElement; if (ends && !embed) ends.style.display = on.steps ? "none" : "";
  $("wait")?.remove();
}
let browse = () => {};                       // on narrow screens: opens and closes the list over the page
const choose = (name, value) => { want[name] = value; $("choices").querySelector(`[name=${name}]`).value = value; };
let madeOnly = false, told, hits = []; const want = { type: "", muscle: "", bench: "", sort: "" };   // hits: what the list shows, in its order; the arrows beside the picker follow it
function list() {                           // the exercises that fit the words and the choices, made or not, under their headings
  const words = $("find").value.toLowerCase().split(/\s+/).filter(Boolean), said = { ready: "no known faults", faults: "small faults listed", redraw: "needs redrawing" }, chosen = filtered(want);
  const text = (e) => (e.status ? [e.title, ...(e.also_called ?? []), e.group, ...Object.values(e.muscle_names)] : [e.title, "not made yet"]).join(" ").toLowerCase();
  const parts = sections(catalog.all.filter((e) => (!madeOnly || e.status) && fits(e, want) && words.every((w) => text(e).includes(w))), want.sort), rows = []; hits = parts.flatMap(([, es]) => es);
  $("count").textContent = `${hits.length} of ${catalog.all.length}`; clearTimeout(told); told = setTimeout(() => { $("live").textContent = hits.length === 1 ? "1 exercise found" : `${hits.length} exercises found`; }, 600);
  for (const [head, es] of parts) {
    rows.push(el("h3", {}, head, el("span", {}, String(es.length))));
    for (const e of es) {
      const on = e.status ? [...muscleGroups(e)].sort((a, b) => (b === want.muscle) - (a === want.muscle)) : [], names = on.join(", ").toLowerCase(), a = el("a", { href: "#" + e.id, className: e.status ? "" : "later" }, tile(on[0], on.length && stretched(e, on[0])), el("span", {}, e.title, ...(on.length ? [el("small", {}, names[0].toUpperCase() + names.slice(1))] : [])),
        ...(e.status && e.status.view !== "faults" ? [mark(VIEW_MARK[e.status.view])] : []), el("span", { className: "sr" }, ", " + (e.status ? said[e.status.view] ?? e.status.view_text : "not made yet")));
      current(a, e.id === $("pick").value); rows.push(a);
    }
  }
  const wanted = $("find").value.trim(), more = el("button", { type: "button", className: "askfor" }, `Ask for “${wanted.slice(0, 60)}”`); more.onclick = () => ask(wanted.slice(0, 80), more);
  $("list").replaceChildren(...(rows.length ? rows : [el("p", { className: "none" }, chosen ? `No exercise matches ${wanted ? `“${wanted}” and ` : ""}these filters.` : `No exercise matches “${wanted}”.`), ...(wanted.length >= 3 && !madeOnly && !chosen ? [more] : [])]));
  for (const s of $("choices").querySelectorAll("select")) s.toggleAttribute("data-set", !!s.value && s.name !== "sort");
  $("map").toggleAttribute("data-on", !!want.muscle); for (const p of $("map").querySelectorAll("[data-m]")) p.toggleAttribute("data-on", p.dataset.m === want.muscle);
  $("clear").hidden = $("onlymade").hidden = !chosen; $("made").hidden = chosen;   // a filter shows only exercises with a figure, so that button has nothing to add
  $("browse").toggleAttribute("data-set", chosen || !!words.length); $("browse").setAttribute("aria-label", chosen || words.length ? "Search and filter the exercises. The list is narrowed" : "Search and filter the exercises");
}
const tile = (m, blue) => { const s = el("span", { className: "tile" }); if (m) s.style.backgroundImage = `var(--tile-${MUSCLES.indexOf(m)}${blue ? "s" : ""})`; return s; };
function tiles() {                          // one small picture for each muscle group: the body map, cut out round that muscle. As images, so that the browser draws each only once
  const box = (p) => { const n = p.getAttribute("d").match(/-?[\d.]+/g).map(Number), x = n.filter((_, k) => k % 2 === 0), y = n.filter((_, k) => k % 2); const l = Math.min(...x), t = Math.min(...y); return { x: l, y: t, width: Math.max(...x) - l, height: Math.max(...y) - t }; };   // read from the path: on a phone the map is not laid out yet
  const sides = [...$("map").children], css = getComputedStyle(root), part = css.getPropertyValue("--track"), line = css.getPropertyValue("--stage");
  MUSCLES.forEach((m, i) => {
    const own = (g) => [...g.querySelectorAll("[data-m]")].filter((p) => p.dataset.m === m), size = (g) => own(g).reduce((n, p) => { const b = box(p); return n + b.width * b.height; }, 0), g = size(sides[1]) > size(sides[0]) ? sides[1] : sides[0];   // the side that shows more of it
    const b = box(own(g)[0]), w = Math.max(40, b.width * 1.25, b.height * 1.2), y = Math.max(b.y + b.height / 2 - w / 2, box(g.querySelector(".body")).y - 3);
    for (const [end, lit] of [["", `rgb(${ROLE.drives})`], ["s", `rgb(${ROLE.stretched})`]]) { const draw = [...g.querySelectorAll("path")].map((p) => `<path d="${p.getAttribute("d")}" ${p.dataset.m ? `fill="${p.dataset.m === m ? lit : part}" stroke="${line}" stroke-width=".8"` : `fill="${part}" opacity=".45"`}/>`).join("");
    root.style.setProperty(`--tile-${i}${end}`, `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="72" height="72" viewBox="${(b.x + b.width / 2 - w / 2).toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${w.toFixed(1)}">${draw}</svg>`)}")`); }
  });
}
function choices() {                        // the filters, each with how many exercises it has; the sort order
  const made = catalog.exercises, count = (test) => made.filter(test).length, fill = (name, first, options) => { const s = $("choices").querySelector(`[name=${name}]`); s.append(new Option(first, ""), ...options.filter(([, , n]) => n !== 0).map(([value, label, n]) => new Option(n == null ? label : `${label} (${n})`, value))); s.onchange = () => { want[name] = s.value; list(); $("list").scrollTop = 0; }; };
  fill("type", "Equipment", TYPES.map((x) => [x, x, count((e) => e.group === x)]));
  fill("muscle", "Muscle", MUSCLES.map((x) => [x, x, count((e) => muscleGroups(e).includes(x))]));
  fill("bench", "Bench", [["yes", "With a bench", count((e) => e.equipment.includes("bench"))], ["no", "No bench", count((e) => !e.equipment.includes("bench"))]]);
  fill("sort", "Sort: A to Z", [["type", "Sort: equipment"], ["muscle", "Sort: muscle"]]);
  $("clear").onclick = () => { for (const k of ["type", "muscle", "bench"]) choose(k, ""); list(); $("choices").querySelector("select").focus(); };
  const map = $("map"), near = (e) => {     // the muscle under the pointer, or the nearest one: some are only a few pixels wide
    for (const r of [0, 4, 8, 13]) for (let a = 0; a < (r ? 8 : 1); a++) { const p = document.elementFromPoint(e.clientX + r * Math.cos(a * Math.PI / 4), e.clientY + r * Math.sin(a * Math.PI / 4))?.closest("#map [data-m]"); if (p) return p.dataset.m; }
    return ""; };
  const hint = (m) => { for (const p of map.querySelectorAll("[data-m]")) p.toggleAttribute("data-near", p.dataset.m === m); };
  map.onpointermove = (e) => hint(near(e)); map.onpointerleave = () => hint("");
  map.onclick = (e) => { const m = near(e); if (m) { choose("muscle", want.muscle === m ? "" : m); list(); $("list").scrollTop = 0; } };
}
const fail = (e) => { let w = $("wait"); if (!w) { w = el("div", { id: "wait" }); $("c").after(w); } w.setAttribute("role", "alert"); w.dataset.error = "1"; w.textContent = "The 3D figure could not be shown: " + e.message;
  const again = el("button", { type: "button" }, "Try again"); again.onclick = () => { if (!figure || !catalog) return location.reload(); w.removeAttribute("data-error"); w.setAttribute("role", "status"); w.textContent = "Loading the figure…"; open(wanted); }; w.append(again); };
const open = (id) => pick(id).catch(fail);

$("play").onclick = () => play(!playing);
$("slow").onclick = () => { slow = !slow; $("slow").setAttribute("aria-pressed", slow); };
$("turn").onclick = () => look(side + 1);
$("t").oninput = (e) => { if (on) { need = 2; play(false); t = e.target.value * on.duration; } };
for (const b of document.querySelectorAll("[data-v]")) b.onclick = () => look(+b.dataset.v);
for (const [k, b] of [$("to0"), $("to1")].entries()) if (b) b.onclick = () => seek(on?.checkAt?.[k] ?? 0);
addEventListener("keydown", (e) => {        // Space plays, the arrows step one frame; the slider steps by frames too
  if (!on || document.body.dataset.todo || e.ctrlKey || e.metaKey || e.altKey) return;
  const tag = e.target.tagName, step = { ArrowLeft: -1, ArrowRight: 1, ArrowDown: -1, ArrowUp: 1, PageDown: -10, PageUp: 10 }[e.key];
  if (e.target.id === "t") { if (step) { e.preventDefault(); seek(t + step / on.fps); } return; }
  if (/^(INPUT|SELECT|TEXTAREA)$/.test(tag)) return;
  if (e.key === " " && !/^(BUTTON|A)$/.test(tag)) { e.preventDefault(); play(!playing); }
  else if ((e.key === "ArrowLeft" || e.key === "ArrowRight") && !/^(BUTTON|A)$/.test(tag)) { e.preventDefault(); seek(t + step / on.fps); }
});

function page() {                           // everything the embed does not have
  const dark = () => root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  const themed = () => { $("theme").dataset.now = dark() ? "dark" : "light"; $("theme").setAttribute("aria-label", dark() ? "Switch to the light theme" : "Switch to the dark theme"); tiles(); };
  $("theme").onclick = () => { const to = dark() ? "light" : "dark"; delete root.dataset.theme;
    try { if (dark() === (to === "dark")) localStorage.removeItem("flexicon-theme"); else { root.dataset.theme = to; localStorage.setItem("flexicon-theme", to); } } catch { root.dataset.theme = to; }
    themed(); };
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", themed); themed();
  $("credit").textContent = catalog.credit; for (const e of catalog.all) $("pick").append(new Option(e.status ? e.title : e.title + " · not made yet", e.id));
  const go = (id) => { location.hash = id; }, near = (d) => { const some = hits.filter((e) => e.status), all = some.length ? some : catalog.all.filter((e) => e.status), i = all.findIndex((e) => e.id === $("pick").value); go(all[i < 0 ? (d > 0 ? 0 : all.length - 1) : (i + d + all.length) % all.length].id); };
  $("pick").onchange = (e) => go(e.target.value); $("prev").onclick = () => near(-1); $("next").onclick = () => near(1);
  $("askbox").addEventListener("input", () => { $("asksaid").textContent = ""; });
  $("askopen").onclick = askFor; $("asksend").onclick = askSend; $("askclose").onclick = () => $("askbox").close();
  $("fbopen").onclick = () => feedback($("feedback").hidden); $("feedback").addEventListener("input", collected); $("fbsend").onclick = feedbackSend;
  for (const ev of ["pointerdown", "focus", "click"]) $("fbgit").addEventListener(ev, collected);   // the moment is read when the link is used
  choices(); $("find").oninput = list; $("made").onclick = () => { madeOnly = !madeOnly; $("made").setAttribute("aria-pressed", madeOnly); list(); }; list();
  const nav = $("find").closest("nav"); browse = (v) => {      // on narrow screens the search and the list open over the page
    if (v === nav.hasAttribute("data-open")) return; nav.toggleAttribute("data-open", v); document.body.toggleAttribute("data-browse", v); $("browse").setAttribute("aria-expanded", v);
    if (v) { $("find").focus(); $("list").querySelector("[aria-current]")?.scrollIntoView({ block: "center" }); } else $("browse").focus({ preventScroll: true }); };
  $("browse").onclick = () => browse(!nav.hasAttribute("data-open"));
  $("list").addEventListener("click", (e) => { if (e.target.closest("a") && nav.hasAttribute("data-open")) browse(false); });
  nav.addEventListener("keydown", (e) => { if (e.key === "Escape" && nav.hasAttribute("data-open") && !(e.target === $("find") && $("find").value)) { e.preventDefault(); browse(false); } });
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
  const top = $("top"), far = () => { top.hidden = scrollY < 400 && $("list").scrollTop < 400; };   // back to the top of the page and of the list
  addEventListener("scroll", far, { passive: true }); $("list").addEventListener("scroll", far, { passive: true });
  top.onclick = () => { const how = matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"; scrollTo({ top: 0, behavior: how }); $("list").scrollTo({ top: 0, behavior: how }); ($("find").offsetParent ? $("find") : $("pick")).focus({ preventScroll: true }); };
  addEventListener("hashchange", () => { browse(false); open(location.hash.slice(1)); });
}

try {
  if (base.origin !== location.origin) throw new Error("data must come from the same site");
  const [c, meta, glb] = await Promise.all([get("catalog.json", "json"), get("model/meta.json", "json"), get("model/figure.glb", "arrayBuffer")]);
  catalog = c; const taken = new Set(); catalog.planned = (c.planned ?? []).map((p) => { let id = slug(p.title); while (taken.has(id)) id += "_2"; taken.add(id); return { ...p, id }; });
  catalog.all = [...c.exercises, ...catalog.planned].sort((a, b) => a.title.localeCompare(b.title, "en", { numeric: true, sensitivity: "base" })); figure = new Figure($("c"), meta); await figure.load(glb);
  if (!embed && inSeason(q)) mix = glasses(figure.bones.head);
  new ResizeObserver(() => { const r = $("c").parentElement.getBoundingClientRect(); if (r.width && r.height) { figure.size(r.width, r.height); need = 2; } }).observe($("c").parentElement);
  figure.ctl.addEventListener("change", () => { need = 2; });
  if (!embed) page();
  await pick(embed ? q.get("e") : location.hash.slice(1)); $("wait")?.remove(); play(playing); if ($("hint")) $("hint").hidden = false; document.body.dataset.ready = "1";
  if (!embed && shownX && (q.has("flag"))) feedback(true);
  if (!embed && q.has("ask")) askFor();       // ?ask=1 opens the form for asking for an exercise   // a link such as ?flag=1#goblet_squat opens the panel
  const loop = (now) => { const dt = Math.min((now - last) / 1000, .1); last = now; if (playing) t = (t + dt * (slow ? .5 : 1)) % on.duration;
    if (playing || need > 0) { need--; stepNow(); shown(); figure.seek(t); figure.draw(); }   // nothing is drawn while nothing changes
    requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
} catch (e) { fail(e); }
