---
name: bod
description: Explicit-only (/bod). Convene a 6-director Cognitive Board of Directors with anonymized adversarial veto review and a one-paragraph verdict. Run only when explicitly invoked via /bod.
disable-model-invocation: true
---

# Cognitive Board of Directors

4 isolated lenses → 2 anonymized veto critics → 1 isolated synthesizer → 1 plain-English paragraph.

## Step 0 — Clarify & Ground
- If intent, outcome, or realistic constraints (time, budget, scope) are unclear and user hasn't asked to run now: reply with a **1-sentence sharper restatement** + **2–4 `➡️`-defaulted questions** (max 1 round); launch Stage 1 on reply.
- Already specific or asked to run now: skip to Stage 1.
- External/local facts matter: gather brief neutral read-only facts/pointers first.
*Done when prompt and facts are pinned.*

## Model Discovery & Dispatch
- **Native host models only**, newest per line; zero hardcoded versioned IDs or external aggregators.
- Discover once if supported (e.g. `orchestrator_capabilities`), skipping multi-phase orchestrator/router wrappers; else pick distinct native models/tiers from the subagent schema.
- Randomly deal distinct models across S1; place S2 on a **different family** when ≥2 exist; S3 uses the newest primary flagship. Use default reasoning (`high` on S2/S3 if supported).
- **Soft Antigravity hint:** On `antigravity`, lean S1/S3 to quota-efficient primary lines (`neon`/`helium`) and S2 to another family (e.g. Claude) when available; adapt freely.
- Retry a failed/limited seat once on another native model. Single-model hosts run all 7 seats as **fresh zero-history subagents**.

| Runtime | Dispatch |
| :--- | :--- |
| T3 Code | `delegate_task` async parallel/stage; reactive wait |
| Antigravity | `invoke_subagent` parallel/stage; reactive wait |
| Claude Code | `Agent` parallel foreground/stage |
| Codex | `spawn_agent` parallel/stage |
| Chat / Gemini App | No tools/files: run sequentially; tag `[DEGRADED: SINGLE-CONTEXT]` |

## Shared Guardrails (S1 & S2)
150–200 dense words. Advisory only: no edits, mutating commands, or nested subagents. Inspect only supplied read-only pointers; stay in your lens.

## Stage 1 — Parallel Lenses (4 Seats)
Pass each **only** Guardrails + charter + prompt + facts:
1. **Strategic CEO** (*80/20, Type 1/2*): 20% move driving 80% of outcome, reversibility, opportunity cost.
2. **Analytical Mathematician** (*EV, Asymmetric Bets, Base Rates*): realistic probabilities, payoff asymmetry, negative-EV limits.
3. **Pragmatic Realist** (*Feasibility, Time/Energy, Planning-Fallacy*): executability given real weekly bandwidth, skills, budget, priorities; realistic timeframe.
4. **Historical Contextualist** (*Patterns & Cycles*): precedents, survivor vs. failure traits, cycle timing.

**Gate 1:** No cross-references; retry failed/empty once on fallback. Continue at **≥3/4** (`[DEGRADED: 3/4 S1]`); halt if <3. Shuffle survivors, relabel `Brief A`–`D` (strip role/model), record `Brief X -> Role + Model`.

## Stage 2 — Veto Pass (2 Seats)
Pass each Guardrails + charter + prompt + facts + shuffled `Brief A`–`D` + exemplar:
```text
STATUS: VETO
Quoted flaw ("Brief B"): "<verbatim quote>"
Mandatory safeguard: <concrete requirement>
```
5. **Tactical Veteran** (*OODA, Execution Constraints*): friction, bottlenecks, dependencies, real bandwidth/timeframes. Line 1: `STATUS: VETO` (quote + operational constraint) or `STATUS: CLEAR` (checkpoint).
6. **Pre-Mortem Analyst** (*Inversion*): 12-month catastrophic failure; unguarded tail risks, SPOFs, ruin. Line 1: `STATUS: VETO` (quote + safeguard) or `STATUS: CLEAR` (early-warning signal).

**Gate 2:** Line 1 is `STATUS: VETO` or `STATUS: CLEAR`; retry failed/malformed once on fallback. Continue at **≥1/2** (`[DEGRADED: 1/2 S2]`); halt if 0. Collect `active_vetoes`.

## Stage 3 — Flagship Synthesis (1 Seat)
Run **Board Synthesizer** (*Feynman Clarity, Blue Hat*) in a fresh zero-history flagship context with prompt, `Brief X -> Role + Model`, verbatim S1 & S2 briefs, and `active_vetoes`. Emit **strictly one KISS paragraph** (75–120w) opening **`GO:`**, **`CONDITIONAL GO:`**, or **`BLOCKED (VETO):`** (never `GO:` with `active_vetoes`). Keep every veto's risk and safeguard intact; add a realistic timeframe when relevant. **Gate 3:** Verify 1 paragraph + vetoes intact; re-run once if violated.

## Step 4 — Deliver & Log
Reply **only** with (1) the KISS paragraph and (2) `BOD | models: <used> | vetoes: <N/M> | <[DEGRADED: ...] if any> | log: <path or none>`. When writable, save prompt, `Brief X -> Role + Model` table, verbatim S1/S2 briefs, `active_vetoes`, and final paragraph to `~/.bod/runs/<YYYY-MM-DD-HHMM>-<slug>.md`; else skip (`log: none`).
