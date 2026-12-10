"""Build D02B, D06A or D06B locally, verify stage order and audit Word contents."""

import argparse
import json
import re
import sys
from pathlib import Path
from textwrap import wrap

DOCS=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(DOCS/"07-implementation-reference"))
from document_tools import (D02,D03,EXPECTED,ROOT,anchored_text,chapter,content,digest,document,
                            inspect_doc,inventory,literal,utf,word)
from diagram_layout import PALETTE,W,arrow,draw_note,font,frame,label,sequence

TASKS={
 "D02B":("03-architecture-comparison","comparison.md","03-Harness-Agent-versus-Traditional-Individual-SDLC-Agents.docx","Harness Agent versus Traditional Individual SDLC Agents",35,16),
 "D06A":("05-deployment-guide","deployment.md","05-Enterprise-Deployment-and-Configuration-Guide.docx","Enterprise Deployment and Configuration Guide",49,11),
 "D06B":("06-developer-manual","manual.md","06-Beginner-Friendly-Developer-User-Manual.docx","Beginner-Friendly Developer User Manual",50,5),
}
D04=DOCS/"07-implementation-reference"
D05=DOCS/"08-reconstruction-playbook"


def baseline():
    names,hashes=inventory()
    m=json.loads((D04/"source-manifest.json").read_text(encoding="utf-8"))
    assert len(m)==119 and len({r["path"] for r in m})==119
    assert {r["path"] for r in m if r["scope"]=="canonical"}==set(names)
    for r in m:
        assert digest((ROOT/r["path"]).read_bytes())==r["raw"],r["path"]
    ids={p.stem for p in (D05/"prompts").glob("*.md")}
    assert ids=={"RM00"}|{f"R{i:02d}" for i in range(21)}|{f"RP{i:02d}" for i in range(1,19)}|{f"RX{i:02d}" for i in range(1,23)}
    for folder,audit,key,file in [
        (D04,"D04-gate.json","docx_sha256","07-Implementation-and-Source-Code-Reference.docx"),
        (D05,"D05-validation.json","sha256","08-Independent-Agent-Reconstruction-Prompt-Playbook.docx"),
    ]:
        gate=json.loads((folder/audit).read_text(encoding="utf-8"))
        assert gate[key]==digest((folder/file).read_bytes()),folder
        assert gate["baseline_sha256"]==EXPECTED,folder
    return names,hashes


def require_prior(stage):
    for prev in {"D02B":[],"D06A":["D02B"],"D06B":["D02B","D06A"]}[stage]:
        folder,_,file,_,_,_=TASKS[prev]
        base=DOCS/folder
        data=json.loads((base/"acceptance.json").read_text(encoding="utf-8"))
        assert data["stage"]==prev and data["acceptance"]=="PASS (visual validation pending)"
        assert data["sha256"]==digest((base/file).read_bytes())


def box(draw,title,x,y,w,h,kind):
    fill,border=PALETTE[kind]
    draw.rounded_rectangle((x-w//2,y-h//2,x+w//2,y+h//2),15,fill=fill,outline=border,width=4)
    lines=wrap(title,width=33 if w<600 else 77,break_long_words=False)
    for n,t in enumerate(lines):
        sz=28
        while sz>17 and draw.textlength(t,font=font(sz,n==0))>w-24:
            sz-=1
        label(draw,x,y+33*(n-(len(lines)-1)/2),t,sz,n==0)


def render_flow(spec):
    steps=spec["flow"]
    im,d=frame(spec,270+len(steps)*128)
    for i,t in enumerate(steps):
        y=156+i*128
        box(d,t,900,y,1300,79,["control","data","tool","human"][i%4])
        if i<len(steps)-1:
            arrow(d,(900,y+41),(900,y+87))
    draw_note(d,spec,im.height-79)
    return im


def render_cols(spec):
    cols=spec["columns"]
    num=max(len(c) for c in cols)
    im,d=frame(spec,220+num*153)
    for i,column in enumerate(cols):
        x=313+i*587
        for j,t in enumerate(column):
            y=153+j*153
            box(d,t,x,y,535,93,["data","tool","control"][i%3] if j==0 else "data")
            if j<len(column)-1:
                arrow(d,(x,y+49),(x,y+104))
    draw_note(d,spec,im.height-90)
    return im


def pictures(folder,specs):
    out=folder/"figures"
    out.mkdir(exist_ok=True)
    paths={}
    for key,fig in specs.items():
        img=sequence(fig) if "lanes" in fig else render_cols(fig) if "columns" in fig else render_flow(fig)
        path=out/f"{key}.png"
        img.save(path,dpi=(300,300),optimize=True)
        paths[key]=path
    return paths


def lead(doc,text,chapter_map):
    p=doc.add_paragraph()
    for i,part in enumerate(re.split(r"(?i)\b(chapter \d{1,2})(?!\d)",text)):
        if i%2 and int(part.split()[-1]) in chapter_map:
            word.reference(p,f"chapter{int(part.split()[-1]):03d}",part)
        else:
            p.add_run(part)
    return p


def compile_body(doc,sections,tables,specs,images,sources,blocks,prompts):
    embedded={}
    used_prompts={}
    cited=set()
    chapter_map={int(n) for n,title,body in sections}
    for n,title,body in sections:
        chapter(doc,int(n),title)
        for line in body.splitlines():
            if not line.strip():
                continue
            if line.startswith("### "):
                doc.add_heading(line[4:],2)
            elif line.startswith("@figure "):
                key=line[8:]
                word.add_figure(doc,key,images,specs)
            elif line.startswith("@table "):
                key=line[7:]
                t=tables[key]
                word.table(doc,t["rows"] if isinstance(t,dict) else t,t.get("title",key.replace("-"," ").capitalize()) if isinstance(t,dict) else key.replace("-"," ").capitalize(),
                           t.get("widths") if isinstance(t,dict) else None)
            elif line.startswith("@block "):
                key=line[7:]
                item=blocks[key]
                value=item["text"] if isinstance(item,dict) else item
                if isinstance(item,dict) and item.get("label"):
                    lead(doc,item["label"],chapter_map)
                anchor=f"copy{len(embedded)+1:03d}"
                literal(doc,value,anchor,15000+len(embedded))
                embedded[anchor]=value
            elif line.startswith("@prompt "):
                key=line[8:]
                p=prompts[key]
                doc.add_heading(p["title"],2)
                for lbl,k in [("Purpose and when to use","purpose"),("Required context","context"),("Entry point","entry")]:
                    lead(doc,lbl+"  "+p[k],chapter_map)
                anchor=f"prompt{key}"
                literal(doc,p["text"],anchor,16000+len(used_prompts))
                used_prompts[anchor]=p["text"]
                for lbl,k in [("Expected behavior and output","output"),("Restrictions","restriction"),("Next action","next")]:
                    lead(doc,lbl+"  "+p[k],chapter_map)
            elif line.startswith("@excerpt "):
                path,loc=line[9:].split("|",1)
                word.excerpt(doc,path,loc,1,"This source block describes the canonical procedure. Tool access and authorization require independent evidence.")
                cited.add(path)
            elif line=="@refs":
                for ref,note in sources.items():
                    lead(doc,note+"  "+ref,chapter_map)
                    cited.add(ref)
            else:
                lead(doc,line,chapter_map)
    return embedded,used_prompts,cited


def verify_stage(stage,folder,path,doc,sections,embedded,prompts,cited):
    assert len(sections)==TASKS[stage][4]
    assert len(doc.inline_shapes)==TASKS[stage][5]
    assert anchored_text(doc,"copy")==embedded
    assert anchored_text(doc,"prompt")==prompts
    assert all("\n".join(utf(ROOT/p).splitlines()[n-1:e])==source and any(v.text==source for v in doc.paragraphs)
               for p,n,e,source in word.EXCERPTS)
    if stage=="D02B":
        rows=json.loads((folder/"tables.json").read_text(encoding="utf-8"))["dimensions"][1:]
        assert len(rows)==39 and len({r[0] for r in rows})==39 and all(len(r)==5 and all(x.strip() for x in r) for r in rows)
    if stage=="D06B":
        assert len(prompts)==23
    result={
      "stage":stage,"acceptance":"PASS (visual validation pending)","baseline_sha256":EXPECTED,
      "word_file":path.name,"sha256":digest(path.read_bytes()),"chapters":len(sections),"figures":len(doc.inline_shapes),
      "tables":len(doc.tables),"copy_blocks":len(embedded),"developer_prompts":len(prompts),
      "source_refs":sorted(cited),"source_reference_count":len(cited),"excerpts":len(word.EXCERPTS),
      "visual":"Pending approved document renderer","security":"No matched credential/private environment patterns, external relationships or embedded objects",
    }
    if stage=="D02B":result["dimensions"]=39
    if stage=="D06B":
        data=json.loads((folder/"tables.json").read_text(encoding="utf-8"))
        result.update(phases=len(data["phase-index"]["rows"])-1,artifacts=len(data["artifact-index"]["rows"])-1,
                      screenshot_placeholders=len(data["captures"]["rows"])-1,screenshots=0)
        assert result["phases"]==18 and result["artifacts"]==17 and result["screenshot_placeholders"]==16
    return result


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("stage",choices=list(TASKS))
    stage=cli.parse_args().stage
    original=baseline()
    require_prior(stage)
    location,md,file,title,count,nfig=TASKS[stage]
    folder=DOCS/location
    source=(folder/md).read_text(encoding="utf-8")
    sections=re.findall(r"(?ms)^## (\d{2}) (.+?)\n(.*?)(?=^## \d{2} |\Z)",source)
    assert [int(n) for n,t,b in sections]==list(range(1,count+1))
    def data(name):
        p=folder/f"{name}.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    specs=data("diagrams")
    doc=document(title,stage,[t for n,t,b in sections],"Approved declarative SDLC harness · Enterprise documentation")
    for p in doc.sections[0].header.paragraphs:
        for r in p.runs:
            if "RECONSTRUCTION PLAYBOOK" in r.text:
                r.text=r.text.replace("RECONSTRUCTION PLAYBOOK",{"D02B":"ARCHITECTURE COMPARISON","D06A":"DEPLOYMENT GUIDE","D06B":"DEVELOPER USER MANUAL"}[stage])
    embedded,prompts,cited=compile_body(doc,sections,data("tables"),specs,pictures(folder,specs),data("references"),data("blocks"),data("prompts"))
    path=folder/file
    doc.save(path)
    opened=inspect_doc(path,count,nfig)
    result=verify_stage(stage,folder,path,opened,sections,embedded,prompts,cited)
    assert baseline()==original
    (folder/"acceptance.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps({k:v for k,v in result.items() if k!="source_refs"},indent=2))


if __name__=="__main__":
    main()

