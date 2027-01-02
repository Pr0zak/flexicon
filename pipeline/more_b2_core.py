"""Bodyweight core work lying on the back: dead bug, crunch, sit-up, reverse crunch, jackknife sit-up, glute bridge march."""
import math

def add(L):
    P, C, G = (L[k] for k in ("P", "C", "G"))
    pose, clip, between = (L[k] for k in ("pose", "clip", "between"))
    FLAT, FEET, ARMS, UP, fl, PALMS, NOD, S, LEGS3B, LOW = (L[k] for k in ("FLAT", "FEET", "ARMS", "UP", "fl", "PALMS", "NOD", "S", "LEGS3B", "LOW"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    curl = lambda *v: {f"spine_0{i + 1}": {"flexion": f} for i, f in enumerate(v)}  # bend of each part of the spine, from the pelvis up
    NAPE = {"nape": ["spine_05", [0, .08, -.09]]}; RUMP = {"rump": ["pelvis", [-.0593, -.0258, -.0587]]}

    # ---- dead bug: arms up and knees over the hips; one arm goes overhead while the other side's leg straightens
    def bug(n, arm=90, thigh=90, shin=90, foot=-5):  # the right arm and the left leg
        pose(n, None, S({**FLAT, "root": {"flexion": -90}, "neck": {"flexion": 4}, "upper_arm": {"flexion": 90, "abduction": 0}, "upper_arm_r": {"flexion": arm, "abduction": 2}, "forearm": {"flexion": 2}, "radius": {"supination": -90},
             "thigh": {"flexion": 90, "abduction": 0}, "shin": {"flexion": 90}, "foot": {"dorsiflexion": -5}, "thigh_l": {"flexion": thigh, "abduction": 0}, "shin_l": {"flexion": shin}, "foot_l": {"dorsiflexion": foot}}), hold={"back": fl})
    flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    bug("dead_bug_low"); bug("dead_bug_r_mid", 130, 52, 50, -12); bug("dead_bug_r", 173, 3, 3, -20)
    for n in ("dead_bug_r_mid", "dead_bug_r"): P[n.replace("_r", "_l")] = {**P[n], "angles": {flip(k): v for k, v in P[n]["angles"].items()}}
    def turns(n, low, up, leave="{}"): return [(up * i + t, p, *q) for i, x in enumerate("rl") for t, p, *q in ((0, low), (.3, leave.format(low, x=x)), (1.1, f"{n}_{x}_mid", 1), (1.9, f"{n}_{x}"), (2.2, f"{n}_{x}"), (3.0, f"{n}_{x}_mid", 1))] + [(2 * up, low)]
    clip("dead_bug", turns("dead_bug", "dead_bug_low", 3.8), 2.05, loop=True)

    # ---- crunch and sit-up: feet flat, fingertips beside the head, elbows out
    BENT = {"thigh": {"flexion": 45, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 88, "rotation": -20}, "foot": {"dorsiflexion": -42}}
    EARS = {**FLAT, "upper_arm": {"flexion": 91, "abduction": 50, "rotation": -30}, "forearm": {"flexion": 130}, "radius": {"supination": -60}, "hand": {"flexion": -12}}
    FOOT = ["heel_r", "heel_l", "ball_r", "ball_l", "knee_r", "knee_l"]; SOLES = {"sole_r": UP, "sole_l": UP}
    def curled(n, first, root, spine, nod, thigh=45, on={"body": fl}, **goal):
        pose(n, None, {**BENT, **EARS, "root": {"flexion": root}, **curl(*spine), **NOD(nod), "thigh": {**BENT["thigh"], "flexion": thigh}}, hold={**on, **FEET}, reach=["thigh"])
        rest = {"rump": [None, .001, None]} if "seat" not in on else {f"seat_{x}": [None, 0, None] for x in "rl"}
        a = math.radians(root + sum(spine)); ahead, up = (-math.sin(a), math.cos(a)), (math.cos(a), math.sin(a))  # the chest's front and the way to the head, as (y, z)
        elbow = [.65 * p + .15 * q for p, q in zip(ahead, up)]; h = math.radians(root + sum(spine) + 3 * nod); ear = [.06 * math.sin(h), -.06 * math.cos(h)]  # the fingertips just behind the ears
        G[n] = {"free": {**LEGS3B, **ARMS}, "spread": .05, "even": True, "spots": RUMP, "faces": {**SOLES, "palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, "soles": 15, "palms": 4, "within": {"hand": 20, "upper_arm": 50, "radius": 70},
                "meet": {"fingertip_r>head_side_r": [-.012, *ear], "fingertip_l>head_side_l": [.012, *ear]}, "bone": {"upper_arm_r>forearm_r": [-.85, *elbow], "upper_arm_l>forearm_l": [.85, *elbow]}, "bones": 20, **({"points": {**side("heel", .13, .002, 0), **side("ball", .15, 0, None), **rest}} if n == first else {"like": [first, FOOT], "points": rest}), **goal}
    curled("crunch_low", "crunch_low", -96, (5, 2, 0, 0, 0), 2, 48); G["crunch_low"]["points"] |= side("knee", .135, None, None)
    curled("crunch_off", "crunch_low", -97.4, (5, 3, 1, 6, 6), 5, 50); curled("crunch_mid", "crunch_low", -99.3, (7, 3, 2, 12, 12), 8, 52, LOW); curled("crunch_top", "crunch_low", -102, (9, 4, 3, 15, 15), 9, 54, LOW)
    clip("crunch", [(0, "crunch_low"), (.3, "crunch_low"), (.7, "crunch_off", 1), (1.1, "crunch_mid", 1), (1.5, "crunch_top"), (2.0, "crunch_top"), (2.5, "crunch_mid", 1), (3.0, "crunch_off", 1), (3.6, "crunch_low")], 1.75, loop=True, nopin=True)

    # the strongly rounded way up, which only the 3/4 sit-up uses (more_b7_core.py)
    curled("part_sit_up_low", "part_sit_up_low", -96, (5, 2, 0, 0, 0), 2, 48); G["part_sit_up_low"]["points"] |= side("knee", .135, None, None)
    ups = (("part_sit_up_off", -97, (5, 3, 1, 6, 6), 7, 50), ("part_sit_up_q1", -101, (9, 4, 3, 15, 15), 13, 54), ("part_sit_up_q2", -88, (17, 17, 17, 14, 14), 18, 60, LOW), ("part_sit_up_mid", -66, (17, 17, 17, 14, 14), 12, 70, LOW), ("part_sit_up_q3", -38, (12, 12, 12, 10, 9), 6, 95, LOW), ("part_sit_up_top", -22, (11, 11, 11, 8, 7), 3, 110, {"seat": fl}))
    for n, *v in ups: curled(n, "part_sit_up_low", *v)
    # the trunk rounds first, then comes up nearly straight; the elbows stay out to the sides, a little above the shoulders
    def wide(n, root, spine, nod, *v):
        curled(n, "sit_up_low", root, spine, nod, *v); a = math.radians(root + sum(spine)); G[n]["bone"] = {f"upper_arm_{x}>forearm_{x}": [m * .85, *(.25 * p + .68 * q for p, q in zip((-math.sin(a), math.cos(a)), (math.cos(a), math.sin(a))))] for x, m in (("r", -1), ("l", 1))}
    wide("sit_up_low", -96, (5, 2, 0, 0, 0), 2, 48); G["sit_up_low"]["points"] |= side("knee", .135, None, None)
    for n, *v in (("sit_up_off", -97, (4, 2, 1, 5, 5), 5, 50), ("sit_up_q1", -99, (7, 5, 4, 9, 9), 7, 54), ("sit_up_q2", -93, (11, 10, 9, 9, 9), 8, 60, LOW), ("sit_up_mid", -70, (11, 10, 9, 8, 8), 7, 70, LOW), ("sit_up_q3", -38, (7, 7, 6, 5, 5), 4, 95, LOW), ("sit_up_top", -22, (4, 4, 4, 3, 2), 3, 110, {"seat": fl})): wide(n, *v)
    clip("sit_up", [(0, "sit_up_low"), (.3, "sit_up_low"), (.6, "sit_up_off", 1), (.9, "sit_up_q1", 1), (1.2, "sit_up_q2", 1), (1.5, "sit_up_mid", 1), (1.9, "sit_up_q3", 1), (2.4, "sit_up_top"), (2.8, "sit_up_top"), (3.4, "sit_up_q3", 1), (3.9, "sit_up_mid", 1), (4.3, "sit_up_q2", 1), (4.7, "sit_up_q1", 1), (5.1, "sit_up_off", 1), (5.6, "sit_up_end")], 2.6, loop=True, nopin=True)
    P["sit_up_end"] = {**P["sit_up_low"], "hold": {"back": fl, **FEET}}; G["sit_up_end"] = {"same": "sit_up_low"}  # ends where it began

    # ---- reverse crunch: the pelvis rolls up off the floor, the knees come to the chest
    L["PLACES"]["b2core_nape"] = {"joint": "spine_05", "at": [0, .08, -.09], "facing": [0, 0, -1]}; STAY = {"back": fl, "b2core_nape": {"pin": True}}
    def roll(n, root, spine, thigh, shin):
        pose(n, None, {**FLAT, "root": {"flexion": root}, **curl(*spine), "neck": {"flexion": 4}, "upper_arm": {"flexion": -4, "abduction": 14}, "forearm": {"flexion": 4}, "radius": {"supination": -165}, "thigh": {"flexion": thigh, "abduction": 0}, "shin": {"flexion": shin}, "foot": {"dorsiflexion": -15}}, hold={"back": fl} if n.endswith("low") else STAY)
        G[n] = {"free": ARMS, "spread": .05, "palms": 25, "faces": PALMS, "spots": NAPE, "points": {**side("flat_palm", .27, .004, None), "nape": [0, -.025, 0]}, "within": {"forearm": 12}}
    roll("reverse_crunch_low", -90, (0, 0, 0, 0, 0), 90, 90); roll("reverse_crunch_mid", -110, (10, 6, 4, 0, 0), 101, 98); roll("reverse_crunch_top", -132, (18, 14, 10, 0, 0), 112, 105)
    P["reverse_crunch_rest"] = {**P["reverse_crunch_low"], "hold": STAY}; G["reverse_crunch_rest"] = {"same": "reverse_crunch_low"}
    clip("reverse_crunch", [(0, "reverse_crunch_low"), (.3, "reverse_crunch_rest"), (.9, "reverse_crunch_mid", 1), (1.5, "reverse_crunch_top"), (1.9, "reverse_crunch_top"), (2.8, "reverse_crunch_mid", 1), (3.7, "reverse_crunch_rest")], 1.7, loop=True)

    # ---- jackknife sit-up: from lying long to a V on the buttocks, hands to the feet
    def vee(n, root, spine, nod, thigh, arm, out=6):
        pose(n, None, {**FLAT, "root": {"flexion": root}, **curl(*spine), **NOD(nod), "upper_arm": {"flexion": arm, "abduction": out, "rotation": -10}, "forearm": {"flexion": 0}, "radius": {"supination": -90}, "thigh": {"flexion": thigh, "abduction": -3}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": -35}}, hold=LOW)
    vee("jackknife_sit_up_low", -90, (0, 0, 0, 0, 0), 1, 0, 174); vee("jackknife_sit_up_q1", -101, (9, 4, 3, 11, 11), 12, 18, 104); vee("jackknife_sit_up_mid", -84, (15, 14, 13, 12, 12), 15, 41, 78, -2)
    vee("jackknife_sit_up_top", -52, (10, 11, 11, 9, 9), 4, 92, 114, -10)
    n = "jackknife_sit_up_"; clip(n[:-1], [(0, n + "low"), (.3, n + "low"), (.8, n + "q1", 1), (1.3, n + "mid", 1), (1.8, n + "top"), (2.1, n + "top"), (2.8, n + "mid", 1), (3.35, n + "q1", 1), (4.1, n + "low")], 1.95, loop=True)

    # ---- glute bridge march: hips stay up, one knee at a time comes over the hips
    # the trunk, the arms and the standing leg are the same numbers in every key, so that nothing slides while a foot is in the air
    TRUNK = {**FLAT, "root": {"flexion": -115.45}, **curl(.5, .5, .5, .5, .5), **NOD(14.8), "scapula": {"elevation": -4.2, "protraction": 1.7}, "upper_arm": {"flexion": -31.93, "abduction": 4.38, "rotation": -47.77}, "forearm": {"flexion": -.23}, "radius": {"supination": -124.48}, "hand": {"flexion": -10.85, "deviation": -2.23}}
    PLANTED = {"thigh": {"flexion": -4.35, "abduction": 2.34, "rotation": 5.4}, "shin": {"flexion": 95.2, "rotation": -20}, "foot": {"dorsiflexion": -17.0, "inversion": -2.1}}
    def march(n, lift=None):
        pose(n, None, S({**TRUNK, **PLANTED, **({f"{k}_r": v for k, v in lift.items()} if lift else {})}), hold={"upper_back": fl, **({"heel_l": fl, "ball_l": fl} if lift else FEET)})
    march("glute_march_low"); march("glute_march_r_mid", {"thigh": {"flexion": 36, "abduction": 1}, "shin": {"flexion": 106}, "foot": {"dorsiflexion": -5}}); march("glute_march_r", {"thigh": {"flexion": 72, "abduction": 0}, "shin": {"flexion": 92}, "foot": {"dorsiflexion": 0}})
    for n in ("glute_march_r_mid", "glute_march_r"): P[n.replace("_r", "_l")] = {**P[n], "angles": {flip(k): v for k, v in P[n]["angles"].items()}, "hold": {flip(k): v for k, v in P[n]["hold"].items()}}
    for x in "rl": P[f"glute_march_{x}_leave"] = {**P["glute_march_low"], "hold": P[f"glute_march_{x}"]["hold"]}  # the same pose at the moment the foot is let go
    clip("glute_march", turns("glute_march", "glute_march_low", 3.8, "glute_march_{x}_leave"), 2.05, loop=True)
