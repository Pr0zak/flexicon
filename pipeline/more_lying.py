"""Dumbbell work lying on a bench or on the floor: fly, floor press, incline press, lying triceps extension, glute bridge."""

def add(L):
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip, between, there, arms = (L[k] for k in ("pose", "clip", "between", "there", "arms"))
    FEET, ARMS, BOTH, LIE, SIT, LEAN, fl = (L[k] for k in ("FEET", "ARMS", "BOTH", "LIE", "SIT", "LEAN", "fl"))
    HANDS, GRIP, fingers = L["HANDS"], L["GRIP"], L["fingers"]
    ONBENCH = {"mid_back": {"prop": "pad"}, **FEET}

    # ---- fly: on the flat bench of the bench press. The arms open from above the chest to the sides, elbows a little bent, palms towards each other
    pose("fly_top", "bar_grip", {**LIE, "upper_arm": {"flexion": 90, "abduction": -7, "rotation": -90}, "forearm": {"flexion": 26}, "radius": {"supination": -5}, "scapula": {"protraction": 4}}, setup="long_bench", hold=ONBENCH, reach=["thigh"])
    pose("fly_low", "fly_top", {"upper_arm": {"flexion": 64, "abduction": 85, "rotation": -72}, "forearm": {"flexion": 20}, "radius": {"supination": 5}, "scapula": {"protraction": -8}})
    between("fly_mid", "fly_top", "fly_low", .5)
    W = {"within": {"hand": 12}}
    for k, ua, fa in (("top", [.24, 1, .0], [-.22, 1]), ("mid", [.75, .66, .0], [.386, .923]), ("low", [1, -.03, .08], [.90, .43])):  # the handles stay square to the forearm, from head to foot
        arms(f"fly_{k}", ua, [*fa, 0], [-.96 * fa[1], .96 * fa[0], .28], **{**L["HANDLES"], "meet": {"bar_r>hub_r": [0, 0, .2], "bar_l>hub_l": [0, 0, .2]}})
    there("dumbbell_fly", "fly_top", "fly_low", t=(.3, 1.8, 2.2), mid="fly_mid", bells=BOTH, setup="long_bench")

    # ---- floor press: on the back on the floor, knees bent and feet flat. The upper arms come down to the floor, then the arms straighten above the chest
    ONFLOOR = {"upper_back": fl, **FEET}
    FLOORLEGS = {"root": {"flexion": -91}, "neck": {"flexion": 2}, "spine": {"flexion": .5}, "thigh": {"flexion": 43, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 110, "rotation": -20}, "foot": {"dorsiflexion": -23}}
    GRIPS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}  # the middle of each palm, and a point 0.2 m along the handle towards the little finger
    pose("floorpress_low", "bar_grip", {**FLOORLEGS, "thigh": {"flexion": 43, "abduction": 16, "rotation": 2}, "upper_arm": {"flexion": -8, "abduction": 50}, "forearm": {"flexion": 88}, "radius": {"supination": -150}, "scapula": {"protraction": -6}, "neck": {"flexion": .2}}, hold=ONFLOOR, reach=["thigh"])
    pose("floorpress_top", "floorpress_low", {"upper_arm": {"flexion": 86, "abduction": 4}, "forearm": {"flexion": 30}, "scapula": {"protraction": 4}, "neck": {"flexion": 1.2}})  # the back of the head stays on the floor
    for k, ua, fa in (("low", [.74, -.22, .64], [.0, 1, -.08]), ("top", [.32, 1, .12], [-.15, 1, -.06])):
        arms("floorpress_" + k, ua, fa, [-.18, 0, .98], palms=12, limits=1, margin=4, even=True, within={"hand": 25}, spots=GRIPS, meet={"bar_r>hub_r": [-.18, 0, .085], "bar_l>hub_l": [.18, 0, .085]})
    there("floor_press", "floorpress_low", "floorpress_top", bells=BOTH)

    # ---- incline press: on the sloped bench of the incline curl. From beside the upper chest to straight arms above the shoulders
    L["bench"]("seat_35", -.47, .36, .42, .34)  # the seat for a back slope of 35 degrees
    pose("inclinepress_low", "bar_grip", {**{k: v for k, v in P["incline_low"]["angles"].items() if k in ("shin", "foot")}, "neck": {"flexion": -.2}, "root": {"flexion": -65}, "thigh": {"flexion": 27, "abduction": 14, "rotation": 8}, "upper_arm": {"flexion": 22, "abduction": 58}, "forearm": {"flexion": 92}, "radius": {"supination": -150}, "scapula": {"protraction": -8}}, setup="seat_35", hold=SIT, reach=["thigh"])
    pose("inclinepress_top", "inclinepress_low", {"upper_arm": {"flexion": 130, "abduction": -4}, "forearm": {"flexion": 22}, "scapula": {"protraction": 4}}); between("inclinepress_half", "inclinepress_low", "inclinepress_top", .5)
    for k, ua, fa in (("low", [.58, -.77, .20], [.12, 1, .12]), ("half", [.88, .22, .40], [-.38, .91, -.12]), ("top", [.25, .96, .08], [-.18, 1, -.03])): arms(f"inclinepress_{k}", ua, fa, [.28, 0, .96], **L["HANDLES"], **({"points": {"hub_r": [-.145, None, None], "hub_l": [.145, None, None]}} if k == "top" else {}))
    there("incline_press", "inclinepress_low", "inclinepress_top", mid="inclinepress_half", bells=BOTH, setup="seat_35", slopes=[{**LEAN[0], "tilt": -35}])

    # ---- lying triceps extension: on the flat bench. The upper arms lean a little towards the head and stay there, the elbows bend until the dumbbells are beside the head
    FORWARD = {**LIE, "neck": {"flexion": 1.8}, "thigh": {"flexion": -13, "abduction": 18, "rotation": 8}, "shin": {"flexion": 66}, "foot": {"dorsiflexion": -18}}  # the feet a little ahead of the knees
    pose("skull_top", "bar_grip", {**FORWARD, "upper_arm": {"flexion": 108, "abduction": -4}, "forearm": {"flexion": 5}, "radius": {"supination": -85}}, setup="long_bench", hold=ONBENCH, reach=["thigh"])
    pose("skull_low", "skull_top", {"forearm": {"flexion": 108}})
    between("skull_mid", "skull_top", "skull_low", .5)
    arms("skull_top", [.03, 1, -.25], [.03, 1, -.34], [-1, 0, 0], within={"hand": 12, "forearm": 3, "upper_arm": 12}); arms("skull_mid", [.03, 1, -.25], [.0, .36, -.93], [-1, 0, 0], **W); arms("skull_low", [.03, 1, -.25], [.0, -.58, -.82], [-1, 0, 0], **W)
    there("skullcrusher", "skull_top", "skull_low", t=(.3, 1.8, 2.2), mid="skull_mid", bells=BOTH, setup="long_bench")

    # ---- glute bridge with a dumbbell: the bridge, one dumbbell lying across the hips, a hand on each end of it
    CLOSED = {**fingers("r", GRIP), **fingers("l", GRIP)}
    pose("dgb_low", "glute_bridge", {**P["bridge_low"]["angles"], **HANDS, **CLOSED}, hold=ONFLOOR, reach=["thigh"])
    pose("dgb_top", "glute_bridge", {**HANDS, **CLOSED}, hold=ONFLOOR, reach=["thigh"])
    pose("dgb_mid", "glute_bridge", {"root": {"flexion": -102.7}, "spine": {"flexion": 1.2}, "thigh": {"flexion": 21, "abduction": 3.2, "rotation": 7.7}, "scapula": {"elevation": -4.2, "protraction": 1.7}, **HANDS, **CLOSED}, hold=ONFLOOR, reach=["thigh"])
    for n in ("dgb_low", "dgb_mid", "dgb_top"):
        G[n] = {"free": {**ARMS}, "spread": .02, "spots": {"bell_r": ["pelvis", [-.185, .05, .215]], "bell_l": ["pelvis", [.185, .05, .215]]}, "meet": {f"flat_palm_{x}>bell_{x}": [0, 0, 0] for x in "rl"}}
    there("dumbbell_glute_bridge", "dgb_low", "dgb_top", t=(.3, 1.6, 2.2), mid="dgb_mid", bells=[{"joint": "pelvis", "at": [0, .05, .18], "axis": [1, 0, 0]}])
