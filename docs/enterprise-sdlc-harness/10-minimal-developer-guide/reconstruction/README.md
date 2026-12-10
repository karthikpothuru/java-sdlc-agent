# D10 portable reconstruction companion

This folder is self-contained for reconstructing the pinned declarative harness. Keep it intact, including the dotfiles under reference/source. The package contains 112 canonical files and seven reviewed companion documents. It requires no access to the original repository or Word release.

## Run the 12 stages

1. Open an approved workspace in Codex. Choose a dedicated empty staging directory outside this companion. The staging directory is for source verification and should contain no application checkout or Git metadata.
2. Verify that the local Python command resolves to Python 3.9 or later. In PowerShell, set the existing companion and intended staging paths explicitly. Replace the two example values with trusted paths.

   ```powershell
   $Bundle = 'C:\approved\D10\reconstruction'
   $Target = 'C:\approved\D10-staging'
   python "$Bundle/reference/reconstruct.py" verify
   ```

3. Paste the full text of one numbered prompt into Codex, supply the same absolute bundle and staging paths on every stage, and review its reported gate. Move to the next prompt only after the audit succeeds. For an interrupted stage, rerun it with the same paths. Already correct files are reused, and differing content or unknown files are blockers.
4. When M12 passes, run the final audit. It must report 119 exact staged files. This is source parity. Runtime qualification is a separate approved task.

   ```powershell
   python "$Bundle/reference/reconstruct.py" audit --stage all --target "$Target"
   ```

## Prompt index

| Stage | Purpose |
| --- | --- |
| [M01](prompts/M01.md) | Foundation and repository instructions |
| [M02](prompts/M02.md) | Architecture, roles and execution graph |
| [M03](prompts/M03.md) | Context, checkpoints and recovery |
| [M04](prompts/M04.md) | Guardrails, Jira and operation scope |
| [M05](prompts/M05.md) | Profiles, artifacts and reporting |
| [M06](prompts/M06.md) | Initialization to development planning |
| [M07](prompts/M07.md) | Test planning, approval and implementation |
| [M08](prompts/M08.md) | Repair, review, acceptance and final reporting |
| [M09](prompts/M09.md) | Operator commands, revision and approval |
| [M10](prompts/M10.md) | Enterprise control and recovery scenarios |
| [M11](prompts/M11.md) | Evaluation, observability and security constraints |
| [M12](prompts/M12.md) | Static validation and installation handoff |

[Source manifest](reference/manifest.json) lists exact paths, approved source IDs, SHA-256 values and ownership per stage. The [offline reconstruction utility](reference/reconstruct.py) performs no network operations and checks all input files before writes. Use [static validation](reference/source/tests/static-validation.md) to review contracts after reconstruction and the [runtime checklist](reference/source/tests/runtime-checklist.md) to plan subsequent target qualification.

Exact source bytes retain some historical navigation links to documentation outside D10. [Navigation exclusions](reference/out-of-scope-navigation.tsv) lists them. The excluded links are in three documentation landing or help files, with no missing runtime contract. Use this README and the D10 Word guide as the portable starting points. Keep the verified staging copy intact and plan an authorized overlay with the application owner before installing into an actual checkout.
