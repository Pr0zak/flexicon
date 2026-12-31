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

The receiver is in `receiver/`: `worker.js` is a Cloudflare Worker that does this, `wrangler.toml` holds its settings and `node receiver/test.js` tests it. It accepts reports only from the viewer's own origin, drops a report whose `website` field is filled, checks the exercise against the published catalogue, cuts every field to a fixed length, and opens the issue with the labels `correction` and `from the viewer` and the same headings as the correction form, so the answer and accept steps work unchanged. What the visitor wrote sits inside code blocks in the issue: it makes no links, mentions or markup. No address of a sender is kept; with the limits turned on, a hash that changes daily counts reports per sender.

### Putting it online

1. Make a GitHub token that can do one thing: *Settings → Developer settings → Fine-grained tokens*, repository access "Only select repositories" (this one), permission **Issues: Read and write**, nothing else.
2. In `receiver/`: `npx wrangler login`, then `npx wrangler deploy`, then `npx wrangler secret put GITHUB_TOKEN` and paste the token.
3. For the limits (5 reports per sender an hour, 200 a day): `npx wrangler kv namespace create LIMITS`, put the id into `wrangler.toml` as the comment there says, and deploy again.
4. Put the address wrangler printed into the `feedback-endpoint` line of `viewer/index.html` and publish the viewer.

If the receiver is ever misused, delete the token: reports then fail with a message and the panel points to the GitHub form.
