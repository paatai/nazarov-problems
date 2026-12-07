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

### Step 1 (12:30–12:33). Sources read
`targets/ROLES.md`; `problems/N004-*/problem.tex`; `data/src/P011/main.tex` (NTV 1999: Theorems 0.1–0.3, the four-sum
decomposition with disbalanced Haar functions, the operator T_0 with α_I = |p_I||q_I||I|). Notation used below:
a_I = ½Δ_I v, b_I = ½Δ_I w (so ⟨v⟩_{I±} = ⟨v⟩_I ∓ ... precisely ⟨v⟩_{I−} = ⟨v⟩_I + a_I, ⟨v⟩_{I+} = ⟨v⟩_I − a_I, same for w),
V_I = ⟨v⟩_I, W_I = ⟨w⟩_I, p_I = 2a_I/V_I, q_I = 2b_I/W_I ∈ [−2,2], r = p/(p−2) > 1, r′ = p/2.
The summand of C_LT is β_I := ¼|Δ_I w|² V_I/W_I = b_I² V_I/W_I = ¼ q_I² V_I W_I.

### Step 2 (12:33–12:42). Probabilistic reformulation and heuristics (evidence only)
- On (J, dx/|J|) the maps x ↦ V_n(x), W_n(x) (averages over the generation-n dyadic interval containing x) are martingales.
  Under the w-measure Q = (w/w(J))dx one has Q(I−|I) = (1+q_I/2)/2, so V has Q-drift a_I b_I/W_I = ¼|p_I q_I|V_I·sign,
  i.e. **(B5) is exactly the L^{p′}(Q) control of the total variation of the Q-drift of V**, and (B3) controls the square
  function of the Q-martingale part of V. Also V/W is a Q-martingale.
- Scaling: v→λv, w→μw multiplies C_B1 by λμ^{p−1}, C_B3 and C_B5 by (λμ^{p−1})^{1/(p−1)}, C_LT by (λμ^{p−1})^{2/(p−2)}.
- Consistency checks: the single term I = J of C_LT is ≤ 4^{-r}|q_J|^{2r} C_B1^{2/(p−2)}; for v ≡ const the claim reduces to a
  bounded-submartingale estimate and holds with C_LT ≲ C_B1^{2/(p−2)}; a "chain" example (⟨v⟩ ×λ^{p−1}, ⟨w⟩ ×λ^{−1} per level,
  N levels) makes C_LT ~ N but also C_B3 ~ N, so it is not a counterexample. Key algebraic fact: (VW)^r = V^{p′}(VW^{p−1})^{r/(p−1)},
  so along paths with bounded A_p ratio the growth of the C_LT summands is the growth of V^{p′}, which is controlled by a
  maximal-function testing condition. This suggested the proof route below.

### Step 3 (12:42). Proof route found (to be verified numerically and written in full)
(a) (B1)+(B3)+(B5) ⇒ maximal testing ∫_J (M_J v)^{p′} w ≤ C_M v(J) [Doob decomposition of V under Q + Burkholder].
(b) (B1)+(B5)+(a) ⇒ Carleson estimate Σ_{I⊆J} q_I² Φ_I |I| ≤ K v(J), Φ_I = V_I^{1+2/p} W_I^{2−2/p}
    [discrete second difference of Φ(V,W) = V^{1+2/p}W^{2−2/p}; the cross term is handled by Hölder(p′,p) between (B5) and (a)].
(c) (b)+(B1) ⇒ C_LT ≤ ((r/4)K)^r [expansion (Σu)^r ≤ rΣ u (tail)^{r−1}, Hölder, bootstrap on truncated trees].
