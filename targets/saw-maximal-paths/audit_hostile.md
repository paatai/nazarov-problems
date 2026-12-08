# Hostile audit — saw-maximal-paths (P121-Q1, non-directed DKNPS)

Auditor role: hostile referee (ROLES.md). Version audited: `NOTE.md` (locked note, ledger C1–C7b) and `constructor_A.md`
as of 2026-12-06 18:52 (file timestamps). Scratch code: `code_hostile/` (independent of `code_A/`). Written incrementally.
Source compared against: DKNPS arXiv v1 TeX (`data/src/P121/exponentially-many-paths-finite5.tex`), Prop 3, Prop 4, Cor 5,
Lemma 6, Def 7, Lemma 8, Lemma 10 (`prop:intermediate`), Claim 1, Claim 2.

Conventions as in the note: min Θ = 0, max Θ = 1, SAW_n = SAWs with n steps from 0, W over n+1 sites.

---

## S1–S3 (C1): M_n ≥ μn; every maximal SAW has ≥ κ_0 n turns — **VALID**

Checked line by line.
- S1. Staircase π° (steps e_1, e_2 alternately): every interior site is a turn; for odd k, y* = π°_{k−1} + e_2 has
  ‖y*‖_1 = k, all coordinates ≥ 0, y* ≠ π°_k, so y* ∉ π° (one site of π° per ℓ¹-level). Distinct odd k give distinct levels,
  hence distinct y*; odd indices have gaps ≥ 2. So every T ⊂ S° gives a SAW in SAW_n. |S°| = ⌊n/2⌋ ≥ (n−2)/2. The n+1
  summands of Y are functions of the pairwise disjoint site sets {y, y*} (y ∈ S°) and {z} (z ∈ π°∖S°), so they are
  independent with values in [0,1]. EY = (n+1)Eω_0 + |S°|Δ ≥ nEω_0 + (n−2)Δ/2 (uses Eω_0 ≥ 0). EY − μn ≥ (3n/8 − 1)Δ ≥ nΔ/4
  iff n ≥ 8. Hoeffding with N = n+1: exp(−2(nΔ/4)²/(n+1)) = exp(−n²Δ²/(8(n+1))) ≤ exp(−nΔ²/16). Δ = E(ω'_0 − ω_0)^+ > 0 by
  non-degeneracy. Correct.
- S2. For n ≥ 2/(μ − Eω_0): μn − (n+1)Eω_0 ≥ n(μ − Eω_0) − 1 ≥ n(μ − Eω_0)/2 (uses Eω_0 ≤ 1). Hoeffding gives
  exp(−(μ−Eω_0)²n²/(2(n+1))) ≤ e^{−c'n}, c' = (μ−Eω_0)²/4. Count of SAWs with exactly j turns ≤ 2d·C(n−1, j)·(2d−2)^j
  (first step; turn positions in {1,…,n−1}; at a turn the new direction is one of the 2d−2 directions orthogonal to the
  current one — reversal is impossible in a SAW). Since 2d−2 ≥ 1 and C(n−1,j) ≤ C(n,j),
  Σ_{j<κn} 2d(2d−2)^j C(n−1,j) ≤ 2d(2d−2)^{κn} e^{nH(κ)} for κ ≤ ½. The choice κ ≤ min(½, c'/4),
  κ ln(2d−2) + H(κ) ≤ c'/2 is possible (left side → 0) and gives 2d e^{−c'n/2} ≤ e^{−κn} for large n. Correct.
  (If μ > 1 the event is empty for large n; harmless.)
- S3. κ_0 = ½ min(Δ²/16, κ) < κ, the inclusion is correct, and e^{−Δ²n/16} + e^{−κn} ≤ 2e^{−2κ_0 n} ≤ e^{−κ_0 n} once
  e^{κ_0 n} ≥ 2. Correct.

Comparison with DKNPS: S1 is the point-to-anywhere version of Prop 3 (DKNPS deduce it from Prop 3 via x_n ∈ C_{1/3});
the explicit constants are new but routine. S2 is Prop 4 with the SAW count (2d−2 replaces d−1). No issue.

## S4 (C2): conflict graph, |B'| ≥ |B|/(2d+1), simultaneous switches — **VALID**

- Degree. Neighbours of y = π_k through |k−k'| = 1: at most 2. Through y'* = y* = w: π_{k'±1} are π-neighbours of w, and
  π_{k'} = y' is *not* a neighbour of w (‖y' − y'*‖_1 = 2), so k'−1, k'+1 are consecutive in the increasing list
  m_1 < … < m_r (r ≤ 2d) of indices of π-neighbours of w. Hence at most r − 1 ≤ 2d − 1 such k', one of them k itself.
  Degree ≤ 2 + (2d − 2) = 2d (double counting only helps). Greedy colouring: ≤ 2d+1 classes.
  The case y*_k = y*_{k+2} (π winding around w) does occur and is correctly excluded by the "same y*" edge.
- Simultaneous switches. For T ⊂ B' independent: switched indices have gaps ≥ 2, so each y* is adjacent to its unswitched
  path-neighbours π_{k±1}; the y* are off π (free) and pairwise distinct; π_0 is never a turn. So π^T ∈ SAW_n, and distinct
  T give distinct paths. With all y ∈ B' bifurcations of a maximal π, W_{π^T} = W_π. |B'| is an integer ≥ k/(2d+1), so
  |B'| ≥ ⌈k/(2d+1)⌉. Correct.
- Cosmetic: "equivalently" in the statement should read "consequently" (the converse is not claimed). No effect.
- Brute-force check of the degree bound and of the switch property on random SAWs: see §Numerics below.

## S5–S7 (C3): multi-valued map principle, Definition S6, counting lemma — **VALID** (one cosmetic fix)

- S5 is DKNPS Lemma 6 verbatim; the proof (double counting over a finite probability space) is correct as long as
  𝒮(ω) ≠ ∅ on ℰ (otherwise the bound is vacuous).
- Definition S6 and the use of (L1)/(L2) in S7: checked.
  1. Fix ω' and a preimage (ω⁰, π⁰, S⁰). By (L2), the map (Ψ, σ̃) ↦ Ψ(σ̃) from 𝔐(ω⁰,π⁰,S⁰) × Π_max(ω⁰) onto Π_max(ω') gives
     |Π_max(ω')| ≤ K^{|S⁰|}|Π_max(ω⁰)| ≤ K^{δn}2^{δn} (ω⁰ ∈ ℰ). Correct (K ≥ 1 implicitly).
  2. By (L1), π ∈ Π_max(ω') for every (π, S) ∈ 𝒯(ω').
  3. For fixed π and one preimage (ω¹, π, S¹): bif(π, ω') ⊂ S¹ ∪ bif(π, ω¹), |S¹| ≤ δn, and |bif(π, ω¹)| ≤ (2d+1)δn by S4
     because π ∈ Π_max(ω¹) and |Π_max(ω¹)| ≤ 2^{δn}. Every admissible S is ⊂ bif(π, ω') by (L1). So ≤ 2^{(2d+2)δn} sets S.
  4. Product: K^{δn}·2^{δn}·2^{(2d+2)δn} = 2^{(2d+3+log₂K)δn}. Correct.
- Observation (not an error): because 𝔐 may depend on (ω, π, S), condition (L2) is equivalent to the cardinality bound
  |Π_max(ω')| ≤ K^{|S|}|Π_max(ω)| (given such a bound, split Π_max(ω') into ≤ K^{|S|} blocks of size ≤ |Π_max(ω)| and let each
  Ψ map Π_max(ω) onto one block). This is all S7 uses. It does not weaken anything, but it shows that the "maps"
  formalism adds no structure; (ML-B) is really "π stays maximal + |Π_max(ω')| ≤ K^{|S|}|Π_max(ω)|".
- Cosmetic fix F1. Replace "only the weights in Λ_n := {z : ‖z‖_1 ≤ n+2} matter" by "only the weights in
  Λ_n := {z : ‖z‖_1 ≤ n} matter for Π_max and for bifurcations; we work on Θ^{Λ} for a finite Λ ⊇ Λ_n that also contains
  every site modified by the maps T used below (e.g. Λ = {‖z‖_1 ≤ n + dR + 2} in S15)". (With the box surgery of S15 the
  modified sites can lie outside {‖z‖_1 ≤ n+2}; the principle is unaffected.)

## S8 (C4): (Sat) ⇒ near-saturated case — **VALID**

- (i) Σ_{z∈π}(1 − ω_z) = n + 1 − M_n < δn + 1 on ℰ, each z ∈ S_π contributes ≥ c_Θ, so |S_π| < s_n. Correct.
- (ii) The global comparison: W'_σ = W_σ + Σ_{z∈S∩σ}(1−ω_z) ≤ M_n + Σ_{z∈S}(1−ω_z) = Σ_{z∈π}1 = n+1 = W'_π, with equality iff
  W_σ = M_n and S ⊂ σ (every term 1 − ω_z, z ∈ S, is > 0). So Π_max(ω') = {σ ∈ Π_max(ω) : S ⊂ σ} ≠ ∅, M_n(ω') = n+1,
  |Π_max(ω')| ≤ 2^{δn}: ω' ∈ ℰ' ⊂ 𝒜_n ∩ {|Π_max| ≤ 2^{δ₁n}} since δ ≤ δ₁. Correct; no geometry used, so the directed →
  SAW transfer is genuinely trivial here.
- (iii) All preimages of (ω', (π,S)) agree with ω' off S and ω' ≡ 1 on S, so
  P(preimages) ≤ P(ω' off S) = P(ω')p_1^{−|S|} ≤ P(ω')p_1^{−s_n}. Correct.
- (iv) π ∈ Π_max(ω') (≤ 2^{δn} choices), then S ⊂ π with |S| ≤ s_n: ≤ e^{(n+1)H(s_n/(n+1))} once s_n/(n+1) ≤ ½.
  s_n/(n+1) ≤ 2δ/c_Θ for n ≥ (1−2δ)/δ. Correct.
- Final choice of δ: exponent n[δ ln2 + (1+1/n)H(2δ/c_Θ) + ((δ + 1/n)/c_Θ) ln(1/p_1) − δ₁] ≤ −δ₁n/2 for large n if
  δ ln 2 + H(2δ/c_Θ) + (δ/c_Θ) ln(1/p_1) ≤ δ₁/4 (needs also 2δ/c_Θ ≤ ½, automatic for small δ). δ₂ = min(δ, δ₁/2) and the
  monotonicity of the event in δ finish the proof. Correct.
- This is the second half of DKNPS Lemma 10 (`prop:intermediate`); the cone part is not needed point-to-anywhere. Agreed.

