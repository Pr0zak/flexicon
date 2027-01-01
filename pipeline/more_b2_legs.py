"""Standing leg work: bodyweight squat, curtsy lunge, Cossack squat, deadlifts on one leg and with staggered feet, good morning."""
from math import cos, radians, sin

def add(L):
    P, G = (L[k] for k in ("P", "G"))
    pose, clip = (L[k] for k in ("pose", "clip"))
    FEET, FLAT, ARMS, UP, BOTH, SIDE, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "BOTH", "SIDE", "fl"))
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    PIN = {"pin": True}; W, B = .09, .105; FLOORED = [0, 1, -.0145]  # as in the lunges: half the distance between heels and balls, and the direction of a sole that lies flat
    L["PLACES"].update({f"over_foot_{x}": {"joint": f"foot_{x}", "at": [0, .40, 0]} for x in "rl"})
    ON = {"heel_r": PIN, "ball_r": PIN, "over_foot_r": PIN}; FOUR = {"heel": fl, "ball": fl}; ON2 = {**ON, "heel_l": PIN, "ball_l": PIN}
    here = {"heel_r": [-W, .002, 0], "ball_r": [-B, 0, .137]}; beside = {"heel_l": [W, .002, 0], "ball_l": [B, 0, .137]}
    leg = lambda a, b, c, t=0, ab=1, rot=4: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    def lean(v, d): c, s = cos(radians(d)), sin(radians(d)); return [v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c]  # tipped forward with the trunk
    def sides(a, b, v, w=None): w = w or v; return {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": w}
    def palms(v): return {"palm_face": [-v[0], *v[1:]], "palm_face_l": v}
    def key(n, hold, tip, arm, right, left, points, flat, com, hips=None, neck=None, straight="", base=None, **more):
        """arm: (draft, direction of the upper arm, of the forearm, of the palm); flat: soles and toes that lie flat."""
        draft, ua, fa, palm = arm
        pose(n, base, {**({} if base else FLAT), **draft, "root": {"flexion": tip}, "neck": {"flexion": -tip / 7 if neck is None else neck}, **{f"{j}_r": v for j, v in right.items()}, **{f"{j}_l": v for j, v in left.items()}}, hold=hold, reach=[])
        line = [0, cos(radians(tip)), sin(radians(tip))]
        G[n] = {"spread": .03, "bones": 50, "soles": 40, "palms": 25, "free": {**ARMS, **ONE("r"), **ONE("l"), **{f"shin_{x}": ["flexion"] for x in straight}, **({"toes_l": ["extension"]} if "toes_l" in flat else {}), "root": ["flexion", "side_bend"]},
                "within": {"foot": 36, "shin": 30, "thigh": 30, "root": 6, "forearm": 6, **more.pop("within", {})}, "spots": {"hipmid": ["pelvis", [0, 0, 0]], **more.pop("spots", {})},
                "points": {**points, **({"hipmid": hips} if hips else {})}, "faces": {**palms(palm), **{k: FLOORED if k[:4] == "sole" else UP for k in flat}, **more.pop("faces", {})},
                "bone": {**sides("upper_arm", "forearm", ua), **sides("forearm", "hand", fa), "spine_01>neck_01": line, **more.pop("bone", {})}, "com": com, **more}
    again = lambda a, b, hold: (P.__setitem__(a, {**P[b], "hold": hold}), G.__setitem__(a, G[b]))
    SAFE = {"limits": .5, "margin": 5}; SOLES = ("sole_r", "sole_l"); TIP = ("sole_r", "toes_l"); S0 = leg(4, 4, 1)
    def out_and_back(n, out, low, bells=()):  # the way back is the way out in reverse; a foot is let go one key before it moves
        end = out[-1][0]; rest = low - end; swap = {"stand": "go", "shift": "back", "land": "push"}
        clip(n, [(t, f"{n}_{p}", *w) for t, p, *w in out] + [(round(2 * end + 2 * rest - t, 2), f"{n}_{swap.get(p, p)}", *w) for t, p, *w in out[::-1]], low, bells, loop=True, nopin=True)

    # the arms: empty at the sides, rising to the front as a counterweight
    FREE = ({"upper_arm": {"flexion": 2, "abduction": 8}, "forearm": {"flexion": 8}, "radius": {"supination": -85}}, [.20, -1, .03], [.18, -1, .10], [-1, 0, 0])
    def ahead(up, tip):  # up: degrees the arms are raised from hanging, in the room
        a = radians(up); d = [.10, -cos(a), sin(a)]; q = up / 90
        return ({"upper_arm": {"flexion": up + tip, "abduction": 6}, "forearm": {"flexion": 5}, "radius": {"supination": -85 - 30 * q}}, d, d, [-1, -.9 * q, 0])

    # ---- squat without a weight: feet a little wider than the hips, toes slightly out, the arms rise to the front
    n = "bodyweight_squat_"; feet = {"heel_r": [-.15, 0, 0], "heel_l": [.15, 0, 0], "ball_r": [-.210, 0, None], "ball_l": [.210, 0, None]}
    for m, tip, up, th, sh, ft, ab, line in (("stand", 1, 0, 5, 4, 2, 10, None), ("12", 4, 9, 20, 24, 14, 12, [.34, -3.4, 1]), ("25", 7, 20, 32, 28, 11, 14, [.28, -1.9, 1]), ("50", 14, 42, 60, 58, 20, 18, [.36, -1.15, 1]), ("85", 24, 72, 90, 92, 30, 22, [.38, -.50, 1]), ("low", 36, 90, 114, 106, 31, 20, [.40, -.24, 1])):
        l = {**leg(th, sh, ft, ab=ab, rot=17), "shin": {"flexion": sh, "rotation": {"stand": 0, "12": -4, "25": -10}.get(m, -16)}}
        key(n + m, FOUR, tip, ahead(up, tip) if up else FREE, l, l, {**feet, "heel_r": [-.1485, 0, 0], "heel_l": [.1485, 0, 0], "ball_r": [-.212, 0, None], "ball_l": [.212, 0, None]} if m == "stand" else feet, SOLES, [None, .066 if m == "low" else .075], [0, None, None], neck=-tip / 3, bone=sides("thigh", "shin", line) if line else {}, straight="" if line else "rl", even=True, within={"root": 8, "thigh": 40, "shin": 40}, weigh=3, limits=.5, margin=4)
    clip("bodyweight_squat", [(0, n + "stand"), (.3, n + "stand"), (.5, n + "12", 1), (.75, n + "25", 1), (1.05, n + "50", 1), (1.55, n + "85", 1), (2.2, n + "low"), (2.5, n + "low"), (3.05, n + "85", 1), (3.5, n + "50", 1), (3.8, n + "25", 1), (4.05, n + "12", 1), (4.3, n + "stand")], 2.35, loop=True)

    # ---- curtsy lunge: the left foot goes back and across behind the right one, onto its ball; then the hips go down
    n = "curtsy_lunge_"; BELLS = (SIDE, [.29, -1, 0], [.26, -1, .08], [-1, 0, 0]); bell = {"base": "bar_grip"}; ON3 = {**ON, "ball_l": PIN}; X, Z = -.28, -.47
    key(n + "stand", FOUR, 1, BELLS, S0, S0, {**here, **beside}, SOLES, [0, .07], straight="rl", **bell); again(n + "go", n + "stand", ON2)
    key(n + "shift", ON, 1, BELLS, S0, S0, {**here, **beside}, SOLES, [-.09, .07], straight="rl", **bell); again(n + "back", n + "shift", ON2)
    key(n + "peel", ON, 2, BELLS, leg(8, 8, 2), leg(26, 44, 0, 8), {**here, "heel_l": [W, .125, -.016], "ball_l": [B, .115, .122]}, ("sole_r",), [-.10, .07], straight="r", **bell)
    key(n + "pass", ON, 5, BELLS, leg(18, 18, 4), leg(-4, 50, -6, 20), {**here, "ball_l": [.07, .11, -.22]}, ("sole_r",), [-.10, .07], **bell)
    key(n + "reach", ON, 9, BELLS, leg(32, 28, 6), leg(-14, 40, 4, 30, ab=-12), {**here, "ball_l": [-.10, .12, -.40]}, ("sole_r",), [-.09, .05], **bell)
    key(n + "over", ON, 9, BELLS, leg(36, 32, 6), leg(-15, 36, 6, 34, ab=-18), {**here, "ball_l": [X + .02, .14, Z]}, ("sole_r",), [-.09, .03], **bell)
    key(n + "near", ON, 9, BELLS, leg(42, 36, 4), leg(-16, 32, 8, 36, ab=-20), {**here, "heel_l": [None, .18, None], "ball_l": [X, .08, Z]}, TIP, [-.09, .0], [-.09, None, -.20], **bell)
    for m, h in (("land", ON3), ("push", ON)): key(n + m, h, 8, BELLS, leg(46, 38, 2), leg(-16, 30, 12, 40, ab=-22), {**here, "heel_l": [None, .10, None], "ball_l": [X, 0, Z]}, TIP, [-.10, -.02], [-.095, None, -.24], **bell)
    for m, a, b, c, d, hips in (("q1", 60, 54, -12, 46, [-.115, .73, -.27]), ("half", 74, 70, -8, 64, [-.13, .66, -.29]), ("q3", 86, 84, -4, 80, [-.14, .58, -.305])):
        key(n + m, ON3, 11, BELLS, leg(a, b, 0), leg(c, d, 18, 50, ab=-23), {**here, "ball_l": [X, 0, Z], "knee_r": [-.10, None, None]}, TIP, [None, None], hips, **bell, **SAFE)
    key(n + "low", ON3, 13, BELLS, leg(95, 92, 0), leg(0, 94, 22, 60, ab=-23), {**here, "ball_l": [X, 0, Z], "knee_r": [-.10, None, None], "knee_l": [None, .10, None]}, TIP, [None, None], [-.14, None, -.315], **bell, **SAFE)
    out_and_back("curtsy_lunge", [(0, "stand"), (.3, "go"), (.8, "shift"), (1.05, "peel", 1), (1.35, "pass", 1), (1.65, "reach", 1), (1.95, "over", 1), (2.15, "near", 1), (2.3, "land"), (2.55, "q1", 1), (2.8, "half", 1), (3.05, "q3", 1), (3.35, "low")], 3.5, BOTH)

    # ---- Cossack squat: the feet stay wide, the hips sink over the right foot, the straight left leg turns onto its heel
    n = "cossack_squat_"; H = .42; wide = {"heel_r": [-H, .002, 0], "ball_r": [-H - .092, 0, .102]}; left = {"heel_l": [H, .002, -.07], "ball_l": [H + .092, 0, .032]}
    ONH = {"heel_r": PIN, "ball_r": PIN, "heel_l": fl}  # the left foot rolls on its heel
    s = lambda a=3, ab=26, rot=18: {**leg(a, 4, 2, ab=ab, rot=rot), "foot": {"dorsiflexion": 2, "inversion": -18}}
    key(n + "stand", FOUR, 2, FREE, s(), s(), {**wide, **left}, SOLES, [0, .06], [0, None, None], straight="rl", within={"shin": 4}, soles=120); again(n + "go", n + "stand", ONH)
    for m, tip, up, a, b, c, ab, hl, hips, toe, turn in (("q1", 12, 35, 40, 42, 16, 28, 34, [-.17, None, -.08], (.082, .03, .105), 36), ("half", 22, 60, 78, 80, 28, 34, 48, [-.30, None, -.13], (.064, .06, .104), 42), ("q3", 30, 80, 106, 112, 34, 36, 62, [-.37, None, -.15], (.046, .085, .097), 47), ("low", 38, 90, 128, 134, 36, 34, 72, [-.395, None, -.16], (.035, .10, .09), 52)):
        key(n + m, ONH, tip, ahead(up, tip), leg(a, b, c, ab=ab, rot=12), {**leg(tip * .8, 3, 2, ab=hl, rot=turn)}, {**wide, "heel_l": [H, round(toe[1] * .11, 3), -.07], "ball_l": [H + toe[0], round(toe[1] * 1.11, 3), round(toe[2] - .07, 3)]}, ("sole_r",), [None, .085], hips, weigh=2, soles=80, neck=-tip / 3, straight="l", within={"shin_l": 4, "thigh": 40, "root": 10}, bone={"thigh_r>shin_r": [-.36, .0, 1]} if m == "low" else {}, **SAFE)
    clip("cossack_squat", [(0, n + "stand"), (.3, n + "go"), (.95, n + "q1", 1), (1.5, n + "half", 1), (2.0, n + "q3", 1), (2.5, n + "low"), (2.9, n + "low"), (3.4, n + "q3", 1), (3.9, n + "half", 1), (4.45, n + "q1", 1), (5.1, n + "go")], 2.7, loop=True, nopin=True)

    # the arms hang in front of the legs, palms towards them; the dumbbells stay close to the legs when the trunk is level
    def front(arm, ua, fa): return ({"upper_arm": {"flexion": arm}, "forearm": {"flexion": 6}, "radius": {"supination": -150}}, ua, fa, [0, 0, -1])
    HANGS = {"top": front(16, [.07, -1, .22], [.0, -1, .30]), "q1": front(30, [.07, -1, .10], [.02, -1, .17]), "mid": front(46, [.07, -1, -.08], [.02, -1, -.02]), "q3": front(64, [.07, -1, -.16], [.02, -1, -.10]), "low": front(78, [.07, -1, -.22], [.02, -1, -.16])}

    HANGS["one"] = front(36, [.07, -1, .20], [.02, -1, .28])  # clear of the thigh that is still in front

    # ---- deadlift on the right leg: trunk and left leg tip over the right hip together, until both are nearly level
    n = "single_leg_deadlift_"
    key(n + "stand", FOUR, 1, HANGS["top"], S0, S0, {**here, **beside}, SOLES, [0, .07], straight="rl", **bell); again(n + "go", n + "stand", ON2)
    key(n + "shift", ON, 1, HANGS["top"], S0, S0, {**here, **beside}, SOLES, [-.09, .07], straight="rl", **bell); again(n + "back", n + "shift", ON2)
    for m, tip, arm, knee, swing, kl in (("off", 2, "top", 5, 12, 20), ("back1", 13, "one", 9, 16, 42), ("peel", 4, "top", 6, 26, 44), ("q1", 22, "one", 12, 6, 30), ("mid", 42, "mid", 15, 0, 16), ("q3", 62, "q3", 17, 0, 9), ("low", 78, "low", 18, 0, 6)):
        b = radians(tip - swing); up = {"peel": {"heel_l": [W, .11, -.012], "ball_l": [B, .10, .126]}, "off": {"heel_l": [W, .04, -.002], "ball_l": [B, .037, .135]}, "back1": {"ball_l": [B, .15, -.06]}, "q1": {"ball_l": [None, .15, None]}}.get(m, {})
        key(n + m, ON, tip, HANGS[arm], leg(tip + knee - 2, knee, 2, ab=-5), leg(swing, kl, 4), {**here, **up}, ("sole_r",), [-.09, .07], straight="r" if "heel_l" in up else "rl", bone={} if "heel_l" in up else {"thigh_l>shin_l": [.03, -cos(b), -sin(b)]}, within={"shin": 5, "root": 8, "thigh": 30 if up else 16}, weigh=2, **bell, **(SAFE if up else {}))
        G[n + m]["free"] |= {"root": ["flexion", "side_bend", "rotation"], "shin_l": ["flexion", "rotation"] if up else []}
    out_and_back("single_leg_deadlift", [(0, "stand"), (.3, "go"), (.9, "shift"), (1.05, "off", 1), (1.25, "peel", 1), (1.55, "back1", 1), (1.85, "q1", 1), (2.35, "mid", 1), (2.85, "q3", 1), (3.5, "low")], 3.65, BOTH)

    # ---- deadlift with staggered feet: the left toes just behind the right heel, its heel up; the right leg carries the weight
    n = "b_stance_deadlift_"; stag = {**here, "heel_l": [W, .065, None], "ball_l": [B, 0, -.075]}; HB = {"heel_r": fl, "ball_r": fl, "ball_l": fl}
    for m, tip, knee, arm in (("top", 1, 6, "top"), ("q1", 20, 12, "q1"), ("mid", 42, 17, "mid"), ("low", 80, 26, "low")):
        key(n + m, HB, tip, HANGS[arm], leg(tip + knee - 2, knee, 2), leg(tip + knee - 4, knee + 16, 6, 28), stag, TIP, [-.04, .06], within={"shin": 10, "root": 8}, **bell)
    clip("b_stance_deadlift", [(0, n + "top"), (.3, n + "top"), (.9, n + "q1", 1), (1.5, n + "mid", 1), (2.5, n + "low"), (2.8, n + "low"), (3.6, n + "mid", 1), (4.1, n + "q1", 1), (4.7, n + "top")], 2.65, BOTH, loop=True)

    # ---- good morning: a dumbbell on each shoulder, its handle from front to back; the knees stay softly bent, the trunk tips from the hips
    n = "dumbbell_good_morning_"; stance = {"heel_r": [-.11, 0, 0], "heel_l": [.11, 0, 0], "ball_r": [-.13, 0, None], "ball_l": [.13, 0, None]}
    GRIPS = {"grip_r": ["hand_r", [-.0247, -.0639, .0456]], "grip_l": ["hand_l", [.0247, -.0639, .0456]], "sh_r": ["upper_arm_r", [0, 0, 0]], "sh_l": ["upper_arm_l", [0, 0, 0]]}
    for m, tip, knee in (("top", 1, 6), ("q1", 25, 12), ("mid", 50, 17), ("low", 80, 21)):
        x, y, z = lean([.0, .113, .07], tip); l = leg(tip + knee - 1, knee, 1, ab=4)
        rest = ({"upper_arm": {"flexion": 60, "abduction": 8, "rotation": 10}, "forearm": {"flexion": 142}, "radius": {"supination": -70}, "hand": {"flexion": -10}}, lean([.25, -.6, .75], tip), lean([-.02, .95, -.3], tip), lean([-1, 0, .28], tip))
        key(n + m, FOUR, tip, rest, l, l, stance, SOLES, [0, .07], [0, None, None], even=True, spots=GRIPS, meet={"grip_r>sh_r": [-x, y, z], "grip_l>sh_l": [x, y, z]}, within={"shin": 5, "root": 8, "hand": 45, "radius": 60}, **bell); G[n + m]["bones"] = 30
    clip("dumbbell_good_morning", [(0, n + "top"), (.3, n + "top"), (.95, n + "q1", 1), (1.6, n + "mid", 1), (2.5, n + "low"), (2.8, n + "low"), (3.7, n + "mid", 1), (4.3, n + "q1", 1), (4.9, n + "top")], 2.65, BOTH, loop=True)
