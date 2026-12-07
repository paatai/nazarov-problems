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

- Step 0 (started): file created; reading NTV source for the definitions of the list.
