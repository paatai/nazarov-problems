Curated by Paata Ivanisvili

# Statements for a blind reconstruction: the exact condition on the averages in the two-weight problem (N019)

## Setting
*Measure* means positive, locally finite Borel measure on ℝⁿ, n ≥ 1. *Cubes* are half-open with sides parallel to the axes, |Q| is the Lebesgue measure of Q, and ⟨σ⟩_Q = σ(Q)/|Q|. In all suprema over cubes the cubes with μ(Q)ν(Q) = 0 are omitted.

*Calderón–Zygmund operator* T: bounded on L²(ℝⁿ,dx), with a kernel K(x,y), x ≠ y, such that Tf(x) = ∫K(x,y)f(y)dy for bounded f with compact support and a.e. x ∉ supp f, |K(x,y)| ≤ C_K|x−y|^{−n}, and |K(x,y)−K(x′,y)|+|K(y,x)−K(y,x′)| ≤ ω(|x−x′|/|x−y|)|x−y|^{−n} if |x−y| > 2|x−x′|, where ω is increasing and subadditive, ω(0) = 0, ∫_0^1ω(t)dt/t < ∞.
Fix a smooth χ: ℝ → [0,1], χ = 0 on (−∞,1], χ = 1 on [2,∞). T_{μ,δ}f(x) = ∫K(x,y)χ(|x−y|/δ)f(y)dμ(y) (the kernel is 0 for x = y). "T_μ is bounded from L^p(μ) to L^p(ν)" means: the operators T_{μ,δ} are bounded from L^p(μ) to L^p(ν) uniformly in δ > 0.

1 < p < ∞, p′ = p/(p−1), q = max{1, p−1}.

## Claims

**Statement 1 (bumping one measure).** Let ψ: (0,∞) → [1,∞) be nonincreasing on (0,1] and nondecreasing on [1,∞), with Σ_{k∈ℤ}1/ψ(2^k) < ∞.
(a) p = 2: if sup_Q⟨μ⟩_Q⟨ν⟩_Qψ(⟨μ⟩_Q) < ∞ or sup_Q⟨μ⟩_Q⟨ν⟩_Qψ(⟨ν⟩_Q) < ∞, then T_μ is bounded from L²(μ) to L²(ν) for every Calderón–Zygmund operator T.
(b) If p ≤ 2 and sup_Q⟨μ⟩_Q^{p−1}⟨ν⟩_Qψ(⟨μ⟩_Q) < ∞, or if p ≥ 2 and sup_Q⟨ν⟩_Q^{p′−1}⟨μ⟩_Qψ(⟨ν⟩_Q) < ∞, then T_μ is bounded from L^p(μ) to L^p(ν) for every Calderón–Zygmund operator T.

**Statement 2 (the exact condition).** Let θ: (0,∞) → [1,∞) be nondecreasing. The following are equivalent.
(i) ∫_1^∞dt/(tθ(t)^{1/q}) < ∞.
(ii) For all measures μ, ν on ℝⁿ with sup_Q⟨μ⟩_Q^{p−1}⟨ν⟩_Qθ(max{⟨μ⟩_Q,⟨ν⟩_Q}) < ∞ and for all Calderón–Zygmund operators T, the operator T_μ is bounded from L^p(μ) to L^p(ν).
(For p = 2, q = 1.)

**Statement 3 (the same in the form of the Orlicz bumps, p = 2).** Let θ be as in Statement 2 and Φ(t) = tθ(t). The following are equivalent.
(i) ∫_1^∞dt/Φ(t) < ∞.
(ii) For all measures μ, ν on ℝⁿ with sup_QΦ(⟨μ⟩_Q)Φ(⟨ν⟩_Q) < ∞ and for all Calderón–Zygmund operators T, the operator T_μ is bounded from L²(μ) to L²(ν).
