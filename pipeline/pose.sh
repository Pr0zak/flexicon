#!/bin/bash
# Makes the animation of one or more exercises again. See README.md in this folder.
#   RIG=/path/to/human-muscle-rig pipeline/pose.sh biceps_curl ...
set -euo pipefail
cd "$(dirname "$0")"; here=$PWD
: "${RIG:?set RIG to a checkout of https://github.com/robin38n/human-muscle-rig v1.2.0}"
export RIG_META=${RIG_META:-$RIG/build/release/male/human-muscle-rig.json} OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
test -f "$RIG_META" || { echo "RIG_META: human-muscle-rig.json from the release is not at $RIG_META"; exit 1; }
mkdir -p work; cp finish.py work/
for n in "$@"; do
  python3 poses.py "work/$n.draft.json" "$n"
  if [ -s "work/$n.draft.goals.json" ] && ! grep -q '^{"goals": {}}$' "work/$n.draft.goals.json"; then
    (cd "$RIG" && PYTHONPATH=. uv run python "$here/solve.py" "$here/work/$n.draft.goals.json" "$here/work/$n.solved.json" >"$here/work/$n.solve.log" 2>&1)
    python3 - "$n" <<'P'
import json, os, sys
o = json.load(open("work/solved.json")) if os.path.exists("work/solved.json") else {}
o.update(json.load(open(f"work/{sys.argv[1]}.solved.json"))); json.dump(o, open("work/solved.json", "w"), indent=1)
P
  fi
  python3 poses.py "work/$n.json" "$n"
  # the rig returns an error when one of its checks fails; the log says which
  (cd "$RIG" && uv run python -m pipeline motion "$here/work/$n.json" --out "$here/work/$n") >"work/$n.log" 2>&1 || true
  grep -E '^(PASS|FAIL)' "work/$n.log" | cut -c1-200 || { tail -5 "work/$n.log"; exit 1; }
  (cd "$RIG" && PYTHONPATH=. uv run python "$here/work/finish.py" "$here/work/$n/baked.json" "$here/work/$n.out.json")
  python3 export.py "$n"
done
