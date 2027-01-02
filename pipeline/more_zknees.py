"""Knees on the line from hip to foot, as seen from the front, in dumbbell exercises made before that was measured.
It changes poses of the other files and has to be loaded after all of them, hence the z in the name."""
from copy import deepcopy


def add(L):
    P, G = L["P"], L["G"]
    def knees(n, keys):
        """Where the knees are in pose n_<key>, metres from the middle, + to the left: (right, left), None: leave it."""
        for k, xs in keys.items():
            g = G[f"{n}_{k}"] = deepcopy(G[f"{n}_{k}"])
            for s, x in zip("rl", xs):
                if x is not None: g["points"]["knee_" + s] = [x, None, None]
        return [G[f"{n}_{k}"] for k in keys]

    def hips(n, keys):
        """The middle of the hips in pose n_<key>, metres from the middle; the weight goal keeps only its place forward and back."""
        for k, x in keys.items():
            g = G[f"{n}_{k}"]; g["spots"] = {**g["spots"], "hipmid": ["pelvis", [0, 0, 0]]}; g["points"]["hipmid"] = [x, *g["points"].get("hipmid", [0, None, None])[1:]]; g["com"] = [None, g["com"][1]]

    # ---- single-leg deadlift: the standing leg may turn below the knee, so that the knee stays over its foot while the hips go back
    n = "single_leg_deadlift"
    for g in knees(n, {"mid": (-.118, None), "low": (-.125, None)}): g["free"] = {**g["free"], "shin_r": ["flexion", "rotation"]}; g["within"] = {**g["within"], "shin_r": 14}
    hips(n, {"mid": -.110, "low": -.114})
    for k, z in (("mid", 0.110), ("low", 0.132)): G[f"{n}_{k}"]["points"]["knee_r"][2] = z  # bent as far as before

    # ---- step-up: the knee over the foot, the hips a little less to the side
    n = "dumbbell_step_up"
    knees(n, {"low": (-.068, None), "bow": (-.068, None), "heel": (-.068, None), "lean": (-.080, None), "press": (-.100, None), "tip": (-.110, None), "off": (-.120, None), "free": (-.124, None), "rise": (-.126, None), "high": (-.126, .015)})
    for k, x in (("low", .045), ("bow", .042), ("heel", .042), ("off", -.080), ("free", -.086), ("rise", -.095), ("high", -.095)):
        q = G[f"{n}_{k}"]["points"]; q["hipmid"] = [x, *q.get("hipmid", [0, None, None])[1:]]
    for k, x, z in (("lean", .003, .001), ("press", .004, .002), ("tip", .004, .003), ("off", .009, .003), ("free", .010, .003)):  # the left foot comes down where it left
        for q in ("ball_l", "heel_l"): a, b, c = G[f"{n}_{k}"]["points"][q]; G[f"{n}_{k}"]["points"][q] = [round(a + x, 4), b, c if c is None else round(c + z, 4)]
    for k in ("off", "free"): G[f"{n}_{k}"]["points"]["knee_l"] = [None, None, .287]  # clear of the bench

    # ---- walking lunge: the hips hardly go to the side, so that each leg moves straight forward in its own track; the body first rises and then goes forward
    n = "dumbbell_walking_lunge"
    for k, old, y, z in (("u1", "q3", .645, .415), ("u2", "half", .700, .430), ("u3", "q1", .755, .465)):
        P[f"{n}_{k}"]["angles"] = deepcopy(P[f"{n}_{old}"]["angles"]); G[f"{n}_{k}"] = deepcopy(G[f"{n}_{old}"]); G[f"{n}_{k}"]["points"]["hipmid"] = [0, y, z]
        P[f"{n}_l_{k}"]["angles"] = deepcopy(P[f"{n}_l_{old}"]["angles"])
    for k in ("", "l_"): P[f"{n}_{k}off"]["angles"] = deepcopy(P[f"{n}_{k}u3"]["angles"])
    for k, x, r, l in (("shift", .02, None, None), ("peel", .025, -.083, None), ("lift", .025, -.078, None), ("reach", .02, -.074, .107), ("leave", -.015, -.106, .083), ("swing", -.02, -.108, .080), ("past", -.02, -.108, .085)):
        g, = knees(n, {k: (r, l)}); q = g["points"]; q["hipmid"] = [x, *q.get("hipmid", [0, None, None])[1:]]; g["spots"] = {**g["spots"], "hipmid": g["spots"].get("hipmid", ["pelvis", [0, -.0435, .0419]])}
        g["com"] = [None, g["com"][1]]; g["soles"] = 400
        if k in ("shift", "peel", "lift", "reach"): g |= {"limits": 1.5, "margin": 5}
        if k == "leave": q["ball_l"] = [.127, .10, .155]  # straight up from where it stood

