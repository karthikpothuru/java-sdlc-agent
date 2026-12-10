"""Build D05 only after the verified D04 gate; verify every copyable Word prompt."""

from pathlib import Path
from collections import Counter
import json
import re
import subprocess
import sys

OUT=Path(__file__).resolve().parent
D04=OUT.parent/"07-implementation-reference"
sys.path.insert(0,str(D04))

from document_tools import D02, D03, EXPECTED, ROOT, anchored_text, chapter, content, digest, document, inspect_doc, inventory, linked_rows, literal, utf, word
from source_inventory import links
from prompt_catalog import CATEGORY, SCENARIOS, master_text, prompt_records, render_prompt

DEST=OUT/"08-Independent-Agent-Reconstruction-Prompt-Playbook.docx"
MATRICES=[]
ARTIFACTS=[word.clean(r[0]) for r in word.table_rows(utf(ROOT/"harness/templates/README.md"))[1:]]


def gate_check():
    gate=json.loads((D04/"D04-gate.json").read_text(encoding="utf-8"))
    report=D04/"07-Implementation-and-Source-Code-Reference.docx"
    assert gate["gate"]=="PASS" and gate["baseline_sha256"]==EXPECTED
    assert gate["canonical"]==112 and gate["companions"]==7 and gate["phases"]==18
    assert gate["normalized_equivalent"]==119 and gate["raw_equivalent_after_metadata_restoration"]==119
    assert gate["drift"]=={"Matched":84,"Divergent":23,"Missing":5}
    assert digest(report.read_bytes())==gate["docx_sha256"]
    names,raw=inventory()
    return names,raw,gate


def emit_checker(manifest):
    expected=list(manifest)
    canonical=[f for f,r in manifest.items() if r["scope"]=="canonical"]
    raw={p:r["raw"] for p,r in manifest.items()}
    agents={p:re.search(r"^name:\s*(.*)$",utf(ROOT/p),re.M)[1] for p in expected if p.endswith(".agent.md")}
    skills=set(re.findall(r"^## (.*)$",utf(ROOT/".github/skills/junit-generation/SKILL.md"),re.M))
    roles=set(re.findall(r"^## (.*)$",utf(ROOT/".github/agents/testing.agent.md"),re.M))
    state=set(re.findall(r"^\s+([A-Z_]+) --> ([A-Z_]+)$",utf(ROOT/"harness/workflows/state.md"),re.M))
    index={p for n,p,h in links("docs/README.md",utf(ROOT/"docs/README.md")) if p not in expected}
    arch={("README.md","PROJECT-STATUS.md"),
          ("docs/user-guide.md","docs/customer-api-sandbox-qualification.md")}
    parts=[("EXPECTED",expected),("CANONICAL",canonical),("APPROVED_FINGERPRINT",EXPECTED),("RAW_HASHES",raw),
           ("AGENT_NAMES",agents),("SKILL_HEADINGS",skills),("ROLE_HEADINGS",roles),("STATE_EDGES",state),
           ("ARTIFACTS",ARTIFACTS),("OPTIONAL_INDEX_REFERENCES",index),("OPTIONAL_ARCHIVE_REFERENCES",arch)]
    def det(v):
        if isinstance(v,set):
            return "set("+repr(sorted(v))+")"
        if isinstance(v,dict):
            return "{\n"+"".join(f"    {k!r}: {x!r},\n" for k,x in v.items())+"}"
        if isinstance(v,list):
            return "[\n"+"".join(f"    {x!r},\n" for x in v)+"]"
        return repr(v)
    checks="# Standalone read-only structural checker, not a harness runtime component.\n"+"\n\n".join(
        f"{k} = {det(v)}" for k,v in parts)+"\n\n"+(OUT/"verifier-body.txt").read_text(encoding="utf-8")
    f=OUT/"verify_reconstruction.py"
    f.write_text(checks,encoding="utf-8",newline="\n")
    run=subprocess.run([sys.executable,"-B",str(f),"--root",str(ROOT),"--approach","B"],
                       capture_output=True,text=True,encoding="utf-8",errors="replace",check=False)
    if run.returncode:
        raise ValueError(run.stdout+"\n"+run.stderr)
    (OUT/"local-checker-test.txt").write_text("Read-only reference baseline self-check. No reconstruction or native run performed.\n"+run.stdout,encoding="utf-8",newline="\n")
    return checks


def phase_label(p):
    if p.get("phase"):
        return p["phase"]
    phase_paths={f for f in p["create"]+p["modify"] if "/agents/" in f or "/skills/" in f}
    phase_data=json.loads((D03/"phase-map.json").read_text(encoding="utf-8"))
    hits=[k for k,v in phase_data.items() if f".github/agents/{v['owner']}.agent.md" in phase_paths or any(
        f".github/skills/{s}/SKILL.md" in phase_paths for s in v["skills"])]
    if hits:
        return ", ".join(hits)
    if p["id"] in {"R16","RX01","RX02","RX06","RX07"}:return "P02 and affected dependents"
    if p["id"] in {"R18","RX05","RX08","RX11"}:return "P08 and monitored operations"
    if p["id"] in {"RX09","RX12"}:return "P12–P13 and interrupted effects"
    if p["id"] in {"RX13","RX14","RX15"}:return "P17–P18 and evidence generation"
    return "Shared, all phases where applicable"


def matrix(doc,key,stages,owners,manifest):
    MATRICES.append(key)
    if key=="dependencies":
        linked_rows(doc,["Prompt","Earlier verified stage IDs","Entry gate"],
                    [([p["id"],", ".join(p["deps"]) or "None",
                       "Verify named dependencies and expected paths before edits."],f"prompt{p['id']}") for p in stages],
                    "Reconstruction prompt dependencies",[.16,.35,.49])
    elif key=="files":
        linked_rows(doc,["Source","Creation owner","Conditional patch references"],
            [([f,owners[f],", ".join(p["id"] for p in stages if f in p["modify"]) or "None"],
              f"prompt{owners[f]}") for f in manifest],"Source-to-prompt mapping",[.59,.17,.24])
    elif key in {"phase","component","scenarios"}:
        values={
            "phase":("Mapped phase",[phase_label(p) for p in stages]),
            "component":("Component or workstream",[p["title"] for p in stages]),
            "scenarios":("Validation scenario or verification",[p.get("scenarios",SCENARIOS.get(p["id"],"Canonical contract comparison")) for p in stages]),
        }[key]
        linked_rows(doc,["Prompt",values[0]], [([p["id"],v],f"prompt{p['id']}") for p,v in zip(stages,values[1])],
                    "Prompt-to-"+key+" mapping",[.19,.81])
    elif key=="approaches":
        word.table(doc,[["Mode","Identity check","Acceptance"],
          ["A approved package","Verify authorised raw bytes and normalized package fingerprint; separately review overlay.","Local package install/discovery checks, then approved qualification."],
          ["B exact source listings","Restore path and line-ending metadata; verify raw and normalized hashes.","Exact source and metadata checks, then approved qualification."],
          ["C independent prompts","Verify path, semantic contracts, permissions, outputs and regressions; digest records provenance.","Structural review, simulated expected decisions and separately approved native qualification."],
        ],"Source-based and prompt-based reconstruction")
    elif key=="clients":
        word.table(doc,[["Client","Declared use","Verification or fallback"],
          ["IntelliJ IDEA / GitHub Copilot","Package reference Agent mode with approved plugin, Git and target Java build environment.","Verify actual customization discovery and native scope. Use explicit approved file references where required."],
          ["VS Code / GitHub Copilot","Portability path with client-specific profile, prompt and MCP locations.","Verify installed feature availability, workspace trust and effective tool consent independently."],
          ["Other organisation-approved assistant","Can author files in an approved isolated workspace.","No presumed native profile import. Use textual references, native scope controls and a qualified target runtime."],
        ],"Client compatibility")
    elif key=="approvals":
        word.table(doc,[["Decision","Owner evidence","Gate"],
          ["Source/package distribution","Trusted organisation owner confirms actual approved archive or approved design.","Block unapproved transfer."],
          ["Workspace and assistant","Owner confirms exact repository/workspace and approved client/tool policy.","Verify root and permitted edits before work."],
          ["Runtime integration","Separate approved disposable target, exact Jira permissions, Git and command scope.","Runtime checklists alone do not grant authority."],
          ["Unexpected expansion or deployment","New scoped operator decision and applicable tool consent.","Do not take unlisted actions or publish automatically."],
        ],"Required organisational approvals")
    elif key=="acceptance":
        word.table(doc,[["Verification mode","Observable output","Acceptance basis"],
          ["Structural","119 portable paths, exact case, metadata, required link targets, graph, artifact and distribution hashes where relevant.","Local verifier and canonical contract inspection."],
          ["Behavioral","Fixture inputs and decision evidence for each phase, mode, recovery, gating and reporting.","Record outcomes for S/M/J/A/G separately from native evidence."],
          ["Security","Least privilege, protected storage, independent authority and exact Jira permissions.","Review data and capability evidence; no live mutation probes."],
          ["Operational","Native discovery, Git, Jira, build/tests, artefacts, evaluation and resume.","Separately approved real runtime evidence; current live qualification pending."],
        ],"Reconstruction acceptance")
    elif key=="failures":
        f=(OUT/"troubleshooting.tsv").read_text(encoding="utf-8")
        word.table(doc,[s.split("\t") for s in f.splitlines()],"Reconstruction failure and recovery",[.17,.28,.31,.24])
    else:
        raise ValueError(key)


def diagrams():
    source={
        "architecture":{"title":"Reconstruction paths and evidence",
          "nodes":[{"id":"p","label":"Approved package","x":0,"y":0,"kind":"data"},
                   {"id":"s","label":"D04 approved listings","x":1,"y":0,"kind":"data"},
                   {"id":"r","label":"Approved independent prompts","x":2,"y":0,"kind":"control"},
                   {"id":"w","label":"Isolated approved target","x":1,"y":1,"kind":"human"},
                   {"id":"v","label":"Structural and behavioral checks","x":1,"y":2,"kind":"tool"}],
          "edges":[["p","w","Install A"],["s","w","Restore B"],["r","w","Author C"],["w","v","Verify"]],
          "note":"A and B can establish exact fidelity. C establishes behavioural equivalence only after applicable checks."},
        "sequence":{"title":"Reconstruction stage dependencies",
          "nodes":[{"id":"o","label":"R00\nAuthorised discovery","x":0,"y":0,"kind":"human"},
                   {"id":"f","label":"R01–R20\nFoundation contracts","x":1,"y":0,"kind":"control"},
                   {"id":"p","label":"RP01–RP18\nPhase responsibilities","x":2,"y":0,"kind":"control"},
                   {"id":"x","label":"RX01–RX22\nCross-cutting controls","x":2,"y":1,"kind":"control"},
                   {"id":"v","label":"Static and simulated\nvalidation evidence","x":1,"y":1,"kind":"tool"},
                   {"id":"a","label":"Internal handover\nand pending live tests","x":0,"y":1,"kind":"data"}],
          "edges":[["o","f","Pin scope"],["f","p","Verify"],["p","x","Verify"],["x","v","Reconcile"],["v","a","Gate"]],
          "note":"RM00 coordinates small batches and independent verification. Any unresolved mandatory issue stops the affected step."},
    }
    from diagram_layout import render
    paths=render(source,OUT/"figures",[],[])
    (OUT/"diagrams.json").write_text(json.dumps(source,indent=2)+"\n",encoding="utf-8",newline="\n")
    return source,paths


def main():
    canon,raw,gate=gate_check()
    manifest={r["path"]:r for r in json.loads((D04/"source-manifest.json").read_text(encoding="utf-8"))}
    assert set(p for p,r in manifest.items() if r["scope"]=="canonical")==set(canon)
    stages,owners=prompt_records(manifest)
    blocks={x["id"]:render_prompt(x) for x in stages}
    assert len(re.findall(r"(?m)^    [SMAJG]\d\d \|",blocks["RX19"]))==73
    blocks["RM00"]=master_text(stages)
    folder=OUT/"prompts"
    folder.mkdir(exist_ok=True)
    for key,text in blocks.items():
        (folder/f"{key}.md").write_text(text,encoding="utf-8",newline="\n")
    checker=emit_checker(manifest)
    source,figures=diagrams()
    prose=(OUT/"playbook.md").read_text(encoding="utf-8")
    parts=[t.partition("\n")[::2] for t in re.split(r"(?m)^## \d\d ",prose)[1:]]
    heads=[t for t,b in parts]
    d=document("Independent Agent Reconstruction Prompt Playbook","D05",heads,"Approved package, source-based and prompt-based reconstruction")
    stage_lookup={p["id"]:p for p in stages}
    added=set()
    for n,(title,body) in enumerate(parts,1):
        chapter(d,n,title)
        for line in body.splitlines():
            if line.startswith("@figure "):
                word.add_figure(d,line[8:],figures,source)
            elif line.startswith("@matrix "):
                matrix(d,line[8:],stages,owners,manifest)
            elif line.startswith("@verifier"):
                d.add_heading("Standalone local verifier",2)
                content(d,"Copy this complete checker into a plain-text editor as verify_reconstruction.py. Where approved run python -B verify_reconstruction.py --root <authorised-target> --approach B. Select A or C as applicable. The read-only checker validates expected paths, local relative links, front-matter structure, phase and status rows, artifact names, rubric and source hashes for A/B. It does not establish behavioral or live equivalence.")
                literal(d,checker,"verifierSource",25000)
            elif line.startswith("@prompts "):
                key=line[9:]
                selected=[x["id"] for x in stages if x["group"]==key] if key!="master" else ["RM00"]
                for pid in selected:
                    assert pid not in added,pid
                    added.add(pid)
                    name=stage_lookup[pid]["title"] if pid!="RM00" else "Master controlled reconstruction"
                    d.add_heading(f"{pid}  {name}",2)
                    content(d,"Before use, confirm the authorised target and verified dependencies. Copy the entire shaded prompt only.")
                    literal(d,blocks[pid],f"prompt{pid}",16000+len(added))
                    content(d,"After use, review the exact diff, record checks and any pending reference or decision, and continue only after the gate is verified.")
            elif line.strip():
                content(d,line)
    assert added==set(blocks) and len(MATRICES)==10,(added^set(blocks),MATRICES)
    d.save(DEST)
    saved=inspect_doc(DEST,17,2)
    copied=anchored_text(saved,"prompt")
    assert copied=={"prompt"+pid:text for pid,text in blocks.items()}
    assert all(len(re.findall(r"(?m)^\d\d\. ",p))==38 for p in copied.values())
    assert anchored_text(saved,"verifier")=={"verifierSource":checker}
    after,after_raw=inventory()
    assert after==canon and after_raw==raw
    assert digest((D04/"07-Implementation-and-Source-Code-Reference.docx").read_bytes())==gate["docx_sha256"]
    report={"stage":"D05","baseline_sha256":EXPECTED,"D04_gate":"PASS","chapters":17,"foundation_prompts":21,
        "phase_prompts":18,"cross_cutting_prompts":22,"master_prompts":1,"complete_prompts":len(blocks),
        "prompt_fields":38,"prompt_word_fidelity":len(copied),"diagrams":2,"tables":len(saved.tables),"matrices":len(MATRICES),
        "unique_creation_ownership":len(owners),"canonical_paths":len(canon),"all_dependencies_preceding":True,
        "local_checker_reference_baseline":"PASS","actual_clean_room_execution":"Not performed",
        "word_visual":"Pending approved renderer","sha256":digest(DEST.read_bytes())}
    (OUT/"D05-validation.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()

