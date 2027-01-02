"""Suspension trainer, fourth part: hip hinge on two legs and on one, jump squat, chest fly, chest stretch, clock press, hip flexor stretch on one knee, inverted row, shoulder press with the feet in the loops,
power pull, resisted rotation, reverse curl.
The straps do not stretch: every pose keeps hands or feet at one distance from the anchor (see more_b16_sus.py, more_b20_sus.py and more_b21_sus.py, whose way of working this follows)."""
from math import acos, atan2, cos, degrees, hypot, radians, sin

from more_b16_sus import HIGH, cross, far, root_of, square, unit

# how much the strap of a pose is asked to be longer (metres), so that the finished movement, which blends the poses, keeps it even
GIVE = {"suspension_power_pull_q3": .005, "suspension_power_pull_half": .008, "suspension_power_pull_q1": .012, "suspension_power_pull_top": .023,
        "suspension_inverted_shoulder_press_half": -.004, "suspension_inverted_shoulder_press_q3": -.007, "suspension_inverted_shoulder_press_low": -.007}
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
    blend = lambda a, b, u: [mix(p, q, u) for p, q in zip(a, b)]
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    flip = lambda v: [-v[0], *v[1:]]
    add3 = lambda a, b, u=1: [p + u * q for p, q in zip(a, b)]
    SEEN = ALL
    FREE_L = {**fingers("r", GRIP), **fingers("l", {**FLAT, **{f"{f}_0{i}": {"flexion": 10} for f in ("index", "middle", "ring", "little") for i in (2, 3)}})}

    def frame(n, x, z, way):
        """Two posts with a beam and an arm; the anchor is at its end. way: the direction [x, z] from the anchor to the posts."""
        box = lambda i, at, size, finish="steel", edge=.005: {"id": i, "kind": "box", "at": [round(v, 4) for v in at], "size": size, "finish": finish, "edge": edge}
        name = f"b16sus_b22_{n}"; top = HIGH + .065; a, b = way; at = lambda d, s, y: [x + a * d + b * s, y, z + b * d + a * s]; size = lambda d, s, y: [d, y, s] if a else [s, y, d]  # d: towards the posts, s: across
        SETUPS[name] = {"props": [*[q for k, s in (("a", -.72), ("b", .72)) for q in (box(f"post_{k}", at(.36, s, (top + .03) / 2), size(.06, .06, top + .03)), box(f"foot_{k}", at(.36, s, .02), size(.60, .07, .04)))], box("beam", at(.36, 0, top), size(.05, 1.44, .06)), box("boom", at(.16, 0, top), size(.40, .05, .05)), box("anchor", [x, HIGH + .015, z], [.05, .06, .07], "rubber", .01)]}
        return name
    def run(n, keys, mid, anchor, setup, **straps):
        pin = {"nopin": True} if straps.pop("nopin", False) else {}
        clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, loop=True, setup=setup, **pin); M[n]["band"] = {"kind": "straps", "anchor": anchor, **straps}
    def there(ks, down, top, up):  # through the poses ks, a stop at the last one until `top`, and back
        last = len(ks) - 1; return [(0, ks[0]), *[(t, k, *([1] if 0 < i < last else [])) for i, (t, k) in enumerate(zip(down, ks))], (top, ks[-1]), *[(t, k, *([1] if i < last else [])) for i, (t, k) in enumerate(zip(up, ks[-2::-1]), 1)]]
    def again(n, a, b, hold): P[f"{n}_{a}"] = {**P[f"{n}_{b}"], "hold": hold}; G[f"{n}_{a}"] = {"same": f"{n}_{b}"}
    def other(n, *ks):  # the same with left and right changed over
        for k in ks: G[f"{n}_{k}_m"] = {"mirror": f"{n}_{k}"}; P[f"{n}_{k}_m"] = {**P[f"{n}_{k}"], "angles": {}}

    # ---- hands. Places and directions are in the room
    def grips(hand, anchor, palm=None, fore=None, little=None, ease=0):
        """Where the handle of the left hand points (to the little finger) and the palm faces, for a handle square to the strap; ease: how far it gives way towards square to the forearm."""
        d = unit([a - b for a, b in zip(anchor, hand)]); f = fore or d; w0 = little or cross(f, square(palm, f)); w = square(w0, d)
        if ease: w = unit(blend(w, square(w0, f), ease))
        n = square(cross(w, f), w); return w, [.276 * a + .961 * b for a, b in zip(w, n)]
    def handles(hands, A, how):
        """The goals that put the handles in the hands: points, meet, faces. hands: {"r": place, "l": place}; how: what grips() needs, for a left hand, one for both or one for each side."""
        pts, meet, faces = {}, {}, {}
        for x, h in hands.items():
            s = (lambda v: list(v)) if x == "l" else flip; w, face = grips(s(h), s(A), **(how[x] if x in how else how))
            pts[f"hub_{x}"] = list(h); meet[f"bar_{x}>hub_{x}"] = s([.2 * v for v in w]); faces["palm_face" if x == "r" else "palm_face_l"] = s(face)
        return pts, meet, faces
    def elbow(sh, hand, pole):
        """The direction of the upper arm that bends the elbow towards pole."""
        a, b = .275, .325; D = min(far(hand, sh), .5995); e = unit(add3(hand, sh, -1)); c = (a * a + D * D - b * b) / (2 * a * D); o = square(pole, e); return unit([c * p + (1 - c * c) ** .5 * q for p, q in zip(e, o)])
    bend_of = lambda sh, hand: 180 - degrees(acos(max(-1, (.275 ** 2 + .325 ** 2 - min(far(hand, sh), .5995) ** 2) / (2 * .275 * .325))))
    def on_rope(sh, A, rope, x, D):
        """The place of a hand in the plane x at D from the shoulder and at the end of the strap; the lower of the two."""
        Ra = (rope ** 2 - (x - A[0]) ** 2) ** .5; Rs = (D ** 2 - (x - sh[0]) ** 2) ** .5; dy, dz = sh[1] - A[1], sh[2] - A[2]; d = hypot(dy, dz)
        if not abs(Ra - Rs) < d < Ra + Rs: raise SystemExit(f"no hand fits: {sh} rope {rope:.3f} D {D}: between {Ra - Rs:.3f} and {Ra + Rs:.3f}, is {d:.3f}")
        e = (Ra ** 2 - Rs ** 2 + d * d) / (2 * d); h = (Ra ** 2 - e * e) ** .5; uy, uz = dy / d, dz / d; return [x, *min((A[1] + e * uy - s * h * uz, A[2] + e * uz + s * h * uy) for s in (1, -1))]
    def out_z(A, rope, x, y, way=-1): return A[2] + way * (rope ** 2 - (x - A[0]) ** 2 - (A[1] - y) ** 2) ** .5  # the place of a hand at that height, in front of the anchor (-1) or behind it

    # ---- bodies. lean, tip: degrees, forward is more than 0
    def place(pivot, lean, s, q): a = radians(lean); return pivot[0] + s * cos(a) - q * sin(a), pivot[1] + s * sin(a) + q * cos(a)
    def turned(lean, v): a = radians(lean); return [v[0], v[1] * cos(a) - v[2] * sin(a), v[1] * sin(a) + v[2] * cos(a)]  # a direction given for an upright body
    def spun(deg, v): a = radians(deg); return [v[0] * cos(a) + v[2] * sin(a), v[1], -v[0] * sin(a) + v[2] * cos(a)]  # turned to the left about the long axis
    def leg(hip, ankle, tip):
        """Flexion of hip and knee that put the ankle there; places are (height, z), tip is the lean of the trunk."""
        a, b = .422, .400; y, z = ankle[0] - hip[0], ankle[1] - hip[1]; d = min(hypot(y, z), .8215)
        return degrees(atan2(z, -y) + acos((a * a + d * d - b * b) / (2 * a * d))) + tip, 180 - degrees(acos((a * a + b * b - d * d) / (2 * a * b)))
    def sling(o): return {f"loop_{x}": [f"foot_{x}", [m * o[0], *o[1:]]] for x, m in (("r", -1), ("l", 1))}
    def hang(A, rope, x, z): return A[1] - (rope ** 2 - (x - A[0]) ** 2 - (z - A[2]) ** 2) ** .5  # the height of a loop at the end of its strap
    ANKLE = (.0595, 0)
    def heel_up(p, toe=0): p = radians(p); return .016 + .0505 * cos(p) + .101 * sin(p), toe - .101 * cos(p) + .0505 * sin(p)  # the ankle with the heel raised by p degrees over the joint of the toes
    def reaching(sh, hands, tip, pole, sup, pro=0):
        """Drafted arms and the directions of the upper arms for hands at those places."""
        draft, bones = {}, {}
        for x in hands:
            s = (lambda v: list(v)) if x == "l" else flip; ua = elbow(s(sh[x]), s(hands[x]), pole); v = turned(-tip, ua); D = far(sh[x], hands[x])
            draft |= one(arm(degrees(atan2(v[2], -v[1])), degrees(atan2(v[0], hypot(v[1], v[2]))), 0, bend_of(sh[x], hands[x]), sup, 0, 0, pro), x)
            if D < .58: bones[f"upper_arm_{x}>forearm_{x}"] = s(ua)
        return draft, bones
    def ahead_of(sh, h, ua): return unit(add3(h, add3(sh, ua, .275), -1))  # the way the left forearm goes when the upper arm goes along ua
    def key(m, S, draft, hold, hands=None, A=None, how=None, points={}, faces={}, bone={}, free={}, within={}, spots={}, **more):
        pts, meet, fac = handles(hands, A, how) if hands else ({}, {}, {})
        pose(m, "bar_grip" if hands and len(hands) == 2 else None, {**(FREE_L if hands and len(hands) == 1 else {} if hands else FLAT), **draft}, hold=hold, setup=S, reach=[])
        G[m] = {"free": {**ARMS, "root": ["flexion"], **free}, "within": {"root": 3, **within}, "spread": .03, "palms": 25, "soles": 50, "bones": 25, "limits": 1, "margin": 4, "spots": {**HUBS, **HIPS, **spots}, "meet": {**meet, **more.pop("meet", {})}, "points": {**pts, **points}, "faces": {**fac, **faces}, "bone": dict(bone), **more}
    SOLES = {"sole_r": UP, "sole_l": UP}; TOES = {"toes_r": UP, "toes_l": UP}
    def feet(width, out=4, x=None): r = radians(out); return {**side("heel", width, 0, -.024), **side("ball", width + .137 * sin(r), 0, -.024 + .137 * cos(r))}
    LEGW = {"thigh": ["abduction", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    def lever(m, S, lean, draft, hands, A, how, ankle=None, width=.09, out=4, body={}, free={}, within={}, **more):
        """A straight body on both flat feet, or on the balls of the feet when ankle (its bend) is given."""
        low = ankle is None; r = radians(out); feet_ = feet(width, out) if low else {**side("heel", width, None, None), **side("ball", width + .137 * sin(r), .002, 0)}
        key(m, S, {"root": {"flexion": lean}, "thigh": {"flexion": 0, "abduction": 1 if width < .15 else 9, "rotation": 3}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": lean + 2 if low else ankle}, **({} if low else {"toes": {"extension": max(0, lean - ankle)}}), **draft, **body}, FEET if low else {"ball": fl}, hands, A, how,
            points={**feet_, **more.pop("points", {})}, faces=SOLES if low else TOES, free={**LEGW, **({} if low else {"toes": ["extension"]}), **free}, within={"forearm": 30, **({} if low else {"foot": 14, "toes": 25}), **within}, **more)
    def body(lean, x, s, q, ankle=None):  # a place on the straight body
        if ankle is None: return [x, *place(ANKLE, lean, s, q)]
        b = radians(ankle - 2); return [x, *place((.016, 0), lean, s + .0505 * cos(b) - .101 * sin(b), q - .101 * cos(b) - .0505 * sin(b))]
    both = lambda h: {"r": flip(h), "l": list(h)}
    KS = ("low", "q1", "half", "q3", "top")

    # ---- reverse curl: the curl with the palms down all the time
    n = "suspension_reverse_biceps_curl"; A = [0, HIGH, .85]; S = frame(n, 0, .85, (0, 1)); rope = None; E0 = (1.325 + .03, .275)
    for k, b in zip(KS, (4, 35, 65, 94, 120)):
        m = f"{n}_{k}"; c, v = cos(radians(b - 4)), sin(radians(b - 4)); at = lambda t: body(t, .170 - .01 * v, E0[0] + .335 * v, E0[1] + .335 * c + .01)
        lean = -32 if rope is None else root_of(lambda t: far(at(t), A) - rope - GIVE.get(m, 0), -60, 10, m); h = at(lean); rope = rope or far(h, A); SEEN.append((m, round(lean, 1), h))
        lever(m, S, lean, arm(92, 0, 0, b, -150, 0, 4, 4), both(h), A, {"palm": turned(lean, [0, -c, v]), "fore": turned(lean, [0, v, c])}, bone=two("upper_arm", "forearm", turned(lean, [.03, .10, 1])), bones=60, even=True)
    run(n, there(KS, (.3, .75, 1.1, 1.45, 1.85), 2.2, (2.7, 3.15, 3.6, 4.1)), 2.0, A, S)

    # ---- chest fly: the anchor behind, on the balls of the feet; nearly straight arms open out to the sides and close again
    n = "suspension_chest_fly"; A = [0, HIGH, .20]; S = frame(n, 0, .20, (0, -1)); rope = None; KF = ("top", "q1", "half", "q3", "low"); BALL = 14
    for k, o, drop, pro, sup in zip(KF, (4, 22, 40, 57, 72), (-.06, -.08, -.10, -.13, -.16), (8, 3, -3, -8, -12), (-95, -90, -85, -80, -75)):
        m = f"{n}_{k}"; d = unit([sin(radians(o)), drop, cos(radians(o))]); u = unit([sin(radians(o + 7)), drop - .03, cos(radians(o + 7))]); at = lambda t: body(t, .165 + .588 * d[0], 1.325 + .588 * d[1], .588 * d[2] + .02 * (k == "top"), BALL)
        lean = 30 if rope is None else root_of(lambda t: far(at(t), A) - rope - GIVE.get(m, 0), 5, 75, m); h = at(lean); rope = rope or far(h, A); SEEN.append((m, round(lean, 1), h)); f = unit([sin(radians(o - 6)), drop, cos(radians(o - 6))])
        lever(m, S, lean, arm(90 - o * .8, o * .85, 0, 14, sup, 0, 0, pro), both(h), A, {"palm": turned(lean, [-cos(radians(o)), 0, sin(radians(o))]), "fore": turned(lean, f), "ease": .5}, ankle=BALL, bone=two("upper_arm", "forearm", turned(lean, u)), bones=40, within={"forearm": 8}, limits=2, margin=5, even=True)
    run(n, there(KF, (.3, .85, 1.3, 1.75, 2.3), 2.55, (3.05, 3.45, 3.85, 4.35)), 2.42, A, S)

    # ---- clock press: one elbow bends as in a press while the other arm goes out to the side nearly straight; then the other way round
    n = "suspension_clock_press"; A = [0, HIGH, .20]; S = frame(n, 0, .20, (0, -1)); rope = None; PRESS = (((.23, 1.27, .612), None, arm(86, 6, 0, 6, -150, 0, 0, 8)), ((.255, 1.235, .52), [.38, -.35, .9], arm(66, 20, 10, 32, -150, 0, 0, 3)), ((.28, 1.20, .42), [.56, -.60, .64], arm(42, 34, 20, 58, -150, 0, 0, -2)), ((.305, 1.17, .325), [.66, -.72, .22], arm(18, 46, 28, 80, -150, 0, 0, -6)), ((.32, 1.15, .25), [.66, -.72, -.20], arm(-4, 50, 30, 94, -150, 0, 0, -10)))
    for k, v, (hl, el, al) in zip(KF, (0, .3, .58, .82, 1), PRESS):
        m = f"{n}_{k}"; lean = 20 if rope is None else root_of(lambda t: far(body(t, *hl, BALL), A) - rope - GIVE.get(m, 0), 5, 75, m); H = {"l": body(lean, *hl, BALL)}; rope = rope or far(H["l"], A)
        q = unit(el or [.10, -.10, 1]); fl_ = unit([b - c - .275 * w for b, c, w in zip(hl, (.161, 1.325, 0), q)])
        way = lambda o: unit([sin(radians(o)), mix(-.10, -.06, v), cos(radians(o))]); wide = lambda o: body(lean, *add3([.165, 1.325, 0], way(o), .588), BALL)
        if k == "top": H["r"] = flip(H["l"]); hr = {"palm": turned(lean, DOWN), "fore": turned(lean, fl_)}; ar, br = al, {}
        else: o = root_of(lambda o: far(wide(o), A) - rope - GIVE.get(m + "_out", 0), 5, 100, m + " out"); H["r"] = flip(wide(o)); hr = {"palm": turned(lean, [-.35 * (1 - v), v - 1, v]), "fore": turned(lean, way(o - 5)), "ease": .5 * v}; ar = arm(90 - o * .8, o * .85, 0, 12, mix(-150, -80, v), 0, 0, mix(6, -12, v)); br = {"upper_arm_r>forearm_r": flip(turned(lean, way(o + 6)))}; SEEN.append(("   out", round(o)))
        SEEN.append((m, round(lean, 1), H))
        lever(m, S, lean, {**one(al, "l"), **one(ar, "r")}, H, A, {"l": {"palm": turned(lean, DOWN), "fore": turned(lean, fl_)}, "r": hr}, ankle=BALL, bone={**br, **({"upper_arm_l>forearm_l": turned(lean, el)} if el else {})}, bones=40, within={"forearm_r": 10}, limits=2, margin=5, even=k == "top", points={**side("heel", .11, None, None), **side("ball", .12, .002, 0), "hipmid": [0, None, None]})
    other(n, *KF[1:]); half = lambda t, x: [(t, "top"), *[(t + d, k + x, 1) for k, d in (("q1", .5), ("half", .9), ("q3", 1.3))], (t + 1.85, "low" + x), (t + 2.1, "low" + x), *[(t + 2.1 + d, k + x, 1) for k, d in (("q3", .5), ("half", .88), ("q1", 1.26))], (t + 3.85, "top")]
    run(n, [(0, "top"), *half(.3, ""), *half(4.35, "_m")], 2.3, A, S)

    # ---- resisted rotation: facing the anchor and leaning back with straight arms and both hands together; the trunk turns to one side, then to the other, the hips stay in front
    n = "suspension_resisted_rotation"; A = [0, HIGH, 1.10]; S = frame(n, 0, 1.10, (0, 1)); rope = None; HALF = .062
    for k, f in zip(("mid", "q1", "half", "q3", "end"), (0, 7, 16, 28, 40)):
        m = f"{n}_{k}"; psi = f
        def at(t, psi):  # both hands at one distance from the anchor, the longer arm straight
            sh = {x: body(t, s * .165 * cos(radians(f)), 1.325, -s * .165 * sin(radians(f))) for x, s in (("r", -1), ("l", 1))}
            def pair(r): c = body(t, r * sin(radians(psi)), 1.325 - .01, r * cos(radians(psi))); e = square(turned(t, spun(psi, [1, 0, 0])), unit(add3(A, c, -1))); return {"r": add3(c, e, -HALF), "l": add3(c, e, HALF)}
            r = root_of(lambda r: max(far(pair(r)[x], sh[x]) for x in "rl") - .625, .40, .75, m + " arms"); return sh, pair(r)
        lean = -30 if rope is None else None
        for _ in range(12):  # the way of the hands that leaves both arms equally long
            if rope is not None: lean = root_of(lambda t: far(at(t, psi)[1]["l"], A) - rope - GIVE.get(m, 0), -55, 10, m)
            if f: psi = root_of(lambda q: (lambda sh, H: far(sh["r"], H["r"]) - far(sh["l"], H["l"]))(*at(lean, q)), -10, 80, m + " way")
        sh, H = at(lean, psi); rope = rope or far(H["l"], A); draft, bones = reaching(sh, H, lean, turned(lean, [.2, -1, 0]), -110)
        for x, s in (("r", 1), ("l", -1)): draft[f"upper_arm_{x}"] = {"flexion": 88, "abduction": -9 + s * (psi - f), "rotation": 0}
        SEEN.append((m, round(lean, 1), H, {x: round(far(H[x], sh[x]), 3) for x in H}))
        how = {x: {"fore": unit(add3(h, sh[x], -1)) if x == "l" else flip(unit(add3(h, sh[x], -1))), "little": turned(lean, (lambda v: v if x == "l" else flip(v))(spun(psi, [1 if x == "l" else -1, -1.2, 0])))} for x, h in H.items()}
        lever(m, S, lean, draft, H, A, how, width=.12, out=6, body={"root": {"flexion": lean, "rotation": f * .12}, **back(0, f * .85), **NOD(0, f * .06), "scapula_r": {"protraction": 8 + f * .1}, "scapula_l": {"protraction": 8 - f * .1}}, free={"root": ["flexion", "rotation"]}, points={"hipmid": [0, None, None]}, bone={"upper_arm_r>upper_arm_l": turned(lean, spun(f, [1, 0, 0]))}, within={"root": 4, "forearm": 12}, limits=3, margin=6, even=f == 0)
    other(n, "q1", "half", "q3", "end"); half = lambda t, x: [(t, "mid"), *[(t + d, k + x, 1) for k, d in (("q1", .5), ("half", .85), ("q3", 1.2))], (t + 1.7, "end" + x), (t + 1.95, "end" + x), *[(t + 1.95 + d, k + x, 1) for k, d in (("q3", .5), ("half", .85), ("q1", 1.2))], (t + 3.6, "mid")]
    run(n, [(0, "mid"), *half(.3, ""), *half(4.1, "_m")], 2.1, A, S)

    # ---- hip hinge: facing the anchor, the handles at the chest; the hips go back and the flat back tips forward, the arms reach out along the straps
    n = "suspension_assisted_hip_hinge"; A = [0, HIGH, 1.15]; S = frame(n, 0, 1.15, (0, 1)); X = .18
    def hinged(u, v1, tip1, d1): v = radians(v1 * u); d = mix(.8205, d1, u); hip = .0605 + d * cos(v), -d * sin(v); tip = tip1 * u; return hip, tip, place(hip, tip, .5035, 0)
    LONG = .612; end = hinged(1, 12, 74, .811)[2]; rope = far(add3([X, *end], unit([0, .12, 1]), LONG), A)
    for k, u in zip(KS, (0, .28, .54, .78, 1)):
        m = f"{n}_{k}"; hip, tip, sh = hinged(u, 12, 74, .811); SH = both([.165, *sh]); h = on_rope(SH["l"], A, rope + GIVE.get(m, 0), X, mix(.46, LONG, u ** .8)); POLE = turned(tip, [.25, -1, -.1]); draft, bones = reaching(SH, both(h), tip, POLE, -150, mix(0, 6, u)); OVER = {"palm": DOWN, "fore": ahead_of(SH["l"], h, elbow(SH["l"], h, POLE))}; th, kn = leg(hip, (.0605, 0), tip); SEEN.append((m, round(tip), h, hip, sh, round(far(h, SH["l"]), 3)))
        key(m, S, {"root": {"flexion": tip}, **NOD(-tip / 20), "thigh": {"flexion": th, "abduction": 2, "rotation": 4}, "shin": {"flexion": kn}, "foot": {"dorsiflexion": kn - th + tip}, **draft}, FEET, both(h), A, OVER, points={**feet(.115, 6), **side("hipj", None, *hip)}, faces=SOLES, bone={**bones, **two("thigh", "shin", [.03, -cos(radians(th - tip)), sin(radians(th - tip))])}, free={**LEGS3B, "scapula": ["protraction", "upward"]}, within={"shin": 8, "forearm": 30, "scapula": 14}, margin=3, even=True)
    run(n, there(KS, (.4, .95, 1.4, 1.85, 2.45), 2.9, (3.5, 3.95, 4.4, 5.0)), 2.7, A, S)

    # ---- hinge on the right leg: trunk and left leg tip over the right hip together
    n = "suspension_assisted_single_leg_hinge"; A = [0, HIGH, .98]; S = frame(n, 0, .98, (0, 1)); rope = None; r = radians(6); ON = {"heel_r": fl, "ball_r": fl}; X = .17
    for k, u, sw, kl, ft in zip(KS, (0, .28, .54, .78, 1), (24, 15, 5, 1, -1), (46, 50, 24, 9, 5), (8, 4, -10, -16, -18)):
        m = f"{n}_{k}"; hip, tip, sh = hinged(u, 10, 74, .812); SH = both([.165, *sh]); h = [X, 1.13, sh[1] + (LONG ** 2 - (sh[0] - 1.13) ** 2) ** .5] if rope is None else on_rope(SH["l"], A, rope + GIVE.get(m, 0), X, LONG); rope = rope or far(h, A); POLE = turned(tip, [.25, -1, -.1]); draft, bones = reaching(SH, both(h), tip, POLE, -150, mix(0, 6, u)); OVER = {"palm": DOWN, "fore": ahead_of(SH["l"], h, elbow(SH["l"], h, POLE))}; th, kn = leg(hip, (.0605, 0), tip); SEEN.append((m, round(tip), h, hip, sh)); b = radians(tip - sw)
        key(m, S, {"root": {"flexion": tip}, **NOD(-tip / 20), "thigh_r": {"flexion": th, "abduction": -5, "rotation": 4}, "shin_r": {"flexion": kn}, "foot_r": {"dorsiflexion": kn - th + tip}, "thigh_l": {"flexion": sw, "abduction": 0, "rotation": 0}, "shin_l": {"flexion": kl}, "foot_l": {"dorsiflexion": ft}, **draft}, ON, both(h), A, OVER, points={"heel_r": [.002, 0, -.024], "ball_r": [.002 - .137 * sin(r), 0, -.024 + .137 * cos(r)], "hipj_r": [-.0873, *hip], "hipj_l": [None, hip[0], None]}, faces={"sole_r": UP},
            bone={"thigh_r>shin_r": [.08, -cos(radians(th - tip)), sin(radians(th - tip))], "thigh_l>shin_l": [.0, -cos(b), -sin(b)]}, free={**one(LEGS3B, "r"), "thigh_l": ["flexion", "abduction"], "scapula": ["protraction", "upward"]}, within={"shin": 8, "forearm": 6, "scapula": 14, "thigh_l": 8}, margin=3)
    run(n, there(KS, (.4, 1.0, 1.5, 2.0, 2.65), 3.1, (3.75, 4.25, 4.75, 5.4)), 2.85, A, S)

    # ---- chest stretch: the back to the anchor, the right foot in front; the arms rise to the sides and the hips move forward, held, and back
    n = "suspension_chest_stretch"; A = [0, HIGH, -1.10]; S = frame(n, 0, -1.10, (0, -1)); rope = None; TOE = -.17; FRONT = .17; STEP = {"heel_r": fl, "ball_r": fl, "ball_l": fl}; r = radians(6)
    for k, u in (("top", 1), ("low", 0), ("q1", .27), ("half", .52), ("q3", .77)):
        m = f"{n}_{k}"; p = mix(6, 30, u); ank = heel_up(p, TOE); hz = mix(-.055, .08, u); hip = min(.868, .0605 + (.817 ** 2 - (hz - FRONT) ** 2) ** .5, ank[0] + (.819 ** 2 - (hz - ank[1]) ** 2) ** .5), hz; tip = mix(0, -4, u); sh = place(hip, tip, .5035, 0); SH = both([.165, *sh]); x, y = mix(.40, .735, min(1, u * 1.15)), mix(1.02, 1.345, u)
        h = [x, y, sh[1] - .11] if rope is None else None; rope = rope or far(h, A); h = h or [x, y, out_z(A, rope + GIVE.get(m, 0), x, y, 1)]; draft, bones = reaching(SH, both(h), tip, [0, -.5, -1], mix(-20, -75, u), mix(0, -14, u)); tr, kr = leg(hip, (.0605, FRONT), tip); tl, kl = leg(hip, ank, tip); SEEN.append((m, [round(v, 3) for v in (*h, *hip, *sh)], round(far(h, SH["l"]), 3), round(kl)))
        key(m, S, {"root": {"flexion": tip + 2 * u}, **back(-8 * u), **NOD(1.5 * u), "thigh_r": {"flexion": tr, "abduction": 1, "rotation": 3}, "shin_r": {"flexion": kr}, "foot_r": {"dorsiflexion": kr - tr + tip}, "thigh_l": {"flexion": tl, "abduction": 1, "rotation": 3}, "shin_l": {"flexion": kl}, "foot_l": {"dorsiflexion": kl - tl + tip - p}, "toes_l": {"extension": p}, **draft}, STEP, both(h), A, {"palm": [0, 0, 1], "fore": ahead_of(SH["l"], h, elbow(SH["l"], h, [0, -.5, -1])), "ease": .5},
            points={"heel_r": [-.10, 0, FRONT - .024], "ball_r": [-.10 - .137 * sin(r), 0, FRONT - .024 + .137 * cos(r)], "ball_l": [.112, .002, TOE], "heel_l": [.10, None, None], "hipmid": [.024, *hip]}, faces={"sole_r": UP, "toes_l": UP}, bone={**bones, "spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], "thigh_r>shin_r": [-.02, -cos(radians(tr - tip)), sin(radians(tr - tip))]}, free={**LEGS3B, "toes_l": ["extension"]}, within={"shin": 20, "foot": 20, "toes_l": 20, "forearm": 25}, even=False)
    run(n, there(KS, (.4, 1.0, 1.5, 2.0, 2.7), 5.7, (6.4, 6.9, 7.4, 8.0)), 4.2, A, S)

    # ---- inverted row: under the anchor, nearly level on the heels with straight legs; the chest comes up to the hands
    n = "suspension_inverted_row"; HEEL = (.065, -.01); SL = 58; HB = {f"heel_b15bar_{x}": fl for x in "rl"}; A = [0, HIGH, -1.0]; S = frame(n, 0, -1.0, (0, -1)); rope = None; ROWS = ((None, None, arm(90, 2, 0, 4, -85, 0, 0, 8)), ((.19, 1.315, .50), [.25, -.45, .85], arm(64, 9, 0, 36, -85, 0, 0, 3)), ((.205, 1.28, .385), [.34, -.85, .45], arm(38, 14, 0, 64, -85, 0, 0, -3)), ((.22, 1.24, .28), [.38, -.98, -.05], arm(8, 16, 0, 84, -85, 0, 0, -8)), ((.23, 1.215, .195), [.36, -.85, -.42], arm(-18, 16, 0, 94, -85, 0, 0, -13)))
    for k, (q, el, a) in zip(KS, ROWS):
        m = f"{n}_{k}"
        if q is None: lean = -79; sh = [.165, *place(HEEL, lean, 1.325, 0)]; h = add3(sh, unit(add3([.19, *A[1:]], sh, -1)), .60); rope = far(h, A)
        else: at = lambda t: [q[0], *place(HEEL, t, *q[1:])]; lean = root_of(lambda t: far(at(t), A) - rope - GIVE.get(m, 0), -85, -20, m); h = at(lean)
        SEEN.append((m, round(lean, 1), [round(v, 3) for v in h]))
        key(m, S, {"root": {"flexion": lean}, **NOD(1), "thigh": {"flexion": 0, "abduction": 1, "rotation": 3}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": lean + SL}, **a}, HB if k == "low" else {j: PIN for j in HB}, both(h), A, {"palm": turned(lean, IN)}, points=side("heelback", .09, 0, 0), faces={f"sole_{x}": [0, cos(radians(SL)), -sin(radians(SL))] for x in "rl"}, bone={**(two("upper_arm", "forearm", turned(lean, el)) if el else {}), **two("foot", "toes", [.008, .059, .0964])}, spots={f"heelback_{x}": [f"foot_{x}", PLACES[f"heel_b15bar_{x}"]["at"]] for x in "rl"}, free=LEGW, within={"forearm": 30, "foot": 14, "thigh": 6}, even=True)
    again(n, "go", "low", {j: PIN for j in HB})
    run(n, [(0, "low"), *there(("go", *KS[1:]), (.3, .75, 1.1, 1.45, 1.9), 2.25, (2.75, 3.15, 3.55, 4.1))[1:]], 2.05, A, S)

    # ---- hip flexor stretch: the back to the anchor, the left knee on the floor, the left foot in both loops behind; the hips move forward, held, and back
    n = "suspension_half_kneeling_hip_flexor_stretch"; KZ = -.40; RISE = 38; O = [.004, -.004, .046]; AK = (.052 + .40 * sin(radians(RISE)), KZ - .40 * cos(radians(RISE))); A = [.09, HIGH, AK[1] - .16]; S = frame(n, .09, A[2], (0, -1)); FOOT = -24
    for k, at in (("knee", [0, .020, .044]), ("shin", [0, 0, 0])): PLACES[f"b22sus_{k}_l"] = {"joint": "shin_l", "at": at}
    DOWNED = {"heel_r": fl, "ball_r": fl, "b22sus_knee_l": fl}; KEPT = {"heel_r": fl, "ball_r": fl, "b22sus_knee_l": PIN}; ONTHIGH = {"lap_l": ["thigh_r", [.03, -.19, .082]], "lap_r": ["thigh_r", [-.03, -.31, .072]]}; PLACES["b22sus_over_r"] = {"joint": "foot_r", "at": [0, .40, 0]}; KEPT["b22sus_over_r"] = PIN
    for k, u in (("low", 0), ("mid", .5), ("top", 1)):
        m = f"{n}_{k}"; hz = mix(KZ + .005, KZ + .145, u); hip = .052 + (.422 ** 2 - (hz - KZ) ** 2) ** .5, hz; tip = mix(0, -1, u); tl, kl = leg(hip, AK, tip); tr, kr = leg(hip, (.0605, .024), tip); SEEN.append((m, [round(v, 2) for v in (*hip, tl, kl, tr, kr, *AK)]))
        key(m, S, {"root": {"flexion": tip - 4 * u}, **back(3 * u), "thigh_r": {"flexion": tr, "abduction": 2, "rotation": 2}, "shin_r": {"flexion": kr}, "foot_r": {"dorsiflexion": kr - tr + tip}, "thigh_l": {"flexion": tl, "abduction": 0}, "shin_l": {"flexion": kl}, "foot_l": {"dorsiflexion": FOOT}, **one(arm(28, -6, -50, 45, -120, 0, -20), "l"), **one(arm(42, 4, -20, 30, -130, 0, -20), "r")}, DOWNED if k == "low" else KEPT,
            free={**one(LEGS3B, "r"), "thigh_l": LEGS3B["thigh"], "shin_l": ["flexion"], "scapula": ["protraction"]}, soles=80, palms=6, bones=40, within={"root": 3, "forearm": 30, "hand": 45, "scapula": 12, "thigh_l": 12, "thigh_r": 20, "shin": 30}, spots={**ONTHIGH, "kn_l": ["shin_l", [0, 0, 0]], "an_l": ["foot_l", [0, 0, 0]]}, meet={"flat_palm_r>lap_r": [0, 0, 0], "flat_palm_l>lap_l": [0, 0, 0]},
            faces={"sole_r": UP, "palm_face": DOWN, "palm_face_l": [-.3, -1, .1]}, points={"heel_r": [-.095, 0, 0], "ball_r": [-.108, 0, .137], "kn_l": [.09, .052, KZ], "an_l": [.09, *AK], "hipmid": [0, *hip]}, bone={"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], "upper_arm_l>forearm_l": [.10, -.9, .4], "upper_arm_r>forearm_r": [-.3, -.9, .5], "hand_l>middle_01_l": [-.5, -.1, .85], "hand_r>middle_01_r": [.2, -.1, 1]})
    again(n, "go", "low", KEPT); run(n, [(0, "low"), (.5, "go"), (1.3, "mid", 1), (2.1, "top"), (5.1, "top"), (5.9, "mid", 1), (6.7, "go")], 3.6, A, S, feet="l", sling=O, nopin=True)

    # ---- power pull: facing the anchor, leaning back with one handle in the right hand; the right arm grows long while the trunk turns to the left and the left arm sweeps down and back; then the pull back up
    n = "suspension_power_pull"; A = [0, HIGH, 1.0]; S = frame(n, 0, 1.0, (0, 1)); rope = None; KP = ("open", "q3", "half", "q1", "top")
    for k, f, off, pole, ldir, pro in zip(KP, (50, 40, 25, 9, -5), ((0, .03, .612), (-.01, -.01, .51), (-.03, -.055, .395), (-.045, -.095, .29), (-.062, -.12, .195)), ([-.2, -1, 0], [.3, -1, -.1], [.35, -1, -.3], [.35, -1, -.6], [.3, -1, -.8]), ([.70, -.42, -.62], [.93, -.30, -.15], [.88, -.12, .48], [.42, .12, .90], [.06, .30, .95]), (8, 4, -2, -8, -12)):
        m = f"{n}_{k}"; c, s_ = cos(radians(f)), sin(radians(f)); shr, shl = (-.165 * c, 1.325, .165 * s_), (.165 * c, 1.325, -.165 * s_); at = lambda t: body(t, shr[0] + off[0], shr[1] + off[1], shr[2] + off[2])
        lean = -38 if rope is None else root_of(lambda t: far(at(t), A) - rope - GIVE.get(m, 0), -60, 10, m); h = at(lean); rope = rope or far(h, A); SHR = body(lean, *shr); draft, bones = reaching({"r": SHR}, {"r": h}, lean, turned(lean, pole), -85, pro); v = spun(-f, unit(ldir)); o = degrees(atan2(v[0], v[2])); SEEN.append((m, round(lean, 1), h, round(far(h, SHR), 3), "left", round(o)))
        v = spun(-f, flip(turned(-lean, elbow(flip(SHR), flip(h), turned(lean, pole))))); v = flip(v); draft["upper_arm_r"] = {"flexion": degrees(atan2(v[2], -v[1])), "abduction": degrees(atan2(v[0], hypot(v[1], v[2]))), "rotation": 0}
        lever(m, S, lean, {**draft, **one(arm(90 - o * .8, min(o, 95) * .85, 0, 6, -95, 0, 0, mix(6, -8, min(1, max(0, o / 90)))), "l")}, {"r": h}, A, {"palm": turned(lean, IN)}, width=.24, out=10, body={"root": {"flexion": lean, "rotation": f * .28}, **back(0, f * .72), **NOD(0, -f * .05)}, free={"root": ["flexion", "rotation"], "thigh": ["flexion", "abduction", "rotation"]}, points={"hipmid": [0, *body(lean, 0, .8215 * .97, 0)[1:]]},
              bone={**bones, "upper_arm_l>hand_l": turned(lean, unit(ldir)), "upper_arm_r>upper_arm_l": turned(lean, spun(f, [1, 0, 0]))}, within={"root": 4, "forearm_l": 6, "forearm_r": 30}, limits=2, margin=5)
    run(n, there(KP[::-1], (.3, .75, 1.15, 1.55, 2.1), 2.35, (2.85, 3.2, 3.55, 4.0)), 2.22, A, S, hands="r")

    # ---- shoulder press upside down: the hands on the floor, the feet in the loops behind, the hips high; the elbows bend until the head is just above the floor
    n = "suspension_inverted_shoulder_press"; O = [.004, -.004, .046]; A = [0, HIGH, -.85]; S = frame(n, 0, -.85, (0, -1)); rope = hypot(.08, HIGH - .60); ahead = two("hand", "middle_01", [sin(radians(4)), .06, cos(radians(4))]); CROWN = {"crown": ["head", [0, .17, .03]]}
    for k, u, a, el in (("top", 0, None, None), ("q1", .28, (138, 6, 32, -72), [.28, -.80, -.55]), ("half", .55, (126, 8, 58, -76), [.38, -.55, -.72]), ("q3", .8, (112, 9, 80, -80), [.45, -.25, -.85]), ("low", 1, (98, 10, 98, -84), [.48, .0, -.95])):
        m = f"{n}_{k}"; sh = mix(.590, .338, u), mix(-.05, -.015, u); tip = mix(166, 161, u); hip = place(sh, tip, -.5035, 0); ank = None
        z = root_of(lambda z: hypot(hang(A, rope, .08, z) + .046 - hip[0], z + .01 - hip[1]) - .8195, hip[1] - .3, hip[1] - .83, m); ly = hang(A, rope + GIVE.get(m, 0), .08, z); th, kn = leg(hip, (ly + .046, z + .01), tip); SEEN.append((m, [round(v, 3) for v in (*sh, *hip, ly, z)], round(th), round(kn)))
        key(m, S, {"root": {"flexion": tip}, **NOD(1), **(arm(168, 0, -30, 3, -130, 0, -72) if a is None else arm(a[0], a[1], -30, a[2], -130, 0, a[3])), "thigh": {"flexion": th, "abduction": -1}, "shin": {"flexion": kn}, "foot": {"dorsiflexion": -14}}, {"flat_palm": fl if k == "top" else PIN}, points={**side("flat_palm", .215, .009 if a else .006, 0), **side("hipj", None, *hip), **side("loop", .08, ly, z)}, faces=PALMS, bone={**ahead, **(two("upper_arm", "forearm", el) if el else two("upper_arm", "hand", [.10, -1, 0]))}, spots={**sling(O), **CROWN},
            free={"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "foot": ["dorsiflexion"]}, within={"root": 12, "foot": 18, "forearm": 30 if a else 4, "shin": 3}, spread=.04, bones=40, palms=60 if a else 25, limits=2, margin=5 if a else 3, even=True, floor=1.5 if a else .5, sink=3)
    again(n, "go", "top", {"flat_palm": PIN}); run(n, [(0, "top"), *there(("go", "q1", "half", "q3", "low"), (.3, .85, 1.3, 1.75, 2.3), 2.5, (3.05, 3.5, 3.95, 4.5))[1:]], 2.4, A, S, feet="rl", sling=O)

    # ---- jump squat: the handles in front of the chest; down, up off the floor, and a soft landing on bent knees, the straps taut all the time
    n = "suspension_assisted_jump_squat"; A = [0, HIGH, 1.40]; S = frame(n, 0, 1.40, (0, 1)); X = .175; W = .15; rope = far([X, 1.30, .37], A); r = radians(14); TZ = .1085
    STAY = {"heel": fl, "ball_r": PIN, "ball_l": PIN}; TIPS = {"ball_r": PIN, "ball_l": PIN}; AIR = {"b3move_air_a": {"anchor": "b3move_air_b"}, "b3move_air_b": {"anchor": "b3move_air_a"}}; ROUND = feet(W, 14); TIPPED = side("ball", W + .137 * sin(r), .002, TZ)
    def squat(k, tip, hip, up, hold=STAY, p=0, legs=None, **more):
        """hip: height and z of the hip joints; up: height of the hands; p: how far the heels are raised; legs: drafted legs for the time in the air."""
        m = f"{n}_{k}"; ank = (ANKLE[0], 0) if not p else heel_up(p, TZ); th, kn, ft, tt = legs or (*leg(hip, ank, tip), None, p); ft = kn - th + tip - p if ft is None else ft; sh = place(hip, tip, .5035, 0); SH = both([.165, *sh]); h = [X, up, out_z(A, rope + GIVE.get(m, 0), X, up)]; draft, bones = reaching(SH, both(h), tip, turned(tip, [.12, -1, -.3]), -85); q = radians(th - tip); SEEN.append((m, [round(v) for v in (tip, th, kn, ft)], [round(v, 3) for v in (*hip, *h)], round(far(h, SH["l"]), 3)))
        open_ = max(0, sin(q)) * 14
        air = .85 if legs or hold is AIR else 0
        key(m, S, {"root": {"flexion": tip}, "neck": {"flexion": -tip / 5}, "thigh": {"flexion": th, "abduction": 4 + open_, "rotation": 8}, "shin": {"flexion": kn, "rotation": -8 * sin(q)}, "foot": {"dorsiflexion": ft}, "toes": {"extension": tt}, **draft}, hold, both(h), A, {"palm": IN, "fore": ahead_of(SH["l"], h, elbow(SH["l"], h, turned(tip, [.12, -1, -.3]))), "ease": air} if air else {"palm": IN}, points={**({} if legs else ROUND if not p else {**TIPPED, **side("heel", W, None, None)}), "hipmid": [0, *hip]}, faces={} if legs else SOLES if not p else TOES, bone={**bones, **({} if legs or th - tip < 12 else two("thigh", "shin", [.04 + .30 * sin(q), -cos(q), sin(q)]))},
            free={**LEGS3B, "scapula": ["protraction"], **({"toes": ["extension"]} if p else {})}, within={"root": 4, "shin": 2 if legs else 25, **({"thigh": 3, "foot": 2} if legs else {}), "forearm": 35, "scapula": 14, "toes": 15}, margin=3, even=True, **more)
        if hold is None: P[m].pop("hold")
    squat("stand", -2, (.872, .0), 1.30, FEET); again(n, "go", "stand", STAY); again(n, "end", "stand", STAY); again(n, "rest", "stand", FEET)
    for k, *v in (("ease", 2, (.825, -.035), 1.28), ("dip", 6, (.765, -.08), 1.26), ("half", 13, (.655, -.15), 1.25), ("low", 21, (.51, -.215), 1.245)): squat(k, *v)
    again(n, "spring", "low", TIPS); squat("rise", 11, (.705, -.115), 1.25, TIPS); squat("drive", 5, (.865, .022), 1.28, TIPS, p=14); squat("off", 1, (.935, .035), 1.26, AIR, p=38)
    squat("high", 0, (1.045, .045), 1.30, None, legs=(5, 11, -35, 5)); squat("fall", 1, (.945, .025), 1.25, None, legs=(12, 20, -20, 3)); squat("land", 7, (.83, -.016), 1.25); squat("give", 12, (.72, -.10), 1.22)
    run(n, [(0, "stand"), (.3, "go"), (.5, "ease", 1), (.7, "dip", 1), (.97, "half", 1), (1.4, "low"), (1.5, "spring"), (1.76, "rise", 1), (1.88, "drive", 1), (1.97, "off", 1), (2.2, "high", 1), (2.305, "fall", 1), (2.33, "land"), (2.6, "give"), (2.9, "dip", 1), (3.1, "ease", 1), (3.4, "end"), (3.75, "rest")], 2.13, A, S, nopin=True)
