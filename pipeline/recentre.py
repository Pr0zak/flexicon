"""Puts the closed hand in the middle of the dumbbell it holds: python3 pipeline/recentre.py <folder with motion files> [--dry]

The rig's own palm point lies nearer to the index finger than to the little finger: the closed hand reaches 31 mm past it on the thumb's side and
51 mm on the little finger's side. Motion files made before finish.py allowed for that have the middle of the handle on the palm point, so this moves
each dumbbell 10 mm along its own handle, towards the little finger. It measures where the hand is first, so a second run changes nothing.
Only dumbbells held by one closed hand are moved. The handle does not turn, and nothing else in the file changes. Needs only numpy.
"""
import glob, json, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flow import EASE, S

MIDDLE = .010  # metres from the palm point to the middle of the closed hand, along the handle; the same number is in finish.py
PALM = {"r": np.array([-.0247, -.0639, .0456]), "l": np.array([.0247, -.0639, .0456])}
ALONG = {"r": np.array([.971254, .229864, .06188]), "l": np.array([-.971254, .229864, .06188])}  # towards the little finger
NEAR, LEVEL, TURNED, CLOSED = .0025, .004, 8, 120  # how exactly the handle must lie on the palm point (metres), its line in the hand's (degrees), and how far the middle finger is bent at least (degrees)


def mul(a, b):
    ax, ay, az, aw = np.moveaxis(a, -1, 0); bx, by, bz, bw = np.moveaxis(b, -1, 0)
    return np.stack([aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx, aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz], -1)

def rot(q, v):
    u = q[..., :3]; t = 2 * np.cross(u, v); return v + q[..., 3:] * t + np.cross(u, t)

def hand(m, x):
    """Palm point and direction of the handle of one hand, in every frame."""
    F = m["frames"]; chain, j = [], f"hand_{x}"
    turn = lambda k: np.broadcast_to(np.array(m["rotations"].get(k, [[0, 0, 0, 1.]]), float), (F, 4))
    while j and j != "root": chain.append(j); j = S[j][0]
    p = np.array(m["rootTranslation"], float); p = np.broadcast_to(p, (F, 3)); q = turn("root")
    for k in reversed(chain):
        p = p + rot(q, S[k][1]); q = mul(q, turn(k)) if k not in EASE else q
    a = rot(q, ALONG[x]); return p + rot(q, PALM[x]), a / np.linalg.norm(a, axis=1, keepdims=True)

def bent(m, x):
    return min(sum(2 * np.degrees(np.arccos(np.clip(abs(np.array(m["rotations"].get(f"middle_0{i}_{x}", [[0, 0, 0, 1]]), float)[:, 3]), 0, 1))).min() for i in (1, 2, 3)), 999)

def measure(m, b, hands):
    """What holds the dumbbell b: (how far to move it in every frame or None, why not)."""
    F = m["frames"]; at = np.array(b["at"], float); at = np.broadcast_to(at, (F, 3)); z = rot(np.broadcast_to(np.array(b["turn"], float), (F, 4)), np.array([0, 0, 1.])); found = {}
    for x, (palm, line) in hands.items():
        d = at - palm; way = np.sign((z * line).sum(1))[:, None]; a = z * way; s = (d * a).sum(1); off = d - s[:, None] * a
        floor = (abs(z[:, 1]) < .02) & (abs(at[:, 1] - b["size"]["head"]) < .002)  # lying on the floor: finish.py puts it down there, whatever the height of the palm
        flat = line * [1, 0, 1]; flat /= np.linalg.norm(flat, axis=1, keepdims=True)
        on = (np.linalg.norm(np.where(floor[:, None], off * [1, 0, 1], off), axis=1) < LEVEL) & ((a * np.where(floor[:, None], flat, line)).sum(1) > np.cos(np.radians(TURNED))) & (s > -NEAR) & (s < MIDDLE + NEAR)
        if on.any(): found[x] = on, s, a
    if not found: return None, "not in one hand (both hands, the body or the feet hold it)"
    if len(found) > 1: return None, "goes from hand to hand"
    (x, (on, s, a)), = found.items()
    if bent(m, x) < CLOSED: return None, "the hand is not closed"
    still = np.linalg.norm(np.diff(at, axis=0), axis=1) < .0008
    if not on.all():  # the hand lets go of it: then it has to lie still, in the place where the hand had it
        if not all(still[max(f - 1, 0)] or still[min(f, F - 2)] for f in np.flatnonzero(~on)): return None, f"in the hand only {on.mean() * 100:.0f} % of the time"
        for f in np.flatnonzero(~on): a = a.copy(); a[f] = a[np.flatnonzero(on)[abs(np.flatnonzero(on) - f).argmin()]]
    s = np.median(s[on])
    if s > MIDDLE - NEAR: return None, "already in the middle"
    if s > NEAR: return None, f"{s * 1000:.0f} mm from the palm point, neither the old nor the new place"
    return a * MIDDLE, ""

def main(folder, dry=False):
    changed, left, none = [], {}, 0
    for path in sorted(glob.glob(os.path.join(folder, "*.json"))):
        text = open(path).read(); m = json.loads(text); name = os.path.basename(path)[:-5]
        if "dumbbells" not in m or not m["dumbbells"]: none += 1; continue
        hands, moved = None, 0
        for b in m["dumbbells"]:
            if "ball" in b["size"]: why = "kettlebell"
            elif "sleeve" in b["size"]: why = "barbell"
            else:
                hands = hands or {x: hand(m, x) for x in "rl"}; move, why = measure(m, b, hands)
                if move is not None:
                    b["at"] = (np.broadcast_to(np.array(b["at"], float), move.shape) + move).round(4).tolist(); b["at"] = [[v or 0 for v in p] for p in b["at"]]; moved += 1; continue
            left.setdefault(why, []).append(name)
        if moved:
            changed.append(name + (f" ({moved} of {len(m['dumbbells'])})" if moved < len(m["dumbbells"]) else ""))
            if not dry: open(path, "w").write(json.dumps(m, separators=(",", ":")) + text[len(text.rstrip("\n")):])
    print(f"{'would move' if dry else 'moved'} {MIDDLE * 1000:.0f} mm in {len(changed)} files: " + ", ".join(changed))
    for why, names in sorted(left.items()): print(f"left out, {why}: {len(set(names))}: " + ", ".join(sorted(set(names))))
    print(f"no dumbbell: {none} files")

if __name__ == "__main__": main(sys.argv[1], "--dry" in sys.argv[2:])
