"""Assemble and recheck the local documentation-only release."""
import csv
from datetime import date
from pathlib import Path
import re
import shutil
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "09-operations-assurance"))
from assurance import (D03, D04, D07, DOCS, EXPECTED, ROOT, VOLUMES, app_state, digest,
                       inventory, read_json, sensitive, suite, utf, write_json)
from document_tools import anchored_text
from docx import Document

RELEASE = DOCS / "release"
RELEASE_DATE = date(2026, 12, 9).isoformat()
CHECKED_COPIES = {
    "verification/D07-gate.json": D07 / "D07-gate.json",
    "verification/correction-log.md": D07 / "correction-log.md",
    "verification/source-extraction-validation.tsv": D04 / "source-extraction-validation.tsv",
    "verification/source-drift-reconciliation.tsv": D04 / "source-drift.tsv",
    "manifests/source-baseline.tsv": D03 / "baseline-manifest.tsv",
    "indexes/canonical-coverage.tsv": D07 / "canonical-coverage.tsv",
    "indexes/validation-scenario-index.tsv": D07 / "validation-scenario-index.tsv",
    "indexes/outstanding-findings.tsv": HERE / "findings.tsv",
}
REPORTS = {
    "verification/final-validation.md", "verification/final-security-review.md",
    "verification/manual-word-review.md", "verification/figure-inspection.tsv",
    "manifests/source-baseline-method.md",
    "indexes/document-inventory.tsv", "indexes/cross-document-traceability.md",
    "release-notes/release-notes.md",
}
MANIFESTS = {"manifests/release-manifest.json", "manifests/release-manifest.md"}
WORD_PATHS = {f"word/{stem}.docx": DOCS / folder / f"{stem}.docx"
              for folder, stem, *_ in VOLUMES.values()}

def write(relative, body):
    (RELEASE / relative).write_text(body.strip() + "\n", encoding="utf-8", newline="\n")

def copy(relative, source):
    target = RELEASE / relative
    shutil.copyfile(source, target)
    assert digest(source.read_bytes()) == digest(target.read_bytes())

def publication_integrity(rows):
    excerpts = set()
    count = 0
    for row in rows:
        document = Document(RELEASE / "word" / row["filename"])
        paragraphs = document.paragraphs
        for i, p in enumerate(paragraphs):
            if p.style.name != "Source" or not p.text.startswith("Source excerpt"):
                continue
            match = re.fullmatch(r"Source excerpt, lines (\d+)[–-](\d+)\s+(.+)", p.text)
            assert match, (row["id"], p.text)
            a, b, path = match.groups()
            assert paragraphs[i + 1].style.name == "Source Code"
            actual = paragraphs[i + 1].text
            assert actual == "\n".join(utf(ROOT / path).splitlines()[int(a)-1:int(b)]), (row["id"], path, a, b)
            excerpts.add((path, int(a), int(b), actual))
            count += 1
    assert count == sum(row["source_excerpts"] for row in rows)
    operations = Document(RELEASE / next(r for r in WORD_PATHS if r.startswith("word/09-")))
    corrective = anchored_text(operations, "correctPhase") | anchored_text(operations, "correctCase")
    enhancements = anchored_text(operations, "enhanceE")
    assert len(corrective) == len(set(corrective.values())) == 50
    assert len(enhancements) == len(set(enhancements.values())) == 45
    return count, len(excerpts)

def emit_inventory(rows):
    keys = ("id","filename","release_path","source_folder","version","chapters","diagrams","tables",
            "source_excerpts","page_count","bytes","sha256","internal_links","structural","visual","security","manual_review")
    with (RELEASE / "indexes/document-inventory.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, keys, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(r | {"release_path": "word/" + r["filename"], "page_count": "Unverified"} for r in rows)

def manifest_item(relative, by_filename):
    f = RELEASE / relative
    row = by_filename.get(f.name)
    return {"relative_path": relative, "filename": f.name, "file_type": f.suffix[1:].upper(),
            "bytes": f.stat().st_size, "sha256": digest(f.read_bytes()),
            "document_id": row["id"] if row else "D08-" + f.stem,
            "version": row["version"] if row else "1.0", "generation_date": RELEASE_DATE,
            "source_baseline_id": EXPECTED, "validation": row["structural"] if row else "Verified locally",
            "security_review": "Local review passed",
            "visual_verification": row["visual"] if row else "Not applicable to index or report"}

def verify_checksums(entries):
    for item in entries:
        target = RELEASE / item["relative_path"]
        assert target.stat().st_size == item["bytes"]
        assert digest(target.read_bytes()) == item["sha256"]

def main():
    payload = set(WORD_PATHS) | set(CHECKED_COPIES) | REPORTS
    allowed = payload | MANIFESTS
    RELEASE.mkdir(exist_ok=True)
    assert not any(p.is_symlink() or (p.is_file() and p.relative_to(RELEASE).as_posix() not in allowed)
                   for p in RELEASE.rglob("*")), "Unexpected content in release directory"
    for folder in {Path(rel).parts[0] for rel in allowed}:
        (RELEASE / folder).mkdir(exist_ok=True)
    for rel, source in (WORD_PATHS | CHECKED_COPIES).items():
        copy(rel, source)
    gate = read_json(D07 / "D07-gate.json")
    assert gate["gate"] == "PASS" and gate["completed_documents"] == 8
    rows, proof = suite(tuple(VOLUMES), RELEASE / "word")
    assert len(rows) == 9 and gate["source_prompt_proof"] == proof
    counts = {key: sum(r[key] for r in rows) for key in ("chapters", "diagrams", "tables")}
    count, unique = publication_integrity(rows)
    ops = read_json(D07 / "acceptance.json")
    master = read_json(HERE / "acceptance.json")
    assert all(master[key] == rows[0][value] for key, value in (("chapters","chapters"),("figures","diagrams"),("tables","tables")))
    for relative in REPORTS - {"indexes/document-inventory.tsv", "verification/figure-inspection.tsv",
                                "verification/final-validation.md"}:
        copy(relative, HERE / Path(relative).name)
    copy("verification/figure-inspection.tsv", HERE / "figure-inspection.tsv")
    assert len((HERE / "figure-inspection.tsv").read_text(encoding="utf-8").splitlines()) == 42
    emit_inventory(rows)
    canonical, _ = inventory()
    assert len(canonical) == 112
    assert app_state() == read_json(D07 / "preflight.json")["application_scopes_before"]
    write("verification/final-validation.md", f"""
# Final validation — D08

Release 1.0 · {RELEASE_DATE} · approved baseline SHA-256
{EXPECTED}

**Conditional local documentation release.** The D07 eight-document gate passed before
D08 began. Each of the nine distributed copies was reopened and validated as a Word
OOXML package. See [document inventory](../indexes/document-inventory.tsv) and
[cross-document traceability](../indexes/cross-document-traceability.md).

| Measure | Verified total |
| --- | ---: |
| Word volumes | {len(rows)} |
| Numbered chapters | {counts['chapters']} |
| Embedded diagrams | {counts['diagrams']} |
| Tables | {counts['tables']} |
| Complete selectable source listings | {proof['exact_listings']} |
| Verified source excerpt occurrences | {count} |
| Distinct verified source excerpts by source range and content | {unique} |
| Distinct reconstruction prompts, including RM00 | {proof['reconstruction_prompts']} |
| Distinct developer prompts | {proof['developer_prompts']} |
| Distinct D07 corrective prompts | {ops['corrective_prompts']} |
| Distinct D07 enhancement prompts | {ops['enhancement_prompts']} |
| Product screenshots | {proof['screenshots']} |
| Screenshot placeholders | {proof['screenshot_placeholders']} |

## Recorded checks

| Check | Result |
| --- | --- |
| Approved source baseline | 112 exact paths and the approved fingerprint. Each companion review and the 119-file D04 scope were rechecked. |
| Source fidelity and selectability | 119 selectable complete blocks matched their sources, normalized hashes and restored raw-byte hashes. Every numbered excerpt was separately compared against current source and the cited line range. |
| Reconstruction prompts | 21 foundation, 18 phase, 22 cross-cutting and one master prompt were re-extracted and compared exactly. All 119 file-creation assignments were present. |
| Developer prompts | All 23 anchored blocks matched their approved prompt strings. The three quick-start examples in volume 01 reuse the existing developer prompts. |
| Operations | D07 covers 18 troubleshooting phases, 32 failure scenarios, 50 distinct corrective prompts, 45 enhancement proposals with distinct prompts and seven walkthroughs. |
| Word structure and navigation | A4 geometry, actual counts, decodable media, ZIP relationships, internal links and target bookmarks, TOC and page fields, core metadata and balanced reference tables checked. All 15 master navigation matrices were generated from verified inventories and canonical paths. |
| Consistency | Matched canonical scope, phase sequence, artifact identities, authority terminology, prompt ownership and key operational boundaries. The D03 clarification is documented in the correction log. |
| Security | Reviewed the nine OOXML packages and release text files locally. Review boundaries appear in the security report. |
| Scope preservation | Approved baseline and four known application trees matched the preflight fingerprints. D07/D08 changed only the documentation workspace. No Git branch, commit, push, application testing, external integration, software installation or external transfer was performed. |
| Distribution integrity | The release inventory is limited to the nine Word copies and the accompanying reports and manifests. Published SHA-256 and size records were recomputed and compared. |
| Visual validation | The 41 new figures were reviewed as standalone images. Native Word pagination, refreshed TOC, table continuation and clipping require formal manual review. Page counts are unverified. |

The user reviewed the earlier D02 and D03 Word revisions. Formal page-level review
remains pending for this release, including the later D03 wording clarification.
Deployment and runtime qualification and independent reconstruction require
separate authorization and evidence.
""")

    by_filename = {row["filename"]: row for row in rows}
    entries = [manifest_item(rel, by_filename) for rel in sorted(payload)]
    manifest = {"release": "1.0", "generated": RELEASE_DATE, "baseline_sha256": EXPECTED,
                "status": "Conditional local documentation release",
                "manifest_integrity_record": "../../01-master-handbook/release-manifest-integrity.json",
                "files": entries}
    write_json(RELEASE / "manifests/release-manifest.json", manifest)
    columns = ("relative_path","filename","file_type","bytes","sha256","document_id","version","generation_date",
               "source_baseline_id","validation","security_review","visual_verification")
    head = "# Release manifest\n\nVersion 1.0 · Conditional local documentation release\n\n"
    head += f"Baseline SHA-256 {EXPECTED}\n\n"
    head += "Each record covers one release payload file. The detached [manifest integrity record](../../01-master-handbook/release-manifest-integrity.json) covers the JSON and Markdown manifests. It sits outside the release directory so neither manifest needs to hash itself.\n\n"
    write("manifests/release-manifest.md", head + "| " + " | ".join(columns) + " |\n| " +
          " | ".join("---" for _ in columns) + " |\n" +
          "\n".join("| " + " | ".join(str(r[k]) for k in columns) + " |" for r in entries))
    detached = [manifest_item(rel, by_filename) for rel in sorted(MANIFESTS)]
    write_json(HERE / "release-manifest-integrity.json", {"files": detached, "release_dir": "release"})
    recorded = read_json(RELEASE / "manifests/release-manifest.json")["files"]
    assert recorded == entries
    verify_checksums(recorded + read_json(HERE / "release-manifest-integrity.json")["files"])
    assert {f.relative_to(RELEASE).as_posix() for f in RELEASE.rglob("*") if f.is_file()} == allowed
    for f in RELEASE.rglob("*"):
        if f.is_file() and f.suffix != ".docx":
            txt = f.read_text(encoding="utf-8")
            assert not sensitive(txt), (f.name, sensitive(txt))
            assert not re.search(r"\b[A-Za-z]:[\\/](?:Users|agent-AI-workspace)[\\/]", txt, re.I), f.name
    print({"word_volumes": len(rows), "release_files": len(allowed), "totals": counts, "excerpt_occurrences": count,
           "distinct_excerpts": unique, "source_prompt_proof": proof})

if __name__ == "__main__":
    main()
