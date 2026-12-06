# STATE (resume point for a follow-up run)

Last updated: 2026-12-06 09:20 PT (= 17:20 UTC; hour ~13 of 72; deadline Tue 2026-12-08 20:00 PT = 2026-12-09 04:00 UTC).
Pacific time in December is PST = UTC−8 (see the erratum at the top of PROGRESS.md: stamps before 04:00 PT on Dec 6 ran up to ~1 h fast).

## Phases
- Catalogue: DONE (144 papers + Nazarov's own page W001 + 26 attributed problems). `CATALOG.md` via `scripts/build_catalog.py`.
- Openness: DONE (`catalog/openness/*.md` → `OPEN_STATUS.md` via `scripts/build_open_status.py`).
- Problem collection: `problems.yaml` (237 entries N001–N237), 195 problem PDFs, README index (`scripts/build.sh [ids]` rebuilds PDFs + index).
  Every problem with verified results has a filled header + "Our progress" section (paper final / in preparation). Cleanup pass from
  `problems/REVIEW_NOTES.md` still TO DO.
- Attack: target folders in `targets/` (NOTE.md ledger + AUDIT.md each). Protocol `targets/ROLES.md`; launch template `targets/LAUNCH_TEMPLATE.md`.

## Final papers (passed two independent paper audits; `paper/<slug>/STATUS.md`) — 18
abn-constant (7 pp.), backward-uniqueness v2 (21), chemotaxis-bound (13), cww-constant (17), energy-chain (23), flotation-continuum (12),
gef-basins (23), gef-normality (18), jlm-constants (16), lp-boundary (21), lp-consensus (14), maximal-lower-bound (12), mini-observations (9),
mps-inequality (10), nazarov-q9 (19; Nazarov's problem 9 answered negatively, C(K) ≍ log K), nodal-variance (12), nry-constant (14),
smooth-backward-uniqueness (16).

## Papers in progress
- nazarov-q11 (13 pp.): both re-reviews done earlier; audit 2 required the Miamee 1993 citation (applied 09:15 PT with optional S1–S4/R2);
  round-2 confirmations by both auditors running (agents bc-3630405f…, bc-df74e24f…).
- basin-tails (13 pp.): verified (hostile + blind); two paper audits running.
- lpp-weights: verified (hostile + blind); paper writer running.

## Fourth wave (launched 09:10 PT; note-writer + constructor A each, time-boxed ~3 h)
salem-lp (W001-Q4), saw-maximal-paths (P121-Q1), beckner-cube (P117-Q1), gradient-curve-tail (P037-Q2), nonsmooth-decay (P134-Q1),
nodal-concentration (P040-Q1/P067-Q15), turan-constant (P004-Q5), five-conditions (P011-Q2).
For each completed constructor: hostile audit (+ literature) and blind reconstruction in parallel; then paper writer; then two paper audits.

## Open but attacked (no full solution): energy-chain uniform bound (W001-Q7; round 4 reduced zero-data case to front stability ML-W);
lp-boundary conjecture (ML); mps-inequality (C(1) > 0?); basin-tails exact order; smooth BU general C^∞ case (ML∞); cww exact value.

## Next steps
1. Process returns as above (record verdicts in AUDIT.md/NOTE.md/problems.yaml; sync problem PDFs; papers; audits; revisions; confirmations).
2. More targets from the untargeted medium/high-tractability list (e.g. P031-Q1, P006-Q1, P113-Q1, P014-Q3/Q4, P046-Q4, P037-Q7, P121-Q1 done
   in wave 4, W001-Q4 done in wave 4) as capacity allows.
3. Cleanup pass of `problems/REVIEW_NOTES.md`; rebuild all PDFs.
4. Final (from ~Dec 8 morning): REPORT.md (problems checked, confirmed open, proved, failed), combined paper.pdf of all final papers
   (pdfunite), README refresh, final STATE.md.

## Standing author rule (owner, 2026-12-06)
Every author line of our outputs (paper/note `\author`, PDF `pdfauthor`, README/REPORT 'by' lines, problem PDFs, citations of our own papers)
reads exactly "Curated by Paata Ivanisvili" — no affiliation, address or e-mail. Tell every paper-writing sub-agent. Git commit author settings
are unchanged. Literature citations of published works co-authored by Paata Ivanisvili keep their normal form.

## Git
Commits authored "Paata Ivanishvili <ivanishvili.paata@gmail.com>", no Co-authored-by trailer: `/home/ubuntu/bin/nzcommit "msg" [nopush]`
(runs `/home/ubuntu/bin/nzsanitize.py`, hooks dir `/home/ubuntu/nz-hooks` with only the secret scanners). `.gitignore` keeps target logs
(`!targets/**/*.log`, `!targets/**/*.out`); paper outputs must be `.txt`.
