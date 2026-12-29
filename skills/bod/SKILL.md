---
name: bod
description: Explicit-only (/bod). Convene a 6-director Cognitive Board of Directors with parallel risk-ledger review and an accountable Executive Brief. Run only when explicitly invoked via /bod.
disable-model-invocation: true
---

# Cognitive Board of Directors

Step 0 clarify & neutralize → Stage 1 (6 isolated parallel seats: 4 lenses + 2 risk critics) → Stage 2 (1 isolated flagship synthesizer) → concise Executive Brief.

## Step 0 — Clarify, Neutralize & Ground
- **Soft Non-Decision Guard:** If invoked on a pure coding/implementation bug, deterministic factual lookup, or a decision missing critical private numbers (runway, deal terms, core metrics), pause once in 1–2 sentences naming the prerequisite action or missing facts. Proceed normally if the user says *"run it anyway"*.
- **1-Round Mini-Grill:** If intent, outcome, or real constraints (time, budget, scope) are unclear and the user hasn't asked to run now, reply once with a **1-sentence sharper restatement** + **2–4 brief `➡️`-defaulted questions** (conservative defaults explicitly marked as editable assumptions), then launch Stage 1 on reply. Skip if already specific or the user says *"just run it"*.
- **Anti-Sycophancy Neutralizer & Split:** Strip leading or confirmation-biased phrasing into a neutral decision statement before dispatching Stage 1. Separate `[FACTS]` from `[ASSUMPTIONS]`.
- **Capped Grounding Digest:** Treat every domain identically (no automatic repo-inspection bias). Only when external or local facts are explicitly relevant or supplied, run at most 2–3 quick read-only lookups and compile **one concise neutral fact digest** passed to all 6 seats so subagents do not redundantly re-read files.

*Done when the neutral brief, `[FACTS]`/`[ASSUMPTIONS]`, and optional digest are pinned.*

## Model Discovery & Dispatch
- **Native host models only**, newest per line; zero hardcoded versioned IDs, host codenames, or external aggregators.
- Discover once if supported (e.g., `orchestrator_capabilities`), skipping multi-phase orchestrator/router wrappers; otherwise inspect native tiers from the subagent tool schema.
- **Capability floor:** Exclude tiny/lite tiers (`haiku`, `flash_lite`, `mini`, `nano`) across all seats unless the user asks for fast/cheap mode or no stronger models exist.
- **Cross-family spread:** Spread distinct strong model families across the 6 Stage 1 seats when ≥2 families exist, placing the 2 Risk Critics on a **different family** from the Stage 2 Synthesizer. Run Stage 2 Synthesizer on the newest primary flagship (`high` reasoning if supported; default reasoning on lenses, `high` on critics if supported). On single-family hosts, run all 7 seats on strong/balanced native tiers as fresh zero-history subagents.
- Retry a failed, rate-limited, or malformed seat once on another qualifying native model.

| Runtime | Dispatch |
| :--- | :--- |
| T3 Code | `delegate_task` async parallel/stage (`isolation: "shared"`, `role: "research"` lenses, `"review"` critics, `"general"` synthesizer); reactive wait |
| Antigravity | `invoke_subagent` parallel/stage (`TypeName: "research"` read-only when no web fetch needed, else advisory-only `self`); reactive wait |
| Claude Code | `Agent` parallel foreground/stage (read-only advisory) |
| Codex | `spawn_agent` parallel/stage |
| OpenCode | `task` parallel/stage (read-only advisory) |
| Cursor / other subagent hosts | Native parallel subagent dispatch per stage (read-only advisory) |
| Single-context chat (no subagent tools) | Run all 6 lenses + risk ledgers cleanly in order and synthesize directly; tag `[DEGRADED: SINGLE-CONTEXT]` (for Gemini Gems, ChatGPT, or Claude Projects, prefer `STANDALONE.md`) |

## Shared Guardrails (All 6 Stage 1 Seats)
- **No artificial length cap:** Write densely, concretely, and proportionately to the decision's complexity; cut filler and repetition.
- **Advisory only:** Zero file edits, mutating commands, or nested subagents. Inspect only supplied read-only digest/pointers.
- **Lens discipline:** Stay strictly inside your assigned charter. Never summarize other viewpoints or drift into generic consensus.

## Stage 1 — 6 Parallel Isolated Seats
Dispatch all 6 seats simultaneously in fresh zero-history contexts. Pass each **only**: Shared Guardrails + its single charter below + neutralized prompt + `[FACTS]`/`[ASSUMPTIONS]` + optional digest.

### Perspective Lenses (4 Seats)
1. **Strategist** (*80/20, Type 1/2, Option-C Reframing*): Identify the 20% move driving 80% of the outcome, classify reversibility (Type 1 one-way door vs. Type 2 two-way door), and name the primary opportunity cost. Explicitly challenge the framing to see if a higher-leverage **Option C** exists outside the stated choices. Deliver one decisive strategic stance.
2. **Quant / Decision Theorist** (*Break-Even Math, Base Rates, Value of Information*): Avoid fabricated probabilities; compute break-even thresholds, payoff asymmetry, and grounded reference-class base rates (tagging `[ESTIMATE]` vs. `[FACT]`). Flag any unstated numerical assumption that flips expected value negative. Name the single cheapest test with the highest Value of Information (VoI).
3. **Systems & Regret Analyst** (*Second-Order Effects, Incentives, Ethics & 5-Year Regret*): Trace second-order consequences—how users, competitors, teammates, or counterparties adapt and what perverse incentives (Goodhart's Law) or hidden externalized costs emerge. Assess trust, ethical defensibility, and 5-year regret minimization. Name who carries hidden downside and whether the path stays defensible over time.
4. **Historical Contextualist** (*Precedents & Cycle Timing*): Anchor the decision in concrete documented historical, organizational, or technological precedents rather than vague platitudes. Name the closest structural parallel and what separated survivors from casualties in similar bets. State what current cycle timing implies for acting now versus waiting.

### Soft Risk-Ledger Critics (2 Seats)
No hard veto. Both critics emit a compact **Risk Ledger** rating each distinct risk `HIGH`, `MED`, or `LOW` with a concrete mitigation or tripwire. Cap `HIGH` risks at **at most 1–2 per critic**, reserving `HIGH` strictly for evidenced, material, or hard-to-reverse downside—never routine uncertainty. Include this balanced format exemplar in both critic dispatches:

```text
RISK LEDGER
- [HIGH] <concrete evidenced material/irreversible risk> -> Mitigation: <specific safeguard or check>
- [MED] <manageable execution or uncertainty risk> -> Mitigation: <practical adjustment or checkpoint>
- [LOW] <minor bounded risk> -> Tripwire: <early-warning signal to watch>
```

5. **Execution Realist** (*Bandwidth, Dependencies, Timeframes & Speed-to-Signal*): Stress-test real-world executability against actual weekly bandwidth, skills, budget, hidden dependencies, and planning-fallacy timelines. Equally flag over-engineering, slow bureaucracy, or premature complexity that delays signal. Emit a calibrated `HIGH / MED / LOW` risk ledger with concrete operational mitigations and a realistic timeframe.
6. **Pre-Mortem Analyst** (*Dual Inversion & Blind-Spot Hunt*): Run dual 12-month inversion—assume catastrophic failure from **acting** (ruin scenarios, single points of failure, irreversible blast radius) AND serious harm from **inaction or delay** (missed window, compounding decay). Surface critical unexamined assumptions or omissions. Emit a calibrated `HIGH / MED / LOW` risk ledger with concrete safeguards and early-warning tripwires.

**Gate 1 (Fan-Out Quorum):** Confirm non-empty responses, zero cross-references between seats, and valid `HIGH / MED / LOW` risk ledgers from the Risk Critics (at most 2 `HIGH` risks each). Retry any failed, empty, or malformed seat once on another qualifying native model. Continue at **≥4/6 total AND ≥1/2 Risk Critics**, recording exact dropped seats (`[DEGRADED: missing <Role(s)>]`); halt if below quorum. Strip **model names** (keep **Role names**) before passing briefs to Stage 2, and retain the internal `Role -> Model` map privately for `"minutes"` inspection only.

## Stage 2 — Isolated Flagship Synthesis (1 Seat)
Run **Board Synthesizer** (*Feynman Clarity, Blue Hat Meta-Control*) in a fresh zero-history flagship context with the neutralized prompt, `[FACTS]`/`[ASSUMPTIONS]`, optional digest, and surviving role-labeled Stage 1 briefs (model names stripped).

- **Accountable Discretion:** Full discretion to weigh, adopt, adapt, or dismiss any risk—except every `HIGH` risk from Execution Realist or Pre-Mortem Analyst must either produce a numbered Safeguard or receive an explicit 1-line dismissal/downgrade rationale (`Dismissed HIGH risk (<Role>): <1-line reason>`). Never silently drop a `HIGH` risk.
- **Option-C Parallel Check:** If adopting a novel Option C proposed by Strategist (which parallel Risk Critics could not directly inspect), check it against the critics' core constraints and flag any unchecked assumption to verify first.
- **Style:** Concise, simple, minimalistic, and plain-English—short sentences, zero filler, no bloated prose.

Output strictly this structure:

```markdown
**<1-sentence decisive Verdict>** *(Confidence: High | Medium | Low)*

<2–3 concise sentences covering the core rationale, main trade-off, and realistic timeframe when relevant.>

**Safeguards**
1. <Concrete, testable precondition or mitigation — include only material ones; write "None beyond standard execution." if clear>
*(Include only when overriding a critic's HIGH risk: `Dismissed HIGH risk (<Role>): <1-line reason>`)*

**Next Test:** <Single cheapest high-VoI check> | **Flip if:** <observable kill-criterion>

**Board Takeaways**
- **Strategist:** <1 crisp line>
- **Quant:** <1 crisp line>
- **Systems & Regret:** <1 crisp line>
- **Historian:** <1 crisp line>
- **Execution Realist:** <1 crisp line>
- **Pre-Mortem:** <1 crisp line>
```

*(Omit any dropped seat's bullet only if it failed Gate 1 quorum.)*

**Gate 2:** Confirm every section is present, the brief stays concise and minimalistic, and zero `HIGH` risks were silently dropped. Re-run Stage 2 once if violated; if still imperfect, deliver with `[DEGRADED: SYNTHESIS-CHECK]` rather than discarding completed Stage 1 work.

## Step 3 — Deliver & Follow-Ups
Reply **only** with:
1. The verified Executive Brief.
2. This minimal footer (never include model names or routing info):
   `BOD | confidence: <High/Medium/Low> | high-risks: <adopted>/<total> | Reply "minutes" for full briefs`
   *(Append ` | [DEGRADED: ...]` only if degraded. Write zero log files; retain full Stage 1 briefs and the internal `Role -> Model` map in context/trace.)*

**Follow-Ups:**
- `"minutes"` or `"expand <role>"`: return verbatim Stage 1 brief(s) directly from context (zero new subagent calls).
- `"what if <change>?"`: run a targeted 1–2 seat delta check on only the affected seats plus an updated Executive Brief, unless the user requests a full re-run.
