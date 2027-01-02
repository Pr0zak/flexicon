"""Presses and raises with dumbbells: Z press, one-arm press, scaption, halo, Tate press, incline fly."""

def add(L):
    P, G = (L[k] for k in ("P", "G"))
    pose, clip, there, arms, back = (L[k] for k in ("pose", "clip", "there", "arms", "back"))
    FEET, FLAT, LEGS, BOTH, OUT, LIE, SIT, LEAN, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "BOTH", "OUT", "LIE", "SIT", "LEAN", "fl")); ARMS = L["ARMS"]
    fingers, GRIP = L["fingers"], L["GRIP"]
    ENDS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    def aim(n, ua, fa, palm, bar, sides="rl", spots={}, meet={}, **more):  # bar: where the little-finger end of the handle points (x away from the middle)
        h = .2 / sum(v * v for v in bar) ** .5; q = sum(v * v for v in palm) ** .5; palm = [.96 * p / q + 1.4 * h * b for p, b in zip(palm, bar)]  # the handle lies a little across the palm
        turn = {f"bar_{x}>hub_{x}": [h * bar[0] * (1 if x == "l" else -1), h * bar[1], h * bar[2]] for x in sides}
        arms(n, ua, fa, palm, sides="rl", **{"palms": 12, "limits": 1, "margin": 4, "spots": {**ENDS, **spots}, "meet": {**turn, **meet}, **more})
        if sides == "r":
            for k, v in (("bone", "upper_arm_l>forearm_l"), ("bone", "forearm_l>hand_l"), ("faces", "palm_face_l")): G[n][k].pop(v)
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}

    # ---- Z press: sitting on the floor with straight legs, palms to each other, from the shoulders to straight arms
    n = "dumbbell_z_press_"
    for m, a, ua, fa in (("low", arm(40, 20, 15, 130, -50), [.50, -.80, .42], [.02, 1, .02]), ("half", arm(85, 25, 15, 90, -55), [.55, .10, .75], [.02, 1, -.02]), ("top", arm(165, 10, 10, 6, -85), [.14, 1, .02], [.03, 1, .0])):
        pose(n + m, "bar_grip", {"root": {"flexion": 2}, **back(2), "thigh": {"flexion": 88.7, "abduction": 7.5, "rotation": -4}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": 2}, **a}, hold={"seat": fl, "heel": fl})
        aim(n + m, ua, fa, [-1, 0, 0], [0, 0, 1], within={"forearm": 12 if m != "top" else 3})
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (1.0, n + "half", 1), (1.7, n + "top"), (2.1, n + "top"), (2.9, n + "half", 1), (3.7, n + "low")], 1.9, BOTH, loop=True)

    # ---- one-arm press: the right arm presses with the palm forward, the left hand rests on the hip
    n = "single_arm_press_"
    for m, a, ua, fa in (("low", arm(10, 52, 60, 136, -150), [.60, -.76, .26], [.06, 1, .10]), ("half", arm(40, 105, 65, 82, -150), [.90, .16, .38], [-.50, .85, -.13]), ("top", arm(35, 152, 70, 24, -150), [.24, .97, .07], [-.18, 1, -.05])):
        pose(n + m, None, {**fingers("r", GRIP), **fingers("l", FLAT), **LEGS, **{f"{j}_r": v for j, v in a.items()}, "upper_arm_l": {"flexion": -20, "abduction": 42, "rotation": -20}, "forearm_l": {"flexion": 85}, "radius_l": {"supination": -90}, "hand_l": {"flexion": -40}}, hold=FEET, reach=["thigh"])
        aim(n + m, ua, fa, [0, 0, 1], [1, 0, 0], sides="r", spots={"crest": ["pelvis", [.155, .075, .03]]}, meet={"flat_palm_l>crest": [0, 0, 0]})
        G[n + m]["faces"]["palm_face_l"] = [-1, -.2, 0]; G[n + m]["bone"]["upper_arm_l>forearm_l"] = [.72, -.62, -.30]
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (1.0, n + "half", 1), (1.7, n + "top"), (2.1, n + "top"), (2.9, n + "half", 1), (3.7, n + "low")], 1.9, ["r"], loop=True)

    # ---- scaption: both arms rise 35 degrees in front of the line of the shoulders, thumbs up, to shoulder height
    n = "scaption_"
    for m, a, ua, fa, palm, bar in (("low", arm(2, 4, 0, 8, -85, -6), *OUT, [0, 0, -1]), ("half", arm(25, 42, 40, 8, -85), [.60, -.70, .40], [.58, -.68, .44], [-.57, 0, .82], [-.57, -.70, -.40]), ("top", arm(45, 84, 70, 8, -85), [.82, .0, .57], [.79, .02, .61], [-.57, 0, .82], [0, -1, 0])):
        pose(n + m, "bar_grip", {**LEGS, **a}, hold=FEET, reach=["thigh"]); aim(n + m, ua, fa, palm, bar, palms=25, within={"forearm": 8})
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (1.0, n + "half", 1), (1.7, n + "top"), (2.1, n + "top"), (3.3, n + "half", 1), (4.5, n + "low")], 1.9, BOTH, loop=True)

    # ---- Tate press: on the flat bench, palms to the feet, the elbows out; they bend until the thumb ends of the dumbbells are over the chest
    n = "tate_press_"
    for m, a, ua, fa, bar, palm in (("top", arm(90, -6, 0, 16, -150), [.17, 1, -.04], [-.14, 1, .0], [1, 0, 0], [0, 0, 1]), ("mid", arm(80, 20, -45, 60, -150), [.48, .87, .16], [-.44, .90, .0], [.95, .30, 0], [0, 0, 1]), ("q3", arm(72, 30, -50, 90, -150), [.70, .67, .26], [-.62, .78, -.02], [.88, .47, 0], [0, 0, 1]), ("low", arm(64, 38, -60, 115, -150), [.82, .47, .33], [-.77, .63, -.05], [.82, .57, 0], [0, 0, 1])):
        pose(n + m, "bar_grip", {**LIE, **a}, setup="long_bench", hold={"mid_back": {"prop": "pad"}, **FEET}, reach=["thigh"]); x = .141 if m == "top" else .161; aim(n + m, ua, fa, palm, bar, points={"hub_r": [-x, None, None], "hub_l": [x, None, None]})  # the inner ends stay a little apart
    # above the chest: the handles held as in the bench press, the upper arms close to upright
    P[n + "top"]["angles"] = {**P[n + "top"]["angles"], "upper_arm": {"flexion": 90, "abduction": -7}, "forearm": {"flexion": 12}, "scapula": {"protraction": 4}}
    L["arms"](n + "top", [.12, 1, .02], [-.12, 1, -.02], [.28, 0, .96], **{**L["HANDLES"], "points": {"hub_r": [-.147, None, None], "hub_l": [.147, None, None]}})
    clip(n[:-1], [(0, n + "top"), (.3, n + "top"), (.85, n + "mid", 1), (1.3, n + "q3", 1), (1.9, n + "low"), (2.3, n + "low")], 2.1, BOTH, setup="long_bench")

    # ---- incline fly: the bench of the incline press; the arms open from above the shoulders to the sides, elbows a little bent, palms to each other
    L["bench"]("seat_35", -.47, .36, .42, .34); n = "incline_fly_"; BENCH = {**{k: v for k, v in P["incline_low"]["angles"].items() if k in ("shin", "foot")}, "neck": {"flexion": -.2}, "root": {"flexion": -65}, "thigh": {"flexion": 27, "abduction": 20, "rotation": 8}, "shin": {"flexion": 84}, "foot": {"dorsiflexion": -14}}
    def along(f):  # the handle runs from head to foot along the sloped body, square to the forearm; the palm faces in and up
        r = sum(v * v for v in f) ** .5; f = [v / r for v in f]; t = [0, -.50, .866]; d = sum(a * b for a, b in zip(t, f)); b = [a - d * c for a, c in zip(t, f)]; r = sum(v * v for v in b) ** .5; b = [v / r for v in b]
        return [b[1] * f[2] - b[2] * f[1], b[2] * f[0] - b[0] * f[2], b[0] * f[1] - b[1] * f[0]], b
    for m, a, ua, fa, palm in (("top", {**arm(132, -7, -90, 26, -5), "scapula": {"protraction": 4}}, [.22, 1, -.15], [-.24, 1, -.17], [-1, -.24, 0]), ("mid", {**arm(115, 45, -80, 24, 0), "scapula": {"protraction": -2}}, [.75, .66, -.08], [.386, .923, -.15], [-.923, .386, 0]), ("low", {**arm(75, 85, -60, 24, 5), "scapula": {"protraction": -8}}, [1, -.03, .09], [.90, .43, -.04], [-.43, .90, 0])):
        pose(n + m, "bar_grip", {**BENCH, **a}, setup="seat_35", hold=SIT, reach=["thigh"]); aim(n + m, ua, fa, *along(fa), within={"hand": 20})
    there(n[:-1], n + "top", n + "low", t=(.3, 1.8, 2.2), mid=n + "mid", bells=BOTH, setup="seat_35", slopes=[{**LEAN[0], "tilt": -35}])

    # ---- halo: one upright dumbbell held by its top plate in both palms, from the chest up to the face, once round the head by the right side, then once by the left.
    # Found as one path, for the solver alone gives neighbouring moments different arm positions: eleven steps from the face to behind the head, then the start at the chest. The way round the left side is the mirror image.
    n = "dumbbell_halo_"; J = (("scapula", "elevation"), ("upper_arm", "flexion"), ("upper_arm", "abduction"), ("upper_arm", "rotation"), ("forearm", "flexion"), ("radius", "supination"), ("hand", "flexion"), ("hand", "deviation"))
    PATH = (  # right arm, left arm
        ((-2, 81, 2, -38, 80, -61, -62, -15), (-2, 81, 2, -38, 80, -61, -62, -15)),
        ((-2, 84, 6, -26, 79, -51, -49, -16), (5, 92, 0, -50, 76, -76, -72, -15)),
        ((-2, 89, 9, -16, 79, -47, -40, -16), (12, 104, -4, -58, 72, -91, -78, -14)),
        ((-2, 98, 13, -10, 78, -47, -35, -14), (14, 119, -8, -64, 67, -102, -79, -14)),
        ((-2, 112, 16, -7, 75, -51, -32, -10), (16, 137, -9, -69, 62, -108, -79, -14)),
        ((3, 129, 18, -9, 70, -56, -30, -6), (16, 156, -7, -76, 55, -130, -84, 7)),
        ((0, 138, 16, -10, 68, -56, -31, -10), (16, 171, -4, -76, 59, -94, -68, -16)),
        ((4, 149, 15, -12, 68, -62, -32, -8), (15, 173, -4, -64, 60, -91, -60, -14)),
        ((6, 156, 13, -15, 74, -71, -34, -3), (16, 171, -2, -50, 68, -94, -51, -6)),
        ((3, 161, 9, -20, 84, -86, -36, 8), (14, 168, 2, -38, 83, -100, -42, 8)),
        ((2, 165, 4, -27, 92, -100, -36, 18), (2, 165, 4, -27, 92, -100, -36, 18)),
        ((-2, 45, 4, -37, 101, -53, -62, -13), (-2, 45, 4, -37, 101, -53, -62, -13)),
    )
    CUPPED = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 14), (2, 22), (3, 12))}
    def held(name, r, l):
        a = {}
        for x, v in (("r", r), ("l", l)):
            for (j, d), q in zip(J, v): a.setdefault(f"{j}_{x}", {})[d] = q
        pose(name, None, {**CUPPED, **LEGS, "neck": {"flexion": -4}, **a}, hold=FEET, reach=["thigh"])
    PALM = {"pal_r": ["hand_r", [-.0015, -.0361, .0323]], "pal_l": ["hand_l", [.0015, -.0361, .0323]], "out_r": ["hand_r", [.0309, .0159, .2227]], "out_l": ["hand_l", [-.0309, .0159, .2227]]}  # the middle of each flat palm, and a point 0.2 m in front of it
    ROUND = (  # close round the head, rising from the mouth in front to the back of the head: the middle between the palms, and the line from the right one to the left one
        ((0, 1.46, .41), (1, 0, 0)), ((-.08, 1.475, .40), (1, 0, .15)), ((-.165, 1.50, .36), (1, .03, .35)), ((-.235, 1.53, .29), (1, .06, .60)), ((-.275, 1.565, .20), (1, .08, .80)), ((-.28, 1.595, .10), (1, .08, .75)),
        ((-.24, 1.615, .005), (1, .08, .55)), ((-.18, 1.625, -.07), (1, .05, .35)), ((-.115, 1.625, -.12), (1, .03, .20)), ((-.055, 1.625, -.145), (1, 0, .10)), ((0, 1.625, -.15), (1, 0, 0)))
    for i, ((r, l), (mid, line)) in enumerate(zip(PATH[:11], ROUND)):
        held(f"{n}{i}", r, l); held(f"{n}{i}_back", l, r); q = sum(v * v for v in line) ** .5; line = [v / q for v in line]; out = lambda s: [round(.2 * (s * v + .42 * (k == 1)) / 1.085, 4) for k, v in enumerate(line)]
        G[f"{n}{i}"] = {"free": {**ARMS, "scapula": ["elevation"]}, "within": {"scapula": 10}, "spread": .05, "limits": 1, "margin": 4, "trunk": .6, "clear": 25, "even": i in (0, 10), "spots": PALM, "points": {"pal_r": [round(m - .078 * v, 4) for m, v in zip(mid, line)], "pal_l": [round(m + .078 * v, 4) for m, v in zip(mid, line)]}, "meet": {"out_r>pal_r": out(1), "out_l>pal_l": out(-1)}}
        G[f"{n}{i}_back"] = {"mirror": f"{n}{i}"}
    held(n + "chest", *PATH[11]); STEP = .22
    turn = [*[f"{n}{i}" for i in range(11)], *[f"{n}{i}_back" for i in range(9, 0, -1)]]  # by the right side to behind the head, and on by the left
    clip(n[:-1], [(0, n + "chest"), (.3, n + "chest"), *[(round(1.1 + STEP * i, 2), p, 1) for i, p in enumerate([*turn, *[n + "0"], *turn[:0:-1], n + "0"])], (round(1.9 + STEP * 40, 2), n + "chest")], round(1.1 + STEP * 5, 2), ["both"], loop=True)
