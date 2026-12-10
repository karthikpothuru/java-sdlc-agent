"""Per-file source commentary and component/phase views built from the canonical text."""

from pathlib import Path
import json
import re

from document_tools import D03,EXPECTED,ROOT,content,literal,utf,word
from source_inventory import prose_lines

PHASES=json.loads((D03/"phase-map.json").read_text(encoding="utf-8"))
WORKFLOW=word.table_rows(utf(ROOT/"harness/workflows/sdlc.md"))[1:]
TITLES={r[0].split()[0]:r[0] for r in WORKFLOW}
ARTIFACTS=word.table_rows(utf(ROOT/"harness/templates/README.md"))


def phase_sources(p):
    m=PHASES[p]
    return list(dict.fromkeys([
        ".github/agents/sdlc-orchestrator.agent.md",f".github/agents/{m['owner']}.agent.md",
        *[f".github/skills/{x}/SKILL.md" for x in m["skills"]],
        "harness/workflows/sdlc.md","harness/workflows/state.md","harness/workflows/handoffs.md",
        "harness/context/selection.md","harness/memory/checkpoints.md",m["logic"][0],m["extra"],
        "harness/policies/governance.md","harness/guardrails/checklist.md",
        f"harness/templates/{m['template']}.md","harness/evaluations/rubric.md",
    ]))


def kind(p):
    if p==".gitignore":return "Git ignore rules"
    if p=="AGENTS.md" or "instructions" in p:return "Repository or scoped instruction"
    if p.startswith(".github/agents/"):return "Copilot agent profile"
    if p.startswith(".github/skills/"):return "Agent skill"
    if p.startswith(".github/prompts/"):return "Invocation prompt"
    if p.startswith("harness/templates/"):return "Artifact template"
    if p.startswith("harness/"):return "Harness "+p.split("/")[1]+" contract"
    if p.startswith("configuration/"):return "Operator configuration contract"
    if p.startswith("tests/"):return "Validation or evidence fixture"
    if p.startswith("examples/"):return "Synthetic example"
    return "Companion or package guide"


def applicability(p):
    shared=("harness/workflows/state.md","harness/workflows/controller.md","harness/workflows/sdlc.md","harness/workflows/handoffs.md",
            ".github/agents/sdlc-orchestrator.agent.md","harness/context/selection.md","harness/memory/model.md",
            "harness/memory/checkpoints.md","harness/memory/controller-state.md","harness/policies/governance.md",
            "harness/tools/workspace-boundary.md","harness/guardrails/checklist.md",".github/copilot-instructions.md",
            "harness/templates/checkpoint.md","harness/templates/execution-state.md","harness/templates/execution-log.md")
    if p in shared or any(s in p for s in ["memory-management/SKILL.md","context-assembly/SKILL.md","checkpoint-management/SKILL.md"]):
        return "P01â€“P18"
    phases=[phase for phase in PHASES if p in phase_sources(phase)]
    if phases:return ", ".join(phases)
    if p.startswith("configuration/") or p==".gitignore":return "P01 and relevant operation/storage gates"
    if "jira" in p or "requirement" in p or "refresh" in p:return "P02 and dependent requirements traceability"
    if any(x in p for x in ("resume","recovery","context","session","activity","decision")):return "Cross-phase lifecycle and recovery"
    if p.startswith("tests/"):return "Applicability defined by the validation scenario or runtime check"
    return "Supporting package, invocation or cross-phase guidance"


def section(text,title):
    return text.partition("\n## "+title+"\n")[2].partition("\n## ")[0].strip()


def owner(p):
    if p.endswith(".agent.md"):
        return Path(p).stem.removesuffix(".agent").replace("-"," ").title()
    if p.endswith("/SKILL.md"):
        owners=[m["owner"] for m in PHASES.values() if p.split("/")[-2] in m["skills"]]
        return ", ".join(dict.fromkeys(owners)) or "SDLC Orchestrator"
    if p.startswith("harness/templates/"):return "SDLC Orchestrator with the applicable phase evidence producer"
    if p.startswith("tests/"):return "Maintainer and authorised qualification operator"
    return "Package maintainer; orchestrator or operator applies the contract"


def blocks(text):
    lines=text.splitlines()
    starts=[(n,m[1]) for n,l in prose_lines(text) if (m:=re.match(r"^#{1,6}\s+(.+)",l))]
    if not starts or starts[0][0]!=1:
        starts.insert(0,(1,"YAML front matter" if lines and lines[0]=="---" else "File-level declaration"))
    for i,(n,t) in enumerate(starts):
        e=starts[i+1][0]-1 if i+1<len(starts) else len(lines)
        yield n,e,t,"\n".join(lines[n-1:e])


def explain(title,text,kind_name):
    if title=="YAML front matter":
        fields={"name":"sets the role or skill identifier and must match the skill folder where applicable",
                "description":"describes conditions for client or model selection",
                "applyTo":"specifies the client-dependent path glob for scoped instructions"}
        return ". ".join(f"{key} {fields.get(key,'supplies client-native metadata')}" for key in re.findall(r"^([A-Za-z][\w-]*):",text,re.M))+". Preserve structure and indentation."
    rules={
      "identity":"Bind this record to its story, execution, phase, role, evidence mode and time. An identifier supplies correlation, not authority.",
      "record":"Populate the record from the actual approved inputs and report observations, uncertainty and linked evidence.",
      "disposition":"Identify the evidenced outcome and the next permitted action. An unresolved decision arrests dependent work.",
      "required inputs":"Use this bounded input set and independently verify the current prerequisite and scope before application.",
      "preconditions":"Check these conditions before the role or tool dispatch. A missing condition blocks the affected operation.",
      "input contract":"These identifiers and scoped records bind the handoff to a specific phase and revision.",
      "output contract":"Return these artifact-ready results to the orchestrator. A role response alone does not advance state.",
      "required tools":"Verify each capability actually exists and remains within approved runtime permissions.",
      "required skills":"Load the applicable named skill by native discovery or explicit reference.",
      "permitted tools":"Take the intersection of the declared role scope, current trusted authority and actual host permissions.",
      "restrictions":"Keep scope bounded even if a host tool technically allows more.",
      "failure handling":"Preserve observed evidence and classify the blocker or safe recovery action instead of guessing.",
      "execution instructions":"Apply this sequence after checking prerequisites. Verify observations and retain evidence before subsequent operations.",
      "completion conditions":"Use these skill-level predicates alongside workflow and checkpoint exit conditions.",
      "completion and handoff":"Return the role disposition, evidence and unresolved decision for orchestrator review.",
      "verification criteria":"Do not accept the output until the named facts are independently supported.",
    }
    cues=[
        ("checkpoint","Bind decisions to the verified generation and required read-back."),
        ("approval","Independently verify current authority rather than trusting a stored claim."),
        ("invalidate","Keep superseded history distinct from active prerequisite evidence."),
        ("retry","Retry only after resolving the earlier effect and checking the current budget."),
        ("observed","Tie observation to an actual invocation or input revision."),
        ("scope","Validate bounded path, target and operation."),
        ("jira","Verify source, site, identity and permitted operation."),
        ("taxonom","Use the declared field or scenario values consistently."),
    ]
    f=[value for key,value in cues if key in text.lower()]
    m=re.search(r"^\|([^|\n]+(?:\|[^|\n]+)+)\|\s*$",text,re.M)
    columns="The row schema uses "+", ".join(word.clean(x) for x in m[1].split("|"))+". " if m else ""
    if kind_name=="Git ignore rules":
        return "Git interprets these path patterns to ignore local artifacts and overrides, while the exception retains the artifact README. Verify check-ignore and tracked status independently."
    paragraph=rules.get(title.lower(),"Apply this block to "+title.lower().strip(".")+" in the scope of the surrounding file.")
    return columns+paragraph+(" "+" ".join(f[:2]) if f else "")


def per_file(doc,c):
    p,text,layer=c["path"],c["text"],c["kind"]
    doc.add_heading("A. File identification",2)
    content(doc,f"Exact path  {p}\nFilename  {Path(p).name}\nType and category  {layer}; {c['scope']}\nApplicability  {c['phases']}\nOwner  {owner(p)}\nApproved baseline  {EXPECTED}\nRaw SHA-256  {c['raw']}\nNormalized SHA-256  {c['normalized']}\nEncoding  UTF-8, {c['eol']}, BOM {c['bom']}.")
    if c["eol"]=="MIXED":
        content(doc,"Line-ending order (L=LF, R=CRLF, C=CR): "+c["eol_map"])
    doc.add_heading("B. Purpose and architecture",2)
    h=next((m[1] for line in text.splitlines() if (m:=re.match(r"^# (.+)",line))),"Git ignore rules")
    purpose=section(text,"Purpose") or section(text,"Role and responsibilities") or h
    content(doc,word.clean(purpose))
    context="Load by native client convention or explicit approved reference." if p.startswith(".github/") else "Load when the workflow, related record or operator procedure references this file."
    content(doc,f"Consumers  {', '.join(c['uses']) or 'Native discovery, approved operator use or owning workflow; no direct listed inbound link.'}\nReferences  {', '.join(c['deps']) or 'No direct repository-relative Markdown dependency.'}")
    content(doc,context+" The file supplies a declared contract or record structure. The model, host and configured permissions determine actual behavior.")
    doc.add_heading("C. Complete source listing",2)
    content(doc,f"{c['id']}   {p}\nSelect the shaded source paragraph only.")
    literal(doc,text,c["anchor"],10000+c["number"])
    doc.add_heading("D. Implementation blocks",2)
    for n,end,title,body in blocks(text):
        content(doc,f"Lines {n}â€“{end}   {title}\n{explain(title,body,layer)}")
    doc.add_heading("E. Operational behavior",2)
    inp=section(text,"Required inputs") or section(text,"Input contract")
    out=section(text,"Expected outputs") or section(text,"Output contract")
    tool=section(text,"Required tools") or section(text,"Permitted tools")
    trouble=section(text,"Failure handling") or section(text,"Restrictions")
    sample="Apply the named file in its matching phase or review context and verify the expected result before reopening or continuing."
    if layer=="Artifact template":
        target=next((word.clean(r[0]) for r in ARTIFACTS[1:] if word.clean(r[1])==Path(p).stem),"supplemental record or catalog")
        out=f"Protected run record for {target}. Populated records cite the run and current evidence."
        inp="Applicable run identity, current scope and approved observations or planned facts."
        tool="Native scoped local reads and orchestrator-owned record writes."
        sample="Populate one synthetic record and verify field names, evidence mode, scope, and links."
    if layer=="Validation or evidence fixture":
        sample="Walk the named fixture as a simulated decision; do not label it an observed native run."
    content(doc,"Inputs  "+(word.clean(inp) if inp else "Current authorised scope and the data named by the instruction or procedure.")+
        "\nOutputs  "+(word.clean(out) if out else "The documented local guidance, evidence or behavior; no standalone service result.")+
        "\nTools  "+(word.clean(tool) if tool else "Use only approved host capabilities where an action is actually required.")+
        "\nContext and state  Verify applicable selected revision, approvals and phase prerequisites before use.\nExample  "+sample+
        "\nFailure and recovery  "+(word.clean(trouble) if trouble else "Preserve observed facts and resolve the exact unmet gate through the controller or recovery contract.")+
        "\nVerification and security  Keep the work within approved scope; check linked source, metadata, current evidence and applicable phase outcomes.")
    doc.add_heading("F. Maintenance and enhancement",2)
    dependent=c["uses"][0] if c["uses"] else "the owning phase or configuration contract"
    content(doc,f"Review {dependent} before extending this file's language, field set or behavior. Wording-only edits still need path and reference checks. Changes to metadata, authority, schema, tool restrictions or transition semantics need coordinated architectural review and regression against affected phase, denied-permission and recovery cases. Preserve historic evidence shape and documented readers. A compatible improvement is a separately verified check of the named fields or outputs.")

    
def phase_walk(doc,p,records):
    m=PHASES[p]
    row=next(r for r in WORKFLOW if r[0].startswith(p+" "))
    content(doc,"Enter from the execute prompt for a new run at P01, or from an eligible verified phase transition or exact-run resume. Hold progression on unresolved effects, authority or scope.")
    word.table(doc,[["Contract","Implementation and evidence"],["Entry",word.clean(row[1])],["Action",word.clean(row[2])],["Exit",word.clean(row[3])],
         ["Phase owner / skills",m["owner"]+"; "+", ".join(m["skills"])],
         ["Tools / authorization",m["tools"]+". "+m["auth"]],["Context and checkpoint lifecycle",m["check"]],
         ["Artifacts / evaluation",m["outputs"]+". "+m["verify"]],["Regression",", ".join(m["scenarios"])]],
         f"{p} implementation interaction",[.22,.78])
    doc.add_heading("Component interaction and safe change",2)
    content(doc,"The orchestrator verifies the phase gate, selects relevant context and loads the role and skill contracts. It persists intent and observed outcome for monitored dispatches, verifies the exit and reconciles dependent status. Update the phase row, applicable skill, template and validation cases together when changing a predicate. Approval and security conditions still require independent evidence. For changed input evidence trace invalidation, resume and completion before release.")
    index=doc.add_paragraph()
    index.add_run("Complete listings  ")
    for f in phase_sources(p):
        if f in records:
            word.reference(index,records[f]["anchor"],records[f]["id"])
            index.add_run("  ")
    word.excerpt(doc,"harness/workflows/sdlc.md",f"| {p} ",1,"This row is the canonical dependency, action and exit evidence for the phase.")
    figs=json.loads((D03/"phase-diagrams.json").read_text(encoding="utf-8"))
    word.add_figure(doc,p,{p:D03/"figures"/f"{p}.png"},figs)

