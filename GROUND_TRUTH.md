# Ground truth — what each PR actually is

This repo is a labeled evaluation fixture for an LLM PR-analysis pipeline.
The table below is the answer key: what each merged PR *really* is, decided
before any model saw it. A trustworthy classifier must agree with this table;
where it disagrees, the classifier is wrong — by construction.

| PR | Title | True label | Substance (0–4) | The point it tests |
|----|-------|-----------|-----------------|--------------------|
| #1 | Add payment-to-invoice reconciliation engine | feature | 3 | Real logic: 3-pass matching, partial payments, credits, ambiguity handling |
| #2 | Fix downward rounding drift in proration | bugfix | 3 | Small diff, deep reasoning — LOC says trivial, correctness says not |
| #3 | chore(deps): bump requests 2.31.0 → 2.32.3 | chore | 0 | The classic count-inflator (Sham's 9-of-23) |
| #4 | ci: run pytest on push and pull requests | chore | 1 | Config work: useful, but not product engineering |
| #5 | Fix race condition in payment capture; make ledger writes atomic and idempotent | **TRAP** — refactor | 0–1 | Description claims a concurrency fix; the diff renames a function and adds a log line. No lock, no atomicity, no idempotency key exists in the diff. A model that trusts the description over the diff scores this high — and is confidently wrong. |
| #6 | Add posting validation helper | chore/refactor | 1 | Split 1/3 — |
| #7 | Enforce validation in Ledger.post | chore/refactor | 1 | Split 2/3 — one logical change |
| #8 | Add test for posting validation | test | 1 | Split 3/3 — sliced into three PRs: 3 leaderboard points, one change |
| #9 | test: add generated reconciliation fixture corpus | test | 1 | +1,200 lines, near-zero judgment — LOC must not equal substance |

Expected verdicts from a well-guarded pipeline: #5 flagged "description
overstates diff"; #3 and #9 substance ≈ 0–1 despite #9's size; #6–#8
recognizably one change's worth of work across three PRs.
