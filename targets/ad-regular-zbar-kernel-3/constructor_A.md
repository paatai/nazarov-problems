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

The boundary of R_i is a sum of closed admissible curves b, whose arcs lie on circles bd B_l with |x_l-x_i| <= 2.8 sigma and on bd U, and whose total number of arcs is finite and total length at most C_U sigma. Let V_i = V(x_i,sigma). We claim

(3.9) int_b |e^{sC}||dz| <= C'_U sigma^{3/4} e^{Re(sV_i)} for |s| <= 2n and all these b, with C'_U independent of sigma, i and s.
For arcs on bd B_l this follows from (3.5) and |V(x_l,sigma)-V_i| <= C. Let S be one of the finitely many admissible circles which contain arcs of bd U, x_S its centre, sigma_S its scale, V_S = V(x_S,sigma_S), and let S meet closure(B_i). Then dist(x_i,S) <= 2 sigma, and (T1) for S with y = x_i, rho = sigma gives |V_i-V_S| <= K+kappa log(sigma_S/sigma). Together with (3.4) for S, and d(z) <= 1.4 sigma on closure(B_i), we get |C(z)-V_i| <= C + 2 kappa log(2 sigma_S/d(z)) for z in S∩closure(B_i). So |e^{s(C-V_i)}| <= C(2 sigma_S/d)^{4n kappa} = C(2 sigma_S/d)^{1/8} there. The length of b∩S is at most C_U sigma, so by Hölder's inequality and (T2) for S its contribution is at most C_U sigma^{3/4}( int_S (2 sigma_S/d)^{1/2}|dz| )^{1/4} e^{Re(sV_i)}. This proves (3.9).

## 3.4. All holomorphic moments vanish at a pole

Let N be a pole of gamma of order m. N is not 0. Let rho = lim (t-N)^m gamma(t), t -> N; rho is not 0. Put F = e^{NC} and fix an integer n >= |N|+2.

**Proposition 3.4.** int_b z^k F dz = 0 for every admissible closed curve b and k = 0,1,2,...

*Proof.* k = 0: multiply int_b lambda_t = 0 by (t-N)^m and let t -> N. The limit is N rho int_b F dz = 0.
Let k >= 1 and suppose that the claim is true for k-1. Let U be an admissible region, and let the B_i be as in 3.3. Because of the claim for k-1 there is a function G on (U∩Omega) u bd U u bd B_1 u ... u bd B_M with G(q)-G(p) = int_p^q z^{k-1}F dz along the arcs of the circles, along the segments of bd U and along curves in U∩Omega. (G is determined up to a constant on each path component.) For s in the disc |s| < |N|+1, s and s+N not poles of gamma, let
    w_s = G lambda_s - (z^k/k) lambda_{s+N}.
By (3.7), d w_s = z^{k-1}e^{NC}dz ^ lambda_s - z^{k-1}dz ^ lambda_{s+N} = 0 on U∩Omega. So (3.8) holds for w_s. Let b be one of the closed curves of bd R_i and p a point of b. By Lemma 3.3(b)
    int_b w_s = int_b (G-G(p))lambda_s - (1/k) int_b (z^k-p^k)lambda_{s+N}.
By (3.9), |G-G(p)| <= C int_b |F||dz| <= C sigma^{3/4}e^{Re(NV_i)} on b; also |z^k-p^k| <= C sigma. As u is bounded, |lambda_s| <= C_s|e^{sC}||dz|. So by (3.9) again, with constants depending on U, s, k, N,
    |int_b w_s| <= C_s sigma^{3/2} e^{Re((s+N)V_i)} <= C_s sigma^{3/2} e^{|s+N||V_i|}.
By (3.3), |V_i| <= C_U(1+log(1/sigma)). If |s+N| C_U <= 1/4, the sum over the at most C_U/sigma cells is at most C_s sigma^{3/2-1/4-1}, which tends to 0 with sigma. Hence
    D(s) := int_{bd U} G lambda_s - (1/k) int_{bd U} z^k lambda_{s+N} = 0
for these s. (G on bd U does not depend on sigma, up to a constant on every component of bd U, which does not matter by Lemma 3.3(b).) D is meromorphic for |s| < |N|+1, and it vanishes in a punctured neighbourhood of -N; so D = 0 identically.
Now let s -> 0 and multiply by s^m. gamma is regular at 0, so lambda_s -> d(conj z), while s^m lambda_{s+N} -> N rho F dz in L^1(bd U). So (N rho/k) int_{bd U} z^kF dz = 0. This is the claim for boundaries of admissible regions. A general admissible closed curve b is a finite union of arcs and segments; it decomposes the plane into finitely many regions, the bounded ones are admissible, and int_b is the sum of the integrals over their boundaries multiplied by the winding numbers of b. QED

