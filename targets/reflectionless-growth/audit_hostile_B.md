# Hostile audit B — reflectionless-growth (P104-Q3 / N055), constructor B

Role: hostile auditor (ROLES.md). Audited version: `constructor_B.md` as of 2026-12-08 15:57 (file
timestamp; 663 lines), with code in `code_B/` (constants.py, cut_lemma_check.py, farcut_constants.py).
Context used: NOTE.md, AUDIT.md, constructor_A.md (identity (7.1), splitting formula Lemma 3.1,
(K1)–(K4), (M1)–(M3)), audit_hostile.md (definitions checked against the JN sources there).
Scratch code: `code_hostileB/`. Not read: blind_reconstruction_B1.md / _B2.md.

Status: COMPLETE (2026-12-08). Overall verdict: VALID WITH FIXES (cosmetic only, §7); novelty: the
power lower bound is NEW AS FAR AS WE CAN TELL; the cut lemma is a routine maximal-function estimate.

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

## 2. §7: s ≥ 2

### (7.1) (Prop. 3.1(ii) for all s ≥ 1) — VALID
Split A² pairs at |x−y| = L: below, |x−y|^{1−s} ≤ L|x−y|^{−s} and Tonelli (both orders of the pair)
give ∬ ≤ 2L·avg_G Y_ν; above, |x−y|^{1−s} ≤ L^{1−s} and |ψ_x−ψ_y| ≤ 1 give ≤ L^{1−s}m_A². With the
factor ¼ of (1.1)/(1.2) and L = 2ρ: ρY* + ¼(2ρ)^{1−s}η²M². The other pieces of Prop. 3.1 use only
s ≥ 1. Correct.

### Lemma 7.1 (cut lemma, s = 2, Λ-nice) — VALID
Pairs at dyadic distance [δ_{k+1},δ_k) inside S_k(t) have ν×ν-measure ≤ ∫_{S_k}ν(B(x,δ_k))dν ≤
Λδ_k²ν(S_k); hence T(t) = 4ΛΣ_{k≥K}ν(S_k). 2^K ≥ ΛL²/m ⇒ δ_K ≤ m/(ΛL); ∫T = 16Λδ_Km ≤ 16m²/L;
|{T > A₂m²L^{−2}/4}| ≤ 64L/A₂ ≤ L/4 (A₂ ≥ 256). If Y > A₂m²L^{−2}, T ≤ A₂m²L^{−2}/4 then H > A₂m²L^{−2}/2
(A₂ ≥ 4) and some k < K has ν(S_k(t)) > (A₂/(8K))^{1/2}mL^{−1}δ_k. Vitali (intervals of length ≤ 2L,
disjoint subfamily, 5-fold enlargement); the selected shells are disjoint, so Σ_jδ_{k(t_j)} <
L(8K/A₂)^{1/2} ≤ L/40 and the outer measure is ≤ L/4. The bad set {Y > A₂m²L^{−2}} is Borel, so its
Lebesgue measure is ≤ L/2. Correct. (K = 1 if m > ΛL² is also fine.)

### Theorem 7.2 (LAL at s = 2, threshold η₂(D) ≍ (1+log₂(Λ/D))^{−1/2}) — VALID
K ≤ 2 + ℓ + log₂(1/η_a) (uses 4Λ/(η_aD) > 1); monotonicity of η ↦ η²(a + b log₂(1/η)) on (0,0.6)
(derivative η(2a + 2b log₂(1/η) − b/ln 2) > 0 since 2log₂(1/0.6) = 1.474 > 1/ln 2 = 1.443);
log₂(1/η₂) ≤ 13.3 + ½ℓ; 15.3 + 1.5ℓ ≤ 16.8ℓ; (3/2)·10^{−8}(256 + 215040) = 3.23·10^{−3}; total
|cross| ≤ 3.7·10^{−3}M²/ρ ≤ M²/(8ρ). Main ≥ M²/(4ρ), RHS ≤ 32ρ²M·I_>. Gives I_> ≥ D/(256ρ),
D ≤ 1536S/λ. All numbers recomputed.

### Theorem 7.3 (s = 2: growth ≥ exp(c√log R)) — VALID (superseded by Cor. 8.3(c))
Light move: (3s+4)/c₁ = 2560 < λ = 4096, so the Lemma 6.1 contradiction runs. 1 + log₂(Λ/D(p,t_i))
≤ B + (2/ln 2)u_i ≤ B + 3u_i; ln(1+η) ≥ η/2 on [0,1]; concavity of φ(u) = κ(B+3u)^{1/2} gives the
heavy-move increment exactly ½·10^{−4}(B+3u_i)^{−1/2}; light moves raise φ by ≤ (3κ/2)Δ ≤ 2Δ; stall
control u_{i+1} ≤ 3u_i + ln(λΛ/D₀) holds in both cases (heavy: t_{i+1} = λt_i/2 ≤ λΛt_i/D). Correct.

### Lemma 7.4 (cut lemma, s > 2, Λ-nice) — VALID
Identities Λδ_*^{s−1} = m/L, m²δ_*^{2−s}L^{−2} = m^{s/(s−1)}Λ^{(s−2)/(s−1)}L^{−s/(s−1)} = Λδ_*m/L and
m²L^{−s} ≤ y/A'_s (δ_* ≤ L, 2−s < 0) re-derived. ∫T = 2^{s+2}Λδ_Km ≤ 2^{s+2}yL/A'_s; the Chebyshev sum
(including the dropped factor 2^{−γ/2} ≤ 1 and Σ_{j≥1}2^{−γj/2} ≤ (1−2^{−γ/2})^{−1}) gives
2^{s+1/2}(1−2^{−γ})^{−1/2}(1−2^{−γ/2})^{−1}LA'_s^{−1/2} ≤ L/4 exactly when A'_s ≥ 2^{2s+5}(…). Correct.
K = 0 (m = ΛL^s) is harmless.

### Theorem 7.5 (D-dependent LAL, s > 2) — VALID
|cross| ≤ ρ^{1−s}M²[(7/2)η + ¼2^{1−s}η²] + 7ρY* (6ρY* from Prop. 3.1(ii), ρY* from (7.1)); Lemma 7.4
applies (m_A ≤ ηM ≤ Λρ^s ≤ ΛL^s, bound increasing in m_A) and
7ρY* ≤ 7A'_s2^{−s/(s−1)}η^{s/(s−1)}(Λ/D)^{(s−2)/(s−1)}ρ^{1−s}M² (exponent of ρ: 1 + s(2−s)/(s−1) −
s/(s−1) = 1−s, checked); with η ≤ c₂(D/Λ)^{(s−2)/s} the product is ≤ c₂^{s/(s−1)}. c₂ is not made
explicit but obviously exists (e.g. c₂ ≤ min{1/16, 2^{1−s}/42} and 7A'_s2^{−s/(s−1)}c₂^{s/(s−1)} ≤
2^{1−s}/12). The "[failed] growth" remark is correct (convergent product of heavy factors).

### Sharpness remarks (Remark 2(b),(c); after Lemma 7.1; after Lemma 7.4) — VALID
Checked by hand and numerically (§5): lattice tubes of radius w (≈ Λ-nice with Λ ≍ σw^{1−s}).

## 3. §8: far cut, slow profile, all s > 1 (the main claims)

### Constants / Y_c — VALID
Q_s = 2^{2+s}(13·2^{s−1}+26) (identity checked); s = 2: A₂ ≤ 13056 + 12800 log₂(ΛL²/m) for m ≤ ΛL²
(⌈x⌉ ≤ x+1 with x ≥ 0); monotonicity in m' (2·13056 = 26112 > 12800/ln 2 = 18466). Correct.

### Proposition 8.1 (far-cut virial inequality under (H_a)) — VALID
* (8.1): h = 0 on (0,ρ]; on (ρ,2ρ): h ≤ h(2ρ) < (2^a−1)M < M ≤ (r/ρ)^aM (a < 1); on [2ρ,λρ/2]
  directly from (H_a); constant beyond λρ/2 (A ⊂ B̄(p,λρ/2)). Correct.
* (8.2): r^{1−s} = ∫_r^∞(s−1)v^{−s}dv and Tonelli give ∫_{(u,∞)}r^{1−s}dh = ∫_u^∞(s−1)v^{−s}(h(v)−h(u))dv
  (h right-continuous); a < s−1 makes the integral converge; κ = (s−1)/(s−1−a) < 2 because
  a < (s−1)/2 (for s ≥ 2: a < 1/s ≤ 1/2 ≤ (s−1)/2). Correct.
* Choice of G: ν' = µ|_{A∩B̄(p,3T)}, m' = h(3T) ≤ (3τ)^aM; for s ≥ 2, (3τ)^aM ≤ 3^aτ^{a−s}ΛT^s ≤ ΛT^s
  (τ^{s−a} ≥ 2^{3/2} > 3^{1/2} > 3^a), which is what the Λ-nice cut lemmas and the monotonicity of
  Y_c need. G Borel, |G| ≥ T/2, Y_{ν'} ≤ Y_c on G. m' = 0 handled.
* ψ = 1 on B̄(p,T), = 0 off B̄(p,2T) (|G∩{2T}| = 0), m ∈ B̄(p,2T); Lemma 1.1 with R₀ = 3T < 4T ≤ λρ/2.
* (ii) Mixed pairs: ψ_y < 1 ⇒ r_y > T ≥ 2ρ ⇒ |x−y| ≥ r_y/2 and |x−m| ≤ ρ+2T ≤ (5/2)T < 3r_y;
  |c| ≤ (¼ + 3)2^{s−1}r_y^{1−s}; with (8.2) at u = T and κ ≤ 2: ≤ 13·2^{s−1}τ^aT^{1−s}M². Correct.
  A² pairs (r_x < r_y): c ≠ 0 ⇒ r_x < 2T, r_y > T. Near (|x−y| < T): r_y < 3T so both points carry
  ν'; on the event r_x ≤ t < r_y (t ∈ G ⊂ [T,2T]) |x−m| ≤ t+2T ≤ 4T; |c| ≤ (¼T + 2T)|x−y|^{−s}·
  |G|^{−1}∫_G 1{…}; Tonelli: ≤ (9/4)T·avg_G Y_{ν'}. Far (|x−y| ≥ T): |x−m| < 4T ≤ 4|x−y|, |c| ≤
  (9/4)|x−y|^{1−s}; split r_y ≤ 4T (≤ T^{1−s}) / r_y > 4T (|x−y| ≥ r_y−2T ≥ r_y/2); with h(2T) ≤
  2^aτ^aM, h(4T) ≤ 2τ^aM, κ2^{2a+1−s} < 2: ≤ 9·2^aτ^{2a}T^{1−s}M² ≤ 13τ^{2a}T^{1−s}M². Doubling A²
  and τ^a ≤ τ^{2a}: (ii). Correct.
* (iii) (M3) with 2T (|x−p| > λρ/2 ≥ 4T); ∫|y−p|²ψ ≤ ρ²M + 4T²h(2T) ≤ (1 + 4·2^aτ^{2+a})ρ²M ≤
  (1 + 6τ^{2+a})ρ²M. Correct.

### Theorem 8.2 (dichotomy with fixed exponent a < a*(s)) — VALID
λ ≥ 8τ (224·6τ² ≥ 8τ). (H_a) fails ⇒ t ∈ [2ρ, λρ/2]. (H_a) holds ⇒ |cross| ≤ 2^{−2−s}ρ^{1−s}M² +
(13·2^{s−1}+26)τ^{2a+1−s}ρ^{1−s}M² ≤ 2^{−1−s}ρ^{1−s}M² (τ^{s−1−2a} ≥ Q_s); main ≥ 2^{−s}ρ^{1−s}M²; (iii)
gives I_>(p,λρ/2) ≥ D/(s2^{2s+2}(1+6τ^{2+a})ρ) = 2(3s+4)D/(λρ), contradicting the Lemma 6.1 layer-cake
bound (3s+4)D/(λρ) unless D(p,t) > D for some t ∈ [λρ/2, λρΛ/D]. Admissible τ re-derived in all
three cases: s < 2: (9/2)T·Y_c ≤ (27/2)A_sτ^{2a+1−s}ρ^{1−s}M² (3^{2a} ≤ 3); s = 2: log₂(ΛT²/m') ≤ ℓ +
2log₂τ, condition τ^{1−2a} ≥ Q₂ + 216(13056 + 12800ℓ + 25600log₂τ), and the choice τ = C_a(1+ℓ)^{1/(1−2a)}
with K₀, K₁ as stated (each summand bounded by (1+ℓ)(K₀+K₁log₂C)); s > 2: (9/2)T·Y_c =
(9/2)A'_s3^{as/(s−1)}(Λ/D)^{(s−2)/(s−1)}τ^{−(1−as)/(s−1)}ρ^{1−s}M² (ρ-exponent −(s−1)²/(s−1) = 1−s,
τ-exponent (as−1)/(s−1), both checked), 3^{as/(s−1)} ≤ 3. Correct.

### Corollary 8.3 ((P'_a), (P_b), (U)) — VALID
(a) t_{i+1} ≥ 2t_i, masses multiply. (b) The Thm 6.2 argument needs only t_{i+1} ∈ [2t_i,
λΛt_i/D(p,t_i)] with D-independent λ; b = a/(1+s−a) ↑ (s−1)/(s+3). (c) Λ/D(p,t_i) ≤ κ₀t_i^{2−a}, and
κ₀t_i^{2−a} ≥ Λ/D ≥ 1 so the logarithm is ≥ 0; polylog(t_i) ≤ C_ε t_i^ε for t_i ≥ ρ₀ (C_ε depends on
ρ₀, κ₀ too, as the stated dependence of c allows); exponent a/(3−a+ε) → 1/5. (d) τ_i ≤ τ̄(Λ/D)^e
(Λ/D ≥ 1), λ_i ≤ 7(3s+4)s2^{2s+3}τ̄^{2+a}(Λ/D)^{(2+a)e}, t_{i+1} ≤ Ct_i^q, q = 1 + (s−a)(1+(2+a)e);
for R ∈ [ρ₀,t₁) the bound is ≤ M₀ (since ρ₀ > (R/C)^{1/q}), consistent. (U): with p = 0, ρ₀ = 1,
M₀ ≥ 1 one may replace κ₀ by Λ (bounds are monotone in κ₀) and M₀ρ₀^{−a} by 1. Correct.
Numerical b-values (farcut_constants.out: 0.111 at s = 1.5 limit, 0.025 at s = 2.5, 0.010 at s = 3)
recomputed for s = 3 (a = 0.1863, e = 2.268, q = 17.76, b = 0.0105).

### §8.4 remark on cones — correct but vacuous
A homogeneous cone µ(tE) = t^aµ(E) with a < s is never Λ-nice (µ(B(p,r)) = cr^a > Λr^s for small r),
so "excludes homogeneous cones with a < a*(s)" says nothing new; it is not used anywhere.

## 4. Things checked that are NOT problems (hostile probes)
* Finite energy / (10.1): never used. Lemma 1.1 needs only (M1)–(M3); stall control only (M2) and
  µ(B̄(p,r)) ≤ Λr^s. No blow-down, no Lemma 10.1.
* Atoms / diagonal: Λ-nice µ is non-atomic, so the diagonal is µ×µ-null in (1.1); the cut lemma
  allows atoms (x = y never satisfies r_x ≤ t < r_y).
* Borel G, |G| ≥ L/2: G is a sublevel set of the Borel function Y_ν (Lemma 2.1, 7.4) or the complement
  of a Borel set of measure ≤ L/2 (Lemma 7.1, Vitali bounds an outer measure, which suffices).
* Lipschitz constant of ψ: 1/|G| (≤ 1/ρ, resp. ≤ 2/T); only Lip_0-membership is used in Lemma 1.1;
  the estimates use the exact representation |ψ_x−ψ_y| = |G|^{−1}∫_G 1{sep_t}dt, never the constant.
* Quantifiers: in Thm 4.1 / 8.2 the constants are fixed before µ (depend on s, a, and for s ≥ 2 on
  Λ/D only through τ and λ, which is what Cor. 8.3 controls along the sequence).
* NOTE F1 (consistency with flat measures, integer s): (H_a) and the light-annulus hypothesis fail
  for H^s|_V at every centre; exponents b < s. F3 says the heuristic "growth < (s−1)/2 contradicts
  reflectionlessness" is not a theorem; §8 is a rigorous replacement of that heuristic which avoids
  total energy by cutting at T = τρ and pricing the cut by the cut lemma — the a*(s) = (s−1)/2 barrier
  for s ≤ 2 is exactly the heuristic one. F6 (single-scale identities) does not apply: the argument
  is multi-scale (ρ, τρ, λρ ≍ τ^{2+a}ρ, λρΛ/D) and uses Λ through the stall bound.

## 5. Numerical tests (evidence only; code in `code_hostileB/`)
* `cut_lemma_tests.py` (.out): exact piecewise-constant Y for 1D atomic measures (worst case, since
  |r_x−r_y| ≤ |x−y|). For s ∈ {0.5, 1.2, 1.5, 1.8, 1.95}: uniform densities on intervals of length
  L/2–3L, singular power densities, Cantor measures, cluster combs, 300 random measures, and a
  hill-climbing maximiser (20 atoms, 4 restarts). Bad set at threshold A_s: measure 0 in every case.
  Largest normalised median found: 0.40, 1.11, 1.79, 4.39 (exact continuum uniform value), 19.3
  (continuum uniform) — i.e. ≍ (2−s)^{−1}, far below A_s (10³–5·10⁷). The pointwise
  maximal-function bound of §1 holds with ratio ≤ 0.05.
* `virial_bounds_tests.py` (.out): Prop. 3.1(ii),(iii) (s = 1.2, 1.5, 1.8, 2; η = 1/20, λ = 16) and
  Prop. 8.1(ii),(iii) (s = 1.5, 1.8, 2.5, 3; τ = 2, 6; (H_a) verified on a grid) on atomic measures
  in ℝ³ with adversarial annulus mass (dense blobs in the transition region, radial filaments,
  blobs hugging the core, thin shells, radial chains of blobs) and far mass. Every piece (mixed,
  A², total cross, far field) is below its bound; worst ratio 0.40 (A² part for a radial chain of
  blobs at s = 2 with Y* in place of the cut-lemma bound).
* `identity_G_profile_plane.py` (.out): identity (1.1) for H² on a 2-plane (s = 2, reflectionless),
  with the kinked profile Ψ from G = [2,2.4] ∪ [3.1,3.5] ∪ [3.8,4], R_Ω = 8, via elliptic-integral
  reductions (each angular formula checked by direct quadrature to ≤ 4·10^{−12}). main = 721.48258,
  cross = −654.12872 (Richardson; quadrature error ≈ 24.2/n), rhs = 67.35374: relative defect
  1.75·10^{−7}. Lemma 1.1 holds for non-smooth averaged profiles.
* `sharpness_tubes.py` (.out): lattice tubes of radius w (≈ 29 points per section, linear density 1),
  exact Y at interior radii. s = 1.5: Y = 2.75, 2.91, 3.02, 3.09 (bounded, w = 0.08 → 0.01);
  s = 2: Y = 3.69, 4.38, 5.09, 5.77 (increments ≈ ln 2 per halving: Y ≈ log(L/w), Lemma 7.1's log is
  necessary); s = 2.5: Y·w^{1/2} = 1.93, 2.03, 2.12, 2.15 (Y ∝ w^{2−s} ∝ Λ^{(s−2)/(s−1)}: Lemma 7.4's
  exponent is attained).

## 6. Literature / novelty check (searches 2026-12-08)

Searches done:
1. OpenAlex `filter=cites:W2046368230` (JN2): 15 works, unchanged since audit_hostile.md
   (Dąbrowski–Tolsa memoir 2026; Tolsa ICM 2026 survey and arXiv:2512.14534, 2106.00680; Hoffman–Jaye
   2025; David–Mayboroda 2022; JNRT memoir 2020; JN1; Jaye–Nazarov–Tolsa 2018; Mattila survey 2021;
   Perstneva ×2; Jaye–Nazarov 1604.02014; Engelstein–Jeznach–Mayboroda 2024; Chen–Liu–Liu
   arXiv:2609.32179). OpenAlex `cites:W2884476344` (JN1): 11 works, same circle (+ a 2023 square
   function paper). None states a lower growth bound for reflectionless Riesz measures.
2. arXiv API: `abs:reflectionless AND abs:Riesz` (4: 2609.32179, Prat–Tolsa 1502.01483, JN 1309.6661,
   one unrelated); `abs:reflectionless AND abs:growth` (3; only 2609.32179 relevant);
   `all:"reflectionless measures"` (12; the rest are JN papers or spectral theory of Jacobi/CMV
   operators); `abs:"Riesz transform" AND abs:"growth at infinity"` (0).
3. OpenAlex full-text search "reflectionless Riesz growth" and "reflectionless measure" from 2025 on
   (11 + 11; only the three Riesz papers above are relevant; the others are spectral theory).
4. Full-text greps: arXiv:2609.32179 (unrefereed 2026 preprint): it ASSUMES polynomial upper growth
   and "a lower mass bound at large scales about one point", µ(B(O,r)) ≥ a₀rⁿ for r ≥ R_* (its (1.3)),
   for integer n; no growth theorem, no mention of JN2 Question 10.4. Tolsa's ICM 2026 survey
   (arXiv:2607.16457 and the proceedings PDF): reflectionless measures only in connection with
   flatness (its Question 4.10); nothing on growth. Tolsa arXiv:2512.14534: nothing on growth.
5. Web searches: "reflectionless measure s-Riesz transform growth at infinity lower bound … Question
   10.4" (only the JN papers); "reflectionless Riesz growth infinity 2026 non-integer" (only the
   papers above); "Riesz energy of pairs separated by a sphere … maximal function, fractional
   perimeter" (fractional perimeter / coarea / maximal-function literature, no reflectionless hit).
   Eiderman–Nazarov–Volberg (J. Anal. Math. 2014, d − 1 < s < d) and Dąbrowski–Tolsa contain no
   growth statement for reflectionless measures (already recorded in audit_hostile.md §N).

Findings:
* Power lower bound (Thm 6.2 / Cor. 6.3 for 1 < s < 2; Cor. 8.3 for all s > 1, (P'_a), (P_b), (U)):
  NEW AS FAR AS WE CAN TELL. No lower growth bound of any kind (power, along a sequence, or the
  exp(c√log R) of Thm 7.3) was found; the only recent related work assumes one. JN2 Question 10.4
  (exponent s/2 + ε) itself is NOT answered: the exponents are b < (s−1)/(s+3) < s/2 (s < 2), b < 1/5
  (s = 2), b ≈ 0.025 at s = 2.5.
* Light Annulus Lemma for 1 < s < 2 (Thm 4.1), far-cut virial inequality (Prop. 8.1) and the
  dichotomy (Thm 8.2): NEW AS FAR AS WE CAN TELL; they are built from constructor A's audited
  cut-off identity (7.1) (itself a localisation of the coordinate-test mechanism of JN2 Prop. 10.2).
* Cut lemma (Lemmas 2.1, 7.1, 7.4): ROUTINE in technique. Y_ν(t) is the ν-"fractional perimeter" of
  the ball B̄(p,t); its average over t is the fractional coarea identity (∫Y_ν dt = ∬|r_x−r_y||x−y|^{−s},
  cf. Visintin's coarea formula for W^{σ,1}); the median bound for s < 2 is a two-line consequence of
  the weak-(1,1) Hardy–Littlewood maximal inequality for the radial push-forward (auditor's proof in
  §1, with the better constant ≍ (2−s)^{−1}); Lemma 7.1 is the same with a Vitali covering. We found
  no statement of exactly this lemma in the literature, but it should be presented as an elementary
  tool, not as a novelty. The novelty is its use: choosing the transition set of the virial test
  field by the cut lemma (Prop. 3.1), which removes constructor A's obstruction (light but locally
  dense annulus mass) for s < 2, and the far cut under a slow profile (§8).
* Stall control (Lemma 6.1): elementary layer cake; new in this context.

## 7. Verdicts

| item | verdict | remark |
|------|---------|--------|
| Lemma 1.1 (radial virial identity) | VALID | checked numerically with a kinked G-profile on a flat 2-plane (relative defect 1.75·10^{−7}) |
| (1.2) | VALID | |
| Lemma 2.1 (cut lemma, s ∈ (0,2)) | VALID | routine; constant improvable to ≍ (2−s)^{−1} (§1) |
| Remark 2(b),(c) (sharpness, failure for s ≥ 2) | VALID | |
| Prop. 3.1 (selected transition set) | VALID | G Borel of measure ≥ ρ, Lip ψ ≤ 1/ρ; every term re-derived |
| Thm 4.1 (LAL, 1 < s < 2, constants depend only on s) | VALID | c₁, C_*, η₀ recomputed |
| Thm 5.1 ((P'_{a₀}), 1 < s < 2) | VALID | |
| Lemma 6.1 (stall control) | VALID | |
| Thm 6.2, Cor. 6.3 ((P_{a₁}), (U), 1 < s < 2) | VALID | |
| (7.1), Lemma 7.1, Thm 7.2, Thm 7.3 (s = 2) | VALID | 7.3 superseded by 8.3(c) |
| Lemma 7.4, Thm 7.5 (s > 2) | VALID (7.5: fix B4, cosmetic) | sharpness confirmed numerically |
| Prop. 8.1 (far-cut virial inequality under (H_a)) | VALID | |
| Thm 8.2 (dichotomy, fixed a < a*(s)) | VALID | admissible τ re-derived for s < 2, = 2, > 2 |
| Cor. 8.3 ((P'_a), (P_b), (U), all s > 1) | VALID | b-values recomputed |
| §8.4 cone remark | VALID WITH FIX B3 | vacuous as stated |
| summary table / notation | VALID WITH FIXES B1, B2 | cosmetic |

### Fixes (all cosmetic; none changes a statement, constant or proof step of a main result)
* B1. Summary table row "2.3" refers to a non-existent Lemma 2.3: point it to Remark 2(c) and the
  sharpness remarks after Lemmas 7.1 and 7.4.
* B2. Notation clashes to remove in any write-up: ℓ = 1 + log₂(Λ/D) in Thm 7.2 but ℓ = log₂(Λ/D) in
  Thm 8.2; κ = 10^{−4}/(3 ln 2048) in Thm 7.3, κ = (s−1)/(s−1−a) in (8.2), κ₀ in Cor. 8.3; T is a
  radius in §8 and the tail term T(t) in Lemmas 7.1/7.4; A is the annulus and also A_s, A₂, A'_s.
* B3. §8.4: "the heavy alternative … excludes homogeneous cones µ(tE) = t^aµ(E) with vertex p and
  a < a₀ (resp. a*(s))" is vacuous, since a cone of degree a < s is never Λ-nice
  (µ(B(p,r)) = cr^a > Λr^s for small r). Replace by "profiles with µ(B̄(p,r)) ≍ r^a for all large r
  and a < a*(s) are excluded", which is what Thm 8.2 gives.
* B4. Thm 7.5: make c₂ explicit, e.g. c₂(s) := min{2^{1−s}/42, (2^{1−s+s/(s−1)}/(84A'_s))^{(s−1)/s}}
  (each of the three terms is then ≤ (1/12)(2ρ)^{1−s}M², and c₂ ≤ 1/16).
* Optional O1. Replace A_s by A'_s = 1 + 2^{s+6}/(1−2^{s−2}) (maximal-function proof, §1); then
  η₀ ≍ (2−s)^{1/2} and all §4–§8 constants for s < 2 improve (exponents' limits unchanged).
* Optional O2. Cor. 8.3(c): say explicitly that C_ε depends on (ε, a, κ₀, ρ₀) (allowed by the stated
  dependence of c).

## 8. Overall verdict

**VALID WITH FIXES** (fixes B1–B4 are cosmetic; no mathematical gap found). After a line-by-line
check of every inequality, constant, Tonelli/measurability step, the construction of G and ψ, all
layer-cake estimates, the iterations and the passage from sequences to all R ≥ ρ₀, and after the
numerical tests of §5, I could not break any claim. In particular:
* Lemma 2.1 (cut lemma) VALID; Theorem 4.1 (LAL for 1 < s < 2, constants depending only on s) VALID;
  Theorem 6.2 / Cor. 6.3 VALID; Proposition 8.1, Theorem 8.2, Corollary 8.3 VALID.
* Consequently, for every d ≥ 3 and s ∈ (1, d−1), every nonzero Λ-nice reflectionless µ for R^s
  satisfies µ(B(0,R)) ≥ cR^b for all large R, with b = b(s) > 0 explicit (any b < (s−1)/(s+3) for
  s < 2, any b < 1/5 at s = 2, b = a/q(s,a) for s > 2), and uniformly (U) after µ(B(0,1)) ≥ 1; along
  sequences, every a < a*(s) = min{(s−1)/2, 1/s}.
* JN2 Question 10.4 (exponent s/2 + ε) and (Q_s) remain OPEN (a*(s) < s/2).

**Novelty verdict:** the power lower bound (P_b)/(P'_a)/(U) is NEW AS FAR AS WE CAN TELL (no lower
growth bound for reflectionless Riesz measures exists in JN2's citing works, Tolsa's 2026 surveys,
Dąbrowski–Tolsa, ENV, or the 2026 preprint arXiv:2609.32179, which assumes a lower bound). The cut
lemma is a routine maximal-function/Chebyshev estimate (standard technique, not a novelty claim);
the new ideas are the cut-lemma-selected transition set and the far cut under a slow profile.

Recommendation for the claims ledger (NOTE.md §6): new rows for constructor B's Lemma 2.1, Prop. 3.1,
Thm 4.1, Thm 5.1, Lemma 6.1, Thm 6.2/Cor. 6.3, §7 and Prop. 8.1/Thm 8.2/Cor. 8.3 may be tagged
[proved] once blind reconstructions B1/B2 agree (ROLES.md); row A9 should then be split: (P'_a) and
(P_a) unconditionally → proved by constructor B (with (U)); (Q_JN), (Q_s) → still OPEN.
