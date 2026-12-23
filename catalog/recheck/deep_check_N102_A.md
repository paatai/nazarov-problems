Curated by Paata Ivanisvili

# N102: complete reading of the preprint that answers Milman's question on subgaussian directions

22 December 2026, 07:31 PT. Paper: B. Letwin, D. Mikulincer, *Dimension-free Gaussian tail estimates for linear functionals on convex bodies*, arXiv:2605.10939v1 (11 May 2026, 18 pp.), unrefereed. On 22 December 2026 v1 was the only version; I found no withdrawal, erratum, critique or journal reference.

## Verdict: CORRECT, given the published theorems it quotes. The question is answered affirmatively, in a stronger form.

This was the first complete reading. Before it the project had only compared the statement (`catalog/openness/D_convex.md`, 6 December 2026). The second reading, made independently at the same time, is `deep_check_N102_B.md`; see the comparison at the end.

**Question (Bobkov–Nazarov, §1, after V. Milman).** Is there a universal C such that every isotropic convex body K of volume one has a direction θ with ‖⟨·,θ⟩‖_{ψ₂(K)} ≤ C?

**Theorem 1.1 of the paper.** Every centered convex body K ⊂ ℝⁿ of volume one has at least 9n/10 orthonormal directions θ with c√p ‖⟨X,θ⟩‖₂ ≤ ‖⟨X,θ⟩‖_p ≤ C√p ‖⟨X,θ⟩‖₂; the upper bound holds for all p ≥ 1, the lower one for 1 ≤ p ≤ n. For isotropic K one has ‖⟨X,θ⟩‖₂ = L_K, and L_K ≤ C by the slicing theorem, so ‖⟨X,θ⟩‖_{ψ₂} ≤ C′. This is the question.

## Steps

| Place | What I checked | Result |
|---|---|---|
| Lemma 2.1 | isotropic position by a symmetric map of determinant 1; the moment identities | correct |
| Lemma 2.2 | quoted comparison of moments of one-dimensional log-concave variables | standard |
| Lemma 2.3 | G₋_q = √2 (Γ(n/2)/Γ((n−q)/2))^{1/q} W₋_q ≈ √n W₋_q for 0 < q ≤ n/2 | correct |
| Proposition 2.4 | W₋_p(Z_p) ≈ W₋_{2p}(Z_p) ≈ √p L_K for p ≤ c₀n, from I₋_q ≈ √n L_K and I₋_q ≈ √(n/q) W₋_q(Z_q), and Z_{2p} ⊂ C·Z_p; monotonicity in q used in the right direction | correct |
| Lemma 3.1 | Paley–Zygmund for N_p(Y)^{−p} gives γ_n(A_p) ≥ e^{−C′p}; C′ does not depend on C₀ | correct |
| Lemma 3.2 | Gaussian correlation inequality; the sum of the powers of two up to c₀n is at most 2c₀n | correct |
| Lemma 3.3 | γ_F(A∩F) ≥ γ_n(A); volume radius of A∩F at least c_β√n; volume radius of B_p∩F at most C ε√n by the lower volume bound for Z_p, bounded isotropic constants and Blaschke–Santaló; \|D\|(C_β ε)^d < 1 for all d ≥ βn if ε is small | correct |
| Lemma 3.4 | dimension n − j > n/10 at each step; p = 1 gives \|y_i\| ≈ √n; division gives (3.5) | correct |
| Lemma 3.5 | from powers of two to all 1 ≤ q ≤ n | correct |
| Proposition 3.6 | concavity of f^{1/(n−1)} gives P(X_θ ≥ R/2) ≥ 4^{−n}, so R ≤ 8 (E\|X_θ\|ⁿ)^{1/n}; this covers p > n | correct |
| Proof of Theorem 1.1 | return from isotropic position by a_i = T v_i; orthogonality; the case c₀n < 1 (bounded dimension) is trivial with constants depending on c₀ | correct |

**An objection that I found.** An online machine review of 12 May 2026 asks whether passing from "most directions" to an orthonormal set spoils the constants. It is unfounded: the paper never uses a set of directions of large measure. Lemma 3.3 holds for *every* subspace of dimension at least βn, with constants that depend only on β, and the vectors are chosen one after the other in orthogonal complements of dimension more than n/10. So every step has the same constants.

**A test of Lemma 3.1 by hand.** For the normalized ℓ₁-ball, ‖⟨X,y⟩‖_p is of order √p |y| + p ‖y‖_∞, so A_p contains the set where |y| ≤ c√n and ‖y‖_∞ ≤ c√(n/p), c large. Its Gaussian measure is about exp(−n e^{−c²n/(2p)}) ≥ e^{−C′p} for all p ≤ n. This agrees with the lemma, also for p close to n.

Order of the constants: c₀ first (for β = 1/10), then C₀ and C′, then ε. There is no circular choice.

## Inputs that the paper quotes (I did not re-prove them)

- P. Bizeul's small-ball estimate for isotropic log-concave vectors (Ann. Probab., to appear); used for Proposition 2.4.
- I₋_q(K) ≈ √(n/q) W₋_q(Z_q(K)): Paouris, Trans. Amer. Math. Soc. 364 (2012); Giannopoulos–Paouris–Valettas 2011, (5.2). I checked the derivation for integers q < n (polar coordinates, volume of projections of Z_q, Blaschke–Santaló and its reverse); the proof uses it only for q = p and q = 2p with p a power of two.
- Royen's Gaussian correlation inequality (2014).
- \|Z_p(μ)\|^{1/d} ≥ c√(p/d)/L_μ for isotropic log-concave μ, 1 ≤ p ≤ d: Giannopoulos–Stavrakakis–Tsolomitis–Vritsiou, Trans. Amer. Math. Soc. 367 (2015), (3.15).
- Bounded isotropic constants of log-concave measures: Klartag–Lehec, Geom. Funct. Anal. 35 (2025); also Bizeul.

## Limits and relation to other work

- "Most directions" is false in measure (normalized ℓ₁-balls, already in the source); the paper gives at least 9n/10 orthonormal directions. A full orthonormal basis is its Conjecture 4.1.
- A. Giannopoulos, M. Pafis, N. Tziotziou, *Geometry of the subgaussian body of an isotropic convex body*, arXiv:2608.10241, is refereed: Commun. Contemp. Math., online 22 December 2026, DOI 10.1142/S0219199726501002. It credits Letwin and Mikulincer with the answer. It takes the two decisive statements (its Proposition 2.1 and Lemma 2.2) from the preprint without proof, so it is a second route from the same key estimate, not an independent proof.

## Comparison with the second report (added at 07:48 PT, after both verdicts were saved)

- Same verdict: Theorem 1.1 is correct and answers the question.
- The second reader found an error that I had passed over. The *remark* after Lemma 3.3 says that for F = ℝⁿ the isotropic constants cancel, so that the slicing theorem is not needed for a single direction. This is false as written: with F = ℝⁿ the displayed bound is c√p, but the proof needs c√p L_K, so L_K ≤ C is used there too. The remark is not used in the proof.
- The second report proves Proposition 2.4 and the volume bound for B_p ∩ F from published theorems only, without the small-ball theorem and without formula (5.2) of the quoted paper. So the theorem does not rest on a source that is not yet published.
- It also notes that (5.2) is stated in its source for integers k < n; as said above, the proof uses it only for powers of two.
