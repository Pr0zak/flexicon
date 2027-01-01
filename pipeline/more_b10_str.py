"""Stretches and a resting pose: corpse, overhead triceps, cross-body shoulder, side neck, side-lying quad, lying figure-four."""

def add(L):
    P, C, G, M, PLACES = (L[k] for k in ("P", "C", "G", "M", "PLACES"))
    pose, clip = (L[k] for k in ("pose", "clip"))
    FEET, FLAT, ARMS, UP, IN, fl, LEGS, S, fingers = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "IN", "fl", "LEGS", "S", "fingers"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    DOWN = [0, -1, 0]; PIN = {"pin": True}; ARM1 = {**ARMS, "hand": ["flexion", "deviation"]}; SHOULDER = {"scapula": ["protraction", "elevation"]}
    LEG = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    EASE = {f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 4), (2, 14), (3, 8))}  # fingers at rest
    WRAP = {f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 18), (2, 32), (3, 22))}  # fingers round an arm or a leg
    def arm(x, u, e, t, h=0, **more): return {f"upper_arm_{x}": u, f"forearm_{x}": {"flexion": e}, f"radius_{x}": {"supination": t}, f"hand_{x}": {"flexion": h}, **{f"{k}_{x}": v for k, v in more.items()}}

    # ======== standing: the feet stay, the trunk stays upright
    ATSIDE = ({"flexion": 2, "abduction": 6}, 6, -85); HANGS = {**two("upper_arm", "hand", .16, -1, .04)}
    def stand(k, right=ATSIDE, left=ATSIDE, grip={}, neck={}, **goal):
        more = [dict(v[4]) if len(v) > 4 else {} for v in (right, left)]
        pose(k, None, S({**FLAT, **fingers("r", EASE), **fingers("l", grip or EASE), **LEGS, **neck, **arm("r", *right[:4], **more[0]), **arm("l", *left[:4], **more[1])}), hold=FEET)
        G[k] = {"free": {**ARM1, "scapula_r": ["protraction", "elevation"], "scapula_l": ["elevation"], **LEG, "shin": ["flexion"], "root": ["flexion"]}, "soles": 40, "bones": 40, "palms": 12, "spread": .04, "points": {**side("heel", .09, 0, 0), **side("ball", .10, 0, .138)}, "com": [0, .07], **goal,
                "within": {"thigh": 30, "shin": 3, "forearm": 8, "scapula": 7, **goal.get("within", {})}, "faces": {"sole_r": UP, "sole_l": UP, **goal.get("faces", IN)}, "bone": {"spine_01>neck_01": UP, **goal.get("bone", HANGS)}}
    LHANG = {"upper_arm_l>hand_l": [.16, -1, .04]}; LIN = {"palm_face_l": [-1, 0, 0]}

    # ---- overhead triceps: the right arm goes up, the elbow bends and the hand drops behind the head; the left hand comes over and draws the elbow in
    n = "triceps_stretch_"; RISE = {"elevation": 2}; BOW = {"neck": {"flexion": 9}}; TIP = {"tip": ["upper_arm_r", [-.055, -.288, -.015]], "nape": ["spine_05", [-.055, .03, -.125]]}
    stand(n + "low")
    stand(n + "front", ({"flexion": 92, "abduction": 2}, 8, -85, 0), bone={**LHANG, "upper_arm_r>forearm_r": [-.06, 0, 1]}, faces={**LIN, "palm_face": [1, 0, 0]})
    stand(n + "up", ({"flexion": 172, "abduction": 6}, 8, -85, 0, {"scapula": RISE}), bone={**LHANG, "upper_arm_r>forearm_r": [-.10, 1, .02], "forearm_r>hand_r": [0, 1, -.05]}, faces={**LIN, "palm_face": [1, 0, 0]})
    BEHIND = {"upper_arm_r>forearm_r": [-.05, 1, -.02], "forearm_r>hand_r": [.42, -.78, -.62]}; PALM = {"palm_face": [0, 0, 1]}
    stand(n + "half", ({"flexion": 175, "abduction": 6}, 80, -60, 0, {"scapula": RISE}), neck=BOW, bone={**LHANG, "upper_arm_r>forearm_r": [-.10, 1, .02], "forearm_r>hand_r": [.25, .15, -1]}, faces=LIN, within={"forearm": 25})
    stand(n + "bent", ({"flexion": 178, "abduction": 6}, 140, -40, 0, {"scapula": RISE}), ({"flexion": 60, "abduction": 50}, 70, -85, 0), neck=BOW, bone={**BEHIND, "upper_arm_l>forearm_l": [.9, .4, .3], "forearm_l>hand_l": [-.1, 1, .1]}, faces=PALM, within={"forearm": 14})
    def draw(k, lean, away=(0, 0, 0)):
        stand(n + k, ({"flexion": 178, "abduction": 6}, 128, -40, 0, {"scapula": RISE}), ({"flexion": 150, "abduction": 40}, 80, -85, 0, {"scapula": RISE}), WRAP, neck=BOW, spots=TIP, meet={"flat_palm_l>tip": [*away]}, limits=.5, palms=30,
              bone={"upper_arm_r>forearm_r": [lean, 1, -.06], "forearm_r>hand_r": [.10, -1, -.61], "upper_arm_l>forearm_l": [.35, 1, -.05]}, faces={**PALM, "palm_face_l": [.3, -1, 0]}, within={"forearm": 28, "scapula": 9})
    draw("near", -.10, (.05, .07, 0)); draw("top", -.03)
    for k in ("near", "top"): G[n + k]["free"].pop("scapula_r")
    clip("triceps_stretch", [(0, n + "low"), (.3, n + "low"), (1.0, n + "front", 1), (1.6, n + "up"), (2.1, n + "half", 1), (2.6, n + "bent"), (3.3, n + "near"), (3.7, n + "top"), (6.4, n + "top")], 5.2)

    # ---- cross-body: the right arm comes up in front and across the chest; the left hand takes it from outside just above the elbow and draws it in
    n = "cross_body_shoulder_stretch_"; ELBOW = {"elbow": ["forearm_r", [0, 0, 0]]}
    stand(n + "low")
    stand(n + "front", ({"flexion": 88, "abduction": 0}, 8, -100, 0), ({"flexion": 20, "abduction": 8}, 40, -85), bone={"upper_arm_l>forearm_l": [.16, -1, .3], "forearm_l>hand_l": [.0, -.5, 1], "upper_arm_r>hand_r": [-.02, 0, 1]}, faces={**LIN, "palm_face": [.6, -1, 0]})
    def across(k, x, z, far, lift=0):
        d = (x * x + z * z) ** .5; u, w = x / d, z / d
        stand(n + k, ({"flexion": 90, "abduction": -25, "rotation": -28, "horizontal": 6}, 8, -110, 0, {"scapula": {"protraction": 12}}), ({"flexion": 50, "abduction": 6, "rotation": -80}, 90, -50, 15), EASE, spots=ELBOW, meet={"flat_palm_l>elbow": [-.03 * u - far * w, lift, -.03 * w + far * u]}, limits=1, bones=90,
              bone={"upper_arm_r>forearm_r": [x, .03, z], "forearm_r>hand_r": [x, .0, z]}, faces={"palm_face": [0, -1, -.3], "palm_face_l": [w, .25, -u]}, within={"scapula": 14, "forearm": 45, "forearm_r": 5})
    stand(n + "near", ({"flexion": 90, "abduction": -18}, 8, -110, 0, {"scapula": {"protraction": 8}}), ({"flexion": 45, "abduction": 6, "rotation": -10}, 80, -85, 0), EASE, bone={"upper_arm_r>hand_r": [.40, .0, .9], "upper_arm_l>forearm_l": [.20, -.75, .6], "forearm_l>hand_l": [-.55, .15, .85]}, faces={"palm_face": [.2, -1, -.1], "palm_face_l": [0, .5, -1]}, within={"forearm": 20})
    across("hold", .55, .84, .055, -.015); across("top", .74, .67, .055, -.015)
    for k in ("hold", "top"): G[n + k]["free"] = {**G[n + k]["free"], "upper_arm_r": ["flexion", "abduction", "horizontal"], "upper_arm_l": ["flexion", "abduction", "rotation"]}; G[n + k]["free"].pop("upper_arm")
    clip("cross_body_shoulder_stretch", [(0, n + "low"), (.3, n + "low"), (1.2, n + "front", 1), (2.0, n + "near", 1), (2.6, n + "hold"), (3.4, n + "top"), (5.6, n + "top")], 4.5)

    # ---- side neck: only the head moves, the left ear towards the left shoulder
    n = "side_neck_stretch_"; stand(n + "low"); P[n + "go"] = {**P[n + "low"]}; G[n + "go"] = {"same": n + "low"}
    stand(n + "top", neck={"neck_01": {"side_bend": 15}, "neck_02": {"side_bend": 15}, "head": {"side_bend": 6}})
    clip("side_neck_stretch", [(0, n + "low"), (.5, n + "go"), (2.3, n + "top"), (4.5, n + "top")], 3.4)

    # ======== on the back: the trunk lies flat; a place on the upper back stays where it is
    PLACES["b10str_nape"] = {"joint": "spine_05", "at": [0, .08, -.09], "facing": [0, 0, -1]}; LIES = {"back": fl}; STAY = {"back": fl, "b10str_nape": PIN}
    BACK = {"nape": ["spine_05", [0, .08, -.09]], **{f"hips_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}}; ONBACK = {**side("hips", None, .105, 0), "nape": [0, -.016, None]}
    SUPINE = {"root": {"flexion": -90}, "neck": {"flexion": 4}}

    # ---- corpse: the legs part and fall open, the arms slide out from the sides and the palms turn up
    n = "corpse_pose_"
    def corpse(k, apart, roll, foot, out, turn, palm, hand, heel):
        pose(n + k, None, {**(FLAT if k == "low" else EASE), **SUPINE, "thigh": {"flexion": -2, "abduction": apart, "rotation": roll}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": foot}, "upper_arm": {"flexion": -4, "abduction": out, "rotation": 0}, "forearm": {"flexion": 6}, "radius": {"supination": turn}}, hold=LIES if k == "low" else STAY)
        G[n + k] = {"free": {**ARM1, "thigh": ["flexion", "abduction"]}, "spread": .04, "even": True, "palms": 15, "bones": 25, "within": {"forearm": 6, "thigh": 6, "hand": 20}, "floor": .6, "sink": 2, "spots": BACK, "points": {**ONBACK, **side("heel", heel, .018, .850), **hand}, "faces": {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": palm}, "bone": two("upper_arm", "hand", out / 57, -.10, 1)}
    corpse("low", 13, 20, -20, 12, -150, [0, -1, 0], {**side("flat_palm", None, .012, None), **side("fingertip", None, .012, None)}, .24); corpse("q1", 13, 25, -22, 19, -118, [-.75, -.66, 0], side("flat_palm", None, .055, None), .235); corpse("mid", 13.5, 30, -24, 24, -85, [-1, 0, 0], side("hand_back", None, .045, None), .235); corpse("top", 14, 36, -26, 34, -10, [0, 1, 0], side("hand_back", None, .010, None), .231)
    P[n + "go"] = {**P[n + "low"], "hold": STAY}; G[n + "go"] = {"same": n + "low"}
    clip("corpse_pose", [(0, n + "low"), (.5, n + "go"), (1.2, n + "q1", 1), (1.9, n + "mid", 1), (3.3, n + "top"), (5.5, n + "top")], 4.4)

    # ---- figure-four: the right ankle goes onto the left thigh above the knee; the left foot leaves the floor and both hands draw the left thigh in, the right arm between the legs
    n = "figure_four_stretch_"; PLACES["b10str_back"] = {"region": ["pelvis", *(f"spine_0{i}" for i in range(1, 6))]}; LIES4 = {"b10str_back": fl}; STAY4 = {**LIES4, "b10str_nape": PIN}  # without the shoulder blades, which move with the arms
    ON = {"onshin": ["shin_r", [-.034, -.35, -.005]], "onthigh": ["thigh_l", [0, -.345, .068]], "holdr": ["thigh_l", [-.072, -.215, -.045]], "holdl": ["thigh_l", [.078, -.285, -.045]]}
    BYSIDE = ({"flexion": -4, "abduction": 14}, 4, -165, 0); CROSSED = ({"flexion": 100, "abduction": 42, "rotation": 55}, {"flexion": 118, "rotation": -24}, {"dorsiflexion": 10})
    def four(k, left, right, arms=(BYSIDE, BYSIDE), hands=0, on=True, hold=STAY4, **goal):
        t, s, f = left; a, b, c = right; more = [dict(v[4]) if len(v) > 4 else {} for v in arms]
        pose(n + k, None, S({**EASE, **(WRAP if hands else FLAT), **SUPINE, "root": {"flexion": -89}, **arm("r", *arms[0][:4], **more[0]), **arm("l", *arms[1][:4], **more[1]), "thigh_l": {"flexion": t, "abduction": 2 if t < 60 else -10}, "shin_l": {"flexion": s}, "foot_l": {"dorsiflexion": f}, "thigh_r": a, "shin_r": b, "foot_r": c}), hold=hold)
        down = {} if hands else {**side("flat_palm", .27, .010, None), **side("fingertip", None, .012, None), **side("elbow", None, .060, None)}
        G[n + k] = {"free": {**ARM1, **LEG, **(SHOULDER if hands else {})}, "spread": .03, "palms": 12, "bones": 20, "soles": 40, "limits": .6, "spots": {**BACK, **ON, **{f"elbow_{x}": [f"forearm_{x}", [0, 0, 0]] for x in "rl"}}, **goal,
                    "within": {"thigh_l": 14, "shin_l": 20, "foot_l": 20, "thigh_r": 30, "shin_r": 16, "foot_r": 12, "forearm": 14, "scapula": 12, "hand": 30, **goal.get("within", {})}, "meet": {**({"onshin>onthigh": [0, 0, 0]} if on else {}), **({"flat_palm_r>holdr": [0, 0, 0], "flat_palm_l>holdl": [0, 0, 0]} if hands == 2 else {}), **goal.get("meet", {})},
                    "points": {**ONBACK, **down, **goal.get("points", {})}, "faces": {**({} if hands else {"palm_face": DOWN, "palm_face_l": DOWN}), **goal.get("faces", {})}}
    LFOOT = {"heel_l": [.09, 0, .36], "ball_l": [.10, 0, .498]}; FLATL = {"sole_l": UP}; PLANT = {**STAY4, "heel_l": PIN, "ball_l": PIN}; PLACED = dict(hold=PLANT, points=LFOOT, faces=FLATL)
    four("low", (50, 108, -26), ({"flexion": 50, "abduction": 2}, {"flexion": 108}, {"dorsiflexion": -26}), on=False, hold=LIES4, points={**LFOOT, "heel_r": [-.09, 0, .36], "ball_r": [-.10, 0, .498]}, faces={**FLATL, "sole_r": UP})
    four("peel", (50, 108, -26), ({"flexion": 62, "abduction": 3, "rotation": 1}, {"flexion": 108}, {"dorsiflexion": -22}), on=False, **{**PLACED, "points": {**LFOOT, "heel_r": [-.09, .10, .36], "ball_r": [-.10, .085, None]}})
    four("lift", (50, 108, -26), ({"flexion": 98, "abduction": 20, "rotation": 30}, {"flexion": 106}, {"dorsiflexion": -5}), on=False, **PLACED)
    four("over", (50, 108, -26), CROSSED, **PLACED, meet={"onshin>onthigh": [-.02, .12, -.08]})
    four("cross", (50, 108, -26), CROSSED, **PLACED)
    TIGHT = ({"flexion": 138, "abduction": 30, "rotation": 56}, {"flexion": 122, "rotation": -24}, {"dorsiflexion": 10}); PULLS = lambda a, b: {"upper_arm_r>forearm_r": a, "upper_arm_l>forearm_l": b}
    REACH = ({"flexion": 30, "abduction": 24}, 75, -100, 0, {"scapula": {"protraction": 8}}); MIDDLE = ({"flexion": 118, "abduction": 24, "rotation": 56}, *CROSSED[1:])
    four("hands", (50, 108, -26), CROSSED, (({"flexion": 10, "abduction": 40}, 100, -130, 0), ({"flexion": 10, "abduction": 40}, 100, -130, 0)), 1, hold=PLANT, points={**LFOOT, "flat_palm_r": [-.17, .33, -.40], "flat_palm_l": [.17, .33, -.40]}, faces={**FLATL, "palm_face": DOWN, "palm_face_l": DOWN}, bone=PULLS([-.8, .25, .6], [.8, .25, .6]), within={"forearm": 40})
    OPEN = ({"flexion": 4, "abduction": 26}, 45, -150, 0); four("raise", (50, 108, -26), CROSSED, (OPEN, OPEN), 1, hold=PLANT, points=LFOOT, faces=FLATL); G[n + "raise"]["free"] = {**LEG}
    four("rise", (74, 96, -10), MIDDLE, (REACH, REACH), 1, points={"flat_palm_r": [-.075, .305, -.26], "flat_palm_l": [.25, .32, -.16]}, faces={"palm_face": [1, -.4, 0], "palm_face_l": [-1, -.4, 0]}, bone=PULLS([-.55, .6, 1], [.45, .5, 1]), within={"forearm": 40})
    four("leave", (58, 108, -26), CROSSED, (({"flexion": 10, "abduction": 40}, 100, -130, 0), ({"flexion": 10, "abduction": 40}, 100, -130, 0)), 1, points={"heel_l": [.09, .09, .36], "ball_l": [.10, .07, None], "flat_palm_r": [-.14, .335, -.36], "flat_palm_l": [.19, .335, -.34]}, faces={"palm_face": DOWN, "palm_face_l": DOWN}, bone=PULLS([-.8, .25, .6], [.8, .25, .6]), within={"forearm": 40})
    HOLDS = ({"flexion": 42, "abduction": 10}, 20, -100, 0, {"scapula": {"protraction": 16}}); BOTHOLD = dict(faces={"palm_face": [1, 0, -.3], "palm_face_l": [-1, 0, -.3]}, bone=PULLS([.04, .5, 1], [.10, .5, 1]), within={"forearm": 24, "thigh_l": 3, "thigh_r": 14})
    WAIT = {"upper_arm_r": {"flexion": 19.3, "abduction": -19.3, "rotation": -53.0}, "forearm_r": {"flexion": -4}, "radius_r": {"supination": -34.7}, "hand_r": {"flexion": -11.2, "deviation": 22.6}, "scapula_r": {"protraction": 23, "elevation": -9.2}, "upper_arm_l": {"flexion": 25.9, "abduction": -10.8, "rotation": -23.0}, "forearm_l": {"flexion": -4}, "radius_l": {"supination": -57.0}, "hand_l": {"flexion": -4.9, "deviation": 9.1}, "scapula_l": {"protraction": 23, "elevation": -9.7}}  # the arms of "grab": the hands wait where the thigh will come between them
    four("near", (77, 95, -6), ({"flexion": 124, "abduction": 27, "rotation": 56}, *CROSSED[1:]), hands=1, within={"thigh_r": 10, "thigh_l": 3}); P[n + "near"]["angles"] |= {**WAIT, **EASE}; G[n + "near"]["free"] = {**LEG}
    PASS = {"scapula": {"protraction": 2, "elevation": -5}, "upper_arm_r": {"flexion": 17, "abduction": -6, "rotation": -50}, "forearm_r": {"flexion": 28}, "radius_r": {"supination": -35}, "hand_r": {"flexion": -27, "deviation": 20}, "upper_arm_l": {"flexion": 20, "abduction": 0, "rotation": -20}, "forearm_l": {"flexion": 30}, "radius_l": {"supination": -60}, "hand_l": {"flexion": 10}}
    four("thread", (62, 95, -8), ({"flexion": 121, "abduction": 27, "rotation": 56}, *CROSSED[1:]), hands=1, within={"thigh_r": 10, "thigh_l": 3}); P[n + "thread"]["angles"] |= {**S({**PASS}), "thigh_l": {"flexion": 62, "abduction": -3}, **EASE}; G[n + "thread"]["free"] = {**LEG}
    four("grab", (92, 92, 0), TIGHT, (HOLDS, HOLDS), 2, **BOTHOLD); four("top", (98, 95, 0), TIGHT, (HOLDS, HOLDS), 2, **BOTHOLD)
    P[n + "off"] = {**P[n + "hands"], "hold": STAY4}; G[n + "off"] = {"same": n + "hands"}
    clip("figure_four_stretch", [(0, n + "low"), (.3, n + "low"), (.6, n + "peel"), (1.05, n + "lift", 1), (1.45, n + "over", 1), (1.8, n + "cross"), (2.35, n + "raise", 1), (2.75, n + "hands"), (2.85, n + "off"), (3.1, n + "leave", 1), (3.45, n + "rise", 1), (3.8, n + "thread", 1), (4.15, n + "near"), (4.6, n + "grab"), (5.3, n + "top"), (7.3, n + "top")], 6.2)

    # ---- side-lying quad: on the left side, the head on the left arm, the left leg bent in front; the right knee bends, the hand takes the ankle and draws the heel to the buttock, the hip moves forward
    n = "side_lying_quad_stretch_"; PLACES["b10str_side"] = {"region": ["pelvis", "thigh_l", "thigh_ease1_l", "thigh_ease2_l"]}; PLACES["b10str_arm"] = {"region": ["upper_arm_l", "upper_arm_ease1_l", "upper_arm_ease2_l", "forearm_l", "forearm_ease1_l"]}
    PLACES["b10str_hip"] = {"joint": "pelvis", "at": [.15, -.04, -.03]}; PLACES["b10str_elbow"] = {"joint": "forearm_l", "at": [0, 0, 0]}
    RESTS = {"b10str_side": fl, "b10str_arm": fl}; KEEPS = {**RESTS, "b10str_hip": PIN, "b10str_elbow": PIN}
    def lying(k, thigh, knee, foot, right, holds=False, hold=KEEPS, **goal):
        pose(n + k, None, S({**fingers("l", FLAT), **fingers("r", WRAP if holds else EASE), "root": {"side_bend": 90, "rotation": 9}, "neck": {"side_bend": 8}, **arm("l", {"flexion": -17, "abduction": 155, "rotation": 20}, 4, -85, 0), **arm("r", *right, **({"scapula": {"protraction": -12}} if holds else {})),
             "thigh_l": {"flexion": 51.8, "abduction": 3.2, "rotation": 3}, "shin_l": {"flexion": 84}, "foot_l": {"dorsiflexion": -31, "inversion": 20}, "thigh_r": thigh, "shin_r": {"flexion": knee}, "foot_r": {"dorsiflexion": foot}}), hold=hold)
        G[n + k] = {"free": {**one({**ARM1, **LEG, "shin": ["flexion"]}, "r"), **one(ARM1, "l"), **(one(SHOULDER, "r") if holds else {})}, "spread": .04, "palms": 10, "bones": 25, "limits": 1.5, "spots": {"ankles": ["shin_r", [-.042, -.385, -.012]], "hipl": ["pelvis", [.0873, -.0435, .0419]], "shol": ["upper_arm_l", [0, 0, 0]], "ell": ["forearm_l", [0, 0, 0]], "knl": ["shin_l", [0, 0, 0]], "anl": ["foot_l", [0, 0, 0]]},
                    "within": {"root": 6, "neck": 6, "thigh_l": 9, "shin_l": 4, "thigh_r": 9, "shin_r": 12, "forearm": 6, "scapula_r": 8}, **goal, "bone": {"upper_arm_l>forearm_l": [1, 0, .06], "forearm_l>hand_l": [1, .06, .25]}, "points": {"hipl": [0, .096, 0], **goal.get("points", {})},
                    **({"meet": {"flat_palm_r>ankles": [0, 0, 0]}, "faces": {"palm_face": [0, -1, 0]}} if holds else {})}
    lying("low", {"flexion": 50, "abduction": -4}, 80, -10, ({"flexion": 8, "abduction": 4}, 15, -85, 0), hold=RESTS)
    lying("open", {"flexion": 30, "abduction": 0}, 110, -15, ({"flexion": -5, "abduction": 12}, 15, -85, 0))
    lying("reach", {"flexion": 6, "abduction": 0}, 130, -15, ({"flexion": -18, "abduction": 14}, 10, -85, 0))
    lying("grab", {"flexion": 10, "abduction": 0}, 138, 0, ({"flexion": -22, "abduction": 4}, 5, -85, 0), True); lying("top", {"flexion": -12, "abduction": 0}, 126, 0, ({"flexion": -38, "abduction": 2}, 8, -85, 0), True, within={"root": 6, "neck": 6, "thigh_l": 9, "shin_l": 4, "thigh_r": 4, "shin_r": 25, "forearm": 6, "scapula_r": 8})
    P[n + "go"] = {**P[n + "low"], "hold": KEEPS}; G[n + "go"] = {"same": n + "low"}
    clip("side_lying_quad_stretch", [(0, n + "low"), (.3, n + "go"), (1.0, n + "open", 1), (1.7, n + "reach", 1), (2.4, n + "grab"), (3.4, n + "top"), (5.6, n + "top")], 4.5)
