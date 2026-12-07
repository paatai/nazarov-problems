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
