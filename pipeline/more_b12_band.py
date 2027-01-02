"""Resistance band work: squat, curl, overhead press, Romanian deadlift, side raise, glute bridge, seated row, good morning, clamshell, monster walk, pull-through and outward rotation of the arm."""
from math import cos, pi, radians, sin

def add(L):
    P, G, M = (L[k] for k in ("P", "G", "M"))
    pose, clip = L["pose"], L["clip"]
    FEET, FLAT, ARMS, LEGS3B, UP, GRIP, S, fingers, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "GRIP", "S", "fingers", "fl")); PIN = {"pin": True}
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]]}  # the middle of each palm, where the handle lies
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}

    def key(n, stance, tip, leg, a, line=None, com=.07, hub=None, knee=None, reachout=0, lift=0, **more):
        """Both feet flat, the trunk tipped forward by `tip` degrees. stance: half the distance between the heels, how far the feet turn out, how far the right foot stands ahead.
        leg: flexion of hip, knee and ankle, then abduction and rotation. a: draft of both arms, where the upper arm, the forearm and the palm point (x away from the middle)."""
        w, out, ahead = (*stance, 0)[:3]; th, sh, ft, ab, rot = leg; draft, ua, fa, palm = a; r, l = (th + ahead * 40, th - ahead * 40)
        pose(n, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh_r": {"flexion": r, "abduction": ab, "rotation": rot}, "thigh_l": {"flexion": l, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": -10 if sh > 30 else 0}, "foot": {"dorsiflexion": ft}, "scapula": {"protraction": reachout, "elevation": lift}, **draft}, hold=FEET, reach=["thigh"])
        bone = {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))]}
        for x, m in (("r", -1), ("l", 1)):
            for k, v in ((f"upper_arm_{x}>forearm_{x}", ua), (f"forearm_{x}>hand_{x}", fa), (f"thigh_{x}>shin_{x}", line)):
                if v: bone[k] = [m * v[0], *v[1:]]
        t = lambda m, z: [m * (w + z * sin(radians(out))), 0, z * cos(radians(out)) + (ahead if m < 0 else 0)]
        G[n] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 5, "shin": 25, "forearm": 20, **more.pop("within", {})}, "spread": .03, "bones": 50, "palms": 20, "soles": 40, "weigh": 2, "limits": 1, "margin": 4, **({} if ahead else {"even": True}), "com": [None, com + ahead / 2],
                "spots": HUBS, "faces": {"sole_r": UP, "sole_l": UP, "palm_face": [-palm[0], *palm[1:]], "palm_face_l": palm}, "bone": bone,
                "points": {"heel_r": t(-1, 0), "heel_l": t(1, 0), "ball_r": t(-1, .137), "ball_l": t(1, .137), **(side("knee", *knee) if knee else {}), **(side("hub", *hub) if hub else {})}, **more}
    def run(n, keys, mid, **band): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, loop=True); M[n]["band"] = band
    TALL = (4, 4, 1, 5, 7)

    # ---- squat: a handle at each shoulder, palms to each other; the tube goes down the outside of the arms and legs to under both feet
    n = "band_squat"; ST = (.16, 18)
    RACK = lambda tip: (arm(26 + tip / 2, 10, 10, 138, -75), [.26, -1, .25 + tip / 80], [.0, 1, .20 - tip / 110], [-1, 0, -.1])
    for k, tip, leg, line, com in (("stand", 1, (5, 4, 1, 8, 12), None, .07), ("q1", 8, (34, 38, 16, 14, 16), [.46, -2.2, 1], .07), ("half", 16, (62, 70, 27, 18, 17), [.44, -.95, 1], .075), ("q3", 23, (90, 101, 35, 22, 14), [.47, -.42, 1], .08), ("low", 28, (115, 124, 37, 24, 10), [.54, -.06, 1], .08)):
        key(f"{n}_{k}", ST, tip, leg, RACK(tip), line, com, limits=.5, margin=1, weigh=3)
    run(n, [(0, "stand"), (.3, "stand"), (.75, "q1", 1), (1.1, "half", 1), (1.5, "q3", 1), (2.1, "low"), (2.4, "low"), (2.9, "q3", 1), (3.25, "half", 1), (3.6, "q1", 1), (4.1, "stand")], 2.25, kind="tube", over=("thigh", "shin", "foot", "pelvis", "spine", "upper_arm", "forearm", "radius"))

    # ---- curl: palms forward, the upper arms stay beside the trunk
    n = "band_curl"; ST = (.14, 10); SOFT = (9, 12, 4, 5, 8)
    key(n + "_low", ST, 1, SOFT, (arm(2, 4, 2, 10, -14, -6), [.20, -1, .0], [.18, -1, .17], [0, 0, 1]))
    key(n + "_half", ST, 1, SOFT, (arm(6, 4, 4, 80, -14), [.17, -1, .05], [.14, -.10, 1], [0, 1, .10]))
    key(n + "_top", ST, 1, SOFT, (arm(9, 5, 10, 124, -14), [.17, -1, .09], [.10, .78, .62], [0, .62, -.78]))
    run(n, [(0, "low"), (.3, "low"), (.9, "half", 1), (1.5, "top"), (1.85, "top"), (2.75, "half", 1), (3.6, "low")], 1.65, kind="tube", push=[1, 0, .3], over=("thigh", "shin", "foot", "pelvis", "spine", "forearm", "radius"))

    # ---- overhead press: the left foot stands on the tube, the right foot is a step ahead; the tube runs up behind the back and the arms
    n = "band_overhead_press"; ST = (.10, 6, .24)
    for k, a, lift in (("low", (arm(20, 80, 75, 95, -150), [1, -.06, .22], [-.03, 1, .0], [0, 0, 1]), 0), ("half", (arm(25, 112, 72, 62, -150), [.80, .55, .20], [-.12, 1, .0], [0, 0, 1]), 5), ("top", (arm(30, 160, 70, 8, -150), [.16, 1, .04], [-.02, 1, .0], [0, 0, 1]), 9)):
        key(f"{n}_{k}", ST, 1, TALL, a, lift=lift)
    run(n, [(0, "low"), (.3, "low"), (.95, "half", 1), (1.6, "top"), (2.0, "top"), (2.8, "half", 1), (3.6, "low")], 1.8, kind="tube", feet="l", push=[0, 0, -1], over=("thigh", "shin", "foot", "pelvis", "spine", "upper_arm", "forearm", "radius"))

    # ---- Romanian deadlift: one end of a long loop in each hand, both feet on it; the knees keep the same slight bend and the hips go back
    n = "band_romanian_deadlift"; ST = (.10, 6); K = {"shin": 5, "forearm": 4}; hang = lambda f: (arm(f, 2, 0, 5, -150), None, None, [0, 0, -1])
    key(n + "_top", ST, 1, (12, 15, 5, 4, 5), hang(14), hub=(.19, None, .155), within=K)
    key(n + "_q1", ST, 27, (40, 16, 3, 4, 5), hang(36), hub=(.18, None, .15), reachout=-2, within=K)
    key(n + "_half", ST, 50, (66, 17, 1, 4, 5), hang(54), hub=(.17, None, .15), reachout=-2, knee=(None, None, .085), com=.065, within=K)
    key(n + "_low", ST, 79, (101, 21, 0, 4, 5), hang(80), hub=(.165, .385, .145), reachout=3, knee=(None, None, .080), com=.06, within=K)
    run(n, [(0, "top"), (.3, "top"), (.95, "q1", 1), (1.5, "half", 1), (2.2, "low"), (2.45, "low"), (3.1, "half", 1), (3.6, "q1", 1), (4.2, "top")], 2.3, kind="loop", push=[.8, 0, .6])

    # ---- side raise: the arms rise a little in front of the line of the shoulders, the elbows slightly bent and a little higher than the hands
    n = "band_lateral_raise"; ST = (.10, 6)
    key(n + "_low", ST, 1, TALL, (arm(2, 6, 0, 10, -85, -6), [.24, -1, .0], [.20, -1, .14], [-1, 0, 0]))
    key(n + "_half", ST, 1, TALL, (arm(10, 46, 0, 14, -115), [1, -.95, .14], [1, -1.12, .30], [-.68, -.72, 0]))
    key(n + "_top", ST, 1, TALL, (arm(12, 84, 0, 14, -150), [1, -.03, .20], [1, -.10, .32], [0, -1, 0]))
    run(n, [(0, "low"), (.3, "low"), (.9, "half", 1), (1.5, "top"), (1.85, "top"), (2.6, "half", 1), (3.4, "low")], 1.65, kind="tube")

    # ---- glute bridge: a mini loop round both thighs just above the knees
    n = "band_glute_bridge"; ON = {"upper_back": {"prop": "floor"}, **FEET}
    pose(n + "_low", "glute_bridge", {**P["bridge_low"]["angles"]}, hold=ON, reach=["thigh"]); pose(n + "_top", "glute_bridge", hold=ON, reach=["thigh"])
    clip(n, [(0, n + "_low"), (.3, n + "_low"), (1.7, n + "_top"), (2.5, n + "_top")], 2.2); M[n]["band"] = {"kind": "mini"}

    lean = lambda v, d: [v[0], v[1] * cos(radians(d)) - v[2] * sin(radians(d)), v[1] * sin(radians(d)) + v[2] * cos(radians(d))]  # a direction given for an upright trunk, tipped forward with it
    LOOSE = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 12), (2, 18), (3, 10))}
    one = lambda a, x: {f"{j}_{x}": v for j, v in a.items()}

    # ---- seated row: on the floor, legs straight, the tube round the soles; the hands come to the lower ribs, the trunk stays upright
    n = "band_row"; HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}; SIT = {"seat": fl, "heel": fl}
    L["PLACES"]["hip"] = {"joint": "pelvis", "at": [-.0873, -.0435, .0419]}
    for k, pro, a, ua, fa in (("low", 9, arm(52, 2, 0, 8, -85), [.06, -.62, 1], [.0, -.50, 1]), ("half", 0, arm(14, 8, 0, 58, -85), [.24, -1, .22], [-.04, -.30, 1]), ("top", -12, arm(-28, 12, 0, 84, -85), [.30, -.90, -.55], [-.10, -.14, 1])):
        pose(f"{n}_{k}", "bar_grip", {"root": {"flexion": 1}, "neck": {"flexion": 1}, "scapula": {"protraction": pro}, "thigh": {"flexion": 87, "abduction": 1, "rotation": 2}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": 2}, **a}, hold=SIT if k == "low" else {**SIT, "hip": PIN})
        G[f"{n}_{k}"] = {"free": {**ARMS, "thigh": ["flexion", "abduction", "rotation"]}, "within": {"forearm": 15, "thigh": 10}, "spread": .03, "bones": 50, "palms": 20, "limits": 1, "margin": 4, "even": True, "spots": {**HUBS, **HIPS}, "faces": {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]},
            "points": {**side("seat", None, .011, None), **side("hip", None, None, 0), **side("heel", .085, .024, None), **side("ball", .09, None, None)}, "bone": {f"{p}_{x}>{q}_{x}": [m * v[0], *v[1:]] for x, m in (("r", -1), ("l", 1)) for p, q, v in (("upper_arm", "forearm", ua), ("forearm", "hand", fa))}}
    P[n + "_go"] = {**P[n + "_low"], "hold": {**SIT, "hip": PIN}}; G[n + "_go"] = {"same": n + "_low"}
    run(n, [(0, "low"), (.3, "go"), (.9, "half", 1), (1.5, "top"), (1.9, "top"), (2.7, "half", 1), (3.5, "go")], 1.7, kind="tube", sole=True, push=[.5, 1, 0])

    # ---- good morning: a long loop under both feet and round the back of the neck, the hands hold it in front of the shoulders
    n = "band_good_morning"; ST = (.12, 8); HELD = lambda tip: (arm(8, 6, 15, 136, -75), lean([.16, -1, .12], tip), lean([-.14, .84, .50], tip), [-1, 0, 0])
    for k, tip, leg, com in (("top", 1, (12, 14, 4, 5, 6), .07), ("q1", 26, (39, 16, 3, 5, 6), .075), ("half", 49, (65, 18, 1, 5, 6), .065), ("low", 72, (94, 20, 0, 5, 6), .06)):
        key(f"{n}_{k}", ST, tip, leg, HELD(tip), com=com, within={"shin": 5})
    run(n, [(0, "top"), (.3, "top"), (1.0, "q1", 1), (1.6, "half", 1), (2.4, "low"), (2.7, "low"), (3.5, "half", 1), (4.1, "q1", 1), (4.8, "top")], 2.55, kind="neck", push=[0, 0, 1])

    # ---- clamshell: on the left side with bent knees, the feet together; the right knee opens and the pelvis stays where it is
    n = "banded_clamshell"; RESTS = {"b10str_side": fl, "b10str_arm": fl}; KEEPS = {**RESTS, "b10str_hip": PIN, "b10str_elbow": PIN}; LEG = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion", "inversion"]}
    for k, ab, rot, up in (("low", -4, 0, None), ("half", 20, 22, .15), ("top", 38, 40, .293)):
        pose(f"{n}_{k}", None, S({**FLAT, "root": {"side_bend": 90, "rotation": 8}, "neck": {"side_bend": 8}, **one(arm(-17, 155, 20, 4, -85), "l"), **one({**arm(55, 14, -20, 50, -120, 0, -50), "scapula": {"protraction": 12}}, "r"),
            "thigh_l": {"flexion": 48, "abduction": 3, "rotation": 3}, "shin_l": {"flexion": 88}, "foot_l": {"dorsiflexion": -5, "inversion": 5}, "thigh_r": {"flexion": 48, "abduction": ab, "rotation": rot}, "shin_r": {"flexion": 88}, "foot_r": {"dorsiflexion": -5}}), hold=RESTS if k == "low" else KEEPS)
        G[f"{n}_{k}"] = {"free": {**one(ARMS, "r"), **one(ARMS, "l"), **one(LEG, "r"), **one(LEG, "l")}, "within": {"thigh_l": 20, "shin_l": 6, "foot_l": 20, "forearm_l": 6, "thigh_r": 35, "shin_r": 15, "foot_r": 35}, "spread": .04, "palms": 15, "bones": 25, "limits": 1.5,
            "spots": {"hipl": ["pelvis", [.0873, -.0435, .0419]], "kneel": ["shin_l", [0, 0, 0]], "kneer": ["shin_r", [0, 0, 0]], "ankr": ["foot_r", [0, 0, 0]], "ankl": ["foot_l", [0, 0, 0]], "ballr": ["toes_r", [0, 0, 0]], "balll": ["toes_l", [0, 0, 0]]},
            "points": {"hipl": [0, .096, 0], "flat_palm_r": [.41, 0, .42]}, "faces": {"palm_face": [0, -1, 0]}, "bone": {"upper_arm_l>forearm_l": [1, 0, .06], "forearm_l>hand_l": [1, .06, .25], "hand_r>middle_01_r": [.8, 0, .6]},
            "meet": {"ankr>ankl": [0, .078, 0], "ballr>balll": [0, .078, 0], "kneer>kneel": [None, 0, 0] if up is None else [0, 0, 0]}}
        if up is None: G[f"{n}_{k}"]["meet"]["kneer>kneel"] = [0, .118, 0]; G[f"{n}_{k}"]["points"] |= {"kneel": [None, .062, .29], "ankl": [None, .052, -.01], "balll": [None, .050, None]}
        else: del G[f"{n}_{k}"]["meet"]["kneer>kneel"]; G[f"{n}_{k}"]["points"]["kneer"] = [None, .180 + up, None]; G[f"{n}_{k}"]["like"] = [n + "_low", ["kneel", "ankl", "balll"]]; del G[f"{n}_{k}"]["meet"]["ballr>balll"]; G[f"{n}_{k}"]["meet"]["ankr>ankl"] = [0, .09 if k == "half" else .125, 0]  # the heels stay together, the front of the upper foot lifts
    P[n + "_go"] = {**P[n + "_low"], "hold": KEEPS}; G[n + "_go"] = {"same": n + "_low"}
    run(n, [(0, "low"), (.3, "go"), (.85, "half", 1), (1.4, "top"), (1.9, "top"), (2.6, "half", 1), (3.3, "go")], 1.65, kind="mini")

    # ---- monster walk: half squatting, four short steps forward with the feet kept at hip width; the clip then runs back the same way, which is the walk backward
    n = "banded_monster_walk"; STEP, W, B, FREE = .25, .11, .128, .137; TIP = 13
    L["PLACES"].update({f"over_foot_{x}": {"joint": f"foot_{x}", "at": [0, .40, 0]} for x in "rl"}); ON = lambda x: {f"{k}_{x}": PIN for k in ("heel", "ball", "over_foot")}
    def walk(k, feet, over, z, hold, up=None, y=.888):
        """feet: how far each foot is ahead; over: where the weight is to the side; up: (foot, height of its heel, height of its ball)."""
        f = lambda x: 32 - 62 * (z - .07 - feet[x]); m = {"r": -1, "l": 1}; h = {x: (0, 0) for x in "rl"}
        if up: h[up[0]] = up[1:]
        tip = lambda x: (h[x][0] - h[x][1]) / .137
        pose(f"{n}_{k}", None, S({**LOOSE, "root": {"flexion": TIP}, "neck": {"flexion": -5}, **arm(8, 14, 0, 24, -85), **{f"thigh_{x}": {"flexion": f(x) + (14 if h[x][0] else 0), "abduction": 2, "rotation": 4} for x in "rl"}, **{f"shin_{x}": {"flexion": 32 + (22 if h[x][0] else 0)} for x in "rl"}, "foot": {"dorsiflexion": 8}}), hold=hold, reach=[])
        G[f"{n}_{k}"] = {"free": {**ARMS, **LEGS3B, "root": ["flexion", "side_bend"]}, "within": {"root": 4, "forearm": 6, "shin": 25}, "spread": .03, "bones": 50, "palms": 15, "soles": 40, "weigh": 2, "limits": 1, "margin": 5, "com": [over, z], "spots": {"hipmid": ["pelvis", [0, 0, 0]]},
            "points": {"hipmid": [None, y, None], **{f"{a}_{x}": [m[x] * w, h[x][i], feet[x] + d] for x in "rl" for i, (a, w, d) in enumerate((("heel", W, 0), ("ball", B, FREE)))}}, "faces": {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0], **{f"sole_{x}": [m[x] * .13 * tip(x), 1, tip(x)] for x in "rl"}},
            "bone": {"spine_01>neck_01": [0, cos(radians(TIP)), sin(radians(TIP))], **{f"{p}_{x}>{q}_{x}": [m[x] * v[0], *v[1:]] for x in "rl" for p, q, v in (("upper_arm", "forearm", [.28, -1, .02]), ("forearm", "hand", [.10, -1, .42]))}}}
    feet = {"r": 0, "l": 0}; keys = [(0, "0")]; walk("0", feet, 0, .07, FEET); t = .1; BACK = {"r": -1, "l": 1}
    for i, x in enumerate("rlrl"):
        o = "l" if x == "r" else "r"; A = feet[x]; E = STEP * (i + 1 if i < 3 else 3); E, D = E, E - A; so = feet[o]; s = BACK[o] * .088; z0 = (A + so) / 2 + .07; feet = {**feet, x: E}; z1 = (E + so) / 2 + .07
        walk(f"{i}go", {**feet, x: A}, 0, z0, {**ON(o), f"ball_{x}": PIN}); keys += [(t, f"{i}go")]
        walk(f"{i}off", {**feet, x: A}, s, so + .07 - .03 * (A < so), ON(o), y=.890); keys += [(t + .30, f"{i}off", 1)]
        for q, (u, v, hh, hb) in enumerate(((0, .41, .050, .017), (.33, .54, .090, .058), (.66, .66, .080, .055), (.93, .79, .030, .022))): walk(f"{i}s{q}", {**feet, x: A + D * u}, s * (1 - .25 * (q == 3)), so + .07 + (z1 - so - .07) * .35 * (q == 3), ON(o), up=(x, hh, hb), y=.893); keys += [(t + v, f"{i}s{q}", 1)]
        walk(f"{i}on", feet, 0, z1, {**ON(o), **ON(x)}); keys += [(t + 1.0, f"{i}on")]; t += 1.06
    walk("end", feet, 0, E + .07, ON("l")); G[n + "_end"] = {"same": n + "_3on"}; keys += [(t, "end")]
    clip(n, [(round(t, 3), f"{n}_{k}", *w) for t, k, *w in keys], 1.1); M[n]["band"] = {"kind": "mini", "round": ("foot", "shin"), "up": .085}

    # ---- pull-through: the loop is fixed low behind the body and comes forward between the legs; the hips go back with a flat back and come forward to standing
    n = "band_pull_through"; ST = (.19, 15); BARS = {"bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}; reach = lambda f: (arm(f, -14, -30, 4, -162, 4, -8), None, None, [0, 0, -1])
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}
    for k, tip, leg, f, line, com in (("top", -5, (0, 5, 1, 9, 11), 16, (-1, .24), .055), ("q1", 20, (30, 14, 3, 10, 12), 20, (-1, .12), .075), ("half", 43, (62, 22, 3, 12, 13), 24, (-1, -.10), .07), ("low", 65, (95, 30, 3, 14, 14), 26, (-1, -.42), .07)):
        key(f"{n}_{k}", ST, tip, leg, reach(f), com=com, hub=(.046, None, None), spots={**HUBS, **BARS}, meet=both("bar", "hub", [.2, 0, 0]), palms=8, within={"shin": 8, "upper_arm": 20, "radius": 14, "hand": 24, "forearm": 4})
        G[f"{n}_{k}"]["bone"] |= both("upper_arm", "hand", [-.20, *line])
    run(n, [(0, "top"), (.3, "top"), (.9, "q1", 1), (1.4, "half", 1), (2.1, "low"), (2.4, "low"), (3.1, "half", 1), (3.6, "q1", 1), (4.2, "top"), (4.5, "top")], 2.25, kind="through", post=[0, .10, -1.0], tall=.30, push=[0, -1, 0], over=("pelvis", "thigh"), near=("thigh", "shin", "pelvis"))

    # ---- outward rotation of the right arm: the elbow stays bent at the side, the forearm swings from across the belly to the outside
    n = "band_external_rotation"; ST = (.11, 8); REST = (arm(2, 7, 0, 10, -85), [.22, -1, .0], [.18, -1, .14], [-1, 0, 0])
    for k, rot, a in (("low", -28, -30), ("half", 5, 5), ("top", 40, 42)):
        c, s = cos(radians(a)), sin(radians(a)); r = (arm(3, 9, rot, 90, -85), [.13, -1, .07], [s, 0, c], [-c, 0, s]); k = f"{n}_{k}"
        key(k, ST, 1, TALL, r); g = G[k]; del g["even"]; A = P[k]["angles"]; P[k].pop("base", None)
        P[k]["angles"] = {**fingers("r", GRIP), **fingers("l", LOOSE), **{j: v for j, v in A.items() if j not in ARMS}, **one(r[0], "r"), **one(REST[0], "l")}
        g["bone"] |= {"upper_arm_l>forearm_l": REST[1], "forearm_l>hand_l": REST[2]}; g["faces"]["palm_face_l"] = REST[3]; g["within"] |= {"forearm_r": 8}
    run(n, [(0, "low"), (.3, "low"), (.95, "half", 1), (1.6, "top"), (1.95, "top"), (2.8, "half", 1), (3.6, "low")], 1.75, kind="tube", hands="r", post=[.82, 1.08, .32], tall=1.3, push=[0, 0, 1])
