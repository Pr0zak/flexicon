"""Snatch, power snatch, snatch pull, clean and jerk, hang clean and steep incline press with a barbell; walking lunge with a turn, box jump, tuck jump and split squat hold without weights."""
from copy import deepcopy
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip, back, NOD = (L[k] for k in ("pose", "clip", "back", "NOD"))
    FEET, FLAT, ARMS, LEGS3B, UP, SIT, LEAN, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "SIT", "LEAN", "fl")); PIN = {"pin": True}
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}; TOESUP = {"toes_r": UP, "toes_l": UP}; IN = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}; bare = lambda j: j[:-2] if j[-2:] in ("_r", "_l") else j
    line = lambda deg: {"spine_01>neck_01": [0, cos(radians(deg)), sin(radians(deg))]}
    def run(n, keys, mid, bells=(), setup=None, nopin=True, **kw): clip(n, [(round(t, 4), f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True, **({"setup": setup} if setup else {}), **({"nopin": True} if nopin else {})); M[n].update(kw)
    def take(n, old, *ks, **names):
        """Poses of an older figure under the name of a new one."""
        every = {**{k: k for k in ks}, **names}; at = {was: k for k, was in every.items()}
        for k, was in every.items():
            P[f"{n}_{k}"], g = deepcopy(P[f"{old}_{was}"]), deepcopy(G[f"{old}_{was}"]); G[f"{n}_{k}"] = g
            for w in ("same", "mirror"):
                if w in g: g[w] = f"{n}_{at.get(g[w][len(old) + 1:], g[w][len(old) + 1:])}"
    def again(a, b, hold): P[a] = {**P[b], "hold": hold, "reach": []}; G[a] = {"same": b}

    # ======== barbell
    def key(n, draft, *parts, hold=FEET, setup=None, base="bar_grip", **more):
        pose(n, base, draft, hold=hold, reach=["thigh"] if {"heel", "ball"} <= hold.keys() else [], **({"setup": setup} if setup else {}))
        g = {"spread": .03, "limits": 1, "margin": 4, "even": True}
        for p in (*parts, more):
            for k, v in p.items(): g[k] = {**g[k], **v} if isinstance(v, dict) and k in g else v
        G[n] = g
    def toward(ua=None, fa=None, palm=None):  # where upper arm, forearm and palm point
        return {"free": dict(ARMS), "bone": {**(both("upper_arm", "forearm", ua) if ua else {}), **(both("forearm", "hand", fa) if fa else {})}, "faces": {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": list(palm)} if palm else {}}
    def onbar(half, grip=1, on=None, at=(None, None)):  # both hands on one bar; grip 1 = overhand, -1 = underhand; on = [joint, place in its frame] of the bar's middle
        g = {"free": dict(ARMS), "spots": dict(HUBS), "meet": both("bar", "hub", [.2 * grip, 0, 0])}
        if on: g["spots"]["rest"] = list(on); g["meet"] |= {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}
        else: g["points"] = side("hub", half, *at)
        return g
    def feet(half, out, tip, com, thigh=None, knee=None, hips=None, heel=0):  # both feet on the floor, turned out, the heels `heel` metres up, the trunk tipped forward
        d = (.137 ** 2 - heel ** 2) ** .5; o = radians(out)
        return {"free": {**LEGS3B, "root": ["flexion"], **({"toes": ["extension"]} if heel else {})}, "soles": 40, "weigh": 2, "bones": 60, "com": [None, com], "spots": dict(HIPMID), "faces": dict(TOESUP) if heel else dict(SOLES), "bone": {**line(tip), **(both("thigh", "shin", thigh) if thigh else {})},
                "points": {**side("heel", half + (.137 - d) * sin(o), heel, (.137 - d) * cos(o)), **side("ball", half + .137 * sin(o), 0, .137 * cos(o)), **(side("knee", knee[0], None, knee[1]) if knee else {}), **({"hipmid": [0, hips, None]} if hips else {})}}
    def firm(g):  # every heel and ball counts three times: where a foot is let go and taken up again, a few millimetres would move the whole figure
        again = {f"{q}_{x}{i}": o for x in "rl" for q, o in (("heel", [f"foot_{x}", [.0056 if x == "r" else -.0056, -.0592, -.0243]]), ("ball", [f"toes_{x}", [0, -.014, 0]])) for i in (1, 2)}
        return {**g, "spots": {**g["spots"], **again}, "points": {**g["points"], **{q: g["points"][q[:-1]] for q in again}}}
    def stand(tip, th, sh, ft, ab, rot, twist=-10): return {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": twist if sh > 20 else 0}, "foot": {"dorsiflexion": ft}}
    TOES = {"ball": PIN}; STAY = {"heel": fl, "ball": PIN}; TALL = (5, 4, 2, 8, 9)
    def lifter(n, wide, flat, tips, palm):
        """flat, tips: half the distance between the heels and how far the feet turn out, with the heels down and up."""
        def pull(k, tip, leg, arms, at=None, on=None, heel=0, com=.09, line=None, knee=None, hips=None, ua=None, fa=None, toes=False, drop=0, **more):
            key(f"{n}_{k}", {**stand(tip, *leg), "shin": {"flexion": leg[1], "rotation": -14 * min(1, max(0, (leg[1] - 8) / 24))}, "neck": {"flexion": -tip / 5}, **arms}, onbar(wide, on=on and ["spine_05", [0, *on]], at=at or (None, None)) if at or on or ua else {}, toward(ua, fa, palm if at else None) if at or on or ua else {}, firm(feet(*(tips if heel else flat), tip, com, line, heel=heel, knee=knee, hips=hips)), hold=TOES if heel or toes else {"heel": PIN, "ball": PIN},
                **{"palms": 8, "weigh": 3, "within": {"root": 6 if knee else 2, "forearm": 3 if at else 30, "shin": 25, **({} if at else {"hand": 30, "radius": 30})}, **more})
            for q, a in G[f"{n}_{k}"]["points"].items():
                if q.startswith("heel"): a[1] -= drop
        return pull
    def ends(n, *ks, hold=STAY):  # the clip ends with the heels on the floor itself, as it begins, and not where they came down
        for k in ks: P[f"{n}_{k}0"] = {**P[f"{n}_{k}"], "hold": hold, "reach": []}; G[f"{n}_{k}0"] = {"same": f"{n}_{k}"} if f"{n}_{k}" in {q[1] for q in C[n]["keys"]} else dict(G[f"{n}_{k}"])
    def loose(n, *ks): [P[f"{n}_{k}"].pop(j, None) for k in ks for j in ("hold", "reach")]  # between two stops the figure runs behind the keys: the heels are still down here

    # ---- snatch pull: the pull of the snatch-grip high pull, but the arms stay long and only the shoulders go up
    n = "snatch_pull"; take(n, "snatch_grip_high_pull", "low", "low0", "q1", "q10", "knee", "p1", "p2", "let", "rise", "ext", "dlow")
    wide = lambda f, pro=0, up=0: {"scapula": {"protraction": pro, "elevation": up}, **arm(f, 20, 0, 3, -150, 18)}
    pull = lifter(n, .40, (.118, 17), (.109, 19.7), [-.3, 0, -1])
    for k in ("up", "top", "still"): pull(k, -1, (-2, 4, -22, 5, 8), wide(14, 0, 20), (None, .243), heel=.055, com=.123)
    pull("sink", 0, (2, 5, -6, 5, 8), wide(13, 0, 12), (None, .225), heel=.020, com=.105); pull("flat", 1, (5, 4, 2, 5, 8), wide(13, 0, 5), (None, .205), toes=True, drop=.0005); pull("rest", 1, (5, 4, 2, 5, 8), wide(13), (None, .195), drop=.0005)
    run(n, [(0, "low0"), (.5, "low"), (.9, "q1", 1), (1.2, "knee", 1), (1.43, "p1", 1), (1.58, "let", 1), (1.70, "rise", 1), (1.82, "ext", 1), (1.93, "up", 1), (2.14, "top", 1), (2.36, "still", 1), (2.54, "sink", 1), (2.74, "flat", 1), (2.92, "rest", 1), (3.14, "dlow", 1), (3.36, "p2", 1), (3.66, "p1", 1), (4.16, "knee", 1), (4.56, "q10", 1), (5.06, "low0")], 2.42, ("bar",))

    # ---- snatch and power snatch: from the floor, then as the hang snatch; the power snatch is caught with the thighs well above level, the snatch in the deepest squat
    old = "hang_snatch"; FLOORED = (("low", 62, (128, 76, 13, 9, 11), wide(67, 8), (.224, .137), dict(knee=(.160, .195), hips=.555, com=.085)), ("q1", 60, (106, 52, 8, 8, 10), wide(65, 8), (.36, .173), dict(knee=(.155, .175), com=.085)), ("knee", 50, (80, 32, 4, 8, 9), wide(55, 6), (.51, .184), dict(com=.085)))
    lifted = lambda e, *a: {"scapula": {"elevation": e}, **arm(*a)}
    TURN = {"t1": (lifted(12, 15, 90, -5, 95, -120, 5, -5), (.05, .205), [.95, .20, -.08]), "t2": (lifted(10, 10, 82, 55, 95, -138, 0, -20), (.25, .20), [.95, -.26, .10]), "t3": (lifted(9, 12, 98, 72, 72, -145, -5, -25), (.42, .125), [.93, .14, .14]),
            "t4": (lifted(9, 25, 125, 68, 42, -148, -12, -22), (.54, .05), [.75, .65, .04]), "top": (lifted(10, 30, 150, 62, 5, -150, -20, -20), None, None)}
    THROW = [(.5, "low"), (.9, "q1", 1), (1.2, "knee", 1), (1.43, "p1", 1), (1.60, "let", 1), (1.68, "rise", 1), (1.80, "ext", 1), (1.93, "h1", 1), (2.02, "high", 1), (2.09, "h3", 1), (2.165, "t1", 1), (2.25, "t2", 1)]
    LOWER = [(.28, "t4s", 1), (.15, "t3s", 1), (.15, "t2s", 1), (.17, "t1s", 1), (.23, "d2", 1), (.24, "d1", 1), (.28, "dlow", 1), (.22, "p2", 1), (.28, "p1", 1), (.45, "knee", 1), (.4, "q10", 1), (.5, "low0")]
    for n, deep in (("barbell_snatch", True), ("barbell_power_snatch", False)):
        pull = lifter(n, .37, (.152, 13.5), (.145, 16), [-.3, 0, -1])
        take(n, old, "p1", "let", "rise", "ext", "h1", "high", "h3", "t1", "t2", "stand", "t4s", "t3s", "t2s", "t1s", "d2", "d1", "dlow", "p2", *(("t3", "t4", "85", "50", "25") if deep else ()))
        for k, tip, leg, a, at, kw in FLOORED: pull(k, tip, leg, a, at, **kw)
        for k in ("rise",) if deep else ("let", "rise"): P[f"{n}_{k}"] = {**P[f"{n}_{k}"], "hold": dict(TOES), "reach": []}  # only the balls of the feet are held from the moment the heels begin to rise
        def over(k, turn, tip, leg, line, twist=None):
            a, on, ua = TURN[turn]; lean = radians(tip * .2); a = {**a, "shin": {"flexion": leg[1], "rotation": twist}} if twist else a
            pull(k, tip, leg, a, on=on, ua=ua or [.33, cos(lean), sin(lean)], fa=None if ua else [.28, cos(lean), sin(lean)], line=line, com=.10, margin=6, bones=40, palms=10, within={"root": 2, "upper_arm": 35, "forearm": 30, "hand": 30, "radius": 30, "thigh": 8 if twist else 40, "shin": 6 if twist else 30})
        if deep:
            over("sit", "top", 33, (128, 128, 36, 21, 17), [.48, .12, 1])
            run(n, [(0, "low0"), *THROW, (2.35, "t3", 1), (2.46, "t4", 1), (2.62, "85", 1), (2.95, "sit"), (3.35, "sit"), (3.8, "85", 1), (4.15, "50", 1), (4.36, "25", 1), (4.7, "stand"), (5.2, "stand")], 3.15, ("bar",)); t = 5.2
        else:
            over("t3", "t3", 11, (50, 64, 34, 10.5, 11.5), [.52, -1.2, 1], -29); over("t4", "t4", 12, (54, 68, 35, 11, 12), [.48, -1.08, 1], -29); over("catch", "top", 12, (56, 70, 36, 11, 12), [.46, -1.0, 1], -29); over("25", "top", 6, (29, 42, 28, 11, 12), [.62, -2.5, 1], -29)
            run(n, [(0, "low0"), *THROW, (2.36, "t3", 1), (2.48, "t4", 1), (2.65, "catch"), (2.95, "catch"), (3.3, "25", 1), (3.7, "stand"), (4.3, "stand")], 2.8, ("bar",)); t = 4.3
        for d, k, *w in LOWER: t += d; C[n]["keys"].append((round(t, 2), f"{n}_{k}", *w))
        ends(n, "low", "q1")

    # ---- the clean: from the hang above the knees or from the floor to the front of the shoulders, caught in a full squat, and up
    HIGH = lambda up: {"scapula": {"elevation": up}, **arm(23, 44, -87, 78, -95, 13, 10)}; H2 = lambda up: {"scapula": {"elevation": up}, **arm(34, 54, -80, 100, -90, 16, 6)}; RACKED = {**arm(68.5, 4.4, 51.6, 123.4, -119, -5.4, -110), "scapula": {"protraction": 16, "elevation": 10}}
    T1 = ({"scapula": {"elevation": 12, "protraction": 0}, **arm(5, 56, -25, 100, -95, 2, -10)}, (0, .245), [.83, -.55, -.15]); TM = ({"scapula": {"elevation": 10, "protraction": 5}, **arm(28, 38, 15, 118, -115, -3, -50)}, (.105, .20), [.62, -.76, .25]); T2 = ({"scapula": {"elevation": 10, "protraction": 12}, **arm(55, 18, 35, 122, -120, -5, -90)}, (.165, .125), [.34, -.60, .72])
    near = lambda f, pro=0, up=0: {"scapula": {"protraction": pro, "elevation": up}, **arm(f, 4, 0, 4, -150)}
    def clean(n, wide, flat, tips):
        pull = lifter(n, wide, flat, tips, [0, 0, -1])
        for k, tip, leg, a, at, kw in (("low", 61, (122, 68, 11, 6, 10), near(66, 8), (.224, .135), dict(knee=(flat[0] + .012, .190), hips=.595, com=.085)), ("q1", 58, (100, 46, 6, 6, 9), near(63, 8), (.37, .168), dict(knee=(flat[0] + .006, .174), com=.085)), ("knee", 48, (76, 28, 3, 5, 8), near(54, 6), (.52, .178), dict(com=.085)), ("hang", 46, (74, 30, 4, 5, 8), near(50, 6), (.545, .178), {}),
                                       ("mid", 37, (60, 26, 4, 5, 8), near(36, 5), (.66, .155), {}), ("p1", 27, (42, 20, 4, 5, 8), near(18, 3), (None, .118), {}), *((k, 11, (26, 26, 9, 6, 9), near(12, 1), (None, .165), {}) for k in ("p2", "let")), ("rise", 4, (10, 14, -6, 5, 8), near(13, 0, 5), (None, .19), dict(heel=.014, com=.11)), ("ext", -2, (-3, 3, -22, 5, 8), near(14, 0, 12), (None, .215), dict(heel=.055, com=.125)), ("dlow", 4, (12, 10, 2, 5, 8), near(14), (None, .170), {})): pull(k, tip, leg, a, at, **kw)
        for k, a, on, heel, com, tip, leg in (("high", HIGH(16), (-.27, .178), .050, .12, -1, (0, 8, -18, 5, 8)), ("h2", H2(14), (-.12, .20), .020, .112, 1, (18, 28, 4, 8, 11)), ("dh2", H2(10), (-.12, .20), 0, .09, 1, TALL), ("dhigh", HIGH(8), (-.27, .178), 0, .09, 1, TALL)): pull(k, tip, leg, a, on=on, heel=heel, com=com, ua=None)
        for k, (a, on, ua), tip, leg, line in (("t1", T1, 5, (32, 44, 15, 9, 12), [.50, -2.1, 1]), ("tm", TM, 9, (46, 60, 22, 12, 14), [.43, -1.45, 1]), ("t2", T2, 15, (62, 76, 28, 14, 15), [.38, -.95, 1]), ("d2", T2, 1, TALL, None), ("dm", TM, 1, TALL, None), ("d1", T1, 1, TALL, None)):
            pull(k, tip, leg, a, on=on, ua=ua, line=line, margin=7, bones=30, toes=k == "t1", within={"root": 2, "upper_arm": 30, "forearm": 20, "hand": 30, "radius": 30, "shin": 25})
        for k, tip, leg, line in (("85", 28, (95, 97, 33, 17, 16), [.34, -.42, 1]), ("low", 32, (120, 122, 36, 16, 16), [.33, .0, 1]), ("50", 16, (59, 62, 21, 14, 15), [.40, -1.05, 1]), ("25", 6, (30, 34, 14, 10, 13), [.55, -3.0, 1]), ("stand", 2, (6, 4, 3, 7, 10), None)):
            pull("sit" if k == "low" else k, tip, leg, RACKED, line=line, com=.095, margin=3, within={"root": 1})
        loose(n, "let"); P[n + "_rise"]["hold"] = dict(TOES)
    CATCH = [("let", 0), ("rise", .155), ("ext", .23), ("high", .34), ("h2", .45), ("t1", .56), ("tm", .67), ("t2", .79), ("85", .99)]; RISE = [(.45, "85", 1), (.35, "50", 1), (.22, "25", 1)]
    DROP = [(.28, "d2", 1), (.15, "dm", 1), (.15, "d1", 1), (.17, "dh2", 1), (.22, "dhigh", 1), (.28, "dlow", 1), (.26, "p1", 1)]
    def go(keys, t, steps):
        for d, *k in steps: t += d; keys.append((t, *k))
        return t
    n = "hang_clean"; clean(n, .262, (.140, 15), (.132, 17.6)); keys = [(0, "hang0"), (.5, "hang"), (.74, "p1", 1), *((.92 + d, k, 1) for k, d in CATCH), (2.3, "sit"), (2.8, "sit")]
    t = go(keys, 2.8, [*RISE, (.38, "stand"), (.5, "stand"), *DROP, (.26, "mid0", 1), (.28, "hang0")]); run(n, keys, 2.55, ("bar",)); ends(n, "hang", "mid")

    # ---- clean and jerk: the clean from the floor, then the split jerk
    n = "barbell_clean_and_jerk"; clean(n, .255, (.125, 14), (.119, 18.4)); P[n + "_let"] |= {"hold": dict(TOES), "reach": []}; JERK = [(t, k[len("split_jerk_"):], *w) for t, k, *w in C["split_jerk"]["keys"][1:]]
    take(n, "split_jerk", **{f"j_{k}": k for _, k, *_ in JERK})
    keys = [(0, "low0"), (.5, "low"), (.9, "q1", 1), (1.25, "knee", 1), (1.5, "p1", 1), *((1.68 + {"let": .02, "rise": .09}.get(k, d), k, 1) for k, d in CATCH), (3.05, "sit"), (3.3, "sit")]
    t = go(keys, 3.3, [*RISE, (.38, "stand"), (.5, "j_rack")]); keys += [(t + a, f"j_{k}", *w) for a, k, *w in JERK]; t = keys[-1][0]
    go(keys, t, [*DROP, (.42, "knee", 1), (.38, "q10", 1), (.5, "low0")]); run(n, keys, 7.0, ("bar",)); ends(n, "low", "q1")

    # ---- high incline press: the incline press with the back rest 60 degrees up; the bar goes straight up from the upper chest
    n = "barbell_high_incline_bench_press"; W = .31; T = radians(21)
    BODY = {"root": {"flexion": -36}, "thigh": {"flexion": 54, "abduction": 14, "rotation": 8}, "shin": {"flexion": 96}, "foot": {"dorsiflexion": 0}}
    for k, pro, nod, a, (z, y), ua, fa in (("low", -10, -2, arm(24, 44, 0, 108, -150), (0, 0), [.66, -.74, .32], [.02, 1, .0]), ("q1", -7, -3, arm(50, 44, 0, 96, -150), (.081, .061), [.82, -.25, .50], None), ("half", -4, -3, arm(82, 38, 0, 74, -150), (.159, .122), [.78, .30, .50], None), ("q25", -2, -3, arm(100, 30, 0, 58, -150), (.205, .160), [.67, .58, .38], None), ("q3", 0, -2, arm(114, 20, 0, 44, -150), (.252, .197), [.55, .80, .27], None),
                                           ("q35", 0, -2, arm(124, 14, 0, 33, -150), (.283, .2225), [.47, .9, .17], None), ("q4", 1, -1, arm(134, 8, 0, 21, -150), (.322, .254), [.38, 1, .09], None), ("q5", 2, 0, arm(143, 3, 0, 12, -150), (.361, .285), [.30, 1, .05], None), ("top", 2, 0, arm(151, -2, 0, 5, -150), None or (None, None), [.22, 1, .02], [.20, 1, .02])):
        key(f"{n}_{k}", {**BODY, "neck": {"flexion": nod}, "scapula": {"protraction": pro}, **a}, onbar(W, on=None if z is None else ["spine_05", [0, .095 + y * cos(T) + z * sin(T), .120 + z * cos(T) - y * sin(T)]]), toward(ua, fa, [0, .5, 1]), hold=SIT, setup="seat", spread=.015, palms=6, bones=12, within={"hand": 32})
    run(n, [(0, "top"), (.3, "top"), (.6, "q5", 1), (.75, "q4", 1), (.86, "q35", 1), (.97, "q3", 1), (1.15, "q25", 1), (1.33, "half", 1), (1.63, "q1", 1), (2.0, "low"), (2.3, "low"), (2.7, "q1", 1), (3.0, "half", 1), (3.17, "q25", 1), (3.33, "q3", 1), (3.45, "q35", 1), (3.58, "q4", 1), (3.75, "q5", 1), (4.1, "top")], 2.15, ("bar",), setup="seat", nopin=False, slopes=[{**LEAN[0], "tilt": -60}])

    # ======== body weight
    # ---- walking lunge with a turn: the walking lunge, both arms straight ahead all the way; at the bottom the chest and the arms turn over the front leg and back
    n, old = "walking_lunge_with_twist", "bodyweight_walking_lunge"; TURNED = 40; AHEAD = 84
    take(n, old, *(k[len(old) + 1:] for k in P if k.startswith(old + "_")))
    def ahead(k, t=0):  # the chest and the arms turned t degrees to the right
        p, g = P[f"{n}_{k}"], G[f"{n}_{k}"]; r, u = radians(t), radians(AHEAD); w = .07; tip = p["angles"].get("root", {}).get("flexion", 0)
        p["angles"] = {**{j: v for j, v in p["angles"].items() if bare(j) not in ARMS}, **arm(AHEAD + tip, 0, 0, 6, -85), **({**back(0, -t * .95), **NOD(0, -4 * t / TURNED)} if t else {})}
        if "same" in g or "mirror" in g: return
        way = lambda x: [x * w * cos(r) - sin(u) * sin(r), -cos(u), sin(u) * cos(r) + x * w * sin(r)]
        g["bone"] = {**{j: v for j, v in g["bone"].items() if "arm" not in j}, "upper_arm_r>hand_r": way(-1), "upper_arm_l>hand_l": way(1)}; g["faces"] = {**g["faces"], "palm_face": [cos(r), 0, sin(r)], "palm_face_l": [-cos(r), 0, -sin(r)]}
    for k, t in (("t1", TURNED / 2), ("t2", TURNED)): take(n, old, **{k: "low"}); ahead(k, t)
    for k in [k[len(n) + 1:] for k in P if k.startswith(n + "_") and k[len(n) + 1:] not in ("t1", "t2")]: ahead(k)
    for k in ("t1", "t2"): take(n, old, **{f"l_{k}": "l_low"}); G[f"{n}_l_{k}"] = {"mirror": f"{n}_{k}"}
    keys = []; more = 0; EXTRA = [(.38, "t1", 1), (.36, "t2"), (.35, "t2"), (.36, "t1", 1)]
    for t, k, *w in C[old]["keys"]:
        k = k[len(old) + 1:]; x = "l_" if k.startswith("l_") else ""
        if k == x + "push":
            a = keys[-1][0]; was = a - more
            for d, q, *v in EXTRA: a += d; keys.append((a, x + q, *v))
            more = a + .38 - t
        keys.append((t + more, k, *w))
    run(n, keys, next(t for t, k, *_ in keys if k == "t2") + .15)

    # ---- split squat hold: the lower half of the split squat with empty hands at the sides, and still there for four seconds
    n = "split_squat_isometric_hold"; take(n, "goblet_split_squat", "top", "go", "q1", "half", "q3", "low")
    for k in ("top", "go", "q1", "half", "q3", "low"):
        p, g = P[f"{n}_{k}"], G[f"{n}_{k}"]; p["angles"] = {**{j: v for j, v in p["angles"].items() if bare(j) not in (*ARMS, "scapula")}, **FLAT, **arm(3, 8, 0, 8, -85)}; p.pop("base", None)
        g.pop("meet"); g["faces"] = {**g["faces"], **IN}; g["palms"] = 15; g["within"] = {**g["within"], "forearm": 6, "upper_arm": 30}; g["bone"] = {**{j: v for j, v in g["bone"].items() if "arm" not in j}, **both("upper_arm", "hand", [.20, -1, .05]), "spine_01>neck_01": [0, 1, .03]}
    G[f"{n}_low"]["points"] |= {"knee_l": [.085, .045, None]}
    run(n, [(0, "top"), (.3, "go"), (.8, "q1", 1), (1.2, "half", 1), (1.6, "q3", 1), (2.1, "low"), (6.1, "low"), (6.6, "q3", 1), (7.0, "half", 1), (7.4, "q1", 1), (7.9, "go")], 4.1)

    # ---- jumps. Nothing holds the figure while it is in the air (AIR, as in the jumping jack): it flies as the time between the two keys says
    AIR = {"b3move_air_a": {"anchor": "b3move_air_b"}, "b3move_air_b": {"anchor": "b3move_air_a"}}; HEELS = {"heel": fl, "ball_r": PIN, "ball_l": PIN}; TIPS = {"ball_r": PIN, "ball_l": PIN}
    leg = lambda a, b, c, t=0, ab=1, rot=4, turn=0: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b, "rotation": turn}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    def jump(k, tip, l, reach, d, hold, points, faces=SOLES, thigh=None, com=.08, free={}, setup=None, bones={}, **more):
        pose(k, None, {**FLAT, "root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, **l, **arm(reach + tip, 6, 0, 8, -85)}, hold=hold, reach=[], **({"setup": setup} if setup else {}))
        G[k] = {"spread": .03, "bones": 40, "limits": 1, "margin": 3, "free": {**ARMS, **LEGS3B, "root": ["flexion"], **free}, "even": True, "soles": 40, "palms": 12, "weigh": 3, **({"com": [None, com]} if com is not None else {}), "points": points, "faces": {**faces, **IN},
                "within": {"root": 6, "thigh": 35, "shin": 30, "foot": 20, "forearm": 6, **more.pop("within", {})}, "bone": {**line(tip), **both("upper_arm", "hand", d), **(both("thigh", "shin", thigh) if thigh else {}), **bones}, **more}
        if hold is None: P[k].pop("hold"); P[k].pop("reach")
    BEND = {"toes": ["extension"]}

    # ---- tuck jump: a short dip, straight up, both knees to the chest at the top, the legs open again and land on bent knees
    n = "tuck_jump"; W, B = .128, .176; take(n, "jump_squat", "stand", "go", "ease", "dip", "half", "rise", "drive", "toe", "off", "land", "give", "end", "rest"); again(n + "_spring", n + "_half", TIPS)
    jump(n + "_tuck", 16, leg(138, 128, -8, 0, 8, 8), 84, [.20, -.10, 1], None, {**side("ball", .15, None, None), **side("knee", .15, None, None)}, {}, com=None, bones={**both("thigh", "shin", [.13, .48, 1]), **both("shin", "foot", [0, -.80, -.60])})
    jump(n + "_open", 10, leg(62, 72, -14, 4, 6, 9), 100, [.22, .15, 1], None, {**side("ball", B, None, None), **side("heel", W + .01, None, None)}, {}, com=None)
    jump(n + "_up", 6, leg(66, 84, -28, 10, 5, 8), 118, [.18, .40, 1], None, {**side("ball", .165, None, None), **side("knee", .15, None, None)}, {}, com=None)
    run(n, [(0, "stand"), (.3, "go"), (.5, "ease", 1), (.7, "dip", 1), (1.05, "half"), (1.13, "spring"), (1.33, "rise", 1), (1.43, "drive", 1), (1.48, "toe", 1), (1.5333, "off", 1), (1.67, "up", 1), (1.82, "tuck", 1), (1.98, "open", 1), (2.1333, "land"), (2.40, "give"), (2.7, "dip", 1), (2.9, "ease", 1), (3.15, "end"), (3.5, "rest")], 1.82)

    # ---- box jump: both feet jump on to a box 28 cm high and land whole; the figure stands up there and steps back down, the left foot first. The way down is that of the step-up with knee raise
    n = "box_jump"; old = "step_up_knee_raise"; H, Z, EDGE = .28, .33, .305; W, B, F = .084, .109, .1345; box = "b19bod_box"; on = {"prop": "box"}
    low = {**side("heel", W, .002, 0), **side("ball", B, 0, F)}; high = {**side("heel", W, H + .002, Z), **side("ball", B, H, Z + F)}
    PROPPED = {"b3l_heel_r": on, "b3l_ball_r": on, "b3l_heel_l": on, "b3l_ball_l": on, "b19bod_behind_r": {"prop": "box", "face": "back"}}; j = lambda k, *a, **kw: jump(f"{n}_{k}", *a, **{"setup": box, **kw})
    j("stand", 1, leg(4, 4, 1), 0, [.16, -1, .04], FEET, low, com=.07, within={"shin": 4}); again(n + "_go", n + "_stand", HEELS)
    for k, tip, l, r, d, th in (("ease", 6, (17, 18, 7), 0, [.16, -1, -.05], [.12, -3.9, 1]), ("dip", 14, (36, 38, 15), -14, [.16, -1, -.25], [.14, -2.0, 1]), ("low", 28, (70, 70, 24), -34, [.18, -1, -.62], [.17, -.85, 1])): j(k, tip, leg(*l, rot=8), r, d, HEELS, low, thigh=th)
    again(n + "_spring", n + "_low", TIPS)
    j("rise", 20, leg(50, 52, 16, rot=8), 10, [.16, -1, .18], TIPS, {**low, **side("heel", W, .014, 0)}, thigh=[.14, -1.35, 1], com=.115, margin=7)
    j("drive", 12, leg(24, 28, -4, 14, rot=7), 62, [.16, -.5, 1], TIPS, {**side("ball", B, 0, F), **side("heel", W + .001, .04, None)}, TOESUP, [.10, -3.2, 1], .155, BEND, within={"toes": 15})
    j("toe", 8, leg(12, 16, -20, 26), 92, [.15, .05, 1], TIPS, {**side("ball", B, 0, F), **side("heel", W + .003, .070, None)}, TOESUP, None, .180, BEND, within={"toes": 15})
    j("off", 6, leg(4, 8, -32, 36), 112, [.15, .40, .95], AIR, side("ball", B, 0, F), TOESUP, None, .195, BEND)
    AIRY = {**side("ball", B, None, None), **side("knee", .11, None, None)}
    j("fold", 12, leg(66, 98, -16, 8), 112, [.15, .40, 1], None, AIRY, {}, com=None, setup=None, bones={**both("thigh", "shin", [.10, -.42, 1]), **both("shin", "foot", [0, -.50, -.87])}); j("tuck", 18, leg(92, 104, 4), 98, [.15, .15, 1], None, AIRY, {}, com=None, setup=None, bones={**both("thigh", "shin", [.10, .0, 1]), **both("shin", "foot", [0, -.94, -.33])}); j("reach", 24, leg(94, 84, 16), 84, [.16, -.10, 1], None, AIRY, {}, com=None, setup=None)
    j("land", 26, leg(84, 76, 20, rot=8), 74, [.17, -.25, 1], PROPPED, high, thigh=[.16, -.62, 1], com=Z + .065)
    HELD = {**{f"b3l_{q}_{x}": on for q in ("heel", "ball") for x in "rl"}, **{f"{q}_{x}": PIN for q in ("heel", "ball") for x in "rl"}, "b19bod_behind_r": {"prop": "box", "face": "back"}}
    j("give", 32, leg(96, 92, 29, rot=8), 58, [.17, -.55, 1], HELD, high, thigh=[.17, -.38, 1], com=Z + .07)
    for k, tip, l, r, d, th in (("up1", 20, (58, 58, 21), 30, [.16, -1, .45], [.14, -1.1, 1]), ("up2", 8, (25, 26, 10), 12, [.16, -1, .18], [.12, -2.9, 1])): j(k, tip, leg(*l, rot=7), r, d, HELD, high, thigh=th, com=Z + .075)
    j("top", 1, leg(4, 4, 1), 0, [.16, -1, .04], HELD, high, com=Z + .07, within={"shin": 4})
    # from here the two sides differ: the weight goes over the right foot, the left one goes back and down
    take(n, old, **{f"s_{k}": k for k in ("free", "set", "off", "tip", "lean", "heel", "rise")}); G[n + "_s_set"] = deepcopy(G[n + "_s_off"])
    HOLDR = P[f"{old}_rise"]["hold"]; RIGHT = {"heel_r": [-W, H + .002, Z], "ball_r": [-B, H, Z + F]}; STANDL = {"heel_l": PIN, "ball_l": PIN, "b7l_over_l": PIN}; LAIN = {"heel_l": [W - .021, .002, 0], "ball_l": [B - .021, 0, F]}
    for k in ("free", "set", "off", "tip", "lean", "heel", "rise"):  # the feet where the jump put them
        q = G[f"{n}_s_{k}"]["points"]; q |= {**RIGHT, "ball_l": [B, q["ball_l"][1], F]}; q["heel_l"] = [W, *q.get("heel_l", [None] * 3)[1:]]
    for k in ("set", "off", "tip", "lean", "heel"):  # the whole figure stands a little to the side when the left foot comes down
        q = G[f"{n}_s_{k}"]["points"]; q["ball_l"][0] -= .021; q["heel_l"][0] -= .021
    G[n + "_s_lean"]["points"]["hipmid"][2] += .02
    def step(k, tip, r, l, hold, points, flats, com, hips=None, lines={}, **more):
        pose(f"{n}_{k}", None, {**FLAT, "root": {"flexion": tip}, "neck": {"flexion": -tip / 3}, **one(r, "r"), **one(l, "l"), **arm(2 + tip, 7, 0, 8, -85)}, hold=hold, reach=[], setup=box)
        G[f"{n}_{k}"] = {"spread": .03, "bones": 40, "limits": 1, "margin": 4, "free": {**ARMS, **LEGS3B, "root": ["flexion", "side_bend"], **{t: ["extension"] for t in flats if t[:4] == "toes"}}, "soles": 200, "palms": 12, "spots": HIPMID, "within": {"root": 4, "foot": 30, "shin": 30, "thigh": 30, "forearm": 6, **more.pop("within", {})},
                         "points": {**points, **({"hipmid": hips} if hips else {})}, "faces": {**IN, **{q: UP for q in flats}}, "com": list(com), "weigh": 3, "bone": {**line(tip), **both("upper_arm", "hand", [.17, -1, .04]), **lines}, **more}
    S0 = leg(4, 4, 1); ONL = {"heel_l": [W, H + .002, Z], "ball_l": [B, H, Z + F]}
    step("over", 1, S0, S0, HELD, {**RIGHT, **ONL}, ("sole_r", "sole_l"), (-.088, Z + .07), within={"shin": 4}); again(n + "_lone", n + "_over", HOLDR)
    step("peel", 2, leg(8, 10, 3), leg(24, 44, 6), HOLDR, {**RIGHT, "ball_l": [.111, H + .045, Z + F - .045], "heel_l": [.088, H + .060, None]}, ("sole_r",), (-.089, Z + .068))
    step("back", 5, leg(20, 24, 8), leg(18, 62, 4), HOLDR, {**RIGHT, "ball_l": [.112, H + .10, Z - .04], "heel_l": [.09, None, None], "knee_l": [.115, None, None]}, ("sole_r",), (-.089, Z + .065))
    # and the right foot after it
    step("s_low", 1, leg(70, 80, 8), S0, {**P[f"{old}_low"]["hold"]}, {**RIGHT, **LAIN}, ("sole_r", "sole_l"), (None, None), [.065, None, .06], within={"shin_l": 5})
    step("lean2", 1, leg(66, 74, 6), leg(4, 5, 1), {**P[f"{old}_low"]["hold"]}, {**RIGHT, **LAIN}, ("sole_r", "sole_l"), (.088, .075), within={"shin_l": 5}); again(n + "_left", n + "_lean2", STANDL)
    step("lift", 2, leg(64, 92, -2), leg(4, 6, 2), STANDL, {**LAIN, "ball_r": [-.112, H + .05, .30], "heel_r": [-.09, None, None], "knee_r": [-.11, None, None]}, ("sole_l",), (.092, .075), within={"shin_l": 5})
    step("pass", 2, leg(36, 66, -2), leg(4, 7, 2), STANDL, {**LAIN, "ball_r": [-.112, .15, .15], "heel_r": [-.09, None, None], "knee_r": [-.10, None, None]}, ("sole_l",), (.090, .075), within={"shin_l": 5})
    step("near", 1, leg(12, 20, 4), leg(4, 5, 1), STANDL, {**LAIN, "heel_r": [-W - .021, .034, 0], "ball_r": [-B - .021, .030, F]}, ("sole_r", "sole_l"), (.088, .073), within={"shin_l": 5})
    step("touch", 1, S0, S0, {**STANDL, "heel_r": fl, "ball_r": fl}, {**LAIN, "heel_r": [-W - .021, .002, 0], "ball_r": [-B - .021, 0, F]}, ("sole_r", "sole_l"), (.085, .072), within={"shin": 4})
    for k in ("stand", "ease", "dip", "low", "rise", "land", "give", "up1", "up2", "top"): G[f"{n}_{k}"].setdefault("spots", {}); G[f"{n}_{k}"] = firm(G[f"{n}_{k}"])
    for k in ("stand", "go", "ease", "dip", "low", "spring", "rise", "drive", "toe", "off", "left", "lift", "pass", "near", "touch"): P[f"{n}_{k}"].pop("setup")  # on the floor alone
    G[n + "_s_free"]["com"] = [-.070, .400]; G[n + "_s_set"]["com"] = [-.055, .400]
    G[n + "_end"] = {**deepcopy(G[n + "_stand"])}; P[n + "_end"] = {**P[n + "_stand"], "hold": {"heel_l": PIN, "ball_l": PIN, "heel_r": fl, "ball_r": fl}}
    run(n, [(0, "stand"), (.3, "go"), (.5, "ease", 1), (.72, "dip", 1), (1.05, "low"), (1.13, "spring"), (1.32, "rise", 1), (1.42, "drive", 1), (1.47, "toe", 1), (1.5333, "off", 1), (1.65, "fold", 1), (1.78, "tuck", 1), (1.92, "reach", 1), (2.0333, "land"), (2.3, "give"), (2.65, "up1", 1), (2.95, "up2", 1), (3.35, "top"), (3.7, "over"), (3.75, "lone"), (3.93, "peel", 1), (4.12, "back", 1), (4.45, "s_rise", 1), (4.8, "s_free"), (4.87, "s_set"), (5.1, "s_tip", 1), (5.3, "s_lean", 1), (5.55, "s_heel", 1), (5.9, "s_low"), (6.2, "lean2"), (6.25, "left"), (6.55, "lift", 1), (6.85, "pass", 1), (7.15, "near", 1), (7.35, "touch"), (7.7, "end"), (8.0, "end")], 2.3, setup=box)
