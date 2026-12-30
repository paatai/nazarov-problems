Curated by Paata Ivanisvili

# Hostile audit of `n142_type2_audit_version.md` (N141, N142, FD-Q3: the dual norm has type 2)

Audited file: md5 e2b7a8e85b697c944818a349c427f1d8. Audit started 30 December 2026, 10:37 PT, skeleton saved 10:38 PT, finished 10:54 PT.
No other report on this target was read.

## Result

**Overall: VALID WITH FIXES. All mathematical claims and all proofs are valid; I found no gap and no counterexample. The fixes concern the credits and the comparison paragraph (Issues 1-3) and touch no proof.**
- The main claim L(K) <= 6724 tau(h_K) d(K)^{-4} and its version for countable systems (F in X, all indices) are correct. I also derived them by a second route without Theorems 2 and 3, with tau^2 in place of tau (Points 3 and 4).
- Theorem 2 is not new: it is Theorem 8 of K. Ball's plank paper (1991) in another normalisation (Issue 1).
- The comparison with W. B. Johnson's remark is wrong: his hypothesis is type 2 of X, not of X* (Issue 2).
- Additions: complex scalars follow in three lines (Issue 4); non-reflexive spaces of type 2 do not embed into L^1(nu;E), E UMD (Issue 3); a stronger form of the example in 3.5 (Issue 5).

## Verdicts

| Claim | Verdict | Time (PT) |
|---|---|---|
| Theorem 2 (Bang lemma, nonsymmetric matrix, weights, shifts) | VALID, but not new (Issue 1) | 10:41 |
| Theorem 3 (operator l_2^n -> X_0 with diagonal >= 1) | VALID | 10:42 |
| Lemma 1 (from (D_c) to Gaussian sums) | VALID | 10:43 |
| Theorem 1 (a) (finite systems, L(K) <= 6724 tau d^{-4}) | VALID | 10:43 |
| Theorem 1 (b) (countable systems, F in X) | VALID | 10:43 |
| Corollary 4 (L^p, polytopes) | VALID | 10:43 |
| Remark 4 in 3.5 (Theorem 3 needs the hypothesis) | VALID (wording of the conclusion: Issue 5) | 10:50 |
| Lemma 7, Theorem 5 | VALID | 10:50 |
| Theorem 6 | VALID | 10:50 |
| Section 5 (conditional statements) | VALID as conditional statements; numerical claims not checked | 10:50 |

## Table: step - what was checked - result

| Step | What I checked | Result |
|---|---|---|
| T2, Step 0 | passage eps -> 0 and A + eta I -> A: the y stay in the ball of radius \|a\|, the inequalities are closed | correct |
| T2, Step 1, minimum | \|\|Theta A\|\|_1 >= tr(Theta A) >= sum theta_i, so Phi >= eps sum theta_i; on {prod theta_i = 1} a bounded theta has min theta_i >= (max theta_i)^{-(n-1)}, so the sublevel sets are compact | correct; the factor 1-eps is really needed for this coercivity |
| T2, Step 1, derivative | d\|\|M\|\|_1 = tr(W^T dM) at an invertible M = HW; for dM = d theta_i E_ii A this is (AU)_ii d theta_i with U = W^T | correct |
| T2, Step 1, multiplier | sum theta_i (AU)_ii = tr(Theta A U) = tr H = \|\|Theta A\|\|_1, so n w = Phi(theta) > 0 | correct: (AU)_ii > 1-eps for ALL i |
| T2, Step 2, where the maximum is taken | over the finite set of signs e, for the SYMMETRIC matrix H = Theta A U; the diagonal of H is left out of Psi, the change under e_i -> -e_i is -2e_ia_i(sum_{j != i} H_ij a_j e_j + theta_i z_i) because H_ij = H_ji | correct; symmetry of H is used exactly here |
| T2, norm of y | y = U(a o e), U orthogonal, so \|y\| = \|a\| exactly (no loss for the nonsymmetric matrix) | correct |
| T2, shifts | row i of Theta(Ay+z) is (H(a o e))_i + theta_i z_i; the factor theta_i > 0 cancels | correct |
| T2, degenerate cases | n = 1; a_i = 0; A singular; z_i = 0 | covered |
| T3, minimax | set {\|\|T\|\| <= Lam} compact convex (finite dimension), simplex compact convex, form bilinear: von Neumann's theorem applies; min over j = min over the simplex | correct |
| T3, duality (2) | max of <T, .> over C = conv{xi (x) w} is \|\|T\|\| because X_0** = X_0; C is compact (Caratheodory), 0 in C; separation of u from nu C gives <u,T> > nu \|\|T\|\|, against the definition of nu; components of u = nu sum alpha_l xi_l (x) w_l give (2) | correct; no independence of the x_j is needed |
| T3, nu > 0 | c_1 <= E\|g\| h(e_j) gives h(e_j) >= (pi/2)^{1/2} c_1 > 0 | correct |
| T3, use of type 2 | S = sum G_l (alpha_l^{1/2} w_l), so E\|\|S\|\| <= tau (sum alpha_l \|\|w_l\|\|^2)^{1/2} <= tau: this is the type 2 constant of X_0* (the DUAL norm), with the vectors w_l of X_0*; the only place where the hypothesis enters | correct norm, correct space |
| T3, conditional expectation | (S,Z) jointly Gaussian, M = Cov Z invertible (term delta/n), E[S\|Z] = Cov(S,Z)M^{-1}Z = nu^{-1} sum beta_j (M^{-1}Z)_j x_j; Jensen: E\|\|S\|\| >= E\|\|E[S\|Z]\|\| | correct; covariance of D_beta M^{-1}Z is D_beta M^{-1} D_beta |
| T3, spectral cut | P <= lam^{-1}N because PN = N^{1/2}PN^{1/2} <= N; N_jj = 1 gives P_jj <= 1/lam; N^{-1} >= lam^{-1}(I-P) | correct |
| T3, comparison | C >= C' implies E h(V) >= E h(V') for a seminorm h (independent sum and Jensen) | correct |
| T3, use of (B) | h(D_d P g) <= \|D_d P g\|, E\|D_d P g\|^2 = sum d_j^2 P_jj <= \|d\|^2/lam | correct: h <= \|.\| is exactly \|\|sum y_j x_j\|\| <= \|y\| |
| T3, end | lam^{-1/2}(c_1 - lam^{-1/2}) = c_1^2/4 for lam = 4/c_1^2; 1 = sum d_j mu_j^{1/2} <= \|d\| (1+delta)^{1/2} | correct; order of the constants: beta, nu, alpha_l, xi_l, w_l, then delta -> 0; lam depends only on c_1 |
| Lemma 1, large y_j | (D_c) for b = e_j gives \|\|x_j\|\| >= c; R >= y_j \|\|x_j\|\| by Jensen | correct |
| Lemma 1, small y_j | ES^2 = delta(1-delta) sum y_j^4 + delta^2 <= 2 delta^2; Hoelder ES <= (ES^{1/2})^{2/3}(ES^2)^{1/3}; so ES^{1/2} >= (delta/2)^{1/2} = c/4 | correct |
| Lemma 1, contraction | factor 2 (symmetrization) times 2 (Ledoux-Talagrand Th. 4.12, phi = \|.\|, phi(0) = 0, bounded index set); then eta_j in {0,1} is removed by Jensen | correct; 4R >= c^2/8 |
| the step with c^4 | c_1 = c^2/40.2 (from (2/pi)^{1/2}/32 = 1/40.106), 4 tau/c_1^2 = 6464.2 tau c^{-4} | correct; c^{-4} = (c^{-2})^2 comes from lam = 4/c_1^2 in T3 |
| T1(a), quotient | span{x_j} is the annihilator of the common kernel N, so (X/N)* = E_0 isometrically and X_0 = X/N; open unit ball onto open unit ball | correct; (B), (D_c) pass to X_0 |
| T1(a), composition | x_i(Ty) = (Ay)_i with A_ij = x_i(Te_j), A_jj >= 1; T2 gives y, \|\|Ty\|\| <= \|\|T\|\| \|a\|; lift with norm < 6724 tau c^{-4} | correct; T2 is needed for a non-symmetric A, that is where the pair T2/T3 fits together |
| T1(a), L(K) | X = span K with the gauge of K (K may have empty interior), h_K a seminorm with tau(h_K) = type 2 constant of X* | correct |
| T1(b), X_1 | finite net on the unit sphere of span{x_j : j in B}; X_1* = X*/(annihilator of X_1), quotient maps do not increase the type 2 constant | correct; (D_c) is used for b supported in B only |
| T1(b), blocks | sum nu_j a_j^2 <= 4 + 4/3; T2 for nu_i^{1/2} A_ij nu_j^{-1/2} (diagonal unchanged) | correct |
| T1(b), limit | \|\|T_k y_{B_k}^{(K)}\|\| <= const 2^{-k} uniformly in K, coordinates converge blockwise, so F_K converges in NORM in X; each condition \|z_i + x_i(.)\| >= a_i is closed | correct: F lies in X, no weak* limit and no reflexivity is used; ALL i in J |
| C4(a) | tau(h_K) <= (E\|g\|^p)^{1/p} <= p^{1/2} by Fubini and the triangle inequality in L^{p/2} (real phi_j) | correct |
| C4(b) | E max of N \|Gaussian\| <= s (2 ln 2N)^{1/2} | correct |
| 3.5, Remark 4: d(K) >= 0.6 | Khinchine constant 2^{-1/2}; concavity of the root: \|\|(sum b_j^2 psi_j^2)^{1/2}\|\|_1 >= sum b_j^2 \|\|psi_j\|\|_1 = 2^{3/2}/pi; product 0.6366 | correct |
| 3.5, Remark 4: \|\|T\|\| >= m^{1/2}/4 | average over the group O(2): the planes of cos kt, sin kt are irreducible and pairwise inequivalent, so T becomes p_k Id on them, p_k = half the trace >= 1; pairing with F - 1 (\|\|F-1\|\|_1 <= 2) | correct; stronger form in Issue 5 |
| Lemma 7 | the minimal values increase; the last element was a candidate in every step; means | correct; tested (400 random cases) |
| T5(a) | x^{(i)} depends only on signs chosen before; h~_i does not depend on x_i; \|dh~_i/dx_j\| <= a_i I_ij in the whole cube | correct; tested, min \|v_i\|e^r/a_i = 1.003 |
| T5(b) | Z(tau^j) <= Z(tau) gives int psi(X_j) <= int X_j; nu(s)/nu(s^j) <= e; \|G_j(s)-G_j(s^j)\| = 2; psi(-x) >= psi(x); 2/(3(1+e)) = 0.179 > 1/6 | correct; tested |
| T6, Farkas | I derived (5)-(7) again from the system in (kappa, mu); signs correct; mu_j = 0 gives no condition (5) for i = j | correct |
| T6, good implies claim | R_i <= 2g_i + g_i' <= 3g_i; \|g_i'\| <= R_i gives g_i' >= -g_i | correct |
| T6, KKM | g in C_e forces g(e) > 0; on the boundary a vertex s with g_i(s) = 0 < g_j(s) exists (connected graph), there (s,j) is not good because lambda > 0; KKM for relatively open sets follows from the closed version by shrinking (finite cover by small balls that miss the faces not containing their centre) | correct |
| T6, contradiction | Z_ij >= z_i^j uses (5) once when sigma_i = -s_i^{(j)}; Z' strictly column diagonally dominant with non-positive off-diagonal entries, so Z'^{-1} >= 0 | correct |
| T6, linear program | the statement is one linear program in (g, kappa); solved for n = 2, 3, 4, 265 random lambda with ratios up to e^{10}: always feasible with g > 0, in these samples even with the constant 1 in place of 3 | no counterexample |
| Section 5, (i), (ii) | separation, cancellation of h_j on the edges, passage from (S_n) to (T) for n+1, (S_1) | correct as conditional statements; the numerical claims and "log.md, N29(b)" were not checked |

## Points that decide the validity, with my own derivation

**Point 1: Theorem 2.** Besides the line-by-line check above, Theorem 2 follows from a published theorem (Ball 1991, Theorem 8; derivation in Issue 1). So it is certain.

**Point 2: Theorem 3.** The heart is a lower bound for a nuclear norm. Let u: l_2^n -> Y = X_0*, u e_j = x_j. By trace duality nu(beta) is the nuclear norm of u D_beta, and the minimax theorem reduces
Theorem 3 to nu(beta) >= c_1^2/(4 tau) sum beta_j. A nuclear representation is u D_beta = V L with L: l_2^n -> l_2 (rows of L^T: alpha_l^{1/2} xi_l), |L|_HS <= 1, and V G = sum alpha_l^{1/2} G_l w_l, E||V G|| <= nu tau.
If L is injective, V G >= (in the sense of covariances) V restricted to the range of L, i.e. E||V G|| >= E h(D_beta L^{-1} g'). For a *diagonal* L = diag(l_j) this is E h(D_{beta/l} g) >= c_1 |beta/l| >= c_1 sum beta_j/|l| by
Cauchy-Schwarz. For a general L one writes L = L_0 diag(l_j) with unit columns; the Gram matrix N = L_0^T L_0 has N_jj = 1, and the part of the space where N > lam has diagonal entries <= 1/lam, so it can
be cut off at the cost of a factor. This is Step 3 of the file; I repeated the computation and get the same constant c_1^2/4. The norm in which type 2 is used is the norm of Y = X_0* (vectors w_l), as it must be.

**Point 3: a second, independent proof of the main claim, with tau^2 in place of tau** (without Theorems 2 and 3; it uses Lemma 1 and Bang's classical lemma only).
*Let Y be a finite-dimensional normed space with type 2 constant tau, x_1,...,x_n in Y, ||sum y_jx_j|| <= |y| and E||sum g_jy_jx_j|| >= c_1|y| for all y. Then for a_j >= 0, |a| <= 1, and real z_j there is F in Y* with
||F|| <= tau^2/c_1^2 and |z_j + F(x_j)| >= a_j for all j.* With c_1 = c^2/40.2: **L(K) <= 1617 tau(h_K)^2 d(K)^{-4}.**

*Step A: a quadratic form q >= 0 on Y with q(w) <= ||w||^2 for all w and q(x_j) >= rho^2 := (c_1/tau)^2 for all j.* The set Q of the forms q >= 0 with q <= ||.||^2 is convex and compact, sum beta_jq(x_j) is bilinear in (q, beta),
so by the minimax theorem it suffices to show m(beta) := max_{q in Q} sum beta_jq(x_j) >= rho^2 for beta in the simplex. Let m > m(beta), t = sum beta_j x_j (x) x_j, A = m conv{w (x) w: ||w|| <= 1} (compact), P the closed cone of
the positive tensors sum w (x) w. If t were not in A - P, a separating quadratic form q would satisfy q(t) > sup_{A-P} q; then q >= 0 on P, and sum beta_jq(x_j) > m max_{||w||<=1} q(w), which contradicts m > m(beta). So there are
w_l with sum ||w_l||^2 <= m and sum w_l (x) w_l >= sum beta_j x_j (x) x_j. The Gaussian vector sum G_lw_l has the larger covariance, hence
tau m^{1/2} >= E||sum G_lw_l|| >= E||sum g_j beta_j^{1/2} x_j|| >= c_1. So m >= rho^2.

*Step B: Bang.* Let H_ij = q(x_i,x_j) (the bilinear form of q), H_ii >= rho^2. For signs e that maximise (1/2) sum_{i != j} H_ija_ia_je_ie_j + rho^2 sum z_ia_ie_i one gets |sum_j H_ija_je_j + rho^2z_i| >= H_iia_i >= rho^2a_i. Let w = sum a_je_jx_j and
F = rho^{-2} q(w, .) in Y*. Then F(x_i) = rho^{-2} sum_j H_ija_je_j, and ||F|| <= rho^{-2} q(w)^{1/2} <= rho^{-2}||w|| <= rho^{-2}. QED

**Point 4: countable systems. Do ALL inequalities survive, and is F in X?** In the file no weak* limit is taken. The section F_K = sum_{k<=K} T_k y^{(K)}_{B_k} has terms of norm <= C 2^{-k} with C independent of K, and for fixed k the vector
y^{(K)}_{B_k} runs in a fixed finite-dimensional ball. A diagonal subsequence converges in every block, the tails are uniformly small, so F_K converges in the NORM of X. The set {f : |z_i + x_i(f)| >= a_i} is norm closed and contains
F_K for all K with n_K >= i; so the limit satisfies all inequalities, and it lies in X. The off-diagonal terms are not neglected: Theorem 2 is applied to the whole matrix (x_i(T_{k(j)}e_j))_{i,j<=n_K}, which does not depend on K
except for its size; that is why the operators T_k must be fixed before K. This order is respected (n_k, then X_1 and T_k for B_k, then K, then y^{(K)}).

*Independent check with the forms of Point 3.* For every block choose a finite-dimensional X_k in X that norms span{x_j : j in B_k} up to 1-delta, and by Step A a Hilbert space H_k and R_k: X_k* -> H_k with ||R_k|| <= 1 and
|R_k(x_j|X_k)| >= rho = (1-delta)c_1/tau for j in B_k. S: H = (sum H_k)_2 -> X, S(xi_k) = sum_k 2^{-k/2}R_k* xi_k has norm <= 1 and is COMPACT (norm limit of finite-rank operators). Let r_i = S* x_i, so |r_i|^2 >= 2^{-k(i)}rho^2 and
||S*x|| <= ||x||, and let t_i = 2^{k(i)}rho^{-2}a_i, so sum t_i^2 <= (16/3)rho^{-4}. Bang's lemma for the first n indices gives signs with |z_i + <r_i, xi^{(n)}>| >= |r_i|^2t_i >= a_i, i <= n, where xi^{(n)} = sum_{j<=n} e_jt_jr_j and
|xi^{(n)}| = |S*(sum e_jt_jx_j)| <= (16/3)^{1/2}rho^{-2}. A weakly convergent subsequence xi^{(n)} -> xi gives S xi^{(n)} -> F = S xi in norm, <r_i,xi^{(n)}> -> <r_i,xi> = x_i(F) for every i, and ||F|| <= 3800 tau^2 c^{-4}. So the statement of
Theorem 1 (b) is true also by a second route (with tau^2).

**Order of the constants in Theorem 1.** c, tau given; c_1 = c^2/40.2; lam = 4/c_1^2; for (b): delta (from 6464.2(1-delta)^{-2} <= 6724), the sequence a, the n_k, the spaces X_1 and operators T_k, then K. Nothing is circular.

## Attempts to refute (examples)

None of these examples contradicts a claim.

1. *Theorem 2, rank one.* A = u v^T with u_iv_i >= 1: Ay = u<v,y>, the number s = <v,y> runs through [-|v||a|, |v||a|], and the forbidden open intervals around -z_i/u_i have total length 2 sum a_i/|u_i| <= 2 sum a_i|v_i| <= 2|a||v|. So the
   statement is true and the constant 1 is best possible (n parallel planks).
2. *Theorem 2, non-symmetric.* For A = [[1,1],[-1,1]] Bang's choice of signs fails for A itself (Ball's remark after Lemma 3); with y = U(a o e) the statement holds. The orthogonal factor is what makes it true.
3. *Theorem 1, ellipsoids.* tau = 1. Nazarov's example has L(K) of the order d(K)^{-2}; the claim d(K)^{-4} is weaker. Cube m^{-1/2}[-1,1]^m: d = m^{-1/2}, L = m^{1/2}, claimed bound of the order m^{5/2}.
4. *Theorem 1 and the trigonometric body of Remark 4.* There tau(h_K) >= c m^{1/2} is forced by Theorem 3, so Theorem 1 gives only C m^{1/2} although L(K) <= C. Consistent, and it shows that Theorem 1 does not contain Nazarov's theorem.
5. *Theorem 3, L^p.* For Y = l_p^n, p >= 2, x_j = e_j the best T is the identity (average over the signs), ||T|| = n^{1/2-1/p}; c_1 is of the order p^{1/2}n^{1/p-1/2}, tau <= p^{1/2}: the claim ||T|| <= 4 tau/c_1^2 holds.
6. *Theorem 1 (b), completeness.* For the incomplete space span{psi_j} with the L^2 norm the conclusion is false; the proof uses completeness where the series sum T_ky_{B_k} is summed. The sheet has an example where one right side a is
   solvable for all finite subsystems but not for the whole system; there (D_c) fails, which is assumed here for all b.
7. *Theorem 6* was solved as a linear program, *Theorem 5 and Lemma 7* on 400 random nonlinear F (see the table). No violation.

## Issues (fatal / to be fixed / cosmetic) with the text of every fix

**Issue 1 (to be fixed; credit, not validity). Theorem 2 is not new: it is Theorem 8 of K. Ball, The plank problem for symmetric bodies, Invent. Math. 104 (1991), 535-543
(arXiv:math/9201218, p. 12), in another normalisation.** The file says that Ball has "l^1 bounds instead of l^2 bounds". This is wrong. Ball's Theorem 8 reads: *Let (a_ij) be a real
n x n matrix with 1's on the diagonal, (m_i) real numbers, (w_i) positive numbers. Then there is (lambda_j) with sum_j lambda_j^2/w_j <= sum_j w_j and |sum_j a_ij lambda_j - m_i| >= w_i for
every i.* (For equal weights w_i = 1/n this is the l^2 bound sum lambda_j^2 <= 1/n, stated on p. 6 and proved on pp. 10-11.)

*Theorem 2 from Ball's Theorem 8 (my derivation).* Let first all a_i > 0. Apply it to B_ij = a_i A_ij/(A_ii a_j) (ones on the diagonal), w_i = a_i^2, m_i = -a_i z_i/A_ii. It gives lambda with
sum lambda_j^2/a_j^2 <= sum a_j^2 and |sum_j B_ij lambda_j - m_i| >= a_i^2. Put y_j = lambda_j/a_j. Then |y| <= |a|, and (a_i/A_ii)|(Ay)_i + z_i| >= a_i^2, so |(Ay)_i + z_i| >= A_ii a_i >= a_i.
If some a_i = 0, replace a_i by eps and let eps -> 0 (compactness). Conversely Theorem 2 for A' = (w_i^{-1/2} a_ij w_j^{1/2}), a_i = w_i^{1/2}, gives Theorem 8. So the two are equivalent.

*Text of the fix.* In the header of Theorem 2 write "(K. Ball 1991, Theorem 8, equivalent form)". In the comparison paragraph replace the sentence "Theorem 2 with a = (1,...,1) ... (Invent. Math. 104
(1991))" by: "Theorem 2 is Theorem 8 of K. Ball (Invent. Math. 104 (1991)) after a change of the normalisation; we give a short proof, in which the minimisation of the trace norm in Ball's
Lemma 4 is replaced by the minimisation of ||Theta A||_1 - (1-eps) sum theta_i, so that Ball's Lemma 5 is not needed." The passage to infinite systems by weights that make the tails uniformly
small and the limit strong is also the idea of Section 3 of that paper (proof of Theorem 1 there); say so in 3.4 (b).

**Issue 2 (to be fixed; wrong comparison). The remark of W. B. Johnson (MathOverflow 22587) uses the opposite hypothesis.** There u_1,...,u_n lie in X, the functional is sought in X*, and "X* has
type 2" is type 2 of the space in which the solution is sought: with the norm-one biorthogonal u_k^* the vector n^{-1/2} sum eps_k u_k^* has norm <= T_2(X*) for suitable signs. In the notation of the audited
file this is type 2 of X (the norm with the unit ball K), while Theorem 1 assumes type 2 of X* (the norm h_K). *Text of the fix:* "For flat weights and x_j with biorthogonal functionals of norm one in X,
W. B. Johnson (MathOverflow 22587) gives a bound by the type 2 constant of X itself; Theorem 1 assumes type 2 of the dual norm, which is a different hypothesis."

**Issue 3 (to be fixed; an open remark can be closed).** Section 1 says that it "was not examined" whether non-reflexive spaces of type 2 can embed into L^1(nu;E) with E UMD. They cannot. *Text:* "Let E be reflexive and Z a closed subspace
of L^1(nu;E) without a subspace isomorphic to l^1. Then Z is reflexive. (After a change of density nu is a probability measure on the support of a given sequence. Let (f_n) be bounded in Z. By the subsequence splitting lemma for the functions |f_n|_E a
subsequence has f_n = u_n + v_n with (u_n) uniformly integrable and v_n disjointly supported. (u_n) is relatively weakly compact, since E is reflexive (Dunford's theorem; Diestel-Uhl, Vector Measures, Th. IV.2.1); let u_n -> u weakly. If a subsequence of
||v_n|| tends to 0, then a subsequence of f_n converges weakly, and its limit is in Z. Otherwise ||v_n|| >= eta > 0; by Mazur's theorem there are successive convex combinations g_k of the f_{2n}-f_{2n+1} whose u-parts have norm <= eta 2^{-k}; their v-parts are
disjoint with norms >= 2 eta, so (g_k) is equivalent to the basis of l^1, a contradiction.) A space of type 2 does not contain l^1. So a non-reflexive space of type 2 is not covered by the condition 'Z embeds into L^1(nu;E), E UMD'."

**Issue 4 (improvement; Section 7 says that complex scalars are not treated).** They follow from the real case in three lines. *Text:* "Let X be complex, x_j in X* with (B) and (D_c) for the moduli, z_j complex. On the real space X_R the functionals
u_j = Re x_j satisfy (B). For b >= 0 and f in X the mean over theta of sum b_j|Re(e^{i theta}x_j(f))| is (2/pi) sum b_j|x_j(f)|; so (D) holds for (u_j) with the constant 2c/pi. The map x -> Re x is a real isometry of X* onto (X_R)*, so tau is the same.
Theorem 1 for the shifts Re z_j gives F with |z_j+x_j(F)| >= |Re z_j+u_j(F)| >= a_j and ||F|| <= 9000 (pi/2)^4 tau c^{-4} <= 55000 tau c^{-4}." So N141 and N142 are answered for real AND complex X with X* of type 2.

**Issue 5 (wording; Remark 4 in 3.5).** "One linear operator T does not suffice" is proved in the file only for operators with diagonal >= 1. This is not the property that one needs (A = a permutation matrix has diagonal 0 and also works). The stronger statement
is true with the same constant. *Text:* "Let T: l_2^m -> X_0 be linear such that for every i some y with |y| <= 1 has |x_i(Ty)| >= 1 (this is necessary if T(B_2^m) contains solutions for all unit vectors a). Then ||T|| >= m^{1/2}/4. Indeed |T*x_i| >= 1 for all i. For G = F-1
(F the Fejer kernel) and every rotation or reflection R, |T*RG| <= ||T|| ||G||_1 <= 2||T||. The mean of |T*RG|^2 over R is sum_k p_kG_k^2 with p_k = (|T*x_{kc}|^2+|T*x_{ks}|^2)/2 >= 1, so 4||T||^2 >= 2 sum_{k<=N}(1-k/(N+1))^2 >= N/2 = m/4." So no ellipsoid inside CK, C < m^{1/2}/4,
contains solutions for all a. The last half sentence of the remark ("has to depend on a in a nonlinear way") should be replaced by this.

**Issue 6 (cosmetic).**
(a) "For L^p, p >= 2, the constant improves from the order p^2 to p^{1/2}": say that the DUAL norm h_K is an L^p norm with p >= 2 (X is a quotient of L^{p'}). For X = L^p, p >= 2, itself the bound 5 d^{-2} without p is on the sheet of N141, item (ii), and in
Nazarov's paper; Theorem 1 does not apply there. (b) Remark 2 in 3.5: for general phi_j in L^p(mu), 1 < p <= 2, quote item (ix)(b) of the sheet of N141 (Z is a subspace of L^1); item (ii) treats Bessel systems on a probability space. (c) Theorem 6: give a
reference for the KKM lemma with relatively open sets, or the shrinking argument from the table. (d) The comparison should name the criterion (xiv) of the sheet of N141 (a seminorm between h_K and h_K^{1-theta}|.|^theta with martingale constants); it is
not known whether spaces of type 2 satisfy it. (e) The numerical statements in Section 5 and the quotation "log.md, N29(b)" cannot be checked from the file; keep them out of a paper or give the proofs.

**Remark for the constructor (not an error).** By Point 3 the qualitative content of Theorem 1 is: *if h_K has type 2, then K contains an ellipsoid E with d(E) >= c^2/(40.2 tau)*, and for ellipsoids L(E) <= d(E)^{-2} is on the sheet (item (ii), Bang). (For an
ellipsoid E with h_E^2 = q one has d(E) = min_j q(e_j)^{1/2} exactly.) Theorems 2 and 3 improve tau^2 to tau; for tau < 4 the bound 1617 tau^2 is even smaller than 6724 tau. For a paper I recommend to give this short proof first. It also shows what a
counterexample to FD-Q3 must avoid: bodies K_m with d(K_m) >= c and L(K_m) -> infinity contain no ellipsoids E_m with d(E_m) >= c' for a fixed c' > 0.

## Relation to the question of the sheet; what stays open

**N141** asks whether every Banach space X in L^2 with ||f||_2 <= ||f||_X that satisfies the dual condition (D) is large; the author expects a counterexample. Theorem 1 answers this positively for every X whose dual has type 2 and every Bessel system, with F in X and all
inequalities, real scalars (complex scalars: Issue 4). **N142** (finite largeness implies largeness) is then also positive for these X. The general questions stay open, and so does FD-Q3 for bodies K with unbounded tau(h_K). The file says this correctly (status PARTIAL).
Two limits should be said openly: (1) the spaces of the source (C(T), L^p with p > 2, H^infinity, U(T)) are not in the new class: their duals do not have type 2, C(T)* and H^infinity* even contain l^1. (2) For N142 alone the sheet already has the answer yes if the closed span
of the x_j in X* is reflexive; so for N142 the new part is the case of a non-reflexive span of type 2.

## Novelty and credit

*Relative to the two sheets.* New: the class "X* has type 2" without any loss (it contains spaces that are neither UMD nor embed into the classes on the sheet, see Issue 3). For dual norms h_K of L^p type, p >= 2, boundedness was known (item (xv), order p^2); the new order is
p^{1/2}. For convex hulls of N pairs of points the sheet gives (item (xviii)) the order (ln 2N)^{1/2}(ln em)^{1/2} c^{-4} or c^{-6} ln(em); new is (ln 2N)^{1/2} c^{-4}. Lemma 1 is item (xiii) of the sheet.

*Relative to the literature* (short search, 30 December 2026). Opened: Ball 1991 (complete), Lust-Piquard 1997 and Verreault's survey (searched for type, cotype and matrix lemmas), MathOverflow 22587 (complete), Schechtman-Tomczak-Jaegermann-Vershynin (Theorem 7). Kashin-Tzafriri 1995: statements only.
Not opened: Nazarov 1997 and Ball's survey of 2001; I know their statements from Verreault's survey and from the sheets.
- **Theorem 2 is not new**: Ball 1991, Theorem 8 (Issue 1).
- Theorem 3 and Theorem 1: I found no such statement. Nazarov treats X = L^p, 2 <= p <= infinity, Lust-Piquard von Neumann algebras with a trace; there the dual norms have cotype 2, not type 2. The papers of Kashin and Tzafriri (East J. Approx. 1 (1995)) give lower bounds for suprema of random
  sums, not solutions of coefficient problems.
- The closest published result that I found has the same hypotheses for equal weights: G. Schechtman, N. Tomczak-Jaegermann, R. Vershynin, *Maximal l_p^n-structures in spaces with extremal parameters*, Theorem 7: if u: l_2^n -> Y has norm <= M and E||ug|| of order at least n^{1/2}, and Y has
  type p, then u satisfies a lower (weak) l_p estimate, normalised, on a proportional set of coordinates. It should be cited next to Theorem 3 (which keeps ALL coordinates but gives only an operator with a large diagonal).
- The qualitative part of Theorem 3 (with tau^2) is standard technique: E||ug|| <= tau pi_2(u*) (Tomczak-Jaegermann, *Banach-Mazur distances and finite-dimensional operator ideals*, Theorem 12.2), Pietsch's domination theorem and a minimax argument (Point 3). The spectral cut that gives tau instead of tau^2
  seems to be new. A specialist for operator ideals should be asked before novelty is claimed.
