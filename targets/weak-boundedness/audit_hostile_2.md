# Hostile audit 2 — target `weak-boundedness` (N036 / P030-Q2)

Object audited: `constructor_A.md`, version 4 (2026-12-07), **§5 (Example S′), §5.1 (Example R′), §6.1 (Lemma Q and the
upper bound), §6.2 (Example R)**, together with every ingredient of §0–§4 that these sections borrow. Conventions: `NOTE.md` §2
(version 1.1). A first hostile auditor covers §1–§4; I did not read that report (independence). Scratch code:
`code_audit2/` (evidence only).

Status of this file: DRAFT 1 (08:08 UTC); sections are filled in as the audit proceeds.

## 0. Borrowed ingredients (checked to the extent §5–§6 use them)

Notation: B^ε(f,f') = ∫∫ f'(t) f(u) K₁(t,u) 1_{|t−u|>ε} du dt is the 1D form, so P_ε(E,F) = B^ε(f_E, f_F) up to the
offset error of (4.1); K₁ symmetric ⇒ B^ε symmetric.

* Lemma 4.1 (periodisation): checked. Σ_n θ_j(s+n2^{−j}) = 2^j Σ_n[g(2^js+n) + g(−2^js−n)] = 2^{j+1}.
* Lemma 4.3 (for the kernel with amplitudes c_i): checked line by line.
  (a) per scale ≤ 2[2/(π2^{Mi}) + 2·2^{2−Mi}] ≤ 18·2^{−Mi}; only scales with 2^{−Mi} < (8/5)|J| act; Σ ≤ 2.04|J| (M ≥ 6) ⇒ 37|J|.
  (b) per acting scale ≤ 4 min(‖f‖₁,‖f'‖₁) (uses |c_i| ≤ 1, 0 ≤ f,f' ≤ 1); in fact the proof gives 4·#(acting scales)·min.
  (c) per scale ≤ 2^{5−Mi} (generous: the true count gives 2^{4−Mi}); ⇒ 66ℓ.
* Lemma 4.4 (offset) and (4.1): checked. Cross-layer kernel difference ≤ Σ_i 2^{Mi}·2·‖g'‖2^{Mi}·2η on |t−u| < 2^{1−Mi};
  total ≤ 64‖g'‖η2^{Mk} ≤ ‖g'‖·min. Truncation mismatch only for ε ≥ 2^{−Mk}/4 (else both kernels vanish there), u-measure
  ≤ 8η²/ε, |K|,|K₁| ≤ 8/ε ⇒ ≤ 64η²ε^{−2}·min ≤ min. In fact the error in (4.1) is ≤ (‖g'‖+1)·min(μ₀(E∩U),μ₀(F∩U)) (each of
  the two cross pieces is bounded by the mass of one fixed layer piece) — slightly better than stated; not needed.
* CZ verification of §4.1: checked (closures of the supports of different (k,i) terms are disjoint, so the gradient bound
  |∇K| ≤ 2·2^{2Mi}(‖ζ'‖+2π+2‖g'‖) ≤ 8(‖ζ'‖+2π+2‖g'‖)|x−y|^{−2} holds pointwise; mean value theorem on [x,x'] gives the
  Lipschitz CZ condition with constant 32(‖ζ'‖+2π+2‖g'‖), uniformly in k).
* Lemma 4.2 (main term): used by S′ for ¬(W3), ¬(W4)_a; it belongs to auditor 1's scope. Its step (3) (conditional
  expectation of c_i given all block digits) is reused in Lemma R1; I re-derived step (3) (see §4 below) and it is correct.

## 1. Example S′ (§5)

**Kernel.** φ_{k,i}(x) = ζ(s_k(x))cos(2π2^{M_ki}t_k(x)); ∇s_k, ∇t_k are unit vectors, so |∇φ_{k,i}| ≤ ‖ζ'‖+2π2^{M_ki} and
Θ(2^{M_ki}(x−y)) is invariant under the rigid motion (Θ radial). The (k,i) term vanishes unless min(|s_k(x)|,|s_k(y)|) < 1/4
and |x−y| < 2^{1−M_ki} ≤ 1/32. The lines {s_k = 0} are {x₂−x₁ = Y'_k}, at mutual distance ≥ (Y'_5−Y'_3)/√2 = 3/(√2η_5)
(the text says "≥ 3/η_5": a missing √2, harmless, the distance is astronomically larger than 1). So the strips
{|s_k| < 1/4+1/32} are disjoint, at most one (k,i) term is non-zero near any off-diagonal point, and the size and gradient
bounds of §4.1 hold verbatim with the same constants. Symmetric. **Checked.**

**Measure / growth.** Consecutive blocks: |p_{k+2}−p_k| = k/η_{k+2}, so blocks are ≫ 2 apart; r ≤ 1: one block, two segments
of density ≤ 1, chord length ≤ 2r each ⇒ ≤ 4r; r > 1: at most 1+r blocks (the lines are ≥ 3/(√2η_5) apart), each of mass
∫χ_G + ∫χ_{I\G} = 1 ⇒ ≤ 1+r ≤ 2r. μ = μ₀/4. **Checked.**

**Where K lives; Lemma 4.4; (4.1).** A point within 1/4+1/32 of {s_k = 0} cannot lie on a layer of block k' ≠ k (those lines
are at distance ≥ 3/(√2η_5) − η > 1). So K pairs only points of the same block, and on the layers ζ(±η_k) = 1, K(x,y) =
K₁(t,u) on a single layer and Lemma 4.4 applies across layers. All §4 statements are about the 1D form and the offset 2η_k,
which are invariant under the rigid motion. **Checked: every borrowed ingredient (CZ verification, Lemma 4.3(a)(b)(c),
Lemma 4.4, (4.1), Lemma 4.2) is used with the kernel with amplitudes c_i and the parameters (M_k,k) of §4, i.e. within its
hypotheses.**

**¬(W3), ¬(W4)_a.** In block coordinates B_k has centre (0,−R_k), R_k = 1/(4η_k): (t,−η_k) ∈ B_k ⇔ t² ≤ 2R_kη_k − η_k² =
½ − η_k², true for |t| ≤ ½ (strictly, so also for the open disc); top of B_k at s = 0 < η_k (so even the closed disc misses
L_k^+); (t,η_k) ∈ aB_k ⇔ t² + (R_k+η_k)² ≤ a²R_k², true for |t| ≤ ½ once (a²−1)R_k² ≥ ¾+η_k² (strict for large k). AB_k ⊂
B̄(p_k,(A+1)R_k) and dist(p_k, other blocks) ≥ (k−2)/η_k − 1 > (A+1)/(4η_k) for k > k(A). Then Φ_ε(B_k) = B(χ_G,χ_G)
exactly (one straight layer, ε < (5/8)2^{−M_kk} ⇒ no truncation), ≥ √k/(2√2π) − 1/4 by Lemma 4.2 (k(8π+256)2^{−M_k} ≤
281.2/1200 < ¼), and P_ε(aB_k,B_k) = B(1_I,χ_G) + O(2(‖g'‖+1)) ≥ (√2/π)√k − O(1) (k(8π+144)2^{−M_k} ≤ 0.15). μ₀(AB_k),
μ₀(A·aB_k) ≤ 1. Both halves of (W4)_a coincide by symmetry. Quantifiers: for each (A,C) one block k and one small ε give a
violation. **Checked, conditional only on Lemma 4.2 (auditor 1's scope).**

**Crossing bound.** Re-derived: p_k + te + σηe^⊥ − p_k = ((t−ση)/√2, (t+ση)/√2), so C_σ = [u_σ,v_σ] ∩ I with the stated
u_σ, v_σ; each of the four affine functions moves by 2η when σ flips, so |u_+−u_−|, |v_+−v_−| ≤ 2η and
|[u_+,v_+]Δ[u_−,v_−]| ≤ 4η, also if one is empty (then the other has length < 4η); intersecting with I can only shrink a
symmetric difference. Valid for open/half-open squares and for rectangles. **Checked** (and numerically, §5).

**Normaliser.** x₀ ∈ Q ⇒ B̄(x₀,ℓ) ⊂ 3Q (‖y−c‖_∞ ≤ ℓ + ℓ/2); both layer points over |t−t₀| ≤ ℓ/2 are within
(ℓ²/4+4η_k²)^{1/2} ≤ ℓ of x₀ (ℓ ≥ 4η_k); the t-length of [t₀−ℓ/2,t₀+ℓ/2] ∩ I is ≥ min(ℓ/2,1/2) for t₀ ∈ I; total density
over a t-set is its length. Works when Q meets U_k only over I\G_k on L_k^− (x₀ is any point of the segment). **Checked.**

**(W1) with A = 3.** f_Q = χ_G1_{C_−} + χ_{I\G}1_{C_+} = 1_D + f_O, 0 ≤ f_O ≤ 1_O ✓. Small squares: √2ℓ < 2^{−M_kk}/2 ⇒ Q∩U_k
has diameter < (5/8)2^{−M_kk} and cannot reach another block ⇒ Φ_ε(Q∩U_k) = 0 ✓. Otherwise ℓ ≥ 2^{−M_kk}/(2√2) ≥ 4η_k,
B^ε(f_Q,f_Q) = B^ε(1_D,1_D) + 2B^ε(1_D,f_O) + B^ε(f_O,f_O): 37|D| (4.3(a), D an interval) + 2·4k|O| + 4k|O| (4.3(b), all
functions in [0,1]); 12k|O| ≤ 48kη_k ≤ 192√2·k2^{−M_kk}·min(ℓ/2,1/2) ≤ μ₀(3Q∩U_k) ✓ (192√2·3·3600^{−3} ≈ 2·10^{−8}).
Sum over the disjoint U_k: |Φ_ε(Q)| ≤ (40+2‖g'‖)μ₀(3Q) for all Q, ε. **Checked.**

**(W2)_a with A = 3a.** D ⊂ D_a since Q ⊂ aQ; f_{aQ\Q} = 1_{D_a\D} + f_{O_a} − f_O (this is ≥ 0 pointwise; the signed
splitting is handled by bilinearity) ✓. B^ε(f_{aQ\Q},f_Q) = B^ε(1_{D_a\D},1_D) + B^ε(1_{D_a\D},f_O) + B^ε(f_{O_a},f_Q) −
B^ε(f_O,f_Q): ≤ 66|D_a| (4.3(c); trivial if D = ∅) + 4k|O| + 4k|O_a| + 4k|O| ≤ 66|D_a| + 128kη_k ✓. Large squares:
128kη_k ≤ 512√2·k2^{−M_kk}·min(ℓ/2,1/2) ≤ μ₀(3Q∩U_k) ✓ and |D_a| ≤ μ₀(aQ∩U_k) ✓. Small squares: pairs of Q×aQ are at distance
≤ (1+a)√2ℓ/2 < (1+a)2^{−M_kk}/4 < (5/8)2^{−M_k(k−1)} for k ≥ k₀(a), so in the 1D form only scale k acts; f_{aQ\Q}, f_Q ∈ [0,1]
⇒ |B^ε| ≤ 4μ₀(Q∩U_k) (the proof of 4.3(b) gives 4 per acting scale) ✓; finitely many k < k₀(a): ≤ 4kμ₀(Q∩U_k) ✓. Blocks not
met by Q contribute 0 (f_Q = 0 there). The second half equals the first by symmetry and μ(3aQ) ≤ μ(3a·aQ) ✓. **Checked.**

Robustness: open/half-open squares only change C_±, D, O by endpoints ✓. Rotated squares are excluded by NOTE §2 and are
essential here: a square rotated by 45° with one face between the layers would contain L_k^− only over a unit length and
(W1) would fail exactly as (W3) does. This is a property of the interpretation, not an error.

**Issues in §5 (S′):** only the cosmetic √2 in the line spacing. **Verdict S′: VALID** (the negative half is conditional on
Lemma 4.2, whose statement I spot-checked but whose proof is in auditor 1's scope).

## 2. Example R′ (§5.1)

**Kernel, measure.** As in S′, with amplitudes Λ_i(t_n(x)); |∇φ_{n,i}| ≤ (‖ζ'‖+‖ρ‖+2π)2^{M_ni} (Λ_i is 1-periodic, smooth,
|Λ_i| ≤ 1, |Λ_i'| ≤ 2‖ρ‖/w_i: the w_i-windows around different jumps of λ_i are disjoint because the level-(i−1) node length
2^{M−2}·2^{−Mi} ≫ 2w_i). Line spacing n/(√2η_{n+1}) ≫ 1. Growth ≤ 4r. Densities θ, 1−θ ∈ [0,1], block mass 1. **Checked.**
The 1D calculus of §6.2 transfers by the rigid motion (amplitudes depend on t_n only, ζ = 1 on the layers). **Checked.**

**¬(W3).** B_n contains L_n^− and misses L_n^+ (same computation as S′; R_n = 1/(4η_n)); for n > n(A), AB_n ⊂
B̄(p_n,(A+1)R_n) misses the other blocks (dist ≥ (n−1)/η_n − 1). Φ_ε(B_n) = B(θ,θ) for ε < (5/8)2^{−M_nn}, and by Lemma R1
(J = I, l = 0) and Lemma Q(b), B(θ,θ) ≥ (8/π)·7·10^{−4}n^{1/4} − n2^{12−M_n} ≥ 1.78·10^{−3}n^{1/4} − ¼ → ∞ while μ₀(AB_n) ≤ 1.
**Checked** (given R1 and Q, audited below).

**(W4)_a with A = 3a.** I re-derived every step.
* Chords: C_σ = [t_z−w_σ, t_z+w_σ] ∩ I (|x−z|² = (t−t_z)² + h_σ²) ✓; concentric ⇒ D interval, O = C_{σ*}\C_{−σ*} (≤ 2
  intervals), f_B = 1_D + θ_{σ*}1_O ✓; |w_−−w_+|² ≤ |w_−²−w_+²| ≤ |h_+²−h_−²| = 4|s_z|η_n, also when one chord is empty ✓;
  |s_z| ≤ R+η_n because B meets a layer ✓.
* Small balls (R < 2^{−M_nn}/4): diameter < (5/8)2^{−M_nn} ⇒ Φ = 0; pairs of B×aB within (1+a)R < (5/8)2^{−M_n(n−1)} for
  n ≥ n₀(a) ⇒ one scale ⇒ ≤ 4μ₀(B∩U_n) + O(μ₀(aB∩U_n)) ✓.
* D ∪ O ⊂ D_a: t ∈ C_σ ⇒ the point on the other layer over t is within R+2η_n ≤ aR of z ✓ ((a−1)R ≥ 2η_n for n ≥ n₀(a)).
  The expansion B^ε(f_{aB},f_B) = T1 + T2 + T3 is exact bilinear algebra ✓.
* T1: R2(iii) gives 44|D| (Lemma 4.3(a) would not apply to the Λ-kernel, see R-3 below, and is correctly not used); 4.3(c)
  with E = D_a\D, F = D ✓.
* T2: O' ⊂ D_a an interval; B^ε(1_{O'},θ1_{O'}) ≤ 33|O'| (R2), with 1−θ: ≤ 44|O'| + 33|O'| ✓; B^ε(1_{D_a\O'},θ_{σ*}1_{O'}) ≤
  66|D_a| (4.3(c) with a [0,1]-weight on the interval F = O', legitimate: its proof only uses |Λ_ic_i| ≤ 1, |θ_i^ε*(θ1_F)| ≤ 2
  and the support localisation) ✓. ≤ 2(77+66)|D_a| = 286|D_a| ✓.
* T3: O^a lies outside the shorter a-chord, supp f_B inside the longer chord ✓. (w^a_σ)² − w_σ² = (a²−1)R² if w_σ > 0 and
  ≥ a²R² − (R+2η_n)² if w_σ = 0 ✓; ≥ (a²−1)R²/2 when (a²−1)R/2 ≥ 8η_n and R ≥ η_n ✓; w^a_σ − w_σ ≥ (a−1)R/2 ✓ (also if w_σ = 0).
  Because w ↦ w^a is increasing, argmin w^a = argmin w, so w^a_min − w_max ≥ (a−1)R/2 − |w_+−w_−| ≥ (a−1)R/2 − 2(2Rη_n)^{1/2} ✓
  ≥ (a−1)R/4 once R ≥ 128η_n/(a−1)² ✓ (true for n ≥ n₀(a) since R ≥ 2^{−M_nn}/4 ≫ η_n). If (a−1)R/4 ≥ 2^{1−M_n} the supports are
  farther apart than every kernel range (15/8)2^{−M_ni} ⇒ T3 = 0 ✓. Otherwise R < 2^{3−M_n}/(a−1) ≤ ½ and |T3| ≤ 4n|O^a| ≤
  8n|w^a_−−w^a_+| ≤ 8n(8Rη_n)^{1/2} ≤ 16n(2aRη_n)^{1/2} ✓; normaliser μ₀(3B∩U_n) ≥ min(R,½) = R (R ≥ 2η_n) ✓;
  16n(2aη_n/R)^{1/2} ≤ 16n(8a)^{1/2}2^{−M_nn/2} ≤ 1 ✓.
* Huge balls (e.g. B_n itself, or radius ~ 1/η cutting the layers obliquely): T1, T2 are controlled by |D_a| alone and T3 = 0;
  so no |O|-dependence remains. This is exactly where R′ differs from a naive argument and it is correct.
* Totals: |P_ε(aB,B)|_n| ≤ (110 + 286 + 2(‖g'‖+1))μ₀(aB∩U_n) + μ₀(3B∩U_n) ≤ C_aμ₀(3aB∩U_n) (n ≥ n₀(a)), and ≤ 4nμ₀(B∩U_n) +
  O(μ₀(aB∩U_n)) for n < n₀(a) (Lemma 4.3(b)) ✓; blocks not met by B contribute 0 ✓; second half by symmetry ✓.

Robustness: open balls change C_σ only at endpoints; ¬(W3) uses strict inclusions ✓.

**Issues in §5.1 (R′):** none beyond those inherited from §6.2 (R-3: the sentence "Lemma 4.3 holds verbatim" should read
"Lemma 4.3(b),(c) hold verbatim"; R′ never uses 4.3(a)). **Verdict R′: VALID** (given Lemma R1, R2 and Lemma Q, which I
find valid, §3–§4).

## 3. Lemma Q (§6.1) and the upper bound

(to be completed)

## 4. Example R (§6.2)

(to be completed)

## 5. Numerics (evidence only)

* `code_audit2/lemmaQ_dp.py` (10 s): exact (floating-point) dynamic programme for E[Σ λ_iθ_{i−1}d_i] of the Lemma Q
  construction, via the reduction (½)d²√r Σ_{m} Σ_w q_m(w)[B1(w) − b(w)A0(w)], and an independent Monte Carlo of the raw sum.
  n = 1024: 0.015085 (MC 0.0179 ± 0.0027); n = 2048: 0.023193 (MC 0.0297 ± 0.0056); n = 4096: 0.032011. Claimed lower bound
  7·10^{−4}n^{1/4}: 0.00396, 0.00471, 0.00560. Upper bound 1 + ½(1+2√n)^{1/2}: 5.03, 5.78, 6.68. P(τ ≤ n) ≈ 1.2·10^{−4}
  (bound 2e^{−8} = 6.7·10^{−4}).

## 6. Verdicts

(to be completed)
