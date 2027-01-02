"""Corrections to arm exercises made before the grip was centred: the arms a little wider or further forward, so that no plate goes into the body.
It changes poses of the other files and has to be loaded after all of them, more_stand.py too: hence the z in the name."""


from copy import deepcopy
from math import cos, radians, sin


def add(L):
    P, G, C, M = (L[k] for k in "PGCM"); pose, clip, fingers = L["pose"], L["clip"], L["fingers"]; FEET, LEGS, UP, BOTH, GRIP, FLAT, ARMS, LEGS3B = (L[k] for k in ("FEET", "LEGS", "UP", "BOTH", "GRIP", "FLAT", "ARMS", "LEGS3B"))
    ENDS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    arm = lambda f, ab, rot, elbow, sup, dev=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev}}
    one = lambda q, s: {f"{j}_{s}": v for j, v in q.items()}
    def grip(n, ua, fa, bar, sides="rl", **more):
        """Upper arm, forearm and handle together, x away from the middle; bar: where the little-finger end of the handle points. The palm follows from the two, so that the wrist stays straight."""
        g = deepcopy(G.get(n) or {"free": {**ARMS}, "spread": .015, "bones": 70}); h = .2 / sum(v * v for v in bar) ** .5
        p = [bar[1] * fa[2] - bar[2] * fa[1], bar[2] * fa[0] - bar[0] * fa[2], bar[0] * fa[1] - bar[1] * fa[0]]; q = sum(v * v for v in p) ** .5; p = [.96 * a / q + 1.4 * h * b for a, b in zip(p, bar)]  # the handle lies a little across the palm
        for k, v in {"palms": 12, "limits": 1, "margin": 4, "spots": {**g.get("spots", {}), **ENDS}, "meet": {}, "bone": {}, "faces": {}, "within": {"hand": 20}, **more}.items(): g[k] = {**g.get(k, {}), **v} if isinstance(v, dict) else v
        for x in sides:
            turn = lambda v: [-v[0] if x == "r" else v[0], *v[1:]]
            g["bone"] |= {f"upper_arm_{x}>forearm_{x}": turn(ua), f"forearm_{x}>hand_{x}": turn(fa)}; g["faces"]["palm_face" if x == "r" else "palm_face_l"] = turn(p); g["meet"][f"bar_{x}>hub_{x}"] = [h * v for v in turn(bar)]
        G[n] = g
    def like(new, old, angles=None):
        """A new pose from an old one with other angles; the goals are copied."""
        q = P[old]; pose(new, q.get("base"), {**deepcopy(q.get("angles", {})), **(angles or {})}, **{k: v for k, v in q.items() if k not in ("base", "angles")})
        if old in G: G[new] = deepcopy(G[old])
    def way(n, ua=None, fa=None, sides="rl"):
        """Other directions for the upper arm and the forearm, x away from the middle."""
        for x in sides:
            m = -1 if x == "r" else 1
            for k, v in ((f"upper_arm_{x}>forearm_{x}", ua), (f"forearm_{x}>hand_{x}", fa)):
                if v: G[n]["bone"][k] = [m * v[0], *v[1:]]

    # ---- hammer curl: the dumbbells point straight to the front and back all the way
    HANG = ([.25, -1, .0], [.23, -1, .12], [0, -.12, -1])
    grip("hammer_curl_low", *HANG)
    for x, y in ("rl", "lr"):
        like(f"hammer_curl_half_{x}", f"hammer_curl_{x}", {f"forearm_{x}": {"flexion": 88}})
        for k, way3 in ((f"half_{x}", ([.22, -1, .09], [.04, .10, 1], [0, -1, .10])), (x, ([.14, -1, .14], [.0, .75, .66], [0, -.66, .75]))): grip(f"hammer_curl_{k}", *HANG, sides=y); grip(f"hammer_curl_{k}", *way3, sides=x)
    C["hammer_curl"]["keys"] = [(t + d, f"hammer_curl_{k}", *w) for x, d in (("r", 0), ("l", 2.9)) for t, k, *w in ((0, "low"), (.25, "low"), (.78, "half_" + x, 1), (1.3, x), (1.6, x), (2.25, "half_" + x, 1))] + [(5.8, "hammer_curl_low")]

    # ---- curl with both arms and with one: the forearms rise in front of the shoulders, the handle stays level across them
    for n, low, top, sides in (("biceps_curl", "curl_low", "curl_top", "rl"), ("single_arm_curl", "single_arm_curl_low", "single_arm_curl_top", "r")):
        el = lambda v: {"forearm": {"flexion": v}, "hand": {"flexion": 0, "deviation": -6}} if sides == "rl" else {"forearm_r": {"flexion": v}, "hand_r": {"flexion": 0, "deviation": -6}}
        like(f"clear_{n}_q1", low, el(45)); like(f"clear_{n}_half", top, el(88)); like(f"clear_{n}_top", top, el(128))
        grip(f"clear_{n}_q1", [.21, -1, .05], [.17, -.72, .68], [-1, 0, 0], sides); grip(f"clear_{n}_half", [.19, -1, .16], [.07, .08, 1], [-1, -.1, 0], sides); grip(f"clear_{n}_top", [.15, -1, .23], [.03, .76, .65], [-1, -.1, .1], sides)
        a, b, c, d = (.25, 1.4, 1.7, 3.4) if sides == "rl" else (.3, 1.4, 1.8, 3.4)
        C[n]["keys"] = [(0, low), (a, low), (a + .42, f"clear_{n}_q1", 1), (a + .7, f"clear_{n}_half", 1), (b, f"clear_{n}_top"), (c, f"clear_{n}_top"), (c + .7, f"clear_{n}_half", 1), (c + 1.1, f"clear_{n}_q1", 1), (d, low)]

    # ---- Zottman curl: wider at the bottom, where the palms turn; straight wrists at the top
    for n in ("sup", "side"): way(f"zottman_curl_low_{n}", [.29, -1, .05], [.26, -1, .18])
    way("zottman_curl_low_pro", [.26, -1, .15], [.23, -1, .30])
    TOP = ([.14, -1, .12], [.03, .75, .66])
    for k, bar in (("sup", [-1, -.1, .1]), ("side", [0, -.66, .75]), ("pro", [1, 0, 0])): grip("zottman_curl_top_" + k, *TOP, bar)
    grip("zottman_curl_half_sup", [.19, -1, .08], [.10, .02, 1], [-1, 0, 0]); grip("zottman_curl_half_pro", [.19, -1, .08], [.10, .02, 1], [1, 0, 0])

    # ---- inner curl
    way("standing_inner_biceps_curl_low", [.27, -1, .0], [.24, -1, .10]); way("standing_inner_biceps_curl_q1", [.27, -1, .0])

    # ---- incline curls: the elbows as far apart as in the right form of the comparison figure
    for k, ua, fa in (("low", [.25, -1, .0], [.24, -1, .14]), ("q1", [.25, -1, .03], [.22, -.66, .75]), ("half", [.25, -1, .07], [.20, .08, 1]), ("top", [.25, -1, .12], [.09, .74, .66])): way("incline_hammer_curl_" + k, ua, fa)
    for k, ua, fa, bar in (("low", [.32, -1, .0], [.30, -1, .14], [-.64, -.08, -.76]), ("q1", [.35, -1, .05], [.26, -.66, .75], [-.78, -.40, -.45]), ("half", [.38, -1, .10], [.18, .06, 1], [-.92, -.38, .04]), ("top", [.46, -1, .16], [.05, .74, .66], [-.98, -.15, .09])): grip("incline_curl_" + k, ua, fa, bar)

    # ---- kickback: the front knee bent over an upright shin, the other leg long behind, the free hand on the front thigh
    n = "triceps_kickback"; TIP = 62; FAR = .60; X = .105
    for k, el, ua, fa, bar in (("low", 84, [.27, -.33, -1], [.10, -.97, .20], [.0, -.20, -.97]), ("mid", 44, [.25, -.33, -1], [.17, -.86, -.46], [0, .46, -.86]), ("top", 4, [.22, -.33, -1], [.16, -.36, -.93], [0, .93, -.36])):
        m = f"{n}_{k}"; P[m]["angles"] = {**P[m]["angles"], "root": {"flexion": TIP}, "neck": {"flexion": -8}, "thigh_r": {"flexion": 42, "abduction": 2, "rotation": 2}, "shin_r": {"flexion": 8}, "foot_r": {"dorsiflexion": 26}, "thigh_l": {"flexion": 101, "abduction": 3, "rotation": 3}, "shin_l": {"flexion": 42}, "foot_l": {"dorsiflexion": 2},
            **one(arm(-20, 10, 0, el, -85), "r"), **one(arm(20, 20, -20, 60, -120), "l"), "hand_l": {"flexion": -45}}
        G[m] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 4, "foot": 25, "shin": 25, "thigh": 25, "hand_l": 30}, "spread": .03, "bones": 50, "soles": 40, "com": [0, .46],
            "spots": {"hipmid": ["pelvis", [0, 0, 0]], "lap": ["thigh_l", [0, -.29, .085]]}, "meet": {"flat_palm_l>lap": [0, 0, 0]}, "points": {"heel_r": [-X, 0, 0], "ball_r": [-X - .02, 0, None], "heel_l": [X, 0, FAR], "ball_l": [X + .02, 0, None]},
            "faces": {"sole_r": UP, "sole_l": UP, "palm_face_l": [0, -.75, -.66]}, "bone": {"spine_01>neck_01": [0, cos(radians(TIP)), sin(radians(TIP))], "thigh_l>shin_l": [.03, -.80, .60], "shin_l>foot_l": [.0, -1, -.05], "thigh_r>shin_r": [-.03, -.93, -.36], "shin_r>foot_r": [0, -.89, -.45], "upper_arm_l>forearm_l": [.45, -.75, -.45]}}
        grip(m, ua, fa, bar, "r", within={"hand_r": 20}, margin=3)

    # ---- clean: from the half squat the hips and knees straighten on long arms, the shoulders shrug, the elbows rise, turn under, and a shallow dip catches the dumbbells on the front of the shoulders
    n = "dumbbell_clean"; STRAIGHT = ([.27, -1, -.03], [.24, -1, .20], [0, -.2, -1]); RACK = ([.15, -.80, .60], [.05, 1, .08], [0, .08, 1])
    for k, tip, thigh, shin, foot, lift, a, d in (
            ("low", 42, 85, 65, 22, 0, ([.33, -1, .10], [.31, -1, .16], [0, -.1, -1]), arm(45, 12, 0, 6, -85)), ("hip", 20, 37, 30, 14, 2, ([.31, -1, .02], [.28, -1, .12], [0, -.1, -1]), arm(20, 10, 0, 6, -85)),
            ("long", 0, 2, 2, 1, 12, STRAIGHT, arm(2, 8, 0, 6, -85)), ("pull", 8, 18, 14, 4, 20, ([.58, -.50, -.42], [-.17, -.80, .55], [0, -.42, -.90]), arm(-28, 34, 0, 92, -85)),
            ("turn", 4, 16, 22, 10, 8, ([.45, -.82, -.30], [-.05, .25, .97], [0, -.97, .25]), arm(-18, 26, 0, 108, -85)), ("down", 6, 22, 26, 11, 3, ([.42, -.84, -.34], [-.05, -.55, .83], [0, -.83, -.55]), arm(-20, 24, 0, 60, -85)), ("soft", 10, 26, 26, 11, 2, ([.30, -1, -.06], [.25, -1, .34], [0, -.34, -1]), arm(4, 8, 0, 18, -85)), ("catch", 6, 24, 38, 20, 2, RACK, arm(42, 10, 0, 136, -85)), ("stand", 0, 4, 4, 1, 2, RACK, arm(42, 10, 0, 136, -85))):
        m = f"clear_{n}_{k}"; pose(m, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh": {"flexion": thigh, "abduction": 7, "rotation": 7}, "shin": {"flexion": shin, "rotation": -6}, "foot": {"dorsiflexion": foot}, "scapula": {"elevation": lift}, **d}, hold=FEET, reach=["thigh"]); grip(m, *a)
    clip(n, [(t, f"clear_{n}_{k}", *w) for t, k, *w in ((0, "low"), (.4, "low"), (.8, "hip", 1), (1.1, "long", 1), (1.4, "pull", 1), (1.65, "turn", 1), (1.95, "catch"), (2.1, "catch"), (2.6, "stand"), (3.1, "stand"), (3.6, "turn", 1), (3.9, "down", 1), (4.3, "soft", 1), (4.75, "hip", 1), (5.25, "low"))], 2.8, BOTH, loop=True)

    # ---- upright row: the dumbbells rise a hand's width in front of the chest
    way("upright_row_half", [.58, -.68, .54], [-.16, -.91, .42]); way("upright_row_top", [.90, .14, .56], [-.35, -.89, .25])

    # ---- side plank lateral raise: the dumbbell starts in front of the hip, not in it
    way("side_plank_lateral_raise_low", [.95, -.16, .44], [.95, -.16, .44], "r")
