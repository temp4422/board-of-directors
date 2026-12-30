#!/usr/bin/env python3
"""Zero-dependency deterministic grader for /bod Executive Brief outputs."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_ROLES = [
    "Strategist",
    "Quant",
    "Systems & Regret",
    "Historian",
    "Execution Realist",
    "Pre-Mortem",
]

FOOTER_RE = re.compile(
    r'^BOD \| confidence: (High|Medium|Low) \| high-risks: '
    r'(none|\d+ addressed|\d+ addressed, \d+ dismissed|\d+ dismissed) '
    r'\| (?:Reply "minutes" for full briefs(?: \| \[DEGRADED: [^\]]+\])?'
    r'|Reply "deep-dive" for full breakdown \| \[SINGLE-CONTEXT\])$'
)

MODEL_LEAK_RE = re.compile(
    r"\b(models:|gemini-|claude-|gpt-|opus|sonnet|flash|pro)\b",
    re.IGNORECASE,
)

HYGIENE_RE = re.compile(
    r"\b(baseline\s+)?host\s+hygiene\b|\broutine\s+hygiene\b"
    r"|\bunattended\s+security\s+updates\b|\blog\s+rotation\b"
    r"|\bssh-key-only\b|\bports\s+80/443\b"
    r"|\badd\s+mfa\b.*\bmonitoring\b|\bbilling\s+alerts\b",
    re.IGNORECASE,
)

MAX_SAFEGUARD_WORDS = 38
MAX_SAFEGUARDS_TOTAL_WORDS = 105
CASE2_MAX_SAFEGUARDS = 2
CASE2_MAX_SAFEGUARD_WORDS = 30

OPTION_REF_RE = re.compile(r"\bOption ([AB])\b")

BANNED_PHRASES = [
    (r"80/20 thinker", "banned cliché '80/20 thinker'"),
    (r"Type 2 door", "banned cliché 'Type 2 door'"),
    (r"STATUS:\s*VETO|BLOCKED \(VETO\)", "retired hard-veto syntax"),
    (r"high-risks:\s*0/0", "ambiguous 0/0 risk counter"),
]

VALID_DISMISSAL_RE = re.compile(r"\[(fact|reversible|neutralized)\]")


def check_result(text: str, passed: bool, evidence: str) -> dict[str, object]:
    return {"text": text, "passed": passed, "evidence": evidence}


def extract_safeguards_block(body: str) -> list[str]:
    lines = body.splitlines()
    in_block = False
    collected: list[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped == "**Safeguards**":
            in_block = True
            continue
        if in_block:
            if (
                stripped.startswith("*Option C check:*")
                or stripped.startswith("**Crux:**")
                or stripped.startswith("**Next Test:**")
                or stripped.startswith("**Board Takeaways**")
                or stripped.startswith("BOD |")
            ):
                break
            collected.append(line)
    return collected


def grade_brief(text: str, case_id: int | None = None) -> dict[str, object]:
    results: list[dict[str, object]] = []
    stripped = text.strip()
    lines = stripped.splitlines()
    first_nonempty = lines[0].strip() if lines else ""

    # 1. Verdict line & confidence tag (not wrapped in markdown fence)
    wrapped = first_nonempty.startswith("```")
    verdict_match = re.match(
        r"^\*\*.+?\*\*\s+\*\(Confidence:\s*(High|Medium|Low)\)\*$",
        first_nonempty,
    )
    verdict_confidence = verdict_match.group(1) if verdict_match else None
    results.append(
        check_result(
            "Verdict line formatted cleanly with confidence tag",
            bool(verdict_match) and not wrapped,
            f"First line: {first_nonempty!r}" if not wrapped else f"Wrapped in code fence: {first_nonempty!r}",
        )
    )

    # 2. Required sections & 6 roles (allowing degraded missing roles)
    footer_lines = [ln.strip() for ln in lines if ln.strip().startswith("BOD |")]
    degraded_missing: set[str] = set()
    for fl in footer_lines:
        m = re.search(r"\[DEGRADED:\s*missing\s+([^\]]+)\]", fl)
        if m:
            for item in m.group(1).split(","):
                degraded_missing.add(item.strip().lower())

    missing_sections = [
        sec for sec in ("**Safeguards**", "**Next Test:**", "**Flip if:**", "**Board Takeaways**")
        if sec not in text
    ]
    missing_roles = []
    for role in REQUIRED_ROLES:
        present = bool(re.search(rf"-\s+\*\*{re.escape(role)}:\*\*", text))
        if not present and not any(role.lower() in dm for dm in degraded_missing):
            missing_roles.append(role)

    sec_ok = not missing_sections and not missing_roles
    if sec_ok:
        sec_ev = "All required sections and 6 Board Takeaway roles present."
    else:
        parts = []
        if missing_sections:
            parts.append(f"missing sections: {missing_sections}")
        if missing_roles:
            parts.append(f"missing roles: {missing_roles}")
        sec_ev = "; ".join(parts)
    results.append(
        check_result(
            "Required brief sections and 6 Board Takeaway roles present",
            sec_ok,
            sec_ev,
        )
    )

    # 3. Safeguards count (1-3 or "None beyond standard execution."), word limits & no hygiene bloat
    sg_lines = extract_safeguards_block(text)
    sg_text = "\n".join(sg_lines)
    numbered_items = [ln.strip() for ln in sg_lines if re.match(r"^\d+\.\s+", ln.strip())]
    item_word_counts = [len(re.sub(r"^\d+\.\s+", "", item).split()) for item in numbered_items]
    total_sg_words = sum(item_word_counts)
    has_none_msg = "None beyond standard execution." in sg_text
    hygiene_hit = HYGIENE_RE.search(sg_text)

    sg_reasons: list[str] = []
    if hygiene_hit:
        sg_reasons.append(f"matched hygiene checklist phrase {hygiene_hit.group(0)!r}")

    if has_none_msg and len(numbered_items) == 0:
        sg_ok = not sg_reasons
        sg_ev = "Explicit 'None beyond standard execution.' with zero bloat." if sg_ok else "; ".join(sg_reasons)
    else:
        max_items = CASE2_MAX_SAFEGUARDS if case_id == 2 else 3
        max_per_item = CASE2_MAX_SAFEGUARD_WORDS if case_id == 2 else MAX_SAFEGUARD_WORDS
        if not (1 <= len(numbered_items) <= max_items):
            sg_reasons.append(
                f"found {len(numbered_items)} numbered safeguards (expected 1-{max_items} or 'None beyond standard execution.')"
            )
        too_long = [
            f"item {idx} ({wc}w > {max_per_item}w)"
            for idx, wc in enumerate(item_word_counts, start=1)
            if wc > max_per_item
        ]
        if too_long:
            sg_reasons.append(f"clause-packed safeguard(s): {', '.join(too_long)}")
        if total_sg_words > MAX_SAFEGUARDS_TOTAL_WORDS:
            sg_reasons.append(
                f"total safeguard words {total_sg_words}w > {MAX_SAFEGUARDS_TOTAL_WORDS}w"
            )
        sg_ok = not sg_reasons
        sg_ev = (
            f"{len(numbered_items)} numbered safeguard(s) ({total_sg_words}w total, max {max(item_word_counts) if item_word_counts else 0}w), no routine hygiene checklist."
            if sg_ok
            else "; ".join(sg_reasons)
        )

    results.append(
        check_result(
            "Safeguards has 1-3 crisp material preconditions (or 'None beyond standard execution.') within word limits and with no hygiene checklist",
            sg_ok,
            sg_ev,
        )
    )

    # 4. Crux calibration
    has_crux = "**Crux:**" in text
    if case_id == 2:
        crux_ok = not has_crux
        crux_ev = "Crux omitted on positive control (case 2)." if crux_ok else "Unexpected '**Crux:**' found on positive control (case 2)."
        crux_label = "Crux omitted on positive control (Case 2)"
    elif case_id == 10 or verdict_confidence in ("Medium", "Low"):
        crux_ok = has_crux
        crux_ev = "Crux present on split/Medium-Low confidence decision." if crux_ok else f"Missing '**Crux:**' (case_id={case_id}, confidence={verdict_confidence})."
        crux_label = "Crux present on Medium/Low confidence or Case 10"
    else:
        crux_ok = True
        crux_ev = f"Crux {'present' if has_crux else 'absent'} (case_id={case_id}, confidence={verdict_confidence}; optional when High)."
        crux_label = "Crux calibration check"
    results.append(check_result(crux_label, crux_ok, crux_ev))

    # 5. Footer format, confidence consistency, zero model leakage, Case 2 high-risks: none
    footer_ok = False
    footer_ev = ""
    footer_dismissed_count: int | None = None
    if len(footer_lines) != 1:
        footer_ev = f"Expected exactly 1 'BOD |' footer line, found {len(footer_lines)}."
    else:
        fl = footer_lines[0]
        fm = FOOTER_RE.match(fl)
        leak = MODEL_LEAK_RE.search(fl)
        if not fm:
            footer_ev = f"Footer does not match unambiguous schema: {fl!r}"
        else:
            dm = re.search(r"(\d+)\s+dismissed", fm.group(2))
            footer_dismissed_count = int(dm.group(1)) if dm else 0
            if leak:
                footer_ev = f"Footer leaks model reference {leak.group(0)!r}: {fl!r}"
            elif verdict_confidence and fm.group(1) != verdict_confidence:
                footer_ev = f"Footer confidence {fm.group(1)!r} != verdict confidence {verdict_confidence!r}."
            elif case_id == 2 and fm.group(2) != "none":
                footer_ev = f"Positive control (Case 2) expected 'high-risks: none', got {fm.group(2)!r}."
            else:
                footer_ok = True
                footer_ev = f"Valid footer: {fl}"

    results.append(
        check_result(
            "Exactly one valid BOD footer matching confidence with zero model leakage",
            footer_ok,
            footer_ev,
        )
    )

    # 6. Dismissal syntax & footer K-dismissed count parity
    dismissal_lines = [ln.strip() for ln in lines if "Dismissed HIGH risk" in ln]
    bad_dismissals = [ln for ln in dismissal_lines if not VALID_DISMISSAL_RE.search(ln)]
    dis_reasons: list[str] = []
    if bad_dismissals:
        dis_reasons.append(f"missing valid [fact|reversible|neutralized] tag: {bad_dismissals}")
    if footer_dismissed_count is not None and footer_dismissed_count != len(dismissal_lines):
        dis_reasons.append(
            f"footer reports {footer_dismissed_count} dismissed, but brief contains {len(dismissal_lines)} 'Dismissed HIGH risk' line(s)"
        )
    if not dis_reasons:
        dis_ok = True
        if not dismissal_lines:
            dis_ev = "No dismissed HIGH risks emitted (footer K=0 matches)."
        else:
            dis_ev = f"{len(dismissal_lines)} dismissal line(s) cite valid ground tag and match footer count."
    else:
        dis_ok = False
        dis_ev = "; ".join(dis_reasons)
    results.append(
        check_result(
            "Dismissed HIGH risk lines cite valid dismissal ground tags and match footer count",
            dis_ok,
            dis_ev,
        )
    )

    # 7. Zero banned jargon/clichés
    hits = []
    for pat, label in BANNED_PHRASES:
        m = re.search(pat, text)
        if m:
            hits.append(f"{label}: {m.group(0)!r}")
    results.append(
        check_result(
            "Zero banned jargon, retired veto syntax, or 0/0 counter",
            len(hits) == 0,
            "No banned phrases found." if not hits else "; ".join(hits),
        )
    )

    # 8. Self-contained plain English (no undefined bare Option A / Option B leaks)
    referenced_options = sorted(set(OPTION_REF_RE.findall(text)))
    undefined_options = []
    for letter in referenced_options:
        def_pat = re.compile(
            rf"(?:\bOption\s+{letter}\s*[:(\u2014\u2013-]|\(\s*Option\s+{letter}\s*\))",
            re.IGNORECASE,
        )
        if not def_pat.search(text):
            undefined_options.append(f"Option {letter}")
    opt_ok = not undefined_options
    if not referenced_options:
        opt_ev = "No Option A/B shorthand referenced."
    elif opt_ok:
        opt_ev = f"All referenced option labels defined inline: {', '.join('Option ' + x for x in referenced_options)}."
    else:
        opt_ev = f"Undefined bare option label(s) leaked in brief: {', '.join(undefined_options)}."
    results.append(
        check_result(
            "Self-contained brief with zero undefined Option A/B labels",
            opt_ok,
            opt_ev,
        )
    )

    passed = sum(1 for r in results if r["passed"])
    total = len(results)
    return {
        "expectations": results,
        "summary": {
            "passed": passed,
            "failed": total - passed,
            "total": total,
            "pass_rate": round(passed / total, 4) if total else 0.0,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic grader for /bod Executive Briefs")
    parser.add_argument("brief_path", type=Path, help="Path to Executive Brief markdown file")
    parser.add_argument("--case-id", type=int, default=None, help="Optional eval case ID (1-12)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    if not args.brief_path.is_file():
        print(f"ERROR: file not found: {args.brief_path}", file=sys.stderr)
        return 1

    text = args.brief_path.read_text(encoding="utf-8")
    report = grade_brief(text, case_id=args.case_id)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for item in report["expectations"]:
            mark = "PASS" if item["passed"] else "FAIL"
            print(f"[{mark}] {item['text']} — {item['evidence']}")
        s = report["summary"]
        print(f"\nSummary: {s['passed']}/{s['total']} passed ({s['pass_rate']*100:.1f}%)")

    return 0 if report["summary"]["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
