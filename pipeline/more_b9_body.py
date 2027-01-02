"""Dumbbell work for the whole body: walking lunge, woodchopper, overhead squat, one-arm clean and press, Turkish get-up."""
from math import cos, radians, sin, tan

def add(L):
    P, C, G, M, PLACES = (L[k] for k in ("P", "C", "G", "M", "PLACES"))
    pose, clip, arms, S = (L[k] for k in ("pose", "clip", "arms", "S"))
    FEET, FLAT, ARMS, LEGS3B, UP, BOTH, SIDE, GRIP, fingers, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "BOTH", "SIDE", "GRIP", "fingers", "fl"))
    PIN = {"pin": True}; flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    SOLES = {"sole_r": UP, "sole_l": UP}; HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}
    # places 40 cm in front of and above the toes: as long as the toes lie flat they stand still, also when the heel comes up, and keep the figure from turning or tipping
    PLACES.update({f"b9d_{k}_{x}": {"joint": f"toes_{x}", "at": o} for x in "rl" for k, o in (("ahead", [0, -.014, .40]), ("above", [0, .40, 0]), ("top", [0, .40, 0]))})
    TOES = lambda x: {f"ball_{x}": PIN, f"b9d_ahead_{x}": PIN, f"b9d_above_{x}": PIN}
    def other(n, m, hold=None):
        """Pose m is pose n with left and right changed over."""
        turn = lambda j, v: v if j[-2:] in ("_r", "_l") else {k: x if k == "flexion" or j not in ("root", "neck") and j[:5] != "spine" else -x for k, x in v.items()}
        P[m] = {**P[n], "angles": S({flip(j): turn(j, v) for j, v in P[n]["angles"].items()}), "hold": hold or {flip(k): v for k, v in P[n]["hold"].items()}}; G[m] = {"mirror": n}

    # ---- walking lunge: a step with the right foot, then the left comes through without a stop, then the right comes up beside it.
    # The places are those of the step from one foot to the next: the foot that stands is at 0, the next at FAR.
    i = "dumbbell_walking_lunge"; W, B, FAR = .09, .105, .88; FLOORED = [0, 1, -.0145]; RAISED = lambda h: B - (B - W) * (1 - min(h / .138, 1) ** 2) ** .5  # how far out a heel is that has come up by h, so that the foot does not turn on its ball
    leg = lambda a, b, c, t=0: {"thigh": {"flexion": a, "abduction": 1, "rotation": 4}, "shin": {"flexion": b}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    at = lambda x, heel, ball: {f"{k}_{x}": [None if p[0] is None else (-1 if x == "r" else 1) * p[0], *p[1:]] for k, p in (("heel", heel), ("ball", ball))}
    def step(n, hold, right, left, root, points, flat, com, hips=None, lean=0, straight="", within={}, reach=(), out=.25, **more):
        n = f"{i}_{n}"
        pose(n, "bar_grip", {**SIDE, "root": {"flexion": root}, **{f"{j}_r": v for j, v in right.items()}, **{f"{j}_l": v for j, v in left.items()}}, hold=hold, reach=list(reach))
        G[n] = {"spread": .03, "bones": 50, "soles": 90, "palms": 25, "free": {**ARMS, **ONE("r"), **ONE("l"), **{f"shin_{x}": ["flexion"] for x in straight}, **{t: ["extension"] for t in ("toes_l", "toes_r") if t in flat}, "root": ["flexion", "side_bend"]},
                "within": {"foot": 36, "shin": 30, "thigh": 30, "root": 6, "forearm": 4, **within}, "spots": {"hipmid": ["pelvis", [0, 0, 0]]}, "points": {k: v for k, v in {**points, "hipmid": hips}.items() if v},
                "faces": {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0], **{k: FLOORED if k[:4] == "sole" else UP for k in flat}}, "bone": {**two("upper_arm", "forearm", out, -1, 0), **two("forearm", "hand", out - .03, -1, .08), "spine_01>neck_01": [0, 1, lean]}, "com": com, **more}
    again = lambda a, b, hold: (P.__setitem__(f"{i}_{a}", {**P[f"{i}_{b}"], "hold": hold}), G.__setitem__(f"{i}_{a}", {"same": f"{i}_{b}"}))
    S0 = leg(4, 4, 1); SAFE = {"limits": .5, "margin": 5}; TRACK = {"knee_r": [-.082, None, None], "knee_l": [.085, None, None]}
    ALL = ("sole_r", "sole_l", "toes_r", "toes_l"); LEFT = ("sole_l", "toes_l"); RIGHT = ("sole_r", "toes_r"); TIP = ("sole_r", "toes_r", "toes_l")
    TL, TR = TOES("l"), TOES("r"); BALLS = {"b9d_top_r": PIN, "heel_r": PIN, "ball_r": PIN, "ball_l": PIN}
    lay = at("l", (W, .002, 0), (B, 0, .137)); beside = {**lay, **at("r", (W, .002, 0), (B, 0, .137))}; there_r = at("r", (W, .002, FAR), (B, 0, FAR + .137)); ahead = {**there_r, "ball_l": [B, 0, .137]}
    step("stand", FEET, S0, S0, 1, beside, ALL, [0, .07], straight="rl"); again("go", "stand", TL)
    step("shift", TL, S0, S0, 1, beside, ALL, [.09, .08], straight="rl")
    step("peel", TL, leg(20, 34, -12, 34), S0, 1, {**lay, **at("r", (W, .13, .02), (B, .08, .14))}, LEFT, [.10, .08], straight="l")
    step("lift", TL, leg(42, 62, 0), leg(4, 8, 1), 1, {**lay, **at("r", (W, .13, .14), (B, None, None))}, LEFT, [.10, .10], straight="l")
    step("reach", TL, leg(48, 28, 2), leg(-6, 12, 16), 2, {**lay, **at("r", (W, .09, .66), (B, None, None))}, LEFT, [.04, .24], straight="rl")
    step("over", TL, leg(50, 28, -4), leg(-14, 18, 22, 20), 2, {**ahead, "heel_l": [RAISED(.035), .035, None], "heel_r": [-W, .045, FAR - .01], "ball_r": [-B, .08, None]}, ("toes_l",), [0, .40], [0, .825, .40])
    step("land", {"b9d_top_r": PIN, "ball_l": PIN, "heel_r": fl, "ball_r": fl}, leg(50, 32, -10), leg(-18, 22, 12, 40), 2, {**ahead, "heel_l": [RAISED(.05), .05, None]}, TIP, [0, .50], [0, .80, .47])
    for m, a, b, c, d, hips, up in (("q1", 62, 50, -16, 38, [0, .74, .47], .085), ("half", 74, 68, -12, 58, [0, .67, .47], .115), ("q3", 86, 84, -7, 76, [0, .59, .465], .135)):
        step(m, BALLS, leg(a, b, 0), leg(c, d, 18, 50), 3, {**ahead, **TRACK, "heel_l": [RAISED(up), up, None]}, TIP, [0, None], hips, lean=.05, out=.33, **SAFE)
    step("low", BALLS, leg(96, 92, 2), leg(-3, 90, 22, 65), 5, {**ahead, **TRACK, "knee_l": [.085, .075, None], "heel_l": [RAISED(.134), None, None]}, TIP, [0, None], [0, None, .46], lean=.10, out=.32, **SAFE)
    # up and over the front foot: the hips rise and go forward together until the rear foot comes off
    for m, a, b, c, d, hips, heel, lean in (("u1", 88, 86, -8, 74, [0, .60, .48], None, .10), ("u2", 74, 68, -14, 54, [0, .675, .52], None, .11), ("u3", 56, 48, -20, 34, [0, .735, .55], .12, .10)):
        step(m, BALLS, leg(a, b, 6), leg(c, d, 10, 55), 5, {**ahead, "knee_r": TRACK["knee_r"], "heel_l": [RAISED(heel) if heel else None, heel, None], "knee_l": None if heel else [.06, None, None]}, TIP, [-.02, None], hips, lean=lean, out=.33, straight="l", limits=.5, margin=7)
    step("leave", TR, leg(42, 36, 10), leg(-14, 50, -10, 30), 5, {**there_r, "ball_l": [B + .005, .10, .17]}, RIGHT, [-.06, None], [-.02, .80, .65], lean=.08, within={"shin_l": 20}, limits=2, margin=8, out=.34)
    step("swing", TR, leg(20, 18, 6), leg(6, 70, 4, 14), 3, {**there_r, "ball_l": [B + .035, .16, .47], "knee_l": [B + .03, None, None]}, RIGHT, [-.09, FAR + .04], [-.04, .89, .87], lean=.05, limits=2, margin=8, out=.34)
    step("past", TR, leg(6, 8, 2), leg(50, 76, 14, 4), 1, {**there_r, "heel_l": [W + .035, .20, FAR - .02], "ball_l": [B + .03, .17, None], "knee_l": [B + .02, None, None]}, RIGHT, [-.10, FAR + .09], straight="r", lean=.02, limits=2, margin=8, out=.32)
    again("off", "u3", TR)  # the rear foot is let go here, for a hold can only change where the movement stops
    for m in ("off", "reach", "over", "land", "q1", "half", "q3", "low", "u1", "u2", "u3", "leave", "swing", "past", "peel", "shift", "stand"): other(f"{i}_{m}", f"{i}_l_{m}", {**TR, "ball_r": PIN} if m == "stand" else None)
    G[f"{i}_l_off"] = {"mirror": f"{i}_u3"}
    down = [("land",), ("q1", 1), ("half", 1), ("q3", 1), ("low",)]; rise = [("u1", 1), ("u2", 1), ("u3",), ("off",), ("leave", 1), ("swing", 1), ("past", 1)]
    keys = [(0, "stand"), (.3, "go"), (.75, "shift"), (.95, "peel", 1), (1.2, "lift", 1), (1.5, "reach", 1), (1.73, "over", 1)]
    def row(t, names, gaps, x=""):
        for (n, *w), d in zip(names, gaps): t += d; keys.append((round(t, 2), x + n, *w))
        return t
    D, R = (.14, .2, .2, .2, .25), (.35, .2, .2, .09, .2, .22, .2)
    t = row(1.73, down, D); mid = t + .02; t = row(t, rise, R); t = row(t, [("reach", 1), ("over", 1), *down], (.28, .22, *D), "l_"); t = row(t, rise, R, "l_"); t = row(t, [("peel", 1), ("shift",), ("end",), ("end",)], (.25, .22, .4, .2))
    # the last foot to come up is the right one again, standing on the left
    again("end", "stand", {**TL, "heel_l": PIN})
    clip(i, [(t, f"{i}_{n}", *w) for t, n, *w in keys], round(mid, 2), BOTH, loop=True, nopin=True)

    # ---- overhead squat: two dumbbells held up with straight arms, which stay almost upright while the trunk leans, the thighs down to just above level, as in TalktoFit
    i = "dumbbell_overhead_squat_"
    ENDS = {f"{k}_{x}": [f"hand_{x}", [m * o[0], *o[1:]]] for x, m in (("r", 1), ("l", -1)) for k, o in (("hub", [-.0247, -.0639, .0456]), ("bar", [.1696, -.0179, .0580]))}  # the middle of the handle and a place 20 cm along it
    for n, tip, th, sh, ft, ab, line in (("stand", 1, 6, 4, 3, 12, None), ("50", 11, 54, 62, 22, 24, [.74, -1.3, 1]), ("85", 18, 78, 96, 34, 29, [.44, -.48, 1]), ("low", 24, 98, 118, 38, 29, [.46, -.18, 1])):
        pose(i + n, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 3}, "thigh": {"flexion": th, "abduction": ab, "rotation": 17}, "shin": {"flexion": sh, "rotation": -16 if line else 0}, "foot": {"dorsiflexion": ft},
             "upper_arm": {"flexion": 172, "abduction": 8}, "forearm": {"flexion": 4}, "radius": {"supination": -85}, "scapula": {"elevation": {"stand": 5, "50": 1, "85": -2, "low": -3}[n]}, **{f"spine_0{j}": {"flexion": {"stand": 0, "50": -2, "85": -3, "low": -4}[n]} for j in (3, 4, 5)}}, hold=FEET, reach=["thigh"])  # the upper back straightens as the trunk leans, so that the arms stay upright
        a = radians(tip / 3); up = lambda x: [x, cos(a), sin(a)]; bar = [0, -.2 * sin(a), .2 * cos(a)]  # the handles lie from front to back, across the forearms
        bone = {"spine_01>neck_01": [0, 1, tan(radians(tip))], **({"thigh_r>shin_r": [-line[0], *line[1:]], "thigh_l>shin_l": line} if line else {})}
        arms(i + n, up(.26), up(.15), [-.96, 1.4 * bar[1], 1.4 * bar[2]], free={**ARMS, **LEGS3B, "root": ["flexion"]}, within={"root": 6, "forearm": 4}, spread=.03, bones=50, soles=80, even=True, spots={**HIPMID, **ENDS}, meet={f"bar_{x}>hub_{x}": bar for x in "rl"}, points={**side("heel", .160, 0, 0), **side("ball", .212, 0, None), "hipmid": [0, None, None], **(side("knee", .1255, None, None) if n == "stand" else {})}, faces=SOLES, bone=bone, com=[None, {"85": .07, "low": .065}.get(n, .065)], weigh=3, limits=.5, margin=3)
    clip(i[:-1], [(t, i + k, *w) for t, k, *w in ((0, "stand"), (.3, "stand"), (.95, "50", 1), (1.5, "85", 1), (2.2, "low"), (2.5, "low"), (3.05, "85", 1), (3.5, "50", 1), (4.1, "stand"))], 2.35, BOTH, loop=True)

    # ---- woodchopper: both hands round one dumbbell, from outside the right hip in a half squat, across the body, to above the left shoulder.
    # The right hand has the handle, the left palm lies over its fingers. `turn`: how far the shoulders are turned to the left; `hub`: the middle of the handle.
    i = "dumbbell_woodchopper_"; H, BH, OUTWARD = .17, .225, 23.7  # half the distance between heels and between the balls of the feet, and how far the toes point out
    HUB = {"hub": ["hand_r", [-.0247, -.0639, .0456]], "clasp": ["hand_r", [-.022, -.072, .090]]}
    CUPPED = {f"{f}_0{k}": {"flexion": v} for f in ("index", "middle", "ring", "little") for k, v in ((1, 34), (2, 40), (3, 24))}
    share = lambda f, turn: {f"spine_0{k + 1}": {"flexion": f / 5, "rotation": turn * s} for k, s in enumerate((.07, .12, .19, .31, .31))}
    def chop(n, turn, hip, root, th, sh, ft, lean, hips, hub, arm_r, arm_l, palm, com, pivot=0, heel=0, line=None, look=0):
        t = radians(turn); a = radians(pivot - OUTWARD)
        pose(i + n, None, {**fingers("r", GRIP), **fingers("l", CUPPED), "root": {"flexion": root, "rotation": hip}, **share(2, turn - hip), "neck_01": {"rotation": look * .25}, "neck_02": {"rotation": look * .25}, "head": {"rotation": look * .5, "flexion": -6},
             "thigh": {"flexion": th, "abduction": 12, "rotation": 12}, "shin": {"flexion": sh, "rotation": -8 if sh > 20 else 0}, "foot": {"dorsiflexion": ft}, **{f"{j}_{x}": dict(v) for x, arm in (("r", arm_r), ("l", arm_l)) for j, v in arm.items()}}, hold={"heel_l": PIN, **TOES("l"), "ball_r": PIN}, reach=["thigh_l"])
        ball = [-BH, 0, .1255]; back = .137 * cos(radians(heel))
        G[i + n] = {"free": {**ARMS, **LEGS3B, "scapula": ["protraction", "elevation"], "root": ["flexion", "side_bend", "rotation"], **({"toes_r": ["extension"]} if heel else {})}, "within": {"root": 9, "forearm": 16, "scapula": 14, "hand": 26}, "spread": .02, "bones": 25, "palms": 14, "soles": 50, "limits": .5, "margin": 3, "spots": {**HUB, **HIPMID},
                     "points": {"heel_l": [H, 0, 0], "ball_l": [BH, 0, .1255], "ball_r": ball, "heel_r": [-BH - back * sin(a), .137 * sin(radians(heel)), .1255 - back * cos(a)], "hub": hub, "hipmid": [None, hips, None], **({"knee_l": [.18, None, None]} if n in ("low", "q1") else {})},
                     "meet": {"flat_palm_l>clasp": [0, 0, 0]}, "faces": {"palm_face": palm, "palm_face_l": [-v for v in palm], "sole_l": UP, **({"toes_r": UP} if heel else {"sole_r": UP})},
                     "bone": {"spine_01>neck_01": lean, "upper_arm_l>upper_arm_r": [-cos(t), 0, sin(t)], **({"thigh_r>shin_r": [-line[0], *line[1:]], "thigh_l>shin_l": [line[0] + .14, *line[1:]]} if line else {})}, "com": com, "weigh": 1.5}
    A = lambda f, ab, rot, el, sup=-85: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": el}, "radius": {"supination": sup}}
    chop("low", -44, -13, 32, 78, 76, 24, [-.14, 1, .52], .70, [-.36, .66, .17], A(20, 20, 0, 8), A(50, -28, 0, 8), [.55, -.35, .6], [-.03, .075], line=[.34, -.85, 1], look=-8)
    chop("q1", -26, -7, 20, 52, 52, 17, [-.07, 1, .32], .79, [-.25, .92, .44], A(48, 4, 0, 10), A(66, -22, 0, 10), [.8, -.2, .4], [-.02, .075], line=[.34, -1.3, 1], look=-4)
    chop("mid", 0, 0, 7, 24, 26, 9, [0, 1, .10], .86, [-.02, 1.24, .56], A(74, -14, 0, 12), A(74, -14, 0, 12), [1, 0, 0], [.01, .075], line=[.30, -2.6, 1])
    chop("q25", 15, 7, 4, 13, 16, 5, [.01, 1, .05], None, [.11, 1.43, .56], A(96, -16, 0, 12), A(96, -12, 0, 12), [.95, 0, -.25], [.025, .08], pivot=12, heel=5)
    chop("q3", 32, 16, 2, 6, 8, 2, [.02, 1, .02], None, [.22, 1.60, .46], A(118, -18, 0, 12), A(118, -8, 0, 12), [.85, 0, -.5], [.04, .08], pivot=32, heel=14)
    chop("q4", 45, 23, 1, 4, 7, 1, [.03, 1, .01], None, [.29, 1.74, .36], A(134, -16, 0, 12), A(135, -4, 0, 12), [.7, .05, -.66], [.055, .08], pivot=46, heel=22, look=2)
    chop("top", 56, 30, 1, 2, 6, 0, [.03, 1, .0], None, [.33, 1.86, .24], A(150, -14, 0, 12), A(152, 0, 0, 12), [.55, .1, -.82], [.07, .08], pivot=58, heel=30, look=4)
    clip(i[:-1], [(t, i + k, *w) for t, k, *w in ((0, "low"), (.3, "low"), (.65, "q1", 1), (.95, "mid", 1), (1.15, "q25", 1), (1.33, "q3", 1), (1.52, "q4", 1), (1.85, "top"), (2.15, "top"), (2.47, "q4", 1), (2.66, "q3", 1), (2.84, "q25", 1), (3.04, "mid", 1), (3.5, "q1", 1), (4.05, "low"))], 2.0, ["r"], loop=True, nopin=True)

    # ---- clean and press with the right arm: from between the legs close up the front to the shoulder, then overhead; back by the same way. Much of it is the snatch.
    i = "dumbbell_clean_and_press_"; s = "dumbbell_snatch_floor_"
    for n in ("low", "knee", "hip", "rack", "half", "top", "swing", "pull"): P[i + n] = {**P[s + n], "angles": {j: dict(v) for j, v in P[s + n]["angles"].items()}}; G[i + n] = {k: dict(v) if isinstance(v, dict) else v for k, v in G[s + n].items()}
    ang, goal = P[i + "low"]["angles"], G[i + "low"]
    ang |= {"root": {"flexion": 54}, "neck": {"flexion": -12}, "thigh": {"flexion": 112, "abduction": 20, "rotation": 14}, "shin": {"flexion": 80, "rotation": -8}, "foot": {"dorsiflexion": 20}, "scapula_r": {"protraction": 10}, "upper_arm_r": {"flexion": 52, "abduction": -10}}
    goal["points"] |= {"handle_r": [-.02, .27, .15], "end_r": [-.12, .27, .15], "hipmid": [0, .55, None]}; goal["bone"] |= {"spine_01>neck_01": [0, cos(radians(54)), sin(radians(54))], **two("thigh", "shin", .50, -.28, 1)}
    G[i + "pull"]["bone"] |= {"upper_arm_r>forearm_r": [-.55, -.90, -.02], "forearm_r>hand_r": [.30, -.05, .95]}; G[i + "pull"]["faces"] |= {"palm_face": [-.28, -1, -.05]}; P[i + "pull"]["angles"] |= {"upper_arm_r": {"flexion": 10, "abduction": 26}, "forearm_r": {"flexion": 86}, "radius_r": {"supination": -155}, "scapula_r": {"elevation": 10}}
    for n, hand_at, out in (("knee", [.005, .38, .27], [.62, -.75, 1]), ("hip", [-.005, None, .37], [.50, -2, 1])):  # far enough forward and the knees wide enough, so that the inner plate passes the left leg
        G[i + n]["points"] |= {"handle_r": hand_at, "end_r": [hand_at[0] - .1, *hand_at[1:]]}; G[i + n]["bone"] |= two("thigh", "shin", *out)
    G[i + "hip"]["bone"]["upper_arm_r>forearm_r"] = [.0, -1, .42]
    for n in ("rack", "half", "top"): G[i + n]["spots"] |= {k: v for k, v in ENDS.items() if k[-1] == "r"}; G[i + n]["meet"] = {"bar_r>hub_r": [-.2, 0, 0]}  # the handle level
    clip(i[:-1], [(t, i + k, *w) for t, k, *w in ((0, "low"), (.4, "low"), (.75, "knee", 1), (1.05, "hip", 1), (1.35, "pull", 1), (1.7, "rack"), (2.1, "rack"), (2.6, "half", 1), (3.1, "top"), (3.6, "top"), (4.15, "half", 1), (4.65, "rack"), (4.9, "rack"), (5.3, "swing", 1), (5.7, "hip", 1), (6.1, "knee", 1), (6.6, "low"))], 3.35, ["r"], loop=True)

    # ---- Turkish get-up with the dumbbell in the right hand: lying, on the left forearm, on the left hand, hips up, the left leg sweeps back to kneeling, upright, standing, and back down.
    # Found as one path, each pose from the one before it, with the right foot, the left hand and the dumbbell arm kept where they are; the angles are written out.
    i = "dumbbell_turkish_get_up_"
    # <path>
    JOINTS = (("root", "flexion side_bend rotation"), ("spine_01", "flexion side_bend rotation"), ("spine_02", "flexion side_bend rotation"), ("spine_03", "flexion side_bend rotation"), ("spine_04", "flexion side_bend rotation"), ("spine_05", "flexion side_bend rotation"), ("neck_01", "flexion"), ("neck_02", "flexion"), ("head", "flexion"), ("foot_l", "dorsiflexion inversion"), ("forearm_l", "flexion"), ("hand_l", "flexion deviation"), ("radius_l", "supination"), ("scapula_l", "protraction elevation"), ("shin_l", "flexion rotation"), ("thigh_l", "flexion abduction rotation"), ("toes_l", "extension"), ("upper_arm_l", "flexion abduction rotation"), ("foot_r", "dorsiflexion inversion"), ("forearm_r", "flexion"), ("hand_r", "flexion deviation"), ("radius_r", "supination"), ("scapula_r", "protraction elevation"), ("shin_r", "flexion rotation"), ("thigh_r", "flexion abduction rotation"), ("upper_arm_r", "flexion abduction rotation"))
    PATH = {
        "lie": (-102.8, 11.7, -2.8, 3, -1.3, 0.1, 3, -2, 1.1, 3, -2, 2, 3, -2, 2, 3, -2, 2, 4, 4, 4, -13.9, -2.8, -5.4, -9.9, 25.1, -140.6, 1.9, -7.2, 42.1, -11.5, -2.6, 37.1, -10.9, -18.2, -10.8, 33.3, -33.1, -26.6, -9.8, -1, 0.3, -6.8, -145.4, -10, -5.8, 106.1, -14.3, 25.3, -6.7, 10.7, 88.2, -4.6, -23.3),
        "elbow_b": (-84, 3, 8, 11.7, -0.4, 0, 5.6, 2.4, 0.1, -2.9, 3.9, 0.8, 7.6, 4.1, 3, 6.6, 0.3, 5.6, 6, 6, 6, -20.6, -2.1, 22, -9.2, 25.8, -157.5, 10.3, -4, 42.5, -16.9, 31.6, 26, -19.8, -19.7, -3.9, 45.3, -6.2, -28.8, -3.3, -6.7, 0.3, -6.8, -145.4, -5, -2.9, 110.6, -11.4, 52.8, 3.1, 10.7, 123.2, 12.7, -22.4),
        "elbow_a": (-76, 2.9, 11.8, 12.9, 0, 0, 5.7, 3.7, 0.2, -5.1, 5.5, 0.9, 9.4, 5.6, 3.9, 8.9, 0.3, 7.6, 6.7, 6.7, 6.7, -20.5, -2.6, 34.5, -9, 25.8, -161.1, 11.7, -1.7, 42.7, -17.6, 40.5, 22.5, -21.4, -19.8, -3.8, 46.2, 1.3, -25.8, -1.3, -6.8, 0.3, -6.8, -145.4, -3.2, -2.5, 110.9, -13.5, 58.9, 7.3, 11.1, 134.9, 21.5, -21.9),
        "elbow": (-61.5, 5.3, 19.2, 15.1, 1.1, 0, 6, 6.1, 0, -9, 8.1, 0.5, 12, 7.8, 5.3, 12, -0.3, 11, 8, 8, 8, -20.6, -3.5, 59.3, -7.6, 26, -163.7, 13.9, 4.8, 44, -18.9, 57.8, 14.6, -23.9, -19.7, -5.5, 46.7, 12.4, -21.2, 2.6, -6, 0.3, -6.8, -145.4, 0, -2.5, 112.4, -17.1, 71.8, 15.6, 11.1, 157.8, 36.1, -21.2),
        "sit_b": (-65.1, 0.1, 4.9, 13.1, -1, 0, 9.2, 2.9, 1, 3, 7.8, 0.9, 12, 7.7, 4.5, 10.8, 5, 6.4, 8, 8, 8, -19.1, -2.6, 29.7, -28.2, 20.4, -152.8, 18, -7, 45.7, -12.7, 48.1, 20.4, -18.2, -19.8, 0.5, 45.9, 11, -28.6, -3.9, -6.8, 0.3, -6.8, -145.4, 2.5, -1.1, 112.5, -14.5, 73.1, 6.3, 4.4, 164, 20.4, -17.1),
        "sit": (-62, 2.7, -7.1, 16.1, 1.2, 0.1, 15.9, 6.2, 0.2, 15.7, 8.2, 0.4, 12.6, 7.6, 6.2, -1.9, 1.5, 9.6, 8, 8, 8, -17.4, -3.1, 9.1, -52.4, 2.5, -129.9, 22.1, -7.2, 49.4, -8.4, 48.4, 28.3, -17.7, -19.8, 2.3, 38.9, 9.1, -33.8, -8, -6.2, 0.3, -6.8, -145.4, 5, -0.9, 111.2, -12.3, 78.2, -4.1, 5.3, 178.2, 10.6, -12.4),
        "bridge_b": (-75.3, 2.8, 9.2, 15, -1, 0, 15, 5.7, 0.6, 15, 8, 0.4, 12, 7.7, 3.8, 12, 5.7, 3, 8, 8, 8, -8.8, -9.4, 13, -54.4, 22.1, -150.2, 22, -7, 51.9, -11.8, 32, 20, -24.1, -19.8, -5.2, 48.4, 17.5, -8.1, 1.8, -6.8, 0.3, -6.8, -145.4, 9, -1.3, 110.5, -24.1, 43.9, 8.4, 10.7, 173.2, 26.6, -13.2),
        "bridge": (-84.8, 0.8, 27, 15.2, 1.1, 0.1, 15.3, 6.2, 0.4, 15.4, 8.2, 0.5, 12.6, 7.5, 5.7, 12.6, 3.8, 7.1, 8, 8, 8, -2.5, -14.7, 21, -52.3, 33.7, -168, 22.1, -6.6, 48.7, -15.5, 17.8, 19.6, -34.6, -19.9, -9.1, 56.4, 18.5, 7.3, 8.2, -6.8, 0.3, -6.8, -145.4, 13.7, -2.9, 98.8, -27.6, 8.9, 7.5, 26.2, 166.4, 44, -14),
        "sweep0": (-81.3, 2.9, 39.3, 15.5, 1.1, -0, 15.7, 6.2, -0.1, 15.8, 8.2, -0.2, 13.1, 8.2, -1.7, 13.1, 6.2, -1, 6.6, 6.6, 6.6, 7.1, -15.5, 21, -56.1, 32.9, -168.5, 22.1, -6.4, 99.1, 3.8, 42.4, 2.1, -34, 10.4, -51.4, 57.2, 68, 2.8, 6.8, -6.8, 0.3, -6.8, -145.4, 8.8, -1.8, 87.6, -27, 5, 6.3, 40.1, 147.8, 52.9, -24.8),
        "sweep1": (-62.2, 25, 43, 13.3, 0, 0, 13.6, 4.3, 0, 13.8, 6.4, 0, 11, 6.4, -1.4, 10.9, 4.3, -0.5, 5.2, 5.2, 5.2, 17.5, -15.6, 16.1, -65.2, 1.5, -163.9, 19.3, -4.6, 130.4, 18.1, 56.1, -7.5, -37.4, 41.2, -13.4, 55.9, 68.3, -1.2, 5.8, -3.5, 0.3, -6.8, -145.4, 3.9, -0.8, 80.3, -25.5, 30.1, 2.2, 49.8, 174.3, 62.5, -31.4),
        "sweep1b": (-33, 37.4, 42.3, 12.3, 0.2, 0, 8.2, 4.9, 0, 7.4, 6.8, 0.2, 9.7, 6.6, -2.6, 9.8, 4.3, -2.3, 3.8, 3.8, 3.8, 23.2, -16.5, 16.8, -65.5, -13.8, -162.1, 14.1, -4.3, 146, 33, 52.5, -16.6, -33.4, 29.3, 30.2, 60.6, 38.7, -1.2, 5.3, -3.9, 0.3, -6.8, -145.4, -1, -1.2, 79.2, -25.5, 55.4, 16.8, 55.6, 69.1, 98.1, 22),
        "sweep2": (5.2, 50.2, 33.6, 10.3, 0.6, 0, 0.1, 5.1, 0, -2.6, 6.9, 0.1, 6.4, 6.4, -4.2, 7.1, 4, -3.6, 2.4, 2.4, 2.4, 13.4, -4.4, 17.3, -66.6, -15.2, -163.9, 8.3, -4.4, 146.1, 20.7, 47.6, -23, -39.9, 36.3, 57.8, 50.8, 5.2, -0.7, 4.7, -4.3, 0.3, -6.8, -145.4, -5.9, -1.6, 80.6, -25.7, 85.8, 36.4, 55.1, 80, 115.1, -0.3),
        "sweep3": (17.1, 54.4, 31.1, 9, 0.3, 0, -0.2, 4.4, 0, -3, 6.3, 0, 5.2, 6, -3.9, 5.9, 3.8, -3.7, 1.2, 1.2, 1.2, 1, -0.8, 16.9, -66.1, -18, -163.8, 3.3, -4.1, 138.7, 3, 53.7, -16.1, -43.8, 49.9, 66.3, 42.9, -1, -0.2, 4.5, -4.3, 0.3, -6.8, -145.4, -10.1, -1.7, 81.2, -25.4, 95.1, 43.1, 54.4, 82.9, 123.8, -2.7),
        "kneel": (42.1, 51.9, 19.3, 4.7, 0, 0, 0.3, 4.2, -0.1, -2.2, 6, -1.1, 2, 5.2, -10.8, 2.7, 3.2, -8.4, 0, 0, 0, 34.4, -19.3, 18.3, -65.1, -11.7, -165.8, 9.6, -4.1, 133.8, -24.1, 90, 2.6, -8.1, 74.1, 60, 38.4, 8.3, -21.5, 0, -4.2, 0.3, -6.8, -145.4, -14.3, -1.9, 60.6, -14.9, 117.5, 45, 38.9, 77, 125, 0.5),
        "half_a": (25.1, 34.9, 23.5, -9, 0.6, -0, -9, 5, -0.1, -9, 6.8, -0.2, -7, 6.5, -5.1, -7, 4.9, -3.1, 0, 0, 0, 37.1, -22, 12.4, -48, -1.8, -144.6, -7.4, -1, 111.3, -24.9, 52.1, 19.8, -3.7, 76.8, 45.6, 30, 3.2, -2.4, 2.2, -6.7, 0.3, -6.8, -145.4, -5.5, -1.7, 71.9, -22.9, 99.6, 31.8, 35, 170.3, 32.4, -6.8),
        "half_b": (26.2, 12.4, 19.5, 2.7, 1.4, -0.1, -7.6, 6.3, -0.5, -9, 8.2, -0.8, -7, 8.1, -4.8, -7.1, 6.1, -0.7, 0, 0, 0, 36.9, -22, 6.6, -30.9, 8.1, -123.5, -2.8, 4.1, 107.9, -23.6, 36.7, 6.9, 6.7, 74.1, 31.3, 21.7, -1.8, -2.6, -0.1, -6.7, 0.3, -6.8, -145.4, -12.9, -1, 78.2, -23.4, 108.5, 24.9, 12.2, 177, 23.6, -11.9),
        "half_c": (16.1, 4.3, 11.5, 1.3, 0.9, 0, -4.5, 3.3, -0.2, -5.7, 3.7, -0.4, -4.7, 2.8, -2.2, -4.7, 1.8, 0.1, 0, 0, 0, 25.1, -22, 0.7, -13.9, 17.9, -102.4, -2.5, 2.6, 101.2, -22, 19.5, 7, 8.2, 77, 15.9, 12.6, -6.9, -3, -2.4, -6.8, 0.3, -6.8, -145.4, -14.9, 0.2, 78.5, -25, 97.5, 16, 11.7, 176.8, 5.2, -18),
        "half": (4.5, -0.1, 0.3, 0.2, 1, 0, -1, 0.9, 0.3, -2, -0.3, 0.3, -2, -1.9, 0.9, -2, -2, 1.3, 0, 0, 0, -3.5, -22, -5.2, 3.2, 27.8, -81.3, -2.4, -0, 96.4, -20, 3.8, 3, 8.1, 78.2, 0.4, 3.4, -11.9, -3.9, -4, -6, 0.3, -6.8, -145.4, -15.8, 1, 78.5, -27.3, 85.9, 6.7, 10.7, 176.5, -10.1, -23.9),
        "up0": (5.9, -4.8, 0.1, 1.4, 1.1, 0, -0.5, 2.9, -1, -2.3, 1.7, -1.6, -3.1, 0.1, 2.4, -3.5, -2.6, 3.3, 0, 0, 0, 6, -12, -5.2, 2.9, 29, -77.3, -4.3, 2.8, 91.5, -20, 2, -3.1, 7.2, 77, 0.7, 4.7, -16.6, -1.7, -3.6, -6.8, 0.3, -6.8, -145.4, -17, 1, 80.3, -28.3, 87.7, 7.3, 5.8, 177, -9.3, -23.8),
        "up1": (10.7, -0.1, -0.3, 1.2, -0.9, 0, -1, 1.4, -0.9, -3.1, 0.5, -1.5, -4.4, -0.6, 2.3, -5.4, -2.5, 3.1, 0, 0, 0, 19.7, -1.4, -5.1, 2.8, 29.6, -75.3, -5, 2.4, 79.9, -18.2, -2.3, -7.9, -7.5, 70, 0.7, 4.5, -18.3, 1.4, -3.2, -6.8, 0.3, -6.8, -145.4, -16.4, 1, 78.2, -27.8, 87.2, 4.7, 10.6, 177, -9.7, -23.7),
        "up2": (19.3, 1.4, 0.4, -0.8, -1, 0, -3, 0.4, -1, -5.1, -0.2, -1.7, -6, -0.8, 2, -6.4, -2.1, 2.8, 0, 0, 0, 37.9, 22, -5.1, 2.8, 29.8, -74.6, -5.2, 2.1, 43, -20, -11.1, -0.9, -12.4, 44.6, 0.7, 4.3, -18.9, 5.8, -2.3, -6.8, 0.3, -6.8, -145.4, -16.1, 1.2, 70.9, -29.5, 84.6, 5, 12.4, 177, -9.9, -23.7),
        "up3": (24.9, 3.9, 1.7, -2.8, -1, 0, -5, -1.1, -1, -7.1, -1.2, -2.1, -7, -1.1, 1.4, -6.2, -1.4, 2.1, 0, 0, 0, 12, 22, -5.1, 2.8, 29.9, -74.3, -5.1, 1.8, 14, -16, -16.8, 6.4, -11.4, 53.6, -0.4, 4.1, -19.3, 8.7, 1.4, -6.8, 0.3, -6.8, -145.4, -15.8, 1.6, 62, -27, 80, 3.2, 11.2, 175.9, -10.1, -23.8),
        "leave": (27.7, -0, 0, -4.8, 0.7, 0, -7, 0.2, -0.7, -9, -0.4, -1.6, -7, -1, 2, -5.4, -2, 2.8, 0, 0, 0, 26.3, 16.6, -5.1, 2.8, 30, -74.2, -5.2, 2, 12, -14, -15.2, 1.6, -11.8, 54.9, -2.8, 4.5, -19.7, 11.9, 2.3, -6.8, 0.3, -6.8, -145.4, -15.9, 1.3, 49.5, -27, 67.5, 1.6, 6.3, 173.5, -9.8, -23.9),
        "swing": (7.8, -0.1, 0.1, -2, 1, 0, -2, 1.2, -0.1, -2, -0.3, 0, -2, -2.2, 0.8, -2, -2.6, 1.5, 0, 0, 0, -3.8, -22, -5.2, 2.9, 29.1, -77.1, -4, -0.2, 73.5, -18.6, 15.3, 2.6, 8.8, 4.6, 0.3, 3.3, -15.9, 11.8, 3.8, -6.8, 0.3, -6.8, -145.4, -15.2, 1, 20.6, -20.3, 19.1, 0.3, -0.1, 176.8, -10.8, -23.9),
        "past": (9.2, -3.9, 0.6, -3.5, 1, 0, -3.1, 3.2, -0.7, -2.6, 1.7, -0.5, -2, -0.5, 1.1, -1.2, -4, 2.3, 0, 0, 0, 11.1, -22, -5.1, 2.8, 29.6, -75.4, -4.7, 0.7, 53.4, -18, 26.1, -3.6, 10.9, 4.9, -0.5, 4, -18, 2.8, 1.8, -6.8, 0.3, -6.8, -145.4, -15.8, 1, 1.6, -4.3, 9, 4.9, -13.6, 175.9, -10.2, -24),
        "set": (2.7, -0.1, 0, -0.6, -0.9, 0, -0.9, 1.8, -0.5, -1.3, 0.9, -0.3, -1.4, -0.8, 1, -1.3, -3.7, 2.2, 0, 0, 0, 8.4, 7.8, -5.1, 2.8, 29.8, -74.6, -4.8, 0.6, 5, -9, 2, 4.9, -10.3, -2.1, -0.3, 3.8, -18.7, 6, -2, -6.8, 0.3, -6.8, -145.4, -15.4, 1, 5.1, -9.1, 2, -3.8, -9.8, 176.2, -10.4, -23.9),
        "stand": (2.7, -0.1, 0, -0.7, -0.8, 0, -1, 1.9, -0.6, -1.2, 0.8, -0.4, -1.2, -0.9, 1, -1.1, -3.6, 2.3, 0, 0, 0, 7.3, 3.5, -5.1, 2.8, 29.9, -74.3, -4.6, 0.6, 5.5, -9.3, 2.2, 0.9, -9.8, -2.1, -0, 3.8, -19, 7.3, 2.4, -6.8, 0.3, -6.8, -145.4, -15.2, 1, 5, -9, 1.9, 0.2, -10.2, 176.4, -10.5, -23.8),
    }
    # </path>
    SPREAD = {**FLAT, "middle_01": {"flexion": -16}, "ring_01": {"flexion": -20}, "little_01": {"flexion": -17}}  # the outer fingers a little higher, so that their tips stay out of the floor
    FOOT = {"heel_r": PIN, **TOES("r")}; HAND = {"flat_palm_l": PIN}; LEG = {"heel_l": PIN, "ball_l": PIN}
    def key(name, n, hold, both=False):
        row = iter(PATH[n]); a = {}
        for j, ds in JOINTS: a[j] = {d: next(row) for d in ds.split()}
        pose(i + name, None, {**fingers("r", GRIP), **fingers("l", SPREAD), **a}, hold=hold, reach=(["thigh_r"] if both else []) + (["upper_arm_l"] if "flat_palm_l" in hold else []) + (["thigh_l"] if "heel_l" in hold else []))
    start = {**FOOT, "heel_r": fl, "ball_r": fl}; down = {**FOOT, **HAND, **LEG}  # lying, only the right foot places the body: so the loop ends where it began
    # (time since the key before, pose, what rests on the floor from here on, passing)
    UPWARD = [(0, "lie", start), (.3, "lie", {**FOOT, **HAND, **LEG}), (.55, "elbow_b", 1), (.17, "elbow_a", 1), (.33, "elbow", down), (.25, "elbow", down), (.35, "sit_b", 1), (.45, "sit", {**FOOT, **HAND, **LEG}), (.25, "sit", {**FOOT, **HAND, **LEG}), (.4, "bridge_b", 1), (.45, "bridge", {**FOOT, **HAND, **LEG}), (.25, "bridge", {**FOOT, **HAND}),
              (.25, "sweep0", 1), (.3, "sweep1", 1), (.2, "sweep1b", 1), (.2, "sweep2", 1), (.25, "sweep3", 1), (.3, "kneel", {**FOOT, **HAND}), (.2, "kneel", FOOT), (.3, "half_a", 1), (.25, "half_b", 1), (.25, "half_c", 1), (.35, "half", FOOT), (.3, "half", FOOT), (.2, "up0", 1), (.2, "up1", 1), (.25, "up2", 1), (.3, "up3", FOOT), (.3, "leave", 1), (.3, "swing", 1), (.25, "past", 1), (.3, "set", {**FOOT, **LEG}), (.45, "stand", {**FOOT, **LEG})]
    # on the way back each stop holds what the same stretch held on the way up
    names = [n for _, n, _ in UPWARD]; SWEEP, KNEEL = names.index("sweep0") - 1, names.index("kneel")  # while the left leg sweeps the body goes by both the right foot and the left hand
    keys, t, now = [], 0, None
    for k, (d, n, h) in enumerate(UPWARD):
        t += d; now = h if isinstance(h, dict) else now; key(f"u{k}", n, now, SWEEP <= k < names.index("half")); keys.append((round(t, 2), f"{i}u{k}", *([1] if h == 1 else [])))
    top = t; t += .6; last = len(UPWARD) - 1
    for k in range(last, -1, -1):
        d, n, h = UPWARD[k]; hold = next(q for _, _, q in UPWARD[k - 1 if k else 0::-1] if q != 1) if k > 1 else FOOT; key(f"d{k}", n, hold, SWEEP < k <= KNEEL + 1); keys.append((round(t, 2), f"{i}d{k}", *([1] if h == 1 else []))); t += d
    clip(i[:-1], keys, round(top + .3, 2), ["r"], loop=True, nopin=True)

    # ---- the same path with a kettlebell, which hangs on the back of the forearm
    n = "kettlebell_turkish_get_up_"; same = lambda k: n + k[len(i):]
    for _, k, *_ in keys: P[same(k)] = P[k]
    clip(n[:-1], [(t, same(k), *w) for t, k, *w in keys], round(top + .3, 2), ["kettle_r"], loop=True, nopin=True); M[n[:-1]].update(ball="forearm")
