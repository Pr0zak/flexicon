"""Presses, flies and triceps extensions with dumbbells: one arm on the flat bench, on a bench that falls towards the head, squeeze press, palms-in press, one arm overhead."""

def add(L):
    G, M = L["G"], L["M"]
    pose, clip = L["pose"], L["clip"]
    FEET, FLAT, LEGS, ARMS, BOTH, LIE = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "BOTH", "LIE"))
    fingers, GRIP = L["fingers"], L["GRIP"]
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    def arm(f, ab, rot, elbow, sup, pro=0, dev=0, fl=0): return {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}, "scapula": {"protraction": pro}}
    right = lambda a: {f"{j}_r": v for j, v in a.items()}
    def aim(n, ua, fa, palm, bar, sides="rl", spots={}, meet={}, faces={}, bone={}, **more):
        """Directions with x away from the middle; bar: where the little-finger end of the handle points. The handle lies a little across the palm."""
        h = .2 / sum(v * v for v in bar) ** .5; q = sum(v * v for v in palm) ** .5; palm = [.96 * p / q + 1.4 * h * b for p, b in zip(palm, bar)]
        b, f, t = {}, {}, {}
        for x in sides:
            m = -1 if x == "r" else 1; turn = lambda v: [m * v[0], *v[1:]]
            b |= {f"upper_arm_{x}>forearm_{x}": turn(ua), f"forearm_{x}>hand_{x}": turn(fa)}; f["palm_face" if x == "r" else "palm_face_l"] = turn(palm); t[f"bar_{x}>hub_{x}"] = [h * v for v in turn(bar)]
        G[n] = {"free": {**ARMS}, "spread": .015, "bones": 70, "palms": 12, "limits": 1, "margin": 4, "within": {"hand": 20}, "spots": {**HUBS, **spots}, "meet": {**t, **meet}, "faces": {**f, **faces}, "bone": {**b, **bone}, **({"even": True} if sides == "rl" else {}), **more}
    def run(n, times, mid, bells=BOTH, **kw): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in times], mid, bells, loop=True, **kw)
    FLATBENCH = dict(setup="long_bench", hold={"mid_back": {"prop": "pad"}, **FEET}, reach=["thigh"])

    # ---- one arm on the flat bench: the left hand lies on the stomach
    REST = {**fingers("r", GRIP), **fingers("l", {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 14), (2, 12), (3, 6))}), "upper_arm_l": {"flexion": 2, "abduction": 26, "rotation": -45}, "forearm_l": {"flexion": 82}, "radius_l": {"supination": -140}}
    BELLY = dict(sides="r", within={"hand_r": 20, "hand_l": 50}, spots={"belly": ["pelvis", [.035, .15, .194]]}, meet={"flat_palm_l>belly": [0, 0, 0]}, faces={"palm_face_l": [0, -1, 0]}, bone={"hand_l>middle_01_l": [-.9, .05, .30]})
    n = "one_arm_bench_press"
    for k, a, ua, fa in (("low", arm(-8, 58, 0, 88, -150, -8), [.72, -.20, .66], [.0, 1, .0]), ("half", arm(40, 30, 0, 60, -150, -2), [.60, .45, .58], [-.10, 1, .02]), ("top", arm(90, -7, 0, 7, -150, 4), [.12, 1, .05], [-.02, 1, .02])):
        pose(f"{n}_{k}", None, {**LIE, **REST, **right(a)}, **FLATBENCH); aim(f"{n}_{k}", ua, fa, [0, 0, 1], [1, 0, 0], **BELLY)
    run(n, [(0, "top"), (.3, "top"), (1.1, "half", 1), (1.9, "low"), (2.2, "low"), (2.9, "half", 1), (3.6, "top")], 2.05, ["r"], setup="long_bench")

    FLY = (("top", arm(90, -7, -90, 26, -5, 4), [.24, 1, .0], [-.22, 1, .0], [-1, -.22, 0]), ("half", arm(77, 39, -81, 23, 0, -2), [.75, .66, .0], [.386, .923, .0], [-.923, .386, 0]), ("low", arm(64, 85, -72, 20, 5, -8), [1, -.10, .0], [.94, .34, .0], [-.34, .94, 0]))
    FLYING = [(0, "top"), (.3, "top"), (1.1, "half", 1), (1.9, "low"), (2.2, "low"), (3.0, "half", 1), (3.8, "top")]
    n = "one_arm_fly"
    for k, a, ua, fa, palm in FLY: pose(f"{n}_{k}", None, {**LIE, **REST, **right(a)}, **FLATBENCH); aim(f"{n}_{k}", ua, fa, palm, [0, 0, 1], **BELLY)
    run(n, FLYING, 2.05, ["r"], setup="long_bench")

    # ---- squeeze press: palms to each other, the dumbbells side by side and touching; each hand is led along one line above the breastbone
    n = "squeeze_press"
    for k, up, z, a in (("low", 0.29, 0.05, arm(6, 15, -40, 100, -64, 6, 0, -15)),
                        ("q1", 0.345, 0.037, arm(16, 13, -40, 90, -62, 6, -1, -15)),
                        ("q2", 0.4, 0.024, arm(27, 10, -41, 78, -60, 6, -3, -15)),
                        ("half", 0.455, 0.011, arm(36, 6, -41, 65, -59, 6, -5, -15)),
                        ("q4", 0.505, -0.002, arm(45, 2, -40, 49, -60, 6, -8, -15)),
                        ("q5", 0.545, -0.014, arm(53, -4, -36, 33, -63, 6, -12, -15)),
                        ("q6", 0.569, -0.02, arm(57, -7, -34, 23, -65, 6, -14, -15)), ("top", 0.587, -0.025, arm(61, -11, -30, 12, -69, 6, -16, -15))):
        pose(f"{n}_{k}", "bar_grip", {**LIE, **a}, **FLATBENCH)
        # the palms turn with the forearms; the handles stay level and side by side
        G[f"{n}_{k}"] = {"free": {**ARMS}, "spread": .015, "even": True, "limits": 1, "margin": 4, "within": {"hand": 12}, "spots": {**HUBS, "chest": ["spine_05", [0, 0, 0]]}, "meet": {"bar_r>hub_r": [0, 0, .2], "bar_l>hub_l": [0, 0, .2], "hub_r>chest": [-.058, up, z], "hub_l>chest": [.058, up, z]}}
    run(n, [(0, "top"), (.3, "top"), (.52, "q6", 1), (.67, "q5", 1), (.86, "q4", 1), (1.08, "half", 1), (1.34, "q2", 1), (1.6, "q1", 1), (2.05, "low"), (2.4, "low"), (2.85, "q1", 1), (3.11, "q2", 1), (3.37, "half", 1), (3.61, "q4", 1), (3.8, "q5", 1), (3.96, "q6", 1), (4.2, "top")], 2.2, setup="long_bench")

    # ---- on the bench that falls towards the head, the shins over its raised end and between two rollers
    TILT = 25
    DOWNHILL = {**LIE, "neck": {"flexion": 0.4}, "root": {"flexion": -90 - TILT}, "thigh": {"flexion": 5, "abduction": 8, "rotation": 5}, "shin": {"flexion": 84}, "foot": {"dorsiflexion": 5}}
    def decline(n): M[n] |= {"lowest": .30, "slopes": [{"tilt": TILT, "size": [.28, .07, 1.26], "on": ["pelvis", "spine_01", "spine_02", "spine_03", "spine_04", "spine_05"], "along": -.125}], "pads": [["shin", [0, -.33, .085]], ["shin", [0, -.10, -.135]]]}
    n = "decline_fly"
    for k, a, ua, fa, palm in FLY:
        a["upper_arm"] = {**a["upper_arm"], "flexion": a["upper_arm"]["flexion"] - {"top": TILT, "half": 15, "low": 4}[k]}
        pose(f"{n}_{k}", "bar_grip", {**DOWNHILL, **a}); aim(f"{n}_{k}", ua, fa, palm, [0, 0, 1])
    run(n, FLYING, 2.05); decline(n)
    n = "decline_triceps_extension"
    for k, bend, fa, bar in (("top", 5, [.02, 1, -.06], [0, .06, 1]), ("half", 62, [.01, .45, -.9], [0, .9, .45]), ("low", 115, [.02, -.50, -.86], [0, .86, -.50])):
        pose(f"{n}_{k}", "bar_grip", {**DOWNHILL, **arm(90 - TILT, -4, 0, bend, -85)}); aim(f"{n}_{k}", [.04, 1, .0], fa, [-1, 0, 0], bar, within={"hand": 12, **({"forearm": 3} if k == "top" else {})})
    run(n, [(0, "top"), (.3, "top"), (1.1, "half", 1), (1.9, "low"), (2.2, "low"), (3.0, "half", 1), (3.8, "top")], 2.05); decline(n)

    # ---- standing press, palms to each other: the elbows start 35 degrees in front of the line of the shoulders
    n = "palms_in_press"
    for k, a, ua, fa in (("low", arm(40, 45, 30, 105, -60), [.76, -.25, .53], [-.02, 1, .0]), ("half", arm(85, 45, 30, 75, -70), [.62, .45, .45], [-.06, 1, -.02]), ("top", arm(165, 10, 10, 6, -85), [.14, 1, .02], [.03, 1, .0])):
        pose(f"{n}_{k}", "bar_grip", {**LEGS, **a}, hold=FEET, reach=["thigh"]); aim(f"{n}_{k}", ua, fa, [-1, 0, 0], [0, 0, 1], within={"hand": 20, "forearm": 3 if k == "top" else 30})
    run(n, [(0, "low"), (.3, "low"), (1.0, "half", 1), (1.7, "top"), (2.1, "top"), (2.9, "half", 1), (3.7, "low")], 1.9)

    # ---- one arm overhead: only the right elbow moves, the palm forward at the top; the left hand on the hip
    n = "one_arm_triceps_extension"
    for k, bend, fa, palm in (("top", 6, [.0, 1, -.04], [0, .04, 1]), ("half", 65, [-.12, .45, -.9], [0, .9, .45]), ("low", 118, [-.16, -.48, -.86], [0, .86, -.48])):
        pose(f"{n}_{k}", None, {**fingers("r", GRIP), **fingers("l", FLAT), **LEGS, **right(arm(165, 10, 0, bend, -150)), "upper_arm_l": {"flexion": -20, "abduction": 42, "rotation": -20}, "forearm_l": {"flexion": 85}, "radius_l": {"supination": -90}, "hand_l": {"flexion": -40}}, hold=FEET, reach=["thigh"])
        aim(f"{n}_{k}", [.10, 1, .05], fa, palm, [1, 0, 0], sides="r", spots={"crest": ["pelvis", [.155, .075, .03]]}, meet={"flat_palm_l>crest": [0, 0, 0]}, faces={"palm_face_l": [-1, -.2, 0]}, bone={"upper_arm_l>forearm_l": [.72, -.62, -.30]}, within={"hand_r": 20, **({"forearm_r": 3} if k == "top" else {})})
    run(n, [(0, "top"), (.3, "top"), (1.1, "half", 1), (1.9, "low"), (2.3, "low"), (3.0, "half", 1), (3.7, "top")], 2.1, ["r"])
