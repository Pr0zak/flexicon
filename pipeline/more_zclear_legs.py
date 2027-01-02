"""Corrections to dumbbell lifts of the legs and hips made before the grip was centred: the hands a little wider or further forward, so that no plate goes into the body or the floor.
It changes poses of the other files and has to be loaded after all of them, more_stand.py too: hence the z in the name."""
from copy import deepcopy


def add(L):
    P, G = L["P"], L["G"]
    def hands(n, out=0, ahead=0, sides="rl"):
        """The hanging arms further from the middle and further forward, in parts of the length of the arm."""
        g = G[n] = deepcopy(G[n])
        for x in sides:
            m = -1 if x == "r" else 1
            for k in (f"upper_arm_{x}>forearm_{x}", f"forearm_{x}>hand_{x}", f"upper_arm_{x}>hand_{x}"):
                if k in g["bone"]: a, b, c = g["bone"][k]; g["bone"][k] = [a + m * out, b, c + ahead]

    # ---- deadlift, squat, squat to a bench: the dumbbells pass outside the knees
    hands("dlift_mid", .030); hands("dlift_low", .030)
    for k, out in (("q1", .010), ("half", .022), ("q3", .046), ("touch", .042)): hands("dumbbell_squat_to_bench_" + k, out)

    # ---- deadlift, squat, lunge: the handles point straight from back to front and lie level, the palms face the thighs
    HANDLE = {f"{k}_{x}": [f"hand_{x}", [m * o[0], *o[1:]]] for x, m in (("r", 1), ("l", -1)) for k, o in (("hub", [-.0247, -.0639, .0456]), ("bar", [.1696, -.0179, .0580]))}
    for n in sorted({k[1] for c in ("dumbbell_deadlift", "dumbbell_squat", "dumbbell_lunge") for k in L["C"][c]["keys"]}):
        if "same" in G[n] or "mirror" in G[n]: continue
        g = G[n] = deepcopy(G[n]); g["spots"] = {**g.get("spots", {}), **HANDLE}; g["meet"] = {f"bar_{x}>hub_{x}": [0, 0, -.2] for x in "rl"}; g["faces"] = {**g["faces"], "palm_face": [.96, 0, -.28], "palm_face_l": [-.96, 0, -.28]}

    # ---- snatch: on the way down the dumbbell stays in front of the shin
    for k, z in (("knee", .010), ("hip", .008)):
        g = G["dumbbell_snatch_" + k] = deepcopy(G["dumbbell_snatch_" + k])
        for w in ("handle_r", "end_r"): g["points"][w][2] += z

    # ---- thruster: the dumbbells rest on the shoulders, not in them
    for k in ("stand", "50"):
        g = G["dumbbell_thruster_" + k] = deepcopy(G["dumbbell_thruster_" + k])
        for w in g["meet"]: g["meet"][w][1] += .007

    # ---- Jefferson curl and the one-leg deadlift on a block: the hanging dumbbells start in front of the thighs
    for k in ("top", "nod"): hands("dumbbell_jefferson_curl_" + k, 0, .015)
    hands("deficit_single_leg_romanian_deadlift_top", 0, .012)

    # ---- man maker: the dumbbells pass outside the thighs
    hands("man_maker_hang", .016)
    # its handles lie 3 mm higher, for the plates were that deep in the floor
    for n in [k for k in G if k.startswith("man_maker_") and "points" in G[k]]:
        g = G[n] = deepcopy(G[n])
        for w in ("handle_r", "handle_l", "end_r", "end_l"):
            if g["points"].get(w, [0, 0])[1] == .058: g["points"][w][1] = .061

    # ---- devil press: between the legs the dumbbells are closer together; in the jumps both ends of each handle stay down
    for k, x in (("pass", .079), ("hip", .080)):
        g = G["devil_press_" + k] = deepcopy(G["devil_press_" + k])
        for s, m in (("r", -1), ("l", 1)): g["points"]["hub_" + s][0] = m * x
    for k in ("leave", "air_0", "air_a", "air_b", "air_m", "air_c", "near", "plank_go"): P["devil_press_" + k]["hold"] = {f"{w}_{s}": {"pin": True} for w in ("palm", "b11_end") for s in "rl"}
    g = G["devil_press_air_0"] = deepcopy(G["devil_press_air_0"]); g["within"] |= {"foot": 32, "thigh": 34, "shin": 30}  # the feet straight above the places where they land
    for s in "rl": del g["points"]["ball_" + s]
    g["like"] = ["devil_press_squat", ["ball_r", "ball_l"]]; g["raise"] = {"ball_r": .055, "ball_l": .055}
