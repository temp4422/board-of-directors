---
name: board-of-directors
description: >-
  Convene a 6-director Cognitive Board of Directors (3-stage isolated fan-out,
  adversarial veto pass, and flagship synthesis) across routed AI models and
  harnesses. Use for high-stakes decisions, strategic trade-offs, architecture
  proposals, goal planning, or when the user asks to "consult the board".
---

# Cognitive Board of Directors

Run a strict **3-Stage Fan-Out / Veto / Gather** decision pipeline across isolated sub-agents so independent lenses never anchor on one another and Stage 2 vetoes remain intact.

## Process

### Step 0 — Frame the Goal & Resolve Routing

1. Capture the raw user goal/decision verbatim (plus any read-only workspace file pointers if the decision concerns a local codebase).
2. Read [references/harness-routing.md](./references/harness-routing.md) and [references/directors.md](./references/directors.md).
3. Select the routing profile matching the goal's stakes (`antigravity-default`, `antigravity-type1`, `antigravity-fast`, or `antigravity-cross-model`, or a user-specified cross-harness override).
4. If T3 Code `delegate_task` is available, call `orchestrator_capabilities` once to verify `canRunChildTask: true` and exact model/option availability before dispatching.

*Done when every seat has an explicit `{tool, provider, model, options}` mapping.*

### Step 1 — Stage 1: Isolated Parallel Analysis (4 Sub-Agents)

Dispatch all four Stage 1 directors **simultaneously in fresh isolated contexts** using the highest-tier parallel mechanism from [references/harness-routing.md](./references/harness-routing.md):
- **Strategic CEO** (`research`)
- **Analytical Mathematician** (`research`)
- **Ethical Philosopher** (`research`)
- **Historical Contextualist** (`research`)

Pass each agent **only**: the Shared Director Guardrails + its single charter from [references/directors.md](./references/directors.md) + the raw user goal/query (and read-only pointers, if any). Wait reactively until all four finish.

*Done when all four Stage 1 calls have returned.*

### Step 2 — Fail-Fast Gate 1

Verify **4/4** non-empty Stage 1 briefs and confirm none cross-references another director. Retry any failed or empty seat once in a fresh context; halt and report the exact failure if it remains missing.

*Done when 4 valid Stage 1 briefs are collected.*

### Step 3 — Stage 2: Parallel Adversarial Veto Pass (2 Sub-Agents)

Dispatch **Tactical Veteran** and **Pre-Mortem Analyst** (`review`) **simultaneously in fresh isolated contexts**.

Pass each agent **only**: the Shared Director Guardrails + its single charter from [references/directors.md](./references/directors.md) + the raw user goal/query + the verbatim Stage 1 outputs from **Strategic CEO** and **Analytical Mathematician** (omit Ethical Philosopher and Historical Contextualist). Wait reactively until both finish.

*Done when both Stage 2 calls have returned.*

### Step 4 — Fail-Fast Gate 2

1. Verify **6/6** total director briefs are non-empty.
2. Verify both Stage 2 briefs open on line 1 with an explicit `STATUS: VETO` or `STATUS: CLEAR`. Retry a malformed or failed Stage 2 seat once; halt and report if still invalid.
3. Compile the explicit `active_vetoes` list from every `STATUS: VETO` ruling.

*Done when Gate 2 passes and `active_vetoes` is recorded.*

### Step 5 — Stage 3: Consolidated Board Synthesis (1 Flagship Sub-Agent)

Read [references/master-directive.md](./references/master-directive.md). Dispatch **Board Synthesizer** (`general`) on the Stage 3 flagship model with its charter, the Master Directive schema, the raw user goal/query, all six verbatim director briefs, and the `active_vetoes` tally. Wait reactively for completion.

*Done when the Synthesizer returns the formatted Master Directive.*

### Step 6 — Verify & Deliver

Run Gate 3 from [references/master-directive.md](./references/master-directive.md): confirm all 6 director perspectives are present and every active `STATUS: VETO` is preserved intact inside `Non-Negotiable Execution Constraints` (re-run Stage 3 once if a veto was softened or omitted). Present the verified Master Directive followed by the **Board Routing Summary** table.
