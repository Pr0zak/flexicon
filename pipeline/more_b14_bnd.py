"""Resistance band work: high face pull, hip abduction, kneeling pulldown, leg curl, wood chopper, triceps kickback, shrug and pullover.
With a dumbbell: two-arm preacher curl, goblet forward lunge, leaning side raise and one-arm upright row."""
import importlib
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    pose, clip, arms, bench = (L[k] for k in ("pose", "clip", "arms", "bench"))
    FEET, FLAT, LEGS, ARMS, LEGS3B, UP, BOTH, CUP, KNEEL, SIT, GRIP, S, fingers, fl = (L[k] for k in ("FEET", "FLAT", "LEGS", "ARMS", "LEGS3B", "UP", "BOTH", "CUP", "KNEEL", "SIT", "GRIP", "S", "fingers", "fl")); PIN = {"pin": True}
    HUBS = {"hub_r": ["hand_r", [-.0247, -.0639, .0456]], "hub_l": ["hand_l", [.0247, -.0639, .0456]], "bar_r": ["hand_r", [.1696, -.0179, .0580]], "bar_l": ["hand_l", [-.1696, -.0179, .0580]]}  # the middle of each palm, and a point 0.2 m along the handle towards the little finger
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}
    one = lambda a, x: {f"{j}_{x}": v for j, v in a.items()}
    arm = lambda f, ab, rot, elbow, sup, dev=0, fl=0: {"upper_arm": {"flexion": f, "abduction": ab, "rotation": rot}, "forearm": {"flexion": elbow}, "radius": {"supination": sup}, "hand": {"deviation": dev, "flexion": fl}}
    def run(n, keys, mid, bells=(), band=None, **kw):
        clip(n, [(t, f"{n}_{k}", *w) for t, k, *w in keys], mid, bells, loop=True, **kw)
        if band: M[n]["band"] = band
    CREST = {"crest_r": ["pelvis", [-.155, .075, .03]], "crest_l": ["pelvis", [.155, .075, .03]]}; ONHIP = {"upper_arm": {"flexion": -20, "abduction": 42, "rotation": -20}, "forearm": {"flexion": 85}, "radius": {"supination": -90}, "hand": {"flexion": -40}}  # a hand on the hip, as in the one-arm press

    def key(n, stance, tip, leg, a, com=.07, hub=None, **more):
        """Both feet flat, the trunk tipped forward by `tip` degrees. stance: half the distance between the heels, how far the feet turn out. leg: flexion of hip, knee and ankle, then abduction and rotation.
        a: draft of both arms, where the upper arm, the forearm and the palm point (x away from the middle)."""
        w, out = stance; th, sh, ft, ab, rot = leg; draft, ua, fa, palm = a
        pose(n, "bar_grip", {"root": {"flexion": tip}, "neck": {"flexion": tip / 14}, "thigh": {"flexion": th, "abduction": ab, "rotation": rot}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": ft}, **draft}, hold=FEET, reach=["thigh"])
        G[n] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": 5, "shin": 8, "forearm": 20, **more.pop("within", {})}, "spread": .03, "bones": 50, "palms": 20, "soles": 40, "weigh": 2, "limits": 1, "margin": 4, "even": True, "com": [None, com], "spots": HUBS,
                "faces": {"sole_r": UP, "sole_l": UP, "palm_face": [-palm[0], *palm[1:]], "palm_face_l": palm}, "bone": {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], **two("upper_arm", "forearm", ua), **two("forearm", "hand", fa)},
                "points": {**side("heel", w, 0, 0), **side("ball", w + .137 * sin(radians(out)), 0, .137 * cos(radians(out))), **(side("hub", *hub) if hub else {})}, **more}
    TALL = (4, 4, 1, 5, 7); SOFT = (8, 11, 4, 5, 7); AROUND = ("thigh", "shin", "foot", "pelvis", "spine", "upper_arm", "forearm", "radius")

    # ---- high face pull: from a post in front, above the head; the elbows end level with the shoulders, the hands beside the face
    n = "band_high_face_pull"; ST = (.13, 8)
    for k, pro, a in (("low", 8, (arm(108, -2, 0, 6, -150), [.10, .30, 1], [.02, .32, 1], [0, -1, .32])), ("half", -2, (arm(70, 50, 45, 60, -150), [.72, .10, .70], [-.22, .62, .75], [0, -.77, .64])), ("top", -12, (arm(20, 88, 72, 98, -150), [1, .02, .06], [-.16, .93, .34], [0, -.34, .94]))):
        key(f"{n}_{k}", ST, 1, SOFT, ({**a[0], "scapula": {"protraction": pro}}, *a[1:]), within={"hand": 20, **({"forearm": 3} if k == "low" else {})})
    run(n, [(0, "low"), (.3, "low"), (.95, "half", 1), (1.6, "top"), (2.1, "top"), (2.9, "half", 1), (3.7, "low")], 1.85, band=dict(kind="tube", post=[0, 1.80, 1.25], tall=1.88, push=[0, 1, 0], over=AROUND))

    # ---- hip abduction: a mini loop round both ankles, the weight on the left foot, both hands on the hips; the right leg goes straight out to the side
    n = "band_hip_abduction"; L["PLACES"].update({f"over_foot_{x}": {"joint": f"foot_{x}", "at": [0, .40, 0]} for x in "rl"}); ON = {"heel_l": PIN, "ball_l": PIN, "over_foot_l": PIN}
    for k, out, x in (("low", 1, None), ("off", 4, 1), ("half", 16, 1), ("top", 29, 1)):
        s, c = sin(radians(out)), cos(radians(out))
        pose(f"{n}_{k}", None, S({**FLAT, "root": {"flexion": 1}, **ONHIP, "thigh_r": {"flexion": 10 if k == "off" else 3, "abduction": out, "rotation": 0}, "thigh_l": {"flexion": 3, "abduction": -2, "rotation": 4}, "shin_l": {"flexion": 3}, "shin_r": {"flexion": 18 if k == "off" else 3}, "foot": {"dorsiflexion": 1}}), hold=ON if x else FEET, reach=[])
        G[f"{n}_{k}"] = {"free": {**ARMS, **LEGS3B, "shin": ["flexion"]}, "within": {"shin": 3}, "spread": .03, "bones": 60, "palms": 15, "soles": 40, "weigh": 3, "limits": 1, "margin": 3, "com": [.065 if k == "low" else .09, .06], "spots": CREST, "meet": {"flat_palm_r>crest_r": [0, 0, 0], "flat_palm_l>crest_l": [0, 0, 0]},
            "faces": {"palm_face": [1, -.2, 0], "palm_face_l": [-1, -.2, 0], "sole_l": UP, "sole_r": UP if k in ("low", "off") else [s, c, 0]}, "bone": {**two("upper_arm", "forearm", [.72, -.62, -.30]), **({} if k in ("low", "off") else {"thigh_r>shin_r": [-s, -c, .02], "shin_r>foot_r": [-s, -c, -.02], "foot_r>toes_r": [0, -.35, 1]})},
            "points": {"heel_l": [.09, 0, 0], "ball_l": [.10, 0, .137], **({"heel_r": [-.09, 0, 0], "ball_r": [-.10, 0, .137]} if k == "low" else {"heel_r": [-.093, .020, 0], "ball_r": [-.103, .020, .137]} if k == "off" else {})}}
    P[n + "_go"] = {**P[n + "_low"], "hold": ON}; G[n + "_go"] = {"same": n + "_low"}
    run(n, [(0, "low"), (.3, "go"), (.55, "off", 1), (1.0, "half", 1), (1.6, "top"), (2.0, "top"), (2.8, "half", 1), (3.4, "off", 1), (3.7, "go")], 1.8, band={"kind": "mini", "round": ("foot", "shin"), "up": .085})

    # ---- kneeling pulldown: upright on both knees in front of a post; from straight arms towards the high anchor to the hands beside the chest, the elbows at the sides
    n = "band_kneeling_pulldown"
    for k, up, pro, a, ua, fa, palm in (("low", 8, 8, arm(128, 0, 0, 6, -150), [.10, .62, .78], [.04, .64, .78], [0, -.78, .62]), ("half", 2, 0, arm(72, 22, 15, 58, -150), [.36, .0, .94], [-.02, .70, .70], [0, -.70, .70]), ("top", -6, -8, arm(-8, 18, 20, 122, -150), [.33, -1, -.20], [.0, .50, .86], [0, -.86, .50])):
        pose(f"{n}_{k}", "bar_grip", {"root": {"flexion": 1}, "thigh": {"flexion": 1, "abduction": 1}, "shin": {"flexion": 90}, "foot": {"dorsiflexion": -57}, "toes": {"extension": -34}, "scapula": {"elevation": up, "protraction": pro}, **a}, hold={"knee": fl, "toes": fl}, reach=[])
        G[f"{n}_{k}"] = {"free": {**ARMS, "thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion"]}, "within": {"hand": 22, "forearm": 3 if k == "low" else 20}, "spread": .03, "bones": 50, "palms": 20, "limits": 1, "margin": 4, "even": True, "spots": {**HUBS, "hipmid": ["pelvis", [0, 0, 0]]},
            "points": {**side("knee", .10, 0, 0), **side("instep", .10, .008, None), "hipmid": [0, None, -.066]}, "faces": {"palm_face": palm, "palm_face_l": palm}, "bone": {**two("upper_arm", "forearm", ua), **two("forearm", "hand", fa)}}
    run(n, [(0, "low"), (.3, "low"), (.95, "half", 1), (1.6, "top"), (2.0, "top"), (2.8, "half", 1), (3.6, "low")], 1.8, band=dict(kind="tube", post=[0, 1.58, 1.10], tall=1.66, push=[0, 1, 0], over=AROUND))

    # ---- leg curl: face down, the forehead on the hands; a band fixed low behind the feet goes round both ankles, both knees bend together
    n = "band_leg_curl"; REST = {"hips_front": fl}; SPOTS = {"belly": ["pelvis", [0, .12, .172]], **{f"toetop_{x}": [f"toes_{x}", [0, .008, .028]] for x in "rl"}}
    for k, bend in (("low", 4), ("half", 54), ("top", 106)):
        pose(f"{n}_{k}", None, S({**FLAT, "root": {"flexion": 88}, "spine": {"flexion": -2}, "neck": {"flexion": 2}, "scapula": {"elevation": 4}, "upper_arm": {"flexion": 0, "abduction": 134, "rotation": 55}, "forearm": {"flexion": 95}, "radius": {"supination": -130}, "hand": {"flexion": 0}, "thigh": {"flexion": 3, "abduction": 4}, "shin": {"flexion": bend}, "foot": {"dorsiflexion": -58}, "toes": {"extension": -28 if k == "low" else 0}}), hold={**REST, "toes": fl} if k == "low" else REST, reach=[])
        G[f"{n}_{k}"] = {"free": {**ARMS, "thigh": ["flexion"]}, "spots": SPOTS, "spread": .04, "palms": 12, "limits": 1, "margin": 4, "floor": .5, "sink": 2, "bones": 40, "within": {"thigh": 10, "upper_arm": 40, "forearm": 30, "radius": 50, "hand": 60}, "faces": {"palm_face": [0, -1, 0], "palm_face_l": [0, -1, 0]}, "bone": {**two("upper_arm", "forearm", [.72, .10, .69]), **two("forearm", "hand", [-.70, -.28, .60])},
            "points": {"belly": [0, 0, None], **(side("toetop", None, .004, None) if k == "low" else {})}, "even": True}
    P[n + "_go"] = {**P[n + "_low"], "hold": REST}; G[n + "_go"] = {"same": n + "_low"}
    run(n, [(0, "low"), (.3, "go"), (.9, "half", 1), (1.5, "top"), (1.9, "top"), (2.7, "half", 1), (3.5, "go")], 1.7, band={"kind": "mini", "round": ("foot", "shin"), "up": .085, "post": [0, .14, -.62], "tall": .24})

    # ---- wood chopper: a loop fixed high on the left; both hands on its end go down across the body to the right hip with nearly straight arms, the trunk turns, the feet stay
    n = "band_wood_chopper"; SHARE = (2.5, 3.5, 6, 12, 10)
    for k, turn, tip, yaw, f, at in (("top", 1, 0, 42, 125, (.36, 1.66, .36)), ("q1", .5, 1, 22, 108, (.21, 1.47, .52)), ("half", 0, 3, 0, 84, (.02, 1.24, .58)), ("q3", -.5, 7, -20, 62, (-.14, 1.02, .52)), ("low", -1, 11, -38, 42, (-.27, .85, .38))):
        a = radians(yaw); line = [cos(a), 0, -sin(a)]; d = [at[0], at[1] - 1.36 + tip * .006, at[2] - .07]; q = sum(v * v for v in d) ** .5; d = [v / q for v in d]; palm = [d[1] * d[0], d[1] * d[1] - 1, d[1] * d[2]]; m = f"{n}_{k}"
        pose(m, "bar_grip", {"root": {"flexion": tip}, **{f"spine_0{i + 1}": {"flexion": tip / 4, "rotation": v * turn} for i, v in enumerate(SHARE)}, "neck_01": {"rotation": 3 * turn}, "neck_02": {"rotation": 4 * turn}, "head": {"rotation": 6 * turn, "flexion": 4 if k == "low" else -4 if k == "top" else 0}, **arm(f, -14, -30, 10, -162, 4, -8), "thigh": {"flexion": 9 + tip, "abduction": 8, "rotation": 8}, "shin": {"flexion": 14}, "foot": {"dorsiflexion": 5}}, hold=FEET, reach=["thigh"])
        G[m] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"], "spine": ["rotation"], "scapula": ["protraction"]}, "within": {"root": 3, "shin": 6, "forearm": 14, "scapula": 14, **{f"spine_0{i}": 3 for i in range(1, 6)}}, "spread": .02, "palms": 10, "bones": 30, "soles": 40, "weigh": 2, "limits": 1, "margin": 4, "com": [0, .07], "spots": HUBS,
            "faces": {"sole_r": UP, "sole_l": UP, "palm_face": palm, "palm_face_l": palm}, "points": {**side("heel", .17, 0, 0), **side("ball", .195, 0, .135), "hub_r": [at[0] - .046 * line[0], at[1], at[2] - .046 * line[2]], "hub_l": [at[0] + .046 * line[0], at[1], at[2] + .046 * line[2]]},
            "meet": {"bar_r>hub_r": [-.2 * v for v in line], "bar_l>hub_l": [.2 * v for v in line]}}
    run(n, [(0, "top"), (.3, "top"), (.75, "q1", 1), (1.1, "half", 1), (1.45, "q3", 1), (1.95, "low"), (2.3, "low"), (2.95, "q3", 1), (3.45, "half", 1), (3.9, "q1", 1), (4.5, "top")], 2.1, band=dict(kind="through", post=[.95, 1.78, .40], tall=1.86, push=[0, 0, 1], over=("pelvis", "thigh", "spine", "head", "neck"), near=("upper_arm", "forearm")))

    # ---- triceps kickback: bent forward with the tube under both feet; the upper arms stay beside the trunk, only the elbows straighten
    n = "band_tricep_kickbacks"; ST = (.10, 6); TIP = 68; UA = [.20, -.36, -.93]
    for k, bend, fa in (("low", 86, [.03, -.94, .34]), ("half", 45, [.10, -.90, -.44]), ("top", 4, [.15, -.36, -.93])):
        key(f"{n}_{k}", ST, TIP, (92, 26, 2, 4, 5), ({**arm(-6, 8, 0, bend, -85), "scapula": {"protraction": -2}}, UA, fa, [-1, 0, 0]), com=.065, bones=70, within={"hand": 18, **({"forearm": 3} if k == "top" else {})})
    run(n, [(0, "low"), (.3, "low"), (.85, "half", 1), (1.4, "top"), (1.9, "top"), (2.6, "half", 1), (3.3, "low")], 1.65, band=dict(kind="tube", push=[1, 0, 0]))

    # ---- shrug: the tube under both feet, the arms hang; only the shoulders rise
    n = "band_shrug"; ST = (.11, 6)
    for k, lift, x in (("low", 0, .24), ("top", 23, .31)): key(f"{n}_{k}", ST, 1, SOFT, ({**arm(2, 6, 0, 8, -85, -6), "scapula": {"elevation": lift}}, [x, -1, .0], [x - .03, -1, .10], [-1, 0, 0]), within={"forearm": 5})
    run(n, [(0, "low"), (.3, "low"), (1.2, "top"), (1.9, "top"), (3.0, "low")], 1.55, band=dict(kind="tube", push=[1, 0, 0]))

    # ---- pullover: on the back with bent knees, the tube fixed beyond the head; straight arms go from over the head towards the thighs
    n = "band_pullover"; ON = {"upper_back": {"prop": "floor"}, **FEET}
    for k, a, pro in (("low", 9, 0), ("q1", 48, 2), ("half", 84, 4), ("q3", 117, 2), ("top", 142, 0)):
        d = [-.15, sin(radians(a)), -cos(radians(a))]
        pose(f"{n}_{k}", "glute_bridge", {**P["bridge_low"]["angles"], **fingers("r", GRIP), **fingers("l", GRIP), **arm(178 - a, -6, 0, 5, -85), "scapula": {"protraction": pro}}, hold=ON, reach=["thigh"])
        G[f"{n}_{k}"] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"forearm": 3, "hand": 20, "root": 4, "thigh": 12, "shin": 12}, "spread": .03, "bones": 60, "palms": 20, "soles": 40, "limits": 1, "margin": 4, "even": True, "spots": {**HUBS, "hipmid": ["pelvis", [0, 0, 0]], "nape": ["spine_05", [0, .08, -.09]]}, "points": {**side("hub", .062, None, None), "hipmid": [0, .074, None], "nape": [None, .018, None], **side("heel", .09, 0, -.44), **side("ball", .095, 0, -.303)}, "faces": {"sole_r": UP, "sole_l": UP, "palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}, "bone": two("upper_arm", "hand", d)}
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.6, "q3", 1), (2.1, "top"), (2.5, "top"), (3.1, "q3", 1), (3.6, "half", 1), (4.1, "q1", 1), (4.7, "low")], 2.3, band=dict(kind="tube", post=[0, .45, -2.70], tall=.53, push=[0, 1, 0], over=AROUND))

    # ---- two-arm preacher curl: seated, the backs of the upper arms on a sloped pad, the chest against it; only the elbows bend
    n = "dumbbell_two_arm_preacher_curl"; bench("b14bnd_seat", .235, .36, .42, .32); DOWN = 36; SETUPS["b14bnd_seat"]["props"] += [{"id": "arm_post", "kind": "box", "at": [0, 0.382, 0.483], "size": [.05, 0.763, .05], "finish": "steel", "edge": .005}, {"id": "arm_base", "kind": "box", "at": [0, .02, .52], "size": [.06, .04, .46], "finish": "steel", "edge": .005}]
    for k, bend in (("low", 6), ("q1", 46), ("half", 84), ("top", 124)):
        e = radians(bend - DOWN); m = f"{n}_{k}"
        pose(m, "bar_grip", {"root": {"flexion": 3}, "neck": {"flexion": 2}, "scapula": {"protraction": 14}, "thigh": {"flexion": 89.5, "abduction": 14, "rotation": 6}, "shin": {"flexion": 84}, "foot": {"dorsiflexion": 2}, **arm(60, 2, 0, bend, -12)}, setup="b14bnd_seat", hold=SIT, reach=["thigh"])
        arms(m, [.06, -sin(radians(DOWN)), cos(radians(DOWN))], [.04, sin(e), cos(e)], [0, cos(e), -sin(e)], palms=15, limits=1, margin=4, within={"hand": 14, **({"forearm": 4} if k == "low" else {})}, spots=HUBS, meet={"bar_r>hub_r": [.2, 0, 0], "bar_l>hub_l": [-.2, 0, 0]})
    run(n, [(0, "low"), (.3, "low"), (.8, "q1", 1), (1.2, "half", 1), (1.8, "top"), (2.1, "top"), (2.9, "half", 1), (3.4, "q1", 1), (4.1, "low")], 1.95, BOTH, setup="b14bnd_seat")
    M[n]["slopes"] = [{"tilt": -DOWN, "size": [.52, .05, .22], "on": ["upper_arm_r", "upper_arm_l"], "along": .165, "press": .006, "post": False}]

    # ---- goblet forward lunge: the steps of the forward lunge, with one upright dumbbell held against the chest
    importlib.import_module("more_b1_lunge").add(L)  # this file is read before it
    n = "dumbbell_goblet_forward_lunge"
    for k in {k[1] for k in C["forward_lunge"]["keys"]}:
        p, g = P[k], G[k]; m = n + k[len("forward_lunge"):]; pose(m, None, {**p["angles"], **CUP}, **{a: p[a] for a in ("hold", "reach")})
        G[m] = {**g, "within": {**{a: v for a, v in g["within"].items() if a != "forearm"}, "upper_arm": 50, "forearm": 40}, "palms": 40, "bone": {**{a: v for a, v in g["bone"].items() if "arm" not in a}, **two("upper_arm", "forearm", [.45, -1, .35])}, "faces": {**g["faces"], "palm_face": [.8, 1, 0], "palm_face_l": [-.8, 1, 0]},
                "spots": {**g["spots"], "chest_r": ["spine_05", [-.085, .07, .27]], "chest_l": ["spine_05", [.085, .07, .27]]}, "meet": {"flat_palm_r>chest_r": [0, 0, 0], "flat_palm_l>chest_l": [0, 0, 0]}}
    G[n + "_peel"]["points"] = {**G[n + "_peel"]["points"], "heel_r": [-.09, .134, .019], "ball_r": [-.105, .092, .150]}
    for k, v in (("peel", [-.018, -.081, .095]), ("lift", [-.018, -.060, .100])): G[f"{n}_{k}"]["bone"]["foot_r>toes_r"] = v  # the foot leaves the floor without turning
    clip(n, [(t, n + k[len("forward_lunge"):], *w) for t, k, *w in C["forward_lunge"]["keys"]], M["forward_lunge"]["mid"], ["both"], loop=True, nopin=True)

    # ---- leaning side raise: the left hand holds a pole, the whole body leans away from it; the right arm goes from hanging straight down to shoulder height
    n = "leaning_dumbbell_lateral_raise"; LEAN = 12; POLE = (.36, 1.345, .13); s, c = sin(radians(LEAN)), cos(radians(LEAN))
    SETUPS["b14bnd_pole"] = {"props": [{"id": "pole", "kind": "box", "at": [POLE[0], 1.0, POLE[2] + .009], "size": [.022, 2.0, .022], "finish": "steel", "edge": .010}, {"id": "pole_base", "kind": "box", "at": [POLE[0] + .10, .015, POLE[2]], "size": [.34, .03, .40], "finish": "steel", "edge": .005}]}
    for k, a, ua, fa, palm in (("low", arm(2, -6, 0, 8, -85, -4), [.03, -1, .02], [.0, -1, .12], [-1, 0, 0]), ("half", arm(8, 32, 0, 12, -110), [.78, -.72, .12], [.74, -.72, .24], [-.68, -.72, 0]), ("top", arm(12, 76, 0, 14, -150), [1, -.02, .20], [1, -.04, .30], [0, -1, 0])):
        m = f"{n}_{k}"; pose(m, "bar_grip", {"root": {"side_bend": -8, "flexion": 1}, "spine": {"side_bend": -1.6}, "neck": {"side_bend": 1}, **one(a, "r"), **one(arm(5, 48, 40, 85, -120), "l"), "thigh": {"flexion": 4, "rotation": 4}, "shin": {"flexion": 4}, "foot_r": {"dorsiflexion": 1, "inversion": LEAN}, "foot_l": {"dorsiflexion": 1, "inversion": -LEAN}}, setup="b14bnd_pole", hold=FEET, reach=[])
        G[m] = {"free": {**ARMS, **LEGS3B, "shin": ["flexion"], "root": ["side_bend"], "spine": ["side_bend"]}, "within": {"root": 3, "shin": 14, "forearm_r": 8, **{f"spine_0{i}": 2 for i in range(1, 6)}}, "spread": .03, "bones": 50, "palms": 15, "soles": 60, "limits": 1, "margin": 3, "spots": {**HUBS, "hipmid": ["pelvis", [0, 0, 0]]},
            "points": {"heel_r": [.0, 0, 0], "ball_r": [-.01, 0, .137], "heel_l": [.14, 0, 0], "ball_l": [.15, 0, .137], "hub_l": list(POLE), "hipmid": [.08 - s * .89, None, .03]}, "meet": {"bar_l>hub_l": [0, -.2, 0]},
            "faces": {"sole_r": UP, "sole_l": UP, "palm_face": [-palm[0], *palm[1:]], "palm_face_l": [0, -.28, 1]}, "bone": {"spine_01>neck_01": [-.27, 1, .10], "upper_arm_r>forearm_r": [-ua[0], *ua[1:]], "forearm_r>hand_r": [-fa[0], *fa[1:]]}}
    run(n, [(0, "low"), (.3, "low"), (1.0, "half", 1), (1.7, "top"), (2.0, "top"), (2.9, "half", 1), (3.8, "low")], 1.85, ["r"], setup="b14bnd_pole")

    # ---- one-arm upright row: the right hand from the front of the thigh up beside the chest, the elbow leads to shoulder height and the forearm hangs from it; the left arm hangs
    n = "dumbbell_one_arm_upright_row"; LOOSE = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 12), (2, 18), (3, 10))}; IDLE = {"upper_arm": {"flexion": 3, "abduction": 12}, "forearm": {"flexion": 14}, "radius": {"supination": -85}}
    for k, el, a, ua, fa, palm in (("low", 0, arm(16, 0, 0, 12, -150), [.085, -1, .26], [-.03, -1, .34], [0, 0, -1]), ("q1", 2, arm(15, 30, -16, 42, -150), [.56, -.85, .28], [-.20, -1, .34], [0, 0, -1]), ("half", 4, arm(14, 56, -30, 76, -150), [.88, -.42, .25], [-.34, -1, .28], [0, 0, -1]), ("top", 7, arm(12, 82, -45, 110, -150), [1, .06, .24], [-.44, -1, .22], [0, 0, -1])):
        m = f"{n}_{k}"; pose(m, None, {**fingers("r", GRIP), **fingers("l", LOOSE), **LEGS, **one({**a, "scapula": {"elevation": el}}, "r"), **one(IDLE, "l")}, hold=FEET, reach=["thigh"])
        arms(m, ua, fa, palm, palms=20, limits=1, margin=4); G[m]["bone"] |= {"upper_arm_l>forearm_l": [.29, -1, .06], "forearm_l>hand_l": [.18, -1, .28]}; G[m]["faces"]["palm_face_l"] = [-1, 0, 0]
    run(n, [(0, "low"), (.3, "low"), (.75, "q1", 1), (1.1, "half", 1), (1.6, "top"), (1.95, "top"), (2.55, "half", 1), (3.0, "q1", 1), (3.5, "low")], 1.8, ["r"])
