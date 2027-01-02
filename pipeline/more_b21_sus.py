"""Suspension trainer, third part: single-arm chest press, single-arm curl beside the anchor, I raise, high plank, push-up with the feet in the loops, squat row, kneeling triceps extension,
assisted reverse, lateral and crossing lunge, sprinter start, burpee.
The straps do not stretch: every pose keeps hands or feet at one distance from the anchor (see more_b16_sus.py and more_b20_sus.py, whose way of working this follows)."""
from math import acos, atan2, cos, degrees, hypot, radians, sin

from more_b16_sus import HIGH, cross, far, root_of, square, unit

# how much the strap of a pose is asked to be longer (metres), so that the finished movement, which blends the poses, keeps it even
GIVE = {"suspension_assisted_lateral_lunge_near": -0.013, "suspension_assisted_lateral_lunge_land": -0.009, "suspension_assisted_lateral_lunge_q1": -0.007, "suspension_assisted_lateral_lunge_half": -0.018, "suspension_assisted_lateral_lunge_q3": -0.018, "suspension_assisted_lateral_lunge_low": -0.018,
        "suspension_single_arm_biceps_curl_q1": 0.004, "suspension_single_arm_biceps_curl_half": 0.003, "suspension_single_arm_biceps_curl_q3": 0.013, "suspension_single_arm_biceps_curl_top": -0.008,
        "suspension_i_raise_q1": 0.011, "suspension_i_raise_half": -0.001, "suspension_i_raise_q3": 0.003, "suspension_i_raise_top": -0.005,
        "suspension_high_plank_half": 0.004, "suspension_high_plank_q3": 0.006, "suspension_high_plank_top": 0.009,
        "suspension_feet_elevated_push_up_p1": -0.006, "suspension_feet_elevated_push_up_p2": -0.002, "suspension_feet_elevated_push_up_p3": -0.003, "suspension_feet_elevated_push_up_down": -0.003,
        "suspension_squat_row_q1": -0.005, "suspension_squat_row_half": -0.004, "suspension_squat_row_q3": 0.003,
        "suspension_kneeling_triceps_extension_q1": -0.003, "suspension_kneeling_triceps_extension_half": -0.003, "suspension_kneeling_triceps_extension_q3": 0.005, "suspension_kneeling_triceps_extension_low": 0.005}
ALL = []  # what was found for each pose, to read while drafting

def add(L):
    G, M, P, SETUPS, PLACES = (L[k] for k in ("G", "M", "P", "SETUPS", "PLACES"))
    pose, clip, back, NOD, fingers = (L[k] for k in ("pose", "clip", "back", "NOD", "fingers"))
    FLAT, GRIP, ARMS, UP, PALMS, LEGS3B, FEET, fl = (L[k] for k in ("FLAT", "GRIP", "ARMS", "UP", "PALMS", "LEGS3B", "FEET", "fl"))
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}  # the middle of each palm, and a point 0.2 m along the handle towards the little finger
    HIPS = {f"hipj_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))} | {"hipmid": ["pelvis", [0, -.0435, .0419]]}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0, pro=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}, "scapula": {"protraction": pro}}
    PIN = {"pin": True}; DOWN = [0, -1, 0]; IN = [-1, 0, 0]; mix = lambda a, b, u: a + (b - a) * u
    only = lambda d, x: {k: v for k, v in d.items() if all(q[-2:] == f"_{x}" for q in k.split(">"))}
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    flip = lambda v: [-v[0], *v[1:]]
    add3 = lambda a, b, u=1: [p + u * q for p, q in zip(a, b)]
    SEEN = ALL
    FREE_L = {**fingers("r", GRIP), **fingers("l", {**FLAT, **{f"{f}_0{i}": {"flexion": 10} for f in ("index", "middle", "ring", "little") for i in (2, 3)}})}

    def frame(n, x, z, way):
        """Two posts with a beam and an arm; the anchor is at its end. way: the direction [x, z] from the anchor to the posts."""
        box = lambda i, at, size, finish="steel", edge=.005: {"id": i, "kind": "box", "at": [round(v, 4) for v in at], "size": size, "finish": finish, "edge": edge}
        name = f"b16sus_b21_{n}"; top = HIGH + .065; a, b = way; at = lambda d, s, y: [x + a * d + b * s, y, z + b * d + a * s]; size = lambda d, s, y: [d, y, s] if a else [s, y, d]  # d: towards the posts, s: across
        SETUPS[name] = {"props": [*[q for k, s in (("a", -.72), ("b", .72)) for q in (box(f"post_{k}", at(.36, s, (top + .03) / 2), size(.06, .06, top + .03)), box(f"foot_{k}", at(.36, s, .02), size(.60, .07, .04)))], box("beam", at(.36, 0, top), size(.05, 1.44, .06)), box("boom", at(.16, 0, top), size(.40, .05, .05)), box("anchor", [x, HIGH + .015, z], [.05, .06, .07], "rubber", .01)]}
        return name
    def run(n, keys, mid, anchor, setup, **straps):
        pin = {"nopin": True} if straps.pop("nopin", False) else {}
        clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, loop=True, setup=setup, **pin); M[n]["band"] = {"kind": "straps", "anchor": anchor, **straps}
    def there(ks, down, top, up):  # through the poses ks, a stop at the last one until `top`, and back
        last = len(ks) - 1; return [(0, ks[0]), *[(t, k, *([1] if 0 < i < last else [])) for i, (t, k) in enumerate(zip(down, ks))], (top, ks[-1]), *[(t, k, *([1] if i < last else [])) for i, (t, k) in enumerate(zip(up, ks[-2::-1]), 1)]]

    # ---- hands. Places and directions are in the room
    def grips(hand, anchor, palm=None, push=False, fore=None, little=None):
        """Where the handle of the left hand points (to the little finger) and the palm faces, for a handle square to the strap."""
        d = unit([a - b for a, b in zip(anchor, hand)]); f = fore or ([-v for v in d] if push else d)
        w = square(little, d) if little else square(cross(f, square(palm, f)), d); n = square(cross(w, f), w); return w, [.276 * a + .961 * b for a, b in zip(w, n)]
    def handle(h, A, sides="rl", **how):
        """The goals that put the handles in the hands: points, meet, faces. h: the place of the left hand, or {"r": ..., "l": ...} with the real place of each; directions are given for the left hand."""
        pts, meet, faces = {}, {}, {}
        for x in sides:
            q = (h[x] if x == "l" else flip(h[x])) if isinstance(h, dict) else h; a = A if x == "l" else flip(A); w, face = grips(q, a, **how); s = (lambda v: v) if x == "l" else flip
            pts[f"hub_{x}"] = s(list(q)); meet[f"bar_{x}>hub_{x}"] = s([.2 * v for v in w]); faces["palm_face" if x == "r" else "palm_face_l"] = s(list(face))
        return pts, meet, faces
    def elbow(sh, hand, pole):
        """The direction of the upper arm that bends the elbow towards pole."""
        a, b = .275, .325 ; d = [p - q for p, q in zip(hand, sh)]; D = min(far(hand, sh), .5995); e = unit(d); c = (a * a + D * D - b * b) / (2 * a * D); o = square(pole, e); return unit([c * p + (1 - c * c) ** .5 * q for p, q in zip(e, o)])
    def on_rope(sh, A, rope, x, D, high=False):
        """The place of a hand in the plane x at D from the shoulder and at the end of the strap; the lower of the two."""
        Ra = (rope ** 2 - (x - A[0]) ** 2) ** .5; Rs = (D ** 2 - (x - sh[0]) ** 2) ** .5; dy, dz = sh[1] - A[1], sh[2] - A[2]; d = hypot(dy, dz)
        if not abs(Ra - Rs) < d < Ra + Rs: raise SystemExit(f"no hand fits: {sh} rope {rope:.3f} D {D}: between {Ra - Rs:.3f} and {Ra + Rs:.3f}, is {d:.3f}")
        e = (Ra ** 2 - Rs ** 2 + d * d) / (2 * d); h = (Ra ** 2 - e * e) ** .5; uy, uz = dy / d, dz / d; c = [(A[1] + e * uy - s * h * uz, A[2] + e * uz + s * h * uy) for s in (1, -1)]; c.sort(); return [x, *c[1 if high else 0]]

    def bent(sh, A, rope, x, beta):
        """An arm in the plane x whose forearm points beta degrees below the strap at most: the elbow and the hand. The upper arm turns forward from behind the body until that fits."""
        best = None
        for i in range(-45, 125):
            a = radians(i); u = unit([.10 * (1 if x > sh[0] else -1), -cos(a), sin(a)]); E = add3(sh, u, .275); d = far(E, A)
            if not rope - .3249 < d < rope + .3249: continue
            try: H = on_rope(E, A, rope, x, .325)
            except SystemExit: continue
            q, t = unit(add3(H, E, -1)), unit(add3(A, H, -1)); g = degrees(acos(min(1, sum(v * w for v, w in zip(q, t)))))
            if best is None or abs(g - beta) < best[0]: best = (abs(g - beta), i, E, H, g)
        if best is None: raise SystemExit(f"no arm fits: {sh} rope {rope}")
        SEEN.append(("   arm", best[1], round(best[4]))); return best[2], best[3]

    # ---- the straight body as a lever. s: how far up the body from its pivot, q: how far in front of it, lean: degrees, forward is more than 0
    def place(pivot, lean, s, q): a = radians(lean); return pivot[0] + s * cos(a) - q * sin(a), pivot[1] + s * sin(a) + q * cos(a)
    def turned(lean, v): a = radians(lean); return [v[0], v[1] * cos(a) - v[2] * sin(a), v[1] * sin(a) + v[2] * cos(a)]  # a direction given for an upright body
    ANKLE = (.0595, 0)
    def leg(hip, ankle, tip):
        """Flexion of hip and knee that put the ankle there; places are (height, z), tip is the lean of the trunk."""
        a, b = .422, .400; y, z = ankle[0] - hip[0], ankle[1] - hip[1]; d = min(hypot(y, z), .8215)
        return degrees(atan2(z, -y) + acos((a * a + d * d - b * b) / (2 * a * d))) + tip, 180 - degrees(acos((a * a + b * b - d * d) / (2 * a * b)))
    def sling(o): return {f"loop_{x}": [f"foot_{x}", [m * o[0], *o[1:]]] for x, m in (("r", -1), ("l", 1))}
    def hang(A, rope, x, z): return A[1] - (rope ** 2 - (x - A[0]) ** 2 - (z - A[2]) ** 2) ** .5  # the height of a loop at the end of its strap

    # ---- single-arm chest press: the anchor behind, both straps on the one handle in the right hand; the left foot stands in front, the straight line goes from the ball of the right foot to the head
    n = "suspension_single_arm_chest_press"; A = [0, HIGH, .20]; S = frame(n, 0, .20, (0, -1)); rope = None; BEND = 14; b = radians(BEND - 2); off = (.0505 * cos(b) - .101 * sin(b), -.101 * cos(b) - .0505 * sin(b)); TOE = (.016, 0); ZF = None; r = radians(6)
    body = lambda lean, s, q: place(TOE, lean, s + off[0], q + off[1])  # measured from the ankle of the rear foot
    for k, a, hand, el in (("top", arm(86, 6, 0, 6, -150, 0, 0, 8), [.22, 1.27, .612], None), ("q1", arm(66, 20, 10, 32, -150, 0, 0, 3), [.255, 1.235, .52], [.38, -.35, .9]), ("half", arm(42, 36, 20, 60, -150, 0, 0, -2), [.29, 1.20, .41], [.58, -.60, .62]), ("q3", arm(14, 48, 28, 84, -150, 0, 0, -7), [.32, 1.165, .305], [.68, -.72, .16]), ("low", arm(-12, 52, 30, 100, -150, 0, 0, -12), [.335, 1.14, .215], [.66, -.70, -.32])):
        m = f"{n}_{k}"; at = lambda t: [hand[0], *body(t, *hand[1:])]; lean = 19 if rope is None else root_of(lambda t: far(at(t), A) - rope - GIVE.get(m, 0), 5, 75, m); h = at(lean); rope = rope or far(h, A)
        q = unit(el or [.10, -.10, 1]); fore = unit([b_ - c - .275 * v for b_, c, v in zip(hand, (.161, 1.325, 0), q)]); pts, meet, faces = handle(h, A, "r", palm=turned(lean, DOWN), fore=turned(lean, fore)); hip = body(lean, .8215, 0)
        if ZF is None: ZF = hip[1] + (.814 ** 2 - (hip[0] - .0605) ** 2) ** .5
        th, sh = leg(hip, (.0605, ZF), lean); SEEN.append((m, round(lean, 1), [round(v) for v in (th, sh)], [round(v, 3) for v in (*h, *hip, ZF)]))
        pose(m, None, {**FREE_L, "root": {"flexion": lean}, "thigh_r": {"flexion": 0, "abduction": 1, "rotation": 3}, "shin_r": {"flexion": 2}, "foot_r": {"dorsiflexion": BEND}, "toes_r": {"extension": max(0, lean - BEND)}, "thigh_l": {"flexion": th, "abduction": 1, "rotation": 3}, "shin_l": {"flexion": sh}, "foot_l": {"dorsiflexion": sh - th + lean},
                       **one(a, "r"), **one(arm(3, 9, 0, 9, -85), "l")}, hold={"ball_r": fl, "heel_l": fl, "ball_l": fl}, setup=S, reach=[])
        G[m] = {"free": {**one(ARMS, "r"), "root": ["flexion"], "thigh_r": ["abduction", "rotation"], "foot_r": ["dorsiflexion", "inversion"], "toes_r": ["extension"], **one(LEGS3B, "l")}, "within": {"root": 3, "forearm_r": 30, "foot_r": 14, "toes_r": 25, "shin_l": 20}, "spread": .03, "palms": 25, "soles": 50, "bones": 25, "limits": 1, "margin": 4, "spots": {**HUBS, **HIPS}, "meet": meet, "faces": {**faces, "toes_r": UP, "sole_l": UP},
                "points": {**pts, "ball_r": [-.10, .002, TOE[1]], "heel_r": [-.088, None, None], "heel_l": [.09, 0, ZF - .024], "ball_l": [.09 + .137 * sin(r), 0, ZF - .024 + .137 * cos(r)], "hipmid": [0, None, None]},
                "bone": {**({"upper_arm_r>forearm_r": flip(turned(lean, el))} if el else {}), "thigh_l>shin_l": [.02, -cos(radians(th - lean)), sin(radians(th - lean))]}}
    run(n, there(["top", "q1", "half", "q3", "low"], (.3, .8, 1.2, 1.6, 2.1), 2.4, (2.85, 3.2, 3.55, 4.0)), 2.25, A, S, hands="r")

    # ---- single-arm curl: the right side towards the anchor, the straight body leaning away from it; the right arm points at the anchor at shoulder height and only its elbow bends
    n = "suspension_single_arm_biceps_curl"; A = [-1.0, HIGH, .02]; S = frame(n, -1.0, .02, (-1, 0)); rope = None; RAISE = 12; FX = .055
    for k, bend in (("low", 4), ("q1", 34), ("half", 64), ("q3", 94), ("top", 122)):
        m = f"{n}_{k}"; w = radians(RAISE); f = radians(RAISE + bend); hand = [.165 + .275 * cos(w) + .325 * cos(f), 1.325 + .275 * sin(w) + .325 * sin(f)]
        tilted = lambda t, X, s: [-X * cos(radians(t)) + s * sin(radians(t)), .0595 + s * cos(radians(t)) + X * sin(radians(t)), .02]  # X: to the right, s: up the body
        d3 = lambda t, X, s: [-X * cos(radians(t)) + s * sin(radians(t)), s * cos(radians(t)) + X * sin(radians(t)), 0]
        t = 21 if rope is None else root_of(lambda t: far(tilted(t, *hand), A) - rope - GIVE.get(m, 0), -5, 40, m); h = tilted(t, *hand); rope = rope or far(h, A); pts, meet, faces = handle({"r": h}, A, "r", little=[0, 0, 1], fore=flip(d3(t, cos(f), sin(f)))); hip = tilted(t, 0, .8215)
        SEEN.append((m, round(t, 1), [round(v, 3) for v in h]))
        pose(m, None, {**FREE_L, "root": {"side_bend": t}, "thigh_r": {"flexion": 1, "abduction": -3}, "thigh_l": {"flexion": 8, "abduction": -3}, "shin_r": {"flexion": 2}, "shin_l": {"flexion": 14}, "foot_r": {"inversion": -t + 3}, "foot_l": {"dorsiflexion": 6, "inversion": t}, **one(arm(0, 90 + RAISE, 90, bend, -5), "r"), **one(arm(2, 10 + t * .6, 0, 8, -85), "l")}, hold=FEET, setup=S, reach=[])
        G[m] = {"free": {**one(ARMS, "r"), **LEGS3B, "shin": ["flexion"], "root": ["side_bend", "flexion"]}, "within": {"root": 4, "shin_r": 4, "shin_l": 20, "forearm_r": 25}, "spread": .03, "palms": 25, "soles": 50, "bones": 50, "limits": 1, "margin": 2, "spots": {**HUBS, **HIPS}, "meet": meet, "faces": {**faces, "sole_r": UP, "sole_l": UP},
                "points": {**pts, **side("heel", FX, 0, -.024), **side("ball", FX + .012, 0, .112), "hipmid": [hip[0], None, 0]}, "bone": {"upper_arm_r>forearm_r": d3(t, cos(w), sin(w)), "spine_01>neck_01": [sin(radians(t)), cos(radians(t)), 0]}}
    run(n, there(["low", "q1", "half", "q3", "top"], (.3, .75, 1.1, 1.45, 1.85), 2.2, (2.7, 3.15, 3.6, 4.1)), 2.0, A, S, hands="r")

    # ---- I raise: facing the anchor and leaning back; the straight arms go from in front of the chest up beside the ears, the palms down and then forward
    n = "suspension_i_raise"; A = [0, HIGH, 1.0]; S = frame(n, 0, 1.0, (0, 1)); rope = None; r = radians(4)
    for k, up, x, sup, pro in (("low", 3, 0, -150, 8), ("q1", 28, .01, -150, 5), ("half", 50, .02, -150, 3), ("q3", 68, .03, -150, 1), ("top", 83, .04, -150, 0)):
        m = f"{n}_{k}"; d = unit([x, sin(radians(up)), cos(radians(up))]); hand = [.165 + .60 * d[0], 1.325 + .60 * d[1] + .03 * (up / 90), .01 + .60 * d[2] + (.025 if k == "low" else 0)]
        at = lambda t: [hand[0], *place(ANKLE, t, *hand[1:])]; lean = -22 if rope is None else root_of(lambda t: far(at(t), A) - rope - GIVE.get(m, 0), -60, 40, m); h = at(lean); rope = rope or far(h, A)
        pts, meet, faces = handle(h, A, palm=turned(lean, [0, -cos(radians(up)), sin(radians(up))]), fore=turned(lean, d)); SEEN.append((m, round(lean, 1), [round(v, 3) for v in h]))
        pose(m, "bar_grip", {"root": {"flexion": lean}, "thigh": {"flexion": 0, "abduction": 1, "rotation": 3}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": lean + 2}, **arm(90 + up, 2, 0, 4, sup, 0, 0, pro), "scapula": {"protraction": pro, "upward": up / 6}}, hold=FEET, setup=S, reach=[])
        G[m] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["abduction", "rotation"], "foot": ["dorsiflexion", "inversion"]}, "within": {"root": 3, "forearm": 6}, "spread": .03, "palms": 25, "soles": 50, "bones": 40, "limits": 1, "margin": 4, "even": True, "spots": HUBS, "meet": meet, "faces": {**faces, "sole_r": UP, "sole_l": UP}, "bone": two("upper_arm", "forearm", turned(lean, d)),
                "points": {**pts, **side("heel", .09, 0, -.024), **side("ball", .09 + .137 * sin(r), 0, -.024 + .137 * cos(r))}}
    run(n, there(["low", "q1", "half", "q3", "top"], (.3, .75, 1.15, 1.55, 2.0), 2.4, (2.95, 3.45, 3.95, 4.5)), 2.2, A, S)

    # ---- squat row: facing the anchor; from a squat with long arms the legs push up while the elbows go back, to standing with a small lean back and the hands beside the ribs
    n = "suspension_squat_row"; A = [0, HIGH, 1.50]; S = frame(n, 0, 1.50, (0, 1)); rope = None; W, r = .15, radians(14); X = .19
    HIP0 = (.44, -.54); TIP0 = 4; AN = (.0605, .0); r0 = hypot(HIP0[0] - AN[0], HIP0[1]); END = (1.19, .235); SH = (.5035, 0)
    def squat(u, phi):
        d = mix(r0, .8205, u); hip = AN[0] + d * cos(radians(phi)), AN[1] - d * sin(radians(phi)); tip = mix(TIP0, -phi, u); sh = place(hip, tip, .5035, 0); return hip, tip, sh
    for k, u, v in (("low", 0, 0), ("q1", .26, .18), ("half", .52, .46), ("q3", .78, .76), ("top", 1, 1)):
        m = f"{n}_{k}"
        def hand(phi):
            hip, tip, sh = squat(u, phi)
            if rope is None: d = unit([A[1] - sh[0], A[2] - sh[1]]); return [X, sh[0] + .615 * d[0], sh[1] + .615 * d[1]]
            a, b = START; s, q = mix(a, END[0] - 1.325, v), mix(b, END[1], v); return [mix(X, .215, v), *place(sh, tip, s, q)]
        phi = degrees(atan2(-HIP0[1], HIP0[0] - AN[0])) if rope is None else root_of(lambda p: far(hand(p), A) - rope - GIVE.get(m, 0), 60, -10, m)
        hip, tip, sh = squat(u, phi); h = hand(phi)
        if rope is None: rope = far(h, A); w = radians(-tip); dy, dz = h[1] - sh[0], h[2] - sh[1]; START = (dy * cos(w) - dz * sin(w), dy * sin(w) + dz * cos(w))
        th, kn = leg(hip, AN, tip); pts, meet, faces = handle(h, A, palm=IN); ua = elbow([.165, *sh], h, turned(tip, [.35, -1, -.5])); q = radians(th - tip); SEEN.append((m, [round(x) for x in (phi, tip, th, kn)], [round(x, 3) for x in (*h, *hip, *sh)]))
        up = degrees(atan2(ua[2], -ua[1])) + tip; bend = 180 - degrees(acos(max(-1, (.275 ** 2 + .325 ** 2 - min(far(h, [.165, *sh]), .5995) ** 2) / (2 * .275 * .325))))
        pose(m, "bar_grip", {"root": {"flexion": tip}, "thigh": {"flexion": th, "abduction": 3 + 4 * (1 - u), "rotation": 8}, "shin": {"flexion": kn, "rotation": -6 * (1 - u)}, "foot": {"dorsiflexion": kn - th + tip}, **arm(up, 8, 0, bend, -85, 0, 0, mix(10, -13, v))}, hold=FEET, setup=S, reach=[])
        G[m] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 4, "shin": 25, "forearm": 30}, "spread": .03, "bones": 25, "palms": 20, "soles": 50, "limits": 1, "margin": 3, "even": True, "spots": {**HUBS, **HIPS}, "faces": {"sole_r": UP, "sole_l": UP, **faces}, "meet": meet,
                "bone": {**(two("upper_arm", "forearm", ua) if v else {}), **two("thigh", "shin", [.04 + .09 * sin(q), -cos(q), sin(q)])}, "points": {**side("heel", W, 0, -.024), **side("ball", W + .137 * sin(r), 0, -.024 + .137 * cos(r)), **pts, **side("hipj", None, *hip)}}
    run(n, there(["low", "q1", "half", "q3", "top"], (.35, .8, 1.15, 1.5, 1.95), 2.35, (2.85, 3.25, 3.65, 4.2)), 2.15, A, S)

    # ---- kneeling triceps extension: on both knees with the back to the anchor; the straight body tips forward from the knees, the upper arms stay level, only the elbows bend
    n = "suspension_kneeling_triceps_extension"; A = [0, HIGH, -.10]; S = frame(n, 0, -.10, (0, -1)); rope = None; KNEE = (.047, 0); X = .168
    for k, bend in (("top", 5), ("q1", 31), ("half", 57), ("q3", 81), ("low", 104)):
        m = f"{n}_{k}"; f = [0, sin(radians(bend)), cos(radians(bend))]
        def at(t): s = place(KNEE, t, .926, -.003); return [X, s[0] + .01 + .325 * f[1], s[1] + .285 + .325 * f[2]]
        lean = 9 if rope is None else root_of(lambda t: far(at(t), A) - rope - GIVE.get(m, 0), 0, 75, m); h = at(lean); rope = rope or far(h, A); pts, meet, faces = handle(h, A, palm=[0, -f[2], f[1]], fore=f)
        SEEN.append((m, round(lean, 1), [round(v, 3) for v in h]))
        pose(m, "bar_grip", {"root": {"flexion": lean}, **NOD(-1), "thigh": {"flexion": 1, "abduction": 1}, "shin": {"flexion": 90 - lean}, "foot": {"dorsiflexion": -57}, "toes": {"extension": -34}, **arm(90 + lean, 2, 0, bend, -150, 0, 0, 6)}, hold={"knee": fl, "toes": fl}, setup=S, reach=[])
        G[m] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion"], "scapula": ["protraction", "upward"]}, "within": {"root": 3, "thigh": 8, "foot": 8, "forearm": 12, "hand": 25, "scapula": 15}, "spread": .03, "bones": 50, "palms": 25, "limits": 1, "margin": 4, "even": True, "spots": {**HUBS, **HIPS}, "faces": faces, "meet": meet, "bone": two("upper_arm", "forearm", [.0, .02, 1]),
                "points": {**side("knee", .10, 0, 0), **side("instep", .10, .020, None), **pts, **side("hipj", None, *place(KNEE, lean, .422, 0))}}
    run(n, there(["top", "q1", "half", "q3", "low"], (.3, .85, 1.3, 1.75, 2.3), 2.65, (3.15, 3.55, 3.95, 4.5)), 2.5, A, S)

    # ---- on the hands with the feet in the loops: high plank and push-up
    TALL = .588; ahead = two("hand", "middle_01", [sin(radians(4)), .06, cos(radians(4))]); O = [.004, -.004, .046]
    def planted(m, S, A, ROPE, s, hip, lz, bend=None, x=.215, hold=None, knee=None):
        """Both hands on the floor and both feet in the loops. s, hip: height and z of shoulder and hip; lz: z of the loops; bend: drafted arm when the elbows are not straight."""
        tip = degrees(atan2(s[1] - hip[1], s[0] - hip[0])); reach = degrees(atan2(0 - s[1], s[0])) + tip; ly = hang(A, ROPE + GIVE.get(m, 0), .08, lz); th, sh = leg(hip, (ly + .045, lz + .01), tip)
        pose(m, None, {**FLAT, "root": {"flexion": tip}, **NOD(-2), "thigh": {"flexion": th, "abduction": -1}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": -12}, **(bend or arm(reach, 0, -30, 3, -140, 0, -88))}, hold=hold or {"flat_palm": PIN}, setup=S, reach=[])
        SEEN.append((m, [round(v) for v in (tip, reach, th, sh)], [round(v, 3) for v in (ly, lz)]))
        G[m] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion"]}, "within": {"root": 12, "foot": 18, "forearm": 30 if bend else 4, **({"shin": 3} if sh < 8 else {})}, "spread": .04, "bones": 40, "palms": 45 if bend else 25, "limits": 2.5 if bend else 1.5, "margin": 9 if bend else 3, "even": True, "floor": .5, "sink": 4, "spots": {**HIPS, **sling(O)},
                "faces": PALMS, "bone": {**ahead, **({} if bend else two("upper_arm", "hand", [.10, -s[0], -s[1]]))}, "points": {**side("flat_palm", x, .009 if bend else .006, 0), **side("hipj", None, *hip), **side("loop", .08, ly, lz), **(side("knee", None, knee, None) if knee is not None else {})}}
    def begin(n, hold=None): P[n + "_go"] = {**P[n + "_low"], "hold": {"flat_palm": PIN}}; G[n + "_go"] = {"same": n + "_low"}
    back_of = lambda s, y: s[1] - (.5035 ** 2 - (s[0] - y) ** 2) ** .5  # z of the hip at height y
    def straight(A, ROPE, s, z0=-1.3):  # the loops and the hip when the body is straight
        z = z0
        for _ in range(30): y = hang(A, ROPE, .08, z) + .045; z = s[1] - (1.325 ** 2 - (s[0] - y) ** 2) ** .5 - .01
        a = (hang(A, ROPE, .08, z) + .045, z + .01); return z, (mix(s[0], a[0], .38), mix(s[1], a[1], .38))

    n = "suspension_high_plank"; A = [0, HIGH, -1.15]; S = frame(n, 0, -1.15, (0, -1)); ROPE = hypot(.08, HIGH - .30, .15); s = (TALL, 0); ZE, HE = straight(A, ROPE, s)
    def kneel(y):  # the loops when the knees are on the floor and the hips at height y
        hz = back_of(s, y); k = .050, hz - (.422 ** 2 - (y - .050) ** 2) ** .5; z = root_of(lambda z: hypot(hang(A, ROPE, .08, z) + .045 - k[0], z + .01 - k[1]) - .400, k[1] - .1, k[1] - .42, "the knees"); return z, (y, hz)
    Z0_, H0_ = kneel(.425)
    for k, u in (("low", 0), ("q1", .25), ("half", .5), ("q3", .78), ("top", 1)):
        y = mix(H0_[0], HE[0], u); planted(f"{n}_{k}", S, A, ROPE, s, (y, back_of(s, y)), mix(Z0_, ZE, u), hold={"flat_palm": fl, "knee": fl} if k == "low" else None, knee=0 if k == "low" else None)
    begin(n); run(n, [(0, "low"), (.4, "go"), (.75, "q1", 1), (1.05, "half", 1), (1.35, "q3", 1), (1.8, "top"), (5.3, "top"), (5.75, "q3", 1), (6.05, "half", 1), (6.35, "q1", 1), (6.7, "go")], 3.5, A, S, feet="rl", sling=O, nopin=True)

    n = "suspension_feet_elevated_push_up"; A = [0, HIGH, -1.25]; S = frame(n, 0, -1.25, (0, -1)); ROPE = hypot(.08, HIGH - .30)
    for k, u, b in (("low", 0, None), ("p1", .28, arm(56, 12, -25, 32, -130, 0, -88)), ("p2", .56, arm(36, 20, -24, 60, -120, 0, -88)), ("p3", .8, arm(16, 26, -22, 82, -110, 0, -88)), ("down", 1, arm(-2, 32, -20, 102, -105, 0, -86))):
        s = mix(TALL, .19, u), .13 * u ** .8; z, hip = straight(A, ROPE, s); planted(f"{n}_{k}", S, A, ROPE, s, hip, z, bend=b, x=.25, hold={"flat_palm": fl} if k == "low" else None)
        if b: G[f"{n}_{k}"]["bone"] |= two("upper_arm", "forearm", [mix(.12, .46, u), mix(-1, .15, u), -1.0 * u ** .7])
    begin(n); run(n, [(0, "low"), *there(["go", "p1", "p2", "p3", "down"], (.3, .75, 1.1, 1.45, 1.95), 2.2, (2.65, 3.0, 3.35, 3.9))[1:]], 2.05, A, S, feet="rl", sling=O)

    # ---- steps with the handles as a help: the legs are those of the same exercise without straps, the hands stay at the end of the straps
    FOLD = {"upper_arm", "forearm", "radius", "hand", "scapula", *(f"{f}_0{i}" for f in ("index", "middle", "ring", "little", "thumb") for i in (1, 2, 3))}; bare = lambda j: j[:-2] if j[-2:] in ("_r", "_l") else j
    def helped(m, S, A, rope, sh, D, tip, down=False, apart=.185):
        """Puts the handles in the hands of pose m. sh: where the shoulders are, [right, left]; D: how many degrees the forearm may lie below the strap, None for a long arm; tip: the lean of the trunk."""
        mid = (sh[0][0] + sh[1][0]) / 2; L_ = rope + GIVE.get(m, 0); hands, draft, bones = {}, {}, {}
        for x, q in zip("rl", sh):
            s_ = flip if x == "r" else (lambda v: list(v)); at = mid + (-apart if x == "r" else apart)
            if D is None: hands[x] = on_rope(q, A, L_, at, .588); ua = elbow(s_(q), s_(hands[x]), (.30, -1, -.25))
            else: E, hands[x] = bent(q, A, L_, at, D); ua = s_(unit(add3(E, q, -1)))
            bend = 180 - degrees(acos(max(-1, (.275 ** 2 + .325 ** 2 - min(far(hands[x], q), .5995) ** 2) / (2 * .275 * .325))))
            draft |= one(arm(degrees(atan2(ua[2], -ua[1])) + tip, 8, 0, bend, -150 if down else -85, 0, 0, 12 if D is None else 0), x); bones[f"upper_arm_{x}>forearm_{x}"] = s_(ua)
        pts, meet, faces = {}, {}, {}
        for x in "rl":  # palms to the floor: the hand in line with the forearm; palms in: the hand in line with the strap
            how = {"palm": IN}
            if down: q = add3(hands[x], add3(sh["rl".index(x)], bones[f"upper_arm_{x}>forearm_{x}"], .275), -1); q = unit(flip(q) if x == "r" else q); how = {"palm": DOWN, "fore": q}
            for a, b in zip((pts, meet, faces), handle(hands, A, x, **how)): a |= b
        SEEN.append((m, {x: [round(v, 3) for v in q] for x, q in hands.items()})); P[m] = {**P[m], "base": "bar_grip", "setup": S, "angles": {**{j: v for j, v in P[m]["angles"].items() if bare(j) not in FOLD}, **draft}}; g = G[m]
        g["bone"] = {**{k: v for k, v in g["bone"].items() if bare(k.split(">")[0]) not in FOLD}, **(bones if D is not None else {})}; g["faces"] = {**{k: v for k, v in g["faces"].items() if k[:4] != "palm"}, **faces}; g["points"] = {**g["points"], **pts}; g["meet"] = meet
        g["spots"] = {**g.get("spots", {}), **HUBS}; g["within"] = {**g["within"], "forearm": 35, "scapula": 14}; g["free"] = {**g["free"], "scapula": ["protraction"]}; g["palms"] = 20
    def borrow(new, old, root=None, lean=None, points={}, **more):  # a pose of another exercise, with its own trunk or places
        from copy import deepcopy
        P[new] = deepcopy(P[old]); G[new] = deepcopy(G[old]); P[new].pop("reach", None); P[new]["reach"] = []
        if root is not None: P[new]["angles"]["root"] = {"flexion": root}
        if lean is not None: G[new]["bone"]["spine_01>neck_01"] = [0, 1, lean]
        G[new]["points"] |= points; G[new] |= more
    def out_back(n, out, low, A, S):  # the way back is the way out in reverse; a foot is let go one key before it moves
        end = out[-1][0]; rest = low - end; swap = {"stand": "go", "land": "push"}
        run(n, [*out, *[(round(2 * end + 2 * rest - t, 2), swap.get(p, p), *w) for t, p, *w in out[::-1]]], low, A, S, nopin=True)

    # ---- reverse lunge: the arms bent at the start, long at the bottom
    n = "suspension_assisted_reverse_lunge"; A = [0, HIGH, 1.20]; S = frame(n, 0, 1.20, (0, 1)); O_ = (-.088, 0, .024); old = "reverse_lunge"; rope = 1.373
    for k, sh, D, tip in (("stand", ((-.074, 1.385, .042), (.248, 1.385, .042)), 48, 1), ("shift", ((-.179, 1.378, .042), (.143, 1.378, .042)), 48, 1), ("peel", ((-.180, 1.379, .033), (.142, 1.379, .033)), 48, 2), ("pass", ((-.186, 1.375, .053), (.136, 1.375, .053)), 48, 5), ("reach", ((-.133, 1.302, -.073), (.189, 1.302, -.073)), 40, 8), ("near", ((-.075, 1.236, -.246), (.247, 1.236, -.246)), 32, 8),
                          ("land", ((-.075, 1.241, -.246), (.247, 1.241, -.246)), 32, 6), ("q1", ((-.081, 1.213, -.307), (.241, 1.213, -.307)), 24, 5), ("half", ((-.084, 1.131, -.367), (.238, 1.131, -.367)), 14, 5), ("q3", ((-.086, 1.044, -.388), (.236, 1.044, -.388)), 7, 5), ("low", ((-.076, 1.063, -.384), (.246, 1.063, -.384)), None, 4)):
        borrow(f"{n}_{k}", f"{old}_{k}"); helped(f"{n}_{k}", S, A, rope, [add3(q, O_) for q in sh], D, tip, down=True)
    for a, b in (("go", "stand"), ("push", "land")): P[f"{n}_{a}"] = {**P[f"{n}_{b}"], "hold": P[f"{old}_{a}"]["hold"]}; G[f"{n}_{a}"] = {"same": f"{n}_{b}"}
    out_back(n, [(0, "stand"), (.3, "go"), (.8, "shift"), (1.05, "peel", 1), (1.35, "pass", 1), (1.65, "reach", 1), (1.92, "near", 1), (2.07, "land"), (2.32, "q1", 1), (2.57, "half", 1), (2.82, "q3", 1), (3.12, "low")], 3.37, A, S)

    # ---- lateral lunge: the straps carry a part of the weight, so the hips go further back and the trunk stays more upright than without them
    n = "suspension_assisted_lateral_lunge"; A = [-.28, HIGH, 1.30]; S = frame(n, -.28, 1.30, (0, 1)); O_ = (.088, 0, .024); old = "dumbbell_lateral_lunge"; rope = 1.34; T = lambda d: sin(radians(d)) / cos(radians(d))
    X = .66; HIP = {"stand": (-.087, .882, .054), "shift": (.018, .875, .055), "off": (.0145, .876, .040), "lift": (.014, .877, .025), "reach": (-.0365, .881, .033), "near": (-.356, .828, -.0265), "land": (-.368, .820, -.0295)}  # the middle between the hips, from the ankle of the left foot
    for k, D, tip, hips in (("stand", 36, 1, None), ("shift", 36, 1, None), ("off", 36, 1, None), ("lift", 36, 2, None), ("reach", 36, 4, None), ("near", 30, 6, None), ("land", 30, 8, None), ("q1", 24, 13, (-.37, .775, -.10)), ("half", 14, 19, (-.42, .715, -.205)), ("q3", 8, 22, (-.444, .678, -.265)), ("low", None, 25, (-.455, .655, -.31))):
        m = f"{n}_{k}"; hips = hips or add3(HIP[k], O_); borrow(m, f"{old}_{dict(q3='low').get(k, k)}", tip, T(tip), {"hipmid": list(hips)}, soles=250); G[m].pop("com", None); g = G[m]["points"]; G[m]["spots"]["hipmid"] = HIPS["hipmid"]; P[m]["angles"]["shin_l"] = {"flexion": 3}; G[m]["within"]["shin_l"] = 4
        if k not in ("stand", "shift", "off", "lift", "reach"): g["heel_r"][0] += .70 - X; g["ball_r"][0] += .70 - X
        if k in ("near", "land"):  # a little higher: the left foot turns later than the hips move, which lowers this side
            for v in ("heel_r", "ball_r"): g[v][1] = None if g[v][1] is None else g[v][1] + .019
        if k in ("q1", "half", "q3", "low"): g["knee_r"] = [-X + {"q1": .10, "half": .07, "q3": .06, "low": .05}[k], None, None]
        y, z = place(hips[1:], tip, .5035, 0); helped(m, S, A, rope, [[hips[0] + x, y, z] for x in (-.161, .161)], D, tip, down=True)
    for a, b in (("go", "stand"), ("push", "land")): P[f"{n}_{a}"] = {**P[f"{n}_{b}"], "hold": P[f"{old}_{a}"]["hold"]}; G[f"{n}_{a}"] = {"same": f"{n}_{b}"}
    out_back(n, [(0, "stand"), (.3, "go"), (.8, "shift"), (.97, "off", 1), (1.15, "lift"), (1.48, "reach", 1), (1.73, "near", 1), (1.87, "land"), (2.17, "q1", 1), (2.45, "half", 1), (2.68, "q3", 1), (3.0, "low")], 3.25, A, S)

    # ---- crossing balance lunge: all the time on the right foot; the left knee starts in front at hip height, the left leg ends behind and across, off the floor
    n = "suspension_crossing_balance_lunge"; FX = -.05; A = [FX, HIGH, 1.20]; S = frame(n, FX, 1.20, (0, 1)); rope = 1.26; r = radians(4); ON = {"heel_r": fl, "ball_r": fl, "over_foot_r": PIN}; BONES = {f"{k}_{x}": [f"{j}_{x}", [0, 0, 0]] for k, j in (("kn", "shin"), ("an", "foot")) for x in "rl"}
    for k, tip, mid, kl, al, ft, D in (("up", 0, (-.020, .8795, .005), (.055, .885, .42), (.055, .49, .40), 0, 42), ("q1", 3, (-.020, .855, -.04), (.075, .60, .28), (.075, .27, .06), -10, 38), ("half", 7, (-.022, .79, -.12), (.085, .385, -.10), (.075, .245, -.47), -25, 28), ("q3", 11, (-.026, .685, -.225), (.035, .275, -.33), (-.06, .225, -.71), -30, 15), ("low", 14, (-.030, .575, -.31), (-.05, .20, -.475), (-.235, .185, -.83), -30, None)):
        m = f"{n}_{k}"; M_ = [FX + mid[0], *mid[1:]]; hl, hr = add3(M_, [.0873, 0, 0]), add3(M_, [-.0873, 0, 0]); up = lambda a, b: degrees(atan2(b[2] - a[2], a[1] - b[1])); th, sh = leg(M_[1:], (.0605, 0), tip); tl = up(hl, kl) + tip; d1, d2 = unit(add3(kl, hl, -1)), unit(add3(al, kl, -1)); sl = degrees(acos(min(1, max(-1, sum(p * q for p, q in zip(d1, d2))))))
        pose(m, None, {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh_r": {"flexion": th, "abduction": -4, "rotation": 3}, "shin_r": {"flexion": sh}, "foot_r": {"dorsiflexion": sh - th + tip}, "thigh_l": {"flexion": tl, "abduction": degrees(atan2(kl[0] - hl[0], .42)), "rotation": 0}, "shin_l": {"flexion": sl}, "foot_l": {"dorsiflexion": ft}}, hold=ON, setup=S, reach=[])
        G[m] = {"free": {**ARMS, **LEGS3B, "shin_r": ["flexion"], "root": ["flexion", "side_bend"]}, "within": {"root": 4, "foot_l": 4, "shin": 25, "thigh": 35}, "spread": .03, "bones": 40, "soles": 60, "limits": .7, "margin": 3, "spots": {**HIPS, **BONES}, "faces": {"sole_r": UP}, "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))]},
                "points": {"heel_r": [FX, 0, -.024], "ball_r": [FX - .137 * sin(r), 0, -.024 + .137 * cos(r)], "hipmid": M_, "kn_r": [FX - .012, None, None], "kn_l": [kl[0] + FX, *kl[1:]] if k == "up" else list(kl), "an_l": [al[0] + FX, *al[1:]] if k == "up" else list(al)}}
        y, z = place(M_[1:], tip, .5035, 0); helped(m, S, A, rope, [[M_[0] + x, y, z] for x in (-.161, .161)], D, tip, down=True)
    run(n, there(["up", "q1", "half", "q3", "low"], (.4, .85, 1.25, 1.65, 2.2), 2.6, (3.15, 3.55, 3.95, 4.5)), 2.4, A, S, nopin=True)

    # ---- sprinter start: the straps run back under the arms; on the ball of the right foot the whole time, the left foot steps back, then its knee drives forward and up
    n = "suspension_sprinter_start"; ZA = .07; A = [0, HIGH, ZA]; S = frame(n, 0, ZA, (0, -1)); rope = None; TOE = (.016, 0); LEAN = 45; X = .25; HS, HQ = 1.08 - .8215, .19; FX = .09
    heel_up = lambda p: (TOE[0] + .0505 * cos(radians(p)) + .101 * sin(radians(p)), TOE[1] - .101 * cos(radians(p)) + .0505 * sin(radians(p)))  # the ankle with the heel raised by p degrees
    P0 = 24; a0 = heel_up(P0); H0 = (a0[0] + .8212 * cos(radians(LEAN)), a0[1] + .8212 * sin(radians(LEAN)))
    LOW = .565
    def lunge(v):
        y, tip = mix(H0[0], LOW, v), mix(LEAN, 55, v); hand = lambda z: [X, *place((y, z), tip, HS, HQ)]
        z = H0[1] if rope is None else root_of(lambda z: far(hand(z), A) - rope, H0[1] + .05, H0[1] - 1.2, n) if v else H0[1]; return (y, z), tip, hand(z)
    _, _, h = lunge(0); rope = far(h, A); BL = lunge(1)[0][1] - .38  # where the ball of the left foot lands
    BOTHB, RB, ON2 = {"ball_r": fl, "ball_l": fl}, {"ball_r": PIN}, {"ball_r": PIN, "ball_l": PIN}
    for k, v, hold, left in (("plank", 0, BOTHB, None), ("a", .30, RB, (.21, -.27, 22)), ("b", .72, RB, (.23, -.52, 22)), ("down", .95, RB, "above"), ("load", 1, ON2, "floor"), ("c", .66, RB, (.25, -.33, -10)), ("d", .24, RB, (.37, .02, -5)), ("drive", 0, RB, "knee"), ("e", 0, RB, (.32, .06, 18)), ("near", 0, RB, "beside")):
        m = f"{n}_{k}"; hip, tip, h = lunge(v); p = mix(P0, 10, v)
        for _ in range(12): ank = heel_up(p); th, sh = leg(hip, ank, tip); p = max(mix(P0, 10, v), p + .6 * (sh - th + tip - p - 34))
        pts, meet, faces = handle(h, A, palm=turned(tip, DOWN), fore=turned(tip, [-.10, 0, 1])); shd = [.165, *place(hip, tip, .5035, 0)]; ua = elbow(shd, h, turned(tip, [1, .1, -.9])); ux, uy, uz = turned(-tip, ua)
        if left is None: tl, sl, fl_, tt = th, sh, sh - th + tip - p, p
        elif left == "floor": tl, sl, fl_, tt = -8 + tip, 88, 22, 65
        elif left in ("above", "beside"): tt = 62 if left == "above" else p; q = heel_up(tt); UPB = .085 if left == "above" else .06; left = (q[0] + UPB, q[1] + (BL if left == "above" else 0)); tl, sl = leg(hip, left, tip); fl_ = sl - tl + tip - tt
        elif left == "knee": tl, sl, fl_, tt = 112, 100, 0, 0
        else: tl, sl = leg(hip, left[:2], tip); fl_, tt = left[2], 58
        SEEN.append((m, [round(x) for x in (tip, th, sh, tl, sl)], [round(x, 3) for x in (*hip, *h)]))
        bend = 180 - degrees(acos((.275 ** 2 + .325 ** 2 - far(h, shd) ** 2) / (2 * .275 * .325)))
        pose(m, "bar_grip", {"root": {"flexion": tip}, **NOD(-4), "thigh_r": {"flexion": th, "abduction": 1, "rotation": 3}, "shin_r": {"flexion": sh}, "foot_r": {"dorsiflexion": sh - th + tip - p}, "toes_r": {"extension": p}, "thigh_l": {"flexion": tl, "abduction": 1, "rotation": 3}, "shin_l": {"flexion": sl}, "foot_l": {"dorsiflexion": fl_}, "toes_l": {"extension": tt},
                             **arm(degrees(atan2(uz, -uy)) if uz < 0 else 0, degrees(atan2(ux, -uy)), 20, bend, -150, 0, 0, -6)}, hold=hold, setup=S, reach=[])
        G[m] = {"free": {**ARMS, **LEGS3B, "toes": ["extension"], "root": ["flexion"]}, "within": {"root": 3, "shin_r": 6 if not v else 20, "foot": 18, "toes": 28, "forearm": 30, **({"thigh_l": 6, "shin_l": 6, "foot_l": 3, "toes_l": 2} if left == "knee" else {})}, "spread": .03, "bones": 25, "palms": 20, "soles": 40, "limits": 1, "margin": 3, "even": left is None, "spots": {**HUBS, **HIPS, **BONES}, "meet": meet, "faces": {**faces, "toes_r": UP, **({"toes_l": UP} if left in (None, "floor") or k == "near" else {})},
                "bone": {**two("upper_arm", "forearm", ua), "thigh_r>shin_r": [-.02, -cos(radians(th - tip)), sin(radians(th - tip))]}, "points": {**pts, "ball_r": [-FX - .012, .002, TOE[1]], "heel_r": [-FX, None, None], "hipj_r": [None, *hip], "hipmid": [0, *hip], **({"ball_l": [FX + .012, .002, TOE[1]], "heel_l": [FX, None, None]} if left is None else {"ball_l": [FX + .012, .002, BL], "kn_l": [FX, .155, None], "heel_l": [FX, None, None]} if left == "floor" else {} if left == "knee" else {"ball_l": [FX + .012, .062, TOE[1]], "heel_l": [FX, None, None]} if k == "near" else {"an_l": [FX, *left[:2]]})}}
    for a, b, h in (("go", "plank", RB), ("push", "load", RB), ("end", "plank", ON2)): P[f"{n}_{a}"] = {**P[f"{n}_{b}"], "hold": h}; G[f"{n}_{a}"] = {"same": f"{n}_{b}"}
    run(n, [(0, "plank"), (.4, "go"), (.56, "near", 1), (.8, "a", 1), (1.03, "b", 1), (1.2, "down", 1), (1.36, "load"), (1.55, "push"), (1.65, "down", 1), (1.84, "c", 1), (2.02, "d", 1), (2.35, "drive"), (2.95, "drive"), (3.33, "e", 1), (3.62, "near", 1), (3.75, "end"), (4.0, "end")], 2.6, A, S, nopin=True)

    # ---- burpee on the right leg: the left foot hangs in both straps the whole time. Hands to the floor, the right foot jumps back to a plank, a push-up, the foot jumps in, the right leg jumps up
    n = "suspension_burpee"; ZA = -.69; A = [.04, HIGH, ZA]; S = frame(n, .04, ZA, (0, -1)); O = [.004, -.004, .046]; XL, FR, XH, ZH = .085, .12, .215, .46; rope = far([XL, .30, -.84], A); REAR = ZH - 1.295; r = radians(18)
    RUN = {"heel_r": fl, "ball_r": PIN}; TIPS = {"ball_r": PIN}; HANDS = {f"flat_palm_{x}": PIN for x in "rl"}; AIR = {"b3move_air_a": {"anchor": "b3move_air_b"}, "b3move_air_b": {"anchor": "b3move_air_a"}}
    SPOTS = {**HIPS, "middle": ["pelvis", [0, 0, 0]], **sling(O), "chest": ["spine_05", [0, -.108, .172]], **{f"{k}_{x}": [f"{j}_{x}", [0, 0, 0]] for k, j in (("tip", "middle_01"), ("end", "middle_03")) for x in "rl"}}
    foot_at = lambda y=0, z=0, heel=.002: {"heel_r": [-FR, y + heel, z], "ball_r": [-FR - .137 * sin(r), y, z + .137 * cos(r)]}; WR = side("flat_palm", XH, 0, ZH); TOEB = {"toes_r": ["extension"]}
    KNEES = {"kn_r": ["shin_r", [0, 0, 0]], "kn_l": ["shin_l", [0, 0, 0]]}; FL_ARM = {"upper_arm": {"flexion": 88, "abduction": 0, "rotation": -30}, "forearm": {"flexion": 6}, "radius": {"supination": -135}, "hand": {"flexion": -88}}
    def hop(k, tip, hip, lz, right, hold, points, arms_, faces={}, bow=0, neck=-8, within={}, free={}, trunk=True, reach=False, wide=1, **goal):
        """hip: height and z of the middle between the hip joints; lz: z of the loop; right: drafted leg, or None when it is found from a flat foot."""
        m = f"{n}_{k}"; loop = [XL, hang(A, rope + GIVE.get(m, 0), XL, lz), lz]; tl, sl = leg(hip, (loop[1] + .045, lz + .01), tip); SEEN.append((m, [round(v) for v in (tip, tl, sl)], [round(v, 3) for v in loop]))
        if right is None: th, sh = leg(hip, (.0605, .024), tip); right = (th, sh, sh - th + tip, 0)
        pose(m, None, {**FLAT, "root": {"flexion": tip - bow * .6}, **(back(bow) if bow else {}), "neck": {"flexion": neck}, **arms_, "thigh_r": {"flexion": right[0] - bow * .4, "abduction": wide, "rotation": -18 if right[3] > 40 else 8 if wide > 9 else 4}, "shin_r": {"flexion": right[1]}, "foot_r": {"dorsiflexion": right[2]}, "toes_r": {"extension": right[3]}, "thigh_l": {"flexion": tl - bow * .4, "abduction": 0, "rotation": 2}, "shin_l": {"flexion": sl}, "foot_l": {"dorsiflexion": -18}}, **({"hold": hold} if hold is not None else {}), setup=S, **({} if reach else {"reach": []}))
        G[m] = {"free": {**ARMS, **LEGS3B, "foot_l": ["dorsiflexion"], "root": ["flexion"], **free}, "spread": .05, "palms": 25, "soles": 50, "bones": 40, "limits": 1, "margin": 3, "spots": {**SPOTS, **KNEES}, "within": {"root": 10, "thigh": 30, "shin": 25, "forearm": 20, "foot_l": 10, "radius": 30, **within}, "faces": faces, "points": {"loop_l": loop, **({} if "middle" in points else {"hipmid": [None, *hip]}), **points}, **goal}
        if "flat_palm_r" in points and "chest" not in points: G[m]["bone"] = {**goal.get("bone", {}), **two("hand", "middle_01", [-.12, .05, 1])}
    def again(a, b, hold): P[f"{n}_{a}"] = {**P[f"{n}_{b}"], "hold": hold}; G[f"{n}_{a}"] = {"same": f"{n}_{b}"}
    reaching = lambda f, ab=5, e=5: {"upper_arm": {"flexion": f, "abduction": ab}, "forearm": {"flexion": e}, "radius": {"supination": -85 - max(0, min(f, 60)) * .5}}
    SOLE = {"sole_r": UP}; ST = foot_at(); spine = lambda t: {"spine_01>neck_01": [0, cos(radians(t)), sin(radians(t))]}
    def up_to(k, tip, hip, lz, f, d, hold=RUN, x=-.05, e=5, **more): hop(k, tip, hip, lz, None, hold, {**ST, "hipmid": [x, *hip], **({"kn_r": [-.15, None, None]} if 10 < tip < 60 else {})}, reaching(f, 6, e), SOLE, bone={**spine(tip), **two("upper_arm", "hand", d)}, **more)
    up_to("stand", 1, (.8795, .035), -.44, 2, [.17, -1, .04], hold={"heel_r": fl, "ball_r": fl}); again("go", "stand", RUN); again("end", "stand", RUN); again("rest", "stand", {"heel_r": fl, "ball_r": fl})
    up_to("dip", 14, (.83, -.01), -.45, 20, [.14, -1, .12]); up_to("sink", 34, (.73, -.07), -.47, 44, [.12, -1, .15]); up_to("bend", 55, (.64, -.10), -.49, 66, [.10, -1, .25], e=10)
    hop("squat", 88, (.57, -.14), -.50, (140, 96, 30, 0), {**RUN, "flat_palm": fl}, {**foot_at(0, 0, -.001), **side("flat_palm", XH, .003, ZH), "middle": [.03, .62, None], "kn_r": [-.13, None, None]}, FL_ARM, {**SOLE, **PALMS}, bow=16, neck=-14, trunk=.3, clear=24, within={"forearm": 16, "root": 20, "thigh": 40}, limits=.7, spread=.02, wide=16); again("leave", "squat", HANDS); again("in", "squat", {"heel_r": fl, "ball_r": fl, **HANDS}); again("up", "squat", TIPS)
    PLK = (0, 2, 13, 58); FLAT_TOES = {**PALMS, "toes_r": UP}; rear = {"ball_r": [-.085, .002, REAR], **WR}; PRESS = {"flat_palm": fl, **TIPS}; HT = {**side("tip", None, .024, None), **side("end", None, .012, None)}
    hop("plank", 71, (.424, -.016), -.84, PLK, PRESS, {**rear, **HT, "hipmid": [0, None, None]}, {**FL_ARM, "upper_arm": {"flexion": 71, "abduction": 0, "rotation": -30}, "forearm": {"flexion": 2}}, FLAT_TOES, neck=-6, within={"forearm": 5, "thigh_r": 12, "shin_r": 4}, free=TOEB, floor=.5, sink=4, reach=True, bone=two("upper_arm", "hand", [0, -1, 0])); again("plank_go", "plank", HANDS); again("plank_land", "plank", {"flat_palm": fl, "ball_r": fl})
    for k, tip, arm_, ab, bend, ft, chest, line, lz, hip in (("half", 79, 32, 10, 58, 20, .19, [.35, -.5, -.85], -.805, (.28, .02)), ("low", 87, 0, 16, 100, 26, .035, [.38, .22, -1], -.745, (.15, .07))):
        hop(k, tip, hip, lz, (0, 2, ft, 60), PRESS, {**rear, "chest": [None, chest, None], "hipmid": [0, None, None], "loop_l": [XL, hang(A, rope, XL, lz), None]}, {"upper_arm": {"flexion": arm_, "abduction": ab, "rotation": -30}, "forearm": {"flexion": bend}, "radius": {"supination": -135}, "hand": {"flexion": -88}}, FLAT_TOES, neck=-6, within={"forearm": 40, "thigh_r": 6, "shin_r": 4, "shin_l": 4}, free=TOEB, floor=.5, sink=4, limits=3, margin=5 if k == "half" else 3, reach=True, like=[f"{n}_plank", ["tip_r", "tip_l", "end_r", "end_l"]], bone=two("upper_arm", "forearm", line))
    for k, root, th, sh, ft, tt, ab, bx, by, bz, mid, lz, bow in (("air_0", 88, 126, 92, 20, 20, 16, -.162, .075, .128, (.63, -.10), -.515, 38), ("air_a", 90, 116, 104, 0, 15, 10, -.125, .11, -.11, (.66, -.06), -.60, 38), ("air_b", 86, 86, 88, -4, 20, 8, -.14, .13, -.52, (.57, -.05), -.75, 0), ("air_c", 76, 16, 26, 20, 46, 4, -.125, .08, -.81, (.45, -.03), -.835, 0)):
        t = radians(root); hip = mid[0] - .0435 * cos(t) - .0419 * sin(t), mid[1] - .0435 * sin(t) + .0419 * cos(t)
        hop(k, root + bow * .6, hip, lz, (th + bow * .4, sh, ft, tt), HANDS, {**WR, "ball_r": [bx, by, bz], "middle": [.02, *mid]}, {**FL_ARM, "upper_arm": {"flexion": root, "abduction": 0, "rotation": -30}}, FLAT_TOES if k == "air_c" else PALMS, bow=bow, within={"root": 16, "forearm": 14, "shin": 20, "thigh": 20, "foot_r": 15, "toes_r": 15}, free=TOEB, floor=.5, sink=2, limits=2, margin=6, wide=ab)
    up_to("rise", 26, (.76, -.04), -.47, 60, [.15, -.6, 1], hold=TIPS, e=20, margin=6, limits=2)
    hop("drive", 10, (.855, .04), -.44, (26, 30, -6, 12), TIPS, {**foot_at(0, 0, .035), "hipmid": [-.05, .865, .04]}, reaching(100, 6, 18), {"toes_r": UP}, free=TOEB, within={"toes_r": 15}, bone={**spine(10), **two("upper_arm", "hand", [.15, .1, 1])})
    hop("off", 2, (.945, .055), -.40, (5, 9, -32, 34), AIR, {"ball_r": [ST["ball_r"][0], .012, ST["ball_r"][2]], "hipmid": [-.05, None, None]}, reaching(140, 6, 14), {"toes_r": UP}, free=TOEB, bone={**spine(2), **two("upper_arm", "hand", [.15, .8, .6])})
    for k, y, z, lz, f, l in (("high", .995, .06, -.395, 170, (4, 10, -38, 5)), ("fall", .94, .03, -.42, 150, (14, 20, -20, 3))): hop(k, 2, (y, z), lz, l, None, {"hipmid": [-.05, y, z]}, reaching(f, 6, 6), within={"thigh_r": 2, "shin_r": 2, "foot_r": 2, "forearm": 4}, bone=spine(2))
    hop("land", 8, (.85, .003), -.43, None, RUN, {**ST, "hipmid": [-.052, .85, .003]}, reaching(120, 10, 14), SOLE, bone={**spine(8), **two("upper_arm", "hand", [.25, .45, 1])}); up_to("give", 20, (.78, -.02), -.455, 50, [.22, -1, .6], e=14)
    run(n, [(0, "stand"), (.35, "go"), (.65, "dip", 1), (.85, "sink", 1), (1.05, "bend", 1), (1.3, "squat"), (1.42, "leave"), (1.49, "air_0", 1), (1.6, "air_a", 1), (1.74, "air_b", 1), (1.87, "air_c", 1), (1.98, "plank_land"), (2.1, "plank"), (2.5, "half", 1), (2.85, "low"), (2.95, "low"), (3.35, "half", 1), (3.75, "plank"), (3.87, "plank_go"), (3.98, "air_c", 1), (4.1, "air_b", 1), (4.23, "air_a", 1), (4.33, "air_0", 1), (4.4, "in"), (4.52, "up"), (4.76, "rise", 1), (4.86, "drive", 1), (4.96, "off", 1), (5.1, "high", 1), (5.2, "fall", 1), (5.28, "land"), (5.5, "give"), (5.8, "dip", 1), (6.15, "end"), (6.5, "rest")], 2.9, A, S, feet="l", sling=O, nopin=True)
