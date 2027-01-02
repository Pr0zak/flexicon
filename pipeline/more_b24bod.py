"""Dumbbell work for the whole body: push-up on two dumbbells, back extension and crunch, Jefferson curl, raises and presses, standing twist, Romanian deadlift on one leg and reverse lunge."""
from copy import deepcopy
from math import acos, atan2, cos, degrees, hypot, pi, radians, sin
import more_b1_lunge, more_lying

def add(L):
    for m in (more_b1_lunge, more_lying): m.add(L)  # figures here start from poses in these files; written twice, they come out the same
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, back, NOD = (L[k] for k in ("pose", "clip", "back", "NOD"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, BOTH, CUP, LIE, SIT, BACK, LEAN, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "CUP", "LIE", "SIT", "BACK", "LEAN", "fl")); PIN = {"pin": True}
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}; IN = [-1, 0, 0]
    WRAP = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 14), (2, 30), (3, 18))}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    palms = lambda v: {"palm_face": [-v[0], *v[1:]], "palm_face_l": list(v)}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    line = lambda deg: {"spine_01>neck_01": [0, cos(radians(deg)), sin(radians(deg))]}
    def lean(v, d): c, s = cos(radians(d)), sin(radians(d)); return [v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c]  # tipped forward with the trunk
    def put(g, *parts):
        for p in parts:
            for k, v in p.items(): g[k] = {**g[k], **v} if isinstance(v, dict) and isinstance(g.get(k), dict) else v
        return g
    def key(n, draft, *parts, hold=FEET, setup=None, base="bar_grip", reach=None, **more):
        pose(n, base, draft, hold=hold, reach=(["thigh"] if {"heel", "ball"} <= hold.keys() else []) if reach is None else reach, **({"setup": setup} if setup else {}))
        G[n] = put({"spread": .03, "limits": 1, "margin": 4, "even": True}, *parts, more)
    def held(ua, fa, palm, bar, sides="rl"):  # where upper arm, forearm, palm and the little-finger end of the handle point
        h = .2 / sum(v * v for v in bar) ** .5; q = sum(v * v for v in palm) ** .5; palm = [.96 * p / q + 1.4 * h * b for p, b in zip(palm, bar)]  # the handle lies a little across the palm
        g = {"free": dict(ARMS), "spots": dict(HUBS), "bones": 70, "palms": 12, "spread": .015, "meet": {}, "bone": {}, "faces": {}}
        for x in sides:
            turn = lambda v: [(-1 if x == "r" else 1) * v[0], *v[1:]]
            g["meet"][f"bar_{x}>hub_{x}"] = [h * v for v in turn(bar)]; g["faces"]["palm_face" if x == "r" else "palm_face_l"] = turn(palm)
            g["bone"] |= {**({f"upper_arm_{x}>forearm_{x}": turn(ua)} if ua else {}), **({f"forearm_{x}>hand_{x}": turn(fa)} if fa else {})}
        return g
    bend = lambda y, z: [0, -z, y]  # palms to the middle: the little-finger end of the handle when the forearm points to (y, z)
    def feet(half, out, tip, com, y=0): return {"free": {**LEGS3B, "root": ["flexion"]}, "soles": 40, "weigh": 2, "com": [None, com], "faces": dict(SOLES), "bone": line(tip), "points": {**side("heel", half, y, 0), **side("ball", half + .137 * sin(radians(out)), y, .137 * cos(radians(out)))}}
    def run(n, keys, mid, bells=BOTH, setup=None, nopin=False, **kw): clip(n, [(round(t, 4), f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True, **({"setup": setup} if setup else {}), **({"nopin": True} if nopin else {})); M[n].update(kw)
    box = lambda i, at, size, edge=.005, finish="steel": {"id": i, "kind": "box", "at": at, "size": size, "finish": finish, "edge": edge}
    def swap(k):
        if ">" in k: return ">".join(map(swap, k.split(">")))
        return k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    def other(n, m):  # the same pose with left and right changed over
        q = P[n]; P[m] = {**q, "angles": {swap(j): {d: -v if d in ("side_bend", "rotation") and j[-2:] not in ("_r", "_l") else v for d, v in a.items()} for j, a in q["angles"].items()}, "hold": {swap(k): v for k, v in q["hold"].items()}}; G[m] = {"mirror": n}

    def leg(hip, ankle, thigh=.422, shin=.399):  # angles of thigh and shin from straight down, forward positive, for a hip and an ankle at [height, depth]
        dy, dz = hip[0] - ankle[0], ankle[1] - hip[1]; d = min(hypot(dy, dz), thigh + shin - .001)
        at_hip, at_knee = (acos(max(-1, min(1, v))) for v in ((thigh ** 2 + d ** 2 - shin ** 2) / (2 * thigh * d), (thigh ** 2 + shin ** 2 - d ** 2) / (2 * thigh * shin)))
        a = atan2(dz, dy) + at_hip; return degrees(a), degrees(a - (pi - at_knee))
    # one upright dumbbell against the chest: the upper arms at the ribs, the palms at the lower edge of the top plate, the fingers round it (the hold of the goblet squat)
    ROUND = {**{f"{f}_0{i + 1}": {"flexion": v} for f, a in {"index": (56, 29, 16), "middle": (34, 26, 11), "ring": (22, 24, 9), "little": (24, 25, 11)}.items() for i, v in enumerate(a)}, "thumb_01": {"flexion": 11, "abduction": 12, "rotation": -9}, "thumb_02": {"flexion": 12}, "thumb_03": {"flexion": 21}}
    def clasp(t, turn, x, y, z, out=.27):  # `t` degrees of lean; `turn` turns a direction with the trunk; the palms at x, y, z from the upper back joint
        v = lambda a, b, d: {f"{a}_r>{b}_r": turn(lean([-d[0], *d[1:]], t)), f"{a}_l>{b}_l": turn(lean(d, t))}
        return {"free": dict(ARMS), "spots": {"chest_r": ["spine_05", [-x, y, z]], "chest_l": ["spine_05", [x, y, z]]}, "meet": {"flat_palm_r>chest_r": [0, 0, 0], "flat_palm_l>chest_l": [0, 0, 0]}, "faces": {"palm_face": turn(lean([.92, .40, 0], t)), "palm_face_l": turn(lean([-.92, .40, 0], t))},
                "bone": {**v("upper_arm", "forearm", [out, -1, .08]), **v("hand", "middle_01", [.20, .38, .90])}, "within": {"upper_arm": 40, "forearm": 40, "hand": 60, "radius": 60}, "margin": 2}
    SOFT = {"thigh": {"flexion": 9, "abduction": 5, "rotation": 5}, "shin": {"flexion": 14}, "foot": {"dorsiflexion": 5}}  # knees not locked

    # ======== standing
    # ---- raise with one dumbbell: a hand on each side of its upper head, the fingers under it, so that it hangs upright from the hands all the time; the straight arms go up to just above the shoulders
    n = "single_dumbbell_front_raise"; D, N = (.042, -.965, .257), (.162, .26, .952); AT = [round(a + .070 * b + .018 * c, 4) for a, b, c in zip((-.0015, -.0361, .0323), N, D)]
    for k, up, pro in (("low", 22, 3), ("q1", 46, 3), ("half", 68, 4), ("top", 99, 6)):
        a = radians(up); key(f"{n}_{k}", {**ROUND, "thigh": {"flexion": 4, "abduction": 18, "rotation": 14}, "shin": {"flexion": 5}, "foot": {"dorsiflexion": 1}, **arm(up, -14, -20, 8, -85), "scapula": {"protraction": pro}}, feet(.235, 24, 1, .075), {"free": dict(ARMS), "bone": both("upper_arm", "hand", [-.20, -cos(a), sin(a)]), "faces": palms(IN), "points": side("flat_palm", .070, None, None)}, base=None, bones=60, palms=30, within={"forearm": 5, "hand": 25})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.9, "top"), (2.3, "top"), (3.0, "half", 1), (3.45, "q1", 1), (4.1, "low")], 2.1, [{"joint": "hand_r", "at": AT, "axis": [0, 1, 0], "plus": [0, -.1075, 0]}])

    # ---- straight arms from in front of the thighs over shoulder height to above the head, palms down
    n = "front_raise_overhead"
    for k, up, lift in (("low", 19, 0), ("q1", 50, 0), ("half", 90, 2), ("q3", 134, 6), ("top", 181, 12)):
        a = radians(up); d = [.03, -cos(a), sin(a)]
        key(f"{n}_{k}", {**SOFT, **arm(min(up, 176), 0, 0, 6, -150), "scapula": {"elevation": lift}}, feet(.125, 10, 1, .075), held(d, d, [0, -sin(a), -cos(a)], [1, 0, 0]), points=side("hub", .168, None, None), bones=45, within={"forearm": 5, "hand": 20})
    run(n, [(0, "low"), (.3, "low"), (.85, "q1", 1), (1.35, "half", 1), (1.85, "q3", 1), (2.5, "top"), (2.9, "top"), (3.6, "q3", 1), (4.15, "half", 1), (4.7, "q1", 1), (5.3, "low")], 2.7)

    # ---- one arm presses while the other waits at its shoulder, palms forward
    n = "alternating_dumbbell_press"; FWD = ([0, 0, 1], [1, 0, 0])
    REST, HALF, HIGH = (arm(14, 30, 20, 138, -150), [.54, -.83, .09], [.0, 1, .0]), (arm(35, 80, 50, 92, -150), [.95, .0, .04], [-.10, 1, .0]), (arm(20, 158, 70, 14, -150), [.24, 1, .02], [-.06, 1, -.02])
    for k, r in (("low", REST), ("half_r", HALF), ("top_r", HIGH)):
        key(f"{n}_{k}", {**SOFT, **one(r[0], "r"), **one(REST[0], "l"), **({"scapula_r": {"elevation": 8}} if r is HIGH else {})}, feet(.135, 10, 1, .075), held(*r[1:], *FWD, sides="r"), put({}, held(*REST[1:], *FWD, sides="l")), within={"hand": 20}, even=k == "low")
    for k in ("half", "top"): other(f"{n}_{k}_r", f"{n}_{k}_l")
    run(n, [(0, "low"), (.3, "low"), (.85, "half_r", 1), (1.45, "top_r"), (1.75, "top_r"), (2.4, "half_r", 1), (3.0, "low"), (3.3, "low"), (3.85, "half_l", 1), (4.45, "top_l"), (4.75, "top_l"), (5.4, "half_l", 1), (6.0, "low")], 1.6)

    # ---- twist: one upright dumbbell against the chest; the trunk turns to one side and to the other, hips and feet stay
    n = "standing_dumbbell_twist"
    for k, t in (("mid", 0), ("half_r", -19), ("right", -38)):
        c, s = cos(radians(t)), sin(radians(t)); turn = lambda v: [v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c]
        key(f"{n}_{k}", {**ROUND, "root": {"flexion": 2}, **back(0, t), **NOD(0, t / 12), "thigh": {"flexion": 13, "abduction": 10, "rotation": 10}, "shin": {"flexion": 18}, "foot": {"dorsiflexion": 7}, **arm(12, 4, -40, 112, -50, -8, -52)}, feet(.17, 12, 2, .075), clasp(2, turn, .063, -.027, .240), base=None, even=t == 0, palms=5, within={"root": 3})
    other(f"{n}_half_r", f"{n}_half_l"); other(f"{n}_right", f"{n}_left")
    run(n, [(0, "mid"), (.2, "mid"), (.75, "half_r", 1), (1.4, "right"), (2.0, "right"), (2.65, "half_r", 1), (3.1, "mid", 1), (3.55, "half_l", 1), (4.2, "left"), (4.8, "left"), (5.45, "half_l", 1), (6.1, "mid")], 1.7, ["both"])

    # ---- Jefferson curl on a box with a dumbbell in each hand: the head drops, the back rounds from the top down, the hips fold last
    n = "dumbbell_jefferson_curl"; Y = .28; on = {"prop": "box"}; KEPT = {"heel": PIN, "ball": PIN}; SETUPS["b24bod_box"] = {"props": [box("box", [0, Y / 2, .07], [.56, Y, .42], .01, "wood")]}
    for k, root, bows, nod, ua, com in (("top", 1, (0, 0, 0, 0, 0), 0, .26, .07), ("nod", 1, (0, 0, 1, 3, 6), 11, .26, .065), ("q1", 4, (1, 5, 10, 12, 12), 13, .16, .06), ("q2", 26, (8, 12, 12, 9, 7), 13, .03, .06), ("q3", 54, (10, 12, 11, 8, 7), 13, .08, .06), ("low", 81, (10, 12, 11, 8, 7), 13, .17, .065)):
        bow = sum(bows); turned = [root + sum(bows[:i + 1]) for i in range(5)]; chord = sum(turned) / 5; d = [.10, -1, ua]
        key(f"{n}_{k}", {"root": {"flexion": root}, **{f"spine_0{i + 1}": {"flexion": v} for i, v in enumerate(bows)}, **NOD(nod), "thigh": {"flexion": root + 3, "abduction": 3, "rotation": 5}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 0}, **arm(root + bow + ua * 50, 3, 0, 4, -150)}, held(d, [.05, -1, ua + .08], [0, 0, -1], [1, 0, 0]), feet(.09, 8, chord, com, Y), hold={"heel": on, "ball": on} if k == "top" else KEPT, setup="b24bod_box" if k == "top" else None, within={"root": 7, "forearm": 3, "shin": 3, "hand": 20})
    run(n, [(0, "top"), (.3, "top"), (.85, "nod", 1), (1.6, "q1", 1), (2.3, "q2", 1), (2.95, "q3", 1), (3.7, "low"), (4.2, "low"), (4.95, "q3", 1), (5.6, "q2", 1), (6.3, "q1", 1), (7.05, "nod", 1), (7.6, "top")], 3.95, setup="b24bod_box")

    # ---- Romanian deadlift on the right leg, which stands on a block; the left foot is off the floor all the time and its leg goes back in line with the trunk
    n = "deficit_single_leg_romanian_deadlift"; Y = .11; W = .09; on = {"prop": "block"}; ON = {"heel_r": PIN, "ball_r": PIN, "over_foot_r": PIN}; SETUPS["b24bod_block"] = {"props": [box("block", [.008, Y / 2, .07], [.26, Y, .40], .008, "wood")]}
    for k, tip, knee, kl, x, z in (("top", 2, 10, 60, .20, .26), ("q1", 22, 24, 46, .18, .12), ("half", 42, 33, 30, .13, .0), ("q3", 60, 38, 18, .09, -.10), ("low", 74, 41, 9, .07, -.16)):
        b = radians(tip - 1); th = tip * .46 + 5
        key(f"{n}_{k}", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 8}, "thigh_r": {"flexion": tip + th, "abduction": -4, "rotation": 2}, "shin_r": {"flexion": knee}, "foot_r": {"dorsiflexion": knee - th}, "thigh_l": {"flexion": 2 if k != "top" else 8, "abduction": 1}, "shin_l": {"flexion": kl}, "foot_l": {"dorsiflexion": -14}, **arm(tip + 50 * z, 6, 0, 4, -150)}, held([x, -1, z], [x, -1, z + .05], [0, 0, -1], [1, 0, 0]), even=False,
            hold={"heel_r": on, "ball_r": on} if k == "top" else ON, setup="b24bod_block" if k == "top" else None, free={"thigh_r": LEGS3B["thigh"], "shin_r": LEGS3B["shin"], "foot_r": LEGS3B["foot"], "thigh_l": ["flexion", "abduction"], "root": ["flexion", "side_bend", "rotation"]}, spots={f"hip_{x_}": [f"thigh_{x_}", [0, 0, 0]] for x_ in "rl"}, within={"root": 6, "forearm": 3, "shin_r": 6, "thigh_r": 14, "thigh_l": 10, "hand": 20}, soles=40, weigh=3, com=[-W, .07],
            points={"heel_r": [-W, Y, 0], "ball_r": [-W - .015, Y, .137]}, faces={"sole_r": UP}, bone={**line(tip), **({} if k == "top" else {"thigh_l>shin_l": [.05, -cos(b), -sin(b)]})})
    run(n, [(0, "top"), (.3, "top"), (.85, "q1", 1), (1.35, "half", 1), (1.85, "q3", 1), (2.5, "low"), (2.8, "low"), (3.4, "q3", 1), (3.9, "half", 1), (4.4, "q1", 1), (5.0, "top")], 2.65, setup="b24bod_block")

    # ---- reverse lunge with a dumbbell at each side, one leg after the other: the steps of the one without weights, shorter and deeper
    # the hips go down over the front foot while the other foot goes back, and move back only when it has landed
    n, old = "dumbbell_reverse_lunge", "reverse_lunge"; BZ = -.53; GO = {"reach": (-.104, .80, -.01, 50), "near": (-.119, .728, .008, 58), "land": (-.110, .724, .004, 58), "push": (-.110, .724, .004, 58), "q0": (-.065, .712, -.05, 56), "q1": (-.028, .69, -.10, 54), "half": (-.012, .63, -.145, 54), "q3": (0, .575, -.165, 56), "low": (0, .537, -.18, 58)}
    for k in ("stand", "go", "sway", "shift", "peel", "pass", "reach", "near", "land", "push", "q0", "q1", "half", "q3", "low"):
        o = {"q0": "q1", "sway": "shift"}.get(k, k); q, g = deepcopy(P[f"{old}_{o}"]), deepcopy(G[f"{old}_{o}"]); m = f"{n}_{k}"; a = {j: v for j, v in q["angles"].items() if j not in (*FLAT, "upper_arm", "forearm", "radius", "hand")}
        h = held([.25, -1, .0], [.23, -1, .09], IN, [0, 0, -1]); g["bone"] = {j: v for j, v in g["bone"].items() if "arm" not in j and "hand" not in j}; g["faces"] = {j: v for j, v in g["faces"].items() if "palm" not in j}; g["within"] = {**g["within"], "forearm": 4, "hand": 15}
        for w in ("free", "spots", "bone", "faces"): g[w] = {**g[w], **h[w]}
        g["points"]["ball_r"] = [-.120, 0, .137]; g["spots"] |= {"front_over": ["foot_r", [0, .40, 0]], "front_heel": ["foot_r", [0.0056, -0.0592, -0.0243]], "front_ball": ["toes_r", [0.0, -0.014, 0.0]]}; g["points"] |= {"front_heel": [-.09, .002, 0], "front_ball": [-.120, 0, .137]}  # counted twice: the foot that stays
        if k in GO or k in ("pass", "peel"): g["points"]["front_over"] = [-.0893, .4618, .0130]  # it does not tip
        if k == "sway": g["com"] = [-.045, .07]
        if k == "peel": g["points"]["ball_l"][0] = .118
        if k == "peel": g["points"]["knee_l"] = [.016, None, None]; g |= {"limits": 1, "margin": 5, "weigh": 4}  # near the line from hip to ankle
        if k in ("stand", "go", "sway", "shift"): g["points"] |= {"ball_l": [.120, 0, .137], "rear_heel": [.09, .002, 0], "rear_ball": [.120, 0, .137]}; g["spots"] |= {"rear_heel": ["foot_l", [-.0056, -.0592, -.0243]], "rear_ball": ["toes_l", [0, -.014, 0]]}
        if k in GO:
            x, hy, hz, tilt = GO[k]; t = radians(tilt); up, bz = {"reach": (.09, -.34), "near": (.024, BZ + .014)}.get(k, (.003, BZ)); tip = {"reach": 6, "near": 8, "land": 8, "push": 8}.get(k, 4)
            u, v = leg([hy, hz], [.065, .025]); c, d = leg([hy, hz], [up + .015 + .051 * cos(t) + .101 * sin(t), bz - .01 - .101 * cos(t) + .051 * sin(t)]); bare = {j: w for j, w in a.items() if j[:5] not in ("thigh", "shin_", "foot_") and j not in ("shin", "foot", "root")}
            a = {**bare, "root": {"flexion": tip}, "thigh_r": {"flexion": u + tip, "abduction": 2, "rotation": 4}, "shin_r": {"flexion": u - v}, "foot_r": {"dorsiflexion": -v}, "thigh_l": {"flexion": c + tip, "abduction": 2, "rotation": 4}, "shin_l": {"flexion": c - d}, "foot_l": {"dorsiflexion": min(36, -d - tilt)}, "toes_l": {"extension": min(70, tilt)}}
            if k == "low": g["points"].pop("heel_l", None)
            g["points"] |= {"ball_l": [.105, up, bz], **({} if k == "low" else {"heel_l": [None, up + .137 * sin(t), None]}), "hipmid": [x, hy, hz]}; g["spots"] = {**g["spots"], **HIPMID}; g["com"] = [x * .9, None]
            g["bone"] = {**g["bone"], "spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))]}; g["within"] |= {"foot": 36, "shin": 30, "thigh": 30, "root": 4}; g |= {"limits": 1, "margin": 5 if k in ("near", "land", "push") else 3}
            for w in ("knee_r", "knee_l"): g["points"].pop(w, None)
            if k in ("reach", "near", "land", "push", "q0"): g["points"] |= {"knee_r": [-.107, None, None], "knee_l": [.05, None, None]}
            if k in ("q1", "half", "q3", "low"): g["free"]["root"] = ["flexion"]; g["points"] |= {"knee_r": [-.065, None, None], "knee_l": [.075 if k == "low" else .068, None, None]}  # no leaning to the side
        P[m] = {**q, "base": "bar_grip", "angles": {**a, **arm(2, 10, 0, 6, -85, -6)}}; G[m] = {**g, "meet": h["meet"], "palms": 12}
        other(m, m + "_m")
    OUT = [(0, "stand"), (.25, "go"), (.45, "sway", 1), (.64, "shift"), (.84, "peel", 1), (1.08, "pass", 1), (1.32, "reach", 1), (1.56, "near", 1), (1.70, "land"), (1.86, "q0", 1), (2.02, "q1", 1), (2.24, "half", 1), (2.46, "q3", 1), (2.74, "low")]; END, REST = 2.74, .36
    K = OUT + [(2 * END + REST - t, {"stand": "go", "land": "push"}.get(k, k), *w) for t, k, *w in OUT[::-1]]; T = K[-1][0]  # back the same way; the foot is let go one key before it moves
    run(n, [*K, *[(T + t, k + "_m", *w) for t, k, *w in K[1:]]], END + REST / 2, nopin=True)

    # ======== on a bench
    # ---- press on the sloped bench of the incline press, palms to each other
    n = "neutral_grip_incline_press"
    for k, a, pro, ua, fa in (("low", arm(0, 40, 10, 112, -85), -8, [.62, -.62, .48], [-.03, 1, -.08]), ("half", arm(42, 50, 20, 78, -85), -3, [.74, -.06, .50], [-.12, 1, -.14]), ("high", arm(88, 35, 20, 48, -85), 1, [.50, .55, .36], [-.22, 1, -.14]), ("top", arm(135, -5, 0, 5, -85), 4, [.10, 1, .04], [.0, 1, .0])):
        key(f"{n}_{k}", {**P["inclinepress_low"]["angles"], "neck": {"flexion": 1}, "head": {"flexion": 1}, "scapula": {"protraction": pro}, **a}, held(ua, fa, IN, [0, .22, 1]), setup="seat", hold=SIT, within={"hand": 32, **({"forearm": 3} if k == "top" else {})}, reach=["thigh"])
    run(n, [(0, "top"), (.3, "top"), (.85, "high", 1), (1.35, "half", 1), (1.9, "low"), (2.2, "low"), (2.75, "half", 1), (3.2, "high", 1), (3.7, "top")], 2.05, setup="seat", slopes=[{**LEAN[0], "tilt": -43}])

    # ---- front raise face down: the chest on a pad 40 degrees from level, the knees on a low seat, the toes on the floor; the straight arms go from hanging to level
    n = "dumbbell_incline_front_raise"; TOP, SEAT = .284, .288; SETUPS["b24bod_kneel"] = {"props": [box("seat", [0, SEAT - .03, .935], [.56, .06, .126], .005, "rubber"), box("seat_leg", [0, (SEAT - .06) / 2, .94], [.05, SEAT - .06, .05]), box("seat_foot", [0, .02, .94], [.34, .04, .06])]}
    for k, up, pro in (("low", 3, 6), ("q1", 32, 6), ("half", 62, 7), ("top", 90, 8)):
        a = radians(up); d = [-.02, -cos(a), sin(a)]
        key(f"{n}_{k}", {"root": {"flexion": 50}, "neck": {"flexion": -8}, "thigh": {"flexion": 76, "abduction": 17, "rotation": 5}, "shin": {"flexion": 88, "rotation": -20}, "foot": {"dorsiflexion": 36, "inversion": 20}, "toes": {"extension": 36}, **arm(50 + up, 0, 0, 8, -85), "scapula": {"protraction": pro}}, held(d, d, IN, bend(*d[1:])), spots={f"ankle_{x}": [f"foot_{x}", [0, 0, 0]] for x in "rl"}, hold={"ball": fl} if k == "low" else {"knee": PIN, "ball": PIN}, setup="b24bod_kneel" if k == "low" else None,
            free={"thigh": LEGS3B["thigh"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, points={**side("knee", None, TOP, 0), **side("ball", None, 0, None)}, faces={"toes_r": UP, "toes_l": UP}, within={"forearm": 4, "hand": 15, "thigh": 3, "shin": 5, "foot": 6, "toes": 20})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.75, "top"), (2.15, "top"), (2.8, "half", 1), (3.25, "q1", 1), (3.85, "low")], 1.95, setup="b24bod_kneel", slopes=[{"tilt": 40, "size": [.26, .07, .52], "on": BACK, "along": .0}])

    # ---- back extension on a 45 degree bench: the legs stay, the trunk folds over the pad with a little rounding and comes up in line with the legs; one dumbbell upright at the chest
    n = "dumbbell_back_extension"; PLACES.update({f"b24bod_{j}_{x}": {"joint": f"{j}_{x}", "at": [0, 0, 0]} for j in ("shin", "foot") for x in "rl"}); LEGPIN = {f"b24bod_{j}_{x}": PIN for j in ("shin", "foot") for x in "rl"}; BELL = [0, -.105, .236]
    for k, root, bow, nod in (("top", 45, -2, -2), ("q1", 60, 2, -1), ("half", 76, 8, 0), ("q3", 92, 15, 1), ("low", 105, 20, 2)):
        t = root + bow
        key(f"{n}_{k}", {**ROUND, "root": {"flexion": root}, **back(bow), **NOD(nod), "thigh": {"flexion": root - 45, "abduction": 3, "rotation": 3}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": 0}, **arm(12, 4, -40, 112, -50, -8, -52)}, clasp(t, list, .052, BELL[1] + .080, BELL[2], .44), hold=LEGPIN, base=None, reach=[], palms=5)
    run(n, [(0, "top"), (.3, "top"), (.9, "q1", 1), (1.35, "half", 1), (1.8, "q3", 1), (2.4, "low"), (2.7, "low"), (3.2, "q3", 1), (3.6, "half", 1), (4.0, "q1", 1), (4.6, "top")], 2.55, [{"joint": "spine_05", "at": BELL, "own": [0, 1, 0]}], lowest=.12,
        slopes=[{"id": "thigh_pad", "tilt": 45, "size": [.40, .09, .26], "on": [f"thigh{e}_{x}" for e in ("", "_ease1", "_ease2") for x in "rl"], "along": -.01}, {"id": "foot_plate", "tilt": -45, "size": [.46, .03, .32], "on": [f"{j}_{x}" for j in ("foot", "toes") for x in "rl"], "press": .003, "finish": "steel"}], pads=[["shin", [0, -.33, -.115]]])

    # ---- crunch on a bench that falls 18 degrees towards the head: the dumbbell lies across behind the head, a hand on each end
    n = "dumbbell_decline_crunch_behind_head"; root = -108; PLACES["b24bod_hips"] = {"joint": "pelvis", "at": [0, 0, -.10]}; PLACES["b24bod_loin"] = {"joint": "pelvis", "at": [0, .15, -.10]}; BELL = [0, .182, -.064]
    for k, bow, nod in (("low", (0, 0, 0, 0, 0), 0), ("q1", (2, 4, 4, 4, 3), 5), ("half", (7, 9, 8, 7, 5), 7), ("top", (13, 14, 12, 9, 6), 9)):
        t = root + sum(bow)
        key(f"{n}_{k}", {**WRAP, "root": {"flexion": root}, **{f"spine_0{i + 1}": {"flexion": v} for i, v in enumerate(bow)}, **NOD(nod), "thigh": {"flexion": 24, "abduction": 8, "rotation": 5}, "shin": {"flexion": 92}, "foot": {"dorsiflexion": -15}, **arm(135, 40, -30, 105, -80)}, hold={"b24bod_hips": PIN, "b24bod_loin": PIN}, base=None, reach=[], free=dict(ARMS), limits=5, palms=14, bones=25, spots={"end_r": ["head", [-.148, *BELL[1:]]], "end_l": ["head", [.148, *BELL[1:]]]}, meet={"flat_palm_r>end_r": [0, 0, 0], "flat_palm_l>end_l": [0, 0, 0]},
            faces=palms(IN), bone=both("upper_arm", "forearm", lean([.40, .96, .04], t)), within={"upper_arm": 60, "forearm": 40, "hand": 45})
    run(n, [(0, "low"), (.3, "low"), (.7, "q1", 1), (1.1, "half", 1), (1.65, "top"), (2.2, "top"), (2.75, "half", 1), (3.2, "q1", 1), (3.8, "low")], 1.9, [{"joint": "head", "at": BELL, "own": [1, 0, 0]}], lowest=.30, slopes=[{"tilt": 18, "size": [.28, .07, 1.0], "on": ["pelvis", *BACK], "along": -.06}], pads=[["shin", [0, -.33, .087]], ["shin", [0, -.107, -.138]]])

    # ======== push-up with the hands on two dumbbells that lie close together along the body
    n, old = "dumbbell_close_grip_push_up", "man_maker"; X, FX = .11, .11
    for k, chest, ua in (("plank", None, None), ("half", .29, [.14, -.23, -.06]), ("low", .225, [.17, -.18, -.12])):
        q, g = deepcopy(P[f"{old}_{k}"]), deepcopy(G[f"{old}_{k}"]); m = f"{n}_{k}"; q["angles"]["thigh"] = {"flexion": -1, "abduction": 2, "rotation": -12}
        for w in ("handle", "end"):
            for x, d in (("r", -1), ("l", 1)): g["points"][f"{w}_{x}"][0] = d * X
        if k == "plank": g["points"] |= side("ball", FX, 0, None); g["bone"] = both("upper_arm", "hand", [-.14, -1, .26])
        else:
            q["angles"] |= arm(61, 23, -46, 77, -30, 17, -6) if k == "half" else arm(50, 29, -35, 103, -31, 26, -11); g["bones"] = 90; g["points"]["chest"] = [None, chest, None]; g["like"] = [n + "_plank", ["ball_r", "ball_l"]]; g["bone"] = both("upper_arm", "forearm", ua); g["within"] |= {"hand": 25, "upper_arm": 25, "forearm": 30}
        g["faces"] |= palms([-.86, .48, -.25]); g["palms"] = 20
        P[m], G[m] = q, g
    run(n, [(0, "plank"), (.3, "plank"), (1.0, "half", 1), (1.7, "low"), (2.0, "low"), (2.7, "half", 1), (3.4, "plank")], 1.85, ground=True)
