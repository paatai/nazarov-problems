Curated by Paata Ivanisvili

# The rate with logarithms on all product spaces and on Poisson space, without hypercontractivity (31 December 2026, letter T)

**Final version, 31 December 2026** (integrator). Base: the audited text, md5 fefb50f5806b604b7ac9f7232c6144a2. Changes at the marks [Fix …] (`audit_hostile.md`, Issues 2 and 4) and [I] (integrator). Checks: `AUDIT.md`.

**Setting.** (Omega_i, nu_i), i <= n, arbitrary probability spaces, E_i = integration in the i-th variable, N = Sum_i(I-E_i), P_t = e^{-tN}, T_d = {f in L^p: all Efron-Stein components of order < d vanish}. p > 2, k >= 1 the integer with 2^k < p <= 2^{k+1}, t_p = pi(p-2)/(2 sqrt(p-1)).

**Theorem 2.** (a) ||P_tf||_p <= e^{-d(t-t_p)} ||f||_p for f in T_d and t >= t_p.
(b) There is c_p > 0, independent of n, d and of the spaces, with ||P_tf||_p <= exp(-c_p d t/(1+log(1/t))^k) ||f||_p for f in T_d, 0 < t <= 1. In particular (2 < p <= 4): Re E|f|^{p-2}conj(f)Nf >= c'_p (d/log(ed)) E|f|^p.
(c) The same holds on Poisson space with the number operator.
On the cube (b) is known (heat-smoothing-8/constructor_P4b.md; T/MAIN_T.md); there step (c) of the proof uses hypercontractivity, which is false on Poisson space and not uniform in the bias. New: (a), and (b), (c) for general factors.
[I] *Correction of the last sentence.* On product spaces a rate with two logarithms was known: B. Cortooms, Hexagon preprint 2612.03357 (17 December 2026): the formal proofs that accompany it contain the rate (p−1)d/(65536p²(1+⌊log₂d⌋)²) for all p ≥ 2 on all products of probability spaces, also for the energy form and for values in a Hilbert space (theorem `coordinateBound`, for an abstract form of independent coordinates; see `code_integrator/formal_check_coordinateBound.md`). So on product spaces (b) is new for 2 < p <= 4 (one logarithm) and as a bound for small times t; (c) is new as far as we know. For p > 8 the power k in (b) can be replaced by 2: `blind_reconstruction.md`, Section 5, Theorem A (read line by line by the integrator).

**Proof of (a).** N has integer levels, so for f in T_d and g in L^{p'} the function S(w) = Sum_{j >= d} w^j E g f_j (f_j = component of order j) is a polynomial in w with a zero of order >= d at 0, and S(e^{-z}) = E g e^{-zN}f. A symmetric Markov semigroup is contractive on L^p in the sector |arg z| <= theta_p, tan theta_p = 2 sqrt(p-1)/(p-2) (Liskevich-Perelmuter; [Fix 4] a proof for product spaces is at the end of this text). Every w with 0 < |w| <= e^{-t_p} is e^{-z} with Re z = -log|w| >= t_p = pi/tan(theta_p) and |Im z| <= pi, hence in the sector. So |S(w)| <= ||f||_p||g||_{p'} for |w| <= e^{-t_p}, and the maximum principle for S(w)w^{-d} gives |S(e^{-t})| <= e^{-d(t-t_p)}||f||_p||g||_{p'} for t >= t_p. []
(The same proof works for every symmetric Markov semigroup with integer levels.)

**Proof of (b).** *Step 1: Omega_i = G = {0,1}^m, uniform.* Let pi: cube -> G^n be the homomorphism of THEOREM_T7_equivalence.md, Proof of (a), Step 1: composition with pi is an isometry of all L^r, commutes with |.|^r, and P_s^{cube}(g o pi) = (P_{2^{m-1}s}g) o pi.
For f != 0 on G^n and Lambda > 0 define as in MAIN_T.md, Section 4: L_0 = 1, L_j = (1+Lambda)^j, lambda_j = Lambda L_{j-1}, R^1_s = P_{lambda_1s}|P_sf|^2, R^{j+1}_s = P_{lambda_{j+1}s}(R^j_s)^2, Phi(s) = E(R^k_s)^q, p = 2^kq, D = -(log Phi)'. The same construction on the cube for f o pi gives Phi_cube(s) = Phi(2^{m-1}s). By MAIN_T.md, Section 4(a), D_cube >= 0 and D_cube'(s) <= D_cube(s)/(Lambda s) for ALL s > 0. This inequality is invariant under s -> 2^{m-1}s, so
   D >= 0, D'(s) <= D(s)/(Lambda s) for all s > 0, hence D(sigma v) >= sigma^{1/Lambda}D(v), 0 < sigma <= 1.
Contractivity and Jensen give ||P_{L_ks}f||_p^p <= Phi(s) <= ||P_sf||_p^p, Phi(0) = ||f||_p^p. Put T = 1+t_p. By (a) Phi(T) <= e^{-pd}||f||_p^p, so Int_0^T D ds >= pd. Therefore Int_0^sigma D ds = (sigma/T)Int_0^T D(sigma v/T)dv >= (sigma/T)^{1+1/Lambda}pd and
   ||P_{(1+Lambda)^k sigma}f||_p <= exp(-d(sigma/T)^{1+1/Lambda})||f||_p,   Lambda > 0, 0 < sigma <= T.      (1)
*Step 2: general factors.* (1) does not contain m. By dyadic approximation and measure preserving maps (T7, Proof of (a), Steps 2, 3) it holds for all product spaces.
*Step 3.* For 0 < t <= 1 take Lambda = 1+log(1/t), sigma = t/(1+Lambda)^k. As in MAIN_T.md, Section 4(e), d(sigma/T)^{1+1/Lambda} >= d t/(e^{1+k}T^2(2+log(1/t))^k).
*Energy form* [Fix 2, text of the auditor].
 (5.1) <x_p-y_p,x-y> <= 2|R(x)-R(y)|^2,   |R(x)-R(y)|^2 <= (p^2/(4(p-1)))<x_p-y_p,x-y>,   |x-y|^p <= 2^{p-1}<x_p-y_p,x-y>.
 Proof: let c = cos of the angle of x, y, G = (|x||y|)^{p/2}, H = |x|^{p-1}|y|+|y|^{p-1}|x|; 2G <= H <= |x|^p+|y|^p. Then <x_p-y_p,x-y> = |x|^p+|y|^p-cH and |R(x)-R(y)|^2 = |x|^p+|y|^p-2cG. First inequality: c >= 0 from H >= 2G; c < 0 from H <= |x|^p+|y|^p. Second: both sides are affine in c, and c = 1, -1 are the known scalar cases. Third: <x_p-y_p,x-y> = (1/2)(|x|^{p-2}+|y|^{p-2})|x-y|^2+(1/2)(|x|^{p-2}-|y|^{p-2})(|x|^2-|y|^2), the last term is >= 0, and |x-y|^{p-2} <= 2^{p-2}(|x|^{p-2}+|y|^{p-2}).
 (5.2) With the reversible pair (x,X) at time t: Re E<f_p,(1-P_t)f> <= E|R(f(x))-R(f(X))|^2 = 2E<R,(1-P_t)R> <= 2tE<R,NR> <= (p^2/(2(p-1))) t Q(f), and ||f-P_tf||_p^p <= E|f(x)-f(X)|^p <= 2^p Re E<f_p,(1-P_t)f> <= C_ptQ(f), C_p = 2^{p-1}p^2/(p-1).
 (5.3) If E f = 0 then Q(f) >= c'_pE|f|^p, c'_p = (p-1)4^{1-p}/p^2, on every product space. [Known for real f with a better constant: Heilman-Mossel-Oleszkiewicz, Theorem 1.18, for every symmetric Markov semigroup with a spectral gap.] Proof: choose a with R(a) = E R(f). N has gap 1, so Q(f) >= (4(p-1)/p^2)E|R(f)-R(a)|^2 >= (4(p-1)/p^2)2^{-p}E|f-a|^p by (5.1), and ||f||_p <= 2||f-a||_p since E f = 0.
 Let f be in T_d, d >= 1, Q(f) = kappa E|f|^p, t_* = 2^{-p}/(C_p kappa). By (5.2) ||P_tf||_p >= (1/2)||f||_p for t <= t_*. *Case t_* <= 1:* (b) at t_* gives c_pd t_*/(1+log(1/t_*)) <= log 2, so d <= C kappa log(e+C kappa) and kappa >= c'd/log(ed). *Case t_* > 1:* (b) at t = 1 gives c_pd <= log 2, so d <= C, and kappa >= c'_p by (5.3). In both cases kappa >= c'd/log(ed). (The same proof gives d/(log(ed))^k for all p.) []
Here x_p = |x|^{p-2}x, R(x) = |x|^{p/2-1}x, x, y in a Hilbert space, <.,.> real; (b) is part (b) of the theorem.

**Proof of (c).** (1) passes to the limit from products of bits exactly as in T7, Proof of (b). []

**Remarks.** 1. Hypercontractivity is not needed for the known rate on the cube either: (a) replaces it, with t_p instead of (1/2)log(p-1).
2. (a) is true for every symmetric Markov semigroup with integer levels; the two-time inequality used in (b) needs the product structure.
3. If the logarithm in (b) can be removed on ONE nontrivial product family, it can be removed on all of them (T7).

## Proof of the sector for product spaces [Fix 4, text of the auditor]
Let F(x) = |x|^{p-2}x on a complex Hilbert space, p > 2, <.,.> linear in the first place. For x != 0, u = x/|x| and <v,u> = a+ib: <v,dF_x(v)> = |x|^{p-2}(|v|^2+(p-2)a(a+ib)). Its real part is >= |x|^{p-2}((p-1)a^2+b^2), its imaginary part is (p-2)|x|^{p-2}ab, so its argument is at most omega in modulus, tan omega = (p-2)/(2 sqrt(p-1)). Integration along the segment from y to x (F is C^1) and convexity of the cone give
 (6.1) |arg <x-y,F(x)-F(y)>| <= omega.
For N = sum(I-E_i) on a product space, E<Ng,F(g)> = (1/2)sum_i E<g-g^{(i)},F(g)-F(g^{(i)})>, g^{(i)} = g with the i-th variable drawn anew; so E<Ng,F(g)> lies in the same cone. For g_r = exp(-re^{i theta}N)f, d/dr E|g_r|^p = -p Re e^{i theta}E<Ng_r,F(g_r)> <= 0 if |theta| <= pi/2-omega = theta_p, and tan theta_p = 1/tan omega = 2 sqrt(p-1)/(p-2). So the sector used in T8(a) is correct for all product spaces, also for Hilbert space values, and t_p = pi/tan theta_p is the number of the text. (For Poisson space pass to the limit or quote Liskevich-Perelmuter 1995.)

## Literature [I]
For fixed times on the cube: P.-A. Meyer; M. Mendel, A. Naor (2014), Lemma 5.4. Short complex-analytic proofs of the type of (a): A. Eskenazis, P. Ivanisvili, Polynomial inequalities on the Hamming cube, Section 3. The case d = 1 for every symmetric Markov semigroup with a spectral gap: S. Heilman, E. Mossel, K. Oleszkiewicz (2017), Theorems 1.17, 1.18.
