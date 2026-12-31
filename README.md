<p align="center"><img src="brand/mark.svg" width="112" alt=""></p>
<h1 align="center">Flexicon</h1>
<p align="center">A free catalogue of exercises as moving 3D figures, with the worked muscles coloured.<br>Every exercise lists its sources, its known faults and how far it has been checked.</p>
<p align="center"><b><a href="https://pr0zak.github.io/flexicon/">Open the viewer</a></b> · <a href="STATUS.md">Status of every exercise</a> · <a href="CONTRIBUTING.md">Correct something</a></p>

![Goblet squat, dumbbell bench press, one-arm row and Warrior 2, with the worked muscles in orange and yellow and the stretched ones in blue](docs/preview.png)

## What is in it

<!-- counts -->67 exercises have a 3D figure: 41 with dumbbells, 7 with body weight and 19 yoga poses and stretches. Another 329 are listed as not made yet.<!-- /counts -->
The viewer lists them all from A to Z with their status. Each figure has

- an animation you can turn, slow down and stop;
- the muscles by role: main work, helping, steadying, stretched;
- links to the pages and studies it was compared with, and where those disagree;
- the faults that are known, measured where possible.

## How far to trust it

The figures were posed by script and compared with published sources and studies. AI models did that work, including the reviews. <!-- reviewed -->**No trainer or physiotherapist has reviewed them yet.**<!-- /reviewed --> The colours show which muscles the sources name, not how hard they work. It is an illustration, not coaching or medical advice.

[STATUS.md](STATUS.md) says for each exercise what was checked and what is still wrong.

## Found a mistake?

- [Open the viewer](https://pr0zak.github.io/flexicon/), pick the exercise and press **Flag this exercise**. Tick what is wrong, add a line if you like, and send. It needs no account and no code.
- **If you are a trainer, physiotherapist or yoga teacher:** press **Review this exercise** under it in the viewer, give your verdict and your profession, and send. It needs no account either. Reviews by qualified people are what this catalogue needs most.
- **If an exercise is missing:** press **Ask for this exercise** on one that is listed as not made yet, or search for its name and press **Ask for “…”**.

Every report is checked against sources before anything changes. [docs/feedback.md](docs/feedback.md) says how a report is handled, and [CONTRIBUTING.md](CONTRIBUTING.md) how to add or change an exercise yourself.

## Use it in your app

Each [release](https://github.com/Pr0zak/flexicon/releases/latest) has two files:

| File | What it is |
|---|---|
| `manifest.json` | The version, and the size and SHA-256 of every data file |
| `flexicon-data.zip` | `catalog.json`, `motion/<id>.json`, `model/figure.glb`, `model/meta.json` and the manifest |

`catalog.json` holds the texts, muscles, sources and status. Its `catalogs` field links an exercise to the ids of other catalogues, such as `free-exercise-db`. How to read the files and draw them is in [docs/format.md](docs/format.md).

To show one exercise on a web page, host the built viewer and use
`embed.html?e=goblet_squat&theme=dark` in a frame.

## Build it

```bash
npm ci
python3 tools/validate.py    # checks every file
python3 tools/build.py       # writes STATUS.md, the numbers in this file, and dist/
node receiver/test.js && node .github/scripts/test.cjs    # tests the feedback receiver and workflows
python3 -m http.server -d dist 8000
```

Making or changing a movement needs the pose tools: [pipeline/README.md](pipeline/README.md).

## Licence

Code MIT, data CC BY 4.0. The figure is adapted from [human-muscle-rig](https://github.com/robin38n/human-muscle-rig) by Robin Neubauer, which is made from BodyParts3D. The credit to show is in [NOTICE.md](NOTICE.md).
