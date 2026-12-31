"""Finds the joint angles that put hands, feet and weight where a pose needs them, changing the drafted angles as little
as it can. Run inside the rig's checkout: python solve.py <file.json with poses and goals> <out.json>

goals: {pose: {"free": {joint: [rotation, ...]}, "points": {anchor: [x, y, z] (null: free)}, "faces": {anchor: [x, y, z]},
        "bone": {"joint_a>joint_b": direction}, "com": [x, z], "spread": weight of staying near the draft}}"""
import json, os, sys
import numpy as np
from scipy.optimize import least_squares
from pipeline import anchors, limits, model, motionfile, pose

EXTRA = {"palm_face": ("hand_r", [-.0015, -.0361, .0323], [.162, .26, .952]), "palm_face_l": ("hand_l", [.0015, -.0361, .0323], [-.162, .26, .952]), **{f"{n}_{x}": (f"{j}_{x}", [0, 0, 0], [0, 1, 0]) for n, j in (("sole", "foot"), ("toes", "toes")) for x in "rl"}}

def main(src, dst):
    m = model.build(); sk = m.skeleton; at = {n: i for i, n in enumerate(sk.names)}; data = json.load(open(src)); found = {}
    meta = json.load(open(os.environ["RIG_META"])); where = {**meta["anchors"], "back_spot": {"joint": "spine_05", "offset": [0, 0, -.12]}}; mass = meta["masses"]
    joints = {j["name"]: j for j in meta["joints"]}
    mo = pose.Motion(sk, [motionfile.examples(), motionfile.load(src.replace(".goals.json", ".json"))], body=pose.Body(m), anchors=anchors.load(sk))
    placed = {}
    for name, g in sorted(data["goals"].items(), key=lambda q: "like" in q[1]):
        if "like" in g: g["points"] = {**{k: placed[g["like"][0]][k] for k in g["like"][1]}, **g.get("points", {})}  # the same places as in another pose
        where.update({k: {"joint": j, "offset": o} for k, (j, o) in g.get("spots", {}).items()})
        full = {}  # every joint by its own name
        spec = mo.poses[name]
        for joint, a in mo.angles(spec).items(): full[joint] = {k: float(v) for k, v in a.items()}
        free = [(j, d) for t, ds in g["free"].items() for j in sk.joints(t) for d in ds]
        x0 = np.array([full.get(j, {}).get(d, 0.) for j, d in free])
        lo, hi = (np.array([joints[j]["limits"][d]["limit"][k] if d in (joints[j].get("limits") or {}) else (-180, 180)[k] for j, d in free], float) for k in (0, 1))
        near = np.array([g.get("within", {}).get(j, g.get("within", {}).get(j[:-2] if j[-2:] in ("_l", "_r") else j, 999)) for j, _ in free], float); lo, hi = np.minimum(np.maximum(lo, x0 - near), hi - 2), np.maximum(np.minimum(hi, x0 + near), lo + 2)
        x0c = np.clip(x0, lo + .5, hi - .5); keep = g.get("spread", .04)
        def world(x):
            a = {j: dict(v) for j, v in full.items()}
            for (j, d), v in zip(free, x): a.setdefault(j, {})[d] = float(v)
            return pose.world_matrices(sk, mo.solve(a), x[-3:]), a
        def spot(w, j, o): return w[at[j], :3, 3] + w[at[j], :3, :3] @ np.array(o)
        def off(x):
            w, _ = world(x); r = list(keep * (x[:-3] - x0))
            for k, p in g.get("points", {}).items():
                q = spot(w, where[k]["joint"], where[k]["offset"]); r += [(q[i] - p[i]) * 500 for i in range(3) if p[i] is not None]
            for k, d in g.get("meet", {}).items():  # one place on the body on another
                a, b = k.split(">"); r += list((spot(w, where[a]["joint"], where[a]["offset"]) - spot(w, where[b]["joint"], where[b]["offset"]) - np.array(d)) * 300)
            for k, d in g.get("faces", {}).items():
                j, _, n = EXTRA[k]; r += list((w[at[j], :3, :3] @ np.array(n) - np.array(d) / np.linalg.norm(d)) * (g.get("soles", 60) if k[:4] in ("sole", "toes") else g.get("palms", 60)))
            for k, d in g.get("bone", {}).items():
                a, b = k.split(">"); v = w[at[b], :3, 3] - w[at[a], :3, 3]; v = v / np.linalg.norm(v); d = np.array(d, float); r += list((v - d / np.linalg.norm(d)) * g.get("bones", 30))
            if "com" in g:
                c = sum(s["share"] * spot(w, s["joint"], s["offset"]) for s in mass); r += [(c[i] - v) * 60 for i, v in zip((0, 2), g["com"]) if v is not None]
            return np.array(r)
        start = np.concatenate([x0c, [0, 0, 0]]); w0, _ = world(start); shift = np.zeros(3); n = 0
        for k, p in g.get("points", {}).items():
            q = spot(w0, where[k]["joint"], where[k]["offset"]); shift += [0 if v is None else v - q[i] for i, v in enumerate(p)]; n += 1
        start[-3:] = shift / max(n, 1)
        s = least_squares(off, start, bounds=(np.append(lo, [-5] * 3), np.append(hi, [5] * 3)), max_nfev=150)
        w, a = world(s.x); left = [f"{k} {1000*max(abs(q-v) for q, v in zip(spot(w, where[k]['joint'], where[k]['offset']), p) if v is not None):.0f} mm" for k, p in g.get("points", {}).items()]
        left += [f"{k} {np.degrees(np.arccos(np.clip(w[at[EXTRA[k][0]], :3, :3] @ np.array(EXTRA[k][2]) @ (np.array(d) / np.linalg.norm(d)), -1, 1))):.0f} deg" for k, d in g.get("faces", {}).items()]
        left += [f"{k} {1000*np.linalg.norm(spot(w, where[k.split('>')[0]]['joint'], where[k.split('>')[0]]['offset']) - spot(w, where[k.split('>')[1]]['joint'], where[k.split('>')[1]]['offset']) - np.array(d)):.0f} mm apart" for k, d in g.get("meet", {}).items()]
        placed[name] = {k: [round(float(v), 4) for v in spot(w, where[k]["joint"], where[k]["offset"])] for k in g.get("points", {})}
        big = sorted(((abs(v - b), f"{j}.{d} {b:.0f}>{v:.0f}") for (j, d), v, b in zip(free, s.x, x0)), reverse=True)[:7]
        print(name, "| off:", ", ".join(left), "| moved:", ", ".join(t for _, t in big))
        found[name] = {"_shift": s.x[-3:].round(4).tolist(), **{j: {k: round(v, 2) for k, v in d.items() if abs(v) > .005} for j, d in a.items() if any(abs(v) > .005 for v in d.values())}}
    json.dump(found, open(dst, "w"), indent=1)

main(*sys.argv[1:])
