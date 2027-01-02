"""Barbell: deadlift and Romanian deadlift from a low platform, box squat, step-up with knee drive, behind-the-neck press, decline bench press, wrist curl, JM press and rear delt row; L-sit pull-up and the support hold on parallel bars."""
from math import cos, radians, sin
import more_b3_lift, more_b9_arms

def add(L):
    for m in (more_b3_lift, more_b9_arms): m.add(L)  # two figures here start from poses in these files, which are read later; written twice, they come out the same
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, back, NOD = (L[k] for k in ("pose", "clip", "back", "NOD"))
    FEET, LEGS, ARMS, LEGS3B, UP, LIE, fl = (L[k] for k in ("FEET", "LEGS", "ARMS", "LEGS3B", "UP", "LIE", "fl")); PIN = {"pin": True}
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    box = lambda i, at, size, edge=.005, finish="steel": {"id": i, "kind": "box", "at": at, "size": size, "finish": finish, "edge": edge}
    def run(n, keys, mid, bells=("bar",), setup=None, **kw): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True, **({"setup": setup} if setup else {})); M[n].update(kw)

    def key(n, draft, *parts, hold=FEET, setup=None, **more):
        """A pose and its goals; each of `parts` is a piece of the goals (arms, legs), put together here."""
        pose(n, "bar_grip", draft, hold=hold, reach=["thigh"] if {"heel", "ball"} <= hold.keys() else [], **({"setup": setup} if setup else {}))
        g = {"spread": .03, "limits": 1, "margin": 4, "even": True}
        for p in (*parts, more):
            for k, v in p.items(): g[k] = {**g[k], **v} if isinstance(v, dict) and k in g else v
        G[n] = g
    def toward(ua=None, fa=None, palm=None):  # where upper arm, forearm and palm point
        return {"free": dict(ARMS), "bone": {**(both("upper_arm", "forearm", ua) if ua else {}), **(both("forearm", "hand", fa) if fa else {})}, "faces": {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": list(palm)} if palm else {}}
    def onbar(half, on=None, at=(None, None)):  # both hands overhand on one bar; on = [joint, place in its frame] of the bar's middle
        g = {"free": dict(ARMS), "spots": dict(HUBS), "meet": both("bar", "hub", [.2, 0, 0])}
        if on: g["spots"]["rest"] = list(on); g["meet"] |= {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}
        else: g["points"] = side("hub", half, *at)
        return g
    def feet(half, out, tip, com, thigh=None, knee=None, hips=None, y=0):  # both feet flat `y` metres up, turned out, the trunk tipped forward
        o = radians(out)
        return {"free": {**LEGS3B, "root": ["flexion"]}, "soles": 40, "weigh": 2, "bones": 60, "com": [None, com], "spots": dict(HIPMID), "faces": dict(SOLES), "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **(both("thigh", "shin", thigh) if thigh else {})},
                "points": {**side("heel", half, y, 0), **side("ball", half + .137 * sin(o), y, .137 * cos(o)), **(side("knee", knee[0], None, knee[1]) if knee else {}), **({"hipmid": [0, hips, None]} if hips else {})}}
    def stand(tip, th, sh, ft, ab, rot, twist=-10): return {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": twist if sh > 20 else 0}, "foot": {"dorsiflexion": ft}}
    RACK = {**arm(-13.4, 20.6, 89.1, 109.8, -96.9, 8.1, -102), "scapula": {"protraction": -8}}  # the bar on the top of the back, held wider than the shoulders

    # ---- deadlift with the feet on a platform of 5 cm: the bar starts that much lower against the shins
    Y = .05; on = {"prop": "platform"}; STAY = {f"b3l_{q}_{x}": on for q in ("heel", "ball") for x in "rl"}; ONPLAT = {"heel": on, "ball": on, **STAY}; KEPT = {"heel": PIN, "ball": PIN}  # the platform stands under the first pose; from then on the feet are pinned where they are
    plat = lambda z: {"props": [box("platform", [0, Y / 2, z], [.62, Y, .40], .008, "wood")]}
    n = "deficit_deadlift"; W = .275; SETUPS["b17bar_plat"] = plat(1.10)
    for k, tip, leg, at, knee, hips, pro, lift in (("low", 61, (128, 78, 14, 6, 10), (.218, .140), (.132, .205), .545 + Y, 10, None), ("q1", 59, (108, 58, 10, 6, 10), (.33, .165), (.128, .188), None, 8, None), ("knee", 51, (82, 32, 4, 5, 9), (.54, .174), None, None, 6, None),
                                                   ("q3", 28, (44, 17, 3, 5, 8), (None, .096), None, None, 3, 18), ("q4", 13, (19, 8, 2, 5, 7), (None, .122), None, None, 1, 10), ("top", 0, (3, 3, 1, 5, 6), (None, .168), None, None, 0, 12)):
        key(f"{n}_{k}", {**stand(tip, *leg), "neck": {"flexion": -tip / 5}, "scapula": {"protraction": pro}, **arm(tip * .95 + 8 if lift is None else lift, 4, 0, 4, -150)}, onbar(W, at=at), toward(palm=[0, 0, -1]), feet(.12, 12, tip, .085, knee=knee, hips=hips, y=Y), hold=ONPLAT if k == "low" else KEPT, palms=8, within={"root": 6, "forearm": 3, "shin": 25}, setup="b17bar_plat" if k == "low" else None)
    run(n, [(0, "low"), (.5, "low"), (.9, "q1", 1), (1.25, "knee", 1), (1.65, "q3", 1), (1.95, "q4", 1), (2.35, "top"), (3.0, "top"), (3.45, "q4", 1), (3.8, "q3", 1), (4.25, "knee", 1), (4.65, "q1", 1), (5.1, "low")], 2.7, setup="b17bar_plat")

    # ---- Romanian deadlift on the same platform: the bar goes lower than it could on the floor, to just above the floor
    n = "deficit_barbell_romanian_deadlift"; W = .255; SETUPS["b17bar_plat0"] = plat(.074)
    for k, tip, leg, at, knee, com, pro, lift in (("top", 1, (12, 15, 5, 4, 5), (None, .158), None, .085, 0, 9), ("q1", 27, (40, 16, 3, 4, 5), (None, .083), None, .075, 3, 16), ("half", 50, (66, 17, 1, 4, 5), (None, .080), (None, .085), .065, 4, 36),
                                                  ("q3", 70, (90, 21, 0, 4, 5), (None, .092), (None, .088), .06, 6, 58), ("low", 84, (113, 36, 6, 4, 5), (.212 + Y, .112), (None, .115), .08, 20, 86)):
        key(f"{n}_{k}", {**stand(tip, *leg), "neck": {"flexion": -tip / 5}, "scapula": {"protraction": pro}, **arm(lift, 4, 0, 4, -150)}, onbar(W, at=at), toward(palm=[0, 0, -1]), feet(.11, 8, tip, com, knee=knee, y=Y), hold=ONPLAT if k == "top" else KEPT, palms=8, within={"root": 6, "forearm": 3, "shin": 7}, setup="b17bar_plat0" if k == "top" else None)
    run(n, [(0, "top"), (.3, "top"), (.9, "q1", 1), (1.4, "half", 1), (1.85, "q3", 1), (2.4, "low"), (2.8, "low"), (3.4, "q3", 1), (3.85, "half", 1), (4.3, "q1", 1), (4.9, "top")], 2.6, setup="b17bar_plat0")

    # ---- box squat: the hips go back and down on to a box, the trunk sits up a little, leans again and the legs push up
    n = "barbell_box_squat"; ST = (.170, 18); SETUPS["b17bar_box"] = {"props": [box("seat_box", [0, .1885, -.44], [.50, .377, .40], .01, "wood")]}; DOWNED = .503
    for k, tip, leg, line, hips, com, knee in (("stand", 3, (7, 4, 2, 13, 16), None, None, .07, None), ("q1", 13, (42, 42, 14, 17, 19), [.50, -1.7, 1], .755, .06, .232), ("half", 23, (69, 66, 18, 21, 20), [.50, -1, 1], .665, .05, .245), ("q3", 28, (92, 86, 22, 28, 16), [.46, -.45, 1], .575, .02, .25),
                                         ("touch", 31, (108, 100, 24, 30, 16), [.43, -.12, 1], DOWNED, .0, .25), ("sit", 15, (92, 100, 24, 30, 16), [.43, -.12, 1], None, None, .25), ("lean", 31, (108, 100, 24, 30, 16), [.43, -.12, 1], None, None, .25)):
        key(f"{n}_{k}", {**stand(tip, *leg, twist=-12), **RACK}, feet(*ST, tip, com, line, knee=knee and (knee, None), hips=hips), weigh=3, within={"root": 2, "thigh": 40, "shin": 40, "foot": 30}, margin=5, setup="b17bar_box" if k == "stand" else None)
    for k in ("sit", "lean"): g = G[f"{n}_{k}"]; g["points"] = side("knee", .25, None, None); g["like"] = [n + "_touch", ["hipmid", "heel_r", "heel_l", "ball_r", "ball_l"]]; g.pop("com")
    run(n, [(0, "stand"), (.3, "stand"), (.8, "q1", 1), (1.25, "half", 1), (1.7, "q3", 1), (2.25, "touch"), (2.9, "sit"), (3.6, "sit"), (4.1, "lean"), (4.55, "q3", 1), (4.9, "half", 1), (5.25, "q1", 1), (5.8, "stand")], 3.25, setup="b17bar_box")

    # ---- step-up with knee drive: the step-up with dumbbells up to the moment both feet would stand on the bench; here the left knee goes on up to hip height
    n = "barbell_step_up_knee_drive"; old = "dumbbell_step_up"; Z = .423; T = .43
    ARMJ = (*ARMS, "scapula", *(f"{f}_0{i}" for f in ("index", "middle", "ring", "little", "thumb") for i in (1, 2, 3))); own = lambda j: j.removesuffix("_r").removesuffix("_l") not in ARMJ
    for k in ("low", "bow", "heel", "lean", "press", "tip", "off", "set", "free", "rise", "high"):
        P[f"{n}_{k}"] = {**P[f"{old}_{k}"], "base": "bar_grip", "angles": {**{j: v for j, v in P[f"{old}_{k}"]["angles"].items() if own(j)}, **RACK}}; g = dict(G[f"{old}_{k}"])
        if "same" in g: g["same"] = f"{n}_off"
        else: g["free"] = {j: v for j, v in g["free"].items() if own(j)}; g["bone"] = {j: v for j, v in g["bone"].items() if own(j.split(">")[0])}; g["faces"] = {j: v for j, v in g["faces"].items() if j[:4] != "palm"}
        G[f"{n}_{k}"] = g
    for k in ("off", "set", "free"): P[f"{n}_{k}"]["angles"] |= {"root": {"flexion": 24}, "shin_l": {"flexion": 3}}; G[f"{n}_{k}"]["within"] = {**G[f"{n}_{k}"].get("within", {}), "root": 3, "shin_l": 2}
    for k, z in (("off", .12), ("free", .15)): g = G[f"{n}_{k}"]; g["com"] = [-.057, Z + z]; g["bone"] = {**g["bone"], "spine_01>neck_01": [0, cos(radians(24)), sin(radians(24))]}
    for k, x in (("bow", .058), ("heel", .058), ("lean", .036), ("press", -.008)): G[f"{n}_{k}"]["points"] = {**G[f"{n}_{k}"]["points"], "hipmid": [x, *G[f"{n}_{k}"]["points"]["hipmid"][1:]]}  # with the arms behind the trunk the weight lies further to the right
    G[n + "_set"] = {"same": n + "_off"}
    ONE = lambda x, f=(): {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", *f], f"foot_{x}": ["dorsiflexion", "inversion"]}
    for k, root, right, left, hips, line, drop in (("near", 6, (16, 18, 3), (58, 84, -6), 1.30, [.05, -.50, 1], [0, -1, -.30]), ("drive", 2, (4, 4, 1), (91, 90, -8), None, [.03, .0, 1], [0, -1, .0])):
        pose(f"{n}_{k}", "bar_grip", {**RACK, "root": {"flexion": root}, "neck": {"flexion": -root / 3}, **{f"{j}_{x}": {a: q[i]} for x, q in (("r", right), ("l", left)) for i, (j, a) in enumerate((("thigh", "flexion"), ("shin", "flexion"), ("foot", "dorsiflexion")))}}, hold=P[f"{old}_high"]["hold"], reach=[])
        G[f"{n}_{k}"] = {"free": {**ONE("r"), **ONE("l"), "root": ["flexion", "side_bend"]}, "within": {"root": 4, "foot": 20, "shin": 15, "thigh": 20}, "spread": .03, "bones": 50, "soles": 800, "limits": .5, "margin": 4, "spots": HIPMID, "points": {"heel_r": [-.09, T + .002, Z], "ball_r": [-.12, T, Z + .1345], **({"hipmid": [None, hips, None]} if hips else {})},
                         "faces": {"sole_r": [0, 1, -.0145]}, "bone": {"thigh_l>shin_l": line, "shin_l>foot_l": drop, "spine_01>neck_01": [0, cos(radians(root)), sin(radians(root))]}, "com": [-.095, Z + .07], "weigh": 2}
    out = [(0, "low"), (.3, "low"), (.55, "bow", 1), (.8, "lean", 1), (.93, "press", 1), (1.07, "tip", 1), (1.3, "off"), (1.34, "free"), (1.75, "rise", 1), (2.1, "high", 1), (2.5, "near", 1), (3.0, "drive")]; end, rest = 3.0, .6
    run(n, out + [(round(2 * end + rest - t, 2), {"off": "set", "bow": "heel"}.get(k, k), *w) for t, k, *w in out[::-1]][:-1], end + rest / 2, setup="b3l_step")

    # ---- behind-the-neck press: from the top of the back, close behind the head, to straight arms overhead
    n = "behind_the_neck_press"; W = .35; BODY = {"thigh": {"flexion": 4, "abduction": 7, "rotation": 8}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 1}}
    for k, nod, up, at, a, ua, fa in (("low", 2, 2, (.137, -.068), arm(-6, 38, 85, 112, -125, 0, -60), [.62, -.76, -.14], [.06, 1, -.05]), ("q1", 3, 2, (.25, -.115), arm(0, 74, 85, 104, -138, 0, -45), [.26, -.08, -.06], [.02, 1, -.14]), ("q2", 3, 3, (.36, -.118), arm(0, 92, 85, 88, -142, 0, -35), [.27, .04, -.06], None),
                                      ("q3", 3, 5, (.47, -.10), arm(4, 116, 80, 66, -146, -4, -30), [.236, .14, -.05], None), ("q4", 2, 7, (.58, -.055), arm(12, 138, 72, 38, -148, -12, -25), [.17, .22, -.03], None), ("top", 1, 9, (.652, .0), arm(30, 155, 62, 8, -150, -20, -20), [.30, 1, .0], None)):
        key(f"{n}_{k}", {**BODY, "neck": {"flexion": nod}, "scapula": {"elevation": up, "protraction": -6}, **a}, onbar(W, on=["spine_05", [0, *at]]), toward(ua, fa), bones=25, spread=.02, margin=6, within={"hand": 40})
    run(n, [(0, "low"), (.3, "low"), (.62, "q1", 1), (.86, "q2", 1), (1.1, "q3", 1), (1.38, "q4", 1), (1.8, "top"), (2.2, "top"), (2.7, "q4", 1), (3.05, "q3", 1), (3.35, "q2", 1), (3.65, "q1", 1), (4.15, "low")], 2.0)

    # ---- decline bench press: the body of the one with dumbbells on its falling bench, the bar from the lower chest to above the shoulders
    n = "decline_barbell_bench_press"; W = .33; D = radians(17); BODY = {j: v for j, v in P["decline_low"]["angles"].items() if j not in (*ARMS, "scapula")}
    fall = lambda v: v and [v[0], v[1] * cos(D) + v[2] * sin(D), v[2] * cos(D) - v[1] * sin(D)]  # a direction given for a level trunk, for one whose head is lower
    for k, pro, a, at, ua, fa in (("low", -10, arm(0, 48, 0, 95, -150), (.178, -.075), [.72, -.35, .60], [.02, 1, .12]), ("q1", -7, arm(20, 42, 0, 80, -150), (.278, -.074), [.85, .05, .50], None), ("half", -4, arm(45, 32, 0, 58, -150), (.378, -.073), [.75, .50, .36], None), ("q25", -2, arm(56, 24, 0, 47, -150), (.423, -.073), [.66, .70, .28], None),
                                  ("q3", 0, arm(62, 15, 0, 35, -150), (.463, -.072), [.55, .85, .2], None), ("q4", 1, arm(70, 6, 0, 20, -150), (.528, -.072), [.38, 1, .12], None), ("top", 2, arm(77, -2, 0, 5, -150), (.552, -.071), [.22, 1, .05], [.20, 1, .05])):
        key(f"{n}_{k}", {**BODY, "scapula": {"protraction": pro}, **a}, onbar(W, on=["spine_05", [0, at[1], at[0]]]), toward(fall(ua), fall(fa), fall([0, .5, 1])), hold={}, palms=6, bones=12, spread=.015, within={"hand": 32, "radius": 16})
        for q in ("hold", "reach"): P[f"{n}_{k}"].pop(q)
    run(n, [(0, "top"), (.3, "top"), (.75, "q4", 1), (.97, "q3", 1), (1.15, "q25", 1), (1.33, "half", 1), (1.63, "q1", 1), (2.0, "low"), (2.3, "low"), (2.7, "q1", 1), (3.0, "half", 1), (3.17, "q25", 1), (3.33, "q3", 1), (3.58, "q4", 1), (4.1, "top")], 2.15, lowest=.34, slopes=[{**M["decline_press"]["slopes"][0], "press": 0}], pads=[["shin", [0, -.33, .098]], M["decline_press"]["pads"][1]])

    # ---- wrist curl: the seat, the trunk and the arms of the one with dumbbells, both hands on one bar
    n = "barbell_wrist_curl"
    for k in ("low", "half", "top"): a = P[f"wrist_curl_round_{k}"]["angles"]; P[f"{n}_{k}"] = {**P[f"wrist_curl_round_{k}"], "angles": {**a, "thigh": {**a["thigh"], "abduction": 19}, "upper_arm": {**a["upper_arm"], "rotation": 14}}}; G[f"{n}_{k}"] = {**G[f"wrist_curl_round_{k}"], "meet": both("bar", "hub", [-.2, 0, 0]), "margin": 3 if k == "half" else 6, "spread": .005, **({} if k == "half" else {"free": {"radius": ["supination"], "hand": ["deviation", "flexion"]}, "within": {"hand": 14}})}
    run(n, [(0, "low"), (.3, "low"), (.9, "half", 1), (1.5, "top"), (2.0, "top"), (2.8, "half", 1), (3.6, "low")], 1.75, setup="b9arms_seat")

    # ---- JM press: the elbows stay up and go forward while the bar comes straight down to over the throat, until the forearms meet the upper arms
    n = "jm_press"; W = .21; PAD = {"mid_back": {"prop": "pad"}, **FEET}
    for k, pro, a, at, ua, fa in (("low", 2, arm(48, 30, -5, 138, -150, 0, -35), (.155, .168), [.42, .68, .60], None), ("q1", 2, arm(50, 28, -8, 122, -150, -4, -30), (.140, .205), [.41, .68, .61], None), ("q2", 2, arm(54, 25, -10, 102, -150, -8, -25), (.115, .275), [.38, .72, .58], None),
                                  ("half", 2, arm(60, 19, -14, 78, -152, -12, -20), (.090, .360), [.33, .80, .50], None), ("q3", 2, arm(70, 12, -18, 50, -154, -15, -14), (.068, .450), [.24, .90, .36], None), ("q4", 2, arm(80, 6, -22, 26, -156, -17, -8), (.046, .542), [.14, 1, .20], None), ("top", 2, arm(90, 2, -26, 3, -156, -18), (.034, .597), [.08, 1, .02], None)):
        key(f"{n}_{k}", {**LIE, "scapula": {"protraction": pro}, **a}, onbar(W, on=["spine_05", [0, *at]]), toward(ua, fa), hold=PAD, setup="long_bench", bones=12, spread=.02, within={"hand": 30, "forearm": 15})
    run(n, [(0, "top"), (.3, "top"), (.62, "q4", 1), (.86, "q3", 1), (1.12, "half", 1), (1.38, "q2", 1), (1.62, "q1", 1), (1.95, "low"), (2.2, "low"), (2.6, "q1", 1), (2.83, "q2", 1), (3.06, "half", 1), (3.3, "q3", 1), (3.54, "q4", 1), (3.95, "top")], 2.07, setup="long_bench")

    # ---- rear delt row: the trunk near level and still, a wide overhand grip; the upper arms go straight out to the sides, the bar to the upper chest
    n = "barbell_rear_delt_row"; W, TIP = .38, 78
    for k, pro, on, a, ua, fa in (("low", 8, None, arm(76, 24, -65, 3, -112, -20, -40), [.36, -1, .0], [.36, -1, .02]), ("q1", 3, None, arm(62, 42, 0, 32, -150, 14), [.74, -.66, -.02], [.06, -1, .0]), ("half", -3, None, arm(50, 62, 0, 56, -150, 8), [.92, -.38, -.06], [-.01, -1, .0]),
                                  ("q3", -8, None, arm(34, 78, 0, 76, -150, 2), [.97, -.04, -.12], [-.02, -1, .0]), ("top", -13, [0, .035, .185], arm(14, 88, 0, 94, -150, 0), [.93, .30, -.17], [-.02, -1, .02])):
        key(f"{n}_{k}", {**stand(TIP, 104, 26, 0, 6, 7), "neck": {"flexion": -8}, "scapula": {"protraction": pro}, **a}, onbar(W, on=on and ["spine_05", on]), toward(ua, fa, [-.3, 0, -1] if k == "low" else None), feet(.16, 8, TIP, .06), palms=2 if k == "low" else 8, bones=20 if k == "low" else 40, within={"root": 1.5, "shin": 15, **({"forearm": 3, "hand": 25} if k == "low" else {"hand": 25})})
    run(n, [(0, "low"), (.3, "low"), (.62, "q1", 1), (.86, "half", 1), (1.1, "q3", 1), (1.45, "top"), (1.85, "top"), (2.25, "q3", 1), (2.55, "half", 1), (2.85, "q1", 1), (3.3, "low")], 1.65)

    # ---- L-sit pull-up: from the hang the straight legs rise level, then the pull-up with the legs held there, and down again
    n = "l_sit_pull_up"; old = "pull_up"; HAND = P["pull_up_0"]["hold"]
    def lsit(k, src, root, bow, th, legs=1, within=5):
        a = P[f"{old}_{src}"]["angles"]; net = root + bow - a["root"]["flexion"] - sum(a.get(f"spine_0{i}", {}).get("flexion", 0) for i in range(1, 6))
        P[f"{n}_{k}"] = {**P[f"{old}_{src}"], "angles": {**a, **back(bow), "root": {"flexion": root}, **NOD(0), "upper_arm": {**a["upper_arm"], "flexion": a["upper_arm"]["flexion"] + net * (src > 2)}, "thigh": {"flexion": th, "abduction": -2, "rotation": -4}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -42}}}
        g = G[f"{old}_{src}"]; G[f"{n}_{k}"] = {**g, "free": {**g["free"], "thigh": ["flexion"]}, "within": {**g["within"], "root": within, "thigh": 10}, "bone": {**g["bone"], **(both("thigh", "shin", [-.02, legs[0], legs[1]]) if legs != 1 else {})}}
    LEVEL = (-.02, 1)
    for k, root, bow, th, d in (("hang", -5, 5, 7, (-1, .10)), ("r1", -11, 13, 27, (-1, .30)), ("r2", -18, 23, 46, (-.62, 1)), ("0", -29, 37, 61, LEVEL)): lsit(k, 0, root, bow, th, d, 3)
    for i, (root, bow) in enumerate(((-29, 36), (-28, 33), (-27, 31), (-26, 29), (-24, 26), (-22, 23)), 1): lsit(str(i), i, root, bow, 90 + root, LEVEL)
    t = (1.6, 1.9, 2.17, 2.43, 2.7, 2.98, 3.35); d = (3.75, 4.2, 4.55, 4.9, 5.25, 5.6, 6.05); mid = lambda i: [1] if 0 < i < 6 else []
    run(n, [(0, "hang"), (.3, "hang"), (.65, "r1", 1), (.95, "r2", 1), (1.35, "0"), *[(a, str(i), *mid(i)) for i, a in enumerate(t)], *[(a, str(6 - i), *mid(6 - i)) for i, a in enumerate(d)], (6.3, "0"), (6.75, "r2", 1), (7.1, "r1", 1), (7.6, "hang")], 3.55, (), setup="b15bar_high")

    # ---- support hold: standing between two bars with the hands on them, a short push, straight arms and the feet off the floor; held, and down again
    n = "parallel_bar_support_hold"; W, H, R = .24, 1.00, .014; INWARD = [-.96, .27, 0]; BACKWARD = [0, 0, -1]
    SETUPS["b17bar_bars"] = {"props": [q for k, m in (("r", -1), ("l", 1)) for q in (box(f"bar_{k}", [m * W, H, -.13], [2 * R, 2 * R, .84], R), box(f"cap_{k}", [m * W, H, .30], [.044, .044, .02], .01, "rubber"),
        *(box(f"leg_{k}{j}", [m * W, (H - R) / 2, z], [.04, H - R, .04]) for j, z in (("a", .24), ("b", -.50))), box(f"foot_{k}", [m * W, .02, -.13], [.06, .04, 1.0]))]}
    def turned(along, palm):
        """The frame of the left hand for a bar that runs towards the little finger along `along`, the palm facing `palm`."""
        dot = lambda a, b: sum(p * q for p, q in zip(a, b)); unit = lambda a: [p / dot(a, a) ** .5 for p in a]; cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
        def axes(u, v): u = unit(u); v = unit([q - dot(u, v) * p for p, q in zip(u, v)]); return u, v, cross(u, v)
        A, B = axes([-.971254, .229864, .06188], [-.162, .26, .952]), axes(along, palm)
        return lambda w: [sum(dot(w, B[i]) * A[i][k] for i in range(3)) for k in range(3)]  # a direction in the room as one in the hand
    turn = turned(BACKWARD, INWARD); SUPPORT = {}
    for k, w, prop, face in (("over", [0, R, 0], "bar", "top"), ("out", [R, 0, 0], "bar", "left"), ("end", [0, 0, .29], "cap", "back")):  # places of the hand on the bar: on top, on its outside, and a point ahead of it that keeps it from sliding
        o = [a + b for a, b in zip(HUBS["hub_l"][1], turn(w))]
        for x, m in (("r", -1), ("l", 1)):
            a = f"b17bar_{k}_{x}"; SUPPORT[a] = {"prop": f"{prop}_{x}", "face": "right" if x == "r" and face == "left" else face}
            PLACES[a] = {"joint": f"hand_{x}", "at": [round(m * o[0], 5), *(round(v, 5) for v in o[1:])], **({"region": [f"{j}_{x}" for j in ("hand", *(f"{f}_0{i}" for f in ("index", "middle", "ring", "little", "thumb") for i in (1, 2, 3)))]} if k != "end" else {})}
    q = [.276 * a + .961 * v for a, v in zip(BACKWARD, INWARD)]; HZ = -.07
    for k, root, bow, leg, elev, a, ua, foot, hips in (("stand", 2, 1, (5, 6, 2), 2, arm(-32, 8, 0, 82, -85), [.10, -.21, -.18], True, None), ("dip", 9, 1, (36, 48, 18), 4, arm(-40, 8, 0, 92, -85), [.10, -.18, -.20], True, None), ("push", 4, 2, (14, 24, -8), -1, arm(-22, 8, 0, 62, -85), [.10, -.24, -.14], False, .95),
                                                       ("settle", -3, 6.5, (8.5, 3, -36), -9, arm(-3, 8, 3, 10, -85), [.14, -.6, -.02], False, None), ("near", -2, 6, (8, 6, -33), -8, arm(-5, 8, 2, 18, -85), [.13, -.28, -.04], False, 1.054), ("rise", 0, 4, (8, 10, -28), -5, arm(-10, 8, 0, 34, -85), [.11, -.26, -.08], False, 1.035), ("top", -4, 7, (9, 1, -38), -10, arm(-1, 8, 4, 3, -85), [.15, -1, .0], False, None)):
        pose(f"{n}_{k}", "bar_grip", {"root": {"flexion": root}, **back(bow), **NOD(-1), "scapula": {"elevation": elev}, "thigh": {"flexion": leg[0], "abduction": -1, "rotation": 0}, "shin": {"flexion": leg[1]}, "foot": {"dorsiflexion": leg[2]}, **a}, hold={**SUPPORT, **(FEET if foot else {})}, reach=[], setup="b17bar_bars")
        G[f"{n}_{k}"] = {"free": {**ARMS, "root": ["flexion"], **(LEGS3B if foot else {"thigh": ["abduction"]})}, "within": {"root": 4, "forearm": 4 if k in ("top", "settle") else 40, "thigh": 25, "shin": 25}, "spread": .03, "bones": 15, "palms": 60, "soles": 40, "limits": 1, "margin": 2, "even": True, "com": [None, .0], "weigh": 3, "spots": {**HUBS, **HIPMID}, "meet": both("bar", "hub", [0, 0, -.2]), "faces": {"palm_face": [-q[0], *q[1:]], "palm_face_l": q, **(SOLES if foot else {})},
                         "points": {**side("hub", W, H, 0), **({**side("heel", .075, 0, HZ), **side("ball", .085, 0, HZ + .1365)} if foot else {}), **({"hipmid": [0, hips, None]} if hips else {})}, "bone": both("upper_arm", "forearm", ua)}
    P[n + "_hover"] = {**P[n + "_dip"], "hold": dict(SUPPORT), "angles": {**P[n + "_dip"]["angles"], "thigh": {"flexion": 40, "abduction": -1, "rotation": 0}, "shin": {"flexion": 56}}}  # the feet just over the place where they stand
    G[n + "_hover"] = {**G[n + "_dip"], "points": {j: [q[0], q[1] + .022, q[2]] if j[:4] in ("heel", "ball") else q for j, q in G[n + "_dip"]["points"].items()}}
    for x in "rl": PLACES[f"b17bar_hub_{x}"] = {"joint": f"hand_{x}", "at": HUBS[f"hub_{x}"][1]}
    AIR = {f"b17bar_hub_{x}": PIN for x in "rl"}  # after the first key the middle of each grip stays where it is; more places on a hand would tilt the whole body by every half degree of the wrist
    P[n + "_dip"]["hold"] = {**AIR, **FEET}; P[n + "_end"] = {**P[n + "_stand"], "hold": {**AIR, **FEET}}; G[n + "_end"] = {"same": n + "_stand"}; P[n + "_go"] = {**P[n + "_dip"], "hold": AIR, "reach": []}; G[n + "_go"] = {"same": n + "_dip"}
    run(n, [(0, "stand"), (.3, "end"), (.75, "dip"), (.79, "go"), (.9, "hover", 1), (1.02, "push", 1), (1.18, "rise", 1), (1.34, "near", 1), (1.46, "settle", 1), (1.68, "top"), (4.2, "top"), (4.44, "settle", 1), (4.57, "near", 1), (4.72, "rise", 1), (4.97, "push", 1), (5.17, "hover", 1), (5.36, "go"), (5.4, "dip"), (5.9, "end")], 2.9, (), setup="b17bar_bars")
