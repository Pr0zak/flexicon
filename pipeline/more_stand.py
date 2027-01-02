"""Standing work with dumbbells: squat, deadlift, sumo squat, upright row, overhead triceps extension, lunge with a step."""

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
    SOLES = {"sole_r": UP, "sole_l": UP}; MID = {"hipmid": ["pelvis", [0, 0, 0]]}  # the middle of the hips, to keep them over the feet

    # ---- dumbbell squat: the rig's own squat, a dumbbell hanging at each side
    DS = {"stand": SQUAT["squat_stand"], "50": {"thigh": {"flexion": 68}, "shin": {"flexion": 56, "rotation": -20}, "foot": {"dorsiflexion": 16}, "neck": {"flexion": -6}},
          "85": {"thigh": {"flexion": 100}, "shin": {"flexion": 88, "rotation": -27}, "foot": {"dorsiflexion": 22}, "neck": {"flexion": -10}}, "bottom": {"thigh": {"flexion": 112}, "shin": {"flexion": 100, "rotation": -27}, "foot": {"dorsiflexion": 24}, "neck": {"flexion": -13}}}
    for n, lean, w, ab, th in (("stand", 1, .24, 10, None), ("50", 22, .39, 16, -1.0), ("85", 32, .37, 21, -.42), ("bottom", 36, .35, 25, -.10)):
        k = "dsquat_" + n; legs = DS[n]; t = __import__("math").tan(lean / 57.3)
        pose(k, "bar_grip", {**legs, "root": {"flexion": lean}, "thigh": {**legs["thigh"], "abduction": ab, "rotation": 19}, **SIDE}, hold=FEET, reach=["thigh"])
        b, f = hang(w)
        if th is not None: b |= {"thigh_r>shin_r": [-.27, th, 1], "thigh_l>shin_l": [.27, th, 1]}
        G[k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 8, "forearm": 12}, "spread": .03, "bones": 50, "palms": 25, "soles": 40, "spots": MID, "points": {**feet(.17, .045), "hipmid": [0, None, {"85": -.165}.get(n)]},
                "faces": {**f, **SOLES}, "bone": {**b, "spine_01>neck_01": [0, 1, t]}, "com": [None, .075]}
    clip("dumbbell_squat", [(0, "dsquat_stand"), (.3, "dsquat_stand"), (.95, "dsquat_50", 1), (1.5, "dsquat_85", 1), (2.2, "dsquat_bottom"), (2.5, "dsquat_bottom"), (3.0, "dsquat_85", 1), (3.4, "dsquat_50", 1), (4.0, "dsquat_stand")], 2.35, BOTH, loop=True)

    # ---- dumbbell deadlift: hips and knees bend together until the dumbbells are beside the shins near the floor, the back straight
    tan = lambda d: __import__("math").tan(d / 57.3)
    for n, t, shin, foot, w, y in (("top", 1, 4, 2, .24, None), ("mid", 36, 44, 8, .22, None), ("low", 57, 82, 16, .20, None)):
        k = "dlift_" + n; slope = {"top": None, "mid": -1.0, "low": -.41}[n]
        pose(k, "bar_grip", {"root": {"flexion": t}, "neck": {"flexion": -t / 8}, "thigh": {"flexion": t + shin - foot, "abduction": 5, "rotation": 5}, "shin": {"flexion": shin}, "foot": {"dorsiflexion": foot}, **SIDE}, hold=FEET, reach=["thigh"])
        b, f = hang(w)
        G[k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 8, "forearm": 12}, "spread": .03, "bones": 50, "palms": 25, "soles": 40,
                "spots": MID, "points": {**feet(.11, .02), "hipmid": [0, None, None], **({} if y is None else {"flat_palm_r": [None, y, None], "flat_palm_l": [None, y, None]})}, "faces": {**f, **SOLES}, "bone": {**b, "spine_01>neck_01": [0, 1, tan(t)], **({} if slope is None else {"thigh_r>shin_r": [-.10, slope, 1], "thigh_l>shin_l": [.10, slope, 1]})}, "com": [None, .075]}
    clip("dumbbell_deadlift", [(0, "dlift_top"), (.3, "dlift_top"), (1.3, "dlift_mid", 1), (2.3, "dlift_low"), (2.6, "dlift_low"), (3.4, "dlift_mid", 1), (4.2, "dlift_top")], 2.45, BOTH, loop=True)

    # ---- sumo squat: feet wide and turned out, one dumbbell hanging from both hands between the legs, its top plate on the palms
    for n, lean, fx, sh, ft, ab, th, az in (("stand", 2, 8, 6, 2, 26, None, .30), ("mid", 18, 47, 52, 16, 38, -1.0, .16), ("low", 26, 98, 102, 32, 50, -.14, .10)):
        k = "sumo_" + n
        pose(k, None, {**FLAT, "root": {"flexion": lean}, "neck": {"flexion": -lean / 2}, "thigh": {"flexion": fx, "abduction": ab, "rotation": {"stand": 32, "mid": 26, "low": 8}[n]}, "shin": {"flexion": sh, "rotation": -8 if n == "stand" else -26}, "foot": {"dorsiflexion": ft, "inversion": 5 if n == "stand" else 14},
             "upper_arm": {"flexion": 18 + lean, "abduction": -8, "rotation": -20}, "forearm": {"flexion": 4}, "radius": {"supination": -56}, "hand": {"flexion": -4}, "scapula": {"protraction": 10}}, hold=FEET, reach=["thigh"])
        b = {} if th is None else {"thigh_r>shin_r": [-1.25 if n == "mid" else -.90, th, .58], "thigh_l>shin_l": [1.25 if n == "mid" else .90, th, .58]}
        for x, m in (("r", 1), ("l", -1)): b |= {f"upper_arm_{x}>forearm_{x}": [m * .17, -1, az], f"forearm_{x}>hand_{x}": [m * .22, -1, az + .04]}
        G[k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 8, "forearm": 10}, "spread": .03, "bones": 50, "palms": 12, "soles": 40,
                "spots": MID, "points": {"hipmid": [0, None, {"mid": -.075, "low": -.09}.get(n)], "heel_r": [-.285, .002, 0], "heel_l": [.285, .002, 0], "ball_r": [-.370, 0, .107], "ball_l": [.370, 0, .107], "flat_palm_r": [-.07, None, None], "flat_palm_l": [.07, None, None]},
                "faces": {"palm_face": [1, .25, 0], "palm_face_l": [-1, .25, 0], **SOLES}, "bone": {**b, "spine_01>neck_01": [0, 1, tan(lean)]}, "com": [None, .085]}
    clip("sumo_squat", [(0, "sumo_stand"), (.3, "sumo_stand"), (1.25, "sumo_mid", 1), (2.2, "sumo_low"), (2.6, "sumo_low"), (3.35, "sumo_mid", 1), (4.1, "sumo_stand")], 2.4, ["both"], loop=True)

    # ---- upright row: from the front of the thighs, palms back, the elbows lead up and out until the dumbbells are at the chest
    FRONT = L["FRONT"]
    n = "upright_row"; HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    pose(n + "_low", "bar_grip", {**LEGS, "upper_arm": {"flexion": 16, "abduction": 0}, "forearm": {"flexion": 10}, "radius": {"supination": -150}, "hand": {"flexion": 0}}, hold=FEET, reach=["thigh"]); arms(n + "_low", *FRONT)
    for k, draft, ua, fa, palm, bar in (("half", {"upper_arm": {"flexion": 22, "abduction": 40, "rotation": -45}, "forearm": {"flexion": 62}, "scapula": {"elevation": 5}}, [.58, -.68, .44], [-.16, -.91, .38], [.28, -.39, -.87], [1, -.1, 0]),
                                       ("top", {"upper_arm": {"flexion": 12, "abduction": 84, "rotation": -80}, "forearm": {"flexion": 118}, "scapula": {"elevation": 10}}, [.97, .08, .22], [-.44, -.89, .06], [.27, -.13, -.95], [.97, -.25, 0])):  # the forearms hang from the elbows
        pose(f"{n}_{k}", n + "_low", draft); arms(f"{n}_{k}", ua, fa, palm, palms=12, limits=1, margin=4, within={"hand": 20}, spots=HUBS, meet={"bar_r>hub_r": [-.2 * bar[0], .2 * bar[1], .2 * bar[2]], "bar_l>hub_l": [.2 * v for v in bar]})
    clip(n, [(0, n + "_low"), (.3, n + "_low"), (.9, n + "_half", 1), (1.5, n + "_top"), (1.9, n + "_top"), (2.6, n + "_half", 1), (3.3, n + "_low")], 1.7, BOTH, loop=True)

    # ---- overhead triceps extension: one dumbbell hanging from both palms, lowered behind the head by bending the elbows only
    for n, bend, ua, fa, face, w in (("top", 8, [.10, 1, .02], [-.08, 1, -.04], [-.6, .8, 0], .085), ("mid", 70, [.14, 1, .06], [-.22, .30, -1], [-.55, .8, .25], .075), ("low", 125, [.17, 1, .10], [-.24, -.80, -1], [-.5, .7, .5], .07)):
        k = "tri_" + n
        pose(k, None, {**FLAT, **LEGS, "upper_arm": {"flexion": 168, "abduction": 8, "rotation": 0}, "forearm": {"flexion": bend}, "radius": {"supination": -90}, "hand": {"flexion": -50}}, hold=FEET, reach=["thigh"])
        G[k] = {"free": {**ARMS}, "spread": .03, "palms": 15, "bones": 50, "points": {"flat_palm_r": [-w, None, None], "flat_palm_l": [w, None, None]}, "faces": {"palm_face": [-face[0], *face[1:]], "palm_face_l": face},
                "bone": {"upper_arm_r>forearm_r": [-ua[0], *ua[1:]], "upper_arm_l>forearm_l": ua, "forearm_r>hand_r": [-fa[0], *fa[1:]], "forearm_l>hand_l": fa}}
    clip("triceps_extension", [(0, "tri_top"), (.3, "tri_top"), (1.1, "tri_mid", 1), (1.9, "tri_low"), (2.3, "tri_low"), (3.0, "tri_mid", 1), (3.7, "tri_top")], 2.1, ["both"], loop=True)

    # ---- lunge, one leg after the other: the foot steps forward, both knees bend until the rear one is a hand's width above the floor, the front leg pushes back to standing.
    # Every key puts the feet in exactly the same place, or the figure would turn to meet them; a foot is let go one key before it moves.
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    PIN = {"pin": True}; TOE, BALLS, WIDE = {"ball_l": PIN}, {"ball_l": PIN, "ball_r": PIN}, .11; BALL = [.1265, 0, .137]; FAR, KNEE = .70, .098
    STIFF = {"stand": "rl", "shift": "rl", "peel": "l", "lift": "l", "reach": "rl"}  # nearly straight knees: the shin does not turn
    LAID = {"heel_l": [WIDE, .002, 0], "ball_l": BALL}
    def lstep(n, hold, right, left, root, points, faces, com, high=None, lean=0, reach=(), **more):
        pose(n, "bar_grip", {"root": {"flexion": root}, **{f"{j}_r": v for j, v in right.items()}, **{f"{j}_l": v for j, v in left.items()}, **SIDE}, hold=hold, reach=list(reach))
        hb, hf = hang(.25)
        G[n] = {"free": {**ARMS, **ONE("r"), **ONE("l"), **{f"shin_{x}": ["flexion"] for x in STIFF.get(n[7:], "")}, "toes_l": ["extension"], "root": ["flexion", "side_bend"]}, "within": {"foot_l": 20, "shin_l": 27, "root": 6, "forearm": 12, "thigh": 30, "shin": 30}, "spread": .03, "bones": 50, "palms": 25, "soles": 40, "spots": {"hipmid": ["pelvis", [0, 0, 0]]},
                "points": {**points, **({"hipmid": high} if high else {})}, "faces": {**hf, **faces}, "bone": {**hb, "spine_01>neck_01": [0, 1, lean]}, "com": com, **more}
    L0 = {"thigh": {"flexion": 4, "abduction": 1, "rotation": 4}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 1}}
    FLATS = {"sole_r": UP, "sole_l": UP}; AHEAD = {"heel_r": [-WIDE, .002, FAR], "ball_r": [-.1265, 0, FAR + .137], "ball_l": BALL}; TIP = {"sole_r": UP, "toes_l": UP}
    lstep("dlunge_stand", FEET, L0, L0, 1, {**LAID, "heel_r": [-WIDE, .002, 0], "ball_r": [-.1265, 0, .137]}, FLATS, [0, .07], even=True); G["dlunge_stand"]["free"] = {**ARMS, "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion", "inversion"], "root": ["flexion"]}; P["dlunge_go"] = {**P["dlunge_stand"], "hold": TOE}; G["dlunge_go"] = G["dlunge_stand"]
    shift = (L0, L0, 1, {**LAID, "heel_r": [-WIDE, .002, 0], "ball_r": [-.1265, 0, .137]}, FLATS, [.11, .08])
    lstep("dlunge_shift", TOE, *shift)
    lstep("dlunge_peel", TOE, {"thigh": {"flexion": 20}, "shin": {"flexion": 34}, "foot": {"dorsiflexion": -12}, "toes": {"extension": 34}}, L0, 1, {**LAID, "heel_r": [-WIDE, .13, .02], "ball_r": [-.1265, .08, .140]}, {"sole_l": UP}, [.12, .08])
    lstep("dlunge_lift", TOE, {"thigh": {"flexion": 42}, "shin": {"flexion": 62}, "foot": {"dorsiflexion": 0}}, {**L0, "thigh": {**L0["thigh"], "flexion": 8}, "shin": {"flexion": 16}}, 1, {**LAID, "heel_r": [-WIDE, .13, .14], "ball_r": [-.1265, None, None]}, {"sole_l": UP}, [.12, .10], [None, .908, None])
    lstep("dlunge_reach", TOE, {"thigh": {"flexion": 48}, "shin": {"flexion": 28}, "foot": {"dorsiflexion": 2}}, {"thigh": {"flexion": -6}, "shin": {"flexion": 12}, "foot": {"dorsiflexion": 16}}, 2, {**LAID, "heel_r": [-WIDE, .09, .55], "ball_r": [-.1265, .085, None]}, {"sole_l": UP}, [.04, .18], [None, .885, None])
    lstep("dlunge_over", TOE, {"thigh": {"flexion": 50}, "shin": {"flexion": 28}, "foot": {"dorsiflexion": -4}}, {"thigh": {"flexion": -14}, "shin": {"flexion": 18}, "foot": {"dorsiflexion": 22}, "toes": {"extension": 20}}, 2, {**AHEAD, "heel_l": [WIDE, .035, None], "heel_r": [-WIDE, .045, FAR - .01], "ball_r": [-.1265, .08, None]}, {"toes_l": UP}, [0, .29], [0, .845, .31])
    land = ({"thigh": {"flexion": 50}, "shin": {"flexion": 32}, "foot": {"dorsiflexion": -10}}, {"thigh": {"flexion": -18}, "shin": {"flexion": 22}, "foot": {"dorsiflexion": 12}, "toes": {"extension": 40}}, 2, {**AHEAD, "heel_l": [WIDE, .05, None], "knee_r": [-KNEE, None, None]}, TIP, [0, .35], [0, .82, .37])
    lstep("dlunge_land", BALLS, *land); lstep("dlunge_push", TOE, *land)
    for n, a, b, c, d, high, up in (("q1", 52, 52, -6, 46, [0, .745, .375], .088), ("half", 66, 74, 2, 70, [0, .66, .38], .108), ("q3", 78, 92, 10, 92, [0, .575, .385], .118)):  # close together, for only the balls of the feet are held
        lstep("dlunge_" + n, BALLS, {"thigh": {"flexion": a}, "shin": {"flexion": b}, "foot": {"dorsiflexion": 0}}, {"thigh": {"flexion": c}, "shin": {"flexion": d}, "foot": {"dorsiflexion": {"q1": 18, "half": 24, "q3": 28}[n]}, "toes": {"extension": 52}}, 2, {**AHEAD, "heel_l": [round(.1265 - .1205 * (.137 ** 2 - up ** 2) ** .5, 4), up, None], "knee_r": [-KNEE, None, None], "knee_l": [KNEE, None, None]}, TIP, [0, None], high, lean=.03)
        G["dlunge_" + n]["within"] |= {"foot_l": 14, "toes_l": 26}; G["dlunge_" + n]["soles"] = 90
    lstep("dlunge_low", BALLS, {"thigh": {"flexion": 86}, "shin": {"flexion": 102}, "foot": {"dorsiflexion": 16}}, {"thigh": {"flexion": 14}, "shin": {"flexion": 110}, "foot": {"dorsiflexion": 32}, "toes": {"extension": 70}}, 4, {**AHEAD, "heel_l": [.1189, .12, None], "knee_l": [KNEE, .10, None], "knee_r": [-KNEE, None, None]}, TIP, [0, None], [0, None, .385], lean=.05, soles=90)
    # the way back is the way out in reverse, so that the feet end exactly where they began
    out = [(0, "stand"), (.3, "go"), (.8, "shift"), (1.0, "peel", 1), (1.25, "lift", 1), (1.58, "reach", 1), (1.82, "over", 1), (1.97, "land"), (2.17, "q1", 1), (2.38, "half", 1), (2.59, "q3", 1), (2.85, "low")]; same = {"land": "push", "stand": "go"}
    there_and_back = out + [(round(5.95 - t, 2), same.get(p, p), *w) for t, p, *w in out[:0:-1]]
    other = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    for p in dict.fromkeys(p for _, p, *_ in there_and_back if p != "stand"):  # the left leg: the mirror image
        q = P["dlunge_" + p]; P[f"dlunge_{p}_m"] = {**q, "hold": {other(k): v for k, v in q["hold"].items()}, "angles": {other(k): v for k, v in q["angles"].items()}}; G[f"dlunge_{p}_m"] = {"mirror": "dlunge_" + p}
    clip("dumbbell_lunge", [(t, "dlunge_" + p, *w) for t, p, *w in there_and_back] + [(round(5.75 + t, 2), f"dlunge_{p}_m", *w) for t, p, *w in there_and_back[1:]], 2.95, BOTH, loop=True, nopin=True)
