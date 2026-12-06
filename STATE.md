# STATE (resume point for a follow-up run)

Last updated: 2026-12-06 11:30 PT (= 19:30 UTC; hour ~15.5 of 72; deadline Tue 2026-12-08 20:00 PT = 2026-12-09 04:00 UTC).
Pacific time in December is PST = UTC−8 (see the erratum at the top of PROGRESS.md: stamps before 04:00 PT on Dec 6 ran up to ~1 h fast).

## Phases
- Catalogue: DONE (144 papers + Nazarov's own page W001 + 26 attributed problems). `CATALOG.md` via `scripts/build_catalog.py`.
- Openness: DONE (`catalog/openness/*.md` → `OPEN_STATUS.md` via `scripts/build_open_status.py`).
- Problem collection: `problems.yaml` (237 entries N001–N237), 195 problem PDFs, README index (`scripts/build.sh [ids]` rebuilds PDFs + index).
  Every problem with verified results has a filled header + "Our progress" section (paper final / in preparation). Cleanup pass from
  `problems/REVIEW_NOTES.md` still TO DO.
- Attack: target folders in `targets/` (NOTE.md ledger + AUDIT.md each). Protocol `targets/ROLES.md`; launch template `targets/LAUNCH_TEMPLATE.md`.

## Final papers (passed two independent paper audits; `paper/<slug>/STATUS.md`) — 21
abn-constant (7 pp.), backward-uniqueness v2 (21), basin-tails (13), chemotaxis-bound (13), cww-constant (17), energy-chain (23),
flotation-continuum (12), gef-basins (23), gef-normality (18), jlm-constants (16), lp-boundary (21), lp-consensus (14), lpp-weights (21),
maximal-lower-bound (12), mini-observations (9), mps-inequality (10), nazarov-q9 (19), nazarov-q11 (14), nodal-variance (12),
nry-constant (14), smooth-backward-uniqueness (16).

## Papers in progress
- beckner-cube (P117-Q1, VERIFIED full answer for all p ∈ (1,2)): paper written (12 pp.); paper audits 1, 2 running (bc-1bbbf66a…, bc-c9553ec6…);
  blind check of Cor 1.2(b)/Rem 5.3, Cor 1.4, Prop 6.2 running (bc-c3345a89…).
- nonsmooth-decay (P134-Q1, Lipschitz version): ALL claims now VERIFIED (Thms 1–3, Prop 5, Cor 6; second blind 11:21 PT: Thm 7, Thm 9,
  Cor 10, C¹ corollary). Paper writer running (bc-198bdbb6…). When it returns, resume it with the second blind's fixes: vector-valued CZ
  theorem with the Hörmander kernel condition; Johanis–Zajíček 'Theorem 34 (arXiv v2 numbering)', (LA1) constant not explicit; reduction
  lemma variant for decaying curves on (0,∞); drop the 'pending confirmation' labels. Do NOT add the unverified C_p ≍ √p.
- gradient-curve-tail (P037-Q2): Theorem 1′ P(ℓ_z > R) ≤ C R⁴ e^{−4R}, Lemma I, E ℓ_0 = π/4 VERIFIED (11:25 PT); paper written (12 pp.);
  paper audits 1, 2 running (bc-97bb028e…, bc-1fcf428e…).

## Fourth wave (launched 09:10 PT)
- salem-lp (W001-Q4): found SOLVED in the literature (Bonami–Révész 2009). Closed.
- beckner-cube: VERIFIED (see above).
- nonsmooth-decay: core VERIFIED (see above).
- gradient-curve-tail (P037-Q2): VERIFIED through rate 4 (see Papers in progress).
- turan-constant (P004-Q5): hostile VALID (Thm A: lim A_∞(κ) = 4 for small spread; A′, B, Prop 6.1); EC conjecture false for n ≥ 3 (auditor's
  Prop H, needs its own check); blind reconstruction running (bc-7ace7a75…). Then fixes + paper; also consider N234 (W001-Q6, Turán with
  exponent B(|E|)n) using Theorem A′.
- nodal-concentration (P040-Q1): hostile VALID WITH FIXES (Thm A power 9, Thm C power 3+γ, Cor 13 Var ≤ n^{10/3+γ}); blind running
  (bc-1d7ce5cf…).
- five-conditions (P011-Q2): N005 ANSWERED (11:48 PT): round 2 verified — the five NTV conditions are NOT independent ((1.1) + (T0-1) ⇒ (1.2),
  constant (16/3)Q + 3T; mirror). Paper writer running (bc-84a15a1c…); blind check of the auditor's five extra table cells and the (N3)
  reductions: table 13/7/12, Lemma 3.1, Prop 3.3 VERIFIED (blind C, 12:08 PT); Prop 3.2 re-check with the exact V running (bc-8999ef03…).
  When the writer (bc-84a15a1c…) returns: keep the table, Lemma 3.1, Prop 3.3; keep Prop 3.2 only if bc-8999ef03 passes it.
- saw-maximal-paths (P121-Q1): unaudited partial results (reduction to (Sat) in d = 2, dominant top); PAUSED.

## Fifth wave (launched 10:52 PT)
- small-order-argument (P031-Q1 / N061): constructor claims κ*(ρ) ≥ 1 − 86ρ and κ*(ρ) < 1; hostile (bc-ae8015e7…) and blind (bc-b207f3c0…) running.
- triangle-dissection (W001-Q2 / N230): constructor running (bc-187bb856…).
- large-spaces (P014-Q3, P014-Q4 / N141, N142): constructor running (bc-6550d817…), launched 11:25 PT.
- burgers-continuity (P046-Q4 / N171): constructor claims YES (H^r continuity at t = 0 on 𝕋); hostile (bc-c947c1a0…) and blind (bc-b9af6034…) running.

## Open but attacked (no full solution): energy-chain uniform bound (W001-Q7; round 4 reduced zero-data case to front stability ML-W);
lp-boundary conjecture (ML); mps-inequality (C(1) > 0?); basin-tails exact order; smooth BU general C^∞ case (ML∞); cww exact value.

## Next steps
1. Process returns as above (record verdicts in AUDIT.md/NOTE.md/problems.yaml; sync problem PDFs; papers; audits; revisions; confirmations).
2. More targets from the untargeted medium/high-tractability list (e.g. P006-Q1, P113-Q1, P014-Q3/Q4, P046-Q4, P037-Q7, W001-Q6) as capacity
   allows.
3. Cleanup pass of `problems/REVIEW_NOTES.md`; rebuild all PDFs.
4. Final (from ~Dec 8 morning): REPORT.md (problems checked, confirmed open, proved, failed), combined paper.pdf of all final papers
   (pdfunite), README refresh, final STATE.md.

## Standing author rule (owner, 2026-12-06)
Every author line of our outputs (paper/note `\author`, PDF `pdfauthor`, README/REPORT 'by' lines, problem PDFs, citations of our own papers)
reads exactly "Curated by Paata Ivanisvili" — no affiliation, address or e-mail. Tell every paper-writing sub-agent. Git commit author settings
are unchanged. Literature citations of published works co-authored by Paata Ivanisvili keep their normal form.

## README status disks (owner, 2026-12-06)
Last column of every README row (generated by scripts/build_index.py from problems.yaml): yellow if literature_status is SOLVED;
green / half red-half green only if our_status starts with "verified" (hostile audit + blind reconstruction) and `progress` is
`full` / `partial`; red otherwise (no progress, `progress: none`, claims under audit). Whenever an entry becomes verified, set
`progress` in the same edit and rebuild (the build warns if it is missing). Literature links: `solution_refs` / `status_refs`,
each verified with scripts/check_links.py and scripts/check_link_authors.py before merging.
Disks are 56x56 everywhere (img width="56" height="56"; all four SVGs width/height 56, viewBox 0 0 56 56), each in its own last
column whose header is padded with non-breaking spaces so the hosting site cannot compress them (checked: 273/273 disks 56x56 at 980 and 640 px).
Every reference in the Solution / literature-status columns is a link (DOI or journal page, else arXiv abs, else another stable URL
such as a zbMATH record); arXiv numbers and DOIs inside locators are linked automatically by build_index.py. README section "Results of this project": every entry with a
green/half disk, newest first by `recorded` (column "Found (verified)"); each such entry needs `result` (solved/disproved/partial), `short_title`, `keywords`
(at least five) and `recorded` (+ `recorded_commit`). Set the first three when the entry becomes verified; after committing,
run scripts/record_dates.py (fills `recorded` from git: first commit recording it as verified in problems.yaml or AUDIT.md) and
rebuild. Never type dates by hand.

## Git
Commits authored "Paata Ivanishvili <ivanishvili.paata@gmail.com>", no Co-authored-by trailer: `/home/ubuntu/bin/nzcommit "msg" [nopush]`
(runs `/home/ubuntu/bin/nzsanitize.py`, hooks dir `/home/ubuntu/nz-hooks` with only the secret scanners). `.gitignore` keeps target logs
(`!targets/**/*.log`, `!targets/**/*.out`); paper outputs must be `.txt`.
