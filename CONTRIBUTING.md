# Help correct the catalogue

You can help without writing code. Pick what fits:

| You want to | Do this |
|---|---|
| Say that a movement, muscle or text is wrong | **Give feedback** under the exercise in the [viewer](https://pr0zak.github.io/flexicon/). It sends what you tick and write with the exercise, the moment and the view. No account is needed. If you prefer GitHub, [open a correction](https://github.com/Pr0zak/flexicon/issues/new?template=correction.yml). |
| Review an exercise as a trainer, physiotherapist or yoga teacher | **Give feedback** under the exercise in the [viewer](https://pr0zak.github.io/flexicon/), tick the box for qualified people and give your verdict and profession. No account is needed. If you prefer GitHub, [open a review](https://github.com/Pr0zak/flexicon/issues/new?template=review.yml). |
| Ask for an exercise that is missing | In the [viewer](https://pr0zak.github.io/flexicon/): **Ask for this exercise** on one that is listed as not made yet, or search for its name and press **Ask for “…”**. No account is needed. If you prefer GitHub, [ask for an exercise](https://github.com/Pr0zak/flexicon/issues/new?template=request.yml). |
| Change it yourself | Open a pull request, see below |

## What makes a correction easy to accept

- Say which exercise, and at which moment of the movement.
- Say what should happen instead.
- Add a source someone can open: a study, a textbook page, or a page by a professional body. "I am a physiotherapist" helps too; say so.

Sources often disagree. Then both views are listed under "Where sources disagree", and the figure shows one of them.

## Change it yourself

Each exercise is two files:

- `exercises/<id>.json`: the texts, muscles, sources, known faults and reviews. You can edit it on GitHub.
- `motion/<id>.json`: the animation. It is made by the [pose tools](pipeline/README.md); don't edit it by hand.

Then run `python3 tools/validate.py`, and `python3 tools/build.py --status-only` to update STATUS.md. If you edit on GitHub you can skip both: the check runs on your pull request, and the status list is updated when it is merged.

### The fields of an exercise

| Field | Meaning |
|---|---|
| `movement` | What the figure does, in your own words. Don't copy text from other sites. |
| `muscles` | `drives` (main work), `assists` (helping), `holds` (steadying), `stretched`. Names are in [model/names.json](model/names.json); add `_l` or `_r` for one side only. |
| `sources` | Pages that were really opened and compared |
| `verification` | `agree`, `details_differ`, or `unconfirmed` when no independent source describes the movement |
| `disputed` | Where the sources disagree |
| `open` | What is known to be wrong with the figure |
| `redraw` | `true` when the movement should be made again |
| `reviews` | Who looked at it, when, and the verdict: `ok`, `minor` or `wrong` |

A review by a person looks like this. Use a name or handle you are happy to have public:

```json
{ "date": "2027-01-15", "by": "person", "name": "your name", "role": "physiotherapist", "verdict": "minor", "note": "Elbows a little lower." }
```

## What happens to a correction or a review

1. It arrives as an issue. A workflow answers with the exercise it is about, the faults already listed, and what is missing (for example a source).
2. A maintainer checks it against sources. A review by a qualified person is checked once against a public register or page.
3. The maintainer comments `/accept`. A request is put on the list of exercises not made yet. For the others a workflow makes the change to `exercises/<id>.json` on a branch: a review is recorded with name, role and verdict; a correction is listed as a known fault in the maintainer's own sentence (`/accept The knees cave in at the bottom.`).
4. The pull request is checked by the same tests as any other and merged. The fault stays listed until the figure or the text is fixed.

How the pieces fit, and how a report can be sent without a GitHub account, is in [docs/feedback.md](docs/feedback.md).

## Licence of what you add

By contributing you agree that your code is under MIT and your data, texts and movements are under CC BY 4.0. Only add what you made yourself. Don't add photos, videos, or text and movements copied from other apps.
