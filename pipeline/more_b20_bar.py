"""Barbell: Bradford press, Yates row, curls with a wide and a close grip, Jefferson curl, snatch-grip high pull, hang snatch, split jerk and pause squat; Kroc row with a dumbbell; kettlebell incline press and goblet curl."""
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, back, NOD, S = (L[k] for k in ("pose", "clip", "back", "NOD", "S"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, GRIP, SIT, LEAN, fingers, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "GRIP", "SIT", "LEAN", "fingers", "fl")); PIN = {"pin": True}
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    box = lambda i, at, size, edge=.005, finish="steel": {"id": i, "kind": "box", "at": at, "size": size, "finish": finish, "edge": edge}
    def run(n, keys, mid, bells=("bar",), setup=None, **kw): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True, **({"setup": setup} if setup else {})); M[n].update(kw)

    def key(n, draft, *parts, hold=FEET, setup=None, base="bar_grip", **more):
        """A pose and its goals; each of `parts` is a piece of the goals (arms, legs), put together here."""
        pose(n, base, draft, hold=hold, reach=["thigh"] if {"heel", "ball"} <= hold.keys() else [], **({"setup": setup} if setup else {}))
        g = {"spread": .03, "limits": 1, "margin": 4, "even": True}
        for p in (*parts, more):
            for k, v in p.items(): g[k] = {**g[k], **v} if isinstance(v, dict) and k in g else v
        G[n] = g
    def toward(ua=None, fa=None, palm=None):  # where upper arm, forearm and palm point
        return {"free": dict(ARMS), "bone": {**(both("upper_arm", "forearm", ua) if ua else {}), **(both("forearm", "hand", fa) if fa else {})}, "faces": {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": list(palm)} if palm else {}}
    def onbar(half, grip=1, on=None, at=(None, None)):  # both hands on one bar; grip 1 = overhand, -1 = underhand; on = [joint, place in its frame] of the bar's middle
        g = {"free": dict(ARMS), "spots": dict(HUBS), "meet": both("bar", "hub", [.2 * grip, 0, 0])}
        if on: g["spots"]["rest"] = list(on); g["meet"] |= {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}
        else: g["points"] = side("hub", half, *at)
        return g
    def feet(half, out, tip, com, thigh=None, knee=None, hips=None, heel=0, y=0):  # both feet `y` metres up, turned out, the heels `heel` metres higher, the trunk tipped forward
        d = (.137 ** 2 - heel ** 2) ** .5; o = radians(out)
        return {"free": {**LEGS3B, "root": ["flexion"], **({"toes": ["extension"]} if heel else {})}, "soles": 40, "weigh": 2, "bones": 60, "com": [None, com], "spots": dict(HIPMID), "faces": {"toes_r": UP, "toes_l": UP} if heel else dict(SOLES), "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **(both("thigh", "shin", thigh) if thigh else {})},
                "points": {**side("heel", half + (.137 - d) * sin(o), y + heel, (.137 - d) * cos(o)), **side("ball", half + .137 * sin(o), y, .137 * cos(o)), **(side("knee", knee[0], None, knee[1]) if knee else {}), **({"hipmid": [0, hips, None]} if hips else {})}}
    def stand(tip, th, sh, ft, ab, rot, twist=-10): return {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": twist if sh > 20 else 0}, "foot": {"dorsiflexion": ft}}
    EASY = {"thigh": {"flexion": 4, "abduction": 6, "rotation": 7}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 1}}

    # ---- Bradford press: from the front of the shoulders just over the head and down behind it, and back over the head to the front; the elbows never straighten
    n = "bradford_press"; W = .31
    for k, nod, up, at, a, ua, fa in (("front", -4, 4, (.14, .112), arm(28, 20, 12, 126, -150), [.52, -.84, .26], [.02, 1, .06]), ("f1", -10, 4, (.25, .170), arm(46, 36, 32, 116, -150), [.72, -.36, .56], None), ("f2", -10, 4, (.36, .172), arm(62, 54, 48, 98, -150), [.80, .04, .56], None),
                                      ("f3", -6, 5, (.45, .13), arm(62, 76, 62, 82, -150), [.82, .30, .42], None), ("over", 0, 5, (.495, .02), arm(40, 98, 74, 72, -149, -2, -20), [.84, .46, .16], None), ("b3", 3, 4, (.46, -.085), arm(8, 112, 82, 72, -146, -2, -30), [.86, .40, -.10], None),
                                      ("b2", 3, 3, (.36, -.118), arm(2, 94, 85, 90, -142, 0, -35), [.27, .02, -.06], None), ("b1", 3, 2, (.25, -.115), arm(0, 76, 85, 104, -138, 0, -45), [.26, -.08, -.06], None), ("behind", 2, 2, (.150, -.078), arm(-5, 42, 85, 112, -126, 0, -58), [.64, -.72, -.14], [.06, 1, -.05])):
        key(f"{n}_{k}", {**EASY, "neck": {"flexion": nod}, "scapula": {"elevation": up, "protraction": -6 if at[1] < 0 else 0}, **a}, onbar(W, on=["spine_05", [0, *at]]), toward(ua, fa), bones=25, spread=.02, margin=6, within={"hand": 40})
    OVER = [("f1", .32), ("f2", .24), ("f3", .24), ("over", .28), ("b3", .28), ("b2", .24), ("b1", .24)]; keys = [(0, "front"), (.3, "front")]; t = .3
    for k, d in OVER: t += d; keys.append((round(t, 2), k, 1))
    t += .35; keys += [(round(t, 2), "behind"), (round(t + .25, 2), "behind")]; middle = t + .12; t += .25
    for k, d in OVER[::-1]: t += d; keys.append((round(t, 2), k, 1))
    run(n, keys + [(round(t + .4, 2), "front")], round(middle, 2))

    # ---- Yates row: as the underhand row, the trunk only leaning, so the bar starts in front of the thighs and the way to the belly is short
    n = "yates_row"; W = .22; TIP = 27
    for k, pro, at, on, a, ua, fa in (("low", 7, (None, .185), None, arm(28, 2, 0, 6, -14), None, None), ("q1", 3, None, None, arm(14, 5, 2, 32, -14), [.15, -1, -.12], [.06, -1, .42]), ("half", -3, None, None, arm(-4, 7, 4, 56, -14), [.20, -.90, -.38], [.05, -1, .50]),
                                      ("q3", -8, None, None, arm(-20, 8, 6, 74, -14), [.23, -.76, -.62], [.04, -1, .55]), ("top", -12, None, ["pelvis", [0, .105, .178]], arm(-34, 9, 8, 88, -14), [.24, -.52, -.84], [.03, -.9, .55])):
        key(f"{n}_{k}", {**stand(TIP, 40, 20, 6, 6, 7), "neck": {"flexion": -8}, "scapula": {"protraction": pro}, **a}, onbar(W, -1, on=on, at=at or (None, None)), toward(ua, fa, [0, 0, 1] if k == "low" else None), feet(.14, 10, TIP, .07), palms=8, bones=40, within={"root": 1.5, "shin": 12, **({"forearm": 3} if k == "low" else {})})
    run(n, [(0, "low"), (.3, "low"), (.6, "q1", 1), (.82, "half", 1), (1.05, "q3", 1), (1.4, "top"), (1.8, "top"), (2.25, "q3", 1), (2.55, "half", 1), (2.85, "q1", 1), (3.3, "low")], 1.6)

    # ---- curls with the hands far apart and close together
    CURL = [(0, "low"), (.3, "low"), (.58, "q1", 1), (.8, "q2", 1), (1.0, "half", 1), (1.22, "q3", 1), (1.6, "top"), (1.95, "top"), (2.4, "q3", 1), (2.7, "half", 1), (3.0, "q2", 1), (3.3, "q1", 1), (3.8, "low")]
    n = "wide_grip_barbell_curl"; W = .30
    key(n + "_low", {**EASY, **arm(4, 3, 2, 8, -14, -6)}, onbar(W, -1), toward([.14, -1, .05], [.24, -1, .135], [0, 0, 1]), palms=12, bones=40, spread=.015)
    for m, bend in (("q1", 30), ("q2", 58), ("half", 84), ("q3", 108), ("top", 125)):
        a = radians(bend + (8 if bend > 100 else -2)); key(f"{n}_{m}", {**EASY, **arm(5 + bend / 25, 4, 4, bend, -14)}, onbar(W, -1), toward([.16, -1, .10 if bend > 100 else .07], [.22, -cos(a), sin(a)], [0, sin(a), cos(a)]), palms=12, bones=40, spread=.015)
    run(n, CURL, 1.8)
    n = "close_grip_barbell_curl"; W = .175  # the bar is led along an arc round the elbows: the wrists are near the end of their range and would find other ways
    for m, turn in (("low", 33), ("q0", 38), ("q1", 46), ("q2", 62), ("half", 86), ("q3", 112), ("top", 122)):
        a = radians(turn); key(f"{n}_{m}", {**EASY, **arm(6 + turn / 25, 2, -4, turn - 8, 0, -18)}, onbar(W, -1, on=["spine_05", [0, -.19 - .30 * cos(a), .045 + .30 * sin(a)]]), toward([.18 if turn < 40 else .14, -1, .20] if turn < 100 else [.19, -1, .27]), bones=25, spread=.03, margin=2, within={"upper_arm": 14, "forearm": 20, "hand": 20, "radius": 12})
    run(n, [*CURL[:2], (.44, "q0", 1), *CURL[2:-1], (3.53, "q0", 1), CURL[-1]], 1.8)

    # ---- pause squat: the back squat a little deeper, and at the bottom the figure stays still
    n = "pause_squat"; RACK = {**arm(-13.4, 20.6, 89.1, 109.8, -96.9, 8.1, -102), "scapula": {"protraction": -8}}
    for k, tip, leg, line in (("stand", 4, (8, 4, 2, 10, 18), None), ("25", 11, (34, 32, 12, 18, 18), [.9, -3.3, 1]), ("50", 22, (69, 58, 18, 22, 18), [.58, -1.0, 1]), ("85", 33, (100, 96, 31, 26, 18), [.55, -.40, 1]), ("low", 38, (126, 126, 37, 24, 18), [.56, .08, 1])):
        key(f"{n}_{k}", {**stand(tip, *leg, twist=-14), "neck": {"flexion": -tip / 3}, **RACK}, feet(.155, 12.5, tip, .10, line), within={"root": 1}, weigh=3, margin=3)
    run(n, [(0, "stand"), (.3, "stand"), (.65, "25", 1), (.98, "50", 1), (1.5, "85", 1), (2.2, "low"), (4.7, "low"), (5.1, "85", 1), (5.4, "50", 1), (5.65, "25", 1), (6.05, "stand")], 3.5)

    # ---- Kroc row: both feet down, the right one behind, the left hand on a pad at hip height; the right arm rows a dumbbell, hips and trunk help a little
    n = "kroc_row"; H = .66; HX, HZ, ON0 = .20, .40, .859; SETUPS["b20bar_rest"] = {"props": [box("pad", [HX, H - .035, HZ + ON0 + .20], [.28, .07, .50], .02, "rubber"), *(box(f"leg_{i}", [HX, (H - .07) / 2, HZ + ON0 + z], [.05, H - .07, .05]) for i, z in (("a", .04), ("b", .36))), *(box(f"foot_{i}", [HX, .02, HZ + ON0 + z], [.34, .04, .06]) for i, z in (("a", .04), ("b", .36)))]}
    one = lambda a, x: {f"{j}_{x}": v for j, v in a.items()}; ON = {"heel": PIN, "ball": PIN, "flat_palm_l": PIN}
    STEP = {"heel_r": [-.13, 0, -.30], "ball_r": [-.142, 0, -.1635], "heel_l": [.11, 0, 0], "ball_l": [.13, 0, .1355]}
    for k, tip, pro, a, ua, fa in (("low", 53, 12, arm(50, 2, 0, 4, -85), [-.06, -1, .02], [0, -1, .03]), ("q1", 51, 6, arm(28, 5, 0, 32, -85), [-.16, -1, -.28], [.0, -1, .20]), ("half", 49, -1, arm(6, 7, 0, 60, -85), [-.28, -.80, -.62], [-.04, -1, .22]), ("q3", 47.5, -7, arm(-14, 9, 0, 80, -85), [-.36, -.40, -.9], [-.08, -1, .20]), ("top", 47, -12, arm(-30, 10, 0, 94, -85), [-.44, -.05, -1], [-.10, -1, .16])):
        key(f"{n}_{k}", {**fingers("r", GRIP), **fingers("l", FLAT), "root": {"flexion": tip}, "neck": {"flexion": -8}, **one({"thigh": {"flexion": tip - 6, "abduction": 5, "rotation": 10}, "shin": {"flexion": 20}, "foot": {"dorsiflexion": 20}}, "r"), **one({"thigh": {"flexion": tip + 32, "abduction": 4, "rotation": 6}, "shin": {"flexion": 32}, "foot": {"dorsiflexion": 2}}, "l"),
             "scapula_r": {"protraction": pro}, **one(a, "r"), **one(arm(60, 8, -20, 8, -130, 0, -76), "l")}, base=None, hold={**FEET, "flat_palm_l": {"prop": "pad"}} if k == "low" else ON, setup="b20bar_rest" if k == "low" else None, even=False,
            free={**ARMS, **LEGS3B, "root": ["flexion", "side_bend", "rotation"]}, within={"root": 4, "shin": 14, "thigh": 25, "foot": 25, "forearm_l": 8, "upper_arm_r": 30}, bones=50, palms=25, soles=40, weigh=2, com=[.0, .02], spots=HUBS, meet={"bar_r>hub_r": [0, 0, -.2]},
            points={**STEP, "flat_palm_l": [HX, H, HZ + .02]}, faces={**SOLES, "palm_face": [1, 0, 0], "palm_face_l": [0, -1, 0]}, bone={"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], "upper_arm_r>forearm_r": ua, "forearm_r>hand_r": fa})
    run(n, [(0, "low"), (.3, "low"), (.56, "q1", 1), (.76, "half", 1), (.96, "q3", 1), (1.25, "top"), (1.5, "top"), (1.95, "q3", 1), (2.25, "half", 1), (2.55, "q1", 1), (3.0, "low")], 1.38, ["r"], setup="b20bar_rest")

    # ---- incline press with kettlebells: the sloped bench of the incline press, the kettlebells on the backs of the forearms, palms towards each other
    n = "kettlebell_incline_bench_press"; SLOPED = {"root": {"flexion": -57}, "neck": {"flexion": -.2}, "thigh": {"flexion": 35, "abduction": 14, "rotation": 8}, "shin": {"flexion": 98}, "foot": {"dorsiflexion": 0}}
    for k, pro, a, ua, fa in (("low", -10, arm(16, 30, 0, 104, -80), [.56, -.84, .36], [.04, 1, .0]), ("q1", -6, arm(42, 32, 0, 92, -80), [.66, -.34, .68], [.02, 1, .0]), ("half", -2, arm(76, 26, 0, 72, -80), [.58, .22, .76], [.01, 1, .0]), ("q3", 1, arm(108, 12, 0, 42, -80), [.40, .76, .48], [.01, 1, .0]), ("top", 3, arm(134, -2, 0, 5, -80), [.17, 1, .03], [.06, 1, .01])):
        key(f"{n}_{k}", {**SLOPED, "scapula": {"protraction": pro}, **a}, toward(ua, fa, [-1, 0, .1]), hold=SIT, bones=40, palms=20, within={"hand": 12}, setup="seat")
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.05, "half", 1), (1.4, "q3", 1), (1.85, "top"), (2.3, "top"), (2.8, "q3", 1), (3.2, "half", 1), (3.55, "q1", 1), (4.0, "low")], 2.1, ["kettle_r", "kettle_l"], setup="seat", ball="forearm", slopes=[{**LEAN[0], "tilt": -43}])

    # ---- goblet curl: both hands on the sides of one kettlebell's handle; it hangs in front of the thighs and comes up to the chest, the elbows stay at the sides
    n = "kettlebell_goblet_curl"; W = .077
    for k, bend, up, dev in (("low", 14, 14, -18), ("q1", 38, 9, -14), ("half", 66, 6, -6), ("q3", 96, 6, 6), ("top", 124, 8, 18)):
        a = radians(bend + up); key(f"{n}_{k}", {**EASY, **arm(up, 2, -18, bend, -70, dev)}, toward([.04, -1, sin(radians(up))], [-.45, -cos(a), sin(a)], [-1, .1 * cos(a), 0]), points=side("hub", W, None, None), spots=HUBS, bones=40, palms=15, within={"hand": 20})
    run(n, [(0, "low"), (.3, "low"), (.7, "q1", 1), (1.0, "half", 1), (1.3, "q3", 1), (1.75, "top"), (2.15, "top"), (2.7, "q3", 1), (3.1, "half", 1), (3.5, "q1", 1), (4.0, "low")], 1.95, ["kettle_both"], ball="down")

    # ---- Jefferson curl on a box: first the head drops, then the back rounds from the top down and last the hips fold; the knees stay straight, the arms only hang
    n = "barbell_jefferson_curl"; W = .215; Y = .30; on = {"prop": "box"}; ONBOX = {"heel": on, "ball": on, **{f"b3l_{q}_{x}": on for q in ("heel", "ball") for x in "rl"}}; KEPT = {"heel": PIN, "ball": PIN}
    SETUPS["b20bar_box"] = {"props": [box("box", [0, Y / 2, .07], [.56, Y, .42], .01, "wood")]}
    for k, root, bow, nod, at, lift in (("top", 1, 0, 0, (None, .165), 13), ("nod", 1, 8, 12, (None, .165), 20), ("q1", 3, 36, 16, (None, .150), 46), ("q2", 18, 60, 17, (None, .135), 84), ("q3", 42, 76, 17, (None, .135), 124), ("low", 66, 84, 17, (Y + .085, .185), 156)):
        turned = [root + bow * v / 84 for v in (18, 36, 54, 69, 84)]; chord = sum(turned) / 5
        key(f"{n}_{k}", {"root": {"flexion": root}, **back(bow), **NOD(nod), "thigh": {"flexion": root + 3, "abduction": 4, "rotation": 5}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -1}, "scapula": {"protraction": 12 * root / 66}, **arm(lift, 3, 0, 3, -150)}, onbar(W, at=at), toward(palm=[0, 0, -1]), feet(.10, 8, chord, .06, y=Y), hold=ONBOX if k == "top" else KEPT, setup="b20bar_box" if k == "top" else None, palms=8, within={"root": 7, "forearm": 3, "shin": 2})
    run(n, [(0, "top"), (.3, "top"), (.9, "nod", 1), (1.7, "q1", 1), (2.4, "q2", 1), (3.05, "q3", 1), (3.8, "low"), (4.6, "low"), (5.35, "q3", 1), (6.0, "q2", 1), (6.7, "q1", 1), (7.5, "nod", 1), (8.1, "top")], 4.2, setup="b20bar_box")

    # ---- the fast pull with a wide grip, after the one of the hang power clean: knees and hips straighten, the heels come up, the elbows go high and out
    def firm(g):  # every heel and ball counts three times: where a foot is let go and taken up again, a few millimetres would move the whole figure
        again = {f"{q}_{x}{i}": o for x in "rl" for q, o in (("heel", [f"foot_{x}", [.0056 if x == "r" else -.0056, -.0592, -.0243]]), ("ball", [f"toes_{x}", [0, -.014, 0]])) for i in (1, 2)}
        return {**g, "spots": {**g["spots"], **again}, "points": {**g["points"], **{q: g["points"][q[:-1]] for q in again}}}
    ST = (.118, 17); SET = (.109, 19.7); TOES = {"ball": PIN}; STAY = {"heel": fl, "ball": PIN}
    straight = lambda f, pro=0, up=0: {"scapula": {"protraction": pro, "elevation": up}, **arm(f, 20, 0, 3, -150, 18)}
    H1 = lambda up: {"scapula": {"elevation": up}, **arm(20, 40, -60, 50, -110, 14, 5)}; HIGH = lambda up: {"scapula": {"elevation": up}, **arm(40, 72, -88, 84, -95, 10, 8)}
    def pull(n, k, tip, leg, arms, at=None, on=None, heel=0, com=.09, line=None, knee=None, hips=None, ua=None, fa=None, stance=None, toes=False, wide=.40, drop=0, **more):
        key(f"{n}_{k}", {**stand(tip, *leg), "shin": {"flexion": leg[1], "rotation": -14 * min(1, max(0, (leg[1] - 8) / 24))}, "neck": {"flexion": -tip / 5}, **arms}, onbar(wide, on=on and ["spine_05", [0, *on]], at=at or (None, None)), toward(ua, fa, [-.3, 0, -1] if at else None), firm(feet(*(stance or (SET if heel else ST)), tip, com, line, heel=heel, knee=knee, hips=hips)), hold=TOES if heel or toes else {"heel": PIN, "ball": PIN}, **{"palms": 8, "weigh": 3, "within": {"root": 6 if knee else 2, "forearm": 3 if at else 30, "shin": 25, **({} if at else {"hand": 30, "radius": 30})}, **more})
        for q, at_ in G[f"{n}_{k}"]["points"].items():
            if q.startswith("heel"): at_[1] -= drop
    def ends(n, *ks, hold=STAY):  # the clip ends with the heels on the floor itself, as it begins, and not where they came down
        for k in ks: P[f"{n}_{k}0"] = {**P[f"{n}_{k}"], "hold": hold, "reach": []}; G[f"{n}_{k}0"] = {"same": f"{n}_{k}"} if f"{n}_{k}" in {q[1] for q in C[n]["keys"]} else dict(G[f"{n}_{k}"])
        C[n]["nopin"] = True
    n = "snatch_grip_high_pull"
    FLOORED = (("low", 62, (128, 76, 13, 7, 11), straight(67, 8), (.224, .137), dict(knee=(.135, .195), hips=.555, com=.085)), ("q1", 60, (106, 52, 8, 6, 10), straight(65, 8), (.36, .173), dict(knee=(.128, .175), com=.085)), ("knee", 50, (80, 32, 4, 5, 9), straight(55, 6), (.51, .184), dict(com=.085)))
    DRIVE = (("p1", 27, (42, 20, 4, 5, 8), straight(18, 3), (None, .118), {}), *((k, 11, (26, 26, 9, 6, 9), straight(12, 1), (None, .175), {}) for k in ("p2", "let")), ("lift", 7, (18, 20, 2, 5, 8), straight(12, 0, 2), (None, .178), dict(heel=.005, com=.10)), ("rise", 4, (10, 14, -6, 5, 8), straight(13, 0, 5), (None, .204), dict(heel=.014, com=.11)), ("ext", -1, (-3, 3, -22, 5, 8), straight(14, 0, 12), (None, .246), dict(heel=.055, com=.125)))
    TALL = (5, 4, 2, 5, 8)
    for k, tip, leg, a, at, kw in (*FLOORED, *DRIVE, ("dlow", 2, (8, 6, 2, 5, 8), straight(13), (None, .19), {})): pull(n, k, tip, leg, a, at, **kw)
    for k, a, on, heel, com, leg in (("h1", H1(15), (-.34, .224), .055, .122, (-1, 5, -20, 5, 8)), ("high", HIGH(18), (-.14, .19), .050, .120, (0, 6, -18, 5, 8)), ("top", HIGH(18), (-.14, .19), .050, .120, (0, 6, -18, 5, 8)), ("sink", HIGH(15), (-.17, .19), .020, .105, (4, 8, -6, 5, 8)), ("d2", HIGH(12), (-.21, .185), 0, .09, TALL), ("d1", H1(8), (-.35, .175), 0, .09, TALL)):
        pull(n, k, 0 if heel else 1, leg, a, on=on, heel=heel, com=com, ua=[.9, .12, .22] if k in ("high", "top") else None, toes=k == "d2", drop=.0005 if k in ("d2", "d1") else 0)
    for k in ("let", "rise", "ext"): [P[f"{n}_{k}"].pop(j, None) for j in ("hold", "reach")]  # between two stops the figure runs behind the keys: the heels are still down here
    run(n, [(0, "low0"), (.5, "low"), (.9, "q1", 1), (1.2, "knee", 1), (1.43, "p1", 1), (1.58, "let", 1), (1.70, "rise", 1), (1.82, "ext", 1), (1.93, "h1", 1), (2.14, "high", 1), (2.3, "top", 1), (2.48, "sink", 1), (2.68, "d2", 1), (2.86, "d1", 1), (3.08, "dlow", 1), (3.3, "p2", 1), (3.6, "p1", 1), (4.1, "knee", 1), (4.5, "q10", 1), (5.0, "low0")], 2.2); ends(n, "low", "q1")

    # ---- hang snatch: the same pull from just above the knees, then the elbows turn under the bar and straight arms catch it overhead in a squat
    n = "hang_snatch"; STAND = dict(stance=(.152, 13.5), wide=.37); UPTIP = dict(stance=(.145, 16), wide=.37); stance = lambda heel: UPTIP if heel else STAND
    for k, tip, leg, a, at, kw in (("hang", 48, (78, 32, 4, 9, 9), straight(53, 6), (.56, .184), {}), ("mid", 38, (61, 27, 4, 9, 9), straight(36, 5), (.67, .160), {}), *DRIVE, ("dlow", 2, (8, 6, 2, 8, 9), straight(13), (None, .19), {})): pull(n, k, tip, (*leg[:3], 8, 9), a, at, **{**kw, **stance(kw.get("heel"))})
    for k, a, on, heel, com, tip, leg in (("h1", H1(15), (-.34, .224), .055, .122, -1, (-1, 5, -20, 8, 9)), ("high", HIGH(18), (-.13, .195), .036, .118, 1, (8, 16, -8, 9, 10)), ("h3", {"scapula": {"elevation": 15}, **arm(28, 82, -48, 92, -107, 8, 2)}, (-.04, .215), .016, .105, 2, (20, 28, 2, 16, 18)), ("d2", HIGH(12), (-.19, .188), 0, .09, 1, TALL), ("d1", H1(8), (-.35, .175), 0, .09, 1, TALL)):
        pull(n, k, tip, leg, a, on=on, heel=heel, com=com, ua=[.9, .12, .22] if k == "high" else [.95, .17, .08] if k == "h3" else None, line=[1.25, -3.2, 1] if k == "h3" else None, **stance(heel))
    lifted = lambda e, *a: {"scapula": {"elevation": e}, **arm(*a)}  # the elbows stay out to the sides while the forearms turn up round the level upper arms; then the arms straighten
    TURN = {"t1": (lifted(12, 15, 90, -5, 95, -120, 5, -5), (.05, .205), [.95, .20, -.08]), "t2": (lifted(10, 10, 82, 55, 95, -138, 0, -20), (.25, .20), [.95, -.26, .10]), "t3": (lifted(9, 12, 98, 72, 72, -145, -5, -25), (.42, .125), [.93, .14, .14]),
            "t4": (lifted(9, 25, 125, 68, 42, -148, -12, -22), (.54, .05), [.75, .65, .04]), "top": (lifted(10, 30, 150, 62, 5, -150, -20, -20), None, [.33, 1, .0])}
    CATCH = {"stand": (1, (6, 4, 3, 10, 12), None), "25": (6, (29, 42, 28, 11, 12), [.62, -2.5, 1]), "50": (13, (57, 71, 36, 11, 12), [.46, -1.0, 1]), "85": (27, (92, 96, 32, 24, 17), [.48, -.42, 1]), "low": (32, (118, 117, 34, 22, 17), [.56, -.04, 1])}
    for k, turn, tip, leg, line in (("t1", "t1", 4, (29, 50, 30, 11, 13), [1.05, -2.1, 1]), ("t2", "t2", 9, (42, 60, 33, 10.5, 11), [.74, -1.4, 1]), ("t3", "t3", 14, (62, 66, 23, 19, 17), [.50, -.95, 1]), ("t4", "t4", 20, (76, 80, 27, 22, 17), [.48, -.65, 1]), *((k, "top", *v) for k, v in CATCH.items()), *((f"{t}s", t, *CATCH["stand"]) for t in ("t1", "t2", "t3", "t4"))):
        a, on, ua = TURN[turn]; a = {**a, "shin": {"flexion": leg[1], "rotation": -29}} if k in ("25", "50") else a; lean = radians(tip * .2)
        pull(n, k, tip, leg, a, on=on, ua=ua if turn != "top" else [.33, cos(lean), sin(lean)], fa=None if turn != "top" else [.28, cos(lean), sin(lean)], line=line, com=.10 if line else .08, toes=k == "t1", drop=.0008 if k in ("t2", "t3") else 0, **{**STAND, "within": {"root": 2, "upper_arm": 35, "forearm": 30, "hand": 30, "radius": 30, "thigh": 7 if k in ("t1", "t2") else 6 if k in ("25", "50") else 40, "shin": 5 if k in ("25", "50") else 30}}, margin=6, bones=40, palms=10)
    [P[f"{n}_let"].pop(j, None) for j in ("hold", "reach")]
    run(n, [(0, "hang0"), (.5, "hang"), (.74, "p1", 1), (.91, "let", 1), (1.03, "rise", 1), (1.13, "ext", 1), (1.25, "h1", 1), (1.33, "high", 1), (1.40, "h3", 1), (1.475, "t1", 1), (1.56, "t2", 1), (1.66, "t3", 1), (1.77, "t4", 1), (1.93, "85", 1), (2.2, "low"), (2.6, "low"), (3.0, "85", 1), (3.35, "50", 1), (3.56, "25", 1), (3.9, "stand"), (4.4, "stand"),
            (4.68, "t4s", 1), (4.83, "t3s", 1), (4.98, "t2s", 1), (5.15, "t1s", 1), (5.38, "d2", 1), (5.62, "d1", 1), (5.9, "dlow", 1), (6.12, "p2", 1), (6.36, "p1", 1), (6.62, "mid0", 1), (6.9, "hang0")], 2.35); ends(n, "hang", "mid")

    # ---- split jerk: dip, drive up on to the toes, both feet leave the floor and land one ahead and one behind under the bar; the front foot comes back first, then the rear one
    n = "split_jerk"; W = .25; ST = (.125, 14); SET = (.119, 18.4); AIR = {"b3move_air_a": {"anchor": "b3move_air_b"}, "b3move_air_b": {"anchor": "b3move_air_a"}}; REAR = {"ball_l": PIN, "heel_l": PIN, "over_foot_l": PIN}; PLACES["b20bar_side_r"] = {"joint": "toes_r", "at": [-.04, -.014, 0]}; OVER = {"heel_r": PIN, "ball_r": PIN, "b20bar_side_r": fl}
    FRONT = (-4, [0, .165, .135], {"scapula": {"protraction": 10, "elevation": 8}, **arm(48, 10, 28, 128, -140, -4, -60)}, [.40, -.80, .48], None); FRAME = lambda up, *a: {"scapula": {"elevation": up}, **arm(*a)}
    PUSH = {"q0": FRONT, "q1": (-12, [0, .25, .175], FRAME(5, 50, 30, 30, 118, -150), [.60, -.40, .65], [-.05, 1, .05]), "q2": (-12, [0, .36, .175], FRAME(5, 70, 45, 45, 95, -150), [.68, .05, .68], [-.10, 1, .03]), "q3": (-9, [0, .47, .15], FRAME(5, 80, 70, 55, 72, -155, 5, -50), [.66, .45, .58], [-.08, 1, .0]), "q35": (-7, [0, .535, .12], FRAME(5, 80, 90, 58, 58, -148, 0, -46), [.58, .66, .44], [-.055, 1, .0]),
            "q4": (-4, [0, .60, .09], FRAME(5, 80, 110, 60, 45, -138, -5, -42), [.50, .85, .30], [-.03, 1, .0]), "top": (3, None, FRAME(8, 60, 160, 60, 6, -150), [.18, 1, .0], [.13, 1, -.01])}
    WRIST = lambda up: {"hand": 22, "radius": 25} if up in ("q3", "q35", "q4") else {}
    def jerk(k, up, tip, *legs, hold=FEET, heel=0, draft=None, even=True, **more):
        nod, on, a, ua, fa = PUSH[up]
        key(f"{n}_{k}", {**stand(tip, *(draft or TALL), twist=-14), "neck": {"flexion": nod}, **a}, onbar(W, on=on and ["spine_05", on]), toward(ua, fa, [0, .2, 1] if on is None else None), *legs, hold=hold, even=even, palms=12, **{"weigh": 3, "spread": .02, "margin": 10 if up in ("q2", "q3", "q35", "q4") else 6, "within": {"root": 2, **WRIST(up)}, **more})
    for k, up, tip, leg, heel, com, line in (("rack", "q0", 1, TALL, 0, .08, None), ("dip", "q0", 2, (30, 48, 21, 9, 10), 0, .08, [.40, -2.0, 1]), ("off", "q0", 2, (30, 48, 21, 9, 10), 0, .08, [.40, -2.0, 1]), ("rise", "q0", 1, (16, 25, 2, 7, 9), .015, .10, None), ("drive", "q0", 0, (1, 2, -20, 5, 8), .050, .12, None), ("u1", "q1", 0, (1, 3, -22, 5, 8), .060, .125, None),
                                             ("end", "q0", 1, TALL, 0, .08, None), *((f"d{i}", f"q{i}", 1, TALL, 0, .08, None) for i in (1, 2, 3, 35, 4)), ("top", "top", 1, TALL, 0, .08, None)):
        jerk(k, up, tip, firm(feet(*(SET if heel else ST), tip, com, line, heel=heel)), hold=AIR if k in ("drive", "u1") else TOES if heel or k == "off" else STAY, draft=leg)
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    leg = lambda x, a, b, c, t=0: {f"thigh_{x}": {"flexion": a, "abduction": 4, "rotation": 5}, f"shin_{x}": {"flexion": b}, f"foot_{x}": {"dorsiflexion": c}, f"toes_{x}": {"extension": t}}
    D = -.0526; HOME = {"heel_r": [-.133, -.0007, D], "ball_r": [-.166, 0, D + .133]}; AHEAD = {"heel_r": [-.135, 0, .36], "ball_r": [-.155, 0, .4955]}; BEHIND = {"heel_l": [.150, .105, -.468], "ball_l": [.145, 0, -.38]}
    def split(k, up, tip, right, left, hold, points, flats, com, hips=None, lines={}, **more):
        nod, on, a, ua, fa = PUSH[up]; P_ = {**stand(tip, 0, 0, 0, 0, 0), "neck": {"flexion": nod}, **a, **leg("r", *right), **leg("l", *left)}; [P_.pop(j) for j in ("thigh", "shin", "foot")]
        key(f"{n}_{k}", P_, onbar(W, on=on and ["spine_05", on]), toward(ua, fa, [0, .2, 1] if on is None else None), {"free": {**ONE("r"), **ONE("l"), "toes_l": ["extension"], "root": ["flexion", "side_bend"]}, "spots": dict(HIPMID), "points": {**points, **({"hipmid": hips} if hips else {})}, "faces": {q: UP for q in flats}, "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **lines}},
            hold=hold, even=False, **{"com": com, "weigh": 3, "soles": 40, "bones": 50, "palms": 12, "spread": .02, "margin": 5, "within": {"root": 3, "thigh": 30, "shin": 30, "foot": 30, "toes": 30, **WRIST(up)}, **more})
        if hold is None: P[f"{n}_{k}"].pop("hold"); P[f"{n}_{k}"].pop("reach")
    FLATR = ("sole_r",); TIPL = ("sole_r", "toes_l"); CZ = .156; LANDED = {"heel_r": fl, "ball_r": fl, "ball_l": fl}; SPLIT = {**OVER, "ball_l": PIN}; SHIN = {"shin_r>foot_r": [0, -1, .03]}
    split("fly", "q3", 1, (36, 42, 0), (-12, 32, -18, 20), {}, {"heel_r": [-.130, None, .20], "ball_r": [-.148, None, .335], "ball_l": [.142, None, -.16], "heel_l": [.14, None, None]}, (), [0, CZ]); P[n + "_fly"].pop("hold")
    split("land", "q4", 2, (48, 42, 2), (-14, 32, 8, 45), LANDED, {**AHEAD, **BEHIND}, TIPL, [0, CZ], lines=SHIN)
    P[n + "_landed"] = {**P[n + "_land"], "hold": dict(SPLIT)}; G[n + "_landed"] = {"same": n + "_land"}
    split("split", "top", 2, (55, 52, 4), (-14, 38, 12, 48), SPLIT, {**AHEAD, **BEHIND}, TIPL, [0, None], [0, .74, .07], lines=SHIN); P[n + "_still"] = dict(P[n + "_split"]); G[n + "_still"] = {"same": n + "_split"}
    P[n + "_let"] = {**P[n + "_split"], "hold": dict(REAR)}; G[n + "_let"] = {"same": n + "_split"}
    for k, hips, h, z, right, left in (("back0", .745, .045, .335, (50, 52, 8), (-14, 36, 10, 48)), ("back1", .775, .07, .22, (42, 46, 6), (-14, 32, 8, 48)), ("back2", .81, .055, -.005, (24, 30, 5), (-20, 20, 8, 48))):
        split(k, "top", 2, right, left, dict(REAR), {"heel_r": [-.130, h, z], "ball_r": [-.155, h, z + .1345], **BEHIND}, ("toes_l",), [0, None], [0, hips, .03])
    BOTH = {**REAR, "heel_r": fl, "ball_r": fl}
    split("stood", "top", 2, (10, 12, 2), (-26, 10, 8, 48), BOTH, {**HOME, **BEHIND}, TIPL, [0, None], [0, None, .005])
    split("shift", "top", 2, (8, 12, 4), (-26, 10, 8, 48), {**OVER, **REAR}, {**HOME, **BEHIND}, TIPL, [-.06, D + .055], None); P[n + "_set"] = {**P[n + "_stood"], "hold": {**OVER, **REAR}}; G[n + "_set"] = {"same": n + "_stood"}; P[n + "_go"] = {**P[n + "_shift"], "hold": OVER}; G[n + "_go"] = {"same": n + "_shift"}
    split("in0", "top", 2, (7, 9, 3), (-20, 36, -2, 45), OVER, {**HOME, "heel_l": [.150, None, None], "ball_l": [.145, .11, -.37]}, FLATR, [-.075, D + .06])
    split("in1", "top", 2, (6, 6, 2), (-6, 42, -4, 12), OVER, {**HOME, "heel_l": [.15, None, None], "ball_l": [.155, .08, -.18]}, FLATR, [-.085, D + .065], lines={"thigh_l>shin_l": [.14, -1, .25]})
    split("in2", "top", 1, (5, 5, 2), (12, 24, 2, 0), OVER, {**HOME, "heel_l": [.128, None, D - .01], "ball_l": [.158, .05, D + .124]}, FLATR, [-.08, D + .07])
    P[n + "_down"] = {**P[n + "_top"], "hold": {**OVER, "heel_l": fl, "ball_l": fl}}; P[n + "_down"].pop("reach"); G[n + "_down"] = {"same": n + "_top"}
    for k in ("in0", "in1", "in2"): G[f"{n}_{k}"]["within"] = {**G[f"{n}_{k}"]["within"], "foot": 14, "shin": 20}
    run(n, [(0, "rack0"), (.3, "rack"), (.68, "dip"), (.72, "off"), (.84, "rise", 1), (.9333, "drive", 1), (1.03, "u1", 1), (1.14, "fly", 1), (1.2333, "land"), (1.2667, "landed"), (1.5, "split"), (2.2, "still"), (2.2667, "let"), (2.36, "back0", 1), (2.51, "back1", 1), (2.68, "back2", 1), (2.8667, "stood"), (2.9, "set"), (3.2, "shift"), (3.2667, "go"), (3.35, "in0", 1), (3.52, "in1", 1), (3.72, "in2", 1), (3.9333, "down"), (4.3, "top"), (4.7, "d4", 1), (4.88, "d35", 1), (5.05, "d3", 1), (5.32, "d2", 1), (5.6, "d10", 1), (6.1, "end0")], 1.9); ends(n, "rack", "d1", "end", hold=FEET)
