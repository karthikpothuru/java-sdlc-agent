# Technical debt

| Debt | Consequence | Proposed work |
|---|---|---|
| Markdown state validation depends on the model | Semantically plausible but inconsistent ledger entries | Add versioned, read-only contract checks before proposing any writer |
| No trustworthy automatic time or event capture | Incomplete chronology and uncertain effects | Integrate approved clock/tool audit and bounded correlation IDs |
| No lock or atomic write guarantee | Torn files and competing writers can create uncertainty | Prototype protected storage and durable concurrency controls if required |
| Unverified integrations and target portability | Behavior changes by host, plugin and network policy | Build evidence matrix and run synthetic denial and recovery cases |
| Run scope boundaries are behavioral | Paths may be misresolved by tools | Enforce actual isolation and retain independent incident evidence |

See [known persistence limits](../../harness/memory/model.md#limitations), [observed findings](known-issues.md) and [maturity roadmap](future-roadmap.md).
