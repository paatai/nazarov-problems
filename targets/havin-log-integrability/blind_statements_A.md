Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `havin-log-integrability`, problem(s) N128)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N128-*/problem.tex`, `problems/N127-*/problem.tex`, `problems/N133-*/problem.tex`; the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/havin-log-integrability/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/havin-log-integrability/blind_reconstruction_A.md` and code in `targets/havin-log-integrability/code_blind_A/`.

## Setting
𝕋 = ℝ/2πℤ, μ normalized Lebesgue measure, spec f = {n ∈ ℤ: f̂(n) ≠ 0}. A set Λ ⊂ ℤ is a B₂-set if λ₁+λ₄ = λ₂+λ₃ (λ_i ∈ Λ) implies {λ₁,λ₄} = {λ₂,λ₃}; equivalently, every r ≠ 0 has at most one representation
r = λ−λ' with λ, λ' ∈ Λ (Zygmund's condition R(Λ) = sup_{r≠0}#{(λ,λ'): λ−λ' = r} < ∞ with the smallest possible value 1).

## Claims
**P1 (main).** There are a B₂-set Λ ⊂ ℤ and a function f ∈ C^∞(𝕋), f ≠ 0, with spec f ⊂ Λ, such that ∫_𝕋 log(1+1/|f|)dμ = ∞.
So the answer to Havin's question (is log(1+1/|f|) integrable for every nonzero f ∈ L² with Zygmund-lacunary spectrum?) is negative.

**P2 (a slightly smaller function).** In P1 one can achieve ∫_𝕋 φ(1/|f|)dμ = ∞ for every nondecreasing φ ≥ 0 with φ(x) ≥ c·log x/log log log x for large x (c > 0).

**P3 (cyclic vectors).** There is a sequence a = (a_n)_{n∈ℤ} with a_n = O(|n|^{−K}) for every K, supported on a B₂-set, which is a cyclic vector of the bilateral shift on ℓ²(ℤ) and of its inverse.

**P4 (Λ(p)-sets).** For every integer s ≥ 2 there are a Λ(2s)-set Λ ⊂ ℤ (that is, ‖h‖_{2s} ≤ C‖h‖_2 for all h ∈ L² with spec h ⊂ Λ) and f ∈ C^∞(𝕋), f ≠ 0, spec f ⊂ Λ, with ∫_𝕋 log^{s−1}(1+1/|f|)dμ = ∞.

**P5 (literature).** P1–P4 are not in print. Check this; in particular Nazarov's 1995 preprint, the papers of Mandelbrojt, Hare, Mikheev, Astashkin, Havin–Jöricke, and the literature on cyclic vectors with lacunary support.

If you can prove P1 only with "R(Λ) < ∞" in place of "B₂-set", say so; that already answers the question.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P1, P2, P3, P4, P5.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
