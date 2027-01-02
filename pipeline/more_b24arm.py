"""Dumbbell arm work: lying triceps extensions with the palms turned to the feet or to the head, lying curl, one-arm wrist curls, triceps kickbacks sitting and with both arms,
one-arm curl over the back of an incline bench, and the alternate curl with a turn of the palm."""
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip, bench = (L[k] for k in ("pose", "clip", "bench"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, BOTH, GRIP, LIE, SIT, fingers, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "GRIP", "LIE", "SIT", "fingers", "fl"))
    # on the bench with the back of the head resting on it; u: how far the upper back gives way, so that the head comes down to the pad
    down = lambda u: {**LIE, "shin": {"flexion": 88, "rotation": -28}, "neck": {"flexion": 1.7}, **{f"spine_0{i}": {"flexion": v * u} for i, v in ((3, -1), (4, -2.5), (5, -3.5))}}
    # the middle of each palm, and a point on the handle's line 0.2 m towards the little finger
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}
    FOUR = ("index", "middle", "ring", "little")
    LOOSE = {f"{f}_0{i}": {"flexion": v} for f in FOUR for i, v in ((1, 12), (2, 18), (3, 10))}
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
    FLATBENCH = dict(setup="long_bench", hold={"mid_back": {"prop": "pad"}, **FEET}, reach=["thigh"])

    # ---- lying triceps extensions: only the elbows bend, the handle stays across the body. way 1: palms to the feet, -1: palms to the head
    LEAN = 13; PATH = tuple((k, el, (cos(radians(t)), -sin(radians(t)))) for k, el, t in (("top", 4, 16), ("q1", 28, 57), ("half", 68, 98), ("low", 106, 134)))
    TIMES = [(0, "top"), (.3, "top"), (.75, "q1", 1), (1.2, "half", 1), (1.9, "low"), (2.2, "low"), (2.8, "half", 1), (3.2, "q1", 1), (3.8, "top")]
    n = "pronated_triceps_extension"
    for k, el, (y, z) in PATH:
        m = f"{n}_{k}"; pose(m, "bar_grip", {**down(.28), **arm(96, -2, 0, el, -165)}, **FLATBENCH)
        aim(m, [.19, 1, -.23], [.12, y, z], [0, -z, y], [1, 0, 0], within={"hand": 20, **({"forearm": 3} if k == "top" else {})})
    run(n, TIMES, 2.05, setup="long_bench")
    for n, way, sup in (("one_arm_pronated_triceps_extension", 1, -165), ("one_arm_supinated_triceps_extension", -1, -5)):
        for k, el, (y, z) in PATH:
            m = f"{n}_{k}"; pose(m, None, {**fingers("r", GRIP), **fingers("l", LOOSE), **down(.47), **one(arm(96, -2, 0, el, sup), "r"), **one(arm(55, 4, -40, 100, -40), "l")}, **FLATBENCH)
            aim(m, [.17, 1, -.345 if way > 0 else -.23], [.22 if way > 0 and k == "low" else .16 if k == "low" else .14 if way > 0 and k == "half" else .08, y, z], [0, -z * way, y * way], [way, 0, 0], sides="r", limits=2, margin=6, within={"hand_r": 20, "hand_l": 45, **({"forearm_r": 3} if k == "top" else {})}, spots={"prop": ["upper_arm_r", [.01, -.22, -.056]]}, meet={"flat_palm_l>prop": [0, 0, 0]}, faces={"palm_face_l": [-.2, 0, -1]}, bone={"hand_l>middle_01_l": [-1, .25, -.1], "upper_arm_l>forearm_l": [.15, .78, .60]})
        run(n, TIMES, 2.05, ["r"], setup="long_bench")

    # ---- lying curl: the arms hang beside the bench, pointing down to the feet; the upper arms stay there while the forearms go up and the palms turn up
    n = "lying_supine_curl"; SINK = 27
    for k, el, turn, out in (("low", 8, 0, .28), ("q1", 48, .25, .36), ("half", 88, .7, .16), ("top", 122, .75, .03)):
        e = radians(el - SINK); y, z = sin(e), cos(e); m = f"{n}_{k}"
        pose(m, "bar_grip", {**down(.66), "scapula": {"protraction": -8}, **arm(-30, 20, 0, el, -85 + 70 * turn)}, **FLATBENCH)
        aim(m, [.37, -sin(radians(SINK)), cos(radians(SINK))], [out, y, z], [turn - 1, turn * z, -turn * y], [-turn, -z * (1 - turn), y * (1 - turn)], within={"hand": 20, **({"forearm": 4} if k == "low" else {})})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.25, "half", 1), (1.9, "top"), (2.3, "top"), (3.1, "half", 1), (3.7, "q1", 1), (4.4, "low")], 2.1, setup="long_bench")

    # ---- kickback sitting on the end of a bench: the trunk far forward, the left hand on the left thigh; the right upper arm stays beside the trunk
    bench("b24arm_end", .32, 1.10, .475, .28)
    n = "seated_bent_over_triceps_extension"; BENT = {"root": {"flexion": 74}, "spine": {"flexion": 0}, "neck": {"flexion": -4}, "thigh": {"flexion": 140, "abduction": 4, "rotation": 2}, "shin": {"flexion": 58}, "foot": {"dorsiflexion": -9}}
    for k, el, fa in (("low", 76, [.12, -1, .0]), ("q1", 48, [.16, -.85, -.52]), ("half", 22, [.20, -.48, -.87]), ("top", 2, [.22, -.02, -1])):
        m = f"{n}_{k}"; pose(m, None, {**fingers("r", GRIP), **fingers("l", LOOSE), **BENT, **one(arm(-20, 12, 0, el, -85), "r"), **one(arm(20, 50, -30, 100, -140), "l")}, setup="b24arm_end", hold=SIT, reach=["thigh"])
        aim(m, [.28, .0, -1], fa, [-1, 0, 0], bend(*fa[1:]), sides="r", within={"hand_r": 20, "hand_l": 60, **({"forearm_r": 3} if k == "top" else {})}, spots={"lap": ["thigh_l", [.01, -.37, .082]]}, meet={"flat_palm_l>lap": [0, 0, 0]}, faces={"palm_face_l": [0, -1, 0]}, bone={"hand_l>middle_01_l": [-.9, -.2, .5], "upper_arm_l>forearm_l": [.72, -.12, -.68]})
    run(n, [(0, "low"), (.3, "low"), (.65, "q1", 1), (.95, "half", 1), (1.5, "top"), (2.0, "top"), (2.7, "half", 1), (3.0, "q1", 1), (3.5, "low")], 1.75, ["r"], setup="b24arm_end")

    # ---- wrist curls with the right hand, sitting as in the two-handed ones: leaning forward from the hips, the elbow end of the forearm on the thigh at the knee, the hand well past it; only the wrist moves. The left hand rests on its thigh
    bench("b24arm_seat", .17, 1.10, .38, .28)
    for n, way, hold_arm, KEYS in (("one_arm_wrist_curl", -1, (63.5, -9, 4.5, 71.5), (("low", -52, -10, 0, .0), ("half", 3, 5, -8, .0), ("top", 45, 5, -5, 0))), ("one_arm_reverse_wrist_curl", 1, (63.5, -8, 7, 72.5), (("low", 42, -164, -18, -.03), ("half", -5, -164, -20, -.03), ("top", -52, -164, -20, -.03)))):
        for k, wrist, sup, dev, yaw in KEYS:
            m = f"{n}_{k}"
            pose(m, None, {**fingers("r", GRIP), **fingers("l", LOOSE), "root": {"flexion": 38}, "spine": {"flexion": 3}, "neck": {"flexion": -2}, "scapula": {"elevation": -8, "protraction": 6}, "thigh": {"flexion": 129, "abduction": 13, "rotation": 4}, "shin": {"flexion": 90}, "foot": {"dorsiflexion": 2},
                          **one(arm(*hold_arm, sup, dev, wrist), "r"), **one(arm(10, 20, -10, 95, -140), "l")}, setup="b24arm_seat", hold=SIT, reach=["thigh"])
            G[m] = {"free": {"radius_r": ["supination"], "hand_r": ["deviation"], **one(ARMS, "l")}, "spread": .02, "limits": 3 if k == "half" else 1, "margin": 5 if k == "half" else 4, "within": {"hand_l": 60}, "palms": 12, "bones": 15, "spots": {**HUBS, "lap": ["thigh_l", [.01, -.35, .086]]},
                    "meet": {"flat_palm_l>lap": [0, 0, 0], "bar_r>hub_r": [-.197 * way, 0, yaw]}, "faces": {"palm_face_l": [0, -1, 0]}, "bone": {"hand_l>middle_01_l": [.1, -.1, 1], "upper_arm_l>forearm_l": [.42, -.62, -.50]}}
        run(n, [(0, "low"), (.3, "low"), (.9, "half", 1), (1.5, "top"), (2.0, "top"), (2.8, "half", 1), (3.6, "low")], 1.75, ["r"], setup="b24arm_seat")

    # ---- kickback with both arms: bent forward from the hips on soft knees, no support; the upper arms slope a little down and stay beside the trunk
    n = "two_arm_triceps_kickback"; TIP = 66
    for k, el, out, fa in (("low", 82, .27, [.15, -.97, .22]), ("q1", 54, .26, [.20, -.93, -.30]), ("half", 28, .22, [.18, -.73, -.64]), ("top", 2, .16, [.11, -.34, -.94])):
        m = f"{n}_{k}"; pose(m, "bar_grip", {"root": {"flexion": TIP}, "neck": {"flexion": -2}, "thigh": {"flexion": 103, "abduction": 2, "rotation": 4}, "shin": {"flexion": 46, "rotation": -6}, "foot": {"dorsiflexion": 9}, **arm(-8, 8, 0, el, -85)}, hold=FEET, reach=["thigh"])
        aim(m, [out, -.31, -.94], fa, [-1, 0, 0], bend(*fa[1:]), free={**LEGS3B, "root": ["flexion"]}, soles=40, com=[None, .065], within={"root": 3, "hand": 20, "shin": 8, **({"forearm": 3} if k == "top" else {})}, points={**side("heel", .11, 0, 0), **side("ball", .135, 0, None)}, faces={"sole_r": UP, "sole_l": UP},
            bone={"spine_01>neck_01": [0, cos(radians(TIP)), sin(radians(TIP))], **{f"thigh_{x}>shin_{x}": [s * .04, -.79, .61] for x, s in (("r", -1), ("l", 1))}})
    run(n, [(0, "low"), (.3, "low"), (.65, "q1", 1), (.95, "half", 1), (1.4, "top"), (1.8, "top"), (2.4, "half", 1), (2.7, "q1", 1), (3.2, "low")], 1.6)

    # ---- one-arm curl over an incline bench: standing behind it, the right upper arm down the front of the back pad, the left hand on its edge
    n = "incline_bench_one_arm_curl"; DOWN = 50; c, s = cos(radians(DOWN)), sin(radians(DOWN))
    SETUPS["b24arm_incline"] = {"props": [{"id": "low_pad", "kind": "box", "at": [-.15, .495, 1.25], "size": [.32, .07, .30], "finish": "rubber", "edge": .02}, {"id": "low_leg", "kind": "box", "at": [-.15, .23, 1.25], "size": [.05, .46, .05], "finish": "steel", "edge": .005}, {"id": "low_foot", "kind": "box", "at": [-.15, .02, 1.25], "size": [.40, .04, .06], "finish": "steel", "edge": .005}, {"id": "rail", "kind": "box", "at": [-.15, .06, 1.03], "size": [.05, .05, .44], "finish": "steel", "edge": .005}]}
    for k, el in (("low", 12), ("q1", 48), ("half", 84), ("top", 120)):
        e = radians(el - DOWN); m = f"{n}_{k}"
        pose(m, None, {**fingers("r", GRIP), **fingers("l", FLAT), "root": {"flexion": 22}, "neck": {"flexion": -1}, "scapula_r": {"protraction": 18}, "thigh_l": {"flexion": 59, "abduction": 4, "rotation": 4}, "shin_l": {"flexion": 47}, "foot_l": {"dorsiflexion": 10}, "thigh_r": {"flexion": 33, "abduction": 4, "rotation": 0}, "shin_r": {"flexion": 62}, "foot_r": {"dorsiflexion": 22}, "toes_r": {"extension": 26},
                       **one(arm(60, 2, 0, el, -10), "r"), **one(arm(40, 12, -30, 40, -85), "l")}, setup="b24arm_incline", hold={"heel_l": fl, "ball_l": fl, "ball_r": fl}, reach=["thigh_l"])
        aim(m, [.10, -s, c], [.06, sin(e), cos(e)], [0, cos(e), -sin(e)], [-1, 0, 0], sides="r", free={**LEGS3B, "root": ["flexion"], "toes_r": ["extension"]}, soles=40, weigh=.8, com=[.03, .0], within={"root": 3, "shin": 12, "thigh": 14, "hand_r": 16, "hand_l": 45, **({"forearm_r": 4} if k == "low" else {})},
            points={"heel_l": [.10, 0, 0], "ball_l": [.125, 0, None], "ball_r": [-.15, 0, -.27], "heel_r": [-.14, .075, None]}, spots={"elbow": ["forearm_r", [0, 0, 0]]}, meet={"flat_palm_l>elbow": [.195, -.20, .07]}, faces={"sole_l": UP, "toes_r": UP, "palm_face_l": [-1, 0, 0]}, bone={"spine_01>neck_01": [0, cos(radians(22)), sin(radians(22))], "hand_l>middle_01_l": [0, -.3, 1], "upper_arm_l>forearm_l": [.20, -1, .30]})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.8, "top"), (2.1, "top"), (2.9, "half", 1), (3.4, "q1", 1), (4.1, "low")], 1.95, ["r"], setup="b24arm_incline",
        slopes=[{"tilt": -DOWN, "size": [.32, .045, .80], "on": ["upper_arm_r"], "along": .375, "press": .006, "x": -.15}])

    # ---- alternate curl: from palms to the thighs; the right palm turns up on the way, then the left
    n = "alternate_biceps_curl"; HANG = ([.26, -1, .0], [.23, -1, .10])
    for k, el, sup, ua, fa, t in (("low", 8, -85, *HANG, 0), ("q1_r", 42, -55, [.26, -1, .03], [.27, -.72, .68], .5), ("half_r", 84, -15, [.17, -1, .05], [.14, -.05, 1], .85), ("top_r", 124, -15, [.15, -1, .08], [.06, .78, .62], .82)):
        m = f"{n}_{k}"; pose(m, "bar_grip", {**LEGS, **one(arm(4, 5, 2, el, sup, -6 if k == "low" else 0), "r"), **one(arm(2, 4, 0, 8, -85, -6), "l")}, hold=FEET, reach=["thigh"])
        y, z = fa[1:]; aim(m, ua, fa, [t - 1, t * z, -t * y], [-t, -z * (1 - t), y * (1 - t)], sides="r", within={"hand": 20, **({"forearm_r": 4} if k == "low" else {})}); b = G[m]
        aim(m, *HANG, [-1, 0, 0], bend(*HANG[1][1:]), sides="l", within={"forearm_l": 4}); G[m] = {**b, **{w: {**b[w], **G[m][w]} for w in ("bone", "faces", "meet", "within")}}
    for k in ("q1", "half", "top"):
        q = P[f"{n}_{k}_r"]; P[f"{n}_{k}_l"] = {**q, "angles": {(j[:-1] + {"r": "l", "l": "r"}[j[-1]] if j[-2:] in ("_r", "_l") else j): a for j, a in q["angles"].items()}}; G[f"{n}_{k}_l"] = {"mirror": f"{n}_{k}_r"}
    run(n, [(0, "low"), (.25, "low"), (.65, "q1_r", 1), (1.0, "half_r", 1), (1.5, "top_r"), (1.7, "top_r"), (2.2, "half_r", 1), (2.6, "q1_r", 1), (3.0, "low"), (3.2, "low"), (3.6, "q1_l", 1), (3.95, "half_l", 1), (4.45, "top_l"), (4.65, "top_l"), (5.15, "half_l", 1), (5.55, "q1_l", 1), (5.95, "low")], 1.6)
