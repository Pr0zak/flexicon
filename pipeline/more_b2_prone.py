"""Bodyweight work face down: push-up, wide push-up, pike push-up, plank shoulder taps, superman, mountain climber."""
from math import cos, radians, sin

def add(L):
    P, C, G = (L[k] for k in ("P", "C", "G"))
    pose, clip = L["pose"], L["clip"]
    FLAT, ARMS, UP, fl, PALMS, S = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "PALMS", "S"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}
    ONE = lambda d, *xs: {f"{k}_{x}": v for k, v in d.items() for x in xs}
    TOETOPS = {f"toetop_{x}": [f"toes_{x}", [0, .008, .028]] for x in "rl"}; CHEST = {"chest": ["spine_05", [0, -.108, .172]]}
    ahead = lambda deg, *xs: {f"hand_{x}>middle_01_{x}": [(-1 if x == "r" else 1) * sin(radians(deg)), .06, cos(radians(deg))] for x in xs or "rl"}  # the fingers of a planted hand point forward, this many degrees outward: without it the hand turns on the floor
    ROOT = {"root": ["flexion"]}; ARM = {**ARMS, "hand": ["flexion", "deviation"]}; BALLS = ["ball_r", "ball_l"]; TOES = {"toes_r": UP, "toes_l": UP}
    BACK = {"thigh": {"flexion": 0, "abduction": 3, "rotation": -20}, "shin": {"flexion": 2}, "toes": {"extension": 60}}; FOOT = {"thigh": ["abduction"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}

    # ---- push-ups: one line from head to heels over the balls of the feet; the elbows bend until the chest is just above the floor
    def press(n, first, x, root, arm, abd, bend, foot, chest=None, sup=-140, **goal):
        pose(n, None, {**FLAT, **BACK, "root": {"flexion": root}, "neck": {"flexion": -6}, "upper_arm": {"flexion": arm, "abduction": abd, "rotation": -30}, "forearm": {"flexion": bend}, "radius": {"supination": sup}, "hand": {"flexion": -88}, "foot": {"dorsiflexion": foot}}, hold={"flat_palm": fl, "ball": fl})
        G[n] = {"free": {**ARM, **ROOT, **FOOT}, "spread": .05, "palms": 25, "soles": 50, "faces": {**PALMS, **TOES}, "floor": .5, "limits": 2, "margin": 3, "sink": 4, "even": True, "bones": 40, "spots": CHEST, **({} if n == first else {"like": [first, BALLS]}),
                "within": {"root": 8, "toes": 30, "forearm": 40}, "points": {**side("flat_palm", x, .006, 0), **(side("ball", .07, .002, None) if n == first else {}), **({"chest": [None, chest, None]} if chest else {})}, **goal}
    def pushup(i, x, out, flare, abd, turn, sup, over=-.06, margin=3):
        a, b, c = (f"{i}_{k}" for k in ("top", "mid", "low"))
        press(a, a, x, 70, 68, abd[0], 4, 13, bone={**two("upper_arm", "hand", out, -1, over), **ahead(turn)}); G[a]["within"]["forearm"] = 5
        press(b, a, x, 79, 30, abd[1], 58, 20, .19, sup, bone={**two("upper_arm", "forearm", flare[0], -.45, flare[2]), **ahead(turn)}); press(c, a, x, 87, -2, abd[2], 100, 26, .035, sup, bone={**two("upper_arm", "forearm", *flare), **ahead(turn)})
        for n in (a, b, c): G[n]["margin"] = margin
        clip(i, [(0, a), (.3, a), (1.1, b, 1), (1.9, c), (2.1, c), (2.8, b, 1), (3.5, a)], 2, loop=True)
    pushup("push_up", .25, .12, (.5, .2, -1), (0, 22, 28), 4, -105); pushup("wide_push_up", .375, .34, (1, .25, -.5), (14, 40, 60), 10, -75, .03, 6)

    # ---- pike push-up: the hips stay high over straight legs, the head goes down between and in front of the hands
    CROWN = {"crown": ["head", [0, .17, .03]]}; first = "pike_push_up_top"
    def pike(n, root, arm, abd, bend, hand, thigh, foot, toes, crown=None, **goal):
        pose(n, None, {**FLAT, "root": {"flexion": root}, "neck": {"flexion": 2}, "upper_arm": {"flexion": arm, "abduction": abd, "rotation": -30}, "forearm": {"flexion": bend}, "radius": {"supination": -130}, "hand": {"flexion": hand}, "thigh": {"flexion": thigh, "abduction": 3}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": foot, "inversion": 6}, "toes": {"extension": toes}}, hold={"flat_palm": fl, "ball": fl})
        G[n] = {"free": {**ARM, **ROOT, "thigh": ["flexion", "abduction"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "spread": .05, "palms": 25, "soles": 30, "faces": {**PALMS, **TOES}, "floor": .5, "limits": 2, "margin": 3, "sink": 4, "even": True, "bones": 40, "spots": CROWN, "within": {"root": 15, "thigh": 15, "toes": 30, "forearm": 30},
                **({} if n == first else {"like": [first, BALLS]}), "points": {**side("flat_palm", .215, .006, 0), **(side("ball", .12, .002, -.84) if n == first else {}), **({"crown": [None, *crown]} if crown else {})}, **goal}
    pike(first, 134, 165, 4, 0, -56, 105, 14, 30); G[first]["within"]["forearm"] = 4; G[first]["bone"] = ahead(0)
    pike("pike_push_up_mid", 142, 135, 4, 50, -70, 106, 10, 36, (.15, .04), bone={**two("upper_arm", "forearm", .35, -.6, -.7), **ahead(0)}); pike("pike_push_up_low", 150, 95, 8, 98, -85, 106, 5, 42, (.03, .09), bone={**two("upper_arm", "forearm", .45, .05, -1), **ahead(0)})
    clip("pike_push_up", [(0, first), (.3, first), (1.1, "pike_push_up_mid", 1), (1.9, "pike_push_up_low"), (2.1, "pike_push_up_low"), (2.8, "pike_push_up_mid", 1), (3.5, first)], 2, loop=True)

    # ---- held high plank, from which one hand or one foot leaves the floor
    flip = lambda n: n[:-1] + {"r": "l", "l": "r"}[n[-1]]
    def plank(n, x, feet, hold, more={}, start=None, free={}, **goal):
        pose(n, None, S({**FLAT, **BACK, "root": {"flexion": 71}, "neck": {"flexion": -6}, "scapula": {"protraction": 6}, "upper_arm": {"flexion": 70, "abduction": -2, "rotation": -38}, "forearm": {"flexion": 0}, "radius": {"supination": -137}, "hand": {"flexion": -90}, "foot": {"dorsiflexion": 13}, **more}), hold=hold)
        G[n] = {"free": {**ARM, **ROOT, **FOOT, **free}, "spread": .05, "palms": 25, "soles": 50, "faces": {**PALMS, **TOES}, "floor": .5, "limits": 2, "margin": 3, "sink": 4, "bones": 40, **({"like": [start, BALLS], "bone": ahead(5)} if start else {"even": True, "bone": {**two("upper_arm", "hand", 0, -1, 0), **ahead(5)}}),
                "within": {"root": 6, "toes": 25, "forearm": 5, "thigh": 12}, "points": {**side("flat_palm", x, .006, 0), **({} if start else side("ball", feet, .002, None))}, **goal}
    def other(n):  # the same with left and right changed over
        pose(flip(n), None, S(P[n]["angles"]), hold={flip(k) if k[-2:] in ("_r", "_l") else k: v for k, v in P[n]["hold"].items()}); G[flip(n)] = {"mirror": n}

    # ---- shoulder taps: the weight moves over the left hand, the right hand goes to the front of the left shoulder; then the other side
    i = "plank_shoulder_taps"; top = i + "_top"; X = .18; ON = {"flat_palm_l": fl, "ball": fl}; W = [.05, None]; POST = {"upper_arm_l>hand_l": [.10, -1, 0], **ahead(5, "l")}
    SHOULDER = {"shoulder_l": ["upper_arm_l", [0, 0, 0]]}; LEFT = {"flat_palm_l": [X, .006, 0]}; DOWN_L = {"palm_face_l": PALMS["palm_face_l"], **TOES}
    plank(top, X, .17, {"flat_palm": fl, "ball": fl}, {"thigh": {"flexion": 0, "abduction": 6, "rotation": -15}})
    LEG = {"thigh": {"flexion": 0, "abduction": 6, "rotation": -15}}
    def tap(n, arm, **goal): plank(f"{i}_{n}_r", X, None, ON, {**LEG, **arm}, top, com=W, weigh=1.9, palms=30, bone=goal.pop("bone", POST), **goal); other(f"{i}_{n}_r")
    limb = lambda f, a, r, b, s, h: {"upper_arm_r": {"flexion": f, "abduction": a, "rotation": r}, "forearm_r": {"flexion": b}, "radius_r": {"supination": s}, "hand_r": {"flexion": h}}
    FREE = {"forearm_r": 40, "forearm_l": 5, "root": 6, "toes": 25, "thigh": 12}
    tap("lean", {}, bone={**POST, **ahead(5)}); tap("off", limb(70, -2, -38, 35, -125, -60), points={**LEFT, "flat_palm_r": [-.15, .10, .05]}, faces=DOWN_L, within=FREE)
    tap("mid", limb(75, -8, -20, 80, -110, -20), points={**LEFT, "flat_palm_r": [-.02, .32, .17]}, faces=DOWN_L, within=FREE)
    tap("touch", limb(80, -20, 0, 115, -100, 0), points=LEFT, spots=SHOULDER, meet={"flat_palm_r>shoulder_l": [-.01, -.01, .075]}, faces={**DOWN_L, "palm_face": [.2, .2, -1]}, within=FREE)
    half = lambda x, t: [(t + .35, f"{i}_lean_{x}"), (t + .6, f"{i}_off_{x}", 1), (t + .9, f"{i}_mid_{x}", 1), (t + 1.25, f"{i}_touch_{x}"), (t + 1.5, f"{i}_touch_{x}"), (t + 1.85, f"{i}_mid_{x}", 1), (t + 2.15, f"{i}_off_{x}", 1), (t + 2.4, f"{i}_lean_{x}"), (t + 2.75, top)]
    clip(i, [(0, top), (.1, top), *half("r", .1), *half("l", 2.85)], 1.5, loop=True)

    # ---- mountain climber: one knee drives towards the chest and the leg goes back, then the other
    i = "mountain_climber"; top = i + "_top"; ON = {"flat_palm": fl, "ball_l": fl}; plank(top, .19, .08, {"flat_palm": fl, "ball": fl}); HELD = {**PALMS, "toes_l": UP}
    def climb(n, thigh=None, shin=None, foot=None, toes=0, hip=0, high=None, out=4, upper=None, lower=None, turn=-4, tilt=0):
        n = f"{i}_{n}_r"  # `upper` and `lower`: which way the thigh and the lower leg of the moving side point; `high`: the pelvis over the floor
        plank(n, .19, None, ON, {} if thigh is None else {"thigh_r": {"flexion": thigh, "abduction": out, "rotation": turn}, "shin_r": {"flexion": shin}, "foot_r": {"dorsiflexion": foot, "inversion": tilt}, "toes_r": {"extension": toes}, "root": {"flexion": 71 + hip}, "upper_arm": {"flexion": 70 + hip, "abduction": -2, "rotation": -38}, "thigh_l": {"flexion": 1.5 * hip, "abduction": 3, "rotation": -20}, "foot_l": {"dorsiflexion": 26, "inversion": 28}, "radius": {"supination": -128}}, top)
        if thigh is not None: G[n] |= {"like": [top, ["ball_l"]], "faces": HELD, "free": {**ARM, **ROOT, **ONE(FOOT, "l"), "thigh_r": ["flexion", "abduction"], "shin_r": ["flexion"], "thigh_l": ["flexion", "abduction"]}, "bone": {"thigh_r>shin_r": upper, "shin_r>foot_r": lower, **ahead(5)},
                                       "within": {**G[n]["within"], "thigh_l": 15, "thigh_r": 30, "shin_r": 30, "foot_l": 12, "upper_arm": 20, "radius": 25}, "bones": 60, "spots": {"middle": ["pelvis", [0, 0, 0]]}, "points": {**G[n]["points"], "middle": [0, high, None]}}
        other(n)
    climb("leave"); climb("lift", 7, 18, 8, 48, 1, .455, 2, [.035, -.40, -.92], [-.01, -.09, -1], -20, 32); climb("off", 21, 43, -12, 45, 2, .48, 4, [-.03, -.62, -.79], [-.01, .10, -1], -14, 20); climb("under", 68, 91, -48, 5, 6, .525, 16, [-.30, -.94, -.17], [0, .2, -1])
    climb("past", 98, 120, -50, 0, 6, .525, 16, [-.30, -.88, .34], [.05, .17, -1]); climb("up", 122, 135, -46, 0, 5, .515, 10, [-.18, -.69, .69], [0, 0, -1]); climb("knee", 138, 140, -45, 0, 3, .49, 4, [-.05, -.42, .91], [0, -.28, -.96])
    g = G[f"{i}_lift_r"]; g["points"]["ball_r"] = [-.08, .05, -1.295]; g["margin"] = 7; del g["bone"]["shin_r>foot_r"]; g["free"]["foot_r"] = ["dorsiflexion"]  # the foot comes straight up
    WAY = [(.32, "lift"), (.44, "off"), (.64, "under"), (.78, "past"), (.92, "up")]
    half = lambda x, t: [(t + .2, f"{i}_leave_{x}"), *[(t + d, f"{i}_{n}_{x}", 1) for d, n in WAY], (t + 1.1, f"{i}_knee_{x}"), (t + 1.2, f"{i}_knee_{x}"), *[(t + 2.3 - d, f"{i}_{n}_{x}", 1) for d, n in WAY[::-1]], (t + 2.1, f"{i}_leave_{x}"), (t + 2.25, top)]
    clip(i, [(0, top), (.1, top), *half("r", .1), *half("l", 2.35)], 1.25, loop=True)

    # ---- superman: face down with the arms past the head; arms, chest and straight legs lift together
    SPOTS = {"belly": ["pelvis", [0, .12, .172]], **TOETOPS}
    def superman(n, root, bow, nod, thigh, arm, hold, level, **points):
        pose(n, None, {**FLAT, "root": {"flexion": root}, **{f"spine_0{k + 1}": {"flexion": -bow * v} for k, v in enumerate((1, 1, 1, .8, .8))}, "neck": {"flexion": nod}, "upper_arm": {"flexion": arm, "abduction": 8, "rotation": -20}, "forearm": {"flexion": 2}, "radius": {"supination": -110}, "hand": {"flexion": 0},
             "thigh": {"flexion": thigh, "abduction": 2}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -52}, "toes": {"extension": -18}}, hold=hold)
        G[n] = {"free": {**ARM, **({"thigh": ["flexion"]} if points else {})}, "spots": SPOTS, "spread": .05, "palms": 25, "faces": PALMS, "even": True, "floor": .5, "sink": 4, "limits": 1, "margin": 3, "bones": 30, "bone": two("upper_arm", "hand", .10, level, 1), "within": {"forearm": 5, "thigh": 10}, "points": {"belly": [0, 0, None], **points}}
    REST = {"hips_front": fl}
    superman("superman_low", 87, 2, 12, 3, 164, {**REST, "toes": fl}, -.17, **side("toetop", None, .005, None), **side("flat_palm", None, .018, None))
    P["superman_leave"] = {**P["superman_low"], "hold": REST}; G["superman_leave"] = G["superman_low"]
    superman("superman_mid", 88.5, 4.5, 5, -1, 168, REST, -.02); superman("superman_top", 90, 7.5, 0, -5, 172, REST, .12)
    clip("superman", [(0, "superman_low"), (.4, "superman_leave"), (1.1, "superman_mid", 1), (1.8, "superman_top"), (4.0, "superman_top"), (4.8, "superman_mid", 1), (5.5, "superman_leave"), (5.9, "superman_low")], 2.9, loop=True)
