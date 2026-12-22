Curated by Paata Ivanisvili

# Blind reconstruction A — flat orthonormal bases (problem N187), level 1

FIRST VERSION (route and verdicts; full proofs are being written into this file).

## Verdict table

| Statement | Verdict | Constant obtained |
|---|---|---|
| Theorem 1 (flat orthonormal bases) | proved | C_1(B) = C (1+log B)^{1/2}, C absolute; this order in B is best possible |
| Theorem 2 (absorption) | proved | C_2 = 8 |
| Theorem 3 (diam Ξ ≤ KN) | proved | C_3(K) = C K^{1/2}; with a short extra argument C (1+log K)^{1/2} |
| Corollary 4 (two clusters) | proved | C_4(K) = C_3(K) |

No extra hypothesis is needed anywhere.

## Route in a few lines

1. One vector. In a k-dimensional space E take the Gaussian measure multiplied by smooth even log-concave cut-offs θ(⟨v,b_y⟩/T), b_y = P_E a_y, |b_y|² ≤ τ, T² = 2τ log(28B/τ). The factor θ vanishes to third order at |s| = 2. Under this measure: |⟨v,b_y⟩| ≤ 2T always; |v|² ≍ k up to probability e^{−ck}; the fourth moments of ⟨v,ℓ⟩ are at most Gaussian; and the Fisher information in every direction is at most 2, so by the Cramér–Rao inequality the variance of ⟨v,ℓ⟩ is at least |ℓ|²/2 in EVERY direction ℓ.
2. One block. Hence, when unit vectors are removed one after another, |P_E a_y|² decreases on average by the factor 1 − c/k at every step. The potential Σ_y (|P_{E_j}a_y|²/|P_{E_0}a_y|²)^{ck} shows that from dimension k to dimension k/2 one can choose the vectors such that |P_E a_y|² ≤ qτ for all y simultaneously, q < 1 absolute, as long as k ≥ C log(2Bk/τ).
3. All blocks. Summing over the dyadic blocks gives an orthonormal basis (u_j) with Σ_j sup_y |⟨u_j,a_y⟩|² ≤ C(1+log B). The last C log(BN) vectors are chosen arbitrarily; they are harmless because |P_E a_y|² ≤ (dim E/N)^ε there.
4. Absorption (Theorem 2, a direct sum of Haar matrices) converts the bound on the sum into the uniform bound.
5. Theorem 3: Taylor coefficients at a net of spacing ≍ 1/(KN), suitably normalized, form a Bessel system in H(Ξ) ⊂ L²(3I). The proof uses only an interpolation formula and harmonic measure in a half-disc.
