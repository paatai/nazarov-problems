Curated by Paata Ivanisvili

# N112, n = 3 and n = 4: hostile reading of PROOF_n3_n4.md, and a second checker

**Verdict: VALID for n = 3 and for n = 4.** Every lemma, both local theorems, the reduction and the covers are correct in my own derivation, for every convex body with 0 in its interior. The finite part (23 + 13 certificates, both covers, all numbers) is confirmed by a second, independently
written program in exact rational and ball arithmetic. No mathematical gap was found. One thing has to be corrected in the text: the paragraph on the relation to arXiv:2612.41854 (issue I1, replacement written out). Three cosmetic remarks.

Work done on Wednesday 30 December 2026, from 02:16 PT. Read: PROOF_n3_n4.md (md5 9584b3994b252dd107e0f5fe05889dcb), all 319 lines, from n112_middle/n112_A.tgz, folder code_deep_check_N112_A/n003_n004. No other audit of this target was read.

## 1. Statements: verdict per statement

| statement | verdict | what was checked |
|---|---|---|
| 1.1 (K = -K, position (N1), c = 1, (1), (2)) | VALID | section volumes are even in u, so h_K is even and K = -K; rho^5 has no degree 2 part iff the inertia matrix is a multiple of Id |
| (F1), (F2), (F3) | VALID | support points of K and K°, trace of the convex extension |
| (F4) two polar charts | VALID | own derivation of grad R = Aa/R, of the Jacobian x det A/R^3 and of A_h = (R/x)M^-1A^-1M^-1; signs of d/dh; both special cases; smoothing keeps L, H |
| (F5), (5) | VALID | planar Blaschke-Santalo for the symmetric section |
| (F6) | VALID | both comparisons (one sign change), b = 1-c, J_2 in b and in c; H/L <= 1.3 |
| (F7), Prop. 1.5 | VALID | normalization I <= 1, c' >= 1; K_0: 2.950096 > 2.948702; left side .172710, right side .118565 |
| Prop. 1.3 (i)-(iii) | VALID | zonal part, convergence of the series, completing the square, tail, (iii) with J', J'' |
| (E) for n = 3: sufficient test | VALID | -Sigma >= v + 2(pd)^{1/2} kap; coefficients of a Bernstein form, concavity |
| 2.1, (G1)-(G3) | VALID | r_j = (-1)^{j/2}/(j+1), lambda_j r_j^2 = 1 - r_j^2; t = Delta y in L^2; integration by parts |
| (G4) chain of polar charts, n = 4, and (8) | VALID | own derivation with the Newton tensors T_0, T_1 and A_h = (R/x) M^-1 A^-1 M^-1, M = diag(x/R,1,1); special case phi_1 = 1, phi_0 = 2x, psi = -2Rx^2; S^2 >= y^2 - abs(q)^2 |
| (G5), (G6) | VALID | support function of slab and ball; both comparisons with (1-kv)^3; Beta integrals 1/4, 1/10, 1/60 |
| Prop. 2.3 | VALID | (B): lambda_j r_j^2 = 1 - r_j^2; tail: sum 1/(j(j+2)) over even j > J is 1/(2(J+2)); maximum over t gives E^2/(4F_t) |
| (G7), 2.5 | VALID | all four steps; K_1 = 14.5052, Gam = .143523, J = .0045684, l = 4.033, sum .205384 < .320981 |
| Theorem A.1, Lemma A.2 | VALID | coefficients of D_j, E_j; the cases n = 3, 4 reduce to (F4), (G4); product of j/(m-j) is 1 |
| 1.4, 2.4: conditions (A)-(E) for 23 + 13 certificates | CONFIRMED | second checker, Section 4; the first programs also pass on this machine (36 PASS) |
| 1.4, 2.4: the boxes cover all solutions that are not balls | CONFIRMED | own exact cover check |
| Theorem (n = 3, n = 4; 0 in the interior, no symmetry assumed) | **VALID** | follows from the above |

## 2. Issues (fatal / to be fixed / cosmetic), with complete repairs

**Fatal: none. Mathematical gaps: none.**

**I1 (to be fixed: credit; no effect on the proof).** The paragraph "Relation to arXiv:2612.41854" has two faults. (a) It gives no author, title or date and does not say that the theorem itself is claimed there, for every n >= 3 and every convex body with 0 in its interior.
(b) It calls some points "different from the paper" that are in the paper (I read its Sections 1, 5-9, 11, 12 in part): the two values at a shortest direction, z(e) = c/r_* and F z(e) <= (c r_*)^{1/2} for n = 3 (Section 9, "Linear terms from a shortest direction"),
z(e)(F z(e))^3 <= c^3 for n = 4 (Section 5, "Additional information in dimension four"), with the completion of squares in every degree; polynomial test functions of the two variables in both polar charts for n = 3 (Section 11, "Transferring the two polar measures");
the final test with a.q >= y(x-y) and the geometric mean of Bernstein coefficients (Section 11, "The final test"). Replace the whole paragraph by:

> **Relation to earlier work.** The theorem is stated, for every n >= 3, as Theorem 1.1 of S. Shao, *Central sections, polarity, and the fifth problem of Busemann and Petty*, arXiv:2612.41854v1 (25 December 2026, not refereed; "the paper"). The proof there also depends on computer-checked records for n = 3, 4; the code and
> the data are announced (DOI 10.5281/zenodo.25622421) but were not public on 30 December 2026. The present text is a second, complete proof for n = 3 and n = 4 with public certificates. It uses none of the paper's certificates, tables or numerical data.
> Taken from the paper and proved here again: the contact and trace inequalities (F2), (F3); the marginal comparison (F6), (G6); the two values y(e) = 1/L and R y(e) <= L^{1/(n-1)} at a shortest direction (F5), (G5), and the completion of squares with the zonal harmonics; the change of variables between a body and its polar
> and, for n = 3, test functions of two variables in both polar charts (F4); the pointwise test with a.q >= y(x-y) and the concavity of the geometric mean for Bernstein coefficients (1.4); the local estimates 1.5 and 2.5.
> Different from the paper: the normalization c = 1, after which L is the only parameter (the paper works with boxes in several parameters); one sum of integrals for each interval of L, without a case distinction by the size of single harmonics or by curvature bounds, with 23 and 13 certificates; inequality (3), in which the
> functions phi, psi are restricted only by C_a, C_g >= 0 and are found together with the other multipliers; for n = 4 the chain of Newton tensors (G4) and the function Psi in (G3); Theorem A.1 and Lemma A.2 for all n.

**I2 (cosmetic).** 1.3 (i), convergence of the series. "Their sums are the values because the zonal means are continuous" is right, but the reason should be complete. Add: "The series sum (b_j)_X (2j+1)^{1/2} P_j(v) converges absolutely and uniformly for v in compact subsets of [0,1),
because |P_j(v)| = O(j^{-1/2}) there and sum lambda_j (b_j)_X^2 < oo; so its sum is continuous and equals the zonal mean of X, which is Lipschitz, almost everywhere, hence everywhere. The value v = 0 gives R X(e) = Z(e); for R Z(e) apply this to Z." (n = 4: |P_j(v)| = O(1/j) and
(j+1)(b_j)_X; the same words. At the pole v = 1 the series may diverge; it is never used.)

**I3 (cosmetic).** 2.3 (E): the letter E is the coefficient of t, but it is not defined there. It is E = Psi(x,y), and the condition reads 4F_t(-W - B kap) - Psi^2 + 2(4F_t p kap . 4F_t d kap)^{1/2} > 0. (E also means something else in A.1.)

**I4 (cosmetic, only for programmers).** The order of the coefficients is not stated: M and M' row by row (i <= k); phi, psi, phi_0, phi_1 with the first index for R and the second for x, Psi with the first for x and the second for y, i = 0..D, j = 0..D-i; f_1 with i, j, k for the
barycentric coordinates (1/L_1 - x)/b, (x - y)/b, (y - 1/H*)/b, including the multinomial coefficient. I took this from the loaders of verify.py and verifyn.py; it was the only thing that I needed from the programs.

## 3. The decisive points, own derivation

**3.1 The two polar charts (F4), (G4).** Let x be the support function of the smooth body K° on S^{n-1}, A = Hess x + x Id, a = grad x, R = (x^2 + |a|^2)^{1/2}. From grad R = (x a + (Hess x)a)/R = A a/R and div T_i = 0 for the Newton tensors T_0 = Id, T_1 = (tr A) Id - A one gets for n = 4,
with e_1 = a/|a|, w = |a|^2, al = A_11, ga = A_22 + A_33, D = the minor of A for the indices {2,3}, E = sum of the 2x2 minors that contain the index 1:
0 = mean of phi_0 (al + ga - 3x) + (phi_0)_x w + (phi_0)_R w al/R, and 0 = mean of phi_1 (2(D+E) - 2x(al+ga)) + (phi_1)_x w ga + (phi_1)_R w E/R. So al, ga, E, D have the coefficients phi_0 + (phi_0)_R w/R - 2x phi_1, phi_0 - 2x phi_1 + (phi_1)_x w, 2phi_1 + (phi_1)_R w/R, 2phi_1.
Now the second body. The boundary point z = u/x(u) of K has the normal nu = (x u + a)/R. Let f_1 be the unit vector orthogonal to nu in the plane of u and a. Then dz = (1/x) M^{-1} du and dnu = (1/R) M A du with M = diag(x/R, 1, 1) (frames e_1, e_2, e_3 and f_1, e_2, e_3).
Since dz = A_h dnu for A_h = Hess h + h Id at nu, A_h = (R/x) M^{-1} A^{-1} M^{-1}, and the Jacobian is det(M A/R) = x det A/R^n. With h = 1/R, |grad h|^2 = 1/x^2 - 1/R^2 = w/(x^2R^2), (A^{-1})_11 = D/det A, (A^{-1})_22 + (A^{-1})_33 = E/det A the first identity for h and a test
function psi(1/h, 1/|h nu + grad h|) becomes, transported to u: mean over nu of J_2(y,S), plus the mean of D [psi/(R x^2) - psi_x w/(x R^3)] + E psi/R^3. The sum is (G4). For n = 3 the same computation with T_0 only gives (F4). Signs are used only at the end: al, ga, D, E >= 0.
Independent numerical test on an own body of revolution that is not centrally symmetric (chart_identities.py, 3 random polynomial triples for each n): all sums are 0 up to 2e-15.

**3.2 The spectral part.** The only place where "K is not a ball" enters is the right side of (C). *Consistency test:* for a box that contains the unit ball (L_2 = 1) no certificate can exist. Indeed, at x = y = R = 1 (E) gives M_00 + p_0(1) + q_0(1) < 0 (f_1 >= 0; the
c- and ca-terms vanish), (D) gives p_0(1) + q_0(1) > 2(phi + psi)(1,1) = 2C_a(1,1) > 0 for n = 3 and > 3(phi_0 + psi)(1,1) = 3(C_al + C_E)(1,1) > 0 for n = 4. So M_00 < 0, while for L_2 = 1 all right sides in (C) are <= 0, so that (C) needs M_00 > 0.
For L_2 < 1 the inequalities Z(e) = 1/L - 1 > 0 and R Z(e) <= L^{1/(n-1)} - 1 < 0 give the positive amount. Completing the square: with N_j > 0 and s_j = 1/(N_j^{-1})_XX one has b^T N_j b - c_j m b_X >= s_j b_X^2 - c_j m b_X >= -m^2 c_j^2/(4 s_j), m^2 = dim H_j; this is t_j, tau_j.
Tails: n = 3: t_j <= (2j+1) cb^2/(2 pi j^2 (j+1) kappa) <= cb^2/(pi kappa j^2), and the sum of j^{-2} over even j > J is <= 1/(2J); n = 4: tau_j <= cb^2/(4 kappa j(j+2)), sum 1/(2(J+2)). Both agree with the text.

**3.3 The reduction (E) to finitely many inequalities.** If a.q >= kap and m >= 0 then -Sigma >= -W + m kap + [p|a|^2 + (k - m) a.q + d|q|^2] (p = -A, k = -B, d = -D). So -W + m kap > 0, p > 0, d > 0, 4pd > (k - m)^2 are sufficient, for any function m >= 0 of (x,y); for n = 4 replace W by
W + Psi^2/(4F_t). The best m is k + 2(pd)^{1/2}; this is the criterion of the text. My program proves the four inequalities with an m that is affine on each cell.

**3.4 The parameter range.** L in [10/13, 0.997) and H <= min(L^{-2}, 1.3L) for n = 3; L in [1/1.412, 0.9954) and H <= min(L^{-3}, 1.412L) for n = 4. L^{-(n-1)} decreases and the other bound increases, so for a box [L_1, L_2] it is enough that H* >= min(L_1^{-(n-1)}, ratio L_2). There is no second
parameter: k in (F6), (G6) is used only through H/L. General bodies: vol(K ∩ u^⊥) is even and positive, so h_K is even and K = -K; no other argument is needed.

## 4. The second checker (own programs, folder code_second_n3_n4/)

Written from the text; from the first programs I took only the order and the scaling of the arrays in the certificate files (I4).

| | first programs | second programs |
|---|---|---|
| input | rounded to 11 digits, kappa = .999 kap/g^2 | rounded to 12 digits, kappa = .998 kap/g^2 |
| (A), (B), (C), t_j, tau_j, tail | exact input, pivots in balls | exact rational numbers throughout; roots and pi replaced by rational bounds that are checked exactly |
| (D) | Bernstein coefficients on dyadic cells | Taylor polynomial at the centre of each cell, 160-bit balls |
| (E) | geometric mean test for vectors of Bernstein coefficients | multiplier m, affine on each cell, chosen in floating point; the four inequalities of 3.3 proved with quadratic Taylor models and remainder |
| cover | grid of all end points | boxes sorted by L_1, exact rational numbers |

Results (one core): **n = 3: `check3.py` ALL 23 PASS, 75 s; `cover3.py` COMPLETE. n = 4: `check4.py` ALL 13 PASS, 57 s; `cover4.py` COMPLETE.** The sums t_j, tau_j, the tails and the reserves of (C) agree with the tables 1.4 and 2.4 up to one or two units of the last printed digit
(rounding and the factor .998). `cover3.py` and `cover4.py` also confirm in exact rational numbers: 1.69 J_2 - I_2 > 0 and 1.412^2 J_2 - I_2 > 0 on [0,1] (with 1.411 it is false), .997^-3 < 1.0091, .9954^-4 < 1.019, K_0, .17271 > .11856, K_1 = 14.5052, .205384 < .320981.
Reserve of (E) in the normalization of the files (minimum of -Sigma, exact values on a grid of 33 x 33 points of each triangle, n = 3): between .598 (A769) and 1; at one further point of N910 it is .375.

**Protection against a false PASS** (`formula_test.py`, log `out/formula_test.log`). (a) The functions C_*, J_1, J_2 that my checkers build from the coefficients of phi, psi (phi_0, phi_1, psi) satisfy the integral identity of 3.1 on an own body, for 4 random
coefficient sets for each n (relative error 1e-10). (b) For all 36 certificates W + A|a|^2 + B a.q + D|q|^2 of the checkers agrees with Sigma, evaluated term by term from the text (derivatives by differences, maximum over t), at 20 random points each (relative difference at most 4e-7).
(c) Each of the 170 single functions C_*, S_* is refused if it is lowered by 1.01 times its smallest grid value and accepted if it is lowered by half of it.

Files: `common.py` (exact linear algebra, Laurent polynomials, cells), `check3.py`, `check4.py`, `cover3.py`, `cover4.py`, `negative.py`, `formula_test.py`, `chart_identities.py` (the last two: floating point tests, not part of the proof), logs in `out/`.
Commands: `python3 check3.py <folder>/cert_n3/*.json`, `python3 cover3.py <folder>/cert_n3/*.json`, `python3 negative.py 3 <folder>/cert_n3/*.json`, the same with 4. Only python3 and python-flint are needed (numpy for the two floating point tests).

## 5. Negative tests (`negative.py`, logs `out/negative3.log`, `out/negative4.log`)

Each alteration makes one condition false at a point or for a matrix that is known exactly, so it must be refused. Two milder alterations keep the certificate valid and must be accepted.

| alteration, for every certificate | must be | n = 3 (23 files) | n = 4 (13 files) |
|---|---|---|---|
| L_2 = 1 (the ball is in the box, see 3.2) | refused | 23 | 13 |
| all weights om = 0 (nothing about the shortest direction) | refused | 23 | 13 |
| M_00 lowered by 1.01 times the reserve of (C) | refused | 23 | 13 |
| M_00 lowered by 0.9 times the reserve | accepted | 23 | 13 |
| M_00 raised by 1.01 min(-W) on the diagonal x = y | refused, by (E) | 23 | 13 |
| M_00 raised by 0.2 min(-W) | accepted | 23 | 13 |
| a negative entry M'_TT | refused, by (A) or (B) | 23 | 13 |
| kappa 1 % above the largest value possible in (B) at t = r = 0 | refused, by (B) | 23 | 13 |
| phi, phi_0, phi_1 lowered by 1.01 times the minimum of a function C on a grid | refused, by (D) | 46 (2 per file) | 52 (4 per file) |
| p_0, q_0 lowered by 1.01 times the minimum of S_1, S_2 on a grid | refused, by (D) | 46 | 26 |
| p_1 raised by 1.01 min(-A) | refused, by (E) | 23 | 13 |
| cover: one box removed; H* of one box lowered by .0011; L_2 of one box lowered by 1e-9 | refused | 23 each | 13 each |

One expectation of mine was wrong at first: with 0.5 min(-W) in place of 0.2 the certificate N910 is refused, and rightly so, because its reserve is .375 at the point x = 1/H* + .4922 b, y = 1/H*, less than 0.5 min(-W) = .381.

## 6. Does the result answer the question of the sheet? Novelty and credit

**(1)** Yes, for n = 3 and n = 4 and exactly as asked in the source (Alfonseca, Nazarov, Ryabogin, Yaskin, Problem 5): an origin-symmetric convex body in R^n with h_K(u) vol(K ∩ u^⊥) = const is an ellipsoid. No smoothness, no closeness to the ball. The text proves slightly more (0 in the interior is enough).
The proof is computer-assisted: 23 + 13 rational certificates, now accepted by two independent programs. The present sheet N112 lists n = 3, 4 as open; after this check they can be moved to the settled dimensions. The other dimensions were not examined here.
The folder `n004_records` (another proof for n = 4, the preprint's own test with 240 records) was not audited; the result for n = 4 does not need it.

**(2)** Priority for the statement: S. Shao, arXiv:2612.41854v1 (25 December 2026, not refereed; code and data not public: the announced record answers "not found" on 30 December 2026), Theorem 1.1, for all n >= 3. So the theorem for n = 3, 4 is not new as a claim; the project has a second, complete proof with public
certificates. Several ideas come from that preprint, more than the text says (issue I1 with the complete replacement). New, as far as I can see: only one parameter L and one certificate per interval; inequality (3) with free functions phi, psi; the chain of Newton tensors (G4), A.1, with the obstruction A.2.
Searched on 30 December 2026: arXiv (the 40 newest papers for "Busemann" and "Petty"; the web): no other claim for n = 3 or 4. (arXiv:2612.41857 and arXiv:2612.37716 concern Problems 6 and 8, arXiv:2612.39407 Problem 7.)

## 7. Log
- 30 December 2026, 02:41 PT: second checker finished: check3.py ALL 23 PASS (75 s), check4.py ALL 13 PASS (57 s), cover3.py, cover4.py COMPLETE and all numbers of (F6), (F7), 1.5, (G6), (G7), 2.5 confirmed (exact rationals). Parts 1, 2 and Appendix A read completely.
- 30 December 2026, 03:23 PT: negative tests as expected (n = 3: 253 refused, 46 accepted; n = 4: 169 refused, 26 accepted; covers 69 + 39 refused), formula test as expected, the first programs run on a copy of the folder (36 PASS, both covers complete), search for other claims, comparison with the preprint (I1). Report complete.
