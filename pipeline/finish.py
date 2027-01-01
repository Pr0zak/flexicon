"""After `pipeline motion`: puts the dumbbells in the hands frame by frame, checks them, and writes what the pages play.
Run inside the rig's checkout: python finish.py <baked.json> <out.json>"""
import json, sys
import numpy as np
from pipeline import model, pose

BELL = {"handle": 0.014, "head": 0.058, "plate": 0.055, "length": 0.27}
BIG = {"handle": 0.014, "head": 0.075, "plate": 0.065, "length": 0.32}
import os
META = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "holds.json")))
HOLDS = {n: m.get("bells", []) for n, m in META.items()}
PALM = {"r": [-.0247, -.0639, .0456], "l": [.0247, -.0639, .0456]}
ALONG = {"r": [.971254, .229864, .06188], "l": [-.971254, .229864, .06188]}
FLAT = {"r": [-.0015, -.0361, .0323], "l": [.0015, -.0361, .0323]}
OUT = {"r": [.162, .26, .952], "l": [-.162, .26, .952]}

def unit(v): return v / np.linalg.norm(v)
def z_to(a, up):
    """Quaternion (x, y, z, w) of a frame with z along `a`."""
    z = unit(a); x = np.cross(up, z); x = unit(x if np.linalg.norm(x) > 1e-3 else np.cross([1, 0, 0], z)); y = np.cross(z, x)
    return np.asarray(pose.mat_quat(np.stack([x, y, z], 1)))

def inside(P, at, axis, size):
    """How far each point lies inside the dumbbell (metres; negative outside): (handle, heads)."""
    d = P - at; s = d @ axis; r = np.linalg.norm(d - s[:, None] * axis, axis=1); half = size["length"] / 2
    heads = np.minimum(size["head"] - r, np.minimum(np.abs(s) - (half - size["plate"]), half - np.abs(s)))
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
    ring = size["head"] * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * v); half = size["length"] / 2
    return np.concatenate([at + s * axis + ring for s in (half, half - size["plate"], -half, size["plate"] - half)])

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
            size = {**BIG, "length": spec.get("size", BIG["length"])} if side == "both" else BELL; ats, turns, worst, low, gap = [], [], (0, ""), 9, 9
            for f in range(F):
                R = lambda s: world[f, at["hand_" + s], :3, :3]
                H = lambda s, o: world[f, at["hand_" + s], :3, 3] + R(s) @ np.array(o)
                if isinstance(side, dict):  # resting on the body: beside a joint, along x or upright
                    b = world[f, at[side["joint"]]]; pos = b[:3, 3] + b[:3, :3] @ np.array(side["at"]) + np.array(side.get("plus", [0, 0, 0])); axis = np.array(side["axis"], float)
                elif side == "both":
                    top = (H("r", FLAT["r"]) + H("l", FLAT["l"])) / 2; n = unit(R("r") @ OUT["r"] + R("l") @ OUT["l"])
                    axis = unit(n + np.array([0, .8, 0])); pos = top - axis * (size["length"] / 2 - size["plate"])
                else: pos, axis = H(side, PALM[side]), unit(R(side) @ ALONG[side])
                if isinstance(spec.get("ground"), list):  # it lies on the floor and moves only while a hand has it: [side, from, to]
                    t = f / c["fps"]; h, a0, b0 = next((g for g in spec["ground"] if t <= g[2]), spec["ground"][-1]); k = int(round(min(max(t, a0), b0) * c["fps"]))
                    R = lambda s, k=k: world[k, at["hand_" + s], :3, :3]; pos = world[k, at["hand_" + h], :3, 3] + R(h) @ np.array(PALM[h]); axis = unit(R(h) @ ALONG[h])
                    if f and axis @ held < 0: axis = -axis  # both ends are alike: the other hand must not turn it round
                    held = axis
                if spec.get("ground"): axis = unit(np.array([axis[0], 0, axis[2]])); pos = np.array([pos[0], size["head"], pos[2]])  # it slides on the floor
                ats.append(pos.round(4).tolist()); turns.append(z_to(axis, np.array([0, 1., 0])).round(5).tolist())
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
            notes.append(f"{side if isinstance(side, str) else side['joint']}: deepest {worst[0]*1000:.0f} mm {worst[1]}; lowest over floor {low*100:.1f} cm; nearest bench {gap*100 if gap < 9 else float('nan'):.1f} cm")
        clip["dumbbells"] = bells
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
        for b in clip.get("dumbbells", []):  # a dumbbell held high or low stays in the picture too: the viewer shows half the reach above and below the centre
            far = max(abs(q[1] - clip["centre"][1]) for q in b["at"]) + b["size"]["length"] / 2
            clip["reach"] = max(clip["reach"], round(far / .45, 2))
        clip["notes"] = notes; out[name] = clip
        print(name, *notes, sep="\n  ")
    json.dump(out, open(dst, "w"), separators=(",", ":"))

if __name__ == "__main__": main(*sys.argv[1:])
