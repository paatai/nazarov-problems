# Blind reconstruction B — level 1

Role: independent referee (blind reconstructor), **level 1** (only hypotheses and claimed conclusion given).
Blindness: no other file of this target folder, no STATE/PROGRESS, no git history about this target was read.
Sources allowed and used: `problems/N004-*/problem.tex`, `data/src/P011/main.tex` (source TeX of NTV), literature.

## Setting
- 𝒟 = dyadic intervals of ℝ; I± the halves; ⟨f⟩_I = |I|^{-1}∫_I f; v, w locally integrable, positive a.e.
- Δ_I f = ⟨f⟩_{I−} − ⟨f⟩_{I+}; p_I = Δ_I v/⟨v⟩_I, q_I = Δ_I w/⟨w⟩_I; w(E) = ∫_E w; p > 2, p' = p/(p−1).
- (B1) ⟨v⟩_J⟨w⟩_J^{p−1} ≤ C_{B1} for all J ∈ 𝒟;
- (B3) ∫_J (Σ_{I⊆J} |Δ_I v|² χ_I)^{p'/2} w ≤ C_{B3} v(J) for all J;
- (B5) ∫_J (Σ_{I⊆J} |p_I q_I| ⟨v⟩_I χ_I)^{p'} w ≤ C_{B5} v(J) for all J.
- Quadratic A_p constant [w,v]_{p,p}: best constant in
  ‖(Σ_Q (a_Q⟨w⟩_Q)² χ_Q)^{1/2}‖_{L^p(v)} ≤ [w,v]_{p,p} ‖(Σ_Q a_Q² χ_Q)^{1/2}‖_{L^p(w)}
  over all finitely supported a = (a_Q) ≥ 0.

## Claim to reconstruct (level 1)
For p > 2: [w,v]_{p,p} ≤ Φ_p(C_{B1}, C_{B3}, C_{B5}) for an explicit function Φ_p (finite whenever the three
constants are finite). In particular the copied list of Nazarov–Treil–Volberg implies the quadratic A_p condition.

## Log of steps
(Steps are appended below as they are completed.)

- Step 0 (done): file created; read `problem.tex` (N004) and the NTV source for the list (B1, B3, B5 are the joint A_p,
  the v-square-function testing and the T_0 testing on the adjoint side).
- Step 1 (done, on paper): proposed route, four links:
  (A) duality: [w,v]_{p,p}^2 ≤ ‖M_{(w)}(·v)‖_{L^s(v)→L^s(w)}, s = p/(p−2), where M_{(w)}g = sup_Q ⟨w⟩_Q⟨g⟩_Q χ_Q;
  (B) Sawyer-type testing theorem for M_{(w)}(·v) (proof by level sets + Carleson embedding);
  (C) the maximal testing (T) ∫_R (sup_{Q⊆R}⟨w⟩_Q⟨v⟩_Qχ_Q)^s w ≤ C_T v(R) follows from (B1) and the maximal
      testing (MT) ∫_J (M^J v)^{p'} w ≤ C_MT v(J);
  (D) (MT) follows from (B1),(B3),(B5) by the Doob decomposition, under the probability w dx/w(J), of the Lebesgue
      martingale X_n of v: the drift on I is ⟨v⟩_I p_I q_I/4 (controlled by B5), the martingale increments are bounded by
      |Δ_I v| (controlled by B3, via Doob + Burkholder in L^{p'}), and X_0 = ⟨v⟩_J (controlled by B1).
  Tentative constant: [w,v]_{p,p} ≤ √p (C_B1^{1/p} + p(p−1) C_B3^{1/p'} + C_B5^{1/p'}/4).
- Step 2 (done) [numerical, evidence only]: sanity check of each link on dyadic trees of depth 7–10 (code in /tmp, not in
  the repo), p ∈ {2.5, 3, 4, 6}, 12 weight families (independent / correlated multiplicative cascades, near one-weight pairs,
  i.i.d. log-normal, power weights) plus a "spike" family (v ≈ unit point mass at 0, w = x^{1/(p−1)}).
  Results: every ratio predicted to be ≤ 1 was ≤ 1 (link D: ≤ 0.15; link C: ≤ 1, equality when both sides are attained
  on one leaf; links A+B: lower bound of [w,v]^2 found by L-BFGS ≤ p·C_T^{(p−2)/p}; final: √(lower bound) ≤ 0.21·√p·Λ).
  The Doob-decomposition identities (drift = ⟨v⟩_I p_I q_I/4, E^P[dM|F]=0, |dM| ≤ |Δ_I v|) hold to 2e−16.
  Spike family, p = 3, depth n = 4…10: C_B1 = 0.5 fixed, C_B3, C_B5, C_MT, C_T grow linearly in n, the optimized lower bound
  of [w,v]^2 grows (0.78 → 0.90), and stays inside the predicted window [(2/p)C_T^{1/s}, p C_T^{1/s}].
- Step 3 (in progress): writing the full proof with constants (below).
