Curated by Paata Ivanisvili

# N112, dimensions 65 to 76: hostile second reading of `PROOF_strip.md` and of the programs

Started 2026-12-30 02:36 PT. Reader: second hostile reader (own machine). Object: `PROOF_strip.md`, `NOTE_VT.md`, `NOTE_STRIP.md`, [S] = `docs/SYSTEM.md`, [P] = `docs/PROOF_n14_n40.md` and the programs in `code_65_76.tgz`.

## 0. Verdicts
(Final state 2026-12-30 03:37 PT. PROOF_strip.md in the version of 03:26 PT, md5 c6de01ba56382e214de7cbd9c25fbee5; package check_65_76_final.tgz, md5 000409b16b9ea36afe9554ef3952b663.)

| statement | verdict |
|---|---|
| Lemma 1 (C(K), a(K) affine invariant), (1.1), range 0 < a <= a_n | VALID |
| Lemma 2 = NOTE_VT (radial variance), its use in 2.3 (a) | VALID |
| C(K) < 1.32 (n = 66 to 76), C(K) < 1.35 (n = 65) | VALID, own second proof |
| closed windows: no solution with a in [Q,P] | VALID; for all n = 65 to 76 confirmed by a second, independently written program |
| Lemma 3, (4.1), (4.2) = NOTE_STRIP (1), (2) | VALID |
| Lemma 4, Lemma 5 | VALID |
| Theorem 6 (cover) and hypotheses (A), (B), (C) for n = 65 to 76 | VALID; own cover test |
| **Theorem for n = 65, ..., 76** | **VALID WITH FIXES** (Section 6: number 0 is done; 5 and 8 are to be fixed; 4 is a missing paragraph). The fixes concern text and package, not the truth of a statement. Relative to the outside theorems; Letwin's theorem is proved again in `VARIANCE.md` Section 3, which I checked line by line |

No fatal issue was found. The one gap of the delivered package (V <= 2.895 Delta was not proved in it) is closed by reader B's `line0.py` and, independently, by my `line0_second.py`.

## 1. Table of steps
("ok" = I derived the formula again by hand and compared it with the program line.)

| step | what I checked | result |
|---|---|---|
| [S] 2.1, PROOF_strip Lemma 1 | C(K) = bc, a(K), A = exp(-a-delta), E_mu t = E_mu t^3 = 1/b, b >= 1, invariance under GL(n) | ok |
| [S] 2.2 | (2.1) at the maximiser; first variation tr[(Id-F)B]/n; both signs; (2.3); (i)-(iv); `entry.interior` | ok |
| Lemma 2 (NOTE_VT) | both cases, r = 8, p -> 0, monotone in p, threshold .43 for c_e = 5.568 and 5.36; use for the whitened gauge law; `entry.refine` | ok |
| [S] 2.3 (a)-(i) | all inequalities, `entry.refine`, `A2_bound`, `excess` | ok (one rounding remark, issue 2) |
| [S] 2.5 (C < 1.32, C < 1.35 for n = 65) | (2.4), kernel, delta_2, D_4, Hoelder, V_z, `lemmas.L3` | ok; own program `cbound_second.py`: largest right side .99853 (n = 66), .96765 (n = 65, C = 1.35) |
| [S] 3.1-3.6 | (0.1), (0.1+), Delta <= p, (3.1), (3.5), (3.7); limit from smooth bodies; the lines V <= alpha Delta + beta n | ok; one intermediate line of 3.3 was wrong as written, the result is right (issue 1); 2.895 (issue 0); limit (issue 4); own proofs `line0_second.py`, `vlines_second.py` |
| [S] 4 | (4.2)-(4.5) with the corrected numerator, monotonicity, `slices.parity` | ok |
| [S] 5.1-5.8 | (5.1)-(5.7), weights, D_W, operator norms, `slices.py` | ok (one missing remark, issue 3) |
| [S] 6 | ODE of the moments, positivity, integration by parts, `Heat` | ok |
| [S] 7 | kernel of Delta^2R^2, L1, Schur test, (7.2), (i)-(iv), (T1)-(T3), `tail.py`, `kernels.py` | ok |
| [S] 9.1, 9.2 | slices as matrices, N, Bessel rows, Fisher blocks, angle c_h | ok; all entries tested by brute force with explicit tensors; own program |
| [S] 10 | (R1)-(R7), (R6') | ok; own program gives the same coefficients |
| [S] 11 | (S0)-(S2), (11.1), gap, 11.3, `plane_ok` (three cases of the minimum over Z') | ok; own proof of (11.2) by tangents (`plane_true`) for all planes |
| [S] 12 | (12.0), (12.1), (12.2), p_0, `rowcheck.py` | ok; own proof `majorant2.py` for all rows of all n |
| [S] 13 | (13.1), (13.2), 13.2 with F7, 13.3, 13.4, `even_range` | ok; own program `caps2.py`, v_1 = .22 for all n (issue 6) |
| [S] 14 | residual estimate, order of the steps in `prove.check_interval` | ok |
| PROOF_strip Lemma 3, (4.1), (4.2) | signs, use of n log b >= delta, P or Q according to the sign of w-1, y = p/a because u < 2, `cbound.py` | ok |
| scalar inequalities L1, L2 (a)-(i), L7 of [S] | n = 65 to 76 | ok; own proofs `tails2.L1_ok`, `scalars_second.py` |
| [P] 1-5, 7, 8 and `cov1/verify_cov.py`, `rig.py` | every formula, coefficient by coefficient; which of them depend on n: only n >= 5 or 7 or 14 is needed (kernel of F^2, |t_j| decreasing, exponent of H_P); C_max(n) of Lemma 10.2 is not used | ok for 65 to 76 |
| [P] 6.1-6.4, 6.6, [L], [T] Lemma 2 (t2), [V] Section 2 | all steps; scalar facts (T3), (T4), (e1)-(e3) by own program `transport_second.py`; [V] implies 5.568 and 28.223, so 6.5 is not needed any more | ok |
| PROOF_strip Theorem 6 | logic of the cover | ok; own test `cover2.py`; altered input is refused by `check.py` (Section 3) |

## 2. Derivations written out (the points that decide the validity)
**2.1 The link between the two positions.** c_K := h_K F(rho^m) with the probability mean F on the equator, A := <rho^n>, I := <rho^m>, f := rho^m/I, z := Ff, b := I/A. Then h_K z = c_K/I =: c, so C(K) = c_K/A = (I/A)(c_K/I) = bc. By definition p = (n/2) log<h_K^2> - log A = n log c + (n/2) log<z^-2> - log A and a = (1/2) log det S - log A = -delta - log A. So
 n log C = n log b + n log c = n log b + p - a - delta - (n/2) log<z^-2>. (*)
This is an identity for every solution. Upper bound: <z^-2> >= <z>^-2 = 1. Lower bound: n log b - delta >= 0 (maximality against the image with S = Id, [S] (2.1)), p >= Delta > u_* a, and z^-2 - 1 + 2(z-1) = (z-1)^2(2z+1)/z^2 <= 8(z-1)^2 for z >= 1/2. So n log C >= -(1-u_*)a - 4n<(z-1)^2> and n^2<(z-1)^2> = a V_0 <= a V_max.
**2.2 (4.1).** E_mu t = E_mu t^3 = 1/b gives E_mu (t^3-3t+2)/2 = 1 - 1/b = beta. On [0,beta_m] the convex function -log(1-beta) lies below its chord kappa beta. So n log C/a <= n kappa beta/a + p/a - 1 - delta/a. Every term is a coordinate of the model or is bounded by the chord rule; the sign of delta/a is negative and dl = delta/a is the coordinate itself, so no bound of delta is needed. From n log C <= (w-1)a follows the maximum over [Q,P]: at P if w >= 1, at Q if w < 1. Both programs do this.
**2.3 Direction of the exclusion.** For every solution there is Delta <= p with 1 <= Phi_Q(Delta/a) for 0 < Q <= a, Phi_Q increasing. A certificate proves p/a <= u or, in a slice y_1 <= p/a <= u, Delta/a <= u'. If Phi_Q(u) < 1 or Phi_Q(u') < 1, there is no solution there. Steps with the additional constraint Delta/a >= u_*, Phi_Q(u_*) <= 1, use only 1 <= Phi_Q(Delta/a). No step uses its own result: `vol` needs only entry constants; u < 1.6 is asserted before y = p/a is used; delta_+ and V_max from the step cb are bounds for all solutions with a in [Q,P]; bounds inside a slice are forgotten afterwards.
**2.4 Lemma 2.** q(M) = Var<MX,X> with 0 <= q <= 8|.|^2. In the plane of u = Id/sqrt(n), w = E/|E| the Gram matrices (p,k;k,r) and (8-p,-k;-k,8-r) are >= 0. Maximum of np + 2 sqrt(n) e k + e^2 r: for r <= 8-p increasing in r, for r >= 8-p decreasing because (8-p)/(8-r) >= (8-p)/p >= (8-c_e)/c_e > e^2/n. So the maximum is at r = 8-p with k^2 = p(8-p). It increases in p up to c_e for the same reason. The bound c_e needs an even law; the gauge law of K is even, log-concave, and S^(-1/2) makes it isotropic. The orthogonality u, w needs tr S = n. (Without the information p <= c_e the maximum over p is at p = 8n/(n+e^2) and gives Letwin's 8(n+e^2); here p <= c_e < 8n/(n+e^2) because e^2 < n(8-c_e)/c_e.)

## 3. Cover of all solutions: proof
Let n be in {65,...,76} and let K_0 be a solution (a convex body with the property that is not an ellipsoid).
1. **a > 0.** Both sides of the statement are affine invariant, so let C_K = Id. The uniform law on K_0 has E|x|^2 = n/(n+2). Among bodies of volume kappa_n A the ball of radius A^(1/n) minimises E|x|^2, with value (n/(n+2))A^(2/n), and it is the only minimiser. So A <= 1, a = -log A >= 0, and a = 0 only for the ball, i.e. for ellipsoids. The equality case is therefore excluded by the definition of a solution, not by a window.
2. **a <= a_n** ([P] 6.2 for the uniform law; scalar facts proved again by `transport_second.py`). Both programs assert P_N >= a_n in ball arithmetic. So large a is covered: a in (0,P_N].
3. **Windows.** They are closed intervals, Q_1 = 0, P_i = Q_{i+1} (equal strings in the file), so every a in (0,P_N] lies in at least one of them, common end points in two.
4. **Closed window [Q,P].** The statement is proved for all solutions with Q <= a <= P, a > 0, end points included: the estimates use only a <= P and, for Q > 0, Q <= a (in 1 <= Phi_Q and in zeta = 1/a <= 1/Q). For Q = 0 no quantity 1/a is used (no radial cells, no zeta), and Phi_0(u) = 593u/400 is the bound for all a > 0. So the neighbourhood of the ball is closed by the first windows [0,.0001], [.0001,.002], ...; no local argument and no box around (C,s) = (1,1) is needed.
5. **Open window [Q,P], Q > 0.** (*) and (4.2) hold for every solution with Q <= a <= P, end points included. So (C(K_0),a(K_0)) lies in the closed rectangle [C_lo,C_hi] x [Q,P]. C and a are invariants, so they are the numbers of the image K_1 in the covariance position.
6. **iota.** 0 < iota <= min(C^(-m/n),C^(1/n)) <= 1; the records are required to cover [0,2], more than necessary.
7. **Records.** Cells, iota-intervals and boxes are closed. By s = exp((a - log C)/n) and Lemma 4 the pair (C,s) lies in the closed box of every record whose cell contains (C,a). In the box the certificate uses only non-strict inequalities L' <= C <= H', u <= s <= v, i_1 <= iota <= i_2. So boundary points are treated. a+q_0(...) <= 0 with a > 0 is the contradiction. An "empty" record says that no iota in [i_1,i_2] satisfies 1/(H'v) <= iota <= min(1,L'^(-m/n),H'^(1/n)), or 7.2 ([P] (2.1)-(2.6)); 7.2 (2.5) excludes only non-balls, which is enough here.
8. **Hypothesis (C)** is a finite statement about rational rectangles. My test (`cover2.py`, recursive splitting at faces of records, exact fractions, my own C_lo, C_hi) gives for all n = 65,...,76: covered; Lemma 4 holds for all 519 records; if any single record is removed, a hole appears (519 of 519).
9. **Altered input** (n = 72): one record removed (19 of 19 cases), a_0 of a cell +.001, one end of an iota-interval +.001, iota only up to 1.99, C_hi enlarged: `check.py` refuses. One record with altered a, s-range, C-range, sign of W3, p22 = 0, iota-interval, c_e: both `verify_cov.py` and `verify2_cov.py` refuse.
So no value of (a, C, iota, s) is missed. The numbers p, delta, b, z belong to the interior position only, s and iota to the covariance position only; they are never compared.

## 4. Interior position: rigour of prove.py, independent program
**4.1 Is `prove.py` rigorous?** Yes. Every number that enters a conclusion is a ball (python-flint, 128 bits) or an exact rational. Floats occur only as choices: multipliers and their eigenvectors (used as exact dyadic numbers), grids, the start values of bisections, v in `rowcheck`, the planes of 11.3 (LP solver, issue 5), the candidate angles of the caps. Each choice is proved afterwards in balls. Bounds of all 277 coordinates (n = 72) are set before they are used in (14.1). I checked the order of the steps, the reset of the bounds inside slices, and `drop_rows`. My run of the delivered `check.py`: 72 to 76 COMPLETE; final package from the packed files: see 4.4.

**4.2 Brute force test of the exact algebra** (`brute_test.py`, `brute_blocks.py`). Trace-free tensors T_4,...,T_16 as sums of powers of isotropic vectors, exact quadrature on the sphere, n = 3, 4, 5: D_ijk(x), means, linear projections, <tr D_iD_jD_k>, <tr D_iD_jD_kD_l>, <z_iz_jz_k>, <z_iz_jz_kz_l>, w_j/e_j: 247 comparisons for each n, no deviation. Contraction blocks of all orders m <= 12 against explicit tensors (n = 3; n = 4 up to m = 8): no deviation. The coefficients are rational functions of n.

**4.3 Second program** (folder `second_interior/`, own derivation; it calls no function of the first program; common data files: the certificate, `kernels.json`, `vlines.json`, the planes A, B, C; all of them are only numbers and are proved again). Differences of method: own exact algebra (closed formula for D_ijk, own trace polynomials), kernels by Bernstein coefficients, (11.2) by tangents in Z', (12.2) by 3x3 matrices, tubes with another grid, residual estimate with intervals, multipliers corrected by least squares where necessary. Limit of the independence: I had read the first program before, and the order of the blocks, the grids and the numbers of iterations are the same, because the multipliers of the certificate belong to them. Formulas and code are my own.

| n | closed windows | open windows, my intervals for C | result |
|---|---|---|---|
| 65 | 18 | 19, C in [0.9659,1.0619] altogether | ALL WINDOWS VERIFIED |
| 66 | 18 | 17, C in [0.9660,1.0540] altogether | ALL WINDOWS VERIFIED |
| 67 | 19 | 16, C in [0.9661,1.0469] altogether | ALL WINDOWS VERIFIED |
| 68 | 16 | 15, C in [0.9661,1.0411] altogether | ALL WINDOWS VERIFIED |
| 69 | 16 | 15, C in [0.9662,1.0350] altogether | ALL WINDOWS VERIFIED |
| 70 | 15 | 15, C in [0.9662,1.0295] altogether | ALL WINDOWS VERIFIED |
| 71 | 15 | 15, C in [0.9663,1.0238] altogether | ALL WINDOWS VERIFIED |
| 72 | 31 | 9, C in [0.9662,1.0192] altogether | ALL WINDOWS VERIFIED |
| 73 | 21 | 10, C in [0.9664,1.0139] altogether | ALL WINDOWS VERIFIED |
| 74 | 21 | 10, C in [0.9664,1.0096] altogether | ALL WINDOWS VERIFIED |
| 75 | 22 | 10, C in [0.9664,1.0167] altogether | ALL WINDOWS VERIFIED |
| 76 | 42 | 3, C in [0.9665,1.0118] altogether | ALL WINDOWS VERIFIED |

The end points of all intervals for C agree with `cbound.py` up to 3e-5. For n = 72, window [4.588,4.806], all 544 blocks of both programs agree up to 3e-9. (Two false alarms were errors of my first version: a test of the tilt condition 7.2 (i) that was too coarse, n = 70, and a plane test that was too coarse near F = Z^(1/2)-1.)
**Sensitivity.** Near a = .2 (n = 65, 66) coordinates have bounds up to 1e13; a relative change of 1e-9 in a constant moves the bound by .01, and the first program closes [.15,.1937] (n = 66) with the score .999963. This is a matter of reproducibility on another computer, not of validity (issue 7).
**4.4 Final package from the packed files only** (`check_65_76_final.tgz`, md5 000409b16b9ea36afe9554ef3952b663, `run_all.sh`, with the files `certs_<n>.tgz`) on my machine, finished 03:36 PT: THEOREM n=..: COMPLETE for all twelve dimensions 65, ..., 76; numbers of windows and records as in the table of PROOF_strip.md, Section 7. So the "final run" that Section 10 of PROOF_strip.md still announces for 65-69 and 71 is done. Outputs: `second_interior/results/final_package/`. (My first runs of the older version for 72-76 also ended with COMPLETE.)

## 5. What is taken from arXiv:2612.41854 (S. Shao) and what is ours
I compared [S], [P] and PROOF_strip.md with the source file (l. = line of main.tex). "Shao" = idea and statement are there; every statement that is used is proved again in our texts.

| part | Shao | ours |
|---|---|---|
| numbers C, a, p; the two positions; maximiser of I/A^(m/n); (2.1), first variation | l. 168-201, 1500-1602 | signs of 2.2 for n = 65-76 with l = .45, h = h(n) (his are for n >= 90) |
| a <= a_n | l. 1284-1352, after Kipp-Milman | - |
| entry constants 2.3 | l. 2499-2628 | Lemma 2 with c_e = 5.568 / 5.36; excess below t_1; range t <= 3.2; all values for n < 90 |
| C(K) < 1.35 (n = 41-89) | l. 2205-2253 | C(K) < 1.32 for n = 66-76 (same method, new pairs (xi,lam)) |
| transport: Delta <= p, V <= n/5, V <= 2.895 Delta **with his table of 21 numbers**, truncation (3.1), (3.2) | l. 1355-1403, 2648-2680, 3109-3153 | proof program for 2.895; four lines (0.1+); slices in p/a (3.5); rows (3.7) |
| parity constants | l. 2692-2737, numerator wrong | corrected (4.4), (4.5) |
| slices, D_W, (5.5), operator norms, c_4 | l. 2739-2832, 3163-3177, 3217-3222, 3279-3289 | weight u of 5.2, exact error terms, 5.8 and (R6') (his gauge 5/(n+4), l. 3290-3327, but another inequality) |
| heat flow, Fisher blocks | l. 2832-2872, 3213-3237 | degree 8 |
| tails (majorant F_k, Schur test, row integrals, (T1)-(T3)) | l. 2893-3003, 3328-3340 | kernels p for every (n,k), tilt g_0 < 3, monotonicity test for k = 8, L1 for all i |
| contractions as coordinates, norm rows | l. 3180-3222 (degrees 4, 6; Casimir projections) | degree 8; blocks 8.4 with the signs w_k |
| radial cells (R1)-(R7) | l. 3239-3277 | finer cells |
| support excess (S0)-(S2), (11.1), gap | l. 3005-3021, 3342-3353 | 11.3 (gapZ) |
| rows for p/a | l. 1525-1551, 3354-3395 | the coefficient rows |
| one-sided step, caps | l. 3397-3419 | free lam, finer sums, even sets with Viana's theorem (13.2), 13.3, 13.4 |
| residual estimate | l. 1636-1642 | - |
| covariance position: ranges, marginals, differential part, kernels K_k, transport, parallel bodies, a-priori bounds, fourth cumulant | l. 390-450, 1645-1929, 2205-2253, 2384-2480, 1405-1498 | one certificate per box in (C,s,iota); N(x), kap, extended test 7.7, linear majorants, 6.6-6.7, [L], t2, [V] |
| **interior position + covariance position joined by (C,a)**: Lemma 3, (4.1), (4.2), strip, Theorem 6 | not there (n = 26-89 is done with the covariance position and the position Pi_2 f = 0, l. 2012-2480) | ours |

No certificate and no program of the preprint is used. Of its tables only the 21 numbers of l. 2654-2670 are used.
Two errors of the preprint that I confirm: the numerator p^2(1-gamma H) of l. 2725-2734 must be p^2(1+gamma lambda-gamma H); l. 2575, the line "a-H_f = n log b - delta - m E log t" must read log b instead of n log b (harmless, [S] 2.3 (h) has the right form).

## 6. List of issues (fatal / to be fixed / cosmetic)
**Fatal: none.** "Done" = already corrected by reader B in the version of 03:26 PT; I have read the corrections, they are right.

0. (**to be fixed, done**) V <= 2.895 Delta is used in (0.1), (0.1+), Phi_0; for Delta/n < .018, that is for a < 1.9, it is the smallest of the six bounds, so all closed windows with a < 1.9 depend on it. The first package did not prove it. Now: `line0.py`, called in every run; own proof: `line0_second.py`. The 21 numbers w(1+t) are taken from the preprint, l. 2654-2670.
1. (cosmetic, done) [S] 3.3: the pointwise line for (r^2-g^2)_+ holds only for z >= 1. For z < 1: g^2 >= 1/<z^-2> >= 1-8V' and r < 1, so (r^2-g^2)_+ <= 8V'. The bound of C_r is right.
2. (cosmetic, done) `entry.refine` (f): chi(R_c) < .51 was not asserted.
3. (cosmetic, done) [S] 5.5 needs A_3 for order 3; (5.4) for j <= 3 does not contain the order.
4. (cosmetic, text) [S] 3.3 says nothing about the passage from smooth bodies to K, and the argument of 3.1, 3.2 is not enough, because (3.1) uses the independence of R_2 and omega. Text to add at the end of 3.3: "Let mu_i be good laws (6.4 of [P]) converging to the law of Y, T_i the map with E DT_i = Id and T_i(G) = P_iY_i, Y_i ~ mu_i, Delta_i = -E log det DT_i. With Y_i = |Y_i|_K t(omega_i) omega_i: G.Y_i <= |G| |Y_i|_K min(h_K(theta),t(omega_i)). Cauchy gives tr P_i^-1 <= c_0 (n(1+C_r))^(1/2) (E|Y_i|_K^2 min(1,t(omega_i)^2/(rc_0)^2))^(1/2), and the last mean converges to n(1-J_r). As h(mu_i) -> h(G)+log A, limsup Delta_i <= p-(n/2)(J_r-C_r) for every r, and the same with J_r = C_r = 0. Moreover Delta_i+(1/2)log det Cov T_i(G) -> a. Let Delta be the limit of a convergent subsequence of Delta_i; then (0.1), (0.1+), Delta <= p and (3.1) for all r hold for this one number Delta."
5. (**to be fixed**, text or certificate) PROOF_strip Section 6 says "no solver". For n <= 75 `model.plane_z` calls an LP solver in every check to find A, B, C of the rows gapZ; `plane_ok` proves (11.2) afterwards. This is sound, but the sentence is wrong and the numbering of the blocks depends on the solver version. Fix: store the numbers in the certificate (they are in `second_interior/planes/`), or write: "a solver is used only to find the numbers A, B, C of [S] 11.3; the inequality (11.2) is proved for them in ball arithmetic".
6. (cosmetic) `even.py`: the comparison is proved for rho >= float(.8) > 4/5, but used from b = 4/5 on (difference 4.4e-17). Fix: rho0 = .7999; it holds there (smallest ratio of the boundary measures 1.037 for n = 76, 1.041 for n = 66).
7. (reproducibility) n = 65, 66: the first program closes some windows with a margin of 4e-5 in the score at a sensitivity of .01 per 1e-9; another version of numpy or scipy could make it stop. It can never accept something false. Fix: deposit `second_interior/` as second checker (it corrects the multipliers when necessary; margin 6e-4 in the same window).
8. (**to be fixed**, package) The scalar facts of [P] 6.2 ((T3), (T4): a <= a_n) and 6.3 ((e1)-(e3): B >= 1-.35e) and the certificate of [V] (5.36, 24.48) are used for 65-76, but no program for them is in the package. Fix: add `transport_second.py` (6 s) or `part2_entropy.py`, `check_transport.py`, and `verify_J.py` with `cert_J.json` (1 s).
9. (cosmetic, text) SYSTEM.md: place holders @N0@ in title, theorem, F7, 14.4 (done); in F6 and 2.3 (i) add "1.35 instead of 1.32 for n = 65"; 2.3 (a) should point to PROOF_strip Lemma 2. PROOF_strip: Lemma 5, type "empty": add "with iota restricted to [i_1,i_2] ([P] 8.3)"; heading of the table in Section 7: for n = 65 three records and for n = 66 one record are of type "empty"; Section 6, last sentence: a second program for the interior position exists now. `entry.py`, comment: Lemma 2, not Lemma 1.

## 7. Does the theorem answer the question; novelty and credit
**(1) The question.** Problem 5 of Busemann and Petty (1956), as quoted in the sheet from arXiv:2101.08384, asks whether an origin-symmetric convex body K in R^n, n >= 3, with h_K(u) vol_{n-1}(K cap u^perp) constant must be an ellipsoid. PROOF_strip.md answers it with yes for the dimensions 65 to 76, without smoothness and without the assumption of symmetry (0 in the interior is enough: the section volume is even, so h_K is even). Nothing is open for these twelve dimensions except the status of the outside theorems. The other dimensions are not part of this report.
**Outside theorems.** (a) Letwin, Var<MX,X> <= 8 tr M^2: his Theorem 1.2 is quoted correctly (Var <= 2 E|grad<MX,X>|^2, isotropic = centred with covariance Id; all laws used here are even). It is an unrefereed preprint of July 2026, but `VARIANCE.md` Section 3 contains a complete proof. I read it line by line (Steps 0-4: moment map, equation for Lap of tau, pointwise inequality tr(H tau H Q) >= D, cut-off, Brascamp-Lieb, Neumann problem): VALID, given the published facts (M1)-(M4); I compared (M2) with arXiv:1309.2767, Section 1 (support convex and bounded, potential smooth with all derivatives bounded; then the moment map is finite and smooth on R^n and the Laplacian of its potential is <= 2 sup_K|x|^2): the hypotheses are satisfied after Step 0. So the preprint is no longer a weak point, if Section 3 is made part of the proof text. (b) Viana (J. Differential Geom. 125, 2023), Corollary 1.3: quoted correctly; needed in every one of the twelve dimensions for the closed windows with the steps "ose". It is not needed for the open windows and the boxes. (c) Regularity of the Brenier map and Caffarelli's contraction theorem; Levy; the rest is textbook material.
**(2) Novelty and credit (short search, 30 December 2026).** The full problem is announced for all n >= 3 by S. Shao, arXiv:2612.41854 (25 December 2026, unrefereed; its programs are said to be provided separately, I have not seen them). He treats n = 26 to 89 with the covariance position and the position without a degree-two part, not with the interior position. Before that: neighbourhood of the ball (Alfonseca, Nazarov, Ryabogin, Yaskin, Adv. Math. 390, 2021). I found no other proof for 65 <= n <= 76. New here: the combination of the two positions through the invariants (C, a), with only 3 to 73 boxes for each dimension, and the sharper variance bound for even laws. The credit in Section 8 of PROOF_strip.md (version 03:26 PT) is correct and complete; Section 5 above gives the details.

**What I did not check.** The search programs (not needed); the correctness of python-flint; the published theorems themselves; the dimensions outside 65 to 76; [P] Sections 9, 10 (local criterion, root rectangle), (5.4), (5.6), 6.5 are not used here.
