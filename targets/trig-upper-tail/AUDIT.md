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
