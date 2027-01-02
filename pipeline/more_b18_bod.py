"""Body weight: sissy squat, reverse crunch and leg raise on a bench, dip, knee raise and L-sit on parallel bars, squat to calf raise, tibialis raise at a wall, step-down, hip flexor stretch, handstand push-up, cow face pose."""
from copy import deepcopy
from math import cos, radians, sin
import more_b2_legs, more_b17_bar

def add(L):
    for m in (more_b2_legs, more_b17_bar): m.add(L)  # figures here start from poses and places in these files; written twice, they come out the same
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, back, NOD, bench = (L[k] for k in ("pose", "clip", "back", "NOD", "bench"))
    FEET, FLAT, ARMS, LEGS3B, UP, fl, S = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "fl", "S")); PIN = {"pin": True}; DOWN = [0, -1, 0]
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}; IN = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    palms = lambda v: {"palm_face": [-v[0], *v[1:]], "palm_face_l": list(v)}
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    box = lambda i, at, size, edge=.005, finish="steel": {"id": i, "kind": "box", "at": at, "size": size, "finish": finish, "edge": edge}
    TRUNK = lambda d: {f"spine_0{i}": d for i in range(1, 6)}; line = lambda deg: {"spine_01>neck_01": [0, cos(radians(deg)), sin(radians(deg))]}
    HANGS = both("upper_arm", "hand", [.16, -1, .04]); ATSIDE = arm(2, 6, 0, 6, -85)
    def key(k, draft, hold, setup=None, base=None, reach=(), **g):
        pose(k, base, draft, hold=hold, reach=list(reach), **({"setup": setup} if setup else {})); G[k] = {"spread": .03, "bones": 40, "limits": 1, "margin": 3, **g}
    def run(n, keys, mid, setup=None, nopin=False, **kw): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, loop=True, **({"setup": setup} if setup else {}), **({"nopin": True} if nopin else {})); M[n].update(kw)
    def again(a, b, hold): P[a] = {**P[b], "hold": hold}; G[a] = {"same": b}

    # ======== on two parallel bars, 1.30 m high, the feet off the floor
    W, H, R = .24, 1.30, .014
    SETUPS["b18bod_bars"] = {"props": [q for k, m in (("r", -1), ("l", 1)) for q in (box(f"bar_{k}", [m * W, H, -.13], [2 * R, 2 * R, .84], R), box(f"cap_{k}", [m * W, H, .30], [.044, .044, .02], .01, "rubber"),
        *(box(f"leg_{k}{j}", [m * (W + .024), (H + R) / 2, z], [.04, H + R, .04]) for j, z in (("a", .24), ("b", -.50))), box(f"foot_{k}", [m * (W + .024), .02, -.13], [.06, .04, 1.0]))]}
    SUPPORT = {f"b17bar_{k}_{x}": {"prop": f"{prop}_{x}", "face": "right" if x == "r" and face == "left" else face} for k, prop, face in (("over", "bar", "top"), ("out", "bar", "left"), ("end", "cap", "back")) for x in "rl"}
    AIR = {**{f"b17bar_hub_{x}": PIN for x in "rl"}, **{f"b17bar_{k}_{x}": SUPPORT[f"b17bar_{k}_{x}"] for k in ("over", "end") for x in "rl"}}; q = [.276 * a + .961 * v for a, v in zip([0, 0, -1], [-.96, .27, 0])]
    def onbars(k, root, bow, elev, a, ua, leg, first=False, nod=-1, elbow=3, free={}, air=None, **more):
        g = {"free": {**ARMS, "root": ["flexion"], **free}, "within": {"root": 4, "forearm": elbow, **more.pop("within", {})}, "bones": 15, "palms": 60, "margin": 2, "com": [None, 0], "weigh": 3, "spots": {**HUBS, **HIPMID, **more.pop("spots", {})}, "meet": {**both("bar", "hub", [0, 0, -.2]), **more.pop("meet", {})}, "faces": {"palm_face": [-q[0], *q[1:]], "palm_face_l": q}, "points": {**side("hub", W, H, 0), **more.pop("points", {})}, "bone": {**both("upper_arm", "forearm", ua), **more.pop("bone", {})}, **more}
        key(k, S({"root": {"flexion": root}, **back(bow), **NOD(nod), "scapula": {"elevation": elev}, **leg, **a}), SUPPORT if first else air or AIR, "b18bod_bars", "bar_grip", **g)
    legs = lambda th, sh, ft: {"thigh": {"flexion": th, "abduction": -1, "rotation": sh / 12}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": ft}}  # the feet stay together
    STRAIGHT, STRUT = arm(-1, 8, 4, 1, -85), [.15, -1, 0]

    # ---- dip with the trunk upright: the elbows bend straight back, close to the body; the shins are crossed behind
    n = "triceps_dip"; OPEN = {k: v for k, v in AIR.items() if "_end_" not in k}; CROSSED = {"thigh_r": {"flexion": 2, "abduction": -4, "rotation": -4}, "shin_r": {"flexion": 62}, "thigh_l": {"flexion": -2, "abduction": -4, "rotation": -4}, "shin_l": {"flexion": 72}, "foot": {"dorsiflexion": -30}}
    for k, root, bow, elev, a, ua in (("top", 2, 3, -9, STRAIGHT, STRUT), ("q1", 4, 3, -5, arm(-22, 8, 0, 36, -85), [.13, -.86, -.50]), ("half", 7, 3, -1, arm(-46, 8, 0, 68, -85), [.12, -.62, -.78]), ("low", 9, 3, 3, arm(-68, 8, 0, 100, -85), [.12, -.38, -.92])):
        onbars(f"{n}_{k}", root, bow, elev, a, ua, CROSSED, k == "top", elbow=3 if k == "top" else 14, even=False, air=OPEN)
    again(n + "_go", n + "_top", OPEN)
    run(n, [(0, "top"), (.3, "go"), (.85, "q1", 1), (1.3, "half", 1), (1.9, "low"), (2.1, "low"), (2.6, "half", 1), (2.95, "q1", 1), (3.5, "go")], 2.0, "b18bod_bars")

    # ---- knee raise: the arms stay straight, both bent knees rise above the level of the hips and the pelvis rolls back with them
    n = "dip_bar_knee_raise"
    for k, root, bow, leg in (("low", -4, 7, (4, 1, -38)), ("q1", -7, 10, (30, 34, -30)), ("half", -11, 15, (50, 62, -22)), ("q3", -16, 21, (72, 84, -18)), ("top", -20, 26, (90, 96, -15))):
        onbars(f"{n}_{k}", root, bow, -10, STRAIGHT, STRUT, legs(*leg), k == "low", nod=1, even=True)
    again(n + "_go", n + "_low", AIR)
    run(n, [(0, "low"), (.3, "go"), (.75, "q1", 1), (1.1, "half", 1), (1.45, "q3", 1), (1.9, "top"), (2.7, "top"), (3.3, "q3", 1), (3.75, "half", 1), (4.2, "q1", 1), (4.8, "go")], 2.3, "b18bod_bars")

    # ---- L-sit: straight arms, the straight legs rise until they are level and stay there
    n = "parallel_bar_l_sit"
    for k, root, bow, leg, d in (("low", -4, 7, (4, 1, -38), None), ("q1", -5, 7, (30, 1, -42), None), ("half", -5, 7, (52, 1, -44), None), ("q3", -4, 6, (72, 1, -45), None), ("top", -2, 5, (88, 1, -45), [-.02, .0, 1])):
        onbars(f"{n}_{k}", root, bow, -10, STRAIGHT, STRUT, legs(*leg), k == "low", nod=1, even=True, **({"free": {"thigh": ["flexion"]}, "bone": both("thigh", "shin", d)} if d else {}))
    again(n + "_go", n + "_low", AIR)
    run(n, [(0, "low"), (.3, "go"), (.75, "q1", 1), (1.15, "half", 1), (1.55, "q3", 1), (2.1, "top"), (5.1, "top"), (5.65, "q3", 1), (6.05, "half", 1), (6.45, "q1", 1), (7.0, "go")], 3.6, "b18bod_bars")

    # ======== lying on a bench
    # ---- leg raise: the hands hold the end of the bench behind the head, both straight legs go from level to upright
    n = "bench_lying_leg_raise"; TOP, END = .43, -.95; bench("b18bod_flat", END + .58, 1.16, TOP, .30)
    HOOK = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 62), (2, 20), (3, 2))}; ON = {"flat_palm": {"prop": "pad", "face": "back"}, "back": {"prop": "pad"}}
    for k, th in (("low", 2), ("q1", 24), ("half", 46), ("q3", 68), ("top", 90)):
        key(f"{n}_{k}", {**HOOK, "root": {"flexion": -90}, "neck": {"flexion": 4}, "thigh": {"flexion": th, "abduction": -3}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -22}, "upper_arm": {"flexion": 150, "abduction": 8}, "forearm": {"flexion": 70}, "radius": {"supination": -40}, "hand": {"flexion": -10}}, ON, "b18bod_flat", free=dict(ARMS), even=True, palms=40, bones=15, faces={"palm_face": [0, 0, 1], "palm_face_l": [0, 0, 1]},
            spots={"rump": ["pelvis", [-.0593, -.0258, -.0587]], "nape": ["head", [0, .095, -.087]]}, bone={**both("upper_arm", "forearm", [.2, .7, -.7]), **both("hand", "middle_01", DOWN)}, points={**side("flat_palm", .09, TOP - .042, END), "rump": [None, TOP + .004, None], "nape": [0, None, END + .07]})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.6, "q3", 1), (2.1, "top"), (2.7, "top"), (3.4, "q3", 1), (3.95, "half", 1), (4.5, "q1", 1), (5.2, "low")], 2.4, "b18bod_flat")

    # ---- reverse crunch on a sloped bench, the head at the high end: the hands hold the sides of the pad beside the head; the pelvis rolls up and the knees come to the chest
    n = "decline_reverse_crunch"; TILT = 20; A = radians(-90 + TILT); room = lambda x, u, f: [x, u * cos(A) - f * sin(A), u * sin(A) + f * cos(A)]  # a direction of the chest (left, towards the head, to the front) in the room
    PLACES["b18bod_nape"] = {"joint": "spine_05", "at": [0, .08, -.09]}; PLACES["b18bod_blades"] = {"joint": "spine_05", "at": [0, -.08, -.09]}
    SIDES = {"side_r": ["spine_05", [-.153, .35, -.118]], "side_l": ["spine_05", [.153, .35, -.118]]}; CLASP = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 58), (2, 42), (3, 15))}
    for k, root, sp, th, sh in (("low", 0, (0, 0, 0), 90, 90), ("q1", -9, (5, 3, 1), 95, 94), ("half", -20, (10, 6, 4), 101, 98), ("q3", -31, (14, 10, 7), 107, 102), ("top", -42, (18, 14, 10), 112, 105)):
        key(f"{n}_{k}", {**CLASP, "root": {"flexion": -90 + TILT + root}, **{f"spine_0{i + 1}": {"flexion": v} for i, v in enumerate(sp)}, "neck": {"flexion": 4}, "thigh": {"flexion": th, "abduction": -1, "rotation": 8}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": -15}, "upper_arm": {"flexion": 150, "abduction": 8}, "forearm": {"flexion": 115}, "radius": {"supination": -80}, "hand": {"flexion": -10}}, {"b18bod_nape": PIN, "b18bod_blades": PIN}, free=dict(ARMS), even=True, palms=40, bones=20,
            spots=SIDES, meet={"flat_palm_r>side_r": [0, 0, 0], "flat_palm_l>side_l": [0, 0, 0]}, faces={"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, bone={**both("upper_arm", "forearm", room(.25, .35, .9)), **both("hand", "middle_01", room(0, .2, -1))})
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.1, "half", 1), (1.45, "q3", 1), (1.9, "top"), (2.3, "top"), (2.9, "q3", 1), (3.35, "half", 1), (3.8, "q1", 1), (4.4, "low")], 2.1, lowest=.36, slopes=[{"tilt": -TILT, "size": [.30, .07, 1.26], "on": ["pelvis", "spine_01", "spine_02", "spine_03", "spine_04", "spine_05"], "along": -.15}])

    # ======== standing
    # ---- squat, then onto the balls of the feet: the squat of bodyweight_squat, and a calf raise when the legs are straight again
    n = "squat_to_calf_raise"; old = "bodyweight_squat"
    for k in ("stand", "12", "25", "50", "85", "low"): P[f"{n}_{k}"] = deepcopy(P[f"{old}_{k}"]); G[f"{n}_{k}"] = deepcopy(G[f"{old}_{k}"]); P[f"{n}_{k}"]["hold"] = {"heel": PIN, "ball": PIN}
    P[n + "_first"] = {**P[n + "_stand"], "hold": FEET}; G[n + "_first"] = {"same": n + "_stand"}; P[n + "_free"] = {**P[n + "_stand"], "hold": {"ball": PIN}}; G[n + "_free"] = {"same": n + "_stand"}
    for k, foot, toe, heel in (("rise", -10, 14, .05), ("up", -26, 32, .095)):
        key(f"{n}_{k}", {**P[old + "_stand"]["angles"], "root": {"flexion": 2}, "foot": {"dorsiflexion": foot}, "toes": {"extension": toe}}, {"ball": PIN}, free={**ARMS, **LEGS3B, "shin": ["flexion"], "toes": ["extension"], "root": ["flexion"]}, like=[n + "_stand", ["ball_r", "ball_l"]], even=True, soles=30, palms=20, within={"root": 4, "shin": 3, "thigh": 12, "forearm": 4}, faces={**IN, "toes_r": UP, "toes_l": UP}, points=side("heel", .145, heel, None), bone={**line(1), **HANGS}, com=[None, .145], weigh=5)
    down = [(0, "first"), (.3, "stand"), (.5, "12", 1), (.75, "25", 1), (1.05, "50", 1), (1.55, "85", 1), (2.2, "low"), (2.7, "low"), (3.25, "85", 1), (3.7, "50", 1), (4.0, "25", 1), (4.25, "12", 1), (4.55, "stand")]
    run(n, down + [(4.75, "free"), (5.1, "rise", 1), (5.5, "up"), (6.5, "up"), (7.0, "rise", 1), (7.5, "free")], 2.45, nopin=True)

    # ---- sissy squat: on the balls of the feet, the arms rising in front; the knees go far forward while thighs and trunk lean back in one line
    n = "sissy_squat"
    for k, lean, knee, ankle, toe, heel, fwd in (("stand", 0, 4, 2, 0, 0, 2), ("q1", -11, 36, 12, 12, .035, 30), ("half", -21, 68, 16, 34, .08, 55), ("q3", -30, 94, 14, 50, .115, 74), ("low", -39, 114, 12, 62, .14, 86)):
        up = k != "stand"; a, b = radians(lean), radians(fwd)
        key(f"{n}_{k}", {**FLAT, "root": {"flexion": lean}, "neck": {"flexion": -lean / 5}, "thigh": {"flexion": 2, "abduction": 1, "rotation": 4}, "shin": {"flexion": knee}, "foot": {"dorsiflexion": ankle}, "toes": {"extension": toe}, **arm(fwd + lean, 6, 0, 6, -85 - fwd / 3)}, {"ball": PIN} if up else FEET,
            free={**ARMS, **LEGS3B, "root": ["flexion"], **({"toes": ["extension"]} if up else {})}, even=True, soles=40, palms=15, within={"root": 5, "shin": 20, "thigh": 8, "forearm": 5, "foot": 25, "toes": 20}, com=[None, .149 if up else .07], weigh=6,
            faces={"palm_face": [1, -fwd / 100, 0], "palm_face_l": [-1, -fwd / 100, 0], **({"toes_r": UP, "toes_l": UP} if up else SOLES)}, points={**side("ball", .105, 0, .137), **side("heel", .09, heel, None if up else 0)}, bone={"spine_01>neck_01": [0, cos(a), sin(a)], **both("thigh", "shin", [.03, -cos(a), -sin(a)]), **both("upper_arm", "hand", [.14, -cos(b), sin(b)])})
    again(n + "_go", n + "_stand", {"ball": PIN})
    run(n, [(0, "stand"), (.3, "go"), (.85, "q1", 1), (1.35, "half", 1), (1.9, "q3", 1), (2.5, "low"), (3.0, "low"), (3.6, "q3", 1), (4.1, "half", 1), (4.6, "q1", 1), (5.2, "go")], 2.75, nopin=True)

    # ---- tibialis raise: hips and back against a wall, the heels 30 cm in front of it; only the forefeet lift
    n = "wall_tibialis_raise"; WALL = -.026; HEEL = WALL + .30; PLACES["hip"] = {"joint": "pelvis", "at": [-.0873, -.0435, .0419]}; HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}
    SETUPS["b18bod_wall"] = {"props": [box("wall", [0, .95, WALL - .03], [1.10, 1.90, .06], .005, "wood")]}
    for k, foot, toe in (("low", -15, 0), ("half", 1, 10), ("top", 16, 20)):
        key(f"{n}_{k}", {**FLAT, "root": {"flexion": 0}, "thigh": {"flexion": 15, "abduction": 1, "rotation": 4}, "shin": {"flexion": 3}, "foot": {"dorsiflexion": foot}, "toes": {"extension": toe}, **ATSIDE}, FEET if k == "low" else {"heel": fl}, "b18bod_wall", free={**ARMS, "thigh": LEGS3B["thigh"], "shin": ["flexion"], "foot": ["dorsiflexion", "inversion"] if k == "low" else ["inversion"]}, even=True, soles=40, palms=15, within={"forearm": 5, "shin": 3}, spots=HIPS, faces={**IN, **(SOLES if k == "low" else {})}, bone=HANGS,
            points={**side("heel", .09, {"low": 0, "half": .0, "top": .001}[k], HEEL), **side("ball", .105, 0 if k == "low" else None, None), **side("hip", None, None, .079)})
    again(n + "_go", n + "_low", {"heel": fl})
    run(n, [(0, "low"), (.3, "go"), (.75, "half", 1), (1.2, "top"), (2.2, "top"), (3.2, "half", 1), (4.2, "go")], 1.7, "b18bod_wall", nopin=True)

    # ---- step-down: on the right foot at the front edge of a box, the hands on the hips; the right knee bends until the left heel touches the floor in front
    n = "single_leg_step_down"; H = .16; EDGE = .215; on = {"prop": "box"}; PLACES["over_foot_r"] = {"joint": "foot_r", "at": [0, .40, 0]}
    SETUPS["b18bod_box"] = {"props": [box("box", [.104, H / 2, EDGE - .19 + .068], [.56, H, .38], .01, "wood")]}; PLACES["b18bod_ahead_r"] = {"joint": "foot_r", "at": [.005, -.085, round(EDGE - .024, 4)]}; STANDS = {"heel_r": on, "ball_r": on, "over_foot_r": PIN, "b18bod_ahead_r": {"prop": "box", "face": "front"}}
    CREST = {"crest_r": ["pelvis", [-.141, .075, .03]], "crest_l": ["pelvis", [.141, .075, .03]]}; AKIMBO = {"upper_arm": {"flexion": -20, "abduction": 42, "rotation": -20}, "forearm": {"flexion": 85}, "radius": {"supination": -90}, "hand": {"flexion": -40}}
    for k, lean, knee, ankle, hip, z, left, y in (("top", 2, 8, 4, None, .30, 20, None), ("q1", 7, 32, 14, .955, .315, 24, .17), ("half", 12, 52, 22, .90, .32, 28, .085), ("low", 17, 72, 29, None, .315, 32, .001)):
        key(f"{n}_{k}", S({**FLAT, **AKIMBO, "root": {"flexion": lean}, "neck": {"flexion": -lean / 3}, "thigh_r": {"flexion": lean + knee - ankle, "abduction": -3, "rotation": 4}, "shin_r": {"flexion": knee}, "foot_r": {"dorsiflexion": ankle}, "thigh_l": {"flexion": left, "abduction": 0, "rotation": 4}, "shin_l": {"flexion": 5}, "foot_l": {"dorsiflexion": 4}}), STANDS, "b18bod_box",
            free={**ARMS, **one(LEGS3B, "r"), "thigh_l": LEGS3B["thigh"], "root": ["flexion", "side_bend"]}, soles=80, palms=12, within={"root": 6, "thigh_r": 25, "shin_r": 30 if k != "top" else 5, "foot_r": 20, "thigh_l": 20, "forearm": 30, "hand": 30}, spots={**CREST, **HIPMID}, meet={"flat_palm_r>crest_r": [0, 0, 0], "flat_palm_l>crest_l": [0, 0, 0]}, faces={"sole_r": UP, "palm_face": [1, -.2, 0], "palm_face_l": [-1, -.2, 0]},
            points={"heel_r": [-.09, H, 0], "ball_r": [-.105, H, .137], "knee_r": [-.105, None, None], **({"heel_l": [.095, y, z]} if y is not None else {}), **({"hipmid": [None, hip, None]} if hip else {})}, bone={**line(lean), **both("upper_arm", "forearm", [.72, -.62, -.30])}, com=[-.098, .075], weigh=4)
    again(n + "_go", n + "_top", STANDS)
    run(n, [(0, "top"), (.3, "go"), (.9, "q1", 1), (1.4, "half", 1), (2.0, "low"), (2.25, "low"), (2.8, "half", 1), (3.3, "q1", 1), (3.9, "go")], 2.1, "b18bod_box", nopin=True)

    # ======== kneeling
    # ---- hip flexor stretch: the right knee under the right hip, the left foot in front, both hands on the left thigh; the hips move forward over the front foot, the trunk stays upright
    n = "kneeling_hip_flexor_stretch"; DOWNED = {"heel_l": fl, "ball_l": fl, "b18bod_kneecap_r": fl}; KEPT = {**DOWNED, "b18bod_over_l": PIN, "b18bod_shin_r": PIN}; PLACES["b18bod_over_l"] = {"joint": "foot_l", "at": [0, .40, 0]}; PLACES["b18bod_shin_r"] = {"joint": "shin_r", "at": [0, 0, 0]}; PLACES["b18bod_kneecap_r"] = {"joint": "shin_r", "at": [0, -.003, .047]}; ONTHIGH = {"lap_r": ["thigh_l", [-.03, -.19, .082]], "lap_l": ["thigh_l", [.03, -.31, .072]]}
    for k, hips, th, high in (("low", -.43, 2, None), ("mid", -.36, -8, None), ("top", -.30, -17, None)):
        u = (hips + .43) / .145
        key(f"{n}_{k}", S({**FLAT, "root": {"flexion": -2}, "spine": {"flexion": -.5 * u}, "thigh_l": {"flexion": 90 + 6 * u, "abduction": 2, "rotation": 2}, "shin_l": {"flexion": 90 + 20 * u}, "foot_l": {"dorsiflexion": 20 * u}, "thigh_r": {"flexion": th, "abduction": 0}, "shin_r": {"flexion": 92 - 18 * u}, "foot_r": {"dorsiflexion": -55}, "toes_r": {"extension": -36}, **one(arm(28, -6, -50, 45, -120, 0, -20), "r"), **one(arm(42, 4, -20, 30, -130, 0, -20), "l")}), DOWNED if k == "low" else KEPT,
            free={**ARMS, "root": ["flexion"], **one(LEGS3B, "l"), "thigh_r": LEGS3B["thigh"], "shin_r": ["flexion"], "foot_r": ["dorsiflexion"], "scapula": ["protraction"]}, soles=80, palms=6, within={"root": 3, "forearm": 30, "hand": 45, "scapula": 12, "thigh_r": 12, "thigh_l": 20, "shin": 30}, spots={**HIPMID, **ONTHIGH, "kneecap": ["shin_r", [0, -.003, .047]]}, meet={"flat_palm_r>lap_r": [0, 0, 0], "flat_palm_l>lap_l": [0, 0, 0]},
            faces={"sole_l": UP, "palm_face": [.3, -1, .1], "palm_face_l": [0, -1, 0]}, points={"heel_l": [.095, 0, 0], "ball_l": [.108, 0, .137], "kneecap": [-.09, 0, -.43], "instep_r": [-.095, .03, None], "hipmid": [0, None, hips]}, bone={**line(0), "upper_arm_r>forearm_r": [-.10, -.9, .4], "upper_arm_l>forearm_l": [.3, -.9, .5], "hand_r>middle_01_r": [.5, -.1, .85], "hand_l>middle_01_l": [-.2, -.1, 1]})
    again(n + "_go", n + "_low", KEPT)
    run(n, [(0, "low"), (.5, "go"), (1.3, "mid", 1), (2.1, "top"), (5.1, "top"), (5.9, "mid", 1), (6.7, "go")], 3.6, nopin=True)

    # ======== upside down
    # ---- handstand push-up: the back towards a wall and the heels on it; the elbows bend until the top of the head is just above the floor in front of the hands
    n = "handstand_push_up"; WZ = .30; SETUPS["b18bod_high_wall"] = {"props": [box("wall", [0, 1.10, WZ + .03], [1.10, 2.20, .06], .005, "wood")]}
    SPOT = {"top_head": ["head", [0, .17, .01]], "heelback_r": ["foot_r", [.0053, -.0426, -.0495]], "heelback_l": ["foot_l", [-.0053, -.0426, -.0495]]}
    PLACES.update({f"b18bod_{k}": {"joint": SPOT[k][0], "at": SPOT[k][1]} for k in ("heelback_r", "heelback_l")}); LEANS = {f"b18bod_heelback_{x}": {"prop": "wall", "face": "back"} for x in "rl"}; AIRH = {f"b17bar_hub_{x}": PIN for x in "rl"}
    for k, root, f, ab, bend, hand, ua, head in (("top", -173, 176, 6, 2, -84, None, None), ("q1", -174, 150, 14, 38, -84, [.45, -.85, -.35], None), ("half", -175, 125, 20, 68, -84, [.55, -.6, -.6], None), ("low", -175, 100, 26, 98, -84, [.6, -.2, -.8], (.018, .115))):
        key(f"{n}_{k}", {**FLAT, "root": {"flexion": root}, "neck": {"flexion": -4}, "upper_arm": {"flexion": f, "abduction": ab, "rotation": -30}, "forearm": {"flexion": bend}, "radius": {"supination": -130}, "hand": {"flexion": hand}, "thigh": {"flexion": 0, "abduction": -2, "rotation": -4}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -20}}, {"flat_palm": fl, **LEANS, **({} if k == "top" else AIRH)}, "b18bod_high_wall",
            free={**ARMS, "root": ["flexion"]}, even=True, margin=5, bones=15, palms=25, within={"root": 10, "forearm": 4 if k == "top" else 40}, spots=SPOT, faces=palms(DOWN), points={**side("flat_palm", .22, .005, 0), **side("heelback", None, None, WZ - .003), **({"top_head": [0, *head]} if head else {})}, bone={**both("hand", "middle_01", [.07, .06, 1]), **(both("forearm", "hand", [-.05, -1, 0]) if k != "low" else {}), **(both("upper_arm", "forearm", ua) if ua else {})})
    again(n + "_go", n + "_top", {"flat_palm": fl, **LEANS, **AIRH})
    run(n, [(0, "top"), (.4, "go"), (1.0, "q1", 1), (1.5, "half", 1), (2.2, "low"), (2.45, "low"), (3.0, "half", 1), (3.4, "q1", 1), (4.0, "go")], 2.3, "b18bod_high_wall", nopin=True)

    # ======== sitting
    # ---- cow face: the right knee on the left one, a foot beside each hip; the left arm goes up and bends behind the head, the right one goes out, down and behind the back, and the hands come close together between the shoulder blades
    n = "cow_face_pose"; BLOCK = .155; on = {"prop": "block"}; SAT = {"seat": on}
    SETUPS["b18bod_block"] = {"props": [box("block", [0, BLOCK / 2, .09], [.25, BLOCK, .22], .01, "wood")]}
    FOLDED = {"thigh_l": {"flexion": 93.8, "abduction": -13, "rotation": 60}, "shin_l": {"flexion": 126.2, "rotation": -9.2}, "foot_l": {"dorsiflexion": -59.6, "inversion": 34.8}, "thigh_r": {"flexion": 112.7, "abduction": -8, "rotation": 58}, "shin_r": {"flexion": 120, "rotation": -24.6}, "foot_r": {"dorsiflexion": -4.8, "inversion": 9}}  # the legs are the same in every pose
    LIMBS = {"on_r": ["thigh_r", [-.02, -.25, .085]], "on_l": ["shin_r", [0, -.10, .05]], "low_hand": ["spine_05", [-.01, .01, -.160]], "high_hand": ["spine_05", [.02, .20, -.185]]}
    def cow(k, root, bow, right, left, hold=SAT, nod=0, meet={}, bone={}, faces={}, within={}, **more):
        key(f"{n}_{k}", S({**FLAT, "root": {"flexion": root}, **back(bow), **NOD(nod), **FOLDED, **one(right, "r"), **one(left, "l")}), hold, "b18bod_block", free={**ARMS, "scapula": ["protraction", "elevation"]}, palms=12, bones=20, within={"scapula": 12, **within}, spots={**HIPS, **LIMBS}, meet=meet, bone=bone, faces=faces,
            points={**side("hip", .0873, BLOCK + .077, 0)}, **more)
    cow("low", 2, 6, arm(20, 18, -10, 50, -110), arm(30, 8, -10, 40, -110), SAT, 2, {"flat_palm_r>on_r": [0, .01, 0], "flat_palm_l>on_l": [0, .01, 0]}, faces=palms([0, -1, -.3]))
    cow("tall", 2, 3, arm(0, 50, -40, 8, -140), arm(120, 20, 0, 12, -85), bone={"upper_arm_r>hand_r": [-.9, -.7, .1], "upper_arm_l>hand_l": [.3, .6, .8]}, faces={"palm_face": [0, 0, -1], "palm_face_l": [-1, 0, 0]})
    cow("up", 2, 2, arm(-25, 30, -70, 50, -140), arm(174, 6, 0, 20, -60), bone={"upper_arm_r>forearm_r": [-.7, -.8, -.3], "forearm_r>hand_r": [.3, -.5, -.8], "upper_arm_l>forearm_l": [.15, 1, 0], "forearm_l>hand_l": [0, 1, -.3]}, faces={"palm_face_l": [-.3, 0, 1]}, within={"forearm": 20}, margin=5)
    cow("mid", 2, 2, arm(-27, 24, -84, 72, -140), arm(177, 6, 0, 66, -50), bone={"upper_arm_r>forearm_r": [-.6, -.8, -.4], "upper_arm_l>forearm_l": [.15, 1, 0], "forearm_l>hand_l": [-.15, .4, -.9]}, faces={"palm_face_l": [-.15, 0, 1]}, nod=2, within={"forearm": 20}, margin=5)
    cow("bent", 2, 2, arm(-35, 20, -95, 95, -140), arm(178, 6, 0, 110, -40), bone={"upper_arm_r>forearm_r": [-.5, -.8, -.45], "forearm_r>hand_r": [.9, .2, -.3], "upper_arm_l>forearm_l": [.15, 1, -.05], "forearm_l>hand_l": [-.3, -.4, -.9]}, faces={"palm_face": [0, 0, -1], "palm_face_l": [0, 0, 1]}, nod=3, within={"forearm": 20}, margin=5)
    cow("top", 2, 1, arm(-35, 15, -100, 125, -150), arm(178, 6, 0, 146, -40), meet={"flat_palm_r>low_hand": [0, 0, 0], "flat_palm_l>high_hand": [0, 0, 0]}, bone={"upper_arm_r>forearm_r": [-.4, -.85, -.35], "upper_arm_l>forearm_l": [.15, 1, -.12], "hand_r>middle_01_r": [.1, 1, 0], "hand_l>middle_01_l": [-.1, -1, .1]}, faces={"palm_face": [0, 0, -1], "palm_face_l": [0, 0, 1]}, nod=2, within={"forearm": 30}, trunk=1, clear=14, margin=5)
    again(n + "_go", n + "_low", SAT)
    run(n, [(0, "low"), (.5, "go"), (1.3, "tall", 1), (2.1, "up", 1), (2.55, "mid", 1), (3.0, "bent", 1), (3.8, "top"), (6.8, "top"), (7.6, "bent", 1), (8.05, "mid", 1), (8.5, "up", 1), (9.3, "tall", 1), (10.1, "go")], 5.3, "b18bod_block", nopin=True)
