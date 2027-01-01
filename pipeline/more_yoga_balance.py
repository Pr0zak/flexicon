"""Yoga on the feet: wide-legged forward bend, pyramid, warrior 3 and half moon."""
import math

def add(L):
    P, C, G, M = (L[k] for k in ("P", "C", "G", "M"))
    pose, clip, between = (L[k] for k in ("pose", "clip", "between"))
    FEET, FLAT, ARMS, LEGS3B, UP, IN, fl, back = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "IN", "fl", "back"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    DOWN = [0, -1, 0]; ARM1 = {**ARMS, "hand": ["flexion"]}; SOLES = {"sole_r": UP, "sole_l": UP}
    hang = lambda x, z=.04: {"upper_arm_r>hand_r": [-x, -1, z], "upper_arm_l>hand_l": [x, -1, z]}
    ATSIDE = {"upper_arm": {"flexion": 2, "abduction": 6}, "forearm": {"flexion": 6}, "radius": {"supination": -85}}

    # ---- wide-legged forward bend: the feet wide apart and parallel, the hips fold until the hands are on the floor under the shoulders
    AHEAD = {"hand_r>middle_01_r": [-.21, .05, 1], "hand_l>middle_01_l": [.21, .05, 1]}  # the fingers keep one direction while the hands are set down
    WIDE = {**side("heel", .44, 0, 0), **side("ball", .45, 0, .138)}
    def wide(n, root, thigh, abd, bow, com, arm, **goal):
        pose(n, None, {**FLAT, "root": {"flexion": root}, **back(bow), "neck": {"flexion": 4 if bow else 0}, "thigh": {"flexion": thigh, "abduction": abd}, "shin": {"flexion": 3 + root / 18}, "foot": {"dorsiflexion": 0, "inversion": -20}, **arm}, hold=FEET)
        G[n] = {"free": {**ARM1, **LEGS3B, "root": ["flexion"]}, "soles": 50, "bones": 40, "palms": 15, "spread": .04, "within": {"shin": 4, "root": 12, "thigh": 40, "forearm": 90 if n == "wide_top" else 8, **goal.pop("within", {})}, "faces": {**SOLES, **goal.pop("faces", {})}, "points": {**WIDE, **goal.pop("points", {})}, "com": [0, com], **goal}
    wide("wide_low", 2, 4, 25, 0, .06, ATSIDE, faces=IN, bone={**hang(.16), "spine_01>neck_01": UP})
    wide("wide_mid", 62, 64, 25, 4, .05, {"upper_arm": {"flexion": 60, "abduction": 4}, "forearm": {"flexion": 10}, "radius": {"supination": -115}}, bone={**hang(.06, .08), "spine_01>neck_01": [0, .42, 1]})
    wide("wide_q1", 32, 34, 25, 2, .06, {"upper_arm": {"flexion": 32, "abduction": 5}, "forearm": {"flexion": 8}, "radius": {"supination": -100}}, bone={**hang(.11, .06), "spine_01>neck_01": [0, 1, .6]})
    wide("wide_q3", 92, 94, 25, 8, .08, {"upper_arm": {"flexion": 82, "abduction": 4, "rotation": -5}, "forearm": {"flexion": 25}, "radius": {"supination": -130}, "hand": {"flexion": -62}, "thigh": {"flexion": 108, "abduction": 25, "rotation": -20}, "foot": {"dorsiflexion": 0, "inversion": 28}}, bone={**hang(.05, .08), "spine_01>neck_01": [0, -.12, 1]})
    wide("wide_top", 124, 126, 25, 12, .07, {"upper_arm": {"flexion": 100, "abduction": 8, "rotation": -10}, "forearm": {"flexion": 60}, "radius": {"supination": -140}, "hand": {"flexion": -75}}, faces={"palm_face": DOWN, "palm_face_l": DOWN},
         points=side("flat_palm", .19, .008, .14), bone={"spine_01>neck_01": [0, -.72, .69], **AHEAD})
    P["wide_near"] = dict(P["wide_top"]); G["wide_near"] = {**G["wide_top"], "points": {**G["wide_top"]["points"], **side("flat_palm", .19, .04, .14)}}  # just above the floor, the hands already turned as they will lie
    clip("wide_fold", [(0, "wide_low"), (.5, "wide_low"), (1.1, "wide_q1", 1), (1.7, "wide_mid", 1), (2.3, "wide_q3", 1), (2.75, "wide_near", 1), (3.15, "wide_top"), (5.5, "wide_top")], 4.2)

    # ---- pyramid: the right foot in front, the left behind and turned out, both legs straight; the trunk folds over the front leg
    STEP = {"heel_r": [-.12, 0, .35], "ball_r": [-.125, 0, .488], "heel_l": [.12, 0, -.34], "ball_l": [.195, 0, -.223]}
    def pyramid(n, root, front, rear, bow, com, arm, **goal):
        pose(n, None, {**FLAT, "root": {"flexion": root}, **back(bow), "neck": {"flexion": 4 if bow else 0}, "thigh_r": {"flexion": front, "abduction": 0}, "thigh_l": {"flexion": rear, "abduction": 2, "rotation": 30}, "shin": {"flexion": 3 + root / 16}, "foot_r": {"dorsiflexion": -22}, "foot_l": {"dorsiflexion": 22}, **arm}, hold=FEET)
        G[n] = {"free": {**ARM1, **LEGS3B, "root": ["flexion", "rotation", "side_bend"]}, "soles": 50, "bones": 40, "palms": 15, "spread": .04, "within": {"shin": 4, "root": 12, "thigh": 30, **goal.pop("within", {})}, "faces": {**SOLES, **goal.pop("faces", {})}, "points": {**STEP, **goal.pop("points", {})}, "com": [.02, com], **goal}
    pyramid("pyramid_low", 2, 26, -20, 0, .08, ATSIDE, faces=IN, bone={**hang(.16), "spine_01>neck_01": UP})
    pyramid("pyramid_mid", 58, 82, 36, 4, .12, {"upper_arm": {"flexion": 60, "abduction": 4}, "forearm": {"flexion": 10}, "radius": {"supination": -115}}, bone={**hang(.06, .08), "spine_01>neck_01": [0, .5, 1]})
    pyramid("pyramid_top", 112, 128, 88, 12, .14, {"upper_arm": {"flexion": 108, "abduction": 8}, "forearm": {"flexion": 25}, "radius": {"supination": -150}},
            points={"fingertip_r": [-.25, .012, .50], "fingertip_l": [.04, .012, .50]}, faces={"palm_face": [0, 0, -1], "palm_face_l": [0, 0, -1]}, bone={"spine_01>neck_01": [-.05, -.52, .85]})
    clip("pyramid_pose", [(0, "pyramid_low"), (.5, "pyramid_low"), (1.7, "pyramid_mid", 1), (2.9, "pyramid_top"), (5.2, "pyramid_top")], 4)

    # ---- warrior 3: the weight goes onto the right foot, then trunk and left leg tip over the right hip together until both are level, the arms forward
    ONLY = {"heel_r": fl, "ball_r": fl}; LEG3 = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    TWO = {"heel_r": [-.09, 0, 0], "ball_r": [-.10, 0, .138], "heel_l": [.09, 0, 0], "ball_l": [.10, 0, .138]}
    STAND2 = {"free": {**ARMS, **LEG3("r"), **LEG3("l"), "root": ["flexion", "side_bend"]}, "soles": 40, "bones": 40, "palms": 15, "spread": .04, "within": {"thigh": 30, "shin": 3}, "faces": {**SOLES, **IN}, "bone": {**hang(.16), "spine_01>neck_01": UP}, "points": TWO}
    pose("war3_stand", None, {**FLAT, "thigh": {"flexion": 4, "abduction": 3, "rotation": 4}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 1}, **ATSIDE}, hold=FEET); G["war3_stand"] = {**STAND2, "com": [0, .07]}
    P["war3_shift"] = {**P["war3_stand"]}; G["war3_shift"] = {**STAND2, "com": [-.10, .07]}
    P["war3_leave"] = {**P["war3_shift"], "hold": ONLY}; G["war3_leave"] = G["war3_shift"]
    def war3(n, tip, arm, turn, reach, toe=0, off=-.085, knee=3, swing=0):
        u = tip / 88; a = math.radians(tip); line = [0, math.cos(a), math.sin(a)]; b = a - math.radians(swing); leg = [.02, -math.cos(b), -math.sin(b)]
        pose(n, None, {**FLAT, "root": {"flexion": tip}, "neck": {"flexion": -6 * u}, "thigh_r": {"flexion": tip + 3, "abduction": -5, "rotation": 4}, "shin_r": {"flexion": 5}, "foot_r": {"dorsiflexion": 2}, "thigh_l": {"flexion": swing, "abduction": 2, "rotation": 0}, "shin_l": {"flexion": knee}, "foot_l": {"dorsiflexion": toe},
             "upper_arm": {"flexion": arm, "abduction": 5}, "forearm": {"flexion": 4}, "radius": {"supination": turn}}, hold=ONLY)
        G[n] = {"free": {**ARM1, "root": ["flexion", "side_bend", "rotation"], **LEG3("r"), "thigh_l": ["flexion", "abduction"]}, "soles": 60, "bones": 50, "palms": 15, "spread": .05, "within": {"root": 8, "shin_r": 4, "thigh_r": 14, "thigh_l": 10, "forearm": 4, "foot_r": 14}, "faces": {"sole_r": UP, **IN},
                "points": {"heel_r": TWO["heel_r"], "ball_r": TWO["ball_r"]}, "bone": {"spine_01>neck_01": line, "thigh_l>shin_l": leg, "upper_arm_r>hand_r": [-reach[0], *reach[1:]], "upper_arm_l>hand_l": reach}, "com": [off, .08]}
    war3("war3_peel", 7, 10, -85, [.16, -1, .06], 12, knee=62, swing=40); war3("war3_q1", 22, 30, -85, [.12, -1, .25], 8, knee=48, swing=12); war3("war3_mid", 45, 75, -85, [.12, -.5, 1], 2, knee=20); war3("war3_q3", 68, 125, -85, [.10, -.15, 1]); war3("war3_top", 87, 165, -85, [.08, .0, 1])
    clip("warrior_3", [(0, "war3_stand"), (.5, "war3_stand"), (1.2, "war3_shift"), (1.4, "war3_leave"), (1.75, "war3_peel", 1), (2.1, "war3_q1", 1), (2.7, "war3_mid", 1), (3.3, "war3_q3", 1), (4.0, "war3_top"), (6.2, "war3_top")], 5)

    # ---- half moon: the right fingertips are on the floor ahead of the bent right leg; the right leg straightens while the left lifts until it is level
    # the pelvis tips over the right hip half turned to the floor and opens as the left leg rises
    FROM = {"heel_r": [0, 0, 0], "ball_r": [-.133, 0, .036], "ball_l": [.591, 0, .087]}; RIGHT = {k: v for k, v in FROM.items() if k[-1] == "r"}
    L["PLACES"]["right_tips"] = {"region": ["index_03_r", "middle_03_r", "ring_03_r"]}; TIPS = {"right_tips": fl}; TIP = [-.47, -.005, -.06]
    def moon(n, root, hip_r, knee, ankle, hip_l, arm_r, arm_l, line, chest, hold, points, bone, com, foot_l=(0, 0), toes_l=0, turn=4, **goal):
        v = lambda a: {"flexion": a[0], "abduction": a[1], "rotation": a[2]}; w = goal.pop("faces", {})
        pose(n, None, {**FLAT, "root": {"side_bend": root[0], "rotation": root[1]}, "spine": {"rotation": turn}, "spine_01": {"rotation": turn / 2 - turn}, "thigh_r": v(hip_r), "shin_r": {"flexion": knee}, "foot_r": {"dorsiflexion": ankle}, "thigh_l": v(hip_l), "shin_l": {"flexion": 2}, "foot_l": {"dorsiflexion": foot_l[0], "inversion": foot_l[1]}, "toes_l": {"extension": toes_l},
             "upper_arm_r": v(arm_r), "upper_arm_l": v(arm_l), "forearm": {"flexion": 3}, "radius": {"supination": -60}}, hold=hold)
        G[n] = {"free": {**ARM1, "root": ["flexion", "side_bend", "rotation"], "spine": ["side_bend", "rotation"], **LEG3("r"), **LEG3("l"), **({"toes_l": ["extension"]} if toes_l else {})}, "soles": 50, "bones": 50, "palms": 12, "spread": .05, "within": {"spine_01": 1.5, **{f"spine_0{i}": 3 for i in range(2, 6)}, "root": 20, "thigh": 35, "shin_r": 20, "shin_l": 3, "forearm": 4, "toes_l": 25}, "faces": {"sole_r": UP, **w},
                "points": points, "bone": {"spine_01>neck_01": line, "upper_arm_r>upper_arm_l": chest, **bone}, "com": com, **goal}
    UPARM = {"upper_arm_l>hand_l": UP}; OPEN = {"palm_face_l": [0, 0, 1]}
    moon("moon_down", (-87, -58), (128, 24, -36), 58, 20, (49, -26, 50), (60, 60, 0), (0, 85, 20), [-1, .05, 0], [0, 1, .6], {**ONLY, "ball_l": fl, **TIPS}, {**FROM, "fingertip_r": TIP}, {"upper_arm_l>hand_l": [0, .9, .45]}, [-.12, .045], (10, 10), 35, faces={**OPEN, "toes_l": UP}, bones=8, palms=6, spread=.01, soles=80); G["moon_down"]["within"] |= {"thigh_r": 9, "shin_r": 30, "shin_l": 25, "root": 48}; P["moon_down"]["angles"]["thigh_r"] = {"flexion": 115, "abduction": 18, "rotation": -36}
    moon("moon_lift", (-88, -48), (112, 22, -44), 45, 16, (35, -20, 25), (75, 65, 0), (-10, 75, 60), [-1, .0, 0], [0, 1, .5], {**ONLY, **TIPS}, {**RIGHT, "fingertip_r": TIP}, {"upper_arm_l>hand_l": [0, 1, .3], "thigh_l>foot_l": [1, -.62, 0], "thigh_r>shin_r": [-.45, -.89, .03], "shin_r>foot_r": [.28, -.96, .0]}, [-.15, .06], faces=OPEN, bones=15, spread=.02); G["moon_lift"]["within"]["thigh_r"] = 10
    moon("moon_mid", (-93, -50), (119, 36, -34), 32, 12, (19, -15, 5), (45, 75, 0), (0, 80, 40), [-1, -.06, 0], [0, 1, .4], {**ONLY, **TIPS}, {**RIGHT, "fingertip_r": TIP}, {"upper_arm_l>hand_l": [0, 1, .2], "thigh_l>foot_l": [1, -.38, 0], "thigh_r>shin_r": [-.35, -.93, .03], "shin_r>foot_r": [.2, -.98, .0]}, [-.16, .03], faces=OPEN, bones=15, spread=.02); G["moon_mid"]["within"]["thigh_r"] = 16
    moon("moon_top", (-99, -35), (103, 54, -26), 4, 0, (5, -7, 1), (25, 85, 20), (0, 75, 50), [-1, -.15, 0], [0, 1, .1], {**ONLY, **TIPS}, {**RIGHT, "fingertip_r": TIP}, {**UPARM, "thigh_l>foot_l": [1, 0, 0], "thigh_r>foot_r": [0, -1, .0]}, [-.12, .03], turn=5, faces=OPEN)
    P["moon_leave"] = {**P["moon_down"], "hold": P["moon_lift"]["hold"]}; G["moon_leave"] = G["moon_down"]
    for n in ("moon_down", "moon_leave", "moon_lift", "moon_mid", "moon_top"): G[n] |= {"soles": 120, "limits": .6, "floor": .5, "weigh": 3}
    for n, z in (("moon_down", .125),): G[n]["spots"] = {"right_knee": ["shin_r", [0, 0, 0]]}; G[n]["points"] = {**G[n]["points"], "right_knee": [None, None, z]}  # the knee over the foot
    clip("half_moon", [(0, "moon_down"), (.5, "moon_leave"), (1.25, "moon_lift", 1), (1.9, "moon_mid", 1), (2.9, "moon_top"), (5.2, "moon_top")], 4)
