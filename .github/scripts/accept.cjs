// A maintainer wrote "/accept ..." on a correction or a review: make the change on a branch and say where to open the pull request.
const { execFileSync } = require("child_process"), fs = require("fs");
const { parseForm, findExercise, acceptCorrection, acceptReview, acceptRequest, save } = require("./feedback.cjs");
const ev = JSON.parse(fs.readFileSync(process.env.GITHUB_EVENT_PATH, "utf8")), issue = ev.issue, repo = process.env.GITHUB_REPOSITORY;
const run = (cmd, ...a) => execFileSync(cmd, a, { encoding: "utf8", stdio: ["ignore", "pipe", "inherit"] });
const say = (body) => run("gh", "api", "-X", "POST", `repos/${repo}/issues/${issue.number}/comments`, "-f", `body=${body}`);
try {
  const labels = issue.labels.map((l) => l.name), form = parseForm(issue.body), sentence = ev.comment.body.replace(/^\s*\/accept\b/, "");
  const asked = labels.includes("new exercise"), x = asked ? null : findExercise(form["exercise"]);
  if (!asked && !x) throw new Error("the Exercise field does not name an exercise in the catalogue");
  const what = asked ? acceptRequest(form, sentence) : labels.includes("review") ? acceptReview(x, form, { number: issue.number, user: issue.user.login }, new Date().toISOString().slice(0, 10))
    : labels.includes("correction") ? acceptCorrection(x, sentence) : null;
  if (!what) throw new Error("this issue is neither a correction nor a review");
  if (x) save(x); run("python3", "tools/validate.py"); run("python3", "tools/build.py", "--status-only");
  const branch = `feedback/issue-${issue.number}`;
  run("git", "config", "user.name", "github-actions[bot]"); run("git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com");
  run("git", "checkout", "-B", branch); run("git", "add", "exercises", "planned.json", "STATUS.md", "README.md"); run("git", "commit", "-m", `${what}\n\nFrom issue #${issue.number}.`); run("git", "push", "--force", "origin", branch);
  const q = encodeURIComponent;
  say(`The change is on the branch \`${branch}\`. [Open the pull request](https://github.com/${repo}/compare/main...${q(branch)}?expand=1&title=${q(what)}&body=${q("Closes #" + issue.number)}) and merge it when the check has passed.`);
} catch (e) { say(`Not accepted: ${String(e.message).split("\n")[0].slice(0, 300)}.`); process.exit(1); }
