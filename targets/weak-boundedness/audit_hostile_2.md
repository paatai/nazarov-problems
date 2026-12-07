# Hostile audit 2 — target `weak-boundedness` (N036 / P030-Q2)

Object audited: `constructor_A.md`, version 4 (2026-12-07), **§5 (Example S′), §5.1 (Example R′), §6.1 (Lemma Q and the
upper bound), §6.2 (Example R)**, together with every ingredient of §0–§4 that these sections borrow. Conventions: `NOTE.md` §2
(version 1.1). A first hostile auditor covers §1–§4; I did not read that report (independence). Scratch code:
`code_audit2/` (evidence only).

Status of this file: final (08:30 UTC). §0–§7 were written before I read `AUDIT.md`; the coordinator's post-audit fixes
(commit of 08:19 UTC, appended at the end of `constructor_A.md`) touch §0, §2 and §8 only, not §5–§6, so they do not affect
this audit.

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

**Construction.** n ≥ 2^{10} ⇒ r = ⌊16√n⌋ ≤ n/2 (⇔ √n ≥ 32) and rd ≤ 1 ✓. τ = min{m : |W_m| ≥ 4√n}; |dW_{m∧τ}| < ¼ + d ⇒
θ_m ∈ (¼−d, ¾+d) ⊂ [0,1] ✓; θ_m − θ_{m−1} = d s_m 1{τ ≥ m}, {τ ≥ m} ∈ F_{m−1}, so d_m = d1{τ ≥ m} ≥ 0 is predictable ✓. X_i uses
s_{i−r},…,s_{i−1} ⇒ λ'_i is F_{i−1}-measurable; b_i is F_{i−1−r}-measurable and is a d_i-weighted average of λ'_i (d_i ≥ 0), so
|b_i| ≤ 1 and |λ_i| ≤ 1 ✓; E[λ_id_i | F_{i−1−r}] = ½(E[λ'_id_i|·] − b_iE[d_i|·]) = 0 ✓ (also where the denominator vanishes,
since then d_i = 0 a.s. on that atom).

**(a)** For i > l + r, i−1−r ≥ l and E_l[λ_id_i] = 0 by the tower property; the ≤ r remaining terms have |E_l[λ_id_i]| ≤ d ⇒
|E_lΣ_{i>l}λ_id_i| ≤ rd ≤ 1, on every atom, for every l ✓. (Partial tail sums Σ_{l<i<m} are then ≤ 2, as used in R2(i).)

**(b)** E[θ_{i−1−r}λ_id_i] = 0 (tower) ✓; on {τ ≥ i}: θ_{i−1}−θ_{i−1−r} = d(W_{i−1}−W_{i−1−r}) = d√rX_i ✓. So the sum is
½d²√r Σ_{i>r}(E[1{τ≥i}X_iclipX_i] − E[1{τ≥i}X_ib_i]) ✓. min(X²,|X|) ≥ X² − X⁴/4 (for |X| ≤ 1 trivial; for y = |X| > 1,
y⁴/4 − y² + y = y(y³/4 − y + 1) and y³/4 − y + 1 has minimum 1 − 4/(3√3) ≈ 0.23 > 0 at y = 2/√3) ✓; EX_i² = 1,
EX_i⁴ = 3 − 2/r ⇒ E[X_iclipX_i] ≥ ¼ ✓. E[1{τ<i}X_iclipX_i] ≤ E[1{τ<i}|X_i|] ≤ P(τ<i)^{1/2} ≤ p^{1/2} (Cauchy–Schwarz) ✓.
E[X_i | F_{i−1−r}] = 0 (X_i is independent of F_{i−1−r}) ⇒ E[1{τ≥i}X_i|F_{i−1−r}] = −E[1{τ<i}X_i|F_{i−1−r}] ⇒
|E[1{τ≥i}X_ib_i]| ≤ E[1{τ<i}|X_i|] ≤ p^{1/2} ✓. Maximal inequality: P(max_{m≤n}|W_m| ≥ λ) ≤ 2e^{−λ²/(2n)} (Doob for e^{tW_m},
t = λ/n), λ = 4√n ⇒ p ≤ 2e^{−8} = 6.709·10^{−4}, p^{1/2} = 0.02590 ≤ 0.026 ✓.
**Constant recomputed.** Sum ≥ ½·(1/(256n))·(16√n−1)^{1/2}·(n−r)·(¼ − 0.052) ≥ (0.099/512)(16√n−1)^{1/2} (n−r ≥ n/2). For
n ≥ 1024, (16√n−1)^{1/2} ≥ 4n^{1/4}(511/512)^{1/2} ≥ 3.996n^{1/4}, giving ≥ **7.73·10^{−4} n^{1/4} ≥ 7·10^{−4}n^{1/4}** ✓.
Exact evaluation (§5): 0.01509 at n = 1024 (bound 0.00396), 0.02319 at 2048, 0.03201 at 4096.

**Upper bound (optimality of n^{1/4} within the model).** Re-derived line by line: Abel summation and E[A_mΔθ_m] = 0 (A_m
predictable) give EΣθ_{m−1}ΔA_m = E[θ_nA_n] ✓; N_m = E_m[A_n], R_m = N_m − A_m, |R_m| ≤ 1 by (a) ✓; E[θ_nN_n] − θ_0N_0 =
E[(θ_n−θ_0)(N_n−N_0)] ≤ (Varθ_n)^{1/2}(E(N_n−N_0)²)^{1/2}, Varθ_n ≤ ¼ ✓; |θ_0N_0| ≤ |EA_n| = |R_0| ≤ 1 ✓; E[ΔN_mΔA_m] = 0 ✓;
E(N_n−N_0)² = ΣE[ΔA_mΔR_m] + ΣE(ΔR_m)² ✓; |ΔA_m| ≤ |d_m|, |ΔR_m| ≤ 2 ✓; R_n = 0 and E[R_{m−1}ΔR_m] = −E[R_{m−1}ΔA_m] give
ΣE(ΔR_m)² ≤ 2EΣ|d_m| (the text's "1 +" is harmless slack) ✓; EΣ|d_m| ≤ (nΣEd_m²)^{1/2} = (n Var θ_n)^{1/2} ≤ √n/2 ✓. Hence
|EΣλ_iθ_{i−1}d_i| ≤ 1 + ½(1+2√n)^{1/2} for every predictable λ_i ∈ [−1,1] and martingale θ ∈ [0,1] satisfying (a) ✓.
The sentence "any example of this type has ratio O((log 1/η)^{1/4})" is an informal extrapolation (the class "of this type" is
not defined; one would also need that (W2) forces (a) on all nodes, which is plausible from R1 + Lemma 4.3(c) but not written).
It is not used anywhere and is not part of the claimed results; it should be phrased as a remark.

**Verdict Lemma Q: VALID** (lower bound with constant 7·10^{−4}, and the upper bound inequality). Only cosmetic remark: tag the
"any example of this type" sentence as heuristic.

## 4. Example R (§6.2)

**Data, kernel, measure.** λ_i(t) = λ_i(s_1(t),…,s_{i−1}(t)) is constant on level-(i−1) nodes (dyadic intervals of length
2^{−(M(i−1)+2)} fix the digits b_1…b_{M(i−1)+2}, hence s_1…s_{i−1}; the dyadic structure of t and of frac(t) coincide) ✓.
Λ_i, |Λ_i'| ≤ 2‖ρ‖/w_i ≤ ‖ρ‖2^{Mi} ✓ (disjoint windows). Kernel: same disjointness of supports (Y_n = 10n² spaced ≥ 20n+10;
annuli disjoint since 2^{M_n} > 4) ⇒ smooth symmetric CZ, d = 1, constants uniform in n ✓. Growth ≤ 4r ✓. **Checked.**

**1D calculus.** The 1D form with amplitudes Λ_ic_i is the restriction of K to one layer ✓; Lemma 4.4/(4.1) transfer (the proof
bounds the kernel difference pointwise using |Λ_ic_i| ≤ 1 and integrates against the densities θ, 1−θ ≤ 1) ✓; Lemma 4.3(b),
(c) transfer, also with a [0,1]-weight on F in (c) ✓. **Lemma 4.3(a) does NOT transfer verbatim** (issue R-3): its proof
uses |∫_{J'}c_i| ≤ 2^{−Mi}/π, which fails for Λ_ic_i. It is never used for the Λ-kernel (R2(iii) proves the replacement
|B^ε(1_J,1_J)| ≤ 44|J|), so this is a misstatement, not a gap.

**Lemma R1.** Re-derived. Scales i ≤ l do not act in J ((5/8)2^{−Mi} > 2^{−(Ml+2)} = |J|) ✓. Good set: the w_i-condition
implies the window condition (w_i = 2^{3−Mi} > 2^{1−Mi}); #endpoints in J̄ ≤ 2|J|2^{M(i−1)+2}; each excludes ≤ 2w_i = 16·2^{−Mi};
|J\Good| ≤ 160·2^{−M}|J| ≤ 2^{8−M}|J| ✓. On Good: Λ_i = λ_i; θ_i*1_J = 2; θ_i*(θ1_J)(t) = 2θ_{i−1}(t) by Lemma 4.1 applied to
P(v) = θ(s_1(t),…,s_{i−1}(t), s_i(v),…,s_n(v)), which is 2^{−Mi}-periodic with mean θ_{i−1}(t) ✓. Step (3) of Lemma 4.2,
re-derived: frac(2^{Mi}t) = q/4 + W + 2^{−M}F'; the digits of W (positions Mi+3…M(i+1)) are beyond Ml+2, not block digits and
disjoint from F', hence uniform and independent of (block digits, F') under the uniform measure on J; the conditional mean
of c_i is a one-point-per-cell Riemann sum of 4∫_{q/4}^{(q+1)/4}cos 2πv dv = (2/π)s_i with error ≤ 2π2^{−M} ✓. E[s_iθ|F_{i−1}] =
d_i, E[s_i|F_{i−1}] = 0 ✓. Per-scale error (2^{11}+8π)2^{−M}|J| ≤ 2^{12−M}|J| ✓. Main terms (4/π)|J|E_J[λ_id_i] and
(8/π)|J|E_J[λ_iθ_{i−1}d_i] ✓ (confirmed to 2–5% by the toy computation, §5). Truncated version: at most one partially
truncated scale (scales separated by 2^M), bounded by 4|J| ✓; untruncated scales form an interval {l < i < m} ✓.

**Lemma R2.** (i) ✓ (8/π + ¼ + 4 = 6.80 ≤ 8). (ii) The decomposition into maximal nodes, the bound on level-l pieces
(≤ 2 parents per level, each containing an endpoint of J) and the sum Σ_P(l_P − l* + 1)|P| ≤ 2|J| + O(2^{−M})|J| are correct.
Cosmetic (issue R-4): to count only l_P − l* + 1 scales one needs |J| < 2^{−M(l*−1)−1} (true: an interval of length ≥ 2L
contains a dyadic interval of length L) together with "scale i acts only if (5/8)2^{−Mi} < |J|"; with the stated
|J| < 2^{−M(l*−1)} and "2^{−Mi} < 2|J|" the scale i = l*−1 is not excluded and the constant becomes ≈ 37 instead of 33.
Constants are immaterial downstream. (iii) ✓: integration by parts actually gives (2π2^{Mi})^{−1}(2 + TV), and the total
variation on the w_i-enlarged J' is ≤ 8|J|2^{M(i−1)} + 2 + 2^{7−M}; the stated (π2^{Mi})^{−1}(4 + 8|J|2^{M(i−1)}) dominates this.
Per scale 21.1·2^{−Mi} + 10.2·2^{−M}|J|; total ≤ 42.3|J| + 10.2n2^{−M}|J| ≤ 44|J| ✓.

**¬(W1).** Q_n ∩ supp μ₀ = inner layer of block n (strictly inside for open or closed Q_n) ✓; Φ_ε(Q_n) = B(θ,θ) for
ε < (5/8)2^{−M_nn} ✓; ≥ (8/π)·7·10^{−4}n^{1/4} − ¼ by R1 (J = I) and Q(b) ✓; μ₀(AQ_n) ≤ 1 for n > n(A) ✓. **Checked.**

**(W2)_a.** The case analysis (α) neither layer / (β) both layers / (γ) exactly one layer is exhaustive for every square (Q
"contains" a layer iff its vertical range contains that height; then Q ∩ layer = J × {height}) ✓. (β): 44|J| + 66|J_a| ✓.
(γ), ℓ ≥ 4η_n/(a−1): aQ extends (a−1)ℓ/2 ≥ 2η_n beyond Q on both sides vertically ⇒ contains both layers over J_a ✓;
33|J| + 66|J_a| (+44|J| for 1−θ) ✓. |J_a| ≤ μ₀(aQ∩U_n) ✓. Truncations: R2 and 4.3(c) hold for all ε ✓. So the proof gives
  |P_ε(aQ,Q)| = |P_ε(Q,aQ)| ≤ C_a μ₀(aQ)   for all squares Q and all ε > 0.

*Issue R-1 (minor, but the stated claim is false).* The text says "(W2)_a with A = 1". With A = 1 the first half of (W2)_a
requires |P_ε(aQ,Q)| ≤ Cμ(Q), which the proof does not give (its normaliser is μ₀(aQ)), and which is in fact **false** for this
example. Explicit failure: fix a ∈ (1,3) and block n; let Q be the closed unit square containing both layers of block n
with horizontal projection [½−δ, 3/2−δ], 0 < δ ≤ 2^{−M_nn}/100, and ε < (5/8)2^{−M_nn}. Then J = [½−δ,½], μ₀(Q) = δ,
J_a = [1−δ−a/2, ½], and P_ε(aQ,Q) = B(1_J,1_J) + Σ_{i≤n}β_i + O((‖g'‖+1)δ) with |B(1_J,1_J)| ≤ 44δ and
β_i = ∫_JΛ_ic_i(θ_i*1_{J_a\J}) + ∫_{J_a\J}Λ_ic_i(θ_i*1_J). For t ∈ J, (θ_i*1_{J_a\J})(t) = 1 exactly (θ_i vanishes on
|s| < (5/8)2^{−Mi} and J_a\J has length (a−1)/2 > 2^{1−M_n}). Near t = ½ every block digit pair of frac(t) is 11 (left of ½)
or 00 (right of ½), so s_1 = s_2 = … = +1 and Λ_i ≡ λ_i^* := λ_i(+,…,+) on [½ − 2^{1−Mi}, ½]. Then the second part of β_i is
λ_i^*·δ'·∫_0^∞cos(φ − 2πσ)g(σ)dσ = 0, because ∫e^{2πiσ}g(σ)dσ = ω̂(−1)∫_{3/4}^{7/4}e^{2πiσ}dσ = 0, and the first part is
λ_i^* sin(2π2^{M_ni}δ)/(2π2^{M_ni}) = λ_i^*δ(1 − O(10^{−3})) (c_i(½) = 1). In Lemma Q on the all-plus path, τ* = ⌈4√n⌉, and
for i > r + τ* one has E[d_i|F_{i−1−r}] = 0, so b_i := 0 and λ_i^* = ½; for r < i ≤ r+τ*, λ_i^* = (1 − b_i)/2 ≥ 0; for i ≤ r,
λ_i^* = 0. Hence P_ε(aQ,Q) ≥ δ[(n − 20√n − 1)/2·(1 − 10^{−3}) − 44 − ‖g'‖ − 1], so |P_ε(aQ,Q)|/μ₀(Q) ≳ n/2 → ∞ along blocks.
**Fix:** state (W2)_a with A = a: the first half then reads |P_ε(aQ,Q)| ≤ C_aμ(aQ) (proved), the second |P_ε(Q,aQ)| ≤
C_aμ(aQ) ≤ C_aμ(a·aQ). Since A is existential, the conclusion (W2)_a ⇏ (W1) is unaffected.

*Issue R-2 (minor gap).* Case (γ) with ℓ < 4η_n/(a−1) is only treated for n ≥ n₀(a) ("contribution 0"). For the finitely
many n < n₀(a) add: Lemma 4.3(b) and (4.1) give |P_ε(aQ,Q)|_n| ≤ 4n₀(a)μ₀(Q∩U_n) + 2(‖g'‖+1)μ₀(aQ∩U_n) ≤ C_aμ₀(aQ∩U_n).
(For n ≥ 2^{10}, 2^{−M_nn} ≤ 2^{−24576}, so n₀(a) = 2^{10} unless a−1 is astronomically small; the text's S′ and R′ sections
do include this line, §6.2 omits it.)

*Issue R-3 (misstatement).* See "1D calculus" above: replace "Lemma 4.3 holds verbatim" by "Lemma 4.3(b),(c) hold verbatim;
(a) is replaced by Lemma R2(iii)".

*Issue R-4 (cosmetic).* R2(ii) constant, see above.

**Verdict R: VALID WITH FIXES** (R-1: A = a instead of A = 1; R-2: one added line for n < n₀(a); R-3: one corrected
sentence; R-4 optional). All fixes are minor and fully specified; none changes the construction.

## 5. Numerics (evidence only)

* `code_audit2/lemmaQ_dp.py` (10 s): exact (floating-point) dynamic programme for E[Σ λ_iθ_{i−1}d_i] of the Lemma Q
  construction, via the reduction (½)d²√r Σ_{m} Σ_w q_m(w)[B1(w) − b(w)A0(w)], and an independent Monte Carlo of the raw sum.
  n = 1024: 0.015085 (MC 0.0179 ± 0.0027); n = 2048: 0.023193 (MC 0.0297 ± 0.0056); n = 4096: 0.032011. Claimed lower bound
  7·10^{−4}n^{1/4}: 0.00396, 0.00471, 0.00560. Upper bound 1 + ½(1+2√n)^{1/2}: 5.03, 5.78, 6.68. P(τ ≤ n) ≈ 1.2·10^{−4}
  (bound 2e^{−8} = 6.7·10^{−4}).
* `code_audit2/toy_R1.py` (14 s): Lemma R1 at toy size (M = 8, n = 2 scales, 2^{22}-point grid, an arbitrary two-step
  martingale, λ₁ constant, λ₂(s₁) smoothed exactly as Λ₂ = λ₂*ρ_{w₂}). J = I: B(1,θ) = 0.4733 vs predicted (4/π)E[Σλ_id_i] =
  0.4838; B(θ,θ) = 0.4534 vs (8/π)E[Σλ_iθ_{i−1}d_i] = 0.4641. Level-1 nodes: B(1_J,θ1_J)/|J| = 0.2718 / 0.1631 vs 0.2865 /
  0.1719 (s₁ = ±1), B(θ1_J,θ1_J)/|J| = 0.3805 / 0.0653 vs 0.4011 / 0.0688; scale 1 contributes exactly 0 inside level-1
  nodes. Agreement to 2–5% (boundary windows and Riemann error at M = 8); constants and signs of the main terms confirmed.
* `code_audit2/crossing_exact.py` (20 s): exact interval clipping (independent of the max/min formula) over 4·10^5 squares,
  one third with a corner near a layer point and one third near a layer end: max |C_+ΔC_−|/(4η) = 1.000000 (attained, never
  exceeded). Normaliser geometry (layer points over |t−t₀| ≤ ℓ/2 lie in 3Q when ℓ ≥ 4η): 0 failures in 1.2·10^6 tests.
* `code_audit2/lemma42_spot.py` (2 s): Lemma 4.2 main terms at k = 3, M = 5 (2^{21} grid), independent code: per-scale parts
  of B(1_I,χ_G): 0.3074, 0.3180, 0.3184 vs (2/π)P(S'_i = 0) = 0.3183; of B(χ_G,χ_G): 0.3074, 0.3180, 0.3191 vs 0.3183.
  (Evidence for the main terms S′ needs; the proof of Lemma 4.2 is auditor 1's.)
* `code_audit2/toy_A1.py` (4 s): mechanism of issue R-1 at toy size (same toy amplitudes, Λ₁(½) = 0.8, Λ₂(½) = 0.9):
  for J = [½−δ,½), E = [½−δ−¼, ½−δ) and δ = 2, 4, 8 grid cells, the two parts of the scale-i term of B(1_E,1_J) are
  part1/δ = 0.8000 / 0.8946, 0.8774, 0.8106 (scale 1 / scale 2) versus the predicted Λ_i(½)sin(2π2^{Mi}δ)/(2π2^{Mi}δ) =
  0.8000 / 0.8942, 0.8770, 0.8103, and part2/δ ≈ 10^{−14} (predicted 0, since ∫e^{2πiσ}g(σ)dσ = 0, numerically −2·10^{−17}).
  So each scale contributes ≈ δΛ_i(½) while μ(J) ≍ δ; in Example R this sums to ≈ nδ/2.

## 6. Verdicts

| Item | Verdict | Fixes required |
|------|---------|----------------|
| Example S′ (§5): (W1) [A = 3] ∧ (W2)_a [A = 3a] ∧ ¬(W3) ∧ ¬(W4)_a, every a > 1 | **VALID** | none (cosmetic: line spacing is 3/(√2η_5), not 3/η_5) |
| Example R′ (§5.1): (W4)_a [A = 3a] ∧ ¬(W3), every a > 1 | **VALID** | none of its own (inherits the wording fix R-3) |
| Lemma Q (§6.1): (a), (b) with 7·10^{−4}n^{1/4}; upper bound 1 + ½(1+2√n)^{1/2} under (a) | **VALID** | cosmetic: mark "any example of this type has ratio O((log 1/η)^{1/4})" as a heuristic remark |
| Example R (§6.2): (W2)_a ∧ ¬(W1), every a > 1 | **VALID WITH FIXES** | R-1, R-2, R-3 (below); R-4 optional |

Fixes for R (all minor, fully specified, none changes the construction):
* **R-1.** Replace "(W2)_a with A = 1" by "(W2)_a with A = a". The proof establishes |P_ε(aQ,Q)| = |P_ε(Q,aQ)| ≤ C_aμ₀(aQ),
  which is (W2)_a with A = a; with A = 1 the first half is false (explicit family in §4: |P_ε(aQ,Q)|/μ₀(Q) ≳ n/2).
* **R-2.** In case (γ), add for the finitely many blocks n < n₀(a) with ℓ < 4η_n/(a−1): |P_ε(aQ,Q)|_n| ≤
  4n₀(a)μ₀(Q∩U_n) + 2(‖g'‖+1)μ₀(aQ∩U_n) (Lemma 4.3(b) and (4.1)).
* **R-3.** Replace "Lemma 4.3 holds verbatim … since its proof only uses |Λ_ic_i| ≤ 1" by "Lemma 4.3(b),(c) hold verbatim
  (also with a [0,1]-weight on F in (c)); Lemma 4.3(a) is replaced by Lemma R2(iii)". (No proof uses 4.3(a) for the Λ-kernel.)
* **R-4 (optional).** In R2(ii) write |J| < 2^{−M(l*−1)−1} and "scale i acts only if (5/8)2^{−Mi} < |J|", or replace 33 by 37.

What I tried and found sound (beyond the line-by-line checks): cubes cutting the diagonal layers at every position including
corners and layer ends (exact clipping, 4·10^5 squares); balls of every radius, including radius ~1/η cutting the layers
obliquely (then T3 = 0 and T1, T2 depend only on |D_a|); all truncation regimes (untruncated / one partially truncated
scale / fully truncated, and the Lemma 4.4 truncation mismatch); open versus closed cubes and balls (all inclusions used in
the negative parts are strict; the positive parts only see endpoints); uniformity of A and C in k, n, ε, Q, B (all constants
are absolute or depend on a, ‖g'‖, ‖ζ'‖, ‖ρ‖ only); quantifiers of the negative parts (for every (A,C), one block and one
small ε violate the bound); CZ size and smoothness in both variables with constants uniform over blocks; growth for all
balls; Lemma Q's constant (recomputed 7.73·10^{−4}; exact values 3.8–5.7 times the bound for n = 2^{10}–2^{12}).

## 7. Overall statement

Established (in ℝ², d = 1, μ(B(x,r)) ≤ r, smooth symmetric CZ kernels, closed axis-parallel cubes, closed balls, every
a > 1, constructions independent of a):
1. **Example S′**: (W1) ∧ (W2)_a ∧ ¬(W3) ∧ ¬(W4)_a. Hence (W1)⇏(W3), (W1)⇏(W4), (W2)⇏(W3), (W2)⇏(W4). The negative half uses Lemma 4.2
   within its hypotheses; I checked its statement numerically and skimmed its proof without finding a problem, but its formal
   audit is auditor 1's.
2. **Example R′**: (W4)_a ∧ ¬(W3). Hence (W4)⇏(W3).
3. **Lemma Q** as stated (growth ≥ 7·10^{−4}n^{1/4}), and the matching upper bound O(n^{1/4}) for every martingale/amplitude
   pair satisfying (a) (optimality within the dyadic model; the extrapolation to "any example of this type" is heuristic).
4. **Example R** (after fix R-1, with A = a): (W2)_a ∧ ¬(W1). Hence (W2)⇏(W1).

Together with E1 and S (§3, §4; auditor 1's scope), these give all 12 non-trivial non-implications claimed in §0, provided
auditor 1 finds §3–§4 valid. No fatal error found in §5–§6. The only false statement found is the constant A = 1 in Example
R, which is immaterial because A is existential. Robustness: the constructions are insensitive to open/closed cubes and balls.
S′ depends on cubes being axis-parallel: with cubes of all orientations, (W1) would fail for S′ (a 45°-rotated square with one
face between the layers). This is not an error, because NOTE §2 fixes axis-parallel cubes. R′'s positive part concerns balls
only, so it is orientation-free; R's (W2)_a was checked for axis-parallel cubes, as NOTE §2 prescribes (I did not examine
rotated squares for R). E1 (not in my scope) is orientation-free, since its (W1), (W3) hold for all sets by antisymmetry.

## 8. Final adversarial pass

After the complete draft I re-derived Lemma R1 and Lemma R2 (i)–(iii) a second time directly from the text (Good set,
periodisation, step (3) of Lemma 4.2, maximal-node decomposition, integration by parts), re-checked every parameter against
its definition (M_k least ≥ 6 with 2^{M_k} ≥ 1200k, η_k = 2^{−2M_kk}; M_n least ≥ 12 with 2^{M_n} ≥ 2^{14}n, η_n = 2^{−2M_nn};
τ = min{m : |dW_m| ≥ ¼}), and checked that S′ uses Lemma 4.2 (l. 199) exactly in its untruncated regime with the same 1D
objects (I = [−½,½), G_k, M_k ≥ 12; block mass 1, no spine). No new issue. Two refinements: (i) issue R-4 only bites for
l* ≥ 2 (for l* = 1 there is no scale i = 0); (ii) the S′ (W1) inequality 48kη_k ≤ 192√2·k2^{−M_kk}·min(ℓ/2,½) is correct as
written in §1 because η_k = 2^{−2M_kk}. The R-1 mechanism was confirmed numerically (`toy_A1.py`, §5). The 12 non-implications
of §0 are covered as follows: E1 gives (W1)⇏(W2), (W1)⇏(W4), (W3)⇏(W2), (W3)⇏(W4); S gives (W3)⇏(W1), (W3)⇏(W2), (W4)⇏(W1), (W4)⇏(W2);
S′ gives (W1)⇏(W3), (W1)⇏(W4), (W2)⇏(W3), (W2)⇏(W4); R gives (W2)⇏(W1); R′ gives (W4)⇏(W3). Every ordered pair is covered.
