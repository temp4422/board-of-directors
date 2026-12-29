<p align="left">
  <img src="./icon.svg" alt="Cognitive Board of Directors" width="72" height="72" />
</p>

# Cognitive Board of Directors (`/bod`)

A domain-agnostic, harness-agnostic Agent Skill that runs a **2-stage parallel Cognitive Board of Directors** across 6 isolated specialist seats and 1 flagship synthesizer. It turns any rough decision, trade-off, or plan into a **concise, minimalistic, accountable Executive Brief** with zero log files written.

---

## Pipeline

```mermaid
flowchart LR
    In["/bod <prompt>"] --> S0["Step 0: Guard, Mini-Grill & Neutralize"]
    S0 --> S1
    subgraph S1["Stage 1: 6 Isolated Parallel Seats"]
        Strat["Strategist"]
        Quant["Quant / Decision Theorist"]
        Sys["Systems & Regret Analyst"]
        Hist["Historical Contextualist"]
        Exec["Execution Realist (Risk Ledger)"]
        PM["Pre-Mortem Analyst (Risk Ledger)"]
    end
    S1 --> G1["Gate 1: Quorum (>=4/6 & >=1/2 Critics)"]
    G1 --> S2["Stage 2: Flagship Synthesizer (Isolated)"]
    S2 --> Out["Executive Brief + Follow-Ups"]
```

- **No length cap on Stage 1 briefs:** Every seat writes densely and proportionately to the complexity of the decision.
- **Soft Risk Ledgers (no hard veto):** Execution Realist and Pre-Mortem Analyst rate risks `HIGH / MED / LOW` (capped at 1–2 evidenced `HIGH` risks each). Stage 2 has full discretion—except every `HIGH` risk must either become a Safeguard or carry an explicit 1-line dismissal reason.
- **Follow-ups included:** Reply `"minutes"` (or `"expand <role>"`) to inspect full verbatim Stage 1 briefs with zero extra calls, or `"what if <change>?"` for a targeted 1–2 seat delta check.

---

## Usage

One command, zero flags:

```text
/bod <your decision, trade-off, or question>
```

- **Soft Non-Decision Guard:** Pauses once on pure coding bugs, factual lookups, or prompts missing critical private numbers (override anytime with *"run it anyway"*).
- **Automatic Mini-Grill:** If intent or constraints are unclear, `/bod` replies once with a 1-sentence restatement and 2–4 conservative `➡️`-defaulted questions, then runs on your reply. Say *"just run it"* to skip.
- **Output:** Chat shows only a clean, minimalistic Executive Brief and a compact status footer (with no model clutter).

### Sample Executive Brief

```markdown
**Launch the core workflow to your 3 paying pilots this week and defer SSO and settings polish.** *(Confidence: High)*

With 7 months of runway, delaying launch 3 months burns nearly half your remaining cash before validating willingness to pay. Ship the working flow behind manual onboarding now, then build enterprise features only when paying demand pulls for them.

**Safeguards**
1. Cap manual onboarding at 30 minutes per customer to prevent support drag.
2. Add daily database backups and error alerts before inviting pilot traffic.

**Next Test:** Send annual/monthly payment links to all 3 pilots within 48 hours | **Flip if:** Fewer than 2 pay within 14 days

**Board Takeaways**
- **Strategist:** Reversible Type 2 launch; Option C is paid concierge pilot rather than full public release.
- **Quant:** 3-month delay consumes ~43% of runway for zero validated revenue signal.
- **Systems & Regret:** Premature polish protects ego over truth; early paid users sharpen real incentives.
- **Historian:** Small B2B winners consistently sold narrow manual flows before scaling architecture.
- **Execution Realist:** Backend refactor is premature complexity; realistic paid pilot takes days, not months.
- **Pre-Mortem:** Inaction/delay ruin (running out of runway pre-PMF) outweighs UI-polish risk.

BOD | confidence: High | high-risks: 2/2 | Reply "minutes" for full briefs
```

---

## Best For / Not For

| Best For | Not For |
| :--- | :--- |
| Type 1 architecture, product, pricing, and strategy bets | Pure coding, refactoring, or debugging tasks |
| Multi-option career, hiring, or founder trade-offs | Deterministic factual or API lookups |
| Red-teaming an existing plan, RFC, or launch decision | Minor reversible tweaks where trying is faster |
| Untangling messy ideas via the 1-round Mini-Grill | Legal, medical, or regulated compliance sign-off |

---

## Dynamic Model Routing

- **Zero hardcoded IDs or host codenames:** Discovers native host models at runtime (skipping multi-phase orchestrator/router wrappers) and applies a **capability floor** that excludes tiny/lite tiers unless requested.
- **Cross-family diversity:** Spreads strong distinct families across the 6 Stage 1 seats when ≥2 exist, placing the 2 Risk Critics on a different family from the Stage 2 flagship Synthesizer.
- **Resilient quorum:** Retries failed or malformed seats once on another qualifying native model and continues at ≥4/6 seats (with ≥1/2 Risk Critics), explicitly reporting any missing seat via `[DEGRADED: ...]`.

---

## Installation (Use Anywhere)

### 1. Quick Install (`npx skills`)
From a local clone (or your published repository slug):

```bash
npx skills add .
# Or once hosted on GitHub:
# npx skills add <owner>/<repo>
```

### 2. Workspace Discovery & Global Symlinks
[`.agents/skills.json`](./.agents/skills.json) registers `skills/` automatically inside this repo. To install `/bod` globally across projects from the repository root:

```bash
# Antigravity, Codex, OpenCode
mkdir -p ~/.agents/skills && ln -sfn "$PWD/skills/bod" ~/.agents/skills/bod

# Claude Code
mkdir -p ~/.claude/skills && ln -sfn "$PWD/skills/bod" ~/.claude/skills/bod
```

Explicit-only invocation across harnesses:
- **Antigravity / Claude Code:** enforced by `disable-model-invocation: true` in [`skills/bod/SKILL.md`](./skills/bod/SKILL.md).
- **Codex:** enforced by [`skills/bod/agents/openai.yaml`](./skills/bod/agents/openai.yaml) (`policy.allow_implicit_invocation: false`).
- **OpenCode:** add `"permission": { "skill": { "bod": "deny" } }` in `opencode.json`.

### 3. Single-Context Chat Apps (Gemini Gems, ChatGPT Custom GPTs, Claude Projects)
Copy and paste [`STANDALONE.md`](./STANDALONE.md) directly as the Gem / Custom GPT / Project system prompt. It has no `/bod`-only refusal gate and replaces impossible subagent shuffling with explicit single-context steelmanning and dual inversion.

---

## Calibration & Evals

[`evals/cases.md`](./evals/cases.md) contains 8 golden test prompts—including a poisoned-assumption trap, a well-safeguarded positive control (to guard against risk inflation), a false-binary Option-C prompt, and a cost-of-inaction trap—plus a 7-point grading scorecard. It adds zero runtime token cost.
