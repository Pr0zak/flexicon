"""Body weight: broad jump, vertical jump, pogo hops, skater bound, high knees, walking knee hugs, balance on one leg, seated twist, side jackknife, windmills."""
from copy import deepcopy
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, back, NOD, S, fingers = (L[k] for k in ("pose", "clip", "back", "NOD", "S", "fingers"))
    FEET, FLAT, ARMS, UP, SIT, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "SIT", "fl")); PIN = {"pin": True}; FLOORED = [0, 1, -.0145]
    AIR = {"b3move_air_a": {"anchor": "b3move_air_b"}, "b3move_air_b": {"anchor": "b3move_air_a"}}  # nothing holds the figure: it flies as the time between the two keys says
    flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    leg = lambda a, b, c, t=0, ab=1, rot=4: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    arm = lambda f, ab, rot, elbow, sup, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"flexion": fl}}
    EASE = {f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 4), (2, 14), (3, 8))}
    FIST = {f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 30), (2, 45), (3, 25))}
    HIPMID = {"hipmid": ["pelvis", [0, 0, 0]]}; SOLES = ("sole_r", "sole_l")
    # the ball of a foot comes down on a mark on the floor: one small plate ends where it is sideways, one where it is to the front
    PLACES.update({f"b22body_{w}_{x}": {"joint": f"toes_{x}", "at": [0, -.014, 0]} for x in "rl" for w in ("beside", "before")})
    mark = lambda i, x, z: [{"id": f"{i}_{k}", "kind": "box", "at": at, "size": [.012, .002, .012], "finish": "rubber", "edge": .0005} for k, at in (("x", [x - .006, 0, z]), ("z", [x, 0, z - .006]))]
    on = lambda i, x: {f"b22body_beside_{x}": {"prop": i + "_x", "face": "left"}, f"b22body_before_{x}": {"prop": i + "_z", "face": "front"}}

    def swing(x, up, elbow, out=.16, inward=None):
        """One arm: the upper arm `up` degrees from hanging to the front (- behind), the elbow bent, the hand `out` from the line; draft and directions in the room."""
        m = -1 if x == "r" else 1; a, b = radians(up), radians(up + elbow); i = out if inward is None else inward
        return up, elbow, {f"upper_arm_{x}>forearm_{x}": [m * out, -cos(a), sin(a)], f"forearm_{x}>hand_{x}": [m * i, -cos(b), sin(b)]} if elbow > 25 else {f"upper_arm_{x}>hand_{x}": [m * out, -cos(a), sin(a)]}
    HANG = (swing("r", 2, 8), swing("l", 2, 8)); IN = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    def key(k, tip, R, Lg, hold, points, flats=SOLES, com=None, arms=HANG, line=None, extra={}, setup=None, hips=None, hand=FLAT, **more):
        """One key pose. tip: the trunk to the front, degrees; R, Lg: draft of the right and left leg; flats: soles and toes that lie flat; arms: (right, left) from `swing`, or None."""
        a = {**hand, "root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, **one(R, "r"), **one(Lg, "l")}; bone = {"spine_01>neck_01": line or [0, cos(radians(tip)), sin(radians(tip))]}
        if arms:
            for x, (up, elbow, way) in zip("rl", arms): a |= one(arm(up + tip, 6, 0, elbow, -85), x); bone |= way
        pose(k, None, S({**a, **extra}), hold=hold, reach=[], **({"setup": setup} if setup else {}))
        if hold is None: P[k].pop("hold"); P[k].pop("reach")
        G[k] = {"spread": .03, "bones": 45, "soles": more.pop("soles", 50), "palms": 12, "limits": 1, "margin": 3, "weigh": 3, "free": {**ARMS, **ONE("r"), **ONE("l"), **{t: ["extension"] for t in flats if t[:4] == "toes"}, "root": ["flexion", "side_bend"], **more.pop("free", {})},
                "within": {"root": 6, "thigh": 32, "shin": 30, "foot": 30, "toes": 20, "forearm": 8, **more.pop("within", {})}, "spots": {**HIPMID, **more.pop("spots", {})}, "points": {**points, **({"hipmid": hips} if hips else {})},
                "faces": {**(IN if arms else {}), **{f: FLOORED if f[:4] == "sole" else UP for f in flats}, **more.pop("faces", {})}, "bone": {**bone, **more.pop("bone", {})}, **({"com": list(com)} if com else {}), **more}
    def again(a, b, hold, setup=None): P[a] = {**P[b], "hold": hold, "reach": []}; P[a].pop("setup", 0); P[a].update({"setup": setup} if setup else {}); G[a] = {"same": b}
    def other(a, b, hold=None):  # b is a with left and right changed over
        turn = lambda j, v: v if j[-2:] in ("_r", "_l") else {k: x if k == "flexion" or (j not in ("root", "head") and j[:4] not in ("neck", "spin")) else -x for k, x in v.items()}
        P[b] = {**P[a], "angles": {flip(j): turn(j, v) for j, v in P[a]["angles"].items()}}; G[b] = {"mirror": G[a].get("same", a)}
        if "hold" in P[a] or hold: P[b]["hold"] = hold or {flip(k): v for k, v in P[a]["hold"].items()}
    def run(n, keys, mid, setup=None, **kw): clip(n, [(round(t, 4), f"{n}_{k}", *w) for t, k, *w in keys], mid, loop=True, nopin=True, **({"setup": setup} if setup else {})); M[n].update(kw)
    def put(x, heel, ball): return {f"heel_{x}": list(heel), f"ball_{x}": list(ball)}
    def firm(*ks):  # every heel and ball counts three times
        for k in ks:
            g = G[k]; again_ = {f"{q}_{x}{i}": o for x in "rl" for q, o in (("heel", [f"foot_{x}", [.0056 if x == "r" else -.0056, -.0592, -.0243]]), ("ball", [f"toes_{x}", [0, -.014, 0]])) for i in (1, 2) if f"{q}_{x}" in g["points"]}
            G[k] = {**g, "spots": {**g["spots"], **again_}, "points": {**g["points"], **{q: g["points"][q[:-1]] for q in again_}}}
    W, B = .09, .105; S0 = leg(4, 4, 1); ONE_L = {"heel_l": PIN, "ball_l": PIN, "b7l_over_l": PIN}; ONE_R = {"heel_r": PIN, "ball_r": PIN, "b7l_over_r": PIN}; FOUR = {"heel_r": PIN, "ball_r": PIN, "heel_l": PIN, "ball_l": PIN}

    # ======== balance on the right leg: the left foot is lifted about 12 cm and stays there for four seconds
    n = "single_leg_balance"; w, b = .06, .072; HERE = put("r", (-w, .002, 0), (-b, 0, .137)); BESIDE = put("l", (w, .002, 0), (b, 0, .137)); EASY = (swing("r", 3, 10, .24), swing("l", 3, 10, .24))
    key(n + "_stand", 1, S0, S0, FEET, {**HERE, **BESIDE}, com=(0, .07), within={"shin": 4}); again(n + "_go", n + "_stand", {**ONE_R, "heel_l": PIN, "ball_l": PIN})
    key(n + "_shift", 1, S0, S0, ONE_R, {**HERE, **BESIDE}, com=(-.066, .07), within={"shin": 4}); again(n + "_back", n + "_shift", {**ONE_R, "heel_l": fl, "ball_l": fl})
    key(n + "_peel", 1, S0, leg(16, 27, 2), ONE_R, {**HERE, "heel_l": [w, .034, 0], "ball_l": [b, .030, .137]}, ("sole_r",), (-.068, .07), within={"shin_r": 4})
    key(n + "_near", 1, S0, leg(7, 10, 2), ONE_R, {**HERE, "heel_l": [w, .009, 0], "ball_l": [b, .007, .137]}, ("sole_r",), (-.068, .07), within={"shin_r": 4})
    key(n + "_up", 1, S0, leg(30, 54, 0), ONE_R, {**HERE, "ball_l": [b + .01, .10, None], "heel_l": [w + .01, .125, None], "knee_l": [.085, None, None]}, ("sole_r",), (-.07, .07), EASY, within={"shin_r": 4})
    run(n, [(0, "stand"), (.3, "go"), (.8, "shift"), (.98, "near", 1), (1.15, "peel", 1), (1.6, "up"), (5.5, "up"), (5.95, "peel", 1), (6.12, "near", 1), (6.35, "back"), (6.85, "go"), (7.1, "go")], 3.5)

    # ======== windmills: feet wide, both arms out to the sides; the right hand goes to the left foot while the left arm points up, back to standing, then the other side
    n = "windmills"; X = .24; FEETW = {**side("heel", X, .002, 0), **side("ball", X + .034, 0, .1327)}; SPREAD = leg(3, 2, 1, ab=17, rot=10)
    def mill(k, pitch, yaw, lean, turn, trunk, ra, la, tips=None, com=(0, .07), look=0):
        pose(f"{n}_{k}", None, {**FLAT, **SPREAD, **{j: {**SPREAD[j], "flexion": pitch + 3} for j in ("thigh",)}, "root": {"flexion": pitch, "rotation": yaw, "side_bend": lean}, **back(6 * pitch / 75, turn), **NOD(-3, look), **arm(0, 86, 0, 3, -150)}, hold=FEET if k == "stand" else FOUR, reach=[])
        G[f"{n}_{k}"] = {"spread": .03, "bones": 50, "soles": 50, "palms": 8, "limits": 1, "margin": 3, "weigh": 3, "free": {**ARMS, **ONE("r"), **ONE("l"), "shin": ["flexion"], "root": ["flexion", "rotation", "side_bend"]}, "within": {"root": 20, "thigh": 40, "shin": 4, "foot": 30, "forearm": 4}, "points": {**FEETW, **(tips or {})},
                         "spots": {}, "faces": {"sole_r": FLOORED, "sole_l": FLOORED, "palm_face": [-v for v in trunk], "palm_face_l": [-v for v in trunk]}, "bone": {"spine_01>neck_01": trunk, "upper_arm_r>hand_r": ra, "upper_arm_l>hand_l": la}, "com": list(com)}
    mill("stand", 1, 0, 0, 0, [0, 1, 0], [-1, 0, 0], [1, 0, 0]); G[n + "_stand"]["even"] = True
    mill("q1", 25, 5, 0, 12, [.04, .90, .42], [-.80, -.42, .42], [.86, .35, -.30], com=(.01, .07)); mill("half", 50, 9, 2, 26, [.10, .62, .78], [-.15, -.80, .58], [.45, .80, -.38], com=(.01, .06))
    mill("q0", 11, 2, 0, 5, [.01, .99, .18], [-.97, -.16, .17], [.97, .14, -.10]); mill("q3", 66, 11, 3, 32, [.12, .38, .92], [.0, -.95, .32], [.18, .96, -.2], com=(.0, .05))
    mill("low", 78, 12, 4, 36, [.12, .18, 1], [.12, -1, .10], [-.06, 1, -.06], {"fingertip_r": [.18, .035, .11]}, (.0, .05), look=10)
    firm(*(f"{n}_{k}" for k in ("stand", "q0", "q1", "half", "q3", "low"))); again(n + "_go", n + "_stand", FOUR)
    for k in ("q0", "q1", "half", "q3", "low"): other(f"{n}_{k}", f"{n}_l_{k}")
    run(n, sorted([(0, "stand"), (.3, "go")] + [(t + d, f"{x}{k}", *w) for d, x in ((0, ""), (3.4, "l_")) for t, k, *w in ((.6, "q0", 1), (.84, "q1", 1), (1.14, "half", 1), (1.38, "q3", 1), (1.75, "low"), (2.05, "low"), (2.45, "q3", 1), (2.7, "half", 1), (3.0, "q1", 1), (3.24, "q0", 1))] + [(3.55, "go"), (3.7, "go"), (6.95, "go"), (7.1, "go")]), 1.9)

    # ======== seated twist on a flat bench: the hands crossed on the upper chest; the chest turns to the right over still hips, the head last
    n = "seated_spinal_twist"; SITS = {"root": {"flexion": 2}, "thigh": {"flexion": 86, "abduction": 5, "rotation": 4}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}}
    CROSSED = {**one(arm(61.6, -2.6, -79.8, 109.2, -22.7, -25.2), "r"), **one(arm(35.4, 6.6, -87.9, 99.2, -42.5, -7.9), "l"), "scapula_r": {"protraction": -2}, "scapula_l": {"protraction": 5}}
    for k, t, look in (("low", 0, 0), ("half", 18, 4), ("top", 36, 12)):
        pose(f"{n}_{k}", None, {**EASE, **SITS, **back(0, -t), **NOD(0, -look), **CROSSED}, hold=SIT, setup="b11sit_flat", reach=["thigh"])
    clip(n, [(0, n + "_low"), (.4, n + "_low"), (1.3, n + "_half", 1), (2.2, n + "_top"), (5.2, n + "_top"), (6.1, n + "_half", 1), (7.0, n + "_low")], 3.7, loop=True, setup="b11sit_flat")

    # ======== side jackknife: on the left side, the left arm on the floor in front, the right hand behind the head; the straight right leg and the shoulders come up together
    n = "side_jackknife"; PLACES["b22body_arm"] = {"region": ["hand_l", "forearm_l", "forearm_ease1_l", "upper_arm_l", "upper_arm_ease1_l", "upper_arm_ease2_l"]}; PLACES["b22body_ankle_l"] = {"joint": "foot_l", "at": [0, 0, 0]}; RESTS = {"b10str_side": fl, "b22body_arm": fl}; KEEPS = {**RESTS, "b10str_hip": PIN, "b22body_ankle_l": PIN}
    LEGS_LIE = {"hipl": [0, .064, 0], "flat_palm_l": [None, .020, None], "anl": [None, .104, None], "toel": [None, .021, None]}
    def jack(k, bend, up, hold=KEEPS, **goal):
        t = radians(up)
        pose(f"{n}_{k}", None, S({**fingers("r", EASE), **fingers("l", FLAT), "root": {"side_bend": 90, "rotation": 9}, **{f"spine_0{i + 1}": {"side_bend": -bend * s} for i, s in enumerate((.10, .22, .26, .24, .18))}, "neck": {"side_bend": 5 - bend * .30, "flexion": 3}, **one(arm(85, 6, 0, 6, -150), "l"), **one(arm(70, 95, 30, 138, -60), "r"), "scapula_r": {"protraction": -8},
             "thigh": {"flexion": 2, "abduction": 0}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -18}, "thigh_r": {"flexion": 2, "abduction": up, "rotation": 0}}), hold=hold, reach=[])
        G[f"{n}_{k}"] = {"free": {**ARMS, "scapula": ["protraction", "elevation"], "thigh_r": ["flexion", "abduction"], "thigh_l": ["abduction"], "foot_l": ["inversion", "dorsiflexion"], **({"spine_02": ["side_bend"], "spine_03": ["side_bend"], "spine_04": ["side_bend"]} if k == "low" else {})}, "spread": .04, "palms": 15, "bones": 25, "limits": 1, "margin": 5, "spots": {"hipl": ["pelvis", [.0873, -.0435, .0419]], "skull": ["head", [-.045, .065, -.085]], "elbow": ["forearm_l", [0, 0, 0]], "knl": ["shin_l", [0, 0, 0]], "anl": ["foot_l", [0, 0, 0]], "toel": ["toes_l", [.0439, -.0076, .0026]], "shl": ["upper_arm_ease2_l", [.039, -.0606, -.0451]]}, "within": {"thigh": 6, "forearm": 22, "forearm_l": 12, "scapula": 12, "hand": 50},
                         "meet": {"flat_palm_r>skull": [0, .012, -.018]}, "faces": {"palm_face": [0, -.45, 1], "palm_face_l": [0, -1, 0]}, **({"points": {**LEGS_LIE, "elbow": [None, .034, None], "shl": [None, .016, None]}} if k == "low" else {"points": {"flat_palm_l": LEGS_LIE["flat_palm_l"]}, "like": [n + "_low", ["elbow", "hipl", "anl", "toel"]]}), "bone": {"upper_arm_l>hand_l": [.10, -.10, 1], "upper_arm_r>forearm_r": [.55, 1, -.35], "thigh_r>foot_r": [-cos(t), sin(t), 0]}, **goal}
    jack("low", 7, 0, RESTS); again(n + "_go", n + "_low", KEEPS); jack("q", 11, 8); jack("half", 15, 17); jack("top", 26, 34)
    run(n, [(0, "low"), (.3, "go"), (.58, "q", 1), (.84, "half", 1), (1.3, "top"), (1.8, "top"), (2.36, "half", 1), (2.7, "q", 1), (3.1, "go"), (3.4, "go")], 1.55)

    # ======== jumps
    def jump(k, tip, l, up, hold, points, flats=SOLES, com=None, elbow=8, out=.16, **more): key(k, tip, l, l, hold, points, flats, (0, com) if com is not None else None, (swing("r", up, elbow, out), swing("l", up, elbow, out)), even=True, **more)
    TOES = ("toes_r", "toes_l"); TIPS = {"ball_r": PIN, "ball_l": PIN}; DOWN = {**TIPS, "heel_r": fl, "heel_l": fl}; bend = lambda y, z, x=.14: {"bone": both("thigh", "shin", [x, y, z])}
    HIGH = {"scapula": {"elevation": 14}}

    # ---- vertical jump: the arms go up, swing down and back in a shallow dip, and overhead again in the jump; straight legs in the air, landing on the same spot
    n = "vertical_jump"; W2, B2, F = .105, .128, .135; stood = {**side("heel", W2, .002, 0), **side("ball", B2, 0, F)}; SETUPS["b22body_spot"] = {"props": [*mark("spot", -B2, F)]}; spot = "b22body_spot"; leg2 = lambda a, b, c, t=0: leg(a, b, c, t, ab=3, rot=8); ON = on("spot", "r")
    jump(n + "_stand", 1, leg2(4, 4, 1), 2, {**FEET, **ON}, stood, com=.07, within={"shin": 4}, setup=spot); again(n + "_go", n + "_stand", DOWN)
    jump(n + "_front", 0, leg2(4, 4, 1), 92, DOWN, stood, com=.075, within={"shin": 4}); jump(n + "_raise", -1, leg2(4, 4, 1), 172, DOWN, stood, com=.07, within={"shin": 4}, extra=HIGH)
    jump(n + "_d0", 2, leg2(12, 13, 5), 138, DOWN, stood, com=.072, **bend(-4.6, 1)); jump(n + "_d1", 5, leg2(22, 24, 10), 80, DOWN, stood, com=.075, **bend(-2.7, 1)); jump(n + "_d2", 11, leg2(39, 40, 16), 5, DOWN, stood, com=.078, **bend(-1.65, 1)); jump(n + "_dip", 17, leg2(56, 58, 22), -42, DOWN, stood, com=.080, **bend(-1.08, 1)); again(n + "_spring", n + "_dip", TIPS)
    jump(n + "_rise", 12, leg2(40, 42, 14), 15, TIPS, {**stood, **side("heel", W2, .015, 0)}, com=.095, **bend(-1.55, 1))
    jump(n + "_part", 9, leg2(30, 33, 7, 4), 50, TIPS, {**side("ball", B2, 0, F), **side("heel", W2 + .001, .024, None)}, TOES, .108, within={"toes": 15}, **bend(-2.1, 1))
    jump(n + "_drive", 6, leg2(20, 24, -2, 10), 85, TIPS, {**side("ball", B2, 0, F), **side("heel", W2 + .002, .033, None)}, TOES, .12, within={"toes": 15}, **bend(-3.1, 1)); jump(n + "_toe", 2, leg2(9, 12, -17, 26), 130, TIPS, {**side("ball", B2, 0, F), **side("heel", W2 + .003, .072, None)}, TOES, .140, within={"toes": 15})
    jump(n + "_off", 0, leg2(2, 4, -32, 37), 158, AIR, side("ball", B2, 0, F), TOES, .145, extra=HIGH)
    for k, up in (("air1", 174), ("air2", 176), ("air3", 150)): jump(n + "_" + k, 0, leg2(0, 2 if k != "air3" else 8, -38 if k != "air3" else -26, 4), up, None, {**side("ball", B2, None, None), **side("heel", W2 + .005, None, None)}, (), extra=HIGH if k != "air3" else {})
    jump(n + "_land", 6, leg2(22, 28, 2), 105, {**DOWN, "ball_r": fl, "ball_l": fl, **ON}, stood, com=.145, setup=spot, **bend(-2.6, 1)); jump(n + "_give", 18, leg2(58, 62, 24), -5, DOWN, stood, com=.088, **bend(-1.02, 1)); jump(n + "_up", 8, leg2(28, 30, 12), -8, DOWN, stood, com=.078, **bend(-2.2, 1)); jump(n + "_ease", 4, leg2(14, 15, 6), -2, DOWN, stood, com=.073, **bend(-4, 1)); again(n + "_end", n + "_stand", DOWN); firm(*(f"{n}_{k}" for k in ("stand", "front", "raise", "d0", "d1", "d2", "dip", "rise", "part", "drive", "toe", "off", "land", "give", "up", "ease")))
    run(n, [(0, "stand"), (.2, "go"), (.55, "front", 1), (.95, "raise"), (1.1, "raise"), (1.23, "d0", 1), (1.33, "d1", 1), (1.45, "d2", 1), (1.6, "dip"), (1.64, "spring"), (1.7667, "rise", 1), (1.8, "part", 1), (1.8333, "drive", 1), (1.9, "toe", 1), (1.9333, "off", 1), (2.05, "air1", 1), (2.2, "air2", 1), (2.34, "air3", 1), (2.4333, "land"), (2.7, "give"), (2.98, "up", 1), (3.18, "ease", 1), (3.45, "end"), (3.7, "stand")], 2.18, setup=spot)

    # ---- pogo hops: hands on the hips, knees nearly straight, seven frames in the air (6 to 7 cm) and six on the balls of the feet; the heels stay off the floor
    n = "pogo_hops"; SETUPS["b22body_hop"] = {"props": [*mark("spot", -B, .137)]}; hop = "b22body_hop"; CREST = {"crest_r": ["pelvis", [-.141, .075, .03]], "crest_l": ["pelvis", [.141, .075, .03]]}; ON = on("spot", "r")
    AKIMBO = {"upper_arm": {"flexion": -20, "abduction": 42, "rotation": -20}, "forearm": {"flexion": 85}, "radius": {"supination": -90}, "hand": {"flexion": -40}}
    def pogo(k, a, b, c, t, heel, hold, com=.143, setup=None, air=False):
        key(f"{n}_{k}", 2, leg(a, b, c, t), leg(a, b, c, t), hold, {**side("ball", B, None if air else 0, None if air else .137), **side("heel", W + .003, None if air else heel, None)}, () if air else TOES, None if air else (0, com), None, extra={**AKIMBO, **EASE}, even=True, spots=CREST, meet={"flat_palm_r>crest_r": [0, 0, 0], "flat_palm_l>crest_l": [0, 0, 0]}, faces={"palm_face": [1, -.2, 0], "palm_face_l": [-1, -.2, 0]},
            within={"forearm": 30, "hand": 30, "toes": 15, "shin": 9, "thigh": 12, "root": 3}, weigh=2, bone=both("upper_arm", "forearm", [.72, -.62, -.30]), setup=setup)
    for k, st in (("first", hop), ("land", hop)): pogo(k, 1, 9, -16, 26, .060, {"ball_r": fl, "ball_l": fl, **ON}, setup=st)
    pogo("low", 4, 17, 4, 11, .026, TIPS); pogo("off", -2, 5, -27, 36, .080, AIR); pogo("air", 1, 8, -30, 6, None, None, air=True)
    firm(*(f"{n}_{k}" for k in ("first", "land", "low", "off"))); keys = [(0, "first")]; t = 0
    for i in range(7): keys += [(t + .1, "low", 1), (t + .2, "off", 1), (t + .3167, "air", 1), (t + .4333, "land" if i < 6 else "first")]; t += .4333
    run(n, [(round(a * 30) / 30 if k != "air" else a, k, *w) for a, k, *w in keys], .3167, setup=hop)

    # ======== walking knee hugs: on the left leg the right knee comes up and both hands draw it in; the right foot steps forward and the left knee follows. Places are those of the step: the standing foot is at 0, the next one at FAR
    n = "walking_knee_hugs"; FAR = .46; LAY = put("l", (W, .002, 0), (B, 0, .137)); NEXT = put("r", (-W, .002, FAR), (-B, 0, FAR + .137)); HOME = put("r", (-W, .002, 0), (-B, 0, .137)); TOE = {"ball_l": PIN}; STEP = {**TOE, "heel_r": PIN, "ball_r": PIN}
    FRONT = {"front_a": ["shin_r", [-.040, -.042, .054]], "front_b": ["shin_r", [.034, -.042, .054]]}; BENT = {f"{f}_0{i}": {"flexion": a} for f in ("index", "middle", "ring", "little") for i, a in ((1, 14), (2, 26), (3, 18))}
    w = lambda k, *a, **kw: key(f"{n}_{k}", *a, **{"hand": EASE, "margin": 5, **kw})
    w("stand", 1, S0, S0, FEET, {**LAY, **HOME}, com=(0, .07), within={"shin": 4}); again(n + "_go", n + "_stand", ONE_L)
    w("shift", 1, S0, S0, ONE_L, {**LAY, **HOME}, com=(.088, .07), within={"shin": 4})
    w("near", 1, leg(7, 11, 2), S0, ONE_L, {**LAY, "heel_r": [-W, .018, 0], "ball_r": [-B, .014, .137]}, ("sole_l",), (.09, .07), within={"shin_l": 4})
    w("peel", 1, leg(38, 62, -4), S0, ONE_L, {**LAY, "heel_r": [-W, None, None], "ball_r": [-B, .14, .12]}, ("sole_l",), (.092, .07), within={"shin_l": 4})
    w("up", 1, leg(86, 100, -6), S0, ONE_L, {**LAY, "knee_r": [-.050, None, None]}, ("sole_l",), (.095, .07), (swing("r", 30, 45, .14, .02), swing("l", 30, 45, .14, .02)), within={"shin_l": 4, "thigh_r": 4, "shin_r": 4}, hand=EASE)
    def hug(k, t, kn, ua, away=0, tip=1):
        key(f"{n}_{k}", tip, leg(t, kn, -8), S0, ONE_L, {**LAY, "knee_r": [0, None, None]}, ("sole_l",), (.095, .07), None, extra={**BENT, **arm(58, 8, -20, 40, -130, -20), "scapula": {"protraction": 11}}, free={"scapula": ["protraction", "elevation"]}, spots=FRONT, palms=20,
            meet={"flat_palm_r>front_a": [-away * .5, away * .6, away], "flat_palm_l>front_b": [away * .5, away * .6, away]}, faces={"palm_face": [.35, -.35, -1], "palm_face_l": [-.35, -.35, -1]}, bone={"upper_arm_r>forearm_r": [-ua[0], *ua[1:]], "upper_arm_l>forearm_l": list(ua), "hand_r>middle_01_r": [.85, .15, .1], "hand_l>middle_01_l": [-.85, .15, .1]}, within={"shin_l": 4, "thigh_r": 4, "shin_r": 5, "forearm": 50, "hand": 50, "scapula": 9}, weigh=12, margin=6)
    hug("over", 108, 112, (.20, -.60, .80), .05, 5); hug("grab", 118, 118, (.25, -.62, .78), 0, 5); hug("top", 131, 126, (.50, -.70, .52), 0, 1); G[n + "_over"]["faces"] = {"sole_l": FLOORED}
    w("down", 1, leg(58, 66, 2), leg(3, 6, 2), TOE, {**LAY, "ball_r": [-B + .02, .17, .36], "knee_r": [-.055, None, None]}, ("sole_l",), (.104, .08), (swing("r", 14, 22, .16), swing("l", 14, 22, .16)), weigh=9, hand=EASE)
    w("reach", 2, leg(34, 22, 2), leg(-4, 8, 14), TOE, {**LAY, "heel_r": [-W, .036, FAR - .03], "ball_r": [-B, .044, None]}, ("sole_l",), (.106, .10), hand=EASE, weigh=6)
    w("land", 2, leg(28, 16, -10), leg(-10, 12, 10, 24), STEP, {**NEXT, "heel_l": [W, .038, None], "ball_l": [B, 0, .137]}, ("sole_r", "toes_l"), (.042, .20), soles=150)
    w("roll", 2, leg(21, 15, -4), leg(-17, 15, 6, 36), STEP, {**NEXT, "heel_l": [W, .066, None], "ball_l": [B, 0, .137]}, ("sole_r", "toes_l"), (-.012, .36), soles=150)
    for k, h in (("over_s", STEP), ("push", {"heel_r": PIN, "ball_r": PIN})): w(k, 2, leg(12, 12, 3), leg(-22, 18, 2, 46), h, {**NEXT, "heel_l": [W, .095, None], "ball_l": [B, 0, .137]}, ("sole_r", "toes_l"), (-.070, FAR + .05), soles=150)
    # from here the right foot is the one at 0
    other(n + "_push", n + "_l_push", {"heel_l": PIN, "ball_l": PIN})
    w("off", 2, leg(-20, 26, -6, 36), leg(8, 8, 2), ONE_L, {**LAY, "ball_r": [-B, .030, .137 - FAR + .01], "heel_r": [-W, .145, None]}, ("sole_l",), (.080, .06), within={"shin_l": 5})
    w("leave", 2, leg(-14, 40, -14, 16), leg(5, 6, 2), ONE_L, {**LAY, "ball_r": [-B - .005, .075, -.24], "knee_r": [-.10, None, None]}, ("sole_l",), (.085, .08), within={"shin_l": 5})
    w("pass", 1, leg(26, 64, -6, 4), S0, ONE_L, {**LAY, "ball_r": [-B - .005, .17, .05], "knee_r": [-.095, None, None]}, ("sole_l",), (.092, .075), within={"shin_l": 4}, hand=EASE)
    w("close", 1, leg(15, 27, -1), S0, ONE_L, {**LAY, "heel_r": [-W, .046, -.005], "ball_r": [-B, .040, .130]}, ("sole_l",), (.09, .07), within={"shin_l": 4}, free={"foot_r": ["dorsiflexion"]})
    CYCLE = ("up", "over", "grab", "top", "down", "reach", "land", "roll", "over_s", "push", "off", "leave", "pass", "close", "near", "shift", "stand")
    firm(*(f"{n}_{k}" for k in CYCLE))
    for k in CYCLE:
        if k != "push": other(f"{n}_{k}", f"{n}_l_{k}")
    hugging = [(.30, "up", 1), (.28, "over", 1), (.25, "grab"), (.45, "top"), (1.0, "top"), (.40, "over", 1), (.28, "down", 1), (.25, "reach", 1), (.17, "land"), (.17, "roll", 1), (.16, "over_s"), (.07, "push")]
    keys = [(0, "stand"), (.3, "go"), (.75, "shift"), (.9, "near", 1), (1.02, "close", 1), (1.15, "peel", 1)]; t = 1.15
    for x, before in (("", []), ("l_", [(.10, "off", 1), (.12, "leave", 1), (.22, "pass", 1)])):
        for d, k, *v in before + hugging: t += d; keys.append((t, x + k, *v))
    again(n + "_set", n + "_shift", {**ONE_L, "heel_r": fl, "ball_r": fl}); again(n + "_end", n + "_stand", {**ONE_L, "heel_r": fl, "ball_r": fl})
    for d, k, *v in [(.10, "off", 1), (.12, "leave", 1), (.22, "pass", 1), (.22, "close", 1), (.16, "near", 1), (.22, "set"), (.45, "end"), (.3, "end")]: t += d; keys.append((t, k, *v))
    run(n, keys, 2.9)

    # ======== high knees: running on the spot, eight frames on the ball of one foot and four in the air; the knee comes to hip height, the opposite arm swings forward
    n = "high_knees_running"; HW, HB = .048, .058; SETUPS["b22body_run"] = {"props": [*mark("right", -HB, .137), *mark("left", HB, .137)]}; lane = "b22body_run"; LANDED = {"ball_l": fl, **on("left", "l")}
    def pump(r, l): return swing("r", r, 88, .22, -.10), swing("l", l, 88, .22, -.10)
    def sprint(k, R, Lg, hold, heel, arms, com, setup=None, rpoint={}, air=False, flats=("toes_l",)):
        key(f"{n}_{k}", 3, R, Lg, hold, {**({} if air else {"ball_l": [HB, 0, .137], "heel_l": [None, heel, None]}), **rpoint}, () if air else flats, None if air else com, pump(*arms), hand=FIST, setup=setup, weigh=4, free={"thigh_r": [], "shin_r": [], "foot_r": [], "root": [], "thigh_l": ["flexion"], "shin_l": ["flexion"]}, within={"thigh_l": 14, "shin_l": 12, "forearm": 12, "toes": 25})
    stand_ = lambda a, b, c, t, ab=-3, rot=-12: leg(a, b, c, t, ab=ab, rot=rot)
    for k in ("first", "land"): sprint(k, leg(20, 66, -12), stand_(7, 20, -2, 15, -7), LANDED, .035, (4, -4), (None, .135), lane)
    sprint("mid", leg(64, 92, -4), stand_(8, 26, 10, 6, -8), {"ball_l": PIN}, .014, (-20, 22), (None, .13)); sprint("off", leg(95, 96, 4), stand_(1, 5, -25, 33, -3, -3), AIR, .075, (-42, 44), (None, .135)); sprint("air", leg(68, 84, -8), stand_(6, 34, -24, 4), None, None, (-20, 22), None, air=True)
    sprint("drive", leg(83, 97, 1), stand_(5, 16, -8, 20, -5, -8), {"ball_l": PIN}, .043, (-34, 36), (None, .132))
    again(n + "_lift", n + "_off", None); P[n + "_lift"].pop("hold"); P[n + "_lift"].pop("reach")
    for k in ("land", "mid", "drive", "off", "lift", "air"): other(f"{n}_{k}", f"{n}_l_{k}", {"land": {"ball_r": fl, **on("right", "r")}, "off": AIR}.get(k))
    P[n + "_l_air"].pop("hold", 0); P[n + "_l_lift"].pop("hold", 0); P[n + "_l_land"]["setup"] = lane; firm(*(f"{n}_{k}" for k in ("first", "land", "mid", "drive", "off"))); keys = []
    for i in range(6):
        for f, k in ((0, "land"), (4, "mid"), (6, "drive"), (8, "off"), (9, "lift"), (10.5, "air")): keys.append(((12 * i + f) / 30, ("l_" if i % 2 else "") + k, *([] if k == "land" else [1])))
    keys[0] = (0, "first"); run(n, keys + [(72 / 30, "first")], 32 / 30, setup=lane)

    # ======== skater bound: from the bent right leg sideways to the left leg and back; nine frames in the air. Places are those of the foot that stands, at 0; the other one lands GAP away
    n = "skater_bound"; GAP = 1.05; SETUPS["b22body_ice"] = {"props": [*mark("right", -.01, .137), *mark("left", GAP + .01, .137)]}; ice = "b22body_ice"; STOOD = put("r", (0, .002, 0), (-.01, 0, .137)); FLATR = {"heel_r": PIN, "ball_r": PIN}; DOWNR = {"heel_r": fl, "ball_r": fl, **on("right", "r")}
    def skate(k, tip, R, Lg, hold, left, com, arms, flats=("sole_r",), heel=None, setup=None, **more):
        key(f"{n}_{k}", tip, R, Lg, hold, {**({} if com is None else {"ball_r": STOOD["ball_r"], "heel_r": [0, heel, None]} if heel else STOOD), **({"ball_l": left} if left else {})}, flats, com, arms, setup=setup, line=[more.pop("side", 0), cos(radians(tip)), sin(radians(tip))], hand=EASE, **more)
    ACROSS = (swing("r", -32, 30, .34, .30), swing("l", 34, 50, .0, -.45)); BETWEEN = (swing("r", 0, 40, .28, .05), swing("l", 5, 40, .28, .05)); OVER_ = (swing("r", 34, 50, .05, -.40), swing("l", -25, 30, .40, .36))
    for k, h in (("first", DOWNR), ("low", FLATR)): skate(k, 27, leg(74, 68, 21, ab=-2), leg(-4, 62, -12, 0, ab=-14), h, [-.20, .09, -.33], (-.005, .085), ACROSS, setup=ice if k == "first" else None)
    skate("load", 30, leg(82, 76, 24, ab=4), leg(4, 66, -10, 0, ab=14), FLATR, [.12, .11, -.31], (.06, .085), BETWEEN); again(n + "_spring", n + "_load", {"ball_r": PIN})
    skate("push", 24, leg(54, 50, 14, ab=18), leg(34, 52, -8, 0, ab=22), {"ball_r": PIN}, [.42, .14, -.08], (.26, .09), BETWEEN, heel=.010)
    skate("off", 17, leg(12, 10, -22, 30, ab=30), leg(44, 52, -6, 0, ab=20), AIR, [.72, .22, .06], (.44, .10), OVER_, ("toes_r",), .065, side=.05)
    skate("air", 18, leg(4, 26, -28, 4, ab=28), leg(40, 42, -4, 0, ab=20), None, None, None, OVER_, ())
    skate("land", 20, leg(38, 38, 10, ab=14), leg(4, 40, -20, 0, ab=26), DOWNR, None, (.20, .085), (swing("r", 10, 40, .30, .10), swing("l", 20, 40, .20, -.05)), setup=ice, side=.03)
    skate("give", 26, leg(66, 62, 19, ab=3), leg(-4, 54, -14, 0, ab=4), FLATR, [.12, .13, -.36], (.045, .085), (swing("r", -18, 35, .32, .2), swing("l", 30, 48, .10, -.25)))
    for k in ("low", "load", "spring", "push", "off", "air", "land", "give"): other(f"{n}_{k}", f"{n}_l_{k}", {"land": {"heel_l": fl, "ball_l": fl, **on("left", "l")}, "off": AIR}.get(k))
    P[n + "_l_air"].pop("hold", 0); P[n + "_l_land"]["setup"] = ice; firm(*(f"{n}_{k}" for k in ("first", "low", "load", "push", "off", "land", "give"))); HALF = 53 / 30
    run(n, [(0, "first")] + [(t + d, x + k, *w) for d, x, y in ((0, "", "l_"), (HALF, "l_", "")) for t, k, x, *w in ((.3, "low", x), (.56, "load", x), (.6, "spring", x), (.78, "push", x, 1), (.9, "off", x, 1), (1.05, "air", x, 1), (1.2, "land", y), (1.42, "give", y, 1), (HALF, "low" if d == 0 else "first", y if d == 0 else ""))], 1.05, setup=ice)

    # ======== broad jump: from behind a line, a dip with the arms back, both feet off the floor for fourteen frames, landing FLY further on bent knees
    n = "broad_jump"; FLY = 1.90; SETUPS["b22body_line"] = {"props": [{"id": "line", "kind": "box", "at": [0, .0015, F + .105], "size": [.90, .003, .03], "finish": "steel", "edge": .001}, *mark("start", -B2, F), *mark("far", -B2, F + FLY)]}; track = "b22body_line"
    there_ = {k: [v[0], v[1], v[2] + FLY] for k, v in stood.items()}; TIPTOE = lambda y: {**side("ball", B2, 0, F), **side("heel", W2 + .004, y, None)}; FALLEN = {**FEET, **on("far", "r")}
    for k, at, h, z in (("", stood, DOWN, 0), ("z", there_, DOWN, FLY)):
        jump(f"{n}_{k}ease", 5, leg2(15, 16, 6), -5 if not k else 8, h, at, com=.073 + z, **bend(-4, 1)); jump(f"{n}_{k}d1", 14, leg2(38, 38, 15), -28 if not k else 25, h, at, com=.076 + z, **bend(-1.75, 1)); jump(f"{n}_{k}d2", 29, leg2(74, 68, 23), -48 if not k else 50, h, at, com=.080 + z, **bend(-.78, 1))
    jump(n + "_stand", 1, leg2(4, 4, 1), 2, {**FEET, **on("start", "r")}, stood, com=.07, within={"shin": 4}, setup=track); again(n + "_go", n + "_stand", DOWN)
    jump(n + "_low", 42, leg2(108, 92, 26), -58, DOWN, stood, com=.060, **bend(-.17, 1)); again(n + "_spring", n + "_low", TIPS)
    jump(n + "_rise", 45, leg2(90, 72, 24, 6), -18, TIPS, TIPTOE(.018), TOES, .20, within={"toes": 15}); jump(n + "_drive", 37, leg2(50, 42, 4, 28), 50, TIPS, TIPTOE(.065), TOES, .36, within={"toes": 15})
    jump(n + "_lift", 31, leg2(20, 22, -14, 46), 80, TIPS, TIPTOE(.094), TOES, .45, within={"toes": 18}); jump(n + "_zf", 3, leg2(9, 9, 3), 4, DOWN, there_, com=FLY + .072, **bend(-6, 1)); 
    jump(n + "_off", 27, leg2(0, 9, -27, 56), 100, AIR, TIPTOE(.112), TOES, .52, within={"toes": 18}, bone={**both("thigh", "shin", [.05, -1, -.47]), **both("shin", "foot", [.0, -1, -.60])})
    for k, tip, l, up in (("air1", 26, leg2(34, 62, -30, 8), 118), ("air2", 31, leg2(88, 84, -6), 108), ("air3", 36, leg2(104, 62, 8), 84)): jump(f"{n}_{k}", tip, l, up, None, {**side("ball", B2, None, None), **side("heel", W2 + .004, None, None)}, ())
    jump(n + "_land", 37, leg2(104, 74, 7), 66, FALLEN, there_, com=FLY - .12, setup=track, within={"thigh": 35, "shin": 35}); jump(n + "_give", 41, leg2(110, 96, 28), 70, DOWN, there_, com=FLY + .070, **bend(-.14, 1))
    jump(n + "_soak", 40, leg2(107, 86, 19), 68, DOWN, there_, com=FLY + .01, **bend(-.3, 1)); jump(n + "_zd0", 9, leg2(26, 27, 10), 16, DOWN, there_, com=.074 + FLY, **bend(-2.5, 1))
    jump(n + "_end", 1, leg2(4, 4, 1), 2, DOWN, there_, com=FLY + .07, within={"shin": 4}); firm(*(f"{n}_{k}" for k in ("stand", "ease", "d1", "d2", "low", "rise", "drive", "lift", "off", "land", "soak", "give", "zd2", "zd1", "zd0", "zease", "zf", "end")))
    run(n, [(0, "stand"), (.3, "go"), (.52, "ease", 1), (.68, "d1", 1), (.86, "d2", 1), (1.1, "low"), (1.14, "spring"), (1.27, "rise", 1), (1.3667, "drive", 1), (1.4333, "lift", 1), (1.4667, "off", 1), (1.6, "air1", 1), (1.73, "air2", 1), (1.85, "air3", 1), (1.9333, "land"), (2.04, "soak", 1), (2.2, "give"), (2.5, "zd2", 1), (2.7, "zd1", 1), (2.82, "zd0", 1), (2.95, "zease", 1), (3.05, "zf", 1), (3.2, "end"), (3.5, "end")], 1.7, setup=track)
