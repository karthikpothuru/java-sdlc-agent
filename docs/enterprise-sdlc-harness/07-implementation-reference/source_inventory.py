"""Canonical source inventory, dependency audit and exact Word listing verification."""

from collections import Counter, deque
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from urllib.parse import unquote
import posixpath
import re

from document_tools import ROOT, anchored_text, digest, sensitive, utf, word

COMPANIONS=[
    "docs/02-architecture/autonomous-controller.md","docs/README.md","docs/compatibility.md",
    "docs/installation.md","docs/jira-mcp.md","docs/troubleshooting.md","docs/user-guide.md",
]
OMITTED={
    "PROJECT-STATUS.md":"Optional historical evidence contains a private repository reference.",
    "docs/customer-api-sandbox-qualification.md":"Optional local guide contains workstation and tenant coordinates.",
}


def prose_lines(source):
    fence=None
    for n,line in enumerate(source.splitlines(),1):
        delimiter=re.match(r"^\s*([\x60]{3,}|~{3,})(.*)$",line)
        if delimiter:
            mark,rest=delimiter.groups()
            if fence is None:
                fence=mark
            elif mark.startswith(fence) and not rest.strip():
                fence=None
        elif fence is None:
            yield n,line


def links(file,text):
    for n,line in prose_lines(text):
        for url in re.findall(r"\]\(([^)\s]+)\)",line):
            p,_,h=unquote(url).partition("#")
            if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:",p):
                continue
            target=posixpath.normpath(posixpath.join(posixpath.dirname(file),p)) if p else file
            yield n,target,h


def exact_path(root,path):
    part=root
    for name in PurePosixPath(path).parts:
        if name in {".","..","/"} or not part.is_dir() or name not in {n.name for n in part.iterdir()}:
            return False
        part/=name
    return part.exists()


def headings(text):
    seen=Counter()
    found=set()
    for _,line in prose_lines(text):
        m=re.match(r"^#{1,6}\s+(.*)$",line)
        if m:
            slug=re.sub(r"[^\w\s-]","",word.clean(m[1]).lower()).replace(" ","-")
            found.add(slug if not seen[slug] else f"{slug}-{seen[slug]}")
            seen[slug]+=1
        found.update(re.findall(r'<a (?:id|name)="([^"]+)"',line))
    return found


def audit_links(canonical):
    queue=deque(canonical)
    seen=set(canonical)
    edges=[]
    anchors={}
    while queue:
        f=queue.popleft()
        if not f.endswith(".md") or not (ROOT/f).is_file():
            continue
        txt=utf(ROOT/f)
        anchors[f]=headings(txt)
        for n,p,h in links(f,txt):
            if p.startswith(("../","/")):
                raise ValueError(f"Out of scope relative link at {f}:{n}")
            edges.append((f,n,p,h))
            if p not in seen:
                seen.add(p)
                queue.append(p)
    resolved={p:exact_path(ROOT,p) for p in seen}
    missing=[(f,n,p) for f,n,p,h in edges if not resolved[p]]
    headings_open=[(f,n,p,h) for f,n,p,h in edges if h and p in anchors and h not in anchors[p]]
    assert not any(f in canonical or f in COMPANIONS for f,n,p in missing),missing[:10]
    return edges,seen,missing,headings_open


def prior_drift(canonical):
    index=utf(ROOT/"docs/12-source-walkthrough/README.md")
    paths=dict(re.findall(r"^\| \[[^\]]+\]\(\.\./\.\./([^()#]+)\) \| \[[^\]]+\]\(([^()#]+)\) \|$",index,re.M))
    results={}
    for p in canonical:
        if p not in paths:
            results[p]=("No indexed listing","Missing")
            continue
        prior="docs/12-source-walkthrough/"+paths[p]
        text=utf(ROOT/prior).partition("## C. Complete implementation")[2]
        m=re.search(r"^([~]{4,}|[\x60]{4,})[^\n]*\n(.*?)^\1[ \t]*$",text,re.M|re.S)
        assert m,p
        results[p]=(prior,"Matched" if utf(ROOT/p).rstrip("\n")==m[2].rstrip("\n") else "Divergent")
    assert Counter(x[1] for x in results.values())=={"Matched":84,"Divergent":23,"Missing":5}
    return results


def record(p,scope,n):
    assert exact_path(ROOT,p),p
    raw=(ROOT/p).read_bytes()
    endings=re.findall(rb"\r\n|\n|\r",raw)
    codes={b"\r\n":"R",b"\n":"L",b"\r":"C"}
    map_string="".join(codes[x] for x in endings)
    eol={"R":"CRLF","L":"LF","C":"CR"}.get(map_string[:1],"LF") if len(set(map_string))<=1 else "MIXED"
    txt=utf(ROOT/p)
    assert not sensitive(txt),(p,sensitive(txt))
    return {"path":p,"scope":scope,"number":n,"id":f"SRC-{n:03d}" if scope=="canonical" else f"COMP-{n-112:02d}",
            "anchor":f"listing{n:03d}","raw":digest(raw),"normalized":digest((txt.rstrip("\n")+"\n").encode()),
            "lf_preserved":digest(txt.encode()),"bytes":len(raw),"lines":len(txt.splitlines()),
            "eol":eol,"eol_map":map_string,"bom":raw.startswith(b"\xef\xbb\xbf"),"text":txt}


def extract_and_verify(doc,records):
    blocks=anchored_text(doc,"listing")
    assert set(blocks)=={r["anchor"] for r in records.values()}
    proof=[]
    with TemporaryDirectory(prefix="sdlc-d04-listings-") as temp:
        root=Path(temp).resolve()
        for f,c in records.items():
            value=blocks[c["anchor"]]
            assert value==c["text"],f
            assert digest(value.encode())==c["lf_preserved"],f
            assert digest((value.rstrip("\n")+"\n").encode())==c["normalized"],f
            eol_for={"R":"\r\n","L":"\n","C":"\r"}
            parts=value.split("\n")
            assert len(c["eol_map"])==len(parts)-1,f
            raw=("".join(bit+eol_for[ending] for bit,ending in zip(parts,c["eol_map"]))+parts[-1]).encode()
            if c["bom"]:
                raw=b"\xef\xbb\xbf"+raw
            p=(root/f).resolve()
            assert p.is_relative_to(root)
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(raw)
            assert digest(p.read_bytes())==c["raw"] and exact_path(root,f),f
            if c["text"].startswith("---\n"):
                a,sep,_=value.partition("\n---\n")
                assert sep and a==c["text"].partition("\n---\n")[0],f
            proof.append((f,c["id"],"PASS","PASS","PASS"))
        assert {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}==set(records)
    return proof

