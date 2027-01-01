"""Barbell work: deadlift, sumo deadlift, Romanian deadlift, bench press, incline press and hip thrust."""
from math import cos, radians, sin

def add(L):
    P, G, SETUPS = (L[k] for k in ("P", "G", "SETUPS"))
    pose, clip, bench = (L[k] for k in ("pose", "clip", "bench"))
    FEET, ARMS, LEGS3B, UP, LIE, SIT, LEAN, fl = (L[k] for k in ("FEET", "ARMS", "LEGS3B", "UP", "LIE", "SIT", "LEAN", "fl"))
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    SOLES = {"sole_r": UP, "sole_l": UP}

    def bar(n, draft, half, at=None, on=None, ua=None, fa=None, palm=None, hold=FEET, reach=(), setup=None, **more):
        """Both hands overhand on one bar, `half` metres from its middle. `at`: its height and place forward; or `on` = [joint, place in its frame] where its middle lies."""
        pose(n, "bar_grip", draft, hold=hold, reach=list(reach), **({"setup": setup} if setup else {}))
        g = {"free": {**ARMS}, "spread": .015, "bones": 40, "palms": 8, "limits": 1, "margin": 4, "even": True, **more}
        g["spots"] = {**HUBS, **g.get("spots", {})}; g["meet"] = {**both("bar", "hub", [.2, 0, 0]), **g.get("meet", {})}; g["bone"] = dict(g.get("bone", {})); g["faces"] = dict(g.get("faces", {}))
        if on: g["spots"]["rest"] = list(on); g["meet"] |= {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}
        else: g["points"] = {**g.get("points", {}), **side("hub", half, *(at or (None, None)))}
        if ua: g["bone"] |= both("upper_arm", "forearm", ua)
        if fa: g["bone"] |= both("forearm", "hand", fa)
        if palm: g["faces"] |= {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": list(palm)}
        G[n] = g

    # ---- from the feet: both flat, the trunk tipped forward by `tip` degrees, straight arms hanging to the bar
    def pull(n, half, stance, tip, leg, at, thigh=None, com=.085, reachout=0, arms=None, knee=None, hips=None, **more):
        """stance: half the distance between the heels, and how far the feet turn out. leg: flexion of hip over the trunk's tip, knee, ankle, then abduction and rotation."""
        w, out = stance; th, sh, ft, ab, rot = leg; z = .137 * cos(radians(out))
        bar(n, {"root": {"flexion": tip}, "neck": {"flexion": -tip / 5}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": -10 if sh > 20 else 0}, "foot": {"dorsiflexion": ft}, "scapula": {"protraction": reachout}, **arm(*(arms or (tip * .95 + 8, 4, 0, 4, -150)))},
            half, at=at, palm=[0, 0, -1], reach=["thigh"], free={**ARMS, **LEGS3B, "root": ["flexion"]}, within={"root": 6, "forearm": 3, "shin": 25, **more.pop("within", {})}, soles=40, weigh=2, com=[None, com],
            points={**side("heel", w, 0, 0), **side("ball", w + .137 * sin(radians(out)), 0, z), **(side("knee", knee[0], None, knee[1]) if knee else {}), **({"hipmid": [0, hips, None]} if hips else {})}, spots={"hipmid": ["pelvis", [0, -.0435, .0419]]}, faces=SOLES,
            bone={"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **(both("thigh", "shin", thigh) if thigh else {})}, **{"bones": 60, "spread": .03, **more})
    updown = lambda n, seq, low, top: clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in seq], top, ["bar"], loop=True)

    # ---- deadlift: from the floor, close to the shins, up the front of the thighs
    n = "barbell_deadlift"; W, ST = .275, (.12, 12)
    pull(n + "_low", W, ST, 61, (122, 68, 11, 6, 10), (.216, .135), knee=(.130, .190), hips=.595, reachout=8)
    pull(n + "_q1", W, ST, 58, (100, 46, 6, 6, 9), (.37, .165), knee=(.125, .172), reachout=8)
    pull(n + "_knee", W, ST, 48, (76, 28, 3, 5, 8), (.52, .174), reachout=6)
    pull(n + "_q3", W, ST, 29, (42, 16, 3, 5, 7), (None, .094), reachout=3, arms=(18, 4, 0, 4, -150))
    pull(n + "_q4", W, ST, 13, (19, 8, 2, 5, 7), (None, .122), reachout=1, arms=(10, 4, 0, 4, -150))
    pull(n + "_top", W, ST, 0, (3, 3, 1, 5, 6), (None, .168))
    LIFT = [(0, "low"), (.5, "low"), (.9, "q1", 1), (1.25, "knee", 1), (1.65, "q3", 1), (1.95, "q4", 1), (2.35, "top"), (3.0, "top"), (3.45, "q4", 1), (3.8, "q3", 1), (4.25, "knee", 1), (4.65, "q1", 1), (5.1, "low")]
    updown(n, LIFT, 0, 2.7)

    # ---- sumo: the feet wide and turned out, the arms inside the knees, the trunk more upright
    n = "sumo_deadlift"; W, ST = .21, (.265, 35)
    pull(n + "_low", W, ST, 50, (110, 78, 10, 38, 20), (.2135, .111), knee=(.335, .172), hips=.54, reachout=8)
    pull(n + "_q1", W, ST, 47, (92, 54, 7, 34, 24), (.36, .157), knee=(.345, .157), com=.10, reachout=8)
    pull(n + "_knee", W, ST, 38, (66, 34, 5, 30, 28), (.50, .160), reachout=5, knee=(.31, .145), com=.11)
    pull(n + "_q3", W, ST, 22, (37, 18, 3, 27, 30), (None, .100), reachout=2, arms=(14, 4, 0, 4, -150))
    pull(n + "_q4", W, ST, 10, (17, 5, 0, 25, 31), (None, .112), reachout=1, arms=(9, 4, 0, 4, -150), com=.07, within={"shin": 2})
    pull(n + "_top", W, ST, 0, (2, 0, 0, 24, 32), (None, .145), com=.065, within={"shin": 2})
    updown(n, LIFT, 0, 2.7)

    # ---- Romanian deadlift: from standing, the knees keep the same slight bend, the hips go back, the bar slides down the legs
    n = "barbell_romanian_deadlift"; W, ST = .255, (.11, 8); K = {"shin": 5}
    pull(n + "_top", W, ST, 1, (12, 15, 5, 4, 5), (None, .158), within=K)
    pull(n + "_q1", W, ST, 27, (40, 16, 3, 4, 5), (None, .083), reachout=3, arms=(16, 4, 0, 4, -150), com=.075, within=K)
    pull(n + "_half", W, ST, 50, (66, 17, 1, 4, 5), (None, .074), reachout=4, arms=(36, 4, 0, 4, -150), com=.065, knee=(None, .085), within=K)
    pull(n + "_low", W, ST, 83, (105, 22, 0, 4, 5), (None, .090), reachout=6, arms=(72, 4, 0, 4, -150), com=.06, knee=(None, .080), within=K)
    updown(n, [(0, "top"), (.3, "top"), (.95, "q1", 1), (1.5, "half", 1), (2.2, "low"), (2.45, "low"), (3.1, "half", 1), (3.6, "q1", 1), (4.2, "top")], 0, 2.3)

    # ---- bench press: the bar touches the lower chest, then goes up and back to above the shoulders
    n = "barbell_bench_press"; W = .33; ON = {"mid_back": {"prop": "pad"}, **FEET}
    CHEST = [0, -.05, .177]
    for k, pro, a, at, ua, fa in (("low", -10, arm(0, 48, 0, 95, -150), (0, 0), [.72, -.35, .60], [.02, 1, .0]), ("q1", -7, arm(20, 42, 0, 80, -150), (.10, -.02), [.85, .05, .50], None), ("half", -4, arm(45, 32, 0, 58, -150), (.20, -.035), [.75, .50, .36], None),
                                ("q25", -2, arm(56, 24, 0, 47, -150), (.245, -.042), [.66, .70, .28], None), ("q3", 0, arm(68, 15, 0, 35, -150), (.285, -.05), [.55, .85, .2], None), ("q4", 1, arm(78, 6, 0, 20, -150), (.36, -.055), [.38, 1, .12], None), ("top", 2, arm(88, -2, 0, 5, -150), (.392, -.058), [.22, 1, .05], [.20, 1, .05])):
        bar(f"{n}_{k}", {**LIE, "scapula": {"protraction": pro}, **a}, W, on=None if at is None else ["spine_05", [0, CHEST[1] - at[1], CHEST[2] + at[0]]], ua=ua, fa=fa, palm=[0, .5, 1], palms=6, bones=12, within={"hand": 32}, hold=ON, reach=["thigh"], setup="long_bench")
    press = lambda n, setup, **kw: (clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in ((0, "top"), (.3, "top"), (.6, "q5", 1), (.75, "q4", 1), (.86, "q35", 1), (.97, "q3", 1), (1.15, "q25", 1), (1.33, "half", 1), (1.63, "q1", 1), (2.0, "low"), (2.3, "low"), (2.7, "q1", 1), (3.0, "half", 1), (3.17, "q25", 1), (3.33, "q3", 1), (3.45, "q35", 1), (3.58, "q4", 1), (3.75, "q5", 1), (4.1, "top")) if f"{n}_{k}" in P], 2.15, ["bar"], loop=True, setup=setup), L["M"][n].update(kw))
    press(n, "long_bench")

    # ---- incline press: on a sloped bench, the bar comes down to the upper chest
    n = "barbell_incline_press"; HIGH = [0, .07, .116]
    BODY = {"root": {"flexion": -57}, "neck": {"flexion": -.2}, "thigh": {"flexion": 35, "abduction": 14, "rotation": 8}, "shin": {"flexion": 98}, "foot": {"dorsiflexion": 0}}
    for k, pro, a, at, ua, fa in (("low", -10, arm(22, 48, 0, 100, -150), (0, 0), [.70, -.70, .30], [.02, 1, .0]), ("q1", -7, arm(45, 46, 0, 88, -150), (.081, .061), [.85, -.25, .45], None), ("half", -4, arm(75, 36, 0, 66, -150), (.159, .122), [.80, .30, .45], None),
                                ("q25", -2, arm(92, 26, 0, 52, -150), (.205, .160), [.68, .58, .35], None), ("q3", 0, arm(105, 16, 0, 40, -150), (.252, .197), [.55, .80, .25], None), ("q35", 0, arm(114, 11, 0, 31, -150), (.283, .2225), [.47, .9, .16], None), ("q4", 1, arm(122, 6, 0, 20, -150), (.322, .254), [.38, 1, .08], None), ("q5", 2, arm(129, 2, 0, 12, -150), (.361, .285), [.30, 1, .05], None), ("top", 2, arm(135, -2, 0, 5, -150), (.388, .307), [.22, 1, .02], [.20, 1, .02])):
        bar(f"{n}_{k}", {**BODY, "scapula": {"protraction": pro}, **a}, W, on=None if at is None else ["spine_05", [0, HIGH[1] + at[1], HIGH[2] + at[0]]], ua=ua, fa=fa, palm=[0, .5, 1], palms=6, bones=12, within={"hand": 32}, hold=SIT, reach=["thigh"], setup="seat")
    press(n, "seat", slopes=[{**LEAN[0], "tilt": -43}])

    # ---- hip thrust: the shoulder blades on the edge of a bench, the bar in the crease of the hips, both hands on it
    n = "barbell_hip_thrust_"; CREASE = [0, .065, .174]; W = .30
    SETUPS["b4p_thrust"] = {"props": [{**q, "at": [*q["at"][:2], round(q["at"][2] + .016, 3)]} for q in SETUPS["thrust_bench"]["props"]]}
    for k, root, neck, th, sh, ft, y, z, ua in (("low", -22, 2, 112, 100, 0, .40, -.725, [.55, -1, .1]), ("q1", -38, 2, 90, 99, -12, .44, -.765, [.6, -.8, .3]), ("mid", -56, 4, 66, 97, -20, .455, -.80, [.65, -.45, .55]), ("q3", -71, 9, 36, 94, -10, .43, -.84, [.7, -.2, .7]), ("top", -84, 14, 8, 92, 0, .395, -.87, [.75, -.03, .65])):
        bar(n + k, {"root": {"flexion": root}, "neck": {"flexion": neck}, "thigh": {"flexion": th, "abduction": 2, "rotation": 4}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": ft}, **arm(4, 16, -10, 40, -150)}, W, on=["pelvis", CREASE], ua=ua, setup="b4p_thrust" if k == "low" else None,
            free={**ARMS, **LEGS3B, **({"root": ["flexion"]} if k != "top" else {})}, within={"root": 10}, spread=.02, soles=40, faces=SOLES,
            points={"back_spot": [0, y, z], **side("heel", .10, 0, None), **side("ball", .12, 0, .13), **side("knee", .12, None, None)})
    clip(n[:-1], [(t, n + k, *w) for t, k, *w in ((0, "low"), (.3, "low"), (.75, "q1", 1), (1.1, "mid", 1), (1.5, "q3", 1), (2.0, "top"), (2.8, "top"))], 2.4, ["bar"], setup="b4p_thrust")
