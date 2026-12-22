Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): linear statistics of zeros of the GEF at the critical scale (problem N078), statements A, B, C, D

Started 22 December 2026, 02:02 PT (first attempt lost, restarted 02:47 PT). First version (statements A, B): 03:37 PT. Statements C added: 03:39 PT. Theorem 10, Corollary 11: 04:09 PT; Theorem 12, Corollary 13 (statements D complete): 04:15 PT. Final version: 04:25 PT.
Files read: `blind_statements_A.md` (md5 e32d750f...), `blind_statements_B.md` (dde23dbc...), `blind_statements_C.md` (94c5cbe4...), `blind_statements_D.md` (d49d31b4..., read at 03:44 PT). No other file of the folder was opened and the folder was not listed. The level-2 hints (`blind_hints_BCD.md`) were not opened, and the constructor and audit files were not opened.

## Verdicts

| claim | verdict | where |
|---|---|---|
| A: Theorem 1 (pressure) | **VALID**; also p(s) = sup_L L^{-2}log Z_L(s) for s > 0 | 2.1 |
| A: Theorem 2 (critical scale) | **VALID** | Section 4 |
| A: Theorem 3 (spread deviation, linear part) | **VALID** | 4.6 |
| B: Theorem 4 (critical point -2/pi) | **VALID**; the term gamma/2 in (b) can be dropped; **p(-2/pi) = (log 2pi - gamma)/pi** | Sections 3, 7 |
| B: Corollary 5 | **VALID** | Section 5 |
| C: Theorem 6 (all bounded h) | **VALID** | (a) Section 4, (b) Section 6 |
| C: Theorem 7 (Gaussian part) | **VALID** | Section 3 |
| C: Corollary 8 | **VALID** | Section 6 |
| C: Corollary 9 (one formula for all t) | **VALID**, given the four quoted results of the project (not re-proved here) | Section 6 |
| D: Theorem 10 (lower bound for p') | **VALID** | Section 7 |
| D: Corollary 11 (sharp criterion) | **VALID** | Section 7 |
| D: Theorem 12 (p is C^{1,1}_loc on (-2/pi,0)) | **VALID** | Section 8 |
| D: Corollary 13 (strict convexity of J_+) | **VALID** | Section 8 |

## 1. Tools

### 1.1. Notation
F^(z) = F(z)e^{-|z|^2/2} (only its modulus and joint phases matter), U = log|F^| + gamma/2 (this is U-bar of the sheets), D(z,R) discs, |E| = area of E. For real s in L^1_loc for which the integral makes sense a.s. put

 Lam(s) = log E exp( int_C s U dA ) in (-oo,+oo], Lam_r(s) = r^{-2} Lam( s(./r) ).

E U(z) = 0, hence by Jensen **Lam(s) >= 0** when int|s|(1+|U|) is integrable. All s below have bounded support.
*Covariance.* E F(z)conj F(w) = e^{z conj w}; |E F^(z)conj F^(w)| = e^{-|z-w|^2/2}. For every w the process e^{-z conj w - |w|^2/2}F(z+w) is again a GEF, so U is stationary; Lam(s(.-v)) = Lam(s).
*White noise.* If W is a complex white noise on C (E|W(E)|^2 = |E|), then F(z) = pi^{-1/2} int e^{z conj u - |u|^2/2} dW(u) is a GEF, because (1/pi) int e^{z conj u + conj(w) u - |u|^2}dA(u) = e^{z conj w}. The normalized kernel has modulus pi^{-1/2}e^{-|z-u|^2/2}. For Borel sets B write F_B for the same integral over B: F_B, F_B' are independent if B, B' are disjoint, F = F_B + F_{C\B}, and
 (1.1) E|F^_B(z)|^2 = pi^{-1} int_B e^{-|z-u|^2}dA(u); it is <= e^{-d^2} if dist(z,B) >= d.
"Gaussian vector" always means centred, circular complex Gaussian. A function Psi on C^N is psh if it is plurisubharmonic. exp of a psh function is psh.

### 1.2. Exact inequalities
**(M+)** Let X, X' be Gaussian vectors in C^N with covariances S <= S' and Psi >= 0 psh with at most polynomial growth. Then E Psi(X) <= E Psi(X').
*Proof.* X' = X + Y in law, Y independent Gaussian; E_theta Psi(x + e^{i theta}Y) >= Psi(x) for uniform theta. QED
**(M-)** Let phi_j be non-increasing [0,oo) -> [0,oo], X with covariance S >= cI, c > 0, Y standard Gaussian in C, g in C^N fixed. Then E prod phi_j(|X_j + g_j|) <= prod_j E phi_j(c^{1/2}|Y|).
*Proof.* X = c^{1/2}(Y_1,...,Y_N) + X', independent. Conditionally on X' the factors are independent, and g -> P(|c^{1/2}Y + g| < rho) is maximal at g = 0; phi_j is a mixture of indicators of [0,rho). QED

*Laplace representation.* For alpha > 0, eps >= 0: (|x|^2+eps^2)^{-alpha/2} = Gamma(alpha/2)^{-1} int_0^oo t^{alpha/2-1}e^{-t eps^2}e^{-t|x|^2}dt, and for a Gaussian vector X with covariance S and T = diag(t_j), E exp(-sum t_j|X_j|^2) = det(I + TS)^{-1}.

**(I1) Supermodularity for non-positive exponents.** For bounded measurable a, b, w >= 0 with bounded support
 Lam(-a-b-w) + Lam(-a) >= Lam(-a-b) + Lam(-a-w) (values +oo allowed on the left).
In particular (a = 0) Lam(-b-w) >= Lam(-b) + Lam(-w), and Lam(-b) is non-decreasing in b.
*Proof.* First let X be a Gaussian vector with covariance S > 0, eps > 0, and H(alpha) = log E prod_j(|X_j|^2+eps^2)^{-alpha_j/2} for alpha in (0,oo)^N. By the Laplace representation e^{H(alpha)} = int prod_j Gamma(alpha_j/2)^{-1}t_j^{alpha_j/2-1}e^{-eps^2t_j} det(I+TS)^{-1}dt. For i != j, d^2H/dalpha_i dalpha_j = (1/4)Cov(log t_i, log t_j) under the probability density q_alpha(t) proportional to the integrand. Now d^2/dt_idt_j ( -log det(I+TS) ) = |((S^{-1}+T)^{-1})_{ij}|^2 >= 0, so log q_alpha has non-negative mixed second derivatives also in the variables log t_i; q_alpha is MTP2, and by the FKG inequality for such densities the covariance is >= 0. Hence H is supermodular on (0,oo)^N, i.e. H(alpha+beta+omega)+H(alpha) >= H(alpha+beta)+H(alpha+omega) for beta, omega >= 0 with disjoint supports; since in the diagonal directions H is convex (Hoelder), all entries of the Hessian are >= 0 and the inequality holds for all beta, omega >= 0. By continuity it holds for alpha >= 0. For continuous a,b,w use Riemann sums over fine grids (S > 0 since distinct points give linearly independent kernels): the functionals exp(-int a (1/2)log(|F^|^2+eps^2)) are bounded, so the inequality passes to the limit; it extends to bounded measurable a,b,w by L^1-approximation (dominated convergence). Let eps -> 0 (monotone convergence in each term). QED

**(I2) Superadditivity for non-negative exponents.** For s, t >= 0 bounded with bounded support: Lam(s+t) >= Lam(s) + Lam(t).
*Proof.* Let u, v be smooth functions on C^N such that e^u, e^v are psh, invariant under x -> e^{i theta}x, with all derivatives of polynomial growth. For |w| < 1 let (z,y) be Gaussian in C^{2N} with E z_j conj z_k = E y_j conj y_k = delta_jk, E y_j conj z_k = w delta_jk, and G(w) = E e^{u(z)}e^{v(y)}. Since dE Psi/dE(y_j conj z_j) = E d_{y_j} dbar_{z_j} Psi for Gaussian vectors, d_w dbar_w G = sum_{j,k} E [d_{z_k}dbar_{z_j}e^{u}](z) [d_{y_j}dbar_{y_k}e^{v}](y) = E trace(A B) >= 0, A, B being the (non-negative) complex Hessians. So G is subharmonic; it is radial by the invariance; hence G(1-) >= G(0): E e^{u+v} >= E e^u E e^v. Apply this to F_N = sum_{k<N} zeta_k z^k/sqrt(k!), u(zeta) = int s (1/2)log(|F_N^|^2+eps^2), v with t in place of s; these are psh. Let N -> oo and eps -> 0; uniform integrability follows from (M+) (moments of order 2 increase with N) and Section 1.3. QED

**(I3) Opposite signs.** For s, sigma >= 0 bounded with bounded support: Lam(s - sigma) <= Lam(s) + Lam(-sigma).
*Proof.* For finitely many points, e^{-v} = prod(|X_j|^2+eps^2)^{-alpha_j/2} is a mixture (with positive weights) of functions e^{-sum t_j|X_j|^2}. Multiplying the Gaussian law of F by such a factor gives det(I+TS)^{-1} times a Gaussian law with smaller covariance. By (M+), E[e^{u}e^{-sum t_j|X_j|^2}] <= det(I+TS)^{-1}E e^{u} for psh e^u. Integrate over t: E e^{u-v} <= E e^u E e^{-v}. Pass to the limit as before. QED

**(I4) Regularization for non-negative exponents.** Let F be any Gaussian analytic function with 1/2 <= Var F^(z) <= 1 on supp s, s >= 0 bounded with bounded support, 0 < eta <= 1, eta' = 2^{-1/2}e^{-gamma/2} eta. Then
 E exp( int s max(log|F^|, log eta') ) <= (1+eta^2)^{(1/2) int s} E exp( int s log|F^| ), and for 0 < eta' <= 1/4
 (1.2) E exp( int s log(|F^| + eta'^2) ) <= e^{4 eta' int s} E exp( int s log|F^| ).
*Proof.* Let G be an independent copy of F, v = Var G^(z), E_1(x) = int_x^oo e^{-t}dt/t >= -gamma - log x. For fixed a in C, E log|a + eta G^(z)| = log|a| + E_1( |a|^2/(eta^2 v) )/2 >= max( log|a|, log eta' ) (average over the phase of G^, then over its modulus). By Jensen, conditionally on F, E_G exp( int s log|F^ + eta G^| ) >= exp( int s max(log|F^|, log eta') ), and F + eta G = (1+eta^2)^{1/2}F in law. For (1.2) use |a| + eta'^2 <= max(|a|,eta')(1+eta'). QED

**(I5) Smoothing.** If chi >= 0, int chi = 1, then Lam(s*chi) <= Lam(s). *Proof.* int(s*chi)U = int chi(v)( int s(.-v)U )dv; Jensen and stationarity. QED

### 1.3. Crude bounds. Put Phi(x) = x log(2+x), x >= 0.
**Lemma 1.** (a) There is an absolute C with log E exp( int s U^+ ) <= C int Phi(Cs) dA for all measurable s >= 0.
(b) For t_0 < 2/pi there is C(t_0) with log E exp( int s U^- ) <= C(t_0) int s dA for all measurable s with 0 <= s <= t_0.
*Proof of (a).* log|F| is subharmonic and the mean of |w|^2/2 over D(z,1) is |z|^2/2 + 1/4; so U^+(z) <= pi^{-1}int_{D(z,1)}U^+ + 1/4, and int sU^+ <= int s_1U^+ + (1/4)int s, s_1(z) = pi^{-1}int_{D(z,1)}s. Let q = [0,3)^2. By Jensen E exp(int s_1U^+) <= sup_{w in q}E exp( sum_{l in 3Z^2} 9 s_1(w+l)U^+(w+l) ). The covariance matrix of (F^(w+l))_l is <= 2I (Schur test), and exp(sum alpha_l log^+(e^{gamma/2}|x_l|)) is psh; by (M+) the right side is <= prod_l E max(1,(c|Y|)^{alpha_l}) <= exp( C sum_l Phi(alpha_l) ), alpha_l = 9s_1(w+l) (for alpha <= 1 the factor is <= 1+C alpha, for alpha >= 1 it is <= 1+c^alpha Gamma(1+alpha/2)). Phi is convex and the discs D(w+l,1) are disjoint, so by Jensen sum_l Phi(9s_1(w+l)) <= pi^{-1}int Phi(9s).
*Proof of (b).* Choose a with pi < a < 2/t_0 and L = a^{1/2}. By Seip-Wallsten finite sets in a translate of LZ^2 have Gram matrix (e^{...}) >= c_L I. Choose D = D(a) >= L so large that for every set whose points in different "clusters" are at distance >= D and which is L-separated the part of the Gram matrix between different clusters has norm <= c_L/2 (Schur test, entries e^{-|p-p'|^2/2}). Let R = NL, N so large that a' := a((R+D)/R)^2 satisfies a't_0 < 2. For v in [0,R+D)^2 and k in Z^2 let B_{k,v} = v+(R+D)k+[0,R)^2. Every point is in the union over k of B_{k,v} for a fraction (R/(R+D))^2 of the v's, so by Jensen it is enough to bound, uniformly in v, E exp( ((R+D)/R)^2 sum_k int_{B_{k,v}}sU^- ). In each block int_{B_{k,v}}sU^- = int_{[0,L)^2} sum_{l in L{0..N-1}^2}(sU^-)(v+(R+D)k+w_k+l)dA(w_k), with an own variable w_k for each k. By Jensen (product of means) the expectation is at most the mean over (w_k)_k of E prod_p exp( alpha_p U^-(p) ), p = v+(R+D)k+w_k+l, alpha_p = a's(p) < 2. The Gram matrix of these points is >= c_L/2. By (M-) the expectation is <= prod_p(1+C alpha_p) (since E[(c'|Y|)^{-alpha}-1; c'|Y|<1] <= C alpha for alpha <= a't_0 < 2). In one block the product has N^2 bounded factors, so it is <= 1+C_N sum_l alpha_p, whose mean over w_k is <= 1+C' int_{B_{k,v}}s. The product over k is <= exp(C' int s). QED
*Remarks.* 1. (b) uses only the lower bound of the Gram matrices; it holds with another constant for a Gaussian field on a set E if its covariance matrices at points of E differ from those of F by matrices of norm <= c_L/4.
2. By Cauchy-Schwarz: if |s| <= t_0/2 then log E exp(int|s||U|) <= C(t_0) int|s|. Consequently P( r^{-2}int_{rE}|U| > M ) <= e^{-r^2(M/10 - C|E|)}.

**Lemma 2 (small exponents).** For 0 < |s| <= 1/10 and every square Q of side >= 1, (1/|Q|)Lam(s1_Q) <= C s^2 log(1/|s|)(1 + C_s/side(Q)).
*Proof.* Lattice LZ^2, L^2 = a = 4log(1/|s|); the Gram matrix differs from I by at most C e^{-a/2} <= C s^2 in norm. By Jensen, (M+) if s > 0 and (M-) if s < 0, Lam(s1_Q) <= n [ C|s|a s^2 + log Gamma(1+sa/2) + gamma sa/2 ] with n <= (|Q|/a)(1+C_s/side(Q)) points, and log Gamma(1+x)+gamma x <= Cx^2 for |x| <= 1/2. QED

## 2. Theorem 1, and the limit of exponential moments for general coefficients

### 2.1. Proof of Theorem 1
*Existence, (c).* Fix s != 0 and f(L) = Lam(s1_{Q_L}) = log Z_L(s) in [0,oo]. By (I1) (s < 0) or (I2) (s > 0), stationarity, and Lam >= 0 for the rest of the square, f(L) >= floor(L/l)^2 f(l) for L >= l. Hence L^{-2}f(L) -> sup_{l>0} l^{-2}f(l) =: p(s) in [0,oo], for **every** s != 0; this contains (c) (and shows that the supremum formula holds for s > 0 as well, and that the limit at s = -2/pi exists in [0,oo]). More generally
 (2.1) Lam(s1_Q) <= |Q| p(s) for every square Q and every s.
*Finiteness* for s > -2/pi: Lemma 1. *Convexity, p(0) = 0, p >= 0*: Hoelder, and Lam >= 0. So p is continuous on (-2/pi,oo). By Lemma 2, p(s) = O(s^2 log(1/|s|)) as s -> 0, so **p'(0) = 0**. By Lemma 1, p(s) <= C Phi(Cs) for s > 0 and p(-s) <= C(t_0)s for 0 <= s <= t_0 < 2/pi.
*Divergence for s < -2/pi.* Let R > 0, 0 < delta < 1, N = ceil((1+delta)R^2), 0 < tau < 1, and let Q be the law of tau^{1/2}F_N + (F - F_N), F_N = sum_{k<N}zeta_kz^k/sqrt(k!). The relative entropy is H(Q|P) = N(tau-1-log tau). For |z| <= R, Var_Q F^(z) = tau + (1-tau)P(Poisson(|z|^2) >= N) <= tau + e^{-c(delta)R^2}. By the Gibbs inequality log E e^{X} >= E_Q X - H(Q|P),
 log E exp( s int_{D(0,R)}U ) >= (s/2) pi R^2 log( tau + e^{-c(delta)R^2} ) - N( tau - 1 - log tau ).
A square of side 2R contains D(0,R), and by (I1) the rest contributes a term >= 0. Divide by 4R^2, let R -> oo, then delta -> 0:
 lim L^{-2}log Z_L(s) >= (pi/4)[ (1/2)(s + 2/pi) log tau + (1-tau)/pi ] for every tau in (0,1),
which tends to +oo as tau -> 0 if s < -2/pi. QED

### 2.2. The class (S) and Theorem M
We say that s satisfies (S) if s is measurable with bounded support, ess inf s > -2/pi and int Phi(s_+) < oo. Then Lam_r(s) < oo, P(s) := int p(s(x))dA(x) < oo by the bounds for p.

**Theorem M.** If s satisfies (S), then lim_{r->oo} r^{-2} log E exp( int s(z/r)U(z)dA(z) ) = int p(s(x)) dA(x).

**Step 1: lower bound for s of one sign, continuous.** Let s >= 0 be continuous with compact support. For a grid of squares q of side h, s >= sum_q (inf_q s)1_q, so by (I2) and Lam >= 0, Lam_r(s) >= sum_q Lam_r((inf_q s)1_q) -> sum_q |q| p(inf_q s) as r -> oo. Let h -> 0. For s <= 0 the same with (I1) and |s|.
For later use: for eta_0 > 0 the regularized functional s -> log E exp( -int |s| ( (1/2)log(|F^|^2+eta_0^2)+gamma/2 ) ) is superadditive too (proof of (I1)); let p_{eta_0}(-c) be the corresponding supremum over squares of the normalized logarithms (it may be negative, but >= -c(log(1+eta_0^2)/2+C)); by monotone convergence and interchange of suprema p_{eta_0}(-c) increases to p(-c) as eta_0 -> 0, for 0 < c < 2/pi, and as above
 (2.2) liminf r^{-2} log E exp( -int sigma(z/r)( (1/2)log(|F^|^2+eta_0^2)+gamma/2 )dA ) >= int p_{eta_0}(-sigma)dA - o_h(1), sigma >= 0 continuous.

**Step 2: lower bound for continuous s of both signs.** *(i) Reduction.* For small e > 0 let s_e = (s-e)_+ - (s+e)_-. For q > 1, 1/q+1/q' = 1, Hoelder gives Lam_r(s_e/q) <= (1/q)Lam_r(s) + (1/q')Lam_r( (q'/q)(s_e - s) ), and |s_e - s| <= e. With q = 1+e^{1/2} the last term is O(e^{1/2}) by Remark 2 after Lemma 1. So it is enough to treat s_e/q, that is, s = a - b with a, b >= 0 continuous whose supports have distance d > 0.
*(ii) Splitting.* Let V = {x: dist(x, r supp a) < rd/2}, F = F_V + F_{V^c} =: F_1 + F_2, independent. For complex numbers and independent uniform phases, log max(|x|,|y|) <= E log|e^{i th_1}x + e^{i th_2}y| <= log(|x|+|y|). The law of (F_1,F_2) is invariant under such phases, so by Jensen
 E exp( int a_rU - int b_rU ) >= E[ e^{int a_r(log|F_1^|+gamma/2)} e^{-int b_r( log(|F_1^|+|F_2^|)+gamma/2 )} ], a_r = a(./r).
By (1.1), Var F_1^ <= e^{-d^2r^2/4} on r supp b and Var F_2^ <= e^{-d^2r^2/4} on r supp a. Put eta = e^{-d^2r^2/32}. As |x|+|y| <= (|y|+eta)(1+|x|/eta), the right side is at least
 E[ e^{int a_r(log|F_1^|+gamma/2)} e^{-eta^{-1}int b_r|F_1^|} ] . E[ e^{-int b_r( log(|F_2^|+eta)+gamma/2 )} ].
*(iii) First factor.* The variable eta^{-1}int b_r|F_1^| exceeds 1 with probability <= 2exp(-e^{c r^2}), while Y = int a_r(log|F_1^|+gamma/2) has E e^{2Y} <= e^{Cr^2} by (M+) and Lemma 1 and E e^{Y} >= e^{-Cr^2}. So the factor is >= e^{-2}E e^{Y} for large r. Moreover |F^| <= (|F_1^|+eta)(1+|F_2^|/eta) and (1.2) give E exp(int a_rU) <= E exp( int a_r(log(|F_1^|+eta)+gamma/2) ) . E exp( eta^{-1}int a_r|F_2^| ) <= 2 e^{4 eta^{1/2}Cr^2}E e^{Y} for large r. Hence r^{-2}log(first factor) >= Lam_r(a) - o(1).
*(iv) Second factor.* (|y|+eta)^2 <= (1+eta^{1/2})( |y|^2 + eta^{3/2} ), so log(|y|+eta) <= eta^{1/2} + (1/2)log(|y|^2+eta_0^2) as soon as eta^{3/2} <= eta_0^2. By the Laplace representation, E exp(-int b_r (1/2)log(|F_2^|^2+eta_0^2)) >= the same with F instead of F_2 (smaller covariance). With (2.2) and then eta_0 -> 0 (monotone convergence) the liminf of r^{-2}log(second factor) is >= int p(-b).
So liminf Lam_r(a-b) >= int p(a) + int p(-b) = P(a-b).

**Step 3: lower bound in general.** Let chi_e be a smooth mollifier. s*chi_e is continuous, compactly supported and > -2/pi + const. By (I5) (applied to s(./r)) Lam_r(s) >= Lam_r(s*chi_e), so liminf Lam_r(s) >= int p(s*chi_e). For a sequence e -> 0, s*chi_e -> s a.e.; p >= 0 is continuous; Fatou.

**Step 4: upper bound, reduction to one sign.** By (I3), Lam_r(s) <= Lam_r(s_+) + Lam_r(-s_-) (for unbounded s_+ truncate and use monotone convergence).

**Step 5: upper bound for s <= 0.** *One level.* Let E be a bounded measurable set in a square Q and 0 < c < 2/pi. By (I1), Lam_r(-c1_E) <= Lam_r(-c1_Q) - Lam_r(-c1_{Q\E}), and by Step 3 limsup Lam_r(-c1_E) <= |Q|p(-c) - |Q\E|p(-c) = |E|p(-c).
*Several levels.* Let sigma = sum_{j=1}^m c_j1_{E_j}, 0 < c_1 < ... < c_m < 2/pi, E_j disjoint, bounded, measurable. Use (I1) with a = sum_{j<m}c_j1_{E_j}, b = c_m1_{E_m}, w = sum_{j<m}(c_m-c_j)1_{E_j}: with E' = E_1 u...u E_{m-1},
 Lam_r(-sigma) <= Lam_r(-a) + Lam_r( -c_m1_{E' u E_m} ) - Lam_r( -c_m1_{E'} ).
The limsup of the difference is <= |E_m|p(-c_m) by the one-level case and Step 3. By induction limsup Lam_r(-sigma) <= sum_j |E_j|p(-c_j).
*General.* For measurable sigma with 0 <= sigma <= t_0 < 2/pi and bounded support take simple sigma_k >= sigma with the same support, sigma_k - sigma <= 1/k; Lam_r(-sigma) <= Lam_r(-sigma_k), and int p(-sigma_k) -> int p(-sigma).

**Step 6: upper bound for s >= 0.** *Step functions.* Let rho = sum_j c_j1_{A_j}, A_j disjoint squares, c_j >= 0. Fix a large R, D = R^{1/2}, eta = e^{-R/64}, and blocks B_{k,v} = v + (R+D)k + [0,R)^2 as in the proof of Lemma 1(b); (1-delta) = (R/(R+D))^2. By Jensen, E exp(int rho_rU) <= sup_v E exp( (1-delta)^{-1}sum_k int_{B_{k,v}}rho_rU ). For fixed v let K be the set of k for which B_{k,v} lies in some rA_{j(k)}; the other blocks meeting supp rho_r have total area O(rR). By Hoelder with exponents q, q' the latter contribute at most (1/q')C(q,rho)rR to the logarithm. For k in K let B'_k be the (D/2)-neighbourhood of B_k; these are disjoint; on B_k write F = F_k + G_k, F_k = F_{B'_k}. By (1.1), Var F_k^ >= 1/2 on B_k. Since |F^| <= (|F_k^|+eta)(1+|G_k^|/eta), Hoelder and independence give, with c_k' = q^2c_{j(k)}/(1-delta),
 log E exp( (q/(1-delta))sum_{k in K}c_{j(k)}int_{B_k}U ) <= (1/q)sum_{k in K} log E exp( c_k' int_{B_k}(log(|F_k^|+eta)+gamma/2) ) + (1/q')log E exp( (C/eta)int_{u B_k}|G^| ),
where C = C(q,rho), G^ = G_k^ on B_k. By (M+) and (1.2) for F, and (2.1), each term of the first sum is <= C eta^{1/2}R^2 + R^2p(c_k'). For z in B_k, z' in B_l, |E G^(z)conj G^(z')| <= pi^{-1}int_{|u-z|>D/2,|u-z'|>D/2} e^{-|z-u|^2/2-|z'-u|^2/2}dA(u) <= C e^{-D^2/16}e^{-|z-z'|^2/8}. By Jensen over a lattice of spacing 3 and (M+) for the psh function exp(lambda sum|x_l|), log E exp((C/eta)int|G^|) <= C r^2 e^{-D^2/32}/eta = C r^2e^{-R/64} for large R. Letting r -> oo, then R -> oo (delta, eta -> 0), then q -> 1, we get limsup Lam_r(rho) <= sum_j|A_j|p(c_j) = int p(rho).
*General.* Let s >= 0, int Phi(s) < oo, bounded support. For q > 1 and e > 0 there is a step function rho >= 0 with int Phi(C q'|s-rho|) < e (step functions are dense in L log L). As Lam_r is non-decreasing on non-negative functions ((I2)), Lam_r(s) <= (1/q)Lam_r(q rho) + (1/q')Lam_r( q'(s-rho)_+ ) and by Lemma 1(a) the last term is <= Ce. Let r -> oo, then rho -> s in L log L (int p(q rho) -> int p(qs) since p(x) <= CPhi(Cx), dominated convergence along a subsequence), then q -> 1.
Steps 3-6 prove Theorem M. QED

*Consequence.* For bounded measurable E with |E| > 0 and s > -2/pi: p(s) = lim (r^2|E|)^{-1}log E exp(s int_{rE}U); in particular p may be computed with discs.

## 3. The Gaussian part of the pressure and the critical point: Theorems 7 and 4

phi(tau) = tau log tau - tau + 1, p_G(s) = pi^{-1}phi(1+pi s/2). For R > 0, 0 < delta < 1/2 let N = ceil((1-delta)^{-2}R^2), F_N = sum_{k<N}zeta_kz^k/sqrt(k!), D_R = D(0,R).

**Lemma 3.** For every s > -2/pi and delta in (0,1/2): (pi R^2)^{-1} log E exp( s int_{D_R}(log|F_N^|+gamma/2)dA ) -> p(s) as R -> oo.
*Proof.* Let X = int_{D_R}U, X_N = int_{D_R}(log|F_N^|+gamma/2), T = F - F_N. Constants c, C may depend on delta, s.
(1) For |z| <= R+6 and large R, E|T^(z)|^2 = P(Poisson(|z|^2) >= N) <= e^{-cR^2}. As |T^(z)| <= C int_{D(z,1)}|T^|dA, the supremum of |T^| over D_{R+5} is at most C int_{D_{R+6}}|T^|, and by Jensen P( sup_{D_{R+5}}|T^| > e^{-cR^2/4} ) <= 2exp(-e^{cR^2/8}). Put eta = e^{-cR^2/8}.
(2) Let B = R^{3/2}. In the same way P( sup_{D_{R+5}}|F^| > e^B ) <= 2exp(-e^B). If sup_{D(0,1/2)}|F^| < e^{-B}, Cauchy's inequalities give |zeta_k| <= 2^k sqrt(k!) e^{1-B} <= e^{-B/2} for k <= cB/log B, which has probability <= exp(-cB^2/log B). By stationarity and a covering by CR^2 discs: with probability >= 1 - e^{-R^{5/2}} (R large) sup_{D(z,1)}|F^| >= e^{-B} for all z in D_R.
(3) *Deterministic estimate.* Let f be entire, |f^| <= 2e^B on D(z_0,4), sup_{D(z_0,1)}|f^| >= e^{-B}/2, B >= 1. Then |{z in D(z_0,1): |f^(z)| < e^{-l}}| <= C e^{-l/(CB)} for l >= 0. *Proof:* we may take z_0 = 0 (translate as in 1.1). Let |f(z_1)| >= e^{-B}/2, |z_1| <= 1. By Jensen's formula in D(z_1,3) the number n of zeros a_j in D(z_1,5/2), which contains D(0,3/2), is <= CB. Let P = prod(z-a_j) over the zeros in |z| <= 3/2, h = f/P. On |z| = 4, |P| >= 1, so |h| <= e^{CB} on D(0,4); |h(z_1)| >= e^{-CB}; h has no zeros in |z| < 3/2, so by Harnack's inequality for log(e^{CB}/|h|), |h| >= e^{-CB} on D(0,1). Let m be an integer with max(n,B) <= m <= CB. By the arithmetic-geometric mean inequality |P|^{-1/m} <= 1 + m^{-1}sum_j|z-a_j|^{-1}, so int_{D(0,1)}|P|^{-1/m} <= C, and |{|P| < e^{-l+CB}}| <= C e^{(-l+CB)/m} <= C'e^{-l/m}.
(4) Let A_R be the event that the bounds in (1), (2) hold; P(A_R^c) <= e^{-R^{5/2}/2}. On A_R both f = F and f = F_N satisfy the hypotheses of (3) for all z_0 in D_R. Let S = {z in D_R: min(|F^|,|F_N^|) < eta}. Off S, |log|F^|-log|F_N^|| <= e^{-cR^2/4}/eta = eta. On S both moduli are <= 2 eta, and by (3), int_S( |log|F^|| + |log|F_N^|| ) <= CR^2 . (log(1/eta)+CB)e^{-log(1/(2eta))/(CB)} -> 0, as log(1/eta)/B is of order R^{1/2}. So |X - X_N| <= 1 on A_R if R is large.
(5) E e^{sX} and E e^{sX_N} are >= e^{-C} (Jensen; Var F_N^ >= 1-e^{-cR^2} on D_R). For q > 1 with qs > -2/pi both E e^{qsX}, E e^{qsX_N} are <= e^{CR^2}: Lemma 1 and, for F_N, (M+) if s > 0 and Remark 1 after Lemma 1 if s < 0 (the covariance matrices of F_N on sets of CR^2 points differ from those of F by CR^2e^{-cR^2} in norm). By Hoelder the parts of E e^{sX}, E e^{sX_N} over A_R^c tend to 0. Hence the two expectations have a ratio bounded above and below. Finally (pi R^2)^{-1}log E e^{sX} -> p(s) by Theorem M. QED

**Theorem 7.** p - p_G is convex on (-2/pi,oo) and vanishes at 0 together with its derivative. So p is strictly convex, p >= p_G, and p'_+-(s) <= (1/2)log(1+pi s/2) for -2/pi < s < 0, p'_+-(s) >= (1/2)log(1+pi s/2) for s > 0.
*Proof.* Write zeta = (zeta_0,...,zeta_{N-1}) = |zeta| omega; |zeta|^2 has the Gamma(N) law and is independent of omega. As F_N is linear in zeta, with x = s pi R^2/2 (> -N):
 E exp( s int_{D_R}log|F_N^| ) = [Gamma(N+x)/Gamma(N)] . E exp( s int_{D_R}log|F_{N,omega}^| ),
where F_{N,omega} has the coefficients omega. The logarithm of the last factor is a convex function of s (Hoelder). By Stirling's formula, for fixed s, log Gamma(N+x) - log Gamma(N) = N phi(1+x/N) + x log N + o(N), x/N -> (pi s/2)(1-delta)^2. Divide by pi R^2 and use Lemma 3: p(s) = p_delta(s) + (limit of functions convex in s), where p_delta(s) = pi^{-1}(1-delta)^{-2}phi( 1+(pi s/2)(1-delta)^2 ) (the terms x log N and s gamma/2 are linear in s and are put into the second summand). So p - p_delta is convex for every delta; let delta -> 0. Since p(0) = p'(0) = 0 (Section 2.1) and p_G(0) = p_G'(0) = 0, the convex function p - p_G has value and derivative 0 at 0; therefore it is >= 0, its one-sided derivatives are <= 0 for s < 0 and >= 0 for s > 0; p_G'(s) = (1/2)log(1+pi s/2) and p_G''> 0. QED

*Consequence (steepness).* p'_+-(s) -> -oo as s -> -2/pi and p'_+-(s) -> +oo as s -> oo.

**Theorem 4.** (a) For -2/pi < s < 0, p(s) <= p_G(s) + (|s|/2)( log(2 pi) - 1 - gamma ). Hence p(-2/pi) := lim_{s->-2/pi}p(s) is finite, 1/pi <= p(-2/pi) <= (log(2pi)-gamma)/pi = 0.4012..., and p(-2/pi) = sup_{L>0}L^{-2}log Z_L(-2/pi).
(b) For -2/pi < s < 0, p'_-(s) <= p'_+(s) <= (1/2)log(1+pi s/2) + gamma/2.
*Proof.* (b) follows from Theorem 7 (without gamma/2). (a) Let N >= 3, n = N-1, R = N^{1/2}, A = pi N = |D_R|, s in (-2/pi,0), beta = |s|A/2 < N. F_N has a smaller covariance than F, so by the Laplace representation
 (3.1) E exp( s int_{D_R}U ) <= E exp( s int_{D_R}(log|F_N^|+gamma/2) ).
Let I(zeta) = A^{-1}int_{D_R}log|F_N^|dA; I(zeta) = log|zeta| + I(omega). So E e^{-2 beta I} = [Gamma(N-beta)/Gamma(N)]E e^{-2 beta I(omega)} <= [Gamma(N-beta)/Gamma(N)]S_N^{beta/N}, **S_N := E e^{-2N I(omega)}**.
*Computation of S_N.* Let F_N = a q, q monic with zeros z_1,...,z_n, a = zeta_n/sqrt(n!), and ||q||^2 = sum_k k!|q_k|^2, so |zeta|^2 = |a|^2||q||^2. The map from (a, zeros) to (zeta_k) has Jacobian prod_k k! |a|^{2n}|Delta|^2, Delta = prod_{i<j}(z_i-z_j), and is n!-to-one. Integrating over a, for every bounded or non-negative f depending on omega only,
 E f = pi^{-n}(prod_{k=0}^n k!) int_{C^n}|Delta|^2||q||^{-2N}f dA(z_1)...dA(z_n).
Now I(omega) = A^{-1}int_{D_R}log|q^| - log||q||, so e^{-2N I(omega)} = ||q||^{2N}exp( -(2/pi)int_{D_R}log|q^|dA ): *the norm cancels.* Moreover (2/pi)int_{D_R}log|z-w|dA(z) = V(w), V(w) = |w|^2 - N + N log N for |w|^2 <= N and V(w) = N log|w|^2 for |w|^2 >= N, and (2/pi)int_{D_R}|z|^2/2 dA = N^2/2. Hence, with h_k = int_C|w|^{2k}e^{-V(w)}dA,
 S_N = pi^{-n}(prod_{k=0}^n k!)e^{N^2/2} int|Delta|^2 prod e^{-V(z_i)} = pi^{-n}(prod_{k=0}^n k!)e^{N^2/2} n! prod_{k=0}^{n-1}h_k,
 h_k = pi[ e^N N^{-N}int_0^N t^ke^{-t}dt + N^{k+1-N}/(N-1-k) ] <= pi e^NN^{-N}k!( 1 + C N^{1/2}e^{-(N-k)^2/(4N)}/(N-1-k) ), 0 <= k <= N-2,
because N^{k+1}e^{-N}/k! <= C N^{1/2}e^{-(N-k)^2/(4N)}. The sum over k of log(1+...) is O(N^{1/2}log N). With sum_{k=0}^{N-1}log k! = (N^2/2)log N - 3N^2/4 + (N/2)log(2pi) + O(log N),
 log S_N <= 2 sum_{k<N}log k! + N^2/2 + N(N-1) - N(N-1)log N + O(N^{1/2}log N) = N log N + N( log(2pi) - 1 ) + O(N^{1/2}log N).
*Conclusion.* Let N -> oo with s fixed, beta/N = pi|s|/2 = 1-tau, tau = 1+pi s/2. By (3.1), Stirling and Theorem M (discs),
 p(s) <= pi^{-1}[ phi(tau) - (1-tau)log N + (1-tau)( log N + log(2pi) - 1 ) ] + s gamma/2 = p_G(s) + (|s|/2)( log(2pi) - 1 - gamma ).
p is non-increasing on (-2/pi,0) (convex, minimum 0 at 0), so the limit at -2/pi exists; the bounds follow from this and p >= p_G. For every L the function s -> L^{-2}log Z_L(s) is convex, >= 0 and 0 at s = 0, so it is non-increasing for s < 0: p(s) = sup_L L^{-2}log Z_L(s) <= sup_L L^{-2}log Z_L(-2/pi) for -2/pi < s < 0. Conversely, by Fatou, Z_L(-2/pi) <= liminf_{s->-2/pi}Z_L(s) <= e^{L^2p(-2/pi)}. QED

*Remarks.* 1. The formula for S_N was checked by simulation for N = 2, 3, 4 (`check_partition.py`). In Section 7 it is shown that the upper bound for p(-2/pi) is an equality. At s = -2/pi the tilted zeros of F_N form a determinantal process; this is the reason for the explicit constant. 2. From now on p(-2/pi) denotes the limit; p is convex, continuous and bounded on [-2/pi,0], and p(s) = +oo for s < -2/pi.

## 4. Large deviations: Theorems 2, 6(a) and 3

Let h be a bounded Borel function with compact support, not a.e. 0, satisfying (A): g = Delta h in L^1, A_+ = ess sup(-g) < oo, int g_+log(2+g_+) < oo. Every h in C^2_0, h != 0, satisfies (A). Put theta* = 4/A_+.

**4.1. Formula for n-bar.** int g = <Delta h,1> = 0, g has bounded support and is not a.e. 0, so A_+ > 0. The function H = (2pi)^{-1}log|.| * g satisfies Delta(h-H) = 0 and H(x) -> 0 at infinity; so h = H a.e. A.s. no zero of F lies in the null set {h(./r) != H(./r)} (the mean number of zeros in a set is |E|/pi). In a large disc, log|F(z)| = sum log|z-a| + (harmonic), the harmonic part is annihilated by g(./r) dA, and int g(x)|x|^2dA = 4 int h. Hence a.s.
 (4.1) r^2 n-bar(r,h) = (1/2pi) int g(z/r)U(z)dA(z).
**4.2. Exponential moments.** For 0 <= theta < theta*, s = theta g/2pi satisfies (S), so by Theorem M
 (4.2) r^{-2}log E exp( theta r^2 n-bar(r,h) ) -> P_+(theta) = int p(theta g/2pi)dA < oo.
P_+ is convex, >= 0, P_+(0) = 0; p(s) = O(s^2log(1/|s|)) at 0 and p(s) <= CPhi(Cs) give P_+(theta) = o(theta) as theta -> 0. By Theorem 4(a), monotone convergence on {g<0} (p non-increasing on (-2/pi,0)) and dominated convergence on {g>0}, P_+(theta*) := lim_{theta->theta*}P_+(theta) = int p(theta*g/2pi)dA < oo.

**4.3. Properties of J_+(kappa) = sup_{0<=theta<theta*}(theta kappa - P_+(theta)).** 0 <= J_+(kappa) <= theta*kappa as P_+ >= 0. J_+ is a supremum of affine functions and is finite, so it is convex and continuous on (0,oo); J_+(0+) = 0. As P_+(theta) = o(theta), J_+(kappa) > 0 for kappa > 0; with convexity and J_+(0+) = 0 it is strictly increasing. For fixed theta < theta*, J_+(kappa)/kappa >= theta - P_+(theta)/kappa, so J_+(kappa)/kappa -> theta*.

**4.4. Upper bound.** By Chebyshev and (4.2), limsup r^{-2}log P(n-bar >= kappa) <= -(theta kappa - P_+(theta)) for all theta in [0,theta*), hence <= -J_+(kappa). (Note that r n-bar > kappa r means n-bar > kappa.)

**4.5. Lower bound.** We prove liminf r^{-2}log P(n-bar(r,h) > kappa) >= -J_+(kappa) for every kappa > 0. Together with 4.3, 4.4 this gives **Theorem 6(a)**, for > and for >= (continuity of J_+), and **Theorem 2** as a special case (the statement for the other sign is the statement for -h).

*Tilting.* Let s satisfy (S), Q_r the probability with density exp(int s(z/r)U)/E(...). Let f be a measurable function with bounded support such that s + tf satisfies (S) for |t| <= t_1, and Y = r^{-2}int f(z/r)U. By Theorem M, r^{-2}log E_{Q_r}e^{tr^2Y} -> P(s+tf) - P(s) =: psi(t). If psi is differentiable at 0, then Y -> psi'(0) in Q_r-probability (Chebyshev for small t of both signs).
If p is differentiable at s(x) for a.e. x with f(x) != 0, then psi'(0) = int f p'(s) (convexity and dominated convergence).

*Generic parameters.* P_+'(theta+) - P_+'(theta-) = (1/2pi)int|g|(p'_+ - p'_-)(theta g/2pi)dA. The convex function P_+ is differentiable outside a countable set; for such theta p is differentiable at theta g(x)/2pi for a.e. x in {g != 0}, and P_+'(theta) = (1/2pi)int g p'(theta g/2pi)dA. Call such theta in (0,theta*) generic, and write kappa(theta) = P_+'(theta); then J_+(kappa(theta)) = theta kappa(theta) - P_+(theta).

*Construction.* Let theta_a <= theta_b be generic, lambda in [0,1], mu >= 0, e > 0 small. By Lyapunov's convexity theorem there is a measurable B such that for the four functions f = g p'(theta_c g/2pi), p(theta_c g/2pi), c = a, b, int_B f = lambda int f. If mu > 0, let s_0 > -2/pi be a point of differentiability of p, close to -2/pi, m_0 = p'(s_0) (m_0 -> -oo as s_0 -> -2/pi by Theorem 7), and let B_0 be a subset of {g < -A_+ + e} with |B_0| = 2 pi mu/(A_+|m_0|); this is possible for s_0 close to -2/pi, since {g < -A_+ + e} has positive measure. Put
 s = s_0 on B_0, s = theta_a g/2pi on B\B_0, s = theta_b g/2pi on B^c\B_0,
 Y_0 = r^{-2}int_{rB_0}U, Y_a = (1/2pi r^2)int_{r(B\B_0)}g(z/r)U, Y_b = (1/2pi r^2)int_{r(B^c\B_0)}g(z/r)U.
Then int s(z/r)U = r^2(s_0Y_0 + theta_aY_a + theta_bY_b), and under Q_r in probability Y_0 -> |B_0|m_0 = -2pi mu/A_+, Y_a -> y_a, Y_b -> y_b, where y_a -> lambda kappa(theta_a), y_b -> (1-lambda)kappa(theta_b) as |B_0| -> 0. Moreover there is K_1, independent of e and s_0, with Q_r( r^{-2}int_{rB_0}U^+ > K_1 ) -> 0: let q > 1 be such that qs satisfies (S) and 1+pi q s_0/2 = (1+pi s_0/2)/2, 1/q+1/q' = 1; by Hoelder and Lemma 1(a) the logarithm of this probability is at most r^2( (1/q)P(qs) - P(s) + (C/q')|B_0|Phi(Cq') - K_1 + o(1) ). Here P(qs) is bounded independently of e, s_0 (Theorem 4(a)), and |B_0|log q' <= C|B_0|(1+|m_0|) <= C(mu), because |m_0| >= (1/2)log(1/(1+pi s_0/2)) by Theorem 7. When this does not happen, int_{rB_0}|U| <= r^2(|Y_0|+2K_1), and
 n-bar = Y_a + Y_b + (1/2pi r^2)int_{rB_0}g(z/r)U >= Y_a + Y_b + (A_+/2pi)|Y_0| - e(|Y_0|+2K_1).
So on an event of Q_r-probability tending to 1, n-bar >= y_a + y_b + mu - C(mu)e, and there int s(z/r)U <= r^2( s_0|B_0|m_0 + theta_ay_a + theta_by_b + e ). Hence, with P(event) = E_{Q_r}[ e^{-int s_rU}E e^{int s_rU}; event ], if y_a+y_b+mu-C(mu)e > kappa then
 liminf r^{-2}log P(n-bar > kappa) >= P(s) - s_0|B_0|m_0 - theta_ay_a - theta_by_b - e.
Let s_0 -> -2/pi, then e -> 0. Since p(s_0) >= 0 and |s_0m_0||B_0| <= (2/pi)(2pi mu/A_+) = theta*mu, we obtain:
 (4.3) if lambda kappa(theta_a) + (1-lambda)kappa(theta_b) + mu > kappa, then liminf r^{-2}log P(n-bar > kappa) >= -[ lambda J_+(kappa(theta_a)) + (1-lambda)J_+(kappa(theta_b)) + theta*mu ].
*Conclusion.* Let kappa_c = lim_{theta->theta*}P_+'(theta-) in (0,oo]. (i) If kappa < kappa_c, let kappa < kappa' < kappa_c and let theta_1 in (0,theta*) satisfy P_+'(theta_1-) <= kappa' <= P_+'(theta_1+). For generic theta_a < theta_1 < theta_b tending to theta_1, kappa(theta_a) and kappa(theta_b) tend to P_+'(theta_1-+), and J_+ is affine with slope theta_1 on [P_+'(theta_1-),P_+'(theta_1+)]. With mu = 0 and lambda such that the convex combination of the limits is kappa', the right side of (4.3) tends to -J_+(kappa') (and the left condition holds since kappa' > kappa). Let kappa' -> kappa. (ii) If kappa >= kappa_c, take lambda = 1, theta_a -> theta*, kappa(theta_a) -> kappa_c, mu = kappa - kappa(theta_a) + e_1. Since J_+(kappa(theta_a)) = theta_a kappa(theta_a) - P_+(theta_a) -> theta*kappa_c - P_+(theta*), the bound tends to -( theta*kappa - P_+(theta*) ), which is -J_+(kappa) by (4.4) below. QED

**4.6. Theorem 3** (h in C^2_0; the proof works under (A)). *(a)* Let kappa_c < oo. Then P_+(theta*) <= kappa_c theta* < oo. For kappa >= kappa_c the function theta -> theta kappa - P_+(theta) is non-decreasing on [0,theta*), so
 (4.4) J_+(kappa) = theta*kappa - P_+(theta*) for kappa >= kappa_c.
If kappa < kappa_c, the left derivative of the concave function theta kappa - P_+(theta) is negative near theta*, so the supremum is attained in some [0,theta*-e'] by continuity.
*(b)* p*(m) = sup_{s>-2/pi}(sm-p(s)) >= 0 (s = 0), and it is finite by steepness. *Lower bound for the functional.* For m in L^1(D), mu >= 0 with (1/2pi)int_D m g + mu = kappa and theta in [0,theta*): theta kappa = int (theta g/2pi)m + theta mu <= int_D p*(m) + int_D p(theta g/2pi) + theta*mu. So int_D p*(m) + theta*mu >= theta kappa - P_+(theta); take the supremum over theta.
*Attainment.* For theta in (0,theta*) let m_theta^-(x) = p'_-(theta g/2pi) if g > 0, p'_+(theta g/2pi) if g < 0, 0 if g = 0, and m_theta^+ with p'_+, p'_- exchanged. These are bounded (under (A): O(log(2+g_+)), so in L^1), (1/2pi)int g m_theta^-+ = P_+'(theta-+), and m_theta^-+(x) is in the subdifferential of p at theta g/2pi, so p*(m) = m theta g/2pi - p(theta g/2pi) for every m between them. If kappa <= kappa_c and there is theta_1 in (0,theta*) with P_+'(theta_1-) <= kappa <= P_+'(theta_1+), a convex combination m of m_{theta_1}^- and m_{theta_1}^+ satisfies (1/2pi)int gm = kappa and int p*(m) = theta_1kappa - P_+(theta_1) = J_+(kappa); mu = 0. Since P_+'(0+) = 0, the only other case is kappa = kappa_c < oo with P_+'(theta+) < kappa_c for all theta < theta*. Then g m_theta^- increases to a limit g m_*, as theta -> theta* (p' is monotone), (1/2pi)int g m_* = kappa_c < oo by monotone convergence (g m_theta^- >= 0), so g m_* is integrable; m_* is bounded where |g| <= A_+/2 or g > 0, and |m_*| <= 2|g m_*|/A_+ where g < -A_+/2: m_* in L^1(D), finite a.e. As p is continuous on [-2/pi,oo) (with the limit value), p*(m_*) = m_* theta*g/2pi - p(theta*g/2pi) a.e., and int p*(m_*) = theta*kappa_c - P_+(theta*) = J_+(kappa_c). If kappa > kappa_c, take the minimizer for kappa_c and mu = kappa - kappa_c: the functional equals J_+(kappa_c) + theta*(kappa-kappa_c) = J_+(kappa) by (4.4). QED

## 5. Corollary 5 (when the rate function has a linear part)

Let h in C^2_0 (or only (A)), theta* = 4/A_+; for theta = theta* the argument of p is theta*g/2pi = -(2/pi)(1-u) with u = 1 + g/A_+ >= 0.
**P_+(theta*) < oo** was shown in 4.2.
**(a)** Let N(tau) = |{-g >= A_+ - tau}| = |{u <= tau/A_+}| <= C_0tau for tau <= tau_0. Put q(u) = p(-(2/pi)(1-u)) for 0 <= u <= 1 and q(u) = 0 for u > 1; q is convex, non-increasing, bounded on [0,1], and so convex and non-increasing on [0,oo) (p has its minimum 0 at s = 0). For theta = (1-e)theta*, 0 < e < 1/2, and g < 0 the argument theta g/2pi equals -(2/pi)(1-u') with u' = u+e(1-u) <= u+e. For g > 0, p(theta*g/2pi) - p(theta g/2pi) <= C(h)e, because p is Lipschitz on compact subsets of (-2/pi,oo) (under (A): integrable with bound Ce(1+g)log(2+g)). Hence
 P_+(theta*) - P_+(theta) <= int_{g<0}( q(u) - q(u+e) )dA + Ce.
By convexity f(u) = q(u) - q(u+e) >= 0 is non-increasing in u. On {u > u_0}, u_0 = tau_0/A_+, f <= C e (q is Lipschitz on [u_0,oo)). On {u <= u_0} the distribution function of u is <= C_0A_+u, so int_{u<=u_0}f(u)dA <= C_0A_+int_0^{u_0}f(u)du <= C_0A_+( int_0^{e}q - int_{u_0}^{u_0+e}q ) <= C_0A_+q(0)e. So (P_+(theta*)-P_+(theta))/(theta*-theta) is bounded; by convexity it is >= P_+'(theta-), and kappa_c < oo. The formula for J_+ is Theorem 3(a).
If h in C^4 and all maximum points of -g are non-degenerate, they are isolated, hence finite in number (the maximum A_+ > 0 is attained on a compact set), and -g(x) <= A_+ - c|x-x_j|^2 near x_j; so N(tau) <= C_0tau for small tau.
**(b)** By monotone convergence kappa_c = lim_{theta->theta*}(1/2pi)int g m_theta^-dA with the notation of 4.6; the integrand is >= 0, increases with theta, and for g < 0 it equals |g||p'_+(theta g/2pi)| >= |g|( (1/2)log(1/(1+theta g/4)) - gamma/2 ) by Theorem 4(b) (even without gamma/2). Let theta -> theta*: 
 kappa_c >= (1/2pi)int_{g<0}|g|( (1/2)log( A_+/(A_+-|g|) ) - gamma/2 )dA.
On {-A_+/2 <= g < 0} the integrand is bounded; so kappa_c = oo if int_{g<-A_+/2}log(1/(A_++g))dA = oo, in particular if -g = A_+ on a set of positive measure.
Let kappa_c = oo. By Theorem 3(a) for every kappa the supremum is attained at some theta(kappa) < theta*. If J_+ were affine on [kappa_0,oo), its slope would be lim J_+(kappa)/kappa = theta*; but for kappa_1 > kappa_0 and all kappa, J_+(kappa) >= J_+(kappa_1) + theta(kappa_1)(kappa-kappa_1), which for kappa_0 < kappa < kappa_1 gives J_+(kappa_1) - J_+(kappa) <= theta(kappa_1)(kappa_1-kappa) < theta*(kappa_1-kappa), a contradiction. QED

## 6. Statements C: Theorem 6(b), Corollaries 8 and 9

(Theorem 7 is proved in Section 3, Theorem 6(a) in Section 4.)

**Theorem 6(b).** Let h be bounded, Borel, with compact support, not a.e. 0, and let (A) fail. Then r^{-2}log P(r n-bar(r,h) > kappa r) -> 0 for every kappa > 0.
*Proof.* Let chi_d (0 < d <= d_0 <= 1) be a smooth mollifier supported in D(0,d), h_d = h*chi_d in C_0^infty, h_d != 0. Put p = +oo on (-oo,-2/pi), and P_d(theta) = int p(theta Delta h_d/2pi)dA in [0,oo]. For theta < 4/A_+(h_d) this is the function P_+ of h_d.
*Step 1: for every theta > 0, sup_d P_d(theta) = oo.* Suppose P_d(theta) <= K < oo for all d in (0,d_0]. Then Delta h_d >= -4/theta everywhere (otherwise the argument of p is < -2/pi on a non-empty open set). As p(s) >= p_G(s) >= (s/4)log(2+s) for s >= s_1 (Theorem 7), and all supports lie in a fixed disc, int Phi((Delta h_d)_+)dA <= C(theta)(K+1). Hence the family Delta h_d is uniformly integrable, and by the Dunford-Pettis theorem a sequence Delta h_{d_k}, d_k -> 0, converges weakly in L^1 to some g. Since Delta h_d -> Delta h as distributions, Delta h = g in L^1; weak limits satisfy g >= -4/theta a.e. and int Phi(g_+) <= liminf int Phi((Delta h_{d_k})_+) < oo (x -> Phi(x_+) is convex and continuous). So (A) holds, a contradiction.
*Step 2: inf_d J_+^{(d)}(kappa) = 0 for every kappa > 0,* where J_+^{(d)} is the function J_+ of h_d. Let e > 0, theta_0 = e/kappa, and choose d with P_d(theta_0) >= e = theta_0 kappa. For theta <= theta_0, theta kappa - P_d(theta) <= e. For theta >= theta_0, by convexity and P_d(0) = 0, P_d(theta) >= (theta/theta_0)P_d(theta_0) >= theta kappa. So J_+^{(d)}(kappa) <= e.
*Step 3: transfer from h_d to h.* For v in C let X_v = n-bar(r,h(.-v)); X_v has the law of X_0 = n-bar(r,h), and n-bar(r,h_d) = int chi_d(v)X_v dv. Let supp h + D(0,1) be contained in D(0,rho) and N_r = |Z cap D(0,rho r)|; then |X_v| <= ||h||_oo(N_r + rho^2r^2) for |v| <= 1. By Jensen's formula N_r log 2 <= 2rho^2r^2 + log max_{|z|=2 rho r}|F^| - log|F(0)|, so there is C_1 with P(N_r > C_1r^2) <= e^{-r^2} for large r. On {n-bar(r,h_d) > 2kappa, N_r <= C_1r^2} we have X_v <= C_2r^2, so int chi_d(v)1{X_v > kappa}dv >= kappa/(C_2r^2). Taking expectations and using stationarity,
 P( n-bar(r,h) > kappa ) >= (kappa/(C_2r^2))( P( n-bar(r,h_d) > 2kappa ) - e^{-r^2} ).
By Theorem 2 for h_d, liminf r^{-2}log P(n-bar(r,h) > kappa) >= -J_+^{(d)}(2kappa) whenever J_+^{(d)}(2kappa) < 1. By Step 2 the infimum over d of the right side is 0. The upper bound 0 is trivial. QED

**Corollary 8.** Let (A) hold, theta* = 4/A_+.
*(a)* p is strictly convex and g != 0 on a set of positive measure, so P_+ is strictly convex on [0,theta*). Let kappa < kappa_c. By Theorem 3(a) the supremum defining J_+(kappa) is attained, by strict convexity at exactly one point theta(kappa) < theta*. The subgradients of the convex function J_+ at kappa are exactly the maximizers (J_+ is the conjugate of the closed convex function P_+ on [0,theta*], +oo elsewhere; theta* is not a maximizer for kappa < kappa_c). So J_+ is differentiable at kappa and J_+'(kappa) = theta(kappa) < theta*. If kappa_c < oo, J_+' = theta* on (kappa_c,oo) by (4.4). At kappa_c: theta(kappa) is non-decreasing; if its limit theta_1 as kappa -> kappa_c were < theta*, then kappa <= P_+'(theta(kappa)+) <= P_+'(theta_1+) for all kappa < kappa_c, so P_+'(theta_1+) >= kappa_c, contradicting P_+'(theta_1+) < P_+'(theta-) <= kappa_c for theta_1 < theta < theta*. So the left derivative at kappa_c is theta*, equal to the right one. A differentiable convex function is continuously differentiable.
*(b)* By Theorem 7, P_+(theta) >= int p_G(theta g/2pi)dA = pi^{-1}int phi(1+theta g/4)dA = pi^{-1}int(1+theta g/4)log(1+theta g/4)dA, as int g = 0. Insert this into the definition of J_+.
*(c)* By Theorem 7, p'(s) <= (1/2)log(1+pi s/2) for s < 0 and p'(s) >= (1/2)log(1+pi s/2) for s > 0 (one-sided derivatives), so g m_theta^- >= (g/2)log(1+theta g/4) >= 0 and P_+'(theta-) >= (1/4pi)int g log(1+theta g/4)dA. The integrand increases with theta; let theta -> theta* (monotone convergence): kappa_c >= (1/4pi)int g log(1+g/A_+)dA. QED

**Corollary 9.** *Proof.* If it is false, there are e > 0 and r_k -> oo, t_k -> oo (with t_k <= (1-e)r_k^3||h||_1/pi if M_+ = 0) violating the inequality. Pass to a subsequence with t_k/r_k -> alpha, t_k/r_k^3 -> beta in [0,oo]. Write L_k = -log P{r_k n-bar(r_k,h) > t_k}, R_k = R(r_k,t_k). We show L_k/R_k -> 1, a contradiction.
(1) alpha = 0. Then t_k <= r_k^2, L_k ~ t_k^2/(2sigma^2||Delta h||^2) by the first quoted result, and R_k = r_k^2J_+(t_k/r_k) ~ t_k^2/(2sigma^2||Delta h||^2).
(2) 0 < alpha < oo. Then t_k <= r_k^2 for large k. For kappa_1 < alpha < kappa_2, P{n-bar > kappa_2} <= P{n-bar > t_k/r_k} <= P{n-bar > kappa_1} for large k; by Theorem 2 and the continuity of J_+, L_k/r_k^2 -> J_+(alpha) > 0, and R_k/r_k^2 -> J_+(alpha).
(3) alpha = oo, beta = 0. L_k ~ 4r_kt_k/A_+ by the second quoted result. If t_k <= r_k^2, R_k = r_k^2J_+(t_k/r_k) ~ 4r_kt_k/A_+ because J_+(kappa)/kappa -> 4/A_+; if t_k > r_k^2, R_k = r_k^4J_h(t_k/r_k^3) ~ 4r_kt_k/A_+ because J_h(c) ~ 4c/A_+ as c -> 0.
(4) 0 < beta < oo (beta <= (1-e)||h||_1/pi if M_+ = 0). Then t_k > r_k^2 for large k, and by monotonicity in t and continuity and positivity of J_h, L_k/r_k^4 -> J_h(beta) and R_k/r_k^4 -> J_h(beta) > 0.
(5) beta = oo (only for M_+ > 0). With c_k = t_k/r_k^3 -> oo, L_k ~ (t_k^2/(2M_+^2r_k^2))log c_k, and R_k = r_k^4J_h(c_k) ~ r_k^4(c_k^2/(2M_+^2))log c_k, the same. QED

**Numerical checks (evidence only, `code_blind_A/`).** `check_inequalities.py`: (I1)-(I3) for 60 random configurations of 3 or 4 linear forms in C^3 (smallest slack 0.030, 0.49, 0.070) and the identity behind (I4). `check_pressure.py`: for N = 4, 8, 16 the quantity (pi N)^{-1}log E exp(s int_{|z|^2<N}(log|F_N^|+gamma/2)) minus its Gamma-function part is convex in s, up to a small linear boundary term that decreases with N. For s = -0.6, N = 16 it is 0.0797, slightly above the asymptotic bound (|s|/2)(log 2pi - 1 - gamma) = 0.0782; this is within the finite-size term O(N^{-1/2}log N) of Section 3 (with the exact S_16 in place of its limit the bound is about 0.09).

## 7. Statements D: Theorem 10 and Corollary 11

Notation: tau = 1 + pi s/2 in (0,1) for -2/pi < s < 0; F_N, D_R, n = N-1, q, Delta, ||q||, omega as in Section 3.

**Lemma 4.** For -2/pi < s < 0 and every disc D, log E exp(s int_D U) <= |D| p(s).
*Proof.* Put c = |s| and f(E) = Lam(-c1_E) for bounded measurable E. By (I1) with a = c1_{A n B}, b = c1_{A\B}, w = c1_{B\A}: f(A u B) + f(A n B) >= f(A) + f(B). Replacing repeatedly a pair of sets by its union and intersection (the multiplicity function sum_i 1_{A_i} does not change) one gets sum_i f(A_i) <= sum_{j>=1} f(L_j), L_j = {sum_i 1_{A_i} >= j}. Apply this to the translates D+v, v in hZ^2 n [0,M]^2. Their number is >= (M/h)^2, the multiplicity is <= (1+e(h))|D|/h^2 with e(h) -> 0, and every L_j is contained in a square of side M+C, so f(L_j) <= (M+C)^2p(s). Hence (M/h)^2f(D) <= (1+e(h))(|D|/h^2)(M+C)^2p(s). Let M -> oo, h -> 0. QED

**Lemma 5 (the critical ensemble).** Let mu_N be the probability measure on {(z_1,...,z_n): |z_i|^2 <= 4N} with density proportional to |Delta|^2 prod e^{-V(z_i)}, V as in the proof of Theorem 4 (V(w) = |w|^2-N+N log N for |w|^2 <= N, N log|w|^2 for |w|^2 >= N), and S'_N = pi^{-n}(prod_{k=0}^n k!)e^{N^2/2}int_{|z_i|^2<=4N}|Delta|^2 prod e^{-V(z_i)}. For N >= 2:
 (a) log S'_N >= N log N + N(log 2pi - 1) - C log N; (b) E_{mu_N} log||q||^2 <= N log N - N + C log N; (c) E_{mu_N} log|q^(z)| >= (N log N - N)/2 - C log N for all |z|^2 <= N.
*Proof.* Let h_k = int_{|w|^2<=4N}|w|^{2k}e^{-V}dA = pi[ e^NN^{-N}int_0^N x^ke^{-x}dx + int_N^{4N}x^{k-N}dx ]. Since x - N log x >= N - N log N, we have
 (7.1) e^NN^{-N}e^{-x} <= x^{-N} for x >= N, so h_k >= pi e^NN^{-N}int_0^{4N}x^ke^{-x}dx >= pi e^NN^{-N}k!(1-e^{-cN}), 0 <= k <= N-1.
(a) S'_N = pi^{-n}(prod_{k<=n}k!)e^{N^2/2}n! prod_{k<n}h_k; insert (7.1) and the asymptotics of sum_{k<N}log k! as in Section 3. (b) E prod|z-z_i|^2 = h_n sum_{k=0}^n|z|^{2k}/h_k for this ensemble, and ||q||^2 = pi^{-1}int|q^|^2dA, so E||q||^2 = h_n sum_{k<=n}k!/h_k. As h_n <= pi e^NN^{-N}n!( 1 + N^Ne^{-N}log 4/n! ) <= CN^{1/2}pi e^NN^{-N}n!, E||q||^2 <= CN^{3/2}(N-1)!; use Jensen. (c) The process is determinantal with a rotation-invariant weight; therefore the expectation of sum_i u(z_i) is sum_{k<n}E u(w_k), where w_k has density |w|^{2k}e^{-V(w)}/h_k. The mean of log|z-w| over the arguments of w is log max(|z|,|w|). So with y = |z|^2, x_k = |w_k|^2, E log|q^(z)| = (1/2)sum_{k<n}E log max(y,x_k) - y/2. By (7.1), up to an error e^{-cN} in probability, x_k is stochastically larger than min(G_k,N), G_k a Gamma(k+1) variable. Let T(y) = sum_{k<n}E log max(y,min(G_k,N)), 0 < y <= N. Then T(N) = n log N and T'(y) = y^{-1}sum_{k<n}P(G_k < y) = y^{-1}E min(Poisson(y),n) <= 1, so T(y) >= n log N - (N-y), and E log|q^(z)| >= (n log N - N)/2 - C. QED

**Proposition 3.** p(s) >= (log 2pi - gamma)/pi - C tau(1+log(1/tau)) for -2/pi < s < 0, with an absolute C. Together with Theorem 4(a): **p(-2/pi) = (log 2pi - gamma)/pi.**
*Proof.* We may assume that tau is small. Let N = ceil(tau^{-6}), R^2 = (1-tau)^2N, X = int_{D_R}U, X_N = int_{D_R}(log|F_N^|+gamma/2).
*Step 1: E e^{sX_N} <= 4 E e^{sX}.* We follow the proof of Lemma 3. On |z| <= R+6 we have |z|^2 <= (1-tau)N, so T = F-F_N has variance <= e^{-c tau^2N} <= e^{-cN^{2/3}}. Take B = N^{3/5}. The exceptional events have probability <= exp(-cB^2/log B) <= exp(-cN^{6/5}/log N), and outside them |X-X_N| <= 1, because log(1/eta)/B >= cN^{1/15}. Let q = (1-tau/2)/(1-tau), 1/q' = 1-1/q >= tau/2 >= N^{-1/6}/4. By superadditivity for the field F_N ((I1) holds for every Gaussian field) and E(log|F_N^|+gamma/2) <= 0, E e^{qsX_N} is at most the same expectation with D_{N^{1/2}} in place of D_R, and this is <= e^{CN} by the explicit bound in the proof of Theorem 4(a) (there with beta/N = 1-tau/2). By Hoelder the part of E e^{sX_N} over the exceptional events is <= e^{CN}exp(-cN^{6/5-1/6}/log N) <= 1 <= E e^{sX}.
*Step 2: lower bound for E e^{sX_N}.* Let 2 beta = |s| pi R^2 = 2(1-tau)R^2 and K = N - beta; then tau N <= K <= 3 tau N. As in Section 3 (radial part; integration over a)
 E exp( s int_{D_R}log|F_N^| ) = [Gamma(K)/Gamma(N)] pi^{-n}(prod_{k=0}^n k!) int_{C^n}|Delta|^2||q||^{-2K}exp( s int_{D_R}log|q^|dA )dA(z_1)...dA(z_n).
The measure rho = (2K)^{-1}[ (2/pi)1_{D(0,N^{1/2})} - |s|1_{D_R} ]dA is a probability measure on |z|^2 <= N: it is >= 0, and its mass is (2N-2beta)/2K = 1. So s int_{D_R}log|q^| = -(2/pi)int_{|z|^2<N}log|q^| + 2K int log|q^|d rho. Restrict the integral to |z_i|^2 <= 4N; as in Section 3, (2/pi)int_{|z|^2<N}log|q^| = sum V(z_i) - N^2/2. Hence by Jensen and Lemma 5
 E exp( s int_{D_R}log|F_N^| ) >= [Gamma(K)/Gamma(N)] S'_N exp( -K E_{mu_N}( log||q||^2 - 2 int log|q^|d rho ) ) >= [Gamma(K)/Gamma(N)] S'_N N^{-CK}.
With log Gamma(K) >= K log K - K - C log N and s(gamma/2)pi R^2 = -(1-tau)R^2 gamma >= -gamma N,
 log E e^{sX_N} >= -N log N + N + N log N + N(log 2pi - 1) - gamma N - CK log N = N(log 2pi - gamma) - C'K log N.
*Step 3.* By Lemma 4 and Step 1, pi R^2p(s) >= log E e^{sX} >= log E e^{sX_N} - log 4. Since R^2 <= N, K <= 3 tau N and log N <= C(1+log(1/tau)), the claim follows (if the right side of the claim is negative there is nothing to prove). Let tau -> 0 for the last statement. QED

**Theorem 10.** p'_+-(s) >= -C(1+log(1/(1+pi s/2))) for -2/pi < s < 0. **VALID.**
*Proof.* p is convex and finite at -2/pi, so p'_+(s) >= p'_-(s) >= ( p(s) - p(-2/pi) )/( s + 2/pi ) >= -C'(1+log(1/tau)) by Proposition 3, as s+2/pi = 2 tau/pi. QED

**Corollary 11.** Let (A) hold, u = 1+g/A_+ >= 0, theta* = 4/A_+. By monotone convergence (4.6) kappa_c = (1/2pi)int g m_{theta*}^- dA, where g m_{theta*}^- = lim g m_theta^- >= 0. On {g >= -A_+/2} this limit is integrable (it is bounded for g <= 0 and O(g log(2+g)) for g > 0). On {g < -A_+/2} we have |g| in [A_+/2,A_+], and by Theorems 7 and 10, applied at theta g/2pi, 1+theta g/4 >= u, and in the limit theta -> theta*,
 (1/2)log(1/u) <= |m_{theta*}^-| <= C(1+log(1/u)), log(1/u) = log( A_+/(A_+ + g) ).
So kappa_c < oo iff int_{g<-A_+/2}log(A_+/(A_+ + g))dA < oo. The statements on J_+ are Theorem 3(a) and Corollary 8(a) (if kappa_c = oo, J_+'(kappa) < theta* for all kappa). If |{-g >= A_+-x}| <= Cx^alpha for small x, the integral is <= C + C int_0^{x_0}x^{alpha-1}dx < oo. Let h in C^2_0 and let -g be real-analytic near the compact set K = {-g = A_+}, |K| = 0. Near each point of K the function A_+ + g is real-analytic, non-negative and not identically 0, and for such functions |{A_+ + g <= x} n W| <= C_Wx^alpha with some alpha > 0 on a neighbourhood W (local integrability of a negative power of a non-zero real-analytic function). Cover K by finitely many W; outside, A_+ + g is bounded below. QED

## 8. Statements D: Theorem 12 and Corollary 13

For s in (-2/pi,0) and a square Q let P_s^Q be the probability with density exp(s int_Q U)/E(...). By the Laplace representation (limits of finite products) P_s^Q is, for the values of F^ at finitely many points, a mixture of centred Gaussian laws with covariance matrices <= those of F. Hence F^(z) has under P_s^Q a density, which is a mixture of centred Gaussian densities and so is largest at 0; let rho_s^Q(z) in [1/pi,oo] be its value at 0.

**Lemma 6.** For every compact I in (-2/pi,0) there is C(I) with rho_s^Q(z) <= C(I) for all s in I, all squares Q, all z in C.
*Proof.* (I1) is valid also if finitely many point masses are added to a, b, w (it was proved for arbitrary exponents at finitely many points). If X is a mixture of centred Gaussians with variances V <= 1 then (1-alpha/2)E|X|^{-alpha} = Gamma(2-alpha/2)E V^{-alpha/2} -> E V^{-1} = pi rho(0) as alpha increases to 2. So (I1) with b = alpha delta_z gives: rho_s^Q(z) is non-decreasing in Q. (I1) with several point masses gives for distinct points l_1,...,l_m
 (8.1) sum_i log( (1-alpha/2)E_s^{Q'}|F^(l_i)|^{-alpha} ) <= log( (1-alpha/2)^mE_s^{Q'}prod_i|F^(l_i)|^{-alpha} ).
*Claim:* there are H and C depending on I only such that for l_1,...,l_m the points of HZ^2 in a square Q' of side M >= H, all alpha in (0,2) and s in I, the right side of (8.1) is <= CM^2.
*The claim implies the lemma.* Let Q be a square of side L and centre z. For the at least (M-2L)^2/H^2 - C M/H points l_i in Q' with Q-z+l_i in Q', monotonicity in Q and stationarity give E_s^{Q'}|F^(l_i)|^{-alpha} >= E_s^Q|F^(z)|^{-alpha}; for the other points (1-alpha/2)E_s^{Q'}|F^(l_i)|^{-alpha} >= Gamma(2-alpha/2) >= 1/2. Divide (8.1) by M^2 and let M -> oo: log((1-alpha/2)E_s^Q|F^(z)|^{-alpha}) <= CH^2. Let alpha -> 2. (For z not the centre of Q enlarge Q.)
*Proof of the claim.* As E exp(s int_{Q'}U) >= 1 we need an upper bound for A = (1-alpha/2)^mE[ e^{s int_{Q'}U}prod|F^(l_i)|^{-alpha} ]. Given the values x_i = F^(l_i), F = F_0 + g_x, where F_0 is independent of x and has the law of F conditioned to vanish at all l_i, and g_x is a non-random entire function. By the formula for E exp(-sum t_j|X_j+g_j|^2) (it is largest for g = 0) and the Laplace representation, E exp(-|s|int log|F_0^+g_x^|) <= E exp(-|s|int log|F_0^|). For H large the Gram matrix of the l_i is >= 1/2, so (M-) gives (1-alpha/2)^mE prod|F^(l_i)|^{-alpha} <= C^m. Hence A <= C^m E exp( -|s|int_{Q'}(log|F_0^|+gamma/2) ).
Let beta(u) = min(1,dist(u,HZ^2)). Since int_{Q'}log(1/beta) <= Cm, it remains to bound E exp( |s|int_{Q'}(log(|F_0^|/beta))^-dA ) by e^{CM^2}. This is done as in Lemma 1(b): choose a with pi < a < 2/|s| for all s in I, L = a^{1/2}, H so large that b := 1-pi/a-pi/H^2 > 0, blocks B_{k,v} of side R = NL separated by D, and in each block a shifted lattice piece Lambda_k in LZ^2+w_k+c_k. By (M-) (applied to the variables F_0^(l)/beta(l)) everything follows, if we show: *the Gram matrix of the vectors x_l = (I-Pi)kappa_l/beta(l), l in Lambda := u_kLambda_k, is >= c(I) > 0,* where kappa_l are the normalized reproducing kernels of the Fock space and Pi is the projection to span{kappa_{l_i}} (then the covariance matrix of (F_0^(l)/beta(l))_l is >= c). (Shifts w_k for which a lattice point hits HZ^2 form a null set.)
By duality it is enough to find for every v in l^2(Lambda) a function f in the Fock space with f = 0 on {l_i}, f^(l) = beta(l)v_l up to unimodular factors (l in Lambda) and ||f|| <= C||v||. Let sigma_k, sigma_H be the Weierstrass sigma functions of the lattices LZ^2+w_k+c_k (translated in the natural way) and HZ^2. For a square lattice of cell area a the function |sigma(u)|e^{-pi|u|^2/2a} is periodic and vanishes exactly on the lattice, to first order; so it is comparable with the distance to the lattice, and for HZ^2 with beta(u) (constants depending on H). For l in Lambda_k put
 f_l(u) = e^{|l|^2/2} beta(l) . sigma_k(u)/( sigma_k'(l)(u-l) ) . sigma_H(u)/sigma_H(l) . exp( b( u conj l - |l|^2 ) ), so that |f_l^(l)| = beta(l).
Then f_l vanishes on HZ^2 and on Lambda_k\{l}. With S_k(u) = |sigma_k(u)|e^{-pi|u|^2/2a}, S_H(u) = |sigma_H(u)|e^{-pi|u|^2/2H^2} and pi/a + pi/H^2 + b = 1 all factors e^{+-|u|^2/2}, e^{+-|l|^2/2} cancel except e^{-b|u-l|^2/2}:
 |f_l^(u)| = beta(l)( S_k(u)/(|S_k'||u-l|) )( S_H(u)/S_H(l) )e^{-b|u-l|^2/2} <= C beta(u) e^{-b|u-l|^2/2} for all u in C,
|S_k'| > 0 being the constant |sigma_k'(l)|e^{-pi|l|^2/2a}. Let Tv = sum_l v_lf_l. Then ||Tv|| <= C||v|| (almost orthogonality: |<f_l,f_{l'}>| <= Ce^{-c|l-l'|^2}), and the vector ((Tv)^(l)/beta(l))_l equals v + Ev in modulus-normalized coordinates, where E has entries only between different blocks, bounded by Ce^{-b|l-l'|^2/2}; so ||E|| <= 1/2 for D = D(I) large. f = T(I+E)^{-1}v is the required function. QED

**Lemma 7.** Var_{P_s^Q}( int_QU dA ) <= (pi C_0/(2|s|)) int_Q rho_s^Q(z)dA, C_0 the constant in Hoermander's theorem.
*Proof.* First replace F by F_N, N > |Q|, and U by U_e = (1/2)log(|F_N^|^2+e^2)+gamma/2, X = int_QU_e, a smooth function of zeta in C^N. The measure e^{-Phi_0}dA/Z, Phi_0 = |zeta|^2+|s|X, has a smooth plurisubharmonic exponent with d dbar Phi_0 >= I, because X is psh. By Hoermander's theorem there is v with dbar v = dbar X and int|v|^2e^{-Phi_0} <= C_0int|dbar X|^2e^{-Phi_0} (C_0 an absolute constant). X-v is entire and in L^2(e^{-Phi_0}). Let pX be the orthogonal projection of X to the entire functions in L^2(e^{-Phi_0}); then ||X-pX|| <= ||v||. Since X and Phi_0 are invariant under zeta -> e^{i theta}zeta, so is pX, and an entire function on C^N with this invariance is constant. Hence Var(X) <= ||X-pX||^2 <= C_0 E sum_k|d_kX|^2 (E = expectation, and ||.|| the L^2 norm, for the normalized measure).
Integration by parts gives E d_k dbar_k Phi_0 = E|d_kPhi_0|^2 and E zeta_kd_kPhi_0 = 1. With d_kPhi_0 = conj(zeta_k)+|s|d_kX, summing over k:
 N + |s|E sum_k d_k dbar_kX = E|zeta|^2 + 2|s|E Re sum zeta_kd_kX + |s|^2E sum|d_kX|^2, E|zeta|^2 + |s|E sum zeta_kd_kX = N.
As sum zeta_kd_kX = (1/2)int_Q|F_N^|^2/(|F_N^|^2+e^2) >= 0, we get |s|E sum|d_kX|^2 <= E sum_kd_k dbar_kX = (1/2)int_Q Var(F_N^(z)) E e^2/(|F_N^(z)|^2+e^2)^2 dA(z). Since int_C e^2/(|x|^2+e^2)^2dA(x) = pi and the density of F_N^(z) under the tilted law is maximal at 0, this is <= (pi/2)int_Q rho_{N,e}(z)dA. Let N -> oo (the functionals e^{-|s|X} are bounded for fixed e) and then e -> 0: the variances converge (Lemma 1), and rho_{N,e}(z) = E[e^{-|s|X}; F_N^(z) = 0]/E e^{-|s|X} (density at 0 in the numerator) converges to rho_s^Q(z), boundedly for fixed e and then monotonically in the numerator. QED

**Theorem 12.** p is continuously differentiable on (-2/pi,0) with a locally Lipschitz derivative. **VALID.**
*Proof.* f_L(s) = L^{-2}log Z_L(s) is smooth on (-2/pi,0), f_L''(s) = L^{-2}Var_{P_s^{Q_L}}(int_{Q_L}U) <= C'(I) for s in a compact interval I, by Lemmas 6 and 7. So f_L is convex and f_L - C's^2/2 is concave on I; the same holds for the limit p. A function with these two properties is C^1 with Lipschitz derivative in the interior of I. QED

**Corollary 13.** Let (A) hold and |{g = c}| = 0 for all c > 0. Then J_+ is strictly convex on (0,kappa_c). **VALID.**
*Proof.* For 0 < theta < theta*, P_+'(theta+)-P_+'(theta-) = (1/2pi)int|g|(p'_+-p'_-)(theta g/2pi)dA. On {g < 0} the integrand is 0 by Theorem 12. The convex function p has at most countably many points s_j > 0 of non-differentiability, and {g = 2pi s_j/theta} is a null set. So P_+ is differentiable on (0,theta*). If J_+ were not strictly convex on (0,kappa_c), it would be affine, with slope theta_1 say, on some [kappa_1,kappa_2] in (0,kappa_c), kappa_1 < kappa_2. By Corollary 8(a) theta_1 = theta(kappa) in (0,theta*) is the maximizer for every kappa in this interval, so P_+'(theta_1-) <= kappa_1 < kappa_2 <= P_+'(theta_1+), a contradiction. QED

## 9. Corrections, additions, sources

**Corrections to the statements: none is necessary.** Additions that come out of the proofs:
1. p(s) = sup_{L>0} L^{-2}log Z_L(s) holds for s > 0 too, and log E exp(s int_D U) <= |D|p(s) for discs D and s < 0 (2.1, Lemma 4).
2. p(-2/pi) = (log 2pi - gamma)/pi = 0.40128..., and p_G(s) <= p(s) <= p_G(s) + (|s|/2)(log 2pi - 1 - gamma) for -2/pi < s < 0 (Theorem 4, Proposition 3). So P_+(4/A_+) and the constant of the linear part involve a known boundary value.
3. The term gamma/2 in Theorem 4(b), and -gamma/2 in Corollary 5(b), can be dropped (Theorem 7).
4. Theorem M gives the limit of exponential moments for all measurable coefficients satisfying (S), of both signs.

**What was used from outside.** Seip-Wallsten for square lattices (Lemma 1(b)); the FKG inequality for MTP2 densities; Lyapunov's convexity theorem; the Dunford-Pettis theorem; Hoermander's theorem (Lemma 7 only); for Corollary 9 the four quoted results of the project. (I2) is a special case of a known inequality: F. Barthe, D. Cordero-Erausquin, *A Gaussian correlation inequality for plurisubharmonic functions*, arXiv:2207.03847; the short proof in 1.2 is included for completeness and was found before the search.

**Literature** (searched 22 December 2026, 04:15-04:17 PT, after all proofs had been written; no result came from a copy of this repository). The results A-D were not found. The survey of F. Nazarov and M. Sodin, *Random complex zeroes and random nodal lines*, arXiv:1003.4237, 1.4.4, states that no results on large deviations of smooth linear statistics are known when t is comparable to r. B. Tsirelson (arXiv:0801.1050; *Linear response and moderate deviations: hierarchical approach V*, arXiv:1909.03238) proves the Gaussian asymptotics for t log^2 r / r -> 0. Hole probabilities and the Jancovici-Lebowitz-Manificat law (Nazarov-Sodin-Volberg, arXiv:0707.3863) concern other speeds.

**Not proved here:** the four results quoted in sheet C for Corollary 9; nothing is claimed about differentiability of p on (0,oo).

**Code** (`code_blind_A/`, evidence only): `check_inequalities.py`, `check_partition.py` (S_N for N = 2, 3, 4 against simulation; the limits in Theorem 4 and Lemma 5), `check_pressure.py`, `outputs.txt`.

