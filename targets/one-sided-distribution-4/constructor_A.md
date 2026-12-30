Curated by Paata Ivanisvili

# N130: a one-sided uniqueness theorem for decay in distribution, without any hypothesis on the exceptional sets

Problem: N130 (`problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.tex`). Constructor A, folder `targets/one-sided-distribution-4/`. Started Tuesday 29 December 2026, 20:15 PT; route fixed 22:00 PT.

**Status: PROVED (Theorem U, Theorem R, Corollary V below), complete proofs in Sections 1-6, re-read once by the constructor; not yet audited.** Theorem U is a uniqueness theorem for functions f such that |f| and |f^| are both small *in distribution* on the half-line R_- only, with no hypothesis on the exceptional sets except their measures.
**Not claimed:** question (a) of the sheet with e^{Cab} (we have exp(exp(Cab))), questions (b) and (c) of the sheet (majorants exp(-t^p)); see Section 8.

## 0. What is claimed

Notation. f^(xi) = int f(x) e^{-2 pi i x xi} dx on L^2(R), R_- = (-infinity,0), R_+ = (0,infinity), |S| = Lebesgue measure, ||.|| = norm of L^2(R), log = natural logarithm. For f in L^2(R) and a, b > 0

  alpha_f(a) = inf{ int_{R_- \ E} |f|^2 dx : E in R_-, |E| <= a },  beta_f(b) = inf{ int_{R_- \ Sigma} |f^|^2 dxi : Sigma in R_-, |Sigma| <= b }.

A decreasing Phi: (0,infinity) -> [0,infinity] majorizes |f| in distribution on R_- if |{x<0: |f(x)|>y}| <= |{t>0: Phi(t)>y}| for all y > 0. H^2(C_+) is the space of the f in L^2(R) with f^ = 0 a.e. on R_-.

> **Theorem U.** There is an absolute constant C_* such that the following holds. If f in L^2(R) and
>
>   liminf_{a,b -> infinity} exp(exp(C_* a b)) ( alpha_f(a) + beta_f(b) ) = 0,
>
> then f = 0.

> **Corollary V.** Let Phi, Psi majorize |f| and |f^| in distribution on R_-, let eps > 0, p, q > 1, 1/p + 1/q < 1, and let Phi(t) = O(exp(-exp(eps t^p))), Psi(t) = O(exp(-exp(eps t^q))) as t -> infinity. Then f = 0.

> **Theorem R (removal of E).** There are absolute constants C_1, C_2 >= 1 with the following property. Let f in L^2(R), ||f|| <= 1, let E, Sigma in R_- be measurable, |E| <= a, |Sigma| <= b (a, b > 0), M >= exp(C_1(1+ab)), and
>
>   int_{R_- \ E} |f|^2 dx <= e^{-2M},   int_{R_- \ Sigma} |f^|^2 dxi <= e^{-2M}.
>
> Then f = f_1 + h with h in H^2(C_+), ||f_1|| <= 2, and int_{-infinity}^{-X} |f_1|^2 dx <= e^{-2M'} for some 0 <= X <= C_2 a and M' = M exp(-C_1(1+ab)).

Nothing is assumed about E and Sigma except their measures: they may have infinitely many components, may accumulate at -infinity and may occupy all dyadic scales. In Theorem R the function f_1 has the same negative frequencies as f, and its left tail is tiny; so one of the two conditions "in distribution" has become a condition on a tail.

## 1. Conventions and quoted facts

**Conventions.** C denotes absolute constants >= 1 that may change from line to line. For y > 0 let P_y(t) = y/(pi(y^2+t^2)), and P_y u(x) = int P_y(x-t)u(t)dt. For z = x+iy in C_+ and measurable S in R let omega_z(S) = P_y 1_S(x) be the harmonic measure. For z = x-iy in the lower half-plane C_- the same formula is used. Intervals are open. P_+ and P_- are the orthogonal projections of L^2(R) onto H^2(C_+) = {u : u^ = 0 a.e. on R_-} and onto H^2(C_-) = {u : u^ = 0 a.e. on R_+}; P_+ + P_- = 1. Functions of H^2(C_+) are identified with their analytic extensions; h(x+iy) = P_y h(x). "Spectrum in S" means u^ = 0 a.e. outside S. We may and do assume that E and Sigma are Borel sets.

**Numbers.** c_0 = 2^{-16}, so c_0^{1/2} = 1/256; c_d = 1/100 (density); c_e = 1/10; K_0 = 20.

(1.1) *Duality.* For u in L^2(R): ||P_-u|| = sup |int_R u Psi dx|, the supremum over all Psi in H^2(C_+) with ||Psi|| <= 1. Indeed int u Psi = <u, conj Psi>, and conj Psi runs through the unit ball of H^2(C_-). If u, Psi in H^2(C_+), then int_R u Psi dx = 0.

(1.2) *Maximal function.* Let **M**u(x) = sup_{r>0} (1/2r) int_{x-r}^{x+r}|u|. P_y is even and decreasing in |t|, so P_y|u|(x) <= **M**u(x) for all y > 0, and ||**M**u|| <= C||u||.

(1.3) *Jensen's inequality.* Let h in H^2(C_+), h not 0, B in R measurable, lambda >= 0, phi = |h|1_{R\B} + e^{-lambda}|h|1_B. Then for all z = x+iy in C_+
$$|h(z)|\le e^{\lambda\,\omega_z(B)}\,P_y\varphi(x)\le e^{\lambda\,\omega_z(B)}\,\mathbf M\varphi(x).$$
Proof: log|h(z)| <= int P_y(x-t) log|h(t)| dt = int P_y(x-t) log phi(t) dt + lambda omega_z(B), and exp int P_y(x-t) log phi(t)dt <= P_y phi(x) by the convexity of exp. The same holds in C_-.

(1.4) *Outer functions.* For measurable S in R and m >= 0 there is an analytic function O in C_+ with |O(z)| = exp(-m omega_z(S)); its boundary values satisfy |O| = e^{-m} a.e. on S and |O| = 1 a.e. on R\S. One can take
O(z) = exp( -(m/(pi i)) int_S (1/(t-z) - t/(1+t^2)) dt ). For S = (T,infinity), T real, we take the explicit function
$$\varphi_T(z)=\exp\Bigl(-m-\frac{im}\pi\operatorname{Log}(z-T)\Bigr),\qquad|\varphi_T(z)|=\exp\Bigl(-m+\frac m\pi\arg(z-T)\Bigr),\quad0\le\arg\le\pi .$$
It is continuous on the closed half-plane without T, |phi_T| = 1 on (-infinity,T), |phi_T| = e^{-m} on (T,infinity).

(1.5) *Corona theorem for H^2, countably many functions.* **Let 𝓗 be a separable Hilbert space L^2(Omega,dnu) over C, let F: C_+ -> 𝓗, F(z) = (F_w(z))_{w in Omega}, be analytic, and let delta^2 <= ||F(z)||^2 <= 1 for all z in C_+, where 0 < delta^2 < 1/e. Then for every Psi in H^2(C_+) there is v in H^2(C_+;𝓗) with**
$$\Psi(z)=\int_\Omega F_w(z)\,v_w(z)\,d\nu(w)\quad(z\in\mathbb C_+),\qquad\|v\|_{H^2(\mathbb C_+;\mathcal H)}\le K_\delta\|\Psi\|,\qquad K_\delta=22\,\delta^{-2}\log(\delta^{-2})\le17\,\delta^{-3}.$$
*Source.* In the disc, with an orthonormal basis of real functions of 𝓗 (so that F becomes a sequence (f_j) in H^infinity with delta^2 <= sum|f_j|^2 <= 1), this is the surjectivity of T_F: H^2(l^2) -> H^2, (v_j) -> sum f_jv_j, with T_FT_F^* >= K_delta^{-2}: T. T. Trent, J. Funct. Anal. **189** (2002), 267-282,
Theorem A with n = 1, constant 2C delta^{-2} log(delta^{-2}), C = 2e^{1/2}+2 2^{1/2}e, so 2C < 22; for n = 1 the estimate is due to A. Uchiyama (1980), the qualitative theorem to M. Rosenblum (1980) and V. A. Tolokonnikov (1981). The estimate does not depend on the number of the functions. *From finitely many to countably many functions:* for r < 1 the functions
f_j(rz) satisfy, by Dini's theorem on the closed disc, sum_{j<=J}|f_j(rz)|^2 >= delta^2-(1-r) =: delta_r^2 for J >= J(r); so for r close to 1 there are v^(r) with sum_{j<=J} f_j(rz)v_j^(r)(z) = Psi(z) and ||v^(r)|| <= K_{delta_r}||Psi||. Let v be a weak limit for a sequence r -> 1. For every fixed z the sequence (f_j(rz))_j converges to (f_j(z))_j in the norm of l^2, and v^(r)(z) -> v(z) weakly; so sum f_jv_j = Psi and ||v|| <= K_delta||Psi||. *Half-plane:* if chi: C_+ -> D is conformal, then
u -> const (u o chi)(chi')^{1/2} is an isometry of H^2(D) onto H^2(C_+), also for values in 𝓗, and it commutes with multiplication by F. Finally log(delta^{-2}) = 2 log(1/delta) <= (2/e)delta^{-1}, and 44/e < 17.

## 2. Four lemmas

**Lemma 1 (sparse points).** Let 𝒰 be the set of all x in R which lie in an interval I with |E cap I| > c_d|I|. Then 𝒰 is open, |E\𝒰| = 0, |𝒰| < infinity, and:
(a) if J is a component of 𝒰, then J is a bounded interval, its end points are not in 𝒰, and |J| <= (2/c_d)|E cap J| <= 200|E|;
(b) if x_0 is not in 𝒰, s > 0 and z = x_0 - s + is or z = x_0 + s + is, then omega_z(E) <= 7c_d = 0.07.

*Proof.* Every interval I as in the definition is contained in 𝒰; so 𝒰 is open. Almost every point of E is a density point of E, so |E\𝒰| = 0. (a) Let Q be a compact subset of J. Finitely many intervals I_1,...,I_n with |E cap I_i| > c_d|I_i| cover Q. Each I_i contained in J may be assumed, because I_i is a connected subset of 𝒰 that meets J. After omitting superfluous intervals every point
lies in at most two of them. So c_d|Q| <= sum c_d|I_i| < sum|E cap I_i| <= 2|E cap J|. Hence |J| <= (2/c_d)|E cap J|, and in particular J is bounded and |𝒰| <= (2/c_d)|E|. The end points of a component of an open set do not belong to the set.
(b) Every interval I that contains x_0 has |E cap I| <= c_d|I|. The part of E in |t-x_0| < 2s has measure at most 4c_ds, and P_s <= 1/(pi s). For i >= 1 the part of E in 2^is <= |t-x_0| < 2^{i+1}s has measure at most 2^{i+2}c_ds, and there |Re z - t| >= (2^i-1)s >= 2^{i-1}s, so P_s(Re z - t) <= 4/(pi 2^{2i}s). Hence
omega_z(E) <= 4c_d/pi + sum_{i>=1} 16c_d/(pi 2^i) = 20c_d/pi < 7c_d. ∎

**Lemma 2 (contours).** Let h_1, h_2 in H^2(C_+), u = h_1h_2, and let w be analytic in C_+. For a real number T let Gamma_T = {T-s+is : s > 0}; for an interval J = (alpha,beta) let Gamma_J = {alpha+s+is : 0 < s <= |J|/2} ∪ {beta-s+is : 0 < s <= |J|/2}. Let Gamma be one of these contours.
(a) If B in R is measurable, lambda >= 0, omega_z(B) <= omega for all z in Gamma, and phi = |h_1|1_{R\B}+e^{-lambda}|h_1|1_B, then
$$\int_\Gamma|h_1h_2|\,|dz|\le C\,e^{\lambda\omega}\,\|\varphi\|\,\|h_2\| .$$
(b) If w is continuous on the closed half-plane without the point T and bounded on the sector S = {T+re^{i theta} : r > 0, 3pi/4 <= theta <= pi}, then |int_{-infinity}^T uw dx| <= int_{Gamma_T}|uw| |dz|.
(c) If w is continuous on the closed triangle bounded by J and Gamma_J, then |int_J uw dx| <= int_{Gamma_J}|uw| |dz|.

*Proof.* (a) For every x there is at most one point z = x+iy on Gamma (two at the vertex of the triangle), and |dz| = 2^{1/2}dx. By (1.2) and (1.3), |h_2(z)| <= **M**h_2(x) and |h_1(z)| <= e^{lambda omega}**M**phi(x). Now use the Cauchy-Schwarz inequality and (1.2).
(b) As in (a), with B empty, int_0^infinity|u(T+re^{i theta})|dr <= C||h_1|| ||h_2|| for every theta in [3pi/4,pi), because dr <= 2^{1/2}|dx| on this ray. So A(r) = int_{3pi/4}^{pi}|u(T+re^{i theta})| r dtheta satisfies int_0^infinity A(r) dr/r < infinity, and there are r_n -> 0 and R_n -> infinity
with A(r_n)+A(R_n) -> 0. We apply Cauchy's theorem to uw in {z in S : r_n < |z-T| < R_n, Im z > tau} and let tau -> 0; here u(.+i tau) -> u in L^1(R), because h_1(.+i tau) and h_2(.+i tau) converge in L^2(R), and w is bounded and uniformly continuous on {z in S : r_n <= |z-T| <= R_n}. The two arcs contribute at most
sup_S|w| (A(r_n)+A(R_n)). For n -> infinity we obtain int_{-infinity}^T uw dx = int_{Gamma_T}uw dz, where Gamma_T is run through from infinity to T. (c) The same proof; small arcs around the two end points of J are cut off. ∎

**Lemma 3 (one-sided periodic multiplier).** Let g in L^2(R), m > 0, L > 0, let Sigma in R_- be measurable with sigma := L|Sigma| <= 1/2. There is a bounded analytic function Q(w) = sum_{k>=0} q_kw^k in the unit disc with q_0 = 1, such that the function G with Ĝ(xi) = Q(e^{-2 pi i L xi}) ĝ(xi) has the following properties.
(a) |Ĝ| <= e^{-m}|ĝ| a.e. on Sigma, and |Ĝ| <= e^{2 sigma m}|ĝ| a.e. on R.
(b) If g vanishes outside of a measurable set B, then G - g vanishes a.e. outside of the set union_{k>=1}(B+kL).

*Proof.* Let S = {w = e^{-2 pi i L xi} : xi in Sigma}. The normalized measure sigma' of S on the unit circle is at most L|Sigma| = sigma. If sigma' = 0, let Q = 1. If sigma' > 0, let Q be the outer function in the disc with |Q| = e^{-m} on S, |Q| = e^{m sigma'/(1-sigma')} on the rest of the circle, and Q(0) > 0. Then
log Q(0) = -m sigma' + (1-sigma')m sigma'/(1-sigma') = 0, so q_0 = Q(0) = 1. As sigma'/(1-sigma') <= 2 sigma, (a) holds. (b) The function with the Fourier transform e^{-2 pi i k L xi}ĝ(xi) is g(x-kL). Let Q_n be the Fejér means of Q: Q_n(w) = sum_{k<=n}(1-k/(n+1))q_kw^k. They are bounded by sup|Q| and converge to Q
a.e. on the circle. So G is the limit in L^2(R) of the functions g(x) + sum_{1<=k<=n}(1-k/(n+1))q_kg(x-kL), and (b) holds for each of them. ∎

**Lemma 4 (translates of a small set).** Let E' in R be measurable, |E'| < infinity, L_0 > 0, and e_L = union_{k>=1}(E'+kL). For every z in C_+
$$\frac1{L_0}\int_{L_0}^{2L_0}\omega_z(e_L)\,dL\le\frac{2|E'|}{L_0} .$$
*Proof.* Let z = x+iy. Since omega_z(e_L) <= sum_{k>=1} int_{E'}P_y(x-t-kL)dt, it is enough to show that for every real t
sum_{k>=1} int_{L_0}^{2L_0}P_y(x-t-kL)dL <= 2. With s = kL the left side is int_0^infinity P_y(x-t-s) W(s)ds, where W(s) is the sum of 1/k over the integers k with s/(2L_0) < k < s/L_0. Let r = s/L_0. If r <= 2, then W(s) <= 1, because only k = 1 is possible. If r > 2 and k_0 is the smallest k, then
W(s) <= 1/k_0 + int_{k_0}^r dk/k <= 2/r + log 2 <= 2. So the integral is at most 2 int P_y = 2. ∎

## 3. The two steps

In this section E, Sigma in R_- are measurable, |E| <= a, |Sigma| <= b, and 𝒰 is the set of Lemma 1. A *state of level m* at the point t (t = -infinity, or t < 0 and t not in 𝒰) is a function g in L^2(R) with
$$\|g\|\le2,\qquad\|\hat g\mathbf 1_{\mathbb R_-\setminus\Sigma}\|\le e^{-m},\qquad\|g\mathbf 1_{(-\infty,t)}\|\le e^{-m},\qquad\|g\mathbf 1_{\mathbb R_-\setminus E}\|\le e^{-m}.\tag{3.1}$$

**Proposition 5 (a part of E of small measure).** There is an absolute constant C such that the following holds. Let g be a state of level m >= 10 at t, let t < T <= 0, T not in 𝒰, and |E cap (t,T)| <= c_0/b. Then ||P_-(g 1_{(-infinity,T)})|| <= C e^{-0.6m}.

*Proof.* Put E' = E cap (t,T), L_0 = c_0^{1/2}/b, let L in (L_0,2L_0), and e_L = union_{k>=1}(E'+kL). By (3.1), g_s := g 1_{(-infinity,T)\E'} has the norm at most 2e^{-m}. Let g_b = g - g_s; it vanishes outside of E' ∪ (T,infinity).

*Step 1 (a function without negative frequencies that equals g outside of e_L).* We have L|Sigma| <= 2c_0^{1/2} = 1/128. Let Q = Q_L be the function of Lemma 3 for m, L, Sigma, let U_Lu denote the function with the transform Q_L(e^{-2 pi i L xi})û(xi), and G_L = U_Lg. By Lemma 3(a) and (3.1)
$$\|P_-G_L\|\le e^{-m}\|g\|+e^{m/64}e^{-m}\le3e^{-63m/64}.$$
By Lemma 3(b), rho_L := U_Lg_b - g_b vanishes outside of e_L ∪ (T,infinity), because (T,infinity)+kL is contained in (T,infinity); and ||rho_L|| <= 2(1+e^{m/64}) <= 4e^{m/64}. Moreover ||g_s - U_Lg_s|| <= (1+e^{m/64})2e^{-m} <= 4e^{-63m/64}. So
$$g-P_+G_L=-\rho_L+(g_s-U_Lg_s)+P_-G_L .\tag{3.2}$$

*Step 2 (corona theorem).* Let O_L be the outer function (1.4) with S = e_L, so |O_L(z)| = exp(-m omega_z(e_L)), and let F(z) = (O_L(z))_{L_0<L<2L_0}, an element of 𝓗 = L^2((L_0,2L_0), dL/L_0). {(L,t) : t in e_L} is a Borel set, so O_L(z) is measurable in L; F is analytic and ||F(z)|| <= 1. By Lemma 4 and Chebyshev's inequality, for every z in C_+ at least
half of the L in (L_0,2L_0) satisfy omega_z(e_L) <= 4|E'|/L_0 <= 4c_0^{1/2} = 1/64. Hence ||F(z)||^2 >= delta^2 := (1/2)e^{-m/32}, and delta^2 < 1/e because m >= 10. By (1.5) every Psi in H^2(C_+) with ||Psi|| <= 1 can be written as
$$\Psi=\frac1{L_0}\int_{L_0}^{2L_0}O_Lv_L\,dL,\qquad v_L\in H^2(\mathbb C_+)\ \text{for a.e. }L,\qquad\Bigl(\frac1{L_0}\int_{L_0}^{2L_0}\|v_L\|^2dL\Bigr)^{1/2}\le17\,\delta^{-3}\le49\,e^{3m/64}.$$

*Step 3 (P_-(g phi_T) is tiny).* Let phi_T be as in (1.4). For a.e. L the functions P_+G_L and phi_TO_Lv_L belong to H^2(C_+), so int (P_+G_L)phi_TO_Lv_L dx = 0 by (1.1). Hence
$$\Bigl|\int_{\mathbb R}g\varphi_T\Psi\,dx\Bigr|=\Bigl|\frac1{L_0}\int_{L_0}^{2L_0}\int_{\mathbb R}(g-P_+G_L)\,\varphi_TO_Lv_L\,dx\,dL\Bigr|\le\sup_L\|\varphi_TO_L(g-P_+G_L)\|\cdot49\,e^{3m/64}.$$
On e_L ∪ (T,infinity) we have |phi_TO_L| <= e^{-m}, and |phi_TO_L| <= 1 everywhere. So by (3.2) the supremum is at most e^{-m}4e^{m/64}+4e^{-63m/64}+3e^{-63m/64} = 11e^{-63m/64}. By (1.1)
$$\|P_-(g\varphi_T)\|\le539\,e^{-15m/16}.\tag{3.3}$$
(*Measurability.* By the Fourier transform H^2(C_+;L^2(dnu)) = L^2(dnu;H^2(C_+)); so v_L in H^2(C_+) for a.e. L. For a.e. x we have O_L(x+iy) -> O_L(x) as y -> 0 for a.e. L, by Fubini's theorem, hence F(x+iy) -> (O_L(x))_L in 𝓗 by dominated convergence; so the representation of Psi holds also a.e. on R.)

*Step 4 (sharp cut at T).* Let lambda = 15m/16, h = P_+(g phi_T), r = P_-(g phi_T), so ||r|| <= 539e^{-lambda}, and let E_- = E cap (-infinity,T). On (-infinity,T)\E_- we have |g phi_T| = |g|, on (T,infinity) |g phi_T| <= e^{-m}|g|. As h = g phi_T - r, (3.1) and (3.3) give for
phi := |h|1_{R\E_-}+e^{-lambda}|h|1_{E_-} the bound ||phi|| <= 2e^{-m}+2e^{-m}+539e^{-lambda}+2e^{-lambda} <= Ce^{-lambda}. By Lemma 1(b), omega_z(E_-) <= 0.07 for all z in Gamma_T, because T is not in 𝒰. The function w = 1/phi_T is analytic in C_+, continuous on the closed half-plane without T, and |w| <= e^{m/4} on the
sector 3pi/4 <= arg(z-T) <= pi; |w| = 1 on (-infinity,T). Let Psi in H^2(C_+), ||Psi|| <= 1. By Lemma 2(b) and (a) with h_1 = h, h_2 = Psi, B = E_-,
$$\Bigl|\int_{-\infty}^Tg\,\Psi\,dx\Bigr|=\Bigl|\int_{-\infty}^T(h+r)\,w\,\Psi\,dx\Bigr|\le e^{m/4}\int_{\Gamma_T}|h\Psi|\,|dz|+\|r\|\le C\,e^{m/4+0.07\lambda-\lambda}+539\,e^{-\lambda}\le C\,e^{-0.6m},$$
since 0.93 (15/16) - 1/4 > 0.62. By (1.1) this proves the proposition. ∎

**Proposition 6 (a dense interval).** There is an absolute constant C such that the following holds. Let J = (alpha,beta) be a component of 𝒰 with beta < 0 and |J| <= c_e|beta|. Let g be a state of level m at alpha, and let m >= 3 10^4 b|J|. Then ||P_-(g 1_J)|| <= C e^{-0.76m}.

*Proof.* After a translation of g, E and J (which multiplies ĝ by a unimodular function) we have alpha = 0, J = (0,l), l = |J|; the old origin is now the point d = |alpha| = l+|beta|, and (3.1) says that g is small on (-infinity,0) and on (0,d)\E.

*Step 1 (smoothing of Sigma).* Let g_0 = g 1_{(0,infinity)} and N = ĝ_0. N extends to an analytic function N(zeta) = int_0^infinity g_0(x)e^{-2 pi i x zeta}dx in C_-, N in H^2(C_-), ||N|| <= 2, and ||N1_{R_-\Sigma}|| <= 2e^{-m}. Let eta = K_0b, K_0 = 20, and B_1 = Sigma ∪ R_+. For xi < -K_0eta the harmonic measure of B_1
at xi-i eta is at most b/(pi eta)+(1/pi)arctan(1/K_0) <= 2/(pi K_0) < 1/20. By (1.3) in C_- with lambda = m: |N(xi-i eta)| <= e^{m/20}P_eta phi_1(xi), ||phi_1|| <= 2e^{-m}+2e^{-m}. Hence
$$\|N(\cdot-i\eta)\mathbf 1_{(-\infty,-K_0\eta)}\|\le4\,e^{-0.95m}.\tag{3.4}$$
N(xi-i eta) is the Fourier transform of F_eta(x) = e^{-2 pi eta x}g_0(x). So F_eta = F^+ + F^-, where F^- has its spectrum in (-infinity,-K_0eta) and ||F^-|| <= 4e^{-0.95m}, and H(z) := e^{2 pi i K_0 eta z}F^+(z) belongs to H^2(C_+), ||H|| <= 6.

*Step 2 (g on J is the boundary value of a small analytic function).* On J we have g = e^{2 pi eta x}(F^+ + F^-) = wH + e^{2 pi eta x}F^-, where w(z) = e^{2 pi eta(1-iK_0)z} is an entire function and |w(x+iy)| = e^{2 pi eta(x+K_0y)} <= e^{2 pi eta K_0 l} on the closed triangle over J (there x+K_0y <= (1+K_0/2)l <= K_0l). As 2 pi eta K_0 l =
800 pi b l <= m/10, both |w| and e^{2 pi eta x} are at most e^{m/10} there. Next we show that H is small. On R we have |H| = |F^+| <= |F_eta|+|F^-|, F_eta = 0 on (-infinity,0) and |F_eta| <= |g| on (0,d)\E. Let B_2 = (E cap (0,d)) ∪ (d,infinity) and lambda = 0.95m. Then phi_2 := |H|1_{R\B_2}+e^{-lambda}|H|1_{B_2}
satisfies ||phi_2|| <= e^{-m}+4e^{-lambda}+6e^{-lambda} <= 11e^{-lambda}. The end points of J are not in 𝒰; so omega_z(E) <= 0.07 on Gamma_J by Lemma 1(b), and for z = x+iy in Gamma_J, omega_z((d,infinity)) <= y/(pi(d-x)) <= l/(2 pi|beta|) <= c_e/(2 pi) < 0.02. By Lemma 2(c) and (a), for Psi in H^2(C_+), ||Psi|| <= 1,
$$\Bigl|\int_Jg\Psi\,dx\Bigr|\le e^{m/10}\int_{\Gamma_J}|H\Psi|\,|dz|+e^{m/10}\|F^-\|\le C\,e^{0.1m}\bigl(e^{0.09\lambda-\lambda}+e^{-\lambda}\bigr)\le C\,e^{-0.76m},$$
since 0.91 0.95 - 0.1 > 0.76. ∎

## 4. Proof of Theorem R

Let C_3 >= 3 10^4 200 be an absolute constant so large that for all m >= C_3 the right sides in Propositions 5 and 6 are at most (1/4)e^{-m/2} (so m >= C_3(1+ab) implies m >= 3 10^4 b|J| for every component J of 𝒰, by Lemma 1(a)).

**(4.1) Removal.** *Let g be a state of level m >= C_3(1+ab) at t, and let S be an interval contained in R_- such that ||P_-(g1_S)|| <= (1/4)e^{-m/2}. Put g' = g - P_+(g1_S) = g1_{R\S}+P_-(g1_S). Then:* (i) g' has the same Fourier transform as g on R_-; (ii) ||g'|| <= ||g||+(1/4)e^{-m/2}; (iii) ||g'1_S|| <= (1/4)e^{-m/2}, and
||(g'-g)1_{R\S}|| <= (1/4)e^{-m/2}. All this is obvious from the definition; (ii) holds because ||g1_{R\S}|| <= ||g||. In particular the bound for ĝ1_{R_-\Sigma} in (3.1) is not touched at all: the negative frequencies never change.

**(4.2) One round.** Let g be a state of level m >= C_3(1+ab) at t. Let
T = sup{ s in (t,0] : |E cap (t,s)| <= c_0/b }.

*Case 1: T is not in 𝒰.* Proposition 5 applies at T, and (4.1) with S = (-infinity,T) gives g' with ||g'1_{(-infinity,T)}|| <= (1/4)e^{-m/2}, ||g'1_{R_-\E}|| <= e^{-m}+(1/4)e^{-m/2} <= e^{-m/2}. If T < 0, then g' is a state of level m/2 at T. If T = 0, the procedure stops with X = 0.

*Case 2: T in 𝒰.* Let J = (alpha,beta) be the component of 𝒰 that contains T. Then t <= alpha < T <= 0, because t is not in 𝒰, and alpha is finite and not in 𝒰. If alpha > t, then |E cap (t,alpha)| <= c_0/b, and as in Case 1 (with alpha in place of T) we get a state g' of level m/2 at alpha; if alpha = t, let g' = g. If beta >= 0 or |J| > c_e|beta|, the
procedure stops with X = |alpha|. If beta < 0 and |J| <= c_e|beta|, then beta is not in 𝒰; Proposition 6 applies to g' with the level m/2, provided m/2 >= C_3(1+ab), and (4.1) with S = J gives g'' with ||g''1_J|| <= (1/4)e^{-m/4}, ||g''1_{(-infinity,alpha)}|| <= e^{-m/2}+(1/4)e^{-m/4}. So g'' is a state of level m/4 at beta.

**(4.3) Number of rounds.** We start with g = f, t = -infinity, m = M; this is a state of level M (||f|| <= 1). In a round that does not stop we have T < 0, so |E cap (t,T)| = c_0/b by the continuity of s -> |E cap (t,s)|, and the new point (T or beta) is at least T. So |E cap (-infinity,t)| increases by at least c_0/b in each such round, and there are at most
ab/c_0 of them. Together with the last one there are at most 1+ab/c_0 rounds, and each of them divides the level by at most 4. If M >= C_3(1+ab)4^{2+ab/c_0}, all levels that occur are at least 4C_3(1+ab), so all steps are allowed. The norms stay below 2, because the sum of all the numbers (1/4)e^{-m/2} is at most
2(2+ab/c_0)e^{-2C_3(1+ab)} < 1. 

**(4.4) End of the proof.** Let f_1 be the function at which the procedure stops, and M' = 4^{-1-ab/c_0}M. Then ||f_1|| <= 2, ||f_11_{(-infinity,-X)}|| <= e^{-M'}, and f̂_1 = f̂ a.e. on R_-. So h = f - f_1 belongs to H^2(C_+). It remains to bound X. If the procedure stops with X = |alpha|, then |J| <= 200a by Lemma 1(a); if beta >= 0, then X = |alpha| <= |J|, and if beta < 0, |J| > c_e|beta|,
then X = |beta|+|J| <= 11|J|. So X <= 2200a. With a suitable C_1 we have C_3(1+ab)4^{2+ab/c_0} <= exp(C_1(1+ab)) and 4^{-1-ab/c_0} >= exp(-C_1(1+ab)). This proves Theorem R with C_2 = 2200. ∎

*Remark.* For later use: f̂_1 = f̂ a.e. on R_-, so also ||f̂_11_{R_-\Sigma}|| <= e^{-M}.

## 5. Proof of Theorem U

Let C_* = 4C_1+1. Suppose that ||f|| = 1 and that the lower limit is 0. Then there are a_k, b_k -> infinity with a_k, b_k >= 1 and alpha_f(a_k)+beta_f(b_k) <= (1/4)exp(-2e^{4C_1a_kb_k}) for all k (because exp(exp(C_*ab)) >= 4exp(2exp(4C_1ab)) for large ab; pass to a subsequence). Choose E_k, Sigma_k in R_- with |E_k| <= a_k, |Sigma_k| <= b_k and
int_{R_-\E_k}|f|^2 <= e^{-2M_k}, int_{R_-\Sigma_k}|f^|^2 <= e^{-2M_k}, where M_k = exp(4C_1a_kb_k). As a_kb_k >= 1, M_k >= exp(C_1(1+a_kb_k)). Theorem R gives f = f_k+h_k, X_k <= C_2a_k, and
$$M_k'=M_k\exp(-C_1(1+a_kb_k))\ge\exp(2C_1a_kb_k),\quad\text{so}\quad\frac{M_k'}{(a_kb_k)^4}\to\infty,\quad\frac{M_k'}{b_k^4}\to\infty,\quad\frac{M_k'}{a_k}\to\infty .$$

**Step 1: f^ = 0 a.e. on R_-.** Let u_k = f_k1_{(-X_k,infinity)}. By Theorem R, ||f_k - u_k|| <= e^{-M_k'}, and f̂_k = f̂ a.e. on R_-. So
$$\|(\hat u_k-\hat f)\mathbf 1_{\mathbb R_-}\|\le e^{-M_k'},\qquad\|\hat u_k\mathbf 1_{\mathbb R_-\setminus\Sigma_k}\|\le e^{-M_k}+e^{-M_k'}\le2e^{-M_k'} .\tag{5.1}$$
Let W_k(xi) = e^{-2 pi i X_k xi}û_k(xi). This is the Fourier transform of u_k(x-X_k), a function that vanishes on R_-; so W_k in H^2(C_-), ||W_k|| <= 2. Let eta_k = b_k/(M_k')^{1/2}; then eta_k -> 0, eta_ka_k -> 0 and eta_kM_k'/b_k -> infinity.

(i) *W_k(.-i eta_k) is small on R_-.* Let xi < 0 and B = Sigma_k ∪ R_+. The Poisson kernel decreases with the distance; so the harmonic measure of (-infinity,xi)\Sigma_k at xi-i eta_k is at least int_{b_k}^infinity P_{eta_k}(s)ds = (1/pi)arctan(eta_k/b_k) >= eta_k/(4b_k), if eta_k <= b_k. Hence that of B is at most 1-eta_k/(4b_k), and by (1.3) in C_- with lambda = M_k'
$$|W_k(\xi-i\eta_k)|\le e^{\lambda(1-\eta_k/4b_k)}P_{\eta_k}\varphi_k(\xi),\qquad\|\varphi_k\|\le2e^{-\lambda}+2e^{-\lambda},\qquad\text{so}\quad\|W_k(\cdot-i\eta_k)\mathbf 1_{\mathbb R_-}\|\le4e^{-\eta_kM_k'/4b_k}\to0 .$$

(ii) *W_k(.-i eta_k) is close to e^{-2 pi i X_k xi}f^ on compact subsets of R_-.* We have W_k(.-i eta_k) = P_{eta_k}W_k and W_k = V_k + W_k1_{R_+} + R_k, V_k(xi) = e^{-2 pi i X_k xi}f^(xi)1_{R_-}(xi), ||R_k|| <= e^{-M_k'}. Let I be a compact interval in R_- and kappa its distance to 0. For xi in I,
|P_{eta_k}(W_k1_{R_+})(xi)| <= ||W_k|| (int_kappa^infinity P_{eta_k}(s)^2ds)^{1/2} <= 2 eta_k (int_kappa^infinity s^{-4}ds)^{1/2} -> 0. Let v be the function with v^ = f^1_{R_-}. V_k is the Fourier transform of v(x-X_k), and the convolution with P_{eta_k} on the side of xi is the multiplication by e^{-2 pi eta_k|x|}; so
$$\|P_{\eta_k}V_k-V_k\|^2=\int_{\mathbb R}(1-e^{-2\pi\eta_k|x|})^2|v(x-X_k)|^2dx\le\int_{\mathbb R}\min\bigl(1,2\pi\eta_k(|x|+X_k)\bigr)^2|v(x)|^2dx\to0$$
by dominated convergence, because eta_k -> 0 and eta_kX_k <= C_2eta_ka_k -> 0.

By (i) and (ii), ||f^||_{L^2(I)} = ||V_k||_{L^2(I)} -> 0. So f^ = 0 a.e. on I, for every compact interval I in R_-; that is, f in H^2(C_+).

**Step 2: f = 0.** Fix z = x+iy in C_+. For large k the harmonic measure of R_-\E_k at z is at least int_{|x|+a_k}^infinity P_y(s)ds = (1/pi)arctan(y/(|x|+a_k)) >= y/(8a_k). By (1.3) with B = E_k ∪ R_+ and lambda = M_k, and since P_y phi(x) <= (sup P_y)^{1/2}||phi||,
|f(z)| <= e^{M_k(1-y/8a_k)}(pi y)^{-1/2} 2e^{-M_k} -> 0, because M_k/a_k -> infinity. So f(z) = 0 for all z in C_+, a contradiction to ||f|| = 1. ∎

## 6. Proof of Corollary V

Let f^* be the decreasing rearrangement of |f| restricted to R_-. If Phi is decreasing and majorizes |f| in distribution on R_-, then f^* <= Phi at every point of continuity of Phi, and alpha_f(a) = int_a^infinity (f^*)^2 <= int_a^infinity Phi^2 (take for E a set of measure at most a between {x<0 : |f(x)| > f^*(a)} and {x<0 : |f(x)| >= f^*(a)}, and
E = {x<0 : f(x) != 0} if f^*(a) = 0). In the same way beta_f(b) <= int_b^infinity Psi^2. So under the hypotheses of the corollary alpha_f(a) <= exp(-exp(eps a^p)) and beta_f(b) <= exp(-exp(eps b^q)) for all large a, b. Let a_k = k^{1/p}, b_k = k^{1/q}. Then a_kb_k = k^{1-delta} with delta = 1-1/p-1/q > 0, and
exp(exp(C_*a_kb_k))(alpha_f(a_k)+beta_f(b_k)) <= 2exp(exp(C_*k^{1-delta})-exp(eps k)) -> 0. Theorem U gives f = 0. ∎

The same proof gives: if A(M) = inf{a : alpha_f(a) <= e^{-2M}} and B(M) = inf{b : beta_f(b) <= e^{-2M}}, f not 0, then liminf_{M -> infinity} (1+A(M))(1+B(M))/log M >= 1/C with an absolute constant C. (If the limit were smaller, use a_k = 1+A(M_k), b_k = 1+B(M_k) directly in Theorem R and in Section 5, where a_k, b_k -> infinity is not needed; only
M_k'/(1+a_k+b_k)^8 -> infinity is used.)

## 7. Claim ledger

| claim | tag |
|---|---|
| Theorem R | [proved], Sections 2-4 |
| Theorem U | [proved], Section 5 |
| Corollary V | [proved], Section 6 |
| corona theorem for H^2 and countably many functions, (1.5) | cited (Trent 2002, Theorem A with n = 1; Uchiyama 1980; Rosenblum 1980; Tolokonnikov 1981); only a bound of the form delta^{-C} is needed |
| Hardy-Littlewood maximal theorem, Jensen's inequality in H^2, outer functions | standard |

The proof does not use the answer to N134 and none of the earlier results of this project.

## 8. What this means for the question of the sheet

* Printed question (Nazarov 1993, end of 2.3): "What happens if the condition of fast distribution decrease is one-sided (i.e., it holds only on one of the semiaxis)? [...] If the condition of fast decrease is one-sided for both f and f^, we know much less: in §5 it will be shown only that the intersections of R_- with the supports of f and f^ cannot have finite measure simultaneously."
  Theorem U is a uniqueness theorem for this doubly one-sided situation, with both conditions in distribution and with no other hypothesis on f. It contains the theorem of his §5 (if both sets have finite measure, then alpha_f(a) = beta_f(b) = 0 for large a, b).
* Question (a) of the sheet asks for e^{Cab} in place of exp(exp(Cab)); this stays open. Questions (b) and (c) (majorants exp(-t^p), exp(-t^q)) stay open; Corollary V is their analogue for majorants exp(-exp(t^p)), exp(-exp(t^q)), with the same condition 1/p+1/q < 1.
* The loss: each of the C(1+ab) rounds divides the level by a constant, so the level falls from M to M e^{-C(1+ab)}. A loss that adds up (instead of multiplying) would give question (c).

## 9. The idea in a few lines

If L|Sigma| is small, there is a one-sided combination G_L = g + sum_{k>=1}q_kg(.-kL) that has practically no negative frequencies (this is the device of Nazarov's §2.5). It equals g outside of e_L = union(E'+kL). For one L the set e_L is an obstacle. But for every point z of the half-plane most of the sets e_L, L_0 < L < 2L_0, have small harmonic measure at z.
By the corona theorem this pointwise information gives an analytic partition of unity int A_LO_L dL = 1, where O_L is tiny on e_L. So g itself has practically no negative frequencies on the left of T, whatever the structure of E' is. Then the part of E on the left of T is removed by subtracting a function of H^2(C_+), which does not change the negative frequencies.

## 10. Literature and credit

* The one-sided periodic multiplier (Lemma 3) is the device of Nazarov's proof of the one-sided Amrein-Berthier theorem (Algebra i Analiz 5 (1993), no. 4, §2.5; read in the author's file), there with one L, with |Sigma| <= 1/7 after a dilation and for sets with small measure on the far left.
* The corona theorem for countably many functions with a power bound: M. Rosenblum, Integral Equations Operator Theory 3 (1980), 125-137; V. A. Tolokonnikov, Zap. Nauchn. Sem. LOMI 113 (1981), 178-198; A. Uchiyama, preprint 1980; T. T. Trent, J. Funct. Anal. 189 (2002), 267-282 (text read: Theorem A, the remarks on infinitely many functions on p. 268 and after Lemma 1).
* New as far as I can tell: Theorems U and R, Corollary V; the use of the corona theorem for the average over the period L; the removal of a part of E by subtracting a function of H^2(C_+). Searches made today by the constructor of `one-sided-distribution-3` (one-sided decay in distribution, quantitative one-sided Amrein-Berthier theorem) found nothing of this kind; I made no further search yet.
* The mechanism "removal of teeth" was checked in an earlier form by constructor B (`../one-sided-distribution-4B/REMARKS_ON_A.md`); his remarks 1 and 2 (dense intervals, right boundary) led to Proposition 6 and to the choice of the points outside of 𝒰.

## 11. The steps an auditor should attack hardest

1. (1.5): is the quoted estimate correct for countably many functions, and is the passage to L^2-valued functions and to the half-plane correct? (Any bound K_delta <= C delta^{-C'} would be enough, after a change of c_0.)
2. Proposition 5, Step 1: G_L - g on (-infinity,T): the translates g(x-kL), k >= 1, of the part of g on the left of t and of the part on (t,T) outside of E are only small in L^2; they are collected in g_s - U_Lg_s and estimated by the sup norm of Q_L.
3. Proposition 5, Step 3: the pairing of P_+G_L with phi_TO_Lv_L vanishes, and rho_L is multiplied by a function of modulus <= e^{-m} on its whole support.
4. Proposition 5, Step 4 and Proposition 6: contours that end at a real point; the harmonic measure of E on the contour (Lemma 1(b)) uses all scales.
5. (4.2)-(4.3): the procedure for sets E with infinitely many pieces and with accumulation at -infinity; the number of rounds; the fact that the negative frequencies never change.
6. Section 5, Step 1: the depth eta_k tends to 0 so slowly that the exceptional set Sigma_k does not hurt, and so fast that the oscillation e^{-2 pi i X_k xi} does not hurt.
