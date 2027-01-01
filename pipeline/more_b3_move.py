"""Bodyweight work that moves about: push-ups with the hands or the feet on a bench, jumping jack, inchworm, bear crawl."""

from math import acos, asin, atan2, cos, degrees, radians, sin

def add(L):
    P, C, G, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "SETUPS", "PLACES"))
    pose, clip = L["pose"], L["clip"]
    FLAT, ARMS, UP, fl, PALMS, S = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "PALMS", "S"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}
    CHEST = {"chest": ["spine_05", [0, -.108, .172]]}; BALLS = ["ball_r", "ball_l"]; TOES = {"toes_r": UP, "toes_l": UP}
    SOLES = {"sole_r": UP, "sole_l": UP}; INWARD = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    ROOT = {"root": ["flexion"]}; ARM = {**ARMS, "hand": ["flexion", "deviation"]}; FOOT = {"thigh": ["abduction"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}
    BACK = {"thigh": {"flexion": 0, "abduction": 3, "rotation": -20}, "shin": {"flexion": 2}, "toes": {"extension": 64}}

    # ---- push-ups on a bench that stands across: one line from head to heels; the chest comes down to the height of the hands
    TOP, LOW = .42, .25  # a bench for the hands, a lower one for the feet
    def across(name, z, TOP): SETUPS[name] = {"props": [{"id": "pad", "kind": "box", "at": [0, TOP - .035, z], "size": [1.10, .07, .28], "finish": "rubber", "edge": .02}] + [
        {"id": f"{k}_{i}", "kind": "box", "at": [x, h, z], "size": size, "finish": "steel", "edge": .005} for i, x in (("a", .43), ("b", -.43)) for k, h, size in (("leg", (TOP - .07) / 2, [.05, TOP - .07, .05]), ("foot", .02, [.06, .04, .34]))]}
    def pushup(i, bench, hands, feet, hold, keys):
        first = f"{i}_top"
        for k, root, arm, abd, bend, foot, chest, line, *nod in sorted(keys, key=lambda v: v[0] != "top"):
            n = f"{i}_{k}"; straight = k == "top"
            pose(n, None, {**FLAT, **BACK, "root": {"flexion": root}, "neck": {"flexion": nod[0] if nod else -6}, "upper_arm": {"flexion": arm, "abduction": abd, "rotation": -30}, "forearm": {"flexion": bend}, "radius": {"supination": -140}, "hand": {"flexion": -88}, "foot": {"dorsiflexion": foot}}, hold=hold, setup=bench, reach=["upper_arm"])
            G[n] = {"free": {**ARM, **ROOT, **FOOT}, "spread": .05, "palms": 25, "soles": 50, "faces": {**PALMS, **TOES}, "limits": 3, "margin": 2, "even": True, "bones": 40, "spots": CHEST, **({"like": [first, BALLS]} if k != "top" else {}), "within": {"root": 8, "toes": 12, "foot": 15, "forearm": 5 if straight else 40},
                    "points": {**side("flat_palm", .215, hands + .006, 0), **(side("ball", .07, feet + .002, None) if straight else {}), **({"chest": [None, chest, None]} if chest else {})}, "bone": two("upper_arm", "hand" if straight else "forearm", *line)}
        q = lambda t: [(t, f"{i}_q1", 1)] if f"{i}_q1" in P else []
        clip(i, [(0, first), (.3, first), *q(.75), (1.1, f"{i}_mid", 1), (1.9, f"{i}_low"), (2.1, f"{i}_low"), (2.8, f"{i}_mid", 1), *q(3.1), (3.5, first)], 2, loop=True, setup=bench)
    across("b3move_hands", 1.30, TOP); across("b3move_feet", -.02, LOW)
    pushup("incline_push_up", "b3move_hands", TOP, 0, {"flat_palm": {"prop": "pad"}, "ball": fl}, (("top", 47, 70, 0, 4, 13, None, (.06, -1, .22)), ("mid", 56, 32, 22, 58, 20, TOP + .18, (.75, -.55, -.7)), ("low", 66, -2, 34, 100, 26, TOP + .03, (.75, .15, -1))))
    pushup("decline_push_up", "b3move_feet", 0, LOW + .010, {"flat_palm": fl, "toes": {"prop": "pad"}}, (("q1", 84, 58, 11, 30, 24, None, (.25, -.95, -.35), -8), ("top", 81, 78, 0, 4, 20, None, (.06, -1, -.13)), ("mid", 88, 40, 22, 58, 29, .20, (.98, -.45, -.8), -11), ("low", 95, 8, 34, 98, 33, .07, (.92, .2, -1), -17)))

    # ---- jumping jack: the jump is the one that comes with the rig (its poses jack_1 to jack_20, 0.12 s in the air each way); here it starts and ends standing at ease.
    # Nothing holds the figure while it is in the air: AIR names one place of the body twice, which tells the rig that it flies.
    AIR = {"b3move_air_a": {"anchor": "b3move_air_b"}, "b3move_air_b": {"anchor": "b3move_air_a"}}
    for k in "ab": PLACES[f"b3move_air_{k}"] = {"joint": "pelvis", "at": [0, .12, .12]}
    i = "jumping_jack"; GROUND = {"ball_r": fl, "ball_l": {"pin": True}}; BACKWARD = {"ball_l": fl, "ball_r": {"pin": True}}
    STEPS = [(0, 1), (.0243, 2), (.052, 3), (.0877, 4), (.1333, 5), (.25, 6), (.3667, 7), (.4123, 8), (.448, 9), (.4757, 10), (.5, "out")]
    STEPS += [(round(t + .5, 4), 11 + k if k else "out") for k, (t, _) in enumerate(STEPS[:-1])][1:] + [(1, 1)]
    for _, k in STEPS: pose(f"{i}_{k}", f"jack_{k}", {"root": {"flexion": 2.1}} if k == 5 else None, **({"hold": AIR if k in (5, 15) else BACKWARD if k in range(18, 21) else GROUND} if k not in (6, 7, 16, 17) else {}))  # without a hold the one before goes on
    pose(f"{i}_stand", "jack_hands", {"thigh": {"flexion": 4, "abduction": -1, "rotation": 4}, "shin": {"flexion": 6, "rotation": -10}, "foot": {"dorsiflexion": 2}, "upper_arm": {"flexion": 4, "abduction": 6}, "forearm": {"flexion": 8}, "radius": {"supination": -80}}, hold=GROUND)
    G[f"{i}_stand"] = {"free": {**ARMS, **L["LEGS3B"], "root": ["flexion"]}, "soles": 40, "bones": 40, "palms": 15, "spread": .04, "even": True, "limits": 1, "margin": 2, "within": {"forearm": 8}, "points": {**side("heel", .050, 0, 0), **side("ball", .0755, 0, None)}, "faces": {**SOLES, **INWARD}, "com": [None, .07], "bone": {**two("upper_arm", "hand", .17, -1, .04), "spine_01>neck_01": [0, 1, 0]}}
    for a, b in (("down", 1), ("end", "stand")): P[f"{i}_{a}"] = {**P[f"{i}_{b}"], "hold": BACKWARD}
    G[f"{i}_end"] = G[f"{i}_stand"]
    clip(i, [(0, f"{i}_stand"), (.3, f"{i}_stand")] + [(round(.75 + t + (.25 if t > .5 else 0), 4), f"{i}_{k}", *([] if t in (0, .5, 1) else [1])) for t, k in STEPS[:11]] + [(1.5, f"{i}_out")] + [(round(1 + t, 4), f"{i}_{k}", *([] if t == 1 else [1])) for t, k in STEPS[11:-1]] + [(2, f"{i}_down"), (2.5, f"{i}_end")], 1.37, loop=True, nopin=True)

    # ---- inchworm: from standing the hands go to the floor, walk out to a plank and walk back; the feet stay
    PIN = {"pin": True}; flip = lambda s: {"r": "l", "l": "r"}[s]
    HEEL, BALL, NEAR, FAR = .08, .11, .33, 1.42  # half the distance between the heels and between the balls, the nearest and the furthest place of the hands in front of the heels
    LEANS = ((.33, -5), (.53, 7), (.70, 18), (.88, 31), (1.06, 44), (1.24, 57), (1.42, 70))  # how far the legs lean forward with the hands at that place
    def leaning(z):
        for (a, u), (b, v) in zip(LEANS, LEANS[1:]):
            if z <= b + 1e-6: return u + (v - u) * (z - a) / (b - a)
    def folded(z, lean, knee):
        """Draft of both arms and legs straight, or the knees a little bent: hips over the leaning legs, hands at z on the floor."""
        up = max(0, lean + knee / 2 - 24); c, s = cos(radians(up)), sin(radians(up))  # the heels leave the floor when the ankles are bent 24 degrees
        ankle = (.137 - .115 * c + .065 * s, .02 + .065 * c + .115 * s); hip = (ankle[0] + .83 * sin(radians(lean)), ankle[1] + .83 * cos(radians(lean)))
        d = ((z - .04 - hip[0]) ** 2 + (hip[1] - .03) ** 2) ** .5; a, b = .50, .54; d = min(d, a + b - .01)
        trunk = atan2(z - .04 - hip[0], hip[1] - .03) + acos((a * a + d * d - b * b) / (2 * a * d)); pitch = 180 - degrees(trunk)  # forward of straight down; 0 is upright
        arm = degrees(asin(max(-1, min(1, (z - .04 - hip[0] - a * sin(trunk)) / b))))
        return {**FLAT, **L["back"](22 * max(0, 1 - (z - NEAR) / .5)), "root": {"flexion": pitch}, "neck": {"flexion": -4}, "thigh": {"flexion": pitch - lean + knee / 2, "abduction": 0, "rotation": -22}, "shin": {"flexion": knee}, "foot": {"dorsiflexion": lean + knee / 2 - up, "inversion": 10}, "toes": {"extension": up},
                "upper_arm": {"flexion": pitch + arm, "abduction": 0, "rotation": -30}, "forearm": {"flexion": 1}, "radius": {"supination": -135}, "hand": {"flexion": arm - 90}}
    AHEAD = {"hand_r>middle_01_r": [-.08, .05, 1], "hand_l>middle_01_l": [.08, .05, 1]}  # the fingers of a hand on the floor point forward in every key, so that it does not turn there
    flatdown = lambda up: {k: v for k, v in AHEAD.items() if k[5] != up}
    i = "inchworm"; X = .19
    def worm(n, r, l, hold, up=None, com=None):  # r, l: where the hands are; up: the hand in the air
        z = (r + l) / 2; lean = leaning(z); flat = lean < 22; knee = 22 - 16 * min(1, (z - NEAR) / .37)
        pose(f"{i}_{n}", None, S({**folded(z, lean, knee), **({f"forearm_{up}": {"flexion": 24}, f"upper_arm_{up}": folded(z, lean, knee)["upper_arm"], f"hand_{up}": {"flexion": -50}} if up else {})}), hold=hold, reach=["thigh"] if "heel_r" in hold else [])
        G[f"{i}_{n}"] = {"free": {**ARM, **ROOT, "thigh": ["flexion", "abduction", *(["rotation"] if flat else [])], "shin": ["flexion"], "foot": ["dorsiflexion", "inversion"], **({} if flat else {"toes": ["extension"]})}, "spread": .05, "palms": 25, "soles": 40, "bones": 40, "limits": 1, "margin": 3, "floor": .5, "sink": 4,
            "bone": {**flatdown(up), **({} if flat else {f"thigh_{x}>shin_{x}": [0, -cos(radians(lean - knee / 2)), -sin(radians(lean - knee / 2))] for x in "rl"})}, "within": {"root": 12, "shin": 8, "thigh": 25, "upper_arm": 35, **{f"forearm_{x}": 30 if x == up else 4 for x in "rl"}}, "faces": {**({} if up == "r" else {"palm_face": PALMS["palm_face"]}), **({} if up == "l" else {"palm_face_l": PALMS["palm_face_l"]}), **(SOLES if flat else TOES)},
            "points": {"flat_palm_r": [-X, .05 if up == "r" else 0, r], "flat_palm_l": [X, .05 if up == "l" else 0, l], **side("ball", BALL, 0, .137), **(side("heel", HEEL, .002, 0) if flat else {})}, **({"com": [com, None], "weigh": 4} if com is not None else {}), **({} if up or r != l else {"even": True})}
        return lean
    on = lambda *hands, heels=False: {**{f"flat_palm_{x}": PIN for x in hands}, **{f"ball_{x}": PIN for x in "rl"}, **({f"heel_{x}": PIN for x in "rl"} if heels else {})}
    hands = {"r": NEAR, "l": NEAR}; out = []; back = []; walk = [("r", .53), ("l", .70), ("r", .88), ("l", 1.06), ("r", 1.24), ("l", FAR), ("r", FAR)]
    level = lambda q: leaning((q["r"] + q["l"]) / 2) < 14  # the heels are on the floor
    for k, (x, z) in enumerate(walk):  # out: the hand that moves is let go at the key before; back: the same places in reverse. Every landing is a stop, so that the holds change where the poses are.
        start = dict(hands); mid = {**hands, x: (hands[x] + z) / 2}; hands[x] = z; s = .068 if x == "r" else -.068; n = f"{i}_plank" if k == len(walk) - 1 else f"{i}_at{k + 1}"
        worm(f"at{k}", start["r"], start["l"], on(flip(x), heels=level(mid))); worm(f"air{k}", mid["r"], mid["l"], on(flip(x), heels=level(hands)), x, s); out += [(f"at{k}",), (f"air{k}", 1)]
        for a, b, h in ((f"re{k + 1}", n, False), (f"ra{k}", f"{i}_air{k}", False)): P[f"{i}_{a}"], G[f"{i}_{a}"] = (lambda n=b, h=h: {"of": n, "hold": on(flip(x), heels=h)})(), {"same": b}
        back = [(f"re{k + 1}",), (f"ra{k}", 1)] + back
    worm("plank", FAR, FAR, on("r", "l"))
    for n in [n for n in P if "of" in P[n]]: P[n] = {**P[P[n]["of"]], "hold": P[n]["hold"], "reach": []}
    P[f"{i}_reach"] = {**P[f"{i}_at0"], "hold": on(heels=True), "reach": ["thigh"]}; G[f"{i}_reach"] = {"same": f"{i}_at0"}
    EASY = {"upper_arm": {"flexion": 2, "abduction": 6}, "forearm": {"flexion": 6}, "radius": {"supination": -85}}
    def upright(n, tip, thigh, knee, arm, hold, **goal):
        pose(f"{i}_{n}", None, {**FLAT, "root": {"flexion": tip}, "neck": {"flexion": -tip / 12}, "thigh": {"flexion": thigh, "abduction": 2, "rotation": 2}, "shin": {"flexion": knee}, "foot": {"dorsiflexion": knee - thigh + tip}, **EASY, "upper_arm": {"flexion": arm, "abduction": 5}, **({"radius": {"supination": -115}, "hand": {"flexion": -25}} if tip > 9 else {})}, hold=hold, reach=["thigh"])
        G[f"{i}_{n}"] = {"free": {**ARMS, **L["LEGS3B"], "root": ["flexion"]}, "soles": 40, "bones": 40, "palms": 15, "spread": .04, "even": True, "limits": 1, "margin": 2, "within": {"forearm": 6, "root": 10}, "points": {**side("heel", HEEL, .002, 0), **side("ball", BALL, 0, .137)}, "faces": SOLES, "com": [None, .075], **goal}
    upright("stand", 1, 4, 4, 2, L["FEET"], bone={**two("upper_arm", "hand", .16, -1, .04), "spine_01>neck_01": [0, 1, 0]}); G[f"{i}_stand"]["faces"] = {**SOLES, **INWARD}
    P[f"{i}_go"] = {**P[f"{i}_stand"], "hold": on(heels=True)}; G[f"{i}_go"] = {"same": f"{i}_stand"}
    upright("hinge", 60, 68, 12, 62, on(heels=True), bone={**two("upper_arm", "hand", .12, -1, .10), "spine_01>neck_01": [0, .5, 1]})
    upright("low", 98, 110, 22, 106, on(heels=True), bone={"spine_01>neck_01": [0, -.35, 1]}, **{})
    P[f"{i}_low"]["angles"] |= L["back"](20); g = G[f"{i}_low"]; g["points"] |= side("flat_palm", X, .09, .31); g["faces"] = {**g["faces"], **PALMS}
    keys = [(0, "stand"), (.3, "go"), (1.0, "hinge", 1), (1.5, "low", 1)]; t = 2.0
    for k, *w in out: keys.append((round(t, 2), k, *w)); t += .2
    top = t; keys.append((round(t, 2), "plank")); t += .6
    for k, *w in back: keys.append((round(t, 2), k, *w)); t += .2
    keys += [(round(t, 2), "reach"), (round(t + .5, 2), "low", 1), (round(t + 1.0, 2), "hinge", 1), (round(t + 1.7, 2), "go")]
    clip(i, [(t, f"{i}_{k}", *w) for t, k, *w in keys], round(top + .3, 2), loop=True, nopin=True)

    # ---- bear crawl: on hands and the balls of the feet, the knees just over the floor; opposite hand and foot step together, one step forward and one back
    i = "bear_crawl"; HAND, FOOTX, LONG, REAR = .19, .15, .16, -1.03
    def crawl(n, body, rh, lh, rf, lf, hold, up="", high=0, com=None):  # body: how far the trunk has moved; then both hands and both feet; up: the hand that is in the air, with the other side's foot
        foot = flip(up) if up else ""; lift = lambda k, x: high if k == x else None
        pose(f"{i}_{n}", None, S({**FLAT, "root": {"flexion": 88}, "neck": {"flexion": -10}, "upper_arm": {"flexion": 92, "abduction": 0, "rotation": -30}, "forearm": {"flexion": 2}, "radius": {"supination": -135}, "hand": {"flexion": -86}, "thigh": {"flexion": 90, "abduction": 9}, "shin": {"flexion": 94, "rotation": -14}, "foot": {"dorsiflexion": 30, "inversion": 12}, "toes": {"extension": 58},
            **({f"upper_arm_{up}": {"flexion": 96, "abduction": 4, "rotation": -30}, f"forearm_{up}": {"flexion": 20}, f"hand_{up}": {"flexion": -60}, f"thigh_{foot}": {"flexion": 98, "abduction": 9}, f"shin_{foot}": {"flexion": 100, "rotation": -14}} if up else {})}), hold=hold, reach=[])
        G[f"{i}_{n}"] = {"free": {**ARM, **ROOT, "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "spread": .05, "palms": 60, "soles": 40, "bones": 60, "limits": 2, "margin": 3, "floor": .5, "sink": 4, "spots": {"middle": ["pelvis", [0, 0, 0]]},
            "within": {"root": 5, "thigh": 25, "shin": 25, "foot": 15, "toes": 20, "upper_arm": 25, **{f"forearm_{x}": 25 if x == up else 6 for x in "rl"}}, "faces": {k: v for k, v in {**PALMS, **TOES}.items() if k != {"r": "palm_face", "l": "palm_face_l"}.get(up)},
            "bone": {"spine_01>neck_01": [0, .02, 1], **flatdown(up)}, "points": {"middle": [0 if com is None else None, .565, body - .52], "flat_palm_r": [-HAND, lift("r", up) or .006, rh], "flat_palm_l": [HAND, lift("l", up) or .006, lh], "ball_r": [-FOOTX - (.03 if foot == "r" and high > .06 else 0), lift("r", foot) or 0, REAR + rf], "ball_l": [FOOTX + (.03 if foot == "l" and high > .06 else 0), lift("l", foot) or 0, REAR + lf]}, **({"com": [com, None], "weigh": 3} if com is not None else {"even": True} if n == "start" else {})}
    four = {f"{k}_{x}": PIN for k in ("flat_palm", "ball") for x in "rl"}; ONR = {"flat_palm_l": PIN, "ball_r": PIN}; ONL = {"flat_palm_r": PIN, "ball_l": PIN}
    M_, L_ = LONG / 2, LONG
    crawl("start", 0, 0, 0, 0, 0, {"flat_palm": fl, "ball": fl}); crawl("top", 0, 0, 0, 0, 0, four); crawl("go", 0, 0, 0, 0, 0, ONR, com=.055)
    
    for m, u, y, cr, cl in (("a", .06, .055, .068, -.035), ("b", .5, .075, .066, -.047), ("c", .94, .055, .09, -.055)):  # the weight is carried to the line between the hand and the foot on the floor
        crawl(f"r_{m}", M_ * u, L_ * u, 0, 0, L_ * u, ONR, "r", y, cr); crawl(f"l_{m}", M_ + M_ * u, L_, L_ * u, L_ * u, L_, ONL, "l", y, cl)
    crawl("one", M_, L_, 0, 0, L_, four); crawl("one_go", M_, L_, 0, 0, L_, ONL, com=-.03); crawl("one_back", M_, L_, 0, 0, L_, ONR, com=.06)
    crawl("two", L_, L_, L_, L_, L_, four); crawl("two_go", L_, L_, L_, L_, L_, ONL, com=-.05)
    for a, b in (("top", "start"),): G[f"{i}_{a}"] = {"same": f"{i}_{b}"}
    air = lambda t, x, order: [(round(t + d, 2), f"{x}_{m}", 1) for d, m in zip((.1, .2, .3), order)]
    seq = [(0, "start"), (.1, "top"), (.5, "go"), *air(.5, "r", "abc"), (.9, "one"), (1.3, "one_go"), *air(1.3, "l", "abc"), (1.7, "two"), (2.2, "two_go"), *air(2.2, "l", "cba"), (2.6, "one"), (3.0, "one_back"), *air(3.0, "r", "cba"), (3.4, "top"), (3.5, "top")]
    clip(i, [(t, f"{i}_{k}", *w) for t, k, *w in seq], .7, loop=True, nopin=True)
