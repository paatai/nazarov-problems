Curated by Paata Ivanisvili.

# Blind reconstruction C, statements-only brief (target `bellman-equation-solvability`, problem N012)

Level 1: you get the hypotheses and the claimed conclusion only. Prove or refute it with your own complete proof.

**Allowed reading:** this brief; `/tmp/work/RULES_BLIND.md`; the sheet `problems/N012-*/problem.tex` (Theorem 1 and the Proposition there are verified; you may use their statements, with exactly their hypotheses, and the short proof of the Proposition that is printed there).
**Forbidden:** every other file in `targets/bellman-equation-solvability/`; the folder `paper/`; `STATE.md`, `PROGRESS.md`, `REPORT.md`; the git history.
**Write only** `targets/bellman-equation-solvability/blind_reconstruction_C.md`.

## Setting
Exactly the paragraph "Setting" of the sheet (D with interior Omega, C closed and spanning, chords and drifts with finite gains G, H >= 0, bonus g : D -> [-inf, inf) upper semicontinuous in Omega, Bellman function B, infinitesimal gains f, h, the problem (P) with (P1) to (P4)).

## Claim N'
Assume that every internal move from a point of Omega is admissible (there may be others; gains need not be additive). Assume that g is finite in Omega (nothing is assumed about g on D minus Omega, and no local bound is assumed),
and that -inf < B < inf on D (no local bound is assumed). Then (P) has a solution V with V <= B on D. In other words, in the Proposition of the sheet the two hypotheses "g locally bounded from below in Omega" and "B locally bounded in Omega" can be omitted, and "g finite on D" can be weakened to "g finite in Omega and B > -inf on D".

## What to deliver
VALID (complete proof), INVALID (counterexample or failing step), or NOT RECONSTRUCTED (the precise missing step). State which properties of g you use, and whether upper semicontinuity of g in Omega is needed.
