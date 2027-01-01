"""Yoga: crescent lunge, half lord of the fishes, pigeon and eagle."""

def add(L):
    P, C, G, M = (L[k] for k in ("P", "C", "G", "M"))
    pose, clip, between = (L[k] for k in ("pose", "clip", "between"))
    FLAT, ARMS, UP, fl, back, NOD, PALMS = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "back", "NOD", "PALMS"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    trunk = lambda d: {f"spine_0{i}": d for i in range(1, 6)}
    ARM1 = {**ARMS, "hand": ["flexion", "deviation"]}; LEG = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    INWARD = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}

    # a place in the air above a foot, which stays where it is as long as the sole is flat: with it a figure on feet that stand in one line does not roll
    L["PLACES"].update({f"over_foot_{x}": {"joint": f"foot_{x}", "at": [0, .40, 0]} for x in "rl"}); PIN = {"pin": True}
    def steady(n, keys, mid, hold):  # keys: (time, pose[, 1]); the first pose puts the figure on the floor, then the places in `hold` stay
        first = keys[0][1]; P[first + "_go"] = {**P[first], "hold": hold}; G[first + "_go"] = G[first]
        clip(n, [keys[0], (keys[1][0], first + "_go"), *keys[2:]], mid, nopin=True)

    # ---- crescent lunge: the right foot ahead, the left on the ball of the foot; the right knee bends, the trunk stays upright, the arms rise overhead
    ON = {"heel_r": PIN, "ball_r": PIN, "ball_l": PIN, "over_foot_r": PIN}
    def crescent(n, root, front, rear, arm, reach, hips, spine=0, knee=None, lean=0, **more):
        a, b, c = front; d, e, t, k = rear
        pose(n, None, {**FLAT, "root": {"flexion": root}, **{f"spine_0{i}": {"flexion": spine} for i in range(1, 6)}, "neck": {"flexion": -2}, "thigh_r": {"flexion": a}, "shin_r": {"flexion": b}, "foot_r": {"dorsiflexion": c}, "thigh_l": {"flexion": d}, "shin_l": {"flexion": k}, "foot_l": {"dorsiflexion": e}, "toes_l": {"extension": t},
             "upper_arm": arm, "forearm": {"flexion": 5}, "radius": {"supination": -84}}, hold={"heel_r": fl, "ball_l": fl} if n == "crescent_low" else ON)
        G[n] = {"free": {**ARMS, "thigh": LEG["thigh"], "shin_r": LEG["shin"], "shin_l": ["flexion"], "foot": LEG["foot"], "toes_l": ["extension"], "root": ["flexion"], "spine": ["flexion"]}, "soles": 80, "bones": 40, "palms": 20, "spread": .02, "spots": {"hipmid": ["pelvis", [0, 0, 0]]}, "within": {"root": 3, "thigh_r": 25, "thigh_l": 9, "foot": 30, "shin_l": 12, "forearm": 4, **trunk(2)},
                "points": {"heel_r": [-.085, 0, .38], "ball_r": [-.099, 0, .519], "ball_l": [.085, 0, -.57], "hipmid": hips, **({"knee_r": knee} if knee else {})}, "faces": {"sole_r": [0, 1, -.029], "toes_l": UP, **INWARD},
                "bone": {"spine_01>neck_01": [0, 1, lean], **two("upper_arm", "hand", *reach)}, **more}
    crescent("crescent_low", 15, (47, 10, -24), (-23, -12, 56, 4), {"flexion": 4, "abduction": 8}, [.18, -1, .06], [0, .775, None], spine=-3)
    crescent("crescent_mid", 18, (64, 40, -8), (-25, -6, 60, 14), {"flexion": 88, "abduction": 4}, [.05, 0, 1], [-.005, .75, None], spine=-4)
    crescent("crescent_top", 19, (80, 68, -7), (-20, -2, 62, 14), {"flexion": 168, "abduction": 4}, [.03, 1, -.02], [-.004, .70, None], spine=-5)
    steady("crescent_lunge", [(0, "crescent_low"), (.6, "crescent_low"), (1.6, "crescent_mid", 1), (2.7, "crescent_top"), (4.9, "crescent_top")], 3.8, ON)

    # ---- half lord of the fishes: sitting, the left leg straight, the right foot flat outside the left knee; the trunk turns to the right, the left hand draws on the raised knee, the right hand goes to the floor behind
    L["PLACES"].update({"hip": {"joint": "pelvis", "at": [-.0873, -.0435, .0419]}, "below_hips": {"joint": "pelvis", "at": [0, -.1385, .0419]}})  # the hip joints, and the floor below them
    HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}
    ONEARM = lambda x: {f"{k}_{x}": v for k, v in ARM1.items()}; SAT = {"hip": PIN, "below_hips": fl, "heel_r": fl, "ball_r": fl, "heel_l": fl}
    def lord(n, turn, look, left, right, hold=SAT, spots={}, meet={}, points={}, faces={}, bone={}, within={}, bow=10, **more):
        arm = {}
        for x, (u, e, t, h) in (("r", right), ("l", left)): arm |= {f"upper_arm_{x}": u, f"forearm_{x}": {"flexion": e}, f"radius_{x}": {"supination": t}, f"hand_{x}": {"flexion": h}}
        pose(n, None, {**FLAT, "root": {"flexion": -16}, **back(bow, turn), **NOD(0, look), "head": {"rotation": look * 2}, "thigh_l": {"flexion": 75, "abduction": -7, "rotation": -4}, "shin_l": {"flexion": 2}, "foot_l": {"dorsiflexion": 2}, "thigh_r": {"flexion": 120, "abduction": -8, "rotation": 24}, "shin_r": {"flexion": 95}, "foot_r": {"dorsiflexion": -30}, **arm}, hold=hold)
        G[n] = {"free": {**ARM1, **LEG, "shin_l": ["flexion"], "scapula": ["protraction", "elevation"], "shoulder_r": ["elevation"]}, "spread": .03, "bones": 15, "palms": 12, "soles": 100, "spots": {**HIPS, "outer": ["shin_r", [-.056, -.08, .056]], "front": ["shin_r", [.005, .03, .075]], **spots}, "meet": meet,
                "within": {"shoulder_r": 9, "scapula": 14, "hand": 20, "thigh_l": 10, "thigh_r": 7, "shin_l": 2, **within}, "faces": {"sole_r": [0, 1, -.029], **faces}, "bone": bone,
                "points": {**side("hip", .0873, .0915, 0), "heel_l": [-.01, .024, None], "ball_l": [-.005, None, None], "heel_r": [.135, 0, .38], "ball_r": [.150, 0, .518], **points}, **more}
    lord("lord_low", 0, 0, ({"flexion": 60, "abduction": -8}, 40, -100, -10), ({"flexion": 0, "abduction": 10}, 10, -150, -80), hold={"below_hips": fl, "heel_l": fl, "heel_r": fl, "ball_r": fl},
         meet={"flat_palm_l>front": [0, 0, 0]}, points={"flat_palm_r": [-.24, .02, -.10], "fingertip_r": [None, .012, None]}, faces={"palm_face": [0, -1, 0], "palm_face_l": [0, -1, -.4]}, bone={"upper_arm_l>forearm_l": [.15, -.6, .8], "hand_r>middle_01_r": [-.15, -.2, 1]})
    lord("lord_mid", -18, -8, ({"flexion": 80, "abduction": -14}, 30, -100, -10), ({"flexion": -20, "abduction": 16}, 14, -150, -60), points={"flat_palm_r": [-.25, .08, -.12], "flat_palm_l": [-.055, .55, .46]}, faces={"palm_face": [0, -1, 0]})
    lord("lord_top", -36, -16, ({"flexion": 66, "abduction": 12, "rotation": -60}, 55, -80, 0), ({"flexion": -40, "abduction": 14}, 6, -150, -80), meet={"flat_palm_l>outer": [0, 0, 0]}, points={"flat_palm_r": [-.20, .02, -.27], "fingertip_r": [None, .012, None]}, faces={"palm_face": [0, -1, 0], "palm_face_l": [.5, -.3, -.8]}, within={"upper_arm_l": 32}, bone={"upper_arm_l>forearm_l": [-.05, -.5, .85], "hand_r>middle_01_r": [-.5, -.2, -1]})
    steady("half_lord", [(0, "lord_low"), (.6, "lord_low"), (1.7, "lord_mid", 1), (2.9, "lord_top"), (5.1, "lord_top")], 4, SAT)

    # ---- pigeon: the right shin folded in front of the pelvis, the left leg straight back on the floor; from low over the shin the chest lifts until the arms are straight
    REST = {"under_shin": ["shin_r", [-.054, -.1032, -.0136]], "under_foot": ["foot_r", [-.082, -.0458, .0807]], "under_knee": ["shin_l", [.003, -.0413, .0417]], "under_toes": ["toes_l", [-.0261, .0154, .014]]}  # the lowest skin of the two legs
    L["PLACES"].update({k: {"joint": j, "at": at} for k, (j, at) in REST.items()}); LAID = {k: fl for k in ("under_shin", "under_foot", "under_toes")}; STAYS = {k: PIN for k in LAID}
    def pigeon(n, bow, neck, arm, elbow, hand, z, root=54, hold=STAYS, within={}, out=.19, height=.012, lean=2, **more):  # the legs and the pelvis stay as they are, the spine moves; the pelvis sinks to the side of the front leg, or that shin would not lie flat
        pose(n, None, {**FLAT, "root": {"flexion": root, "side_bend": -8, "rotation": 15}, **{f"spine_0{i + 1}": {"flexion": v, "side_bend": lean, "rotation": -t} for i, (v, t) in enumerate(zip(bow, (1, 2, 3, 5, 4)))}, "neck": {"flexion": neck}, "thigh_r": {"flexion": 136, "abduction": 41, "rotation": 57}, "shin_r": {"flexion": 150, "rotation": -26}, "foot_r": {"dorsiflexion": -20, "inversion": 25},
             "thigh_l": {"flexion": -28, "abduction": 5, "rotation": 0}, "shin_l": {"flexion": 13}, "foot_l": {"dorsiflexion": -58}, "toes_l": {"extension": -28}, "upper_arm": arm, "forearm": {"flexion": elbow}, "radius": {"supination": -140}, "hand": {"flexion": hand}}, hold=hold)
        G[n] = {"free": {**ARM1, **LEG, "shin_l": ["flexion"], "scapula": ["protraction", "elevation"]}, "spread": .04, "palms": 15, "bones": 20, "spots": {**REST, "hinge_r": ["shin_r", [0, 0, 0]], "ankle_r": ["foot_r", [0, 0, 0]], **HIPS},
                "within": {"scapula": 10, "hand": 25, "forearm": 25, "thigh_l": 14, "shin_l": 9, "foot_l": 6, "foot_r": 40, **within}, "faces": PALMS,
                "points": {"hip_r": [-.0873, .108, 0], **{k: [x, 0, None] for k, x in (("under_shin", None), ("under_foot", .135), ("under_knee", .10), ("under_toes", .09))}, "hinge_r": [-.32, None, None], "ankle_r": [None, None, .135], **side("flat_palm", out, height, z)}, **more}
    FINGERS = {"hand_r>middle_01_r": [0.53, 0.06, 0.85], "hand_l>middle_01_l": [-0.21, 0.06, 0.98]}  # the hands do not turn on the floor
    pigeon("pigeon_low", (6, 6, 6, 5, 5), -4, {"flexion": 60, "abduction": 20}, 70, -70, .42, hold=LAID, height=.018, bone=FINGERS)
    pigeon("pigeon_mid", (-1, -1, -1, -1, -1), -3, {"flexion": 55, "abduction": 12}, 40, -80, .42, lean=3, height=.03, bone=FINGERS)
    pigeon("pigeon_top", (-8, -8, -8, -7, -7), -4, {"flexion": 45, "abduction": 4}, 6, -80, .42, lean=3.3, bone=FINGERS)
    steady("pigeon_pose", [(0, "pigeon_low"), (.6, "pigeon_low"), (1.7, "pigeon_mid", 1), (2.8, "pigeon_top"), (5.0, "pigeon_top")], 3.9, STAYS)
    # half pigeon, folded: the same legs; from the upright trunk the hands walk forward and the chest sinks over the front shin
    pigeon("pigeon_fold_mid", (7, 7, 7, 6, 6), 0, {"flexion": 80, "abduction": 14}, 50, -55, .76, out=.21, height=.024)
    pigeon("pigeon_fold_top", (12, 12, 12, 10, 10), 0, {"flexion": 140, "abduction": 12}, 18, -25, .97, out=.24, height=.032, within={"scapula": 5})
    pigeon("pigeon_fold_start", (-8, -8, -8, -7, -7), -4, {"flexion": 45, "abduction": 4}, 6, -80, .42, hold=LAID, lean=3.3)
    steady("half_pigeon", [(0, "pigeon_fold_start"), (.6, "pigeon_fold_start"), (1.9, "pigeon_fold_mid", 1), (3.2, "pigeon_fold_top"), (5.6, "pigeon_fold_top")], 4.4, STAYS)

    # ---- eagle: from standing the weight goes onto the left foot, the right thigh crosses over the left and the toes come down outside the left foot; the arms cross at the elbows with the forearms upright
    STAND2 = {"heel_l": fl, "ball_l": fl, "heel_r": fl, "ball_r": fl}; ON_L = {"heel_l": PIN, "ball_l": PIN, "over_foot_l": PIN}
    def eagle(n, hold, root, left, right, arm, elbow, turn, com, points={}, faces={}, bone={}, within={}, twist=0, lean=.06, more={}, free={}, **goal):
        a, b, c = left; u, k, f = right
        pose(n, None, {**FLAT, "root": {"flexion": root, "rotation": twist}, **{f"spine_0{i}": {"rotation": -twist * t} for i, t in ((3, .15), (4, .45), (5, .4))}, "thigh_l": {"flexion": a, "abduction": -4, "rotation": 6}, "shin_l": {"flexion": b}, "foot_l": {"dorsiflexion": c}, "thigh_r": u, "shin_r": {"flexion": k}, "foot_r": {"dorsiflexion": f},
             "upper_arm": arm, "forearm": {"flexion": elbow}, "radius": {"supination": turn}, **more}, hold=hold)
        G[n] = {"free": {**ARM1, "thigh": LEG["thigh"], "shin": ["flexion"], "foot": LEG["foot"], "root": ["flexion", "side_bend"], "spine": ["side_bend"], "scapula": ["protraction"], **free}, "spread": .04, "soles": 80, "bones": 30, "palms": 15, "com": com, "spots": {"hipmid": ["pelvis", [0, 0, 0]], "hinge_r": ["shin_r", [0, 0, 0]], "hinge_l": ["shin_l", [0, 0, 0]], "ankle_r": ["foot_r", [0, 0, 0]], "tip_r": ["toes_r", [0, 0, .045]]},
                "within": {"root": 8, **trunk(2), "forearm": 25, "scapula": 14, **within}, "faces": {"sole_l": [0, 1, -.029], **faces}, "bone": {"spine_01>neck_01": [0, 1, lean], **bone}, "points": {"heel_l": [.09, 0, 0], "ball_l": [.105, 0, .139], **points}, **goal}
    RIGHTFOOT = {"heel_r": [-.09, 0, 0], "ball_r": [-.105, 0, .139]}; HANGING = {"faces": {"sole_r": [0, 1, -.029], **INWARD}, "bone": two("upper_arm", "hand", .16, -1, .05)}
    LOOSE = ({"flexion": 2, "abduction": 8}, 10, -84)
    eagle("eagle_stand", STAND2, 1, (3, 4, 1), ({"flexion": 3, "abduction": 2, "rotation": 6}, 4, 1), *LOOSE, [0, .07], points=RIGHTFOOT, **HANGING)
    eagle("eagle_shift", {**ON_L, "heel_r": PIN, "ball_r": PIN}, 2, (10, 14, 5), ({"flexion": 10, "abduction": 8, "rotation": 6}, 14, 5), *LOOSE, [.12, .07], points=RIGHTFOOT, **HANGING)
    P["eagle_leave"] = {**P["eagle_shift"], "hold": ON_L}; G["eagle_leave"] = G["eagle_shift"]
    eagle("eagle_peel", ON_L, 2, (10, 14, 5), ({"flexion": 34, "abduction": 4}, 60, -12), {"flexion": 14, "abduction": 14}, 20, -84, [.10, .07], points={"ball_r": [-.105, .10, .14], "heel_r": [-.09, .13, .006], "hipmid": [None, .915, None]})
    eagle("eagle_lift", ON_L, 9, (14, 18, 7), ({"flexion": 80, "abduction": 0}, 75, -10), {"flexion": 50, "abduction": 20}, 40, -84, [.088, .16], points={"hinge_r": [-.02, .85, None], "ankle_r": [.02, .50, .42], "hipmid": [None, .90, None]}, lean=.14)
    eagle("eagle_over", ON_L, 13, (24, 32, 13), ({"flexion": 95, "abduction": -16}, 60, -15), {"flexion": 70, "abduction": -4}, 70, -84, [.12, .13], points={"hinge_r": [.13, .82, None], "ankle_r": [.24, .48, .44], "hipmid": [None, .86, None]}, twist=8, lean=.2, bone={"upper_arm_r>forearm_r": [.1, -.35, 1], "upper_arm_l>forearm_l": [-.1, .3, 1]})
    eagle("eagle_near", ON_L, 12, (50, 52, 14), ({"flexion": 80, "abduction": -22}, 70, -30), {"flexion": 84, "abduction": -30}, 92, -84, [.072, .07], points={"hinge_r": [.14, None, None], "ankle_r": [.235, None, None], "hinge_l": [.05, None, None], "tip_r": [None, .085, .16], "hipmid": [None, .775, None]}, twist=10, within={"scapula": 22}, bone={"upper_arm_r>forearm_r": [.8, -.24, .8], "upper_arm_l>forearm_l": [-.66, .24, .8], "forearm_r>hand_r": [-.05, 1, .42], "forearm_l>hand_l": [.05, 1, .12]})
    eagle("eagle_top", ON_L, 12, (62, 62, 14), ({"flexion": 80, "abduction": -22}, 70, -30), {"flexion": 84, "abduction": -30}, 92, -84, [.072, .07], points={"hinge_r": [.14, None, None], "ankle_r": [.235, None, None], "hinge_l": [.05, None, None], "tip_r": [None, .022, .16], "hipmid": [None, .73, None]}, twist=10, within={"scapula": 22}, bone={"upper_arm_r>forearm_r": [.8, -.24, .8], "upper_arm_l>forearm_l": [-.66, .24, .8], "forearm_r>hand_r": [-.05, 1, .42], "forearm_l>hand_l": [.05, 1, .12]})
    steady("eagle_pose", [(0, "eagle_stand"), (.5, "eagle_stand"), (1.2, "eagle_shift"), (1.4, "eagle_leave"), (1.8, "eagle_peel"), (2.4, "eagle_lift", 1), (3.0, "eagle_over", 1), (3.7, "eagle_near", 1), (4.2, "eagle_top"), (6.4, "eagle_top")], 5.3, {**ON_L, "heel_r": PIN, "ball_r": PIN})
