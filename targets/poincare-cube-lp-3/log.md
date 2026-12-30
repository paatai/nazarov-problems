Curated by Paata Ivanisvili

# log — constructor A, target poincare-cube-lp-3 (problem N207: c_p, T_p for 1 < p < 4/3)

## 29 December 2026, 23:34 PT. Start
Read: sheet N207; N205 sheet items (i)-(viii); paper/poincare-cube-lp (open problems and numerics: Gaussian minimum
crosses 1 at p_* ~ 1.1156, symmetric cube functions cross at 1.075, ..., 1.1124 for n = 200..4000); Prop. E there.
Known: c_p = T_p = 1 on [4/3, 2]; c_1 = T_1 = sqrt(2/pi); (2/pi)^((4-3p)/2) <= c_p <= T_p <= 1; T_p < 1 for p <= 1.1122;
Gauss: constant 1 for p >= 8/7 (N205 (viii)); Ehrhard reduces the Gaussian problem to nondecreasing functions of one variable.
First observations:
- Step (2a) of the task (a two-point inequality for M(x,y)) cannot give the constant 1: Proposition E of
  paper/poincare-cube-lp (verified) shows that every M with the two-point inequality (already its case b = 0), M(0,0) <= 0
  and the obstacle M >= C(|x|^p - kappa^{-p}u^p) has kappa <= 1/s_p < 1.
- The cube operator T and the Gaussian one have the same kernel form: Tg(x) = int_0^1 E[(xi - s x) g(xi)] ds/(1-s^2),
  xi biased signs with mean s x; Gaussian: the same with xi replaced by Y ~ N(s x, (1-s^2) I) (Mehler).
Plan: (1) Gaussian 1D problem: Euler-Lagrange equations, high-precision G_p, G'_p, threshold p*; certified Gaussian test
functions and the CLT transfer to the cube (T_p, c_p < 1 up to almost p*). (2) Cube: try to enlarge the range with
constant 1 (q = 6) by the heat-flow sum-of-squares method; feasibility first.

## 00:41 PT. Gaussian side: first results
- [numerical] code/gauss_shoot.py: odd extremal by shooting (phi' = |u|^{q-2}u, u' = xu - lam|phi|^{p-2}phi); the eigenvalue
  equals the Rayleigh quotient of the solution (8 digits); values 0.9837235 (p=1.1), 0.9994278 (1.115), 1.0043097 (1.12),
  1.1215543 (1.5), 1.0348694 (1.9) agree with the earlier piecewise-linear minima. Threshold p* = 1.1155772249
  (q* = 9.6522237), code/pstar.py.
- [proved, computer-assisted] code/certify_gauss.py (python-flint ball arithmetic, 38 intervals, negative control fails at
  1.11556): the explicit odd phi with phi'(x) = (1+a|x|)^(-k), a = 0.2686, k = 23.26, has Gaussian ratio < 1 for all
  p in [1, 1.1155]. With the CLT transfer (odd phi, phi' bounded and uniformly continuous) this gives T_p < 1 and c_p < 1
  for 1 <= p <= 1.1155 (before: 1.1122).
- 00:45 constructor_A.md skeleton (claims 1-6). Oddness test (gauss_oddness.py): (42) runs end at 0.99959-0.99963 on a 400-cell grid, the odd start lowest; (41) runs stall (cusp of -|m|^p at m = 0); evidence only.
- 00:46 Sections 1 (Theorem 1, proof) and 2 (Theorem 2) written.
- 00:50 Sections 3 (Prop. 3) and 4 (Gaussian problem, table) written; family optimum at p=1.02, 1.03 matches lam to 1e-7.
- 00:51 Sections 5 (Remarks 5, 6) and 6 (open) written; first full version.
- 00:55 blind_statements_A.md (5 claims) and MAIN_READY.txt version 1 written; code outputs stored.
- 01:05 [proved, computer-assisted] Theorem 2' (code/certify_gauss3.py, 43 intervals, negative control fails at 1.1155767): c_p <= T_p < 1 on [1, 1.115575]. Blind claim 2' added; MAIN_READY version 2.
- 01:09 [numerical] symmetric cube minima decrease to lam(p) from above (p = 1.05: 1.0275 (n=50) ... 0.9371 (n=1600), lam = 0.9167; p = 1.1: 0.9920 at n = 1600, lam = 0.9837). Added to Section 4. Next: mixed test functions A(z) + eps B(z) (one cube coordinate and a Gaussian block) at p slightly above p*.
- 01:15 [numerical] mixed functions A(z)+eps B(z) at p = 1.10, 1.115, 1.12, 1.13: only the dictator and the Gaussian extremal appear; nothing below min(1, lam). Added to Section 4. Next: lower bound for the odd monotone Gaussian constant near p = 1 (layer cake + Hoelder with the Mills ratio).
- 01:17 [proved] Proposition 3' (odd monotone Gaussian functions: lower bound with the exact leading term (p-1)log(1/(p-1))); claims list, Section 3, Section 6 and blind claim 4' updated.
- 01:20 [proved] Theorem 5: G^odd_p = Lam(p), the boundary between positive and sign-changing shooting solutions (Picone + truncation). Inserted in Section 4; claims list updated.
- 01:21 uniqueness remark in Theorem 5; blind claim 4'' added; MAIN_READY version 4.

## 01:22 PT. State (10 lines)
1. Status PARTIAL; MAIN_READY version 4. c_p, T_p not determined for any p in (1, 4/3).
2. [proved] Theorem 1: c_p, T_p <= Gaussian ratios of Lipschitz test functions (CLT, written out).
3. [proved, computer-assisted] Theorems 2, 2': c_p <= T_p < 1 on [1, 1.115575] (before 1.1122); p* = 1.1155772 numerically.
4. [proved] Proposition 3: T_p <= sqrt(2/pi)(p-1)^{-(p-1)}/(1 - ...); Proposition 3': exact leading term for odd monotone Gauss.
5. [proved] Theorem 5: odd Gaussian constant = first eigenvalue Lam(p) of the shooting problem; c_p <= T_p <= min(1, Lam(p)).
6. [numerical] minimizers odd; symmetric cube functions -> Lam(p) from above; mixtures never below min(1, Lam(p)).
7. Remarks: two-point inequalities cannot give constant 1 (Prop. E); same kernel formula for cube and Gauss.
8. Missing: any lower bound for c_p beyond (2/pi)^{(4-3p)/2}; constant 1 below 4/3; oddness of Gaussian minimizers.
9. Not pursued: validated ODE certificate of Lam(p) >= 1 just above p* (would bracket the odd threshold from above).
10. Files: constructor_A.md, blind_statements_A.md (8 claims), MAIN_READY.txt, code/ (11 scripts with outputs).
