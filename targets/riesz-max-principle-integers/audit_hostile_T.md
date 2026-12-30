Curated by Paata Ivanisvili

# Hostile audit of Theorem T for every real 1 < s <= d-2 (N047/N052 circle), Part A of the second blind reconstruction

Text audited: EX/n047_integers_blind_reconstruction_2.md, md5 7021941ed8b23b3ce79429e9d043f69a, Part A (A1-A9). Statement: EX/blind_inputs/n047_integers_blind_statements.md, md5 c10d5aee0f0ee796b938e261a551be85 (Theorem T).
Started 30 December 2026, 04:42 Pacific time; skeleton 04:43 PST. I did not open EX/n047_integers_audit_hostile.md (audit of the older proof under (H)).

## 0. Verdict (final, 04:55 PST): Theorem T is TRUE as stated for every real 1 < s <= d-2, without (H). Proof in Part A: **VALID WITH FIXES** (three short fixes, complete text in Section 3; no gap)

| Step | Verdict | Remark |
|---|---|---|
| A1 definition of V, constant c_0, absolute convergence, (A1) | VALID | |
| A2 far tensor, eigenvalue count, trace inequality, (A2) | VALID | |
| A3 energy of order s+1 is infinite a.e. (rectifiability, o(r^m)) | VALID | |
| A4 good scales, maximal function, (A3)-(A5) | VALID | cosmetic: log(5N) |
| A5 entropy, (A6), (A7) | VALID | |
| A6 s not an integer | VALID | complete proof for non-integer s |
| A7 blow-ups, Lemma A | VALID WITH FIXES | the step dim L = m is too short; text in Section 3, item 1 |
| A8 slow variation | VALID | |
| A9 last contradiction, s integer | VALID WITH FIXES | integer times against S; range of the sums in (A9); Section 3, items 2 and 3 |
| Question 1: Theorem T for every real 1 < s <= d-2 | **YES, true as stated** | (H) superfluous |
| Question 2: where Parts B-E need (H) | **only Lemma B1** | upper bound Theta_k < pi at a = 0, i.e. positivity (and coercivity) of the form |

## 1. Log of the steps

### Step 1 (04:47 PST). A1 and A2

**A1: OK.** 
* theta^2 r^{-kappa} = psi^2 r^{2-kappa}; psi(x,r) <= 2^{s+1} psi(x,r') for r <= r' <= 2r gives psi(x,r)^2 r^{2-kappa} <= C int_r^{2r} psi^2 r'^{2-kappa} dr'/r' for r <= 1/2, so (A1) holds with eps = (2-kappa)/2 for mu-a.e. x, for a sequence kappa -> 2, hence for every eps. For 1/2 <= r <= 1 psi <= 2 by theta <= 1.
* Absolute convergence: int_{|x-y|<1}|x-y|^{-s}dmu(y) = theta(x,1) + s int_0^1 theta dr/r (the boundary term at 0 is q psi(x,q) -> 0), and (int_0^1 theta dr/r)^2 <= int_0^1 theta^2 r^{-1} dr/r, which is mu-integrable on balls (kappa = 1). So |K_s(x-y)| is integrable for mu x mu on bounded sets, the two halves of the first integral of <f>_mu may be separated, and by antisymmetry <f>_mu = int int K_s(x-y)f(y)dmu(y)dmu(x) (iterated; the inner integral is O(|x|^{-s-1}) at infinity since int f dmu = 0).
* V_0: insert -1_{|x|>1}K_s(x) under the mean-zero f; Fubini is allowed because |K_s(x-y)-K_s(x)| <= C|y||x|^{-s-1} for |x| >= 2|y|, and int_{|x|>1}|x|^{-s-1}dmu < infinity by growth. So <f>_mu = -int f V_0 dmu, V_0 in L^2_loc(mu), and V_0 = c_0 mu-a.e. (testing with Lipschitz f of mean 0). V = V_0 - c_0 is defined pointwise at every point where (A1) holds for one eps < 1, and V(z) - V(x) = int[K_s(z-y)-K_s(x-y)]dmu(y) is absolutely convergent: the constants cancel. OK.

**A2: OK.** 
* DK_s(v) = |v|^{-s-1}(I-(s+1)v^ x v^). (i) An eigenvalue lambda of A_R = E_R I-(s+1)M_R with |lambda| <= eta_0E_R belongs to an eigenvalue >= (1-eta_0)E_R/(s+1) of M_R; tr M_R = E_R > 0, M_R >= 0; the number of them is <= (s+1)/(1-eta_0) < m+1, since (s+1)/(m+1) = 1-2eta_0 < 1-eta_0. Holds for R = 0 too if E_0 < infinity. 
* (ii) needs only m >= s+1: m-(s+1)|P_Lv^|^2 >= m-(s+1) = 0. OK.
* (iii) for |y-x| > R >= 2|z-x| the segment from x-y to z-y stays at distance >= |x-y|/2 from 0. OK.

### Step 2 (04:47 PST). A3

**A3: OK.** Checked:
* Egorov: E^{(j)}(x) = int_{|y-x|<1/j}|x-y|^{-s-1}dmu(y) decreases to 0 where E(x) < infinity (points have measure 0), so omega(delta) -> 0 on a compact Y with mu(Y) > 0, and E is finite on Y (it may be taken bounded).
* Near integral in (A2) with R = N rho: |x-y|^{-s} <= R|x-y|^{-s-1} for |x-y| <= R, and |z-y| <= R+rho <= 3R/2; total <= R omega(R+)+(3R/2)omega(3R) <= 4R omega(3R). Divided by rho: 4N omega(3N rho) -> 0 for fixed N. Remainder <= C rho^2 R^{-1}E(x) = C rho E(x)/N. |A_R-A_0| <= C omega(2R). So limsup |A_0(x)(z-x)|/|z-x| <= CE(x)/N for all N, i.e. = 0. E(x) > 0, so (i) with R = 0 gives dim ker A_0(x) <= m, and |A_0(x)w| >= c_x dist(w, ker A_0(x)) as A_0(x) is symmetric.
* Rectifiability: on a piece of Y_{i,k} of diameter < 1/k, |P_{L^i}(z-x)| >= (sqrt(0.99)-0.1)|z-x|. So H^m of each piece is finite; countably many pieces. Measurability of the pieces is not needed (outer measure).
* mu(B(x,r)) <= r^{s+1}omega(2r) = o(r^m) because m <= s+1 and r <= 1; this is the only place where m <= s+1 is used, and it is true for integer s (m = s+1) as well.
* The covering argument: for fixed lambda the sets {x in Y': mu(B(x,r)) <= lambda r^m for all r < 1/j} increase to Y' as j -> infinity; each has outer measure <= C lambda (H^m(Y')+1). OK.

Tests: mu = smooth density on an (s+1)-plane (s integer): the integral diverges logarithmically, consistent. mu = density on R^d, s+1 < d: the integral converges, and the lemma says that V cannot be 0 on it; directly, div V = (d-s-1)int|x-y|^{-s-1}dmu > 0. Consistent.

### Step 3 (04:48 PST). A4: good scales and maximal function

* F -> infinity: int_{|v|<1}|v|^{-s-1}dmu = lim_{q->0}[psi(x,1)-psi(x,q)] + (s+1)int_0^1 psi dq/q, and if int_0^1 psi dq/q were finite then psi(x,q) <= C int_q^{2q}psi dq'/q' -> 0; so by A3 int_0^1 psi dq/q = infinity a.e. By (A1) F <= C(x,eps)e^{eps t}, u(t) = log F = o(t). OK.
* (A3): windows with h <= T lie in [0,2T], weak (1,1) with mass u(2T); for h > T the window lies in [0,2h], average <= u(2h)/h -> 0 uniformly in h > T. OK.
* (a): int_{|v|<=rho}|v|^{-s}dmu = rho psi(x,rho)+s int_0^rho psi dq <= C int_0^{2rho}psi dq. With q = re^{-h}: psi = Fu', F(x,t+h) <= e^{eta h}F(x,t) for h >= 0, F(x,t+h) <= F(x,t) for h < 0; int_j^{j+1}u'(t+h)dh <= (j+1)eta. Sum over j with weight e^{-(1-eta)j}, eta <= 1/4. Gives C_N eta r F. Pointwise bound of psi from the window [t'-1,t'] OK.
* (b): int_{|v|>q}|v|^{-s-2}dmu <= (s+2)int_q^infinity psi rho^{-2}drho; for rho <= 1 psi(x,rho) <= C F(x,t), for rho > 1 psi <= 1/rho. OK.
* (c): E_{Nr} = (s+1)int_{Nr}^infinity psi dq/q - psi(x,Nr) >= (s+1)(N^{-eta}F-1)-C_N eta F >= F for F >= F_0(s), eta <= eta_1(N): needs only s > 0 (the note "s+1 > 2" is not needed). Upper bound (s+1)(F+1). OK.
* (d): B(z,q) is contained in B(x,(1+k)q) for q >= r. OK.
* (A4): the near integral for the centre z is (a) for z with N+k <= 5N/4 in place of N (so t >= log(5N)+1 instead of log(4N)+1: irrelevant), then (d). Quadratic term C(kr)^2F/(Nr). OK.
* (A5): 1-phi(lambda/E) <= (2/eta_0)^2(lambda/E)^2. For |Q_x-Q_z|: on {|y-x| > Nr, |y-z| > Nr} mean value theorem and (b): Ckr F/(Nr); on the symmetric difference |.|^{-s-1} <= (Nr)^{-s-1} and mu(B(x,(N+k)r)) = ((N+k)r)^{s+1}psi <= C_N eta F r^{s+1}: OK. A Lipschitz function of a symmetric matrix is Lipschitz in the Hilbert-Schmidt norm with the same constant. tr H_x <= m because only eigenvalues with |lambda| < eta_0E contribute. OK.

**A4: OK.** The idea is sound: psi/F is the logarithmic derivative of F, so it is small at most scales; there the far tensor (size F) dominates the local field (size eta F), and V(x) = V(z) = 0 puts z-x almost into the kernel.

### Step 4 (04:48 PST). A5 (entropy) and A6 (s not an integer)

* Setting: X ~ mu_0 = mu|_Y/mu(Y) (compact support, so h(0) is finite), r = e^{-t}, sigma = r^2. grad log p_t(X_r) = -m_t/r (Gaussian posterior mean). de Bruijn: dh/dsigma = (1/2)E|grad log p|^2; dsigma/dt = -2 sigma; so h'(t) = -E|m_t|^2 = D(t)-d. Signs OK.
* (A6): p_t <= C'_k r^{s+1-1/k-d} by a dyadic sum (balls that meet Y; for radii > 1/2 the Gaussian factor), hence h(T) = -E log p_T >= -log sup p_T >= (s+1-1/k-d)T-C, and int_0^T D = dT+h(T)-h(0) >= (s+1-1/k)T-C. OK: "the dimension is on average >= s+1". C_k: countably many conditions, Egorov type choice of Y. OK.
* (A7): conditionally on X_r let Sigma = Cov(Z|X_r). E[Z.Q_{X'}Z|X_r] = tr(Q_*(Sigma+m_t x m_t)), E[(Z-Z').Q_{X''}(Z-Z')|X_r] = 2tr(Q_*Sigma); the difference (with the factor 1/2) is m_t.Q_*m_t. OK. X'-X = r(Z-Z') = (X'-X'')-(X-X''). On G all three points are t-good and pairwise at distance <= kr, so (A5) applies with x = X'': (Z-Z').Q_{X''}(Z-Z') <= 4C(C_{k,N}eta+k^2/N)^2, and |Q_X-Q_{X'}| <= C_{k,N}eta+Ck/N. E tr Q_X >= d-m also when X is not t-good (then Q = I). Off G: |Q| <= 1 and Cauchy-Schwarz with fourth moments; Z, Z', Z'' have the same law, X, X', X'' have the law mu_0. OK. Order: zeta -> k -> N -> eta -> t large. D = d-E|m_t|^2 <= d-E[m_t.Q_*m_t] as Q_* <= I. OK.
* Mean of b: (1/T)int_0^T b dt = int (1/T)|{t <= T: M > eta or F < F_0}|dmu_0 -> 0 by (A3), F -> infinity and dominated convergence; the mean of b^{1/2} tends to 0 by Cauchy-Schwarz.

**A5: OK. A6: OK.** For non-integer s: s+1 <= liminf mean of D <= m+zeta for every zeta > 0, but m = [s+1] < s+1. So mu = 0. This part is complete and does not use s <= d-2 (for s > d-1 the inequality D <= d is enough). **Theorem T holds for all non-integer s in (1,d-2], without (H).**

### Step 5 (04:49 PST). A7 and Lemma A (blow-ups are uniform on m-planes, m = s+1)

* The set S: mean of (D-m)^+ <= zeta+o(1) for every zeta by (A7), mean of (D-m) >= -o(1) by (A6); so the mean of |D-m| tends to 0. For parameters (N_i,eta_i) with errors -> 0 choose T_i so large that for T >= T_i the averages of b_i and |D-m| over [0,T] are <= 4^{-i}; on [T_i,T_{i+1}) use (N_i,eta_i) and drop the times where b_i or |D-m| exceeds 2^{-i}. S has density one. E[m_t.H_*m_t] = E|m_t|^2-E[m_t.Q_*m_t] <= (d-m+o(1))-(d-m-o(1)). OK.
* Lemma A. Posterior of X given X_r = x_j+r_jz has density const e^{z.u-|u|^2/2}dnu_j(u); its mean is grad L_j(z), so m_t = z-grad L_j(z). OK. L_j convex, L_j(0) = 0, int_{|z|<=R}|grad L_j|^2 <= C_R/delta (from |m_t|^2 <= E[|Z|^2|X_r]); this bounds the oscillation in L^1, hence L_j locally uniformly by convexity. e^{L_j} extends holomorphically with |e^{L_j(z+iw)}| <= e^{L_j(z)}: convergence with all derivatives, no loss of mass; nu != 0.
* nu_j(bad points in B(0,R)) -> 0: P(X' bad|X_r = x_j+r_jz) = int_bad e^{-|z-u|^2/2}dnu_j/int e^{-|z-u|^2/2}dnu_j, denominator bounded. For good u, |u| <= k: u.(I-H_{x_j})u -> 0 by (A5). So nu lives on L = ker(I-H), dim L <= tr H <= m. H_* -> H in measure: good points in B(x_j,kr_j) by (A5), the rest has small posterior probability (tightness). So H(z-grad L_infinity(z)) = 0, and L is orthogonal to ker H; the Gaussian convolution of nu is L-invariant, nu is L-invariant (injectivity from the finite Laplace transform), nu = cH^{dim L}|_L. OK.
* dim L = m for most x_j. The text is short here; complete argument: add to the requirements on x_j that E[|Z|^4+|m_t|^4 | X = x_j] <= C/delta. Then G_j(x) = E[|Z-m_t|^2|X = x] satisfies: along the subsequence G_j(x_j) -> E|P_LZ|^2 = dim L. So limsup sup_{Y_j}G_j <= m. The mean of G_j is D(t_j) -> m, and the part over Y minus Y_j is <= omega(delta) -> 0 (the variables |m_t|^2 <= E[|Z|^2|X_r] are uniformly integrable). So mu_0{x in Y_j: G_j <= m-1/2} <= 2 omega(delta)+o(1); remove this set. OK.
* From mu_0 to mu: density theorem for all integers R with Egorov. The limit has no mass on spheres. OK.

**A7 and Lemma A: OK (two lines to be added).**

### Step 6 (04:49 PST). A8 (slow variation)

* a_i -> 0 in measure for i in a set I of integers of density one: take I = {i: S meets [i,i+1]}; if it fails, there are t_j in S, |t_j-i_j| <= 1, and x_j in Y_j with a_{i_j}(x_j) >= eps_0; by Lemma A mu_j(B(0,q)) -> q^m locally uniformly in q > 0 (monotone functions, continuous limit), so psi(x_j,qr_j)/psi(x_j,r_j) -> q^{-(s+1)+m} = 1, a contradiction. OK.
* For t' in [i,i+1]: l(x,i+1)-(s+1) <= l(x,t') <= l(x,i)+(s+1), so a_i <= |Delta_i|+2(s+1). a_i is NOT bounded (sudden loss of mass); the text sees this. (a_i-K)^+ <= Delta_i^- for K >= 3(s+1); min(a_i,K) has mean -> 0; so it is enough that sum_{i<T}int Delta_i^- = o(T). Since 0 <= Delta_i^+ <= s+1 and Delta_i^+ <= a_i, sum int Delta_i^+ = o(T); telescoping: need int l(x,T)dmu_0 >= -o(T) (l(.,0) is bounded on Y). OK.
* Lower bound: h(T) <= h(0)+int_0^T(D-d) <= (m-d+o(1))T. For |z| <= q_T: |x+rz-y| >= q_Tr if y is not in B(x,2q_Tr); (2pi)^{-d/2} <= 1. OK. p_T <= r^{-d} for the event |Z| > q_T. e^{-q_T^2/2} <= e^{-2dT} for large T. X and Z independent, so the integral over |z| <= q_T factorizes. Result: int log(mu_0(B(x,2q_Tr))+e^{-2dT})dmu_0 >= -(m+o(1))T.
* Dropping e^{-2dT}: {x in Y: mu_0(B(x,rho)) < e^{-i}} is covered by C rho^{-d} balls of radius rho/2 with centres in this set, so it has measure <= C rho^{-d}e^{-i} <= Ce^{dT-i}, rho = 2q_Tr; sum over i >= 2dT of (i-2dT+1)Ce^{dT-i} -> 0. OK.
* l(x,T') = (s+1)T'+log mu(B(x,e^{-T'})), m = s+1, e^{-T'} = 2q_Te^{-T}: int l(x,T')dmu_0 >= -m log(2q_T)-o(T) = -o(T'). T -> T' is onto all large times. OK.

**A8: OK.** This is the step where an unproved regularity could have been hidden; it is proved by the entropy bound in the other direction.

### Step 7 (04:49 PST). A9 (last contradiction for integer s, m = s+1)

* Choice of t_j: with eps_T = (1/T)sum_{i<=3T}int a_i dmu_0 -> 0 the weak (1,1) bound for each x, integrated in mu_0, gives sum_{t<=3T}mu_0{x: sup_h h^{-1}sum_{|i-t|<=h}a_i(x) > lambda} <= C T eps_T/lambda; take lambda = eps_T^{1/2} = eta_j. So most integers t in [T/2,T] have an exceptional set of measure o(1), and one of them lies in I. **Cosmetic:** S is a set of real times and may avoid all integers; Lemma A holds for all times at bounded distance from S (rescaling of the limit), so it may be used at the integer t_j in I. Add this sentence.
* (A9), q >= r_j: sums with h = |t-t_j|+1. psi(x,r_j) >= cr_j^{eta_j}, since l(.,0) is bounded on Y (inf over Y of mu(B(x,1)) > 0 by compactness of Y in supp mu). OK. For q < r_j the sums are controlled for t <= t_j+2T_j-1 only, not up to 3T_j if t_j < T_j. **Cosmetic:** use psi(x,q) <= C_8e^{t/8} for t >= t_j+2T_j-1 >= 3t_j-1: t/8+eta_jt_j <= (t-t_j)/4 there. OK.
* Density of Y'_j around most points: Fubini with int 1_{|x-y|<=q}dmu_0(x)/mu_0(B(x,q)) <= C(d) (cover B(y,q) by balls of radius q/2: for x in such a ball b, b is contained in B(x,q)). OK.
* (A10): near part sigma_jr_j[g_j(u)-g_j(0)], far part sigma_jr_jf_j(u). OK. All points of Y'_j are good, so (A10) holds at every point of Y'_j.
* 1: mu_j(B(u,q)) = q^{s+1}psi(z,qr_j)/sigma_j <= Cq^{s+3/4}; psi(z,r_j) <= 3^{s+1}psi(x_j,3r_j) <= C sigma_j. So the singular parts are uniformly integrable, the limit of the double integral is as stated. OK.
* 2: |D^2f_j| <= C(r_j/sigma_j)(1+int_{Nr_j}^1 psi(x_j,q)q^{-2}dq) <= C(1+r_j/sigma_j), r_j/sigma_j <= Cr_j^{1-eta_j} -> 0. OK: here the slow variation (A8) is indispensable.
* 3: Df_j(0) is bounded on L_j (values of f_j at m points near a basis), symmetric, so P_{L_j}Df_j(0) is bounded. tr_{L_j}Df_j(u) = sigma_j^{-1}int_{far}|v|^{-s-1}(m-(s+1)|P_{L_j}v^|^2)dmu >= 0 for |u| < 2. OK.
* 4: f_j.P_{L_j}u = F_j.u, so only the bounded part of f_j enters. int_L phi_0F.u = int_L Psi_0 div_LF >= 0. K_s on L is the Newtonian field of dimension m: int_{L n B(0,N)}K_s(u-y)dy = (|S^{m-1}|/m)u. Second term c_m^2(|S^{m-1}|/m)int phi_0|u|^2 > 0. Third term -> 0. Sum = 0: contradiction. OK.

**A9: OK (two cosmetic points).** Hence Theorem T for integer s, 2 <= s <= d-2, without (H).

### Step 8 (04:54 PST). Attempts to refute Theorem T

* *Smooth densities on (s+1)-dimensional surfaces* (s integer, the critical dimension): in the tangent plane L the local part of DV contributes the trace rho|S^{m-1}| > 0 and the far part a trace >= 0 by A2(ii); the logarithmically divergent part of DV acts in the normal directions only. So V cannot be constant on the surface, whatever its curvature or the shape of the measure elsewhere. This is exactly the last step A9.
* *Dimension > s+1* (for example density on R^d or on surfaces of dimension m' > s+1): the energy int|x-y|^{-s-1}dmu is finite, excluded by A3 (V is differentiable along the support and tr_{L'}DV > 0).
* *Fractal measures, non-integer s:* at most scales the far tensor beats the local field, so the support is almost contained in planes of dimension [s+1] < s+1, against the entropy bound (A6). No regularity, no uniformity in x is needed.
* *Sparse scales with sudden concentration of mass* (a_i unbounded): each loss of entropy must be compensated by scales with D > m, which (A7) forbids; this is A8.
* *What happens without the hypothesis for all kappa < 2:* n-planes (s = n) have psi ~ 1/r, u' = psi/F ~ 1 at every scale, no good scales; the proof stops at (A3), as it must, since n-planes are reflectionless.
* *Is the positivity hidden somewhere?* Part A uses only V = 0 at mu-a.e. point, growth, (A1), and the algebra of DK_s. No quadratic form of Riesz type, no condition on s and d-s. The range s <= d-2 is not used either; for d-2 < s < d the same proof works (for s > d-1, D <= d contradicts (A6) at once).

### Step 9 (04:54 PST). Where Parts B to E use (H)

I read Parts B, C, D, P, E for this question only (this is not an audit of these parts). Search for (H), (M2), B1, B2, Theta_k and for every condition on n, d:
* **Lemma B1** is the only place where (H) (or (M2)) is used. Its lower half, Theta_k(T;a,n) > 0 for 0 <= a < 1, needs no (H) (monotonicity in a and strict concavity at a = 1). (H) is needed for the upper half at a = 0: Theta_k(T;0,n) < pi for all k >= 0, T > 0, and in the first order form lim_{T->0}(pi-Theta_0)/T > 0. For 0 < a < 1 it follows by monotonicity in a.
* B2 (small perturbations of s and a, compactness) -> B3 (t_k > 0, i.e. Q_a >= 0) -> B4 (coercivity; near tau = 0, k = 0 it needs the first order form) -> C5, (C6), P3, P4. These steps use (H) only through B1.
* No (H): the formula in B3 itself (needs s-1+2a > 0 and 0 < d+1-s-2a < d), C0-C4, D0-D2, D4, D5 (homogeneous about almost all points implies flat), P1, P2, P5, P6, Part E. D2 uses Theorem T for s = n, which by Part A is free of (H).
* **Numerical test** (04:55 PST; n047_T_audit_code/check_sign_condition.py): integer pairs (s,t), t = d-s, 2 <= s,t <= 30, k <= 40, a in [0,0.99], T from 10^-3 to 400. Theta_k > 0 in all cases. Theta_k < pi holds exactly for min(s,t) <= 3, for (4,t) with t <= 11, for (5,t) with t <= 7, and the symmetric pairs, i.e. exactly for (H) and (M2); this coincides with the digamma inequality of Remark 2 in the text. In the first cases outside, (6,6), (5,8), (4,12), (7,7), (8,8), ONLY the radial mode k = 0 is bad, only for small frequencies and a near 0 (for (6,6): sup Theta_0/pi = 1.0008, T < 0.42, a < 0.01); for (10,10) k = 1 and for (15,15) k = 1..7 are bad as well.

## 2. Answers to the two questions

**(1) Yes.** Theorem T is true as stated for every real 1 < s <= d-2, integer or not; the hypothesis (H) can be deleted. The proof in Part A is complete up to the small additions in Section 3. For non-integer s the proof ends with A6; for integer s A7-A9 are needed.

**(2)** In Parts B to E hypothesis (H) is used only in Lemma B1, and there only for the inequality Theta_k(T;0,n) < pi (all k >= 0, T > 0) together with its first order form at T = 0 for k = 0. So it is the positivity of the quadratic form Q_a of B3, including its quantitative form B4 (coercivity), and nothing else: B2, B3, B4, C5, (C6), P3 and P4 inherit it from B1. The use of Theorem T in D2 no longer needs (H). Outside (H) and (M2) the form has negative directions (radial mode k = 0, slow oscillation in the scale, a near 0), so this proof of Theorem M stops there; this says nothing against Theorem M itself. To extend Theorem M one has to replace B1 for the mode k = 0 (a second identity, or a larger positive combination); no other step has to be changed. This audit does not certify Parts B to E.

## 3. Issues in Part A (none fatal; complete text of the additions)

1. **[to be fixed, small: A7, Lemma A]** dim L = m. Text: "We also require E[|Z|^4+|m_t|^4 | X = x_j] <= C/delta. Let G_j(x) = E[|Z-m_t|^2 | X = x]. Every sequence x_j in Y_j has a subsequence with G_j(x_j) -> dim L <= m, so limsup_j sup_{Y_j} G_j <= m. The mean of G_j is D(t_j) -> m, and int_{Y minus Y_j} G_j dmu_0 <= omega(delta) with omega(delta) -> 0, because |m_t|^2 <= E[|Z|^2|X_r] is uniformly integrable. Hence mu_0{x in Y_j: G_j(x) <= m-1/2} <= 2 omega(delta)+o(1). We remove this set from Y_j; then dim L = m."
2. **[to be fixed, small: A8/A9]** S is a set of real times and may contain no integer. Text: "By rescaling the limit, Lemma A holds for all times t_j with dist(t_j,S) <= 1; the integers i with S n [i,i+1] not empty have density one."
3. **[to be fixed, small: (A9)]** The sums control t <= t_j+2T_j-1 only. Text: "for t >= t_j+2T_j-1 (>= 3t_j-1) use psi(x,e^{-t}) <= C e^{t/8}."
4. **[cosmetic, A4]** (A4) for the centre z uses (a) with N+k <= 5N/4, so t >= log(5N)+1; in (c) only s > 0 is needed, not s+1 > 2.
5. **[wording]** In A9 choose Y in supp mu, so that l(.,0) = log mu(B(.,1)) is bounded on Y.

## 4. The points that decide the validity

(a) A2(i) and (A4): V = 0 at two points forces z-x almost into the kernel of the far tensor, whose dimension is at most [s+1]; this needs far tensor >> local field, true at most scales since log F = o(t). (b) The two entropy bounds: dimension >= s+1 on average from the density bound, <= [s+1] at most scales from (a). (c) For integer s: the slow variation A8 (from the same entropy balance) gives |D^2 f_j| <= C, and then trace(far) >= 0, trace(local) > 0 on the (s+1)-plane. I derived all three again; see Steps 3 to 7.
