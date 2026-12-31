<p align="center"><img src="brand/mark.svg" width="112" alt=""></p>
<h1 align="center">Flexicon</h1>
<p align="center">A free catalogue of exercises as moving 3D figures, with the worked muscles coloured.<br>Every exercise lists its sources, its known faults and how far it has been checked.</p>
<p align="center"><b><a href="https://pr0zak.github.io/flexicon/">Open the viewer</a></b> · <a href="STATUS.md">Status of every exercise</a> · <a href="CONTRIBUTING.md">Correct something</a></p>

![Goblet squat, dumbbell bench press, one-arm row and Warrior 2, with the worked muscles in orange and yellow and the stretched ones in blue](docs/preview.png)

## What is in it

61 exercises: 41 with dumbbells, 7 with body weight and 13 yoga poses and stretches. Another 335 are listed as not made yet. Each one has

- an animation you can turn, slow down and stop;
- the muscles by role: main work, helping, steadying, stretched;
- links to the pages and studies it was compared with, and where those disagree;
- the faults that are known, measured where possible.

## How far to trust it

The figures were posed by script and compared with published sources and studies. AI models did that work, including the reviews. **No trainer or physiotherapist has reviewed them yet.** The colours show which muscles the sources name, not how hard they work. It is an illustration, not coaching or medical advice.

[STATUS.md](STATUS.md) says for each exercise what was checked and what is still wrong.

## Found a mistake?

Use **Flag this exercise** under the exercise in the viewer: tick what is wrong, add a line if you like, and send. It needs no account. Or [open a correction](https://github.com/Pr0zak/flexicon/issues/new?template=correction.yml). You don't need to know any code. Reviews by trainers, physiotherapists and yoga teachers are what this catalogue needs most: see [CONTRIBUTING.md](CONTRIBUTING.md).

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
python3 tools/build.py       # writes STATUS.md and dist/
python3 -m http.server -d dist 8000
```

Making or changing a movement needs the pose tools: [pipeline/README.md](pipeline/README.md).

## Licence

Code MIT, data CC BY 4.0. The figure is adapted from [human-muscle-rig](https://github.com/robin38n/human-muscle-rig) by Robin Neubauer, which is made from BodyParts3D. The credit to show is in [NOTICE.md](NOTICE.md).
