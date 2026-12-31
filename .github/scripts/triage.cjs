// Answers a new correction or review: which exercise it is about, what is already known, and what is still missing.
const { execFileSync } = require("child_process"), fs = require("fs");
const { parseForm, findExercise } = require("./feedback.cjs");
const ev = JSON.parse(fs.readFileSync(process.env.GITHUB_EVENT_PATH, "utf8")), issue = ev.issue, repo = process.env.GITHUB_REPOSITORY;
const gh = (...a) => execFileSync("gh", a, { encoding: "utf8", stdio: ["ignore", "pipe", "inherit"] });
const labels = issue.labels.map((l) => l.name), kind = labels.includes("review") ? "review" : labels.includes("correction") ? "correction" : null;
if (!kind || issue.pull_request) process.exit(0);

const form = parseForm(issue.body), x = findExercise(form["exercise"]), MARK = "<!-- flexicon-triage -->", [owner, name] = repo.split("/");
const lines = [MARK];
if (!x) lines.push("No exercise with this name or id is in the catalogue. Edit the **Exercise** field to the id at the end of the viewer's address, for example `goblet_squat`.");
else {
  lines.push(`This is about **${x.title}** (\`${x.id}\`): [see it](https://${owner.toLowerCase()}.github.io/${name}/#${x.id}) · [its record](https://github.com/${repo}/blob/main/exercises/${x.id}.json).`);
  if (x.open.length) lines.push("", "Already listed as known faults:", ...x.open.map((o) => `- ${o}`));
  if (kind === "correction" && !form["source"]) lines.push("", "No source is given. A study, book or page that shows it, or what you do for a living, makes it quicker to check.");
  lines.push("", "Thank you. A maintainer checks this against sources before anything changes.",
    kind === "review" ? "Maintainer: after checking the qualification, comment `/accept` to record this review." : "Maintainer: comment `/accept <one sentence>` to list that sentence as a known fault of the exercise.");
}
const body = lines.join("\n"), mine = JSON.parse(gh("api", `repos/${repo}/issues/${issue.number}/comments`, "--paginate")).find((c) => c.body.startsWith(MARK));
if (mine) gh("api", "-X", "PATCH", `repos/${repo}/issues/comments/${mine.id}`, "-f", `body=${body}`);
else gh("api", "-X", "POST", `repos/${repo}/issues/${issue.number}/comments`, "-f", `body=${body}`);
