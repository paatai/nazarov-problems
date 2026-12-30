Curated by Paata Ivanisvili

# Independent review of the joint matrix system for 90<=n<=123 (SYSTEM.md, its programs and its certificates n90,...,n123)
Reader of the dimensions >=124, 29 Dec 2026. Reviewed: the programs and the text SYSTEM.md of 13:00 Pacific. Section numbers refer to that text. The cleaned final version of the programs was compared
with the reviewed one at 15:05 Pacific (see the heading of section 4).

## 1. Verdict
The system is right. I re-derived every row of the model and found no false inequality and no gap in the interval cover; the rounding is safe. The correct parity test is used.
The remarks of section 4 are places where the checker trusted something it should assert; none of them was violated by the certificates (I tested this), and all but two harmless ones are repaired in the final version.
My own runs of the checker: reviewed version without its caches n=123 (worst score .807344) and n=116 (.890255); final version n=123 (.809674, 7 s CPU).

## 2. Row by row
(der = re-derived by hand from the definitions; test = compared with my own numerical integration on random densities, code/review_n90_algebra.py; n=3,4 for the reviewed version, n=3 again for the final version, logs/review_algebra.log)

| part | statement | result |
|---|---|---|
| 2.2, entry.interior | interior maximizer for the actual n, covariance form 0<=C<=U, cross estimate with U(S/n,S/n) (the right quantity, not Var Q) | der, right |
| 2.3 (a)-(i), entry.refine | V_r, V_t, auxiliary law, A_2 with f_0=2.2 / 3 and 2m_0, b, S-Id, kappa, b_*, alpha, entropy refinement, t_max, R_max, z_min | der, right |
| 2.5, cbound.py | C<1.32: gradbase, kernel of R^2, Hoelder with P=(n+4)/5, D_4, delta_2 with the exponential law ((n+1)/(n+3) instead of (n+4)/(n+2), better than the text), pairs (xi,lam), l_0, monotonicity in C | der, right |
| 3, (0.1), (3.1) | transport inequality; improved form with J_r, C_r; c_0>=c_*; cell chords of t-t^3/R^2 | der, right. No circularity |
| 4, slices.parity | corrected test (4.4)-(4.5); replacement by gamma b_1 | der, right (same result as mine) |
| 5.1, 9.1 slice blocks | weighted inequality for sums of homogeneous harmonic fields, tangential whole-ball factor (j-1)!(n+j-2)/((n+2j-2)prod(1+2s/n)), orthogonality of different degrees, cut-off 10^-5 | der, right |
| 5.2, Weight.certify | piecewise linear u, u<=R/l, end-point test of (s+wu)^2 | der, right (see remark R4) |
| 5.3, WeightP | u=1 up to max(1,l) (needed, otherwise the weight of the mean is not 1 at R=1), D_W with exponent 4/3 | der, right |
| 5.4-5.5 | m_j^{(k)}<=sum C(j,i)C(k-j,i)/C(k,j)|T_j|^2_{op}; flattening norms of T_4,T_6 (constants 5,8,9,6) | der, right |
| 5.6, (R6) | c_4 from the fourth cumulant bound; [[c_4^2 zeta,g],[g,e_4]]>=0 | der, right |
| 6, Heat | C_{hi} on 256 cells: factor x^p at the worse end, simplex part at the left end | der, right |
| 7, tail.py, kernels.py, kernel126.py | kernel majorants, own corrected kernels, row integral, comparison law, (T1)-(T3) | der, right (see R6) |
| 8.1 bounds of coordinates | |triple|<=sqrt(P e e e), |quadruple|<=P sqrt(e e e e) | der, right |
| 8.2 D_ijk(x), LINforms, LinK | | der + test (n=3,4; relative deviation <=3e-11) |
| 8.3 traces, z3, z4 | | der + test (n=3,4; 19 products with 2,3,4 factors, <=6e-11; z3,z4 <=1.2e-13) |
| 8.4 contraction blocks | Gram matrices of explicit tensors: no representation theory needed for validity | der + test (no negative eigenvalue beyond rounding, all blocks up to 12 free slots) |
| 8.5 norm rows | |T_i:_cT_j|^2; (T_4+2)(q-T_4)>=0; spectra of T_4,T_6 | der, right |
| 9.2 Fisher blocks | pairing (1+(i-2)/n)e_i; projection onto normal+linear fields >=P_I+(P_N+P_L-2P_I)/(1+c_h) | der, right (P+P'<=1+cos on the complement of X) |
| 10 radial cells | chord rules with second derivatives, (R1)-(R7), delta as a variable, eta-blocks | der, right |
| 11 support | (S1),(S2), Z, tangents of b(u)=u/(Z-(1+u)^2), t_0,s_0,v block, a priori bounds | der, right |
| 12.1 row_form | parallel body estimate, c_*, wU(..)<=U(eta min(u,1)) under p_0U>1+eta^2/(1-eta) | der, right (own proof: PROOFS.md (9.4)) |
| 12.2 rowcheck | subtraction of the square, matrix affine in u, end points, |u|>=64 | der, right |
| 13 caps.py | u_+ rows, v_-, c_+, layer sum with isoperimetry, suffix masses | der, right (see R1, R2) |
| 14 bound() | residual estimate: Y=LL^T from exact dyadic numbers, so positivity holds by construction; every coordinate is charged with a proved bound; scaling irrelevant for validity | der, right |

## 3. Cover and rounding
- check(): Q_1=0, P_i=Q_{i+1} (strings), P_last>=a_n in ball arithmetic: a closed cover of (0,a_n]. The end points are decimal strings which are converted to exact rationals. I repeated this test with
  exact fractions for all 34 files of the final version (code/review_n90_certs.py, logs/review_certs.log): 286 closed intervals, every cover is exact.
- On an interval all constants are taken at the unfavourable end: entry constants at P, 1/a in [1/P,1/Q], Z at P, score Phi_Q at Q (Phi_Q decreases in Q; for Q=0 the limit 593u/400). Right.
- Order of the steps: every step uses only bounds of the previous steps. u<1.6 is asserted before y=min(2,p/a) is identified with p/a. u_* comes from the necessary condition, not from the certificate.
- Rounding: everything that enters a bound is an arb ball; floats occur only in the search and as exact dyadic multipliers.
- My own second evaluation of the residual estimates (code/review_n90_bound.py): reviewed version n=116 and 123, 10 calls, the two evaluations differ by at most 5e-14; final version n=123, 5 calls, at most 1.5e-13
  (logs/review_bound.log). In the final version the multipliers are stored with few digits, so small ones can have negative eigenvalues; the checker clips them, so positivity never depends on the stored numbers.

## 4. Remarks (none changes a result); status in the final version of 15:05 Pacific: R2, R3, R5, R6, R7, R8 are repaired there. R1 and R4 are repaired in the delivered folders `n080_n123` and `n077_n079`
R1. `check_interval`, step "os": the rows use B=tau(h+Z')^2 and need tau>=0. The checker reads tau from the certificate and does not assert the sign. All stored values are >0 (minimum .09997 over all files). `assert tau>=0` is still missing in the final version.
R2. `OneSided`: the a priori bound u_+<=10 is not proved in the code. It holds: u_+<=(.038P/a)(2<Y'^2>+2lam^2)=2V_0+.0616P/a<=2V_max+.0616P/Q, and P/Q<=1.75 in the certificates. Add an assertion.
R3. `row_form`: the conditions on p_0 are asserted for the float p_0, then p_0 is rounded to a multiple of 1/10 (difference 1e-15). Assert them for the rounded number.
R4. `Weight.certify`: the test u_1 l<=R_1 uses the lower end of the ball l (should be the upper end), and the mesh starts at the lower end. Harmless: path() keeps a relative margin 1e-12, the radius of l is 1e-38. Unchanged in the final version.
R5. `scalar_checks.py` runs over n=90..115 and t<=2.36. The certificates go up to n=123, and the first rounds of `refine` use the inequalities up to t_max=1.32 sqrt(6(n+1)alpha/(pi(n+2)))=2.41 (n=90,
    alpha=1.763 from the interior position). I ran the same tests for n=90..123 and t<=2.49: all right. The final version uses these ranges.
R6. `coef_majorant_ok`: exact up to i=400; "monotone afterwards" has no proof in the text. It is one line: with j=k+2i the sign of a_{i+1}/a_i-r_{i+1}/r_i is that of (i+3/2)(i+7)j^2-(j+2)(j+1)(i+1)(i+6)
    =132+22i-2i^2 (k=8), 258+70i+4i^2 (k=10), 420+130i+10i^2 (k=12), 618+202i+16i^2 (k=14). So for k=10,12,14 the ratio a/r increases from 1, for k=8 it decreases from i=16 on to its limit 1.458>1.
R7. By default the checker reads two cache files (cache_w.txt: values B of the weights, cache_cblock.pkl: exact contraction blocks). With NOCACHE=1 they are recomputed. A proof run must use NOCACHE=1.
R8. SYSTEM.md 14 says that nothing is assumed about the solver: right. The division of the numerator of (12.1) by the lower bound B_* needs a numerator >=0: it is, because B>=0, G_0,V_0>=0 and xi u-c_*u^2>=0 on [0,sqrt Z-1/2];
    this sentence is missing.

## 5. Weakest points
- The rows rest on the external facts F1-F4 (Letwin, Kipp-Milman, Prop. ent, Prop. fourth), as in the paper.
- Several scores of the reviewed version are just below 1 (.999423 at n=98) because the intervals are not subdivided further; the distance is still 10^6 times larger than any rounding effect (differences of 1e-14 between two evaluations).

## 6. Not checked
- F1-F4 (taken as given); the solver side (search, row LP) is irrelevant for the proof and was only read.
- I did not run the checker for all 34 files (its author does this); I ran it for n=116 and n=123 with my second evaluation of the residuals.
- The nonsmooth limit in 12.1 was checked by hand only.
