"""Kettlebell work, part two: push press, thruster, farmer's carry, one-arm press, double clean and press. The Turkish get-up is in more_b9_body.py."""
from math import cos, degrees, pi, radians, sin

def add(L):
    P, G, M = (L[k] for k in ("P", "G", "M"))
    pose, clip = L["pose"], L["clip"]
    FEET, FLAT, ARMS, LEGS3B, UP, GRIP, fingers, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "GRIP", "fingers", "fl"))
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]]}  # the middle of each palm, where the handle lies
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}
    LOOSE = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 12), (2, 18), (3, 10))}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    # an arm: draft, where the upper arm, the forearm and the palm point (x away from the middle); None leaves a direction free
    EMPTY = (arm(2, 8, 0, 10, -85), [.27, -1, 0], [.20, -1, .16], [-1, 0, 0])
    RACK = (arm(26, 8, 10, 140, -75), [.20, -1, .42], [-.10, 1, .20], [-1, 0, -.25])
    HALF = (arm(75, 20, 20, 95, -110), [.45, -.05, .85], [-.06, 1, -.02], [-.8, 0, .6])
    TOP = (arm(168, 8, 20, 5, -140), [.13, 1, .05], [.0, 1, .0], [-.25, 0, 1])

    def key(n, stance, tip, leg, r, l=EMPTY, hold=FEET, line=None, knee=None, hips=None, com=.07, points={}, lift=(0, 0), root=6, fist="rl", spine=None, **more):
        """Both feet flat, the trunk tipped forward by `tip` degrees. stance: half the distance between the heels, how far the feet turn out, how far the right foot stands ahead."""
        w, out, ahead = (*stance, 0)[:3]; th, sh, ft, ab, rot = leg; arms = {"r": r, "l": l}
        pose(n, None, {**{k: v for x in "rl" for k, v in fingers(x, GRIP if x in fist else LOOSE).items()}, "root": {"flexion": tip}, "neck": {"flexion": -tip / 5}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": -10 if sh > 30 else 0}, "foot": {"dorsiflexion": ft},
            "scapula_r": {"elevation": lift[0]}, "scapula_l": {"elevation": lift[1]}, **{f"{j}_{x}": v for x in "rl" for j, v in arms[x][0].items()}}, hold=hold, reach=["thigh"])
        bone = {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))]}; face = dict(SOLES)
        for x, m in (("r", -1), ("l", 1)):
            _, ua, fa, palm = arms[x]
            for k, v in ((f"upper_arm_{x}>forearm_{x}", ua), (f"forearm_{x}>hand_{x}", fa)):
                if v: bone[k] = [m * v[0], *v[1:]]
            if palm: face["palm_face" if x == "r" else "palm_face_l"] = [m * palm[0], *palm[1:]]
            if line: bone[f"thigh_{x}>shin_{x}"] = [m * line[0], *line[1:]]
        t = lambda m, x, z: [m * (w + z * sin(radians(out))), 0, z * cos(radians(out)) + (ahead if m < 0 else 0)]
        G[n] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": root, "shin": 25, "forearm": 25, **more.pop("within", {})}, "spread": .03, "bones": 50, "palms": 20, "soles": 40, "weigh": 2, "limits": 1, "margin": 4, **({"even": True} if r is l and not ahead else {}), "com": [None, com + ahead / 2],
                "spots": {**HUBS, **HIPMID}, "faces": face, "bone": bone, "points": {"heel_r": t(-1, 0, 0), "heel_l": t(1, 0, 0), "ball_r": t(-1, 0, .137), "ball_l": t(1, 0, .137), **(side("knee", knee, None, None) if knee else {}), **({"hipmid": [0, hips, None]} if hips else {}), **points}, **more}
    run = lambda n, keys, mid, bells, **kw: (clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True), M[n].update(kw))
    TALL = (4, 4, 1, 8, 10)

    # ---- push press: the kettlebell at the right shoulder, a short dip with the trunk upright, the legs drive and the arm finishes
    n = "kettlebell_push_press"; ST = (.15, 5)
    key(n + "_rack", ST, 1, TALL, RACK, fist="r"); key(n + "_dip", ST, 3, (32, 56, 27, 10, 10), RACK, fist="r", line=[.30, -1.75, 1])
    key(n + "_half", ST, 1, TALL, HALF, fist="r"); key(n + "_top", ST, 1, TALL, TOP, fist="r", lift=(8, 0))
    run(n, [(0, "rack"), (.4, "rack"), (.95, "dip"), (1.25, "rack", 1), (1.5, "half", 1), (1.95, "top"), (2.5, "top"), (3.1, "half", 1), (3.7, "rack")], 2.2, ["kettle_r"], ball="forearm")

    # ---- thruster: a squat with the kettlebell at the right shoulder, and the press out of it in one go
    n = "kettlebell_thruster"; ST = (.16, 18)
    key(n + "_rack", ST, 1, TALL, RACK, fist="r")
    OFF = (arm(20, 25, 0, 20, -85), [.50, -1, .25], [.30, -1, .45], [-1, 0, 0])  # the free arm a little out and forward in the squat
    for k, tip, leg, line, h in (("q1", 14, (58, 58, 20, 18, 16), [.42, -1.0, 1], None), ("q2", 24, (88, 96, 30, 22, 16), [.44, -.42, 1], None), ("low", 33, (116, 116, 34, 24, 16), [.54, -.06, 1], None)):
        key(f"{n}_{k}", ST, tip, leg, (RACK[0], [.22, -1, .75], [-.10, 1, .22], RACK[3]), OFF, fist="r", line=line, hips=h, com=.085)
    key(n + "_half", ST, 1, TALL, HALF, fist="r"); key(n + "_top", ST, 1, TALL, TOP, fist="r", lift=(8, 0))
    run(n, [(0, "rack"), (.3, "rack"), (.9, "q1", 1), (1.35, "q2", 1), (1.95, "low"), (2.1, "low"), (2.5, "q2", 1), (2.8, "q1", 1), (3.15, "rack", 1), (3.45, "half", 1), (3.95, "top"), (4.35, "top"), (5.0, "half", 1), (5.6, "rack")], 2.02, ["kettle_r"], ball="forearm")

    # ---- one-arm press: no help from the legs, the right foot a little ahead
    n = "kettlebell_single_arm_press"; ST = (.11, 8, .07)
    key(n + "_rack", ST, 1, TALL, RACK, fist="r"); key(n + "_q1", ST, 1, TALL, (arm(50, 15, 15, 120, -90), [.34, -.62, .72], [-.10, 1, .08], [-1, 0, .1]), fist="r")
    key(n + "_half", ST, 1, TALL, HALF, fist="r"); key(n + "_q3", ST, 1, TALL, (arm(125, 15, 20, 55, -125), [.36, .62, .60], [-.03, 1, -.10], [-.5, 0, .9]), fist="r", lift=(4, 0)); key(n + "_top", ST, 1, TALL, TOP, fist="r", lift=(8, 0))
    run(n, [(0, "rack"), (.4, "rack"), (.85, "q1", 1), (1.2, "half", 1), (1.55, "q3", 1), (2.0, "top"), (2.5, "top"), (3.05, "q3", 1), (3.5, "half", 1), (3.95, "q1", 1), (4.5, "rack")], 2.25, ["kettle_r"], ball="forearm")

    # ---- double clean and press: both kettlebells swing back between the legs, come up close to the body and turn over onto the forearms; then they are pressed
    n = "kettlebell_clean_and_press"; ST = (.24, 28); BACKW = [0, 0, -1]; X = .120
    hang = lambda f, ua=None, palm=BACKW: (arm(f, -8, -20, 4, -165), ua, None, palm); IN = {"forearm": 4, "hand": 14}
    hub = lambda y, z, x=X: side("hub", x, y, z)
    both = lambda k, tip, leg, a, *q, **kw: key(f"{n}_{k}", ST, tip, leg, a, a, *q, **kw)
    both("floor", 64, (114, 62, 9, 24, 16), hang(70), points=hub(.235, .36), knee=.29, com=.09, within=IN)
    both("hike", 64, (110, 55, 7, 24, 16), hang(50), points=hub(.33, .14), knee=.295, com=.10, within=IN)
    both("back", 68, (108, 46, 6, 26, 16), hang(32), points=hub(.405, .07), knee=.315, com=.11, within=IN)
    both("q1", 53, (80, 36, 4, 22, 15), hang(40), points=hub(.50, .22, .124), knee=.30, com=.13, within=IN)
    both("q2", 34, (54, 26, 3, 22, 15), hang(36, palm=[-.06, 0, -1]), points=hub(.60, .32, .127), knee=.27, com=.075, within=IN)
    both("hip", 12, (24, 16, 2, 18, 14), hang(26, palm=[-.22, 0, -1]), points=hub(None, .31, .14), knee=.22, within=IN)
    both("pull", 1, TALL, (arm(10, 20, -20, 80, -110), [.42, -1, .0], [-.20, -.10, 1], [-1, -.1, 0]), lift=(6, 6))
    both("turn", 1, TALL, (arm(20, 14, 0, 125, -90), [.28, -1, .22], [-.15, .75, .75], [-1, 0, 0]), lift=(3, 3))
    both("rack", 1, TALL, RACK); both("half", 1, TALL, HALF); both("top", 1, TALL, TOP, lift=(8, 8))
    run(n, [(0, "floor"), (.4, "floor"), (.65, "hike", 1), (.95, "back"), (1.17, "q1", 1), (1.3, "q2", 1), (1.45, "hip", 1), (1.63, "pull", 1), (1.82, "turn", 1), (2.05, "rack"), (2.55, "rack"), (3.0, "half", 1), (3.5, "top"), (3.9, "top"), (4.45, "half", 1), (5.0, "rack"), (5.3, "rack"), (5.55, "turn", 1), (5.78, "pull", 1), (5.98, "hip", 1), (6.14, "q2", 1), (6.28, "q1", 1), (6.55, "back"), (6.85, "hike", 1), (7.2, "floor")], 3.7, ["kettle_r", "kettle_l"],
        ball=[[0, "arm"], [1.5, "arm"], [1.95, "forearm"], [5.35, "forearm"], [5.85, "arm"]])

    # ---- farmer's carry: four steps forward, the last one brings the feet together. Every key is worked out from the phase of the walk at its moment.
    n = "kettlebell_farmers_carry"; S, W, N, T0, T1 = .50, .105, 4, .4, 4.1
    ease = lambda s: s * s * (3 - 2 * s); clamp = lambda s: max(0., min(1., s)); PIN = {"pin": True}
    CARRY = (arm(0, 12, 0, 4, -85), [.27, -1, .0], [.25, -1, .05], [-1, 0, 0])
    rests = lambda k: {"r": 0, "l": 0} if k == 0 else {x: S * min(N - 1, j) for x in "rl" for j in (k if (k % 2 == 1) == (x == "r") else k - 1,)}  # where each foot stands after step k
    OFF_, ON_, DOWN_ = .1, .80, .92; HIGH = .082  # parts of a step: the ball of the foot leaves the floor, the heel lands, the ball is down; how high the heel is when the foot leaves
    def foot(u, a, b, ahead):  # heel and ball (y, z) of the foot that steps from a to b; u: 0 to 1 through the step
        if u < OFF_: h = .062 + .020 * u / OFF_ if ahead else HIGH * u / OFF_; return (h, a + .137 - (.137 ** 2 - h * h) ** .5), (0, a + .137), True
        if u > ON_: h = .032 * clamp((DOWN_ - u) / (DOWN_ - ON_)); return (0, b), (h, b + (.137 ** 2 - h * h) ** .5), False
        s = (u - OFF_) / (ON_ - OFF_); z = ease(clamp((s - .07) / .90)); lift = HIGH * (1 - s) ** 1.2 + .40 * s * (1 - s) ** 1.3; toe = .032 * s + .034 * clamp(s / .05) * (1 - s) + .26 * s * (1 - s) ** 1.3; zb = a + .137 + (b - a) * z; d = lift - toe
        return (lift, zb - (.137 ** 2 - d * d) ** .5), (toe, zb), False
    def walk(p, name, hold):
        k = min(int(p), N - 1); u = p - k; x = "r" if k % 2 == 0 else "l"; o = "l" if x == "r" else "r"; A, B = rests(k), rests(k + 1); m = {"r": -1, "l": 1}
        heel, ball, bent = foot(u, A[x], B[x], 0 < k); stay = A[o]
        down = (.025, .011, .012, .002)[k] * clamp((u - .8) / .2); heel, ball = (heel[0] - down, heel[1]), (ball[0] - down, ball[1])  # measured: without it each step lands this much higher than the one before
        rise = clamp((u - .62) / .38) * .062 if k < N - 1 else 0; sh = (rise, stay + .137 - (.137 ** 2 - rise * rise) ** .5)
        body = S * (ease(clamp(p / 1)) * .5 if p < 1 else .5 + (p - 1) if p < N - 1 else N - 1.5 + .5 * ease(p - N + 1)); sway = .028 * m[o] * sin(pi * clamp(u)) 
        y = .886 - .072 * abs(cos(pi * u)) ** 1.5 * (1 if 0 < k < N - 1 or (k == 0) == (u > .5) else 0); out = .016 * sin(pi * clamp((u - OFF_) / (ON_ - OFF_)))
        draft = {x: (22 if u > .3 else 0, 30, 0), o: (4, 6, 2)}
        pose(name, "bar_grip", {"root": {"flexion": 2}, **CARRY[0], **{f"{j}_{s}": {d: v} for s, q in draft.items() for j, d, v in zip(("thigh", "shin", "foot"), ("flexion", "flexion", "dorsiflexion"), q)}}, hold=hold, reach=[])
        G[name] = {"free": {**ARMS, **LEGS3B, "toes": ["extension"], "root": ["flexion"]}, "within": {"root": 3, "forearm": 4}, "spread": .03, "bones": 50, "palms": 20, "soles": 25, "limits": 2, "margin": 7, "spots": {**HUBS, **HIPMID},
                   "points": {"hipmid": [sway, y, stay * 0 + body + .05], f"heel_{x}": [m[x] * (W + out), *heel], f"ball_{x}": [m[x] * (W + .018 + out), *ball], f"heel_{o}": [m[o] * W, *sh], f"ball_{o}": [m[o] * (W + .018), 0, stay + .137]},
                   "faces": {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0], **({f"toes_{x}": UP} if bent else {}), f"toes_{o}": UP}, "bone": {"spine_01>neck_01": [0, 1, .02], **{f"{a}_{s}>{b}_{s}": [m[s] * v[0], *v[1:]] for s in "rl" for a, b, v in (("upper_arm", "forearm", CARRY[1]), ("forearm", "hand", CARRY[2]))}}}
    def clock(t):  # the movement starts and stops softly over the whole walk: what the eased clock shows at this moment
        s = clamp((t - T0) / (T1 - T0)); return T0 + (T1 - T0) * ease(s)
    def moment(c):  # and when it shows that
        a, b = T0, T1
        for _ in range(50): a, b = ((a + b) / 2, b) if clock((a + b) / 2) < c else (a, (a + b) / 2)
        return (a + b) / 2
    SOFT = .6  # seconds in which the walk gets going, and in which it comes to rest
    def phase(t):  # steps taken at a moment
        t = max(0., min(T1 - T0, t - T0)); v = N / (T1 - T0 - SOFT); return v * t * t / 2 / SOFT if t < SOFT else N - v * (T1 - T0 - t) ** 2 / 2 / SOFT if t > T1 - T0 - SOFT else v * (t - SOFT / 2)
    def reached(p):
        a, b = T0, T1
        for _ in range(50): a, b = ((a + b) / 2, b) if phase((a + b) / 2) < p else (a, (a + b) / 2)
        return (a + b) / 2
    change = [reached(k) for k in range(1, N)]; 
    def stance(t):  # the foot that carries: heel and ball, then only the ball, from when its heel begins to rise
        k = sum(t > c - .004 for c in change); x = "l" if k % 2 == 0 else "r"; return {f"{a}_{x}": PIN for a in (("ball",) if k < N - 1 and phase(t) - k > .38 else ("heel", "ball"))}
    times = sorted({round(c, 3) for c in change} | {round(clock(reached(k + u)), 3) for k in range(N) for u in (OFF_ / 2, OFF_, .135, .18, .26, .40, .55, .66, .74, ON_, DOWN_)}); times = [t for i, t in enumerate(times) if i == 0 or t - times[i - 1] > .022 or any(abs(t - c) < .002 for c in change)]
    walk(0, n + "_stand", FEET); walk(0, n + "_go", stance(0)); walk(N, n + "_end", stance(T1)); keys = [(0, "stand"), (.1, "go"), (T0, "go")]
    for i, t in enumerate(times): walk(phase(moment(t)), f"{n}_{i}", stance(t)); keys.append((t, str(i), 1))
    G[n + "_end"]["trunk"] = .3  # asking for the trunk once makes the solver work on several poses at once
    clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in [*keys, (T1, "end"), (T1 + .5, "end")]], 2.0, ["kettle_r", "kettle_l"], loop=True, nopin=True); M[n].update(ball="down")
