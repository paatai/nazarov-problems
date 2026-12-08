# Hostile audit B — reflectionless-growth (P104-Q3 / N055), constructor B

Role: hostile auditor (ROLES.md). Audited version: `constructor_B.md` as of 2026-12-08 15:57 (file
timestamp; 663 lines), with code in `code_B/` (constants.py, cut_lemma_check.py, farcut_constants.py).
Context used: NOTE.md, AUDIT.md, constructor_A.md (identity (7.1), splitting formula Lemma 3.1,
(K1)–(K4), (M1)–(M3)), audit_hostile.md (definitions checked against the JN sources there).
Scratch code: `code_hostileB/`. Not read: blind_reconstruction_B1.md / _B2.md.

Status: IN PROGRESS (saved incrementally).

---------------------------------------------------------------------------------------------

## 1. The 1 < s < 2 chain: Lemma 1.1, (1.2), Lemma 2.1, Prop. 3.1, Thm 4.1, §5, §6

### Lemma 1.1 (radial virial identity) — VALID
Re-derived. The only inputs are the definition of reflectionless (⟨R(F_kµ),1⟩_µ = 0 for the
mean-zero F_k = (y−m)_kψ ∈ Lip_0), the splitting formula (constructor_A Lemma 3.1, audited twice)
with θ(x) = min(1, max(0, R_Ω+1−|x−p|)), {θ = 1} = B̄(p,R_Ω) ⊃ B(p,R_Ω) ⊃ supp ψ (R₀ < R_Ω), and
the algebraic identity (a−b)·(aψ_x−bψ_y) = ½|a−b|²(ψ_x+ψ_y) + ½(|a|²−|b|²)(ψ_x−ψ_y) (expanded by
hand: both sides equal |a|²ψ_x + |b|²ψ_y − a·b(ψ_x+ψ_y)). Absolute convergence on Ω² from (M1)
(both integrands ≤ C_ψ|x−y|^{1−s} on a bounded set; diagonal is µ×µ-null since Λ-nice µ has no
atoms) and on Ω^c from ∫F dµ = 0, (M3) with T = R₀ (m ∈ B̄(p,R₀) by convexity) and (M2). Nothing
about the profile beyond ψ ∈ Lip_0, 0 ≤ ψ ≤ 1 is used, so arbitrary Lipschitz radial profiles
(in particular the averaged profiles built from a Borel set G) are admissible. Only Λ-niceness
is used; no finite energy, no (10.1).

### (1.2) pointwise bound — VALID
||x−m|²−|y−m|²| ≤ |x−y|(|x−m|+|y−m|) ≤ |x−y|(|x−y| + 2min(|x−m|,|y−m|)). Exact.

### Lemma 2.1 (cut lemma, 0 < s < 2) — VALID
Checked line by line.
* Measurability: (x,y,t) ↦ 1{r_x ≤ t < r_y}|x−y|^{−s} is Borel and ≥ 0 (value 0 off the event,
  and the event excludes x = y), so t ↦ Y_ν(t) ∈ [0,∞] is Borel by Tonelli (ν finite). The
  sets E_k are Borel (t ↦ ν(S_k(t)) is lower semicontinuous). Y_ν(t) = ∞ is allowed; such t are
  simply in the bad set.
* Step 1: if r_x ≤ t < r_y and δ_{k+1} ≤ |x−y| < δ_k then |r_x−t|, |r_y−t| ≤ r_y−r_x ≤ |x−y| < δ_k,
  so (x,y) ∈ S_k(t)²; weight ≤ 2^sδ_k^{−s}. Pairs with |x−y| ≥ L give ≤ m²L^{−s}. Correct.
* Step 2: ∫ν(S_k(t))dt = 2δ_k m (Tonelli). Correct.
* Step 3: Σc_k = 1; "Σa_k > Σb_k ⇒ ∃k a_k > b_k"; Chebyshev |E_k| ≤ 2δ_k m/θ_k; the algebra
  2δ_k m/θ_k = 2^{1+s/2}(A_s−1)^{−1/2}(1−2^{−β})^{−1/2}L2^{−kβ/2} and the choice of A_s giving
  total L/2 were recomputed and are exact.
* Remarks (a)–(c): A_{1.5} = 4.13·10⁴ and A_s ≍ (2−s)^{−3} confirmed; the radial-chain
  sharpness (b) and the failure for s > 2 (c) are correct; the s = 2 count "h separated pairs
  at distance hL/N for h ≤ min(j₀+1, N−1−j₀)" is correct and gives ≳ m²L^{−2}log N.
* Alternative proof (auditor; shows the lemma is a routine maximal-function estimate and improves
  the constant): with ν_r the push-forward of ν under z ↦ |z−p| and M the centred Hardy–Littlewood
  maximal function on ℝ, ν(S_k(t)) ≤ 2δ_k Mν_r(t), so by Step 1
  Y_ν(t) ≤ m²L^{−s} + 2^{s+2}(1−2^{s−2})^{−1}L^{2−s}(Mν_r(t))², and the weak-(1,1) bound
  |{Mν_r > λ}| ≤ 2m/λ gives the lemma with A'_s = 1 + 2^{s+6}/(1−2^{s−2}) ≍ (2−s)^{−1}, which is
  the true order (the uniform radial density gives a median ≍ (2−s)^{−1}m²L^{−s}; §5 below).

### Proposition 3.1 (virial inequality with a selected transition set) — VALID
* Profile: Ψ(r) = |G∩[r,∞)|/|G| is non-increasing, = 1 on [0,T₁], = 0 on [T₂,∞) (|G∩{T₂}| = 0),
  and Ψ(r)−Ψ(r') = |G∩[r,r')|/|G| ≤ min(1,(r'−r)/|G|): Lipschitz with constant 1/|G| ≤ 1/ρ. So
  ψ ∈ Lip_0, supp ψ ⊂ B̄(p,4ρ) ⊂ B(p,5ρ), R_Ω = λρ/2 ≥ 8ρ > R₀; Lemma 1.1 applies. G Borel with
  |G| ≥ ρ is all that is used.
* |m−p| ≤ ρ(1+4η) ≤ 2ρ: correct (∫ψ ≥ M, ∫|y−p|ψ ≤ ρM + 4ρm_A).
* (i) correct.
* (ii) Mixed pairs: ψ_y < 1 forces r_y > 2ρ (|G∩[2ρ,r_y)| > 0), hence |x−y| > ρ, |x−m| ≤ 3ρ,
  |c| ≤ ¼ρ^{1−s} + (3/2)ρ^{1−s}; total (7/2)ηρ^{1−s}M². Correct.
  A², first part: u^{1−s}min(1,u/g) ≤ g^{1−s} for 1 ≤ s ≤ 2 (both cases checked). Correct.
  A², second part: |ψ_x−ψ_y| = |G|^{−1}∫_G 1{min r ≤ t < max r}dt; on the event,
  min(|x−m|,|y−m|) ≤ t + |p−m| ≤ 6ρ; Tonelli and the disjoint decomposition of the event give
  ≤ 6ρ·avg_G Y_ν ≤ 6ρY*. Correct.
* (iii) ∫(y−m)ψdµ = 0 removes K(x−m); (M3) with T = T₂ = 4ρ needs |x−p| ≥ 8ρ ≤ λρ/2 (λ ≥ 16);
  ∫|y−m|²ψ ≤ ∫|y−p|²ψ ≤ (1+16η)ρ²M. Correct.

### Theorem 4.1 (LAL for 1 < s < 2) — VALID
* G := {t ∈ [2ρ,4ρ] : Y_ν(t) ≤ A_s m_A²(2ρ)^{−s}} is Borel and |G| ≥ ρ by Lemma 2.1 (if m_A = 0,
  Y_ν ≡ 0 and G = [2ρ,4ρ]). η₀ ≤ 2^{−s}/14 < 1/16, so Prop. 3.1 applies.
* (7/2)η₀ ≤ 2^{−2−s} and (¼+6·2^{−s}A_s)η₀² ≤ 2^{−2−s} by definition, so |cross| ≤ 2^{−1−s}ρ^{1−s}M²
  = ¼(2ρ)^{1−s}M²; main ≥ 2^{−s}ρ^{1−s}M²; RHS ≤ s2^{s+2}ρ²M·I_> (16η ≤ 1). This gives exactly
  c₁ = 1/(s2^{2s+3}); (M2) at radius λρ/2 gives C_* = 2(s+1)/c₁ = s(s+1)2^{2s+4}. Recomputed.
* η₀(1.5) = 1.0046·10^{−3} recomputed. Constants depend only on s; no use of d, Λ or s < d−1.

### Theorem 5.1 — VALID
λ(s) = s(s+2)2^{2s+5} = (4s+8)s2^{2s+3}; λ/C_* = 2(s+2)/(s+1) > 1; a₀ ≤ 1 < s. Heavy/light
dichotomy and the iteration (t_{i+1} ≥ (λ/2)t_i, masses multiply) are correct; passage to centre 0
correct.

### Lemma 6.1 (stall control) — VALID
Layer cake re-derived: under D(p,r) ≤ D₀ on [R,NR] (R = λρ/2, N = 2Λ/D₀ ≥ 2),
∫_{R<r≤NR} r^{−s−1}dµ ≤ D₀/(NR) + (s+1)D₀/R with D₀/(NR) = D₀²/(2ΛR) ≤ D₀/(2R), and the tail
∫_{r>NR} ≤ (s+1)Λ/(NR) = (s+1)D₀/(2R) by (M2) (uses only S ≤ Λ). Total (3s+4)D₀/(2R) =
(3s+4)D₀/(λρ). Against Thm 4.1(a): λ ≤ (3s+4)s2^{2s+3} < (4s+8)s2^{2s+3} = λ, contradiction. The
jump radius τ ∈ [R, NR] = [λρ/2, λρΛ/D₀]. Uses only Λ-niceness (no (10.1)).

### Theorem 6.2 and Corollary 6.3 — VALID
t_{i+1} ≤ λΛt_i/D(p,t_i) ≤ λΛρ₀^{a₀}M₀^{−1}t_i^{1+s−a₀} (from M_i ≥ M₀(t_i/ρ₀)^{a₀}); t_{i+1} ≥ 8t_i
gives t_i → ∞, so every R ≥ ρ₀ lies in some [t_i, t_{i+1}); the final algebra
M₀ρ₀^{−a₀}(RM₀/(λΛρ₀^{a₀}))^{a₁} = M₀(D₀/(λΛ))^{a₁}(R/ρ₀)^{a₁} was checked (exponent of ρ₀:
a₁(s−a₀) − a₀ = −a₁). For R ∈ [ρ₀,t₁) the bound is < M₀, consistent. Cor. 6.3: B̄(p,R/2) ⊂ B(0,R)
for R > 2|p|; (U) with p = 0, ρ₀ = 1, M₀ = D₀ ≥ 1, limit R' ↑ R. Correct.

(§§7–8, numerics, literature: to follow.)
