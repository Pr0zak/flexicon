"""Mobility: world's greatest stretch, runner's stretch, all-fours quad stretch, 90/90 hip switches, open book and wheel."""
from math import cos, radians, sin


def add(L):
    P, G, PLACES = (L[k] for k in ("P", "G", "PLACES"))
    pose, clip = L["pose"], L["clip"]
    FLAT, ARMS, UP, fl, back, NOD, PALMS, S = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "back", "NOD", "PALMS", "S"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    trunk = lambda d: {f"spine_0{i}": d for i in range(1, 6)}
    ahead = lambda deg, *xs: {f"hand_{x}>middle_01_{x}": [(-1 if x == "r" else 1) * sin(radians(deg)), .06, cos(radians(deg))] for x in xs or "rl"}  # the fingers of a planted hand keep their direction: without it the hand turns on the floor
    PIN = {"pin": True}; DOWN = [0, -1, 0]; SOLE = [0, 1, -.0145]
    ARM1 = {**ARMS, "hand": ["flexion", "deviation"]}; LEG = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    TURN = {"root": ["flexion", "side_bend", "rotation"]}; MID = {"hipmid": ["pelvis", [0, 0, 0]], **{f"ankle_{x}": [f"foot_{x}", [0, 0, 0]] for x in "rl"}}
    PLACES.update({f"over_foot_{x}": {"joint": f"foot_{x}", "at": [0, .40, 0]} for x in "rl"})  # as in the lunges: keeps a figure on one flat foot from rolling
    EASE = {f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 0), (2, 12), (3, 8))}
    def again(a, b, hold): P[a] = {**P[b], "hold": hold}; G[a] = {"same": b}
    PLANT = {"upper_arm": {"flexion": 80, "abduction": 4, "rotation": -32}, "forearm": {"flexion": 4}, "radius": {"supination": -135}, "hand": {"flexion": -80}}

    # ---- world's greatest stretch: a long lunge, the right foot outside the right hand; the left hand stays down, the right arm goes up to the ceiling and the chest turns after it
    ON = {"heel_r": PIN, "ball_r": PIN, "ball_l": PIN, "flat_palm_l": PIN}
    def wgs(n, root, roll, bow, turn, look, arm, hips, hold=ON, **goal):
        k = "worlds_greatest_stretch_" + n; u, e, t, h = arm
        pose(k, None, S({**FLAT, **PLANT, "root": {"flexion": root, "rotation": roll}, **back(bow, turn), **NOD(-4, look), "head": {"flexion": -4, "rotation": look * 2}, "thigh_r": {"flexion": 132, "abduction": 24, "rotation": 10}, "shin_r": {"flexion": 88}, "foot_r": {"dorsiflexion": 2},
             "thigh_l": {"flexion": 0, "abduction": 2}, "shin_l": {"flexion": 5}, "foot_l": {"dorsiflexion": 12}, "toes_l": {"extension": 60}, **{f"upper_arm_r": u, "forearm_r": {"flexion": e}, "radius_r": {"supination": t}, "hand_r": {"flexion": h}}}), hold=hold)
        G[k] = {"free": {**ARM1, **LEG, "shin_l": ["flexion"], "toes_l": ["extension"], "root": ["flexion", "rotation"]}, "spread": .03, "soles": 60, "bones": 40, "palms": 20, "spots": MID, "within": {"root": 12, "thigh": 30, "shin_r": 25, "shin_l": 5, "foot": 30, "toes_l": 20, "forearm": 4, **({"upper_arm_l": 20} if n == "low" else {})}, "limits": .5, "margin": 1,
                "points": {"heel_r": [-.23, .004, 0], "ball_r": [-.265, .003, None], "knee_r": [-.27, None, None], "ball_l": [.10, .002, -1.035], "ankle_l": [.10, None, None], "flat_palm_l": [.11, .006, .13], "hipmid": hips, **goal.pop("points", {})}, "floor": .5, "faces": {"sole_r": SOLE, "toes_l": UP, "palm_face_l": DOWN, **goal.pop("faces", {})}, "bone": {**ahead(5, "l"), **goal.pop("bone", {})}, **goal}
    R0 = ({"flexion": 80, "abduction": 4, "rotation": -32}, 4, -135, -80); HIP = [-.03, .52, None]; W = "worlds_greatest_stretch_"
    wgs("low", 52, 0, 42, 0, 0, R0, [-.03, .53, None], {"heel_r": fl, "ball_l": fl, "flat_palm_l": fl}, points={"flat_palm_r": [-.13, .006, .13]}, faces={"palm_face": DOWN}, bone=ahead(5, "r"))
    again(W + "go", W + "low", ON)
    wgs("off", 52, -3, 40, -4, -1, ({"flexion": 80, "abduction": 4, "rotation": -32}, 30, -135, -70), [-.03, .53, None], points={"flat_palm_r": [-.13, .13, .13]}, bone=ahead(5, "r"), within={"root": 12, "thigh": 30, "shin_r": 25, "shin_l": 5, "foot": 30, "toes_l": 20, "forearm_l": 4})
    wgs("lift", 53, -6, 36, -10, -3, ({"flexion": 70, "abduction": 20}, 30, -100, -10), HIP, bone={"upper_arm_r>forearm_r": [-.5, -1, .2], "forearm_r>hand_r": [-.5, -.5, .6]})
    wgs("mid", 54, -14, 30, -24, -11, ({"flexion": 40, "abduction": 80}, 12, -90, 0), HIP, bone={"upper_arm_r>hand_r": [-1, .15, .25]})
    wgs("top", 56, -24, 24, -37, -20, ({"flexion": 10, "abduction": 90}, 4, -90, 0), HIP, bone={"upper_arm_r>hand_r": [-.05, 1, 0]}, faces={"palm_face": [-1, 0, .3]})
    clip("worlds_greatest_stretch", [(0, W + "low"), (.5, W + "go"), (.9, W + "off", 1), (1.4, W + "lift", 1), (2.1, W + "mid", 1), (3.0, W + "top"), (5.0, W + "top"), (5.9, W + "mid", 1), (6.6, W + "lift", 1), (7.1, W + "off", 1), (7.5, W + "go")], 4, loop=True, nopin=True)

    # ---- runner's stretch: a low lunge with the hands on both sides of the right foot; the hips go up and back until the right leg is nearly straight, its toes come up
    HANDS = {"flat_palm_r": PIN, "flat_palm_l": PIN}; ON = {"heel_r": PIN, "ball_l": PIN, **HANDS}
    def runner(n, root, bow, nod, right, left, arm, hips, toe=None, hold=ON, knee=-.27, **goal):
        k = "runners_stretch_" + n; a, b, c = right; d, e, f, t = left
        pose(k, None, {**FLAT, **PLANT, "upper_arm": {"flexion": arm, "abduction": 4, "rotation": -32}, "root": {"flexion": root}, **back(bow), **NOD(nod), "thigh_r": {"flexion": a, "abduction": 24 if b > 50 else 12 if b > 30 else 6}, "shin_r": {"flexion": b}, "foot_r": {"dorsiflexion": c}, "thigh_l": {"flexion": d, "abduction": 2}, "shin_l": {"flexion": e}, "foot_l": {"dorsiflexion": f}, "toes_l": {"extension": t}}, hold=hold)
        G[k] = {"free": {**ARM1, **LEG, "shin_l": ["flexion"], "toes_l": ["extension"], "root": ["flexion"], "scapula": ["upward"]}, "spread": .03, "soles": 60, "bones": 40, "palms": 20, "spots": MID, "within": {"root": 12, "thigh": 30, "shin_r": 25, "shin_l": 10, "foot": 30, "toes_l": 20, "forearm": 12}, "limits": .5, "margin": 3,
                "points": {"heel_r": [-.20, .004, 0], "ball_r": [-.237, toe or .003, None], "ball_l": [.08, 0, -1.02], "ankle_l": [.08, None, None], "flat_palm_r": [-.38, .006, .14], "flat_palm_l": [.10, .006, .14], "knee_r": [knee, None, None], "hipmid": hips}, "floor": .5, "faces": {"sole_r": [0, 1, -(toe - .003) / .137] if toe else SOLE, "toes_l": UP, **PALMS}, "bone": ahead(6), **goal}
    runner("low", 62, 42, -12, (136, 80, 2), (8, 6, 36, 56), 92, [-.02, .57, None], hold={"heel_r": fl, "ball_l": fl, "flat_palm": fl}); R = "runners_stretch_"; again(R + "go", R + "low", ON)
    runner("q1", 68, 44, -8, (128, 62, 0), (6, 8, 12, 50), 76, [None, .64, None], .006)
    runner("mid", 80, 40, -4, (130, 38, 2), (20, 8, 12, 46), 94, [None, .69, None], .02, knee=-.21)
    runner("q3", 94, 38, 0, (134, 23, 6), (32, 8, 14, 42), 106, [None, .74, None], .035, knee=-.18)
    runner("top", 106, 36, 3, (136, 10, 10), (44, 6, 16, 40), 114, [None, .77, None], .05, knee=-.16)
    clip("runners_stretch", [(0, R + "low"), (.6, R + "go"), (1.3, R + "q1", 1), (1.9, R + "mid", 1), (2.4, R + "q3", 1), (3.0, R + "top"), (5.1, R + "top"), (5.7, R + "q3", 1), (6.2, R + "mid", 1), (6.8, R + "q1", 1), (7.4, R + "go")], 4, loop=True, nopin=True)

    # ---- all-fours quad stretch: on hands and knees; the right foot comes up, the right hand takes it behind the body, the heel goes to the buttock and the hips ease forward
    TOPS = {f"toetop_{x}": [f"toes_{x}", [0, .008, .028]] for x in "rl"}; PLACES["b10mob_toetop_l"] = {"joint": "toes_l", "at": [0, .008, .028]}
    ON = {"flat_palm_l": PIN, "knee_l": PIN, "b10mob_toetop_l": PIN}; WRAP = {f"{f}_0{i}_r": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 18), (2, 32), (3, 22))}
    A = "all_fours_quad_stretch_"; RAISED = {"little_01_l": {"flexion": -20}, "ring_01_l": {"flexion": -16}, "middle_01_l": {"flexion": -9}}
    def quad(n, bow, leg, arm, com, holds=False, hold=ON, root=88, **goal):
        k = "all_fours_quad_stretch_" + n; a, b, c = leg; u, e, t, h = arm; down = n in ("low", "shift")
        pose(k, None, S({**FLAT, **PLANT, **(WRAP if holds else {} if down else one(EASE, "r")), "root": {"flexion": root}, **back(bow), **NOD(-5), "upper_arm": {"flexion": 86, "abduction": 4, "rotation": -31}, "hand": {"flexion": -88}, "thigh": {"flexion": 88, "abduction": 0}, "shin": {"flexion": 92}, "foot": {"dorsiflexion": -58}, "toes": {"extension": -28}, **({} if down else RAISED),
             "thigh_r": {"flexion": a}, "shin_r": {"flexion": b}, "foot_r": {"dorsiflexion": c}, "upper_arm_r": u, "forearm_r": {"flexion": e}, "radius_r": {"supination": t}, "hand_r": {"flexion": h}, **({"scapula_r": {"protraction": -12}} if holds else {})}), hold=hold)
        G[k] = {"free": {**ARM1, **one(LEG, "l"), "toes_l": ["extension"], **(one({**LEG, "toes": ["extension"]}, "r") if down or n == "off" else {"thigh_r": LEG["thigh"], "shin_r": ["flexion"]}), "root": ["flexion", "side_bend", "rotation"], **({"scapula_r": ["protraction", "elevation"], "shoulder_r": ["elevation"]} if holds else {})}, "spread": .04, "bones": 30, "palms": 25, "trunk": 1, "clear": 28, "weigh": 2, "limits": .8, "margin": 2,
                "spots": {**TOPS, **{k: v for k, v in MID.items() if k != "hipmid"}, "ankles_r": ["shin_r", [-.042, -.385, -.012]]}, "within": {"root": 6, "thigh_r": 8, "shin_r": 10, "forearm": 6, "scapula_r": 8, "shoulder_r": 9, "foot_l": 20, "toes_l": 12},
                **({} if n == "low" else {"like": [A + "low", ["knee_l", "toetop_l", "heel_l", "ball_l"] + (["knee_r", "toetop_r", "heel_r", "ball_r"] if n == "shift" else ["heel_r", "ball_r"] if n == "off" else [])]}),
                "points": {**({"knee_l": [.028, .002, 0], "toetop_l": [.033, 0, None], "ankle_l": [.033, None, None], "heel_l": [None] * 3, "ball_l": [None] * 3} if n == "low" else {}), "flat_palm_l": [.195, .008, .47], **({**({"knee_r": [-.075, .002, 0], "toetop_r": [-.08, 0, None], "ankle_r": [-.08, None, None], "heel_r": [None] * 3, "ball_r": [None] * 3} if n == "low" else {}), "flat_palm_r": [-.17, .006, .47]} if down else {"knee_r": [-.06, None, None], "ankle_r": [-.07, None, None]}), **goal.pop("points", {})}, "faces": {"palm_face_l": DOWN, **({"palm_face": DOWN} if down else {"palm_face": [1, 0, 0]} if holds else {})}, "com": [com, None],
                "bone": {**ahead(5, *("rl" if down else "l")), **goal.pop("bone", {})}, **({"meet": {"flat_palm_r>ankles_r": [0, 0, 0]}} if holds else {}), **goal}
    A = "all_fours_quad_stretch_"; A0 = ({"flexion": 86, "abduction": 4, "rotation": -31}, 2, -135, -88); BEHIND = lambda f, e=5: ({"flexion": f, "abduction": 4}, e, -85, 0)
    quad("low", 2, (88, 92, -58), A0, 0, hold={"flat_palm": fl, "knee": fl}); again(A + "go", A + "low", {**ON, "flat_palm_r": PIN, "knee_r": PIN})
    quad("shift", 2, (88, 92, -58), A0, .045, hold={"flat_palm": fl, "knee": fl}); again(A + "leave", A + "shift", ON)
    quad("off", 2, (90, 106, -50), ({"flexion": 86, "abduction": 4, "rotation": -31}, 26, -135, -70), .088, points={"flat_palm_r": [-.17, .12, .46]}, bone=ahead(5, "r"), within={"root": 6, "thigh_r": 20, "shin_r": 25, "forearm_l": 6, "foot_l": 20, "toes_l": 12})
    quad("lift", 2, (72, 118, -35), ({"flexion": 30, "abduction": 10}, 60, -90, -10), .088, bone={"upper_arm_r>forearm_r": [-.35, -.6, -.7], "forearm_r>hand_r": [-.1, 0, .9]})
    G[A + "off"]["raise"] = {"heel_r": .05, "ball_r": .05}
    quad("swing", 1, (55, 124, -28), ({"flexion": 0, "abduction": 20}, 60, -80, 0), .088, bone={"upper_arm_r>forearm_r": [-.45, -.15, -1], "forearm_r>hand_r": [-.15, -.45, .8]})
    quad("reach", 0, (40, 128, -20), ({"flexion": 10, "abduction": 14}, 14, -60, 0), .088, bone={"upper_arm_r>hand_r": [-.3, -.15, -1]})
    quad("grab", -4, (18, 142, -10), BEHIND(-22), .088, True)
    quad("top", -8, (2, 146, -6), BEHIND(-26), .088, True, root=86)
    clip("all_fours_quad_stretch", [(0, A + "low"), (.4, A + "go"), (1.0, A + "shift"), (1.15, A + "leave"), (1.45, A + "off", 1), (1.8, A + "lift", 1), (2.15, A + "swing", 1), (2.6, A + "reach", 1), (3.2, A + "grab"), (4.0, A + "top"), (6.2, A + "top")], 5, nopin=True)

    # ---- 90/90 hip switches: sitting tall with the feet wide; both knees fall to the right (the right shin lies in front, the left to the side), come up, and fall to the left
    H = "hip_switches_"; PLACES["b10mob_seat"] = {"joint": "pelvis", "at": [0, -.1455, .0419]}
    PLACES.update({f"b10mob_ankle_{x}": {"joint": f"foot_{x}", "at": [0, 0, 0]} for x in "rl"}); SIT = {"b10mob_seat": PIN}
    SEATS = {"seatmid": ["pelvis", [0, -.1455, .0419]], **{f"{k}_{x}": [f"{j}_{x}", [0, 0, 0]] for k, j in (("hinge", "shin"), ("ankle", "foot")) for x in "rl"}}
    def switch(n, yaw, lean, pitch, twist, right, left, kr, kl, hold=None, **goal):
        t = radians(-yaw); turned = lambda x, y, z: [round(x * cos(t) - z * sin(t), 3), y, round(x * sin(t) + z * cos(t), 3)]  # a direction as the chest sees it
        k = H + n; leg = {}
        for x, (a, b, c, d, e) in (("r", right), ("l", left)): leg |= {f"thigh_{x}": {"flexion": a, "abduction": b, "rotation": c}, f"shin_{x}": {"flexion": d}, f"foot_{x}": {"dorsiflexion": e}}
        pose(k, None, {**EASE, "root": {"flexion": pitch, "side_bend": lean, "rotation": yaw}, **{j: {**d, "side_bend": -lean * 2.5 * w} for (j, d), w in zip(back(8, twist).items(), (.1, .15, .2, .28, .27))}, **NOD(0, twist * .3), **leg, "upper_arm": {"flexion": 30, "abduction": 8}, "forearm": {"flexion": 70}, "radius": {"supination": -85}}, hold=hold or SIT)
        G[k] = {"free": {**ARM1, **LEG, **TURN, "toes": ["extension"], "spine": ["side_bend", "flexion"], "neck": ["side_bend"]}, "spread": .02, "bones": 15, "palms": 10, "spots": {**SEATS, "collar": ["neck_01", [0, 0, 0]], "top": ["head", [0, .16, 0]]}, "floor": 2, "sink": 1, "limits": 1, "margin": 4, "within": {"root": 5 if n == "right" else 7, "thigh": 40, "shin": 30, "foot": 38, "toes": 30, "forearm": 15, **trunk(10), "neck_01": 7, "neck_02": 7, "head": 7},
                "points": {"seatmid": [0, 0, 0], "collar": [0, None, -.01], "top": [0, None, None], "ankle_r": [-.47, {"rq": .08, "up": .072}.get(n, .085), .42], "ankle_l": [.47, {"right": .042, "rn": .05, "rq": .064}.get(n, .072), .42], "hinge_r": kr, "hinge_l": kl}, "faces": {"palm_face": turned(1, 0, .2), "palm_face_l": turned(-1, 0, .2)}, "bone": {"spine_01>neck_01": [0, 1, .02], "upper_arm_r>forearm_r": turned(-.35, -1, .5), "upper_arm_l>forearm_l": turned(.35, -1, .5), "forearm_r>hand_r": turned(.25, h := {"up": .55, "rq": .5, "rn": .4}.get(n, .3), 1), "forearm_l>hand_l": turned(-.25, h, 1)}, **goal}
    switch("right", -46, -16, -12, -4, (92, 40, 58, 90, -15), (80, 55, -58, 90, -15), [None, .108, None], [None, .088, None], hold={"b10mob_seat": fl})
    switch("rq", -26, -7, -9, -2, (100, 35, 30, 90, -15), (105, 25, -25, 90, -15), [None, .27, None], [None, .27, None])
    switch("rn", -38, -12, -11, -3, (95, 40, 46, 90, -15), (98, 33, -44, 90, -15), [None, .145, None], [None, .15, None])
    switch("up", 0, 0, -8, 0, (118, 28, 4, 90, -12), (118, 28, 4, 90, -12), [-.27, None, None], [.27, None, None], even=True)
    G[H + "left"] = {"mirror": H + "right"}; G[H + "lq"] = {"mirror": H + "rq"}; G[H + "ln"] = {"mirror": H + "rn"}
    for a, b in (("left", "right"), ("lq", "rq"), ("ln", "rn")): P[H + a] = {**P[H + b], "hold": SIT}
    again(H + "go", H + "right", SIT)
    clip("hip_switches", [(0, H + "right"), (.8, H + "go"), (1.15, H + "rn", 1), (1.45, H + "rq", 1), (2.05, H + "up", 1), (2.65, H + "lq", 1), (2.95, H + "ln", 1), (3.35, H + "left"), (4.9, H + "left"), (5.25, H + "ln", 1), (5.55, H + "lq", 1), (6.15, H + "up", 1), (6.75, H + "rq", 1), (7.05, H + "rn", 1), (7.45, H + "go")], 4, loop=True, nopin=True)

    # ---- open book: on the left side, the left leg long, the right knee on the floor in front; the right arm goes up and over to the back, the chest turns after it, pelvis and legs stay
    B = "open_book_"; PLACES["b10mob_low"] = {"region": ["pelvis", "thigh_l", "thigh_ease1_l", "thigh_ease2_l", "shin_l", "shin_ease1_l", "shin_r", "shin_ease1_r", "foot_r"]}; PLACES["b10mob_hip"] = {"joint": "pelvis", "at": [.0873, -.0435, .0419]}; PLACES["b10mob_knee_r"] = {"joint": "shin_r", "at": [0, 0, 0]}; LAID = {"b10mob_hip": PIN, "b10mob_ankle_l": PIN, "b10mob_knee_r": PIN}; REST = ["hip_r", "hinge_r", "ankle_r", "ankle_l", "ball_l", "flat_palm_l"]
    L["SETUPS"]["b10mob_pillow"] = {"props": [{"id": "pillow", "kind": "box", "at": [1.58, .055, .10], "size": [.26, .11, .38], "finish": "rubber", "edge": .035}]}
    def book(n, turn, look, right, line, hold=None, **goal):
        k = B + n; u, e, t = right
        pose(k, None, S({**FLAT, **one(EASE, "r"), "root": {"side_bend": 90}, **{j: {**d, "side_bend": w * ((turn - 2) / 50 - .45)} for (j, d), w in zip(back(4, turn).items(), (3.3, 3.3, 3.3, 3, 0))}, **{j: {"flexion": 2, "rotation": look, "side_bend": 3} for j in ("neck_01", "neck_02")}, "head": {"flexion": 2, "rotation": look * 2, "side_bend": 3}, "thigh_l": {"flexion": 2, "abduction": 0}, "shin_l": {"flexion": 4}, "foot": {"dorsiflexion": -20}, "thigh_r": {"flexion": 88, "abduction": -24}, "shin_r": {"flexion": 88},
             "upper_arm_l": {"flexion": 90, "abduction": 0}, "forearm_l": {"flexion": 34}, "radius_l": {"supination": -85}, "hand_l": {"flexion": 0}, "upper_arm_r": u, "forearm_r": {"flexion": e}, "radius_r": {"supination": t}, "hand_r": {"flexion": 0}}), hold=hold or LAID)
        G[k] = {"free": {**ARM1, **LEG, "scapula": ["protraction", "elevation"], "neck": ["side_bend"]}, "spread": .03, "bones": 30, "palms": 12, "spots": {"hip_l": ["pelvis", [.0873, -.0435, .0419]], "hip_r": ["pelvis", [-.0873, -.0435, .0419]], "hinge_r": ["shin_r", [0, 0, 0]], "ankle_l": ["foot_l", [0, 0, 0]], "ankle_r": ["foot_r", [0, 0, 0]], "skull": ["head", [0, .11, .01]], "elbow": ["forearm_l", [0, 0, 0]]}, "floor": 4, "sink": 1, "limits": .8, "margin": 1,
                "within": {"root": 8, "thigh": 14, "shin": 10, "foot": 15, "forearm_r": 6, "forearm_l": 45, "scapula": 20, "upper_arm_l": 50, "hand_l": 30}, **({"like": [B + "closed", REST]} if n != "closed" else {}), "points": {"elbow": [None, .076, None], "hip_l": [0, .095, 0], **({"hip_r": [0, None, 0], "hinge_r": [None, .07, None], "ankle_r": [None, .06, None], "ankle_l": [None, .066, None], "ball_l": [None, .05, None], "flat_palm_l": [None, .056, .52]} if n == "closed" else {}), "skull": [None, {"mid": .206, "q3": .22, "open": .238}.get(n, .198), None], **goal.pop("points", {})}, "faces": {"palm_face_l": UP, **goal.pop("faces", {})},
                "bone": {"hand_l>middle_01_l": [.1, .04, 1], **({"upper_arm_r>hand_r": line} if line else {})}, **goal}
    book("closed", 2, 1, ({"flexion": 90, "abduction": -18}, 6, -85), None, hold={"b10mob_low": fl}, meet={"flat_palm_r>flat_palm_l": [0, .03, 0]}, faces={"palm_face": DOWN}); again(B + "go", B + "closed", LAID)
    book("q1", -8, -3, ({"flexion": 88, "abduction": 4}, 8, -85), [.02, .55, 1])
    book("mid", -15, -7, ({"flexion": 60, "abduction": 60}, 8, -85), [.02, 1, .15])
    book("q3", -24, -5, ({"flexion": 20, "abduction": 88}, 6, -60), [.05, .75, -.8])
    book("open", -30, -6, ({"flexion": 0, "abduction": 88}, 5, -30), [.08, -.2, -1], faces={"palm_face": UP})
    clip("open_book", [(0, B + "closed"), (.5, B + "go"), (1.2, B + "q1", 1), (1.9, B + "mid", 1), (2.6, B + "q3", 1), (3.4, B + "open"), (5.4, B + "open"), (6.2, B + "q3", 1), (6.9, B + "mid", 1), (7.6, B + "q1", 1), (8.3, B + "go")], 4.5, loop=True, nopin=True, setup="b10mob_pillow")

    # ---- wheel: on the back, the feet near the seat and the hands beside the ears; the hips lift, the crown touches the floor lightly, then arms and legs press the body up into an arch
    N = "wheel_pose_"; BOWED = lambda *v: {f"spine_0{i + 1}": {"flexion": -x} for i, x in enumerate(v)}
    ONFOUR = {"heel": PIN, "ball": PIN, "flat_palm": PIN}
    def wheel(n, root, curve, nod, thigh, knee, foot, arm, elbow, wrist, hips, hold=ONFOUR, points={}, **goal):
        k = N + n
        pose(k, None, {**FLAT, "root": {"flexion": root}, **BOWED(*curve), **NOD(nod), "thigh": {"flexion": thigh, "abduction": 2}, "shin": {"flexion": knee}, "foot": {"dorsiflexion": foot}, "upper_arm": {"flexion": arm, "abduction": 6, "rotation": -20}, "forearm": {"flexion": elbow}, "radius": {"supination": -150}, "hand": {"flexion": wrist}}, hold=hold)
        G[k] = {"free": {**ARM1, **LEG, "root": ["flexion"], "scapula": ["upward", "elevation"], "neck": ["flexion"]}, "spread": .03, "bones": 25, "palms": 25, "soles": 60, "even": True, "floor": 1, "sink": 4, "limits": .7, "margin": 3, "spots": {**MID, "crowntop": ["head", [0, .1611, .0087]], "nape": ["spine_05", [0, .08, -.09]]},
                "within": {"root": 15, "thigh": 30, "shin": 35, "foot": 30, "forearm": 30, "scapula": 20, "neck_01": 8, "neck_02": 8, "head": 8}, "faces": {"sole_r": SOLE, "sole_l": SOLE, **PALMS}, "points": {**side("heel", .11, .002, 0), **side("ball", .12, 0, None), **side("ankle", .11, None, None), **side("flat_palm", .22, .010, -1.05), "hipmid": hips, **points}, "bone": {**two("hand", "middle_01", .12, .06, 1), **goal.pop("bone", {})}, **goal}
    wheel("low", -90, (0,) * 5, 9, 52, 118, 4, 140, 130, -90, [0, .13, None], hold={"back": fl, "heel": fl, "ball": fl}, points={"nape": [0, .0, None]}, bone=two("upper_arm", "forearm", .12, .9, -.6)); again(N + "go", N + "low", {"back": fl, **ONFOUR})
    wheel("hips", -106, (-2, -2, -2, -4, -4), 8, 22, 108, 8, 140, 125, -90, [0, .24, None], hold={"upper_back": fl, **ONFOUR}, points={"nape": [0, -.011, None]}); again(N + "leave", N + "hips", ONFOUR)
    wheel("tilt", -112, (4, 4, 3, 1, 1), -4, 6, 105, 8, 150, 118, -92, [0, .36, None])
    wheel("crown", -112, (8, 8, 8, 6, 5), -14, -8, 100, 8, 160, 105, -95, [0, .48, None], points={"crowntop": [0, .015, None]})
    wheel("half", -108, (10, 10, 10, 8, 8), -12, -18, 88, 8, 170, 65, -105, [0, .62, None])
    wheel("top", -102, (11, 11, 11, 9, 9), -6, -22, 78, 8, 175, 20, -108, [0, .68, None])
    clip("wheel_pose", [(0, N + "low"), (.6, N + "go"), (1.5, N + "hips"), (1.6, N + "leave"), (2.1, N + "tilt", 1), (2.6, N + "crown"), (2.9, N + "crown"), (3.6, N + "half", 1), (4.5, N + "top"), (6.9, N + "top"), (7.8, N + "half", 1), (8.6, N + "crown"), (9.2, N + "tilt", 1), (9.7, N + "leave"), (9.8, N + "hips"), (10.6, N + "go")], 5.7, loop=True, nopin=True)
