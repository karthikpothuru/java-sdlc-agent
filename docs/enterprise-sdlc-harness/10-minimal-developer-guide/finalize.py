"""Validate the delivered D10 files and assemble the portable companion archive."""
import re
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from build_bundle import BUNDLE, HERE, PROMPTS, REFERENCE, release_state, write_text
from build_guide import FILE, phase_rows
from assurance import DOCS, EXPECTED, ROOT, digest, inventory, read_json, sensitive, utf

def verify_local_links(source):
    for ref in re.findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
        if not ref.startswith(("https://", "#")):
            assert (source.parent/ref).is_file(), (source, ref)

def verify_contracts():
    baseline, _ = inventory()
    agents = list((ROOT/".github/agents").glob("*.agent.md"))
    skills = list((ROOT/".github/skills").glob("*/SKILL.md"))
    assert len(agents) == 10
    for p in agents:
        match = re.match(r"\A---\nname: [^\n]+\ndescription: [^\n]+(?:\n +[^\n]+)*\n---\n",utf(p))
        assert match, p
    for p in skills:
        assert re.match(r"\A---\nname: "+re.escape(p.parent.name)+r"\ndescription: [^\n]+(?:\n +[^\n]+)*\n---\n",utf(p)),p
    artifact = utf(ROOT/"harness/templates/README.md")
    assert re.findall(r"(?m)^\| \x60(\d{2})-[^|\x60]+\x60",artifact) == [f"{n:02d}" for n in range(1,18)]
    rubric = utf(ROOT/"harness/evaluations/rubric.md")
    weights = [int(x) for x in re.findall(r"(?m)^\| [^*\n|][^\n|]+\| (\d+) \|",rubric)]
    assert len(weights) == 7 and sum(weights) == 100
    assert len(phase_rows()) == 18
    assert len(list((ROOT/".github/prompts").glob("*.prompt.md"))) == 7
    assert len(baseline) == 112
    return len(agents), len(skills)

def verify_prompts():
    manifest = read_json(REFERENCE/"manifest.json")
    for stage, values in manifest["stages"].items():
        path = PROMPTS/f"{stage}.md"
        prompt = path.read_text(encoding="utf-8")
        assert not sensitive(prompt)
        for heading in ("Development objective", "Prerequisites", "Exact files to create or verify",
                        "Implementation instructions", "Representative source", "Validation commands",
                        "Acceptance criteria and completion gate"):
            assert f"\n## {heading}\n" in prompt,(stage,heading)
        m = re.search(r"Exact excerpt from reference/source/(.+), lines (\d+)–(\d+)\.\n\n~~~~text\n(.*?)\n~~~~",prompt,re.S)
        assert m, stage
        p,a,b,excerpt = m.groups()
        assert excerpt == "\n".join(utf(REFERENCE/"source"/p).splitlines()[int(a)-1:int(b)]),stage
        generated = set(re.findall(r"(?m)^- (.+) \((?:SRC-\d{3}|COMP-\d{2}), R(?:X|P)?\d{2}\)$",prompt))
        assert generated == {f["path"] for f in manifest["files"] if f["stage"]==stage}
        for key in values["contracts"]:
            assert f"\n### {key} " in prompt
        assert f"materialize --stage {stage}" in prompt and f"audit --stage {stage}" in prompt

def package():
    shutil.copyfile(HERE/"bundle-readme.md",BUNDLE/"README.md")
    verify_local_links(BUNDLE/"README.md")
    target = HERE/"D10-Portable-Reconstruction-Companion.zip"
    expected = {}
    with ZipFile(target,"w",ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(BUNDLE.rglob("*")):
            if p.is_file():
                target_path = p.relative_to(HERE).as_posix()
                expected[target_path] = digest(p.read_bytes())
                z.write(p,target_path)
    assert len(expected) == 135
    with ZipFile(target) as z, TemporaryDirectory(prefix="d10-companion-check-") as tmp:
        assert z.testzip() is None and set(z.namelist()) == set(expected)
        assert all(digest(z.read(name)) == checksum for name,checksum in expected.items())
        z.extractall(tmp)
        cli = [sys.executable,"-B",str(Path(tmp)/"reconstruction/reference/reconstruct.py")]
        msg = subprocess.check_output(cli+["verify"],text=True).strip()
        # A later stage cannot overtake prerequisite materialization.
        empty = str(Path(tmp)/"offline-probe")
        error = subprocess.run(cli+["materialize","--stage","M12","--target",empty], text=True,capture_output=True)
        assert error.returncode != 0 and "Complete earlier stages first" in error.stderr
        for mode in ("materialize","audit"):
            subprocess.check_output(cli+[mode,"--stage","M01","--target",empty],text=True)
        # A write collision leaves existing bytes untouched.
        staged = next(p for p in Path(empty).rglob("*") if p.is_file())
        staged.write_bytes(b"D10 deliberately differing validation fixture\n")
        before = staged.read_bytes()
        error = subprocess.run(cli+["materialize","--stage","M01","--target",empty],text=True,capture_output=True)
        assert error.returncode != 0 and "Content differs" in error.stderr and staged.read_bytes() == before
    return target, len(expected), msg

def main():
    previous = release_state()
    bundle = read_json(HERE/"bundle-audit.json")
    doc = read_json(HERE/"word-audit.json")
    assert digest((HERE/FILE).read_bytes()) == doc["sha256"]
    agents, skills = verify_contracts()
    verify_prompts()
    archive, entries, archive_proof = package()
    visual = read_json(HERE/"visual-audit.json")
    assert visual["word_sha256"] == doc["sha256"]
    assert release_state() == previous
    report = f"""# D10 documentation coverage and validation

10 December 2026 · Version 1.0

- [Developer guide]({FILE})
- [Reconstruction prompts and instructions](reconstruction/README.md)
- [Portable companion archive]({archive.name})
- [Reference manifest](reconstruction/reference/manifest.json)
- [Detailed Word audit](word-audit.json) and [bundle audit](bundle-audit.json)

## Coverage

| Chapters | Content and implementation evidence |
| --- | --- |
| 1–2 | Audience, prerequisites, architecture comparisons and declarative runtime limits. |
| 3–5 | Context, components, runtime, workflows, repository/native loading and operator sequence. Authority comes from the orchestrator profile and actual workflow files. |
| 6–7 | P01–P18 descriptions from the canonical phase table, specialist owners, relevant skills, outputs, entry/exit, failures and transitions. Covers controller modes, run state, three-repair ceiling and checkpoint reconciliation. |
| 8–10 | Context selection, lifecycle, approval register, schema, roles, tool boundaries, both Jira profiles, database approvals, evaluation and observability. |
| 11–12 | Twelve portable development prompts and complete pinned inputs, followed by repository-local overlay, host discovery, Java and Maven setup, PostgreSQL boundaries and read-only preflight. |
| 13–14 | Synthetic story, illustrative autonomous start prompt, evidence validation and ten maintenance changes with exact source pointers. |

## Verification evidence

| Check | Result |
| --- | --- |
| Prior documentation | Reopened all nine verified Word volumes and verified filenames against the release manifest and read titles from the Word metadata. Recomputed all {len(previous)} existing release file hashes, including the manifests. Existing release bytes were preserved. |
| Baseline | Verified {bundle['canonical']} canonical paths, seven reviewed companion documents and fingerprint {EXPECTED}. All 119 bundled files match their approved raw SHA-256 and lengths. The original implementation baseline matched before and after. |
| Scope and dependencies | Twelve prompts cover all 61 component contracts in dependency order, with one exact source owner per path. The prior playbook’s RM00 role is covered by the companion index and stage sequence. |
| Offline reconstruction | Ran every materialization stage and cumulative audit in a disposable staging directory. Final audit matched 119 files. Verified refusal of a missing prerequisite and mismatched preexisting content. This check materialized source files through the supplied utility. It did not execute a Codex session or prove behavioral reimplementation. |
| Package and links | The ZIP has {entries} verified entries. Extracted copy reported “{archive_proof}.” Checked {bundle['portable_in_scope_links']} relative source references, including applicable anchors, and all authored companion/report links. |
| Scope of inherited links | {bundle['excluded_reference_edges']} unique navigation edges from three preserved README/help files point to existing assets outside the bundle. These are enumerated in the [navigation exclusions](reconstruction/reference/out-of-scope-navigation.tsv). All in-scope runtime paths resolve. |
| Contracts | Checked 18 canonical phase rows, {agents} agent profiles, {skills} skill metadata headers, seven runtime prompts, 17 numbered artifact identities and seven rubric categories totalling 100. |
| Word document | Reopened OOXML, checked structure, relationships and bookmarks. Includes {doc['chapters']} numbered chapters, {doc['figures']} diagrams, {doc['tables']} tables and a native TOC. All {doc['exact_excerpts']} Word excerpts and all 12 prompt excerpts match their cited ranges. |
| Visual layout | {visual['result']} |
| Security and operations | Scanned portable sources and generated prompts with the existing documentation secret checks. Reused only approved baseline or companion files. No live Jira, application edits or builds, database migrations, deployment or external transfer were performed. |

Word SHA-256 `{doc['sha256']}`

Archive SHA-256 `{digest(archive.read_bytes())}`

## Reading sequence

Start with D10 chapters 1–5, then chapter 11 and the portable prompts. Use chapters 6–10 to review the reconstructed contracts before attempting an authorized overlay. Use chapters 12–13 to plan target qualification and chapter 14 before changing the harness. For deeper review, read volumes 02, 04 and 09 for architecture, phase behavior and operations, then volumes 07–08 for source and detailed reconstruction contracts.

GitHub and Atlassian documentation were consulted for client-dependent discovery and official Jira setup. Verify actual permissions and version-dependent behavior on the authorized target. [GitHub Copilot customization reference](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) · [Atlassian MCP setup](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/).
"""
    # Use inline-code delimiters in the Markdown report.
    write_text(HERE/"validation.md",report.replace("\\x60",chr(96)).replace("\\\\", "\\"))
    verify_local_links(HERE/"validation.md")
    print(f"{archive.name}: {entries} checked entries; D10 validation report complete")

if __name__=="__main__":
    main()
