"""The further exercises. add() gets the names of poses.py (P, C, G, M, SETUPS, pose, between ...)."""

def add(g):
    P, C, G, M, SETUPS, pose, between, FEET, ARMS = (g[k] for k in ("P", "C", "G", "M", "SETUPS", "pose", "between", "FEET", "ARMS"))
    UP = [0, 1, 0]; BOTH = ["r", "l"]
    def S(d):  # an angle given for one side replaces the one for both (pose() would add them)
        out = {}
        for j, v in d.items():
            if any(f"{j}_{x}" in d for x in "rl"): out |= {f"{j}_{x}": v for x in "rl" if f"{j}_{x}" not in d}
            else: out[j] = v
        return out
    def clip(name, keys, mid, bells=(), **kw):
        C[name] = dict(keys=keys, **kw); M[name] = {"mid": mid, **({"bells": list(bells)} if bells else {})}

    # ---- rows with two dumbbells: hinged at the hips, sole flat (foot = root - thigh + shin)
    def hinge(t, shin, foot, neck=-10): return {"root": {"flexion": t}, "neck": {"flexion": neck}, "thigh": {"flexion": t + shin - foot, "abduction": 4, "rotation": 3}, "shin": {"flexion": shin}, "foot": {"dorsiflexion": foot}}
    for n, t, turn, low, top in (
        ("row_palms_in", 66, -85, {"flexion": 53, "abduction": 1}, ({"flexion": -34, "abduction": 8}, 82)),
        ("row_two", 66, -150, {"flexion": 57, "abduction": 2}, ({"flexion": -30, "abduction": 22}, 84)),
        ("row_elbows_out", 72, -150, {"flexion": 66, "abduction": 4}, ({"flexion": -4, "abduction": 68}, 88))):
        pose(n + "_low", "bar_grip", {**hinge(t, 20, 0 if t > 70 else 3), "upper_arm": low, "forearm": {"flexion": 6}, "radius": {"supination": turn}, "scapula": {"protraction": 8}}, hold=FEET, reach=["thigh"])
        pose(n + "_top", n + "_low", {"upper_arm": top[0], "forearm": {"flexion": top[1]}, "scapula": {"protraction": -12}})
        clip(n, [(0, n + "_low"), (.25, n + "_low"), (1.3, n + "_top"), (1.6, n + "_top"), (3.1, n + "_low")], 1.45, BOTH, loop=True)
    # palms in: the knees well bent, the trunk a little higher, the elbows never quite straight
    pose("row_palms_in_low", "bar_grip", {"root": {"flexion": 56}, "neck": {"flexion": -8}, "thigh": {"flexion": 96, "abduction": 6, "rotation": 3}, "shin": {"flexion": 53}, "foot": {"dorsiflexion": 13},
         "upper_arm": {"flexion": 36, "abduction": 18}, "forearm": {"flexion": 30}, "radius": {"supination": -85}, "scapula": {"protraction": 6}}, hold=FEET, reach=["thigh"])
    pose("row_palms_in_top", "row_palms_in_low", {"upper_arm": {"flexion": -40, "abduction": 18}, "forearm": {"flexion": 84}, "scapula": {"protraction": -12}})

    # ---- standing arm work, one arm after the other
    LEGS = {"thigh": {"flexion": 4, "abduction": 3, "rotation": 4}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 1}}
    def sides(n, base, up, times=(.25, 1.3, 1.6, 2.9)):
        pose(n + "_low", "bar_grip", {**LEGS, **base}, hold=FEET, reach=["thigh"])
        for s in "rl": pose(f"{n}_{s}", n + "_low", {f"{j}_{s}": v for j, v in up.items()})
        a, b, c, d = times
        clip(n, [(0, n + "_low"), (a, n + "_low"), (b, n + "_r"), (c, n + "_r"), (d, n + "_low"), (d + a, n + "_low"), (d + b, n + "_l"), (d + c, n + "_l"), (2 * d, n + "_low")], (b + c) / 2, BOTH, loop=True)
    sides("hammer_curl", {"upper_arm": {"flexion": 2, "abduction": 4}, "forearm": {"flexion": 8}, "radius": {"supination": -85}, "hand": {"deviation": -6}},
          {"upper_arm": {"flexion": 8, "abduction": 5, "rotation": 6}, "forearm": {"flexion": 126}, "hand": {"deviation": 0}})
    sides("front_raise", {"upper_arm": {"flexion": 16, "abduction": 0}, "forearm": {"flexion": 10}, "radius": {"supination": -150}, "hand": {"flexion": 0}},
          {"upper_arm": {"flexion": 86, "abduction": 0}})

    # ---- calf raise: the balls of the feet on a board, the heels from the floor to as high as they go
    SETUPS["board"] = {"props": [{"id": "board", "kind": "box", "at": [0, .025, .20], "size": [.60, .05, .13], "finish": "wood", "edge": .005}]}
    def calf(n, root, foot, toes): pose(n, "bar_grip", {"root": {"flexion": root}, "thigh": {"flexion": 3, "abduction": 3, "rotation": 4}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": foot}, "toes": {"extension": toes},
        "upper_arm": {"flexion": root + 1, "abduction": 5}, "forearm": {"flexion": 5}, "radius": {"supination": -90}}, setup="board", hold={"ball": {"prop": "board"}})
    calf("calf_low", 7, 19, -10); calf("calf_top", 7, -26, 32); between("calf_mid", "calf_low", "calf_top", .5)
    for n in ("calf_low", "calf_mid", "calf_top"): G[n] = {"free": {"thigh": ["abduction", "rotation"], "foot": ["inversion"]}, "points": {"ball_r": [-.15, .05, .16], "ball_l": [.15, .05, .16]}}
    clip("calf_raise", [(0, "calf_low"), (.3, "calf_low"), (.8, "calf_mid", 1), (1.3, "calf_top"), (1.8, "calf_top"), (2.55, "calf_mid", 1), (3.3, "calf_low")], 1.55, BOTH, loop=True, setup="board")

    # ---- dumbbell clean: from the floor to the shoulders
    pose("clean_low", "bar_grip", {"root": {"flexion": 52}, "neck": {"flexion": -10}, "thigh": {"flexion": 113, "abduction": 14, "rotation": 12}, "shin": {"flexion": 86, "rotation": -15}, "foot": {"dorsiflexion": 25},
         "upper_arm": {"flexion": 48, "abduction": 14}, "forearm": {"flexion": 4}, "radius": {"supination": -90}}, hold=FEET, reach=["thigh"])
    pose("clean_mid", "clean_low", {"root": {"flexion": 26}, "neck": {"flexion": -5}, "thigh": {"flexion": 42, "abduction": 8, "rotation": 8}, "shin": {"flexion": 26, "rotation": -4}, "foot": {"dorsiflexion": 10}, "upper_arm": {"flexion": 25, "abduction": 8}})
    pose("clean_pull", "clean_low", {"root": {"flexion": 2}, "neck": {"flexion": 0}, "thigh": {"flexion": 5, "abduction": 6, "rotation": 5}, "shin": {"flexion": 5, "rotation": 0}, "foot": {"dorsiflexion": 2}, "upper_arm": {"flexion": 2, "abduction": 14}, "forearm": {"flexion": 40}, "scapula": {"elevation": 14}})
    pose("clean_top", "clean_low", {"root": {"flexion": 2}, "neck": {"flexion": 0}, "thigh": {"flexion": 8, "abduction": 6, "rotation": 5}, "shin": {"flexion": 10, "rotation": 0}, "foot": {"dorsiflexion": 4}, "upper_arm": {"flexion": 28, "abduction": 8}, "forearm": {"flexion": 124}})
    clip("dumbbell_clean", [(0, "clean_low"), (.4, "clean_low"), (1.0, "clean_mid", 1), (1.35, "clean_pull", 1), (1.8, "clean_top"), (2.5, "clean_top"), (3.2, "clean_pull", 1), (3.7, "clean_mid", 1), (4.4, "clean_low")], 2.1, BOTH, loop=True)

    # ---- goblet squat: the rig's own squat, both palms under the top plate at the chest
    CUP = {"upper_arm": {"flexion": 38, "abduction": 0, "rotation": -35}, "forearm": {"flexion": 112}, "radius": {"supination": -40}, "hand": {"flexion": -60}}
    for n in ("squat_stand", "squat_50", "squat_85", "squat_bottom"):
        k = "goblet_" + n[6:]; legs = g["SQUAT"][n]; pose(k, None, {**legs, **CUP}, hold=FEET, reach=["thigh"])
        G[k] = {"free": ARMS, "spread": .08, "palms": 15, "within": {"upper_arm": 18, "forearm": 20}, "points": {"flat_palm_r": [-.07, None, None], "flat_palm_l": [.07, None, None]}, "faces": {"palm_face": UP, "palm_face_l": UP}, "bone": {"upper_arm_r>hand_r": [.32, 0, .95], "upper_arm_l>hand_l": [-.32, 0, .95]}, "bones": 25}
    clip("goblet_squat", [(0, "goblet_stand"), (.3, "goblet_stand"), (.95, "goblet_50", 1), (1.5, "goblet_85", 1), (2.2, "goblet_bottom"), (2.5, "goblet_bottom"), (3.0, "goblet_85", 1), (3.4, "goblet_50", 1), (4.0, "goblet_stand")], 2.35, ["both"], loop=True)

    # ---- straight-arm pullover: the bent-arm one with the elbows nearly straight
    for a in ("top", "low"):
        p = {k: dict(v) for k, v in ({**P["pullover_top"]["angles"], **P["pullover_" + a]["angles"]}).items()}; p["forearm"] = {"flexion": 14}
        pose("straight_" + a, None, p, setup="cross_bench", hold=P["pullover_top"]["hold"], reach=["thigh"])
    between("straight_mid", "straight_top", "straight_low", .5)
    for a in ("top", "mid", "low"):
        d = {k: v for k, v in G["pullover_" + a].items()}; b = d["bone"]["upper_arm_r>hand_r"]; d["bone"] = {"upper_arm_r>hand_r": [.22, *b[1:]], "upper_arm_l>hand_l": [-.22, *b[1:]]}; G["straight_" + a] = d
    clip("straight_arm_pullover", [(0, "straight_top"), (.3, "straight_top"), (1.3, "straight_mid", 1), (2.3, "straight_low"), (2.6, "straight_low")], 2.5, ["both"], setup="cross_bench")

    # ======== on a bench ========
    PLACES = g["PLACES"]; fl = {"prop": "floor"}
    def bench(name, z, length, top=.43, width=.28, x=0): SETUPS[name] = {"props": [{"id": "pad", "kind": "box", "at": [x, top - .035, z], "size": [width, .07, length], "finish": "rubber", "edge": .02}] + [
        {"id": f"{k}_{i}", "kind": "box", "at": [x, h, z + s * (length / 2 - .12)], "size": size, "finish": "steel", "edge": .005} for i, s in (("a", 1), ("b", -1)) for k, h, size in (("leg", (top - .07) / 2, [.05, top - .07, .05]), ("foot", .02, [.34, .04, .06]))]}
    def there(n, a, b, t=(.3, 1.6, 1.9), mid=None, bells=(), setup=None, **m):
        clip(n, [(0, a), (t[0], a), *([(sum(t[:2]) / 2, mid, 1)] if mid else []), (t[1], b), (t[2], b)], (t[1] + t[2]) / 2, bells, **({"setup": setup} if setup else {})); M[n].update(m)

    # bench press: along the bench, the feet on the floor past its end
    bench("long_bench", -1.30, 1.16)
    LIE = {"root": {"flexion": -97}, "neck": {"flexion": 8}, "thigh": {"flexion": -8, "abduction": 14, "rotation": 8}, "shin": {"flexion": 88}, "foot": {"dorsiflexion": -1}}
    DOWN = {"upper_arm": {"flexion": -8, "abduction": 58}, "forearm": {"flexion": 88}, "radius": {"supination": -150}, "scapula": {"protraction": -8}}
    PUSH = {"upper_arm": {"flexion": 90, "abduction": -7}, "forearm": {"flexion": 7}, "radius": {"supination": -150}, "scapula": {"protraction": 4}}
    pose("press_low", "bar_grip", {**LIE, **DOWN}, setup="long_bench", hold={"mid_back": {"prop": "pad"}, **FEET}, reach=["thigh"]); pose("press_top", "press_low", PUSH)
    between("press_half", "press_low", "press_top", .5); there("bench_press", "press_low", "press_top", mid="press_half", bells=BOTH, setup="long_bench")
    # decline: the same on a pad that falls towards the head, the shins over its raised end
    pose("decline_low", "bar_grip", {**LIE, "root": {"flexion": -108}, "thigh": {"flexion": 5, "abduction": 8, "rotation": 5}, "shin": {"flexion": 82}, "foot": {"dorsiflexion": 5}, **DOWN, "upper_arm": {"flexion": -8, "abduction": 58, "rotation": -16}}); pose("decline_top", "decline_low", {**PUSH, "upper_arm": {"flexion": 74, "abduction": -7, "rotation": 0}})
    between("decline_half", "decline_low", "decline_top", .5); there("decline_press", "decline_low", "decline_top", mid="decline_half", bells=BOTH, lowest=.272, slopes=[{"tilt": 18, "size": [.28, .07, 1.08], "on": ["pelvis", "spine_01", "spine_02", "spine_03", "spine_04", "spine_05"], "along": -.035}])
    for n in ("low", "half", "top"): P["decline_" + n]["hold"] = {k: {"pin": True} for k in ("mid_back", "knee_r", "knee_l")}  # the elbows come lower than the head: without this the whole figure would rise with them
    M["decline_press"]["pads"] = [["shin", [0, -.33, .085]], ["shin", [0, -.10, -.135]]]
    # close-grip press: across the bench, one dumbbell on both palms
    T = {k: dict(v) for k, v in P["straight_top"]["angles"].items()}
    pose("close_top", None, T, setup="cross_bench", hold=P["pullover_top"]["hold"], reach=["thigh"]); G["close_top"] = G["straight_top"]
    pose("close_low", None, {**T, "upper_arm": {"flexion": 14, "abduction": 14, "rotation": -25}, "forearm": {"flexion": 112}, "radius": {"supination": -80}, "hand": {"flexion": -62}}, setup="cross_bench", hold=P["pullover_top"]["hold"], reach=["thigh"])
    G["close_low"] = {"free": ARMS, "spread": .08, "palms": 6, "within": {"upper_arm": 40, "forearm": 40, "hand": 14}, "points": {"flat_palm_r": [-.06, .88, None], "flat_palm_l": [.06, .88, None], "knee_r": [None, .45, None]}, "faces": {"palm_face": UP, "palm_face_l": UP}, "bone": {"upper_arm_r>hand_r": [.4, .9, .3], "upper_arm_l>hand_l": [-.4, .9, .3]}, "bones": 25}
    between("close_mid", "close_low", "close_top", .5); G["close_mid"] = {**G["close_low"], "points": {"flat_palm_r": [-.06, .98, None], "flat_palm_l": [.06, .98, None], "knee_r": [None, .45, None]}, "bone": {"upper_arm_r>hand_r": [.3, 1, .15], "upper_arm_l>hand_l": [-.3, 1, .15]}}
    there("close_grip_press", "close_top", "close_low", mid="close_mid", bells=["both"], setup="cross_bench", size=.25)
    # hip thrust on one leg: the shoulder blades on the bench, a dumbbell across the hips
    SETUPS["thrust_bench"] = {"props": [{**q, "at": [q["at"][0], q["at"][1], round(q["at"][2] + 1.21 - .905, 3)]} for q in SETUPS["cross_bench"]["props"]]}
    one = {"heel_r": fl, "ball_r": fl, "mid_back": {"prop": "pad"}}
    HANDS = {"upper_arm": {"flexion": 0, "abduction": 16, "rotation": -30}, "forearm": {"flexion": 48}, "radius": {"supination": -120}}
    pose("thrust_top", "bar_grip", {"root": {"flexion": -84}, "neck": {"flexion": 4}, "thigh_r": {"flexion": 8, "abduction": -5}, "shin_r": {"flexion": 92}, "foot_r": {"dorsiflexion": 0}, "thigh_l": {"flexion": 15, "abduction": 0}, "shin_l": {"flexion": 26}, "foot_l": {"dorsiflexion": 5}, **HANDS}, setup="thrust_bench", hold=one, reach=["thigh_r"])
    pose("thrust_mid", "thrust_top", {"root": {"flexion": -52}, "neck": {"flexion": 8}, "thigh_r": {"flexion": 68, "abduction": -5}, "shin_r": {"flexion": 97}, "foot_r": {"dorsiflexion": -23}, "thigh_l": {"flexion": 48, "abduction": 0}})
    for n, y in (("thrust_top", .395), ("thrust_mid", .45)):  # held by the foot alone; the angles put the shoulder blades on the bench
        P[n]["hold"] = {"heel_r": fl, "ball_r": fl}; P[n]["reach"] = []
        G[n] = {"free": {**ARMS, "thigh_r": ["flexion"], "shin_r": ["flexion"], "foot_r": ["dorsiflexion", "inversion"]}, "spread": .02, "spots": {"bell_r": ["pelvis", [-.19, .10, .238]], "bell_l": ["pelvis", [.19, .10, .238]]}, "meet": {f"flat_palm_{x}>bell_{x}": [0, 0, 0] for x in "rl"}, "faces": {"sole_r": UP}, "points": {"back_spot": [0, y, -.87], "heel_r": [None, 0, None], "ball_r": [None, 0, .13]}}
    # the start: the hips low but off the floor, the shoulder blades against the front edge of the bench
    pose("thrust_low", "thrust_top", {"root": {"flexion": -47}, "neck": {"flexion": 13}, "thigh_r": {"flexion": 90, "abduction": -5}, "shin_r": {"flexion": 108}, "foot_r": {"dorsiflexion": 0}, "thigh_l": {"flexion": 62, "abduction": 2}, "shin_l": {"flexion": 26}}, hold={"heel_r": fl, "ball_r": fl})
    G["thrust_low"] = {**G["thrust_mid"], "free": {**G["thrust_mid"]["free"], "root": ["flexion"]}, "within": {"root": 8}, "points": {**G["thrust_mid"]["points"], "back_spot": [0, .425, -.75]}, "bone": {"pelvis>neck_01": [0, .66, -.75]}}
    G["thrust_mid"]["points"] = {**G["thrust_mid"]["points"], "back_spot": [0, .455, -.80]}; P["thrust_mid"]["angles"]["root"] = {"flexion": -56}
    P["thrust_low"]["setup"] = "thrust_bench"; P["thrust_top"].pop("setup")
    P["thrust_mid"] = {"base": "bar_grip", "angles": {**P["thrust_top"]["angles"], **P["thrust_mid"]["angles"]}, "hold": P["thrust_mid"]["hold"], "reach": []}
    there("single_leg_thrust", "thrust_low", "thrust_top", t=(.3, 1.9, 2.3), mid="thrust_mid", bells=[{"joint": "pelvis", "at": [0, .10, .203], "axis": [1, 0, 0]}], setup="thrust_bench")

    # seated: on a short pad, leaning on a sloped one
    bench("seat", -.40, .36, .42, .34); bench("seat_front", .36, .40, .42, .30); bench("seat_calf", 0, .36, .42, .34)
    BACK = ["spine_01", "spine_02", "spine_03", "spine_04", "spine_05"]; SIT = {"seat": {"prop": "pad"}, **FEET}
    pose("incline_low", "bar_grip", {"root": {"flexion": -46}, "spine_01": {"flexion": 3}, "spine_02": {"flexion": 3}, "spine_03": {"flexion": 3}, "neck": {"flexion": -3.5}, "thigh": {"flexion": 44.5, "abduction": 14, "rotation": 8}, "shin": {"flexion": 98}, "foot": {"dorsiflexion": 0}, "upper_arm": {"flexion": -40, "abduction": 11}, "forearm": {"flexion": 6}, "radius": {"supination": -15}, "scapula": {"protraction": -6}}, setup="seat", hold=SIT, reach=["thigh"])
    pose("incline_top", "incline_low", {"forearm": {"flexion": 108}, "upper_arm": {"flexion": -38, "abduction": 16, "rotation": 14}})
    LEAN = [{"tilt": -48, "size": [.28, .07, .96], "on": ["pelvis", *BACK], "along": -.13}]  # long enough for the head
    pose("flexor_low", "incline_low", {"hand": {"flexion": -30}}); pose("flexor_top", "incline_low", {**P["incline_top"]["angles"], "hand": {"flexion": -38}})
    there("flexor_incline_curl", "flexor_low", "flexor_top", bells=BOTH, setup="seat", slopes=[{**LEAN[0], "tilt": -58}])
    # concentration curl: the elbow against the inside of the thigh
    bench("seat_conc", .55, .46, .38, .50, x=0)
    CONC = {**g["fingers"]("r", g["GRIP"]), "root": {"flexion": 40}, "spine": {"flexion": 1.5}, "neck": {"flexion": -3}, "scapula_r": {"elevation": -8, "protraction": 8}, "thigh": {"flexion": 128, "abduction": 32, "rotation": 14}, "shin": {"flexion": 88}, "foot": {"dorsiflexion": 2},
        "upper_arm_r": {"flexion": 52, "abduction": 4, "rotation": 5}, "forearm_r": {"flexion": 10}, "radius_r": {"supination": -15}, "upper_arm_l": {"flexion": 0, "abduction": 35, "rotation": -15}, "forearm_l": {"flexion": 112}, "radius_l": {"supination": -140}}
    for n, bend in (("low", 10), ("top", 124)):
        pose("concentration_" + n, None, {**CONC, "forearm_r": {"flexion": bend}, "radius_r": {"supination": -85 if n == "low" else -30}}, setup="seat_conc", hold=SIT, reach=["thigh"])
        G["concentration_" + n] = {"free": {"root": ["flexion"], "spine": ["side_bend"], "scapula_r": ["elevation", "protraction"], "thigh": ["flexion"], "shin": ["flexion"], "foot": ["dorsiflexion", "inversion"], "upper_arm_r": ["flexion", "abduction", "rotation"], "forearm_r": ["flexion"], "upper_arm_l": ["flexion", "abduction", "rotation"], "forearm_l": ["flexion"], "radius_l": ["supination"], "hand_l": ["flexion"]}, "spread": .03, "within": {"root": 12, "scapula_r": 8, "forearm_r": 10, "upper_arm_r": 45, "hand_l": 45, **{f"spine_0{i}": v for i, v in zip(range(1, 6), (2.5, 5, 6, 7, 6))}}, "palms": 6, "points": {"seat_r": [-.07, .382, 0], "seat_l": [None, .382, 0], "heel_r": [None, 0, .43], "heel_l": [None, 0, .43], "ball_r": [None, 0, .49], "ball_l": [None, 0, .49]},
            "spots": {"elbow_r": ["forearm_r", [0, 0, 0]], "inner_r": ["thigh_r", [.100, -.31, .05]], "rest_l": ["thigh_l", [.0, -.40, .07]]}, "meet": {"elbow_r>inner_r": [0, 0, 0], "flat_palm_l>rest_l": [0, 0, 0]}, "faces": {"palm_face_l": [0, -1, 0]}, "bones": 20, "bone": {"upper_arm_l>forearm_l": [.58, -.58, -.60], "pelvis>neck_01": [-.02, .69, .72], "forearm_r>hand_r": [.22, -.97, .0] if n == "low" else [.19, .55, .82]}}
    there("concentration_curl", "concentration_low", "concentration_top", bells=["r"], setup="seat_conc")
    # seated calf raise on one leg: the ball of the foot on a block, a dumbbell upright on the knee
    SETUPS["seat_block"] = {"props": SETUPS["seat_calf"]["props"] + [{"id": "block", "kind": "box", "at": [-.20, .025, .607], "size": [.22, .05, .13], "finish": "wood", "edge": .005}]}
    ON = {"seat": {"prop": "pad"}, "heel_l": fl, "ball_l": fl, "ball_r": {"prop": "block"}}
    for n, dorsi, toe, thigh, shin in (("heel_low", 11, -8, 84, 80), ("heel_mid", -4, 10, 90, 84), ("heel_top", -22, 28, 96, 86)):
        pose(n, None, {**g["fingers"]("r", g["GRIP"]), "root": {"flexion": 2}, "thigh_l": {"flexion": 90, "abduction": 10, "rotation": 6}, "shin_l": {"flexion": 88}, "foot_l": {"dorsiflexion": 0}, "thigh_r": {"flexion": thigh, "abduction": 6}, "shin_r": {"flexion": shin}, "foot_r": {"dorsiflexion": dorsi}, "toes_r": {"extension": toe},
             "upper_arm_r": {"flexion": 8, "abduction": 2}, "forearm_r": {"flexion": 66}, "radius_r": {"supination": -85}, "upper_arm_l": {"flexion": 40, "abduction": 0, "rotation": -30}, "forearm_l": {"flexion": 62}, "radius_l": {"supination": -120}}, setup="seat_block", hold=ON, reach=["thigh_l"])
        G[n] = {"palms": 10, "faces": {"palm_face": [1, 0, 0], "palm_face_l": [0, -1, 0]}, "within": {"foot": 12}, "spots": {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "knee_mid": ["shin_r", [0, 0, 0]]}, "meet": {"hub_r>knee_mid": [0, .23, -.045], "bar_r>hub_r": [0, -.196, -.04]}, "limits": 1, "margin": 3, "free": {**ARMS, "thigh_r": ["flexion"], "shin_r": ["flexion"], "thigh_l": ["flexion"], "shin_l": ["flexion"], "foot_l": ["dorsiflexion"]}, "points": {"seat_r": [None, .42, 0], "ball_r": [-.20, .05, .56], "heel_l": [None, 0, None], "ball_l": [None, 0, .54], "flat_palm_l": [.16, .57, .34]}}
    there("seated_calf_raise", "heel_low", "heel_top", t=(.3, 1.3, 1.8), mid="heel_mid", bells=[{"joint": "shin_r", "at": [0, 0, 0], "plus": [0, .215, -.045], "axis": [0, 1, 0]}], setup="seat_block")

    # face down
    pose("chest_low", "bar_grip", {"root": {"flexion": 48}, "neck": {"flexion": -10}, "thigh": {"flexion": 2, "abduction": 4, "rotation": -14}, "shin": {"flexion": 6}, "foot": {"dorsiflexion": 26, "inversion": 8}, "toes": {"extension": 30}, "upper_arm": {"flexion": 47, "abduction": 4}, "forearm": {"flexion": 6}, "radius": {"supination": -88}, "scapula": {"protraction": 8}}, hold={"ball": fl})
    pose("chest_top", "chest_low", {"upper_arm": {"flexion": -36, "abduction": 14}, "forearm": {"flexion": 80}, "scapula": {"protraction": -12}})
    # the incline row: astride the bench with bent knees, on the balls of the feet
    pose("incline_row_low", "bar_grip", {**P["chest_low"]["angles"], "root": {"flexion": 52}, "thigh": {"flexion": 76, "abduction": 18, "rotation": 18}, "shin": {"flexion": 88, "rotation": -20}, "foot": {"dorsiflexion": 30, "inversion": 8}, "toes": {"extension": 46}, "upper_arm": {"flexion": 44, "abduction": 6}, "forearm": {"flexion": 18}}, hold={"toes": fl})
    pose("incline_row_top", "incline_row_low", {"upper_arm": {"flexion": -44, "abduction": 14}, "forearm": {"flexion": 92}, "scapula": {"protraction": -12}})
    there("incline_row", "incline_row_low", "incline_row_top", bells=BOTH, slopes=[{"tilt": 38, "size": [.26, .07, .70], "on": BACK, "along": 0}])
    PLACES["belly"] = {"region": ["pelvis", "spine_01", "spine_02", "spine_03"]}
    bench("prone_bench", 1.27, 1.0)
    KICK = {"root": {"flexion": 85}, "neck": {"flexion": -14}, "upper_arm": {"flexion": 118, "abduction": 24, "rotation": -45}, "forearm": {"flexion": 95}, "radius": {"supination": -120}, "foot": {"dorsiflexion": -20}, "shin": {"flexion": 4}}
    for n, r, l in (("kick_r", -13, 5), ("kick_l", 5, -13)): pose(n, "bar_grip", {**KICK, "thigh_r": {"flexion": r, "abduction": 3}, "thigh_l": {"flexion": l, "abduction": 3}}, setup="prone_bench", hold={"belly": {"prop": "pad"}})
    clip("flutter_kicks", [(0, "kick_r"), (.45, "kick_l"), (.9, "kick_r")], .45, loop=True, setup="prone_bench")
    pose("rear_low", "bar_grip", {**hinge(70, 16, 0, -2), "upper_arm": {"flexion": 64, "abduction": 4}, "forearm": {"flexion": 8}, "radius": {"supination": -88}, "scapula": {"protraction": 6}}, hold=FEET, reach=["thigh"])
    pose("rear_top", "rear_low", {"upper_arm": {"flexion": 6, "abduction": 84}, "forearm": {"flexion": 14}, "radius": {"supination": -40}, "scapula": {"protraction": -10}})
    there("rear_delt_raise", "rear_low", "rear_top", bells=BOTH, slopes=[{"tilt": -50, "size": [.28, .07, .80], "on": ["head"], "along": .40}])

    # ======== on the floor: Pilates and strength ========
    FLAT = g["FLAT"]; DOWNWARD = [0, -1, 0]; BACK_IN = {"back": fl}
    FLOOR = {"root": {"flexion": -90}, "neck": {"flexion": 4}, "upper_arm": {"flexion": -4, "abduction": 14}, "forearm": {"flexion": 4}, "radius": {"supination": -165}}
    def back(f, turn=0):  # the trunk bent and turned, shared out over the vertebrae within what each allows
        return {f"spine_0{i + 1}": {"flexion": f * a / 84, "rotation": turn * t / 38} for i, (a, t) in enumerate(((18, 3), (18, 4), (18, 6), (15, 14), (15, 11)))}
    NOD = lambda f, turn=0: {j: {"flexion": f, "rotation": turn} for j in ("neck_01", "neck_02")} | {"head": {"flexion": f, "rotation": turn}}
    PLACES["pelvis_low"] = {"region": ["pelvis", "spine_01", "spine_02", "spine_03"]}; LOW = {"pelvis_low": fl}
    LEGS4 = {"thigh": ["flexion"], "shin": ["flexion"], "foot": ["dorsiflexion"]}
    LEGS3B = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    PALMS = {"palm_face": DOWNWARD, "palm_face_l": DOWNWARD}

    # criss-cross: shoulders off the floor, elbow towards the other knee
    HEAD = {"upper_arm": {"flexion": 50, "abduction": 92, "rotation": 50}, "forearm": {"flexion": 125}, "radius": {"supination": -60}}
    for n, turn, near, far in (("cross_r", 34, "l", "r"), ("cross_l", -34, "r", "l")):
        pose(n, None, {"root": {"flexion": -95}, **HEAD, **back(46, turn), **NOD(10), f"thigh_{near}": {"flexion": 88}, f"shin_{near}": {"flexion": 100}, f"thigh_{far}": {"flexion": 4}, f"shin_{far}": {"flexion": 3}, "foot": {"dorsiflexion": -30}}, hold={"body": fl})
    clip("criss_cross", [(0, "cross_r"), (.3, "cross_r"), (1.4, "cross_l"), (1.7, "cross_l"), (2.8, "cross_r")], 1.55, loop=True)
    # single-leg stretch: hands on the drawn-in shin
    for n, near, far in (("stretch_r", "r", "l"), ("stretch_l", "l", "r")):
        pose(n, None, {"root": {"flexion": -95}, **back(48), **NOD(8), f"thigh_{near}": {"flexion": 116}, f"shin_{near}": {"flexion": 122}, f"thigh_{far}": {"flexion": 6}, f"shin_{far}": {"flexion": 3}, "foot": {"dorsiflexion": -30},
            f"upper_arm_{near}": {"flexion": 62, "abduction": 8}, f"forearm_{near}": {"flexion": 22}, f"upper_arm_{far}": {"flexion": 62, "abduction": -6, "rotation": -30}, f"forearm_{far}": {"flexion": 42}, "radius": {"supination": -110}}, hold={"body": fl})
        side = 1 if near == "l" else -1
        G[n] = {"free": {**ARMS, "scapula": ["protraction"], f"thigh_{near}": ["flexion"], f"shin_{near}": ["flexion"]}, "within": {"scapula": 14, f"thigh_{near}": 14, f"shin_{near}": 14}, "palms": 14, "spots": {f"low_{near}": [f"shin_{near}", [side * .05, -.27, .0]]}, "meet": {f"flat_palm_{near}>low_{near}": [side * .015, .0, .0], f"flat_palm_{far}>knee_{near}": [0, .02, 0]}, "faces": {("palm_face" if near == "r" else "palm_face_l"): [-side, -.3, 0], ("palm_face_l" if near == "r" else "palm_face"): DOWNWARD}}
        G[n] |= {"limits": .6}
    # while the legs change over the hands let go and wait beside the knees
    pose("stretch_swap", None, {"root": {"flexion": -95}, **back(48), **NOD(8), "thigh": {"flexion": 74}, "shin": {"flexion": 78}, "foot": {"dorsiflexion": -30}, "upper_arm": {"flexion": 62, "abduction": 14, "rotation": -10}, "forearm": {"flexion": 45}, "radius": {"supination": -110}}, hold={"body": fl})
    G["stretch_swap"] = {"free": ARMS, "palms": 10, "points": {"flat_palm_r": [-.23, .44, None], "flat_palm_l": [.23, .44, None]}, "faces": {"palm_face": [1, -.3, 0], "palm_face_l": [-1, -.3, 0]}, "limits": .6, "even": True}
    clip("single_leg_stretch", [(0, "stretch_r"), (.3, "stretch_r"), (.85, "stretch_swap", 1), (1.4, "stretch_l"), (1.7, "stretch_l"), (2.25, "stretch_swap", 1), (2.8, "stretch_r")], 1.55, loop=True)
    # leg lift: standing, one leg straight back, a hand on a post
    SETUPS["post"] = {"props": [{"id": "upright", "kind": "box", "at": [-.31, .557, .56], "size": [.05, 1.114, .05], "finish": "steel", "edge": .005}, {"id": "base", "kind": "box", "at": [-.33, .02, .56], "size": [.20, .04, .24], "finish": "steel", "edge": .005}]}
    RAIL = lambda name, y, z, half, more=[]: SETUPS.__setitem__(name, {"props": [{"id": "upright", "kind": "box", "at": [0, y - .02, z], "size": [2 * half, .04, .05], "finish": "steel", "edge": .015}, *[{"id": f"leg_{k}", "kind": "box", "at": [x, y / 2 - .02, z], "size": [.05, y - .04, .05], "finish": "steel", "edge": .005} for k, x in (("a", -half), ("b", half))], *[{"id": f"foot_{k}", "kind": "box", "at": [x, .02, z], "size": [.07, .04, .40], "finish": "steel", "edge": .005} for k, x in (("a", -half), ("b", half))], *more]})
    RAIL("rail", 1.02, .42, .34); ONRAIL = lambda x, y, z: {"flat_palm_r": [-x, y, z], "flat_palm_l": [x, y, z]}
    STAND = lambda lean: {"root": {"flexion": lean}, "thigh_r": {"flexion": 4 + lean, "abduction": 3, "rotation": 4}, "shin_r": {"flexion": 4}, "foot_r": {"dorsiflexion": 1 - (0 if lean else 0)}}
    HOLDON = lambda up: {"upper_arm_r": {"flexion": up, "abduction": 14}, "forearm_r": {"flexion": 50}, "radius_r": {"supination": -90}, "upper_arm_l": {"flexion": -6, "abduction": 22, "rotation": -40}, "forearm_l": {"flexion": 86}, "radius_l": {"supination": -100}}
    for n, lean, l in (("lift_low", 0, {"thigh_l": {"flexion": 8, "abduction": 3, "rotation": 4}, "shin_l": {"flexion": 13}, "foot_l": {"dorsiflexion": 6}}), ("lift_mid", 4, {"thigh_l": {"flexion": 34, "abduction": 3}, "shin_l": {"flexion": 78}, "foot_l": {"dorsiflexion": 10}}), ("lift_top", 10, {"thigh_l": {"flexion": -20, "abduction": 3}, "shin_l": {"flexion": 6}, "foot_l": {"dorsiflexion": 5}})):
        pose(n, None, {**STAND(lean), **HOLDON(32 + lean * .45), **l, "neck": {"flexion": -lean / 3}, "upper_arm": {"flexion": 40, "abduction": 2, "rotation": -20}, "forearm": {"flexion": 25}, "radius": {"supination": -140}, "hand": {"flexion": -50}}, setup="rail", hold={"heel_r": fl, "ball_r": fl}, reach=["thigh_r"])
        for j in ("upper_arm_r", "forearm_r", "radius_r", "upper_arm_l", "forearm_l", "radius_l"): P[n]["angles"].pop(j, None)
        G[n] = {"free": ARMS, "spread": .06, "palms": 15, "points": {"heel_r": [None, 0, 0], **ONRAIL(.12, 1.02, .42)}, "faces": PALMS}
    # the leg goes back nearly straight: the foot comes straight up off the floor first, then travels behind the body
    LEGL = {"thigh_l": ["flexion", "abduction"], "shin_l": ["flexion"], "foot_l": ["dorsiflexion"]}
    for n, heel, ball in (("lift_low", [None, 0, 0], [None, 0, .135]), ("lift_peel", [None, .05, -.01], [None, .035, .122]), ("lift_mid", [None, .10, None], [None, .05, None])):
        if n not in P: P[n] = {**P["lift_low"], "angles": {**P["lift_low"]["angles"], "shin_l": {"flexion": 20}}}; G[n] = {**G["lift_low"]}
        G[n] = {**G[n], "free": {**ARMS, **LEGL}, "points": {**G[n]["points"], "heel_l": heel, "ball_l": ball}, "within": {"shin_l": 22, "thigh_l": 22}}; G[n]["free"]["thigh_l"] = ["flexion"]
    q = G["lift_peel"]; G["lift_peel"] = {**q, "free": {**q["free"], "thigh_l": ["flexion", "abduction", "rotation"]}, "points": {k: v for k, v in q["points"].items() if k[-2:] != "_l" or k[:4] == "flat"}, "like": ["lift_low", ["heel_l", "ball_l"]], "raise": {"heel_l": .05, "ball_l": .045}}
    P["lift_off"] = P["lift_peel"]; G["lift_off"] = {**G["lift_peel"], "raise": {"heel_l": .018, "ball_l": .016}}
    P["lift_mid"]["angles"] |= {"thigh_l": {"flexion": -6, "abduction": 3, "rotation": 2}, "shin_l": {"flexion": 20}, "foot_l": {"dorsiflexion": 10}}
    clip("leg_lift", [(0, "lift_low"), (.3, "lift_low"), (.48, "lift_off", 1), (.64, "lift_peel", 1), (.98, "lift_mid", 1), (1.7, "lift_top"), (2.0, "lift_top")], 1.85, setup="rail")

    # on hands and knees
    ALL4 = {**FLAT, "root": {"flexion": 88}, "neck": {"flexion": -8}, "thigh": {"flexion": 88}, "shin": {"flexion": 90}, "foot": {"dorsiflexion": -60}, "toes": {"extension": -36}, "upper_arm": {"flexion": 86, "abduction": 4, "rotation": -31}, "forearm": {"flexion": -3}, "radius": {"supination": -135}, "hand": {"flexion": -90}}
    FOURS = {"free": {**ARMS, "root": ["flexion"], "thigh": ["flexion"], "shin": ["flexion"]}, "spread": .08, "faces": PALMS, "points": {**{f"flat_palm_{x}": [None, 0, None] for x in "rl"}, **{f"{k}_{x}": [None, 0, None] for k in ("knee", "instep") for x in "rl"}}}
    pose("all_fours", None, ALL4, hold={"flat_palm": fl, "knee": fl, "instep": fl}, reach=["upper_arm"]); G["all_fours"] = FOURS
    down = {"flat_palm": fl, "knee_r": fl, "instep_r": fl}
    pose("kick_low", "all_fours", {"shin_l": {"flexion": 95}}, hold=down, reach=["upper_arm"])
    pose("kick_top", "all_fours", {"thigh_l": {"flexion": 0}, "shin_l": {"flexion": 90}, "foot_l": {"dorsiflexion": 0}, "toes_l": {"extension": 0}}, hold=down, reach=["upper_arm"])
    pose("kick_mid", "all_fours", {"thigh_l": {"flexion": 66}, "shin_l": {"flexion": 104}, "foot_l": {"dorsiflexion": -30}}, hold=down, reach=["upper_arm"])
    there("glute_kickback", "kick_low", "kick_top", t=(.3, 1.8, 2.1), mid="kick_mid")

    # ======== yoga ========
    # child's pose: hips on the heels, arms long
    pose("child", None, {**FLAT, "root": {"flexion": 96}, **back(48), **NOD(-2), "thigh": {"flexion": 118, "abduction": 16}, "shin": {"flexion": 148}, "foot": {"dorsiflexion": -60}, "toes": {"extension": -39}, "upper_arm": {"flexion": 150, "abduction": 14, "rotation": -20}, "forearm": {"flexion": 8}, "radius": {"supination": -140}, "hand": {"flexion": -20}}, hold={"knee": fl, "instep": fl, "flat_palm": fl}, reach=["upper_arm"])
    G["child"] = {"free": {**ARMS, "root": ["flexion"], "spine": ["flexion"], "neck": ["flexion"], "thigh": ["flexion"], "shin": ["flexion"]}, "spread": .08, "within": {"shin": 8}, "faces": PALMS, "points": {**{f"{k}_{x}": [None, 0, None] for k in ("flat_palm", "knee", "instep") for x in "rl"}, "forehead": [None, .012, None]}}
    KNEEL = {"knee": fl, "instep": fl}; P["child"]["hold"] = KNEEL; P["child"]["reach"] = []
    CK = {"knee_r": [-.17, 0, 0], "knee_l": [.17, 0, 0], "instep_r": [-.13, 0, None], "instep_l": [.13, 0, None]}; CF = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"], "root": ["flexion"]}; HF = {"flat_palm_r": [None, .008, None], "flat_palm_l": [None, .008, None]}
    G["child"]["free"] = {**G["child"]["free"], **CF}; G["child"]["points"] = {**G["child"]["points"], **CK, **HF}
    pose("child_up", "all_fours", {"thigh": {"flexion": 88, "abduction": 10}}, hold=KNEEL, reach=[]); G["child_up"] = {**FOURS, "free": {**ARMS, **CF}, "points": {**CK, **HF}}
    pose("child_half", None, {**ALL4, "root": {"flexion": 88}, **back(22), "thigh": {"flexion": 104, "abduction": 12}, "shin": {"flexion": 114}, "foot": {"dorsiflexion": -60}, "upper_arm": {"flexion": 118, "abduction": 9, "rotation": -25}, "forearm": {"flexion": 4}, "hand": {"flexion": -55}}, hold=KNEEL)
    G["child_half"] = {**FOURS, "free": {**ARMS, **CF}, "within": {"root": 15, "thigh": 15}, "points": {**CK, **HF}}
    TOETOPS = {"toetop_r": ["toes_r", [0, .008, .028]], "toetop_l": ["toes_l", [0, .008, .028]]}; KNEEL2 = {"knee": fl, "toes": fl}  # the tops of the toes carry the lower leg, the ankles are above them
    def toetops(n, like=None, sides="rl"):
        q = G[n]; G[n] = {**q, "spots": {**q.get("spots", {}), **TOETOPS}, "sink": 5, "points": {**{k: v for k, v in q["points"].items() if k not in [f"instep_{x}" for x in sides]}, **({} if like else {f"toetop_{x}": [q["points"][f"instep_{x}"][0], 0, None] for x in sides})}}
        if like: G[n]["points"] = {k: v for k, v in G[n]["points"].items() if k[:-2] != "knee"}; G[n]["like"] = [like, [*[f"toetop_{x}" for x in sides], "knee_r", "knee_l"]]
    for n in ("child_up", "child_half", "child"): G[n] = {**G[n], "free": {**G[n]["free"], "foot": ["dorsiflexion"], "toes": ["extension"]}, "floor": .5}; toetops(n, None if n == "child_up" else "child_up"); P[n] = {**P[n], "hold": KNEEL2}
    for x in "rl": G["child_up"]["points"]["flat_palm_" + x] = [None, .002, None]
    for x in "rl": G["child_up"]["points"]["flat_palm_" + x] = [None, .008, None]; G["child_half"]["points"]["flat_palm_" + x] = [None, .016, None]
    there("childs_pose", "child_up", "child", t=(.5, 2.8, 5.5), mid="child_half")
    # seated forward bend
    pose("sit_tall", None, {"root": {"flexion": -4}, "thigh": {"flexion": 86, "abduction": 3}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": 0}, "upper_arm": {"flexion": 40, "abduction": 4}, "forearm": {"flexion": 14}, "radius": {"supination": -120}}, hold={"seat": fl, "heel": fl})
    pose("sit_fold", "sit_tall", {"root": {"flexion": 36}, **back(36), **NOD(2), "thigh": {"flexion": 124, "abduction": 3}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 5}, "upper_arm": {"flexion": 100, "abduction": 4}, "forearm": {"flexion": 12}})
    for n in ("sit_tall", "sit_fold"): G[n] = {"within": {"hand": 18}, "free": {**ARMS, "thigh": ["flexion"]}, "points": {f"{k}_{x}": [None, 0, None] for k in ("seat", "heel") for x in "rl"}, **({"meet": {f"flat_palm_{x}>instep_{x}": [.05 if x == "l" else -.05, .075, -.07] for x in "rl"}} if n == "sit_fold" else {"faces": PALMS, "palms": 10})}
    G["sit_tall"]["points"] |= {"flat_palm_r": [-.13, .16, None], "flat_palm_l": [.13, .16, None]}
    there("seated_fold", "sit_tall", "sit_fold", t=(.6, 3.2, 5))
    # happy baby: the hands hold the outer edges of the feet
    pose("baby_in", None, {"root": {"flexion": -91}, "neck": {"flexion": 4}, "thigh": {"flexion": 118, "abduction": 24, "rotation": 6}, "shin": {"flexion": 112}, "foot": {"dorsiflexion": 5}, "upper_arm": {"flexion": 74, "abduction": -4}, "forearm": {"flexion": 20}, "radius": {"supination": -90}}, hold={"body": fl})
    pose("baby", "baby_in", {"root": {"flexion": -91}, "thigh": {"flexion": 146, "abduction": 44, "rotation": 20}, "shin": {"flexion": 84}, "scapula": {"protraction": 8}, "foot": {"dorsiflexion": 12}, "upper_arm": {"flexion": 88, "abduction": 16}, "forearm": {"flexion": 14}})
    G["baby"] = {"free": {**ARMS, "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"]}, "spread": .06, "palms": 8, "bones": 9, "within": {"thigh": 14, "shin": 24}, "meet": {f"flat_palm_{x}>ball_{x}": [(1 if x == "l" else -1) * .055, .0, .02] for x in "rl"}, "faces": {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, "bone": {f"shin_{x}>foot_{x}": [0, 1, 0] for x in "rl"}}
    there("happy_baby", "baby_in", "baby", t=(.5, 2.5, 5))
    # reclined twist: both shoulders down, the pelvis rolled, the knee across
    TEE = {"upper_arm": {"flexion": 0, "abduction": 84}, "forearm": {"flexion": 4}, "radius": {"supination": -10}}
    pose("twist_up", None, {**TEE, "root": {"flexion": -90}, "thigh_r": {"flexion": 90, "abduction": 0}, "shin_r": {"flexion": 90}, "thigh_l": {"flexion": 2, "abduction": 0}, "shin_l": {"flexion": 2}, "foot": {"dorsiflexion": -20}}, hold={"body": fl})
    pose("twist", "twist_up", {**back(0, -37), "pelvis": {"rotation": 56}, "thigh_r": {"flexion": 98, "abduction": -26}, **NOD(0, -14)})
    there("reclined_twist", "twist_up", "twist", t=(.5, 2.5, 5))
    # thread the needle: the right arm under the body, right shoulder and ear down
    pose("thread", None, S({**ALL4, "root": {"flexion": 108}, **back(10, 34), **NOD(4, 6), "thigh": {"flexion": 108}, "upper_arm_r": {"flexion": 88, "abduction": -26, "rotation": 10}, "forearm_r": {"flexion": 6}, "radius_r": {"supination": -10}, "hand_r": {"flexion": 0}, "upper_arm_l": {"flexion": 130, "abduction": 14, "rotation": -30}, "forearm_l": {"flexion": 20}, "hand_l": {"flexion": -50}}), hold={"knee": fl, "instep": fl, "flat_palm_l": fl}, reach=["upper_arm_l"])
    G["thread"] = {"free": {**ARMS, "root": ["flexion", "rotation"], "spine": ["flexion", "rotation"], "neck": ["flexion", "rotation", "side_bend"], "thigh": ["flexion"], "shin": ["flexion"]}, "spread": .08, "within": {"upper_arm": 30, "shin": 12, "hand": 30, "neck_01": 7, "neck_02": 7, "head": 20}, "palms": 20, "faces": {"palm_face_l": DOWNWARD, "palm_face": UP},
        "points": {**{f"{k}_{x}": [None, 0, None] for k in ("knee", "instep") for x in "rl"}, "flat_palm_l": [None, 0, None], "hand_back_r": [None, .055, None], "head_side_r": [None, .01, None]}}
    P["thread"]["hold"] = KNEEL; P["thread"]["reach"] = []
    KN = {"knee_r": [-.075, 0, 0], "knee_l": [.075, 0, 0], "instep_r": [-.105, 0, None], "instep_l": [.105, 0, None]}; HIPS = {"thigh": ["flexion", "abduction"], "shin": ["flexion"]}
    pose("thread_up", "all_fours", {}, hold=KNEEL, reach=[]); G["thread_up"] = {**FOURS, "free": {**ARMS, "root": ["flexion"], **HIPS}, "points": {**KN, "flat_palm_r": [None, 0, None], "flat_palm_l": [None, 0, None]}}
    G["thread"]["free"] = {**G["thread"]["free"], **HIPS}; G["thread"]["points"] = {**G["thread"]["points"], **KN}
    pose("thread_lift", None, S({**ALL4, "upper_arm_r": {"flexion": 60, "abduction": -8, "rotation": -10}, "forearm_r": {"flexion": 100}, "radius_r": {"supination": -80}, "hand_r": {"flexion": -30}, "upper_arm_l": {"flexion": 90, "abduction": 4, "rotation": -31}, "forearm_l": {"flexion": 2}, "hand_l": {"flexion": -85}}), hold=KNEEL)
    G["thread_lift"] = {"free": {**{f"{k}_l": v for k, v in ARMS.items()}, "root": ["flexion"], **HIPS}, "spread": .08, "palms": 15, "faces": {"palm_face_l": DOWNWARD}, "points": {**KN, "flat_palm_l": [None, 0, None]}, "com": [.024, None]}
    pose("thread_half", None, S({**ALL4, "root": {"flexion": 96}, **back(5, 18), **NOD(-2, 3), "thigh": {"flexion": 97}, "upper_arm_r": {"flexion": 78, "abduction": -18, "rotation": -10}, "forearm_r": {"flexion": 40}, "radius_r": {"supination": -60}, "hand_r": {"flexion": 0}, "upper_arm_l": {"flexion": 114, "abduction": 8, "rotation": -30}, "forearm_l": {"flexion": 14}, "hand_l": {"flexion": -65}}), hold=KNEEL)
    G["thread_half"] = {"free": {**ARMS, **HIPS}, "spread": .08, "palms": 15, "within": {"upper_arm": 30, "hand": 30, "shin": 12}, "faces": {"palm_face_l": DOWNWARD}, "points": {**KN, "flat_palm_l": [None, 0, None], "flat_palm_r": [.10, .13, .36]}, "com": [.02, None]}
    G["thread_lift"]["com"] = [.05, None]; G["thread_half"]["com"] = [.04, None]
    for n in ("thread_up", "thread_lift", "thread_half", "thread"):
        q = G[n]; G[n] = {**q, "free": {**q["free"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "floor": .5, "limits": .5}; toetops(n, None if n == "thread_up" else "thread_up"); P[n] = {**P[n], "hold": {**KNEEL2, **({"flat_palm_l": fl} if n != "thread_up" else {})}}
    for x in "rl": G["thread_up"]["points"]["flat_palm_" + x] = [None, .010, None]
    for n in ("thread_half", "thread"): G[n]["points"]["flat_palm_l"] = [None, .006, None]
    del G["thread_lift"]["points"]["flat_palm_l"]; G["thread_lift"]["like"][1].append("flat_palm_l")
    for n in ("thread_up", "thread_lift", "thread_half", "thread"): G[n]["bone"] = {"hand_l>middle_01_l": [.07, .06, 1]}  # the fingers forward: the hand does not turn on the floor
    clip("thread_the_needle", [(0, "thread_up"), (.4, "thread_up"), (1.1, "thread_lift", 1), (2.0, "thread_half", 1), (3.0, "thread"), (5.5, "thread")], 4.2)
    # lizard: a deep lunge, both hands inside the front foot
    pose("lizard", None, {**FLAT, "root": {"flexion": 62}, "spine": {"flexion": 4}, "neck": {"flexion": -14}, "thigh_l": {"flexion": 138, "abduction": 26, "rotation": 10}, "shin_l": {"flexion": 84}, "foot_l": {"dorsiflexion": 6}, "thigh_r": {"flexion": 14}, "shin_r": {"flexion": 40}, "foot_r": {"dorsiflexion": -55}, "toes_r": {"extension": -25}, "upper_arm": {"flexion": 62, "rotation": -30}, "forearm": {"flexion": 10}, "radius": {"supination": -135}, "hand": {"flexion": -80}}, hold={"heel_l": fl, "ball_l": fl, "knee_r": fl, "instep_r": fl, "flat_palm": fl}, reach=["upper_arm", "thigh_l"])
    G["lizard"] = {"free": {**ARMS, "root": ["flexion"], **ONE("l"), **ONE("r")}, "spread": .06, "palms": 60, "within": {"hand": 20, "thigh": 24}, "faces": {**PALMS, "sole_l": UP}, "points": {"heel_l": [None, .03, None], "ball_l": [.29, .024, 0], "knee_r": [-.09, 0, -.86], "instep_r": [-.10, 0, None], "flat_palm_l": [.09, .005, .10], "flat_palm_r": [-.17, 0, .08]}}
    BACKLEG = {"knee_r": fl, "instep_r": fl}; P["lizard"]["hold"] = BACKLEG; P["lizard"]["reach"] = []; KR = {"knee_r": [-.09, 0, -.86], "instep_r": [-.10, 0, None]}
    pose("lizard_up", "all_fours", {}, hold=BACKLEG, reach=[]); G["lizard_up"] = {**FOURS, "free": {**ARMS, "root": ["flexion"], "thigh": ["flexion", "abduction"], "shin": ["flexion"]}, "points": {**KR, "knee_l": [.09, 0, -.86], "instep_l": [None, 0, None], "flat_palm_r": [None, 0, None], "flat_palm_l": [None, 0, None]}}
    pose("lizard_step", None, S({**ALL4, "root": {"flexion": 73}, "neck": {"flexion": -10}, "thigh_r": {"flexion": 50}, "shin_r": {"flexion": 67}, "foot_r": {"dorsiflexion": -58}, "toes_r": {"extension": -30}, "thigh_l": {"flexion": 138, "abduction": 32, "rotation": 14}, "shin_l": {"flexion": 146}, "foot_l": {"dorsiflexion": 5}, "toes_l": {"extension": 0}, "upper_arm": {"flexion": 76, "abduction": 4, "rotation": -31}}), hold=BACKLEG)
    G["lizard_step"] = {**FOURS, "free": {**ARMS, "root": ["flexion"], "thigh_r": ["flexion", "abduction"], "shin_r": ["flexion"]}, "points": {**KR, "flat_palm_r": [None, 0, None], "flat_palm_l": [None, 0, None]}}
    L = P["lizard"]["angles"]
    pose("lizard_land", None, S({**L, "root": {"flexion": 61}, "thigh_r": {"flexion": 20, "abduction": -5}, "shin_r": {"flexion": 48}, "thigh_l": {"flexion": 150, "abduction": 31, "rotation": 30}, "shin_l": {"flexion": 98, "rotation": 30}, "foot_l": {"dorsiflexion": 15, "inversion": -15}}), hold=BACKLEG); G["lizard_land"] = {**G["lizard"], "faces": PALMS, "points": {**G["lizard"]["points"], "heel_l": [None, .12, -.12], "ball_l": [.31, .12, None]}, "within": {}, "palms": 30, "free": {**G["lizard"]["free"], "spine": ["flexion"]}}
    q = G["lizard_step"]; G["lizard_step"] = {**q, "free": {**q["free"], **ONE("l")}, "points": {**q["points"], "heel_l": [None, .16, None], "ball_l": [.27, .13, None]}}
    for n in ("lizard_up", "lizard_step", "lizard_land", "lizard"): G[n] = {**G[n], "bone": {"hand_r>middle_01_r": [0.21, 0.06, 0.98], "hand_l>middle_01_l": [-0.21, 0.06, 0.98]}}  # the fingers forward: the hands do not turn on the floor
    G["lizard_land"]["points"] |= {"flat_palm_l": [.09, .02, .10], "flat_palm_r": [-.17, .02, .08]}; G["lizard_land"]["palms"] = 60
    clip("lizard", [(0, "lizard_up"), (.4, "lizard_up"), (1.3, "lizard_step", 1), (2.2, "lizard_land", 1), (2.8, "lizard"), (5.5, "lizard")], 4)
    # pigeon: the front shin across, the back leg long
    # butt lift: the bridge, up and down
    # the hip thrust with the shoulders: on the floor, one leg held up all the time
    BACKF = {"upper_back": fl, "heel_r": fl, "ball_r": fl}; q = P["bridge_low"]["angles"]; UPLEG = lambda up: {"thigh_l": {"flexion": up, "abduction": 1}, "shin_l": {"flexion": 14}, "foot_l": {"dorsiflexion": 5}}
    AT = {"radius": {"supination": -124.6}, "hand": {"flexion": -10.4, "deviation": -2.2}, "forearm": {"flexion": -.6}}
    pose("floor_low", "flat_hand", {**AT, "scapula": {"elevation": -4.2, "protraction": 1.7}, "root": {"flexion": -91}, "neck": {"flexion": 2}, "spine": {"flexion": 2}, "upper_arm": {"flexion": -4, "abduction": 14, "rotation": -48}, "thigh_r": {"flexion": 43, "abduction": 3.2, "rotation": 7.7}, "shin_r": {"flexion": 110, "rotation": -20}, "foot_r": {"dorsiflexion": -23}, **UPLEG(52)}, hold=BACKF, reach=["thigh_r"])
    pose("floor_top", "flat_hand", {**AT, "root": {"flexion": -114.3}, "spine": {"flexion": .5}, "neck": {"flexion": 14.8}, "scapula": {"elevation": -4.2, "protraction": 1.7}, "upper_arm": {"flexion": -32.5, "abduction": 4.4, "rotation": -48}, "thigh_r": {"flexion": -.7, "abduction": 3.2, "rotation": 7.7}, "shin_r": {"flexion": 109.9, "rotation": -20}, "foot_r": {"dorsiflexion": -1.9, "inversion": -1.4}, **UPLEG(29)}, hold=BACKF, reach=["thigh_r"])
    between("floor_mid", "floor_low", "floor_top", .5); P["floor_mid"]["angles"]["root"] = {"flexion": -107}
    for n in ("floor_low", "floor_mid", "floor_top"):
        G[n] = {"free": {**ARMS, "root": ["flexion"], "thigh_r": ["flexion", "abduction"], "shin_r": ["flexion"], "foot_r": ["dorsiflexion", "inversion"]}, "spread": .06, "floor": .5, "limits": .5, "within": {"root": 4, "thigh": 14, "shin": 12, "foot": 25}, "faces": PALMS, "spots": {"nape": ["spine_05", [0, .08, -.09]]}, "points": {"nape": [None, .015, None], "heel_r": [-.12, 0, 0], "ball_r": [-.13, 0, None], "knee_r": [-.13, None, None], "flat_palm_r": [None, .026 if n == "floor_low" else .038, None], "flat_palm_l": [None, .026 if n == "floor_low" else .038, None]}}
    there("single_leg_bridge", "floor_low", "floor_top", t=(.3, 1.5, 2.0), mid="floor_mid")
    clip("butt_lift", [(0, "bridge_low"), (.3, "bridge_low"), (1.4, "bridge_top"), (2.2, "bridge_top")], 1.8)

    # plank pull-through: feet wide, the free hand drags a dumbbell from one side to the other. The chest turns towards the
    # reaching arm's target, so that the arm passes under it and not through it; the hips stay nearly level
    WIDE = {**FLAT, "root": {"flexion": 76}, "spine": {"flexion": 1}, "neck": {"flexion": -6}, "scapula": {"protraction": 6.7, "elevation": -2.3}, "upper_arm": {"flexion": 70, "abduction": 5, "rotation": -35}, "forearm": {"flexion": -4}, "radius": {"supination": -145}, "hand": {"flexion": -92}, "thigh": {"flexion": 6, "abduction": 17, "rotation": -26}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": 13.5}, "toes": {"extension": 58}}
    HX, FX, BX, BZ = .18, .36, .29, -.22; grip = g["fingers"]("r", g["GRIP"])
    flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    WRISTS = {f"{k}_{x}": [f"hand_{x}", o] for x in "rl" for k, o in (("wrist", [0, 0, 0]), ("edge", [.06 if x == "r" else -.06, 0, 0]))}  # a hand that stays down keeps its direction
    def other(n):  # the same pose with left and right changed over
        q = P[n + "_r"]; mid = lambda j: j[-2:] not in ("_r", "_l")
        P[n + "_l"] = {**q, "angles": {flip(j): {k: -v if mid(j) and k in ("rotation", "side_bend") and j.split("_")[0] in ("root", "spine", "neck", "head") else v for k, v in a.items()} for j, a in q["angles"].items()}, "hold": {flip(k): v for k, v in q["hold"].items()}, "reach": [flip(k) for k in q["reach"]]}
        G[n + "_l"] = {"mirror": n + "_r"}
    def drag(n, turn, arm, elbow, sup, wrist, face, bell=None, hand=None, closed=1, hips=0):  # turn: of the chest; bell: x and the angle of its handle to the body's line; hand: where the free hand is
        pose(n + "_r", None, S({**WIDE, **back(1, turn), **NOD(-6, -turn / 5), **{k: {d: v * closed for d, v in a.items()} for k, a in grip.items() if closed}, "root": {"flexion": 76, "rotation": hips}, "upper_arm_r": arm, "forearm_r": {"flexion": elbow}, "radius_r": {"supination": sup}, "hand_r": {"flexion": wrist}}), hold={"flat_palm_l": fl, "ball": fl}, reach=[])
        if bell: x, w = bell[0], math.radians(bell[1]); at = {"handle_r": [x, .058, BZ], "end_r": [x - .1 * math.sin(w), .058, BZ - .1 * math.cos(w)]}
        else: at = {"flat_palm_r": hand}
        G[n + "_r"] = {"free": {**ARMS, "root": ["flexion", "rotation", "side_bend"], "thigh": ["flexion", "abduction", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"], "scapula_r": ["protraction"]}, "spread": .05, "palms": 12 if bell else 25,
            "within": {"scapula_r": 9, "root": 6, "thigh": 6, "foot": 8, "forearm_l": 4, "hand_l": 25}, "faces": {"palm_face_l": DOWNWARD, "palm_face": face, "toes_r": UP, "toes_l": UP}, "points": {"flat_palm_l": [HX, 0, 0], **at},
            "spots": {"handle_r": ["hand_r", [-.0247, -.0639, .0456]], "end_r": ["hand_r", [.0724, -.0409, .0518]], **WRISTS}, "like": ["plank_both", ["ball_r", "ball_l", "wrist_l", "edge_l"]], "com": [.04, None], "limits": .5, "margin": 7, "trunk": 1.2, "clear": 6, "floor": 2}
        other(n)
    import math
    drag("drag_far", 30, {"flexion": 68, "abduction": -25, "rotation": 0}, 12, -85, 0, [.7, .5, 0], bell=(BX, 0), hips=5)
    drag("drag_mid", 16, {"flexion": 60, "abduction": 5, "rotation": 10}, 40, -85, 0, [.9, .2, 0], bell=(0, 0), hips=3)
    drag("drag_near", 0, {"flexion": 40, "abduction": 14, "rotation": 5}, 45, -90, 0, [1, 0, 0], bell=(-BX, 0))
    drag("drag_over", 20, {"flexion": 60, "abduction": 0, "rotation": 10}, 55, -95, 0, [1, 0, 0], hand=[.0, .15, -.17], hips=3, closed=.4)
    drag("drag_off", 0, {"flexion": 50, "abduction": 14, "rotation": 0}, 55, -100, 0, [1, -.3, 0], hand=[-.22, .15, -.14], closed=.5)
    drag("drag_lift", 7, {"flexion": 65, "abduction": 8, "rotation": -15}, 45, -125, -40, [.3, -1, 0], hand=[-.17, .14, -.03], closed=.12)
    drag("drag_go", 14, {"flexion": 62, "abduction": 5, "rotation": 0}, 65, -105, -15, [.8, -.6, 0], hand=[-.09, .15, -.10], hips=2, closed=.25)
    drag("drag_set", 4, WIDE["upper_arm"], -4, -145, -92, DOWNWARD, hand=[-HX, 0, 0], closed=0)  # the weight goes to one hand before the other leaves the floor
    for x in "rl": P["drag_free_" + x] = P["drag_set_" + x]; P["drag_set_" + x] = {**P["drag_set_" + x], "hold": {"flat_palm": fl, "ball": fl}}; G["drag_free_" + x] = {"same": "drag_set_" + x}
    G["drag_set_r"]["like"][1] += ["wrist_r", "edge_r"]; G["drag_set_r"]["within"] |= {"forearm": 4, "hand": 25}
    pose("plank_both", None, WIDE, hold={"flat_palm": fl, "ball": fl}, reach=["upper_arm"])
    G["plank_both"] = {"free": {**ARMS, "root": ["flexion"], "thigh": ["abduction", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "within": {"forearm": 4}, "spread": .08, "palms": 20, "faces": {**PALMS, "toes_r": UP, "toes_l": UP}, "points": {"flat_palm_l": [HX, 0, 0], "flat_palm_r": [-HX, 0, 0], "ball_r": [-FX, 0, None], "ball_l": [FX, 0, None], "wrist_r": [-HX - .012, None, None], "wrist_l": [HX + .012, None, None], "edge_r": [None, .0113, None], "edge_l": [None, .0113, None]}, "spots": WRISTS, "bone": {"upper_arm_r>hand_r": [0, -1, .15], "upper_arm_l>hand_l": [0, -1, .15]}, "limits": .5, "margin": 7, "floor": .6, "even": True}
    turn = lambda t, x: [(t, "plank_both"), (t + .15, "plank_both"), *[(t + u, f"drag_{n}_{x}", *([1] if go else [])) for u, n, go in ((.35, "set", 0), (.55, "free", 0), (.8, "lift", 1), (1.02, "go", 1), (1.25, "over", 1), (1.6, "far", 0), (1.8, "far", 0), (2.4, "mid", 1), (3.0, "near", 0), (3.15, "near", 0), (3.4, "off", 1), (3.65, "lift", 1), (3.9, "set", 0))]]
    clip("plank_pull", [*turn(0, "r"), *turn(4.1, "l"), (8.2, "plank_both")], 3, ["r"], loop=True); M["plank_pull"]["ground"] = [["r", 1.6, 3.15], ["l", 5.7, 7.25]]

    # ---- where both arms point, in the room: +y up, +z forward, x away from the middle. Set after the check against
    # outside sources and a second review: straight elbows at the bottom, forearms that do not splay, grips as written.
    def arms(n, ua, fa, palm, sides="rl", **more):
        G[n] = {"free": {**ARMS}, "spread": .015, "bones": 70, "palms": 25, "bone": {}, "faces": {}, **more}; bone, face = dict(more.get("bone", {})), dict(more.get("faces", {}))
        for x in "rl":
            m = -1 if x == "r" else 1; u, f, q = (ua, fa, palm) if x in sides else (HANG if n[:6] != "front_" else FRONT)
            bone |= {f"upper_arm_{x}>forearm_{x}": [m * u[0], *u[1:]], f"forearm_{x}>hand_{x}": [m * f[0], *f[1:]]}; face["palm_face" if x == "r" else "palm_face_l"] = [m * q[0], *q[1:]]
        G[n]["bone"], G[n]["faces"] = bone, face
    HANG = ([.17, -1, .0], [.15, -1, .10], [-1, 0, 0]); FRONT = ([.085, -1, .22], [-.01, -1, .30], [0, 0, -1])
    arms("curl_low", [.22, -1, .02], [.20, -1, .15], [0, 0, 1]); arms("curl_top", [.19, -1, .24], [.12, .78, .62], [0, .62, -.78])  # the inner plates stay off the thighs and the chest
    arms("hammer_curl_low", *HANG)
    for x in "rl": arms("hammer_curl_" + x, [.15, -1, .06], [.02, .78, .62], [-1, 0, 0], sides=x)
    arms("front_raise_low", *FRONT)
    for x, y in ("rl", "lr"):  # the wrists are kept close to the draft, or the hanging dumbbell tilts while the other one rises
        arms("front_raise_" + x, [.05, .16, 1], [-.02, .18, 1], [0, -1, 0], sides=x, within={"hand": 3}); P["front_raise_" + x]["angles"] |= {f"hand_{x}": {"flexion": 3, "deviation": 3}, f"hand_{y}": {"flexion": 10, "deviation": 0}}
    # ---- further standing work with two dumbbells, both arms together
    def pair(n, draft, low, up, top, times=(.3, 1.4, 1.8, 3.2)):
        pose(n + "_low", "bar_grip", {**LEGS, **draft}, hold=FEET, reach=["thigh"]); pose(n + "_top", n + "_low", up)
        arms(n + "_low", *low); arms(n + "_top", *top); a, b, c, d = times
        clip(n, [(0, n + "_low"), (a, n + "_low"), (b, n + "_top"), (c, n + "_top"), (d, n + "_low")], (b + c) / 2, BOTH, loop=True)
    OUT = ([.23, -1, .0], [.20, -1, .10], [-1, 0, 0])  # hanging a little wider, so that the plates clear the thighs
    SIDE = {"upper_arm": {"flexion": 2, "abduction": 4}, "forearm": {"flexion": 8}, "radius": {"supination": -85}, "hand": {"deviation": -6}}
    pair("hammer_curl_both", SIDE, OUT, {"upper_arm": {"flexion": 8, "abduction": 5, "rotation": 6}, "forearm": {"flexion": 126}, "hand": {"deviation": 0}}, ([.15, -1, .06], [.02, .78, .62], [-1, 0, 0]))
    pair("front_raise_both", {"upper_arm": {"flexion": 16, "abduction": 0}, "forearm": {"flexion": 10}, "radius": {"supination": -150}, "hand": {"flexion": 0}}, FRONT, {"upper_arm": {"flexion": 86, "abduction": 0}}, ([.13, .16, 1], [.06, .18, 1], [0, -1, 0]))
    # side raise: the arms rise a little in front of the line of the shoulders, elbows slightly bent, to shoulder height
    pair("lateral_raise", SIDE, OUT, {"upper_arm": {"flexion": 12, "abduction": 84}, "forearm": {"flexion": 14}, "radius": {"supination": -150}, "hand": {"deviation": 0}}, ([1, -.03, .20], [1, -.10, .30], [0, -1, 0]))
    # press: from beside the shoulders, elbows below them, palms forward; the elbows go out and up and the dumbbells come together above the head, the elbows stay a little bent
    n = "shoulder_press"; GRIPS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}  # the middle of each palm, and a point 0.2 m along the handle towards the little finger
    for k, a, ua, fa, tilt in (("low", (10, 45, 70, 136), [.60, -.76, .12], [.03, 1, .03], 0), ("half", (20, 105, 80, 84), [.88, .40, .12], [-.68, .78, -.02], .05), ("top", (20, 160, 80, 24), [.31, 1, .03], [-.17, 1, -.03], .0)):
        pose(f"{n}_{k}", "bar_grip", {**LEGS, "upper_arm": {"flexion": a[0], "abduction": a[1], "rotation": a[2]}, "forearm": {"flexion": a[3]}, "radius": {"supination": -150}}, hold=FEET, reach=["thigh"])
        arms(f"{n}_{k}", ua, fa, [.28, 0, .96], palms=12, limits=1, margin=4, even=True, within={"hand": 25}, spots=GRIPS, meet={"bar_r>hub_r": [-.2, .2 * tilt, 0], "bar_l>hub_l": [.2, .2 * tilt, 0]})
    clip(n, [(0, n + "_low"), (.3, n + "_low"), (.95, n + "_half", 1), (1.6, n + "_top"), (2.0, n + "_top"), (2.8, n + "_half", 1), (3.6, n + "_low")], 1.8, BOTH, loop=True)
    # shrug: only the shoulders rise
    pair("shrug", SIDE, OUT, {"scapula": {"elevation": 23}}, ([.31, -1, .0], [.28, -1, .10], [-1, 0, 0]), times=(.3, 1.2, 1.9, 3.0))

    # ---- yoga on the feet: chair pose and the standing forward fold. Feet hip-width apart and flat, the weight over them.
    STAND = {"heel_r": [-.09, 0, 0], "heel_l": [.09, 0, 0], "ball_r": [-.10, 0, None], "ball_l": [.10, 0, None]}
    def onfeet(n, com=.07, **more):
        faces = {"sole_r": UP, "sole_l": UP, **more.pop("faces", {})}
        G[n] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "soles": 40, "bones": 40, "palms": 15, "spread": .04, "points": {**STAND, **more.pop("points", {})}, "faces": faces, "com": [None, com], **more}
    IN = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    pose("stand_tall", None, {**FLAT, **LEGS, "upper_arm": {"flexion": 2, "abduction": 6}, "forearm": {"flexion": 6}, "radius": {"supination": -85}}, hold=FEET, reach=["thigh"])
    onfeet("stand_tall", faces=IN, bone={"upper_arm_r>hand_r": [-.16, -1, .04], "upper_arm_l>hand_l": [.16, -1, .04], "spine_01>neck_01": [0, 1, 0]})
    # chair: the knees bend until the thighs slope about 25 degrees, the trunk leans forward and the arms reach up in line with it
    pose("chair_top", None, {**FLAT, "root": {"flexion": 26}, "neck": {"flexion": -8}, "thigh": {"flexion": 92, "abduction": 2}, "shin": {"flexion": 78}, "foot": {"dorsiflexion": 22},
         "upper_arm": {"flexion": 165, "abduction": 5}, "forearm": {"flexion": 4}, "radius": {"supination": -85}}, hold=FEET, reach=["thigh"])
    onfeet("chair_top", faces=IN, within={"root": 30}, bone={"spine_01>neck_01": [0, 1, .42], "thigh_r>shin_r": [0, -.45, 1], "thigh_l>shin_l": [0, -.45, 1], "upper_arm_r>hand_r": [-.10, 1, .42], "upper_arm_l>hand_l": [.10, 1, .42]})
    between("chair_mid", "stand_tall", "chair_top", .5); onfeet("chair_mid")
    there("chair_pose", "stand_tall", "chair_top", t=(.5, 2.4, 4.6), mid="chair_mid")
    # forward fold: the hips fold until the trunk hangs down the front of nearly straight legs, the fingertips at the floor
    # the back stays long: the hips do the folding, the knees give a little, the elbows bend so that the fingertips rest on the floor
    pose("fold_top", None, {**FLAT, "root": {"flexion": 124}, **back(12), "neck": {"flexion": 6}, "thigh": {"flexion": 132, "abduction": 2}, "shin": {"flexion": 12}, "foot": {"dorsiflexion": 4},
         "upper_arm": {"flexion": 112, "abduction": 8}, "forearm": {"flexion": 40}, "radius": {"supination": -150}}, hold=FEET, reach=["thigh"])
    onfeet("fold_top", within={"shin": 5, "root": 10, "thigh": 14}, points={"fingertip_r": [-.17, .012, .17], "fingertip_l": [.17, .012, .17]}, bone={"spine_01>neck_01": [0, -.70, .71]}, faces={"palm_face": [0, 0, -1], "palm_face_l": [0, 0, -1]})
    between("fold_mid", "stand_tall", "fold_top", .5); onfeet("fold_mid", within={"shin": 8}, bone={"spine_01>neck_01": [0, .35, 1], "upper_arm_r>hand_r": [-.1, -1, .1], "upper_arm_l>hand_l": [.1, -1, .1]})
    there("forward_fold", "stand_tall", "fold_top", t=(.5, 2.8, 5.2), mid="fold_mid")
    arms("rdl_top", [.22, -1, .02], [.20, -1, .10], [-1, 0, 0]); arms("rdl_mid", [.24, -1, -.12], [.20, -1, -.06], [-1, 0, 0]); arms("rdl_low", [.20, -1, -.38], [.17, -1, -.32], [-1, 0, 0])
    arms("row_palms_in_low", [.37, -.91, -.21], [.10, -.97, .24], [-1, 0, 0]); arms("row_palms_in_top", [.35, .42, -.84], [.08, -.99, .07], [-1, 0, 0])
    arms("row_two_low", [.08, -1, 0], [.04, -1, .05], [0, 0, -1]); arms("row_two_top", [.36, .25, -1], [-.02, -1, .10], [-.6, 0, -.8])
    arms("row_elbows_out_low", [.10, -1, 0], [.06, -1, .05], [0, 0, -1]); arms("row_elbows_out_top", [1, .12, -.12], [.02, -1, .04], [0, 0, -1])
    arms("chest_low", [.08, -1, 0], [.05, -1, .05], [-1, 0, 0]); arms("chest_top", [.25, .30, -1], [.04, -1, .12], [-1, 0, 0])
    arms("incline_row_low", [.15, -1, -.12], [.05, -1, .18], [-1, 0, 0]); arms("incline_row_top", [.25, .48, -.85], [.02, -1, .0], [-1, 0, 0])
    for n in ("incline", "flexor"): 
        w = {"free": {k: v for k, v in ARMS.items() if k != "hand"}} if n == "flexor" else {}; f = 6 if n == "flexor" else 25
        arms(n + "_low", [.25, -1, .06], [.24, -1, .14], [0, 0, 1], palms=f, **w); arms(n + "_top", [.24, -1, .12], [.10, .72, .70], [0, .7, -.7], palms=f, **w)
    arms("flexor_low", [.24, -1, .06], [.25, -1, .14], [0, 0, 1], palms=6, free={k: v for k, v in ARMS.items() if k != "hand"})  # the inner plates clear the seat
    arms("incline_top", [.30, -1, .12], [.26, .58, .80], [0, .7, -.7])  # the inner plates stay beside the chest
    # presses on the bench: the handles level and in line, the elbows well below the shoulders at the bottom and a little bent at the top
    HANDLES = dict(palms=12, limits=1, margin=4, within={"hand": 20}, spots={"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}, meet={"bar_r>hub_r": [-.2, 0, 0], "bar_l>hub_l": [.2, 0, 0]})
    for n, tip in (("press", 0), ("decline", .08)):
        for k, ua, fa in (("low", [.58, -.64 + tip, .52], [.12, 1, .04]), ("half", [.80, .28, .52], [-.34, .92, -.16]), ("top", [.25, .95, .14], [-.18, 1, -.04])): arms(f"{n}_{k}", ua, fa, [.28, 0, .96], **HANDLES)
    # clean: the dumbbells start low beside the feet and finish on the shoulders, elbows forward
    P["clean_low"]["angles"] |= {"root": {"flexion": 57}, "thigh": {"flexion": 124, "abduction": 14, "rotation": 12}, "shin": {"flexion": 97, "rotation": -15}, "foot": {"dorsiflexion": 30}}
    arms("clean_low", [.35, -1, .0], [.31, -1, .20], [-1, 0, 0]); arms("clean_mid", [.37, -1, -.04], [.33, -1, .16], [-1, 0, 0]); arms("clean_pull", [.55, -1, -.10], [.10, -1, .45], [-1, 0, 0])
    arms("clean_top", [.20, -.62, .80], [.10, .95, -.22], [-1, 0, 0])
    # one-arm row: the working elbow straight at the bottom
    P["row_low"]["angles"]["forearm_l"] = {"flexion": -5}
    for n in ("calf_low", "calf_mid", "calf_top"): P[n]["angles"]["forearm"] = {"flexion": -4}
    # pullovers and the press on one dumbbell: it starts above the chest, the hips a little below the shoulders
    for n in ("pullover_top", "straight_top", "close_top"):
        P[n]["angles"] = {**P[n]["angles"], "root": {"flexion": -78}, "thigh": {"flexion": 17, "abduction": 8, "rotation": 5}}
        d = dict(G[n]); d["free"] = {**d["free"], "hand": ["flexion"]}; b = d["bone"]["upper_arm_r>hand_r"]; d["bone"] = {"upper_arm_r>hand_r": [b[0], 1, .14], "upper_arm_l>hand_l": [-b[0], 1, .14]}
        if n != "pullover_top": d["points"] = {"flat_palm_r": [-.085, None, None], "flat_palm_l": [.085, None, None]}
        G[n] = d
    for n in ("pullover_mid", "pullover_low", "straight_mid", "straight_low", "close_low", "close_mid"):
        P[n]["angles"] = {**P[n]["angles"], "root": {"flexion": -78}, "thigh": {"flexion": 17, "abduction": 8, "rotation": 5}}
    # behind the head the palms face up, so that the plate lies flat on them
    for n in ("pullover_mid", "straight_mid", "pullover_low", "straight_low"):
        up = [0, 1, .35 if n == "pullover_mid" else 0 if n == "straight_mid" else -.2]; G[n] = {**G[n], "palms": 40, "faces": {"palm_face": up, "palm_face_l": up}}
    # with straight arms the trunk lies level, so that the arms can go down past it
    for n in ("top", "mid", "low"): P["straight_" + n]["angles"] = {**P["straight_" + n]["angles"], "root": {"flexion": -88}, "neck": {"flexion": 2}, "thigh": {"flexion": 2, "abduction": 12, "rotation": 5}, "shin": {"flexion": 82}, "foot": {"dorsiflexion": -6}}
    for n, line in (("top", (1, .04)), ("mid", (.55, -.83)), ("low", (-.17, -1))): G["straight_" + n]["bone"] = {"upper_arm_r>hand_r": [.22, *line], "upper_arm_l>hand_l": [-.22, *line]}
    G["straight_mid"]["faces"] = {f: [0, 1, -.22] for f in ("palm_face", "palm_face_l")}; G["straight_mid"]["palms"] = 25
    P["straight_low"]["angles"]["upper_arm"] = {"flexion": 172, "abduction": 4, "rotation": -45}
    for n in ("top", "mid", "low"): G["pullover_" + n] = {**G["pullover_" + n], "points": {"flat_palm_r": [-.07, None, None], "flat_palm_l": [.07, None, None]}}
    G["pullover_mid"] = {**G["pullover_mid"], "palms": 25, "free": {**G["pullover_mid"]["free"], "hand": ["flexion"]}, "faces": {"palm_face": [0, 1, .5], "palm_face_l": [0, 1, .5]}}
    # press on one dumbbell: the elbows wide enough for the lower plate to pass between the forearms
    for n, ua, fa in (("close_low", [.18, .30, .94], [-.44, .86, -.22]), ("close_mid", [.16, .68, .70], [-.38, .90, -.12])):
        G[n] = {"free": {**ARMS, "hand": ["flexion"]}, "spread": .02, "palms": 10, "bones": 50, "within": {"hand": 40, "radius": 12}, "points": {"flat_palm_r": [-.075, None, None], "flat_palm_l": [.075, None, None]}, "faces": {"palm_face": UP, "palm_face_l": UP},
                "bone": {"upper_arm_r>forearm_r": [-ua[0], *ua[1:]], "upper_arm_l>forearm_l": ua, "forearm_r>hand_r": [-fa[0], *fa[1:]], "forearm_l>hand_l": fa}}
    # goblet squat: feet at shoulder width, toes out, the dumbbell upright against the chest all the way down; lean and depth as in TalktoFit: a straight back, the thighs just above level
    for n in ("stand", "50", "85", "bottom"):
        k = "goblet_" + n; q = G[k]; th = {"stand": 0, "50": -1.3, "85": -.52, "bottom": -.13}[n]
        P[k]["angles"] = {**P[k]["angles"], "root": {"flexion": {"stand": 3, "50": 14, "85": 18, "bottom": 25}[n]}, "foot": {**P[k]["angles"]["foot"]}, "thigh": {**P[k]["angles"]["thigh"], "abduction": {"stand": 12, "50": 18, "85": 26, "bottom": 34}[n], "rotation": 20}}
        if n == "bottom": P[k]["angles"] |= {"thigh": {"flexion": 104, "abduction": 27, "rotation": 8}, "shin": {"flexion": 120, "rotation": -28}, "foot": {"dorsiflexion": 35, "inversion": 6}, "upper_arm": {"flexion": 40, "abduction": 16, "rotation": -37}, "forearm": {"flexion": 116}, "radius": {"supination": -10}, "hand": {"flexion": -60, "deviation": 22}}
        G[k] = {**q, "palms": 40, "free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 5 if n == "bottom" else 24, "upper_arm": 50, "forearm": 40, "hand": 12 if n == "bottom" else 99, "foot": 5 if n == "bottom" else 99}, "bones": 40, "soles": 40, "spots": {"hipmid": ["pelvis", [0, 0, 0]], "chest_r": ["spine_05", [-.085, .07, .27]], "chest_l": ["spine_05", [.085, .07, .27]]}, "meet": {"flat_palm_r>chest_r": [0, 0, 0], "flat_palm_l>chest_l": [0, 0, 0]},
            "points": {"hipmid": [0, None, {"50": -.09, "85": -.14}.get(n)], "heel_r": [-.17, 0, 0], "heel_l": [.17, 0, 0], "ball_r": [-.235, 0, None], "ball_l": [.235, 0, None]}, "faces": {"palm_face": [.8, 1, 0], "palm_face_l": [-.8, 1, 0], "sole_r": UP, "sole_l": UP}, "bone": {"upper_arm_r>forearm_r": [-.45, -1, .35], "upper_arm_l>forearm_l": [.45, -1, .35], "spine_01>neck_01": [0, 1, {"stand": .02, "50": .26, "85": .38, "bottom": .46}[n]], **({} if n == "stand" else {"thigh_r>shin_r": [-.62, th, 1], "thigh_l>shin_l": [.62, th, 1]})}, "com": [None, .125]}
    # criss-cross: both hands behind the head, elbows wide
    for n in ("cross_r", "cross_l"):
        G[n] = {"free": {**ARMS, "scapula": ["protraction"]}, "within": {"scapula": 12}, "spread": .05, "spots": {f"skull_{x}": ["head", [(-1 if x == "r" else 1) * .075, .11, -.14]] for x in "rl"}, "meet": {f"flat_palm_{x}>skull_{x}": [0, 0, 0] for x in "rl"}}
    # cobra starts with the forehead on the floor
    P["cobra_low"]["angles"] = {**P["cobra_low"]["angles"], "spine_04": {"flexion": .6}, "neck": {"flexion": 4}}

    # calf raise on a dumbbell: one foot on its handle, a hand on a post
    RAIL("roll", 1.02, .44, .42, [{"id": "handle", "kind": "box", "at": [-.025, .035, .19], "size": [.29, .07, .05], "finish": "steel", "edge": .016}, *[{"id": f"plate_{i}", "kind": "box", "at": [x, .06, .185], "size": [.06, .12, .12], "finish": "rubber", "edge": .03} for i, x in (("a", -.17), ("b", .125))]])
    for n, foot, toe in (("roll_low", 17, 0), ("roll_mid", -5, 14), ("roll_top", -26, 28)):
        pose(n, None, {"root": {"flexion": 5}, "thigh_r": {"flexion": 3, "abduction": -7}, "shin_r": {"flexion": 4}, "foot_r": {"dorsiflexion": foot, "inversion": 5}, "toes_r": {"extension": toe}, "thigh_l": {"flexion": 14, "abduction": 5}, "shin_l": {"flexion": 60}, "foot_l": {"dorsiflexion": -20},
            "upper_arm": {"flexion": 25, "abduction": 10, "rotation": -20}, "forearm": {"flexion": 30}, "radius": {"supination": -140}, "hand": {"flexion": -50}}, setup="roll", hold={"ball_r": {"prop": "handle"}})
        G[n] = {"free": {"thigh_r": ["abduction", "rotation"], **ARMS}, "within": {"thigh_r": 4}, "spread": .08, "palms": 15, "points": {"ball_r": [-.09, .07, .185], **ONRAIL(.27, 1.02, .44)}, "faces": PALMS}
    clip("calf_raise_roll", [(0, "roll_low"), (.4, "roll_low"), (1.0, "roll_mid", 1), (1.6, "roll_top"), (2.2, "roll_top"), (3.0, "roll_mid", 1), (3.8, "roll_low")], 1.9, loop=True, setup="roll")

    # further exercises, one file per batch: more_<name>.py with add(names), which gets every name defined above
    import glob, importlib, os
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "more_*.py"))): importlib.import_module(os.path.basename(f)[:-3]).add({**g, **locals()})
