Curated by Paata Ivanisvili.

# Blind reconstruction R6 — statements-only brief (target `upper-tail-finite-smoothness`, problem N095)

You are a BLIND RECONSTRUCTOR at level 1 for an extension of a verified result: you get the claimed conclusion only.

**Allowed reading:** this brief; `targets/ROLES.md`; `/tmp/work/supp/RULES_SUPP.md`; the problem sheet `problems/N095-*/problem.tex`; `targets/upper-tail-finite-smoothness/constructor_A.md` (it proves the theorem below for s > 3m/2 and has passed a hostile audit and a blind reconstruction; you may use all its statements and proofs, as far as they apply);
`targets/natural-upper-tail-bf/constructor_A.md`; the literature (third-party sources only in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/upper-tail-finite-smoothness/` (audits, blind reconstructions, code folders, `AUDIT.md`); every other folder under `targets/`; `paper/`; `STATE.md`, `PROGRESS.md`; the git history.

**Write only** `targets/upper-tail-finite-smoothness/blind_reconstruction_R6.md` and code in `targets/upper-tail-finite-smoothness/code_blind_R6/`.

## Setting
As in `constructor_A.md`, class (S): F is a real centred stationary Gaussian field on ℝ^m, m ≥ 2, with a spectral density ρ, ρ(ξ) ≤ C_0(1+|ξ|)^{−2s} a.e., ρ(ξ) ≥ c_0|ξ|^{−2s} for a.e. |ξ| ≥ A. There s > 3m/2 is assumed. Now assume only **s > m/2 + 2**, which is equivalent to: F has C² paths (given (S)).

## Claims
**R6-1 (main claim).** Theorem 2 of `constructor_A.md` (joint exponential tails for the numbers of peaks in unit cells, no separation, uniformly in ℓ) holds for every s > m/2 + 2.
**R6-2.** Theorems 1 and 3 and Corollary 4 of `constructor_A.md` (upper tail at the speed R^m at every level, exactness of the speed, two-sided bound) hold for every s > m/2 + 2; so do the statements on finite range and on Matérn fields with this range of s.
**R6-3.** Check for which s each of Sections 2–7, 9 and 10 of `constructor_A.md` is valid: do they use only s > m/2 + 2 (and D + 1 > s)? List every place where more is used.

(If you cannot get all s > m/2 + 2, a larger range than s > 3m/2 is already useful; say what you prove.)

## What to deliver
For each claim: VALID (with your own complete proof of everything that is not already proved in `constructor_A.md` for this range), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). R6-1 has priority.
