"""Bodyweight work: cross-body crunch, donkey calf raise, squat thrust, push-up to side plank, single-arm push-up, Hindu push-up."""
import copy, importlib
from math import cos, radians, sin

def add(L):
    P, C, G, SETUPS = (L[k] for k in ("P", "C", "G", "SETUPS"))
    pose, clip = L["pose"], L["clip"]
    FLAT, FEET, ARMS, UP, fl, PALMS, NOD, S, LEGS3B, LOW = (L[k] for k in ("FLAT", "FEET", "ARMS", "UP", "fl", "PALMS", "NOD", "S", "LEGS3B", "LOW"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}
    spine = lambda f, r=(0,) * 5: {f"spine_0{i + 1}": {"flexion": a, "rotation": b} for i, (a, b) in enumerate(zip(f, r))}  # from the pelvis up
    ahead = lambda deg, *xs: {f"hand_{x}>middle_01_{x}": [(-1 if x == "r" else 1) * sin(radians(deg)), .06, cos(radians(deg))] for x in xs or "rl"}  # the same in every key: the hands do not turn on the floor
    PIN = {"pin": True}; ARM = {**ARMS, "hand": ["flexion", "deviation"]}; TOES = {"toes_r": UP, "toes_l": UP}
    CHEST = {"chest": ["spine_05", [0, -.108, .172]]}; MIDDLE = {"middle": ["pelvis", [0, 0, 0]]}

    # ---- cross-body crunch: from the crunch's start the trunk curls up and turns left while the left knee comes up; right elbow towards left knee, over the navel
    i = "cross_body_crunch"; first = i + "_low"; RFOOT = ["heel_r", "ball_r", "knee_r"]; RUMP = {"rump": ["pelvis", [-.0593, -.0258, -.0587]]}
    HIPS = {"hip_r": ["pelvis", [-.0873, -.0435, .0419]], "hip_l": ["pelvis", [.0873, -.0435, .0419]]}
    for k, (j, o) in HIPS.items(): L["PLACES"]["b11psh_" + k] = {"joint": j, "at": o}
    SEAT = {"b11psh_hip_r": PIN, "b11psh_hip_l": PIN}  # the figure does not roll or slide while the trunk turns
    EARSPOT = {"ear_r": ["head", [-.083, .1305, -.048]], "ear_l": ["head", [.083, .1305, -.048]]}
    def cross(n, root, bend, turn, nod, look, thigh, shin, foot, knee=None, hold=None):
        down = knee is None
        pose(f"{i}_{n}", None, S({**FLAT, "root": {"flexion": root}, **spine(bend, turn), **NOD(nod, look), "upper_arm": {"flexion": 91, "abduction": 50, "rotation": -30}, "forearm": {"flexion": 130}, "radius": {"supination": -60}, "hand": {"flexion": -12},
             "thigh": {"flexion": 48, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 88, "rotation": -20}, "foot": {"dorsiflexion": -42}, **({} if down else {"thigh_l": {"flexion": thigh, "abduction": 0, "rotation": 0}, "shin_l": {"flexion": shin}, "foot_l": {"dorsiflexion": foot}})}), hold=hold, reach=[])
        a, t = radians(root + sum(bend)), radians(sum(turn)); X = (1, 0, 0); A = (0, -sin(a), cos(a)); U = (0, cos(a), sin(a))  # the chest: to its left, to its front, towards the head
        A2 = [cos(t) * p + sin(t) * q for p, q in zip(A, X)]; X2 = [cos(t) * q - sin(t) * p for p, q in zip(A, X)]
        arm = lambda m: [m * .85 * x + .65 * f + .15 * u for x, f, u in zip(X2, A2, U)]
        LEGR = {f"{k}_r": v for k, v in LEGS3B.items()}
        G[f"{i}_{n}"] = {"floor": 1, "sink": 0, "free": {**ARMS, **({} if down else {"root": ["flexion"]}), **(LEGS3B if down else {**LEGR, "thigh_l": ["flexion", "abduction"]})}, "spread": .05, "spots": {**RUMP, **HIPS, **EARSPOT}, "faces": {"sole_r": UP, **({"sole_l": UP} if down else {})}, "soles": 15, "within": {"root": 8, "hand": 20, "upper_arm": 50, "radius": 70, "thigh_l": 50 if down else 12},
            "meet": {"fingertip_r>ear_r": [0, 0, 0], "fingertip_l>ear_l": [0, 0, 0]}, "bone": {"upper_arm_r>forearm_r": arm(-1), "upper_arm_l>forearm_l": arm(1)}, "bones": 20,
            **({"points": {**side("heel", .13, .002, 0), **side("ball", .15, 0, None), **side("knee", .135, None, None), "rump": [None, .001, None], **side("hip", .0873, None, None)}} if n == "low" else {"like": [first, RFOOT + ["hip_r", "hip_l"]], "points": {"knee_l": knee}})}
    ONE = {"heel_r": PIN, "ball_r": PIN}
    cross("low", -96, (5, 2, 0, 0, 0), (0,) * 5, 2, 0, 0, 0, 0, hold={"body": fl, **FEET})
    P[i + "_go"] = {**P[first], "hold": {**SEAT, **ONE}}; G[i + "_go"] = {"same": first}
    cross("off", -97.4, (5, 3, 1, 6, 6), (0, 0, 1, 3, 2), 5, 2, 62, 92, -30, [.12, None, None], {**SEAT, **ONE})
    cross("mid", -99.3, (7, 3, 2, 12, 12), (1, 2, 3, 8, 6), 8, 4, 84, 100, -20, [.09, None, None], {**SEAT, **ONE})
    cross("top", -103, (10, 6, 6, 15, 15), (3, 4, 6, 15, 12), 9, 6, 110, 108, -15, [.05, None, None], {**SEAT, **ONE})
    clip(i, [(0, first), (.3, i + "_go"), (.7, i + "_off", 1), (1.15, i + "_mid", 1), (1.7, i + "_top"), (2.1, i + "_top"), (2.65, i + "_mid", 1), (3.1, i + "_off", 1), (3.6, i + "_go"), (3.8, first)], 1.9, loop=True, nopin=True)

    # ---- donkey calf raise: hinged at the hips with the forearms on a high bench, the balls of the feet on a block
    i = "donkey_calf_raise"; TOP, D = .81, .79; Z = .57 + D; post = lambda k, x, z: {"id": k, "kind": "box", "at": [x, (TOP - .07) / 2, z], "size": [.05, TOP - .07, .05], "finish": "steel", "edge": .005}
    SETUPS[i] = {"props": [{"id": "block", "kind": "box", "at": [0, .05, .254 + D], "size": [.46, .10, .20], "finish": "wood", "edge": .005}, {"id": "pad", "kind": "box", "at": [0, TOP - .035, Z + .15], "size": [.74, .07, .40], "finish": "rubber", "edge": .02},
        post("leg_a", .30, Z + .02), post("leg_b", -.30, Z + .02), post("leg_c", .30, Z + .28), post("leg_d", -.30, Z + .28)]}
    for n, root, foot, toe, heel in (("low", 70, 26, -8, .062), ("mid", 76, -4, 12, .12), ("top", 82, -26, 32, .185)):
        pose(f"{i}_{n}", None, {**FLAT, "root": {"flexion": root}, **spine((3, 3, 3, 3, 3)), "neck": {"flexion": -5}, "upper_arm": {"flexion": root + 10, "abduction": 0, "rotation": -4}, "forearm": {"flexion": 85}, "radius": {"supination": -160}, "hand": {"flexion": -4},
            "thigh": {"flexion": root + 2, "abduction": -1, "rotation": 0}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": foot}, "toes": {"extension": toe}}, **(dict(setup=i, hold={"ball": {"prop": "block"}, "forearm": {"prop": "pad"}}) if n == "low" else dict(hold={"ball": PIN, "forearm": PIN})), reach=[])
        G[f"{i}_{n}"] = {"free": {**ARM, "scapula": ["protraction"], "root": ["flexion"], "thigh": ["flexion", "abduction", "rotation"], "foot": ["dorsiflexion", "inversion"]}, "spread": .05, "palms": 20, "faces": PALMS, "bones": 40, "even": True, "limits": 1, "margin": 3, "spots": MIDDLE, "within": {"root": 8, "thigh": 20, "foot": 12, "scapula": 8, "hand": 15},
            "bone": {**two("forearm", "hand", -.10, .0, 1), **ahead(-5)}, "points": {**side("forearm", .18, TOP + .004, Z), **side("flat_palm", None, TOP + .005, None), "middle": [0, None, D + .03], **side("ball", .085, .10, .16 + D), **side("heel", .05, heel, None)}}
    clip(i, [(0, i + "_low"), (.4, i + "_low"), (1.0, i + "_mid", 1), (1.6, i + "_top"), (2.2, i + "_top"), (3.0, i + "_mid", 1), (3.8, i + "_low")], 1.9, loop=True, setup=i)

    # ---- squat thrust: the burpee without its push-up and without its jump
    for f in ("more_b2_core", "more_b7_core"): importlib.import_module(f).add(L)  # this file is read before them
    i = "squat_thrust"; B = "burpee"
    ren = lambda v: v.replace(B, i, 1) if isinstance(v, str) else [ren(q) for q in v] if isinstance(v, list) else v
    def take(new, old, **kw): P[f"{i}_{new}"] = {**copy.deepcopy(P[f"{B}_{old}"]), **kw}; g = copy.deepcopy(G[f"{B}_{old}"]); G[f"{i}_{new}"] = {k: ren(v) if k in ("like", "same") else v for k, v in g.items()}
    for k in ("stand", "go", "bend", "dip", "sink", "squat", "leave", "plank", "plank_go", "plank_land", "air_0", "air_a", "air_b", "air_c", "in", "end", "rest"): take(k, k)
    for k, x in (("air_0", .36), ("air_a", .2)): G[f"{i}_{k}"]["bone"] = {**G[f"{i}_{k}"].get("bone", {}), **two("foot", "toes", x, -.9, .8)}  # the feet do not turn as they leave the floor and come down
    for k, y in (("air_b", .132), ("air_c", .062)):  # the toes clear the floor
        for x in "rl": G[f"{i}_{k}"]["points"][f"ball_{x}"][1] = y
    G[i + "_air_b"]["points"] |= side("knee", .115, None, None)
    take("up", "leave", hold=P[B + "_go"]["hold"])
    clip(i, [(t, f"{i}_{k}", *w) for t, k, *w in ((0, "stand"), (.3, "go"), (.6, "dip", 1), (.8, "sink", 1), (1.0, "bend", 1), (1.3, "squat"), (1.45, "leave"), (1.52, "air_0", 1), (1.62, "air_a", 1), (1.75, "air_b", 1), (1.87, "air_c", 1), (1.95, "plank_land"), (2.05, "plank"), (2.5, "plank"), (2.6, "plank_go"), (2.68, "air_c", 1), (2.8, "air_b", 1), (2.93, "air_a", 1), (3.03, "air_0", 1), (3.1, "in"), (3.25, "up"), (3.55, "bend", 1), (3.75, "sink", 1), (3.95, "dip", 1), (4.3, "end"), (4.6, "rest"))], 2.25, loop=True, nopin=True)

    # ---- one-handed and turning push-up work: what the two have in common
    LINE = {"thigh": {"flexion": 0, "abduction": 3, "rotation": -20}, "shin": {"flexion": 2}, "toes": {"extension": 60}}
    TURN = {"root": ["flexion", "side_bend", "rotation"]}; LEGF = {"thigh": ["flexion", "abduction", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}
    TIPS = {f"{k}_{x}": [f"{j}_{x}", [0, 0, 0]] for k, j in (("tip", "middle_01"), ("end", "middle_03")) for x in "rl"}
    arm = lambda x, f, a, r, b, s, h: {f"upper_arm_{x}": {"flexion": f, "abduction": a, "rotation": r}, f"forearm_{x}": {"flexion": b}, f"radius_{x}": {"supination": s}, f"hand_{x}": {"flexion": h}}

    # ---- single-arm push-up: the right hand under the shoulder, the feet wide, the left hand on the small of the back
    i = "single_arm_push_up"; X, F = .15, .30; first = i + "_top"; LOIN = {"loin": ["spine_01", [.02, .02, -.115]]}
    def single(n, root, f, a, r, b, s, foot, chest, line, straight=False):
        pose(f"{i}_{n}", None, S({**FLAT, **LINE, "thigh": {"flexion": 0, "abduction": 15, "rotation": -15}, "root": {"flexion": root}, "neck": {"flexion": -6}, **arm("r", f, a, r, b, s, -88), **arm("l", -30, 18, -35, 95, -60, 0), "foot": {"dorsiflexion": foot}}), hold={"flat_palm_r": fl, "ball": fl})
        G[f"{i}_{n}"] = {"free": {**ARM, **TURN, **LEGF}, "spread": .05, "palms": 30, "soles": 50, "bones": 40, "faces": {"palm_face": PALMS["palm_face"], **TOES}, "floor": .5, "sink": 4, "limits": 2, "margin": 4, "spots": {**CHEST, **LOIN, **TIPS}, "com": [-.06, None], "weigh": 1.5,
            "within": {"root": 9, "toes": 25, "foot": 18, "thigh": 14, "forearm_r": 5 if straight else 40}, "meet": {"hand_back_l>loin": [0, 0, 0]}, "bone": {**ahead(5, "r"), **line, "upper_arm_r>upper_arm_l": [1, 0, 0], "thigh_r>thigh_l": [1, 0, 0]},
            **({"points": {"flat_palm_r": [-X, .006, 0], "tip_r": [None, .027, None], "end_r": [None, .015, None], **side("ball", F, .002, None)}} if n == "top" else {"like": [first, ["ball_r", "ball_l", "flat_palm_r", "tip_r", "end_r"]], "points": {"chest": [None, chest, None]}})}
    single("top", 70, 68, 0, -30, 4, -140, 13, None, {"upper_arm_r>hand_r": [0, -1, -.06]}, True)
    single("q1", 75, 48, 8, -30, 34, -125, 17, .30, {"upper_arm_r>forearm_r": [-.28, -.8, -.6]}); single("mid", 80, 28, 14, -30, 62, -115, 20, .21, {"upper_arm_r>forearm_r": [-.35, -.4, -.9]})
    single("low", 86, 2, 20, -30, 96, -110, 25, .085, {"upper_arm_r>forearm_r": [-.38, .14, -1]})
    clip(i, [(0, first), (.3, first), (.8, i + "_q1", 1), (1.2, i + "_mid", 1), (2.0, i + "_low"), (2.3, i + "_low"), (3.0, i + "_mid", 1), (3.4, i + "_q1", 1), (4.0, first)], 2.15, loop=True)

    # ---- push-up to side plank: a push-up, then the trunk turns over the right hand and the left arm goes to the ceiling; then the other side
    i = "push_up_to_side_plank"; X, F, YAW = .25, .10, 4; first = i + "_top"; ON = {"flat_palm_r": PIN, "flat_palm_l": PIN, "ball": PIN}
    flip = lambda n: n[:-1] + {"r": "l", "l": "r"}[n[-1]] if n[-2:] in ("_r", "_l") else n
    def press(n, root, f, a, b, s, foot, chest, line):
        pose(f"{i}_{n}", None, {**FLAT, **LINE, "root": {"flexion": root}, "neck": {"flexion": -6}, "upper_arm": {"flexion": f, "abduction": a, "rotation": -30}, "forearm": {"flexion": b}, "radius": {"supination": s}, "hand": {"flexion": -88}, "foot": {"dorsiflexion": foot}}, hold=ON)
        if n == "top": P[i + "_start"] = {**P[first], "hold": {"flat_palm": fl, "ball": fl}}; G[i + "_start"] = {"same": first}
        G[f"{i}_{n}"] = {"free": {**ARM, "root": ["flexion"], **LEGF, "thigh": ["abduction"]}, "spread": .05, "palms": 25, "soles": 50, "bones": 40, "faces": {**PALMS, **TOES}, "floor": .5, "sink": 4, "limits": 2, "margin": 3, "even": True, "spots": {**CHEST, **TIPS}, "within": {"root": 8, "toes": 30, "forearm": 40 if chest else 5}, "bone": {**ahead(YAW), **line},
            **({"like": [first, ["ball_r", "ball_l", "flat_palm_r", "flat_palm_l"]], "points": {"chest": [None, chest, None]}} if chest else {"points": {**side("flat_palm", X, .006, 0), **side("ball", F, .002, None)}})}
    press("top", 70, 68, 0, 4, -140, 13, None, two("upper_arm", "hand", .12, -1, -.06)); press("mid", 79, 30, 22, 58, -105, 20, .19, two("upper_arm", "forearm", .5, -.45, -1)); press("low", 87, -2, 28, 100, -105, 26, .035, two("upper_arm", "forearm", .5, .2, -1))
    BACKZ = -1.285; HUB = {f"hub_{x}": [f"foot_{x}", [m * .0388, -.0364, .073]] for x, m in (("r", -1), ("l", 1))}  # a place in the ball of the foot that stays where it is while the foot rolls from the toes onto its edge
    for k, (j, o) in HUB.items(): L["PLACES"]["b11psh_" + k] = {"joint": j, "at": o}
    HUBS = {"b11psh_hub_r": PIN, "b11psh_hub_l": PIN}
    def turned(n, u, left, hold, **more):  # u: how far the trunk has turned, 0 to 1; on the right hand
        t = radians(90 * u); s, c = sin(t), cos(t); f = radians(90 * min(1, 1.6 * u)); fs, fc = sin(f), cos(f)  # the feet roll over ahead of the trunk
        pose(f"{i}_{n}_r", None, S({**FLAT, "root": {"flexion": 70 - 2 * u, "rotation": 90 * u}, "neck": {"flexion": -6 * (1 - u)}, "thigh": {"flexion": 0, "abduction": 3, "rotation": -20 * (1 - u)}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": 13 - 10 * u}, "toes": {"extension": 60 * max(0, 1 - 1.6 * u)},
            **arm("r", 68 * (1 - u) + 4 * u, 62 * u, -30 * (1 - u), 4, -130 + 60 * u, -88), **arm("l", *left)}), hold=hold)
        G[f"{i}_{n}_r"] = {"free": {**{f"{k}_r": v for k, v in ARM.items()}, **TURN, **LEGF}, "spread": .05, "palms": 30, "soles": 30, "bones": 40, "faces": {"palm_face": PALMS["palm_face"], "sole_r": [0, .3 * u, 1], "sole_l": [0, .3 * u, 1]}, "floor": 3, "sink": 1, "limits": 2, "margin": 3, "spots": {**TIPS, **HUB},
            "within": {"root": 14, "toes": 60, "foot": 25, "thigh": 16, "forearm_r": 4, "radius_r": 50, "upper_arm_r": 35}, "bone": {**ahead(YAW, "r"), "upper_arm_r>hand_r": [-.02, -1, -.04], "upper_arm_r>upper_arm_l": [c, s, 0], "thigh_r>thigh_l": [c, s, 0], "foot_r>toes_r": [fs, -.9 * fc - .16, .05], "foot_l>toes_l": [fs, -.9 * fc - .16, -.15 * u]}, "like": [first, ["flat_palm_r", "tip_r", "end_r", "hub_r", "hub_l"]], **more}
    G[first]["points"] |= side("ball", F, .002, BACKZ) | side("tip", None, .027, None) | side("end", None, .015, None) | side("hub", None, .049, None); G[first]["spots"] |= HUB; SIDE = {"flat_palm_r": PIN, **HUBS}; BR = {**SIDE, "ball": PIN}
    turned("lean", 0, (68, 0, -30, 4, -130, -88), BR, faces={"palm_face": PALMS["palm_face"], **TOES}, com=[-.09, None], weigh=2)
    g = G[i + "_lean_r"]; g["free"] |= ARM; g["like"] = [first, [*g["like"][1], "flat_palm_l", "tip_l", "end_l"]]; g["faces"] |= PALMS; g["bone"] |= ahead(YAW); del g["bone"]["upper_arm_r>hand_r"]; g["within"] |= {"forearm": 4, "upper_arm": 20, "radius": 25, "hand": 18}
    P[i + "_lift_r"] = {**P[i + "_lean_r"]}; G[i + "_lift_r"] = {"same": i + "_lean_r"}; P[i + "_lean_r"] |= {"hold": {**BR, "flat_palm_l": PIN}}
    turned("t1", .25, (66, 20, -25, 14, -110, -50), SIDE); turned("t2", .5, (50, 45, -15, 10, -100, -20), SIDE); turned("t3", .78, (28, 75, -5, 6, -90, 0), SIDE); turned("side", 1, (6, 106, 0, 4, -85, 0), SIDE)
    g = G[i + "_side_r"]; g["free"] |= {"upper_arm_l": ["flexion", "abduction"]}; g["bone"]["upper_arm_l>hand_l"] = UP; g = G[i + "_t3_r"]; g["free"] |= {"upper_arm_l": ["flexion", "abduction"]}; g["bone"]["upper_arm_l>hand_l"] = [.5, 1, 0]
    for n in ("lean", "lift", "t1", "t2", "t3", "side"):
        k = f"{i}_{n}_r"; pose(flip(k), None, {flip(j): {d: -v if j[-2:] not in ("_r", "_l") and d != "flexion" else v for d, v in a.items()} for j, a in P[k]["angles"].items()}, hold={flip(h): v for h, v in P[k]["hold"].items()}); G[flip(k)] = {"same": f"{i}_lean_l"} if n == "lift" else {"mirror": k}
    down = [(.45, "mid", 1), (.95, "low"), (1.1, "low"), (1.6, "mid", 1), (2.05, "top")]
    half = lambda x, t: [(t + d, k, *w) for d, k, *w in down] + [(t + d, f"{k}_{x}", *w) for d, k, *w in ((2.35, "lean"), (2.42, "lift"), (2.65, "t1", 1), (2.85, "t2", 1), (3.1, "t3", 1), (3.5, "side"), (4.2, "side"), (4.6, "t3", 1), (4.85, "t2", 1), (5.05, "t1", 1), (5.28, "lift"), (5.35, "lean"))] + [(t + 5.65, "top")]
    clip(i, [(round(t, 2), f"{i}_{k}", *w) for t, k, *w in [(0, "start"), (.2, "top"), *half("r", .2), *half("l", 5.85), (11.75, "start")]], 3.9, loop=True, nopin=True)

    # ---- Hindu push-up: from the upside-down V head and chest sweep down and forward close to the floor and up into the upward-facing dog; back with straight arms
    i = "hindu_push_up"; X, BX, BZ = .20, .14, -1.11; first = i + "_dog"
    def hindu(n, root, bow, nod, f, a, b, h, thigh, shin, foot, toes, hip, chest=None, straight=False, line=None, heel=None, sup=-130):
        pose(f"{i}_{n}", None, {**FLAT, "root": {"flexion": root}, **spine([-bow * k / 4.6 for k in (1, 1, 1, .8, .8)]), "neck": {"flexion": nod}, "upper_arm": {"flexion": f, "abduction": a, "rotation": -30}, "forearm": {"flexion": b}, "radius": {"supination": sup}, "hand": {"flexion": h},
            "thigh": {"flexion": thigh, "abduction": 3, "rotation": -8}, "shin": {"flexion": shin}, "foot": {"dorsiflexion": foot, "inversion": 8}, "toes": {"extension": toes}}, hold={"flat_palm_r": PIN, "flat_palm_l": PIN, "ball": fl}, reach=[])
        G[f"{i}_{n}"] = {"free": {**ARM, "root": ["flexion"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"], "scapula": ["upward"], **({"hand": ["flexion"]} if n in ("dog", "q1", "back3") else {})}, "spread": .05, "palms": 50, "soles": 40, "bones": 40, "faces": {**PALMS, **TOES}, "floor": 1, "sink": 2, "limits": 2, "margin": 3, "even": True, "spots": {**CHEST, **MIDDLE, **TIPS, **{f"toe_{x}": [f"toes_{x}", [0, -.012, .06]] for x in "rl"}},
            "within": {"root": 14, "thigh": 20, "shin": 8, "foot": 25, "toes": 30, "forearm": 5 if straight else 35, "scapula": 8, "radius": 35, "hand": 10 if n in ("dive", "low", "scoop", "skim") else 20}, "bone": {**ahead(5 if n in ("q1", "dive", "sweep", "skim") else 1), **(line or {})},
            "points": {**side("flat_palm", X, .006, 0), **side("tip", X + (.003 if n in ("q1", "dive", "sweep", "skim") else -.003), .027, None), **side("ball", BX, .002, BZ), **side("heel", BX - .048, heel, None), **side("toe", BX + .002, None, None), "middle": [0, *hip], **({"chest": [None, *chest]} if chest else {})}}
    elbow = lambda *v: two("upper_arm", "forearm", *v)
    hindu("dog", 132, 0, 6, 166, 4, 2, -56, 100, 4, 12, 26, (None, None), straight=True, heel=.05)
    hindu("q1", 133, 0, 2, 148, 6, 36, -60, 100, 5, 10, 30, (None, None), line=elbow(.35, -.9, -.5), sup=-138)
    hindu("dive", 127, 0, -6, 112, 8, 70, -58, 88, 5, 9, 42, (None, None), (.37, None), line=elbow(.4, -.55, -.75), sup=-132); hindu("sweep", 120, 1, -14, 84, 10, 98, -84, 70, 6, 8, 46, (None, None), (.22, None), line=elbow(.45, -.1, -1), sup=-122)
    hindu("skim", 109, 3, -16, 54, 12, 104, -88, 45, 6, 12, 53, (None, None), (.13, None), line=elbow(.45, .1, -1), sup=-115)
    hindu("low", 98, 6, -10, 24, 12, 104, -88, 22, 6, 16, 58, (None, None), (.07, None), line=elbow(.5, .2, -1), sup=-105); hindu("scoop", 78, 26, -10, 2, 10, 70, -88, -8, 4, 18, 60, (None, None), (.21, None), line=elbow(.45, -.35, -1), sup=-112)
    hindu("up", 64, 44, -8, 22, 6, 4, -84, -16, 3, 16, 60, (.22, None), straight=True)
    hindu("back0", 73, 34, -6, 39, 5, 4, -84, 2, 3, 15, 58, (.32, None), straight=True); hindu("back1", 82, 24, -4, 56, 5, 4, -84, 18, 3, 14, 56, (.42, None), straight=True); hindu("back1b", 92, 16, -2, 66, 3, 4, -98, 37, 3, 13, 48, (.53, None), straight=True, sup=-142); hindu("back2", 104, 8, 0, 92, 3, 4, -87, 56, 4, 12, 40, (None, None), straight=True, sup=-142); hindu("back3", 120, 2, 4, 138, 4, 4, -64, 82, 4, 12, 32, (None, None), straight=True, sup=-146)
    P[i + "_start"] = {**P[first], "hold": {"flat_palm": fl, "ball": fl}}; G[i + "_start"] = {"same": first}
    clip(i, [(t, f"{i}_{k}", *w) for t, k, *w in ((0, "start"), (.3, "dog"), (.6, "q1", 1), (.9, "dive", 1), (1.25, "sweep", 1), (1.55, "skim", 1), (1.85, "low", 1), (2.25, "scoop", 1), (2.8, "up"), (3.2, "up"), (3.5, "back0", 1), (3.8, "back1", 1), (4.05, "back1b", 1), (4.3, "back2", 1), (4.7, "back3", 1), (5.2, "dog"))], 2.95, loop=True)
