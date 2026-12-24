# SkyLyn · Shared decision request register / 统一待裁决问题登记

Development coordination only. Not a new specification, not a backlog of all research gaps. See [Decision Workflow](../research/DECISION-WORKFLOW.zh.md) ([English](../research/DECISION-WORKFLOW.md)). No pending request is asserted by this initial register; existing research gaps remain in their original documents and `knowledge.py decision --open`.

Before asking about a material unresolved design delta, search the decision index AND existing requests. Reuse a relevant request ID rather than create another. Record only genuinely submitted, cross-session relevant requests, with safe summary and an existing proposal/issue/source locator, not private transcripts. Use a stable REQ-001, REQ-002, ...; do not recycle IDs. Engineering choices delegated to the developer do not belong here. A paused, rejected or cancelled request is not silently reopened. No reply is PENDING, not approval or rejection.

Status: PENDING; ANSWERED (link canonical decision IDs, do not restate the answer here); REJECTED; PAUSED; CANCELLED. State changes require actual explicit user evidence; a later decision authorizes only its expressed scope. Preserve Git history and source locators. For an answered request update/refresh the canonical decision index; for other explicit state changes record the actual decision locator without inventing approval. Keep this table as the coordination index, not the canonical answer store.

| ID | State | Topic | Prior decision IDs (comma-separated or -) | Actual unresolved delta / question | Proposal or actual state-change source | Answer decision IDs (comma-separated or -) |
|---|---|---|---|---|---|---|

For new rows, use the [question template](../../skills/skylyn-development/assets/decision-question-template.md) in the existing proposal/issue; do not add a report file per ordinary task. Run reviewed refresh and validation to make the requests discoverable.
