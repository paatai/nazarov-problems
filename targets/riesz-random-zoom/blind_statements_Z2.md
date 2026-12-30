Curated by Paata Ivanisvili

# Statements for a blind reconstruction, second text (setting and claims only; no hints)

**Setting.** d ≥ 3. For real 1 < s < d let K_s(v) = v|v|^{−s−1} on ℝ^d∖{0}. A measure is a nonnegative Borel measure on ℝ^d that is finite on bounded sets. It is nice (for the exponent s) if there is Λ < ∞ with μ(B(x,r)) ≤ Λr^s for all x ∈ ℝ^d, r > 0. For a nice μ and a Lipschitz function f with compact support and ∫f dμ = 0 choose a Lipschitz function g with compact support, g = 1 near supp f, and put
 ⟨R(fμ),1⟩_μ = ½∬K_s(x−y)[f(y)g(x)−f(x)g(y)]dμ(x)dμ(y)+∫(1−g(x))∫K_s(x−y)f(y)dμ(y)dμ(x)
(absolutely convergent, independent of g). μ is reflectionless for the s-Riesz transform if this vector is 0 for all such f (Jaye–Nazarov, J. Eur. Math. Soc. 21 (2019), §2.3).

**Theorem Y.** Let d ≥ 3. There is η > 0, depending only on d, such that for every real s with d−1−η < s < d−1 the only nice reflectionless measure for the s-Riesz transform in ℝ^d is μ = 0.

**Corollary Y′.** For the same s there is a constant C (depending on s and d) with sup_{ℝ^d}|K_s∗μ| ≤ C sup_{supp μ}|K_s∗μ| for all μ = ρdx, ρ ≥ 0 continuous with compact support.

**Proposition 6 (integer exponent s = d−1).** Let μ ≠ 0 be nice and reflectionless for s = d−1. Then there is a bounded function F on ℝ^d, smooth off supp μ, with curl F = 0 and div F = |S^{d−1}|μ, which is a pointwise limit off supp μ of ∫_{|y|<N}K_s(x−y)dμ(y)−c_N (smooth cut-offs, c_N constant vectors) and which is 0 on μ in the regularized sense. *Claim:* if |F| attains its supremum over ℝ^d at a point of ℝ^d∖supp μ, then μ = c𝓗^{d−1} on a hyperplane, c > 0. (No lower bound for μ(B(x,r)) is assumed.)

*May be used:* the definitions and general results of Jaye–Nazarov (weak limits of reflectionless measures are reflectionless; the reduction of the maximum principle to the non-existence of reflectionless measures) and Eiderman–Nazarov (arXiv:1701.04500). No other text of this project is needed.
