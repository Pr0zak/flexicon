"""More work on a suspension trainer: single-arm row, single-leg chest press, mountain climber, side plank, body saw, kneeling rollout, hip press, assisted single-leg squat, W fly, hamstring stretch, atomic push-up.
The straps do not stretch: every pose keeps hands or feet at one distance from the anchor (see more_b16_sus.py, whose way of working this follows)."""
from math import acos, atan2, cos, degrees, hypot, radians, sin

from more_b16_sus import HIGH, cross, far, root_of, square, unit

# how much the strap of a pose is asked to be longer (metres), so that the finished movement, which blends the poses, keeps it even
GIVE = {"suspension_assisted_single_leg_squat_deep": -.003, "suspension_assisted_single_leg_squat_q3": -.005, "suspension_atomic_push_up_p1": -.004,
        "suspension_single_arm_row_top": .008, "suspension_single_arm_row_q3": .004, "suspension_w_fly_half": .006, "suspension_w_fly_q3": .010, "suspension_w_fly_top": .016}

def add(L):
    G, M, P, SETUPS, PLACES = (L[k] for k in ("G", "M", "P", "SETUPS", "PLACES"))
    pose, clip, back, NOD, fingers = (L[k] for k in ("pose", "clip", "back", "NOD", "fingers"))
    FLAT, GRIP, ARMS, UP, PALMS, LEGS3B, FEET, fl = (L[k] for k in ("FLAT", "GRIP", "ARMS", "UP", "PALMS", "LEGS3B", "FEET", "fl"))
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}  # the middle of each palm, and a point 0.2 m along the handle towards the little finger
    HIPS = {f"hipj_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0, pro=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}, "scapula": {"protraction": pro}}
    PIN = {"pin": True}; DOWN = [0, -1, 0]; IN = [-1, 0, 0]; mix = lambda a, b, u: a + (b - a) * u
    only = lambda d, x: {k: v for k, v in d.items() if all(q[-2:] == f"_{x}" for q in k.split(">"))}
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    SEEN = []; L["SEEN_B20"] = SEEN

    def frame(n, x, z, way):
        """Two posts with a beam and an arm; the anchor is at its end. way: the direction [x, z] from the anchor to the posts."""
        box = lambda i, at, size, finish="steel", edge=.005: {"id": i, "kind": "box", "at": [round(v, 4) for v in at], "size": size, "finish": finish, "edge": edge}
        name = f"b16sus_b20_{n}"; top = HIGH + .065; a, b = way; at = lambda d, s, y: [x + a * d + b * s, y, z + b * d + a * s]; size = lambda d, s, y: [d, y, s] if a else [s, y, d]  # d: towards the posts, s: across
        SETUPS[name] = {"props": [*[q for k, s in (("a", -.72), ("b", .72)) for q in (box(f"post_{k}", at(.36, s, (top + .03) / 2), size(.06, .06, top + .03)), box(f"foot_{k}", at(.36, s, .02), size(.60, .07, .04)))], box("beam", at(.36, 0, top), size(.05, 1.44, .06)), box("boom", at(.16, 0, top), size(.40, .05, .05)), box("anchor", [x, HIGH + .015, z], [.05, .06, .07], "rubber", .01)]}
        return name
    def run(n, keys, mid, anchor, setup, **straps): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, loop=True, setup=setup); M[n]["band"] = {"kind": "straps", "anchor": anchor, **straps}
    def there(ks, down, top, up):  # through the poses ks, a stop at the last one until `top`, and back
        last = len(ks) - 1; return [(0, ks[0]), *[(t, k, *([1] if 0 < i < last else [])) for i, (t, k) in enumerate(zip(down, ks))], (top, ks[-1]), *[(t, k, *([1] if i < last else [])) for i, (t, k) in enumerate(zip(up, ks[-2::-1]), 1)]]

    # ---- the straight body as a lever. s: how far up the body from its pivot, q: how far in front of it, lean: degrees, forward is more than 0
    def place(pivot, lean, s, q): a = radians(lean); return pivot[0] + s * cos(a) - q * sin(a), pivot[1] + s * sin(a) + q * cos(a)
    def turned(lean, v): a = radians(lean); return [v[0], v[1] * cos(a) - v[2] * sin(a), v[1] * sin(a) + v[2] * cos(a)]  # a direction given for an upright body
    ANKLE = (.0595, 0)
    def grips(hand, anchor, palm, push=False, fore=None, little=None):
        """Where the handle of the left hand points (to the little finger) and the palm faces, for a handle square to the strap."""
        d = unit([a - b for a, b in zip(anchor, hand)]); f = fore or ([-v for v in d] if push else d)
        w = square(little, d) if little else square(cross(f, square(palm, f)), d); n = square(cross(w, f), w); return w, [.276 * a + .961 * b for a, b in zip(w, n)]
    def handle(h, A, palm=None, sides="rl", **how):
        """The goals that put the handles in the hands at h, given for the left one: points, meet, faces."""
        w, face = grips(h, A, palm, **how); cut = lambda d: {k: v for k, v in d.items() if k.split(">")[0][-1] in sides}
        return cut(side("hub", *h)), cut(two("bar", "hub", [.2 * v for v in w])), {k: v for x, k, v in (("r", "palm_face", [-face[0], *face[1:]]), ("l", "palm_face_l", face)) if x in sides}
    def held(n, anchor, rope, draft, hand, palm, elbow, lean=None, between=(-75, 75), ankle=None, out=4, setup=None, push=False, fore=None, little=None, hands="rl", feet="rl", width=.09, body={}, free=None, bones={}, **more):
        """A straight body on both feet or the right one with a handle in each hand or the right one; places are for the left side. lean is found from the length of the strap. elbow, palm, fore, little: directions on the body. ankle: its bend when the heels are up."""
        low = ankle is None; pivot = ANKLE
        if not low: b = radians(ankle - 2); pivot = (.016, 0); hand = [hand[0], hand[1] + .0505 * cos(b) - .101 * sin(b), hand[2] - .101 * cos(b) - .0505 * sin(b)]  # measured from the joint of the toes
        at = lambda a: [hand[0], *place(pivot, a, *hand[1:])]; cut = lambda d, xs: {k: v for k, v in d.items() if k.split(">")[0][-1] in xs or k[-2:] not in ("_r", "_l")}
        if lean is None: lean = root_of(lambda a: far(at(a), anchor) - rope - GIVE.get(n, 0), *between, n)
        h = at(lean); pts, meet, faces = handle(h, anchor, palm and turned(lean, palm), hands, push=push, fore=fore and turned(lean, fore), little=little and turned(lean, little)); r = radians(out)
        x = f"_{feet}" if len(feet) == 1 else ""; foot = {"foot" + x: {"dorsiflexion": lean + 2 if low else ankle}, **({} if low else {"toes" + x: {"extension": max(0, lean - ankle)}})}; legs = {"thigh": {"flexion": 0, "abduction": 1, "rotation": 3}, "shin": {"flexion": 2}} if not x else {"thigh_r": {"flexion": 0, "abduction": -3, "rotation": 3}, "shin_r": {"flexion": 2}}
        pose(n, "bar_grip" if len(hands) == 2 else None, {"root": {"flexion": lean}, **legs, **foot, **draft, **body}, hold={f"{k}{x}": fl for k in (("heel", "ball") if low else ("ball",))}, setup=setup, reach=[])
        LEG = {"thigh" + x: ["abduction", "rotation"], "foot" + x: ["dorsiflexion", "inversion"], **({} if low else {"toes" + x: ["extension"]})}
        G[n] = {"free": {**ARMS, "root": ["flexion"], **LEG}, "within": {"root": 3, "forearm": 30, **({} if low else {"foot": 14, "toes": 25}), **more.pop("within", {})}, "spread": .03, "palms": 25, "soles": 50, "bones": 25, "limits": 1, "margin": 4, "even": hands == feet == "rl", "spots": {**HUBS, "hipmid": ["pelvis", [0, 0, 0]]},
                "points": {**pts, **({} if hands == feet == "rl" else {"hipmid": [0, None, None]}), **cut(side("heel", width, *((0, -.024) if low else (None, None))), feet), **cut(side("ball", width + .137 * sin(r), 0 if low else .002, -.024 + .137 * cos(r) if low else pivot[1]), feet)}, "meet": meet,
                "faces": {**faces, **cut({"sole_r": UP, "sole_l": UP} if low else {"toes_r": UP, "toes_l": UP}, feet)}, "bone": {**(cut(two("upper_arm", "forearm", turned(lean, elbow)), hands) if elbow else {}), **{k: turned(lean, v) for k, v in bones.items()}}, **more}
        SEEN.append((n, round(lean, 1), [round(v, 3) for v in h], round(far(h, anchor), 4))); return lean
    FREE_L = {**fingers("r", GRIP), **fingers("l", {**FLAT, **{f"{f}_0{i}": {"flexion": 10} for f in ("index", "middle", "ring", "little") for i in (2, 3)}})}

    # ---- single-arm row: facing the anchor and leaning back; both straps on the one handle in the right hand, the left arm points at the anchor and comes down beside the body
    n = "suspension_single_arm_row"; A = [0, HIGH, 1.0]; S = frame(n, 0, 1.0, (0, 1)); rope = None
    for k, a, hand, elbow, left, free in (("low", arm(90, 0, 0, 4, -85, 0, 0, 10), [.17, 1.335, .632], None, arm(88, 2, 0, 4, -85, 0, 0, 4), [.02, .0, 1]), ("q1", arm(66, 8, 0, 35, -85, 0, 0, 4), [.165, 1.30, .51], [.20, -.50, .85], arm(66, 4, 0, 5, -85, 0, 0, 2), [.05, -.42, .9]), ("half", arm(38, 12, 0, 64, -85, 0, 0, -2), [.195, 1.26, .39], [.28, -.85, .45], arm(42, 6, 0, 6, -85), [.09, -.77, .63]), ("q3", arm(8, 14, 0, 84, -85, 0, 0, -8), [.215, 1.22, .28], [.34, -.98, -.08], arm(20, 8, 0, 7, -85), [.12, -.95, .32]), ("top", arm(-22, 14, 0, 94, -85, 0, 0, -13), [.232, 1.20, .19], [.36, -.85, -.50], arm(4, 9, 0, 8, -85), [.15, -1, .10])):
        draft = {f"{j}_{x}": v for x, d in (("r", a), ("l", left)) for j, v in d.items()} | FREE_L
        held(f"{n}_{k}", A, rope, draft, hand, IN, elbow, lean=-36 if rope is None else None, between=(-60, 10), setup=S, hands="r", width=.12, bones={"upper_arm_l>hand_l": free}, within={"forearm_l": 5}); rope = rope or SEEN[-1][3]
        G[f"{n}_{k}"]["faces"]["palm_face_l"] = turned(SEEN[-1][1], IN)
    run(n, there(["low", "q1", "half", "q3", "top"], (.3, .7, 1.0, 1.3, 1.7), 2.1, (2.6, 3.0, 3.4, 3.9)), 1.9, A, S, hands="r")

    # ---- single-leg chest press: the anchor behind, on the ball of the right foot, the left leg straight and a little behind
    n = "suspension_single_leg_chest_press"; A = [0, HIGH, .20]; S = frame(n, 0, .20, (0, -1)); rope = None
    for k, a, hand, elbow in (("top", arm(86, 6, 0, 6, -150, 0, 0, 8), [.23, 1.27, .612], None), ("q1", arm(66, 20, 10, 32, -150, 0, 0, 3), [.265, 1.235, .52], [.38, -.35, .9]), ("half", arm(42, 36, 20, 60, -150, 0, 0, -2), [.30, 1.20, .41], [.58, -.60, .62]), ("q3", arm(14, 48, 28, 84, -150, 0, 0, -7), [.33, 1.165, .305], [.68, -.72, .16]), ("low", arm(-12, 52, 30, 100, -150, 0, 0, -12), [.345, 1.14, .215], [.66, -.70, -.32])):
        q = unit(elbow or [.10, -.10, 1]); fore = [b - c - .275 * v for b, c, v in zip(hand, (.161, 1.325, 0), q)]
        held(f"{n}_{k}", A, rope, a, hand, DOWN, elbow, lean=24 if rope is None else None, between=(5, 75), ankle=14, setup=S, fore=unit(fore), feet="r", width=.035, body={"thigh_l": {"flexion": -18, "abduction": 1, "rotation": 2}, "shin_l": {"flexion": 3}, "foot_l": {"dorsiflexion": -18}}); rope = rope or SEEN[-1][3]
    run(n, there(["top", "q1", "half", "q3", "low"], (.3, .8, 1.2, 1.6, 2.1), 2.4, (2.85, 3.2, 3.55, 4.0)), 2.25, A, S)

    # ---- W fly: facing the anchor; from straight arms with the palms down the elbows bend and go out and down, the hands turn up and back beside the head
    n = "suspension_w_fly"; A = [0, HIGH, 1.0]; S = frame(n, 0, 1.0, (0, 1)); rope = None
    for k, a, q, e in (("low", arm(92, 0, 0, 6, -150, 0, 0, 10), [-.06, .03, 1], [-.02, .05, 1]), ("q1", arm(78, 20, 14, 30, -150, 0, 0, 5), [.34, -.16, .92], [.0, .42, .9]), ("half", arm(56, 42, 34, 58, -150, 0, 0, 0), [.66, -.32, .68], [.04, .78, .64]), ("q3", arm(32, 58, 54, 80, -150, 0, 0, -7), [.84, -.42, .34], [.0, .96, .30]), ("top", arm(12, 64, 70, 92, -150, 0, 0, -13), [.88, -.46, -.02], [-.04, 1, -.05])):
        q, e = unit(q), unit(e); hand = [.161 + .275 * q[0] + .325 * e[0], 1.325 + .275 * q[1] + .325 * e[1], .0 + .275 * q[2] + .325 * e[2] + (.035 if k == "low" else 0)]
        held(f"{n}_{k}", A, rope, a, hand, None, q, fore=e, little=[1, 0, 0], lean=-28 if rope is None else None, between=(-60, 15), setup=S, bones=two("forearm", "hand", e)); rope = rope or SEEN[-1][3]
    run(n, there(["low", "q1", "half", "q3", "top"], (.3, .75, 1.15, 1.55, 2.0), 2.4, (2.95, 3.4, 3.85, 4.4)), 2.2, A, S)

    def leg(hip, ankle, tip):
        """Flexion of hip and knee that put the ankle there; places are (height, z), tip is the lean of the trunk."""
        a, b = .422, .400; y, z = ankle[0] - hip[0], ankle[1] - hip[1]; d = min(hypot(y, z), .8215)
        return degrees(atan2(z, -y) + acos((a * a + d * d - b * b) / (2 * a * d))) + tip, 180 - degrees(acos((a * a + b * b - d * d) / (2 * a * b)))
    def sling(o): return {f"loop_{x}": [f"foot_{x}", [m * o[0], *o[1:]]] for x, m in (("r", -1), ("l", 1))}
    def hang(A, rope, x, z): return A[1] - (rope ** 2 - (x - A[0]) ** 2 - (z - A[2]) ** 2) ** .5  # the height of a loop at the end of its strap
    def reach_z(A, rope, x, y): return A[2] - (rope ** 2 - (x - A[0]) ** 2 - (A[1] - y) ** 2) ** .5  # the place in front of the body of a hand at that height

    # ---- assisted single-leg squat: on the right foot, the left leg straight in front; the arms reach out as the hips go down
    n = "suspension_assisted_single_leg_squat"; A = [0, HIGH, 1.40]; S = frame(n, 0, 1.40, (0, 1)); rope = None; r = radians(8)
    for k, tip, hip, a, up, ua, left in (("stand", -1, (.868, .0), arm(16, 8, 0, 72, -85), 1.30, [.05, -1, .28], .95), ("q1", 6, (.775, -.07), arm(34, 8, 0, 62, -85), 1.26, [.05, -1, .6], .66), ("half", 13, (.655, -.14), arm(58, 8, 0, 44, -85), 1.25, [.05, -.6, 1], .38), ("deep", 16.5, (.592, -.17), arm(71, 7, 0, 34, -85), 1.2475, [.05, -.27, 1], .27), ("q3", 19, (.53, -.195), arm(84, 6, 0, 24, -85), 1.245, [.05, .05, 1], .17), ("low", 23, (.445, -.215), arm(104, 4, 0, 10, -85), 1.24, None, .06)):
        m = f"{n}_{k}"; x = .175; z = .37 if rope is None else reach_z(A, rope + GIVE.get(m, 0), x, up); h = [x, up, z]; rope = rope or far(h, A); pts, meet, faces = handle(h, A, IN); th, sh = leg(hip, (.0605, .024), tip); q = radians(th - tip)
        pose(m, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 5}, "thigh_r": {"flexion": th, "abduction": -3, "rotation": 4}, "shin_r": {"flexion": sh}, "foot_r": {"dorsiflexion": sh - th + tip}, "thigh_l": {"flexion": 90 + tip - degrees(atan2(left, 1)), "abduction": 0}, "shin_l": {"flexion": 3}, "foot_l": {"dorsiflexion": -4}, **a}, hold={"heel_r": fl, "ball_r": fl}, setup=S, reach=[])
        G[m] = {"free": {**ARMS, **one(LEGS3B, "r"), "thigh_l": ["flexion", "abduction"], "root": ["flexion"], "scapula": ["protraction"]}, "within": {"root": 5, "shin": 25, "forearm": 40, "scapula": 15, "thigh_l": 20}, "spread": .03, "bones": 25, "palms": 20, "soles": 40, "limits": .8, "margin": 2, "spots": {**HUBS, **HIPS},
                "faces": {"sole_r": UP, **faces}, "bone": {**(two("upper_arm", "forearm", ua) if ua else {}), "thigh_r>shin_r": [.02, -cos(q), sin(q)], "thigh_l>foot_l": [-.02, -left, 1]}, "meet": meet,
                "points": {"heel_r": [-.040, 0, 0], "ball_r": [-.040 - .137 * sin(r), 0, .137 * cos(r)], **pts, "hipj_r": [-.0873, hip[0], hip[1] if tip < 15 else None], "hipj_l": [.0873, hip[0], None]}}
        SEEN.append((m, [round(v) for v in (tip, th, sh)], [round(v, 3) for v in h], round(far(h, A), 4)))
    run(n, there(["stand", "q1", "half", "deep", "q3", "low"], (.3, .75, 1.1, 1.3, 1.5, 2.1), 2.4, (2.9, 3.07, 3.25, 3.6, 4.1)), 2.25, A, S)

    # ---- hamstring stretch: facing the anchor, the right heel in front with the leg straight; the hips go back and the flat back tips forward, the arms stay long
    n = "suspension_hamstring_stretch"; A = [0, HIGH, 1.40]; S = frame(n, 0, 1.40, (0, 1)); rope = None; ON = {"heel_l": fl, "ball_l": fl, "heel_r": fl}; AR = (.082, .30)
    for k, u in (("stand", 0), ("q1", .28), ("half", .54), ("q3", .78), ("low", 1)):
        m = f"{n}_{k}"; v = radians(mix(18, 28, u)); hip = AR[0] + .8205 * cos(v), AR[1] - .8205 * sin(v); tip = mix(0, 46, u); x = .19; y = mix(.98, .83, u); z = .46 if rope is None else reach_z(A, rope + GIVE.get(m, 0), x, y); h = [x, y, z]; rope = rope or far(h, A)
        sh = hip[0] + .5035 * cos(radians(tip)), hip[1] + .5035 * sin(radians(tip)); q = unit([.05, h[1] - sh[0], h[2] - sh[1]]); pts, meet, faces = handle(h, A, DOWN, fore=q); tl, sl = leg(hip, (.0605, -.15), tip)
        pose(m, "bar_grip", {"root": {"flexion": tip}, **NOD(-tip / 8), "thigh_r": {"flexion": tip + degrees(v), "abduction": -2, "rotation": 2}, "shin_r": {"flexion": 1}, "foot_r": {"dorsiflexion": 2}, "thigh_l": {"flexion": tl, "abduction": 1, "rotation": 4}, "shin_l": {"flexion": sl}, "foot_l": {"dorsiflexion": sl - tl + tip}, **arm(degrees(atan2(q[2], -q[1])) + tip, 4, 0, 6, -150, 0, 0, 4)}, hold=ON, setup=S, reach=[])
        G[m] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"], "scapula": ["protraction"]}, "within": {"root": 4, "shin_r": 2, "forearm": 30, "scapula": 12, "foot_r": 16}, "spread": .03, "bones": 25, "palms": 20, "soles": 40, "limits": 1, "margin": 3, "floor": .5, "sink": 3, "spots": {**HUBS, **HIPS}, "faces": {"sole_l": UP, **faces}, "meet": meet, "bone": {"thigh_l>shin_l": [.03, -cos(radians(tl - tip)), sin(radians(tl - tip))]},
                "points": {"heel_l": [.095, 0, -.174], "ball_l": [.108, 0, -.038], "heel_r": [-.085, .004, .262], **pts, "hipj_r": [-.0873, hip[0], None], "hipj_l": [.0873, None, None]}}
        SEEN.append((m, [round(v) for v in (tip, tl, sl)], [round(v, 3) for v in h], round(hypot(h[1] - sh[0], h[2] - sh[1]), 3)))
    run(n, there(["stand", "q1", "half", "q3", "low"], (.4, .95, 1.4, 1.85, 2.5), 5.3, (5.95, 6.4, 6.85, 7.4)), 3.9, A, S)

    # ---- hip press: on the back, the heels in the loops under the anchor and the knees bent; the hips rise until shoulders, hips and knees are in line
    n = "suspension_hip_press"; A = [0, HIGH, .96]; S = frame(n, 0, .96, (0, 1)); O = [.004, -.012, -.040]; B = .09; STAY = {f"b16sus_nape_{x}": PIN for x in "rl"}
    for k, u in (("low", 0), ("q1", .27), ("half", .54), ("q3", .79), ("top", 1)):
        ly, lz = hang(A, 2.03, .07, .955), .955; hy = mix(.100, .345, u); hz = (.5035 ** 2 - (hy - B) ** 2) ** .5; tip = -90 - degrees(atan2(hy - B, hz)); m = f"{n}_{k}"; th, sh = leg((hy, hz), (ly + .01, lz - .005), tip)
        pose(m, None, {**FLAT, "root": {"flexion": tip}, **back(6 + 6 * u), **NOD(7 + 5 * u), "upper_arm": {"flexion": -4 - 22 * u, "abduction": 14}, "forearm": {"flexion": 4}, "radius": {"supination": -165}, "thigh": {"flexion": th, "abduction": -1}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": 4}}, hold=STAY if u else {"upper_back": fl}, setup=S, reach=[])
        SEEN.append((m, [round(v) for v in (tip, th, sh)], round(ly, 3)))
        G[m] = {"free": {**ARMS, "root": ["flexion"], "neck": ["flexion"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion"]}, "within": {"root": 14, "foot": 8, "neck_01": 12, "neck_02": 12, "head": 12, "forearm": 6}, "spread": .03, "bones": 20, "palms": 20, "limits": 1, "margin": 3, "even": True, "floor": .5, "sink": 3, "spots": {**HIPS, **sling(O), "nape": ["spine_05", [0, .09, -.063]], "crown": ["head", [0, .075, -.088]]},
                "faces": PALMS, "points": {**side("hipj", None, hy, None), **side("loop", .07, ly, lz), "nape": [0, .002 + .006 * u, 0], "crown": [0, .016 - .004 * u, None], **side("flat_palm", .30, .020, None)}}
    P[n + "_go"] = {**P[n + "_low"], "hold": STAY}; G[n + "_go"] = {"same": n + "_low"}; way = there(["go", "q1", "half", "q3", "top"], (.3, .8, 1.2, 1.6, 2.1), 2.7, (3.2, 3.6, 4.0, 4.6))
    run(n, [(0, "low"), *way[1:]], 2.4, A, S, feet="rl", sling=O)

    # ---- body saw: on the forearms with both feet in the loops, tops of the feet down; the whole straight body slides back from the elbows and returns
    n = "suspension_body_saw"; A = [0, HIGH, -1.36]; S = frame(n, 0, -1.36, (0, -1)); O = [.004, -.004, .046]; rope = None; TILT = 46; EL = .036
    for k, u in (("low", 0), ("q1", .26), ("half", .5), ("q3", .76), ("top", 1)):
        m = f"{n}_{k}"; z = mix(.0, -.18, u); s = EL + (.271 ** 2 - z * z) ** .5 + .012, z; lz = -1.36 if rope is None else lz
        for _ in range(9): ly = .17 if rope is None else hang(A, rope + GIVE.get(m, 0), .08, lz); ay = ly + .046 * cos(radians(TILT)); az = s[1] - (1.325 ** 2 - (s[0] - ay) ** 2) ** .5; lz = az - .046 * sin(radians(TILT))
        rope = rope or far([.08, ly, lz], A); f = .5035 / 1.325; hip = mix(s[0], ay, f), mix(s[1], az, f); tip = degrees(atan2(s[1] - hip[1], s[0] - hip[0])); ua = degrees(atan2(0 - s[1], s[0] - EL))
        pose(m, None, {**FLAT, "root": {"flexion": tip}, **NOD(-1), "scapula": {"protraction": 6}, "upper_arm": {"flexion": ua + tip, "abduction": 0, "rotation": -4}, "forearm": {"flexion": 90 - ua}, "radius": {"supination": -160}, "hand": {"flexion": -4}, "thigh": {"flexion": 0, "abduction": -1}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": -TILT}}, hold={"forearm": PIN if u else fl}, setup=S, reach=[])
        SEEN.append((m, [round(v) for v in (tip, ua)], [round(v, 3) for v in (ly, lz, *hip)]))
        G[m] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["flexion", "abduction"], "foot": ["dorsiflexion"]}, "within": {"root": 8, "foot": 12, "thigh": 8}, "spread": .04, "palms": 20, "bones": 60, "limits": 1, "margin": 3, "even": True, "floor": .5, "sink": 3, "spots": {**HIPS, **sling(O)}, "faces": PALMS,
                "bone": {**two("forearm", "hand", [0, -.05, 1]), **two("hand", "middle_01", [0, -.03, 1])}, "points": {**side("forearm", .17, .018, 0), **side("flat_palm", None, -.003, None), **side("hipj", None, *hip), **side("loop", .08, ly, lz)}}
    P[n + "_go"] = {**P[n + "_low"], "hold": {"forearm": PIN}}; G[n + "_go"] = {"same": n + "_low"}
    run(n, [(0, "low"), *there(["go", "q1", "half", "q3", "top"], (.4, .95, 1.4, 1.85, 2.4), 3.4, (3.95, 4.4, 4.85, 5.4))[1:]], 2.9, A, S, feet="rl", sling=O)

    # ---- kneeling rollout: on both knees with the back to the anchor; the straight body tips forward from the knees and the straight arms go forward and up
    n = "suspension_kneeling_rollout"; A = [0, HIGH, 0]; S = frame(n, 0, 0, (0, -1)); rope = None; KNEE = (.047, 0); X = .225
    for k, lean in (("low", 5), ("q1", 16), ("half", 26), ("q3", 35), ("top", 43)):
        m = f"{n}_{k}"; s = place(KNEE, lean, .926, -.003); at = lambda t: [X, s[0] - .597 * cos(radians(t)), s[1] + .597 * sin(radians(t))]
        t = 42 if rope is None else root_of(lambda t: far(at(t), A) - rope - GIVE.get(m, 0), 30, 150, m); h = at(t); rope = rope or far(h, A); f = unit([.06, -cos(radians(t)), sin(radians(t))]); pts, meet, faces = handle(h, A, [0, -sin(radians(t)), -cos(radians(t))], fore=f)
        pose(m, "bar_grip", {"root": {"flexion": lean}, **NOD(-2), "thigh": {"flexion": 1, "abduction": 1}, "shin": {"flexion": 90 - lean}, "foot": {"dorsiflexion": -57}, "toes": {"extension": -34}, **arm(t + lean, 4, 0, 5, -150, 0, 0, 6)}, hold={"knee": fl, "toes": fl}, setup=S, reach=[])
        SEEN.append((m, lean, round(t), [round(v, 3) for v in h]))
        G[m] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion"], "scapula": ["protraction", "upward"]}, "within": {"root": 3, "thigh": 8, "foot": 8, "forearm": 6, "hand": 25, "scapula": 15}, "spread": .03, "bones": 40, "palms": 25, "limits": 1, "margin": 4, "even": True, "spots": {**HUBS, **HIPS}, "faces": faces, "meet": meet, "bone": {},
                "points": {**side("knee", .10, 0, 0), **side("instep", .10, .020, None), **pts, **side("hipj", None, *place(KNEE, lean, .422, 0))}}
    run(n, there(["low", "q1", "half", "q3", "top"], (.3, .85, 1.3, 1.75, 2.4), 2.9, (3.5, 3.95, 4.4, 5.0)), 2.65, A, S)

    # ---- from a plank on the hands: mountain climber and atomic push-up
    TALL = .588; ahead = two("hand", "middle_01", [sin(radians(4)), .06, cos(radians(4))]); O = [.004, -.004, .046]; A = [0, HIGH, -1.0]; ROPE = hypot(.08, HIGH - .30, .31); Z0 = -1.312
    def planted(m, S, s, hip, lz, bow=0, bend=None, x=.215):
        """Both hands on the floor and both feet in the loops. s, hip: height and z of shoulder and hip; lz: z of the loops, one for both or [right, left]; bend: drafted arm when the elbows are not straight."""
        lz = lz if isinstance(lz, list) else [lz, lz]; tip = degrees(atan2(s[1] - hip[1], s[0] - hip[0])); reach = degrees(atan2(0 - s[1], s[0])) + tip; turn = {}; loops = {}; same = lz[0] == lz[1]
        for y, z in zip("rl", lz):
            ly = hang(A, ROPE + GIVE.get(m, 0), .08, z); th, sh = leg(hip, (ly + .045, z + .01), tip - bow / 2); turn |= {f"thigh_{y}": {"flexion": th, "abduction": -1}, f"shin_{y}": {"flexion": sh}, f"foot_{y}": {"dorsiflexion": -12}}; loops[f"loop_{y}"] = [-.08 if y == "r" else .08, ly, z]
        pose(m, None, {**FLAT, "root": {"flexion": tip - bow / 2}, **back(bow), **NOD(-2), **turn, **(bend or arm(reach, 0, -30, 3, -140, 0, -88))}, hold={"flat_palm": fl if m.endswith("_low") else PIN}, setup=S, reach=[])
        SEEN.append((m, [round(v) for v in (tip, reach, *(v for d in turn.values() for v in d.values()))], {k: [round(q, 3) for q in v] for k, v in loops.items()}))
        straight = [y for y in "rl" if turn[f"shin_{y}"]["flexion"] < 8]
        G[m] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion"]}, "within": {"root": 12, "foot": 18, "forearm": 30 if bend else 4, **{f"shin_{y}": 3 for y in straight}}, "spread": .04, "bones": 40, "palms": 45 if bend else 25, "limits": 2.5 if bend else 1.5, "margin": 7 if bend else 3, "even": same, "floor": .5, "sink": 4, "spots": {**HIPS, **sling(O)},
                "faces": PALMS, "bone": {**ahead, **({} if bend else two("upper_arm", "hand", [.10, -s[0], -s[1]]))}, "points": {**side("flat_palm", x, .009 if bend else .006, 0), **side("hipj", None, *hip), **loops}}
    def begin(n): P[n + "_go"] = {**P[n + "_low"], "hold": {"flat_palm": PIN}}; G[n + "_go"] = {"same": n + "_low"}
    back_of = lambda s, y: s[1] - (.5035 ** 2 - (s[0] - y) ** 2) ** .5  # z of the hip at height y
    level = lambda s, z: (lambda a: (mix(s[0], a[0], .38), mix(s[1], a[1], .38)))((hang(A, ROPE, .08, z) + .045, z + .01))  # the hip of a straight body

    n = "suspension_mountain_climber"; S = frame(n, 0, -1.0, (0, -1)); s = (TALL, 0)
    for k, u in (("low", 0), ("e", .10), ("q1", .27), ("half", .54), ("q3", .79), ("top", 1)):
        y = mix(.497, .535, u); planted(f"{n}_{k}", S, s, (y, back_of(s, y) + .004 * u), [mix(Z0, -.735, u), Z0], bow=10 * u)
        if u: G[f"{n}_{k}_m"] = {"mirror": f"{n}_{k}"}; P[f"{n}_{k}_m"] = {**P[f"{n}_{k}"], "angles": {}}
    begin(n); IN_ = (("e", .22), ("q1", .46), ("half", .74), ("q3", 1.0)); half = lambda t, x: [*[(t + d, k + x, 1) for k, d in IN_], (t + 1.3, "top" + x), (t + 1.4, "top" + x), *[(t + 2.7 - d, k + x, 1) for k, d in IN_[::-1]], (t + 2.7, "go")]
    run(n, [(0, "low"), (.2, "go"), *half(.2, ""), *half(2.9, "_m")], 1.55, A, S, feet="rl", sling=O)

    # ---- atomic push-up: one push-up, then both knees come in to the chest and go back out
    n = "suspension_atomic_push_up"; S = frame(n, 0, -1.0, (0, -1))
    def foot_z(s):  # the loops when the body is straight
        z = Z0
        for _ in range(20): y = hang(A, ROPE, .08, z) + .045; z = s[1] - (1.325 ** 2 - (s[0] - y) ** 2) ** .5 - .01
        return z
    for k, u, b in (("low", 0, None), ("p1", .28, arm(56, 12, -25, 32, -130, 0, -88)), ("p2", .56, arm(36, 20, -24, 60, -120, 0, -88)), ("p3", .8, arm(16, 26, -22, 82, -110, 0, -88)), ("down", 1, arm(-2, 32, -20, 102, -105, 0, -86))):
        s = mix(TALL, .185, u), .13 * u ** .8; z = foot_z(s); planted(f"{n}_{k}", S, s, level(s, z), z, bend=b, x=.25)
        if b: G[f"{n}_{k}"]["bone"] |= two("upper_arm", "forearm", [mix(.12, .46, u), mix(-1, .15, u), -1.0 * u ** .7])
    for k, u in (("e", .10), ("q1", .27), ("half", .54), ("q3", .79), ("top", 1)):
        s = (TALL, -.02 * u); y = mix(.497, .635, u); planted(f"{n}_{k}", S, s, (y, back_of(s, y) + .012 * u), mix(Z0, -.76, u), bow=30 * u, x=.25)
    begin(n); run(n, [(0, "low"), (.3, "go"), (.75, "p1", 1), (1.1, "p2", 1), (1.45, "p3", 1), (1.95, "down"), (2.15, "down"), (2.6, "p3", 1), (2.95, "p2", 1), (3.3, "p1", 1), (3.8, "go"), (4.07, "e", 1), (4.37, "q1", 1), (4.75, "half", 1), (5.15, "q3", 1), (5.7, "top"), (6.1, "top"), (6.6, "q3", 1), (7.0, "half", 1), (7.37, "q1", 1), (7.66, "e", 1), (8.0, "go")], 5.9, A, S, feet="rl", sling=O)

    # ---- side plank: on the right forearm, both feet in the loops at one height, the left one in front; the hips lift from the floor until the body is in line
    n = "suspension_side_plank"; S = frame(n, .03, 0, (1, 0)); A = [.03, HIGH, 0]; O = [.004, -.004, .046]; ROPE = hypot(.08, HIGH - .30); EDGE = ("forearm_r", "b11flo_elbow")
    for k, tilt, bend, hip, hips, x in (("low", -91, 39, 15, .168, None), ("q1", -89.5, 29, 10, .222, None), ("mid", -88, 20, 6, .28, None), ("q3", -86.5, 8, 2, .345, None), ("top", -85.5, 0, 0, .392, .03)):
        m = f"{n}_{k}"; ly = HIGH - (ROPE ** 2 - .08 ** 2) ** .5
        pose(m, None, {**FLAT, "root": {"side_bend": tilt - hip}, "pelvis": {"side_bend": hip}, **{f"spine_0{j + 1}": {"side_bend": v * bend} for j, v in enumerate((.1, .2, .25, .25, .2))}, "thigh_r": {"flexion": -12, "abduction": 5 - hip}, "thigh_l": {"flexion": 0, "abduction": hip - 5}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -38},
             "upper_arm_r": {"flexion": 4, "abduction": 84 - bend, "rotation": 0}, "forearm_r": {"flexion": 90}, "radius_r": {"supination": -160}, "hand_r": {"flexion": -4}, "upper_arm_l": {"flexion": 4, "abduction": -8 + bend * .55}, "forearm_l": {"flexion": 4}, "radius_l": {"supination": -85}, "hand_l": {"flexion": 0}}, hold={e: fl if k == "low" else PIN for e in EDGE}, setup=S, reach=[])
        G[m] = {"free": {**one(ARMS, "r"), "root": ["flexion", "side_bend", "rotation"], "scapula_r": ["elevation"], "thigh": ["flexion", "abduction"], "foot": ["dorsiflexion", "inversion"]}, "spread": .05, "palms": 12, "bones": 60, "limits": 1, "margin": 3, "floor": .5, "sink": 3, "faces": {"palm_face": DOWN}, "within": {"root": 10, "foot": 12, "thigh": 10, "forearm_r": 20, "hand_r": 26, "upper_arm_r": 50, "scapula_r": 10, "radius_r": 15}, "spots": {"hipmid": ["pelvis", [0, 0, 0]], **sling(O)},
                "points": {"forearm_r": [-1.305, .035, .018], "hipmid": [None, hips, None], "loop_r": [x, ly, -.08], "loop_l": [None, ly, .08]}, "bone": {"upper_arm_r>forearm_r": [0, -1, -.08], "thigh_r>thigh_l": [sin(radians(90 + tilt)), cos(radians(90 + tilt)), 0], "forearm_r>hand_r": [0, -.02, 1], "hand_r>middle_01_r": [0, -.22, 1]}}
    P[n + "_go"] = {**P[n + "_low"], "hold": {e: PIN for e in EDGE}}; G[n + "_go"] = {"same": n + "_low"}
    run(n, [(0, "low"), *there(["go", "q1", "mid", "q3", "top"], (.5, .9, 1.25, 1.6, 2.1), 5.1, (5.6, 5.95, 6.3, 6.7))[1:]], 3.6, A, S, feet="rl", sling=O)
