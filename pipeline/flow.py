"""Joins finished exercises into one animation: python3 pipeline/flow.py sun_salutation_a

A sequence is a list of steps, each the held position of an exercise. Between two steps the joints turn from one to the
other; hands and feet that carry weight are then put back on their places on the floor by bending elbow or knee, and a
foot that moves is lifted over the floor. The result is an ordinary motion file. Needs only numpy.
"""
import json, os, struct, sys
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); FPS = 15


# ---- quaternions [x, y, z, w]
def mul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return np.array([aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx, aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz])
def inv(q): return np.array([-q[0], -q[1], -q[2], q[3]])
def rot(q, v): u = q[:3]; t = 2 * np.cross(u, v); return v + q[3] * t + np.cross(u, t)
def slerp(a, b, u):
    d = float(a @ b); b = -b if d < 0 else b; d = min(1, abs(d))
    if d > .9995: q = a + (b - a) * u
    else: t = np.arccos(d); q = (np.sin((1 - u) * t) * a + np.sin(u * t) * b) / np.sin(t)
    return q / np.linalg.norm(q)
def axis(v, a): v = v / (np.linalg.norm(v) or 1); return np.append(v * np.sin(a / 2), np.cos(a / 2))
def between(a, b):  # the turn that takes direction a to direction b
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); c = np.cross(a, b); q = np.append(c, 1 + a @ b); return q / np.linalg.norm(q)
IDENT = np.array([0., 0, 0, 1])


# ---- the figure's joints
def skeleton():
    b = open(os.path.join(ROOT, "model/figure.glb"), "rb").read(); n = struct.unpack("<I", b[12:16])[0]; N = json.loads(b[20:20 + n])["nodes"]
    up = {c: i for i, x in enumerate(N) for c in x.get("children", [])}; S = {}
    for i, x in enumerate(N):
        if x.get("name"): S[x["name"]] = (N[up[i]].get("name") if i in up else None, np.array(x.get("translation", [0, 0, 0]), float))
    return S
S = skeleton()
EASE = {f"{j}_ease{k}_{x}": (f"{j}_{x}", k / n) for j, n in (("thigh", 3), ("upper_arm", 3), ("radius", 3), ("shin", 2), ("forearm", 2)) for k in range(1, n) for x in "rl"}

def world(Q, p, j):
    """Place and turn of joint j."""
    chain = []
    while j and j != "root" and j in S: chain.append(j); j = S[j][0]
    pos, q = np.array(p, float), Q.get("root", IDENT)
    for k in reversed(chain): pos = pos + rot(q, S[k][1]); q = mul(q, Q.get(k, IDENT))
    return pos, q

def reach(Q, p, a, b, end, target, turn):
    """Bends joint b and turns joint a so that joint end gets to target, then gives end its turn in the room."""
    A, _ = world(Q, p, a); B, qb = world(Q, p, b); E, _ = world(Q, p, end); l1, l2 = np.linalg.norm(B - A), np.linalg.norm(E - B)
    d = np.clip(np.linalg.norm(target - A), abs(l1 - l2) + .01, l1 + l2 - .0015)
    now = np.arccos(np.clip((A - B) @ (E - B) / (l1 * l2), -1, 1)); want = np.arccos(np.clip((l1 ** 2 + l2 ** 2 - d ** 2) / (2 * l1 * l2), -1, 1))
    n = np.cross(A - B, E - B); n = n if np.linalg.norm(n) > 1e-3 * l1 * l2 else rot(qb, np.array([1., 0, 0])) * (-1 if a.startswith("thigh") else 1)
    par = world(Q, p, S[b][0])[1]; Q[b] = mul(inv(par), mul(axis(n, want - now), qb))
    E, _ = world(Q, p, end); qa = world(Q, p, a)[1]; par = world(Q, p, S[a][0])[1]; Q[a] = mul(inv(par), mul(between(E - A, target - A), qa))
    Q[end] = mul(inv(world(Q, p, S[end][0])[1]), turn)

def swap(Q):  # the same position with left and right changed
    side = lambda j: j[:-1] + {"r": "l", "l": "r"}[j[-1]] if j[-2:] in ("_r", "_l") else j
    return {side(j): np.array([q[0], -q[1], -q[2], q[3]]) for j, q in Q.items()}

SKIN = {"foot": [np.array(v) for v in ((.0056, -.0592, -.0243), (0, -.062, .03))], "toes": [np.array(v) for v in ((0, -.014, 0), (0, -.012, .06))], "hand": [np.array(v) for v in ((-.0015, -.0361, .0323), (0, -.09, .02))]}
def lowest(Q, p, x, parts=("foot", "toes")):
    return min((world(Q, p, f"{j}_{x}")[0] + rot(world(Q, p, f"{j}_{x}")[1], v))[1] for j in parts for v in SKIN[j])


def held(exercise, at=None, mirror=False):
    m = json.load(open(os.path.join(ROOT, f"motion/{exercise}.json"))); f = round((m["checkAt"][1] if at is None else at) * m["fps"])
    Q = {j: np.array(r[min(f, len(r) - 1)], float) for j, r in m["rotations"].items() if j not in EASE}; p = np.array(m["rootTranslation"][f], float)
    return (swap(Q), p * [-1, 1, 1]) if mirror else (Q, p)

LIMBS = {"foot_r": ("thigh_r", "shin_r"), "foot_l": ("thigh_l", "shin_l"), "hand_r": ("upper_arm_r", "forearm_r"), "hand_l": ("upper_arm_l", "forearm_l")}
ease = lambda u: u * u * u * (u * (6 * u - 15) + 10)


def build(steps):
    """steps: dicts with exercise, hold (seconds), move (seconds to get there), line ("feet" or "hands": what stays on its place), and at, mirror."""
    K = []
    for s in steps:
        Q, p = held(s["exercise"], s.get("at"), s.get("mirror", False))
        z = lambda Q, p, k: np.mean([world(Q, p, f"{k}_{x}")[0][2] for x in "rl"])
        if K:  # put it where the last one left its hands or feet
            q0, p0 = K[-1]; k = s.get("line", "feet")
            if k == "front": a = max(world(Q, p, f"foot_{x}")[0][2] for x in "rl"); b = max(world(q0, p0, f"foot_{x}")[0][2] for x in "rl")
            else: a = z(Q, p, k[:-1] if k == "hands" else "foot"); b = z(q0, p0, k[:-1] if k == "hands" else "foot")
            p = p + [0, 0, b - a]
        K.append((Q, p))
    frames, marks, t = [], [], 0.
    for i, s in enumerate(steps):
        if i:
            (A, pa), (B, pb) = K[i - 1], K[i]; n = round(s["move"] * FPS); ends = {}
            for l in LIMBS: ends[l] = (*world(A, pa, l), *world(B, pb, l))
            for f in range(1, n + 1):
                w = f / n; u = ease(w); Q = {j: slerp(A.get(j, IDENT), B.get(j, IDENT), u) for j in A.keys() | B.keys()}; hips = world(A, pa, "pelvis")[0] * (1 - u) + world(B, pb, "pelvis")[0] * u + [0, s.get("rise", 0) * np.sin(np.pi * u), 0]; p = hips - rot(Q.get("root", IDENT), S["pelvis"][1])  # the hips go straight from one place to the other
                for l, (a, b) in LIMBS.items():
                    x0, q0, x1, q1 = ends[l]; low = max(x0[1], x1[1]); step = np.linalg.norm((x1 - x0)[[0, 2]])
                    if low > .24 or (l[:4] == "hand" and step > .5): continue   # not on the floor at both ends
                    far = step > .25; lift = (.11 if l[:4] == "foot" else .05) * np.sin(np.pi * u) if far else 0
                    target = x0 + (x1 - x0) * u + [0, lift, 0]; reach(Q, p, a, b, l, target, slerp(q0, q1, u))
                    for _ in range(3):  # nothing goes through the floor
                        y = lowest(Q, p, l[-1], ("foot", "toes") if l[:4] == "foot" else ("hand",)) - (.012 if far and .1 < u < .9 else 0)
                        if y < -.002: target = target + [0, -y, 0]; reach(Q, p, a, b, l, target, slerp(q0, q1, u))
                frames.append((Q, p))
            t += n / FPS
        marks.append(round(t, 3)); m = round(s["hold"] * FPS); frames += [K[i]] * (m if i else m + 1); t += m / FPS
    return frames, marks


def write(name, seq):
    frames, marks = build(seq["steps"]); J = sorted({j for Q, _ in frames for j in Q}); R = {}
    for j in J + list(EASE):
        q = [Q.get(j, IDENT) if j not in EASE else slerp(IDENT, Q.get(EASE[j][0], IDENT), EASE[j][1]) for Q, _ in frames]; q = [np.round(x if i == 0 or x @ q[i - 1] >= 0 else -x, 4) for i, x in enumerate(q)]
        if any(np.abs(x[:3]).max() > 5e-5 for x in q): R[j] = [[float(v) or 0 for v in x] for x in (q if any((x != q[0]).any() for x in q) else q[:1])]
    P = [[round(float(v), 4) or 0 for v in p] for _, p in frames]; n = len(frames)
    # when each step starts: as the figure leaves the one before; a passing position belongs to the step after it
    named, start = [], 0.
    for s, at in zip(seq["steps"], marks):
        if not s.get("passing"): named.append({"time": round(start, 2), "exercise": s["exercise"], **({"breath": s["breath"]} if "breath" in s else {})}); start = at + s["hold"]
    m = {"format": 1, "duration": round((n - 1) / FPS, 4), "fps": FPS, "frames": n, "loop": True, "checkAt": [0.3, marks[seq["show"]] + .2], "centre": seq["centre"], "reach": seq["reach"], "props": [], "dumbbells": [], "steps": named, "rootTranslation": P, "rotations": R}
    open(os.path.join(ROOT, f"motion/{name}.json"), "w").write(json.dumps(m, separators=(",", ":")) + "\n"); print(name, n, "frames", m["duration"], "s", os.path.getsize(os.path.join(ROOT, f"motion/{name}.json")) // 1000, "kB", marks)


step = lambda exercise, move=1.5, hold=.9, line="feet", **k: dict(exercise=exercise, move=move, hold=hold, line=line, **k)
SEQUENCES = {"sun_salutation_a": dict(show=8, centre=[0, .82, .35], reach=2.5, steps=[
    step("mountain_pose", 0, 1.0), step("arms_overhead", 1.6, breath="in"), step("forward_fold", 2.0, breath="out"), step("half_forward_bend", 1.2, .7, breath="in"),
    step("low_lunge", 1.3, .15, "front", at=.2, passing=True), step("plank_pose", 1.4, .7, "hands", rise=.10, breath="out"), step("chaturanga", 1.3, .6, "hands", breath="out"), step("upward_dog", 1.3, .9, "hands", breath="in"),
    step("downward_dog", 1.6, 3.5, "hands", breath="out"), step("low_lunge", 1.4, .15, "hands", at=.2, mirror=True, rise=.03, passing=True), step("half_forward_bend", 1.3, .7, "front", breath="in"),
    step("forward_fold", 1.2, .8, breath="out"), step("arms_overhead", 2.0, breath="in"), step("mountain_pose", 1.6, .6, breath="out")])}

if __name__ == "__main__":
    for n in sys.argv[1:]: write(n, SEQUENCES[n])
