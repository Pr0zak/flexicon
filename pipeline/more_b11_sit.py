"""Dumbbell work sitting on a bench: press, side raise, curl, triceps press, bent-over rear raise; and the shoulder raise on a sloped bench."""

def add(L):
    P, G, M = (L[k] for k in ("P", "G", "M"))
    pose, clip, arms, bench = (L[k] for k in ("pose", "clip", "arms", "bench"))
    FLAT, ARMS, BOTH, SIT, BACK = (L[k] for k in ("FLAT", "ARMS", "BOTH", "SIT", "BACK"))
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    def key(n, setup, body, draft, ua, fa, palm, bar, **more):  # bar: where the little-finger end of the handle points (x away from the middle)
        h = .2 / sum(v * v for v in bar) ** .5; q = sum(v * v for v in palm) ** .5; palm = [.96 * p / q + 1.4 * h * b for p, b in zip(palm, bar)]  # the handle lies a little across the palm
        pose(n, "bar_grip", {**body, **draft}, setup=setup, hold=SIT, reach=["thigh"])
        arms(n, ua, fa, palm, **{"palms": 12, "limits": 1, "margin": 4, "spots": HUBS, "meet": {"bar_r>hub_r": [-h * bar[0], h * bar[1], h * bar[2]], "bar_l>hub_l": [h * v for v in bar]}, **more})
    def run(n, times, mid, bells=BOTH, **kw): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in times], mid, bells, loop=True, **kw)
    UPRIGHT = {"root": {"flexion": 2}, "thigh": {"flexion": 86, "abduction": 5, "rotation": 4}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}}
    LEANT = {**UPRIGHT, "root": {"flexion": -9}, "neck": {"flexion": 5}, "thigh": {"flexion": 76, "abduction": 9, "rotation": 6}, "shin": {"flexion": 86}}
    bench("b11sit_flat", -.31, 1.10, .42, .28); bench("b11sit_seat", .03, .42, .42, .32); bench("b11sit_bent", .32, 1.10, .42, .28)

    # ---- seated press: the back against an upright pad, palms forward, from beside the ears to straight arms
    n = "seated_dumbbell_press"
    for k, a, ua, fa in (("low", arm(10, 52, 60, 136, -150), [.54, -.82, .16], [.05, 1, -.02]), ("half", arm(40, 105, 65, 82, -150), [.90, .16, .32], [-.58, .80, -.26]), ("top", arm(35, 152, 70, 24, -150), [.24, .97, .04], [-.18, 1, -.12])):
        key(f"{n}_{k}", "b11sit_seat", {**LEANT, "pelvis": {"flexion": -12}, **{f"spine_0{i}": {"flexion": 4} for i in (1, 2, 3)}, "thigh": {"flexion": 64, "abduction": 14, "rotation": 8}}, a, ua, fa, [0, 0, 1], [1, 0, 0], **({"points": {"hub_r": [-.147, None, None], "hub_l": [.147, None, None]}} if k == "top" else {}))
    run(n, [(0, "low"), (.3, "low"), (1.0, "half", 1), (1.7, "top"), (2.1, "top"), (2.9, "half", 1), (3.7, "low")], 1.9, setup="b11sit_seat")
    M[n]["slopes"] = [{"tilt": -78, "size": [.28, .07, .66], "on": ["pelvis", *BACK], "along": .02}]

    # ---- seated side raise: from beside the bench out to the sides and a little forward, to shoulder height
    n = "seated_lateral_raise"
    for k, a, ua, fa, palm, bar in (("low", arm(2, 8, 2, 10, -85, -6), [.31, -1, .0], [.28, -1, .10], [-1, 0, 0], [0, 0, -1]), ("half", arm(8, 45, 0, 12, -110), [.76, -.62, .12], [.72, -.66, .22], [-.68, -.72, 0], [.1, 0, -1]), ("top", arm(12, 84, 0, 14, -150), [1, -.02, .20], [1, -.06, .32], [-.05, -1, 0], [.25, 0, -1])):
        key(f"{n}_{k}", "b11sit_flat", UPRIGHT, a, ua, fa, palm, bar, within={"forearm": 8})
    run(n, [(0, "low"), (.3, "low"), (1.0, "half", 1), (1.7, "top"), (2.1, "top"), (3.0, "half", 1), (3.9, "low")], 1.9, setup="b11sit_flat")

    # ---- seated curl: palms to the body until the dumbbells have passed the thighs, then they turn up
    n = "seated_dumbbell_curl"
    for k, a, ua, fa, palm, bar in (("low", arm(2, 8, 2, 8, -85, -6), [.31, -1, .0], [.28, -1, .10], [-1, 0, 0], [0, 0, -1]), ("q1", arm(2, 8, 2, 50, -80, -4), [.28, -1, .0], [.24, -.72, .72], [-1, 0, 0], [0, -.72, -.72]),
                                    ("half", arm(4, 8, 4, 90, -50), [.25, -1, .03], [.20, .02, 1], [-.75, .66, 0], [-.66, -.75, 0]), ("top", arm(8, 6, 8, 126, -14), [.22, -1, .08], [.16, .76, .64], [0, .64, -.76], [-1, 0, 0])):
        key(f"{n}_{k}", "b11sit_flat", UPRIGHT, a, ua, fa, palm, bar)
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.25, "half", 1), (1.8, "top"), (2.2, "top"), (3.0, "half", 1), (3.6, "q1", 1), (4.2, "low")], 2.0, setup="b11sit_flat")

    # ---- seated triceps press: one dumbbell hanging from both palms, lowered behind the head by bending the elbows only
    n = "seated_triceps_press"
    for k, bend, ua, fa, face, w in (("top", 24, [.11, 1, .17], [-.10, 1, -.24], [-.6, .8, 0], .085), ("mid", 70, [.14, 1, .20], [-.22, .40, -1], [-.55, .8, .25], .075), ("low", 108, [.17, 1, .24], [-.24, -.26, -1], [-.5, .7, .5], .07)):
        m = f"{n}_{k}"; pose(m, None, {**FLAT, **LEANT, "root": {"flexion": -13}, "neck": {"flexion": 5}, "thigh": {"flexion": 72, "abduction": 12, "rotation": 6}, "upper_arm": {"flexion": 168, "abduction": 8, "rotation": 0}, "forearm": {"flexion": bend}, "radius": {"supination": -90}, "hand": {"flexion": -50}}, setup="b11sit_seat", hold=SIT, reach=["thigh"])
        arms(m, ua, fa, face, spread=.03, palms=15, bones=50, limits=1, margin=3 if k == "top" else 4, **({"within": {"forearm": 4}} if k == "top" else {}), points={"flat_palm_r": [-w, None, None], "flat_palm_l": [w, None, None]})
    run(n, [(0, "top"), (.3, "top"), (1.1, "mid", 1), (1.9, "low"), (2.3, "low"), (3.0, "mid", 1), (3.7, "top")], 2.1, ["both"], setup="b11sit_seat")
    M[n]["slopes"] = [{"tilt": -77, "size": [.28, .07, .48], "on": ["pelvis", *BACK], "along": .07}]

    # ---- seated rear raise: at the end of the bench, bent far forward, the arms go from hanging beside the lower legs to level
    n = "seated_rear_delt_raise"
    BENT = {"root": {"flexion": 64}, "spine": {"flexion": 1.5}, "neck": {"flexion": -4}, "thigh": {"flexion": 139, "abduction": 4, "rotation": 0}, "shin": {"flexion": 66}, "foot": {"dorsiflexion": -10}}
    for k, pro, a, ua, fa, palm in (("low", 8, arm(66, 6, 0, 14, -88), [.24, -1, .0], [.13, -1, .0], [-1, 0, 0]), ("half", -2, arm(44, 44, 0, 14, -66), [.84, -.54, .03], [.66, -.75, .06], [-.75, -.66, 0]), ("top", -12, arm(8, 84, 0, 14, -40), [1, .03, .03], [1, -.16, .07], [-.16, -1, 0])):
        key(f"{n}_{k}", "b11sit_bent", BENT, {**a, "scapula": {"protraction": pro, "elevation": -6}}, ua, fa, palm, [0, 0, -1], within={"hand": 20})
    run(n, [(0, "low"), (.3, "low"), (.95, "half", 1), (1.6, "top"), (2.3, "top"), (3.1, "half", 1), (3.9, "low")], 1.95, setup="b11sit_bent")

    # ---- incline shoulder raise: straight arms over the shoulders; only the shoulder blades slide forward, off the pad, and back
    n = "incline_shoulder_raise"; BENCH = {**{k: v for k, v in P["incline_low"]["angles"].items() if k in ("shin", "foot")}, "neck": {"flexion": -.2}, "root": {"flexion": -57}, "thigh": {"flexion": 35, "abduction": 14, "rotation": 8}}
    for k, pro, up, f in (("low", -10, 0, 145), ("top", 17, 6, 136)):
        key(f"{n}_{k}", "seat", BENCH, {**arm(f, -7, 0, 4, -150), "scapula": {"protraction": pro, "elevation": up}}, [.17, 1, .0], [.07, 1, .0], [0, 0, 1], [1, 0, 0], within={"forearm": 3})
    run(n, [(0, "low"), (.3, "low"), (1.3, "top"), (2.3, "top"), (3.5, "low")], 1.8, setup="seat")
    M[n]["slopes"] = [{**L["LEAN"][0], "tilt": -43}]
