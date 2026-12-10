# Guardrail extension guide

Identify the risky action, trusted authorizer, trigger, enforcement layer, evidence and fallback. Update [policy](../../harness/policies/governance.md), [preflight](../../harness/guardrails/checklist.md), the relevant role and skill, and eligibility or checkpoint fields where approvals change. Apply organization/OS controls separately where instruction compliance is insufficient.

Example require verified outbound allowlist for an authorized integration suite. Before, build authorization records only its command. After, record expected destination and deny an unapproved endpoint. Test allowed/denied uses and stale approval on resume. Preserve evidence and roll back the contract and enforcement policy together. See [control mapping](../04-governance/guardrails-architecture.md).
