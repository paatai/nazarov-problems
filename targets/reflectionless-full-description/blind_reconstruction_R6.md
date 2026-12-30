Curated by Paata Ivanisvili

# N060, statements W1, W2, W3: blind reconstruction

Statements file: blind_inputs/n060_R6_blind_statements.md, md5 e9b6f2ab745d9d2c7b6bedb7ab1510fe. Start: Wednesday 30 December 2026, 01:04 PT. End: 01:26 PT. Level: 1 (no hint was requested).

| Claim | State |
|---|---|
| W1 | **PROVED** (true for all d >= 2, s in (d-1,d)): Theorem A, Section 4 |
| W2 | **REFUTED** (the set contains a closed Hilbert cube, for all d, s): Theorems B, C, Sections 5-7 |
| W3 | **YES, there can be** (equal masses; an infinite-dimensional family of mass sequences): Sections 4, 8 |

**Idea.** The flat layers of a product measure are a trivial branch of solutions for every horizontal wave number k. A layer repels itself: a ripple of wave number k feels the force +c_1 k^{1+beta} times its density, while the other layers push it back with a force that does not grow with k. So there is a critical k at which a ripple is a zero mode, and a branch of rippled layers bifurcates. Theorem A does this for equal layers at equal distances (ripples of alternating sign, a symmetry reduces everything to one layer). In Theorem B one very light layer stands in a gap; its critical k is so large that the other layers do not feel the ripple. So the zero mode is isolated and simple although there are infinitely many layers, and the masses of the other layers remain free: infinitely many parameters.

## 0. Setting

n = d-1 >= 1, beta = s-n in (0,1), X = (x,y) in R^n x R, K(X) = X|X|^{-s-1} = (K_h,K_v). s > 1, so K = grad Q, Q(X) = |X|^{1-s}/(1-s). |K(X)| = |X|^{-s} is integrable at infinity over n-planes, since s > n.
kappa(t) = int_{R^n} K_v(z,t) dz = c_0 sgn(t)|t|^{-beta}, c_0 > 0, and int K_h(z,t) dz = 0.
T^n = (R/2 pi Z)^n; W^r = { u = sum_M u_M e^{iM.theta} : ||u||_r = sum (1+|M|)^r |u_M| < oo }, r >= 0; W^r_0: mean 0. ||uv||_r <= ||u||_r ||v||_r. W^r is contained in C^{[r]}. **Class S:** real functions that are even in every theta_i and invariant under permutations of the coordinates. All functions h, sigma below are in S. c(theta) = sum_i cos(theta_i), the sum of the modes |M| = 1 in S.
A *layer* is a graph y = p + h(kx) with the measure w(1+sigma(kx))dx on it, h in W^{2+beta}, sigma in W^{1+beta}_0, |sigma| < 1; w is its mean mass per unit area. "p.v." means: |x-x'| > delta, delta -> 0.

## 1. Fourier transform of the kernel

**Lemma 1.** For r > 0, t real let q(r,t) = -c' int_0^oo L^{-(3-beta)/2} exp(-L t^2 - r^2/(4L)) dL, c' = pi^{n/2}/(2 Gamma((s+1)/2)).
(a) For xi != 0, t != 0, r = |xi|: int K_v(z,t)e^{-i xi.z}dz = d_t q(r,t), int K_h(z,t)e^{-i xi.z}dz = i xi q(r,t). (b) q(r,0) = -c_2 r^{beta-1}, c_2 > 0. (c) |d_r^a d_t^l q(r,t)| <= C a! l! (4/r)^a (4/|t|)^l r^{beta-1} e^{-r|t|/3} for t != 0.
(d) |kappa^{(l)}(t)| <= C l! (2/|t|)^l |t|^{-beta}. (e) For |delta| <= |t|/8 the Taylor series K(z,t+delta) = sum_l delta^l d_t^l K(z,t)/l! converges absolutely, and |d_t^l K(z,t)|/l! <= C(4/|t|)^l (|z|^2+t^2)^{-s/2}.

*Proof.* (a) |X|^{-s-1} = Gamma((s+1)/2)^{-1} int_0^oo L^{(s-1)/2} e^{-L|X|^2} dL, and e^{-L|z|^2} has the transform (pi/L)^{n/2} e^{-r^2/(4L)}. Multiply by t, or apply i grad_xi for the factor z; (s-1-n)/2 = (beta-1)/2. (b) Substitute L = r^2 L'. (c) Let |t'-t| <= |t|/4, |r'-r| <= r/4 be complex. Then Re t'^2 >= t^2/2, Re r'^2 >= r^2/2, and L t^2/2 + r^2/(8L) >= r|t|/3 + r^2/(16L). So |q(r',t')| <= C r^{beta-1}e^{-r|t|/3}. Use Cauchy's estimates in the bidisc. (d), (e) Cauchy's estimates on |t'-t| <= |t|/2 and on |t'-t| <= |t|/4, where | |z|^2+t'^2 | >= |z|^2+t^2/2. QED

## 2. The field of a layer on itself and on another layer

**Lemma 2 (own layer).** For g in W^{2+beta}, sigma in W^{1+beta}_0 with ||g||_1 < 1/4 the limits
O_v(g,sigma)(theta) = lim_{delta->0} int_{|z|>delta} K_v(z, g(theta)-g(theta-z)) (1+sigma(theta-z)) dz, and O_h with K_h,
exist uniformly in theta, lie in W^1, and are convergent power series in (g,sigma) with values in W^1. Linear parts: O_v: c_1|M|^{1+beta} g_M, where c_1 = int (1-cos z_1)|z|^{-s-1}dz > 0; O_h: iM q(|M|,0) sigma_M. The rest is O((||g||_{2+beta}+||sigma||_{1+beta})^2). The field of the layer y = p+g(kx), density 1+sigma(kx), on itself is k^beta O(kg,sigma); linear parts c_1(k|M|)^{1+beta}g_M and i kM q(k|M|,0) sigma_M.

*Proof.* Let D = g(theta)-g(theta-z), |D| <= ||g||_1|z|. K_v(z,D) = sum_l b_l D^{2l+1}|z|^{-s-1-2l}, K_h(z,D) = z sum_l b_l D^{2l}|z|^{-s-1-2l}, |b_l| <= C 2^l. The part of degree p in g has for the frequencies M_1..M_p of g and M_0 of 1+sigma the symbol int_{|z|>delta} m(z) prod_{i=1}^p (1-e^{-iM_i.z}) e^{-iM_0.z} dz with |m(z)| = |z|^{-s-p}, where m(z) prod(M_i.z) is odd (K_v: m even, p odd; K_h: m odd, p even). Let M = max_{0<=i<=p}|M_i| >= 1. For |z| < 1/M subtract m(z) prod(iM_i.z), whose integral is 0: the difference is at most (p+1) prod|M_i| M |z|^{1-s}. For |z| > 1/M the integrand is at most prod|M_i| |z|^{-s}. Both integrals are at most C(p+1) prod|M_i| M^beta, uniformly in delta, and the limit delta -> 0 exists. (If p = 0 and M_0 = 0, the integral is 0.) The total frequency is at most (p+1)M. So the W^1-norm of this part is at most
C 2^{p/2}(p+2)^2 sum prod(|M_i||g_{M_i}|) |(1+sigma)_{M_0}| M^{1+beta} <= C 2^{p/2}(p+2)^2 [ p ||g||_{2+beta} ||g||_1^{p-1}(1+||sigma||_0) + ||g||_1^p ||sigma||_{1+beta} ],
because M^{1+beta} <= sum_i |M_i|^{1+beta}. The sum over p converges for ||g||_1 < 1/4. By dominated convergence (sum over the frequencies) the series is the limit in the lemma, uniformly in theta. Linear part of O_v: int (1-e^{-iM.z})|z|^{-s-1}dz = c_1|M|^{1+beta}. Linear part of O_h: p.v. int z|z|^{-s-1}e^{-iM.z}dz = lim_{t->0} int K_h(z,t)e^{-iM.z}dz = iM q(|M|,0), by the same splitting, uniformly in t. Scaling: substitute z = z'/k; K(z'/k,D) = k^s K(z',kD), dz = k^{-n}dz'. QED

**Lemma 3 (another layer).** For |t| >= 1/4, k in a compact interval [k_1,k_2] in (0,oo), alpha real, g,h,sigma in W^1_0 let
N(t;alpha,g,h,sigma)(theta) = int K_v(z, t+alpha+g(theta)-h(theta-kz)) (1+sigma(theta-kz)) dz, and P with K_h in place of K_v.
(g belongs to the layer on which the field is taken, h and sigma to the source.) If |alpha|+||g||_1+||h||_1 <= |t|/32 and ||sigma||_1 <= 1, then N and P are absolutely convergent power series in (alpha,g,h,sigma) with values in W^1, C^oo in k, and
||N - kappa(t+alpha)||_1 + ||P||_1 <= C { |t|^{-1-beta}(||g||_1+||h||_1) + e^{-k_1|t|/4} ||sigma||_1 },   (2.1)
also for the derivatives in k. Linear parts, r = k|M|, M != 0: N: kappa'(t)g_M - d_t^2 q(r,t)h_M + d_t q(r,t)sigma_M; P: ikM[ q(r,t)sigma_M - d_t q(r,t)h_M ].

*Proof.* For v in W^1 let A_l v(theta) = (1/l!) int d_t^l K_v(z,t) v(theta-kz) dz. By Lemma 1, A_l v = sum_M v_M e^{iM.theta} a_l(M), a_l(M) = d_t^{l+1}q(k|M|,t)/l! for M != 0, a_l(0) = kappa^{(l)}(t)/l!. So ||A_l v||_1 <= C(l+1)(4/|t|)^l|t|^{-beta}||v||_1, and <= C(l+1)(4/|t|)^l e^{-k_1|t|/4}||v||_1 if v has mean 0. For K_h the same bounds hold, with a_l(0) = 0. By Lemma 1(e)
N = sum_l sum_{l1+l2+l3=l} l!/(l1! l2! l3!) alpha^{l1} g^{l2} A_l[(-h)^{l3}(1+sigma)].
The terms with l2+l3 >= 1 are at most sum_l C(l+1)(4/|t|)^l|t|^{-beta} l (||g||_1+||h||_1)(|t|/32)^{l-1}. The terms with l2 = l3 = 0 give kappa(t+alpha) + sum_l alpha^l A_l sigma. This is (2.1). A derivative in k gives a factor |M| d_r, which costs 4/k by Lemma 1(c). The linear parts are the terms l <= 1. QED

## 3. Layered measures

Let J be Z or Z together with one more index *, J_I = {j in J : |j| <= I or j = *}. A *layered measure* is mu = sum_{j in J} mu_j, mu_j a layer with the function H_j(x) = p_j+h_j(kx), density w_j(1+sigma_j(kx)), where k > 0, sup_j (||h_j||_{2+beta}+||sigma_j||_{1+beta}+w_j) < oo, |sigma_j| <= 1/2, w_j > 0, the layers have mutual distances >= c > 0, and sup_{j in Z}|p_j-j| < oo. So H_j is C^2, sigma_j is C^1, with uniform bounds. For x in R^n let X_j(x) = (x,H_j(x)), and let R_{ji}(x) = (T_{ji},N_{ji})(x) be the (p.v. if i = j) integral of K(X_j(x)-Y) over mu_i. It converges absolutely at infinity, since s > n.

**Lemma 4.** The vector field E_{ji} = T_{ji}+N_{ji} grad H_j on R^n is continuous and closed (locally a gradient).
*Proof.* Let K^e(X) = X(|X|^2+e^2)^{-(s+1)/2} = grad Q^e. For rho > 0 the function V(x) = int_{|x'|<rho} Q^e(X_j(x)-X_i(x')) dmu_i is C^1, and grad V = int_{|x'|<rho} (K^e_h+K^e_v grad H_j(x)). So these fields are closed. For rho -> oo they converge locally uniformly, because |K^e| <= |X|^{-s}. Now let e -> 0. For i != j the convergence is clear. For i = j and |z| < 1 let a = grad H_j(x). Then K^e(z,H_j(x)-H_j(x-z)) - K^e(z,a.z) = O(|z|^2|z|^{-s-1}) and the density is its value at x plus O(|z|), uniformly in e; the integral of the odd function K^e(z,a.z) over |z| < 1 is 0. The remainder is dominated by C|z|^{1-s}, which is integrable. So the convergence is uniform, to the p.v. integral. Uniform limits of closed fields are closed. QED

**Lemma 5.** Suppose that lim_{I->oo} sum_{i in J_I} R_{ji}(x) = 0 for all j in J, x in R^n. Then mu is diffuse, has restricted growth and is reflectionless.
*Proof.* Diffuse: int_{|X-Y|<1}|X-Y|^{1-s}dmu(Y) is bounded, since s-1 < n. Restricted growth: mu(B(0,rho)) <= C rho^d for rho >= 1, and s+1 > d. Let f in Lip_0, int f dmu = 0, supp f in B(0,rho), and psi in Lip_0 with psi = 1 on B(0,2 rho). By definition
<R(f mu),1>_mu = iint K(X-Y) (1/2)[f(Y)psi(X)-psi(Y)f(X)] dmu dmu + int (1-psi(X)) int [K(X-Y)-K(X)] f(Y) dmu(Y) dmu(X).
The first integrand is O(|X-Y|^{1-s}) near the diagonal, so the integral is the limit, delta -> 0, of the integrals over the symmetric sets D_delta = {(X,Y): X, Y on different layers, or |x-x'| > delta}. K is odd. So the first term is -lim int f(Y) int_{(X,Y) in D_delta} K(Y-X) psi(X) dmu(X) dmu(Y), and by the estimate in the proof of Lemma 4 the inner integral converges uniformly on supp f. Together, by Fubini in the second term, <R(f mu),1>_mu = - int f(Y) S(Y) dmu(Y), with
S(Y) = p.v. int K(Y-X)psi(X)dmu(X) + int (1-psi(X))[K(Y-X)-K(-X)] dmu(X).
For Y, Y' in supp mu with |Y|,|Y'| < rho: S(Y)-S(Y') = p.v. int [K(Y-X)-K(Y'-X)] dmu(X), absolutely convergent at infinity, so it is the limit of the sums over the layers in J_I, which is 0. So S is constant on supp f, and int f dmu = 0. QED

**Lemma 6.** Let mu be a layered measure and j a layer whose h_j satisfies: v.grad h_j is not identically 0, for every v in R^n, v != 0. Then mu is invariant under no one-parameter group of rigid motions, except the trivial one. The condition holds if h_j = alpha(c+z), alpha != 0, sup|d_l z| < 1/n for l = 1..n.
*Proof.* The layers are the connected components of supp mu. If (g_t) leaves mu invariant, then the path t -> g_t X, X in S_j, stays in supp mu, hence in S_j. So g_t S_j = S_j, and the field xi(X) = AX+b (A antisymmetric) that generates g_t is tangent to S_j at every point X of S_j. S_j is invariant under the translations by u = (2 pi/k)e_l, l = 1..n. So Au = xi(X+u)-xi(X) lies in T_X S_j for all X. Let V be the intersection of all tangent spaces T_X S_j. A vector (v,v_d) in V satisfies v_d = k v.grad h_j(kx) for all x; the mean of the right side is 0, so v_d = 0, and v = 0 by hypothesis. So V = 0 and Ae_l = 0 for l <= n. As A is antisymmetric, A = 0. Then b is in V, so b = 0. For the last statement let |v_l| = max|v_i|, theta_l = pi/2 and theta_i = 0 for i != l: |v.grad c| = |v_l| > |v.grad z|. QED

## 4. Theorem A: equal layers at equal distances

**Theorem A.** Let d >= 2, s in (d-1,d). There are k_* > 0, alpha_0 > 0 and smooth functions k(alpha) in (0,oo), h(alpha) in W^{2+beta}, sigma(alpha) in W^{1+beta}_0, |alpha| < alpha_0, with k(0) = k_*, h(alpha) = alpha(c+o(1)), sigma(alpha) = o(alpha), such that the measure mu_alpha with the layers y = j+(-1)^j h(kx) and the densities 1+sigma(kx), j in Z, is reflectionless. For alpha != 0 it is invariant under no nontrivial one-parameter group of rigid motions.

*Proof.* Let e = (1,...,1), and let W^r_- (W^r_+) be the set of u in W^r, in the class S, with u(theta+pi e) = -u(theta) (= u(theta)); these are the modes with sum M_i odd (even). W^r_{+,0}: in addition mean 0. For h in W^{2+beta}_-, sigma in W^{1+beta}_{+,0} the measure mu is invariant under the glide reflection (x,y) -> (x+pi e/k,-y) and under (x,y) -> (x+pi e/k,y+1).

*The equation.* Let h_i = (-1)^i h. By Lemmas 2, 3 the field on the layer 0 is, for small h, sigma,
N_0 = k^beta O_v(kh,sigma) + sum_{i != 0} [N(-i;0,h,h_i,sigma)-kappa(-i)], T_0 = k^beta O_h(kh,sigma) + sum_{i != 0} P(-i;0,h,h_i,sigma);
since kappa(i)+kappa(-i) = 0, these are the limits of the sums over |i| <= I. The sums over i converge in W^1 by (2.1) and sum |i|^{-1-beta} < oo. By the glide reflection N_0 is in W^1_-, and T_0(theta+pi e) = T_0(theta). Put
F(k,h,sigma) = (N_0, F_2), F_2 = Delta^{-1} div_theta (T_0 + k N_0 grad_theta h) in W^2_{+,0}.
(T_0 is odd in theta and equivariant under permutations, so the divergence is in S.) F is a smooth map from a neighbourhood of (0,oo) x {0} in (0,oo) x W^{2+beta}_- x W^{1+beta}_{+,0} to W^1_- x W^2_{+,0}, and F(k,0,0) = 0.

*Linearization at (h,sigma) = 0.* d_t q is odd in t and d_t^2 q is even. So for r = k|M|
N_0: Q_A(r) h_M, Q_A(r) = c_1 r^{1+beta} + sum_{i != 0} [kappa'(i) - (-1)^i d_t^2 q(r,i)]; F_2: k sum_{i in Z} q(r,i) sigma_M,
without mixed terms (they are sums over i != 0 of odd functions of i). All q(r,i) are negative, and |q(r,0)| = c_2 r^{beta-1}, so by Lemma 1(c) the second multiplier is comparable with r^{beta-1}, and it is an isomorphism W^{1+beta}_{+,0} -> W^2_{+,0}.

*Claim: Q_A is strictly increasing on (0,oo), Q_A(0+) < 0, Q_A(r) = c_1 r^{1+beta}+O(1) for r -> oo.* The last statement is clear. For r -> 0: d_t^2 q(r,i) = int d_t K_v(z,i) e^{-i xi.z}dz -> kappa'(i), dominated by C|i|^{-1-beta}; so Q_A(0+) = sum_{i != 0}(1-(-1)^i)kappa'(i) < 0. Monotonicity: let Y_r(t) = d_r q(r,t) = (c' r/2) int_0^oo L^{-(5-beta)/2} e^{-Lt^2-r^2/(4L)}dL. It is of class C^2 in t in R: Y_r''(t) = (c' r/2) int L^{-(5-beta)/2}(-2L+4L^2t^2)e^{-Lt^2-r^2/(4L)}dL, the integrand is at most C L^{-(3-beta)/2}e^{-r^2/(4L)}, so Y_r''(t) is continuous in (r,t), also at t = 0. Y_r and its derivatives decrease exponentially, and the Fourier transform in t is Y^_r(tau) = (c' r/2) int L^{-(5-beta)/2}(pi/L)^{1/2} e^{-(tau^2+r^2)/(4L)}dL = C r(tau^2+r^2)^{-(4-beta)/2} > 0. For t != 0, kappa'(t)-d_t^2 q(r,t) = int d_tK_v(z,t)(1-cos xi.z)dz -> c_1 r^{1+beta} for t -> 0 (dominated convergence, |d_tK_v(z,t)| <= C|z|^{-s-1}). Take the difference for two values of r, write it as an integral of -Y_r''(t) over r, and let t -> 0: this gives (1+beta)c_1 r^beta = -Y_r''(0). Therefore, by Poisson's formula (-Y_r'' is continuous and decreases exponentially, and its transform tau^2 Y^_r(tau) = O(|tau|^{-2+beta}) is summable),
Q_A'(r) = - sum_{i in Z} (-1)^i Y_r''(i) = sum_{l in Z} (pi+2 pi l)^2 Y^_r(pi+2 pi l) > 0.   (4.1)

*Bifurcation.* Let k_* be the zero of Q_A. For the modes M != 0 of W_- we have |M| >= 1, with |M| = 1 only for the multiples of c. So at k = k_* the kernel of D_{(h,sigma)}F(k_*,0) is spanned by x_0 = (c,0); the range consists of all (N,V) for which N has no component c, because Q_A(k_*|M|) >= Q_A(sqrt2 k_*) > 0 for |M| > 1, and Q_A(k|M|) is comparable with |M|^{1+beta} there. Moreover d_k D F(k_*,0)x_0 = (Q_A'(k_*)c,0) is not in the range. By the theorem of Crandall and Rabinowitz (J. Funct. Anal. 8 (1971), Theorem 1.7) there is a smooth curve of solutions F(k(alpha),h(alpha),sigma(alpha)) = 0, (h,sigma)(alpha) = alpha(x_0+z(alpha)), z(0) = 0, k(0) = k_*.

*The solutions are reflectionless.* Let alpha be so small that |h| <= 1/8 and |sigma| <= 1/2; then mu_alpha is a layered measure. F = 0 gives N_0 = 0 and div T_0 = 0. By Lemma 4 the field sum_i E_{0i} = T_0+kN_0 grad h = T_0 is closed; it is periodic, and its mean is 0, since it is odd. So it is the gradient of a periodic harmonic function, and T_0 = 0. On the layer j the field is that on the layer 0, by the translation (x,y) -> (x+j pi e/k,y+j); the partial sums over |i| <= I and over |i-j| <= I differ by at most 2|j| layers at a distance >= I-|j|-1, each of which contributes O(I^{-beta}). So Lemma 5 applies. The last statement is Lemma 6: z(alpha) -> 0 in W^{2+beta}, so sup|grad z| < 1/n for small alpha. QED

**Conclusions.** *W1 is true* (PROVED). *W3:* mu_alpha has the same mean masses w_j = 1, in the same order, as the product measure m_{d-1} x sum_j delta_j, and no layer is flat. So the answer to W3 is **yes**.

## 5. Preparation for Theorem B: mean displacements

**The space H.** For finitely supported real sequences a on Z let E(a) = sum_{i != j} |i-j|^{-1-beta}(a_i-a_j)^2.

**Lemma 7.** sup|a_j|^2 <= C E(a).
*Proof.* With A(zeta) = sum a_j e^{-ij zeta} we have E(a) = (1/2 pi) int_{-pi}^{pi} |A|^2 2 psi dzeta, psi(zeta) = sum_{m != 0}|m|^{-1-beta}(1-cos m zeta) >= c|zeta|^beta (take the at least 1/(2|zeta|) integers m between 1/|zeta| and 2/|zeta| if |zeta| <= 1, and m = 1 otherwise). So |a_j| <= (1/2 pi) int|A| <= C (int|A|^2 psi)^{1/2}(int psi^{-1})^{1/2}, and int|zeta|^{-beta} < oo, since beta < 1. QED

Let H be the completion with the norm E^{1/2}. By Lemma 7 it is a Hilbert space of sequences, contained in c_0(Z), and l^1(Z) is contained in the dual H* (f acts by a -> sum f_j a_j).

**Lemma 8.** Let w_j in [1/2,2] and let p_j satisfy |i-j|/2 <= |p_i-p_j| <= 2|i-j|, i,j in Z. Then (La)_j = w_j sum_{i in Z, i != j} w_i kappa'(p_j-p_i)(a_j-a_i) defines an isomorphism L: H -> H*, with bounds that depend only on d, s.
*Proof.* |(La)_j| <= C sup|a|, and for finitely supported a' we have sum_j (La)_j a'_j = - sum_{i<j} w_iw_j|kappa'(p_i-p_j)|(a_i-a_j)(a'_i-a'_j) =: -B(a,a'), because kappa' < 0 is even. |kappa'(t)| = beta c_0|t|^{-1-beta}. So B is bounded and B(a,a) >= cE(a). Lax-Milgram. QED

**Index set and masses.** J = Z together with *. Reference heights q_j = j (j in Z), q_* = 1/2. Masses w_j = 1+omega_j for j in Z and w_* = eps, a small number. Let Omega_eps be the set of all real omega on Z with ||omega|| = sum(1+|j|)|omega_j| < oo and sum omega_j = -eps. H_J = H x R = {a = (a_j)_{j in J}}; sup_J|a_j| <= C||a||.

*The flat force.* For a in H_J with small norm let p_j = q_j+a_j and
f_j(a;omega) = lim_{I->oo} sum_{i in J_I, i != j} w_i kappa(p_j-p_i), j in J.
Since sum_{i in Z,|i|<=I, i != j} kappa(q_j-q_i) -> 0 for every j in J (also for j = *, by symmetry about 1/2), subtraction of these terms gives for j in Z
f_j = g_j + sum_{i in Z, i != j} w_i[kappa(j-i+a_j-a_i)-kappa(j-i)] + eps[kappa(j-1/2+a_j-a_*)-kappa(j-1/2)], g_j = sum_{i in Z,i != j} omega_i kappa(j-i)+eps kappa(j-1/2),
and f_* = sum_{i in Z}[w_i kappa(1/2-i+a_*-a_i)-kappa(1/2-i)]; all these series converge absolutely.

**Lemma 9.** (w_jf_j)_{j in Z} is in H*, and a, omega -> ((w_jf_j)_{j in Z},f_*) is an analytic map from {||a|| < c} x Omega_eps to H* x R; as a map to the bounded sequences on J, f is analytic, too.
*Proof.* (i) g is in l^1, ||g||_1 <= C(||omega||+eps). Indeed for j != 0, by sum omega_i = -eps, g_j = sum_i omega_i[kappa(j-i)1_{i != j}-kappa(j-1/2)]. For |i| <= |j|/2 the bracket is at most C(1+|i|)|j|^{-1-beta}, and otherwise it is at most C; sum_j sum_{|i|>|j|/2}|omega_i| <= C||omega||. (ii) Expand kappa(j-i+a_j-a_i) in powers of a_j-a_i. The terms of degree 1 give w_j sum_i w_i kappa'(j-i)(a_j-a_i), which is in H* with norm <= C||a|| by Lemma 8. The terms of degree l >= 2 are, by Lemma 1(d), in l^1 with norm at most C 2^l (2 sup|a|)^{l-2} sum_{i != j}|i-j|^{-beta-2}(a_i-a_j)^2 <= C(C||a||)^l. (iii) The terms with eps and the terms of degree >= 1 are in l^1, since sum_j|j-1/2|^{-1-beta} < oo. (iv) f_* is clear. The bounded version follows from sum_i|i-j|^{-1-beta} <= C. QED

**Lemma 10 (flat measures).** There are eps_0, C such that for 0 < eps < eps_0 and omega in Omega_eps, ||omega|| < 2 eps, there is a unique small b = b(omega) in H_J with f(b;omega) = 0. ||b|| <= C eps, and b is an analytic function of omega. The derivative of ((w_jf_j)_{j in Z},f_*) with respect to a at a = b is an isomorphism H_J -> H* x R. The measure m_n x sum_{j in J} w_j delta_{q_j+b_j} is reflectionless.
*Proof.* At a = 0, omega = 0, eps = 0 (formally) the derivative is a -> (La|_Z, sum_i kappa'(1/2-i)(a_*-a_i)). It is an isomorphism: L is one (Lemma 8), and the coefficient of a_* is -S^0, S^0 = sum_i|kappa'(1/2-i)| > 0. The derivatives at (a,omega,eps) differ from it by C(||a||+||omega||+eps) in norm, and the value at a = 0 is at most C(||omega||+eps). So the implicit function theorem (contraction principle, with uniform constants) gives b. The measure is reflectionless by Lemma 5 (flat layers: T = 0). QED

## 6. Theorem B: a light layer in a gap

**Theorem B.** Let d >= 2, s in (d-1,d). For all sufficiently small eps > 0 there are eta_0 > 0 and alpha_1 > 0 with the following property. Let U = {omega in Omega_eps : ||omega-omega^0|| < eta_0}, where omega^0_0 = -eps, omega^0_j = 0 for j != 0. For every omega in U there is a layered measure mu_omega, J = Z with *, with heights p_j = q_j+a_j(omega), masses w_j = 1+omega_j (j in Z), w_* = eps, ripples h_j(omega) and densities 1+sigma_j(omega) (h_j, sigma_j in S with mean 0), wave number k(omega), such that
(i) mu_omega is reflectionless; (ii) h_* = alpha_1(c+z_*), sup|d_lz_*| < 1/n for all l, so mu_omega is invariant under no nontrivial one-parameter group; (iii) the map omega -> (k,a,(h_j),(sigma_j)) in R x H_J x l^1(J;W^{2+beta}_0) x l^1(J;W^{1+beta}_0) is continuous on U.

**6.1 The equation.** For u = (a,h,sigma) in X = H_J x l^1(J;W^{2+beta}_0) x l^1(J;W^{1+beta}_0) (all functions in S), u small, k in a compact interval, b = b(omega), p_j = q_j+b_j, put for j in J
N_j = f_j(b+a;omega) + w_jk^beta O_v(kh_j,sigma_j) + sum_{i != j} w_i[ N(p_j-p_i;a_j-a_i,h_j,h_i,sigma_i) - kappa(p_j-p_i+a_j-a_i) ],
T_j = w_jk^beta O_h(kh_j,sigma_j) + sum_{i != j} w_i P(p_j-p_i;a_j-a_i,h_j,h_i,sigma_i).
(T_j,N_j) is the limit of sum_{i in J_I} R_{ji}. Let F = (F_0,F_1,F_2), with
F_0 = ( (w_j mean N_j)_{j in Z}, mean N_* ) in H* x R, F_1 = (N_j-mean N_j)_j in l^1(J;W^1_0), F_2 = (Delta^{-1}div_theta(T_j+kN_j grad_theta h_j))_j in l^1(J;W^2_0).
*F is a C^oo map of (k,u,omega) near (0,oo) x {0} x U, and F(k,0,omega) = 0.* Proof: the first term of N_j is treated in Lemma 9 (it has no part with mean 0). The own-layer terms are in l^1(J;W^1) by Lemma 2. By (2.1) the sum over j and i of the norms of the other terms is at most C sum_{j != i}{|p_j-p_i|^{-1-beta}(||h_j||_1+||h_i||_1)+e^{-c|p_j-p_i|}||sigma_i||_1} <= C(||h||+||sigma||), and l^1(J) is contained in H* x R. In F_2 the factor N_j is bounded in W^1 uniformly in j (Lemma 9), and grad h_j is summable. The integrals in Lemma 3 depend on t+alpha only, so they can be expanded about t = q_j-q_i, with alpha = b_j-b_i+a_j-a_i. So all maps are locally uniformly convergent series of continuous polynomials in (a,h,sigma,omega,b(omega)); derivatives in k are controlled by Lemmas 2, 3. F(k,0,omega) = 0 is Lemma 10.

**6.2 Zeros of F are reflectionless.** F_0 = 0 gives mean N_j = 0 for all j (apply the functional to unit vectors), so F = 0 gives N_j = 0 for all j, and div T_j = 0. T_j = sum_i w_iE_{ji} is closed (Lemma 4), periodic, odd in theta, so T_j = 0, as in Section 4. Lemma 5 applies if the layers are disjoint, which is true for small u.

**6.3 Linearization at u = 0.** It is diagonal in the modes M. Mean part: the isomorphism of Lemma 10. For M != 0, r = k|M|, it is the following operator L(r) on (h_{j,M},sigma_{j,M})_{j in J} in l^1(J)^2, with values (N_{j,M},V_j)_j, V_j = F_{2,j,M}/k:
N_{j,M} = n_j(r)h_{j,M} + sum_{i != j} w_i[ -d_t^2q(r,p_j-p_i)h_{i,M} + d_tq(r,p_j-p_i)sigma_{i,M} ], n_j(r) = w_jc_1r^{1+beta}-S_j, S_j = sum_{i != j}w_i|kappa'(p_j-p_i)|,
V_j = w_jq(r,0)sigma_{j,M} + sum_{i != j} w_i[ q(r,p_j-p_i)sigma_{i,M} - d_tq(r,p_j-p_i)h_{i,M} ].
Let S_* be the number for the light layer, S_* -> S^0 > 0 for eps -> 0, and r_0 = (S_*/(eps c_1))^{1/(1+beta)}. So r_0 -> oo for eps -> 0, eps^{-1} <= Cr_0^2, S_j <= C for all j, and
n_*(r) = S_*((r/r_0)^{1+beta}-1). All coefficients outside the diagonal are at most Cr^{beta-1}e^{-r|p_j-p_i|/3}, |p_j-p_i| >= 0.45.

(a) *r >= 1.3 r_0.* Then |n_*(r)| >= c eps r^{1+beta}, |n_j(r)| >= cr^{1+beta} for j in Z, |w_jq(r,0)| >= c eps r^{beta-1}. Let D be the diagonal part, L = D+R. The norm of RD^{-1} on l^1(J)^2 is at most C eps^{-1} e^{-0.15r} <= Cr^2e^{-0.15r} <= 1/2, if eps is small. So L(r) is invertible, L^{-1} = D^{-1}(1+RD^{-1})^{-1}, and with constants that depend on eps, k:
sum_j|h_{j,M}| <= C r^{-1-beta}(|N|+|V|), sum_j|sigma_{j,M}| <= C r^{1-beta}(|V|+e^{-0.1r}|N|), where |N| = sum_j|N_{j,M}|, |V| = sum_j|V_j|.
Multiplied by (1+|M|)^{2+beta} and (1+|M|)^{1+beta} the right sides are at most C[(1+|M|)|N|+(1+|M|)^2|V|]. These are the norms of the spaces in F_1, F_2.
(b) *r_0/2 <= r <= 1.3 r_0.* Delete the unknown h_* and the equation N_*. The remaining operator L'(r) is invertible by the same argument, |L'(r)^{-1}| <= Cr^3. Let l(r) be the column (influence of h_* on the other equations) and m(r) the row (influence of the other unknowns on N_*). Both are O(e^{-0.15r}), also their derivatives. So L(r) is invertible if and only if
G(r) = n_*(r) - m(r)L'(r)^{-1}l(r) != 0, and G = n_*+O(r^{10}e^{-0.3r}), G' = n_*'+O(r^{10}e^{-0.3r}).
Here n_*'(r) >= c/r_0, n_*(0.95 r_0) <= -c, n_*(1.1 r_0) >= c. So for small eps G is increasing on [r_0/2,1.3r_0] and has exactly one zero k_*, and 0.95r_0 < k_* < 1.1r_0. For |M| > 1 we have k_*|M| >= sqrt2 * 0.95 r_0 > 1.3 r_0, which is case (a).

So at k = k_*, omega = omega^0 the kernel of D_uF is spanned by one element x_0 = (0,(eta_jc)_j,(s_jc)_j), eta_* = 1, because c is the only function in S with modes |M| = 1; the range is closed and is the kernel of the functional y -> N_*-m L'^{-1}(other components), taken from the coefficients of c. It has codimension 1. (The equations with |M| > 1 are solved with uniform bounds by (a).) The functional has on d_kD_uF(k_*,0)x_0 the value G'(k_*) != 0: differentiate L(k)(1,-L'(k)^{-1}l(k)) = (G(k),0) at k_*.

**6.4 Bifurcation with the parameter omega.** Let X_0 be the set of the u in X for which the coefficient of c in h_* is 0; X = R x_0 + X_0. For small alpha let
Phi(alpha,k,z,omega) = int_0^1 D_uF(k,tau alpha(x_0+z),omega)(x_0+z) dtau, z in X_0.
Phi is C^oo, and alpha Phi(alpha,k,z,omega) = F(k,alpha(x_0+z),omega), since F(k,0,omega) = 0. Phi(0,k_*,0,omega^0) = D_uF(k_*,0,omega^0)x_0 = 0. The derivative of Phi with respect to (k,z) at this point is (k',z') -> k' d_kD_uF(k_*,0)x_0 + D_uF(k_*,0)z'. By 6.3 it is an isomorphism of R x X_0 onto the target space. The implicit function theorem gives alpha_0, eta_0 > 0 and C^oo functions k(alpha,omega), z(alpha,omega), |alpha| < alpha_0, ||omega-omega^0|| < eta_0, with Phi = 0, z(0,omega^0) = 0. Fix a small alpha_1 in (0,alpha_0) and decrease eta_0 such that (z is continuous and z(0,omega^0) = 0) for alpha = alpha_1 and omega in U: |sigma_j| <= 1/2, the layers are disjoint with distances >= 1/8, and sup|d_lz_*| < 1/n, where h_* = alpha_1(c+z_*). By 6.2 and Lemma 6 the measures have all properties in the theorem. QED

(The order of the constants: eps_0 from Lemma 10; then eps so small that 6.3 holds; then k_*, alpha_0, alpha_1, eta_0, which depend on eps.)

## 7. W2 is false

**Theorem C.** Let M be the set of all diffuse reflectionless measures with restricted growth on R^d that are invariant under no nontrivial one-parameter group of rigid motions, with the vague topology, and let M/~ be the quotient by the group G of rigid motions (with or without reflections). M/~ contains a closed subset that is homeomorphic to the Hilbert cube. So M/~ is not a countable union of finite-dimensional subsets.

*Proof.* Take eps, U, mu_omega from Theorem B. Let Q = [0,1]^{2,3,4,...} with the product topology and, for eta > 0 small,
omega_0(t) = -eps, omega_j(t) = eta 2^{-j}t_j (j >= 2), omega_1(t) = -eta sum_{j>=2}2^{-j}t_j, omega_j(t) = 0 (j < 0).
Then omega(t) is in Omega_eps, ||omega(t)-omega^0|| <= C eta < eta_0, and eta < eps. The map t -> omega(t) is continuous, since sum(1+j)2^{-j} < oo. Let Psi(t) = mu_{omega(t)}. By (iii) the ripples, densities and heights depend continuously on t, uniformly on compact sets, and only finitely many layers meet a compact set. So Psi: Q -> M is continuous.

*(1) Uniform flatness far away.* The image of Q under (iii) is compact. H_J is continuously embedded in c_0(Z) x R, and compact subsets of c_0 or of l^1(J;W) have uniformly small tails. So for |j| -> oo: p_j(t)-j -> 0, h_j(t) -> 0 in C^2, sigma_j(t) -> 0 uniformly, w_j(t) -> 1, uniformly in t. Hence if t_i in Q and |y_i| -> oo, x_i in R^n, then a subsequence of the translates of Psi(t_i) by -(x_i,y_i) converges vaguely to m_n x sum_{j in Z} delta_{j+y'}, a sum of flat layers.

*(2) If g Psi(t) = Psi(t') for an isometry g, then t = t'.* g maps layers to layers (components of the support). Every layer has a bounded distance from a horizontal plane, so g maps horizontal planes to horizontal planes: g(x,y) = (Ax+b,+-y+b'), A in O(n). So g preserves the mean mass per unit area of the layers, and it preserves or reverses their order. The light layer is the only one with mean mass < 1/2, so it is mapped to the light layer. If the order is reversed, then the layer 0 is mapped to the layer 1, and 1-eps = w_0(t) = w_1(t') >= 1-eta/2, a contradiction to eta < eps. So w_j(t) = w_j(t') for all j, and t = t'.

*(3) If g_i in G, t_i -> t' in Q and g_iPsi(t_i) -> nu in M, then nu = gPsi(t') for some g in G.* Let g_i(X) = A_iX+a_i and let (x_i,y_i) = g_i^{-1}(0). If |y_i| is unbounded, then by (1) and the compactness of O(d) a subsequence of g_iPsi(t_i) converges to an isometric image of a sum of flat layers, which is invariant under translations and not in M. So |y_i| is bounded. Psi(t_i) is invariant under the translations by (2 pi/k_i)Z^n, k_i -> k(omega(t')) > 0. So we can replace g_i by g_i composed with such a translation, and then x_i is bounded, too. For a subsequence g_i -> g, and nu = gPsi(t').

Let pi: M -> M/~ be the quotient map. It is open, because G acts by homeomorphisms, and M is metrizable; so M/~ is first countable, and if pi(nu_i) -> pi(nu), then there are g_i in G with g_inu_i -> nu. The map pi Psi is continuous and, by (2), injective. Its inverse is continuous: if pi Psi(t_i) -> pi Psi(t), then g_iPsi(t_i) -> Psi(t) for some g_i; for every subsequence with t_i -> t' (3) and (2) give t' = t; as Q is compact, t_i -> t. In the same way pi Psi(Q) is closed in M/~. So it is a closed copy of the Hilbert cube.

If M/~ were a countable union of finite-dimensional subsets A_i, then Q would be the countable union of the sets (pi Psi)^{-1}(A_i), which are homeomorphic to closed subspaces of the A_i, hence finite-dimensional. This is impossible by a theorem of Hurewicz: the Hilbert cube is not a countable union of finite-dimensional (equivalently, of zero-dimensional) subsets (Hurewicz-Wallman, Dimension Theory; Engelking, Dimension Theory). *Proof of this fact:* let Q be the union of zero-dimensional sets Z_1,Z_2,... For every i there is a partition L_i between the faces {t_i = 0} and {t_i = 1} with L_i and Z_i disjoint (separation theorem). By Brouwer's theorem and compactness the intersection of all L_i is not empty, but it meets no Z_i. A finite-dimensional separable metrizable space is a finite union of zero-dimensional ones. QED

## 8. W3 and remarks

**W3: yes.** (i) By Theorem A for the product measure m_{d-1} x sum_{j in Z} delta_j (equal masses, equal distances; this is an example of the source): mu_alpha has the same mean masses, the same mean heights, and no layer is flat. (ii) By Theorem B for every omega in U: the reflectionless product measure m_{d-1} x sum_{j in J} w_j delta_{q_j+b_j(omega)} of Lemma 10 and the measure mu_omega have the same mean masses w_j in the same order (sigma_j has mean 0), and the light layer of mu_omega is not flat. So the masses and their order do not determine a layered reflectionless measure, and this happens for an infinite-dimensional set of mass sequences.
*Not claimed:* that every reflectionless product measure with infinitely many layers has such a companion. The proof needs an isolated simple zero of the linearization (Theorem B) or a symmetry that removes the continuous spectrum (Theorem A).

**W1** follows from Theorem A, and again from Theorem B.

**Remarks.** (1) Theorem A also answers S3 of the first statements file for d = 2: with theta = kx its measures have the form mu_{h,sigma,k} there, and k_* is the zero of Q_A. (2) In Theorem A all layers have ripples, and the measure is periodic; in Theorem B the ripples of the layers j are summable over j. (3) The branch exists for small amplitudes only; nothing is claimed about large ones, and nothing about stability.

## 9. What was used

- Published theorems: Crandall-Rabinowitz, J. Funct. Anal. 8 (1971), Theorem 1.7 (in Section 4; in Section 6 the argument is written out with the implicit function theorem); Lax-Milgram; Poisson's formula; Hurewicz's theorem on the Hilbert cube.
- From the statements files R, R2, R3 only definitions and the form of the measures in S2, S3; no statement there was used as a fact. Level 1: no hint was requested.
- Numerics (evidence only, `n060_R6_blind_code/`, under one minute), d = 2, beta = 1/2: k_* = 1.858; the linear response of the vertical field on the layer 0 to h = 10^{-3}cos(kx) is 0.0001 at k_* and 1.0999 at k = 2 (Q_A(2) = 1.0997). Newton's method for the first Fourier modes (h: 1,3,5; sigma: 2,4) finds the branch: alpha = 0.02, 0.08, 0.15 gives k = 1.8592, 1.8747, 1.9185 (k - k_* is about 2.6 alpha^2), sigma about -1.8 alpha^2 cos 2kx, with a remaining field of at most 7e-7, 1.3e-5, 1.7e-4 on the layer.

## Log
- 01:04 PT start; statements R, R2, R3 and the statement part of the sheet read (no proofs, no other file about the problem).
- 01:17 PT complete plan of the proofs, Section 1; 01:22 PT Sections 2 to 8 written; then a second reading of all sections against the plan (corrected: Y_r is of class C^2, not smooth, at t = 0; this is what Poisson's formula needs) and the numerical test of Theorem A.
- 01:26 PT finished. Level 1.
