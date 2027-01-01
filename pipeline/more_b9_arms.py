"""Dumbbell arm and shoulder work: floor fly, drag curl, Cuban rotation, seated wrist curls and the rear raise face down on a sloped bench."""
from math import cos, radians, sin

def add(L):
    G = L["G"]
    pose, clip, arms, bench, hinge, onfeet = (L[k] for k in ("pose", "clip", "arms", "bench", "hinge", "onfeet"))
    FEET, FLAT, LEGS, ARMS, BOTH, SIT, UP, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "BOTH", "SIT", "UP", "fl"))
    fingers, GRIP, BACK = L["fingers"], L["GRIP"], L["BACK"]
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    run = lambda n, times, mid, bells=BOTH, **kw: clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in times], mid, bells, loop=True, **kw)

    # ---- floor fly: the fly on the floor, knees bent; the arms open until the backs of the upper arms meet the floor
    n = "dumbbell_floor_fly"; W = {"within": {"hand": 20}, "spots": HUBS, "meet": both("bar", "hub", [0, 0, .2]), "palms": 10}
    FLOOR = {"root": {"flexion": -91}, "neck": {"flexion": 2}, "spine": {"flexion": 2}, "thigh": {"flexion": 43, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 110, "rotation": -20}, "foot": {"dorsiflexion": -23}}
    for k, pro, a, ua, fa, palm in (("top", 4, arm(90, -7, -90, 26, -5), [.24, 1, .0], [-.22, 1, .0], [-1, -.22, 0]), ("q1", 1, arm(84, 16, -86, 25, -3), [.55, .84, .0], [.13, .99, .0], [-.99, .13, 0]),
                                    ("half", -2, arm(77, 39, -81, 23, 0), [.80, .60, .0], [.45, .89, .0], [-.89, .45, 0]), ("q3", -5, arm(70, 62, -76, 21, 2), [.97, .25, .0], [.76, .65, .0], [-.65, .76, 0]), ("low", -8, arm(64, 85, -72, 20, 5), [1, -.25, .0], [.95, .26, .0], [-.26, .95, 0])):
        pose(f"{n}_{k}", "bar_grip", {**FLOOR, **a, "scapula": {"protraction": pro}}, hold={"upper_back": fl, **FEET}, reach=["thigh"]); arms(f"{n}_{k}", ua, fa, palm, **W)
    run(n, [(0, "top"), (.3, "top"), (.8, "q1", 1), (1.15, "half", 1), (1.55, "q3", 1), (2.1, "low"), (2.4, "low"), (2.95, "q3", 1), (3.35, "half", 1), (3.7, "q1", 1), (4.2, "top")], 2.25)

    # ---- drag curl: the dumbbells go straight up close to the front of the body, so the elbows have to travel back
    n = "dumbbell_drag_curl"
    for k, a, pro, at, fore in (("low", arm(12, 4, 2, 6, -14, -6), -4, (.225, -.475, .185), [.10, -1, .25]), ("q1", arm(2, 6, 4, 38, -14, -6), -6, (.235, -.40, .19), None), ("half", arm(-10, 8, 6, 66, -14, -4), -9, (.245, -.29, .19), None),
                                ("q3", arm(-20, 9, 8, 90, -14, -2), -11, (.25, -.175, .20), None), ("top", arm(-26, 10, 10, 108, -14, 0), -13, (.25, -.065, .205), None)):
        pose(f"{n}_{k}", "bar_grip", {**LEGS, **a, "scapula": {"protraction": pro}}, hold=FEET, reach=["thigh"])
        G[f"{n}_{k}"] = {"free": {**ARMS}, "spread": .05, "limits": 1, "margin": 4, "even": True, "within": {"hand": 14}, "spots": {**HUBS, "chest": ["spine_05", [0, 0, 0]]},
            "meet": {**both("bar", "hub", [-.2, 0, 0]), "hub_r>chest": [-at[0], *at[1:]], "hub_l>chest": list(at)}, **({"bone": both("forearm", "hand", fore), "bones": 4} if fore else {})}
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.15, "half", 1), (1.5, "q3", 1), (1.95, "top"), (2.5, "top"), (3.05, "q3", 1), (3.5, "half", 1), (4.0, "q1", 1), (4.6, "low")], 2.2)

    # ---- Cuban rotation with the right arm: the upper arm stays level out to the side, the forearm turns from hanging to above the shoulder
    n = "dumbbell_cuban_rotation"; TIP = 22
    for k, rot, up in (("low", -62, -90), ("q1", -22, -48), ("half", 18, -8), ("q3", 48, 24), ("top", 70, 50)):
        a = radians(up); fa = [-.02, sin(a), cos(a)]; face = [0, -cos(a), sin(a)]
        pose(f"{n}_{k}", None, {**fingers("r", GRIP), **fingers("l", FLAT), **hinge(TIP, 16, 4, -6), "upper_arm_r": {"flexion": 20, "abduction": 84, "rotation": rot}, "forearm_r": {"flexion": 90}, "radius_r": {"supination": -150}, "upper_arm_l": {"flexion": 22, "abduction": 6}, "forearm_l": {"flexion": 8}, "radius_l": {"supination": -90}}, hold=FEET, reach=["thigh"])
        onfeet(f"{n}_{k}", com=.07, bones=160, palms=5, spread=.01, within={"root": 4, "hand": 20}, spots=HUBS, meet={"bar_r>hub_r": [-.2, 0, 0]}, points={**side("heel", .13, 0, 0), **side("ball", .15, 0, None)}, faces={"palm_face": face, "palm_face_l": [-1, 0, 0]},
               bone={"upper_arm_r>forearm_r": [-1, 0, .22], "forearm_r>hand_r": [-fa[0], *fa[1:]], "upper_arm_l>forearm_l": [.18, -1, .04], "forearm_l>hand_l": [.10, -1, .12], "spine_01>neck_01": [0, cos(radians(TIP)), sin(radians(TIP))]})
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.15, "half", 1), (1.55, "q3", 1), (2.1, "top"), (2.5, "top"), (3.1, "q3", 1), (3.55, "half", 1), (4.0, "q1", 1), (4.6, "low")], 2.3, ["r"])

    # ---- wrist curls: sitting at the end of a bench, the forearms on the thighs, the hands past the knees; only the wrists move
    bench("b9arms_seat", .23, 1.10, .42, .28)
    for n, way, past, lean, hi, lo, KEYS in (("wrist_curl", -1, .07, 36, .115, .066, (("low", -52, -17, 11), ("half", 3, 6, -14), ("top", 58, 4, -18))), ("reverse_wrist_curl", 1, .085, 41, .112, .066, (("low", 42, -168, -20), ("half", -5, -168, -20), ("top", -52, -168, -20)))):
        for k, bend, sup, dev in KEYS:
            pose(f"{n}_{k}", "bar_grip", {"root": {"flexion": lean}, "spine": {"flexion": 3}, "neck": {"flexion": 2}, "thigh": {"flexion": 116, "abduction": 13, "rotation": 4}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}, **arm(36, -6, 3, 74, sup, dev, bend)}, setup="b9arms_seat", hold=SIT, reach=["thigh"])
            G[f"{n}_{k}"] = {"free": {**ARMS, "hand": ["deviation"], "root": ["flexion"], "thigh": ["flexion"]}, "spread": .02, "even": True, "limits": 1, "margin": 4, "within": {"root": 5, "thigh": 20},
                "points": {**side("seat", None, .42, None), **side("heel", None, 0, None)}, "spots": {**HUBS, **{f"{a}_{x}": [f"{j}_{x}", [0, 0, 0]] for a, j in (("elbow", "forearm"), ("wrist", "hand")) for x in "rl"}, **{f"lap_{x}": [f"thigh_{x}", [0, -.42 + .245 - past, hi]] for x in "rl"}, **{f"knee_top_{x}": [f"thigh_{x}", [0, -.42 - past, lo]] for x in "rl"}},
                "meet": {**both("bar", "hub", [.2 * way, 0, 0]), **both("elbow", "lap", [0, 0, 0]), **both("wrist", "knee_top", [0, 0, 0])}}
            if k == "half": G[f"{n}_{k}"]["points"] |= {f"{a}_{x}": [None, None, None] for a in ("elbow", "wrist") for x in "rl"}
            else: G[f"{n}_{k}"] |= {"like": [f"{n}_half", [f"{a}_{x}" for a in ("elbow", "wrist", "seat", "heel") for x in "rl"]], "points": {}, "meet": both("bar", "hub", [.2 * way, 0, 0])}  # the forearms and the trunk stay where they are
        run(n, [(0, "low"), (.3, "low"), (.9, "half", 1), (1.5, "top"), (2.0, "top"), (2.8, "half", 1), (3.6, "low")], 1.75, setup="b9arms_seat")

    # ---- rear raise lying: chest on a bench at 30 degrees, the arms go from hanging to level, out to the sides
    n = "lying_rear_lateral_raise"
    PRONE = {"root": {"flexion": 60}, "neck": {"flexion": -10}, "thigh": {"flexion": 2, "abduction": 4, "rotation": -14}, "shin": {"flexion": 6}, "foot": {"dorsiflexion": 25, "inversion": 8}, "toes": {"extension": 44}}
    for k, pro, a, ua, fa, palm in (("low", 8, arm(58, 4, 0, 14, -88), [.27, -1, .0], [.02, -1, .04], [-1, -.02, 0]), ("half", -2, arm(40, 44, 0, 14, -66), [.84, -.54, .03], [.66, -.75, .06], [-.75, -.66, 0]), ("top", -12, arm(6, 84, 0, 14, -40), [1, .03, .03], [1, -.22, .07], [-.22, -1, 0])):
        pose(f"{n}_{k}", "bar_grip", {**PRONE, **a, "scapula": {"protraction": pro}}, hold={"ball": fl}); arms(f"{n}_{k}", ua, fa, palm, within={"hand": 20}, spots=HUBS, meet=both("bar", "hub", [0, 0, -.2]), palms=10, free={**ARMS, "foot": ["inversion"], "toes": ["extension"]}, faces={"toes_r": UP, "toes_l": UP}, soles=40)
    run(n, [(0, "low"), (.3, "low"), (.95, "half", 1), (1.6, "top"), (2.1, "top"), (2.9, "half", 1), (3.7, "low")], 1.85)
    L["M"][n]["slopes"] = [{"tilt": 30, "size": [.26, .07, .80], "on": BACK, "along": -.16}]
