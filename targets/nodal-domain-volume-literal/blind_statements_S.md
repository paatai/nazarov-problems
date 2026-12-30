Curated by Paata Ivanisvili

# N093, printed question: statements for a blind reconstruction (constructor S, version 2)

Setting and claims only.

**Setting.** F: R^m -> R, m >= 2, is a continuous centred Gaussian function with translation-invariant law, E F(x)F(y) = k(x-y), k(x) = ∫ e^{2πi x·λ} dρ(λ), ρ a finite symmetric Borel measure on R^m (spectral measure). Z(F) = {F = 0}. G_0 is the connected component of R^m \ Z(F) that contains the origin.
(ρ1) ∫|λ|^4 dρ < ∞. (ρ2) ρ has no atoms. (ρ3) ρ is not supported on a linear hyperplane. (ρ4) There are a finite compactly supported Hermitian measure μ with spt μ ⊂ spt ρ and a bounded domain D ⊂ R^m such that ∫e^{2πi x·λ}dμ(λ) is negative for all x ∈ ∂D and positive at some point of D.

**Source.** F. Nazarov, M. Sodin, J. Math. Phys. Anal. Geom. 12 (2016), no. 3, 205-278 (arXiv:1507.02017), Theorem 1 (p. 207) and Section 1.1.3 (p. 208). Theorem 1: under (ρ1)-(ρ3) the number of components of Z(F) in large balls, divided by the volume, tends to a constant ν ≥ 0, and ν > 0 under (ρ4). Then: "It is worth noting that the limiting constant ν̄ equals the expectation E{vol(G_0)^{-1}}, where G_0 is the connected component of R^m \ Z(F) containing the origin [...]. Our theorem shows that P{vol(G_0) < +∞} > 0, but we still do not even know how to prove that this probability is 1, not mentioning any efficient tail estimate for its distribution."

**Theorem 1.** Let m ≥ 2, ε > 0, and let ω: [1,∞) -> (0,1) be any function with ω(t) -> 0 as t -> ∞. There is an F as above with (ρ1)-(ρ4) such that
 (A) P{vol(G_0) = ∞} ≥ 1-ε;
 (B) P{t < vol(G_0) < ∞} ≥ ω(t) for all sufficiently large t.
Moreover one can have spt ρ = R^m, real-analytic sample paths, and |k(x)| ≤ k(0)exp(-x_1²) for all x.

**Theorem 2** (m = 2). Let ω be as in Theorem 1. There is an F on R² with isotropic law, k ∈ C^∞, k ≥ 0, k(x) -> 0 as |x| -> ∞, and with an absolutely continuous spectral measure whose support is R², such that vol(G_0) < ∞ almost surely and P{vol(G_0) > t} ≥ ω(t) for all sufficiently large t.
(Allowed without proof: K. S. Alexander, Ann. Probab. 24 (1996), Theorem 3.4: for a stationary C¹ Gaussian field on R² with nonnegative covariance that tends to 0 at infinity almost surely all components of all level sets are bounded.)

**Theorem 3** (m ≥ 3). For the field with k(x) = exp(-|x|²/2) one has P{vol(G_0) = ∞} > 0.
(Allowed without proof: H. Duminil-Copin, A. Rivera, P.-F. Rodriguez, H. Vanneuville, Ann. Probab. 51 (2023), Theorem 1.1: for this field and m ≥ 3 there is ℓ > 0 such that almost surely {F ≥ ℓ} has an unbounded component.)

Questions for the reader: Are the statements correct as formulated? Give proofs or counterexamples. Do they answer the quoted sentence of the source as it is printed?
