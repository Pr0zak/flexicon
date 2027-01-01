"""Further yoga poses: sphinx, plank, upward-facing dog, locust, low lunge and tree."""
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip, between, there, arms, pair, onfeet = (L[k] for k in ("pose", "clip", "between", "there", "arms", "pair", "onfeet"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, BOTH, HANG, OUT, SIDE, STAND, fl, IN = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "HANG", "OUT", "SIDE", "STAND", "fl", "IN"))
    back, NOD, PALMS, DOWNWARD = (L[k] for k in ("back", "NOD", "PALMS", "DOWNWARD"))
    each = lambda k, v: {f"{k}_r": v, f"{k}_l": v}
    PRONE = {"root": {"flexion": 87}, "thigh": {"flexion": 3, "abduction": 2}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -58}, "toes": {"extension": -28}}
    arch = lambda *v: {f"spine_0{i + 1}": {"flexion": -x} for i, x in enumerate(v)}
    # face down: the lowest places of the belly, the chest and the tops of the toes, which the floor carries
    SPOTS = {"belly": ["pelvis", [0, .12, .172]], "chest": ["spine_05", [-.058, -.108, .172]], "toetop_r": ["toes_r", [.0, .008, .028]], "toetop_l": ["toes_l", [.0, .008, .028]]}
    def lying(n, legs=True, belly=0, **within):
        g = G[n]; g["spots"] = {**g.get("spots", {}), **SPOTS}; g["free"] = {**g["free"], **({"thigh": ["flexion"]} if legs else {})}
        g["within"] = {"thigh": 10, **g.get("within", {}), **within}
        g["points"] = {**g.get("points", {}), "belly": [0, belly, None], **(each("toetop", [None, 0, None]) if legs else {})}

    # ---- sphinx: face down, the forearms on the floor; the chest lifts until the elbows are under the shoulders
    REST = {"forearm": fl, "hips_front": fl, "toes": fl}
    A, B = [.50, -.42, .76], [.02, -1, .0]
    for n, u, up, ab, rot, bend, turn in (("low", 0, 140, 35, -20, 50, -130), ("q1", .25, 120, 25, -20, 50, -135), ("mid", .5, 89, 20, -18, 55, -135), ("q3", .75, 70, 0, -8, 60, -155), ("top", 1, 57, -10, -4, 73, -164)):
        n = "sphinx_" + n; v = [x * u for x in (8, 8, 8, 6, 5)] if u else (2, 2, 2, 1.5, 1.5)
        pose(n, None, {**FLAT, **PRONE, **arch(*v), "neck": {"flexion": 13 - 21 * u}, "upper_arm": {"flexion": up, "abduction": ab, "rotation": rot}, "forearm": {"flexion": bend}, "radius": {"supination": turn}, "hand": {"flexion": -8}}, hold=REST)
        arms(n, [a + (b - a) * u for a, b in zip(A, B)], [.0, -.02, 1], [0, -1, 0])
        G[n]["bones"] = 8; G[n]["free"] = {**ARMS, "hand": ["flexion"], "spine": ["flexion"]}
        G[n]["points"] = {**each("forearm", [None, .002 + .03 * u ** 1.5, None]), **each("flat_palm", [None, .008, None])}; lying(n, belly=-.004 if u < .1 else -.003 if u < .7 else 0, **{f"spine_0{i}": 3 if u else 1 for i in range(1, 6)})
    clip("sphinx", [(0, "sphinx_low"), (.5, "sphinx_low"), (1.0, "sphinx_q1", 1), (1.5, "sphinx_mid", 1), (2.0, "sphinx_q3", 1), (2.6, "sphinx_top"), (5, "sphinx_top")], 3.8)

    # ---- plank: from hands and knees one leg after the other steps back, until the body is one line over straight arms
    DOWN = [0, -1, 0]; side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    HANDS = {"upper_arm": {"flexion": 88, "abduction": 1, "rotation": -36}, "forearm": {"flexion": -2}, "radius": {"supination": -137}, "hand": {"flexion": -85}}
    KNEEL = lambda x: {f"thigh_{x}": {"flexion": 84, "abduction": 8, "rotation": 0}, f"shin_{x}": {"flexion": 98, "rotation": -22}, f"foot_{x}": {"dorsiflexion": 33, "inversion": 20}, f"toes_{x}": {"extension": 70}}  # as the downward dog starts
    ARM1 = {**ARMS, "hand": ["flexion"]}; ARM2 = {**ARMS, "hand": ["flexion", "deviation"]}; BEND = lambda x: {f"thigh_{x}": ["flexion"], f"shin_{x}": ["flexion"], f"foot_{x}": ["dorsiflexion"], f"toes_{x}": ["extension"]}
    ahead = lambda deg, *xs: {f"hand_{x}>middle_01_{x}": [(-1 if x == "r" else 1) * sin(radians(deg)), .06, cos(radians(deg))] for x in xs or "rl"}  # the fingers of a planted hand point forward, this many degrees outward: without it the hand turns on the floor
    TUCK = lambda x: {**BEND(x), f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}; SHINS = {f"shin_{x}>foot_{x}": [0, .25, -1] for x in "rl"}  # a shin straight back, the toes flat
    MID = {"middle": ["pelvis", [0, 0, 0]]}  # the trunk stays over the middle, so that both arms stand alike
    PT = {**FLAT, "root": {"flexion": 84}, "neck": {"flexion": -6}, **HANDS, **KNEEL("r"), **KNEEL("l")}; PW = {"root": 8, "thigh": 15, "shin": 12, "foot": 12, "toes": 15, "forearm": 4, "upper_arm": 20, "radius": 20, "hand": 20}
    pose("plank_table", None, PT, hold={"flat_palm": fl, "knee": fl, "ball": fl})
    G["plank_table"] = {"free": {**ARM2, "root": ["flexion"], **TUCK("r"), **TUCK("l")}, "spread": .05, "palms": 20, "faces": {**PALMS, "toes_r": UP, "toes_l": UP}, "bone": {**SHINS, **ahead(5)}, "floor": 1, "limits": .5, "margin": 4, "even": True, "within": PW, "points": {**side("flat_palm", .17, 0, 0), **side("knee", None, .004, -.56), **side("ball", .19, 0, -.99), **side("heel", None, None, None)}, "soles": 36}
    BACK = lambda x, thigh, shin, foot=13, toes=58, turn=-20: {f"thigh_{x}": {"flexion": thigh, "abduction": 3, "rotation": turn}, f"shin_{x}": {"flexion": shin}, f"foot_{x}": {"dorsiflexion": foot}, f"toes_{x}": {"extension": toes}}
    pose("plank_top", None, {**FLAT, "root": {"flexion": 71}, "neck": {"flexion": -6}, "scapula": {"protraction": 6}, **HANDS, "upper_arm": {"flexion": 70, "abduction": -4, "rotation": -40}, "forearm": {"flexion": -4}, "hand": {"flexion": -94},
         **BACK("r", 0, 2, toes=62), **BACK("l", 0, 2, toes=62)}, hold={"flat_palm": fl, "ball": fl})
    G["plank_top"] = {"free": {**ARM2, "root": ["flexion"], "foot": ["dorsiflexion"]}, "spread": .05, "palms": 20, "faces": PALMS, "points": {**side("flat_palm", .17, 0, 0), **side("ball", None, 0, None)}, "bone": {"upper_arm_r>hand_r": DOWN, "upper_arm_l>hand_l": DOWN, **ahead(5)}, "bones": 30, "within": {"hand": 5}}
    # the right leg goes back first, then the left; each foot comes off the floor on its way
    ON_L = {"flat_palm": fl, "knee_l": fl, "ball_l": fl}; ON_R = {"flat_palm": fl, "ball_r": fl}
    P["plank_leave"] = {**P["plank_table"], "hold": ON_L}; G["plank_leave"] = G["plank_table"]
    def kneeling(n, leg, hold, foot=None):  # on both hands and the left knee, the right leg as drafted
        pose(n, None, {**PT, **leg}, hold=hold)
        G[n] = {**G["plank_table"], "even": False, "faces": {**PALMS, "toes_l": UP}, "within": {**PW, "thigh_l": 22, "shin_l": 18}, "bone": {"shin_l>foot_l": SHINS["shin_l>foot_l"], **ahead(5)}, "free": {**ARM2, "root": ["flexion"], **TUCK("l"), **({"thigh_r": ["flexion", "abduction"], "shin_r": ["flexion"], "foot_r": ["dorsiflexion"]} if foot else {}), **(TUCK("r") if isinstance(foot, float) else {})}, "like": ["plank_table", ["knee_l", "ball_l", *(["ball_r", "heel_r"] if isinstance(foot, float) else [])]], "raise": {"ball_r": foot, "heel_r": foot} if isinstance(foot, float) else {},
                "spots": MID, "points": {**side("flat_palm", .17, 0, 0), "middle": [0, None, None], **({"ball_r": foot} if isinstance(foot, list) else {})}}
    kneeling("plank_lift", {**KNEEL("r"), "shin_r": {"flexion": 106}, "toes_r": {"extension": 55}}, ON_L, .12); kneeling("plank_peel", {**KNEEL("r"), "shin_r": {"flexion": 102, "rotation": -18}, "toes_r": {"extension": 62}}, ON_L, .05); kneeling("plank_swing", {**BACK("r", 62, 96, 0, 20, 0), "thigh_r": {"flexion": 62, "abduction": 12}}, ON_L); kneeling("plank_reach", BACK("r", 28, 12, 22, 55), ON_L, [-.13, .05, -1.304]); kneeling("plank_hover", BACK("r", 28, 12, 22, 55), ON_L, [-.13, .016, -1.305]); kneeling("plank_step", BACK("r", 28, 12, 22, 55), {**ON_L, "ball_r": fl}, [-.13, 0, -1.305])
    for n, y in (("plank_reach", .05), ("plank_hover", .016), ("plank_step", 0)): G[n]["points"]["heel_r"] = [None, .113 + y, -1.399]  # straight down
    P["plank_go"] = {**P["plank_step"], "hold": ON_R}; G["plank_go"] = G["plank_step"]
    for n, leg, foot, root, hip in (("plank_rise", {**KNEEL("l"), "shin_l": {"flexion": 104}, "toes_l": {"extension": 72}}, [.19, .12, -1.0], 85, 27), ("plank_join", BACK("l", 30, 52, 0, 25, 0), None, 78, 12), ("plank_near", BACK("l", 16, 32, 8, 40, -10), None, 75, 7), ("plank_land", BACK("l", 4, 14, 14, 74), [.13, .065, -1.304], 72, 2)):
        pose(n, None, {**P["plank_top"]["angles"], "forearm": {"flexion": -4}, "root": {"flexion": root}, "upper_arm": {"flexion": root - 1, "abduction": -4, "rotation": -40}, **leg, **{k: v for k, v in BACK("r", hip, 8 if hip > 9 else 2, 20 if hip > 9 else 13).items() if k != "toes_r"}}, hold=ON_R)
        G[n] = {**G["plank_top"], "free": {**ARM2, "root": ["flexion"], "thigh_r": ["flexion"], "foot_r": ["dorsiflexion"], **({"thigh_l": ["flexion", "abduction"], "shin_l": ["flexion"]} if foot else {})}, "points": {**side("flat_palm", .17, 0, 0), "ball_r": [-.13, 0, -1.305], **({"ball_l": foot} if foot else {})}, "within": {"forearm": 4, "radius": 25, "root": 6, "thigh_r": 8, "toes_r": 12}, "floor": 1, "limits": 2, "margin": 3, "sink": 4}; G[n]["free"]["toes_r"] = ["extension"]
    G["plank_rise"] |= {"like": ["plank_table", ["ball_l", "heel_l"]], "raise": {"ball_l": .12, "heel_l": .12}}; G["plank_rise"]["free"] |= TUCK("l"); del G["plank_rise"]["points"]["ball_l"]
    G["plank_top"]["points"] = {**side("flat_palm", .17, 0, 0), **side("ball", .13, 0, -1.305)}; G["plank_top"]["free"] = {**G["plank_top"]["free"], "thigh": ["abduction"]}
    P["plank_touch"] = {**P["plank_top"], "angles": {**P["plank_top"]["angles"], "toes_l": {"extension": 74}}}; G["plank_touch"] = G["plank_top"]  # the ball of the left foot lands before its toes
    clip("plank_pose", [(0, "plank_table"), (.5, "plank_leave"), (.66, "plank_peel", 1), (.82, "plank_lift", 1), (1.1, "plank_swing", 1), (1.4, "plank_reach", 1), (1.52, "plank_hover", 1), (1.62, "plank_step"), (1.8, "plank_go"), (2.05, "plank_rise", 1), (2.4, "plank_join", 1), (2.65, "plank_near", 1), (2.85, "plank_land", 1), (3.0, "plank_touch"), (3.25, "plank_top"), (5.2, "plank_top")], 4)

    # ---- upward-facing dog: face down, the hands beside the lower ribs; the arms straighten until only hands and the tops of the feet are on the floor
    UD = {"flat_palm": fl, "toes": fl}
    pose("updog_low", None, {**FLAT, **PRONE, **arch(1, 1, 1, 1, 1), "neck": {"flexion": 13}, "upper_arm": {"flexion": -38, "abduction": 14, "rotation": -10}, "forearm": {"flexion": 122}, "radius": {"supination": -150}, "hand": {"flexion": -85}}, hold={**UD, "hips_front": fl})
    pose("updog_top", None, {**FLAT, **PRONE, "root": {"flexion": 66}, **arch(10, 10, 10, 8, 8), "neck": {"flexion": -10}, "thigh": {"flexion": -16, "abduction": 2}, "upper_arm": {"flexion": 20, "abduction": 5, "rotation": -20}, "forearm": {"flexion": 4}, "radius": {"supination": -150}, "hand": {"flexion": -84}}, hold=UD)
    def updog(n, u):
        if n not in P: between(n, "updog_low", "updog_top", u); P[n]["hold"] = UD
        G[n] = {"free": {**ARM2, "thigh": ["flexion"], **({"root": ["flexion"]} if u else {})}, "spots": SPOTS, "spread": .05, "palms": 20, "faces": PALMS, "within": {"root": 12, "thigh": 14, "forearm": 30, "radius": 12},
                "points": {**side("flat_palm", .21, 0, .19), **each("toetop", [None, 0, None]), **each("ball", [None, None, -1.111 - .012 * u]), **({"knee_r": [None, .037 + .04 * u, None]} if u else {"belly": [0, 0, 0]})},
                "bones": 30, "limits": 1, "margin": 3, "bone": {**ahead(4), **({"upper_arm_r>hand_r": DOWN, "upper_arm_l>hand_l": DOWN} if u == 1 else {})}}
    for n, u in (("low", 0), ("q1", .25), ("mid", .5), ("q3", .75), ("top", 1)): updog("updog_" + n, u)
    P["updog_leave"] = {**P["updog_low"], "hold": UD}; G["updog_leave"] = G["updog_low"]
    clip("upward_dog", [(0, "updog_low"), (.5, "updog_leave"), (1.1, "updog_q1", 1), (1.7, "updog_mid", 1), (2.3, "updog_q3", 1), (3.0, "updog_top"), (5.2, "updog_top")], 4.2)

    # ---- locust: face down, the arms along the body; head, chest, arms and legs lift together, the belly stays down
    pose("locust_low", None, {**FLAT, **PRONE, **arch(3, 3, 3, 2, 2), "neck": {"flexion": 14}, "upper_arm": {"flexion": 14, "abduction": 10, "rotation": -10}, "forearm": {"flexion": 6}, "radius": {"supination": -20}, "hand": {"flexion": 0}}, hold={"hips_front": fl, "toes": fl})
    G["locust_low"] = {"free": {**ARM1, "thigh": ["flexion"]}, "spots": SPOTS, "spread": .05, "palms": 20, "faces": PALMS, "points": {"belly": [0, 0, None], **each("toetop", [None, 0, None]), **side("flat_palm", .27, .006, None)}, "bone": {"upper_arm_r>hand_r": [-.14, -.2, -1], "upper_arm_l>hand_l": [.14, -.2, -1]}, "bones": 20}
    pose("locust_top", None, {**FLAT, **PRONE, "root": {"flexion": 90}, **arch(10, 10, 10, 8, 8), "neck": {"flexion": -4}, "thigh": {"flexion": -10, "abduction": 2}, "foot": {"dorsiflexion": -50}, "toes": {"extension": -10},
         "upper_arm": {"flexion": -22, "abduction": 12, "rotation": -10}, "forearm": {"flexion": 4}, "radius": {"supination": -20}, "hand": {"flexion": 0}}, hold={"hips_front": fl})
    G["locust_top"] = {"free": ARM1, "spots": SPOTS, "spread": .05, "palms": 20, "faces": PALMS, "points": {"belly": [0, 0, None]}, "bone": {"upper_arm_r>hand_r": [-.16, .10, -1], "upper_arm_l>hand_l": [.16, .10, -1]}, "bones": 30}
    between("locust_mid", "locust_low", "locust_top", .5); P["locust_mid"]["hold"] = {"hips_front": fl}
    G["locust_mid"] = {**G["locust_top"], "bone": {"upper_arm_r>hand_r": [-.15, -.06, -1], "upper_arm_l>hand_l": [.15, -.06, -1]}}
    P["locust_leave"] = {**P["locust_low"], "hold": {"hips_front": fl}}; G["locust_leave"] = G["locust_low"]
    clip("locust", [(0, "locust_low"), (.5, "locust_leave"), (1.4, "locust_mid", 1), (2.3, "locust_top"), (4.6, "locust_top")], 3.5)

    # ---- low lunge: the left foot forward between the hands, the right knee down; the hips sink forward, the trunk and the arms rise
    LUNGE = {"heel_l": fl, "ball_l": fl, "knee_r": fl, "instep_r": fl}; ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    GROUND = {"heel_l": [.10, 0, 0], "ball_l": [.115, 0, None], "knee_r": [-.09, .002, -.64], "instep_r": [-.10, .010, None], "hipmid": [0, None, None], "knee_l": [.11, None, None]}
    def lunge(n, root, hip_l, knee_l, hip_r, knee_r, arm, more, lean=0, high=None, **goal):
        pose(n, None, S({**FLAT, "root": {"flexion": root}, "thigh_l": {"flexion": hip_l, "abduction": 4}, "shin_l": {"flexion": knee_l}, "foot_l": {"dorsiflexion": 6}, "thigh_r": {"flexion": hip_r, "abduction": 0}, "shin_r": {"flexion": knee_r}, "foot_r": {"dorsiflexion": -55}, "toes_r": {"extension": -36},
             "upper_arm": {"flexion": arm, "abduction": 5}, "forearm": {"flexion": 6}, "radius": {"supination": -85}, **more}), hold=LUNGE)
        G[n] = {"free": {**ARM1, "root": ["flexion"], **ONE("l"), "thigh_r": ["flexion", "abduction", "rotation"], "shin_r": ["flexion"], "foot_r": ["dorsiflexion"], **goal.pop("free", {})}, "spots": {"hipmid": ["pelvis", [0, 0, 0]]}, "spread": .05, "soles": 80, "palms": 15, "bones": 30, "within": {"root": 14, "forearm": 6, "thigh_r": 12, "thigh_l": 8 if n == "lunge_low" else 14, "shin": 30, **{f"spine_0{i}": 5 for i in range(1, 6)}}, "faces": {"sole_l": [.04, 1, 0], **goal.pop("faces", {})},
                **({} if n == "lunge_top" else {"like": ["lunge_top", ["ball_l"]]}), "points": {**GROUND, "hipmid": [lean, high, None], **goal.pop("points", {})}, **goal}
    S = L["S"]
    lunge("lunge_low", 38, 118, 88, 2, 58, 50, {**back(64), "neck": {"flexion": -14}, "radius": {"supination": -120}}, lean=.045, high=.475, bone={"upper_arm_r>hand_r": [.08, -1, .12], "upper_arm_l>hand_l": [.12, -1, .12]})
    G["lunge_low"]["points"].pop("knee_l")
    lunge("lunge_mid", 32, 104, 86, -22, 66, 80, {**back(8), "neck": {"flexion": -4}}, lean=.06, high=.445, bone={"upper_arm_r>hand_r": [-.2, -.1, 1], "upper_arm_l>hand_l": [.2, -.1, 1], "spine_01>neck_01": [0, 1, .5]})
    lunge("lunge_top", 10, 96, 92, -30, 56, 168, {**arch(2, 2, 2, 1, 1), "neck": {"flexion": -4}}, lean=.045, high=.435, faces={"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, bone={"upper_arm_r>hand_r": [-.04, 1, .04], "upper_arm_l>hand_l": [.04, 1, .04], "spine_01>neck_01": [0, 1, .02], "shin_l>foot_l": DOWN})
    for n, a, b, lean, high in (("lunge_q1", "lunge_low", "lunge_mid", .065, .46), ("lunge_q3", "lunge_mid", "lunge_top", .05, .44)):
        between(n, a, b, .5); G[n] = {**{k: v for k, v in G["lunge_mid"].items() if k != "bone"}, "points": {**G["lunge_mid"]["points"], "hipmid": [lean, high, None]}}
    clip("low_lunge", [(0, "lunge_low"), (.5, "lunge_low"), (1.1, "lunge_q1", 1), (1.7, "lunge_mid", 1), (2.3, "lunge_q3", 1), (3.0, "lunge_top"), (5.4, "lunge_top")], 4.2)

    # ---- tree: the weight goes onto the left foot, the right foot is set against the inside of the left thigh, the palms meet at the chest
    ONLY = {"heel_l": fl, "ball_l": fl}; OVER = [.108, .07]; LEG3 = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    LEFT = {"thigh_l": {"flexion": 2, "abduction": -6, "rotation": 14}, "shin_l": {"flexion": 3}, "foot_l": {"dorsiflexion": 1}}
    BOTHFEET = {"free": {**ARMS, **LEG3("l"), **LEG3("r"), "root": ["flexion", "side_bend"]}, "soles": 40, "bones": 40, "palms": 15, "spread": .04, "within": {"thigh": 30, "shin": 3},
                "faces": {"sole_l": UP, "sole_r": UP, **IN}, "bone": dict(G["stand_tall"]["bone"]), "points": {"heel_l": [.09, 0, 0], "heel_r": [-.09, 0, 0], "ball_l": [.115, 0, .137], "ball_r": [-.115, 0, .137]}}
    pose("tree_stand", None, {**P["stand_tall"]["angles"], "thigh": {"flexion": 4, "abduction": 3, "rotation": 14}}, hold=FEET); G["tree_stand"] = {**BOTHFEET, "com": [0, .07]}
    P["tree_shift"] = {**P["tree_stand"]}; G["tree_shift"] = {**BOTHFEET, "com": [.10, .07], "like": ["tree_stand", ["ball_l", "ball_r"]], "points": {"heel_l": [.09, 0, 0], "heel_r": [-.09, 0, 0]}}
    P["tree_leave"] = {**P["tree_shift"], "hold": ONLY}; G["tree_leave"] = G["tree_shift"]
    TREE = {"free": {**ARM1, "root": ["flexion", "side_bend"], "spine": ["side_bend"], **LEG3("l"), **ONE("r")}, "spread": .04, "soles": 40, "bones": 30, "palms": 20, "com": OVER,
            "within": {"root": 8, **{f"spine_0{i}": 2 for i in range(1, 6)}, "thigh_l": 30, "shin_l": 3}, "like": ["tree_stand", ["ball_l"]], "points": {"heel_l": [.09, 0, 0]}}
    PRAY = {"spots": {"heart": ["spine_05", [0, .0, .25]], "in_a": ["thigh_l", [-.075, -.20, .0]], "in_b": ["thigh_l", [-.06, -.335, .0]]}, "meet": {"flat_palm_r>heart": [-.014, 0, 0], "flat_palm_l>heart": [.014, 0, 0], "heel_r>in_a": [0, 0, 0], "ball_r>in_b": [0, 0, 0]},
            "faces": {"sole_l": UP, "sole_r": [-1, 0, 0], "palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, "bone": {"spine_01>neck_01": UP, "thigh_r>shin_r": [-1, -.55, .12], "forearm_r>hand_r": [.75, .6, .25], "forearm_l>hand_l": [-.75, .6, .25]}}
    pose("tree_top", None, {**FLAT, **LEFT, "thigh_r": {"flexion": 30, "abduction": 66, "rotation": 40}, "shin_r": {"flexion": 146, "rotation": -14}, "foot_r": {"dorsiflexion": 5, "inversion": 10},
         "upper_arm": {"flexion": 22, "abduction": 18, "rotation": -45}, "forearm": {"flexion": 128}, "radius": {"supination": -80}, "hand": {"flexion": -55}}, hold=ONLY)
    G["tree_top"] = {**TREE, **PRAY, "com": [.17, .07], "within": {**TREE["within"], "root": 12, "thigh_r": 9, "shin_r": 9}, "points": {**TREE["points"], "knee_l": [.132, None, None]}}
    HANGS = {k: v for k, v in G["stand_tall"]["bone"].items()}
    pose("tree_peel", None, {**P["stand_tall"]["angles"], **LEFT, "thigh_r": {"flexion": 28, "abduction": 12, "rotation": 14}, "shin_r": {"flexion": 50}, "foot_r": {"dorsiflexion": -15}}, hold=ONLY)
    G["tree_peel"] = {**TREE, "com": [.098, .07], "free": {**{k: v for k, v in TREE["free"].items() if k[-2:] != "_r"}, **ARMS, **LEG3("r")}, "faces": {"sole_l": UP, **IN}, "bone": HANGS, "points": {**TREE["points"], "ball_r": [-.110, .10, .137], "heel_r": [-.085, .125, .006]}}
    pose("tree_lift", None, {**P["stand_tall"]["angles"], **LEFT, "thigh_r": {"flexion": 45, "abduction": 40, "rotation": 28}, "shin_r": {"flexion": 105, "rotation": -8}, "foot_r": {"dorsiflexion": -5},
         "upper_arm": {"flexion": 22, "abduction": 24, "rotation": -25}, "forearm": {"flexion": 80}, "radius": {"supination": -80}, "hand": {"flexion": -25}}, hold=ONLY)
    G["tree_lift"] = {**TREE, "com": [.142, .07], "within": {**TREE["within"], "thigh_r": 14, "shin_r": 14, "foot_r": 12}, "faces": {"sole_l": UP}, "bone": {"spine_01>neck_01": UP, "thigh_r>shin_r": [-.7, -.6, .4]}, "points": {**TREE["points"], "ball_r": [-.03, .36, .17]}}
    clip("tree_pose", [(0, "tree_stand"), (.5, "tree_stand"), (1.3, "tree_shift"), (1.5, "tree_leave"), (1.9, "tree_peel"), (2.6, "tree_lift", 1), (3.4, "tree_top"), (5.8, "tree_top")], 4.6)
