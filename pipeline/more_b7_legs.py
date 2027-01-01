"""Step-up and lateral lunge without weights, incline curl one arm after the other, around the world on a flat bench, bird dog row."""
from math import cos, radians, sin, tan

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, arms, bench, other = (L[k] for k in ("pose", "clip", "arms", "bench", "other"))
    FEET, FLAT, ARMS, UP, BOTH, GRIP, LIE, SIT, LEAN, NOD, fingers, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "BOTH", "GRIP", "LIE", "SIT", "LEAN", "NOD", "fingers", "fl"))
    PIN = {"pin": True}; DOWN = [0, -1, 0]; W, B = .09, .105; FLOORED = [0, 1, -.0145]; on = {"prop": "pad"}
    IN = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    leg = lambda a, b, c, t=0, ab=1, rot=4: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    at = lambda x, y, z, wide=(W, B), ball=None: {f"heel_{x}": [(-1 if x == "r" else 1) * wide[0], y + .002, z], f"ball_{x}": [(-1 if x == "r" else 1) * wide[1], y if ball is None else ball, z + .137]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SAFE = {"limits": .5, "margin": 4}
    PLACES.update({f"b7l_over_{x}": {"joint": f"foot_{x}", "at": [0, .40, 0]} for x in "rl"}); PLACES["b7l_ahead_r"] = {"joint": "foot_r", "at": [0, -.05, .40]}
    S0 = leg(4, 4, 1); SOLES = ("sole_r", "sole_l")
    def key(n, hold, root, right, left, points, flat, arm, com=None, hips=None, lean=None, straight="", reach=(), setup=None, **more):
        """arm: (degrees the arms are raised to the front, how far out the hands are)"""
        up, out = arm; a = radians(up); d = [out, -cos(a), sin(a)]
        pose(n, None, {**FLAT, "root": {"flexion": root}, "neck": {"flexion": -root / 3}, "upper_arm": {"flexion": up + root, "abduction": 8}, "forearm": {"flexion": 7}, "radius": {"supination": -85 - up / 3}, **{f"{j}_r": v for j, v in right.items()}, **{f"{j}_l": v for j, v in left.items()}}, hold=hold, reach=list(reach), **({"setup": setup} if setup and on in hold.values() else {}))
        G[n] = {"free": {**ARMS, **ONE("r"), **ONE("l"), **{f"shin_{x}": ["flexion"] for x in straight}, **({"toes_l": ["extension"]} if "toes_l" in flat else {}), "root": ["flexion", "side_bend"]}, "within": {"root": 7, "forearm": 5, "foot": 36, "shin": 30, "thigh": 30, **more.pop("within", {})},
                "spread": .03, "bones": 50, "palms": 25, "soles": 60, "spots": HIPMID, "points": {**points, **({"hipmid": hips} if hips else {})}, "faces": {"palm_face": [1, -up / 100, 0], "palm_face_l": [-1, -up / 100, 0], **{k: FLOORED if k[:4] == "sole" else UP for k in flat}},
                "bone": {**two("upper_arm", "forearm", *d), **two("forearm", "hand", d[0], -cos(a + .1), sin(a + .1)), "spine_01>neck_01": [0, 1, tan(radians(root if lean is None else lean))]}, "com": com or [None, None], **more}

    # ---- step-up: the right foot stays on the bench, the right leg lifts the body until both feet stand on it, the left foot goes back to the floor.
    # The left leg is bent to its foot in every frame as long as the foot is on the floor or on the bench (reach), so that it does not slide.
    n = "bodyweight_step_up_"; T = .43; O = .063; Z = O + .36; DEEP = .40
    SETUPS["b7l_step"] = {"props": [{"id": "pad", "kind": "box", "at": [0, T - .035, Z - .02 + DEEP / 2], "size": [1.10, .07, DEEP], "finish": "rubber", "edge": .02}] + [
        {"id": f"{k}_{i}", "kind": "box", "at": [x, h, Z - .02 + DEEP / 2], "size": size, "finish": "steel", "edge": .005} for i, x in (("a", .43), ("b", -.43)) for k, h, size in (("leg", (T - .07) / 2, [.05, T - .07, .05]), ("foot", .02, [.06, .04, .34]))]}
    R = {"b3l_heel_r": on, "b3l_ball_r": on, "b7l_over_r": PIN, "b7l_ahead_r": PIN}; FOOT = {"heel_l": fl, "ball_l": fl}; BALL = {"ball_l": fl}; RUP = {"heel_r": fl, "ball_r": fl, "b7l_over_r": PIN, "b7l_ahead_r": PIN}
    # The checker turns the figure until the right foot lies as it did at first; what that moved the left foot by is taken off its targets.
    NUDGE = {"low": (0, .0015, 0), "bow": (-.002, .002, 0), "lean": (-.008, .001, -.006), "press": (-.008, .001, -.005), "tip": (-.013, .003, -.007), "off": (-.011, .0005, -.007)}
    def floor(k, **p): d = NUDGE[k]; return {j: [v if v is None else v + e for v, e in zip(q, d)] for j, q in p.items()}
    ON = {**at("r", T, Z, (W, .12)), "ball_r": [-.12, T, Z + .1345]}; HERE = at("l", 0, O); SIDES = (0, .20); TIP = {"ball_l": [B, 0, O + .137]}; KNEE = {"knee_r": [-.078, None, None]}
    st = lambda k, *a, **kw: key(n + k, *a, setup="b7l_step", **{"soles": 800, **kw})
    st("low", {**R, **FOOT}, 2, leg(90, 90, 0), S0, {**ON, **KNEE, **floor("low", **HERE)}, SOLES, SIDES, [None, None], [.056, None, .096], within={"shin_l": 8}, **SAFE)
    for k, h in (("bow", BALL), ("heel", FOOT)): st(k, {**R, **h}, 8, leg(93, 96, 5), leg(0, 6, 6), {**ON, **KNEE, **floor("bow", **HERE)}, SOLES, SIDES, [None, None], [.048, .885, .130], **SAFE)
    st("lean", {**R, **BALL}, 17, leg(104, 104, 30), leg(-2, 8, 20, 12), {**ON, **KNEE, **floor("lean", **TIP, heel_l=[W, .024, None])}, ("sole_r", "toes_l"), SIDES, [None, None], [.006, .897, .213], **{**SAFE, "margin": 1})
    st("tip", {**R, **BALL}, 22, leg(108, 108, 34), leg(0, 10, 4, 32), {**ON, **KNEE, **floor("tip", **TIP, heel_l=[W, None, None])}, ("sole_r", "toes_l"), SIDES, [None, None], [-.05, .923, .273], **{**SAFE, "margin": 1})
    st("press", {**R, **BALL}, 20, leg(106, 106, 32), leg(-1, 9, 12, 22), {**ON, **KNEE, **floor("press", **TIP, heel_l=[W, .062, None])}, ("sole_r", "toes_l"), SIDES, [None, None], [-.026, .909, .243], **{**SAFE, "margin": 1})
    for k, h, y in (("off", R, 0), ("set", {**R, **BALL}, 0), ("free", R, .012)): st(k, h, 22.5, leg(104, 104, 34), leg(-6, 8, -28, 48), {**ON, **KNEE, **floor("off", ball_l=[B, y, O + .137], heel_l=[W, None, None])}, ("sole_r", "toes_l"), SIDES, [-.057 if k == "free" else -.058, Z + (.165 if k == "free" else .10)], within={"root": 3}, **{**SAFE, "margin": 2})
    G[n + "set"] = {"same": n + "off"}
    st("rise", R, 23, leg(82, 90, 14), leg(-4, 16, -30, 30), {**ON, **KNEE, "ball_l": [B, .16, O + .13], "heel_l": [W, None, None]}, ("sole_r",), SIDES, [-.09, Z + .05], [None, 1.06, None], **SAFE)
    st("high", RUP, 13, leg(46, 52, 9), leg(18, 62, -8), {**ON, **KNEE, "ball_l": [B, .50, O + .15], "knee_l": [.11, None, None]}, ("sole_r",), SIDES, [-.095, Z + .06], [None, 1.20, None], **SAFE)
    st("near", RUP, 5, leg(14, 16, 3), leg(50, 78, -2), {**ON, **at("l", T + .075, Z - .09)}, SOLES, SIDES, [-.095, Z + .07], [None, 1.30, None], **SAFE)
    BOTHON = {**RUP, **FOOT}
    for k, h in (("both", BOTHON), ("lone", RUP)): st(k, h, 1, S0, S0, {**ON, **at("l", T, Z)}, SOLES, SIDES, [-.085, Z + .07], straight="rl")
    st("top", BOTHON, 1, S0, S0, {**ON, **at("l", T, Z)}, SOLES, SIDES, [0, Z + .07], straight="rl")
    out = [(0, "low"), (.3, "low"), (.55, "bow", 1), (.8, "lean", 1), (.93, "press", 1), (1.07, "tip", 1), (1.3, "off"), (1.4, "free"), (1.75, "rise", 1), (2.1, "high", 1), (2.45, "near", 1), (2.8, "both"), (3.1, "top")]; end, rest = 3.1, .5
    down = [(round(2 * end + rest - t, 2), {"both": "lone", "off": "set", "bow": "heel"}.get(p, p), *w) for t, p, *w in out[::-1]]  # a foot is let go at a key where it still stands, and held from the key where it stands again
    clip("bodyweight_step_up", [(t, n + p, *w) for t, p, *w in out + down[:-1]], end + rest / 2, loop=True, setup="b7l_step")

    # ---- lateral lunge: a wide step to the right, the hips go back over that foot, the left leg stays straight; then the same to the left
    n = "lateral_lunge_"; ONL = {"heel_l": PIN, "ball_l": PIN, "b7l_over_l": PIN}; ALLFOUR = {"heel_l": PIN, "ball_l": PIN, "ball_r": PIN}; X = .66
    lay = at("l", 0, 0); home = at("r", 0, 0); far = {**at("r", 0, 0, (X, X + .03)), "ball_r": [-X - .03, 0, .1345]}
    def lat(k, hold, *a, **kw): key(n + k + "_r", hold, *a, **{"soles": 250, **kw}); other(n + k)
    key(n + "stand", FEET, 1, S0, S0, {**lay, **home}, SOLES, (0, .20), [0, .07], straight="rl", soles=250)
    for k, h in (("go", {**ONL, "heel_r": PIN, "ball_r": PIN}), ): lat(k, h, 1, S0, S0, {**lay, **home}, SOLES, (0, .20), [0, .07], straight="rl")
    lat("shift", ONL, 1, S0, S0, {**lay, **home}, SOLES, (0, .20), [.09, .07], straight="rl")
    lat("off", ONL, 1, leg(12, 20, 2, ab=-4), S0, {**lay, **at("r", .03, 0)}, SOLES, (4, .20), [.09, .07], straight="l")
    lat("lift", ONL, 2, leg(24, 38, 2, ab=8), S0, {**lay, **at("r", .11, -.01)}, SOLES, (10, .20), [.09, .07], straight="l")
    lat("reach", ONL, 5, leg(20, 22, 2, ab=28), leg(8, 7, 4), {**lay, **at("r", .09, 0, (.42, .44))}, ("sole_l",), (22, .20), [.04, .07], straight="rl")
    lat("near", ONL, 9, leg(20, 8, 4, ab=38), leg(34, 32, 12, ab=8), {**lay, **at("r", .05, 0, (X - .01, X + .015))}, ("sole_l",), (34, .18), [None, .07], [-.09, None, -.04], **SAFE)
    for k, h in (("land", ALLFOUR), ("push", ONL)): lat(k, h, 11, leg(24, 10, 6, ab=36), leg(32, 28, 10, ab=10), {**lay, **far}, SOLES, (40, .16), [None, .07], [-.13, None, -.05], **SAFE)
    lat("q0", ALLFOUR, 15, leg(39, 29, 14, ab=27), leg(28, 17, 8, ab=20), {**lay, **far}, SOLES, (46, .14), [None, .07], [-.25, None, -.065], **SAFE)
    for k, a, b, c, ab, root, hips, lean, up in (("q1", 54, 46, 22, 28, 19, [-.36, None, -.08], 18, 52), ("half", 76, 68, 32, 33, 28, [-.43, None, -.15], 27, 68)):
        lat(k, ALLFOUR, root, leg(a, b, 14, ab=18), leg(c, 5, 6, ab=ab), {**lay, **far, "knee_r": [-X + {"q1": .12, "half": .09}[k], None, None]}, SOLES, (up, .12), [None, .07], hips, lean=lean, straight="l", within={"shin_l": 4}, **SAFE)
    lat("low", ALLFOUR, 38, leg(100, 90, 16, ab=16), leg(42, 5, 6, ab=38), {**lay, **far, "knee_r": [-X + .07, None, None]}, SOLES, (84, .10), [None, .075], [-.45, None, -.245], lean=42, straight="l", within={"shin_l": 4}, **SAFE)
    one = [(.3, "go"), (.8, "shift"), (.97, "off", 1), (1.15, "lift"), (1.5, "reach", 1), (1.8, "near", 1), (1.97, "land"), (2.16, "q0", 1), (2.35, "q1", 1), (2.6, "half", 1), (2.97, "low")]
    side = one + [(round(6.14 - t, 2), {"land": "push"}.get(p, p), *w) for t, p, *w in one[::-1]]
    clip("lateral_lunge", [(0, n + "stand")] + [(round(t + d, 2), f"{n}{p}_{x}", *w) for d, x in ((0, "r"), (5.84, "l")) for t, p, *w in side if d == 0 or t > .3], 3.07, loop=True, nopin=True)

    # ---- incline curl, one arm after the other: the bench of the curl with both arms
    n = "alternate_incline_curl_"; BASE = P["incline_low"]["angles"]
    pose(n + "low", "bar_grip", BASE, setup="seat", hold=SIT, reach=["thigh"])
    for x in "rl":
        pose(n + x, n + "low", {f"forearm_{x}": {"flexion": 114}, f"upper_arm_{x}": {"flexion": 2, "abduction": 17, "rotation": 20}})
        pose(n + "mid_" + x, n + "low", {f"forearm_{x}": {"flexion": 55}, f"upper_arm_{x}": {"flexion": 1, "abduction": 7, "rotation": 8}})
    cur = [(.3, "low"), (1.0, "mid_", 1), (1.6, ""), (1.9, ""), (2.7, "mid_", 1), (3.4, "low")]
    clip(n[:-1], [(0, n + "low")] + [(round(t + d, 2), n + (p if p == "low" else p + x), *w) for d, x in ((0, "r"), (3.4, "l")) for t, p, *w in cur], 1.75, BOTH, loop=True, setup="seat")
    M[n[:-1]].update(slopes=[{**LEAN[0], "tilt": -58}])

    # ---- around the world: on the flat bench, palms up, the nearly straight arms sweep level with the body from the thighs to beyond the head
    n = "dumbbell_around_the_world_"
    for k, turn, y, bend in (("low", 32, .02, 14), ("q1", 62, .03, 14), ("mid", 92, .04, 14), ("q3", 124, .10, 14), ("top", 166, .22, 16)):
        a = radians(turn); d = [sin(a), y, cos(a)]; f = radians(turn + (4 if k != "top" else 14)); e = [sin(f), y + .24, cos(f)]
        pose(n + k, "bar_grip", {**LIE, "upper_arm": {"flexion": 8, "abduction": turn, "rotation": 10}, "forearm": {"flexion": bend}, "radius": {"supination": -15}, "scapula": {"protraction": -4}}, setup="long_bench", hold={"mid_back": on, **FEET}, reach=["thigh"])
        arms(n + k, d, e, [0, 1, 0], **SAFE, within={"forearm": 8, "hand": 14})
    path = [(.3, "low"), (.9, "q1", 1), (1.5, "mid", 1), (2.1, "q3", 1), (2.7, "top"), (3.0, "top")]
    clip(n[:-1], [(0, n + "low")] + [(t, n + k, *w) for t, k, *w in path], 2.85, BOTH, setup="long_bench")

    # ---- bird dog row: left hand and right knee on the bench, the left leg straight back; the right arm rows
    # Trunk, legs and the supporting arm were fitted once (left hand 8.5 cm to the left of the middle of the bench, right knee 6 cm to the right, the weight between them) and stay; only the right arm is solved.
    n = "bird_dog_row_"; bench("b7l_row", .90, 1.32, x=-.066)
    STILL = {**fingers("r", GRIP), **fingers("l", FLAT), "root": {"flexion": 82.57, "side_bend": -4.35}, **NOD(-3), "thigh_r": {"flexion": 82.63, "abduction": 1.1}, "shin_r": {"flexion": 89.39, "rotation": -23.85}, "foot_r": {"dorsiflexion": -56.35}, "toes_r": {"extension": -32},
             "thigh_l": {"flexion": -5.63}, "shin_l": {"flexion": 3}, "foot_l": {"dorsiflexion": -10}, "upper_arm_l": {"flexion": 76.73, "abduction": -9.59, "rotation": -14.4}, "forearm_l": {"flexion": 7}, "radius_l": {"supination": -166.27}, "hand_l": {"flexion": -79.54, "deviation": -16.48}}
    for k, arm, elbow, ua, fa, pro in (("low", {"flexion": 83, "abduction": 0, "rotation": -10}, 4, [-.16, -1, .0], [-.12, -1, .05], 8), ("mid", {"flexion": 40, "abduction": 10}, 46, [-.20, -.70, -.72], [-.06, -1, .06], 0), ("top", {"flexion": -14, "abduction": 12}, 88, [-.20, .12, -1], [-.03, -1, .04], -11)):
        pose(n + k, None, {**STILL, "upper_arm_r": arm, "forearm_r": {"flexion": elbow}, "radius_r": {"supination": -80}, "scapula_r": {"protraction": pro}}, setup="b7l_row", hold={"flat_palm_l": on, "knee_r": on, "toes_r": on}, reach=[])
        G[n + k] = {"free": {f"{j}_r": v for j, v in ARMS.items()}, "spread": .03, "palms": 25, "bones": 50, **SAFE, "faces": {"palm_face": [1, 0, 0]}, "bone": {"upper_arm_r>forearm_r": ua, "forearm_r>hand_r": fa}}
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.9, n + "mid", 1), (1.5, n + "top"), (2.3, n + "top"), (3.0, n + "mid", 1), (3.7, n + "low")], 1.9, ["r"], loop=True, setup="b7l_row")
