"""After `pipeline motion`: puts the dumbbells, the barbell, the kettlebell, the band or the straps in place frame by frame, checks them, and writes what the pages play.
Run inside the rig's checkout: python finish.py <baked.json> <out.json>"""
import json, sys
import numpy as np
from pipeline import model, pose

BELL = {"handle": 0.014, "head": 0.058, "plate": 0.055, "length": 0.27}
BIG = {"handle": 0.014, "head": 0.075, "plate": 0.065, "length": 0.32}
BAR = {"handle": 0.014, "head": 0.225, "plate": 0.05, "length": 2.2, "sleeve": 0.365}  # a barbell: one plate a side, `sleeve` metres of the bar stick out beyond it
KETTLE = {"handle": 0.015, "width": 0.2, "drop": 0.165, "ball": 0.095, "base": 0.085}  # a kettlebell: radius of the handle and its outside width, from the middle of the handle to the middle of the ball, radius of the ball, from its middle to the flat base
import os
META = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "holds.json")))
HOLDS = {n: m.get("bells", []) for n, m in META.items()}
PALM = {"r": [-.0247, -.0639, .0456], "l": [.0247, -.0639, .0456]}
ALONG = {"r": [.971254, .229864, .06188], "l": [-.971254, .229864, .06188]}
HELD = {s: [p + .010 * a for p, a in zip(PALM[s], ALONG[s])] for s in "rl"}  # the middle of the closed hand, where the middle of a dumbbell in one hand goes: PALM, the rig's own palm point, is 10 mm nearer to the thumb. The same number is in recentre.py
FLAT = {"r": [-.0015, -.0361, .0323], "l": [.0015, -.0361, .0323]}
OUT = {"r": [.162, .26, .952], "l": [-.162, .26, .952]}

def unit(v): return v / np.linalg.norm(v)
def z_to(a, up):
    """Quaternion (x, y, z, w) of a frame with z along `a`."""
    z = unit(a); x = np.cross(up, z); x = unit(x if np.linalg.norm(x) > 1e-3 else np.cross([1, 0, 0], z)); y = np.cross(z, x)
    return np.asarray(pose.mat_quat(np.stack([x, y, z], 1)))

def pose_z(q):
    """The direction of the handle for a rotation (x, y, z, w)."""
    x, y, z, w = q; return np.array([2 * (x * z + w * y), 2 * (y * z - w * x), 1 - 2 * (x * x + y * y)])

def inside(P, at, axis, size):
    """How far each point lies inside the dumbbell (metres; negative outside): (handle, heads)."""
    d = P - at; s = d @ axis; r = np.linalg.norm(d - s[:, None] * axis, axis=1); half = size["length"] / 2; end = half - size.get("sleeve", 0)
    heads = np.minimum(size["head"] - r, np.minimum(np.abs(s) - (end - size["plate"]), end - np.abs(s)))
    handle = np.minimum(size["handle"] - r, half - np.abs(s))
    return handle, heads

def tilted(prop):
    """Rows: the pad's own x, y (out of it) and z (along it) in the world; `tilt` degrees its far end is raised."""
    a = np.radians(prop.get("tilt", 0)); return np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])

def slope(spec, X, owner):
    """A sloped pad laid against the body at the first frame: 6 mm into the skin of the named joints, `along` past their middle."""
    p = {"id": spec.get("id", "slope"), "kind": "box", "size": spec["size"], "finish": spec.get("finish", "rubber"), "edge": .02, "tilt": spec["tilt"]}; R = tilted(p)
    Y = X[np.isin(owner, spec["on"])] @ R.T; c = np.array([spec.get("x", 0), Y[:, 1].min() + spec.get("press", .006) - spec["size"][1] / 2, (Y[:, 2].min() + Y[:, 2].max()) / 2 + spec.get("along", 0)])
    p["at"] = (c @ R).round(4).tolist(); return p

def box_gap(P, prop):
    q = np.abs((P - prop["at"]) @ tilted(prop).T) - np.array(prop["size"]) / 2
    return np.where((q > 0).any(1), np.linalg.norm(np.maximum(q, 0), axis=1), q.max(1))

def rim(at, axis, size):
    u = unit(np.cross(axis, [0.3, 1, 0.2])); v = np.cross(axis, u); t = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    ring = size["head"] * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * v); half = size["length"] / 2 - size.get("sleeve", 0)
    return np.concatenate([at + s * axis + ring for s in (half, half - size["plate"], -half, size["plate"] - half)])

# ---- kettlebell. Its own frame: the grip along z, the ball below it along -y. `bells` says which hands: kettle_r, kettle_l, kettle_both (side by side on the grip) or kettle_horns (a hand on each side of the handle).
# The ball can only swing round the line of the grip. `ball` in the clip's settings says where it is, one word or [[second, word], ...] (between two entries it swings from one to the other by the shorter way):
#   arm      it goes on in the line of the forearm, away from the elbow (a hanging arm, a swing)
#   down     it hangs straight down
#   forearm  it lies on the back of the forearm: turned from there until it just touches the skin, one angle for the whole clip (the rack, overhead)
# On the horns the ball is on the thumbs' side of the hands, or with `ball`: "under" on the side of the little fingers.
def handle_line(size):
    """The middle line of the handle, from ball to ball: also drawn so in viewer/src/figure.js."""
    w, d = size["width"] / 2 - size["handle"], size["drop"]
    return np.array([[0, y * d, z * w] for y, z in ((-.70, -.82), (-.36, -1), (-.12, -.94), (0, -.65), (0, .65), (-.12, .94), (-.36, 1), (-.70, .82))])

def in_kettle(P, at, T, size):
    """How far each point lies inside the kettlebell (metres; negative outside): (handle, ball). T: its axes as columns."""
    X = (P - at) @ T; c = X + [0, size["drop"], 0]; L = handle_line(size); far = np.full(len(X), 9.)
    for a, b in zip(L, L[1:]): far = np.minimum(far, np.linalg.norm(X - a - np.clip((X - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1)[:, None] * (b - a), axis=1))
    return size["handle"] - far, np.minimum(size["ball"] - np.linalg.norm(c, axis=1), c[:, 1] + size["base"])

def kettle_shell(at, T, size):
    i = np.arange(300) + .5; y = 1 - 2 * i / 300; a = i * 2.399963; c = size["ball"] * np.stack([np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)], 1)
    c[:, 1] = np.maximum(c[:, 1], -size["base"]); L = handle_line(size)
    return at + np.concatenate([c - [0, size["drop"], 0], *(L + o for o in size["handle"] * np.array([[0, 1, 0], [1, 0, 0], [-1, 0, 0]]))]) @ T.T

def kettle(which, spec, world, at, fps, skin_at, owner):
    """Place and axes of the kettlebell in every frame, and a line about it."""
    size = KETTLE; hands = {"both": "rl", "horns": "rl"}.get(which, which); F = len(world); said = spec.get("ball", "arm"); plan = said if isinstance(said, list) else [[0, said]]; rest = None
    def frame(f):
        R = {s: world[f, at["hand_" + s], :3, :3] for s in hands}; H = {s: world[f, at["hand_" + s], :3, 3] for s in hands}; grip = {s: H[s] + R[s] @ PALM[s] for s in hands}
        pos = sum(grip.values()) / len(hands); z = unit(grip["l"] - grip["r"]) if len(hands) == 2 else unit(R[which] @ ALONG[which]); flat = lambda v: unit(v - (v @ z) * z)
        elbow = flat(sum(unit(world[f, at["forearm_" + s], :3, 3] - H[s]) for s in hands)); back = flat(-sum(R[s] @ OUT[s] for s in hands)); side = np.cross(z, elbow); side = side * np.sign(side @ back)
        return R, pos, z, elbow, side
    def axes(f, deg):  # deg: round the grip from the elbow's side, 90 = the back of the hand
        _, pos, z, e, b = frame(f); a = np.radians(deg); up = -(np.cos(a) * e + np.sin(a) * b); return pos, np.stack([np.cross(up, z), up, z], 1)
    if any(w == "forearm" for _, w in plan):
        on = [t for t, w in plan if w == "forearm"]; frames = [f for f in range(0, F, 15) if len(plan) == 1 or min(on) <= f / fps <= max(on)] or [int(on[0] * fps)]; rest = 30
        for f in frames:
            P = skin_at(f)[np.isin(owner, [f"{j}_{which}" for j in ("radius", "forearm")])]; deep = {d: max(q.max() for q in in_kettle(P, *axes(f, d), size)) for d in range(30, 151, 2)}
            rest = max(rest, next((d for d in deep if deep[d] < .002), min(deep, key=deep.get)))
    def angle(f, w):
        if w != "down": return {"arm": 180, "forearm": rest}[w]
        _, _, _, e, b = frame(f); return float(np.degrees(np.arctan2(-b[1], -e[1])))
    out = []
    for f in range(F):
        if which == "horns":
            R, pos, z, _, _ = frame(f); d = sum(R[s] @ ALONG[s] for s in "rl") * (1 if said == "under" else -1); up = -unit(d - (d @ z) * z); out.append((pos + up * .36 * size["drop"], np.stack([np.cross(up, z), up, z], 1))); continue
        t = f / fps; i = max([k for k, (a, _) in enumerate(plan) if a <= t], default=0); a = angle(f, plan[i][1])
        if i + 1 < len(plan) and t > plan[i][0]:
            u = (t - plan[i][0]) / (plan[i + 1][0] - plan[i][0]); a += ((angle(f, plan[i + 1][1]) - a + 180) % 360 - 180) * u * u * (3 - 2 * u)
        out.append(axes(f, a))
    note = f"grip up to {max(np.degrees(np.arcsin(min(1, abs(T[1, 2])))) for _, T in out):.0f} deg off level"
    if len(hands) == 2:
        turn = [float(np.degrees(np.arccos(min(1, abs(unit(frame(f)[0][s] @ ALONG[s]) @ out[f][1][:, 1 if which == "horns" else 2]))))) for f in range(F) for s in "rl"]
        gaps = [float(np.linalg.norm(np.subtract(*(world[f, at["hand_" + s], :3, 3] + world[f, at["hand_" + s], :3, :3] @ PALM[s] for s in "rl")))) for f in range(F)]; note += f"; hands up to {max(turn):.0f} deg off the handle, {min(gaps)*1000:.0f} ({np.argmin(gaps) / fps:.1f}s) to {max(gaps)*1000:.0f} mm ({np.argmax(gaps) / fps:.1f}s) apart"
    if rest: note += f"; on the forearm at {rest} deg"
    return out, note

# ---- resistance band. `band` in the clip's settings: {"kind": "tube" (a handle in each hand), "loop" (a long loop, one end in each hand), "neck" (a long loop under the feet and round the back of the neck, held in front of the shoulders),
#   "through" (a long loop from a post between the legs to both hands) or "mini" (round both legs: "round" the joints of the lower and upper end, "up" metres above the lower one; with "post" a tube from there to the ring),
#   "feet": which feet stand on it, "sole": it lies on the soles of raised feet, not under them, "post": [x, y, z] where it is fixed, "hands": which hands hold it, "near": the parts to measure its distance from, "push": the way (x away from the middle) it gives way where a straight line would cut the body, "over": the parts it lies on}
TUBE, LOOP, MINI = {"radius": .006}, {"radius": .005}, {"width": .05, "thick": .004}
GRIP, STRAP, NECK = {"radius": .0145}, {"radius": .0035}, .12  # the handle, its strap, and from the grip to where the strap meets the tube

def outline(Q):
    """Convex outline of points in a plane."""
    Q = sorted(map(tuple, Q)); turn = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    def half(R):
        H = []
        for p in R:
            while len(H) > 1 and turn(H[-2], H[-1], p) <= 0: H.pop()
            H.append(p)
        return H[:-1]
    return np.array(half(Q) + half(Q[::-1]))

def taut(a, b, push, S, r, far):
    """The band from a to b, bent towards `push` only as far as the skin S asks: how far it stands off the straight line at 16 places up to `far` metres before b, and those places."""
    L = np.linalg.norm(b - a); u = (b - a) / L; e = unit(push - (push @ u) * u); D = S - a; t = D @ u; h = D @ e + r + .001
    on = (np.abs(D @ np.cross(u, e)) < r + .006) & (t > .01) & (t < L - .01) & (h > 0); s = np.linspace(0, L - far, 17)[1:]; H = [(0., 0.)]
    for p in sorted(zip(t[on], h[on])) + [(L, 0.)]:
        while len(H) > 1 and (H[-1][1] - H[-2][1]) * (p[0] - H[-2][0]) <= (p[1] - H[-2][1]) * (H[-1][0] - H[-2][0]): H.pop()
        H.append(p)
    return np.interp(s, *zip(*H)), a + s[:, None] * u, e

# ---- suspension trainer. `band` in the clip's settings: {"kind": "straps", "anchor": [x, y, z], "feet": which feet hang in a loop (without it the hands hold the handles; one letter: both straps carry that foot), "hands": "r" or "l" when both straps go to one handle in that hand, "sling": where the loop passes the foot, in the foot's frame of the left side}.
# The straps do not stretch: the poses keep the length, this only draws straight lines and says how well.
WEB, WEBBING, SLING, YOKE, HALF = {"width": .028, "thick": .003}, {"radius": .004}, {"width": .034, "thick": .004}, .13, .0635  # the strap, the webbing of the handle, the foot loop, from the grip to where its webbing meets the strap, half the grip

def straps(spec, world, at, fps, skin_at, owner):
    """The lines of a suspension trainer (see docs/format.md) and a line about it."""
    F = len(world); A = np.array(spec["anchor"], float); feet = spec.get("feet", ""); lines, notes = [], []
    def near(P, Q, skip):  # the skin nearest to the lines from P to Q
        keep = ~np.array([o.startswith(skip) for o in owner]); best = (9, "", 0)
        for f in range(0, F, 5):
            X = skin_at(f)[keep]; v = Q[f] - P[f]; t = np.clip((X - P[f]) @ v / (v @ v), 0, 1); d = np.linalg.norm(X - P[f] - t[:, None] * v, axis=1); i = d.argmin(); best = min(best, (d[i], owner[keep][i], f))
        return f"{best[0]*1000:.0f} mm from {best[1]} at {best[2] / fps:.1f}s"
    def strand(s, grip, line, gap, skip, off):
        d = A - grip; L = np.linalg.norm(d, axis=1); d /= L[:, None]; yoke = grip + YOKE * d; w = np.array([1., 0, 0]) - d[:, :1] * d; w /= np.linalg.norm(w, axis=1)[:, None]; e = np.cross(d, w) * .0025; ends = [grip - HALF * line, grip + HALF * line]; top = np.tile(A + gap, (F, 1))
        lines.extend([{"size": WEB, "closed": True, "finish": "rubber", "path": np.array([top + e, top - e, yoke - e, yoke + e])}, {"size": GRIP, "closed": False, "finish": "rubber", "path": np.array(ends)}, {"size": WEBBING, "closed": False, "finish": "rubber", "path": np.array([ends[0], yoke, ends[1]])}])
        notes.append(f"{s}{off} length {L[0]*100:.1f} cm at the start, {L.min()*100:.1f} ({L.argmin() / fps:.1f}s) to {L.max()*100:.1f} ({L.argmax() / fps:.1f}s); grip {np.degrees(np.arccos(np.abs((d * line).sum(1)))).min():.0f} to {np.degrees(np.arccos(np.abs((d * line).sum(1)))).max():.0f} deg to the strap; strap {near(yoke, top, skip)}; webbing {near(ends[0], yoke, skip)}, {near(ends[1], yoke, skip)}")
    if not feet:
        hands = spec.get("hands", "rl")
        for s, m in (("r", -1), ("l", 1)):
            if s not in hands: continue
            R = world[:, at["hand_" + s], :3, :3]
            for off, q in (("", m),) if len(hands) == 2 else ((" first", -1), (" second", 1)):
                strand(s, world[:, at["hand_" + s], :3, 3] + R @ PALM[s], R @ np.array(ALONG[s]), np.array([.014 * q, 0, 0]), tuple(f"{j}_{i:02d}_{s}" for j in ("index", "middle", "ring", "little", "thumb") for i in (1, 2, 3)) + (f"hand_{s}",), off)
                if off == " second": del lines[-2:]  # one handle: its grip and webbing are there already
            d = A - world[:, at["hand_" + s], :3, 3]; d /= np.linalg.norm(d, axis=1)[:, None]; a = world[:, at["hand_" + s], :3, 3] - world[:, at["forearm_" + s], :3, 3]; a /= np.linalg.norm(a, axis=1)[:, None]; q = np.degrees(np.arccos(np.clip((a * d).sum(1), -1, 1))); notes.append(f"forearm {q.min():.0f} to {q.max():.0f} deg to the strap")
    for s in feet:
        m = -1 if s == "r" else 1; R = world[:, at["foot_" + s], :3, :3]; o = np.array(spec.get("sling", [0, 0, .035]), float) * [m, 1, 1]; p = world[:, at["foot_" + s], :3, 3] + R @ o; own = np.array([q[-2:] == "_" + s and q.startswith(("foot", "toes", "shin")) for q in owner]); ring = []; grip = []; line = []; up = .10
        for f in [*range(0, F, 5), *range(F)]:  # first round: how far above the foot the grip has to be
            d = unit(A - p[f]); x = R[f][:, 0]; x = unit(x - (x @ d) * d); n = np.cross(x, d); D = skin_at(f)[own] - p[f]; D = D[(np.abs(D @ n) < SLING["width"] / 2) & (np.linalg.norm(D, axis=1) < .12)]; Q = np.stack([D @ x, D @ d], 1); c = (Q.min(0) + Q.max(0)) / 2; up = max(up, Q[:, 1].max() + .03)
            H = outline(np.concatenate([Q, [[-HALF, up], [HALF, up]]])); E = np.roll(H, -1, 0) - H; N = np.stack([E[:, 1], -E[:, 0]], 1) / np.linalg.norm(E, axis=1)[:, None]; k = (N * H).sum(1) + .003; a0, a1 = (np.arctan2(up - c[1], q * HALF - c[0]) for q in (1, -1)); row = []
            for a in np.linspace(a1, a0 + 2 * np.pi, 14): v = np.array([np.cos(a), np.sin(a)]); g = N @ v; q = c + v * min((k - N @ c)[g > 1e-9] / g[g > 1e-9]); row.append(p[f] + q[0] * x + q[1] * d)
            ring.append(row); grip.append(p[f] + up * d); line.append(x)
        ring, grip, line = (q[-F:] for q in (ring, grip, line))
        lines.append({"size": SLING, "closed": True, "finish": "rubber", "path": np.array(ring).transpose(1, 0, 2)}); grip, line = np.array(grip), np.array(line); n = np.cross(line, A - grip); n /= np.linalg.norm(n, axis=1)[:, None]
        for off, q in ((" first", -.017), (" second", .017)) if len(feet) == 1 else (("", 0),): strand(s, grip + q * n, line, np.array([(.014 * np.sign(q) if q else .014 * m), 0, 0]), (f"foot_{s}", f"toes_{s}"), off)
        L = np.linalg.norm(A - p, axis=1); notes.append(f"foot {s} to the anchor {L.min()*100:.1f} to {L.max()*100:.1f} cm")
    return lines, "straps: " + "; ".join(notes)

def band(spec, world, at, fps, skin_at, owner):
    """The lines of the band (see docs/format.md) and a line about it."""
    if spec["kind"] == "straps": return straps(spec, world, at, fps, skin_at, owner)
    F = len(world); kind = spec["kind"]; part = lambda *names: np.array([o.startswith(names) for o in owner]); soft = np.exp(-(np.arange(-4, 5) / 2.) ** 2 / 2); soft /= soft.sum()
    smooth = lambda A: np.stack([np.convolve(np.concatenate([c[-5:-1], c, c[1:5]]), soft, "valid") for c in np.asarray(A).reshape(F, -1).T], 1).reshape(np.shape(A))  # over time; the clip is a loop
    length = lambda P, closed=False: np.linalg.norm(np.diff(np.concatenate([P, P[:1]]) if closed else P, axis=0), axis=2).sum(0)
    said = lambda L: f"length {L[0]*100:.0f} cm at the start, {L.min()*100:.0f} ({L.argmin() / fps:.1f}s) to {L.max()*100:.0f} cm ({L.argmax() / fps:.1f}s), {L.max() / L.min():.2f} times"
    if kind == "mini":
        low, high = spec.get("round", ("shin", "thigh")); legs = part(low, high); way = np.radians(np.linspace(90, 270, 10)); out = []
        for f in range(F):
            w = world[f]; J = lambda n: w[at[n], :3, 3]; c = {s: J(f"{low}_{s}") + spec.get("up", .075) * unit(J(f"{high}_{s}") - J(f"{low}_{s}")) for s in "rl"}; x = unit(c["l"] - c["r"]); o = (c["r"] + c["l"]) / 2
            n = sum(unit(J(f"{high}_{s}") - J(f"{low}_{s}")) for s in "rl"); n = unit(n - (n @ x) * x); y = np.cross(n, x); D = skin_at(f)[legs] - o; D = D[(np.abs(D @ n) < MINI["width"] / 2) & (np.min([np.linalg.norm(D + o - c[s], axis=1) for s in "rl"], axis=0) < .11)]; H = outline(np.stack([D @ x, D @ y], 1)); E = np.roll(H, -1, 0) - H; N = np.stack([E[:, 1], -E[:, 0]], 1) / np.linalg.norm(E, axis=1)[:, None]; k = (N * H).sum(1) + MINI["thick"] / 2 + .001
            ring = []
            for s, more in (("r", 0), ("l", np.pi)):  # from the middle of each thigh outwards to the outline
                q = np.array([(c[s] - o) @ x, (c[s] - o) @ y])
                for a in way + more: v = np.array([np.cos(a), np.sin(a)]); g = N @ v; d = min((k - N @ q)[g > 1e-9] / g[g > 1e-9]); p = q + d * v; ring.append(o + p[0] * x + p[1] * y)
            out.append(ring)
        P = smooth(out).transpose(1, 0, 2); lines = [{"size": MINI, "closed": True, "path": P}]
        if spec.get("post"):  # from there one tube to the ring, between the legs on their back side
            A, B = np.array(spec["post"], float), (P[0] + P[-1]) / 2; near = 9
            for f in range(0, F, 5): D = skin_at(f) - A; L = np.linalg.norm(B[f] - A); u = (B[f] - A) / L; t = D @ u; near = min(near, np.linalg.norm(D - t[:, None] * u, axis=1)[(t > 0) & (t < L)].min())
            Q = np.array([np.tile(A, (F, 1)), B]); return lines + [{"size": TUBE, "closed": False, "path": Q}], "band: " + said(length(Q)) + f"; nearest skin {near*1000:.0f} mm; the ring is at {B[0].round(2).tolist()} at the start"
        return lines, "band: " + said(length(P, True))
    size = TUBE if kind == "tube" else LOOP; r = size["radius"]; post = spec.get("post"); feet = "" if post else spec.get("feet", "rl"); hands = spec.get("hands", "rl"); X0 = skin_at(0); edge = {}; sole = []
    for s in feet:  # where it comes out from under the arch of the foot, on both sides
        B = lambda j, o: world[0, at[f"{j}_{s}"], :3, 3] + world[0, at[f"{j}_{s}"], :3, :3] @ np.array(o); heel, ball = B("foot", [.0056 if s == "r" else -.0056, -.0592, -.0243]), B("toes", [0, -.014, 0]); go = (ball - heel) * [1, 0, 1]; go = unit(go); across = np.array([go[2], 0, -go[0]]); mid = (heel + ball) / 2
        D = X0[part("foot_" + s, "toes_" + s)] - mid
        if spec.get("sole"):  # the foot points up: across the sole, outside the skin
            go = unit(ball - heel); out = unit(np.cross([1, 0, 0], go)); out = out * np.sign(out @ (mid - world[0, at["foot_" + s], :3, 3])); across = np.cross(go, out); across = across * np.sign(across[0]); D = D[np.abs(D @ go) < .02]; top = (D @ out).max(); l = D[D @ out > top - .025] @ across
            edge[s] = [mid + across * q + out * (top + r) for q in (l.min() - r, l.max() + r)], go; continue
        D = D[(np.abs(D @ go) < .02) & (D[:, 1] + mid[1] < .03)]; l = D @ across; sole.append(D[np.abs(l) < .015, 1].min() + mid[1]); edge[s] = [np.array([*(mid + across * q)[[0]], r, (mid + across * q)[2]]) for q in (l.min() - r, l.max() + r)], go  # towards the right, towards the left
    start = lambda s, dz: (edge[s if s in feet else feet][0][0 if s == "r" else 1]) + dz * edge[s if s in feet else feet][1]
    hold = {s: (world[:, at["hand_" + s], :3, 3] + world[:, at["hand_" + s], :3, :3] @ PALM[s], world[:, at["hand_" + s], :3, :3] @ np.array(ALONG[s])) for s in "rl"}; over = part(*spec.get("over", ("thigh", "shin", "foot", "pelvis", "spine"))); arms = part(*spec["near"]) if "near" in spec else part("upper_arm", "forearm", "radius") & ~over
    def strand(s, A, B, far):  # from A, at the feet or the post, to B, for every frame
        H, points, near = [], [], (9, 0); A = np.broadcast_to(A, (F, 3)); push = np.array(spec.get("push", [1, 0, 0]), float) * [-1 if s == "r" else 1, 1, 1]; own = over & np.array([o[-2:] != ("_l" if s == "r" else "_r") or not o.startswith(("upper_arm", "forearm", "radius")) for o in owner])
        for f in range(F): h, p, e = taut(A[f], B[f], push, skin_at(f)[own], r, far); H.append(h); points.append((p, e))
        H = smooth(H); P = np.array([p + h[:, None] * e for h, (p, e) in zip(H, points)])
        for f in range(0, F, 5): d = np.linalg.norm(skin_at(f)[arms][:, None] - P[f][None], axis=2).min() if arms.any() else 9; near = min(near, (d, f))
        P = np.concatenate([A[:, None], P], 1).transpose(1, 0, 2); notes.append(f"{s} bends up to {H.max()*100:.1f} cm round the body at {H.max(1).argmax() / fps:.1f}s" + (f", nearest other skin {near[0]*1000:.0f} mm at {near[1] / fps:.1f}s" if arms.any() else "")); keep = list(range(len(P)))
        while True:  # points that a straight piece passes within 1.5 mm of in every frame are left out
            best = min(((max(np.linalg.norm(P[j] - P[a] - (((P[j] - P[a]) * (P[b] - P[a])).sum(1) / ((P[b] - P[a]) ** 2).sum(1))[:, None] * (P[b] - P[a]), axis=1).max() for j in range(a + 1, b)), b_, i) for i, (a, b_, b) in enumerate(zip(keep, keep[1:], keep[2:]), 1)), default=(9, 0, 0))
            if best[0] > .0015: return P[keep]
            keep.pop(best[2])
    notes = []; lines = []
    if kind == "tube":
        S = {s: strand(s, start(s, 0) if feet else np.array(post, float), hold[s][0], NECK) for s in hands}; P = np.concatenate([S["r"][::-1], S["l"]]) if len(hands) == 2 else S[hands]; lines.append({"size": TUBE, "closed": False, "path": P}); L = length(P)
        if post: lines.append({"size": TUBE, "closed": True, "path": (np.array(post) + .046 * np.array([[-1, 0, -1], [-1, 0, 1], [1, 0, 1], [1, 0, -1]]))[:, None]})  # its knot round the post
        for s in hands:
            ends = [hold[s][0] + q * hold[s][1] for q in (-.0635, .0635)]; lines += [{"size": GRIP, "closed": False, "finish": "rubber", "path": np.array(ends)}, {"size": STRAP, "closed": False, "path": np.array([ends[0], S[s][-1], ends[1]])}]
            pull = [float(np.degrees(np.arccos(np.clip(unit(S[s][-1, f] - hold[s][0][f]) @ unit(world[f, at["forearm_" + s], :3, 3] - world[f, at["hand_" + s], :3, 3]), -1, 1)))) for f in range(F)]; notes.append(f"{s} pull against the forearm {pull[0]:.0f} deg at the start, {min(pull):.0f} to {max(pull):.0f}")
    elif kind == "neck":
        skin = part("neck", "spine_05", "head"); turn = np.radians(np.linspace(-15, 195, 9)); ring = []
        for f in range(F):  # from the right side of the neck round the back to the left side, level with its lowest joint
            x, n, z = world[f, at["spine_05"], :3, :3].T; o = world[f, at["neck_01"], :3, 3] + spec.get("up", 0) * n; D = skin_at(f)[skin] - o; D = D[(np.abs(D @ n) < .008) & (np.linalg.norm(D, axis=1) < .11)]
            H = outline(np.stack([D @ x, D @ z], 1)); E = np.roll(H, -1, 0) - H; N = np.stack([E[:, 1], -E[:, 0]], 1) / np.linalg.norm(E, axis=1)[:, None]; k = (N * H).sum(1) + r + .001; q = (H.min(0) + H.max(0)) / 2; row = []
            for a in turn: v = np.array([-np.cos(a), -np.sin(a)]); g = N @ v; p = q + v * min((k - N @ q)[g > 1e-9] / g[g > 1e-9]); row.append(o + p[0] * x + p[1] * z)
            ring.append(row)
        ring = smooth(ring).transpose(1, 0, 2); S = {s: np.concatenate([strand(s, start(s, 0), hold[s][0], 0), strand(s, hold[s][0], e, 0)[1:-1]]) for s, e in (("r", ring[0]), ("l", ring[-1]))}
        P = np.concatenate([S["r"], ring, S["l"][::-1]]); lines.append({"size": LOOP, "closed": True, "path": P}); L = length(P, True)
    elif kind == "through":
        mid = (hold["r"][0] + hold["l"][0]) / 2; line = hold["l"][0] - hold["r"][0]; line /= np.linalg.norm(line, axis=1)[:, None]; S = [strand(s, np.array(post) + [m * .046, 0, .046], mid + m * .012 * line, 0) for s, m in (("r", -1), ("l", 1))]; still = lambda m: np.tile(np.array(post) + [m * .046, 0, -.046], (1, F, 1))
        P = np.concatenate([still(-1), S[0], [hold["r"][0] - .04 * line, hold["l"][0] + .04 * line], S[1][::-1], still(1)]); lines.append({"size": LOOP, "closed": True, "path": P}); L = length(S[0])
    else:
        S = {(s, q): strand(s, start(s, -q * .012), hold[s][0] + q * .045 * hold[s][1], 0) for s in "rl" for q in (-1, 1)}; P = np.concatenate([S["r", -1][::-1], S["l", -1], S["l", 1][::-1], S["r", 1]]); lines.append({"size": LOOP, "closed": True, "path": P}); L = length(P, True) / 2
    return lines, "band: " + said(L) + "; " + (f"{(2 * r - min(sole))*1000:.0f} mm into the sole; " if sole else "") + "; ".join(notes)

def main(src, dst):
    m = model.build(); sk = m.skeleton; names = list(sk.names); at = {n: i for i, n in enumerate(names)}
    data = json.load(open(src)); out = {}
    V, J, W = (np.concatenate([getattr(l, k) for l in m.layers.values()]) for k in ("V", "joints", "weights"))
    pick = np.arange(0, len(V), 5); V, J, W = V[pick].astype(float), J[pick], W[pick]
    owner = np.array(names)[J[np.arange(len(J)), W.argmax(1)]]
    handish = np.array([any(o.startswith(p) for p in ("hand", "index", "middle", "ring", "little", "thumb", "radius")) for o in owner])
    clips = data["clips"] if isinstance(data["clips"], dict) else {c["name"]: c for c in data["clips"]}
    for name, c in clips.items():
        if not c["loop"]:  # there and back: the same frames again in reverse
            c["rotations"] = {j: r + r[-2::-1] for j, r in c["rotations"].items()}; c["rootTranslation"] += c["rootTranslation"][-2::-1]
            c["frames"] = 2 * c["frames"] - 1; c["duration"] *= 2; c["loop"] = True
        F = c["frames"]; q = np.tile([0., 0, 0, 1], (F, len(names), 1))
        for j, r in c["rotations"].items(): q[:, at[j]] = r
        world = pose.world_matrices(sk, q, np.array(c["rootTranslation"]))
        clip = {k: c[k] for k in ("duration", "fps", "frames", "loop", "rootTranslation", "rotations")}
        clip["props"] = data["setups"].get(c.get("setup"), {}).get("props", []) if isinstance(data.get("setups"), dict) else []
        spec = META.get(name, {}); X0 = pose.skin(V, J, W, pose.skin_matrices(sk, world[0]))
        if "lowest" in spec:  # held by nothing the rig knows: lifted so that the lowest skin is this high
            up = spec["lowest"] - X0[:, 1].min(); clip["rootTranslation"] = [[x, y + up, z] for x, y, z in clip["rootTranslation"]]; world[:, :, 1, 3] += up; X0[:, 1] += up
        clip["props"] = list(clip["props"])
        for o in spec.get("slopes", []):
            p = slope(o, X0, owner); clip["props"].append(p); y = p["at"][1] - .06
            if o.get("post", True): clip["props"] += [{"id": "post", "kind": "box", "at": [p["at"][0], y / 2, p["at"][2]], "size": [.05, y, .05], "finish": "steel", "edge": .005}, {"id": "base", "kind": "box", "at": [p["at"][0], .02, p["at"][2]], "size": [.40, .04, .06], "finish": "steel", "edge": .005}]
        for i, (j, o) in enumerate(spec.get("pads", [])):  # rollers across both legs, on a post
            c0 = np.mean([world[0, at[f"{j}_{x}"], :3, 3] + world[0, at[f"{j}_{x}"], :3, :3] @ np.array(o) for x in "rl"], axis=0).round(3).tolist()
            clip["props"].append({"id": f"roller_{i}", "kind": "box", "at": c0, "size": [.46, .10, .10], "finish": "rubber", "edge": .045})
            clip["props"].append({"id": f"roller_post_{i}", "kind": "box", "at": [0, c0[1] / 2, c0[2]], "size": [.04, c0[1], .04], "finish": "steel", "edge": .005})
        bells, notes = [], []
        for side in spec.get("bells", []):
            if isinstance(side, str) and side.startswith("kettle_"):
                skin_at = lambda f: pose.skin(V, J, W, pose.skin_matrices(sk, world[f])); places, note = kettle(side[7:], spec, world, at, c["fps"], skin_at, owner); fist = np.array([o.startswith(("hand", "index", "middle", "ring", "little", "thumb")) for o in owner])
                E = [kettle_shell(*q, KETTLE) for q in places]; low = min((e[:, 1].min(), f) for f, e in enumerate(E)); gap = min((box_gap(e, p).min() for e in E for p in clip["props"]), default=float("nan")); worst = {"ball": (0, ""), "handle": (0, "")}
                for f in range(0, F, 5):
                    X = skin_at(f); handle, ball = in_kettle(X, *places[f], KETTLE)
                    for what, d in (("ball", ball), ("handle", np.where(fist, -1, handle))):
                        if d.max() > worst[what][0]: worst[what] = (float(d.max()), f" into {owner[d.argmax()]} at {f / c['fps']:.1f}s")
                turns = [np.asarray(pose.mat_quat(T)) for _, T in places]
                for f in range(1, F): turns[f] = turns[f] * (-1 if turns[f - 1] @ turns[f] < 0 else 1)
                bells.append({"size": KETTLE, "at": [q.round(4).tolist() for q, _ in places], "turn": [q.round(5).tolist() for q in turns]})
                notes.append(f"{side}: " + "; ".join(f"{k} deepest {v*1000:.0f} mm{where}" for k, (v, where) in worst.items()) + f"; lowest {low[0]*100:.1f} cm over the floor at {low[1] / c['fps']:.1f}s; nearest bench {gap*100:.1f} cm; {note}"); continue
            size = {**BIG, "length": spec.get("size", BIG["length"])} if side == "both" else {**BAR, "head": spec.get("plates", BAR["head"])} if side == "bar" or (isinstance(side, dict) and side.get("bar")) else BELL; slant = 0; ats, turns, worst, low, gap = [], [], (0, ""), 9, 9
            for f in range(F):
                R = lambda s: world[f, at["hand_" + s], :3, :3]
                H = lambda s, o: world[f, at["hand_" + s], :3, 3] + R(s) @ np.array(o); ref = np.array([0, 1., 0])
                if isinstance(side, dict):  # resting on the body: beside a joint, along x or upright
                    b = world[f, at[side["joint"]]]; pos = b[:3, 3] + b[:3, :3] @ np.array(side["at"]) + np.array(side.get("plus", [0, 0, 0])); axis = np.array(side.get("axis", [0, 1, 0]), float)
                    if "own" in side: axis = b[:3, :3] @ unit(np.array(side["own"], float)); ref = b[:3, :3] @ np.eye(3)[np.argmin(np.abs(side["own"]))]  # a direction of the joint: it turns with it
                elif side == "both":
                    top = (H("r", FLAT["r"]) + H("l", FLAT["l"])) / 2; n = unit(R("r") @ OUT["r"] + R("l") @ OUT["l"])
                    axis = unit(n + np.array([0, .8, 0])); pos = top - axis * (size["length"] / 2 - size["plate"])
                elif side == "bar":  # through both hands; `slant`: how far a hand is turned away from the bar
                    r, l = H("r", PALM["r"]), H("l", PALM["l"]); pos, axis = (r + l) / 2, unit(l - r)
                    slant = max(slant, *(float(np.degrees(np.arccos(min(1, abs(unit(R(s) @ ALONG[s]) @ axis))))) for s in "rl"))
                else: pos, axis = H(side, HELD[side]), unit(R(side) @ ALONG[side])
                if isinstance(spec.get("ground"), list):  # it lies on the floor and moves only while a hand has it: [side, from, to]
                    t = f / c["fps"]; h, a0, b0 = next((g for g in spec["ground"] if t <= g[2]), spec["ground"][-1]); k = int(round(min(max(t, a0), b0) * c["fps"]))
                    R = lambda s, k=k: world[k, at["hand_" + s], :3, :3]; pos = world[k, at["hand_" + h], :3, 3] + R(h) @ np.array((HELD if len({g[0] for g in spec["ground"]}) == 1 else PALM)[h]); axis = unit(R(h) @ ALONG[h])  # from hand to hand: on the palm point, or it would jump
                    if f and axis @ held < 0: axis = -axis  # both ends are alike: the other hand must not turn it round
                    held = axis
                if spec.get("ground"): axis = unit(np.array([axis[0], 0, axis[2]])); pos = np.array([pos[0], size["head"], pos[2]])  # it slides on the floor
                ats.append(pos.round(4).tolist()); turns.append(z_to(axis, ref).round(5).tolist())
                E = rim(pos, axis, size); low = min(low, E[:, 1].min())
                for p in clip["props"]: gap = min(gap, box_gap(E, p).min())
                if f % 5 == 0:
                    P = pose.skin(V, J, W, pose.skin_matrices(sk, world[f])); handle, heads = inside(P, pos, axis, size)
                    for depth, ok, what in ((heads, np.ones(len(P), bool), "plates"), (handle, ~handish, "handle")):
                        d = np.where(ok, depth, -1); i = d.argmax()
                        if d[i] > worst[0]: worst = (float(d[i]), f"{what} into {owner[i]} at {f / c['fps']:.1f}s")
            for f in range(1, F):
                if np.dot(turns[f - 1], turns[f]) < 0: turns[f] = [-x for x in turns[f]]
            bells.append({"size": size, "at": ats, "turn": turns})
            notes.append(f"{side if isinstance(side, str) else side['joint']}: deepest {worst[0]*1000:.0f} mm {worst[1]}; lowest over floor {low*100:.1f} cm; nearest bench {gap*100 if gap < 9 else float('nan'):.1f} cm" + (f"; hands up to {slant:.0f} deg off the bar; bar tilts up to {max(np.degrees(np.arcsin(abs(pose_z(t)[1]))) for t in turns):.1f} deg" if side == "bar" else ""))
        clip["dumbbells"] = bells
        if "band" in spec:
            kept = {}; skin_at = lambda f: kept[f] if f in kept else kept.setdefault(f, pose.skin(V, J, W, pose.skin_matrices(sk, world[f])))
            if spec["band"].get("post"):  # the post that it is tied to
                x, y, z = spec["band"]["post"]; tall = spec["band"].get("tall", y + .12); clip["props"] += [{"id": "band_post", "kind": "box", "at": [x, tall / 2, z], "size": [.08, tall, .08], "finish": "wood", "edge": .01}, {"id": "band_post_base", "kind": "box", "at": [x, .02, z], "size": [.36, .04, .36], "finish": "wood", "edge": .01}]
            if spec["band"]["kind"] == "straps": x, y, z = next(p["at"] for p in clip["props"] if p["id"] == "anchor"); spec["band"]["anchor"] = [x, y - .015, z]  # the frame was set down with the figure
            lines, note = band(spec["band"], world, at, c["fps"], skin_at, owner); clip["bands"] = [{**b, "path": b["path"].round(4).tolist()} for b in lines]; notes.append(note)
        # joint angles a reader can check against the photo
        def ang(a, b, c2, f): u, v = world[f, at[a], :3, 3] - world[f, at[b], :3, 3], world[f, at[c2], :3, 3] - world[f, at[b], :3, 3]; return float(np.degrees(np.arccos(unit(u) @ unit(v))))
        mid = META.get(name, {}).get("mid", c["duration"] / 2)
        clip["checkAt"] = [0, mid]
        for f in (0, int(mid * c["fps"])):
            tr = world[f, at["spine_05"], :3, 3] - world[f, at["pelvis"], :3, 3]
            notes.append(f"  t={f/c['fps']:.1f}: trunk {np.degrees(np.arcsin(tr[1]/np.linalg.norm(tr))):.0f} deg over level; elbow r/l {ang('upper_arm_r','forearm_r','hand_r',f):.0f}/{ang('upper_arm_l','forearm_l','hand_l',f):.0f}; knee {ang('thigh_r','shin_r','foot_r',f):.0f}/{ang('thigh_l','shin_l','foot_l',f):.0f}; hip {ang('spine_05','thigh_r','shin_r',f):.0f}/{ang('spine_05','thigh_l','shin_l',f):.0f}")
        spots = {"knee_r": ("shin_r", [0, -.0034, .044]), "palm_r": ("hand_r", FLAT["r"]), "palm_l": ("hand_l", FLAT["l"]), "ball_r": ("toes_r", [0, -.014, 0]), "ball_l": ("toes_l", [0, -.014, 0]), "instep_r": ("foot_r", [-.0081, .0137, .0353]), "back": ("spine_05", [0, 0, -.12]), "seat": ("pelvis", [0, -.05, -.09])}
        for f in (0, int(mid * c["fps"])): notes.append(f"  t={f/c['fps']:.1f} " + "; ".join(f"{k} " + " ".join(f"{x*100:.0f}" for x in world[f, at[j], :3, 3] + world[f, at[j], :3, :3] @ np.array(o)) for k, (j, o) in spots.items()) + " (cm x y z)")
        deep = {}
        for f in range(0, F, 12):
            X = pose.skin(V, J, W, pose.skin_matrices(sk, world[f]))
            for what, d in [("floor", -X[:, 1])] + [(p["id"], -box_gap(X, p)) for p in clip["props"]]:
                for o in set(owner[d > .008]): deep[o, what] = max(deep.get((o, what), 0), d[owner == o].max())
        if deep: notes.append("  sunk in: " + ", ".join(f"{o}/{w} {v*1000:.0f}" for (o, w), v in sorted(deep.items(), key=lambda t: -t[1])[:8]) + " mm")
        S = np.concatenate([pose.skin(V[::9], J[::9], W[::9], pose.skin_matrices(sk, world[f])) for f in range(0, F, 10)])
        lo, hi = S.min(0), S.max(0); clip["centre"] = ((lo + hi) / 2).round(3).tolist(); clip["reach"] = round(float(np.linalg.norm(hi - lo)), 2)
        if spec.get("band", {}).get("kind") == "straps":  # the anchor stays in the picture
            Q = np.array([spec["band"]["anchor"]]); lo, hi = np.minimum(lo, Q.min(0) - [0, 0, .02]), np.maximum(hi, Q.max(0) + [0, .06, .02]); clip["centre"] = ((lo + hi) / 2).round(3).tolist(); clip["reach"] = round(float(max(hi[1] - lo[1], np.hypot(*(hi - lo)[[0, 2]]) / 1.25) * 1.2), 2)
        for b in clip.get("dumbbells", []):  # a dumbbell held high or low stays in the picture too: the viewer shows half the reach above and below the centre
            if "ball" in b["size"]:
                z = b["size"]; clip["reach"] = max(clip["reach"], round(max(abs(e - clip["centre"][1]) for q, t in zip(b["at"], b["turn"]) for e in (q[1], q[1] - z["drop"] * (1 - 2 * (t[0] ** 2 + t[2] ** 2)))) / .45 + z["ball"] / .45, 2)); continue
            bar = "sleeve" in b["size"]; far = max(abs(q[1] - clip["centre"][1]) for q in b["at"]) + b["size"]["head" if bar else "length"] / (1 if bar else 2)
            if bar: clip["reach"] = max(clip["reach"], round(b["size"]["length"] / 2 / .55, 2))  # a barbell lies across the picture: both ends stay in it
            clip["reach"] = max(clip["reach"], round(far / .45, 2))
        clip["notes"] = notes; out[name] = clip
        print(name, *notes, sep="\n  ")
    json.dump(out, open(dst, "w"), separators=(",", ":"))

if __name__ == "__main__": main(*sys.argv[1:])
