# The data files

Get the newest version from `https://api.github.com/repos/Pr0zak/flexicon/releases/latest`, download `manifest.json` and `flexicon-data.zip`, and check every file against the manifest. New fields may be added without notice; `format` goes up when an old reader would break.

## catalog.json

`exercises` is a list. Besides the fields described in [CONTRIBUTING.md](../CONTRIBUTING.md), each entry has:

| Field | Meaning |
|---|---|
| `id` | Never changes |
| `catalogs` | Ids of the same exercise in other catalogues, by catalogue name. Two entries may share an id when they are versions of one exercise. |
| `motion` | Path of the animation |
| `muscle_names` | The muscles of each role as text |
| `status` | `view` (`ready`, `faults`, `redraw`), `verification`, `person_reviewed`, and texts to show |
| `view` | Best viewing angle: turn and height, in degrees |
| `report_url` | Opens the viewer at this exercise with the panel for flagging a fault |

`credit` must be shown somewhere in your app.

## motion/&lt;id&gt;.json

| Field | Meaning |
|---|---|
| `duration`, `fps`, `frames`, `loop` | Seconds, frames per second, number of frames |
| `rotations` | For each joint, `[x, y, z, w]` for every frame. A list with one entry means the joint does not move. A joint that is not listed is at rest. |
| `rootTranslation` | Place of the `root` joint for every frame, metres, Y up |
| `props` | Boxes: `size`, `at` (middle), `tilt` (degrees about X, turned by the negative), `edge` (rounding), `finish` |
| `dumbbells` | `size`, and place `at` and rotation `turn` for every frame. The handle lies along Z. |
| `checkAt` | Times of the start and the end position |
| `centre`, `reach` | Where to point the camera, and the size of the figure with its equipment |

## Drawing it

`model/figure.glb` is a skinned glTF file with meshopt compression. Every muscle has its own cell in a small palette texture; `model/meta.json` says which. Colouring a muscle means painting its cell. [viewer/src/figure.js](../viewer/src/figure.js) does all of this with three.js in about 130 lines.
