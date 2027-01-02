"""Dumbbell work with one arm or sitting: hammer curl and palm-in press with the right arm, inner curl sitting, Romanian deadlift across the body, and the turn of the forearm lying on the side."""
from copy import deepcopy
from math import cos, radians, sin


def add(L):
    P, G, M = (L[k] for k in ("P", "G", "M"))
    pose, clip = L["pose"], L["clip"]
    FEET, LEGS, ARMS, LEGS3B, UP, BOTH, GRIP, SIT, fingers = (L[k] for k in ("FEET", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "GRIP", "SIT", "fingers")); PIN = {"pin": True}
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    LOOSE = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 12), (2, 18), (3, 10))}
    arm = lambda f, ab, rot, elbow, sup, dev=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev}}
    one = lambda a, x: {f"{j}_{x}": v for j, v in a.items()}
    both = lambda w, x, y, z: {w + "_r": [-x, y, z], w + "_l": [x, y, z]}
    cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    def aim(n, ua, fa, bar, sides="rl", palm=None, **more):
        """Directions with x away from the middle; bar: where the little-finger end of the handle points. The palm follows from forearm and handle, so that the wrist stays straight. The goals of two calls for one pose are put together."""
        h = .2 / sum(v * v for v in bar) ** .5; palm = palm or cross(bar, fa); q = sum(v * v for v in palm) ** .5; palm = [.96 * p / q + 1.4 * h * b for p, b in zip(palm, bar)]  # the handle lies a little across the palm
        g = G.get(n) or {"free": {}, "spread": .015, "bones": 70, "palms": 12, "limits": 1, "margin": 4, "within": {}, "spots": dict(HUBS), "meet": {}, "faces": {}, "bone": {}, **({"even": True} if sides == "rl" else {})}
        for x in sides:
            m = -1 if x == "r" else 1; turn = lambda v: [m * v[0], *v[1:]]; g["free"] |= one(ARMS, x); g["within"][f"hand_{x}"] = 20
            g["bone"] |= {f"upper_arm_{x}>forearm_{x}": turn(ua), f"forearm_{x}>hand_{x}": turn(fa)}; g["faces"]["palm_face" if x == "r" else "palm_face_l"] = turn(palm); g["meet"][f"bar_{x}>hub_{x}"] = [h * v for v in turn(bar)]
        for k, v in more.items(): g[k] = {**g.get(k, {}), **v} if isinstance(v, dict) else v
        G[n] = g
    def run(n, times, mid, bells=BOTH, setup=None, **kw): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in times], mid, bells, loop=True, **({"setup": setup} if setup else {})); M[n].update(kw)
    FREE = ([.20, -1, .0], [.17, -1, .14], [0, -.14, -1]); HAND = {**fingers("r", GRIP), **fingers("l", LOOSE)}  # the empty left arm hangs, the palm to the body

    # ---- hammer curl with the right arm: the palm stays turned in, the upper arm beside the trunk
    n = "one_arm_hammer_curl"
    for k, el, ua, fa, bar in (("low", 8, [.25, -1, .0], [.23, -1, .12], [0, -.12, -1]), ("half", 88, [.21, -1, .09], [.04, .10, 1], [0, -1, .10]), ("top", 128, [.14, -1, .14], [.0, .75, .66], [0, -.66, .75])):
        m = f"{n}_{k}"; pose(m, None, {**HAND, **LEGS, **one(arm(4, 5, 4, el, -85), "r"), **one(arm(2, 5, 0, 8, -85), "l")}, hold=FEET, reach=["thigh"]); aim(m, ua, fa, bar, "r"); aim(m, *FREE, "l")
    run(n, [(0, "low"), (.3, "low"), (.85, "half", 1), (1.4, "top"), (1.7, "top"), (2.4, "half", 1), (3.1, "low")], 1.55, ["r"])

    # ---- press with the right arm, the palm turned in all the way: the elbow starts in front of the trunk; the shoulder rises a little at the top
    n = "one_arm_palm_in_press"
    for k, up, a, ua, fa in (("low", 0, arm(28, 8, 5, 134, -70), [.15, -.92, .40], [.11, .94, .30]), ("half", 1, arm(85, 30, 20, 90, -70), [.50, .0, .86], [-.32, .89, -.33]), ("q3", 4, arm(128, 24, 15, 52, -80), [.40, .74, .52], [-.26, .92, -.28]), ("top", 7, arm(158, 14, 10, 20, -85), [.20, .96, .16], [-.13, 1, -.12])):
        m = f"{n}_{k}"; pose(m, None, {**HAND, **LEGS, **one(a, "r"), **one(arm(2, 5, 0, 8, -85), "l"), "scapula_r": {"elevation": up}}, hold=FEET, reach=["thigh"]); aim(m, ua, fa, [0, -.1 * fa[2], fa[1]], "r", palm=[-1, 0, 0]); aim(m, *FREE, "l")
    run(n, [(0, "low"), (.3, "low"), (.85, "half", 1), (1.25, "q3", 1), (1.7, "top"), (2.1, "top"), (2.6, "q3", 1), (3.05, "half", 1), (3.7, "low")], 1.9, ["r"])

    # ---- inner curl sitting on the end of a flat bench: the arms of the standing one
    n = "seated_inner_biceps_curl"; UPRIGHT = {"root": {"flexion": 1}, "thigh": {"flexion": 86, "abduction": 5, "rotation": 4}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}}
    for k, out, bend, turn, w, a in (("low", 0, 8, 90, .29, arm(2, 8, 0, 8, -85)), ("q1", 38, 46, 48, .27, arm(0, 7, 28, 44, -50, -4)), ("half", 52, 88, 12, .24, arm(0, 8, 46, 86, -20)), ("top", 56, 128, 0, .23, arm(2, 8, 52, 122, -10, -6))):
        o, b, t = map(radians, (out, bend, turn)); h = [sin(o), 0, cos(o)]; F = [h[0] * sin(b) + .02, -cos(b), h[2] * sin(b)]; S = [h[0] * cos(b), sin(b), h[2] * cos(b)]; N = [-cos(o), 0, sin(o)]
        m = f"{n}_{k}"; pose(m, "bar_grip", {**UPRIGHT, **a}, setup="b11sit_flat", hold=SIT, reach=["thigh"])
        if k == "low": aim(m, [w, -1, .0], [w - .03, -1, .10], [0, 0, -1])
        else: aim(m, [w, -1, .0], F, [cos(t) * q - sin(t) * p for p, q in zip(S, N)], palm=[cos(t) * p + sin(t) * q for p, q in zip(S, N)])
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.25, "half", 1), (1.8, "top"), (2.2, "top"), (2.95, "half", 1), (3.5, "q1", 1), (4.1, "low")], 2.0, setup="b11sit_flat")

    # ---- Romanian deadlift across the body: both feet stay flat, the hips go back and stay square, the chest turns to the left and the dumbbell in the right hand comes down in front of the left shin. The handle lies across
    n = "cross_body_romanian_deadlift"
    for k, tip, sh, ft, com, turn, ua, fa, bar in (("top", 0, 6, 2, .065, 0, [.24, -.94, .26], [.20, -.92, .34], [.98, .15, -.19]), ("q1", 26, 21, 5, .06, .45, [.0, -.98, .20], [-.03, -.97, .26], [.98, -.05, -.19]), ("half", 47, 31, 5, .055, .85, [-.28, -.95, .10], [-.31, -.94, .17], [.92, -.32, -.20]), ("low", 63, 36, 4, .05, 1, [-.38, -.92, .05], [-.41, -.90, .13], [.88, -.42, -.21])):
        m = f"{n}_{k}"; t = radians(tip)
        pose(m, None, {**HAND, "root": {"flexion": tip}, "neck": {"flexion": -tip / 8}, "thigh": {"flexion": tip + sh - ft, "abduction": 4, "rotation": 5}, "shin": {"flexion": sh, "rotation": -4}, "foot": {"dorsiflexion": ft}, **one(arm(tip * .9 + 10, -6, 0, 5, -150), "r"), **one(arm(tip * .9, 6, 0, 8, -85), "l")}, hold=FEET if k == "top" else {"heel": PIN, "ball": PIN}, reach=["thigh"])
        aim(m, ua, fa, bar, "r", palm=[0, 0, -1], free={**LEGS3B, "root": ["flexion"], **{f"spine_0{i}": ["rotation"] for i in range(2, 6)}}, within={"root": 5, "shin": 10, "forearm_r": 3}, soles=40, weigh=3, com=[None, com], points={**both("heel", .110, 0, 0), **both("ball", .135, 0, None)}, faces={"sole_r": UP, "sole_l": UP},
            bone={"spine_01>neck_01": [0, cos(t), sin(t)], "upper_arm_l>upper_arm_r": [-1, -.27 * turn, .12 * turn], **{f"{a}_{x}>{b}_{x}": [s * w, -cos(radians(q)), sin(radians(q))] for x, s in (("r", -1), ("l", 1)) for a, b, w, q in (("thigh", "shin", .08, sh - ft), ("shin", "foot", .02, -ft))}})
        aim(m, [.17 + .18 * turn, -1, .03 - .15 * turn], [.14 + .19 * turn, -1, .12 - .17 * turn], [0, 0, -1], "l")  # further out at the bottom, or the dumbbell would meet the hand
    run(n, [(0, "top"), (.3, "top"), (1.0, "q1", 1), (1.6, "half", 1), (2.3, "low"), (2.6, "low"), (3.2, "half", 1), (3.7, "q1", 1), (4.3, "top")], 2.45, ["r"])

    # ---- turning the forearm, lying on the left side: the right upper arm rests along the side, the elbow bent 90 degrees, only the forearm turns. The hand holds the dumbbell at one end of the handle: for pronation the end at the thumb, for supination the end at the little finger, and the longer end is lifted
    OLD = "dumbbell_lying_one_arm_rear_lateral_raise_low"; ALONG = [.971254, .229864, .06188]
    for n, back, off in (("dumbbell_lying_pronation", False, .036), ("dumbbell_lying_supination", True, -.036)):
        KEYS = (("a", 14), ("b", 50), ("c", 88), ("d", 126), ("e", 162))  # how far the forearm is turned from the thumb at the ceiling
        for k, deg in KEYS:
            f = radians(deg); m = f"{n}_{k}"; old = deepcopy(P[OLD]); pose(m, None, {**old["angles"], **one(arm(0, 4, 0, 90, -deg), "r"), "scapula_r": {"protraction": 0}}, setup="b23wgt_side", hold=old["hold"], reach=[])
            g = deepcopy(G[OLD]); thumb, palm = [0, cos(f), -sin(f)], [0, -sin(f), -cos(f)]; palm = [.96 * p - .28 * t for p, t in zip(palm, thumb)]
            g["bone"] |= {"upper_arm_r>forearm_r": [.03, -.10, 1], "forearm_r>hand_r": [1, -.02, .0]}; g["faces"]["palm_face"] = palm; g["meet"]["bar_r>hub_r"] = [-.2 * t for t in thumb]; g["within"] = {**g.get("within", {}), "hand": 12}; G[m] = g
        q = "edcba" if back else "abcde"
        run(n, [(0, q[0]), (.3, q[0]), (.7, q[1], 1), (1.05, q[2], 1), (1.4, q[3], 1), (1.8, q[4]), (2.2, q[4]), (2.7, q[3], 1), (3.15, q[2], 1), (3.6, q[1], 1), (4.1, q[0])], 2.0, [{"joint": "hand_r", "at": [round(p + (.010 + off) * a, 4) for p, a in zip([-.0247, -.0639, .0456], ALONG)], "own": ALONG}], setup="b23wgt_side")
