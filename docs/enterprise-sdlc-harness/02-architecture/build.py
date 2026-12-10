"""Build the controlled D02 architecture document from canonical source and Markdown."""

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor
from PIL import Image

from diagram_layout import render

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
EXPECTED = "8ae74f34ffcbd2f4ef6e3083edd27552d9ea83dfe338ff85c7b6900edf96a8d9"
TITLE = "Enterprise Architecture and Design"
OUTPUT = OUT / "02-Enterprise-Architecture-and-Design.docx"
CORPUS = ("architecture.md", "state-governance-and-operations.md")
EXCERPTS = []
SOURCE_PATHS = set()
NAV_REFS = []
FIGURES = []
TABLES = []
HEADINGS = []
INK = "15334C"
ACCENT = "286181"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def approved_manifest():
    groups = [ROOT / g for g in (".github", "harness", "configuration", "tests", "examples")]
    items = [p.relative_to(ROOT).as_posix() for g in groups for p in g.rglob("*") if p.is_file()]
    paths = sorted(items + [".gitignore", "AGENTS.md", "README.md"])
    fields = [p.encode() + b"\0" + (read(p).rstrip("\n") + "\n").encode() for p in paths]
    digest = sha256(b"\0".join(fields)).hexdigest()
    if len(paths) != 112 or digest != EXPECTED:
        raise SystemExit(f"Baseline changed. Observed {len(paths)} files, SHA-256 {digest}")
    manifest = ["relative_path\traw_bytes_sha256\tbytes"]
    for path in paths:
        data = (ROOT / path).read_bytes()
        manifest.append(f"{path}\t{sha256(data).hexdigest()}\t{len(data)}")
    recorded = "\n".join(manifest) + "\n"
    (OUT / "baseline-manifest.tsv").write_text(recorded, encoding="utf-8", newline="\n")
    return paths


def table_rows(text):
    return [[v.strip() for v in row.strip().strip("|").split("|")]
            for row in text.splitlines() if row.startswith("|") and not re.match(r"^\|\s*[:-]+", row)]


def part(text, section):
    return text.partition(f"\n## {section}\n")[2].partition("\n## ")[0].strip()


def clean(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = text.replace(chr(96), "")
    return " ".join(text.split())


def element(tag, **attrs):
    node = OxmlElement(f"w:{tag}")
    for k, v in attrs.items():
        node.set(qn(f"w:{k}"), str(v))
    return node


def text_run(value):
    r = element("r")
    t = element("t")
    t.set(qn("xml:space"), "preserve")
    t.text = value
    r.append(t)
    return r


def reference(paragraph, anchor, label):
    h = element("hyperlink", anchor=anchor, history="1")
    run = text_run(label)
    prop = element("rPr")
    prop.append(element("rStyle", val="Hyperlink"))
    run.insert(0, prop)
    h.append(run)
    paragraph._p.append(h)
    NAV_REFS.append(anchor)


def bookmark(paragraph, name, ix):
    paragraph._p.insert(1 if paragraph._p.pPr is not None else 0, element("bookmarkStart", id=ix, name=name))
    paragraph._p.append(element("bookmarkEnd", id=ix))


def field(paragraph, instruction, cached):
    paragraph._p.append(element("r"))
    paragraph._p[-1].append(element("fldChar", fldCharType="begin", dirty="true"))
    r = element("r")
    s = element("instrText")
    s.set(qn("xml:space"), "preserve")
    s.text = f" {instruction} "
    r.append(s)
    paragraph._p.append(r)
    if cached is not None:
        field_boundary(paragraph, "separate")
        paragraph._p.append(text_run(cached))
        field_boundary(paragraph, "end")


def field_boundary(paragraph, kind):
    r = element("r")
    r.append(element("fldChar", fldCharType=kind))
    paragraph._p.append(r)


def setup(doc):
    sec = doc.sections[0]
    sec.page_width = Cm(21)
    sec.page_height = Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(1.82)
    sec.top_margin = Cm(1.94)
    sec.bottom_margin = Cm(1.8)
    sec.header_distance = sec.footer_distance = Cm(0.8)
    sec.different_first_page_header_footer = True
    props = doc.core_properties
    props.title = TITLE
    props.subject = "D02 architecture baseline for the SDLC Harness AI Agent"
    props.author = "Enterprise Architecture Documentation"
    props.last_modified_by = "Enterprise Architecture Documentation"
    props.comments = ""
    props.keywords = "SDLC, Copilot, declarative harness, architecture"
    style_specs = {
        "Normal": ("Segoe UI", 10.5, INK),
        "Title": ("Segoe UI", 33, INK),
        "Subtitle": ("Segoe UI", 16, ACCENT),
        "Heading 1": ("Segoe UI", 20, INK),
        "Heading 2": ("Segoe UI", 13, ACCENT),
        "Caption": ("Segoe UI", 9, ACCENT),
        "Source": ("Segoe UI", 9, ACCENT),
        "Source Code": ("Consolas", 8.5, INK),
        "TOC 1": ("Segoe UI", 10.5, INK),
        "Cell": ("Segoe UI", 9.25, INK),
    }
    for name, (face, points, color) in style_specs.items():
        if name not in doc.styles:
            doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style = doc.styles[name]
        style.font.name = face
        style.font.size = Pt(points)
        style.font.color.rgb = RGBColor.from_string(color)
        fmt = style.paragraph_format
        fmt.space_before = Pt(0)
        fmt.space_after = Pt(7)
        fmt.line_spacing = 1.13
    for name in ("Title", "Heading 1", "Subtitle"):
        ppr = doc.styles[name].element.get_or_add_pPr()
        for borders in ppr.xpath("./w:pBdr"):
            ppr.remove(borders)
    for name in ("Heading 1", "Heading 2"):
        style = doc.styles[name]
        style.font.bold = True
        style.paragraph_format.space_before = Pt(15 if name == "Heading 1" else 10)
        style.paragraph_format.keep_with_next = True
    for name in ("Cell", "TOC 1", "Source Code"):
        doc.styles[name].paragraph_format.space_after = Pt(4 if name != "Source Code" else 0)
    if "Hyperlink" not in doc.styles:
        h = doc.styles.add_style("Hyperlink", WD_STYLE_TYPE.CHARACTER)
        h.font.color.rgb = RGBColor.from_string(ACCENT)
        h.font.underline = True
    doc.settings.element.append(element("updateFields", val="true"))
    hp = sec.header.paragraphs[0]
    run = hp.add_run("ENTERPRISE ARCHITECTURE   /   SDLC HARNESS AI AGENT")
    run.bold = True
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor.from_string(ACCENT)
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp.add_run("D02  |  1.0  |  Page ").font.size = Pt(8)
    field(fp, "PAGE", "1")


def block(doc, text, style=None, internal=True):
    p = doc.add_paragraph(style=style)
    pieces = re.split(r"(?i)\b(chapters? \d{1,2})(?!\d)", text) if internal else [text]
    for idx, piece in enumerate(pieces):
        if idx % 2:
            target = int(piece.split()[-1])
            reference(p, f"chapter{target:02d}", piece)
        elif piece:
            p.add_run(piece)
    return p


def caption(doc, family, number, title, keep=False):
    p = block(doc, f"{family} {number}. {title}", "Caption", internal=False)
    p.paragraph_format.keep_with_next = keep
    key = f"{family.lower()}{number:02d}"
    bookmark(p, key, 1000+number if family == "Figure" else 2000+number)
    return p


def table(doc, rows, title=None, fractions=None):
    n = len(rows[0])
    assert all(len(row) == n for row in rows), rows[0]
    if title:
        TABLES.append(title)
        caption(doc, "Table", len(TABLES), title, keep=True)
    t = doc.add_table(rows=0, cols=n)
    t.autofit = False
    t.style = "Table Grid"
    fractions = fractions or {2:[.28,.72],3:[.27,.39,.34],4:[.17,.31,.31,.21]}.get(n,[1/n]*n)
    widths = [Cm(17.36 * f) for f in fractions]
    for col, width in zip(t.columns, widths):
        col.width = width
    for idx, row in enumerate(rows):
        tr = t.add_row()
        props = tr._tr.get_or_add_trPr()
        props.append(element("cantSplit"))
        if idx == 0:
            props.append(element("tblHeader", val="true"))
        for j, (cell, value) in enumerate(zip(tr.cells, row)):
            cell.width = widths[j]
            p = cell.paragraphs[0]
            p.style = "Cell"
            p.paragraph_format.keep_with_next = idx == 0
            run = p.add_run(clean(value))
            cell.vertical_alignment = 1
            if idx == 0:
                run.bold = True
                run.font.color.rgb = RGBColor.from_string("FFFFFF")
            shading = "234862" if idx == 0 else ("EDF4F8" if idx % 2 == 0 else "FFFFFF")
            cell._tc.get_or_add_tcPr().append(element("shd", fill=shading))
    doc.add_paragraph().paragraph_format.space_after = Pt(1)


def cite(doc, path, title="Canonical source"):
    if not (ROOT / path).is_file():
        raise ValueError(f"Missing provenance path {path}")
    SOURCE_PATHS.add(path)
    p = block(doc, f"{title}  {path}", "Source", internal=False)
    p.paragraph_format.keep_with_next = title.startswith("Source excerpt")
    return p


def excerpt(doc, path, start, count, explanation):
    lines = read(path).splitlines()
    origins = [i for i, line in enumerate(lines) if line.startswith(start)]
    if len(origins) != 1:
        raise ValueError(f"Ambiguous excerpt locator {path}: {start!r} {origins}")
    n = origins[0]
    content = "\n".join(lines[n:n+count])
    EXCERPTS.append((path, n+1, n+count, content))
    cite(doc, path, f"Source excerpt, lines {n+1}–{n+count}")
    p = block(doc, content, "Source Code", internal=False)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_together = False
    p._p.get_or_add_pPr().append(element("shd", fill="F1F5F8"))
    block(doc, explanation)


def add_figure(doc, key, diagram_files, diagram_specs):
    if key in FIGURES:
        raise ValueError(key)
    FIGURES.append(key)
    path = diagram_files[key]
    spec = diagram_specs[key]
    with Image.open(path) as im:
        w, h = im.size
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run()
    obj = run.add_picture(str(path), width=Cm(min(17.25, 18*w/h)))
    obj._inline.docPr.set("descr", spec["title"] + ". " + spec["note"])
    caption(doc, "Figure", len(FIGURES), spec["title"])


def front(doc, headings):
    p = block(doc, "DESIGN DOCUMENT  /  ENTERPRISE SDLC HARNESS", "Subtitle", internal=False)
    p.paragraph_format.space_before = Pt(96)
    block(doc, TITLE, "Title", internal=False)
    block(doc, "SDLC Harness AI Agent", "Subtitle", internal=False)
    block(doc, "Implementation baseline, trust boundaries and operational evidence", internal=False)
    doc.add_page_break()
    block(doc, "Document control", "Title", internal=False)
    table(doc, [
        ["Field", "Value"], ["Deliverable", "D02 Enterprise Architecture and Design"],
        ["Version", "1.0"], ["Date", "9 December 2026"],
        ["Status", "D02 completed for architecture review"],
        ["Audience", "Enterprise, solution, AI and security architects, senior developers and technical leadership"],
        ["Classification", "For organisation-approved internal review"],
        ["Package baseline", "112 canonical files. Normalized SHA-256 " + EXPECTED],
        ["Git provenance", "Package Git metadata unavailable"],
    ], "Document control")
    table(doc, [["Version", "Date", "Change"], ["1.0", "9 December 2026", "Initial D02 architecture against the approved D01 package."]], "Version history")
    block(doc, "Use the table of contents to navigate the architecture. Chapter 47 maps architecture to implementation and validation.", internal=True)
    doc.add_page_break()
    block(doc, "Contents", "Title", internal=False)
    p = doc.add_paragraph()
    field(p, r'TOC \o "1-1" \h \z \u', None)
    field_boundary(p, "separate")
    for number, heading in headings:
        row = doc.add_paragraph(style="TOC 1")
        reference(row, f"chapter{number}", f"{number}  {heading}")
    field_boundary(doc.paragraphs[-1], "end")
    doc.add_page_break()


def add_labeled(doc, label, content):
    if content:
        p = doc.add_paragraph()
        p.add_run(f"{label}  ").bold = True
        p.add_run(clean(content))


def catalog(doc, key, manifest):
    if key == "tree":
        table(doc, [["Canonical path", "Layer"]] + [
            [p, "/".join(p.split("/")[:2]) if p.startswith((".github/", "harness/")) else p.split("/")[0] if "/" in p else "Package root"]
            for p in manifest], "Complete baseline directory and file inventory", [.68,.32])
    elif key in {"agents", "skills"}:
        pat = r"\.github/agents/(?!sdlc-orchestrator)[^/]+\.agent\.md" if key == "agents" else r"\.github/skills/[^/]+/SKILL\.md"
        for p in (p for p in manifest if re.fullmatch(pat, p)):
            s = read(p)
            title = re.search(r"^# (.+)$", s, re.M)[1]
            doc.add_heading(title, 2)
            cite(doc, p)
            if key == "agents":
                fields = [("Responsibility", "Role and responsibilities"), ("Receives", "Input contract"),
                          ("Returns", "Output contract"), ("Skill dependencies", "Required skills"), ("Runtime tools", "Permitted tools"),
                          ("Boundary and failure", "Restrictions"), ("Exit and escalation", "Completion and handoff")]
            else:
                fields = [("Responsibility", "Purpose"), ("Activation", "Trigger conditions"), ("Receives", "Required inputs"),
                          ("Dependency or tool", "Required tools"), ("Returns", "Expected outputs"), ("Failure decision", "Failure handling")]
            for label, field_name in fields:
                add_labeled(doc, label, part(s, field_name))
    elif key in {"prompts", "instructions"}:
        if key == "prompts":
            selected = [p for p in manifest if "/prompts/" in p]
        else:
            selected = [p for p in manifest if ".instructions.md" in p or p == ".github/copilot-instructions.md"]
        for p in selected:
            s = read(p)
            doc.add_heading(Path(p).name, 2)
            cite(doc, p)
            filter_line = next((v for v in s.splitlines() if v.startswith("applyTo:")), "")
            if filter_line:
                add_labeled(doc, "Matching pattern", filter_line.split(":",1)[1].strip())
            body = s.split("\n# ", 1)[-1] if "\n# " in s else s.lstrip("# ")
            paragraphs = [v for v in body.split("\n\n")[1:] if v.strip() and not v.startswith("#")]
            first = paragraphs[0] if paragraphs else body
            add_labeled(doc, "Canonical instruction", first)
    elif key == "phases":
        t = table_rows(read("harness/workflows/sdlc.md"))
        assert len(t) == 19
        cite(doc, "harness/workflows/sdlc.md")
        table(doc, t, "Canonical phase entry, action and exit gates", [.18,.20,.31,.31])
    elif key == "artifacts":
        t = table_rows(read("harness/templates/README.md"))
        assert len(t) == 18
        cite(doc, "harness/templates/README.md")
        table(doc, t, "Numbered run artifacts and their template names", [.55,.45])
    elif key in {"trace", "remediation"}:
        filename = "traceability.md" if key == "trace" else "remediation-register.md"
        t = table_rows((OUT / filename).read_text(encoding="utf-8"))
        if key == "trace":
            for row in t[1:]:
                SOURCE_PATHS.update(p.strip() for p in row[1].split(",") if (ROOT / p.strip()).is_file())
        table(doc, t, "Architecture and validation traceability" if key == "trace" else "D01 remediation register",
              [.15,.38,.28,.19] if key == "trace" else [.12,.34,.54])
    else:
        raise ValueError(f"Unknown catalog {key}")


def compile_body(doc, source, manifests, images, specs):
    lines = source.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("## "):
            n, title = line[3:].split(" ",1)
            heading = doc.add_heading(f"{n}  {title}", 1)
            bookmark(heading, f"chapter{n}", int(n))
            HEADINGS.append((n, title))
        elif line.startswith("@figure "):
            add_figure(doc, line[8:], images, specs)
        elif line.startswith("@source "):
            cite(doc, line[8:])
        elif line.startswith("@excerpt "):
            p, start, count, explanation = line[9:].split("|",3)
            start = start.replace("~", "|")
            excerpt(doc, p, start, int(count), explanation)
        elif line.startswith("@catalog "):
            catalog(doc, line[9:], manifests)
        elif line.startswith("|"):
            start = i
            while i+1 < len(lines) and lines[i+1].lstrip().startswith("|"):
                i += 1
            table(doc, table_rows("\n".join(lines[start:i+1])), f"{HEADINGS[-1][1]} reference")
        elif line and not line.startswith("# "):
            block(doc, line)
        i += 1


def validate(doc, expected_headings, spec):
    assert HEADINGS == expected_headings and len(HEADINGS) == 48
    assert len(FIGURES) == 20 and set(FIGURES) == set(spec)
    reopened = Document(OUTPUT)
    assert len(reopened.tables) == len(TABLES)
    assert len(reopened.inline_shapes) == 20
    xml = reopened.element
    anchors = {b.get(qn("w:name")) for b in xml.xpath(".//w:bookmarkStart")}
    assert set(NAV_REFS) <= anchors
    assert [p.text for p in reopened.paragraphs if p.style.name == "Source Code"] == [v[3] for v in EXCERPTS]
    assert any("TOC" in node.text for node in xml.xpath(".//w:instrText") if node.text)
    assert all(s.page_width.cm > 20.9 and s.page_width.cm < 21.1 and 29.6 < s.page_height.cm < 29.8 for s in reopened.sections)
    checks = {
        "private key": r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----",
        "common token": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[A-Z0-9]{16}|xox[baprs]-[A-Za-z0-9-]{15,})\b",
        "credential header": r"\b(?:Authorization:\s*Bearer|client_secret\s*[:=]|password\s*[:=])\s*[\w./+=-]{8,}",
        "private remote": r"github\.com/[a-z0-9_.-]+/(?:sdlc-101-rerun|customer-api-sandbox)\b",
        "local personal path": r"(?:C:[\\/]+Users[\\/]+|/home/)[\w.-]+",
    }
    sample = "\n".join(e.text for e in xml.xpath(".//w:t") if e.text)
    for name, pattern in checks.items():
        assert not re.search(pattern, sample, re.I), name
    with ZipFile(OUTPUT) as z:
        assert z.testzip() is None
        assert {"[Content_Types].xml", "word/document.xml", "word/styles.xml"} <= set(z.namelist())
        assert len([n for n in z.namelist() if n.startswith("word/media/")]) == 20
        assert not any(n.startswith(("word/embeddings/", "word/comments")) or "vbaProject" in n for n in z.namelist())
        for name in (n for n in z.namelist() if n.endswith(".rels")):
            assert b'TargetMode="External"' not in z.read(name), name
    audit = {
        "baseline": EXPECTED, "chapters": len(HEADINGS), "figures": len(FIGURES),
        "tables": len(TABLES), "internal_links_checked": len(NAV_REFS), "source_paths_substantively_referenced": sorted(SOURCE_PATHS),
        "source_excerpts": [{"path":p, "first":a, "last":b} for p,a,b,c in EXCERPTS],
        "docx_sha256": sha256(OUTPUT.read_bytes()).hexdigest(),
        "docx_bytes": OUTPUT.stat().st_size, "security_patterns_checked": list(checks),
    }
    (OUT / "structural-audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k:v for k,v in audit.items() if not isinstance(v,list)}, indent=2))
    print("Substantive source references",len(SOURCE_PATHS),"Exact excerpts",len(EXCERPTS))
    return audit


def main():
    manifest = approved_manifest()
    source = "\n".join((OUT / part).read_text(encoding="utf-8") for part in CORPUS)
    headings = re.findall(r"^## (\d{2}) (.+)$", source, re.M)
    assert [int(n) for n,title in headings] == list(range(1,49))
    spec = json.loads((OUT / "diagrams.json").read_text(encoding="utf-8"))
    state = read("harness/workflows/state.md")
    transitions = [(a,b.strip()) for a,bs in re.findall(r"^\| ([A-Z_]+) \| ([A-Z_, ]+) \|",state,re.M) for b in bs.split(",")]
    assert set(transitions) == set(re.findall(r"^\s+([A-Z_]+) --> ([A-Z_]+)$",state,re.M)) and len(transitions) == 16
    phases = [row[0] for row in table_rows(read("harness/workflows/sdlc.md"))[1:]]
    images = render(spec, OUT / "figures", transitions, phases)
    doc = Document()
    setup(doc)
    front(doc, headings)
    compile_body(doc, source, manifest, images, spec)
    doc.save(OUTPUT)
    validate(doc, headings, spec)


if __name__ == "__main__":
    main()

