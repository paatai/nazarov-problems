Curated by Paata Ivanisvili.

# Blind reconstruction S — statements-only brief (target `lambda-p-direction-two`, problem N127)

You are a BLIND RECONSTRUCTOR at level 1 for an extension of a verified result: you get the claimed conclusion only.

**Allowed reading:** this brief; `targets/ROLES.md`; `/tmp/work/supp/RULES_SUPP.md`; the problem sheet `problems/N127-*/problem.tex`; `targets/lambda-p-direction-two/constructor_A.md` (it passed a hostile audit and a blind reconstruction; you may use all its statements); the literature (third-party sources only in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/lambda-p-direction-two/`; every other folder under `targets/`; `paper/`; `STATE.md`, `PROGRESS.md`; the git history.

**Write only** `targets/lambda-p-direction-two/blind_reconstruction_S.md` and code in `targets/lambda-p-direction-two/code_blind_S/`.

## Setting
Notation of `constructor_A.md`: μ is the normalized Lebesgue measure on 𝕋, λ_q(Λ) = sup{‖f‖_q/‖f‖_2 : 0 ≠ f ∈ L²_Λ}, K_p(Λ) = sup{∫log^{(p−2)/2}(1+1/|f|)dμ : f ∈ L²_Λ, ‖f‖_2 = 1}. Theorem 1 there gives for every q > 4 a set Λ, depending on q, with K_p(Λ) < ∞ for all p > 2 that is a Λ(4)-set but not a Λ(q)-set.

## Claim
**S1.** There is **one** set Λ of positive integers such that (a) μ{|f| ≤ e^{−u}} ≤ Ce^{−c√u} for all u ≥ 0 and all f ∈ L²_Λ with ‖f‖_2 = 1, hence K_p(Λ) < ∞ for every p > 2; (b) Λ is a Λ(4)-set; (c) Λ is not a Λ(q)-set for any q > 4.
**S2 (literature).** S1 is not in print. Check this.
(If you get (a) in a weaker form that still gives K_p(Λ) < ∞ for every p > 2, that is enough for the sheet; say what you prove.)

## What to deliver
VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step).
