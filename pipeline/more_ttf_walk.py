"""Dumbbell walking lunge with a shorter step and the feet hip width apart on parallel tracks, as in TalktoFit's right form.
It comes after the kettlebell version and the others that start from these poses; they keep the steps they were checked with."""
from copy import deepcopy

def add(L):
    P, G = L["P"], L["G"]
    i = "dumbbell_walking_lunge_"; OLD, FAR, W, B, KNEE = .88, .68, .105, .125, .105; RAISED = lambda h: B - (B - W) * (1 - min(h / .138, 1) ** 2) ** .5
    flip = lambda k: k[:-1] + {"r": "l", "l": "r"}[k[-1]] if k[-2:] in ("_r", "_l") else k
    leg = lambda a, b, c, t: {"thigh": {"flexion": a, "abduction": 2, "rotation": 2}, "shin": {"flexion": b}, "foot": {"dorsiflexion": c}, "toes": {"extension": t}}
    # right leg (in front), left leg, middle of the hips (height, place seen from the front heel), height of the rear heel
    T = {"reach": (leg(50, 48, 4, 0), leg(-4, 10, 14, 0), None, None), "over": (leg(38, 32, -4, 0), leg(-8, 20, 16, 18), (.82, -.335), .035),
         "land": (leg(34, 32, 0, 0), leg(-12, 24, 17, 18), (.815, -.29), .042), "q1": (leg(48, 50, 6, 0), leg(-8, 46, 18, 35), (.765, -.285), .075), "half": (leg(62, 68, 12, 0), leg(-2, 70, 20, 50), (.705, -.285), .106),
         "q3": (leg(74, 84, 16, 0), leg(6, 90, 20, 65), (.645, -.28), .122), "low": (leg(83, 97, 20, 0), leg(13, 104, 22, 70), (.60, -.28), .128),
         "u1": (leg(78, 88, 18, 0), leg(5, 92, 20, 68), (.65, -.24), .122), "u2": (leg(66, 72, 14, 0), leg(-4, 74, 18, 62), (.705, -.20), .112), "u3": (leg(50, 52, 10, 0), leg(-12, 54, 12, 55), (.75, -.165), .10),
         "leave": (leg(36, 36, 8, 0), leg(-10, 54, 0, 30), (.835, -.09), None), "swing": (leg(18, 20, 5, 0), leg(6, 70, 4, 14), (.885, -.02), None)}
    names = ("stand", "shift", "peel", "lift", *T, "past")
    for k in names:
        p, g = P[i + k], G[i + k]; p = P[i + k] = deepcopy(p); g = G[i + k] = deepcopy(g); pts = g["points"]; flat = g["faces"]
        for q, v in pts.items():
            j, s = q.split("_") if "_" in q else (q, "")
            if j in ("heel", "ball") and v[0] is not None: v[0] = round(v[0] + (.015 if j == "heel" else .02) * (1 if s == "l" else -1), 4)
            if j == "knee" and v[0] is not None: v[0] = KNEE if s == "l" else -KNEE
            if j != "hipmid" and v[2] is not None and v[2] > .3: v[2] = round(v[2] + FAR - OLD, 4)
        if k in T:
            r, l, hips, up = T[k]
            for s, a in (("r", r), ("l", l)): p["angles"] |= {f"{j}_{s}": dict(v) for j, v in a.items()}
            if hips: pts["hipmid"] = [-.02 if k == "leave" else -.05 if k == "swing" else 0, hips[0], round(FAR + hips[1], 4)]
            if up: pts["heel_l"] = [round(RAISED(up), 4), up, None]; pts["knee_r"] = [-KNEE, None, None]; pts |= {"knee_l": [KNEE - .01, None, None]} if k[0] != "u" else {}; k[0] != "u" or pts.pop("knee_l", None)
        if k == "reach": pts["heel_r"] = [-W, .135, FAR - .22]; g["com"] = [.06, .15]
        if k == "lift": pts["heel_r"] = [-W, .17, .15]
        if k == "over": pts["heel_r"] = [-W, .04, FAR - .01]; pts["ball_r"] = [-B, .07, None]; g["com"] = [0, .30]
        if k == "land": g["com"] = [0, .37]
        if k in ("peel", "lift"): pts["knee_r"] = [-.10, None, None]
        if k in ("over", "land"): g |= {"limits": .5, "margin": 6}
        if k == "swing": pts["ball_l"] = [B + .03, .16, .32]
        if k in ("swing", "past"): g["com"] = [-.10, FAR + (.04 if k == "swing" else .09)]
        # a place 40 cm in front of the toes: the toes that stand keep their direction while the heel comes up, so that the steps do not turn. With both feet down the front one keeps the direction and the rear one turns a little on its ball
        g["spots"] = {**g["spots"], "tip_r": ["toes_r", [0, -.014, .40]], "tip_l": ["toes_l", [0, -.014, .40]]}
        if "toes_l" in flat and k not in ("land", "q1", "half", "q3", "low", "u1", "u2", "u3"): pts["tip_l"] = [B - .131, None, .504]
        if "toes_r" in flat: pts["tip_r"] = [.131 - B, None, round(pts["ball_r"][2] + .367, 4)]
        side = lambda j, v: v if j[-2:] in ("_r", "_l") else {a: x if a == "flexion" else -x for a, x in v.items()}
        if i + "l_" + k in P: P[i + "l_" + k]["angles"] = {flip(j): side(j, v) for j, v in p["angles"].items()}
    # the foot that stands alone is held at its ball only: more places on its toes would turn the whole body when the heel comes up
    for k in [k for k in P if k.startswith(i)]:
        h = P[k]["hold"]
        if any(q[:9] == "b9d_ahead" for q in h): P[k] = {**P[k], "hold": {q: v for q, v in h.items() if q[:4] != "b9d_"}}
    P[i + "off"]["angles"] = P[i + "u3"]["angles"]; P[i + "l_off"]["angles"] = P[i + "l_u3"]["angles"]
