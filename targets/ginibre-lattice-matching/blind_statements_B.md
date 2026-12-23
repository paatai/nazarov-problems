Curated by Paata Ivanisvili.

# Blind reconstruction B, statements-only brief (target `ginibre-lattice-matching`, problem N063)

You wrote `blind_reconstruction_A.md`, a complete proof for the Ginibre process. Now a more general claim. Level 1: only the statement is given.

**Allowed reading:** this brief, your own report `blind_reconstruction_A.md`, `blind_statements_A.md`, and what was allowed there.
**Forbidden:** as before: every other file in `targets/ginibre-lattice-matching/` (constructor report, audits, `AUDIT.md`), other targets, `paper/`, `STATE.md`, `PROGRESS.md`, the git history.
**Write only** `targets/ginibre-lattice-matching/blind_reconstruction_B.md`.

## Claim H
Let P be a translation-invariant simple point process in the plane with intensity 1/pi, and let X_psi be the sum of psi over the points of P. Assume that there is a constant C_0 such that

  log E exp(t (X_psi - E X_psi)) <= C_0 A^2 t^2 for all real t,

whenever psi is a real C^infinity function supported in a disc of radius l >= 1 with |psi| <= A and l^2 |Delta psi| <= A. (Nothing is assumed for l < 1, and P need not be determinantal or ergodic.)
Then the conclusions of G1 and of the first sentence of G2 hold for P in place of the Ginibre process, with constants C, c > 0 that depend only on C_0: an invariant matching of the lattice sqrt(pi) Z^2 with P with tails C exp(-c R^4), and a
transportation of (1/pi) m to P with the same tails.

## What to deliver
Go through your own proof line by line and list every place where a property of the Ginibre process is used. For each one say whether the hypothesis of Claim H gives it, and write the replacement in full where it is needed (number of points in small discs, singular sums over points near z, functions that are only C^2, dependence of the constants,
measurability and invariance without ergodicity). Verdict VALID (complete), INVALID (counterexample) or NOT RECONSTRUCTED (the precise missing step).
