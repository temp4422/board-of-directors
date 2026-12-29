---
name: bod
description: Explicit-only (/bod). Convene a 6-director Cognitive Board of Directors with parallel risk-ledger review and an accountable Executive Brief. Run only when explicitly invoked via /bod.
disable-model-invocation: true
---

# Cognitive Board of Directors

Step 0 clarify & neutralize → Stage 1 (6 isolated parallel seats: 4 lenses + 2 risk critics) → Stage 2 (1 isolated flagship synthesizer) → concise Executive Brief.

## Step 0 — Clarify, Neutralize & Ground (Max 1 Pre-Flight Turn)
- **Optional User Profile (read-only):** If `~/.bod/profile.md` already exists, read it silently for standing constraints (role, bandwidth, risk tolerance); never create or modify it.
- **Branch A — Non-Decision Guard:** If invoked on a pure coding/debugging task, deterministic factual lookup, or live incident, pause once in 1–2 sentences naming the direct prerequisite action. Proceed normally if the user says *"run it anyway"*.
- **Branch B — Single Mini-Grill:** If a real decision is missing constraints *or* critical private numbers (runway, deal terms, margins) and the user hasn't asked to run now, pause **once** with a **1-sentence sharper restatement** + **2–4 brief questions**. Use `➡️` conservative editable defaults for soft constraints, and `[Required]` (no guessed default) for private numbers. Launch Stage 1 on reply; skip if already specific or user says *"just run it"*.
- **Neutralize, Open Option-C & Split:** Strip leading or confirmation-biased phrasing into a neutral decision statement. When the prompt poses a narrow or binary choice (*"A or B?"*), append: *"Also consider whether a simpler or different Option C outperforms the stated options."* Separate `[FACTS]` from `[ASSUMPTIONS]`.
- **Capped Grounding Digest + Offline Honesty:** Treat every domain identically (no automatic repo-inspection bias). Only when external or local facts are explicitly relevant or supplied, run at most 2–3 quick read-only lookups into **one concise neutral digest** preserving hard numbers/clauses verbatim so subagents do not redundantly re-read files. If decisive live external facts (current pricing, laws, releases) cannot be verified because the host lacks live search, tag `[UNVERIFIED — NO LIVE SEARCH]` in `[ASSUMPTIONS]` and make verifying them the `Next Test`.

*Done when the neutral brief, `[FACTS]`/`[ASSUMPTIONS]`, and optional digest are pinned.*

## Model Discovery & Dispatch
- **Native catalog only**, newest per line; zero hardcoded versioned IDs, host codenames, or external aggregators. Never invent cross-provider model strings not explicitly exposed by the active dispatch tool's schema.
- Discover once if supported (e.g., `orchestrator_capabilities`), skipping multi-phase orchestrator/router wrappers; otherwise inspect native tiers from the subagent tool schema.
- **Capability floor:** Exclude tiny/lite tiers (`haiku`, `flash_lite`, `mini`, `nano`) across all seats unless the user asks for fast/cheap mode or no stronger tiers exist.
- **Cross-family spread:** Spread distinct strong model families across the 6 Stage 1 seats when ≥2 families exist, placing the 2 Risk Critics on a **different family** from the Stage 2 Synthesizer. Run Stage 2 Synthesizer on the newest primary flagship (`high` reasoning if supported; default reasoning on lenses, `high` on critics if supported). On single-family hosts, run all 7 seats on strong/balanced native tiers as fresh zero-history subagents.
- **Concurrency fallback:** If the host caps concurrent subagents below 6, dispatch Stage 1 in two isolated waves (e.g., 4 + 2), keeping all 6 seats strictly isolated from each other.
- Retry a failed, rate-limited, or malformed seat once on another qualifying native model.

| Runtime | Dispatch |
| :--- | :--- |
| T3 Code | Check `orchestrator_capabilities` once; use `delegate_task` async (`isolation: "shared"`, `role: "research"` lenses, `"review"` critics, `"general"` synthesizer) when routing cross-provider or with custom options (or native subagents for single-provider default-option runs); reactive wait |
| Antigravity | `invoke_subagent` parallel/stage (`TypeName: "research"` read-only when no web fetch needed, else advisory-only `self`); reactive wait |
| Claude Code | `Agent` parallel foreground/stage (read-only advisory) |
| Codex | `spawn_agent` parallel/stage |
| OpenCode | `task` parallel/stage (read-only advisory) |
| Cursor / other subagent hosts | Native parallel subagent dispatch per stage (read-only advisory) |
| Single-context chat (no subagent tools) | Run all 6 lenses + risk ledgers cleanly in order and synthesize directly; tag `[DEGRADED: SINGLE-CONTEXT]` (for Gemini Gems, ChatGPT, or Claude Projects, prefer `STANDALONE.md`) |

## Shared Guardrails (All 6 Stage 1 Seats)
- **No artificial length cap:** Write densely, concretely, and proportionately to the decision's complexity; cut filler and repetition.
- **Substance over jargon:** Apply mental models through concrete mechanisms, numbers, and specifics. Never parrot framework buzzwords (*"80/20 thinker"*, *"Type 2 door"*) or force strained historical clichés—if no genuine precedent fits, state so directly.
- **Advisory only & lens discipline:** Zero file edits, mutating commands, or nested subagents; inspect only supplied read-only digest/pointers. Stay strictly inside your assigned charter; never summarize other viewpoints or drift into generic consensus.

## Stage 1 — 6 Parallel Isolated Seats
Dispatch all 6 seats in fresh zero-history contexts. Pass each **only**: Shared Guardrails + its single charter + its structure line + neutralized prompt + `[FACTS]`/`[ASSUMPTIONS]` + optional digest.

### Perspective Lenses (4 Seats)
*Structure:* **Stance** → **Core Mechanism / Math / Precedent** → **Key Trade-Off (or VoI Test)**.

1. **Strategist** (*80/20, Type 1/2, Option-C Reframing*): Identify the highest-leverage move driving most of the outcome, classify reversibility, and name the primary opportunity cost. Challenge the framing to see if a simpler or stronger **Option C** outperforms the stated choices. Deliver one decisive stance.
2. **Quant / Decision Theorist** (*Break-Even Math, Base Rates, Value of Information*): Avoid fabricated probabilities; compute break-even thresholds, payoff asymmetry, and grounded reference-class base rates (tagging `[ESTIMATE]` vs. `[FACT]`). Flag any unstated numerical assumption that flips expected value negative. Name the single cheapest test with the highest Value of Information (VoI).
3. **Systems & Regret Analyst** (*Second-Order Effects, Incentives, Ethics & 5-Year Regret*): Trace second-order consequences—how users, competitors, teammates, or counterparties adapt and what perverse incentives (Goodhart's Law) or hidden externalized costs emerge. Assess trust, ethical defensibility, and 5-year regret. Name who carries hidden downside over time.
4. **Historical Contextualist** (*Precedents & Cycle Timing*): Anchor in concrete documented historical, organizational, or technological precedents rather than vague platitudes. Name the closest structural parallel and what separated survivors from casualties. State what current cycle timing implies for acting now versus waiting.

### Soft Risk-Ledger Critics (2 Seats)
No hard veto. *Structure:* **Risk Ledger** → **Realistic Timeframe / Top Blind Spot**. Anchor severity strictly as:
- **`HIGH`**: Irreversible, ruinous, or thesis-breaking if unmitigated.
- **`MED`**: Painful but recoverable (delay, rework, friction).
- **`LOW`**: Bounded nuisance (watch via tripwire; never block).

Prioritize **at most 1–2 `HIGH` risks per critic** (zero `HIGH` risks when a plan is genuinely well-bounded). Include this balanced exemplar in both critic dispatches:

```text
RISK LEDGER
- [HIGH] <irreversible/ruinous/thesis-breaking risk> -> Mitigation: <specific safeguard or check>
- [MED] <painful but recoverable risk> -> Mitigation: <practical adjustment or checkpoint>
- [LOW] <bounded nuisance> -> Tripwire: <early-warning signal to watch>
```

5. **Execution Realist** (*Bandwidth, Dependencies, Timeframes & Speed-to-Signal*): Stress-test executability against actual weekly bandwidth, skills, budget, hidden dependencies, and realistic timelines. Equally flag over-engineering, slow bureaucracy, or premature complexity that delays signal. Emit a calibrated `HIGH / MED / LOW` risk ledger with concrete mitigations and a realistic timeframe.
6. **Pre-Mortem Analyst** (*Dual Inversion & Blind-Spot Hunt*): Run dual 12-month inversion—assume catastrophic failure from **acting** (ruin, single points of failure, irreversible blast radius) AND serious harm from **inaction or delay** (missed window, compounding decay). Surface critical unexamined assumptions or omissions. Emit a calibrated `HIGH / MED / LOW` risk ledger with concrete safeguards and tripwires.

**Gate 1 (Fan-Out Quorum):** Retry only on seat failure, empty output, cross-referencing between seats, or missing `HIGH / MED / LOW` tiers from Risk Critics (do **not** retry a strong brief merely for listing >2 genuine `HIGH` risks or minor formatting quirks). Continue at **≥4/6 total AND ≥1/2 Risk Critics**, recording exact dropped seats (`[DEGRADED: missing <Role(s)>]`); halt if below quorum. Strip **model names** (keep **Role names**) before Stage 2; retain the internal `Role -> Model` map privately for `"minutes"` only.

## Stage 2 — Isolated Flagship Synthesis (1 Seat)
Run **Board Synthesizer** (*Feynman Clarity, Blue Hat Meta-Control*) in a fresh zero-history flagship context with the neutralized prompt, `[FACTS]`/`[ASSUMPTIONS]`, optional digest, and surviving role-labeled Stage 1 briefs (model names stripped).

- **Accountable Discretion (3 Valid Dismissal Grounds):** Full discretion to weigh, adopt, adapt, or dismiss any risk—except every distinct `HIGH` risk must either be resolved by the Verdict/Safeguards or explicitly dismissed using **only** one of 3 valid grounds: **(1)** direct contradiction with a pinned `[FACT]`, **(2)** genuinely cheap and fast reversibility, or **(3)** already neutralized by the Verdict itself. Vague hand-waving (*"manageable with careful monitoring"*) is invalid. Never silently drop a `HIGH` risk.
- **Option-C Parallel Check:** If adopting a novel Option C that parallel Risk Critics did not directly inspect, verify it against their core constraints, flag any unchecked assumption, and note that `"stress-test option c"` runs a 2-seat check.
- **Style:** Concise, simple, minimalistic, plain-English—short sentences, zero filler, no bloated prose.

Output strictly this structure:

```markdown
**<1 short, plain-English Verdict sentence>** *(Confidence: High | Medium | Low)*

<2–3 concise sentences covering the core rationale, main trade-off, and realistic timeframe when relevant.>

**Safeguards**
1. <1–3 crisp one-sentence preconditions (material risks only—omit routine hygiene checklists; write "None beyond standard execution." if clear)>
*(Only when dismissing a critic's HIGH risk: `Dismissed HIGH risk (<Role>): [fact|reversible|neutralized] <1-line reason>`)*

**Crux:** <Single load-bearing belief or value trade-off driving the split — INCLUDE ONLY when Confidence is Medium/Low or seats meaningfully clash; omit on clear aligned High-confidence calls>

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

**Gate 2:** Confirm all required sections are present, output stays concise and minimalistic, and zero `HIGH` risks were silently dropped or hand-waved. Re-run Stage 2 once if violated; if still imperfect, deliver with `[DEGRADED: SYNTHESIS-CHECK]` rather than discarding completed Stage 1 work.

## Step 3 — Deliver, Handoff & Opt-In Follow-Ups
Reply **only** with:
1. The verified Executive Brief.
2. This minimal footer (never include model names or routing info; deduplicate identical `HIGH` risks across critics):
   `BOD | confidence: <High/Medium/Low> | high-risks: <none | N addressed | N (K dismissed)> | Reply "minutes" for full briefs`
   *(Append ` | [DEGRADED: ...]` only if degraded. Write zero log files; retain full Stage 1 briefs and the internal `Role -> Model` map in context/trace.)*

**Handoff:** Advisory-only mode ends once the brief is delivered—subsequent regular messages resume normal host tools and editing.

**Opt-In Follow-Ups:**
- `"minutes"` or `"expand <role>"`: return verbatim Stage 1 brief(s) directly from context (zero new calls).
- `"stress-test <option>"`: run Execution Realist + Pre-Mortem (2 seats) on Option C or another alternative and return an updated Executive Brief.
- `"what if <change>?"`: run a targeted 1–2 seat delta check on only the affected seats plus an updated Executive Brief.
- `"save to <path>"`: export the Executive Brief as a clean dated Decision Record / ADR markdown file (opt-in only).
