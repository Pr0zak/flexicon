"""Work on a suspension trainer: row, chest press, curl, triceps extension, squat, lunge, face pull, Y raise, T fly, leg curl, pike and knee tuck.
Two straps hang from one place 2.2 m above the floor. They do not stretch: `held` and `hang` choose how far the body leans so that hands or feet stay at one distance from it."""
from math import acos, atan2, cos, degrees, hypot, radians, sin

HIGH = 2.20  # the anchor
dot = lambda a, b: sum(p * q for p, q in zip(a, b))
unit = lambda a: [p / dot(a, a) ** .5 for p in a]
cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
square = lambda v, d: unit([p - dot(v, d) * q for p, q in zip(v, d)])  # v without its part along d
far = lambda a, b: dot(*[[p - q for p, q in zip(a, b)]] * 2) ** .5

# how much the strap of a pose is asked to be longer (metres), so that the finished movement, which blends the poses, keeps it even
GIVE = {"suspension_row_top": .006, "suspension_row_q3": .003, "suspension_y_raise_top": -.010, "suspension_y_raise_q3": -.004, "suspension_t_fly_half": .002, "suspension_t_fly_q3": .001, "suspension_t_fly_top": .010, "suspension_squat_half": -.003, "suspension_squat_deep": -.003, "suspension_squat_q3": -.005, "suspension_squat_low": -.005,
        "suspension_lunge_q1": .005, "suspension_lunge_half": -.004, "suspension_lunge_q3": -.010, "suspension_lunge_low": -.006, "suspension_pike_q1": -.003, "suspension_pike_q3": .004, "suspension_pike_top": .004}

def root_of(f, lo, hi, what=""):
    """The first place from lo towards hi where f is nought."""
    step = (hi - lo) / 200; a = f(lo)
    for i in range(1, 201):
        b = f(lo + i * step)
        if a * b <= 0: return lo + (i - 1 + a / (a - b)) * step
        a = b
    raise SystemExit(f"no lean fits {what}")

def add(L):
    G, M, SETUPS = (L[k] for k in ("G", "M", "SETUPS"))
    pose, clip, back, NOD = (L[k] for k in ("pose", "clip", "back", "NOD"))
    FEET, FLAT, ARMS, UP, PALMS, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "PALMS", "fl"))
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}  # the middle of each palm, and a point 0.2 m along the handle towards the little finger
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0, pro=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}, "scapula": {"protraction": pro}}
    LEG = {"thigh": ["abduction", "rotation"], "foot": ["dorsiflexion", "inversion"]}

    def frame(z, way, n):
        """Two posts with a beam and an arm; the anchor is at its end. way: 1 when the posts stand in front of the anchor, -1 behind it."""
        box = lambda i, at, size, finish="steel", edge=.005: {"id": i, "kind": "box", "at": [round(v, 4) for v in at], "size": size, "finish": finish, "edge": edge}
        name = f"b16sus_{n}"; p, top = z + way * .36, HIGH + .065
        SETUPS[name] = {"props": [*[q for k, x in (("a", -.72), ("b", .72)) for q in (box(f"post_{k}", [x, (top + .03) / 2, p], [.06, top + .03, .06]), box(f"foot_{k}", [x, .02, p], [.07, .04, .60]))], box("beam", [0, top, p], [1.44, .06, .05]), box("boom", [0, top, z + way * .16], [.05, .05, .40]), box("anchor", [0, HIGH + .015, z], [.05, .06, .07], "rubber", .01)]}
        return name

    # ---- the straight body as a lever. s: how far up the body from its pivot, q: how far in front of it, lean: degrees, forward is more than 0
    def place(pivot, lean, s, q): a = radians(lean); return pivot[0] + s * cos(a) - q * sin(a), pivot[1] + s * sin(a) + q * cos(a)
    def turned(lean, v): a = radians(lean); return [v[0], v[1] * cos(a) - v[2] * sin(a), v[1] * sin(a) + v[2] * cos(a)]  # a direction given for an upright body
    ANKLE = (.0595, 0)  # height and place of the ankle over a flat foot; the heel is then .024 behind it
    def grips(hand, anchor, palm, push=False, fore=None, little=None):
        """Where the handle of the left hand points (to the little finger) and the palm faces, for a handle square to the strap. palm: the way it should face; fore: where the hand points, when that is not along the strap;
        little: [direction, u] instead of palm: the way to the little finger at the start, u: how far it has turned from there to square with both the hand and the strap."""
        d = unit([a - b for a, b in zip(anchor, hand)]); f = fore or ([-v for v in d] if push else d)
        if little: a, u = little; w = square([(1 - u) * p + u * q for p, q in zip(square(a, d), unit(cross(f, d)))], d)
        else: w = square(cross(f, square(palm, f)), d)
        n = square(cross(w, f), w); return w, [.276 * a + .961 * b for a, b in zip(w, n)]
    def held(n, anchor, rope, draft, hand, palm, elbow, lean=None, between=(-75, 75), pivot=ANKLE, ankle=None, width=.09, out=4, setup=None, push=False, body={}, fore=None, little=None, **more):
        """A straight body on both feet with a handle in each hand. hand: [x, s, q] on the body; lean is found from the length of the strap. palm, elbow: directions on the body. ankle: its bend when the heels are up, for a body that turns on the balls of the feet."""
        if ankle is not None:  # measured from the joint of the toes
            b = radians(ankle - 2); pivot = (.016, 0); hand = [hand[0], hand[1] + .0505 * cos(b) - .101 * sin(b), hand[2] - .101 * cos(b) - .0505 * sin(b)]
        at = lambda a: [hand[0], *place(pivot, a, *hand[1:])]
        if lean is None: lean = root_of(lambda a: far(at(a), anchor) - rope - GIVE.get(n, 0), *between, n)
        h = at(lean); w, face = grips(h, anchor, palm and turned(lean, palm), push, fore and turned(lean, fore), little); low = ankle is None; r = radians(out)
        pose(n, "bar_grip", {"root": {"flexion": lean}, "thigh": {"flexion": 0, "abduction": 1, "rotation": 3}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": lean + 2 if low else ankle}, **({} if low else {"toes": {"extension": max(0, lean - ankle)}}), **draft, **body}, hold=FEET if low else {"ball": fl}, setup=setup, reach=[])
        G[n] = {"free": {**ARMS, "root": ["flexion"], **LEG, **({} if low else {"toes": ["extension"]})}, "within": {"root": 3, "forearm": 30, **({} if low else {"foot": 14, "toes": 25}), **more.pop("within", {})}, "spread": .03, "palms": 25, "soles": 50, "bones": 25, "limits": 1, "margin": 4, "even": True, "spots": HUBS,
                "points": {**side("hub", *h), **side("heel", width, *((0, -.024) if low else (None, None))), **side("ball", width + .137 * sin(r), 0 if low else .002, -.024 + .137 * cos(r) if low else pivot[1])}, "meet": two("bar", "hub", [.2 * v for v in w]),
                "faces": {"palm_face": [-face[0], *face[1:]], "palm_face_l": face, **({"sole_r": UP, "sole_l": UP} if low else {"toes_r": UP, "toes_l": UP})}, "bone": {**two("upper_arm", "forearm", turned(lean, elbow))} if elbow else {}, **more}
        SEEN.append((n, round(lean, 1), [round(v, 3) for v in h], round(far(h, anchor), 4))); return lean
    SEEN = []; L["SEEN_B16"] = SEEN
    def run(n, keys, mid, anchor, setup, **straps): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, loop=True, setup=setup); M[n]["band"] = {"kind": "straps", "anchor": anchor, **straps}
    def there(ks, down, top, up):  # through the poses ks, a stop at the last one until `top`, and back
        last = len(ks) - 1; return [(0, ks[0]), *[(t, k, *([1] if 0 < i < last else [])) for i, (t, k) in enumerate(zip(down, ks))], (top, ks[-1]), *[(t, k, *([1] if i < last else [])) for i, (t, k) in enumerate(zip(up, ks[-2::-1]), 1)]]
    IN = [-1, 0, 0]  # the palms face each other

    # ---- row: facing the anchor, leaning back in one straight line; the chest comes to the handles
    n = "suspension_row"; A = [0, HIGH, 1.0]; S = frame(1.0, 1, n); rope = None
    for k, a, hand, elbow in (("low", arm(90, 0, 0, 4, -85, 0, 0, 10), [.17, 1.335, .632], None), ("q1", arm(66, 8, 0, 35, -85, 0, 0, 4), [.18, 1.30, .51], [.20, -.50, .85]), ("half", arm(38, 12, 0, 64, -85, 0, 0, -2), [.19, 1.26, .39], [.28, -.85, .45]), ("q3", arm(8, 14, 0, 84, -85, 0, 0, -8), [.20, 1.22, .27], [.32, -.98, -.08]), ("top", arm(-22, 14, 0, 94, -85, 0, 0, -13), [.205, 1.20, .17], [.30, -.85, -.50])):
        lean = held(f"{n}_{k}", A, rope, a, hand, IN, elbow, lean=-38 if rope is None else None, between=(-60, 10), setup=S); rope = rope or far([hand[0], *place(ANKLE, -38, *hand[1:])], A)
    run(n, there(["low", "q1", "half", "q3", "top"], (.3, .7, 1.0, 1.3, 1.7), 2.1, (2.6, 3.0, 3.4, 3.9)), 1.9, A, S)

    # ---- curl: the same lean; the upper arms stay raised in front of the shoulders, the hands come beside the head
    n = "suspension_biceps_curl"; A = [0, HIGH, .85]; S = frame(.85, 1, n); rope = None; PALM_UP = [0, 1, 0]
    EL = [.03, .10, 1]; E0 = [.175, 1.325 + .03, .275]  # the upper arm and the elbow's place on the body
    for k, bend in (("low", 4), ("q1", 36), ("half", 68), ("q3", 98), ("top", 126)):
        c, v = cos(radians(bend - 4)), sin(radians(bend - 4)); hand = [.165 - .03 * v, E0[1] + .335 * v, E0[2] + .335 * c + .01]
        lean = held(f"{n}_{k}", A, rope, arm(92, 0, 4, bend, -14, 0, 4, 4), hand, [0, c, -v], EL, fore=[0, v, c], lean=-32 if rope is None else None, between=(-60, 10), setup=S, bones=60); rope = rope or far([hand[0], *place(ANKLE, -32, *hand[1:])], A)
    run(n, there(["low", "q1", "half", "q3", "top"], (.3, .75, 1.1, 1.45, 1.85), 2.2, (2.7, 3.15, 3.6, 4.1)), 2.0, A, S)

    # ---- face pull: palms down, the elbows high and wide, the hands come beside the head
    n = "suspension_face_pull"; A = [0, HIGH, 1.0]; S = frame(1.0, 1, n); rope = None
    for k, a, hand, palm, elbow in (("low", arm(92, 0, 0, 4, -150, 0, 0, 10), [.13, 1.345, .635], [0, -1, 0], None), ("q1", arm(84, 26, 22, 36, -150, 0, 0, 5), [.15, 1.385, .53], [0, -1, .1], [.50, .05, .9]), ("half", arm(66, 52, 45, 64, -150, 0, 0, 0), [.175, 1.43, .40], [0, -1, .2], [.80, .05, .62]), ("q3", arm(45, 72, 60, 86, -150, 0, 0, -6), [.20, 1.475, .275], [0, -1, .4], [.97, .04, .32]), ("top", arm(25, 86, 68, 100, -150, 0, 0, -12), [.215, 1.515, .165], [0, -1, .6], [1, .02, .06])):
        lean = held(f"{n}_{k}", A, rope, a, hand, palm, elbow, lean=-30 if rope is None else None, between=(-60, 15), setup=S); rope = rope or far([hand[0], *place(ANKLE, -30, *hand[1:])], A)
    run(n, there(["low", "q1", "half", "q3", "top"], (.3, .7, 1.05, 1.4, 1.8), 2.2, (2.7, 3.1, 3.5, 4.0)), 1.95, A, S)

    # ---- T fly and Y raise: straight arms from in front of the chest out to the sides, or up and out
    def spread(n, z, lean0, keys, times, mid, little, **more):
        A = [0, HIGH, z]; S = frame(z, 1, n); rope = None
        for k, d, a, u in keys:
            d = unit(d); long = .60 - .02 * (k == "top" and d[0] > .9); hand = [.161 + long * d[0], 1.325 + long * d[1], .01 + long * d[2]]
            if rope is None: hand[2] += .025
            held(f"{n}_{k}", A, rope, a, hand, None, d, fore=d, little=[little, u], lean=lean0 if rope is None else None, between=(-60, 40), setup=S, bones=40, within={"forearm": 6}, **more); rope = rope or far([hand[0], *place(ANKLE, lean0, *hand[1:])], A)
        run(n, there([k[0] for k in keys], *times), mid, A, S)
    TIMES = ((.3, .75, 1.15, 1.55, 2.0), 2.4, (2.95, 3.45, 3.95, 4.5))
    spread("suspension_t_fly", 1.5, -34, [(k, unit([sin(radians(o)), 0, cos(radians(o))]), arm(90 - max(o, 0) * .8, max(o, 0) * .85, 0, 10, sup, 0, 0, pro), u) for k, o, sup, pro, u in (("low", -9, -150, 10, 0), ("e", 5, -130, 7, .25), ("q1", 18, -110, 4, .5), ("g", 29, -102, .5, .66), ("half", 40, -95, -3, .8), ("q3", 61, -80, -9, .92), ("top", 80, -70, -14, 1))], ((.3, .55, .8, 1.0, 1.2, 1.55, 2.0), 2.4, (2.95, 3.4, 3.65, 3.88, 4.16, 4.5)), 2.2, [1, -1, 0], limits=4, margin=8)
    spread("suspension_y_raise", 1.0, -20, [(k, [x, y, c], arm(f, ab, rot, 4, sup, 0, 0, pro), u) for k, x, y, c, f, ab, rot, sup, pro, u in (("low", .0, .04, 1, 92, 0, 0, -85, 8, 0), ("q1", .18, .36, .9, 112, 6, 0, -95, 5, .25), ("half", .33, .66, .68, 132, 14, 0, -110, 2, .5), ("q3", .43, .88, .38, 150, 20, 0, -120, 0, .8), ("top", .48, .98, .12, 165, 24, 0, -130, 0, 1))], TIMES, 2.2, [0, -1, 0])

    # ---- chest press: the anchor behind, the straps over the shoulders; on the balls of the feet
    n = "suspension_chest_press"; A = [0, HIGH, .20]; S = frame(.20, -1, n); rope = None
    for k, a, hand, elbow in (("top", arm(86, 6, 0, 6, -150, 0, 0, 8), [.23, 1.27, .612], None), ("q1", arm(66, 20, 10, 32, -150, 0, 0, 3), [.265, 1.235, .52], [.38, -.35, .9]), ("half", arm(42, 36, 20, 60, -150, 0, 0, -2), [.30, 1.20, .41], [.58, -.60, .62]), ("q3", arm(14, 48, 28, 84, -150, 0, 0, -7), [.33, 1.165, .305], [.68, -.72, .16]), ("low", arm(-12, 52, 30, 100, -150, 0, 0, -12), [.345, 1.14, .215], [.66, -.70, -.32])):
        q = unit(elbow or [.10, -.10, 1]); fore = [b - c - .275 * v for b, c, v in zip(hand, (.161, 1.325, 0), q)]  # the hand in line with the forearm
        held(f"{n}_{k}", A, rope, a, hand, [0, -1, 0], elbow, lean=24 if rope is None else None, between=(5, 75), ankle=14, setup=S, fore=unit(fore)); rope = rope or SEEN[-1][3]
    run(n, there(["top", "q1", "half", "q3", "low"], (.3, .8, 1.2, 1.6, 2.1), 2.4, (2.85, 3.2, 3.55, 4.0)), 2.25, A, S)

    # ---- triceps extension: the upper arms stay raised beside the head, only the elbows bend
    n = "suspension_standing_triceps_extension"; A = [0, HIGH, -.55]; S = frame(-.55, -1, n); rope = None; UP_ = radians(50); E0 = [.170, 1.325 + .275 * sin(UP_), .01 + .275 * cos(UP_)]
    for k, bend in (("top", 5), ("q1", 32), ("half", 58), ("q3", 80), ("low", 100)):
        e = UP_ + radians(bend); fore = [0, sin(e), cos(e)]; hand = [.165, E0[1] + .33 * fore[1], E0[2] + .33 * fore[2]]
        held(f"{n}_{k}", A, rope, arm(140, 0, 0, bend, -150, 0, 0, 2), hand, [0, -fore[2], fore[1]], [0, sin(UP_), cos(UP_)], fore=fore, lean=20 if rope is None else None, between=(5, 75), ankle=12, setup=S, bones=60); rope = rope or SEEN[-1][3]
    run(n, there(["top", "q1", "half", "q3", "low"], (.3, .8, 1.2, 1.6, 2.1), 2.4, (2.85, 3.2, 3.55, 4.0)), 2.25, A, S)

    # ---- with the feet in the loops
    PIN = {"pin": True}; DOWN = [0, -1, 0]; HIPS = {f"hipj_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}
    def leg(hip, ankle, tip):
        """Flexion of hip and knee that put the ankle there; places are (height, z), tip is the lean of the trunk."""
        a, b = .422, .400; y, z = ankle[0] - hip[0], ankle[1] - hip[1]; d = min(hypot(y, z), .8215)
        return degrees(atan2(z, -y) + acos((a * a + d * d - b * b) / (2 * a * d))) + tip, 180 - degrees(acos((a * a + b * b - d * d) / (2 * a * b)))
    def sling(o): return {f"loop_{x}": [f"foot_{x}", [m * o[0], *o[1:]]] for x, m in (("r", -1), ("l", 1))}
    def hang(A, rope, x, z): return A[1] - (rope ** 2 - (x - A[0]) ** 2 - (z - A[2]) ** 2) ** .5  # the height of a loop at the end of its strap
    mix = lambda a, b, u: a + (b - a) * u

    # ---- squat: the handles only steady the body; the arms bent at the start, reaching at the bottom
    n = "suspension_squat"; A = [0, HIGH, 1.40]; S = frame(1.40, 1, n); rope = None; W, r = .175, radians(24)
    for k, tip, hip, a, up, ua in (("stand", -2, (.868, .0), arm(16, 8, 0, 72, -85), 1.30, [.05, -1, .28]), ("q1", 5, (.775, -.075), arm(34, 8, 0, 62, -85), 1.26, [.05, -1, .6]), ("half", 13, (.655, -.15), arm(58, 8, 0, 44, -85), 1.25, [.05, -.6, 1]), ("deep", 16.5, (.592, -.182), arm(71, 7, 0, 34, -85), 1.2475, [.05, -.27, 1]), ("q3", 20, (.53, -.21), arm(84, 6, 0, 24, -85), 1.245, [.05, .05, 1]), ("low", 25, (.435, -.235), arm(104, 4, 0, 10, -85), 1.24, None)):
        m = f"{n}_{k}"; x = .175; z = .37 if rope is None else A[2] - ((rope + GIVE.get(m, 0)) ** 2 - x * x - (HIGH - up) ** 2) ** .5; h = [x, up, z]; rope = rope or far(h, A); w, face = grips(h, A, IN); th, sh = leg(hip, (.0605, .024), tip); q = radians(th - tip)
        pose(m, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 5}, "thigh": {"flexion": th, "abduction": 8 + 14 * sin(q), "rotation": 12}, "shin": {"flexion": sh, "rotation": -10 if sh > 30 else 0}, "foot": {"dorsiflexion": sh - th + tip}, **a}, hold=FEET, setup=S, reach=[])
        G[m] = {"free": {**ARMS, **L["LEGS3B"], "root": ["flexion"], "scapula": ["protraction"]}, "within": {"root": 5, "shin": 25, "forearm": 40, "scapula": 15}, "spread": .03, "bones": 25, "palms": 20, "soles": 40, "limits": .8, "margin": 2, "even": True, "spots": {**HUBS, **HIPS},
                "faces": {"sole_r": UP, "sole_l": UP, "palm_face": [-face[0], *face[1:]], "palm_face_l": face}, "bone": {**(two("upper_arm", "forearm", ua) if ua else {}), **two("thigh", "shin", [.08 + .42 * sin(q), -cos(q), sin(q)])}, "meet": two("bar", "hub", [.2 * v for v in w]),
                "points": {**side("heel", W, 0, 0), **side("ball", W + .137 * sin(r), 0, .137 * cos(r)), **side("hub", *h), **side("hipj", None, hip[0], hip[1] if tip < 15 else None)}}
        SEEN.append((m, [round(v) for v in (tip, th, sh)], [round(v, 3) for v in h], round(far(h, A), 4)))
    run(n, there(["stand", "q1", "half", "deep", "q3", "low"], (.3, .75, 1.1, 1.3, 1.5, 2.1), 2.4, (2.9, 3.07, 3.25, 3.6, 4.1)), 2.25, A, S)

    # ---- lunge: the right foot stands, the left one hangs behind; the hands are on the hips
    n = "suspension_lunge"; A = [0, HIGH, -.56]; S = frame(-.56, -1, n); O = [.004, -.004, .046]; rope = None; ON = {"heel_r": fl, "ball_r": fl}
    CREST = {"crest_r": ["pelvis", [-.155, .075, .03]], "crest_l": ["pelvis", [.155, .075, .03]]}; ONHIP = {"upper_arm": {"flexion": -20, "abduction": 42, "rotation": -20}, "forearm": {"flexion": 85}, "radius": {"supination": -90}, "hand": {"flexion": -40}}
    for k, u in (("top", 0), ("q1", .28), ("half", .54), ("q3", .78), ("low", 1)):
        hy, hz, lz, tip = mix(.872, .515, u), mix(-.01, -.165, u ** 1.1), mix(-.49, -.655, u), mix(2, 8, u); m = f"{n}_{k}"; ly = .335 if rope is None else hang(A, rope + GIVE.get(m, 0), .060, lz); rope = rope or far([.060, ly, lz], A)
        th, sh = leg((hy, hz), (.0605, 0), tip); tl, sl = leg((hy, hz), (ly + .03, lz + .03), tip)
        pose(m, None, {**FLAT, "root": {"flexion": tip}, **ONHIP, "thigh_r": {"flexion": th, "abduction": 1, "rotation": 2}, "shin_r": {"flexion": sh}, "foot_r": {"dorsiflexion": sh - th + tip}, "thigh_l": {"flexion": tl, "abduction": 0, "rotation": 2}, "shin_l": {"flexion": sl}, "foot_l": {"dorsiflexion": -22}}, hold=ON, setup=S, reach=[])
        SEEN.append((m, [round(v) for v in (th, sh, tl, sl)], round(ly, 3)))
        G[m] = {"free": {**ARMS, **L["LEGS3B"], "root": ["flexion"]}, "within": {"root": 3, "foot_l": 12}, "spread": .03, "bones": 50, "palms": 15, "soles": 40, "limits": 1, "margin": 3, "spots": {**CREST, **HIPS, **sling(O)}, "meet": {"flat_palm_r>crest_r": [0, 0, 0], "flat_palm_l>crest_l": [0, 0, 0]},
                "faces": {"palm_face": [1, -.2, 0], "palm_face_l": [-1, -.2, 0], "sole_r": UP}, "bone": {**two("upper_arm", "forearm", [.72, -.62, -.30]), "thigh_r>shin_r": [-.05, (-cos(radians(th - tip))), sin(radians(th - tip))]},
                "points": {"heel_r": [-.060, 0, -.024], "ball_r": [-.099, 0, .107], "hipj_r": [-.112, hy, hz], "hipj_l": [.0626, None, None], "loop_l": [.060, ly, lz]}}
    run(n, there(["top", "q1", "half", "q3", "low"], (.3, .8, 1.2, 1.6, 2.2), 2.5, (3.0, 3.35, 3.7, 4.2)), 2.35, A, S, feet="l", sling=O)

    # ---- leg curl: on the back, the heels in the loops; the hips rise as the knees bend, so that shoulders, hips and knees stay nearly in line
    n = "suspension_hamstring_curl"; A = [0, HIGH, 1.28]; S = frame(1.28, 1, n); O = [.004, -.012, -.040]; rope = None; B = .09; L["PLACES"].update({f"b16sus_nape_{x}": {"joint": "spine_05", "at": [m * .042, .09, -.063]} for x, m in (("r", -1), ("l", 1))}); STAY = {f"b16sus_nape_{x}": PIN for x in "rl"}
    for k, u in (("low", 0), ("q1", .27), ("half", .54), ("q3", .79), ("top", 1)):
        ly = .315 if rope is None else hang(A, rope, .07, mix(1.325, .95, u)); lz = mix(1.325, .95, u); rope = rope or far([.07, ly, lz], A); hy = mix(.195, .36, u ** .8); hz = (.5035 ** 2 - (hy - B) ** 2) ** .5; tip = -90 - degrees(atan2(hy - B, hz)); m = f"{n}_{k}"
        th, sh = leg((hy, hz), (ly + .01, lz - .005), tip)
        pose(m, None, {**FLAT, "root": {"flexion": tip}, **back(8 + 4 * u), **NOD(7 + 5 * u), "upper_arm": {"flexion": -4 - 22 * u, "abduction": 14}, "forearm": {"flexion": 4}, "radius": {"supination": -165}, "thigh": {"flexion": th, "abduction": -1}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": 4}}, hold=STAY if u else {"upper_back": fl}, setup=S, reach=[])
        SEEN.append((m, [round(v) for v in (tip, th, sh)], round(ly, 3)))
        G[m] = {"free": {**ARMS, "root": ["flexion"], "neck": ["flexion"], "thigh": ["flexion", "abduction"], "shin": ["flexion"], "foot": ["dorsiflexion"]}, "within": {"root": 14, "foot": 8, "neck_01": 12, "neck_02": 12, "head": 12, "forearm": 6}, "spread": .03, "bones": 20, "palms": 20, "limits": 1, "margin": 3, "even": True, "floor": .5, "sink": 3, "spots": {**HIPS, **sling(O), "nape": ["spine_05", [0, .09, -.063]], "crown": ["head", [0, .075, -.088]]},
                "faces": PALMS, "points": {**side("hipj", None, hy, None), **side("loop", .07, ly, lz), "nape": [0, .002 + .006 * u, 0], "crown": [0, .016 - .004 * u, None], **side("flat_palm", .30, .020, None)}}
    L["P"][n + "_go"] = {**L["P"][n + "_low"], "hold": STAY}; G[n + "_go"] = {"same": n + "_low"}; way = there(["go", "q1", "half", "q3", "top"], (.3, .8, 1.2, 1.6, 2.1), 2.5, (3.0, 3.4, 3.8, 4.4))
    run(n, [(0, "low"), *way[1:]], 2.3, A, S, feet="rl", sling=O)

    # ---- from a plank on the hands: pike and knee tuck
    TALL = .588; ahead = two("hand", "middle_01", [sin(radians(4)), .06, cos(radians(4))]); O = [.004, -.004, .046]; A = [0, HIGH, -1.0]; ROPE = hypot(.08, HIGH - .30, .31)
    def planted(m, S, shoulder, hip, lz, bow=0, foot=-12):
        ly = hang(A, ROPE + GIVE.get(m, 0), .08, lz); tip = degrees(atan2(shoulder[1] - hip[1], shoulder[0] - hip[0])); th, sh = leg(hip, (ly + .045, lz + .01), tip - bow / 2); reach = degrees(atan2(0 - shoulder[1], shoulder[0])) + tip
        pose(m, None, {**FLAT, "root": {"flexion": tip - bow / 2}, **back(bow), **NOD(-2), "upper_arm": {"flexion": reach, "abduction": 0, "rotation": -30}, "forearm": {"flexion": 3}, "radius": {"supination": -140}, "hand": {"flexion": -88}, "thigh": {"flexion": th, "abduction": -1, "rotation": 0}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": foot}}, hold={"flat_palm": fl if m.endswith("_low") else PIN}, setup=S, reach=[])
        SEEN.append((m, [round(v) for v in (tip, th, sh, reach)], round(ly, 3)))
        G[m] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["flexion", "abduction"], "shin": ["flexion"], "foot": ["dorsiflexion"]}, "within": {"root": 12, "foot": 18, "forearm": 4, **({"shin": 3} if sh < 8 else {})}, "spread": .04, "bones": 40, "palms": 25, "limits": 1.5, "margin": 3, "even": True, "floor": .5, "sink": 4, "spots": {**HIPS, **sling(O)},
                "faces": PALMS, "bone": {**ahead, **two("upper_arm", "hand", [.10, -shoulder[0], -shoulder[1]])}, "points": {**side("flat_palm", .215, .006, 0), **side("hipj", None, *hip), **side("loop", .08, ly, lz)}}
    def top_of(a, b, p, q):
        """The corner above the line from a to b, p from a and q from b; places are (height, z)."""
        d = hypot(a[0] - b[0], a[1] - b[1]); e = (p * p - q * q + d * d) / (2 * d); h = max(p * p - e * e, 0) ** .5; c = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); return a[0] + e * c[0] - h * c[1], a[1] + e * c[1] + h * c[0]
    Z0 = -1.312
    for n, keys in (("suspension_pike", (("low", 0), ("q1", .22), ("half", .48), ("q3", .75), ("top", 1))), ("suspension_knee_tuck", (("low", 0), ("e", .10), ("q1", .27), ("half", .54), ("q3", .79), ("top", 1)))):
        S = frame(-1.0, -1, n)
        for k, u in keys:
            if n == "suspension_pike": lz = mix(Z0, -.80, u); sh = (TALL, .02 * u); hip = top_of(sh, (hang(A, ROPE, .08, lz) + .045, lz + .01), .5035, .8215); planted(f"{n}_{k}", S, sh, hip, lz)
            else: lz = mix(Z0, -.76, u); sh = (TALL, -.02 * u); y = mix(.497, .635, u); planted(f"{n}_{k}", S, sh, (y, sh[1] - (.5035 ** 2 - (TALL - y) ** 2) ** .5 + .012 * u), lz, bow=30 * u)
        L["P"][n + "_go"] = {**L["P"][n + "_low"], "hold": {"flat_palm": PIN}}; G[n + "_go"] = {"same": n + "_low"}
        run(n, [(0, "low"), *there(["go", *(k for k, _ in keys[1:])], *(((.3, .8, 1.25, 1.65, 2.2), 2.7, (3.2, 3.6, 4.0, 4.6)) if len(keys) == 5 else ((.3, .57, .87, 1.25, 1.65, 2.2), 2.7, (3.2, 3.6, 3.97, 4.26, 4.6))))[1:]], 2.45, A, S, feet="rl", sling=O)
