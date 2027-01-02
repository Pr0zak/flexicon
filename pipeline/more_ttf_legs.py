"""Lunges, split squats and step-ups with a knee drive, with step length, depth, knee angles and sides as in TalktoFit (motions/sets/b_lunge.py, MIT).

The poses of more_b1_lunge, more_b5_stand, more_b14_bnd, more_b17_ket and more_b21_mix are taken as they are and only the places of
feet and hips change. This file is read after every file that starts from those poses, so the figures made from them stay as they were."""
from copy import deepcopy
from math import asin, acos, atan2, cos, degrees, hypot, pi, radians, sin

THIGH, SHIN = .422, .399

def leg(hip, ankle):
    """Angles of thigh and shin from straight down, forward positive, for a hip and an ankle at [height, depth]."""
    dy, dz = hip[0] - ankle[0], ankle[1] - hip[1]; d = min(hypot(dy, dz), THIGH + SHIN - .001)
    at_hip, at_knee = (acos(max(-1, min(1, v))) for v in ((THIGH ** 2 + d ** 2 - SHIN ** 2) / (2 * THIGH * d), (THIGH ** 2 + SHIN ** 2 - d ** 2) / (2 * THIGH * SHIN)))
    a = atan2(dz, dy) + at_hip; return degrees(a), degrees(a - (pi - at_knee))

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    ARMS, FLAT, UP, fl = (L[k] for k in ("ARMS", "FLAT", "UP", "fl"))
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; X = .05  # how far each knee is outside its hip, as a part of the thigh
    bare = lambda j: j[:-2] if j[-2:] in ("_r", "_l") else j
    flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}

    def down(k, hips, front, ball, tilt, tip, y=0, aside=.105, lift=None, wide=0):
        """Pose k with the right foot flat at depth `front` (`y` metres up), the left one on its ball at depth `ball`, its heel raised by `tilt` degrees, the hips at [height, depth]; `wide` metres more between the feet on each side."""
        if lift is None: lift = (.006 if tilt > 65 else .003 if tilt > 60 else 0) + (.0025 if wide and tilt > 60 else 0)  # the toes press in as the heel comes up
        p = P[k] = deepcopy(P[k]); g = G[k] = deepcopy(G[k]); t = radians(tilt)
        a, b = leg(hips, [.065 + y, front + .025]); c, d = leg(hips, [.015 + .051 * cos(t) + .101 * sin(t), ball - .01 - .101 * cos(t) + .051 * sin(t)])
        p["angles"] |= {"root": {"flexion": tip}, "thigh_r": {"flexion": a + tip, "abduction": 2, "rotation": 4}, "shin_r": {"flexion": a - b}, "foot_r": {"dorsiflexion": -b}, "thigh_l": {"flexion": c + tip, "abduction": 2, "rotation": 4}, "shin_l": {"flexion": c - d}, "foot_l": {"dorsiflexion": min(36, -d - tilt)}, "toes_l": {"extension": min(70, tilt)}}
        g["points"] = {"heel_r": [-.09 - wide, y + .002, front], "ball_r": [-.105 - wide, y, front + .137], "ball_l": [aside, lift, ball], "heel_l": [None, .137 * sin(t), None], "hipmid": [0, *hips]}
        if wide:  # both knees on the line between hip and foot; the shins turn a little for it in every position
            g["points"]["knee_l"] = [.055 + wide, None, None]; g["free"] = {**g["free"], "shin_r": ["flexion", "rotation"], "shin_l": ["flexion", "rotation"]}
            for x in "rl": p["angles"][f"shin_{x}"]["rotation"] = -18; p["angles"][f"thigh_{x}"]["rotation"] = 10
        g["spots"] = {**g["spots"], **HIPMID}; g["com"] = [0, None]; g["within"] = {**g["within"], "foot": 36, "shin": 30, "thigh": 30, "root": 4}; g |= {"limits": 1, "margin": 3}
        g["bone"] = {**g["bone"], "spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], "thigh_r>shin_r": [-X - wide * .7, -cos(radians(a)), sin(radians(a))], "thigh_l>shin_l": [X + wide / 2, -cos(radians(c)), sin(radians(c))]}
    def move(k, com=None, hips=None, **points):
        g = G[k] = deepcopy(G[k]); g["points"] |= points
        if com: g["com"] = com
        if hips: g["points"]["hipmid"] = hips; g["spots"] = {**g["spots"], **HIPMID}
    def turns(n, mid):
        """The same once more with left and right changed over."""
        C[n] = {**C[n], "keys": list(C[n]["keys"])}; keys = C[n]["keys"]; T = keys[-1][0]
        for k in {k[1] for k in keys}: P[k + "2"] = {**P[k], "hold": {flip(a): v for a, v in P[k]["hold"].items()}}; G[k + "2"] = {"mirror": k}
        C[n]["keys"] = keys + [(round(t + T, 2), k + "2", *w) for t, k, *w in keys[1:]]; M[n] = {**M[n], "mid": mid}

    # ---- front squats: a dumbbell on each shoulder, the handles from front to back, the palms facing each other, the hands just above the shoulders; the arms keep their angles to the trunk
    def shelf(k, lean):
        q, w = cos(radians(lean)), sin(radians(lean)); tip = lambda v: [v[0], v[1] * q - v[2] * w, v[1] * w + v[2] * q]; p = P[k] = deepcopy(P[k]); g = G[k] = deepcopy(G[k])
        p["angles"] |= arm(51, 5, 7, 132, -66, -17, -11); hub, along = (0, .117, .088), (0, .21, .978); end = [a - .1075 * b for a, b in zip(hub, along)]
        g["spots"] = {**g["spots"], "grip_r": ["hand_r", [-.0247, -.0639, .0456]], "grip_l": ["hand_l", [.0247, -.0639, .0456]]}; g["meet"] = {f"{a}_{x}>sh_{x}": [m * tip(v)[0], *tip(v)[1:]] for x, m in (("r", -1), ("l", 1)) for a, v in (("grip", hub), ("end", end))}
        g["bone"] = {**{j: v for j, v in g["bone"].items() if "arm" not in j}, **both("upper_arm", "forearm", tip([.27, -.66, .71]))}; g["palms"] = 5; g["within"] = {**g["within"], "upper_arm": 25, "forearm": 12, "hand": 30, "radius": 40}
    for n, leans in (("dumbbell_front_squat", (2, 11, 18, 24)), ("heel_elevated_front_squat", (2, 11, 12, 16))):
        for k, lean in zip(("stand", "50", "85", "low"), leans): shelf(f"{n}_{k}", lean)

    # ---- squats: the head stays nearly in line with the trunk
    for i, tips in (("goblet", dict(stand=3, bottom=25, **{"50": 14, "85": 18})), ("dumbbell_front_squat", dict(stand=2, low=24, **{"50": 11, "85": 18})), ("dumbbell_overhead_squat", dict(stand=1, low=24, **{"50": 11, "85": 18})), ("barbell_squat", dict(stand=4, low=41, **{"50": 24, "85": 34})), ("pause_squat", dict(stand=4, low=41, **{"50": 24, "85": 34}))):
        for k, tip in tips.items(): p = P[f"{i}_{k}"] = deepcopy(P[f"{i}_{k}"]); p["angles"] = {**{j: v for j, v in p["angles"].items() if j not in ("neck", "neck_01", "neck_02", "head")}, "neck": {"flexion": round(-tip / 6, 1)}}

    # ---- backward: the rear foot lands about 53 cm behind, so that the rear knee comes down under the hips and both knees close past a right angle.
    # The hips go over the standing foot before the other one leaves the floor and come back to the middle after it has landed; each knee stays near the line from its hip to its foot, as seen from the front.
    BZ = -.53; GO = {"reach": (-.104, .80, -.01, 50), "near": (-.113, .728, .008, 58), "land": (-.110, .724, .004, 58), "push": (-.110, .724, .004, 58), "q0": (-.065, .712, -.05, 56), "q1": (-.028, .69, -.12, 54), "half": (-.012, .625, -.19, 55), "q3": (-.006, .555, -.235, 58), "low": (-.005, .509, -.258, 60)}
    OUT = [(0, "stand"), (.25, "go"), (.45, "sway", 1), (.64, "shift"), (.84, "peel", 1), (1.08, "pass", 1), (1.32, "reach", 1), (1.56, "near", 1), (1.70, "land"), (1.86, "q0", 1), (2.02, "q1", 1), (2.24, "half", 1), (2.46, "q3", 1), (2.74, "low")]; END, REST = 2.74, .36
    for n in ("reverse_lunge", "goblet_reverse_lunge"):
        new = {}
        for k in dict.fromkeys([k for _, k, *_ in OUT] + ["push"]):
            o = {"q0": "q1", "sway": "shift"}.get(k, k); p, g = deepcopy(P[f"{n}_{o}"]), deepcopy(G[f"{n}_{o}"]); q = g["points"]
            g["spots"] |= {"front_over": ["foot_r", [0, .40, 0]], "front_heel": ["foot_r", [.0056, -.0592, -.0243]], "front_ball": ["toes_r", [0, -.014, 0]]}; q |= {"ball_r": [-.120, 0, .137], "front_heel": [-.09, .002, 0], "front_ball": [-.120, 0, .137]}  # counted twice: the foot that stays
            if k in GO or k in ("pass", "peel"): q["front_over"] = [-.0893, .4618, .0130]  # it does not tip
            if k == "sway": g["com"] = [-.045, .07]
            if k == "peel": q["ball_l"][0] = .118; q["knee_l"] = [.016, None, None]; g |= {"limits": 1, "margin": 5, "weigh": 4}
            if k in ("stand", "go", "sway", "shift"): q |= {"ball_l": [.120, 0, .137], "rear_heel": [.09, .002, 0], "rear_ball": [.120, 0, .137]}; g["spots"] |= {"rear_heel": ["foot_l", [-.0056, -.0592, -.0243]], "rear_ball": ["toes_l", [0, -.014, 0]]}
            if k in GO:
                x, hy, hz, tilt = GO[k]; t = radians(tilt); up, bz = {"reach": (.09, -.34), "near": (.024, BZ + .014)}.get(k, (.003, BZ)); tip = {"reach": 6, "near": 8, "land": 8, "push": 8}.get(k, 4)
                a, b = leg([hy, hz], [.065, .025]); c, d = leg([hy, hz], [up + .015 + .051 * cos(t) + .101 * sin(t), bz - .01 - .101 * cos(t) + .051 * sin(t)])
                p["angles"] = {**{j: v for j, v in p["angles"].items() if bare(j) not in ("thigh", "shin", "foot", "root")}, "root": {"flexion": tip}, "thigh_r": {"flexion": a + tip, "abduction": 2, "rotation": 4}, "shin_r": {"flexion": a - b}, "foot_r": {"dorsiflexion": -b}, "thigh_l": {"flexion": c + tip, "abduction": 2, "rotation": 4}, "shin_l": {"flexion": c - d}, "foot_l": {"dorsiflexion": min(36, -d - tilt)}, "toes_l": {"extension": min(70, tilt)}}
                for w in ("knee_r", "knee_l", *(["heel_l"] if k == "low" else [])): q.pop(w, None)
                q |= {"ball_l": [.105, up, bz], **({} if k == "low" else {"heel_l": [None, up + .137 * sin(t), None]}), "hipmid": [x, hy, hz]}; g["spots"] |= HIPMID; g["com"] = [x * .9, None]
                g["bone"] = {**g["bone"], "spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))]}; g["within"] |= {"foot": 36, "shin": 30, "thigh": 30, "root": 4}; g |= {"limits": 3 if k == "near" else 1, "margin": 6 if k == "near" else 5 if k in ("land", "push") else 3}
                if k in ("reach", "near", "land", "push", "q0"): q |= {"knee_r": [-.107, None, None], "knee_l": [.057 if k == "near" else .05, None, None]}
                else: g["free"]["root"] = ["flexion"]; q |= {"knee_r": [-.065, None, None], "knee_l": [.075 if k == "low" else .068, None, None]}  # no leaning to the side
            new[f"{n}_{k}"] = p, g
        for k, (p, g) in new.items(): P[k], G[k] = p, g
        C[n] = {**C[n], "keys": [(t, f"{n}_{k}", *w) for t, k, *w in OUT] + [(round(2 * END + REST - t, 4), f"{n}_" + {"stand": "go", "land": "push"}.get(k, k), *w) for t, k, *w in OUT[::-1]]}; M[n] = {**M[n], "mid": END + REST / 2}

    # ---- forward: the right foot lands about 64 cm ahead
    for n in ("forward_lunge", "dumbbell_goblet_forward_lunge"):
        FAR = .64 if n[0] == "f" else .63
        for k, hips, tilt, tip in (("land", [.80, .36], 48, 3), ("push", [.80, .36], 48, 3), ("q1", [.735, .375], 51, 3), ("half", [.655, .385], 54, 4), ("q3", [.575, .39], 57, 4), ("low", [.508, .39], 60, 4)): down(f"{n}_{k}", hips, FAR, .137, tilt, tip)
        if n[0] == "d": move(n + "_peel", heel_r=[-.09, .134, .0145], ball_r=[-.105, .092, .1475])  # the foot comes back to the floor from straight above
        move(n + "_reach", com=[.04, .20], heel_r=[-.09, .09, .46]); move(n + "_over", com=[0, .31], hips=[0, .815, .31], heel_r=[-.09, .045, FAR - .01], ball_r=[-.105, .08, None])

    # ---- during the step each leg stays in its own track: the hips hardly go to the side, and every knee is on the line from its hip to its foot as seen from the front.
    # With the weight brought fully over the standing foot the hips went 10 cm to the side, so that the knees came together and the moving lower leg pointed outwards.
    def tracks(k, shift, foot=None):
        """Pose k with the middle of the hips `shift` metres to the left (- right); `foot` is the moving side, whose heel is kept in its track where the pose names only the ball."""
        g = G[k] = deepcopy(G[k]); q = g["points"]; old = q.get("hipmid", [0, None, None]); q["hipmid"] = [shift, *old[1:]]; g["spots"] = {**HIPMID, **g["spots"]} if "hipmid" in g["points"] and old[1] else {**g["spots"], **HIPMID}; g["com"] = [None, g["com"][1]]
        for x, m in (("r", -1), ("l", 1)):
            ball = q[f"ball_{x}"][0] if f"ball_{x}" in q else m * .105; heel = q.get(f"heel_{x}", [None])[0]; heel = ball - m * .015 if heel is None else heel
            if x != foot and (k.endswith(("_reach", "_over")) or k == "dlunge_lift"): q[f"knee_{x}"] = [round((shift + m * .087 + heel) / 2 - m * (.018 if k[-5:] == "_lift" else .006), 4), None, None]; g["free"] = {**{j: v for j, v in g["free"].items() if k[-5:] != "_lift" or j[:4] != "toes"}, f"shin_{x}": ["flexion", "rotation"]}  # the leg on the floor, which bends here
            if x != foot or k.endswith("_shift"): continue
            q[f"heel_{x}"] = [heel, *q.get(f"heel_{x}", [None] * 3)[1:]]; q[f"knee_{x}"] = [round((shift + m * .087 + heel) / 2 - m * (.022 if k.endswith(("_peel", "_near", "_over")) else .012), 4), None, None]; g["free"] = {**g["free"], f"shin_{x}": ["flexion", "rotation"]}
            if k.endswith("_peel"): rise = asin((q[f"heel_{x}"][1] - q[f"ball_{x}"][1]) / .1378); g["faces"] = {**g["faces"], f"sole_{x}": [0, cos(rise), sin(rise) - .0145]}; q[f"ball_{x}"][0] += m * .008  # not tilted to the side, so that it comes straight down
            elif k.endswith(("_pass", "_reach", "_lift")): q[f"ball_{x}"] = [ball + m * (.03 if k.endswith("_pass") else .012), *q.get(f"ball_{x}", [None] * 3)[1:]]
        g |= {"soles": 400, "limits": 1.5, "margin": 5}  # the sole of the standing foot level: 2 degrees would move the hips 3 cm
    for n in ("forward_lunge", "dumbbell_goblet_forward_lunge"):
        for k, d in (("shift", .015), ("peel", .02), ("lift", .02), ("reach", .015), ("over", .01)): tracks(f"{n}_{k}", d, "r")
    for k, d in (("shift", .015), ("peel", .02), ("lift", .02), ("reach", .015), ("over", .01)): tracks(f"dlunge_{k}", d, "r")
    for k in ("q1", "half", "q3", "low"): G[f"dlunge_{k}"] = deepcopy(G[f"dlunge_{k}"]); G[f"dlunge_{k}"]["points"]["knee_r"][0] = -.086
    # ---- one upright dumbbell against the chest: the upper arms at the ribs, the palms on the lower edge of the top plate and the fingers round it
    FINGERS = {"index": (56, 29, 16), "middle": (34, 26, 11), "ring": (22, 24, 9), "little": (24, 25, 11)}
    CLASP = {**{f"{f}_0{i + 1}": {"flexion": v} for f, a in FINGERS.items() for i, v in enumerate(a)}, "thumb_01": {"flexion": 11, "abduction": 12, "rotation": -9}, "thumb_02": {"flexion": 12}, "thumb_03": {"flexion": 21},
             **arm(12, 4, -40, 112, -50, -8, -52)}
    def clasp(k, lean=0, far=.245, high=-.027):
        """The hands in pose k, whose trunk leans `lean` degrees; `far` in front of the upper back joint and `high` above it are the palms."""
        t = radians(lean); p = P[k] = deepcopy(P[k]); g = G[k] = deepcopy(G[k]); p["angles"] = {**{j: v for j, v in p["angles"].items() if bare(j) not in CLASP}, **CLASP}
        if "same" in g or "mirror" in g: return
        g["spots"] = {**g.get("spots", {}), "chest_r": ["spine_05", [-.063, high, far]], "chest_l": ["spine_05", [.063, high, far]]}; g["faces"] = {**g["faces"], "palm_face": [.92, .40, 0], "palm_face_l": [-.92, .40, 0]}
        g["bone"] = {**{j: v for j, v in g["bone"].items() if "arm" not in j}, **both("upper_arm", "forearm", [.27, -cos(t), -sin(t) + .08]), **both("hand", "middle_01", [.20, .38, .90])}
        g["within"] = {**g["within"], "upper_arm": 40, "forearm": 40, "hand": 60, "radius": 60}; g |= {"limits": 1, "margin": 2}
    for k, lean, far in (("stand", 1, .243), ("50", 14, .250), ("85", 20, .257), ("bottom", 25, .260)): clasp("goblet_" + k, lean, far)  # leaning forward, the trunk meets the edge of the upright plate
    for n in ("goblet_reverse_lunge", "dumbbell_goblet_forward_lunge"):
        for k in {k[1] for k in C[n]["keys"]}:
            kept = {q: G[k][q] for q in ("limits", "margin") if G[k].get("margin", 0) > 2}; clasp(k, 3); G[k] |= kept

    for n in ("forward_lunge", "dumbbell_goblet_forward_lunge", "goblet_reverse_lunge"): turns(n, M[n]["mid"])

    # ---- split squats: the feet stay; the knees are still bent at the top
    REAR = -.53
    for n in ("goblet_split_squat", "barbell_split_squat", "split_squat_isometric_hold", "front_foot_elevated_split_squat"):
        y = .12 if n[:5] == "front" else 0; rise = .04 if y else 0
        for k, h, z, tilt in (("top", .80, -.265, 50), ("go", .80, -.265, 50), ("q1", .74, -.26, 52), ("half", .655, -.255, 55), ("q3", .575, -.25 if y else -.248, 61), ("low", .508, -.25 if y else -.246, 66)): down(f"{n}_{k}", [h + rise * (h - .508) / .292 + (.016 if n[:3] in ("bar", "spl") and h < .6 else 0), z], 0, REAR - (0 if y else .012), tilt, 3, y, .13 if y else .155, wide=0 if y else .045)
    for k in {k[1] for k in C["goblet_split_squat"]["keys"]}: clasp(k, 3)
    for n in ("barbell_split_squat", "split_squat_isometric_hold"):  # a little more weight to the side of the rear foot
        for k in ("top", "go", "q1"): G[f"{n}_{k}"]["points"]["hipmid"][0] = .018
    for k in ("top", "go"): G[f"front_foot_elevated_split_squat_{k}"]["points"]["ball_r"][0] = -.094  # turned out as little as in the other positions, so that the foot does not turn on the platform
    n = "front_foot_elevated_split_squat"; P[n + "_q2"] = P[n + "_half"]; G[n + "_q2"] = G[n + "_half"]; down(n + "_q2", [.72, -.258], 0, REAR, 53, 3, .12, .13)  # one more position on the way, so that the foot on the platform stays still
    C[n] = {**C[n], "keys": sorted([*C[n]["keys"], (1.0, n + "_q2", 1), (3.5, n + "_q2", 1)], key=lambda k: k[0])}
    SETUPS["b17ket_low_step"] = {"props": [{"id": "step", "kind": "box", "at": [-.105, .06, .433], "size": [.20, .12, .34], "finish": "wood", "edge": .005}]}

    # ---- the hold has the hands on the hips
    CREST = {"crest_r": ["pelvis", [-.141, .075, .03]], "crest_l": ["pelvis", [.141, .075, .03]]}
    for k in ("top", "go", "q1", "half", "q3", "low"):
        p, g = P[f"split_squat_isometric_hold_{k}"], G[f"split_squat_isometric_hold_{k}"]; p["angles"] |= {**FLAT, **arm(-20, 42, -20, 85, -90, 0, -40)}
        g["bone"] = {**{j: v for j, v in g["bone"].items() if "arm" not in j}, **both("upper_arm", "forearm", [.72, -.62, -.30])}; g["faces"] |= {"palm_face": [1, -.2, 0], "palm_face_l": [-1, -.2, 0]}
        g["within"] |= {"forearm": 30, "hand": 30, "upper_arm": 30}; g["spots"] |= CREST; g["meet"] = {"flat_palm_r>crest_r": [0, 0, 0], "flat_palm_l>crest_l": [0, 0, 0]}

    # ---- step-ups with a knee drive: both feet start on the floor; the right foot goes up over the edge on to the box, and after the step down it comes back beside the left one
    PIN = {"pin": True}; W, B, T, O, Z = .09, .105, .43, .063, .423; n = "barbell_step_up_knee_drive"; m = "step_up_knee_raise"
    own = lambda d: {k: v for k, v in d.items() if k == n or k.startswith(n + "_")}; before = [(d, own(d)) for d in (P, G, C, M)]  # the version with the bar is the pattern here and stays as it was
    LEGS = {f"{j}_{x}": v for x in "rl" for j, v in (("thigh", ["flexion", "abduction", "rotation"]), ("shin", ["flexion", "rotation"]), ("foot", ["dorsiflexion", "inversion"]))}
    RACK = {j: v for j, v in P[n + "_low"]["angles"].items() if bare(j) in (*ARMS, "scapula")}; left = {"heel_l": [W, .002, O], "ball_l": [B, 0, O + .137]}
    STAND = {"heel_l": PIN, "ball_l": PIN, "b3l_over_l": PIN}; FLOOR = {"heel": fl, "ball": fl}
    for k, tip, right, hips, com, points, faces in (
        ("stand", 1, (4, 4, 1, 0), None, [0, O + .07], {"heel_r": [-W, .002, O], "ball_r": [-B, 0, O + .137]}, ("sole_r", "sole_l")),
        ("shift", 1, (4, 4, 1, 0), None, [.09, O + .07], {"heel_r": [-W, .002, O], "ball_r": [-B, 0, O + .137]}, ("sole_r", "sole_l")),
        ("peel", 3, (34, 52, 0, 0), None, [.095, O + .07], {"heel_r": [-W - .012, .13, O + .01], "ball_r": [-B - .012, .10, None]}, ("sole_l",)),
        ("lift", 5, (92, 126, 8, 0), None, [.095, O + .07], {"heel_r": [-W, .49, O + .02], "ball_r": [-.11, .50, None]}, ("sole_l",)),
        ("over", 8, (106, 110, 6, 0), None, [.09, O + .075], {"heel_r": [-W, .50, .30], "ball_r": [-.118, .50, None]}, ("sole_l",))):
        a, b, c, t = right; old = [q for q in P[n + "_low"]["angles"] if bare(q) in ("thigh", "shin", "foot", "toes")]
        P[f"{n}_{k}"] = {"base": "bar_grip", "angles": {**RACK, "root": {"flexion": tip}, "neck": {"flexion": -tip / 3}, "thigh_r": {"flexion": a, "abduction": 1, "rotation": 4}, "shin_r": {"flexion": b}, "foot_r": {"dorsiflexion": c}, "thigh_l": {"flexion": 3 + tip, "abduction": 1, "rotation": 4}, "shin_l": {"flexion": 4}, "foot_l": {"dorsiflexion": 1}}, "hold": FLOOR if k == "stand" else {**STAND, "heel_r": PIN, "ball_r": PIN} if k == "go" else STAND, "reach": []}
        G[f"{n}_{k}"] = {"free": {**LEGS, "root": ["flexion", "side_bend"]}, "within": {"root": 5, "foot": 30, "shin_r": 30, "shin_l": 5, "thigh": 30}, "spread": .03, "bones": 50, "soles": 200, "limits": .5, "margin": 4, "points": {**left, **points}, "faces": {q: [0, 1, -.0145] for q in faces}, "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))]}, "com": com, "weigh": 2}
    PLACES["ttf_edge_l"] = {"joint": "foot_l", "at": [0, .333, .27]}; P[n + "_stand"]["hold"] = {**FLOOR, "ttf_edge_l": {"prop": "pad", "face": "back"}}  # how far from the box the figure stands: this place over the left foot lies in the plane of its near side
    for k, dx, dz in (("lean", .008, .006), ("press", -.0035, -.003), ("tip", -.001, -.0025), ("off", -.0065, -.005), ("free", -.0075, -.0055)):  # the left foot comes down where it left: the right one turns a little under the body, which these amounts make up for
        g = G[f"{n}_{k}"] = deepcopy(G[f"{n}_{k}"])
        for q in ("ball_l", "heel_l"):
            x, y, z = g["points"][q]; g["points"][q] = [round(x + dx, 4), y, z if z is None else round(z + dz, 4)]
    for k, x in (("low", .094), ("bow", .096), ("heel", .096), ("lean", .10), ("press", .104), ("tip", .107), ("off", .11), ("free", .11), ("rise", .12), ("high", .13), ("near", 0), ("drive", 0)):  # the foot is turned out a little and the knee stays over it
        g = G[f"{n}_{k}"] = deepcopy(G[f"{n}_{k}"]); g["points"]["ball_r"][0] = -.128
        if x: g["points"]["knee_r"] = [-x, None, None]
    G[n + "_off"]["com"][0] = -.063; G[n + "_free"]["com"][0] = -.072
    g = G[n + "_low"] = deepcopy(G[n + "_low"]); g["points"]["hipmid"][0] = .085  # the weight is over the left foot while the right one comes down and goes up
    P[n + "_stand"]["setup"] = C[n]["setup"]; P[n + "_go"] = {**{q: v for q, v in P[n + "_stand"].items() if q != "setup"}, "hold": STAND}; G[n + "_go"] = {"same": n + "_stand"}
    P[n + "_leave"] = {**{q: v for q, v in P[n + "_low"].items() if q != "setup"}, "hold": STAND}; G[n + "_leave"] = {"same": n + "_low"}  # the foot is let go while it still stands on the box
    P[n + "_touch"] = {**P[n + "_low"], "hold": {**{q: v for q, v in P[n + "_low"]["hold"].items() if q in ("b3l_heel_r", "b3l_ball_r")}, **STAND}}; G[n + "_touch"] = {"same": n + "_low"}
    first = [(0, "stand"), (.3, "go"), (.75, "shift"), (1.0, "peel", 1), (1.35, "lift", 1), (1.65, "over", 1), (1.9, "touch"), (2.0, "low")]
    then = [(2.25, "bow", 1), (2.5, "lean", 1), (2.63, "press", 1), (2.77, "tip", 1), (3.0, "off"), (3.04, "free"), (3.45, "rise", 1), (3.8, "high", 1), (4.2, "near", 1), (4.7, "drive")]
    out = first + then; end, rest = 4.7, .6
    keys = out + [(round(2 * end + rest - t, 2), {"off": "set", "bow": "heel", "touch": "leave", "stand": "go"}.get(k, k), *w) for t, k, *w in out[::-1]][:-1]
    C[n] = {**C[n], "keys": [(t, f"{n}_{k}", *w) for t, k, *w in keys]}; M[n] = {**M[n], "mid": end + rest / 2}

    # the same legs with empty hands hanging at the sides
    for k in {k for _, k, *_ in keys}:
        p, g = deepcopy(P[f"{n}_{k}"]), deepcopy(G[f"{n}_{k}"]); tip = p["angles"].get("root", {}).get("flexion", 0)
        p["angles"] = {**{j: v for j, v in p["angles"].items() if bare(j) not in (*ARMS, "scapula") and bare(j)[:-3] not in ("index", "middle", "ring", "little", "thumb")}, **FLAT, **arm(tip + 3, 8, 0, 8, -85)}; p.pop("base", None)
        if "same" in g: g["same"] = m + g["same"][len(n):]
        else: g["free"] |= ARMS; g["bone"] |= both("upper_arm", "hand", [.20, -1, .05]); g["faces"] |= {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}; g["palms"] = 15; g["within"] |= {"forearm": 6}
        P[f"{m}_{k}"], G[f"{m}_{k}"] = p, g
    # here too each leg goes up and down in its own track: while the right foot goes up the hips move only 3 cm to the side, so that the knee is above the foot and on the line from hip to foot; they go over the right foot as the body rises
    for k, d in (("shift", .02), ("peel", .03), ("lift", .03), ("over", .03), ("low", .03), ("bow", .025), ("heel", .025), ("lean", .015)):
        g = G[f"{m}_{k}"]; q = g["points"]; q["hipmid"] = [d, *q.get("hipmid", [0, None, None])[1:]]; g["spots"] = {**g.get("spots", {}), **HIPMID}
        if "com" in g: g["com"] = [None, g["com"][1]]
        if k != "shift": q["knee_r"] = [round((d - .087 - .09) / 2 + (.012 if k in ("peel", "lift") else .006 if k == "over" else -.002), 4), None, None]
        if k in ("peel", "lift", "over"): g |= {"limits": 1.5, "margin": 5}
    q = G[f"{m}_peel"]["points"]; q["heel_r"] = [-.092, .13, O + .006]; q["ball_r"] = [-.108, .10, None]; t = asin(.03 / .1378); G[f"{m}_peel"]["faces"]["sole_r"] = [0, cos(t), sin(t) - .0145]  # straight up, not tilted to the side
    for k, dx, dz in (("press", .010, .007), ("tip", .010, .008), ("off", .010, .009), ("free", .0115, .009)):
        for q in ("ball_l", "heel_l"):
            x, y, z = G[f"{m}_{k}"]["points"][q]; G[f"{m}_{k}"]["points"][q] = [round(x + dx, 4), y, z if z is None else round(z + dz, 4)]
    G[f"{m}_free"]["com"] = [-.062, *G[f"{m}_free"]["com"][1:]]
    G[f"{m}_high"]["points"] |= {"ball_l": [.07, *G[f"{m}_high"]["points"]["ball_l"][1:]], "heel_l": [.055, None, None], "knee_l": [.022, None, None]}
    C[m] = {**C[n], "keys": [(t, f"{m}_{k}", *w) for t, k, *w in keys]}; M[m] = {"mid": end + rest / 2}
    for d, old in before:
        for k in own(d): del d[k]
        d.update(old)
