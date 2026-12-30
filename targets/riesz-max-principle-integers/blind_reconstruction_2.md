Curated by Paata Ivanisvili

# N047, Riesz transforms of integer order (Theorems T, M, additions M1, M2): blind reconstruction 2, level 1

Input: blind_inputs/n047_integers_blind_statements.md (md5 c10d5aee0f0ee796b938e261a551be85). Started: Wednesday 30 December 2026, 01:10 PT. Finished: 04:29 PT.
Not opened: the sheet N047, targets/riesz-*, audits, the catalog, older_texts/, n047_integers_blind_reconstruction.md. No text on the problem was used.

## Status table

| Claim | Verdict | Level | Where |
|---|---|---|---|
| Theorem T | PROVED, for every real 1 < s <= d-2; hypothesis (H) is not needed | 1 | Part A |
| Theorem M | PROVED (under (H)) | 1 | Parts B, C, D, P, E (uses T for s = n) |
| (M1) | PROVED, for n as in Theorem M (and as in (M2)) | 1 | same proof, s_j -> n, s_j >= n |
| (M2) | PROVED | 1 | same proof; only Lemma B1 sees the values of n, d |

Constants C(d,n), C(s,d), eta(n,d) are obtained by compactness; they are not explicit.

## Main ideas

1. *Theorem T.* Let psi = mu(B(x,r))/r^{s+1}. If int_0 psi dr/r < oo on a set of positive measure, V is differentiable along supp mu and supp mu has tangent planes of dimension <= s+1, which is impossible. So this integral diverges; but by the hypothesis it grows slower than every power r^{-eps}. Hence at most scales (density one) the far field DV is much larger than the local density, and V = 0 on supp mu forces supp mu to be flat, of dimension m <= s+1. A Gaussian entropy identity shows that the dimension is on average >= s+1. So s is an integer, blow-ups are uniform on (s+1)-planes L, and there div_L V > 0, a contradiction.
2. *Theorem G*: sup r^{-s}mu(B(x,r)) <= C sup_{supp mu}|V|; it implies M by an averaging over a doubling ball. For G one shows by compactness that a limit measure satisfies the hypothesis of T for all kappa < 2.
3. *A positive form.* The identity int V.V^w dmu ~ 0 (w = r^{-2a}) minus an antisymmetric null form has, around every point x of supp mu, the symbol t_k(tau) = tau|C_k| sin Theta_k in Mellin-spherical modes. It is >= 0 exactly when 0 < Theta_k < pi, which holds for all 0 <= a < 1 under (H) or (M2) and vanishes only on homogeneous measures. So typical blow-ups are homogeneous of degree n+a about almost all their points, hence flat, hence n+a is an integer and a = 0.
4. *n-planes (a = 0)* are excluded because mu is absolutely continuous: the total defect over all smaller scales is small, it controls the flatness (heights satisfy the mean value property), and an exact formula for the derivative in log-scale of int r^{n-d}U^3dz shows that the density cannot drop from c > 0 to 0. Here s >= n is needed.

*Order of the constants (Theorem G).* n, d -> a_1 < 1 -> l_0 (B2, B4) -> in the contradiction argument: T_i -> delta_i, l^i -> W_i -> eps_i -> mu_i -> E_i -> oo -> L_i -> the typical point (x_i,r_i). In Part P: b_1, l_0 -> K, C of P5 -> L_i.

*Published facts used:* weak (1,1) bound of the maximal function, Lebesgue-Besicovitch density theorem, Egorov, vague compactness; de Bruijn's identity (Cover-Thomas, Elements of Information Theory, Thm 17.7.2); the Fourier transform of P_k(x)|x|^{-k-d+alpha} (Stein, Singular Integrals, Ch. III, Thm 5); Stirling's formula.

*Numerical checks (not used in the proofs; scripts in n047_integers_blind_code_2/):* the sign condition on a grid of (a,k,tau) for all pairs of (H), (M2), and its failure for (s,d-s) = (6,6), (4,12), (12,4); the constant C_k (6 cases); Lemma B3 for radial densities (6 cases, 5-6 digits); the cancellation in T_a^#; the drift formula of P6 and the inequality of its Step 2 (5 random measures).

# Proofs

## Part A. Theorem T (proved for every real 1 < s <= d-2; hypothesis (H) is not used)

Notation. B(x,r) closed ball; theta(x,r) = r^{-s} mu(B(x,r)) <= 1; psi(x,r) = theta(x,r)/r = r^{-s-1} mu(B(x,r)); C = constants depending on s, d. DK_s(v) = |v|^{-s-1}(I - (s+1) v^ (x) v^), v^ = v/|v|; |D^2 K_s(v)| <= C|v|^{-s-2}. Growth gives int_{|y-x|>r} |x-y|^{-s-1} dmu(y) <= C/r. For a <= b: psi(x,a) <= (b/a)^{s+1} psi(x,b). Assume mu is not 0.

**A1. V = 0 mu-a.e.** The hypothesis reads int_B int_0^1 psi^2 r^{2-kappa} dr/r dmu < oo for all kappa < 2. As psi(x,r) <= 2^{s+1} psi(x,r') for r <= r' <= 2r, we get for mu-a.e. x and every eps > 0

(A1) sup_{0<r<=1} r^eps psi(x,r) < oo.

With kappa = 1 and Cauchy-Schwarz, x -> int_{|x-y|<1} |x-y|^{-s} dmu(y) is in L^2(mu|B) for every ball B. So all pieces of <f>_mu converge absolutely; antisymmetry of K_s gives <f>_mu = int [int K_s(x-y) f(y) dmu(y)] dmu(x), and since int f dmu = 0 this is -int f V_0 dmu with V_0(y) = int [K_s(y-x) - 1_{|x|>1} K_s(-x)] dmu(x). It vanishes for all Lipschitz f of compact support and mean 0, so V_0 = c_0 mu-a.e. Put V = V_0 - c_0. *Good points*: points where the integral converges absolutely, V = 0 and (A1) holds; mu-a.e. point is good.

**A2. Far tensor.** A_R(x) = int_{|y-x|>R} DK_s(x-y) dmu(y) = E_R I - (s+1) M_R, where E_R(x) = int_{|y-x|>R} |x-y|^{-s-1} dmu, M_R = int_{|y-x|>R} v^ (x) v^ |v|^{-s-1} dmu(y) >= 0, v = x-y, tr M_R = E_R. Let m = [s+1] (integer part), 2 eta_0 = 1 - (s+1)/(m+1) > 0.
 (i) At most m eigenvalues of A_R(x) (with multiplicity) satisfy |lambda| <= eta_0 E_R: each of them gives an eigenvalue >= (1-eta_0)E_R/(s+1) of M_R, whose sum is <= E_R, so their number is <= (s+1)/(1-eta_0) < m+1.
 (ii) If s is an integer (m = s+1) and L is an m-dimensional subspace, tr_L A_R(x) = int_{|v|>R} |v|^{-s-1}(m - (s+1)|P_L v^|^2) dmu >= 0.
 (iii) If x, z are good points and |z-x| <= R/2, Taylor's formula in the region |y-x| > R gives
 (A2) 0 = V(z)-V(x) = int_{|y-x|<=R} [K_s(z-y)-K_s(x-y)] dmu(y) + A_R(x)(z-x) + O(|z-x|^2 int_{|y-x|>R} |x-y|^{-s-2} dmu(y)).

**A3. Lemma.** int_{|y-x|<1} |x-y|^{-s-1} dmu(y) = oo for mu-a.e. x.
Proof. Otherwise, by Egorov and Lusin, there is a compact set Y of good points, mu(Y) > 0, with E(x) = int |x-y|^{-s-1} dmu < oo on Y and omega(delta) = sup_{z in Y} int_{|y-z|<delta} |y-z|^{-s-1} dmu(y) -> 0. Let x, z in Y, rho = |z-x|, R = N rho, N >= 2. The near integral in (A2) is at most 4R omega(3R); the last term is <= C rho E(x)/N; and |A_R(x)-A_0(x)| <= C omega(2R), A_0(x) = int DK_s(x-y)dmu. So limsup |A_0(x)(z-x)|/|z-x| <= C E(x)/N as z -> x in Y, for every N, hence the limit is 0. Since E(x) > 0, (i) (for A_0) shows dim ker A_0(x) <= m. So for each x in Y there is an m-plane L_x with dist(z-x, L_x) = o(|z-x|), z in Y. Take a finite 1/10-net L^1,...,L^J of the m-planes and let Y_{i,k} be the set of x in Y with |P_{L_x}-P_{L^i}| <= 1/10 and dist(z-x,L_x) <= |z-x|/10 for z in Y, |z-x| < 1/k. On a subset of Y_{i,k} of diameter < 1/k the projection to L^i is bi-Lipschitz, so this subset has finite H^m measure; countably many such subsets cover Y. On Y we have mu(B(x,r)) <= r^{s+1} omega(2r) = o(r^m). A set Y' with H^m(Y') < oo at whose points mu(B(x,r)) = o(r^m) has mu(Y') = 0 (cover {x in Y': mu(B(x,r)) <= lambda r^m for r < 1/j} by sets of small diameters d_i with sum d_i^m <= H^m(Y')+1; its measure is <= lambda (H^m(Y')+1); let lambda -> 0 after j -> oo). So mu(Y) = 0, a contradiction. QED

**A4. Good scales.** For a good point x let F(x,t) = 1 + int_0^t psi(x,e^{-t'})dt', u = log F, u' = psi/F >= 0 (t >= 0). By A3, F -> oo as t -> oo for a.e. x; by (A1), F(x,t) <= C(x,eps)e^{eps t} for every eps, so u(t)/t -> 0. Let M(x,t) = sup_{h>0} (1/h) int_{[t-h,t+h], t'>=0} u'(x,t')dt'. For every eta > 0 and a.e. x

(A3) (1/T)|{t in [0,T]: M(x,t) > eta}| -> 0 (T -> oo):

windows inside [0,2T] are treated by the weak (1,1) bound of the maximal function (measure <= C u(2T)/eta = o(T)); for t <= T and h > T the average is <= u(2h)/h, which tends to 0 uniformly in h > T.

Let r = e^{-t}, N >= 2, t >= log(4N)+1, M(x,t) <= eta <= 1/4. Using psi(x,e^{-t'}) <= e^{s+1} int_{t'-1}^{t'} psi(x,e^{-t''})dt'', psi = F u' and F(x,t+h) <= e^{eta h}F(x,t), F(x,t-h) >= e^{-eta h}F(x,t) (h >= 0) we get
 (a) int_{|y-x|<=Nr} |x-y|^{-s} dmu(y) <= C int_0^{2Nr} psi(x,q)dq <= C r F(x,t) int_{-log 2N}^oo u'(t+h) e^{-(1-eta)h}dh <= C_N eta r F(x,t) (sum over unit intervals of h), and psi(x,q) <= C_N eta F(x,t) for r <= q <= Nr;
 (b) int_{|y-x|>q} |x-y|^{-s-2}dmu <= C F(x,t)/q for r <= q <= 1;
 (c) E_{Nr}(x) = (s+1) int_{Nr}^oo psi(x,q)dq/q - psi(x,Nr) lies between F(x,t) and C F(x,t) if F(x,t) >= F_0(s) and eta <= eta_1(N) (note s+1 > 2);
 (d) F(z,t) <= C_k F(x,t) if |z-x| <= kr, k >= 1 (because psi(z,q) <= (1+k)^{s+1} psi(x,(1+k)q) for q >= r).
Call x *t-good* (with parameters N, eta) if x is a good point, M(x,t) <= eta, F(x,t) >= F_0. Let x, z be t-good, |x-z| <= kr, N >= 4k. By (A2) with R = Nr, (a), (b), (d):

(A4) |A_{Nr}(x)(z-x)| <= (C_{k,N} eta + C k^2/N) r F(x,t).

Let phi: R -> [0,1] be even and Lipschitz, phi = 1 on |l| <= eta_0/2, phi = 0 for |l| >= eta_0; H_x = phi(A_{Nr}(x)/E_{Nr}(x)) (functional calculus), Q_x = I - H_x for t-good x, and H_x = 0, Q_x = I for other x. By (i) of A2: tr H_x <= m. Since e.Q_x e <= (2/eta_0)^2 |A_{Nr}(x)e|^2/E_{Nr}(x)^2, (A4) and (c) give for t-good x, z with |x-z| <= kr

(A5) (z-x).Q_x(z-x) <= C(C_{k,N} eta + k^2/N)^2 r^2, |Q_x - Q_z| <= C_{k,N} eta + C k/N;

the second estimate: |A_{Nr}(x)-A_{Nr}(z)| + |E_{Nr}(x)-E_{Nr}(z)| <= Ckr F/(Nr) + C_N eta F by (b) and (a), and phi is Lipschitz (in Hilbert-Schmidt norm).

**A5. Entropy.** Choose a compact set Y of good points, mu(Y) > 0, and constants C_k with psi(x,r) <= C_k r^{-1/k} for x in Y, 0 < r <= 1, k = 1,2,... Let mu_0 = mu|_Y/mu(Y), X of law mu_0, Z a standard Gaussian vector in R^d independent of X, r = e^{-t}, X_r = X + rZ with density p_t, m_t = E[Z|X_r], h(t) = -int p_t log p_t, D(t) = E|Z-m_t|^2 = d - E|m_t|^2. As grad log p_t(X_r) = -m_t/r, de Bruijn's identity (d/d sigma h(X + sigma^{1/2}Z) = (1/2)int|grad p|^2/p; Cover-Thomas, Elements of Information Theory, Thm 17.7.2) reads h'(t) = -E|m_t|^2 = D(t) - d. For x in Y and q <= 1/2 we have mu(B(xi,q)) <= C_k q^{s+1-1/k} whenever B(xi,q) meets Y, so p_t <= C'_k r^{s+1-1/k-d}, h(T) >= (s+1-1/k-d)T - C''_k. Hence

(A6) liminf (1/T) int_0^T D(t)dt >= s+1.

Let b(t) = mu_0{x not t-good}; (1/T)int_0^T b -> 0 by (A3) and dominated convergence. Claim: for every zeta > 0 there are N, eta such that for all large t, with Q_* = E[Q_X|X_r],

(A7) E[m_t.Q_* m_t] >= d - m - zeta - C b(t)^{1/2}, in particular D(t) <= m + zeta + C b(t)^{1/2}.

Proof. X and Z are independent, so E[Z.Q_X Z] = E tr Q_X >= d-m. Let X', X'' be conditionally independent copies of X given X_r, Z' = (X_r-X')/r, Z'' likewise. Then E[m_t.Q_*m_t] = E[Z.Q_{X'}Z] - (1/2)E[(Z-Z').Q_{X''}(Z-Z')]. On the event G that |Z|,|Z'|,|Z''| <= k/2 and X, X', X'' are t-good, all mutual distances are <= kr; since r(Z-Z') = (X'-X'')-(X-X''), (A5) bounds |Q_X-Q_{X'}| and (Z-Z').Q_{X''}(Z-Z') by C(C_{k,N}eta + k^2/N). Off G we use E[(|Z|^2+|Z'|^2)1_{G^c}] <= C P(G^c)^{1/2}, P(G^c) <= 3P(|Z|>k/2)+3b(t). Choose k, then N, then eta. QED

**A6. s not an integer.** Then m < s+1, and (A7) gives limsup (1/T)int_0^T D <= m + zeta for every zeta, which contradicts (A6). So mu = 0.

**A7. s an integer: blow-ups are uniform on (s+1)-planes.** Now m = s+1. By (A6), (A7) and a diagonal choice of the parameters there are a set S of times of density one (|[0,T] \ S| = o(T)) and parameters N(t) -> oo, eta(t) -> 0 such that, as t -> oo in S: D(t) -> m; mu_0{x not t-good} -> 0; all errors in (A4), (A5) tend to 0 for every fixed k; and, as E|m_t|^2 = d - D(t) -> d-m while (A7) holds, E[m_t.H_* m_t] -> 0 for H_* = I - Q_* = E[H_X|X_r].

Lemma A. Let t_j -> oo in S, r_j = e^{-t_j}, delta > 0. There are Y_j in Y with mu_0(Y_j) >= 1-delta such that for all x_j in Y_j a subsequence of mu_j = mu(x_j + r_j .)/mu(B(x_j,r_j)) converges vaguely to c_m H^m|_L, L an m-dimensional linear subspace, c_m = 1/H^m(L n B(0,1)).
Proof. Let Xi_j(xi) = m_t.H_*m_t + P(X' not t_j-good | X_r = xi). As E Xi_j(X_r) -> 0, for x outside a set of small mu_0-measure E[Xi_j(X_r)|X = x] -> 0, i.e. int_{|z|<=R} Xi_j(x_j+r_j z)dz -> 0 for every R. We also require: x_j is t_j-good; mu(B(x_j,R r_j) \ Y) = o(mu(B(x_j,R r_j))) for every R (density theorem and Egorov); E[|Z|^2 | X_r] has conditional mean <= 2d/delta given X = x_j. Let nu_j = mu_0(x_j + r_j .)/a_j with a_j such that int e^{-|u|^2/2}dnu_j = 1, and L_j(z) = log int e^{z.u-|u|^2/2}dnu_j(u), a convex function with L_j(0) = 0 and grad L_j(z) = z - m_t(x_j+r_j z). The last requirement bounds int_{|z|<=R}|grad L_j| for every R, so the convex functions L_j are locally uniformly bounded; hence, along a subsequence, L_j -> L_oo with all derivatives locally uniformly, nu_j -> nu vaguely, int e^{z.u-|u|^2/2}dnu = e^{L_oo(z)}, nu is not 0. Let H_{x_j} -> H; H is symmetric, 0 <= H <= 1, tr H <= m. By (A5) for x = x_j, u.(I-H)u = 0 for the limits u of good points, and non-good points have vanishing nu_j-mass in each ball; so nu is carried by L = ker(I-H), dim L <= m. By (A5) H_* -> H in measure on every ball in z, so H^{1/2}(z - grad L_oo(z)) = 0 for all z: the function int e^{-|z-u|^2/2}dnu(u) is invariant under translations in L. Gaussian convolution is injective on such measures, so nu is invariant under L, nu = c H^{dim L}|_L. For this nu (and X = 0) the conditional mean of |Z-m_t|^2 is E|P_L Z|^2 = dim L <= m; since the mean over X of E[|Z-m_t|^2 | X] is D(t_j) -> m, dim L = m outside a set of small measure (|Z|^2 is uniformly integrable). Finally mu_0 may be replaced by mu/mu(Y) because of the density condition. QED

**A8. Slow variation.** Let l(x,t) = log psi(x,e^{-t}), and for integers i >= 0 let a_i(x) be the oscillation of l(x,.) on [i,i+1], Delta_i = l(x,i+1)-l(x,i) <= s+1. By Lemma A (delta arbitrary, monotonicity of mu(B(x,r)) in r) a_i -> 0 in mu_0-measure when i -> oo in a set of density one. Claim:

(A8) (1/T) sum_{i<T} int a_i dmu_0 -> 0.

As a_i <= |Delta_i| + 2(s+1) and Delta_i^+ <= s+1, it suffices that sum_{i<T} int Delta_i^- dmu_0 = sum int Delta_i^+ dmu_0 - int (l(x,T)-l(x,0))dmu_0 <= o(T), i.e. int l(x,T)dmu_0 >= -o(T). From h' = D-d and (A7), h(T) <= (m-d+o(1))T, i.e. E log p_T(X_r) >= (d-m-o(1))T, r = e^{-T}. Let q_T = T^{2/3}. For |z| <= q_T, p_T(x+rz) <= r^{-d}(mu_0(B(x,2q_T r)) + e^{-q_T^2/2}); the event |Z| > q_T contributes at most dT P(|Z|>q_T) = o(1). So int log(mu_0(B(x,2q_T r)) + e^{-2dT})dmu_0 >= -(m+o(1))T. The set where mu_0(B(x,2q_T r)) < e^{-i} has measure <= C e^{dT-i}, so the term e^{-2dT} may be dropped at the cost O(1). With T' = T - log(2q_T) = T-o(T) and l(x,T') = mT' + log mu(B(x,e^{-T'})) this is the assertion at time T'.

**A9. End of the proof for integer s.** By (A8) and the weak (1,1) bound for the discrete maximal function on {0,...,3T} we find T_j -> oo, integers t_j in [T_j/2,T_j] (in a set of density one, so that Lemma A applies along t_j) and eta_j -> 0 such that, outside a set of mu_0-measure o(1), sum_{|i-t_j|<=h, 0<=i<=3T_j} a_i(x) <= eta_j h for 1 <= h <= 2T_j. Let Y'_j be the set of these x in Y. With r_j = e^{-t_j} and h = t_j: |l(x,t_j)| <= eta_j t_j + C, i.e. psi(x,r_j) >= c r_j^{eta_j}. For x in Y'_j:
 (A9) psi(x,q) <= C (q/r_j)^{eta_j} psi(x,r_j) for r_j <= q <= 1, psi(x,q) <= C (r_j/q)^{1/4} psi(x,r_j) for 0 < q <= r_j
(for q >= e^{-3T_j} from the bound on the sums; for q = e^{-t}, t >= 3T_j >= 3t_j, from psi(x,q) <= C e^{t/8}, since t/8 + eta_j t_j <= (t-t_j)/4 for large j).
Since int 1_{|x-y|<=q} dmu_0(x)/mu_0(B(x,q)) <= C(d) for all y (cover B(y,q) by balls of radius q/2), Fubini gives, for mu_0-most x and every fixed R, mu_0(B(x,R r_j) \ Y'_j) = o(mu_0(B(x,R r_j))). So we can choose x_j in Y'_j to which Lemma A applies and such that also mu'_j := the part of mu_j coming from Y'_j converges to c_m H^m|_L (same subsequence).

Fix N >= 4, sigma_j = psi(x_j,r_j), and for |u| < 2 put
 g_j(u) = int_{|y|<=N} K_s(u-y)dmu_j(y), f_j(u) = (sigma_j r_j)^{-1} int_{|y-x_j|>N r_j} [K_s(x_j+r_j u-y) - K_s(x_j-y)]dmu(y).
As mu(B(x_j,r_j)) = sigma_j r_j^{s+1}, the equation V(x_j+r_j u) = V(x_j) = 0 reads
 (A10) f_j(u) + g_j(u) - g_j(0) = 0 for mu'_j-a.e. u, |u| < 2.
 1. By (A9) (for the points of Y'_j; psi(z,r_j) <= C sigma_j for z in Y'_j, |z-x_j| <= 2r_j), int_{|u-y|<q}|u-y|^{-s}dmu_j(y) <= C q^{3/4} for q <= 1 and mu'_j-a.e. u, and for u = 0. So |g_j| <= C_N mu'_j-a.e. and at 0, and for Lipschitz T with support in |u| < 2, int g_j.T dmu'_j -> c_m^2 int_L int_{L n B(0,N)} K_s(u-y).T(u) dH^m(y)dH^m(u).
 2. |D^2 f_j(u)| <= C(r_j/sigma_j) int_{|v|>N r_j}|v|^{-s-2}dmu <= C(r_j/sigma_j)(1 + int_{N r_j}^1 psi(x_j,q)q^{-2}dq) <= C by (A9) and sigma_j >= c r_j^{eta_j}. Also f_j(0) = 0, and |f_j| <= C_N at mu'_j-a.e. u by (A10).
 3. Choose points u_j^i of the support of mu'_j (where (A10) holds) converging to an orthonormal basis of L; L_j = span(u_j^i) -> L. By 2, |Df_j(0)u_j^i| <= C_N, so |Df_j(0)|_{L_j}| <= C_N. Df_j is a symmetric matrix (K_s is a gradient), so also |P_{L_j}Df_j(0)| <= C_N. Therefore F_j = P_{L_j}f_j is bounded in C^{1,1}(|u|<2), and F_j -> F in C^1 along a subsequence. By (ii) of A2, div_L F = lim tr_{L_j}Df_j >= 0.
 4. Test (A10) with T_j(u) = phi_0(|u|)P_{L_j}u, phi_0 >= 0 a smooth function, phi_0 = 0 on [2,oo), phi_0(0) > 0; phi_0(|u|)u = -grad_L Psi_0(|u|) on L, Psi_0(q) = int_q^oo q'phi_0(q')dq' >= 0. The first term tends to c_m int_L phi_0 F.u = c_m int_L Psi_0(|u|)div_L F >= 0. The third tends to 0 (g_j(0) is bounded, int_L phi_0(|u|)u = 0). In the second, on the m-plane L, m = s+1, K_s(v) = v|v|^{-m} is the Newtonian field, so int_{L n B(0,N)}K_s(u-y)dy = (|S^{m-1}|/m)u for |u| < N and the limit is c_m^2(|S^{m-1}|/m)int_L phi_0|u|^2 > 0. The sum is 0: a contradiction. So mu = 0, and Theorem T is proved for every real s in (1,d-2]. QED

## Part B. The sign condition and a positive quadratic form

From now on t = d-s (codimension; the scale variable will be written explicitly when needed). phi(z,T) = Im log Gamma(z+iT) for z > 0, T > 0 (continuous, 0 at T = 0), extended by phi(z) = phi(z+1) - arg(z+iT), 0 < arg < pi, to z > -1. phi' = d/dz phi = sum_{n>=0} T/((n+z)^2+T^2) > 0; so phi'(z') < phi'(z) if z' > |z|, and phi is strictly concave on [0,oo). For k = 0,1,2,... put

Theta_k(T;a,s) = phi((k+s+a)/2) + phi((k+t-a)/2) - phi((k-1+a)/2) - phi((k+d+1-a)/2).

**B1. Lemma.** Let s = n be an integer, 2 <= n <= d-2, and assume (H) for s = n or the additional cases of (M2). Then 0 < Theta_k(T;a,n) < pi for all k >= 0, T > 0, 0 <= a < 1, and lim_{T->0}(pi-Theta_0)/T > 0.
Proof. (1) d/da Theta_k = (1/2)[phi'((k+s+a)/2)-phi'((k-1+a)/2)] - (1/2)[phi'((k+t-a)/2)-phi'((k+d+1-a)/2)] < 0. At a = 1 the four arguments are (k+s+1)/2, (k+t-1)/2, k/2, (k+d)/2, all >= 0, with equal sums of the two pairs, and strict concavity gives Theta_k(T;1) > 0. So Theta_k > 0 for a < 1, and it is enough to prove Theta_k < pi (and the statement on the limit) for a = 0.
(2) a = 0: Theta_k = phi((k+s)/2)+phi((k+t)/2)-phi((k-1)/2)-phi((k+d+1)/2) is symmetric in s, t and increasing in s and in t (d/ds = (1/2)[phi'((k+s)/2)-phi'((k+d+1)/2)] > 0). The pairs (s,t) in question satisfy s <= 3, or t <= 3, or {s,t} = {4,t'} with t' <= 11, or {5,5}, {5,6}, {5,7}. (For (H) with d <= 11 and s,t >= 4: (4,<=7), (5,<=6); (M2): (4,<=11), (5,7).) By monotonicity and symmetry it is enough to treat s = 3 (t arbitrary), (s,t) = (4,11) and (5,7). Write z = (k-1)/2 and A(x) = arg(x+iT). Since phi(x+1)-phi(x) = A(x):
 s = 3: Theta_k = A(z)+A(z+1) - [phi((k+t)/2+2)-phi((k+t)/2)];
 (5,7): Theta_k = sum_{i=0}^2 A(z+i) - sum_{i=4}^6 A(z+i);
 (4,11): Theta_k = sum_{i=0}^5 A(z+i) - sum_{i=0}^5 A(z+5/2+i).
Always A(z)+A(z+1) <= pi, since z+(z+1) = k >= 0 (equality for k = 0). The bracket for s = 3 is > 0 (and ~ cT, c > 0). So this case is done.
(3) *Transport remark.* If x_j, y_i > 0 and there are weights l_ij >= 0, sum_j l_ij <= 1, l_ij = 0 unless y_i >= x_j, sum_i l_ij/y_i >= 1/x_j, then sum_i arctan(T/y_i) >= sum_j arctan(T/x_j) for all T >= 0, because y/(y^2+T^2) = (1/y)/(1+T^2/y^2) >= (1/y)/(1+T^2/x^2) for y >= x; the inequality is strict for T > 0, and strict to first order at T = 0, if some y_i has unused weight.
 (5,7), k = 0: x = 3/2; y = 7/2, 9/2, 11/2: 2/7+2/9+2/11 = 0.6897.. > 2/3.
 (4,11), k = 0: x = 3/2, 5/2, 7/2, 9/2; y = 2,...,7. 1/4.5 = 0.22223 is covered by 1/7 and 0.0794 of 1/6; 1/3.5 = 0.28572 by the remaining 0.0872 of 1/6 and 0.1986 of 1/5; 1/2.5 = 0.4 by the remaining 0.0014 of 1/5, 1/4 and 0.1486 of 1/3; 1/1.5 = 0.66667 by the remaining 0.1847 of 1/3 and 1/2 (sum 0.6847).
 (5,7), k >= 1 (z >= 0): x = z+2; y = z+4, z+5, z+6: 1/(z+4)+1/(z+5)+1/(z+6) > 3/(z+6) >= 1/(z+2).
 (4,11), k >= 1: x = z+i (i = 2,..,5); y = z+i+1/2 (i = 2,..,5) and z+13/2, z+15/2. The deficit sum_{i=2}^5 (1/2)/((z+i)(z+i+1/2)), multiplied by z+15/2, is decreasing in z and equals 1.452 at z = 0, while (z+15/2)(1/(z+13/2)+1/(z+15/2)) >= 2.
Hence in all cases Theta_k = A(z)+A(z+1) - (positive) < pi, and for k = 0 the positive term is ~ cT, c > 0. QED

**B2. Lemma.** Let n be as in B1 and 0 < a_1 < 1. There is l_0 in (0,1/8) such that 0 < Theta_k(T;a,s) < pi for all k >= 0, T > 0, |s-n| <= l_0, -l_0 <= a <= a_1; moreover (pi-Theta_0)/T has a positive limit as T -> 0, uniformly in (a,s).
Proof. Step (1) of B1 (it uses only s > 1+2|a| and t > a) gives Theta_k(T;a,s) > Theta_k(T;1,s) > 0. Upper bound: |phi'(z)-phi'(z+b)| <= C(b)min(1/T,1/z) for z >= 1, and the same with 1/T for all z > -1 if T >= 1; so Theta_k -> 0 uniformly as k+T -> oo. On the compact sets {k <= k_0, T_1 <= T <= T_0} the strict inequality of B1 is stable under small changes of s and of a (a < 0 included). For T -> 0: Theta_k -> 0 if k >= 2. For k = 0, pi-Theta_0 = c_0(a,s)T + O(T^3) with c_0 continuous and c_0(a,n) >= c_0(0,n) > 0 for 0 <= a <= a_1. For k = 1, Theta_1 = arg(a/2+iT) + O(T), where arg(a/2+iT) <= pi/2 if a >= 0, and pi - arg(a/2+iT) = arctan(2T/|a|) >= min(pi/4, T/|a|) exceeds the term O(T) if a < 0, |a| and T are small. QED

**B3. The quadratic form.** Let |s-n| <= l_0, -l_0 <= a <= a_1 < 1, K = K_s, G_a(r) = r^{1-s-2a}/(s-1+2a), so that grad G_a(|v|) = -|v|^{-2a}K(v). Put

T_a(v,u) = -|v-u|^{-2a} K(v).K(v-u) - (1-a)|v|^{-s-1}(G_a(|v-u|)-G_a(|u|)),
T_a^#(v,u) = T_a(v,u) - a|u|^{-2a} K(u).K(v) 1_{|v|<|u|}.

Let m be a signed measure with bounded density and compact support in R^d \ {0}, P_m(r) = int_{|v|<r} K dm, and suppose P_m(r) = 0 for large r. Let Y_{kl} be an orthonormal basis of the spherical harmonics of degree k, and define M_{kl} by int h(t)M_{kl}(t)dt = int h(log 1/|v|)|v|^{-s-a}Y_{kl}(v^)dm(v); f^(tau) = int e^{i tau t}f(t)dt.

Lemma. Q_a(m) := - int int T_a^# dm dm - a^2 int_0^oo r^{-2a}|P_m(r)|^2 dr/r = (1/2pi) sum_{k,l} int t_k(tau)|M_{kl}^(tau)|^2 dtau, t_k(tau) = tau Im C_k(tau),
C_k(tau) = g Gamma((k+s+a+i tau)/2) Gamma((k-1+a-i tau)/2) / [Gamma((k+t-a-i tau)/2) Gamma((k+d+1-a+i tau)/2)], g = g(d,s,a) > 0.
For tau > 0, arg C_k(tau) = Theta_k(tau/2;a,s) (mod 2pi). So t_k is even, and t_k > 0 for tau != 0 by B2.

Proof. Let a != 0 (a = 0 follows by continuity in a for fixed m). Phi(v) = int (G_a(|v-u|)-G_a(|u|))dm(u) is C^1, Phi(0) = 0, and int int T_a dm dm = int |v|^{-s-1}(v.grad - (1-a))Phi dm(v). If a < 0 replace Phi by Phi - v.grad Phi(0); this changes the integral by a multiple of grad Phi(0). int K dm = 0. Let Phi_{kl}(r) = int Phi(r omega)Y_{kl}(omega)d omega, h_{kl}(t) = e^{(1-a)t}Phi_{kl}(e^{-t}). Psi = int G_a(|.-u|)dm(u) satisfies Psi_{kl} = O(r^k) (r -> 0), O(r^{1-s-2a-k}) (r -> oo); by homogeneity, for 1-s-2a-k < Re b < k,
int_0^oo r^{-b}Psi_{kl}(r)dr/r = C_k(b) int |u|^{1-s-2a-b}Y_{kl}(u^)dm(u), where G_a * (r^{b-A}Y_k) = C_k(b) r^b Y_k, A = d+1-s-2a in (0,d).
By Stein (Singular Integrals, Ch. III, Thm 5: the Fourier transform of P_k(x)|x|^{-k-d+alpha} is i^k pi^{d/2-alpha} Gamma((k+alpha)/2)/Gamma((k+d-alpha)/2) P_k(xi)|xi|^{-k-alpha}), applied to alpha = d+b-A and alpha = d+b, C_k(b) = g Gamma((k+d+b-A)/2)Gamma((k-b)/2)/[Gamma((k+A-b)/2)Gamma((k+d+b)/2)]; at b = 1-a+i tau this is C_k(tau). The integrals of r^{-b}Phi_{kl} on the line Re b = 1-a in (0,2) converge and are the analytic continuations of the integrals above (for k = 0 the constant term, and for k = 1, a < 0 the linear term of Psi at 0 is subtracted, which is what one meets in crossing the poles b = 0, b = 1). So h_{kl}^ = C_k M_{kl}^. Since (r d/dr - (1-a))Phi_{kl} = -e^{-(1-a)t}h_{kl}'(t), int int T_a dm dm = - sum int h_{kl}' M_{kl} dt = (1/2pi) sum int i tau C_k |M_{kl}^|^2 dtau = -(1/2pi) sum int t_k|M_{kl}^|^2 (the left side is real; |tau C_k| is bounded and sum int |M_{kl}|^2 < oo). Finally int int (T_a - T_a^#)dm dm = a int_0^oo r^{-2a}P_m.dP_m = a^2 int r^{-2a}|P_m|^2 dr/r. QED

**B4. Lemma.** Decreasing l_0 if necessary: for each k_0 and zeta in C_c^oo(R) there is c > 0 such that for all |s-n| <= l_0, -l_0 <= a <= a_1 and m as in B3, Q_a(m) >= c sum_{k<=k_0,l} int |(zeta * M_{kl})'(t)|^2 dt.
Proof. It is enough that t_k(tau) >= c min(tau^2,|tau|^{-B}), k <= k_0, because |tau zeta^(tau)|^2 is then <= C t_k(tau). For |tau| in a compact subset of (0,oo): B2 and continuity. For |tau| -> oo Stirling's formula gives |C_k| ~ c|tau|^{-(t+1)+2a} and tau Theta_k -> const > 0, so t_k >= c|tau|^{-B}. For tau -> 0: if k >= 2, C_k(0) > 0, Theta_k ~ c tau; if k = 0, C_0(0) < 0 is finite and pi - Theta_0 ~ c tau; both give t_k >= c tau^2, uniformly. For k = 1, C_1 = 2(a+i tau)(a^2+tau^2)^{-1}R(a,tau), R smooth, R(a,0) > 0 for small |a|, Im R = O(tau); so t_1 = 2tau(tau Re R + a Im R)/(a^2+tau^2) >= c tau^2/(a^2+tau^2) >= c tau^2 for |a|, |tau| small; for a >= a_2 > 0 argue as for k >= 2. QED

## Part C. A weighted identity for measures with small V on the support

**C0. Setting.** |s-n| <= l_0, K = K_s; mu = rho m_d, rho >= 0 continuous with compact support; theta(x,r) = r^{-s}mu(B(x,r)) <= 1 for all x, r; V = K*mu (continuous), |V| <= eps <= 1 on supp mu. *Weights*: a is a smooth nonincreasing function on R with values in [-l,a_1], 0 < l <= l_0, 0 < a_1 < 1, a = a_1 on (-oo,T_*], T_* >= 1, |a'|,|a''| <= delta <= 1, a = -l near +oo; omega(t) = exp(2 int_0^t a), w^(r) = omega(log 1/r), w = w^ v_1, v_1 smooth, v_1 = 1 on r <= 1/2, v_1 = 0 on r >= 1. For r_1 <= r_2
(C1) (r_1/r_2)^{2l_0} w^(r_2) <= w^(r_1) <= (r_2/r_1)^{2a_1} w^(r_2); W := int_0^1 w^ dr/r < oo.
Energy: E(B) = int_B int_0^1 w^(r)theta(x,r)^2 dr/r dmu(x). We suppose that E := E(B(0,1)) >= (1/2)E(B(p,1)) for all p; then int_{B(0,R)} int_0^R w^ theta^2 dr/r dmu <= C_R(E+1). C depends on d, n, a_1, l_0, but not on l, delta, T_*, eps, mu.
Let v(r) be a smooth cut-off, v = 1 on [0,1], v = 0 on [2,oo); V^{(r)}(x) = int v(|x-y|/r)K(x-y)dmu(y), V^{>r} = V - V^{(r)}. Let q_r(x) = r^{-1}int_0^{4r}theta(x,rho)drho, Q_r(x) = int_r^oo theta(x,rho)(r/rho)drho/rho. Then int_{|x-y|<=2r}|x-y|^{1-s}dmu(y) <= Crq_r(x), and |V^{>r}(x)-V^{>r}(y)| <= C(|x-y|/r)Q_r(x) for |x-y| <= 2r.

**C1. Lemma.** For 0 < r <= 2 and every p: int_{B(p,1)}|V^{(r)}|^2dmu <= C, and int_{B(p,1)}|V^{(r)}|^2dmu <= C int_{B(p,7)}(q_r^2+Q_r^2)dmu + C(eps^2+r^4). Hence int_{B(0,5)}int_0^1 w^(r)|V^{(r)}|^2 dr/r dmu <= C(E+1+eps^2 W).
Proof. Let eta be a cut-off, eta = 1 on B(p,1), supp eta in B(p,3), chi_1 = eta^2. As v(|.|/r)K is odd,
int chi_1|V^{(r)}|^2 = int chi_1 V^{(r)}.V - (1/2) int int v K(x-y).[chi_1 V^{>r}(x)-chi_1V^{>r}(y)]dmu dmu.
Here |chi_1(x)-chi_1(y)| <= C|x-y|(eta(y)+|x-y|), so the last term is at most C int_{N}[q_rQ_r + rq_r eta|V^{>r}| + r^2q_r|V^{>r}|]dmu, N = B(p,7). With |V^{>r}| <= eps+|V^{(r)}| on supp mu and Cauchy-Schwarz, int chi_1|V^{(r)}|^2 <= C int_N(q_r^2+Q_r^2+eps^2)dmu + Cr^4 int_N|V^{(r)}|^2dmu. As q_r <= 4, Q_r <= 1, the finite number S(r) = sup_p int_{B(p,1)}|V^{(r)}|^2dmu satisfies S(r) <= C+Cr^4S(r), so S(r) <= C for r <= r_0, and for r_0 <= r <= 2 because |V^{(r)}-V^{(r_0)}| <= C. The second claim follows. For the third use Schur's test: w^(r)^{1/2}w^(rho)^{-1/2}rho/r <= (rho/r)^{1-l_0} for rho <= r, w^(r)^{1/2}w^(rho)^{-1/2}r/rho <= (r/rho)^{1-a_1} for rho >= r, and int_0^1 w^ r^4 dr/r <= C. QED

**C2. The kernel.** h(r) = w(r) + (1/2)rw'(r) (= (1-a(log 1/r))w(r) for r <= 1/2), G(r) = int_r^oo rho^{-s}h(rho)drho, so grad G(|v|) = -h(|v|)K(v); G(r) = 0 for r >= 1, |G(r)| <= Cr^{1-s}w^(r). For v = y-x, u = z-x let
T_w(v,u) = v(|v|){-w(|v-u|)K(v).K(v-u) - |v|^{-s-1}[G(|v-u|)-G(|u|)]}.
Let chi be smooth, chi = 1 on B(0,1), supp chi in B(0,2), 0 <= chi <= 1, and mu_x = mu(x+.).

Lemma. |int chi(x) int int T_w dmu_x dmu_x dmu(x)| <= C(1+eps W^{1/2})(1+E^{1/2}).
Proof. The integral is -I_1-I_2. *I_1* = int int int chi(x)v(|x-y|)K(y-x).w(|y-z|)K(y-z) = int Lambda.V^w dmu, V^w = (wK)*mu, Lambda(y) = int chi(x)v(|x-y|)K(y-x)dmu(x) = chi V^{(1)}(y)+R(y) = chi V(y) + Gamma(y), Gamma = -chi V^{>1}+R, R(y) = int(chi(x)-chi(y))v K(y-x)dmu(x).
 First, |int chi V.V^w| <= eps int_{B(0,2)}|V^w|dmu <= C eps int_{B(0,2)}int_0^1 w^ theta dr/r dmu <= C eps W^{1/2}(E+1)^{1/2}. Second, int Gamma.V^w dmu = (1/2)int int(Gamma(y)-Gamma(z)).w K(y-z)dmu dmu. For |y-z| = q <= 1: |R(y)-R(z)| <= C int_{|x-y|<=3q}|x-y|^{1-s}dmu(x)+(same with z)+Cq int_{2q<=|x-y|<=4}|x-y|^{-s}dmu(x) <= Cq(1+log 1/q), and |chi V^{>1}(y)-chi V^{>1}(z)| <= Cq(1+|V^{>1}(y)|1_{B(0,3)}(y)). So this term is at most C int_{B(0,5)}(1+|V^{>1}(y)|)int_0^1 w^(r)r(1+log 1/r)theta(y,r)dr/r dmu(y) <= C(int_{B(0,5)}(1+|V^{>1}|)^2dmu)^{1/2}(E+1)^{1/2} <= C(E+1)^{1/2}, by C1 and int_0^1 w^ r^2(1+log 1/r)^2 dr/r <= C (a_1 < 1).
 *I_2* = int int int chi(x)v(|x-y|)|x-y|^{-s-1}[G(|y-z|)-G(|x-z|)] = (1/2)int int int(chi(x)-chi(y))v|x-y|^{-s-1}[G(|y-z|)-G(|x-z|)] (x <-> y). Let c = |x-y| <= 2, alpha = |y-z|, beta = |x-z|. If c <= alpha/2 the integrand is <= Cc^{1-s}alpha^{-s}w^(alpha)1_{alpha<=2}; integrating in x first gives <= C int_{B(0,5)}int_0^2 w^(r)r theta dr/r dmu. If c > alpha/2, the integrand is <= Cc^{-s}[alpha^{1-s}w^(alpha)1_{alpha<=1}+beta^{1-s}w^(beta)1_{beta<=1}], beta <= 3c; integrate c^{-s} first (it gives 1+log 1/alpha, resp. 1+log 1/beta). In all cases the bound is C int_{B(0,5)}int_0^2 w^ r(1+|log r|)theta dr/r dmu <= C(E+1)^{1/2}. QED

**C3. The long-range part.** Let T_w^#(v,u) = T_w(v,u) - (w-h)(|u|)K(u).K(v)1_{|v|<|u|}; here w-h = -(1/2)rw' (= a w for r <= 1/2). P(x,r) = int_{|v|<r}K(v)dmu_x(v). Since mu has bounded density,
int int (T_w-T_w^#)dmu_xdmu_x = int_0^1 (w-h)P.dP = -(1/2)int_0^1 (w-h)'(r)|P(x,r)|^2dr,
and for r <= 1/2, t = log 1/r: -(1/2)r(w-h)'(r) = (1/2)(a omega)'(t) = (a^2+a'/2)omega(t). As |P(x,r)+V^{(r)}(x)| <= Ctheta(x,2r), C1 gives

(C2) int_{B(0,5)}int_0^1 w^|P|^2 dr/r dmu <= C(E+1+eps^2W), int_{B(0,5)}|P(x,r)|^2dmu <= C (0 < r <= 2).

As a' <= 0, C2 and (C2) yield, with Q_w(mu_x) := -int int T_w^# dmu_xdmu_x - int_0^{1/2}a^2w^|P|^2 dr/r,

(C3) int chi(x)Q_w(mu_x)dmu(x) <= (1/2)int chi int_0^{1/2} a'w^|P|^2 dr/r dmu + C(1+eps W^{1/2})(1+E^{1/2}) <= C(1+eps W^{1/2})(1+E^{1/2}).

**C4. Kernel estimates.** T^s(v,u) = (1/2)(T_w^#(v,u)+T_w^#(u,v)). Let l_1 <= l_2 <= l_3 be the numbers |v|, |u|, |v-u| in increasing order. Then
(C4) |T^s(v,u)| <= C l_1^{1-s}l_2^{-s-1}(w^(l_1)+w^(l_2)), and T^s = 0 unless l_3 <= 4;
(C5) int_{B(0,2)}int int l_1^{1-s}l_2^{-s-1}(w^(l_1)+w^(l_2))(1+log l_2/l_1)^2 1_{l_3<=6} dmu_xdmu_xdmu(x) <= C(E+1).
Proof of (C4). If l_1 = |v-u| <= |v|/2: symmetrization of the first term gives w(l_1)|v K(v)-v K(u)||K(v-u)|/2 <= Cw^(l_1)l_1^{1-s}|v|^{-s-1}; the terms with G and with w-h are bounded directly. If l_1 = |v| <= |u|/2: W(u) := w(|u|)K(u) is odd, grad G(|.|)(u) = -h(|u|)K(u), so by Taylor's formula -K(v).W(v-u) = K(v).W(u)+O(|v|^{1-s}|u|^{-s-1}w^(|u|)), -|v|^{-s-1}[G(|u-v|)-G(|u|)] = -h(|u|)K(u).K(v)+O(|v|^{1-s}|u|^{-s-1}w^(|u|)); the sum of the main terms is cancelled by the term with w-h. The other order, T_w^#(u,v) with |v| <= |u|/2, is estimated directly by C|u|^{-2s}w^(|u|)+C|u|^{-s-1}|v|^{1-s}w^(|v|). If the three lengths are comparable, all terms are <= Cl_1^{-2s}w^(l_1).
Proof of (C5). Take as base point an end point y of the shortest side; the integral is at most C int_{B(0,9)}int int_{r_1<=r_2<=12} theta(y,r_1)theta(y,r_2)(r_1/r_2)(w^(r_1)+w^(r_2))(1+log r_2/r_1)^2 (dr_1/r_1)(dr_2/r_2)dmu(y), and by (C1) (r_1/r_2)(w^(r_1)+w^(r_2)) <= 2(r_1/r_2)^{1-max(a_1,l_0)}(w^(r_1)w^(r_2))^{1/2}; use Schur's test.

**C5. Windows.** Let L >= 2 and psi_i (i in Z) be smooth, sum psi_i^2 = 1, supp psi_i in [(i-1)L,(i+1)L], |psi_i'| <= C/L. For i >= 2, x in supp mu, let m_i = m_i^x be the signed measure psi_i(log 1/|v|)mu_x + n_i, dn_i = -(d/|S^{d-1}|)|v|^{s-d}psi_i'(log 1/|v|)P(x,|v|).v^ dv; it has bounded density and compact support in R^d\{0}, and a direct computation gives P_{m_i}(r) = psi_i(log 1/r)P(x,r). Let r_i = e^{-iL}, a_i = a(iL), w_i(r) = w(r_i)(r/r_i)^{-2a_i}, and Q_i(m) = w(r_i)r_i^{2a_i}Q_{a_i}(m) (Q_a of B3, i.e. the form Q_w for the pure power w_i). By B3, Q_i(m_i) >= 0.

Lemma. sum_{i>=2} int chi(x)Q_i(m_i^x)dmu(x) <= C(1/L + delta L^2)(E+1+eps^2W) + C_L(1+eps W^{1/2})(1+E^{1/2}) if delta L^2 <= 1.
Proof. We compare the left side with (C3). (1) 1-sum_i psi_i(t)psi_i(t') = (1/2)sum_i(psi_i(t)-psi_i(t'))^2 <= C|t-t'|^2/L^2, and |t_v-t_u| <= C(1+log l_2/l_1) for t_v = log 1/|v|. So replacing int int T^s by sum_{i in Z} int int T^s psi_i(t_v)psi_i(t_u) costs C(E+1)/L^2 by (C5). The terms with i <= 1 contain only pairs with |v|,|u| >= e^{-2L}, so l_2 >= e^{-2L}/2; by (C4), theta <= 1 and int_0^1 w^(r)r^2dr/r <= C they are bounded by C_L int_{B(0,9)}int_0^4 w^(r)r theta dr/r dmu <= C_L(1+E^{1/2}); int_{e^{-2L}}^{1/2}a^2w^|P|^2 dr/r contributes at most C_L by (C2). (2) On the window i, |log(w/w_i)| <= CdeltaL^2 and r|(w-w_i)'|, |h-(1-a_i)w_i|, r|(h-(1-a_i)w_i)'| <= CdeltaL^2w for e^{-(i+2)L} <= r <= e^{-(i-1)L}. So in (C4) the difference of the kernels for w and w_i has the additional factor C(deltaL^2+1_{l_1<e^{-L}l_2}) (w_i satisfies (C1) as well), and with (C5) the total error is C(deltaL^2+L^{-2})(E+1) (on l_1 < e^{-L}l_2 use 1 <= L^{-2}(1+log l_2/l_1)^2). (3) |n_i| <= (C/L)|v|^{s-d}|P(x,|v|)|dv on the window; since int_{|u-v|<|v|/2}|u-v|^{1-s}w^(|u-v|)du <= C|v|^{d+1-s}w^(|v|), (C4) and Schur's test bound the terms of int int T^s dm_idm_i containing n_i by (C/L)int (w^theta^2+w^|P|^2)dr/r over the window (extended by factors with exponential weights); use (C2). (4) |a^2w-a_i^2w_i| <= CdeltaL^2w and sum psi_i^2 = 1 for the terms with |P|^2. QED

**C6. Conclusion.** For zeta in C_c^oo(R) and a spherical harmonic Y_{kl} let N_{zeta,kl}(x,t) = int zeta(t-log 1/|v|)|v|^{-s}Y_{kl}(v^)dmu_x(v). Then, if deltaL^2 <= 1,

(C6) int chi(x) int_{3L}^oo omega(t)|(d/dt + a(t))N_{zeta,kl}(x,t)|^2 dt dmu(x) <= C'[(1/L+deltaL^2)(E+1+eps^2W) + C_L(1+eps W^{1/2})(1+E^{1/2})], C' = C'(zeta,k), L >= L(zeta).

Proof. By B4 (its constant is uniform for zeta in the compact family zeta e^{b t}, |b| <= 1) applied with zeta^i(t) = zeta(t)e^{a_i t}, Q_i(m_i) >= c w(r_i)r_i^{2a_i} int |(d/dt)(zeta^i * M_{kl}[m_i])|^2dt, and zeta^i * M_{kl}[m_i](t) = e^{a_i t} int zeta(t-log 1/|v|)|v|^{-s}Y_{kl}(v^)dm_i(v). Replace m_i by psi_i(t)mu_x: the terms with n_i and the commutator with psi_i are O(1/L) times expressions bounded in L^2(w^ dt) by theta and |P|; replace a_i by a(t) and w(r_i)e^{2a_i(t-iL)} by omega(t) (errors deltaL^2). Sum over i. QED

## Part D. Theorem G: density is controlled by V on the support

**Theorem G.** Let n be an integer, 2 <= n <= d-2, and assume (H) for s = n, or the cases of (M2). There is eta in (0,l_0) such that for every s in [n,n+eta) there is C(s,d) with
theta(x,r) = r^{-s}mu(B(x,r)) <= C(s,d) sup_{supp mu}|K_s*mu| for all x, r and all mu = rho m_d, rho >= 0 continuous with compact support.

**D0. Reduction.** If Theorem G is false, there are s_j in [n,n+1/j) (either s_j = n for all j, or s_j > n for all j) for which no finite constant exists. Scaling mu -> lambda^{-s}mu(lambda .) and translations change neither V nor the set of values of theta, and mu -> c mu multiplies both by c; sup theta is finite and attained. So for every j and *every* eps > 0 there is mu = rho m_d with sup theta = 1 = theta(0,1), |V| <= eps on supp mu (s = s_j).

**D1. Proposition.** Let 0 < a_1 < 1. There is C_* such that for every T >= 1 there is j_0 and, for j >= j_0, a number eps(j,T) > 0 with: if s = s_j, mu = rho m_d, sup theta <= 1, |V| <= eps(j,T) on supp mu, then int_{B(p,1)}int_0^T e^{2a_1t}theta(x,e^{-t})^2dt dmu(x) <= C_* for all p.

**D2. D1 implies Theorem G.** By D0 and a diagonal argument choose mu_j (s = s_j) with theta_j(0,1) = 1 = sup theta_j, |V_j| <= eps_j on supp mu_j, eps_j so small that for each a_1 = 1-1/i the bound of D1 holds with T = T_j -> oo for j >= j(i). A subsequence of mu_j converges vaguely to mu with mu(B(x,r)) <= r^n, mu(B(0,1)) >= 1, and (lower semicontinuity, Fatou) int_B int_0^1 theta^2r^{-kappa}dr/r dmu < oo for all balls B and all kappa < 2 (theta with s = n). mu is reflectionless for s = n: let f, g be as in the definition; take f_j = f - c_jf_0, f_0 a fixed bump with int f_0dmu > 0, c_j -> 0 such that int f_jdmu_j = 0. Then <f_j>_{mu_j} = -int f_j.V_jdmu_j = O(eps_j). In the first integral of <f_j> the integrand is O(|x-y|^{1-s_j}) and int int_{|x-y|<q, bounded}|x-y|^{1-s_j}dmu_jdmu_j <= Cq as theta_j <= 1; in the second one the inner integral is O(|x|^{-s_j-1}) for large x, and |x-y| >= c where 1-g(x) and f(y) do not vanish. So <f_j>_{mu_j} -> <f>_mu, i.e. <f>_mu = 0. By Theorem T (s = n; Part A) mu = 0, a contradiction.

**D3. Proof of D1: typical points.** Suppose D1 fails for some a_1. Then there are i -> oo, j_i -> oo, T_i such that for s = s_{j_i} and for every eps > 0 there is mu with sup theta <= 1, |V| <= eps on supp mu and energy >= i for some p. Since the energy is <= Ce^{2a_1T_i}T_i, T_i -> oo. Fix delta_i -> 0; let l^i = l_0 if s_{j_i} = n and l^i = min(l_0,(s_{j_i}-n)/2) if s_{j_i} > n; let a^i be a function as in C0 with T_* = T_i, delta = delta_i, l = l^i, and omega_i, W_i the corresponding weight. *Now* choose eps_i with eps_i^2W_i <= 1 and then mu_i with |V_i| <= eps_i on supp mu_i. The energies E_i(B(p,1)) of C0 are bounded by W_i, so after a translation E_i := E_i(B(0,1)) >= (1/2)sup_pE_i(B(p,1)), and E_i >= i/2 -> oo. By (C6) (used with a cut-off chi' = 1 on B(0,3), for which it holds with other constants) and a slow choice of L_i -> oo (L_i^2delta_i -> 0, C_{L_i}E_i^{-1/2} -> 0, e^{9L_i}/E_i -> 0):

(D1) E_i^{-1}int_{B(0,3)}int_{3L_i}^oo omega_i|(d/dt+a^i)N^i_{zeta,kl}|^2dt dmu_i -> 0 for all (zeta,k,l) in a fixed countable family F, dense in C_c^oo(R) x {Y_{kl}}.

Let P_i be the probability Z_i^{-1}chi(x)omega_i(t)theta_i(x,e^{-t})^2dt dmu_i(x) on B(0,2)x(0,oo); E_i <= Z_i <= CE_i. Write r = e^{-t}. The following hold with P_i-probability at least 9/10 for large i:
 (a) t >= 4L_i (the complement has weight <= Ce^{9L_i}/Z_i).
 (b) theta_i(x,r) >= Lambda_i eps_i with some Lambda_i -> oo: the complement has probability <= CLambda_i^2eps_i^2W_i/Z_i.
 (c) theta_i(x,e^hr) <= C_1e^{b_1h}theta_i(x,r) for all h >= 0, b_1 = (1+a_1)/2 < 1. For integers 0 <= h < t: int chi int_{t>h}omega_i(t)theta_i(x,e^{h-t})^2dt dmu_i <= e^{2a_1h}Z_i, so the exceptional probability is <= sum_h C_1^{-2}e^{-2(b_1-a_1)h}. For h >= t use theta_i <= 1 and P_i(theta_i(x,r) < e^{-b_1t}) <= Z_i^{-1}C int omega_ie^{-2b_1t}dt <= C/Z_i.
 (d) For every R in N: mu_i(B(x,(R+1)r))^{-1}int_{B(x,Rr)}g_i(y,r)dmu_i(y) <= C'_Rtheta_i(x,r)^2, g_i(y,r) = int_0^1(q^{3l_0}+2b^iq^{2b^i})theta_i(y,qr)^2dq/q, b^i = s_{j_i}-n. Indeed the P_i-mean of the quotient is at most Z_i^{-1}int int omega_i(t)g_i(y,r)[int_{B(y,Rr)}dmu_i(x)/mu_i(B(x,(R+1)r))]dt dmu_i(y); the bracket is <= C_R (cover B(y,Rr) by balls of radius r/2), and omega_i(t) <= q^{-2l^i}omega_i(t+log 1/q) gives the bound C_R int_0^1(q^{3l_0}+2b^iq^{2b^i})q^{-2l^i}dq/q <= C'_R/100.2^R (recall 2l^i <= b^i if b^i > 0).
 (e) For each (zeta,k,l) in F and R, Q in N the quotient theta_i(x,r)^{-2}mu_i(B(x,(R+1)r))^{-1}int_{B(x,Rr)}int_{t-Q}^{t+Q}|(d/dt'+a^i)N^i_{zeta,kl}(y,t')|^2dt'dmu_i(y) is <= eta_i -> 0 (by (D1) its P_i-mean tends to 0; diagonal argument).
Choose (x_i,t_i) with (a)-(e), r_i = e^{-t_i}; pass to a subsequence with a^i(t_i) -> a_oo in [-l_0,a_1].

**D4. Blow-up.** Let nu_i = mu_i(x_i+r_i .)/(r_i^{s}theta_i(x_i,r_i)), s = s_{j_i} -> n, b^i = s_{j_i}-n >= 0, theta_{nu_i}(u,q) = q^{-s}nu_i(B(u,q)). Then:
 (N1) nu_i has a bounded density and compact support, nu_i(B(0,1)) = 1, nu_i(B(0,R)) <= CR^{s+b_1} for R >= 1, b_1 < 1;
 (N2) sup_{supp nu_i}|K_s*nu_i| -> 0 (K_s*nu_i(u) = V_i(x_i+r_iu)/theta_i(x_i,r_i));
 (N3) int_{B(0,R)}int_0^1(q^{3l_0}+2b^iq^{2b^i})theta_{nu_i}(u,q)^2dq/q dnu_i(u) <= C_R for every R.
From (N3) and Cauchy-Schwarz (l_0 <= 1/8):
(D2) int int_{|x|<=R,|x-y|<=q}|x-y|^{1-s}dnu_idnu_i <= C int_{B(0,R)}int_0^{2q}theta_{nu_i}(x,q')dq'dnu_i <= C_Rq^{1/2}.
Pass to a vaguely convergent subsequence nu_i -> nu; nu(B(0,1)) >= 1, and nu has no atoms by (D2). By (e), int_{B(0,R)}int_{-Q}^Q|(d/dh+a_oo)N_{zeta,kl}(u,h)|^2dh dnu(u) = 0, where now N_{zeta,kl}(u,h) = int zeta(h-log 1/|v|)|v|^{-n}Y_{kl}(v^)dnu(u+v) (these functions are uniformly Lipschitz in u and h on compact sets, so vague convergence suffices). Hence for nu-a.e. u and all (zeta,k,l) in F, thus for all of them, N_{zeta,kl}(u,h) = e^{-a_oo h}N_{zeta,kl}(u,0). As the functions zeta(log 1/|v|)Y_{kl}(v^) span a dense subspace of C_c(R^d\{0}), nu is homogeneous of degree D = n+a_oo about nu-a.e. point u: int f((v-u)/lambda)dnu(v) = lambda^D int f(v-u)dnu(v), lambda > 0.

**D5. Flatness.** Let U be the set of these points u; nu(R^d\U) = 0. For u, u' in U the composition of the homothety with centre u and factor lambda and the one with centre u' and factor 1/lambda is a translation by (1-1/lambda)(u'-u) up to sign; so nu is invariant under all translations by multiples of u-u' (lambda > 0 arbitrary, and inverses). Let L_0 be the span of U-U. nu is invariant under L_0 and carried by u+L_0, so nu = cH^m|_{u+L_0}, m = dim L_0 >= 1 (no atoms), and the homogeneity gives n+a_oo = D = m, an integer. Since -1/8 <= a_oo <= a_1 < 1, a_oo = 0 and nu = cH^n|_L, L an affine n-plane, c > 0.

**D6.** By Proposition P (Part P) a sequence with (N1)-(N3) cannot converge to cH^n|_L. This contradiction proves D1, hence Theorem G. QED

## Part P. n-planes are not limits of absolutely continuous measures with V -> 0 on the support

**Proposition P.** Let s_i >= n, b^i = s_i-n -> 0, and let nu_i satisfy (N1)-(N3) of D4. Then nu_i does not converge vaguely to cH^n|_L, c > 0, L an affine n-plane.

Suppose it does. Translating by a point of L we may assume that L is a linear subspace. s = s_i, b = b^i, K = K_s, V_i = K*nu_i; notation V^{(r)}, V^{>r}, q_r, Q_r, P(x,r), T_w, T_w^#, chi, v, v_1 as in Part C, for mu = nu_i (theta <= 1 is not assumed). The weight is w(r) = r^{2b}v_1(r), i.e. a = -b is constant for r <= 1/2; w <= 1 *because s >= n*. All integrands below are continuous off the diagonals; by (D2), (N3) the parts where the shortest distance is <= q are O(q^{1/4}) uniformly in i ("uniformly integrable"), so that vague convergence passes to the limit.

**P1. Fields.** (1) V_i^{>1} -> 0 uniformly on L n B(0,7), and the V_i^{>1} are equi-Lipschitz on B(0,8). Indeed |grad V_i^{>1}| <= C int_{|x-y|>=1}|x-y|^{-s-1}dnu_i(y) <= C on B(0,8) by (N1). For Lipschitz T supported in B(0,8), int T.V_i^{(1)}dnu_i = (1/2)int int vK(x-y).(T(x)-T(y))dnu_idnu_i tends to the same expression for cH^n|_L, i.e. to c^2 int_L T.(vK_n*H^n|_L) = 0; and int T.V_idnu_i -> 0. So int T.V_i^{>1}dnu_i -> 0 for all T; an equi-Lipschitz sequence with this property is bounded and all its limits vanish on L n B(0,8).
(2) Since V_i^{(1)} = V_i-V_i^{>1}, int_{B(0,6)}|V_i^{(1)}|^2dnu_i -> 0, and for every r_0 > 0 int_{B(0,6)}int_{r_0}^1|P(x,r)|^2dr dnu_i -> 0 (P(x,r) + V^{(1)}(x) is an integral with a bounded kernel, whose value for the plane is 0).
(3) int_{B(0,3)}|P(x,r)|^2dnu_i <= C + C int_{B(0,6)}(q_r^2+Q_r^2)dnu_i for 0 < r <= 1. This is the inequality from the proof of C1 (N = B(0,6)); its last term r^4 int_N|V^{(r)}|^2 is bounded because |V^{(r)}| <= |V^{(1)}|+C int_r^4 theta(.,q)dq/q and (int_r^4 theta dq/q)^2 <= Cr^{-1} int_r^4q^{3l_0}theta^2dq/q. With (N3), (N1) and Hardy's inequality: int_{B(0,3)}int_0^1 2br^{2b}|P|^2dr/r dnu_i <= C.
(4) For V^w = (wK)*nu_i: |V^w(x)| <= int_0^1|w'(r)||P(x,r)|dr, |w'| <= 2br^{2b-1}+C1_{r>=1/2}, int_0^1 2br^{2b}dr/r <= 1; so int_{B(0,2)}|V^w|^2dnu_i <= C.

**P2. The identity.** int chi(x)int int T_wdnu_{i,x}dnu_{i,x}dnu_i(x) -> 0. As in C2 it is -I_1-I_2, I_1 = int chi V_i.V^wdnu_i + (1/2)int int(Gamma_i(y)-Gamma_i(z)).wK(y-z)dnu_idnu_i. The first term is <= sup_{supp}|V_i|.C -> 0 by (4). In the second one, |Gamma_i(y)-Gamma_i(z)| <= C|y-z|(1+int_0^8(theta(y,q)+theta(z,q))min(1,q/|y-z|)dq/q), so it is uniformly integrable by (N3) and tends to its value for the plane, where Gamma = R by (1): c^2 int_L R.(v_1K_n*H^n|_L) = 0. I_2 is uniformly integrable by the bounds of C2, and tends to its value for the plane, which is 0 because int_L G(|y-z|)dH^n(z) does not depend on y in L. Now by C3 (a' = 0 for r <= 1/2) and (2)

(P1) int chi(x)Q_w(nu_{i,x})dnu_i(x) -> 0, Q_w(nu_x) = -int int T_w^#dnu_xdnu_x - b^2int_0^{1/2}w|P|^2dr/r.

**P3. A long cut-off at the top.** Let psi_L(t) = psi((t-2)/L), psi smooth, 0 on (-oo,0], 1 on [1,oo), and m_x = psi_L(log 1/|v|)nu_{i,x}+n_x with n_x as in C5, so that P_{m_x} = psi_LP. By B3, Q_{-b}(m_x) >= 0. Claim: limsup_i int chi(x)Q_{-b}(m_x)dnu_i(x) <= C/L.
Proof. If psi_L(t_v)psi_L(t_u) is not 0 then |v|,|u|,|v-u| < 1/2 and T_{-b}^#(v,u) = T_w^#(v,u). So the integral equals the one in (P1), plus int chi int int T^s(v,u)(1-psi_L(t_v)psi_L(t_u)), plus terms containing P(x,r) with e^{-L-2} <= r <= 1/2, which tend to 0 by (2). The kernel of the middle term lives on max(|v|,|u|) >= e^{-L-2} and is <= C_Ll_1^{1-s}; so this term tends to c^3 int_L chi dH^n.Z_L, Z_L = int_L dv int_L T^#(v,u)(1-psi_L(t_v)psi_L(t_u))du (s = n, w = v_1, principal values at u = v). For v in L\{0}, int_L T^#(v,u)du = 0: the integrals of w(|v-u|)K(v-u), of G(|v-u|)-G(|u|) and of (w-h)K(u)1_{|u|>|v|} over L vanish. So Z_L = -int psi_L(t_v)int_L T^#(v,u)(psi_L(t_u)-psi_L(t_v))du dv, and psi_L(t_u)-psi_L(t_v) = psi_L'(t_v)(t_u-t_v)+O(L^{-2}|t_u-t_v|^2). For the pure kernel T_0(v,u) = |v|^{-n-1}(v.grad_v-1)[G_0(|v-u|)-G_0(|u|)], G_0(r) = r^{1-n}/(n-1), the function Phi(v) = int_L(G_0(|v-u|)-G_0(|u|))log(1/|u|)du is homogeneous of degree 1 on L (since int_L(G_0(|v-u|)-G_0(|u|))du = 0), so int_LT_0(v,u)t_udu = |v|^{-n-1}(v.grad-1)Phi = 0 = int_LT_0(v,u)du. As T^# = T_0 for |v|,|u| <= 1/4 and |T^#|+|T_0| <= C|v|^{1-n}|u|^{-n-1} for |u| >= 1/4 >= 2|v|, the first order term contributes O(1/L)int_{|v|<=1}|v|^{1-n}(1+log 1/|v|)dv = O(1/L); the second order term contributes O(L^{-2})int(1+L)-many scales = O(1/L) (for t_v >= L+2 it is O(L^{-2}|v|^{-n}e^{-c(t_v-L-2)})). QED

**P4. The total defect is small.** Write nu = nu_i. For z in R^d, r = e^{-t}:
U(z,t) = r^{-n}int e^{-|z-y|^2/2r^2}dnu(y), C(z,t) = r grad_zU(z,t). Let (zeta_m,k_m,l_m), m >= 1, be an enumeration of F, N_m(x,t) = int zeta_m(t-log 1/|v|)|v|^{-n}Y_{k_ml_m}(v^)dnu_x(v), and d^J = |C|^2+|d_tU|^2+sum_{m<=J}|d_tN_m|^2 ("defect").
Claim: limsup_i int_{B(0,1)}int_{2L+4}^oo d^J(x,t)dt dnu_i(x) <= C_J/L for all large L. Hence, by a diagonal choice, there are integers L_i -> oo, growing as slowly as we wish, such that int_{B(0,1)}int_{L_i/2}^oo d^J dt dnu_i -> 0 for *every* J. We fix such a sequence, so slowly growing that the measures nu_i seen at the scales e^{-t}, 0 <= t <= L_i, around the points of L n B(0,1) converge uniformly to cH^n|_L.
Proof. For a = -b and s = n+b the density in B3 is |v|^{-s-a} = |v|^{-n}. U(x,.), C(x,.), N_m(x,.) are convolutions of M_{0}, (M_{1l})_l, M_{k_ml_m} of nu_x with e^{n sigma}exp(-e^{2 sigma}/2), e^{(n+1)sigma}exp(-e^{2 sigma}/2) (times constants) and zeta_m, whose Fourier transforms decay faster than any power; for t >= 2L+4 one may replace nu_x by m_x with an error O(exp(-e^L)). So by the lower bounds for t_k in the proof of B4 the terms |d_tU|^2, |d_tN_m|^2 are controlled by CQ_{-b}(m_x). For k = 1 and |tau| <= 1 we only have t_1 >= c tau^2/(tau^2+b^2); hence int|C|^2dt <= CQ_{-b}(m_x) + C int_{|tau|<=b}|M_1^|^2dtau, where M_1 = -(f'+bf), f(t) = e^{-bt}P_{m_x}(e^{-t}), so the last integral is <= Cb^2 int_0^1 r^{2b}|P(x,r)|^2dr/r, and its integral over B(0,1) is O(b) by P1(3). Now use P3. QED

**P5. Flatness is controlled by the defect.** Let b_2 = (1+b_1)/2 in (1/2,1) and for x in B(0,1), t >= 0,
M(x,t) = sup_{h>=0}e^{-b_2h}U(x,t-h) (finite by (N1), if i is large);
(P2) nu(B(x,Rr)) <= CM(x,t)r^nR^{n+b_2} (R >= 1), U(z,t) <= CM(x,t)(1+|z-x|/r)^{n+b_2}.
Let W(v) = (1+|v|)^{-n-4}, e(x,t)^2 = inf_{L'}M(x,t)^{-1}r^{-n-2}int dist(y,L')^2W((y-x)/r)dnu(y) (L' affine n-planes), Y = M^2e^2 <= CM^2. As nu is absolutely continuous, e > 0 on supp nu, and we can choose measurably L(x,t) with a value <= 2e(x,t)^2. For K in N let
D_K(x,t) = nu(B(x,(K+1)r))^{-1}int_{B(x,Kr)}int_{t-K}^{t+K}d^K(y,s)ds dnu(y) + int_{t-K}^{t+K}d^K(x,s)ds,
Z(x) = Y(x,L_i)+M(x,L_i)^2 1_{U(x,L_i)<=M(x,L_i)/2}.

Lemma (it does not use P4). There are K, C such that for large i, all x in supp nu_i n B(0,3/4) and t in L_i+N: Y(x,t) <= C[sum_{h=0}^{t-L_i}e^{-h/2}D_K(x,t-h) + e^{-(t-L_i)/2}Z(x)].
Proof. Otherwise it fails for K = m, C = m^{n+3}, m = 1,2,..., at points (x_m,t_m), for indices i_m -> oo (L = L_{i_m}). Let h_m maximize e^{-3h/2}Y(x_m,t_m-h) among the integers 0 <= h <= t_m-L; t' = t_m-h_m, T' = t'-L, M' = M(x_m,t'), Y' = Y(x_m,t') = M'^2e_m^2. For integers 0 <= h <= T':
 (i) Y(x_m,t'-h) <= e^{3h/2}Y'; (ii) D_m(x_m,t'-h) <= m^{-n-3}e^{h/2}Y'; (iii) Z(x_m) <= m^{-n-3}e^{T'/2}Y'.
*U(x_m,.) is nearly constant.* Put u(h) = U(x_m,t'-h)/M' <= e^{b_2h}. By (ii) (the term with d_sU(x_m,s)) and Cauchy-Schwarz, |u(h)-u(0)| <= Cm^{-1}e^{h^+/4} for -m <= h <= T'+m. Let the supremum M' be attained at h*, u(h*) = e^{b_2h*}. If h* <= T'+1, then u(0) >= e^{b_2h*}-Cm^{-1}e^{h*/4} >= 1/2. If h* > T'+1, then M(x_m,L) >= e^{b_2T'}M'; U(x_m,L) <= M(x_m,L)/2 is impossible for large m, since then Z(x_m) >= e^{2b_2T'}M'^2 contradicts (iii); so u(T') >= e^{b_2T'}/2 and u(0) >= 1/4. Thus 1/4 <= u(0) <= 1 always.
*T' -> oo.* If T' is bounded along a subsequence, then M(x_m,L) >= M'/8 and (iii) give e(x_m,L)^2 <= Cm^{-1}e_m^2, whereas e_m^2 <= Ce(x_m,L)^2 since the scales are comparable: impossible for large m.
*Limit.* sigma_m = nu(x_m+e^{-t'}.)/(e^{-nt'}M') satisfies sigma_m(B(0,R)) <= CR^{n+b_2} for R >= 1; let sigma_m -> sigma (subsequence). By (ii) with h = 0, (P2) and K = m -> oo, int_{B(0,R)}int_{-R}^R d(y,s)ds dsigma_m(y) = O(m^{-1}e_m^2) for every R and every fixed number of the functions N_m. So for sigma-a.e. y all the functions U_sigma(y,.), N_{m,sigma}(y,.) are constant; also U_sigma(0,.) = lim u(0) >= 1/4. As in D4, D5: sigma is homogeneous of degree n about sigma-a.e. point and has no atoms (U_sigma(y,.) is bounded); so sigma = c'H^n|_{L'}, and 0 is in L' because U_sigma(0,s) does not tend to 0 for s -> oo. In particular e_m -> 0 (the tails of the integral are small by W and b_2 < 1).
*Linearization.* Let L_m^h be optimal planes at (x_m,t'-h). By (i) and M(x_m,t'-h) >= M'/8, e(x_m,t'-h)^2 <= Ce^{3h/2}e_m^2 for fixed h and large m. Comparing consecutive planes on B(0,e^h), where sigma_m is close to c'H^n|_{L'}, we see that L_m^h and L_m := L_m^0 differ on B(0,e^h) by at most Ce^{7h/4}e_m. Apply rigid motions tending to the identity which map L_m to L', and let H_m(y) = e_m^{-1}P_{L'^perp}(y) be the normalized heights. Then
(P3) int_{|y|<=e^h}|H_m|^2dsigma_m <= Ce^{(n+7/2)h} (h fixed, m large).
The component of C(y,s) normal to L' is (e_m/r)[G_sH_m(y)-H_m(y)U_m(y,s)], G_sH_m(z) = r^{-n}int H_m(y')e^{-|z-y'|^2/2r^2}dsigma_m(y'), r = e^{-s}. Since int int|C|^2 = O(m^{-1}e_m^2), H_mU_m(.,s)-G_sH_m -> 0 in L^2_loc(dsigma_m ds). By (P3) the functions G_sH_m are locally bounded and equi-Lipschitz, and U_m -> U_sigma = const = u_0 on L' locally uniformly; hence H_m - g -> 0 in L^2_loc(sigma_m) for a continuous function g on L', and passing to the limit in the definition of G_sH_m, u_0g(p) = r^{-n}c' int_{L'}g(p')e^{-|p-p'|^2/2r^2}dp' for all r > 0, i.e. g is equal to all its Gaussian averages. So the Fourier transform of g is supported at 0, g is a polynomial, and by (P3) its degree is <= 7/4, hence g is affine. The planes L_m' = {(p,e_mg(p))} satisfy int dist(y,L_m')^2W dsigma_m <= e_m^2 int|H_m-g|^2W dsigma_m = o(e_m^2) (tails: for fixed h_0 and large m, int_{|y|>e^{h_0}}|H_m|^2W dsigma_m <= Ce^{-h_0/2}, because W(y) <= Ce^{-(n+4)h_0}W(e^{-h_0}y) there, so that the distance to L_m^{h_0} contributes <= Ce^{-(n+4)h_0+(n+2)h_0+3h_0/2}, and the distance of the planes L_m^{h_0} and L_m is <= Ce^{3h_0/4}|y|e_m), which contradicts the definition of e_m^2 = e(x_m,t')^2. QED

**P6. An exact drift formula; end of the proof.** Fix K, C from P5 and use P4 with J = K. By the choice of L_i, U(y,L_i) <= M(y,L_i) <= C for y in B(0,1); if moreover dist(y,L) <= e^{-2L_i}, then U(y,L_i) and M(y,L_i) tend to cc_n, c_n = (2pi)^{n/2}, and e(y,L_i) -> 0, uniformly. As nu_i{y in B(0,1): dist(y,L) > e^{-2L_i}} -> 0 (L_i grows slowly), int_{B(0,3/4)}Z dnu_i -> 0. Summing P5 over t in L_i+N, using int 1_{|x-y|<=Kr}nu(B(x,(K+1)r))^{-1}dnu(x) <= C_K and Y(x,t) <= CY(x,L_i+[t-L_i]), we get

(P4) int_{L_i}^oo int_{B(0,3/4)}Y(x,t)dnu_i(x)dt -> 0.

Moreover |U(y,t)-U(y,L_i)|^2 <= (t-L_i)int|d_sU(y,s)|^2ds gives int_{B(0,3/4)}M(y,t)^2dnu_i(y) <= C(1+t-L_i).
Let chi_2 be smooth, 0 <= chi_2 <= 1, chi_2 = 1 on B(0,1/4), supp chi_2 in B(0,1/2), and J(t) = int chi_2(z)r^{n-d}U(z,t)^3dz, r = e^{-t}. Let pi_z be the probability measure (r^nU(z,t))^{-1}e^{-|z-y|^2/2r^2}dnu(y), E_z its expectation, y* = E_z[y], N(z) = z-y*, C_z = r^{-2}Cov(pi_z). Then grad U = -UN/r^2, D N = I-C_z, and d_tU = U(n-r^{-2}E_z|z-y|^2) = -(d-n)U-r^2 Laplace U.
*Step 1.* J'(t) = 2 int chi_2r^{n-d}U^3(n-tr C_z)dz + edge. Indeed (omitting the factor r^{n-d}) (d-n)U^3+3U^2d_tU = -2(d-n)U^3-3r^2U^2 Laplace U; int chi_2(-3r^2U^2 Laplace U) = int chi_2 6r^2U|grad U|^2 + edge; and since div N = d-tr C_z and grad U = -UN/r^2, 2 int chi_2U^3(d-tr C_z) = 2 int chi_2U^3 div N = -6 int chi_2U^2 grad U.N + edge = 6r^2 int chi_2U|grad U|^2+edge. "Edge" are terms containing grad chi_2 or D^2chi_2; here and below they are bounded by Cr int_{B(0,3/4)}M^2dnu + e^{-c/r^2} (use U^3r^{n-d}dz = int r^{-d}e^{-|z-y|^2/2r^2}U(z)^2dz dnu(y), (P2), and |N| <= E_z|z-y|).
*Step 2.* For y in supp nu let P_y be the orthogonal projection onto the direction of L(y,t) (an n-dimensional subspace), and P(z) = E_z[P_y] (y of law pi_z). P is a smooth matrix function of z although y -> P_y is only measurable; 0 <= P <= I, tr P = n. For every function f, grad E_z[f] = r^{-2}Cov_z(f,y), and the second derivatives of E_z[f] are r^{-4} times the third central moments. Hence
(P5) r^2 sum_{a,b}d_ad_bP_{ab}(z) = r^{-2}E_z[(y-y*).(P_y-P)(y-y*)] <= tr((I-P)C_z),
because r^{-2}E_z[(y-y*).(I-P_y)(y-y*)] >= 0. Now n-tr C_z = tr(P(I-C_z)) - tr((I-P)C_z), tr(P(I-C_z)) = tr(P DN) = div(PN) - sum d_aP_{ab}N_b, and
2 int chi_2U^3div(PN) = 6r^{-2}int chi_2U^3N.PN + edge >= edge,
-2 int chi_2U^3 sum d_aP_{ab}N_b = (2r^2/3)int chi_2 sum d_aP_{ab}d_b(U^3) = -(2/3)int chi_2U^3r^2 sum d_ad_bP_{ab}+edge >= -(2/3)int chi_2U^3tr((I-P)C_z)+edge.
Therefore J'(t) >= -(8/3)int chi_2r^{n-d}U^3tr((I-P)C_z)dz - Cr int_{B(0,3/4)}M^2dnu - e^{-c/r^2}.
*Step 3.* tr((I-P)C_z) = E_{y'}[r^{-2}E_y(y-y*).(I-P_{y'})(y-y*)] <= E_{y'}E_y[r^{-2}dist(y,L(y',t))^2], y, y' independent of law pi_z. So
int chi_2r^{n-d}U^3tr((I-P)C_z)dz <= int int int chi_2(z)U(z)r^{-2n-2+n-d}e^{-|z-y'|^2/2r^2}e^{-|z-y|^2/2r^2}dist(y,L(y',t))^2dnu(y)dnu(y')dz.
With U(z) <= CM(y',t)(1+|z-y'|/r)^{n+b_2} and e^{-|z-y|^2/2r^2} <= C(1+|z-y'|/r)^{n+4}W((y-y')/r) the integral over z and y is <= CM(y',t)^2e(y',t)^2 = CY(y',t) for y' in B(0,3/4); the points y' outside B(0,3/4) contribute <= e^{-c/r^2}. Hence J'(t) >= -C int_{B(0,3/4)}Y(y,t)dnu(y) - Cr(1+t-L_i) - e^{-c/r^2} for t >= L_i.
*Step 4.* By (P4), liminf_i[inf_{t>=L_i}J(t)-J(L_i)] >= 0. But J(L_i) -> int over L x L^perp of chi_2(p)(c c_n)^3e^{-3|h|^2/2}dp dh > 0, while for fixed i, U(z,t) <= C_i r^{d-n} (bounded density), so J(t) <= C_ir^{2(d-n)} -> 0 as t -> oo. This contradiction proves Proposition P. QED

## Part E. Theorem M, (M1), (M2)

Let n be an integer, 2 <= n <= d-2, with (H) for s = n or one of the cases of (M2), let eta be as in Theorem G and s in [n,n+eta) (s = n for Theorem M and (M2)). Let mu = rho m_d, rho >= 0 continuous with compact support, mu not 0, V = K_s*mu, eps = sup_{supp mu}|V|. By Theorem G, theta(x,r) <= C_0eps for all x, r.

**Claim.** |V(x)| <= Ceps for all x, C = C(s,d).
Proof. Let x be outside supp mu, R = dist(x,supp mu) > 0. As supp mu is the closure of {rho > 0}, there is p with rho(p) > 0, |x-p| <= 5R/4. Put R_i = 2^{-i}R. Since rho(p) > 0, mu(B(p,2R_i)) <= 2^{d+1}mu(B(p,R_i)) for large i; let i_0 >= 2 be the smallest index >= 2 with this property, q = R_{i_0} <= R/4. For 2 <= i < i_0, mu(B(p,R_i)) < 2^{-(d+1)}mu(B(p,R_{i-1})), so theta(p,R_i) <= C2^{-i}theta(p,R_1) <= C2^{-i}eps.
Let phi be a Lipschitz function, phi = 1 on B(p,q), phi = 0 outside B(p,2q), 0 <= phi <= 1, |grad phi| <= 1/q, and A = int phi dmu >= 2^{-d-1}mu(B(p,2q)) > 0. Then |A^{-1}int phi V dmu| <= eps, and
V(x) = A^{-1}int phi V dmu + A^{-1}int phi(y)(V(x)-V(y))dmu(y).
In V(x)-V(y), y in B(p,2q), we split the integration over z.
(1) |z-p| > 4R: |K_s(x-z)-K_s(y-z)| <= CR|z-p|^{-s-1} (|x-y| <= 2R), with integral <= CC_0eps.
(2) |z-p| <= 4R, the term K_s(x-z): it is at most R^{-s}mu(B(p,4R)) <= 4^sC_0eps.
(3) 4q < |z-p| <= 4R, the term K_s(y-z): at most C int_{2q}^{8R}theta(p,r)dr/r <= C sum_i 2^{-i}eps + Ceps.
(4) |z-p| <= 4q, the term K_s(y-z), averaged: A^{-1}|int int_{B(p,4q)^2}phi(y)K_s(y-z)dmu dmu| = (2A)^{-1}|int int(phi(y)-phi(z))K_s(y-z)| <= (Aq)^{-1}int_{B(p,2q)}int_{|y-z|<=6q}|y-z|^{1-s}dmu(z)dmu(y) <= (Aq)^{-1}mu(B(p,2q))Cq C_0eps <= Ceps. QED

For s = n this is Theorem M under (H), and (M2) in the additional cases; for s in [n,n+eta) it is (M1).

## Remarks
1. In Part A the hypothesis (H) is not needed: Theorem T holds for all real 1 < s <= d-2.
2. (H) and (M2) enter only through Lemma B1: they are exactly the integer cases of the condition psi(s/2)+psi(t/2) < psi((d+1)/2)+psi(3/2) (psi = digamma, t = d-s) which is the limiting form (a -> 0, k = 0, T -> 0) of Theta_0 < pi; it fails for (s,t) = (6,6), (4,12), (12,4).
3. The one-sided condition s >= n in (M1) is used only in Part P (w <= 1): thin slabs around an n-plane show that Theorem G and Proposition P fail for s < n, n-s small, if one lets the slab become thin (V -> 0 like (thickness)^{n-s} inside).

## Work log (short)
- First idea (positivity of combinations of int|V(y)|^2|x-y|^{-d-kappa}dy with the zero forms): fails, the modes k = 1 and k = 2 are incompatible.
- Second idea (kappa -> 2 directly): gives only the condition s <= 3 or t <= 5 or bounded d for T, and is not needed (Part A).
- Excluding n-planes by a one-scale monotonicity argument in the normal direction is not sufficient (slow loss of density over many scales); replaced by Part P.
- No "level 2 request" was necessary.
