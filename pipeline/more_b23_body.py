"""Body weight: push-ups on a bench with close and with turned hands, plyometric push-up, frog sit-up, butt-ups, cocoons, groiners, iron cross stretch, hops on one leg."""
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, back, NOD, S = (L[k] for k in ("pose", "clip", "back", "NOD", "S"))
    FLAT, ARMS, UP, fl, PALMS, LEGS3B, LOW = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "PALMS", "LEGS3B", "LOW")); PIN = {"pin": True}
    AIR = {"b3move_air_a": {"anchor": "b3move_air_b"}, "b3move_air_b": {"anchor": "b3move_air_a"}}  # nothing holds the figure: it flies as the time between the two keys says
    flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    curl = lambda *v: {f"spine_0{i + 1}": {"flexion": f} for i, f in enumerate(v)}  # bend of each part of the spine, from the pelvis up
    ahead = lambda deg, *xs: {f"hand_{x}>middle_01_{x}": [(-1 if x == "r" else 1) * sin(radians(deg)), .06, cos(radians(deg))] for x in xs or "rl"}  # where the fingers of a planted hand point, the same in every key
    CHEST = {"chest": ["spine_05", [0, -.108, .172]]}; HIPMID = {"hipmid": ["pelvis", [0, 0, 0]]}; TOES = {"toes_r": UP, "toes_l": UP}; BALLS = ["ball_r", "ball_l"]
    HIPS = {f"hips_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}; RUMP = {"rump": ["pelvis", [-.0593, -.0258, -.0587]]}
    ARM = {**ARMS, "hand": ["flexion", "deviation"]}; LEG = {**LEGS3B, "toes": ["extension"]}; INWARD = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    def again(a, b, hold): P[a] = {**P[b], "hold": hold, "reach": []}; G[a] = {"same": b}
    def other(a, b):  # b is a with left and right changed over
        turn = lambda j, v: v if j[-2:] in ("_r", "_l") else {k: x if k == "flexion" or (j not in ("root", "head", "pelvis") and j[:4] not in ("neck", "spin")) else -x for k, x in v.items()}
        P[b] = {**P[a], "angles": {flip(j): turn(j, v) for j, v in P[a]["angles"].items()}}
        if a in G: G[b] = {"mirror": G[a].get("same", a)}
        if "hold" in P[a]: P[b]["hold"] = {flip(k): v for k, v in P[a]["hold"].items()}
    def run(n, keys, mid, setup=None, **kw): clip(n, [(round(t, 4), f"{n}_{k}", *w) for t, k, *w in keys], mid, loop=True, **({"setup": setup} if setup else {}), **kw)

    # ======== push-ups with the hands on a bench that stands across: the body one line, the elbows along the ribs
    TOP = .42
    def across(name, z): SETUPS[name] = {"props": [{"id": "pad", "kind": "box", "at": [0, TOP - .035, z], "size": [1.10, .07, .28], "finish": "rubber", "edge": .02}] + [
        {"id": f"{k}_{i}", "kind": "box", "at": [x, h, z], "size": size, "finish": "steel", "edge": .005} for i, x in (("a", .43), ("b", -.43)) for k, h, size in (("leg", (TOP - .07) / 2, [.05, TOP - .07, .05]), ("foot", .02, [.06, .04, .34]))]}
    def slope(n, pad, x, turn, sup, rot, keys, **more):
        first = n + "_top"; across("b23body_" + n, pad)
        for k, root, f, abd, bend, foot, chest, line in keys:
            m = f"{n}_{k}"; straight = k == "top"
            pose(m, None, {**FLAT, "root": {"flexion": root}, "neck": {"flexion": -6}, "upper_arm": {"flexion": f, "abduction": abd, "rotation": rot}, "forearm": {"flexion": bend}, "radius": {"supination": sup}, "hand": {"flexion": -88},
                 "thigh": {"flexion": 0, "abduction": 3, "rotation": -20}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": foot}, "toes": {"extension": 64}}, hold={"flat_palm": {"prop": "pad"}, "ball": fl}, setup="b23body_" + n, reach=[])
            G[m] = {"free": {**ARM, "root": ["flexion"], "thigh": ["abduction"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "spread": .05, "palms": 40, "soles": 50, "bones": 40, "faces": {**PALMS, **TOES}, "limits": 3, "margin": 2, "even": True, "spots": CHEST, "trunk": 1, "clear": 14, **({} if straight else {"like": [first, BALLS]}), "within": {"root": 8, "toes": 12, "foot": 15, "forearm": 5 if straight else 40},
                    "points": {**side("flat_palm", x, TOP + .006, 0), **(side("ball", .07, .002, None) if straight else {}), **({"chest": [None, chest, None]} if chest else {})}, "bone": {**two("upper_arm", "hand" if straight else "forearm", *line), **ahead(turn)}, **more}
        run(n, [(0, "top"), (.3, "top"), (.75, "q1", 1), (1.1, "mid", 1), (1.5, "q3", 1), (1.9, "low"), (2.1, "low"), (2.45, "q3", 1), (2.8, "mid", 1), (3.1, "q1", 1), (3.5, "top")], 2, "b23body_" + n)
    slope("incline_push_up_close_grip", 1.345, .12, -12, -130, -35, (("top", 47, 78, -8, 14, 13, None, (-.14, -1, .30)), ("q1", 52, 62, 2, 42, 17, TOP + .27, (.20, -.97, -.12)), ("mid", 56, 46, 10, 74, 20, TOP + .18, (.32, -.80, -.55)), ("q3", 61, 32, 16, 100, 23, TOP + .11, (.38, -.55, -.85)), ("low", 65, 22, 20, 122, 25, TOP + .055, (.42, -.36, -1))))

    # ---- the same on a low round bar with the palms turned to the front: the hands close round it from behind and press down on it
    n = "incline_push_up_reverse_grip"; BAR, R, HALF = .53, .014, .215; ROUND = "b23body_bar"; HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    dot = lambda a, b: sum(p * q for p, q in zip(a, b)); unit = lambda a: [p / dot(a, a) ** .5 for p in a]; cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    def axes(u, v): u = unit(u); v = unit([q - dot(u, v) * p for p, q in zip(u, v)]); return u, v, cross(u, v)
    PRESS = [0, -.50, .87]; IN, ROOM = axes([-.971254, .229864, .06188], [-.162, .26, .952]), axes([-1, 0, 0], PRESS); GRIPS = {}  # the left hand in its own frame and in the room: where its little finger and its palm point
    for k, w, face in (("over", [0, R, 0], "top"), ("fore", [0, 0, -R], "back")):
        o = [h + sum(dot(w, ROOM[i]) * IN[i][j] for i in range(3)) for j, h in enumerate(HUBS["hub_l"][1])]
        for x, m in (("r", -1), ("l", 1)):
            PLACES[f"b23body_{k}_{x}"] = {"joint": f"hand_{x}", "at": [round(m * o[0], 5), round(o[1], 5), round(o[2], 5)], "region": [f"{j}_{x}" for j in ("hand", *(f"{f}_0{i}" for f in ("index", "middle", "ring", "little", "thumb") for i in (1, 2, 3)))]}; GRIPS[f"b23body_{k}_{x}"] = {"prop": "bar", "face": face}
    for k, root, f, abd, bend, foot, chest, line in (("top", 44, 72, 0, 14, 13, None, (.03, -1, .55)), ("q1", 49, 58, 2, 40, 15, .25, (.12, -.98, .06)), ("mid", 54, 42, 4, 70, 17, .165, (.20, -.90, -.38)), ("q3", 58, 28, 6, 98, 19, .09, (.24, -.72, -.68)), ("low", 61, 18, 8, 120, 20, .03, (.26, -.52, -.90))):
        m = f"{n}_{k}"; straight = k == "top"
        pose(m, "bar_grip", {"root": {"flexion": root}, "neck": {"flexion": -6}, "upper_arm": {"flexion": f, "abduction": abd, "rotation": 0}, "forearm": {"flexion": bend}, "radius": {"supination": 0}, "hand": {"flexion": -90}, "thigh": {"flexion": 0, "abduction": 3, "rotation": -20}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": foot - 6}, "toes": {"extension": 70}}, hold={**GRIPS, "ball": fl}, setup=ROUND, reach=[])
        G[m] = {"free": {**ARM, "root": ["flexion"], "thigh": ["abduction"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "spread": .04, "palms": 60, "soles": 50, "bones": 30, "faces": {"palm_face": PRESS, "palm_face_l": PRESS, **TOES}, "limits": 3, "margin": 1, "even": True, "spots": {**CHEST, **HUBS}, **({} if straight else {"like": [n + "_top", BALLS]}), "within": {"root": 9, "toes": 12, "foot": 15, "forearm": 5 if straight else 40},
                "points": {**side("hub", HALF, BAR, 0), **side("bar", HALF - .2, BAR, 0), **(side("ball", .07, .002, None) if straight else {}), **({"chest": [None, BAR + chest, None]} if chest else {})}, "bone": two("upper_arm", "hand" if straight else "forearm", *line)}
    BARZ = 1.40; SETUPS[ROUND] = {"props": [{"id": "bar", "kind": "box", "at": [0, BAR, BARZ], "size": [1.36, 2 * R, 2 * R], "finish": "steel", "edge": R}] + [{"id": f"{k}_{i}", "kind": "box", "at": [x, h, BARZ], "size": size, "finish": "steel", "edge": .005} for i, x in (("a", -.68), ("b", .68)) for k, h, size in (("upright", (BAR + .06) / 2, [.05, BAR + .06, .05]), ("foot", .02, [.06, .04, .50]))]}
    run(n, [(0, "top"), (.3, "top"), (.75, "q1", 1), (1.1, "mid", 1), (1.5, "q3", 1), (1.9, "low"), (2.1, "low"), (2.45, "q3", 1), (2.8, "mid", 1), (3.1, "q1", 1), (3.5, "top")], 2, ROUND)

    # ======== frog sit-up: the soles together and the knees wide; the trunk curls up until it sits and the hands reach the toes
    n = "frog_sit_up"; FEET_AT = {**side("ball", .014, .044, None), **side("heel", .012, .052, .28), **side("foot_edge", None, .014, None)}; SET = [*FEET_AT]
    def frog(k, root, bow, nod, up, hold, **goal):
        pose(f"{n}_{k}", None, {**FLAT, "root": {"flexion": root}, **curl(*bow), **NOD(nod), "upper_arm": {"flexion": up, "abduction": 4, "rotation": -10}, "forearm": {"flexion": 3}, "radius": {"supination": -90},
             "thigh": {"flexion": 38 + .85 * (root + 90), "abduction": 60, "rotation": 56}, "shin": {"flexion": 140, "rotation": -24}, "foot": {"dorsiflexion": 2, "inversion": 28}}, hold=hold, reach=[])
        g = {"free": LEGS3B, "spread": .03, "even": True, "soles": 12, "spots": {**HIPS, **RUMP}, "within": {"thigh": 35, "shin": 25, "foot": 35}, "faces": {"sole_r": [-1, .35, 0], "sole_l": [1, .35, 0]}, "points": {**side("hips", None, None, 0), **side("knee", None, .22, None), "rump": [None, .001, None], **(FEET_AT if k == "low" else {})}, **({} if k == "low" else {"like": [n + "_low", SET]})}
        for q, v in goal.items(): g[q] = {**g[q], **v} if isinstance(g.get(q), dict) else v
        G[f"{n}_{k}"] = g
    PLACES.update({f"b23body_edge_{x}": {"joint": f"foot_{x}", "at": [m * .0609, -.0564, .0425]} for x, m in (("r", -1), ("l", 1))}); EDGES = {"foot_edge": fl, "b23body_edge_r": PIN}; ROLL = {**LOW, **EDGES}; FLATON = {"back": fl, **EDGES}
    frog("low", -96, (5, 2, 0, 0, 0), 2, 168, FLATON, free=ARMS, points=side("flat_palm", .20, .085, None), within={"forearm": 5}, palms=10, faces=INWARD)
    frog("off", -96, (5, 3, 1, 6, 6), 7, 140, FLATON); frog("q1", -100, (9, 4, 3, 15, 15), 12, 98, FLATON); frog("q2", -86, (16, 16, 16, 13, 13), 15, 80, ROLL)
    frog("half", -62, (15, 15, 15, 12, 12), 10, 76, ROLL); frog("q3", -36, (11, 11, 11, 8, 8), 5, 74, ROLL); frog("top", -17, (8, 8, 8, 5, 5), 3, 62, ROLL, free=ARMS, points={**side("fingertip", .05, .10, .44), **side("hips", None, .084, 0), **side("knee", None, .25, None), "rump": [None, None, 0]}, within={"forearm": 12, "hand": 14, "radius": 40}, palms=5, faces={"palm_face": [.5, -.9, 0], "palm_face_l": [-.5, -.9, 0]}); del G[n + "_top"]["points"]["rump"]
    again(n + "_go", n + "_low", FLATON); frog("down", -91, (16, 16, 16, 13, 13), 15, 56, FLATON); frog("down1", -100, (9, 4, 3, 15, 15), 12, 50, FLATON)
    run(n, [(0, "low"), (.3, "go"), (.65, "off", 1), (.95, "q1", 1), (1.25, "q2", 1), (1.55, "half", 1), (1.9, "q3", 1), (2.35, "top"), (2.75, "top"), (3.35, "q3", 1), (3.85, "half", 1), (4.25, "down", 1), (4.55, "down1", 1), (5.1, "off", 1), (5.7, "go")], 2.55, nopin=True)

    # ======== butt-ups: from the forearm plank the hips go up and back over straight legs and come down again; forearms and toes stay
    n = "butt_ups"; ON = {"forearm": fl, "ball": fl}; KEEP = {**ON, "b23body_toe_r": PIN, "b23body_toe_l": PIN}; PLACES.update({f"b23body_toe_{x}": {"joint": f"toes_{x}", "at": [0, -.014, 0]} for x in "rl"})
    for k, root, up, bend, hip, foot, toes, nod, high in (("low", 79, 79, 90, 0, 13, 60, 1, None), ("q1", 88, 90, 88, 14, 14, 56, 1, .38), ("half", 98, 104, 84, 30, 14, 50, 3, .46), ("top", 111, 124, 78, 54, 14, 42, 6, .56)):
        pose(f"{n}_{k}", None, {**FLAT, "root": {"flexion": root}, "neck": {"flexion": nod}, "scapula": {"protraction": 6}, "upper_arm": {"flexion": up, "abduction": 0, "rotation": -4}, "forearm": {"flexion": bend}, "radius": {"supination": -160}, "hand": {"flexion": -4},
             "thigh": {"flexion": hip, "abduction": 3, "rotation": -8}, "shin": {"flexion": 2, "rotation": -4}, "foot": {"dorsiflexion": foot, "inversion": 8}, "toes": {"extension": toes}}, hold=ON if k == "low" else KEEP, reach=[])
        G[f"{n}_{k}"] = {"free": {**ARM, "root": ["flexion"], **LEG, "shin": ["rotation"]}, "spread": .05, "palms": 20, "soles": 50, "bones": 60, "even": True, "limits": 3, "margin": 3, "spots": HIPMID, "faces": {**PALMS, **TOES}, "within": {"root": 12, "thigh": 8 if k == "low" else 18, "toes": 30, "foot": 14},
            "bone": {**two("forearm", "hand", 0, -.05, 1), **ahead(0), **(two("upper_arm", "forearm", 0, -1, 0) if k == "low" else {})}, **({"points": {**side("forearm", .17, .018, 0), **side("flat_palm", None, -.003, None), **side("ball", .08, .002, None)}} if k == "low" else {"like": [n + "_low", ["forearm_r", "forearm_l", *BALLS]], "points": {**side("flat_palm", None, -.003, None), "hipmid": [None, high, None]}})}
    again(n + "_go", n + "_low", KEEP)
    run(n, [(0, "low"), (.3, "go"), (.7, "q1", 1), (1.05, "half", 1), (1.6, "top"), (2.5, "top"), (3.15, "half", 1), (3.6, "q1", 1), (4.1, "go"), (4.3, "go")], 2.1, nopin=True)

    # ======== cocoons: from lying long the trunk curls up while the knees come to the chest; the hands come from overhead to the shins
    n = "cocoons"; SHINS = {f"onshin_{x}": [f"shin_{x}", [m * .066, -.09, .030]] for x, m in (("r", -1), ("l", 1))}
    for k, root, bow, nod, hip, knee, up, out, foot in (("low", -90, (0, 0, 0, 0, 0), 1, 7, 2, 174, 6, -30), ("q1", -97, (8, 4, 3, 11, 11), 10, 30, 26, 84, 10, -26), ("half", -83, (14, 13, 13, 12, 12), 12, 54, 44, 78, 14, -22), ("q3", -70, (14, 13, 13, 11, 11), 10, 92, 92, 68, 16, -20), ("top", -50, (14, 13, 13, 11, 11), 7, 122, 126, 44, 18, -18)):
        pose(f"{n}_{k}", None, {**FLAT, "root": {"flexion": root}, **curl(*bow), **NOD(nod), "upper_arm": {"flexion": up, "abduction": out, "rotation": -10}, "forearm": {"flexion": {"q3": 30, "top": 62}.get(k, 2)}, "radius": {"supination": -90}, "thigh": {"flexion": hip, "abduction": -2}, "shin": {"flexion": knee}, "foot": {"dorsiflexion": foot}}, hold=LOW, reach=[])
    G[n + "_top"] = {"free": ARM, "spread": .03, "even": True, "palms": 10, "trunk": .5, "clear": 8, "within": {"forearm": 60, "upper_arm": 50, "hand": 40, "radius": 50}, "faces": INWARD, "spots": SHINS, "meet": {"flat_palm_r>onshin_r": [0, 0, 0], "flat_palm_l>onshin_l": [0, 0, 0]}}
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.1, "half", 1), (1.4, "q3", 1), (1.8, "top"), (2.2, "top"), (2.7, "q3", 1), (3.05, "half", 1), (3.5, "q1", 1), (4.2, "low")], 2.0)

    # ======== iron cross stretch: on the back with the arms out; one straight leg goes up and over to the hand of the other side
    n = "iron_crosses_stretch"; LIES = {"body": fl}
    for k, hip, roll, over, twist, look in (("low", 2, 0, 0, 0, 0), ("lift", 46, 2, 0, 1, 0), ("up", 84, 12, -3, 8, -3), ("over", 94, 36, -14, 24, -8), ("top", 105, 58, -23, 36, -12)):
        pose(f"{n}_{k}", None, S({**FLAT, "root": {"flexion": -90}, "pelvis": {"rotation": roll}, **back(0, -twist), **NOD(roll / 20, look), "upper_arm": {"flexion": 0, "abduction": 84}, "forearm": {"flexion": 4}, "radius": {"supination": -170}, "thigh_r": {"flexion": hip, "abduction": over}, "thigh_l": {"flexion": 2, "abduction": 0}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -20}}), hold=LIES, reach=[])
        G[f"{n}_{k}"] = {"free": ARMS, "spread": .04, "palms": 25, "faces": PALMS, "limits": 2, "margin": 4, "spots": HIPS | {"nape": ["spine_05", [0, .08, -.09]]}, "within": {"forearm": 4, "upper_arm": 50, "radius": 60, "hand": 30}, "points": {"nape": [0, -.018, 0], **side("flat_palm", None, .006, None)}, "bone": two("upper_arm", "hand", 1, -.06, .04), "bones": 20}
    again(n + "_go", n + "_low", LIES)
    for k in ("lift", "up", "over", "top"): other(f"{n}_{k}", f"{n}_l_{k}")
    run(n, sorted([(0, "low"), (.2, "go")] + [(round(t + d, 2), x + k, *w) for d, x in ((.2, ""), (5.1, "l_")) for t, k, *w in ((.5, "lift", 1), (.95, "up", 1), (1.5, "over", 1), (2.1, "top"), (3.0, "top"), (3.55, "over", 1), (4.0, "up", 1), (4.4, "lift", 1))] + [(5.0, "go"), (5.1, "go"), (9.9, "go")]), 2.8, nopin=True)

    # ======== plyometric push-up: two push-ups in a row, pressed up so fast that the hands leave the floor for eleven frames; the toes stay and the body turns about them
    n = "plyometric_push_up"; X = .23; TIP = {"ball": fl, "b23body_toe_r": PIN, "b23body_toe_l": PIN}; DOWN = {"flat_palm": fl, **TIP}; TIPS = {f"tip_{x}": [f"middle_01_{x}", [0, 0, 0]] for x in "rl"}
    def ply(k, root, f, abd, bend, sup, foot, line, chest=None, high=None, hold=DOWN, wrist=-88):
        pose(f"{n}_{k}", None, {**FLAT, "root": {"flexion": root}, "neck": {"flexion": -6}, "upper_arm": {"flexion": f, "abduction": abd, "rotation": -30}, "forearm": {"flexion": bend}, "radius": {"supination": sup}, "hand": {"flexion": wrist}, "thigh": {"flexion": 0, "abduction": 3, "rotation": -20}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": foot}, "toes": {"extension": 60}}, hold=hold, reach=[])
        first = k == "top"; near = bend < 30
        G[f"{n}_{k}"] = {"free": {**ARM, "root": ["flexion"], "thigh": ["abduction"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "spread": .05, "palms": 50, "soles": 50, "bones": 40, "faces": {**PALMS, **TOES}, "floor": .5, "sink": 4, "limits": 5 if bend > 30 else 2, "margin": 8 if bend > 30 else 3, "even": True, "spots": {**CHEST, **TIPS}, **({} if first else {"like": [n + "_top", BALLS]}), "within": {"root": 8, "toes": 30, "forearm": 4 if near else 40},
            "points": {**side("flat_palm", X, .006 + (high or 0), 0), **(side("ball", .07, .002, None) if first else {}), **({"chest": [None, chest, None]} if chest else {})}, "bone": {**two("upper_arm", "hand" if near else "forearm", *line), **ahead(-14)}}
    ST = (.10, -1, -.06); OFF, DOWN_AT, HIGH = 19, 30, .16; A, L = 2, 56  # frames after the low position in which the hands leave the floor and come back, and the height; the stretch of passed keys between two stops
    soft = lambda d: A + L * ((d - A) / L) ** 2 * (3 - 2 * (d - A) / L)  # the time to write for a passed key that has to come at frame d
    IN_AIR = [(d, 4 * HIGH * (d - OFF) * (DOWN_AT - d) / (DOWN_AT - OFF) ** 2) for d in (22.45, 24.5, 27.3)]  # a throw: with this time in the air the height is that of free fall
    ply("top", 70, 68, 0, 4, -140, 13, ST); ply("q", 74, 50, 24, 32, -125, 17, (.48, -.90, -.34), .315); ply("mid", 78, 36, 38, 58, -130, 20, (.76, -.64, -.55), .225); ply("low", 84, 18, 50, 100, -135, 24, (.92, -.36, -.68), .08)
    ply("near", 72, 60, 8, 22, -125, 15, (.28, -1, -.20)); ply("off", 70, 67, 1, 14, -138, 13, ST)
    for i, (_, h) in enumerate(IN_AIR): ply(f"air{i}", 70 - h * 42, 66, 2, (12, 9, 12)[i], -136, 12, (.12, -1, -.07), high=h, hold=TIP, wrist=-88 + 160 * h); G[f"{n}_air{i}"].pop("floor")
    ply("land", 71, 62, 3, 20, -132, 14, (.20, -1, -.15), hold=DOWN); again(n + "_start", n + "_top", {"flat_palm": fl, "ball": fl})
    F = 1 / 30; keys = [(0, "start"), (.2, "top"), (.6, "q", 1), (.9, "mid", 1), (1.4, "low")]; REP = 58
    for t in (1.4, 1.4 + REP * F):
        rise = [(13, "mid"), (16, "q"), (18, "near"), (OFF, "off"), *((d, f"air{i}") for i, (d, _) in enumerate(IN_AIR)), (DOWN_AT, "land")]; after = [(33.5, "q"), (40, "mid")] if t < 2 else [(34, "q"), (46, "near")]
        keys += [(t + A * F, "low"), *((t + soft(d) * F, k, 1) for d, k in rise + after)] + ([(t + REP * F, "low")] if t < 2 else [(t + REP * F, "top"), (t + (REP + 6) * F, "top")])
    clip(n, [(round(t, 4), f"{n}_{k}", *w) for t, k, *w in keys], round(1.4 + 24 * F, 3), loop=True, nopin=True)

    # ======== hops on the right leg: ten frames in the air, sixteen on the ball of the foot; the left foot is held behind and its knee swings forward a little, the bent arms stay relaxed
    n = "single_leg_hop"; W, B = .050, .062; SETUPS["b23body_hop"] = {"props": [{"id": f"spot_{k}", "kind": "box", "at": at, "size": [.012, .002, .012], "finish": "rubber", "edge": .0005} for k, at in (("x", [-B - .006, 0, .137]), ("z", [-B, 0, .137 - .006]))]}
    LANDS = {"ball_r": fl, "b22body_beside_r": {"prop": "spot_x", "face": "left"}, "b22body_before_r": {"prop": "spot_z", "face": "front"}}; EASE = {f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 22), (2, 34), (3, 20))}
    FIRM = {f"ball_r{i}": ["toes_r", [0, -.014, 0]] for i in (1, 2)} | {f"heel_r{i}": ["foot_r", [.0056, -.0592, -.0243]] for i in (1, 2)}
    def hop(k, tip, thigh, knee, foot, toes, heel, hold, up=4, free=(2, 74, -14), air=False, setup=None):
        a = {"upper_arm": {"flexion": up + tip, "abduction": 13, "rotation": 0}, "forearm": {"flexion": 82}, "radius": {"supination": -90}}; u, e = radians(up), radians(up + 82)
        pose(f"{n}_{k}", None, S({**EASE, "root": {"flexion": tip}, "neck": {"flexion": -tip / 3}, **a, "thigh_r": {"flexion": thigh, "abduction": -2, "rotation": 4}, "shin_r": {"flexion": knee}, "foot_r": {"dorsiflexion": foot}, "toes_r": {"extension": toes}, "thigh_l": {"flexion": free[0], "abduction": 5, "rotation": 2}, "shin_l": {"flexion": free[1]}, "foot_l": {"dorsiflexion": free[2]}}), hold=hold, reach=[], **({"setup": setup} if setup else {}))
        if hold is None: P[f"{n}_{k}"].pop("hold")
        BALL = {"ball_r": [-B, 0, .137], "heel_r": [-W, heel, None]} if not air else {"ball_r": [-B, None, None], "heel_r": [-W, None, None]}
        G[f"{n}_{k}"] = {"free": {**ARMS, "thigh_r": ["flexion", "abduction", "rotation"], "shin_r": ["flexion", "rotation"], "foot_r": ["dorsiflexion", "inversion"], "root": ["flexion", "side_bend"], "thigh_l": ["abduction"]}, "spread": .03, "bones": 45, "palms": 12, "soles": 50, "limits": 1, "margin": 3, "weigh": 3, "spots": FIRM, "within": {"root": 4, "thigh": 18, "shin": 9, "foot": 16, "forearm": 8}, "faces": INWARD if air else {**INWARD, "toes_r": UP},
            "points": {**BALL, **({} if air else {q + i: v for q, v in BALL.items() for i in "12"})}, "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **two("upper_arm", "forearm", .24, -cos(u), sin(u)), **two("forearm", "hand", .10, -cos(e), sin(e))}, **({} if air else {"com": [-B, .142]})}
    HOLD1 = {"ball_r": PIN, "b7l_over_r": PIN}; ONE = {"ball_r": PIN}
    for k in ("first", "land"): hop(k, 7, 15, 24, -8, 22, .055, LANDS, 12, (16, 80, -14), setup="b23body_hop")
    hop("low", 14, 44, 56, 26, 2, .008, ONE, -12, (6, 76, -10)); hop("off", 6, 6, 12, -24, 35, .078, AIR, 16, (22, 80, -16)); hop("air", 5, 14, 22, -28, 6, None, None, 27, (33, 84, -16), air=True)
    keys = [(0, "first")]
    for i in range(5): keys += [((26 * i + 8) * F, "low", 1), ((26 * i + 16) * F, "off", 1), ((26 * i + 21) * F, "air", 1), ((26 * i + 26) * F, "land" if i < 4 else "first")]
    clip(n, [(round(t, 4), f"{n}_{k}", *w) for t, k, *w in keys], round(21 * F, 4), loop=True, nopin=True, setup="b23body_hop")

    # ======== groiners: from the high plank both feet jump to the outside of the hands and back; nine frames in the air each way, the hands stay
    n = "groiners"; X = .17; HANDS = {"flat_palm_r": PIN, "flat_palm_l": PIN}; BACKZ = -1.285; WRISTS = side("flat_palm", X, .006, 0); SQ = {**side("heel", .32, .03, -.19), **side("ball", .398, .004, -.095)}; SOLED = {"sole_r": UP, "sole_l": UP}
    def groin(k, root, bow, leg, foot, toes, turn, hip, feet, hold, faces, reach=90, knee=None, **more):
        pose(f"{n}_{k}", None, {**FLAT, "root": {"flexion": root}, **back(bow), "neck": {"flexion": -10 if root < 65 else -6}, "upper_arm": {"flexion": reach, "abduction": 0, "rotation": -30}, "forearm": {"flexion": 3}, "radius": {"supination": -137}, "hand": {"flexion": -88},
             "thigh": {"flexion": leg[0], "abduction": leg[1], "rotation": leg[2]}, "shin": {"flexion": leg[3], "rotation": turn}, "foot": {"dorsiflexion": foot}, "toes": {"extension": toes}}, hold=hold, reach=[])
        G[f"{n}_{k}"] = {"free": {**ARM, "root": ["flexion"], **LEG}, "spread": .04, "palms": 30, "soles": 45, "bones": 40, "limits": 2, "margin": 3, "floor": .5, "sink": 3, "even": True, "spots": {**HIPMID, **TIPS}, "within": {"root": 10, "thigh": 25, "shin": 25, "foot": 20, "toes": 20, "forearm": 6, **more.pop("within", {})}, "faces": {**PALMS, **faces},
            "points": {**WRISTS, **feet, **({"hipmid": [0, *hip]} if hip else {}), **(side("knee", *knee) if knee else {})}, "bone": {**ahead(2), **more.pop("bone", {})}, **more}
    groin("top", 71, 0, (0, 3, -20, 2), 13, 60, 0, None, side("ball", .10, .002, BACKZ), {**HANDS, "ball": PIN}, TOES, 71, within={"thigh": 12}, bone=two("upper_arm", "hand", 0, -1, 0))
    groin("dip", 74, 4, (22, 6, -8, 36), 20, 52, 0, (.40, None), side("ball", .10, .002, BACKZ), {**HANDS, "ball": PIN}, TOES, 74); again(n + "_part", n + "_dip", HANDS)
    groin("air0", 77, 6, (28, 7, -5, 48), 18, 34, 0, (.44, None), side("ball", .11, .06, -1.25), HANDS, {}, 78)
    groin("air00", 75, 3, (14, 5, -12, 24), 18, 44, 0, (.43, None), side("ball", .10, .075, -1.275), HANDS, {}, 76)
    groin("air1", 80, 12, (62, 17, 3, 88), 14, 12, -4, (.505, None), side("ball", .19, .15, -.90), HANDS, {}, 82)
    groin("air2", 76, 22, (100, 30, 10, 116), 14, 8, -8, (.525, None), side("ball", .27, .16, -.58), HANDS, {}, 82)
    groin("air3", 56, 34, (126, 46, 24, 116), 14, 4, -8, (.505, None), side("ball", .345, .12, -.42), HANDS, {}, 76, margin=8)
    groin("air4", 50, 36, (130, 48, 26, 112), 16, 2, -8, (.455, None), {**side("heel", .31, .125, -.28), **side("ball", .385, .11, -.185)}, HANDS, {}, 76, margin=6)
    for k, root, bow, leg, hip in (("land", 42, 40, (136, 52, 29, 112), .385),): groin(k, root, bow, leg, 24, 0, -8, (hip, None), SQ, {**HANDS, "heel": PIN, "ball": PIN}, SOLED, 76, within={"root": 16}, margin=7)
    again(n + "_front", n + "_land", {**HANDS, "heel": PIN, "ball": PIN}); again(n + "_go", n + "_land", HANDS); again(n + "_back", n + "_top", {**HANDS, "ball": fl}); again(n + "_start", n + "_top", {"flat_palm": fl, "ball": fl})
    run(n, [(0, "start"), (.2, "top"), (.5, "dip"), (.5333, "part"), (.5667, "air0", 1), (.6333, "air1", 1), (.7067, "air2", 1), (.7667, "air3", 1), (.8067, "air4", 1), (.8433, "land"), (1.05, "front"), (1.5, "front"), (1.7, "front"), (1.73, "go", 1), (1.76, "air4", 1), (1.8, "air3", 1), (1.86, "air2", 1), (1.94, "air1", 1), (2.0, "air00", 1), (2.0667, "back"), (2.2, "top"), (2.6, "top")], 1.3, nopin=True)
