"""Work on a bar: hangs, pull-ups, leg raises and the inverted row; and the push-up plus and the dragon flag."""
from math import cos, radians, sin

def add(L):
    P, G, SETUPS, PLACES = (L[k] for k in ("P", "G", "SETUPS", "PLACES"))
    pose, clip, back, NOD = (L[k] for k in ("pose", "clip", "back", "NOD"))
    ARMS, fl = L["ARMS"], L["fl"]
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    TIPS = {f"tip_{x}": [f"toes_{x}", [0, .002, .062]] for x in "rl"}  # the end of the big toe
    CHIN = {"chin": ["head", [0, -.035, .095]]}
    box = lambda i, at, size, edge=.005, finish="steel": {"id": i, "kind": "box", "at": at, "size": size, "finish": finish, "edge": edge}

    # ---- the bars, a round one of 28 mm. The high one is held from behind, so that nothing stands in front of the figure seen from the side
    HIGH, LOW, R = 2.30, .85, .014; X, BACK = .68, -.62
    def frame(more): return [q for k, x in (("a", -X), ("b", X)) for q in (
        box(f"arm_{k}", [x, HIGH, BACK / 2], [.05, .05, -BACK + .05]), box(f"upright_{k}", [x, (HIGH + .06) / 2, BACK], [.06, HIGH + .06, .06]), box(f"foot_{k}", [x, .02, BACK + .30], [.08, .04, .90]))] + [
        box("tie", [0, HIGH, BACK], [2 * X, .05, .05])] + more
    SETUPS["b15bar_high"] = {"props": [box("bar", [0, HIGH, 0], [2 * X, 2 * R, 2 * R], R), *frame([])]}

    # ---- a hand round the bar: two places on its surface, over and in front of the middle of the grip, keep it there
    def turned(along, palm):
        """The frame of the left hand for a bar that runs towards the little finger along `along`, the palm facing `palm`: rows x, y, z of the hand in the room."""
        dot = lambda a, b: sum(p * q for p, q in zip(a, b)); unit = lambda a: [p / dot(a, a) ** .5 for p in a]
        cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
        def axes(u, v): u = unit(u); v = unit([q - dot(u, v) * p for p, q in zip(u, v)]); return u, v, cross(u, v)
        A, B = axes([-.971254, .229864, .06188], [-.162, .26, .952]), axes(along, palm)
        return lambda w: [sum(dot(w, B[i]) * A[i][k] for i in range(3)) for k in range(3)]  # a direction in the room as one in the hand
    def grip(name, along, palm, *places):
        """places: a name, the way from the middle of the grip (of the left hand, in the room), the prop (with % for the side) and its face."""
        turn = turned(along, palm); out = {}
        for k, w, prop, face in places:
            o = [a + b for a, b in zip(HUBS["hub_l"][1], turn(w))]
            for x, m in (("r", -1), ("l", 1)):
                a = f"b15bar_{name}_{k}_{x}"; out[a] = {"prop": prop.replace("%", x), "face": {"left": "right", "right": "left"}.get(face, face) if x == "r" else face}
                PLACES[a] = {"joint": f"hand_{x}", "at": [round(m * o[0], 5), *(round(v, 5) for v in o[1:])], **({"region": [f"{j}_{x}" for j in ("hand", *(f"{f}_0{i}" for f in ("index", "middle", "ring", "little", "thumb") for i in (1, 2, 3)))]} if k != "end" else {})}
        return out
    ROUND = (("over", [0, R, 0], "bar", "top"), ("fore", [0, 0, R], "bar", "front"))
    UPRIGHT = [0, -.27, .96]  # where the palm of an overhand grip faces when hand and forearm are in one upright line
    UNDERHAND, INWARD = [0, -.27, -.96], [-.96, -.27, 0]
    OVER = grip("over", [1, 0, 0], UPRIGHT, *ROUND); UNDER = grip("under", [-1, 0, 0], UNDERHAND, *ROUND)
    PAIR = grip("pair", [0, 0, 1], INWARD, ("over", [0, R, 0], "bar_%", "top"), ("in", [-R, 0, 0], "bar_%", "right"), ("end", [0, 0, .10], "cap_%", "back"))  # two bars that run forward, with a cap on the end

    def hang(n, draft, half, hold=OVER, along=(1, 0, 0), palm=UPRIGHT, y=HIGH, setup="b15bar_high", com=0, ua=None, reach=(), **more):
        """Both hands round a bar, `half` metres from its middle; the weight straight below it."""
        pose(n, "bar_grip", draft, hold=hold, reach=list(reach), setup=setup)
        g = {"free": {**ARMS, "root": ["flexion"]}, "spread": .03, "bones": 15, "palms": 60, "limits": 1, "margin": 2, "even": True, **({} if com is None else {"com": [None, com], "weigh": 5}), **more}
        g["within"] = {"root": 2, "forearm": 4, **more.get("within", {})}
        g["spots"] = {**HUBS, **CHIN, **TIPS, **more.get("spots", {})}; g["meet"] = both("bar", "hub", [.2 * v for v in along])
        q = [.276 * a + .961 * v for a, v in zip(along, palm)]; g["faces"] = {"palm_face": [-q[0], *q[1:]], "palm_face_l": q, **more.get("faces", {})}  # the handle lies 74 degrees off the way the palm faces
        g["points"] = {**side("hub", half, y, 0), **more.get("points", {})}; g["bone"] = {**(both("upper_arm", "forearm", ua) if ua else {}), **more.get("bone", {})}
        G[n] = g
    arm = lambda f, ab, rot, elbow, sup, fl=4, dev=-10: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"flexion": fl, "deviation": dev}}
    girdle = lambda lift, blade=0, out=0: {"shoulder": {"elevation": lift}, "scapula": {"elevation": blade, "protraction": out}}
    legs = lambda th=7, sh=4, ft=-38: {"thigh": {"flexion": th, "abduction": -2, "rotation": -4}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": ft}}  # together, the toes hanging
    STRAIGHT = arm(0, 145, 66, 4, -72, 4, -14)
    run = lambda n, times, mid, setup="b15bar_high": clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in times], mid, loop=True, **({"setup": setup} if setup else {}))

    # ---- dead hang: arms straight, first with the shoulders up at the ears, then drawn down a little and held
    n = "dead_hang"; W = .21
    for k, lift, blade in (("loose", 20, 3), ("set", 9, 0)): hang(f"{n}_{k}", {"root": {"flexion": -5}, **back(5), **NOD(-2), **girdle(lift, blade), **legs(), **STRAIGHT}, W)
    run(n, [(0, "loose"), (.6, "loose"), (1.5, "set"), (5.0, "set"), (6.0, "loose")], 3)

    # ---- scapular pull-up: the arms stay straight, only the shoulder blades go down and back
    n = "scapular_pull_up"
    for k, lift, blade, out, root, nod in (("low", 20, 5, 4, -5, -2), ("half", 7, 0, -5, -7, -3), ("top", -8, -2, -14, -7, -2)): hang(f"{n}_{k}", {"root": {"flexion": root}, **back(3), **NOD(nod), **girdle(lift, blade, out), **legs(4, 5), **STRAIGHT}, .235)
    run(n, [(0, "low"), (.4, "low"), (.9, "half", 1), (1.4, "top"), (2.2, "top"), (2.8, "half", 1), (3.4, "low")], 1.8)

    # ---- pull-ups: from a dead hang until the chin is over the bar. The bend of the elbows says how high the body is
    ELBOW = (4, 30, 52, 74, 94, 113, 131)
    def pull(n, half, arms, top, hold=OVER, setup="b15bar_high", roots=(-4, -6, -8, -9, -10, -10, -9), elbow=ELBOW, **more):
        for i, (bend, root, (f, ab, rot, sup, fl_, dev, ua)) in enumerate(zip(elbow, roots, arms)):
            u = i / 6; hang(f"{n}_{i}", {"root": {"flexion": root}, **back(4 - 5 * u), **NOD(-root / 4), **girdle(18 * (1 - u) ** 2 - 2 * u, 2 - 9 * u, -9 * u), **legs(5, 6), **arm(f, ab, rot, bend, sup, fl_, dev)}, half, hold=hold, setup=setup, ua=ua,
                                 **{**more, "within": {"forearm": 12 if i == 6 else 4, **more.get("within", {})}, **({"points": {"chin": [0, *top] if i == 6 else [0, None, top[1] - .02]}} if i > 4 or i == 4 and hold is not UNDER else {})})  # the face goes up behind the bar
        t = (.3, .6, .87, 1.13, 1.4, 1.68, 2.05); d = (2.45, 2.9, 3.25, 3.6, 3.95, 4.3, 4.75)
        run(n, [(0, "0"), *[(a, str(i), *([1] if 0 < i < 6 else [])) for i, a in enumerate(t)], *[(a, str(6 - i), *([1] if 0 < i < 6 else [])) for i, a in enumerate(d)]], 2.25, setup)
    CHINOVER = (HIGH + .035, -.03)
    pull("pull_up", .235, ((0, 145, 68, -74, 0, -14, None), (-30, 130, 95, -95, 4, -6, [.42, .85, .22]), (-20, 115, 90, -105, 8, -2, [.62, .55, .33]), (70, 36, 0, -125, 15, 0, [.68, .15, .35]), (45, 30, 12, -125, 15, -3, [.66, -.3, .30]), (25, 30, 30, -118, 14, -5, [.58, -.7, .2]), (17, 35, 54, -101, 14, -3, [.45, -1, .05])), CHINOVER)
    SLANT = (cos(radians(14)), -sin(radians(14)), 0); WIDE = grip("wide", SLANT, UPRIGHT, *ROUND)  # the arms spread in a Y, so the hands lean outwards on the bar
    pull("wide_grip_pull_up", .40, ((0, 130, 68, -74, 0, -14, None), (-30, 115, 90, -90, 4, 2, [.75, .65, .15]), (-20, 100, 85, -95, 8, 5, [.90, .35, .2]), (0, 80, 80, -100, 10, 8, [.95, -.05, .25]), (10, 62, 75, -100, 12, 10, [.88, -.4, .22]), (15, 50, 70, -100, 14, 12, [.75, -.7, .15]), (15, 42, 65, -95, 14, 12, [.65, -1, .05])), CHINOVER, hold=WIDE, along=SLANT, elbow=(4, 24, 44, 62, 80, 96, 112))
    FRONT = ([.05, 1, .15], [.10, .85, .5], [.14, .55, .8], [.18, .15, .95], [.20, -.3, .9], [.22, -.75, .6], [.24, -1, .25])
    pull("chin_up", .185, tuple((f, 6, 0, -14, 5, -10, None if f > 165 else ua) for f, ua in zip((172, 150, 125, 100, 72, 45, 22), FRONT)), CHINOVER, hold=UNDER, along=(-1, 0, 0), palm=UNDERHAND)
    SETUPS["b15bar_pair"] = {"props": [*[q for k, m in (("r", -1), ("l", 1)) for q in (box(f"bar_{k}", [m * .21, HIGH, (BACK + .10) / 2], [2 * R, 2 * R, .10 - BACK], R), box(f"cap_{k}", [m * .21, HIGH, .11], [.044, .044, .02], .01, "rubber"))], *frame([])[1:3], *frame([])[4:]]}
    pull("neutral_grip_pull_up", .21, tuple((f, 8, 0, -80, 5, -10, None if f > 165 else [.2 + .1 * (ua[0] > .1), *ua[1:]]) for f, ua in zip((172, 150, 125, 100, 72, 45, 22), FRONT)), (HIGH + .04, .0), hold=PAIR, setup="b15bar_pair", along=(0, 0, 1), palm=INWARD)

    # ---- leg raises from the hang: the pelvis rolls back, the arms stay straight
    def raises(n, keys, times, mid, half=.21, **top):
        for k, root, bow, leg, *wide in keys:
            hang(f"{n}_{k}", {"root": {"flexion": root}, **back(bow), **NOD(-2), **girdle(9, 0, -3), **legs(*leg), **STRAIGHT}, half, **(wide[0] if wide else {}))
        run(n, times, mid)
    UPDOWN = [(0, "low"), (.3, "low"), (.7, "q1", 1), (1.1, "half", 1), (1.45, "q3", 1), (1.9, "top"), (2.3, "top"), (2.9, "q3", 1), (3.4, "half", 1), (3.9, "q1", 1), (4.5, "low")]
    raises("hanging_knee_raise", (("low", -5, 5, (7, 4, -38)), ("q1", -7, 10, (28, 32, -30)), ("half", -12, 16, (46, 60, -22)), ("q3", -17, 21, (61, 80, -18)), ("top", -21, 25, (70, 90, -15))), UPDOWN, 2.1)
    raises("hanging_leg_raise", (("low", -5, 5, (7, 2, -42)), ("q1", -9, 11, (22, 2, -42)), ("half", -16, 20, (38, 2, -42)), ("q3", -24, 29, (52, 2, -42)), ("top", -31, 37, (61, 2, -42))), UPDOWN, 2.1)
    # toes to bar: the same, and on until the toes touch the bar between the hands; the shoulders open less and less
    PIKE = lambda f: arm(f, 11, -37, 4, -145)
    for k, root, bow, th, arms in (("low", -5, 5, 7, PIKE(176)), ("q1", -14, 18, 34, PIKE(170)), ("half", -29, 35, 60, PIKE(163)), ("q3", -48, 50, 82, PIKE(155)), ("q4", -70, 60, 103, PIKE(145)), ("top", -84, 66, 118, PIKE(138))):
        end = k == "top"
        hang(f"toes_to_bar_{k}", {"root": {"flexion": root}, **back(bow), **NOD(0), **girdle(9, 0, -3), **legs(th, 2, -45), **arms}, .23, within={"root": 25 if end else 3, **({"thigh": 15} if end else {})},
             **({"free": {**ARMS, "root": ["flexion"], "thigh": ["flexion", "abduction"]}, "points": side("tip", .05, HIGH - .014, .012)} if end else {}))
    run("toes_to_bar", [(0, "low"), (.3, "low"), (.7, "q1", 1), (1.05, "half", 1), (1.4, "q3", 1), (1.75, "q4", 1), (2.2, "top"), (2.5, "top"), (3.1, "q4", 1), (3.6, "q3", 1), (4.1, "half", 1), (4.6, "q1", 1), (5.2, "low")], 2.35)

    # ---- inverted row: under a low bar, the heels on the floor, one straight line from head to heels
    SETUPS["b15bar_low"] = {"props": [box("bar", [0, LOW, 0], [2 * X, 2 * R, 2 * R], R), *[q for k, x in (("a", -X), ("b", X)) for q in (box(f"upright_{k}", [x, (LOW + .03) / 2, 0], [.05, LOW + .03, .05]), box(f"foot_{k}", [x, .02, 0], [.08, .04, .70]))]]}
    PLACES.update({f"heel_b15bar_{x}": {"joint": f"foot_{x}", "at": [.0053 * m, -.0426, -.0495]} for x, m in (("r", 1), ("l", -1))}); HEELS = {f"heelback_{x}": ["foot_" + x, PLACES[f"heel_b15bar_{x}"]["at"]] for x in "rl"}  # the back of the heel, on which the straight leg rests
    n = "inverted_row"; BREAST = {"chest": ["spine_05", [0, -.045, .175]]}; TILT = [0, -.464, .883]; ROW = grip("row", [1, 0, 0], TILT, *ROUND)  # the forearms lean: shoulders towards the head at the start, under the bar at the top
    for k, root, pro, (f, ab, rot, bend, sup), ua in (("top", -57, -14, (0, 40, 10, 128, -120), [.55, -.75, .45]), ("low", -70, 10, (90, 11, -50, 5, -130), None), ("q0", -74, 6, (70, 20, -55, 32, -125), [.35, .75, .5]), ("q1", -68, 2, (60, 32, -60, 60, -118), [.5, .6, .6]), ("half", -65, -5, (60, 28, -25, 86, -130), [.65, .25, .7]), ("q3", -61, -10, (35, 36, -8, 109, -125), [.68, -.3, .65])):
        top = k == "top"
        hang(f"{n}_{k}", {"root": {"flexion": root}, **back(4), **NOD(1), **girdle(0, -4, pro), **legs(-2, 2, -4), **arm(f, ab, rot, bend, sup, 4, 0)}, .27, hold={**ROW, **{f"heel_b15bar_{x}": fl if k == "low" else {"pin": True} for x in "rl"}}, palm=TILT, y=LOW, setup="b15bar_low", com=None, ua=ua, spots={**BREAST, **HEELS}, free={**ARMS, "root": ["flexion"], "thigh": ["abduction"], "foot": ["dorsiflexion", "inversion"]}, soles=40, faces={f"sole_{x}": [0, .53, -.85] for x in "rl"},  # the feet stay as they are
             within={"root": 10, "foot": 18, "thigh": 4, "forearm": 15 if top else 4}, **({} if top else {"like": [f"{n}_top", ["heelback_r", "heelback_l"]]}), points={**side("heelback", .05, 0, None), "chest": [0, LOW - R - .006, .0]} if top else {})
    run(n, [(0, "low"), (.3, "low"), (.55, "q0", 1), (.78, "q1", 1), (1.02, "half", 1), (1.28, "q3", 1), (1.65, "top"), (2.1, "top"), (2.6, "q3", 1), (2.95, "half", 1), (3.27, "q1", 1), (3.57, "q0", 1), (3.95, "low")], 1.9, "b15bar_low")

    # ---- push-up plus: the push-up, and at the top the shoulder blades slide apart
    n = "push_up_plus"; CHEST = {"chest": ["spine_05", [0, -.108, .172]]}; FLAT, PALMS, UP = L["FLAT"], L["PALMS"], L["UP"]; ahead = both("hand", "middle_01", [sin(radians(4)), .06, cos(radians(4))])
    for k, root, out, (f, ab, bend, sup), foot, chest, bone in (("top", 70, 0, (68, 0, 4, -140), 13, None, both("upper_arm", "hand", [.12, -1, -.06])), ("quarter", 75.5, 0, (45, 5, 42, -142), 16, None, both("upper_arm", "forearm", [.36, -.85, -.8])), ("mid", 79, 0, (30, 22, 58, -105), 20, .19, both("upper_arm", "forearm", [.27, -.45, -1])), ("low", 87, 0, (-2, 28, 100, -105), 26, .035, both("upper_arm", "forearm", [.3, .2, -1])),
                                                                ("plus", 69, 21, (68, 0, 4, -140), 13, None, both("upper_arm", "hand", [.12, -1, -.06]))):
        pose(f"{n}_{k}", None, {**FLAT, "thigh": {"flexion": 0, "abduction": 3, "rotation": -20}, "shin": {"flexion": 2}, "toes": {"extension": 60}, "root": {"flexion": root}, "neck": {"flexion": -6}, "scapula": {"protraction": out}, "upper_arm": {"flexion": f, "abduction": ab, "rotation": -30}, "forearm": {"flexion": bend}, "radius": {"supination": sup}, "hand": {"flexion": -88}, "foot": {"dorsiflexion": foot}}, hold={"flat_palm": fl, "ball": fl})
        G[f"{n}_{k}"] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["abduction"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "spread": .05, "palms": 25, "soles": 50, "faces": {**PALMS, "toes_r": UP, "toes_l": UP}, "floor": .5, "limits": 2, "margin": 3, "sink": 4, "even": True, "bones": 40, "spots": CHEST, "bone": {**bone, **ahead},
                         **({} if k == "top" else {"like": [f"{n}_top", ["ball_r", "ball_l"]]}), "within": {"root": 8, "toes": 30, "forearm": 40 if chest else 5}, "points": {**side("flat_palm", .27, .006, 0), **(side("ball", .07, .002, None) if k == "top" else {}), **({"chest": [None, chest, None]} if chest else {})}}
    run(n, [(0, "top"), (.2, "top"), (.62, "quarter", 1), (1.0, "mid", 1), (1.8, "low"), (2.0, "low"), (2.65, "mid", 1), (3.0, "quarter", 1), (3.45, "top", 1), (4.1, "plus"), (4.9, "plus"), (5.5, "top")], 4.5, None)

    # ---- dragon flag: on the shoulders, the hands hold the end of the bench behind the head
    n = "bench_dragon_flag"; TOP, END = .43, -.95; L["bench"]("b15bar_bench", END + .66, 1.32, TOP, .30)
    HOOK = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 62), (2, 20), (3, 2))}; ON = {"flat_palm": {"prop": "pad", "face": "back"}, "upper_back": {"prop": "pad"}}
    for k, up, bow in (("top", 62, 40), ("q1", 53, 33), ("q2", 43, 25), ("half", 32, 16), ("q3", 20, 7), ("low", 9, 2)):
        chest = radians(up - bow); rest = max(((.06, -.068), (.10, -.063), (.125, -.054)), key=lambda q: q[0] * sin(chest) - q[1] * cos(chest))  # the place of the upper back that is lowest at this tilt
        pose(f"{n}_{k}", None, {**HOOK, "root": {"flexion": -90 - up}, **{f"spine_0{i + 1}": {"flexion": w * bow} for i, w in enumerate((.05, .1, .2, .325, .325))}, **NOD((up - bow) / 3 + 6), **legs(-bow / 8, 0, -42), "upper_arm": {"flexion": 140, "abduction": 8, "rotation": 0}, "forearm": {"flexion": 85}, "radius": {"supination": -40}, "hand": {"flexion": -10}}, hold=ON, setup="b15bar_bench")
        G[f"{n}_{k}"] = {"free": {**ARMS, "neck": ["flexion"]}, "within": {"neck_01": 12, "neck_02": 12, "head": 12}, "spread": .04, "limits": 1, "margin": 2, "even": True, "palms": 40, "bones": 15, "faces": {"palm_face": [0, 0, 1], "palm_face_l": [0, 0, 1]}, "spots": {"rest": ["spine_05", [0, *rest]], "nape": ["head", [0, .045, -.087]], "crest": ["head", [0, .095, -.087]]},
                         "bone": {**both("upper_arm", "forearm", [.15, .85, -.6]), **both("hand", "middle_01", [0, -1, 0])}, "points": {**side("flat_palm", .09, TOP - .042, END), "rest": [0, TOP, None], "nape": [0, TOP + .004, END + .11], "crest": [0, TOP + .004, None]}}
    run(n, [(0, "top"), (.4, "top"), (1.1, "q1", 1), (1.7, "q2", 1), (2.3, "half", 1), (2.9, "q3", 1), (3.6, "low"), (4.0, "low"), (4.5, "q3", 1), (4.95, "half", 1), (5.4, "q2", 1), (5.85, "q1", 1), (6.5, "top")], 3.8, "b15bar_bench")
