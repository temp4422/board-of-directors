---
name: board-veto
description: >-
  Run a fast 2-agent adversarial veto pass (Tactical Veteran + Pre-Mortem Analyst)
  in parallel on an existing plan, spec, or proposal to surface ground friction and
  catrophic tail risks with explicit STATUS: VETO rulings. Use when the user asks
  for a pre-mortem, red-team, or veto check without running the full board.
---

# Board Veto — Fast 2-Agent Adversarial Pass

Stress-test an already-drafted plan, spec, or architecture proposal using only Stage 2 of the Cognitive Board (**Tactical Veteran** + **Pre-Mortem Analyst**) to catch execution friction and unguarded tail risks in two parallel calls instead of seven.

## Process

### Step 1 — Pin Target & Load Shared References

1. Capture the target plan, spec, or proposal (inline text or read-only file pointers).
2. Read the Shared Director Guardrails and the **Tactical Veteran** + **Pre-Mortem Analyst** charters in [directors.md](../board-of-directors/references/directors.md), plus dispatch rules in [harness-routing.md](../board-of-directors/references/harness-routing.md).
   - If the sibling `board-of-directors` references are missing, stop and tell the user that `board-of-directors` must be installed alongside `board-veto`.
3. Select the routing profile for the proposal's stakes: prefer `antigravity-cross-model` or `antigravity-type1` for irreversible high-stakes plans, and `antigravity-default` for standard plans. If using `delegate_task`, call `orchestrator_capabilities` once to confirm model availability.

*Done when the target proposal is pinned and both Stage 2 seats are mapped.*

### Step 2 — Dispatch Parallel Veto Critics (2 Sub-Agents)

Launch **Tactical Veteran** and **Pre-Mortem Analyst** (`role: "review"`) **simultaneously in fresh isolated contexts**.

Pass each critic **only**:
- Shared Director Guardrails + its own charter from [directors.md](../board-of-directors/references/directors.md).
- The pinned proposal/plan/spec (instructing it to treat the supplied proposal as the Stage 1 plan under review).

Wait reactively until both critics finish.

*Done when both Stage 2 calls have returned.*

### Step 3 — Fail-Fast Veto Gate

Verify **2/2** non-empty responses, each opening on line 1 with `STATUS: VETO` or `STATUS: CLEAR` and staying within the 150–250 word budget. Retry a failed or malformed seat once in a fresh context; halt and report if still missing.

*Done when both rulings have valid status lines.*

### Step 4 — Report Verdict & Safeguards

Deliver the output directly without softening or suppressing any active veto:
1. **Veto Verdict:** Declare **VETO ACTIVE** (if either seat returned `STATUS: VETO`) or **CLEAR** (if both returned `STATUS: CLEAR`), listing each non-negotiable operational constraint or tail-risk safeguard required.
2. **Critic Briefs:** Present **Tactical Veteran** and **Pre-Mortem Analyst** verbatim side-by-side under clear subheadings.
3. **Routing Footer:** Append a 2-row table showing `Critic | Harness / Model | Status / Words`.
