"""Local Word authoring helpers shared by the D04 and D05 documentation builders."""

import importlib.util
import posixpath
import re
import sys
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.oxml.ns import qn
from lxml import etree

DOCS = Path(__file__).resolve().parents[1]
ROOT = DOCS.parents[1]
D02 = DOCS / "02-architecture"
D03 = DOCS / "04-phase-specification"
sys.path.insert(0, str(D02))
spec = importlib.util.spec_from_file_location("enterprise_word_helpers", D02 / "build.py")
word = importlib.util.module_from_spec(spec)
spec.loader.exec_module(word)
EXPECTED = word.EXPECTED

SECRET_PATTERNS = {
    "private key": r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----",
    "provider token": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[A-Z0-9]{16}|xox[baprs]-[A-Za-z0-9-]{15,})\b",
    "credential value": r"\b(?:Authorization:\s*Bearer|client_secret\s*[:=]|password\s*[:=])\s*[\w./+=-]{8,}",
    "private remote": r"https://github\.com/[A-Za-z0-9_.-]+/(?:sdlc-101-rerun|customer-api-sandbox)\b",
    "personal path": r"(?:[A-Z]:[\\/]+Users[\\/]+|/home/)[\w.-]+",
    "workstation repo path": r"[A-Z]:[\\/]agent-AI-workspace\b",
    "named Jira tenant": r"https://[A-Za-z0-9-]+\.atlassian\.net\b",
}


def utf(path):
    return path.read_bytes().decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")


def digest(data):
    return sha256(data).hexdigest()


def inventory():
    names = sorted(
        [p.relative_to(ROOT).as_posix() for d in (".github","harness","configuration","tests","examples")
         for p in (ROOT/d).rglob("*") if p.is_file()] + [".gitignore","AGENTS.md","README.md"]
    )
    values = {n: digest((ROOT/n).read_bytes()) for n in names}
    digest_value = digest(b"\0".join(n.encode() + b"\0" + (utf(ROOT/n).rstrip("\n")+"\n").encode() for n in names))
    for baseline in (D02, D03):
        previous = {l.split("\t")[0]: l.split("\t")[1] for l in
                    (baseline/"baseline-manifest.tsv").read_text(encoding="utf-8").splitlines()[1:]}
        added, deleted = sorted(values.keys()-previous), sorted(previous.keys()-values)
        changed = sorted(n for n in values.keys() & previous if previous[n]!=values[n])
        if added or deleted or changed:
            raise ValueError(f"Baseline differs from {baseline.name}: added={added}, deleted={deleted}, modified={changed}")
    assert len(names)==112 and digest_value==EXPECTED, digest_value
    return names,values


def sensitive(text):
    return [name for name, pattern in SECRET_PATTERNS.items() if re.search(pattern,text,re.I)]


def document(title,stage,heading_list,subtitle):
    word.TITLE=title
    doc=Document()
    word.setup(doc)
    doc.core_properties.subject=f"SDLC Harness approved {stage} documentation"
    for run in doc.sections[0].header.paragraphs[0].runs:
        if "ENTERPRISE ARCHITECTURE" in run.text:
            run.text=run.text.replace("ENTERPRISE ARCHITECTURE","IMPLEMENTATION REFERENCE" if stage=="D04" else "RECONSTRUCTION PLAYBOOK")
    for run in doc.sections[0].footer.paragraphs[0].runs:
        if "D02" in run.text:
            run.text=run.text.replace("D02",stage)
    p=word.block(doc,"ENTERPRISE SDLC HARNESS","Subtitle",internal=False)
    p.paragraph_format.space_before=word.Pt(96)
    word.block(doc,title,"Title",internal=False)
    word.block(doc,subtitle,"Subtitle",internal=False)
    doc.add_page_break()
    word.block(doc,"Document control","Title",internal=False)
    word.table(doc,[["Item","Value"],["Stage",stage],["Version","1.0"],["Date","9 December 2026"],
                    ["Approved baseline",f"112 canonical paths, normalized SHA-256 {EXPECTED}"],
                    ["Handling","For authorised organisation-managed use. Source provenance and evidence scope are recorded."],
                    ["D02/D03 user acceptance","User manually reviewed both Word documents and authorised D04 and D05. Automated visual checks remain open."]],
               "Document control")
    word.table(doc,[["Version","Date","Change"],["1.0","9 December 2026","Initial delivery against the approved canonical package."]],"Version history")
    doc.add_page_break()
    word.block(doc,"Contents","Title",internal=False)
    p=doc.add_paragraph()
    word.field(p,r'TOC \o "1-1" \h \z',None)
    word.field_boundary(p,"separate")
    for i,t in enumerate(heading_list,1):
        p=doc.add_paragraph(style="TOC 1")
        word.reference(p,f"chapter{i:03d}",f"{i:03d}  {t}")
    word.field_boundary(doc.paragraphs[-1],"end")
    doc.add_page_break()
    return doc


def chapter(doc,index,title):
    h=doc.add_heading(f"{index:03d}  {title}",1)
    word.bookmark(h,f"chapter{index:03d}",index)


def content(doc,text):
    for line in text.splitlines():
        if line.strip():
            doc.add_paragraph(line)


def literal(doc,text,anchor,index):
    # One native paragraph per listing, with soft line breaks and preserved spaces.
    p=doc.add_paragraph(style="Source Code")
    p.paragraph_format.keep_together=False
    p.paragraph_format.widow_control=False
    p.paragraph_format.keep_with_next=False
    run=p.add_run(text)
    run._r.get_or_add_rPr().append(word.element("noProof"))
    p._p.get_or_add_pPr().append(word.element("shd",fill="F1F5F8"))
    word.bookmark(p,anchor,index)
    return p


def linked_rows(doc,headers,entries,title,widths=None):
    # A selected first-column text links to its source or prompt bookmark.
    word.table(doc,[headers]+[values for values,anchor in entries],title,widths)
    for row,(values,anchor) in zip(doc.tables[-1].rows[1:], entries):
        if anchor:
            p=row.cells[0].paragraphs[0]
            p.clear()
            word.reference(p,anchor,values[0])


def inspect_doc(path,expected_chapters,figures):
    doc=Document(path)
    xml=doc.element
    assert len([p for p in doc.paragraphs if p.style.name=="Heading 1"])==expected_chapters
    assert len(doc.inline_shapes)==figures
    assert len(doc.tables)==len(word.TABLES)
    names={n.get(qn("w:name")) for n in xml.xpath(".//w:bookmarkStart")}
    assert len(names)==len(xml.xpath(".//w:bookmarkStart"))
    refs={n.get(qn("w:anchor")) for n in xml.xpath(".//w:hyperlink")}
    assert refs<=names and None not in refs
    assert any("TOC" in n.text for n in xml.xpath(".//w:instrText") if n.text)
    assert any("PAGE" in n.text for n in doc.sections[0].footer._element.xpath(".//w:instrText") if n.text)
    for s in doc.sections:
        assert abs(s.page_width.cm-21)<.02 and abs(s.page_height.cm-29.7)<.02
        width=s.page_width-s.left_margin-s.right_margin
        assert all(im.width <= width for im in doc.inline_shapes)
        assert all(sum(c.width for c in t.columns)<=width+1270 for t in doc.tables)
    with ZipFile(path) as z:
        assert z.testzip() is None
        members=set(z.namelist())
        assert len([n for n in members if n.startswith("word/media/")])==figures
        assert not any(n.startswith(("word/embeddings/","word/comments")) or "vbaProject" in n for n in members)
        for f in (n for n in members if n.endswith(".rels")):
            base=posixpath.dirname(posixpath.dirname(f))
            for node in etree.fromstring(z.read(f)):
                assert node.get("TargetMode")!="External"
                target=node.get("Target")
                actual=target[1:] if target.startswith("/") else posixpath.normpath(posixpath.join(base,target))
                assert actual in members,actual
    text="\n".join(n.text for n in xml.xpath(".//w:t") if n.text)
    found=sensitive(text)
    assert not found,found
    return doc


def anchored_text(doc,prefix):
    items={}
    for p in doc.paragraphs:
        for e in p._p.xpath("./w:bookmarkStart"):
            n=e.get(qn("w:name"))
            if n.startswith(prefix):
                assert n not in items and p.style.name=="Source Code", n
                items[n]=p.text
    return items

