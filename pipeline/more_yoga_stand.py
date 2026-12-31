"""Standing yoga poses in a wide stance: reverse warrior, triangle, extended side angle, goddess and warrior 1."""

def add(L):
    P, C, G, M = (L[k] for k in ("P", "C", "G", "M"))
    pose, clip, between = (L[k] for k in ("pose", "clip", "between"))
    FEET, FLAT, ARMS, UP, WFEET, WFACE, WFREE = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "WFEET", "WFACE", "WFREE"))
    bend = lambda *v: {f"spine_0{i + 1}": {"side_bend": x} for i, x in enumerate(v)}  # + is towards the left
    look = lambda turn, nod=0, tip=0: {"neck_01": {"rotation": turn * .2, "flexion": nod * .3, "side_bend": tip * .3}, "neck_02": {"rotation": turn * .28, "flexion": nod * .3, "side_bend": tip * .3}, "head": {"rotation": turn * .52, "flexion": nod * .4, "side_bend": tip * .2}}
    legs = lambda n: {k: v for k, v in P[n]["angles"].items() if k.split("_")[0] in ("thigh", "shin", "foot", "toes")}
    ARM = {**ARMS, "hand": ["flexion", "deviation"]}
    def wide(n, base, root, spine, head, right, left, points={}, faces={}, bone={}, meet={}, spots={}, free={}, within={}, leg={}, **more):
        """Both feet stay where warrior 2 has them; right and left: the arm as drafted (upper arm, elbow, forearm turn, wrist)."""
        arm = {}
        for x, (u, e, t, h) in (("r", right), ("l", left)): arm |= {f"upper_arm_{x}": u, f"forearm_{x}": {"flexion": e}, f"radius_{x}": {"supination": t}, f"hand_{x}": {"flexion": h}}
        pose(n, None, {**FLAT, **legs(base), **leg, "root": root, **spine, **head, **arm}, hold=FEET, reach=["thigh_r"])
        G[n] = {"free": {**{k: v for k, v in WFREE.items() if k not in ("upper_arm", "spine")}, "spine": ["side_bend", "flexion"], **ARM, **free}, "spots": spots, "soles": 40, "bones": 40, "palms": 20, "spread": .05,
                "within": {"root": 9, "forearm": 4, "hand": 15, "thigh": 25, "spine_01": 1.5, **{f"spine_0{i}": 3 for i in range(2, 6)}, **within}, "points": {**WFEET, **points}, "faces": {**WFACE, **faces}, "bone": bone, "meet": meet, **more}
    LOW = {"points": {"knee_r": [-.67, None, 0]}}; BENT = {"thigh_r>shin_r": [-1, -.38, 0]}
    T = ({"abduction": 88, "rotation": -8}, 0, -84, 0)

    # ---- reverse warrior: from warrior 2 the trunk leans back over the straight leg, the left hand on it, the right arm up and over
    WR = {"rotation": -18}
    THIGH = {"spots": {"on_leg": ["thigh_l", [.075, -.30, .02]]}, "meet": {"flat_palm_l>on_leg": [0, 0, 0]}}
    wide("reverse_mid", "warrior_low", {**WR, "side_bend": 2}, bend(2, 3, 3, 3, 3), look(-50, -4), ({"abduction": 130, "rotation": 35}, 3, -30, 0), ({"abduction": 50, "rotation": -8}, 3, -84, 0),
         bone={**BENT, "spine_01>neck_01": [.16, 1, 0], "upper_arm_r>hand_r": [-.65, 1, .05], "upper_arm_l>hand_l": [1, -.75, .1]}, faces={"palm_face": [.7, .45, .5], "palm_face_l": [-.6, -.8, 0]}, within={"upper_arm_r": 30, "radius_r": 25}, com=[None, .04], **LOW)
    wide("reverse_top", "warrior_low", {**WR, "side_bend": 6}, bend(3, 7, 8, 8, 6), look(-25, -12, -10), ({"abduction": 160, "rotation": 30}, 4, -30, 0), ({"abduction": 14, "rotation": -8}, 6, -84, 0),
         bone={**BENT, "spine_01>neck_01": [.42, 1, -.04], "upper_arm_r>hand_r": [.42, 1, 0]}, faces={"palm_face": [.9, -.4, .3], "palm_face_l": [-.9, -.4, 0]}, within={"forearm": 8, "upper_arm_r": 30, "radius_r": 25}, com=[None, .05], **THIGH, **LOW)
    clip("reverse_warrior", [(0, "warrior_low"), (.5, "warrior_low"), (1.4, "reverse_mid", 1), (2.4, "reverse_top"), (4.6, "reverse_top")], 3.5)

    # ---- triangle: both legs straight; the trunk tips from the hips over the right leg, the right hand to the shin, the left arm up
    SHIN = {"spots": {"on_shin": ["shin_r", [.02, -.25, .045]]}, "meet": {"flat_palm_r>on_shin": [0, 0, 0]}}
    wide("triangle_mid", "warrior_high", {"rotation": -14, "side_bend": -22}, bend(-2, -3, -3, -3, -2), look(-30), ({"abduction": 88, "rotation": 0}, 2, -84, 0), ({"abduction": 88, "rotation": 20}, 2, -70, 0),
         leg={"thigh_r": {"flexion": 22, "abduction": 56, "rotation": 50}, "thigh_l": {"flexion": -4, "abduction": 14, "rotation": 4}}, within={"root": 14, "thigh": 40},
         bone={"spine_01>neck_01": [-.75, 1, 0], "upper_arm_r>hand_r": [-1, -.75, 0], "upper_arm_l>hand_l": [.8, 1, 0]}, faces={"palm_face": [.5, -1, .2], "palm_face_l": [-.3, -.3, 1]})
    wide("triangle_top", "warrior_high", {"rotation": -10, "side_bend": -46}, bend(-3, -6, -7, -7, -6), look(10), ({"abduction": 85, "rotation": 0}, 4, -84, 0), ({"abduction": 88, "rotation": 60}, 2, -60, 0),
         leg={"thigh_r": {"flexion": 25, "abduction": 78, "rotation": 45}, "thigh_l": {"flexion": 0, "abduction": -8, "rotation": 4}}, within={"root": 16, "thigh": 40, "forearm": 6},
         bone={"spine_01>neck_01": [-1, .18, 0], "upper_arm_l>hand_l": [0, 1, 0]}, faces={"palm_face": [.8, -.3, -.4], "palm_face_l": [0, 0, 1]}, **SHIN)
    clip("triangle_pose", [(0, "warrior_high"), (.5, "warrior_high"), (1.5, "triangle_mid", 1), (2.6, "triangle_top"), (4.8, "triangle_top")], 3.7)

    # ---- extended side angle: from warrior 2 the trunk tips over the bent leg, the right forearm on the thigh, the left arm over the ear
    ELBOW = {"spots": {"on_thigh": ["thigh_r", [0, -.29, .078]]}, "meet": {"forearm_r>on_thigh": [0, 0, 0]}}
    wide("angle_mid", "warrior_low", {**WR, "side_bend": -10}, bend(-1, -2, -2, -2, -2), look(-35), ({"abduction": 80, "rotation": 0}, 30, -84, 0), ({"abduction": 130, "rotation": 35}, 3, -30, 0),
         within={"root": 12, "thigh": 35, "forearm_r": 15, "upper_arm_l": 30, "radius_l": 25}, bone={**BENT, "spine_01>neck_01": [-.45, 1, 0], "upper_arm_r>forearm_r": [-1, -.6, .1], "forearm_r>hand_r": [-1, -.4, .8], "upper_arm_l>hand_l": [.45, 1, 0]}, faces={"palm_face_l": [-.7, .3, .5]}, **LOW)
    wide("angle_top", "warrior_low", {**WR, "side_bend": -24}, bend(-2, -4, -4, -4, -3), look(5), ({"abduction": 50, "rotation": 0}, 88, -84, 0), ({"abduction": 158, "rotation": 30}, 4, -30, 0),
         within={"root": 22, "thigh": 45, "forearm": 20, "forearm_l": 5, "upper_arm_l": 30, "radius_l": 25}, bone={**BENT, "spine_01>neck_01": [-1, .60, 0], "forearm_r>hand_r": [-.2, -.1, 1], "upper_arm_l>hand_l": [-1, .66, 0]}, faces={"palm_face": [.2, -1, 0], "palm_face_l": [-.5, -.8, .3]}, **ELBOW, **LOW)
    clip("side_angle", [(0, "warrior_low"), (.5, "warrior_low"), (1.4, "angle_mid", 1), (2.4, "angle_top"), (4.6, "angle_top")], 3.5)

    # ---- goddess: feet wide, toes out; the knees bend over the feet, the elbows come up to shoulder height with the forearms upright
    each = lambda k, x, y, z: {f"{k}_r": [-x, y, z], f"{k}_l": [x, y, z]}
    LEG = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    def goddess(n, thigh, shin, foot, arm, elbow, upper, fore, knee=None, com=.05, hip=None, lean=.02):
        pose(n, None, {**FLAT, "root": {"flexion": 2}, "thigh": thigh, "shin": {"flexion": shin}, "foot": {"dorsiflexion": foot}, "upper_arm": arm, "forearm": {"flexion": elbow}, "radius": {"supination": -84}}, hold=FEET, reach=["thigh"])
        G[n] = {"free": {**ARMS, **LEG, "root": ["flexion"], "spine": ["flexion"]}, "soles": 40, "bones": 40, "palms": 20, "spread": .04, "within": {"root": 12, "shin": 30, **{f"spine_0{i}": 3 for i in range(1, 6)}},
                "points": {**each("heel", .355, 0, 0), **each("ball", .453, 0, .098), **(each("knee", *knee) if knee else {}), **({"hip_a": hip, "hip_b": hip} if hip else {})}, "spots": {"hip_a": ["thigh_r", [0, 0, 0]], "hip_b": ["thigh_l", [0, 0, 0]]}, "faces": {"sole_r": UP, "sole_l": UP, "palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, "com": [0, com],
                "bone": {"spine_01>neck_01": [0, 1, lean], **{f"upper_arm_{x}>forearm_{x}": [m * upper[0], *upper[1:]] for x, m in (("r", -1), ("l", 1))}, **{f"forearm_{x}>hand_{x}": [m * fore[0], *fore[1:]] for x, m in (("r", -1), ("l", 1))}}}
    goddess("goddess_low", {"flexion": 12, "abduction": 26, "rotation": 45}, 5, -5, {"flexion": 2, "abduction": 14}, 8, [.24, -1, .02], [.2, -1, .12])
    goddess("goddess_mid", {"flexion": 42, "abduction": 36, "rotation": 40}, 48, 5, {"flexion": 5, "abduction": 52, "rotation": 5}, 80, [.9, -.5, .1], [.1, .15, 1], hip=[None, .71, -.02])
    goddess("goddess_top", {"flexion": 68, "abduction": 60, "rotation": 38}, 88, 12, {"flexion": 0, "abduction": 88, "rotation": 85}, 90, [1, .02, .05], [.03, 1, .06], hip=[None, .59, -.085], lean=.12)
    clip("goddess_pose", [(0, "goddess_low"), (.5, "goddess_low"), (1.4, "goddess_mid", 1), (2.4, "goddess_top"), (4.6, "goddess_top")], 3.5)

    # ---- warrior 1: the right foot ahead, the left foot behind and turned out; the right knee bends over the ankle, the arms rise overhead
    def first(n, root, front, back, arm, reach, spine=0, turn=0, knee=None, lean=0, hips=(None, None), **more):
        pose(n, None, {**FLAT, "root": {"flexion": root, "rotation": turn}, **{f"spine_0{i}": {"flexion": spine, "rotation": -turn / 8} for i in range(2, 6)}, "neck": {"flexion": -2}, **front, **back, "upper_arm": arm, "forearm": {"flexion": 5}, "radius": {"supination": -84}}, hold=FEET, reach=["thigh_r"])
        G[n] = {"free": {**ARMS, **LEG, "root": ["flexion", "rotation", "side_bend"], "spine": ["flexion", "side_bend"]}, "soles": 60, "bones": 40, "palms": 20, "spread": .05, "spots": {"hipmid": ["pelvis", [0, 0, 0]]}, "within": {"root": 5, "thigh": 25, "thigh_l": 9, "foot_l": 14, "forearm": 4, "shin_l": 6, "spine_01": 1.5, **{f"spine_0{i}": 3 for i in range(2, 6)}},
                "points": {"heel_r": [-.09, 0, .38], "ball_r": [-.10, 0, .519], "heel_l": [.115, 0, -.50], "ball_l": [.213, 0, -.402], "hipmid": [.02, *hips], **({"knee_r": knee} if knee else {})}, "faces": {"sole_r": UP, "sole_l": UP, "palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]},
                "bone": {"spine_01>neck_01": [0, 1, lean], "upper_arm_r>hand_r": [-reach[0], *reach[1:]], "upper_arm_l>hand_l": reach}, "com": [.055, None], **more}
    BACK = lambda ext, dorsi: {"thigh_l": {"flexion": ext, "abduction": 8, "rotation": 38}, "shin_l": {"flexion": 4, "rotation": 8}, "foot_l": {"dorsiflexion": dorsi, "inversion": 24}}
    FRONT = lambda hip, shin, foot: {"thigh_r": {"flexion": hip, "abduction": 0}, "shin_r": {"flexion": shin}, "foot_r": {"dorsiflexion": foot}}
    first("first_low", 6, FRONT(36, 6, -22), BACK(-24, 14), {"flexion": 4, "abduction": 8}, [.18, -1, .06], turn=18, hips=(.80, -.05))
    first("first_mid", 7, FRONT(52, 36, -8), BACK(-27, 16), {"flexion": 88, "abduction": 4}, [.05, 0, 1], spine=-2, turn=18, hips=(.77, -.02))
    first("first_top", 8, FRONT(68, 64, 2), BACK(-30, 15.5), {"flexion": 168, "abduction": 4}, [.03, 1, -.02], spine=-4, turn=18, knee=[-.10, None, None], lean=-.03)
    G["first_top"]["bone"]["shin_r>foot_r"] = [0, -1, 0]
    clip("warrior_1", [(0, "first_low"), (.5, "first_low"), (1.5, "first_mid", 1), (2.6, "first_top"), (4.8, "first_top")], 3.7)
