Curated by Paata Ivanisvili

# Blind statement, constructor R, seventh report (N055): s = 3, from a lemma in R^4 to the theorem in every dimension

Self-contained. (Asked: does the Theorem follow from (S_gamma) and the facts F1, F1', F2-F5? If yes, a proof; if not, where does it fail?)

## Setting (s = 3, d >= 5, K(v) = v|v|^{-4})

mu != 0 is a measure on R^d, mu(B(x,r)) <= r^3 for all x, r; theta(x,r) = r^{-3}mu(B(x,r)); E = supp mu, 0 in E; mu is reflectionless: for every T > 0 there is q in R^d with
(LE) (1/2)int int_{B(0,T/8)^2}K(x-x').(X(x)-X(x'))dmu dmu = -int(q+F).X dmu for all Lipschitz X with compact support in B(0,T/16), F(x) = int_{|y|>=T/8}[K(x-y)-K(-y)]dmu(y).
M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-4}dmu(y) <= C/T, t = (M/a)^{1/4}, **A** = DF(0) (symmetric).
D_T(p,r) = sum_{j>=0,2^jr<=T/4}2^{-j}theta(p,2^jr)+(r/T)theta(0,T/2). An *effective field* is a pair (q',f), q' in R^d, f: (0,T/16] -> (0,C_f] non-decreasing, f(lam r) <= C_f lam^2f(r) for lam >= 1, with |q+F(x)-q'| <= f(r) for x in E cap B(0,2r), r <= T/32. For it put D^e_p(r) = D_T(p,r)+C'_f f(max(|p|,r)), D^e = D^e_0. (Example: q' = q, f(r) = Car.)

## Hypothesis

For gamma in (0,1): **(S_gamma)** If 0 < A < 1 and nu is a measure on R^4 with
(S1) (1/2)int int K(x-y).(X(x)-X(y))dnu dnu = 0 for all Lipschitz X: R^4 -> R^4 with compact support, and
(S2) nu(B(p,r)) <= C_1rho^{-gamma}(rho/r)^A r^3 for |p| <= rho, 0 < r <= rho, rho >= 1, and
(S3) int int_0^infinity|U_r[chi_rho nu]|^2(dr/r)chi_rho dnu <= C_1rho^{3-3gamma} for rho >= 1, then nu = 0.
Here U_r[nu](x) = r^{-3}int phi(|y-x|/r)dnu(y), phi(t) = 3Phi(t)+tPhi'(t), Phi in C_c^infinity((1/2,4)), 0 <= Phi <= 1, Phi = 1 on [1,2]; chi_rho = chi(./rho), chi = 1 on B(0,1), chi = 0 off B(0,2).

## Facts that may be used (T runs through a sequence -> infinity with M <= C_*T^g, g < 5/3; T is large)

F1. For every eps' > 0 and every C_f there are beta in (0,1/4], C with theta(p,r) <= C D^e_p(R)(R/r)^{1-beta} for |p| <= T/2^{13}, 0 < r <= R <= T^{1-eps'}.
F1'. For every eps' > 0 and every C_f: int int_0^infinity|U_r[chi_Rmu]|^2(dr/r)chi_Rdmu <= CD^e(R)^3R^3 for 0 < R <= T^{1-eps'}.
F2. a > 0, t < T^{5/6}, and t^2/T >= T^c for some c > 0.
F3. For small eps_1 > 0 there are orthogonal subspaces L_1+N_1 = R^d, invariant under **A**, dim L_1 <= 4, and b_1 in N_1 with |x_{N_1}-b_1| <= CT^{eps_1-1}r^2 for x in E, |x| <= r, T^{eps_1}t <= r <= T^{1-eps_1}. If dim L_1 <= 3 put lam = 1. If dim L_1 = 4 let lam a be the largest eigenvalue of **A** on L_1 (0 <= lam < 1). t_2 = (M/(lam a))^{1/4} >= t (= infinity if lam = 0). In the case dim L_1 = 4, q' = q_{L_1} and f(r) = C_0a{lam r+max(min(r,T^{2eps_1-1}r^2),T^{4eps_1-1}t^2)} is an effective field with C_f = C_f(d); in the case dim L_1 <= 3 take the example.
F4. If lam T >= T^{eps_*}t_2 (eps_1 << eps_*), every x in E with |x| <= T^{eps_1}t_2 has a distance <= T^{6eps_1}t_2^2/(lam T) from a subspace of dimension <= 3.
F5. If 0 < A < 1, a' > 0 and nu is a measure on R^3 that satisfies (S1) on R^3 (same K) and (S2) with a' in place of gamma, and if in addition int int_0^infinity theta_nu'(x,r)^2r^b(dr/r)dnu'(x) <= C_1rho^{3+b-3a'} for nu' = nu restricted to B(0,rho), rho >= 1, with some b < 2, then nu = 0. (Instead of the last bound one may use (S3) with a' in place of gamma.)

## Claim

**Theorem.** Let 1/2 <= gamma < 7/9 and suppose that (S_gamma) is true. Then lim_{R -> infinity}R^{-g}mu(B(0,R)) = infinity for every g < (17-9gamma)/(9-3gamma). In particular ((17-9gamma)/(9-3gamma) > 3/2 for gamma < 7/9), (S_{3/4}) gives every exponent g < 41/27 = 3/2+1/54, in every dimension d >= 5.
