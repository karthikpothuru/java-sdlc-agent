"""Generate D04 and complete the source extraction gate before D05."""

from collections import Counter, defaultdict
from pathlib import Path
import json
import re

from document_tools import D02, D03, EXPECTED, chapter, content, digest, document, inspect_doc, inventory, linked_rows, utf, word
from file_walkthroughs import ARTIFACTS, PHASES, TITLES, applicability, kind, per_file, phase_walk
from source_inventory import COMPANIONS, OMITTED, audit_links, extract_and_verify, prior_drift, record

OUT=Path(__file__).resolve().parent
DEST=OUT/"07-Implementation-and-Source-Code-Reference.docx"


def matrices(doc,records,drift):
    entries=list(records.items())
    def files(title,cols,f,widths):
        linked_rows(doc,cols,[(f(p,r),r["anchor"]) for p,r in entries],title,widths)
    files("File-to-component and listing index",["File","Listing","Component"],lambda p,r:[p,r["id"],r["kind"]],[.53,.13,.34])
    files("File-to-phase mapping",["File","Phase applicability"],lambda p,r:[p,r["phases"]],[.55,.45])
    agents=[(p,r) for p,r in entries if p.endswith(".agent.md")]
    linked_rows(doc,["Agent","Skill references"],[([p,", ".join(sorted(set(re.findall(r"skills/([^/]+)/SKILL\.md",r["text"])))) or "Applicable workflow roles"],r["anchor"]) for p,r in agents],
                "Agent-to-skill mapping",[.43,.57])
    prompts=[(p,r) for p,r in entries if "/prompts/" in p]
    linked_rows(doc,["Prompt","Agent selection"],[([p,", ".join(re.findall(r"agents/([^/]+\.agent\.md)",r["text"])) or "Orchestrator or scoped role by invocation"],r["anchor"]) for p,r in prompts],
                "Prompt-to-agent mapping",[.47,.53])
    files("File dependency mapping",["File","Direct repository-relative references"],lambda p,r:[p,", ".join(r["deps"]) or "No direct file link"],[.39,.61])
    word.table(doc,ARTIFACTS,"Artifact-to-template mapping",[.58,.42])
    word.table(doc,[["State fields","Contracts"],["Story, execution, generation, writer, phase rows and pending effect","harness/memory/checkpoints.md; harness/templates/checkpoint.md"],
        ["Schema 2 mode, run/stop state, target, approval and budgets","harness/memory/controller-state.md; harness/workflows/controller.md"],
        ["Jira selection, candidate, profile, credential and enforcement","harness/workflows/jira-retrieval.md; harness/memory/controller-state.md"],
        ["Case, skip and invalidation requirements","harness/workflows/state.md"],["09 derived view","harness/templates/execution-state.md"]],"State-field-to-contract mapping")
    word.table(doc,[["Control","Canonical implementation"],["Workspace and independent scope","harness/tools/workspace-boundary.md; harness/tools/capabilities.md"],
        ["Strict and personal Jira policy","harness/policies/governance-profiles.md"],["P08 envelope","harness/policies/upfront-authorization.md; harness/templates/approval-register.md"],
        ["Separate approval and correction scope","harness/policies/governance.md; harness/guardrails/checklist.md"],["Recovery authority","harness/recovery/resume.md"]],"Governance-rule-to-source mapping")
    word.table(doc,[["Rule","Source"],["Scoring and hard failures","harness/evaluations/rubric.md"],
                    ["Acceptance","harness/templates/requirements-traceability.md; .github/skills/acceptance-validation/SKILL.md"],
                    ["Evidence mode and metrics","harness/observability/evidence.md; harness/observability/autonomy.md"],
                    ["Final disposition","harness/workflows/completion.md; harness/templates/final-execution-report.md"]],"Evaluation-rule-to-source mapping")
    word.table(doc,[["Fixture scope","Source and contract"],["S01–S13, M01–M11","tests/scenarios.md; phase and recovery contracts"],
        ["J01–J12, A01–A20","tests/autonomy-scenarios.md; controller and Jira retrieval"],
        ["G01–G17","tests/governance-profile-scenarios.md; profiles and schema 2 binding"],
        ["Static and separate runtime","tests/static-validation.md; tests/runtime-checklist.md"]],"Validation-scenario-to-source mapping")
    files("Complete listing coverage",["File","Listing","Scope","Lines"],lambda p,r:[p,r["id"],r["scope"],str(r["lines"])],[.58,.15,.18,.09])
    files("Source checksum manifest",["File","Raw SHA-256","Normalized SHA-256"],lambda p,r:[p,r["raw"],r["normalized"]],[.40,.30,.30])
    linked_rows(doc,["File and replacement","Previous walkthrough","Status","Reconciliation"],[
        ([f+" "+records[f]["id"],p,s,"New canonical listing verified"],records[f]["anchor"]) for f,(p,s) in sorted(drift.items())],
        "Documentation drift reconciliation",[.31,.31,.14,.24])
    rows=[line.split("\t") for line in (OUT/"enhancement-cases.tsv").read_text(encoding="utf-8").splitlines()]
    word.table(doc,rows,"Future enhancement impact",[.16,.31,.29,.24])


def main():
    canonical,baseline=inventory()
    records={p:record(p,"canonical" if i<=112 else "companion",i) for i,p in enumerate(canonical+COMPANIONS,1)}
    deps=defaultdict(set)
    uses=defaultdict(set)
    edges,nodes,missing,headings=audit_links(canonical)
    for f,n,t,h in edges:
        if f!=t:
            deps[f].add(t)
            if f in records:
                uses[t].add(f)
    for f,r in records.items():
        r.update(deps=sorted(deps[f]),uses=sorted(uses[f]),kind=kind(f),phases=applicability(f))
    drift=prior_drift(canonical)
    prose=(OUT/"design-and-operation.md").read_text(encoding="utf-8")
    shared=[t.partition("\n")[::2] for t in re.split(r"(?m)^## ",prose)[1:]]
    heads=[title for title,body in shared]+list(TITLES.values())+[f"{r['id']} {p}" for p,r in records.items()]+[
        "Reference matrices and enhancement cases","Source reconstruction verification and glossary"]
    d=document("Implementation and Source Code Reference","D04",heads,"Canonical source, phase implementation and maintenance")
    n=0
    for j,(t,b) in enumerate(shared):
        n+=1
        chapter(d,n,t)
        content(d,b)
        if j in {1,2}:
            key="high-level" if j==1 else "low-level"
            figs=json.loads((D02/"diagrams.json").read_text(encoding="utf-8"))
            word.add_figure(d,key,{key:D02/"figures"/f"{key}.png"},figs)
    for phase in TITLES:
        n+=1
        d.add_page_break()
        chapter(d,n,TITLES[phase])
        phase_walk(d,phase,records)
    for f,r in records.items():
        n+=1
        chapter(d,n,f"{r['id']} {f}")
        per_file(d,r)
    n+=1
    chapter(d,n,"Reference matrices and enhancement cases")
    matrices(d,records,drift)
    n+=1
    chapter(d,n,"Source reconstruction verification and glossary")
    content(d,"Extract the listing bookmark paragraphs into isolated new relative paths. Restore the recorded UTF-8 BOM and line ending convention only after exact LF text and normalized SHA-256 match. Verify the raw checksum independently. Compare all source paths, text, front-matter delimiters and preserved indentation. No source safety or runtime claim follows solely from an equal hash.\nGlossary. An intent is a verified record preceding an operation. An outcome records an observed result. A projection is a derived view of authoritative state. A receipt is linked Jira evidence. A hard failure overrides the rubric score. A companion supports installation, navigation or operation and has a separate scope from the fixed baseline.")
    assert n==len(heads)
    d.save(DEST)
    saved=inspect_doc(DEST,n,20)
    proof=extract_and_verify(saved,records)
    names2,raw2=inventory()
    assert names2==canonical and raw2==baseline
    (OUT/"source-manifest.json").write_text(json.dumps([{k:v for k,v in r.items() if k!="text"} for r in records.values()],indent=2)+"\n",encoding="utf-8",newline="\n")
    (OUT/"source-extraction-validation.tsv").write_text("relative_path\tlisting\tLF_exact\tnormalized_SHA256\traw_SHA256\n"+"\n".join("\t".join(r) for r in proof)+"\n",encoding="utf-8",newline="\n")
    (OUT/"source-drift.tsv").write_text("relative_path\tprior_walkthrough\tstatus\tcanonical_raw_SHA256\tnew_listing\n"+"\n".join("\t".join([p,*drift[p],records[p]["raw"],records[p]["id"]]) for p in canonical)+"\n",encoding="utf-8",newline="\n")
    outcome={"stage":"D04","gate":"PASS","baseline_sha256":EXPECTED,"canonical":len(canonical),"companions":len(COMPANIONS),"optional_excluded":OMITTED,
        "chapters":n,"listings":len(proof),"phases":18,"figures":20,"tables":len(saved.tables),"reference_matrices":14,
        "raw_equivalent_after_metadata_restoration":len(proof),"normalized_equivalent":len(proof),"relative_edges":len(edges),
        "linked_nodes":len(nodes),"missing_or_wrong_case_targets":len(missing),"heading_candidates_to_review":headings,
        "unlisted_navigation_or_evidence_nodes":len(nodes-set(records)),"drift":dict(Counter(v[1] for v in drift.values())),
        "source_exclusion_requires_no_canonical_change":True,"docx_sha256":digest(DEST.read_bytes()),"visual":"Pending approved renderer"}
    (OUT/"D04-gate.json").write_text(json.dumps(outcome,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps({k:v for k,v in outcome.items() if k!="heading_candidates_to_review"},indent=2))
    print(f"Heading-anchor candidate count: {len(headings)}")


if __name__=="__main__":
    main()

