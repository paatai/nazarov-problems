Curated by Paata Ivanisvili

# Reading of Part A (Theorem T without hypothesis (H)) of n047_integers_blind_reconstruction_2.md, line by line (integrator, 30 December 2026)

- A1: correct (layer-cake formula; Fubini after subtraction of 1_{|x|>1}K_s(x)).
- A2 (i)-(iii): correct.
- A3: correct (kernel of A_0(x) has dimension <= m; covering by bi-Lipschitz pieces; mu(B(x,r)) = o(r^m)).
- A4 (A3), (a)-(d), (A4), (A5): correct. In (a) the factor for h < 0 is e^{|h|}, bounded by C_N; harmless.
- A5, first paragraph: correct (score, de Bruijn, bound of p_t).
- (A6): correct. (A7): correct; with |Z|^2 <= k^2/4 the error is C_{k,N} eta + C k^3/N instead of k^2/N; harmless, because N is chosen after k.
- A6 (s not an integer): correct.
- A7, Lemma A: correct. Checked: grad L_j = z - m_t; compactness of the convex functions L_j and of the Laplace transforms; nu is carried by L = ker(I-H); L_oo(z) = |P_L z|^2/2; dim L = m by D(t_j) -> m and uniform integrability; 0 is in supp nu.
- A8: correct. The integers i with a_i -> 0: choose t in S in [i-1,i], which is possible for i in a set of density one. The bound of int l(x,T)dmu_0 from the entropy: correct.
- A9: correct. (A9) for t >= 3T_j needs eta_j <= 1/8; inf of mu(B(x,1)) over the compact set Y is positive. Steps 1-4: correct; the sign of tr_L DK_s(v) is pointwise in v, so the region of integration may be centred at x_j. Gauss: int_{B(0,N)} (u-y)|u-y|^{-m}dy = (|S^{m-1}|/m)u.
- Remark: s <= d-2 is not used.

Result: Theorem T holds for every real 1 < s <= d-2 without (H). Part A has no gap that I can find.
Other proofs: constructor (n047_integers_text.md, Section 4) under (H), hostile audit VALID; blind_reconstruction_Z.md (targets/riesz-random-zoom), Sections 4 to 6, integers s without (H).

# Parts B, C, D, P, E

- B1: correct. Recomputed: monotonicity in a; the three extremal pairs (3,t), (4,11), (5,7); all transport weights (0.6897 > 2/3; 0.6847 > 2/3; 1.4518 < 2).
- B2: correct. B3: correct (multiplier recomputed from Stein's formula; Parseval signs; the difference T_a - T_a^# gives a^2 int r^{-2a}|P_m|^2 dr/r). B4: correct (exponent -(t+1)+2a; k = 1 for small |a|).
- C0, C1: correct (absorption of S(r) for small r; Schur with exponents 1-l_0 and 1-a_1).
- C2 (kernel lemma): correct; I_1 and I_2 are treated by antisymmetrization; |R(y)-R(z)| <= Cq(1+log 1/q).
- C3: correct; -(1/2) r (w-h)' = (a^2+a'/2) omega. C4, (C4), (C5): correct (the main terms cancel: w K(u).K(v) - h K(u).K(v) = (w-h)K(u).K(v)).
- C5: correct. G enters only through differences, so only values in the (extended) window matter. For the terms with n_i one needs 2a_1 < d-s, which holds if a_1 < 1-l_0/2 (true after decreasing l_0). P_{m_i} = psi_i P recomputed.
  **Added on 31 December 2026: this line is wrong for step (2) of C5.** Near the diagonal the kernel of the frozen weight w_i is not bounded by the weight w^, and the lemma in C5 is false for a_1 > 1/2. Both auditors of `paper/riesz-max-principle-integers` found this on 30 December 2026, independently of each other. Repair: the measures m_i are averaged over small dilations and rotations; see Section 4.5 of the paper (version 1.1) and the note in `AUDIT.md`.
- C6: correct.
- D0-D2: correct (sup theta attained; limit reflectionless with f_j = f - c_j f_0; Theorem T for s = n gives the contradiction).
- D3: correct. Order of choices: C_* = i, T_i, j_i; delta_i, l^i, W_i; eps_i with eps_i^2 W_i <= 1; mu_i. (c): density theta(x,r)^2 cancels in the Chebyshev bound. (d): 2 b^i int q^{2b^i-2l^i} dq/q <= 2 because 2 l^i <= b^i.
- D4, D5: correct (homothety composition gives the translation (1-1/lambda)(u-u'); D = m integer, a_oo in [-1/8,1), so a_oo = 0).
- P1-P3: correct. (P3) the integral of T^# over L x L converges only conditionally at 0; the identity for Z_L holds for each v separately, which is enough.
- P4: correct (M_1 = -(f'+bf) recomputed; for b = 0, t_1 is bounded below near tau = 0).
- P5: correct, with two remarks for the paper. (1) Tails of G_s H_m: use int |H_m|^2 W dsigma_m <= 2 (definition of L_m), then no comparison of planes at large scales is needed; (P3) serves only for the degree of g. (2) In the tail of int |H_m|^2 W the bound sigma_m(B(0,R)) <= C R^{n+b_2} alone would give e^{(b_2-1/2)h_0}; use that for fixed h_0 the measures converge to c'H^n on L', so the integral of |y|^2 W over |y| > e^{h_0} tends to C e^{-2h_0}.
- P6: correct. Recomputed: J' formula, (P5) with tr((I-P)C_z), the factor 8/3, Step 3, limits of J.
- E: correct.

Result (31 December 2026: for Theorem G, and with it for Theorem M, (M1) and (M2), this holds only with the repair of C5 named above; Theorem T, Part A, does not use C5): the blind reconstruction is a complete proof of Theorems T, G, M and of (M1), (M2). It uses no text of this project and no unproved statement. The integrator is a third reader; he had no part in the constructor's text or in the blind report.
