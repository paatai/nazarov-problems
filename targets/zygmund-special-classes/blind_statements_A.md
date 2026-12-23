Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): Zygmund-type inequalities for unions of arcs and for spectra in an interval (N133)

Only definitions, hypotheses and claims. Please prove or refute from this file alone.

## Definitions

- 𝕋 = ℝ/ℤ, |E| is the normalized Lebesgue measure of E ⊂ 𝕋.
- For Λ ⊂ ℤ let R(Λ) = sup_{r ≠ 0} card{(λ,λ′) ∈ Λ × Λ : λ − λ′ = r}. We assume 1 ≤ R(Λ) < ∞.
- L²_Λ is the space of all f ∈ L²(𝕋) whose Fourier coefficients vanish outside Λ.
- For measurable E ⊂ 𝕋 with |E| > 0 let C(E,Λ) be the best constant in ∫_𝕋 |f|² ≤ C(E,Λ) ∫_E |f|² for all f ∈ L²_Λ.

## Known facts that may be used

- (Zygmund, Nazarov) C(E,Λ) < ∞.
- (The Turán–Nazarov lemma) For p(t) = Σ_{k=1}^{n} c_k e^{iλ_k t} with real λ_k, an interval I and a measurable subset F ⊂ I of positive measure, sup_I |p| ≤ (A|I|/|F|)^{n−1} sup_F |p|, with an absolute constant A.

## Claims

There is an absolute constant C with the following properties.

**(a)** If E is a union of at most K arcs, K ≥ 1, |E| > 0, then

  log C(E,Λ) ≤ C · (R(Λ)/|E|) · log(2K).

**(b)** If Λ is contained in an interval of length N ≥ 1, then for every measurable E with |E| > 0

  log C(E,Λ) ≤ C · (R(Λ)/|E|) · log(2N).

**(c)** For K = 1 the order in (a) is right for R(Λ) = 1: there is c > 0 such that for all small ν there are an arc E with |E| = ν and a set Λ with R(Λ) = 1 and log C(E,Λ) ≥ c/ν.

Please say also whether the factor log(2K) in (a) is needed (a proof without it, or an example), if you find something; this is not part of the claims.
