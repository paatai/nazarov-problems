Curated by Paata Ivanisvili

# Statements for the blind reconstruction: lacunary series and the power of the logarithm

Notation: T = R/Z with Lebesgue measure, e_m(θ) = e^{2πimθ}. A set Λ₀ ⊂ Z has *Hadamard gaps with ratio q > 1* if n_{k+1} ≥ q n_k whenever n_k < n_{k+1} are consecutive positive elements of Λ₀ or of −Λ₀.

**Background.** F. Nazarov proved in an unpublished preprint of 1995 that for f ∈ L²(T) with spectrum in a set with Hadamard gaps, ∫_T|f|² ≤ exp(C(q) log^{10}(2/|E|)) ∫_E|f|² for every measurable E ⊂ T with |E| > 0, and remarked: "The power 10 isn't, of course, the best possible one, but it cannot be replaced by any number less than 2 even for arcs E."

**Theorem 1 (claim).** For every q > 1 there is a constant C(q) such that, if Λ₀ has Hadamard gaps with ratio q and f ∈ L²(T) has its spectrum in Λ₀, then
∫_T |f|² dθ ≤ exp( C(q) log²(2/|E|) ) ∫_E |f|² dθ for every measurable E ⊂ T with |E| > 0.

**Corollary 2 (claim).** If ‖f‖_{L²(T)} = 1, then ∫_T |log|f||^p dθ ≤ (C(q)p)^{2p} for all p ≥ 1.

**Remark 3 (claim).** For Λ₀ = {2^k : k ≥ 1} the power 2 in Theorem 1 cannot be replaced by a smaller number, even for arcs E.

**Proposition 4 (claim; optional, it is one possible tool).** Under the hypotheses of Theorem 1 there is a constant D(q) such that for every measurable E ⊂ T with |E| > 0 there is a linear subspace V of the space X = {f ∈ L²(T) : spec f ⊂ Λ₀} with dim V ≤ D(q) log(2/|E|) and ∫_E|g|² dθ ≥ ½|E| ‖g‖² for all g ∈ X orthogonal to V.

**What the reader may use.** Published theorems with precise references, in particular the Turán type inequality of Nazarov (1993): for p(t) = Σ_{k=1}^n c_k e^{iλ_k t}, λ_k real, an interval I and a measurable set E ⊂ I of positive measure, sup_I|p| ≤ (C|I|/|E|)^{n−1} sup_E|p|. The reader should not use the folder `paper/rademacher-fourier-exponent-two` or `targets/rademacher-exponent-2`. If you know the corresponding theorem for Rademacher Fourier series (power 2) from earlier work, say so.
