# Help correct the catalogue

You can help without writing code. Pick what fits:

| You want to | Do this |
|---|---|
| Say that a movement, muscle or text is wrong | [Open a correction](https://github.com/Pr0zak/flexicon/issues/new?template=correction.yml) |
| Review an exercise as a trainer, physiotherapist or yoga teacher | [Open a review](https://github.com/Pr0zak/flexicon/issues/new?template=review.yml) |
| Ask for an exercise that is missing | [Ask for an exercise](https://github.com/Pr0zak/flexicon/issues/new?template=request.yml) |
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

## Licence of what you add

By contributing you agree that your code is under MIT and your data, texts and movements are under CC BY 4.0. Only add what you made yourself. Don't add photos, videos, or text and movements copied from other apps.
