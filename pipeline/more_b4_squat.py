"""Standing work with a barbell: curl, overhead press, back squat, front squat, shrug and bent-over row."""
from math import cos, radians, sin, tan

def add(L):
    G = L["G"]
    pose, clip = L["pose"], L["clip"]
    FEET, LEGS, ARMS, LEGS3B, UP = (L[k] for k in ("FEET", "LEGS", "ARMS", "LEGS3B", "UP"))
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}

    def bar(n, draft, half, grip, on=None, ua=None, fa=None, palm=None, **more):
        """Both hands on one bar, `half` metres from its middle; grip 1 = overhand, -1 = underhand; `on` = [joint, place in its frame] where the middle of the bar lies."""
        pose(n, "bar_grip", draft, hold=FEET, reach=["thigh"])
        g = {"free": {**ARMS}, "spread": .015, "bones": 40, "palms": 12, "limits": 1, "margin": 4, "even": True, "points": {}, **more}
        g["spots"] = {**HUBS, **g.get("spots", {})}; g["meet"] = both("bar", "hub", [.2 * grip, 0, 0]); g["bone"] = dict(g.get("bone", {})); g["faces"] = dict(g.get("faces", {}))
        if on: g["spots"]["rest"] = list(on); g["meet"] |= {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}
        else: g["points"] = {**g["points"], "hub_r": [-half, None, None], "hub_l": [half, None, None]}
        if ua: g["bone"] |= both("upper_arm", "forearm", ua)
        if fa: g["bone"] |= both("forearm", "hand", fa)
        if palm: g["faces"] |= {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": list(palm)}
        G[n] = g

    # ---- curl: palms forward, the upper arms stay beside the trunk. Keys close together: the hands must not slide on the bar between them
    n = "barbell_curl_"; W = .21; low, high = [.10, -1, .05], [.14, -1, .10]
    bar(n + "low", {**LEGS, **arm(4, 3, 2, 8, -14, -6)}, W, -1, ua=low, fa=[.10, -1, .135], palm=[0, 0, 1])
    for m, bend in (("q1", 30), ("q2", 58), ("half", 84), ("q3", 108), ("top", 130)):
        a = radians(bend + (8 if bend > 100 else -2)); bar(n + m, {**LEGS, **arm(5 + bend / 25, 4, 4, bend, -14)}, W, -1, ua=high if bend > 100 else [.12, -1, .07], fa=[.06, -cos(a), sin(a)], palm=[0, sin(a), cos(a)])
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.58, n + "q1", 1), (.8, n + "q2", 1), (1.0, n + "half", 1), (1.22, n + "q3", 1), (1.6, n + "top"), (1.95, n + "top"), (2.4, n + "q3", 1), (2.7, n + "half", 1), (3.0, n + "q2", 1), (3.3, n + "q1", 1), (3.8, n + "low")], 1.8, ["bar"], loop=True)

    # ---- shrug: palms to the thighs, straight arms; only the shoulders rise
    n = "barbell_shrug_"; W = .24; STANCE = {"thigh": {"flexion": 6, "abduction": 6, "rotation": 6}, "shin": {"flexion": 7}, "foot": {"dorsiflexion": 2}}
    for m, up in (("low", 0), ("half", 11), ("top", 23)):
        bar(n + m, {**STANCE, "scapula": {"elevation": up, "protraction": -up / 3}, **arm(16, 5, 0, 5, -150)}, W, 1, ua=[.24, -1, .22], fa=[.06, -1, .24], palm=[0, 0, -1], bones=90, palms=4)
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.75, n + "half", 1), (1.2, n + "top"), (1.9, n + "top"), (2.45, n + "half", 1), (3.0, n + "low")], 1.55, ["bar"], loop=True)

    # ---- both feet flat, the trunk tipped forward by `tip` degrees
    def legs(half, toe, tip, thigh=None, com=.10, **more):
        b = {"spine_01>neck_01": [0, 1, tan(radians(tip))]} | (both("thigh", "shin", thigh) if thigh else {})
        return {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 5, "forearm": 25}, "spread": .03, "soles": 40, "weigh": 3, "bones": 60, "bone": b, "faces": {"sole_r": UP, "sole_l": UP}, "com": [None, com],
                "points": {"heel_r": [-half, 0, 0], "heel_l": [half, 0, 0], "ball_r": [-half - toe, 0, None], "ball_l": [half + toe, 0, None]}, **more}
    lean = lambda v, d: [v[0], v[1] * cos(radians(d)) - v[2] * sin(radians(d)), v[1] * sin(radians(d)) + v[2] * cos(radians(d))]  # a direction given for an upright trunk, tipped forward with it
    def squat(ex, arms, depths, half=.155, toe=.030, twist=-14, **own):  # the arms keep the same angles to the trunk all the way, so the bar lies still on the body
        for m, (tip, th, sh, ft, ab, line) in depths.items():
            k = f"{ex}_{m}"; g = legs(half, toe, tip, line, within={"root": 1}, even=True, limits=1, margin=3, **{**own, **({"com": own["com"] - .02} if own and m == "50" else {})}); g["free"] = {**LEGS3B, "root": ["flexion"]}; G[k] = g
            pose(k, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 3}, "thigh": {"flexion": th, "abduction": ab, "rotation": 18}, "shin": {"flexion": sh, "rotation": twist if line else 0}, "foot": {"dorsiflexion": ft}, **arms}, hold=FEET, reach=["thigh"])
        clip(ex, [(t, f"{ex}_{m}", *p) for t, m, *p in TIMES if m in depths], 2.35, ["bar"], loop=True)
    TIMES = [(0, "stand"), (.3, "stand"), (.65, "25", 1), (.98, "50", 1), (1.5, "85", 1), (2.2, "low"), (2.5, "low"), (3.0, "85", 1), (3.4, "50", 1), (3.68, "25", 1), (4.1, "stand")]

    # ---- back squat: the bar on the top of the back, held wider than the shoulders. Stance, lean, depth and line of the knees as in TalktoFit: the thighs stop a little above level, the knees stay out over the toes
    squat("barbell_squat", {**arm(-13.4, 20.6, 89.1, 109.8, -96.9, 8.1, -102), "scapula": {"protraction": -8}},
          {"stand": (4, 8, 4, 2, 12, None), "50": (24, 64, 62, 22, 26, [.66, -1.12, 1]), "85": (34, 92, 94, 32, 30, [.50, -.50, 1]), "low": (41, 113, 114, 36, 30, [.52, -.20, 1])}, half=.162, toe=.054, twist=-16, com=.105)

    # ---- front squat: the bar on the front of the shoulders, the elbows forward, the wrists bent back
    squat("barbell_front_squat", {**arm(68.5, 4.4, 51.6, 123.4, -119, -5.4, -110), "scapula": {"protraction": 16, "elevation": 10}},
          {"stand": (2, 6, 4, 3, 10, None), "25": (7, 32, 32, 13, 18, [.9, -3.3, 1]), "50": (18, 62, 58, 20, 22, [.58, -1.0, 1]), "85": (31, 97, 96, 33, 26, [.55, -.42, 1]), "low": (36, 124, 120, 36, 24, [.56, .0, 1])})

    # ---- overhead press: from the front of the shoulders, close past the face, to straight above the shoulders
    n = "barbell_overhead_press_"; W = .25; BODY = {"thigh": {"flexion": 4, "abduction": 5, "rotation": 6}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 1}}
    for m, nod, at, a, ua, fa in (
        ("low", -4, [0, .14, .112], arm(30, 12, 10, 128, -150), [.42, -.85, .30], [.0, 1, .06]), ("q1", -12, [0, .25, .175], arm(50, 30, 30, 118, -150), [.60, -.40, .65], [-.05, 1, .05]),
        ("q2", -12, [0, .36, .175], arm(70, 45, 45, 95, -150), [.68, .05, .68], [-.10, 1, .03]), ("q3", -9, [0, .47, .15], arm(80, 70, 55, 72, -150), [.66, .45, .58], [-.08, 1, .0]), ("q4", -4, [0, .60, .09], arm(80, 110, 60, 45, -150), [.50, .85, .30], [-.03, 1, .0])):
        bar(n + m, {**BODY, "neck": {"flexion": nod}, "scapula": {"elevation": 4}, **a}, W, 1, on=["spine_05", at], ua=ua, fa=fa)
    bar(n + "top", {**BODY, "neck": {"flexion": 3}, "scapula": {"elevation": 8}, **arm(60, 160, 60, 6, -150)}, W, 1, ua=[.18, 1, .0], fa=[.13, 1, -.01], palm=[0, .2, 1])
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.6, n + "q1", 1), (.82, n + "q2", 1), (1.04, n + "q3", 1), (1.32, n + "q4", 1), (1.75, n + "top"), (2.25, n + "top"), (2.7, n + "q4", 1), (3.05, n + "q3", 1), (3.32, n + "q2", 1), (3.6, n + "q1", 1), (4.1, n + "low")], 2.0, ["bar"], loop=True)

    # ---- row: the trunk far forward and still, palms back; the bar comes up to the belly
    n = "barbell_row_"; W = .27; TIP = 68; BENT = {"root": {"flexion": TIP}, "neck": {"flexion": -10}, "thigh": {"flexion": TIP + 24, "abduction": 6, "rotation": 7}, "shin": {"flexion": 26}, "foot": {"dorsiflexion": 2}}
    for m, pro, at, a, ua, fa in (
        ("low", 8, None, arm(54, 4, 0, 5, -150), [.15, -1, -.17], [.14, -1, -.12]), ("q1", 4, None, arm(38, 10, 0, 28, -150), [.27, -1, -.36], [.06, -1, .06]), ("half", -2, None, arm(18, 18, 0, 52, -150), [.38, -.72, -.62], [.0, -1, .10]),
        ("q3", -8, None, arm(-4, 22, 0, 72, -150), [.42, -.28, -.85], [-.02, -1, .12]), ("top", -12, ["pelvis", [0, .11, .180]], arm(-25, 25, 0, 88, -150), [.42, .20, -.88], [-.02, -1, .15])):
        bar(n + m, {**BENT, "scapula": {"protraction": pro}, **a}, W, 1, on=at, ua=ua, fa=fa, **legs(.15, .03, TIP, com=.06))
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.62, n + "q1", 1), (.86, n + "half", 1), (1.1, n + "q3", 1), (1.45, n + "top"), (1.8, n + "top"), (2.2, n + "q3", 1), (2.5, n + "half", 1), (2.8, n + "q1", 1), (3.25, n + "low")], 1.65, ["bar"], loop=True)
