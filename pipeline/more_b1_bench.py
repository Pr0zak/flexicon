"""Bench, seat and wall: split squat with the rear foot on a bench, spider curl, seated shrug, twist with a dumbbell, wall sit."""

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, between, there, arms, bench = (L[k] for k in ("pose", "clip", "between", "there", "arms", "bench"))
    FEET, FLAT, ARMS, LEGS3B, UP, BOTH, SIDE, SIT, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "BOTH", "SIDE", "SIT", "fl"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    SOLES = {"sole_r": UP, "sole_l": UP}; HIPMID = {"hipmid": ["pelvis", [0, 0, 0]]}; IN = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}

    # ---- seated shrug: at the end of a flat bench, the arms hang beside it; only the shoulders rise
    bench("shrug_bench", -.31, 1.10, .42, .28)
    pose("seated_shrug_low", "bar_grip", {"root": {"flexion": 2}, "thigh": {"flexion": 86, "abduction": 8, "rotation": 5}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}, **SIDE}, setup="shrug_bench", hold=SIT, reach=["thigh"])
    pose("seated_shrug_top", "seated_shrug_low", {"scapula": {"elevation": 23}})
    arms("seated_shrug_low", [.31, -1, .0], [.28, -1, .10], [-1, 0, 0]); arms("seated_shrug_top", [.38, -1, .0], [.35, -1, .10], [-1, 0, 0])
    clip("seated_shrug", [(0, "seated_shrug_low"), (.3, "seated_shrug_low"), (1.2, "seated_shrug_top"), (1.9, "seated_shrug_top"), (3.0, "seated_shrug_low")], 1.55, BOTH, loop=True, setup="shrug_bench")

    # ---- spider curl: chest on a bench at 45 degrees, the thighs on both sides of it, knees bent and the toes on the floor; the upper arms hang straight down and stay there
    pose("spider_curl_low", "bar_grip", {**P["chest_low"]["angles"], "root": {"flexion": 45}, "thigh": {"flexion": 61.6, "abduction": 17.1, "rotation": 10.1}, "shin": {"flexion": 88.7, "rotation": -28}, "foot": {"dorsiflexion": 37, "inversion": 33}, "toes": {"extension": 43}, "upper_arm": {"flexion": 46, "abduction": 4}, "radius": {"supination": -15}, "scapula": {"protraction": 8}}, hold={"ball": fl})
    for k, bend in (("half", 78), ("top", 128)): pose(f"spider_curl_{k}", "spider_curl_low", {"upper_arm": {"flexion": 50, "abduction": 5, "rotation": 4}, "forearm": {"flexion": bend}})
    for k, ua, fa, palm in (("low", [.14, -1, .05], [.16, -1, .14], [-.28, 0, .96]), ("half", [.14, -1, .10], [.14, -.12, 1], [-.28, .96, .12]), ("top", [.14, -1, .14], [.10, .66, .75], [-.28, .72, -.63])):
        arms(f"spider_curl_{k}", ua, fa, palm, palms=12, limits=1, margin=4, within={"hand": 20}, spots={"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}, meet={"bar_r>hub_r": [.2, 0, 0], "bar_l>hub_l": [-.2, 0, 0]})
    clip("spider_curl", [(0, "spider_curl_low"), (.3, "spider_curl_low"), (.95, "spider_curl_half", 1), (1.6, "spider_curl_top"), (1.9, "spider_curl_top"), (2.8, "spider_curl_half", 1), (3.6, "spider_curl_low")], 1.75, BOTH, loop=True)
    M["spider_curl"]["slopes"] = [{"tilt": 45, "size": [.26, .07, .62], "on": L["BACK"], "along": -.06}]

    # ---- split squat, the top of the left foot on a bench behind: the hips go straight down until the rear knee is near the floor
    F = .163; B = F - .78; TOPS = .42  # the front heel, the toes of the rear foot, the height of the bench
    SETUPS["split_bench"] = {"props": [{"id": "pad", "kind": "box", "at": [0, TOPS - .035, B - .056], "size": [1.10, .07, .28], "finish": "rubber", "edge": .02}] + [
        {"id": f"{k}_{i}", "kind": "box", "at": [x, h, B - .056], "size": size, "finish": "steel", "edge": .005} for i, x in (("a", .43), ("b", -.43)) for k, h, size in (("leg", (TOPS - .07) / 2, [.05, TOPS - .07, .05]), ("foot", .02, [.06, .04, .34]))]}
    ON = {"heel_r": fl, "ball_r": fl}; ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    for n, lean, hr, kr, ar, hl, kl, al, y, z in (("top", 4, 10, 10, 4, -12, 78, -45, .865, -.06), ("q0", 5, 21, 21, 5, -12, 80, -42, .815, -.10), ("q1", 7, 36, 36, 7, -12, 84, -38, .76, -.145), ("half", 9, 62, 62, 9, -10, 92, -27, .665, -.21), ("q3", 11, 82, 82, 11, -6, 100, -19, .56, -.25), ("low", 12, 98, 96, 12, -2, 108, -13, .478, -.285)):
        k = "bulgarian_split_squat_" + n; t = __import__("math").tan(lean / 57.3)
        pose(k, "bar_grip", {"root": {"flexion": lean}, "neck": {"flexion": -lean / 2}, "thigh_r": {"flexion": hr, "abduction": 1, "rotation": 4}, "shin_r": {"flexion": kr}, "foot_r": {"dorsiflexion": ar},
             "thigh_l": {"flexion": hl, "abduction": 1}, "shin_l": {"flexion": kl}, "foot_l": {"dorsiflexion": al}, "toes_l": {"extension": -10}, **SIDE}, setup="split_bench", hold=ON, reach=[])
        G[k] = {"free": {**ARMS, **ONE("r"), **ONE("l"), "root": ["flexion"]}, "within": {"root": 4, "forearm": 12, "thigh": 30, "shin": 30, "foot_l": 14}, "spread": .03, "bones": 50, "palms": 25, "soles": 40,
                "spots": {"hips": ["thigh_r", [0, 0, 0]]}, "points": {"heel_r": [-.09, 0, F], "ball_r": [-.125, 0, None], "hips": [-.083, y, F + .024 + z], "ball_l": [.10, TOPS + .054, B]},
                "faces": {**IN, "sole_r": UP}, "bone": {**two("upper_arm", "forearm", .25, -1, 0), **two("forearm", "hand", .22, -1, .08), "spine_01>neck_01": [0, 1, t]}}
    path = [(.3, "top"), (.62, "q0", 1), (.9, "q1", 1), (1.3, "half", 1), (1.8, "q3", 1), (2.3, "low")]
    clip("bulgarian_split_squat", [(0, "bulgarian_split_squat_top")] + [(t, "bulgarian_split_squat_" + p, *w) for t, p, *w in path + [(round(4.9 - t, 2), p, *w) for t, p, *w in path[::-1]]], 2.45, BOTH, loop=True, setup="split_bench")

    # ---- twist with one dumbbell: leaning back, knees bent, feet off the floor; the trunk turns and takes the dumbbell, held out on long arms, past either knee
    PLACES["hip"] = {"joint": "pelvis", "at": [-.0873, -.0435, .0419]}; PIN = {"pin": True}  # as in the sitting poses: the hip joints stay where they are
    HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}
    SHARE = {"spine_01": 2.5, "spine_02": 3.5, "spine_03": 5.5, "spine_04": 16, "spine_05": 12.5}  # a full turn of the trunk to one side, over the vertebrae
    for n, turn, hand, abd, rot in (("mid", 0, [.07, .65, .23], 6, -20), ("half_r", -.55, None, 0, -20), ("half_l", .55, None, 0, -20), ("r", -1, [-.28, .52, .17], 0, -20), ("l", 1, [.28, .52, .17], 0, -20)):
        k = "dumbbell_russian_twist_" + n; m = (turn > 0) - (turn < 0)
        pose(k, None, {**FLAT, "root": {"flexion": -43}, **{j: {"flexion": 2, "rotation": v * turn} for j, v in SHARE.items()}, "neck_01": {"flexion": 6, "rotation": 6 * turn}, "neck_02": {"flexion": 6, "rotation": 8 * turn}, "head": {"flexion": 4, "rotation": 8 * turn},
             "thigh": {"flexion": 91, "abduction": 1}, "shin": {"flexion": 78}, "foot": {"dorsiflexion": -4}, "upper_arm": {"flexion": 50, "abduction": abd, "rotation": rot}, "forearm": {"flexion": 36}, "radius": {"supination": -60}, "hand": {"flexion": -40}}, hold={"hip": PIN})
        if hand is None: hand = [.16 * m, .63, .215]
        x = abs(hand[0]) if n == "mid" else .07; at = [0 if n == "mid" else hand[0], *hand[1:]]
        c, s = __import__("math").cos(turn * .9), __import__("math").sin(turn * .9)  # the hands turn with the chest
        G[k] = {"free": {**ARMS, "hand": ["flexion", "deviation"], "scapula": ["protraction"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"]}, "spread": .03, "palms": 25, "bones": 40, "trunk": 1, "clear": 8, "limits": .5, "within": {"scapula": 16, "thigh": 15, "shin": 15}, "spots": HIPS,
                "points": {**side("hip", .0873, .089, 0), "flat_palm_r": [at[0] - x * c, at[1], at[2] + x * s], "flat_palm_l": [at[0] + x * c, at[1], at[2] - x * s]},
                "faces": {"palm_face": [.8 * c, 1, -.8 * s], "palm_face_l": [-.8 * c, 1, .8 * s]}, "bone": {**two("thigh", "shin", .08, 1, 1), **two("shin", "foot", -.03, -.62, 1)}}
    N = "dumbbell_russian_twist_"; P[N + "start"] = {**P[N + "mid"], "hold": {"seat": fl}}; G[N + "start"] = G[N + "mid"]
    clip("dumbbell_russian_twist", [(0, N + "start"), (.2, N + "mid"), (.7, N + "half_r", 1), (1.2, N + "r"), (1.4, N + "r"), (1.9, N + "half_r", 1), (2.35, N + "mid", 1), (2.8, N + "half_l", 1), (3.3, N + "l"), (3.5, N + "l"), (4.0, N + "half_l", 1), (4.5, N + "mid")], 1.3, ["both"], loop=True, nopin=True); M["dumbbell_russian_twist"]["size"] = .25

    # ---- wall sit: the back slides down a wall until the knees are bent to a right angle over the ankles, and stays there
    WALL = -.026; HEEL = .475
    SETUPS["wall"] = {"props": [{"id": "wall", "kind": "box", "at": [0, .85, WALL - .03], "size": [1.10, 1.70, .06], "finish": "wood", "edge": .005}]}
    for n, y in (("top", .735), ("q1", .665), ("half", .595), ("q3", .525), ("low", .465)):
        k = "wall_sit_" + n; u = (.735 - y) / .27
        pose(k, None, {**FLAT, "root": {"flexion": 0}, "thigh": {"flexion": 42 + 46 * u, "abduction": 1, "rotation": 4}, "shin": {"flexion": 22 + 66 * u}, "foot": {"dorsiflexion": -20 + 20 * u}, "upper_arm": {"flexion": 2, "abduction": 6}, "forearm": {"flexion": 6}, "radius": {"supination": -85}}, setup="wall", hold=FEET, reach=[])
        G[k] = {"free": {**ARMS, **LEGS3B}, "soles": 40, "bones": 40, "palms": 15, "spread": .04, "spots": HIPS, "points": {**side("heel", .125, 0, HEEL), **side("ball", .165, 0, None), **side("knee", .105, None, None), **side("hip", None, y, .079)}, "faces": {**IN, **SOLES}, "bone": two("upper_arm", "hand", .22, -1, .04)}
    w = [(0, "top"), (.5, "top"), (1.0, "q1", 1), (1.5, "half", 1), (2.0, "q3", 1), (2.6, "low"), (5.0, "low")]
    clip("wall_sit", [(t, "wall_sit_" + p, *q) for t, p, *q in w], 3.8, setup="wall")
