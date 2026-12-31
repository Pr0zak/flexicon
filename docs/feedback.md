# How feedback reaches the catalogue

Everything ends up as a GitHub issue, so there is one queue and one history.

| Step | Where | What it does |
|---|---|---|
| Flag | **Flag this exercise** in the viewer | Collects what is wrong, a note, and the moment and view on screen |
| Send | The correction form on GitHub, filled in (needs a GitHub account); or the project's own receiver (no account) | Opens an issue with the label `correction` |
| Answer | `.github/workflows/triage.yml` | Comments which exercise it is about, the faults already listed and what is missing |
| Accept | A maintainer comments `/accept` | `.github/workflows/accept.yml` makes the change on the branch `feedback/issue-<n>` and links the pull request |
| Check | `.github/workflows/check.yml` | Validates the files, builds the site, tests the scripts |

What the author of an issue writes is treated as data. It is never run, and it reaches the catalogue only as a verdict, a name and a qualification cut to one line; a listed fault is always the maintainer's own sentence. Only the owner, members and collaborators can accept.

## Sending without an account

GitHub takes no anonymous writes, so a report without an account needs a small receiver that the project runs: it takes the report and opens the issue. The viewer is ready for one. Put its address in `viewer/index.html`:

```html
<meta name="feedback-endpoint" content="https://your-receiver.example/flag">
```

The panel then shows **Send** and posts this as JSON:

| Field | Meaning |
|---|---|
| `exercise`, `title` | The id and the name of the exercise |
| `kinds` | What is wrong: any of "The movement", "The muscles", "The text", "A source", "Something else" |
| `note` | The visitor's text, may be empty |
| `moment`, `duration`, `view` | Seconds into the clip, its length, and the view on screen |
| `who` | What the visitor does, if they want it shown |
| `website` | Always empty when a person sends it. A filled value means a bot: drop the report |
| `version` | The catalogue's version |

A receiver should: accept only this page's origin, drop reports with `website` filled, limit how many one address can send, cut every field to a sensible length, and open the issue with the label `correction` and the same headings as the correction form (`### Exercise`, `### What is wrong?`, `### What is wrong, and at which moment?`, `### Source`), so that the answer and accept steps work unchanged. It answers 200 when the issue exists. It needs a token that can only create issues in this repository.
