Curated by Paata Ivanisvili

# N213, letter Z: a one-page proof of the rate c_p d/(log ed)^2 on the cube, for every p > 2 at once

31 December 2026, 00:53 PT (true clock). **Final version, 31 December 2026** (integrator). Base: the audited text, md5 167961f4cea5525e8e8591adf644763c. Changes at the marks [Fix …] (`audit_hostile.md`, Issues 2 and 3) and [I] (integrator). Checks: `AUDIT.md`.
Status: complete proof by letter Z. The rate is NOT new (Cortooms, preprint, December 2026); the proof is different and short. It does not give one logarithm for p > 4 and not the full conjecture.

**Setting.** {-1,1}^n, uniform measure, E = mean, L_i g = (g-g^i)/2, N = Sum L_i, P_t = e^(-tN) (positive, contraction of every L^p), T_d = functions with levels >= d. f may be complex or Hilbert space valued. x_p = |x|^(p-2)x, I(f) = Re E<f_p,Nf>/E|f|^p, so (d/dt) log||P_tf||_p = -I(P_tf).

> **Theorem.** For every p > 2 there is c_p > 0 with I(f) >= c_p d/(1+log d)^2 for all n >= d >= 1, 0 != f in T_d. Hence ||P_tf||_p <= exp(-c_p d t/(1+log d)^2)||f||_p.

**Known facts used.** (a) ||P_1f||_p <= e^(-c_1 d)||f||_p on T_d, c_1 = c_1(p) > 0 (fixed time) [Fix 3: Mendel, Naor (2014), Lemma 5.4 at t = 1; or THEOREM_T8_product_spaces.md, (1) with Lambda = 1, sigma = 2^(-k)]. (b) I(f) >= c' > 0 on T_1 [Fix 3: Heilman, Mossel, Oleszkiewicz (2017), Theorem 1.18, for real f; in general (5.3) in THEOREM_T8_product_spaces.md]. (c) For g > 0 and a probability density m: E m Ng/g <= J(m) := E sqrt(m) N sqrt(m) (Donsker-Varadhan). [On an edge, with values g, g' and m, m': m(g-g')/g+m'(g'-g)/g' = m+m'-m g'/g-m' g/g' <= (sqrt m-sqrt m')^2.] (d) J(|f|^p/E|f|^p) <= (p^2/(4(p-1))) I(f) (Stroock-Varopoulos).

**Lemma 1.** Let 0 <= b < T and R(b,T) = P_(T-b)|P_bf|^2. For every point y: R(b,T)(y) = Sum_U z^|U| |d_U f(e^(-T)y)|^2, z = z(b,T) = e^(-2b)-e^(-2T), f = multilinear extension. So for fixed T and y, log R is a convex function of log z.
*Proof.* P_(T-b)|g|^2(y) = E|g(v)|^2 with independent v_i = +-1 of mean e^(-(T-b))y_i. Expand g = P_bf at the mean: g(v) = Sum_U Prod_(i in U)(v_i-E v_i) (d_Ug)(E v), d_U(P_bf)(x) = e^(-b|U|)(d_Uf)(e^(-b)x), Var v_i = 1-e^(-2(T-b)). The terms are orthogonal and e^(-2b)(1-e^(-2(T-b))) = z. []

**Proof of the Theorem.** Let ||f||_p = 1, k = I(f). By (b) k >= c' > 0; constants C depend on p only. [Fix 3] By (5.2) in THEOREM_T8_product_spaces.md Re E<f_p,(1-P_t)f> <= (p^2/(2(p-1))) t k, and by Hoelder's inequality ||P_tf||_p >= Re E<f_p,P_tf> >= 1-Ctk. So there are t_1 = c/k, c = c(p) small (also c <= c', so t_1 <= 1), and T_0 in [t_1/2,t_1] with f_1 := P_(T_0)f, ||f_1||_p >= 1/2, I(f_1) <= C k (mean value of I(P_tf) = -(log||P_tf||_p)'). Fix once and for all the probability density m = |f_1|^p/E|f_1|^p. By (d) J := J(m) <= C k. Put
   l(b,T) = 2 log 2-E m log( R(b,T)/|f_1|^2 ).
(i) *l >= 0, and l(b,T) >= 2c_1-type growth:* by Jensen and contraction, E m log(R/|f_1|^2) <= (2/p) log( E R^(p/2)/E|f_1|^p ) <= 2 log( ||P_bf||_p/||f_1||_p ). So l(b,T) >= 2 log(1/||P_bf||_p) >= 0, and l(1,T) >= 2c_1 d.
(ii) *Fixed T:* b -> l(b,T) is a concave function of x = -log z (Lemma 1), and x is increasing in b.
(iii) *Fixed b, T < T':* R(b,T') = P_(T'-T)R(b,T), so by (c) l(b,T') <= l(b,T)+(T'-T)J.
(iv) *Start:* l(b,T_0) <= 2 log 2 for b < T_0, because R(b,T_0) >= |P_(T_0)f|^2 = |f_1|^2.
*One step.* Let kap >= 1, b > 0, T >= (1+kap)2b. By (ii) and l(0,T) >= 0: l(2b,T) <= q l(b,T), q = (x(2b)-x(0))/(x(b)-x(0)). Since dx/db = 2/(1-e^(-2(T-b))) and (1-e^(-2v))/v decreases, q <= 2(1-e^(-2T))/(1-e^(-2(T-2b))) <= 2T/(T-2b) <= 2(1+1/kap).
*Iteration.* Let r be the integer with 2^(-r) <= T_0/(1+kap) < 2^(1-r), b_j = 2^(j-r), T_j = max(T_0,(1+kap)b_j) (0 <= j <= r). Then b_0 < T_0, l(b_0,T_0) <= 2 log 2, and by (iii) and the step
   l(b_(j+1),T_(j+1)) <= 2(1+1/kap)[ l(b_j,T_j)+(1+kap)b_(j+1)J ].
Hence l(1,T_r) <= (1+1/kap)^r 2^r [ 2 log 2+Sum_(j<r)2^(-j)(1+kap)b_(j+1)J ] = (1+1/kap)^r [ 2^(r+1) log 2+2r(1+kap)J ].
Here 2^r <= 2(1+kap)/T_0 <= C(1+kap)k and r <= C log(2+k)+C log(1+kap). With kap = 1+log(2+k): r <= C kap, so
   2c_1 d <= l(1,T_r) <= C kap k+C kap^2 k <= C k (1+log(2+k))^2.
If k >= d there is nothing to prove; if k < d, then k >= c d/(1+log d)^2. []

**Remarks.** [I] (0) A reader who knew only the statement proved the rate on every product space, with another proof (`blind_reconstruction.md`, Section 5). On product spaces the rate is also known: B. Cortooms, Hexagon preprint 2612.03357 (17 December 2026): the formal proofs that accompany it contain the rate (p−1)d/(65536p²(1+⌊log₂d⌋)²) for all p ≥ 2 on all products of probability spaces, also for the energy form and for values in a Hilbert space (theorem `coordinateBound`, for an abstract form of independent coordinates; see `code_integrator/formal_check_coordinateBound.md`). (1) The amplitude is charged with ONE fixed measure m for all scales; this replaces the convexity of T -> log E(...)^(p/2), which fails for p > 4. (2) The two inequalities (ii), (iii) alone cannot give more: with T = kap_j b on the j-th dyadic scale the cost is k Sum kap_j and the loss exp(Sum 1/kap_j). (3) Checks: code/two_checks.py (3000 random f, p = 2.5 ... 12, n <= 5): (i), (ii), (iii) hold up to rounding.
