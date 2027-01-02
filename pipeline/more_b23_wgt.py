"""Bridge and hip thrust with raised feet, squat to a bench, raises, a fly with a turn, curls and triceps work with dumbbells; muscle snatch and clean and press with a barbell."""
from copy import deepcopy
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, bench = (L[k] for k in ("pose", "clip", "bench"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, BOTH, SIT, LEAN, BACK, GRIP, fingers, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "SIT", "LEAN", "BACK", "GRIP", "fingers", "fl")); PIN = {"pin": True}
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}; TOESUP = {"toes_r": UP, "toes_l": UP}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    line = lambda deg: {"spine_01>neck_01": [0, cos(radians(deg)), sin(radians(deg))]}
    def run(n, keys, mid, bells=BOTH, setup=None, nopin=False, **kw): clip(n, [(round(t, 4), f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True, **({"setup": setup} if setup else {}), **({"nopin": True} if nopin else {})); M[n].update(kw)
    def key(n, draft, *parts, hold=FEET, setup=None, base="bar_grip", reach=None, **more):
        pose(n, base, draft, hold=hold, reach=(["thigh"] if {"heel", "ball"} <= hold.keys() else []) if reach is None else reach, **({"setup": setup} if setup else {}))
        g = {"spread": .03, "limits": 1, "margin": 4, "even": True}
        for p in (*parts, more):
            for k, v in p.items(): g[k] = {**g[k], **v} if isinstance(v, dict) and k in g else v
        G[n] = g
    def held(ua, fa, palm, bar, sides="rl"):  # where upper arm, forearm, palm and the little-finger end of the handle point
        h = .2 / sum(v * v for v in bar) ** .5; q = sum(v * v for v in palm) ** .5; palm = [.96 * p / q + 1.4 * h * b for p, b in zip(palm, bar)]  # the handle lies a little across the palm
        g = {"free": dict(ARMS), "spots": dict(HUBS), "bones": 70, "palms": 12, "spread": .015, "meet": {"bar_r>hub_r": [-h * bar[0], h * bar[1], h * bar[2]], "bar_l>hub_l": [h * v for v in bar]}, "bone": {**both("upper_arm", "forearm", ua), **both("forearm", "hand", fa)}, "faces": {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": palm}}
        if sides == "r":
            for k, v in (("meet", "bar_l>hub_l"), ("faces", "palm_face_l"), ("bone", "upper_arm_l>forearm_l"), ("bone", "forearm_l>hand_l")): g[k].pop(v)
        return g
    def across(z, top, depth=.28, wide=1.10):  # a flat bench that stands across the figure
        return [{"id": "pad", "kind": "box", "at": [0, top - .035, z], "size": [wide, .07, depth], "finish": "rubber", "edge": .02}] + [
            {"id": f"{k}_{i}", "kind": "box", "at": [x, h, z], "size": size, "finish": "steel", "edge": .005} for i, x in (("a", wide / 2 - .12), ("b", .12 - wide / 2)) for k, h, size in (("leg", (top - .07) / 2, [.05, top - .07, .05]), ("foot", .02, [.06, .04, .34]))]
    def second(props): return [{**q, "id": q["id"] + "_2"} for q in props]

    def calm(keys):  # a little more time where the heels leave the floor and where the bar goes back to it
        out, late, heel, last = [], 0, True, 0
        for t, k, *w in keys:
            d = t - last; last = t
            if heel and k == "rise": out.append((t + .025 - d / 2, "peel", 1))
            if heel and k in ("rise", "ext"): late += .05
            heel = heel and k != "ext"
            if not heel and k in ("p2", "p1", "knee", "q10", "low0"): late += .3 * d
            out.append((t + late, k, *w))
        return out
    def box(z, top, name="pad"): return [{"id": name, "kind": "box", "at": [0, top / 2, z], "size": [.70, top, .36], "finish": "rubber", "edge": .015}]  # a low box for the heels

    # ======== the heels on a box, a dumbbell across the hips
    HIPHANDS = {"upper_arm": {"flexion": 0, "abduction": 28, "rotation": -40}, "forearm": {"flexion": 62}, "radius": {"supination": -120}}
    def onhips(at, wide=.185, out=.035): return {"free": dict(ARMS), "spots": {"bell_r": ["pelvis", [-wide, at[1], at[2] + out]], "bell_l": ["pelvis", [wide, at[1], at[2] + out]]}, "meet": {f"flat_palm_{x}>bell_{x}": [0, 0, 0] for x in "rl"}}
    def heels(half, y, tilt):  # the heels on a pad whose top is y high, the soles tilted up by `tilt` degrees; z = 0 is the heel
        t = radians(tilt); return {"free": dict(LEGS3B), "faces": {"sole_r": [0, cos(t), -sin(t)], "sole_l": [0, cos(t), -sin(t)]}, "soles": 40, "points": {**side("heel", half, y, 0), **side("ball", half + .02, None, None)}}
    onpad = lambda k, pad: {"heel": {"prop": pad} if k == "low" else PIN}  # the heels stay where the first key put them

    # ---- glute bridge: the shoulders stay on the floor, the hips rise until the body is almost one line from the shoulders to the knees
    n = "dumbbell_feet_elevated_glute_bridge"; H = .30; BELL = [0, .05, .18]; SETUPS["b23wgt_bridge"] = {"props": box(-.225, H)}
    for k, root, nod, th, sh, y, hips in (("low", -92, 2, 74, 82, .085, .107), ("q1", -103, 5, 55, 84, .092, None), ("half", -113, 10, 34, 84, .100, None), ("top", -123, 13.8, 9, 82, .108, None)):
        key(f"{n}_{k}", {"root": {"flexion": root}, "neck": {"flexion": nod}, **{f"spine_0{i}": {"flexion": 2 + (i > 3) * (nod - 2) / 6} for i in range(1, 6)}, "thigh": {"flexion": th, "abduction": 3, "rotation": 5}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": -34 if k == "low" else -24}, **HIPHANDS}, onhips(BELL), heels(.10, H + .006, 20), hold={"upper_back": fl, **onpad(k, "pad")}, setup="b23wgt_bridge" if k == "low" else None, spots={**HIPMID, "chest": ["spine_05", [0, 0, 0]], "blades": ["spine_05", [0, .09, -.10]]}, points={"chest": [0, y, None], "blades": [None, None, -.985], **side("knee", .11, None, None), **({"hipmid": [0, hips, None]} if hips else {})}, within={"thigh": 30, "shin": 30, "foot": 25}, spread=.02)
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.75, "top"), (2.5, "top"), (3.1, "half", 1), (3.5, "q1", 1), (4.1, "low")], 2.1, [{"joint": "pelvis", "at": BELL, "axis": [1, 0, 0]}], setup="b23wgt_bridge")

    # ---- hip thrust: the shoulder blades on the edge of one bench, the heels on a low box
    n = "dumbbell_heels_elevated_hip_thrust"; H = .38; LOW = .20; BELL = [0, .035, .20]; SETUPS["b23wgt_thrust"] = {"props": across(-1.18, H) + box(-.13, LOW, "pad_2")}
    for k, root, neck, th, sh, y, z in (("low", -61, 7, 86, 106, .405, -.835), ("q1", -69, 9, 72, 104, .385, -.855), ("half", -79, 12, 52, 101, .365, -.88), ("top", -93, 14, 25, 98, .367, -.865)):
        key(f"{n}_{k}", {"root": {"flexion": root}, "neck": {"flexion": neck}, "thigh": {"flexion": th, "abduction": 2, "rotation": 4}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": 0}, **HIPHANDS}, onhips(BELL, .19, .028), heels(.11, LOW + .006, 20), hold=onpad(k, "pad_2"), setup="b23wgt_thrust" if k == "low" else None, points={"back_spot": [0, y, z], **side("knee", .12, None, None)}, within={"thigh": 30, "shin": 30, "foot": 25}, spread=.02)
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.8, "top"), (2.6, "top"), (3.2, "half", 1), (3.6, "q1", 1), (4.2, "low")], 2.2, [{"joint": "pelvis", "at": BELL, "axis": [1, 0, 0]}], setup="b23wgt_thrust")

    # ======== squat to a bench: a dumbbell at each side; the hips go back and down until they touch the bench, and up again
    n = "dumbbell_squat_to_bench"; TOP = .43; HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}; SETUPS["b23wgt_squat"] = {"props": across(-.33, TOP, .30)}
    for k, lean, hip, knee, w, (th, sh, ft, ab), com in (("stand", 1, None, None, .24, (5, 4, 2, 10), .07), ("q1", 9, .765, (.50, -1.7, 1), .30, (36, 42, 14, 14), .06), ("half", 17, .685, (.43, -1, 1), .33, (62, 66, 18, 18), .05), ("q3", 26, .605, (.36, -.50, 1), .34, (84, 86, 22, 20), .045), ("touch", 31, .532, (.35, -.15, 1), .34, (102, 100, 25, 20), .035)):
        key(f"{n}_{k}", {"root": {"flexion": lean}, "neck": {"flexion": -lean / 3}, "thigh": {"flexion": th, "abduction": ab, "rotation": 17}, "shin": {"flexion": sh, "rotation": -12 if knee else 0}, "foot": {"dorsiflexion": ft}, **arm(lean + 2, 8, 0, 5, -85, -6)}, held([w, -1, .0], [w - .05, -1, .08], [-1, 0, 0], [0, 0, -1]), setup="b23wgt_squat",
            free={**LEGS3B, "root": ["flexion"]}, spread=.03, bones=50, soles=40, palms=20, margin=5, within={"root": 6, "forearm": 6, "thigh": 40, "shin": 40, "foot": 30}, spots=HIPS, faces={"sole_r": [0, 1, -.0145], "sole_l": [0, 1, -.0145]}, points={**side("heel", .1465, 0, 0), **side("ball", .2135, 0, None), **(side("hip", None, hip, None) if hip else {})}, bone={**(both("thigh", "shin", knee) if knee else {}), **line(lean)}, com=[None, com], weigh=5)
    run(n, [(0, "stand"), (.3, "stand"), (.8, "q1", 1), (1.25, "half", 1), (1.7, "q3", 1), (2.3, "touch"), (2.8, "touch"), (3.3, "q3", 1), (3.65, "half", 1), (4.0, "q1", 1), (4.5, "stand")], 2.55, setup="b23wgt_squat")

    # ======== raises
    # ---- rear raise with the right arm: on the left side along a flat bench, hips and knees bent, the head on the left arm; the straight right arm goes from in front of the chest up until it points at the ceiling
    n = "dumbbell_lying_one_arm_rear_lateral_raise"; bench("b23wgt_side", -1.05, 1.45, .44, .36, .10); PLACES["b23wgt_side"] = {"region": ["pelvis", "spine_03", "spine_04", "scapula_l", "upper_arm_l", "thigh_l"]}
    SIDEWAYS = {"root": {"rotation": 90, "flexion": -90}, "neck": {"side_bend": 6}, "thigh_l": {"flexion": 36, "abduction": 7}, "shin_l": {"flexion": 58}, "thigh_r": {"flexion": 34, "abduction": -16}, "shin_r": {"flexion": 58}, "foot": {"dorsiflexion": -12}, **one(arm(135, 20, 10, 120, -85), "l")}
    for k, pro, a, off in (("low", 8, arm(85, -8, 0, 12, -80), -12), ("q1", 3, arm(75, 16, 0, 12, -74), 14), ("half", -2, arm(55, 40, 0, 12, -66), 40), ("q3", -7, arm(32, 62, 0, 12, -52), 64), ("top", -12, arm(6, 84, 0, 12, -40), 85)):  # off = how far the arm is above level, in front of the chest
        c, d = cos(radians(off)), sin(radians(off)); e, f = cos(radians(off - 12)), sin(radians(off - 12)); g = held([-c, d, .08], [-e, f, .04], [-f, -e, 0], [0, 0, 1], "r")
        g["bone"] |= {"upper_arm_l>forearm_l": [.60, -.06, -.80], "forearm_l>hand_l": [-.97, .06, .05], "thigh_l>shin_l": [.247, -.065, .342], "shin_l>foot_l": [-.151, -.01, .368], "thigh_r>shin_r": [.24, -.135, .34], "shin_r>foot_r": [-.151, -.015, .368], "foot_l>toes_l": [.061, -.015, .10], "foot_r>toes_r": [.061, -.025, .10]}; g["free"] = {**g["free"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
        key(f"{n}_{k}", {**fingers("r", GRIP), **fingers("l", FLAT), **SIDEWAYS, **one(a, "r"), "scapula_r": {"protraction": pro}}, g, base=None, hold={"b23wgt_side": {"prop": "pad"}}, setup="b23wgt_side", even=False, within={"hand": 20}, palms=10)
    run(n, [(0, "low"), (.3, "low"), (.65, "q1", 1), (.95, "half", 1), (1.25, "q3", 1), (1.6, "top"), (2.1, "top"), (2.6, "q3", 1), (3.0, "half", 1), (3.35, "q1", 1), (3.8, "low")], 1.85, ["r"], setup="b23wgt_side")

    # ---- full side raise, seated: out to the sides and on up until the dumbbells are over the head; the palms turn from down to forward on the way
    n = "dumbbell_seated_full_lateral_raise"; UPRIGHT = {"root": {"flexion": 1}, "thigh": {"flexion": 86, "abduction": 5, "rotation": 4}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}}
    for k, a, ua, fa, palm, bar in (("low", arm(2, 8, 2, 10, -85, -6), [.31, -1, .0], [.28, -1, .10], [-1, 0, 0], [0, 0, -1]), ("q1", arm(8, 45, 0, 12, -100), [.76, -.62, .10], [.73, -.66, .18], [-.68, -.72, .1], [.0, -.1, -1]), ("level", arm(12, 86, 25, 12, -130), [1, .0, .14], [1, .0, .22], [-.1, -.85, .5], [.15, -.5, -.85]),
                                    ("high", arm(20, 125, 50, 10, -145), [.72, .70, .10], [.66, .74, .12], [.24, -.24, .94], [.67, -.67, -.34]), ("top", arm(30, 160, 65, 6, -150), [.26, 1, .02], [.16, 1, .02], [0, 0, 1], [1, -.1, 0])):
        key(f"{n}_{k}", {**UPRIGHT, **a}, held(ua, fa, palm, bar), hold=SIT, setup="b11sit_flat", within={"forearm": 8})
    run(n, [(0, "low"), (.3, "low"), (.85, "q1", 1), (1.35, "level", 1), (1.85, "high", 1), (2.4, "top"), (2.8, "top"), (3.45, "high", 1), (4.05, "level", 1), (4.65, "q1", 1), (5.3, "low")], 2.6, setup="b11sit_flat")

    # ---- incline fly with a turn: palms up with the arms out; on the way up the thumbs turn in, until the palms face the feet
    n = "incline_fly_with_twist"; bench("b23wgt_fly", -.525, .35, .42, .34); SLOPED = {**{k: v for k, v in P["incline_low"]["angles"].items() if k in ("shin", "foot")}, "neck": {"flexion": 3}, "root": {"flexion": -70}, "thigh": {"flexion": 22, "abduction": 14, "rotation": 1.5}}
    for k, pro, a, ua, fa, turn in (("low", -8, arm(85, 85, -60, 24, 5), [1, -.03, .0], [.93, .37, .0], 0), ("q1", -5, arm(105, 65, -55, 24, -20), [.92, .34, .02], [.72, .69, -.02], -18), ("half", -2, arm(125, 45, -45, 24, -50), [.72, .68, .05], [.45, .88, -.05], -40), ("q3", 1, arm(136, 18, -25, 24, -90), [.44, .9, .05], [.14, .97, -.08], -62), ("top", 4, arm(145, -4, 0, 24, -125), [.21, 1, .03], [-.03, 1, -.10], -80)):  # turn = the thumbs come towards each other
        q = (fa[0] ** 2 + fa[1] ** 2) ** .5; N = [-fa[1] / q, fa[0] / q, 0]; c, s = cos(radians(turn)), sin(radians(turn))
        key(f"{n}_{k}", {**SLOPED, "scapula": {"protraction": pro}, **a}, held(ua, fa, [c * N[0], c * N[1], -s], [s * N[0], s * N[1], c]), hold=SIT, setup="b23wgt_fly", within={"hand": 16})
    run(n, [(0, "top"), (.3, "top"), (.75, "q3", 1), (1.1, "half", 1), (1.5, "q1", 1), (2.0, "low"), (2.35, "low"), (2.85, "q1", 1), (3.25, "half", 1), (3.65, "q3", 1), (4.2, "top")], 2.2, setup="b23wgt_fly", slopes=[{**LEAN[0], "tilt": -30}])

    # ======== arms
    # ---- inner curl: the elbows stay at the ribs, the forearms go up and out to the sides; the palms turn up on the way
    n = "standing_inner_biceps_curl"
    for k, out, bend, turn, a in (("low", 8, 8, 90, arm(2, 5, 0, 8, -85, -6)), ("q1", 38, 46, 48, arm(0, 7, 28, 44, -50, -4)), ("half", 52, 88, 12, arm(0, 8, 46, 86, -20)), ("top", 56, 128, 0, arm(2, 8, 52, 122, -10, -6))):
        o, b, t = map(radians, (out, bend, turn)); h = [sin(o), 0, cos(o)]; S = [h[0] * cos(b), sin(b), h[2] * cos(b)]; N = [-cos(o), 0, sin(o)]
        key(f"{n}_{k}", {**LEGS, **a}, held([.23, -1, .0], [h[0] * sin(b) + .02, -cos(b), h[2] * sin(b)] if k != "low" else [.20, -1, .10], [cos(t) * p + sin(t) * q for p, q in zip(S, N)], [cos(t) * q - sin(t) * p for p, q in zip(S, N)]), within={"hand": 20})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.25, "half", 1), (1.8, "top"), (2.2, "top"), (2.95, "half", 1), (3.5, "q1", 1), (4.1, "low")], 2.0)

    # ---- triceps extension seated and bent over: the upper arms level beside the trunk, both elbows straighten
    n = "seated_bent_over_two_arm_triceps_extension"; bench("b23wgt_bent", .27, 1.10, .48, .28); BENT = {"root": {"flexion": 67}, "spine": {"flexion": 0}, "neck": {"flexion": -7}, "thigh": {"flexion": 132, "abduction": 1, "rotation": 0}, "shin": {"flexion": 57}, "foot": {"dorsiflexion": -10}}
    for k, bend, out in (("low", 90, .14), ("q1", 62, .17), ("half", 36, .20), ("top", 0, .25)):
        b = radians(bend); key(f"{n}_{k}", {**BENT, "scapula": {"protraction": -6}, **arm(-24, 10, 0, bend, -85)}, held([.25, .02, -1], [out, -sin(b), -cos(b)], [-1, 0, 0], [0, cos(b), -sin(b)]), hold=SIT, setup="b23wgt_bent", within={"hand": 20, "forearm": 6 if k == "top" else 25})
    run(n, [(0, "low"), (.3, "low"), (.65, "q1", 1), (.95, "half", 1), (1.4, "top"), (2.1, "top"), (2.65, "half", 1), (3.05, "q1", 1), (3.5, "low")], 1.75, setup="b23wgt_bent")

    # ---- wrist curl, palms down: kneeling at the side of a bench, the forearms across it, the hands past its far edge; only the wrists move
    n = "wrist_curl_over_bench_palms_down"; TOP = .43; W = .20; SETUPS["b23wgt_wrist"] = {"props": across(.725, TOP, .20)}; LOWLEG = {"knee": fl, "toes": fl}
    for k, bend, sup, dev in (("low", 43, -157, -15), ("half", -1, -166, -12), ("top", -44, -166, -14)):
        key(f"{n}_{k}", {"root": {"flexion": 16}, "neck": {"flexion": 4}, "thigh": {"flexion": 79, "abduction": 3}, "shin": {"flexion": 150}, "foot": {"dorsiflexion": -56}, "toes": {"extension": -32}, **arm(14, 2, 0, 88, sup, dev, bend)}, hold=LOWLEG, setup="b23wgt_wrist", spread=.005, bones=40,
            free={"root": ["flexion"], "thigh": ["flexion", "abduction"], "shin": ["flexion"], "upper_arm": ["flexion", "abduction", "rotation"], "forearm": ["flexion"]}, within={"root": 6}, spots={**HIPMID, "elbow_r": ["forearm_r", [0, 0, 0]], "elbow_l": ["forearm_l", [0, 0, 0]], "wrist_r": ["hand_r", [0, 0, 0]], "wrist_l": ["hand_l", [0, 0, 0]]},
            points={**side("elbow", W, TOP + .045, .055), **side("wrist", W + .01, TOP + .035, None), **side("knee", .10, 0, None), "hipmid": [0, None, -.21]}, bone=line(16))
    run(n, [(0, "low"), (.3, "low"), (.9, "half", 1), (1.5, "top"), (2.0, "top"), (2.8, "half", 1), (3.6, "low")], 1.75, setup="b23wgt_wrist")

    # ======== barbell
    def toward(ua=None, fa=None, palm=None):  # where upper arm, forearm and palm point
        return {"free": dict(ARMS), "bone": {**(both("upper_arm", "forearm", ua) if ua else {}), **(both("forearm", "hand", fa) if fa else {})}, "faces": {"palm_face": [-palm[0], *palm[1:]], "palm_face_l": list(palm)} if palm else {}}
    def onbar(half, on=None, at=(None, None)):  # both hands on one bar, overhand; on = [joint, place in its frame] of the bar's middle
        g = {"free": dict(ARMS), "spots": dict(HUBS), "meet": both("bar", "hub", [.2, 0, 0])}
        if on: g["spots"]["rest"] = list(on); g["meet"] |= {"hub_r>rest": [-half, 0, 0], "hub_l>rest": [half, 0, 0]}
        else: g["points"] = side("hub", half, *at)
        return g
    def feet(half, out, tip, com, thigh=None, heel=0):  # both feet on the floor, turned out, the heels `heel` metres up, the trunk tipped forward
        d = (.137 ** 2 - heel ** 2) ** .5; o = radians(out)
        g = {"free": {**LEGS3B, "root": ["flexion"], **({"toes": ["extension"]} if heel else {})}, "soles": 40, "bones": 60, "com": [None, com], "spots": dict(HIPMID), "faces": dict(TOESUP) if heel else dict(SOLES), "bone": {**line(tip), **(both("thigh", "shin", thigh) if thigh else {})},
             "points": {**side("heel", half + (.137 - d) * sin(o), heel, (.137 - d) * cos(o)), **side("ball", half + .137 * sin(o), 0, .137 * cos(o))}}
        again = {f"{q}_{x}{i}": o for x in "rl" for q, o in (("heel", [f"foot_{x}", [.0056 if x == "r" else -.0056, -.0592, -.0243]]), ("ball", [f"toes_{x}", [0, -.014, 0]])) for i in (1, 2)}  # every heel and ball counts three times
        return {**g, "spots": {**g["spots"], **again}, "points": {**g["points"], **{q: g["points"][q[:-1]] for q in again}}}
    def take(n, old, *ks, **names):
        """Poses of an older figure under the name of a new one."""
        every = {**{k: k for k in ks}, **names}; at = {was: k for k, was in every.items()}
        for k, was in every.items():
            P[f"{n}_{k}"], g = deepcopy(P[f"{old}_{was}"]), deepcopy(G[f"{old}_{was}"]); G[f"{n}_{k}"] = g
            for w in ("same", "mirror"):
                if w in g: g[w] = f"{n}_{at.get(g[w][len(old) + 1:], g[w][len(old) + 1:])}"
    TOES = {"ball": PIN}; DOWNED = {"heel": PIN, "ball": PIN}; lifted = lambda e, *a: {"scapula": {"elevation": e}, **arm(*a)}
    def lift(k, wide, stance, tip, leg, arms, on=None, ua=None, heel=0, com=.09, line=None, twist=None, toes=False, **more):
        tw = twist if twist is not None else -14 * min(1, max(0, (leg[1] - 8) / 24))
        key(k, {"root": {"flexion": tip}, "neck": {"flexion": -tip / 5}, "thigh": {"flexion": leg[0], "abduction": leg[3], "rotation": leg[4]}, "shin": {"flexion": leg[1], "rotation": tw}, "foot": {"dorsiflexion": leg[2]}, **arms}, onbar(wide, on=["spine_05", [0, *on]]) if on else {}, toward(ua) if ua else {}, feet(*stance, tip, com, line, heel), hold=TOES if heel or toes else DOWNED, **{"palms": 8, "weigh": 3, "within": {"root": 2, "forearm": 30, "shin": 25, "hand": 30, "radius": 30}, **more})

    def peel(n, out):  # a pose between the last one with flat feet and the first one on the toes; the bar stays `out` metres further in front of the thighs
        a, b = P[f"{n}_let"], P[f"{n}_rise"]; c = P[f"{n}_peel"] = deepcopy(b); c["angles"] = {j: {x: (v + a["angles"].get(j, {}).get(x, 0)) / 2 for x, v in q.items()} for j, q in b["angles"].items()}
        g = G[f"{n}_peel"] = deepcopy(G[f"{n}_rise"]); u = G[f"{n}_let"]
        for k, v in g["points"].items(): g["points"][k] = [None if p is None else (p + q) / 2 for p, q in zip(v, u["points"][k])]
        for d in ("bone", "faces"): g[d] = {k: [(p + q) / 2 for p, q in zip(v, u.get(d, {}).get(k, v))] for k, v in g.get(d, {}).items()}
        for k in ("let", "peel", "rise", "ext"):
            for h in ("hub_r", "hub_l"): G[f"{n}_{k}"]["points"][h][2] += out

    # ---- muscle snatch: the pull of the power snatch; then the knees stay straight while the forearms turn up round the high elbows and the arms press the bar out
    n, old = "barbell_muscle_snatch", "barbell_power_snatch"; take(n, old, *dict.fromkeys(k[len(old) + 1:] for _, k, *_ in C[old]["keys"] if k[len(old) + 1:] not in ("t1", "t2", "t3", "t4", "catch", "25", "h3", "high")))
    FLATFEET, RAISED = (.152, 13.5), (.145, 16)
    lift(n + "_high", .37, RAISED, -1, (0, 6, -18, 8, 9), lifted(18, 40, 72, -88, 84, -95, 10, 8), on=(-.13, .195), ua=[.9, .12, .22], heel=.045, com=.12); lift(n + "_h3", .37, RAISED, 0, (3, 6, -6, 8, 9), lifted(16, 28, 82, -48, 92, -107, 8, 2), on=(-.04, .215), ua=[.95, .17, .08], heel=.020, com=.105)
    WIDE = .418; LOWER = {"low": 65, "q1": 63, "knee": 53}; SHIFT = {"h1": .03, "high": .015, "d1": .02, "t3s": -.015, "t4s": -.03}  # a wider grip than the power snatch: the bar hangs higher, and the trunk tips a little further at the floor
    for k, g in ((k[len(n) + 1:], g) for k, g in G.items() if k.startswith(n + "_")):
        for x, m in (("r", -1), ("l", 1)):
            if f"hub_{x}" in g.get("points", {}): g["points"][f"hub_{x}"] = [m * WIDE, *g["points"][f"hub_{x}"][1:]]
            if f"hub_{x}>rest" in g.get("meet", {}): g["meet"][f"hub_{x}>rest"] = [m * WIDE, *g["meet"][f"hub_{x}>rest"][1:]]
        if k in SHIFT: g["spots"]["rest"] = [g["spots"]["rest"][0], [0, g["spots"]["rest"][1][1] + SHIFT[k], g["spots"]["rest"][1][2]]]
        if k in ("low", "q1", "knee", "p1", "p2", "let", "rise", "ext", "dlow", "stand"): g["free"] = {**g["free"], "forearm": []}; P[f"{n}_{k}"]["angles"]["forearm"] = {"flexion": 1 if k == "stand" else 4.5}
        if k in LOWER: g["bone"].update(line(LOWER[k])); g["within"] = {**g.get("within", {}), "root": 6}
    keys = [(t, k[len(old) + 1:], *w) for t, k, *w in C[old]["keys"]]; i = next(i for i, q in enumerate(keys) if q[1] == "h3"); j = next(i for i, q in enumerate(keys) if q[1] == "stand"); a = keys[i - 2][0]; t0 = keys[j + 1][0]
    up = [(a + .11, "high", 1), (a + .22, "h3", 1), (a + .35, "t1s", 1), (a + .49, "t2s", 1), (a + .65, "t3s", 1), (a + .84, "t4s", 1), (a + 1.2, "stand"), (a + 1.8, "stand")]
    for k in ("dlow", "p2"):
        for h in ("hub_r", "hub_l"): G[f"{n}_{k}"]["points"][h][2] += .012
    peel(n, .014); run(n, calm([*keys[:i - 1], *up, *((t - t0 + a + 1.8, k, *w) for t, k, *w in keys[j + 2:])]), a + 1.6, ("bar",), nopin=True)

    # ---- clean and press: the clean from the floor, caught with the thighs well above level; then from the shoulders to straight arms with still legs
    n, old = "barbell_clean_and_press", "barbell_clean_and_jerk"; every = [(t, k[len(old) + 1:], *w) for t, k, *w in C[old]["keys"]]; ST = (.125, 14); SET = (.119, 18.4)
    take(n, old, "low", "low0", "q1", "q10", "knee", "p1", "let", "rise", "ext", "high", "stand", "d2", "dm", "d1", "dh2", "dhigh", "dlow"); take(n, "split_jerk", **{f"j_{k}": k for k in ("rack", "end", "top", "d1", "d2", "d3", "d35", "d4")})
    RACKED = {**arm(68.5, 4.4, 51.6, 123.4, -119, -5.4, -110), "scapula": {"protraction": 16, "elevation": 10}}; LOOSE = {"root": 2, "upper_arm": 30, "forearm": 20, "hand": 30, "radius": 30, "shin": 25}
    T1 = ({"scapula": {"elevation": 12, "protraction": 0}, **arm(5, 56, -25, 100, -95, 2, -10)}, (0, .245), [.83, -.55, -.15]); TM = ({"scapula": {"elevation": 10, "protraction": 5}, **arm(28, 38, 15, 118, -115, -3, -50)}, (.105, .20), [.62, -.76, .25]); T2 = ({"scapula": {"elevation": 10, "protraction": 12}, **arm(55, 18, 35, 122, -120, -5, -90)}, (.165, .125), [.34, -.60, .72])
    for k, tip, hips, knee in (("low", 55, .535, .207), ("q1", 53, .62, .190), ("knee", 46, None, None)):  # the trunk more upright at the floor than in the clean and jerk, the hips lower
        g = G[f"{n}_{k}"]; g["bone"] = {**g.get("bone", {}), **line(tip)}; g["within"] = {**g.get("within", {}), "root": 14}
        if hips: g["points"]["hipmid"] = [0, hips, None]
        for x in "rl" if knee else "":
            if f"knee_{x}" in g["points"]: g["points"][f"knee_{x}"][2] = knee
    lift(n + "_h2", .255, SET, 0, (14, 24, 2, 7, 10), lifted(14, 34, 54, -80, 100, -90, 16, 6), on=(-.12, .20), heel=.020, com=.115)
    for k, (a, on, ua), tip, leg, way in (("t1", T1, 3, (22, 31, 7, 8, 11), [.60, -3.2, 1]), ("tm", TM, 5, (31, 38, 11, 10, 12), [.62, -2.4, 1]), ("t2", T2, 7, (38, 44, 14, 11, 14), [.55, -2.0, 1])): lift(f"{n}_{k}", .255, ST, tip, leg, a, on=on, ua=ua, line=way, margin=7, bones=30, toes=k == "t1", within=LOOSE)
    for k, tip, leg, way in (("catch", 9, (47, 52, 18, 13, 15), [.50, -1.5, 1]), ("25", 5, (26, 28, 11, 9, 12), [.56, -3.2, 1])): lift(f"{n}_{k}", .255, ST, tip, leg, RACKED, line=way, com=.095, margin=3, within={"root": 1})
    i = next(i for i, q in enumerate(every) if q[1] == "h2"); t = every[i][0]; keys = [*every[:i + 1], (t + .13, "t1", 1), (t + .26, "tm", 1), (t + .39, "t2", 1), (t + .62, "catch"), (t + .86, "catch"), (t + 1.2, "25", 1), (t + 1.6, "stand"), (t + 2.1, "j_rack"), (t + 2.5, "j_rack")]; t += 2.5
    for d, k, *w in ((.3, "j_d1", 1), (.22, "j_d2", 1), (.22, "j_d3", 1), (.14, "j_d35", 1), (.16, "j_d4", 1), (.45, "j_top"), (.7, "j_top"), (.45, "j_d4", 1), (.18, "j_d35", 1), (.17, "j_d3", 1), (.27, "j_d2", 1), (.28, "j_d1", 1), (.45, "j_end"), (.35, "j_end")): t += d; keys.append((t, k, *w))
    last = max(i for i, q in enumerate(every) if q[1] == "d2"); back = every[last - 1][0]; keys += [(q[0] - back + t, *q[1:]) for q in every[last:]]
    peel(n, .012); run(n, calm(keys), t - 2.4, ("bar",), nopin=True)
