Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of `basins-at-maximum-order` (problem N067, part (b))

Written from `blind_statements_A.md` alone (md5 1fde65a89d15407a77d7e61112bc33cb). Started Tuesday 22 December 2026, 04:37 PT. First complete version 05:03 PT, this version 05:36 PT. No hints file exists.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Statement 1: P0{M >= m} >= e^{-Cm} for all m >= 1 | VALID, complete proof | Sections 1-6 |
| Statement 2: P0{\|A(p)\| >= a} >= e^{-Ca} for all a >= 1 | VALID, complete proof | Sections 2-6 |
| Statement 3 (deterministic) | VALID, complete proof | Section 3 |

No corrections to the statements are needed. Statement 1 follows from Statement 2 (Section 1).

**Disclosure.** The file contains the three statements one after the other, and I read it in one piece at 04:37 PT. So I knew Statement 3 before I had solved Statement 1, although the file asks to read it later. The reduction to Statement 2, the tree and the balance of the costs in Section 1 do not use it. The function at a junction in Section 3 (an n-th root, corrected by a polynomial in z^2) is suggested by its formulation. The proof below needs more than Statement 3: control in a complex neighbourhood, and a drift that dominates the errors.

**Outside results used:** the Brunn-Minkowski inequality, the Hahn-Banach and Riesz theorems, and the facts listed in the statements file (area pi of the basins, stationarity).

## 1. Statement 2 implies Statement 1

Almost every point z of A(p) lies in a basin B(a), since the basins cover the plane up to a null set. The gradient curve through z converges to p backwards and to a forwards, and all its points lie in B(a). So p is in the closure of B(a). Hence A(p) is, up to a null set, contained in the union of the M(p) basins whose closures contain p. All basins have area pi, so
 |A(p)| <= pi M(p).   (1.1)
Therefore P0{M >= m} >= P0{|A(p)| >= pi m} >= e^{-C pi m} by Statement 2.

**Idea of the proof of Statement 2.** We construct an entire function F whose potential has a tree of ridges, with a maximum at the root, such that U decreases along every ridge away from the root. A neighbourhood V of the tree then lies in A(p). The branches of generation i (counted from the leaves) have length about r^i, and there are b^{k-i} of them, b >= r^2/4. So most of the length is in the leaves. A branch of generation i may lie as high as U = 2i, and f has to be controlled there with precision about r^{-i}. This costs C e^{4i} + C i^2 per unit length, and
 sum_i b^{k-i} r^i (e^{4i} + i^2) <= C b^k,
which is of the order of |V|. The total drop of U along a path from the root to a leaf is of order k, but it is paid only where there are few branches.

## 2. The probability of a tube

EX is the expectation. For entire g let [g](z) = |g(z)| e^{-|z|^2/2}, U_g = log[g], ||g||^2 = (1/pi) int [g]^2 dA. For w in C let (T_w g)(z) = e^{z conj(w) - |w|^2/2} g(z-w), and (R_t g)(z) = g(e^{-it} z). Then [T_w g](z) = [g](z-w), T_w T_v = (unimodular constant) T_{w+v}, R_t T_w = T_{e^{it}w} R_t. The law of f is invariant under T_w (compare covariances).

**Lemma 2.1 (Sidak).** For jointly Gaussian centred real X_1,...,X_N and c_i > 0: P(|X_i| <= c_i for all i) >= prod P(|X_i| <= c_i).
*Proof.* Induction on N. Write X_j = alpha_j X_1 + Y_j, j >= 2, with (Y_j) independent of X_1, and Th(t) = P(|alpha_j t + Y_j| <= c_j, j >= 2). Th is even, and it does not increase with |t| (a case of Anderson's inequality). Indeed, the law of (Y_j) has a density on a linear space H, its support, and the density is an integral of indicators of ellipsoids L in H centred at 0. So it is enough to see that the volume |L n (K+tv)| in H does not increase for t >= 0, where K is the box {|y_j| <= c_j} and v = -(alpha_j). For 0 <= s <= 1,
 L n (K+stv) contains (1+s)/2 (L n (K+tv)) + (1-s)/2 (L n (K-tv)),
and the last two sets have the same volume by symmetry. So |L n (K+stv)| >= |L n (K+tv)| by the Brunn-Minkowski inequality.
Now P(all) = EX 1(|X_1| <= c_1) Th(X_1) >= P(|X_1| <= c_1) EX Th(X_1) by Chebyshev's association inequality, because both factors are non-increasing functions of |X_1|; EX Th(X_1) = P(|X_j| <= c_j, j >= 2). QED

**Lemma 2.2.** Let ||F|| < oo, let Z be a finite subset of Z[i] and t_z in (0,1] for z in Z. Then
 P( [f-F] <= t_z on the closed disc B(z,1) for all z in Z ) >= exp( -||F||^2 - C sum_{z in Z} (1 + log^2(1/t_z)) ).
*Proof.* Let K be the symmetric set of the entire g with [g] <= t_z on B(z,1), z in Z, and F = sum alpha_k z^k/sqrt(k!), sum |alpha_k|^2 = ||F||^2. The density of the law of (xi_k - alpha_k) gives P(f-F in K) = EX 1(f in K) exp(-||F||^2 - 2 Re sum xi_k conj(alpha_k)). Averaging over xi and -xi we get P(f-F in K) >= e^{-||F||^2} P(f in K).
For z in Z write T_{-z} f = sum_l eta_{z,l} w^l/sqrt(l!); for fixed z the eta_{z,l} are independent standard complex Gaussian variables, and all of them are jointly Gaussian. For |w| <= 1, [f](z+w) <= sum_l |eta_{z,l}|/sqrt(l!). Let c_0 = (sum_l 2^l/sqrt(l!))^{-1}. If |eta_{z,l}| <= c_0 t_z 2^l for all l, then [f] <= t_z on B(z,1). By Lemma 2.1 for real and imaginary parts (finitely many of them, then a limit), P(f in K) >= prod_{z,l} P(|Re eta| <= u_{z,l})^2 with u_{z,l} = c_0 t_z 2^l/sqrt(2). Here P(|Re eta| <= u) >= 0.4u for u <= 1 and >= 1-e^{-u^2} for u >= 1. The factors with u_{z,l} <= 1 are O(1+log(1/t_z)) in number and their product is >= exp(-C(1+log^2(1/t_z))); the product of the others is >= c. QED

## 3. The function at a junction; Statement 3

Let n >= 1 be an integer and h in [1,3]. In the strip |Im w| < pi/n put
 Psi(w) = e^{w/2} (1+e^{-n(h+w)})^{1/n} = e^{-h-w/2} (1+e^{n(h+w)})^{1/n}  (principal powers),   phi(w) = Psi(w) - e^{w/2} - e^{-h-w/2}.
The two expressions agree for real w, hence in the strip. Psi(w) is the n-th root of e^{nw/2} + e^{-nh-nw/2}.

**Lemma 3.1.** For all n and d > 0 there is a finite set of real polynomials such that for every h in [1,3] one of them, p, satisfies |p(w) - phi(w)| <= d e^{|w|/8} for |Im w| <= 1/n.
*Proof.* *Decay.* For |Im w| <= 2/n the numbers 1+e^{-n(h+w)} and 1+e^{n(h+w)} stay away from 0, because 2 < pi. For Re w >= 0, |(1+v)^{1/n}-1| <= C|v| with v = e^{-n(h+w)} gives |Psi - e^{w/2}| <= C e^{Re w/2 - n Re w} <= C e^{-Re w/2}. For Re w <= -h we get in the same way |Psi - e^{-h-w/2}| <= C_n e^{|Re w|/2 - n|Re w|} <= C_n e^{-|Re w|/2}. So |phi(w)| <= C_n e^{-|Re w|/2} for |Im w| <= 2/n. Shifting the contour we see that phi^(t) = (1/2pi) int phi(u) e^{-itu} du satisfies |phi^(t)| <= C_n e^{-2|t|/n}, and phi(w) = int phi^(t) e^{itw} dt for |Im w| <= 1/n.
*Density.* Let S = {|Im w| <= 1/n} and let Y be the Banach space of continuous g on S with g(w)e^{-|w|/8} -> 0 at infinity, with the norm sup |g|e^{-|w|/8}. A bounded functional on Y is g -> int g dnu with a measure nu, int e^{|w|/8} d|nu| < oo. Suppose that it vanishes on all polynomials. H(t) = int e^{itw} dnu(w) is analytic for |Im t| < 1/8, since |e^{itw}| <= e^{|Im t||w| + |Re t|/n}, and all its derivatives at 0 vanish. So H = 0, and int phi dnu = int phi^(t) H(t) dt = 0 by Fubini's theorem. By the Hahn-Banach theorem phi is in the closure of the polynomials. Since phi(conj w) = conj phi(w), we may replace p(w) by (p(w)+conj p(conj w))/2, which has real coefficients.
*Uniformity.* The map h -> phi_h from [1,3] to Y is continuous (joint continuity and the uniform decay). A polynomial that is good for h with d/2 is good with d for all h' near h. Use compactness of [1,3]. QED

**Proof of Statement 3.** Let h, delta be given; choose n large, then d small, and p by 3.1. As e^{z^2/2}+e^{-h-z^2/2}+phi(z^2) = Psi(z^2), J(z) = Psi(z^2) + (p-phi)(z^2) if |Im z^2| <= 1/n. For real x
 J(x)e^{-x^2/2} = 1 + e_1(x) + e_2(x),  e_1 = (1+e^{-n(h+x^2)})^{1/n} - 1 in [0, e^{-n(h+x^2)}],  e_2 = (p-phi)(x^2)e^{-x^2/2},  |e_2| <= d e^{-3x^2/8}.
Moreover |e_1'| <= 2|x|e^{-n(h+x^2)}, and by Cauchy's estimate |(p-phi)'(x^2)| <= n d e^{(x^2+1)/8}, so |e_2'| <= C n d (1+|x|) e^{-3x^2/8}. Since u(x) = log|1+e_1+e_2|, we get |u|+|u'| <= C(e^{-n} + nd) e^{-x^2/4} <= delta e^{-x^2/4}, if e^{-n} <= c delta and nd <= c delta.
On the imaginary axis J(iy)e^{-y^2/2} = (e^{-ny^2}+e^{-nh})^{1/n} + (p-phi)(-y^2)e^{-y^2/2}. The first term is at least e^{-3} and the second one is at most d e^{-3y^2/8}. Taking logarithms we get the second claim if 2e^3 d <= delta. QED

## 4. The function F

**4.1 Parameters.** C, c > 0 denote absolute constants that do not depend on any of the parameters. The parameters are chosen in the following order, each one depending only on the previous ones; in the end all of them are absolute constants.
- r, a large integer; q = floor(r^2/6) - 1, b = 2q (so b >= r^2/4), kappa = 1/(4(q+1)), kappa' = kappa^{3/2}, n = ceil(4 log(1/kappa)), beta = 1/(8n). Large r means small kappa. We need finitely many inequalities of the form C kappa^{1/2} n <= 1/100, and n >= 4, 2e^4 r <= b/2 (the last one holds for r >= 16e^4).
- The finite set of polynomials of Lemma 3.1 for this n and d = kappa^3; C_p >= 1 with [p(z^2)](z) <= C_p e^{-|z|^2/3} for all p in the set.
- R, large;  w_0 = beta/R.
- c_* in (0,1), small.
- X, large;  l_i = X r^{i+1} for i >= -1;  eps_i = 1/(8 l_i);  eta_i = c_*/l_i;  s_i = 6 l_{i-2} for i >= 1.
- a_i = e^{2i}.
For i >= 1 let x_{i,j} = j s_i, 1 <= j <= q; so (q+1)s_i <= l_i. For i = 0 there are no points x_{0,j}. k >= 0 is the number of generations; no parameter depends on k.

**4.2 Ridges.** Let gam(z) = (2pi)^{-1/2} e^{-z^2/2}; let P4 and P5 be the distribution functions of the normal laws with mean 0 and variance 4 and 5, and p5 = P5', p5(z) = e^{-z^2/10}/sqrt(10 pi). For |s| <= 2l_i put
 c_i(s) = 1 - kappa sum_j [P4(s-x_{i,j}) + P4(-s-x_{i,j})] - kappa' [P4(s-2)+P4(-s-2)] - eps_i|s|,
 C_i(z) = int_{-2l_i}^{2l_i} c_i(s) gam(z-s) ds,   B_i(z) = (2pi)^{-1/2} int c_i(s) e^{zs-s^2/2} ds = e^{z^2/2} C_i(z).
As P4(s-x)+P4(-s-x) <= 1 for x >= 0, 1/2 <= c_i <= 1. C_i is entire, even, and real on both axes. From |e^{zs-s^2/2}| e^{-|z|^2/2} = e^{-|z-s|^2/2} we get
 [B_i](z) <= exp(-dist(z,[-2l_i,2l_i])^2/2).   (4.1)
The convolution of P4(.-x) with gam is P5(.-x). So for |Re z| <= l_i+R+3, |Im z| <= R+3
 C_i'(z) = - kappa sum_j [p5(z-x_{i,j}) - p5(z+x_{i,j})] - kappa'[p5(z-2)-p5(z+2)] - eps_i m_0(z) + th_i(z),   (4.2)
m_0(z) = int sgn(s) gam(z-s) ds, m_0' = 2gam, and th_i comes from the truncation: |th_i|, |th_i'| <= e^{-l_i} if X is large. Let
 d_i(x) = kappa sum_j p5(|x|-x_{i,j}) + kappa' p5(|x|-2) + eps_i   (the drift).
For |x| <= l_i+1, |y| <= 1, z = x+iy:
 0.45 <= |C_i(z)|, C_i(x) in [0.49,1], |C_i'(z)| <= 3 d_i(x), |C_i''(z)| <= C kappa;   (4.3)
 C_i'(x) <= -d_i(x)/2 for real x in [1,l_i+1].   (4.4)
For (4.4) note that p5(x-t)-p5(x+t) = p5(x-t)(1-e^{-4xt/10}) >= 0.55 p5(x-t) for x >= 1, t >= 2, and m_0(x) >= 0.68 for x >= 1.

**4.3 The tree.** An edge e has a generation i(e) in {0,...,k}, a centre c_e and a direction t_e in {0, pi/2}. The root has generation k, centre 0 and direction 0. An edge e of generation i >= 1 has b children, of generation i-1, with the centres c_e +- e^{it_e} x_{i,j} and the direction orthogonal to t_e. So there are b^{k-i} edges of generation i. Let G_e = {c_e+e^{it_e}s: |s| <= 2l_{i(e)}} and G_e^0 the part |s| <= l_{i(e)}. e^- is the parent of e. Edges are adjacent if one is the parent of the other.
*Geometry.* (a) In the coordinates c_e+e^{it_e}(s+iu) all G_f, f in the subtree of e, lie in the rectangle |s| <= 2l_i, |u| <= 2l_{i-1}, i = i(e) (for i = 0 in G_e). Induction: the rectangle of a child lies in |u| <= 2l_{i-1}, |s -+ x_{i,j}| <= 2l_{i-2}, and l_i+2l_{i-2} <= 2l_i.
(b) So the rectangles of two children of e have a distance of at least s_i-4l_{i-2} = 2l_{i-2}.
(c) If e has generation i >= 2, a grandchild has |u| >= s_{i-1} = 6l_{i-3} at its centre, and its subtree lies in |u| >= 4l_{i-3}. So G_e has a distance of at least 4l_{i-3} from G_f for all descendants f that are not children.
(d) Hence, with D_i := 2 l_{max(i-3,-1)} = 2X r^{max(i-2,0)}: dist(G_e,G_f) >= D_{max(i(e),i(f))} if e != f are not adjacent. (If one is an ancestor of the other use (c); otherwise use (b) at the last common ancestor.) In particular different edges of the same generation have a distance of at least 2X >= 1.

**4.4 Definition of F.** For an edge e let S_e = T_{c_e}R_{t_e}, and for e != root S'_e = T_{c_e}R_{t_{e^-}} (the frame of the junction at c_e: the parent lies on the real axis, e on the imaginary axis). For real x, T_{-x}B_i(z) = e^{z^2/2}C_i(z+x). So, if c_e = c_{e^-}+e^{it_{e^-}}x, x = +-x_{i+1,j}, i = i(e), there are unimodular mu_e with
 S_{e^-}B_{i+1} = mu_e S'_e[e^{z^2/2}C_{i+1}(z+x)],   S_eB_i = S'_e[e^{-z^2/2}C_i(-iz)].
Put om_root = 1, om_e = om_{e^-}mu_e, A_e = a_{i+1}C_{i+1}(x), h_e = log(A_e/(a_iC_i(0))) = 2+log(C_{i+1}(x)/C_i(0)). By (4.3) h_e lies in [1,3]. Let p_e be a polynomial from the finite set that is good for h_e, and
 F = sum_e om_e a_{i(e)} S_e B_{i(e)} + sum_{e != root} om_e A_e S'_e[p_e(z^2)].
So in the frame S'_e the terms of e^-, of e, and the polynomial of e add up to om_e A_e times
 e^{z^2/2} g_1(z) + e^{-h_e-z^2/2} g_2(z) + p_e(z^2),   g_1(z) = C_{i+1}(z+x)/C_{i+1}(x),  g_2(z) = C_i(-iz)/C_i(0).   (4.5)

**4.5 The norm.** By (4.1), A_e <= e^2a_{i(e)} and c_e in G_e, [F] <= C(C_p) sum_i a_i v_i, v_i(z) = sum_{i(e)=i} exp(-dist(z,G_e)^2/3). By (d) v_i <= C, so int v_i^2 <= C int v_i <= C l_i b^{k-i}. With (sum_i a_iv_i)^2 <= 2 sum_i 2^i a_i^2 v_i^2 we get
 ||F||^2 <= C(C_p) sum_i 2^i e^{4i} b^{k-i} X r^{i+1} <= C(C_p) X r b^k sum_i (2e^4r/b)^i <= C_1 b^k,   (4.6)
where C_1 depends only on the parameters.

**4.6 Remote terms.** Let z be within the distance R+3 of G_e^0. By (d) and (4.1) the number of edges f of generation j with dist(z,G_f) <= t is at most C(1+t)^2. So the sum of [ . ](z) over all terms of F, except the beams of e and of the edges adjacent to e and the polynomials of e and of its children, is at most
 C C_p sum_j a_j exp(-D_{max(i(e),j)}^2/13) <= a_{i(e)} eta_{i(e)}/8,   (4.7)
if X is large. (The polynomial of e^-, if e^- is not the root, sits at c_{e^-}, at a distance >= s_{i(e)+1} from G_e. D_j grows geometrically for j >= 2, so the sum is at most C a_i exp(-D_i^2/26), i = i(e), and D_i >= 2X r^{max(i-2,0)}, eta_i = c_*/(X r^{i+1}).) In the same way, for |z-c_e| <= R+2 and e != root, all terms of F except the beams of e and e^- and the polynomial of e add up to at most a_{i(e)} eta_{i(e)}/8, since every other edge is not adjacent to e or not adjacent to e^-.

## 5. The trap

Let N_e = {z: dist(z,G_e^0) <= R+3}. From now on let f = F+g, where g is entire and
 [g] <= eta_{i(e)}/4 on N_e for every edge e.   (5.1)
Let V be the union of the strips {c_e+e^{it_e}(s+iu): |s| < l_{i(e)}, |u| < w_0} over all edges and of the crosses {c_e+e^{it_{e^-}}(x+iy): |x|,|y| <= R, |xy| < beta} over all e != root. Since beta/R = w_0, the strips of e and e^- lie in the cross inside the square |x|,|y| <= R, and the pieces fit together at |x| = R and |y| = R; by (d) no other edge comes near. V is open.

**Proposition 5.1.** If the parameters are chosen suitably, then for every such f: f != 0 on the closure of V; at every boundary point of V the vector grad U_f points into V; U_f has exactly one critical point p in the closure of V, |p| < 3, and p is a nondegenerate local maximum.

*Consequence:* V is contained in A(p). Indeed, a solution of z' = grad U_f(z) that starts in V stays in the closure of V, so it exists for all times, and U_f increases along it. Its limit points are critical points in the closure of V. So it converges to p. Hence |A(p)| >= |V|, and V contains for each of the b^k edges of generation 0 the two rectangles R < |s| < l_0, |u| < w_0 of its strip, all disjoint:
 |A(p)| >= c_V b^k,   c_V = 4w_0(l_0-R) > 0.   (5.2)

**5.1 Straight parts.** In the frame of an edge e of generation i let Xi be the set of its junctions: the points +-x_{i,j}, and 0 if e != root. Let z = x+iy, |x| <= l_i, |y| <= w_0, |x-t| >= R for all t in Xi, and |x| >= 1. By symmetry let x >= 1. For |v-z| <= 1/2 we have f = om_e a_i S_e[e^{v^2/2}C_i(v)(1+E(v))] with an analytic E. The leading term has [ . ] >= 0.45 e^{-1} a_i >= 0.16 a_i. The children and their polynomials are at most e^{-2}a_i exp(-(Re v-t)^2/2) and a_i C_p exp(-(Re v-t)^2/3), t = +-x_{i,j}; the parent and the polynomial of e are at most e^2 a_i exp(-(Re v)^2/2) and e^2 a_i C_p exp(-(Re v)^2/3). With (4.7) and (5.1)
 |E(v)| <= 100 C_p sum_{t in Xi} exp(-(Re v-t)^2/3) + 3 eta_i.
By Cauchy's estimate |E'(z)| <= C C_p sum_t e^{-(x-t)^2/4} + 6 eta_i. If R is large and c_* is small, then |E| <= 1/2 and
 |E'/(1+E)|(z) <= min(d_i(x)/25, w_0/4).   (5.3)
Here we use p5(x-t) = c e^{-(x-t)^2/10}, 1/10 < 1/4, p5(x-2) >= p5(x) for x >= 1, 6 eta_i = 48 c_* eps_i <= d_i(x)/100, and eta_i <= c_*.
Since (U_x - iU_y) = G'/G - conj z for U = log|G| - |z|^2/2,
 U_x = Re W,  U_y = -2y - Im W,  W = C_i'/C_i + E'/(1+E).   (5.4)
C_i'/C_i is real on the real axis and its derivative is at most C kappa in modulus. So |Im(C_i'/C_i)(z)| <= C kappa |y|.
*Long sides.* For |y| = w_0: -sgn(y)U_y >= (2-C kappa)w_0 - w_0/4 > 0.
*No critical points.* If grad U = 0, then U_y = 0 gives |y| <= d_i(x)/25. So by (4.4) U_x <= C_i'(x)/C_i(x) + C kappa|y| + d_i(x)/25 <= -d_i(x)/2 + C kappa d_i(x) + d_i(x)/25 < 0, a contradiction.

**5.2 The centre of the root.** Let e be the root, |x| <= 2, |y| <= w_0. There are no junctions within the distance s_k-2 (none at all for k = 0). As in 5.1, |E|, |E'|, |E''| <= C eta_k if X is large. From (5.4) U_xx = Re W', U_xy = -Im W', U_yy = -2 - Re W'. By (4.2), for real x in [-2,2]
 -kappa' [p5'(x-2)-p5'(x+2)] = -kappa' [ (2-x)/5 p5(x-2) + (2+x)/5 p5(x+2) ] <= -0.028 kappa',
and -2 eps_k gam(x) < 0; the terms with kappa and th_k are exponentially small in X. So Re C_k'' <= -0.02 kappa' for |y| <= w_0, if w_0 is small. As |C_k'| <= C kappa' here, Re W' <= -0.01 kappa' + C kappa'^2 + C eta_k <= -0.005 kappa' and |W'| <= C kappa'. Hence U_xx < 0, U_yy <= -1, and U_xxU_yy - U_xy^2 >= 0.005 kappa' - C kappa'^2 > 0. U is strictly concave on this rectangle. So it has at most one critical point there, a nondegenerate local maximum.

**5.3 Ends.** Let |s| = l_i, |y| <= w_0; by symmetry s = l_i. All junctions and the point 2 have a distance of at least min(s_i, l_i-2) from s (for i = 0: l_0-2). So for large X all terms in (4.2) except -eps_i m_0(z) are at most eps_i/100, and m_0(z) = 1+O(e^{-l_i^2/3}). By the bound for E' in 5.1, |E'/(1+E)| <= eps_i/50 if c_* is small and X is large. So U_s = Re W < 0 there: the gradient points into V.

**5.4 Crosses.** Let e != root, i = i(e)+1 >= 1 the generation of e^-. We use the frame S'_e; replacing z by -z if necessary we may assume that c_e is at +x_{i,j} on e^-. So U decreases along the parent in the direction +x. By (4.5), 4.6 and (5.1), f = om_e A_e S'_e G with
 G(z) = e^{z^2/2}g_1(z) + e^{-h-z^2/2}g_2(z) + p(z^2) + e_0(z),   [e_0] <= eta := eta_{i-1} for |z| <= R+2.
By (4.2), with kappa_1 = kappa/C_i(x_{i,j}) in [kappa, 2.1kappa], kappa_2 = kappa'/C_{i-1}(0) in [kappa', 2.1kappa'] and M(v) = P5(v-2)+P5(-v-2)-2P5(-2),
 g_1 = 1 - kappa_1(P5(z)-1/2) + r_1,   g_2 = 1 - kappa_2 M(-iz) + r_2,   r_1(0) = r_2(0) = 0,  |r_1'|, |r_2'| <= eta' for |z| <= R+2,
where eta' -> 0 as X -> oo while the other parameters are fixed.

*Notation.* Let D = {|z| <= R+2, |Im z^2| <= 1/n}, zeta = n(h+z^2), so |Im zeta| <= 1 in D, and
 Q = 1/(1+e^{-zeta}) = Q_r+iQ_i,  q_1 = (1+e^{-zeta})^{-1/n},  q_2 = (1+e^{zeta})^{-1/n},  J_0(z) = Psi(z^2) = e^{z^2/2}/q_1 = e^{-h-z^2/2}/q_2.
For |Im zeta| <= 1 we have |1+e^{+-zeta}| >= max(1, e^{+-Re zeta}/2). Therefore in D
 |q_1| <= min(1, 2e^{h+x^2-y^2}), |q_2| <= min(1, 2e^{-h-x^2+y^2}), |Q| <= min(1, 2e^{Re zeta}), |1-Q| <= min(1, 2e^{-Re zeta}),   (5.5)
 q_1' = 2z q_1(1-Q),  q_2' = -2z q_2 Q,  Q' = 2nz Q(1-Q),
 0 < Q_r < 1, sgn Q_i = sgn(xy), Q_r >= cos(Im zeta)|Q|, and Q_r >= 1/2 if and only if Re zeta >= 0,   (5.6)
 [J_0] = e^{-y^2}|1+e^{-zeta}|^{1/n} >= max(e^{-y^2}, e^{-h-x^2}/2) >= 1/50   (in D we have |xy| <= 1/(2n) <= 1/8; so |y| <= 1, or |y| > 1 and |x| <= 1/8).
Since e^{z^2/2}+e^{-h-z^2/2}+phi(z^2) = J_0(z), we have G = J_0(1+E) in D with
 E = q_1(g_1-1) + q_2(g_2-1) + P + e_0/J_0,   P = (p-phi)(z^2)/J_0,  |P| <= 50 kappa^3 e^{-3|z|^2/8},  |e_0/J_0| <= 50 eta.
From J_0'/J_0 = z(2Q-1) we get U_x - iU_y = z(2Q-1) - conj z + W, W = E'/(1+E), that is
 U_x = -2x(1-Q_r) - 2yQ_i + Re W,   U_y = -2yQ_r - 2xQ_i - Im W.   (5.7)
Without W the gradient points towards both axes, by (5.6).

*Estimates in the closed cross* |xy| <= beta, |x|,|y| <= R. Here |Im zeta| <= 1/4, and either |y| <= 1, or |y| > 1 and |x| <= 1/8. We write E' = T_1+T_2+T_3,
 T_1 = [-kappa_1 q_1 (P5(z)-1/2)]' = -kappa_1 q_1 [2z(1-Q)(P5(z)-1/2) + p5(z)],
 T_2 = [-kappa_2 q_2 M(-iz)]' = kappa_2 q_2 [2zQ M(-iz) + i M'(-iz)],
 T_3 = [q_1r_1+q_2r_2+P+e_0/J_0]'.
The disc of radius 1/(4n(1+|z|)) about z lies in D. So by Cauchy's estimate |P'| <= C n kappa^3 e^{-|z|^2/4}, and
 |T_3| <= C n kappa^3 e^{-|z|^2/4} + C n R^2(eta+eta') <= C kappa^2 e^{-|z|^2/4} + kappa^2 p5(R)/R,   (5.8)
if c_* is small and X is large. For the others we use |p5(x+iy)| = e^{y^2/10}p5(x), |P5(z)-1/2| <= C(1+|y|)e^{y^2/10}, M'(v) = p5(v-2)-p5(v+2), and (5.5).
 If |y| <= 1: |z|^2|1-Q| <= C since h-y^2 >= 0, and |q_2| <= 2e^{-x^2}, |M(-iz)|+|M'(-iz)| <= C(1+|x|)e^{x^2/10}. So |T_1| <= C kappa p5(x) and |T_2| <= C kappa' p5(x).   (5.9)
 If |y| > 1: |q_1| <= C e^{-y^2}, |M(-iz)| <= C, |M'(-iz)| <= C p5(|y|-2). So |T_1| <= C kappa e^{-y^2/2} and |T_2| <= C kappa'(p5(|y|-2) + (1+|y|)|Q|).   (5.10)
In the same way |E| <= C kappa, and |E| <= C(kappa e^{-y^2/2}+kappa') if |y| > 1 (up to the small terms in P, e_0, r_1, r_2, which are at most kappa^2). As |z|^2|Q| <= C for |y| > 1, we get in the whole closed cross
 (1+|z|)|W| <= C_2 kappa,  C_2 absolute.   (5.11)

*Hyperbolas.* Let |xy| = beta. By (5.7) and (5.6)
 |y|sgn(x)U_x + |x|sgn(y)U_y <= -2|xy| - 2|z|^2|Q_i| + |z||W| <= -2beta + C_2 kappa < 0,
because kappa n is small. The vector (|y|sgn x, |x|sgn y) is the outer normal. So the gradient points into V. At the corners |x| = R or |y| = R this and the estimate for the long sides hold together, so both one-sided conditions are satisfied.

*No critical points.* Suppose grad U(z) = 0 in the closed cross. In (5.7) the terms xQ_i and y (and yQ_i and x) have the same sign.
 **Case I: Re zeta >= 0**, so Q_r >= 1/2. From U_y = 0: |y| <= |W| <= C_2 kappa. So Re zeta >= n(1+x^2)-1 and |1-Q| <= 6e^{-n}e^{-nx^2} <= 6 kappa^4 e^{-nx^2}. From U_x = 0, |Re W| <= 2(|x|+|y|)|1-Q| <= C kappa^4 e^{-x^2}. On the other hand |q_1-1| <= C kappa^4, and Re p5(z) = p5(x)e^{y^2/10}cos(xy/5) >= 0.9p5(x), so
 Re T_1 <= -0.9 kappa p5(x) + C kappa^5 p5(x),  |T_2| <= C kappa' p5(x),  |T_3| <= C kappa^2 p5(x),  |W-E'| <= 2|E||E'| <= C kappa^2 p5(x).
Hence Re W <= -0.5 kappa p5(x), and |Re W| >= c kappa e^{-x^2/10}. This contradicts |Re W| <= C kappa^4 e^{-x^2}.
 **Case II: Re zeta < 0**, so y^2 > h+x^2 >= 1 and 1-Q_r > 1/2. By the symmetry z -> conj z of all main terms we may assume y > 1. From U_x = 0: |x| <= |W| <= C_2 kappa/(1+|z|). We show Im W + 2yQ_r + 2xQ_i > 0, which contradicts U_y = 0. By (5.6) 2yQ_r + 2xQ_i >= 0.9(1+y)|Q|.
 *T_1.* On the imaginary axis zeta, q_1, Q and p5(iy) are real and P5(iy)-1/2 is purely imaginary. So T_1(iy) is real. Moreover |T_1'| <= C kappa n e^{-y^2/2} on the segment from iy to z (the factor n comes from Q'). Hence |Im T_1(z)| <= |x| C kappa n e^{-y^2/2} <= C kappa^2 n p5(y-2).
 *T_2.* |q_2-1| <= C|Q|, since |log(1+e^zeta)| <= |e^zeta| <= 2|Q|. So T_2 = i kappa_2 M'(y-ix) + O(kappa'(1+y)|Q|). Here M'(y) = p5(y-2)(1-e^{-0.8y}) >= 0.55p5(y-2) and |M''(y-ix')| <= C(1+y)p5(y-2) for |x'| <= |x|, so Re M'(y-ix) >= 0.5p5(y-2). Thus Im T_2 >= 0.5 kappa' p5(y-2) - C kappa'(1+y)|Q|.
 *The rest.* |T_3| <= C kappa^2 p5(y-2) by (5.8), and by (5.10) |W-E'| <= 2|E||E'| <= C kappa^2 p5(y-2) + C kappa kappa'(1+y)|Q|.
 Since kappa^2 n = kappa' kappa^{1/2} n and kappa^{1/2}n is small, Im W >= 0.4 kappa' p5(y-2) - C kappa'(1+y)|Q|. The sum in question is at least (0.9-C kappa')(1+y)|Q| + 0.4 kappa' p5(y-2) > 0.

**5.5 End of the proof of 5.1.** Every point of the closure of V is in one of the regions of 5.1, 5.2 and 5.4. (On an edge e != root the part |s| < R belongs to the cross at c_e.) So f has no zeros there, and critical points can lie only in the rectangle of 5.2, where there is at most one. Since the gradient points inwards on the boundary, the maximum of U_f over the closure of V is attained inside V, so there is one; |p| < 3. QED

## 6. End of the proof of Statement 2

Let Z be the set of the points z in Z[i] whose disc B(z,1) meets some N_e, and t_z the minimum of eta_{i(e)}/4 over these e. The discs cover all N_e. The number of the points that belong to e is at most C(R)l_{i(e)}. If [f-F] <= t_z on B(z,1) for all z in Z, then (5.1) holds for g = f-F. By Lemma 2.2 and (4.6) the probability of this event is at least
 exp( -C_1b^k - C(R) sum_i b^{k-i} l_i (1+log^2(4l_i/c_*)) ) >= exp(-C_3 b^k),   (6.1)
because l_i = X r^{i+1}, log l_i <= C(X,r)(1+i), and r/b <= 1/2. C_3 depends only on the parameters, so it is absolute. On the event U_f has a local maximum p in [-3,3)^2 with |A(p)| >= c_V b^k. By stationarity
 36 EX #{p in [0,1)^2: p a local maximum, |A(p)| >= c_V b^k} = EX #{p in [-3,3)^2: ...} >= exp(-C_3b^k),
that is, P0{|A(p)| >= c_V b^k} >= (pi/12) exp(-C_3 b^k) for all k >= 0.
Given a >= 1, let k >= 0 be the least integer with c_V b^k >= a. Then b^k <= 1 + ab/c_V <= (1+b/c_V)a, and P0{|A(p)| >= a} >= (pi/12) exp(-C_3(1+b/c_V)a) >= e^{-Ca}. QED

## 7. Remarks, numerical checks, literature

**7.1 Remarks.** (a) The constants are not effective, because the polynomials of Lemma 3.1 come from the Hahn-Banach theorem. (b) Why a tree is needed: on a single ridge of length m with U bounded, the drift is of order 1/m on most of the ridge, and f has to be controlled with this precision in m cells; this gives only exp(-C m log^2 m). In the tree most of the ridges are short. (c) Of the listed facts only the following are used: stationarity, the area pi of the basins, and that they cover the plane up to a null set.

**7.2 Numerical checks** (`code_blind_A/`, evidence only; no step of the proof depends on them).
- `junction.py`: formula (5.7) agrees with finite differences of U (error 2e-9). For the model of 5.4 without the terms T_3 and for kappa = 1e-2, 1e-3, 1e-4 and h = 1, 2, 3 the gradient points inwards on the hyperbolas; on the ridge of the parent U_x <= -0.99 kappa p5(x), and on the ridge of the child U_y <= -0.64 kappa' p5(y-2). For kappa = 1e-2, h = 3 the margin on the hyperbolas is almost 0, so kappa has to be small, as in the proof.
- `one_junction.py`: an entire function with one junction, the correction found by least squares (errors at most 0.002, drifts between 0.03 and 0.05). All 17 ascending gradient curves that were followed, among them 13 from the two arms of the child, reach the maximum on the parent. In a first run, with other parameters, the drift of the child was smaller than the error on most of its length, and the curves stopped at false maxima on the child; so the condition "error small compared with the drift" is essential.
- `statement3.py`: the weighted distance of phi from the polynomials of degree 10, 40, 160, 640 decreases for all tested h and n, slowly (for example 0.028, 0.016, 0.010, 0.005 for h = 2, n = 2).

**7.3 Literature** (searched after the proofs were written down, 05:07-05:10 PT; no copy of this repository appeared).
- The question is in F. Nazarov, M. Sodin, A. Volberg, Transportation to random zeroes by the gradient flow, Geom. Funct. Anal. 17 (2007), Section 12.3 (read in arXiv:math/0510654v3): "Another characteristic of the random partition is the number M of basins that meet at the same local maximum. [...] It is also interesting to look at the decay of the tails of M. Probably, some lower bound can be extracted from the analysis of perturbations of the polynomial z^n-1 similar to the one we did in Section 9."
- I found no paper with a bound for the tail of M or of |A(p)|. Searched: arXiv, the works that cite the paper (as listed by an open index), a web search, and two preprint servers by titles and keywords. A preprint of December 2026 (doi 10.5281/zenodo.25026503) treats the mean number of distinct neighbours of a basin, Question 12.3 there; by its abstract it asserts nothing about tails or about maxima. I read only the abstract.
