# Interrupted execution and resume

## Observed development and JUnit trials

The bounded trials used seeded prerequisite phases, actual IntelliJ Copilot chats and independently observed local tools. In development, the original chat stopped after DEV-01 changed the catalog file, before outcome persistence. The fresh chat matched the intended line, recovered DEV-01 without repeating it and created a new intent for DEV-02. The earlier chat reported reading outside the pinned root. Preserve that incident separately from the non-replay result.

In JUnit, initial intent was JUNIT-03 at generation 000025. The operator launched the approved focused suite externally and paused the JVM inside a test method. Copilot's original chat stopped while paused. The operator continued the same JVM. The fresh chat compared branch/HEAD and known working-tree state, actual command, exit 0, unchanged inputs and fresh suite metadata with eight tests and zero failures/errors/skips. It wrote RECOVERY 000026 and OUTCOME 000027 and refreshed 09. P12 remained open for wider verification. [Evidence and timing](../../artifacts/phase4-live-validation-20261208.md)

## Illustrative unresolved variant

If there is only a partial XML report and no verified exit, do not record a passing outcome. First establish whether the old invocation stopped and whether its target/effects are known. If an approved rerun is safe, close or explicitly reconcile the old intent and write a new linked intent for the missing required verification. If ownership, approval or effects remain uncertain, persist a safe blocker or report in chat while preserving suspect records. This variant remains untested in the bounded live cases.

See [resume procedure](../../harness/recovery/resume.md) and [operator recovery](../06-user-guide/resume-execution-guide.md).
