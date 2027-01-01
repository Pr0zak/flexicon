"""Kettlebell bench press, front raise, shrug, calf raise, curtsy lunge and prying goblet squat; reverse lunge and split squat with the front foot raised, Cuban press, decline crunch, squat to stand, Zercher squat."""
from copy import deepcopy
from math import cos, radians, sin
import more_b1_lunge, more_b2_legs, more_b14_bar

def add(L):
    for m in (more_b1_lunge, more_b2_legs, more_b14_bar): m.add(L)  # figures here start from poses in these files; written twice, they come out the same
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip = L["pose"], L["clip"]
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, LIE, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "LIE", "fl"))
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}; PIN = {"pin": True}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    palms = lambda v: {"palm_face": [-v[0], *v[1:]], "palm_face_l": list(v)}
    run = lambda n, keys, mid, bells=(), setup=None, **kw: (clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True, **({"setup": setup} if setup else {})), M[n].update(kw))
    def key(n, draft, *parts, hold=FEET, setup=None, base="bar_grip", **more):
        """A pose and its goals; each of `parts` is a piece of the goals (arms, legs), put together here."""
        pose(n, base, draft, hold=hold, reach=["thigh"], **({"setup": setup} if setup else {}))
        g = {"spread": .03, "limits": 1, "margin": 4, "even": True}
        for p in (*parts, more):
            for k, v in p.items(): g[k] = {**g[k], **v} if isinstance(v, dict) and k in g else v
        G[n] = g
    def toward(ua=None, fa=None, palm=None):  # where upper arm, forearm and palm point
        return {"free": dict(ARMS), "bone": {**(both("upper_arm", "forearm", ua) if ua else {}), **(both("forearm", "hand", fa) if fa else {})}, "faces": palms(palm) if palm else {}}
    def feet(half, out, tip, com, thigh=None, knee=None, hips=None):  # both feet flat, turned out, the trunk tipped forward
        return {"free": {**LEGS3B, "root": ["flexion"]}, "soles": 40, "weigh": 2, "bones": 60, "com": [None, com], "spots": dict(HIPMID), "faces": dict(SOLES), "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **(both("thigh", "shin", thigh) if thigh else {})},
                "points": {**side("heel", half, 0, 0), **side("ball", half + .137 * sin(radians(out)), 0, .137 * cos(radians(out))), **(side("knee", knee[0], None, knee[1]) if knee else {}), **({"hipmid": [0, hips, None]} if hips else {})}}
    def stand(tip, th, sh, ft, ab, rot, twist=-10): return {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": twist if sh > 20 else 0}, "foot": {"dorsiflexion": ft}}

    # ---- bench press: a kettlebell in each hand on the back of the forearm, palms towards each other, the elbows about 40 degrees from the sides
    n = "kettlebell_bench_press"; ON = {"mid_back": {"prop": "pad"}, **FEET}
    for k, pro, a, ua, fa in (("low", -10, arm(-4, 36, 0, 96, -80), [.60, -.46, .66], [.02, 1, .0]), ("q1", -6, arm(20, 34, 0, 80, -80), [.66, .06, .72], [.02, 1, .0]), ("half", -2, arm(46, 24, 0, 60, -80), [.54, .52, .62], [.01, 1, .0]), ("q3", 1, arm(68, 12, 0, 36, -80), [.38, .86, .36], [.01, 1, .0]), ("top", 3, arm(90, -2, 0, 5, -80), [.17, 1, .04], [.06, 1, .02])):
        key(f"{n}_{k}", {**LIE, "neck": {"flexion": 0}, "scapula": {"protraction": pro}, **a}, toward(ua, fa, [-1, 0, .1]), hold=ON, bones=40, palms=20, within={"hand": 12}, setup="long_bench")
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.05, "half", 1), (1.4, "q3", 1), (1.85, "top"), (2.3, "top"), (2.8, "q3", 1), (3.2, "half", 1), (3.55, "q1", 1), (4.0, "low")], 2.1, ["kettle_r", "kettle_l"], setup="long_bench", ball="forearm")

    # ---- front raise: one kettlebell, both hands side by side on its handle, palms down; it hangs straight down from the hands all the way
    n = "kettlebell_front_raise"; W = .046
    for k, up, ahead in (("low", 22, 0), ("q1", 40, 1), ("half", 62, 2), ("top", 87, 3)):
        a = radians(up); line = [-.20, -cos(a), sin(a)]
        key(f"{n}_{k}", {**LEGS, **arm(up, -14, -30, 4, -162, 4, -8), "scapula": {"protraction": ahead}}, {"free": dict(ARMS), "spots": dict(HUBS), "meet": both("bar", "hub", [.2, 0, 0]), "points": side("hub", W, None, None), "bone": both("upper_arm", "hand", line), "faces": palms([0, -sin(a), -cos(a)])}, bones=60, palms=8, within={"forearm": 3, "upper_arm": 16, "radius": 14, "hand": 22})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.15, "half", 1), (1.75, "top"), (2.2, "top"), (2.9, "half", 1), (3.35, "q1", 1), (4.0, "low")], 1.95, ["kettle_both"], ball="down")

    # ---- shrug: a kettlebell in each hand beside the thighs; only the shoulders rise
    n = "kettlebell_shrug"; HANG = {**LEGS, **arm(2, 12, 0, 6, -85)}
    for k, lift, x in (("low", 0, .26), ("top", 23, .31)): key(f"{n}_{k}", {**HANG, "scapula": {"elevation": lift}}, toward([x, -1, .0], [x - .03, -1, .08], [-1, 0, 0]), bones=60, palms=20, within={"forearm": 4, "hand": 12})
    run(n, [(0, "low"), (.3, "low"), (1.2, "top"), (2.0, "top"), (3.1, "low")], 1.6, ["kettle_r", "kettle_l"], ball="arm")

    # ---- calf raise: the balls of the feet on the board of the one with dumbbells, a kettlebell in each hand
    n = "kettlebell_calf_raise"
    for k, old in (("low", "calf_low"), ("mid", "calf_mid"), ("top", "calf_top")):
        p = deepcopy(P[old]); q = {**P.get(p.get("base"), {}).get("angles", {}), **p["angles"]}
        key(f"{n}_{k}", {**{j: v for j, v in q.items() if j in ("root", "thigh", "shin", "foot", "toes")}, "root": {"flexion": 5.5}, "foot": {"dorsiflexion": q["foot"]["dorsiflexion"] - 1.5}, **arm(5, 12, 0, 6, -85)}, toward([.27, -1, .0], [.24, -1, .08], [-1, 0, 0]), {"free": {"thigh": ["abduction", "rotation"], "foot": ["inversion"]}, "points": {"ball_r": [-.15, .05, .16], "ball_l": [.15, .05, .16]}}, hold={"ball": {"prop": "board"}}, setup="board", bones=60, palms=20, within={"forearm": 4, "hand": 12})
        P[f"{n}_{k}"]["reach"] = []
    run(n, [(0, "low"), (.3, "low"), (.8, "mid", 1), (1.3, "top"), (1.8, "top"), (2.55, "mid", 1), (3.3, "low")], 1.55, ["kettle_r", "kettle_l"], setup="board", ball="arm")

    # ---- curtsy lunge, one side after the other: the legs of the one with dumbbells, the kettlebell held in front of the chest as in the goblet squat
    n = "kettlebell_alternating_curtsy_lunge"; old = "curtsy_lunge"; HELD = {**arm(19.7, 8.1, -15.5, 109.1, -51.8, -1.1, 38.5), "scapula": {"protraction": -12, "elevation": -6}}
    ARMJ = ("upper_arm", "forearm", "radius", "hand", "scapula"); bare = lambda j: j[:-2] if j[-2:] in ("_r", "_l") else j; own = lambda j: bare(j) not in ARMJ
    flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    for k in [k for k in P if k.startswith(old + "_")]:
        m = n + k[len(old):]; P[m] = {**P[k], "angles": {**{j: v for j, v in P[k]["angles"].items() if own(j)}, **HELD}}; g = dict(G[k])
        g["free"] = {j: v for j, v in g["free"].items() if own(j)}; g["bone"] = {j: v for j, v in g["bone"].items() if own(j.split(">")[0])}; g["faces"] = {j: v for j, v in g["faces"].items() if j[:4] != "palm"}; g["within"] = {j: v for j, v in g["within"].items() if own(j)}; G[m] = g
        if k == old + "_pass": g["points"] = {**g["points"], "ball_l": [.10, .11, -.24]}
        if k == old + "_peel": g["points"] = {**g["points"], "heel_l": [.107, .125, -.016]}
        if k == old + "_reach": g["points"] = {**g["points"], "ball_l": [-.06, .12, -.43]}
        if k[len(old) + 1:] in ("near", "land", "push", "q1", "half", "q3", "low"):  # the toes of the rear foot point forward from landing to leaving, or the foot turns on its ball
            x, _, z = g["points"]["ball_l"]; g["spots"] = {**g["spots"], "tip_l": ["toes_l", [0, -.012, .06]]}; g["points"] = {**g["points"], "tip_l": [x, None, z + .06]}
        P[m + "2"] = {**P[m], "hold": {flip(a): v for a, v in P[m]["hold"].items()}}; G[m + "2"] = {"mirror": m}
    keys = [(t, n + k[len(old):], *w) for t, k, *w in C[old]["keys"]]; T = keys[-1][0]
    clip(n, keys + [(round(t + T, 2), k + "2", *w) for t, k, *w in keys[1:]], 3.5, ["kettle_horns"], loop=True, nopin=True); M[n]["ball"] = "under"

    # ---- reverse lunge from a low platform: both feet start on it, the left foot goes back and down to the floor
    n = "deficit_reverse_lunge"; old = "reverse_lunge"; H = .10; lower = {"land", "push", "q1", "half", "q3", "low"}
    SETUPS["b17ket_step"] = {"props": [{"id": "step", "kind": "box", "at": [0, H / 2, .045], "size": [.56, H, .36], "finish": "wood", "edge": .005}]}
    LEAN = {"peel": .05, "pass": .10, "reach": .14, "near": .17, "land": .19, "push": .19, "q1": .21, "half": .23, "q3": .25, "low": .27}  # slope of the trunk, forward over up
    HIPS = {"near": [0, .83, -.29], "land": [0, .80, -.31], "push": [0, .80, -.31], "q1": [0, .75, -.345], "half": [0, .685, -.375], "q3": [0, .615, -.38], "low": [0, None, -.38]}
    BEND = {"near": (60, 52, -14, 30), "land": (64, 54, -14, 30), "push": (64, 54, -14, 30), "q1": (76, 68, -10, 46), "half": (84, 78, -6, 64), "q3": (98, 94, -2, 80), "low": (110, 106, 2, 92)}
    for k in [k for k in P if k.startswith(old + "_")]:
        m = k[len(old) + 1:]; q = f"{n}_{m}"; P[q] = deepcopy(P[k]); g = G[q] = deepcopy(G[k]); pts = g["points"]
        for a in ("heel_r", "ball_r"): pts[a][1] += H
        if m not in lower:
            for a in ("heel_l", "ball_l"):
                if a in pts and pts[a][1] is not None: pts[a][1] += H * (.5 if m == "near" else 1)
        if m in HIPS: pts["hipmid"] = HIPS[m]
        if m in LEAN: g["bone"]["spine_01>neck_01"] = [0, 1, LEAN[m]]; P[q]["angles"]["root"] = {"flexion": 1 + 50 * LEAN[m]}
        if m in BEND: a, b, c, d = BEND[m]; P[q]["angles"] |= {"thigh_r": {"flexion": a, "abduction": 1, "rotation": 4}, "shin_r": {"flexion": b}, "thigh_l": {"flexion": c, "abduction": 1, "rotation": 4}, "shin_l": {"flexion": d}}
        if m == "low": pts["knee_l"] = [.085, .092, None]; pts["ball_l"][1] = .003; pts.pop("heel_l", None); P[q]["angles"]["toes_l"] = {"extension": 72}
        if m == "stand": P[q] |= {"hold": {"heel": {"prop": "step"}, "ball": {"prop": "step"}}, "setup": "b17ket_step"}
    C[n] = {**C[old], "keys": [(t, n + k[len(old):], *w) for t, k, *w in C[old]["keys"]], "setup": "b17ket_step"}; M[n] = {**M[old]}

    # ---- split squat with the front foot on a low platform: the feet stay, the hips go straight down until the front knee is fully bent
    n = "front_foot_elevated_split_squat"; old = "goblet_split_squat"; H = .08; free = G["reverse_lunge_stand"]
    SETUPS["b17ket_low_step"] = {"props": [{"id": "step", "kind": "box", "at": [-.011, H / 2, .433], "size": [.36, H, .34], "finish": "wood", "edge": .005}]}
    HIPS = {"top": [0, None, -.365], "go": [0, None, -.365], "q1": [0, .815, -.345], "half": [0, .72, -.33], "q3": [0, .615, -.31], "low": [0, None, -.295]}
    BEND = {"q1": (52, 42, -16, 32), "half": (74, 70, -11, 55), "q3": (96, 96, -5, 78), "low": (114, 118, 0, 98)}
    LOOSEARM = {j: v for j, v in P["reverse_lunge_stand"]["angles"].items() if bare(j) in ARMJ}
    for k in [k for k in P if k.startswith(old + "_")]:
        m = k[len(old) + 1:]; q = f"{n}_{m}"; P[q] = {**deepcopy(P[k]), "angles": {**{j: v for j, v in P[k]["angles"].items() if own(j) and bare(j)[:-3] not in ("index", "middle", "ring", "little", "thumb")}, **FLAT, **LOOSEARM}}; g = G[q] = deepcopy(G[k]); pts = g["points"]
        for w in ("bone", "within", "faces"): g[w] = {**{j: v for j, v in g[w].items() if own(j.split(">")[0]) and j[:4] != "palm"}, **{j: v for j, v in free[w].items() if not own(j.split(">")[0]) or j[:4] == "palm"}}
        g.pop("meet", None); g["palms"] = 15
        for a in ("heel_r", "ball_r"): pts[a][1] += H
        pts["hipmid"] = HIPS[m]; pts["ball_l"] = [pts["ball_l"][0], 0, -.715]
        if m in BEND: a, b, c, d = BEND[m]; P[q]["angles"] |= {"thigh_r": {"flexion": a, "abduction": 1, "rotation": 4}, "shin_r": {"flexion": b}, "thigh_l": {"flexion": c, "abduction": 1, "rotation": 4}, "shin_l": {"flexion": d}}
        if m == "low": pts["knee_l"] = [.085, .08, None]; pts["ball_l"][1] = .003; P[q]["angles"]["toes_l"] = {"extension": 72}
        if m in ("top", "go"): g["within"] = {**g["within"], "shin_r": 30, "shin_l": 6}; P[q]["angles"] |= {"thigh_r": {"flexion": 32, "abduction": 1, "rotation": 4}, "shin_r": {"flexion": 18}, "foot_r": {"dorsiflexion": -12}}  # the front foot stands higher: its knee is not quite straight
        if m == "top": P[q] |= {"hold": {"heel_r": {"prop": "step"}, "ball_l": fl}, "setup": "b17ket_low_step"}
    C[n] = {**C[old], "keys": [(t, n + k[len(old):], *w) for t, k, *w in C[old]["keys"]], "setup": "b17ket_low_step"}; M[n] = {"mid": M[old]["mid"]}

    # ---- Cuban press: the elbows go up to the sides, the forearms turn from hanging to upright round the level upper arms, then both dumbbells go overhead
    n = "cuban_press"; dumb = L["BOTH"]
    for k, a, ua, fa, palm in (("hang", arm(18, 6, 0, 10, -150), [.18, -1, .24], [.08, -1, .36], [0, 0, -1]), ("rise", arm(14, 42, -40, 70, -150), [.80, -.60, .20], [-.10, -1, .16], [0, 0, -1]), ("row", arm(20, 84, -80, 88, -150), [1, .0, .24], [.0, -1, .14], [0, -.1, -1]), ("t1", arm(20, 84, -45, 90, -150), [1, .0, .24], [.0, -.62, .78], [0, -.78, -.62]),
                               ("t2", arm(20, 84, 0, 90, -150), [1, .0, .24], [.0, .0, 1], [0, -1, 0]), ("t3", arm(20, 84, 40, 90, -150), [1, .0, .24], [.0, .70, .71], [0, -.71, .70]), ("goal", arm(20, 84, 76, 90, -150), [1, .0, .20], [.0, 1, .05], [0, 0, 1]), ("press", arm(28, 124, 72, 50, -150), [.72, .68, .14], [-.14, 1, .02], [0, 0, 1]), ("top", arm(30, 158, 70, 6, -150), [.26, 1, .04], [.16, 1, .0], [0, 0, 1])):
        key(f"{n}_{k}", {**LEGS, **a, "scapula": {"elevation": 4 if k == "top" else 0}}, toward(ua, fa, palm), bones=70, palms=20, within={"hand": 14, **({"forearm": 5} if k in ("hang", "top") else {})})
    up = [(0, "hang"), (.3, "hang"), (.75, "rise", 1), (1.2, "row"), (1.45, "row"), (1.8, "t1", 1), (2.05, "t2", 1), (2.3, "t3", 1), (2.7, "goal"), (2.95, "goal"), (3.4, "press", 1), (3.9, "top"), (4.3, "top")]
    run(n, up + [(round(8.2 - t, 2), *w) for t, *w in up[1:-2][::-1]] + [(8.2, "hang")], 2.2, dumb)

    # ---- decline crunch: a bench that falls 30 degrees towards the head, the shins over its raised end; only the head and the upper back curl up
    n = "decline_crunch"; TILT = 30
    PLACES["b17ket_hips"] = {"joint": "pelvis", "at": [0, 0, -.10]}; PLACES["b17ket_loin"] = {"joint": "pelvis", "at": [0, .15, -.10]}  # the pelvis stays where the first key put it
    NOD = L["NOD"]; EARS = {**FLAT, "upper_arm": {"flexion": 91, "abduction": 50, "rotation": -30}, "forearm": {"flexion": 130}, "radius": {"supination": -60}, "hand": {"flexion": -12}}
    for k, bow, nod in (("low", (0, 0, 0, 0, 0), 1), ("q1", (0, 0, 1, 5, 5), 5), ("half", (0, 0, 3, 8, 9), 8), ("top", (0, 1, 5, 12, 13), 9)):
        root = -90 - TILT; a = radians(root + sum(bow)); ahead, upw = (-sin(a), cos(a)), (cos(a), sin(a)); elbow = [.65 * p + .15 * q for p, q in zip(ahead, upw)]; h = radians(root + sum(bow) + 3 * nod); ear = [.06 * sin(h), -.06 * cos(h)]
        key(f"{n}_{k}", {"root": {"flexion": root}, **{f"spine_0{i + 1}": {"flexion": v} for i, v in enumerate(bow)}, **NOD(nod), "thigh": {"flexion": 5, "abduction": 8, "rotation": 5}, "shin": {"flexion": 84}, "foot": {"dorsiflexion": 5}, **EARS}, base=None, hold={}, free=dict(ARMS), spread=.05, palms=4, bones=20, within={"hand": 20, "upper_arm": 50, "radius": 70}, faces=palms([-1, 0, 0]),
            meet={"fingertip_r>head_side_r": [-.012, *ear], "fingertip_l>head_side_l": [.012, *ear]}, bone=both("upper_arm", "forearm", [.85, *elbow]))
        P[f"{n}_{k}"].pop("reach"); P[f"{n}_{k}"]["hold"] = {"b17ket_hips": PIN, "b17ket_loin": PIN}
        for q in ("limits", "margin"): G[f"{n}_{k}"].pop(q)
    run(n, [(0, "low"), (.3, "low"), (.7, "q1", 1), (1.1, "half", 1), (1.6, "top"), (2.3, "top"), (2.8, "half", 1), (3.2, "q1", 1), (3.8, "low")], 1.95, lowest=.30, slopes=[{"tilt": TILT, "size": [.28, .07, 1.26], "on": ["pelvis", "spine_01", "spine_02", "spine_03", "spine_04", "spine_05"], "along": -.125}], pads=[["shin", [0, -.33, .087]], ["shin", [0, -.107, -.138]]])

    # ---- prying hold: a deep squat with the kettlebell at the chest and the elbows inside the knees; at the bottom they push the knees apart, let go and push again
    n = "goblet_squat_prying_hold"
    def chest(y, z): return {f"{k}_{x}": ["spine_05", [m * .085, y - .93 * d, z + .37 * d]] for x, m in (("r", -1), ("l", 1)) for k, d in (("grip", 0), ("end", .2))}  # a hand on each side of the handle, the ball below
    ELBOWS = {"elbow_r": ["forearm_r", [0, 0, 0]], "elbow_l": ["forearm_l", [0, 0, 0]]}; HANDS = {f"{a}_{x}>{b}_{x}": [0, 0, 0] for x in "rl" for a, b in (("hub", "grip"), ("bar", "end"))}
    for k, tip, bow, leg, hips, knee, elbow, up, com in (("stand", 2, 0, (5, 5, 2, 9, 20), None, None, (.235, None), .05, .085), ("25", 8, 0, (34, 36, 14, 18, 24), .82, .20, (.235, None), .06, .085), ("50", 18, 2, (64, 64, 22, 24, 26), .70, .25, (.225, None), .08, .085), ("85", 30, 6, (96, 98, 32, 28, 26), .53, .29, (.205, None), .12, .08),
                                                         ("low", 42, 12, (119, 132, 37, 32, 26), .318, .30, (.19, .467), .14, .105), ("out", 42, 12, (119, 133, 37, 36, 26), .305, .325, (.215, .46), .14, .115)):
        key(f"{n}_{k}", {**stand(tip - bow, *leg, twist=-22), **L["back"](bow), "neck": {"flexion": -tip / 4}, **arm(30 + tip, 6, -18, 118, -52, -1, 30), "scapula": {"protraction": -4, "elevation": -4}}, feet(.165, 32, tip, com, knee=(knee, None) if knee else None, hips=hips), {"free": dict(ARMS), "spots": {**HUBS, **chest(up, .225), **ELBOWS}, "meet": HANDS, "points": side("elbow", *elbow, None)}, weigh=3, within={"root": 4, "shin": 22, "thigh": 30, "upper_arm": 40, "forearm": 30, "hand": 45})
    run(n, [(0, "stand"), (.3, "stand"), (.7, "25", 1), (1.1, "50", 1), (1.65, "85", 1), (2.4, "low"), (2.7, "low"), (3.3, "out"), (3.7, "out"), (4.3, "low"), (4.9, "out"), (5.3, "out"), (5.9, "low"), (6.55, "85", 1), (7.0, "50", 1), (7.35, "25", 1), (7.8, "stand")], 3.5, ["kettle_horns"], ball="under")

    # ---- squat to stand: fold and take hold of the toes, sink into a deep squat between the arms, lift the hips again, let go and stand up
    n = "bodyweight_squat_to_stand"; HOOK = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 10), (2, 30), (3, 20))}
    TOES = side("fingertip", .203, .022, .205)
    for k, tip, bow, leg, hips, knee, reach, com in (("stand", 1, 0, (4, 4, 1, 9, 22), None, None, 2, .07), ("bow1", 45, 6, (48, 10, 3, 9, 22), None, None, 40, .06), ("bow2", 95, 12, (94, 14, 4, 9, 22), None, None, 80, .06), ("fold", 121, 14, (116, 14, 5, 10, 22), None, None, 98, .06),
                                                     ("m1", 97, 22, (126, 66, 20, 20, 24), .73, .235, 92, .075), ("m2", 82, 20, (126, 92, 27, 26, 26), .60, .272, 80, .10), ("m3", 68, 19, (125, 110, 32, 32, 26), .47, .334, 70, .11), ("low", 49, 14, (119, 128, 36, 34, 26), .335, .343, 62, .11)):
        hold = k not in ("stand", "bow1", "bow2"); down = {"stand": [.16, -1, .05], "bow1": [.10, -1, .05], "bow2": [.08, -1, .03]}.get(k)
        key(f"{n}_{k}", {**HOOK, **stand(tip - bow, *leg, twist=-18), **L["back"](bow), "neck": {"flexion": -6 if tip > 60 else -tip / 6}, **arm(reach, 6, -10 if hold else 0, 6, -85 if k == "stand" else -150), "scapula": {"protraction": 8, "elevation": -5} if hold else {}}, feet(.16, 34, tip, com, knee=(knee, None) if knee else None, hips=hips),
            {"free": dict(ARMS), "points": TOES if hold else {}, "bone": both("upper_arm", "hand", down) if down else {}, "faces": palms([-1, 0, 0] if k == "stand" else [0, -.2, -1])}, base=None, palms=12, weigh=3, within={"root": 8, "shin": 12 if not hold else 30, "thigh": 25, "forearm": 8, "hand": 40})
    run(n, [(0, "stand"), (.3, "stand"), (.9, "bow1", 1), (1.4, "bow2", 1), (2.0, "fold"), (2.4, "fold"), (2.85, "m1", 1), (3.25, "m2", 1), (3.65, "m3", 1), (4.2, "low"), (5.2, "low"), (5.75, "m3", 1), (6.15, "m2", 1), (6.55, "m1", 1), (7.0, "fold"), (7.4, "fold"), (8.0, "bow2", 1), (8.5, "bow1", 1), (9.1, "stand")], 4.7)

    # ---- Zercher squat: the bar in the bend of the elbows; it keeps its place on the trunk, and the arms their angles
    n = "barbell_zercher_squat"; HALF, OUT = .155, 12.4; HELD = {**arm(40, 0, -34, 105, -70), "scapula": {"protraction": 4}}
    for k, tip, leg, line in (("stand", 2, (6, 4, 3, 10, 22), None), ("25", 7, (32, 32, 13, 18, 22), [.9, -3.3, 1]), ("50", 17, (62, 58, 20, 22, 22), [.58, -1.0, 1]), ("85", 28, (97, 96, 33, 26, 22), [.55, -.42, 1]), ("low", 33, (124, 120, 36, 24, 22), [.56, .0, 1])):
        th, sh, ft, ab, rot = leg
        key(f"{n}_{k}", {**stand(tip, th, sh, ft, ab, rot - 4, twist=-14), **HELD}, {"free": {**LEGS3B, "root": ["flexion"]}, "soles": 40, "weigh": 3, "bones": 60, "com": [None, .10], "faces": dict(SOLES), "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **(both("thigh", "shin", line) if line else {})}, "points": {**side("heel", HALF, 0, 0), **side("ball", .185, 0, None)}}, within={"root": 1}, margin=3)
    run(n, [(0, "stand"), (.3, "stand"), (.65, "25", 1), (.98, "50", 1), (1.5, "85", 1), (2.2, "low"), (2.5, "low"), (3.0, "85", 1), (3.4, "50", 1), (3.68, "25", 1), (4.1, "stand")], 2.35, [{"joint": "spine_05", "at": [0, -.049, .204], "own": [1, 0, 0], "bar": True}])
