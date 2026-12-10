"""Author and inspect the stand-alone D10 Word guide."""
import csv
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "09-operations-assurance"))
from assurance import D03, EXPECTED, ROOT, VOLUMES, read_json, write_json, xml_review
from document_tools import anchored_text, chapter, content, digest, document, inspect_doc, literal, utf, word
sys.path.insert(0, str(HERE.parent / "03-architecture-comparison"))
from build_publications import pictures
from diagram_layout import network, workflow_panel

FILE = "D10-Minimal-Developer-Architecture-and-Reconstruction-Guide.docx"
PHASE_SOURCE = "harness/workflows/sdlc.md"
PREFLIGHT = r"""# Set $BaseRef and $ArtifactPath from the trusted decision before running.
Get-Location
git rev-parse --show-toplevel
git status --short --branch
git rev-parse --verify $BaseRef
Get-Command git,java
java -version
Test-Path -LiteralPath '.\mvnw.cmd' -PathType Leaf
git check-ignore -- $ArtifactPath"""
EXECUTION = """Illustrative requested run. Replace every bracketed value with trusted operator inputs and submit only after separate authorization.

Start a new AUTONOMOUS run in <authorized canonical sandbox root> for <verified test issue key>. Follow .github/prompts/execute-sdlc.prompt.md and select SDLC Orchestrator. Use ENTERPRISE_STRICT and the independently verified official read-only Jira connection, identity and <approved site and project>. Pin <repository identity>, <approved base ref and SHA>, <exact branch> and <approved scope revision>.

For the greeting story, review the approved module and exact files <source path> and <test path>. Preserve null behavior and internal spaces. Allow only <approved exact test and build commands> in <approved cwd>, bounded by <UTC deadline>, <maximum monitored dispatches> and <repair limit up to three>. Use <approved ignored run root, handling policy and retention>.

At P08 compare the actual plan to this trusted authorization and request any missing operation-level decision. Keep required client consent enabled. Pause for unresolved authority, scope, evidence or budget. Verify current JUnit and required build results, security, acceptance, evaluation and P18. Report unknowns as unknowns. No Jira writes, Git push, deployment, dependency changes or migrations are in scope."""
FAILURE = {
    "P01": "Stop for invalid root, tool, storage, authorization or profile evidence. Bind missing trusted inputs before retry.",
    "P02": "Block on failed retrieval or mandatory ambiguity. An authorized export is a separate rehearsal with explicit provenance.",
    "P03": "Block on repository/module mismatch, unknown base or alignment uncertainty. Ask for trusted correction.",
    "P04": "Stop if dependency, module or data impact exceeds scope. Revise the scope before work proceeds.",
    "P05": "Resolve required design, data or compatibility decisions. A schema change requires separate approval.",
    "P06": "Replan incomplete or expanded scope. Reconcile any resulting upstream changes before resubmission.",
    "P07": "Resolve missing criteria coverage or unapproved commands. Capture proposed authorized manual evidence where needed.",
    "P08": "Record the uncovered or denied decision and pause. Requests and runtime consent do not imply business approval.",
    "P09": "Stop for dirty worktree, mismatched HEAD or uncertain prior branch effects. Reconcile before any further mutation.",
    "P10": "Stop out-of-scope changes. For a planned correction, preserve actual diff and approval, and reopen affected evidence.",
    "P11": "Stop for unapproved test edits. Keep existing assertions intact and bind tests to traceable criteria.",
    "P12": "Record actual failure and fresh reports, then apply P13 only for a repairable failure under current approval.",
    "P13": "Pause for new approval, exhausted budget or uncertain effect. Keep all attempts and require fresh P12 evidence.",
    "P14": "Review blockers. Reopen P10 or P11 under approval and rerun affected test or review phases.",
    "P15": "Preserve critical findings and block advancement while unresolved. Use scoped defensive remediation.",
    "P16": "Block or fail unresolved mandatory criteria. A scoped fix reopens affected phases and invalidates stale proof.",
    "P17": "Score current verified evidence and apply hard failures. A halted run can have interim evaluation without phase advancement.",
    "P18": "Record failed predicates or incomplete evidence. A valid existing P18 outcome is reported without replay.",
}
NEXT = {
    "P08": "P09 after verified approval. Otherwise pause or block.",
    "P12": "P13 repair after failure. On first-pass success, account for P13 as skipped and continue to P14.",
    "P13": "P12 after an approved repair. If the first pass succeeded, the skipped row allows P14.",
    "P14": "P15 after a verified pass, or reopen affected P10/P11 work.",
    "P15": "P16 after a verified pass.",
    "P16": "P17 after a verified pass, or reopen affected P10/P11 work.",
    "P17": "P18 for final recording of a completed evaluation, including non-successful disposition.",
    "P18": "Terminal or blocked disposition. Recheck before success.",
}
READING = {
    "01": "Catalogue and approved release status.",
    "02": "D02 architecture, workflow control and boundaries.",
    "03": "D02B individual-agent comparison and adoption.",
    "04": "D03 exact phases, checkpoints and acceptance.",
    "05": "D06A install, preflight, verification and rollback.",
    "06": "D06B example usage, prompts and artifact review.",
    "07": "D04 source inventory, exact listings and implementation.",
    "08": "D05 detailed component prompts and source ownership.",
    "09": "D07 evaluation, guardrails, troubleshooting and maintenance.",
}

def phase_rows():
    marker = re.compile(r"^\| P\d\d ")
    rows = [[word.clean(x.strip()) for x in line.strip("|").split("|")]
            for line in utf(ROOT / PHASE_SOURCE).splitlines() if marker.match(line)]
    assert len(rows) == 18 and [r[0][:3] for r in rows] == [f"P{i:02d}" for i in range(1,19)]
    return rows

def phase_cards(doc, rows):
    definitions = read_json(D03 / "phase-map.json")
    phase_proof = []
    for index, (title, entry, act, exit_) in enumerate(rows, 1):
        phase = title[:3]
        data = definitions[phase]
        role = f".github/agents/{data['owner']}.agent.md"
        skills = [f".github/skills/{s}/SKILL.md" for s in data["skills"]]
        assert all((ROOT / p).is_file() for p in [role] + skills)
        heading = doc.add_heading(title, 2)
        if index > 2 and index % 2 == 1:
            heading.paragraph_format.page_break_before = True
        word.table(doc, [["Field","Canonical contract and developer notes"],["Objective and action", act],
                         ["Expected input", data["inputs"]], ["Owner and skills", role + "\n" + ", ".join(data["skills"])],
                         ["Entry", entry], ["Expected outputs and exit", data["outputs"] + "\n" + exit_],
                         ["Failure handling", FAILURE[phase]], ["Next", NEXT.get(phase, f"P{index+1:02d} after the stated exit.")]],
                   title=title + " phase contract", fractions=[.24,.76])
        phase_proof.append({"phase":phase,"role":role,"skills":skills})
    return phase_proof

def source_reference(doc, path, marker, n, explanation):
    raw = utf(ROOT/path).splitlines()
    indices = [i for i,t in enumerate(raw) if t.startswith(marker)]
    assert len(indices) == 1, (path, marker)
    start = indices[0]
    exact = "\n".join(raw[start:start+n])
    doc.add_paragraph(f"Source excerpt, lines {start+1}–{start+n}  {path}", style="Source")
    number = len(word.EXCERPTS) + 1
    literal(doc, exact, f"excerpt{number:02d}", 200+number)
    content(doc, explanation)
    word.EXCERPTS.append((path,start+1,start+n,exact))

def table_data(audit):
    src = (HERE / "tables.txt").read_text(encoding="utf-8")
    tables = {}
    for key, title, body in re.findall(r"(?ms)^## (\w+) / (.+?)\n(.*?)(?=^## |\Z)", src):
        rows = [[x.strip() for x in l.split("|")] for l in body.splitlines() if l.strip()]
        assert all(len(row) == len(rows[0]) for row in rows), key
        tables[key] = title, rows
    stages = read_json(HERE / "reconstruction/reference/manifest.json")["stages"]
    tables["stages"] = "Twelve copyable development prompts", [["Prompt", "Purpose", "Detailed contract range", "New files"]] + [
            [f"reconstruction/prompts/{k}.md",v["title"],v["contracts"][0]+"–"+v["contracts"][-1],str(v["files"])]
            for k,v in stages.items()]
    tables["roles"] = "Verified specialist handoffs", [["Phase","Owner","Scoped input","Returned artifact"]] + [
        [word.clean(c) for c in r] for r in word.table_rows(utf(ROOT/"harness/workflows/handoffs.md"))[1:]]
    tables["reading"] = "Reading and verification references within the existing release", [["Word volume and verified title","Read for"]] + [
        [f'{r["id"]} {r["title"]}', READING[r["id"]]] for r in audit["word_volumes"]]
    return tables

def main():
    bundle = read_json(HERE/"bundle-audit.json")
    assert bundle["scope"] == 119 and bundle["stages"] == 12
    combined = "\n".join((HERE/p).read_text(encoding="utf-8") for p in ("guide.md","guide-tail.md"))
    sections = re.findall(r"(?ms)^## (\d{2}) (.+?)\n(.*?)(?=^## \d{2} |\Z)", combined)
    assert [int(i) for i,_,_ in sections] == list(range(1,15))
    specs = read_json(HERE/"diagrams.json")
    images = pictures(HERE,{k:v for k,v in specs.items() if k not in {"phases", "runstates", "recovery"}})
    for key in ("runstates", "recovery"):
        images[key] = HERE / f"figures/{key}.png"
        network(specs[key]).save(images[key], dpi=(300,300), optimize=True)
    rows = phase_rows()
    images["phases"] = HERE/"figures/phases.png"
    workflow_panel(specs["phases"], [r[0] for r in rows]).save(images["phases"], dpi=(300,300), optimize=True)
    tables = table_data(bundle)
    doc = document("Minimal Developer Architecture and Independent Reconstruction Guide", "D10",
                   [t for _,t,_ in sections],"Enterprise SDLC Harness AI Agent")
    cover = next(p for p in doc.paragraphs if p.style.name == "Title")
    cover.runs[0].font.size = word.Pt(33)
    for t in doc.tables:
        for r in t.rows:
            if r.cells[0].text in {"Date", "1.0"}:
                r.cells[1].text = "10 December 2026"
            if r.cells[0].text == "D02/D03 user acceptance":
                r.cells[0].text = "D10 companion"
                r.cells[1].text = "Portable reconstruction reference and 12 Markdown prompts."
    for run in doc.sections[0].header.paragraphs[0].runs:
        run.text = run.text.replace("RECONSTRUCTION PLAYBOOK","D10 DEVELOPER GUIDE")
    used = []
    for i,title,body in sections:
        chapter(doc,int(i),title)
        if i != "01":
            doc.paragraphs[-1].paragraph_format.page_break_before = True
        for line in body.splitlines():
            if not line.strip():
                continue
            if line.startswith("@figure "):
                word.add_figure(doc,line[8:],images,specs)
            elif line.startswith("@table "):
                k = line[7:]
                heading, cells = tables[k]
                widths = {"stages":[.33,.36,.20,.11],"roles":[.15,.20,.33,.32],"reading":[.52,.48]}.get(k)
                word.table(doc,cells,heading,widths)
                used.append(k)
            elif line.startswith("@excerpt "):
                path, marker, n, reason = line[9:].split("|",3)
                source_reference(doc,path, marker, int(n),reason)
            elif line == "@phases":
                phase_proof = phase_cards(doc,rows)
            elif line == "@preflight":
                literal(doc,PREFLIGHT,"preflight",402)
            elif line == "@execution":
                literal(doc,EXECUTION,"execution",403)
            else:
                content(doc,line)
    assert set(used) == set(tables) and len(used) == len(set(used))
    assert len(word.EXCERPTS) == 6 and len(phase_proof) == 18
    target = HERE / FILE
    doc.save(target)
    opened = inspect_doc(target,14,9)
    links = xml_review(target,opened)
    for idx,(path,a,b,value) in enumerate(word.EXCERPTS,1):
        assert "\n".join(utf(ROOT/path).splitlines()[a-1:b]) == value
        id = f"excerpt{idx:02d}"
        assert anchored_text(opened,id) == {id:value}
    assert anchored_text(opened,"execution")=={"execution":EXECUTION}
    write_json(HERE/"word-audit.json",{"sha256":digest(target.read_bytes()),"bytes":target.stat().st_size,
        "name":FILE,"chapters":14,"figures":9,"tables":len(opened.tables),"exact_excerpts":len(word.EXCERPTS),
        "internal_links":links,"phase_ownership":phase_proof,"baseline":EXPECTED})
    print(target.name, len(opened.tables), "tables and", len(word.EXCERPTS), "verified excerpts")

if __name__=="__main__":
    main()
