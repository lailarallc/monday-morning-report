# monday-morning-report — Handoff Log

Session-by-session state. Updated by /log mid-session and /wrap at
session end.

For durable choices, see DECISIONS.md.
For the current work arc, see PLAN.md.
For things that didn't work, see FAILURES.md.

---

## 2026-05-26 — Project initialized

**Started from:** New project setup.

**Did:** Created repo, set up CLAUDE.md/DECISIONS.md/HANDOFF.md/PLAN.md/
FAILURES.md, configured slash commands, ran 95% confidence prompt
in chat.

**State:** Foundation in place. PLAN.md arc defined. Ready to begin
work.

**Next:** Fill in CLAUDE.md stack/voice sections, then run /clarify or /ce:brainstorm to scope the first build arc (article, template, or case study).

---

## 2026-05-26 15:30

**What changed:** Built and shipped the full Excel template generator and Cinderhaven case study

**Why:** First build arc complete — office hours confirmed the concept, plan defined 5 units, all 5 executed and committed.

**State:** `output/monday-morning-report.xlsx` working — 4 tabs (Setup, This Week, History, Where to Find These), tier dropdown with visible affordance (navy border + yellow fill + ▼ hint), trend arrows, 52-row history, 9 starter metrics across 3 tiers. `docs/cinderhaven-case-study.md` and `docs/google-sheets-import.md` written. `data/metrics.py` holds all starter defaults — easy to update after founder validation. 3 commits on main.

**Next:** Open the xlsx, click through all three tiers on Setup, verify labels update on This Week. Then update CLAUDE.md stack section and PLAN.md with next arc (validation / v2 updates after founder feedback).

---

## 2026-05-26 16:00

**Started from:** Fresh project directory — no repo, no files, brief in hand.

**Did:** Full init → office hours → plan → build in one session. All 5 plan units shipped: metrics data model, 4-tab Excel generator, Cinderhaven case study, Google Sheets import guide, Lailara styling. Post-build fix for dropdown/input visual affordance.

**State:** `output/monday-morning-report.xlsx` working — 4 tabs, tier selector, trend arrows, 52-row history, 9 starter metrics with source guides and gotchas. All docs written. 4 commits on main. Excel temp lock file (`~$*.xlsx`) got committed — needs gitignore fix.

**Next:** Open xlsx, click all three tiers on Setup, verify This Week labels update. Fix `.gitignore` to exclude `~$*.xlsx`. Update CLAUDE.md stack/voice sections. Start new PLAN.md arc: share template with 3–5 founders, validate starter defaults, update `data/metrics.py`.

---

## 2026-05-27

**Started from:** v1 template shipped. Two housekeeping tasks outstanding: gitignore fix and CLAUDE.md stubs.

**Did:** Fixed `.gitignore` to exclude `~$*.xlsx` and removed committed lock file. Filled in CLAUDE.md stack/voice/project-description placeholders. Ran `/simplify` on `generate.py` — 3-agent parallel review applied cleanly: dead code removed, imports consolidated to top of file, `INPUT_BORDER` and `TREND_STYLES` extracted as module-level constants, style objects hoisted out of 357-iteration history loop. Net −33 lines, behavior unchanged, verified with `python generate.py`.

**State:** `generate.py` clean. `output/monday-morning-report.xlsx` regenerated. CLAUDE.md fully filled in. All housekeeping tasks marked done in PLAN.md. Remaining arc work is entirely external — founder outreach.

**Next:** Share template with 3–5 specialty food founders. Collect feedback on whether the three default metrics per tier match what they actually track Monday morning. Once feedback in: update `data/metrics.py`, regenerate xlsx, final polish pass.

---

## 2026-12-16 — /improve batch pass

**Branch / worktree:** `claude/improve-2026-12-16` at `C:\Users\mssha\projects\published\monday-morning-report-improve-2026-12-16`. Local commits only; not pushed or merged.

**Did:** Fixed the trend arrows (Last Week read History row 3, which mirrors This Week, and the wrong columns); History row 3 no longer turns a blank into 0; Velocity Pulse guidance divides by 4 weeks; label-edit copy points to This Week; client mode treats blank KPI values as missing; README corrected. Workbook regenerated and golden re-baselined in each content commit (cell diffs in the messages). ce-code-review: 0 primary findings, 5 at anchor 50; the one real one (blank -> 0) was fixed. Tests: golden 4 -> 6 passed, client-mode 6 -> 7 passed; drift gate and engagement guard clean. gitleaks: no leaks in 50 commits or the tree.

**Needs you:**
1. Review and merge `claude/improve-2026-12-16`. It re-baselines the demo golden four times; each commit lists the exact cells changed. If the site hosts a copy of the xlsx for download, refresh it after merge.
2. Open the regenerated workbook in Excel and in Google Sheets: enter values, paste row 3 into History row 4, change the values, and check the arrows move. No spreadsheet engine is installed here, so the formula was not evaluated.
3. `data/metrics.py` Cash Conversion Status says "unmanaged deductions can cost $300K–$600K annually" with no source. Source it or remove it (dollar figure; your call).
4. `.github/workflows/client-mode.yml` is stale: comments say v0.2.1 but it installs v0.2.2, and its URLs point at MsShawnP. Re-copy from engagement-template (`ci/client-mode.yml` on its `claude/improve-2026-12-16` branch).
5. Cash Position adds AR due in 30 days but subtracts only AP due this week, so it reads high. Recommend matching windows (both 30 days) when the founder-validation pass updates the defaults.

**Next:** After merge, founder validation remains the main arc (PLAN.md). Next /improve: 2027-01-13.

**Others' work found:** worktree `monday-morning-report-pa-fixes` on branch `fix/pnl-margin-label-and-case-study`; branches `client-mode-2026-08`, `u19-bootstrap`. Left alone.

---

## 2026-12-18 11:35

**What changed:** Trend arrows fixed: Last Week reads the last number pasted into History.

**Why:** Old arrows compared the week to itself or read the wrong column. Owner approved 2026-12-18 (NEEDS-YOU #140).

**State:** Checked in Excel on a copy: up, down and flat all correct. Google Sheets not tested. The website download still has the old workbook.

**Next:** HOLD: swap the lailara-website download only when the owner says so (that site is being upgraded).

---

## 2026-12-20 14:56

**What changed:** Cash Position counts 30 days of bills, and the unsourced $300K-$600K range is gone (PR #7).

**Why:** Cash added 30 days of receivables but took off one week of bills. The range never had a source. Owner approved it as rulings item 2 (#140).

**State:** Two workbook cells changed, golden re-baselined, CI green. The live download matches the repo by hash.

**Next:** Check the AR source step: QuickBooks aging buckets count days past due, not days until due.

---

## 2026-12-21 12:30

**What changed:** `permissions: contents: read` in every workflow that lacked it.

**Why:** OPEN-ITEMS #75. The code scan asks each workflow to say how little access its token needs.

**State:** Workflow files only; no app code or figure changed.

**Next:** Nothing open from this change.

---

## 2026-12-23 23:06

**What changed:** Voice v3 replaces the Economist style bullet.

**Why:** Shawn approved voice v3 on 2026-12-23; it replaces the Economist voice.

**State:** `CLAUDE.md` only; no code or figure changed.

**Next:** Nothing open from this change.

---
