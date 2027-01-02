"""Bodyweight work: walking lunge, 3/4 sit-up, archer push-up, burpee."""
from math import cos, radians, sin

def add(L):
    P, C, G = (L[k] for k in ("P", "C", "G"))
    pose, clip = L["pose"], L["clip"]
    FLAT, FEET, ARMS, UP, fl, PALMS, S = (L[k] for k in ("FLAT", "FEET", "ARMS", "UP", "fl", "PALMS", "S"))
    PIN = {"pin": True}; flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}
    def other(n, m, hold=None):
        """Pose m is pose n with left and right changed over."""
        turn = lambda j, v: v if j[-2:] in ("_r", "_l") else {k: x if k == "flexion" or j not in ("root", "neck") and j[:5] != "spine" else -x for k, x in v.items()}
        P[m] = {**P[n], "angles": S({flip(j): turn(j, v) for j, v in P[n]["angles"].items()}), "hold": hold or {flip(k): v for k, v in P[n]["hold"].items()}}; G[m] = {"mirror": n}

    # ---- walking lunge: a step with the right foot, then the left comes through without a stop, then the right comes up beside it.
    # The places are those of the step from one foot to the next: the foot that stands is at 0, the next at FAR.
    i = "bodyweight_walking_lunge"; W, B, FAR = .09, .105, .88; FLOORED = [0, 1, -.0145]; TIP = ("sole_r", "toes_l")
    TOE, BALLS = {"ball_l": PIN}, {"ball_l": PIN, "ball_r": PIN}; ON = {"heel_l": PIN, "ball_l": PIN}
    leg = lambda a, b, c, t=0: {"thigh": {"flexion": a, "abduction": 1, "rotation": 4}, "shin": {"flexion": b}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    at = lambda x, heel, ball: {f"{k}_{x}": [None if p[0] is None else (-1 if x == "r" else 1) * p[0], *p[1:]] for k, p in (("heel", heel), ("ball", ball))}
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    def step(n, hold, right, left, root, points, flat, com, hips=None, lean=0, straight="", within={}, **more):
        n = f"{i}_{n}"
        pose(n, None, {**FLAT, "upper_arm": {"flexion": 2, "abduction": 8}, "forearm": {"flexion": 8}, "radius": {"supination": -85}, "root": {"flexion": root}, **{f"{j}_r": v for j, v in right.items()}, **{f"{j}_l": v for j, v in left.items()}}, hold=hold, reach=[])
        G[n] = {"spread": .03, "bones": 50, "soles": 40, "palms": 15, "free": {**ARMS, **ONE("r"), **ONE("l"), **{f"shin_{x}": ["flexion"] for x in straight}, **{t: ["extension"] for t in ("toes_l", "toes_r") if t in flat}, "root": ["flexion", "side_bend"]},
                "within": {"foot": 36, "shin": 30, "thigh": 30, "root": 6, "forearm": 6, **within}, "spots": {"hipmid": ["pelvis", [0, 0, 0]]}, "points": {**points, **({"hipmid": hips} if hips else {})},
                "faces": {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0], **{k: FLOORED if k[:4] == "sole" else UP for k in flat}}, "bone": {**two("upper_arm", "hand", .20, -1, .05), "spine_01>neck_01": [0, 1, lean]}, "com": com, **more}
    S0 = leg(4, 4, 1); SOLES = ("sole_r", "sole_l"); SAFE = {"limits": .5, "margin": 5}; TRACK = {"knee_r": [-.082, None, None], "knee_l": [.068, None, None]}
    again = lambda a, b, hold: (P.__setitem__(f"{i}_{a}", {**P[f"{i}_{b}"], "hold": hold}), G.__setitem__(f"{i}_{a}", {"same": f"{i}_{b}"}))
    lay = at("l", (W, .002, 0), (B, 0, .137)); beside = {**lay, **at("r", (W, .002, 0), (B, 0, .137))}; ahead = {**at("r", (W, .002, FAR), (B, 0, FAR + .137)), "ball_l": [B, 0, .137]}
    step("stand", FEET, S0, S0, 1, beside, SOLES, [0, .07], straight="rl"); again("go", "stand", TOE)
    step("shift", TOE, S0, S0, 1, beside, SOLES, [.09, .08], straight="rl")
    step("peel", TOE, leg(20, 34, -12, 34), S0, 1, {**lay, **at("r", (W, .13, .02), (B, .08, .14))}, ("sole_l",), [.10, .08], straight="l")
    step("lift", TOE, leg(42, 62, 0), leg(4, 8, 1), 1, {**lay, **at("r", (W, .13, .14), (B, None, None))}, ("sole_l",), [.10, .10], straight="l")
    step("reach", TOE, leg(48, 28, 2), leg(-6, 12, 16), 2, {**lay, **at("r", (W, .09, .66), (B, None, None))}, ("sole_l",), [.04, .24], straight="rl")
    step("over", TOE, leg(50, 28, -4), leg(-14, 18, 22, 20), 2, {**ahead, "heel_l": [W, .035, None], "heel_r": [-W, .045, FAR - .01], "ball_r": [-B, .08, None]}, ("toes_l",), [0, .40], [0, .825, .40])
    step("land", BALLS, leg(50, 32, -10), leg(-18, 22, 12, 40), 2, {**ahead, "heel_l": [W, .05, None]}, TIP, [0, .50], [0, .80, .47])
    for m, a, b, c, d, hips, up in (("q1", 62, 50, -16, 38, [0, .74, .47], .085), ("half", 74, 68, -12, 58, [0, .67, .47], .115), ("q3", 86, 84, -7, 76, [0, .59, .465], .135)):
        step(m, BALLS, leg(a, b, 0), leg(c, d, 18, 50), 3, {**ahead, **TRACK, "heel_l": [W, up, None], **({"knee_l": [.055, None, None]} if m == "q1" else {})}, TIP, [0, None], hips, lean=.05, **SAFE)
    step("low", BALLS, leg(96, 92, 2), leg(-3, 90, 22, 65), 5, {**ahead, **TRACK, "heel_l": [W, None, None], "knee_l": [.085, .075, None]}, TIP, [0, None], [0, None, .46], lean=.10, **SAFE)
    # up and over the front foot: the hips rise and go forward together until the rear foot comes off
    for m, a, b, c, d, hips, heel, lean in (("u1", 88, 86, -8, 74, [0, .60, .52], .15, .10), ("u2", 74, 68, -14, 54, [0, .69, .59], .16, .11), ("u3", 56, 48, -20, 34, [0, .78, .675], .155, .10)):
        step(m, {"ball_r": PIN}, leg(a, b, 6), leg(c, d, 10, 55), 5, {**ahead, **TRACK, "heel_l": [W, heel, None]}, TIP, [-.02, None], hips, lean=lean, limits=2, margin=8)
    step("leave", {"ball_r": PIN}, leg(42, 36, 10), leg(-14, 50, -10, 30), 5, {**at("r", (W, .002, FAR), (B, 0, FAR + .137)), "ball_l": [B + .005, .07, .15]}, ("sole_r",), [-.06, None], [-.02, .835, .755], lean=.08, within={"shin_l": 20}, limits=2, margin=8)
    step("swing", {"ball_r": PIN}, leg(20, 18, 6), leg(6, 70, 4, 14), 3, {**at("r", (W, .002, FAR), (B, 0, FAR + .137)), "ball_l": [B + .035, .16, .47], "knee_l": [B + .03, None, None]}, ("sole_r",), [-.09, FAR + .04], [-.04, .89, .87], lean=.05, limits=2, margin=8)
    step("past", {"ball_r": PIN}, leg(6, 8, 2), leg(50, 76, 14, 4), 1, {**at("r", (W, .002, FAR), (B, 0, FAR + .137)), "heel_l": [W + .035, .20, FAR - .02], "ball_l": [B + .03, .17, None], "knee_l": [B + .02, None, None]}, ("sole_r",), [-.10, FAR + .09], straight="r", lean=.02, limits=2, margin=8)
    again("push", "low", {"ball_r": PIN})  # both feet are still down; the rear one is let go here, because a hold can only change where the movement stops
    for m in ("push", "reach", "over", "land", "q1", "half", "q3", "low", "u1", "u2", "u3", "leave", "swing", "past", "peel", "shift", "stand"): other(f"{i}_{m}", f"{i}_l_{m}", {"heel_l": PIN, "ball_l": PIN} if m == "stand" else None)
    G[f"{i}_l_push"] = {"mirror": f"{i}_low"}
    down = [("land",), ("q1", 1), ("half", 1), ("q3", 1), ("low",)]; rise = [("u1", 1), ("u2", 1), ("u3", 1), ("leave", 1), ("swing", 1), ("past", 1)]
    keys = [(0, "stand"), (.3, "go"), (.75, "shift"), (.95, "peel", 1), (1.2, "lift", 1), (1.5, "reach", 1), (1.73, "over", 1)]
    def row(t, names, gaps, x=""):
        for (n, *w), d in zip(names, gaps): t += d; keys.append((round(t, 2), x + n, *w))
        return t
    D, R = (.14, .2, .2, .2, .25), (.25, .2, .2, .16, .2, .2)
    t = row(1.73, [*down, ("push",)], (*D, .15)); mid = t - .08; t = row(t, rise, R); t = row(t, [("reach", 1), ("over", 1), *down, ("push",)], (.28, .22, *D, .15), "l_"); t = row(t, rise, R, "l_"); t = row(t, [("peel", 1), ("shift",), ("stand",), ("stand",)], (.25, .22, .4, .2), "")
    # the last foot to come up is the right one again, standing on the left
    clip(i, [(t, f"{i}_{n}", *w) for t, n, *w in keys], round(mid, 2), loop=True, nopin=True)
    P[f"{i}_end"] = {**P[f"{i}_stand"], "hold": ON}; G[f"{i}_end"] = {"same": f"{i}_stand"}; C[i]["keys"][-2:] = [(a, f"{i}_end") for a, *_ in C[i]["keys"][-2:]]

    # ---- 3/4 sit-up: the poses of the sit-up; from upright the trunk goes only three quarters of the way down and comes up again
    i = "three_quarter_sit_up"; names = ("low", "off", "q1", "q2", "mid", "q3", "top")
    def take(a, b):
        P[b] = dict(P[a]); g = dict(G[a])
        if "like" in g: g["like"] = [f"{i}_low", g["like"][1]]
        G[b] = g
    for n in names: take(f"part_sit_up_{n}", f"{i}_{n}")
    n = f"{i}_part"; A, Z = (P[f"{i}_{k}"]["angles"] for k in ("q1", "q2")); u = .1  # between two poses of the sit-up
    P[n] = {**P[f"{i}_q2"], "angles": {j: {k: round(A[j].get(k, 0) + (v - A[j].get(k, 0)) * u, 2) for k, v in d.items()} for j, d in Z.items()}}
    a, b = G[f"{i}_q1"], G[f"{i}_q2"]; mix = lambda p, q: {k: [x if x is None else x + (y - x) * u for x, y in zip(p[k], q[k])] for k in q}
    G[n] = {**b, "meet": mix(a["meet"], b["meet"]), "bone": mix(a["bone"], b["bone"])}
    up = [(.35, "q2", 1), (.65, "mid", 1), (1.0, "q3", 1), (1.45, "top"), (1.75, "top")]; down = [(.5, "q3", 1), (.9, "mid", 1), (1.25, "q2", 1)]
    keys = [(0, "low"), (.3, "low"), (.6, "off", 1), (.9, "q1", 1), *[(.85 + t, *w) for t, *w in up]]; t = keys[-1][0]
    keys += [(t + d, *w) for d, *w in down] + [(t + 1.7, "part"), (t + 2.0, "part")]; m = t + 1.85; t += 2.0
    keys += [(t + d, *w) for d, *w in up]; t = keys[-1][0]; keys += [(t + d, *w) for d, *w in down] + [(t + 1.65, "q1", 1), (t + 2.05, "off", 1), (t + 2.5, "low")]
    clip(i, [(round(t, 2), f"{i}_{k}", *w) for t, k, *w in keys], round(m, 2), loop=True, nopin=True)

    # ---- archer push-up: the hands wide apart; the chest goes down to one hand while the other arm stays straight, then to the other
    i = "archer_push_up"; X, FX, YAW = .44, .15, 39; top = f"{i}_top"; c, s = cos(radians(YAW)), sin(radians(YAW))
    FINGERS = two("hand", "middle_01", s, .04, c); TURN = {"root": ["flexion", "side_bend", "rotation"]}
    HANDTIPS = {f"{k}_{x}": [f"{j}_{x}", [0, 0, 0]] for k, j in (("tip", "middle_01"), ("end", "middle_03")) for x in "rl"}  # a second place on each hand, the same in every key, so that a hand on the floor does not turn
    def archer(n, root, chest, right, left, bone, feet, straight):
        pose(f"{i}_{n}", None, S({**FLAT, "root": {"flexion": root}, "neck": {"flexion": -6}, "thigh": {"flexion": 0, "abduction": 5, "rotation": -26}, "shin": {"flexion": 2}, "toes": {"extension": 60}, "foot": {"dorsiflexion": feet, "inversion": 20},
             **{f"{j}_{x}": v for x, (a, abd, rot, e, sup) in (("r", right), ("l", left)) for j, v in {"upper_arm": {"flexion": a, "abduction": abd, "rotation": rot}, "forearm": {"flexion": e}, "radius": {"supination": sup}, "hand": {"flexion": -75}}.items()}}), hold={"flat_palm": fl, "ball": fl})
        G[f"{i}_{n}"] = {"free": {**ARMS, "hand": ["flexion", "deviation"], "scapula": ["protraction", "upward"], **TURN, "thigh": ["flexion", "abduction", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "spread": .04, "palms": 50, "soles": 40, "bones": 30, "faces": {**PALMS, "toes_r": UP, "toes_l": UP}, "floor": 1, "limits": 3, "margin": 4 if n in ("top", "r") else 8, "sink": 4,
            "spots": {"chest": ["spine_05", [0, -.108, .172]], "middle": ["pelvis", [0, 0, 0]], **HANDTIPS}, "within": {"root": 14, "toes": 25, "foot": 18, "thigh": 22, "scapula": 12,  **{f"forearm_{x}": 5 if x in straight else 40 for x in "rl"}}, "bone": {**FINGERS, **bone},
            **({"even": True, "points": {**side("flat_palm", X, .006, 0), **side("ball", FX, .002, None), **side("tip", None, .027, None), **side("end", None, .015, None)}} if n == "top" else {"like": [top, ["ball_r", "ball_l", "flat_palm_r", "flat_palm_l", *HANDTIPS]], "points": {"chest": chest}})}
    archer("top", 68, None, (68, 20, -30, 4, -120), (68, 20, -30, 4, -120), {**two("upper_arm", "hand", .46, -1, .17), "spine_01>neck_01": [0, .14, 1]}, 14, "rl")
    archer("r_hi", 74, [-.045, .32, None], (52, 30, -10, 32, -130), (70, 35, -24, 4, -115), {"upper_arm_r>forearm_r": [-.3, -.85, -.5]}, 17, "l")
    archer("r_mid", 78, [-.09, .24, None], (40, 40, -30, 50, -120), (70, 45, -30, 4, -120), {"upper_arm_r>forearm_r": [-.18, -.6, -.8]}, 20, "l")
    archer("r_low", 82, [-.13, .175, None], (22, 40, -30, 74, -120), (73, 58, -30, 4, -120), {"upper_arm_r>forearm_r": [-.12, -.18, -.9]}, 23, "l")
    archer("r", 85, [-.155, .11, None], (5, 40, -30, 95, -120), (75, 70, -30, 4, -120), {"upper_arm_r>forearm_r": [-.06, .2, -1]}, 25, "l")
    for k in ("r_hi", "r_mid", "r_low", "r"): other(f"{i}_{k}", f"{i}_{k.replace('r', 'l', 1)}")
    for k in [k for k in P if k.startswith(f"{i}_")]: P[k] |= {"hold": {"flat_palm_r": PIN, "flat_palm_l": PIN, "ball": fl}}  # the hands stay where the first key put them
    half = lambda x, t: [(t + .35, f"{i}_{x}_hi", 1), (t + .65, f"{i}_{x}_mid", 1), (t + .95, f"{i}_{x}_low", 1), (t + 1.4, f"{i}_{x}"), (t + 1.65, f"{i}_{x}"), (t + 2.0, f"{i}_{x}_low", 1), (t + 2.35, f"{i}_{x}_mid", 1), (t + 2.65, f"{i}_{x}_hi", 1), (t + 3.0, top)]
    clip(i, [(0, top), (.2, top), *half("r", .2), (3.4, top), *half("l", 3.4)], 1.72, loop=True)

    # ---- what the burpee needs besides
    CHEST = {"chest": ["spine_05", [0, -.108, .172]]}; TOES = {"toes_r": UP, "toes_l": UP}; SOLES = {"sole_r": UP, "sole_l": UP}; INWARD = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    HANDTIPS = {f"{k}_{x}": [f"{j}_{x}", [0, 0, 0]] for k, j in (("tip", "middle_01"), ("end", "middle_03")) for x in "rl"}  # further places on each hand, the same in the whole push-up, so that a hand on the floor does not turn
    ROOT = {"root": ["flexion"]}; ARM = {**ARMS, "hand": ["flexion", "deviation"]}; AIR = {"b3move_air_a": {"anchor": "b3move_air_b"}, "b3move_air_b": {"anchor": "b3move_air_a"}}  # in the air, as in the jumping jack

    # ---- burpee: stand, squat with the hands on the floor, both feet jump back to a plank, chest down and up, the feet jump in, a jump with the arms overhead, stand
    i = "burpee"; W, B, X, Z = .17, .215, .205, .42; REARZ = Z - 1.295  # heels and balls apart, hands apart and in front of the heels, the balls of the feet in the plank
    FEETPIN = {"heel": fl, **{f"ball_{x}": PIN for x in "rl"}}; TIPS = {f"ball_{x}": PIN for x in "rl"}; ONHANDS = {f"flat_palm_{x}": PIN for x in "rl"}; MIDDLE = {"middle": ["pelvis", [0, 0, 0]]}; PRESS = {"flat_palm": fl, **TIPS}  # in the push-up the hands only rest on the floor, as in the push-up by itself
    thighs = lambda x, y: two("thigh", "shin", x, y, 1)  # which way the thighs point: out over the feet
    stance = {**side("heel", W, .002, 0), **side("ball", B, 0, .1315)}; WRISTS = side("flat_palm", X, 0, Z)
    bent = lambda hold: {} if "flat_palm" in hold and "heel" not in hold else {"reach": []}  # no limb bends by itself, except in the push-up
    def key(n, angles, hold, points, faces=None, within={}, free={}, spots={}, **goal):
        if angles: pose(f"{i}_{n}", None, {**FLAT, **angles})
        P[f"{i}_{n}"] |= {"hold": hold, **bent(hold)}
        G[f"{i}_{n}"] = {"free": {**ARM, **ROOT, "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"], **free}, "spread": .05, "palms": 25, "soles": 40, "bones": 40, "limits": 1, "margin": 3, "even": True, "spots": {**MIDDLE, **CHEST, **HANDTIPS, **spots}, "within": {"root": 12, "thigh": 30, "shin": 25, "forearm": 20, **within}, "faces": faces or {}, "points": points, **goal}
        if "flat_palm_r" in points and "chest" not in points: G[f"{i}_{n}"]["bone"] = {**goal.get("bone", {}), **two("hand", "middle_01", -.12, .05, 1)}  # the fingers point forward in every key, so that the hands do not turn on the floor
    again = lambda a, b, hold: (P.__setitem__(f"{i}_{a}", {**{k: v for k, v in P[f"{i}_{b}"].items() if k != "reach"}, "hold": hold, **bent(hold)}), G.__setitem__(f"{i}_{a}", {"same": f"{i}_{b}"}))
    legs = lambda a, b, c, t=0, ab=6, rot=10, turn=0: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b, "rotation": turn}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    reaching = lambda f, ab=5, e=5: {"upper_arm": {"flexion": f, "abduction": ab}, "forearm": {"flexion": e}, "radius": {"supination": -85}}
    FLOORED = {"upper_arm": {"flexion": 88, "abduction": 0, "rotation": -30}, "forearm": {"flexion": 6}, "radius": {"supination": -135}, "hand": {"flexion": -88}}; TOEBEND = {"toes": ["extension"]}
    key("stand", {"root": {"flexion": 1}, **legs(4, 4, 1), **reaching(2, 6)}, L["FEET"], stance, {**SOLES, **INWARD}, {"forearm": 5}, com=[None, .07], bone={**two("upper_arm", "hand", .17, -1, .04), "spine_01>neck_01": [0, 1, 0]}); again("go", "stand", FEETPIN)
    key("bend", {"root": {"flexion": 48}, "neck": {"flexion": -10}, **legs(98, 84, 32, ab=20, rot=17, turn=-16), **reaching(62, 4, 12), "radius": {"supination": -125}, "hand": {"flexion": -40}}, FEETPIN, stance, SOLES, com=[None, .09], bone={**thighs(.26, -.85), **two("upper_arm", "hand", .10, -1, .25), "spine_01>neck_01": [0, .9, 1]})
    for n, root, hip, knee, arm in (("dip", 12, 26, 26, 18), ("sink", 32, 66, 58, 42)):
        key(n, {"root": {"flexion": root}, **legs(hip, knee, 12 if n == "dip" else 22, ab=10, rot=12, turn=-8), **reaching(arm, 5, 10), "radius": {"supination": -105}}, FEETPIN, stance, SOLES, com=[None, .08], bone={**thighs(.24, -2 if n == "dip" else -1.3), **two("upper_arm", "hand", .14, -1, .10), "spine_01>neck_01": [0, 1, .2 if n == "dip" else .6]})
    ROUND = {k: v for k, v in L["back"](38).items()}
    key("squat", {"root": {"flexion": 78}, **L["back"](14), "neck": {"flexion": -14}, **legs(134, 96, 30, ab=18, rot=8, turn=-22), **FLOORED}, {**FEETPIN, "flat_palm": fl}, {**stance, **side("heel", W, -.001, 0), **side("ball", B, .004, .1315), **side("flat_palm", X, .003, Z), "middle": [0, .62, None], **side("knee", .165, None, None)}, {**SOLES, **PALMS}, {"forearm": 16, "root": 20, "thigh": 40}, trunk=.3, clear=24, bones=10, soles=80, limits=.7, spread=.02); again("leave", "squat", ONHANDS)
    plank = {"root": {"flexion": 71}, "neck": {"flexion": -6}, **legs(0, 2, 13, 58, 4, -18), **FLOORED, "upper_arm": {"flexion": 71, "abduction": 0, "rotation": -30}, "forearm": {"flexion": 2}}
    rear = {**side("ball", .12, .002, REARZ), **WRISTS}
    key("plank", plank, PRESS, {**rear, **side("tip", None, .024, None), **side("end", None, .012, None)}, {**PALMS, **TOES}, {"forearm": 5, "thigh": 12}, TOEBEND, floor=.5, sink=4, bone=two("upper_arm", "hand", .0, -1, 0)); again("plank_go", "plank", ONHANDS); again("plank_land", "plank", {"flat_palm": fl, "ball": fl})
    for n, root, th, sh, ft, tt, ab, bx, by, bz, hip in (("air_0", 88, 126, 92, 20, 20, 18, .215, .055, .131, (.63, -.11)), ("air_a", 90, 116, 104, 0, 15, 12, .16, .10, -.13, (.66, -.07)), ("air_b", 86, 86, 88, -4, 20, 8, .14, .12, -.54, (.57, -.07)), ("air_c", 76, 16, 26, 20, 46, 4, .125, .05, -.85, (.45, -.07))):
        key(n, {"root": {"flexion": root}, **(ROUND if th > 99 else {}), "neck": {"flexion": -8}, **legs(th, sh, ft, tt, ab, 5), **FLOORED, "upper_arm": {"flexion": root, "abduction": 0, "rotation": -30}}, ONHANDS, {**WRISTS, **side("ball", bx, by, bz), "middle": [0, *hip]}, {**PALMS, **TOES} if n == "air_c" else PALMS, {"root": 16, "forearm": 14, "shin": 20, "thigh": 20, "foot": 15, "toes": 15}, TOEBEND, floor=.5, sink=2, limits=2, margin=6)
    for n, root, arm, abd, bend, foot, chest, line in (("half", 79, 32, 10, 58, 20, .19, (.35, -.5, -.85)), ("low", 87, 0, 16, 100, 26, .035, (.38, .22, -1))):
        key(n, {**plank, "root": {"flexion": root}, **legs(0, 2, foot, 60, 4, -18), "upper_arm": {"flexion": arm, "abduction": abd, "rotation": -30}, "forearm": {"flexion": bend}}, PRESS, {**rear, "chest": [None, chest, None]}, {**PALMS, **TOES}, {"forearm": 40, "thigh": 6, "shin": 4}, TOEBEND, floor=.5, sink=4, limits=3, like=[f"{i}_plank", [*HANDTIPS]], **({"margin": 5} if n == "half" else {}), bone=two("upper_arm", "forearm", *line))
    again("in", "squat", {**L["FEET"], **ONHANDS}); again("up", "squat", TIPS)
    key("rise", {"root": {"flexion": 24}, **legs(60, 62, 28, ab=18, rot=17, turn=-14), **reaching(60, 6, 20)}, TIPS, {**stance, **side("heel", W, .010, 0)}, SOLES, com=[None, .12], margin=6, limits=2, bone={**thighs(.22, -1.35), **two("upper_arm", "hand", .15, -.6, 1), "spine_01>neck_01": [0, 1, .42]})
    key("drive", {"root": {"flexion": 11}, **legs(30, 34, -2, 10, ab=8, rot=8, turn=-3), **reaching(100, 6, 18)}, TIPS, {**side("ball", B + .008, 0, .1315), **side("heel", W, .035, None)}, TOES, {"toes": 15}, TOEBEND, com=[None, .13], weigh=3, bone={**thighs(.13, -2.2), **two("upper_arm", "hand", .15, .1, 1), "spine_01>neck_01": [0, 1, .19]})
    key("off", {"root": {"flexion": 2}, **legs(6, 11, -32, 34), **reaching(140, 6, 14)}, AIR, side("ball", B, 0, .1315), TOES, free=TOEBEND, com=[None, .13], weigh=4, bone={**two("upper_arm", "hand", .15, .8, .6), "spine_01>neck_01": [0, 1, .03]})
    pose(f"{i}_high", None, {**FLAT, "root": {"flexion": 0}, "neck": {"flexion": -4}, **legs(5, 12, -38, 5, 6), **reaching(170, 6, 6)})  # without a hold: in the air
    key("land", {"root": {"flexion": 8}, **legs(28, 36, 6, ab=8), **reaching(120, 10, 14)}, FEETPIN, stance, SOLES, com=[None, .131], weigh=4, bone={**thighs(.3, -2.2), **two("upper_arm", "hand", .25, .45, 1)})
    key("give", {"root": {"flexion": 20}, **legs(58, 64, 26, ab=18, rot=17, turn=-14), **reaching(50, 10, 14)}, FEETPIN, stance, SOLES, com=[None, .09], bone={**thighs(.28, -1.25), **two("upper_arm", "hand", .22, -1, .6), "spine_01>neck_01": [0, 1, .36]}); again("end", "stand", FEETPIN); again("rest", "stand", L["FEET"])
    clip(i, [(t, f"{i}_{k}", *w) for t, k, *w in ((0, "stand"), (.3, "go"), (.55, "dip", 1), (.72, "sink", 1), (.88, "bend", 1), (1.1, "squat"), (1.2, "leave"), (1.27, "air_0", 1), (1.37, "air_a", 1), (1.5, "air_b", 1), (1.62, "air_c", 1), (1.7, "plank_land"), (1.8, "plank"), (2.1, "half", 1), (2.4, "low"), (2.5, "low"), (2.8, "half", 1), (3.1, "plank"), (3.2, "plank_go"), (3.28, "air_c", 1), (3.4, "air_b", 1), (3.53, "air_a", 1), (3.63, "air_0", 1), (3.7, "in"), (3.8, "up"), (4.02, "rise", 1), (4.11, "drive", 1), (4.2, "off", 1), (4.4, "high", 1), (4.6, "land"), (4.8, "give"), (5.05, "dip", 1), (5.4, "end"), (5.7, "rest"))], 2.45, loop=True, nopin=True)
