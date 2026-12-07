# Blind reconstruction C — level 1

Role: independent referee (BLIND RECONSTRUCTOR, level 1). Started 2026-12-07 12:30 UTC.
Blindness: no file of `targets/haar-lp-two-weight/` other than this one (and my own scratch folder `code_blindC/`) was opened,
listed or grepped; `STATE.md`, `PROGRESS.md` and git history of this target were not read. Sources allowed: `targets/ROLES.md`,
`problems/N004-*/problem.tex`, `data/src/P011/`, the literature.

## Setting (as given)
- 𝒟 = dyadic intervals of ℝ; I± the halves; ⟨f⟩_I = |I|^{-1}∫_I f; v, w locally integrable, positive a.e.
- Δ_I f = ⟨f⟩_{I−} − ⟨f⟩_{I+}; p_I = Δ_I v/⟨v⟩_I, q_I = Δ_I w/⟨w⟩_I; w(E) = ∫_E w; p > 2, p′ = p/(p−1).
- (B1) ⟨v⟩_J⟨w⟩_J^{p−1} ≤ C_{B1};
- (B3) ∫_J (Σ_{I⊆J} |Δ_I v|² χ_I)^{p′/2} w ≤ C_{B3} v(J);
- (B5) ∫_J (Σ_{I⊆J} |p_I q_I| ⟨v⟩_I χ_I)^{p′} w ≤ C_{B5} v(J); all J ∈ 𝒟.
- C_LT = sup_J (1/v(J)) ∫_J (Σ_{I⊆J} ¼|Δ_I w|² (⟨v⟩_I/⟨w⟩_I) χ_I)^{p/(p−2)} w.

## Claim (level 1)
For every p > 2 there is Φ_p, finite on finite arguments, with C_LT ≤ Φ_p(C_{B1}, C_{B3}, C_{B5}).

## Log of completed steps
(appended below as work proceeds)
