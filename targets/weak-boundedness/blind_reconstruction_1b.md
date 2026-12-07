# Blind reconstruction 1b (level 1)

Referee role: independent blind reconstructor, **level 1** (only the original hypotheses and the claimed conclusions were given;
no lemma statements, no proofs). Files read: `targets/ROLES.md`, `problems/N036-*/problem.tex`. No other file of this target was
opened. Scratch code: `targets/weak-boundedness/code_blind1b/`.

Started: 2026-12-07 11:15 UTC. Time box: 2.5 h.

## Setting (as given)
μ a positive locally finite Borel measure on ℝ² with μ(B(x,r)) ≤ r for all closed discs (dimension d = 1).
K a Calderón–Zygmund kernel of dimension 1: |K(x,y)| ≤ C|x−y|^{−1}, and for some α > 0,
|K(x,y) − K(x',y)| + |K(y,x) − K(y,x')| ≤ C |x−x'|^α / |x−y|^{1+α} whenever |x−y| ≥ 2|x−x'|.
T_ε f(x) = ∫_{|x−y|>ε} K(x,y) f(y) dμ(y);  ⟨T_εχ_E, χ_F⟩ = ∫_F ∫_E 1_{|x−y|>ε} K(x,y) dμ(y) dμ(x).
Cubes = closed axis-parallel squares, balls = closed discs, dilates concentric. Fix a > 1.
Each condition: ∃ A ≥ 1, C < ∞ such that for every ε > 0 and every square Q (resp. disc B):
- (W1) |⟨T_εχ_Q, χ_Q⟩| ≤ C μ(AQ);
- (W2)_a |⟨T_εχ_{aQ}, χ_Q⟩| ≤ C μ(AQ) and |⟨T_εχ_Q, χ_{aQ}⟩| ≤ C μ(A·aQ);
- (W3), (W4)_a: the same with discs B in place of squares Q.

## Claims to reconstruct
- **(E1)** For every a > 1 there are μ and a smooth ANTISYMMETRIC kernel (K(y,x) = −K(x,y)) with (W1) and (W3) true but
  (W2)_a and (W4)_a false. (Antisymmetry gives ⟨T_εχ_E, χ_E⟩ = 0, so (W1), (W3) are automatic.)
- **(S)** For every a > 1 there are μ and a smooth SYMMETRIC kernel with (W3) and (W4)_a true but (W1) and (W2)_a false.

## Work log
(constructions and verifications are recorded below as they are completed)

### 0. Preliminary observations (heuristics that guided the constructions; not used in proofs)
- For an antisymmetric K, ⟨T_εχ_{aQ},χ_Q⟩ = ∫_Q∫_{aQ\Q} 1_{|x−y|>ε}K dμdμ (the Q×Q part vanishes). Since |K| ≲ 1/|x−y|,
  a large value needs μ-mass on both sides of ∂Q, close to ∂Q, at many scales; locally this is a "two parallel lines"
  picture (inside line just below a side, outside line just above).
- Swap obstruction: two parallel lines with the outside density equal to the inside density give nothing for any smooth
  antisymmetric K (smoothness in each variable + antisymmetry force K(x,y) ≈ −K(x,y) on such pairs). So the inside density
  must be a genuinely varying function f; the gain is of martingale/square-function type (≈ √(number of scales)), which
  is enough because the negation only needs ratios → ∞.

### 1. Construction for (E1)  [reconstructed; verification in §2]
Fix M = 4, χ ∈ C^∞([0,∞)), 0 ≤ χ ≤ 1, χ = 1 on [0,1/2], χ = 0 on [1,∞) (so χ(|·|) is C^∞ on ℝ²).
**Kernel** (one kernel for all a > 1):
  K(x,y) = Σ_{k≥1} K_k(x,y),   K_k(x,y) = M^k χ(M^k|x−y|) (cos(2πM^k x_1) − cos(2πM^k y_1)).
**Measure**: μ = Σ_{n≥2} μ_n, μ_n = translate by z_n = (p_n, 0), p_n ∈ ℤ, of
  ν_n = (1/4)·1_{G_n}(s) ds ⊗ δ_{−h_n}  +  (1/4)·1_{[0,1]}(s) ds ⊗ δ_{+h_n},   h_n = M^{−n}/4,
  G_n = {s ∈ [0,1] : S_n(s) > 0},  S_n(s) = Σ_{k=1}^{n} a_k cos(2πM^k s),
  a_k = c_k(h_n) := ∫_ℝ χ(√(v² + (2h_nM^k)²)) (1 − cos 2πv) dv.
  Positions: integers p_n growing so fast that dist(piece n, other pieces) ≥ n/h_n.
**Bad square / bad disc** for piece n: Q_n = z_n + [0,1]×[−1,0];  B_n = disc centred z_n + (1/2, −R_n) with
  R_n = (1/4 + h_n²)/(2h_n) + 1.

### 2. Verification of (E1)  [completed 2026-12-07, ~12:00 UTC]
**(a) Kernel.** Each K_k is C^∞ on ℝ²×ℝ², K_k(y,x) = −K_k(x,y), and K_k(x,y) = 0 unless |x−y| ≤ M^{−k}. Hence off the
diagonal the sum is locally finite (on {|x−y| > δ} only k ≤ log_M(1/δ) occur), K is C^∞ off the diagonal, antisymmetric,
and K = 0 for |x−y| > 1/4. Bounds: |K_k| ≤ 2M^k, |∇_xK_k| + |∇_yK_k| ≤ 2M^{2k}(2‖χ'‖_∞ + 2π). Summing over M^k ≤ 1/|x−y|:
|K(x,y)| ≤ (8/3)|x−y|^{−1},  |∇_xK| + |∇_yK| ≤ C_1|x−y|^{−2} (C_1 = (32/15)(2‖χ'‖_∞+2π)).
If |x−y| ≥ 2|x−x'|, the segment [x,x'] stays at distance ≥ |x−y|/2 from y, so by the mean value theorem
|K(x,y)−K(x',y)| + |K(y,x)−K(y,x')| ≤ 8C_1|x−x'|/|x−y|²: the CZ smoothness condition with α = 1.
**(b) Growth.** A closed disc of radius r meets a horizontal line in a segment of length ≤ 2r, and ν_n has density ≤ 1/4
on two lines, so ν_n(B(x,r)) ≤ r. Each piece has mass ≤ 1/2. If a disc meets two pieces and m is the largest index met,
then 2r ≥ m/h_m = 4mM^m, so μ(B) ≤ m/2 ≤ r. μ is locally finite (bounded sets meet finitely many pieces). Placement:
p_n ≥ p_{n−1} + 2 + n/h_n gives dist(piece m, piece n) ≥ max(m/h_m, n/h_n).
**(c) (W1), (W3) true.** For bounded E and ε > 0, ∫_E∫_E 1_{|x−y|>ε}|K| dμdμ ≤ (8/3)ε^{−1}μ(E)² < ∞, so by Fubini and
antisymmetry ⟨T_εχ_E,χ_E⟩ = 0 for every square and every disc: (W1), (W3) hold with A = 1, C = 0 (any C).
**(d) (W2)_a false.** Fix a > 1, A ≥ 1, C. Take n large with h_n ≤ (a−1)/2 and n/h_n ≥ 4Aa + 4 (so A·aQ_n meets no other
piece). Then μ|_{Q_n} = inside-line part (density (1/4)1_{G_n}, height −h_n) and μ|_{aQ_n∖Q_n} = outside-line part
(density 1/4 on [0,1], height +h_n). Integer translations do not change K (M^k p_n ∈ ℤ). For 0 < ε < 2h_n (all
cross pairs have |x−y| ≥ 2h_n > ε):
  ⟨T_εχ_{aQ_n},χ_{Q_n}⟩ = ⟨T_εχ_{Q_n},χ_{Q_n}⟩ + J_n = J_n,  J_n = (1/16)∫_{G_n}∫_0^1 k_×(s,t) dt ds,
  k_×(s,t) := K((s,−h_n),(t,h_n)) = Σ_{k=1}^{n} K_k(...)  (k ≥ n+1 vanish: M^{n+1}·2h_n = M/2 > 1).
Key identity (substitute t = s + v/M^k; the sin-part is odd in v):
  ∫_ℝ M^kχ(M^k√((s−t)²+4h²)) (cos 2πM^ks − cos 2πM^kt) dt = c_k(h) cos(2πM^k s).
So ∫_0^1 k_×(s,t)dt = S_n(s) − E(s), E(s) = Σ_{k≤n}∫_{ℝ∖[0,1]}K_k dt; E(s) gets a k-term only if dist(s,{0,1}) < M^{−k},
and that term is ≤ 2∫M^kχ(M^k|u|)du ≤ 4; hence ∫_0^1|E| ≤ Σ_k 8M^{−k} ≤ 8/3. Therefore
  J_n ≥ (1/16)[∫_0^1 (S_n)_+ − 8/3] = (1/16)[(1/2)∫_0^1|S_n| − 8/3]   (∫_0^1 S_n = 0 since M^k ∈ ℤ).
Lacunary moments (M = 4): Σ_{i≤4} η_i M^{k_i} = 0 (η_i = ±1) only for two cancelling pairs (look at the largest exponent:
its signed multiplicity q must vanish, as |qM^m| ≥ M^m > 3M^{m−1}). So the moments of S_n coincide with those of
Σ a_k cos θ_k with independent uniform phases: ∫S_n² = σ² := Σa_k²/2 and ∫S_n⁴ = (3/4)(Σa_k²)² − (3/8)Σa_k⁴ ≤ 3σ⁴.
Hölder (∫S² ≤ (∫|S|)^{2/3}(∫S⁴)^{1/3}) gives ∫|S_n| ≥ σ/√3.
Lower bound on a_k: χ ≥ 0, 1 − cos ≥ 0, and for |v| ≤ 1/4, 2h_nM^k ≤ √3/4 one has √(v²+(2h_nM^k)²) ≤ 1/2, so
a_k ≥ c_0 := ∫_{−1/4}^{1/4}(1 − cos 2πv)dv = 1/2 − 1/π ≈ 0.18 whenever 2h_nM^k = M^{k−n}/2 ≤ √3/4, i.e. for k ≤ n−1.
Hence σ ≥ c_0√((n−1)/2) and J_n ≥ (1/16)[c_0√((n−1)/2)/(2√3) − 8/3] → ∞, while μ(AQ_n) ≤ μ_n(ℝ²) ≤ 1/2.
So for n large, |⟨T_εχ_{aQ_n},χ_{Q_n}⟩| > Cμ(AQ_n): (W2)_a fails for every A, C.  (Constants are poor — the bound
becomes nontrivial around n ≈ 5·10³ — but only divergence matters.)
**(e) (W4)_a false.** For (s,−h_n): (s−1/2)² + (R_n−h_n)² ≤ R_n² ⇔ (s−1/2)² ≤ 2R_nh_n − h_n², true as 2R_nh_n ≥ 1/4 + h_n².
For (t,h_n): distance to the centre ≥ R_n + h_n > R_n, so not in B_n; and 1/4 + (R_n+h_n)² ≤ a²R_n² for n ≥ n_0(a)
(R_n → ∞), so the outside part lies in aB_n. A·aB_n has radius ≤ Aa(1/(8h_n) + 2); it meets no other piece once
n/h_n ≥ 2Aa(1/(8h_n)+2) + 4. Then ⟨T_εχ_{aB_n},χ_{B_n}⟩ = J_n exactly as in (d) and μ(AB_n) ≤ 1/2. So (W4)_a fails.
**(f) Uniformity in a.** The same (μ, K) works for every a > 1 simultaneously (only n_0 depends on a).
**Verdict for (E1): VALID (reconstructed).** Remaining caveat: none found; the proof uses only Fubini, the mean value
theorem, an exact Fourier identity and the lacunary 4th-moment count.

### 3. Construction for (S)  [reconstructed ~12:45 UTC; verification in §4]
Heuristic: on a horizontal strip, a square of side ≫ h cuts a *contiguous block of lines over one common interval*,
exactly like a half-plane; a disc can imitate this only with a mismatch m between the cut intervals costing radius
R ≳ m²/h. So make the bad configuration a half-plane-type cut and make huge discs cheap by a "ballast" line.
Same M = 4, χ as in §1; c := 1/12.
**Pieces.** For n ≥ 2: h_n = M^{−n}/4, L_n ∈ ℤ large (L_n ≥ n), X_n ∈ ℤ; three horizontal lines over s ∈ [X_n, X_n+L_n]
at heights L_n + η, η ∈ {−h_n, h_n, 3h_n}, called L_1, L_2, L_3, with densities (w.r.t. ds)
  ρ_1 = c,  ρ_2 = f_n := c·1_{G_n}(s),  ρ_3 = c − f_n,
  G_n = {s : S_n(s) > 0} (1-periodic),  S_n(s) = Σ_{k=1}^{n} β_k cos(2πM^k s),
  β_k = β_k(2h_n),  β_k(d) := ∫_ℝ χ(√(v² + (M^k d)²)) (1 + cos 2πv) dv.
**Ballast.** ℓ_0 = ℝ×{0} with density 1/4. Pieces are placed far apart horizontally (separation S_m between piece m
and all pieces of smaller index with S_m ≥ 4m Σ_{j≤m} L_j + 100).
**Kernel (symmetric).** K^{(n)}(x,y) = Σ_{k=1}^{n} M^k χ(M^k|x−y|) (cos 2πM^k x_1 + cos 2πM^k y_1);
  K(x,y) = Σ_n φ_n(x) φ_n(y) K^{(n)}(x,y), with φ_n ∈ C^∞, 0 ≤ φ_n ≤ 1, φ_n = 1 on the 1-neighbourhood of piece n,
  supp φ_n in its 2-neighbourhood, |∇φ_n| ≤ 2 (supports pairwise disjoint and disjoint from ℓ_0 since L_n ≥ 3).
**Bad squares** (coordinates relative to the base point (X_n + ⌊L_n/2⌋, L_n), an integer shift in x_1):
  Q_{12} = [0,1]×[2h−1, 2h] (cuts L_1 ∪ L_2 over I = [0,1]),  Q_3 = [0,1]×[2h, 1+2h] (cuts L_3 alone over I).
