# Agent orchestration

The orchestrator selects the earliest reachable incomplete phase whose dependencies and approvals are current. It reads only the relevant role and skills, sends a scoped handoff, verifies returned evidence and updates shared state. P01, P08 and P09 are directly orchestrator-owned. Approval remains with the trusted operator, including when work is delegated.

A handoff carries Jira key, execution ID, phase ID, checkpoint generation, scope revision, input references and allowed actions. The return carries role, phase, result, artifact-ready content or permitted paths, evidence, risks and a requested decision. Example P05 sends requirements and impact evidence to the Solution Architect and gets 04/05 plus design references in 08. The orchestrator checks those references before allowing P06.

The graph supports conditional P13, iterative P12/P13 and reopened phases. Multiple chats can continue a single execution sequentially with verified writer transfer. Native delegation is optional read-only work under enforceable scope. See [handoff specification](../../harness/workflows/handoffs.md) and [specialist contracts](multi-agent-design.md).
