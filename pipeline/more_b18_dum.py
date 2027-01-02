"""Dumbbell work: Zottman and one-arm preacher curl, seated Arnold press, goblet split squat with the rear foot on a bench, Romanian deadlift from a low platform,
farmer's walk, side plank with a side raise, one-arm lying triceps extension, see-saw press, incline hammer curl and bench press with the palms facing each other."""
from math import asin, cos, radians, sin
import more_b1_bench, more_b2_arms

def add(L):
    for m in (more_b1_bench, more_b2_arms): m.add(L)  # figures here start from poses in these files, which are read later; written twice, they come out the same
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, bench = (L[k] for k in ("pose", "clip", "bench"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, BOTH, CUP, GRIP, LIE, SIT, BACK, LEAN, fingers, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "CUP", "GRIP", "LIE", "SIT", "BACK", "LEAN", "fingers", "fl")); PIN = {"pin": True}
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    LOOSE = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 12), (2, 18), (3, 10))}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    one = lambda a, x: {f"{j}_{x}": v for j, v in a.items()}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    def aim(n, ua, fa, palm, bar, sides="rl", **more):
        """Directions with x away from the middle; bar: where the little-finger end of the handle points. The handle lies a little across the palm."""
        h = .2 / sum(v * v for v in bar) ** .5; q = sum(v * v for v in palm) ** .5; palm = [.96 * p / q + 1.4 * h * b for p, b in zip(palm, bar)]
        g = {"free": {**ARMS}, "spread": .015, "bones": 70, "palms": 12, "limits": 1, "margin": 4, "within": {"hand": 20}, "spots": dict(HUBS), "meet": {}, "faces": {}, "bone": {}, **({"even": True} if sides == "rl" else {})}
        for x in sides:
            m = -1 if x == "r" else 1; turn = lambda v: [m * v[0], *v[1:]]
            g["bone"] |= {**({f"upper_arm_{x}>forearm_{x}": turn(ua)} if ua else {}), **({f"forearm_{x}>hand_{x}": turn(fa)} if fa else {})}; g["faces"]["palm_face" if x == "r" else "palm_face_l"] = turn(palm); g["meet"][f"bar_{x}>hub_{x}"] = [h * v for v in turn(bar)]
        for k, v in more.items(): g[k] = {**g[k], **v} if isinstance(v, dict) and k in g else v
        G[n] = g
    def run(n, times, mid, bells=BOTH, setup=None, **kw): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in times], mid, bells, loop=True, **({"setup": setup} if setup else {})); M[n].update(kw)
    bend = lambda y, z: [0, -z, y]  # palms to the middle: the little-finger end of the handle when the forearm points to (y, z)

    # ---- preacher curls: seated, the backs of the upper arms on a sloped pad; only the elbows bend
    bench("b18dum_seat", .235, .36, .42, .32); DOWN = 36; c, s = cos(radians(DOWN)), sin(radians(DOWN))
    SEATED = {"root": {"flexion": 3}, "neck": {"flexion": 2}, "thigh": {"flexion": 89.5, "abduction": 14, "rotation": 6}, "shin": {"flexion": 84}, "foot": {"dorsiflexion": 2}}
    SETUPS["b18dum_seat"]["props"] += [{"id": "arm_post", "kind": "box", "at": [0, .382, .483], "size": [.05, .763, .05], "finish": "steel", "edge": .005}, {"id": "arm_base", "kind": "box", "at": [0, .02, .52], "size": [.06, .04, .46], "finish": "steel", "edge": .005}]
    # Zottman: up with the palms up, a turn at the top, down with the palms down, a turn back near the bottom
    n = "zottman_preacher_curl"
    for k, el, sup, face, x in (("low_sup", 8, -12, 1, .04), ("q1_sup", 46, -12, 1, .04), ("half_sup", 84, -12, 1, .04), ("top_sup", 124, -12, 1, .04), ("top_side", 124, -85, 0, .07), ("top_pro", 124, -150, -1, .12), ("half_pro", 84, -150, -1, .13), ("q1_pro", 46, -150, -1, .12), ("low_pro", 10, -150, -1, .12), ("low_side", 12, -85, 0, .08)):
        e = radians(el - DOWN); m = f"{n}_{k}"
        pose(m, "bar_grip", {**SEATED, "scapula": {"protraction": 14}, **arm(60, 2, 0, el, sup)}, setup="b18dum_seat", hold=SIT, reach=["thigh"])
        aim(m, [.06, -s, c], [x, sin(e), cos(e)], [0, face * cos(e), -face * sin(e)] if face else [-1, 0, 0], [-face, 0, 0] if face else bend(sin(e), cos(e)), within={"hand": 16, **({"forearm": 4} if el < 20 else {})})
    run(n, [(0, "low_sup"), (.3, "low_sup"), (.8, "q1_sup", 1), (1.2, "half_sup", 1), (1.8, "top_sup"), (2.0, "top_sup"), (2.35, "top_side", 1), (2.7, "top_pro"), (2.9, "top_pro"), (3.7, "half_pro", 1), (4.2, "q1_pro", 1), (4.9, "low_pro"), (5.1, "low_pro"), (5.45, "low_side", 1), (5.8, "low_sup")], 1.9, setup="b18dum_seat",
        slopes=[{"tilt": -DOWN, "size": [.52, .05, .22], "on": ["upper_arm_r", "upper_arm_l"], "along": .165, "press": .006, "post": False}])
    # one arm: the right upper arm on a narrow pad, the left hand on the left thigh
    n = "one_arm_preacher_curl"
    for k, el in (("low", 6), ("q1", 46), ("half", 84), ("top", 124)):
        e = radians(el - DOWN); m = f"{n}_{k}"
        pose(m, None, {**fingers("r", GRIP), **fingers("l", LOOSE), **SEATED, "scapula_r": {"protraction": 14}, **one(arm(60, 2, 0, el, -12), "r"), **one(arm(18, 12, -20, 62, -140), "l")}, setup="b18dum_seat", hold=SIT, reach=["thigh"])
        aim(m, [.06, -s, c], [.04, sin(e), cos(e)], [0, cos(e), -sin(e)], [-1, 0, 0], sides="r", within={"hand_r": 14, "hand_l": 50, **({"forearm_r": 4} if k == "low" else {})}, spots={"lap": ["thigh_l", [.01, -.25, .088]]}, meet={"flat_palm_l>lap": [0, 0, 0]}, faces={"palm_face_l": [0, -1, 0]}, bone={"hand_l>middle_01_l": [-.25, -.05, 1]})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.8, "top"), (2.1, "top"), (2.9, "half", 1), (3.4, "q1", 1), (4.1, "low")], 1.95, ["r"], setup="b18dum_seat",
        slopes=[{"tilt": -DOWN, "size": [.38, .05, .22], "on": ["upper_arm_r"], "along": .165, "press": .006, "post": False, "x": -.13}])

    # ---- seated Arnold press: the arms of the standing one, the back against the upright pad of the seated press
    n = "seated_arnold_press"; BACKED = {"root": {"flexion": -9}, "neck": {"flexion": 5}, "thigh": {"flexion": 76, "abduction": 9, "rotation": 6}, "shin": {"flexion": 86}, "foot": {"dorsiflexion": 2}}
    for k, a, ua, fa, palm, bar in (("low", arm(42, 2, 4, 132, -14), [.06, -.80, .62], [.05, 1, .10], [0, 0, -1], [-1, 0, 0]), ("q1", arm(58, 20, 20, 122, -35), [.42, -.42, .80], [.02, 1, .04], [-.7, 0, -.7], [-.7, 0, .7]), ("mid", arm(55, 50, 45, 105, -75), [.75, -.05, .62], [.0, 1, .03], [-1, 0, 0], [0, 0, 1]),
                                    ("q3", arm(45, 100, 62, 75, -115), [.72, .48, .42], [-.08, 1, .02], [-.7, 0, .7], [.7, 0, .7]), ("top", arm(30, 160, 70, 6, -150), [.18, 1, .04], [.06, 1, .0], [0, 0, 1], [1, 0, 0])):
        pose(f"{n}_{k}", "bar_grip", {**BACKED, **a}, setup="b11sit_seat", hold=SIT, reach=["thigh"]); aim(f"{n}_{k}", ua, fa, palm, bar, within={"hand": 40})
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.15, "mid", 1), (1.55, "q3", 1), (2.1, "top"), (2.5, "top"), (3.1, "q3", 1), (3.6, "mid", 1), (4.1, "q1", 1), (4.6, "low")], 2.3, setup="b11sit_seat", slopes=[{"tilt": -80, "size": [.28, .07, .66], "on": ["pelvis", *BACK], "along": .02}])

    # ---- split squat with the left foot on a bench, one upright dumbbell held against the chest: the hips stay closer to the bench than with two dumbbells, so the rear thigh hangs upright at the top and they go straight down; the toes of the rear foot rest on the bench
    n = "goblet_bulgarian_split_squat"; old = "bulgarian_split_squat"; F = .163; TOE = F - .78
    SETUPS["b18dum_split"] = {"props": [{**q, "at": list(q["at"])} for q in SETUPS["split_bench"]["props"]]}
    for k, lean, hr, kr, ar, hl, kl, al, y, z in (("top", 4, 32, 23, -5, 3, 112, -10, .85, -.03), ("q0", 5, 42, 37, 0, 1, 112, -14, .815, -.03), ("q1", 6, 54, 53, 5, -3, 114, -20, .76, -.03), ("half", 8, 72, 78, 14, -10, 117, -31, .67, -.03), ("q3", 9, 88, 98, 19, -18, 121, -41, .585, -.03), ("low", 10, 100, 109, 19, -25, 126, -50, .52, -.035)):
        m = f"{n}_{k}"
        pose(m, None, {**CUP, "root": {"flexion": lean}, "neck": {"flexion": -lean / 3}, "thigh_r": {"flexion": hr, "abduction": 1, "rotation": 4}, "shin_r": {"flexion": kr}, "foot_r": {"dorsiflexion": ar}, "thigh_l": {"flexion": hl, "abduction": 3}, "shin_l": {"flexion": kl}, "foot_l": {"dorsiflexion": al}, "toes_l": {"extension": -10}}, setup="b18dum_split", hold=P[f"{old}_{k}"]["hold"], reach=[])
        G[m] = {"free": {**ARMS, **{f"{j}_{x}": v for x in "rl" for j, v in (("thigh", ["flexion", "abduction", "rotation"]), ("shin", ["flexion", "rotation"]), ("foot", ["dorsiflexion", "inversion"]))}, "root": ["flexion"]}, "within": {"root": 4, "thigh": 30, "shin": 30, "foot_l": 14, "upper_arm": 50, "forearm": 40}, "spread": .03, "bones": 50, "palms": 40, "soles": 40, "limits": 1, "margin": 3,
                "spots": {"hips": ["thigh_r", [0, 0, 0]], "chest_r": ["spine_05", [-.085, -.03, .285]], "chest_l": ["spine_05", [.085, -.03, .285]]}, "meet": {"flat_palm_r>chest_r": [0, 0, 0], "flat_palm_l>chest_l": [0, 0, 0]}, "points": {"heel_r": [-.09, 0, F], "ball_r": [-.125, 0, None], "hips": [-.083, y, z], "ball_l": [.10, {"top": .472, "q0": .478, "q1": .483, "half": .488, "q3": .494, "low": .499}[k], TOE]},
                "faces": {"sole_r": UP, "palm_face": [.8, 1, 0], "palm_face_l": [-.8, 1, 0]}, "bone": {"upper_arm_r>forearm_r": [-.34, -1, .10], "upper_arm_l>forearm_l": [.34, -1, .10], "spine_01>neck_01": [0, 1, sin(radians(lean))]}}
    C[n] = {**C[old], "setup": "b18dum_split", "keys": [(t, n + k[len(old):], *w) for t, k, *w in C[old]["keys"]]}; M[n] = {"mid": M[old]["mid"], "bells": ["both"]}

    # ---- Romanian deadlift on a low platform: the dumbbells go down beside the legs, the platform is narrow enough to pass it on both sides
    n = "deficit_dumbbell_romanian_deadlift"; Y = .05; on = {"prop": "platform"}; ONPLAT = {"heel": on, "ball": on}; KEPT = {"heel": PIN, "ball": PIN}
    SETUPS["b18dum_plat"] = {"props": [{"id": "platform", "kind": "box", "at": [0, Y / 2, .074], "size": [.40, Y, .40], "finish": "wood", "edge": .008}]}
    for k, tip, sh, ft, com, w, z in (("top", 1, 15, 5, .085, .22, .04), ("q1", 24, 24, 3, .06, .21, -.03), ("half", 44, 32, 3, .045, .20, -.10), ("q3", 62, 37, 3, .04, .20, -.15), ("low", 80, 40, 3, .035, .20, -.19)):
        m = f"{n}_{k}"; pose(m, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 14}, "thigh": {"flexion": tip + sh - ft, "abduction": 4, "rotation": 5}, "shin": {"flexion": sh, "rotation": -10 if sh > 20 else -4}, "foot": {"dorsiflexion": ft}, **arm(tip * .95, 6, 0, 4, -85)}, hold=ONPLAT if k == "top" else KEPT, reach=["thigh"], **({"setup": "b18dum_plat"} if k == "top" else {}))
        aim(m, [w, -1, z], [w - .03, -1, z + .05], [-1, 0, 0], [0, 0, -1], free={**LEGS3B, "root": ["flexion"]}, soles=40, weigh=2, com=[None, com], within={"root": 5, "forearm": 3, "shin": 7, "hand": 20}, points={**side("heel", .11, Y, 0), **side("ball", .143, Y, .133), **side("knee", .10, None, None)}, faces={"sole_r": UP, "sole_l": UP}, bone={"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))]})
    run(n, [(0, "top"), (.3, "top"), (.9, "q1", 1), (1.4, "half", 1), (1.85, "q3", 1), (2.4, "low"), (2.8, "low"), (3.4, "q3", 1), (3.85, "half", 1), (4.3, "q1", 1), (4.9, "top")], 2.6, setup="b18dum_plat")

    # ---- farmer's walk: the steps of the kettlebell carry with a dumbbell in each hand
    n = "farmers_walk"; old = "kettlebell_farmers_carry"
    for k in [k for k in P if k.startswith(old + "_")]:
        m = n + k[len(old):]; P[m] = dict(P[k]); g = G[k]; pts = dict(g["points"]); G[m] = {**g, "points": pts, "meet": {f"bar_{x}>hub_{x}": [0, 0, -.2] for x in "rl"}, "spots": {**HUBS, **g["spots"], **{f"ankle_{x}": [f"foot_{x}", [0, 0, 0]] for x in "rl"}}}
        for x, w in (("r", -1), ("l", 1)):  # a foot that rolls over its ball keeps its direction, 10 degrees outwards: the ankle is told how far out it is
            h, b = pts[f"heel_{x}"], pts[f"ball_{x}"]
            if b[1] < .09: pts[f"ankle_{x}"] = [b[0] - w * sin(radians(10)) * .125 * cos(.395 + asin(max(-1, min(1, (h[1] - b[1]) / .137)))), None, None]
    C[n] = {**C[old], "keys": [(t, n + k[len(old):], *w) for t, k, *w in C[old]["keys"]]}; M[n] = {"mid": M[old]["mid"], "bells": BOTH}

    # ---- side plank on the left forearm: the body stays one line, the right arm rises from the hip until it points up. Written for the other side and changed over
    n = "side_plank_lateral_raise"; TILT = 75
    PLACES["b18dum_edge_l"] = {"joint": "foot_l", "at": [.0609, -.0564, .0425]}; PLACES["b18dum_arm_l"] = {"joint": "forearm_l", "at": [0, -.05, -.034], "region": ["forearm_l", "forearm_ease1_l", "radius_l", "radius_ease1_l"], "within": .06}
    def swap(k):
        if ">" in k: return ">".join(map(swap, k.split(">")))
        if k in ("palm_face", "palm_face_l"): return "palm_face_l" if k == "palm_face" else "palm_face"
        return k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    away = lambda v: [None if v[0] is None else -v[0], *v[1:]]
    ON = {"b18dum_arm_l": fl, "foot_edge_l": fl, "b18dum_edge_l": PIN}
    for k, a, line in (("low", arm(18, 0, 0, 6, -85), (.95, -.20, .30)), ("q1", arm(12, 26, 0, 6, -85), (.90, .36, .20)), ("half", arm(4, 52, 0, 6, -85), (.6, .8, .08)), ("top", arm(4, 88, 0, 6, -85), (.03, 1, .06))):
        m = f"{n}_{k}"; first = k == "low"; palm = [line[1], -line[0], 0]
        angles = {**fingers("r", FLAT), **fingers("l", GRIP), "root": {"side_bend": -TILT}, "thigh": {"flexion": 2}, "shin": {"flexion": 2}, **one(arm(0, 80, 0, 90, -80), "r"), **one(a, "l")}
        g = {"free": {"upper_arm_r": ARMS["upper_arm"], "forearm_r": ["flexion"], "radius_r": ["supination"], **one(ARMS, "l"), "root": ["flexion", "side_bend"], "spine": ["side_bend"], "thigh": ["flexion", "abduction"], "foot": ["inversion"], "scapula_r": ["elevation"]}, "spread": .05, "palms": 12, "bones": 40, "limits": .7, "margin": 3,
             "com": [None, .035], "weigh": 3, "floor": .5, "sink": 3,
             "spots": {**HUBS, "hipmid": ["pelvis", [0, 0, 0]], "elbow_r": ["forearm_r", [0, 0, 0]]}, "meet": {"bar_l>hub_l": [0, 0, -.2], "instep_l>instep_r": [.012, .078, 0]}, "soles": 30, "within": {"root": 12, "spine_01": 2, "spine_02": 3, "spine_03": 4, "spine_04": 4, "spine_05": 3, "scapula_r": 8, "thigh_r": 14, "thigh_l": 25, "forearm_l": 4, "hand_l": 20},
             "faces": {"palm_face": [1, 0, 0], "palm_face_l": palm, "sole_r": [-.9, .44, 0]}, "bone": {"forearm_r>hand_r": [0, 0, 1], "thigh_r>foot_r": [1, -.20, 0], "upper_arm_r>forearm_r": [0, -1, -.1], "upper_arm_l>forearm_l": list(line), "forearm_l>hand_l": list(line)}, "points": {"hipmid": [None, .33, None], "elbow_r": [None, .034, -.06], "foot_edge_r": [0, 0, 0]}}
        pose(m, None, {swap(j): {d: -v if j[-2:] not in ("_r", "_l") and d == "side_bend" else v for d, v in q.items()} for j, q in angles.items()}, hold=ON, reach=[])
        G[m] = {**g, **{w: {swap(j): v for j, v in g[w].items()} for w in ("free", "within")}, **{w: {swap(j): away(v) for j, v in g[w].items()} for w in ("meet", "faces", "bone", "points")}, "spots": {swap(j): [swap(o[0]), away(o[1])] for j, o in g["spots"].items()}}
    run(n, [(0, "low"), (.4, "low"), (.9, "q1", 1), (1.35, "half", 1), (2.0, "top"), (2.5, "top"), (3.4, "half", 1), (4.0, "q1", 1), (4.7, "low")], 2.25, ["r"])

    # ---- on the flat bench: one-arm triceps extension, the left hand steadies the upper arm below the elbow; and the press with the palms to each other
    FLATBENCH = dict(setup="long_bench", hold={"mid_back": {"prop": "pad"}, **FEET}, reach=["thigh"])
    n = "single_arm_skullcrusher"; WRAP = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 30), (2, 30), (3, 18))}
    for k, el, fa in (("top", 4, (.03, 1, -.10)), ("q1", 40, (.02, .78, -.64)), ("half", 82, (.01, .12, -1)), ("low", 122, (0, -.55, -.83))):
        m = f"{n}_{k}"; pose(m, None, {**fingers("r", GRIP), **fingers("l", WRAP), **LIE, **one(arm(94, -4, 0, el, -85), "r"), **one(arm(62, 0, -45, 85, -150), "l")}, **FLATBENCH)
        aim(m, [.03, 1, -.04], fa, [-1, 0, 0], bend(*fa[1:]), sides="r", within={"hand_r": 14, "hand_l": 45, **({"forearm_r": 3} if k == "top" else {})}, spots={"prop": ["upper_arm_r", [.01, -.19, -.055]]}, meet={"flat_palm_l>prop": [0, 0, 0]}, faces={"palm_face_l": [0, 0, -1]}, bone={"hand_l>middle_01_l": [-1, .25, -.1]})
    run(n, [(0, "top"), (.3, "top"), (.75, "q1", 1), (1.2, "half", 1), (1.9, "low"), (2.2, "low"), (2.8, "half", 1), (3.2, "q1", 1), (3.8, "top")], 2.05, ["r"], setup="long_bench")
    n = "neutral_grip_bench_press"
    for k, a, pro, ua, fa in (("low", arm(-34, 20, 0, 122, -85), -8, [.27, -.68, .68], [.12, 1, .04]), ("half", arm(25, 25, 0, 90, -85), -3, [.50, .32, .80], [-.38, .86, -.34]), ("top", arm(84, -2, 0, 22, -85), 4, [.24, .95, .12], [-.13, 1, -.06])):
        pose(f"{n}_{k}", "bar_grip", {**LIE, "scapula": {"protraction": pro}, **a}, **FLATBENCH); aim(f"{n}_{k}", ua, fa, [-1, 0, 0], [0, 0, 1], within={"hand": 20})
    run(n, [(0, "top"), (.3, "top"), (1.1, "half", 1), (1.9, "low"), (2.2, "low"), (2.9, "half", 1), (3.6, "top")], 2.05, setup="long_bench")

    # ---- see-saw press: one arm goes up while the other comes down, the trunk leans away from the arm that presses
    n = "see_saw_press"; SHARE = (2, 3, 3.5, 3.5, 2.5)
    REST, HALF, HIGH = (arm(30, 25, 20, 128, -75), [.48, -.84, .38], [.0, 1, .04]), (arm(70, 50, 30, 92, -75), [.72, .08, .50], [-.03, 1, .0]), (arm(165, 12, 10, 6, -85), [.10, 1, .03], [.02, 1, .0])
    for k, lean, r, l in (("low", 0, REST, REST), ("half_r", .5, HALF, REST), ("top_r", 1, HIGH, REST), ("cross", 0, HALF, HALF)):
        m = f"{n}_{k}"; pose(m, "bar_grip", {**LEGS, "thigh": {"flexion": 4, "abduction": 7, "rotation": 8}, **{f"spine_0{i + 1}": {"side_bend": v * lean} for i, v in enumerate(SHARE)}, "neck": {"side_bend": -2 * lean}, **one(r[0], "r"), **one(l[0], "l")}, hold=FEET, reach=["thigh"])
        aim(m, *r[1:], [-1, 0, 0], [0, 0, 1], sides="r", within={"hand": 20, **({"forearm_r": 3} if r is HIGH else {})}); b = G[m]; aim(m, *l[1:], [-1, 0, 0], [0, 0, 1], sides="l")
        G[m] = {**b, **{w: {**b[w], **G[m][w]} for w in ("bone", "faces", "meet")}}
    for k in ("half", "top"):
        q = P[f"{n}_{k}_r"]; P[f"{n}_{k}_l"] = {**q, "angles": {swap(j): {d: -v if d == "side_bend" and j[-2:] not in ("_r", "_l") else v for d, v in a.items()} for j, a in q["angles"].items()}}; G[f"{n}_{k}_l"] = {"mirror": f"{n}_{k}_r"}
    run(n, [(0, "low"), (.3, "low"), (.95, "half_r", 1), (1.7, "top_r"), (2.0, "top_r"), (2.95, "cross", 1), (3.9, "top_l"), (4.2, "top_l"), (4.95, "half_l", 1), (5.6, "low")], 1.85)

    # ---- incline curls: the bench of the incline press, the upper arms hang straight down and only the elbows bend. Palms to each other all the way, or half turned at the bottom and up at the top
    LAIN = {**P["incline_low"]["angles"], "root": {"flexion": -57}, **{f"spine_0{i}": {"flexion": 0} for i in (1, 2, 3)}, "neck": {"flexion": 6}, "thigh": {"flexion": 35, "abduction": 14, "rotation": 8}}; LAIN["shin"] = {**LAIN["shin"], "flexion": LAIN["shin"]["flexion"] - 9}; LAIN["foot"] = {"dorsiflexion": LAIN.get("foot", {}).get("dorsiflexion", 0) - 9}  # the lower legs upright
    for n, w, turns in (("incline_hammer_curl", .20, (-85, -85, -85, -85)), ("incline_curl", .24, (-55, -45, -25, -14))):
        for (k, a, ua, fa), sup, t in zip((("low", (-52, 9, 0, 5), [w, -1, .0], [w - .01, -1, .14]), ("q1", (-50, 9, 0, 48), [w, -1, .03], [w - .04, -.66, .75]), ("half", (-47, 10, 4, 88), [w, -1, .07], [w - .06, .08, 1]), ("top", (-42, 12, 8, 124), [w + .02, -1, .12], [.06, .74, .66])), turns, (50, 38, 15, 4)):
            t = radians(90 if "hammer" in n else t); b = bend(*fa[1:]); f = [0, fa[2], -fa[1]]; q = sum(v * v for v in f) ** .5  # palm: turned from facing the other one (90) to facing up along the forearm (0)
            pose(f"{n}_{k}", "bar_grip", {**LAIN, **arm(*a, sup)}, setup="seat", hold=SIT, reach=["thigh"])
            aim(f"{n}_{k}", ua, fa, [-sin(t), *(cos(t) * v / q for v in f[1:])], [-cos(t), *(sin(t) * v / q for v in b[1:])], within={"hand": 20, **({"forearm": 4} if k == "low" else {})})
        run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.8, "top"), (2.2, "top"), (3.0, "half", 1), (3.6, "q1", 1), (4.3, "low")], 2.0, setup="seat", slopes=[{**LEAN[0], "tilt": -43}])
