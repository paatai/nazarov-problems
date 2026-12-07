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

### 2. Verification of (E1)  [completed 2026-12-07, ~12:10 UTC]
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

### 3. Construction for (S)  [reconstructed ~12:30 UTC; verification in §4]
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

### 4. Verification of (S)  [completed ~12:40 UTC]
Notation: w_k(z) = M^kχ(M^k|z|), cos_k(s) = cos 2πM^ks, K_k = w_k(x−y)(cos_k x_1 + cos_k y_1), so
Λ_k(ν,ν') := ∫∫K_k dν(y)dν'(x) = ∫cos_k(x_1)(w_k∗ν)(x)dν'(x) + ∫cos_k(y_1)(w_k∗ν')(y)dν(y).
W_k(d) = ∫χ(√(v²+(M^kd)²))dv ≤ 2, Ŵ_k(d) = ∫χ(√(v²+(M^kd)²))cos 2πv dv, β_k = W_k + Ŵ_k.
Exact identities (substitution t = s + v/M^k, evenness): if x = (s,η) and ρ1_J sits on the line of height η' with
[s−M^{−k}, s+M^{−k}] ⊂ J, then ∫w_k(x−(t,η'))ρ dt = ρW_k(η−η') and ∫w_k(x−(t,η'))cos_k(t)ρ dt = ρŴ_k(η−η')cos_k(s).
**(a) Kernel.** K is symmetric and C^∞ on ℝ²×ℝ² (locally finite sum; each K^{(n)} is a finite sum). At most one
n-term is nonzero at (x,y). |K| ≤ Σ_{M^k≤1/|x−y|}2M^k ≤ (8/3)/|x−y|; since K^{(n)} = 0 for |x−y| > 1/4,
|∇φ_n||K^{(n)}| ≤ (16/3)/|x−y| ≤ (4/3)/|x−y|², so |∇_xK| + |∇_yK| ≤ (C_1 + 3)/|x−y|²; Hölder (α = 1) by the mean value
theorem as in §2(a).
**(b) Growth.** ℓ_0 gives ≤ r/2 to any disc; one piece gives ≤ 3·2r·c = r/2. A disc meeting pieces of indices ≤ m,
at least two, has r/2 ≥ S_m/4 ≥ Σ_{j≤m} μ(P_j) (μ(P_j) = 2cL_j = L_j/6), so μ(B) ≤ r/2 + r/2. Locally finite.
**(c) Locality.** supp φ_n contains, of supp μ, only piece n, and K = K^{(n)} on P_n×P_n. Hence
⟨T_εχ_S,χ_{S'}⟩ = Σ_n Λ^n_ε(S,S'), Λ^n_ε = ∫_{S'∩P_n}∫_{S∩P_n}1_{|x−y|>ε}K^{(n)}dμdμ; the ballast never interacts.
**(d) Truncation lemma.** For |ν|,|ν'| ≤ μ|_{P_n}: K_k1_{|x−y|>ε} ≡ 0 if M^{−k} < ε, and for M^{−k} ≥ ε,
|∫∫1_{|x−y|≤ε}K_k dνdν'| ≤ 2M^kε|ν|(ℝ²). So |Λ_ε(ν,ν') − Σ_{k∈𝒦_ε}Λ_k(ν,ν')| ≤ (8/3)|ν|(ℝ²), 𝒦_ε = {k ≤ n: M^{−k} ≥ ε}.
All bounds below are per-scale absolute bounds, hence uniform over subsets 𝒦 of scales.
**(e) Crude bound.** Σ_k|K_k(x,y)| ≤ (8/3)min(1/|x−y|, 1/(4h)) (k ≤ n, M^n = 1/(4h)); with growth ≤ r and dyadic
annuli: sup_x ∫_{|x−y|≤2R}Σ_k|K_k(x,y)|dμ(y) ≤ Γ(R) := (8/3)(3 + 2log₂⁺(R/h)).
**(f) (W1) false (dichotomy).** Let Φ(g) be the self-interaction of a density g placed on one horizontal line (the same
for every line, as K^{(n)} depends on x_1, y_1, |x−y| only), and X_{ij} the cross interaction of c1_I on L_i with f1_I
on L_j. Bilinearity: self(ν_{Q12}) = Φ(c1_I) + 2X_{12} + Φ(f1_I),  self(ν_{Q3}) = Φ(c1_I) − 2X_{33} + Φ(f1_I), so
  self(ν_{Q12}) − self(ν_{Q3}) = 2(X_{12} + X_{33}).
By the exact identities, X_{ij} = cΣ_k β_k(Δη_{ij})∫_I f cos_k + O(c²) (boundary layers: Σ_k O(c²M^{−k})).
With f = c1_{G_n}: Σ_kβ_k(2h)∫_I f cos_k = c∫_0^1 (S_n)_+, and Σ_kβ_k(0)∫_I f cos_k ≥ c∫(S_n)_+ − cΣ_k|β_k(0)−β_k(2h)|,
where |β_k(0)−β_k(2h)| ≤ 8‖χ'‖_∞(M^{k}2h)² for k ≤ n−1 (χ(√(v²+b²)) − χ(|v|) vanishes unless |v| ≥ 1/4, and then is
≤ ‖χ'‖2b²) and ≤ 8 for k = n; so the sum is O(1). Hence the difference ≥ 4c²∫(S_n)_+ − O(1). As in §2(d)
(M = 4 lacunary moments; β_k(2h) ≥ ∫_{|v|≤1/4}(1+cos2πv)dv = 1/2 + 1/π for k ≤ n−1):
∫(S_n)_+ ≥ σ_n/(2√3), σ_n ≥ (1/2+1/π)√((n−1)/2). So one of Q_{12}, Q_3 has |⟨T_0χ_Q,χ_Q⟩| ≥ 2c²∫(S_n)_+ − O(1) → ∞;
K^{(n)} is bounded, so the same holds for T_ε with ε small (dominated convergence). For n with L_n ≥ A + 2 (A·Q misses
ℓ_0 and other pieces) μ(AQ) ≤ 6cA·1 ≤ A. So (W1) fails for every A, C.
**(g) (W2)_a false.** Take Q = Q_{12}; for n ≥ n_0(a), aQ ⊃ all three lines over I_a = [(1−a)/2,(1+a)/2] and nothing else.
Write ν_{aQ} = U + D, U = c1_{I_a}⊗(δ_{−h}+δ_{3h}), D = f1_{I_a}⊗(δ_h − δ_{3h}) (dipole). For M^{−k} ≤ (a−1)/2 the exact
identities give Λ_k(ν_Q,U) = 2cβ_k(2h)∫_I f cos_k (the L_1 terms vanish: ∫_0^1cos_k = 0); the finitely many k with
M^{−k} > (a−1)/2 contribute O_a(1). Dipole: |K_k((s,h),y) − K_k((s,3h),y)| ≤ 4h‖χ'‖M^{2k}, supported in
y ∈ B((s,2h), 2M^{−k}), so |Λ_k(ν,D)| ≤ 8c‖χ'‖hM^k|I_a| and Σ_{k≤n} ≤ (8/3)c‖χ'‖|I_a| (hM^n = 1/4). Hence
  ⟨T_0χ_{aQ},χ_Q⟩ = 2c²∫_0^1(S_n)_+ + O_a(1) → ∞, while μ(AQ) ≤ A. (W2)_a fails.
**(h) (W3) true** (A = 9). Disc B of radius R. If B meets ≥ 2 pieces (max index m): R ≥ S_m/2, the crude bound gives
|⟨T_εχ_B,χ_B⟩| ≤ Σ_{j≤m}μ(P_j)Γ_j ≤ Σ_{j≤m}(L_j/6)·14j ≤ 2.4mΣ_{j≤m}L_j ≤ 1.2R (Γ_j = (8/3)(4j+1) ≤ 14j is the crude
bound over the kernel range 1/4), and μ(AB) ≥ 3.8R (A·B contains a chord of ℓ_0 of length ≥ 15R).
So assume B meets only piece n. Cut: J_i = {s ∈ [X,X+L] : (s−x_0)² + (height_i − y_0)² ≤ R²}, concentric hence nested;
J := ∩J_i. Split ν_B = ν_U + ν_E, ν_U = three lines over J, ν_E on ≤ 2 lines over the rest, of total length
E ≤ 4(ρ_max − ρ_min) ≤ 4√(ρ_max² − ρ_min²) ≤ 4√(4h(2R+4h)) (ρ_i = half-lengths; heights differ by ≤ 4h).
• Uniform part: ν_U = U_J + D_J as in (g). |Λ_k(U_J,U_J)| ≤ c²min(75M^{−k}, 8M^k|J|²) (constant potential on the
  interior, |∫cos_k| ≤ 1/(πM^k), boundary layer O(M^{−k})), so Σ_k ≤ 111c²|J|; dipole terms ≤ (8/3)c‖χ'‖|J| each.
• Ends: |Λ(ν_B,ν_B) − Λ(ν_U,ν_U)| ≤ 2cEΓ(R).
• R ≥ h: 2cEΓ(R) ≤ C R·√(h/R)(3 + 2log₂(R/h)) ≤ C'R, and |J| ≤ μ(B)/(2c). Lower bound μ(AB) ≥ max(μ(B), R/12):
  pick p ∈ B ∩ P_n, B(p,8R) ⊂ AB; if R ≤ L_n it contains L_1 over a segment of length ≥ min(4R, L_n) ≥ R
  (8R ≥ 8h > vertical offsets); if R ≥ L_n it contains a chord of ℓ_0 of length ≥ 4R (dist(p,ℓ_0) ≤ 2R).
• R < h: |Λ| ≤ μ(B)Γ(h) = 8μ(B).
With (d): |⟨T_εχ_B,χ_B⟩| ≤ C μ(AB) for all ε, B.
**(i) (W4)_a true** (A = 9, C = C(a)). By symmetry of K, ⟨T_εχ_B,χ_{aB}⟩ = ⟨T_εχ_{aB},χ_B⟩, and μ(AB) ≤ μ(A·aB),
so one bound suffices. Multi-piece case as in (h). Single piece: ν_B = ν_U + ν_E, ν_{aB} = ν'_U + ν'_E, J ⊂ J'.
Ends: ≤ cEΓ(aR) + cE'Γ(aR) ≤ C_aR for R ≥ h (E' ≤ 4√(24haR)). Dipoles ≤ C(|J| + |J'|) ≤ C(1+a)R.
Uniform: |Λ_k(U_J,U_{J'})| ≤ c²min(54M^{−k}, 16|J|, 8M^k|J||J'|), so Σ_k ≤ c²|J|(99 + 16 log_M(|J'|/|J|)) ≤ 115c²|J'|
(x(1+log(1/x)) ≤ 1). R < h: crude bound μ(B)Γ((a+1)R/2) ≤ μ(B)(8/3)(3 + 2log₂(a+1)). Together with μ(AB) ≥ R/12
(R ≥ h) this gives (W4)_a.
**Verdict for (S): VALID (reconstructed).**

### 5. Numerical sanity checks [numerical; evidence only]  (`code_blind1b/check.py`, run ~12:46 UTC)
- Exact line identities (both signs, k = 1..3, h ∈ {10⁻³, 10⁻²}): max |lhs − rhs| = 2.5·10⁻¹¹ (adaptive quadrature).
- Lacunary moments (M = 4, random coefficients, 2²⁰-point grid): ∫S² = σ² (ratio 1.000000), ∫S⁴ equals
  (3/4)(Σa²)² − (3/8)Σa⁴ to 12 digits, ∫|S| = 1.40·σ/√3.
- (E1), with the overall factor 1/16 removed: 16J_n = 0.763, 0.919, 1.049 for n = 3, 4, 5, against ∫(S_n)_+ = 0.809, 0.960,
  1.085 and ∫|E| ≈ 0.129 (the bound 16J_n ≥ ∫(S_n)_+ − ∫|E| holds; growth ≈ √n as predicted).
- (S), with c = 1: self(ν_{Q12}) = 1.59, 1.87 and self(ν_{Q3}) = −0.57, −0.67 for n = 3, 4; their difference is 2.16, 2.54 against
  4∫S_+ = 2.26, 2.64; the (W2)_a pairing (a = 2) is 1.31, 1.48 against 2∫S_+ = 1.13, 1.32; a single constant line has
  self-interaction −0.03 (bounded, as it should be). So in this model it is Q_{12} that is the bad square.

## Final verdicts (level 1)
Comparison with the target's written proof was **not** performed: the blindness rule of this task forbids opening any
other file of `targets/weak-boundedness/`. The verdicts below rate the claims through this independent reconstruction.
- **(E1): VALID (reconstructed).** Antisymmetric kernel K = Σ_{k≥1} 4^kχ(4^k|x−y|)(cos 2π4^kx_1 − cos 2π4^ky_1).
  The measure is a sequence of far-apart pieces. Each piece is an outside line at height +h_n with constant density 1/4,
  and an inside line at height −h_n with density (1/4)·1_{S_n>0}, where S_n is the lacunary sum of the exact Fourier
  coefficients of the cross-line potential. Then ⟨T_εχ_{aQ},χ_Q⟩ (and the same for discs of radius ≈ 1/(8h_n)) equals
  (1/16)∫(S_n)_+ − O(1) ≳ √n, while μ(AQ) ≤ 1/2. (W1) and (W3) hold trivially by antisymmetry. One (μ, K) serves every a > 1.
- **(S): VALID (reconstructed).** Symmetric localized kernel Σ_n φ_n(x)φ_n(y)Σ_{k≤n}4^kχ(4^k|x−y|)(cos 2π4^kx_1 + cos 2π4^ky_1).
  Each piece has three lines with densities c, c·1_G, c·1_{G^c} (G = {S_n > 0}), and an infinite ballast line with
  density 1/4 lies far below. (W1) fails by a dichotomy between the squares cutting L_1∪L_2 and L_3, whose
  self-interactions differ by ≈ 4c²∫(S_n)_+. (W2)_a fails through Q_{12}. (W3) and (W4)_a hold because a disc cut is
  "uniform over the common interval + ends of length ≲ √(hR)", the ends cost ≲ √(hR)·log(R/h) ≲ R, and μ(AB) ≳ R
  (from the piece when R ≤ L_n, from the ballast when R ≥ L_n). Truncations are handled uniformly in ε by an O(μ(B))
  truncation lemma.
- Gaps found: none. Weak points to double-check by an auditor: the boundary-layer constants in §4(h)–(i) (only their
  finiteness matters), and the choice A = 9 used in the lower bound μ(AB) ≥ R/12.
Time used: about 1 h 35 min (11:15–12:50 UTC), well inside the 2.5 h box.
