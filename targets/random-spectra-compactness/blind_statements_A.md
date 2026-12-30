Curated by Paata Ivanisvili

# N233: statements for a blind reconstruction (route A)

Setting and claims only. Nothing here is a hint about the proofs.

## Setting

- 𝕋 = ℝ/ℤ with normalized Lebesgue measure μ; e_r(x) = e^{2πirx}, f̂(r) = ∫_𝕋 f e_{−r}dμ for r ∈ ℤ; ‖·‖_q is the norm of L^q(𝕋,μ).
- For A ⊂ ℤ let L²_A = {f ∈ L²(𝕋) : f̂(r) = 0 for r ∉ A}.
- 0 < p < 1. For n ∈ ℕ, A_n is a uniformly random subset of {1,…,n} with ⌊n^p⌋ elements.
- For p ∈ (0,1) let q(p) = min{3, 1+1/p}; then 2 < q(p) < 2/p.

## Claims

**Claim 1 (main claim).** For every p ∈ (0,1) there are a function F : (0,1] → (0,∞) and numbers η_n → 0, depending only on p, such that for every n, with probability at least 1−η_n, the following holds: for every trigonometric polynomial P with spectrum in A_n and every measurable set E ⊂ 𝕋 with μ(E) > 0,

∫_E |P|² dμ ≥ F(μ(E)) ∫_𝕋 |P|² dμ.

(E may depend on A_n and on P. Consequently, for every η ∈ (0,1) there is a function F : (0,1] → (0,∞), depending only on p and η, such that this holds with probability at least 1−η for every n ∈ ℕ.)

**Claim 2.** Let p ∈ (0,1), q = q(p), C ≥ 1 and δ ∈ (0,1]. There are ε > 0 and M ∈ ℕ, depending only on p, C, δ, such that the probability of the following event tends to 0 as n → ∞: the set A = A_n satisfies ‖g‖_q ≤ C‖g‖_2 for all g ∈ L²_A, and there is a real measurable function φ on 𝕋 with |φ| ≤ 1 and |φ̂(r)| ≤ ε for all r ∈ ℤ such that the Hermitian matrix (φ̂(b−a))_{b,a∈A} has at least M eigenvalues ≥ δ, counted with multiplicity.

**Claim 3.** Let p ∈ (0,1), q = q(p), C ≥ 1 and m ∈ (0,1]. There are c > 0 and D < ∞, depending only on p, C, m, such that the probability of the following event tends to 0 as n → ∞: the set A = A_n satisfies ‖g‖_q ≤ C‖g‖_2 for all g ∈ L²_A, and there is a measurable set Z ⊂ 𝕋 with μ(Z) ≥ m such that no linear subspace L ⊂ L²_A of codimension at most D satisfies ∫_Z |g|² dμ ≥ c‖g‖_2² for all g ∈ L.

## Known results that may be quoted

- *Bourgain's theorem on random Λ(q) sets* in the following form: for p ∈ (0,1), q = q(p) and η ∈ (0,1) there is C = C(p,η) such that for every n, with probability at least 1−η, ‖g‖_q ≤ C‖g‖_2 for all g ∈ L²_{A_n}. (J. Bourgain, Acta Math. 162 (1989), 227–245, Theorem 1; M. Talagrand, Acta Math. 175 (1995), 273–300.) With C = C(p) and probability tending to 1 the statement is contained in arXiv:2609.12566, Corollary 1.2 (unrefereed). A reconstruction of Claim 1 in the fixed-confidence form (last sentence of Claim 1) needs only the first version.
- *Turán's lemma in Nazarov's form:* there is an absolute constant c_0 such that ‖P‖_∞ ≤ (c_0/μ(E))^{N−1} sup_E|P| for every trigonometric polynomial P on 𝕋 with at most N terms and every measurable E ⊂ 𝕋 with μ(E) > 0. (F. L. Nazarov, Local estimates for exponential polynomials…, 1993, Theorem 1.4.)

## Not claimed

An explicit function F; any statement for p = 1.
