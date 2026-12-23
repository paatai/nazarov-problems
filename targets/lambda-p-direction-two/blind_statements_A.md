Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `lambda-p-direction-two`, problem(s) N127)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N127-*/problem.tex`; the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/lambda-p-direction-two/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/lambda-p-direction-two/blind_reconstruction_A.md` and code in `targets/lambda-p-direction-two/code_blind_A/`.

## Setting
𝕋 = ℝ/2πℤ, μ normalized Lebesgue measure. For p > 2 put s = (p−2)/2. For Λ ⊂ ℤ let L²_Λ = {f ∈ L²(𝕋): f̂(k) = 0 for k ∉ Λ},
λ_p(Λ) = sup{‖f‖_p/‖f‖_2 : 0 ≠ f ∈ L²_Λ},  K_p(Λ) = sup{∫_𝕋 log^s(1+1/|f|)dμ : f ∈ L²_Λ, ‖f‖_2 = 1}.
Λ is a Λ(q)-set if λ_q(Λ) < ∞. For finite F ⊂ ℤ^r the same quantities are defined with f(z) = Σ_{m∈F}c_m z^m on 𝕋^r with Haar probability P. The Hamming distance of
m, m' ∈ ℤ^r is the number of coordinates in which they differ.

## Claims
**P1 (main).** For every q > 4 there are a set Λ of positive integers and C, c > 0 such that
(a) μ{|f| ≤ e^{−u}} ≤ Ce^{−c√u} for all u ≥ 0 and all f ∈ L²_Λ with ‖f‖_2 = 1; hence K_p(Λ) < ∞ for every p > 2;
(b) every integer has at most one representation λ+λ' with λ ≤ λ', λ, λ' ∈ Λ (so Λ is a Λ(4)-set);
(c) Λ is not a Λ(q)-set.
So the direction "K_p(Λ) < ∞ ⟹ Λ is a Λ(p−ε)-set" of the conjecture on the sheet is false for every p > 4.

**P2 (small-ball estimate, uniform in the dimension).** Let n ≥ 2, 0 < κ ≤ 1, r ≥ 1, and let F ⊂ {0,…,n−1}^r be such that any two distinct points of F have Hamming distance at least κr. Let λ = λ_4(F). Then for every
f with spectrum in F and ‖f‖_2 = 1 and every 0 < ε ≤ 1: P(|f| ≤ ε) ≤ Cλ⁴ε^γ with an absolute constant C and γ = γ(n,κ) > 0 (one can take γ = κ/(4(n−1)log 3)). The bound does not depend on r.

**P3 (consequence).** Under the hypotheses of P2, K_p(F) ≤ C(p,n,κ)(1+log λ_4(F))^{(p−2)/2} for every p > 2.

**P4 (literature).** P1 and P2 are not in print. Check this.

You may prove P1 by any route; P2 is stated separately because it is of independent interest.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P2, P1, P3, P4.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
