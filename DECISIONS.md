# monday-morning-report — Decisions Log

Permanent record of choices that should survive session turnover.
If a decision is reversed, strike it through and add the replacement
below — don't delete.

---

## Format

Each entry:
- **Date** — when decided
- **Decision** — one sentence, imperative voice
- **Why** — the reasoning, including what was tried and rejected
- **Scope** — what this applies to (file, chunk, deliverable, or "global")
- **Do not** — explicit anti-instructions, if any

---

## Scope

### 2026-05-26 — Article and LinkedIn content handled outside this repo, not with Claude Code
- **Why:** Owner is writing the content piece separately through a different workflow.
- **Scope:** Global — this repo does not contain the article, LinkedIn post, or any written marketing content.
- **Do not:** Draft, scaffold, or suggest article content in this repo.

---

## Architecture & Pipeline

### 2026-05-26 — Email-gate the template download; landing page and capture built on owner's site, not in this repo
- **Why:** Maximum distribution requires a trust signal (email opt-in), but the lead-capture infrastructure (landing page, ConvertKit/Mailchimp form, confirmation flow) lives on the portfolio site — outside this project's scope.
- **Scope:** Global — this repo delivers the template files and content only. No HTML landing page, no form handling, no email integration.
- **Do not:** Build a landing page, email capture form, or any web infrastructure in this repo. The deliverable stops at the downloadable file(s) and written content.

---

### 2026-12-16 — "Last Week" is the last number pasted into the metric's own History value column
- **Why:** The old formula read History row 3, which mirrors This Week, so Last Week always equalled This Week and the arrow never moved; metrics 2 and 3 also read the wrong columns. `INDEX(range, MATCH(9.99E+307, range))` returns the last numeric cell in History B/D/F rows 4-54 and works in Excel and Google Sheets without array formulas. Rejected: `LOOKUP(2,1/ISNUMBER(...))` (array evaluation differs in Sheets) and a helper "week number" column (changes the History layout users already paste into).
- **Scope:** generate.py `build_this_week_tab`, `build_history_tab` row 3.
- **Do not:** Point This Week C5, C8 or C11 at History row 3, or at History C/E/G (action notes). Do not change the History layout (value columns B/D/F, paste rows 4-54) without updating the Last Week ranges and `test_last_week_reads_history_value_columns_not_row_3`.

### 2026-12-16 — History row 3 passes blank This Week cells through as blank
- **Why:** Excel evaluates a bare reference to an empty cell as 0. After the paste-as-values ritual a skipped metric became a stored 0, which the Last Week lookup would read as last week's value. Code-review finding, fixed for all seven row-3 cells (date, three values, three notes), not only the one that surfaced it.
- **Scope:** generate.py History row 3.
- **Do not:** Write a History row 3 cell as a bare `='This Week'!X` reference; wrap it in `IF(...="","",...)`.

### 2026-12-16 — Intentional content fixes regenerate the workbook and re-baseline the golden in the same commit
- **Why:** Follows the 2026-09-24 and 2026-12-07 precedent. The golden's "STOP" applies to an unexplained SHA move; an intended change re-baselines with a cell-by-cell diff in the commit message so the owner can see exactly what moved. Merge stays the owner's call (local branch only).
- **Scope:** output/monday-morning-report.xlsx, test_demo_golden.py GOLDEN_SHA256.
- **Do not:** Re-baseline GOLDEN_SHA256 in a commit whose message lacks the cell diff against the previous golden.

### 2026-12-16 — Safe defaults taken for the owner (batch run, no questions)
- **Why:** These are owner-class or belong to another repo. Each was left unchanged and logged in HANDOFF "Needs you".
- **Scope:** Unsourced "$300K–$600K annually" in Cash Conversion Status (dollar figure: not removed or changed); Cash Position AR/AP window (metric definition: unchanged pending founder validation); `.github/workflows/client-mode.yml` stale URLs/comment (copied file: not edited, re-copy from engagement-template).

## Data & Schema

### 2026-05-26 — Label starter defaults as working hypotheses; validate with founders before v2
- **Why:** No specific research validates the tier-specific metric choices. Domain confidence is based on general CPG knowledge, not observed founder behavior. Overclaiming undermines credibility with the exact audience this template is meant to reach.
- **Scope:** `data/metrics.py`, all template copy referencing the defaults, any marketing language about the three numbers
- **Do not:** Present the three defaults per tier as authoritative or research-backed until at least 3–5 founder interviews confirm them. The "Suggested default — change to match your business" label must stay in the template.

---

## Code Conventions

### 2026-05-27 — Design tokens belong at module level in generate.py
- **Why:** `INPUT_BORDER` and `TREND_STYLES` were copy-pasted across 3 functions. Extracting them makes the design system connection explicit and means color/style changes happen in one place.
- **Scope:** `generate.py` and any future sheet-builder functions added to it.
- **Do not:** Reconstruct border or trend-arrow color values inline inside individual tab-builder functions — reference the module-level constants instead.

---

## Visualization

[Chart conventions, palette decisions, interactivity choices]

---

## Output Formats

[Decisions about deliverable formats, structure, organization]

---

## Writing & Voice

[Voice, style, terminology decisions specific to this project]

---

## Reversed / Superseded

When a decision is overturned:
1. Strike through the original entry above (don't delete)
2. Add a new entry below with the replacement decision
3. Note the link in both directions

This preserves the history of why something is the way it is.
