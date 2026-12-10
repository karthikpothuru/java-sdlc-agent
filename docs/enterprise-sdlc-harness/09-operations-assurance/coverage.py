"""Export evidence-based source and scenario coverage for the D07 assurance gate."""

from pathlib import Path
import json
import re
from assurance import D07,D04,D03,ROOT,D05,read_json
from document_tools import utf, word
from prompt_catalog import prompt_records

def main():
    manifest={r["path"]:r for r in read_json(D04/"source-manifest.json")}
    pmap=read_json(D03/"phase-map.json")
    _,ownership=prompt_records(manifest)
    refs02=set(read_json(D07.parent/"02-architecture/structural-audit.json")["source_paths_substantively_referenced"])
    refs03=set(read_json(D03/"structural-audit.json")["source_files"])
    refs05=set(read_json(D07.parent/"05-deployment-guide/references.json"))
    refs06=set(read_json(D07.parent/"06-developer-manual/references.json"))
    op=utf(D07/"operations.md")
    en=utf(D07/"enhancements.tsv")
    ops=set(re.findall(r"(?<![\w/])(?:harness|configuration|tests|\.github|docs)/[\w./-]+\.md",op+"\n"+en))
    assert len(manifest)==119 and len(ownership)==119
    rows=[["path","D04 exact listing","D05 creation owner","D02 substantive source","D03 source or mapped phases","D06A indexed reference","D06B indexed reference","D07 operation or enhancement reference"]]
    for p,r in manifest.items():
        phases=[n for n,m in pmap.items() if p in (m["logic"][0],m["extra"],f".github/agents/{m['owner']}.agent.md",f"harness/templates/{m['template']}.md")
                or p in {f".github/skills/{name}/SKILL.md" for name in m["skills"]}]
        rows.append([p,r["id"],ownership[p],"D02 ch. 47 source mapping" if p in refs02 else "Refer to D04",
          ", ".join(f"D03 ch. {11+int(n[1:])}" for n in phases) if phases else "D03 ch. 41 source/evidence reference" if p in refs03 else "Refer to D04",
          "D06A ch. 49" if p in refs05 else "Refer to D04",
          "D06B ch. 50" if p in refs06 else "Refer to D04",
          "D07 operating/design reference and ch. 73" if p in ops else "D07 ch. 42 phase source" if phases else "Refer to D04"])
    (D07/"canonical-coverage.tsv").write_text("\n".join("\t".join(r) for r in rows)+"\n",encoding="utf-8",newline="\n")
    files=["tests/scenarios.md","tests/autonomy-scenarios.md","tests/governance-profile-scenarios.md"]
    table=[["Case","Canonical source","D03 mapped chapters","D05 and D07 navigation"]]
    for f in files:
        for r in word.table_rows(utf(ROOT/f)):
            if not re.fullmatch(r"[SMAJG]\d{2}",r[0]):continue
            matching=[p for p,m in pmap.items() if r[0] in m["scenarios"]]
            table.append([r[0],f,", ".join(f"Ch. {11+int(p[1:])}" for p in matching) or "Ch. 41 scenario mapping",
                          "D05 RX19; D07 ch. 57 simulated evidence"])
    assert len(table)==74
    (D07/"validation-scenario-index.tsv").write_text("\n".join("\t".join(r) for r in table)+"\n",encoding="utf-8",newline="\n")
    print("119 implementation paths and 73 simulated scenario index rows verified.")

if __name__=="__main__":
    main()

