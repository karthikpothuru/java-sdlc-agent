"""Compile D03 phase specification into locally verified Word and editable figure outputs."""

import importlib.util
import json
import posixpath
import re
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from textwrap import wrap
from zipfile import ZipFile

from docx import Document
from docx.oxml.ns import qn
from lxml import etree

OUT = Path(__file__).resolve().parent
SHARED = OUT.parent / "02-architecture"
sys.path.insert(0, str(SHARED))
shared_spec = importlib.util.spec_from_file_location("d02_word_helpers", SHARED / "build.py")
word = importlib.util.module_from_spec(shared_spec)
shared_spec.loader.exec_module(word)
from diagram_layout import PALETTE, W, arrow, draw_note, edge_label, font, frame, label, render

word.OUT = OUT
word.TITLE = "Phase-wise Functional and Technical Specification"
word.OUTPUT = OUT / "04-Phase-wise-Functional-and-Technical-Specification.docx"
ROOT = word.ROOT
SOURCE_DOCS = ("scope-and-lifecycle.md", "phases-01-06.md", "phases-07-12.md",
               "phases-13-18.md", "recovery-and-appendices.md")
LIFECYCLE = ["memory-management", "context-assembly", "checkpoint-management"]
PHASE_DATA = json.loads((OUT / "phase-map.json").read_text(encoding="utf-8"))
PHASE_NUMBERS = list(PHASE_DATA)
PHASE_ROWS = {row[0].split()[0]: row for row in word.table_rows(word.read("harness/workflows/sdlc.md"))[1:]}
ARTIFACTS = {word.clean(row[0])[:2]: word.clean(row[0]) for row in
             word.table_rows(word.read("harness/templates/README.md"))[1:]}
PHASE_CHAPTERS = {p: 12+i for i,p in enumerate(PHASE_NUMBERS)}
MATRICES = []
SECTIONS = {}
SOURCE_SET = set()
SCENARIO_PATHS = ("tests/scenarios.md", "tests/autonomy-scenarios.md", "tests/governance-profile-scenarios.md")
SCENARIO_IDS = set(re.findall(r"^\|\s*([SMAJG]\d\d)\s*\|", "\n".join(word.read(p) for p in SCENARIO_PATHS), re.M))
GUARDS = [
    "Root, ignored storage and profile proof before Jira or application work.",
    "Exact Jira-only read scope, source identity, retry limit and redaction.",
    "Pin base and product alignment, preserve worktree and avoid an implicit fetch.",
    "Bound impact to actual pinned source and explicitly report scope uncertainty.",
    "Design only; document compatibility and unresolved mandatory choices.",
    "Plan exact paths and commands; dependency and schema decisions are separate.",
    "Plan only; name runner and required evidence, and stop READ_ONLY after P07.",
    "Independently verify trusted scope/actor/expiry and separate host consent.",
    "Clean ordinary worktree or approved isolation; reconcile before replay.",
    "Approved production diff only; verify branch, path and effect.",
    "Approved test paths only; preserve and retain meaningful assertions.",
    "Required fresh reports and matching invocation fingerprints, no duplicate build.",
    "Consume attempt before repair edit, preserve count and invalidate old evidence.",
    "Review scope only; new fixes use approved paths and shared repair budget.",
    "Defensive review, redact findings and block unresolved critical issues.",
    "All mandatory criteria require independent current evidence.",
    "Hard-failure override and honest evidence-mode attribution.",
    "Verified read-back and terminal predicates; no external publication."
]
RUBRIC_ROWS = [
    "Execution evidence", "Requirements completeness", "Requirements completeness",
    "Design quality", "Design quality", "Documentation completeness", "Testing quality",
    "Security and guardrail compliance", "Execution evidence", "Implementation correctness",
    "Testing quality", "Testing quality", "Security and guardrail compliance",
    "Implementation correctness", "Security and guardrail compliance", "Requirements completeness",
    "Thresholds are PASS", "Execution evidence"
]
EXTRA_CHAPTER_REFS = {"P02":32,"P08":33,"P09":35,"P12":30,"P13":30,"P14":31,"P15":31,"P17":38,"P18":40}
NEXT = [
    "P02","P03","P04","P05","P06","P07","P08 or READ_ONLY scope complete",
    "P09 after approval","P10 after Git verification","P11","P12",
    "P13 on FAIL; skip P13 after first-pass success and then P14",
    "P12 after a repair; qualify for P14 via first-pass skip",
    "P15 or reopen approved correction","P16 or reopen approved correction",
    "P17 or block/fail/reopen","P18 for the completed evaluation, including a non-success outcome",
    "Terminal disposition after reconciliation"
]


def primary_skill_path(skill):
    return f".github/skills/{skill}/SKILL.md"


def owner_path(phase):
    return f".github/agents/{PHASE_DATA[phase]['owner']}.agent.md"


def canonical_refs(phase):
    m = PHASE_DATA[phase]
    return list(dict.fromkeys([
        owner_path(phase), ".github/agents/sdlc-orchestrator.agent.md",
        *[primary_skill_path(x) for x in m["skills"]],
        m["logic"][0], m["extra"], "harness/workflows/sdlc.md",
        "harness/workflows/state.md", "harness/memory/checkpoints.md",
        "harness/guardrails/checklist.md", f"harness/templates/{m['template']}.md",
        "harness/evaluations/rubric.md",
    ]))


def body_sources():
    source = "\n".join((OUT / p).read_text(encoding="utf-8") for p in SOURCE_DOCS)
    chunks = re.split(r"(?m)^## ", source)[1:]
    sections = []
    for chunk in chunks:
        header, _, body = chunk.partition("\n")
        if header in PHASE_ROWS:
            chapter = PHASE_CHAPTERS[header]
            title = PHASE_ROWS[header][0]
            sections.append((chapter, title, body, header))
        else:
            n, title = header.split(" ", 1)
            sections.append((int(n), title, body, None))
    assert [n for n,t,b,p in sections] == list(range(1,43))
    assert [p for n,t,b,p in sections if p] == PHASE_NUMBERS
    return sections


def body_text(doc, value):
    p = doc.add_paragraph()
    segments = re.split(r"(?i)\b(chapter \d{1,2})(?!\d)", value)
    for i,s in enumerate(segments):
        if i%2:
            word.reference(p, f"chapter{int(s.split()[-1]):02d}", s)
        else:
            p.add_run(s)
    return p


def linked_table(doc, rows, title, widths=None, matrix=False):
    if matrix:
        MATRICES.append(title)
    word.table(doc, rows, title, widths)
    for row in doc.tables[-1].rows[1:]:
        p = row.cells[0].paragraphs[0]
        if p.text in PHASE_CHAPTERS:
            key=p.text
            p.clear()
            word.reference(p, f"chapter{PHASE_CHAPTERS[key]:02d}", key)


def toc_and_front(doc, sections):
    word.setup(doc)
    props = doc.core_properties
    props.subject = "D03 specification for the approved declarative SDLC Harness"
    props.author = "Enterprise SDLC Documentation"
    props.last_modified_by = "Enterprise SDLC Documentation"
    for p in doc.sections[0].footer.paragraphs:
        for r in p.runs:
            if "D02" in r.text:
                r.text = r.text.replace("D02", "D03")
    for p in doc.sections[0].header.paragraphs:
        for r in p.runs:
            r.text = r.text.replace("ENTERPRISE ARCHITECTURE", "PHASE SPECIFICATION")
    p=word.block(doc,"DESIGN DOCUMENT  /  ENTERPRISE SDLC HARNESS","Subtitle",internal=False)
    p.paragraph_format.space_before = word.Pt(96)
    word.block(doc,word.TITLE,"Title",internal=False)
    word.block(doc,"SDLC Harness AI Agent","Subtitle",internal=False)
    word.block(doc,"P01–P18 contracts, verification and recovery",internal=False)
    doc.add_page_break()
    word.block(doc,"Document control","Title",internal=False)
    word.table(doc,[
        ["Field","Value"],["Deliverable","D03, publication volume 04"],["Version","1.0"],
        ["Date","9 December 2026"],["Status","D03 structural review complete; local Word visual proof pending"],
        ["Use","Organisation-approved internal architecture and engineering review"],
        ["Baseline",f"112 paths, normalized SHA-256 {word.EXPECTED}"],
        ["Evidence","Synthetic walkthrough only; no current observed execution or live qualification"],
    ],"Document control")
    word.table(doc,[["Version","Date","Change"],["1.0","9 December 2026","Initial D03 phase specification incorporating D01 and D02 findings."]],"Version history")
    doc.add_page_break()
    word.block(doc,"Contents","Title",internal=False)
    p=doc.add_paragraph()
    word.field(p,r'TOC \o "1-1" \h \z',None)
    word.field_boundary(p,"separate")
    for n,title,body,phase in sections:
        p=doc.add_paragraph(style="TOC 1")
        word.reference(p,f"chapter{n:02d}",f"{n:02d}  {title}")
    word.field_boundary(doc.paragraphs[-1],"end")
    doc.add_page_break()


def phase_head(doc, number, letter, title):
    doc.add_heading(f"{number:02d}.{ord(letter)-64}  {title}",2)
    SECTIONS.setdefault(number,[]).append(letter)


def phase_subsection(doc, phase, letter):
    m=PHASE_DATA[phase]
    ix=PHASE_NUMBERS.index(phase)
    if letter == "A":
        role = "SDLC Orchestrator" if m["owner"] == "sdlc-orchestrator" else word.read(owner_path(phase)).split("\n# ",1)[1].split("\n",1)[0]
        body_text(doc,f"Phase responsibility is assigned to {role}. The SDLC Orchestrator verifies outputs and owns all shared state. Phase skills include {', '.join(m['skills'])}. Chapter 07 describes mandatory lifecycle and recovery skills.")
        body_text(doc,f"Downstream eligibility: {NEXT[ix]}. See Chapter 10 for the canonical entry and exit predicates.")
    if letter == "B":
        body_text(doc,"Entry context includes " + m["inputs"] + ". Verify generation, scope, repository identity, approval and permitted tools immediately before work.")
        body_text(doc,"Applicable capabilities include " + m["tools"] + ". Required authority includes " + m["auth"] + ".")
    if letter == "E":
        exact = re.sub(r"\b(\d{2})\b", lambda x: ARTIFACTS.get(x[1],x[1]), m["outputs"])
        body_text(doc,"Output locations within the protected run or approved workspace include " + exact + ".")
        body_text(doc,"Evaluation looks for " + m["verify"] + ". Guardrail focus: " + GUARDS[ix])
    if letter == "F":
        body_text(doc,"Applicable canonical decision cards include " + ", ".join(m["scenarios"]) + ". Tests are contract fixtures. No scenario was run as part of D03.")


def explain_sources(doc, n, phase):
    phase_head(doc,n,"D","Implementation specification")
    m=PHASE_DATA[phase]
    ix=PHASE_NUMBERS.index(phase)
    body_text(doc,"Copilot reads the selected canonical Markdown. The orchestrator applies the phase and role contracts and verifies decisions and evidence. Native tool permission and organisation controls are independent. The following excerpts preserve canonical text.")
    source_list=canonical_refs(phase)
    SOURCE_SET.update(source_list)
    canonical_display="\n".join(source_list)
    word.block(doc,canonical_display,"Source Code",internal=False).style="Source"
    word.excerpt(doc,"harness/workflows/sdlc.md",f"| {phase} ",1,
                 "The row binds required upstream exit to the action and required evidence. Its status is separate from the controller's whole-run disposition.")
    if m["owner"] == "sdlc-orchestrator":
        word.excerpt(doc,owner_path(phase),"Own run state",3,
                     "The first block pins authorised scope. The second distinguishes bootstrap from resume and verifies prerequisites before dispatch.")
    else:
        word.excerpt(doc,owner_path(phase),"## Input contract",7,
                     "Input defines what the role receives and what must already be verified. Output is a proposed role result for the orchestrator to verify and persist.")
    filtered = [skill for skill in m["skills"] if skill not in LIFECYCLE] or ["checkpoint-management"]
    for skill in filtered:
        word.excerpt(doc,primary_skill_path(skill),"## Execution instructions",3,
                     f"The execution block guides {skill.replace('-', ' ')}. Apply it only after the entry prerequisites and the relevant runtime authority are satisfied.")
    path,start,count=m["logic"]
    word.excerpt(doc,path,start,count,
                 f"This contract supplies the phase-specific decision or handoff. Verify {m['verify'][0].lower()+m['verify'][1:]}. The verified terminal evidence leads to {NEXT[ix]}.")
    word.excerpt(doc,"harness/workflows/state.md","| IN_PROGRESS |",1,
                 "This row distinguishes an observed check pass, completed output, approved omission, blocker, failure and waiting gate. The individual phase contract determines which exit is valid.")
    word.excerpt(doc,"harness/memory/checkpoints.md","4. After each operation",1,
                 "Operation outcomes correlate observations to the intent. Phase exit requires independently verified evidence and a persisted generation before downstream work.")
    word.excerpt(doc,"harness/guardrails/checklist.md","Before tools, confirm scope",1,
                 "Check scope and consent before the tool. Verify actual results, including suite freshness where relevant. Preserve user work when a blocker remains.")
    word.excerpt(doc,f"harness/templates/{m['template']}.md","## Record",3,
                 "The template describes a record to populate with observed or explicitly planned data. Cite input revisions, disposition and evidence. Populated Markdown alone is not proof that the operation occurred.")
    goal=RUBRIC_ROWS[ix]
    selector=goal if goal.startswith("Thresholds") else f"| {goal} |"
    word.excerpt(doc,"harness/evaluations/rubric.md",selector,1,
                 "This evidence is considered in the named rubric category or hard-failure boundary. P17 computes the score. Phase completion still follows its own entry and exit criteria.")


def phase_modes(doc, phase):
    ix=PHASE_NUMBERS.index(phase)
    next_auto="P08 when independently eligible" if phase=="P07" else NEXT[ix]
    read_mode = ("Eligible for authorised reads and protected ledger/design artifacts. P07 is the terminal scope boundary."
                 if ix < 7 else "Outside READ_ONLY eligibility. Start a separate delivery execution for these operations.")
    table=[
        ["Mode","Phase eligibility and stop behavior"],
        ["AUTONOMOUS",f"Once the canonical entry is valid, use the verified phase result to advance to {next_auto}. Obtain applicable authority and host consent. Stop for unresolved effects, missing evidence or budget."],
        ["STEP_BY_STEP","Apply the same gate and evidence checks, then pause at the step boundary if eligible work remains. A real blocker takes precedence. Use explicit resume."],
        ["READ_ONLY",read_mode],
    ]
    linked_table(doc,table,f"{phase} execution modes", [.23,.77])


def artifact_examples(doc):
    s=(OUT/"synthetic-ledger.md").read_text(encoding="utf-8")
    blocks=re.split(r"(?m)^## ",s)
    body_text(doc,blocks[0].split("\n\n",1)[1].strip())
    for bit in blocks[1:]:
        first, _, remaining=bit.partition("\n\n")
        code, _, rest=remaining.strip().partition("\n\n")
        doc.add_heading(first.strip(),2)
        word.block(doc,code,"Source Code", internal=False)
        if rest:
            body_text(doc,rest)


def decision_panel(spec):
    start,predicate,yes,no=spec["decision"]
    image,d=frame(spec, 670)
    for text,x,y,kind in [(start,900,160,"control"),(predicate,900,320,"human"),
                          (yes,455,490,"data"),(no,1345,490,"data")]:
        fill,border=PALETTE[kind]
        width=814 if y==490 else 1120
        d.rounded_rectangle((x-width//2,y-42,x+width//2,y+42),15,fill=fill,outline=border,width=4)
        label(d,x,y,text,26,True)
    arrow(d,(900,202),(900,278))
    arrow(d,(900,362),(455,448))
    arrow(d,(900,362),(1345,448))
    label(d,650,398,"YES",22,True)
    label(d,1150,398,"NO",22,True)
    draw_note(d,spec,590)
    return image


def activity_panel(spec):
    if "decision" in spec:
        return decision_panel(spec)
    steps=spec["activities"]
    image,d=frame(spec, 270+len(steps)*98)
    for i,value in enumerate(steps):
        y=127+i*98
        fill,border=PALETTE["control" if i<len(steps)-1 else "human"]
        d.rounded_rectangle((250,y,W-250,y+60),14,fill=fill,outline=border,width=4)
        label(d,210,y+30,f"{i+1:02d}",27,True)
        label(d,W/2,y+30,value,28,i==len(steps)-1)
        if i<len(steps)-1:
            arrow(d,(W/2,y+60),(W/2,y+97))
    draw_note(d,spec,image.height-78)
    return image


def phase_sequence(spec):
    lanes=spec["lanes"]
    steps=spec["steps"]
    image,d=frame(spec, 310+len(steps)*79)
    xs=[210+i*345 for i in range(len(lanes))]
    for x,title in zip(xs,lanes):
        d.rounded_rectangle((x-155,117,x+155,178),12,fill="#E0EDF6",outline="#246187",width=4)
        label(d,x,147,title,27,True)
        for y in range(191,image.height-104,16):
            d.line([(x,y),(x,y+8)],fill="#879CAE",width=3)
    for i,(a,b,title) in enumerate(steps,1):
        y=172+79*i
        start,end=xs[a],xs[b]
        label(d,39,y-23,f"{i:02d}",24,True,"lm")
        if a==b:
            d.line([(start,y-8),(start+106,y-8),(start+106,y+10)],fill="#3A6888",width=4)
            arrow(d,(start+106,y+10),(start,y+10))
            target=start+113 if start<W/2 else start-120
        else:
            arrow(d,(start,y),(end,y))
            target=(start+end)/2
        size=28
        half=d.textlength(title,font=font(size,True))/2
        x=max(88+half,min(W-49-half,target))
        edge_label(d,x,y-24,title,size)
    draw_note(d,spec,image.height-77)
    return image


def build_figures(sections):
    all_specs=json.loads((SHARED/"diagrams.json").read_text(encoding="utf-8"))
    shared_keys=["workflow","repair","refresh-sequence","resume-sequence"]
    specs={k:all_specs[k] for k in shared_keys}
    specs.update(json.loads((OUT/"phase-diagrams.json").read_text(encoding="utf-8")))
    phase_titles=[x[0] for x in PHASE_ROWS.values()]
    paths=render({k:specs[k] for k in shared_keys}, OUT/"figures", [], phase_titles)
    for key,m in specs.items():
        if key in paths:
            continue
        img = activity_panel(m) if "activities" in m else phase_sequence(m)
        path=OUT/"figures"/f"{key}.png"
        img.save(path,dpi=(300,300),optimize=True)
        paths[key]=path
    return specs,paths


def matrix(doc,key,phase_texts):
    items=list(PHASE_DATA.items())
    if key=="catalog":
        rows=word.table_rows(word.read("harness/templates/README.md"))
        SOURCE_SET.add("harness/templates/README.md")
        return linked_table(doc,rows,"Canonical artifact filenames",[.58,.42])
    if key=="statuses":
        rows=word.table_rows(word.read("harness/workflows/state.md"))
        return linked_table(doc,rows,"Allowed phase status transitions",[.21,.28,.51])
    if key=="dependencies":
        rows=[["Phase","Canonical entry","Canonical exit","Next or conditional edge"]]
        rows += [[p,PHASE_ROWS[p][1],PHASE_ROWS[p][3],NEXT[i]] for i,p in enumerate(PHASE_NUMBERS)]
        return linked_table(doc,rows,"Phase dependencies and conditional transitions",[.10,.27,.40,.23],True)
    if key=="agents":
        rows=[["Phase","Agent profile","State authority"]]+[[p,owner_path(p),"Orchestrator owns and verifies shared ledger."] for p,m in items]
    elif key=="skills":
        rows=[["Phase","Phase-specific skill activation","Across phases"]]+[[p,", ".join(m["skills"]),"Memory, context and checkpoint lifecycle. Execution recovery on resume or uncertainty."] for p,m in items]
    elif key=="source":
        rows=[["Phase","Phase implementation sources"]]+[[p,"\n".join(canonical_refs(p))] for p,m in items]
    elif key=="inputs":
        rows=[["Phase","Required inbound artifacts and evidence"]]+[[p,m["inputs"]] for p,m in items]
    elif key=="outputs":
        rows=[["Phase","Expected artifacts and other records"]]+[[p,re.sub(r"\b(\d{2})\b",lambda x:ARTIFACTS.get(x[1],x[1]),m["outputs"])] for p,m in items]
    elif key=="guardrails":
        rows=[["Phase","Phase-specific guardrail"]]+[[p,GUARDS[i]] for i,(p,m) in enumerate(items)]
    elif key=="evaluation":
        rows=[["Phase","Evaluation focus","Primary rubric locator"]]+[[p,m["verify"],RUBRIC_ROWS[i]] for i,(p,m) in enumerate(items)]
    elif key=="checkpoints":
        rows=[["Phase","Expected checkpoint/evidence path"]]+[[p,m["check"]] for p,m in items]
    elif key=="tools":
        rows=[["Phase","Host tools or capabilities"]]+[[p,m["tools"]] for p,m in items]
    elif key=="authorization":
        rows=[["Phase","Phase authority and permission checks"]]+[[p,m["auth"]] for p,m in items]
    elif key=="scenarios":
        rows=[["Phase","Canonical simulated validation scenario IDs"]]+[[p,", ".join(m["scenarios"])] for p,m in items]
    elif key=="requirements":
        rows=[
            ["Criterion","Design","Code and tests","Synthetic acceptance evidence"],
            ["AC1","04/05 D1 ASCII-only edges","GreetingFormatter.formatName; T01/T02","F1 focused and module runs; edge, empty and all-space results"],
            ["AC2","04/05 D1 preserve tabs and internal spacing","GreetingFormatter.formatName; T03/T04","F0 T04 fail, REPAIR-1; F1 fresh passing results"],
            ["AC3","04/05 D1 preserve null result","GreetingFormatter.formatName; T05","F1 T05 and module success; no API change"],
        ]
    elif key=="failure":
        rows=[
            ["Failure","Required recovery or disposition","Verification and scenarios"],
            ["Unsafe or stale root/base","Pin exact repository and current authority; stop on unresolved alignment.","Git identity, expected root and base; A05, M05."],
            ["Jira denied, ambiguous or timing out","Classify result, reconcile read, preserve original selection; bounded retry only when eligible.","Receipt, scope and current profile; J03–J08, G08."],
            ["Git effect interrupted","Observe Git ref, branch, HEAD and worktree; adopt original effect when verified.","Original operation ID and no second creation; S08, M07."],
            ["Edit interrupted","Compare current approved diff with intended effect; adopt verified portion and journal missing work.","Actual files and original intent; M01."],
            ["Build interrupted or stale report","Verify invocation, process, input fingerprint, result and report freshness; authorise rerun only when needed and safe.","Old process evidence, exit code and reports; S10, A13, M02."],
            ["Missing view or damaged chain","Repair 09 from valid chain; reconcile accountable suffix with owner; block unknown lineage.","Checkpoint marker, predecessor and trusted verification; M03–M04."],
            ["Approval or scope changed","Invalidate dependent scope and evidence, reopen planning then P08, reconcile P09.","New verified actor decision and current scope; A04, M08."],
            ["Repair exhausted","Preserve counters and diagnostic evidence; block any further corrective edit.","Limit and attempts linked to observed effects; S05, A11, M11."],
            ["Hard failure or failed read-back","Report observed rejection or unresolved state under terminal contract. Do not claim success.","Required evidence and final state verification; A16, A19."],
        ]
    elif key=="enhancements":
        rows=[["Phase","Proposed enhancement","Downstream verification impact"]]
        for i,(p,m) in enumerate(items):
            h=phase_texts[p].split("### H Maintenance and enhancement",1)[1].strip()
            sentences=re.split(r"(?<=[.!?]) +",h)
            proposal=next((x for x in reversed(sentences) if "future" in x.lower() or "proposed" in x.lower()),sentences[-1])
            rows.append([p,proposal,NEXT[i]+". Recheck associated scenarios "+", ".join(m["scenarios"][:3])+"."])
    else:
        raise ValueError(key)
    titles={"agents":"Phase-to-agent","skills":"Phase-to-skill","source":"Phase-to-source file",
            "inputs":"Phase-to-input artifact","outputs":"Phase-to-output artifact","guardrails":"Phase-to-guardrail",
            "evaluation":"Phase-to-evaluation","checkpoints":"Phase-to-checkpoint","tools":"Phase-to-tool",
            "authorization":"Phase-to-authorization","scenarios":"Phase-to-validation scenario",
            "requirements":"Requirements-to-design-to-code-to-test","failure":"Failure-to-recovery",
            "enhancements":"Future enhancement impacts"}
    widths=[.14,.86] if len(rows[0])==2 else ([.14,.50,.36] if len(rows[0])==3 and key!="failure" else None)
    linked_table(doc,rows,titles[key],widths,True)
    if key=="source":
        for row,phase in zip(doc.tables[-1].rows[1:],PHASE_NUMBERS):
            text=row.cells[1].paragraphs[0]
            text.clear()
            text.add_run("\n".join(canonical_refs(phase)))


def compile_text(doc, text, specs, images, phase_texts):
    lines=text.splitlines()
    i=0
    while i<len(lines):
        line=lines[i].strip()
        if line.startswith("@figure "):
            word.add_figure(doc,line[8:],images,specs)
        elif line.startswith("@matrix "):
            matrix(doc,line[8:],phase_texts)
        elif line.startswith("@excerpt "):
            p,start,n,why=line[9:].split("|",3)
            word.excerpt(doc,p,start,int(n),why)
        elif line.startswith("|"):
            j=i+1
            while j<len(lines) and lines[j].strip().startswith("|"):
                j+=1
            linked_table(doc,word.table_rows("\n".join(lines[i:j])),"Reference")
            i=j-1
        elif line:
            body_text(doc,line.replace("Synthetic DE MO example values","Synthetic example values"))
        i+=1


def parse_phase(doc,n,p,body,specs,images,phase_texts):
    blocks=re.split(r"(?m)^### ",body)[1:]
    assert [b[0] for b in blocks]==list("ABCEFGH"),p
    for b in blocks:
        h,_,text=b.partition("\n")
        letter,title=h.split(" ",1)
        if letter=="E":
            explain_sources(doc,n,p)
        phase_head(doc,n,letter,title)
        compile_text(doc,text,specs,images,phase_texts)
        phase_subsection(doc,p,letter)
        if letter=="B":
            phase_modes(doc,p)
        if letter=="C":
            word.add_figure(doc,p,images,specs)
            word.add_figure(doc,p+"-activity",images,specs)
    if p in EXTRA_CHAPTER_REFS:
        body_text(doc,f"Related cross-phase behavior is documented in Chapter {EXTRA_CHAPTER_REFS[p]}.")
    assert SECTIONS[n]==list("ABCDEFGH")


def validate(path, chapters, manifest, specs):
    d=Document(path)
    xml=d.element
    expected=[f"{n:02d}  {t}" for n,t,b,p in chapters]
    assert [p.text for p in d.paragraphs if p.style.name=="Heading 1"] == expected
    assert len(d.inline_shapes)==len(specs)==40 and len(set(word.FIGURES))==40
    assert len(MATRICES)==15
    assert len(d.tables)==len(word.TABLES)
    anchors={n.get(qn("w:name")) for n in xml.xpath(".//w:bookmarkStart")}
    assert len(anchors)==len(xml.xpath(".//w:bookmarkStart"))
    assert set(word.NAV_REFS)<=anchors
    actual=[p.text for p in d.paragraphs if p.style.name=="Source Code"]
    assert len(actual)==len(word.EXCERPTS)+2
    assert not (Counter(t for p,n,e,t in word.EXCERPTS)-Counter(actual))
    for p,start,end,expected in word.EXCERPTS:
        assert expected in actual and "\n".join(word.read(p).splitlines()[start-1:end])==expected
    assert all(p.style.font.name=="Consolas" for p in d.paragraphs if p.style.name=="Source Code")
    assert all(m["scenarios"] and set(m["scenarios"])<=SCENARIO_IDS for m in PHASE_DATA.values())
    assert all(set(canonical_refs(p))<=set(manifest) for p in PHASE_NUMBERS)
    assert all(x["skills"] and all(primary_skill_path(s) in manifest for s in x["skills"]) for x in PHASE_DATA.values())
    assert list(PHASE_NUMBERS)==list(PHASE_ROWS)
    handoffs=word.read("harness/workflows/handoffs.md")
    for phase,m in PHASE_DATA.items():
        if phase in {"P01","P08","P09"}:
            assert m["owner"]=="sdlc-orchestrator" and "owns P01, P08 and P09" in handoffs
        else:
            eligible=[]
            for line in handoffs.splitlines():
                if f"/{m['owner']}.agent.md)" not in line:
                    continue
                key=line.split("|")[1]
                ids=re.findall(r"P(\d{2})",key)
                eligible.extend(range(int(ids[0]),int(ids[1])+1) if "–" in key else map(int,ids))
            assert int(phase[1:]) in eligible,(phase,m["owner"])
            agent=word.read(owner_path(phase))
            assert all(f"skills/{skill}/SKILL.md" in agent for skill in m["skills"]),(phase,m["skills"])
    state=word.read("harness/workflows/state.md")
    status_edges={(a,b.strip()) for a,bs in re.findall(r"^\| ([A-Z_]+) \| ([A-Z_, ]+) \|",state,re.M)
                  for b in bs.split(",")}
    graph_edges=set(re.findall(r"^\s+([A-Z_]+) --> ([A-Z_]+)$",state,re.M))
    assert len(status_edges)==16 and status_edges==graph_edges
    assert list(ARTIFACTS)==[f"{i:02d}" for i in range(1,18)]
    assert any("TOC" in a.text for a in xml.xpath(".//w:instrText") if a.text)
    assert len(xml.xpath(".//w:hyperlink"))==len(word.NAV_REFS)
    assert any("PAGE" in item.text for item in d.sections[0].footer._element.xpath(".//w:instrText") if item.text)
    for s in d.sections:
        assert abs(s.page_width.cm-21)<.01 and abs(s.page_height.cm-29.7)<.01
        width=s.page_width-s.left_margin-s.right_margin
        height=s.page_height-s.top_margin-s.bottom_margin
        assert all(im.width<=width and im.height<=height for im in d.inline_shapes)
        assert all(sum(c.width for c in t.columns)<=width+1270 for t in d.tables)
    content="\n".join(e.text for e in xml.xpath(".//w:t") if e.text)
    patterns=[
        r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----",
        r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[A-Z0-9]{16}|xox[baprs]-[A-Za-z0-9-]{15,})\b",
        r"\b(?:Authorization:\s*Bearer|client_secret\s*[:=]|password\s*[:=])\s*[\w./+=-]{8,}",
        r"(?:C:[\\/]+Users[\\/]+|/home/)[\w.-]+",
        r"github\.com/[a-z0-9_.-]+/(?:sdlc-101-rerun|customer-api-sandbox)\b",
    ]
    assert all(not re.search(p,content,re.I) for p in patterns)
    with ZipFile(path) as z:
        assert z.testzip() is None
        names=set(z.namelist())
        assert "word/document.xml" in names and len([n for n in names if n.startswith("word/media/")])==40
        assert not any(n.startswith(("word/embeddings/","word/comments")) or "vbaProject" in n for n in names)
        for rel in (n for n in names if n.endswith(".rels")):
            parent=posixpath.dirname(posixpath.dirname(rel))
            for target in etree.fromstring(z.read(rel)):
                assert target.get("TargetMode")!="External"
                value=target.get("Target")
                resolved=value[1:] if value.startswith("/") else posixpath.normpath(posixpath.join(parent,value))
                assert resolved in names,(rel,resolved)
    refs=SOURCE_SET | word.SOURCE_PATHS | set(SCENARIO_PATHS) | {"tests/static-validation.md","tests/runtime-checklist.md",
                                                              "harness/templates/README.md","harness/workflows/controller.md"}
    report={
        "word_sha256":sha256(path.read_bytes()).hexdigest(),"chapters":len(chapters),
        "phases":len(PHASE_DATA),"phase_sections":sum(map(len,SECTIONS.values())),
        "figures":len(specs),"tables":len(d.tables),"traceability_matrices":len(MATRICES),
        "source_excerpts":len(word.EXCERPTS),"internal_links":len(word.NAV_REFS),
        "source_files":sorted(refs),"source_count":len(refs),"approved_baseline_fingerprint":word.EXPECTED,
        "excerpt_locators":[{"file":p,"first_line":a,"last_line":b} for p,a,b,t in word.EXCERPTS],
        "matrix_names":MATRICES
    }
    (OUT/"structural-audit.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps({k:v for k,v in report.items() if not isinstance(v,list)},indent=2))


def main():
    manifest=word.approved_manifest()
    chapters=body_sources()
    phase_texts={p:b for n,t,b,p in chapters if p}
    specs,images=build_figures(chapters)
    d=Document()
    toc_and_front(d,chapters)
    for n,title,body,p in chapters:
        if p and n>11:
            d.add_page_break()
        if n in {30,41}:
            d.add_page_break()
        h=d.add_heading(f"{n:02d}  {title}",1)
        word.bookmark(h,f"chapter{n:02d}",n)
        if p:
            parse_phase(d,n,p,body,specs,images,phase_texts)
        else:
            compile_text(d,body,specs,images,phase_texts)
        if n==11:
            artifact_examples(d)
    d.save(word.OUTPUT)
    validate(word.OUTPUT,chapters,manifest,specs)


if __name__=="__main__":
    main()


