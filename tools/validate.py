"""Checks every exercise record and animation file. Run: python3 tools/validate.py

It checks the form of the data, not whether the movement is right. Uses only the standard library."""
import json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROLES = ("drives", "assists", "holds", "stretched")
GROUPS = ("Dumbbell", "Barbell", "Kettlebell", "Resistance band", "Suspension trainer", "Bodyweight", "Yoga and stretching")
VERIFICATION = ("agree", "details_differ", "unconfirmed")
VERDICTS = ("ok", "minor", "wrong")
FIELDS = {"id": str, "title": str, "group": str, "equipment": list, "movement": str, "catalogs": dict, "view": list, "muscles": dict,
          "sources": list, "verification": str, "disputed": list, "open": list, "checks": dict, "reviews": list}
MAX_BYTES = 2_000_000


def numbers(value, size):
    return isinstance(value, list) and len(value) == size and all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in value)


def unit(q):
    return numbers(q, 4) and abs(sum(v * v for v in q) - 1) < 0.01


def check_record(path, cells, names):
    x = json.loads(path.read_text()); bad = []
    for field, kind in FIELDS.items():
        if not isinstance(x.get(field), kind):
            bad.append(f"{field} is missing or not a {kind.__name__}")
    if bad:
        return bad
    if set(x) - set(FIELDS) - {"redraw", "also_called"}:
        bad.append(f"unknown fields: {sorted(set(x) - set(FIELDS) - {'redraw', 'also_called'})}")
    if x["id"] != path.stem or not re.fullmatch(r"[a-z0-9_]{2,60}", x["id"]):
        bad.append("id must be the file name, in lower case letters, digits and _")
    if x["group"] not in GROUPS:
        bad.append(f"group must be one of {GROUPS}")
    if x["verification"] not in VERIFICATION:
        bad.append(f"verification must be one of {VERIFICATION}")
    if x["verification"] != "unconfirmed" and not x["sources"]:
        bad.append("an exercise without sources is unconfirmed")
    if not numbers(x["view"], 2):
        bad.append("view must be [turn, height] in degrees")
    if not isinstance(x.get("also_called", []), list) or not all(isinstance(n, str) and 2 < len(n) < 60 and not re.search(r"[<>]", n) for n in x.get("also_called", [])):
        bad.append("also_called must be a list of names")
    seen = set()
    for role, ids in x["muscles"].items():
        if role not in ROLES:
            bad.append(f"unknown role {role}")
        for i in ids:
            if i in seen:
                bad.append(f"{i} has two roles")
            seen.add(i)
            if i not in cells and i + "_r" not in cells or (i[:-2] if i[-2:] in ("_l", "_r") else i) not in names:
                bad.append(f"no muscle called {i}; see model/names.json")
    for s in x["sources"]:
        if not re.fullmatch(r"https?://[^\s<>\"']+", s.get("url", "")):
            bad.append(f"not a web address: {s}")
    for text in [x["title"], x["movement"], *x["open"], *x["disputed"]]:
        if not isinstance(text, str) or not text.strip() or re.search(r"[<>]", text):
            bad.append(f"empty text, or text with < or >: {text!r}")
    for r in x["reviews"]:
        if r.get("verdict") not in VERDICTS or r.get("by") not in ("person", "ai") or not re.fullmatch(r"\d{4}-\d\d-\d\d", r.get("date", "")):
            bad.append(f"a review needs date, by (person or ai) and verdict {VERDICTS}: {r}")
    return bad


def check_motion(path, bones):
    if path.stat().st_size > MAX_BYTES:
        return [f"larger than {MAX_BYTES} bytes"]
    m = json.loads(path.read_text()); n = m.get("frames"); bad = []
    if m.get("format") != 1 or not isinstance(n, int) or not 2 <= n <= 1200:
        return ["format must be 1 and frames 2 to 1200"]
    if abs((n - 1) / m["fps"] - m["duration"]) > 0.06:
        bad.append("duration does not match frames and fps")
    if len(m["rootTranslation"]) != n or not all(numbers(v, 3) for v in m["rootTranslation"]):
        bad.append("rootTranslation needs [x, y, z] for every frame")
    for bone, track in m["rotations"].items():
        if bone not in bones:
            bad.append(f"no joint called {bone}")
        if len(track) not in (1, n) or not all(unit(q) for q in track):
            bad.append(f"{bone}: needs one rotation, or one for every frame, each of length 1")
    for s in m.get("steps", []):
        if not (ROOT / "exercises" / f"{s.get('exercise')}.json").exists() or not 0 <= s.get("time", -1) < m["duration"] or s.get("breath", "in") not in ("in", "out"):
            bad.append(f"a step needs a known exercise, a time and breath in or out: {s}")
    for b in m["dumbbells"]:
        if len(b["at"]) != n or len(b["turn"]) != n or not all(numbers(v, 3) for v in b["at"]) or not all(unit(q) for q in b["turn"]):
            bad.append("a dumbbell needs a place and a rotation for every frame")
        size = b.get("size", {})
        if not all(isinstance(size.get(k), (int, float)) and size[k] > 0 for k in (("handle", "width", "drop", "ball", "base") if "ball" in size else ("handle", "head", "plate", "length"))):
            bad.append("a dumbbell needs size: handle, head, plate and length; a kettlebell: handle, width, drop, ball and base")
    for b in m.get("bands", []):
        size, path = b.get("size", {}), b.get("path", [])
        if not any(size.keys() == k for k in ({"radius"}, {"width", "thick"})) or not all(isinstance(v, (int, float)) and 0 < v < .2 for v in size.values()) or b.get("finish", "band") not in ("band", "rubber"):
            bad.append("a band needs size: radius, or width and thick; its finish is band or rubber")
        if not isinstance(b.get("closed"), bool) or ("width" in size and not b["closed"]) or len(path) < (3 if b["closed"] else 2) or not all(len(p) in (1, n) and all(numbers(v, 3) for v in p) for p in path):
            bad.append("a band needs closed (true for a flat one) and a path of points, each with one place or one for every frame")
    for p in m["props"]:
        if not numbers(p["size"], 3) or not numbers(p["at"], 3) or p["finish"] not in ("textile", "wood", "rubber", "steel", "iron", "mat"):
            bad.append(f"prop {p.get('id')} is not valid")
    return bad


def joints():
    raw = (ROOT / "model/figure.glb").read_bytes(); size = int.from_bytes(raw[12:16], "little")
    return {n["name"] for n in json.loads(raw[20:20 + size])["nodes"] if "name" in n}


def main():
    cells = {s["id"] for s in json.loads((ROOT / "model/meta.json").read_text())["structures"]}
    names = json.loads((ROOT / "model/names.json").read_text()); bones = joints(); wrong = 0
    records, motions = ({p.stem: p for p in (ROOT / d).glob("*.json")} for d in ("exercises", "motion"))
    problems = {k: ["has no record or no animation"] for k in records.keys() ^ motions.keys()}
    for k in sorted(records.keys() & motions.keys()):
        try:
            found = check_record(records[k], cells, names) + check_motion(motions[k], bones)
        except (ValueError, KeyError, TypeError) as e:
            found = [f"cannot be read: {type(e).__name__}: {e}"]
        if found:
            problems[k] = found
    for k, found in problems.items():
        for f in found:
            print(f"{k}: {f}"); wrong += 1
    print(f"{len(records)} exercises, {wrong} problems")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
