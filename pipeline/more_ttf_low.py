"""Second round for dumbbell figures of the legs, hips and trunk: the goblet hold close to the breastbone, level dumbbells, and some depths and places as in TalktoFit's right form.
It is read after every file that starts from these poses, so the figures made from them stay as they were."""
from copy import deepcopy
from math import cos, radians, sin

def add(L):
    P, C, G, M, SETUPS = (L[k] for k in ("P", "C", "G", "M", "SETUPS"))
    bare = lambda j: j[:-2] if j[-2:] in ("_r", "_l") else j
    both = lambda a, b, v: {f"{a}_r>{b}_r": [-v[0], *v[1:]], f"{a}_l>{b}_l": list(v)}
    def own(k): P[k] = deepcopy(P[k]); G[k] = deepcopy(G[k]); return P[k], G[k]

    # ---- one upright dumbbell against the chest: the upper arms at the ribs, the palms on the lower edge of the top plate and the fingers round it (the hold of the goblet squat in more_ttf_legs)
    FINGERS = {"index": (56, 29, 16), "middle": (34, 26, 11), "ring": (22, 24, 9), "little": (24, 25, 11)}
    CLASP = {**{f"{f}_0{i + 1}": {"flexion": v} for f, a in FINGERS.items() for i, v in enumerate(a)}, "thumb_01": {"flexion": 11, "abduction": 12, "rotation": -9}, "thumb_02": {"flexion": 12}, "thumb_03": {"flexion": 21},
             "upper_arm": {"flexion": 12, "abduction": 4, "rotation": -40}, "forearm": {"flexion": 112}, "radius": {"supination": -50}, "hand": {"deviation": -8, "flexion": -52}}
    def clasp(k, lean=0, far=.245, high=-.027, turn=0):
        """The hands in pose k, whose trunk leans `lean` degrees; `far` in front of the upper back joint and `high` above it are the palms; the dumbbell tips forward by `turn` degrees."""
        t, u = radians(lean), radians(turn); p, g = own(k); p["angles"] = {**{j: v for j, v in p["angles"].items() if bare(j) not in CLASP}, **deepcopy(CLASP)}
        if "same" in g or "mirror" in g: return
        tip = lambda v: [v[0], v[1] * cos(u) - v[2] * sin(u), v[1] * sin(u) + v[2] * cos(u)]
        g["spots"] = {**g.get("spots", {}), "chest_r": ["spine_05", [-.063, high, far]], "chest_l": ["spine_05", [.063, high, far]]}; g["meet"] = {"flat_palm_r>chest_r": [0, 0, 0], "flat_palm_l>chest_l": [0, 0, 0]}
        g["faces"] = {**g["faces"], "palm_face": tip([.92, .40, 0]), "palm_face_l": tip([-.92, .40, 0])}; g["palms"] = 40
        g["bone"] = {**{j: v for j, v in g["bone"].items() if "arm" not in j}, **both("upper_arm", "forearm", [.27, -cos(t), -sin(t) + .08]), **both("hand", "middle_01", tip([.20, .38, .90]))}
        g["within"] = {**g["within"], "upper_arm": 40, "forearm": 40, "hand": 60, "radius": 60}; g |= {"limits": min(1, g.get("limits", 1)), "margin": max(2, g.get("margin", 2))}
    tips = lambda k: P[k]["angles"]["root"]["flexion"]
    for n in ("dumbbell_lateral_lunge", "dumbbell_cossack_squat", "goblet_bulgarian_split_squat"):
        for k in {k[1] for k in C[n]["keys"]}: clasp(k, tips(k), .243 + .0006 * tips(k), turn=.4 * tips(k) if "lateral" in n else 0)
    for k, lean in (("top", 1), ("q1", 22), ("mid", 44), ("low", 67)): clasp("dumbbell_good_morning_" + k, lean, .243 + .0002 * lean, turn=lean * 1.0)
    G["dumbbell_good_morning_top"]["weigh"] = 2.5; P["dumbbell_good_morning_top"]["angles"] |= {f"foot_{x}": {"dorsiflexion": 5} for x in "rl"}

    # ---- lateral lunge: the hips move over the stepping leg, its knee over its foot; that foot stays level in the air
    n = "dumbbell_lateral_lunge_"
    for m, x, y, right, left in (("land", -.06, .735, None, None), ("push", -.06, .735, None, None), ("q1", -.16, .70, .495, 0), ("half", -.265, .645, .548, -.068), ("q3", -.34, .595, .580, -.098), ("low", -.38, .56, .595, -.125)):
        g = G[n + m]; g["points"] = {**g["points"], "hipmid": [x, y, None], "heel_r": [-.58, .002, 0], "ball_r": [-.645, 0, .121], **({"knee_r": [-right, None, None], "knee_l": [left, None, None]} if right else {})}
    g = G[n + "near"]; g["points"] = {**g["points"], "heel_r": [-.57, .045, 0], "ball_r": [-.63, .043, None]}
    for k in {k[1] for k in C[n[:-1]]["keys"]}:  # the standing foot turned out a little, so that it need not turn as the hips move away
        g = G[k]; q = g.get("points", {})
        if "ball_l" in q: q["ball_l"] = [.125, 0, .133]
        if "ball_r" in q and abs(q["ball_r"][0] + .105) < .001 and k[len(n):] in ("stand", "go", "shift"): q["ball_r"] = [-.125, 0, .133]
    G[n + "off"]["points"]["ball_r"] = [-.125, .025, .133]; G[n + "lift"]["points"]["ball_r"] = [-.135, .098, .122]
    for m in ("lift", "reach"): G[n + m]["faces"] = {**G[n + m]["faces"], "sole_r": [0, 1, -.0145]}; G[n + m]["points"]["ball_r"][1] = G[n + m]["points"]["heel_r"][1] - .002; G[n + m]["margin"] = 7

    # ---- Cossack squat: the trunk leans forward only; the spine takes up what the pelvis tilts to the side
    for m, tip, side in (("q1", 8, 0), ("half", 15, 2), ("q3", 20, 4), ("low", 23, 5)):
        for k in {k[1] for k in C["dumbbell_cossack_squat"]["keys"] if k[1].endswith("_" + m)}:
            p, g = P[k], G[k]; p["angles"]["root"] = {"flexion": tip}; p["angles"]["neck"] = {"flexion": -tip / 7}
            g["free"] = {**g["free"], "spine": ["side_bend"]}; g["within"] = {**g["within"], "spine": 14}
            g["bone"]["spine_01>neck_01"] = [0, cos(radians(tip)), sin(radians(tip))]; g["bone"]["spine_04>neck_01"] = [0, cos(radians(tip)), sin(radians(tip))]

    # ---- level dumbbells: the handle of each is a line from the middle of the grip to a place 20 cm along it
    ENDS = {f"{k}_{x}": [f"hand_{x}", [m * o[0], *o[1:]]] for x, m in (("r", 1), ("l", -1)) for k, o in (("hub", [-.0247, -.0639, .0456]), ("bar", [.1696, -.0179, .0580]))}
    def level(k, across, sides="rl", hang=None):
        """across: the handles lie from side to side, otherwise from front to back."""
        p, g = own(k); g["spots"] = {**g.get("spots", {}), **ENDS}; g["meet"] = {**g.get("meet", {}), **{f"bar_{x}>hub_{x}": [(-.2 if x == "r" else .2), 0, 0] if across else [0, 0, -.2] for x in sides}}
        if hang: g["bone"] = {**g["bone"], **both("upper_arm", "forearm", hang[0]), **both("forearm", "hand", hang[1])}
    for m, h in (("top", ([.20, -1, .28], [.10, -1, .37])), ("q1", ([.17, -1, .21], [.08, -1, .28])), ("mid", ([.13, -1, .04], [.06, -1, .10])), ("low", ([.12, -1, -.05], [.05, -1, .0]))): level("b_stance_deadlift_" + m, True, hang=h)
    for m, h in (("stand", ([.15, -1, .31], [.08, -1, .38])), ("go", ([.15, -1, .31], [.08, -1, .38])), ("q1", ([.14, -1, .24], [.07, -1, .31])), ("mid", ([.12, -1, .06], [.06, -1, .12])), ("low", ([.12, -1, -.05], [.06, -1, .0]))): level("single_leg_deadlift_" + m, True, hang=h)
    for k in ("incline_row_low", "incline_row_top", "row_palms_in_low", "row_palms_in_top"): level(k, False)
    for m, u, f in (("low", [.33, -.91, -.21], [.07, -.97, .24]), ("top", [.25, .43, -.87], [.02, -.99, .07])): g = G["row_palms_in_" + m]; g["bone"] = {**g["bone"], **both("upper_arm", "forearm", u), **both("forearm", "hand", f)}  # the elbows a little closer to the ribs
    for k, by in (("row_low", -17), ("row_top", -21)): P[k] = deepcopy(P[k]); P[k]["angles"]["hand_l"] = {"flexion": 0, "deviation": by}  # the arm with the dumbbell keeps its angles; only the wrist turns

    # ---- goblet split squat with the rear foot on the bench: the foot keeps its place and slant on the pad, the front thigh comes nearly level
    n = "goblet_bulgarian_split_squat_"; TOE = .163 - .75; s = radians(38)
    for k, lean, y, z, hl, kl, al in (("top", 5, .85, -.03, 2, 110, -36), ("q0", 6, .81, -.03, 0, 110, -30), ("q1", 7, .75, -.03, -4, 110, -22), ("half", 9, .655, -.035, -11, 112, -8), ("q3", 12, .565, -.04, -18, 114, 6), ("low", 14, .49, -.045, -23, 116, 16)):
        p, g = P[n + k], G[n + k]; p["angles"] |= {"root": {"flexion": lean}, "neck": {"flexion": -lean / 5}, "thigh_l": {"flexion": hl, "abduction": 3}, "shin_l": {"flexion": kl}, "foot_l": {"dorsiflexion": al}}
        g["points"] |= {"hips": [-.083, y, z], "ball_l": [.10, .480, TOE], "heel_l": [.09, .480 + .137 * sin(s), TOE + .137 * cos(s)]}; g["within"] |= {"foot_l": 26}; g["bone"]["spine_01>neck_01"] = [0, 1, sin(radians(lean))]
    for q in SETUPS["b18dum_split"]["props"]: q["at"][2] = round(q["at"][2] + .03, 3)

    # ---- hip thrust on one leg: the dumbbell in the crease of the hips, the hips near the floor at the start, the chin a little in; the body stays square to the bench
    LAP = (.018, .190)
    for k, chin in (("low", 11), ("mid", 8), ("top", 5)):
        p, g = own("thrust_" + k); p["angles"]["neck"] = {"flexion": chin}
        g["spots"] = {**g["spots"], "bell_r": ["pelvis", [-.19, LAP[0], LAP[1] + .015]], "bell_l": ["pelvis", [.19, LAP[0], LAP[1] + .015]], "hipmid": ["pelvis", [0, 0, 0]]}
        g["free"] = {**g["free"], "thigh_r": ["flexion", "abduction", "rotation"], "shin_r": ["flexion", "rotation"]}
        g["points"] = {**g["points"], "hipmid": [0, None, None], "heel_r": [-.10, 0, None], "ball_r": [-.115, 0, .13]}
    p, g = P["thrust_low"], G["thrust_low"]; p["angles"] |= {"root": {"flexion": -41}, "thigh_r": {"flexion": 92, "abduction": -2}, "thigh_l": {"flexion": 66, "abduction": 2}}
    g["within"] = {"root": 8, "thigh_r": 30, "shin_r": 30}; g["bone"] = {"pelvis>neck_01": [0, .72, -.69]}; g["points"]["hipmid"] = [0, .265, None]
    P["thrust_top"]["angles"] |= {"root": {"flexion": -86}, "thigh_r": {"flexion": 5, "abduction": -3}}
    for k, z, free, a, b in (("low", -.75, 57, [.70, -.41, .57], [-.69, .18, .70]), ("mid", -.775, 42, [.62, -.07, .78], [-.60, .35, .72]), ("top", -.80, 15, [.53, .17, .83], [-.53, .46, .72])):  # the shoulders stay nearly where they are on the bench, so that the shin ends upright; the elbows out to the sides
        p, g = P["thrust_" + k], G["thrust_" + k]; p["angles"]["thigh_l"] = {**p["angles"]["thigh_l"], "flexion": free}; g["points"]["back_spot"] = [0, g["points"]["back_spot"][1], z]
        g["bone"] = {**g.get("bone", {}), **both("upper_arm", "forearm", a), **both("forearm", "hand", b)}; g["bones"] = 8
    M["single_leg_thrust"] = {**M["single_leg_thrust"], "bells": [{"joint": "pelvis", "at": [0, *LAP], "axis": [1, 0, 0]}]}

    # ---- side plank: the hips stay up; they rise and sink by about a centimetre, as in breathing
    n = "dumbbell_side_plank_"; p, g = own(n + "top"); g["points"]["hipmid"][1] = .352; g["bone"]["upper_arm_r>forearm_r"] = [0, -1, 0]
    P[n + "low"] = deepcopy(p); G[n + "low"] = {**deepcopy(g), "like": [n + "top", ["elbow_r", "foot_edge_r"]], "points": {"hipmid": [None, .340, None]}}
    P[n + "go"] = {**deepcopy(p), "hold": P[n + "go"]["hold"]}
    C["dumbbell_side_plank"] = {**C["dumbbell_side_plank"], "keys": [(0, n + "go"), (.2, n + "low"), (2.2, n + "top"), (2.6, n + "top"), (4.6, n + "low")]}; M["dumbbell_side_plank"] = {**M["dumbbell_side_plank"], "mid": 2.4}

    # ---- calf raise: higher on the ball of the foot
    for k, foot, toe, heel in (("mid", -12, 20, .137), ("top", -46, 50, .214)):
        p, g = own("single_leg_calf_raise_" + k); p["angles"]["foot_r"] = {"dorsiflexion": foot, "inversion": 4}; p["angles"]["toes_r"] = {"extension": toe}; g["points"]["heel_r"][1] = heel

    # ---- leg curl: the upper arms hang beside the bench, the hands hold its sides further ahead; the face looks down
    for k in ("low", "mid", "top"):
        p, g = own("dumbbell_leg_curl_" + k); p["angles"] |= {"neck": {"flexion": -4}, "upper_arm": {"flexion": 105, "abduction": 20, "rotation": -20}, "forearm": {"flexion": 72}}
        g["bone"] = {**g["bone"], **both("upper_arm", "forearm", [.42, -.87, .22])}
        g["points"] |= {"palm_r": [-.184, .393, 1.60], "palm_l": [.184, .393, 1.60], **{f"{q}_{x}": [m * v, *g["points"][f"{q}_{x}"][1:]] for q, v in (("heel", .066), ("ball", .060), ("knee", .062)) for x, m in (("r", -1), ("l", 1))}}; g["within"] |= {"upper_arm": 50, "thigh": 16, "shin": 16}; p["angles"]["thigh"] = {**p["angles"]["thigh"], "abduction": -5}

    M["dumbbell_leg_curl"] = {**M["dumbbell_leg_curl"], "bells": [{"joint": "foot_r", "at": [.038, .013, .07], "own": [.085, 1, 0]}]}

    # ---- sit-up: less rounded at the top, the dumbbell higher in front of the chest
    n = "dumbbell_sit_up_"
    for k, root, spine, up_, ahead in (("low", None, None, 0, .40), ("off", None, None, 0, .40), ("q1", None, None, 0, .395), ("q2", -74, (8, 8, 8, 8, 7), .05, .395), ("mid", -62, (10, 10, 10, 7, 7), .09, .395), ("q3", -37, (7, 7, 7, 6, 5), .13, .395), ("top", -21, (4, 4, 4, 3, 3), .15, .395)):
        p, g = own(n + k)
        if spine: p["angles"]["root"] = {"flexion": root}; p["angles"] |= {f"spine_0{j + 1}": {"flexion": f} for j, f in enumerate(spine)}
        for x in "rl": g["spots"]["bell_" + x] = [g["spots"]["bell_" + x][0], [.063 if x == "l" else -.063, .02 + up_, ahead]]
        t = radians((tips(n + k)) + sum(P[n + k]["angles"][f"spine_0{j + 1}"]["flexion"] for j in range(5))); w = {"mid": .60, "q3": .55, "top": .50}.get(k)
        if w: g["bone"] = {**g["bone"], **both("upper_arm", "forearm", [.24, -w * cos(t) - .83 * sin(t), .83 * cos(t) - w * sin(t)])}
        up, front = (cos(t), sin(t)), (-sin(t), cos(t)); way = lambda a, b, c: [a, *(b * u + c * v for u, v in zip(up, front))]  # a across, b towards the head, c ahead of the chest
        p["angles"] |= {j: v for j, v in CLASP.items() if j[:5] in ("index", "middl", "ring_", "littl", "thumb")}
        g["faces"] |= {"palm_face": way(.92, .40, 0), "palm_face_l": way(-.92, .40, 0)}; g["bone"] = {**g["bone"], **both("hand", "middle_01", way(.20, .38, .90))}; g["within"] |= {"hand": 60}
        p["angles"] |= {"little_01": {"flexion": 12}, "little_02": {"flexion": 16}, "little_03": {"flexion": 6}}
