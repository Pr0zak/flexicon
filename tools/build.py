"""Builds the catalogue: python3 tools/build.py [--status-only]

Writes STATUS.md (the list of exercises and how far each is checked) and dist/:
  catalog.json, motion/, model/   the data other apps read
  manifest.json                   the version, and size and SHA-256 of every data file
  flexicon-data.zip               all of the above in one file, the release download
  index.html, embed.html, viewer.js   the web viewer
"""
import hashlib, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
REPO = "https://github.com/Pr0zak/flexicon"
CREDIT = ("Flexicon, CC BY 4.0. Figure: human-muscle-rig © 2026 Robin Neubauer, CC BY 4.0, changed: new poses, equipment and colours. "
          "Adapted from BodyParts3D, © The Database Center for Life Science, CC Attribution 4.0 International.")
VIEW = {"ready": "Ready", "faults": "Ready, small faults", "redraw": "Needs redrawing", "none": "Not made"}
CHECKED = {"agree": "Sources agree", "details_differ": "Sources agree on the movement, differ on details", "unconfirmed": "Not confirmed by any source"}
VERDICT = {"ok": "no fault", "minor": "small fault", "wrong": "objection"}


def load():
    order = {"Dumbbell": 0, "Barbell": 1, "Kettlebell": 2, "Resistance band": 3, "Suspension trainer": 4, "Bodyweight": 5, "Yoga and stretching": 6}
    records = [json.loads(p.read_text()) for p in (ROOT / "exercises").glob("*.json")]
    return sorted(records, key=lambda x: (order[x["group"]], x["title"].lower()))


def muscle_text(ids, names):
    seen = []
    for i in ids:
        base, side = (i[:-2], {"_l": " (left)", "_r": " (right)"}[i[-2:]]) if i[-2:] in ("_l", "_r") else (i, "")
        text = names[base] + side
        if text not in seen:
            seen.append(text)
    text = ", ".join(seen)
    return text[:1].upper() + text[1:]


def entry(x, names):
    people = [r for r in x["reviews"] if r["by"] == "person"]
    view = "redraw" if x.get("redraw") else "faults" if x["open"] else "ready"
    return {**{k: v for k, v in x.items() if k != "redraw"}, "motion": f"motion/{x['id']}.json",
            "muscle_names": {r: muscle_text(ids, names) for r, ids in x["muscles"].items() if ids},
            "status": {"view": view, "view_text": VIEW[view], "verification": x["verification"], "verification_text": CHECKED[x["verification"]], "person_reviewed": bool(people)}}


def status_page(entries, planned, version):
    count = lambda key, value: sum(e["status"][key] == value for e in entries)
    out = ["# Status of every exercise", "",
           f"Made by `tools/build.py` from the files in `exercises/`. Do not edit this page; change those files. Version {version}.", "",
           "| | Number |", "|---|---|",
           f"| With a 3D figure | {len(entries)} |", f"| – ready, no known faults | {count('view', 'ready')} |", f"| – ready, small faults listed | {count('view', 'faults')} |", f"| – needs redrawing | {count('view', 'redraw')} |",
           f"| Sources agree | {count('verification', 'agree')} |", f"| Sources agree on the movement, differ on details | {count('verification', 'details_differ')} |", f"| Not confirmed by any source | {count('verification', 'unconfirmed')} |",
           f"| Needs a second review (made, not reviewed by anyone yet) | {sum(1 for e in entries if not e['reviews'])} |", f"| Not made yet | {len(planned)} |", "",
           "**What the checks are.** *Sources*: published pages and studies were opened and compared with the movement and the muscles. *Reviews*: an AI model looked at pictures of each figure and gave a verdict; the last verdict is shown. "
           "*Model checks*: the figure's own rules on joints, contact, feet and balance. "
           "[Report a mistake or help out](CONTRIBUTING.md).", ""]
    for group in dict.fromkeys(e["group"] for e in entries):
        out += [f"## {group}", "", "| Exercise | 3D figure | Checked against sources | Last review | Model checks | Sources |", "|---|---|---|---|---|---|"]
        for e in [e for e in entries if e["group"] == group]:
            last = e["reviews"][-1] if e["reviews"] else None
            review = "Needs a second review" if not last else f"{'Person' if last['by'] == 'person' else 'AI'}: {VERDICT[last['verdict']]}" + (", not upheld" if last.get("answer") else "")
            links = " ".join(f"[{n}]({s['url'].replace('(', '%28').replace(')', '%29')} \"{urlsplit(s['url']).hostname.removeprefix('www.')}\")" for n, s in enumerate(e["sources"], 1)) or "None"
            failed = e["checks"]["failed"]
            out.append(f"| [{e['title']}](#{e['id']}) | {e['status']['view_text']} | {e['status']['verification_text']} | {review} | {'Made from checked poses' if not e['checks']['passed'] else 'All passed' if not failed else 'Failed: ' + ', '.join(failed)} | {links} |")
        out.append("")
    out += ["## Open points", "", "What is known to be wrong with each figure, and where sources disagree.", ""]
    for e in entries:
        out += [f"<a id=\"{e['id']}\"></a>", f"### {e['title']}", "", e["movement"], "",
                f"[See it]({'https://pr0zak.github.io/flexicon/#' + e['id']}) · [Give feedback]({report(e)})", ""]
        out += [f"- Fault: {t}" for t in e["open"]] + [f"- Sources disagree: {t}" if e["verification"] != "unconfirmed" else f"- Not confirmed: {t}" for t in e["disputed"]]
        if not e["open"] and not e["disputed"]:
            out.append("- Nothing open.")
        out += [f"- {r['answer']} (Answer to the objection of {r['date']}.)" for r in e["reviews"] if r.get("answer")] + [""]
    out += ["## Not made yet", "", "Exercises that have no 3D figure, no check and no sources here yet. [Ask for one first](" + REPO + "/issues/new?template=request.yml), or make it.", "", ", ".join(p["title"] for p in planned) + ".", ""]
    return "\n".join(out)


def report(e):
    """Where to flag this exercise: the viewer, with its panel open. It needs no account."""
    return f"https://pr0zak.github.io/flexicon/?flag=1#{quote(e['id'])}"


def readme(entries, planned):
    """The numbers in README.md, between <!-- name --> and <!-- /name -->, so that they never go stale."""
    groups = {g: sum(e["group"] == g for e in entries) for g in ("Dumbbell", "Barbell", "Kettlebell", "Resistance band", "Suspension trainer", "Bodyweight", "Yoga and stretching")}
    blocks = {"counts": "\n\n| With dumbbells | With a barbell | With a kettlebell | With a band | On a suspension trainer | With body weight | Yoga and stretching | 3D figures made | Planned |\n|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|\n"
                        f"| {groups['Dumbbell']} | {groups['Barbell']} | {groups['Kettlebell']} | {groups['Resistance band']} | {groups['Suspension trainer']} | {groups['Bodyweight']} | {groups['Yoga and stretching']} | **{len(entries)}** | {len(planned)} |\n\n"}
    path = ROOT / "README.md"; text = path.read_text()
    for name, new in blocks.items():
        text, n = re.subn(rf"(<!-- {name} -->).*?(<!-- /{name} -->)", lambda m: m[1] + new + m[2], text, flags=re.S)
        if n != 1: raise SystemExit(f"README.md needs exactly one <!-- {name} --> block")
    path.write_text(text)


def main():
    version = (ROOT / "VERSION").read_text().strip(); names = json.loads((ROOT / "model/names.json").read_text())
    entries = [entry(x, names) for x in load()]; planned = json.loads((ROOT / "planned.json").read_text())
    (ROOT / "STATUS.md").write_text(status_page(entries, planned, version)); readme(entries, planned)
    if "--status-only" in sys.argv:
        return
    shutil.rmtree(DIST, ignore_errors=True); (DIST / "model").mkdir(parents=True)
    shutil.copytree(ROOT / "motion", DIST / "motion")
    for f in ("figure.glb", "meta.json", "NOTICE.md"):
        shutil.copy(ROOT / "model" / f, DIST / "model" / f)
    catalog = {"format": 1, "name": "Flexicon", "version": version, "home": REPO, "credit": CREDIT, "exercises": [{**e, "report_url": report(e)} for e in entries], "planned": planned}
    (DIST / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, separators=(",", ":")) + "\n")
    files = sorted(p for p in DIST.rglob("*") if p.is_file())
    manifest = {"format": 1, "name": "Flexicon", "version": version, "files": {str(p.relative_to(DIST)): {"size": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in files}}
    (DIST / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    with zipfile.ZipFile(DIST / "flexicon-data.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in [*files, DIST / "manifest.json"]:
            z.writestr(zipfile.ZipInfo(str(p.relative_to(DIST)), (2026, 1, 1, 0, 0, 0)), p.read_bytes(), zipfile.ZIP_DEFLATED)
    subprocess.run([ROOT / "node_modules/.bin/esbuild", "viewer/src/main.js", "--bundle", "--minify", "--format=esm", "--log-level=error", "--outfile=dist/viewer.js", "--legal-comments=none",
                    "--banner:js=/* Flexicon viewer, MIT. Includes three.js, MIT, (c) 2010-2025 three.js authors. */"], cwd=ROOT, check=True)
    for f in ("embed.html", "archivo.woff2", "archivo-license.txt"):
        shutil.copy(ROOT / "viewer" / f, DIST / f)
    page = (ROOT / "viewer/index.html").read_text(); assert page.count("<!--bodymap-->") == 1
    (DIST / "index.html").write_text(page.replace("<!--bodymap-->", (ROOT / "viewer/bodymap.svg").read_text().split("-->\n", 1)[1].strip()))
    shutil.copy(ROOT / "brand/mark.svg", DIST / "mark.svg")
    print(f"Flexicon {version}: {len(entries)} exercises, {(DIST / 'flexicon-data.zip').stat().st_size // 1024} kB zip")


if __name__ == "__main__":
    main()
