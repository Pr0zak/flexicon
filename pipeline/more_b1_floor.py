"""Bodyweight work on the floor: bird dog, fire hydrant, hollow hold, diamond and knee push-up, lying leg raise."""
from math import cos, radians, sin

def add(L):
    P, C, G = (L[k] for k in ("P", "C", "G"))
    pose, clip = L["pose"], L["clip"]
    FLAT, ARMS, UP, fl, PALMS, ALL4, back, NOD, S = (L[k] for k in ("FLAT", "ARMS", "UP", "fl", "PALMS", "ALL4", "back", "NOD", "S"))
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    TOETOPS = {f"toetop_{x}": [f"toes_{x}", [0, .008, .028]] for x in "rl"}; DOWN = [0, -1, 0]
    ONE = lambda d, *xs: {f"{k}_{x}": v for k, v in d.items() for x in xs}
    LEG = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}
    ROOT = {"root": ["flexion"]}
    ahead = lambda deg, *xs: {f"hand_{x}>middle_01_{x}": [(-1 if x == "r" else 1) * sin(radians(deg)), .06, cos(radians(deg))] for x in xs or "rl"}  # the fingers of a planted hand point forward, this many degrees outward: without it the hand turns on the floor

    # ---- on hands and knees: the start of the bird dog and the fire hydrant
    def table(n, hold):
        pose(n, None, ALL4, hold=hold)
        G[n] = {"free": {**ARMS, **LEG, **ROOT}, "spread": .06, "palms": 25, "faces": PALMS, "spots": TOETOPS, "floor": .5, "limits": .5, "sink": 4, "even": True, "bones": 40, "bone": {"thigh_r>shin_r": DOWN, "thigh_l>shin_l": DOWN, "upper_arm_r>hand_r": DOWN, "upper_arm_l>hand_l": DOWN, **ahead(5)},
                "within": {"root": 6, "forearm": 4, "foot": 15}, "points": {**side("knee", .10, -.002, 0), **side("toetop", .10, .003, None), **side("flat_palm", .18, .005, None)}}
    def fours(n, start, hold, legs, arms, moving, com, free={}, **goal):
        """The planted hands and knees stay, the other limbs as drafted; the weight moves over what carries it."""
        pose(n, None, S({**ALL4, **moving}), hold=hold)
        G[n] = {"free": {**ONE(ARMS, *arms), **ONE(LEG, *legs), **ROOT, **free}, "spread": .06, "palms": 25, "faces": {k: v for k, v in PALMS.items() if ("l" if k[-2:] == "_l" else "r") in arms}, "spots": TOETOPS, "floor": .5, "limits": .5, "sink": 4,
                "within": {"root": 8, "foot": 25, "toes": 15, "forearm": 4}, "like": [start, [*[f"{k}_{x}" for x in legs for k in ("knee", "toetop")], *[f"flat_palm_{x}" for x in arms]]], "points": {}, "com": com, **{"weigh": 1, **goal}}

    # ---- bird dog: the right arm and the left leg reach out level with the trunk
    ON = {"flat_palm_l": fl, "knee_r": fl, "toes_r": fl}
    table("bird_dog_low", ON); G["bird_dog_low"] |= {"even": False, "faces": {**PALMS, "palm_face": [-.15, -1, 0]}, "points": {**G["bird_dog_low"]["points"], "flat_palm_r": [-.18, .017, None]}}
    limbs = lambda arm, abd, bend, turn, hand, thigh, shin, foot, toes: {"upper_arm_r": {"flexion": arm, "abduction": abd, "rotation": -31}, "forearm_r": {"flexion": bend}, "radius_r": {"supination": turn}, "hand_r": {"flexion": hand}, "thigh_l": {"flexion": thigh}, "shin_l": {"flexion": shin}, "foot_l": {"dorsiflexion": foot}, "toes_l": {"extension": toes}}
    W = [.035, None]; POSTS = {"upper_arm_l>hand_l": [.05, -1, .02], "thigh_r>shin_r": [-.10, -1, .02], **ahead(5, "l")}
    fours("bird_dog_off", "bird_dog_low", ON, "r", "l", limbs(86, 4, 44, -130, -88, 82, 102, -58, -30), W, bone=POSTS, bones=40)
    fours("bird_dog_mid", "bird_dog_low", ON, "r", "l", limbs(128, 4, 30, -105, -40, 42, 42, -35, 0), W, bone=POSTS, bones=40)
    fours("bird_dog_top", "bird_dog_low", ON, "r", "l", limbs(170, 4, -5, -90, 0, -2, 3, -20, 0), W, bone=POSTS, bones=40)
    clip("bird_dog", [(0, "bird_dog_low"), (.3, "bird_dog_low"), (.7, "bird_dog_off", 1), (1.2, "bird_dog_mid", 1), (1.9, "bird_dog_top"), (3.1, "bird_dog_top"), (3.8, "bird_dog_mid", 1), (4.3, "bird_dog_off", 1), (4.7, "bird_dog_low")], 2.5, loop=True)

    # ---- fire hydrant: the bent right leg lifts out to the side, the knee keeps its angle
    ON = {"flat_palm": fl, "knee_l": fl, "toes_l": fl}
    table("fire_hydrant_low", ON); G["fire_hydrant_low"]["points"] |= side("knee", .10, -.005, 0)
    for n, (x, y), out, up in (("fire_hydrant_off", (.04, -1), 2, .25), ("fire_hydrant_mid", (.42, -.91), 25, .15), ("fire_hydrant_top", (.77, -.64), 50, 0)):
        fours(n, "fire_hydrant_low", ON, "l", "rl", {"thigh_r": {"flexion": 88, "abduction": out}, "shin_r": {"flexion": 90}, "foot_r": {"dorsiflexion": -56}, "toes_r": {"extension": -30}}, [.015, None], weigh=.4, free=ONE({"thigh": LEG["thigh"], "shin": LEG["shin"]}, "r"),
              bone={"upper_arm_r>hand_r": [-.10, -1, .02], "upper_arm_l>hand_l": [.05, -1, .02], "thigh_l>shin_l": [0, -1, .02], "thigh_r>shin_r": [-x, y, 0], "shin_r>foot_r": [0, up, -1], **ahead(5)}, bones=50, palms=40)
    clip("fire_hydrant", [(0, "fire_hydrant_low"), (.3, "fire_hydrant_low"), (.55, "fire_hydrant_off", 1), (1.0, "fire_hydrant_mid", 1), (1.6, "fire_hydrant_top"), (2.1, "fire_hydrant_top"), (2.8, "fire_hydrant_mid", 1), (3.3, "fire_hydrant_off", 1), (3.6, "fire_hydrant_low")], 1.85, loop=True)

    # ---- hollow hold: flat on the back with the arms overhead, then arms, shoulders and legs come up and only the low back stays down
    def hollow(n, root, bow, nod, thigh, arm):
        pose(n, None, {**FLAT, "root": {"flexion": root}, **back(bow), **NOD(nod), "upper_arm": {"flexion": arm, "abduction": 6, "rotation": -10}, "forearm": {"flexion": -5}, "radius": {"supination": -90}, "thigh": {"flexion": thigh, "abduction": -3}, "shin": {"flexion": 1}, "foot": {"dorsiflexion": -35}}, hold={"body": fl})
    hollow("hollow_hold_low", -90, 0, 1, -5, 178); hollow("hollow_hold_mid", -93, 20, 4, 3, 174); hollow("hollow_hold_top", -96, 40, 6, 10, 170)
    clip("hollow_hold", [(0, "hollow_hold_low"), (.5, "hollow_hold_low"), (1.2, "hollow_hold_mid", 1), (1.9, "hollow_hold_top"), (4.4, "hollow_hold_top"), (5.2, "hollow_hold_mid", 1), (6.0, "hollow_hold_low")], 3, loop=True)

    # ---- push-ups: the body one line over the toes or the knees
    CHEST = {"chest": ["spine_05", [0, -.108, .172]]}; ARM = {**ARMS, "hand": ["flexion", "deviation"]}; BALLS = ["ball_r", "ball_l"]
    TIPS = {**{f"index_{x}": [f"index_03_{x}", [0, -.012, .008]] for x in "rl"}, **{f"thumb_{x}": [f"thumb_03_{x}", [0, -.018, .0]] for x in "rl"}}
    def press(n, first, draft, legs, held, **goal):
        pose(n, None, {**FLAT, "neck": {"flexion": -6}, **draft}, hold={"flat_palm": fl, **held})
        G[n] = {"free": {**ARM, **ROOT, **legs}, "spread": .05, "palms": 25, "faces": PALMS, "floor": .5, "limits": .5, "sink": 4, "even": True, "bones": 40, "spots": {**CHEST, **TOETOPS, **TIPS}, **({} if n == first[0] else {"like": list(first)}), **goal}
    # diamond: thumbs and index fingers touch below the breastbone
    TOES = {"thumb_01": ["flexion", "abduction", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"], "thigh": ["abduction"]}; first = ("diamond_push_up_top", BALLS)
    def diamond(n, root, arm, abd, rot, bend, foot, chest=None, **goal):
        press(n, first, {"root": {"flexion": root}, "upper_arm": {"flexion": arm, "abduction": abd, "rotation": rot}, "forearm": {"flexion": bend}, "radius": {"supination": -130}, "hand": {"flexion": -88}, "thumb_01": {"abduction": 50}, "thigh": {"flexion": 0, "abduction": 3, "rotation": -20}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": foot}, "toes": {"extension": 60}},
              TOES, {"ball": fl}, faces={**PALMS, "toes_r": UP, "toes_l": UP}, soles=50, within={"root": 8, "toes": 30, "forearm": 25}, palms=60, margin=3, limits=2,
              points={**side("flat_palm", None, .006, 0), **side("index", .009, None, None), **side("thumb", .010, .018, None), **(side("ball", .11, .002, None) if n == first[0] else {}), **({"chest": [None, chest, None]} if chest else {})}, **goal)
    diamond("diamond_push_up_top", 70, 62, -12, -40, 4, 13, bone={"upper_arm_r>hand_r": [.35, -1, -.22], "upper_arm_l>hand_l": [-.35, -1, -.22]}); G["diamond_push_up_top"]["within"]["forearm"] = 5
    diamond("diamond_push_up_mid", 79, 28, 12, -30, 62, 20, .20, trunk=1, clear=14); diamond("diamond_push_up_low", 86, -6, 30, -20, 112, 26, .060, trunk=1, clear=14)
    clip("diamond_push_up", [(0, "diamond_push_up_top"), (.3, "diamond_push_up_top"), (1.1, "diamond_push_up_mid", 1), (1.9, "diamond_push_up_low"), (2.1, "diamond_push_up_low"), (2.8, "diamond_push_up_mid", 1), (3.5, "diamond_push_up_top")], 2, loop=True)
    # on the knees: the line runs from the head to the knees, the lower legs lie on the floor
    LOWLEG = {"shin": ["flexion"], "foot": ["dorsiflexion"], "toes": ["extension"]}; first = ("knee_push_up_top", ["knee_r", "knee_l", "toetop_r", "toetop_l"])
    def kneel(n, root, arm, abd, bend, chest=None, **goal):
        press(n, first, {"root": {"flexion": root}, "upper_arm": {"flexion": arm, "abduction": abd, "rotation": -30}, "forearm": {"flexion": bend}, "radius": {"supination": -140 if n == first[0] else -105}, "hand": {"flexion": -88}, "thigh": {"flexion": 0, "abduction": 0}, "shin": {"flexion": 92 - root}, "foot": {"dorsiflexion": -56}, "toes": {"extension": -30}},
              LOWLEG, {"knee": fl, "toes": fl}, within={"root": 12, "forearm": 25, "foot": 12, "toes": 12},
              points={**side("flat_palm", .245, .006, 0), **({**side("knee", None, 0, None), **side("toetop", None, 0, None)} if n == first[0] else {}), **({"chest": [None, chest, None]} if chest else {})}, **goal)
    kneel("knee_push_up_top", 60, 58, 0, 4, bone={"upper_arm_r>hand_r": [-.12, -1, -.06], "upper_arm_l>hand_l": [.12, -1, -.06], **ahead(4)}); G["knee_push_up_top"]["within"]["forearm"] = 5
    kneel("knee_push_up_mid", 72, 30, 22, 52, .20, bone={"upper_arm_r>forearm_r": [-.35, -.6, -.8], "upper_arm_l>forearm_l": [.35, -.6, -.8], **ahead(4)}); kneel("knee_push_up_low", 84, -4, 30, 100, .045, bone={"upper_arm_r>forearm_r": [-.44, .12, -1], "upper_arm_l>forearm_l": [.44, .12, -1], **ahead(4)})
    clip("knee_push_up", [(0, "knee_push_up_top"), (.3, "knee_push_up_top"), (1.0, "knee_push_up_mid", 1), (1.7, "knee_push_up_low"), (1.9, "knee_push_up_low"), (2.6, "knee_push_up_mid", 1), (3.3, "knee_push_up_top")], 1.8, loop=True)

    # ---- lying leg raise: both straight legs from just above the floor to upright
    def legs(n, thigh): pose(n, None, {**FLAT, "root": {"flexion": -90}, "neck": {"flexion": 4}, "upper_arm": {"flexion": -4, "abduction": 14}, "forearm": {"flexion": 4}, "radius": {"supination": -165}, "thigh": {"flexion": thigh, "abduction": -3}, "shin": {"flexion": 2}, "foot": {"dorsiflexion": -20}}, hold={"back": fl}); G[n] = {"free": ARMS, "spread": .05, "palms": 25, "faces": PALMS, "spots": {"rump": ["pelvis", [-.0593, -.0258, -.0587]]}, "points": {**side("flat_palm", .27, -.014, None), "rump": [None, .004, None]}, "within": {"forearm": 12}}
    legs("lying_leg_raise_low", 8); legs("lying_leg_raise_mid", 48); legs("lying_leg_raise_top", 88)
    clip("lying_leg_raise", [(0, "lying_leg_raise_low"), (.2, "lying_leg_raise_low"), (1.0, "lying_leg_raise_mid", 1), (1.8, "lying_leg_raise_top"), (2.1, "lying_leg_raise_top"), (3.3, "lying_leg_raise_mid", 1), (4.5, "lying_leg_raise_low")], 1.95, loop=True)
