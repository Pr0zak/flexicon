"""Yoga: garland, reclined bound angle, reclined hand-to-big-toe, gate, dancer and bow."""
from math import cos, radians, sin

def add(L):
    P, C, G, M, PLACES = (L[k] for k in ("P", "C", "G", "M", "PLACES"))
    pose, clip = (L[k] for k in ("pose", "clip"))
    FEET, FLAT, ARMS, UP, IN, fl, back, NOD, PALMS, S, GRIP, fingers = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "IN", "fl", "back", "NOD", "PALMS", "S", "GRIP", "fingers"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    spots = lambda k, j, x, y, z: {f"{k}_r": [f"{j}_r", [-x, y, z]], f"{k}_l": [f"{j}_l", [x, y, z]]}
    arch = lambda *v: {f"spine_0{i + 1}": {"flexion": -x} for i, x in enumerate(v)}
    trunk = lambda d: {f"spine_0{i}": d for i in range(1, 6)}
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    DOWN = [0, -1, 0]; PIN = {"pin": True}; ARM1 = {**ARMS, "hand": ["flexion", "deviation"]}; SHOULDER = {"scapula": ["protraction", "elevation"], "shoulder": ["elevation"]}
    LEG = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    ATSIDE = {"upper_arm": {"flexion": 2, "abduction": 6}, "forearm": {"flexion": 6}, "radius": {"supination": -85}}

    # ---- garland: the feet a little wider than the hips and turned out; the hips sink between the heels, the palms meet and the elbows come inside the knees
    OUTFEET = {**side("heel", .17, 0, 0), **side("ball", .262, 0, .104)}
    def garland(n, lean, bow, thigh, abd, knee, ankle, hip, out, com, arm, heart=(0, 0, .25), **goal):
        k = "garland_pose_" + n
        pose(k, None, {**FLAT, "root": {"flexion": lean}, **back(bow), "neck": {"flexion": -(lean + bow) / 5}, "thigh": {"flexion": thigh, "abduction": abd, "rotation": 33 - .2 * knee}, "shin": {"flexion": knee, "rotation": -min(30, .32 * knee)}, "foot": {"dorsiflexion": ankle}, **arm}, hold=FEET)
        G[k] = {"free": {**ARMS, "hand": ["flexion"], **LEG, "shin": ["flexion", "rotation"] if n != "stand" else ["flexion"], "root": ["flexion"]}, "spread": .03, "even": True, "soles": 60, "bones": 30, "palms": 20, "weigh": 3, "spots": {"heart": ["spine_05", [*heart]], **spots("hips", "thigh", 0, 0, 0), **spots("elbow", "forearm", 0, 0, 0), **spots("inner", "thigh", -.108, -.345, .02)},
                "within": {"root": 5, "thigh": 35, "shin": 14, "foot": 20}, "points": {**OUTFEET, **side("hips", None, hip, None), **(side("knee", out, None, None) if out else {})}, "com": [0, com], **goal, "faces": {"sole_r": UP, "sole_l": UP, **goal.get("faces", IN)}}
    PRAY = {"upper_arm": {"flexion": 30, "abduction": 18, "rotation": -45}, "forearm": {"flexion": 120}, "radius": {"supination": -80}, "hand": {"flexion": -50}}; PRAYER = {"flat_palm_r>heart": [-.005, 0, 0], "flat_palm_l>heart": [.005, 0, 0]}
    garland("stand", 2, 0, 4, 6, 5, 2, None, None, .06, ATSIDE, bone=two("upper_arm", "hand", .16, -1, .04)); [G["garland_pose_stand"]["points"].pop(f"hips_{x}") for x in "rl"]
    garland("q1", 18, 4, 64, 20, 64, 22, .72, None, .055, {"upper_arm": {"flexion": 18, "abduction": 14, "rotation": -15}, "forearm": {"flexion": 60}, "radius": {"supination": -85}, "hand": {"flexion": -15}}, bone={**two("upper_arm", "forearm", .35, -1, .15), **two("forearm", "hand", -.12, .1, 1)})
    garland("q0", 10, 2, 36, 16, 40, 16, .82, None, .058, {"upper_arm": {"flexion": 10, "abduction": 10, "rotation": -8}, "forearm": {"flexion": 30}, "radius": {"supination": -85}, "hand": {"flexion": -8}}, bone={**two("upper_arm", "forearm", .28, -1, .08), **two("forearm", "hand", 0, -.6, 1)})
    garland("q2", 23, 7, 81, 26, 86, 31, .625, None, .055, {"upper_arm": {"flexion": 24, "abduction": 16, "rotation": -30}, "forearm": {"flexion": 90}, "radius": {"supination": -82}, "hand": {"flexion": -30}}, bone={**two("upper_arm", "forearm", .40, -1, .22), **two("forearm", "hand", -.45, .5, 1)})
    garland("half", 24, 11, 92, 29, 105, 38, .53, None, .055, PRAY, (0, .05, .255), meet=PRAYER, bone=two("upper_arm", "forearm", .42, -1, .30))
    garland("q3", 25, 24, 112, 30, 123, 38, .40, None, .055, PRAY, (0, .08, .25), meet=PRAYER, bone=two("upper_arm", "forearm", .38, -1, .30))
    garland("low", 25, 36, 123, 32, 131, 37, .335, None, .065, PRAY, (0, .08, .25), meet={**PRAYER, }, bone=two("upper_arm", "forearm", .55, -1, .20))
    n = "garland_pose_"; clip("garland_pose", [(0, n + "stand"), (.4, n + "stand"), (.8, n + "q0", 1), (1.15, n + "q1", 1), (1.5, n + "q2", 1), (1.85, n + "half", 1), (2.35, n + "q3", 1), (3.0, n + "low"), (5.2, n + "low")], 4)

    # ---- on the back: two poses with the trunk flat on the floor; a place on the upper back stays where it is
    PLACES["b6yoga_nape"] = {"joint": "spine_05", "at": [0, .08, -.09], "facing": [0, 0, -1]}; PLACES["b6yoga_heel_l"] = {"joint": "foot_l", "at": [0, -.045, -.048]}; LIES = {"back": fl}; STAY = {"back": fl, "b6yoga_nape": PIN}
    BACK = {"nape": ["spine_05", [0, .08, -.09]], **{f"hips_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}}; SUPINE = {**FLAT, "root": {"flexion": -90}, "neck": {"flexion": 4}}

    # ---- reclined bound angle: knees up and feet together; the knees fall open until the soles face each other
    def bound(n, flex, abd, rot, knee, foot, inv, high, out, heel, ball, sole, **goal):
        k = "reclined_bound_angle_" + n
        pose(k, None, {**SUPINE, "upper_arm": {"flexion": -2, "abduction": 42, "rotation": 20}, "forearm": {"flexion": 6}, "radius": {"supination": -10}, "thigh": {"flexion": flex, "abduction": abd, "rotation": rot}, "shin": {"flexion": knee, "rotation": -24 * abd / 60}, "foot": {"dorsiflexion": foot, "inversion": inv}}, hold=LIES if n == "low" else STAY)
        G[k] = {"free": {**ARM1, **LEG}, "spread": .03, "even": True, "spots": BACK, "soles": 15, "palms": 15, "bones": 25, "within": {"thigh": 35, "shin": 25, "foot": 35, "forearm": 6}, "faces": {"sole_r": [-sole[0], *sole[1:]], "sole_l": sole, "palm_face": UP, "palm_face_l": UP}, "bone": two("upper_arm", "hand", .8, -.10, .8),
                "points": {**side("hips", None, .105, 0), "nape": [0, -.016, None], **side("knee", out, high, None), **side("heel", *heel), **side("ball", *ball), **side("hand_back", None, .010, None)}, **goal}
    bound("low", 48, 0, 4, 125, -12, 0, None, .08, (.048, 0, .30), (.052, 0, None), [0, 1, 0]); bound("mid", 42, 34, 32, 132, -5, 12, .40, None, (.030, .034, .29), (.030, .026, None), [.7, .7, 0]); bound("top", 38, 60, 56, 138, 0, 28, .24, None, (.012, .052, .28), (.014, .044, None), [1, .35, 0])
    n = "reclined_bound_angle_"; P[n + "go"] = {**P[n + "low"], "hold": STAY}; G[n + "go"] = {"same": n + "low"}
    clip("reclined_bound_angle", [(0, n + "low"), (.5, n + "go"), (1.6, n + "mid", 1), (2.8, n + "top"), (5.2, n + "top")], 4)

    # ---- reclined hand-to-big-toe: the right knee comes to the chest, two fingers of the right hand hook the big toe; the knee straightens under the hand
    HOOK = fingers("r", {**GRIP, "index_01": {"flexion": 25}, "middle_01": {"flexion": 25}, "index_02": {"flexion": 66}, "middle_02": {"flexion": 70}, "index_03": {"flexion": 30}, "middle_03": {"flexion": 30}})
    TOE = {"hook": ["hand_r", [-.033, -.100, .062]], "bigtoe": ["toes_r", [.018, -.002, .040]]}
    ONHEEL = {**STAY, "b6yoga_heel_l": PIN}; EASE = {f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 0), (2, 12), (3, 8))}  # the fingers a little bent, or they bend backwards on the way to a grip
    CLOSING = {k: {"flexion": .6 * v["flexion"]} for k, v in HOOK.items() if k[:5] != "thumb"}
    def bigtoe(n, flex, knee, foot, arm, hand, roll=0, **goal):
        k = "hand_to_big_toe_" + n
        pose(k, None, S({**fingers("l", FLAT), **(HOOK if hand else CLOSING if n == "near" else fingers("r", EASE)), **{k: v for k, v in SUPINE.items() if k not in FLAT}, "root": {"flexion": -90 - roll}, "spine_01": {"flexion": roll * .5}, "spine_02": {"flexion": roll * .5}, "upper_arm_l": {"flexion": -4, "abduction": 14}, "forearm_l": {"flexion": 4}, "radius_l": {"supination": -165}, "hand_l": {"flexion": 0}, "upper_arm_r": {"flexion": arm, "abduction": 4}, "forearm_r": {"flexion": 4}, "radius_r": {"supination": -165}, "hand_r": {"flexion": 0},
             "scapula_r": {"protraction": 18 if hand else 0}, "thigh_r": {"flexion": flex, "abduction": 0}, "shin_r": {"flexion": knee}, "foot_r": {"dorsiflexion": foot}, "thigh_l": {"flexion": -3, "abduction": 1}, "shin_l": {"flexion": 1}, "foot_l": {"dorsiflexion": 0}}), hold=LIES if n == "low" else ONHEEL)
        G[k] = {"free": {**ARM1, **one(LEG, "r"), "thigh_l": ["flexion", "abduction"], **({"scapula_r": ["protraction"]} if hand else {})}, "spread": .03, "spots": {**BACK, **TOE, **spots("elbow", "forearm", 0, 0, 0)}, "bones": 20, "palms": 12, "within": {"thigh_r": 12, "thigh_l": 9, "shin_r": 12 if knee > 5 else 2, "forearm": 9, "scapula_r": 7, "foot_r": 15, "hand": 25}, "faces": {"palm_face_l": DOWN, **({"palm_face": [0, 0, 1]} if hand else {"palm_face": DOWN} if n == "low" else {})},
                "points": {"hips_r": [None, .105, 0], "nape": [0, -.016, None], "heel_l": [.09, .024, None], "flat_palm_l": [.27, .008, None], "fingertip_l": [None, .010, None], "elbow_l": [None, .060, None], **({"flat_palm_r": [-.27, .008, None], "fingertip_r": [None, .010, None], "elbow_r": [None, .060, None], "heel_r": [-.09, .024, None]} if n == "low" else {}), **goal.pop("points", {})}, **({"meet": {"hook>bigtoe": [0, 0, 0]}} if hand else {}), **goal}
    HAND = {"points": {"hook": [-.125, None, None]}}
    bigtoe("low", -3, 1, -5, -4, 0); bigtoe("knee", 100, 105, 0, 55, 0); bigtoe("near", 140, 80, 8, 82, 0, 0, bone={"upper_arm_r>hand_r": [-.05, 1, .05]})
    bigtoe("grab", 140, 54, 15, 90, 1, 0, **HAND); bigtoe("q1", 137, 43, 15, 90, 1, 0, **HAND); bigtoe("half", 135, 30, 15, 90, 1, 0, **HAND); bigtoe("q3", 128, 15, 15, 90, 1, 0, **HAND); bigtoe("top", 121, 2, 15, 90, 1, 0, **HAND)
    n = "hand_to_big_toe_"; P[n + "go"] = {**P[n + "low"], "hold": ONHEEL}; G[n + "go"] = {"same": n + "low"}
    clip("hand_to_big_toe", [(0, n + "low"), (.4, n + "go"), (1.1, n + "knee", 1), (1.7, n + "near", 1), (2.2, n + "grab"), (2.6, n + "q1", 1), (3.0, n + "half", 1), (3.4, n + "q3", 1), (4.0, n + "top"), (6.2, n + "top")], 5.1)

    # ---- gate: the left knee on the floor, the right leg straight out to the side; the trunk bends to the right over it, the left arm comes over the ear
    KNEELS = {"knee_l": fl, "instep_l": fl, "heel_r": fl, "ball_r": fl}; tilt = lambda *v: {f"spine_0{i + 1}": {"side_bend": x} for i, x in enumerate(v)}
    def gate(n, lean, bend, look, right, left, shift=0, **goal):
        k = "gate_pose_" + n; arm = {}
        for x, (u, e, t) in (("r", right), ("l", left)): arm |= {f"upper_arm_{x}": u, f"forearm_{x}": {"flexion": e}, f"radius_{x}": {"supination": t}}
        pose(k, None, {**FLAT, "root": {"side_bend": lean}, **tilt(*bend), "neck": {"side_bend": look}, **arm, "thigh_l": {"flexion": 0, "abduction": lean}, "shin_l": {"flexion": 90}, "foot_l": {"dorsiflexion": -60}, "toes_l": {"extension": -36}, "thigh_r": {"flexion": 12, "abduction": 60 - lean, "rotation": 57}, "shin_r": {"flexion": 1}, "foot_r": {"dorsiflexion": -45}}, hold=KNEELS)
        G[k] = {"free": {**ARM1, **one(LEG, "r"), "thigh_l": LEG["thigh"], "shin_l": ["flexion"], "foot_l": ["dorsiflexion"], "root": ["flexion", "side_bend", "rotation"], "scapula_r": ["elevation", "protraction"]}, "spread": .04, "soles": 40, "bones": 35, "palms": 15, "within": {"root": 7, "thigh_r": 40, "thigh_l": 20, "shin_r": 2, "foot_r": 25, "forearm": 5, "scapula_r": 8}, "spots": {"hipmid": ["pelvis", [0, 0, 0]], "on_shin": ["shin_r", [-.008, -.14, .035]]},
                "faces": {"sole_r": UP, **goal.pop("faces", {})}, "points": {"knee_l": [.0873, .002, 0], "instep_l": [.09, .004, None], "heel_r": [-.80, 0, 0], "ball_r": [-.935, 0, .025], "hipmid": [shift, None, -.02]}, **goal}
    gate("low", 0, (0,) * 5, 0, ({"flexion": 2, "abduction": 24}, 5, -85), ({"flexion": 2, "abduction": 8}, 5, -85), faces=IN, bone={**two("upper_arm", "hand", .2, -1, .04), "upper_arm_r>hand_r": [-.5, -1, .06], "spine_01>neck_01": UP})
    gate("arms", 0, (0,) * 5, 0, ({"abduction": 86}, 3, -130), ({"abduction": 86}, 3, -130), faces=PALMS, bone={**two("upper_arm", "hand", 1, 0, 0), "spine_01>neck_01": UP})
    gate("mid", -5, (-1, -3, -4, -4, -4), -2, ({"abduction": 70}, 4, -130), ({"abduction": 130, "rotation": 20}, 3, -60), shift=.0, faces={"palm_face": [.3, -1, 0]}, bone={"upper_arm_r>hand_r": [-1, -.55, .05], "upper_arm_l>hand_l": [.35, 1, 0], "spine_01>neck_01": [-.3, 1, 0]})
    gate("top", -11, (-3, -8, -10, -10, -8), -5, ({"abduction": 50}, 6, -130), ({"abduction": 165, "rotation": 30}, 4, -30), shift=.0, faces={"palm_face": [.4, -1, -.2], "palm_face_l": [-.5, -.85, 0]}, meet={"flat_palm_r>on_shin": [0, 0, 0]}, bone={"upper_arm_l>hand_l": [-1, .55, 0], "spine_01>neck_01": [-.62, 1, 0]})
    n = "gate_pose_"; clip("gate_pose", [(0, n + "low"), (.4, n + "low"), (1.3, n + "arms"), (1.5, n + "arms"), (2.3, n + "mid", 1), (3.2, n + "top"), (5.4, n + "top")], 4.3)

    # ---- dancer: on the right leg; the left hand takes the inside of the left foot behind the body, the foot presses back and up, the right arm reaches forward
    ONLY = {"heel_r": fl, "ball_r": fl}; TWO = {"heel_r": [-.09, 0, 0], "ball_r": [-.10, 0, .138]}; HOLDS = fingers("l", {**{f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 30), (2, 35), (3, 20))}, "thumb_01": {"abduction": 20}})
    n = "dancer_pose_"; P[n + "stand"], G[n + "stand"] = {k: v for k, v in P["stand_tall"].items() if k != "reach"}, {"free": {**ARMS, **LEG, "root": ["flexion", "side_bend"]}, "soles": 40, "bones": 40, "palms": 15, "spread": .04, "within": {"thigh": 30, "shin": 3}, "faces": {"sole_r": UP, "sole_l": UP, **IN}, "bone": dict(G["stand_tall"]["bone"]), "points": {**TWO, "heel_l": [.09, 0, 0], "ball_l": [.10, 0, .138]}, "com": [0, .07]}
    P[n + "shift"] = {**P[n + "stand"]}; G[n + "shift"] = {**G[n + "stand"], "com": [-.10, .07]}; P[n + "leave"] = {**P[n + "shift"], "hold": ONLY}; G[n + "leave"] = {"same": n + "shift"}
    def dancer(n, tip, bow, thigh, knee, foot, left, right, line, com, holds=True, **goal):
        a = radians(tip - thigh); u, e, t = left  # the lifted thigh, measured back from straight down
        pose("dancer_pose_" + n, None, S({**fingers("r", FLAT), **(HOLDS if holds else fingers("l", EASE)), "root": {"flexion": tip}, **arch(*bow), "neck": {"flexion": -2}, "thigh_r": {"flexion": tip + 3, "abduction": -5, "rotation": 4}, "shin_r": {"flexion": 4}, "foot_r": {"dorsiflexion": 1}, "thigh_l": {"flexion": thigh, "abduction": 0}, "shin_l": {"flexion": knee}, "foot_l": {"dorsiflexion": foot},
             "upper_arm_l": u, "forearm_l": {"flexion": e}, "radius_l": {"supination": t}, "scapula_l": {"protraction": -12 if holds else 0}, "upper_arm_r": {"flexion": right[1], "abduction": 5}, "forearm_r": {"flexion": 4}, "radius_r": {"supination": -85}}), hold=ONLY)
        G["dancer_pose_" + n] = {"free": {**{k: v for k, v in LEG.items() if k != "shin"}, **ARM1, "shin_l": ["flexion"], "shin_r": ["flexion", "rotation"], "root": ["flexion", "side_bend", "rotation"], **({f"{k}_l": v for k, v in SHOULDER.items()} if holds else {})}, "soles": 60, "bones": 40, "palms": 8, "spread": .04, "within": {"root": 7, "shin_r": 4, "thigh_r": 14, "foot_r": 14, "thigh_l": 15, "shin_l": 25, "foot_l": 25, "forearm": 6, "scapula_l": 8, "shoulder_l": 9, **({"radius_l": 8, "upper_arm_l": 20, "hand_l": 22} if holds else {})},
            "spots": {"inside": ["foot_l", [-.002, -.032, .065]]}, **({"meet": {"flat_palm_l>inside": goal.pop("away", [0, 0, 0])}, "limits": .5} if holds else {}), "faces": {"sole_r": UP, "palm_face": [1, 0, 0], **goal.pop("faces", {})}, "points": {**TWO, **goal.pop("points", {})}, "com": [-.10, com], "weigh": 2,
            "bone": {"spine_01>neck_01": line, **({} if n in ("rise", "off") else {"thigh_l>shin_l": [0, -cos(a), -sin(a)]}), "upper_arm_r>hand_r": right[0], **goal.pop("bone", {})}, **goal}
    HELD = {"faces": {"palm_face_l": [1, 0, 0]}}
    dancer("off", 2, (0,) * 5, 34, 62, 26, ({"flexion": -2, "abduction": 10}, 8, -80), ([-.14, -1, .08], 6), [0, 1, .02], .07, False, points={"heel_l": [.09, .085, .020], "ball_l": [.10, .075, .158]})
    dancer("peel", 3, (0,) * 5, 8, 72, 0, ({"flexion": -24, "abduction": -14, "rotation": 50}, 10, -30), ([-.12, -1, .2], 15), [0, 1, .03], .07, False)
    dancer("near", 4, (0,) * 5, 6, 125, -30, ({"flexion": -24, "abduction": -14, "rotation": 60}, 10, -12), ([-.12, -1, .7], 40), [0, 1, .03], .07, away=[-.085, .0, .05])
    dancer("grab", 4, (0,) * 5, 4, 143, -40, ({"flexion": -22, "abduction": -18, "rotation": 83}, 6, -8), ([-.10, -.4, 1], 70), [0, 1, .05], .07, **HELD)
    dancer("q1", 8, (2, 2, 2, 2, 1), -8, 136, -40, ({"flexion": -32, "abduction": -18, "rotation": 83}, 5, -8), ([-.08, .0, 1], 95), [0, 1, .05], .07, **HELD)
    dancer("half", 13, (5, 5, 5, 4, 3), -19, 128, -40, ({"flexion": -46, "abduction": -18, "rotation": 83}, 5, -8), ([-.08, .25, 1], 115), [0, 1, .06], .07, **HELD)
    dancer("q3", 17, (7, 7, 7, 6, 4), -29, 122, -40, ({"flexion": -60, "abduction": -18, "rotation": 83}, 5, -8), ([-.08, .4, 1], 125), [0, 1, .08], .07, **HELD)
    dancer("top", 27, (9, 9, 9, 8, 6), -25, 120, -40, ({"flexion": -68, "abduction": -15, "rotation": 85}, 5, -8), ([-.08, .55, 1], 135), [0, 1, .08], .07, **HELD)
    clip("dancer_pose", [(0, n + "stand"), (.4, n + "stand"), (1.1, n + "shift"), (1.3, n + "leave"), (1.65, n + "off"), (2.05, n + "peel", 1), (2.5, n + "near", 1), (3.0, n + "grab"), (3.5, n + "q1", 1), (4.0, n + "half", 1), (4.5, n + "q3", 1), (5.2, n + "top"), (7.4, n + "top")], 6.3)

    # ---- bow: face down, the knees bend and the hands take the ankles; the shins press back into the hands and lift the chest and the thighs
    BELLY = {"belly": ["pelvis", [0, .12, .172]]}; WRAP = {f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 18), (2, 32), (3, 22))}
    def bow(n, root, curve, nod, thigh, knee, foot, arm, elbow, holds=True, hold={"hips_front": fl}, **goal):
        k = "bow_pose_" + n
        pose(k, None, {**(WRAP if holds else EASE if n == "bend" else FLAT), "root": {"flexion": root}, **arch(*curve), "neck": {"flexion": nod}, "thigh": {"flexion": thigh, "abduction": 4}, "shin": {"flexion": knee}, "foot": {"dorsiflexion": foot}, "toes": {"extension": -28 if n == "low" else 0}, "upper_arm": arm, "forearm": {"flexion": elbow}, "radius": {"supination": -85 if holds else -40}, **({"scapula": {"protraction": -12}} if holds else {})}, hold=hold)
        G[k] = {"free": {**ARM1, "thigh": LEG["thigh"] if holds else ["flexion"], "shin": ["flexion"], **(SHOULDER if holds else {})}, "spots": {**BELLY, **spots("toetop", "toes", 0, .008, .028), **spots("ankles", "shin", .042, -.385, -.012)}, "even": True, "spread": .04, "palms": 8, "bones": 25, "within": {"thigh": 8, "shin": 18 if holds else 6, "forearm": 6, "scapula": 8, "shoulder": 9}, "points": {"belly": [0, 0, 0], **goal.pop("points", {})}, **({"meet": {"flat_palm_r>ankles_r": [0, 0, 0], "flat_palm_l>ankles_l": [0, 0, 0]}, "faces": IN, "limits": .5} if holds else {}), **goal}
    bow("low", 87, (3, 3, 3, 2, 2), 10, 3, 2, -58, {"flexion": 14, "abduction": 10, "rotation": -10}, 6, False, {"hips_front": fl, "toes": fl}, points={**side("toetop", None, 0, None), **side("flat_palm", .27, .015, None), **side("fingertip", None, .022, None)}, faces={"palm_face": [.4, -1, 0], "palm_face_l": [-.4, -1, 0]}, bone=two("upper_arm", "hand", .14, -.2, -1))
    bow("bend", 87, (3, 3, 3, 2, 2), 8, 2, 85, -20, {"flexion": -12, "abduction": 14}, 8, False, bone=two("upper_arm", "hand", .22, .12, -1))
    bow("grab", 89, (4, 4, 4, 3, 3), 4, -3, 142, 5, {"flexion": -22, "abduction": 4}, 5); bow("mid", 91, (8, 8, 8, 6, 6), 0, -12, 125, 8, {"flexion": -38, "abduction": 2}, 5); bow("top", 93, (11, 11, 11, 9, 9), -4, -19, 108, 10, {"flexion": -52, "abduction": 0}, 5)
    n = "bow_pose_"; P[n + "leave"] = {**P[n + "low"], "hold": {"hips_front": fl}}; G[n + "leave"] = G[n + "low"]; clip("bow_pose", [(0, n + "low"), (.4, n + "leave"), (1.3, n + "bend", 1), (2.1, n + "grab"), (2.7, n + "mid", 1), (3.5, n + "top"), (5.7, n + "top")], 4.6)
