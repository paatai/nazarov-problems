Curated by Paata Ivanisvili

# Problem N162 (Andrievskii-Nazarov), constructor B, third report: polynomial growth of the Lebesgue constants of Leja sequences for all uniformly perfect, uniformly disconnected sets

Folder leja-general-3. Wed Dec 30, 2026. Independent of constructor_B2.md except for the reduction in Section 2, which is repeated here.

**STATUS: PROVED by the constructor, given the cited theorems (list in Section 8). No independent audit yet.**

## 1. Claims

A compact set K in the plane is *uniformly perfect* (UP) if there is c > 0 such that K meets every annulus {c r <= |w-z| <= r}, z in K, 0 < r <= diam K. It is *uniformly disconnected* (UD) if there is c > 0 such that for all z in K and
0 < r <= diam K there is a relatively clopen set Q in K with z in Q, diam Q <= r and dist(Q,K\Q) >= c r.

> **Theorem 1.** Let K be a compact subset of the plane that is uniformly perfect and uniformly disconnected, and let 0 < tau <= 1. Then there is C = C(K,tau) such that every tau-Leja sequence (x_j) of K satisfies
>     Lambda_n <= C n^C   and   |w_n'(x_k)| >= n^{-C} ||w_n||_K   for all 0 <= k < n, n >= 2.

Examples: all self-similar Cantor sets with the strong separation condition, for instance the four-corner Cantor sets with any ratio < 1/2 (dimension up to 2, excluded); all uniformly perfect compact sets of Assouad dimension < 1.
There is no condition on the position of the points: K is totally disconnected, so it is its own outer boundary.

**Idea.** Let mu be the equilibrium measure, L the Dirichlet-to-Neumann operator of the complement of K with respect to mu (the generator of the trace of planar Brownian motion on K is -L) and f_X(z) = log|z-X|. Then L f_X = 2 pi (1 - delta_X). For
small s > 0 the operator A = -L^{1+s} is again the generator of a Markov process Z on K, and A f_X = - L^s(L f_X) = 2 pi L^s delta_X, that is
    A f_X(z) = - 2 pi j_s(z,X) < 0   for ALL X in K, X != z,
where j_s > 0 is the jump kernel of -L^s. Z has the order 1+s > 1 on a space of dimension 1, so it hits points. The reference measures of the proof are the hitting distributions of Z on the sets of later nodes.

## 2. Reduction

M_m = log max_K |w_m|, h_m = M_m + m g_K - log|w_m| >= 0; the sequence is tau-Leja iff h_m(x_m) <= ell := log(1/tau), m >= 1. D(j,N) = M_N - M_j - sum_{j<i<N} log|x_j-x_i|. Since K is UP, g_K is Hoelder continuous, |x_i-x_k| >= delta := c N^{-A} for
0 <= i < k <= N, and the theorem follows from D(j,N) <= C log(1/delta) for 0 <= j < N (standard; Section 2 of the paper of the project). Let diam K = 1. Fix j < N, y = x_j, E_i = {x_i,...,x_N} for j < i <= N.
Let Z be a strong Markov process on K started at y that hits every point of K in finite time almost surely, T_i = the hitting time of E_i, p_i = P(Z_{T_i} = x_i), cost_i = E f_{x_i}(Z_{T_{i+1}}) - f_{x_i}(y), j < i < N.

**Lemma 1.** D(j,N) <= C + ell + sum_{j<i<N} (cost_i + ell p_i).

*Proof.* Let pi_i be the law of Z_{T_i}, H_i = int h_i dpi_i >= 0. T_i <= T_{i+1}, and T_i < T_{i+1} only if Z_{T_i} = x_i; so pi_{i+1} >= pi_i - p_i delta_{x_i}. On K, h_{i+1} = h_i + M_{i+1} - M_i - f_{x_i}, h_i >= 0 and h_i(x_i) <= ell. Hence
H_{i+1} - H_i >= - ell p_i + M_{i+1} - M_i - cost_i - f_{x_i}(y). Sum over j < i < N; H_N = h_N(x_N) <= ell, H_{j+1} >= 0, M_{j+1} - M_j <= log diam K = 0. QED

So it suffices to construct Z with  sum_{j<i<N} (cost_i + ell p_i)^+ <= C log(1/delta).                                      (2.1)

## 3. The trace of Brownian motion on K

C, c denote positive constants that depend only on K (and, from Section 4 on, on s and ell); A ~ B means cA <= B <= CA. Omega = complement of K in the sphere, g = Green function of Omega with pole at infinity, mu = equilibrium measure of K (= harmonic
measure at infinity). K has empty interior and Lebesgue measure 0 (it is porous), and Omega is connected.

**3.1 Facts used.** (F1) There is an ultrametric d_0 on K with d_0(z,w) ~ |z-w|. Indeed, let d_0(z,w) be the infimum of the e > 0 such that z and w are joined by a finite chain in K with steps <= e. This is an ultrametric (if it is positive) and d_0 <= |z-w|. If r < |z-w| and Q is
the clopen set of (UD) for z and r, then w is not in Q, so every chain from z to w has a step >= dist(Q,K\Q) >= cr; hence d_0(z,w) >= c|z-w|. (See also [DS].)
(F2) [MM, Theorem 1] A subset of the plane is uniformly disconnected if and only if it has empty interior and its complement is a uniform domain. So Omega is a *uniform domain*. K satisfies the capacity density condition because it is UP.
(F3) [Ai, Theorems 1-3, Corollary 2], [AH, Theorem 1.2, Lemmas 3.4-3.6] For uniform domains with the capacity density condition (the statements are local at K; to work in a bounded domain one replaces Omega by its intersection with a large disc): every point z in K has for 0 < r <= 1 a corkscrew point a = a_r(z) in Omega, |a-z| <= r, dist(a,K) >= cr; g(a_r(z)) ~ mu(D(z,r)); mu is doubling; and the boundary Harnack principle holds:
if u, v > 0 are harmonic and bounded in Omega n D(z,Cr) and vanish continuously on K n D(z,Cr), then u/v extends continuously to K n D(z,r), u/v ~ u(a_r(z))/v(a_r(z)) there, and |(u/v)(x)/(u/v)(x') - 1| <= C(|x-x'|/r)^{beta_0} for x, x' in the closure of
Omega n D(z,r). (D(z,r) = Euclidean disc. The Hoelder estimate follows from the boundary Harnack principle by the usual iteration.)

*The ultrametric rho.* For z != w in K let Q(z,w) be the smallest ball of d_0 that contains z and w, and rho(z,w) = mu(Q(z,w)), rho(z,z) = 0. The balls of d_0 are clopen and nested or disjoint, and mu has no atoms and is doubling. So rho is an ultrametric,
it induces the topology of K, and
    rho(z,w) ~ mu(D(z,|z-w|)),    mu({w : rho(z,w) <= r}) ~ r   (0 < r <= 1).                                            (3.1)
That is, (K,rho,mu) is a compact Ahlfors 1-regular ultrametric space. By doubling and by the UP property there are C, c > 0 with
    c (|z-z'|/|z-w|)^C <= rho(z,z')/rho(z,w) <= C (|z-z'|/|z-w|)^c     if |z-z'| <= |z-w|.                                    (3.2)
B(z,r) from now on denotes the closed ball {w : rho(z,w) <= r}; it is clopen.

**3.2 The jump kernel.** For a bounded Borel function f on K let Hf be its harmonic extension to Omega (bounded at infinity). Let Loc be the space of the locally constant functions on K. For f in Loc, Hf is continuous on the sphere (Hf = f on K).

**Lemma 2.** There is a symmetric function j > 0 on {(z,w): z != w} with (J1) j(z,w) ~ rho(z,w)^{-2}; (J2) |j(z',w)/j(z,w) - 1| <= C (rho(z,z')/rho(z,w))^beta if rho(z,z') < rho(z,w), for some beta in (0,1/2); (J3) for f in Loc the distributional
Laplacian of Hf is - (Lf) mu, where Lf(z) = int (f(z)-f(w)) j(z,w) mu(dw).

*Proof.* By (F3) the limit Theta(z,w) = lim G_Omega(x,y)/(g(x)g(y)), x -> z, y -> w, exists for z != w in K (Naim kernel), it is symmetric, and with a, a' corkscrew points for z, w at the scale |z-w|, Theta(z,w) ~ G_Omega(a,a')/(g(a)g(a')) ~ rho(z,w)^{-2}, because
G_Omega(a,a') ~ 1 (Harnack chains; capacity density). The Hoelder estimate in (F3) for u = G_Omega(.,y), v = g, and (3.2) give (J2) for j := 2 pi Theta. Let A, B be disjoint clopen sets. The harmonic measure of Omega at x has the density
lim_{y->w} G_Omega(x,y)/g(y) with respect to mu, so u(x) = H1_A(x) = int_A lim_{y->w}(G_Omega(x,y)/g(y)) mu(dw). u vanishes on B, and the Riesz measures of u and g near B have the ratio lim u/g (boundary values; this follows from (F3), too). Since
Delta g = 2 pi mu, Delta u = 2 pi (int_A Theta(z,w) mu(dw)) mu(dz) on B. This is (J3) on B for f = 1_A. The total mass of Delta u is 0, hence Delta u(A) = - int_A int_{K\A} j; applying this to the parts of A gives (J3) on A. QED

**3.3 Dirichlet form and heat kernel.** Let (E,D(E)) be the trace on K of the Dirichlet form of planar Brownian motion, with mu as the time change measure: D(E) = {f in L^2(mu): f = u|_K quasi everywhere, u in the extended Dirichlet space},
E(f,f) = int |grad Hf|^2 dx dy. It is a regular Dirichlet form on L^2(mu) [CFY, Section 2], [CF]. Its strongly local part is the energy measure of Hf on the set K, that is int_K |grad Hf|^2 dx dy up to a factor [CFY, Theorems 2.10, 2.11]; this is 0, since K has Lebesgue measure 0. There is no killing, since E(1,1) = 0. By Lemma 2, E(1_A,1_B) = - int_A int_B j dmu dmu for disjoint clopen
A, B, hence
    E(f,f) = (1/2) int int (f(z)-f(w))^2 j(z,w) mu(dz)mu(dw).                                                          (3.3)
Averages over the balls of rho of radius -> 0 converge in the norm of (3.3) with j replaced by rho^{-2}, so Loc is dense in the set of all f with finite (3.3), and this set is D(E). The generator is -L (L >= 0 self-adjoint, equal to the operator in (J3) on
Loc). Let P_t = e^{-tL}.

(F4) [CK], [BGHH] P_t has a continuous kernel p_t(z,w) with respect to mu, p_t(z,w) ~ min(t^{-1}, t rho(z,w)^{-2}) for 0 < t <= 1, and p_t(z,w) ~ 1 for t >= 1. (j is a stable-like kernel of the order alpha = 1 on the 1-regular
ultrametric space (K,rho): [BGHH]. Or: (K,rho) has Assouad dimension 1, so it is bi-Lipschitz equivalent to a 1-set in R^2 [LM, Theorem 3.8], and [CK] applies since 1 < 2.) There is a Hunt process Y on K, conservative, with these transition densities.

**Lemma 3.** |p_t(z,w) - t j(z,w)| <= C t (t/rho)^beta rho^{-2} for 0 < t <= rho = rho(z,w).

*Proof.* Let D_z = {v: rho(v,z) < rho}, D_w = {v: rho(v,w) < rho}; these are disjoint clopen sets. By (F4), int rho(v,w)^beta p_u(v,w) mu(dv) <= C u^beta, and Y leaves D_z before the time u with probability <= C u/rho. Let sigma be the exit time from D_z. By the
strong Markov property and the Levy system of Y
    p_t(z,w) = E_z int_0^{t and sigma} int_{v not in D_z} j(Y_u,v) p_{t-u}(v,w) mu(dv) du .
For u < sigma and v in D_w, (J2) gives j(Y_u,v) = j(z,w)(1 + O((rho(Y_u,z)/rho)^beta) + O((rho(v,w)/rho)^beta)). Integrating, the part v in D_w is t j(z,w)(1 + O((t/rho)^beta)). For v outside D_z and D_w we have j(Y_u,v) <= C rho(z,v)^{-2} and
p_{t-u}(v,w) <= C t rho^{-2}; since int_{rho(z,v)>=rho} rho(z,v)^{-2} mu(dv) <= C/rho, this part is <= C t^2 rho^{-3}. QED

**Lemma 4.** Let Q be a clopen subset of K, mu(Q) > 0, and f_Q(z) = mu(Q)^{-1} int_Q log|z-X| mu(dX). Then f_Q is continuous, f_Q is in D(L), and L f_Q = 2 pi (1 - 1_Q/mu(Q)).

*Proof.* u(x) = mu(Q)^{-1} int_Q log|x-X| mu(dX) is continuous on C (mu(B) <= C(diam B)^c), harmonic off Q, and Hf_Q = u - g. So Hf_Q is bounded and continuous with Laplacian 2 pi (1_Q/mu(Q) - 1) mu, and int |grad Hf_Q|^2 = - int f_Q Delta Hf_Q is finite. So
f_Q is in D(E), and E(f_Q,phi) = - int phi d(Delta Hf_Q) = 2 pi int phi (1 - 1_Q/mu(Q)) dmu for phi in D(E). QED

## 4. The generator -L^{1+s} and the process Z

Let 0 < s < beta/2, and for z != w in K
    j_s(z,w) = (s/Gamma(1-s)) int_0^infty p_t(z,w) t^{-1-s} dt,     J(z,w) = kappa_s int_0^infty ( t j(z,w) - p_t(z,w) ) t^{-2-s} dt,   kappa_s = 1/Gamma(-1-s) > 0.
For lambda >= 0:  lambda^s = (s/Gamma(1-s)) int_0^infty (1-e^{-t lambda}) t^{-1-s} dt,   lambda^{1+s} = kappa_s int_0^infty (e^{-t lambda} - 1 + t lambda) t^{-2-s} dt.   (4.1)

**Lemma 5.** There is s_0 > 0 such that for 0 < s <= s_0:  J(z,w) ~ rho(z,w)^{-2-s} and j_s(z,w) ~ rho(z,w)^{-1-s} (constants depending on s). We fix such an s.

*Proof.* Let rho = rho(z,w). By (F4) int_0^infty p_t t^{-1-s}dt ~ rho^{-2} int_0^rho t^{-s}dt + int_rho^1 t^{-2-s}dt + 1 ~ rho^{-1-s}. For J split at t = rho. By Lemma 3 int_0^rho |tj-p_t| t^{-2-s}dt <= C rho^{-2-beta} int_0^rho t^{beta-1-s}dt <=
(2C/beta) rho^{-2-s}. By (F4) int_rho^infty p_t t^{-2-s}dt <= C rho^{-2-s}. And int_rho^infty t j t^{-2-s}dt = j rho^{-s}/s, which lies between (c/s)rho^{-2-s} and (C/s)rho^{-2-s} by (J1). The constants C, c, beta do not depend on s, so for small s the
last term dominates. QED

**Lemma 6.** The operator A = -L^{1+s} is the generator of the regular Dirichlet form (E_s,D_s) on L^2(mu) with E_s(f,f) = (1/2) int int (f(z)-f(w))^2 J(z,w) dmu dmu and D_s = {f: E_s(f,f) < infinity}.

*Proof.* The Dirichlet form of L^{1+s} has the domain D(L^{(1+s)/2}) and the value ||L^{(1+s)/2}f||^2 = sup_e I_e(f), I_e(f) = kappa_s int_e^infty ((P_t-1+tL)f,f) t^{-2-s}dt, by (4.1) and the spectral theorem (the integrand is >= 0; (Lf,f) means E(f,f)). It
is contained in D(E), since (1+s)/2 >= 1/2. For f in D(E), ((1-P_t)f,f) = (1/2) int int (f(z)-f(w))^2 p_t and (3.3) give I_e(f) = (1/2) int int (f(z)-f(w))^2 J_e(z,w), J_e = kappa_s int_e^infty (tj-p_t)t^{-2-s}dt. For e <= rho, J_e differs from J
by at most (2C/beta) kappa_s rho^{-2-s}, and for e >= rho, J_e >= kappa_s( j e^{-s}/s - C e^{-2-s} ) >= kappa_s (c/s - C) rho^{-2} e^{-s}. So, after decreasing s_0, 0 <= J_e <= C rho^{-2-s} and J_e -> J. If f is in D(L^{(1+s)/2}), Fatou's lemma gives
E_s(f,f) < infinity. Conversely, if E_s(f,f) < infinity, then f is in D(E) and sup_e I_e(f) <= C E_s(f,f) < infinity. The values agree by dominated convergence. Regularity: Loc is dense in D_s in the form norm, as for (3.3). QED

**The process Z.** By [CK], [BGHH] (stable-like kernel of the order alpha = 1+s in (1,2) on an Ahlfors 1-regular space) the form (E_s,D_s) belongs to a conservative Hunt process Z on K with a continuous transition density
    q_t(z,w) ~ min( t^{-1/(1+s)}, t rho(z,w)^{-2-s} )  (0 < t <= 1),    q_t ~ 1 (t >= 1).                                  (4.2)
Z is a pure jump process with the Levy kernel J(z,w)mu(dw). Since int_0^1 t^{-1/(1+s)}dt is finite, points are hit; every point of K is hit in finite time almost surely (K is compact and Z is recurrent).

**Lemma 7.** There are C, c > 0 such that for p in K, w != p and 0 < R <= 1:
(a) Let sigma be the exit time from the ball B(w,R) = {rho(.,w) <= R}, R < 1. Then P_w(sigma >= c R^{1+s}) >= 1/2, E_w sigma <= C R^{1+s}, and P_w(rho(Z_sigma,w) > uR) <= C u^{-1-s} for u >= 1.
(b) P_w(Z leaves B(p,R) before it hits p) <= C (rho(w,p)/R)^s.
(c) If z is not in B(w,R), then J(z,.) is constant up to a factor C on B(w,R). So given that Z jumps from z into B(w,R), the law of the landing point has a density ~ 1/R with respect to mu on B(w,R).
(d) Let rho(X,p) = r, B = B(X,c_4 r), c_4 < 1, and let w satisfy r <= rho(w,X) <= C_5 r, w != p. Then Z hits p before B with probability >= c, c = c(c_4,C_5).

*Proof.* (c) follows from Lemma 5, since rho(z,.) is constant on B(w,R). (a) P_w(sigma <= t) <= C t R^{-1-s} follows from (4.2) by the strong Markov property. The jump rate from any point of B(w,R) to K\B(w,R) is ~ R^{-1-s} (R < 1/C; for larger R change the
constants), and the rate for landing at a distance > uR is <= C (uR)^{-1-s}. (b) For f in D_s and balls B_k = B(w,2^{-k}r), r = rho(w,p), the averages satisfy |av_{B_k} f - av_{B_{k+1}} f|^2 <= C (2^{-k}r)^{-2} int int_{B_k x B_k} (f-f)^2 <= C (2^{-k}r)^s E_s(f,f); so f is
continuous and |f(w)-f(p)|^2 <= C r^s E_s(f,f). Let G be the Green function of Z killed at the exit from B(p,R) (zero outside), and f = G(.,p) - G(.,w). Then E_s(f,f) = f(p)-f(w), so f(p)-f(w) <= C r^s, that is
[G(p,p)-G(w,p)] + [G(w,w)-G(p,w)] <= C r^s, and both brackets are >= 0. Moreover 1/G(p,p) is the capacity of p in B(p,R), which is <= E_s(1_B,1_B) <= C R^{-s}, B = B(p,R). So P_w(exit before p) = (G(p,p)-G(w,p))/G(p,p) <= C(r/R)^s.
(d) By (a), (c) Z jumps from w, before it enters B, into B(p,eta r) with probability >= c(eta), eta < c_4/2 (B(p,eta r) and B are disjoint). From there it hits p before it leaves B(p,r/2) with probability >= 1 - C eta^s >= 1/2, by (b). QED

**Lemma 8.** Let X, y in K, y != X, B a closed ball of rho with X in B, y not in B, and T a stopping time <= the hitting time of a point. Let sigma be the entrance time into B. Then
    E_y f_X(Z_{sigma and T}) + 2 pi E_y int_0^{sigma and T} j_s(Z_u,X) du = f_X(y).                                       (4.3)
In particular f_X(Z) is a supermartingale as long as Z is outside B.

*Proof.* Let Q be a small ball with X in Q in B, and f_Q as in Lemma 4. h := L f_Q = 2 pi (1-1_Q/mu(Q)) is in Loc, hence in D(L) and in D(L^s). So f_Q is in D(L^{1+s}) and A f_Q = - L^s h = (2 pi/mu(Q)) L^s 1_Q. By (4.1), for z not in Q,
L^s 1_Q(z) = - int_Q j_s(z,w)mu(dw), so A f_Q(z) = - 2 pi (average of j_s(z,.) over Q) for z not in Q, and A f_Q is bounded on K. Since f_Q is continuous and the semigroup of Z is Feller, f_Q(Z_t) - int_0^t A f_Q(Z_u)du is a martingale. Stop it at
sigma and T (E T is finite because the state space is compact and hitting times of points have exponential tails) and let Q shrink to X. f_Q -> f_X uniformly on K \\ B; on B the convergence is in L^1(mu), and by Lemma 7(c) the law of Z_sigma on
{sigma <= T} has a bounded density on B. j_s(z,.) is continuous near X uniformly for z outside B. QED

## 5. Proof of (2.1)

Fix i with j < i < N, X = x_i, E = E_{i+1}, T = T_{i+1}, r = rho(X,E), t = rho(X,y) > 0. For w in K let |.| be the Euclidean distance. By (3.2)
    | log(|w-X|/|w'-X|) | <= C + C | log(rho(w,X)/rho(w',X)) |,   and |w-X| ~ |w'-X| if rho(w,X) ~ rho(w',X).              (5.1)
Let e(r) be the Euclidean size of the ball B(X,r), so that |w-X| ~ e(r) if rho(w,X) ~ r.

**Lemma 9.** There is C_0 (depending on K, s, ell) such that cost_i + ell p_i <= 0 whenever t >= C_0 r.

*Proof.* Let c_4 = 1/2, B = B(X,r/2), and let B^o = {rho(.,X) < r}; E does not meet B^o, and y is not in B^o. A *visit* begins when Z enters B and ends when Z leaves B^o. Let w_1, w_2, ... be the points where the visits before T begin, and N_X their number.
During a visit f_X(Z) changes in the mean by at most
    zeta(w) = E_w f_X(Z_e) - f_X(w) <= C + log(e(r)/|w-X|)   (e = end of the visit),                                       (5.2)
because of (5.1) and Lemma 7(a). Outside the visits we apply Lemma 8. Hence
    cost_i <= E sum_{k<=N_X} zeta(w_k) - 2 pi E int_0^T 1{rho(Z_u,X) >= r} j_s(Z_u,X) du.                                  (5.3)
Every visit begins with a jump into B from a point outside B, so by Lemma 7(c) the law of w_k, given that there is a k-th visit, has a density <= C/r on B with respect to mu. Since mu(D(X,h)) <= C(h/e(r))^c r for h <= e(r), the mean of
log(e(r)/|w_k-X|) is <= C. After a visit Z is at a point w with rho(w,X) >= r, with probability >= 1/2 at a distance <= C_5 r (Lemma 7(a)), and then with probability >= c it hits a nearest point p of E, rho(X,p) = r, before it enters B again (Lemma 7(d)). So
E N_X <= C P(N_X >= 1). To hit X, Z has to enter B; so p_i <= P(N_X >= 1). Altogether, with a_R := P_y( Z enters B(X,R) before T ),
    cost_i + ell p_i <= C (1+ell) a_r - c E int_0^T 1{rho(Z_u,X) >= r} rho(Z_u,X)^{-1-s} du.                              (5.4)
Let b_k = (2^k r)^{-1-s} E int_0^T 1{2^k r <= rho(Z_u,X) < 2^{k+1} r} du, k = 0,1,2,... . For 0 <= m with 2^{m+1} r <= t the point y is outside B(X,2^m r), and Z can enter this ball only by a jump. By Lemma 5 the rate of the jumps from z into it,
rho(z,X) >= 2^k r, k >= m, is <= C 2^m r (2^k r)^{-2-s}. (For z at a distance in (2^m r, 2^{m+1}r) take k = m.) So
    a_r <= a_{2^m r} <= C sum_{k>=m} 2^{m-k} b_k .                                                                       (5.5)
Sum over all m with 1 <= 2^m <= t/(2r): there are at least log_2(t/r) - 2 of them, and we obtain (log_2(t/r) - 2) a_r <= 2C sum_{k>=0} b_k. The integral in (5.4) is >= c sum b_k. Hence
cost_i + ell p_i <= [ C(1+ell) - c' (log_2(t/r)-2) ] a_r <= 0 if t/r is large. QED

**Lemma 10.** If t < C_0 r, then cost_i + ell p_i <= C + log^+( e(r)/|y-X| ).

*Proof.* Let p in E with rho(X,p) = r. For w in K with rho(w,X) <= C_0 r Lemma 7(b) gives P_w(Z leaves B(X,2^k r) before T) <= C 2^{-ks} for all k >= 0 (note that B(X,2^k r) = B(p,2^k r)); hence P_w(rho(Z_T,X) > 2^k r) <= C 2^{-ks}.
So by (5.1) E_y f_X(Z_T) <= log e(r) + C. And f_X(y) = log|y-X|, which is >= log e(r) - C if t >= r. p_i <= 1. QED

*End of the proof.* By Lemma 9 only the indices i with rho(x_i,y) < C_0 rho(x_i,E_{i+1}) contribute to (2.1). If i < k are two of them with rho(x_i,y), rho(x_k,y) in [2^{-m},2^{1-m}), then rho(x_i,x_k) >= rho(x_i,E_{i+1}) > 2^{-m}/C_0. Since (K,rho,mu) is
1-regular, there are at most C of them for each m. By (3.2) rho(x_i,y) >= c |x_i-y|^C >= c delta^C, so there are at most C log(1/delta) such indices i in all. If the logarithm in Lemma 10 is larger than a constant C_7, then |y-x_i| is much smaller than
the distance of x_i to E_{i+1}, so dist(y,E_i) = |y-x_i| and dist(y,E_{i+1}) >= c e(r) (Euclidean distances), and log^+(e(r)/|y-x_i|) <= C + log( dist(y,E_{i+1})/dist(y,E_i) ). These terms telescope, and dist(y,E_i) >= delta. So the sum in (2.1) is
<= C log(1/delta). QED

## 6. Remarks

1. By [MM, Theorem 3] the compact sets that are uniformly perfect and uniformly disconnected are exactly the quasiconformal images (under quasiconformal maps of the plane) of the middle-third Cantor set. So Theorem 1 holds for all of them.
2. The greedy property is used only through h_i >= 0 on K and h_i(x_i) <= ell. The bound D(j,N) <= C log(1/delta) holds for every delta-separated sequence with these two properties.
3. The formula A f_X = -2 pi j_s(.,X) is general: it needs only that -L^{1+s} generates a Markov process for some s > 0. For curves it fails in general, because the two sides of the curve carry different (for fractal curves mutually singular) harmonic
measures, and paths that use first one side and then the other are not dominated by the one-step kernel. That is why polygons and graphs were treated by another process in constructor_B2.md. Quasicircles remain open.
4. The number s_0(K) is not explicit and can be very small (Section 7), so the exponent C in Theorem 1 that comes out of the proof is huge. Nothing is claimed about its size.

## 7. Numerical checks (evidence only; code_B/dust_*.py, log items 109-117)

Four-corner Cantor sets with 4^m points (level m), point charges of radius 0.04 (minimal distance); one run per case.
(a) The identity A f_X(z) = -2 pi j_s(z,X) holds with relative errors 1e-8 ... 1e-13.
(b) Lemma 5. Minimum over all pairs of J rho^{2+s} (it has to stay above a positive constant when m grows):

| ratio, s | m = 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| 0.20, 0.02 | 3.53 | 1.48 | 1.14 | 0.90 | 0.84 |
| 0.20, 0.05 | 3.65 | 1.45 | 1.08 | 0.85 | 0.78 |
| 0.20, 0.10 | 3.69 | 1.37 | 0.93 | 0.72 | 0.62 |
| 0.20, 0.20 | 3.62 | 1.04 | 0.39 | **-0.56** | **-2.01** |
| 0.33, 0.002 | 2.96 | 0.82 | 0.30 | 0.12 | 0.09 |
| 0.33, 0.005 | 2.98 | 0.81 | 0.30 | 0.11 | 0.08 |
| 0.33, 0.010 | 3.00 | 0.80 | 0.29 | 0.10 | **-6.02** |

So s = 0.2 is NOT admissible for the ratio 0.20, although all entries are positive for m <= 4; a test on few levels is misleading. For s <= 0.05 the decrease slows down, but the limit is not reached at m = 6.
For the ratio 0.33, s = 0.01 fails only at m = 6; for s = 0.005 the minimum for one of the generations falls from 0.54 (m = 5) to 0.12 (m = 6), so it may fail for larger m; s = 0.002 looks stable (0.55, 0.52). For the ratio 0.45: negative entries for s = 0.005 with 256 points; there no admissible s was found numerically. The theorem gives only existence.
(c) The upper bound of j between two adjacent clusters (J1): ratio 0.20: 42, 104, 149, 167, 172; ratio 0.33: 147, 2758, 12790, 23511, 29763 for m = 2,...,6. The increments decrease, as they should, but for the ratio 0.33 the constant is very large.
(d) Total positive cost, ratio 0.20, s = 0.05 (all rates positive), m = 2, 3, 4, 5: random order 1.73, 7.58, 14.66, 21.55; near first 3.21, 10.24, 19.80, 29.11; far first 0.50, 0.61, 0.63, 0.63; lexicographic 3.15, 8.62, 16.17, 22.02: about linear in m, as (2.1) says.
(The run for s = 0.2, m = 5 is not evidence, because rates were negative.)

## 8. Literature used

[Ai] H. Aikawa, Boundary Harnack principle and Martin boundary for a uniform domain, J. Math. Soc. Japan 53 (2001), 119-135. [AH] H. Aikawa, K. Hirata, Doubling conditions for harmonic measure in John domains, Ann. Inst. Fourier 58 (2008), no. 2.
[BGHH] A. Bendikov, A. Grigor'yan, E. Hu, J. Hu, Heat kernels and non-local Dirichlet forms on ultrametric spaces, Ann. Sc. Norm. Super. Pisa 22 (2021). [CF] Z.-Q. Chen, M. Fukushima, Symmetric Markov Processes, Time Change, and Boundary Theory,
Princeton 2012. [CFY] Z.-Q. Chen, M. Fukushima, J. Ying, Traces of symmetric Markov processes and their characterizations, Ann. Probab. 34 (2006), 1052-1102. [CK] Z.-Q. Chen, T. Kumagai, Heat kernel estimates for stable-like processes on d-sets,
Stochastic Process. Appl. 108 (2003), Theorem 1.1. [DS] G. David, S. Semmes, Fractured Fractals and Broken Dreams, Oxford 1997. [LM] J. Luukkainen, H. Movahedi-Lankarani, Minimal bi-Lipschitz embedding dimension of ultrametric spaces, Fund. Math. 144
(1994), Theorem 3.8. [MM] P. MacManus, Catching sets with quasicircles, Rev. Mat. Iberoamericana 15 (1999), Theorems 1 and 3.
Status: the statements of [MM], [Ai], [AH, Theorem 1.2], [CFY], [CK], [LM] were read in the papers on Dec 30, 2026 (statements only, not the proofs). [BGHH] was opened, but no theorem number was noted. [CF] and [DS] are cited from memory and are not needed for the proof.
[Ai] and [AH] are formulated for bounded domains and small radii; the passage to Omega (localisation in a large disc, pole at infinity) is routine but is not written out here.

## 9. Steps that an auditor should attack first

1. Lemma 2: the existence, size and Hoelder continuity of the Naim kernel, and (J3). 2. (3.3): no local part of the trace form, and that Loc is dense. 3. Lemma 3 (one big jump). 4. Lemma 5: positivity of J for small s. 5. Lemma 6: identification of the domain.
6. Lemma 8: the limit Q -> X. 7. Lemma 9: (5.5) and the summation over m; this is the heart of the proof. 8. Lemma 7(b), (d). 9. Lemma 1. 10. (F3): the localisation and the pole at infinity.

## 10. Proposed text for the problem sheet (LaTeX)

```latex
\textbf{Cantor sets.} Let $K\subset\mathbb C$ be compact, uniformly perfect and uniformly disconnected; equivalently, $K$ is the image of the
middle-third Cantor set under a quasiconformal map of the plane. Then for every $\tau$-Leja sequence of $K$ we have $\Lambda_n\le Cn^C$ and
$|w_n'(x_k)|\ge n^{-C}\|w_n\|_K$ for $0\le k<n$, $n\ge2$. If $L$ is the Dirichlet-to-Neumann operator of $\mathbb C\setminus K$ with respect to the
equilibrium measure, then for small $s>0$ the operator $A=-L^{1+s}$ generates a Markov process on $K$, and $A\log|X-\cdot|=-2\pi j_s(\cdot,X)<0$
off $X$ for all $X\in K$; the reference measures are the hitting distributions of this process. (Proved by one constructor, with cited theorems on
boundary Harnack inequalities and heat kernels; not yet audited.)
```
