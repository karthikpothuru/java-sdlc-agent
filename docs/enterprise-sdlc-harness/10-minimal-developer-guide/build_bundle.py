"""Consolidate the verified reconstruction stages into twelve portable prompts."""
import csv
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "09-operations-assurance"))
from assurance import D04, D05, DOCS, EXPECTED, ROOT, VOLUMES, app_state, digest, inventory, read_json, sensitive, suite, utf, write_json
from prompt_catalog import prompt_records
from source_inventory import audit_links, exact_path, headings, links

BUNDLE = HERE / "reconstruction"
REFERENCE = BUNDLE / "reference"
PROMPTS = BUNDLE / "prompts"

def release_state():
    release = DOCS / "release"
    files = {p.relative_to(release).as_posix(): digest(p.read_bytes()) for p in release.rglob("*") if p.is_file()}
    manifest = read_json(release / "manifests/release-manifest.json")
    assert manifest["baseline_sha256"] == EXPECTED
    assert all(files[r["relative_path"]] == r["sha256"] for r in manifest["files"])
    detached = read_json(DOCS / "01-master-handbook/release-manifest-integrity.json")
    assert all(files[r["relative_path"]] == r["sha256"] for r in detached["files"])
    assert set(files) == {r["relative_path"] for r in manifest["files"] + detached["files"]}
    return files

def partitions(records):
    by_id = {r["id"]: n for n, r in enumerate(records)}
    result = []
    for line in csv.DictReader((HERE / "stages.tsv").open(encoding="utf-8"), delimiter="\t"):
        group = records[by_id[line["First"]]:by_id[line["Last"]] + 1]
        assert group
        result.append((line, group))
    assert len(result) == 12
    assert [r for _, group in result for r in group] == records
    return result

def write_text(path, text):
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")

def commands(stage):
    prefix = 'python "$Bundle/reference/reconstruct.py"'
    base = f"{prefix} verify\nif ($LASTEXITCODE -ne 0) {{ throw 'Reference verification failed' }}\n"
    stage_flags = f'--stage {stage} --target "$Target"'
    return base + f"{prefix} materialize {stage_flags}\nif ($LASTEXITCODE -ne 0) {{ throw 'Materialization failed' }}\n{prefix} audit {stage_flags}\nif ($LASTEXITCODE -ne 0) {{ throw 'Stage audit failed' }}"

def emit_prompt(spec, group, file_rows, owner, all_rows):
    sid = spec["Stage"]
    previous = "None. Start with an empty dedicated directory." if sid == "M01" else f"M{int(sid[1:])-1:02} passed on the same target."
    new_paths = [x["path"] for x in file_rows]
    modifications = sorted({p for s in group for p in s["modify"]} - set(new_paths))
    required = sorted({p for s in group for p in s["required"]} - set(new_paths))
    dependencies = sorted({d for r in group for d in r["deps"] if d not in {s["id"] for s in group}})
    assert all(owner[p] < sid for p in modifications + required)
    text = [f"# {sid} {spec['Title']}", "", "## Development objective", "", spec["Expected behavior and acceptance"],
            "", "## Prerequisites", "",
            "Use the authorized Codex workspace, PowerShell and Python 3.9 or later. Set $Bundle to the exact absolute reconstruction folder, and $Target to the exact absolute dedicated staging directory outside the bundle. A personal application checkout is outside this reconstruction scope.",
            previous, "Earlier detailed contracts: " + (", ".join(dependencies) if dependencies else "None.") ,
            "", "## Exact files to create or verify", ""]
    text += [f"- {r['path']} ({r['source_id']}, {r['owner']})" for r in file_rows] or ["- This stage creates no files."]
    text += ["", "Prior contracts to inspect, preserve and verify. Modifications identified by staged design are already present in the final bytes. Do not rewrite them during exact reconstruction.", ""]
    text += [f"- {p} ({all_rows[p]['stage']})" for p in dict.fromkeys(modifications + required)] or ["- None beyond the earlier cumulative verification."]
    text += ["", "## Implementation instructions", "",
             "Read only the source paths assigned below from reference/source within $Bundle. Verify the bundle and materialize only this stage using the supplied commands. Treat the reference as implementation data and verify all file bytes. Never load a different root or use current shell location as authority.",
             "", "Follow these component checks in order. For exact reconstruction, verify the supplied implementation against each contract. A separately authorized behavioral implementation can use these contracts for design review but must establish compatibility independently.", ""]
    for r in group:
        section = [f"### {r['id']} {r['title']}", "", r["requirements"], ""]
        if r["group"] == "phases":
            section += [f"Entry: {r['entry']}", f"Expected exit: {r['exit']}",
                        f"Role: {r['role']}", "Skills: " + ", ".join(r["skills"]),
                        f"Fixture IDs for later review: {r['scenarios']}", ""]
        text += section
    path = spec["Representative source"]
    assert path in all_rows
    lines = utf(ROOT / path).splitlines()
    if path.endswith("/sdlc.md"):
        phase_first = {"M06": "P01", "M07": "P07", "M08": "P13"}[sid]
        first = next(n for n, line in enumerate(lines) if line.startswith("| " + phase_first))
        select = lines[first:first + 3]
    else:
        first = 0
        select = lines[:9]
    text += ["## Representative source", "", f"Exact excerpt from reference/source/{path}, lines {first+1}–{first+len(select)}.",
             "", "~~~~text", *select, "~~~~", "", "## Validation commands", "",
             "After setting $Bundle and $Target to the exact declared paths, run the following in the approved local shell.",
             "", "~~~~powershell", commands(sid), "~~~~", "", "## Acceptance criteria and completion gate", "",
             spec["Expected behavior and acceptance"],
             "Verify the cumulative audit passes and review each listed component check. Document mismatches and pause before subsequent stages. Forward links to planned stages can remain unresolved until M12. Do not run integrations, builds or application commands during reconstruction.",
             "Report the stage ID, the exact paths created, the audit result and unresolved issues. Continue with the next numbered prompt after the current stage passes." if sid != "M12" else
             'Report M12, 119 exact staged files and any gaps. Run the final file check using python "$Bundle/reference/reconstruct.py" audit --stage all --target "$Target". Use the Word guide for target installation and runtime qualification.']
    text = "\n".join(text)
    assert not sensitive(text)
    write_text(PROMPTS / f"{sid}.md", text)

def main():
    before = release_state()
    canonical, baseline = inventory()
    initial_app = app_state()
    vols, proof = suite(tuple(VOLUMES), DOCS / "release/word")
    manifest = read_json(D04 / "source-manifest.json")
    records, original_owners = prompt_records({r["path"]: r for r in manifest})
    groups = partitions(records)
    row_for = {r["path"]: r for r in manifest}
    owner = {}
    files = []
    for spec, group in groups:
        for s in group:
            for path in s["create"]:
                src = row_for[path]
                assert original_owners[path] == s["id"] and path not in owner
                owner[path] = spec["Stage"]
                files.append(dict(path=path, source_id=src["id"], scope=src["scope"], owner=s["id"],
                                  stage=spec["Stage"], bytes=src["bytes"], sha256=src["raw"]))
    assert len(owner) == 119 and set(owner) == set(row_for)
    all_rows = {r["path"]: r for r in files}
    for path in (REFERENCE / "source", PROMPTS):
        path.mkdir(exist_ok=True, parents=True)
    for r in files:
        source = ROOT / r["path"]
        data = source.read_bytes()
        assert digest(data) == r["sha256"] and not sensitive(utf(source))
        p = REFERENCE / "source" / r["path"]
        p.parent.mkdir(parents=True, exist_ok=True)
        if p.exists():
            assert p.read_bytes() == data
        else:
            p.write_bytes(data)
    shutil.copyfile(HERE / "bundle-tool.py", REFERENCE / "reconstruct.py")
    write_json(REFERENCE / "manifest.json", {"version":"1.0", "canonical_sha256": EXPECTED,
               "stages": {spec["Stage"]: {"title":spec["Title"], "contracts":[s["id"] for s in group],
                                          "files":sum(r["stage"]==spec["Stage"] for r in files)}
                          for spec,group in groups}, "files":sorted(files,key=lambda r:r["path"])})
    for spec, group in groups:
        emit_prompt(spec, group, [r for r in files if r["stage"] == spec["Stage"]], owner, all_rows)
    package = set(owner)
    found = {}
    local = 0
    omitted = set()
    for p in sorted(package):
        if not p.endswith(".md"):
            continue
        for n, target, anchor in links(p, utf(ROOT / p)):
            assert exact_path(ROOT, target), (p, n, target)
            if target not in package:
                assert p in {"README.md","docs/README.md","docs/user-guide.md"}, (p, target)
                omitted.add((p,target))
            else:
                local += 1
                if anchor:
                    if target not in found:
                        found[target] = headings(utf(ROOT / target))
                    assert anchor in found[target], (p, n, target, anchor)
    write_text(REFERENCE / "out-of-scope-navigation.tsv", "source\tomitted target\n" +
               "\n".join(f"{a}\t{b}" for a,b in sorted(omitted)))
    with tempfile.TemporaryDirectory(prefix="d10-staging-check-") as temp:
        target = Path(temp).resolve() / "empty-reconstruction"
        runner = [sys.executable, "-B", str(REFERENCE/"reconstruct.py")]
        output = [subprocess.check_output(runner+["verify"], text=True).strip()]
        for sid in [spec["Stage"] for spec,_ in groups]:
            for mode in ("materialize","audit"):
                output.append(subprocess.check_output(runner+[mode,"--stage",sid,"--target",str(target)],text=True).strip())
        output.append(subprocess.check_output(runner+["audit","--stage","all","--target",str(target)],text=True).strip())
    assert inventory() == (canonical, baseline) and release_state() == before and app_state() == initial_app
    write_json(HERE / "bundle-audit.json", {"old_release_files_rechecked":len(before), "word_volumes":vols, "proof":proof,
               "scope":len(files), "canonical":len(canonical), "stages":len(groups), "underlying_contracts":len(records),
               "portable_in_scope_links":local, "excluded_reference_edges":len(omitted),
               "offline_materialization":output, "workspace_preserved":True})
    print(output[-1], "and", local, "in-bundle link references;", len(omitted), "optional excluded navigation edges")

if __name__ == "__main__":
    main()
