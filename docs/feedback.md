# How feedback reaches the catalogue

Everything ends up as a GitHub issue, so there is one queue and one history.

| Step | Where | What it does |
|---|---|---|
| Ask for an exercise | **Ask for this exercise** on one that is listed but not made, or **Ask for “…”** when the search finds nothing | Sends the name |
| Report or review | **Give feedback** under an exercise in the viewer | A report collects what is wrong, a note, and the moment and view on screen. With the box for qualified people ticked it is a review: a verdict, the reviewer's profession and where it can be checked |
| Send | The project's own receiver (no account); or the form on GitHub, filled in (needs a GitHub account) | Opens an issue with the label `correction` or `review` |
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
| `website` | Always empty when a person sends it. A filled value means a bot: drop the report |
| `version` | The catalogue's version |

A review is posted with `type` set to `review` and these fields: `exercise`, `verdict` ("No fault", "Small fault" or "Wrong"), `who` (the profession or qualification, required), `movement` (what was ticked and written, with the moment and view), `muscles`, `name` (to show, may be empty), `proof` (where the qualification can be checked), `website` and `version`. A plain report carries no profession: it could not be checked. The profession and the name are cut to one plain line without markup, because the accept step reads them from the issue; the other texts sit inside code blocks.

A request for an exercise is posted with `type` set to `request` and `title`, the name of the exercise (`how` and `source` may be added). An exercise that already has a figure is refused. One issue is kept per exercise: a further request for the same name becomes a comment on the open issue. When a maintainer comments `/accept` on a request, the exercise is put on the list of those not made yet (`planned.json`); `/accept <Title>` lists it under another name.

The receiver is in `receiver/`: `worker.js` is a Cloudflare Worker that does this, `wrangler.toml` holds its settings and `node receiver/test.js` tests it. It accepts reports only from the viewer's own origin, drops a report whose `website` field is filled, checks the exercise against the published catalogue, cuts every field to a fixed length, and opens the issue with the labels `correction` and `from the viewer` and the same headings as the correction form, so the answer and accept steps work unchanged. What the visitor wrote sits inside code blocks in the issue: it makes no links, mentions or markup. No address of a sender is kept; with the limits turned on, a hash that changes daily counts reports per sender.

### Putting it online

The receiver signs in as a GitHub App, so its issues are written by `<app name>[bot]` and not by a person.

1. Make the app: *Settings → Developer settings → GitHub Apps → New GitHub App*. Webhook not active, repository permission **Issues: Read and write** and nothing else, installable only on your account. Create it, generate a private key, and install the app on this repository only.
2. Put the app's id into `receiver/wrangler.toml` as `APP_ID`.
3. In `receiver/`: `npx wrangler login`, then `npx wrangler kv namespace create LIMITS` and put the id it prints into `wrangler.toml`. That turns on the limits: 5 reports per sender an hour, 200 a day.
4. Give it the key in PKCS#8 form: `openssl pkey -in the-key.pem | npx wrangler secret put APP_KEY`.
5. `npx wrangler deploy`, then put the address it prints into the `feedback-endpoint` line of `viewer/index.html` and publish the viewer.

For each report the receiver asks GitHub for a token that lasts an hour and is limited to the issues of this one repository.

If the receiver is ever misused, suspend or uninstall the app: reports then fail with a message and the panel points to the GitHub form.
