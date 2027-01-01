"""Dumbbell work: floor press with one arm, sit-up, Cossack squat and side plank with a dumbbell, man maker."""
import math

def add(L):
    P, C, G, M, PLACES = (L[k] for k in ("P", "C", "G", "M", "PLACES"))
    pose, clip, there = (L[k] for k in ("pose", "clip", "there"))
    FEET, FLAT, ARMS, LEGS3B, UP, BOTH, CUP, GRIP, LOW, NOD, fingers, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "BOTH", "CUP", "GRIP", "LOW", "NOD", "fingers", "fl"))
    PIN = {"pin": True}; SOLES = {"sole_r": UP, "sole_l": UP}; HIPMID = {"hipmid": ["pelvis", [0, 0, 0]]}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    HANDLE = {f"{k}_{x}": [f"hand_{x}", [m * o[0], *o[1:]]] for x, m in (("r", 1), ("l", -1)) for k, o in (("handle", [-.0247, -.0639, .0456]), ("end", [.0724, -.0409, .0518]))}  # the middle of the handle, and a place 10 cm along it on the little finger's side

    # ---- floor press with the right arm: as the floor press with two dumbbells, the left hand on the belly
    i = "single_arm_floor_press"
    LYING = {"root": {"flexion": -91}, "neck": {"flexion": 2}, "spine": {"flexion": 2}, "thigh": {"flexion": 43, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 110, "rotation": -20}, "foot": {"dorsiflexion": -23}}
    REST = {"upper_arm_l": {"flexion": 2, "abduction": 24, "rotation": 30}, "forearm_l": {"flexion": 70}, "radius_l": {"supination": -110}}
    for n, arm, ua, fa in (("low", {"upper_arm_r": {"flexion": -8, "abduction": 50}, "forearm_r": {"flexion": 88}, "scapula_r": {"protraction": -6}}, [-.72, -.22, .66], [0, 1, 0]),
                           ("top", {"upper_arm_r": {"flexion": 90, "abduction": -7}, "forearm_r": {"flexion": 7}, "scapula_r": {"protraction": 4}}, [-.12, 1, .05], [.02, 1, .02])):
        pose(f"{i}_{n}", None, {**fingers("r", GRIP), **fingers("l", FLAT), **LYING, **REST, **arm, "radius_r": {"supination": -150}}, hold={"upper_back": fl, **FEET}, reach=["thigh"])
        G[f"{i}_{n}"] = {"free": ARMS, "spread": .015, "bones": 70, "palms": 25, "spots": {"belly": ["spine_02", [.075, .0, .112]]}, "meet": {"flat_palm_l>belly": [0, 0, 0]}, "faces": {"palm_face": [0, 0, 1], "palm_face_l": [0, -1, 0]},
                         "bone": {"upper_arm_r>forearm_r": ua, "forearm_r>hand_r": fa, "upper_arm_l>forearm_l": [.55, -.24, .80]}}
    there(i, i + "_low", i + "_top", bells=["r"])

    # ---- sit-up with the dumbbell across the chest, a hand on each end of it; the legs and the way up are those of the sit-up
    i = "dumbbell_sit_up"; BENT = {"thigh": {"flexion": 45, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 88, "rotation": -20}, "foot": {"dorsiflexion": -42}}
    FOOT = ["heel_r", "heel_l", "ball_r", "ball_l", "knee_r", "knee_l"]; BX, BY, BZ = .137, .065, .228; WRAP = {f"{f}_0{j}_{x}": {"flexion": v} for f in ("index", "middle", "ring", "little") for j, v in ((1, 22), (2, 34), (3, 20)) for x in "rl"}
    def curled(n, root, spine, nod, thigh, on={"body": fl}):
        k = f"{i}_{n}"; first = n == "low"
        pose(k, None, {**BENT, **WRAP, "upper_arm": {"flexion": 20, "abduction": 14, "rotation": 0}, "forearm": {"flexion": 110}, "radius": {"supination": -85}, "root": {"flexion": root}, **{f"spine_0{j + 1}": {"flexion": f} for j, f in enumerate(spine)}, **NOD(nod), "thigh": {**BENT["thigh"], "flexion": thigh}}, hold={**on, **FEET}, reach=["thigh"])
        rest = {"rump": [None, .001, None]} if "seat" not in on else side("seat", None, 0, None)
        a = math.radians(root + sum(spine)); front, up = (-math.sin(a), math.cos(a)), (math.cos(a), math.sin(a))  # the chest's front and the way to the head, as (y, z)
        G[k] = {"free": {**LEGS3B, **ARMS}, "spread": .03, "even": True, "spots": {"rump": ["pelvis", [-.0593, -.0258, -.0587]], "bell_r": ["spine_05", [-BX, BY, BZ]], "bell_l": ["spine_05", [BX, BY, BZ]]}, "faces": {**SOLES, "palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, "soles": 15, "palms": 20, "limits": .5, "margin": 4, "within": {"upper_arm": 50, "radius": 70},
                "meet": {"flat_palm_r>bell_r": [0, 0, 0], "flat_palm_l>bell_l": [0, 0, 0]}, "bone": two("upper_arm", "forearm", .45, *[.25 * p - q for p, q in zip(front, up)]), "bones": 20,
                **({"points": {**side("heel", .13, .002, 0), **side("ball", .15, 0, None), **side("knee", .135, None, None), **rest}} if first else {"like": [i + "_low", FOOT], "points": rest})}
    for q in (("low", -96, (5, 2, 0, 0, 0), 2, 48), ("off", -97, (5, 3, 1, 6, 6), 7, 50), ("q1", -101, (9, 4, 3, 15, 15), 13, 54), ("q2", -88, (17, 17, 17, 14, 14), 18, 60, LOW), ("mid", -66, (17, 17, 17, 14, 14), 12, 70, LOW), ("q3", -38, (12, 12, 12, 10, 9), 6, 95, LOW), ("top", -22, (11, 11, 11, 8, 7), 3, 110, {"seat": fl})): curled(*q)
    clip(i, [(t, f"{i}_{k}", *w) for t, k, *w in ((0, "low"), (.3, "low"), (.6, "off", 1), (.9, "q1", 1), (1.2, "q2", 1), (1.5, "mid", 1), (1.9, "q3", 1), (2.4, "top"), (2.8, "top"), (3.4, "q3", 1), (3.9, "mid", 1), (4.3, "q2", 1), (4.7, "q1", 1), (5.1, "off", 1), (5.6, "low"))], 2.6, [{"joint": "spine_05", "at": [0, BY, BZ], "axis": [1, 0, 0]}], loop=True, nopin=True)

    # ---- Cossack squat with an upright dumbbell at the chest: the feet and hips of the one without a weight, the arms of the goblet squat
    i = "dumbbell_cossack_squat"; H = .42; FLOORED = [0, 1, -.0145]; PLACES["b11_over_r"] = {"joint": "foot_r", "at": [0, .40, 0]}
    wide = {"heel_r": [-H, .002, 0], "ball_r": [-H - .092, 0, .102]}; left = {"heel_l": [H, .002, -.07], "ball_l": [H + .092, 0, .032]}; ONH = {"heel_r": PIN, "ball_r": PIN, "heel_l": fl}
    leg = lambda a, b, c, ab, rot, inv=0: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b}, "foot": {"dorsiflexion": c, "inversion": inv}}
    def key(n, hold, tip, right, lft, points, flat, com, hips, straight, **more):
        k = f"{i}_{n}"; pose(k, None, {**CUP, "root": {"flexion": tip}, "neck": {"flexion": -tip / 3}, **one(right, "r"), **one(lft, "l")}, hold=hold, reach=[])
        G[k] = {"spread": .03, "bones": 50, "soles": 100, "palms": 35, "free": {**ARMS, **LEGS3B, **{f"shin_{x}": ["flexion"] for x in straight}, "root": ["flexion", "side_bend"]}, "within": {"foot": 36, "shin": 30, "thigh": 40, "root": 10, "upper_arm": 50, "forearm": 40, **{f"shin_{x}": 4 for x in straight}},
                "spots": {**HIPMID, "chest_r": ["spine_05", [-.085, .07, .252]], "chest_l": ["spine_05", [.085, .07, .252]]}, "meet": {"flat_palm_r>chest_r": [0, 0, 0], "flat_palm_l>chest_l": [0, 0, 0]}, "points": {**points, "hipmid": hips}, "faces": {"palm_face": [.8, 1, tip / 110], "palm_face_l": [-.8, 1, tip / 110], **{f: FLOORED for f in flat}},
                "bone": {**two("upper_arm", "forearm", .45, -1, .35 + tip / 140), "spine_01>neck_01": [0, math.cos(math.radians(tip)), math.sin(math.radians(tip))], **more.pop("bone", {})}, "com": com, **more}
    s = leg(3, 4, 2, 26, 18, -18); key("stand", FEET, 2, s, s, {**wide, **left}, ("sole_r", "sole_l"), [0, .06], [0, None, None], "rl")
    P[i + "_go"] = {**P[i + "_stand"], "hold": ONH}; G[i + "_go"] = {"same": i + "_stand"}
    for m, tip, a, b, c, ab, hl, hips, toe, turn in (("q1", 14, 40, 42, 16, 28, 34, [-.17, None, None], (.082, .03, .105), 36), ("half", 27, 78, 80, 28, 34, 48, [-.30, None, None], (.064, .06, .104), 42), ("q3", 36, 106, 112, 34, 36, 62, [-.37, None, None], (.046, .085, .097), 47), ("low", 41, 128, 134, 36, 34, 72, [-.385, None, None], (.035, .10, .09), 52)):
        key(m, ONH, tip, leg(a, b, c, ab, 12), leg(tip * .8, 3, 2, hl, turn), {**wide, "heel_l": [H, round(toe[1] * .11, 3), -.07], "ball_l": [H + toe[0], round(toe[1] * 1.11, 3), round(toe[2] - .07, 3)]}, ("sole_r",), [None, .07], hips, "l", weigh=2.5, limits=.5, margin=5, bone={"thigh_r>shin_r": [-.36, -.13, 1]} if m == "low" else {})
    clip(i, [(t, f"{i}_{k}", *w) for t, k, *w in ((0, "stand"), (.3, "go"), (.95, "q1", 1), (1.5, "half", 1), (2.0, "q3", 1), (2.5, "low"), (2.9, "low"), (3.4, "q3", 1), (3.9, "half", 1), (4.45, "q1", 1), (5.1, "go"))], 2.7, ["both"], loop=True, nopin=True)

    # ---- side plank on the right forearm and the outer edge of the right foot; the left hand holds a dumbbell on the upper hip
    i = "dumbbell_side_plank"; PLACES["b11_edge_r"] = {"joint": "foot_r", "at": [-.0609, -.0564, .0425]}; PLACES["b11_arm_r"] = {"joint": "forearm_r", "at": [0, -.05, -.034], "region": ["forearm_r", "forearm_ease1_r", "radius_r", "radius_ease1_r"], "within": .06}
    def prop(n, tilt, bend, hips, right, lft, line):
        k = f"{i}_{n}"; first = n == "top"
        pose(k, None, {**fingers("r", FLAT), **fingers("l", GRIP), "root": {"side_bend": -tilt}, **{f"spine_0{j + 1}": {"side_bend": v * bend} for j, v in enumerate((.1, .2, .25, .25, .2))}, "thigh_r": {"flexion": 2, "abduction": right}, "thigh_l": {"flexion": 2, "abduction": lft}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": 0},
             "upper_arm_r": {"flexion": 0, "abduction": 80}, "forearm_r": {"flexion": 90}, "radius_r": {"supination": -80}, "upper_arm_l": {"flexion": -12, "abduction": 26}, "forearm_l": {"flexion": 62}, "radius_l": {"supination": -85}}, hold={"b11_arm_r": fl, "foot_edge_r": fl, "b11_edge_r": PIN}, reach=[])
        G[k] = {"free": {**one({"upper_arm": ARMS["upper_arm"], "forearm": ["flexion"], "radius": ["supination"]}, "r"), **one(ARMS, "l"), "root": ["flexion", "side_bend"], "spine": ["side_bend"], "thigh": ["flexion", "abduction"], "foot": ["inversion"], "scapula_r": ["elevation"]}, "spread": .05, "palms": 10, "bones": 40, "limits": .5,
                "spots": {**HIPMID, **HANDLE, "elbow_r": ["forearm_r", [0, 0, 0]], "bell": ["pelvis", [.225, -.03, .03]], "back_end": ["pelvis", [.225, -.03, -.07]]}, "meet": {"handle_l>bell": [0, 0, 0], "end_l>back_end": [0, 0, 0], "instep_l>instep_r": [.012, .078, 0]},
                "within": {"root": 12, "spine_01": 2, "spine_02": 3, "spine_03": 4, "spine_04": 4, "spine_05": 3, "scapula_r": 8, "thigh_r": 14, "thigh_l": 25}, "soles": 30, "com": [None, .035], "weigh": 3, "faces": {"palm_face": [1, 0, 0], "sole_r": [-.9, .44, 0]}, "bone": {"forearm_r>hand_r": [0, 0, 1], "thigh_r>foot_r": line, **({"upper_arm_r>forearm_r": [0, -1, -.1]} if first else {})},
                **({"points": {"hipmid": [None, hips, None], "elbow_r": [None, .034, -.06], "foot_edge_r": [0, 0, 0]}} if first else {"like": [i + "_top", ["elbow_r", "foot_edge_r"]], "points": {"hipmid": [None, hips, None]}})}
    prop("low", 80, 30, .178, -4, 4, [1, -.05, 0]); prop("mid", 77, 14, .25, -2, 2, [1, -.13, 0]); prop("top", 75, 0, .33, 0, 0, [1, -.20, 0])
    P[i + "_go"] = {**P[i + "_low"], "hold": {"b11_arm_r": fl, "foot_edge_r": fl}}; G[i + "_go"] = {"same": i + "_low"}
    clip(i, [(t, f"{i}_{k}", *w) for t, k, *w in ((0, "go"), (.4, "low"), (1.1, "mid", 1), (1.9, "top"), (4.3, "top"), (5.1, "mid", 1), (5.9, "low"))], 3, ["l"], loop=True, nopin=True)

    # ---- man maker: a push-up with the hands on two dumbbells, a row with each arm, the feet jump in, the dumbbells come to the shoulders in a squat, then up and overhead; down the same way and the feet jump back
    # the heels are at 0, the dumbbells lie ahead of the toes, the balls of the feet in the plank are far behind
    i = "man_maker"; X, Z, W, B, FX = .235, .45, .17, .215, .25; back, WIDE, S, other = (L[k] for k in ("back", "WIDE", "S", "other"))
    PLACES.update({f"b11_end_{x}": {"joint": HANDLE["end_" + x][0], "at": HANDLE["end_" + x][1]} for x in "rl"})
    HANDS = lambda *xs: {k: PIN for x in xs for k in (f"palm_{x}", f"b11_end_{x}")}; BALLS = {"ball_r": PIN, "ball_l": PIN}; STOOD = {"heel_r": PIN, "heel_l": PIN, **BALLS}
    TOES = {"toes_r": UP, "toes_l": UP}; ALONG = {"palm_face": [1, 0, -.28], "palm_face_l": [-1, 0, -.28]}; INWARD = {"palm_face": [1, 0, .28], "palm_face_l": [-1, 0, .28]}
    stance = {**side("heel", W, .002, 0), **side("ball", B, 0, .1315)}; MIDDLE = {"middle": ["pelvis", [0, 0, 0]]}; CHEST = {"chest": ["spine_05", [0, -.108, .172]]}
    bells = lambda x, y, z, tilt=0: {**side("handle", x, y, z), **side("end", x, y + .1 * math.sin(math.radians(tilt)), z - .1 * math.cos(math.radians(tilt)))}
    DOWN2 = bells(X, .058, Z); CLOSED = {**fingers("r", GRIP), **fingers("l", GRIP)}; LEGS6 = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    def mm(n, angles, hold, points, faces, within={}, free={}, spots={}, **goal):
        pose(f"{i}_{n}", None, {**CLOSED, **angles}, hold=hold, reach=["upper_arm"] if n in ("plank", "half", "low") else ["thigh"] if hold == STOOD else [])
        G[f"{i}_{n}"] = {"free": {**ARMS, "root": ["flexion"], **LEGS6, **free}, "spread": .01 if "handle_r" in points and "chest" not in points else .04, "palms": 12 if "handle_r" in points and "chest" not in points else 20, "soles": 40, "bones": 40, "limits": .7, "margin": 3, "even": True, "spots": {**HANDLE, **MIDDLE, **CHEST, **spots}, "within": {"root": 12, "thigh": 30, "shin": 25, "forearm": 20, **within}, "faces": faces, "points": points, **goal}
    def again(a, b, hold): P[f"{i}_{a}"] = {**P[f"{i}_{b}"], "hold": hold, "reach": ["thigh"] if hold == STOOD else []}; G[f"{i}_{a}"] = {"same": f"{i}_{b}"}
    # the plank on the dumbbells, the push-up and the rows
    PL = {"root": {"flexion": 65.5}, **back(1), **NOD(-6), "scapula": {"protraction": 6.7, "elevation": -2.3}, "upper_arm": {"flexion": 67, "abduction": 0, "rotation": -14}, "forearm": {"flexion": -4}, "radius": {"supination": -79}, "hand": {"flexion": -2, "deviation": -10}, "thigh": {"flexion": -1, "abduction": 14, "rotation": -36}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": 14, "inversion": 9}, "toes": {"extension": 59}}
    TB = {"toes": ["extension"], "shin": []}; ON4 = {**BALLS, **HANDS("r", "l")}; REAR = ["ball_r", "ball_l"]
    PALMS2 = {"palm_r": PIN, "palm_l": PIN}; GRIPS = {**BALLS, **PALMS2}  # where the arms bend by themselves only one place on each hand is held
    mm("plank", PL, GRIPS, {**DOWN2, **side("ball", FX, 0, None)}, {**TOES, **ALONG}, {"forearm": 4, "thigh": 12}, TB, limits=.5, margin=5, floor=.6, bone=two("upper_arm", "hand", .05, -1, .02))
    mm("near", {**PL, "shin": {"flexion": 6}}, HANDS("r", "l"), {**DOWN2, **side("ball", FX, .03, -.765)}, {**TOES, **ALONG}, {"forearm": 4, "thigh": 12}, {"toes": ["extension"], "shin": ["flexion"]}, limits=.5, margin=5, bone=two("upper_arm", "hand", .05, -1, .02))  # just after the feet leave the floor and just before they land
    for n, root, arm, abd, bend, foot, chest, line in (("half", 74, 32, 8, 58, 20, .22, (.3, -.5, -.85)), ("low", 82, 0, 12, 100, 26, .085, (.3, .15, -1))):
        mm(n, {**PL, "root": {"flexion": root}, "upper_arm": {"flexion": arm, "abduction": abd, "rotation": -10}, "forearm": {"flexion": bend}, "foot": {"dorsiflexion": foot, "inversion": 9}}, GRIPS, {**DOWN2, "chest": [None, chest, None]}, {**TOES, **ALONG}, {"forearm": 40, "thigh": 7}, TB, limits=2, floor=.5, sink=4, like=[i + "_plank", REAR], bone=two("upper_arm", "forearm", *line))
    RFREE = {**ARMS, "root": ["flexion", "side_bend", "rotation"], "thigh": ["flexion", "abduction", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"], "scapula_r": ["protraction"]}
    LEFT = {"handle_l": DOWN2["handle_l"], "end_l": DOWN2["end_l"]}; RIGHT = {"handle_r": DOWN2["handle_r"], "end_r": DOWN2["end_r"]}
    def row(k, hold, arm, elbow, goal, com, turn=0, **more):
        pose(f"{i}_{k}_r", None, S({**CLOSED, **PL, **back(1, turn), "upper_arm_r": arm, "forearm_r": {"flexion": elbow}, **more.pop("draft", {})}), hold=hold, reach=[])
        G[f"{i}_{k}_r"] = {"free": RFREE, "limits": .5, "margin": 5, "floor": .6, "spread": .05, "palms": 15, "bones": 30, "trunk": 1, "clear": 8, "within": {"root": 5, "thigh": 7, "foot": 10, "forearm_l": 4, "scapula_r": 9}, "spots": HANDLE, "faces": {**TOES, **ALONG}, "points": {**LEFT, **goal}, "like": [i + "_plank", REAR], "com": com, "weigh": 2, **more}
        other(f"{i}_{k}")
    hand = lambda x, y, z: {"handle_r": [-x, y, Z + z], "end_r": [-x, y, Z + z - .1]}
    for k, h in (("set", ON4), ("free", {**BALLS, **HANDS("l")})): row(k, h, PL["upper_arm"], -4, RIGHT, [.09, None], within={"root": 5, "thigh": 7, "foot": 10, "forearm": 4, "scapula_r": 9})
    FREE = {**BALLS, **HANDS("l")}
    row("lift", FREE, {"flexion": 45, "abduction": 8}, 38, hand(.25, .15, -.06), [.10, None], turn=-1); row("pull", FREE, {"flexion": 12, "abduction": 10}, 72, hand(.255, .26, -.16), [.10, None], turn=-2)
    row("top", FREE, {"flexion": -22, "abduction": 10}, 88, hand(.255, .36, -.25), [.10, None], turn=-3, bone={"upper_arm_r>forearm_r": [-.16, .12, -1], "forearm_r>hand_r": [-.03, -1, .02]}, draft={"scapula_r": {"protraction": -10}})
    # the feet jump in and out; the hands stay on the dumbbells
    legs = lambda a, b, c, t=0, ab=6, rot=10, turn=0: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b, "rotation": turn}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    thighs = lambda x, y: two("thigh", "shin", x, y, 1); STRAIGHT = {"upper_arm": {"flexion": 82, "abduction": 0, "rotation": -14}, "forearm": {"flexion": 5}, "radius": {"supination": -79}}
    mm("squat", {"root": {"flexion": 70}, **back(16), "neck": {"flexion": -14}, **legs(130, 100, 30, ab=20, rot=10, turn=-20), **STRAIGHT}, {**FEET, **HANDS("r", "l")}, {**stance, **DOWN2, "middle": [0, .58, None], **side("knee", .19, None, None)}, {**SOLES, **ALONG}, {"forearm": 16, "root": 20, "thigh": 40}, trunk=.3, clear=24, bones=10, soles=80)
    again("leave", "squat", HANDS("r", "l")); again("up", "squat", STOOD); again("set", "squat", STOOD); again("land", "plank", {"ball": fl, **HANDS("r", "l")}); again("plank_go", "plank", HANDS("r", "l"))
    for n, root, th, sh, ft, tt, ab, bx, by, bz, hip in (("air_0", 84, 124, 94, 20, 20, 18, B, .055, .1315, (.63, None)), ("air_a", 86, 114, 104, 0, 15, 12, .22, .11, -.10, (.68, -.07)), ("air_b", 82, 84, 88, -4, 20, 8, .235, .13, -.46, (.61, -.07)), ("air_m", 77, 46, 58, 10, 32, 9, .24, .14, -.57, (.59, None)), ("air_c", 71, 18, 32, 20, 46, 10, .245, .105, -.65, (.505, None))):
        mm(n, {"root": {"flexion": root}, **(back(30) if th > 99 else {}), "neck": {"flexion": -8}, **legs(th, sh, ft, tt, ab, 5), **STRAIGHT, "upper_arm": {"flexion": root, "abduction": 0, "rotation": -14}}, HANDS("r", "l"), {**DOWN2, **side("ball", bx, by, bz), **(side("heel", W, by, 0) if n == "air_0" else {}), "middle": [0, *hip]}, {**ALONG, **(TOES if n == "air_c" else {})}, {"root": 16, "forearm": 14, "shin": 24, "thigh": 24, "foot": 20, "toes": 20}, {"toes": ["extension"], **({} if n == "air_0" else {"shin": ["flexion"]})}, floor=.5, sink=2, limits=2, margin=6)
    # the dumbbells leave the floor, pass outside the knees and come up to the shoulders
    HUNG = {"radius": {"supination": -85}, "forearm": {"flexion": 5}}; trunk = lambda t: {"spine_01>neck_01": [0, math.cos(math.radians(t)), math.sin(math.radians(t))]}
    mm("bend", {"root": {"flexion": 50}, "neck": {"flexion": -12}, **legs(104, 88, 32, ab=20, rot=17, turn=-16), **HUNG, "upper_arm": {"flexion": 52, "abduction": 12}}, STOOD, {**stance, **bells(.30, .26, .25)}, {**SOLES, **ALONG}, com=[None, .09], bone={**thighs(.30, -.55), **trunk(50)}, trunk=.3, clear=24)
    mm("hang", {"root": {"flexion": 24}, "neck": {"flexion": -5}, **legs(44, 32, 10, ab=10, rot=12, turn=-5), **HUNG, "upper_arm": {"flexion": 25, "abduction": 12}}, STOOD, stance, {**SOLES, "palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, {"forearm": 5}, com=[None, .08], bone={**thighs(.25, -1.9), **trunk(24), **two("upper_arm", "hand", .34, -1, .06)})
    mm("haul", {"root": {"flexion": 5}, **legs(8, 8, 2, ab=8, rot=12), "upper_arm": {"flexion": 4, "abduction": 18}, "forearm": {"flexion": 50}, "radius": {"supination": -85}, "scapula": {"elevation": 10}}, STOOD, stance, {**SOLES, "palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, {"forearm": 15}, com=[None, .08], bone={**trunk(5), **two("upper_arm", "forearm", .50, -1, -.05), **two("forearm", "hand", .12, -.75, .75)})
    def lean(v, d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return [v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c]
    REST_AT = {"tip_r": ["hand_r", [-.1291, -.0886, .0389]], "tip_l": ["hand_l", [.1291, -.0886, .0389]], "sh_r": ["upper_arm_r", [0, 0, 0]], "sh_l": ["upper_arm_l", [0, 0, 0]]}
    for n, tip, th, sh, ft, ab, line in (("stand", 2, 6, 4, 3, 10, None), ("50", 12, 58, 58, 20, 18, [.47, -1, 1]), ("85", 23, 88, 96, 32, 24, [.44, -.42, 1]), ("deep", 31, 118, 120, 33, 20, [.54, -.02, 1])):  # squat with the dumbbells on the shoulders, as in the thruster
        x, y, z = lean([0, .105, .045], tip)
        mm(n, {"root": {"flexion": tip}, "neck": {"flexion": -tip / 3}, "thigh": {"flexion": th, "abduction": ab, "rotation": 17}, "shin": {"flexion": sh, "rotation": -16 if line else 0}, "foot": {"dorsiflexion": ft}, "upper_arm": {"flexion": 34, "abduction": 4, "rotation": 16}, "forearm": {"flexion": 130}, "radius": {"supination": -64}, "hand": {"deviation": 8}}, STOOD, stance, {**SOLES, **INWARD}, {"root": 8, "forearm": 10, "hand": 23, "radius": 45}, spots=REST_AT, meet={"tip_r>sh_r": [-x, y, z], "tip_l>sh_l": [x, y, z]}, com=[None, .075], weigh=2, bones=30, palms=25, bone={**trunk(tip), **two("upper_arm", "forearm", *lean([.20, -.80, .60], tip)), **two("forearm", "hand", *lean([.10, .95, -.16], tip)), **(thighs(*[v / line[2] for v in line[:2]]) if line else {})})
        G[f"{i}_{n}"] |= {"limits": .7, "margin": 4}
    for n, draft, ua, fa in (("press", {"upper_arm": {"flexion": 88, "abduction": 16}, "forearm": {"flexion": 92}}, [.42, .05, .90], [.02, 1, -.06]), ("top", {"upper_arm": {"flexion": 168, "abduction": 8}, "forearm": {"flexion": 6}, "scapula": {"elevation": 8}}, [.14, 1, .04], [.03, 1, 0])):
        mm(n, {"root": {"flexion": 1}, **legs(4, 4, 1, ab=8, rot=15), "radius": {"supination": -85}, **draft}, STOOD, stance, {**SOLES, **INWARD}, {"root": 8}, com=[None, .075], bones=50, palms=25, bone={**trunk(1), **two("upper_arm", "forearm", *ua), **two("forearm", "hand", *fa)}); G[f"{i}_{n}"] |= {"limits": .5, "margin": 2}
    rows = lambda t, x: [(round(t + u, 2), f"{k}_{x}", *w) for u, k, *w in ((.3, "set"), (.35, "free"), (.62, "lift", 1), (.85, "pull", 1), (1.2, "top"), (1.4, "top"), (1.8, "pull", 1), (2.05, "lift", 1), (2.35, "free"), (2.4, "set"))]
    clip(i, [(t, f"{i}_{k}", *w) for t, k, *w in ((0, "plank"), (.2, "plank"), (.7, "half", 1), (1.15, "low"), (1.3, "low"), (1.75, "half", 1), (2.2, "plank"), *rows(2.2, "r"), (4.85, "plank"), *rows(4.85, "l"), (7.5, "plank"), (7.6, "plank_go"), (7.68, "near", 1), (7.78, "air_c", 1), (7.86, "air_m", 1), (7.94, "air_b", 1), (8.02, "air_a", 1), (8.1, "air_0", 1), (8.2, "squat"), (8.35, "squat"), (8.45, "up"), (8.8, "bend", 1), (9.1, "hang", 1), (9.4, "haul", 1), (9.8, "50", 1), (10.1, "85", 1), (10.45, "deep"), (10.55, "deep"), (10.9, "85", 1), (11.2, "50", 1), (11.5, "stand", 1), (11.8, "press", 1), (12.25, "top"), (12.65, "top"), (13.2, "press", 1), (13.7, "stand"), (13.85, "stand"), (14.3, "haul", 1), (14.65, "hang", 1), (15.05, "bend", 1), (15.5, "set"), (15.7, "leave"), (15.78, "air_0", 1), (15.89, "air_a", 1), (16.01, "air_b", 1), (16.1, "air_m", 1), (16.19, "air_c", 1), (16.32, "near", 1), (16.4, "land"), (16.6, "land"))], 12.45, BOTH, loop=True, nopin=True)
