"""Standing work with a barbell: reverse curl, upright row, good morning, stiff-leg deadlift, split squat and reverse lunge."""
from math import cos, radians, sin

def add(L):
    P, G = (L[k] for k in ("P", "G"))
    pose, clip = L["pose"], L["clip"]
    FEET, LEGS, ARMS, LEGS3B, UP, fl = (L[k] for k in ("FEET", "LEGS", "ARMS", "LEGS3B", "UP", "fl"))
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}

    def bar(n, draft, half, at=(None, None), on=None, ua=None, fa=None, palm=None, **more):
        """Both hands overhand on one bar, `half` metres from its middle; `at` = its height and how far in front; `on` = [joint, place in its frame] where the middle of the bar lies."""
        pose(n, "bar_grip", draft, hold=FEET, reach=["thigh"])
        g = {"free": {**ARMS}, "spread": .015, "bones": 40, "palms": 12, "limits": 1, "margin": 4, "even": True, **more}
        g["spots"] = {**HUBS, **g.get("spots", {})}; g["meet"] = both("bar", "hub", [.2, 0, 0]); g["bone"] = dict(g.get("bone", {})); g["faces"] = dict(g.get("faces", {})); g["points"] = dict(g.get("points", {}))
        if on: g["spots"]["rest"] = list(on); g["meet"] |= {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}
        else: g["points"] |= {"hub_r": [-half, *at], "hub_l": [half, *at]}
        if ua: g["bone"] |= both("upper_arm", "forearm", ua)
        if fa: g["bone"] |= both("forearm", "hand", fa)
        if palm: g["faces"] |= {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": list(palm)}
        G[n] = g

    # ---- reverse curl: as the curl, but the palms face back at the thighs and forward-down at the top
    n = "barbell_reverse_curl_"; W = .21
    bar(n + "low", {**LEGS, **arm(8, 2, -6, 4, -164, -20)}, W, on=["spine_05", [0, -.488, .112]], ua=[.10, -1, .08], fa=[.08, -1, .26], palm=[0, 0, -1])
    for m, bend in (("q1", 34), ("q2", 62), ("half", 90), ("q3", 118), ("top", 144)):
        a = radians(bend); bar(n + m, {**LEGS, **arm(5 + bend / 30, 1, bend / 12 - 4, bend * .9 - 4, -163, -21)}, W, ua=[.12, -1, .07 + bend / 2600], fa=[.05, -cos(a), sin(a)], palm=[0, -sin(a), -cos(a)])
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.58, n + "q1", 1), (.8, n + "q2", 1), (1.0, n + "half", 1), (1.22, n + "q3", 1), (1.6, n + "top"), (1.95, n + "top"), (2.4, n + "q3", 1), (2.7, n + "half", 1), (3.0, n + "q2", 1), (3.3, n + "q1", 1), (3.8, n + "low")], 1.8, ["bar"], loop=True)

    # ---- upright row: from the front of the thighs straight up close to the trunk, the elbows lead out to the sides up to shoulder height
    n = "barbell_upright_row_"; W = .19
    for m, el, y, z, *a in (  # the height of the bar on the trunk, how far in front; drafts that change evenly, or the wrists jump between two solutions
        ("low", 0, -.486, .113, 13, 1, -62, -4, -122, -19, 2), ("q0", 1, -.44, .130, 10, 13, -66, 21, -114, -11, 6), ("q1", 2, -.385, .157, 11, 26, -74, 45, -106, 0, 8), ("q2", 3, -.33, .166, 16, 35, -80, 62, -100, 7, 9), ("half", 4, -.27, .169, 23, 44, -87, 78, -95, 13, 10),
        ("h2", 5, -.21, .180, 32, 53, -94, 92, -90, 19, 10), ("q3", 7, -.14, .194, 42, 61, -100, 104, -86, 23, 11), ("top", 12, .005, .190, 62, 82, -108, 124, -83, 31, 11)):
        bar(n + m, {**LEGS, "scapula": {"elevation": el}, **arm(*a)}, W, on=["spine_05", [0, y, z]], spread=.06, within={"hand": 15, "radius": 18})
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.52, n + "q0", 1), (.68, n + "q1", 1), (.82, n + "q2", 1), (.95, n + "half", 1), (1.07, n + "h2", 1), (1.2, n + "q3", 1), (1.5, n + "top"), (1.85, n + "top"), (2.3, n + "q3", 1), (2.47, n + "h2", 1), (2.63, n + "half", 1), (2.8, n + "q2", 1), (2.97, n + "q1", 1), (3.17, n + "q0", 1), (3.5, n + "low")], 1.65, ["bar"], loop=True)

    # ---- both feet flat, the trunk tipped forward by `tip` degrees from the hips, the knees nearly straight
    def legs(half, toe, tip, com, **more):
        return {"free": {**LEGS3B, "root": ["flexion"]}, "spread": .03, "soles": 40, "weigh": 3, "bones": 60, "even": True, "limits": 1, "margin": 3, "com": [None, com], "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))]}, "faces": {"sole_r": UP, "sole_l": UP},
                "points": {"heel_r": [-half, 0, 0], "heel_l": [half, 0, 0], "ball_r": [-half - toe, 0, None], "ball_l": [half + toe, 0, None]}, **more}
    tipped = lambda tip, knee, foot=0: {"root": {"flexion": tip}, "neck": {"flexion": -tip / 6}, "thigh": {"flexion": tip + knee - foot, "abduction": 4, "rotation": 5}, "shin": {"flexion": knee}, "foot": {"dorsiflexion": foot}}

    # the bar on the top of the back, held wider than the shoulders; the arms keep the same angles to the trunk all the way, so the bar lies still on the body
    RACK = {**arm(-13.4, 20.6, 89.1, 109.8, -96.9, 8.1, -102), "scapula": {"protraction": -8}}

    # ---- good morning: the hips go back, the trunk tips forward until it is nearly level
    n = "barbell_good_morning_"
    for m, tip, knee in (("top", 2, 5), ("q1", 26, 12), ("mid", 50, 17), ("low", 76, 20)):
        pose(n + m, "bar_grip", {**tipped(tip, knee, -3 if tip > 30 else 0), **RACK}, hold=FEET, reach=["thigh"]); G[n + m] = legs(.12, .025, tip, .07, within={"root": 6, "shin": 4})
    clip(n[:-1], [(0, n + "top"), (.3, n + "top"), (.95, n + "q1", 1), (1.6, n + "mid", 1), (2.5, n + "low"), (2.8, n + "low"), (3.7, n + "mid", 1), (4.3, n + "q1", 1), (4.9, n + "top")], 2.65, ["bar"], loop=True)

    # ---- stiff-leg deadlift: straight arms, the bar goes down the front of the legs until the plates are on the floor
    n = "barbell_stiff_leg_deadlift_"; W = .24
    for m, tip, knee, foot, up, y, z in (("top", 1, 5, 1, 16, None, .148), ("q1", 24, 8, -2, 32, None, .078), ("mid", 46, 9, -5, 50, None, .036), ("q3", 68, 14, -6, 72, None, .042), ("low", 84, 22, -6, 85, .213, .060)):
        g = legs(.11, .02, tip, .09 if m == "low" else .07, within={"root": 6, "shin": 4, "upper_arm": 30}); g["free"] |= {k: v for k, v in ARMS.items() if k != "forearm"}
        bar(n + m, {**tipped(tip, knee, foot), **arm(up, 3, 0, 1, -150), "scapula": {"protraction": 19 * (tip / 84) ** 2}}, W, (y, z), palm=[0, 0, -1], **{**g, "palms": 4})
    clip(n[:-1], [(0, n + "top"), (.3, n + "top"), (.85, n + "q1", 1), (1.35, n + "mid", 1), (1.85, n + "q3", 1), (2.5, n + "low"), (2.8, n + "low"), (3.4, n + "q3", 1), (3.85, n + "mid", 1), (4.3, n + "q1", 1), (4.8, n + "top")], 2.65, ["bar"], loop=True)

    # ---- one foot ahead: the keys of the lunges without weight, with the bar on the back; the pelvis stays level, so the bar does too
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    PIN = {"pin": True}; W, B = .09, .105; FLOORED = [0, 1, -.0145]; SAFE = {"limits": .5, "margin": 5}; SOLES = ("sole_r", "sole_l"); TIP = ("sole_r", "toes_l")
    L["PLACES"].update({f"over_foot_{x}": {"joint": f"foot_{x}", "at": [0, .40, 0]} for x in "rl"})
    ON = {"heel_r": PIN, "ball_r": PIN, "over_foot_r": PIN}; ON3 = {**ON, "ball_l": PIN}
    leg = lambda a, b, c, t=0, ab=1, rot=4: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    here = {"heel_r": [-W, .002, 0], "ball_r": [-B, 0, .137]}; beside = {"heel_l": [W, .002, 0], "ball_l": [B, 0, .137]}; TRACK = {"knee_r": [-.082, None, None], "knee_l": [.068, None, None]}; S0 = leg(4, 4, 1)
    def key(n, hold, right, left, root, points, flat, com, hips=None, lean=0, straight="", **more):
        pose(n, "bar_grip", {**RACK, "root": {"flexion": root}, **{f"{j}_r": v for j, v in right.items()}, **{f"{j}_l": v for j, v in left.items()}}, hold=hold, reach=[])
        G[n] = {"spread": .03, "bones": 50, "soles": 40, "free": {**ONE("r"), **ONE("l"), **{f"shin_{x}": ["flexion"] for x in straight}, **({"toes_l": ["extension"]} if "toes_l" in flat else {}), "root": ["flexion"]}, "within": {"foot": 36, "shin": 30, "thigh": 30, "root": 6, **more.pop("within", {})},
                "spots": {"hipmid": ["pelvis", [0, 0, 0]]}, "points": {**points, **({"hipmid": hips} if hips else {})}, "faces": {k: FLOORED if k[:4] == "sole" else UP for k in flat}, "bone": {"spine_01>neck_01": [0, 1, lean]}, "com": com, **more}
    again = lambda a, b, hold: (P.__setitem__(a, {**P[b], "hold": hold}), G.__setitem__(a, G[b]))

    # ---- split squat: the feet stay where they are, the right one ahead; the hips go straight down and up
    n = "barbell_split_squat_"; apart = {**here, "ball_l": [B, 0, -.66]}
    key(n + "top", {"heel_r": fl, "ball_l": fl}, leg(26, 5, -18), leg(-20, 5, 5, 45), 2, apart, TIP, [0, None], [0, None, -.29], straight="rl", within={"shin": 4}); again(n + "go", n + "top", ON3)
    for m, a, b, c, d, hips in (("q1", 46, 34, -18, 30, [0, .79, -.29]), ("half", 64, 58, -14, 52, [0, .70, -.33]), ("q3", 80, 78, -9, 72, [0, .61, -.355])):
        key(n + m, ON3, leg(a, b, 0), leg(c, d, 18, 50), 3, {**apart, **TRACK}, TIP, [0, None], hips, lean=.04, **SAFE)
    key(n + "low", ON3, leg(94, 94, 2), leg(-4, 92, 22, 65), 4, {**apart, **TRACK, "knee_l": [.085, .07, None]}, TIP, [0, None], [0, None, -.375], lean=.05)
    clip(n[:-1], [(0, n + "top"), (.3, n + "go"), (.8, n + "q1", 1), (1.2, n + "half", 1), (1.6, n + "q3", 1), (2.1, n + "low"), (2.4, n + "low"), (2.9, n + "q3", 1), (3.3, n + "half", 1), (3.7, n + "q1", 1), (4.2, n + "go")], 2.25, ["bar"], loop=True, nopin=True)

    # ---- reverse lunge: the left foot goes straight back onto its ball, the hips go down, the right leg brings the body up again
    n = "barbell_reverse_lunge_"; BACK = -.715; rear = {**here, "heel_l": [W, None, None], "ball_l": [B, 0, BACK]}
    key(n + "stand", FEET, S0, S0, 1, {**here, **beside}, SOLES, [0, .07], straight="rl"); again(n + "go", n + "stand", ON)
    key(n + "shift", ON, S0, S0, 1, {**here, **beside}, SOLES, [-.09, .07], straight="rl")
    key(n + "peel", ON, leg(8, 8, 2), leg(26, 44, 0, 8), 2, {**here, "heel_l": [W, .125, -.011], "ball_l": [B, .115, .127]}, ("sole_r",), [-.10, .07], lean=.03, straight="r")
    key(n + "pass", ON, leg(16, 16, 4), leg(-2, 46, -6, 20), 5, {**here, "ball_l": [B, .11, -.16]}, ("sole_r",), [-.10, .07], lean=.07)
    key(n + "reach", ON, leg(28, 24, 6), leg(-16, 38, 4, 30), 8, {**here, "ball_l": [B, .11, -.48]}, ("sole_r",), [-.08, .05], lean=.11)
    key(n + "near", ON, leg(40, 32, 4), leg(-20, 30, 8, 36), 8, {**here, "heel_l": [W, .19, None], "ball_l": [B, .085, BACK]}, TIP, [-.03, -.05], [0, None, -.305], lean=.10)
    for m, h in (("land", ON3), ("push", ON)): key(n + m, h, leg(44, 34, 2), leg(-20, 26, 12, 40), 6, {**rear, "heel_l": [W, .105, None]}, TIP, [-.02, -.05], [0, .79, -.31], lean=.08)
    for m, a, b, c, d, hips in (("q1", 58, 50, -16, 42, [0, .735, -.37]), ("half", 72, 68, -12, 60, [0, .67, -.395]), ("q3", 84, 82, -8, 76, [0, .59, -.415])):
        key(n + m, ON3, leg(a, b, 0), leg(c, d, 18, 50), 5, {**rear, **TRACK}, TIP, [0, None], hips, lean=.06, **SAFE)
    key(n + "low", ON3, leg(94, 92, 0), leg(-4, 90, 22, 65), 4, {**rear, **TRACK, "heel_l": [None, .12, None], "knee_l": [.085, .10, None]}, TIP, [0, None], [0, None, -.43], lean=.08)
    out = [(0, "stand"), (.3, "go"), (.8, "shift"), (1.05, "peel", 1), (1.35, "pass", 1), (1.65, "reach", 1), (1.92, "near", 1), (2.07, "land"), (2.32, "q1", 1), (2.57, "half", 1), (2.82, "q3", 1), (3.12, "low")]; back = {"stand": "go", "land": "push"}
    clip(n[:-1], [(t, n + p, *w) for t, p, *w in out] + [(round(6.74 - t, 2), n + back.get(p, p), *w) for t, p, *w in out[::-1]], 3.37, ["bar"], loop=True, nopin=True)
