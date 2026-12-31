// node .github/scripts/test.cjs : checks the reading of issue forms and the two accepted changes
const assert = require("assert"), f = require("./feedback.cjs");
const body = "### Exercise\n\ngoblet_squat\n\n### What is wrong?\n\nThe movement, The muscles\n\n### What is wrong, and at which moment?\n\nKnees cave in.\n\nSeen at 1.5 s.\n\n### What should it be?\n\n_No response_\n\n### Source\n\n_No response_\n";
const form = f.parseForm(body);
assert.equal(form["exercise"], "goblet_squat"); assert.equal(form["source"], ""); assert.ok(form["what is wrong, and at which moment?"].includes("Seen at 1.5 s."));
const all = [{ id: "goblet_squat", title: "Goblet squat", open: [], reviews: [] }];
assert.equal(f.findExercise("goblet_squat", all).id, "goblet_squat"); assert.equal(f.findExercise("Goblet Squat", all).id, "goblet_squat");
assert.equal(f.findExercise("https://example.org/viewer/#goblet_squat", all).id, "goblet_squat"); assert.equal(f.findExercise("../../etc/passwd", all), null); assert.equal(f.findExercise("", all), null);
assert.equal(f.line("  two\nlines <b>and</b> `code`  "), "two lines band/b code"); assert.equal(f.line("see http://example.org"), ""); assert.equal(f.line("x".repeat(400)).length, 300);
const x = JSON.parse(JSON.stringify(all[0]));
f.acceptCorrection(x, " The knees cave in at the bottom.\nmore"); assert.deepEqual(x.open, ["The knees cave in at the bottom. more"]); f.acceptCorrection(x, "The knees cave in at the bottom. more"); assert.equal(x.open.length, 1);
assert.throws(() => f.acceptCorrection(x, "   ")); assert.throws(() => f.acceptCorrection(x, "visit https://spam.example"));
const review = f.parseForm("### Exercise\n\nGoblet squat\n\n### Your profession or qualification\n\nPhysiotherapist\n\n### Verdict\n\nSmall fault\n\n### The movement\n\n_No response_\n\n### The muscles\n\n_No response_\n\n### Name to show\n\n_No response_\n");
f.acceptReview(x, review, { number: 7, user: "someone" }, "2027-01-02");
assert.deepEqual(x.reviews, [{ date: "2027-01-02", by: "person", name: "someone", role: "Physiotherapist", verdict: "minor", issue: 7 }]);
assert.throws(() => f.acceptReview(x, { verdict: "great" }, { number: 1, user: "a" }, "2027-01-02")); assert.throws(() => f.acceptReview(x, { verdict: "Wrong" }, { number: 1, user: "a" }, "2027-01-02"));
assert.ok(f.records().length >= 43);
// a review that came through the receiver: written by the bot, with the headings the receiver writes
const sent = f.parseForm("### Exercise\n\ngoblet_squat\n\n### Your profession or qualification\n\nYoga teacher RYT-500\n\n### Verdict\n\nWrong\n\n### The movement\n\n```text\nx\n```\n\n### The muscles\n\n_No response_\n\n### Name to show\n\n_No response_\n\n### Where the qualification can be checked\n\n_No response_\n");
const y = { id: "goblet_squat", title: "Goblet squat", open: [], reviews: [] }; f.acceptReview(y, sent, { number: 9, user: "flexicon-feedback[bot]" }, "2027-01-03");
assert.deepEqual(y.reviews, [{ date: "2027-01-03", by: "person", name: "Name not given", role: "Yoga teacher RYT-500", verdict: "wrong", issue: 9 }]);
console.log("feedback scripts: all checks passed");
