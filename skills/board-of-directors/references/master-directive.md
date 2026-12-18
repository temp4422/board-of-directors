# Master Directive Output Schema & Fail-Fast Gates

Stage 3 (**Board Synthesizer**) must emit the exact Markdown structure below, and the orchestrator must verify all three fail-fast gates across the pipeline.

---

## 1. Required Stage 3 Output Schema

```markdown
### 1. Director Perspectives

- **Strategic CEO:** <150–250 word brief preserving core strategic stance and Type 1/2 classification>
- **Analytical Mathematician:** <150–250 word brief preserving EV, probabilities, and quantitative limits>
- **Ethical Philosopher:** <150–250 word brief preserving second-order and regret-minimization trade-offs>
- **Historical Contextualist:** <150–250 word brief preserving historical/technological precedents>
- **Tactical Veteran [STATUS: VETO | CLEAR]:** <150–250 word brief preserving ground friction findings and any quoted Stage 1 flaw>
- **Pre-Mortem Analyst [STATUS: VETO | CLEAR]:** <150–250 word brief preserving inversion failure modes and required tail-risk safeguards>

### 2. Consolidated Board Synthesis

#### Unified Decision / Strategic Directive

<State clearly: **GO**, **CONDITIONAL GO**, or **BLOCKED pending safeguards** based on Stage 2 vetoes. Deliver the synthesized strategic directive with Feynman clarity, explaining how the 80/20 lever, EV profile, ethical/historical bounds, and active vetoes resolve into concrete action.>

#### Non-Negotiable Execution Constraints

1. <Every active `STATUS: VETO` MUST appear as an explicit numbered constraint here, quoting the vetoed risk and stating the mandatory safeguard or precondition.>
2. <Additional hard operational, quantitative, or ethical guardrails surfaced by the Board.>
```

---

## 2. Board Routing Summary Footer (Appended by Orchestrator)

Immediately after presenting the verified Master Directive, append this compact routing table so the user sees which harness/model ran each seat and whether budgets/vetoes held:

```markdown
### Board Routing Summary

| Stage | Director | Harness / Model | Status / Words |
| :--- | :--- | :--- | :--- |
| 1 | Strategic CEO | `<provider>/<model> (<option>)` | `<word_count> words` |
| 1 | Analytical Mathematician | `<provider>/<model> (<option>)` | `<word_count> words` |
| 1 | Ethical Philosopher | `<provider>/<model> (<option>)` | `<word_count> words` |
| 1 | Historical Contextualist | `<provider>/<model> (<option>)` | `<word_count> words` |
| 2 | Tactical Veteran | `<provider>/<model> (<option>)` | `STATUS: <VETO/CLEAR> (<word_count> words)` |
| 2 | Pre-Mortem Analyst | `<provider>/<model> (<option>)` | `STATUS: <VETO/CLEAR> (<word_count> words)` |
| 3 | Board Synthesizer | `<provider>/<model> (<option>)` | `Complete` |
```

---

## 3. Fail-Fast Validation Gates

Never advance across stages or let Stage 3 hallucinate missing consensus:

- **Gate 1 (After Stage 1):**
  - Confirm **4/4** non-empty director responses.
  - Confirm no Stage 1 brief cites or echoes another Stage 1 director (verifying context isolation).
  - *On missing/empty/errored seat:* Retry that single seat once in a fresh isolated context. If still empty or failed, halt the pipeline and report the exact failed seat.
- **Gate 2 (After Stage 2):**
  - Confirm **6/6** total director briefs are present and non-empty.
  - Confirm both **Tactical Veteran** and **Pre-Mortem Analyst** open with an explicit `STATUS: VETO` or `STATUS: CLEAR`.
  - *On missing status line or failed seat:* Retry that Stage 2 seat once with an explicit reminder to start line 1 with `STATUS: VETO` or `STATUS: CLEAR`. If still missing/invalid, halt and report.
  - Compile the explicit `active_vetoes` list (all Stage 2 briefs marked `STATUS: VETO`) before invoking Stage 3.
- **Gate 3 (After Stage 3):**
  - Confirm `### 1. Director Perspectives` includes all 6 director roles and Stage 2 status badges.
  - Confirm `### 2. Consolidated Board Synthesis` contains both `#### Unified Decision / Strategic Directive` and `#### Non-Negotiable Execution Constraints`.
  - Confirm every item in `active_vetoes` is explicitly preserved inside `Non-Negotiable Execution Constraints` (never dropped, softened, or overruled without its mandatory safeguard). If a veto was dropped, re-run Stage 3 once instructing strict veto preservation.
