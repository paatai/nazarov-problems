# STATE (resume point for a follow-up run)

Last updated: 2026-12-06 04:08 PT (= 12:08 UTC; hour ~8 of 72; deadline Tue 2026-12-08 20:00 PT = 2026-12-09 04:00 UTC).
Pacific time in December is PST = UTC−8 (see the erratum at the top of PROGRESS.md: earlier stamps ran up to ~1 h fast).

## Phases
- Catalogue: DONE (144 papers + Nazarov's own page W001 + 26 attributed problems). `CATALOG.md` via `scripts/build_catalog.py`.
- Openness: DONE (`catalog/openness/*.md` → `OPEN_STATUS.md` via `scripts/build_open_status.py`; policy for unrefereed claims in
  `catalog/INSTRUCTIONS_openness.md`). Stale summary tables at the top of some openness files (B, D, E1) — blocks are authoritative.
- Problem collection: `problems.yaml` (237 entries, stable ids N001–N237; `scripts/gen_problems_yaml.py` keeps ids and our_status),
  195 problem PDFs (`problems/<id>-<slug>/`), README index (`scripts/build_index.py`, `scripts/build.sh`). Writers' factual doubts in
  `problems/REVIEW_NOTES.md` (cleanup pass TO DO). "Our progress" sections filled for the final papers so far (N018, N023, N076, N096,
  N131, N146, N182, N217, N231, ...); fill the rest as papers become final.
- Attack: 18 target folders in `targets/` (NOTE.md ledger + AUDIT.md each). Protocol `targets/ROLES.md`; template `targets/LAUNCH_TEMPLATE.md`.

## Final papers (passed two independent paper audits; `paper/<slug>/STATUS.md`)
1. backward-uniqueness (P134-Q3), v2, 21 pp.   2. flotation-continuum (P144-Q2), 12 pp.   3. nry-constant (P139-Q2), 14 pp.
4. abn-constant (P005-Q1), 7 pp.   5. lp-consensus (P142-Q1), 14 pp.   6. jlm-constants (P067-Q6), 16 pp.
7. mini-observations (O1, O2′, O4, O5), 9 pp.   8. nodal-variance (P127-Q1, Var N ≤ C n^{7/2}), 12 pp.

## Verified, paper in progress
- nazarov-q11 (W001-Q11, negative answer; weights refuting PRY Remark 3.8): paper 13 pp.; audit 1 re-review PASS (+novelty check, optional
  wording S1–S4 in AUDIT_paper_1.md to apply after audit 2); audit 2 re-review running.
- chemotaxis-bound (P126-Q2/Q1): paper 13 pp.; audit 1 PASS WITH MINOR REVISIONS; audit 2 running; then revise + confirm.
- gef-basins (P037-Q3/Q5: Theorem A E S = 8/3, E deg = 8; Theorem B E N_z < 8/3, E M < 8): paper 22 pp.; two paper audits running.
- maximal-lower-bound (P089-Q2/P107-Q2: c_n(p) = p/(p−1) for all n): paper writer running.
- gef-normality (P064: Q1, Q2 yes; Q3 per reading): paper writer running.
- energy-chain (W001-Q7, partial: existence/uniqueness; sup u ≤ min{1+t, 3/4+√(9/16+1.122t)}; u_k ≤ 1+1.2√(k+5) for all t; constant
  forcing: exponential relaxation on cones, ℓ²(2^{−k}) contraction): paper writer running; blind check of C2′, C4(c)(d), C5, C6, ML-T
  running (until it returns these sit in a separate deletable section of the paper); literature check running; round-4 constructor D
  (zero-data constant-forcing case; translation-invariant lemma) running. The uniform bound remains OPEN.

## Claims under audit
- cww-constant (P135): hostile VALID (enclosure 1.2861124… ≤ c ≤ 1.2861147…); blind reconstruction running.
- lp-boundary (P142-Q2): partial results; hostile audit (+ literature vs Gan–Peres–Zuo) and blind reconstruction running.

## Running constructors (third wave, launched 03:00 PT)
smooth-backward-uniqueness (P134-Q2), basin-tails (P037-Q4), nazarov-q9 (W001-Q9), lpp-weights (P121-Q2), mps-inequality (P007-Q1).

## Next steps
1. As audits return: mark verified in AUDIT.md/NOTE.md/problems.yaml; papers (paper/<slug>/), two paper audits each, revise, confirm.
2. Fill "Our progress" sections of target problem PDFs; cleanup pass from REVIEW_NOTES.md; rebuild with scripts/build.sh.
3. Fourth-wave targets as capacity allows (candidates in OPEN_STATUS.md: P040-Q1, P031-Q1, P004-Q5, P131-Q3, P117-Q1, P046-Q4).
4. Final: REPORT.md, combined paper.pdf of all final papers (pdfunite / pdfpages), final README refresh.

## Git
Commits authored "Paata Ivanishvili <ivanishvili.paata@gmail.com>", no Co-authored-by trailer: `/home/ubuntu/bin/nzcommit "msg"`
(runs `/home/ubuntu/bin/nzsanitize.py` — removes company names — and uses hooks dir `/home/ubuntu/nz-hooks` with only the secret
scanners). If missing on a new VM, recreate: `git -c core.hooksPath=<dir with only secret-scanner hooks> commit` with GIT_AUTHOR_* and
GIT_COMMITTER_* set as above.
