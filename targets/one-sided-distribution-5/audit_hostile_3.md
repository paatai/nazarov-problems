Curated by Paata Ivanisvili

# Hostile audit of N130, text `n130_C3_audit_version.md`

Started: 2026-12-30 10:37 PST. Hostile auditor (same as for `n130_5_audit_hostile.md`, `n130_5b_audit_hostile.md`). No other report on this target is read.

## 0. Verdicts (filled at the end)

* **Theorem J: VALID.** (Lemmas 1-4, 7, Propositions 5, 6, 8: VALID.) One loss M -> M/6 for all scales; all errors are absolute and are added; the bounds do not depend on the number or the shape of the clusters.
* **Theorem K: VALID**, given Theorem 1 of `one-sided-distribution-3` (through it N134); all hypotheses hold with M/6.
* **Theorem L: VALID**, given Theorem C and the end of Section 7 of [4B]; all hypotheses hold with M/6.
* **Corollary M: VALID.**
* To be fixed: interpretation only (P1, P2 in Section 4). Improvements with proofs in Section 3: condition 4 of NL is superfluous (A1); in Corollary M every exponent t < 1 is allowed, independent of K (A2).

## 1. Table: step - what I checked - result

### 1.1 Hypothesis NL, Sections 2 and 3 (Lemmas 1-3)

| step | what I checked | result |
|---|---|---|
| (2.1) | k ln(A/102) = 799.98 (M/120-1) >= 3M for M >= 218; b_i g_i = M^2/8, b_i g_{i+1} = b_{i-1} g_i = M^2/16; g_i <= D_i/100 needs D_i^2 >= 12.5 M^3, true since D_i >= R >= M^2; w_i <= b_i; b_i D_i = D_i^2/M >= M^3 | correct |
| Lemma 1 | on supp Theta^v: b abs(t) >= M^2/32 = 4V, so abs(bt+v) >= (3/4) b abs(t); (bg)^{3/4} >= M^{3/2}/8 >> M | correct |
| (3.1) | x in E cap Y_i, y in E *arbitrary*: delta M/abs(x) <= w_i, M^3/abs(x) >= M^3/(5D_i) > g_i; x <= -D_i/2 <= -R/2, so 2. of NL may be used | correct, needs only one of the two points far away, exactly as NL says |
| clusters | transitivity from 2w_i < g_i; hat-Q_m may contain points of E outside of Y_i; diam <= 3w_i; dist(Q_m, E \ hat-Q_m) >= g_i; hat-Q_m pairwise disjoint; finitely many | correct; clusters are arbitrary measurable sets, no intervals needed |
| Lemma 2 | sigma'(D) has range < g_i in x, needs b_j g_i >= M^2/16, i.e. j >= i-1; both f may be replaced by f 1_E (all points are < 0 because g_i < D_i/2); then only the pairs Q_m x hat-Q_m remain; the error is one operator norm, not a sum over pairs | correct, uniform in the number of clusters; it uses *only the clusters of E of scale i*, i.e. (3.1); NL is not needed for "subpieces" (see Section 2) |
| Lemma 3 | w = 3w_i, exponent 5 pi w y = 15 pi w_i y; int mu <= 1 because the Q_m and the hat-Q_m are disjoint; 3/(2 pi) < 1 | correct, uniform in the number of clusters |

### 1.2 Section 4 (Lemma 4: the moment identity)

| step | what I checked | result |
|---|---|---|
| T_i = h(b_i d/dx) on P_k | (phi_i*P)(x) = int q(u)^2 P(x-b_i u) du; q even; 1/h is analytic in abs(z) <= 3/2 (cosh(3/4)-1 = 0.295), so abs(nu_l) <= 2(2/3)^l; b_i^l l! D_i^{-l} <= (b_i k/D_i)^l, b_i k/D_i <= 1/120 | (4.1) correct |
| exactness | for each omega: sum_j c_j (T_iP)(x_j) = int beta S T_i^{-1}[interpolant of T_iP] = int beta S P, because T_iP has degree < k. No error, whatever the widths and the modulation of the base bump are. Own numerical test (k = 8, modulated base bump v = 1.7, i-n = 0, 1, 4, b_i/D_i = 1/30): both sides agree to 10^{-8} | correct |
| (a) | abs(z-x_j') <= 5.01 D_i; (5.01 k)^{k-1}/(k-1)! <= (5.01e)^k, 5.01e = 13.62 < 17; density k/(2D_i) | correct; the proof even gives abs(beta^i) <= Lambda D_n/D_i (used in A1 below) |
| (b) | Taylor polynomial at -D_n, remainder <= 2(6/A)^k G in abs(z+D_n) <= 6D; both bumps live there; 17*6 = 102 | correct |
| "two variables" | B is never treated as a function of two complex variables: in every step one density is fixed (real), the other one is replaced; H is entire in the variable of the replaced density | correct, no Hartogs-type argument is needed |

### 1.3 Section 5 (Proposition 5)

| step | what I checked | result |
|---|---|---|
| supports | beta*Phi_* lives in [-2.1D_n-b_n/2, -0.9D_n+b_n/2], beta^i*phi_i in [-4D_i-b_i/2, -2D_i+b_i/2], both in Y_i | correct |
| step in xi, scale i | clusters of E of scale i; kernels N_i, N_{i+1} (j >= i-1); D = D_{i+1}, w_i y = 8 A delta M, exponent 120 pi A delta M = 0.0377 M; error C Lambda^2 e^{-M} + C Lambda e^{-1.96M} | correct |
| step in x, scale i | f#, clusters of Sigma of scale i, kernels N_{i-1}, N_i: here j = i-1 is needed, b_{i-1} g_i = M^2/16; D = D_i | correct |
| number of steps, loss | at most 2 log_2(X/R)+5; every step costs an *absolute* e^{-0.9M}; Lambda^2 occurs inside each error and once in the last term; beta^i, beta^{i+1} are both compared with beta. No loss is multiplied | correct |
| end | 1.9 D_i >= X: beta^i*phi_i lives where norm(f) <= e^{-M} | correct |
| condition log_2(X/R) <= e^{M/50} | used here (e^{0.02M-0.9M}) and for the number of blocks in Prop. 8 (e^{0.02M-0.25M} < e^{-0.2M}); nowhere else | correct; superfluous, see A1 |

### 1.4 Sections 6, 7 (Propositions 6, 8, Lemma 7, Theorem J)

| step | what I checked | result |
|---|---|---|
| (6.1) | the identity with f_m^# in the second factor holds for all y, since q_t(y) = 0 off Y_n and hat-Q_m cap Y_n = Q_m | correct |
| Prop. 6, Step 2 | sup over tau; growth with xi_0 = 0, y = 2.1 A D_n: 63 pi A delta M = 0.0198 M; k points in alternate parts of X_n, distances >= abs(j-j') 0.6 D_n/k; (40.4e)^k = e^{0.0392M}; 0.0392-0.8 < -0.75 | correct; all rows abs(xi) <= 10 D_n, positive ones included |
| Step 3 | V/b_n = M^3/(128 D_n) <= D_n; abs(v) > V: sup phi_n int abs(m) <= CM/D_n | correct |
| Lemma 7 | g_n D_n = M^3/8, b_n D_n >= M^3; window 7.7D_n + D_n/4 <= 8D_n | correct |
| Prop. 8, blocks | clusters of the scales n and n+1 at the common boundary coincide because w_n = 2w_{n+1} < g_{n+1}; so the U_n are disjoint and cover E left of -R+b_0/2; a_p = 1 on U_n for n >= 1; for n = 0 the cut-off a_p is int over T = X_0 cap (-inf,-p] | correct |
| Theorem J, Steps 1-4 | frequency gap R/4-b_0 > 2g_0; z = 0 left of -R-b_0/2; f on (0,inf) is not used; e^{-M}+4e^{-M/5} <= e^{-M/6} | correct |

*Is NL inherited by subpieces?* This is never needed: all lemmas are applied to the whole f with the whole sets E, Sigma and with windows rho, sigma; clusters are only a way to sort the pairs (x,y) in E x E. NL is used exactly in the form (3.1), for x in E cap Y_i and *all* y in E.

### 1.5 Section 8 (Theorems K, L, Corollary M): the quoted theorems with M/6

| step | what I checked | result |
|---|---|---|
| K: Theorem 1 of `one-sided-distribution-3`, (T1) | M' = M/6 (norms <= e^{-M/6}, so integrals <= e^{-2M'}); a = 1+abs(E_0), b = abs(Sigma_0)+log M, both > 0; E_0 in (-2R,0), 2R <= 2M^kappa: J_E(a,inf) <= 3+1.45 kappa log M <= 4+2 kappa log M = J; J log(2+M') <= c_0M'; ab <= 2M/log^4 M, J ab log^2(2+M') <= C kappa M/log M <= c_0 M/6 | all hypotheses hold |
| K: limit | b >= log M -> inf, M'/b -> inf, F -> f since R >= M^2 -> inf | f = 0, correct |
| L: Theorem C of [4B] | applied to F, E_0, Sigma_0, level M_1 = M/6, a = 1+abs(E_0), b = 1+abs(Sigma_0), s <= c_L^{1/2} log M = log M/(4C_1): M_1 >= exp(C_1(1+s)) and M_1 exp(-C_1(1+s)) >= (M/6) e^{-C_1} M^{-1/4} >= M^{1/2}; A_0 = 2000a+log M >= 2000a | all hypotheses hold |
| L: end of [4B], Section 7 | uses only g^ = 0 on (-inf,S), norm(g) <= 2, norm(g 1_{x<T}) <= 2e^{-M'}, M' >= M^{1/2}, log M <= abs(T), abs(S) <= C log^2 M, g -> f | correct; g -> f because norm(h) <= 2 norm(F-f) + tails |
| M | c = c_L^{1/2}/(4K): K^2 (2c log M)^2 = c_L log^2 M/4; NL(M,R) with R = 2 exp(M^c): 2. holds since points x <= -R/2 are at scales >= exp(M^c); (-2R,0) meets <= 1.45M^c+4 dyadic intervals; sum 1/i <= c log M + O(1) | correct (but far from optimal, see A2) |

## 2. Attempts to refute

* **Dirac combs.** At the level e^{-M} the tooth at -n contains lags up to M/(pi n), so 2. fails for delta < 1/pi at *every* scale of the comb (for the fixed function f_b = (1+H)^{-b} sum delta_n of my first report) or near its end (regularized comb). With 1/3 in place of delta the regularized comb with eps <= M^{-4} satisfies 1.-4., R = M^4, and the conclusion of Theorem J fails: af = (cut-off)*comb has between the teeth of f^ the tails eps/(2 pi abs(xi+m)), of total norm about (eps/M^{1/2})^{1/2} >> e^{-M/6}. So the remark in Section 9 (delta = 1/3) is right.
* **Clusters.** Replace every tooth of any admissible example by a Cantor-type set, by infinitely many pieces, or by an arithmetic progression with step e^{-e^M}: nothing changes in (3.1)-(3.c). Lags u of a fixed finite pattern (for example a comb plus its translate by u) are critical at the scales r in [delta M/u, M^3/u]; there the two translates interact and the theorem says nothing. For such a sum of two combs the content is again a polynomial-like function, so it is no counterexample to anything.
* **One point far away, the other one near 0.** x <= -R/2, y in E near 0: abs(x-y) about abs(x) > M^3/abs(x), since x^2 >= M^4/4. Consistent; this is where R >= M^2 enters.
* **Gaussians (product M/pi), modulated or squeezed Gaussians.** (-X,-Y) with X, Y >= R/2 would need lags M^{1/2} w and M^{1/2}/w outside of the windows at the scales X, Y, i.e. < delta M/X and < delta M/Y, so XY < delta^2 M. Excluded.
* **Theorem K against known examples.** All examples in the sheet have (1+A)(1+B) >= c M (Gaussian; combs have about M^2 per scale or more). Theorem C of the sheet (clean corners) and Theorem K are both upper bounds for what a hidden function can do; no conflict. The exponent 1/3 occurs in the project only as the necessary condition "M^2 mu nu >= c u^3" for a rise u in one box, not as an example. A hypothetical chain of M^{2/3} boxes with masses M^{-1/2} (total ab = M^{1/3}) would satisfy these conditions; by Theorem K and A2 below it does not exist unless it has critical lags at scales >= exp(M^t) for every t < 2/3. No contradiction with anything known.
* **f = 0 on R_- .** Then the theorem speaks only about Sigma; consistent (log-integrability of f^).
* **Comparison with the first two texts.** Theorem B of the first text (lengths <= delta M/abs(x), gaps >= lambda) is contained, up to the value of delta, in Theorem K with 2M^3/lambda in place of R (then gaps >= lambda exceed M^3/abs(x)), hence with a larger inner part, and with condition 4 (or A1). Theorem I of the second text is not contained in K (long intervals of small total length contain critical lags), and K is not contained in I (gaps of any size below delta M/abs(x)). No contradiction between the three texts; the common core (one density fixed, the other one moved outwards with the same moments, errors added) was checked independently in all three.

## 3. Two improvements, with complete proofs (mine, not audited; they decide what is really open)

**A1. Condition 4 of NL (log_2(X/R) <= e^{M/50}) can be dropped in Theorems J, K, L; in Corollary M the assumption log_2 X <= M^K can be dropped.**

*Local masses.* Y_i^+ = [-6D_i,-D_i/4], N_i^2 = int_{Y_i^+}(abs(f)^2+abs(f^)^2), nu_i^2 = int_{Y_i^+ \ E} abs(f)^2 + int_{Y_i^+ \ Sigma} abs(f^)^2. A point lies in at most 5 of the Y_i^+ (log_2 24 < 5), so sum N_i^2 <= 10, sum nu_i^2 <= 10 e^{-2M}. Put e_i = nu_i(N_i+N_{i+1}) + e^{-2M}(N_i^2+2^{-i}); so sum e_i <= C e^{-M}.

*Lemma 2'.* Let abs(rho) <= 1, supp rho in Y_i, sigma = sigma_1*Phi, abs(sigma_1) <= 1, supp sigma_1 in [-8D_i,-0.9D_i], Phi in N_j, j in {i-1,i,i+1}. Then abs(B(rho,sigma) - int sigma m_rho) <= C e_i. *Proof.* B = int rho f conj(conj(sigma)(D) f). Replacing the first f by f 1_E costs <= C nu_i norm(f^ 1_{supp sigma}) <= C nu_i(N_i+N_{i+1}). Split the second f into the parts off Y_i^+, on Y_i^+ \ E and on Y_i^+ cap E. The kernel satisfies abs(sigma^v(t)) = abs(sigma_1^v Phi^v)(t) <= C D_i e^{-c(b_j abs(t))^{3/4}} for abs(t) >= g_i. First part: abs(x-y) >= D_i/4, Schur's test gives <= C M exp(-c(D_i^2/M)^{3/4}) <= e^{-2M}2^{-i}, since D_i^2/M >= 4^i M^3. Second part: <= C N_i nu_i. Third part: for x in Q_m either y in hat-Q_m or abs(x-y) > g_i; the pairs of the second kind give by Schur's test <= C M e^{-c M^{3/2}} N_i^2 <= e^{-2M}N_i^2. The rest is int sigma m_rho.

*Proposition 5'.* abs(B(beta*Phi_*, tau*Phi'_*)) <= eta_n, where sum_n eta_n <= C e^{-0.95M}. *Proof.* The proof of Lemma 4(a) gives abs(beta^i), abs(tau^i) <= Lambda 2^{-(i-n)}. In Lemma 3 int mu <= N_i^2 (if abs(rho) <= 1). So the step of the scale i costs at most C 4^{-(i-n)} kappa_i with kappa_i = Lambda^2 e_i + Lambda e^{-1.9M}N_i^2: in Lemma 2' both densities carry a factor 2^{-(i-n)}; in Lemma 4(b) one density does, and D_n/D_{i+1} gives the other one. The last term B(beta^K*phi_K, tau^K*phi_K) is <= C Lambda^2 4^{-(K-n)} -> 0 for K -> infinity; neither X nor the pigeonhole principle is needed. So eta_n = C sum_{i>=n} 4^{-(i-n)} kappa_i, and sum_n eta_n <= C sum kappa_i <= C Lambda^2 e^{-M}.

*Proposition 6'.* With int abs(H_v) over X_n <= C(eta_n+e_n) and abs(H_v) <= (C/D_n)e^{0.04M}N_n^2 on abs(zeta) <= AD_n the proof of Prop. 6 gives int_{-8D_n}^{8D_n} G_n <= gamma_n := e^{0.05M}(eta_n+e_n) + e^{-0.9M}N_n^2, sum gamma_n <= e^{-0.8M}; and Lemma 7 becomes norm^2 <= C(gamma_n + e^{-2M}N_n^2).

*Proposition 8'.* Let u_n = a_p f 1_{U_n}. U_n and U_{n'} have a distance >= R/10 if n' >= n+2. Take the kernel k_* of Lemma 7 with R/10 in place of g_n (its mass in abs(t) >= R/2 is <= e^{-2M}/4, as R^2 >= M^4) and phi = 2*1_{[-3.5R,3.5R]}*k_*. Then int phi u_n^ conj(u_{n'}^) = 0 for n' >= n+2, so (even and odd n) int_{-3R}^{3R} abs(sum_n u_n^)^2 <= 4 sum_n int_{-4R}^{4R} abs(u_n^)^2 + 2e^{-2M} <= C sum_n (gamma_n + e^{-2M}N_n^2) + 2e^{-2M} <= e^{-0.7M}. Hence Prop. 8 holds with e^{-0.3M}, for infinitely many blocks. The proof of Theorem J is unchanged. []

**A2. Larger R in Theorem K; Corollary M with every exponent c < 1.** *Let 0 < t < 1, and suppose that for a sequence M -> infinity 1.-3. of NL(M,R) hold with M^2 <= R <= exp(M^t) and (1+abs(E_0))(1+abs(Sigma_0)) <= M^{1-t}/log^5 M. Then f = 0.* *Proof.* As for Theorem K, with J = 4+2M^t: #{i >= 0: 2^i a < 2R} <= 2+1.45M^t; J log(2+M') <= c_0M' because t < 1; ab <= 2M^{1-t}/log^4 M, so J ab log^2(2+M') <= C M/log^2 M <= c_0 M/6; M'/b -> infinity. []
Consequences for f not 0: (i) in Corollary M the critical lag exists at a scale r >= exp(M^t) for *every* t < 1, with no dependence on K (R = 2exp(M^t), product <= K^2(4+2 log M)^2); neither Theorem L nor [4B] is needed. (ii) *If 0 <= theta < 1, t < 1-theta, M >= M(f,theta,t), and E, Sigma are exceptional sets at the level e^{-M} with (1+abs(E))(1+abs(Sigma)) <= M^theta, then E or Sigma has a critical lag at a scale r >= exp(M^t).*

**A3 [sketch, not worked out].** The critical window can probably be reduced to [delta M/r, C_2 M/r], a window of *constant ratio*, and R >= M^2 to R >= C_3 M^{1/2}: use the dilation windows chi(x/r), psi(xi/s), r, s in [rho,4 rho], of the first text (n130_5) with the clusters of this text in place of the intervals J_n, and windows that depend on M (convolution of about 5M uniform densities: compact support, transform <= e^{-4M} u^{-2} for abs(u) >= C_Q M). Then the cross terms need s*gap >= C_Q M only; the growth e^{64 pi A delta M}, Proposition 3, Lemmas 4 and 5 there do not change; Lemma 6 is used at the scale r itself. (In the present text the bump width b_i = D_i/M is forced by T_i^{-1}, and this gives M^2/r at best.) Whether the upper end is then of the right order I do not know: in all combs that I know the teeth are intervals, so they contain *all* lags up to M/(pi r).

## 4. Issues

| no. | place | issue and fix | kind |
|---|---|---|---|
| P1 | Section 1, "Meaning"; Section 9, "Not decided" | "for all sets without critical lags beyond a power of M" forgets condition 4: it excludes functions whose left tails, or those of f^, are larger than e^{-2M} at X = R 2^{e^{M/50}} (tails heavier than about (log X)^{-100}). **Fix:** mention condition 4, or drop it (A1). | to be fixed (interpretation) |
| P2 | Corollary M and "they cannot stop during the first stages of the chain" | true but weak: by Theorem 1 of `one-sided-distribution-3` (A2) critical lags must occur at scales >= exp(M^t) for every t < 1. **Fix:** replace c(K) by an arbitrary t < 1 and use A2 in the proof. | improvement |
| P3 | NL, Corollary M | critical lags are defined pointwise, E and Sigma only up to null sets. **Fix:** "E and Sigma may be changed on null sets". (If almost no pair in E x E is critical, then no pair of density points of E is critical; so in Corollary M the critical pairs even form a set of positive measure.) | cosmetic |
| P4 | Section 3 | f_m^# = f 1_{hat-Q_m} and f^# = conj f^ use the same sign | cosmetic |
| P5 | proof of Theorem K | refers to `constructor.md`, Section 8; for a sheet or a paper the table 1.5 above has to be written out | cosmetic |

No fatal issue, no gap inside a proof.

## 5. The points that decide the validity (own derivation)

1. *Two scales are separated, nothing else.* At the scale D_i a pair (x,y) in E x E with x in Y_i has a lag < w_i = 2 delta M/D_i or > g_i = M^3/(8D_i). The first kind gives transforms of exponential type O(delta M/D_i), i.e. growth e^{O(A delta M)} in discs of radius A D_i; the second kind is invisible for windows of width b_i = D_i/M in the other variable, because b_i g_i = M^2/8 and the windows have Gevrey decay. So E enters only through the equivalence classes, which may be arbitrary measurable sets.
2. *Change of the bump width.* For a polynomial P of degree < k, int (beta*Phi_*)P = int beta S T_i^{-1}(T_i P), and T_iP is interpolated exactly at the k nodes; this defines weights c_j that do not depend on P. T_i^{-1} is bounded by 3 because b_i k <= D_i/120. So the density beta^i with bumps phi_i has the same moments of order < k as the base density, for every i.
3. *Low rows.* A cluster of the block X_n is short for *all* rows abs(xi) <= 10 D_n; its averaged energy density is within e^{-M}/D_n of a polynomial of degree < k there, it is small on X_n, so it is small on the whole interval. This replaces the displacement argument of the second text and is the reason why all lags between delta M/r and M^3/r (long pieces included) must be excluded here.

## 6. What remains open in question (a)

* With the text as it stands: functions with critical lags (abs(x-y) between delta M/abs(x) and M^3/abs(x), for E or for Sigma) at scales beyond every power of M, and functions that violate condition 4. With A1 the second kind disappears.
* So the answer to "only sets with critical lags at arbitrarily large scales?" is **yes, up to logarithms**, in this precise form (A1, A2): if f is not 0, theta < 1, t < 1-theta, M is large and E, Sigma are exceptional sets at the level e^{-M} with (1+abs(E))(1+abs(Sigma)) <= M^theta, then one of them has a critical lag at a scale r >= exp(M^t). (For fixed M the scales are large, not arbitrarily large; lags at smaller scales are harmless.)
* Not every such set is open: if the critical lags come only from long intervals of small total length and there are no gaps below a power of 1/M, Theorem I of the second text applies. A common generalization (choose the nodes among the windows of width b_i that contain no critical pair; needed: these are at least 9/10 of all windows at every scale) should work for the diagonal blocks, but then the low rows of the remaining bad clusters are not covered; not done.
* The logarithms: for sets without critical lags products between M/log^5 M and c M are not excluded. So (a) in its exact form e^{Cab}, and (b) with constants, are open even for them; (c) is settled for them.
* For arbitrary sets only (1+A(M))(1+B(M)) >= c log^2 M is known. I know no example with a product << M.

## 7. Novelty and credit

As in my two earlier reports: nothing on two half-lines with a bound that depends on M was found (30 December 2026). The scale-dependent notion "critical lag" seems to be new. Credits: the question of critical chains and Theorem C are from [4B]; Theorem 1 of `one-sided-distribution-3` and N134 for Theorem K. Not checked by me: the proofs in those texts (audited elsewhere).
