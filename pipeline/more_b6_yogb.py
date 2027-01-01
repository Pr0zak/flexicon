"""Yoga on the shoulders, between the heels and on the hands: fish, plow, shoulderstand, hero and crow."""

def add(L):
    P, C, G, M, PLACES = (L[k] for k in ("P", "C", "G", "M", "PLACES"))
    pose, clip = (L[k] for k in ("pose", "clip"))
    FLAT, ARMS, UP, fl, PALMS, LEGS3B, LOW = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "PALMS", "LEGS3B", "LOW"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    curl = lambda *v: {f"spine_0{i + 1}": {"flexion": f} for i, f in enumerate(v)}  # bend of each part of the spine, from the pelvis up
    nod = lambda f: {k: {"flexion": round(f / 3, 2)} for k in ("neck_01", "neck_02", "head")}  # bend of the whole neck
    trunk = lambda d: {f"spine_0{i}": d for i in range(1, 6)}; NECK = {k: 8 for k in ("neck_01", "neck_02", "head")}
    PIN = {"pin": True}; DOWN = [0, -1, 0]; HIPMID = {"hipmid": ["pelvis", [0, 0, 0]]}
    HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}

    PLACES["hip"] = {"joint": "pelvis", "at": [-.0873, -.0435, .0419]}

    UNDER = {f"under_{x}": [f"radius_ease1_{x}", [m * .0343, -.0787, .0053]] for x, m in (("r", 1), ("l", -1))}  # the lowest skin of a forearm with the palm down

    # ---- fish: on the back with straight legs; the elbows press down, the chest lifts and arches until the head touches the floor again
    def fish(n, root, bow, neck, arm, elbow, high, head):
        k = "fish_pose_" + n
        pose(k, None, {**FLAT, "root": {"flexion": root}, **curl(*bow), **nod(neck), "upper_arm": {"flexion": arm, "abduction": 8}, "forearm": {"flexion": elbow}, "radius": {"supination": -150}, "hand": {"flexion": -elbow / 2}, "thigh": {"flexion": root + 90, "abduction": -1}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": -12}}, hold={"back": fl} if n == "low" else {"hip": PIN, "heel": fl, "forearm": fl})
        G[k] = {"free": {**ARMS, "thigh": ["flexion"], "root": ["flexion"], "spine": ["flexion"], "neck": ["flexion"]}, "spread": .05, "even": True, "palms": 20, "floor": 1, "sink": 2, "faces": PALMS, "bones": 40, "bone": two("hand", "middle_01", .09, .14, 1), "spots": {**HIPS, "nape": ["spine_05", [0, .08, -.09]], "headback": ["head", [0, .08, -.09]], **UNDER}, "within": {"root": 6, **trunk(2), **NECK, "forearm": 40},
                "points": {**side("hip", None, .10, 0), **side("heel", None, .017, None), **side("flat_palm", .27, .014 if n == "low" else .008, .02), **side("forearm", None, .037 if n == "low" else .012, None), **({} if high is None else {"nape": [0, high, None]}), head[0]: [0, head[1], None]}}
    fish("low", -90, (0, 0, 0, 0, 0), 4, 0, 4, None, ("headback", .004)); fish("q1", -80, (-3, -3, -3, -2, -2), 0, -12, 25, .03, ("headback", .05)); fish("mid", -68, (-6, -6, -6, -5, -5), -8, -35, 45, .08, ("headback", .09)); fish("q3", -60, (-9, -9, -9, -7, -7), -30, -45, 60, .115, ("crown", .09))
    fish("top", -58, (-10, -10, -10, -7.5, -7.5), -60, -50, 60, .13, ("crown", .004))
    P["fish_pose_go"] = {**P["fish_pose_low"], "hold": P["fish_pose_top"]["hold"]}; G["fish_pose_go"] = {"same": "fish_pose_low"}
    n = "fish_pose_"; clip("fish_pose", [(0, n + "low"), (.6, n + "go"), (1.2, n + "q1", 1), (1.8, n + "mid", 1), (2.4, n + "q3", 1), (3.1, n + "top"), (5.3, n + "top")], 4.2)

    # ---- plow and shoulderstand: on the back, the knees are drawn in and the pelvis rolls up until the weight is on shoulders and upper arms; the head stays where it lies
    BEHIND = [*PLACES["pelvis_low"]["region"], "spine_04", "spine_05", "neck_01"] + [f"{k}_{x}" for x in "rl" for k in ("scapula", "triceps_blade", "blade_angle", "blade_root", "blade_top", "trapezius_middle", "trapezius_outer", "upper_arm", "upper_arm_ease1", "upper_arm_ease2", "forearm", "forearm_ease1", "radius", "radius_ease1", "radius_ease2")]
    PLACES["b6yogb_behind"] = {"region": BEHIND}  # the whole back with the arms: what of it is lowest lies on the floor
    PLACES["b6yogb_head"] = {"joint": "head", "at": [0, .08, -.09]}; HEAD = {"headback": ["head", [0, .08, -.09]], "nape": ["spine_05", [0, .08, -.09]], "c7": ["spine_05", [0, .125, -.055]]}
    LOWEST = {"tuck": ["spine_04", [-.073, .102, -.092]], "q1": ["spine_05", [-.043, .065, -.068]], "mid": ["spine_05", [-.030, .093, -.065]], "lift": ["spine_05", [-.030, .093, -.065]], "hands": ["neck_01", [-.005, .007, -.072]], "q3": ["neck_01", [-.005, .007, -.072]], "top": ["neck_01", [-.005, .007, -.072]]}  # the skin of the upper back that carries the weight, as the trunk rolls up
    for x in "rl": PLACES[f"b6yogb_arm_{x}"] = {"region": [j for j in BEHIND if j[:9] in ("upper_arm", "forearm_r", "forearm_l", "forearm_e", "radius_r", "radius_l", "radius_ea") and j[-1] == x]}
    ROLL = {"b6yogb_behind": fl, "b6yogb_head": PIN}; PROPPED = {"b6yogb_head": PIN, "b6yogb_arm_r": fl, "b6yogb_arm_l": fl}
    def roll(k, root, spine, leg, arm, elbow, turn=-150, hand=0, face=-88, toe=-20, tip=20, hold=ROLL, points={}, within={}, free={}, arms={}, **goal):
        thigh, shin = leg; first = k.endswith("_low"); rest = LOWEST.get(k.split("_")[-1])
        pose(k, None, {**FLAT, "root": {"flexion": root}, **curl(*spine), **nod(face - root - sum(spine)), "upper_arm": {"flexion": arm[0], "abduction": arm[1], "rotation": arm[2]}, "forearm": {"flexion": elbow}, "radius": {"supination": turn}, "hand": {"flexion": hand}, "thigh": {"flexion": thigh, "abduction": -2}, "shin": {"flexion": shin}, "foot": {"dorsiflexion": toe}, "toes": {"extension": tip}}, hold={"b6yogb_behind": fl} if first else hold)
        G[k] = {"free": {**ARMS, "scapula": ["protraction", "elevation"], "neck": ["flexion"], "root": ["flexion"], "spine": ["flexion"], **free}, "spread": .05, "even": True, "palms": 15, "bones": 30, "floor": 1, "sink": 2, "limits": .5, "spots": {**HEAD, **HIPMID, **({"rest": rest} if rest else {}), **UNDER}, "within": {**NECK, "root": 5, "scapula": 20, **trunk(3), **({"forearm": 12} if elbow < 9 else {}), **within}, "points": {"headback": [0, .004, 0], **({"rest": [None, -.006 if rest[0] == "neck_01" else .001, None]} if rest else {}), **arms, **points}, **goal}
    FLOORARMS = {"faces": PALMS, "bone": {**two("upper_arm", "forearm", .12, -.15, 1), **two("forearm", "hand", .06, -.03, 1)}, "bones": 10, "arms": {**side("under", None, .001, None), **side("flat_palm", None, .008, None)}}  # the arms flat on the floor beside the trunk
    def start(k):
        roll(k + "_low", -90, (0, 0, 0, 0, 0), (0, 1), (-2, 10, 0), 6, **FLOORARMS)
        P[k + "_go"] = {**P[k + "_low"], "hold": ROLL}; G[k + "_go"] = {"same": k + "_low"}
        roll(k + "_tuck", -92, (1, 1, 0, 0, 0), (112, 125), (-2, 10, 0), 6, **FLOORARMS)
    start("plow_pose"); start("shoulderstand")
    roll("plow_pose_q1", -126, (9, 8, 6, 3, 2), (122, 120), (-12, 10, 0), 6, **FLOORARMS)
    roll("plow_pose_mid", -160, (10, 9, 8, 6, 5), (118, 95), (-30, 10, 0), 6, **FLOORARMS)
    roll("plow_pose_q3", -184, (10, 9, 9, 8, 8), (108, 50), (-42, 10, 0), 6, toe=5, tip=40, face=-78, **FLOORARMS)
    roll("plow_pose_top", -192, (10, 10, 10, 9, 9), (104, 2), (-45, 10, 0), 6, toe=8, tip=55, face=-75, free={"thigh": ["flexion"], "toes": ["extension"], "foot": ["dorsiflexion"]}, points=side("ball", None, .012, -.24), within={"toes": 20, "foot": 8}, **FLOORARMS)
    P["plow_pose_near"] = dict(P["plow_pose_top"]); G["plow_pose_near"] = {**G["plow_pose_top"], "points": {**G["plow_pose_top"]["points"], **side("ball", None, .05, -.24)}}  # the toes come straight down
    n = "plow_pose_"; clip("plow_pose", [(0, n + "low"), (.5, n + "go"), (1.3, n + "tuck", 1), (1.9, n + "q1", 1), (2.5, n + "mid", 1), (3.1, n + "q3", 1), (3.75, n + "near"), (4.15, n + "top"), (6.3, n + "top")], 5.1)

    LOIN = {f"loin_{x}": ["spine_03", [m * .085, .04, -.135]] for x, m in (("r", -1), ("l", 1))}
    PROP = {"meet": {f"flat_palm_{x}>loin_{x}": [0, 0, 0] for x in "rl"}, "bone": {**two("upper_arm", "forearm", .06, -.3, 1), **two("hand", "middle_01", -.35, 1, .1)}, "palms": 8, "faces": {"palm_face": [.2, .2, -1], "palm_face_l": [-.2, .2, -1]}}
    roll("shoulderstand_q1", -126, (9, 8, 6, 3, 2), (122, 120), (-12, 10, 0), 6, **FLOORARMS)
    roll("shoulderstand_mid", -152, (10, 9, 8, 6, 5), (116, 108), (-26, 10, 0), 6, **FLOORARMS)
    BACKHAND = {"palm_face": [.2, .2, -1], "palm_face_l": [-.2, .2, -1]}  # the hands come round behind the back
    roll("shoulderstand_lift", -155, (10, 9, 8, 6, 5), (110, 106), (-32, 8, -15), 25, -110, 10, points=side("flat_palm", .21, .10, None), faces={"palm_face": [.6, -.8, 0], "palm_face_l": [-.6, -.8, 0]}, bone={**two("upper_arm", "forearm", .10, -.15, 1), **two("hand", "middle_01", 0, .4, 1)})
    roll("shoulderstand_hands", -163, (9, 9, 8, 7, 6), (92, 98), (-50, 6, -30), 60, -20, -10, hold=PROPPED, within={"radius": 12}, points=side("flat_palm", .17, .18, .66), faces=BACKHAND, bone={**two("upper_arm", "forearm", .08, -.3, 1), **two("hand", "middle_01", -.2, 1, .1)})
    roll("shoulderstand_q3", -170, (7, 7, 7, 6, 6), (60, 80), (-54, 4, -34), 98, -2, -5, face=-82, margin=3, within={**dict.fromkeys(NECK, 1), "radius": 8}, hold=PROPPED, **PROP)
    roll("shoulderstand_top", -186, (10, 10, 10, 9, 9), (2, 2), (-54, 4, -34), 98, -2, -5, toe=-10, face=-84, margin=3, within={**dict.fromkeys(NECK, 1), "radius": 8}, hold=PROPPED, **PROP)
    for k in ("q3", "top"): G["shoulderstand_" + k]["spots"] = {**G["shoulderstand_" + k]["spots"], **LOIN}
    n = "shoulderstand_"; clip("shoulderstand", [(0, n + "low"), (.5, n + "go"), (1.3, n + "tuck", 1), (1.9, n + "q1", 1), (2.5, n + "mid"), (2.85, n + "lift", 1), (3.35, n + "hands", 1), (4.0, n + "q3"), (4.2, n + "q3"), (5.1, n + "top"), (7.3, n + "top")], 6.1)

    # ---- hero: kneeling tall, the knees together and the feet apart; the hips sink until they are on the floor between the feet
    SHINS = {"knee": fl, "toes": fl}
    def hero(n, root, bow, thigh, shin, hips, arm, elbow, **goal):
        k = "hero_pose_" + n
        pose(k, None, {**FLAT, "root": {"flexion": root}, "spine": {"flexion": bow}, "neck": {"flexion": 0}, "thigh": {"flexion": thigh, "abduction": -2, "rotation": -20}, "shin": {"flexion": shin, "rotation": 0}, "foot": {"dorsiflexion": -58, "inversion": 0}, "toes": {"extension": -32}, "upper_arm": {"flexion": arm, "abduction": 6}, "forearm": {"flexion": elbow}, "radius": {"supination": -130 if n in ("low", "q1") else -150}, "hand": {"flexion": 0 if n in ("low", "q1") else -40, "deviation": 0 if n in ("low", "q1") else 15}}, hold=SHINS)
        G[k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "spread": .02, "even": True, "palms": 12, "bones": 12, "floor": 1, "sink": 4, "limits": .5, "margin": .5, "within": {"root": 5, "thigh": 45, "shin": 40, "foot": 20}, "spots": {**HIPMID, "toetop_r": ["toes_r", [0, .008, .028]], "toetop_l": ["toes_l", [0, .008, .028]], **{f"lap_{x}": ["thigh_" + x, [m * .075, -.22, .055]] for x, m in (("r", -1), ("l", 1))}},
                "points": {**side("knee", .065, .002, 0), **side("instep", .225, None, None), **side("toetop", .235, 0, None), "hipmid": [0, *hips]}, **goal}
    LAP = {"meet": {f"flat_palm_{x}>lap_{x}": [0, 0, 0] for x in "rl"}, "bone": {**two("upper_arm", "forearm", .25, -1, .1), **two("hand", "middle_01", -.45, -.1, 1)}, "faces": PALMS, "margin": 3}
    hero("low", 2, 0, 2, 90, (None, -.035), 2, 8, bone=two("upper_arm", "hand", .14, -1, .05)); hero("q1", 14, 2, 38, 112, (.42, None), 20, 20, bone=two("upper_arm", "hand", .12, -1, .35)); hero("mid", 20, 3, 65, 132, (.30, None), 30, 30, bone=two("upper_arm", "hand", .0, -1, .55), faces={"palm_face": [.3, -1, -.2], "palm_face_l": [-.3, -1, -.2]}); hero("q3", 12, 2, 80, 148, (.20, None), 30, 40, **LAP); hero("top", 0, 0, 84, 156, (.184, None), 22, 40, **{**LAP, "margin": 1.5})
    n = "hero_pose_"; clip("hero_pose", [(0, n + "low"), (.5, n + "low"), (1.2, n + "q1", 1), (1.8, n + "mid", 1), (2.4, n + "q3", 1), (3.1, n + "top"), (5.3, n + "top")], 4.2)

    # ---- crow: squatting with the hands on the floor; the knees go onto the backs of the upper arms, the weight moves over the hands and the feet lift
    HANDS = {"flat_palm": fl}; SHELF = {f"shelf_{x}": ["upper_arm_" + x, [m * .03, -.19, -.045]] for x, m in (("r", -1), ("l", 1))} | {f"cap_{x}": ["shin_" + x, [-m * .02, -.05, .05]] for x, m in (("r", -1), ("l", 1))}
    def crow(n, root, bow, neck, arm, elbow, thigh, shin, foot, com, hold, toes=30, points={}, on=True, **goal):
        k = "crow_pose_" + n
        pose(k, None, {**{f: {"flexion": -14.5} for f in FLAT}, "root": {"flexion": root}, **curl(*bow), "neck": {"flexion": neck}, "scapula": {"protraction": 10}, "upper_arm": dict(zip(("flexion", "abduction", "rotation"), arm)), "forearm": {"flexion": elbow}, "radius": {"supination": -140}, "hand": {"flexion": -80}, "thigh": dict(zip(("flexion", "abduction", "rotation"), thigh)), "shin": {"flexion": shin}, "foot": {"dorsiflexion": foot}, "toes": {"extension": toes}}, hold=hold)
        G[k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"], "scapula": ["protraction"], "toes": ["extension"]}, "spread": .03, "even": True, "palms": 30, "bones": 20, "floor": 1, "sink": 4, "limits": .5, "margin": 2, "weigh": 2, "within": {"root": 15, "scapula": 10, "thigh": 25, "shin": 25, "foot": 20, "toes": 20, "forearm": 40}, "spots": {**HIPMID, **SHELF, **{f"{k}_{x}": [f"{j}_{x}", [0, 0, 0]] for x in "rl" for k, j in (("top", "upper_arm"), ("bend", "forearm"))}}, "faces": PALMS, "bone": two("hand", "middle_01", 0, -.2, 1),
                "points": {**side("flat_palm", .19, .003, 0), **points}, "com": [0, com], **({"meet": {f"cap_{x}>shelf_{x}": [0, 0, 0] for x in "rl"}} if on else {}), **goal}
    TOES = {**HANDS, "ball": fl}; BALLS = side("ball", .07, 0, -.19)
    crow("low", 40, (9, 9, 9, 8, 8), -10, (70, 10, -20), 15, (135, 28, 10), 130, 25, -.15, TOES, points=BALLS, on=False)
    crow("on", 65, (10, 10, 10, 9, 9), -14, (70, 12, -20), 50, (135, 28, 10), 125, 20, -.08, TOES, points={**BALLS, **side("top", .165, .47, None)})
    LEAN = {**side("bend", .205, .27, .005), **side("top", .165, .41, .20)}
    crow("shift", 92, (9, 9, 9, 8, 8), -18, (70, 12, -20), 60, (135, 28, 10), 125, 15, .04, TOES, points={**BALLS, **LEAN}, toes=45)
    P["crow_pose_leave"] = {**P["crow_pose_shift"], "hold": HANDS}; G["crow_pose_leave"] = {"same": "crow_pose_shift"}
    crow("peel", 92, (9, 9, 9, 8, 8), -18, (70, 12, -20), 60, (138, 28, 10), 132, 20, .06, HANDS, points={**side("ball", .07, .06, -.19), **LEAN}, toes=40)
    crow("lift", 92, (9, 9, 9, 8, 8), -18, (62, 14, -20), 70, (140, 28, 10), 130, 0, .07, HANDS, points={**side("ball", .05, None, None), **side("bend", .205, .27, .005), **side("top", .165, .39, .235)})
    crow("top", 98, (8, 8, 8, 8, 8), -20, (55, 14, -20), 88, (145, 28, 10), 135, -15, .05, HANDS, points={**side("ball", .05, None, None), **side("bend", .21, .27, 0), **side("top", .165, .36, .25)})
    n = "crow_pose_"; clip("crow_pose", [(0, n + "low"), (.5, n + "low"), (1.5, n + "on", 1), (2.2, n + "shift"), (2.4, n + "leave"), (2.7, n + "peel", 1), (3.2, n + "lift", 1), (3.9, n + "top"), (5.9, n + "top")], 4.9)
