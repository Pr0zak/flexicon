"""Kettlebell work, part two: push press, thruster, farmer's carry, one-arm press, double clean and press, Turkish get-up."""
from math import acos, asin, atan2, cos, degrees, pi, radians, sin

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

    # ---- Turkish get-up: from lying on the back to standing, the kettlebell straight above the right shoulder all the way, and back down the same way.
    # Each key gives the middle of the hips, where the hips and the chest face (the direction up along them and the direction to their left side), the left leg and the left arm. The right foot stays where it is.
    n = "kettlebell_turkish_get_up"
    dot = lambda a, b: sum(p * q for p, q in zip(a, b)); add_ = lambda a, b, k=1: [p + k * q for p, q in zip(a, b)]; times_ = lambda a, k: [p * k for p in a]; norm = lambda a: times_(a, 1 / dot(a, a) ** .5)
    cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    def frame(u, l): u = norm(u); l = norm(add_(l, u, -dot(l, u))); return l, u, cross(l, u)
    into = lambda F, v: [dot(v, a) for a in F]
    def turned(F):  # flexion, side bend and rotation of a frame (degrees)
        l, u, f = F; s = asin(max(-1, min(1, u[0]))); a = atan2(u[2], u[1]); x0 = [cos(s), -sin(s) * cos(a), -sin(s) * sin(a)]; z0 = cross(x0, u); return degrees(a), degrees(s), degrees(atan2(-dot(l, z0), dot(l, x0)))
    def limb(F, v, m):  # flexion and abduction of a limb that points to v; m: -1 right, 1 left
        v = into(F, norm(v)); f = degrees(atan2(v[2], -v[1])); return f if f > -90 else min(f + 360, 172), degrees(asin(max(-1, min(1, m * v[0]))))
    def two(h, a, pole, p=.420, q=.397):  # the knee between hip and ankle
        d = add_(a, h, -1); D = dot(d, d) ** .5; D1 = min(D, p + q - .002); d = norm(d); t = (D1 * D1 + p * p - q * q) / (2 * D1); w = norm(add_(pole, d, -dot(pole, d))); return add_(add_(h, d, t), w, max(0, p * p - t * t) ** .5), 180 - degrees(acos(max(-1, min(1, (p * p + q * q - D1 * D1) / (2 * p * q)))))
    PLACE = (.64, 0, -.66); ELBOW = (.37, .045, -.80); AWAY = [.88, .05, .45]  # of the left hand, the left elbow, and where the left fingers point
    BEARS = ("off", "bridge", "sweep0", "sweep_a", "sweep_b", "sweep1", "sweep_c", "sweep2", "sweep_d", "knee")  # the left hand carries: it stays where it was put, and the arm bends to it
    TWICE = {f"{a}{i}": ["foot_r", [.0056, -.0592, -.0243]] if a == "heel_again" else ["toes_r", [0, -.014, 0]] for a in ("heel_again", "ball_again") for i in (1, 2)}  # the foot that stands counts three times
    HEELL = (.50, .004, .27); ANK = {"ankle_l": ["foot_l", [0, 0, 0]], "kneej_l": ["shin_l", [0, 0, 0]], "elbow_l": ["forearm_l", [0, 0, 0]], "elbow_r": ["forearm_r", [0, 0, 0]], "kneej_r": ["shin_r", [0, 0, 0]]}
    PINR = {"heel_r": PIN, "ball_r": PIN, "over_foot_r": PIN}
    def up(k, hip, pu, pl, cu, cl, left, hand, hold=PINR, floor=False, look=0, nod=3, toes=False, com=None, tight=False, more_points={}, more_bone={}, turn=(-20, -130), rw=35, **more):
        """left: ("heel",) straight on its heel, or (knee, ankle) places, or a dict of points. hand: "flat", "elbow" (forearm and palm on the floor), "palm", or (upper arm, forearm) directions."""
        Fp, Fc = frame(pu, pl), frame(cu, cl); a = turned(Fp); rel = turned([into(Fp, v) for v in Fc]); ang = {"root": dict(zip(("flexion", "side_bend", "rotation"), a))}
        for i, (f, s, r) in enumerate(((.22, .1, .07), (.22, .2, .09), (.20, .25, .13), (.18, .25, .40), (.18, .2, .31))): ang[f"spine_0{i + 1}"] = {"flexion": rel[0] * f, "side_bend": rel[1] * s, "rotation": rel[2] * r}
        hipl, hipr = ([p + .087 * m * q for p, q in zip((hip[0], hip[1] or .10, hip[2]), Fp[0])] for m in (1, -1)); ankr = [-.157, .062, -.02]; kr, br = two(hipr, ankr, [-.1, 1, .6]); pts = {}
        where = list(hip); hip = [hip[0], hip[1] or .10, hip[2]]
        if left == "heel": ankl = [HEELL[0] - .02, .07, HEELL[2] - .05]; kl, bl = two(hipl, ankl, [0, 1, 0]); pts["heel_l"] = list(HEELL)
        elif isinstance(left, dict): kl, ankl = left.pop("knee"), left.pop("ankle"); bl = two(hipl, ankl, [0, 0, 1])[1]; pts |= left
        elif len(left) == 3: kl, bl = two(hipl, left, [0, 1, .2]); ankl = left; pts["ankle_l"] = list(left)
        else: kl, ankl = left; bl = two(hipl, ankl, [0, 0, 1])[1]; pts |= {"kneej_l": list(kl), "ankle_l": list(ankl)}
        for x, h, kn, b, m in (("r", hipr, kr, br, -1), ("l", hipl, kl, bl, 1)): f, ab = limb(Fp, add_(kn, h, -1), m); ang |= {f"thigh_{x}": {"flexion": f, "abduction": ab}, f"shin_{x}": {"flexion": b}}
        ang |= {"foot_r": {"dorsiflexion": degrees(atan2(kr[2] - ankr[2], kr[1] - ankr[1]))}, "foot_l": {"dorsiflexion": 25 if toes else -5}, "toes_l": {"extension": 60 if toes else 0}}
        f, ab = limb(Fc, [0, 1, 0], -1); f = min(f, 172); ang |= {"upper_arm_r": {"flexion": f, "abduction": ab, "rotation": 20}, "forearm_r": {"flexion": 4}, "radius_r": {"supination": -145}, **{j: {"rotation": look * q, "flexion": nod} for j, q in (("neck_01", .2), ("neck_02", .28), ("head", .52))}}
        bone = {"spine_01>neck_01": Fc[1], "upper_arm_l>upper_arm_r": times_(Fc[0], -1), "thigh_l>thigh_r": times_(Fp[0], -1), "upper_arm_r>forearm_r": [0, 1, 0], "forearm_r>hand_r": [0, 1, 0]}; face = {"sole_r": UP, "palm_face": [0, 0, 1]}
        neck = add_(add_(hip, Fp[1], .20), Fc[1], .31); sh = add_(neck, Fc[0], .155)
        if isinstance(hand, str):
            el = ELBOW if hand != "palm" else times_(add_(sh, (.585, .03, -.69)), .5); f, ab = limb(Fc, add_(el, sh, -1), 1); flat = hand == "flat"
            ang |= {"upper_arm_l": {"flexion": turn[2] if turn[2:] else f, "abduction": turn[3] if turn[2:] else ab, "rotation": turn[0]}, "forearm_l": {"flexion": {"flat": 6, "elbow": 60, "palm": 24 if k in BEARS else 15}[hand]}, "radius_l": {"supination": turn[1]}, "hand_l": {"flexion": {"flat": -5, "elbow": -10, "palm": -80}[hand]}}
            pts |= {"flat_palm_l": list(PLACE), **({} if hand == "palm" else {"elbow_l": list(ELBOW)})}; face["palm_face_l"] = [0, -1, 0]; bone["hand_l>middle_01_l"] = AWAY
        else: f, ab = limb(Fc, hand[0], 1); ang |= {"upper_arm_l": {"flexion": f, "abduction": ab}, "forearm_l": {"flexion": 15}, "radius_l": {"supination": -85}}; bone |= {"upper_arm_l>forearm_l": hand[0], "forearm_l>hand_l": hand[1]}
        pose(f"{n}_{k}", None, {**fingers("r", GRIP), **fingers("l", FLAT), **{j: {d: round(v, 2) for d, v in q.items()} for j, q in ang.items()}}, hold={**hold, "flat_palm_l": PIN} if k in BEARS else hold, reach=["upper_arm_l"] if k in BEARS else [])
        G[f"{n}_{k}"] = {"free": {**ARMS, **LEGS3B, "scapula": ["elevation", "protraction"], "root": ["flexion", "side_bend", "rotation"], "spine": ["flexion", "side_bend", "rotation"], **({"toes_l": ["extension"]} if toes else {})}, "within": {"root": 5 if tight else rw, **({"upper_arm_l": 45, "radius_l": 25} if turn[0] != -20 else {}), **({"forearm_l": 5} if k in BEARS else {}), "scapula": 12, "forearm_r": 4, **{f"spine_0{i}": 2 if tight else 6 for i in range(1, 6)}},
            "spread": .03, "bones": 40, "palms": 15, "soles": 40, "limits": 1, **({"floor": .5 if floor is True else floor, "sink": 4 if floor is True else 2} if floor else {}), "spots": {**HIPMID, **HUBS, **ANK, **TWICE}, "faces": {**face, **({"toes_l": UP} if toes else {})}, "bone": {**bone, **more_bone}, **({"com": com, "weigh": 2} if com else {}),
            "margin": 3, "points": {"hipmid": where, "heel_r": [-.16, 0, 0], "ball_r": [-.185, 0, .137], **{q: [-.16, 0, 0] if "heel" in q else [-.185, 0, .137] for q in TWICE}, **pts, **({"kneej_r": [-.165, None, None]} if hand == "palm" and not toes else {}), **more_points}, **more}
    X1 = [1, 0, 0]; BACKWARDS = [0, 0, -1]; REARK = (.10, .050, -.40)
    REAR = lambda **q: {"knee": REARK, "ankle": (.10, .138, -.789), "ball_l": [.10, 0, -.79], "kneej_l": list(REARK), **q}
    FREE = ([.30, -1, .0], [.20, -1, .25]); WIDEOUT = ([.9, -.55, -.1], [.8, -.5, .25])
    LOOK = {"look": -60, "nod": -2}
    up("lie", (0, None, -.44), BACKWARDS, X1, BACKWARDS, X1, "heel", "flat", floor=True, tight=True, hold={"heel_r": fl, "ball_r": fl}, more_points={"back_spot": [None, 0, None]})
    up("roll", (0, .10, -.44), (.12, .06, -1), (1, -.10, .10), (.25, .25, -.93), (.93, -.38, .20), "heel", "elbow", floor=True, look=-25)
    up("elbow", (0, .11, -.44), (.33, .35, -.87), (.9, -.3, .25), (.46, .51, -.72), (.75, -.6, .25), "heel", "elbow", floor=True, **LOOK)
    up("peel", (0, .112, -.44), (.35, .44, -.80), (.89, -.32, .23), (.48, .57, -.64), (.77, -.6, .22), "heel", "palm", more_points={"elbow_l": [.43, .11, -.82]}, turn=(45, -155), **LOOK)
    up("press", (0, .115, -.44), (.38, .55, -.70), (.88, -.35, .20), (.50, .65, -.52), (.78, -.6, .2), "heel", "palm", more_points={"elbow_l": [None, .20, None]}, turn=(25, -130), **LOOK)
    up("hand", (0, .12, -.44), (.40, .80, -.45), (.88, -.42, .10), (.53, .76, -.37), (.8, -.58, .15), "heel", "palm", more_points={"hipmid": [None, .12, None]}, turn=(0, -102), **LOOK)
    up("off", (0, .23, -.42), (.50, .65, -.48), (.80, -.55, .10), (.65, .64, -.43), (.7, -.68, .15), "heel", "palm", more_points={"heel_l": [HEELL[0], .016, HEELL[2]], "hipmid": [None, .23, None]}, turn=(0, -102), **LOOK)
    up("bridge", (0, .35, -.40), (.60, .55, -.48), (.72, -.62, .05), (.74, .52, -.45), (.62, -.76, .15), "heel", "palm", more_points={"heel_l": [HEELL[0], .016, HEELL[2]], "hipmid": [None, .35, None]}, turn=(0, -102), **LOOK)
    up("sweep0", (0, .38, -.405), (.60, .57, -.47), (.73, -.62, .03), (.76, .48, -.45), (.56, -.80, .14), (.42, .18, .16), "palm", soles=100, margin=4, more_points={"hipmid": [None, .38, None], "ball_l": [None, .09, None]}, turn=(2, -88), **LOOK)
    up("sweep_a", (0, .395, -.41), (.61, .565, -.465), (.715, -.64, .015), (.78, .44, -.445), (.52, -.83, .13), ((.26, .47, -.07), (.27, .135, .14)), "palm", soles=100, floor=1, rw=14, palms=40, margin=4, more_points={"ball_l": [None, 0.055, None], "hipmid": [None, .395, None]}, turn=(2, -88), **LOOK)
    up("sweep_b", (0, .402, -.415), (.615, .563, -.463), (.708, -.65, .008), (.79, .42, -.443), (.50, -.84, .125), ((.28, .45, -.075), (.11, .13, .08)), "palm", soles=100, floor=1, rw=14, palms=40, margin=4, more_points={"ball_l": [None, 0.05, None], "hipmid": [None, .402, None]}, turn=(4, -80, -79, 65), **LOOK)
    up("sweep1", (0, .41, -.42), (.62, .56, -.46), (.70, -.66, .0), (.80, .40, -.44), (.48, -.85, .12), ((.30, .40, -.08), (.06, .14, -.24)), "palm", soles=100, floor=1, rw=14, palms=40, margin=4, more_points={"ball_l": [None, 0.06, None], "hipmid": [None, .41, None]}, turn=(5, -80, -79, 64), **LOOK)
    up("sweep_c", (.01, .435, -.44), (.635, .545, -.45), (.675, -.69, .0), (.815, .35, -.435), (.43, -.875, .11), ((.28, .27, -.10), (.08, .15, -.42)), "palm", soles=100, floor=1, rw=14, palms=40, margin=4, more_points={"ball_l": [None, 0.06, None], "hipmid": [None, .435, None]}, turn=(3, -78, -79, 66), **LOOK)
    up("sweep2", (.02, .46, -.46), (.65, .53, -.44), (.65, -.72, .0), (.83, .30, -.43), (.38, -.90, .10), ((.225, .145, -.165), (.10, .18, -.543)), "palm", soles=100, floor=1, rw=14, palms=40, margin=4, more_points={"ball_l": [None, .085, None], "hipmid": [None, .46, None]}, turn=(2, -75, -80, 67), **LOOK)
    up("sweep_d", (.025, .475, -.485), (.675, .49, -.43), (.625, -.75, .0), (.855, .215, -.425), (.34, -.92, .10), ((.155, .10, -.285), (.105, .19, -.67)), "palm", soles=100, floor=1, rw=14, palms=40, margin=4, more_points={"ball_l": [None, .085, None], "hipmid": [None, .475, None]}, turn=(-2, -74, -71, 70), **LOOK)
    up("knee", (.03, .495, -.51), (.70, .45, -.42), (.60, -.78, .0), (.88, .13, -.42), (.30, -.94, .10), REAR(), "palm", toes=True, soles=100, floor=1, rw=15, palms=40, more_points={"hipmid": [None, .49, None]}, turn=(-5, -72, -62, 72), **LOOK)
    up("lift", (.025, .50, -.50), (.60, .62, -.38), (.72, -.68, .0), (.80, .36, -.38), (.42, -.90, .08), REAR(), "palm", toes=True, soles=100, floor=1, rw=15, palms=40, more_points={"hipmid": [None, .49, None], "flat_palm_l": [PLACE[0], .12, PLACE[2]]}, turn=(-10, -72, -40, 75), **LOOK)
    up("rise", (.0, .50, -.44), (.25, .96, -.12), (.96, -.25, .0), (.38, .92, -.14), (.92, -.38, .0), REAR(), WIDEOUT, toes=True, floor=1,  look=-30, nod=-8, more_bone={"hand_l>middle_01_l": [.88, -.4, .45]})
    up("kneel", (-.03, .475, -.40), (0, 1, .02), X1, (0, 1, .02), X1, REAR(), FREE, toes=True, floor=1, look=-10, nod=-14)
    for k, y, z, c, kn, ank in (("u1", .60, -.36, None, (.10, .19, -.50), (.10, .155, -.79)), ("u2", .69, -.29, None, (.10, .28, -.44), (.10, .18, -.785)), ("u3", .78, -.205, [-.06, None], (.10, .38, -.36), (.10, .20, -.775))):
        up(k, (-.05, y, z), (0, 1, .10), X1, (0, 1, .10), X1, {"knee": kn, "ankle": ank, "ball_l": [.10, 0, -.79]}, FREE, toes=True, com=c)
    up("leave", (-.06, .835, -.10), (0, 1, .08), X1, (0, 1, .08), X1, {"knee": (.10, .44, -.20), "ankle": (.10, .24, -.56), "ball_l": [.11, .08, -.55]}, FREE, com=[-.12, .05], more_bone={"foot_l>toes_l": [.146, -.8, 1]})
    up("swing", (-.06, .870, -.01), (0, 1, .04), X1, (0, 1, .04), X1, {"knee": (.08, .50, .15), "ankle": (.10, .20, -.10), "ball_l": [.12, .11, .03]}, FREE, com=[-.13, .06], more_bone={"foot_l>toes_l": [.146, -.5, 1]})
    up("near", (-.045, .883, .01), (0, 1, .02), X1, (0, 1, .02), X1, {"knee": (.08, .47, .06), "ankle": (.085, .09, -.02), "heel_l": [.065, .03, 0], "ball_l": [.085, .025, .137]}, FREE, com=[-.10, .07])
    up("stand", (-.03, .885, .02), (0, 1, .01), X1, (0, 1, .01), X1, {"knee": (.08, .46, .02), "ankle": (.09, .062, -.02), "heel_l": [.06, 0, 0], "ball_l": [.08, 0, .137]}, FREE, com=[-.05, .07], trunk=.3)  # asking for the trunk also makes the solver work on several poses at once
    G[n + "_stand"]["faces"]["sole_l"] = UP
    OUTWARD = [(0, "lie"), (.1, "lie"), (.5, "roll", 1), (1.0, "elbow"), (1.22, "peel", 1), (1.42, "press", 1), (1.8, "hand"), (2.15, "off", 1), (2.6, "bridge"), (2.85, "sweep0", 1), (3.0, "sweep_a", 1), (3.11, "sweep_b", 1), (3.22, "sweep1", 1), (3.33, "sweep_c", 1), (3.45, "sweep2", 1), (3.6, "sweep_d", 1), (3.72, "knee"), (3.78, "free"), (3.97, "lift", 1), (4.25, "rise", 1), (4.7, "kneel"), (5.0, "u1", 1), (5.2, "u2", 1), (5.4, "u3", 1), (5.65, "leave", 1), (5.9, "swing", 1), (6.12, "near", 1), (6.3, "stand")]
    P[n + "_free"] = {**P[n + "_knee"], "hold": PINR, "reach": []}; G[n + "_free"] = {"same": n + "_knee"}
    P[n + "_loose"] = {**P[n + "_off"], "hold": PINR, "reach": []}; G[n + "_loose"] = {"same": n + "_off"}
    P[n + "_go"] = {**P[n + "_lie"], "hold": PINR}; G[n + "_go"] = {"same": n + "_lie"}; OUTWARD[1] = (.1, "go"); END = 2 * 6.3 + .4
    run(n, OUTWARD + [(round(END - t, 2), {"lie": "go", "off": "loose"}.get(k, k), *w) for t, k, *w in OUTWARD[:0:-1]] + [(END, "go")], 2.6, ["kettle_r"], ball="forearm")
