Curated by Paata Ivanisvili

# Statements for the blind reconstruction (Riesz transforms and reflectionless measures)

For each claim: prove it completely on your own, or refute it, or repair it. Parts A–D are independent of each other. No proof is given here. Published papers may be used (quote theorem numbers); files of this repository about these claims may not be opened (see your instructions).

## Notation
d ≥ 2, 0 < s < d, K(x) = K_s(x) = x|x|^{−s−1} on ℝ^d∖{0}, R^sμ = K_s∗μ. A measure μ ≥ 0 on ℝ^d is *nice* if μ(B(x,r)) ≤ Λr^s for all balls, with some Λ. A nice μ is *reflectionless* (for the s-Riesz transform) if ∬(φ(x)−φ(y))·K(x−y)dμ(x)dμ(y)/2 + (the part at infinity, cancelled by the condition ∫φdμ = 0) vanishes in the sense of Jaye and Nazarov (*Reflectionless measures for Calderón–Zygmund operators I, II*): ⟨R(fμ),1⟩_μ = 0 for all Lipschitz f with compact support and ∫f dμ = 0. If ∫(1+|x|)^{−s}dμ < ∞ (μ is "diffuse at infinity") this means ∬(φ(x)−φ(y))·K(x−y)dμ(x)dμ(y) = 0 for all vector fields φ ∈ Lip_0(ℝ^d;ℝ^d) (Jaye–Nazarov II, Lemma 10.1); you may use this.

## Part A (s = 1; maximum principle)
**A1.** For every d ≥ 2 there is C = C(d) with sup_{ℝ^d}|R¹μ| ≤ C·sup_{supp μ}|R¹μ| for all μ = ρ dm_d with ρ ≥ 0 continuous and with compact support. (Known, Eiderman–Nazarov: the statement for d−1 ≤ s < d and for 0 < s < 1; and sup_{ℝ^d}|R^sμ| ≤ sup_{supp μ}|R^sμ|+C·sup_{x,r}r^{−s}μ(B(x,r)), which you may use without proof.)

## Part B (growth along a sequence of radii)
Let 1 < s < d−1 and let μ ≠ 0 be nice and reflectionless.
**B1.** If s ≤ 5 or s ≥ d−3 or d ≤ 19, then limsup_{R→∞}R^{−g}μ(B(0,R)) = ∞ for every g < s−1.
**B2.** If s ≥ 5, then limsup_{R→∞}R^{−g}μ(B(0,R)) = ∞ for every g < 4.
**B3.** If s ≥ 3 and s ≥ d−7, then limsup_{R→∞}R^{−g}μ(B(0,R)) = ∞ for every g < (s+1)/2.
**B4 (tool).** For η > 0 and b ≥ 0 let θ(b) = arg Γ(b+iη) (continuous in η, 0 for η = 0; for b = 0 take the limit b → 0+), σ = (d+1−s)/2, τ = (s−1)/2. If d ≤ 19 and 1 < s < d−1, then 0 < θ(l/2+σ)+θ(l/2+τ)−θ(l/2)−θ(l/2+σ+τ) < π for all integers l ≥ 0 and all η > 0. For d = 20, s = 11 this is false.

## Part C (reflectionless measures with a continuous field, d−1 < s < d)
Let d ≥ 2, d−1 < s < d, α = d+1−s ∈ (1,2). Let μ ≠ 0 be nice with ∫(1+|x|)^{−s−1}dμ < ∞. Its *renormalized field* is F(x) = ∫[K(x−y)−1_{|y|>1}K(−y)]dμ(y)+const (defined almost everywhere; the constant vector is chosen such that the next condition holds). Suppose that F is (almost everywhere equal to) a continuous function on ℝ^d and F = 0 on supp μ.
**C1.** If F is bounded, then μ is a constant multiple of Lebesgue measure m_d.
**C2.** Suppose (G): for one point x_0 ∉ supp μ (if there is one) sup_RE_{x_0}|F(X_{τ(R)})| < ∞, where X is the isotropic α-stable process and τ(R) its first exit time from B(0,R)∖supp μ. Then, up to a rigid motion, μ = c·m_d or μ = c·(x_d)_+^{(s−d+1)/2}dx. (You may use: on the line, a reflectionless measure for a kernel t|t|^{−s′−1} with 0 < s′ = s−d+1 < 1, without atoms, whose field is continuous, is c·m_1 or c·(±(t−p))_+^{s′/2}dt; and Lemma 8 of K. Bogdan, T. Kulczycki, M. Kwaśnicki, Probab. Theory Related Fields 140 (2008), 345–381.)
**C3.** If μ is homogeneous (μ(rE) = r^gμ(E) for all r > 0) and satisfies the hypotheses before C1, then μ = c·m_d or, after a rotation, μ = c·(x_d)_+^{(s−d+1)/2}dx, without the assumption (G).

## Part D (Cauchy transform, solutions with atoms; d = 2)
For a finite complex measure ν on ℂ let C_ε(ν)(z) = ∫_{|z−w|>ε}(z−w)^{−1}dν(w), C_*ν = sup_ε|C_ε(ν)|, C(ν) = lim_{ε→0}C_ε(ν), and 𝒞ν(z) = ∫(z−w)^{−1}dν(w) for almost every z.
**D1.** Let ν have the atoms m_j at z_j, let C(ν) exist and be 0 at |ν|-almost every point (atoms included), and C_*ν ∈ L¹(|ν|). Then (𝒞ν(z))² = Σ_jm_j²(z−z_j)^{−2} for almost every z.
**D2.** If moreover ν has compact support, then ν(ℂ)² = Σ_jm_j². If ν ≥ 0, has compact support, C(ν) = 0 ν-a.e. and C_*ν ∈ L¹(ν), then ν is 0 or a single atom.
