<p align="center"><img src="brand/mark.svg" width="112" alt=""></p>
<h1 align="center">Flexicon</h1>
<p align="center">A free catalogue of exercises as moving 3D figures, with the worked muscles coloured.</p>
<p align="center"><a href="https://pr0zak.github.io/flexicon/"><img src="brand/open-viewer.svg" width="260" alt="Open the viewer"></a><br><b><a href="https://pr0zak.github.io/flexicon/">pr0zak.github.io/flexicon</a></b></p>
<p align="center"><a href="STATUS.md">Status of every exercise</a> · <a href="CONTRIBUTING.md">Contribute</a></p>

[![Goblet squat, dumbbell bench press, one-arm row and Warrior 2, with the worked muscles in orange and yellow and the stretched ones in blue](docs/preview.png)](https://pr0zak.github.io/flexicon/)

## What is in it

<!-- counts -->

| With dumbbells | With body weight | Yoga and stretching | 3D figures made | Planned |
|:-:|:-:|:-:|:-:|:-:|
| 41 | 7 | 19 | **67** | 329 |

<!-- /counts -->

The viewer lists them all from A to Z with their status. Each figure has

- an animation you can turn, slow down and stop;
- the muscles by role: main work, helping, steadying, stretched;
- links to the pages and studies it was compared with, and where those disagree;
- the faults that are known, measured where possible.

## Community feedback and involvement

Flexicon is corrected and extended by the people who use it. The figures are posed by script and compared with published sources, and every one of them is open to feedback. In the [viewer](https://pr0zak.github.io/flexicon/):

- **Report a mistake:** open the exercise and press **Give feedback**. Choose what is wrong (the movement, the muscles, the text or a source) and describe it.
- **Review an exercise** if you are a trainer, physiotherapist or yoga teacher: press **Give feedback**, mark it as your review and give a verdict. It is shown with the exercise once your qualification is checked.
- **[Ask for an exercise](https://pr0zak.github.io/flexicon/?ask=1)** that is missing.

Every report, review and request is checked against sources before anything changes, and a fault that is confirmed stays listed with the exercise until it is fixed. [STATUS.md](STATUS.md) shows for each exercise what was checked, what is still wrong and who has reviewed it. <!-- reviewed -->**No trainer or physiotherapist has reviewed them yet.**<!-- /reviewed -->

[docs/feedback.md](docs/feedback.md) says how a report is handled, and [CONTRIBUTING.md](CONTRIBUTING.md) how to add or change an exercise yourself. The colours show which muscles the sources name, not how hard they work. It is an illustration, not coaching or medical advice.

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
