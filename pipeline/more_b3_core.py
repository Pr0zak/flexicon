"""Bodyweight core and leg work: toe touchers, alternate heel touches, frog pump, Russian twist, Copenhagen plank, pistol squat."""
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, bench = (L[k] for k in ("pose", "clip", "bench"))
    FLAT, FEET, ARMS, UP, fl, PALMS, NOD, S, LEGS3B, LOW, back = (L[k] for k in ("FLAT", "FEET", "ARMS", "UP", "fl", "PALMS", "NOD", "S", "LEGS3B", "LOW", "back"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    curl = lambda *v: {f"spine_0{i + 1}": {"flexion": f} for i, f in enumerate(v)}  # bend of each part of the spine, from the pelvis up
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    SOLES = {"sole_r": UP, "sole_l": UP}; PIN = {"pin": True}; HIPMID = {"hipmid": ["pelvis", [0, 0, 0]]}
    HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}

    # ---- toe touchers: on the back, the legs straight up; head, shoulders and upper back come up and the hands reach for the toes
    def toes(n, root, spine, nod, reach):
        k = "toe_toucher_" + n
        pose(k, None, {**FLAT, "root": {"flexion": root}, **curl(*spine), **NOD(nod), "upper_arm": {"flexion": 90, "abduction": 0}, "forearm": {"flexion": 2}, "radius": {"supination": -90}, "thigh": {"flexion": 180 + root, "abduction": -2}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": -25}}, hold=LOW)
        G[k] = {"free": {**ARMS, "scapula": ["protraction"]}, "spread": .05, "even": True, "bones": 50, "palms": 15, "within": {"forearm": 3, "scapula": 15 if n == "top" else 3}, "bone": two("upper_arm", "hand", *reach), "faces": {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}}
    toes("low", -90, (0, 0, 0, 0, 0), 1, (-.03, 1, .0)); toes("q1", -97, (5, 2, 0, 7, 8), 7, (-.05, 1, .22)); toes("mid", -102, (10, 6, 3, 12, 12), 8, (-.06, 1, .45)); toes("top", -106, (13, 8, 6, 15, 15), 9, (-.08, 1, .68))
    n = "toe_toucher_"; clip("toe_toucher", [(0, n + "low"), (.3, n + "low"), (.7, n + "q1", 1), (1.1, n + "mid", 1), (1.6, n + "top"), (2.1, n + "top"), (2.6, n + "mid", 1), (3.1, n + "q1", 1), (3.7, n + "low")], 1.85, loop=True)

    # ---- alternate heel touches: shoulders off the floor all the time, the trunk bends sideways until the hand is on the heel of the same side
    HEELSIDE = {f"heelside_{x}": [f"foot_{x}", [m * .036, -.014, -.020]] for x, m in (("r", -1), ("l", 1))}
    def heels(n, bend, arm_r, arm_l):  # bend to the right, 0 to 1
        k = "heel_touches_" + n
        pose(k, None, S({**FLAT, "root": {"flexion": -101}, **{j: {**v, "side_bend": -b * bend} for (j, v), b in zip(curl(9, 4, 3, 14, 14).items(), (3, 7, 10, 10, 8))}, **NOD(7), "upper_arm_r": {"flexion": 8, "abduction": 10}, "upper_arm_l": {"flexion": 8, "abduction": 10}, "forearm": {"flexion": 4}, "radius": {"supination": -90},
             "thigh": {"flexion": 57, "abduction": 12}, "shin": {"flexion": 102}, "foot": {"dorsiflexion": -32}}), hold={**LOW, **FEET})
        G[k] = {"free": {**ARMS, **LEGS3B}, "spread": .05, "soles": 30, "palms": 8, "bones": 40, "within": {"forearm": 4, "hand": 15}, "spots": {**HEELSIDE, **HIPMID, "rump": ["pelvis", [-.0593, -.0258, -.0587]]}, "faces": {**SOLES, "palm_face": [1, -.2, 0], "palm_face_l": [-1, -.2, 0]},
                "points": {"hipmid": [0, None, 0], "rump": [None, .001, None], **side("heel", .21, .001, .385), **side("ball", .24, 0, None), **side("knee", .20, None, None)}, "bone": {}}
        for x, v in (("r", arm_r), ("l", arm_l)):
            if v is None: G[k]["meet"] = {f"fingertip_{x}>heelside_{x}": [-.004, 0, 0]}
            else: G[k]["bone"][f"upper_arm_{x}>hand_{x}"] = v
    heels("mid", 0, [-.20, -.17, 1], [.20, -.17, 1]); heels("r_half", .5, [-.14, -.17, 1], [.38, -.15, 1]); heels("r", 1, None, [.64, -.16, 1])
    n = "heel_touches_"
    for a in ("half", ""): r, l = n + ("r_" + a).strip("_"), n + ("l_" + a).strip("_"); P[l] = {**P[r], "angles": {flip(k): ({**v, "side_bend": -v["side_bend"]} if "side_bend" in v else v) for k, v in P[r]["angles"].items()}}; G[l] = {"mirror": r}
    clip("heel_touches", [(0, n + "mid"), (.1, n + "mid"), (.5, n + "r_half", 1), (.95, n + "r"), (1.15, n + "r"), (1.6, n + "r_half", 1), (2.0, n + "mid", 1), (2.4, n + "l_half", 1), (2.85, n + "l"), (3.05, n + "l"), (3.5, n + "l_half", 1), (3.9, n + "mid")], 1.05, loop=True)

    # ---- frog pump: the soles together and the knees out; the hips rise until they are straight
    NAPE = {"nape": ["spine_05", [0, .08, -.09]]}; EDGE = {"foot_edge": fl}
    FEET_AT = {**side("ball", .016, .034, None), **side("heel", .012, None, None), **side("foot_edge", None, .014, .325)}
    def frog(n, root, flex, knee, ankle, hips, nod, high):
        k = "frog_pump_" + n
        pose(k, None, {**FLAT, "root": {"flexion": root}, "spine": {"flexion": 1}, **NOD(nod), "upper_arm": {"flexion": -4 + (root + 90), "abduction": 16, "rotation": -40}, "forearm": {"flexion": 4}, "radius": {"supination": -140},
             "thigh": {"flexion": flex, "abduction": 48, "rotation": 45}, "shin": {"flexion": knee, "rotation": -28}, "foot": {"dorsiflexion": ankle, "inversion": 0}}, hold={"upper_back": fl, **EDGE})
        G[k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "spread": .03, "even": True, "palms": 20, "soles": 12, "floor": .5, "sink": 5, "within": {"root": 9, "forearm": 12, "foot": 32}, "spots": {**HIPMID, **NAPE}, "faces": {**PALMS, **({"sole_r": [-1, .36, 0], "sole_l": [1, .36, 0]} if n == "low" else {})}, **({} if n == "low" else {"like": ["frog_pump_low", [*FEET_AT]]}),
                "points": {**side("knee", None, high, None), "hipmid": [None, hips, None], "nape": [0, None, -.40], **(FEET_AT if n == "low" else {}), **side("flat_palm", .32, .006, None)}}
    frog("low", -93, 40, 152, 8, .088, 3, .28); frog("mid", -106, 14, 142, 0, .160, 9, .30); frog("top", -113, -6, 132, -8, .222, 13, .32)
    for n in ("mid", "top"): P["frog_pump_" + n]["hold"] = {"upper_back": fl, "foot_edge": PIN}
    P["frog_pump_go"] = {**P["frog_pump_low"], "hold": {"upper_back": fl, "foot_edge": PIN}}; G["frog_pump_go"] = {"same": "frog_pump_low"}
    n = "frog_pump_"; clip("frog_pump", [(0, n + "low"), (.2, n + "go"), (.75, n + "mid", 1), (1.3, n + "top"), (1.9, n + "top"), (2.5, n + "mid", 1), (3.1, n + "go")], 1.6, loop=True)

    # ---- Russian twist without a weight: leaning back, feet on the floor, the hands together; the trunk turns to one side and the other
    SHARE = {"spine_01": 2.5, "spine_02": 3.5, "spine_03": 5.5, "spine_04": 16, "spine_05": 12.5}  # a full turn to one side, over the vertebrae
    PLACES["hip"] = {"joint": "pelvis", "at": [-.0873, -.0435, .0419]}
    def twist(n, turn, at):
        k = "russian_twist_" + n; c, s = cos(turn * .9), sin(turn * .9)
        pose(k, None, {**FLAT, "root": {"flexion": -38}, **{j: {"flexion": 2, "rotation": v * turn} for j, v in SHARE.items()}, "neck_01": {"flexion": 5, "rotation": 6 * turn}, "neck_02": {"flexion": 5, "rotation": 8 * turn}, "head": {"flexion": 4, "rotation": 8 * turn},
             "thigh": {"flexion": 110, "abduction": 1}, "shin": {"flexion": 108}, "foot": {"dorsiflexion": -18}, "upper_arm": {"flexion": 30, "abduction": 10 if turn == 0 else 0, "rotation": 20}, "forearm": {"flexion": 85}, "radius": {"supination": -80}}, hold={"hip": PIN, "heel": PIN, "ball": PIN})
        G[k] = {"free": {**ARMS, **LEGS3B, "scapula": ["protraction"]}, "spread": .03, "palms": 20, "bones": 20 if turn == 0 else 4, "soles": 40, "trunk": 1, "clear": 8, "limits": .5, "within": {"scapula": 16, "thigh": 20, "shin": 20}, "spots": HIPS,
                "points": {**side("hip", .0873, .089, 0), **side("heel", .10, 0, .44), **side("ball", .125, 0, None), **side("knee", .10, None, None), "flat_palm_r": [at[0] - .003 * c, at[1], at[2] + .003 * s], "flat_palm_l": [at[0] + .003 * c, at[1], at[2] - .003 * s]},
                "faces": {**SOLES, "palm_face": [c, 0, -s], "palm_face_l": [-c, 0, s]}, "bone": {f"hand_{x}>middle_01_{x}": [s, .7, c] for x in "rl"}}
    twist("mid", 0, [0, .50, .08]); twist("r_half", -.55, [-.19, .42, .09]); twist("r", -1, [-.285, .32, .05])
    n = "russian_twist_"
    for a in ("half", ""): r, l = n + ("r_" + a).strip("_"), n + ("l_" + a).strip("_"); P[l] = {**P[r], "angles": {k: ({**v, "rotation": -v["rotation"]} if k[:5] in ("spine", "neck_", "head") else v) for k, v in P[r]["angles"].items()}}; G[l] = {"mirror": r}
    P[n + "start"] = {**P[n + "mid"], "hold": {"seat": fl, **FEET}}; G[n + "start"] = {"same": n + "mid"}
    clip("russian_twist", [(0, n + "start"), (.1, n + "mid"), (.6, n + "r_half", 1), (1.1, n + "r"), (1.3, n + "r"), (1.8, n + "r_half", 1), (2.25, n + "mid", 1), (2.7, n + "l_half", 1), (3.2, n + "l"), (3.4, n + "l"), (3.9, n + "l_half", 1), (4.4, n + "mid")], 1.2, loop=True, nopin=True)

    # ---- Copenhagen plank: on the left forearm, the inner side of the right foot on a bench; the hips come up from the floor into one line
    # the feet end of the body is over the origin, the pelvis AHEAD of it
    TOP = .42; AT = -.025; AHEAD = .845; PLACES["b3core_arm_l"] = {"region": ["forearm_l"]}; PLACES["b3core_inner_r"] = {"joint": "shin_r", "at": [.030, -.385, -.008], "facing": [1, 0, 0], "region": ["shin_r", "foot_r"], "within": .06}
    SETUPS["b3core_bench"] = {"props": [{"id": "pad", "kind": "box", "at": [AT - .10, TOP - .035, .06], "size": [.28, .07, 1.16], "finish": "rubber", "edge": .02}] + [
        {"id": f"{k}_{i}", "kind": "box", "at": [AT - .10, h, .06 + z], "size": size, "finish": "steel", "edge": .005} for i, z in (("a", .46), ("b", -.46)) for k, h, size in (("leg", (TOP - .07) / 2, [.05, TOP - .07, .05]), ("foot", .02, [.34, .04, .06]))]}
    SPOTS = {**HIPMID, "elbow_l": ["forearm_l", [0, 0, 0]], "inner_r": ["shin_r", [.030, -.385, -.008]]}
    def copen(n, tilt, bend, hips, right, left, leg, neck=0):
        k = "copenhagen_plank_" + n; first = n == "low"
        pose(k, None, {**FLAT, "root": {"side_bend": tilt}, **{f"spine_0{i + 1}": {"side_bend": -v * bend} for i, v in enumerate((.1, .2, .25, .25, .2))}, "neck": {"side_bend": neck}, "thigh_r": {"flexion": 2, "abduction": right}, "thigh_l": {"flexion": 2, "abduction": left}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -5},
             "upper_arm_l": {"flexion": 0, "abduction": 80}, "forearm_l": {"flexion": 90}, "radius_l": {"supination": -80}, "upper_arm_r": {"flexion": 2, "abduction": 8 if first else 1}, "forearm_r": {"flexion": 8}, "radius_r": {"supination": -85}}, setup="b3core_bench", hold={"b3core_arm_l": fl, "b3core_inner_r": {"prop": "pad"} if first else PIN})
        G[k] = {"free": {**one({"upper_arm": ARMS["upper_arm"], "forearm": ["flexion"], "radius": ["supination"]}, "l"), "root": ["side_bend"], "spine": ["side_bend"], "thigh": ["flexion", "abduction"], "scapula_l": ["elevation"]}, "spread": .05, "palms": 10, "bones": 40, "limits": .5, "spots": SPOTS, "within": {"root": 12, "spine_01": 2, "spine_02": 3, "spine_03": 4, "spine_04": 4, "spine_05": 3, "scapula_l": 8, "thigh": 14},
                "faces": {"palm_face_l": [-1, 0, 0]}, "bone": {"forearm_l>hand_l": [0, 0, 1], "thigh_l>foot_l": leg},
                **({"points": {"hipmid": [AHEAD, hips, .037], "elbow_l": [AHEAD + .47, .034, None], "inner_r": [AT, TOP + .008, None]}} if first else {"like": ["copenhagen_plank_low", ["elbow_l", "inner_r"]], "points": {"hipmid": [None, hips, .037]}})}
    copen("low", 76, 34, .196, 20, -8, [-1, -.012, 0]); copen("mid", 81, 16, .31, 6, 0, [-1, -.085, 0]); copen("top", 85, 0, .435, -4, 4, [-1, -.15, 0])
    P["copenhagen_plank_go"] = {**P["copenhagen_plank_low"], "hold": {"b3core_arm_l": fl, "b3core_inner_r": PIN}}; G["copenhagen_plank_go"] = {"same": "copenhagen_plank_low"}
    n = "copenhagen_plank_"; clip("copenhagen_plank", [(0, n + "low"), (.4, n + "go"), (1.1, n + "mid", 1), (1.9, n + "top"), (4.3, n + "top"), (5.1, n + "mid", 1), (5.9, n + "go")], 3, loop=True, setup="b3core_bench")

    # ---- pistol squat: on the right foot, the left leg straight in front, the arms forward; the hips sink until thigh and calf meet
    ONE = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    for n, lean, bow, knee, ankle, hip, left in (("top", -4, 2, 6, 2, .87, .30), ("q1", 8, 4, 45, 18, .80, .24), ("half", 20, 7, 88, 29, .62, .14), ("q3", 17, 25, 118, 34, .44, .06), ("low", 13, 36, 138, 35, .378, .05)):
        k = "pistol_squat_" + n
        pose(k, None, {**FLAT, "root": {"flexion": lean}, **back(bow), "neck": {"flexion": -(lean + bow) / 4}, "thigh_r": {"flexion": lean + knee - ankle, "abduction": -4, "rotation": 4}, "shin_r": {"flexion": knee}, "foot_r": {"dorsiflexion": ankle}, "thigh_l": {"flexion": 88 + lean - left * 57, "abduction": -2}, "shin_l": {"flexion": 3}, "foot_l": {"dorsiflexion": 0},
             "upper_arm": {"flexion": 90, "abduction": 2}, "forearm": {"flexion": 4}, "radius": {"supination": -140}}, hold={"heel_r": fl, "ball_r": fl})
        G[k] = {"free": {**ARMS, **one(ONE, "r"), "thigh_l": ["flexion", "abduction", "rotation"], "root": ["flexion", "side_bend", "rotation"]}, "spread": .04, "soles": 60, "bones": 50, "palms": 15, "within": {"root": 9, "forearm": 4, "thigh_r": 20, "shin_r": 20, "foot_r": 14, "thigh_l": 35}, "spots": {"hips": ["thigh_r", [0, 0, 0]]},
                "points": {"heel_r": [-.09, 0, 0], "ball_r": [-.11, 0, .138], "knee_r": [-.115, None, None], "hips": [-.150, hip, None]}, "faces": {"sole_r": UP, **PALMS}, "bone": {**two("upper_arm", "hand", .05, -.02, 1), "thigh_l>shin_l": [.02, -left, 1]}, "com": [-.100, {"q3": .08, "low": .068}.get(n, .092)], "weigh": 3}
    n = "pistol_squat_"; clip("pistol_squat", [(0, n + "top"), (.3, n + "top"), (.9, n + "q1", 1), (1.45, n + "half", 1), (1.95, n + "q3", 1), (2.5, n + "low"), (2.8, n + "low"), (3.3, n + "q3", 1), (3.75, n + "half", 1), (4.25, n + "q1", 1), (4.9, n + "top")], 2.65, loop=True)
