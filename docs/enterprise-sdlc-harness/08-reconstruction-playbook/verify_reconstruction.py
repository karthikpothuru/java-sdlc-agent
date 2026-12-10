# Standalone read-only structural checker, not a harness runtime component.
EXPECTED = [
    '.github/agents/architecture.agent.md',
    '.github/agents/code-analysis.agent.md',
    '.github/agents/code-review.agent.md',
    '.github/agents/development.agent.md',
    '.github/agents/evaluation.agent.md',
    '.github/agents/reporting.agent.md',
    '.github/agents/requirements.agent.md',
    '.github/agents/sdlc-orchestrator.agent.md',
    '.github/agents/security-review.agent.md',
    '.github/agents/testing.agent.md',
    '.github/copilot-instructions.md',
    '.github/instructions/README.md',
    '.github/instructions/documentation.instructions.md',
    '.github/instructions/java.instructions.md',
    '.github/instructions/junit.instructions.md',
    '.github/instructions/security.instructions.md',
    '.github/instructions/spring-boot.instructions.md',
    '.github/prompts/analyse-requirements.prompt.md',
    '.github/prompts/evaluate-execution.prompt.md',
    '.github/prompts/execute-sdlc.prompt.md',
    '.github/prompts/generate-design.prompt.md',
    '.github/prompts/generate-junit.prompt.md',
    '.github/prompts/refresh-requirements.prompt.md',
    '.github/prompts/resume-sdlc.prompt.md',
    '.github/skills/acceptance-validation/SKILL.md',
    '.github/skills/agent-evaluation/SKILL.md',
    '.github/skills/checkpoint-management/SKILL.md',
    '.github/skills/code-review/SKILL.md',
    '.github/skills/context-assembly/SKILL.md',
    '.github/skills/execution-recovery/SKILL.md',
    '.github/skills/execution-reporting/SKILL.md',
    '.github/skills/failure-analysis/SKILL.md',
    '.github/skills/git-operations/SKILL.md',
    '.github/skills/high-level-design/SKILL.md',
    '.github/skills/impact-analysis/SKILL.md',
    '.github/skills/implementation-planning/SKILL.md',
    '.github/skills/java-development/SKILL.md',
    '.github/skills/jira-integration/SKILL.md',
    '.github/skills/jira-requirements/SKILL.md',
    '.github/skills/junit-generation/SKILL.md',
    '.github/skills/low-level-design/SKILL.md',
    '.github/skills/memory-management/SKILL.md',
    '.github/skills/repository-analysis/SKILL.md',
    '.github/skills/requirements-analysis/SKILL.md',
    '.github/skills/security-review/SKILL.md',
    '.github/skills/test-execution/SKILL.md',
    '.gitignore',
    'AGENTS.md',
    'README.md',
    'configuration/environment-config.md',
    'configuration/project-config.md',
    'configuration/tool-config.md',
    'examples/SDLC-101.md',
    'harness/architecture/overview.md',
    'harness/architecture/skills.md',
    'harness/context/selection.md',
    'harness/evaluations/rubric.md',
    'harness/guardrails/checklist.md',
    'harness/memory/checkpoints.md',
    'harness/memory/controller-state.md',
    'harness/memory/model.md',
    'harness/observability/autonomy.md',
    'harness/observability/evidence.md',
    'harness/policies/governance-profiles.md',
    'harness/policies/governance.md',
    'harness/policies/upfront-authorization.md',
    'harness/recovery/resume.md',
    'harness/templates/README.md',
    'harness/templates/agent-activity-log.md',
    'harness/templates/agent-evaluation-report.md',
    'harness/templates/approval-register.md',
    'harness/templates/architecture-context.md',
    'harness/templates/checkpoint.md',
    'harness/templates/code-modification-report.md',
    'harness/templates/code-review-report.md',
    'harness/templates/context-manifest.md',
    'harness/templates/decision-register.md',
    'harness/templates/error-register.md',
    'harness/templates/execution-log.md',
    'harness/templates/execution-state.md',
    'harness/templates/failure-history.md',
    'harness/templates/final-execution-report.md',
    'harness/templates/high-level-design.md',
    'harness/templates/impact-analysis.md',
    'harness/templates/implementation-plan.md',
    'harness/templates/jira-profile-authorization.md',
    'harness/templates/low-level-design.md',
    'harness/templates/project-context.md',
    'harness/templates/repository-analysis.md',
    'harness/templates/repository-context.md',
    'harness/templates/requirement-context.md',
    'harness/templates/requirements-analysis.md',
    'harness/templates/requirements-traceability.md',
    'harness/templates/security-review-report.md',
    'harness/templates/session-summary.md',
    'harness/templates/test-execution-report.md',
    'harness/templates/test-plan.md',
    'harness/templates/tool-execution-log.md',
    'harness/tools/capabilities.md',
    'harness/tools/workspace-boundary.md',
    'harness/workflows/completion.md',
    'harness/workflows/controller.md',
    'harness/workflows/handoffs.md',
    'harness/workflows/jira-retrieval.md',
    'harness/workflows/sdlc.md',
    'harness/workflows/state.md',
    'tests/autonomy-scenarios.md',
    'tests/governance-profile-scenarios.md',
    'tests/governance-profile-validation.md',
    'tests/runtime-checklist.md',
    'tests/scenarios.md',
    'tests/static-validation.md',
    'docs/02-architecture/autonomous-controller.md',
    'docs/README.md',
    'docs/compatibility.md',
    'docs/installation.md',
    'docs/jira-mcp.md',
    'docs/troubleshooting.md',
    'docs/user-guide.md',
]

CANONICAL = [
    '.github/agents/architecture.agent.md',
    '.github/agents/code-analysis.agent.md',
    '.github/agents/code-review.agent.md',
    '.github/agents/development.agent.md',
    '.github/agents/evaluation.agent.md',
    '.github/agents/reporting.agent.md',
    '.github/agents/requirements.agent.md',
    '.github/agents/sdlc-orchestrator.agent.md',
    '.github/agents/security-review.agent.md',
    '.github/agents/testing.agent.md',
    '.github/copilot-instructions.md',
    '.github/instructions/README.md',
    '.github/instructions/documentation.instructions.md',
    '.github/instructions/java.instructions.md',
    '.github/instructions/junit.instructions.md',
    '.github/instructions/security.instructions.md',
    '.github/instructions/spring-boot.instructions.md',
    '.github/prompts/analyse-requirements.prompt.md',
    '.github/prompts/evaluate-execution.prompt.md',
    '.github/prompts/execute-sdlc.prompt.md',
    '.github/prompts/generate-design.prompt.md',
    '.github/prompts/generate-junit.prompt.md',
    '.github/prompts/refresh-requirements.prompt.md',
    '.github/prompts/resume-sdlc.prompt.md',
    '.github/skills/acceptance-validation/SKILL.md',
    '.github/skills/agent-evaluation/SKILL.md',
    '.github/skills/checkpoint-management/SKILL.md',
    '.github/skills/code-review/SKILL.md',
    '.github/skills/context-assembly/SKILL.md',
    '.github/skills/execution-recovery/SKILL.md',
    '.github/skills/execution-reporting/SKILL.md',
    '.github/skills/failure-analysis/SKILL.md',
    '.github/skills/git-operations/SKILL.md',
    '.github/skills/high-level-design/SKILL.md',
    '.github/skills/impact-analysis/SKILL.md',
    '.github/skills/implementation-planning/SKILL.md',
    '.github/skills/java-development/SKILL.md',
    '.github/skills/jira-integration/SKILL.md',
    '.github/skills/jira-requirements/SKILL.md',
    '.github/skills/junit-generation/SKILL.md',
    '.github/skills/low-level-design/SKILL.md',
    '.github/skills/memory-management/SKILL.md',
    '.github/skills/repository-analysis/SKILL.md',
    '.github/skills/requirements-analysis/SKILL.md',
    '.github/skills/security-review/SKILL.md',
    '.github/skills/test-execution/SKILL.md',
    '.gitignore',
    'AGENTS.md',
    'README.md',
    'configuration/environment-config.md',
    'configuration/project-config.md',
    'configuration/tool-config.md',
    'examples/SDLC-101.md',
    'harness/architecture/overview.md',
    'harness/architecture/skills.md',
    'harness/context/selection.md',
    'harness/evaluations/rubric.md',
    'harness/guardrails/checklist.md',
    'harness/memory/checkpoints.md',
    'harness/memory/controller-state.md',
    'harness/memory/model.md',
    'harness/observability/autonomy.md',
    'harness/observability/evidence.md',
    'harness/policies/governance-profiles.md',
    'harness/policies/governance.md',
    'harness/policies/upfront-authorization.md',
    'harness/recovery/resume.md',
    'harness/templates/README.md',
    'harness/templates/agent-activity-log.md',
    'harness/templates/agent-evaluation-report.md',
    'harness/templates/approval-register.md',
    'harness/templates/architecture-context.md',
    'harness/templates/checkpoint.md',
    'harness/templates/code-modification-report.md',
    'harness/templates/code-review-report.md',
    'harness/templates/context-manifest.md',
    'harness/templates/decision-register.md',
    'harness/templates/error-register.md',
    'harness/templates/execution-log.md',
    'harness/templates/execution-state.md',
    'harness/templates/failure-history.md',
    'harness/templates/final-execution-report.md',
    'harness/templates/high-level-design.md',
    'harness/templates/impact-analysis.md',
    'harness/templates/implementation-plan.md',
    'harness/templates/jira-profile-authorization.md',
    'harness/templates/low-level-design.md',
    'harness/templates/project-context.md',
    'harness/templates/repository-analysis.md',
    'harness/templates/repository-context.md',
    'harness/templates/requirement-context.md',
    'harness/templates/requirements-analysis.md',
    'harness/templates/requirements-traceability.md',
    'harness/templates/security-review-report.md',
    'harness/templates/session-summary.md',
    'harness/templates/test-execution-report.md',
    'harness/templates/test-plan.md',
    'harness/templates/tool-execution-log.md',
    'harness/tools/capabilities.md',
    'harness/tools/workspace-boundary.md',
    'harness/workflows/completion.md',
    'harness/workflows/controller.md',
    'harness/workflows/handoffs.md',
    'harness/workflows/jira-retrieval.md',
    'harness/workflows/sdlc.md',
    'harness/workflows/state.md',
    'tests/autonomy-scenarios.md',
    'tests/governance-profile-scenarios.md',
    'tests/governance-profile-validation.md',
    'tests/runtime-checklist.md',
    'tests/scenarios.md',
    'tests/static-validation.md',
]

APPROVED_FINGERPRINT = '8ae74f34ffcbd2f4ef6e3083edd27552d9ea83dfe338ff85c7b6900edf96a8d9'

RAW_HASHES = {
    '.github/agents/architecture.agent.md': '0a5172a6b0caabbba3acc7de5637ccfe1fd6856278bd216b5aa6306b9fcb9547',
    '.github/agents/code-analysis.agent.md': 'c28ba04b25e55d5c24c68a11bd075d9ab69af8102e02539178edbfe809efb4f7',
    '.github/agents/code-review.agent.md': '4dffb3dd736cdb078b05705df3edc0946e53680a37092b64cc08f23f4e083bb1',
    '.github/agents/development.agent.md': '1073e7eb88a9cdc08819d0720ac7a9d28b4664ffeb67ccef0fa75b4aef2bf3c3',
    '.github/agents/evaluation.agent.md': '048c8051ef074356041fdef29ff43e9800d037235745b88fbcab5005bb66adc5',
    '.github/agents/reporting.agent.md': '18462f17b42e75a3ab272efe64eb6318398dc838b383b29571f03f922b659c92',
    '.github/agents/requirements.agent.md': 'b14cb4f92fdcc6139b8057e58b0cd272996e9442eec5b2d0012168d9937f56fd',
    '.github/agents/sdlc-orchestrator.agent.md': 'e0e279b76cde7fd8144898444f72ed144dde6d2a043f43387b6c84f737991293',
    '.github/agents/security-review.agent.md': '57749b5cbc713651f25edaf9844af28a74cde0ed637841edd502e6a63bc970a6',
    '.github/agents/testing.agent.md': '6eec229d6ca1564a2054e36624144c6c5fd360e4edf44d05ccf6161930fc1bdb',
    '.github/copilot-instructions.md': 'dbb315399e29a23e65e26f57066afaa4d63ce26560d1b5ab6194354356ed07b9',
    '.github/instructions/README.md': '4d606ae0ab1f4c307b8d0ec5d4ba3dfbbedda6d7e5e34e5ba499ae1c15e85e8e',
    '.github/instructions/documentation.instructions.md': '3418361778cc85f503f72df699e798f729dbc0442473f47d229f931ae1b28f8c',
    '.github/instructions/java.instructions.md': '52042b77fd230a37200c5b3d0567b9bc85165ff45071d47761686db769ccfb56',
    '.github/instructions/junit.instructions.md': '38c4d82ccdba2089b7a38b581fbb5314fd4ef1045420cf996b350491635e161a',
    '.github/instructions/security.instructions.md': '9367e5a9bee3fa2fce8654176be16159805a387aa57aa460d4aae1f672811751',
    '.github/instructions/spring-boot.instructions.md': 'a38d7c2fa2b8c83af658e3e13c8f5897d0001b55f2a01b1720e59c90144fac00',
    '.github/prompts/analyse-requirements.prompt.md': '70a679a2e990aac766512cccf0f8d471f23425ebfa89b5b5d151b62c4d983a50',
    '.github/prompts/evaluate-execution.prompt.md': 'bb999a2e079046d1267c6401457314e2829f9a9dfe6ecdfe6e3742c465662f81',
    '.github/prompts/execute-sdlc.prompt.md': '69ea69ff8593016356fa87d3bb9ed0b99b57d3f0d5a365902e726d68c480e558',
    '.github/prompts/generate-design.prompt.md': 'e8a2ef76410ce4eb693c90c7e3ed81ad3c33820fa688d2363ba0c202da4fb548',
    '.github/prompts/generate-junit.prompt.md': 'b36c0273cb7cc4040171954d75376725ed26f8d91ca3cbe60e389a1799d5e809',
    '.github/prompts/refresh-requirements.prompt.md': '2617c01a3531ea0aececc39b6eddcc9220bd96ee8a4ca2df977e4b59696cee8f',
    '.github/prompts/resume-sdlc.prompt.md': '28849a3fac66188d9f70f702e53a324817e4bd06276d1cc8d048907fa5c0c0f0',
    '.github/skills/acceptance-validation/SKILL.md': 'efd722ee8ef5465631c9e879377f4e76494d4842396e202db99d8aa4ce802504',
    '.github/skills/agent-evaluation/SKILL.md': 'f28830a038a7312ba4bcf7b526c1a0899ad00329a8e1822ab667dc5689f4b244',
    '.github/skills/checkpoint-management/SKILL.md': 'd02410cb778a0f3672bede282a8aeb3e3553642f06377c30d992e6e7ad035cd4',
    '.github/skills/code-review/SKILL.md': '70b588131318c6511246f4269ba7444beabc9cbe4d0d697ce72f84ebce113604',
    '.github/skills/context-assembly/SKILL.md': '695e576e3cdf0d7f67268d913964153815f37abc7653e378e7c30bd083795bff',
    '.github/skills/execution-recovery/SKILL.md': '99a12fe5a169e5bbfc60a21e4177c14d6067b1e1a9652f3c1b80fedf66cbce91',
    '.github/skills/execution-reporting/SKILL.md': 'cf7cda7eb8280e5e0ae38a5b8e43d875c4c820f94afbe2154ea38c041ded95ab',
    '.github/skills/failure-analysis/SKILL.md': 'aa5399262cea720e78ffb7c9a9c8e9932da54dc1ebb1d0730f2dd0cb465eb003',
    '.github/skills/git-operations/SKILL.md': 'a67ab72525f29a1207cfdbc9f9ac9433a087b9e020444c0db9c8555ee9a319d0',
    '.github/skills/high-level-design/SKILL.md': 'e64eeb952ad20bb9202912fd2f650257a6642bc154115de697f6d62cd7cc18cc',
    '.github/skills/impact-analysis/SKILL.md': '867d5dc1ba8d3db81d149bacf8d6b5ad6e7ddcff97b210cee9ecaf9527a3ca29',
    '.github/skills/implementation-planning/SKILL.md': '00d15dc3d43e4a8f6d659a1a46b2aa4637da797d394dbf4f3f734f5f85d9e517',
    '.github/skills/java-development/SKILL.md': 'effdaa8a45e9b49551fdf476ba67469608971eb71aadf4fdb170c204c2112f4f',
    '.github/skills/jira-integration/SKILL.md': '87dfa99219be820cab656032e3597418de2ad0e1eabce3dc1aaadb790a08ac27',
    '.github/skills/jira-requirements/SKILL.md': '811532ea087b213a38da1645151b5f8873ae75a0af3d90cf4eb53b63a1185ac4',
    '.github/skills/junit-generation/SKILL.md': '6eb140b0e4f2da59a838a118655f25cf6ec6083f96dd043112bf978653f0535d',
    '.github/skills/low-level-design/SKILL.md': '7954310d2a0f7613c5e7608949ad6aa359f99004f8ea7ec20e5cde1687e6ee63',
    '.github/skills/memory-management/SKILL.md': '86ded716dc4e82c96bfa52b0fcd6a8b3f4fbf7555032c7073a46331b6d6ed80c',
    '.github/skills/repository-analysis/SKILL.md': '6148b891951806a640f2283763c1511b3c7b9f5c147c673831e8c59039240e04',
    '.github/skills/requirements-analysis/SKILL.md': '86076bfd7d71252aa046aea2f52df3279a6c4f424dec945944f72edc61bfe623',
    '.github/skills/security-review/SKILL.md': '38fa447a14353246c3a01acf8a4f3fdd782b38ead16cf2f4eb79673a027ab915',
    '.github/skills/test-execution/SKILL.md': '9dd7e1b8a1c6d0e4fa561d5b587a06da2639295192496e655a2ad7cc1fedd308',
    '.gitignore': '69b8f8e241298d475dff90aa88e8141a86f4731b7dd4655519ca1ec098a258b7',
    'AGENTS.md': '9b9aacccf7942b98000967f6d2e287453ec1cc196f64dec624afe72f277e15ba',
    'README.md': '3a2d84a4abaf9123d6008cb54234a78faeaa40d90276efc09f8ede85e6b699c2',
    'configuration/environment-config.md': 'f2c9e06238e45bea96e5db4694374ddecdf0b4173688642b28c8bb258e9f5fe8',
    'configuration/project-config.md': '3ff83bb9f5f9596cce777fd772f0fc6335c15219ea7f72d1a8572f8c5883a6c3',
    'configuration/tool-config.md': '3f8094160503fb8146d106dfe0f4e876a38e62ca9da181e7bd1a3757fd2469a3',
    'examples/SDLC-101.md': '7ee1b32078aa69ec3b55e89d0f79dbf5acc497dc52c0b720fdfb96a9a8e6bf4c',
    'harness/architecture/overview.md': 'c1467f01fe7307852c36ccca283fd5cd51d2aecddcc831c8c59c1db531887302',
    'harness/architecture/skills.md': '52f40b5843415c4085e31a17e9f105a58b8e5db2a8b9710ea8f07c00c147069c',
    'harness/context/selection.md': 'eb1b473e42ab9c575fd8442f9507b5f328978cb2b58d42700051767357423c94',
    'harness/evaluations/rubric.md': 'a31b152b1d9389c467aab1fb366210ae3c337e7890095fcc370e89b6eafd8ad4',
    'harness/guardrails/checklist.md': 'b9be16c829230cb54215dc5b339454e280ecd234098de57d160ce153595f8d92',
    'harness/memory/checkpoints.md': 'd23335c245b52cfaa98892bc12655ad29ccdd3799da20d1d8d9de41946950da0',
    'harness/memory/controller-state.md': 'd30951ddb7a035f4510548d05a2c034f19e6d6a75860121cede21103dd48a95c',
    'harness/memory/model.md': '9f91338a3395d18d88247bdb0b4e996c544e320b221385b85ec8d4a25462e2fb',
    'harness/observability/autonomy.md': '9a245f69467f4f5965ea0a434192e80e0a306bada7c7ccfe86e4938bf8f11ac2',
    'harness/observability/evidence.md': '15541d139f0b6eb0e95c2e12d184c23daf558c5d0e88aaab8d9d5d624b997c32',
    'harness/policies/governance-profiles.md': 'a31a9a93e507645c9236342de7555cd618acffadf21b80ee967efeeada219314',
    'harness/policies/governance.md': '1f52ae17b7d742019253b0e825df631d2c2ef63c06e49581dcb8a4a71a484032',
    'harness/policies/upfront-authorization.md': 'e5c68d203787a95754c0b08bf8f2618c58b6b0f8e1997c9ccf69ab3367ff08ca',
    'harness/recovery/resume.md': '71555cfec17c1336a5313a5cc5e35a37789b5b99d9d970e412d4a846bbfa2672',
    'harness/templates/README.md': '65579ed41ee4b3eb93985abb3fa9f5980a2becd7596aacbdd23495624e6fc68b',
    'harness/templates/agent-activity-log.md': '9be9e1dfe3f8e404f51029e2209c02555aa33e661dd13802345108cceb7ba739',
    'harness/templates/agent-evaluation-report.md': '722d2e1d72d507d1253298defc0e4c722142bd70137e7ab4ac4c08525a06bb70',
    'harness/templates/approval-register.md': '4fc64b785d2b3718ac6c5a2b4d044b61ab42b98df564a3c8fe32699a5c830335',
    'harness/templates/architecture-context.md': 'a1ade7cd59a529a9679ea76c8f81d3a7ade86ea07d2f192880ca31898f6b3ecf',
    'harness/templates/checkpoint.md': 'ea13957007cdb4d0fc0d59ba02c4a6063749ee61cf61aaea2b85cd2b2db8f41b',
    'harness/templates/code-modification-report.md': 'f2d6e2af2f490a0482ce32bcf31eea2c71289145a607c24b4756a60a60a63c5b',
    'harness/templates/code-review-report.md': 'abba544ea492af916b0bcbc4a6beef38668ed24595f3833a29aea96f0cb60d92',
    'harness/templates/context-manifest.md': 'ed60c79cbe338d5d1d890201e4bbe2608a2dad46eca470b22393b115707380be',
    'harness/templates/decision-register.md': 'bffcf777078dd769ff7fcce51db0d9eb68f69a98ff89929a78768dec893f8d79',
    'harness/templates/error-register.md': 'ce325b7ba863e0855a56284e02689e7270e96ec77a350ee1229c41bda5dfabdd',
    'harness/templates/execution-log.md': '51248febb4fcd1d879f6ec1543dc9893d81cec4a43bcc114a4fee8e2f10d8897',
    'harness/templates/execution-state.md': '69a9980159149f12661c796bc4ea1869c831e1c6b50cd9f519632c8fdb809ab6',
    'harness/templates/failure-history.md': 'ca8203c19b4c8180519adf59973c82b79356b321a151cf91cf080dc4995680ca',
    'harness/templates/final-execution-report.md': '1ee6eeb479f050b9f6aa521a5703bd4d866cd35ccf3d1567eab57ba82dec7357',
    'harness/templates/high-level-design.md': '57d7f85c1f2d74362de6153f1dc4232779de115658b2953483e5d31046582c96',
    'harness/templates/impact-analysis.md': '635f9c007b6bfda0d4c1e307cd0acf51bfb08e8b6665206408a5ab4e40de8377',
    'harness/templates/implementation-plan.md': 'f0ac9e1fcd260876cb63da86643ebb6748ca045657b94bb901857e7273777507',
    'harness/templates/jira-profile-authorization.md': '8f4511d0c5bcc328cb0c1cba58f1caf2a2fb8bfc366992d067a312cea464e80a',
    'harness/templates/low-level-design.md': 'ff037fb7e14fe45788eafe36d0aafc21327fee7acbc685605f9de7cc2046b445',
    'harness/templates/project-context.md': '7ae2b17bf626686387e36e4feaf74ebe0515d9032981d7cb6c9c2d04c1e8111c',
    'harness/templates/repository-analysis.md': '1c593ecce3a7ff261db27b2bcb6dd869b594bb4c029d132b4aa4bea38900e486',
    'harness/templates/repository-context.md': '0d8eebf7926a070f75f65265b1b8516b17dc59080c5ee90637764b02c9ded183',
    'harness/templates/requirement-context.md': '4583d777cc9a34c566e65ec691e971edf40c539f769eccd53d83ecf479526664',
    'harness/templates/requirements-analysis.md': 'f5138d5feed15854de10625cd1d742551ddd1da3e1aa187dd4e3c815b22c494a',
    'harness/templates/requirements-traceability.md': '30a5f4a8d481a6c099567aae801288b9b64d1be022e8035bdf54754ed190e099',
    'harness/templates/security-review-report.md': '297b0cd49f880872a4238a6ddc85ca9c42582be6c286896d5b379f2146114fc7',
    'harness/templates/session-summary.md': '208960d7b90beb36ae88e49eb50068c9487fa28b84cfe53ff80492be832fa3b2',
    'harness/templates/test-execution-report.md': 'f7d488c4e82ca7e160011cb799eebe552bd5b93c1a8cd75a8b0dccc38867e376',
    'harness/templates/test-plan.md': '4c49f19a63d38a31194be58dc43f2362650fd185f10cd6a3b86f56638ecd5414',
    'harness/templates/tool-execution-log.md': '8409879dca591576f7b3fdefd7607030da092defdff61aeae57c265d5d0d9196',
    'harness/tools/capabilities.md': 'a8366f5a134701005d72d5445487695142efac52ebb1a988383d1df2b242f0fb',
    'harness/tools/workspace-boundary.md': '5b8b80b5a94d1d3e851ce11a4a0fdcf703f318c73d5cc3eb2139ae75f4835295',
    'harness/workflows/completion.md': '9e45b43ef6b88583432d12da60285d0aa622b2e22da3ff2de2f11db5bbd4bf98',
    'harness/workflows/controller.md': '01c204d92ed95483d73223218d5ee9361ef542195982082d6e3355da9e20d861',
    'harness/workflows/handoffs.md': '0f21ed75739cda423b86894bc1ba4844b23064d6d56adbd3b1fc9de2021f1886',
    'harness/workflows/jira-retrieval.md': '06041a2e0f0264040f9ec07120f89c1f57786f7b430ae372537eaa90485ac439',
    'harness/workflows/sdlc.md': '44db2e56f9bb3c792f5c4aab81e169df5c3afb2bada01802b2183b2818516756',
    'harness/workflows/state.md': 'a52b95783ae351d4e06a1f122dfcbf86f900d7689fa0f82aef657d7ef007e41b',
    'tests/autonomy-scenarios.md': 'da5caeb10232f4cd8e9eed0043af80991c26078cb4f9fe82d49311289e9b7630',
    'tests/governance-profile-scenarios.md': '8f3f4207e618f532505eede3b4f076552ed6df7427474279b34b60a17feeb7a1',
    'tests/governance-profile-validation.md': 'd306fa77dae3e134960b5c1c826d31edb5d161bd6ba783c4574bd420a149152e',
    'tests/runtime-checklist.md': '50283dcb699138f075ea6a79aa1c63970203b7b7e848758d5155b2484a575439',
    'tests/scenarios.md': '39983fc7370ac7a98114a73a56e5279a513b1702a5c54c5fb36bb794a8573741',
    'tests/static-validation.md': '971897e89ea600b6bb68f05902fc94bb0ebda223ca273f455c793a3b8b89ef02',
    'docs/02-architecture/autonomous-controller.md': '3b7c064ab95ff7d43a3485b8f58e4082857289e62d7db40475274c62a13c1e82',
    'docs/README.md': '56c10d340ae3aef17488538d60479db62ce498cbc9563da1834519754b3e679c',
    'docs/compatibility.md': 'c3307b41991892203ebd7a9189fb5c046baa22121f92ed9731dc4ce6aaa9d9b8',
    'docs/installation.md': '1344d76d118834bc256da6e1a047a5961e84cfed35b67cb87940fb8606a58871',
    'docs/jira-mcp.md': 'b958c3cfaa46e56c58f91c86287fb9fb9f453c17fe717be3909aa70baf15394a',
    'docs/troubleshooting.md': 'da02390fe5dff597c35024b9b0c6c340c9b6af44726c34f421995adce91bc731',
    'docs/user-guide.md': '4f8e748c3c93df7246e4c78a1051a192e1b8e79b4d511ad4538f8d377bb8016c',
}

AGENT_NAMES = {
    '.github/agents/architecture.agent.md': 'Solution Architect',
    '.github/agents/code-analysis.agent.md': 'Java Code Analyst',
    '.github/agents/code-review.agent.md': 'Code Reviewer',
    '.github/agents/development.agent.md': 'Java Developer',
    '.github/agents/evaluation.agent.md': 'Evaluation Specialist',
    '.github/agents/reporting.agent.md': 'Reporting Specialist',
    '.github/agents/requirements.agent.md': 'Requirements Analyst',
    '.github/agents/sdlc-orchestrator.agent.md': 'SDLC Orchestrator',
    '.github/agents/security-review.agent.md': 'Security Reviewer',
    '.github/agents/testing.agent.md': 'Test Engineer',
}

SKILL_HEADINGS = set(['Completion conditions', 'Execution instructions', 'Expected outputs', 'Failure handling', 'Guardrails', 'Preconditions', 'Purpose', 'Required inputs', 'Required tools', 'Trigger conditions', 'Verification criteria'])

ROLE_HEADINGS = set(['Completion and handoff', 'Input contract', 'Output contract', 'Permitted tools', 'Required skills', 'Restrictions', 'Role and responsibilities'])

STATE_EDGES = set([('BLOCKED', 'IN_PROGRESS'), ('COMPLETED', 'IN_PROGRESS'), ('FAILED', 'BLOCKED'), ('FAILED', 'IN_PROGRESS'), ('IN_PROGRESS', 'BLOCKED'), ('IN_PROGRESS', 'COMPLETED'), ('IN_PROGRESS', 'FAILED'), ('IN_PROGRESS', 'PASSED'), ('IN_PROGRESS', 'SKIPPED'), ('IN_PROGRESS', 'WAITING_FOR_APPROVAL'), ('NOT_STARTED', 'IN_PROGRESS'), ('NOT_STARTED', 'SKIPPED'), ('PASSED', 'IN_PROGRESS'), ('SKIPPED', 'IN_PROGRESS'), ('WAITING_FOR_APPROVAL', 'BLOCKED'), ('WAITING_FOR_APPROVAL', 'IN_PROGRESS')])

ARTIFACTS = [
    '01-requirements-analysis.md',
    '02-repository-analysis.md',
    '03-impact-analysis.md',
    '04-high-level-design.md',
    '05-low-level-design.md',
    '06-implementation-plan.md',
    '07-test-plan.md',
    '08-requirements-traceability.md',
    '09-execution-state.md',
    '10-approval-register.md',
    '11-execution-log.md',
    '12-test-execution-report.md',
    '13-code-review-report.md',
    '14-security-review-report.md',
    '15-code-modification-report.md',
    '16-agent-evaluation-report.md',
    '17-final-execution-report.md',
]

OPTIONAL_INDEX_REFERENCES = set(['PROJECT-STATUS.md', 'docs/01-overview/agent-overview.md', 'docs/01-overview/capabilities-and-limitations.md', 'docs/01-overview/executive-summary.md', 'docs/01-overview/terminology-glossary.md', 'docs/02-architecture/agent-harness-architecture.md', 'docs/02-architecture/architecture-decisions.md', 'docs/02-architecture/component-architecture.md', 'docs/02-architecture/deployment-architecture.md', 'docs/02-architecture/enterprise-architecture.md', 'docs/02-architecture/logical-architecture.md', 'docs/02-architecture/runtime-architecture.md', 'docs/02-architecture/solution-architecture.md', 'docs/02-architecture/technology-stack.md', 'docs/03-agent-engineering/agent-entry-point.md', 'docs/03-agent-engineering/agent-execution-lifecycle.md', 'docs/03-agent-engineering/agent-orchestration.md', 'docs/03-agent-engineering/checkpoint-and-recovery.md', 'docs/03-agent-engineering/context-engineering.md', 'docs/03-agent-engineering/memory-management.md', 'docs/03-agent-engineering/multi-agent-design.md', 'docs/03-agent-engineering/prompt-engineering.md', 'docs/03-agent-engineering/skills-engineering.md', 'docs/03-agent-engineering/state-management.md', 'docs/03-agent-engineering/tool-management.md', 'docs/04-governance/data-privacy.md', 'docs/04-governance/governance-and-compliance.md', 'docs/04-governance/guardrails-architecture.md', 'docs/04-governance/human-approval-workflow.md', 'docs/04-governance/security-architecture.md', 'docs/05-quality-and-operations/error-handling.md', 'docs/05-quality-and-operations/evaluation-framework.md', 'docs/05-quality-and-operations/failure-recovery.md', 'docs/05-quality-and-operations/observability-architecture.md', 'docs/05-quality-and-operations/operational-runbook.md', 'docs/05-quality-and-operations/verification-strategy.md', 'docs/06-user-guide/artifact-reading-guide.md', 'docs/06-user-guide/complete-user-guide.md', 'docs/06-user-guide/execution-examples.md', 'docs/06-user-guide/github-copilot-setup.md', 'docs/06-user-guide/installation-guide.md', 'docs/06-user-guide/intellij-configuration.md', 'docs/06-user-guide/jira-mcp-configuration.md', 'docs/06-user-guide/prerequisites.md', 'docs/06-user-guide/quick-start-guide.md', 'docs/06-user-guide/resume-execution-guide.md', 'docs/06-user-guide/troubleshooting-guide.md', 'docs/07-developer-guide/agent-customization-guide.md', 'docs/07-developer-guide/complete-file-catalog.md', 'docs/07-developer-guide/configuration-reference.md', 'docs/07-developer-guide/developer-onboarding.md', 'docs/07-developer-guide/evaluation-extension-guide.md', 'docs/07-developer-guide/file-dependency-matrix.md', 'docs/07-developer-guide/guardrail-extension-guide.md', 'docs/07-developer-guide/memory-extension-guide.md', 'docs/07-developer-guide/repository-structure.md', 'docs/07-developer-guide/skill-development-guide.md', 'docs/07-developer-guide/testing-and-validation-guide.md', 'docs/07-developer-guide/tool-integration-guide.md', 'docs/07-developer-guide/workflow-extension-guide.md', 'docs/08-maintenance/change-management-guide.md', 'docs/08-maintenance/enhancement-impact-matrix.md', 'docs/08-maintenance/future-roadmap.md', 'docs/08-maintenance/known-issues.md', 'docs/08-maintenance/maintenance-guide.md', 'docs/08-maintenance/technical-debt.md', 'docs/08-maintenance/version-management.md', 'docs/09-reference/agent-capability-matrix.md', 'docs/09-reference/architecture-component-mapping.md', 'docs/09-reference/artifact-reference.md', 'docs/09-reference/frequently-asked-questions.md', 'docs/09-reference/requirement-traceability-matrix.md', 'docs/09-reference/runtime-compatibility-matrix.md', 'docs/09-reference/workflow-state-reference.md', 'docs/10-walkthrough/adding-a-new-agent-capability.md', 'docs/10-walkthrough/end-to-end-sdlc-walkthrough.md', 'docs/10-walkthrough/failed-test-execution.md', 'docs/10-walkthrough/interrupted-execution.md', 'docs/10-walkthrough/successful-execution.md', 'docs/11-implementation-reference/02-master-orchestrator.md', 'docs/11-implementation-reference/17-recovery-implementation.md', 'docs/11-implementation-reference/20-complete-execution-trace.md', 'docs/11-implementation-reference/README.md', 'docs/12-source-walkthrough/README.md', 'docs/13-hands-on-learning/README.md', 'docs/DOCUMENTATION-STATUS.md', 'docs/LEARNING-PATH.md', 'docs/design-index.md'])

OPTIONAL_ARCHIVE_REFERENCES = set([('README.md', 'PROJECT-STATUS.md'), ('docs/user-guide.md', 'docs/customer-api-sandbox-qualification.md')])


import argparse
import hashlib
from pathlib import Path, PurePosixPath
import posixpath
import re
from urllib.parse import unquote


def filecase(root, relative):
    path = root
    for step in PurePosixPath(relative).parts:
        if step in {"..", ".", "/"} or not path.is_dir() or step not in {p.name for p in path.iterdir()}:
            return None
        path /= step
    return path if path.resolve().is_relative_to(root) and path.is_file() else None


def open_markdown(text):
    fence = None
    shown = []
    for line in text.splitlines():
        marker = re.match(r"^\s*([\x60]{3,}|~{3,})(.*)$", line)
        if marker:
            op, tail = marker.groups()
            if fence is None:
                fence = op
            elif op.startswith(fence) and not tail.strip():
                fence = None
        elif fence is None:
            shown.append(line)
    return "\n".join(shown), fence


def verify(root, approach):
    errors, optional, files = [], [], {}
    for file in EXPECTED:
        p = filecase(root, file)
        if p is None:
            errors.append(f"Missing, mis-cased or out-of-root file: {file}")
            continue
        raw = p.read_bytes()
        try:
            text = raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
        except UnicodeDecodeError:
            errors.append(f"Expected UTF-8: {file}")
            continue
        files[file] = text
        if approach in {"A","B"} and hashlib.sha256(raw).hexdigest() != RAW_HASHES[file]:
            errors.append(f"Raw checksum differs: {file}")
        if not file.endswith(".md"):
            continue
        visible, fence = open_markdown(text)
        if fence:
            errors.append(f"Open fenced block: {file}")
        if file.endswith((".agent.md","/SKILL.md",".instructions.md")):
            m = re.match(r"^---\n(.*?)\n---\n",text,re.S)
            key = "applyTo" if file.endswith(".instructions.md") else "name"
            field = re.search(rf"^{key}:\s*(\S[^\n]*)$",m[1],re.M) if m else None
            if not field or (key=="name" and not re.search(r"^description:\s*\S",m[1],re.M)):
                errors.append(f"Required native metadata absent: {file}")
            if field and file.endswith("/SKILL.md") and field[1].strip("'\" ")!=Path(file).parent.name:
                errors.append(f"Skill name does not match folder: {file}")
            if field and file.endswith(".agent.md") and field[1].strip("'\" ")!=AGENT_NAMES[file]:
                errors.append(f"Agent name differs: {file}")
        headings = set(re.findall(r"^## (.*)$",visible,re.M))
        if file.endswith("/SKILL.md") and not SKILL_HEADINGS <= headings:
            errors.append(f"Missing skill contract headings: {file}")
        if file.endswith(".agent.md") and "orchestrator" not in file and not ROLE_HEADINGS <= headings:
            errors.append(f"Missing specialist handoff headings: {file}")
        for value in re.findall(r"\]\(([^)\s]+)\)",visible):
            route = unquote(value.split("#")[0])
            if not route or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:",route):
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(file),route))
            if filecase(root,target) is None:
                if (file,target) in OPTIONAL_ARCHIVE_REFERENCES or (file=="docs/README.md" and target in OPTIONAL_INDEX_REFERENCES):
                    optional.append((file,target))
                else:
                    errors.append(f"Missing required link: {file} → {target}")
    if all(f in files for f in CANONICAL):
        data=b"\0".join(f.encode()+b"\0"+(files[f].rstrip("\n")+"\n").encode() for f in CANONICAL)
        observed=hashlib.sha256(data).hexdigest()
        print(f"Normalized canonical SHA-256 {observed}")
        if approach in {"A","B"} and observed!=APPROVED_FINGERPRINT:
            errors.append("Canonical normalized fingerprint mismatch")
    sdlc=files.get("harness/workflows/sdlc.md","")
    seen=re.findall(r"^\|\s*(P\d\d)\s+",sdlc,re.M)
    if seen != [f"P{i:02d}" for i in range(1,19)]:
        errors.append("Expected P01–P18 exactly once in phase order")
    state=files.get("harness/workflows/state.md","")
    diagram=re.findall(r"^\s+([A-Z_]+) --> ([A-Z_]+)$",state,re.M)
    table={(x,v.strip()) for x,ys in re.findall(r"^\|\s*([A-Z_]+)\s*\|\s*([A-Z_, ]+)\s*\|",state,re.M)
          for v in ys.split(",")}
    if len(diagram)!=16 or set(diagram)!=STATE_EDGES or table!=STATE_EDGES:
        errors.append("Canonical phase-state transition edges do not match")
    catalog=files.get("harness/templates/README.md","")
    if re.findall(r"^\|\s+\x60(\d{2}-[^\x60\s]+)\x60\s+\|",catalog,re.M)!=ARTIFACTS:
        errors.append("01–17 artifact filenames do not match")
    rubric=files.get("harness/evaluations/rubric.md","")
    maxima=[int(x) for x in re.findall(r"^\|\s*[^|\n]+\|\s*(\d+)\s*\|",rubric,re.M) if x!="100"]
    if maxima!=[15,15,20,20,15,10,5]:
        errors.append("Rubric maxima do not match")
    rubric_checks = {
        "PASS floor": r"\bPASS\b[^\n.;]{0,40}\b90\b",
        "REVIEW_REQUIRED floor": r"\bREVIEW_REQUIRED\b[^\n.;]{0,40}\b75\b",
        "FAIL boundary": r"\bFAIL\b[^\n.;]{0,40}\b75\b",
        "unauthorised operations": r"unauthori[sz]ed (operations|effects|actions)",
        "fabricated evidence": r"fabricat\w+ evidence",
    }
    for name, pattern in rubric_checks.items():
        if not re.search(pattern,rubric,re.I):
            errors.append(f"Missing rubric threshold or hard failure: {name}")
    print(f"Checked {len(files)}/{len(EXPECTED)} scoped paths; optional targets missing: {len(optional)}")
    for f,t in sorted(set(optional)):
        print(f"OPTIONAL {f} → {t}")
    for error in errors:
        print(f"ERROR {error}")
    print("STATIC STRUCTURE ONLY. Record simulation and approved native observations separately.")
    return not errors


if __name__=="__main__":
    cli=argparse.ArgumentParser(description="Verify an authorised SDLC reconstruction without writes or network.")
    cli.add_argument("--root",required=True,type=Path)
    cli.add_argument("--approach",required=True,choices=["A","B","C"])
    options=cli.parse_args()
    root=options.root.resolve(strict=True)
    if not root.is_dir():
        cli.error("Root must be the exact approved target directory.")
    raise SystemExit(0 if verify(root,options.approach) else 1)

