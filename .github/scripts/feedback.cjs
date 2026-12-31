// Reads the project's issue forms and makes the changes a maintainer accepts. Used by triage.yml and accept.yml, and
// tested by test.cjs beside it. Everything written by the person who opened an issue is data: it is never run, and it
// goes into the catalogue only through the fields below, cut to one line and checked.
const fs = require("fs"), path = require("path");
const ROOT = path.join(__dirname, "..", "..");
const VERDICT = { "no fault": "ok", "small fault": "minor", "wrong": "wrong" };

// "### Heading\n\nvalue" blocks of an issue form, by heading in lower case; "_No response_" is empty
function parseForm(body) {
  const out = {};
  for (const part of String(body || "").replace(/\r/g, "").split(/^### /m).slice(1)) {
    const at = part.indexOf("\n"), value = (at < 0 ? "" : part.slice(at + 1)).trim();
    out[(at < 0 ? part : part.slice(0, at)).trim().toLowerCase()] = value === "_No response_" ? "" : value;
  }
  return out;
}

function records() {
  return fs.readdirSync(path.join(ROOT, "exercises")).filter((f) => f.endsWith(".json")).map((f) => JSON.parse(fs.readFileSync(path.join(ROOT, "exercises", f), "utf8")));
}

// The exercise an issue is about: its id, an address of the viewer that ends in #id, or its title
function findExercise(text, all = records()) {
  const t = String(text || "").trim(), hash = t.match(/#([a-z0-9_]{2,60})\s*$/), id = (hash ? hash[1] : t).toLowerCase();
  return all.find((x) => x.id === id) || all.find((x) => x.title.toLowerCase() === t.toLowerCase()) || null;
}

// One plain line for the catalogue: no markup, no line breaks, no addresses, at most 300 characters
function line(text, max = 300) {
  const s = String(text || "").replace(/[<>`]/g, "").replace(/\s+/g, " ").trim();
  return /https?:\/\//i.test(s) ? "" : s.slice(0, max);
}

function save(x) {
  fs.writeFileSync(path.join(ROOT, "exercises", x.id + ".json"), JSON.stringify(x, null, 2) + "\n");
}

// A correction the maintainer accepted: the maintainer's own sentence joins the known faults
function acceptCorrection(x, sentence) {
  const s = line(sentence);
  if (!s) throw new Error("write the fault to list after /accept, as one plain sentence without addresses");
  if (!x.open.includes(s)) x.open.push(s);
  return `List a known fault of ${x.title}`;
}

// A review by a person the maintainer accepted. The verdict comes from the form; the name and the qualification are
// cut to one line. The maintainer checks the qualification before writing /accept.
function acceptReview(x, form, issue, today) {
  const verdict = VERDICT[(form["verdict"] || "").toLowerCase()];
  if (!verdict) throw new Error("the form has no verdict");
  const name = line(form["name to show"], 80) || (/\[bot\]$/.test(issue.user) ? "Name not given" : line(issue.user, 80)), role = line(form["your profession or qualification"], 120);
  if (!role) throw new Error("the form has no profession or qualification");
  x.reviews.push({ date: today, by: "person", name, role, verdict, issue: issue.number });
  return `Record a review of ${x.title} by a person`;
}

// A request the maintainer accepted: the exercise joins the list of those not made yet, under the maintainer's title
// if one is given after /accept, else under the name in the form.
function acceptRequest(form, sentence, all = records()) {
  const title = line(sentence, 80) || line(form["exercise"], 80), file = path.join(ROOT, "planned.json");
  if (title.length < 3) throw new Error("the request has no name; write it after /accept");
  const same = (t) => t.toLowerCase() === title.toLowerCase(), planned = JSON.parse(fs.readFileSync(file, "utf8"));
  if (all.some((x) => same(x.title))) throw new Error(`${title} already has a figure`);
  if (planned.some((p) => same(p.title))) throw new Error(`${title} is already on the list of exercises not made yet`);
  planned.push({ title, catalogs: {} }); planned.sort((a, b) => a.title.toLowerCase() < b.title.toLowerCase() ? -1 : 1);
  fs.writeFileSync(file, "[\n" + planned.map((p) => "  " + JSON.stringify(p).replace(/":/g, '": ').replace(/,"/g, ', "')).join(",\n") + "\n]\n");
  return `List ${title} as an exercise to make`;
}

module.exports = { acceptRequest,  parseForm, findExercise, line, save, acceptCorrection, acceptReview, records, ROOT };
