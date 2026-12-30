Curated by Paata Ivanisvili

# N055, constructor S3 (s = 3, codimension one): level 2. Key lemmas in the order of use, statements only

Nothing is proved here. Prove what you use; you may change constants, order and lemmas. If a statement is false or imprecise, say so and repair it. Theorem S3, its hypotheses (i), (ii), (iii), the fact (F) and the notation K, U_r, chi_R, theta(p,r) = r^{-3}nu(B(p,r)), D_p(R) are those of n055_S3_blind_statements.md; m = 1/4.

**Setting.** E = supp nu; om = 2 pi^2; "mean" = mean value; C = constants that may depend on nu and R; "absolute" = independent of nu. (H1): for some C_1, A < 1 and all p in R^4: nu(B(p,r)) <= C_1 r^{9/4} (r >= 1), <= C_1 r^{3-A} (r <= 1). (H3): int_{B(0,R)} theta(y,r)^2 dnu(y) = o(log(1/r)) as r -> 0, for every R.
G(x) = 1/(2|x|^2), v(x) = int [G(x-z)-(1/2)min(1,|z|^{-2})]dnu(z), V = -grad v = K*nu, tau_r(w) = (1/2)max(|w|,r)^{-2}.
P_y(r) = v(y)-mean_{dB(y,r)}v = int_0^r t^{-3}nu(B(y,t))dt, p_y(r) = P_y(r)/r. h_y(r) = r^{-2}mean_{dB(y,r)}(v-v(y))^2, H_y(t) = 2t^{-2}int_0^t r h_y(r)dr, k_y(r) = mean over x in dB(y,r) of |d/dq((v(y)-v)/q)|^2, q = |x-y|; so k_y >= (p_y')^2.
Cut-off, for 0 < t1 < t2 <= 1, L = log(t2/t1): xi(r) = 0 (r <= t1), = L^{-1}log(r/t1) (t1 <= r <= t2), = 1 (r >= t2); g(r) = xi(r)r^{-4}; b(r) = 2 int_r^infty t^{-3}xi(t)dt.

**L1.** (iii) implies (H3).

In L2-L5 nu satisfies (i), (ii), (H3).

**L2 (field).** V in L^3_loc(R^4); int_{B(0,R)}|V|^2dx <= C_nu R^{5/2} (R >= 1); int T:DX dx = 0 for all X in W^{1,3}(R^4;R^4) with compact support, T = V(x)V-(1/2)|V|^2 I (tensor product V V^T).

**L3 (logarithmic cut-off, one-centre inequality).** Let y = 0, r = |x|, U = v(0)-v, U_r its radial derivative. (a) int (2b/r^2+2g)U_r^2dx <= int g|V|^2dx < infty. (b) om int g(|x|)(v(x)-v(0))dnu(x) = int g|V|^2dx+int g'(r)U U_r dx. (c) om^{-1}int [(2b/r^2+2g)U_r^2+g'U U_r]dx = (1/(2L)){(h_0+H_0)(t2)-(h_0+H_0)(t1)}+int_0^infty(2br^3+2 xi r)k_0(r)dr. Hence for every y in R^4
int xi(|x-y|)|x-y|^{-4}(v(x)-v(y))dnu(x) >= 4 int_{t2}^infty r k_y(r)dr-(h_y(t1)+H_y(t1))/(2L).

**L4 (means over the centres).** For every R, as r -> 0: int_{B(0,R)}{h_y(r)+H_y(r)+mean_{B(y,2r)}|V|^2}dnu(y) = o(log(1/r)).

**L5 (linear term).** Let F: R x R^4 -> R^4 be C^1, F(s,y) = 0 for |y| >= R_0. For fixed t2, as t1 -> 0: int F(v(y),y).[int xi(|x-y|)(x-y)|x-y|^{-4}dnu(x)]dnu(y) -> 0.

**L6 (kernels for the two regions).** phi(t) = (1/2)t^4(3-2t)(1-t)^{-2}, k(t) = phi'(t)/(2t), 0 <= t < 1. For 0 < a <= 1 <= b, t = a/b, t0 = a/(1+a): S(a,b) = a^{-6}phi(t) if b >= 1+a, S(a,b) = a^{-6}[phi(t0)+k(t0)(t^2-t0^2)] if b <= 1+a. For 1 <= a <= b: S_o(a,b) = S_o(b,a) = a^{-6}S(1,b/a).
(a) |x| = a <= 1 < |z| = b: |x|^{-4}{(1/2)min(1,|x-z|^{-2})-(1/2)|z|^{-2}-x.z|z|^{-4}} <= S(a,b). (b) |x| = a > 1: |x|^{-4}[tau_a(x-z)-tau_a(z)] is <= 0 if |z| <= a, and <= S_o(a,|z|)+x.z|x|^{-4}|z|^{-4} if |z| > a. (c) For fixed a, S(a,b) is a convex increasing function of b^{-2}; for fixed b, a^2S(a,b) is non-decreasing in a; a^2S(a,1) <= S(1,1) = 37/16; (d/db)S(1,b) = -11/2 at b = 1; 0 <= S(a,b) <= 37a^{-2}b^{-4}.

**L7 (almost maximal points).** Let nu != 0 satisfy (i), (H1), (H3), and 0 < eps <= 1/20.
(a) sup{K^{-m}P_x(K) : x in E, K >= 1} is finite; after a translation, a dilation and multiplication of nu by a constant: 0 in E, P_0(1) > 1-eps, P_x(K) <= K^m for all x in E, K >= 1. Assume this from now on.
(b) Let eta >= 0 be smooth with support in (1,1+eps), int eta = 1; Pi(y) = int eta(K)P_y(K)dK, vt = v-Pi, Gt = grad vt, sg = (Pi-1+2eps)_+, w = chi_Lam^2 sg^2 (Lam >= 1). Then vt is C^2, 0 <= sg <= 3 eps on E, and for x, y in E: (w(y)-w(x))(Pi(y)-Pi(x)) >= -|chi_Lam(y)-chi_Lam(x)|^2(sg(x)^3+sg(y)^3). There are arbitrarily large Lam with int_{B(0,4Lam)}sg^2dnu <= 40 int_{B(0,Lam)}sg^2dnu.
(c) With Go(y) = int_{|x-y|>1}(x-y)|x-y|^{-4}dnu(x) there is y in E with Pi(y) > 1-2eps and
4 int_0^infty r p_y'(r)^2dr <= eps+int_{|x-y|>1}|x-y|^{-4}(|x-y|^m-P_y(|x-y|))dnu(x)+int int_{|x-y|>1}|x-y|^{-4}[tau_{|x-y|}(x-z)-tau_{|x-y|}(y-z)]dnu(z)dnu(x)+int_{|x-y|<=1}|x-y|^{-4}[vt(x)-vt(y)-Gt(y).(x-y)]dnu(x)-Gt(y).Go(y).
(d) Let Nin, Nout be the images of nu restricted to |x-y| <= 1, |x-y| > 1 under x -> |x-y|, P = P_y, p = P/r. Then P(r) <= r^m (r >= 1), P(1+eps) > 1-2eps, and
4 int_0^infty r p'^2dr <= int a^{-4}(a^m-P(a))dNout(a)+int int S(a,b)dNin(a)dNout(b)+(1/2)int int S_o dNout dNout+(1/2)Nout((1,1+eps))^2+eps.

**L8 (radial functional).** Let Nin be a finite measure on (0,1], Nout a measure on [1,infty), finite on bounded sets; n = Nin((0,1]); N(r) = Nin((0,r]) (r < 1), N(r) = n+Nout([1,r]) (r >= 1); P(r) = int_0^r t^{-3}N(t)dt, p = P/r; P(1) = 1 and P(r) <= r^m for r >= 1. Put En = 4 int_0^1 r p'^2dr and
RL = int_{[1,infty)}a^{-4}(a^m-P(a))dNout(a)+int int S dNin dNout+(1/2)int int S_o dNout dNout+(1/2)Nout({1})^2-4 int_0^infty r p'^2dr.
(a) 0 < n <= 1/4, and with z(a) = a^2 int_1^infty S(a,b)(9/16)b^{5/4}db: z is non-decreasing on (0,1], z(a) <= 0.6+0.9a^2, 1 < z(1) < 1.02. (b) RL <= A(n)-3/2-En, A(n) = 1.2+1.5n+(37/16)(1/4-n)(2+n)+1.02(5/8-n)+(53/32)(1/4-n)^2. (c) En >= 3/4; En >= 1.006 if n <= 0.2; En >= 1.641 if n <= 0.15; En >= 2.984 if n <= 0.1. (d) So RL < 0 for all such data. *Consequence (eps -> 0 in L7):* there is no nu != 0 with (i), (H1), (H3).

**L9 (absolute cubic estimate).** Let nu satisfy (i), (ii), (H3), p in R^4, B >= 1: nu(B(p,4)) <= B; |v(x)-v(p)| <= B for x in B(p,3); int_{|x-y|<=1}|x-y|^{-2}dnu(x) <= B for y in B(p,3); int_{|x-y|>1}|x-y|^{-4}|v(x)-v(y)|dnu(x) <= B for y in B(p,2). Then int_{B(p,1)}int_0^infty r k_y(r)dr dnu(y) <= C(B), C(B) depending on B only.

**L10 (point picking).** Let nu != 0 satisfy (i), (ii), (H3). There are q_j in R^4, R_j >= 1, c_j > 0 (j = 2,3,...) such that nu_j(F) = c_j nu(q_j+R_jF) satisfies: nu_j(B(0,1)) = 1; nu_j(B(q,r)) <= 2r^{9/4} if |q| <= j, 1 <= r <= j; nu_j(B(q,r)) <= C_nu(1+log j)r^{9/4} if |q| <= j, r >= j; and, by (F), nu_j(B(q,r)) <= C r^{2+beta} if |q| <= j/2, 0 < r <= 1, j >= j(nu), with C absolute.

**L11 (limit).** A subsequence of nu_j converges weakly to a measure nu' != 0 that satisfies (i), (H1) (with 3-A = 2+beta) and (H3).

**Conclude** Theorem S3 from L1, L8, L10, L11.
