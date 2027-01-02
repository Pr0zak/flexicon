"""Lunges: forward, reverse, goblet reverse, goblet split squat and sideways with dumbbells."""
from math import cos, radians, sin

def add(L):
    P, G = (L[k] for k in ("P", "G"))
    pose, clip = (L[k] for k in ("pose", "clip"))
    FEET, FLAT, ARMS, UP, BOTH, SIDE, CUP, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "BOTH", "SIDE", "CUP", "fl"))
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    FLOORED = [0, 1, -.0145]  # the direction of a sole that lies flat with the heel and ball where the keys put them
    PIN = {"pin": True}; W = .09; B = .105  # half the distance between the heels, and between the balls of the feet
    L["PLACES"].update({f"over_foot_{x}": {"joint": f"foot_{x}", "at": [0, .40, 0]} for x in "rl"})  # as in the yoga lunges: keeps a figure on one flat foot from rolling
    at = lambda x, heel, ball: {f"heel_{x}": [None if heel[0] is None else (-1 if x == "r" else 1) * heel[0], *heel[1:]], f"ball_{x}": [None if ball[0] is None else (-1 if x == "r" else 1) * ball[0], *ball[1:]]}
    leg = lambda a, b, c, t=0, ab=1, rot=4: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}
    INWARD = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    # the three ways the arms are held: empty at the sides, a dumbbell in each hand, one upright dumbbell against the chest (as in the goblet squat)
    HOLD = {"free": (None, {**FLAT, "upper_arm": {"flexion": 2, "abduction": 8}, "forearm": {"flexion": 8}, "radius": {"supination": -85}}, {"bone": two("upper_arm", "hand", .20, -1, .05), "faces": INWARD, "palms": 15, "within": {"forearm": 6}}),
            "bells": ("bar_grip", SIDE, {"bone": {**two("upper_arm", "forearm", .25, -1, 0), **two("forearm", "hand", .22, -1, .08)}, "faces": INWARD, "palms": 25, "within": {"forearm": 4}}),
            "cup": (None, CUP, {"bone": two("upper_arm", "forearm", .45, -1, .35), "faces": {"palm_face": [.8, 1, 0], "palm_face_l": [-.8, 1, 0]}, "palms": 40, "within": {"upper_arm": 50, "forearm": 40},
                    "spots": {"chest_r": ["spine_05", [-.085, .07, .27]], "chest_l": ["spine_05", [.085, .07, .27]]}, "meet": {"flat_palm_r>chest_r": [0, 0, 0], "flat_palm_l>chest_l": [0, 0, 0]}})}
    def key(n, arm, hold, right, left, root, points, flat, com, hips=None, lean=0, straight="", **more):
        base, angles, goal = HOLD[arm]
        pose(n, base, {**angles, "root": {"flexion": root}, **{f"{j}_r": v for j, v in right.items()}, **{f"{j}_l": v for j, v in left.items()}}, hold=hold, reach=[])
        G[n] = {"spread": .03, "bones": 50, "soles": 40, **goal, "free": {**ARMS, **ONE("r"), **ONE("l"), **{f"shin_{x}": ["flexion"] for x in straight}, **({"toes_l": ["extension"]} if "toes_l" in flat else {}), "root": ["flexion", "side_bend"]},
                "within": {"foot": 36, "shin": 30, "thigh": 30, "root": 6, **goal["within"], **more.pop("within", {})}, "spots": {"hipmid": ["pelvis", [0, 0, 0]], **goal.get("spots", {})},
                "points": {**points, **({"hipmid": hips} if hips else {})}, "faces": {**goal["faces"], **more.pop("faces", {}), **{k: FLOORED if k[:4] == "sole" else UP for k in flat}}, "bone": {**goal["bone"], "spine_01>neck_01": [0, 1, lean], **more.pop("bone", {})}, "com": com, **more}
    def there_and_back(n, out, low, bells=()):  # the way back is the way out in reverse, so that the feet end where they began. A foot is let go one key before it moves.
        end = out[-1][0]; rest = low - end
        swap = {"stand": "go", "land": "push"}; name = lambda p: f"{n}_{p}"
        clip(n, [(t, name(p), *w) for t, p, *w in out] + [(round(2 * end + rest - t, 2), name(swap.get(p, p) if p != "stand" else "go"), *w) for t, p, *w in out[::-1]], end + rest / 2, bells, loop=True, nopin=True)
    TRACK = {"knee_r": [-.082, None, None], "knee_l": [.068, None, None]}  # the knees stay over their feet and do not fall inward
    again = lambda a, b, hold: (P.__setitem__(a, {**P[b], "hold": hold}), G.__setitem__(a, G[b]))
    SAFE = {"limits": .5, "margin": 5}  # a little inside the joint limits, for the keys where the movement would run past them
    S0 = leg(4, 4, 1); SOLES = ("sole_r", "sole_l")

    # ---- forward: the right foot steps ahead and lands on the heel, the hips go straight down, the front leg pushes back
    n = "forward_lunge_"; TOE, BALLS = {"ball_l": PIN}, {"ball_l": PIN, "ball_r": PIN}; FAR = .88; TIP = ("sole_r", "toes_l")
    lay = at("l", (W, .002, 0), (B, 0, .137)); ahead = {**at("r", (W, .002, FAR), (B, 0, FAR + .137)), "ball_l": [B, 0, .137]}
    key(n + "stand", "free", FEET, S0, S0, 1, {**lay, **at("r", (W, .002, 0), (B, 0, .137))}, SOLES, [0, .07], straight="rl"); again(n + "go", n + "stand", TOE)
    key(n + "shift", "free", TOE, S0, S0, 1, {**lay, **at("r", (W, .002, 0), (B, 0, .137))}, SOLES, [.09, .08], straight="rl")
    key(n + "peel", "free", TOE, leg(20, 34, -12, 34), S0, 1, {**lay, **at("r", (W, .13, .02), (B, .08, .14))}, ("sole_l",), [.10, .08], straight="l")
    key(n + "lift", "free", TOE, leg(42, 62, 0), leg(4, 8, 1), 1, {**lay, **at("r", (W, .13, .14), (B, None, None))}, ("sole_l",), [.10, .10], straight="l")
    key(n + "reach", "free", TOE, leg(48, 28, 2), leg(-6, 12, 16), 2, {**lay, **at("r", (W, .09, .66), (B, None, None))}, ("sole_l",), [.04, .24], straight="rl")
    key(n + "over", "free", TOE, leg(50, 28, -4), leg(-14, 18, 22, 20), 2, {**ahead, "heel_l": [W, .035, None], "heel_r": [-W, .045, FAR - .01], "ball_r": [-B, .08, None]}, ("toes_l",), [0, .40], [0, .825, .40])
    for m, h in (("land", BALLS), ("push", TOE)): key(n + m, "free", h, leg(50, 32, -10), leg(-18, 22, 12, 40), 2, {**ahead, "heel_l": [W, .05, None]}, TIP, [0, .50], [0, .80, .47])
    for m, a, b, c, d, hips, up in (("q1", 62, 50, -16, 38, [0, .74, .47], .085), ("half", 74, 68, -12, 58, [0, .67, .47], .115), ("q3", 86, 84, -7, 76, [0, .59, .465], .135)):
        key(n + m, "free", BALLS, leg(a, b, 0), leg(c, d, 18, 50), 3, {**ahead, **TRACK, "heel_l": [W, up, None], **({"knee_l": [.055, None, None]} if m == "q1" else {})}, TIP, [0, None], hips, lean=.05, **SAFE)
    key(n + "low", "free", BALLS, leg(96, 92, 2), leg(-3, 90, 22, 65), 5, {**ahead, **TRACK, "heel_l": [W, None, None], "knee_l": [.085, .09, None]}, TIP, [0, None], [0, None, .46], lean=.10, **SAFE)
    there_and_back("forward_lunge", [(0, "stand"), (.3, "go"), (.8, "shift"), (1.0, "peel", 1), (1.25, "lift", 1), (1.58, "reach", 1), (1.82, "over", 1), (1.97, "land"), (2.17, "q1", 1), (2.38, "half", 1), (2.59, "q3", 1), (2.85, "low")], 3.1)

    # ---- backward: the weight stays on the right foot while the left goes straight back onto the ball of the foot, then the hips go down
    ON = {"heel_r": PIN, "ball_r": PIN, "over_foot_r": PIN}; ON3 = {**ON, "ball_l": PIN}; BACK = -.715
    here = at("r", (W, .002, 0), (B, 0, .137)); rear = {**here, "heel_l": [W, None, None], "ball_l": [B, 0, BACK]}
    def backward(i, arm, bells=()):
        n = i + "_"
        key(n + "stand", arm, FEET, S0, S0, 1, {**here, **at("l", (W, .002, 0), (B, 0, .137))}, SOLES, [0, .07], straight="rl"); again(n + "go", n + "stand", ON)
        key(n + "shift", arm, ON, S0, S0, 1, {**here, **at("l", (W, .002, 0), (B, 0, .137))}, SOLES, [-.09, .07], straight="rl")
        key(n + "peel", arm, ON, leg(8, 8, 2), leg(26, 44, 0, 8), 2, {**here, **at("l", (W, .125, -.011), (B, .115, .127))}, ("sole_r",), [-.10, .07], lean=.03, straight="r")
        key(n + "pass", arm, ON, leg(16, 16, 4), leg(-2, 46, -6, 20), 5, {**here, "ball_l": [B, .11, -.16]}, ("sole_r",), [-.10, .07], lean=.07)
        key(n + "reach", arm, ON, leg(28, 24, 6), leg(-16, 38, 4, 30), 8, {**here, "ball_l": [B, .11, -.48]}, ("sole_r",), [-.08, .05], lean=.11)
        key(n + "near", arm, ON, leg(40, 32, 4), leg(-20, 30, 8, 36), 8, {**here, "heel_l": [W, .19, None], "ball_l": [B, .085, BACK]}, ("sole_r", "toes_l"), [-.03, -.05], [0, None, -.305], lean=.10)
        for m, h in (("land", ON3), ("push", ON)): key(n + m, arm, h, leg(44, 34, 2), leg(-20, 26, 12, 40), 6, {**rear, "heel_l": [W, .105, None]}, TIP, [-.02, -.05], [0, .79, -.31], lean=.08)
        for m, a, b, c, d, hips in (("q1", 58, 50, -16, 42, [0, .735, -.37]), ("half", 72, 68, -12, 60, [0, .67, -.395]), ("q3", 84, 82, -8, 76, [0, .59, -.415])):
            key(n + m, arm, ON3, leg(a, b, 0), leg(c, d, 18, 50), 5, {**rear, **TRACK}, TIP, [0, None], hips, lean=.06, **SAFE)
        key(n + "low", arm, ON3, leg(94, 92, 0), leg(-4, 90, 22, 65), 4, {**rear, **TRACK, "heel_l": [None, .12, None], "knee_l": [.085, .10, None]}, TIP, [0, None], [0, None, -.43], lean=.08)
        there_and_back(i, [(0, "stand"), (.3, "go"), (.8, "shift"), (1.05, "peel", 1), (1.35, "pass", 1), (1.65, "reach", 1), (1.92, "near", 1), (2.07, "land"), (2.32, "q1", 1), (2.57, "half", 1), (2.82, "q3", 1), (3.12, "low")], 3.37, bells)
    backward("reverse_lunge", "free"); backward("goblet_reverse_lunge", "cup", ["both"])

    # ---- split squat: the feet stay apart, the right one ahead; the hips go straight down and up
    n = "goblet_split_squat_"; SP = .66; apart = {**here, "ball_l": [B, 0, -SP]}
    key(n + "top", "cup", {"heel_r": fl, "ball_l": fl}, leg(26, 5, -18), leg(-20, 5, 5, 45), 2, apart, TIP, [0, None], [0, None, -.29], straight="rl", within={"shin": 4}); again(n + "go", n + "top", ON3)
    for m, a, b, c, d, hips in (("q1", 46, 34, -18, 30, [0, .79, -.29]), ("half", 64, 58, -14, 52, [0, .70, -.33]), ("q3", 80, 78, -9, 72, [0, .61, -.355])):
        key(n + m, "cup", ON3, leg(a, b, 0), leg(c, d, 18, 50), 3, {**apart, **TRACK}, TIP, [0, None], hips, lean=.04, **SAFE)
    key(n + "low", "cup", ON3, leg(94, 94, 2), leg(-4, 92, 22, 65), 4, {**apart, **TRACK, "knee_l": [.085, .09, None]}, TIP, [0, None], [0, None, -.375], lean=.05)
    clip("goblet_split_squat", [(0, n + "top"), (.3, n + "go"), (.8, n + "q1", 1), (1.2, n + "half", 1), (1.6, n + "q3", 1), (2.1, n + "low"), (2.4, n + "low"), (2.9, n + "q3", 1), (3.3, n + "half", 1), (3.7, n + "q1", 1), (4.2, n + "go")], 2.25, ["both"], loop=True, nopin=True)

    # ---- sideways with the left leg straight and two dumbbells: no exercise of its own, the suspension trainer version in more_b21_sus.py starts from these poses
    n = "straight_side_lunge_"; ON = {"heel_l": PIN, "ball_l": PIN, "over_foot_l": PIN}; ON4 = {"heel_l": PIN, "ball_l": PIN, "ball_r": PIN}; X = .70
    lay = at("l", (W, .002, 0), (B, 0, .137)); out = {**lay, **at("r", (X, .002, 0), (X + .04, 0, .137))}
    wide = lambda r, l, z: {"upper_arm_r>forearm_r": [-r, -1, z], "forearm_r>hand_r": [-r, -1, z + .08], "upper_arm_l>forearm_l": [l, -1, z], "forearm_l>hand_l": [l, -1, z + .08]}
    key(n + "stand", "bells", FEET, S0, S0, 1, {**lay, **at("r", (W, .002, 0), (B, 0, .137))}, SOLES, [0, .07], straight="rl"); again(n + "go", n + "stand", ON)
    key(n + "shift", "bells", ON, S0, S0, 1, {**lay, **at("r", (W, .002, 0), (B, 0, .137))}, SOLES, [.09, .07], straight="rl")
    key(n + "off", "bells", ON, leg(12, 20, 2, ab=-4), S0, 1, {**lay, **at("r", (W, .03, 0), (B, .025, .137))}, SOLES, [.09, .07], straight="l", lean=.02)
    key(n + "lift", "bells", ON, leg(22, 36, 2, ab=8), S0, 2, {**lay, **at("r", (.09, .11, -.01), (.105, .10, .127))}, SOLES, [.09, .07], straight="l", lean=.03)
    key(n + "reach", "bells", ON, leg(22, 24, 2, ab=26), leg(6, 5, 2), 5, {**lay, **at("r", (.45, .10, 0), (.465, .095, None))}, ("sole_l",), [.0, .07], straight="rl", lean=.08, bone=wide(.30, .25, .02))
    key(n + "near", "bells", ON, leg(28, 20, 8, ab=26), leg(12, 5, 6, ab=16), 8, {**lay, **at("r", (X - .01, .05, 0), (X + .03, None, None))}, SOLES, [-.18, .07], [-.27, None, -.03], straight="rl", lean=.13, bone=wide(.32, .30, .03), within={"shin_l": 4}, **SAFE)
    for m, h in (("land", ON4), ("push", ON)): key(n + m, "bells", h, leg(30, 24, 8, ab=26), leg(14, 5, 6, ab=18), 10, out, SOLES, [-.22, .07], [-.31, None, -.04], straight="rl", lean=.16, bone=wide(.32, .30, .04), within={"shin_l": 4}, **SAFE)
    for m, a, b, c, ab, root, hips, lean in (("q1", 52, 44, 20, 28, 18, [-.38, None, -.08], .32), ("half", 72, 64, 30, 33, 27, [-.44, None, -.15], .5)):
        key(n + m, "bells", ON4, leg(a, b, 14, ab=20), leg(c, 5, 6, ab=ab), root, {**out, "knee_r": [-X + (.13 if m == "q1" else .09), None, None]}, SOLES, [None, .07], hips, straight="l", lean=lean, bone=wide(.32, .19, .05), within={"shin_l": 4}, **SAFE)
    key(n + "low", "bells", ON4, leg(94, 84, 16, ab=18), leg(40, 5, 6, ab=38), 36, {**out, "knee_r": [-X + .07, None, None]}, SOLES, [None, .07], [-.473, None, -.235], straight="l", lean=.95, bone=wide(.32, -.10, .12), within={"shin_l": 4}, **SAFE)

    # ---- sideways: the left leg bends while the right foot steps out, then the hips go back and down between the feet, both feet flat; one upright dumbbell at the chest
    n = "dumbbell_lateral_lunge_"; ON = {"heel_l": PIN, "ball_l": PIN, "over_foot_l": PIN}; ON4 = {"heel_l": PIN, "ball_l": PIN, "ball_r": PIN}; X = .62
    lay = at("l", (W, .002, 0), (B, 0, .137)); out = {**lay, **at("r", (X, .002, 0), (X + .033, 0, .133))}
    CHESTED = {"bone": two("upper_arm", "forearm", .38, -1, .16), "spots": {"hipmid": ["pelvis", [0, 0, 0]], "chest_r": ["spine_05", [-.085, -.02, .285]], "chest_l": ["spine_05", [.085, -.02, .285]]}}  # the hands a little lower than in the other lunges, so that the elbows hang beside the ribs
    def sway(m, hold, right, left, root, points, flat, com, hips=None, bone={}, **more): key(n + m, "cup", hold, right, left, root, points, flat, com, hips, lean=sin(radians(root)) / cos(radians(root)), **{**CHESTED, "bone": {**CHESTED["bone"], **bone}}, **more)
    sway("stand", FEET, S0, S0, 1, {**lay, **at("r", (W, .002, 0), (B, 0, .137))}, SOLES, [0, .07], straight="rl"); again(n + "go", n + "stand", ON)
    sway("shift", ON, S0, S0, 1, {**lay, **at("r", (W, .002, 0), (B, 0, .137))}, SOLES, [.09, .07], straight="rl")
    sway("off", ON, leg(14, 24, 2, ab=-4), leg(8, 12, 4), 2, {**lay, **at("r", (W, .03, 0), (B, .025, .137))}, SOLES, [.09, .07])
    sway("lift", ON, leg(28, 46, 2, ab=8), leg(18, 26, 8), 4, {**lay, **at("r", (.10, .10, -.01), (.115, .09, .127))}, SOLES, [.09, .07])
    sway("reach", ON, leg(36, 40, 2, ab=26), leg(34, 48, 14, ab=6), 8, {**lay, **at("r", (.38, .09, 0), (.40, .085, None))}, ("sole_l",), [.075, .07], [.03, None, None])
    sway("near", ON, leg(40, 32, 8, ab=34), leg(52, 62, 18, ab=10), 17, {**lay, **at("r", (X - .01, .045, 0), (X + .02, None, None))}, SOLES, [.03, .07], [-.03, .735, None], limits=1, margin=7)
    for m, h in (("land", ON4), ("push", ON)): sway(m, h, leg(42, 34, 8, ab=34), leg(56, 64, 18, ab=14), 18, out, SOLES, [-.03, .07], [-.065, .735, None], weigh=2, **SAFE)
    for m, a, b, c, d, ab, root, hips in (("q1", 60, 56, 64, 70, 20, 21, [-.16, .71, None]), ("half", 76, 74, 72, 73, 27, 26, [-.26, .655, None]), ("q3", 90, 90, 80, 74, 33, 31, [-.35, .605, None])):
        sway(m, ON4, leg(a, b, 16, ab=22), leg(c, d, 18, ab=ab), root, out, SOLES, [None, .07], hips, weigh=2, **SAFE)
    sway("low", ON4, leg(104, 104, 20, ab=16), leg(86, 74, 16, ab=38), 35, out, SOLES, [None, .07], [-.38, .57, None], weigh=1.5, **SAFE)
    there_and_back("dumbbell_lateral_lunge", [(0, "stand"), (.3, "go"), (.8, "shift"), (.97, "off", 1), (1.2, "lift", 1), (1.6, "reach", 1), (1.9, "near", 1), (2.05, "land"), (2.35, "q1", 1), (2.6, "half", 1), (2.85, "q3", 1), (3.2, "low")], 3.45, ["both"])
