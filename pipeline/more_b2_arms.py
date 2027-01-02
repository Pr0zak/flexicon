"""Standing arm work with dumbbells: Arnold press, Zottman curl, reverse curl, cross-body curl, triceps kickback; and the side bend."""
from math import cos, radians, sin

def add(L):
    P, G = (L[k] for k in ("P", "G"))
    pose, clip, arms = (L[k] for k in ("pose", "clip", "arms"))
    FEET, FLAT, LEGS, ARMS, UP, BOTH, SIDE, OUT = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "UP", "BOTH", "SIDE", "OUT"))
    fingers, GRIP = L["fingers"], L["GRIP"]
    ENDS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    def key(n, draft, ua, fa, palm, sides="rl", bar=None, **more):  # bar: where the little-finger end of the handle points (x away from the middle)
        if bar:
            h = .2 / sum(v * v for v in bar) ** .5; more = {"palms": 12, "limits": 1, "margin": 4, "spots": ENDS, "meet": {"bar_r>hub_r": [-h * bar[0], h * bar[1], h * bar[2]], "bar_l>hub_l": [h * v for v in bar]}, **more}
        pose(n, "bar_grip", {**LEGS, **draft}, hold=FEET, reach=["thigh"]); arms(n, ua, fa, palm, sides=sides, **{"palms": 50, **more})
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}

    # ---- Arnold press: palms to the face at the bottom, to each other half way, forward at the top; the elbows travel out as the palms turn
    n = "arnold_press_"
    key(n + "low", arm(27, 4, 0, 135, -14), [.14, -.90, .42], [-.10, .93, .36], [0, 0, -1], bar=[-1, 0, 0])
    key(n + "q1", arm(58, 20, 20, 122, -35), [.56, -.66, .46], [-.14, .97, .14], [-.7, 0, -.7], bar=[-.7, 0, .7])
    key(n + "mid", arm(35, 70, 50, 105, -75), [.86, -.10, .42], [-.14, .98, -.06], [-1, 0, 0], bar=[0, 0, 1])
    key(n + "q3", arm(45, 100, 62, 75, -115), [.78, .56, .26], [-.38, .91, -.12], [-.7, 0, .7], bar=[.7, 0, .7])
    key(n + "top", arm(35, 152, 70, 24, -150), [.24, .97, .07], [-.18, 1, -.05], [0, 0, 1], bar=[1, 0, 0], points={"hub_r": [-.147, None, None], "hub_l": [.147, None, None]})
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.75, n + "q1", 1), (1.15, n + "mid", 1), (1.55, n + "q3", 1), (2.1, n + "top"), (2.5, n + "top"), (3.1, n + "q3", 1), (3.6, n + "mid", 1), (4.1, n + "q1", 1), (4.6, n + "low")], 2.3, BOTH, loop=True)

    # ---- Zottman curl: up with the palms up, a turn at the top, down with the palms down, a turn back at the bottom
    n = "zottman_curl_"; down, up = ([.24, -1, .05], [.22, -1, .18]), ([.16, -1, .06], [.08, .74, .66])
    for m, sup, face in (("sup", -14, 1), ("side", -85, 0), ("pro", -150, -1)):
        key(n + "low_" + m, arm(2, 4, 2, 8, sup, -4), *(down if m != "pro" else ([.21, -1, .14], [.18, -1, .28])), {"sup": [0, 0, 1], "side": [-1, 0, 0], "pro": [-.4, 0, -.9]}[m], bar={"sup": [-1, 0, 0], "side": [0, 0, -1], "pro": [.9, 0, -.4]}[m])  # palms back: the dumbbells pass in front of the thighs
        key(n + "top_" + m, arm(8, 5, 6, 126, sup, 0), *up, [-1, 0, 0] if not face else [0, .66 * face, -.74 * face], bar=[-face, 0, 0] if face else [0, -.66, .74])
    for m, sup, face in (("sup", -14, 1), ("pro", -150, -1)): key(n + "half_" + m, arm(5, 5, 4, 82, sup), [.17, -1, .04], [.14, -.04, 1], [0, face, .04 * face], bar=[-face, 0, 0])
    clip(n[:-1], [(0, n + "low_sup"), (.3, n + "low_sup"), (.85, n + "half_sup", 1), (1.4, n + "top_sup"), (1.6, n + "top_sup"), (1.95, n + "top_side", 1), (2.3, n + "top_pro"), (2.5, n + "top_pro"), (3.3, n + "half_pro", 1), (4.1, n + "low_pro"), (4.3, n + "low_pro"), (4.65, n + "low_side", 1), (5.0, n + "low_sup")], 2.4, BOTH, loop=True)

    # ---- reverse curl: palms back at the bottom, and away from the body at the top
    n = "reverse_curl_"
    key(n + "low", arm(8, 2, 2, 10, -150), [.18, -1, .21], [.14, -1, .34], [-.2, 0, -1], bar=[1, 0, -.2])
    key(n + "half", arm(6, 4, 4, 82, -150), [.15, -1, .06], [.10, -.04, 1], [0, -1, -.04], bar=[1, 0, 0])
    key(n + "top", arm(8, 5, 6, 128, -150), [.15, -1, .06], [.08, .84, .54], [0, -.54, .84], bar=[1, 0, 0])
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.9, n + "half", 1), (1.5, n + "top"), (1.9, n + "top"), (2.75, n + "half", 1), (3.6, n + "low")], 1.7, BOTH, loop=True)

    # ---- cross-body curl, one arm after the other: the elbow moves a little forward and the dumbbell goes up across the chest towards the other shoulder, palm to the body; the other one hangs
    n = "cross_body_curl_"; right = lambda f, ab, rot, elbow, dev: {**SIDE, **{f"{j}_r": {k: v - SIDE.get(j, {}).get(k, 0) for k, v in a.items()} for j, a in arm(f, ab, rot, elbow, -85, dev).items()}}
    key(n + "low", SIDE, *OUT, sides="rl")
    key(n + "half", right(16, 6, -25, 82, 0), [.20, -1, .30], [-.40, -.05, 1], [-1, 0, -.40], sides="r")
    key(n + "top", right(28, 8, -40, 120, 0), [.26, -.84, .46], [-.66, .52, .56], [-.60, 0, -.66], sides="r")
    for m in ("low", "half", "top"): G[n + m]["bone"] |= {"upper_arm_l>forearm_l": OUT[0], "forearm_l>hand_l": OUT[1]}
    for m in ("half", "top"):  # the left arm: the mirror image
        q = P[n + m]; P[f"{n}{m}_l"] = {**q, "angles": {(j[:-2] + "_l" if j[-2:] == "_r" else j): v for j, v in q["angles"].items()}}; G[f"{n}{m}_l"] = {"mirror": n + m}
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.9, n + "half", 1), (1.5, n + "top"), (1.8, n + "top"), (2.45, n + "half", 1), (3.1, n + "low"), (3.3, n + "low"), (3.9, n + "half_l", 1), (4.5, n + "top_l"), (4.8, n + "top_l"), (5.45, n + "half_l", 1), (6.1, n + "low")], 1.65, BOTH, loop=True)

    # ---- kickback: left foot ahead, left hand on the left thigh, the trunk far forward; the right upper arm stays beside it, about parallel
    n = "triceps_kickback_"; TIP = 66; FAR = .44
    for m, elbow, ua, fa in (("low", 88, [.23, -.24, -1], [.14, -1, .16]), ("mid", 46, [.23, -.24, -1], [.20, -.84, -.60]), ("top", 4, [.23, -.24, -1], [.15, -.20, -1])):
        pose(n + m, None, {**fingers("r", GRIP), **fingers("l", FLAT), "root": {"flexion": TIP}, "neck": {"flexion": -10},
            "thigh_r": {"flexion": 56, "abduction": 3, "rotation": 4}, "shin_r": {"flexion": 12}, "foot_r": {"dorsiflexion": 22}, "thigh_l": {"flexion": 98, "abduction": 3, "rotation": 4}, "shin_l": {"flexion": 42}, "foot_l": {"dorsiflexion": 10},
            "upper_arm_r": {"flexion": -26, "abduction": 8}, "forearm_r": {"flexion": elbow}, "radius_r": {"supination": -85}, "upper_arm_l": {"flexion": 50, "abduction": 10, "rotation": -20}, "forearm_l": {"flexion": 40}, "radius_l": {"supination": -140}, "hand_l": {"flexion": -40}}, hold=FEET, reach=[])
        G[n + m] = {"free": {**ARMS, **L["LEGS3B"], "root": ["flexion"]}, "within": {"root": 8, "foot": 25, "shin": 30, "thigh": 30}, "spread": .03, "bones": 60, "soles": 40, "palms": 25,
            "spots": {"hipmid": ["pelvis", [0, 0, 0]], "lap": ["thigh_l", [0, -.30, .085]]}, "meet": {"flat_palm_l>lap": [0, 0, 0]}, "points": {"heel_r": [-.10, 0, 0], "ball_r": [-.125, 0, None], "heel_l": [.10, 0, FAR], "ball_l": [.115, 0, None], "hipmid": [0, None, .14]},
            "faces": {"sole_r": UP, "sole_l": UP, "palm_face": [1, 0, 0]}, "com": [0, .32],
            "bone": {"spine_01>neck_01": [0, cos(radians(TIP)), sin(radians(TIP))], "upper_arm_r>forearm_r": [-ua[0], *ua[1:]], "forearm_r>hand_r": [-fa[0], *fa[1:]]}}
    clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.85, n + "mid", 1), (1.4, n + "top"), (1.9, n + "top"), (2.6, n + "mid", 1), (3.3, n + "low")], 1.65, ["r"], loop=True)

    # ---- side bend: a dumbbell in the right hand, the left hand behind the head; the trunk bends to the right over still hips
    n = "dumbbell_side_bend_"; SHARE = (2.5, 7, 9, 9, 7)
    for m, u, ua, fa in (("up", 0, [.22, -1, 0], [.19, -1, .08]), ("half", .5, [.12, -1, 0], [.11, -1, .08]), ("down", 1, [.03, -1, .02], [.02, -1, .10])):
        pose(n + m, None, {**fingers("r", GRIP), **fingers("l", FLAT), **LEGS, "thigh": {"flexion": 4, "abduction": 7, "rotation": 8}, **{f"spine_0{i + 1}": {"side_bend": -v * u} for i, v in enumerate(SHARE)},
            **{f"{j}_r": a for j, a in SIDE.items()}, "upper_arm_l": {"flexion": 50, "abduction": 92, "rotation": 50}, "forearm_l": {"flexion": 125}, "radius_l": {"supination": -60}}, hold=FEET, reach=["thigh"])
        G[n + m] = {"free": ARMS, "spread": .05, "bones": 70, "palms": 25, "spots": {"skull": ["head", [.075, .11, -.14]]}, "meet": {"flat_palm_l>skull": [0, 0, 0]}, "faces": {"palm_face": [1, 0, 0], "palm_face_l": [-.3, 0, 1]},
            "bone": {"upper_arm_r>forearm_r": [-ua[0], *ua[1:]], "forearm_r>hand_r": [-fa[0], *fa[1:]]}}
    clip(n[:-1], [(0, n + "up"), (.3, n + "up"), (1.1, n + "half", 1), (1.9, n + "down"), (2.3, n + "down"), (3.1, n + "half", 1), (3.9, n + "up")], 2.1, ["r"], loop=True)
