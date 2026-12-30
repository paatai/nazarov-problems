Curated by Paata Ivanisvili

# N133, constructor A, seventh attack: hostile audit of Part I (Theorem R = Theorem C), III.0, Section 4, Section 5, Section 6

Target: targets/zygmund-exponent-7/constructor_A.md, md5 4e0b47828af73574977476dee73b75b1 (checked). Started: Tue Dec 29 08:13:34 PM PST 2026.
Not covered (other auditors): Part III (Theorem B = Theorem L1) and the proof of constructor B. I treat Theorem L1 as a hypothesis.

## 0. Verdicts (final)

| claim | verdict |
|---|---|
| Theorem R = Theorem C (reduction to the local statement, loss log^3), Corollary R1 | VALID |
| Theorem A from Theorem R and Theorem L1 (III.0) | VALID as a deduction; Theorem L1 is a hypothesis here (other auditors) |
| Necessity of the term n rho in Theorem B (Section 4) | VALID |
| Corollary D (i), (ii) | VALID as deductions; (ii) holds even with R = 1, elementary proof in D4 |
| Section 5: beta* = 1 answers the printed question | VALID if Theorem L1 holds; two sentences to be corrected (I1, I2) |
| Section 6: literature and credit | correct as far as checked; one footnote suggested (I6) |

No gap in Part I. Six corrections of the text (Section 5 of this report), none of them in a proof. Additions of the auditor (one proof each, not needed for the claims): D4 elementary lower bound beta* >= 1 with R = 1; R1 exponent 2/p for spectra whose differences form a Lambda(p)-set; R2 one function f with int log^s(1+1/|f|) = infinity for all s > 1.

## 1. Log

### Log 1 (Tue Dec 29 08:16:35 PM PST 2026): first complete reading of Part I, III.0, Sections 4-6 and of the sheet

First pass, line by line: no gap found so far in I.1-I.6. Points noted for a second, independent derivation:
(a) Lemma A: the subspace V must be a function of E' alone (spectral subspace of the compression), so that the exchangeability argument "P(G and 1 not selected) <= 1/16" is legitimate; true for the V defined in (E).
(b) Lemma B: the m frequencies do NOT depend on the window (one T* for all x_0); the statement in the task ("frequencies that may depend on the window") is even weaker than what is proved.
(c) I.6: the error is controlled relative to S = total length of the windows, S >= nu/(CL); the scale sigma does not enter. This is the point where scale invariance could have failed.
(d) The lower bound beta* >= 1 does not need Mandelbrojt's theorem: an elementary example with R(Lambda) = 1 exists on the sheet (item (5) of the last subsection); to be derived again here.

### Log 2 (Tue Dec 29 08:18:28 PM PST 2026): constants of Part I, Lemma B numerically; citations

* constants_and_lemmaB.py (A): all numerical inequalities of I.1-I.6 (2M eps <= 1/16, 4M eps <= 1/8, 32n <= M/16, dim V <= [16n], 5W inside B(z,2r), 5/q <= 1/64, 3 theta < 1/100, number of steps of Lemma C, terminal case, ...) hold for 68 real values of n from 1 to 10^7 (rational arithmetic; only log_2 in M_0 and the terminal case in floating point). None fails.
* (B): for random f with 7 frequencies, l = 1, 2, 3: the mean value of the Gram determinant D_l over [0,sigma_1]^l equals sum over ordered l-tuples of prod|c|^2 G (quadrature against formula, 6-9 digits). The weighted mean of sum_l |c_l|^2 dist(e_l,T)^2 over T equals av D_{m+1}/av D_m to 7 digits, and the best T is below it, as Lemma B claims. Formula (2) (Parseval in x_0) confirmed to 4 digits.
* Citations checked: Nazarov 2000 (abstract: n characters, mu(E) >= 1/3, 0 <= q <= 2, factor e^{A(n-1)mu(T minus E)}, sharp up to A): quoted correctly. arXiv 2606.24823 (Friedland, June 2026): (C|I|/|E|)^{m-1}, no gain for small removed sets: quoted correctly.

### Log 3 (Tue Dec 29 08:19:39 PM PST 2026): adversarial test of Theorem A

adversary_theoremA.py: Lambda = Erdos-Turan sets S_p (R = 1, p = 5, ..., 61) and random B_2 sets (10 to 36 elements); for fixed mu = |E| the worst set E is searched by a monotone alternating method (smallest eigenvector f of the compression, then E' = the sublevel set of |f| of measure mu), 5-8 starting sets each (one arc, several arcs, arcs with holes at several scales, random sets, sublevel sets). Result: mu log C(E,Lambda) lies between 0.64 and 1.13 for all mu from 0.6 to 0.12, without growth in p at fixed mu and without growth as mu decreases. The worst sets found have between 7 and some thousand components. This is consistent with log C <= C/mu; no sign of a power larger than 1. (Evidence only.)

### Log 4 (Tue Dec 29 08:25:55 PM PST 2026): lower bounds, Section 4

lower_bounds.py. (A) S_p for p = 5, 7, 11, 13, 17: B_2 property checked directly; C(J,S_p) for the arc |J| = (p-1)/(2 pi e^2 p^2) computed with 120 to 264 digits: log C = 32.5, 46.5, 73.9, 87.3, 114.7, above the elementary bound log(2 pi e^{2p}) (proof in D4 below), and |J| log C = 0.11-0.14. (B) Chebyshev example of Section 4: the argument of T_d lies in [-1,1] off H, 2d arcsinh(rho) >= n rho/2 for all tested n >= 3. (C) sup |q(0)|^2/sum_B |q|^2 over polynomials of degree <= d on B = S_p - p^2 minus 0 is about (2/pi) d/p, bounded (used in Remark R2).

adversary_theoremA.py small (Tue Dec 29 08:26:12 PM PST 2026): mu = 0.08, 0.05, 0.035, p = 7 to 43, 14 starting sets each: mu log C between 0.34 and 0.77. No growth when mu decreases.

### Log 5 (Tue Dec 29 08:30:00 PM PST 2026): numerical test of the hypothesis (Theorem L1), evidence only

local_remez_test.py: maximization of Q = (1/2) log(int_W |p|^2 / int_{5W minus H} |p|^2) over p with n frequencies and over H, |H| = 5 rho (alternating: top generalized eigenvector, then H = superlevel set of |p|), n = 32, 64, 128, 256, rho = 0.01 and 0.03, seven families of frequencies (one cluster = polynomials, equal spacing 0.15 and 0.6, n^{1/2} clusters of n^{1/2} frequencies, clusters of sizes 1, 2, 4, ..., binary tree with ratio 3, random), 4-6 starting sets H (interval, random points, comb, several intervals). In all runs Q <= 0.91 (n rho+1); the largest values (7.9 for n rho = 7.7) occur for equal spacing and for polynomials, where Q ~ n rho is expected (Chebyshev). The families with many scales give much smaller values. No sign of a power of n rho larger than 1 or of a term n rho^{1/2}. (On the grid of 6000 points the highest frequencies of the family 1, 2, 4, ... are aliased; this only replaces them by other real frequencies.) This is no check of the proof of Part III.

---

## 2. Table: step - what I checked - result (n >= 1 real, R >= 1, eps = 1/(K_2 n), K_2 = 2^15, L = log(en))

| step | what I checked | result |
|---|---|---|
| I.0, Phi_F | domain of F: 3 rho <= 3/500 < 1/100; Phi_F nondecreasing in n; Phi_F(n) >= K_2 n (take rho = eps) | correct |
| I.1 reduction | density of polynomials in L^2_Lambda, both sides continuous in L^2, constants free of the number of frequencies; so infinite Lambda is covered; constant abs(f) | correct |
| (E) | matrix of the form; Hilbert-Schmidt norm <= R sum_{r != 0}; at most 4R/abs(E') eigenvalues < -abs(E')/2; V depends on E' only; bound for P chi_H P | correct |
| Prop. S implies Th. R | Chebyshev: mu(t_0) >= mu/2, n_j <= 2n; sum c_j <= 2 log(2/mu) <= 2 log(2en) (R >= 1 is used here); c_j bounded below, so finitely many steps; also the end mu(t_J) = 1 | correct |
| terminal case | 1-nu <= eps gives abs(H) <= 1/(K_2 R), int_H <= (2^{-15}+2^{-7.5}) norm^2; this is the step to the whole circle | correct |
| I.2 | r(z) exists, < 1/2, measurable (D_r(z) is continuous in (r,z)); D_{r(z)}(z) = eps; the median sigma | correct |
| Lemma A | union bounds 2M eps <= 1/16, 4M eps <= 1/8; codimension <= 16n; at most 32n <= M/16 indices not selected; exchangeability (V is a function of E'); total probability >= 11/16; (1) holds for all x; integration over y | correct |
| N | components have length >= sigma/2 or N = T; abs(N) >= nu/2 | correct |
| Lemma B | abs(E'') >= 15 nu/32; dim V <= [16n] = m < m+1; distance and Gram determinant for ALL s; averaging; Cauchy-Binet with factor 1/l!, Andreief with l!; the weighted mean argument; G* > 0 | correct (also numerically) |
| (2) | Parseval in x_0 for fixed x; the m frequencies are the same for all windows | correct |
| Lemma C | 2q windows, mean eps; each step doubles the density, at most M_0 steps; 5W stays in [z-2r,z+2r]; in all cases rho_W >= eps | correct |
| Vitali, (4) | arcs of radius 2r(z), r(z) <= sigma; S >= nu/(80q) >= nu/(CL); abs(5W_i) <= sigma/64 | correct |
| I.6 transition | 5W_i in x_0+[0,sigma_1] for a set of x_0 of measure sigma_1/2; sum of the mean values <= 2 kappa_2^2; error measured against S, not against sigma | correct |
| good i, X_i | bad windows have total length <= S/2; abs(X_i) <= (eps/4)abs(W_i) | correct |
| (alpha), (beta) | removed set <= 3 rho_W abs(5W); price F(m,3 rho_W)+C L; gain >= rho_W abs(W)/2; (TN) with factor 632 in case (beta) | correct |
| classes | at most M_0+1 classes; c = rho/(C L^2), price <= C L^2 Phi_F(n) c; c >= 1/(C n L^2) | correct |
| Cor. R1 | (a), (b) recomputed | correct |
| III.0 | range 2^{-16}/n <= rho <= 1/500; F([32n],3 rho)/rho <= C n log^{17}(2en); 3+17 = 20 | correct |
| Section 4, n rho | T_d argument, degree 2d <= n-1, cosh(2d arcsinh), n frequencies 0, eta, ..., (n-1)eta; strict inequality absorbs the approximation | correct |
| Cor. D(i) | E_t, case mu_t < t^{-2}; layer-cake formula; int t^{s-2} log^{20} t dt finite for s < 1 | correct |
| Cor. D(ii) | gives exponent 1/s < 1, against beta* >= 1 | correct; true already for R = 1 |

**Order of the choices.** R, Lambda, E, f (polynomial) -> level t, E_t = {|f| <= e^t}, nu, n -> eps, r(z), sigma -> M, random shifts (Lemma A) -> N, m, the frequencies T* (Lemma B) -> z_i, W_i (Lemma C; independent of T*) -> x_0 and p_i for each i -> good i, X_i -> class, rho, g, c. No quantity is used before it is fixed. All constants are absolute.

## 3. The points that decide the validity (own derivations)

**D1. Filling at a polynomial price (I.3).** Why there is no factor e^{Cn}: the relation f(x+t_i) = sum_{k != i} b_k f(x+t_k)+h_i(x) has sum|b_k|^2 <= 1 because M = 512 n shifts are used for at most 16n linear conditions, so for most i the unit vector u_i is close to the space of relations. This holds for a random i only; the point y in N to be reached is y = (y-t_1)+t_1, so the index 1 must be selected, and at the same time all other points y-t_1+t_k must lie in E. Both are events in the same probability space, their exceptional probabilities are 1/8+1/16 and 1/8. The second one needs density <= eps ~ 1/M at the scale sigma/2 around a point z with |y-z| < sigma/4, and that is exactly the definition of N. The cost is ||h||^2 <= 4M, integrated over y. I looked for a circular dependence (V depends on E', E' on all t_k, selection on V): harmless, because only the symmetry of the law of (t_1,...,t_M) is used and V is a canonical function of E'. If y-t_1 is not in E^1, nothing is needed: (1) is an identity on the whole circle.

**D2. Determinantal selection (I.4).** From the bound for all (m+1)-tuples of shifts, D_{m+1}(s_0,...,s_m) <= (m+1) kappa_1^2 max_i D_m(s without s_i). Average over the cube; both sides become sums over tuples of frequencies with weights prod|c|^2:
 sum_{l_1..l_m} w(l_1..l_m) [ sum_{l_0} |c_{l_0}|^2 dist(e_{l_0},span(e_{l_1},...,e_{l_m}))^2 ] <= (m+1)^2 kappa_1^2 sum w, w = prod|c|^2 G >= 0.
So the bracket is <= (m+1)^2 kappa_1^2 for one tuple with w > 0. The distance is in L^2 of [0,sigma_1] with normalized measure. Then for every x_0 the function f(x_0+.) is replaced by its projection to the SAME m-dimensional space, and Parseval in x_0 turns sum|c_l|^2 dist^2 into the mean square error over all windows. Consequences for the points in the task: the frequencies do not depend on the window; no measurable selection is needed; the number of frequencies of f does not enter, so infinite Lambda is covered by the reduction to polynomials; the error is n^C and appears only as C log(en) in the exponent, which is part of Phi_F by definition (log(en)/rho).

**D3. Scale invariance and accounting (I.5, I.6).** The windows have very different lengths r(z_i)/q, possibly much smaller than sigma_1. The error is an integral over all windows together, at most 2 kappa_2^2, and is compared with their total length S >= nu/(CL). So a window may be arbitrarily small. The gain per step is c nu with c = rho/(CL^2) (one L from q, one from the number of classes), the price F(16n,3rho)+CL <= C rho Phi_F(n). So price/gain <= C L^2 Phi_F(n) whatever rho is, and the third logarithm is the total growth log(2/mu). The term log(en)/rho at rho ~ 1/n shows that the method cannot give less than n log^4 n even for F = 0; this is consistent with the lower bound e^{c/mu}.

**D4. The lower bound beta* >= 1 is elementary (R = 1); Mandelbrojt's theorem is not needed.** Let p >= 3 be a prime, S_p = {2pk+(k^2 mod p): 0 <= k < p}, a subset of [0,2p^2) (Erdos-Turan). If two sums l+l' are equal, then k+k' and k^2+k'^2 mod p are equal, so the pairs {k,k'} are equal. Hence a-b = c-d != 0 implies (a,b) = (c,d), that is R(S_p) = 1. There are c_l, l in S_p, not all 0, with sum_l c_l l^j = 0 for 0 <= j <= p-2 (p-1 equations, p unknowns); let sum|c_l|^2 = 1 and f = sum c_l e(lx). All derivatives of f of order <= p-2 vanish at 0, so
 |f(x)| <= sum|c_l| (2 pi l|x|)^{p-1}/(p-1)! <= p^{1/2} (4 pi e p^2|x|/(p-1))^{p-1} <= p^{1/2} e^{-(p-1)} for |x| <= (p-1)/(4 pi e^2 p^2).
For this arc J, 1/(3 pi e^2 p) <= |J| <= 1/(2 pi e^2 p), and C(J,S_p) >= (|J| p e^{-2(p-1)})^{-1} >= 2 pi e^{2p}. So log C(J,S_p) >= 2p >= (2/(3 pi e^2))/|J|. For beta < 1 and R = 1 no constant B can satisfy log C <= B|J|^{-beta} for all p. So beta* >= 1. (High precision values: Log 4.)
Consequence for Corollary D(ii): with the same f, int log^s(1+1/|f|) >= |J| (p-1-(1/2)log p)^s >= c p^{s-1}, unbounded for every s > 1 already with R = 1. This is a direct proof of (ii), which does not use the definition of beta*.

**D5. Theorem A against the printed definition.** For beta > 1 and R >= 1 put B(R,beta) = sup_{0<mu<=1} C R mu^{beta-1} log^{20}(2eR/mu) < infinity. Then log C(E,Lambda) <= B mu(E)^{-beta} for all Lambda with R(Lambda) <= R and all measurable E, mu(E) > 0; the order of the quantifiers (B before Lambda and E) is the one of the sheet. R(Lambda) = 0 means that Lambda has at most one element; then C(E,Lambda) = 1/mu(E) (or there is no f != 0), and the bound holds with R = 1. The supremum over r != 0 is used only in (E): the diagonal terms r = 0 give |E'| times the identity. E is measurable, no regularity is used: E enters only through int_E|f|^2 and mu(E) (Chebyshev), after that only sublevel sets of the polynomial f occur, which are finite unions of arcs and points.

## 4. Answers to the four points of the task

1. *Clean radius, filling at a polynomial price:* correct (D1). The exponential factor of the older proofs is avoided because only points with density <= eps ~ 1/n around them are filled, by many (512 n) random shifts.
2. *Determinantal selection:* correct (D2). Even one set of 16n frequencies serves all windows of length sigma/32.
3. *Windows, transition, iteration:* correct (D3). Number of steps finite, sum of the relative gains <= 2 log(2en), last step by the terminal case 1-nu <= eps. mu(E) small, R/mu large, R near 1: only n = R/mu >= 1 and 1/mu <= n are used.
4. *Lower bound and Corollary D(ii):* correct, with an elementary proof (D4).

## 5. Issues

No fatal issue in Part I, III.0, Section 4. Nothing in the proofs has to be repaired. Corrections of the text:

* I1 (to be fixed, wording; line "Status" and Section 5, second item). "The critical power in Corollary 3.7 of the source is s = 1 (Corollary D)". Corollary 3.7 is a statement on single functions, Corollary D(ii) is about uniform bounds. Either write "the critical power for a uniform bound in Corollary 3.7", or add Remark R2 below, which gives one function f with int log^s(1+1/|f|) = infinity for all s > 1; then the sentence is correct as it stands.
* I2 (to be fixed, wording; Section 5, third item). "Theorem A contains, up to powers of the logarithm, the partial results (a), ..." is not true for the second half of (a): if the differences form a Lambda(p)-set with p > 4, the exponent 4/p of the sheet is smaller than 1. Write "(a) (for Lambda(p)-sets if p <= 4)", or add Remark R1, which gives the exponent 2/p+eps for these sets and so contains (a) for all p > 2.
* I3 (cosmetic; Section 8, proof in brief). "The inequality D_{m+1} <= C n^3 D_m for the Gram determinants" does not agree with I.4: kappa_1^2 <= C n^3 is the bound for the combination of shifts; the determinants satisfy D_{m+1} <= C n^4 max_i D_m, and the mean values av D_{m+1} <= C n^5 av D_m. Write the last inequality.
* I4 (cosmetic). The lower bound is quoted from the source. Since the claim beta* = 1 depends on it, print the short proof D4.
* I5 (cosmetic; Corollary D(ii)). It can be sharpened: "for no s > 1 is there such a bound, not even for R = 1" (D4).
* I6 (cosmetic; Section 6). A. Nishry's thesis (arXiv:1310.7542, Section 2.3) says that Nazarov's bound implies "the logarithmic integrability of such lacunary series for every power less than 2". This must be a slip for 1/2 (exponent 2+eps gives s < 1/2, as in Corollary 3.7); by Remark R2 powers larger than 1 are impossible in general. Worth a footnote, because it looks like a contradiction to Corollary D.

## 6. Remark R1 (auditor; one proof, not needed): Lambda(p) classes get the exponent 2/p

Let p > 2, K >= 1, ||g||_p <= K||g||_2 for all g with spectrum in {l-l': l, l' in Lambda, l != l'}, R(Lambda) <= R. *If Theorem L1 holds, then log C(E,Lambda) <= C(p) n log^{20}(2en) with n = R K^2 mu(E)^{-2/p}.* So the exponent 4/p+eps of Nazarov (1995) and Sartori, and 4/p of the sheet, can be replaced by 2/p+eps.
*Proof.* As on the sheet (Step 4), sum_{l != l'}|hat chi_G(l-l')|^2 <= R K^2 |G|^{2-2/p} for every measurable G. So in (E) dim V <= 4RK^2|E'|^{-2/p}. Put n = n(nu) = RK^2 nu^{-2/p} >= 1 in Part I, with the same K_2, eps, M, m. For |E'|, |E''| >= nu/4 we get dim V <= 4 * 4^{2/p} n <= 16n, so Lemmas A and B hold. Terminal case: |H| <= 1/(K_2 n) <= 1/(K_2RK^2) gives |H|+(RK^2|H|^{2-2/p})^{1/2} <= 2^{-15}+K_2^{-(1-1/p)}(RK^2)^{-(1/2-1/p)} <= 2^{-15}+2^{-7.5} <= 1/2. The only other place where R/nu occurs is 1/nu <= n; now 1/nu <= n^{p/2}, so kappa_1, kappa_2, kappa_3, B are at most n^{C(p)}, which changes only the constant in C_4 L. M_0 <= CL, Lemma C and (LF') are unchanged. In the iteration n(mu/2) <= 2n(mu) and sum c_j <= 2 log(2/mu) <= C(p) log(2en). QED
(For p -> 2 this is Theorem A. For p = 4 the exponent is between 1/3 and 1/2: B_4 sets with M elements in [0,CM^4] have R = 1 and bounded K, and as in D4 a function with M frequencies is <= e^{-M} on an arc of length cM^{-3}; sketch only.)

## 7. Remark R2 (auditor; one proof): one function for which no power s > 1 is possible

**Proposition.** There are Lambda in Z with R(Lambda) <= 3 and f in L^2(T), f != 0, spec f in Lambda, with int log^s(1+1/|f|) dmu = infinity for every s > 1. (So s = 1 is the critical power in Corollary 3.7 also for single functions, if Theorem A holds.)

**Lemma.** Let B in [-N,N] be a finite set of integers that meets every interval of length l in [-N,N], d >= 1 an integer, d l <= N/20, and let psi be analytic with |psi| <= eta on |z| <= rho', rho' >= 5d/N. Then there is h = sum_{b in B} c_b e(bx) with ||h|| <= 4 eta, h^{(k)}(0) = psi^{(k)}(0) for 0 <= k <= d, and |psi-h| <= 6 eta |B|^{1/2} e^{-d} for real |x| <= d/(2 pi e^2 N).
*Proof.* Let q be a polynomial of degree <= d, Q(x) = q(Nx)(1-x^2)^d, A = max_{[-1,1]}|Q|. (1) A <= 2 max_B|q|: on [-1/2,1/2] |q(Nx)| <= (4/3)^d A, so |q(Nx)| <= (4/3)^d(2+3^{1/2})^d A < 5^d A on [-1,1] and |Q| < (5*0.19)^d A < A for 0.9 <= |x| <= 1. So the maximum is attained at some |x_0| < 0.9. By Bernstein's inequality (degree 3d) |Q'| <= 7dA on |x| <= 0.9; the interval of length l/N from x_0 towards 0 contains b/N, b in B, and |q(b)| >= |Q(b/N)| >= A-7dlA/N >= A/2.
(2) |Q(z)| <= A e^{3d|z|} for complex z (z = cos(u+iv), sinh|v| <= |z|, Bernstein-Walsh), and |1-z^2|^{-d} <= e^{d|z|} for |z| <= 1/2. So |q(Nz)| <= Ae^{4d|z|}, and Cauchy's estimate with |z| = k/(8d) gives |q_k|N^k <= A(8e^{1/2}d/k)^k, 1 <= k <= d, |q_0| <= A (q = sum q_k xi^k).
(3) Let psi = sum psi_k z^k, |psi_k| <= eta rho'^{-k}, and T(q) = sum_{k<=d} psi_k k!(2 pi i)^{-k} q_k. As k! <= k^k and 8e^{1/2}d/(2 pi rho' N) < 1/2, |T(q)| <= 2 eta A <= 4 eta (sum_B|q(b)|^2)^{1/2}. So T(q) = sum_B c_b q(b) with (sum|c_b|^2)^{1/2} <= 4 eta; with q = xi^k these are the equations for the derivatives. (4) For |x| <= d/(2 pi e^2 N) the remainders of Taylor's formula are at most 2 eta (|x|/rho')^{d+1} and 4 eta|B|^{1/2}(2 pi N|x|)^{d+1}/(d+1)! <= 4 eta|B|^{1/2}e^{-d-1}. #
*Proof of the Proposition.* f_0 = 1, Lambda_0 = {0}, N_0 = 1. Let f_{j-1} with finite spectrum in Lambda_{j-1} in [-N_{j-1},N_{j-1}] be given, D_{j-1} = (Lambda_{j-1}-Lambda_{j-1}) minus {0}. For a prime p take S_p-p^2 (see D4), remove the elements b with |b| <= 3N_{j-1} and, for every r in D_{j-1}, one element of the (at most one) pair with difference r; the rest is B_j, N_j = p^2. S_p-p^2 has gaps < 3p, and for large p at most M = |D_{j-1}|+1 elements are removed; so B_j meets every interval of length l = C_j p, C_j = 3(M+2). Let d_j = [p/(20C_j)], rho' = 5d_j/N_j, eta = sup_{|z|<=rho'}|f_{j-1}|, h_j from the Lemma for psi = -f_{j-1}, f_j = f_{j-1}+h_j. Then f_j(0) = 0, so for j >= 2 eta -> 0 as p -> infinity, and we can choose p = p_j with 4 eta <= 2^{-j}e^{-p_{j-1}}. So f = lim f_j exists in L^2, hat f(0) = 1, ||f-f_j|| <= e^{-p_j}. On |x| <= x_j := d_j/(2 pi e^2 p_j^2) we have |f_j| <= 6p_j^{1/2}e^{-d_j}, and |f-f_j| <= x_j^{-1/2}e^{-p_j} outside of a set of measure x_j. So |f| <= e^{-d_j/2} on a set of measure >= x_j if p_j is large, and there int log^s(1+1/|f|) >= x_j(d_j/2)^s >= c_s C_j^{-s-1}p_j^{s-1}. C_j is known before p_j; so we can choose p_j such that this is >= j for s = 1+1/j, hence for all s >= 1+1/j.
R(Lambda) <= 3: let r != 0 and let j be the largest index of a block used in a representation of r. b-b' = r with b,b' in B_j: at most once, and not if r is in D_{j-1}. b-a = r with b in B_j, a in Lambda_{j-1}: if also b_1-a_1 = r, then b-b_1 = a-a_1, so b = b_1; at most once; the same for a-b = r; and |b-a| > 2N_{j-1} >= |r'| for r' in D_{j-1}. So all representations of r have the same j, and there are at most 3. #

## 8. The printed question

The sheet asks: determine beta*, in particular, is beta* = 1; and what is the optimal power s in the uniform log^s summability of Corollary 3.7. Theorem A with D4, D5 gives beta* = 1 for the definition as printed (for every R one constant B, all Lambda with R(Lambda) <= R, all measurable E). The second question is answered up to the end point: all s < 1 are possible, no s > 1 (not even for R = 1; and by Remark R2 not even for single functions). The upper halves (beta* <= 1 and s < 1) depend on Theorem L1 (Part III), which I did not check; all other steps of these proofs are complete. The lower halves (beta* >= 1 and the failure for s > 1) are unconditional (D4, R2). Still open: whether a logarithm is needed, i.e. log C <= C(R)/mu(E); the end point s = 1.

## 9. Novelty and credit

Search on 29 December 2026 (four web queries; I read the abstracts or the statements in question): Nazarov 1993 (as quoted on the sheet), Nazarov 2000, Kovrizhkin's thesis and arXiv:math/0212129, Nazarov-Nishry-Sodin 2013, Nishry's thesis, Saucedo-Tikhonov arXiv:2603.21950, Friedland arXiv:2606.24823, lecture notes arXiv:2604.24900. The latest of them still quote Nazarov's theorem without a better exponent. I found no source for Theorem A, for Lemmas A, B or for a local Remez-type inequality with the loss e^{C(n rho+1)polylog} for arbitrary real frequencies. The credits in Section 6 are fair: exceptional subspace, shifts, growth of E, Turan's lemma: Nazarov; Gram determinants of shifts: the earlier proof of the power 2 on the sheet. New in Part I: many random shifts at a polynomial price, selection of the frequencies by averaged Gram determinants, windows chosen by the density of the complement.

## 10. What was not checked

Part III (Theorem L1 = Theorem B, upper bound), Part II, the proof of constructor B, the logs. The Russian original of Nazarov 1993 and Kovrizhkin's paper of 2003 were used only as quoted on the sheet. I did not open files with "blind" in the name or other audits.

Finished: Tue Dec 29 08:30:00 PM PST 2026. Programs: n133_R_audit_code/ (constants_and_lemmaB.py, adversary_theoremA.py, lower_bounds.py, local_remez_test.py).
