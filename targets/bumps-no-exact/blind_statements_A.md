Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N019, bumps for general measures)

Task of the reconstructor: prove the statements below from the definitions, or refute them. Do not open any other file of this folder, nor `catalog/recheck/sweep_2026_12_29_older/`, nor the files on N019 that were written after 28 December 2026. You may use standard facts of harmonic analysis with precise references (weak type inequality of the maximal function, finitely many dyadic lattices that approximate all cubes, sparse domination). You may also use `paper/bumps-for-measures/main.pdf` (version of 21–23 December) as a known paper, if you check what you use.

## Setting

*Measure* means positive, locally finite Borel measure on ℝⁿ, n ≥ 1. *Cubes* are half-open with sides parallel to the axes; ℓ(Q) is the side length, c_Q the centre, |Q| = ℓ(Q)ⁿ, and ⟨σ⟩_Q = σ(Q)/|Q|. σ_sing is the singular part of σ with respect to Lebesgue measure.

*Calderón–Zygmund operator* T: bounded on L²(ℝⁿ,dx), with a kernel K(x,y), x ≠ y, such that Tf(x) = ∫K(x,y)f(y)dy for bounded f with compact support and a.e. x ∉ supp f, |K(x,y)| ≤ C_K|x−y|^{−n}, and |K(x,y)−K(x′,y)|+|K(y,x)−K(y,x′)| ≤ ω(|x−x′|/|x−y|)|x−y|^{−n} if |x−y| > 2|x−x′|, where ω is increasing and subadditive, ω(0) = 0, ∫_0^1ω(t)dt/t < ∞.
Fix a smooth χ: ℝ → [0,1], χ = 0 on (−∞,1], χ = 1 on [2,∞). T_{μ,δ}f(x) = ∫K(x,y)χ(|x−y|/δ)f(y)dμ(y) (the kernel is 0 for x = y). "T_μ is bounded" means: the operators T_{μ,δ} are bounded from L²(μ) to L²(ν) uniformly in δ > 0.

**𝓑** is the set of all pairs (μ,ν) of measures without common atoms such that T_μ is bounded from L²(μ) to L²(ν) for every Calderón–Zygmund operator T.

A **bump** β assigns to every cube Q and every measure σ with σ(Q) > 0 a number β_Q(σ) with ⟨σ⟩_Q ≤ β_Q(σ) ≤ ∞. Nothing else is assumed; β_Q(σ) may even depend on σ outside of Q. For bumps β, γ put
[μ,ν]_{β,γ} = sup{β_Q(μ)γ_Q(ν): Q a cube with μ(Q)ν(Q) > 0}.
The pair (β,γ) is **necessary** if (μ,ν) ∈ 𝓑 implies [μ,ν]_{β,γ} < ∞, and **sufficient** if [μ,ν]_{β,γ} < ∞ implies (μ,ν) ∈ 𝓑. (If [μ,ν]_{β,γ} < ∞, then μ and ν have no common atom, because ⟨μ⟩_Q⟨ν⟩_Q → ∞ for cubes that shrink to a common atom.)

Mσ(x) = sup{⟨σ⟩_Q: Q ∋ x} is the maximal function.

## Claims

**Theorem 1.** *For every n ≥ 1 there are finite measures μ°, ν° on ℝⁿ without common atoms such that*
*(i) the Riesz transform with the kernel (x_n−y_n)|x−y|^{−n−1} (for n = 1 the Hilbert transform, kernel 1/(x−y)) does not define a bounded operator from L²(μ°) to L²(ν°);*
*(ii) [μ°,ν°]_{β,γ} < ∞ for every necessary pair (β,γ) of bumps.*
*Consequently no pair of bumps is both necessary and sufficient. More generally, there is no family 𝓕 of pairs of bumps such that, for all pairs of measures without common atoms, (μ,ν) ∈ 𝓑 if and only if [μ,ν]_{β,γ} < ∞ for all (β,γ) ∈ 𝓕. The same holds if 𝓑 is replaced by the set 𝓑_𝒯 of the pairs for which T_μ is bounded for all T ∈ 𝒯, where 𝒯 is any set of Calderón–Zygmund operators that contains the Riesz transform in (i).*

**Theorem 2.** *Let (μ,ν) ∈ 𝓑. Then for μ_sing-almost every x and for ν_sing-almost every x, ⟨μ⟩_Q⟨ν⟩_Q → 0 as ℓ(Q) → 0, Q ∋ x.*

**Theorem 3.** *(a) Let μ be a measure with μ_sing ≠ 0 and Mμ(x) < ∞ for at least one x (for example a finite measure), and let v = 1/Mμ. Then v is a locally bounded function, v > 0 almost everywhere, ⟨μ⟩_Q·sup_Qv ≤ 1 for all cubes Q, but (μ,v dx) ∉ 𝓑.*
*(b) Let (β,γ) be a sufficient pair of bumps such that, with some constant C_γ, γ_Q(u dx) ≤ C_γ sup_Qu for all cubes Q and all locally bounded Borel functions u ≥ 0 with ∫_Qu dx > 0. Then for every μ as in (a)*
*sup{β_Q(μ)/inf_QMμ: μ(Q) > 0} = ∞, in particular sup{β_Q(μ)/⟨μ⟩_Q: μ(Q) > 0} = ∞.*
*(c) Let (β,γ) be as in (b), and let β have the following three properties of the Orlicz norms: β_Q(tσ) = tβ_Q(σ) for t > 0; β_{λQ+b}(σ^{λ,b}) = λ^{−n}β_Q(σ) for λ > 0, b ∈ ℝⁿ, where σ^{λ,b} is the image of σ under x ↦ λx+b; there is C_0 with β_Q(σ) ≤ C_0β_{Q′}(σ) if Q ⊂ Q′, ℓ(Q′) ≤ 2ℓ(Q). Then β_Q(δ_a) = ∞ for every cube Q and every interior point a of Q.*
*(d) Let β be as in (c), and let β_Q(σ) depend only on the restriction of σ to Q. Let m be the natural probability measure on C×…×C ⊂ ℝⁿ, where C ⊂ [0,1] is the Cantor set of all numbers with base-4 digits 0 and 3. Then β_Q(m) = ∞ for every cube Q ⊃ [−1,2)ⁿ.*

*Remark on the hypothesis in (b).* ‖u‖_{L^Φ(Q)} ≤ sup_Qu/Φ^{−1}(1) for every Young function Φ, so all Orlicz bumps satisfy it. The bump ⟨σ⟩_QΛ_Q(σ) of the sheet satisfies it, too.

**Proposition 4.** *There is a pair (μ,ν) ∈ 𝓑 such that sup_Q⟨μ⟩_Q⟨ν⟩_Qθ(max{⟨μ⟩_Q,⟨ν⟩_Q}) = ∞ for every nondecreasing θ: (0,∞) → [1,∞) with ∫_1^∞dt/(tθ(t)) < ∞.*

(So the sufficient conditions of the sheet for functions of the larger average are not necessary, even if θ may be chosen after the pair is known.)
