"""Barbell: Pendlay row, underhand row, snatch-grip deadlift, hang power clean, push jerk, Z press, hack squat and seated military press; kettlebell renegade row, seated press and two-arm military press."""
from math import cos, radians, sin
import more_b3_lift

def add(L):
    more_b3_lift.add(L)  # the renegade row holds the handles at places named in that file, which is read later
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip, S, other = (L[k] for k in ("pose", "clip", "S", "other"))
    FEET, FLAT, ARMS, LEGS3B, UP, GRIP, WIDE, SIT, fingers, back, NOD, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "GRIP", "WIDE", "SIT", "fingers", "back", "NOD", "fl"))
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    run = lambda n, keys, mid, bells, setup=None, **kw: (clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True, **({"setup": setup} if setup else {})), M[n].update(kw))

    def key(n, draft, *parts, hold=FEET, setup=None, **more):
        """A pose and its goals; each of `parts` is a piece of the goals (arms, legs), put together here."""
        pose(n, "bar_grip", draft, hold=hold, reach=["thigh"] if {"heel", "ball"} <= hold.keys() else [], **({"setup": setup} if setup else {}))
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
    def feet(half, out, tip, com, thigh=None, knee=None, hips=None, heel=0):  # both feet on the floor, turned out, the heels `heel` metres up, the trunk tipped forward
        d = (.137 ** 2 - heel ** 2) ** .5; o = radians(out)
        return {"free": {**LEGS3B, "root": ["flexion"], **({"toes": ["extension"]} if heel else {})}, "soles": 40, "weigh": 2, "bones": 60, "com": [None, com], "spots": dict(HIPMID), "faces": {"toes_r": UP, "toes_l": UP} if heel else dict(SOLES), "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **(both("thigh", "shin", thigh) if thigh else {})},
                "points": {**side("heel", half + (.137 - d) * sin(o), heel, (.137 - d) * cos(o)), **side("ball", half + .137 * sin(o), 0, .137 * cos(o)), **(side("knee", knee[0], None, knee[1]) if knee else {}), **({"hipmid": [0, hips, None]} if hips else {})}}
    def firm(g, up=0):  # every heel and ball counts three times: where a foot is let go and taken up again, a few millimetres would move the whole figure
        again = {f"{q}_{x}{i}": o for x in "rl" for q, o in (("heel", [f"foot_{x}", [.0056 if x == "r" else -.0056, -.0592, -.0243]]), ("ball", [f"toes_{x}", [0, -.014, 0]])) for i in (1, 2)}
        at = {**g["points"], **({f"heel_{x}": [g["points"][f"heel_{x}"][0], up, g["points"][f"heel_{x}"][2]] for x in "rl"} if up else {})}
        return {**g, "spots": {**g["spots"], **again}, "points": {**at, **{q: at[q[:-1]] for q in again}}}
    def stand(tip, th, sh, ft, ab, rot, twist=-10): return {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": twist if sh > 20 else 0}, "foot": {"dorsiflexion": ft}}

    # ---- Pendlay row: the trunk near level and still; the bar starts from the floor every time and comes up to the lower chest
    n = "barbell_pendlay_row"; W, TIP = .27, 80
    for k, pro, at, on, a, ua, fa in (("low", 8, (.216, .192), None, arm(70, 6, 0, 5, -150), None, None), ("q1", 5, (.33, .200), None, arm(48, 14, 0, 28, -150), [.34, -1, -.24], [.04, -1, .04]), ("half", -1, (.45, .204), None, arm(28, 24, 0, 52, -150), [.52, -.74, -.50], [-.02, -1, .05]),
                                      ("q3", -7, (.56, .203), None, arm(8, 30, 0, 74, -150), [.60, -.26, -.72], [-.03, -1, .06]), ("top", -12, None, ["spine_05", [0, -.125, .180]], arm(-8, 36, 0, 92, -150), [.62, .20, -.74], [-.03, -1, .08])):
        key(f"{n}_{k}", {**stand(TIP, 112, 42, 8, 6, 8), "neck": {"flexion": -8}, "scapula": {"protraction": pro}, **a}, onbar(W, on=on, at=at or (None, None)), toward(ua, fa, [0, 0, -1] if k == "low" else None), feet(.14, 10, TIP, .09, knee=(.165, .149), hips=.74), palms=8, within={"root": 1.5, "shin": 25, **({"forearm": 4} if k == "low" else {})}, bones=40, weigh=1, margin=8)
    run(n, [(0, "low"), (.5, "low"), (.78, "q1", 1), (.98, "half", 1), (1.18, "q3", 1), (1.5, "top"), (1.75, "top"), (2.1, "q3", 1), (2.35, "half", 1), (2.6, "q1", 1), (3.0, "low"), (3.3, "low")], 1.62, ["bar"])

    # ---- underhand row: palms forward, the elbows close to the sides, the bar from just below the knees to the navel
    n = "barbell_underhand_row"; W, TIP = .23, 60
    for k, pro, on, a, ua, fa in (("low", 8, None, arm(50, 2, 0, 6, -14), [.10, -1, -.10], [.10, -1, -.02]), ("q1", 4, None, arm(32, 5, 2, 32, -14), [.17, -1, -.40], [.08, -1, .12]), ("half", -2, None, arm(12, 7, 4, 58, -14), [.22, -.76, -.62], [.06, -1, .14]),
                                  ("q3", -8, None, arm(-10, 9, 6, 80, -14), [.24, -.30, -.90], [.05, -1, .14]), ("top", -12, ["pelvis", [0, .115, .180]], arm(-30, 10, 8, 96, -14), [.25, .18, -.92], [.04, -1, .15])):
        key(f"{n}_{k}", {**stand(TIP, 82, 24, 2, 6, 7), "neck": {"flexion": -10}, "scapula": {"protraction": pro}, **a}, onbar(W, -1, on=on), toward(ua, fa, [0, 0, 1] if k == "low" else None), feet(.14, 10, TIP, .065), palms=8, bones=40, within={"root": 1.5, "shin": 20})
    run(n, [(0, "low"), (.3, "low"), (.62, "q1", 1), (.86, "half", 1), (1.1, "q3", 1), (1.45, "top"), (1.8, "top"), (2.2, "q3", 1), (2.5, "half", 1), (2.8, "q1", 1), (3.25, "low")], 1.65, ["bar"])

    # ---- snatch-grip deadlift: the hands about twice as far apart as the shoulders, so the hips start lower
    n = "barbell_snatch_grip_deadlift"; W = .40
    for k, tip, leg, at, knee, hips, pro, lift in (("low", 62, (128, 76, 13, 7, 11), (.216, .137), (.135, .195), .555, 8, None), ("q1", 60, (106, 52, 8, 6, 10), (.36, .165), (.128, .175), None, 8, None), ("knee", 50, (80, 32, 4, 5, 9), (.51, .174), None, None, 6, None),
                                                   ("q3", 30, (44, 17, 3, 5, 8), (None, .100), None, None, 3, 18), ("q4", 13, (19, 8, 2, 5, 8), (None, .176), None, None, 1, 10), ("top", 0, (3, 3, 1, 5, 7), (None, .206), None, None, 0, 12)):
        key(f"{n}_{k}", {**stand(tip, *leg), "neck": {"flexion": -tip / 5}, "scapula": {"protraction": pro}, **arm(tip * .95 + 8 if lift is None else lift, 20, 0, 3, -150, 18)}, onbar(W, at=at), toward(palm=[-.3, 0, -1]), feet(.12, 15, tip, .085, knee=knee, hips=hips), palms=8, within={"root": 6, "forearm": 3, "shin": 25})
    run(n, [(0, "low"), (.5, "low"), (.9, "q1", 1), (1.25, "knee", 1), (1.65, "q3", 1), (1.95, "q4", 1), (2.35, "top"), (3.0, "top"), (3.45, "q4", 1), (3.8, "q3", 1), (4.25, "knee", 1), (4.65, "q1", 1), (5.1, "low")], 2.7, ["bar"])

    # ---- presses with the bar from the front of the shoulders, close past the face, to straight above the shoulders: on the floor with straight legs, and on a bench with a back rest
    LOW = (-4, [0, .14, .112], arm(30, 12, 10, 128, -150), [.42, -.85, .30], [.0, 1, .06])
    UPWARD = {"q1": (-12, [0, .25, .175], arm(50, 30, 30, 118, -150), [.60, -.40, .65], [-.05, 1, .05]), "q2": (-12, [0, .36, .175], arm(70, 45, 45, 95, -150), [.68, .05, .68], [-.10, 1, .03]),
              "q3": (-9, [0, .47, .15], arm(80, 70, 55, 72, -150), [.66, .45, .58], [-.08, 1, .0]), "q4": (-4, [0, .60, .09], arm(80, 110, 60, 45, -150), [.50, .85, .30], [-.03, 1, .0])}
    TOP = (3, None, arm(60, 160, 60, 6, -150), [.18, 1, .0], [.13, 1, -.01])
    def press(n, body, hold, setup=None, half=.25, nod0=0, **kw):
        for k, (nod, on, a, ua, fa) in {"low": LOW, **UPWARD, "top": TOP}.items():
            key(f"{n}_{k}", {**body, "neck": {"flexion": nod + nod0}, "scapula": {"elevation": 8 if k == "top" else 4}, **a}, onbar(half, on=on and ["spine_05", on]), toward(ua, fa, [0, .2, 1] if k == "top" else None), hold=hold, setup=setup, spread=.015, bones=40, palms=12)
        run(n, [(0, "low"), (.3, "low"), (.6, "q1", 1), (.82, "q2", 1), (1.04, "q3", 1), (1.32, "q4", 1), (1.75, "top"), (2.25, "top"), (2.7, "q4", 1), (3.05, "q3", 1), (3.32, "q2", 1), (3.6, "q1", 1), (4.1, "low")], 2.0, ["bar"], setup=setup, **kw)
    press("barbell_z_press", {"root": {"flexion": 2}, **back(2), "thigh": {"flexion": 88.7, "abduction": 15, "rotation": -2}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": 2}}, {"seat": fl, "heel": fl})
    press("barbell_seated_military_press", {"root": {"flexion": -9}, "thigh": {"flexion": 76, "abduction": 9, "rotation": 6}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}}, SIT, setup="b11sit_seat", nod0=5,
          slopes=[{"tilt": -80, "size": [.28, .07, .66], "on": ["pelvis", "spine_01", "spine_02", "spine_03", "spine_04", "spine_05"], "along": .02}])

    # ---- hang power clean: from just above the knees, the legs and hips throw the bar up, the elbows go high and round, and the shoulders catch it in a quarter squat
    n = "barbell_hang_power_clean"; W = .262; RACKED = {**arm(68.5, 4.4, 51.6, 123.4, -119, -5.4, -110), "scapula": {"protraction": 16, "elevation": 10}}; ST = (.118, 17); SET = (.109, 19.7); BACK = (.1105, 19.3); TOES = {"ball": {"pin": True}}
    HIGH = lambda up: {"scapula": {"elevation": up}, **arm(23, 44, -87, 78, -95, 13, 10)}; H2 = lambda up: {"scapula": {"elevation": up}, **arm(34, 54, -80, 100, -90, 16, 6)}
    T1 = {"scapula": {"elevation": 12, "protraction": 0}, **arm(5, 56, -25, 100, -95, 2, -10)}; TM = {"scapula": {"elevation": 10, "protraction": 5}, **arm(28, 38, 15, 118, -115, -3, -50)}; T2 = {"scapula": {"elevation": 10, "protraction": 12}, **arm(55, 18, 35, 122, -120, -5, -90)}
    TURN = {id(T1): [.83, -.55, -.15], id(TM): [.62, -.76, .25], id(T2): [.34, -.60, .72]}  # where the upper arms point while the elbows go round under the bar
    straight = lambda f, pro=0, up=0: {"scapula": {"protraction": pro, "elevation": up}, **arm(f, 4, 0, 4, -150)}
    for k, tip, leg, arms, at, on, heel, com, line in (
        ("hang", 46, (74, 30, 4, 5, 8), straight(50, 6), (.545, .178), None, 0, .09, None), ("p1", 27, (42, 20, 4, 5, 8), straight(18, 3), (None, .118), None, 0, .09, None), *((k, 11, (26, 26, 9, 6, 9), straight(12, 1), (None, .165), None, 0, .09, None) for k in ("p2", "let")),
        ("lift", 7, (18, 20, 2, 5, 8), straight(12, 0, 2), (None, .178), None, .005, .10, None), ("rise", 4, (10, 14, -6, 5, 8), straight(13, 0, 5), (None, .19), None, .014, .11, None), ("ext", -2, (-3, 3, -22, 5, 8), straight(14, 0, 12), (None, .215), None, .055, .125, None), ("high", -1, (0, 8, -18, 5, 8), HIGH(16), None, (-.27, .178), .050, .12, None), ("h2", 0, (14, 24, 2, 7, 10), H2(14), None, (-.12, .20), .022, .118, None),
        ("t1", 3, (22, 31, 7, 8, 11), T1, None, (0, .245), 0, .09, [.60, -3.2, 1]), ("tm", 5, (31, 38, 11, 10, 12), TM, None, (.105, .20), 0, .09, [.62, -2.4, 1]), ("t2", 7, (38, 44, 14, 11, 14), T2, None, (.165, .125), 0, .09, [.55, -2.0, 1]), ("catch", 9, (47, 52, 18, 13, 15), RACKED, None, None, 0, .09, [.50, -1.5, 1]), ("stand", 2, (6, 4, 3, 6, 10), RACKED, None, None, 0, .09, None),
        ("d2", 1, (6, 6, 2, 5, 8), T2, None, (.165, .125), 0, .09, None), ("dm", 1, (6, 6, 2, 5, 8), TM, None, (.105, .20), 0, .09, None), ("d1", 1, (6, 6, 2, 5, 8), T1, None, (0, .245), 0, .09, None), ("dh2", 1, (6, 6, 2, 5, 8), H2(10), None, (-.12, .20), 0, .09, None), ("dhigh", 1, (6, 6, 2, 5, 8), HIGH(8), None, (-.27, .178), 0, .09, None), ("dlow", 4, (12, 10, 2, 5, 8), straight(14, 0), (None, .170), None, 0, .09, None)):
        held = arms is RACKED; turn = id(arms) in TURN
        key(f"{n}_{k}", {**stand(tip, *leg, twist=-14), **arms}, {} if held else onbar(W, on=on and ["spine_05", [0, *on]], at=at or (None, None)), toward(palm=[0, 0, -1]) if at else toward(TURN[id(arms)]) if turn else {}, firm(feet(*(BACK if k == "t1" else SET if heel else ST), tip, com, line, heel=heel), .001 if k == "t1" else 0), hold=TOES if heel or k == "let" else FEET, palms=8, weigh=3, within={"root": 2, **({"forearm": 3} if at else {"upper_arm": 30, "forearm": 20, "hand": 30, "radius": 30} if turn else {"hand": 30, "radius": 30})}, **({"margin": 7, "bones": 30} if turn else {}))
    run(n, [(0, "hang"), (.5, "hang"), (.74, "p1", 1), (.93, "let", 1), (.98, "lift", 1), (1.03, "rise", 1), (1.12, "ext", 1), (1.26, "high", 1), (1.39, "h2", 1), (1.52, "t1", 1), (1.64, "tm", 1), (1.75, "t2", 1), (1.9, "catch"), (2.08, "catch"), (2.65, "stand"), (3.15, "stand"), (3.4, "d2", 1), (3.55, "dm", 1), (3.7, "d1", 1), (3.87, "dh2", 1), (4.09, "dhigh", 1), (4.37, "dlow", 1), (4.67, "p1", 1), (5.15, "hang")], 1.95, ["bar"])

    # ---- push jerk: a short dip, a hard drive up on to the toes, and the body drops under the bar on to straight arms; then it stands up. The feet stay where they are
    n = "barbell_push_jerk"; W = .25; ST = (.135, 14); SET = (.129, 18.4); BACK = (.151, 9.7)  # the feet on the floor, with the heels up, and where the heels come back down: set down flat a foot turns a little
    FRONT = (-4, [0, .165, .135], {"scapula": {"protraction": 10, "elevation": 8}, **arm(48, 10, 28, 128, -140, -4, -60)}, [.40, -.80, .48], None)
    OVER = {k: (v[0], v[1], {"scapula": {"elevation": 8 if k == "top" else 5}, **v[2]}, *v[3:]) for k, v in {**UPWARD, "top": TOP}.items()}; TALL = (4, 4, 1, 5, 8)
    HALFWAY = (-7, [0, .535, .12], {"scapula": {"elevation": 5}, **arm(80, 90, 58, 58, -148)}, [.58, .66, .44], [-.055, 1, .0])
    for k, up, tip, leg, heel, com, line in (("rack", FRONT, 1, TALL, 0, .08, None), ("dip", FRONT, 2, (30, 48, 21, 9, 10), 0, .08, [.40, -2.0, 1]), ("rise", FRONT, 1, (16, 25, 2, 7, 9), .015, .10, None), ("drive", FRONT, 0, (1, 2, -20, 5, 8), .050, .12, None), ("u1", OVER["q1"], 0, (1, 3, -20, 5, 8), .055, .12, None), ("u2", OVER["q2"], 1, (12, 20, 0, 6, 9), .030, .12, None),
                                             ("u3", OVER["q3"], 3, (26, 36, 11, 8, 10), 0, .085, [.50, -2.6, 1]), ("u35", HALFWAY, 4, (32, 42, 14, 9, 11), 0, .085, [.48, -2.2, 1]), ("u4", OVER["q4"], 5, (38, 48, 16, 10, 12), 0, .085, [.46, -1.8, 1]), ("catch", OVER["top"], 7, (46, 56, 19, 11, 12), 0, .085, [.46, -1.45, 1]), ("top", OVER["top"], 1, TALL, 0, .08, None),
                                             ("off", FRONT, 2, (30, 48, 21, 9, 10), 0, .08, [.40, -2.0, 1]), *((f"q{i}", OVER[f"q{i}"], 1, TALL, 0, .08, None) for i in (4, 3, 2, 1)), ("q35", HALFWAY, 1, TALL, 0, .08, None)):
        nod, on, a, ua, fa = up
        key(f"{n}_{k}", {**stand(tip, *leg, twist=-14), "neck": {"flexion": nod}, **a}, onbar(W, on=on and ["spine_05", on]), toward(ua, fa, [0, .2, 1] if on is None else None), firm(feet(*(BACK if k == "u3" else SET if heel else ST), tip, com, line, heel=heel), .003 if k == "u3" else 0), hold=TOES if heel or k == "off" else FEET, margin=10 if k in ("u2", "u3", "u35", "u4", "q4", "q35", "q3") else 6, palms=12, weigh=3, spread=.02, within={"root": 2})
    run(n, [(0, "rack"), (.3, "rack"), (.68, "dip"), (.72, "off"), (.84, "rise", 1), (.95, "drive", 1), (1.06, "u1", 1), (1.17, "u2", 1), (1.28, "u3", 1), (1.36, "u35", 1), (1.45, "u4", 1), (1.63, "catch"), (1.9, "catch"), (2.5, "top"), (2.95, "top"), (3.4, "q4", 1), (3.58, "q35", 1), (3.75, "q3", 1), (4.02, "q2", 1), (4.3, "q1", 1), (4.8, "rack")], 1.75, ["bar"]); C[n]["nopin"] = True

    # ---- two kettlebells from the front of the shoulders to overhead, standing and sitting; the palms turn forward on the way
    KET = {"rack": (0, arm(26, 8, 10, 140, -75), [.20, -1, .42], [-.10, 1, .20], [-1, 0, -.25]), "q1": (0, arm(50, 15, 15, 120, -90), [.34, -.62, .72], [-.10, 1, .08], [-1, 0, .1]), "half": (0, arm(75, 20, 20, 95, -110), [.45, -.05, .85], [-.06, 1, -.02], [-.8, 0, .6]),
           "q3": (4, arm(125, 15, 20, 55, -125), [.36, .62, .60], [-.03, 1, -.10], [-.5, 0, .9]), "top": (8, arm(168, 8, 20, 5, -140), [.13, 1, .05], [.0, 1, .0], [-.25, 0, 1])}
    def kettles(n, body, legs, hold=FEET, setup=None):
        for k, (up, a, ua, fa, palm) in KET.items(): key(f"{n}_{k}", {**body, "scapula": {"elevation": up}, **a}, toward(ua, fa, palm), legs, hold=hold, setup=setup, bones=50, palms=20, within={"forearm": 25})
        run(n, [(0, "rack"), (.4, "rack"), (.85, "q1", 1), (1.2, "half", 1), (1.55, "q3", 1), (2.0, "top"), (2.5, "top"), (3.05, "q3", 1), (3.5, "half", 1), (3.95, "q1", 1), (4.5, "rack")], 2.25, ["kettle_r", "kettle_l"], setup=setup, ball="forearm")
    kettles("kettlebell_military_press", stand(1, 4, 4, 1, 9, 10), feet(.17, 8, 1, .07))
    kettles("kettlebell_seated_press", {"root": {"flexion": 2}, "thigh": {"flexion": 86, "abduction": 7, "rotation": 4}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}}, {}, hold=SIT, setup="b11sit_flat")

    # ---- renegade row: the one with dumbbells, the hands 25 cm over the floor on the handles of two kettlebells
    n = "kettlebell_renegade_row_"; HX, HY, FX = .20, .249, .30; PIN = {"pin": True}; BALLS = {"ball": PIN}; GR = lambda *xs: {k: PIN for x in xs for k in (f"palm_{x}", f"b3l_end_{x}")}
    HANDLE = {f"{k}_{x}": [f"hand_{x}", [m * o[0], *o[1:]]] for x, m in (("r", 1), ("l", -1)) for k, o in (("handle", [-.0247, -.0639, .0456]), ("end", [.0724, -.0409, .0518]))}  # the middle of the handle, and a place 10 cm along it
    PL = {**{k: v for k, v in WIDE.items() if k not in FLAT and k != "neck"}, **NOD(-5), **fingers("r", GRIP), **fingers("l", GRIP), "root": {"flexion": 57.5}, "upper_arm": {"flexion": 59, "abduction": 0, "rotation": -14}, "radius": {"supination": -79}, "hand": {"flexion": -2, "deviation": -10}, "thigh": {"flexion": -1, "abduction": 17, "rotation": -42}, "foot": {"dorsiflexion": 14, "inversion": 9}, "toes": {"extension": 51}}
    RFREE = {**ARMS, "root": ["flexion", "side_bend", "rotation"], "thigh": ["flexion", "abduction", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}
    grounded = lambda x, m: {f"handle_{x}": [m * HX, HY, 0], f"end_{x}": [m * HX, HY, -.1]}
    ALONG = {"palm_face": [1, 0, -.28], "palm_face_l": [-1, 0, -.28]}; STIFF = {"limits": .5, "margin": 5, "floor": .6, "spread": .05, "palms": 15, "bones": 30}
    pose(n + "both", None, PL, hold={"ball": fl, **GR("r", "l")}, reach=[])
    G[n + "both"] = {"free": {**RFREE, "root": ["flexion"]}, **STIFF, "even": True, "within": {"forearm": 4}, "spots": HANDLE, "faces": {"toes_r": UP, "toes_l": UP, **ALONG}, "points": {**grounded("r", -1), **grounded("l", 1), **side("ball", FX, 0, None)}, "bone": both("upper_arm", "hand", [.06, -1, .02])}
    def row(k, hold, a, elbow, goal, com, turn=0, draft={}, **more):
        pose(f"{n}{k}_r", None, S({**PL, **back(1, turn), "upper_arm_r": a, "forearm_r": {"flexion": elbow}, **draft}), hold=hold, reach=[])
        G[f"{n}{k}_r"] = {"free": {**RFREE, "scapula_r": ["protraction"]}, **STIFF, "trunk": 1, "clear": 8, "within": {"root": 5, "thigh": 7, "foot": 10, "forearm_l": 4, "scapula_r": 9}, "spots": HANDLE, "faces": {"toes_r": UP, "toes_l": UP, **ALONG}, "points": {**grounded("l", 1), **goal}, "like": [n + "both", ["ball_r", "ball_l"]], "com": com, "weigh": 2, **more}
        other(n + k)
    hand = lambda x, y, z: {"handle_r": [-x, y, z], "end_r": [-x, y, z - .1]}
    for k, h in (("set", GR("r", "l")), ("free", GR("l"))): row(k, {**BALLS, **h}, PL["upper_arm"], -4, grounded("r", -1), [.09, None], within={"root": 5, "thigh": 7, "foot": 10, "forearm": 4, "scapula_r": 9})
    row("lift", {**BALLS, **GR("l")}, {"flexion": 38, "abduction": 8}, 38, hand(.225, .345, -.06), [.10, None], turn=-1)
    row("pull", {**BALLS, **GR("l")}, {"flexion": 6, "abduction": 10}, 72, hand(.245, .45, -.15), [.10, None], turn=-2)
    row("top", {**BALLS, **GR("l")}, {"flexion": -26, "abduction": 10}, 88, hand(.255, .545, -.235), [.10, None], turn=-3, bone={"upper_arm_r>forearm_r": [-.16, .12, -1], "forearm_r>hand_r": [-.03, -1, .02]}, draft={"scapula_r": {"protraction": -10}})
    one = lambda t, x: [(t, n + "both"), *[(round(t + u, 2), f"{n}{k}_{x}", *w) for u, k, *w in ((.45, "set"), (.5, "free"), (.8, "lift", 1), (1.05, "pull", 1), (1.45, "top"), (1.75, "top"), (2.2, "pull", 1), (2.5, "lift", 1), (2.85, "free"), (2.9, "set"))]]
    clip(n[:-1], [*one(0, "r"), *one(3.3, "l"), (6.6, n + "both")], 1.6, ["kettle_r", "kettle_l"], loop=True, nopin=True); M[n[:-1]].update(ball="down")
