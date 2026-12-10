"""Build the master Word handbook from the accepted eight-volume inventory."""
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "09-operations-assurance"))
from assurance import D02, D06B, D07, EXPECTED, MASTER, app_state, read_json, write_json
from document_tools import anchored_text, chapter, content, digest, document, inspect_doc, literal, word

sys.path.insert(0, str(HERE.parent / "03-architecture-comparison"))
from build_publications import pictures
from diagram_layout import workflow_panel
from navigation import PHASES, tables

def main():
    gate = read_json(D07 / "D07-gate.json")
    assert gate["gate"] == "PASS" and gate["completed_documents"] == 8
    assert gate["approved_fingerprint"] == EXPECTED
    assert app_state() == read_json(D07 / "preflight.json")["application_scopes_before"]
    assert len((D07 / "canonical-coverage.tsv").read_text(encoding="utf-8").splitlines()) == 120
    assert len((D07 / "validation-scenario-index.tsv").read_text(encoding="utf-8").splitlines()) == 74
    source = (HERE / "master.md").read_text(encoding="utf-8")
    sections = re.findall(r"(?ms)^## (\d{2}) (.+?)\n(.*?)(?=^## \d{2} |\Z)", source)
    assert [int(n) for n, _, _ in sections] == list(range(1, 47))
    specs = read_json(HERE / "diagrams.json")
    images = pictures(HERE, {k: v for k, v in specs.items() if k != "workflow"})
    phases = re.findall(r"(?m)^\| (P\d{2} [^|]+?) \|", (HERE.parent.parent.parent / "harness/workflows/sdlc.md").read_text(encoding="utf-8"))
    assert len(phases) == len(PHASES) == 18
    images["workflow"] = HERE / "figures/workflow.png"
    workflow_panel(specs["workflow"], phases).save(images["workflow"], dpi=(300, 300), optimize=True)
    data = tables(gate)
    prompt_data = read_json(D06B / "prompts.json")
    reused = {key: prompt_data[key]["text"] for key in ("U01", "U06", "U11")}
    doc = document("Master Handbook and Documentation Index", "D08", [t for _, t, _ in sections],
                   "Enterprise SDLC Harness AI Agent documentation release, version 1.0")
    for run in doc.sections[0].header.paragraphs[0].runs:
        run.text = run.text.replace("RECONSTRUCTION PLAYBOOK", "MASTER HANDBOOK")
    expected_tables = len(doc.tables) + len(re.findall(r"(?m)^@table ", source))
    used_tables = []
    for n, title, body in sections:
        chapter(doc, int(n), title)
        for line in body.splitlines():
            if not line.strip():
                continue
            if line.startswith("@table "):
                key = line[7:]
                tbl = data[key]
                rows = [[str(v).replace("<MASTER_COUNTS>", f"46 / 13 / {expected_tables}") for v in row] for row in tbl["rows"]]
                word.table(doc, rows, tbl["title"], tbl["widths"])
                used_tables.append(key)
            elif line.startswith("@figure "):
                word.add_figure(doc, line[8:], images, specs)
            elif line == "@prompts":
                for idx, (key, prompt) in enumerate(reused.items(), 22000):
                    doc.add_heading(f"Copyable tutorial example {key}", 2)
                    literal(doc, prompt, "master" + key, idx)
            elif line == "@refs":
                for ref in ("AGENTS.md", ".github/agents/sdlc-orchestrator.agent.md",
                            "harness/policies/governance.md", "harness/workflows/sdlc.md",
                            "harness/workflows/controller.md", "harness/templates/README.md",
                            "tests/static-validation.md", "tests/runtime-checklist.md",
                            "release/indexes/cross-document-traceability.md",
                            "release/manifests/source-baseline.tsv",
                            "release/verification/final-validation.md"):
                    content(doc, ref)
            else:
                content(doc, line)
    assert set(used_tables) == set(data), (set(used_tables) ^ set(data))
    nav_count = sum(data[k]["nav"] for k in used_tables)
    assert nav_count == 15 and len(used_tables) == len(set(used_tables))
    target = HERE / (MASTER + ".docx")
    doc.save(target)
    opened = inspect_doc(target, 46, 13)
    assert len(opened.tables) == expected_tables
    assert anchored_text(opened, "masterU") == {"master" + k: v for k, v in reused.items()}
    assert all(row["filename"] in "\n".join(c.text for t in opened.tables for r in t.rows for c in r.cells)
               for row in gate["inventory"])
    report = {"stage": "D08", "baseline_sha256": EXPECTED, "sha256": digest(target.read_bytes()),
              "chapters": 46, "figures": 13, "tables": len(opened.tables), "navigation_matrices": nav_count,
              "reused_developer_prompts": list(reused), "acceptance": "PASS (formal Word visual verification pending)"}
    write_json(HERE / "acceptance.json", report)
    print(report)

if __name__ == "__main__":
    main()
