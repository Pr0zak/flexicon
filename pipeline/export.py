"""Writes motion/<id>.json from the full output of finish.py: rounded, without joints that do not move."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def rounded(x, n):
    if isinstance(x, float):
        return round(x, n) or 0
    return [rounded(y, n) for y in x] if isinstance(x, list) else {k: rounded(v, n) for k, v in x.items()} if isinstance(x, dict) else x


def main(name):
    x = json.load(open(f"{HERE}/work/{name}.out.json"))[name]
    turns = {b: rounded(q, 4) for b, q in x["rotations"].items() if any(abs(v) > 5e-5 for f in q for v in f[:3])}
    turns = {b: q if any(f != q[0] for f in q) else q[:1] for b, q in turns.items()}
    m = {"format": 1, **{k: x[k] for k in ("duration", "fps", "frames", "loop")}, **{k: rounded(x[k], 3) for k in ("checkAt", "centre", "reach")},
         **{k: rounded(x[k], 4) for k in ("props", "dumbbells", "rootTranslation")}, "rotations": turns}
    if x.get("bands"):
        m["bands"] = [{**b, "path": [p if any(q != p[0] for q in p) else p[:1] for p in b["path"]]} for b in rounded(x["bands"], 4)]
    open(f"{HERE}/../motion/{name}.json", "w").write(json.dumps(m, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        main(n)
