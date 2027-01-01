"""Barbell work: close-grip bench press, floor press, lying triceps extension, pullover, glute bridge and front raise."""
from math import cos, radians, sin

def add(L):
    G = L["G"]
    pose, clip = L["pose"], L["clip"]
    FEET, LEGS, ARMS, LIE, fl = (L[k] for k in ("FEET", "LEGS", "ARMS", "LIE", "fl"))
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    side = lambda k, x, y, z: {f"{k}_r": [-x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup=-150, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}

    def bar(n, draft, half, on=None, ua=None, fa=None, palm=None, hold=FEET, setup=None, **more):
        """Both hands overhand on one bar, `half` metres from its middle; `on` = [joint, place in its frame] where the middle of the bar lies."""
        pose(n, "bar_grip", draft, hold=hold, reach=["thigh"], **({"setup": setup} if setup else {}))
        g = {"free": {**ARMS}, "spread": .015, "bones": 40, "palms": 8, "limits": 1, "margin": 4, "even": True, **more}
        g["spots"] = {**HUBS, **g.get("spots", {})}; g["meet"] = both("bar", "hub", [.2, 0, 0]); g["bone"] = dict(g.get("bone", {})); g["faces"] = {}
        if on: g["spots"]["rest"] = list(on); g["meet"] |= {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}
        else: g["points"] = {**g.get("points", {}), **side("hub", half, None, None)}
        if ua: g["bone"] |= both("upper_arm", "forearm", ua)
        if fa: g["bone"] |= both("forearm", "hand", fa)
        if palm: g["faces"] = {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": list(palm)}
        G[n] = g
    run = lambda n, times, mid, **kw: clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in times], mid, ["bar"], loop=True, **kw)
    DOWNUP = [(0, "top"), (.3, "top"), (.58, "q5", 1), (.8, "q4", 1), (1.0, "q3", 1), (1.3, "half", 1), (1.6, "q1", 1), (2.0, "low"), (2.25, "low"), (2.65, "q1", 1), (2.95, "half", 1), (3.25, "q3", 1), (3.45, "q4", 1), (3.67, "q5", 1), (3.95, "top")]
    PAD = {"mid_back": {"prop": "pad"}, **FEET}

    # ---- close-grip bench press: hands above the shoulders, the elbows stay near the trunk, the bar touches low on the chest
    n = "barbell_close_grip_press"; W = .19; X, Z = -.085, .186
    for k, pro, a, at, ua, fa in (("low", -8, arm(-30, 13, 4, 115, -155, 0), (0, 0), [.38, -.45, .80], [-.05, 1, .0]), ("q1", -5, arm(-3, 16, -2, 110, -153, -3), (.10, -.03), [.38, -.05, .92], None), ("half", -2, arm(22, 14, -9, 92, -153, -8), (.20, -.065), [.32, .38, .85], None),
                              ("q3", 0, arm(42, 6, -10, 70, -155, -14), (.285, -.09), [.24, .75, .60], None), ("q4", 1, arm(58, 3, -14, 46, -156, -17), (.355, -.105), [.14, 1, .30], None), ("q5", 2, arm(70, 2, -20, 24, -156, -18), (.395, -.100), [.09, 1, .17], None), ("top", 2, arm(80, 2, -26, 4, -156, -18), None, [.05, 1, .05], [.02, 1, .03])):
        bar(f"{n}_{k}", {**LIE, "scapula": {"protraction": pro}, **a}, W, on=None if at is None else ["spine_05", [0, X - at[1], Z + at[0]]], ua=ua, fa=fa, palm=[0, .5, 1], palms=2, bones=18, spread=.05, within={"hand": 16, "forearm": 12}, hold=PAD, setup="long_bench")
    run(n, DOWNUP, 2.1, setup="long_bench")

    # ---- floor press: on the floor, knees bent, the bar goes down until the backs of the upper arms lie on the floor
    n = "barbell_floor_press"; W = .27; ONFLOOR = {"upper_back": fl, **FEET}
    FLOOR = {"root": {"flexion": -91}, "neck": {"flexion": 2}, "spine": {"flexion": 2}, "thigh": {"flexion": 43, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 110, "rotation": -20}, "foot": {"dorsiflexion": -23}}
    for k, pro, a, at, ua, fa in (("low", -6, arm(-5, 32, -3, 94, -140, -2), None, [.66, -.31, .74], [-.02, 1, .0]), ("q1", -4, arm(26, 32, -10, 84, -140, -5), (-.045, .40), [.62, .18, .74], None), ("half", -2, arm(53, 23, -13, 64, -146, -12), (.02, .48), [.52, .55, .62], None),
                              ("q3", 0, arm(68, 18, -19, 46, -149, -16), (.075, .545), [.40, .85, .48], None), ("q4", 1, arm(80, 13, -22, 28, -151, -20), (.115, .583), [.27, 1, .30], None), ("q5", 2, arm(87, 11, -23, 15, -152, -20), (.14, .598), [.20, 1, .15], None), ("top", 2, arm(93, 9, -24, 3, -153, -20), None, [.15, 1, .05], [.12, 1, .03])):
        bar(f"{n}_{k}", {**FLOOR, "scapula": {"protraction": pro}, **a}, W, on=at and ["spine_05", [0, *at]], ua=ua, fa=fa, palm=[0, .5, 1], palms=2, spread=.05, within={"hand": 16, "forearm": 12}, hold=ONFLOOR)
    run(n, DOWNUP, 2.1)

    # ---- lying triceps extension: the upper arms stay almost still, a little past upright; only the elbows bend, the bar goes behind the head
    n = "barbell_skullcrusher"; W = .19
    for k, bend in (("top", 4), ("a", 16), ("b", 28), ("c", 41), ("d", 55), ("e", 69), ("f", 83), ("g", 98), ("low", 113)):
        lean = 18 + bend * .14; a = radians(lean + bend)
        bar(f"{n}_{k}", {**LIE, **arm(87 + lean, 2 + bend * .09, -18 + bend * .16, bend, -153, -14 + bend * .08)}, W, ua=[.17, cos(radians(lean)), -sin(radians(lean))], fa=[-.05, cos(a), -sin(a)], spread=.06, within={"hand": 14, "forearm": 6}, hold=PAD, setup="long_bench")
    DOWN = [(.6, "a", 1), (.78, "b", 1), (.94, "c", 1), (1.1, "d", 1), (1.26, "e", 1), (1.43, "f", 1), (1.64, "g", 1)]
    run(n, [(0, "top"), (.3, "top"), *DOWN, (2.05, "low"), (2.3, "low"), *[(round(4.35 - t, 2), k, 1) for t, k, _ in DOWN[::-1]], (4.05, "top")], 2.15, setup="long_bench")

    # ---- pullover: along the bench; the elbows keep a slight bend, the bar goes in an arc from above the chest to behind the head
    n = "barbell_pullover"; W = .20
    KEYS = {"top": (-4, 14), "a": (5, 15), "b": (14, 16), "c": (24, 17), "d": (34, 18), "e": (44, 19), "f": (55, 20), "g": (66, 21), "h": (79, 21), "low": (94, 22)}
    for k, (back, bend) in KEYS.items():
        a, b = radians(back), radians(back + bend)
        bar(f"{n}_{k}", {**LIE, **arm(84 + back * .95, 6, -27, bend, -152, -18), "scapula": {"elevation": back / 9}}, W, ua=[.14, cos(a), -sin(a)], fa=[-.05, cos(b), -sin(b)], bones=32, spread=.06, within={"hand": 12, "forearm": 5}, hold=PAD, setup="long_bench")
    DOWN = [(.62, "a", 1), (.84, "b", 1), (1.02, "c", 1), (1.19, "d", 1), (1.36, "e", 1), (1.54, "f", 1), (1.74, "g", 1), (1.98, "h", 1)]
    run(n, [(0, "top"), (.3, "top"), *DOWN, (2.5, "low"), (2.75, "low"), *[(round(5.25 - t, 2), k, 1) for t, k, _ in DOWN[::-1]], (4.95, "top")], 2.6, setup="long_bench")

    # ---- glute bridge: the bridge with the bar in the crease of the hips, both hands on it
    n = "barbell_glute_bridge"; W = .28; way = lambda a, b, u: round(a + (b - a) * u, 2)
    for k, u, z in (("low", 0, .172), ("q1", .33, .175), ("q2", .67, .177), ("top", 1, .179)):
        bar(f"{n}_{k}", {"root": {"flexion": way(-91, -114.3, u)}, "neck": {"flexion": way(2, 14.8, u)}, "spine": {"flexion": way(2, .5, u)}, "thigh": {"flexion": way(43, -.7, u), "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 110, "rotation": -20}, "foot": {"dorsiflexion": way(-23, -1.9, u)}, **arm(0, 20, 0, 40)},
            W, on=["pelvis", [0, .06, z]], bones=25, ua=[.6, -.19, .7], hold=ONFLOOR)
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.1, "q2", 1), (1.6, "top"), (2.4, "top"), (2.95, "q2", 1), (3.35, "q1", 1), (3.9, "low")], 2.0)

    # ---- front raise: straight arms, palms down, from the thighs to shoulder height
    n = "barbell_front_raise"; W = .19
    for k, up in (("low", 10), ("q0", 20), ("q1", 32), ("q2", 45), ("q3", 61), ("q4", 78), ("top", 93)):
        a, b = radians(up), radians(up + 3)
        bar(f"{n}_{k}", {**LEGS, **arm(up, 0, 0, 5)}, W, ua=[.06, -cos(a), sin(a)], fa=[.0, -cos(b), sin(b)], palm=[0, -sin(a), -cos(a)], palms=3)
    run(n, [(0, "low"), (.3, "low"), (.52, "q0", 1), (.7, "q1", 1), (.91, "q2", 1), (1.15, "q3", 1), (1.4, "q4", 1), (1.8, "top"), (2.3, "top"), (2.75, "q4", 1), (3.05, "q3", 1), (3.33, "q2", 1), (3.57, "q1", 1), (3.8, "q0", 1), (4.1, "low")], 2.05)
