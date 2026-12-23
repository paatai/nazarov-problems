Curated by Paata Ivanisvili

# Second check of the optional extension, paper/bumps-for-measures

22 December 2026, 04:07–04:16 PT. Checked text: `code_audit2/optional_1.diff` (md5 `a1da05a1eccd05b2ed165bd539215721`), applied to draft 1 (`main.tex` md5 `0defab31ca602c30a0960071da03ed80`). It extends Proposition 7.2 from p = 2 to all 1 < p < ∞, adds a remark, and deletes open point (2). Its author is auditor 2; the checker is the writer of the paper. Audit 1 contains the same theorem in another normalization (`code_audit1/optional_1_all_exponents.diff`, Section 5.1 of the report), found without knowledge of audit 2.

## Verdict: VALID. The proof is complete, and so is the proof of the remark. No correction.

**Statement.** Let 1 < p < ∞, q = max{1, p−1}, θ: (0,∞) → [1,∞) nondecreasing. Then (i) ∫₁^∞ dt/(t θ(t)^{1/q}) < ∞ if and only if (ii) all T_μ are bounded from L^p(μ) to L^p(ν) for all μ, ν with S = sup_Q ⟨μ⟩_Q^{p−1}⟨ν⟩_Q θ(max{⟨μ⟩_Q,⟨ν⟩_Q}) < ∞.

## Line by line

**Reduction to p ≤ 2.** Let p > 2. Since 1/(p−1) = p′−1, the power 1/(p−1) of the expression in S is ⟨ν⟩^{p′−1}⟨μ⟩θ₁(max) with θ₁ = θ^{1/(p−1)}; θ₁ is nondecreasing and ≥ 1. The kernel of the truncation of T* with respect to ν is K_δ(y,x), so (T*)_{ν,δ} is the adjoint of T_{μ,δ}, and T* runs through all Calderón–Zygmund operators with T. The omitted cubes are the same. For p′ < 2 the number q is 1, and (i) for p′ and θ₁ is ∫dt/(tθ^{1/(p−1)}) < ∞, which is (i) for p and θ. Correct.

**Sufficiency, p ≤ 2.** s = (p−1)/2 > 0; ψ = θ on (1,∞), ψ(t) = min{θ(t^{−s}), t^{−s}} on (0,1].
- ψ ≥ 1; nonincreasing on (0,1] as the minimum of two nonincreasing functions; ψ(1) = 1, so ψ is nondecreasing on [1,∞).
- H_ψ < ∞: for k ≥ 1, 1/θ(2^k) ≤ (log 2)^{−1}∫_{2^{k−1}}^{2^k}dt/(tθ). For k ≤ 0, 1/ψ(2^k) ≤ 1/θ(2^{|k|s}) + 2^{−|k|s}; at most 1+1/s of the numbers 2^{ms}, m ≥ 0, lie in [2^i,2^{i+1}), and there 1/θ(2^{ms}) ≤ 1/θ(2^i).
- a^{p−1}bψ(a) ≤ max{S,1} for a = ⟨μ⟩_Q, b = ⟨ν⟩_Q. If a > 1: ψ(a) = θ(a) ≤ θ(max{a,b}). If a ≤ 1 and b ≥ a^{−s}: ψ(a) ≤ θ(a^{−s}) ≤ θ(b). If a ≤ 1 and b < a^{−s}: a^{p−1}bψ(a) < a^{2s}a^{−s}a^{−s} = 1. The three cases cover everything.
- So M₁ < ∞. Since p ≤ 2, Proposition 7.1(b) gives (ii). I also read the proof of 7.1(b) again: r = 1/(p−1) ≥ 1 and ψ ≥ 1 are used for (M/ψ(a))^r ≤ M^r/ψ(a). Correct.

**Necessity, p ≤ 2.** μ = δ₀, η_k = 1/θ(2^{kn}), ν = Σ_{k≥1}2^{−knp}η_kδ at 2^{−k}e₁.
- η_k ≤ 1 is nonincreasing, and ν is finite. If 0 ∈ Q and k is the least index with 2^{−k}e₁ ∈ Q, then ℓ(Q) > 2^{−k}, because Q is half-open and contains two points at this distance. ν(Q) ≤ 2^{−knp}η_k/(1−2^{−np}) ≤ 2·2^{−knp}η_k, because np > 1.
- ⟨μ⟩_Q ≤ 2^{kn} and ⟨ν⟩_Q ≤ 2·2^{−kn(p−1)}η_k ≤ 2 ≤ 2^{kn}. So θ(max) ≤ θ(2^{kn}) = 1/η_k, and the expression in S is at most 2^{kn(p−1)}·2·2^{−kn(p−1)}η_k/η_k = 2.
- ∫_{2^n}^∞dt/(tθ) ≤ n log 2·Σ_{k≥1}1/θ(2^{kn}), and the integral over (1,2^n) is finite; so Ση_k = ∞ if (i) fails.
- The kernel of the first Riesz transform at x = 2^{−k}e₁, y = 0 is c_n2^{kn}, and (2^{kn})^p·2^{−knp}η_k = η_k. So ‖T_{μ,δ}1_{{0}}‖^p = c_n^pΣχ(2^{−k}/δ)^pη_k → ∞ as δ → 0, while ‖1_{{0}}‖_{L^p(μ)} = 1. Correct. For p = 2 this is the measure (6.1).

**Remark 7.4 (for p < 2 it is not enough that M₂ < ∞).** r = p′−1 > 1, 0 < ε ≤ r−1, ν with the masses 2^{−knp}/k. With ℓ(Q) = 2^{−k}u, u > 1: ⟨μ⟩ = 2^{kn}u^{−n}, ⟨ν⟩ = c2^{−kn(p−1)}k^{−1}u^{−n}, 1 ≤ c ≤ 2. Since (p−1)r = 1, ⟨ν⟩^r⟨μ⟩ = c^rk^{−r}u^{−n(r+1)}, and ψ(⟨ν⟩) ≤ C(k+log u)^{1+ε} ≤ Ck^{1+ε}(1+log u)^{1+ε}. The product is bounded because 1+ε ≤ r. The operator is unbounded because Σ1/k = ∞. Correct. So in Proposition 7.1(b) it matters which measure is bumped.

**Relation to audit 1.** For p ≤ 2 the two statements are the same. For p > 2 audit 1 uses ⟨ν⟩^{p′−1}⟨μ⟩θ(max) with ∫dt/(tθ) < ∞; replace θ by θ^{1/(p−1)}. The proofs are the same.

## Consequences for the text

- One sentence of draft 1 would become ambiguous: open point (1) of Section 8.3 speaks about L², and refers to condition (7.2). It now begins with "Let p = 2".
- After Theorem 1.1 the introduction now says that both statements of Section 7 have versions for all 1 < p < ∞.

## Numerical check (evidence only)

`code_second_check/check_optional.py`, `check_optional.txt`: the identity in the reduction (100,000 samples), the three cases of the sufficiency (300,000 samples, largest quotient 1.000000, no violation of monotonicity), the supremum in the example (between 1.07 and 1.85, the proof gives ≤ 2), and M₂ in Remark 7.4 (does not grow with the depth).
