"""Poses and clips of every exercise, written as a motion file for human-muscle-rig. See README.md in this folder."""
import json, os, sys

FLAT = {f"{f}_01": {"flexion": -12} for f in ("index", "middle", "ring", "little")}
GRIP = {"index_01": {"flexion": 75}, "index_02": {"flexion": 51}, "index_03": {"flexion": 49}, "middle_01": {"flexion": 69}, "middle_02": {"flexion": 81}, "middle_03": {"flexion": 31},
        "ring_01": {"flexion": 63}, "ring_02": {"flexion": 72}, "ring_03": {"flexion": 35}, "little_01": {"flexion": 43}, "little_02": {"flexion": 60}, "little_03": {"flexion": 47},
        "thumb_01": {"flexion": -12, "abduction": 33, "rotation": 1}, "thumb_02": {"flexion": 37}, "thumb_03": {"flexion": 48}}
P, C = {}, {}
MADE = {}  # pose name: the file that defines it

def fingers(side, table):
    return {f"{k}_{side}": v for k, v in table.items()}

def pose(name, base=None, angles=None, **kw):
    p = {}
    if base: p["base"] = base
    if angles: p["angles"] = angles
    p.update(kw)
    f, files = sys._getframe(1), []
    while f: files.append(os.path.basename(f.f_code.co_filename)); f = f.f_back
    here = next((n for n in files if n.startswith("more_")), "batches.py" if "batches.py" in files else "poses.py")
    if MADE.setdefault(name, here) != here: sys.exit(f"Two poses are called {name}: in {MADE[name]} and in {here}. Rename one.")
    P[name] = p

FEET = {"heel": {"prop": "floor"}, "ball": {"prop": "floor"}}
SETUPS = {}
# where the pullover lies on the bench: between the shoulder blades, not on them, for they move with the arms
PLACES = {"mid_back": {"joint": "spine_03", "at": [0, 0.146, -0.184], "facing": [0, 0, -1], "region": ["spine_02", "spine_03", "spine_04", "spine_05"], "within": 0.12}}

# ---- one-arm row: right knee, shin and hand on the bench, left foot on the floor, dumbbell in the left hand
SETUPS["row_bench"] = {"props": [
    {"id": "pad", "kind": "box", "at": [-0.09, 0.385, 1.04], "size": [0.28, 0.07, 1.32], "finish": "rubber", "edge": 0.02},
    {"id": "leg_a", "kind": "box", "at": [-0.09, 0.175, 1.53], "size": [0.05, 0.35, 0.05], "finish": "steel", "edge": 0.005},
    {"id": "leg_b", "kind": "box", "at": [-0.09, 0.175, 0.63], "size": [0.05, 0.35, 0.05], "finish": "steel", "edge": 0.005},
    {"id": "foot_a", "kind": "box", "at": [-0.09, 0.02, 1.53], "size": [0.34, 0.04, 0.06], "finish": "steel", "edge": 0.005},
    {"id": "foot_b", "kind": "box", "at": [-0.09, 0.02, 0.63], "size": [0.34, 0.04, 0.06], "finish": "steel", "edge": 0.005}]}
ROW_HOLD = {"flat_palm_r": {"prop": "pad"}, "knee_r": {"prop": "pad"}, 
            "heel_l": {"prop": "floor"}, "ball_l": {"prop": "floor"}}
def row(arm):
    a = {"root": {"flexion": 86}, "spine": {"flexion": -1}, "neck": {"flexion": -9},
         "thigh_r": {"flexion": 72, "abduction": 3}, "shin_r": {"flexion": 78}, "foot_r": {"dorsiflexion": -55}, "toes_r": {"extension": -30},
         "thigh_l": {"flexion": 99, "abduction": 14, "rotation": 6}, "shin_l": {"flexion": 38}, "foot_l": {"dorsiflexion": 25, "inversion": -8},
         "upper_arm_r": {"flexion": 62, "abduction": 8, "rotation": -33}, "forearm_r": {"flexion": 55},
         "radius_r": {"supination": -130}, "hand_r": {"flexion": -86, "deviation": 4}, **fingers("r", FLAT), **fingers("l", GRIP)}
    a.update(arm); return a
pose("row_low", None, row({"upper_arm_l": {"flexion": 76, "abduction": 0}, "forearm_l": {"flexion": 5},
     "radius_l": {"supination": -80}, "hand_l": {"flexion": 0}, "scapula_l": {"protraction": 10}}),
     setup="row_bench", hold=ROW_HOLD, reach=["thigh_l", "upper_arm_r"])
pose("row_top", "row_low", {"upper_arm_l": {"flexion": -22, "abduction": 6}, "forearm_l": {"flexion": 88},
     "radius_l": {"supination": -80}, "scapula_l": {"protraction": -13}, "hand_l": {"flexion": 0}})
C["one_arm_row"] = dict(setup="row_bench", keys=[(0, "row_low"), (.25, "row_low"), (1.35, "row_top"), (1.75, "row_top")])

# ---- pullover: across the bench, upper back on it, both palms under the top plate of one dumbbell
SETUPS["cross_bench"] = {"props": [
    {"id": "pad", "kind": "box", "at": [0, 0.395, -1.21], "size": [1.20, 0.07, 0.28], "finish": "rubber", "edge": 0.02},
    {"id": "leg_a", "kind": "box", "at": [0.48, 0.18, -1.21], "size": [0.05, 0.36, 0.05], "finish": "steel", "edge": 0.005},
    {"id": "leg_b", "kind": "box", "at": [-0.48, 0.18, -1.21], "size": [0.05, 0.36, 0.05], "finish": "steel", "edge": 0.005},
    {"id": "foot_a", "kind": "box", "at": [0.48, 0.02, -1.21], "size": [0.06, 0.04, 0.34], "finish": "steel", "edge": 0.005},
    {"id": "foot_b", "kind": "box", "at": [-0.48, 0.02, -1.21], "size": [0.06, 0.04, 0.34], "finish": "steel", "edge": 0.005}]}
pose("pullover_top", None, {"root": {"flexion": -84}, "spine": {"flexion": 0}, "neck": {"flexion": 6},
     "upper_arm": {"flexion": 88, "abduction": 4, "rotation": -45}, "forearm": {"flexion": 42}, "radius": {"supination": -100},
     "hand": {"flexion": -60}, "scapula": {"protraction": 8},
     "thigh": {"flexion": 8, "abduction": 8, "rotation": 5}, "shin": {"flexion": 92}, "foot": {"dorsiflexion": 2}},
     setup="cross_bench", hold={"mid_back": {"prop": "pad"}, **FEET}, reach=["thigh"])
pose("pullover_low", "pullover_top", {"upper_arm": {"flexion": 160, "abduction": 4, "rotation": -45}, "hand": {"flexion": -20}, "scapula": {"protraction": 0}})
C["pullover"] = dict(setup="cross_bench", keys=[(0, "pullover_top"), (.3, "pullover_top"), (1.3, "pullover_mid", 1), (2.3, "pullover_low"), (2.6, "pullover_low")])

# ---- Romanian deadlift
ARM = {"upper_arm": {"flexion": 4, "abduction": -4}, "forearm": {"flexion": 5}, "radius": {"supination": -105}}
def rdl(t, thigh, shin, foot, neck, arm):
    return {"root": {"flexion": t}, "neck": {"flexion": neck}, "thigh": {"flexion": thigh, "abduction": 4, "rotation": 3},
            "shin": {"flexion": shin}, "foot": {"dorsiflexion": foot},
            "upper_arm": {"flexion": arm, "abduction": 1}, "forearm": {"flexion": 5}, "radius": {"supination": -98}}
for n, v in dict(rdl_top=(1, 3, 4, 2, 0, 11), rdl_mid=(36, 45, 12, 3, -6, 33), rdl_low=(74, 91, 19, 2, -11, 67)).items():
    pose(n, "bar_grip", rdl(*v), hold=FEET, reach=["thigh"])
C["romanian_deadlift"] = dict(loop=True, keys=[(0, "rdl_top"), (.3, "rdl_top"), (1.4, "rdl_mid", 1), (2.5, "rdl_low"), (2.8, "rdl_low"), (3.6, "rdl_mid", 1), (4.4, "rdl_top")])

# ---- curl
LEGS = {"thigh": {"flexion": 4, "abduction": 3, "rotation": 4}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 1}}
pose("curl_low", "bar_grip", {**LEGS, "upper_arm": {"flexion": 2, "abduction": 3, "rotation": 2}, "forearm": {"flexion": 8}, "radius": {"supination": -14}, "hand": {"flexion": 0, "deviation": -6}},
     hold=FEET, reach=["thigh"])
pose("curl_top", "curl_low", {"upper_arm": {"flexion": 8, "abduction": 5, "rotation": 15}, "forearm": {"flexion": 128}, "hand": {"flexion": 4, "deviation": -12}})
C["biceps_curl"] = dict(loop=True, keys=[(0, "curl_low"), (.25, "curl_low"), (1.4, "curl_top"), (1.7, "curl_top"), (3.4, "curl_low")])

# ---- bridge
pose("bridge_low", "glute_bridge", {"root": {"flexion": -91}, "neck": {"flexion": 2}, "spine": {"flexion": 2},
     "upper_arm": {"flexion": -4, "abduction": 14, "rotation": -48}, "thigh": {"flexion": 43, "abduction": 3.2, "rotation": 7.7}, "shin": {"flexion": 110, "rotation": -20}},
     hold={"upper_back": {"prop": "floor"}, **FEET}, reach=["thigh"])
pose("bridge_top", "glute_bridge", hold={"upper_back": {"prop": "floor"}, **FEET}, reach=["thigh"])
C["bridge"] = dict(keys=[(0, "bridge_low"), (.4, "bridge_low"), (2.4, "bridge_top"), (3.9, "bridge_top")])

# ---- downward dog
H4 = {"flat_palm": {"prop": "floor"}, "ball": {"prop": "floor"}}
pose("dog_low", None, {"root": {"flexion": 100}, "spine": {"flexion": 2}, "neck": {"flexion": 4}, "upper_arm": {"flexion": 128, "abduction": 4, "rotation": -30},
     "forearm": {"flexion": 0}, "radius": {"supination": -130}, "hand": {"flexion": -78}, **FLAT,
     "thigh": {"flexion": 108, "abduction": 7}, "shin": {"flexion": 68, "rotation": -12}, "foot": {"dorsiflexion": 30, "inversion": 18}, "toes": {"extension": 45}}, hold=H4, reach=["upper_arm"])
pose("dog_top", None, {"root": {"flexion": 134}, "spine": {"flexion": 0}, "neck": {"flexion": 9}, "upper_arm": {"flexion": 168, "abduction": 4, "rotation": -30},
     "forearm": {"flexion": 0}, "radius": {"supination": -130}, "hand": {"flexion": -56}, **FLAT,
     "thigh": {"flexion": 102, "abduction": 3}, "shin": {"flexion": 4}, "foot": {"dorsiflexion": 14, "inversion": 9}, "toes": {"extension": 22}}, hold=H4, reach=["upper_arm"])
# the start is on hands and knees with the toes tucked; the knees lift, then the legs straighten
pose("dog_table", None, {"root": {"flexion": 90}, "spine": {"flexion": 0}, "neck": {"flexion": 12}, "upper_arm": {"flexion": 110, "abduction": 4, "rotation": -30},
     "forearm": {"flexion": 0}, "radius": {"supination": -130}, "hand": {"flexion": -70}, **FLAT,
     "thigh": {"flexion": 88, "abduction": 8}, "shin": {"flexion": 99, "rotation": -22}, "foot": {"dorsiflexion": 33, "inversion": 20}, "toes": {"extension": 70}},
     hold={"flat_palm": {"prop": "floor"}, "knee": {"prop": "floor"}, "ball": {"prop": "floor"}}, reach=["upper_arm"])
C["downward_dog"] = dict(keys=[(0, "dog_table"), (.6, "dog_leave"), (1.0, "dog_off", 1), (1.35, "dog_lift", 1), (1.7, "dog_near", 1), (2.05, "dog_low", 1), (2.6, "dog_q1", 1), (3.1, "dog_mid", 1), (3.6, "dog_q3", 1), (4.4, "dog_top"), (6.2, "dog_top")])

# ---- cobra
HC = {"flat_palm": {"prop": "floor"}, "hips_front": {"prop": "floor"}, "toes": {"prop": "floor"}}
pose("cobra_low", None, {"root": {"flexion": 90}, "spine_04": {"flexion": -3.5}, "neck": {"flexion": -4}, "upper_arm": {"flexion": -38, "abduction": 14, "rotation": -10}, "forearm": {"flexion": 122},
     "radius": {"supination": -150}, "hand": {"flexion": -85}, **FLAT, "foot": {"dorsiflexion": -58}, "toes": {"extension": -28}}, hold=HC, reach=["upper_arm"])
pose("cobra_top", None, {"root": {"flexion": 82}, "chains": None, "neck": {"flexion": -8}, "upper_arm": {"flexion": 28, "abduction": 8, "rotation": -20}, "forearm": {"flexion": 45},
     "radius": {"supination": -140}, "hand": {"flexion": -82}, **FLAT, "thigh": {"flexion": -8}, "foot": {"dorsiflexion": -58}, "toes": {"extension": -28}}, hold=HC, reach=["upper_arm"])
del P["cobra_top"]["angles"]["chains"]
P["cobra_top"]["angles"].update({f"spine_0{i+1}": {"flexion": v} for i, v in enumerate([-10, -10, -10, -8, -7])})

C["cobra"] = dict(keys=[(0, "cobra_low"), (.4, "cobra_low"), (1.5, "cobra_mid", 1), (2.6, "cobra_top"), (4.2, "cobra_top")])

# ---- warrior 2, to the right as the catalogue's steps say (the photo shows the same side)
def war(tr, sr, fr, tl, sl, fl):
    return {"root": {"rotation": -18}, "spine": {"rotation": 1}, "upper_arm": {"abduction": 88, "rotation": -8}, "radius": {"supination": -84}, "forearm": {"flexion": 0},
            "neck_01": {"rotation": -13}, "neck_02": {"rotation": -18}, "head": {"rotation": -34},
            "thigh_r": tr, "shin_r": sr, "foot_r": fr, "thigh_l": tl, "shin_l": sl, "foot_l": fl}
pose("warrior_high", None, war({"flexion": 22, "abduction": 34, "rotation": 50}, {"flexion": 6}, {"dorsiflexion": -8}, {"flexion": -8, "abduction": 36, "rotation": 4}, {"flexion": 2}, {"dorsiflexion": 0, "inversion": -20}), hold=FEET, reach=["thigh_r"])
pose("warrior_low", None, war({"flexion": 62, "abduction": 56, "rotation": 40}, {"flexion": 82}, {"dorsiflexion": 4}, {"flexion": -14, "abduction": 48, "rotation": 4}, {"flexion": 2}, {"dorsiflexion": 4, "inversion": -25}), hold=FEET, reach=["thigh_r"])
C["warrior_2"] = dict(keys=[(0, "warrior_high"), (.4, "warrior_high"), (1.0, "warrior_q1", 1), (1.5, "warrior_mid", 1), (2.0, "warrior_q3", 1), (2.7, "warrior_low"), (4.2, "warrior_low")])

M = {"one_arm_row": {"bells": ["l"], "mid": 1.5}, "pullover": {"bells": ["both"], "mid": 2.5}, "romanian_deadlift": {"bells": ["r", "l"], "mid": 2.6}, "biceps_curl": {"bells": ["r", "l"], "mid": 1.5}, "bridge": {"mid": 3.5},
     "downward_dog": {"mid": 5.5}, "cat_cow": {"mid": 3}, "cobra": {"mid": 4}, "warrior_2": {"mid": 4}}  # dumbbells, and the moment of the second photo

# ---- where hands, feet and weight must be (solve.py turns these into angles). x: the figure's left, y: up, z: its front
DOWN, UP = [0, -1, 0], [0, 1, 0]
G = {}
ARM_R = {"upper_arm_r": ["flexion", "abduction", "rotation"], "forearm_r": ["flexion"], "radius_r": ["supination"], "hand_r": ["flexion", "deviation"]}
ARMS = {k[:-2]: v for k, v in ARM_R.items()}
LEGS3 = {"thigh": ["flexion", "abduction", "rotation"], "shin": ["flexion", "rotation"], "foot": ["dorsiflexion", "inversion"]}
def both(point, x, y, z): return {f"{point}_r": [None if x is None else -x, y, z], f"{point}_l": [x, y, z]}
PALMS = {"palm_face": DOWN, "palm_face_l": DOWN}
for n in ("row_low",):
    G[n] = {"free": {**ARM_R, "root": ["flexion", "rotation", "side_bend"], "thigh_r": ["flexion", "abduction"], "shin_r": ["flexion"], "foot_r": ["dorsiflexion"], "thigh_l": LEGS3["thigh"], "shin_l": ["flexion"], "foot_l": LEGS3["foot"]},
            "points": {"flat_palm_r": [-.10, .42, 1.52], "knee_r": [-.08, .425, .93], "instep_r": [None, .478, None], "heel_l": [.235, 0, .93], "ball_l": [.263, 0, 1.065]}, "com": [.10, None], "weigh": 3, "limits": 3, "margin": 4, "faces": {"palm_face": DOWN, "sole_l": UP},
            "bone": {"thigh_r>shin_r": [-.06, -1, -.26], "spine_01>neck_01": [0, .05, 1], "upper_arm_r>forearm_r": [-.2, -.85, -.48]}}
for n, y, z, face, line in (("pullover_top", None, None, [0, 1, 0], [1, -.12]), ("pullover_mid", None, None, [0, 1, 0], [.62, -.8]), ("pullover_low", None, None, [0, .6, -.8], [-.04, -1])):
    G[n] = {"free": {k: v for k, v in ARMS.items() if k != "forearm"}, "spread": .1, "palms": 20, "points": both("flat_palm", .055, y, z), "faces": {"palm_face": face, "palm_face_l": face}, "bone": {"upper_arm_r>hand_r": [.3, *line], "upper_arm_l>hand_l": [-.3, *line]}, "bones": 60}
def dog(n, heel, knee=None):
    start = heel is None  # hands and knees, and the knees leaving the floor: the toes are tucked and free to bend
    G[n] = {"soles": 20, "within": {"thigh": 20, "shin": 20, "foot": 25, "toes": 18 if knee else 45, "root": 12}, "free": {**ARMS, "thigh": ["flexion", "abduction", "rotation"] if start else ["flexion", "abduction"], "shin": ["flexion"], "foot": ["dorsiflexion"], **({"toes": ["extension"]} if start else {}), "root": ["flexion"], "scapula": ["upward"]},
            "points": {**both("flat_palm", .21, 0, 1.40), **both("ball", .15, 0, .31), **({} if start else both("heel", None, heel, None)), **({} if knee is None else both("knee", .14, knee, None))}, "faces": PALMS,
            **({"bone": {"thigh_r>shin_r": DOWN, "thigh_l>shin_l": DOWN}, "bones": 40, "within": {"thigh": 20, "shin": 25, "foot": 25, "toes": 18, "root": 6, "forearm": 4}} if knee else {})}
def cobra(n, z=1.36):
    G[n] = {"free": ARMS, "points": both("flat_palm", .235, 0, None), "faces": PALMS}
for n, h in (("dog_low", .10), ("dog_q1", .08), ("dog_mid", .06), ("dog_q3", .045), ("dog_top", .035)): dog(n, h)
dog("dog_table", None, .004)
for n in ("dog_off", "dog_lift", "dog_near"): dog(n, None)
for n in ("dog_table", "dog_off", "dog_lift", "dog_near"):  # the shins straight back and the toes flat on the floor
    G[n]["free"] |= {"foot": ["dorsiflexion", "inversion"], "shin": ["flexion", "rotation"]}; G[n]["faces"] = {**PALMS, "toes_r": UP, "toes_l": UP}; G[n] |= {"floor": .5, "limits": .5, "soles": 40}; G[n]["within"] |= {"shin": 12, "foot": 12, "thigh": 15}; G[n] |= {"limits": 2, "margin": 3}
for n in ("dog_low", "dog_q1", "dog_mid", "dog_q3"):  # the toes stay flat while the heels come down
    G[n]["free"] |= {"foot": ["dorsiflexion", "inversion"], "shin": ["flexion", "rotation"], "thigh": ["flexion", "abduction", "rotation"], "toes": ["extension"]}; G[n]["faces"] = {**PALMS, "toes_r": UP, "toes_l": UP}; G[n] |= {"floor": .5, "limits": .5, "soles": 40}
for n in ("dog_off", "dog_lift", "dog_near", "dog_low", "dog_q1", "dog_mid", "dog_q3"): G[n]["points"] = {k: v for k, v in G[n]["points"].items() if k[:4] != "ball"}; G[n] |= {"like": ["dog_table", ["ball_r", "ball_l"]]}
for n, y in (("dog_off", .065), ("dog_lift", .11), ("dog_near", .165)): G[n]["points"] |= {"knee_r": [None, y, None], "knee_l": [None, y, None]}
for n in ("dog_table", "dog_off", "dog_lift", "dog_near", "dog_low", "dog_q1", "dog_mid", "dog_q3"): G[n]["even"] = True
G["dog_table"]["points"] |= {**both("flat_palm", .22, 0, 1.401), "knee_r": [None, .004, None], "knee_l": [None, .004, None]}
G["dog_table"]["bone"] |= {"shin_r>foot_r": [0, .25, -1], "shin_l>foot_l": [0, .25, -1]}; G["dog_leave"] = G["dog_table"]
for n in ("dog_table", "dog_off", "dog_lift", "dog_near", "dog_low", "dog_q1", "dog_mid", "dog_q3", "dog_top"):  # the heel stays behind the ball of the foot and the toes point forward: without it the feet turn on the floor
    q = G[n]["points"]; G[n]["spots"] = {**G[n].get("spots", {}), "tip_r": ["toes_r", [0, -.012, .06]], "tip_l": ["toes_l", [0, -.012, .06]]}
    G[n]["bone"] = {**G[n].get("bone", {}), "hand_r>middle_01_r": [.07, .06, 1], "hand_l>middle_01_l": [-.07, .06, 1]}; G[n]["free"]["hand"] = ["flexion"]  # the fingers forward
    for k, x in (("heel", .117 if n in ("dog_table", "dog_off") else .102), ("tip", .152)): q |= both(k, x, *q.get(f"{k}_l", [None, None, None])[1:])
G["dog_top"]["free"] |= {"thigh": LEGS3["thigh"], "foot": LEGS3["foot"]}
for n in ("dog_low", "dog_q1", "dog_mid", "dog_q3", "dog_top"): G[n] |= {"limits": 2, "margin": 4}
for n in ("dog_table", "dog_off", "dog_lift", "dog_near"): G[n]["floor"] = 2; G[n]["sink"] = 1; G[n]["soles"] = 58; G[n]["within"] |= {"foot": 20, "shin": 18, "toes": 26}
G["dog_low"]["soles"] = 25
for n in ("cobra_low", "cobra_mid", "cobra_top"): cobra(n)
WFREE = {**{k: v for k, v in LEGS3.items() if k != "shin"}, "shin_r": ["flexion", "rotation"], "shin_l": ["flexion"], "toes": ["extension"], "root": ["flexion", "side_bend", "rotation"], "spine": ["flexion", "side_bend"], "upper_arm": ["abduction", "horizontal"]}
WFEET = {"heel_r": [-.64, 0, 0], "ball_r": [-.779, 0, .0], "heel_l": [.40, 0, -.04], "ball_l": [.387, 0, .098]}
WFACE = {"sole_r": UP, "sole_l": UP, "toes_r": UP, "toes_l": UP}
for n, more in (("warrior_high", {}), ("warrior_low", {"knee_r": [-.67, None, 0]}), ("warrior_q1", {}), ("warrior_mid", {}), ("warrior_q3", {})):
    G[n] = {"within": {"root": 9, "spine_01": 2.5, "spine_02": 2.5, "spine_03": 2.5, "spine_04": 2.5, "spine_05": 2.5}, "free": WFREE, "points": {**WFEET, **more}, "faces": WFACE, "soles": 40, "bone": {**({"thigh_r>shin_r": [-1, -.38, 0]} if n == "warrior_low" else {}), "spine_01>neck_01": UP, "upper_arm_r>hand_r": [-1, 0, 0], "upper_arm_l>hand_l": [1, 0, 0]}, "com": [None, .01]}

# ---- cat-cow: the rig's own clip, unchanged
CAT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs/stretches.json")))

def between(name, a, b, u, **kw):
    """A pose part of the way from a to b, to be put on the same hands and feet."""
    A, B = ({**P.get(P[k].get("base"), {}).get("angles", {}), **P[k]["angles"]} for k in (a, b)); out = {}
    for j in A.keys() | B.keys():
        x, y = A.get(j, {}), B.get(j, {}); out[j] = {k: round(x.get(k, 0) + (y.get(k, 0) - x.get(k, 0)) * u, 2) for k in x.keys() | y.keys()}
    P[name] = {**{k: v for k, v in P[a].items() if k not in ("angles", "chains")}, "angles": out}

for n, u in (("dog_q1", .25), ("dog_mid", .5), ("dog_q3", .75)): between(n, "dog_low", "dog_top", u)
for n, u in (("dog_off", .25), ("dog_lift", .5), ("dog_near", .75)): between(n, "dog_table", "dog_low", u); P[n]["hold"] = H4  # the knees are off the floor
P["dog_leave"] = {**P["dog_table"], "hold": H4}  # the same pose at the moment the knees are let go
between("pullover_mid", "pullover_top", "pullover_low", .5)
between("cobra_mid", "cobra_low", "cobra_top", .5)
for n, u in (("warrior_q1", .25), ("warrior_mid", .5), ("warrior_q3", .75)): between(n, "warrior_high", "warrior_low", u)

SQUAT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs/squat.json")))
import batches
batches.add(globals())

def pinned(hold):
    """After the first key hands and feet stay where they were put."""
    return {k: ({"pin": True} if k.split("_r")[0].split("_l")[0] in ("heel", "ball", "knee") else v) for k, v in hold.items()}

MOVES = {"row_low": "row_bench", "thrust_low": "thrust_bench", "heel_low": "seat_block", "lift_low": "rail", "goblet_bulgarian_split_squat_top": "b18dum_split"}  # setups drawn where the solver put the figure
MOVES |= {c["keys"][0][1]: c["setup"] for c in C.values() if (c.get("setup") or "").startswith("b16sus_")}  # the frame of the suspension trainer, with the place its straps are drawn from

# Lying on the back the head rests on the pad or the floor: how far each of the three neck joints is bent, so that the skull just touches. By pose, for the back lies a little higher or lower with the arms.
HEADREST = {
    "press_low": -1.7, "press_half": -1.0, "press_top": 0.0, "decline_low": -0.1, "decline_half": -0.1, "decline_top": -0.1,
    "tate_press_top": -0.3, "tate_press_mid": -0.3, "tate_press_q3": -0.8, "tate_press_low": -0.6, "one_arm_bench_press_top": -1.3, "one_arm_bench_press_half": -1.3,
    "one_arm_bench_press_low": -1.7, "fly_top": 0.1, "fly_mid": -0.2, "fly_low": -0.6, "neutral_grip_bench_press_top": -0.1, "neutral_grip_bench_press_half": -1.4,
    "neutral_grip_bench_press_low": -2.1, "incline_fly_top": 3.1, "incline_fly_mid": 3.1, "incline_fly_low": 3.1, "dumbbell_around_the_world_low": -1.5, "dumbbell_around_the_world_q1": -1.2,
    "dumbbell_around_the_world_mid": -0.3, "dumbbell_around_the_world_q3": 0.9, "dumbbell_around_the_world_top": 1.3, "dumbbell_floor_fly_top": -3.9, "dumbbell_floor_fly_q1": -4.1, "dumbbell_floor_fly_half": -4.4,
    "dumbbell_floor_fly_q3": -4.9, "dumbbell_floor_fly_low": -5.1, "one_arm_fly_top": -1.3, "one_arm_fly_half": -1.3, "one_arm_fly_low": -1.3, "single_arm_floor_press_low": -5.8,
    "single_arm_floor_press_top": -5.7, "single_arm_skullcrusher_top": 0.0, "single_arm_skullcrusher_q1": 0.1, "single_arm_skullcrusher_half": 0.2, "single_arm_skullcrusher_low": 0.2, "squeeze_press_top": -0.2,
    "squeeze_press_q6": -0.2, "squeeze_press_q5": -0.3, "squeeze_press_q4": -0.5, "squeeze_press_half": -0.8, "squeeze_press_q2": -1.0, "squeeze_press_q1": -1.0,
    "squeeze_press_low": -1.0, "weighted_dead_bug_low": 0.0, "weighted_dead_bug_r_mid": -0.1, "weighted_dead_bug_r": -0.1, "weighted_dead_bug_l_mid": -0.1, "weighted_dead_bug_l": -0.1,
    "dgb_low": -6.8, "dgb_mid": 6.0, "dumbbell_sit_up_low": -1.9, "dumbbell_turkish_get_up_u0": -5.0, "dumbbell_turkish_get_up_u1": -5.0, "dumbbell_turkish_get_up_d1": -5.0, "dumbbell_turkish_get_up_d0": -5.0,
}
# Decline press: the knees over a raised thigh pad, the feet straight and pointed behind the rollers, the elbows a little closer at the bottom. Set here, for the barbell version takes its legs from the same poses.
for n in ("decline_low", "decline_half", "decline_top"):
    P[n]["angles"] = {**P[n]["angles"], "thigh": {"flexion": 18, "abduction": 8, "rotation": 2}, "shin": {"flexion": 87}, "foot": {"dorsiflexion": -40}}
G["decline_low"] = {**G["decline_low"], "bone": {**G["decline_low"]["bone"], "upper_arm_r>forearm_r": [-.50, -.58, .60], "upper_arm_l>forearm_l": [.50, -.58, .60], "forearm_r>hand_r": [-.20, 1, -.04], "forearm_l>hand_l": [.20, 1, -.04]}}
M["decline_press"] = {**M["decline_press"], "slopes": [*M["decline_press"]["slopes"], {"id": "thigh_pad", "tilt": 36, "size": [.28, .05, .30], "on": ["thigh_r", "thigh_l"], "press": .004, "post": False}]}
FEETFORWARD = {"bench_press", "tate_press", "one_arm_bench_press", "dumbbell_fly", "neutral_grip_bench_press"}  # on the flat bench the feet stand a little ahead of the knees
def laid(only):
    for n, x in HEADREST.items():
        if n in P:
            a = P[n]["angles"] = {k: {**v} for k, v in P[n].get("angles", {}).items() if k != "neck"}
            for j in ("neck_01", "neck_02", "head"): a[j] = {**a.get(j, {}), "flexion": x}
    for c in FEETFORWARD & set(only or C):
        for n in {k[1] for k in C[c]["keys"]}:
            for j, x in (("thigh", -8), ("shin", 70), ("foot", -19)):
                for k in (j, j + "_r", j + "_l"):
                    if k in P[n]["angles"]: P[n]["angles"][k] = {**P[n]["angles"][k], "flexion" if j != "foot" else "dorsiflexion": x}

def write(path, only=()):
    if list(only) == ["cat_cow"]:
        json.dump({"poses": {n: p for n, p in CAT["poses"].items() if n.startswith("cat_cow_")}, "clips": {"cat_cow": CAT["clips"]["cat_cow"]}}, open(path, "w"), indent=1); return
    clips = {}; solved = os.path.join(os.path.dirname(path) or ".", "solved.json")
    if not path.endswith(".draft.json") and os.path.exists(solved):
        S = json.load(open(solved))
        if "row_low" in S: S["row_top"] = {**S["row_low"], **P["row_top"]["angles"]}  # only the pulling arm moves
        for n, a in S.items():
            if n in P and n not in G: continue  # solved once, posed by hand since
            shift = a.pop("_shift", [0, 0, 0])
            if n in MOVES:  # the checker sets the figure down where its root is; the bench goes with it
                for q in SETUPS[MOVES[n]]["props"]: q["at"] = [round(q["at"][0] - shift[0], 4), q["at"][1], round(q["at"][2] - shift[2], 4)]
            if n in P: P[n] = {**{k: v for k, v in P[n].items() if k not in ("angles", "chains", "base")}, "angles": a, **{k: v for k, v in P.get(P[n].get("base"), {}).items() if k in ("hold", "reach", "setup") and k not in P[n]}}
    laid(only)
    for n in list(C):
        if only and n not in only: del C[n]
    used = {k[1] for c in C.values() for k in c["keys"]}
    used |= {P[p]["base"] for p in used if P[p].get("base") in P}
    for n in list(P):
        if n not in used: del P[n]
    for n, c in C.items():
        keys, first = [], True
        for t, p, *passing in c["keys"]:
            k = {"time": t, "pose": p}
            if passing: k["pass"] = True
            src = P[p] if "hold" in P[p] else P.get(P[p].get("base"), {})
            h = src.get("hold")
            if h and not first: k["hold"] = h if c.get("nopin") else pinned(h)
            keys.append(k); first = False
        clips[n] = {k: v for k, v in c.items() if k not in ("keys", "nopin")} | {"keys": keys}
    if path.endswith(".draft.json"): json.dump({"goals": {n: g for n, g in G.items() if n in P}}, open(path.replace(".draft.json", ".draft.goals.json"), "w"))
    json.dump({"poses": P, "clips": clips, "setups": SETUPS, **({"anchors": A} if (A := {k: v for k, v in PLACES.items() if any(k in (p.get("hold") or {}) for p in P.values())}) else {})}, open(path, "w"), indent=1)

json.dump(M, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "work/holds.json"), "w"))
if __name__ == "__main__":
    write(sys.argv[1], sys.argv[2:])
