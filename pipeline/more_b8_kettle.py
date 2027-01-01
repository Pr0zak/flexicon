"""Kettlebell work: two-hand swing, sumo deadlift, Romanian deadlift, one-arm row, halo and windmill."""
from math import cos, radians, sin

def add(L):
    P, G, M = (L[k] for k in ("P", "G", "M"))
    pose, clip = L["pose"], L["clip"]
    FEET, FLAT, ARMS, LEGS, LEGS3B, UP, GRIP, fingers, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS", "LEGS3B", "UP", "GRIP", "fingers", "fl"))
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    W = .046  # half the distance between two hands side by side on the handle

    def lift(n, stance, tip, leg, at, arms, line=None, com=.07, knee=None, hips=None, reachout=0, palm=(0, 0, -1), **more):
        """Both feet flat, the trunk tipped forward by `tip` degrees, straight arms to one handle. stance: half the distance between the heels and how far the feet turn out.
        leg: flexion of hip, knee and ankle, then abduction and rotation. at: height of the hands and their place forward; line: where the arms point (up, forward)."""
        w, out = stance; th, sh, ft, ab, rot = leg
        pose(n, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 5}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": -10 if sh > 30 else 0}, "foot": {"dorsiflexion": ft}, "scapula": {"protraction": reachout}, **arms}, hold=FEET, reach=["thigh"])
        G[n] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 6, "forearm": 3, "shin": 25, **more.pop("within", {})}, "spread": .03, "bones": 60, "palms": 8, "soles": 40, "weigh": 2, "limits": 1, "margin": 4, "even": True, "com": [None, com],
                "spots": {**HUBS, **HIPMID}, "meet": both("bar", "hub", [.2, 0, 0]), "faces": {**SOLES, "palm_face": list(palm), "palm_face_l": list(palm)},
                "points": {**side("hub", W, *at), **side("heel", w, 0, 0), **side("ball", w + .137 * sin(radians(out)), 0, .137 * cos(radians(out))), **(side("knee", knee[0], None, knee[1]) if knee else {}), **({"hipmid": [0, hips, None]} if hips else {})},
                "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **(both("upper_arm", "hand", [-.20, *line]) if line else {})}, **more}
    hang = lambda f: arm(f, -6, 0, 4, -150)
    run = lambda n, keys, mid, bells, **kw: (clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, [bells], loop=True), M[n].update(kw))
    LIFT = [(0, "low"), (.5, "low"), (.9, "q1", 1), (1.25, "knee", 1), (1.65, "q3", 1), (1.95, "q4", 1), (2.35, "top"), (3.0, "top"), (3.45, "q4", 1), (3.8, "q3", 1), (4.25, "knee", 1), (4.65, "q1", 1), (5.1, "low")]

    # ---- swing: from the floor in front of the feet back between the legs, then the hips throw it up to chest height; the arms stay straight and only follow
    n = "kettlebell_swing"; ST = (.22, 22); IN = {"shin": 12, "upper_arm": 16, "radius": 10, "hand": 22}; reach = lambda f: arm(f, -14, -30, 4, -162, 4, -8)  # the arms stay near one draft, or the shoulders find a second way in
    lift(n + "_floor", ST, 66, (116, 62, 9, 16, 16), (.222, .40), reach(70), reachout=8, knee=(.235, None), within=IN)
    lift(n + "_hike", ST, 66, (112, 55, 7, 16, 16), (None, None), reach(54), line=(-1, -.10), reachout=5, knee=(.235, None), within=IN)
    lift(n + "_pass", ST, 66, (108, 48, 6, 16, 16), (None, None), reach(38), line=(-1, -.40), reachout=2, knee=(.235, None), com=.08, within=IN)
    lift(n + "_back", ST, 74, (113, 44, 5, 16, 16), (None, None), reach(30), line=(-.82, -.57), knee=(.232, None), com=.09, within=IN)
    lift(n + "_q1", ST, 57, (88, 35, 4, 14, 15), (None, None), reach(30), line=(-1, -.34), knee=(.222, None), com=.085, within=IN)
    lift(n + "_q2", ST, 28, (46, 20, 3, 13, 14), (None, None), reach(22), line=(-1, .10), within=IN)
    lift(n + "_q3", ST, 9, (16, 9, 2, 11, 11), (None, None), hang(32), line=(-1, .62))
    lift(n + "_q4", ST, 0, (3, 4, 1, 10, 11), (None, None), hang(62), line=(-.5, 1), palm=(0, -.8, -.6))
    lift(n + "_top", ST, -2, (-2, 2, 1, 10, 11), (None, None), hang(84), line=(-.06, 1), palm=(0, -1, -.06))
    run(n, [(0, "floor"), (.4, "floor"), (.65, "hike", 1), (.82, "pass", 1), (1.02, "back"), (1.2, "q1", 1), (1.36, "q2", 1), (1.52, "q3", 1), (1.72, "q4", 1), (2.0, "top"), (2.15, "top"), (2.45, "q4", 1), (2.67, "q3", 1), (2.84, "q2", 1), (3.01, "q1", 1), (3.25, "back"), (3.47, "pass", 1), (3.66, "hike", 1), (4.0, "floor")], 2.05, "kettle_both")

    # ---- sumo deadlift: the feet wide and turned out, the kettlebell on the floor between them, straight up between the legs
    n = "kettlebell_sumo_deadlift"; ST = (.25, 38); K = {"shin": 2}
    lift(n + "_low", ST, 50, (110, 78, 10, 38, 20), (.247, .12), hang(50), knee=(.335, .172), hips=.55, reachout=8, com=.085)
    lift(n + "_q1", ST, 46, (90, 54, 7, 34, 24), (.39, .125), hang(50), knee=(.335, .157), com=.085, reachout=8)
    lift(n + "_knee", ST, 36, (63, 34, 5, 30, 28), (.52, .135), hang(42), knee=(.30, .145), com=.085, reachout=5)
    lift(n + "_q3", ST, 20, (35, 18, 3, 27, 30), (None, .155), hang(28), reachout=2)
    lift(n + "_q4", ST, 9, (16, 5, 0, 25, 31), (None, .175), hang(20), reachout=1, within=K)
    lift(n + "_top", ST, 0, (2, 0, 0, 24, 32), (None, .190), hang(16), within=K)
    run(n, LIFT, 2.7, "kettle_both")

    # ---- Romanian deadlift: from standing, the knees keep the same slight bend, the hips go back, the kettlebell goes down close to the legs to the middle of the shins
    n = "kettlebell_romanian_deadlift"; ST = (.13, 8); K = {"shin": 5}
    lift(n + "_top", ST, 1, (12, 15, 5, 5, 5), (None, .18), hang(18), within=K)
    lift(n + "_q1", ST, 27, (40, 16, 3, 5, 5), (None, .172), hang(40), reachout=3, within=K)
    lift(n + "_half", ST, 50, (66, 17, 1, 5, 5), (None, .175), hang(56), reachout=4, knee=(None, .085), within=K)
    lift(n + "_low", ST, 76, (98, 22, 0, 5, 5), (.37, .175), hang(78), reachout=6, com=.065, knee=(None, .080), within=K)
    run(n, [(0, "top"), (.3, "top"), (.95, "q1", 1), (1.5, "half", 1), (2.2, "low"), (2.45, "low"), (3.1, "half", 1), (3.6, "q1", 1), (4.2, "top")], 2.3, "kettle_both")

    # ---- one-arm row: bent forward at the hips, the left hand on the left thigh, the right hand pulls the kettlebell to the lower ribs
    n = "kettlebell_row"; TIP = 73
    for k, pro, a, ua, fa in (("low", 9, arm(66, 2, 0, 4, -85), [-.06, -1, .02], [0, -1, .03]), ("half", 0, arm(22, 6, 0, 52, -85), [-.24, -.86, -.55], [.0, -1, .18]), ("top", -11, arm(-30, 10, 0, 88, -85), [-.32, .20, -1], [.0, -1, .16])):
        pose(f"{n}_{k}", None, {**fingers("r", GRIP), **fingers("l", FLAT), "root": {"flexion": TIP}, "neck": {"flexion": -12}, "thigh": {"flexion": TIP + 26, "abduction": 5, "rotation": 6}, "shin": {"flexion": 26}, "foot": {"dorsiflexion": 1}, "scapula_r": {"protraction": pro},
            **{f"{j}_r": v for j, v in a.items()}, "upper_arm_l": {"flexion": 50, "abduction": 6, "rotation": 10}, "forearm_l": {"flexion": 20}, "radius_l": {"supination": -140}, "hand_l": {"flexion": -40}}, hold=FEET, reach=["thigh"])
        G[f"{n}_{k}"] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 5, "shin": 10}, "spread": .03, "bones": 50, "palms": 15, "soles": 40, "weigh": 2, "limits": 1, "margin": 4, "com": [0, .08], "spots": {**HUBS, "on_thigh": ["thigh_l", [.01, -.31, .055]]}, "meet": {"flat_palm_l>on_thigh": [0, 0, 0], "bar_r>hub_r": [0, 0, -.2]},
            "points": {**side("heel", .13, 0, 0), **side("ball", .145, 0, .136)}, "faces": {**SOLES, "palm_face": [1, 0, 0], "palm_face_l": [0, -.5, -1]}, "bone": {"spine_01>neck_01": [0, cos(radians(TIP)), sin(radians(TIP))], "upper_arm_r>forearm_r": ua, "forearm_r>hand_r": fa}}
    run(n, [(0, "low"), (.3, "low"), (.9, "half", 1), (1.5, "top"), (1.85, "top"), (2.6, "half", 1), (3.3, "low")], 1.65, "kettle_r", ball="down")

    # ---- halo: held upside down by the sides of the handle in front of the chest, once round the head by the right side, then once by the left
    n = "kettlebell_halo"; HORN = .085
    J = (("scapula", "elevation"), ("upper_arm", "flexion"), ("upper_arm", "abduction"), ("upper_arm", "rotation"), ("forearm", "flexion"), ("radius", "supination"), ("hand", "flexion"), ("hand", "deviation"))
    def held(k, mid, line, ball, r, l, **more):  # mid: between the hands; line: from the right hand to the left; ball: where the ball is from there
        unit = lambda v: [q / sum(w * w for w in v) ** .5 for q in v]
        line = unit(line); ball = unit([b - sum(p * q for p, q in zip(ball, line)) * q0 for b, q0 in zip(ball, line)]); a = {}
        for x, v in (("r", r), ("l", l)):
            for (j, d), q in zip(J, v): a.setdefault(f"{j}_{x}", {})[d] = q
        pose(f"{n}_{k}", "bar_grip", {**LEGS, **a}, hold=FEET, reach=["thigh"])
        G[f"{n}_{k}"] = {"free": {**ARMS, "scapula": ["elevation"]}, "within": {"scapula": 10}, "spread": .05, "limits": 1, "margin": 5, "spots": {**HUBS, **HIPMID}, "meet": {f"bar_{x}>hub_{x}": [-.2 * b for b in ball] for x in "rl"}, "trunk": .6, "clear": 25,
            "points": {"hub_r": [round(m - HORN * q, 4) for m, q in zip(mid, line)], "hub_l": [round(m + HORN * q, 4) for m, q in zip(mid, line)], "heel_r": [None, 0, -.05], "heel_l": [None, 0, -.05], "hipmid": [0, None, None]}, **more}
    HALO = (  # the way round the right side, from the face to behind the head: hands, handle, ball, then drafts of the right and the left arm
        ((0, 1.44, .245), (1, 0, 0), (0, 1, .1), (-2, 81, 2, -38, 80, -61, 0, -15), (-2, 81, 2, -38, 80, -61, 0, -15)),
        ((-.09, 1.46, .24), (1, 0, .15), (-.15, 1, .0), (-2, 84, 6, -26, 79, -60, 0, -16), (5, 92, 0, -50, 76, -76, 0, -15)),
        ((-.165, 1.50, .215), (1, .04, .35), (-.35, 1, -.1), (-2, 89, 9, -16, 79, -60, 0, -16), (12, 104, -4, -58, 72, -91, 0, -14)),
        ((-.22, 1.56, .165), (1, .08, .6), (-.55, .8, -.3), (-2, 98, 13, -10, 78, -60, 0, -14), (14, 119, -8, -64, 67, -102, 0, -14)),
        ((-.245, 1.62, .09), (1, .10, .8), (-.65, .5, -.5), (-2, 112, 16, -7, 75, -60, 0, -10), (16, 137, -9, -69, 62, -108, 0, -14)),
        ((-.235, 1.68, .01), (1, .10, .8), (-.6, .15, -.75), (3, 129, 18, -9, 70, -60, 0, -6), (16, 156, -7, -76, 55, -120, 0, 7)),
        ((-.20, 1.72, -.065), (1, .10, .6), (-.45, -.2, -.85), (0, 138, 16, -10, 68, -60, 0, -10), (16, 171, -4, -76, 59, -94, 0, -10)),
        ((-.145, 1.74, -.13), (1, .06, .4), (-.3, -.5, -.8), (4, 149, 15, -12, 68, -62, 0, -8), (15, 173, -4, -64, 60, -91, 0, -10)),
        ((-.085, 1.74, -.18), (1, .03, .2), (-.15, -.75, -.6), (6, 156, 13, -15, 74, -71, 0, -3), (16, 171, -2, -50, 68, -94, 0, -6)),
        ((-.03, 1.73, -.21), (1, 0, .05), (-.05, -.9, -.45), (3, 161, 9, -20, 84, -86, 0, 0), (14, 168, 2, -38, 83, -95, 0, 0)),
        ((0, 1.72, -.22), (1, 0, 0), (0, -1, -.4), (2, 165, 4, -27, 92, -90, 0, 0), (2, 165, 4, -27, 92, -90, 0, 0)))
    for i, q in enumerate(HALO):
        held(i, *q)
        if 0 < i < 10: P[f"{n}_{i}b"] = P[f"{n}_{i}"]; G[f"{n}_{i}b"] = {"mirror": f"{n}_{i}"}
    held("chest", (0, 1.20, .255), (1, 0, 0), (0, 1, .1), (-2, 30, 4, -30, 105, -60, 0, -10), (-2, 30, 4, -30, 105, -60, 0, -10), even=True)
    G[n + "_0"]["even"] = G[n + "_10"]["even"] = True; STEP = .2; turn = [*map(str, range(11)), *[f"{i}b" for i in range(9, 0, -1)]]
    run(n, [(0, "chest"), (.3, "chest"), *[(round(1.0 + STEP * i, 2), k, 1) for i, k in enumerate([*turn, "0", *turn[:0:-1], "0"])], (round(1.7 + STEP * 40, 2), "chest")], round(1.0 + STEP * 10, 2), "kettle_horns")

    # ---- windmill: the kettlebell stays above the right shoulder, the hips go back to the right, the trunk tips to the left and the left hand slides down the left leg
    n = "kettlebell_windmill"; X = .18; TURN = lambda a: [.137 * sin(radians(a)), 0, .137 * cos(radians(a))]; ROOT = ["flexion", "side_bend", "rotation"]
    STANCE = {"heel_r": [-X, 0, 0], "heel_l": [X, 0, 0], **{k: [x + TURN(a)[0], *TURN(a)[1:]] for k, x, a in (("ball_r", -X, 12), ("ball_l", X, 38))}}
    def mill(k, root, bend, turn, look, r, l, trunk, line, on, palm, com, lean=0, knee=None):  # on: where on the left leg the hand is
        pose(f"{n}_{k}", None, {**fingers("r", GRIP), **fingers("l", FLAT), "root": dict(zip(ROOT, root)), **{f"spine_0{i + 1}": {"side_bend": bend * s, "rotation": turn * q, "flexion": 1} for i, (s, q) in enumerate(((.1, .06), (.22, .09), (.25, .14), (.23, .4), (.2, .31)))},
            "neck_01": {"rotation": look * .2}, "neck_02": {"rotation": look * .28}, "head": {"rotation": look * .52}, **{f"{j}_r": v for j, v in r.items()}, **{f"{j}_l": v for j, v in l.items()},
            "upper_arm_r": {"flexion": 20, "abduction": 165 - lean, "rotation": 60}, "forearm_r": {"flexion": 4}, "radius_r": {"supination": -140}, "scapula_r": {"elevation": 4}, "upper_arm_l": {"flexion": 20, "abduction": 10}, "forearm_l": {"flexion": 8}, "radius_l": {"supination": -110}}, hold=FEET, reach=["thigh"])
        G[f"{n}_{k}"] = {"free": {**ARMS, **LEGS3B, "root": ROOT, **({"spine": ["side_bend", "rotation"]} if k == "high" else {})}, "within": {"root": 40, "forearm": 8, "shin_r": 8, "shin_l": 14, "thigh": 60, "spine_01": 1.5, **{f"spine_0{i}": 3 for i in range(2, 6)}}, "spread": .04, "bones": 30, "palms": 15, "soles": 40, "limits": .5, "margin": 2, "spots": {"on_leg": on or ["thigh_l", [0, 0, 0]]},
            "meet": {"flat_palm_l>on_leg": [0, 0, 0]} if on else {}, "points": {**STANCE, **({"knee_l": [knee, None, None]} if knee else {})}, "faces": {**SOLES, **({"palm_face": palm} if palm else {}), **({} if on else {"palm_face_l": [-1, 0, 0]})}, "bone": {**({} if on else {"upper_arm_l>hand_l": [.24, -1, .12]}), "spine_01>neck_01": trunk, "upper_arm_l>upper_arm_r": line, "upper_arm_r>forearm_r": [0, 1, .02], "forearm_r>hand_r": [0, 1, 0]}, "com": com, "weigh": 4}
    LEG = lambda f, a, t, s, d: {"thigh": {"flexion": f, "abduction": a, "rotation": t}, "shin": {"flexion": s}, "foot": {"dorsiflexion": d}}
    mill("high", (1, 0, 14), 0, -10, -10, LEG(3, 14, -20, 3, 1), LEG(4, 16, 22, 4, 1), [0, 1, .02], [-1, .05, 0], None, [0, 0, 1], [0, .07])
    mill("q1", (14, 14, 20), 4, -12, -30, LEG(16, 8, -20, 3, 4), LEG(26, 26, 26, 12, 4), [.36, 1, .24], [-1, .45, .1], ["thigh_l", [.06, -.17, .09]], [0, 0, 1], [-.01, .07], 20, .15)
    mill("half", (28, 28, 26), 5, -9, -50, LEG(30, 2, -20, 3, 6), LEG(50, 36, 28, 20, 6), [.85, 1, .50], [-.85, .9, .25], ["thigh_l", [.04, -.33, .08]], None, [-.02, .07], 45, .15)
    mill("low", (40, 50, 26), 5, -11, -66, LEG(46, -6, -20, 3, 8), LEG(72, 46, 28, 24, 8), [1, .42, .50], [-.35, .9, .35], ["shin_l", [.02, -.05, .06]], None, [-.02, .07], 75, .15)
    run(n, [(0, "high"), (.4, "high"), (1.1, "q1", 1), (1.7, "half", 1), (2.5, "low"), (3.0, "low"), (3.8, "half", 1), (4.4, "q1", 1), (5.1, "high")], 2.75, "kettle_r", ball="forearm")
