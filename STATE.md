# STATE (resume point for a follow-up run)

Last updated: 2026-12-06 01:58 PT (hour ~6 of 72; deadline Tue 2026-12-08 20:00 PT).

## Phases
- Catalogue: DONE (144 papers + Nazarov's own page W001 + 26 attributed problems). `CATALOG.md` via `scripts/build_catalog.py`.
- Openness: DONE (`catalog/openness/*.md` → `OPEN_STATUS.md` via `scripts/build_open_status.py`; policy for unrefereed claims in
  `catalog/INSTRUCTIONS_openness.md`). Stale summary tables at the top of some openness files (B, D, E1) — blocks are authoritative.
- Problem collection: DONE first pass — `problems.yaml` (237 entries, stable ids N001–N237; `scripts/gen_problems_yaml.py` keeps ids),
  195 problem PDFs built (`problems/<id>-<slug>/`), README index (`scripts/build_index.py`, `scripts/build.sh`). Writers' factual doubts
  in `problems/REVIEW_NOTES.md` (cleanup pass TO DO). "Our progress" sections of target problems must be filled from AUDIT.md
  (done: N182; TO DO: N124, N217, N120, N131, N065/N067, others as verified).
- Attack: 15 targets in `targets/` (each NOTE.md ledger + AUDIT.md). Protocol `targets/ROLES.md`; second-wave template
  `targets/LAUNCH_TEMPLATE.md`.

## Verified results (hostile audit + blind reconstruction both VALID; recorded in targets/<slug>/AUDIT.md)
1. backward-uniqueness (P134-Q3): backward uniqueness fails for small-Lipschitz G (B1); plus further counterexamples (multiplication
   operator, indefinite kinetic A), backward uniqueness for A ≤ 0 and for A ≥ 0 injective with small linear / C² gradient G.
   Paper v1 FINAL (two paper audits PASS) in paper/backward-uniqueness/v1/; v2 (adds the further results) being written → needs 2 audits.
2. flotation-continuum (P144-Q2): continuous family of pairwise affinely non-equivalent planar bodies homothetic to their flotation
   bodies. Paper written; audit 1 PASS WITH MINOR REVISIONS; audit 2 pending → then revise.
3. gef-basins Theorem A (P037-Q3/Q5 partial): a.s. no saddle connections; E S(a_0) = 8/3; Palm E deg = 8. Theorem B (E N_0 < 8/3,
   Palm E M < 8; computer-assisted robust configurations) under audit. Paper after Theorem B.
4. lp-consensus (P142-Q1): Question 6.1 of Amir–Nazarov–Peres answered negatively, even for fixed (2,3,1/4). Paper written; two
   paper audits running.
5. nry-constant (P139-Q2): sharp constant κ ≈ 0.0902866 (sextic root) in NRY's auxiliary inequality; 1/12 false. Paper written
   (with certificate code); two paper audits running.
6. abn-constant (P005-Q1): Nazarov's π/2 conjecture false (exponent π for intervals; folklore risk high, cf. Kulikov 2026) and exponent
   2π+δ when one set is an interval (verified); sharp π for one interval via Tikhonov–Yuditskii (AB3′): blind VALID, hostile pending.

## Claims under audit
- maximal-lower-bound (P089-Q2/P107-Q2): c_1(p) = p/(p−1) and c_2(p) = p/(p−1) (literature: NEW for n=1).
- jlm-constants (P067-Q6): exact Gaussian JLM constant on α ∈ (1/2,1) (blind VALID; literature NEW; hostile pending).
- chemotaxis-bound (P126-Q2/Q1), nodal-variance (P127-Q1: Var N ≤ C n^{7/2}), nazarov-q11 (W001-Q11: negative answer).
- mini-observations O1, O2, O4, O5 (batched audit running).

## Running constructors
- energy-chain (W001-Q7): round 2 on missing lemma ML1 (numerical sup ≈ 1.446; no proof yet).
- gef-normality (P064-Q1/Q2), cww-constant (P135-Q1/Q2): note-writer + constructor A.

## Next steps
1. As audits return: mark verified in AUDIT.md/NOTE.md/problems.yaml; write papers (paper/<slug>/), two paper audits each, revise.
2. Fill "Our progress" sections of target problem PDFs; cleanup pass from REVIEW_NOTES.md; rebuild with scripts/build.sh.
3. More second-wave targets as capacity allows (candidates in OPEN_STATUS.md: P040-Q1, P031-Q1, P007-Q1, P004-Q5, P142-Q2, P121-Q2,
   P131-Q3, P117-Q1, W001-Q9, P046-Q4, P134-Q2, P037-Q4).
4. Final: REPORT.md, combined paper.pdf of all final papers (pdfunite / pdfpages), final README refresh.

## Git
Commits authored "Paata Ivanishvili <ivanishvili.paata@gmail.com>", no Co-authored-by trailer: `/home/ubuntu/bin/nzcommit "msg"`
(runs `/home/ubuntu/bin/nzsanitize.py` — removes company names — and uses hooks dir `/home/ubuntu/nz-hooks` with only the secret
scanners). If missing on a new VM, recreate: `git -c core.hooksPath=<dir with only secret-scanner hooks> commit` with GIT_AUTHOR_* and
GIT_COMMITTER_* set as above.
