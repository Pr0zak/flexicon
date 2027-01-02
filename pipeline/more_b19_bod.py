"""Body weight: standing hip abduction, jump squat, step-up with knee raise, reverse lunge with a turn, tuck crunch, scissor kick, Pilates swan, Y and T raise face down, oblique crunch on a sloped bench."""
from copy import deepcopy
from math import cos, radians, sin
import more_b13_bod, more_b17_ket, more_b3_move

def add(L):
    for m in (more_b13_bod, more_b17_ket, more_b3_move): m.add(L)  # figures here start from poses and places in these files; written twice, they come out the same
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, back, NOD = (L[k] for k in ("pose", "clip", "back", "NOD"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, fl, S, PALMS = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "fl", "S", "PALMS")); PIN = {"pin": True}; DOWN = [0, -1, 0]
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}; SOLES = {"sole_r": UP, "sole_l": UP}; TOES = {"toes_r": UP, "toes_l": UP}; IN = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    CREST = {"crest_r": ["pelvis", [-.141, .075, .03]], "crest_l": ["pelvis", [.141, .075, .03]]}; AKIMBO = {"upper_arm": {"flexion": -20, "abduction": 42, "rotation": -20}, "forearm": {"flexion": 85}, "radius": {"supination": -90}, "hand": {"flexion": -40}}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}  # a direction for both sides, x away from the middle
    palms = lambda v: {"palm_face": [-v[0], *v[1:]], "palm_face_l": list(v)}
    one = lambda d, x: {f"{k}_{x}": v for k, v in d.items()}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    leg = lambda a, b, c, t=0, ab=1, rot=4, turn=0: {"thigh": {"flexion": a, "abduction": ab, "rotation": rot}, "shin": {"flexion": b, "rotation": turn}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    box = lambda i, at, size, edge=.005, finish="steel": {"id": i, "kind": "box", "at": at, "size": size, "finish": finish, "edge": edge}
    line = lambda deg: {"spine_01>neck_01": [0, cos(radians(deg)), sin(radians(deg))]}
    curl = lambda v, r=(0,) * 5: {f"spine_0{i + 1}": {"flexion": f, "rotation": t} for i, (f, t) in enumerate(zip(v, r))}
    def key(k, draft, hold, setup=None, **g):
        pose(k, None, {**FLAT, **draft}, hold=hold, reach=[], **({"setup": setup} if setup else {})); G[k] = {"spread": .03, "bones": 40, "limits": 1, "margin": 3, **g}
    def run(n, keys, mid, setup=None, nopin=True, **kw): clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, loop=True, **({"setup": setup} if setup else {}), **({"nopin": True} if nopin else {})); M[n].update(kw)
    def again(a, b, hold): P[a] = {**P[b], "hold": hold}; G[a] = {"same": b}

    # ======== standing
    # ---- hip abduction: on the left leg, the left hand on a rail, the right hand on the hip; the straight right leg goes out to the side, the trunk stays upright
    n = "standing_hip_abduction"; X, Y = .35, .96; STANDS = {"heel_l": PIN, "ball_l": PIN, "b7l_over_l": PIN}
    for k, a, shift, foot in (("stand", 0, 0, {"heel_r": [-.11, 0, 0], "ball_r": [-.125, 0, .137]}), ("lean", 0, .07, {"heel_r": [-.11, 0, 0], "ball_r": [-.125, 0, .137]}), ("over", 0, .085, {"heel_r": [-.11, .035, 0], "ball_r": [-.125, .04, .137]}), ("half", 20, .078, {}), ("top", 38, .078, {})):
        key(f"{n}_{k}", S({**LEGS, "root": {"flexion": 0}, "thigh_r": {"flexion": {"over": 17, "half": 7}.get(k, 2), "abduction": a + 2, "rotation": 4}, "shin_r": {"flexion": {"over": 32, "half": 12}.get(k, 3)}, "foot_r": {"dorsiflexion": {"over": 16, "half": 10}.get(k, 4)}, **one(AKIMBO, "r"),
            "upper_arm_l": {"flexion": 8, "abduction": 24, "rotation": -10}, "forearm_l": {"flexion": 40}, "radius_l": {"supination": -140}, "hand_l": {"flexion": -50}}), FEET if k == "stand" else {**STANDS, "heel_r": PIN, "ball_r": PIN} if k == "lean" else STANDS, "b13bod_rail",
            free={**ARMS, **LEGS3B, "root": ["side_bend"]}, within={"root": 3, "shin": 5, "thigh": 15, "forearm_r": 30, "hand_r": 30, "foot_r": 6}, bones=60, soles=40, palms=15, margin=4, com=[shift, .075], weigh=6, spots=CREST, meet={"flat_palm_r>crest_r": [0, 0, 0]},
            faces={"sole_l": UP, **({"sole_r": UP} if k in ("stand", "lean") else {}), "palm_face": [1, -.2, 0], "palm_face_l": DOWN}, points={"heel_l": [.07, 0, 0], "ball_l": [.085, 0, .137], "flat_palm_l": [X, Y + .006, .14], **foot},
            bone={"hand_l>middle_01_l": [.05, -.02, 1], "upper_arm_r>forearm_r": [-.72, -.62, -.30], **line(0), **({} if k in ("stand", "lean", "over") else {"thigh_r>shin_r": [-sin(radians(a)), -cos(radians(a)), .01], "shin_r>foot_r": [-sin(radians(a)), -cos(radians(a)), -.03]})})
    again(n + "_go", n + "_stand", P[n + "_lean"]["hold"]); again(n + "_free", n + "_lean", STANDS)
    run(n, [(0, "stand"), (.3, "go"), (.7, "free"), (1.0, "over"), (1.5, "half", 1), (2.1, "top"), (3.1, "top"), (3.9, "half", 1), (4.6, "over"), (4.95, "lean"), (5.35, "go")], 2.6, "b13bod_rail")

    # ---- jump squat: down with the arms going back, up off the floor with the arms overhead, a soft landing on bent knees
    n = "jump_squat"; W, B = .128, .176; STAY = {"heel": fl, "ball_r": PIN, "ball_l": PIN}; TIPS = {"ball_r": PIN, "ball_l": PIN}; AIR = {"b3move_air_a": {"anchor": "b3move_air_b"}, "b3move_air_b": {"anchor": "b3move_air_a"}}
    flat = {**side("heel", W, .002, 0), **side("ball", B, 0, .1315)}
    def jump(k, tip, l, reach, d, hold=STAY, thigh=None, com=.08, points=flat, faces=SOLES, free={}, **more):
        key(f"{n}_{k}", {"root": {"flexion": tip}, "neck": {"flexion": -tip / 4}, **l, **arm(reach + tip, 6, 0, 8, -85)}, hold, free={**ARMS, **LEGS3B, "root": ["flexion"], **free}, even=True, soles=40, palms=12, weigh=3, com=[None, com], points=points, faces={**faces, **IN},
            within={"root": 6, "thigh": 35, "shin": 30, "foot": 20, "forearm": 6, **more.pop("within", {})}, bone={**line(tip), **both("upper_arm", "hand", d), **(both("thigh", "shin", thigh) if thigh else {})}, **more)
    jump("stand", 1, leg(4, 4, 1, ab=3, rot=8), 0, [.16, -1, .04], FEET, com=.07, within={"shin": 4}); again(n + "_go", n + "_stand", STAY)
    jump("ease", 4, leg(15, 16, 7, ab=5, rot=11, turn=-3), 2, [.16, -1, .02], thigh=[.22, -3.9, 1], com=.075); jump("dip", 8, leg(28, 30, 12, ab=8, rot=14, turn=-6), 2, [.16, -1, .0], thigh=[.26, -2.1, 1]); jump("half", 18, leg(58, 58, 20, ab=14, rot=16, turn=-12), -8, [.16, -1, -.16], thigh=[.30, -1.05, 1]); jump("low", 36, leg(98, 90, 30, ab=16, rot=16, turn=-14), -18, [.18, -1, -.30], thigh=[.33, -.34, 1], com=.065, points={**side("heel", .132, .002, 0), **side("ball", .170, 0, .1315)}); again(n + "_spring", n + "_low", TIPS)
    jump("rise", 18, leg(54, 54, 20, ab=12, rot=14, turn=-12), 20, [.16, -1, .36], TIPS, thigh=[.28, -1.2, 1], com=.10, points={**flat, **side("heel", W, .012, 0)})
    G[n + "_rise"]["margin"] = 7
    jump("drive", 7, leg(24, 30, -4, 12, ab=6, rot=10, turn=-4), 80, [.16, -.2, 1], TIPS, [.18, -2.6, 1], .13, {**side("ball", B, 0, .1315), **side("heel", W + .01, .035, None)}, TOES, {"toes": ["extension"]}, within={"toes": 15})
    jump("toe", 3, leg(13, 18, -19, 24, ab=4, rot=8, turn=-2), 110, [.15, .35, .95], TIPS, None, .145, {**side("ball", B, 0, .1315), **side("heel", W + .004, .065, None)}, TOES, {"toes": ["extension"]}, within={"toes": 15})
    jump("off", 1, leg(4, 8, -32, 34, ab=3, rot=8), 135, [.15, .8, .6], AIR, None, .15, side("ball", B, 0, .1315), TOES, {"toes": ["extension"]})
    key(n + "_high", {"root": {"flexion": 0}, "neck": {"flexion": -3}, **leg(4, 10, -38, 5, 3, 8), **arm(172, 6, 0, 6, -85)}, None, free={"thigh": ["abduction", "rotation"]}, even=True, points={**side("ball", B, None, None), **side("heel", W + .01, None, None)}); P[n + "_high"].pop("hold")  # without a hold: in the air
    jump("land", 8, leg(28, 36, 8, ab=6, rot=12, turn=-6), 115, [.25, .35, 1], thigh=[.24, -2.2, 1], com=.1645); jump("give", 20, leg(64, 68, 26, ab=14, rot=16, turn=-14), 40, [.2, -1, .8], thigh=[.30, -.92, 1], com=.09)
    again(n + "_end", n + "_stand", STAY); again(n + "_rest", n + "_stand", FEET)
    run(n, [(0, "stand"), (.3, "go"), (.5, "ease", 1), (.7, "dip", 1), (.97, "half", 1), (1.4, "low"), (1.5, "spring"), (1.74, "rise", 1), (1.84, "drive", 1), (1.89, "toe", 1), (1.94, "off", 1), (2.15, "high", 1), (2.37, "land"), (2.62, "give"), (2.9, "dip", 1), (3.1, "ease", 1), (3.35, "end"), (3.7, "rest")], 2.15)

    # ---- step-up with knee raise: the whole right foot is on a box; the right leg lifts the body, the left knee goes on up in front to hip height, and the left foot goes back to the floor
    n = "step_up_knee_raise"; H, O = .28, 0; Z = O + .33; EDGE = Z - .025; on = {"prop": "box"}; PLACES["b19bod_behind_r"] = {"joint": "foot_r", "at": [0, -.085, -.049]}
    SETUPS["b19bod_box"] = {"props": [box("box", [0, H / 2, EDGE + .20], [.70, H, .40], .01, "wood")]}; ONBOX = {"b3l_heel_r": on, "b3l_ball_r": on, "b7l_over_r": PIN, "b7l_ahead_r": PIN}
    FOOT = {"heel_l": fl, "ball_l": fl}; BALL = {"ball_l": fl}; RIGHT = {"heel_r": [-.085, H + .002, Z], "ball_r": [-.10, H, Z + .137]}; BACKTIP = {"ball_l": [.105, 0, O + .137]}; LAIN = {"heel_l": [.09, .002, O], **BACKTIP}
    def step(k, tip, r, l, hold, points, swing=(0, 8, 0, 8), flats=("sole_r",), hips=None, com=(None, None), left=None, **more):
        ra, rb, la, lb = swing; d = lambda a, x: [x * .17, -cos(radians(a)), sin(radians(a))]  # how far each arm is raised to the front, and its elbow bent
        key(f"{n}_{k}", S({"root": {"flexion": tip}, "neck": {"flexion": -tip / 3}, **one(r, "r"), **one(l, "l"), **one(arm(ra + tip, 7, 0, rb, -85), "r"), **one(arm(la + tip, 7, 0, lb, -85), "l")}), {**ONBOX, "b19bod_behind_r": {"prop": "box", "face": "back"}, **hold}, "b19bod_box", free={**ARMS, **LEGS3B, "root": ["flexion", "side_bend"], **({"toes_l": ["extension"]} if "toes_l" in flats else {})}, soles=200, palms=12, margin=4, spots=HIPMID,
            within={"root": 4, "foot": 30, "shin": 30, "thigh": 30, "forearm": 6, **more.pop("within", {})}, points={**RIGHT, **points, **({"hipmid": hips} if hips else {})}, faces={**IN, **{j: UP for j in flats}}, com=list(com), weigh=3, bone={**line(tip), "upper_arm_r>forearm_r": d(ra, -1), "upper_arm_l>forearm_l": d(la, 1), **(left or {})}, **more)
    step("low", 1, leg(70, 80, 8), leg(4, 4, 1), FOOT, LAIN, flats=("sole_r", "sole_l"), hips=[.065, None, .06], within={"shin_l": 5})
    for k, h in (("bow", BALL), ("heel", FOOT)): step(k, 5, leg(74, 84, 16), leg(0, 6, 6), h, LAIN, (2, 12, 2, 12), ("sole_r", "sole_l"), [.05, .875, .115])
    step("lean", 9, leg(78, 88, 24), leg(-3, 7, 14, 12), BALL, {**BACKTIP, "heel_l": [.09, .028, None]}, (4, 20, 8, 16), ("sole_r", "toes_l"), [-.03, .890, .205])
    step("tip", 12, leg(80, 92, 30), leg(-6, 8, 4, 30), BALL, {**BACKTIP, "heel_l": [.09, .07, None]}, (6, 30, 14, 24), ("sole_r", "toes_l"), [-.065, .915, .275])
    for k, h, y in (("off", {}, -.0035), ("set", BALL, 0), ("free", {}, .015)): step(k, 14, leg(80, 92, 32), leg(-8, 8, -24, 46), h, {"ball_l": [.105, y, O + .137], "heel_l": [.09, None, None]}, (8, 36, 18, 28), ("sole_r", "toes_l"), None, (-.068, Z + .055))
    G[n + "_set"] = {"same": n + "_off"}
    step("rise", 12, leg(52, 60, 20), leg(8, 50, -20, 10), {}, {"ball_l": [.115, .24, O + .12], "knee_l": [.125, None, None]}, (14, 50, 8, 30), hips=[None, 1.03, None], com=(-.085, Z + .06))
    step("near", 6, leg(22, 26, 8), leg(52, 84, -8), {}, {"knee_l": [.12, None, None]}, (26, 66, -4, 30), hips=[None, 1.145, None], com=(-.089, Z + .07), left={"thigh_l>shin_l": [.10, -.62, 1], "shin_l>foot_l": [0, -1, -.35]})
    step("top", 1, leg(4, 4, 1), leg(92, 92, -6), {}, {}, (36, 80, -12, 30), com=(-.091, Z + .07), left={"thigh_l>shin_l": [.03, .04, 1], "shin_l>foot_l": [0, -1, -.02]}, within={"shin_r": 4})
    out = [(0, "low"), (.3, "low"), (.55, "bow", 1), (.8, "lean", 1), (1.02, "tip", 1), (1.25, "off"), (1.32, "free"), (1.7, "rise", 1), (2.1, "near", 1), (2.6, "top")]; end, rest = 2.6, .6
    run(n, out + [(round(2 * end + rest - t, 2), {"off": "set", "bow": "heel"}.get(k, k), *w) for t, k, *w in out[::-1]][:-1], end + rest / 2, "b19bod_box", nopin=False)

    # ---- reverse lunge with a turn: the reverse lunge, the arms coming up to the front; at the bottom trunk and arms turn towards the right, front leg and back while the hips face forward
    n = "reverse_lunge_torso_rotation"; old = "reverse_lunge"; TURN = 40; bare = lambda j: j[:-2] if j[-2:] in ("_r", "_l") else j
    def turned(k, src, up, t=0):  # arms raised so far to the front, the chest turned t degrees to the right
        p, g = deepcopy(P[f"{old}_{src}"]), deepcopy(G[f"{old}_{src}"]); tip = p["angles"]["root"]["flexion"]; u, r = radians(up), radians(t); w = .16 - .10 * up / 90
        p["angles"] = {**{j: v for j, v in p["angles"].items() if bare(j) not in ARMS}, **arm(up + tip, 6 - up / 15, 0, 6, -85), **({**back(0, -t * .95), **NOD(0, -4 * t / TURN)} if t else {})}
        way = lambda x: [x * w * cos(r) - sin(u) * sin(r), -cos(u), sin(u) * cos(r) + x * w * sin(r)]
        g["bone"] = {**{j: v for j, v in g["bone"].items() if "arm" not in j}, "upper_arm_r>hand_r": way(-1), "upper_arm_l>hand_l": way(1)}; g["faces"] = {**g["faces"], "palm_face": [cos(r), 0, sin(r)], "palm_face_l": [-cos(r), 0, -sin(r)]}
        P[f"{n}_{k}"], G[f"{n}_{k}"] = p, g
    for k, up in (("stand", 0), ("go", 0), ("shift", 8), ("peel", 20), ("pass", 38), ("reach", 56), ("near", 68), ("land", 74), ("push", 74), ("q1", 80), ("half", 84), ("q3", 87), ("low", 88)): turned(k, k, up)
    turned("t1", "low", 88, TURN / 2); turned("t2", "low", 88, TURN)
    out = [(0, "stand"), (.3, "go"), (.8, "shift"), (1.05, "peel", 1), (1.35, "pass", 1), (1.65, "reach", 1), (1.92, "near", 1), (2.07, "land"), (2.32, "q1", 1), (2.57, "half", 1), (2.82, "q3", 1), (3.12, "low"), (3.3, "low"), (3.75, "t1", 1), (4.2, "t2")]; end, rest = 4.2, .6
    run(n, out + [(round(2 * end + rest - t, 2), {"stand": "go", "land": "push"}.get(k, k), *w) for t, k, *w in out[::-1]], end + rest / 2)

    # ======== lying on the back
    # ---- tuck crunch: thighs upright, shins level, the arms crossed on the chest; only the head and the upper back curl up
    n = "tuck_crunch"; HELD = {"b17ket_hips": PIN, "b17ket_loin": PIN}; CHEST = {"far_r": ["spine_05", [.075, .035, .185]], "far_l": ["spine_05", [-.075, -.02, .205]]}
    for k, root, bow, nod in (("low", -91, (1, 0, 0, 0, 0), 2), ("q1", -91, (1, 0, 2, 5, 5), 6), ("half", -91, (1, 1, 5, 9, 9), 9), ("top", -91, (1, 3, 9, 14, 14), 11)):
        a = radians(root + sum(bow)); room = lambda x, u, f: [x, u * cos(a) - f * sin(a), u * sin(a) + f * cos(a)]  # a direction of the chest (left, towards the head, to the front) in the room
        key(f"{n}_{k}", {"root": {"flexion": root}, **curl(bow), **NOD(nod), "thigh": {"flexion": 90, "abduction": -1, "rotation": 2}, "shin": {"flexion": 90}, "foot": {"dorsiflexion": -12}, **arm(40, -4, -50, 118, -120)}, {"back": fl} if k == "low" else HELD, free=dict(ARMS), spread=.02, palms=20, bones=20, within={"hand": 30, "upper_arm": 60, "forearm": 40},
            spots=CHEST, meet={"flat_palm_r>far_r": [0, 0, 0], "flat_palm_l>far_l": [0, 0, 0]}, faces=palms(room(0, 0, -1)), bone=both("upper_arm", "forearm", room(.30, -.75, .55)))
    again(n + "_go", n + "_low", HELD)
    run(n, [(0, "low"), (.3, "go"), (.7, "q1", 1), (1.1, "half", 1), (1.6, "top"), (2.6, "top"), (3.1, "half", 1), (3.5, "q1", 1), (4.1, "go")], 2.1)

    # ---- scissor kick: both straight legs at 45 degrees; they open, close and cross over each other, the right one on top, then the left
    n = "scissor_kick"
    for k, out, split in (("open", 17, 0), ("rm", 2, 7), ("r", -11, 10), ("lm", 2, -7), ("l", -11, -10)):
        key(f"{n}_{k}", S({"root": {"flexion": -90}, "neck": {"flexion": 4}, **arm(-4, 14, 0, 4, -165), "thigh_r": {"flexion": 45 + split, "abduction": out, "rotation": 0}, "thigh_l": {"flexion": 45 - split, "abduction": out, "rotation": 0}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": -38}}), {"back": fl}, free=dict(ARMS), spread=.05, palms=25, faces=PALMS, points=side("flat_palm", .27, .004, None), within={"forearm": 12})
    beat = [(.25, "open"), (.65, "{}m", 1), (1.05, "{}"), (1.15, "{}"), (1.55, "{}m", 1)]
    run(n, [(0, "open")] + [(round(t + d, 2), k.format(x)) + tuple(w) for d, x in ((0, "r"), (1.7, "l")) for t, k, *w in beat] + [(3.65, "open")], 1.1, nopin=False)

    # ---- oblique crunch on a sloped bench: the decline crunch, but the trunk turns left as it curls up, the right elbow towards the left knee
    n = "decline_oblique_crunch"; TILT = 30; EARS = {"ear_r": ["head", [-.083, .1305, -.048]], "ear_l": ["head", [.083, .1305, -.048]]}; root = -90 - TILT
    for k, bow, turn, nod, look in (("low", (0, 0, 0, 0, 0), (0,) * 5, 1, 0), ("q1", (0, 0, 1, 5, 5), (0, 0, 1, 4, 3), 5, 2), ("half", (0, 0, 3, 8, 9), (0, 1, 3, 9, 7), 7, 3), ("top", (0, 1, 5, 12, 13), (1, 3, 5, 15, 12), 8, 5)):
        a, t = radians(root + sum(bow)), radians(sum(turn)); A, U, side_ = (0, -sin(a), cos(a)), (0, cos(a), sin(a)), (1, 0, 0)
        A2 = [cos(t) * p + sin(t) * q for p, q in zip(A, side_)]; X2 = [cos(t) * q - sin(t) * p for p, q in zip(A, side_)]; way = lambda m: [m * .85 * x + .65 * f + .15 * u for x, f, u in zip(X2, A2, U)]
        key(f"{n}_{k}", {"root": {"flexion": root}, **curl(bow, turn), **NOD(nod, look), "thigh": {"flexion": 5, "abduction": 8, "rotation": 5}, "shin": {"flexion": 84}, "foot": {"dorsiflexion": 5}, "upper_arm": {"flexion": 91, "abduction": 50, "rotation": -30}, "forearm": {"flexion": 130}, "radius": {"supination": -60}, "hand": {"flexion": -12}},
            {"b17ket_hips": PIN, "b17ket_loin": PIN}, free=dict(ARMS), spread=.05, bones=20, within={"hand": 20, "upper_arm": 50, "radius": 70}, spots=EARS, meet={"fingertip_r>ear_r": [0, 0, 0], "fingertip_l>ear_l": [0, 0, 0]}, bone={"upper_arm_r>forearm_r": way(-1), "upper_arm_l>forearm_l": way(1)})
        for q in ("limits", "margin"): G[f"{n}_{k}"].pop(q)
    run(n, [(0, "low"), (.3, "low"), (.7, "q1", 1), (1.1, "half", 1), (1.65, "top"), (2.3, "top"), (2.85, "half", 1), (3.3, "q1", 1), (3.9, "low")], 1.95, nopin=False, lowest=.30, slopes=[{"tilt": TILT, "size": [.28, .07, 1.26], "on": ["pelvis", "spine_01", "spine_02", "spine_03", "spine_04", "spine_05"], "along": -.125}], pads=[["shin", [0, -.33, .087]], ["shin", [0, -.107, -.138]]])

    # ======== face down
    TIPTOP = {"belly": ["pelvis", [0, .12, .172]], **{f"toetop_{x}": [f"toes_{x}", [0, .008, .028]] for x in "rl"}}; PRONE = {"shin": {"flexion": 2}, "foot": {"dorsiflexion": -58}, "toes": {"extension": -28}}
    # ---- Y and T: the straight arms lift off the floor, thumbs up, first in a Y past the head, then level with the shoulders; chest, hips and legs stay down
    n = "prone_y_t_raise"; LAID = {"hips_front": fl, "toes": fl}
    for k, a, y, ab, rot, blade in (("y_low", 34, -.42, 142, 50, (8, 0)), ("y_mid", 34, -.18, 143, 52, (1, 0)), ("y_top", 34, .05, 144, 55, (-7, -2)), ("sweep", 60, -.34, 116, 55, (6, 0)), ("t_low", 88, -.42, 88, 60, (8, 0)), ("t_mid", 88, -.18, 88, 64, (-2, 0)), ("t_top", 88, .07, 88, 68, (-14, -2))):
        s, c = sin(radians(a)), cos(radians(a))
        key(f"{n}_{k}", {**PRONE, "root": {"flexion": 87}, **curl((-2, -2, -2, -1.6, -1.6)), "neck": {"flexion": 12}, "scapula": {"protraction": blade[0], "elevation": blade[1]}, "thigh": {"flexion": 3, "abduction": 2}, **arm(0, ab, rot, 2, -20)}, LAID, free={**ARMS, "thigh": ["flexion"]}, spots=TIPTOP, even=True, palms=30, bones=40, floor=.5, sink=3, within={"forearm": 3, "hand": 10, "thigh": 8},
            points={"belly": [0, 0, None], **side("toetop", None, .005, None)}, faces=palms([-c, 0, s]), bone=both("upper_arm", "hand", [s, y, c]))
    lift = lambda x, t: [(t, f"{x}_low"), (t + .5, f"{x}_mid", 1), (t + 1.0, f"{x}_top"), (t + 2.0, f"{x}_top"), (t + 2.6, f"{x}_mid", 1), (t + 3.2, f"{x}_low")]
    run(n, [(0, "y_low"), *lift("y", .3), (4.1, "sweep", 1), *lift("t", 4.7), (8.5, "sweep", 1), (9.1, "y_low")], 1.8, nopin=False)

    # ---- swan: face down, the palms beside the head; the arms press until they are almost straight, head, chest and belly rise in a long arch, the pubic bone and the legs stay down
    n = "pilates_swan"; PRESS = {"flat_palm": fl, "toes": fl}
    for k, root, v, th, nod, a in (("low", 88, 0, 1, 13, arm(20, 50, 0, 125, -150, 0, -75)), ("q1", 84, .28, -5, 4, arm(30, 40, 0, 100, -150, 0, -75)), ("half", 79.5, .56, -10, -2, arm(34, 20, -10, 78, -150, 0, -75)), ("q3", 75, .82, -15, -7, arm(36, 14, -15, 46, -150, 0, -72)), ("top", 70, 1, -19, -10, arm(44, 8, -20, 12, -150, 0, -68))):
        key(f"{n}_{k}", {**PRONE, "root": {"flexion": root}, **curl([-v * x for x in (12, 12, 12, 10, 10)]), "neck": {"flexion": nod}, "thigh": {"flexion": th, "abduction": -1}, **a}, PRESS, free={**ARMS, "hand": ["flexion", "deviation"], "thigh": ["flexion"], "root": ["flexion"]}, spots=TIPTOP, even=True, palms=70, bones=60, limits=3, margin=5, floor=.5, sink=3, within={"root": 4, "thigh": 8, "forearm": 40, "hand": 40, "upper_arm": 60},
            points={**side("flat_palm", .22, 0, .42), **side("toetop", None, 0, None), **side("ball", None, None, -1.111), **side("knee", None, .037, None)}, faces=PALMS, bone=both("hand", "middle_01", [.07, .06, 1]))
    run(n, [(0, "low"), (.4, "low"), (1.0, "q1", 1), (1.6, "half", 1), (2.2, "q3", 1), (3.0, "top"), (4.0, "top"), (4.8, "q3", 1), (5.4, "half", 1), (6.0, "q1", 1), (6.7, "low")], 3.5, nopin=False)

    # ======== rolling
    # ---- rolling like a ball: one rounded shape, the same numbers in every key; only its pitch changes. Between two keys the body turns about the place on its back that rolls over the floor there, so that it neither slides nor sinks
    n = "rolling_like_a_ball"; BALL = {**FLAT, **back(76), **NOD(15), "thigh": {"flexion": 122, "abduction": 4, "rotation": 6}, "shin": {"flexion": 126}, "foot": {"dorsiflexion": -25}, "scapula": {"protraction": 14}, **arm(49.55, -.04, -11.04, 65.63, -69.06, -9.93, 39.97)}
    LAST = 16; PITCH = [round(-53 - 97 * i / LAST, 3) for i in range(LAST + 1)]; STEP = 3 / 30  # the steps are even; the figure starts and ends them softly, and the places below go with where it then is
    ROLLS = ((-0.0901, -0.0354), (-0.0901, -0.0351), (-0.0901, -0.0348), (-0.071, -0.0447), (-0.0514, -0.0529), (-0.0432, -0.055), (-0.032, -0.0559), (0.0061, -0.0542), (0.0334, -0.0484), (0.1632, 0.0016), (0.2229, 0.0333), (0.2596, 0.0619), (0.2951, 0.0981), (0.3484, 0.1618), (0.3491, 0.1632), (0.349, 0.1638))
    for i, q in enumerate(ROLLS): PLACES[f"b19bod_roll_{i}"] = {"joint": "pelvis", "at": [0, *q]}
    spot = lambda i: f"b19bod_roll_{min(max(i, 0), LAST - 1)}"
    for i, pitch in enumerate(PITCH):
        for way, j in (("back", i), ("up", i - 1)): pose(f"{n}_{way}_{i}", None, {"root": {"flexion": pitch}, **BALL}, hold={spot(j): PIN}, reach=[])
    P[n + "_first"] = {**P[n + "_back_0"], "hold": {spot(0): fl}}; passing = lambda i: [1] if 0 < i < LAST else []; down = [.5 + STEP * i for i in range(LAST + 1)]; up = down[-1] + .1
    run(n, [(0, "first")] + [(round(t, 4), f"back_{i}", *passing(i)) for i, t in enumerate(down)] + [(round(up + STEP * (LAST - i), 4), f"up_{i}", *passing(i)) for i in range(LAST, -1, -1)] + [(round(up + STEP * LAST + .5, 4), "up_0")], 2.15)
