Curated by Paata Ivanisvili

# Audit record — target `trig-upper-tail` (N095(b): upper tail for the trigonometric ensembles on 𝕋^m)

## Constructor A (bc-d873605b; eighth pass, rank 3; final 2026-12-21 06:20 PT)
`constructor_A.md` (md5 9e7f096c…, 409 lines) and `code_A/` (checks.py, checks_output.txt). STATUS: PROVED.

**Claims** (every m ≥ 2, cube and ball cutoffs):
- Theorem A: P{N(f_L) > (ν_Λ + ε)V_L} ≤ Ce^{−cL}.
- Theorem B: P{N^{≥δ}(f_L) > (ν_Λ + ε)V_L} ≤ Ce^{−cL^{m/(m−1)}}, using outer probability. This is speed L² = L^m for m = 2.
- Lemma NS: ν_Λ > 0, and E N(f_L) = (ν_Λ + o(1))V_L.

**New tools:**
- Lemma S: a smooth spectral split F = a_L Per_L(q)*W + an independent shell.
- Lemma Q: ∫|H|² over a complex tube is a Gaussian quadratic form, diagonal in the Fourier coefficients. It gives a Chernoff
  bound and joint sup tails with no covariance decay.
- Lemma D: joint densities at separated points, uniformly in L.

**Transplanted:** Propositions E_T and J_T, the flat-face recursion (Lemma 11.1), and Lemmas B, R and M.

**Other claims:**
- Lemma G: the planner's DFT-grid facts are true but unused.
- Remark 6.2 [failed]: the planner's per-cell bound N(F;Q) ≤ C(1+log(M_Q/|F(x_Q)|))^m is false (explicit counterexample).
- Claim B⁺: speed L^m for N^{≥δ}, m ≥ 3, conditional on Lemma U_T^{(k)}, the smallest missing lemma.

**Literature, by the constructor:** NEW AS FAR AS WE CAN TELL.

**Checks launched 06:30 PT:**
- hostile audit A (bc-2aa6367e), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-dbff938c), level 1, from `blind_statements_A.md` (claims Z1–Z4).

**Note:** this and `trig-lower-tail` both propose N095 item (11). Item (11) is now the higher-dimensional lower tail, so these
will be renumbered when recorded.

## Hostile audit A (bc-2aa6367e; finished 07:02 PT)
`audit_hostile_A.md` (md5 17113b8d…, 325 lines) and `code_audit_A/` (audit_checks.py, audit_output.txt; evidence only). It audited
`constructor_A.md` md5 9e7f096c… (unchanged) and opened no blind file.

**Verdict: VALID WITH FIXES (all minor).**
- VALID: NS, S, Q (with Q4 and Q5), P_T and D, B/R/M, G, E_T, T_k and J_T, Lemma 11.1 with the boundary family, and Theorem A
  (m = 2 and m ≥ 3, speed L).
- The Remark 6.2 counterexample is VALID, re-derived and re-checked numerically.
- Theorem B (speed L² for m = 2, L^{m/(m−1)} for m ≥ 3): VALID WITH FIX F1.
- B⁺: valid as a conditional statement (it needs U_T^(k) for 2 ≤ k ≤ m − 1); U_T^(k) is correctly stated as open.

**Priority findings:**
- The split is exact in law for every L, for both cutoffs.
- Lemma Q uses no independence: every joint event reduces to one quadratic form, diagonal in the Fourier coordinates, with
  spectrum in [0, β]. The tube identity checks numerically to 1e−15.
- Lemma D is uniform in L and in the number of points; D_* must be large, which the lemma allows.
- The means come from packing, for both cutoffs.

**Required fixes:**
- F1: Theorem B passes to f_L for an outer probability without justification. Fix: N^{≥δ} is upper semicontinuous on the open,
  full-measure set of polynomials with 0 a regular value, hence measurable.
- W1: the sheet text needs "with C independent of L".
- W2: the sheet's header paragraph still says both trigonometric tails are open. To be merged with item (13), now recorded.

**Cosmetic:** C1–C4.

**Literature:** NEW AS FAR AS WE CAN TELL (nine searches).

F1, C1–C3 and W1 sent to the constructor (bc-d873605b) for a version 2 at 07:11 PT. The verdict waits for blind A (bc-dbff938c).
