Curated by Paata Ivanisvili

# N047/N052, Theorem H (every d >= 3, 4/3 <= s <= 1.3712): hostile audit

Target: `n047_H_audit_version/constructor_H_all_d.md` (md5 e60be8c2382ed6544cd4f7d493f52754), `reduction_R9_S3.md` Section 7 (md5 b457f14f0a99e3a90f2bee388c218800), `constructor_R_NR1.md` (md5 f92344fab2581644120324667c7377a3), programs in `code/`. Started 30 December 2026, 14:43 PST.
Role: hostile auditor. No blind report and no other audit of this target was read. Programs: `n047_H_audit_hostile_code/`.

## Verdicts

**Overall: Theorem H is VALID** (computer-assisted). No fatal gap, no error in the program. Two texts have to be completed (Theorem R' for all d >= 3 and rho >= 0; one wrong remark), the rest is cosmetic: **VALID WITH FIXES** for the written version.

| claim | verdict |
|---|---|
| (1.5), (1.6), (4.1), (4.2) | VALID (recomputed) |
| Lemma 1 (Fourier transform of G_j, j = 0, p <= 2, th -> 1) | VALID |
| Lemma 2 | VALID |
| Lemma 3 (additional dimensions, n -> oo) | VALID |
| Lemma 4, (3.3) = limit of the energies; Lemma 5 | VALID |
| Proposition A (only m >= 0) | VALID |
| Section 5 (x, 0, infinity) | VALID; one constant in the text is twice the one in the program (harmless) |
| Lemma 6 (s' = 4-s to s' < 4-s) | VALID; the cancellations at x and at infinity are exact for all exponents |
| Theorem R' for k = 2, every d >= 3, rho >= 0, H from (1.2) | VALID WITH FIXES: true, but written for d = 3, real rho, another class of H; complete text in issue 1 |
| verify_A.cpp, ends.h, iv.h | sound (read line by line) |
| certificates a, b, c, d | c, d: run completely by me, all 84 tasks VERIFIED each; a, b: tight modes run by me, the rest checked through the logs |
| Theorem H; 1 < s <= 1.3712 in every dimension d >= 3 | VALID, given [CI] |
| Section 9, Remark 3 ("s >= 4/3 is used nowhere") | false, harmless (issue 3) |

## Log of the audit (step - what I checked - result)

### Step 1. The form (1.4)-(1.6), Lemmas 1, 2 (attack point 1)

* (1.5), (1.6) recomputed: (y-x).(y-z) = (X-T+D^2)/2, (z-x).(y-z) = (X-T-D^2)/2, q+n_0 = p. Correct.
* **Lemma 1.** The formula for (|Y||Z|)^(p+q)K_th, the t^j-coefficient ((q)_j(2th)^j/(2q j!))F_j' and the decay of F_j recomputed: correct. (2.1): substitution u = e^(2w) gives the Beta integral; for real xi the right side is [Gamma Gamma - conjugate]/(4i Gamma(nu)), which is meromorphic in nu with poles nu = p-2n +- i xi only, so the continuation from nu > p to nu = q > p-2 along the REAL axis is legitimate for xi > 0; the subtracted function (1/2)sgn(w)e^((p-nu)|w|) has the transform xi/((nu-p)^2+xi^2), and for nu = q < p the two contributions of e^((p-q)|w|) and e^(-(p-q)|w|) combine as stated. Correct.
  Sign: theta(r+2)-theta(r) = arg(r+i y)+arg(r+1+i y) < pi if and only if r+1 > -r, that is r > -1/2; here r = (nu-p)/2 >= -(p-q)/2 > -1/2. Correct, and p <= 2 is used exactly here. (theta(r+1)-theta(r) = arg(r+iy) as an identity of continuous functions: both sides tend to 0 for r -> +oo.)
  th -> 1: D_th^2 >= D^2/2 in both cases, |(f_y-f_z)(X-T)| <= C D^2 on compact sets off x, so |K_th| <= C D^(-2q)+C; dominated convergence. Correct. xi = 0: int G_j = 0. Correct.
* **Lemma 2.** Correct (b < q <= 1 gives 0 <= theta(r+b)-theta(r) < pi/2; the lift (y,sqrt tau) is legitimate).

### Step 2. Lemmas 3, 4, 5, Proposition A (attack points 2, 3)

* **Lemma 3.** The mixed terms are exact (D, T, H are constant on S_k as seen from R^d). Two spheres: the law of v.v' has the density c_n(1-t^2)^((n-3)/2), the kernel is continuous for |t| < 1 and O((1-|t|)^(-q)), q < 1: the averages tend to the value at t = 0, also for k = l (D^2 = 2h_k^2 there, and (f-f)(X-T) = 0). Energies finite for n > 2q+1, 2q < d. Correct. The dimension d enters only through 2q < d.
* **Lemma 4, (3.3).** kk(u) = (1/2q)F_0'(u/2) is even, int kk = 0. With the cut-off eta_L the energy is -(1/2)int int kk(t-t')(eta(t)-eta(t'))^2; the jump at t = 0 gives -int_0^oo u kk(u)du, the slope 1/L gives O(1/L). Iterated integral: int_0^oo dt int_0^oo kk(t-t')dt' = -int_0^oo dt int_t^oo kk = -int_0^oo u kk(u)du. **The two numbers agree**, so (3.3) is the limit of the energies (the double integral is not absolutely convergent, therefore this point had to be checked). For y in supp m the potential converges absolutely: the coefficient of tau^(-p) is X^(-q)(p-q-n_0)/(4q) = 0. Correct.
* **Lemma 5.** The derivative was recomputed term by term; (3.3) = (3-2^(2-q))/(2q(1-q)) recomputed. Correct.
* **Proposition A.** Correct; it needs m >= 0 (for int S dm >= 0 and c >= 0).
* (4.1), (4.2): recomputed from (1.5), (1.6), (3.2). Correct. H*(y) = W^(-s/4) sum C_i((1-a_i y_1)^2+a_i^2|y_perp|^2+tau_i W)^(-q). Correct.

### Step 3. Own program for S, first comparison (attack point 7)

`own.h`: quadruple precision, own formula without symmetrization, 2A(y,z) = f_y (y-x).(y-z)D^(-2q-2)+(n_0f_y+H(y))D^(-2q)/(2q)-n_0f_yT^(-q)/(2q)+(y <-> z), general (s,s',e). Compared with `verify_A` (mode P) at 1600 random points of all regions and all four certificates: outside |y| < 1/16 the largest difference is 2.8e-10 (inside the enclosures); for |y| < 1/16 the program prints the value without the remainder of its midpoint rule; there own < program at all 69 points where my value lies outside the printed interval, by at most 2.9e-6, and at each of them the difference is not larger than the remainder EXTRA (mode D) which the program subtracts; for |y| -> 0 the ratio tends to 1, so this remainder is needed and is sharp.

### Step 4. Theorem R' for k = 2 and EVERY d >= 3 (attack point 6)

I went through Sections 1 to 5 and 7 of `reduction_R9_S3.md` with d >= 3 arbitrary.
* *Quoted results.* [CI, thm:small], [CI, prop:main], [CI, lem:JN] are stated for all d >= 3, s in (1,d-1) not an integer under (H) "s <= 3 or ..."; for s in (1,2) (H) holds in every dimension. The constant of prop:main depends on d, s, kappa only, 0 < kappa < 2(k-s) = 4-2s; here kappa = s'-s, so this is s' < 4-s. The dimension enters the rest of the proof only through e_1 < sigma < 2 < d (mollification in Lemma 5.1) and s' < 8/3 < d (local integrability). So d = 3 is nowhere used in Sections 1 to 5, 7.
* *Lemma 3.2* (all three regions, sums over R <= 1 and R >= 1), *Lemmas 4.1, 4.2, 5.1*: recomputed, correct. (P) is applied only to rho_eps = phi_eps*(mu restricted to F) >= 0, so it is enough to have (7.4) for rho >= 0. It is stated for real rho; see issue 1.
* *(M) for G_2* with Y = |y|^(-e)|z|^(-e)K_{s'}(y-z): all cases of (2.1) recomputed; tau = e < 3D-2s = s'+2e-s.
* *(M) for G_5 with the H of (1.2)*, own derivation. a(x,y) := h_1(x;y)|y|^(-e), Phi = |z|^(-e){a(x,y)phi(y-z)-a(y,x)phi(x-z)}, M_1 = max(|x|,|y|).
  (A1) comparable |x|, |y|: |a(x,y)| <= C|x-y|^(-s-1)M_1^(-e), |a(x,y)-a(y,x)| <= C|x-y|^(-s)M_1^(-e-1) (main term: |x-y|^(-s-1)(|y|^(-e)-|x|^(-e)); H-part: C^1, homogeneous of degree -s-1-e, 0 for x = y).
  (A2) |y| < |x|/8: |a(x,y)| <= C|x|^(-s-1-e)(|x|/|y|)^e, |a(y,x)| <= C|x|^(-s-1-e)(|x|/|y|)^(s+2-s').
  (I): <= C R^(-2e)r^(-s)r_2^(-s') if r = |x-y|, <= C R^(-2e)r_2^(-s-1)r^(1-s') otherwise. (IIa): z small: C R^(-A)(R/R_1)^e(R/|x-y|)^s; y small: C R^(-A)(R/R_1)^tau(R/|x-z|)^(s'-1), tau = max(e,s+2-s'). (IIb): z far: theta = e+s'-1; x far: theta = s+1 and theta = e+2s'-2; the remaining factors are q with the same tau and e_0 = max(s,s'-1) < sigma.
  Needed: tau < s'+2e-s and theta > s. From (7.2), 2e > 2s-s' and s' > 2: s'+e > s+s'/2 > s+1 and 2s'+e > s+3s'/2 > s+3, and only > s+2 is needed. **So for this H the decay condition in (7.3) follows from (7.2)**; no closeness to the limit values is needed.
* h_0(x;y)|y|^(-e) = h_1(y;x)|x|^(-e): recomputed; it needs only that H depends on |y|, |y-x|, which holds for (1.2).
**Result: Theorem R' is correct for k = 2, every d >= 3, with (7.4) only for rho >= 0 and with H as in (1.2).**

### Step 5. Section 5, the three ends (attack point 4)

* At x: B(x) = 0 because each bracket is T_k^(-q)(p-q-n_0)/(2q) = 0; |X^(q-p)B| <= C|y-x|^(3-2s), so s < 3/2 is needed. K_1 correct. Mode X bounds the derivatives of B in y_1 and in r^2 on the box and all the rest: correct.
* At infinity: R1 to R7 of the program compared with the terms of S: correct (the positive terms of the tail are dropped).
* At 0: k_0, the homogeneity a_0-2q+s/2 = 0 and F_0(ry) = F_0(y) correct. C_2: |(X-T)^2-4y_1^2| <= D^3(4+D), |z^(-p-1)-1| <= 4.44D, so the first difference is <= (p/2)(4.01+17.8)D^(1-2q) <= 13D^(1-2q); (p/2q)(f_y+f_z-2) gives <= 1.8D^(1-2q); H gives (L_H/q)D^(1-2q). So C_2 = 15.1+L_H/q is right. The constant term is 2((1-q)/q)(1+small); the program uses 2.05(1-q)/q, the text 4.1(1-q)/q (both valid). C_5: correct. Truncation of F_0 to -70 <= k <= 45: correct. The period r = 0.6 > 1/2 fits into the annulus.
* The bound 0 <= 1-|y|^e <= 1 needs e >= 0, that is s >= 4/3. Correct for the claimed range.

### Step 6. Lemma 6, passage from s' = 4-s to s' < 4-s (attack point 5)

Everything recomputed with general p, q, n_0 = p-q, e, j_0 = s+1-e-2q.
* Near x. (i) Ring: the factor of f_y is b_k(y) = (1/2)(X-T)D^(-2q-2)+(p/2q)D^(-2q)-(n_0/2q)T^(-q), b_k(x) = T^(-q)(p-q-n_0)/(2q) = 0 for ALL (p,q): the cancellation is exact and stable. (ii) g: n_0(|y|^e-1)f_y = O(|y-x|X^(-p)) uniformly. (iii) Tail: K0(X,tau)(X tau)^((p+q)/2) = kk(t-t') with int kk = (1/2q)[2F_0] = 0 for all (p,q); so with the density (tau/T_0)^((p+q)/2-1) the potential for X < T_0/2 is minus the integral over tau > T_0; there K0 = -(n_0/4q)tau^(-p)X^(-q)+X^(-p)O(X tau^(-q-1))+O(tau^(-p-q)), and the powers tau^(-(p-q)/2-1) are integrable uniformly. The leading constant is (w_T/q)T_0^(1-p), which tends to (w_T/q)T_0^(q-1). So X^qS = K_1(p,q,e)+O(|y-x|^(1-2n_0)) with a uniform O as long as n_0 <= 1/2-c; n_0 -> s-1 < 1/2. **Stable.**
* Near 0. |y|^(j_0)H* = sum C_i(...)^(-q) -> sum C_i exactly by the choice of j_0; the tail weights h^(2q-j_0) keep F_0 log-periodic for all parameters; the remainder is O(|y|^(j_0)+|y|) since j_0 -> s/2 < 1. At s = 4/3 (limit e = 0, perturbed e = dl) the function |y|^e-1 is NOT uniformly small near 0, but |y|^(j_0)(1-|y|^e) <= |y|^(j_0) is. **Stable.**
* Near infinity. The f_z-terms cancel exactly for all (p,q) (same bracket), the f_y-terms are O(|y|^(-2n_0)), |y|^(2q)n_0|y|^ef_y = O(|y|^(e-2n_0)), e-2n_0 -> -s/2. **Stable.**
* Energy: -w_T^2T_0^(2-p-q)int_0^oo u kk(u)du, tail at 0: 2(2q-j_0)-2q -> 3-2s > 0. Continuous.
* (1.1) holds for (6.1), also at s = 4/3, because e = dl > 0 there. Correct.
* *Own numerical test at perturbed parameters* (`pert.cpp`, quadruple precision, the tail at x by quadrature with the perturbed density, |y-x| and |y| from 2^(-70) to 2^70): see the table at the end of Step 8. S > 0 for dl = 10^(-4) and 10^(-5). For dl = 10^(-3), s = 1.3712 the same sigma FAILS (normalized S = -2.1*10^(-5) at |y-x| = 2^(-14)), because K_1 changes quickly with dl. This does not contradict Lemma 6 ("close enough"), but dl depends on s.
**Lemma 6 is correct.**

### Step 7. `verify_A.cpp`, `ends.h`, `iv.h` read line by line (attack point 7)

* *Intervals.* [-n,h] with upward rounding; the vectorized product gives for both ends the maximum of the four products: correct; inv, sqr, exp, log (round to nearest, then widened by 2^(-50)) correct. Jets: product table, Euler recursion for exp and log (total degree including the s-direction), 1/a and exp for the s-polynomials: correct.
* *Certificate.* Decimals are widened; for c = 0 the program checks |zeta| < 1 or > 1; weights W^(-3(s-s_m)/4), W^(-(s-s_m)/2) as in the text. The rings k >= 70 of the tail at 0 are one ring with b in [0,h_70^2] and the total weight: legitimate also for the s-derivatives, because all w_k(s), w_k'(s), w_k''(s) have a fixed sign.
* *Sn*: S1..S6, k0, k1, B, Q, K1, the tail, H* compared term by term with (4.1): correct. Midpoint rule for the tail rings at |y| < 1/16: remainder (Delta^2/24)(p+1)(p+2)zeta^(-p-3), also for its s-derivative: correct.
* *Sbox* (second s-derivative): the forms with u = D^2/T-1, u2 = D^2/X-1 and omp are identities (X-T = X+(D^2-T)-D^2, -1/2+p/(2q) = n_0/(2q)): correct.
* *Cell test.* Taylor polynomial in (al,be) at s_0 for S and dS/ds, Lagrange remainder of order 7 on the cell for both, (s-s_0)^2 times the lower bound of half the second derivative on cell x interval: this is a correct lower bound for all s in the part. lowpoly: mean value form, correct. Cells on the border of the square around x are divided until they are inside or outside: correct.
* *Coverage.* The cells of one scale are {1 <= max(|al|,sqrt(be)) <= 2}; I parsed the four logs: all scales -30..26 (centre 0) and -24..-2 (centre 1) for all four parts of each interval of s, and the modes E, X, I, O are present and VERIFIED in each log. The four intervals cover [1.3332,1.3712].
* *Mode E.* H on the tail at x is replaced by its maximum for w > 0 and by its minimum for w < 0: upper bound, correct. The constant 4 in the self energy of the remainder of the tail is not explained in the text; it is enough, because K(zeta_k,zeta_l) <= ((p+H(0))/(2q)+small)max(h_k,h_l)^(-2q) <= max(...)^(-2q), so the sum is <= 2w_a^2h_70^(3-2s)/((1-r^(a_0))(1-r^(3-2s))).
* Assumptions on the machine: IEEE arithmetic, exp and log of the C library with relative error < 2^(-50).
**No error found; the program proves (V1) to (V3).**

### Step 8. Own numerical tests

* (2.1), also for j = 0 (analytic continuation): both sides computed for 5 pairs (p,q), j = 0, 1, 2, 5 and 6 values of xi: largest difference 5.3e-15; theta(r+p)-theta(r) in [0.012, 3.137], inside (0,pi) (`lemma1.py`).
* Containment test of the Taylor enclosures of the program (`contain.cpp`: the functions of `verify_A.cpp` against own S in quadruple precision, random cells, random (y,s) in cell x interval, corners included): 2320 tests, no violation; the largest ratio (deviation)/(bound) is 0.987, so the bounds are sharp and the test is not empty.
* Mode T (consistency of Sbox with Sn, author's test) on my own 1600 points: 0 inconsistencies.
* Direct minimization of Q_x[m] over m >= 0 with u(x) = 1, WITHOUT sigma (convex quadratic program; `qp.py`: rings, that is infinite dimension; `qp4.py`: true dimension d = 4, uniform measures on 2-spheres). If Lemmas 1 to 4 or the certificate were wrong, a minimum below kap-A[sigma] could occur. Result: rings: 0.0239, 0.0217, 0.0176, 0.0146, 0.0136 for s = 4/3, 1.3432, 1.3582, 1.3672, 1.3712 (875 rings), 0.0221 and 0.0120 for s = 4/3, 1.3712 (2837 rings); d = 4: 0.0309, 0.0272, 0.0201 for s = 4/3, 1.3482, 1.3712. All larger than kap-A[sigma] (0.0014 to 0.0037), and larger in d = 4 than in infinite dimension, as it must be. The matrices A(.,.) are positive definite in both cases.

**Values of S and kap-A[sigma] by my own program** (limit parameters; normalized S = X^q(W/(1+W))^(s/4)S; per s: 8990 points, |y-x| and |y| from 2^(-60), |y| up to 2^60; "not positive" = 0 in all 20 cases; kap-A with the exact H on the tail at x):
| file | s | min near x | near 0 | middle | far | kap-A[sigma] | lim X^qS at x | lim W^qS at oo | min of F_0 |
|---|---|---|---|---|---|---|---|---|---|
| a | 1.3332 | 2.89e-03 | 2.98e-03 | 2.91e-03 | 3.18e-03 | 0.003764 | 0.004824 | 0.006725 | 0.003068 |
| a | 1.3357 | 2.95e-03 | 3.05e-03 | 2.89e-03 | 3.13e-03 | 0.003683 | 0.004664 | 0.006731 | 0.003049 |
| a | 1.3382 | 2.96e-03 | 3.03e-03 | 2.87e-03 | 3.09e-03 | 0.003592 | 0.004498 | 0.006736 | 0.003032 |
| a | 1.3407 | 2.95e-03 | 3.01e-03 | 2.85e-03 | 3.05e-03 | 0.003488 | 0.004329 | 0.006742 | 0.003014 |
| a | 1.3432 | 2.89e-03 | 3.00e-03 | 2.83e-03 | 3.00e-03 | 0.003372 | 0.004154 | 0.006748 | 0.002997 |
| b | 1.3432 | 1.93e-03 | 1.97e-03 | 1.84e-03 | 2.15e-03 | 0.003846 | 0.003396 | 0.006518 | 0.002080 |
| b | 1.3457 | 2.00e-03 | 2.06e-03 | 1.93e-03 | 2.12e-03 | 0.003768 | 0.003211 | 0.006527 | 0.002059 |
| b | 1.3482 | 2.00e-03 | 2.04e-03 | 2.01e-03 | 2.10e-03 | 0.003678 | 0.003020 | 0.006536 | 0.002038 |
| b | 1.3507 | 2.00e-03 | 2.02e-03 | 2.07e-03 | 2.08e-03 | 0.003578 | 0.002825 | 0.006546 | 0.002018 |
| b | 1.3532 | 1.93e-03 | 2.00e-03 | 1.82e-03 | 2.00e-03 | 0.003465 | 0.002623 | 0.006555 | 0.001997 |
| c | 1.3532 | 1.42e-03 | 1.47e-03 | 1.33e-03 | 1.79e-03 | 0.002305 | 0.002643 | 0.007470 | 0.001583 |
| c | 1.3557 | 1.50e-03 | 1.56e-03 | 1.56e-03 | 1.75e-03 | 0.002225 | 0.002481 | 0.007481 | 0.001561 |
| c | 1.3582 | 1.51e-03 | 1.54e-03 | 1.67e-03 | 1.68e-03 | 0.002135 | 0.002313 | 0.007492 | 0.001540 |
| c | 1.3607 | 1.51e-03 | 1.52e-03 | 1.58e-03 | 1.61e-03 | 0.002032 | 0.002141 | 0.007503 | 0.001519 |
| c | 1.3632 | 1.46e-03 | 1.50e-03 | 1.47e-03 | 1.50e-03 | 0.001916 | 0.001963 | 0.007515 | 0.001498 |
| d | 1.3632 | 6.40e-04 | 6.65e-04 | 5.53e-04 | 9.86e-04 | 0.001757 | 0.001855 | 0.006281 | 0.000734 |
| d | 1.3652 | 7.73e-04 | 7.25e-04 | 6.88e-04 | 9.17e-04 | 0.001683 | 0.001770 | 0.006287 | 0.000725 |
| d | 1.3672 | 8.54e-04 | 7.16e-04 | 8.22e-04 | 8.50e-04 | 0.001601 | 0.001682 | 0.006292 | 0.000716 |
| d | 1.3692 | 8.93e-04 | 7.07e-04 | 7.61e-04 | 7.84e-04 | 0.001512 | 0.001591 | 0.006298 | 0.000707 |
| d | 1.3712 | 6.14e-04 | 6.98e-04 | 6.73e-04 | 6.88e-04 | 0.001414 | 0.001498 | 0.006303 | 0.000698 |
All values are consistent with the verified lower bounds in the logs (checked by script: True). Fine scans (23143 points per s, 2^(-20) <= |y-x|, |y| <= 2^20, then local minimization from the 40 lowest points), minimum of the normalized S: d, s = 1.3712: 5.30e-04; d, s = 1.3632: 5.21e-04; c, s = 1.3632: 1.26e-03; c, s = 1.3532: 1.30e-03; b, s = 1.3532: 1.80e-03; b, s = 1.3432: 1.66e-03; a, s = 1.3432: 2.81e-03; a, s = 1.3333: 2.83e-03. No point with S <= 0 in any scan (0).

**Perturbed parameters s' = 4-s-dl, e = (3s-4)/2+dl** (3584 points per line, |y-x|, |y| from 2^(-70) to 2^70, exact H, tail at x by quadrature):
| file | s | dl | not positive | min near x | near 0 | middle | far |
|---|---|---|---|---|---|---|---|
| a | 1.333333 | 1.0e-04 | 0 | 2.9653e-03 | 3.0089e-03 | 3.0758e-03 | 3.2504e-03 |
| a | 1.333333 | 1.0e-05 | 0 | 2.9617e-03 | 3.0152e-03 | 3.0605e-03 | 3.2419e-03 |
| a | 1.343200 | 1.0e-04 | 0 | 2.9213e-03 | 3.0028e-03 | 2.9392e-03 | 3.0027e-03 |
| a | 1.343200 | 1.0e-05 | 0 | 2.9552e-03 | 2.9976e-03 | 2.9215e-03 | 2.9989e-03 |
| b | 1.348200 | 1.0e-04 | 0 | 1.9281e-03 | 2.0435e-03 | 2.0391e-03 | 2.1443e-03 |
| b | 1.348200 | 1.0e-05 | 0 | 1.9932e-03 | 2.0388e-03 | 2.0168e-03 | 2.1368e-03 |
| c | 1.363200 | 1.0e-04 | 0 | 1.3951e-03 | 1.5028e-03 | 1.4792e-03 | 1.5019e-03 |
| c | 1.363200 | 1.0e-05 | 0 | 1.4544e-03 | 1.4983e-03 | 1.4855e-03 | 1.4985e-03 |
| d | 1.371200 | 1.0e-04 | 0 | 6.0245e-04 | 7.0283e-04 | 6.7055e-04 | 6.9069e-04 |
| d | 1.371200 | 1.0e-05 | 0 | 6.1263e-04 | 6.9856e-04 | 6.7935e-04 | 6.8838e-04 |
| d | 1.371200 | 1.0e-03 | 1 of 378 | -2.1e-05 | 7.5e-04 | 6.2e-04 | 7.4e-04 |
(kap-A[sigma] = 0.001317 for the last line, 0.001414 for dl = 0.) The self energy of the tail at x, computed as an iterated integral by quadrature: 2.39962824 w_T^2 for s = 1.3712; e_0(q) = 2.39962821.

### Step 9. Complete runs of the verification

* Certificate d (md5 cbc160143031e94a4f41300f25692727): I compiled `verify_A.cpp` (g++ 13.3, options of the text) and ran all 84 tasks: 84 VERIFIED, exit code 0, no failure; all 184 output lines are identical with the author's `log_d.txt` (`my_log_d.txt`).
* Certificates a, b, c: modes E, X, I, O (the tight places) and the scales 2^(-24)..2^(-13) and 2^(-2) at x, 2^(-30)..2^(-20) at 0: VERIFIED, the lines of E, X, I, O identical with the author's logs.
* Certificate c (md5 3cb6f2f487533533d1660c2fa85c0aa2, the smallest margin at x): all 84 tasks run: 84 VERIFIED, no failure, all lines identical with `log_c.txt` (`my_log_c.txt`).

## Table of steps

| step | what I checked | result |
|---|---|---|
| 1 | form, Lemmas 1, 2; (2.1) also numerically | correct |
| 2 | Lemmas 3, 4, 5, Proposition A | correct |
| 3 | own S against the program, 1600 points | agree |
| 4 | Theorem R' and Theorem R for every d >= 3; (M) for the H of (1.2) | correct; text to be completed |
| 5 | the ends; constants of mode O | correct |
| 6 | Lemma 6 with general exponents, analytically and numerically | correct |
| 7 | program line by line; coverage of the four logs | sound, complete |
| 8 | scans, energies, containment test, direct minimization of Q_x | consistent |
| 9 | complete runs of certificates c and d, partial runs of a and b | VERIFIED |

## The points that decide the validity (own derivations)

**D1. Positivity of the convex part in all dimensions (Lemma 1).** After the factor (|Y||Z|)^(-(p+q)) the t^j-part of the kernel is a positive multiple of G_j(v-v')t^j, and for xi > 0
int G_j(w)cos(xi w)dw = xi|Gamma(r+p+i y)Gamma(r+i y)|/(2Gamma(nu)) sin(theta(r+p)-theta(r)), y = xi/2, nu = q+j, r = (nu-p)/2 >= -(p-q)/2 > -1/2.
theta(.) = arg Gamma(.+iy) is increasing, theta(r+2)-theta(r) = arg(r+iy)+arg(r+1+iy), and arg(r+1+iy) < pi-arg(r+iy) = arg(-r+iy) because r+1 > -r. So for 0 < p <= 2 the sine is positive. The dimension does not enter: t^j = (Y.Z)^j/(|Y||Z|)^j is positive semidefinite in every R^N. This is why rings at distance h in arbitrarily many new directions are allowed, and in the limit n -> oo their mutual scalar products disappear.

**D2. The critical tail at x, also for p+q < 2.** Let g = (p+q)/2, X = T_0e^(-t), tau = T_0e^(-t'). Then K0(X,tau)(X tau)^g = kk(t-t'), kk(u) = (1/2q)F_0'(u/2), even, exponentially small at infinity, int kk = 0. For the density w_T(tau/T_0)^(g-1)dtau, cut off by eta_L, the energy is w_T^2T_0^(2-p-q)int int kk(t-t')eta_L(t)eta_L(t')dtdt' -> -w_T^2T_0^(2-p-q)int_0^oo u kk(u)du, and this is the ITERATED integral of the uncut density. For p+q = 2 it is w_T^2e_0(q). The inequality A[m]-2 int A sigma_L dm+A[sigma_L] >= 0 holds for every L, all three terms converge: Lemma 4, for the limit values and for the perturbed ones. For X < T_0/2 the potential is -int_(T_0)^oo, so it is X^(-q)(const+O(X^(1-n_0))+O(X^q)): nothing of size X^(-p) or X^(-p+...)log X is left. This is what makes Lemma 6 true.

**D3. (M) for G_5 with H from (1.2), every d >= 3:** bounds (A1), (A2) and the three regions in Step 4; the only inequalities needed are s'+e > s+1 and 2s'+e > s+2, and both follow from (7.2).

## Issues

**Fatal:** none.

**To be fixed (complete texts).**
1. `reduction_R9_S3.md`, Section 7: the theorem is stated for d = 3, real rho and H = sum |y-x|^(-l)w(|y|), but it is used for every d >= 3, for rho >= 0 and for H from (1.2). Replace statement and add the proof of the new part:
 "**Theorem R' (k = 2, every d >= 3).** Let d >= 3, 1 < s < 2, let (7.2) hold, and let H satisfy (7.3) or
 (7.3') H(y) = sum_(i<=N)C_i(|y-a_i e_1|^2+tau_i)^(-(s'-1)/2), C_i >= 0, a_i real, tau_i > 0.
 Suppose that there is omega_0 > 0 with Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}). Then every nice reflectionless measure for this s in R^d is zero.
 *Additions to the proof.* (a) The results quoted from [CI] hold for all d >= 3 and s in (1,2), because (H) contains s <= 3; in Lemma 5.1 one uses e_1 < sigma < 2 < d, and |y-z|^(-s') is locally integrable because s' < 4-s < 3 <= d. (b) Condition (P) is used only in (5.1), for rho_eps = phi_eps*mu_F >= 0; so it is enough to require it for rho >= 0. (c) Under (7.3') H depends only on |y| and |y-e_1|, and H(x;y) = |x|^(-s-1)sum C_i(|(y-a_i x)/|x||^2+tau_i)^(-(s'-1)/2) is C^1 on (R^d minus {0})^2 and homogeneous of degree -s-1. Put a(x,y) = h_1(x;y)|y|^(-e), so Phi = |z|^(-e){a(x,y)phi(y-z)-a(y,x)phi(x-z)}, and M_1 = max(|x|,|y|). If |x|, |y| are comparable, then |a(x,y)| <= C|x-y|^(-s-1)M_1^(-e) and |a(x,y)-a(y,x)| <= C|x-y|^(-s)M_1^(-e-1), because the H-part of a(x,y)-a(y,x) vanishes for x = y. If |y| < |x|/8, then |a(x,y)| <= C|x|^(-s-1-e)(|x|/|y|)^e and |a(y,x)| <= C|x|^(-s-1-e)(|x|/|y|)^(s+2-s'). Put tau = max(e,s+2-s'), e_0 = max(s,s'-1) < sigma.
 (I) r = |x-y|: |Phi| <= C R^(-2e)r^(-s)r_2^(-s'); r = |y-z| or |x-z|: |Phi| <= C R^(-2e)r_2^(-s-1)r^(1-s').
 (IIa) z small: |Phi| <= C R^(-A)(R/R_1)^e(R/|x-y|)^s; y small: |Phi| <= C R^(-A)(R/R_1)^tau(R/|x-z|)^(s'-1); x small: the same with |y-z|.
 (IIb) z far: |Phi| <= C R^(-theta)R_2^(theta-A)q, theta = e+s'-1; x or y far: the same with theta = min(s+1,e+2s'-2); q as in the definition of MM with these tau, e_0.
 By (7.2) 2e > 2s-s' and s' > 2; so s'+e > s+s'/2 > s+1 and 2s'+e > s+3s'/2 > s+2. Hence tau < s'+2e-s = 3D-2s and theta > s in all cases, and (M) holds."

2. `constructor_H_all_d.md`, Section 1, remark (ii): the sentence on m_0 may be replaced by "m_0 = s'-1 satisfies the condition in (7.3) for all s', e with (1.1), because 2e > 2s-s' and s' > 2 give s'+e > s+1 and 2s'+e > s+2." (Then no closeness to the limit values is needed at this place.) Refer to (7.3') of item 1.
3. Section 9, Remark 3 ("Where s >= 4/3 is used: nowhere") is wrong. Replace by: "s >= 4/3 is used only to have e = (3s-4)/2 >= 0: e > 0 is required in (1.1) for the values (6.1), and 0 <= 1-|y|^e <= 1 is used at the end 0 (mode O)."

**Cosmetic.**
4. After (6.1) add: "(dl depends on s and on the certificate. Numerically, for certificate d and s = 1.3712, (3.4) holds with the sigma of the proof for dl = 10^(-4), but not for dl = 10^(-3).)"
5. Section 5, end 0: the program uses 2.05(1-q)/q where the text has 4.1(1-q)/q (twice). Write 2.05 in the text; both are true, since f_yT^(-q)+f_zX^(-q) <= 2.05.
6. Section 8, mode E: add "The self energy of the rings k >= 70 of the tail at 0 is at most 2w_a^2h_70^(3-2s)/((1-r^(a_0))(1-r^(3-2s))), because K(zeta_k,zeta_l) <= ((p+H(0))/(2q))max(h_k,h_l)^(-2q) and (p+H(0))/(2q) < 1; the program uses 4 instead of 2."
7. Mode O needs r > 1/2; the program does not test it (all four files have r = 0.6). The logs should contain a check sum of the certificate file.
8. The set of s for which every nice reflectionless measure is zero is open ([CI], end of the proof of thm:zero). So Theorem H gives in addition an eta_d > 0 (not explicit) with the same statement for 1 < s < 1.3712+eta_d. This can be added as a corollary.

## 1. Does Theorem H answer the question of the sheets, what is open?

N052(a) asks whether mu = 0 for every nice reflectionless measure and EVERY non-integer s. Theorem H gives "yes" for 4/3 <= s <= 1.3712 in every dimension d >= 3; with [CI] this is the whole range 1 < s <= 1.3712 (and, since the set of good s is open, a little more). No lower mass bound and no boundedness on L^2(mu) is assumed, as in the question. For N047 the maximum principle follows for these s by the argument in [CI, Section "The maximum principle"], which uses only the statement for the given s and Theorem E of [MP] (0 < s < d-1).
Compared with what is on the sheets: for d >= 4 the interval [4/3+eta_d, 1.3712] is new, and for the first time the range beyond 4/3 is explicit. For d = 3 nothing new is obtained (1 < s <= 7/5 and a little more is on the sheet, by constructor R's certificate); but the proof is a second, different one for s <= 1.3712. Still open: non-integer s in (1.3712,d-1) for d >= 4, except right of integers n (under the condition on (n,d)) and left of d-1; for d = 3 the s between 7/5 and a neighbourhood of 2. By the numbers in the text this class of forms ends near s = 1.385 (numerical, not checked by me).

## 2. Novelty and credit

Short search (two queries): the most recent sources (Tolsa's ICM 2026 survey, Question 4.10; Eiderman's seminar abstract of 7 December 2026; Chen, Liu, Liu, arXiv:2609.32179) list the maximum principle for 1 < s < d-1 and the classification as open; I found no result for non-integer s in (4/3,d-1) outside this project. Credits to give: the question and the notion (Jaye, Nazarov), the maximum principle and the compactness argument (Eiderman, Nazarov), the three-point form (R10) and the weight |y|^(-e) (constructor R), the reduction Theorem R, R' (constructor S3), the density estimate (3.1) ([CI]). New in this text: positivity of the convex part in all dimensions by Gamma functions (Lemma 1; related to the multipliers beta_l of [CI, Theorem identity], but without the dimension), test charges in additional dimensions, the scalar criterion and its certificates. The expansion in powers of t = cos(angle) with positive definite coefficients, valid in all dimensions at once, is the setting of Schoenberg's theorem on positive definite functions on all spheres (Duke Math. J. 9 (1942), 96-108); this should be mentioned.

## Not checked

[CI] itself (only the statements used and the places where the dimension could enter); the certificates of `constructor_R_NR1.md` (read only for the origin of the form); the complete runs for certificates a and b (I parsed their logs and tested the program on them, see Steps 7, 8); the numerical background at the end of Section 8 of the text; `mkcert.py`, `optH.py` and the other programs that only produce the certificates.

Finished 30 December 2026, 15:50 PST.
