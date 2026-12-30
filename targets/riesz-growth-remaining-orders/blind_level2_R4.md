Curated by Paata Ivanisvili

# N055, R4: level-2 statements for S2 (thinness, all s and d), in the order of use. No proofs. The two fixes of the audit are included.

**Setting.** d >= 3, 1 < s < d-1, k = floor(s)+1, K(v) = v|v|^{-s-1}. mu != 0, mu(B(x,r)) <= r^s, E = supp mu, 0 in E, mu reflectionless: for T > 0 there is q in R^d with
(LE) (1/2)int int_{B(0,T/8)^2}K(x-x').(X(x)-X(x'))dmu dmu = -int(q+F).X dmu for Lipschitz X with compact support in B(0,T/16), F(x) = int_{|y|>=T/8}[K(x-y)-K(-y)]dmu(y).
M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu <= C/T, t = (M/a)^{1/(s+1)}, **A** = DF(0) (symmetric, **A** <= a, |F(x)-**A**x| <= Ca|x|^2/T), p(x) = int_{|x-x'|<T/8}|x-x'|^{1-s}dmu(x').
**L0.** a > 0. (If a = 0, E is compact; for a large radius F = 0; a constant field gives q = 0, the field x gives int int|x-x'|^{1-s} = 0.)
For a finite measure nu: p_nu(x) = int|x-x'|^{1-s}dnu(x'). del in (0,min(1/3,(s-1)/8)], gam = s-1-2del. For rho_0 > 0: om(x) = (|x|^2+rho_0^2)^{1/2}, X(x) = om(x)^{-gam}x, rho_j = 2^jrho_0,
B(nu) = (1/2)int int K(x-x').(X(x)-X(x'))dnu dnu, M_tau(nu;rho) = int int_{B(0,4rho)^2}max(|x-x'|,tau rho)^{1-s}dnu dnu.
C, c depend on d, s; C_del also on del. All measures nu below are finite, with compact support and int p_nu dnu < infinity.

**L1 (= S1, proved).**
**L2 (one centre, any nu, all d).** There are c > 0, tau = tau(d,s,del), C_del: B(nu) >= c del int om^{-gam}p_nu dnu - C_del sum_{j>=0}rho_j^{-gam}M_tau(nu;rho_j). (Only pairs at distance comparable to om can be negative.)
**L3.** If nu lives on a k-dimensional subspace: B(nu) >= (del/(2(s-1)))int om^{-gam}p_nu dnu.
**L4 (flat measures).** R^d = L+N orthogonal, dim L = k. There are b_0 = b_0(d,s,del) > 0, c > 0: if supp nu is contained in {|x_N| <= b_0rho_0}, then B(nu) >= c del int om^{-gam}p_nu dnu. (No assumption on nu at scales < rho_0.)

**Notation at a centre y in E, |y| <= T/64.** u(y,rho) = rho^{1-s}mu(B(y,rho)), en(y,rho) = rho^{1-s}int_{B(y,rho)}p dmu, U(y,R) = sum_{R<=2^i<=T/2}u(y,2^i), M(y,rho) = int int_{B(y,4rho)^2}max(|x-x'|,tau rho)^{1-s}dmu dmu,
V(y,R) = en(y,4R)+U(y,R)^2+((|q|+a|y|)R)^2+(aR^2)^2.
**L5.** Let 0 < rho_0 <= R/8, R <= T/2^{12}. Then
sum_{rho_j<=R}(rho_j/R)^{2del}en(y,rho_j) <= C_del{sum_{rho_j<=2R}(rho_j/R)^{2del}rho_j^{1-s}M(y,rho_j)+V(y,R)}.
If |(x-y)_N| <= b_0rho_0 for all x in E cap B(y,2R) (N as in L4), the first sum on the right can be omitted.
**P6 (typical centres).** There are n_0 = n_0(d,s,del), C_del: let f >= 0 be bounded, continuous on E, with compact support in B(0,T/64), 0 < rho_min < R_* <= T/2^{20}, Y = {y in E : f(y) > 0, f(y)/2 <= f <= 2f(y) on E cap B(y,40R_*)}. There is G in Y with int_{Y minus G}f p dmu <= (1/4)int f p dmu and, for y in G,
p(y)^2 <= (C_del log(T/rho_min))^{8n_0+8}(R_*/rho_min)^{2del}Z(y)+C rho_min^2, Z(y) = en(y,64R_*)+U(y,R_*)^2+((|q|+a|y|)R_*)^2+(aR_*^2)^2.

**Theorem A.** Let t < T^{1-eps_0}, 0 < eps < eps_0/4, C_3 > 0, Lam = Lam(C_3,eps,s) large, T large. f_{x_0,h}(x) = (1-|x-x_0|^2/h^2)_+^{Lam} is *admissible for r* if |x_0| <= 2r, T^{-eps/8}r <= h <= r, mu(B(x_0,h/2)) >= T^{-C_3}. P(r) = sup of int f p dmu/int f dmu over these f.
A1. |q| <= CT^{eps/32}{T^{eps/16}P(r)/r+ar} (T^{eps}t <= r <= T^{1-eps/2}).
A2. P(r) <= T^{-eps/11}(P(8r)+ar^2) (T^{eps}t <= r <= T^{1-eps/2}/8). (P6 with R_* = T^{-eps/4}r, rho_min = T^{-2s}, del small.)
A3 (= Theorem A). int f p dmu <= T^{-eps/12}ar^2int f dmu for admissible f, T^{eps}t <= r <= T^{1-eps}; |q| <= T^{2eps}at.

**Theorem B (gives S2).** Let t < T^{1-eps_0}, eps_1 > 0 small, T_1 = T^{1-eps_1}, eps_2 > 0 small, t_+ = T^{eps_2}t, eps_7 = eps_2/(16s), eps = eps_7/16 in A, th_0 = 2^{-19}, th_2 = th_0^2/16, C_3, Lam large.
B1. For small eta <= eta_*(d,s) with no eigenvalue of **A** in [eta^2a,eta a): N = span of the eigenvectors with eigenvalue >= eta a, L = N^perp, dim L <= k; b in N, **A**b = -q_N. Y(r) = sup{|x_N-b| : x in E, |x| <= r}, Y^* = sup_{2r<=rho<=T_1}(2r/rho)^2Y(rho), w = Y(2r).
B2. For every eta' > 0, large T, t_+ <= r <= T_1: Y(r) <= eta'r.
B3. t_+ <= r <= T_1/2, S = E cap B(0,2r), Psi(x) = |x_N-b|^2-2^7w^2r^{-6}|x_L|^6 (so Psi < 0 on S for |x| >= r). For non-decreasing Lipschitz g >= 0, g = 0 on (-inf,0], f = g(Psi) 1_{|x|<r}:
int f{2eta a|x_N-b|^2-C_2w^2(eta^2a+|q|/r)-Ca[(Y^*)^2(t/r)^{s+1}+wr^2/T]}dmu <= Cw^2r^{-2}int f p dmu.
B4. m = max_SPsi, c_0 = sup{c >= 0 : mu(S cap {Psi > c}) >= T^{-C_3}} (or 0). Either Y(2^{-8}r) <= T^{-c}Y^*+C_eta r^2/T, or m <= c_0+th_2w^2.
B5. If w >= r^2/T, m <= c_0+th_2w^2 and Y(2^{-8}r) >= th_0w, then c_0 >= th_0^2w^2/2, and for f = (Psi-c_0/2)_+^{Lam}1_{|x|<r}: int f p dmu <= T^{-eps_7/5}ar^2int f dmu. (P6 with R_* = T^{-eps_7}w; for w < T^{-eps_7}t the flat case of L5 at the scales from ~w to t.)
B6. Y(2^{-8}r) <= th_0Y^*+C_eta r^2/T for t_+ <= r <= T_1/2.
B7 (= Theorem B). Y(r) <= CT^{eps_1-1}r^2 for t_+ <= r <= T_1; so E cap B(0,t) lies within T^{eps_1+3eps_2-1}t^2 of the plane b+L.
