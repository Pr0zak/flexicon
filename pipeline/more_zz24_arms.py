"""Corrections to hanging dumbbells, made after everything else is defined: it has to be loaded last, hence the name.
Their front ends pointed about 16 degrees outwards and down; the handles now point straight to the front and lie level. Only the arms and hands change, except in the Romanian deadlift and the clean at the end."""
from copy import deepcopy
from math import cos, radians, sin


def add(L):
    P, G, C, ARMS = (L[k] for k in ("P", "G", "C", "ARMS"))
    HANDLE = {f"{k}_{x}": [f"hand_{x}", [m * o[0], *o[1:]]] for x, m in (("r", 1), ("l", -1)) for k, o in (("hub", [-.0247, -.0639, .0456]), ("bar", [.1696, -.0179, .0580]))}
    def level(names, sides="rl"):
        """The handle from back to front and level, the palm to the body; everything else in the pose stays."""
        for n in dict.fromkeys(names):
            if "same" in G[n] or "mirror" in G[n]: continue
            g = G[n] = deepcopy(G[n]); g["spots"] = {**g.get("spots", {}), **{k: v for k, v in HANDLE.items() if k[-1] in sides}}; g["meet"] = {**g.get("meet", {}), **{f"bar_{x}>hub_{x}": [0, 0, -.2] for x in sides}}
            g["faces"] = {**g["faces"], **{k: [s * .96, 0, -.28] for k, x, s in (("palm_face", "r", 1), ("palm_face_l", "l", -1)) if x in sides}}
    def grip(n, ua, fa, bar, sides="rl"):
        """Upper arm, forearm and handle together, x away from the middle; bar: where the little-finger end of the handle points. The palm follows from the two."""
        g = G[n] = deepcopy(G[n]); h = .2 / sum(v * v for v in bar) ** .5
        p = [bar[1] * fa[2] - bar[2] * fa[1], bar[2] * fa[0] - bar[0] * fa[2], bar[0] * fa[1] - bar[1] * fa[0]]; q = sum(v * v for v in p) ** .5; p = [.96 * a / q + 1.4 * h * b for a, b in zip(p, bar)]  # the handle lies a little across the palm
        g |= {"palms": 12, "limits": 1, "margin": 4, "within": {**g.get("within", {}), **{f"hand_{x}": 20 for x in sides}}, "spots": {**g.get("spots", {}), **HANDLE}, "meet": dict(g.get("meet", {})), "bone": dict(g["bone"]), "faces": dict(g["faces"])}
        for x in sides:
            turn = lambda v: [-v[0] if x == "r" else v[0], *v[1:]]
            g["bone"] |= {f"upper_arm_{x}>forearm_{x}": turn(ua), f"forearm_{x}>hand_{x}": turn(fa)}; g["faces"]["palm_face" if x == "r" else "palm_face_l"] = turn(p); g["meet"][f"bar_{x}>hub_{x}"] = [h * v for v in turn(bar)]
    keys = lambda c: [k[1] for k in C[c]["keys"]]

    # ---- arms that hang all the way
    for c in ("bulgarian_split_squat", "dumbbell_step_up", "curtsy_lunge", "dumbbell_walking_lunge"): level(keys(c))
    for c in ("dumbbell_side_bend", "single_leg_calf_raise", "bird_dog_row"): level(keys(c), "r")
    # ---- raises: only the start
    level(["lateral_raise_low"]); level(["leaning_dumbbell_lateral_raise_low"], "r")

    # ---- hammer curl with both arms: as in the alternate hammer curl
    n = "hammer_curl_both"; q = P[n + "_top"]; L["pose"](n + "_half", q.get("base"), {**deepcopy(q["angles"]), "forearm": {"flexion": 88}}, **{k: v for k, v in q.items() if k not in ("base", "angles")}); G[n + "_half"] = deepcopy(G[n + "_top"])
    HANG = ([.25, -1, .0], [.23, -1, .12], [0, -.12, -1])
    for k, a in (("low", HANG), ("half", ([.22, -1, .09], [.04, .10, 1], [0, -1, .10])), ("top", ([.14, -1, .14], [.0, .75, .66], [0, -.66, .75]))): grip(f"{n}_{k}", *a)
    C[n]["keys"] = [(t, f"{n}_{k}", *w) for t, k, *w in ((0, "low"), (.3, "low"), (.85, "half", 1), (1.4, "top"), (1.8, "top"), (2.5, "half", 1), (3.2, "low"))]

    # ---- cross-body curl: the palm stays turned to the body
    n = "cross_body_curl"; grip(n + "_low", *HANG)
    for k, a in (("half", ([.20, -1, .30], [-.40, -.05, 1], [.10, -1, .05])), ("top", ([.26, -.84, .46], [-.66, .52, .56], [-.17, -.73, .66]))): grip(f"{n}_{k}", *HANG, "l"); grip(f"{n}_{k}", *a, "r")

    # ---- incline fly: the palms face each other and up, not down to the feet
    grip("incline_fly_mid", [.75, .66, -.08], [.386, .923, -.15], [-.20, .24, .95]); grip("incline_fly_low", [.99, -.06, .16], [.87, .50, -.05], [-.12, .27, .95])

    # ---- shrug: the arms hang straight down and rise straight up, as far from the hips as before the shoulders rise
    for k, ua, fa in (("low", [.21, -1, .0], [.185, -1, .10]), ("top", [.255, -1, -.05], [.23, -1, .05])): grip("shrug_" + k, ua, fa, [0, 0, -1])

    # ---- two lifts on both feet: the places of the feet and the directions of thighs and shins are given, the weight over the feet, the trunk as drawn
    PIN = {"pin": True}; UP = [0, 1, 0]; both = lambda w, x, y, z: {w + "_r": [-x, y, z], w + "_l": [x, y, z]}
    def lift(m, first, heel, ball, out, tip, sh, ft, com, ua, fa, bar, arm, more={}):
        """Lean of the trunk, bend of the knees, lean of the shins; the thighs follow from the three. out: how far the thighs and the shins lead outwards."""
        L["pose"](m, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 7}, "thigh": {"flexion": tip + sh - ft, "abduction": 4, "rotation": 5}, "shin": {"flexion": sh, "rotation": -4}, "foot": {"dorsiflexion": ft}, **more, "upper_arm": dict(zip(("flexion", "abduction", "rotation"), arm)), "forearm": {"flexion": arm[3]}, "radius": {"supination": -85}},
                  hold=L["FEET"] if first else {"heel": PIN, "ball": PIN}, reach=["thigh"])
        G[m] = {"free": {**ARMS, **L["LEGS3B"], "root": ["flexion"]}, "spread": .015, "bones": 70, "soles": 40, "weigh": 3, "com": [None, com], "within": {"root": 5, "forearm": 3 if arm[3] < 10 else 25, "shin": 10}, "even": True,
                "points": {**both("heel", heel, 0, 0), **both("ball", ball, 0, None)}, "faces": {"sole_r": UP, "sole_l": UP}, "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **{f"{a}_{x}>{b}_{x}": [s * w, -cos(radians(q)), sin(radians(q))] for x, s in (("r", -1), ("l", 1)) for a, b, w, q in (("thigh", "shin", out[0], sh - ft), ("shin", "foot", out[1], -ft))}}}
        grip(m, ua, fa, bar)

    # ---- Romanian deadlift: the hips go back over shins that stay upright, so that the dumbbells come down beside the legs and not in front of them
    n = "romanian_deadlift"
    for k, tip, sh, ft, com, w, z in (("top", 1, 5, 2, .065, .22, .02), ("q1", 22, 15, 1, .06, .24, -.05), ("half", 42, 21, -1, .055, .23, -.15), ("q3", 61, 25, -2, .045, .22, -.24), ("low", 77, 27, -2, .045, .20, -.31)):
        lift(f"zz24_{n}_{k}", k == "top", .110, .135, (.08, .02), tip, sh, ft, com, [w, -1, z], [w - .03, -1, z + .06], [0, 0, -1], (tip * .9, 6, 0, 5))
    C[n]["keys"] = [(t, f"zz24_{n}_{k}", *w) for t, k, *w in ((0, "top"), (.3, "top"), (.9, "q1", 1), (1.4, "half", 1), (1.9, "q3", 1), (2.5, "low"), (2.8, "low"), (3.3, "q3", 1), (3.7, "half", 1), (4.0, "q1", 1), (4.4, "top"))]

    # ---- clean: the feet as wide as the hips; the hips go back at the start and at the end. On the way down the elbows go out to the sides, so that the dumbbells stay close to the body
    n = "dumbbell_clean"; RACK = ([.15, -.72, .70], [.05, 1, -.12], [0, .12, 1])
    for k, tip, sh, ft, com, up, a, arm in (
            ("low", 45, 60, 16, .06, 0, ([.23, -1, .02], [.20, -1, .10], [0, -.05, -1]), (45, 8, 0, 6)), ("hip", 22, 31, 9, .065, 2, ([.23, -1, .0], [.20, -1, .10], [0, -.05, -1]), (20, 8, 0, 6)),
            ("long", 0, 3, 2, .07, 12, ([.25, -1, -.03], [.22, -1, .16], [0, -.16, -1]), (2, 8, 0, 6)), ("pull", 6, 12, 4, .07, 20, ([.66, -.50, -.25], [-.22, -.82, .53], [0, -.42, -.90]), (-15, 40, 0, 92)),
            ("turn", 4, 20, 9, .07, 8, ([.60, -.78, -.02], [-.45, .25, .86], [0, -.97, .25]), (0, 36, 0, 108)), ("catch", 5, 34, 17, .065, 2, RACK, (42, 10, 0, 140)), ("stand", 0, 4, 2, .065, 2, RACK, (42, 10, 0, 140)),
            ("chest", 3, 10, 4, .07, 3, ([.68, -.72, .10], [-.56, .45, .70], [0, -.84, .54]), (10, 40, 0, 120)), ("front", 9, 18, 6, .07, 4, ([.78, -.62, -.04], [-.70, -.14, .70], [0, -.98, -.20]), (5, 48, 0, 88)), ("waist", 16, 24, 8, .07, 3, ([.66, -.74, -.05], [-.42, -.76, .50], [0, -.55, -.84]), (10, 38, 0, 52)),
            ("thigh", 26, 34, 10, .065, 2, ([.38, -.92, .0], [.04, -.97, .24], [0, -.24, -.97]), (25, 18, 0, 18)), ("bend", 37, 48, 13, .065, 1, ([.25, -1, .02], [.20, -1, .12], [0, -.10, -1]), (38, 9, 0, 8))):
        lift(f"zz24_{n}_{k}", k == "low", .100, .128, (.13, -.02), tip, sh, ft, com, *a, arm, {"scapula": {"elevation": up}})
    C[n]["keys"] = [(t, f"zz24_{n}_{k}", *w) for t, k, *w in ((0, "low"), (.4, "low"), (.8, "hip", 1), (1.1, "long", 1), (1.4, "pull", 1), (1.65, "turn", 1), (1.95, "catch"), (2.1, "catch"), (2.6, "stand"), (3.1, "stand"), (3.5, "chest", 1), (3.75, "front", 1), (4.0, "waist", 1), (4.35, "thigh", 1), (4.75, "bend", 1), (5.25, "low"))]
