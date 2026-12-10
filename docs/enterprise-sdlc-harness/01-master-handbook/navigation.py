"""Generate portable, exact volume/chapter indexes from verified source and draft inventories."""

import re
from pathlib import Path

from assurance import DOCS,D04,D05,D07,D03,D06B,ROOT,VOLUMES,read_json
from document_tools import utf, word
from prompt_catalog import prompt_records

HERE=Path(__file__).resolve().parent
BOOKS={
"01":("Entry point and release navigation","All audiences","None","Ch. 02, 26, 41–45; then role path"),
"02":("Existing architecture and deployed boundaries","Architects and technical leads","01 overview","Ch. 08–12, 15–39, 45–47"),
"03":("Compare operating models and adoption","Architecture and management","01 summary; optional 02","Ch. 07–11, 28–32, 35"),
"04":("Exact phase specification and evidence gates","Technical leads and developers","02 architecture overview","Ch. 05–11, 12–29, 30–41"),
"05":("Install, configure, verify and roll back","Platform and deployment owners","Trusted source and target","Ch. 05–16, 25–41, 42–48"),
"06":("Beginner tutorial and copied developer prompts","Java developers and new team members","Approved workstation and repo","Ch. 06–18, 19–36, 37–49"),
"07":("Complete selectable source, phase walkthroughs and checksums","Maintainers and reconstructors","Approved transfer and D01 baseline","Source index and listing IDs; phase and enhancement chapters"),
"08":("Approved staged independent reconstruction and verification","Agent developers and maintainers","Approved workspace/assistant and D04 reference","Ch. 05–08, 09–15, 17; RM00"),
"09":("Evaluate, govern, observe, troubleshoot and maintain","Support, security and technical leads","02/04 baseline plus current run evidence","Ch. 08–31, 32–52, 53–72"),
}
MANUAL_HEADINGS=[19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36]
PHASES=read_json(D03/"phase-map.json")
ART={word.clean(r[0])[:2]:word.clean(r[0]) for r in word.table_rows(utf(ROOT/"harness/templates/README.md"))[1:]}
RUNTIME_GUIDE={"execute-sdlc":"17–18, 42–44","resume-sdlc":"39, 43","refresh-requirements":"40",
               "analyse-requirements":"41","generate-design":"41","generate-junit":"41","evaluate-execution":"35, 41"}
ART_PHASE=["P02","P03","P04","P05","P05","P06","P07","P02–P16","All phases","P08 and any approvals",
           "All phases","P12","P14","P15","P10 and reporting","P17","P18 or halted report"]


def clean(text):
    return word.clean(text)


def artifacts(text):
    return re.sub(r"\b(\d{2})\b",lambda m:ART.get(m[1],m[1]),text)


def tab(name,head,rows,nav=False,widths=None):
    assert all(len(r)==len(head) for r in rows),name
    return {"title":name,"rows":[head]+rows,"nav":nav,"widths":widths}


def split(head,body):
    rows=[l.split("|") for l in body.strip().splitlines()]
    assert all(len(r)==len(head) for r in rows)
    return rows


def tables(gate):
    scope={x["path"]:x for x in read_json(D04/"source-manifest.json")}
    stages,owner=prompt_records(scope)
    pmap={r[0].split()[0]:r for r in word.table_rows(utf(ROOT/"harness/workflows/sdlc.md"))[1:]}
    prior={r["id"]:r for r in gate["inventory"]}
    d04_headings=prior["07"]["headings"]
    d04_exact={t.split()[1]:int(t.split()[0]) for t in d04_headings if re.match(r"^\d+\s+(?:SRC-|COMP-)",t)}
    phase07={p:next(int(h.split()[0]) for h in d04_headings if re.match(r"^\d+\s+"+p+r"\s",h)) for p in PHASES}
    assert len(d04_exact)==119
    failures=(D07/"failures.tsv").read_text(encoding="utf-8").splitlines()[1:]
    enhancements=(D07/"enhancements.tsv").read_text(encoding="utf-8").splitlines()[1:]
    findings=[l.split("\t") for l in (HERE/"findings.tsv").read_text(encoding="utf-8").splitlines()]
    validate=[l.split("\t") for l in (D07/"validation-scenario-index.tsv").read_text(encoding="utf-8").splitlines()]
    stats={}
    for n,(folder,file,_,_,_) in VOLUMES.items():
        p=prior.get(n,{})
        stat=f"{p['chapters']} chapters, {p['diagrams']} diagrams, {p['tables']} tables" if p else "<MASTER_COUNTS>"
        purpose,audience,inputs,reading=BOOKS[n]
        stats[n]=[n,file+".docx",purpose+"; "+audience,inputs+"; "+reading,
                  stat+"; page count pending; structural verified, formal visual pending",folder]
    phase_rows=[]
    for i,(p,m) in enumerate(PHASES.items()):
        r=pmap[p]
        symptom=next((line.split("\t")[1] for line in failures if line.startswith(p+"\t")),"Verified entry, evidence or scope missing")
        phase_rows.append([clean(r[0]),clean(r[2]),m["owner"]+"; "+", ".join(m["skills"]),artifacts(m["inputs"])+" → "+artifacts(m["outputs"]),
            m["auth"]+". "+clean(r[3]),symptom+f". 04 ch. {12+i}; 06 ch. {MANUAL_HEADINGS[i]}; 07 ch. {phase07[p]}; 09 ch. 42"])
    agent_rows=[]
    for p,r in scope.items():
        if not p.endswith(".agent.md"):continue
        name=re.search(r"^name:\s*(.+)$",utf(ROOT/p),re.M)[1]
        phases=[q for q,m in PHASES.items() if p.endswith("/"+m["owner"]+".agent.md")]
        agent_rows.append([name,p,", ".join(phases) or "Orchestrator lifecycle",f"02 ch. 15–16; 07 ch. {d04_exact[r['id']]} ({r['id']})"])
    skill_rows=[]
    for p,r in scope.items():
        if not p.endswith("/SKILL.md"):continue
        k=Path(p).parent.name
        phases=[q for q,m in PHASES.items() if k in m["skills"]]
        skill_rows.append([k,p,", ".join(phases) or "Lifecycle and recovery",f"02 ch. 17; 07 ch. {d04_exact[r['id']]} ({r['id']})"])
    group_to_chapter={"foundation":7,"phases":8,"shared":9,"integration":10,"governance":11,
                      "evaluation":12,"recovery":13,"validation":14,"deployment":15}
    reconstruction=[["RM00","Master controlled reconstruction","08 ch. 5","Individual prompt dependencies apply"]]
    reconstruction+=[[s["id"],s["title"],f"08 ch. {group_to_chapter[s['group']]}",", ".join(s["deps"]) or "None"] for s in stages]
    runtime=[]
    for p,r in scope.items():
        if not p.endswith(".prompt.md"):continue
        key=Path(p).name.removesuffix(".prompt.md")
        runtime.append([key,p,f"02 ch. 18; 06 ch. {RUNTIME_GUIDE[key]}; 07 ch. {d04_exact[r['id']]}"])
    assert len(runtime)==7 and len(reconstruction)==62 and len(skill_rows)==22 and len(agent_rows)==10
    return {
      "catalogue":tab("Complete nine-volume document catalogue",["Vol.","Exact filename","Purpose and audience","Prerequisites and reading order","Verified counts and validation","Source directory"],list(stats.values()),False),
      "audiences":tab("Audience-specific reading paths",["Audience","Follow these volumes and actual chapters"],split([0,1],"""Enterprise architect|01 ch. 08, 18, 40–41 → 02 ch. 08–12, 39–45 → 03 ch. 29–32 → 09 ch. 69–70
Solution architect|02 ch. 08–17 → 04 ch. 05–10 and 12–29 → 07 phase chapters → 05 ch. 12–17
AI agent developer|02 ch. 14–28 → 07 source index → 08 ch. 05–14 → 09 ch. 60–72
Java developer|05 ch. 05–12 → 06 ch. 06–46 → 04 applicable phase → 09 ch. 42–52
Technical lead|01 ch. 13, 26 and 41 → 02 ch. 20–22 → 05 ch. 39–48 → 04 ch. 12–29 → 09 ch. 08–19, 59–72
Security architect|02 ch. 33–40 → 05 ch. 27, 31–37 → 09 ch. 20–31, 54 and 58
Platform administrator|05 ch. 05–16 and 25–48 → 09 ch. 32–39 and 53–59 → 01 ch. 39–44
Management|01 ch. 02, 05, 39–41 → 03 ch. 27–32 → 09 ch. 69–70
New team member|01 ch. 06, 13 and 23 → 02 ch. 08 → 06 ch. 06–18, 49 → 09 ch. 42
Independent reconstruction developer|05 ch. 13–17 → 07 complete source index → 08 ch. 05–16, RM00 → 09 ch. 56–59"""),False),
      "business":tab("Business requirement to document",["Requirement","Volume and chapter"],split([0,1],"""Understand architecture and ownership|02 ch. 08–17; 03 ch. 07–11
Express exact delivery behavior and gates|04 ch. 05–10 and 12–29
Reconstruct and verify distribution|07 source listings; 08 ch. 05–15; 05 ch. 13–17
Train and assist Java developers|06 ch. 06–46 and 49
Operate and evaluate safely|09 ch. 08–52
Maintain and qualify future versions|09 ch. 56–72; 01 ch. 39–45"""),True),
      "components":tab("Architecture component to document",["Component","Canonical path","Reading locator"],split([0,1,2],"""Orchestrator and handoffs|.github/agents/sdlc-orchestrator.agent.md; harness/workflows/handoffs.md|02 ch. 14–21; 07 complete source and phase index
Controller and phase state|harness/workflows/controller.md; harness/workflows/state.md|02 ch. 20–22, 25–26; 04 ch. 05–10
Context, state and checkpoint|harness/context/selection.md; harness/memory/model.md; harness/memory/checkpoints.md|02 ch. 23–27; 09 ch. 37–38
Jira source and Git boundary|harness/workflows/jira-retrieval.md; harness/tools/workspace-boundary.md|02 ch. 29–32; 05 ch. 25–29
Policy and authorization|harness/policies/governance-profiles.md; harness/policies/upfront-authorization.md|02 ch. 33–39; 09 ch. 20–31
Score, event and completion|harness/evaluations/rubric.md; harness/observability/evidence.md; harness/workflows/completion.md|02 ch. 36–42; 09 ch. 08–19 and 32–40"""),True),
      "source":tab("File-to-implementation and reconstruction navigation",["Exact relative path","Volume 07 chapter/listing","Volume 08 prompt"],[[p,f"07 ch. {d04_exact[r['id']]} · {r['id']}",owner[p]] for p,r in scope.items()],True,[.64,.23,.13]),
      "phases":tab("Complete P01–P18 operations quick reference",["Phase","Purpose","Owner and skills","Inputs to outputs","Approval and exit","Failure and navigation"],phase_rows,True,[.13,.16,.17,.17,.19,.18]),
      "agents":tab("Agent profile navigation",["Agent","Exact path","Applicable phases","Source/orientation"],agent_rows,True),
      "skills":tab("Skill navigation",["Skill","Exact path","Applicable phases","Source/orientation"],skill_rows,True),
      "runtime-prompts":tab("Canonical execution prompt navigation",["Prompt","Exact file","Reading locator"],runtime,True),
      "reconstruction-prompts":tab("All reconstruction prompts",["ID","Prompt","Volume/chapter","Earlier dependencies"],reconstruction,True),
      "artifacts":tab("Artifact navigation",["Exact filename","Producer","Reading locator"],[[name,prod,"06 ch. 37; 02 ch. 38; 07 artifact-to-template; 09 ch. 34"] for name,prod in zip(ART.values(),ART_PHASE,strict=True)],True),
      "failures":tab("Troubleshooting scenario navigation",["Case","Phase and symptom","Reading locator"],[[f"F{i:02d}",l.split("\t")[0]+": "+l.split("\t")[1],"09 ch. 52 and ch. 42; 06 ch. 45"] for i,l in enumerate(failures,1)],True),
      "maintenance-quick":tab("Maintenance quick reference",["Change","First canonical paths to inspect","Detailed references"],[[enhancements[i-1].split("\t")[0],enhancements[i-1].split("\t")[2],f"07 exact source and enhancement chapters; 09 ch. 72 E{i:02d}"] for i in (4,6,8,1,3,13,14,18,19,26,27,31,32,34,24,25,35,38,39,40)]),
      "enhancements":tab("Enhancement scenario navigation",["Case","Capability and exact sources","Reading locator"],[[f"E{i:02d}",r.split("\t")[0]+". "+r.split("\t")[2],"09 ch. 72; 07 future enhancement and exact source chapters"] for i,r in enumerate(enhancements,1)],True),
      "validation":tab("Canonical validation scenario navigation",validate[0],validate[1:],True),
      "governance":tab("Governance rule navigation",["Rule","Canonical source and guide"],split([0,1],"""Trusted exact scope and approval|harness/policies/upfront-authorization.md; 02 ch. 33–34; 09 ch. 27
ENTERPRISE_STRICT and PERSONAL_SANDBOX|harness/policies/governance-profiles.md; 05 ch. 31; 09 ch. 28
Jira read-only and exact source|harness/workflows/jira-retrieval.md; 05 ch. 25–27; 09 ch. 25
Git/repository boundaries|harness/tools/workspace-boundary.md; 05 ch. 28 and 36; 09 ch. 24, 26
Retention and protected evidence|harness/memory/model.md; 05 ch. 33; 09 ch. 31–34"""),True),
      "evaluation":tab("Evaluation criteria navigation",["Criterion","Weight","Reading locator"],[[clean(r[0]),r[1],"09 ch. 09 and 12–17; 06 ch. 35; 07 canonical rubric listing"]
          for r in word.table_rows(utf(ROOT/"harness/evaluations/rubric.md"))[1:-1]],True),
      "guardrails":tab("Guardrail navigation",["Control","Reading locator"],split([0,1],"""Input and untrusted content|09 ch. 21 and 30; 02 ch. 39
Tool dispatch and authorization|09 ch. 22 and 27–28; 05 ch. 24 and 31–32
Workspace, Jira and Git|09 ch. 24–26; 05 ch. 25–29
Output, evaluation and completion|09 ch. 11 and 23; 04 ch. 38–40
State, context and pending effect|09 ch. 37–39 and 48–52; 04 ch. 35–37"""),True),
      "risks":tab("Outstanding findings and release impact register",findings[0],findings[1:],False),
      "readiness":tab("Evidence-based readiness",["Area","Status","Required evidence or gap"],split([0,1,2],"""Documentation|Structurally and source-verified; visual pending|Nine Word files, approved fidelity and release records. Complete native page proof.
Deployment|Pending|Actual approved target, identities, version and installed capabilities.
Security|Partially verified documentation; technical controls pending|Independent IAM, workspace, host/Git authority and permission proof.
Operational|Local contracts verified; proposed support model|Target ownership, runtime monitoring and incident exercise.
Runtime|Pending|Current authenticated Jira-to-P18 and separately authorised recovery evidence.
Reconstruction|Reference evidence verified; execution pending|Separately authorised install/reconstruction and behavioral qualification.""")),
      "checklist":tab("Consolidated documentation acceptance checklist",["Area","Verified result","Open condition"],split([0,1,2],"""Architecture and functional specification|Model boundaries and phase contracts mapped across 02–04|Current client enforcement not proven.
Source and reconstruction|119 exact selectable listings; 62 prompts and ownership verified|Independent reconstruction not performed.
Deployment and developer enablement|Three routes, 18 phases, 17 artifacts and 23 prompt examples verified|Actual client/identity, live and capture checks pending.
Operations|Rubric, guardrails, metrics, 18 phase procedures and maintenance guidance verified as documentation|No added service or production implementation.
Publication|Nine local .docx files, verification records and checksums|Formal visual verification pending, no external release.""")),
      "evidence":tab("Validation evidence by stage",["Stage","What was verified","Remaining limit"],split([0,1,2],"""D01|Approved 112-file inventory, source drift and gaps identified|No package Git metadata.
D02/D02B|Architecture and balanced comparative coverage; user manually reviewed original D02|Formal layout and target technical enforcement pending.
D03|18 phases, source excerpts and user manual review of earlier revision|D07 prose clarification recorded; later page proof pending.
D04|119 exact normalized and restored raw hashes|No independent installation demonstrated.
D05|62 exact prompts and creation ownership|No clean-room or live qualification.
D06A/D06B|Deployment procedures and synthetic user walkthrough|Client, authorization, live behavior and screenshots pending.
D07|Operations guide, review of eight Word packages, fidelity and scope|Formal visual and target runtime pending.
D08|Master navigation and local release checksums|Conditional documentation release."""))
    }

