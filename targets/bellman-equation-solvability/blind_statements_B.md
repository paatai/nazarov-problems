Curated by Paata Ivanisvili.

# Blind reconstruction B, statements-only brief (target `bellman-equation-solvability`, problem N012)

Level 1: you get the hypotheses and the claimed conclusion only. Prove or refute it with your own complete proof.

**Allowed reading:** this brief; `/tmp/work/RULES_BLIND.md`; the sheet `problems/N012-*/problem.tex` (Theorem 1 there is verified; you may use its statement, with exactly its hypotheses).
**Forbidden:** every other file in `targets/bellman-equation-solvability/`; the folder `paper/`; `STATE.md`, `PROGRESS.md`, `REPORT.md`; the git history.
**Write only** `targets/bellman-equation-solvability/blind_reconstruction_B.md`.

## Setting
Exactly the paragraph "Setting" of the sheet: state space D with interior Omega, chords and drifts with gains G and H, bonus g, Bellman function B, continuous infinitesimal gains f and h with
G(x,alpha) >= f(x,alpha) - o(|alpha|^2) and H(x,beta) >= h(x,beta) - o(|beta|), internal moves, and the problem (P) with the conditions (P1) to (P4). Here (P3) concerns internal moves only.

## Claim N
Assume that every internal move from a point of Omega is admissible. There may be further admissible moves from points of Omega (which are not internal), and the gains need NOT be additive.
Assume that g is finite on D, upper semicontinuous in Omega and locally bounded from below in Omega. If B is finite on D and locally bounded in Omega, then (P) has a solution V with V <= B on D.

(So solvability of the equation is necessary for the estimate under these hypotheses, although by Theorem 2 of the sheet B itself need not be a solution, and a solution need not bound B.)

## What to deliver
VALID (complete proof), INVALID (counterexample or failing step), or NOT RECONSTRUCTED (the precise missing step). Test the claim on the examples (a) to (c) of Theorem 2 of the sheet: say what V is there, or why a hypothesis fails.
Say whether any hypothesis is superfluous or missing (for example: g finite; moves that start in D minus Omega; integrals that may be infinite).
