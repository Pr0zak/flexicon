"""Standing work with dumbbells: front squat, thruster, push press, stiff-leg deadlift, one-arm curl, calf raise on one leg."""
from math import cos, radians, sin, tan

def add(L):
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip, between, arms = (L[k] for k in ("pose", "clip", "between", "arms"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, BOTH, SIDE = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "SIDE"))
    fingers, GRIP = L["fingers"], L["GRIP"]
    SOLES = {"sole_r": UP, "sole_l": UP}; MID = {"hipmid": ["pelvis", [0, 0, 0]]}
    INWARD = [-1, 0, .28]  # so that the handle, which lies a little across the palm, runs from front to back
    def feet(half, toe): return {"heel_r": [-half, 0, 0], "heel_l": [half, 0, 0], "ball_r": [-half - toe, 0, None], "ball_l": [half + toe, 0, None]}
    def lean(v, d):  # a direction given for an upright trunk, tipped forward with it
        c, s = cos(radians(d)), sin(radians(d)); return [v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c]
    def legs(n, half, toe, tip, thigh=None, com=.075, hips=None, **more):  # both feet flat, the trunk tipped by `tip` degrees
        b = {"spine_01>neck_01": [0, 1, tan(radians(tip))]}
        if thigh: b |= {"thigh_r>shin_r": [-thigh[0], *thigh[1:]], "thigh_l>shin_l": thigh}
        return {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 8, "forearm": 20}, "spread": .03, "bones": 50, "soles": 40, "spots": MID, "even": True,
                "points": {**feet(half, toe), "hipmid": [0, None, hips]}, "faces": SOLES, "bone": b, "com": [None, com], **more}

    # the thumb-side end of the dumbbell, and how high and how far in front of the shoulder joint each lies when the dumbbell rests on the shoulder
    REST_AT = {"end_r": ["hand_r", [-.1291, -.0886, .0389]], "end_l": ["hand_l", [.1291, -.0886, .0389]], "sh_r": ["upper_arm_r", [0, 0, 0]], "sh_l": ["upper_arm_l", [0, 0, 0]]}
    def rest(g, at, tip, wrist=32):
        x, y, z = lean(at, tip); return {**g, "spots": {**g.get("spots", {}), **REST_AT}, "meet": {"end_r>sh_r": [-x, y, z], "end_l>sh_l": [x, y, z]}, "within": {**g["within"], "forearm": 10, "hand": wrist, "radius": 45}}

    # ---- squats with the dumbbells at the shoulders: name, trunk, draft of the legs, line of the thighs
    DEPTHS = {"stand": (2, 6, 4, 3, 10, None), "50": (12, 58, 58, 20, 18, [.42, -1.0, 1]), "85": (23, 88, 96, 32, 24, [.44, -.42, 1]), "low": (31, 118, 120, 33, 20, [.54, -.02, 1])}
    # the front squat has stance, lean, depth and line of the knees as in TalktoFit: the trunk nearly upright, the thighs just above level, the knees out over the toes
    UPRIGHT = {"stand": (2, 6, 4, 3, 12, None), "50": (11, 56, 62, 22, 22, [.42, -1.0, 1]), "85": (18, 82, 98, 34, 26, [.40, -.45, 1]), "low": (24, 102, 120, 37, 26, [.40, -.15, 1])}
    HIGH = ([-.01, .105, .035], {"upper_arm": {"flexion": 66, "abduction": 4, "rotation": 16}, "forearm": {"flexion": 138}, "radius": {"supination": -56}, "hand": {"deviation": 12}}, [.16, -.40, .90], [.05, .78, -.60])
    TUCKED = ([.0, .105, .045], {"upper_arm": {"flexion": 34, "abduction": 4, "rotation": 16}, "forearm": {"flexion": 130}, "radius": {"supination": -64}, "hand": {"deviation": 8}}, [.20, -.80, .60], [.10, .95, -.16])
    def squat(ex, hold, depths=DEPTHS, half=.15, toe=.037):
        for n, (tip, th, sh, ft, ab, line) in depths.items():
            k = f"{ex}_{n}"; at, draft, ua, fa = hold
            pose(k, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 3}, "thigh": {"flexion": th, "abduction": ab, "rotation": 17}, "shin": {"flexion": sh, "rotation": -16 if line else 0}, "foot": {"dorsiflexion": ft}, **draft}, hold=FEET, reach=["thigh"])
            arms(k, lean(ua, tip), lean(fa, tip), INWARD, **rest(legs(k, half, toe, tip, line, weigh=3, even=False), at, tip, 32 if hold is HIGH else 23))
    squat("dumbbell_front_squat", HIGH, UPRIGHT, .168, .043)
    s = "dumbbell_front_squat_"
    clip("dumbbell_front_squat", [(0, s + "stand"), (.3, s + "stand"), (.95, s + "50", 1), (1.5, s + "85", 1), (2.2, s + "low"), (2.5, s + "low"), (3.0, s + "85", 1), (3.4, s + "50", 1), (4.0, s + "stand")], 2.35, BOTH, loop=True)

    # ---- overhead: the palms face each other all the way, the elbows pass in front of the shoulders
    ABOVE = {"half": ({"upper_arm": {"flexion": 88, "abduction": 16}, "forearm": {"flexion": 92}}, [.42, .05, .90], [.02, 1, -.06]), "top": ({"upper_arm": {"flexion": 168, "abduction": 8}, "forearm": {"flexion": 6}, "scapula": {"elevation": 8}}, [.14, 1, .04], [.03, 1, .0])}
    def overhead(ex, half, toe, above=ABOVE):
        for n, (draft, ua, fa) in above.items():
            k = f"{ex}_{n}"
            pose(k, "bar_grip", {"root": {"flexion": 1}, "thigh": {"flexion": 4, "abduction": 7 if half > .14 else 4, "rotation": 15}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 1}, "radius": {"supination": -85}, **draft}, hold=FEET, reach=["thigh"])
            arms(k, ua, fa, INWARD, **legs(k, half, toe, 1))

    # ---- thruster: the squat and the press in one movement
    ex = "dumbbell_thruster"; s = ex + "_"; RAISED = {"upper_arm": {"flexion": 50, "abduction": 4, "rotation": 16}, "forearm": {"flexion": 134}, "radius": {"supination": -60}, "hand": {"deviation": 10}}  # the elbows in front of the body
    for n, (tip, th, sh, ft, ab, line) in {"stand": (2, 6, 4, 3, 10, None), "50": (8, 54, 56, 18, 18, [.40, -1.0, 1]), "85": (17, 84, 92, 30, 24, [.43, -.48, 1]), "low": (23, 102, 114, 36, 22, [.46, -.20, 1])}.items():
        pose(s + n, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 8}, "thigh": {"flexion": th, "abduction": ab, "rotation": 17}, "shin": {"flexion": sh, "rotation": -16 if line else 0}, "foot": {"dorsiflexion": ft}, **RAISED}, hold=FEET, reach=["thigh"])
        arms(s + n, lean([.19, -.42, .88], tip * .5), lean([.0, .86, -.50], tip * .5), INWARD, **rest(legs(s + n, .15, .037, tip, line, weigh=6, even=False), [-.01, .100, .025], tip, 28))
    for n, (draft, ua, fa) in {"half": ({"upper_arm": {"flexion": 100, "abduction": 16}, "forearm": {"flexion": 84}}, [.36, .25, .90], [-.20, 1, .05]), "top": ABOVE["top"]}.items():
        pose(s + n, "bar_grip", {"root": {"flexion": 1}, "thigh": {"flexion": 4, "abduction": 7, "rotation": 15}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 1}, "radius": {"supination": -85}, **draft}, hold=FEET, reach=["thigh"]); arms(s + n, ua, fa, INWARD, **legs(s + n, .15, .037, 1))
    clip("dumbbell_thruster", [(0, s + "stand"), (.3, s + "stand"), (.9, s + "50", 1), (1.35, s + "85", 1), (1.95, s + "low"), (2.1, s + "low"), (2.5, s + "85", 1), (2.8, s + "50", 1), (3.15, s + "stand", 1), (3.45, s + "half", 1), (3.95, s + "top"), (4.35, s + "top"), (5.0, s + "half", 1), (5.6, s + "stand")], 2.02, BOTH, loop=True)

    # ---- push press: a short dip with the trunk upright, the legs drive, the arms finish
    # the elbows out beside the trunk, the palms forward, the dumbbells level in one line beside the shoulders and straight up from there
    ex = "dumbbell_push_press"; AHEAD = lambda f, ab, rot, elbow: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": -150}}
    LOW = (AHEAD(8, 42, 50, 140), [.54, -.82, .20], [.05, 1, .04])
    for n, (draft, ua, fa), tip, th, sh, ft, line, more in (("rack", LOW, 1, 4, 4, 1, None, {}), ("dip", LOW, 3, 32, 56, 27, [.12, -1.75, 1], {}), ("half", (AHEAD(40, 105, 65, 82), [.94, -.02, .34], [-.64, .76, -.12]), 1, 4, 4, 1, None, {}),
                                               ("top", ({**AHEAD(35, 152, 70, 24), "scapula": {"elevation": 8}}, [.24, .97, .07], [-.18, 1, -.05]), 1, 4, 4, 1, None, {"hub_r": [-.147, None, None], "hub_l": [.147, None, None]})):
        pose(f"{ex}_{n}", "bar_grip", {"root": {"flexion": tip}, "thigh": {"flexion": th, "abduction": 5, "rotation": 8}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": ft}, **draft}, hold=FEET, reach=["thigh"])
        g = legs(n, .12, .025, tip, line); H = L["HANDLES"]
        arms(f"{ex}_{n}", ua, fa, [.28, 0, .96], **{**g, **{k: v for k, v in H.items() if k not in ("within", "spots")}, "within": {**g["within"], **H["within"]}, "spots": {**g["spots"], **H["spots"]}, "points": {**g["points"], **more}})
    clip(ex, [(0, ex + "_rack"), (.4, ex + "_rack"), (.95, ex + "_dip"), (1.25, ex + "_rack", 1), (1.5, ex + "_half", 1), (1.95, ex + "_top"), (2.5, ex + "_top"), (3.1, ex + "_half", 1), (3.7, ex + "_rack")], 2.2, BOTH, loop=True)

    # ---- stiff-leg deadlift: the knees nearly straight, the dumbbells in front of the legs, palms towards them, down to the lower shins
    ex = "stiff_leg_deadlift"; HANGS = {"upper_arm": {"flexion": 16}, "forearm": {"flexion": 6}, "radius": {"supination": -150}}
    for n, tip, arm, ua, fa in (("top", 1, 16, [.07, -1, .22], [.0, -1, .30]), ("mid", 45, 46, [.07, -1, -.10], [.02, -1, -.04]), ("low", 82, 76, [.08, -1, -.27], [.03, -1, -.21])):
        k = f"{ex}_{n}"; foot = {"top": 1, "mid": -4, "low": -8}[n]
        pose(k, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 7}, "thigh": {"flexion": tip + 6 - foot, "abduction": 4, "rotation": 5}, "shin": {"flexion": 6}, "foot": {"dorsiflexion": foot}, **HANGS, "upper_arm": {"flexion": arm}}, hold=FEET, reach=["thigh"])
        g = legs(k, .10, .02, 1); g["bone"] = {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))]}; g["within"] |= {"shin": 3}
        arms(k, ua, fa, [0, 0, -1], **g)
    clip(ex, [(0, ex + "_top"), (.3, ex + "_top"), (1.4, ex + "_mid", 1), (2.5, ex + "_low"), (2.8, ex + "_low"), (3.7, ex + "_mid", 1), (4.6, ex + "_top")], 2.65, BOTH, loop=True)

    # ---- curl with one arm: one dumbbell in the right hand, palm forward; the left arm hangs, its fingers loose
    LOOSE = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 12), (2, 18), (3, 10))}
    ex = "single_arm_curl"; REST = {**fingers("r", GRIP), **fingers("l", LOOSE), **LEGS, **{f"{j}_l": a for j, a in SIDE.items()}}
    pose(ex + "_low", None, {**REST, "upper_arm_r": {"flexion": 2, "abduction": 3, "rotation": 2}, "forearm_r": {"flexion": 8}, "radius_r": {"supination": -14}, "hand_r": {"deviation": -6}}, hold=FEET, reach=["thigh"])
    pose(ex + "_top", None, {**P[ex + "_low"]["angles"], "upper_arm_r": {"flexion": 8, "abduction": 5, "rotation": 15}, "forearm_r": {"flexion": 128}, "hand_r": {"flexion": 4, "deviation": -12}}, hold=FEET, reach=["thigh"])
    arms(ex + "_low", [.22, -1, .02], [.20, -1, .15], [0, 0, 1], sides="r"); arms(ex + "_top", [.20, -1, .26], [.14, .71, .70], [.06, .70, -.71], sides="r", palms=60)
    clip(ex, [(0, ex + "_low"), (.3, ex + "_low"), (1.4, ex + "_top"), (1.8, ex + "_top"), (3.4, ex + "_low")], 1.6, ["r"], loop=True)

    # ---- calf raise on the right leg: the ball of the foot on a step, the left shin bent back off the floor, the left hand on a post
    ex = "single_leg_calf_raise"; TOP = 1.14
    SETUPS[ex] = {"props": [{"id": "step", "kind": "box", "at": [-.06, .05, .274], "size": [.40, .10, .24], "finish": "wood", "edge": .005},
        {"id": "upright", "kind": "box", "at": [.38, TOP / 2, .37], "size": [.06, TOP, .06], "finish": "steel", "edge": .01}, {"id": "base", "kind": "box", "at": [.38, .02, .37], "size": [.22, .04, .26], "finish": "steel", "edge": .005}]}
    for n, foot, toe in (("low", 27, -8), ("mid", -6, 14), ("top", -35, 40)):
        k = f"{ex}_{n}"
        pose(k, None, {**fingers("r", GRIP), **fingers("l", FLAT), "root": {"flexion": 6, "side_bend": 0}, "thigh_r": {"flexion": {"low": 1, "mid": 2.5, "top": 4}[n], "abduction": -6, "rotation": -13}, "shin_r": {"flexion": 4}, "foot_r": {"dorsiflexion": foot, "inversion": 4}, "toes_r": {"extension": toe},
            "thigh_l": {"flexion": 7, "abduction": 4, "rotation": 2}, "shin_l": {"flexion": 62}, "foot_l": {"dorsiflexion": -14}, **{f"{j}_r": a for j, a in SIDE.items()},
            "upper_arm_l": {"flexion": 25, "abduction": 16, "rotation": -20}, "forearm_l": {"flexion": 30}, "radius_l": {"supination": -140}, "hand_l": {"flexion": -50}}, setup=ex, hold={"ball_r": {"prop": "step"}})
        G[k] = {"free": {**ARMS, "thigh_r": ["abduction", "rotation"], "foot_r": ["dorsiflexion", "inversion"], "thigh_l": ["flexion", "abduction", "rotation"], "shin_l": ["flexion"], "root": ["side_bend"]}, "com": [-.064, None], "weigh": 3, "within": {"root": 4, "thigh_r": 9, "foot_r": 12, "upper_arm_l": 40, "thigh_l": 16, "shin_l": 16}, "spread": .06, "palms": 20, "bones": 40,
            "soles": 40, "points": {"ball_r": [-.06, .10, .16], "heel_r": [-.030, {"low": .062, "mid": .125, "top": .195}[n], None], "flat_palm_l": [.38, TOP, .34]}, "faces": {"palm_face": [1, 0, 0], "palm_face_l": [0, -1, 0]},
            "bone": {"upper_arm_r>forearm_r": [-.23, -1, 0], "forearm_r>hand_r": [-.20, -1, .10], "thigh_l>shin_l": [.03, -1, .07], "shin_l>foot_l": [.02, -.50, -.86]}}
    clip(ex, [(0, ex + "_low"), (.3, ex + "_low"), (.85, ex + "_mid", 1), (1.4, ex + "_top"), (2.0, ex + "_top"), (2.8, ex + "_mid", 1), (3.6, ex + "_low")], 1.7, ["r"], loop=True, setup=ex)
