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

## Blind reconstruction A (bc-e35ea72a; level 1; final 2026-12-21 04:26 PT)
`blind_reconstruction_A.md` (md5 96b14082…, 502 lines) and `code_blind_A/` (one covariance check, evidence only). Reading record:
the brief, ROLES.md, the N095 sheet, the final paper `paper/nodal-concentration-bf/` and the verified
`targets/nodal-concentration-bf/constructor_B.md` with its `AUDIT.md`; no forbidden file opened (a read-only `git status` showed the
names of the auditor's new files, none opened).

**Verdicts:**
- **Y1 VALID** (Theorem 7.1). The verified Bargmann–Fock Theorem B is rerun with two replacements. Proposition E becomes Proposition
  5.1: Jensen on discs of radius h ≤ τ/4 inside the tube, finite Schur row sums because β > 2, Gershgorin after a q-dependent
  separation, and the smallest eigenvalue of Cov(F, ∇F) in place of unit variances. Proposition J becomes Proposition 6.1: Lemma T on
  sub-squares of side at most τ/8, Cauchy estimates on small polydiscs, and sub-grid zeros counted by Proposition 5.1. The finite-range
  piece F_r = (qχ_r)*W is used only for Hoeffding's inequality; the power-law remainder enters only through the paper's remainder
  bound and one Borell–TIS bound, whose variance proxy is finite because β > 2.
- **Y2 VALID** (Theorem 8.1): Theorem B′ with mesh h ≤ min(δ/2, τ/4).
- **Y3 VALID** (Corollary 9.1): Y1 and the paper's Theorem 1.1, whose hypotheses (W1)–(W3) hold on 𝒜.
- **Y4 VALID** (Theorem 10.7), by a real-variable route: a Gevrey norm of F on boxes (Morrey and Borell–TIS), an interpolation bound
  for many zeros on a segment, Taylor expansion on sub-squares of side about d^{1−𝔰}, and Lemma H extended to joint tails e^{−ck^a}.
  This gives the speeds R^{1/𝔰} and R^{2/𝔰}, including compactly supported Gevrey kernels (𝔰 > 1). Since 𝒜 lies in the Gevrey class
  𝔰 = 1 (Lemma 2.1), it is also a second proof of Y1 and Y2 that uses no complex analysis.
- **Y5 NEW AS FAR AS WE CAN TELL** (38 arXiv queries; citing works of Lakshmi Priya, arXiv:2012.10302, and McAuley,
  arXiv:2601.04002). The closest prior results: eigenfunction ensembles (Nazarov–Sodin 2009, Rozenshein, Lakshmi Priya), McAuley's
  super-polynomial two-sided bound, and the one-dimensional zero-count analogue of Basu–Dembo–Feldheim–Zeitouni (arXiv:1709.06760).

**Weakest points (blind's own list):** the verified Lemma T, Lemma C, stability lemma and measurability (B11) are used without being
re-derived; Proposition 6.1's bookkeeping and Lemma 10.6 are new and checked by nobody else yet; N^{≥δ} is handled by outer
probability, as in constructor B; the literature search is keyword-based.

**Comparison with constructor A (coordinator):** the routes for Y1–Y3 agree in outline (the Bargmann–Fock mechanism with Jensen and
Cauchy estimates at a fixed radius inside the tube, separated-set row sums in place of Gaussian decay, and independence used only for
the finite-range piece). For the Gevrey claims both use a random Gevrey bound for F with Taylor and interpolation estimates and a
summation lemma for stretched-exponential tails; the blind's details (sub-squares of side about d^{1−𝔰}, the truncated grid term) are its
own, and its Gevrey route at 𝔰 = 1 gives a second proof of Y1 and Y2 without complex analysis. Coordinator verdict after hostile
audit A (bc-f5e9a055, running).
