"""Repair the shared excerpt caption separator without editing quoted code."""
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "09-operations-assurance"))
from assurance import DOCS, VOLUMES, digest, read_json, write_json
from docx import Document

OLD = "\u00e2\u20ac\u201c"
NEW = "\u2013"
CAPTION = re.compile(r"(Source excerpt, lines \d+)" + re.escape(OLD) + r"(\d+\s+.+)")

def main():
    helper = DOCS / "02-architecture/build.py"
    previous = helper.read_text(encoding="utf-8")
    legacy_template = "{n+1}" + OLD + "{n+count}"
    assert legacy_template in previous
    log = []
    for id, (folder, stem, _, audit, hash_key) in VOLUMES.items():
        source = DOCS / folder / (stem + ".docx")
        record = DOCS / folder / audit
        existing = read_json(record)
        previous_hash = digest(source.read_bytes())
        assert previous_hash == existing[hash_key]
        doc = Document(source)
        old_blocks = [p.text for p in doc.paragraphs if p.style.name == "Source Code"]
        fixed = 0
        for paragraph in doc.paragraphs:
            if paragraph.style.name != "Source" or not CAPTION.fullmatch(paragraph.text):
                continue
            runs = [r for r in paragraph.runs if OLD in r.text]
            assert len(runs) == 1
            runs[0].text = runs[0].text.replace(OLD, NEW)
            assert not CAPTION.fullmatch(paragraph.text)
            fixed += 1
        if not fixed:
            continue
        staged = source.with_suffix(".tmp")
        doc.save(staged)
        reopened = Document(staged)
        assert [p.text for p in reopened.paragraphs if p.style.name == "Source Code"] == old_blocks
        fixed_hash = digest(staged.read_bytes())
        staged.replace(source)
        existing[hash_key] = fixed_hash
        existing["D08_excerpt_label_correction"] = {"corrected_labels": fixed, "previous_sha256": previous_hash}
        write_json(record, existing)
        log.append((id, fixed, previous_hash, fixed_hash))
    assert sum(r[1] for r in log) == 242
    helper.write_text(previous.replace(legacy_template, "{n+1}" + NEW + "{n+count}"), encoding="utf-8", newline="\n")
    log_path = DOCS / "09-operations-assurance/correction-log.md"
    with log_path.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write("\nD08-C01. Replaced a misencoded dash in published source-excerpt line labels and in the shared document builder. Code-styled paragraphs, embedded source listings and prompts retained their original text. The D07 gate records the pre-correction hashes. The final inventory records the corrected release bytes.\n\n")
        handle.write("| Volume | Labels | Previous SHA-256 | Corrected SHA-256 |\n| --- | ---: | --- | --- |\n")
        for row in log:
            handle.write("| " + " | ".join(map(str,row)) + " |\n")
    print(log)

if __name__ == "__main__":
    main()
