Curated by Paata Ivanisvili

# Second check of the optional addition

22 December 2026, 04:26–04:35 PT, by the writer of the paper, who also made the merge. Object: `code_audit1/optional.diff` (md5 450d9695dff5d518879e5b3bb0343fd6), one addition proposed by paper audit 1. Paper audit 2 proposes no optional additions.

| Addition | Place in the final text | Verdict |
|---|---|---|
| Var N⋆(R,ℓ) = 4𝓘(Ω)c⋆(ℓ)²R³ + O(R^{5/2}(log R)²) instead of O(R^{11/4} log R) | Remark 5.5; one half-sentence after Theorem 1.4 | **VALID**, used |

## Proof, step by step

Let S = ∫_{RΩ}(g² − 1)dx, c = c⋆(ℓ), Y = Σ_{L≤L_R}(Ñ_L − EÑ_L), R ≥ 2, where L_R is the largest power of 2 with L_R ≤ R.

1. *Order one.* By Lemma 5.2, ‖𝒲₁Y‖ ≤ Σ_L CR^{3/4}L^{-1} ≤ CR^{3/4}.
2. *Order two.* By Lemma 5.2, ‖𝒲₂Y − ½Σ_{L≤L_R}s_L S‖ ≤ Σ_{L≤R}CR^{3/4}L^{1/4} ≤ CR. By Lemma 5.1(b), Σ_{L>R}|s_L| ≤ CR^{-1/2}, and ‖S‖ ≤ CR^{3/2} by (5.6). As c = ½Σ_L s_L, we get ‖𝒲₂Y − cS‖ ≤ CR.
3. *Orders ≥ 3.* By Proposition 4.1, ‖𝒲_{≥3}Y‖ ≤ CΣ_{L≤R}R min{R^{1/4}, (R/L)^{1/2}} ≤ CR^{5/4} log R.
4. *Boundary and large curves.* By (5.4), and the same for the means, ‖N⋆ − EN⋆ − Y‖ ≤ CR log R.
5. *Sum.* The three parts of Y are orthogonal. So ‖Y‖² = ‖𝒲₂Y‖² + O(R^{3/2}) + O(R^{5/2}(log R)²), and ‖𝒲₂Y‖² = c²‖S‖² + O(R·R^{3/2}) + O(R²).
6. By 4 and ‖Y‖ ≤ CR^{3/2}, |‖N⋆ − EN⋆‖² − ‖Y‖²| ≤ C(R^{3/2}·R log R + R²(log R)²) ≤ CR^{5/2} log R.
7. By (5.6), ‖S‖² = 4𝓘(Ω)R³ + O(R² log R). Together: Var N⋆(R,ℓ) = 4𝓘(Ω)c²R³ + O(R^{5/2}(log R)²).

The draft used only ‖N⋆ − EN⋆ − cS‖ ≤ CR^{5/4} log R and lost a factor in the mixed term cS × (orders ≥ 3), which is zero.

*Consistency.* 4𝓘c⋆² = 𝓘ℓ²ν⋆′², as in Theorem 1.4(c). At the levels with c⋆ = 0 the statement is the bound CR^{5/2}(log R)² of Proposition 5.3. For ℓ = 0 and level sets Theorem 1.1(b) is better by the logarithms.

*Numerical test (evidence only).* For the area of {g ≥ 1} in the disc of radius R, where all orders can be computed from ∬J₀(|x−y|)^q, the part of order one is at most 0.3 R^{3/2}, the parts of order ≥ 3 together are at most 0.3 R², and the part of order two minus its main term is below 10⁻³R^{5/2} for 20 ≤ R ≤ 320.

## Changes at the merge that no auditor asked for

- Section 1.6, lower bounds: "in the disc of radius R" is now "in discs and squares of size R", because the companion paper `paper/nodal-count-variance-lower` proves the bound cR also in squares (Remark 6.1 there). I read the final text of its Theorems 1–3, Corollary 5 and Section 1.3; its two citations of the present paper (Theorem 1.1 with the exponent 5/2 in RΩ, Theorem 1.3) agree with the text here.
- Section 1.6: the sentence on the paper of Nourdin, Peccati and Rossi stands before the reference to general functionals, so that "which is not of this kind" keeps its meaning.
