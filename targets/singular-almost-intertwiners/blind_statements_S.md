Curated by Paata Ivanisvili.

# Blind reconstruction S — statements-only brief (target `singular-almost-intertwiners`, problem N013)

You are a BLIND RECONSTRUCTOR at level 1 for an extension of a verified result: you get the claimed conclusion only.

**Allowed reading:** this brief; `targets/ROLES.md`; `/tmp/work/supp/RULES_SUPP.md`; the problem sheet `problems/N013-*/problem.tex`; `targets/singular-almost-intertwiners/constructor_A.md` (it passed a hostile audit and a blind reconstruction; you may use all its statements and constructions); the literature (third-party sources only in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/singular-almost-intertwiners/`; every other folder under `targets/`; `paper/`; `STATE.md`, `PROGRESS.md`; the git history.

**Write only** `targets/singular-almost-intertwiners/blind_reconstruction_S.md` and code in `targets/singular-almost-intertwiners/code_blind_S/`.

## Setting
μ is a Borel probability measure on the unit circle 𝕋, singular with respect to the Lebesgue measure; U is the multiplication by z on L²(μ); X is a bounded operator on L²(μ). For N ≥ 1
A_N^+(X) = (1/N)Σ_{n=0}^{N−1}U^{−n}XU^n (future), A_N^−(X) = (1/N)Σ_{n=0}^{N−1}U^nXU^{−n} (past). All limits are taken in the weak operator topology. μ is a *Rajchman measure* if ∫zⁿdμ → 0 as |n| → ∞.

## Claims
**S1 (main claim).** There are a singular Rajchman probability measure μ on 𝕋 and, for every integer r ≥ 3, a bounded operator X on L²(μ) with rank(XU−UX) = r such that A_N^+(X) → 0 as N → ∞, while A_N^−(X) does not converge.
**S2 (what it answers).** S1 answers the open items (c) and (d) of the sheet N013: exactly one averaged wave operator can exist if the commutator has rank three; and the conjecture of Bessonov and Kapustin for Rajchman measures (U^nXU^{−n} − U^{−n}XU^n → 0 without averages) is false for every rank r ≥ 3, also with averages. Check the exact wording of the conjecture in the source (R. V. Bessonov, V. V. Kapustin, arXiv version, p. 4).
**S3 (literature).** S1 is not in print. Check this.

Useful parts, if you cannot get everything: (i) S1 for r = 3 without the Rajchman property; (ii) a singular Rajchman measure and an X with rank three for which A_N^−(X) − A_N^+(X) does not tend to 0. Say what you prove.

## What to deliver
For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). S1 has priority.
