Curated by Paata Ivanisvili

# Statements for a blind reconstruction, third text (setting and claims only; no hints)

**Setting.** d ≥ 3, K(v) = v|v|^{−d} on ℝ^d∖{0}. A measure is a nonnegative Borel measure on ℝ^d that is finite on bounded sets. It has (d−1)-growth if there is Λ < ∞ with μ(B(x,r)) ≤ Λr^{d−1} for all x ∈ ℝ^d, r > 0. No lower bound for μ(B(x,r)) is assumed. For such μ and a Lipschitz function f with compact support and ∫f dμ = 0 choose a Lipschitz function g with compact support, g = 1 near supp f, and put
 ⟨R(fμ),1⟩_μ = ½∬K(x−y)[f(y)g(x)−f(x)g(y)]dμ(x)dμ(y)+∫(1−g(x))∫K(x−y)f(y)dμ(y)dμ(x)
(absolutely convergent, independent of g). μ is reflectionless for the (d−1)-dimensional Riesz transform if this vector is 0 for all such f (Jaye–Nazarov, J. Eur. Math. Soc. 21 (2019), §2.3).

**Theorem X.** Let d ≥ 3 and let μ be a measure with (d−1)-growth that is reflectionless for the (d−1)-dimensional Riesz transform. Then μ = c𝓗^{d−1}|_L with a hyperplane L and a constant c ≥ 0.

**Theorem X′ (equivalent form).** Let d ≥ 3, and let u be a real Lipschitz function on ℝ^d such that Δu is a nonnegative measure and div(∇u⊗∇u−½|∇u|²I) = 0 in the sense of distributions. Then u is affine, or u(x) = m|x·e−b|+c with m > 0, |e| = 1, b, c ∈ ℝ.

*May be used:* the text constructor_Z2.md, only its Lemmas 1–3 and 5 (for the exponent s = d−1) and its Proposition 6 (if the renormalized field of a reflectionless measure with (d−1)-growth attains the supremum of its modulus at a point off the support, then the measure is flat); paper/flat-reflectionless-measures, where Theorem X is proved under the additional assumption μ(B(x,r)) ≥ cr^{d−1} for x ∈ supp μ, r > 0; the general results of Jaye–Nazarov.
