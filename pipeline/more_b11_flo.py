"""Bodyweight and Pilates work on the floor: forearm plank, forearm side plank, hundred, roll-up, teaser, swimming."""
from math import cos, radians, sin

def add(L):
    P, C, G = (L[k] for k in ("P", "C", "G"))
    pose, clip = L["pose"], L["clip"]
    FLAT, ARMS, UP, fl, PALMS, NOD, LOW = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "PALMS", "NOD", "LOW"))
    PIN = {"pin": True}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}
    curl = lambda *v: {f"spine_0{i + 1}": {"flexion": f} for i, f in enumerate(v)}  # bend of each part of the spine, from the pelvis up
    ahead = lambda deg, *xs: {f"hand_{x}>middle_01_{x}": [(-1 if x == "r" else 1) * sin(radians(deg)), -.03, cos(radians(deg))] for x in xs or "rl"}  # where the fingers of a planted hand point, the same in every key: the hand does not turn
    ARM = {**ARMS, "hand": ["flexion", "deviation"]}

    # ---- forearm plank: on the forearms with the knees down; the knees lift and the body is one line from head to heels
    i = "forearm_plank"; top = f"{i}_top"; ON = {"forearm": fl, "ball": fl}
    def plank(n, root, shin, foot, toes, knee=None, hold=ON):
        n = f"{i}_{n}"
        pose(n, None, {**FLAT, "root": {"flexion": root}, "neck": {"flexion": 1}, "scapula": {"protraction": 6}, "upper_arm": {"flexion": root, "abduction": 0, "rotation": -4}, "forearm": {"flexion": 90}, "radius": {"supination": -160}, "hand": {"flexion": -4},
             "thigh": {"flexion": 0, "abduction": 3, "rotation": -8}, "shin": {"flexion": shin, "rotation": -8}, "foot": {"dorsiflexion": foot, "inversion": 8}, "toes": {"extension": toes}}, hold=hold)
        G[n] = {"free": {**ARM, "root": ["flexion"], "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}, "spread": .05, "palms": 20, "soles": 50, "bones": 60, "even": True, "floor": .5, "sink": 3, "limits": 1, "margin": 3,
                "faces": {**PALMS, "toes_r": UP, "toes_l": UP}, "bone": {**two("forearm", "hand", 0, -.05, 1), **ahead(0), **({"upper_arm_r>forearm_r": [0, -1, 0], "upper_arm_l>forearm_l": [0, -1, 0]} if n == top else {})}, "within": {"root": 12, "thigh": 8 if n == top else 15, "shin": 4 if n == top else 30, "toes": 30, "foot": 12},
                **({} if n == top else {"like": [top, ["ball_r", "ball_l"]]}), "points": {**side("forearm", .17, .018, 0), **side("flat_palm", None, -.003, None), **(side("ball", .08, .002, None) if n == top else {}), **(side("knee", None, knee, None) if knee is not None else {})}}
    plank("low", 71, 20, 26, 66, .009, {**ON, "knee": fl}); plank("top", 79, 2, 13, 60)
    P[f"{i}_leave"] = {**P[f"{i}_low"], "hold": ON}; G[f"{i}_leave"] = {"same": f"{i}_low"}
    clip(i, [(0, f"{i}_low"), (.4, f"{i}_leave"), (1.5, top), (5.0, top), (6.1, f"{i}_leave"), (6.5, f"{i}_low")], 3.2, loop=True, nopin=True)

    # ---- forearm side plank: lying on the right side, propped on the right forearm, which points forward; the hips lift into one line
    i = "forearm_side_plank"; L["PLACES"]["b11flo_elbow"] = {"joint": "forearm_r", "at": [.0291, -.02, .0], "facing": [.986, -.166, -.024], "region": ["forearm_r", "radius_r"], "within": .05}; EDGE = {"forearm_r": fl, "b11flo_elbow": fl, "foot_edge_r": fl}; top = f"{i}_top"
    def prop(n, tilt, bend, hip, hips=None):
        n = f"{i}_{n}"
        pose(n, None, {**FLAT, "root": {"side_bend": tilt - hip}, "pelvis": {"side_bend": hip}, **{f"spine_0{k + 1}": {"side_bend": v * bend} for k, v in enumerate((.1, .2, .25, .25, .2))}, "thigh_r": {"flexion": -7, "abduction": -hip}, "thigh_l": {"flexion": -7, "abduction": hip - 4}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -34},
             "upper_arm_r": {"flexion": 4, "abduction": 79 - bend, "rotation": 0}, "forearm_r": {"flexion": 90}, "radius_r": {"supination": -160}, "hand_r": {"flexion": -4}, "upper_arm_l": {"flexion": 4, "abduction": -4 + bend / 3}, "forearm_l": {"flexion": 4}, "radius_l": {"supination": -85}, "hand_l": {"flexion": 0}}, hold=EDGE)
        G[n] = {"free": {**{f"{k}_r": v for k, v in ARM.items()}, "root": ["flexion", "side_bend", "rotation"], "scapula_r": ["elevation"], "foot_r": ["inversion"]}, "soles": 50, "spread": .05, "palms": 12, "bones": 60, "limits": 1, "margin": 3, "floor": .5, "sink": 3, **({} if n == top else {"like": [top, ["forearm_r"]]}),
                "faces": {"palm_face": PALMS["palm_face"], "sole_r": [-.79, .30, .53]}, "within": {"root": 8, "foot_r": 25, "forearm_r": 20, "hand_r": 26, "upper_arm_r": 50, "scapula_r": 10, "radius_r": 15}, "spots": {"hipmid": ["pelvis", [0, 0, 0]]},
                "points": {**({"forearm_r": [None, .035, .018]} if n == top else {}), "foot_edge_r": [0, .011, 0], **({"hipmid": [None, hips, None]} if hips else {})}, "bone": {**({"upper_arm_r>forearm_r": [0, -1, -.08]} if n == top else {}), "thigh_r>thigh_l": [sin(radians(90 + tilt)), cos(radians(90 + tilt)), 0], "forearm_r>hand_r": [0, -.02, 1], "hand_r>middle_01_r": [0, -.22, 1]}, "com": [None, .02], "weigh": 2}
    prop("low", -83, 33, 11, .178); prop("mid", -81, 17, 6); prop("top", -79, 0, 0)
    clip(i, [(0, f"{i}_low"), (.5, f"{i}_low"), (1.2, f"{i}_mid", 1), (1.9, top), (4.9, top), (5.6, f"{i}_mid", 1), (6.3, f"{i}_low")], 3.4, loop=True)

    # ---- on the back. a limb's direction in the room: 90 lies along the floor towards the feet, 180 points to the ceiling, 270 past the head
    def supine(n, root, spine, nod, leg, arm, shin=1, turn=-90, foot=-35, hold=LOW, out=4, **more):
        pose(n, None, {**FLAT, "root": {"flexion": root}, **curl(*spine), **NOD(nod), "upper_arm": {"flexion": arm + root + sum(spine), "abduction": out, "rotation": -10}, "forearm": {"flexion": 2}, "radius": {"supination": turn}, "hand": {"flexion": 0},
             "thigh": {"flexion": leg + root, "abduction": -3}, "shin": {"flexion": shin}, "foot": {"dorsiflexion": foot}, **more}, hold=hold)

    # ---- hundred: head and shoulders up, the legs straight at 45 degrees, the straight arms beat up and down beside the hips
    i = "pilates_hundred"; UPPER = (-100, (9, 4, 3, 13, 13), 11)
    def hundred(n, trunk, leg, shin, palm, foot=-35, arm=80):
        supine(f"{i}_{n}", *trunk, leg, arm, shin, -159, foot, out=8)
        G[f"{i}_{n}"] = {"free": ARMS, "spread": .05, "palms": 25, "even": True, "faces": PALMS, "within": {"forearm": 4}, "spots": {"rump": ["pelvis", [-.0593, -.0258, -.0587]]}, "points": {**side("flat_palm", .27, palm, None), "rump": [None, .001, None]}}
    hundred("low", (-89, (0, 0, 0, 0, 0), 2), 180, 90, .024, -20, 78); hundred("mid", (-97, (6, 3, 2, 8, 8), 7), 160, 50, .07, -28); hundred("down", UPPER, 135, 1, .08); hundred("up", UPPER, 135, 1, .175)
    beats = [(round(1.7 + .3 * k, 2), f"{i}_{'up' if k % 2 else 'down'}") for k in range(21)]; t = beats[-1][0]
    clip(i, [(0, f"{i}_low"), (.3, f"{i}_low"), (.95, f"{i}_mid", 1), *beats, (t + .8, f"{i}_mid", 1), (t + 1.5, f"{i}_low")], 4.7, loop=True)

    # ---- roll-up: the arms come up, the spine peels off the floor and rounds over the straight legs, then it rolls down the same way
    i = "pilates_roll_up"; L["PLACES"]["b11flo_rear"] = {"region": ["pelvis", "spine_01", "spine_02", "spine_03", "thigh"]}; HEELS = {"heel": PIN, "b11flo_rear": fl}
    for n, root, spine, nod, arm, leg in (("low", -90, (0, 0, 0, 0, 0), 1, 262, 88), ("reach", -92, (2, 0, 0, 3, 3), 6, 190, 88), ("q1", -99, (9, 4, 3, 13, 13), 12, 150, 87.8), ("q2", -88, (17, 17, 17, 14, 14), 14, 112, 88), ("mid", -66, (17, 17, 17, 14, 14), 13, 100, 88.3), ("q3", -38, (16, 16, 16, 13, 12), 11, 92, 88.6), ("q4", -15, (14, 14, 14, 11, 10), 10, 80, 88.8), ("top", 14, (13, 13, 13, 10, 9), 9, 66, 88.8)):
        supine(f"{i}_{n}", root, spine, nod, leg, arm, hold=HEELS, foot=-15)
    up = [(.5, "low"), (1.2, "reach", 1), (1.8, "q1", 1), (2.3, "q2", 1), (2.8, "mid", 1), (3.3, "q3", 1), (3.8, "q4", 1), (4.5, "top")]
    clip(i, [(t, f"{i}_{n}", *w) for t, n, *w in [(0, "low"), *up, *[(round(9.6 - t, 2), *w) for t, *w in up[::-1]]]], 4.8, loop=True, nopin=True)

    # ---- teaser: the straight legs stay up at 45 degrees while the trunk rolls up into a V on the buttocks and down again
    i = "pilates_teaser"; L["PLACES"]["b11flo_core"] = {"joint": "pelvis", "at": [0, -.0155, .0849]}  # the middle of the curve of the buttocks: it stays where it is while the pelvis rocks
    for n, root, spine, nod, arm in (("low", -92, (2, 0, 0, 0, 0), 1, 190), ("q1", -102, (10, 5, 4, 14, 14), 13, 124), ("q2", -103, (18, 18, 18, 15, 14), 15, 106), ("mid", -74, (14, 14, 14, 12, 12), 10, 122), ("top", -44, (4, 4, 4, 3, 3), 4, 128)):
        supine(f"{i}_{n}", root, spine, nod, 135, arm, hold={"b11flo_core": PIN})
    up = [(.4, "low"), (1.1, "q1", 1), (1.7, "q2", 1), (2.3, "mid", 1), (3.1, "top")]
    clip(i, [(t, f"{i}_{n}", *w) for t, n, *w in [(0, "low"), *up, *[(round(8.1 - t, 2), *w) for t, *w in up[::-1]]]], 4.0, loop=True)

    # ---- swimming: face down, chest and limbs just off the floor; right arm and left leg rise as left arm and right leg sink, then the other way
    i = "pilates_swimming"; REST = {"hips_front": fl}; flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]]
    SPOTS = {"belly": ["pelvis", [0, .12, .172]], **{f"toetop_{x}": [f"toes_{x}", [0, .008, .028]] for x in "rl"}}
    def swim(n, root, bow, nod, hand, toe, hold=REST, arm=150, leg=1):  # heights of the right and left palm and of the tops of the right and left toes
        n = f"{i}_{n}"
        pose(n, None, {**FLAT, "root": {"flexion": root}, **{f"spine_0{k + 1}": {"flexion": -bow * v} for k, v in enumerate((1, 1, 1, .8, .8))}, "neck": {"flexion": nod}, "upper_arm": {"flexion": arm, "abduction": 6, "rotation": -38}, "forearm": {"flexion": 2}, "radius": {"supination": -130}, "hand": {"flexion": -12},
             "thigh": {"flexion": leg, "abduction": 1}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -52}, "toes": {"extension": -18}}, hold=hold)
        G[n] = {"free": {**ARM, "thigh": ["flexion"]}, "spots": SPOTS, "spread": .05, "palms": 25, "faces": PALMS, "floor": .5, "sink": 3, "limits": 1, "margin": 3, "bones": 30, "within": {"forearm": 5, "thigh": 18, "hand": 25, "upper_arm": 24, "radius": 22},
                "points": {"belly": [0, -.002 if n.endswith("low") else 0, None], "flat_palm_r": [-.22, hand[0], None], "flat_palm_l": [.22, hand[1], None], "toetop_r": [None, toe[0], None], "toetop_l": [None, toe[1], None]}}
    LONG = {"even": True, "bones": 30, "bone": two("upper_arm", "hand", .10, -.17, 1)}
    swim("low", 87, 2, 12, (.018, .018), (.005, .005), {**REST, "toes": fl}); G[f"{i}_low"] |= {**LONG, "within": {"forearm": 5, "thigh": 18, "hand": 30}}; swim("hover", 88.5, 4.5, 4, (.12, .12), (.10, .10), arm=144, leg=-2); swim("r", 88.5, 4.5, 4, (.23, .06), (.05, .19))
    P[f"{i}_leave"] = {**P[f"{i}_low"], "hold": REST}; G[f"{i}_leave"] = {"same": f"{i}_low"}; P[f"{i}_l"] = dict(P[f"{i}_r"]); G[f"{i}_l"] = {"mirror": f"{i}_r"}
    beats = [(round(1.5 + .35 * k, 2), f"{i}_{'l' if k % 2 else 'r'}") for k in range(12)]; t = beats[-1][0]
    clip(i, [(0, f"{i}_low"), (.3, f"{i}_leave"), (1.0, f"{i}_hover", 1), *beats, (t + .5, f"{i}_hover", 1), (t + 1.2, f"{i}_leave"), (t + 1.5, f"{i}_low")], 2.9, loop=True)
