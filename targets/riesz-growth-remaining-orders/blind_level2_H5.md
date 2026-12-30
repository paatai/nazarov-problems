Curated by Paata Ivanisvili

# N055, fifth report (H5): level 2. Key lemmas in the order of use, statements only

Nothing is proved here. Prove what you use; you may change constants, order and lemmas. If a statement is false or imprecise, say so and repair it.

**Setting.** d >= 5, 3 < s < d-1, s not an integer (L1: s may be an integer), no other condition on (s,d). m = floor(s), k = m+1, g = s-m in (0,1), al1 = g/4, al2 = g/2, al4 = g/8. K(v) = v|v|^{-s-1}; B(x,r) open balls; th_nu(x,r) = r^{-s}nu(B(x,r)); E_nu(B) = int int_{BxB}|x-y|^{1-s}dnu dnu; Lip_0(U) = Lipschitz fields with compact support in U. R = set of all measures mu != 0 on R^d with sup th_mu < infinity that are reflectionless: for every n > 0 there is q_n in R^d with
(LE) (1/2)int int_{B(0,n)^2}K(x-y).(X(x)-X(y))dmu dmu = -int(q_n+F_n).X dmu for X in Lip_0(B(0,n/2)), F_n(x) = int_{|y|>=n}[K(x-y)-K(-y)]dmu(y).
Zero field: (1/2)int int K(x-y).(X(x)-X(y))dnu dnu = 0 for all X in Lip_0. D_p(r) = sum_{j>=0}2^{-j}th(p,2^jr).

**L1 (Theorem W).** Let n be an integer, s-1 < n <= s+1, L an n-dimensional subspace of R^d, x_N the component of x orthogonal to L; C_0 >= 1, c_0 > 0. There are z = z(n,s,C_0,c_0) in (0,1), C_1 = C_1(d,s,n,C_0,c_0): let T >= 1, nu a measure on R^d with sup th_nu < infinity, U_r(x) = int_{|x-y|<=r}|x-y|^{1-s}dnu(y), phi >= 0 Lipschitz with compact support in an open set O, and
(w0) th_nu(x,r) <= T^{C_0} if phi(x) > 0, 0 < r <= 2; (w1) (1/2)int int_{|x-y|<=1}K(x-y).(X(x)-X(y))dnu dnu = -int G.X dnu for X in Lip_0(O), for some field G on supp nu;
(w2) int phi^2(1+U_2+|G|)dnu <= 1; (w3) int int_{|x-y|<=1}|phi(x)-phi(y)|^2|x-y|^{-s-1}dnu dnu <= 1; (w4) int int_{|x-y|<=1}phi(x)^2|x_N-y_N|^2|x-y|^{-s-1}dnu dnu <= T^{-c_0}.
Then int phi^2U_r dnu <= C_1r^z for 0 < r <= 1.

**Definition (flat).** mu in R is *T-flat* for (c_0,C_0), c_0 in (0,1), C_0 >= 1, if sup th_mu <= T^{C_0} and for some k-dimensional subspace L and some b orthogonal to L: |x_N-b| <= T^{-c_0} for all x in supp mu, |x| <= T^{c_0/4}.

**L2 (4.2, weak limits).** Fix c_0, C_0, al in (0,1), A' >= 1. Let mu_j in R be T_j-flat, T_j -> infinity, 0 in supp mu_j, and for some I_j -> infinity: mu_j(B(0,2^i)) <= A'2^{i(s-al)}, E_{mu_j}(B(0,2^i)) <= A'2^{i(s+1-2al)} (0 <= i <= I_j), int_{|y|>=2^{I_j}}|y|^{-s-1}dmu_j -> 0. Then for some z > 0, C: int int_{B(0,rho)^2, |x-y|<=r}|x-y|^{1-s}dmu_j dmu_j <= C rho^{s+1-2al}(r/rho)^z (rho = 2^i >= 1, 0 < r <= rho, j >= j(rho)). After rotations a subsequence converges weakly to a measure nu on a k-dimensional subspace, with zero field, E_{mu_j}(B) -> E_nu(B) for balls B with nu(dB) = 0, and with be, C depending on s only: th_nu(p,r) <= C D_p(R)(R/r)^{1-be}, E_nu(B(p,R)) <= C D_p(R)^2R^{s+1} (0 < r <= R).

H_P = m-dimensional Hausdorff measure on an m-dimensional subspace P, x_perp = component of x orthogonal to P.

**L3 (4.3, no small masses off the plane).** If in L2 mu_j -> cH_P weakly, c > 0, then sup{|x_perp| : x in supp mu_j, |x| <= R} -> 0 for every R > 0.

**Definition (planar).** lam, lam' are de-close if |int f dlam-int f dlam'| <= de for all f with supp f in B(0,1/de), |f| <= 1, Lip(f) <= 1. Let A >= 1, de, om in (0,1). mu in R with 0 in supp mu is *(de,om)-planar along P* if (a) mu is de-close to H_P; (b) |x_perp| <= om 2^{i(1+al2)} for x in supp mu, |x| <= 2^i, i = 0,1,2,...; (c) for some I with 2^{I al2} >= 1/om: mu(B(0,2^i)) <= A2^{i(m+al4)}, E_mu(B(0,2^i)) <= A2^{i(m+1-g+2al4)} (0 <= i <= I), int_{|y|>=2^I}|y|^{-s-1}dmu <= om^2. mu^{x,r,c}(F) = c^{-1}r^{-m}mu(x+rF). The pair (x,r) is (de,om)-planar for mu if x in supp mu and mu^{x,r,c} is (de,om)-planar along some P for some c > 0.

**L4 (5.1, the heights improve).** There are de0, om1 in (0,1), T5, C (depending on d, s, c_0, C_0, A): if mu is T-flat for (c_0,C_0), T >= T5, and (de0,om)-planar along P, 0 < om <= om1, then there is an m-dimensional subspace P', |P'-P| <= C om (projections), with, for perp' belonging to P', |x_{perp'}| <= (1/2)2^{-al1}om 2^{i(1+al2)} for x in supp mu, |x| <= 2^{i-1}, i = 0,1,2,....

**L5 (6.1, one block).** A = A(s) can be chosen such that for all c_0, C_0, with de1 := de0(d,s,c_0/2,C_0+1,A) from L4: for every de' in (0,de1] there are N, om0, T6 (depending on d, s, c_0, C_0, de'): if mu is T-flat for (c_0,C_0), T >= T6, and (de1,om)-planar, 0 < om <= om0, then for some x in supp mu, |x| <= 1, and some 1 <= i <= N the pair (x,2^{-i}) is (de',om/2)-planar for mu, and th(x,2^{-i}) >= 2 th(0,1).

**L6 (Theorem H8).** For all c_0, C_0 there are de1, om0 in (0,1), T_0 (depending on d, s, c_0, C_0): let mu in R, th_mu <= 1, x_0 in supp mu, r_0 > 0, T >= T_0, th_mu(x_0,r_0) >= T^{-C_0}, and for some k-dimensional subspace L and some b orthogonal to L: |(y-x_0)_N-b| <= T^{-c_0}r_0 for y in supp mu, |y-x_0| <= T^{c_0/4}r_0. Then (x_0,r_0) is not (de1,om0)-planar for mu.

**The cluster.** mu in R, th_mu <= 1, 0 in E = supp mu, T large; a = int_{|y|>=T/8}|y|^{-s-1}dmu, D_T(r) = sum_{j>=0, 2^jr<=T/4}2^{-j}th(0,2^jr)+(r/T)th(0,T/2), FF(r) = D_T(r)+ar+(r^{-s-1}E_mu(B(0,r)))^{1/2}. The scale r is *eps-flat over the subspace L* if for some b_0 orthogonal to L: |x_N-b_0| <= T^{-eps}r for x in E, |x| <= T^{eps/4}r.

**L7 (7.1, growth on flat scales).** Let eps, eps_4 > 0, al in (0,1). T runs through a sequence -> infinity; 1 <= h <= t' <= T^{1-eps}, dim L <= k, and all scales in [h,t'] are eps-flat over L (h, t', L may depend on T). Then FF(h) <= T^{eps_4}FF(t')(t'/h)^{al} for large T.

**May be used without proof** (separate reports): the statements of n055_H4_level2.md, and the first level of thinness as stated there; the case s >= d-3 or d <= 15.

**Conclude** (S1): for every non-integer s > 5, d > s+1, and every mu in R, R^{-g'}mu(B(0,R)) -> infinity for every g' < s/2+3/(2(s-2)).
