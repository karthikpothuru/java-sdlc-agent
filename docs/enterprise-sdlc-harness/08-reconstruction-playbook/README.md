# D05 Independent Agent Reconstruction Prompt Playbook

[Word deliverable](08-Independent-Agent-Reconstruction-Prompt-Playbook.docx)

- [Markdown playbook and acceptance structure](playbook.md)
- [Foundation requirements](foundation.json), [phase requirements](phase-requirements.json) and [cross-cutting requirements](cross-cutting.json)
- [Complete editable individual prompts](prompts/)
- [Editable diagrams](diagrams.json)
- [Troubleshooting matrix](troubleshooting.tsv)
- [Read-only structural verifier](verify_reconstruction.py) and [reference-baseline self-check](local-checker-test.txt)
- [D05 structural audit](D05-validation.json)
- [Combined validation, user acceptance and open findings](combined-validation.md)

Use the independently approved package, exact D04 listings or the equivalent behavioral reconstruction route. The playbook contains all complete prompt blocks, including RM00. Run one prompt or a small dependency-controlled batch at a time within a verified organisation-managed target workspace. During preparation of this playbook, no clean-room reconstruction or native qualification was performed.

To regenerate the playbook, use the approved bundled Python with python-docx, Pillow and lxml and run build_playbook.py locally. It requires the intact D04 gate and rechecks the approved baseline. To verify a future authorised reconstruction locally, use python -B verify_reconstruction.py --root <authorised-target> --approach A|B|C with one selected approach letter. The checker is read-only. A/B check exact distribution bytes and canonical normalization, and C checks canonical structure. Neither mode proves behavioral or native-runtime equivalence without separate qualification.
