"""Yoga sitting on the floor: staff, boat, bound angle, head-to-knee forward bend and easy pose."""

def add(L):
    P, C, G, M = (L[k] for k in ("P", "C", "G", "M"))
    pose, clip, between, there = (L[k] for k in ("pose", "clip", "between", "there"))
    FLAT, ARMS, UP, fl, back, NOD, PALMS = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "back", "NOD", "PALMS"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    ARM1 = {**ARMS, "hand": ["flexion", "deviation"]}; HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}

    DROP = {"scapula": ["elevation"], "shoulder": ["elevation"]}; LEG = {"thigh": ["flexion", "abduction", "rotation"]}

    # the hip joints stay where they are while the pelvis rocks over them; the first key sets the figure on the floor
    L["PLACES"]["hip"] = {"joint": "pelvis", "at": [-.0873, -.0435, .0419]}
    L["PLACES"]["below_hips"] = {"joint": "pelvis", "at": [0, -.1385, .0419]}  # on the floor below the hips: for one leg open, when the skin of the two sides is not at one height
    PIN = {"pin": True}
    def sitting(n, keys, mid, **on):  # keys: (time, pose[, 1]); what is held: the floor at first, then the hips where they are
        first = keys[0][1]; P[first + "_go"] = {**P[first], "hold": {**P[first]["hold"], "hip": PIN}}; G[first + "_go"] = G[first]
        clip(n, [keys[0], (keys[1][0], first + "_go"), *keys[2:]], mid, nopin=True)

    # ---- staff: straight legs, the hands beside the hips; the trunk rises from a slump and the feet flex
    STAFF = {**FLAT, "shin": {"flexion": 1}, "radius": {"supination": -150}, "hand": {"flexion": -85}}
    pose("staff_low", None, {**STAFF, "root": {"flexion": -20}, **back(48), **NOD(5), "scapula": {"protraction": 8, "elevation": -4}, "thigh": {"flexion": 66, "abduction": -3, "rotation": -8}, "foot": {"dorsiflexion": -28}, "upper_arm": {"flexion": 5, "abduction": 10}, "forearm": {"flexion": 25}}, hold={"seat": fl, "heel": fl})
    pose("staff_top", None, {**STAFF, **{f"{k}_01": {"flexion": 4} for k in ("index", "middle", "ring", "little")}, "root": {"flexion": 2}, **back(2), **NOD(0), "scapula": {"protraction": -8, "elevation": -9}, "shoulder": {"elevation": -8}, "thigh": {"flexion": 87, "abduction": -3, "rotation": -8}, "foot": {"dorsiflexion": 2}, "upper_arm": {"flexion": 0, "abduction": 4}, "forearm": {"flexion": 4}}, hold={"seat": fl, "heel": fl, "hip": PIN})
    for n, seat, heel, tip in (("staff_low", .004, .015, 0), ("staff_top", .011, .024, 1)):  # upright, the arms are 2 cm short of a flat palm: the fingers press
        G[n] = {"free": {**ARM1, **LEG, **DROP}, "spread": .04, "palms": 8 if tip else 30, "bones": 15, "within": {"forearm": 20, "thigh": 18}, "faces": PALMS, "bone": two("hand", "middle_01", .05, -.3 * tip, 1),
                "spots": HIPS, "points": {**side("seat", None, seat, None), **side("hip", None, None, 0), **side("heel", .048, heel, None), **side("ball", .052, None, None), **side("fingertip", .22, .004 if tip else .012, .12), **({} if tip else side("flat_palm", None, .003, None))}}
    sitting("staff_pose", [(0, "staff_low"), (.6, "staff_low"), (2.2, "staff_top"), (4.4, "staff_top")], 3.3)

    # ---- boat: from bent knees and feet on the floor the trunk leans back, the feet lift, then the knees straighten into a V over the sit bones
    BOAT = {**FLAT, "radius": {"supination": -80}, "forearm": {"flexion": 8}, "hand": {"flexion": 0}}; ROCK = {"hip": PIN}
    pose("boat_low", None, {**BOAT, "root": {"flexion": -12}, **back(8), **NOD(3), "thigh": {"flexion": 138, "abduction": -2}, "shin": {"flexion": 118}, "foot": {"dorsiflexion": -20}, "upper_arm": {"flexion": 50, "abduction": 6}, "forearm": {"flexion": 20}}, hold={"seat": fl, "heel": fl, "ball": fl})
    pose("boat_tuck", None, {**BOAT, "root": {"flexion": -36}, **back(8), **NOD(6), "thigh": {"flexion": 104, "abduction": -2}, "shin": {"flexion": 50}, "foot": {"dorsiflexion": -10}, "upper_arm": {"flexion": 54, "abduction": 4}}, hold=ROCK)
    pose("boat_top", None, {**BOAT, "root": {"flexion": -42}, **back(6), **NOD(7), "thigh": {"flexion": 95, "abduction": -4, "rotation": -8}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -20, "inversion": -4}, "upper_arm": {"flexion": 48, "abduction": 4}}, hold=ROCK)
    INWARD = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    G["boat_low"] = {"free": {**ARM1, **LEG, "shin": ["flexion"], "foot": ["dorsiflexion", "inversion"]}, "spread": .04, "bones": 30, "palms": 20, "soles": 40, "spots": HIPS, "faces": {**INWARD, "sole_r": UP, "sole_l": UP}, "within": {"forearm": 12, "hand": 15, "thigh": 12}, "bone": {**two("upper_arm", "hand", .10, -.42, 1), **two("thigh", "shin", -.02, 1.5, 1)},
                     "points": {**side("hip", None, .089, 0), **side("heel", .078, -.001, .40), **side("ball", .118, -.001, None)}}
    for n, lift, bend, knee in (("boat_tuck", .8, 0, 10), ("boat_top", 1, 1.05, 3)):
        G[n] = {"free": {**ARM1, **LEG, "shin": ["flexion"], "root": ["flexion"]}, "spread": .04, "bones": 40, "palms": 20, "spots": HIPS, "faces": INWARD, "within": {"root": 8, "shin": knee, "forearm": 8, "hand": 15}, "bone": {**two("upper_arm", "hand", .05, 0, 1), **two("thigh", "shin", -.05, lift, 1), **two("shin", "foot", -.05, bend, 1)}, "com": [0, .02], "points": side("hip", None, .089, 0)}
    # the trunk leans back first, with the feet still down, so that the weight is over the seat when they leave the floor
    pose("boat_lean", None, {**P["boat_low"]["angles"], "root": {"flexion": -32}, "thigh": {"flexion": 118, "abduction": -2}, "upper_arm": {"flexion": 54, "abduction": 4}}, hold=ROCK); G["boat_lean"] = {**G["boat_low"], "bone": {**G["boat_low"]["bone"], **two("upper_arm", "hand", .08, -.2, 1)}}
    pose("boat_peel", None, {**P["boat_lean"]["angles"], "root": {"flexion": -34}, "thigh": {"flexion": 120, "abduction": -2}}, hold=ROCK)
    G["boat_peel"] = {**G["boat_lean"], "within": {"forearm": 12, "hand": 15, "thigh": 12, "foot": 12}, "faces": INWARD, "bone": {**two("upper_arm", "hand", .06, -.1, 1), **two("thigh", "shin", -.02, 1.6, 1)}, "points": {**side("hip", None, .089, 0), **side("heel", .076, .09, .40), **side("ball", .112, None, None)}}
    sitting("boat_pose", [(0, "boat_low"), (.6, "boat_low"), (1.4, "boat_lean"), (1.8, "boat_peel", 1), (2.4, "boat_tuck", 1), (3.2, "boat_top"), (5.4, "boat_top")], 4.3)
    P["boat_low_go"]["hold"] = ROCK

    # ---- bound angle: the soles together in front of the pelvis, the hands on the ankles; the knees sink to the sides and the trunk grows tall
    BOUND = {**FLAT, "shin": {"flexion": 147, "rotation": -24}, "foot": {"dorsiflexion": 7, "inversion": 30}, "radius": {"supination": -140}, "hand": {"flexion": -20, "deviation": 5}}; LEGFREE = {**LEG, "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    pose("bound_low", None, {**BOUND, "root": {"flexion": -8}, **back(26), **NOD(5), "thigh": {"flexion": 116, "abduction": 48, "rotation": 52}, "upper_arm": {"flexion": 22, "abduction": 14, "rotation": -30}, "forearm": {"flexion": 40}}, hold={"seat": fl})
    pose("bound_top", None, {**BOUND, "root": {"flexion": 7}, **back(3), **NOD(0), "thigh": {"flexion": 120, "abduction": 62, "rotation": 56}, "upper_arm": {"flexion": 14, "abduction": 14, "rotation": -30}, "forearm": {"flexion": 40}}, hold={"hip": PIN})
    for n, high in (("bound_low", .30), ("bound_top", .20)):
        G[n] = {"free": {**ARM1, **LEGFREE}, "spread": .03, "bones": 15, "palms": 12, "soles": 12, "spots": HIPS, "within": {"hand": 16, "thigh": 16, "shin": 14},
                "faces": {"sole_r": [-1, .3, 0], "sole_l": [1, .3, 0], "palm_face": [.3, -1, -.2], "palm_face_l": [-.3, -1, -.2]}, "bone": {**two("hand", "middle_01", -.1, -.6, 1), **two("upper_arm", "forearm", .38, -1, .12)},
                "points": {**side("hip", None, .082, 0), **side("ball", .016, .040, None), **side("heel", .012, .050, .20), **side("foot_edge", None, .014, None), **side("knee", None, high, None), **side("flat_palm", .055, .118, .25)}}
    sitting("bound_angle", [(0, "bound_low"), (.6, "bound_low"), (2.4, "bound_top"), (4.6, "bound_top")], 3.5)
    P["bound_low_go"]["hold"] = {"hip": PIN}

    # ---- head-to-knee: the right leg straight, the left sole against its thigh; the trunk turns a little to the right and folds from the hips over the straight leg
    LEFTLEG = {"thigh_l": {"flexion": 120, "abduction": 60, "rotation": 54}, "shin_l": {"flexion": 145, "rotation": -22}, "foot_l": {"dorsiflexion": 7, "inversion": 28}}; LEGPAIR = {"thigh_l": LEG["thigh"], "shin_l": LEGFREE["shin"], "foot_l": LEGFREE["foot"], "thigh_r": LEG["thigh"]}
    HTK = {**FLAT, **LEFTLEG, "shin_r": {"flexion": 2}, "foot_r": {"dorsiflexion": 2}, "radius": {"supination": -120}, "hand": {"flexion": -10}}
    pose("headknee_low", None, {**HTK, "root": {"flexion": 0}, **back(2, -3), **NOD(1), "thigh_r": {"flexion": 86, "abduction": 5}, "upper_arm": {"flexion": 40, "abduction": 0}, "forearm": {"flexion": 14}}, hold={"below_hips": fl, "heel_r": fl})
    pose("headknee_top", None, {**HTK, "root": {"flexion": 26}, **back(48, -10), **NOD(3), "thigh_r": {"flexion": 113, "abduction": 5}, "upper_arm": {"flexion": 104, "abduction": -4}, "forearm": {"flexion": 14}}, hold={"hip": PIN})
    pose("headknee_mid", None, {**HTK, "root": {"flexion": 16}, **back(18, -8), **NOD(1), "thigh_r": {"flexion": 103, "abduction": 5}, "upper_arm": {"flexion": 72, "abduction": -2}, "forearm": {"flexion": 14}}, hold={"hip": PIN})
    for n, joint, y, z, out in (("headknee_low", "thigh_r", -.30, .085, .075), ("headknee_mid", "shin_r", -.08, .085, .06), ("headknee_top", "foot_r", -.03, .06, .066)):
        G[n] = {"free": {**ARM1, **LEGPAIR, "scapula": ["protraction"]}, "spread": .03, "palms": 8, "soles": 12, "spots": {**HIPS, "on_r": [joint, [-out, y, z]], "on_l": [joint, [out, y, z]]}, "within": {"hand": 16, "thigh_l": 25, "shin_l": 14, "thigh_r": 12, "scapula": 16, "forearm": 30},
                "faces": {"sole_l": [1, .3, 0], **({"palm_face": [.9, -.5, 0], "palm_face_l": [-.9, -.5, 0]} if joint == "foot_r" else PALMS)}, "bones": 12, **({"bone": two("upper_arm", "forearm", .35, -1, .25)} if joint == "thigh_r" else {}), "meet": {f"flat_palm_{x}>on_{x}": [0, 0, 0] for x in "rl"},
                "points": {**side("hip", .0873, .095, 0), "heel_r": [-.13, .024, None], "ball_r": [-.180, None, None], "ball_l": [.020, .044, None], "heel_l": [.022, .050, .22], "foot_edge_l": [None, .014, None], "knee_l": [None, .167, None]}}
    sitting("head_to_knee", [(0, "headknee_low"), (.6, "headknee_low"), (1.8, "headknee_mid", 1), (3.0, "headknee_top"), (5.4, "headknee_top")], 4.2)
    P["headknee_low_go"]["hold"] = {"hip": PIN, "heel_r": fl}

    # ---- easy pose: the shins crossed, the right one in front, each foot under the other knee; the trunk rises from a slump
    EASY = {**{f"{k}_0{i}": {"flexion": 14} for k in ("index", "middle", "ring", "little") for i in (1, 2)}, "shin": {"flexion": 135, "rotation": -24}, "foot": {"dorsiflexion": 6, "inversion": 32}, "radius": {"supination": -130}, "hand": {"flexion": -15}, "forearm": {"flexion": 25}}
    pose("easy_low", None, {**EASY, "root": {"flexion": -14}, **back(34), **NOD(5), "thigh": {"flexion": 110, "abduction": 30, "rotation": 58}, "upper_arm": {"flexion": 40, "abduction": 10}}, hold={"seat": fl})
    pose("easy_top", None, {**EASY, "root": {"flexion": 3}, **back(2), **NOD(0), "thigh": {"flexion": 125, "abduction": 30, "rotation": 58}, "upper_arm": {"flexion": 40, "abduction": 10}}, hold={"hip": PIN})
    for n in ("easy_low", "easy_top"):
        G[n] = {"free": {**ARM1, **LEGFREE}, "spread": .03, "bones": 15, "palms": 10, "spots": {**HIPS, "ankle_r": ["foot_r", [0, 0, 0]], "ankle_l": ["foot_l", [0, 0, 0]], "cap_r": ["shin_r", [0, .03, .075]], "cap_l": ["shin_l", [0, .03, .075]]}, "within": {"hand": 25, "foot": 20, "thigh": 16, "shin": 14},
                "faces": {"palm_face": [0, -1, -.4], "palm_face_l": [0, -1, -.4]}, "bone": {**two("thigh", "shin", .25, .14, .30), **two("upper_arm", "forearm", .4, -.85, .35)}, "meet": {f"flat_palm_{x}>cap_{x}": [0, 0, 0] for x in "rl"}, 
                "points": {**side("hip", None, .079, 0), "ankle_r": [.08, .062, .31], "ankle_l": [-.08, .062, .20], **side("ball", None, .046, None), **side("foot_edge", None, .020, None), **side("knee", None, .275, None)}}
    sitting("easy_pose", [(0, "easy_low"), (.6, "easy_low"), (2.2, "easy_top"), (4.4, "easy_top")], 3.3)
    P["easy_low_go"]["hold"] = {"hip": PIN}
