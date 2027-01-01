"""Kettlebell goblet squat, floor press, gorilla row, suitcase carry, hip thrust and curl; barbell thruster, walking lunge, Bulgarian split squat, rack pull, drag curl and wide-grip bench press."""
from math import asin, atan, cos, radians, sin
import more_b1_bench, more_b7_core, more_b8_ket2

def add(L):
    for m in (more_b1_bench, more_b7_core, more_b8_ket2): m.add(L)  # three figures here start from poses in these files, which are read later; written twice, they come out the same
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip = L["pose"], L["clip"]
    FEET, LEGS, ARMS, LEGS3B, UP, GRIP, LIE, fingers, fl = (L[k] for k in ("FEET", "LEGS", "ARMS", "LEGS3B", "UP", "GRIP", "LIE", "fingers", "fl"))
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}
    LOOSE = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 12), (2, 18), (3, 10))}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    palms = lambda v: {"palm_face": [-v[0], *v[1:]], "palm_face_l": list(v)}
    run = lambda n, keys, mid, bells, setup=None, **kw: (clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True, **({"setup": setup} if setup else {})), M[n].update(kw))

    def key(n, draft, *parts, hold=FEET, setup=None, **more):
        """A pose and its goals; each of `parts` is a piece of the goals (arms, legs), put together here."""
        pose(n, "bar_grip", draft, hold=hold, reach=["thigh"], **({"setup": setup} if setup else {}))
        g = {"spread": .03, "limits": 1, "margin": 4, "even": True}
        for p in (*parts, more):
            for k, v in p.items(): g[k] = {**g[k], **v} if isinstance(v, dict) and k in g else v
        G[n] = g

    def toward(ua=None, fa=None, palm=None, free=True):  # where upper arm, forearm and palm point
        return {**({"free": dict(ARMS)} if free else {}), "bone": {**(both("upper_arm", "forearm", ua) if ua else {}), **(both("forearm", "hand", fa) if fa else {})}, "faces": palms(palm) if palm else {}}
    def onbar(half, grip=1, on=None, at=(None, None)):  # both hands on one bar; grip 1 = overhand, -1 = underhand; on = [joint, place in its frame] of the bar's middle
        g = {"free": dict(ARMS), "spots": dict(HUBS), "meet": both("bar", "hub", [.2 * grip, 0, 0])}
        if on: g["spots"]["rest"] = list(on); g["meet"] |= {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}
        else: g["points"] = side("hub", half, *at)
        return g
    def horns(joint, y, z, way, half=.085):  # a hand on each side of a kettlebell's handle, the ball towards `way` (up, forward) in the joint's frame
        spots = {f"{k}_{x}": [joint, [m * half, y + d * way[0], z + d * way[1]]] for x, m in (("r", -1), ("l", 1)) for k, d in (("grip", 0), ("end", .2))}
        return {"free": dict(ARMS), "spots": {**HUBS, **spots}, "meet": {f"{a}_{x}>{b}_{x}": [0, 0, 0] for x in "rl" for a, b in (("hub", "grip"), ("bar", "end"))}}
    def feet(half, out, tip, com, thigh=None, knee=None, hips=None, free=True):  # both feet flat, turned out, the trunk tipped forward
        return {"free": {**LEGS3B, "root": ["flexion"]} if free else {}, "soles": 40, "weigh": 2, "bones": 60, "com": [None, com], "spots": dict(HIPMID), "faces": dict(SOLES), "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **(both("thigh", "shin", thigh) if thigh else {})},
                "points": {**side("heel", half, 0, 0), **side("ball", half + .137 * sin(radians(out)), 0, .137 * cos(radians(out))), **(side("knee", knee[0], None, knee[1]) if knee else {}), **({"hipmid": [0, hips, None]} if hips else {})}}
    def stand(tip, th, sh, ft, ab, rot, twist=-10): return {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh, "rotation": twist if sh > 20 else 0}, "foot": {"dorsiflexion": ft}}

    # ---- goblet squat: the kettlebell upright in front of the chest, a hand on each side of the handle; the elbows go down between the knees
    n = "kettlebell_goblet_squat"; HELD = {**arm(19.7, 8.1, -15.5, 109.1, -51.8, -1.1, 38.5), "scapula": {"protraction": -12, "elevation": -6}}  # the arms keep the same angles to the trunk all the way, so the kettlebell lies still against the chest
    for k, tip, leg, line in (("stand", 1, (5, 5, 2, 9, 12), None), ("25", 6, (31, 33, 13, 18, 18), [.9, -3.3, 1]), ("50", 16, (61, 58, 20, 22, 18), [.60, -1.0, 1]), ("85", 27, (95, 97, 33, 26, 18), [.57, -.42, 1]), ("low", 32, (115, 114, 36, 25, 18), [.57, -.07, 1])):
        key(f"{n}_{k}", {**stand(tip, *leg, twist=-14), **HELD}, feet(.155, 12.5, tip, .10, line), weigh=3, within={"root": 1.5})
    run(n, [(0, "stand"), (.3, "stand"), (.65, "25", 1), (.98, "50", 1), (1.5, "85", 1), (2.2, "low"), (2.5, "low"), (3.0, "85", 1), (3.4, "50", 1), (3.68, "25", 1), (4.1, "stand")], 2.35, ["kettle_horns"], ball="under")

    # ---- floor press: a kettlebell in each hand on the back of the forearm, palms towards each other; the upper arms come down to the floor
    n = "kettlebell_floor_press"; ONFLOOR = {"upper_back": fl, **FEET}
    FLOOR = {"root": {"flexion": -91}, "neck": {"flexion": 2}, "spine": {"flexion": 2}, "thigh": {"flexion": 43, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 110, "rotation": -20}, "foot": {"dorsiflexion": -23}}
    for k, pro, a, ua, fa in (("low", -6, arm(-2, 34, 0, 92, -80), [.62, -.26, .74], [.02, 1, .0]), ("q1", -4, arm(24, 30, 0, 80, -80), [.60, .15, .74], [.01, 1, .0]), ("half", -1, arm(50, 20, 0, 60, -80), [.48, .58, .60], [.0, 1, .0]), ("q3", 1, arm(70, 8, 0, 34, -80), [.32, .9, .34], [.0, 1, .0]), ("top", 3, arm(90, -2, 0, 5, -80), [.15, 1, .04], [.04, 1, .02])):
        key(f"{n}_{k}", {**FLOOR, "scapula": {"protraction": pro}, **a}, toward(ua, fa, [-1, 0, .1]), hold=ONFLOOR, bones=40, palms=20, within={"hand": 12})
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.05, "half", 1), (1.4, "q3", 1), (1.85, "top"), (2.3, "top"), (2.8, "q3", 1), (3.2, "half", 1), (3.55, "q1", 1), (4.0, "low")], 2.1, ["kettle_r", "kettle_l"], ball="forearm")

    # ---- gorilla row: bent forward over two kettlebells on the floor; one arm rows while the other hand pushes down on its kettlebell, then the other way round
    n = "kettlebell_gorilla_row"; TIP, X, Y, Z = 77, .115, .238, .235; HANG = arm(66, 0, 0, 4, -85)
    def straight(g, way):  # a foot that rolls over its ball keeps its direction, `way` degrees outwards: the ankle is told how far out it is
        g["points"] = dict(g["points"]); g["spots"] = {**g["spots"], **{f"ankle_{x}": [f"foot_{x}", [0, 0, 0]] for x in "rl"}}
        for x, m in (("r", -1), ("l", 1)):
            h, b = (g["points"].get(f"{k}_{x}") for k in ("heel", "ball"))
            if h and b and None not in (h[1], b[1], b[0]) and b[1] < .09: g["points"][f"ankle_{x}"] = [b[0] - m * sin(radians(way)) * .125 * cos(.395 + asin(max(-1, min(1, (h[1] - b[1]) / .137)))), None, None]
    ONE = lambda x, a: {f"{j}_{x}": v for j, v in a.items()}
    for k, pro, a, to in (("low", 8, HANG, None), ("q1", 4, arm(46, 4, 0, 30, -85), [-.118, .38, .22]), ("half", -2, arm(20, 8, 0, 62, -85), [-.120, .52, .19]), ("top", -11, arm(-20, 12, 0, 96, -85), [-.134, .648, .16])):
        legs = feet(.29, 24, TIP, .11, hips=.745, knee=(.30, None)); pts = {"hub_l": [X, Y, Z], "hub_r": to or [-X, Y, Z]}
        key(f"{n}_{k}", {**stand(TIP, 104, 32, 2, 26, 22), "neck": {"flexion": -5}, "scapula_l": {"protraction": 8}, "scapula_r": {"protraction": pro}, **ONE("l", HANG), **ONE("r", a)}, legs, free=dict(ARMS), spots=dict(HUBS), points=pts, meet={"bar_r>hub_r": [0, 0, -.2], "bar_l>hub_l": [0, 0, -.2]}, palms=10,
            faces={"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, within={"root": 5, "shin": 20, "forearm_l": 4, "upper_arm_r": 30}, weigh=4, even=k == "low")
        if k != "low": P[f"{n}_{k}2"] = {**P[f"{n}_{k}"]}; G[f"{n}_{k}2"] = {"mirror": f"{n}_{k}"}
    one = lambda t, s: [(t + .3, "low"), (t + .62, "q1" + s, 1), (t + .88, "half" + s, 1), (t + 1.35, "top" + s), (t + 1.7, "top" + s), (t + 2.2, "half" + s, 1), (t + 2.5, "q1" + s, 1), (t + 2.9, "low")]
    run(n, [(0, "low"), *[(round(t, 2), *w) for t, *w in one(0, "") + one(2.9, "2")]], 1.5, ["kettle_r", "kettle_l"], ball="down")

    # ---- suitcase carry: the walk of the farmer's carry with one kettlebell, in the right hand; the left arm hangs free
    n = "kettlebell_suitcase_carry"; old = "kettlebell_farmers_carry"
    for k in [k for k in P if k.startswith(old + "_")]:
        m = n + k[len(old):]; a = dict(P[k]["angles"]); P[m] = {**{q: v for q, v in P[k].items() if q != "base"}, "angles": {**a, **fingers("r", GRIP), **fingers("l", LOOSE)}}
        g = G[k]; G[m] = {**g, "bone": {**g["bone"], "upper_arm_l>forearm_l": [.26, -1, -.02], "forearm_l>hand_l": [.20, -1, .16]}, "within": {**g["within"], "forearm_l": 12}}; straight(G[m], 10)
    C[n] = {**C[old], "keys": [(t, n + k[len(old):], *w) for t, k, *w in C[old]["keys"]]}; M[n] = {**M[old], "bells": ["kettle_r"]}

    # ---- hip thrust: the shoulder blades on the edge of a bench, the kettlebell upright on the lower belly, both hands on its handle
    n = "kettlebell_hip_thrust"; HOLD = arm(28, 6, -25, 40, -80, 10)
    for k, root, neck, th, sh, ft, y, z in (("low", -22, 2, 112, 100, 0, .40, -.725), ("q1", -38, 2, 90, 99, -12, .44, -.765), ("mid", -56, 4, 66, 97, -20, .455, -.80), ("q3", -71, 9, 36, 94, -10, .43, -.84), ("top", -84, 14, 8, 92, 0, .395, -.87)):
        key(f"{n}_{k}", {"root": {"flexion": root}, "neck": {"flexion": neck}, "thigh": {"flexion": th, "abduction": 2, "rotation": 4}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": ft}, **HOLD}, horns("pelvis", .135, .362, (0, -1)), setup="b4p_thrust" if k == "low" else None,
            free={**LEGS3B, **({"root": ["flexion"]} if k != "top" else {})}, within={"root": 10}, spread=.02, soles=40, faces=SOLES, points={"back_spot": [0, y, z], **side("heel", .10, 0, None), **side("ball", .12, 0, .13), **side("knee", .12, None, None)})
    clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in ((0, "low"), (.3, "low"), (.75, "q1", 1), (1.1, "mid", 1), (1.5, "q3", 1), (2.0, "top"), (2.8, "top"))], 2.4, ["kettle_horns"], setup="b4p_thrust"); M[n].update(ball="under")

    # ---- curl: a kettlebell in each hand, palms forward; the ball hangs below the hand, and at the top it lies against the back of the forearm
    n = "kettlebell_curl"
    key(n + "_low", {**LEGS, **arm(4, 8, 2, 8, -14, -6)}, toward([.20, -1, .05], [.24, -1, .12], [0, 0, 1]), bones=40, palms=12)
    for k, bend in (("q1", 32), ("half", 64), ("q3", 102), ("top", 140)):
        a = radians(bend - 2); key(f"{n}_{k}", {**LEGS, **arm(5 + bend / 25, 8, 4, bend, -14)}, toward([.20, -1, .05 + bend / 2000], [.16, -cos(a), sin(a)], [0, sin(a), cos(a)]), bones=40, palms=12)
    run(n, [(0, "low"), (.3, "low"), (.7, "q1", 1), (1.0, "half", 1), (1.3, "q3", 1), (1.75, "top"), (2.1, "top"), (2.65, "q3", 1), (3.05, "half", 1), (3.4, "q1", 1), (3.9, "low")], 1.95, ["kettle_r", "kettle_l"], ball=[[0, "arm"], [.3, "arm"], [1.7, "forearm"], [2.15, "forearm"], [3.9, "arm"]])

    # ---- thruster: the front squat, and out of it in one go the overhead press
    n = "barbell_thruster"; RACKED = {**arm(68.5, 4.4, 51.6, 123.4, -119, -5.4, -110), "scapula": {"protraction": 16, "elevation": 10}}
    for k, tip, leg, line in (("stand", 2, (6, 4, 3, 10, 18), None), ("25", 7, (32, 32, 13, 18, 18), [.9, -3.3, 1]), ("50", 18, (62, 58, 20, 22, 18), [.58, -1.0, 1]), ("85", 31, (97, 96, 33, 26, 18), [.55, -.42, 1]), ("low", 36, (124, 120, 36, 24, 18), [.56, .02, 1])):
        key(f"{n}_{k}", {**stand(tip, *leg, twist=-14), **RACKED}, feet(.155, 12.5, tip, .10, line), within={"root": 1}, weigh=3, margin=3)
    for k, nod, at, a, ua, fa in (("q0", -9, [0, .195, .150], arm(58, 14, 40, 124, -122, -7, -92), None, None), ("q1", -12, [0, .25, .175], arm(52, 25, 30, 112, -126, -9, -76), [.60, -.40, .65], [-.05, 1, .05]), ("q2", -12, [0, .36, .175], arm(70, 45, 45, 95, -130, -11, -62), [.68, .05, .68], [-.10, 1, .03]),
                                  ("q3", -9, [0, .47, .15], arm(80, 70, 55, 72, -130, -13, -50), [.66, .45, .58], [-.08, 1, .0]), ("q4", -4, [0, .60, .09], arm(80, 110, 60, 45, -124, -16, -38), [.50, .85, .30], [-.03, 1, .0]), ("top", 3, None, arm(60, 160, 60, 6, -118, -19, -25), [.18, 1, .0], [.13, 1, -.01])):
        key(f"{n}_{k}", {**stand(2, 6, 4, 3, 10, 18), "neck": {"flexion": nod}, "scapula": {"elevation": 8 if k == "top" else 4}, **a}, onbar({"q0": .262, "q1": .262, "q2": .258, "q3": .254}.get(k, .25), on=["spine_05", at] if at else None), toward(ua, fa, [0, .2, 1] if k == "top" else None), feet(.155, 12.5, 2, .09), palms=12, spread=.03, within={"root": 2, "hand": 16, "radius": 28}, margin=4)
    run(n, [(0, "stand"), (.3, "stand"), (.65, "25", 1), (.98, "50", 1), (1.5, "85", 1), (2.1, "low"), (2.25, "low"), (2.65, "85", 1), (2.95, "50", 1), (3.13, "25", 1), (3.3, "stand", 1), (3.4, "stand", 1), (3.52, "q0", 1), (3.66, "q1", 1), (3.84, "q2", 1), (4.05, "q3", 1), (4.32, "q4", 1), (4.75, "top"), (5.2, "top"), (5.65, "q4", 1), (6.0, "q3", 1), (6.27, "q2", 1), (6.53, "q1", 1), (6.72, "q0", 1), (7.0, "stand")], 2.2, ["bar"])

    # ---- walking lunge: the steps of the one without weight, with the bar on the back; the pelvis stays level, so the bar does too
    n = "barbell_walking_lunge"; old = "bodyweight_walking_lunge"; BACK = {**arm(-13.4, 20.6, 89.1, 109.8, -96.9, 8.1, -102), "scapula": {"protraction": -8}}
    ARMJ = ("upper_arm", "forearm", "radius", "hand", "scapula", *(f"{f}_0{i}" for f in ("index", "middle", "ring", "little", "thumb") for i in (1, 2, 3))); own = lambda j: j.removesuffix("_r").removesuffix("_l") not in ARMJ
    new = lambda k: n + k[len(old):]
    for k in [k for k in P if k.startswith(old + "_")]:
        P[new(k)] = {**P[k], "base": "bar_grip", "angles": {**{j: v for j, v in P[k]["angles"].items() if own(j)}, **BACK}}; g = dict(G[k])
        for q in ("mirror", "same"):
            if q in g: g[q] = new(g[q])
        if "free" in g:
            g["free"] = {**{j: v for j, v in g["free"].items() if own(j)}, "root": ["flexion"]}; g["bone"] = {j: v for j, v in g["bone"].items() if own(j.split(">")[0])}; g["faces"] = {j: v for j, v in g["faces"].items() if j[:4] != "palm"}
            if k.endswith("_peel"): straight(g, 9)
            if k[-3:] in ("_u1", "_u2", "_u3"):  # the front foot counts three times, or it turns as the body goes over it
                twice = {f"{q}{i}": o for q, o in (("heel_r", ["foot_r", [.0056, -.0592, -.0243]]), ("ball_r", ["toes_r", [0, -.014, 0]])) for i in (1, 2)}
                g["spots"] = {**g["spots"], **twice}; g["points"] = {**{q: v for q, v in g["points"].items() if q != "knee_r"}, **{q: g["points"][q[:-1]] for q in twice}}; g.pop("com"); g["margin"] = 5
            if k.endswith("_low"): g["points"] = {**g["points"], "knee_l": [.085, .065, None]}
        G[new(k)] = g
    C[n] = {**C[old], "keys": [(t, new(k), *w) for t, k, *w in C[old]["keys"]]}; M[n] = {**M[old], "bells": ["bar"]}

    # ---- Bulgarian split squat: the keys of the one with dumbbells, with the bar on the back
    n = "barbell_bulgarian_split_squat"; old = "bulgarian_split_squat"
    for k in [k for k in P if k.startswith(old + "_")]:
        P[new(k)] = {**P[k], "angles": {**{j: v for j, v in P[k]["angles"].items() if own(j)}, **BACK}}; g = dict(G[k])
        g["free"] = {j: v for j, v in g["free"].items() if own(j)}; g["bone"] = {j: v for j, v in g["bone"].items() if own(j.split(">")[0])}; g["faces"] = {j: v for j, v in g["faces"].items() if j[:4] != "palm"}; G[new(k)] = g
    C[n] = {**C[old], "keys": [(t, new(k), *w) for t, k, *w in C[old]["keys"]]}; M[n] = {**M[old], "bells": ["bar"]}

    # ---- rack pull: the bar lies on supports just below the knees; hips and knees straighten together
    n = "barbell_rack_pull"; W = .275; H, AHEAD = .42, .170; TOPS, PINS = .416, 1.109
    SETUPS["b14bar_pins"] = {"props": [q for i, x in (("r", -.46), ("l", .46)) for q in (
        {"id": f"pin_{i}", "kind": "box", "at": [x, TOPS - .02, PINS], "size": [.05, .04, .36], "finish": "steel", "edge": .005}, {"id": f"pin_stop_{i}", "kind": "box", "at": [x, TOPS + .02, PINS + .165], "size": [.05, .12, .03], "finish": "steel", "edge": .005},
        *({"id": f"pin_leg_{i}{j}", "kind": "box", "at": [x, (TOPS - .04) / 2, PINS + z], "size": [.05, TOPS - .04, .05], "finish": "steel", "edge": .005} for j, z in (("a", .13), ("b", -.13))), {"id": f"pin_foot_{i}", "kind": "box", "at": [x, .02, PINS], "size": [.06, .04, .40], "finish": "steel", "edge": .005})]}
    for k, tip, leg, at, knee, pro, lift in (("low", 53, (89, 36, 5, 5, 9), (H, AHEAD), (.120, .150), 7, None), ("q1", 42, (66, 26, 4, 5, 8), (.53, .166), None, 5, None), ("q3", 27, (39, 15, 3, 5, 7), (None, .096), None, 3, 18), ("q4", 12, (18, 8, 2, 5, 7), (None, .122), None, 1, 10), ("top", 0, (3, 3, 1, 5, 6), (None, .168), None, 0, None)):
        key(f"{n}_{k}", {**stand(tip, *leg), "neck": {"flexion": -tip / 5}, "scapula": {"protraction": pro}, **arm(tip * .95 + 8 if lift is None else lift, 4, 0, 4, -150)}, onbar(W, at=at), toward(palm=[0, 0, -1]), feet(.12, 12, tip, .085, knee=knee), palms=8, within={"root": 6, "forearm": 3, "shin": 25}, setup="b14bar_pins" if k == "low" else None)
    run(n, [(0, "low"), (.5, "low"), (.95, "q1", 1), (1.4, "q3", 1), (1.75, "q4", 1), (2.2, "top"), (2.9, "top"), (3.4, "q4", 1), (3.8, "q3", 1), (4.3, "q1", 1), (4.8, "low")], 2.55, ["bar"], setup="b14bar_pins")

    # ---- drag curl: the bar goes straight up the front of the trunk, so the elbows have to travel back
    n = "barbell_drag_curl"; W = .23
    for k, a, pro, y, z in (("low", arm(8, 3, 2, 8, -14, -6), -3, -.486, .113), ("q0", arm(3, 4, 3, 24, -14, -6), -4, -.44, .130), ("q1", arm(-3, 6, 4, 42, -14, -6), -6, -.375, .158), ("half", arm(-14, 8, 6, 68, -14, -4), -9, -.27, .168), ("q3", arm(-24, 9, 8, 92, -14, -2), -11, -.16, .188), ("top", arm(-30, 10, 10, 106, -14, 0), -13, -.085, .190)):
        key(f"{n}_{k}", {**LEGS, **a, "scapula": {"protraction": pro}}, onbar(W, -1, on=["spine_05", [0, y, z]]), within={"hand": 16}, spread=.05)
    run(n, [(0, "low"), (.3, "low"), (.55, "q0", 1), (.78, "q1", 1), (1.15, "half", 1), (1.5, "q3", 1), (1.95, "top"), (2.45, "top"), (3.0, "q3", 1), (3.45, "half", 1), (3.9, "q1", 1), (4.18, "q0", 1), (4.55, "low")], 2.2, ["bar"])

    # ---- wide-grip bench press: the hands 81 cm apart, the bar comes down to the middle of the chest
    n = "barbell_wide_grip_bench_press"; W = .405; ON = {"mid_back": {"prop": "pad"}, **FEET}; Y0, Z0 = -.01, .172
    for k, pro, a, at, ua, fa in (("low", -10, arm(8, 58, 0, 92, -150), (0, 0), [.84, -.34, .42], [.02, 1, .0]), ("q1", -7, arm(28, 54, 0, 78, -150), (.10, -.01), [.92, .04, .38], None), ("half", -4, arm(48, 46, 0, 58, -150), (.19, -.02), [.84, .44, .30], None), ("q3", -1, arm(66, 34, 0, 36, -150), (.265, -.028), [.68, .72, .2], None), ("q4", 1, arm(78, 24, 0, 18, -150), (.315, -.033), [.54, .84, .12], None), ("top", 2, arm(88, 12, 0, 5, -150), None, [.44, 1, .05], [.42, 1, .05])):
        key(f"{n}_{k}", {**LIE, "scapula": {"protraction": pro}, **a}, onbar(W, on=at and ["spine_05", [0, Y0 - at[1], Z0 + at[0]]]), toward(ua, fa, [0, .5, 1]), palms=3, **({"bones": 40} if k == "top" else {"bones": 12}), spread=.015, within={"hand": 32, **({"forearm": 5} if k == "top" else {})}, hold=ON, setup="long_bench")
    run(n, [(0, "top"), (.3, "top"), (.7, "q4", 1), (.97, "q3", 1), (1.3, "half", 1), (1.63, "q1", 1), (2.0, "low"), (2.3, "low"), (2.7, "q1", 1), (3.05, "half", 1), (3.35, "q3", 1), (3.6, "q4", 1), (4.0, "top")], 2.15, ["bar"], setup="long_bench")
