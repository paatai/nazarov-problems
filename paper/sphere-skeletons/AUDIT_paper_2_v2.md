# Paper audit 2 (version 2): `paper/sphere-skeletons/main.tex` (problem N069)

Status: IN PROGRESS (verdict to be filled in).

Auditor: paper auditor 2, version 2. Audited file: `paper/sphere-skeletons/main.tex` / `main.pdf` (v2, 33 pp.). Version 1 (FINAL) is commit `ceb7129`.

## Notes (incremental)

- Section 8 read first, from the paper alone. Proposition 8.1 (gradient formula): algebra verified; reduction step has a gap when the antipode of x is in A (see details).
- Re-derived line by line: 8.1-8.24 (chords, crossing directions, fold map, exclusion, the eleven down-set equations, ridge lemma, Theorem 8.14 (i)-(iv), tube lemma, Cor 8.17, Lemma 8.18 incl. dumbbell exclusion, Theorem 8.19, passage lemma, Theorem 8.21 Steps 1-4, Prop 8.22, Prop 8.23 (a)-(c)). No mathematical error found besides the 8.1 gap.
- Numerics (code_audit2_v2/check_sec8.py, check_sec8_extra.py): all checks pass (see section "Numerical spot checks").
