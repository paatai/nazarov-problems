Curated by Paata Ivanisvili

# N133, constructor B: the local statement (LF') with exponent one, and beta* = 1

(Written Tuesday 29 December 2026, 7:51-8:03 PM PT. Self-contained except for: Nazarov's Turan lemma (TN), and, for the corollary on beta*, Theorem R of `part1_reduction_A.md`.)

STATUS: complete; every section is written out [proved]. Read a second time line by line by the author (8:00-8:03 PM PT). An independent check is needed.

*Idea.* Fix one typical point x and look at u(r) = log sup_{[x-r,x+r]}|p| from r ~ 1 down to r = 0, where u <= 0. Take steps of log-length X in the scale, where X is as large as the constant of the same inequality for n^{1-delta/2} frequencies. In a step with growth D only
frequency blocks with >= D/(C log n) members matter. On windows which are e^{-2Z} times shorter than r, Z ~ X, the blocks at resolution e^Z are Taylor polynomials of degree ~ D/Z only, so p has order ~ (number of blocks) D/Z < n^{1-delta/2} there, and the inequality for
smaller order shows: p is small except on windows in which the density of H is >= Z/(X * number of blocks). This is a set of small measure and simple structure, for which a Remez inequality with linear dependence on (order x measure) and loss log(1/window) ~ Z holds (Lemma 2).
The gain Z and the loss Z cancel. The cost of a step is X(1 + rho * number of frequencies whose block doubles in this range of scales), and the sum of the latter numbers over all steps is <= C n log n.

## 0. Statements

e(x) = e^{2 pi i x}; |.| = Lebesgue measure; E_n = set of the functions p(x) = sum_{j<=n} c_j e(lambda_j x), c_j complex, lambda_j real (E_n is contained in E_{n+1}); \bar E_n = closure of E_n under locally
uniform limits; for example e(Lambda_0 y)T(y) is in \bar E_k for every polynomial T of degree < k. L = log(en). For an interval I let (1/5)I be the concentric interval of length |I|/5.

**Definition.** For n >= 1 let A(n) be the least number >= 1 such that for all 1 <= m <= n, all g in \bar E_m, all bounded intervals I and all measurable H in I with |H| <= |I|/100:
   |g| <= 1 on I \ H   ==>   log sup_{(1/5)I} |g| <= A(n) ( m |H|/|I| + 1 ).
A is nondecreasing, and A(n) <= 6n by (TN).

> **Theorem LF1.** For every eps > 0 there is C_eps with A(n) <= C_eps n^eps for all n.

> **Corollary (beta* = 1).** For every eps > 0 there is C(eps) such that log C(E,Lambda) <= C(eps) (R/mu(E))^{1+eps} for all R >= 1, all Lambda in Z with R(Lambda) <= R and all measurable E in T with mu(E) > 0.

*Proof of the corollary.* Theorem LF1 says that F(n,rho) = C_eps n^eps (n rho + 1) is admissible in the sense of (LF') (Part I, Section I.0; W = (1/5)5W, and the mean of |p|^2 over W is at most sup_W |p|^2).
Corollary R1(a) gives log C(E,Lambda) <= C n log^4(2en) C_eps (32n)^eps, n = R/mu(E). #

> **Proposition 0 (recursion).** Let 0 < delta <= 1/10, 0 < eta <= delta/100. There is n_0(delta,eta) such that for n >= n_0:  A(n) <= n^{20 eta} max{ n^delta, A([n^{1 - delta/2}]) }.

*Proposition 0 implies Theorem LF1.* Let 0 < delta <= 1/10, let k be the least integer with (1-delta/2)^k <= delta/2, and eta = delta/(100 k). Put n_i = [n_{i-1}^{1-delta/2}], n_0 = n. If n is large (depending on delta), then n_i >= n_0(delta,eta)
for i < k, and k applications of Proposition 0 give A(n) <= n^{20 k eta} max{n^delta, A(n_k)} <= n^{delta/5} max{n^delta, 6 n^{delta/2}} <= 6 n^{2 delta}. #

## 1. Tools [proved]

C, C_1, C_2, ... are absolute constants >= 1. **(TN)** (Nazarov's Turan lemma, [N93, Theorem 1.5]): sup_I |p| <= (316|I|/|G|)^{m-1} sup_G |p| for p in E_m, a bounded interval I, measurable G in I, |G| > 0. It extends to \bar E_m.

**Lemma 1.** Let Q in \bar E_q, J an interval of length l.
(a) If H in J is measurable, |H| <= l/(64q) and |Q| <= 1 on J \ H, then |Q| <= 2 q^{1/2} on the middle half of J.
(b) |Q(y)|^2 <= (16 q/d) int_J |Q|^2 for y in J, d = dist(y, bd J) > 0.      (c) |Q(y)|^2 <= C_1 (q^3/l) int_J |Q|^2 for all y in J.

*Proof.* By approximation we may assume Q = sum_{j<=q} c_j e(lambda_j x). *Random relations.* Let P = 4q, let x_0,...,x_P be independent, uniform in an interval of length b, and v(x) = (e(lambda_j x))_j in C^q. The space Z of the a in C^{P+1}
with sum a_k v(x_k) = 0 has codimension <= q. Let Pi be the orthogonal projection onto Z, u_i the unit vectors; sum_i <Pi u_i,u_i> = dim Z >= P+1-q and each term is <= 1, so <Pi u_i,u_i> >= 1/2 for all but at most 2q indices ("good" ones).
For a good i take a = Pi u_i; a_i = |a|^2 >= 1/2, hence v(x_i) = sum_{k != i} b_k v(x_k) with sum|b_k|^2 = 1/a_i - 1 <= 1. By exchangeability the index 0 is good with probability >= 1 - 2q/(4q+1) > 1/2. If it is good, then for every y
   Q(y) = sum_{k=1}^{P} b_k Q(y - x_0 + x_k),   sum |b_k|^2 <= 1.                                                                                    (1.1)
(a) b = l/4, y in the middle half: y - x_0 + x_k is in J and, given x_0, uniform in an interval of length l/4, so it is in H with probability <= 4|H|/l <= 1/(16q). With probability >= 3/4 none of the P points is in H. So there is a choice
for which (1.1) holds and |Q(y)| <= P^{1/2}.  (b) b = d: |Q(y)|^2/2 <= E sum_k |Q(y-x_0+x_k)|^2 <= 4q (1/d) int_J |Q|^2; this gives even 8q/d.
(c) Let a in (0,1], b = 1/(1+a), I_1 = q^2+2, c_k = a b^k/(1-b^{I_1}) (1 <= k <= I_1); then sum c_k = 1. Let Q_1(z) = 1 - sum c_k z^k, so Q_1(0) = 1, Q_1(1) = 0. The function (1-z)/(1-bz) = 1 - sum_{k>=1} a b^k z^k has modulus <= 2/(1+b) <= 1 + a/2 for |z| <= 1,
and it differs from Q_1 by at most 2b^{I_1} there. With a = 2 (log I_1)/I_1 (<= 1) we have b^{I_1} <= e^{-aI_1/2} = 1/I_1, so |Q_1| <= 1 + (2 + log I_1)/I_1 on the unit disc. Fix tau > 0 and let Pol(z) = prod_{j<=q} Q_1(z e(-lambda_j tau)) = sum_{i=0}^{qI_1} h_i z^i.
Then h_0 = 1, Pol(e(lambda_j tau)) = 0 and |Pol| <= exp(q(2+log I_1)/I_1) <= C on the unit circle, so sum|h_i|^2 <= C. By translation and reflection let y = 0 and [0,l/2] in J. Then Q(0) = - sum_{i=1}^{qI_1} h_i Q(i tau), so |Q(0)|^2 <= C sum_{i>=1}^{qI_1} |Q(i tau)|^2.
Average over tau in [l/(4qI_1), l/(2qI_1)]: the mean of |Q(i tau)|^2 is (4qI_1/(l i)) int_{i l/(4qI_1)}^{i l/(2qI_1)} |Q|^2, and for given x the sum of 1/i over the i with x in this range is <= 2. So |Q(0)|^2 <= C (qI_1/l) int_J |Q|^2. #

**Lemma 2 (linear Remez inequality for a solid exceptional set).** Let P in \bar E_q, J an interval of length l, 0 < kap <= 1/4, 0 < beta <= kap l/16, let B in J be a finite union of closed intervals of a grid beta Z + s, |B| <= v l, v <= 1/2, |P| <= 1 on J \ B.
Then for all x in J with dist(x, bd J) >= kap l:     log|P(x)| <= (C_2/kap) ( q v log(eq) + 1 ) log( C_2 q l/(kap beta) ).

*Proof.* We may assume l = 1, J = [0,1], P in E_q (approximation). If v >= kap/32, (TN) with G = J \ B gives log|P| <= 7q <= (224/kap) q v. Let v < kap/32, and let x_* in B with dist(x_*, bd J) >= kap (outside of B there is nothing to prove).
(1) *A good interval.* B' = {x : dist(x,B) <= beta}, |B'| <= 3v. Let phi(t) = min{q^3, q/|t|}; int_{-1}^1 phi <= 6 q log(eq). Averaging over x_0 in [kap/4,kap/2] and x_1 in [1-kap/2,1-kap/4] we find x_0, x_1 with int_{B'} phi(x-x_i) dx <= (C/kap) q v log(eq). Let J' = [x_0,x_1].
(2) *A large subspace which does not see B'.* Let Ex be the span of the exponentials that occur in P, dim Ex <= q, with the norm of L^2(J'), and K(x,x) = sup{|g(x)|^2 : g in Ex, ||g|| <= 1}. By Lemma 1(b),(c), K(x,x) <= C(phi(x-x_0)+phi(x-x_1)). The form int_{B' cap J'} |g|^2 on Ex has the
trace int_{B' cap J'} K(x,x)dx <= (C/kap) q v log(eq). Let V_1 be the span of its eigenvectors with eigenvalue <= 1/2 and k = codim V_1. Then k <= q, k <= (C/kap) q v log(eq), and int_{J'}|g|^2 <= 2 int_{J' \ B'} |g|^2 for g in V_1.
(3) *A difference equation.* Let tau = beta/(2k+2). The k+1 functions P(.+i tau), 0 <= i <= k, lie in Ex; so there are b_i, sum|b_i| = 1, with G = sum_{i<=k} b_i P(.+i tau) in V_1. If x in J' \ B', then x + i tau in J \ B, so |G(x)| <= 1. Hence int_{J'}|G|^2 <= 2, and by Lemma 1(b)
|G| <= Q_0 := C(q/kap)^{1/2} at all points of J' at distance >= kap/4 from bd J'.
(4) *Extension from both sides.* Let [a',b'] be the component of B which contains x_*; b'-a' <= v < kap/32. The open intervals (a'-beta,a') and (b',b'+beta) are disjoint from B. As beta = (2k+2)tau, there is a progression y_i = y_0 + i tau, 0 <= i <= M, containing x_*, with y_0,...,y_k in (a'-beta,a'),
y_{M-k},...,y_M in (b',b'+beta), and M <= (v+2beta)/tau <= 6(k+1)/beta. All y_i have distance >= kap/4 from bd J'. Let u_i = P(y_i); |u_i| <= 1 for i <= k and for i >= M-k. Let b(z) = sum b_i z^i, k' = deg b <= k, and write b = c prod_{h<=k'} F_h, where F_h(z) = z - z_h if the zero z_h satisfies |z_h| <= 1, and
F_h(z) = 1 - z/z_h if |z_h| > 1. The sum of the moduli of the coefficients of prod F_h is <= 2^{k'}, so |c| >= 2^{-k'}. Let S be the shift, (Su)_i = u_{i+1}, w^{(0)} = u, w^{(h)} = F_h(S) w^{(h-1)} (defined for 0 <= i <= M-h), s_h = max|w^{(h)}|. Then w^{(k')}_i = G(y_i)/c, so s_{k'} <= 2^{k'} Q_0, and
|w^{(h)}_0| <= 2^h, |w^{(h)}_{M-h}| <= 2^h, because only u_0..u_h, resp. u_{M-h}..u_M, enter. If F_h(z) = z - z_h, then |w^{(h-1)}_{i+1}| <= |w^{(h-1)}_i| + s_h, and we start from i = 0; if F_h(z) = 1 - z/z_h, then |w^{(h-1)}_i| <= |w^{(h-1)}_{i+1}| + s_h, and we start from the right end. In both cases
s_{h-1} <= 2^{h-1} + M s_h. Hence |P(x_*)| <= s_0 <= (2M)^{k'}(1+Q_0), and log|P(x_*)| <= (k+1) log(Cq/(kap beta)). With the bound for k in (2) the lemma follows. #

*Remark.* Lemma 2 is linear in qv. It replaces Lemma DS of Part II (which has (qv)^2) and it is the reason why the final exponent is one.

## 2. Isolated groups of frequencies; Taylor polynomials [proved]

Fix an even theta >= 0, supported in [-1/2,1/2], int theta = 1, with |hat theta(zeta)| <= C e^{-3|Re zeta|^{1/2}} for complex zeta with |Im zeta| <= 1 (for example the convolution of the normalized indicator functions of [-a_k/2,a_k/2],
a_k = c k^{-3/2}, sum a_k = 1: |hat theta(zeta)| <= prod_k e^{pi a_k} min{1, 1/(pi a_k|zeta|)} <= C exp(-c|zeta|^{2/3})).
In this section C_0 >= 1 is an absolute constant, f in E_n, n >= n_1(C_0), and |f(y)| <= (C_0(1+|y|))^n for all real y. spec f = set of its frequencies.

**Lemma 3 (isolated group).** Let sigma >= n^4, S_1 a subset of spec f whose convex hull has length <= n sigma and distance >= sigma from spec f \ S_1. Let f_1 be the part of f with the frequencies in S_1. Then
(a) |f_1(y)| <= C_3 L sup_{[y-a,y+a]} |f| + e^{-n^2} for |y| <= 3 and 0 < a <= 1 with a sigma >= n^4;     (b) |f_1(y)| <= (4C_0(1+|y|))^n for all real y.

*Proof.* Let [a',b'] = conv S_1, let psi have the Fourier transform chi_{[a'-sigma/2,b'+sigma/2]} * (sigma^{-1} theta(./sigma)), which is 1 on S_1 and 0 on spec f \ S_1. So f_1 = f * psi, |psi(t)| <= C min{2n sigma, 1/|t|} e^{-3(sigma|t|)^{1/2}} and ||psi||_1 <= C log(en).
(a) The part |t| <= a of the convolution gives the first term. If |t| > a, then (sigma|t|)^{1/2} >= n^2 (|t|/a)^{1/2} >= n^2 max{1,|t|^{1/2}} >= n log(C_0(4+|t|)) for n >= n_1, so the rest is at most C int_{|t|>a} |t|^{-1} e^{-2(sigma|t|)^{1/2}} dt <= e^{-n^2}.
(b) |f(y-t)| <= (C_0(1+|y|))^n (1+|t|)^n; for |t| <= 1 the last factor is <= 2^n, for |t| > 1 it is <= e^{(sigma|t|)^{1/2}}. #

**Lemma 4 (Taylor polynomials).** Let spec f be contained in [Lambda_0-omega, Lambda_0+omega], |z| <= 3, 0 < a <= 1, a omega >= n^4, |f| <= e^B on [z-a,z+a], B >= 0, 0 < h <= 1/(2 omega), kappa >= 1 an integer. Then there is a polynomial T, deg T < kappa, with
|f(y) - e(Lambda_0 y)T(y)| <= C_4 e^B (h omega)^kappa for |y-z| <= h. (Note that e(Lambda_0 y)T(y) is in \bar E_kappa.)

*Proof.* g(t) = e(-Lambda_0(z+t)) f(z+t) has its spectrum in [-omega,omega]. Let psi(zeta) = (sin(3 pi omega zeta)/(pi zeta)) hat theta(omega zeta); its Fourier transform is 1 on [-omega,omega]. So g = g * psi, and g(zeta) = int g(t) psi(zeta-t) dt extends g to an entire function. For |Im zeta| <= 1/omega we
have |psi(zeta)| <= C min{omega, 1/|zeta|} e^{-3(omega|Re zeta|)^{1/2}}. Let |zeta| <= 1/omega (<= a/2). The part |t| <= a of the integral is <= C e^B. For |t| > a we have |Re zeta - t| >= |t|/2, and as in Lemma 3 this part is <= 1. So |g| <= C e^B for |zeta| <= 1/omega. By Cauchy's estimates
the Taylor polynomial T_0 of g at 0 of degree < kappa satisfies |g(t) - T_0(t)| <= C e^B (h omega)^kappa for |t| <= h <= 1/(2omega). Put T(y) = T_0(y-z). #

## 3. The setting; a typical point [proved]

Let 0 < delta <= 1/10, 0 < eta <= delta/100, n >= n_0(delta,eta) (n_0 is chosen large enough for all the finitely many inequalities below in which powers of n are compared with constants C(eta) and powers of L), and
   X = max{ n^delta, A([n^{1-delta/2}]) }.          Let J_0 = ceil(1/eta).
C(eta) denotes constants which depend on eta only.

**What has to be shown.** Let p in E_n, W = [-1/2,1/2], 5W = [-5/2,5/2], H in 5W measurable, |H| = 5 rho, 0 < rho <= 1/100, |p| <= 1 on 5W \ H, T_0 := log sup_W |p|. *Claim:* T_0 <= n^{19 eta} X (n rho + 1).
[This gives Proposition 0: for \bar E_m, m <= n, and general I use approximation, translation and dilation; for m >= n_0 apply the claim to m, noting that m^{19 eta} max{m^delta, A([m^{1-delta/2}])} <= n^{19 eta} X; for m < n_0 use T_0 <= 6 n_0 <= n^delta; if rho = 0, then T_0 <= 0.]
By (TN) T_0 <= log sup_{5W}|p| <= 6n. So we may assume T_0 >= n^{19 eta} X and rho <= n^{-10 eta}/X; otherwise there is nothing to prove.                                                      (3.1)

By (TN) on [-5/2-|y|, 5/2+|y|]: |p(y)| <= (C_0(1+|y|))^n for all real y. Let Lambda be the set of the frequencies of p (all coefficients different from 0). For sigma > 0 let Part(sigma) be the partition of Lambda into *blocks*: neighbours belong to the same block if and only if their
distance is <= sigma. Blocks of Part(sigma) have convex hulls of length <= n sigma, and different blocks have a distance > sigma. For a set S of frequencies let p_S be the part of p with the frequencies in S, m_S = #S. The system Tree of all blocks of all partitions Part(sigma), sigma > 0, is laminar, so it has at
most 2n elements. For lambda in Lambda let cont(sigma,lambda) be the block of Part(sigma) that contains lambda; it increases with sigma.

**Lemma 5.** There is x in W \ H such that                                                                                                     B(r) := [x-r,x+r]
(T1) |H cap B(r)| <= C_5 rho r for 0 < r <= 2;       (T2) |p_S(x)| >= e^{-C_6 m_S L} sup_{5W} |p_S| for all S in Tree.
*Proof.* By the maximal theorem (T1) fails on a set of measure <= 1/4 if C_5 is large. By (TN) the set where |p_S| < t^{m_S} sup_{5W}|p_S|, t < 1, has measure <= 1580 t in 5W (for m_S = 1 it is empty). With t = e^{-C_6 L} the sum over S in Tree is <= 2n 1580 e^{-C_6 L} <= 1/4. And |H| <= 1/20. #

*We fix x.* Let u(r) = log sup_{B(r)}|p|, 0 < r <= 2, u_+ = max{u,0}. u is continuous and nondecreasing, u(1) >= T_0, u(2) <= 6n, and u(r) -> log|p(x)| <= 0 for r -> 0.

## 4. Scales, levels, charges, relevant blocks [proved]

**The top scale.** Let b_i = 1 + i eta/16 (i >= 0). If u(b_{i+1}) > (1+n^{eta/2}) u(b_i) for all i with b_{i+1} <= 3/2 (there are at least 8/eta - 1 of them), then u(3/2) > n^{3} T_0 > 6n, which is false. So there is r_1 in [1,3/2) with
   r_1 + eta/16 <= 3/2,   u(r_1 + eta/16) - u(r_1) <= n^{eta/2} u(r_1);   and u(r_1) >= T_0.                                                                                           (4.1)
We call r_1 the *top scale* and every r in (0, r_1 e^{-X}] an *interior scale*. ("Scale" = top scale or interior scale.) For a scale r let
   w = eta/(32 r_1) if r = r_1,   w = 1/2 if r is interior;       D(r) = u(r) - u_+(r e^{-X});
   D^up(r) = u(r_1+eta/16) - u(r_1) if r = r_1,   D^up(r) = u(r e^X) - u(r) if r is interior.      So always u(r(1+2w)) <= u(r) + D^up(r).
*Levels:* sigma_j(r) = e^{2^{j+1}X}/r, 0 <= j <= J_0+1, and, for interior scales, sigma_{-1}(r) = e^{-X/2}/r. The blocks of Part(sigma_j(r)) are the blocks of level j. Note sigma_{j+1} r = (sigma_j r)^2 for j >= 0.
*Charges:* lambda in Lambda is *charged at r* if r = r_1, or if r is interior and #cont(sigma_{J_0+1}(r),lambda) >= 2 #cont(sigma_{-1}(r),lambda). Ch(r) = number of the charged lambda.
   If r is interior, S a block of level J_0+1, then all lambda in S that are not charged lie in ONE block of level -1 (a block with more than #S/2 elements).                               (4.2)

**Lemma 6.** (a) If s_1 > s_2 > ... are interior scales with s_{i+1} <= s_i e^{-X}, then sum_i Ch(s_i) <= C(eta) n L. (b) More generally, let a_1 > b_1 >= a_2 > b_2 >= ... be interior scales with b_i <= a_i e^{-X}, and let Ch(a_i,b_i) be the number of the lambda with
#cont(sigma_{J_0+1}(b_i),lambda) >= 2 #cont(sigma_{-1}(a_i),lambda). Then sum_i Ch(a_i,b_i) <= C(eta) n L.
*Proof.* (b) In the variable log sigma the i-th condition concerns the window [log(1/a_i) - X/2, log(1/b_i) + 2^{J_0+2}X]. As log(1/a_{i+K}) >= log(1/b_i) + (K-1)X, the windows i and i+K are disjoint for K = 2^{J_0+2}+2. Along disjoint windows #cont(.,lambda) can double at most log_2 n times. Sum over the K residue
classes and over lambda. (a) is similar (b_i = a_i). #

**Relevant blocks.** For a scale r let Rel(r) be the set of the blocks S of level 0 with sup_{B(r(1+w))} |p_S| >= e^{u(r) - D(r)/4}. For a set G of blocks of level 0 let M_j(G) be the number of the blocks of level j that contain an element of G, 0 <= j <= J_0+1. So M_0(G) = #G, M_{j+1}(G) <= M_j(G), and M_j(G) decreases with G.

**Lemma 7.** Let r be a scale, U = u(r), D = D(r) >= C_7 L (C_7 a large absolute constant). (a) m_S >= D/(C_7 L) for S in Rel(r). (b) On B(r(1+w)): sum over the blocks S of level 0 that are not in Rel(r) of |p_S| is <= n e^{U-D/4}.
(c) |p_S| <= e^{U + D^up(r) + 2L} on B(r(1+3w/2)) for all blocks S of level j, 0 <= j <= J_0+1.
*Proof.* (b) is clear. (c) Lemma 3(a) with sigma = sigma_j(r), a = wr/2 (a sigma >= (w/2)e^{2X} >= n^4) gives |p_S| <= C_3 L e^{u(r(1+2w))} + 1; note that U >= D >= 0. (a) By (T2) |p_S(x)| >= e^{U - D/4 - C_6 m_S L}. Lemma 3(a) with y = x, a = r e^{-X} (a sigma_0(r) = e^X >= n^4) gives
|p_S(x)| <= C_3 L e^{u(re^{-X})} + 1 <= 2C_3 L e^{U-D}. So C_6 m_S L >= 3D/4 - log(2C_3L) >= D/2. #

**Lemma 8 (jump).** Let r be a scale, U = u(r), 0 < theta <= U-1, e^{X/2}/r <= sigma' <= sigma_*, sigma_* r >= e^{2X}. Let S_1,...,S_K (K >= 1) be different blocks of Part(sigma_*), let S_i contain a block S_i' of Part(sigma') with sup_{B(r(1+w))}|p_{S_i'}| >= e^{U-theta}, and let m_{S_i} >= theta/(C_7 L).
Then there is an integer nu >= 0 such that (A) or (B) holds:
(A) there is r'' < n^4/sigma_* with u_+(r'') >= U - C_8 2^nu L, and at least K 2^nu/(2L) of the lambda in Lambda satisfy #cont(sigma_*,lambda) < 2^{nu+1} <= #cont(n^4/r'',lambda);      (B) U <= C_8 2^nu L and K 2^nu <= 2nL.
*Proof.* There is nu such that 2^nu <= m_{S_i} < 2^{nu+1} for at least K/(2L) of the i; let Pop be the set of these S_i. For S in Pop the set of the sigma >= sigma_* for which the block of Part(sigma) containing S has less than 2^{nu+1} elements is an interval [sigma_*, sigma_S), sigma_* < sigma_S <= infinity.
Let sigma^* = max sigma_S, attained at S = S_i in Pop, let sigma_* <= sigma < sigma^* and let S'' be the block of Part(sigma) that contains S. As S_i' is a block of Part(sigma') and contained in S'', Lemma 3(a) (f = p_{S''}, a = 1/4; the growth condition holds by Lemma 3(b)) gives e^{U-theta} <= C_3 L sup_{5W}|p_{S''}| + 1,
because r(1+w) + 1/4 <= 2. By (T2), |p_{S''}(x)| >= e^{-C_6 2^{nu+1}L} e^{U-theta}/(2C_3L). By Lemma 3(a) with y = x, a = n^4/sigma: |p_{S''}(x)| <= 2C_3 L exp(u_+(n^4/sigma)). Since theta <= C_7 L 2^{nu+1}, we get u_+(n^4/sigma) >= U - C_8 2^nu L. If sigma^* < infinity, let sigma -> sigma^* and
r'' = n^4/sigma^*. For all S in Pop the block of Part(sigma^*) that contains S has at least 2^{nu+1} elements, and the S in Pop have together at least (K/2L)2^nu elements: this is (A). If sigma^* = infinity, let sigma -> infinity; then u_+(n^4/sigma) -> 0, and (K/2L)2^nu <= n: this is (B). #

## 5. One step [proved]

Let N_* = n^{-9 eta}/rho. By (3.1), N_* >= 1.

**Proposition 9.** Let r be a scale, D = D(r). If D >= C_7 L, suppose that M_{J_0+1}(Rel(r)) < N_*. Then     D <= n^{6 eta} X ( rho Ch(r) + 1 )     or     D <= n^{-eta} D^up(r).

*Proof.* Suppose that both inequalities fail. Then D > n^{6eta}X >= C_7 L, D^up := D^up(r) < n^eta D. Let U = u(r) (>= D), Ch = Ch(r).

*(5.1) Counting.* Let G be a subset of Rel(r). Each block of level j that contains an element of G has at least D/(C_7L) elements (Lemma 7(a)). Hence M_j(G) <= C_7 n L/D for all j. Moreover M_j(G) <= 2N_*: for r = r_1 we have Ch = n and M_j(G) <= C_7 L Ch/D; for interior r, by (4.2) in each of the < N_* blocks
of level J_0+1 that contain an element of Rel(r) all but one of the blocks of level j in question consist of charged frequencies only, so M_j(G) < N_* + C_7 L Ch/D. And C_7 L Ch/D <= C_7 L n^{-6eta}/(X rho) <= N_*, since D > n^{6eta}X rho Ch and X >= n^delta >= n^{100 eta}.

*(5.2) The induction.* Let K_0 = (J_0+2)^2, g = D/(16 K_0), R_k = r(1 + w(1-k/K_0)) for 0 <= k <= K_0, E_k = U - D/4 + 2L + kg. We construct Rel(r) = G_0 > G_1 > ... (strictly decreasing) such that for f_k = sum_{S in G_k} p_S
  (H_k)   |f_k| <= e^{E_k} on B(R_k) \ H.
(H_0) holds by Lemma 7(b), since |p| <= 1 off H. Suppose that G = G_k is not empty and k < K_0. Write f = f_k. f and all partial sums of blocks of level 0 satisfy the growth condition of Section 2 with an absolute constant (Lemma 3(b), n summands).

*(5.3) Choice of the level.* There is j in {0,...,J_0} with M_j(G) <= n^eta M_{j+1}(G); otherwise M_0(G) > n^{(J_0+1)eta} M_{J_0+1}(G) >= n. Let Z = 2^{j+1}X, so sigma_j = e^Z/r, sigma_{j+1} = e^{2Z}/r, and let h = n^8/sigma_{j+1} = n^8 e^{-2Z} r. Let Grid be the set of the intervals [x+ih, x+(i+1)h], i in Z.

*(5.4) On intervals of length 5h, f has small order.* Let Q in Grid, 5Q in B(R_k). For a block S of level j that contains an element of G let f_S be the part of f with frequencies in S. By Lemma 7(c), |f_S| <= n e^{U+D^up+2L} on B(r(1+3w/2)). We use Lemma 4 for f_S with omega = n sigma_j, z = centre of Q, a = wr/2 and 5h/2 in place of h; here
a omega >= n^4 and (5h/2)omega <= 3n^9 e^{-Z} <= e^{-Z/2}. With kappa = ceil(2(D + D^up + 6L)/Z) the error is <= C_4 n e^{U+D^up+2L} e^{-kappa Z/2} <= e^{U-D}/n. So f = g_Q + O^*(e^{U-D}) on 5Q (|O^*(t)| <= t) with g_Q in \bar E_q, q = kappa M_j(G). Since D^up < n^eta D and D >= X, Z >= 2X, we have kappa <= 2n^eta D/X, and
with (5.1) q <= 2C_7 n^{1+eta} L/X <= n^{1-delta/2} (X >= n^delta, eta <= delta/100). Hence A(q) <= X.

*(5.5) Good and bad intervals.* Let d_Q = |H cap 5Q|/(5h) and d_* = min{1/100, g/(4qX)}. If d_Q <= d_*, we apply the definition of A(q) to e^{-E_k} g_Q/2 on the interval 5Q; note |g_Q| <= e^{E_k} + e^{U-D} <= 2e^{E_k} on 5Q \ H. We get |g_Q| <= 2 exp(E_k + X(q d_Q + 1)) <= 2 e^{E_k + g/2} on Q, because D >= n^{6eta}X gives X <= g/4. So
  |f| <= 3 e^{E_k + g/2} on Q  if Q is good, i.e. d_Q <= d_*.
Let Bad be the union of the Q in Grid with 5Q in B(R_k) and d_Q > d_*. A point is in at most 6 of the intervals 5Q, so by (T1) |Bad| <= sum_{Q bad} |H cap 5Q|/(5d_*) <= 2|H cap B(R_k)|/d_* <= 4C_5 rho r/d_*. Here 1/d_* <= 100 + 4qX/g = 100 + 64K_0 kappa M_j(G) X/D <= C(eta) n^{2eta} M_{j+1}(G). So
  |Bad| <= C(eta) n^{2 eta} rho M_{j+1}(G) r.                                                                                                                                                      (5.5)

*(5.6) The blocks of level j+1 are resolved on intervals of length h.* Let S be a block of level j+1 that contains an element of G, f_S the part of f with frequencies in S. Lemma 3(a) with sigma = sigma_{j+1}, a = n^{-4}h (a sigma = n^4) gives |f_S(y)| <= 3C_3L e^{E_k+g/2} + 1 <= e^{E_k+g/2+2L} for all y in B(R_k - 5h) \ Bad',
where Bad' is the union of the bad Q and of their neighbours in Grid; |Bad'| <= 3|Bad|.

*(5.7) The order of f_S.* Let ch_S be the number of the charged lambda in S (at r). *There is f_S^~ in \bar E_{a_S}, a_S <= 5n^eta D/X + ch_S, with |f_S - f_S^~| <= e^{U-D} on B(r(1+w)).* For r = r_1 take f_S^~ = f_S; all frequencies are charged. Let r be interior. f_S is the sum of the p_V over the blocks V of level -1 that are contained in S cap spec f.
By (4.2) at most one of them, V_0 say, contains frequencies that are not charged. So the others have together at most ch_S elements. Consider p_{V_0}. Lemma 3(a) with sigma = sigma_{-1}(r), a = n^4/sigma_{-1}(r) = n^4 e^{X/2} r (<= 1) gives |p_{V_0}| <= C_3 L e^{u(re^X)} + 1 <= e^{U+D^up+2L} on B(re^X/2). Lemma 4 with omega = n sigma_{-1}(r), z = x,
a = re^X/2, and 3r/2 in place of h ((3r/2)omega <= 2n e^{-X/2} <= e^{-X/4}), kappa_0 = ceil(4(D+D^up+4L)/X) <= 5n^eta D/X: p_{V_0} differs from an element of \bar E_{kappa_0} by at most e^{U-D}. This proves the claim.

*(5.8) Use of Lemma 2.* Let I* be the union of the Q in Grid contained in B(R_k-5h), l = |I*| in [r,4r]. On I* \ Bad' we have |f_S^~| <= e^{E_k+g/2+3L}. By (5.5) and (5.1) |Bad'| <= v l with v = C(eta) n^{2eta} rho M_{j+1}(G) <= C(eta) n^{-7eta} <= 1/2. The points of B(R_{k+1}) have distance >= wr/(2K_0) >= kap l from bd I*, kap = w/(8K_0) >= 1/C(eta).
Lemma 2 (beta = h; log(4r/h) <= 2Z <= C(eta)X; a_S <= n^2) gives on B(R_{k+1})
  log|f_S^~| <= E_k + g/2 + 3L + C(eta) X L ( a_S v + 1 ).
Call S *tame* if ch_S <= n^eta Ch/M_{j+1}(G). For tame S, by (5.1),  a_S v <= C(eta) n^{2eta} rho ( 5n^eta (D/X) 2N_* + n^eta Ch ) <= C(eta) ( n^{-6eta} D/X + n^{3eta} rho Ch ), hence
  C(eta) X L (a_S v + 1) <= C(eta) L ( n^{-6eta} D + n^{3eta} X rho Ch + X ) <= C(eta) L n^{-3eta} D <= g/8.
So |f_S| <= e^{E_k + 3g/4} on B(R_{k+1}) for all tame S.

*(5.9) Removal.* Let G_{k+1} be the set of the elements of G that are not contained in a tame S. As sum_S ch_S <= Ch, the number of the S that are not tame is < n^{-eta} M_{j+1}(G) (it is 0 if Ch = 0). So M_{j+1}(G_{k+1}) <= n^{-eta} M_{j+1}(G_k). (H_{k+1}) holds: |f_{k+1}| <= |f_k| + sum_{S tame}|f_S| <= e^{E_k} + n e^{E_k+3g/4} <= e^{E_{k+1}} on B(R_{k+1}) \ H.

*(5.10) End.* For i = 1,...,J_0+1 the number M_i(G_k) is <= n, does not increase with k, and is >= 1 as long as G_k is not empty. In every step one of these J_0+1 numbers is multiplied by a factor <= n^{-eta}; for a given i this happens at most J_0+1 times. So G_k is empty for some k <= (J_0+1)^2 < K_0. Then
p = sum_{S not in Rel(r)} p_S + sum over the steps and over the tame S of f_S, and on B(r) we get |p| <= n e^{U-D/4} + K_0 n e^{E_{K_0}} <= e^{U - D/4 + D/16 + 5L} <= e^{U-D/8} < e^U. This contradicts sup_{B(r)}|p| = e^U. ###

## 6. Long ranges of scales with few charges [proved]

Let c_0 = 1/(64 C_5).

**Proposition 10.** Let a be an interior scale, s_i = a e^{-(i-1)X} (i >= 1), k >= 1, b = s_{k+1} = a e^{-kX}, u(s_i) > 0 for 1 <= i <= k. Suppose
 (i) D(s_i) <= max{ 2n^{6eta}X, n^{-eta}D^up(s_i) } for 1 <= i <= k;
 (ii) the number of the lambda in Lambda with #cont(sigma_{J_0+1}(s_k),lambda) >= 2 #cont(sigma_{-1}(a),lambda) is <= c_0/rho.
Let D_1 = u(a) - u_+(b), sigma_* = sigma_0(s_k) = e^X/b, and let Rel' be the set of the blocks S of Part(sigma_*) with sup_{B(3a/2)}|p_S| >= e^{u(a) - D_1/4}. Then
 (a) D_1 <= C_9 ( n^{8eta} X + n^{-eta} D^up(a) ),     or     (b) D_1 >= C_7 L, #Rel' >= N_*, and m_S >= D_1/(C_7L) for all S in Rel'.

*Proof.* Let U = u(a), D^up = D^up(a). We suppose that (a) is false (C_9 >= 4). So D_1 > n^{8eta}X >= C_7L, D^up < n^eta D_1. For S in Rel' (T2) and Lemma 3(a) (y = x, radius b, b sigma_* = e^X) give e^{U - D_1/4 - C_6m_SL} <= |p_S(x)| <= 2C_3 L e^{u_+(b)} = 2C_3L e^{U-D_1}, so m_S >= D_1/(C_7L).
It remains to show that #Rel' < N_* is impossible. Suppose #Rel' < N_*.
*(6.1) The growth in the upper part.* For i >= 2, D^up(s_i) = u(s_{i-1}) - u(s_i) = D(s_{i-1}), since u(s_i) > 0. By (i), for 1 <= m <= k,
  sum_{i<=m} D(s_i) <= 2m n^{6eta}X + n^{-eta}( D^up + sum_{i<m} D(s_i) ),   so   sum_{i<=m} D(s_i) <= 4m n^{6eta} X + 2 n^{-eta} D^up.
Let Y = n^{-7eta} D_1 (> n^eta X). If kX <= Y+1, take m = k: D_1 = sum_{i<=k} D(s_i) <= 8 n^{6eta}Y + 2n^{-eta}D^up = 8n^{-eta}D_1 + 2n^{-eta}D^up, so D_1 <= 4 n^{-eta}D^up: a contradiction. Let kX > Y+1. With m = ceil((Y+1)/X) <= k we get
  U - u_+(a e^{-Y-1}) <= sum_{i<=m} D(s_i) <= 16 n^{6eta}Y + 2n^{-eta}D^up <= 16 n^{-eta}D_1 + 2n^{-eta}D^up.                                                                                                          (6.2)
*(6.3) The growth in the upper part is large.* Let a' = a e^{-Y} (> e b). *Claim:* u(a'/2) <= U - D_1/5. With (6.2) and a'/2 >= a e^{-Y-1} the claim gives D_1/5 <= 16n^{-eta}D_1 + 2n^{-eta}D^up, hence D_1 <= 20 n^{-eta}D^up, a contradiction if C_9 >= 20.
*Proof of the claim.* Let f = sum_{S in Rel'} p_S. On B(3a/2) we have |p-f| <= n e^{U-D_1/4}, so |f| <= 2n e^{U-D_1/4} on B(3a/2) \ H. Let sigma_Y = e^{Y/2}/a; sigma_{-1}(a) <= sigma_Y <= sigma_*. Let S in Rel' and let lambda in S be not counted in (ii). Then
#S <= #cont(sigma_{J_0+1}(s_k),lambda) < 2 #cont(sigma_{-1}(a),lambda) <= 2 #cont(sigma_Y,lambda). So all these lambda lie in one block V_S of Part(sigma_Y), and the other frequencies of all the S in Rel' together are at most c_0/rho. By Lemma 3(a) (sigma = sigma_Y, radius a/4, a sigma_Y/4 >= n^4)
|p_{V_S}| <= C_3 L e^{u(2a)} + 1 <= e^{U+D^up+2L} on B(3a/2). By Lemma 4 (omega = n sigma_Y, z = x, radius a, and h = a', a' omega = n e^{-Y/2} <= e^{-Y/4}) with kappa_Y = ceil(4(D_1+D^up+6L)/Y) <= 5n^{8eta}, p_{V_S} differs on B(a') from an element of \bar E_{kappa_Y} by at most e^{U-D_1}/n.
So on B(a') f = f^~ + O^*(e^{U-D_1}), f^~ in \bar E_{q_1}, q_1 <= 5 n^{8eta} N_* + c_0/rho <= 2c_0/rho, and also q_1 <= n^2; |f^~| <= 3n e^{U-D_1/4} on B(a') \ H. By (T1) |H cap B(a')| <= C_5 rho a' <= 2a'/(64q_1). Lemma 1(a) gives |f^~| <= 2q_1^{1/2} 3n e^{U-D_1/4} on B(a'/2). So
|p| <= e^{U-D_1/4+6L} <= e^{U-D_1/5} on B(a'/2). (If Rel' is empty, the claim is trivial.) ###

## 7. The sum over the scales; end of the proof [proved]

We define scales t_1 = r_1 > t_2 > ... with t_{i+1} <= t_i e^{-X}; so t_i is interior for i >= 2. We stop at t_i as soon as u(t_i) <= 1. Since t_i -> 0 and u(r) -> log|p(x)| <= 0 for r -> 0, the process is finite. Let u(t_i) > 1, and let r = t_i.

* **Jump (J).** D(r) >= C_7L and M_{J_0+1}(Rel(r)) >= N_*. We use Lemma 8 with sigma' = sigma_0(r), sigma_* = sigma_{J_0+1}(r), theta = D(r)/4, the blocks S_i of level J_0+1 that contain an element of Rel(r); K >= N_*. In case (A) t_{i+1} = r'', in case (B) we stop.
* **First step / dense step (D).** (J) does not apply and i = 1 or Ch(r) > c_0/rho. t_{i+1} = r e^{-X}. By Proposition 9 the *cost* u(t_i) - u_+(t_{i+1}) = D(r) is at most n^{6eta}X(rho Ch(r)+1) + n^{-eta}D^up(r).
* **Sparse range (S).** (J) does not apply, i >= 2 and Ch(r) <= c_0/rho. Let a = r, s_1 = a, s_2, ... as in Proposition 10, and let k >= 1 be the largest integer such that for all m <= k: u(s_m) > 1, (J) does not apply at s_m, and condition (ii) of Proposition 10 holds with m in place of k. (For m = 1 this is so,
and k is finite because u(s_m) -> log|p(x)| <= 0.) The lambda that are charged at s_m, m <= k, are counted in (ii), so rho Ch(s_m) <= c_0 <= 1 and by Proposition 9 condition (i) holds. If Proposition 10(a) holds, let t_{i+1} = b = s_{k+1}; the cost is
  <= C_9(n^{8eta}X + n^{-eta}D^up(a)).
* **Long jump (J').** In the situation of (S), if Proposition 10(a) fails, then (b) holds. We use Lemma 8 with r = a, sigma' = sigma_* = sigma_0(s_k), theta = D_1/4 and the blocks in Rel', K >= N_*. In case (A) t_{i+1} = r'' < n^4/sigma_* < b, in case (B) we stop.

*(7.1) Jumps.* In a jump of type (A) from t_i to t_{i+1} = r'' at least N_*2^nu/(2L) frequencies are marked with the number nu; they satisfy #cont(n^4/t_{i+1},lambda) >= 2^{nu+1}. In a later jump, from t_{i'} <= t_{i+1}, the parameter sigma_* is >= e^{2X}/t_{i'} >= n^4/t_{i+1}; so if lambda is marked again, with nu', then 2^{nu'+1} > #cont(sigma_*,lambda) >= 2^{nu+1},
nu' > nu. So every lambda is marked at most 2L times, and sum over the jumps of 2^nu is <= 4nL^2/N_*. The number of the jumps is also <= 4nL^2/N_*. By Lemma 8 the cost of a jump is <= C_8 2^nu L. In case (B) all the rest u(t_i) is <= C_8 2^nu L <= 2C_8 n L^2/N_*. So the total cost of all jumps is <= C n L^3/N_* = C L^3 n^{9eta} n rho.

*(7.2) Dense steps.* For i >= 2, 1 <= rho Ch/c_0. By Lemma 6(a) the sum of the main terms is <= n^{6eta}X(n rho + 1) + C(eta) n^{6eta} X rho n L.

*(7.3) Sparse ranges.* After a sparse range (S) from a to b = s_{k+1} the process stops (u(b) <= 1), or (J) applies at b, or the number of the lambda with #cont(sigma_{J_0+1}(b),lambda) >= 2#cont(sigma_{-1}(a),lambda) is > c_0/rho. By Lemma 6(b) the last case occurs at most C(eta) rho n L times. So the number of the sparse ranges is at most
1 + 4nL^2/N_* + C(eta) rho n L <= C(eta) n^{9eta}L^2 (n rho + 1), and the sum of their main terms is <= C(eta) n^{17 eta} L^2 X (n rho + 1).

*(7.4) The terms with D^up.* If t_i is interior, then t_i e^X <= t_{i-1}, so D^up(t_i) <= u(t_{i-1}) - u(t_i), and the sum over i is <= u(r_1). By (4.1) D^up(r_1) <= n^{eta/2}u(r_1). So the sum of the terms with D^up is <= (C_9 n^{-eta} + n^{-eta/2}) u(r_1) <= u(r_1)/2.

*(7.5) Conclusion.* u(r_1) is at most 1 + the sum of all costs, so u(r_1) <= u(r_1)/2 + C(eta) n^{17eta} L^3 X (n rho + 1), and T_0 <= u(r_1) <= n^{19 eta} X (n rho + 1). This is the claim of Section 3. So Proposition 0, Theorem LF1 and (with Theorem R) the corollary beta* = 1 are proved. ###

## 8. Remarks

* **Log-summability.** If spec f in Lambda, ||f||_2 = 1 and E = {|f| < e^{-t}}, then 1 <= C(E,Lambda) e^{-2t}, so |{|f| < e^{-t}}| <= C(eps) R(Lambda) t^{-1/(1+eps)}. Hence int_T log^s(1+1/|f|) <= C(s,R(Lambda)) for every s < 1: Corollary 3.7 of [N93] holds with s in place of 1/2 - eps for all s < 1.
 For s > 1 there is no uniform bound: by Mandelbrojt's theorem as quoted on the sheet, for beta' < 1 there are Lambda with R(Lambda) < infinity, arcs I_k, |I_k| -> 0, and f_k with spectrum in Lambda, ||f_k|| = 1, int_{I_k}|f_k|^2 <= exp(-|I_k|^{-beta'}); by Chebyshev's inequality
 int log^s(1+1/|f_k|) >= c |I_k|^{1 - s beta'}, which tends to infinity if s beta' > 1. So the optimal power in the uniform statement is s = 1 (the case s = 1 itself is not decided here).
* **What is used.** Nazarov's Turan lemma (for the typical point and for a priori bounds) and elementary linear algebra. No uncertainty theorem on R is used. No separation of scales is assumed.
* **Relation to constructor A's work.** The reduction (Theorem R) is constructor A's. The idea to follow the suprema on nested windows around ONE typical point was found by both of us independently; Part II of constructor A uses it to get beta* <= 19/10. New here: Lemma 2, the long steps (log-length X >= A(n^{1-delta/2})),
 the recursion in the number of frequencies through Taylor polynomials of degree D/Z, the removal of blocks by levels, and the charging of the frequencies whose block doubles.
* **Where an error would be most dangerous** (for the checkers): (5.4)-(5.5) (order q <= n^{1-delta/2} and use of A(q)); (5.7) (order of a block at the top of the range: one uncharged sub-block of level -1); (5.8) (the product a_S v X); Lemma 2, step (4); Proposition 10 (long ranges).
* The proof gives A(n) <= C_eps n^eps, hence log C(E,Lambda) <= C(eps)(R/mu(E))^{1+eps}. Whether a power of a logarithm is enough is not discussed.
