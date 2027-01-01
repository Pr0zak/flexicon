"""Finds the joint angles that put hands, feet and weight where a pose needs them, changing the drafted angles as little
as it can. Run inside the rig's checkout: python solve.py <file.json with poses and goals> <out.json>

goals: {pose: {"free": {joint: [rotation, ...]}, "points": {anchor: [x, y, z] (null: free)}, "faces": {anchor: [x, y, z]},
        "bone": {"joint_a>joint_b": direction}, "com": [x, z] (times "weigh"), "spread": weight of staying near the draft,
        "limits": weight of keeping inside the model's joint limits (by "margin" degrees) and shapes, "trunk": weight of keeping limbs out of the trunk (an upper arm at most "clear" mm in it),
        "floor": weight of keeping the skin above the floor (at most "sink" mm in it)}}; the last three only where a pose asks for them (slower)
{pose: {"mirror": other pose}}: the solved other pose with left and right changed over; "same": other pose: the same angles; "even": true: both sides alike;
"like": [other pose, anchors]: the same places as there, "raise": {anchor: metres above that}"""
import json, multiprocessing, os, sys
import numpy as np
from scipy.optimize import least_squares
from pipeline import anchors, limits, model, motionfile, pose

EXTRA = {"palm_face": ("hand_r", [-.0015, -.0361, .0323], [.162, .26, .952]), "palm_face_l": ("hand_l", [.0015, -.0361, .0323], [-.162, .26, .952]), **{f"{n}_{x}": (f"{j}_{x}", [0, 0, 0], [0, 1, 0]) for n, j in (("sole", "foot"), ("toes", "toes")) for x in "rl"}}

def run(*q): return ONE(*q)  # in a process of its own

def main(src, dst):
    m = model.build(); sk = m.skeleton; at = {n: i for i, n in enumerate(sk.names)}; data = json.load(open(src)); found = {}
    meta = json.load(open(os.environ["RIG_META"])); where = {**meta["anchors"], "back_spot": {"joint": "spine_05", "offset": [0, 0, -.12]}}; mass = meta["masses"]
    joints = {j["name"]: j for j in meta["joints"]}
    mo = pose.Motion(sk, [motionfile.examples(), motionfile.load(src.replace(".goals.json", ".json"))], body=pose.Body(m), anchors=anchors.load(sk))
    placed = {}; extra = {}
    def tool(k):  # made only when a pose asks for it
        if k not in extra:
            if k == "limits": extra[k] = limits.Together(sk)
            elif k == "trunk":
                from pipeline import lite
                from pipeline.checks import body
                extra[k] = body.Limbs(m, lite.build())
            else:
                V, J, W = (np.concatenate([getattr(l, a) for l in m.layers.values()])[::11] for a in ("V", "joints", "weights")); extra[k] = V.astype(float), J, W, J[np.arange(len(J)), W.argmax(1)]
        return extra[k]
    def one(name, g):
        if "like" in g: g["points"] = {**{k: placed[g["like"][0]][k] for k in g["like"][1]}, **g.get("points", {})}  # the same places as in another pose
        for k, up in g.get("raise", {}).items(): g["points"][k] = [g["points"][k][0], g["points"][k][1] + up, g["points"][k][2]]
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
            w, a = world(x); r = list(keep * (x[:-3] - x0))
            if "limits" in g:
                t = tool("limits"); e = t.excess([a])[0]; shape = np.array([q[0] == limits.CONTACT for q in t.terms]); r += list(g["limits"] * np.maximum(np.where(shape, e * 1000 + 2, e + g.get("margin", 1.5)), 0))
            if "trunk" in g:
                t = tool("trunk"); d = t(pose.skin_matrices(sk, w)[None])[0] * 1000
                r += [g["trunk"] * float((np.maximum(d[own] - ok, 0) ** 4).mean() ** .25) * 3 for own, ok in ((t.parts["upper"], g.get("clear", 20)), (t.parts["lower"], 4))]
            if "floor" in g:
                V, J, W, own = tool("floor"); y = pose.skin(V, J, W, pose.skin_matrices(sk, w))[:, 1] * 1000; low = np.full(len(sk.names), 0.); np.maximum.at(low, own, -y - g.get("sink", 3)); r += list(g["floor"] * low)
            for k, p in g.get("points", {}).items():
                q = spot(w, where[k]["joint"], where[k]["offset"]); r += [(q[i] - p[i]) * 500 for i in range(3) if p[i] is not None]
            for k, d in g.get("meet", {}).items():  # one place on the body on another
                a, b = k.split(">"); r += list((spot(w, where[a]["joint"], where[a]["offset"]) - spot(w, where[b]["joint"], where[b]["offset"]) - np.array(d)) * 300)
            for k, d in g.get("faces", {}).items():
                j, _, n = EXTRA[k]; r += list((w[at[j], :3, :3] @ np.array(n) - np.array(d) / np.linalg.norm(d)) * (g.get("soles", 60) if k[:4] in ("sole", "toes") else g.get("palms", 60)))
            for k, d in g.get("bone", {}).items():
                a, b = k.split(">"); v = w[at[b], :3, 3] - w[at[a], :3, 3]; v = v / np.linalg.norm(v); d = np.array(d, float); r += list((v - d / np.linalg.norm(d)) * g.get("bones", 30))
            if "com" in g:
                c = sum(s["share"] * spot(w, s["joint"], s["offset"]) for s in mass); r += [(c[i] - v) * 60 * g.get("weigh", 1) for i, v in zip((0, 2), g["com"]) if v is not None]
            return np.array(r)
        start = np.concatenate([x0c, [0, 0, 0]]); w0, _ = world(start); shift = np.zeros(3); n = 0
        for k, p in g.get("points", {}).items():
            q = spot(w0, where[k]["joint"], where[k]["offset"]); shift += [0 if v is None else v - q[i] for i, v in enumerate(p)]; n += 1
        start[-3:] = shift / max(n, 1)
        twin = {(j, d): i for i, (j, d) in enumerate(free)}; pairs = [(i, twin[j[:-2] + "_l", d]) for (j, d), i in twin.items() if j[-2:] == "_r" and (j[:-2] + "_l", d) in twin] if g.get("even") else []
        even = off
        if pairs:
            a, b = map(list, zip(*pairs)); even = lambda x: np.append(off(x), 3 * (x[a] - x[b]))
        s = least_squares(even, start, bounds=(np.append(lo, [-5] * 3), np.append(hi, [5] * 3)), max_nfev=60 if "trunk" in g else 150)
        w, a = world(s.x); left = [f"{k} {1000*max((abs(q-v) for q, v in zip(spot(w, where[k]['joint'], where[k]['offset']), p) if v is not None), default=0):.0f} mm" for k, p in g.get("points", {}).items()]
        left += [f"{k} {np.degrees(np.arccos(np.clip(w[at[EXTRA[k][0]], :3, :3] @ np.array(EXTRA[k][2]) @ (np.array(d) / np.linalg.norm(d)), -1, 1))):.0f} deg" for k, d in g.get("faces", {}).items()]
        left += [f"{k} {1000*np.linalg.norm(spot(w, where[k.split('>')[0]]['joint'], where[k.split('>')[0]]['offset']) - spot(w, where[k.split('>')[1]]['joint'], where[k.split('>')[1]]['offset']) - np.array(d)):.0f} mm apart" for k, d in g.get("meet", {}).items()]
        if "com" in g: left.append("weight %.0f %.0f mm" % tuple(1000 * (sum(s_["share"] * spot(w, s_["joint"], s_["offset"]) for s_ in mass)[i] - (g["com"][j] or 0)) for j, i in enumerate((0, 2))))
        put = {k: [round(float(v), 4) for v in spot(w, where[k]["joint"], where[k]["offset"])] for k in g.get("points", {})}
        big = sorted(((abs(v - b), f"{j}.{d} {b:.0f}>{v:.0f}") for (j, d), v, b in zip(free, s.x, x0)), reverse=True)[:7]
        said = f"{name} | off: {', '.join(left)} | moved: {', '.join(t for _, t in big)}"
        return name, put, said, {"_shift": s.x[-3:].round(4).tolist(), **{j: {k: round(v, 2) for k, v in d.items() if abs(v) > .005} for j, d in a.items() if any(abs(v) > .005 for v in d.values())}}
    global ONE
    ONE = one; goals = data["goals"].items(); slow = any("trunk" in g for _, g in goals)
    for step in ([q for q in goals if "like" not in q[1] and "mirror" not in q[1] and "same" not in q[1]], [q for q in goals if "like" in q[1]]):
        if slow and len(step) > 1:
            with multiprocessing.get_context("fork").Pool(6) as pool: done = pool.starmap(run, sorted(step), 1)
        else: done = [one(*q) for q in sorted(step)]
        for name, put, said, angles in done: placed[name], found[name] = put, angles; print(said, flush=True)
    swap = lambda j: j[:-1] + {"r": "l", "l": "r"}[j[-1]] if j[-2:] in ("_r", "_l") else j
    for name, g in goals:
        if "mirror" in g: found[name] = {swap(j): ([-v[0], *v[1:]] if j == "_shift" else {k: -x if j[-2:] not in ("_r", "_l") and k != "flexion" else x for k, x in v.items()}) for j, v in found[g["mirror"]].items()}
    for name, g in goals:
        if "same" in g: found[name] = found[g["same"]]
    json.dump(found, open(dst, "w"), indent=1)

main(*sys.argv[1:])
