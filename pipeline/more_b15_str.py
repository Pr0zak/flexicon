"""Stretches and mobility: legs up the wall, quadruped thoracic rotation, knees to chest, wall calf stretch, arm circles, side stretch, chin to chest, upper back stretch and ankle circles."""
from math import asin, atan2, cos, degrees, radians, sin


def add(L):
    P, G, PLACES, SETUPS = (L[k] for k in ("P", "G", "PLACES", "SETUPS"))
    pose, clip, bench = (L[k] for k in ("pose", "clip", "bench"))
    FEET, FLAT, ARMS, UP, IN, fl, LEGS, S, back, NOD, PALMS = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "IN", "fl", "LEGS", "S", "back", "NOD", "PALMS"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    DOWN = [0, -1, 0]; SOLE = [0, 1, -.0145]; PIN = {"pin": True}; ARM1 = {**ARMS, "hand": ["flexion", "deviation"]}; BLADE = {"scapula": ["protraction", "elevation"]}
    LEG = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    bent = lambda a, b, c: {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, a), (2, b), (3, c))}
    EASE, CUP = bent(4, 14, 8), bent(12, 20, 14)  # fingers at rest, and laid over the other hand
    arm = lambda x, u, e, t, h=0, **more: {f"upper_arm_{x}": u, f"forearm_{x}": {"flexion": e}, f"radius_{x}": {"supination": t}, f"hand_{x}": {"flexion": h}, **{f"{k}_{x}": v for k, v in more.items()}}
    both = lambda u, e, t, h=0, **more: {"upper_arm": u, "forearm": {"flexion": e}, "radius": {"supination": t}, "hand": {"flexion": h}, **more}
    BACKS = {"back_r": ["hand_r", [-.0064, -.045, .003]], "back_l": ["hand_l", [.0064, -.045, .003]], "knuckles_r": ["hand_r", [-.0135, -.076, .012]]}  # the back of each hand, opposite the palm
    def again(a, b, hold): P[a] = {**P[b], "hold": hold}; G[a] = {"same": b}

    # ======== standing: both feet stay
    HANGS = two("upper_arm", "hand", .16, -1, .04); SIDES = both({"flexion": 2, "abduction": 6}, 6, -85)
    def stand(k, draft, wide=.09, out=.10, com=(0, .07), hold=FEET, **goal):
        pose(k, None, S({**FLAT, **LEGS, **draft}), hold=hold)
        G[k] = {"free": {**ARM1, **LEG, "shin": ["flexion"], "root": ["flexion"], **goal.pop("free", {})}, "soles": 40, "bones": 40, "palms": 12, "spread": .04, **goal, "points": {**side("heel", wide, 0, 0), **side("ball", out, 0, .138), **goal.get("points", {})}, "com": list(com),
                "within": {"thigh": 30, "shin": 3, "forearm": 8, "root": 5, **goal.get("within", {})}, "faces": {"sole_r": UP, "sole_l": UP, **goal.get("faces", IN)}, "bone": {"spine_01>neck_01": UP, **goal.get("bone", HANGS)}}

    # ---- arm circles: straight arms out to the sides; the hands draw circles of about 30 cm, two forward and two backward
    n = "arm_circles_"; TEE = both({"abduction": 86}, 3, -150)
    def circle(k, a, r):
        y, z = r * cos(radians(a)), r * sin(radians(a)); stand(n + k, {**TEE, "upper_arm": {"abduction": 86 + 55 * y, "horizontal": 50 * z}}, .15, .175, bones=90, faces=PALMS, bone=two("upper_arm", "hand", 1, y, z), within={"forearm": 2})
        G[n + k]["free"]["upper_arm"] = ["abduction", "horizontal", "rotation"]
    circle("mid", 0, 0); [circle(f"c{i}", 45 * i, .25) for i in range(8)]; circle("in", 0, .14)
    STEP = .22; T0 = .9; fore = [(round(T0 + STEP * i, 2), f"{n}c{i % 8}", 1) for i in range(17)]; T1 = round(T0 + STEP * 17 + .45, 2); T2 = round(T1 + .6, 2)
    aft = [(round(T2 + STEP * i, 2), f"{n}c{-i % 8}", 1) for i in range(17)]; T3 = round(T2 + STEP * 17 + .45, 2)
    clip("arm_circles", [(0, n + "mid"), (.4, n + "mid"), *fore, (T1, n + "mid"), (T1 + .1, n + "mid"), *aft, (T3, n + "mid")], T0, loop=True)

    # ---- side stretch: the left hand goes to the hip, the right arm overhead; the trunk bends to the left over still hips
    n = "standing_lateral_stretch_"; CREST = {"crest": ["pelvis", [.141, .075, .03]]}; HIP = arm("l", {"flexion": -20, "abduction": 42, "rotation": -20}, 85, -90, -40); LEFT = {"meet": {"flat_palm_l>crest": [0, 0, 0]}, "spots": CREST}
    tilt = lambda u: {**{f"spine_0{i + 1}": {"side_bend": v * u} for i, v in enumerate((2.5, 7, 8.5, 8.5, 6.5))}, "neck": {"side_bend": 1.5 * u}}
    def lateral(k, u, right, line, palm, left=HIP, hand=True, **more):
        stand(n + k, {**tilt(u), **right, **left}, com=(.03 * u, .07), **(LEFT if hand else {}), faces={"palm_face": palm, "palm_face_l": [-1, -.2, 0] if hand else [-1, 0, 0]}, within={"forearm_l": 20, "forearm_r": 5}, bone={"spine_01>neck_01": [.36 * u, 1, 0], "upper_arm_r>hand_r": line, **({"upper_arm_l>forearm_l": [.72, -.62, -.30]} if hand else {"upper_arm_l>hand_l": [.16, -1, .04]})}, **more)
    lateral("low", 0, arm("r", {"flexion": 2, "abduction": 6}, 6, -85), [-.16, -1, .04], [1, 0, 0], arm("l", {"flexion": 2, "abduction": 6}, 6, -85), False)
    lateral("out", 0, arm("r", {"abduction": 86}, 5, -110), [-1, .05, .05], [0, -1, .2], arm("l", {"flexion": -8, "abduction": 24}, 45, -90, -20), False, free={}); G[n + "out"]["bone"].pop("upper_arm_l>hand_l"); G[n + "out"]["bone"]["upper_arm_l>forearm_l"] = [.5, -1, -.2]
    UPARM = arm("r", {"abduction": 168, "rotation": 20}, 4, -60, scapula={"elevation": 8})
    lateral("up", 0, UPARM, [-.06, 1, .02], [1, 0, 0]); lateral("half", .5, UPARM, [.22, 1, .02], [1, -.2, 0]); lateral("top", 1, UPARM, [.62, 1, .02], [.9, -.6, 0])
    clip("standing_lateral_stretch", [(0, n + "low"), (.3, n + "low"), (1.1, n + "out", 1), (1.9, n + "up"), (2.2, n + "up"), (3.0, n + "half", 1), (3.8, n + "top"), (6.0, n + "top")], 4.9)

    # ---- upper back: one hand over the other in front of the chest; the arms reach forward, the shoulder blades part, the upper back rounds and the head drops
    n = "upper_back_stretch_"; JOIN = {"flat_palm_l>knuckles_r": [0, 0, 0]}; AWAY = {"palm_face": [0, -.8, .8], "palm_face_l": [0, -.8, .8]}; CROSS = {"hand_r>middle_01_r": [.8, .5, .5], "hand_l>middle_01_l": [-.8, .5, .5]}
    stand(n + "low", {**SIDES, **EASE})
    stand(n + "front", {**both({"flexion": 50, "abduction": 20, "rotation": -40}, 80, -150, -50), **CUP}, spots=BACKS, meet=JOIN, points={"flat_palm_r": [0, 1.08, .36]}, faces={"palm_face": [0, -1, .25], "palm_face_l": [0, -1, .25]}, limits=1, margin=2, within={"forearm": 40, "hand": 50}, bone={**two("upper_arm", "forearm", .75, -.35, .8), **CROSS})
    def reach(k, pro, bow, nod, far, lean):
        stand(n + k, {**both({"flexion": 88, "abduction": 0, "rotation": -50}, 12, -165, -70, scapula={"protraction": pro}), **CUP, "spine_01": {"flexion": 1}, "spine_02": {"flexion": 2}, "spine_03": {"flexion": bow * .5}, "spine_04": {"flexion": bow}, "spine_05": {"flexion": bow}, **NOD(nod)}, free={"scapula": ["protraction"]}, spots=BACKS, meet=JOIN, limits=1, margin=2, points={"flat_palm_r": [0, 1.27, far]}, faces=AWAY,
              within={"forearm": 22, "hand": 40, "scapula": 4}, bone={"spine_01>neck_01": [0, 1, lean], **two("upper_arm", "forearm", .05, -.02, 1), **CROSS})
    reach("near", 6, 2, 2, .58, .03); reach("top", 22, 11, 14, None, .12)
    clip("upper_back_stretch", [(0, n + "low"), (.3, n + "low"), (1.2, n + "front"), (2.1, n + "near", 1), (3.1, n + "top"), (5.4, n + "top")], 4.3)

    # ---- calf stretch at a wall: the left foot behind, both palms on the wall; the right knee bends, hips and chest come nearer, the left knee stays straight and its heel down
    n = "calf_stretch_hands_against_wall_"; WALL = 1.0
    SETUPS["b15_wall"] = {"props": [{"id": "wall", "kind": "box", "at": [0, .95, WALL + .016], "size": [1.10, 1.90, .06], "finish": "wood", "edge": .005}]}
    def calf(k, lean, legs, hips, elbow, u):
        a, b, c, d, e = legs
        pose(n + k, None, {**FLAT, "root": {"flexion": lean}, "spine": {"flexion": 0}, "neck": {"flexion": -2}, "thigh_l": {"flexion": a, "abduction": 1}, "shin_l": {"flexion": 2}, "foot_l": {"dorsiflexion": b}, "thigh_r": {"flexion": c, "abduction": 1}, "shin_r": {"flexion": d}, "foot_r": {"dorsiflexion": e}, **both({"flexion": 90 - elbow * .4, "abduction": 4, "rotation": -10}, elbow, -150, -75)}, setup="b15_wall", hold=FEET, reach=[])
        G[n + k] = {"free": {**ARM1, **LEG, "root": ["flexion"], "scapula": ["protraction"]}, "within": {"root": 2, "shin_l": 2, "scapula": 10, "forearm": 35, "hand": 40, "thigh": 25, "foot": 30}, "soles": 80, "bones": 30, "palms": 60, "spread": .03, "limits": 3, "margin": 3, "spots": {"hipmid": ["pelvis", [0, 0, 0]]}, "points": {"heel_l": [.09, 0, 0], "ball_l": [.10, 0, .138], "heel_r": [-.09, 0, .46], "ball_r": [-.10, 0, .598], **side("flat_palm", .19, 1.26, WALL - .004 + (.007 if k == "top" else 0)), "hipmid": hips},
                    "faces": {"sole_r": SOLE, "sole_l": SOLE, "palm_face": [0, 0, 1], "palm_face_l": [0, 0, 1]}, "bone": {**two("hand", "middle_01", .0, 1, .05), **two("upper_arm", "forearm", *u)}}
    calf("low", 14, (-5, 17, 40, 22, -4), [0, None, .28], 10, (.12, -.15, 1)); calf("half", 16, (-7, 21, 52, 40, 4), [0, None, .31], 35, (.22, -.4, 1)); calf("top", 19, (-8, 26, 66, 58, 10), [0, None, .352], 50, (.30, -.7, 1))
    clip("calf_stretch_hands_against_wall", [(0, n + "low"), (.4, n + "low"), (1.5, n + "half", 1), (2.6, n + "top"), (5.0, n + "top")], 3.8, setup="b15_wall")

    # ======== ankle circles: sitting tall on a bench, the right leg held out straight; only the foot moves, two circles each way
    n = "ankle_circles_"; bench("b15_seat", .09, .42, .42, .36, -.02); SAT = {"b15_hip": PIN}; BENCHED = {"hipc": ["pelvis", [0, -.0435, .0419]]}
    LAP = {"lap_r": ["thigh_r", [-.01, -.25, .085]], "lap_l": ["thigh_l", [.01, -.25, .085]]}
    def ankle(k, lift, knee, dorsi, inv, down=False, up=0):
        pose(n + k, None, S({**FLAT, **CUP, "root": {"flexion": 2}, "thigh": {"flexion": 86, "abduction": 4, "rotation": 4}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}, "thigh_r": {"flexion": lift, "abduction": 4, "rotation": 4}, "shin_r": {"flexion": knee}, "foot_r": {"dorsiflexion": dorsi, "inversion": inv}, **both({"flexion": 22, "abduction": 6, "rotation": -20}, 50, -140, -10)}), setup="b15_seat", hold={"seat": {"prop": "pad"}} if k == "low" else SAT, reach=[])
        G[n + k] = {"free": {**ARM1, **(LEG if down else one(LEG, "l"))}, "spread": .03, "palms": 12, "bones": 12, "soles": 60, "within": {"forearm": 30, "hand": 30, "thigh": 22, "shin": 22, "foot": 22}, "spots": {**LAP, **BENCHED}, "points": {"hipc": [0, .526, .05], **({"heel_r": [-.13, up, .46], "ball_r": [-.145, up, .596]} if down else {}), "heel_l": [.13, 0, .46], "ball_l": [.145, 0, .596]}, "meet": {"flat_palm_r>lap_r": [0, 0, 0], "flat_palm_l>lap_l": [0, 0, 0]}, "faces": {**PALMS, "sole_l": SOLE, **({"sole_r": SOLE} if down else {})}, "bone": {**two("upper_arm", "forearm", .25, -1, .3), **two("hand", "middle_01", -.05, -.1, 1)}}
    ankle("low", 86, 86, 2, 0, True); ankle("peel", 96, 88, -2, 0, True, .07); ankle("lift", 92, 40, -8, 2); ankle("mid", 92, 6, -12, 4)
    for i in range(8): ankle(f"c{i}", 92, 6, round(-13 + 27 * cos(radians(45 * i)), 1), round(4 - 21 * sin(radians(45 * i)), 1))
    again(n + "go", n + "low", SAT)
    STEP = .36; T0 = 2.0; one_way = [(round(T0 + STEP * i, 2), f"{n}c{i % 8}", 1) for i in range(17)]; T1 = round(T0 + STEP * 17, 2); T2 = round(T1 + .5, 2)
    other = [(round(T2 + STEP * i, 2), f"{n}c{-i % 8}", 1) for i in range(17)]; T3 = round(T2 + STEP * 17, 2)
    clip("ankle_circles", [(0, n + "low"), (.3, n + "go"), (.7, n + "peel"), (1.1, n + "lift", 1), (1.7, n + "mid"), *one_way, (T1, n + "mid", 1), *other, (T3, n + "mid"), (T3 + .6, n + "lift", 1), (T3 + 1.0, n + "peel"), (T3 + 1.6, n + "go")], T0, loop=True, setup="b15_seat")

    # ======== sitting on the floor
    PLACES["b15_hip"] = {"joint": "pelvis", "at": [-.0873, -.0435, .0419]}; SITS = {"b15_hip": PIN}; HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}

    # ---- chin to chest: cross-legged, both hands behind the head, the elbows ahead; the chin goes to the chest, the trunk stays upright
    n = "chin_to_chest_stretch_"
    def chin(k, nod, u):
        t = radians(3 + 3 * nod); h = radians(3 + 3 * nod); spot = {f"skull_{x}": ["head", [m * .05, .065, -.078]] for x, m in (("r", -1), ("l", 1))}
        pose(n + k, None, {**bent(8, 14, 10), "shin_r": {"flexion": 125, "rotation": -26.5}, "shin_l": {"flexion": 145.2, "rotation": -28.5}, "foot": {"dorsiflexion": 25.8, "inversion": 34}, "root": {"flexion": 3}, **back(2), **NOD(nod), "thigh_r": {"flexion": 122.9, "abduction": 19.6, "rotation": 59.8}, "thigh_l": {"flexion": 124.3, "abduction": 30.4, "rotation": 59.8}, **both({"flexion": 110, "abduction": 20, "rotation": 30}, 130, -60, 0)}, hold={"seat": fl} if k == "low" else SITS)
        G[n + k] = {"free": {**ARM1, **BLADE}, "spread": .03, "bones": 15, "palms": 14, "limits": 1.5, "margin": 2, "spots": {**HIPS, **BACKS, **spot, **{f"ankle_{x}": [f"foot_{x}", [0, 0, 0]] for x in "rl"}}, "within": {"hand": 40, "foot": 20, "thigh": 16, "shin": 14, "forearm": 25, "scapula": 15}, "faces": {"palm_face": [.4, -sin(h), cos(h)], "palm_face_l": [-.4, -sin(h), cos(h)]},
                    "meet": {"flat_palm_r>skull_r": [0, 0, 0], "flat_palm_l>skull_l": [0, 0, 0]}, "bone": {**two("upper_arm", "forearm", *u), "hand_r>middle_01_r": [.6, cos(h), sin(h)], "hand_l>middle_01_l": [-.6, cos(h), sin(h)]},
                    "points": side("hip", None, .079, 0)}
    chin("low", 3, (.34, .38, 1)); chin("mid", 9, (.32, .2, 1)); chin("top", 17, (.30, -.05, 1)); again(n + "go", n + "low", SITS)
    clip("chin_to_chest_stretch", [(0, n + "low"), (.5, n + "go"), (1.5, n + "mid", 1), (2.5, n + "top"), (4.9, n + "top")], 3.7, nopin=True)

    def toward(yaw, pitch):
        """Angles of the root for a figure that is first tipped by `pitch` (-90: on its back) and then turned by `yaw` about the upright (- to its right)."""
        a, b = radians(yaw), radians(pitch); m = [[cos(a), sin(a) * sin(b), sin(a) * cos(b)], [0, cos(b), -sin(b)], [-sin(a), cos(a) * sin(b), cos(a) * cos(b)]]
        return {"flexion": degrees(atan2(m[2][1], m[1][1])), "side_bend": degrees(asin(m[0][1])), "rotation": degrees(atan2(m[0][2], m[0][0]))}

    # ======== on the back: a place on the upper back stays where it is
    PLACES["b15_nape"] = {"joint": "spine_05", "at": [0, .08, -.09], "facing": [0, 0, -1]}; PLACES["b15_back"] = {"region": ["pelvis", *(f"spine_0{i}" for i in range(1, 6))]}; LIES = {"b15_back": fl}; STAY = {**LIES, "b15_nape": PIN}
    FLOOR = {**HIPS, "nape": ["spine_05", [0, .08, -.09]], **{f"elbow_{x}": [f"forearm_{x}", [0, 0, 0]] for x in "rl"}}; ONBACK = {**side("hip", None, .105, 0), "nape": [0, -.016, None]}; SUPINE = {"root": {"flexion": -89.5}, "neck": {"flexion": 4}}
    BESIDE = both({"flexion": -4, "abduction": 14}, 4, -165); LIDDOWN = {**side("flat_palm", .27, .010, None), **side("fingertip", None, .012, None), **side("elbow", None, .060, None)}
    FOOT = lambda x: {f"heel_{x}": [-.09 if x == "r" else .09, 0, .36], f"ball_{x}": [-.10 if x == "r" else .10, 0, .498]}
    def lying(k, draft, arms=BESIDE, free=None, hold=STAY, rest=False, **goal):  # rest: the arms lie on the floor beside the trunk
        pose(k, None, S({**(FLAT if rest else EASE), **SUPINE, **arms, **draft}), hold=hold)
        G[k] = {"free": {**ARM1, **LEG, **({} if rest else {"scapula": ["protraction", "elevation"]}), **(free or {})}, "spread": .03, "palms": 12, "bones": 20, "soles": 50, "limits": .6, **goal, "spots": {**FLOOR, **goal.get("spots", {})}, "within": {"thigh": 12, "shin": 12, "foot": 16, "forearm": 24, "scapula": 12, "hand": 30, **goal.get("within", {})},
                "points": {**ONBACK, **(LIDDOWN if rest else {}), **goal.get("points", {})}, "faces": {**(PALMS if rest else {}), **goal.get("faces", {})}}
    CROOK = {"thigh": {"flexion": 50, "abduction": 2}, "shin": {"flexion": 108}, "foot": {"dorsiflexion": -26}}; SOLES = {"sole_r": UP, "sole_l": UP}
    FRONT = {f"front_{x}": [f"shin_{x}", [m * .012, -.075, .051]] for x, m in (("r", -1), ("l", 1))}

    # ---- both knees to the chest: a hand on each shin just below the knee
    n = "hug_knees_to_chest_"; lying(n + "low", CROOK, hold=LIES, rest=True, points={**FOOT("r"), **FOOT("l")}, faces=SOLES, within={"thigh": 25, "shin": 25, "foot": 30})
    lying(n + "peel", {"thigh": {"flexion": 62, "abduction": 2}, "shin": {"flexion": 112}, "foot": {"dorsiflexion": -22}}, rest=True, points={**side("heel", .09, .09, .36), **side("ball", .10, .075, None)}); again(n + "go", n + "low", {**STAY, **{k: PIN for k in ("heel_r", "heel_l", "ball_r", "ball_l")}}); again(n + "off", n + "low", STAY)
    lying(n + "up", {"thigh": {"flexion": 92, "abduction": 3}, "shin": {"flexion": 112}, "foot": {"dorsiflexion": -14}}, both({"flexion": 30, "abduction": 24}, 60, -120), bone={**two("upper_arm", "forearm", .75, .4, 1), **two("forearm", "hand", .2, 1, .5)}, faces={"palm_face": [1, -.5, 0], "palm_face_l": [-1, -.5, 0]}, within={"thigh": 3, "shin": 3})
    def hug(k, t, kn, ua): lying(n + k, {"thigh": {"flexion": t, "abduction": 4}, "shin": {"flexion": kn}, "foot": {"dorsiflexion": -12}, **CUP}, both({"flexion": 70, "abduction": 10, "rotation": -30}, 30, -140, scapula={"protraction": 11}), spots=FRONT, meet={"flat_palm_r>front_r": [0, 0, 0], "flat_palm_l>front_l": [0, 0, 0]}, faces={"palm_face": [.25, -1, 0], "palm_face_l": [-.25, -1, 0]}, bone={**two("upper_arm", "forearm", *ua), **two("hand", "middle_01", -.45, .1, 1)}, within={"thigh": 3, "shin": 4, "forearm": 40})
    lying(n + "over", {"thigh": {"flexion": 108, "abduction": 4}, "shin": {"flexion": 122}, "foot": {"dorsiflexion": -12}, **CUP}, both({"flexion": 70, "abduction": 20, "rotation": -30}, 40, -130, scapula={"protraction": 10}), spots=FRONT, meet={"flat_palm_r>front_r": [-.05, .09, .02], "flat_palm_l>front_l": [.05, .09, .02]}, faces={"palm_face": [.6, -1, 0], "palm_face_l": [-.6, -1, 0]}, bone={**two("upper_arm", "forearm", .6, .7, 1), **two("hand", "middle_01", -.2, .2, 1)}, within={"thigh": 3, "shin": 4, "forearm": 40})
    hug("grab", 112, 124, (.35, .7, 1)); hug("pull", 121, 128, (.55, .6, .9)); hug("top", 130, 132, (.75, .45, .8))
    clip("hug_knees_to_chest", [(0, n + "low"), (.25, n + "go"), (.35, n + "off"), (.7, n + "peel"), (1.4, n + "up", 1), (2.0, n + "over", 1), (2.5, n + "grab"), (2.95, n + "pull", 1), (3.4, n + "top"), (5.6, n + "top")], 4.5, nopin=True)

    # ---- one knee to the chest: the left leg lies straight, both hands take the right thigh from behind, just above the knee
    n = "one_knee_to_chest_"; LAID = {"thigh_l": {"flexion": 1, "abduction": 3}, "shin_l": {"flexion": 3}, "foot_l": {"dorsiflexion": -15}}; LEGDOWN = {"heel_l": [.10, .008, None]}; RIGHT = {"thigh_r": CROOK["thigh"], "shin_r": CROOK["shin"], "foot_r": CROOK["foot"]}
    one_up = lambda t, kn, f: {**LAID, "thigh_r": {"flexion": t, "abduction": 2}, "shin_r": {"flexion": kn}, "foot_r": {"dorsiflexion": f}}
    HOLD = {"hold_r": ["thigh_r", [-.064, -.255, -.033]], "hold_l": ["thigh_r", [.073, -.255, -.033]]}; KEEPS = {**STAY, "heel_l": fl}
    lying(n + "low", {**LAID, **RIGHT}, hold={**LIES, "heel_l": fl}, rest=True, points={**FOOT("r"), **LEGDOWN}, faces={"sole_r": UP}, within={"thigh": 25, "shin_r": 25, "foot": 30}); again(n + "go", n + "low", {**KEEPS, "heel_r": PIN, "ball_r": PIN}); again(n + "off", n + "low", KEEPS)
    lying(n + "peel", one_up(62, 112, -22), hold=KEEPS, rest=True, points={"heel_r": [-.09, .09, .36], "ball_r": [-.10, .075, None], **LEGDOWN})
    lying(n + "up", one_up(92, 105, -14), both({"flexion": 24, "abduction": 20}, 45, -110), hold=KEEPS, points=LEGDOWN, bone={"upper_arm_r>forearm_r": [-.38, .25, 1], "upper_arm_l>forearm_l": [.35, .25, 1], "forearm_r>hand_r": [-.1, .6, 1], "forearm_l>hand_l": [-.1, .6, 1]}, faces={"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, within={"thigh": 3, "shin": 3})
    def draw(k, t, kn, a, b): lying(n + k, {**one_up(t, kn, -10), **bent(22, 36, 24)}, both({"flexion": 42, "abduction": 10}, 30, -100, scapula={"protraction": 14}), hold=KEEPS, spots=HOLD, meet={"flat_palm_r>hold_r": [0, 0, 0], "flat_palm_l>hold_l": [0, 0, 0]}, points=LEGDOWN, faces={"palm_face": [1, .1, -.3], "palm_face_l": [-1, .1, -.3]}, bone={"upper_arm_r>forearm_r": a, "upper_arm_l>forearm_l": b}, within={"thigh_r": 3, "shin_r": 4, "forearm": 40})
    draw("over", 100, 108, [-.4, .4, 1], [.2, .4, 1]); G[n + "over"]["meet"] = {"flat_palm_r>hold_r": [-.07, -.02, .03], "flat_palm_l>hold_l": [.07, -.02, .03]}
    draw("grab", 108, 108, [-.3, .5, 1], [.1, .5, 1]); draw("pull", 118, 109, [-.5, .4, 1], [.3, .4, 1]); draw("top", 128, 110, [-.75, .25, .9], [.55, .3, .9])
    clip("one_knee_to_chest", [(0, n + "low"), (.25, n + "go"), (.35, n + "off"), (.7, n + "peel"), (1.4, n + "up", 1), (2.0, n + "over", 1), (2.5, n + "grab"), (2.95, n + "pull", 1), (3.4, n + "top"), (5.6, n + "top")], 4.5, nopin=True)

    # ---- legs up the wall: sitting along the wall, the left side next to it; the trunk goes back while the legs rise, then the body turns on the seat until the legs lie against the wall
    n = "legs_up_the_wall_"; WALL = .27; TURNS = {"b15_mid": PIN}; PLACES["b15_mid"] = {"joint": "pelvis", "at": [0, -.0435, .0124]}  # a place that is as high above the floor sitting as lying
    SETUPS["b15_wall_low"] = {"props": [{"id": "wall", "kind": "box", "at": [0, .60, WALL + .03], "size": [1.60, 1.20, .06], "finish": "wood", "edge": .005}]}
    def swing(k, yaw, pitch, bow, nod, rise, knee, arms, hold=TURNS, foot=-10, **goal):  # rise: how steep the thighs are; `knee`: how far the knees are bent
        h = radians(yaw); height = .0915 + .0295 * sin(radians(-pitch)); way = lambda e: [sin(h) * cos(radians(e)), sin(radians(e)), cos(h) * cos(radians(e))]; turned = lambda x, y, z: [x * cos(h) + z * sin(h), y, z * cos(h) - x * sin(h)]
        pose(n + k, None, {**EASE, "root": toward(yaw, pitch), **back(bow), **NOD(nod), "thigh": {"flexion": rise + 90 + pitch, "abduction": 0}, "shin": {"flexion": knee}, "foot": {"dorsiflexion": foot}, **arms}, setup="b15_wall_low", hold=hold, reach=[])
        bone = {f"{a}_{x}>{b}_{x}": turned((-1 if x == "r" else 1) * d[0], *d[1:]) for a, b, d in goal.pop("lines", ()) for x in "rl"}; faces = {f: turned(*v) for f, v in goal.pop("palm", {}).items()}
        G[n + k] = {"free": {**ARM1, **LEG, "shin": ["flexion"]}, "spread": .03, "palms": 12, "bones": 30, "soles": 50, "limits": .5, "within": {"thigh": 20, "shin": 22, "foot": 22, "forearm": 50, "hand": 40}, "spots": {**FLOOR, **FRONT}, "points": {"hip_r": [-.0873 * cos(h), height, .0873 * sin(h)], "hip_l": [.0873 * cos(h), height, -.0873 * sin(h)], **goal.pop("points", {})}, "faces": {**faces, **goal.pop("faces", {})},
                    "bone": {**({} if k == "low" else {f"thigh_{x}>shin_{x}": way(rise) for x in "rl"} | {f"shin_{x}>foot_{x}": way(rise - knee) for x in "rl"}), **bone}, **goal}
    KNEES = both({"flexion": 50, "abduction": 4}, 40, -110); INWARD = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}; TUCKED = both({"flexion": 20, "abduction": 4}, 50, -85)
    swing("low", -90, -12, 8, 3, 56, 118, KNEES, hold={"seat": fl, "heel": fl, "ball": fl}, foot=-20, meet={"flat_palm_r>front_r": [0, 0, 0], "flat_palm_l>front_l": [0, 0, 0]}, palm={"palm_face": [.35, -.2, -1], "palm_face_l": [-.35, -.2, -1]}, faces=SOLES, points={"heel_r": [-.43, 0, -.085], "heel_l": [-.43, 0, .085], "ball_r": [-.567, 0, -.097], "ball_l": [-.567, 0, .097]})
    again(n + "go", n + "low", TURNS)
    swing("off", -90, -14, 9, 3, 62, 114, TUCKED, foot=-20, lines=[("upper_arm", "forearm", (.16, -1, .5)), ("forearm", "hand", (.10, .55, 1))], palm=INWARD)
    swing("lean", -89, -34, 18, 6, 70, 100, TUCKED, lines=[("upper_arm", "forearm", (.06, -1, .25)), ("forearm", "hand", (.0, -.1, 1))], palm=INWARD)
    swing("roll", -82, -62, 22, 8, 82, 38, TUCKED, lines=[("upper_arm", "forearm", (.06, -.75, .6)), ("forearm", "hand", (.0, -.3, 1))], palm=INWARD)
    swing("rise", -76, -78, 14, 6, 87, 16, TUCKED, lines=[("upper_arm", "forearm", (.06, -.4, .9)), ("forearm", "hand", (.0, -.1, 1))], palm=INWARD)
    swing("turn", -50, -90, 2, 4, 87, 8, both({"flexion": 0, "abduction": 6}, 14, -85), lines=[("upper_arm", "hand", (.0, -.06, 1))], palm=INWARD)
    swing("near", -14, -90, 0, 4, 80, 5, both({"flexion": -2, "abduction": 24}, 8, -60), hold=TURNS, lines=[("upper_arm", "hand", (.38, -.08, 1))], palm={"palm_face": [1, .3, 0], "palm_face_l": [-1, .3, 0]})
    swing("top", 0, -90, 0, 4, 77, 3, both({"flexion": -4, "abduction": 34}, 6, -10), hold=TURNS, foot=-4, lines=[("upper_arm", "hand", (.65, -.10, 1))], palm={"palm_face": [0, 1, 0], "palm_face_l": [0, 1, 0]}, points=side("hand_back", None, .020, None))
    clip("legs_up_the_wall", [(0, n + "low"), (.4, n + "go"), (.8, n + "off"), (1.2, n + "lean", 1), (1.8, n + "roll", 1), (2.3, n + "rise", 1), (2.9, n + "turn", 1), (3.7, n + "near", 1), (4.3, n + "top"), (6.8, n + "top")], 5.6, setup="b15_wall_low", nopin=True)

    # ======== hands and knees: the right hand behind the head; the upper back turns until the elbow points to the left arm, then to the ceiling
    n = "quadruped_thoracic_rotation_"; TOP = {f"toetop_{x}": [f"toes_{x}", [0, .008, .028]] for x in "rl"}; PLACES.update({f"b15_toetop_{x}": {"joint": f"toes_{x}", "at": [0, .008, .028]} for x in "rl"})
    FOURS = {"flat_palm_l": PIN, "knee": PIN, "b15_toetop_r": PIN, "b15_toetop_l": PIN}
    def quad(k, turn, elbow, hand, palm, look, hold=FOURS, shrug=0):
        pose(n + k, None, S({**FLAT, **one(bent(6, 12, 8), "r"), "root": {"flexion": 88}, **back(2, turn), **NOD(-3, look), "head": {"flexion": -3, "rotation": look * 1.6}, "thigh": {"flexion": 88}, "shin": {"flexion": 92}, "foot": {"dorsiflexion": -58}, "toes": {"extension": -28}, **arm("l", {"flexion": 86, "abduction": 4, "rotation": -31}, 2, -135, -88), **arm("r", {"flexion": 50, "abduction": 92, "rotation": 50}, 125, -60), "scapula_r": {"protraction": shrug}}), hold=hold)
        G[n + k] = {"free": {**ARM1, **LEG, "shin": ["flexion"], "toes": ["extension"], "root": ["flexion", "side_bend", "rotation"], "scapula": ["protraction", "elevation"], "spine": ["flexion", "side_bend"], "neck": ["side_bend"]}, "spread": .03, "bones": 16, "palms": 12, "limits": .8, "margin": 2, "spots": {**TOP, "hipmid": ["pelvis", [0, 0, 0]], "behind": ["head", [-.05, .11, -.106]], **{f"ankle_{x}": [f"foot_{x}", [0, 0, 0]] for x in "rl"}}, "within": {"root": 3, "thigh": 16, "shin": 14, "foot": 20, "toes": 20, "forearm_l": 24, "forearm_r": 24, "scapula": 16, "hand_r": 50, "neck_01": 4, "neck_02": 4, **{f"spine_0{i}": 4 for i in range(1, 6)}},
                    "points": {**side("knee", .075, .002, 0), **side("toetop", .08, .002, None), **side("ankle", .08, None, None), "flat_palm_l": [.16, .007, .46], "hipmid": [.012, None, None]}, "meet": {"flat_palm_r>behind": [0, 0, 0]}, "faces": {"palm_face_l": DOWN, "palm_face": palm},
                    "bone": {"upper_arm_r>forearm_r": elbow, "hand_l>middle_01_l": [.09, .06, 1], "spine_01>spine_05": [0, .03, 1]}}
    quad("mid", 0, [-1, -.35, .45], [.8, .1, .55], [.15, -1, .1], 0, hold={"flat_palm_l": fl, "knee": fl}); again(n + "go", n + "mid", FOURS)
    quad("out", 8, [-.75, -.9, .45], [.8, -.1, .5], [.4, -1, .1], 5, shrug=8); quad("low", 13, [-.25, -1, .45], [.6, -.5, .5], [.7, -.8, .1], 10, shrug=16)
    quad("half", -11, [-1, .15, .4], [.7, .4, .5], [-.3, -1, .1], -7); quad("top", -21, [-.55, 1, .25], [.35, .8, .45], [-.8, -.6, .1], -15, shrug=-14)
    clip("quadruped_thoracic_rotation", [(0, n + "mid"), (.3, n + "go"), (.9, n + "out", 1), (1.5, n + "low"), (1.8, n + "low"), (2.4, n + "out", 1), (2.9, n + "go", 1), (3.4, n + "half", 1), (4.2, n + "top"), (5.0, n + "top"), (5.8, n + "half", 1), (6.5, n + "go")], 4.6, loop=True, nopin=True)
