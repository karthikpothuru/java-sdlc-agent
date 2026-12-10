"""Build volume 09 and run the mandatory D07 gate."""

import json
from pathlib import Path
import re
import sys

from assurance import (DOCS,D03,D07,EXPECTED,OPERATIONS,ROOT,app_state,correct_d03,
                       file_counts,inventory,read_json,suite,write_json)
from operations_tables import tables,tab_file
sys.path.insert(0,str(DOCS/"03-architecture-comparison"))
from build_publications import pictures
from document_tools import anchored_text, chapter, content, digest, document, inspect_doc, literal, utf, word

PHASE=read_json(D03/"phase-map.json")
PHASE_ROWS={r[0].split()[0]:r for r in word.table_rows(utf(ROOT/"harness/workflows/sdlc.md"))[1:]}
ARTIFACTS={word.clean(r[0])[:2]:word.clean(r[0]) for r in word.table_rows(utf(ROOT/"harness/templates/README.md"))[1:]}
CASE_ROWS=tab_file("failures.tsv")[1:]
ENH_ROWS=tab_file("enhancements.tsv")[1:]
BLOCKS={
 "incident-template":"Incident ID: <assigned>\nClassification and access: <approved>\nScope and affected run: <exact local refs>\nLast verified phase and generation: <reference>\nUTC, observed action, intent and result: <redacted evidence>\nUnverified facts: <unknown>\nContainment and escalation: <approved owner and decision>\nNext safe action and verification: <steps>\nDisposition: <open, contained, resolved or blocked>",
 "rca-template":"RCA scope: <incident ID and exact run>\nTimeline: <last verified intent, observed effect, blocker, recovery>\nConfirmed impacts: <evidence references>\nDirect cause and enabling conditions: <facts and unknowns>\nDetection gap: <why existing controls did or did not detect>\nApproved corrective and preventive action: <owner, scope, change reference>\nRegression and acceptance: <checks, expected and verified results>",
 "qualification-template":"Target and owner: <approved disposable repository, base, branch and scope>\nClient/model: <installed build and entitlement>\nJira identity, exact site and issue: <approved redacted references>\nIndependent enforcement: <actual control evidence>\nAuthorized commands and retention: <references>\nEvidence: <01–17, receipts, actual tests, checkpoint and P18 read-back>\nNegative and recovery scenarios: <observed or pending>\nVerification and sign-off: <owners, result, limitations>",
}
WALKS=[
 (6,"Code quality skill","harness/architecture/skills.md","Use one capability",1,"Before: profiles choose bounded skills from a native metadata contract. Proposed: add code-quality SKILL.md and bind it to P14 read-only review inputs, severity and evidence. Do not introduce another writer or tool aliases. Apply skill purpose, trigger, inputs, allowed tools, checks and completion and add references to the role, phase and review artifact."),
 (22,"Additional human approval gate","harness/policies/upfront-authorization.md","At P03/P04",1,"Before: P08 validates the current actual plan. Proposed: require a specific additional trusted decision at a named pre-effect gate. Define who can approve, exact scope, timing, expiry and receipt. Keep consent independent. Link approval and phase status, record pending/denied outcomes and recheck on recovery."),
 (35,"Evaluation criterion","harness/evaluations/rubric.md","Record mode and evidence revision",1,"Before: existing seven categories sum to 100 with independently evidenced integer subcriteria. Proposed: allocate a named subcriterion inside the approved category and rebalance the former score. Define evidence, missing-value effect, historic versions and hard-failure independence."),
 (31,"Execution state field","harness/memory/controller-state.md","New runs use checkpoint schema 2",1,"Before: schema 2 extends the core and legacy schema 1 remains readable. Proposed: add an explicitly versioned field with producer, validity, missing values and compatibility. Define checkpoint and 09 projection, read-back, recovery and no rewrite of past generations."),
 (11,"Another language","harness/architecture/skills.md","Use one capability",1,"Before: Java/Spring Boot and JUnit instructions guide existing delivery. Proposed: add scoped language instructions, separate skills and a runner-specific evidence template only when needed. Match equivalent gates, observed results, scoped changes and security review. Keep Java matching and paths intact."),
 (44,"Centralized observability","harness/observability/evidence.md","Keep append-only event history",1,"Before: observed local records with operation/phase IDs and unknowns. Proposed: keep local provenance while emitting only approved minimized fields to a restricted sink. Define identity, export scope, retention, failure/delivery semantics and access independently of agent completion."),
 (42,"Programmatic guardrail enforcement","harness/guardrails/checklist.md","Before tools, confirm scope",1,"Before: Markdown tells the agent to inspect and verify scope and intent. Proposed: independent policy check compares trusted decision, resolved paths, phase and effect before a constrained adapter dispatches. Fail closed on unknown state, verify denial, preserve audit and prevent model-issued authority."),
]


def emit_table(doc, name, rows):
    n=len(rows[0])
    values=[[str(v) for v in r] for r in rows]
    widths={2:[.30,.70],3:[.22,.37,.41],4:[.17,.26,.29,.28],5:[.17,.24,.18,.20,.21]}.get(n)
    word.table(doc,values,name.replace("-"," ").capitalize(),widths)


def expand_numbers(s):
    return re.sub(r"\b(\d{2})\b",lambda m:ARTIFACTS.get(m[1],m[1]),s)


def prompts_for_operations(doc):
    blocks={}
    for p,m in PHASE.items():
        title=PHASE_ROWS[p][0]
        cases=[row[1] for row in CASE_ROWS if row[0]==p]
        issue=cases[0] if cases else "required gate or evidence missing"
        doc.add_heading(title+" troubleshooting",2)
        content(doc,f"Symptoms and likely cause  {issue}. Check for an unmet entry condition, wrong scope or invalid proof before classifying a phase failure.")
        content(doc,f"Inputs  {expand_numbers(m['inputs'])}.\nOutputs  {expand_numbers(m['outputs'])}.\nCanonical source  {m['logic'][0]}; {m['extra']}; harness/workflows/sdlc.md.\nCheckpoint and 11  Verify exact identity, actual operation/phase, current scope, lineage, authorized state and correlated intent/outcome. Expected lifecycle: {m['check']}.\nGuard and authorization  {m['auth']}.\nDiagnostic procedure  Independently compare the applicable inputs, expected exit and observed artifact. Confirm {m['verify']}. For unknown effects, pause, inspect matching tool evidence and preserve original operation.")
        content(doc,"Recovery and escalation  Rebind the exact run and verify previous writer. Adopt a proven outcome without replay. Renew approval only for affected changed scope, invalidate stale dependents and report the smallest unresolved decision. Escalate unverified evidence or permissions to the responsible owner. Regression checks  "+", ".join(m["scenarios"])+".")
        prompt=f"Exact approved root <root>, story <key> and execution <id>. Inspect {title}, latest verified checkpoint, 09 and 11, {expand_numbers(m['inputs'])}. Check {m['verify']}. Report the actual blocker or recovered effect and its evidence. Use .github/prompts/resume-sdlc.prompt.md only after verified writer, scope and lineage. Do not dispatch, edit or repeat uncertain work. Identify the specific approval or independent observation needed."
        key=f"correctPhase{p[1:]}"
        literal(doc,prompt,key,18000+len(blocks))
        blocks[key]=prompt
    return blocks


def scenario_blocks(doc):
    blocks={}
    for i,(p,s,diagnose,recover,avoid,approve) in enumerate(CASE_ROWS,1):
        doc.add_heading(f"F{i:02d}  {s}",2)
        content(doc,f"Synthetic case, phase {p}.\nInspect and detect  {diagnose}\nSafe recovery  {recover}\nDo not repeat  {avoid}\nApproval and expected disposition  {approve}\nVerification  Recheck the exact observed prerequisite and applicable checkpoint and 09 generation. Record proof or continue to block, with current scope and actor.")
        key=f"correctCase{i:02d}"
        prompt=f"In the verified root <root> for exact story <key> and execution <id>, investigate {s.lower()}. Inspect {diagnose} Stop before effects. {recover} Preserve prior authoritative evidence and do not repeat this operation while the outcome is uncertain. Report current scope, approval, proof and verified next permitted action."
        literal(doc,prompt,key,18200+i)
        blocks[key]=prompt
    return blocks


def enhance_blocks(doc):
    blocks={}
    for i,(title,ph,paths,before,after,check) in enumerate(ENH_ROWS,1):
        doc.add_heading(f"E{i:02d}  {title}",2)
        architecture="New service or pipeline is a proposed design with separate authorization." if i>=42 else "Keep the existing declarative model and scoped host execution until a reviewed change authorises a different mechanism."
        state=("Review schema and immutable historic generations, matching intent/result and projected fields." if any(x in paths for x in ("checkpoint","memory","resume","state.md","controller.md")) else
               "No direct schema change assumed. Keep existing operation IDs, exit status and current evidence references.")
        eval_obs=("Review rubric and linked score/terminal semantics plus evidence mode and counters." if any(x in paths for x in ("evaluation","completion","observability")) else
                  "Keep current evidence, release gates and score semantics. Update evaluation or metrics only if proven affected.")
        new="Identify exact proposed new paths from the design; do not create them during documentation." if title.startswith(("Add","Support","Introduce","Integrate")) else "No new file assumed for this modification; validate linked consumers."
        content(doc,f"Requirement  {title} for the approved application or programme need.\nExisting behavior  {before}\nProposal  {after}\nInspect and likely coordinate  {paths}\nNew files  {new}\nRelevant blocks  Inspect the named contracts for applicability, permitted tool actions, scope/approval, outputs and disposition. Applicable phases: {ph}.\nArchitecture  {architecture}\nState and recovery  {state}\nSecurity and governance  Independently verify only the named authority and actual permissions. Preserve existing user work and data classification.\nEvaluation and observability  {eval_obs}\nDocumentation and compatibility  Annotate exact source and consumer changes, maintain historical behavior or document planned versioned evolution. Update volume 07 source reference and applicable phase and operational checklists in the approved release.\nAcceptance and regression  {check}")
        prompt=f"Plan {title.lower()} in exact approved root <root>. Inspect only these current contracts: {paths}. Preserve {before.lower()} Propose {after.lower()} Show scoped change, any proposed new paths, phases {ph}, approval, evidence and backward compatibility. Verification must include: {check} Return design and regression plan only. Do not edit files, run builds or invoke integrations until separately authorised."
        key=f"enhanceE{i:02d}"
        literal(doc,prompt,key,19000+i)
        blocks[key]=prompt
    return blocks


def source_refs(doc):
    refs=sorted({s for m in PHASE.values() for s in (m["logic"][0],m["extra"],f".github/agents/{m['owner']}.agent.md",
                                                  f"harness/templates/{m['template']}.md")
                 if (ROOT/s).is_file()}|{
                     "AGENTS.md","harness/workflows/controller.md","harness/workflows/state.md",
                     "harness/observability/evidence.md","harness/observability/autonomy.md",
                     "harness/evaluations/rubric.md","harness/context/selection.md","harness/memory/model.md",
                     "harness/memory/checkpoints.md","harness/memory/controller-state.md",
                     "tests/static-validation.md","tests/scenarios.md","tests/autonomy-scenarios.md",
                     "tests/governance-profile-scenarios.md","tests/governance-profile-validation.md","tests/runtime-checklist.md"})
    for ref in refs:
        content(doc,ref)


def main():
    pre=read_json(D07/"preflight.json")
    assert pre["approved_fingerprint"]==EXPECTED and pre["canonical_count"]==112
    assert app_state()==pre["application_scopes_before"]
    canonical_names,prior_hashes=inventory()
    correct_d03()
    source=(D07/"operations.md").read_text(encoding="utf-8")
    sections=re.findall(r"(?ms)^## (\d{2}) (.+?)\n(.*?)(?=^## \d{2} |\Z)",source)
    assert [int(n) for n,t,b in sections]==list(range(1,74))
    specs=read_json(D07/"diagrams.json")
    figs=pictures(D07,specs)
    data=tables(PHASE)
    collect=word.Document()
    doc=document("Evaluation, Guardrails, Observability, Troubleshooting and Maintenance","D07",[t for n,t,b in sections],"Operating procedures, assurance evidence and future change plans")
    for r in doc.sections[0].header.paragraphs[0].runs:
        if "RECONSTRUCTION PLAYBOOK" in r.text:r.text=r.text.replace("RECONSTRUCTION PLAYBOOK","OPERATIONS AND ASSURANCE")
    used={}
    for n,title,body in sections:
        chapter(doc,int(n),title)
        if n=="18":
            pass
        for line in body.splitlines():
            if not line.strip():continue
            if line.startswith("@figure "):
                word.add_figure(doc,line[8:],figs,specs)
            elif line.startswith("@table "):
                key=line[7:]
                emit_table(doc,key,data[key])
            elif line.startswith("@excerpt "):
                p,loc,length,why=line[9:].split("|",3)
                word.excerpt(doc,p,loc,int(length),why)
            elif line.startswith("@block "):
                k=line[7:]
                literal(doc,BLOCKS[k],k.replace("-",""),20000+len(used))
                used[k.replace("-","")]=BLOCKS[k]
            elif line=="@phases":
                used.update(prompts_for_operations(doc))
            elif line=="@scenarios":
                used.update(scenario_blocks(doc))
            elif line=="@enhancements":
                used.update(enhance_blocks(doc))
            elif line=="@walkthroughs":
                for idx,(i,title,path,start,count,proposal) in enumerate(WALKS,1):
                    doc.add_heading(f"Walkthrough {idx}  {title}",2)
                    word.excerpt(doc,path,start,count,proposal)
                    b=doc.add_paragraph("Copyable scoped enhancement proposal ")
                    word.reference(b,f"enhanceE{i:02d}",f"E{i:02d}")
                    content(doc,"Regression and acceptance  "+ENH_ROWS[i-1][5])
            elif line=="@refs":
                source_refs(doc)
            else:
                content(doc,line)
        if n=="18":
            emit_table(doc,"phase-to-evaluation",data["phase-evaluation"])
    assert len(CASE_ROWS)==32 and len(ENH_ROWS)==45 and len(WALKS)==7 and len(word.FIGURES)==len(specs)==28
    file=D07/(OPERATIONS+".docx")
    doc.save(file)
    opened=inspect_doc(file,73,28)
    for k,v in used.items():
        assert anchored_text(opened,k)=={k:v}
    cps=[p.text for p in opened.paragraphs if p.style.name=="Source Code"]
    assert all(txt in cps and "\n".join(utf(ROOT/src).splitlines()[a-1:b])==txt for src,a,b,txt in word.EXCERPTS)
    outcome={"stage":"D07","acceptance":"PASS (visual validation pending)","sha256":digest(file.read_bytes()),"chapters":73,
             "figures":28,"tables":len(opened.tables),"source_excerpts":len(word.EXCERPTS),"troubleshooting_phases":18,
             "failure_scenarios":32,"corrective_prompts":50,"maintenance_scenarios":45,"enhancement_prompts":45,
             "enhancement_walkthroughs":7,"baseline_sha256":EXPECTED}
    write_json(D07/"acceptance.json",outcome)
    rows,proof=suite(("02","03","04","05","06","07","08","09"))
    assert proof==pre["source_and_prompt_proof"]
    assert inventory()==(canonical_names,prior_hashes) and app_state()==pre["application_scopes_before"]
    gate={"gate":"PASS","approved_fingerprint":EXPECTED,"completed_documents":8,"inventory":rows,"source_prompt_proof":proof,
          "application_scopes_unchanged":True,"visual":"Pending approved renderer",
          "security":"OOXML, metadata, relationships and visible content reviewed locally",
          "coverage":"18 phases; 32 scenarios; 45 maintenance proposals; 7 walkthroughs; no implementation performed"}
    write_json(D07/"D07-gate.json",gate)
    print(json.dumps(outcome,indent=2))


if __name__=="__main__":
    main()

