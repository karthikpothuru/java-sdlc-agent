"""Recheck the Word inventory, source listings, prompt blocks, and local security properties."""

from collections import Counter
import json
from pathlib import Path
import posixpath
import re
import sys
from zipfile import ZipFile

from docx import Document
from docx.oxml.ns import qn
from lxml import etree
from PIL import Image
from io import BytesIO

D07=Path(__file__).resolve().parent
DOCS=D07.parent
D04=DOCS/"07-implementation-reference"
D05=DOCS/"08-reconstruction-playbook"
D06B=DOCS/"06-developer-manual"
sys.path.insert(0,str(D04))
sys.path.insert(0,str(D05))
from document_tools import ROOT, D02, D03, EXPECTED, anchored_text, digest, inventory, sensitive, utf
from source_inventory import record, extract_and_verify, prior_drift
from prompt_catalog import prompt_records, render_prompt, master_text

OPERATIONS="09-Evaluation-Guardrails-Observability-Troubleshooting-and-Maintenance"
MASTER="01-Master-Handbook-and-Documentation-Index"
VOLUMES={
 "01":("01-master-handbook",MASTER,(46,13,None),"acceptance.json","sha256"),
 "02":("02-architecture","02-Enterprise-Architecture-and-Design",(48,20,18),"structural-audit.json","docx_sha256"),
 "03":("03-architecture-comparison","03-Harness-Agent-versus-Traditional-Individual-SDLC-Agents",(35,16,6),"acceptance.json","sha256"),
 "04":("04-phase-specification","04-Phase-wise-Functional-and-Technical-Specification",(42,40,43),"structural-audit.json","word_sha256"),
 "05":("05-deployment-guide","05-Enterprise-Deployment-and-Configuration-Guide",(49,11,9),"acceptance.json","sha256"),
 "06":("06-developer-manual","06-Beginner-Friendly-Developer-User-Manual",(50,5,12),"acceptance.json","sha256"),
 "07":("07-implementation-reference","07-Implementation-and-Source-Code-Reference",(150,20,34),"D04-gate.json","docx_sha256"),
 "08":("08-reconstruction-playbook","08-Independent-Agent-Reconstruction-Prompt-Playbook",(17,2,12),"D05-validation.json","sha256"),
 "09":("09-operations-assurance",OPERATIONS,(73,28,None),"acceptance.json","sha256"),
}


def read_json(p):
    return json.loads(p.read_text(encoding="utf-8"))


def write_json(path,value):
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")


def app_state():
    state={}
    for name in ("AS2V1","customer-api-sandbox","sandbox-phase4-live","sandbox-sdlc-101-rerun"):
        root=ROOT/name
        files=sorted(p for p in root.rglob("*") if p.is_file() and ".git" not in p.relative_to(root).parts
                     and p.resolve().is_relative_to(root.resolve()))
        entries=[(p.relative_to(root).as_posix(),digest(p.read_bytes())) for p in files]
        state[name]={"count":len(entries),"digest":digest(json.dumps(entries).encode())}
    return state


def xml_review(file, doc):
    content=doc.element
    anchors={n.get(qn("w:name")) for n in content.xpath(".//w:bookmarkStart")}
    refs={n.get(qn("w:anchor")) for n in content.xpath(".//w:hyperlink")}
    assert refs<=anchors and None not in refs
    assert any("TOC" in n.text for n in content.xpath(".//w:instrText") if n.text)
    assert any("PAGE" in n.text for n in doc.sections[0].footer._element.xpath(".//w:instrText") if n.text)
    for sec in doc.sections:
        assert abs(sec.page_width.cm-21)<.02 and abs(sec.page_height.cm-29.7)<.02
        width=sec.page_width-sec.left_margin-sec.right_margin
        assert all(f.width<=width for f in doc.inline_shapes)
        assert all(sum(c.width for c in t.columns)<=width+1270 for t in doc.tables)
    assert doc.core_properties.author in {"Enterprise Architecture Documentation","Enterprise SDLC Documentation"}
    images=0
    with ZipFile(file) as z:
        assert z.testzip() is None
        members=set(z.namelist())
        assert {"[Content_Types].xml","word/document.xml","docProps/core.xml"}<=members
        assert not any(p.startswith(("word/embeddings/","word/comments","word/activeX/")) or "vbaProject" in p for p in members)
        for path in sorted(members):
            if path.startswith("word/media/"):
                with Image.open(BytesIO(z.read(path))) as image:
                    assert image.width>=1200
                    assert not image.getexif(),path
                    image.load()
                images+=1
            if path.endswith(".rels"):
                base=posixpath.dirname(posixpath.dirname(path))
                for rel in etree.fromstring(z.read(path)):
                    assert rel.get("TargetMode")!="External"
                    target=rel.get("Target")
                    resolved=target[1:] if target.startswith("/") else posixpath.normpath(posixpath.join(base,target))
                    assert resolved in members,(path,resolved)
            if path.startswith("customXml/") and not path.endswith(".rels"):
                custom=etree.fromstring(z.read(path))
                assert not any(t.strip() for t in custom.itertext()),path
                assert custom.tag.split("}")[-1] in {"Sources","datastoreItem"},path
            if path=="docProps/core.xml" or path=="docProps/app.xml" or re.match(r"word/(document|header\d+|footer\d+)\.xml$",path):
                x=etree.fromstring(z.read(path))
                body="\n".join(n.strip() for n in x.itertext() if n.strip())
                assert not sensitive(body),(file.name,path,sensitive(body))
                assert not re.search(r"\b[A-Za-z]:[\\/](?:Users[\\/]karth|agent-AI-workspace)(?:[\\/]|\b)",body,re.I),(file.name,path)
                assert not re.search(r"[\w.+-]+@[\w.-]+\.(?:com|net|org|io)\b",body,re.I),(file.name,path)
                assert not x.xpath('//*[local-name()="ins" or local-name()="del" or local-name()="moveFrom" or local-name()="moveTo" or local-name()="vanish" or local-name()="webHidden"]'),(file.name,path)
    assert images==len(doc.inline_shapes)
    return len(content.xpath(".//w:hyperlink"))


def file_counts(number, path=None):
    folder,title,expect,report,key=VOLUMES[number]
    path=path or DOCS/folder/(title+".docx")
    doc=Document(path)
    hs=[p.text for p in doc.paragraphs if p.style.name=="Heading 1"]
    code=[p for p in doc.paragraphs if p.style.name=="Source Code"]
    excerpts=sum(p.style.name=="Source" and p.text.startswith("Source excerpt") for p in doc.paragraphs)
    data=read_json(DOCS/folder/report)
    stamp=digest(path.read_bytes())
    assert stamp==data[key],(path.name,stamp)
    counts=(len(hs),len(doc.inline_shapes),len(doc.tables))
    assert all(x==y or y is None for x,y in zip(counts,expect)),(number,counts,expect)
    if number in {"02","03","04","05","06","07"}:
        assert excerpts=={"02":23,"03":5,"04":175,"05":1,"06":1,"07":18}[number]
    link_count=xml_review(path,doc)
    heading_part=tuple(hs)
    version=next((r.cells[1].text for t in doc.tables[:1] for r in t.rows if r.cells[0].text=="Version"),"1.0")
    assert version=="1.0" and doc.core_properties.title
    return {"id":number,"filename":path.name,"title":doc.core_properties.title,"version":version,"source_folder":folder,
            "chapters":counts[0],"diagrams":counts[1],"tables":counts[2],"source_excerpts":excerpts,
            "bytes":path.stat().st_size,"sha256":stamp,"internal_links":link_count,"page_count":None,
            "structural":"Verified","security":"Local review passed","visual":"Pending formal visual verification",
            "manual_review":"User reviewed original D02/D03 documents" if number in {"02","04"} else "Not recorded",
            "headings":heading_part},doc


def verify_payloads(docs):
    manifest=read_json(D04/"source-manifest.json")
    canonical,hashes=inventory()
    assert len(manifest)==len({r["path"] for r in manifest})==119
    assert {r["path"] for r in manifest if r["scope"]=="canonical"}==set(canonical)
    actual={c["path"]:record(c["path"],c["scope"],c["number"]) for c in manifest}
    assert all(all(v==actual[c["path"]][k] for k,v in c.items() if k in actual[c["path"]]) for c in manifest)
    proof=extract_and_verify(docs["07"],actual)
    assert len(proof)==119 and all(row[2:]==("PASS","PASS","PASS") for row in proof)
    drift=prior_drift(canonical)
    assert Counter(s for p,s in drift.values())=={"Matched":84,"Divergent":23,"Missing":5}
    stages, owners=prompt_records({r["path"]:r for r in manifest})
    generated={s["id"]:render_prompt(s) for s in stages}
    generated["RM00"]=master_text(stages)
    prompt_files={p.stem:p.read_text(encoding="utf-8") for p in (D05/"prompts").glob("*.md")}
    assert prompt_files==generated and len(generated)==62
    assert anchored_text(docs["08"],"prompt")=={"prompt"+k:v for k,v in generated.items()}
    assert all(len(re.findall(r"(?m)^\d\d\. ",x))==38 for x in generated.values())
    assert len(owners)==119
    manual=read_json(D06B/"prompts.json")
    assert list(manual)==[f"U{i:02d}" for i in range(1,24)]
    assert anchored_text(docs["06"],"prompt")=={"prompt"+k:v["text"] for k,v in manual.items()}
    assert {v["entry"] for v in manual.values() if v["entry"].startswith(".github/")}=={p for p in canonical if p.startswith(".github/prompts/")}
    assert "<exact ID>" in manual["U06"]["text"] and "Do not replay" in manual["U06"]["text"]
    assert all(s in manual["U07"]["text"] for s in ("candidate","adoption","same approved source"))
    tables=read_json(D06B/"tables.json")
    artifact=re.findall(r"^\|\s+\x60(\d{2}-[^\x60\s]+)\x60\s+\|",utf(ROOT/"harness/templates/README.md"),re.M)
    phases=re.findall(r"^\| (P\d\d [^|]+?) \|",utf(ROOT/"harness/workflows/sdlc.md"),re.M)
    assert [r[0] for r in tables["phase-index"]["rows"][1:]]==phases
    assert [r[0] for r in tables["artifact-index"]["rows"][1:]]==artifact
    capture=next(t for t in docs["06"].tables if t.rows[0].cells[0].text=="ID" and t.rows[0].cells[1].text.startswith("Product"))
    assert [r.cells[0].text for r in capture.rows[1:]]==[f"S{i:02d}" for i in range(1,17)]
    assert not any("screenshot" in s._inline.docPr.get("descr","").lower() for s in docs["06"].inline_shapes)
    for n,name in (("05","05-deployment-guide"),("06","06-developer-manual")):
        blocks=read_json(DOCS/name/"blocks.json")
        got=anchored_text(docs[n],"copy")
        assert Counter(got.values())==Counter(v["text"] for v in blocks.values())
    compare=read_json(DOCS/"03-architecture-comparison/tables.json")["dimensions"]
    assert len(compare)==40 and len(read_json(DOCS/"03-architecture-comparison/references.json"))==28
    return {"exact_listings":len(proof),"raw_matches_with_restoration":len(proof),"normalized_matches":len(proof),
            "historical_divergent":23,"historical_missing":5,"reconstruction_prompts":len(prompt_files),
            "foundation":21,"phase":18,"cross_cutting":22,"master":1,"developer_prompts":len(manual),
            "creation_ownership":len(owners),"screenshots":0,"screenshot_placeholders":len(capture.rows)-1}


def suite(numbers, release=None):
    rows=[]
    docs={}
    for n in numbers:
        file=None if release is None else release/(VOLUMES[n][1]+".docx")
        r,d=file_counts(n,file)
        rows.append(r)
        docs[n]=d
    proof=verify_payloads(docs)
    return rows,proof


def correct_d03():
    md=D03/"phases-01-06.md"
    old="Personal requires trusted, expiring, exact authority."
    new="PERSONAL_SANDBOX requires trusted, expiring, exact authority."
    existing=md.read_text(encoding="utf-8")
    file=D03/(VOLUMES["04"][1]+".docx")
    if old not in existing:
        assert new in existing
        return
    prior=digest(file.read_bytes())
    doc=Document(file)
    hits=[r for p in doc.paragraphs if p.style.name!="Source Code" for r in p.runs if old in r.text]
    assert len(hits)==1 and existing.count(old)==1
    code=[p.text for p in doc.paragraphs if p.style.name=="Source Code"]
    hits[0].text=hits[0].text.replace(old,new)
    doc.save(file)
    reread=Document(file)
    assert [p.text for p in reread.paragraphs if p.style.name=="Source Code"]==code
    md.write_text(existing.replace(old,new),encoding="utf-8",newline="\n")
    after=digest(file.read_bytes())
    audit=read_json(D03/"structural-audit.json")
    assert audit["word_sha256"]==prior
    audit["word_sha256"]=after
    audit["D07_documentation_correction"]={"prior_sha256":prior,"current_sha256":after,"detail":"P02 prose only; canonical identifier expanded."}
    write_json(D03/"structural-audit.json",audit)
    with (D07/"correction-log.md").open("a",encoding="utf-8",newline="\n") as out:
        out.write(f"# Documentation correction log\n\nD07-C01. D03 P02 entry contract uses PERSONAL_SANDBOX instead of Personal. Updated phases-01-06.md and volume 04 prose, then verified all 177 code-style blocks remained identical. Original user review applies to the earlier version. Prior SHA-256 {prior}. Corrected SHA-256 {after}. No canonical or earlier listing content changed.\n")


if __name__=="__main__":
    rows,proof=suite(("02","03","04","05","06","07","08"))
    names,_=inventory()
    result={"canonical_count":len(names),"approved_fingerprint":EXPECTED,"source_and_prompt_proof":proof,"prior_inventory":rows,"application_scopes_before":app_state()}
    write_json(D07/"preflight.json",result)
    print(json.dumps(proof,indent=2))

