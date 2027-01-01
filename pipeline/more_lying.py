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
    arms("fly_top", [.24, 1, .0], [-.22, 1, .0], [-1, -.22, 0], **W); arms("fly_mid", [.75, .66, .0], [.386, .923, .0], [-.923, .386, 0], **W); arms("fly_low", [1, -.12, .0], [.944, .329, .0], [-.329, .944, 0], **W)
    there("dumbbell_fly", "fly_top", "fly_low", t=(.3, 1.8, 2.2), mid="fly_mid", bells=BOTH, setup="long_bench")

    # ---- floor press: on the back on the floor, knees bent and feet flat. The upper arms come down to the floor, then the arms straighten above the chest
    ONFLOOR = {"upper_back": fl, **FEET}
    FLOORLEGS = {"root": {"flexion": -91}, "neck": {"flexion": 2}, "spine": {"flexion": 2}, "thigh": {"flexion": 43, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 110, "rotation": -20}, "foot": {"dorsiflexion": -23}}
    pose("floorpress_low", "bar_grip", {**FLOORLEGS, "upper_arm": {"flexion": -8, "abduction": 50}, "forearm": {"flexion": 88}, "radius": {"supination": -150}, "scapula": {"protraction": -6}}, hold=ONFLOOR, reach=["thigh"])
    pose("floorpress_top", "floorpress_low", {"upper_arm": {"flexion": 90, "abduction": -7}, "forearm": {"flexion": 7}, "scapula": {"protraction": 4}})
    arms("floorpress_low", [.72, -.22, .66], [.0, 1, .0], [0, 0, 1]); arms("floorpress_top", [.12, 1, .05], [-.02, 1, .02], [0, 0, 1])
    there("floor_press", "floorpress_low", "floorpress_top", bells=BOTH)

    # ---- incline press: on the sloped bench of the incline curl. From beside the upper chest to straight arms above the shoulders
    pose("inclinepress_low", "bar_grip", {**{k: v for k, v in P["incline_low"]["angles"].items() if k in ("shin", "foot")}, "neck": {"flexion": -.2}, "root": {"flexion": -57}, "thigh": {"flexion": 35, "abduction": 14, "rotation": 8}, "upper_arm": {"flexion": 30, "abduction": 58}, "forearm": {"flexion": 92}, "radius": {"supination": -150}, "scapula": {"protraction": -8}}, setup="seat", hold=SIT, reach=["thigh"])
    pose("inclinepress_top", "inclinepress_low", {"upper_arm": {"flexion": 140, "abduction": -7}, "forearm": {"flexion": 7}, "scapula": {"protraction": 4}})
    arms("inclinepress_low", [.66, -.68, .14], [.0, 1, .0], [0, 0, 1]); arms("inclinepress_top", [.13, 1, .0], [-.01, 1, .0], [0, 0, 1])
    there("incline_press", "inclinepress_low", "inclinepress_top", bells=BOTH, setup="seat", slopes=[{**LEAN[0], "tilt": -43}])

    # ---- lying triceps extension: on the flat bench. The upper arms stay upright, the elbows bend until the dumbbells are beside the head
    pose("skull_top", "bar_grip", {**LIE, "upper_arm": {"flexion": 94, "abduction": -4}, "forearm": {"flexion": 5}, "radius": {"supination": -85}}, setup="long_bench", hold=ONBENCH, reach=["thigh"])
    pose("skull_low", "skull_top", {"forearm": {"flexion": 115}})
    between("skull_mid", "skull_top", "skull_low", .5)
    arms("skull_top", [.03, 1, -.04], [.03, 1, -.12], [-1, 0, 0], within={"hand": 12, "forearm": 3, "upper_arm": 12}); arms("skull_mid", [.03, 1, -.04], [.0, .45, -.9], [-1, 0, 0], **W); arms("skull_low", [.03, 1, -.04], [.0, -.55, -.83], [-1, 0, 0], **W)
    there("skullcrusher", "skull_top", "skull_low", t=(.3, 1.8, 2.2), mid="skull_mid", bells=BOTH, setup="long_bench")

    # ---- glute bridge with a dumbbell: the bridge, one dumbbell lying across the hips, a hand on each end of it
    CLOSED = {**fingers("r", GRIP), **fingers("l", GRIP)}
    pose("dgb_low", "glute_bridge", {**P["bridge_low"]["angles"], **HANDS, **CLOSED}, hold=ONFLOOR, reach=["thigh"])
    pose("dgb_top", "glute_bridge", {**HANDS, **CLOSED}, hold=ONFLOOR, reach=["thigh"])
    for n in ("dgb_low", "dgb_top"):
        G[n] = {"free": {**ARMS}, "spread": .02, "spots": {"bell_r": ["pelvis", [-.185, .05, .215]], "bell_l": ["pelvis", [.185, .05, .215]]}, "meet": {f"flat_palm_{x}>bell_{x}": [0, 0, 0] for x in "rl"}}
    there("dumbbell_glute_bridge", "dgb_low", "dgb_top", t=(.3, 1.6, 2.2), bells=[{"joint": "pelvis", "at": [0, .05, .18], "axis": [1, 0, 0]}])
