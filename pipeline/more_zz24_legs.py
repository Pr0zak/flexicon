"""Corrections to three dumbbell exercises, made after everything else is defined: it has to be loaded last, hence the name."""
from copy import deepcopy


def add(L):
    P, G = L["P"], L["G"]
    def knees(n, keys):
        """Where the knees are in pose n_<key>, metres from the middle, + to the left: (right, left), None: leave it."""
        for k, xs in keys.items():
            g = G[f"{n}_{k}"] = deepcopy(G[f"{n}_{k}"])
            for s, x in zip("rl", xs):
                if x is not None: g["points"]["knee_" + s] = [x, None, None]

    # ---- farmer's walk: the knee of each leg stays within 2 cm of the line from hip to ankle
    n = "farmers_walk"
    for s, xs in (("r", {0: -0.076, 1: -0.076, 2: -0.074, 3: -0.074, 4: -0.074, 5: -0.073, 6: -0.07, 7: -0.069, 8: -0.069, 9: -0.069, 10: -0.074, 11: -0.08, 12: -0.082, 13: -0.084, 14: -0.086, 15: -0.089, 16: -0.09, 19: -0.091, 20: -0.089, 21: -0.088, 22: -0.086, 23: -0.084, 24: -0.084, 25: -0.083, 26: -0.08, 27: -0.08, 28: -0.081, 29: -0.08, 30: -0.073, 36: -0.083, 37: -0.085, 38: -0.087, 39: -0.088, 40: -0.091}),
                  ("l", {8: 0.084, 9: 0.082, 10: 0.08, 11: 0.077, 12: 0.076, 13: 0.074, 14: 0.073, 15: 0.074, 16: 0.074, 17: 0.071, 18: 0.063, 23: 0.07, 24: 0.072, 25: 0.074, 26: 0.076, 27: 0.077, 28: 0.08, 31: 0.082, 32: 0.082, 33: 0.081, 34: 0.079, 35: 0.077, 36: 0.074, 37: 0.074, 38: 0.071, 39: 0.071, 40: 0.071, 41: 0.07, 42: 0.066, 43: 0.063, 44: 0.062})):
        for k, x in xs.items(): knees(n, {k: (x, None) if s == "r" else (None, x)})
    for k in (10, 11, 12):  # where the foot changes, the solver starts from a bent front leg
        P[f"{n}_{k}"] = deepcopy(P[f"{n}_{k}"]); P[f"{n}_{k}"]["angles"].update(thigh_r={"flexion": 31}, shin_r={"flexion": 35})

    # ---- walking lunge: deeper, with the rear heel lower, and no knee locked while standing
    n = "dumbbell_walking_lunge"; BACK = {"stand": .025, "shift": .038, "peel": .022, "lift": .018}  # the hips stay over the feet
    for k, y, up in (("stand", .906, None), ("shift", .906, None), ("peel", .906, None), ("lift", .906, None), ("reach", .890, None), ("past", .895, None), ("half", .685, .100), ("q3", .592, .104), ("low", .535, .105), ("u1", .592, .104), ("u2", .680, .100)):
        g = G[f"{n}_{k}"] = deepcopy(G[f"{n}_{k}"]); q = g["points"]; h = q.get("hipmid", [0 if k == "stand" else None, None, None]); q["hipmid"] = [h[0], y, h[2]]; g["spots"] = {**g["spots"], "hipmid": g["spots"].get("hipmid", ["pelvis", [0, 0, 0]])}
        for x in {"stand": "rl", "shift": "rl", "peel": "l", "lift": "l"}.get(k, ""): q["knee_" + x] = [-.102 if x == "r" else .102, None, .12]  # bent a little, the knees would go inwards
        if k in BACK: q["hipmid"][2] = BACK[k]
        for x in {"stand": "rl", "shift": "rl", "peel": "l", "lift": "l", "past": "r"}.get(k, ""): P[f"{n}_{k}"] = deepcopy(P[f"{n}_{k}"]); P[f"{n}_{k}"]["angles"].update({f"thigh_{x}": {"flexion": 14, "abduction": 1, "rotation": 4}, f"shin_{x}": {"flexion": 25}, f"foot_{x}": {"dorsiflexion": 11}})
        if k == "reach": q["ball_r"] = [-.125, .080, None]  # the toes clear of the floor
        if k == "past": q["hipmid"][2] = .72; q["knee_r"] = [-.108, None, .80]; g["com"] = [None, None]  # over the foot that stands, not behind it
        if up: q["heel_l"] = [q["heel_l"][0], up, q["heel_l"][2]]

    # ---- Turkish get-up: from the forearm to the knee the back stays nearly straight, the supporting elbow bent to about 115 degrees, and the eyes stay on the weight. Only these poses are found again, from the old ones.
    n = "dumbbell_turkish_get_up_"
    HEEL, BALL, PALM, ELBOW = [.069, .002, -.353], [.049, 0, -.215], [.739, 0, -.852], [.560, .050, -1.078]  # right foot, left hand, left elbow on the floor
    AHEAD, TIP = [.1655, .0088, .1672], ["toes_r", [0, -.014, .4]]  # a place 40 cm in front of the right toes: the foot keeps its direction, so that hand and left foot come down where they left
    FINGERS = [0.325, -.058, 0.944]  # where the fingers of the hand on the floor point
    LEFT = {"heel_l": [.650, .016, -.102], "ball_l": [.700, .115, -.026]}  # the straight left leg
    KNEE = {"knee_l": [.285, .091, -.788], "ball_l": [.096, .043, -1.110], "heel_l": [.039, .173, -1.166]}
    PALM_R = {13: [-.31, 0, .95], 14: [-.96, 0, .26], 15: [-.98, 0, .19], 16: [-.99, 0, .12], 17: [-1, 0, .03], 20: [.58, 0, .81], 21: [.22, 0, .97]}  # the dumbbell turns with the arm as before
    KNEE_R = {1.5: .069, 7: .085, 9: .095, 10: .112, 12: .114, 13: .096, 14: .106, 15: .100, 16: .096, 17: .097}  # the right knee stays over its foot
    TOES_L = {14: [-.831, .437, .343], 15: [-.505, .631, .589], 16: [-.234, .883, .408], 17: [-.452, .892, -.013]}  # the top of the left toes while the leg goes under
    LEG = {7: (60, 24, -22), 9: (48, 27, -26), 10: (38, 32, -30), 12: (60, 16, -35)}  # the straight left leg does not roll
    FORE = {10: [.26, -.82, .51], 12: [.30, -.82, .49]}  # the forearm, where the hand would bend too far to the side
    AXES = ["flexion", "side_bend", "rotation"]
    # key: trunk from the hips to the shoulders, line from the left to the right shoulder, direction of the eyes, hips, places of the left leg, left elbow (None: it finds its own bend)
    NEW = {
        "1b": ((.115, .10, -.988), (-.988, .065, -.142), (-.02, .99, -.02), [.164, .147, None], LEFT, None),
        2: ((.25, .42, -.87), (-.91, .36, -.21), (-.15, .95, .15), [.160, .105, None], LEFT, None),
        3: ((.42, .555, -.715), (-.82, .56, -.14), (-.20, .95, .15), [.172, .108, -.785], LEFT, None),
        4: ((.58, .62, -.53), (-.72, .69, -.04), (-.25, .95, .10), [.180, .110, -.772], LEFT, None),
        6: ((.33, .80, -.50), (-.80, .59, -.06), (-.25, .95, .15), [.179, .100, None], LEFT, None),
        7: ((.42, .78, -.46), (-.86, .51, 0), (-.25, .93, .25), [.179, .102, -.775], LEFT, 66),
        9: ((.50, .66, -.52), (-.72, .69, -.10), (-.35, .90, .20), [.190, .210, -.745], LEFT, 67),
        10: ((.66, .54, -.48), (-.60, .79, -.10), (-.45, .88, .15), [.200, .305, -.728], LEFT, 64),
        12: ((.71, .52, -.45), (-.52, .84, -.12), (-.45, .88, .15), [None, None, -0.74], {"ball_l": [.675, .123, -.112], "heel_l": [.592, .038, -.180], "knee_l": [.443, None, None]}, 63),
        13: ((.79, .52, -.31), (-.42, .90, -.10), (-.50, .86, .15), [None, None, -0.76], {"ball_l": [.427, .114, -.390], "heel_l": [.300, .085, -.458], "knee_l": [.340, None, None]}, 62),
        14: ((.84, .51, -.17), (-.40, .91, .10), (-.50, .86, .15), [None, None, -0.8], {"ball_l": [.289, .107, -.735], "heel_l": [.182, .143, -.827], "knee_l": [.198, .330, None]}, 62),
        15: ((.86, .49, -.07), (-.42, .87, .25), (-.50, .86, .20), None, {"ball_l": [.166, .079, -1.010], "heel_l": [.127, .219, -1.032], "knee_l": [.020, .175, None]}, 62),
        16: ((.87, .48, .00), (-.42, .87, .25), (-.50, .86, .20), None, {"ball_l": [.086, .050, -1.095], "heel_l": [.071, .199, -1.112], "knee_l": [.125, .112, None]}, 62),
        17: ((.87, .48, .04), (-.42, .87, .25), (-.50, .86, .20), None, KNEE, 64),
        19: ((.64, .76, .06), (-.55, .78, .30), (-.25, .75, .60), [.155, .515, -.870], {"knee_l": [.282, .091, -.792], "ball_l": [.116, .036, -1.119]}, None),
        20: ((.33, .94, .07), (-.80, .55, .20), (-.05, .40, .90), [.159, .518, -.803], {"knee_l": [.284, .097, -.788], "ball_l": [.198, .053, -1.142]}, None),
        21: ((.09, .99, .04), (-.97, .20, .07), (0, .15, 1), [.162, .520, -.777], {"knee_l": [.276, .098, -.781], "ball_l": [.268, .030, -1.188]}, None),
    }
    # lying: only the left arm is found again, with the hand turned as it stays in the whole lift; a hand on the floor keeps the direction it was put down with
    lie = deepcopy(P[n + "u1"]["angles"])
    for side in "ud":
        for q in "01": P[f"{n}{side}{q}"] = {**P[f"{n}{side}{q}"], "angles": lie}; G[f"{n}{side}{q}"] = {"same": n + "u1"}
    G[n + "u1"] = {"free": {"upper_arm_l": AXES[:1] + ["abduction", "rotation"], "forearm_l": ["flexion"], "radius_l": ["supination"], "hand_l": ["flexion", "deviation"]}, "spread": .03, "bones": 40, "palms": 60, "limits": 2, "margin": 3,
                   "floor": 1.5, "sink": 3, "spots": {"ahead_r": TIP}, "points": {"heel_r": HEEL, "ball_r": BALL, "ahead_r": AHEAD, **deepcopy(LEFT), "flat_palm_l": [PALM[0], .004, PALM[2]]}, "faces": {"palm_face_l": [-0.043, -.994, -0.104]}, "bone": {"upper_arm_l>forearm_l": [0.66, -0.22, 0.718], "forearm_l>hand_l": [0.573, -0.124, 0.81], "hand_l>middle_01_l": FINGERS}}
    for side in "ud": P[f"{n}{side}1b"] = deepcopy(P[f"{n}{side}2"])  # one more pose between lying and leaning on the arm
    for name, (trunk, chest, eyes, hips, left, bend) in NEW.items():
        m = f"{n}u{name}"; k = 1.5 if name == "1b" else name; a = deepcopy(P[m]["angles"])
        for j in range(1, 6):
            s = a[f"spine_0{j}"] = {**a.get(f"spine_0{j}", {})}; s["flexion"] = round(s.get("flexion", 0) * .25, 1)  # the back was rounded, and hollow on the knee
        if bend is not None: a["forearm_l"] = {"flexion": bend}
        if k in LEG: a["thigh_l"] = dict(zip(("flexion", "abduction", "rotation"), LEG[k])); a["foot_l"] = {"dorsiflexion": -20, "inversion": -9}
        g = {"free": {"root": AXES, **{f"spine_0{j}": AXES for j in range(1, 6)}, "neck_01": AXES, "neck_02": AXES, "head": AXES, "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes_l": ["extension"],
                      "upper_arm": ["flexion", "abduction", "rotation"], "scapula": ["protraction", "elevation"], "radius_l": ["supination"], "hand_l": ["flexion", "deviation"], "forearm_l": ["flexion"]},
             "within": {"spine_01": 5, "spine_02": 5, "spine_03": 5, "spine_04": 6, "spine_05": 6, "scapula": 12, **({"forearm_l": 6} if bend else {}), **({"thigh_l": 20, "foot_l": 14} if k in LEG else {})}, "spread": .03, "bones": 60 if k < 7 or k > 17 else 35, "palms": 60, "soles": 150, "limits": 5 if k in (7, 9, 10, 12) else 2, "margin": 3 if k < 7 or k > 17 else 5, "floor": 1.5, "sink": 3,
             "spots": {"ahead_r": TIP, "hipmid": ["pelvis", [0, -.044, .042]], "knee_l": ["shin_l", [0, 0, 0]], "elbow_l": ["forearm_l", [0, 0, 0]], "nose": ["head", [0, 0, .1]], "skull": ["head", [0, 0, 0]]},
             "points": {"heel_r": HEEL, "ball_r": BALL, "ahead_r": AHEAD, **deepcopy(left)}, "faces": {"palm_face": PALM_R.get(k, [0, 0, 1]), "sole_r": [.002, 1, -.023], **({"sole_l": [-.489, .649, -.583]} if k < 7 else {}), **({"toes_l": TOES_L[k]} if k in TOES_L else {})},
             "bone": {"spine_01>neck_01": list(trunk), "upper_arm_l>upper_arm_r": list(chest), "upper_arm_r>hand_r": [0, 1, 0]}}
        d = sum(x * x for x in eyes) ** .5; g["meet"] = {"nose>skull": [round(.1 * x / d, 4) for x in eyes]}
        if hips: g["points"]["hipmid"] = hips
        if k <= 17: g["points"]["flat_palm_l"] = PALM; g["faces"]["palm_face_l"] = [-0.043, -.994, -0.104]; g["bone"]["hand_l>middle_01_l"] = FINGERS
        if k in KNEE_R: g["points"]["knee_r"] = [KNEE_R[k], None, None]; g["spots"]["knee_r"] = ["shin_r", [0, 0, 0]]
        if bend: g["bone"]["forearm_l>hand_l"] = FORE.get(k, [.20, -.82, .53])  # the elbow behind the hand, away from the fingers
        if k in (3, 4): g["points"]["elbow_l"] = ELBOW
        if k == 2: g["trunk"] = .1  # asking for the trunk once makes the solver work on several poses at once
        for side in "ud":
            for q in (name, *({4: [5], 7: [8], 10: [11], 17: [18]}.get(k, []))):
                P[f"{n}{side}{q}"] = {**P[f"{n}{side}{q}"], "angles": a}; G[f"{n}{side}{q}"] = {"same": m}
        G[m] = g
    keys, later = [], 0
    for t, k, *w in L["C"][n[:-1]]["keys"]:  # the stop on the forearm lasts a quarter of a second longer, up and down
        if k[len(n):] in ("u5", "d4"): later += .25
        if k[len(n):] == "d1": keys.append((round(t + later - .3, 2), n + "d1b", 1))
        keys.append((round(t + later, 2), k, *w))
        if k[len(n):] == "u1": keys.append((round(t + later + .3, 2), n + "u1b", 1))
    L["C"][n[:-1]] = {**L["C"][n[:-1]], "keys": keys}; L["M"][n[:-1]] = {**L["M"][n[:-1]], "mid": round(L["M"][n[:-1]]["mid"] + .25, 2)}
