Curated by Paata Ivanisvili

# N053: the kernel conj(z)/z^2 on AD-regular sets. Densities of all orders, and rigidity: an example must be uniformly non-flat on arbitrarily long ranges of scales

Constructor A, third attack. Problem N053 (Jaye-Nazarov). Started Tuesday 22 December 2026, 04:25 PT; first version 08:50 PT.

**Status: PARTIAL (the question of the sheet stays open), but most of the open part is removed.** Proved: if T_K is bounded on L^2(mu), mu AD-regular and not uniformly rectifiable, then mu has a blow-up limit that is *uniformly non-flat*: at no point and at no scale is it close to a line. Hence no AD-regular set that has a nearly flat piece in every bounded range of scales is an example for N053. No separation, no smoothness and no self-similarity is assumed. Two new tools: conserved densities of every order (Theorem 1), and a rigidity theorem which needs one pole of the generating function of these densities (Theorem 2).
In particular the missing statement of the second attack ("reflectionless with constant densities implies line") is proved for every measure that has one flat blow-up limit, for example for every measure whose support is not purely unrectifiable.
Not claimed: that no uniformly non-flat AD-regular example exists. What is left is stated exactly in Section 7.

[K2] denotes `targets/ad-regular-zbar-kernel-2/constructor_A.md` (audited). Notation and numbering of [K2] are kept where possible.

---

# 1. Claims (self-contained; definitions first)

K(z) = conj(z)/z^2, c(z) = 1/z; dA = area; d = d/dz, dbar = d/d(conj z). Discs B(x,r) are open. A Borel measure mu on the plane is *AD-regular* if C_0^{-1} r <= mu(B(x,r)) <= C_0 r for x in E = supp mu, 0 < r <= diam E, r < infinity.
T_K is *bounded on L^2(mu)* if all truncations int_{|x-y|>eps} K(x-y)f(y)dmu(y) have norm <= C_1 on functions with bounded support. UR = uniformly rectifiable.

W(mu) = blow-up limits = weak limits of mu_{x_i,s_i}, mu_{x,s}(A) = s^{-1}mu(x+sA), x_i in E, s_i/diam E -> 0. They are AD-regular with unbounded support, and 0 lies in the support.

For nu AD-regular with unbounded support put
    C_nu(z) = int [ 1/(z-w) + 1_{|w|>1}/w ] dnu(w),     u_nu(z) = int [ K(z-w) + 1_{|w|>1} K(w) ] dnu(w);
these are in L^p_loc(dA) for all p < infinity, and dbar C_nu = pi nu, dbar u_nu = - d C_nu.

**Definition.** nu has *constant densities of all orders* if there are numbers lambda and gamma_1, gamma_2, ... such that, with C = C_nu, u = u_nu - lambda and gamma(t) = gamma_1 t + gamma_2 t^2 + ..., the identity

    (1.1)    dbar( t u e^{tC} ) + d( e^{tC} ) = t gamma(t) dbar( e^{tC} )

holds as an identity between formal power series in t whose coefficients are distributions. (Coefficient of t^2: dbar(uC)+(1/2)d(C^2) = 0, "nu is reflectionless". Coefficient of t^3: dbar(uC^2)+(1/3)d(C^3) = 2 pi gamma_1 nu, "h is constant", gamma_1 = -pi^2 h/3.) The condition does not change if a constant is added to C_nu; lambda and gamma are unique.

**Theorem 1.** Let mu be AD-regular, T_K bounded on L^2(mu), mu not UR. Then some nu in W(mu) has constant densities of all orders and is not contained in a line. More precisely there is eps_0 > 0, depending only on C_0, such that sup{ dist(y,L) : y in supp nu, |y| <= 2 } >= eps_0 for every line L.

**Theorem 2.** Let nu be AD-regular with unbounded support and with constant densities of all orders. Then gamma converges near 0 and extends to a meromorphic function in the plane. If gamma has a pole, then nu = D H^1|_L for a line L and a number D > 0.

Conversely, for nu = D H^1|_L, L of direction e^{i alpha}: t gamma(t) = e^{-2 i alpha}( s cot s - 1 ), s = pi D e^{-i alpha} t, which has poles.

**Theorem 3.** Let mu be AD-regular and T_K bounded on L^2(mu). If mu is not UR, then some nu in W(mu) has constant densities of all orders with an ENTIRE function gamma, and nu is uniformly non-flat: there is c > 0 such that for all x in supp nu, r > 0 and all lines L
    sup{ dist(y,L) : y in supp nu ∩ B(x,r) } >= c r.

**Corollary 4.** Let E be the support of an AD-regular measure mu. Assume: for every eps > 0 there is N such that every disc B(x,r), x in E, 0 < r <= diam E, r < infinity, contains a disc B(y,s) with y in E, s >= r/N, and a line L with dist(w,L) <= eps s for all w in E ∩ B(y,s). If T_K is bounded on L^2(mu), then mu is UR. So T_K is unbounded on L^2(mu) if E is moreover purely unrectifiable.

**Corollary 5.** Let nu be AD-regular with unbounded support and constant densities of all orders. If nu has one flat blow-up limit (at a point, at infinity, or along any sequence of points and scales), then nu = D H^1|_L. This is so if H^1(supp nu ∩ Gamma) > 0 for some rectifiable curve Gamma.

Corollary 4 contains Huovinen's set and all sets of Corollary E of [K2]: there all blow-up limits are piecewise C^1, hence flat somewhere.

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Theorem 1 | [proved] | [K2] Sections 5.1-5.3 and 5.5 (dyadic cubes of Hytonen-Kairema, Menger curvature, David-Semmes); new: Lemmas 4.1-4.6 |
| Theorem 2 | [proved] | dyadic cubes, Azuma-Hoeffding inequality, Theorem D of [K2] (last step) |
| Theorem 3, Corollaries 4, 5 | [proved] | Theorems 1, 2; Preiss/standard density theorem for rectifiable sets (Cor. 5) |
| identities (n-point identity, line symbol), relative error 1e-13 | [numerical] | code_A/checks.py |
| "no uniformly non-flat nu has constant densities of all orders" | [open] | would settle N053 (answer no) |
| partial information on the open case (Section 7) | [heuristic], marked there | - |

---

# 3. Proof of Theorem 2

C, c_1, ... denote constants that depend only on C_0; further dependence is indicated. nu is AD-regular with unbounded support E; Omega is the complement of E; dist = d(z) = dist(z,E); C = C_nu, u = u_nu - lambda as in (1.1). C and u are smooth on Omega, dbar C = 0 and dbar u = -C' there.

## 3.0. Elementary facts
(3.0) area{ z in B(x,r) : d(z) < tau r } <= C tau r^2 for all x, r > 0, 0 < tau <= 1 (cover E by discs of radius tau r).

(3.1) |u| <= C on Omega. *Proof.* Let x in E, r > 0, sigma = nu|_{B(x,4r)}, u = K*sigma + g on B(x,2r). The first derivatives of g are at most C/r on B(x,r). Let 0 <= phi_0 <= 1 be smooth, phi_0 = 1 on B(x,r/2), supp phi_0 in B(x,r), |grad phi_0| <= 4/r. By the coefficient of t^2 in (1.1) and [K2, (3.2), Lemma 3.2(i)], int g phi_0 dnu = -(1/2) iint K(y-y')(phi_0(y)-phi_0(y')) dsigma dsigma, which is at most Cr in modulus. So |g| <= C on B(x,r). For z in Omega let x in E be a nearest point and r = 2d(z). Then |K*sigma(z)| <= nu(B(x,4r))/d(z) <= C. QED

(3.2) If z, z' in Omega, |z-z'| <= r and d(z), d(z') >= eta r, then |C(z)-C(z')| <= C(eta), because the difference is at most int |z-z'| |z-w|^{-1}|z'-w|^{-1} dnu(w).

By (3.0) every disc B(x,sigma), x in E, contains a point z_{x,sigma} with d(z_{x,sigma}) >= c_1 sigma. Put **V(x,sigma) = C(z_{x,sigma})**. By (3.2) another choice changes V(x,sigma) by at most C, and |V(x,sigma)-V(x',sigma')| <= C(M) if |x-x'| <= M sigma and sigma <= sigma' <= M sigma. Joining z to a point z_{x,sigma} by the points z_{y,2^k d(z)}, y in E nearest to z, we get

(3.3) |C(z)-V(x,sigma)| <= C(1+log^+(sigma/d(z))) for z in Omega ∩ B(x,2 sigma), x in E. In the same way |V(x,sigma)| <= C_U(1+log^+(1/sigma)) for x in E ∩ U, sigma <= 1, U bounded.

By (3.0), (3.3): int_{B(x,r)} e^{tau|C-V(x,r)|} dA <= Cr^2 for 0 <= tau <= tau_0, tau_0 = tau_0(C_0) > 0.

**Lemma 3.1.** There is t_1 > 0 such that t gamma(t) converges for |t| < t_1, and for these t the form
    lambda_t = e^{tC} d(conj z) - t(u-gamma(t))e^{tC} dz
has coefficients in L^4_loc and is closed in the sense of distributions. So lambda_t = dPhi_t with a continuous function Phi_t in W^{1,4}_loc(C).

*Proof.* Let |t| < tau_0/4. Then e^{tC} is in L^4_loc and depends analytically on t. Fix phi in C_c^infinity, phi >= 0, int phi dnu > 0. A(t) = -int e^{tC} dbar phi dA and B(t) = -int( t u e^{tC} dbar phi + e^{tC} d phi )dA are analytic near 0, and A(t) = pi t int phi dnu + O(t^2). By (1.1), B(t) = t gamma(t)A(t) as formal power series. So t gamma(t) = B(t)/A(t) converges near 0, and then (1.1) holds for small t as an identity of distributions. A form a d(conj z) + b dz is closed iff d a - dbar b = 0; for lambda_t this is (1.1). The rest is the Poincare lemma and Sobolev's embedding (4 > 2). QED

## 3.1. Tame circles

**Lemma 3.2.** Let n >= 1 and kappa = 1/(32n). There is a constant K = K(n,C_0) such that for all x in E and sigma > 0 the set of the r in [sigma,1.4 sigma] with the following two properties has measure at least 0.3 sigma.
(T1) If y in E, 0 < rho <= sigma and dist(y, bd B(x,r)) <= 2 rho, then |V(y,rho)-V(x,sigma)| <= K + kappa log(sigma/rho).
(T2) int_{bd B(x,r)} (sigma/d(z))^{1/2} |dz| <= K sigma.

*Consequence.* If (T1), (T2) hold, then for z in bd B(x,r) \ E
(3.4) |C(z)-V(x,sigma)| <= K' + kappa log^+(sigma/d(z)),     (3.5) int_{bd B(x,r)} e^{2n|C-V(x,sigma)|}|dz| <= K'' sigma,
with K', K'' depending on n, C_0. For (3.4) let y in E be nearest to z and use (T1) with rho = d(z) if d(z) < sigma, and |C(z)-V(y,rho)| <= C; if d(z) >= sigma use (3.3). For (3.5) note 2n kappa <= 1/2.

*Proof of Lemma 3.2.* Let D = union of D_k, k in Z, be a system of dyadic cubes of the metric space E [HK12, Theorem 2.2], delta = 1/100, s_k = delta^k: D_k is a partition of E, each cube of D_{k+1} lies in one cube of D_k, and each Q in D_k has a centre z_Q in E with E∩B(z_Q,a s_k) ⊂ Q ⊂ B(z_Q,A s_k). By [K2, Lemma 5.1], nu{ y in Q : dist(y,E\Q) <= tau s_k } <= C tau^{eta_0} nu(Q).

*Averages of C on E.* For eta > 0 let c_eta(w) = conj(w)/max(|w|,eta)^2 and C^eta(z) = int[ c_eta(z-w)+1_{|w|>1}/w ]dnu(w). c_eta is odd, |c_eta(w)| <= 1/|w|, its derivatives are at most C/|w|^2, C^eta is continuous, and C^eta(z) = C(z) if d(z) >= eta. For Q in D_k with s_k >= eta/c_1 let f_Q = nu(Q)^{-1} int_Q C^eta dnu. We claim
(3.6) |f_Q - V(y,s_k)| <= C for y in Q.
Let z = z_{y,s_k}. Then V(y,s_k) = C^eta(z), and f_Q - C^eta(z) is the mean over y' in Q of
    int_Q c_eta(y'-w)dnu(w) - int_{B(y',A_2 s_k) u Q} c_eta(z-w)dnu(w) + int_{B(y',A_2s_k)\Q} c_eta(y'-w)dnu(w) + int_{outside B(y',A_2s_k) u Q}[c_eta(y'-w)-c_eta(z-w)]dnu(w).
The mean of the first term is 0 because c_eta is odd. The second is at most C because d(z) >= c_1 s_k. The fourth is at most C int_{|w-y'|>=A_2s_k} s_k|y'-w|^{-2}dnu <= C (A_2 = 4A). The third is at most C(1+log^+(s_k/dist(y',E\Q))), whose mean over Q is at most C by the small boundary property. This proves (3.6).

*Azuma's inequality.* Given x, sigma let k_0 be the largest integer with s_{k_0} >= sigma. At most C cubes Q_0 of D_{k_0} meet B(x,4 sigma), and |V(z_{Q_0},s_{k_0})-V(x,sigma)| <= C for them. On the probability space (Q_0, nu/nu(Q_0)) the functions y -> f_{Q_k(y)}, y in Q_k(y) in D_k, k_0 <= k, s_k >= eta/c_1, form a martingale, whose increments are at most C_4 by (3.6). Let kappa_1 = kappa/2, m = k-k_0. By the Azuma-Hoeffding inequality, applied to real and imaginary parts, the measure of { |f_{Q_k(y)}-f_{Q_0}| >= K_1 + kappa_1 m } is at most
4 exp( -(K_1+kappa_1m)^2/(4mC_4^2) ) nu(Q_0) <= 4 exp( -K_1kappa_1/(2C_4^2) - kappa_1^2m/(4C_4^2) ) nu(Q_0). The sum over m >= 1 is at most eps(K_1) nu(Q_0) with eps(K_1) -> 0 as K_1 -> infinity (n fixed).
Call a cube Q ⊂ Q_0 of generation k > k_0 *bad* if |V(z_Q,s_k)-V(z_{Q_0},s_{k_0})| >= K_1 + kappa_1(k-k_0) + C_5. If C_5 is large, then by (3.6) every point of a bad cube of generation k lies in the exceptional set above, for every eta <= c_1 s_k. Letting eta -> 0 we see that the union of all bad cubes in Q_0 has measure at most eps(K_1)nu(Q_0). Let Q* run through the maximal bad cubes, s(Q*) = s_k for Q* in D_k; they are disjoint, so sum s(Q*) <= C eps(K_1) sigma.

*Choice of r.* The set of r for which bd B(x,r) meets B(z_{Q*},(A+2)s(Q*)) for some Q* has measure at most C sum s(Q*) <= C eps(K_1)sigma <= 0.05 sigma if K_1 = K_1(n,C_0) is large. By (3.0) the integral of (sigma/d)^{1/2} over B(x,1.4 sigma) is at most C sigma^2; so (T2) fails only on a set of r of measure at most 0.05 sigma if K is large. Let r be outside these two sets, and let y, rho be as in (T1). Then |x-y| <= 3.4 sigma. Let s_{k+1} < rho <= s_k; k >= k_0. If k = k_0, then |V(y,rho)-V(x,sigma)| <= C. Let k > k_0 and Q = Q_k(y) ⊂ Q_0. If Q were contained in a maximal bad cube Q*, then dist(z_{Q*}, bd B(x,r)) <= A s(Q*)+2 rho <= (A+2)s(Q*), which is excluded. So Q is not bad, and |V(y,rho)-V(x,sigma)| <= K_1+kappa_1(k-k_0)+C. Since k-k_0 <= C+log(sigma/rho), (T1) follows. QED

## 3.2. Admissible curves; gamma is meromorphic

Fix n and a countable set T_0 of numbers t with 0 < |t| < t_1 which has an accumulation point t_* with |t_*| < t_1. A circle bd B(x,r), x in E, is *admissible of scale sigma* if r in [sigma,1.4 sigma] satisfies (T1), (T2), if H^1(E∩bd B(x,r)) = 0, and if for every t in T_0 the function Phi_t is absolutely continuous on bd B(x,r) with derivative given by lambda_t. For given x, sigma almost every r with (T1), (T2) has these properties (E has sigma-finite length; Sobolev functions are absolutely continuous on almost every circle about x, with the right derivative). So the admissible r have measure at least 0.3 sigma.
An *admissible closed curve* is a closed curve made of finitely many arcs of admissible circles and finitely many segments contained in Omega. An *admissible region* is a bounded open set whose boundary consists of finitely many such arcs and segments. Admissible circles may cross E.
By (3.5), e^{sC} is integrable on admissible curves for |s| <= 2n, and integrals of e^{sC} times bounded functions are analytic in s, |s| < 2n.

**Lemma 3.3.** (a) gamma extends to a meromorphic function in the plane. (b) If b is an admissible closed curve (for the number n), then int_b lambda_t = 0 for all t with |t| < 2n that are not poles of gamma.

*Proof.* (b) for t in T_0: lambda_t = dPhi_t along the arcs and along the segments (in Omega, Phi_t is smooth). (a) Let G be an admissible circle bd B(x,r), P(t) = int_G e^{tC}dz, Q(t) = int_G( t u e^{tC}dz - e^{tC}d(conj z) ). Both are analytic for |t| < 2n, and t gamma(t)P(t) = Q(t) for t in T_0 by (b), hence for |t| < t_1. Moreover P(0) = 0 and P'(0) = int_G C dz = 2 pi i nu(B(x,r)), which is not 0: use int_G dz/(z-w) = 2 pi i or 0 according to w in B(x,r) or not; Fubini's theorem is justified by int_{B(x,2 sigma)}dnu(w)/|z-w| <= C(1+log^+(sigma/d(z))) and (T2). So P is not identically 0, and gamma = Q/(tP) is meromorphic for |t| < 2n. Here n is arbitrary. (b) for all t: the integral is a meromorphic function of t in |t| < 2n which vanishes on T_0. QED

In the rest of Section 3, gamma denotes the meromorphic extension, and lambda_t is defined by the same formula for all t that are not poles. On Omega one has for all these t

(3.7) d lambda_t = 0,     dz ^ lambda_t = e^{tC} dz ^ d(conj z),
because d(e^{tC}) ^ d(conj z) = tC'e^{tC}dz ^ d(conj z) and d( t(u-gamma)e^{tC} ) ^ dz = t (dbar u) e^{tC} d(conj z) ^ dz = tC'e^{tC}dz ^ d(conj z).

## 3.3. Small cells

Let U be an admissible region. Let sigma > 0 be small (depending on U). Choose a maximal sigma-separated set {x_1,...,x_M} in E ∩ closure(U), and one after the other admissible circles bd B_i, B_i = B(x_i,r_i), of scale sigma, sigma < r_i <= 1.4 sigma, such that all these circles and bd U have only finitely many points in common. Then M <= C_U/sigma, the B_i cover E∩closure(U), and they do not meet the segments in bd U (these have positive distance from E). Put
    R_i = (U∩B_i) \ (closure B_1 u ... u closure B_{i-1}),     W = U \ (closure B_1 u ... u closure B_M).
The closure of W does not meet E. U is, up to finitely many arcs, the disjoint union of W and of the R_i. Every arc in the boundaries of these sets that is not in bd U separates two of them. So if a 1-form w = a dz + b d(conj z) has integrable coefficients on all these arcs and is smooth and closed on U ∩ Omega (up to the boundary near closure(W)), then

(3.8) int_{bd U} w = sum_i int_{bd R_i} w.

The boundary of R_i is a sum of finitely many closed admissible curves b, whose arcs lie on the at most C circles bd B_l with |x_l-x_i| <= 2.8 sigma and on bd U; its total length is at most C_U sigma. Let V_i = V(x_i,sigma). We claim

(3.9) int_{bd R_i} |e^{sC}||dz| <= C'_U sigma^{3/4} e^{Re(sV_i)} for |s| <= 2n, with C'_U independent of sigma (small), i and s.
For arcs on bd B_l this follows from (3.5) and |V(x_l,sigma)-V_i| <= C. Let S be one of the finitely many admissible circles which contain arcs of bd U, x_S its centre, sigma_S its scale, V_S = V(x_S,sigma_S), and let S meet closure(B_i). Then dist(x_i,S) <= 2 sigma, and (T1) for S with y = x_i, rho = sigma gives |V_i-V_S| <= K+kappa log(sigma_S/sigma). Together with (3.4) for S, and d(z) <= 1.4 sigma on closure(B_i), we get |C(z)-V_i| <= C + 2 kappa log(2 sigma_S/d(z)) for z in S∩closure(B_i). So |e^{s(C-V_i)}| <= C(2 sigma_S/d)^{4n kappa} = C(2 sigma_S/d)^{1/8} there. The length of S∩closure(B_i) is at most C sigma, so by Hölder's inequality and (T2) for S its contribution is at most C_U sigma^{3/4}( int_S (2 sigma_S/d)^{1/2}|dz| )^{1/4} e^{Re(sV_i)}. This proves (3.9).

## 3.4. All holomorphic moments vanish at a pole

Let N be a pole of gamma of order m. N is not 0. Let rho = lim (t-N)^m gamma(t), t -> N; rho is not 0. Put F = e^{NC} and fix an integer n >= |N|+2.

**Proposition 3.4.** int_b z^k F dz = 0 for every admissible closed curve b and k = 0,1,2,...

*Proof.* k = 0: multiply int_b lambda_t = 0 by (t-N)^m and let t -> N. The limit is N rho int_b F dz = 0.
Let k >= 1 and suppose that the claim is true for k-1. Let U be an admissible region, and let the B_i be as in 3.3. Because of the claim for k-1 there is a function G on (closure(U)∩Omega) u bd U u bd B_1 u ... u bd B_M with G(q)-G(p) = int_p^q z^{k-1}F dz along the arcs of the circles, along the segments of bd U and along curves in closure(U)∩Omega (a curve in Omega may be replaced by a polygonal one). (G is determined up to a constant on each path component.) For s in the disc |s| < |N|+1, s and s+N not poles of gamma, let
    w_s = G lambda_s - (z^k/k) lambda_{s+N}.
By (3.7), d w_s = z^{k-1}e^{NC}dz ^ lambda_s - z^{k-1}dz ^ lambda_{s+N} = 0 on U∩Omega. So (3.8) holds for w_s. Let b be one of the closed curves of bd R_i and p a point of b. By Lemma 3.3(b)
    int_b w_s = int_b (G-G(p))lambda_s - (1/k) int_b (z^k-p^k)lambda_{s+N}.
By (3.9), |G-G(p)| <= C int_b |F||dz| <= C sigma^{3/4}e^{Re(NV_i)} on b; also |z^k-p^k| <= C sigma. As u is bounded, |lambda_s| <= C_s|e^{sC}||dz|. So by (3.9) again, with constants depending on U, s, k, N,
    sum over b in bd R_i of |int_b w_s| <= C_s sigma^{3/2} e^{Re((s+N)V_i)} <= C_s sigma^{3/2} e^{|s+N||V_i|}.
By (3.3), |V_i| <= C_U(1+log(1/sigma)). If |s+N| C_U <= 1/4, the sum over the at most C_U/sigma cells is at most C_s sigma^{3/2-1/4-1}, which tends to 0 with sigma. Hence
    D(s) := int_{bd U} G lambda_s - (1/k) int_{bd U} z^k lambda_{s+N} = 0
for these s. (G on bd U does not depend on sigma, up to a constant on every component of bd U, which does not matter by Lemma 3.3(b).) D is meromorphic for |s| < |N|+1, and it vanishes in a punctured neighbourhood of -N; so D = 0 identically.
Now let s -> 0 and multiply by s^m. gamma is regular at 0, so lambda_s -> d(conj z), while s^m lambda_{s+N} -> N rho F dz in L^1(bd U). So (N rho/k) int_{bd U} z^kF dz = 0. This is the claim for boundaries of admissible regions. A general admissible closed curve b is a finite union of arcs and segments; it decomposes the plane into finitely many regions, the bounded ones are admissible, and int_b is the sum of the integrals over their boundaries multiplied by the winding numbers of b. QED

## 3.5. End of the proof of Theorem 2

Let N, F be as in 3.4. *F extends to an entire function.* Let x_0 in E, let bd B(x_0,r_0) be an admissible circle, U = B(x_0,r_0), and z_1 in U∩Omega. Use the decomposition of 3.3 with sigma < d(z_1)/10. Then z_1 lies in W, and by Cauchy's formula int_{bd W} F(zeta)(zeta-z_1)^{-1}dzeta = 2 pi i F(z_1). On a closed curve b in bd R_i the function (zeta-z_1)^{-1} is a uniform limit of polynomials, because b lies in the disc B(x_i,5 sigma), whose closure does not contain z_1. So int_b F(zeta)(zeta-z_1)^{-1}dzeta = 0 by Proposition 3.4. As in (3.8),
    F(z_1) = (1/2 pi i) int_{bd B(x_0,r_0)} F(zeta)(zeta-z_1)^{-1} dzeta.
The right side is holomorphic in B(x_0,r_0). Since r_0 can be taken arbitrarily large, e^{NC} = F* on Omega with an entire function F*.

*Structure of nu.* Let Z be the set of zeros of F*. It is closed and discrete, and contained in E. Let D be a disc whose closure does not meet Z, and L a holomorphic logarithm of F* on D. On D∩Omega, NC = L + 2 pi i q with an integer valued function q in L^2(D). As dbar C = pi nu, dbar q = (N/(2i)) nu on D. Write N = |N|e^{i beta}. Since q is real, d q/dx = |N| sin(beta) nu and d q/dy = -|N| cos(beta) nu. So the derivative of q in the direction (cos beta, sin beta) vanishes, and q is a non-increasing function of y cos beta - x sin beta, with derivative -|N| nu. It has integer values, so it is a step function, and
    nu|_D = sum_j (m_j/|N|) H^1|_{D∩L_j},  m_j in {1,2,...}, L_j distinct lines of direction e^{i beta}; finitely many of them meet any smaller concentric disc.
Hence every point of E \ Z has a neighbourhood in which E is a segment. nu is reflectionless and has constant h by the coefficients of t^2 and t^3 in (1.1). By [K2, Theorem D] (supports which are C^1 arcs off a closed discrete set), nu = D H^1|_L. QED

*The function gamma of a line.* Let nu = D H^1|_R. Then C = -+ i pi D and u = -+ i pi D for +-Im z > 0 ([K2], proof of Theorem B(b)). With s = pi D t: dbar e^{tC} = (i/2)(e^{-is}-e^{is})nu/D = sin(s) nu/D, d e^{tC} = -sin(s) nu/D, dbar(tue^{tC}) = s cos(s) nu/D. So (1.1) holds with t gamma(t) = s cot s - 1. If L has the direction e^{i alpha}, substitute z = e^{i alpha}z', C = e^{-i alpha}C', u = e^{-3i alpha}u', dbar = e^{i alpha}dbar', d = e^{-i alpha}d', t = e^{i alpha}t'; this gives t gamma(t) = e^{-2i alpha}(s cot s - 1), s = pi D e^{-i alpha}t. The poles are the numbers t = k e^{i alpha}/D, k = +-1, +-2, ....

*Remark (where AD-regularity is used).* The lower bound for nu is used in (3.0), (3.1) and for the number C_U/sigma of cells. For a periodic row of equal point masses, C = pi cot(pi z), the closed curves in Omega see the same poles, but e^{NC} has essential singularities; the cells at a point mass do not become small. For the area measure of a disc all densities are constant, with gamma = 0: there is no pole.

---

# 4. Proof of Theorem 1

mu is AD-regular with support E, T_K is bounded on L^2(mu). We use the set-up of [K2, Section 5] and keep its notation, except that the index of the finitely many dyadic families is written D^tau (t is now the exponent). In particular: the families D^tau_k, k >= k_E, with constants a, A, delta = 1/100, s_k = delta^k and the small boundary property [K2, Lemma 5.1]; for R in D^tau_k and k <= n the set P(R) of atoms P (cubes of generation n in R), with mass m_P and centre z_P; the functions u(P), v(P); the averages U_Q, V_Q; the mean E and the conditional expectations E_i; V(R) = E|v|^2, sigma^2(R) = E|u|^2 <= C ([K2, (5.2)]).
All quantities depend on n and R. M >= 3 is a fixed integer; C_M depends on C_0, C_1, M. Polynomials in t are taken modulo t^{M+1}; [f]_m is the coefficient of t^m.

## 4.0. Dual numbers and divided differences
Let 𝔻 = C + jC, j^2 = 0, |a+jb| = |a|+|b|; then |xy| <= |x||y|. For w in C, w not 0, put **k(w) = c(w)+jK(w)**. As (w - j conj w)(1/w + j conj w/w^2) = 1,
    k(w) = 1/(w - j conj w),   |k(w)| = 2/|w|,   k(p-a)-k(p-b) = ((a-b) - j conj(a-b)) k(p-a)k(p-b).   (4.1)
For a finite set S of points and a 𝔻-valued function f on S let f[S] = sum_{p in S} f(p) prod_{q in S\{p}} k(p-q) (divided difference). From (4.1), for a, b in S, a not b,
    f[S] = k(a-b)( f[S\{b}] - f[S\{a}] ).   (4.2)
So f[S] = 0 if f is constant and |S| >= 2, and
    |f[S]| <= (2/diam S)( |f[S\{a}]|+|f[S\{b}]| ) if |a-b| = diam S.   (4.3)
Partial fractions: prod_{p in S} k(z-p) = sum_{p in S} k(z-p) prod_{q in S\{p}} k(p-q).   (4.4)
Let D = dbar + j d. As dbar c = pi delta_0 and dbar K + d c = 0, D k(.-p) = pi delta_p.

## 4.1. Means of products
For P in P(R) and Q in D^tau, Q ⊂ R, put
    e_P(t) = prod_{P' in P(R), P' not P} (1+t m_{P'}k(z_P-z_{P'})),    e_Q(t) = mu(Q)^{-1} sum_{P⊂Q} m_P e_P(t),
    log e_Q(t) = sum_{m=1}^M t^m ( lambda_Q^{(m)} + j chi_Q^{(m)} )    (the constant term of e_Q is 1).
[e_P]_1 = v(P)+ju(P), so lambda_Q^{(1)} = V_Q and chi_Q^{(1)} = U_Q. (chi_Q^{(2)} is the number h_Q of [K2].) The numbers of order m do not depend on M >= m.

Let Q have generation i. For P ⊂ Q let d(P) = min( s_i, min{ |z_P-z_{P'}| : P' ⊂ R\Q } ) and l(P) = 1+log(s_i/d(P)). As in [K2, proof of Lemma 5.2], d(P) >= c s_n and mu(Q)^{-1} sum_{P⊂Q} m_Pl(P)^p <= C_p for all p.

**Lemma 4.1.** Let f be a 𝔻-valued function on the atoms of Q, theta > 0, q >= 0, |f(P)| <= theta l(P)^q, and |f(P)-f(P')| <= theta l(P)^q |z_P-z_{P'}|/d(P) if |z_P-z_{P'}| <= d(P)/2. Then for m = 1,...,M
    sum_S ( prod_{P in S} m_P ) |f[S]| <= C_{M,q} theta mu(Q),   S over the sets of m+1 atoms of Q (f[S] is formed with the centres).
Consequently, if e_P^Q(t) is the product over the P' ⊂ Q, P' not P, only, then | sum_{P⊂Q} m_P f(P)[e_P^Q]_m | <= C_{M,q} theta mu(Q).

*Proof.* The second statement follows from the first, since sum_P m_Pf(P)[e^Q_P]_m = sum_S (prod m_P) f[S]. Let L(S) = 1+log(4A s_i/diam S) >= 1. We prove by induction on m that sum_S (prod m_P)|f[S]|L(S)^p <= C theta mu(Q) for every p >= 0. We use: sum_{|z_{P'}-z|<=r}m_{P'} <= Cr for r >= a s_n, and that different centres have distance >= a s_n.
m = 1: S = {P,P'}, w = z_P-z_{P'}, |f[S]| = 2|f(P)-f(P')|/|w|. If |w| <= d(P)/2, this is at most 2 theta l(P)^q/d(P), and the sum of m_{P'}L(S)^p over these P' is at most C d(P)l(P)^p. If |w| exceeds d(P)/2 and d(P')/2, then |f[S]| <= 2 theta(l(P)^q+l(P')^q)/|w|, and the sum of m_{P'}L(S)^p/|w| over d(P)/2 <= |w| <= 2A s_i is at most C l(P)^{p+1}. So by symmetry the whole sum is at most C theta sum_P m_P l(P)^{p+q+1} <= C theta mu(Q).
m -> m+1: let S have m+2 elements and let P_a, P_b in S realize diam S. By (4.3) the sum for m+1 is at most C sum_{S'} (prod m_P)|f[S']| sum_{b in S'} sum_a m_a L^p/|z_a-z_b|, where S' has m+1 elements and a runs through atoms with diam S' <= |z_a-z_b| <= 2A s_i, L = 1+log(4A s_i/|z_a-z_b|). The inner sum is at most C L(S')^{p+1}. QED

**Lemma 4.2.** |lambda_Q^{(m)}|+|chi_Q^{(m)}| <= C_m for 2 <= m <= M and all Q ⊂ R.

*Proof.* Let W_Q = V_Q+jU_Q. For P ⊂ Q write e_P = e_P^Q e_P^ext, the second product over P' ⊂ R\Q. With w^ext(P) = sum_{P'⊂R\Q} m_{P'}k(z_P-z_{P'}) and p_r(P) = sum_{P'⊂R\Q}(m_{P'}k(z_P-z_{P'}))^r,
    e_P^ext e^{-tW_Q} = exp( t(w^ext(P)-W_Q) + sum_{r=2}^M (-1)^{r-1}t^rp_r(P)/r ) =: sum_m t^m f_m(P).
By [K2, (5.1), (5.3)]: |p_r| <= C (use m_{P'} <= C|z_P-z_{P'}|); |w^ext(P)-w^ext(P')| <= C(l(P)+l(P')), and w^ext(P), p_r(P) change by at most C|z_P-z_{P'}|/d(P) if |z_P-z_{P'}| <= d(P)/2. The mean of w^ext over Q is W_Q, because k is odd. So |w^ext-W_Q| <= C l, and f_m satisfies the hypotheses of Lemma 4.1 with theta = C_m, q = m. Now
    [e_Qe^{-tW_Q}]_m = mu(Q)^{-1} sum_{m_1+m_2=m} sum_{P⊂Q} m_P f_{m_2}(P)[e_P^Q]_{m_1}
is bounded by Lemma 4.1 (and, for m_1 = 0, by the bound for f_m). For m = 1 it is 0. Taking the logarithm we get the lemma. QED

## 4.2. The drift
For P ⊂ R and k <= i <= n let Q_i(P) be the cube of generation i that contains P, and for i > k let
    a_m = lambda^{(m)}_{Q_i(P)}-lambda^{(m)}_{Q_{i-1}(P)},   b_m = chi^{(m)}_{Q_i(P)}-chi^{(m)}_{Q_{i-1}(P)}   (functions on P(R), depending on i).
|a_m|+|b_m| <= C_M for m <= M, by Lemma 4.2 and [K2, Lemma 5.2(b)] (m = 1). Let A_m = sum_{i=k+1}^n E|a_m|^2, B_m = sum_{i=k+1}^n E|b_m|^2.

**Lemma 4.3.** A_m <= C_M(1+V(R)) and B_m <= C_M(1+V(R))^{1-2^{1-m}} for m = 1,...,M.

*Proof.* A_1 = V(R), B_1 = sigma^2(R) <= C [K2, Lemma 5.3]. mu(Q)e_Q is additive, so E_{i-1} exp( sum_m t^m(a_m+jb_m) ) = 1. The coefficient of t^m gives
    E_{i-1}a_m = -E_{i-1} F_m(a_1,...,a_{m-1}),    E_{i-1}b_m = -E_{i-1} sum_{m'<m} b_{m'}G_{m,m'}(a_1,...,a_{m-1}),
where all monomials of the polynomial F_m have degree >= 2 and the polynomials G_{m,m'} have no constant term. So |E_{i-1}a_m| <= C_M sum_{m',m''<m}E_{i-1}|a_{m'}a_{m''}| and |E_{i-1}b_m| <= C_M sum_{m',m''<m}E_{i-1}|b_{m'}a_{m''}|.
Let g_i be a bounded adapted sequence, g_i-g_{i-1} = N_i+d_i, d_i = E_{i-1}(g_i-g_{i-1}). Then E|g_i|^2 = E|g_{i-1}+d_i|^2+E|N_i|^2 >= E|g_{i-1}|^2-C E|d_i|+E|N_i|^2; hence sum_iE|g_i-g_{i-1}|^2 <= C(1+sum_iE|d_i|). For 2 <= m <= M this gives, with the Cauchy-Schwarz inequality,
    A_m <= C_M(1+sum_{m',m''<m}(A_{m'}A_{m''})^{1/2}),   B_m <= C_M(1+sum_{m',m''<m}(B_{m'}A_{m''})^{1/2}),
and the lemma follows by induction: (1/2)(1-2^{1-m'})+1/2 = 1-2^{-m'} <= 1-2^{1-m} for m' <= m-1. QED

## 4.3. The law (1.1) in terms of divided differences

We say that nu satisfies (1.1)_M if there are lambda and gamma_1,...,gamma_{M-1} such that the coefficients of t^2,...,t^{M+1} in (1.1) agree. In terms of D and W = C+ju,
    D(e^{tW}) = dbar(e^{tC}) + j[ dbar(tue^{tC})+d(e^{tC}) ].
So (1.1)_M says: the j-part of D(e^{tW}) is chi(t) times its part without j, modulo t^{M+2}, chi(t) = t gamma(t) = gamma_1t^2+...+gamma_{M-1}t^M.

**Lemma 4.4.** Let sigma be a finite measure with sigma(B(z,r)) <= C r for all z, r, supported in an AD-regular set, let f+jg be smooth on a disc B with dbar f = 0, dbar g + d f = 0, and let W = k*sigma+f+jg on B. For phi in C_c^infinity(B) put psi = phi e^{t(f+jg)}. Then, coefficient by coefficient in t,
    < D(e^{tW}), phi > = pi t sum_{m>=0} t^m/(m+1)! int psi[z_0,...,z_m] dsigma(z_0)...dsigma(z_m).
*Proof.* Let W_1 = k*sigma. By (3.0)-type area estimates int dsigma(w)/|z-w| is in L^p_loc for all p < infinity, so Fubini's theorem gives -int W_1^m D psi dA = int [ -int prod_{p=1}^m k(z-z_p) D psi(z) dA(z) ] dsigma^m. For distinct points the inner integral is, by (4.4) and Dk(.-p) = pi delta_p, equal to pi psi[z_1,...,z_m]; sigma has no atoms. D is a derivation and D(f+jg) = 0, so -int e^{tW}D phi dA = -int e^{tW_1}D psi dA. Expand e^{tW_1}; the term m = 0 is -int D psi dA = 0. QED

(4.5) *Integrability.* Let sigma be as in Lemma 4.4, or let sigma be a sum of point masses m_P at points z_P with m_P <= C|z_P-z_{P'}| for P' not P and with sigma(B(z,r)) <= C r for r >= min|z_P-z_{P'}|; supp sigma ⊂ B(0,rho). Let psi be Lipschitz with values in 𝔻, and p = 1+1/(2M). Then for m <= M the integral of |psi[z_0,...,z_m]|^p over the (m+1)-tuples of distinct points with respect to sigma^{m+1} is at most C(rho,M,||psi||_Lip).
*Proof.* By (4.3), as in the proof of Lemma 4.1: if I_m(b) is the integral of |psi[S]|^p(diam S)^{-b}, then I_{m+1}(b) <= C I_m(b+p-1), because int_{|w-z|>=r}|w-z|^{-p-b}dsigma(w) <= C r^{1-p-b}; and I_1(b) <= C for b < 1, since |psi[z_0,z_1]| <= 2||psi||_Lip. Start with b = 0; b stays below M(p-1) = 1/2. QED

## 4.4. The compactness lemma
Let eps_0 = eps_0(C_0) be the number of [K2, Corollary 5.6]. Hypothesis
**(H_M)**: *for every nu in W(mu) that satisfies (1.1)_M there is a line L with sup{ dist(y,L) : y in supp nu, |y| <= 2 } < eps_0.*

**Lemma 4.5.** Assume (H_M). There are an integer A_1 and eta > 0 such that the following holds. Let k >= k_E, k+A_1 <= j_0 <= n-A_1, and let x in E be such that no line L satisfies dist(y,L) <= eps_0s_{j_0} for all y in E∩B(x,2s_{j_0}). Then there are tau and Q in D^tau, x in Q, of a generation j' in [j_0-A_1,j_0], with
    sum over the cubes Q' ⊂ Q of D^tau of generations j'+1,...,j_0+A_1 of sum_{m=1}^M |chi^{(m)}_{Q'}-chi^{(m)}_{Q'^}|^2 >= eta;
Q'^ is the parent of Q', and chi^{(m)} is computed with the atoms of generation n in the cube R' of D^tau_k that contains x.

*Proof.* The proof is that of [K2, Lemma 5.7]; we repeat the set-up and give the new parts in full.
Suppose the lemma is false. Then for every large i there are k_i, n_i, j_i, x_i as in the lemma with A_1 = i such that all the sums are smaller than i^{-6}. By property 5.1(iii) of the dyadic families there are a_i >= i-C, tau_i and Q_i in D^{tau_i} of generation j_i' >= j_i-i with E∩B(x_i,s_{j_i-a_i}) ⊂ Q_i. We may assume that tau_i = tau is constant. Let R_i' be the cube of generation k_i that contains Q_i. We use the coordinates (z-x_i)/s_{j_i} and divide masses by s_{j_i}; this changes neither e_P nor lambda^{(m)}, chi^{(m)}. Let mu_i be the scaled measure mu and mu_i^at the atomic measure sum over P(R_i') of m_P delta_{z_P}. The atoms have scaled diameters <= C delta^{n_i-j_i} -> 0, every point of E at scaled distance < delta^{-a_i} from 0 belongs to R_i', and s_{j_i}/diam E -> 0. For a subsequence mu_i and mu_i^at converge weakly to some nu in W(mu). For every line L there is y_i in supp mu_i, |y_i| <= 2, dist(y_i,L) > eps_0; so supp nu contains a point y with |y| <= 2, dist(y,L) >= eps_0. *We show that nu satisfies (1.1)_M. This contradicts (H_M).*

Let Q_i^* in D^tau_{j_i} be the cube that contains x_i, V_i = V_{Q_i^*}, U_i = U_{Q_i}. For Q' ⊂ Q_i of generation at most j_i+i,
(4.6) |chi^{(m)}_{Q'}-chi^{(m)}_{Q_i}| <= 2i^{-2} (at most 2i increments, each at most i^{-3}), m = 1,...,M.
By Lemma 4.2 we may assume chi^{(m)}_{Q_i} -> chi^{(m)}_* for 2 <= m <= M; put chi_*(t) = sum_{m=2}^M chi_*^{(m)}t^m. Fix r_0 >= 2 and phi in C_c^infinity(B(0,r_0)), and let
    S_i(phi) = sum_P m_P phi(z_P) e_P(t) e^{-tV_i-jtU_i}    (scaled masses and centres).

*Claim 1. (j-part of S_i(phi)) - chi_*(t) (part of S_i(phi) without j) -> 0, coefficient by coefficient (modulo t^{M+1}).* Fix an integer g >= 0. For large i the cubes Q' of D^tau of generation j_i+g that meet B(0,r_0+1) are contained in Q_i, and |V_{Q'}-V_i| <= C_phi(1+g) by [K2, Lemma 5.2(d)]. Write phi(z_P) = phi(z_{Q'})+psi(P) for P ⊂ Q'. First,
    sum_{P⊂Q'} m_Pe_P e^{-tV_i-jtU_i} = mu(Q') exp( t(V_{Q'}-V_i)+sum_{m>=2}t^m lambda_{Q'}^{(m)} ) ( 1 + j[ t(U_{Q'}-U_i)+sum_{m>=2}t^m chi_{Q'}^{(m)} ] ),
and by (4.6) the bracket [...] tends to chi_*(t) as i -> infinity. So the claim holds for the contribution of the terms phi(z_{Q'}). Secondly, with f_m as in the proof of Lemma 4.2 for the cube Q',
    sum_{P⊂Q'} m_P psi(P)e_P e^{-tV_i-jtU_i} = e^{t(V_{Q'}-V_i)+jt(U_{Q'}-U_i)} sum_{P⊂Q'} m_P psi(P) ( sum_m t^mf_m(P) ) e_P^{Q'}(t).
Here |psi| <= C_phi delta^g and |psi(P)-psi(P')| <= C_phi|z_P-z_{P'}| <= C_phi delta^g|z_P-z_{P'}|/d(P), because d(P) <= delta^g in scaled units. So the functions psi f_m satisfy the hypotheses of Lemma 4.1 with theta = C_phi delta^g and exponent m, and the coefficients of this sum are at most C_phi(1+g)^M delta^g mu(Q'). Summing over Q' (total mass <= C_phi) we get limsup_i |(j-part) - chi_*(t)(part without j)| <= C_phi(1+g)^M delta^g in every coefficient; S_i(phi) does not depend on g, so letting g -> infinity we get Claim 1.

*Claim 2. Let rho > 4r_0 with nu(bd B(0,rho)) = 0 and sigma = nu|_{B(0,rho)}. For a subsequence there are smooth f, g on B(0,rho/2) with dbar f = 0, dbar g + d f = 0 such that, with psi = phi e^{t(f+jg)},*
    S_i(phi) -> sum_{m=0}^M t^m/(m+1)! int psi[z_0,...,z_m]dsigma^{m+1}   (modulo t^{M+1}).
For |z| < rho/2 let f_i(z)+jg_i(z) = sum_{|z_P|>=rho} m_Pk(z-z_P)-V_i-jU_i. Then dbar f_i = 0, dbar g_i+d f_i = 0, and all derivatives of f_i, g_i of order >= 1 are bounded by constants depending on rho. f_i(0) is bounded: the mean of v over Q_i^* is V_i, and the atoms in B(0,rho) contribute at most C(rho) to it (as in [K2, Lemma 5.2(b)]). g_i(0) is bounded for the same reason, since the mean of u over Q_i^* is U_{Q_i^*} = U_i+O(i^{-2}). So for a subsequence f_i -> f, g_i -> g in C^infinity(B(0,rho/2)).
As sum_{|z_{P'}|>=rho} |m_{P'}k(z-z_{P'})|^r <= C(rho) max m_{P'} -> 0 for r >= 2 and |z| < rho/2, we have for z_P in B(0,r_0)
    e_Pe^{-tV_i-jtU_i} = prod_{|z_{P'}|<rho, P' not P}(1+tm_{P'}k(z_P-z_{P'})) exp( t(f_i+jg_i)(z_P)+o(1) ).
Hence S_i(phi) = sum_m t^m sum_S (prod_{P in S}m_P) psi_i[S]+o(1), S over the sets of m+1 atoms in B(0,rho), psi_i = phi e^{t(f_i+jg_i)} -> psi in C^1. The function psi[z_0,...,z_m] is continuous off the diagonals; the tuples with two points at distance <= tau' have (mu_i^at)^{m+1}-measure at most C(rho)tau' for large i; so by (4.5) and Hölder's inequality their contribution is small uniformly in i. As mu_i^at -> nu weakly and nu(bd B(0,rho)) = 0, Claim 2 follows (each set S corresponds to (m+1)! tuples).

*Conclusion.* Let W = k*sigma+f+jg = C+ju on B(0,rho/2). By Lemma 4.4 and Claim 2, <D(e^{tW}),phi> = pi t lim S_i(phi) modulo t^{M+2}, and by Claim 1 its j-part is chi_*(t) times its part without j. The derivatives of f, g are the limits of the derivatives of the far sums, hence the derivatives of the far parts of C_nu, u_nu. So C-C_nu and u-u_nu are constant on B(0,r_0). The first constant does not matter. The second one is determined by the coefficient of t^2 (if u and u+c both satisfy it, then c dbar C = 0, c = 0), so it does not depend on r_0. Hence nu satisfies (1.1)_M with gamma_{m-1} = chi_*^{(m)}. QED

## 4.5. End of the proof

*(H_M) implies that mu is UR.* This is [K2, Section 5.5] with one change. There, the number of the scales that are not flat is estimated by C mu(R) + (C/eta) sum_{tau}sum_{R'}sum_{Q'} mu(Q')( |Delta h|^2+|Delta U|^2 ), where the last sum is at most C mu(R')(1+V(R')^{1/2}). We use Lemma 4.5 instead of [K2, Lemma 5.7], and Lemma 4.3 instead of [K2, Lemma 5.3]; the last sum is now sum mu(Q') sum_{m<=M}|Delta chi^{(m)}|^2 <= C_M mu(R')(1+V(R'))^theta, theta = 1-2^{1-M} < 1. With [K2, Corollary 5.6] we get
    V(R) <= C(1+max V(R')^theta), the maximum over the cubes R' of the same generation in all the families,
and, since V is bounded on the cubes of generation k for fixed n and k, V(R) <= C independently of n and k. From this bound UR follows word by word as in [K2, Section 5.5] (Menger curvature, beta numbers, David-Semmes).

*Existence of nu.* Let mu be not UR. Then (H_M) fails for every M >= 3. So there are nu_M in W(mu) that satisfy (1.1)_M, with sup{ dist(y,L) : y in supp nu_M, |y| <= 2 } >= eps_0 for every line L.
The numbers gamma_m of a measure that satisfies (1.1)_M are bounded by constants C_m = C(C_0,m), m <= M-1. Indeed, (1.1)_M does not change if C is replaced by C-V(0,1). Take phi in C_c^infinity(B(0,1)), 0 <= phi <= 1, phi = 1 on B(0,1/2), and A(t), B(t) as in the proof of Lemma 3.1. By (3.1), (3.3) and (3.0) the coefficients of A and B are bounded, and [A]_1 = pi int phi dnu >= c. So the relation B(t) = t gamma(t)A(t) determines gamma_1, gamma_2, ... recursively with bounds. ((3.1) uses only the coefficient of t^2.)
A subsequence of nu_M converges weakly to a measure nu. W(mu) is closed under weak limits, so nu is in W(mu), and supp nu has the same property with respect to all lines L. We may assume that gamma_{m-1}(nu_M) -> gamma_{m-1} for every m. Let u^M = u_{nu_M}-lambda_M be the functions in (1.1)_M, and let F^M be C_{nu_M} minus its mean over B(0,1). By (3.1), |u^M| <= C off supp nu_M. Fix rho with nu(bd B(0,rho)) = 0. On B(0,rho/2) the parts of F^M and u^M that come from nu_M|_{B(0,rho)} converge in L^p for all p < infinity (cut the kernels at |z-w| = tau'; the smooth parts converge uniformly, the rest is small in L^p uniformly in M), the other parts are smooth with bounded derivatives and are bounded at some point. So for a subsequence F^M -> C, u^M -> u in L^p(B(0,rho/2)) for all rho and p, and C-C_nu, u-u_nu are constant. Therefore every coefficient of (1.1) passes to the limit, and nu has constant densities of all orders. This proves Theorem 1. QED

---

# 5. Proof of Theorem 3 and of the corollaries

**Lemma 5.1.** Let nu have constant densities of all orders with the function gamma. Let nu' be a weak limit of measures nu_{x_i,r_i}, x_i in supp nu, r_i > 0 arbitrary. Then nu' has constant densities of all orders with the same gamma. If gamma is entire, then supp nu' ∩ B(0,1) is not contained in a line.

*Proof.* C_{nu_{x,r}}(z) = C_nu(x+rz)+const, and u(x+rz) is u_{nu_{x,r}} minus a constant. So nu_{x,r} satisfies (1.1) with the same gamma, and (1.1) passes to the limit as at the end of 4.5. Suppose that supp nu' ∩ B(0,1) ⊂ L, L a line. Then nu'|_{B(0,1)} = theta H^1|_{E'}, E' = supp nu' ∩ B(0,1) ⊂ L, with c <= theta <= C, and H^1(E') > 0. Blow up nu' at a point of E' which is a point of density of E' in L and a Lebesgue point of theta. The limit nu'' = theta_0 H^1|_{L'}, L' parallel to L, has constant densities of all orders with the same gamma by the first part. By 3.5, t gamma(t) = e^{-2i alpha}(s cot s-1), s = pi theta_0e^{-i alpha}t (gamma is unique, because dbar e^{tC} is not 0). So gamma has poles, a contradiction. QED

**Proof of Theorem 3.** Let nu be the measure of Theorem 1. supp nu is not contained in a line, so by Theorem 2 gamma has no pole, that is, gamma is entire. Suppose that nu is not uniformly non-flat. Then there are x_i in supp nu, r_i > 0, lines L_i and c_i -> 0 with dist(y,L_i) <= c_ir_i for all y in supp nu ∩ B(x_i,r_i). A subsequence of nu_{x_i,r_i} converges weakly to a measure nu', and the lines (L_i-x_i)/r_i, which have distance at most c_i from 0, converge to a line L. A point of supp nu' ∩ B(0,1) is a limit of points of supp nu_{x_i,r_i}; so supp nu' ∩ B(0,1) ⊂ L. This contradicts Lemma 5.1. QED

**Proof of Corollary 4.** Let T_K be bounded on L^2(mu) and suppose that mu is not UR. Let nu and c be as in Theorem 3, nu = lim mu_{x_i,s_i}. Apply the assumption with eps = c/8 to the discs B(x_i,s_i); let N = N(eps), B(y_i,rho_is_i) ⊂ B(x_i,s_i), rho_i >= 1/N, and L_i be the discs and lines obtained. (s_i <= diam E for large i.) For a subsequence (y_i-x_i)/s_i -> y, rho_i -> rho in [1/N,1], (L_i-x_i)/s_i -> L. By the lower bound in the AD-regularity y is in supp nu. Every point w of supp nu ∩ B(y,rho/2) is a limit of points of (E-x_i)/s_i in B((y_i-x_i)/s_i,rho_i), so dist(w,L) <= eps rho = c rho/8. This contradicts dist >= c rho/2 for some w in this set. So mu is UR; then E is contained up to a set of measure 0 in countably many rectifiable curves, which is impossible for a purely unrectifiable E. QED

**Proof of Corollary 5.** Let nu' = lim nu_{x_i,r_i} be flat, that is nu' = D H^1|_L. By Lemma 5.1 (first part) and 3.5 gamma has poles, and Theorem 2 applies. If H^1(supp nu ∩ Gamma) > 0 for a rectifiable curve Gamma, then at H^1-almost every x in supp nu ∩ Gamma the curve has an approximate tangent L_x, and supp nu \ Gamma has density 0 at x (H^1 is finite on bounded parts of supp nu) [Mat95, Theorem 6.2(2) and Chapter 15]. As nu <= C H^1 on supp nu, nu( B(x,Rr) ∩ {w : dist(w,L_x) > eps r} ) = o(r) as r -> 0 for all eps, R > 0. So every weak limit nu' of nu_{x,r}, r -> 0, is supported in the line L_x-x. As in the proof of Lemma 5.1, nu' has a flat blow-up nu'' = theta_0 H^1|_{L'} at a point of density, and nu'' is again a weak limit of measures nu_{x_i,r_i} (diagonal argument). QED

*Huovinen's set and Corollary E of [K2].* Let all blow-up limits of mu be C^1 arcs off closed discrete sets. If the condition of Corollary 4 failed for some eps > 0, there would be discs B(x_i,r_i) that contain no disc B(y,s) with s >= r_i/i in which E is eps s-close to a line. If r_i/diam E -> 0 along a subsequence, a blow-up limit would be non-flat at every point and every scale, up to the constant eps; but it contains a C^1 arc. If r_i/diam E stays away from 0, replace B(x_i,r_i) by B(x_i,r_i/sqrt(i)). So Corollary 4 contains Corollary E.

# 6. Bearing on the question of the sheet

*The question of N053* asks for an AD-regular purely unrectifiable mu with T_K bounded. By Theorem 3 such a mu must have the following property: *there is c > 0 such that for every N there is a disc B(x,r), x in E, r <= diam E, with: for all y in E ∩ B(x,r), r/N <= s <= r and all lines L, some point of E ∩ B(y,s) has distance >= cs from L.* (Take mu_{x_i,s_i} -> nu and use the uniform non-flatness of nu at finitely many scales.) So an example has to be of Cantor type, with nearly uniform non-flatness, over arbitrarily long ranges of scales; and there must be such an example nu with unbounded support, constant densities of all orders and entire gamma.
Everything else is excluded: constructions of Huovinen's type; sets in which flat pieces occur at a bounded number of scales from every point and every scale; and every set all of whose blow-up limits have a rectifiable part of positive length (by Corollary 5 applied to the limit in Theorem 3).
In particular the open statement (Q) of [K2, Section 7] holds for measures with constant densities of all orders that have a flat limit; the case which was mentioned there as unclear ("if at nu-almost every point some tangent measure is flat") is settled.

# 7. What stays open

**(Q')** *Let nu be AD-regular with unbounded support, uniformly non-flat, with constant densities of all orders, gamma entire. Show that nu does not exist (or construct it).*
If there is no such nu, then by Theorem 3 the boundedness of T_K on an AD-regular mu implies uniform rectifiability, and the answer to N053 is no. Conversely, if nu exists and T_K is bounded on L^2(nu) (for the limits in Theorem 3 it is), then nu is an example for N053: uniform non-flatness excludes a rectifiable part by Corollary 5.

*Why the method stops here.* Proposition 3.4 needs a number N for which e^{NC}dz has zero periods; these are exactly the poles of gamma (for entire gamma the period of e^{tC}dz over a curve is -(1/gamma(t)) times the period of e^{tC}g'dz, g' = -u-conj(z)C'). The area measure of a disc (gamma = 0) shows that the absence of poles is possible without the lower density bound.

*Partial information* [heuristic: derived by stationary phase, not written out, not used above]. In the uniformly non-flat case supp nu is uniformly disconnected and |C'| is comparable to 1/d away from the zeros p of C'. For the forms lambda_t one has the identity int phi e^{2i Im(tC)}[1+|t|^2(u-gamma(t))conj(u-gamma(-t))]dA = boundary terms (phi = 1 near a clopen part of the support). For large t every zero p of C' contributes |C''(p)|^{-1}(u(p)-gamma(t))conj(u(p)-gamma(-t)) with a positive weight. This excludes gamma = 0. For entire gamma, not 0, it shows: on each ray one of gamma(t), gamma(-t) is unbounded and the other one has a limit b; and u(p) = b at every zero p of C' whose critical value C(p) is not attained at another zero of C'. If u(p) = b held at all zeros, conj(z)+(u-b)/C' would be an entire function which is equal to conj(z) on the support, a contradiction. So an example for (Q') needs systematic coincidences between critical values of C.

# 8. Literature and credit

*Read:* Jaye-Nazarov, arXiv:1307.3678 (source); [K2] and its references; the survey on bianalytic capacities and approximation (Russian Math. Surveys 2024, doi 10.4213/rm10177e), because K is the kernel of bounded solutions of dbar^2 f = 0; abstracts of Mazalov, *On bianalytic capacities*, Math. Notes 103 (2018), 672-677, and *Bianalytic capacities and Calderon commutators*, Anal. Math. Phys. 2018. *Searched* (22 December 2026): web and arXiv for "conj z/z^2", "Huovinen transform", "bianalytic capacity" with "AD-regular", "purely unrectifiable", "uniform rectifiability"; the openness check of `catalog/recheck/sweep2_B.md`. No theorem on this kernel for general AD-regular sets, no AD-regular example, and no form of (1.1) or of Theorem 2 was found.
*Verdict:* Theorems 1-3, Corollaries 4, 5: NEW AS FAR AS WE CAN TELL.
*Credit.* Reflectionless measures and the compactness method: Jaye and Nazarov. Permutations and Menger curvature: Melnikov, Verdera, Mattila. The scheme of the proof of Theorem 1 (drift, sublinear bound, compactness) is that of [K2]; new are the divided differences over the dual numbers, which give all orders at once. Theorem 2 has no model that we know; the idea that a function with vanishing moments on all small curves is holomorphic is that of Morera's theorem.

*References.* [K2] as above. [HK12] T. Hytonen, A. Kairema, Colloq. Math. 126 (2012), 1-33, doi 10.4064/cm126-1-1. [Mat95] P. Mattila, Geometry of Sets and Measures in Euclidean Spaces, Cambridge Univ. Press, 1995. Azuma-Hoeffding: W. Hoeffding, J. Amer. Statist. Assoc. 58 (1963), 13-30; K. Azuma, Tohoku Math. J. 19 (1967), 357-367.

# 9. What an auditor should attack

1. Proposition 3.4: the step from "D(s) = 0 near s = -N" to "s -> 0"; that the period of w_s on a cell is of second order in sigma for *every* k (after subtracting G(p) and p^k, with Lemma 3.3(b)); that only |s+N| small is used in the estimate, although |s| and |N| are large.
2. Lemma 3.2: circles that cross E. That C may be as large as K+kappa log(sigma/d) on them is harmless; that such circles exist at every point and every scale is the point where the martingale (Azuma) is used.
3. (3.9) for the arcs of bd U: loss sigma^{1/4}, and the count sigma^{3/2-1/4-1}.
4. Lemma 3.3(a): gamma is meromorphic in the whole plane because circles which are good for exponents up to 2n exist for every n.
5. Section 3.5: e^{NC} entire implies that supp nu is locally a union of parallel segments (q is integer valued and real).
6. Lemma 4.1: the induction with the logarithmic weights; Lemma 4.3: the exponents 1-2^{1-m}.
7. Lemma 4.5, Claim 1 (the j-part) and Claim 2 (identification of the limit with D(e^{tW})).
8. End of 4.5: eps_0 and the bounds for gamma_m do not depend on M.

# 10. Proposed text for the sheet (LaTeX)

\begin{itemize}
\item[(9)] \emph{An example must be uniformly non-flat} (fifth pass). Let $\nu$ be AD-regular with unbounded support, $C=\frac1z*\nu$, $u=K*\nu-\lambda$. We say that $\nu$ has constant densities of all orders if $\bar\partial(tue^{tC})+\partial e^{tC}=t\gamma(t)\,\bar\partial e^{tC}$ as formal power series in $t$, with a scalar power series $\gamma$. (Order $t^2$: $\nu$ is reflectionless; order $t^3$: $h$ is constant.)
\emph{Theorem F.} If $T_K$ is bounded on $L^2(\mu)$, $\mu$ AD-regular and not uniformly rectifiable, then $\mu$ has a blow-up limit which is not contained in a line and has constant densities of all orders. \emph{Theorem G.} For such a $\nu$ the function $\gamma$ is meromorphic in $\mathbb C$, and if $\gamma$ has a pole, then $\nu$ is a multiple of length on a line. For length on a line $\gamma$ has poles; so a non-flat $\nu$ as in Theorem F has no flat blow-up limit at all: there is $c>0$ such that no part $\operatorname{supp}\nu\cap B(x,r)$, $x\in\operatorname{supp}\nu$, $r>0$, lies in the $cr$-neighbourhood of a line.
Consequently $T_K$ is unbounded on every AD-regular purely unrectifiable set which has the following property: for every $\varepsilon>0$ there is $N$ such that every disc $B(x,r)$ centred on the set contains a disc $B(y,s)$, centred on the set, $s\ge r/N$, in which the set is $\varepsilon s$-close to a line.
\emph{Idea of the proof of Theorem G.} At a pole $N$ of $\gamma$ the form $e^{NC}dz$ has zero periods, also along circles which cross the support at points where $C$ grows slowly; such circles exist at every point and scale. If $z^{k-1}e^{NC}dz$ has zero periods and $G$ is a primitive, then $G\,d\Phi_s-\frac{z^k}k\,d\Phi_{s+N}$ is closed, where $d\Phi_t=e^{tC}d\bar z-t(u-\gamma(t))e^{tC}dz$. Its period over a small cell of size $\sigma$ is $O(\sigma^{2-})$ if $s$ is close to $-N$, and there are $O(1/\sigma)$ cells; so all periods vanish for $s$ near $-N$, hence for all $s$. At $s=0$ the first form is regular and the second one has a pole with coefficient $\int z^ke^{NC}dz$. So all moments of $e^{NC}$ vanish, $e^{NC}$ is an entire function, and the support consists of parallel segments.
\emph{Open:} a uniformly non-flat $\nu$ with constant densities of all orders and entire $\gamma$. If it does not exist, the answer to the question is no.
\end{itemize}

---

# Errata after the audit (22 December 2026)

The text above is the audited version (md5 `891148217080ec4af2d64287bbd6bf64`); it is unchanged. Hostile audit: `audit_hostile_A.md` (Theorem 1 VALID WITH FIXES; Theorems 2, 3 and Corollaries 4, 5 VALID). Blind reconstruction: `blind_reconstruction_A_second.md` (complete proofs; the first one, `blind_reconstruction_A.md`, was not finished). No theorem and no proof changes. On the sheet N053 the results are called Theorem F (= Theorem 1), G (= Theorem 2), H (= Theorem 3), Corollary I(a) (= Corollary 4) and I(b) (= Corollary 5); Theorem 6 of `constructor_A2.md` is called Theorem J.

**F1 (Section 4.4, proof of Lemma 4.5, Claim 2).** Read "Let rho > 4r_0 + 8A" for "Let rho > 4r_0". The cube Q_i^* lies in B(0,2A) in the scaled coordinates, and it must lie in B(0,rho/2), where the derivatives of f_i and g_i are bounded. (The same erratum as F2 of [K2].)

**F2 (same place).** After "exp( t(f_i+jg_i)(z_P)+o(1) )" add: "Here o(1) is a smooth function eps_i(z,t) that tends to 0 together with its first derivatives in z, uniformly on B(0,r_0), because for r >= 2 the sums of |m_{P'}k(z-z_{P'})|^r and of m_{P'}^r|grad k(z-z_{P'})^r| over |z_{P'}| >= rho are at most C(rho) max m_{P'}. So the error in S_i(phi) is a sum of the terms (prod_{P in S}m_P)(psi_i eps_i')[S] with ||psi_i eps_i'||_Lip -> 0, eps_i' = e^{eps_i}-1, and it tends to 0 by (4.5)." (Uniform smallness alone would not be enough, since the coefficients of the product over the near atoms are not bounded.)

**F3 (status lines at the top; Section 6).** The open statement (Q) of [K2] concerns reflectionless measures with constant h. What is proved here concerns measures with constant densities of *all* orders. So read "with constant densities of all orders" in the sentence on "the missing statement of the second attack". For the question of the sheet nothing is lost, because Theorem 1 gives all orders. The words "most of the open part is removed" are withdrawn.

**F4 (status lines).** For "no AD-regular set that has a nearly flat piece in every bounded range of scales" read "no AD-regular purely unrectifiable set that has a nearly flat piece in every disc centred on it, at a scale comparable with the radius" (precisely: the hypothesis of Corollary 4). In Section 6, "constructions of Huovinen's type" means sets that satisfy this hypothesis.

**F5 (Section 10, idea of the proof of Theorem G).** The period over a small cell of size sigma is O(sigma^{3/2-epsilon}); O(sigma^{2-epsilon}) holds only for the cells that do not meet the given curve. The count with O(1/sigma) cells is not affected.

**F6 (the word "uniformly non-flat").** It is used as in G. David, Hausdorff dimension of uniformly non flat sets with topology, Publ. Mat. 48 (2004), 187-225, (1.2), after C. J. Bishop and P. W. Jones: one-sided distance of the set to lines. Some authors use the word for the weaker, bilateral condition.
