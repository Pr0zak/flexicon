"""Standing work with dumbbells: squat, deadlift, sumo squat, upright row, overhead triceps extension, lunge."""

def add(L):
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip, between, there, arms, pair, onfeet = (L[k] for k in ("pose", "clip", "between", "there", "arms", "pair", "onfeet"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, BOTH, HANG, OUT, SIDE, STAND, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "HANG", "OUT", "SIDE", "STAND", "fl"))
    SQUAT = L["SQUAT"]
    def hang(w=.20, z=.0, palm=(-1, 0, 0)):  # both arms straight down from the shoulders, w further out at the hand
        b, f = {}, {}
        for x, m in (("r", -1), ("l", 1)):
            b |= {f"upper_arm_{x}>forearm_{x}": [m * w, -1, z], f"forearm_{x}>hand_{x}": [m * (w - .03), -1, z + .08]}; f["palm_face" if x == "r" else "palm_face_l"] = [m * palm[0], palm[1], palm[2]]
        return b, f
    def feet(half, toe): return {"heel_r": [-half, 0, 0], "heel_l": [half, 0, 0], "ball_r": [-half - toe, 0, None], "ball_l": [half + toe, 0, None]}
    SOLES = {"sole_r": UP, "sole_l": UP}

    # ---- dumbbell squat: the rig's own squat, a dumbbell hanging at each side
    DS = {"stand": SQUAT["squat_stand"], "50": {"thigh": {"flexion": 68}, "shin": {"flexion": 56, "rotation": -20}, "foot": {"dorsiflexion": 16}, "neck": {"flexion": -6}},
          "85": {"thigh": {"flexion": 100}, "shin": {"flexion": 88, "rotation": -27}, "foot": {"dorsiflexion": 22}, "neck": {"flexion": -10}}, "bottom": {"thigh": {"flexion": 112}, "shin": {"flexion": 100, "rotation": -27}, "foot": {"dorsiflexion": 24}, "neck": {"flexion": -13}}}
    for n, lean, w, ab, th in (("stand", 1, .24, 10, None), ("50", 22, .34, 17, -1.0), ("85", 32, .34, 23, -.42), ("bottom", 36, .33, 27, -.10)):
        k = "dsquat_" + n; legs = DS[n]; t = __import__("math").tan(lean / 57.3)
        pose(k, "bar_grip", {**legs, "root": {"flexion": lean}, "thigh": {**legs["thigh"], "abduction": ab, "rotation": 19}, **SIDE}, hold=FEET, reach=["thigh"])
        b, f = hang(w)
        if th is not None: b |= {"thigh_r>shin_r": [-.30, th, 1], "thigh_l>shin_l": [.30, th, 1]}
        G[k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 8, "forearm": 12}, "spread": .03, "bones": 50, "palms": 25, "soles": 40, "points": feet(.17, .045),
                "faces": {**f, **SOLES}, "bone": {**b, "spine_01>neck_01": [0, 1, t]}, "com": [None, .075]}
    clip("dumbbell_squat", [(0, "dsquat_stand"), (.3, "dsquat_stand"), (.95, "dsquat_50", 1), (1.5, "dsquat_85", 1), (2.2, "dsquat_bottom"), (2.5, "dsquat_bottom"), (3.0, "dsquat_85", 1), (3.4, "dsquat_50", 1), (4.0, "dsquat_stand")], 2.35, BOTH, loop=True)

    # ---- dumbbell deadlift: hips and knees bend together until the dumbbells are beside the shins near the floor, the back straight
    tan = lambda d: __import__("math").tan(d / 57.3)
    for n, t, shin, foot, w, y in (("top", 1, 4, 2, .24, None), ("mid", 27, 38, 11, .27, None), ("low", 50, 74, 21, .27, .21)):
        k = "dlift_" + n
        pose(k, "bar_grip", {"root": {"flexion": t}, "neck": {"flexion": -t / 4}, "thigh": {"flexion": t + shin - foot, "abduction": 5, "rotation": 5}, "shin": {"flexion": shin}, "foot": {"dorsiflexion": foot}, **SIDE}, hold=FEET, reach=["thigh"])
        b, f = hang(w)
        G[k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 8, "forearm": 12}, "spread": .03, "bones": 50, "palms": 25, "soles": 40,
                "points": {**feet(.11, .02), **({} if y is None else {"flat_palm_r": [None, y, None], "flat_palm_l": [None, y, None]})}, "faces": {**f, **SOLES}, "bone": {**b, "spine_01>neck_01": [0, 1, tan(t)]}, "com": [None, .075]}
    clip("dumbbell_deadlift", [(0, "dlift_top"), (.3, "dlift_top"), (1.3, "dlift_mid", 1), (2.3, "dlift_low"), (2.6, "dlift_low"), (3.4, "dlift_mid", 1), (4.2, "dlift_top")], 2.45, BOTH, loop=True)

    # ---- sumo squat: feet wide and turned out, one dumbbell hanging from both hands between the legs, its top plate on the palms
    for n, lean, fx, sh, ft, ab, th, az in (("stand", 2, 8, 6, 2, 22, None, .30), ("mid", 28, 62, 52, 14, 40, -1.0, .14), ("low", 37, 112, 90, 28, 46, -.28, .04)):
        k = "sumo_" + n
        pose(k, None, {**FLAT, "root": {"flexion": lean}, "neck": {"flexion": -lean / 2}, "thigh": {"flexion": fx, "abduction": ab, "rotation": 32}, "shin": {"flexion": sh, "rotation": -8}, "foot": {"dorsiflexion": ft},
             "upper_arm": {"flexion": 18 + lean, "abduction": -8, "rotation": -20}, "forearm": {"flexion": 4}, "radius": {"supination": -80}, "hand": {"flexion": 0}, "scapula": {"protraction": 10}}, hold=FEET, reach=["thigh"])
        b = {} if th is None else {"thigh_r>shin_r": [-.80 if n == "low" else -1.05, th, .60], "thigh_l>shin_l": [.80 if n == "low" else 1.05, th, .60]}
        for x, m in (("r", 1), ("l", -1)): b |= {f"upper_arm_{x}>forearm_{x}": [m * .17, -1, az], f"forearm_{x}>hand_{x}": [m * .22, -1, az + .04]}
        G[k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 8, "forearm": 10}, "spread": .03, "bones": 50, "palms": 12, "soles": 40,
                "points": {"heel_r": [-.26, 0, 0], "heel_l": [.26, 0, 0], "ball_r": [-.355, 0, None], "ball_l": [.355, 0, None], "flat_palm_r": [-.07, None, None], "flat_palm_l": [.07, None, None]},
                "faces": {"palm_face": [1, .25, 0], "palm_face_l": [-1, .25, 0], **SOLES}, "bone": {**b, "spine_01>neck_01": [0, 1, tan(lean)]}, "com": [None, .085]}
    clip("sumo_squat", [(0, "sumo_stand"), (.3, "sumo_stand"), (2.2, "sumo_low"), (2.6, "sumo_low"), (4.1, "sumo_stand")], 2.4, ["both"], loop=True)

    # ---- upright row: from the front of the thighs, palms back, the elbows lead up and out until the dumbbells are at the chest
    FRONT = L["FRONT"]
    pair("upright_row", {"upper_arm": {"flexion": 16, "abduction": 0}, "forearm": {"flexion": 10}, "radius": {"supination": -150}, "hand": {"flexion": 0}}, FRONT,
         {"upper_arm": {"flexion": 12, "abduction": 82, "rotation": -45}, "forearm": {"flexion": 104}, "scapula": {"elevation": 10}}, ([1, .16, .22], [-.80, -.52, .46], [0, -.25, -1]), times=(.3, 1.4, 1.8, 3.2))

    # ---- overhead triceps extension: one dumbbell hanging from both palms, lowered behind the head by bending the elbows only
    for n, bend, ua, fa, face, w in (("top", 8, [.10, 1, .02], [-.08, 1, -.04], [-.6, .8, 0], .085), ("mid", 70, [.14, 1, .06], [-.22, .30, -1], [-.55, .8, .25], .075), ("low", 125, [.17, 1, .10], [-.24, -.80, -1], [-.5, .7, .5], .07)):
        k = "tri_" + n
        pose(k, None, {**FLAT, **LEGS, "upper_arm": {"flexion": 168, "abduction": 8, "rotation": 0}, "forearm": {"flexion": bend}, "radius": {"supination": -90}, "hand": {"flexion": -50}}, hold=FEET, reach=["thigh"])
        G[k] = {"free": {**ARMS}, "spread": .03, "palms": 15, "bones": 50, "points": {"flat_palm_r": [-w, None, None], "flat_palm_l": [w, None, None]}, "faces": {"palm_face": [-face[0], *face[1:]], "palm_face_l": face},
                "bone": {"upper_arm_r>forearm_r": [-ua[0], *ua[1:]], "upper_arm_l>forearm_l": ua, "forearm_r>hand_r": [-fa[0], *fa[1:]], "forearm_l>hand_l": fa}}
    clip("triceps_extension", [(0, "tri_top"), (.3, "tri_top"), (1.1, "tri_mid", 1), (1.9, "tri_low"), (2.3, "tri_low"), (3.0, "tri_mid", 1), (3.7, "tri_top")], 2.1, ["both"], loop=True)

    # ---- lunge without the step (split stance): the right foot stays in front, the left on its ball behind; both knees bend to about a right angle.
    # A stepping foot would leave the figure on one pinned ball of a foot between the keys, where it turns freely.
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    SPLIT = {"heel_r": fl, "ball_r": fl}
    for n, legs, more, bone in (
        ("lunge_top", {"thigh_r": {"flexion": 34, "abduction": 3}, "shin_r": {"flexion": 28}, "foot_r": {"dorsiflexion": -4}, "thigh_l": {"flexion": -20, "abduction": 3}, "shin_l": {"flexion": 24}, "foot_l": {"dorsiflexion": 10}, "toes_l": {"extension": 50}},
         {}, {}),
        ("lunge_low", {"thigh_r": {"flexion": 94, "abduction": 3}, "shin_r": {"flexion": 92}, "foot_r": {"dorsiflexion": 2}, "thigh_l": {"flexion": -10, "abduction": 3}, "shin_l": {"flexion": 86}, "foot_l": {"dorsiflexion": 8}, "toes_l": {"extension": 62}},
         {"knee_l": [None, .10, None]}, {})):
        pose(n, "bar_grip", {"root": {"flexion": 2}, **legs, **SIDE}, hold=SPLIT, reach=["thigh_r"])
        hb, hf = hang(.25)
        G[n] = {"free": {**ARMS, **ONE("r"), **ONE("l"), "root": ["flexion"]}, "within": {"root": 8, "forearm": 12, "thigh_l": 24, "shin_r": 12, "shin_l": 30}, "spread": .03, "bones": 50, "palms": 25, "soles": 40,
                "points": {"heel_r": [-.10, 0, .80], "ball_r": [-.12, 0, None], "ball_l": [.11, .035, 0], "heel_l": [.10, None, None], "knee_r": [-.11, None, None], **more}, "faces": {**hf, "sole_r": UP}, "bone": {**hb, "spine_01>neck_01": [0, 1, .04], **bone}}
    between("lunge_mid", "lunge_top", "lunge_low", .5); G["lunge_mid"] = G["lunge_top"]
    clip("dumbbell_lunge", [(0, "lunge_top"), (.3, "lunge_top"), (1.0, "lunge_mid", 1), (1.7, "lunge_low"), (2.1, "lunge_low"), (2.8, "lunge_mid", 1), (3.5, "lunge_top")], 1.9, BOTH, loop=True)
