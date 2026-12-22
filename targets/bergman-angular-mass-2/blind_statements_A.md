Curated by Paata Ivanisvili

# Blind statements A — target `bergman-angular-mass-2` (problem N062)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting and normalizations
- 𝔻 = {|z| < 1}; dA is Lebesgue area measure on 𝔻 (not normalized). "Holomorphic function" means a holomorphic function 𝔻 → ℂ. arg w ∈ (−π, π] for w ≠ 0.
- For 0 < ε < π let Σ_ε = {w ∈ ℂ∖{0} : |arg w| < ε}, the open sector of half-opening ε around the positive half-axis (opening 2ε; for ε > π/2 it is not convex).
- For p > 0 and β > −1 put m_{p,β}(f; E) = ∫_E |f|^p (1−|z|²)^β dA for measurable E ⊂ 𝔻, and A^p_β = {f holomorphic : m_{p,β}(f;𝔻) < ∞}. L¹_a = A¹_0 with norm ‖f‖₁ = ∫_𝔻|f|dA.

## Claims
**Theorem 1.** For every ε ∈ (0,π) there is δ = δ(ε) > 0 such that for every f ∈ L¹_a with f(0) = 0

  ∫_{f^{-1}(Σ_ε)} |f| dA ≥ δ ∫_𝔻 |f| dA.

(Multiplying f by a unimodular constant gives the same inequality, with the same δ, for every open sector with vertex 0 and opening 2ε.)

**Theorem 2 (weights and powers; sharp threshold).** Let p > 0, β > −1, 0 < ε < π.
(a) If p(2 − 2ε/π) < 2 + β, there is δ = δ(p,β,ε) > 0 with m_{p,β}(f; f^{-1}(Σ_ε)) ≥ δ m_{p,β}(f; 𝔻) for every f ∈ A^p_β with f(0) = 0.
(b) If p(2 − 2ε/π) ≥ 2 + β, no such δ exists. More precisely, there are functions f_r, 0 < r < 1, each univalent and holomorphic in a neighbourhood of the closed unit disc, f_r(0) = 0, with m_{p,β}(f_r; f_r^{-1}(Σ_ε)) / m_{p,β}(f_r; 𝔻) → 0 as r → 1.
(Theorem 1 is the case p = 1, β = 0, where the condition in (a) reads 2ε/π > 0.)

**Corollary 3 (arguments of extremal dilatations).** Let κ ∈ L^∞(𝔻), k = ‖κ‖_∞ > 0, and suppose that sup{ |∫_𝔻 κφ dA| : φ ∈ L¹_a, ‖φ‖₁ = 1 } = k. Then at least one of the following holds:
 (i) κ = k |φ|/φ almost everywhere, up to a unimodular constant factor, for some φ ∈ L¹_a, φ ≢ 0;
 (ii) for every nonempty open arc I of the unit circle the set {z : κ(z) ≠ 0, κ(z)/|κ(z)| ∈ I} has positive measure.
By the theorem of Hamilton, Krushkal and Reich–Strebel (a Beltrami coefficient κ on 𝔻 with ‖κ‖_∞ < 1 is extremal for its boundary values if and only if the supremum above equals ‖κ‖_∞) this says: the arguments of an extremal dilatation which is not of the form k|φ|/φ, φ ∈ L¹_a, are dense in the unit circle.

## What may be used
Textbook complex and real analysis. The Hamilton–Krushkal–Reich–Strebel theorem (R. S. Hamilton, Trans. Amer. Math. Soc. 138 (1969) 399–406; S. L. Krushkal, Dokl. Akad. Nauk SSSR 187 (1969) 267–269; E. Reich, K. Strebel, in: Contributions to Analysis, Academic Press 1974, 375–391) is needed only for the last sentence of Corollary 3. The univalent case of Theorem 1 (D. E. Marshall, W. Smith, Rev. Mat. Iberoam. 15 (1999) 93–116, Theorem 1.1) may be quoted; it does not imply Theorem 1.

## Not claimed
No explicit value of δ and no rate as ε → 0; nothing for domains other than the disc; nothing for functions with f(0) ≠ 0 (constants show that some normalization is necessary); no statement at the threshold beyond (b).

## Question on the sheet (for the match)
F. Nazarov, M. Sodin, *Coarse equidistribution of the argument of entire functions of finite order* (2004), Section 1: "It remains an open question whether (1.6) persists for arbitrary analytic functions f in 𝔻 vanishing at the origin", where (1.6) is the inequality ∬_{f^{-1}S}|f| dArea ≥ κ(α)∬_𝔻|f| dArea for sectors S of opening α, known for univalent f (Marshall–Smith). Say whether Theorem 1 answers it, and whether anything in print contains Theorems 1, 2 or Corollary 3.
