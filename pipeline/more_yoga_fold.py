"""Mountain pose and the standing half forward bend, which starts in the forward fold."""

def add(L):
    P, G = L["P"], L["G"]; pose, between, there, onfeet, clip = (L[k] for k in ("pose", "between", "there", "onfeet", "clip"))
    FEET, FLAT, LEGS, IN, back = (L[k] for k in ("FEET", "FLAT", "LEGS", "IN", "back"))
    # ---- half forward bend: from the fold the trunk lifts until it is level and long, the hands on the shins
    pose("half_top", None, {**FLAT, "root": {"flexion": 84}, **back(0), "neck": {"flexion": -4}, "thigh": {"flexion": 90, "abduction": 2}, "shin": {"flexion": 8}, "foot": {"dorsiflexion": 2},
         "upper_arm": {"flexion": 82, "abduction": 0}, "forearm": {"flexion": 6}, "radius": {"supination": -140}, "hand": {"flexion": -20}}, hold=FEET, reach=["thigh"])
    SHIN = {"spots": {"shin_a": ["shin_r", [0, -.095, .066]], "shin_b": ["shin_l", [0, -.095, .066]]}, "meet": {"flat_palm_r>shin_a": [0, 0, 0], "flat_palm_l>shin_b": [0, 0, 0]}}
    onfeet("half_top", within={"shin": 5, "root": 8, "thigh": 14}, bone={"spine_01>neck_01": [0, .04, 1]}, faces={"palm_face": [0, 0, -1], "palm_face_l": [0, 0, -1]}, **SHIN)
    between("half_mid", "fold_top", "half_top", .5); onfeet("half_mid", within={"shin": 6}, bone={"spine_01>neck_01": [0, -.4, 1]}, points={"fingertip_r": [-.14, .10, None], "fingertip_l": [.14, .10, None]})
    there("half_forward_bend", "fold_top", "half_top", t=(.6, 2.0, 4.0), mid="half_mid")
    # ---- mountain: standing; the shoulders draw back and down, the arms lengthen and the palms turn to the front
    pose("mountain_low", None, {**FLAT, **LEGS, "spine": {"flexion": 2}, "neck": {"flexion": 3}, "scapula": {"protraction": 10, "elevation": 5}, "upper_arm": {"flexion": 8, "abduction": 5}, "forearm": {"flexion": 14}, "radius": {"supination": -90}}, hold=FEET, reach=["thigh"])
    onfeet("mountain_low", faces={"palm_face": [1, 0, -.35], "palm_face_l": [-1, 0, -.35]}, bone={"upper_arm_r>hand_r": [-.14, -1, .16], "upper_arm_l>hand_l": [.14, -1, .16], "spine_01>neck_01": [0, 1, .05]})
    pose("mountain_top", None, {**FLAT, **LEGS, "spine": {"flexion": -1}, "neck": {"flexion": -1}, "scapula": {"protraction": -12, "elevation": -8}, "upper_arm": {"flexion": -4, "abduction": 9, "rotation": 30}, "forearm": {"flexion": 3}, "radius": {"supination": -20}}, hold=FEET, reach=["thigh"])
    onfeet("mountain_top", faces={"palm_face": [.1, 0, 1], "palm_face_l": [-.1, 0, 1]}, bone={"upper_arm_r>hand_r": [-.22, -1, -.02], "upper_arm_l>hand_l": [.22, -1, -.02], "spine_01>neck_01": [0, 1, 0]})
    there("mountain_pose", "mountain_low", "mountain_top", t=(.6, 1.9, 4.4))
    # ---- arms overhead: from mountain pose the arms sweep out to the sides and up, palms facing each other
    P["raise_low"] = {**P["mountain_top"]}; G["raise_low"] = G["mountain_top"]
    pose("raise_mid", None, {**FLAT, **LEGS, "upper_arm": {"flexion": 4, "abduction": 90, "rotation": 40}, "forearm": {"flexion": 4}, "radius": {"supination": -30}}, hold=FEET, reach=["thigh"])
    onfeet("raise_mid", faces={"palm_face": [0, 1, .3], "palm_face_l": [0, 1, .3]}, bone={"upper_arm_r>hand_r": [-1, .05, .08], "upper_arm_l>hand_l": [1, .05, .08], "spine_01>neck_01": [0, 1, 0]})
    pose("raise_top", None, {**FLAT, **LEGS, "neck": {"flexion": -4}, "upper_arm": {"flexion": 168, "abduction": 6}, "forearm": {"flexion": 4}, "radius": {"supination": -85}}, hold=FEET, reach=["thigh"])
    onfeet("raise_top", faces=IN, bone={"upper_arm_r>hand_r": [-.06, 1, .02], "upper_arm_l>hand_l": [.06, 1, .02], "spine_01>neck_01": [0, 1, 0]})
    there("arms_overhead", "raise_low", "raise_top", t=(.5, 2.4, 4.4), mid="raise_mid")
