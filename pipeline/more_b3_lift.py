"""Hip thrust, step-up, renegade row, snatch and windmill with dumbbells, and the dip on a bench."""
from math import cos, radians, sin, tan

def add(L):
    P, C, G, M, SETUPS, PLACES = (L[k] for k in ("P", "C", "G", "M", "SETUPS", "PLACES"))
    pose, clip, S, other = (L[k] for k in ("pose", "clip", "S", "other"))
    FEET, FLAT, ARMS, LEGS3B, UP, BOTH, SIDE, GRIP, WIDE, fingers, back, NOD, fl = (L[k] for k in ("FEET", "FLAT", "ARMS", "LEGS3B", "UP", "BOTH", "SIDE", "GRIP", "WIDE", "fingers", "back", "NOD", "fl"))
    PIN = {"pin": True}; DOWN = [0, -1, 0]; SOLES = {"sole_r": UP, "sole_l": UP}; INWARD = {"palm_face": [1, 0, 0], "palm_face_l": [-1, 0, 0]}
    side = lambda k, x, y, z: {f"{k}_r": [None if x is None else -x, y, z], f"{k}_l": [x, y, z]}
    two = lambda a, b, x, y, z: {f"{a}_r>{b}_r": [-x, y, z], f"{a}_l>{b}_l": [x, y, z]}  # a direction for both sides, x away from the middle
    ONE = lambda x: {f"thigh_{x}": ["flexion", "abduction", "rotation"], f"shin_{x}": ["flexion", "rotation"], f"foot_{x}": ["dorsiflexion", "inversion"]}
    HIPMID = {"hipmid": ["pelvis", [0, -.0435, .0419]]}  # midway between the hip joints
    HANDLE = {f"{k}_{x}": [f"hand_{x}", [m * o[0], *o[1:]]] for x, m in (("r", 1), ("l", -1)) for k, o in (("handle", [-.0247, -.0639, .0456]), ("end", [.0724, -.0409, .0518]))}  # the middle of the handle, and a place 10 cm along it on the little finger's side
    PLACES.update({f"b3l_end_{x}": {"joint": j, "at": o} for x in "rl" for j, o in (HANDLE["end_" + x],)}); PLACES.update({f"b3l_over_{x}": {"joint": f"foot_{x}", "at": [0, .40, 0]} for x in "rl"})
    # the same places as heel and ball, for a foot on the bench: in a clip heel and ball are pinned, these stay on the bench, which then counts as support
    PLACES.update({f"b3l_{k}_{x}": {"joint": f"{j}_{x}", "at": [0, *at], "region": region(x), "within": .04} for x in "rl" for k, j, at, region in (("heel", "foot", [-.0592, -.0243], lambda x: [f"foot_{x}"]), ("mid", "foot", [-.0592, .03], lambda x: [f"foot_{x}"]), ("ball", "toes", [-.014, 0], lambda x: [f"foot_{x}", f"toes_{x}"]))})
    EDGE = {f"edge_{x}": [f"hand_{x}", [-m * .0015, -.0861, .0473]] for x, m in (("r", 1), ("l", -1))}; PLACES.update({f"b3l_edge_{x}": {"joint": j, "at": o} for x in "rl" for j, o in (EDGE["edge_" + x],)})  # where the fingers bend over the edge of a bench
    PLACES.update({f"b3l_under_{x}": {"joint": f"foot_{x}", "at": [0, -.05, .06]} for x in "rl"}); PLACES["b3l_side_r"] = {"joint": "foot_r", "at": [-.10, -.05, .16]}
    again = lambda a, b, hold: (P.__setitem__(a, {**P[b], "hold": hold}), G.__setitem__(a, G[b]))
    def across(z, top, depth=.30, wide=1.10):  # a flat bench that stands across the figure
        return {"props": [{"id": "pad", "kind": "box", "at": [0, top - .035, z], "size": [wide, .07, depth], "finish": "rubber", "edge": .02}] + [
            {"id": f"{k}_{i}", "kind": "box", "at": [x, h, z], "size": size, "finish": "steel", "edge": .005} for i, x in (("a", wide / 2 - .12), ("b", .12 - wide / 2)) for k, h, size in (("leg", (top - .07) / 2, [.05, top - .07, .05]), ("foot", .02, [.06, .04, .34]))]}

    # ---- hip thrust: the shoulder blades on the edge of a bench, both feet flat, the dumbbell on the hips
    n = "dumbbell_hip_thrust_"; BELL = [0, .135, .222]; HANDS = {"upper_arm": {"flexion": 0, "abduction": 16, "rotation": -30}, "forearm": {"flexion": 48}, "radius": {"supination": -120}}
    for k, root, neck, th, sh, ft, y, z in (("low", -22, 2, 112, 100, 0, .39, -.725), ("q1", -38, 2, 90, 99, -12, .43, -.765), ("mid", -56, 4, 66, 97, -20, .455, -.80), ("q3", -71, 9, 36, 94, -10, .43, -.84), ("top", -84, 14, 8, 92, 0, .395, -.87)):
        pose(n + k, "bar_grip", {"root": {"flexion": root}, "neck": {"flexion": neck}, "thigh": {"flexion": th, "abduction": 2, "rotation": 4}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": ft}, **HANDS}, hold=FEET, reach=[], **({"setup": "b3l_thrust"} if k == "low" else {}))
        G[n + k] = {"free": {**ARMS, **LEGS3B, **({"root": ["flexion"]} if k != "top" else {})}, "within": {"root": 10}, "spread": .02, "even": True, "soles": 40, "spots": {"bell_r": ["pelvis", [-.19, .135, .25]], "bell_l": ["pelvis", [.19, .135, .25]]}, "meet": {f"flat_palm_{x}>bell_{x}": [0, 0, 0] for x in "rl"},
                    "faces": SOLES, "points": {"back_spot": [0, y, z], **side("heel", .10, 0, None), **side("ball", .12, 0, .13), **side("knee", .12, None, None), **({"buttock_r": [None, .012, None]} if k == "low" else {})}}
    SETUPS["b3l_thrust"] = {"props": [{**q, "at": [*q["at"][:2], round(q["at"][2] + .016, 3)]} for q in SETUPS["thrust_bench"]["props"]]}
    clip("dumbbell_hip_thrust", [(0, n + "low"), (.3, n + "low"), (.75, n + "q1", 1), (1.1, n + "mid", 1), (1.5, n + "q3", 1), (2.0, n + "top"), (2.8, n + "top")], 2.4, [{"joint": "pelvis", "at": BELL, "axis": [1, 0, 0]}], setup="b3l_thrust")

    # ---- step-up: the right foot stays on the bench, the right leg lifts the body until both feet stand on it, the left foot goes back to the floor
    n = "dumbbell_step_up_"; W, B = .09, .105; T = .43; O = .063; Z = O + .36; on = {"prop": "pad"}; SAFE = {"limits": .5, "margin": 4}; FLOORED = [0, 1, -.0145]; SOLE2 = ("sole_r", "sole_l"); TOE = ("sole_r", "toes_l")
    SETUPS["b3l_step"] = across(Z + .18, T, .40); PLACES["b3l_ahead_r"] = {"joint": "foot_r", "at": [0, -.05, .40]}
    PINS = {"b3l_over_r": PIN, "b3l_ahead_r": PIN}; R = {"b3l_heel_r": on, "b3l_ball_r": on, **PINS}; BALL = {"ball_l": fl}; HL = {"heel_l": fl, **BALL}; HR = {"heel_r": fl, "ball_r": fl, **PINS}  # above the edge the right foot is only pinned
    def step(k, hold, root, right, left, points, flat, com=(None, None), hips=None, lean=None, straight="", nudge=(0, 0, 0), swing=0, **more):
        leg = lambda q, x: {f"thigh_{x}": {"flexion": q[0], "abduction": 1, "rotation": 4}, f"shin_{x}": {"flexion": q[1]}, f"foot_{x}": {"dorsiflexion": q[2]}, f"toes_{x}": {"extension": q[3] if len(q) > 3 else 0}}
        pose(n + k, "bar_grip", {**SIDE, "root": {"flexion": root}, "neck": {"flexion": -root / 3}, **leg(right, "r"), **leg(left, "l")}, hold=hold, reach=[], **({"setup": "b3l_step"} if on in hold.values() else {}))
        # the checker turns the figure until the right foot lies as it did at first; what that moves the left foot by is taken off its targets (nudge)
        points = {j: [v if v is None else v + e for v, e in zip(q, nudge)] if j in ("heel_l", "ball_l") else q for j, q in points.items()}
        G[n + k] = {"free": {**ARMS, **ONE("r"), **ONE("l"), **{f"shin_{x}": ["flexion"] for x in straight}, **({"toes_l": ["extension"]} if "toes_l" in flat else {}), "root": ["flexion", "side_bend"]}, "within": {"root": 7, "forearm": 4, "foot": 36, "shin": 30, "thigh": 30, **more.pop("within", {})}, "spread": .03, "bones": 50, "palms": 25, "soles": 800, "spots": HIPMID,
                    "points": {**ON, **({"knee_r": [-.078, None, None]} if right[1] > 40 else {}), **points, **({"hipmid": hips} if hips else {})}, "faces": {**INWARD, **{k: FLOORED if k[:4] == "sole" else UP for k in flat}}, "bone": {**two("upper_arm", "forearm", .36, -1, swing), **two("forearm", "hand", .33, -1, swing + .08), "spine_01>neck_01": [0, 1, tan(radians(root if lean is None else lean))]}, "com": list(com), **more}
    S0 = (4, 4, 1); ON = {"heel_r": [-W, T + .002, Z], "ball_r": [-.12, T, Z + .1345]}; left = lambda y, z: {"heel_l": [W, y + .002, z], "ball_l": [B, y, z + .137]}; TIP = lambda y=None, b=0: {"ball_l": [B, b, O + .137], "heel_l": [W, y, None]}
    step("low", {**R, **HL}, 2, (90, 90, 0), S0, left(0, O), SOLE2, hips=[.056, None, .096], within={"shin_l": 8}, nudge=(0, .0015, 0), **SAFE)
    for k, h in (("bow", BALL), ("heel", HL)): step(k, {**R, **h}, 8, (93, 96, 5), (0, 6, 6), left(0, O), SOLE2, hips=[.052, .885, .130], nudge=(-.002 if k == "bow" else -.001, .002, 0), **SAFE)
    step("lean", {**R, **BALL}, 17, (104, 104, 30), (-2, 8, 20, 12), TIP(.024), TOE, hips=[.020, .897, .213], nudge=(-.008, .001, -.006), **{**SAFE, "margin": 1})
    step("press", {**R, **BALL}, 20, (106, 106, 32), (-1, 9, 12, 22), TIP(.062), TOE, hips=[-.016, .909, .243], nudge=(-.008, .001, -.005), **{**SAFE, "margin": 1})
    step("tip", {**R, **BALL}, 22, (108, 108, 34), (0, 10, 4, 32), TIP(), TOE, hips=[-.05, .923, .273], nudge=(-.013, .003, -.007), swing=.08, **{**SAFE, "margin": 1})
    for k, h, y in (("off", R, 0), ("set", {**R, **BALL}, 0), ("free", R, .008)): step(k, h, 22.5, (104, 104, 34), (-6, 8, -28, 48), TIP(b=y), TOE, [-.057, Z + (.165 if k == "free" else .12)], within={"root": 3}, nudge=(-.011, .0005, -.007), swing=.21 if k == "free" else .17, **{**SAFE, "margin": 2})
    G[n + "set"] = {"same": n + "off"}
    step("rise", R, 23, (82, 90, 14), (-4, 16, -30, 30), {"ball_l": [B, .16, O + .13], "heel_l": [W, None, None]}, ("sole_r",), [-.09, Z + .05], [None, 1.06, None], swing=.12, **SAFE)
    step("high", HR, 13, (46, 52, 9), (18, 62, -8), {"ball_l": [B, .50, O + .15], "knee_l": [.11, None, None]}, ("sole_r",), [-.095, Z + .06], [None, 1.20, None], **SAFE)
    step("near", HR, 5, (14, 16, 3), (50, 78, -2), left(T + .075, Z - .09), SOLE2, [-.095, Z + .07], [None, 1.30, None], **SAFE)
    for k, h in (("both", {**HR, **HL}), ("lone", HR)): step(k, h, 1, S0, S0, left(T, Z), SOLE2, [-.085, Z + .07], straight="rl")
    step("top", {**HR, **HL}, 1, S0, S0, left(T, Z), SOLE2, [0, Z + .07], straight="rl")
    out = [(0, "low"), (.3, "low"), (.55, "bow", 1), (.8, "lean", 1), (.93, "press", 1), (1.07, "tip", 1), (1.3, "off"), (1.34, "free"), (1.75, "rise", 1), (2.1, "high", 1), (2.45, "near", 1), (2.8, "both"), (3.1, "top")]; end, rest = 3.1, .5
    down = [(round(2 * end + rest - t, 2), {"both": "lone", "off": "set", "bow": "heel"}.get(p, p), *w) for t, p, *w in out[::-1]]  # a foot is let go at a key where it still stands, and held from the key where it stands again
    clip("dumbbell_step_up", [(t, n + p, *w) for t, p, *w in out + down[:-1]], end + rest / 2, BOTH, loop=True, setup="b3l_step")

    # ---- renegade row: a high plank with a hand on each dumbbell; one hand pulls its dumbbell to the ribs, then the other
    n = "renegade_row_"; HX, FX = .20, .30; BALLS = {"ball": PIN}; GR = lambda *xs: {k: PIN for x in xs for k in (f"palm_{x}", f"b3l_end_{x}")}
    NECK = {**NOD(-6)}; grip2 = {**fingers("r", GRIP), **fingers("l", GRIP)}
    PL = {**{k: v for k, v in WIDE.items() if k not in FLAT and k != "neck"}, **NECK, **grip2, "root": {"flexion": 65.5}, "upper_arm": {"flexion": 67, "abduction": 0, "rotation": -14}, "radius": {"supination": -79}, "hand": {"flexion": -2, "deviation": -10}, "thigh": {"flexion": -1, "abduction": 17, "rotation": -42}, "foot": {"dorsiflexion": 14, "inversion": 9}, "toes": {"extension": 59}}
    RFREE = {**ARMS, "root": ["flexion", "side_bend", "rotation"], "thigh": ["flexion", "abduction", "rotation"], "foot": ["dorsiflexion", "inversion"], "toes": ["extension"]}
    grounded = lambda x, m: {f"handle_{x}": [m * HX, .058, 0], f"end_{x}": [m * HX, .058, -.1]}
    ALONG = {"palm_face": [1, 0, -.28], "palm_face_l": [-1, 0, -.28]}; STIFF = {"limits": .5, "margin": 5, "floor": .6, "spread": .05, "palms": 15, "bones": 30}
    pose(n + "both", None, PL, hold={**{"ball": fl}, **GR("r", "l")}, reach=[])
    G[n + "both"] = {"free": {**RFREE, "root": ["flexion"]}, **STIFF, "even": True, "within": {"forearm": 4}, "spots": HANDLE, "faces": {"toes_r": UP, "toes_l": UP, **ALONG}, "points": {**grounded("r", -1), **grounded("l", 1), **side("ball", FX, 0, None)}, "bone": two("upper_arm", "hand", .06, -1, .02)}
    def row(k, hold, arm, elbow, goal, com, turn=0, **more):
        pose(f"{n}{k}_r", None, S({**PL, **back(1, turn), "upper_arm_r": arm, "forearm_r": {"flexion": elbow}, **more.pop("draft", {})}), hold=hold, reach=[])
        G[f"{n}{k}_r"] = {"free": {**RFREE, "scapula_r": ["protraction"]}, **STIFF, "trunk": 1, "clear": 8, "within": {"root": 5, "thigh": 7, "foot": 10, "forearm_l": 4, "scapula_r": 9}, "spots": HANDLE, "faces": {"toes_r": UP, "toes_l": UP, **ALONG}, "points": {**grounded("l", 1), **goal}, "bone": more.pop("bone", {}), "like": [n + "both", ["ball_r", "ball_l"]], "com": com, "weigh": 2, **more}
        other(n + k)
    hand = lambda x, y, z, tilt=0: {"handle_r": [-x, y, z], "end_r": [-x, None if y is None else y + .1 * sin(radians(tilt)), z - .1 * cos(radians(tilt))]}
    for k, h in (("set", GR("r", "l")), ("free", GR("l"))): row(k, {**BALLS, **h}, PL["upper_arm"], -4, grounded("r", -1), [.09, None], within={"root": 5, "thigh": 7, "foot": 10, "forearm": 4, "scapula_r": 9})
    row("lift", {**BALLS, **GR("l")}, {"flexion": 45, "abduction": 8}, 38, hand(.225, .15, -.06), [.10, None], turn=-1)
    row("pull", {**BALLS, **GR("l")}, {"flexion": 12, "abduction": 10}, 72, hand(.245, .26, -.16), [.10, None], turn=-2)
    row("top", {**BALLS, **GR("l")}, {"flexion": -22, "abduction": 10}, 88, hand(.25, .36, -.25), [.10, None], turn=-3, bone={"upper_arm_r>forearm_r": [-.16, .12, -1], "forearm_r>hand_r": [-.03, -1, .02]}, draft={"scapula_r": {"protraction": -10}})
    one = lambda t, x: [(t, n + "both"), *[(round(t + u, 2), f"{n}{k}_{x}", *w) for u, k, *w in ((.45, "set"), (.5, "free"), (.8, "lift", 1), (1.05, "pull", 1), (1.45, "top"), (1.75, "top"), (2.2, "pull", 1), (2.5, "lift", 1), (2.85, "free"), (2.9, "set"))]]
    clip("renegade_row", [*one(0, "r"), *one(3.3, "l"), (6.6, n + "both")], 1.6, BOTH, loop=True, nopin=True)

    # ---- snatch with the right arm: from between the shins in one pull close to the body, the elbow high, to overhead, caught with bent knees, then up; down by way of the shoulder
    n = "dumbbell_snatch_"; H, BH = .19, .239; LOOSE = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 12), (2, 18), (3, 10))}
    HANG = {"ua": [.34, -1, -.10], "fa": [.24, -1, .14]}
    def snatch(k, tip, th, sh, ft, arm, goal, ua=None, fa=None, palm=(-.28, 0, -1), hips=None, com=.075, lua=None, lfa=None, shoulder=0, line=None, side_bend=(), **more):
        pose(n + k, None, {**{f"spine_0{i + 1}": {"side_bend": v} for i, v in enumerate(side_bend)}, **fingers("r", GRIP), **fingers("l", LOOSE), "root": {"flexion": tip}, "neck": {"flexion": -tip / 5}, "thigh": {"flexion": th, "abduction": 20 if line else 10, "rotation": 14}, "shin": {"flexion": sh, "rotation": -8}, "foot": {"dorsiflexion": ft}, **{j + "_r": v for j, v in arm.items()}, "scapula_r": {"elevation": shoulder, "protraction": more.pop("reachout", 0)},
            "upper_arm_l": {"flexion": tip * .8, "abduction": 20}, "forearm_l": {"flexion": 14}, "radius_l": {"supination": -85}}, hold=FEET, reach=["thigh"])
        bone = {"spine_01>neck_01": [0, cos(radians(tip)), sin(radians(tip))], "upper_arm_l>forearm_l": lua or HANG["ua"], "forearm_l>hand_l": lfa or HANG["fa"]}
        if line: bone |= two("thigh", "shin", *line)
        if ua: bone["upper_arm_r>forearm_r"] = ua
        if fa: bone["forearm_r>hand_r"] = fa
        G[n + k] = {"free": {**ARMS, **LEGS3B, "root": ["flexion"]}, "within": {"root": more.pop("deep", 8), "forearm_l": 12, "forearm_r": more.pop("elbow", 25)}, "spread": .03, "bones": 50, "palms": 30, "soles": 40, "spots": {**HANDLE, **HIPMID},
                    "points": {**side("heel", H, 0, 0), **side("ball", BH, 0, None), "hipmid": [0, hips, None], **goal}, "faces": {**SOLES, "palm_face": list(palm), "palm_face_l": [-1, 0, 0]}, "bone": bone, "com": [None, com], "weigh": 2, **more}
    bell = lambda x, y, z: {"handle_r": [x, y, z], "end_r": [None if x is None else x - .1, y, z]}
    LONG = {"upper_arm": {"flexion": 50, "abduction": -10}, "forearm": {"flexion": 4}, "radius": {"supination": -152}}
    LUA, LFA = [.75, -.75, -.20], [.40, -.75, .70]
    n = "dumbbell_snatch_floor_"  # the earlier start, with the dumbbell on the floor: only the clean and press is made from it
    snatch("low", 49, 130, 104, 24, {**LONG, "upper_arm": {"flexion": 54, "abduction": -12}}, bell(-.01, .058, .12), hips=.44, com=.085, side_bend=(0, -3, -4, -4, -3), lua=LUA, lfa=LFA, elbow=6, reachout=23, line=[.62, -.05, 1], limits=.5, margin=3, deep=14)
    snatch("knee", 42, 82, 62, 16, LONG, bell(-.02, .36, .21), hips=.66, lua=LUA, lfa=LFA, elbow=6, reachout=8, line=[.50, -.75, 1], limits=1, margin=5)
    snatch("hip", 20, 34, 26, 8, {**LONG, "upper_arm": {"flexion": 26, "abduction": -4}}, bell(-.05, None, .29), hips=.84, ua=[.0, -1, .26], elbow=6, line=[.35, -2, 1], limits=1, margin=5)
    HIGH = {"upper_arm": {"flexion": 84, "abduction": 22, "rotation": 40}, "forearm": {"flexion": 100}, "radius": {"supination": -150}}
    snatch("pull", 1, 5, 4, 0, {"upper_arm": {"flexion": 30, "abduction": 75, "rotation": -30}, "forearm": {"flexion": 100}, "radius": {"supination": -150}}, {}, ua=[-.9, -.05, .45], fa=[.30, -1, .42], shoulder=14)
    snatch("whip", 1, 10, 10, 3, {"upper_arm": {"flexion": 50, "abduction": 70, "rotation": 20}, "forearm": {"flexion": 95}, "radius": {"supination": -150}}, {}, ua=[-.85, .15, .45], fa=[.25, .65, .75], palm=(-.28, -.75, .65), shoulder=10)
    snatch("turn", 3, 22, 26, 9, HIGH, {}, ua=[-.55, .30, .80], fa=[.02, 1, .08], palm=(-.28, 0, 1), hips=.84, line=[.35, -2, 1])
    AIR = {"upper_arm": {"flexion": 168, "abduction": 8, "rotation": 30}, "forearm": {"flexion": 5}, "radius": {"supination": -150}}
    snatch("catch", 9, 50, 54, 17, AIR, {}, ua=[-.14, 1, .03], fa=[.0, 1, .0], palm=(-.28, 0, 1), hips=.765, shoulder=8, elbow=6, line=[.64, -1.25, 1])
    snatch("top", 1, 5, 4, 1, AIR, {}, ua=[-.12, 1, .03], fa=[.0, 1, .0], palm=(-.28, 0, 1), shoulder=8, elbow=6)
    snatch("half", 1, 6, 5, 1, {"upper_arm": {"flexion": 84, "abduction": 22, "rotation": 40}, "forearm": {"flexion": 100}, "radius": {"supination": -150}}, {}, ua=[-.55, .0, .80], fa=[.0, 1, -.02], palm=(-.28, 0, 1))
    snatch("rack", 1, 6, 5, 1, {"upper_arm": {"flexion": 24, "abduction": 20, "rotation": 20}, "forearm": {"flexion": 138}, "radius": {"supination": -150}}, {}, ua=[-.36, -1, .30], fa=[-.06, 1, .16], palm=(-.28, .1, 1))
    snatch("swing", 3, 10, 9, 2, {"upper_arm": {"flexion": 14, "abduction": 8}, "forearm": {"flexion": 80}, "radius": {"supination": -155}}, {}, ua=[-.22, -1, .12], fa=[.06, -.12, 1], palm=(-.28, -1, -.12))
    n = "dumbbell_snatch_"; LUA, LFA = [.42, -1, -.05], [.26, -1, .28]; H, BH = .174, .209
    snatch("low", 53, 124, 98, 18, {**LONG, "upper_arm": {"flexion": 54, "abduction": -12}}, bell(-.03, .29, .25), hips=.55, com=.085, lua=LUA, lfa=LFA, elbow=6, reachout=6, line=[.37, -.23, 1], limits=1, margin=4)
    snatch("knee", 42, 90, 68, 16, LONG, bell(-.04, .45, .27), hips=.68, lua=LUA, lfa=LFA, elbow=6, reachout=3, line=[.37, -.65, 1], limits=1, margin=5)
    snatch("hip", 20, 34, 26, 8, {**LONG, "upper_arm": {"flexion": 26, "abduction": -4}}, bell(-.05, None, .29), hips=.84, ua=[.0, -1, .26], elbow=6, line=[.35, -2, 1], limits=1, margin=5)
    HIGH = {"upper_arm": {"flexion": 84, "abduction": 22, "rotation": 40}, "forearm": {"flexion": 100}, "radius": {"supination": -150}}
    snatch("pull", 1, 5, 4, 0, {"upper_arm": {"flexion": 30, "abduction": 75, "rotation": -30}, "forearm": {"flexion": 100}, "radius": {"supination": -150}}, {}, ua=[-.9, .02, .36], fa=[.34, -1, .24], shoulder=14)
    snatch("whip", 1, 10, 10, 3, {"upper_arm": {"flexion": 30, "abduction": 100, "rotation": -5}, "forearm": {"flexion": 110}, "radius": {"supination": -150}}, {}, ua=[-.85, .45, .30], fa=[.78, .10, .50], palm=(-.20, -1, .15), shoulder=10)
    snatch("turn", 3, 22, 26, 9, HIGH, {}, ua=[-.68, .72, .26], fa=[.30, 1, -.04], palm=(-.28, 0, 1), hips=.84, line=[.35, -2, 1])
    AIR = {"upper_arm": {"flexion": 168, "abduction": 8, "rotation": 30}, "forearm": {"flexion": 5}, "radius": {"supination": -150}}
    snatch("catch", 9, 50, 54, 17, AIR, {}, ua=[-.14, 1, .03], fa=[.0, 1, .0], palm=(-.28, 0, 1), hips=.765, shoulder=8, elbow=6, line=[.76, -1.25, 1])
    snatch("top", 1, 5, 4, 1, AIR, {}, ua=[-.12, 1, .03], fa=[.0, 1, .0], palm=(-.28, 0, 1), shoulder=8, elbow=6)
    snatch("half", 1, 6, 5, 1, {"upper_arm": {"flexion": 84, "abduction": 22, "rotation": 40}, "forearm": {"flexion": 100}, "radius": {"supination": -150}}, {}, ua=[-.74, .36, .42], fa=[.30, 1, -.18], palm=(-.28, 0, 1))
    snatch("rack", 1, 6, 5, 1, {"upper_arm": {"flexion": 24, "abduction": 20, "rotation": 20}, "forearm": {"flexion": 138}, "radius": {"supination": -150}}, {}, ua=[-.36, -1, .30], fa=[-.06, 1, .16], palm=(-.28, .1, 1))
    snatch("swing", 3, 10, 9, 2, {"upper_arm": {"flexion": 14, "abduction": 8}, "forearm": {"flexion": 80}, "radius": {"supination": -155}}, {}, ua=[-.48, -1, .05], fa=[.42, -.35, .80], palm=(-.28, -1, -.25))
    clip("dumbbell_snatch", [(t, n + k, *w) for t, k, *w in ((0, "low"), (.4, "low"), (.8, "knee", 1), (1.1, "hip", 1), (1.35, "pull", 1), (1.55, "whip", 1), (1.72, "turn", 1), (2.0, "catch"), (2.1, "catch"), (2.6, "top"), (3.3, "top"), (3.75, "half", 1), (4.15, "rack", 1), (4.6, "swing", 1), (4.95, "hip", 1), (5.35, "knee", 1), (5.9, "low"))], 2.9, ["r"], loop=True)

    # ---- windmill: the dumbbell stays above the right shoulder, the hips go back to the right, the trunk tips to the left and the left hand slides down the left leg
    n = "dumbbell_windmill_"; X = .18; TURN = lambda a: [.137 * sin(radians(a)), 0, .137 * cos(radians(a))]; ROOT = ["flexion", "side_bend", "rotation"]
    STANCE = {"heel_r": [-X, 0, 0], "heel_l": [X, 0, 0], **{k: [x + TURN(a)[0], *TURN(a)[1:]] for k, x, a in (("ball_r", -X, 5), ("ball_l", X, 38))}}
    def mill(k, root, bend, turn, look, r, l, trunk, line, on, palm, knee, com, lean=0):  # on: where on the left leg the hand is; knee: how far out the left knee is
        pose(n + k, None, {**fingers("r", GRIP), **fingers("l", FLAT), "root": dict(zip(ROOT, root)), **{f"spine_0{i + 1}": {"side_bend": bend * s, "rotation": turn * q, "flexion": 1} for i, (s, q) in enumerate(((.1, .06), (.22, .09), (.25, .14), (.23, .4), (.2, .31)))},
            "neck_01": {"rotation": look * .2}, "neck_02": {"rotation": look * .28}, "head": {"rotation": look * .52}, **{f"{j}_r": v for j, v in r.items()}, **{f"{j}_l": v for j, v in l.items()},
            "upper_arm_r": {"flexion": 20, "abduction": 165 - lean, "rotation": 60}, "forearm_r": {"flexion": 4}, "radius_r": {"supination": -140}, "scapula_r": {"elevation": 4}, "upper_arm_l": {"flexion": 20, "abduction": 10}, "forearm_l": {"flexion": 8}, "radius_l": {"supination": -110}}, hold=FEET, reach=["thigh"])
        G[n + k] = {"free": {**ARMS, **LEGS3B, "root": ROOT, **({"spine": ["side_bend", "rotation"]} if k == "high" else {})}, "within": {"root": 40, "forearm": 8, "shin": 8, "thigh": 60, "spine_01": 1.5, **{f"spine_0{i}": 3 for i in range(2, 6)}}, "spread": .04, "bones": 30, "palms": 15, "soles": 40, **({"limits": .5, "margin": 2} if on else {}), "spots": {"on_leg": on or ["thigh_l", [0, 0, 0]]},
                    "meet": {"flat_palm_l>on_leg": [0, 0, 0]} if on else {}, "points": {**STANCE, **({"knee_l": [knee, None, None]} if knee else {})}, "faces": {**SOLES, **({"palm_face": palm} if palm else {}), **({} if on else {"palm_face_l": [-1, 0, 0]})}, "bone": {**({} if on else {"upper_arm_l>hand_l": [.24, -1, .12]}), "spine_01>neck_01": trunk, "upper_arm_l>upper_arm_r": line, "upper_arm_r>forearm_r": [0, 1, .02], "forearm_r>hand_r": [0, 1, 0]}, "com": com, "weigh": 4}
    LEG = lambda f, a, t, s, d: {"thigh": {"flexion": f, "abduction": a, "rotation": t}, "shin": {"flexion": s}, "foot": {"dorsiflexion": d}}
    mill("high", (1, 0, 14), 0, -10, -10, LEG(3, 14, -20, 3, 1), LEG(4, 16, 22, 4, 1), [0, 1, .02], [-1, .05, 0], None, [0, 0, 1], None, [0, .07])
    mill("q1", (14, 14, 20), 4, -12, -30, LEG(16, 8, -20, 3, 4), LEG(22, 26, 22, 5, 2), [.36, 1, .24], [-1, .45, .1], ["thigh_l", [.06, -.17, .09]], [0, 0, 1], None, [.01, .07], 20)
    mill("half", (28, 28, 26), 5, -9, -50, LEG(30, 2, -20, 3, 6), LEG(42, 36, 22, 6, 2), [.85, 1, .50], [-.85, .9, .25], ["thigh_l", [.04, -.33, .08]], None, None, [.02, .07], 45)
    mill("low", (40, 50, 26), 5, -11, -66, LEG(46, -6, -20, 3, 8), LEG(62, 46, 22, 8, 2), [1, .42, .50], [-.35, .9, .35], ["shin_l", [.02, -.05, .06]], None, None, [.03, .07], 75)
    clip("dumbbell_windmill", [(t, n + k, *w) for t, k, *w in ((0, "high"), (.4, "high"), (1.1, "q1", 1), (1.7, "half", 1), (2.5, "low"), (3.0, "low"), (3.8, "half", 1), (4.4, "q1", 1), (5.1, "high"))], 2.75, ["r"], loop=True)

    # ---- bench dip: hands on the front edge of the bench behind, legs out in front on the heels; the elbows bend straight back
    CURLED = {f"{f}_0{i}": {"flexion": v} for f in ("index", "middle", "ring", "little") for i, v in ((1, 38), (2, 34), (3, 20))}
    n = "bench_dip_"; E = -.345; T2 = .43; SETUPS["b3l_dip"] = across(E - .15, T2, .30)
    for k, root, ua, el, th, sh, y, z, pro in (("top", -5, -40, 56, 66, 26, .425, .20, -3), ("q1", -3, -44, 58, 72, 32, .39, .20, -4), ("half", 0, -56, 72, 80, 42, .33, .205, -6), ("q3", 2, -68, 88, 90, 52, .27, .205, -8), ("low", 5, -84, 108, 99, 62, .195, .205, -9)):
        pose(n + k, None, {**CURLED, "root": {"flexion": root}, "neck": {"flexion": -root / 2}, "thigh": {"flexion": th, "abduction": 1, "rotation": 4}, "shin": {"flexion": sh}, "foot": {"dorsiflexion": -38}, "scapula": {"protraction": pro}, "upper_arm": {"flexion": ua, "abduction": 8, "rotation": -20}, "forearm": {"flexion": el}, "radius": {"supination": -140}, "hand": {"flexion": -85}}, setup="b3l_dip", hold={"flat_palm": {"prop": "pad"}, **{f"b3l_edge_{x}": {"prop": "pad", "face": "front"} for x in "rl"}, "heel": fl}, reach=[])
        G[n + k] = {"free": {**ARMS, "scapula": ["protraction", "elevation"], "thigh": ["flexion", "abduction"], "shin": ["flexion"], "foot": ["dorsiflexion"], "root": ["flexion"]}, "within": {"scapula": 5, "root": 6, "shin": 25, "foot": 12}, "spread": .03, "palms": 30, "bones": 30, "even": True, "limits": .5, "spots": {**HIPMID, **EDGE},
                    "points": {**side("flat_palm", .20, T2 + .002, None), **side("edge", None, None, E), **side("heel", .09, 0, E + .93), "hipmid": [0, y, E + z]}, "faces": {"palm_face": DOWN, "palm_face_l": DOWN}, "bone": {**two("hand", "middle_01", .05, -.05, 1)}}
    clip("bench_dip", [(t, n + k, *w) for t, k, *w in ((0, "top"), (.3, "top"), (.75, "q1", 1), (1.1, "half", 1), (1.45, "q3", 1), (1.9, "low"), (2.15, "low"), (2.6, "q3", 1), (2.9, "half", 1), (3.2, "q1", 1), (3.7, "top"))], 2.0, loop=True, setup="b3l_dip")
