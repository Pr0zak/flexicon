"""Leg curl and tibialis raise with a dumbbell between the feet, box squat, elbow to knee, standing leg swing, seated leg pull-in."""
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, bench = (L[k] for k in ("pose", "clip", "bench"))
    FEET, FLAT, ARMS, UP, IN, fl, LEGS, S, back, NOD, LOW = (L[k] for k in ("FEET", "FLAT", "ARMS", "UP", "IN", "fl", "LEGS", "S", "back", "NOD", "LOW"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    DOWN = [0, -1, 0]; PIN = {"pin": True}; SOLES = {"sole_r": UP, "sole_l": UP}; PALMS = {"palm_face": DOWN, "palm_face_l": DOWN}
    LEG = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}; ONE = lambda x: {f"{k}_{x}": v for k, v in LEG.items()}
    HIPS = {f"hip_{x}": ["pelvis", [m * .0873, -.0435, .0419]] for x, m in (("r", -1), ("l", 1))}
    WRAP = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 38), (2, 34), (3, 20))}  # fingers over the edge of a bench
    def run(n, keys, mid, bells=(), **kw): clip(n[:-1], [(t, n + k, *w) for t, k, *w in keys], mid, bells, loop=True, **kw)

    # ---- leg curl: face down, the knees at the end of the bench, a dumbbell between the feet; only the knees bend
    n = "dumbbell_leg_curl_"; bench("b13bod_prone", 1.01, 1.22, .43, .30)
    for k, bend, foot in (("low", 6, -40), ("mid", 44, -34), ("top", 82, -26)):
        pose(n + k, "bar_grip", {"root": {"flexion": 86.1}, "neck": {"flexion": -12}, "upper_arm": {"flexion": 110, "abduction": 50, "rotation": -45}, "forearm": {"flexion": 110}, "radius": {"supination": -120},
             "thigh": {"flexion": 5.5, "abduction": -2, "rotation": -6}, "shin": {"flexion": bend, "rotation": -10}, "foot": {"dorsiflexion": foot}}, setup="b13bod_prone", hold={"belly": {"prop": "pad"}})
        e = radians(bend - foot); tread = [0, -sin(e), cos(e)]  # the soles square to the dumbbell, which stands upright in the picture from behind
        G[n + k] = {"free": {**ARMS, "thigh": ["abduction", "rotation"], "shin": ["rotation"], "foot": ["dorsiflexion", "inversion"]}, "within": {"foot": 14, "forearm": 40}, "spread": .03, "even": True, "soles": 60, "palms": 15, "bones": 20, "limits": 1, "faces": {"sole_r": tread, "sole_l": tread, "palm_face": [1, .2, 0], "palm_face_l": [-1, .2, 0]}, "bone": two("upper_arm", "forearm", .8, -.5, .5), "spots": {"mid": ["pelvis", [0, 0, 0]]},
                    "points": {**side("heel", .039, None, None), **side("ball", .051, None, None), **side("knee", .085, None, .38), **side("palm", .184, .393, 1.55), "mid": [0, .593, None]}}
    run(n, [(0, "low"), (.3, "low"), (1.0, "mid", 1), (1.7, "top"), (2.1, "top"), (3.0, "mid", 1), (3.9, "low")], 1.9, [{"joint": "foot_r", "at": [.019, .013, .07], "own": [.085, 1, 0]}], setup="b13bod_prone")

    # ---- tibialis raise: sitting along the bench with straight legs, the feet past its end, a dumbbell between them; only the ankles move
    n = "dumbbell_tibialis_raise_"; Z = -.115; bench("b13bod_long", .16 + Z, 1.16, .43, .30); TOP = .43  # Z: where the hips are
    SITS = {**WRAP, "neck": {"flexion": 4}, "scapula": {"protraction": -4}, "upper_arm": {"flexion": -22, "abduction": 8, "rotation": -20}, "forearm": {"flexion": 14}, "radius": {"supination": -120}, "hand": {"flexion": -75}}
    HANDS = {**side("flat_palm", .115, TOP + .003, -.25 + Z)}
    for k, foot in (("low", -46), ("mid", -20), ("top", 8)):
        pose(n + k, None, {**SITS, "root": {"flexion": -17}, "thigh": {"flexion": 71, "abduction": -2, "rotation": -6}, "shin": {"flexion": 1, "rotation": -10}, "foot": {"dorsiflexion": foot}}, setup="b13bod_long", hold={"seat": {"prop": "pad"}})
        G[n + k] = {"free": {**ARMS, **{j: v for j, v in LEG.items() if j != "foot"}, "foot": ["dorsiflexion", "inversion"], "shin": ["rotation"], "scapula": ["elevation"]}, "within": {"forearm": 20, "foot": 14, "scapula": 8}, "spread": .03, "even": True, "palms": 20, "bones": 25, "soles": 60, "limits": 1, "faces": {**PALMS, "sole_r": [0, sin(radians(-foot)), -cos(radians(foot))], "sole_l": [0, sin(radians(-foot)), -cos(radians(foot))]}, "spots": {**HIPS, "ank_r": ["foot_r", [0, 0, 0]], "ank_l": ["foot_l", [0, 0, 0]]},
                    "bone": two("hand", "middle_01", 1, -.08, .25), "points": {**HANDS, **side("hip", None, TOP + .087, Z), **side("ank", None, TOP + .058, None), **side("heel", .043, None, None), **side("ball", .055, None, None)}}
    run(n, [(0, "low"), (.3, "low"), (.85, "mid", 1), (1.4, "top"), (2.0, "top"), (2.8, "mid", 1), (3.6, "low")], 1.7, [{"joint": "foot_r", "at": [.016, -.09, .07], "own": [-.16, .9, .43]}], setup="b13bod_long")

    # ---- box squat: the hips go back and down until they touch a box, the trunk sits up, then leans a little and the legs push up again
    n = "box_squat_"; SETUPS["b13bod_box"] = {"props": [{"id": "seat_box", "kind": "box", "at": [0, .196, -.37], "size": [.50, .392, .40], "finish": "wood", "edge": .01}]}
    def squat(k, lean, hip, up, knee, draft, com=None):
        a = radians(up); d = [.10, -cos(a), sin(a)]; q = up / 90; th, sh, ft, ab = draft
        pose(n + k, None, {**FLAT, "root": {"flexion": lean}, "neck": {"flexion": -lean / 3}, "thigh": {"flexion": th, "abduction": ab, "rotation": 17}, "shin": {"flexion": sh, "rotation": -12 if knee else 0}, "foot": {"dorsiflexion": ft}, "upper_arm": {"flexion": up + lean, "abduction": 6}, "forearm": {"flexion": 5}, "radius": {"supination": -85 - 30 * q}}, setup="b13bod_box", hold=FEET, reach=["thigh"])
        G[n + k] = {"free": {**ARMS, **LEG, "root": ["flexion"]}, "spread": .03, "even": True, "bones": 50, "soles": 40, "palms": 20, "limits": 1, "margin": 5, "within": {"root": 6, "forearm": 6, "thigh": 40, "shin": 40, "foot": 30}, "spots": HIPS, "faces": {"sole_r": [0, 1, -.0145], "sole_l": [0, 1, -.0145], "palm_face": [1, -.9 * q, 0], "palm_face_l": [-1, -.9 * q, 0]},
                    "points": {**side("heel", .1465, 0, 0), **side("ball", .2135, 0, None), **(side("hip", None, *hip) if hip else {})}, "bone": {**(two("thigh", "shin", *knee) if knee else {}), **two("upper_arm", "forearm", *(d if up else (.2, -1, .03))), **two("forearm", "hand", *(d if up else (.18, -1, .10))), "spine_01>neck_01": [0, cos(radians(lean)), sin(radians(lean))]}, **({"com": [None, com], "weigh": 3} if com is not None else {})}
    squat("stand", 1, None, 0, None, (5, 4, 2, 10), com=.07); squat("q1", 8, (.755, None), 15, (.50, -1.7, 1), (36, 42, 14, 14), com=.06); squat("half", 16, (.665, None), 40, (.43, -1, 1), (62, 66, 18, 18), com=.045); squat("q3", 23, (.575, None), 65, (.36, -.45, 1), (84, 86, 22, 20), com=.03)
    DOWNED = (.495, None); squat("touch", 26, DOWNED, 80, (.35, -.12, 1), (100, 100, 24, 20), com=.005); squat("sit", 9, DOWNED, 75, (.35, -.12, 1), (86, 100, 24, 20)); squat("lean", 26, DOWNED, 80, (.35, -.12, 1), (100, 100, 24, 20), com=.005)
    for k in ("sit", "lean"): G[n + k] = {**G[n + k], "points": {}, "like": [n + "touch", ["hip_r", "hip_l", "heel_r", "heel_l", "ball_r", "ball_l"]]}; G[n + k].pop("com", None)
    run(n, [(0, "stand"), (.3, "stand"), (.8, "q1", 1), (1.25, "half", 1), (1.7, "q3", 1), (2.25, "touch"), (2.9, "sit"), (3.6, "sit"), (4.1, "lean"), (4.55, "q3", 1), (4.9, "half", 1), (5.25, "q1", 1), (5.8, "stand")], 3.25, setup="b13bod_box")

    # ---- elbow to knee: on the back, the right ankle on the left knee; the trunk curls up and turns, the left elbow goes towards the right knee
    n = "elbow_to_knee_"; RUMP = {"rump": ["pelvis", [-.0593, -.0258, -.0587]], "onshin": ["shin_r", [-.034, -.37, -.005]], "onthigh": ["thigh_l", [0, -.30, .068]]}; FOOT = ["heel_l", "ball_l", "knee_l", "rump"]; PLACES["b13bod_knee"] = {"joint": "shin_l", "at": [0, 0, 0]}
    TURN = (3, 4, 6, 14, 11)  # how the turn is shared out over the spine, of 38
    def curled(k, root, bend, turn, nod, hold, up=0):
        pose(n + k, None, S({**FLAT, "root": {"flexion": root}, **{f"spine_0{i + 1}": {"flexion": b, "rotation": -turn * t / 38} for i, (b, t) in enumerate(zip(bend, TURN))}, **NOD(nod, -turn / 12), "upper_arm": {"flexion": 91, "abduction": 50, "rotation": -30}, "forearm": {"flexion": 130}, "radius": {"supination": -60}, "hand": {"flexion": -12},
             "thigh_l": {"flexion": 58, "abduction": 3, "rotation": 6}, "shin_l": {"flexion": 116, "rotation": -16}, "foot_l": {"dorsiflexion": -32}, "thigh_r": {"flexion": 110, "abduction": 8, "rotation": 47}, "shin_r": {"flexion": 125, "rotation": -24}, "foot_r": {"dorsiflexion": 5}}), hold={**hold, "heel_l": fl, "ball_l": fl, "b13bod_knee": PIN})  # the knee too: on one foot the figure could roll
        a, b = radians(root + sum(bend)), radians(root + sum(bend) + 3 * nod); ax = lambda a: ([0, -sin(a), cos(a)], [0, cos(a), sin(a)])
        def way(x, f, u, a, t):  # x to the left, f to the chest's front, u to the head, for a chest turned t degrees to the right
            A, U = ax(a); c, s = cos(radians(t)), sin(radians(t)); return [x * (c if i == 0 else s * A[i]) + f * (-s if i == 0 else c * A[i]) + u * U[i] for i in range(3)]
        h = turn * 1.25
        G[n + k] = {"free": {**LEG, **ARMS}, "spread": .05, "spots": RUMP, "soles": 20, "palms": 4, "bones": 20, "within": {"hand": 20, "upper_arm": 50, "radius": 70, "thigh_r": 30, "shin_r": 16, "foot_r": 10}, "faces": {"sole_l": UP, "palm_face": way(1, 0, 0, b, h), "palm_face_l": way(-1, 0, 0, b, h)},
                    "meet": {"onshin>onthigh": [0, 0, 0], "fingertip_r>head_side_r": way(-.012, -.06, 0, b, h), "fingertip_l>head_side_l": way(.012, -.06, 0, b, h)}, "bone": {"upper_arm_r>forearm_r": way(-.85, .6, .15, a, turn), "upper_arm_l>forearm_l": way(.85 - .6 * turn / 34, .65 + .3 * turn / 34, .15 - .1 * turn / 34, a, turn), "thigh_r>shin_r": [-.10, 1, -.50]},
                    **({"points": {"heel_l": [.11, .002, 0], "ball_l": [.125, 0, None], "knee_l": [.115, None, None], "rump": [None, .001, None]}} if k == "low" else {"like": [n + "low", FOOT], "raise": {"rump": up}})}
    curled("low", -95.3, (5, 2, 0, 0, 0), 0, 2, {"body": fl}); curled("off", -97.4, (6, 3, 1, 7, 7), 8, 5, {"body": fl}); curled("mid", -99.4, (8, 4, 3, 13, 13), 20, 8, LOW, .0034); curled("top", -101.5, (11, 8, 7, 15, 15), 36, 10, LOW, .0018)
    P[n + "top"]["angles"]["scapula_l"] = {"protraction": 10}; G[n + "top"]["bone"]["upper_arm_l>forearm_l"] = [-.30, .50, .82]  # the elbow goes across to the knee
    run(n, [(0, "low"), (.3, "low"), (.7, "off", 1), (1.15, "mid", 1), (1.6, "top"), (2.1, "top"), (2.7, "mid", 1), (3.2, "off", 1), (3.8, "low")], 1.85)

    # ---- leg swing: on the left leg, the left hand on a rail; the straight right leg swings forward and back, the trunk stays upright
    n = "front_leg_raise_"; X, Y = .35, .96
    SETUPS["b13bod_rail"] = {"props": [{"id": "rail", "kind": "box", "at": [X, Y - .02, .10], "size": [.06, .04, .64], "finish": "wood", "edge": .015}, *[{"id": f"leg_{i}", "kind": "box", "at": [X, Y / 2 - .02, .10 + z], "size": [.05, Y - .04, .05], "finish": "steel", "edge": .005} for i, z in (("a", .26), ("b", -.26))], *[{"id": f"foot_{i}", "kind": "box", "at": [X + .03, .02, .10 + z], "size": [.34, .04, .06], "finish": "steel", "edge": .005} for i, z in (("a", .26), ("b", -.26))]]}
    def swing(k, a, bend, foot, shift, points=None, hold={"heel_l": fl, "ball_l": fl}):
        pose(n + k, None, S({**FLAT, **LEGS, "root": {"flexion": 0}, "thigh_r": {"flexion": a + bend / 2, "abduction": 3, "rotation": 4}, "shin_r": {"flexion": bend}, "foot_r": {"dorsiflexion": foot}, "upper_arm": {"flexion": 2, "abduction": 8}, "forearm": {"flexion": 8}, "radius": {"supination": -85},
             "upper_arm_l": {"flexion": 8, "abduction": 24, "rotation": -10}, "forearm_l": {"flexion": 40}, "radius_l": {"supination": -140}, "hand_l": {"flexion": -50}}), setup="b13bod_rail", hold=hold)
        t, s = radians(a + bend / 2), radians(a - bend / 2)
        G[n + k] = {"free": {**ARMS, **ONE("l"), **ONE("r"), **({} if points else {"foot_r": ["inversion"]}), "root": ["side_bend"], "spine_01": ["side_bend"], "spine_02": ["side_bend"], "spine_03": ["side_bend"]}, "within": {"root": 7, "spine_01": 4, "spine_02": 4, "spine_03": 4, "shin": 8, "forearm_r": 6, "foot_l": 20}, "spread": .03, "bones": 50, "soles": 40, "palms": 15, "limits": 1, "margin": 4, "faces": {"sole_l": UP, **({"sole_r": UP} if points and k == "stand" else {}), "palm_face": [1, 0, 0], "palm_face_l": DOWN},
                    "points": {"heel_l": [.07, 0, 0], "ball_l": [.085, 0, .137], "flat_palm_l": [X, Y + .003, .14], **(points or {})}, "bone": {"hand_l>middle_01_l": [.05, -.02, 1], "upper_arm_r>forearm_r": [-.2, -1, .03], "forearm_r>hand_r": [-.18, -1, .10], "spine_01>neck_01": UP, **({} if k == "stand" else {"thigh_r>shin_r": [-.05, -cos(t), sin(t)], "shin_r>foot_r": [-.03, -cos(s), sin(s)]})}, "com": [shift, .07], "weigh": 4}
    ON = {"heel_r": [-.11, 0, 0], "ball_r": [-.125, 0, .137]}
    swing("stand", 0, 4, 1, 0, ON, FEET); P[n + "go"] = {**P[n + "stand"], "hold": {"heel_l": fl, "ball_l": fl}}; G[n + "go"] = {"same": n + "stand"}
    swing("shift", 0, 12, 3, .07, {"heel_r": [-.11, .024, 0], "ball_r": [-.125, .023, .137]}); swing("pass", 1, 18, 10, .08, {"heel_r": [-.11, .035, None], "ball_r": [-.12, .035, None]}); swing("land", 0, 18, 8, .08, {"heel_r": [-.11, .035, 0], "ball_r": [-.125, .032, .137]}); swing("behind", -9, 20, 10, .08); G[n + "behind"]["points"] |= {"ball_r": [None, .05, None]}; swing("q", 24, 10, 4, .08); swing("front", 52, 6, 0, .07); swing("back", -20, 12, 4, .07)
    run(n, [(0, "stand"), (.2, "go"), (.6, "shift", 1), (.85, "land", 1), (1.15, "q", 1), (1.6, "front"), (2.0, "q", 1), (2.3, "pass", 1), (2.55, "behind", 1), (2.9, "back"), (3.25, "behind", 1), (3.5, "pass", 1), (3.8, "q", 1), (4.25, "front"), (4.7, "q", 1), (5.0, "pass", 1), (5.25, "behind", 1), (5.6, "back"), (5.95, "behind", 1), (6.3, "land"), (6.55, "shift"), (6.8, "go")], 1.55, setup="b13bod_rail")

    # ---- seated leg pull-in: at the end of a flat bench, leaning back on the hands; the knees and the trunk come together, then open again
    n = "seated_leg_pull_in_"; Z = -.508; bench("b13bod_end", -.38 + Z, .96, .43, .30)
    for k, root, bow, thigh, shin, tv, sv in (("out", -44, 15, 42, 3, (-.04, -.06, 1), (-.02, -.10, 1)), ("mid", -39, 16, 72, 56, (-.04, .55, 1), (-.02, -.40, 1)), ("in", -36, 30, 110, 112, (-.04, 1.2, 1), (-.02, -1, .55))):
        pose(n + k, None, {**{f: {"flexion": .4 * a["flexion"]} for f, a in WRAP.items()}, "root": {"flexion": -44}, "pelvis": {"flexion": root + 44}, **back(bow), **NOD(5), "upper_arm": {"flexion": {"out": -24, "mid": -36, "in": -40}[k], "abduction": 16, "rotation": -20}, "forearm": {"flexion": {"out": 50, "mid": 60, "in": 62}[k]}, "radius": {"supination": -120}, "hand": {"flexion": -70}, "thigh": {"flexion": thigh - 0, "abduction": -2}, "shin": {"flexion": shin}, "foot": {"dorsiflexion": -20}}, setup="b13bod_end", hold={"seat": {"prop": "pad"}})
        G[n + k] = {"free": {**ARMS, **{j: v for j, v in LEG.items() if j != "foot"}, "foot": ["inversion"], "scapula": ["elevation", "protraction"]}, "within": {"forearm": 50, "hand": 40, "upper_arm": 50, "scapula": 12}, "spread": .02, "even": True, "palms": 12, "bones": 30, "limits": 1, "margin": 3, "faces": PALMS, "spots": HIPS, "points": {**side("hip", None, TOP + .089, Z), **side("flat_palm", .118, TOP + .003, -.25 + Z)},
                    "bone": {**two("hand", "middle_01", 1, -.08, .6), **two("thigh", "shin", *tv), **two("shin", "foot", *sv)}}
    run(n, [(0, "out"), (.2, "out"), (.9, "mid", 1), (1.6, "in"), (2.3, "in"), (3.1, "mid", 1), (3.9, "out")], 1.95, setup="b13bod_end", nopin=True)
