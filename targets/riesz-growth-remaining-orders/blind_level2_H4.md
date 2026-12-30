Curated by Paata Ivanisvili

# N055, fourth report (H4): level 2. Key lemmas in the order of use, statements only

Nothing is proved here. Prove what you use; you may change constants, order and lemmas. If a statement is false or imprecise, say so and repair it.

**Setting.** d >= 5, 3 < s < d-1, no other condition on (s,d). K(v) = v|v|^{-s-1}; B(x,r) open balls; th_nu(x,r) = r^{-s}nu(B(x,r)); E_nu(B) = int int_{BxB}|x-y|^{1-s}dnu dnu. "X in Lip_0(U)": X is a Lipschitz field with compact support in U. n is an integer with s-1 < n <= s+1.

**The class L_n**: all measures nu on R^n for which there are Q in R^n, C_nu >= 1, a_1 in (0,1], z in (0,1) with
(1) nu(B(0,R)) <= C_nu R^{s-a_1} (R >= 1); (2) int int_{B(0,R)^2, |x-y|<=r}|x-y|^{1-s}dnu dnu <= C_nu R^{s+1}(r/R)^z (R >= 1, 0 < r <= 2R);
(3) (1/2)int int K(x-y).(X(x)-X(y))dnu dnu = -Q.int X dnu for X in Lip_0(R^n).
D_p(R) = sum_{j>=0}2^{-j}th_nu(p,2^jR). chi_{p,R}: Lipschitz cut-off (1 on B(p,R), 0 off B(p,2R), constant C/R).

**L1 (Prop. 3.1).** There are be = be(n,s) in (0,1/4], b = b(s) in (7/4,2), C = C(n,s), *not depending on C_nu, Q, a_1, z*, such that for nu in L_n, p in R^n, 0 < r <= R
th_nu(p,r) <= C D_p(R)(R/r)^{1-be}, int int_0^inf th_w(x,r)^2r^b(dr/r)dw(x) <= C D_p(R)^3R^{s+b}, w = chi_{p,R}nu.
So nu = 0 if liminf_{R->inf}R^{1-be}D_0(R) = 0. If nu != 0, then Q = 0.

**L2 (Theorem H5).** n <= d, L an n-dimensional subspace of R^d, x_N = component of x orthogonal to L; C_0, c_0 > 0, La >= 1. There are z = z(n,s,C_0,c_0) in (0,1), C_1 = C_1(d,s,n,C_0,c_0,La): if T >= 1 and nu is a measure on R^d with
(e1) th_nu(x,r) <= T^{C_0} (|x| < 4, 0 < r <= 1); (e2) there is G on supp nu, |G| <= La(1+1/nu(B(0,2))), with (1/2)int int_{B(0,4)^2}K(x-y).(X(x)-X(y))dnu dnu = -int G.X dnu for X in Lip_0(B(0,2));
(e3) nu(B(0,4))+E_nu(B(0,4)) <= La; (e4) int int_{B(0,4)^2}|x_N-y_N|^2|x-y|^{-s-1}dnu dnu <= La T^{-c_0},
then int int_{B(0,1)^2, |x-y|<=r}|x-y|^{1-s}dnu dnu <= C_1r^z for 0 < r <= 1.

**The cluster.** mu != 0, th_mu <= 1, 0 in E = supp mu, mu reflectionless: for T > 0 there is q in R^d with
(LE) (1/2)int int_{B(0,T/8)^2}K(x-y).(X(x)-X(y))dmu dmu = -int(q+F).X dmu for X in Lip_0(B(0,T/16)), F(x) = int_{|y|>=T/8}[K(x-y)-K(-y)]dmu(y).
T is large. M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu, t = (M/a)^{1/(s+1)}, D_T(r) = sum_{2^jr<=T/4}2^{-j}th(0,2^jr)+(r/T)th(0,T/2).
*Effective field*: q' in R^d and a non-decreasing f: (0,T/16] -> (0,C_f] with f(lr) <= C_fl^2f(r) (l >= 1), |q+F(x)-q'| <= f(r) for x in E, |x| < 2r, r <= T/32. (Example: q' = q, f(r) = C(d,s)ar.)
De(r) = D_T(r)+f(r), En(r) = E_mu(B(0,r)), FF(r) = De(r)+(r^{-s-1}En(r))^{1/2}, Q_r = q'+int_{4r<=|y|<T/8}K(-y)dmu(y).
The scale r is *eps-flat over the subspace L* if for some b_0 orthogonal to L: |x_N-b_0| <= T^{-eps}r for x in E, |x| <= T^{eps/4}r.

**L3 (Prop. 5.1).** Let eps, eps_4 > 0, al in (1-be(n,s),1); if n = s is an integer, let al in (0,1) be arbitrary. T runs through a sequence -> infinity; 1 <= h <= t' <= T^{1-eps}, dim L <= n, and all scales in [h,t'] are eps-flat over L (h, t', L, q', f may depend on T; eps, C_f do not). Then FF(h) <= T^{eps_4}FF(t')(t'/h)^{al} for large T.

**L4 (Lemma 5.2).** Let eps, eps' > 0, 1 <= t' <= T^{1-eps-eps'}, all scales in [t',T^{eps'}t'] eps-flat over a subspace of dimension <= s+1. For large T there is R in [t',T^{eps'}t'] with En(R) <= C R mu(B(0,2R))De(R), |Q_R| <= C De(R), C = C(d,s,C_f,eps,eps'). Hence, with C_7 = C_7(s): FF(t') <= T^{C_7eps'}De(t'), |Q_r| <= T^{C_7eps'}De(t')+C log T sup_{r<=r'<=t'}th(0,4r') for 1 <= r <= t'.

**L4a (quoted; paper reflectionless-all-dimensions, Theorem 1.3(a) and Corollary 3.6; may be used).** Let s > 5, N(x) = (|x|^2+1)^{1/2}, Y(x) = N(x)^{-4}x. For every d and every finite measure nu >= 0 on R^d with compact support and E_nu(R^d) < infinity: int int K(x-y).(Y(x)-Y(y))dnu dnu >= (1-4/(s-1))int int(N(x)N(y))^{-2}|x-y|^{1-s}dnu dnu.

**L5 (Lemma 6.1).** Let s > 5. For 1 <= R <= T/2^{10}: E_mu(B(0,1))^{1/2} <= C(d,s,C_f)R^{(s-3)/2}(FF(4R)+|Q_R|).

**L6 (Lemma 6.2).** Let s > 5, 0 < eps_0 <= 1/(s+4). There is no sequence T -> infinity with mu(B(0,T)) <= C_*T^{(s+1)/2} and (a = 0 or t >= T^{1-eps_0}).

**May be used without proof** (separate reports; T large, t < T^{1-eps_0}): *first level* (n055_R4_level2.md, Theorem B, all s, d): subspaces L_1, N_1 = L_1^perp, invariant under **A** = DF(0), dim L_1 <= floor(s)+1, b_1 in N_1 with **A**b_1 = -q_{N_1} and |x_{N_1}-b_1| <= T^{eps_1-1}r^2 for x in E, |x| <= r, T^{eps_1}t <= r <= T^{1-eps_1}; *second level* for integers s: n055_R4b_blind_statements.md; the case s >= d-3 or d <= 15.

**Conclude** (S1): for every integer s >= 6, d >= s+2, R^{-g}mu(B(0,R)) -> infinity for every g < s/2+3/(s^2-7).
