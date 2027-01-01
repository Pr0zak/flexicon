# The data files

What each file and field means. [use.md](use.md) shows how to get the files and use them.

## catalog.json

| Field | Meaning |
|---|---|
| `format`, `name`, `version`, `home` | Number of the file format, name, version and address of the catalogue |
| `credit` | The text an app has to show |
| `exercises` | The exercises that have a figure |
| `planned` | Exercises without a figure: `title` and `catalogs`. `catalogs` holds the ids of the same exercise in other collections: `free-exercise-db` and `talktofit-3d-exercises`. Not every entry has both |

Each entry of `exercises`:

| Field | Meaning |
|---|---|
| `id` | Never changes |
| `title`, `movement` | The name, and what the figure does |
| `also_called` | Other names, for example the Sanskrit name of a yoga pose. Not every exercise has it |
| `group` | `Dumbbell`, `Barbell`, `Kettlebell`, `Bodyweight` or `Yoga and stretching` |
| `equipment` | A list of `dumbbell`, `barbell`, `kettlebell`, `bench`, `bodyweight` |
| `muscles` | Lists of muscle ids: `drives`, `assists`, `holds`, `stretched`. `_l` or `_r` at the end means one side only |
| `catalogs` | Ids of the same exercise in other catalogues, by catalogue name. Two exercises can have the same one when they are versions of one exercise. |
| `motion` | Path of the motion file |
| `muscle_names` | The muscles of each list as readable text |
| `sources` | The pages it was compared with, each with a `url` |
| `disputed`, `open` | Where the sources disagree, and the known faults |
| `checks` | The figure's own checks: `date`, number `passed`, names of those `failed`. `passed` is 0 with an empty `failed` for a sequence: it is made from checked poses and has no checks of its own |
| `reviews` | Each with `date`, `by` (`ai`), `model`, `round`, `verdict` (`ok`, `minor`, `wrong`) and sometimes `answer` |
| `status` | `view` (`ready`, `faults`, `redraw`) and `verification` (`agree`, `details_differ`, `unconfirmed`), each with a text to show in `view_text` and `verification_text`. `person_reviewed` is not used |
| `view` | Best viewing angle: turn and height, in degrees |
| `report_url` | Opens the viewer at this exercise with the feedback panel |

## motion/&lt;id&gt;.json

| Field | Meaning |
|---|---|
| `duration`, `fps`, `frames`, `loop` | Seconds, frames per second, number of frames, and whether the end joins the start (so far always `true`) |
| `rotations` | For each joint, `[x, y, z, w]` for every frame. A list with one entry means the joint does not move. A joint that is not listed is at rest. `x`, `y`, `z`, `w` are a unit quaternion |
| `rootTranslation` | Place of the `root` joint for every frame, metres, Y up |
| `props` | Boxes: `size`, `at` (middle), `tilt` (degrees about X, turned by the negative), `edge` (rounding), `finish` (`rubber`, `steel`, `wood`, `iron`, `textile` or `mat`) |
| `dumbbells` | `size` (`length`, `plate` thickness, and radius of `handle` and `head`, in metres), and place `at` and rotation `turn` for every frame. The handle lies along Z. A barbell is in the same list: its `size` also has `sleeve`, how far the bar sticks out beyond the plates. A kettlebell is in the same list too, and is the one whose `size` has `ball`: see below |
| `checkAt` | Times of the start and the end position |
| `steps` | Only in a sequence: for each step its start `time` in seconds, the id of its `exercise`, and `breath` (`in` or `out`) where the sources name one. The muscles of a step are those of its exercise; the sequence's own `muscles` lists are empty |
| `centre`, `reach` | Where to point the camera, and the size of the figure with its equipment |

### Kettlebell

An entry of `dumbbells` with `ball` in its `size` is a kettlebell. All sizes are in metres:

| `size` | Meaning |
|---|---|
| `handle` | Radius of the handle's rod |
| `width` | Outside width of the handle |
| `drop` | From the middle of the grip to the middle of the ball |
| `ball` | Radius of the ball |
| `base` | From the middle of the ball to the flat base |

`at` is the middle of the grip, the part of the handle the hand closes round. In the kettlebell's own axes the grip lies along Z and the ball is straight below it, along -Y. So `turn` says for every frame both how the grip lies and where the ball is: under the hand, out in front in a swing, or on the back of the forearm. Nothing has to be worked out from the hand.

## Drawing it

`model/figure.glb` is a skinned glTF file with meshopt compression. Every muscle has its own cell in a small palette texture; `model/meta.json` says which. Colouring a muscle means painting its cell. [viewer/src/figure.js](../viewer/src/figure.js) does all of this with three.js; [use.md](use.md#draw-it-with-threejs) shows how to use it.
