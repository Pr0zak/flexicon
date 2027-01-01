"""Yoga on the floor: puppy, dolphin, four-limbed staff, camel and side plank."""
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip, between, there, arms, pair, onfeet = (L[k] for k in ("pose", "clip", "between", "there", "arms", "pair", "onfeet"))
    FLAT, ARMS, UP, fl, PALMS, KNEEL, CK, CF, ALL4 = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "PALMS", "KNEEL", "CK", "CF", "ALL4"))
    each = lambda k, v: {f"{k}_r": v, f"{k}_l": v}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    arch = lambda *v: {f"spine_0{i + 1}": {"flexion": -x} for i, x in enumerate(v)}
    trunk = lambda d: {f"spine_0{i}": d for i in range(1, 6)}
    ARM1 = {**ARMS, "hand": ["flexion"]}; DOWN = [0, -1, 0]

    # ---- puppy: from hands and knees the hands slide forward and the chest sinks, the hips stay over the knees
    HIP = {**side("knee", .10, 0, 0), **side("instep", .10, .002, None)}
    def puppy(n, root, bow, thigh, arm, hand, z, head=None, bend=4, y=.008):
        pose(n, None, {**ALL4, "root": {"flexion": root}, **arch(*[bow] * 5), "neck": {"flexion": -4}, "thigh": {"flexion": thigh, "abduction": 1}, "upper_arm": {"flexion": arm, "abduction": 6, "rotation": -30}, "forearm": {"flexion": bend}, "hand": {"flexion": hand}}, hold=KNEEL)
        G[n] = {"free": {**ARM1, **CF, "spine": ["flexion"], **({"neck": ["flexion"]} if head else {})}, "spread": .06, "palms": 25, "faces": PALMS, "bones": 60, "bone": {"thigh_r>shin_r": DOWN, "thigh_l>shin_l": DOWN},
                "within": {"root": 12, "forearm": 6, **trunk(3), "neck_01": 10, "neck_02": 10, "head": 10}, "points": {**HIP, **side("flat_palm", .19, y, z), **({"forehead": [None, head, None]} if head else {})}}
    puppy("puppy_low", 90, 0, 90, 88, -88, .50); puppy("puppy_q1", 101, 1, 101, 112, -66, .64); puppy("puppy_mid", 110, 1.5, 110, 134, -46, .77, y=.013); puppy("puppy_q3", 119, 2.5, 119, 152, -30, .88, y=.022)
    puppy("puppy_top", 127, 3, 127, 168, -16, .97, .014, y=.024)
    clip("puppy_pose", [(0, "puppy_low"), (.5, "puppy_low"), (1.2, "puppy_q1", 1), (1.9, "puppy_mid", 1), (2.6, "puppy_q3", 1), (3.4, "puppy_top"), (5.6, "puppy_top")], 4.5)

    # ---- dolphin: on knees and forearms with the toes tucked; the knees lift, the hips rise and the legs straighten
    FORE = {"forearm": fl, "ball": fl}
    def dolphin(n, root, arm, bend, thigh, shin, foot, toes, turn, knee=None, heel=None, hold=FORE):
        pose(n, None, {**FLAT, "root": {"flexion": root}, "neck": {"flexion": -4}, "upper_arm": {"flexion": arm, "abduction": 0, "rotation": -4}, "forearm": {"flexion": bend}, "radius": {"supination": -160}, "hand": {"flexion": -4},
             "thigh": {"flexion": thigh, "abduction": 3, "rotation": turn}, "shin": {"flexion": shin}, "foot": {"dorsiflexion": foot, "inversion": 8}, "toes": {"extension": toes}}, hold=hold)
        G[n] = {"free": {**ARM1, "root": ["flexion"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "spread": .05, "palms": 20, "soles": 30 if heel else 12, "faces": {**PALMS, "toes_r": UP, "toes_l": UP}, "bones": 60, "bone": {f"forearm_{x}>hand_{x}": [0, -.02, 1] for x in "rl"},
                "within": {"root": 10, "thigh": 15, "shin": 15, "foot": 12, "toes": 20}, "points": {**side("forearm", .17, .002, 0), **side("flat_palm", None, .006, None), **side("ball", .13, 0, -.925), **side("knee", None if heel else .10, knee, None), **side("heel", .082, heel, None), **side("tip", .135, None, None)}, "spots": {f"tip_{x}": [f"toes_{x}", [0, -.012, .06]] for x in "rl"}}  # the heel behind the ball, the toes forward: the feet do not turn
    dolphin("dolphin_low", 108, 108, 90, 112, 95, 30, 70, 12, knee=-.006, hold={**FORE, "knee": fl})
    def tucked(n):  # the shin turns in, so that the heel stays behind the ball of the foot
        P[n]["angles"] |= {"shin": {"flexion": P[n]["angles"]["shin"]["flexion"], "rotation": -20}, "foot": {"dorsiflexion": 32, "inversion": 18}}; q = G[n]
        q["free"]["shin"] = ["flexion", "rotation"]; q["within"] |= {"shin": 20, "foot": 25, "toes": 30}; q |= {"floor": .5, "limits": 1, "margin": 3, "soles": 24}
    tucked("dolphin_low")
    P["dolphin_leave"] = {**P["dolphin_low"], "hold": FORE}; G["dolphin_leave"] = G["dolphin_low"]
    dolphin("dolphin_lift", 118, 122, 88, 118, 76, 22, 48, 8); dolphin("dolphin_mid", 130, 138, 84, 115, 34, 12, 36, 0, heel=.10); tucked("dolphin_lift"); dolphin("dolphin_q3", 138, 148, 80, 107, 12, 12, 26, -8, heel=.075); dolphin("dolphin_top", 144, 156, 78, 101, 3, 12, 20, -8, heel=.05)
    for n in ("dolphin_mid", "dolphin_q3", "dolphin_top"): G[n] |= {"limits": 1, "margin": 3}
    clip("dolphin_pose", [(0, "dolphin_low"), (.6, "dolphin_leave"), (1.4, "dolphin_lift", 1), (2.2, "dolphin_mid", 1), (2.9, "dolphin_q3", 1), (3.7, "dolphin_top"), (5.8, "dolphin_top")], 4.8)

    # ---- four-limbed staff: from the plank the elbows bend back along the ribs until the upper arms are level; the feet roll forward over the toes
    ahead = lambda deg, *xs: {f"hand_{x}>middle_01_{x}": [(-1 if x == "r" else 1) * sin(radians(deg)), .06, cos(radians(deg))] for x in xs or "rl"}  # the fingers of a planted hand point forward, this many degrees outward: without it the hand turns on the floor
    ON = {"flat_palm": fl, "ball": fl}
    def staff(n, root, arm, bend, foot, abd, **goal):
        pose(n, None, {**P["plank_top"]["angles"], "root": {"flexion": root}, "neck": {"flexion": -5}, "upper_arm": {"flexion": arm, "abduction": abd, "rotation": -20}, "forearm": {"flexion": bend}, "radius": {"supination": -145}, "hand": {"flexion": -88}, "thigh": {"flexion": 0, "abduction": 3, "rotation": -20}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": foot}, "toes": {"extension": 60}}, hold=ON)
        G[n] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["abduction"], "foot": ["dorsiflexion"], "toes": ["extension"]}, "spread": .05, "palms": 20, "soles": 20, "faces": {**PALMS, "toes_r": UP, "toes_l": UP}, "within": {"root": 8, "toes": 18, "forearm": 25}, "bones": 60, "bone": ahead(5), "limits": 1, "margin": 3, **({} if n == "chaturanga_low" else {"like": ["chaturanga_low", ["ball_r", "ball_l"]]}),
                "points": {**side("flat_palm", .20, .004, 0), **(side("ball", .13, 0, None) if n == "chaturanga_low" else {})}, **goal}
    staff("chaturanga_top", 71, 70, 2, 14, -2); G["chaturanga_top"]["within"]["forearm"] = 4
    staff("chaturanga_q1", 75, 48, 30, 18, 6); staff("chaturanga_mid", 78, 30, 54, 22, 12); staff("chaturanga_q3", 81, 12, 74, 25, 15)
    staff("chaturanga_low", 84, -6, 92, 28, 16, bone={**{f"upper_arm_{x}>forearm_{x}": [m * .26, 0, -1] for x, m in (("r", -1), ("l", 1))}, **{f"forearm_{x}>hand_{x}": [0, -1, .05] for x in "rl"}, **ahead(5)})
    clip("chaturanga", [(0, "chaturanga_top"), (.6, "chaturanga_top"), (1.2, "chaturanga_q1", 1), (1.7, "chaturanga_mid", 1), (2.2, "chaturanga_q3", 1), (2.9, "chaturanga_low"), (4.7, "chaturanga_low")], 3.8)

    # ---- camel: kneeling upright, the hands go to the back of the pelvis, the chest lifts and the back bends, then the hands reach for the heels
    SHINS = {**side("knee", .10, 0, 0), **side("instep", .10, 0, None)}
    PELV = {"spots": {"loin_r": ["pelvis", [-.06, .06, -.145]], "loin_l": ["pelvis", [.06, .06, -.145]], "hipmid": ["pelvis", [0, 0, 0]]}}
    def camel(n, root, bow, neck, arm, abd, rot, bend, turn, hand, hips=0, **goal):
        pose(n, None, {**FLAT, "root": {"flexion": root}, **arch(*bow), "neck": {"flexion": neck}, "thigh": {"flexion": root, "abduction": 1}, "shin": {"flexion": 90}, "foot": {"dorsiflexion": -60}, "toes": {"extension": -36},
             "upper_arm": {"flexion": arm, "abduction": abd, "rotation": rot}, "forearm": {"flexion": bend}, "radius": {"supination": turn}, "hand": {"flexion": hand}, **goal.pop("more", {})}, hold=KNEEL)
        G[n] = {**PELV, "free": {**ARM1, "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "root": ["flexion"], "spine": ["flexion"], **goal.pop("free", {})}, "spread": .06, "palms": 15, "bones": 30, "within": {"root": 6, **trunk(1.5), **goal.pop("within", {})},
                "points": {**SHINS, "hipmid": [0, None, hips]}, **goal}
    BACKHAND = {"meet": {"flat_palm_r>loin_r": [0, 0, 0], "flat_palm_l>loin_l": [0, 0, 0]}}
    camel("camel_low", 0, (0, 0, 0, 0, 0), 0, 2, 7, 0, 8, -85, 0, hips=-.037, faces=L["IN"], bone={"upper_arm_r>hand_r": [-.18, -1, .04], "upper_arm_l>hand_l": [.18, -1, .04]})
    camel("camel_out", 0, (1, 1, 1, 1, 1), 0, -24, 26, 20, 60, -60, -10, hips=-.02, points={**SHINS, "hipmid": [0, None, -.02], **side("flat_palm", .22, .58, -.13)})
    camel("camel_hands", -3, (2, 2, 2, 2, 2), 0, -45, 22, 20, 85, -40, -30, hips=0, **BACKHAND)
    camel("camel_mid", -9, (6, 6, 6, 5, 5), -3, -50, 20, 20, 85, -40, -30, hips=.02, **BACKHAND)
    camel("camel_top", -15, (10, 10, 10, 8, 8), -5, -58, 18, 20, 80, -40, -30, hips=.04, **BACKHAND)
    clip("camel_pose", [(0, "camel_low"), (.5, "camel_low"), (1.0, "camel_out", 1), (1.6, "camel_hands"), (2.0, "camel_hands"), (2.8, "camel_mid", 1), (3.7, "camel_top"), (5.8, "camel_top")], 4.8)

    # ---- side plank: on the right hand and the outer edge of the right foot, the left foot on the right; the hips lift into one line, the left arm rises
    EDGE = {"flat_palm_r": fl, "foot_edge_r": fl}; X = lambda k, v: {f"{k}_r": v}
    def vasi(n, tilt, bend, hip, arm_l, out=60, **goal):
        pose(n, None, {**FLAT, "root": {"side_bend": tilt - hip}, "pelvis": {"side_bend": hip}, **{f"spine_0{i + 1}": {"side_bend": v * bend} for i, v in enumerate((.1, .2, .25, .25, .2))}, "thigh_r": {"flexion": 2, "abduction": -hip}, "thigh_l": {"flexion": 2, "abduction": hip - 4}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": 0},
             "upper_arm_r": {"flexion": 4, "abduction": out}, "forearm_r": {"flexion": 2}, "radius_r": {"supination": -55}, "hand_r": {"flexion": -90}, **arm_l}, hold=EDGE)
        G[n] = {"free": {**{f"{k}_r": v for k, v in ARM1.items()}, "root": ["flexion", "side_bend"], "scapula_r": ["elevation"], "foot_r": ["inversion"]}, "soles": 50, "spread": .05, "palms": 20, "bones": 60, **({} if n == "vasi_top" else {"like": ["vasi_top", ["flat_palm_r"]]}), "faces": {"palm_face": DOWN, "sole_r": [-.9, .44, 0]}, "within": {"root": 5, "foot_r": 25, "forearm_r": 3, "hand_r": 14, "upper_arm_r": 25, "scapula_r": 6, "radius_r": 15},
                "points": {**({"flat_palm_r": [None, .016, -.065]} if n == "vasi_top" else {}), "foot_edge_r": [0, 0, 0]}, "bone": {"upper_arm_r>hand_r": [0, -1, 0], "hand_r>middle_01_r": [-.83, .06, -.56]}, "com": [None, -.03], **goal}
    LARM = lambda f, a, r=0, b=4, s=-85: {"upper_arm_l": {"flexion": f, "abduction": a, "rotation": r}, "forearm_l": {"flexion": b}, "radius_l": {"supination": s}, "hand_l": {"flexion": 0}}
    vasi("vasi_low", -69, 25, 10, LARM(4, 8), 38); vasi("vasi_mid", -68, 13, 5, LARM(8, 45), 46); vasi("vasi_high", -66, 2, 0, LARM(6, 85)); vasi("vasi_top", -66, 0, 0, LARM(4, 113))
    clip("side_plank", [(0, "vasi_low"), (.6, "vasi_low"), (1.5, "vasi_mid", 1), (2.3, "vasi_high", 1), (3.1, "vasi_top"), (5.2, "vasi_top")], 4.2)
