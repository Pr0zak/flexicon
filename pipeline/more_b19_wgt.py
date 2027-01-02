"""Preacher and standing concentration curl, one-arm incline side raise, side raise to front raise, front raise and pullover, one-arm Romanian deadlift, front squat with raised heels,
superman and dead bug with dumbbells, devil press, bench press with an underhand grip, walking lunge with kettlebells."""
from copy import deepcopy
from math import cos, radians, sin, tan
import more_b2_core, more_b2_prone, more_b9_body, more_b11_dum

def add(L):
    for m in (more_b2_core, more_b2_prone, more_b9_body, more_b11_dum): m.add(L)  # figures here start from poses in these files, which are read later; written twice, they come out the same
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, bench = (L[k] for k in ("pose", "clip", "bench"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, BOTH, GRIP, LIE, SIT, BACK, fingers, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "GRIP", "LIE", "SIT", "BACK", "fingers", "fl")); PIN = {"pin": True}
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}
    LOOSE = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 12), (2, 18), (3, 10))}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    one = lambda a, x: {f"{j}_{x}": v for j, v in a.items()}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    def merge(g, *parts):
        for p in parts:
            for k, v in p.items(): g[k] = {**g[k], **v} if isinstance(v, dict) and k in g else v
        return g
    def aim(r=None, l=None, **more):
        """Goals for the arms, each (upper arm, forearm, palm, where the little-finger end of the handle points), x away from the middle. The handle lies a little across the palm."""
        g = {"free": {}, "spread": .015, "bones": 70, "palms": 12, "limits": 1, "margin": 4, "within": {"hand": 20}, "spots": dict(HUBS), "meet": {}, "faces": {}, "bone": {}, "even": r is l}
        for x, a in (("r", r), ("l", l)):
            if not a: continue
            ua, fa, palm, bar = a; m = -1 if x == "r" else 1; turn = lambda v: [m * v[0], *v[1:]]; g["free"] |= one(ARMS, x)
            h = .2 / sum(v * v for v in bar) ** .5; q = sum(v * v for v in palm) ** .5; palm = [.96 * p / q + 1.4 * h * b for p, b in zip(palm, bar)]
            g["bone"] |= {**({f"upper_arm_{x}>forearm_{x}": turn(ua)} if ua else {}), **({f"forearm_{x}>hand_{x}": turn(fa)} if fa else {})}; g["faces"]["palm_face" if x == "r" else "palm_face_l"] = turn(palm); g["meet"][f"bar_{x}>hub_{x}"] = [h * v for v in turn(bar)]
        return merge(g, more)
    def feet(half, out, tip, com, thigh=None, hips=None, free=True):  # both feet flat, turned out, the trunk tipped forward
        return {"free": {**LEGS3B, "root": ["flexion"]} if free else {}, "soles": 40, "weigh": 2, "com": [None, com], "spots": dict(HIPMID), "faces": dict(SOLES), "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **(both("thigh", "shin", thigh) if thigh else {})},
                "points": {**side("heel", half, 0, 0), **side("ball", half + .137 * sin(radians(out)), 0, .137 * cos(radians(out))), **({"hipmid": [0, hips, None]} if hips else {})}}
    stand = lambda tip, th, sh, ft, ab, rot, twist=-10: {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": twist if sh > 20 else 0}, "foot": {"dorsiflexion": ft}}
    def run(n, times, mid, bells=BOTH, setup=None, nopin=False, **kw): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in times], mid, bells, loop=True, **({"nopin": True} if nopin else {}), **({"setup": setup} if setup else {})); M[n].update(kw)
    bend = lambda y, z: [0, -z, y]  # palms to the middle: the little-finger end of the handle when the forearm points to (y, z)
    REST_L = {"spots": {"lap": ["thigh_l", [.01, -.25, .088]]}, "meet": {"flat_palm_l>lap": [0, 0, 0]}}

    # ---- preacher hammer curl: the seat and the sloped pad of the other preacher curls, the palms stay turned to each other
    n = "preacher_hammer_curl"; bench("b19wgt_seat", .235, .36, .42, .32); DOWN = 36; c, s = cos(radians(DOWN)), sin(radians(DOWN))
    SETUPS["b19wgt_seat"]["props"] += [{"id": "arm_post", "kind": "box", "at": [0, .382, .483], "size": [.05, .763, .05], "finish": "steel", "edge": .005}, {"id": "arm_base", "kind": "box", "at": [0, .02, .52], "size": [.06, .04, .46], "finish": "steel", "edge": .005}]
    SEATED = {"root": {"flexion": 3}, "neck": {"flexion": 2}, "thigh": {"flexion": 89.5, "abduction": 14, "rotation": 6}, "shin": {"flexion": 84}, "foot": {"dorsiflexion": 2}}
    for k, el in (("low", 7), ("q1", 46), ("half", 84), ("top", 124)):
        e = radians(el - DOWN); a = ([.06, -s, c], [.05, sin(e), cos(e)], [-1, 0, 0], bend(sin(e), cos(e)))
        pose(f"{n}_{k}", "bar_grip", {**SEATED, "scapula": {"protraction": 14}, **arm(60, 2, 0, el, -85)}, setup="b19wgt_seat", hold=SIT, reach=["thigh"]); G[f"{n}_{k}"] = aim(a, a, within={"hand": 16, **({"forearm": 4} if el < 20 else {})})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.8, "top"), (2.2, "top"), (3.0, "half", 1), (3.5, "q1", 1), (4.2, "low")], 2.0, setup="b19wgt_seat", slopes=[{"tilt": -DOWN, "size": [.52, .05, .22], "on": ["upper_arm_r", "upper_arm_l"], "along": .165, "press": .006, "post": False}])

    # ---- standing concentration curl: bent forward, the right upper arm hangs straight down and stays there; the left hand rests above the left knee
    n = "standing_concentration_curl"; TIP = 48
    for k, el in (("low", 7), ("q1", 46), ("half", 84), ("top", 122)):
        e = radians(el); f, p = [-.50 * sin(e), -cos(e), .86 * sin(e)], [-.50 * cos(e), sin(e), .86 * cos(e)]  # the elbow points out and back: the forearm comes up in front of the chest
        pose(f"{n}_{k}", None, {**fingers("r", GRIP), **fingers("l", LOOSE), **stand(TIP, 78, 36, 8, 12, 10), **one(arm(TIP, 2, -20, el, -15), "r"), **one(arm(58, 14, -20, 22, -120), "l")}, hold=FEET, reach=["thigh"])
        G[f"{n}_{k}"] = aim(([.03, -1, .03], f, p, [-.86, 0, -.50]), None, **feet(.19, 12, TIP, .09, [.28, -1.35, 1]), within={"hand_r": 14, "hand_l": 50, "root": 5, **({"forearm_r": 4} if k == "low" else {})})
        merge(G[f"{n}_{k}"], REST_L, {"free": one(ARMS, "l"), "faces": {"palm_face_l": [0, -.6, -.8]}, "palms": 10})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.9, "top"), (2.5, "top"), (3.3, "half", 1), (3.8, "q1", 1), (4.5, "low")], 2.2, ["r"])

    # ---- one-arm incline side raise: lying on the left side on a sloped pad, the left upper arm beyond its upper end under the head, the forearm in front of the face, the feet on the floor; seen from its left the figure faces the camera
    n = "one_arm_incline_lateral_raise"; RISE = 42  # the body keeps the same angles throughout: turned to face the camera, leaning onto the pad, the right foot ahead of the left
    BODY = {"root": {"rotation": 90.1, "flexion": -47.7, "side_bend": -.7}, "thigh_l": {"flexion": -11.2, "abduction": 4.3, "rotation": -25}, "shin_l": {"flexion": 25.8, "rotation": 7.2}, "foot_l": {"dorsiflexion": 29.1, "inversion": -22}, "thigh_r": {"flexion": 12.6, "abduction": -18.1, "rotation": 15.6}, "shin_r": {"flexion": 20.4, "rotation": -19.1}, "foot_r": {"dorsiflexion": 12.1, "inversion": 31}, **one(arm(10, 153.9, 27.7, 120.6, -100), "l")}
    d = lambda deg: [0, sin(radians(deg)), -cos(radians(deg))]  # a direction that many degrees up from the way to the head end
    for k, off in (("low", 7), ("q1", 32), ("half", 58), ("top", 86)):  # how far the arm is off the line of the body
        a = d(RISE + 180 - off); q = d(RISE + 90 - off)
        pose(f"{n}_{k}", None, {**fingers("r", GRIP), **fingers("l", LOOSE), **BODY, **one(arm(-8, off - 7, 5, 3, -98, -6, -4), "r")}, hold=FEET, reach=[])
        G[f"{n}_{k}"] = {"free": one(ARMS, "r"), "spread": .03, "bones": 60, "palms": 12, "limits": 1, "margin": 4, "within": {"hand": 20, "forearm": 5}, "spots": dict(HUBS), "meet": {"bar_r>hub_r": [-.2, 0, 0]},
            "faces": {"palm_face": [.96 * v - .28 * w for v, w in zip([-v for v in q], (1, 0, 0))]}, "bone": {"upper_arm_r>forearm_r": a, "forearm_r>hand_r": [v + w * .06 for v, w in zip(a, (1, 0, 0))]}}
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.15, "half", 1), (1.7, "top"), (2.4, "top"), (3.2, "half", 1), (3.7, "q1", 1), (4.4, "low"), (4.8, "low")], 2.05, ["r"], slopes=[{"tilt": -RISE, "size": [.30, .07, .72], "on": ["pelvis", *BACK], "along": .12, "x": .05}])

    # ---- side raise to front raise: out to the sides to shoulder height, level round to the front, down in front of the thighs and back to the sides
    n = "lateral_to_front_raise"
    def level(deg, up=0): f, u = radians(deg), radians(up); v = [cos(f) * cos(u), sin(u), sin(f) * cos(u)]; return v, v, [cos(f) * sin(u), -cos(u), sin(f) * sin(u)], [sin(f), 0, -cos(f)]
    THIGH = ([.13, -1, .26], [.05, -1, .34], [0, -.33, -1], [1, 0, 0])
    for k, a, draft in (("low", ([.23, -1, 0], [.20, -1, .10], [-1, 0, 0], [0, -.1, -1]), arm(2, 4, 0, 8, -85)), ("out", level(6, -42), arm(6, 45, 0, 9, -115)), ("side", level(10, -1), arm(38, 74, 0, 9, -133)), ("sweep1", level(38, -1), arm(58, 50, -12, 8, -138)), ("sweep2", level(64, -1), arm(75, 24, -24, 8, -145)), ("front", level(84, -1), arm(86, 0, -32, 6, -150)),
                        ("down", level(81, -42), arm(46, 2, 0, 8, -150)), ("thigh", THIGH, arm(16, 0, 0, 8, -150)), ("round", ([.16, -1, .14], [.12, -1, .24], [-.7, -.2, -.7], [.7, 0, -.7]), arm(9, 2, 0, 8, -118))):
        pose(f"{n}_{k}", "bar_grip", {**LEGS, **draft}, hold=FEET, reach=["thigh"]); G[f"{n}_{k}"] = aim(a, a, within={"forearm": 5})
    run(n, [(0, "low"), (.3, "low"), (.85, "out", 1), (1.5, "side"), (1.65, "side"), (2.1, "sweep1", 1), (2.5, "sweep2", 1), (3.0, "front"), (3.6, "front"), (4.2, "down", 1), (4.8, "thigh", 1), (5.15, "round", 1), (5.5, "low")], 3.3)

    # ---- both hands on one bar; grip 1 = overhand, -1 = underhand; on = [joint, place in its frame] of the bar's middle
    def onbar(n, draft, half, ua=None, fa=None, palm=None, grip=1, on=None, **more):
        pose(n, "bar_grip", draft, hold={"mid_back": {"prop": "pad"}, **FEET}, reach=["thigh"], setup="long_bench")
        g = {"free": dict(ARMS), "spread": .015, "bones": 40, "palms": 8, "limits": 1, "margin": 4, "even": True, "spots": dict(HUBS), "meet": both("bar", "hub", [.2 * grip, 0, 0]), "bone": {**(both("upper_arm", "forearm", ua) if ua else {}), **(both("forearm", "hand", fa) if fa else {})}, "faces": {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": list(palm)} if palm else {}}
        G[n] = merge(g, {"spots": {"rest": list(on)}, "meet": {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}} if on else {"points": side("hub", half, None, None)}, more)

    # ---- front raise and pullover: along the bench, straight arms; the bar goes in one arc from the thighs over the chest to behind the head
    n = "front_raise_and_pullover"; W = .20; KEYS = [-77, -67, -56, -44, -32, -20, -8, 4, 16, 28, 40, 52, 64, 76, 88]
    for i, back in enumerate(KEYS):
        b = 9 + 8 * max(0, back) / 88; u, v = radians(back), radians(back + b)
        onbar(f"{n}_{i}", {**LIE, **arm(84 + back * .97, 6, -27, b, -152, -18), "scapula": {"elevation": max(0, back) / 9}}, W, ua=[.14, cos(u), -sin(u)], fa=[-.05, cos(v), -sin(v)], bones=32, spread=.06, within={"hand": 14, "forearm": 5})
    N = len(KEYS) - 1; go = [(round(.5 + 2.3 * i / N, 2), str(i), 1) for i in range(1, N)]
    run(n, [(0, "0"), (.3, "0"), *go, (2.95, str(N)), (3.25, str(N)), *[(round(6.2 - t, 2), k, w) for t, k, w in go[::-1]], (5.9, "0")], 3.1, ["bar"], setup="long_bench")

    # ---- one-arm Romanian deadlift: both feet down, one dumbbell in front of the right thigh; the hips go back, hips and shoulders stay level
    n = "single_arm_romanian_deadlift"
    for k, tip, th, sh, ft, z, com, pro in (("top", 1, 9, 11, 3, .195, .08, 0), ("q1", 24, 36, 15, 3, .20, .075, 2), ("half", 46, 61, 17, 2, .175, .07, 4), ("q3", 66, 84, 20, 2, .15, .07, 6), ("low", 82, 106, 26, 3, .15, .075, 8)):
        t = radians(tip); m = f"{n}_{k}"
        pose(m, None, {**fingers("r", GRIP), **fingers("l", LOOSE), **stand(tip, th, sh, ft, 4, 5, -4), "scapula_r": {"protraction": pro}, **one(arm(tip * .9 + 6, -2, 0, 5, -150), "r"), **one(arm(tip * .7, 48, 0, 12, -110), "l")}, hold=FEET, reach=["thigh"])
        G[m] = aim((None, None, [0, 0, -1], [1, 0, 0]), None, **feet(.11, 8, tip, com), within={"root": 5, "forearm_r": 3, "shin": 7})
        merge(G[m], {"points": {"hub_r": [-.155, None, z]}, "free": one(ARMS, "l"), "bone": {"upper_arm_l>forearm_l": [.82, -.57, .05 + .1 * sin(t)], "forearm_l>hand_l": [.86, -.5, .12]}, "faces": {"palm_face_l": [-.5, -.86, 0]}, "within": {"forearm_l": 8}})
    run(n, [(0, "top"), (.3, "top"), (.9, "q1", 1), (1.4, "half", 1), (1.85, "q3", 1), (2.5, "low"), (2.8, "low"), (3.4, "q3", 1), (3.85, "half", 1), (4.3, "q1", 1), (4.9, "top")], 2.65, ["r"])

    # ---- front squat with the heels on a low board: the arms of the front squat on the flat floor, the trunk more upright
    n = "heel_elevated_front_squat"; Y = .035; ON = {"prop": "ledge"}; HA = .168; BA = .211; RAISED = [0, cos(.258), sin(.258)]
    SETUPS["b19wgt_ledge"] = {"props": [{"id": "ledge", "kind": "box", "at": [0, .0125, .083], "size": [.62, .025, .122], "finish": "wood", "edge": .004}, {"id": "step", "kind": "box", "at": [0, .0295, .058], "size": [.62, .009, .072], "finish": "wood", "edge": .003}]}  # two boards, the upper one under the heel, the lower one under the front of it
    def lean(v, t): q, w = cos(radians(t)), sin(radians(t)); return [v[0], v[1] * q - v[2] * w, v[1] * w + v[2] * q]
    ENDS = {"end_r": ["hand_r", [-.1291, -.0886, .0389]], "end_l": ["hand_l", [.1291, -.0886, .0389]], "sh_r": ["upper_arm_r", [0, 0, 0]], "sh_l": ["upper_arm_l", [0, 0, 0]]}
    for k, tip, th, sh, ft, ab, line in (("stand", 2, 20, 32, -2, 14, [.66, -2.8, 1]), ("50", 11, 52, 68, 10, 22, [.42, -1.0, 1]), ("85", 12, 78, 106, 25, 26, [.40, -.42, 1]), ("low", 16, 97, 128, 32, 26, [.40, -.06, 1])):
        x, y, z = lean([-.01, .105, .035], tip); m = f"{n}_{k}"
        pose(m, "bar_grip", {**stand(tip, th, sh, ft, ab, 17, -16), "toes": {"extension": 17}, "upper_arm": {"flexion": 66, "abduction": 4, "rotation": 16}, "forearm": {"flexion": 138}, "radius": {"supination": -56}, "hand": {"deviation": 12}}, hold={"heel": ON, "ball": fl} if k == "stand" else {"heel": PIN, "ball": PIN}, reach=["thigh"], **({"setup": "b19wgt_ledge"} if k == "stand" else {}))
        f = feet(HA, 15, tip, {"stand": .06, "50": .07, "85": .08, "low": .095}[k], line); f["points"] = {**side("heel", HA, Y, 0), **side("ball", BA, 0, .128), "hipmid": [0, None, None]}; f["faces"] = {"sole_r": RAISED, "sole_l": RAISED, "toes_r": UP, "toes_l": UP}
        G[m] = merge({"free": {**ARMS, "toes": ["extension"]}, "within": {"root": 2.5, "forearm": 10, "hand": 32, "radius": 45}, "spread": .03, "bones": 50, "palms": 25, "even": True, "spots": dict(ENDS), "meet": {"end_r>sh_r": [-x, y, z], "end_l>sh_l": [x, y, z]}, "faces": {"palm_face": [1, 0, .28], "palm_face_l": [-1, 0, .28]},
                      "bone": {**both("upper_arm", "forearm", lean([.16, -.40, .90], tip)), **both("forearm", "hand", lean([.05, .78, -.60], tip))}}, f, {"weigh": 5})
    run(n, [(0, "stand"), (.3, "stand"), (.95, "50", 1), (1.5, "85", 1), (2.2, "low"), (2.5, "low"), (3.0, "85", 1), (3.4, "50", 1), (4.0, "stand")], 2.35, setup="b19wgt_ledge")

    # ---- superman with a light dumbbell in each hand, palms down; they lie on the floor first
    n = "dumbbell_superman"; CLOSED = {**fingers("r", GRIP), **fingers("l", GRIP)}; X = .21
    for k in ("low", "leave", "mid", "top"):
        p, g = deepcopy(P["superman_" + k]), deepcopy(G["superman_" + k]); p["angles"] = {**{j: v for j, v in p["angles"].items() if j not in FLAT}, **CLOSED}
        g["points"] = {j: v for j, v in g["points"].items() if "flat_palm" not in j}; P[f"{n}_{k}"] = p
        if k in ("low", "leave"): p["angles"] |= {"root": {"flexion": 88.2}, "neck": {"flexion": 3.5}, **{f"spine_0{i}": {"flexion": -1.3} for i in range(1, 6)}}
        if k in ("mid", "top"):  # less bend in the back than without dumbbells; the arms and the legs go higher
            bow, nod, up, reach = {"mid": (3.6, -1, -6, 172), "top": (5.6, -6, -14, 178)}[k]
            p["angles"] |= {**{f"spine_0{i + 1}": {"flexion": -bow * v} for i, v in enumerate((1, 1, 1, .8, .8))}, "neck": {"flexion": nod}, "thigh": {"flexion": up, "abduction": 3}, "upper_arm": {"flexion": reach, "abduction": 8, "rotation": -20}}
        if k in ("low", "leave"): g["points"] |= side("hub", X, .065, None); p["angles"] |= arm(168, 6, -53, 2, -130, -22, 7)
        G[f"{n}_{k}"] = merge(g, {"spots": HUBS, "meet": both("bar", "hub", [.2, 0, 0]), "faces": {"palm_face": [-.28, -.96, 0], "palm_face_l": [.28, -.96, 0]}, "palms": 12, "within": {"hand": 25}, "bone": both("upper_arm", "hand", [.22 if k in ("mid", "top") else .10, {"mid": .22, "top": .48}.get(k, .03), 1])})
    C[n] = {**C["superman"], "keys": [(t, n + k[len("superman"):], *w) for t, k, *w in C["superman"]["keys"]]}; M[n] = {"mid": M["superman"]["mid"], "bells": BOTH}

    # ---- dead bug with a dumbbell in each hand: the right arm and the left leg, then the other two
    n = "weighted_dead_bug"; flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    STILL = ([.06, 1, 0], [.02, 1, .0], [-1, 0, 0], [0, 0, 1])
    for k, old, up in (("low", "low", 90), ("r_mid", "r_mid", 48), ("r", "r", 9)):
        u = radians(up); p = deepcopy(P["dead_bug_" + old]); p["angles"] = {**{j: v for j, v in p["angles"].items() if j not in FLAT}, **CLOSED}; P[f"{n}_{k}"] = p
        G[f"{n}_{k}"] = aim(STILL if k == "low" else ([.10, sin(u), -cos(u)], [.06, sin(u), -cos(u)], [-1, 0, 0], bend(sin(u), -cos(u))), STILL, within={"forearm": 4})
    for k in ("r_mid", "r"): P[f"{n}_{k.replace('r', 'l', 1)}"] = {**P[f"{n}_{k}"], "angles": {flip(j): v for j, v in P[f"{n}_{k}"]["angles"].items()}}; G[f"{n}_{k.replace('r', 'l', 1)}"] = {"mirror": f"{n}_{k}"}
    C[n] = {**C["dead_bug"], "keys": [(t, n + k[len("dead_bug"):], *w) for t, k, *w in C["dead_bug"]["keys"]]}; M[n] = {"mid": M["dead_bug"]["mid"], "bells": BOTH}

    # ---- bench press with an underhand grip: palms towards the face, the elbows near the trunk, the bar touches low on the chest
    n = "reverse_grip_bench_press"; W = .25; Y0, Z0 = -.085, .182
    for k, pro, a, at, ua, fa in (("low", -8, arm(-14, 30, 30, 104, -18), (0, 0), [.58, -.33, .74], [.02, 1, .0]), ("q1", -5, arm(12, 28, 30, 92, -18), (.10, -.035), [.50, .0, .86], None), ("half", -2, arm(36, 22, 30, 74, -18), (.20, -.07), [.44, .42, .78], None), ("q3", 0, arm(56, 14, 30, 52, -18), (.285, -.092), [.34, .76, .54], None),
                                  ("q4", 1, arm(70, 8, 30, 30, -18), (.35, -.105), [.24, 1, .30], None), ("top", 2, arm(86, 2, 30, 5, -18), None, [.12, 1, .06], [.10, 1, .04])):
        onbar(f"{n}_{k}", {**LIE, "scapula": {"protraction": pro}, **a, "hand": {"flexion": -18, "deviation": -8}}, W, ua, fa, [-.28, .40, -.88], -1, at and ["spine_05", [0, Y0 - at[1], Z0 + at[0]]], palms=10, bones=40 if k == "top" else 14, within={"hand": 14, **({"forearm": 5} if k == "top" else {})})
    run(n, [(0, "top"), (.3, "top"), (.7, "q4", 1), (.97, "q3", 1), (1.3, "half", 1), (1.63, "q1", 1), (2.05, "low"), (2.3, "low"), (2.7, "q1", 1), (3.05, "half", 1), (3.35, "q3", 1), (3.6, "q4", 1), (4.0, "top")], 2.2, ["bar"], setup="long_bench")

    # ---- walking lunge: the steps of the one with dumbbells, a kettlebell in each hand
    n, old = "kettlebell_walking_lunge", "dumbbell_walking_lunge"; new = lambda k: n + k[len(old):]
    for k in [k for k in P if k.startswith(old + "_")]:
        g = P[new(k)] = dict(P[k]); g = G[new(k)] = deepcopy(G[k])
        for w in ("same", "mirror"):
            if w in g: g[w] = new(g[w])
        if "like" in g: g["like"] = [new(g["like"][0]), g["like"][1]]
        for w, v in g.get("bone", {}).items():  # a kettlebell is wider than a dumbbell: the arms hang a little further out
            if w[:9] == "upper_arm" or w[:7] == "forearm": g["bone"][w] = [(1 if v[0] > 0 else -1) * (abs(v[0]) * .6 + .19), *v[1:]]
    C[n] = {**C[old], "keys": [(t, new(k), *w) for t, k, *w in C[old]["keys"]]}; M[n] = {**M[old], "bells": ["kettle_r", "kettle_l"], "ball": "down"}

    # ---- devil press: a push-up on two dumbbells, the feet jump in outside them, the dumbbells swing back between the legs and go up overhead in one pull; down the same way
    # The push-up and the jumps are those of the man maker with the dumbbells closer together and the feet wider apart.
    n, old = "devil_press", "man_maker"; X, Z, W, B = .20, .45, .225, .27; new = lambda k: n + k[len(old):]
    WIDER = {"squat": B, "air_0": B, "air_a": .265, "air_b": .26, "air_m": .255, "air_c": .25}
    for k in ("plank", "near", "half", "low", "squat", "leave", "up", "set", "land", "plank_go", "air_0", "air_a", "air_b", "air_m", "air_c"):
        P[f"{n}_{k}"] = deepcopy(P[f"{old}_{k}"]); g = G[f"{n}_{k}"] = deepcopy(G[f"{old}_{k}"])
        if "same" in g: g["same"] = new(g["same"]); continue
        if "like" in g: g["like"] = [new(g["like"][0]), g["like"][1]]
        for w, x in {"handle": X, "end": X, "heel": W, "knee": .25, **({"ball": WIDER[k]} if k in WIDER else {})}.items():
            for s, m in (("r", -1), ("l", 1)):
                if f"{w}_{s}" in g["points"]: g["points"][f"{w}_{s}"][0] = m * x
    for k, ab in (("squat", 30), ("air_0", 27)): P[f"{n}_{k}"]["angles"]["thigh"]["abduction"] = ab
    for s in "rl": G[f"{n}_near"]["points"][f"ball_{s}"][1] = .03
    g = G[f"{n}_plank_go"] = deepcopy(G[f"{n}_near"])  # the moment the feet let go of the floor, and just before they land
    for s in "rl": g["points"][f"ball_{s}"][1:] = [.022, -.78]
    for k in ("leave", "air_0", "air_a", "air_b", "air_m", "air_c", "near"): P[f"{n}_{k}"]["hold"] = {"palm_r": PIN, "palm_l": PIN}  # one place on each hand: two would tip the whole body by the small errors between them
    P[f"{n}_plank_go"] = deepcopy(P[f"{n}_near"])
    STOOD = P[f"{n}_up"]["hold"]
    IN = [-1, 0, 0]
    for k, tip, th, sh, ft, ab, line, hips, hub, ua, fa, a, com in (
        ("lift", 64, 122, 86, 28, 28, [.42, -.45, 1], .62, (.135, .25, .27), None, None, arm(54, -12, 5, 8, -100), .09),
        ("back", 62, 94, 48, 16, 24, [.34, -.95, 1], .72, (.084, .37, .07), None, None, arm(42, -12, -12, 9, -80), .085),
        ("pass", 44, 68, 36, 12, 22, [.36, -1.4, 1], .80, (.096, .52, .30), None, None, arm(40, -13, -10, 8, -88), .08),
        ("hip", 24, 40, 26, 10, 18, [.33, -2.2, 1], .86, (.092, None, .30), None, None, arm(32, -13, -9, 8, -88), .08),
        ("pull", 1, 6, 6, 2, 15, None, None, None, [.40, -.92, .05], [-.12, .25, 1], arm(6, 13, -7, 90, -65), .075),
        ("turn", 1, 6, 6, 2, 15, None, None, None, [.42, -.10, .90], [-.04, 1, .06], arm(86, 14, -8, 80, -62), .075),
        ("top", 1, 5, 4, 1, 15, None, None, None, [.14, 1, .04], [.03, 1, .0], arm(174, 3, -24, 5, -56), .075)):
        m = f"{n}_{k}"; pose(m, "bar_grip", {**stand(tip, th, sh, ft, ab, 16, -12), "scapula": {"elevation": 8 if k == "top" else 0}, **a}, hold=STOOD, reach=["thigh"])
        down = {"lift": [0, -.25, -1], "back": [0, .25, -.97], "pass": [0, 0, -1], "hip": [0, -.25, -1]}.get(k)
        r = (ua, fa, IN, down or bend(*fa[1:])); q = feet(W, 19, tip, com, line, hips); q["points"] |= {**side("ball", B, 0, .1315), **(side("hub", *hub) if hub else {})}
        G[m] = merge(aim(r, r), q, {"bones": 50, "limits": 1, "margin": 4, "within": {"root": 8, "forearm": 6 if hub or k == "top" else 20, "hand": 25, "upper_arm": 30, "radius": 30}, "points": side("knee", {"back": .29, "pass": .28}.get(k, .265), None, None) if hub else {}, "weigh": 3})
    BACKOUT = [("leave",), ("air_0", 1), ("air_a", 1), ("air_b", 1), ("air_m", 1), ("air_c", 1), ("near", 1), ("plank_go", 1), ("land",)]
    run(n, [(0, "set"), (.1, "set"), *[(t, *k) for t, k in zip((.3, .38, .49, .61, .70, .79, .92, .965, 1.0), BACKOUT)], (1.15, "plank"), (1.6, "half", 1), (2.05, "low"), (2.2, "low"), (2.65, "half", 1), (3.1, "plank"), (3.2, "plank_go"), (3.34, "air_c", 1), (3.46, "air_m", 1), (3.54, "air_b", 1), (3.62, "air_a", 1), (3.7, "air_0", 1), (3.8, "squat"), (3.95, "squat"), (4.05, "up"),
            (4.4, "lift", 1), (4.8, "back"), (4.98, "pass", 1), (5.14, "hip", 1), (5.37, "pull", 1), (5.58, "turn", 1), (5.95, "top"), (6.6, "top"), (7.05, "turn", 1), (7.35, "pull", 1), (7.62, "hip", 1), (7.84, "pass", 1), (8.1, "back"), (8.55, "lift", 1), (9.0, "set"), (9.2, "set")], 6.3, nopin=True)
