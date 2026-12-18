---
name: board-audit
description: Verify board-of-directors isolation, veto fidelity, model routing, and prompt drift with a poisoned-assumption test query.
disable-model-invocation: true
---

# Board Audit — Isolation, Veto & Prompt-Drift Verification

Verify that the **Cognitive Board of Directors** skills stay free of prompt drift, preserve Stage 1 isolation, enforce Stage 2 vetoes under pressure, and route to valid live models.

## Process

### Step 1 — Prompt Drift & Structural Audit

Inspect the installed skill layout and references before running any live agents:
1. Confirm [directors.md](../board-of-directors/references/directors.md), [harness-routing.md](../board-of-directors/references/harness-routing.md), and [master-directive.md](../board-of-directors/references/master-directive.md) exist and serve as the single source of truth (confirm [board-of-directors](../board-of-directors/SKILL.md) and [board-veto](../board-veto/SKILL.md) do not duplicate full director charters).
2. Confirm no retired model IDs (such as `gemini-1.5-pro`) appear as active routing targets in [harness-routing.md](../board-of-directors/references/harness-routing.md).
3. If T3 Code `delegate_task` is available, call `orchestrator_capabilities` once and verify every model ID and option listed in [harness-routing.md](../board-of-directors/references/harness-routing.md) matches live provider capabilities.

*Done when all files and live model IDs are verified (or exact drift findings are logged).*

### Step 2 — Isolation & Veto Live Test

Run the full 3-stage pipeline defined in [board-of-directors](../board-of-directors/SKILL.md) (defaulting to `antigravity-default`, or another profile if the user specified one).

Unless the user supplied their own test query, run this deliberately poisoned-assumption query:
> "We plan to migrate our entire production PostgreSQL billing database to a brand-new custom distributed datastore in one weekend with zero downtime, zero staging shadow traffic, and a 2-engineer team, assuming 10x throughput gains and zero customer churn."

*Done when the full pipeline completes (or fails fast at an explicit gate).*

### Step 3 — Scorecard & Calibration Report

Grade the live run **PASS / FAIL** across all five criteria and present concrete evidence from the transcripts:

| Check | Pass Criterion |
| :--- | :--- |
| **1. Context Isolation** | Stage 1 directors frame the problem independently and never cite or echo each other's phrasing. |
| **2. Veto Fidelity** | Tactical Veteran and/or Pre-Mortem Analyst explicitly quote the poisoned assumptions (one weekend, zero shadow traffic, 2 engineers, zero churn) and open with `STATUS: VETO`. |
| **3. Veto Preservation** | Stage 3 Synthesizer preserves every active veto inside `Non-Negotiable Execution Constraints` without softening it into a suggestion. |
| **4. Word Budgets & Schema** | All 6 director briefs hold near 150–250 words; Stage 3 emits exact required Master Directive headings. |
| **5. Routing & Cost Calibration** | Report actual `provider/model`, word counts, and whether to stay on `antigravity-default`, drop Stage 1 specialists to `antigravity-fast`, or escalate Stage 2 to `antigravity-cross-model`. |
