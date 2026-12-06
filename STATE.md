# STATE (resume point for a follow-up run)

Last updated: 2026-12-05 22:45 PT (hour ~2.9 of 72).

## Phases
- Phase 1 (catalogue): DONE — 144 papers (`data/master_list.json`), 255 problems in `catalog/papers/*.md`, 26 attributed problems
  (`catalog/attributed/`, `catalog/ATTRIBUTED_INDEX.md`), Nazarov's own archived "Unsolved problems" page being catalogued as `W001`.
  `CATALOG.md` compiled by `scripts/build_catalog.py`.
- Phase 2 (openness): mostly done — `catalog/openness/{B,C1,C2,D,E1,E2,F,G,ATT}*.md`; pending A1, A2, W001. `OPEN_STATUS.md` compiled
  by `scripts/build_open_status.py`. Policy for unrefereed claims in `catalog/INSTRUCTIONS_openness.md` (AI-only/machine-only → UNCLEAR).
- Phase 3 (attack): 6 targets running (see below). Protocol: `targets/ROLES.md`.
- Problem collection: generator `scripts/gen_problems_yaml.py` (stable ids N###, twins merged) → `problems.yaml`; writers follow
  `problems/INSTRUCTIONS.md`; `scripts/build.sh` builds PDFs + README index. TO DO once A1/A2/W001 finish.

## Targets (targets/<slug>/NOTE.md has the ledger)
1. gef-basins (P037-Q3/Q5, NSV 2007): Theorem A claimed (constructor A) — audit + blind reconstruction running; constructor A2
   (alternate), constructor B (loop/double-edge ⇒ E N_z < 8/3), computation, killer, literature running.
2. backward-uniqueness (P134-Q3, Nazarov–Zumbrun): B1 claimed (constructor A) — audit + blind reconstruction running; alt constructor,
   literature running.
3. flotation-continuum (P144-Q2): constructors A (IFT) and B (topological) running.
4. nry-constant (P139-Q2): constructor running (1/12 refuted numerically; sharp constant ≈ 0.0903 sought).
5. lp-consensus (P142-Q1, Amir–Nazarov–Peres Q6.1): constructor (star counterexample) + computation running.
6. abn-constant (P005-Q1): constructor + literature running (Nazarov's π/2 conjecture false for intervals: exponent π).

## Next steps
1. When an audit pair returns VALID/VALID: mark "verified" in NOTE/AUDIT and problems.yaml; write paper under `paper/<slug>/`.
2. Generate problems.yaml and launch problem-PDF writers (6 batches); build README index.
3. Second-wave targets candidates: P007-Q1 (MPS inequality Δ=1), P004-Q5 (Turán constant), P127-Q1 (variance), P040-Q1 (ε^15),
   P126-Q1/Q2, P046-Q4, P031-Q1, P067-Q6, P045-Q1, P129-Q1, W001 problems.

## Git
Commits must be authored "Paata Ivanishvili <ivanishvili.paata@gmail.com>" with no Co-authored-by trailer: use
`/home/ubuntu/bin/nzcommit "msg"` (runs `/home/ubuntu/bin/nzsanitize.py`, uses hooks dir `/home/ubuntu/nz-hooks` = secret scanners
without the co-author hook). If those helper files are missing in a new VM, recreate them: commit with
`git -c core.hooksPath=<dir with only the secret-scanner hooks> commit` and author/committer env vars set as above.
