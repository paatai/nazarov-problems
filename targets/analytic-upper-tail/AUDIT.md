# AUDIT — analytic-upper-tail (N095(a), the upper tail for white-noise fields beyond Bargmann–Fock)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 03:55 PT)
`constructor_A.md` (md5 3da34340…, 760 lines, final 03:55 PT) and `code_A/`, by bc-0b578ce3 (seventh pass, rank 5).
STATUS: all claims [proved]; nothing for items (a)–(c) is conditional.

**Class 𝒜:** q real, q ≢ 0, holomorphic on a tube T_τ = {x + iy : |y| < τ} with |q(x + iy)| ≤ A(1 + |x|)^{−β}, β > 2. Only the
bound for q itself is assumed (Lemma 0 gives the derivative bounds on T_{τ/2}), so 𝒜 lies inside the sheet's (W1)–(W3).
Examples: Bargmann–Fock, e^{−xᵀMx}, sech x₁ sech x₂, and (1 + |x|²)^{−γ} with γ > 1, whose covariance decays only like |x|^{−2γ}.

**Claims** (F = q*W, S bounded open convex with 0 ∈ S, ν the Nazarov–Sodin constant):
- Theorem AU (q ∈ 𝒜): P{N_S(R;F) > (ν+ε)vol(RS)} ≤ C exp(−c√vol(RS)), speed R.
- Theorem AL (q ∈ 𝒜): P{N^{≥δ}_S(R;F) > (ν+ε)vol(RS)} ≤ 7 exp(−c vol(RS)), speed R² for components of diameter ≥ δ;
  Corollary AL′: only components of diameter < δ can obstruct speed R² for the full upper tail.
- Corollary AC (q ∈ 𝒜): two-sided concentration at speed R (with the verified lower tail, sheet item (1)).
- Theorems GU, GL (Gevrey kernels |∂^α q(x)| ≤ A B^{|α|}(|α|!)^𝔰(1 + |x|)^{−β}, 𝔰 ≥ 1, β > 2; for 𝔰 > 1 this includes compactly
  supported kernels, i.e. finite-range fields): the upper tail at speed R^{1/𝔰}, large components at speed R^{2/𝔰};
  Corollaries GC, GL′.
- Not claimed: the upper tail at speed R² for any q ∈ 𝒜 (open for Bargmann–Fock too; Remark 9.2 transfers the conditional
  route of sheet items (4) and (7) as a sketch).

**Route:** the mechanism of the verified Bargmann–Fock Theorems B and B′ (`targets/nodal-concentration-bf/constructor_B.md`),
with a dictionary of 26 replacements: complexification only on T_{τ/2}; Jensen and Cauchy at a fixed small radius, with
subdivided segments and big boxes tiled by small boxes plus grid edges; Gaussian decay replaced by sums of (1 + |·|)^{−β} over
separated or bounded-density sets; rotation invariance dropped. No analytic cut-off: independence is used only for the
finite-range piece F_r = (qχ_r)*W, analyticity only for F itself. For Gevrey kernels: a random Gevrey constant, Taylor and
interpolation remainders, and a summation lemma for tails e^{−ck^γ}.

**Novelty:** new as far as the constructor can tell; McAuley (arXiv:2601.04002, Corollary 2.5) gives two-sided superpolynomial
bounds only for fields whose covariance decays faster than every power, and polynomial bounds for power-law kernels.

**Numerics (evidence only):** Lemma P, the convolution bound, Lemma 0 on the examples and the power-law covariance of (E3).

**Checks launched (2026-12-21 about 03:57 PT):**
- hostile audit A (bc-f5e9a055), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-e35ea72a), level 1, from `blind_statements_A.md` (claims Y1–Y5), writing
  `blind_reconstruction_A.md` and `code_blind_A/`.
