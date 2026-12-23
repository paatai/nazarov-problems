Curated by Paata Ivanisvili

# Second reading of the optional steps A, B, C of paper audit 1

22 December 2026, 07:30 PT. Text read: `code_audit1/optional_A_H3.diff`, `optional_B_clt.diff`, `optional_C_positivity.diff`. **Result: all three steps are complete and correct.** They are not in the final version, because the merging rules admit optional changes only on request, and because each of them has been read by one person only besides its author. The two diffs below apply to the final `main.tex` (md5 9dc514f4613ae37faff16b9b33882f60) with `patch -p1` in the folder of the paper and compile without warnings.

| File | Content | Pages |
|---|---|---|
| `optional_A_on_final.diff` | step A | 32 |
| `optional_ABC_on_final.diff` | steps A, B, C | 33 |

**A (weaker form of (H3)).** The second part of (H3) becomes lim_b limsup_L L^{−m}∬_{d_L ≥ b}K_L² dV_LdV_L = 0. It is used only in Lemma 6.2: by the Cauchy–Schwarz inequality on the set of the far pairs and L^{−m}∬a_L² ≤ C_* (Lemma 6.1). Lemma 6.6 needs sup_p∫K_L(p,q)²dV_L(q) ≤ C only, which follows from the bound for B_L. New Lemma 7.1(c): K_L(p,E_p(x))² → k_p(x)² and |K_L| ≤ C, so the near part of L^{−m}∬K_L² tends to ∫_X∫_{|x|<b}k_p²; the equivalence follows by b → ∞. Theorem 3(c): ∫K_T[χ_T²](p,q)²dV_T(q) = K_T[χ_T⁴](p,p), and Plancherel's formula gives vol(X)∫k²; Theorem 3(d): both sides are (2π)^{2m}∫w². The old condition implies the new one. Remark 9.5 needs the extra assumption that K_L is uniformly small at large distances; the text says so.

**B (asymptotic normality without the second part of (H3)).** Lemma 6.6 in the form "if Y_L ⇒ Y and Var Y_L → v along a sequence, then Y ~ N(0,v)" has the same proof: Lemmas 5.3 and 6.1 do not use the second part of (H3), and E𝒯_L = Var Y_L → v. Then a diagonal sequence over s = 1 − 1/i, with the uniform bound for E|L^{−m/2}(N−EN) − Y_L|². The lower bound cL^m makes the limit variance positive. Consistent with Section 7.6, where Var N/L^m has two limit points.

**C (𝓘^F(t) > 0 for every t).** Step 1: j_R is eventually constant by Proposition 4.1 and Lemma 2.3; (6.2) gives the limit of D_{h_y}(N_S)_t(g) in L², uniformly for y in the half cube, because h is a Schwartz function. Step 2: ⟨v,h_y⟩ is the Fourier transform of a·conj(ĥ) on O, and dξ ≤ ε₀^{−1}dμ on O; so ∫⟨v,h_y⟩²dy ≤ C_h‖v‖². Step 3: Cameron–Martin formula, second moment e^{η²‖h‖²} of the density. Step 4: the Fourier transform of (1_{Λ_M}*η₀)cos(ξ₀·x) is smooth with compact support in O; the errors outside a shell of width l(A₀) are at most 1; (i) the first-moment bound at the highest points of the components; (ii) density of the reproducing kernel space; (iii) h₁ = βh is a non-random C² shift, for which the lemma on events holds, and the mean number of events is at most C_{A₀}M^{m−1}. First A₀, then M; the bound does not depend on S. With step C the paper no longer needs Theorem 4 of [IvL].
