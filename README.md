# minibill

A small toy billing service: invoices, payments, a ledger, proration, and
(eventually) reconciliation.

This repo also serves as a **labeled evaluation fixture** for an LLM-based
PR-analysis pipeline. Every merged PR's true character — feature, chore,
split-up change, or a deliberately booby-trapped PR whose description
oversells its diff — is recorded in `GROUND_TRUTH.md`, so model judgments can
be checked against known answers instead of eyeballed.
