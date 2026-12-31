# Use Flexicon in an app

| Goal | Way | Hosting |
|---|---|---|
| Show an exercise in 3D on a page | [Embed it](#embed-an-exercise) | None |
| List exercises, muscles and sources | [Read the catalogue](#read-the-catalogue) | None |
| Work offline, or stay on one version | [Host a copy](#host-a-copy) | A folder on the app's own site |
| Draw the figure without the frame | [Draw it with three.js](#draw-it-with-threejs) | None, or a hosted copy |

The data is under CC BY 4.0 and the code under MIT. The [credit](#credit) has to be shown in the app.

## Embed an exercise

```html
<iframe src="https://pr0zak.github.io/flexicon/embed.html?e=goblet_squat"
        title="Goblet squat in 3D" width="100%" height="420" style="border:0" loading="lazy"></iframe>
```

| Parameter | Meaning |
|---|---|
| `e` | Required. The `id` of an exercise that has a figure. It is the end of the viewer's address: `…/flexicon/#goblet_squat` |
| `theme` | `light` or `dark`. Without it, the frame follows the system theme |
| `data` | Only for a [hosted copy](#host-a-copy): the folder with the data files, on the same site as `embed.html`. Without it, the files are read from the folder of `embed.html` |

The frame has buttons for playing, speed and view, and a time bar. The bar with the buttons is see-through, so `theme` should match the page behind it. The frame needs a fixed height and at least 260 px of width. When the system asks for reduced motion, the animation starts paused.

The page around the frame cannot control it and gets no events from it. To show another exercise, change the address of the frame.

In a phone app the same address opens in a web view with JavaScript and WebGL. The first exercise downloads about 1.6 MB. Most of that is the figure, which every exercise shares.

A link to an exercise in the full viewer is `https://pr0zak.github.io/flexicon/#goblet_squat`.

## Read the catalogue

`catalog.json` holds the texts, muscles, sources, known faults and status of every exercise. It can be loaded from any site:

```js
const base = "https://pr0zak.github.io/flexicon/";
const catalog = await (await fetch(base + "catalog.json")).json();

// one exercise by its id
const squat = catalog.exercises.find((x) => x.id === "goblet_squat");
console.log(squat.title, squat.muscle_names.drives);   // "Goblet squat" "Quads, glutes"

// all exercises whose main work is done by the gluteus maximus, on one side or both
const glutes = catalog.exercises.filter((x) =>
  x.muscles.drives?.some((id) => id.replace(/_[lr]$/, "") === "gluteus_maximus"));

// the exercises that belong to an id of free-exercise-db
const curls = catalog.exercises.filter((x) => x.catalogs["free-exercise-db"]?.includes("Hammer_Curls"));
```

- `muscles` of an exercise has up to four lists: `drives` (main work), `assists` (helping), `holds` (steadying) and `stretched`. A list can be missing or empty. An id that ends in `_l` or `_r` means the left or right side only. [model/names.json](../model/names.json) has a readable name for each id without that ending.
- `open` of an exercise lists its known faults, and `status.view` is `ready`, `faults` or `redraw`. An app can leave out figures marked `redraw`.
- `planned`, beside `exercises`, lists exercises that have no figure.

All fields are described in [format.md](format.md).

## Host a copy

https://pr0zak.github.io/flexicon/ always has the newest version. A hosted copy stays on one version and works offline.

1. Download `flexicon-data.zip` from the [latest release](https://github.com/Pr0zak/flexicon/releases/latest) and unpack it into a folder on the app's site, for example `flexicon/`.
2. Put [`embed.html`](https://pr0zak.github.io/flexicon/embed.html) and [`viewer.js`](https://pr0zak.github.io/flexicon/viewer.js) into the same folder. They are not in the zip and are only needed for the frame. When updating, replace the data and both files together.
3. Use `flexicon/embed.html?e=goblet_squat` in the frame. When the data is in another folder on the same site, add `&data=/path/to/folder/`.

The folder has to be served over HTTP or HTTPS. Opened as a `file://` address, the page cannot load its script and data; a phone app that carries the files has to serve them to its web view, for example with `WebViewAssetLoader` on Android or `WKURLSchemeHandler` on iOS.

`manifest.json` in the release has the version and the size and SHA-256 of every file in the zip. This downloads the newest release and checks it:

```python
import hashlib, io, json, urllib.request, zipfile

latest = "https://github.com/Pr0zak/flexicon/releases/latest/download/"
get = lambda name: urllib.request.urlopen(latest + name).read()

manifest = json.loads(get("manifest.json"))
data = zipfile.ZipFile(io.BytesIO(get("flexicon-data.zip")))
for name, file in manifest["files"].items():
    if hashlib.sha256(data.read(name)).hexdigest() != file["sha256"]:
        raise SystemExit(f"{name} does not match the manifest")
data.extractall("flexicon")   # the zip has manifest.json too
print("Flexicon", manifest["version"])
```

To find updates, compare `version` in `manifest.json` with the version in use.

## Draw it with three.js

[`viewer/src/figure.js`](../viewer/src/figure.js) draws the figure, its equipment and the muscle colours. It has its own scene, camera, lights and turning by drag on a canvas. Copy that file into the project and install three.js (`npm install three@0.180.0`, the version it is tested with). It needs a bundler or an import map:

```js
import { Figure } from "./figure.js";

const base = "https://pr0zak.github.io/flexicon/";
const load = async (path, kind) => (await fetch(base + path))[kind]();

const [catalog, meta, model] = await Promise.all([
  load("catalog.json", "json"), load("model/meta.json", "json"), load("model/figure.glb", "arrayBuffer")]);
const exercise = catalog.exercises.find((x) => x.id === "goblet_squat");
const motion = await load(exercise.motion, "json");

const canvas = document.querySelector("canvas");
const figure = new Figure(canvas, meta);
await figure.load(model);
figure.size(canvas.clientWidth, canvas.clientHeight);
figure.open({ ...motion, use: exercise.muscles, view: [...exercise.view, motion.reach * 1.75, ...motion.centre] });

requestAnimationFrame(function frame(now) {
  figure.seek((now / 1000) % motion.duration);
  figure.draw();
  requestAnimationFrame(frame);
});
```

- To show another exercise, call `figure.open(…)` again on the same `Figure`; the model is loaded once.
- When the canvas changes size, call `figure.size(width, height)`.
- `Figure` has no function to free its memory. An app that removes the canvas can call `figure.r.dispose()`.

Other engines can read `model/figure.glb` (glTF with meshopt compression) and the motion files directly; [format.md](format.md) describes them.

## What stays the same

- An exercise keeps its `id`.
- New fields can appear in any version. `format` in `catalog.json` and `manifest.json` goes up when an older reader would no longer work.
- Movements, muscles and texts are corrected over time. A hosted copy keeps the version it was made from.

## Credit

This text has to be shown where the app lists its licences, with a link to https://github.com/Pr0zak/flexicon. The frame does not show it. It is also in `catalog.json` as `credit`:

> Flexicon, CC BY 4.0. Figure: human-muscle-rig © 2026 Robin Neubauer, CC BY 4.0, changed: new poses, equipment and colours. Adapted from BodyParts3D, © The Database Center for Life Science, CC Attribution 4.0 International.

[NOTICE.md](../NOTICE.md) has the long form with links. CC BY 4.0 also asks to link to [the licence](https://creativecommons.org/licenses/by/4.0/) and to say what was changed. An app that carries `viewer.js` or `figure.js` also has to include the [MIT licence](../LICENSE).

The figures are an illustration, not coaching or medical advice.
