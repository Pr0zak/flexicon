# Making a movement

The movements are written as key poses, fitted by a solver and checked by [human-muscle-rig](https://github.com/robin38n/human-muscle-rig).

| File | What it does |
|---|---|
| `poses.py`, `batches.py` | The key poses, timing, contacts and equipment of every exercise |
| `flow.py` | Joins finished poses into a sequence: `python3 pipeline/flow.py sun_salutation_a` (needs only numpy) |
| `solve.py` | Moves the joints of a drafted pose until hands, feet and weight are where they should be |
| `finish.py` | Puts the dumbbells, barbell, kettlebell, band or straps in place, frame by frame, and measures overlaps |
| `export.py` | Writes `motion/<id>.json` |
| `pose.sh` | Runs all of it |

## Setup

1. Get human-muscle-rig 1.2.0 and build it once as its README says. It needs Python with `uv`, and Blender.
2. Download `human-muscle-rig.json` from its release; it holds the joint limits.

```bash
export RIG=/path/to/human-muscle-rig RIG_META=/path/to/human-muscle-rig.json
pipeline/pose.sh biceps_curl
```

One exercise takes about 15 seconds. The output lists every check as `PASS` or `FAIL`. Put what fails, and what looks wrong, into `open` and `checks` in `exercises/<id>.json`.

## Good to know

- Angles are in degrees. An angle for one side is added to the angle given for both sides.
- The balance check does not know that a bench or rail carries weight, so it fails for some exercises that lean on one.
- Look at the result from the front, side and back. The checks do not see a wrong exercise that is physically possible.
- Compare with sources before you compare with a photo. Photos in exercise catalogues often show another version.
- A dumbbell that rests on the body or sits between the feet is an entry of `bells` like `{"joint": "foot_r", "at": [x, y, z], ...}`. `at` is its middle in the joint's own frame. `"axis": [x, y, z]` gives the direction of its handle in the room; `"own": [x, y, z]` gives it in the joint's frame, so the dumbbell turns with the joint.
