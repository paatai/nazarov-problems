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
