Curated by Paata Ivanisvili.

# Blind reconstruction A (levels 1 and 2) — target `cube-poincare-duality`

Status: final. All claims C1-C7 are proved on the ranges stated in the brief (C5 on a larger range). Level 1 (statements only) gave p in [54/29, 2] in all dimensions and p in [4/3, 2] for n <= 6; level 2 (with the statements of the lemmas K1-K4,
without proofs) gave the rest: p in [4/3, 54/29) in all dimensions. Sections 0-8 are level 1, section 9 is level 2.

| Claim | Verdict | Level 1 | Level 2 (needed for) | Where |
|---|---|---|---|---|
| C1 main inequality, p in [4/3, 2], all n, with equality cases | VALID | p in [54/29, 2] (54/29 = 1.8620...) for all n; p in [4/3, 2] for n <= 6 | p in [4/3, 54/29), n > 6 | sections 1, 3, 5; 9.4 |
| C2 constants c_p = T_p = kappa_p = 1 on [4/3, 2] | VALID | p in [54/29, 2] | p in [4/3, 54/29) | sections 3; 9.4 |
| C3 dual form, q in [2, 4], all n, with equality cases | VALID | q in [2, 2.16] for all n; q in [2, 4] for n <= 6 | q in (2.16, 4], n > 6 | sections 1, 2, 5; 9.4 |
| C4 question of N205 | VALID | p in [54/29, 2) (this already answers both forms of the question) | p in [4/3, 54/29) | sections 4; 9.4 |
| C5 Hilbert-space-valued | VALID | on [54/29, 2], a larger interval than claimed | not used | section 3 |
| C6 Gauss space, p in [4/3, 2] | VALID | p in [54/29, 2] | p in [4/3, 54/29) | sections 4; 9.4 |
| C7 small p | VALID | T_p < 1 on [1, 1.1122], lower bound 1.1122 | upper bound 4/3 for the infimum | sections 4; 9.4 |
| C8 literature | consistent with a short search | yes | - | section 6 |
| K1 heat flow inequality | VALID (own exact certificate, all n) | - | yes | 9.1 |
| K2 quartic inequality with equality cases | VALID | - | yes | 9.2 |
| K3 interpolation for real functions | VALID | - | yes | 9.3 |
| K4 deduction of C3, C1, C2, C4, C6 | VALID | - | yes | 9.4 |

## 0. Notation

H is a real or complex Hilbert space; for g: Omega -> H write g = sum_S g^(S) chi_S and ||g||_r = (E|g|^r)^{1/r}. Let D_j u(x) = x_j (partial_j u)(x), so D_j chi_S = chi_{S\j}
if j is in S and D_j chi_S = 0 otherwise; |grad u| = |Du| pointwise, Du = (D_1u, ..., D_nu). P_t = e^{-t Delta}. Put

    Ug = (Eg, D Delta^{-1}(g - Eg)) : Omega -> H + H^n,     |Ug|^2 = |Eg|^2 + |Tg|^2 pointwise.

The *strong dual inequality* is

    (D_q)   E(|Eg|^2 + |Tg|^2)^{q/2} = E|Ug|^q <= E|g|^q .

For q >= 2, (a+b)^{q/2} >= a^{q/2} + b^{q/2}, so (D_q) implies |Eg|^q + E|Tg|^q <= E|g|^q, the inequality of C3.

Split g = g_0 + g_1 + r into the levels 0, 1 and >= 2, with g_1 = sum_j a_j x_j. Then U(g_0 + g_1) = A := (g_0, a_1, ..., a_n) is a *constant* vector, |A|^2 = E|g_0 + g_1|^2. Put
Yg := Ur = (0, D Delta^{-1} r). So Ug = A + Yg. D_j Delta^{-1} r contains only levels >= 1, so E Yg = 0.

## 1. Main theorem of this file

**Theorem 1.** Let q_0 = 2.16. For every n, every Hilbert space H, every g: Omega -> H and every q in [2, q_0], (D_q) holds. If 2 < q <= q_0 and equality holds in (D_q), then |g| is constant and g is affine
(levels 0 and 1 only); for real-valued g this means g = c or g = c x_j.

### Step 1 (three bounds for T and Y)
(a) E|Yg|^2 = sum_{|S|>=2} |g^(S)|^2/|S| <= (1/2) E|r|^2, and ||Tg||_2 <= ||g||_2. (Parseval.)

(b) If |g| <= M pointwise, then |Tg| <= (pi/2) M pointwise. Proof. Let t > 0, s = e^{-t}, and let xi_1, ..., xi_n be independent signs with E xi_j = s, so P_t g(x) = E_xi g(x xi). Then
D_j P_t g(x) = x_j s/(1-s^2) E_xi[(xi_j - s) g(x xi)]: for g = chi_S and j in S the right side is x_j chi_S(x) s/(1-s^2) s^{|S|-1} E[(xi_j - s) xi_j] = s^{|S|} chi_{S\j}(x), and for j not in S both sides are 0.
For b in H^n with |b| <= 1, Cauchy-Schwarz and independence give
|sum_j <D_jP_tg(x), b_j>| <= s/(1-s^2) M E|sum_j x_j (xi_j - s) b_j| <= s/(1-s^2) M (sum_j (1-s^2)|b_j|^2)^{1/2} <= M s (1-s^2)^{-1/2}. Since Delta^{-1}(g - Eg) = int_0^infty (P_t g - Eg) dt,
|Tg| <= M int_0^infty s (1-s^2)^{-1/2} dt = M int_0^1 (1-s^2)^{-1/2} ds = (pi/2) M (dt = ds/s).

(c) ||Tg||_4 <= (pi/2)^{1/2} ||g||_4. (Riesz-Thorin for Hilbert-space-valued L^p spaces between (a) and (b); a real H is first complexified.)

### Step 2 (the excess controls Y in L^4)
Let Exc(g) := E|g|^4 - |A|^4. As E|g|^2 - |A|^2 = E|r|^2 and |g|^4 = |A|^4 + 2|A|^2(|g|^2 - |A|^2) + (|g|^2 - |A|^2)^2,

    Exc(g) = 2|A|^2 E|r|^2 + E(|g|^2 - |A|^2)^2 >= 0.                                     (1)

**Lemma 2.** E|Yg|^4 <= 600 Exc(g).

Proof. If A = 0, then Yg = Tg and Exc(g) = E|g|^4, so (c) gives the constant (pi/2)^2. Otherwise let |A| = 1 by homogeneity. Put b = g 1_{|g|<=2}, s = g 1_{|g|>2}. Where |g| > 2, |g|^2 - 1 >= (3/4)|g|^2, so
E|s|^4 <= (16/9) Exc(g) by (1), and E|s|^2 <= (1/4) E|s|^4 <= (4/9) Exc(g). Y is linear.
*The part Ys.* Ys = (0, D Delta^{-1} s_{>=2}) = (0, D Delta^{-1}(s - Es) - (s^({j}))_j) and |(s^({j}))_j| <= ||s||_2 <= ||s||_4, so ||Ys||_4 <= ((pi/2)^{1/2} + 1)||s||_4 and E|Ys|^4 <= 25.8 (16/9) Exc(g) <= 45.9 Exc(g).
*The part Yb.* By (b), |Yb| <= (pi/2) 2 + ||b||_2 <= pi + 2 pointwise. By (a), E|Yb|^2 <= (1/2)||b_{>=2}||_2^2 <= (1/2)(||r||_2 + ||s||_2)^2 <= ||r||_2^2 + ||s||_2^2 <= (1/2 + 4/9) Exc(g), where 2||r||_2^2 <= Exc(g)
by (1). So E|Yb|^4 <= (pi+2)^2 (17/18) Exc(g) <= 25 Exc(g).
Finally E|Yg|^4 <= 8(E|Yb|^4 + E|Ys|^4) <= 8 (70.9) Exc(g) <= 600 Exc(g). QED

### Step 3 (a damped operator is a contraction on L^4)
Let H be complex. For a complex number w put W_w g := A + w Yg (so W_1 = U).

**Lemma 3.** If |w| = eta <= 0.15, then E|W_w g|^4 <= E|g|^4, with equality only if Exc(g) = 0, that is, only if |g|^2 = |A|^2 is constant.

Proof. |A + wY|^2 = |A|^2 + 2Re<A,wY> + eta^2|Y|^2. Square it and take expectations; the term 4|A|^2 Re<A,wY> has mean 0 because EY = 0. With 4 eta^3 |A||Y|^3 <= 2 eta^2|A|^2|Y|^2 + 2 eta^4|Y|^4,

    E|A + wY|^4 <= |A|^4 + 6 eta^2|A|^2 E|Y|^2 + 4 eta^3|A| E|Y|^3 + eta^4 E|Y|^4 <= |A|^4 + 8 eta^2 |A|^2 E|Y|^2 + 3 eta^4 E|Y|^4
                <= |A|^4 + (2 eta^2 + 1800 eta^4) Exc(g),

by (a) (8|A|^2E|Y|^2 <= 4|A|^2E|r|^2 <= 2 Exc) and Lemma 2. For eta = 0.15, 2 eta^2 + 1800 eta^4 = 0.95625 < 1. If equality holds then Exc(g) = 0, and then |g|^2 = |A|^2 by (1). QED

### Step 4 (room at L^2)
If |w| <= 1.4, then E|W_w g|^2 = |A|^2 + |w|^2 E|Y|^2 <= |A|^2 + 0.98 E|r|^2 <= E|g|^2 (cross term 0 since EY = 0), with equality only if r = 0.

### Step 5 (interpolation with an analytic family)
Let 2 < q <= 2.16 and define theta by 1/q = 1/2 - theta/4. Then theta <= 0.14815. Put beta = 0.15, alpha = beta^{-theta/(1-theta)}, w(z) = alpha^{1-z} beta^z. Then w(theta) = 1, |w(iy)| = alpha, |w(1+iy)| = beta, and alpha <= 0.15^{-0.17392} < 1.4.
Let ||g||_q = 1 and let h: Omega -> H + H^n have ||h||_{q'} = 1. Put g_z = |g|^{q(1/2 - z/4) - 1} g, h_z = |h|^{q'(1/2 + zbar/4) - 1} h (0 where g, h vanish), and

    F(z) = E<W_{w(z)} g_z, h_z>,    0 <= Re z <= 1.

W_{w(z)} is affine in w(z), Omega is finite, so F is a bounded analytic function on the strip, continuous up to the boundary, and F(theta) = E<Ug, h> because q(1/2 - theta/4) = 1 = q'(1/2 + theta/4). On Re z = 0, ||g_z||_2 = ||h_z||_2 = 1;
on Re z = 1, ||g_z||_4 = 1 and ||h_z||_{4/3} = 1. By Steps 3 and 4, |F| <= 1 on both lines, so |F(theta)| <= 1 by the three lines theorem. Taking the supremum over h gives ||Ug||_q <= ||g||_q. For q = 2, (D_2) is Step 4 with w = 1.
A real H is embedded in its complexification.

*Equality.* Let 2 < q <= 2.16 and ||Ug||_q = ||g||_q = 1. Choose h with E<Ug,h> = 1. Then F(theta) = 1, so F = 1 on the closed strip by the maximum principle. At z = 1: 1 = |F(1)| <= ||W_beta g_1||_4 <= ||g_1||_4 = 1, so |g_1| = |g|^{q/4} is constant by
Lemma 3 (g_1 is here g_z at z = 1), hence |g| = 1. At z = 0: ||W_alpha g_z||_2 = ||g_z||_2 for g_z = |g|^{q/2-1} g = g, so g has only levels 0 and 1 by Step 4. If g is real, g = m + sum_j a_j x_j with g^2 constant, so m a_j = 0 and a_i a_j = 0 for i != j: g = c or g = c x_j. QED

## 2. C3 for 2 <= q <= 2.16

(D_q) gives |Eg|^q + E|Tg|^q <= E|g|^q. Equality for 2 < q <= 2.16 forces equality in (D_q), so for real g it forces g = c or g = c x_j; for these functions equality holds.


## 3. C1, C2, C5 for 54/29 <= p <= 2

Let p' = q. For 54/29 <= p <= 2 we have 2 <= q <= 2.16.

**Theorem 4.** Let 54/29 <= p <= 2. For every n, every Hilbert space H and every f: Omega -> H,

    E|f|^p <= E(|Ef|^2 + |grad f|^2)^{p/2} <= |Ef|^p + E|grad f|^p.

If p < 2 and f is real, then E|f|^p = |Ef|^p + E|grad f|^p if and only if f is constant or f = c x_j.

Proof. Let g = |f|^{p-2} f (g = 0 where f = 0), so |g|^q = |f|^p = <f, g>. By Parseval, and since each S != 0 has |S| elements,
E|f|^p = E<f,g> = <Ef,Eg> + sum_{S != 0} sum_{j in S} <f^(S), g^(S)/|S|> = <Ef,Eg> + E sum_j <D_j f, D_j Delta^{-1}(g-Eg)> = E<(Ef, Df), Ug>.
By Cauchy-Schwarz, Hoelder and (D_q),
E|f|^p <= (E(|Ef|^2+|grad f|^2)^{p/2})^{1/p} (E|Ug|^q)^{1/q} <= (E(|Ef|^2+|grad f|^2)^{p/2})^{1/p} (E|f|^p)^{1/q}.
Dividing by (E|f|^p)^{1/q} gives the first inequality; the second is (a+b)^{p/2} <= a^{p/2} + b^{p/2}. If p < 2, f is real, not 0, and equality holds between the ends, then ||Ug||_q = ||g||_q, so g = c or g = c x_j by Theorem 1
(2 < q <= 2.16), and f = |g|^{q-2} g has the same form. Conversely both functions give equality. QED

This proves C5 with p_0 = 54/29 (in particular on [1.9991, 2]), and C1 on [54/29, 2]. *C2 on this range:* C1 gives c_p >= 1; C1 applied to f - Ef gives T_p >= 1; f = x_1 gives c_p <= 1 and T_p <= 1; kappa_p = c_p^{1/p} = 1.
In particular the open problem stated in the paper (is sup_n p_n < 2?) has the answer yes, with p_n <= 54/29 for all n.

## 4. C4, C6, C7

**C4.** For 2 < q <= 4 put N(x) = 1F1(-q/2; 1/2; x^2/2) = sum_k c_k x^{2k}, c_0 = 1, c_{k+1} = c_k (2k-q)/((2k+1)(2k+2)). Then c_1 = -q/2, c_2 = q(q-2)/24 >= 0, and for k >= 2, 0 <= c_{k+1} <= c_k/(2k+1) <= c_k/5. So
N(1) <= 1 - q/2 + (5/4) q(q-2)/24 = (q-2)(5q/96 - 1/2) < 0 < N(0), hence s_q < 1. If kappa_p = 1 for some p in [4/3, 2), then kappa_p != s_{p'} and (1-kappa_p)/(1-s_{p'}) = 0. So C4 holds for every p for which C1 holds; by section 3 it holds
on [54/29, 2) (and by section 9.4 on [4/3, 2)), and this already answers both forms of the question on the N205 sheet (they concern p near 2) in the negative.

**C6** (for every p for which C1 is known). Let phi be as in C6, let M >= 1, let x = (x_{k,i}), k <= N, i <= M, be a point of the cube of dimension NM, X = (M^{-1/2} sum_i x_{k,i})_k and f(x) = phi(X). By Taylor's formula with bounded second derivatives,
partial_{k,i} f(x) = (phi(X) - phi(X - 2M^{-1/2}x_{k,i}e_k))/2 = M^{-1/2} x_{k,i} (partial_k phi)(X) + O(1/M) uniformly in x, so |grad f|^2 = |grad phi(X)|^2 + O(M^{-1/2}) uniformly. phi is Lipschitz, so |phi(X)|^p <= C(1+|X|^2), and E|X|^4 is bounded in M.
So |phi(X)|^p and phi(X) are uniformly integrable, |grad phi(X)|^p is bounded, X converges in law to gamma_N, and C1 for f passes to the limit. QED

**C7.** Theorem C(a) of `paper/poincare-cube-lp/main.tex` (verified; it is the result behind item (iv) of the N205 sheet) gives an *odd* function f_* on the cube of dimension 20001 with E|f_*|^p - E|grad f_*|^p >= 0.00225 for every p in [1, 1.1122].
Odd means f_*(-x) = -f_*(x), so E f_* = 0 and E|f_* - E f_*|^p = E|f_*|^p > E|grad f_*|^p. Hence T_p < 1, and also c_p < 1, on [1, 1.1122]. So every p_1 with c_p = 1 on [p_1, 2] satisfies p_1 > 1.1122, and the infimum of such p_1 is at least 1.1122. Its upper bound is
54/29 by section 3 and 4/3 by section 9.4. (The certificate of that theorem was not recomputed here; the paper records two independent certifications.)

## 5. The full range 4/3 <= p <= 2 at level 1: reduction to one inequality at q = 4 for complex g

(Level 1. Section 9 proves the full range by a different route, which needs only real g. This section is kept for the vector-valued results and for n <= 6.)

    (D_4)   E(|Eg|^2 + |Tg|^2)^2 <= E|g|^4     for all n and all complex-valued g on the cube.

**Proposition 5 (what (D_4) gives).** Assume (D_4). Then (D_q) holds for complex g and all 2 <= q <= 4. Consequently C3 holds for 2 <= q <= 4; C1, C2, C4 and C6 hold for 4/3 <= p <= 2; and the two inequalities of Theorem 4 hold for complex f and 4/3 <= p <= 2.
For 2 < q < 4 (4/3 < p < 2) the equality cases for real functions are exactly the constants and c x_j. (At q = 4 the equality cases must be read off from a proof of (D_4).)

Proof. U is a linear operator with ||U||_{2->2} <= 1 and ||U||_{4->4} <= 1 on complex-valued functions, so ||U||_{q->q} <= 1 for 2 <= q <= 4 by Riesz-Thorin (for C^{n+1}-valued L^q). The consequences follow as in sections 2-4, whose proofs use only (D_q).
*Equality.* Let g be real, 2 < q < 4, ||Ug||_q = ||g||_q = 1, 1/q = 1/2 - theta/4, and let g_z, h_z be as in Step 5 of section 1, F(z) = E<U g_z, h_z>. Then |F| <= 1 on the strip and F(theta) = 1, so F = 1. On Re z = 0 this gives ||U g_{iy}||_2 = ||g_{iy}||_2, so
g_{iy} = sgn(g)|g|^{q/2 - iqy/4} has only the levels 0 and 1, for every real y. For |S| >= 2 the function zeta -> E[sgn(g)|g|^zeta chi_S 1_{g != 0}] is entire (a finite sum of exponentials) and vanishes on the line Re zeta = q/2, so it vanishes identically; hence
g_1 = sgn(g)|g|^{q/4} is affine. At z = 1, ||U g_1||_4 = ||g_1||_4. For an affine real function |U g_1|^2 is the constant E g_1^2, so E g_1^4 = (E g_1^2)^2 and g_1^2 is constant; as in section 1, g_1 = c or c x_j, and so is g. QED

This argument needs (D_4) for *complex* g: the functions g_z are complex, and for l^2-valued targets the complexification of a real operator can have a larger L^q norm when q > 2. (Level 2: Proposition 11 in section 9.3 avoids complex functions, so the real case at q = 4 is enough for C1-C4 and C6.)

**Lemma 6 (certificates).** Let kappa(S,S') = |S cap S'|/(|S||S'|) for S, S' != 0, kappa(0,0) = 1, kappa(0,S) = 0 for S != 0 (0 is the empty set, S+S' the symmetric difference), and G(S,S') = Re<g^(S), g^(S')>. Then for every H

    E|g|^4 - E|Ug|^4 = sum_U sum_{S,T} [1 - kappa(S,S+U) kappa(T,T+U)] G(S,S+U) G(T,T+U).          (2)

Suppose that for a given n there are positive semidefinite kernels R_U (U != 0) and K_V (V != 0) on the subsets of [n] with R_U(S+U,T) = R_U(S,T), K_V(S+V,S') = -K_V(S,S'), K_0 := 0, and
(alpha) R_U(S,T) + (1/2)[K_{S+T}(S,S+U) + K_{S+T+U}(S,S+U)] = 1 - kappa(S,S+U) kappa(T,T+U) for all U != 0, S, T;
(beta) K_{S+T}(S,S) <= 1 - 1/(max(|S|,1) max(|T|,1)) for S != T.
Then E|Ug|^4 <= E|g|^4 for this n and every H.

Proof. The coefficient of chi_U in |g|^2 is sum_S G(S,S+U), and in |Ug|^2 it is sum_S kappa(S,S+U)G(S,S+U); Parseval gives (2). G is positive semidefinite, so is its translate by V, and by the Schur product theorem sum_{S,S'} K_V(S,S')G(S,S')G(S+V,S'+V) >= 0. Also
sum_{S,T} R_U(S,T)G(S,S+U)G(T,T+U) >= 0. Add all these non-negative quantities, write U = S+S', T = S+V in the first ones, and symmetrize in T <-> T+U: by (alpha) the terms with U != 0 add up to the terms of (2) with U != 0, and by (beta) the terms with U = 0 are at most
those of (2) with U = 0, since G(S,S)G(T,T) >= 0. The terms of (2) with U = 0 and S = T are left over, so in fact

    E|g|^4 - E|Ug|^4 >= sum_S (1 - 1/max(|S|,1)^2) |g^(S)|^4.          (3)

QED

*Equality at q = 4 comes for free.* If certificates exist for n and E|Ug|^4 = E|g|^4, then g^(S) = 0 for |S| >= 2 by (3), so |Ug|^2 = |A|^2 = E|g|^2 is constant and E|g|^4 = (E|g|^2)^2, so |g| is constant. For real g this gives g = c or g = c x_j, as in section 1.

**Theorem 7 (small dimensions, exact certificate).** (D_4) holds for every n <= 6 and every Hilbert space H. Consequently, on the cubes of dimension n <= 6: (D_q) holds for complex g and 2 <= q <= 4; C3 holds for 2 <= q <= 4 and C1 for 4/3 <= p <= 2, with exactly the
claimed equality cases (also at q = 4 and p = 4/3); and E|f|^p <= E(|Ef|^2+|grad f|^2)^{p/2} <= |Ef|^p + E|grad f|^p for complex f and 4/3 <= p <= 2.

Proof. The script `code_blind_A/certificate_small_n.py` proves the following finite statement in rational arithmetic. There are positive definite rational matrices such that the kernels K_V and R_U, built from them and from an explicit finite list of feature vectors, satisfy (alpha) and (beta) for all configurations
(S,S',T,T') with S+S' = T+T' that use at most 6 coordinates. The feature vectors are the coefficients of local expressions: with u = Delta^{-1}(g-Eg), u_k = partial_k u, u_jk = partial_j partial_k u, u_jkl, m = Eg, they are antisymmetrized tensors for K_V (for example u_j^u_kl + u_k^u_jl + u_l^u_jk, u_j^u_jk,
(g-m)^u_jk, m^u_jk) and scalar products for R_U (for example <g,g>, sum_j<u_j,u_j>, <u_j,u_k>, <u_j,u_kl>), each multiplied by 1, 1/|S|+1/|T| and 1/(|S||T|). The matrices do not depend on n, U or V. *Why this finite statement suffices for n <= 6:* four subsets of [n] use at most n coordinates,
and the kernels are invariant under permutations of the coordinates: the script checks exactly, for all pairs of subsets and all adjacent transpositions, that the features of each type are transformed by one common signed permutation of their free indices. So up to permutation a configuration is given by the numbers of coordinates of the 7 possible types (in all four sets; in S,S'; T,T'; S,T; S',T'; S,T'; S',T), and the script runs through all of them. K_V, R_U are positive semidefinite (sums of Gram kernels weighted by
positive semidefinite matrices) and have the symmetries required in Lemma 6 because the feature vectors are antisymmetric, respectively symmetric, in the two sets. So Lemma 6 applies for n <= 6. The rest follows from Proposition 5, whose proof works in each fixed dimension, and at q = 4 from (3) and from the proof of Theorem 4. QED

How the script works: `certificate_n5.json` and `certificate_n6.json` contain short decimal approximations of the matrices (for n = 6 with a few more features: u_jk^u_lm, <u_jk,u_lm>, contractions with u_jkl); the n = 6 file covers all n <= 6, the n = 5 file is a second, faster certificate for n <= 5. The approximations are given on the complement of the directions that every certificate must annihilate (for example R_{1} must agree on the pairs (0,{1}), ({2},{1,2}), ({3},{1,3})); the script corrects them by an exact linear solve and then verifies equivariance, all equations (alpha),
all inequalities (beta) and positive definiteness (all leading principal minors) exactly. Output for n = 5: 136 equations, 28 inequalities, 14 matrices, all PASS (about 30 seconds); for n = 6: 287 equations, 43 inequalities, 17 matrices, all PASS (about 4 minutes). With the option `--all` it re-checks (alpha) on all 7-tuples without using symmetries (run for n = 5: all 736 pass).
(An earlier n = 6 attempt with one further multiplier, 1/|S|-1/|T|, was discarded: its features were not permutation-equivariant. The equivariance check was added for this reason, and it rejects that family.)

**Remarks on (D_4).**
(a) For n <= 2 there is a certificate by hand: with u = b_1x_1 + b_2x_2 + c x_1x_2 and g = m + Delta u, E|g|^4 - E|Ug|^4 =
4|c|^2|m|^2 + 12|c|^4 + 4(|b_1|^2|c|^2 - <b_1,c>^2) + 4(|b_2|^2|c|^2 - <b_2,c>^2) + 4(<m,b_1>+2<b_2,c>)^2 + 4(<m,b_2>+2<b_1,c>)^2 + 4(2<m,c>+<b_1,b_2>)^2 (real inner products); checked symbolically in `code_blind_A/exact_n2_identity.py`.
(b) q = 4 is the critical exponent of the vector-valued strong inequality: for H = R^n, (D_q) fails on the n-cube for q > 4 + 2/(n-1). Take a_j = e_j/sqrt(n), l = sum a_jx_j, r = sum_{j<k}(a_j+a_k)x_jx_k, w = -(n-1) sum_k a_k and g = l + eps(w + r). Then |l| = 1,
<l, w+r> = 0 (the level-1 coefficients are <a_k,w> + sum_{j != k}<a_j, a_j+a_k> = 0, the level-3 coefficients vanish), and the eps^2-coefficient of E|Ug|^q - E|g|^q is (q/2)[E|Yr|^2 - E|r|^2 + (q-2)E<A,Yr>^2] with E|r|^2 = n-1, E|Yr|^2 = (n-1)/2,
E<A,Yr>^2 = (n-1)^2/(4n); it is positive if and only if q - 2 > 2n/(n-1), that is, q > 4 + 2/(n-1). So 4/3 is the natural end of this method, and (D_4) has no room in this direction as n -> infinity. (This concerns (D_q) for vector-valued g, not C3 for real g.)

**Status of (D_4) for complex g and all n: not proved here.** At level 1 this was the only missing step for C1-C4 and C6 on [4/3, 54/29); after section 9 it is not needed for them. Precisely: kernels (R_U, K_V) as in Lemma 6 for every n (or any other proof of (D_4) for complex g and n > 6). By (3), the equality cases at q = 4 then follow automatically.

Evidence for all n (floating point, not proof):
- local maximization over g with values in R^k, k <= 3, n <= 5, of (|Eg|^q + E|Tg|^q)/E|g|^q for q = 3, 4, 5 and of E|Ug|^q/E|g|^q for q = 3, 4: the maximum is 1 (`evidence_dual_opt.py` repeats the second one for n <= 4 and q = 2.16, 3, 4);
- the feature family of Theorem 7, enlarged by a few more squares (the tensors u_jk^u_lm, the products <u_jk,u_lm>, and contractions with u_jkl), with unknown matrices that do not depend on n, U, V: the linear system (alpha) saturates (rank 386, 387, 387 for 7, 8, 9 coordinates), so finitely many equations express (alpha) for all n in this family.
With at most 6 coordinates there are strictly feasible points (Theorem 7). With 7 and 8 coordinates I found no feasible point (the best residuals of the equations are about 1e-5 and stop decreasing); with matrices for R_U that may depend on min(|U|,4), 7 coordinates are again numerically strictly feasible (residual 5e-7). So a finite certificate for all n was not found:
it would need more features, a dependence on |U| and |V|, or coefficients that are not rational functions of the sizes, or a separate argument for high levels.
- *A second route for C1.* For real f the function t -> E|grad P_tf|^p - E|P_tf|^p seems to be decreasing, that is, E|f|^{p-2}f Delta f <= E|grad f|^{p-2}<grad f, grad Delta f>, for all p tested in [1.1, 1.9] and n <= 4 (`evidence_heatflow.py`, n <= 3); its value is >= -|Ef|^p at t = 0 if this is true, which is C1.
After adding the null terms E[F(f,|grad f|)Delta f - (1/2) sum_j (F - F o S_j) partial_j f] and a weight mu(f,|grad f|) the inequality becomes pointwise and separates over the coordinates, so it does not depend on n; the resulting linear program was numerically feasible at p = 1.6 and p = 1.5 and infeasible at p = 1.45 and 4/3 in the basis used.

## 6. C8 (literature)

Read, in excerpts: Ivanisvili-Nazarov-Volberg, *Square functions and the Hamming cube: duality* (arXiv:1706.01930v2), Theorem 1.1, the statement about Lemma A.2, and section 3.5.1: c_p >= s_{p'}^p, T_p >= c_p, c_2 = T_2 = 1, and (as quoted on the N207 sheet) the constants c_p, T_p are unknown for p in [1,2). Read in full: the N205, N206 and N207 sheets. Read in part: the paper `paper/poincare-cube-lp/main.tex`
(Theorem B: constant 1 for p in [p_n, 2) with p_n depending on n; Corollary H: Gauss space near p = 2; Problem "is sup_n p_n < 2?" stated as open); Ben-Efraim-Lust-Piquard (abstract and Theorem 1.1). Two web searches (sharp L^p Poincare constant on the cube for 1 < p < 2; works citing arXiv:1706.01930) returned only these works,
the 2026 preprints on p = 1, and a 2025 thesis on vector-valued functions, none of which states C1-C3 or C5. So C8 is CONSISTENT WITH WHAT I FOUND; the search was short, and it does not replace the literature role.
One qualification: for Gauss space near p = 2 the statement is recorded on the N205 sheet, as C8 says; for fixed n the N205 sheet records it with an n-dependent p_n.

## 7. Corrections and remarks on the claims

1. C5 is stated for 1.9991 <= p <= 2. The interval [54/29, 2] is proved here. The statement for complex f on all of [4/3, 2] would follow from (D_4) for complex g; it is proved here only for n <= 6.
2. C7: "lies in [1.1122, 4/3]" uses C1 on [4/3, 2]. Level 1 gives only "at least 1.1122 and at most 54/29"; with level 2 the claim holds as stated.
3. No claim was refuted. No counterexample was found to C1 or C3 in any search: local optimization over all functions for n <= 5 (q = 3, 4, 5, values in R^k, k <= 3), functions of the Hamming weight for n = 10, 30, 100 (`evidence_weight_functions.py`: smallest primal ratio 1.12 at p = 4/3 for n = 100, and 1.065 at p = 1.8; the dual deficit stays positive), which also covers
the Gaussian limit approximately. For perturbations of x_1 the paper (Theorem A) already proves the inequality.
4. C3 is stronger than C1: C1 is the dual inequality tested on gradient fields only (C3 is equivalent to E|a + sum_j partial_j Delta^{-1}v_j|^p <= |a|^p + E|v|^p for all vector fields v).

## 8. Files

Exact (used in proofs): `code_blind_A/check_constants.py` (all numerical inequalities of Theorem 1 and C4, rational arithmetic); `code_blind_A/certificate_small_n.py` with the data files `certificate_n5.json` and `certificate_n6.json` (Theorem 7; needs python-flint; usage `python3 certificate_small_n.py 6`);
`code_blind_A/exact_n2_identity.py` (symbolic). Not part of any proof: `generate_certificate.py` (produces the data files), `evidence_dual_opt.py`, `evidence_heatflow.py`, `evidence_weight_functions.py`.
Theorem 1 and its consequences (sections 1-4) do not use a computer-assisted certificate.

No forbidden file was opened or searched. One accidental sighting: a `git status` run at the end, to check that I had written only my own files, printed the names of untracked folders, among them `paper/cube-poincare-duality/`. I saw only that name and did not open or list the folder.
(The section "Our progress" of the N205 sheet and the paper `paper/poincare-cube-lp/main.tex` were read; both are on the allowed list.)

## 9. Level 2

Input: the file `blind_statements_A2.md` (statements of the lemmas K1-K4 without proofs, and the hint K1' on the format of a certificate). The certificate and all proofs below are my own.

### 9.1 K1 (heat flow inequality)

Notation: g is real, m = Eg, g0 = g - m, u = Delta^{-1} g0, d_k = partial_k, E_k f = f - d_k f (the average of f over x_k), b_k = d_k u (so b = Tg), b_ij = d_i d_j u, b_ijl = d_i d_j d_l u for distinct indices, g_k = d_k g, g_ij = d_i d_j g,
and F(g) = E g^4 - m^4 - E|b|^4.

**Theorem 8 (K1).** For every n and every real g on the n-cube,

    E g^3 Delta g - E |b|^2 <b, Delta b> + 4 F(g)                                                                              (4)
        =   E Q0(g0^2 - |b|^2, 2 m g0)
          + sum_k E Q1( b_k E_k g,  sum_{j != k} b_jk E_k b_j,  g_k E_k g,  m b_k )
          + sum_k E Q2( g_k^2 - b_k^2,  2 b_k (g_k - b_k),  sum_{j != k} b_jk^2 )
          + sum_{i<j} E Q3( b_ij E_i E_j g,  (E_j b_i)(E_i b_j) )  +  (19/2) sum_{i != j} E (b_ij E_i g_j)^2
          + sum_{i<j} E Q4( b_ij^2,  2 b_ij g_ij )
          + 48 sum_{p, {q,r}} E (b_pqr E_p b_qr)^2  +  18 sum_{ {i,j,l} } E sum_{p in {i,j,l}} (z_p - zbar)^2 ,

where p, q, r (and i, j, l) are distinct, z_l = (E_l b_ij)(E_i E_j b_l), zbar = (z_i+z_j+z_l)/3, and Q0-Q4 are the quadratic forms of the matrices

    Q0 = [ 1    9/8 ]     Q1 = [ 3/2   9/2   5/4   1    ]     Q2 = [  1     -7/8    7/4  ]     Q3 = [ 13  5 ]     Q4 = [  24   -5/2 ]
         [ 9/8  5/2 ]          [ 9/2   18    13/2  11/2 ]          [ -7/8    3/2  -19/4  ]          [  5  2 ]          [ -5/2   3/2 ]
                               [ 5/4   13/2  3     5/2  ]          [  7/4  -19/4   24    ]
                               [ 1     11/2  5/2   3    ]

All five matrices are positive definite (leading principal minors: Q0: 1, 79/64; Q1: 3/2, 27/4, 15/8, 105/64; Q2: 1, 47/64, 321/64; Q3: 13, 1; Q4: 24, 119/4). Hence the left side of (4) is >= 0, which is K1.

Proof of (4). Put w_S = max(|S|,1), v_S = g^(S)/|S| for S nonempty and v_0 = m, so g = sum_S w_S v_S chi_S, b_k = sum_{S containing k} v_S chi_S, b_ij = sum_{S containing i,j} v_S chi_S, and so on. Both sides of (4) have the form
sum c(S1,S2,S3,S4) v_{S1}v_{S2}v_{S3}v_{S4} over the quadruples with S1+S2+S3+S4 = 0 (symmetric difference), so (4) holds for all g and n if for every such quadruple the sums of c over the 24 orders of the quadruple agree on both sides. On the left,
c = w_1w_2w_3w_4 |S4| - |S1 cap S2||S3 cap S4||S4| + 4(w_1w_2w_3w_4 - [all four empty] - |S1 cap S2||S3 cap S4|). On the right, every term E(f_1f_2)(f_3f_4) contributes a sum over its index tuple of conditions "which indices lie in which S_i" times a polynomial in the sizes;
for example the entry (1,3) of Q1 contributes sum_k [k in S1\S2][k in S3\S4] w_{S2} |S3| w_{S4}.

*Why finitely many configurations suffice, for all n.* Each coordinate that occurs lies in exactly two or in all four of the sets. So, up to a permutation of the coordinates (under which both sides are invariant), a quadruple is given by the seven numbers N = (n1234, n12, n34, n13, n24, n14, n23) of coordinates of
each type, and n plays no role. Sizes and intersections are linear in N, and the number of tuples of distinct indices with prescribed memberships is a product of falling factorials of the entries of N. So, as long as the four sets are nonempty, both symmetrized coefficients are polynomials in N. Their total degree is at most 5: on the
left it is at most 4 + 1; on the right, for an index tuple of length k and two features of degrees d, d', it is k + d + d' with (k; d, d') <= (0; 2,2) for Q0, (1; 2,2) for Q1 and Q2, (2; 1,1) for Q3, Q4 and the term 19/2, and (3; 0,0) for the last two terms. A polynomial of degree at most 5 that vanishes at all points
N0 + x with x integer, x >= 0, sum x <= 5, is zero. With N0 = (1,0,0,0,0,0,0) all four sets are nonempty, so it is enough to check all N with sum N <= 6. If exactly one set is empty, say S4, only n12, n13, n23 can be nonzero; with N0 = (1,1,0) it is enough to check sum <= 7. If exactly two sets are empty,
the other two are equal and one number a >= 1 remains; a <= 6 is enough. Three empty sets force the fourth to be empty, and that coefficient is 0 on both sides.

The script `code_blind_A/certificate_K1.py` (only integers and fractions, about 10 seconds) does this: CHECK 1 verifies the 1162 configurations with sum N <= 6 (up to the exchange (S1,S2) <-> (S3,S4)) and 128 configurations with empty sets, with explicit sets. CHECK 2 is a second, independent proof: it expands the
symmetrized coefficients as polynomials in symbolic N and finds that the difference is identically 0 in each of the four cases (no, one, two, four empty sets). CHECK 3 evaluates both sides of (4) directly from the definitions for random integer g on cubes with n <= 5. All checks PASS. QED

*Remarks.* (a) The coefficients 3 = Q1[3,3] and 1 = Q2[1,1] are those of the exact formula E g^3 Delta g = sum_k E[3 g_k^2 (E_k g)^2 + g_k^4]. (b) With these functions the identity (4) has a 6-parameter family of solutions (Q0,...,Q4 and the three scalars); the one above was chosen for its small denominators.
It was found by starting from all products with at most three indices and low-degree polynomials in |A|, |B|, |A cap B|, removing the directions that the top-degree part forces to vanish, and then deleting functions that are not needed. The matrices have size at most 4, as in K1'.
(c) The term 4F(g) is used only to give the certificate room. Numerically (local search, n <= 4, evidence only) the left side of (4) without this term also seems to be >= 0. What fails, already for n = 2 with Eg != 0, is the analogous inequality without this term
for the strong form, in which (Eg)^2 + |Tg|^2 replaces |Tg|^2.

### 9.2 K2 (quartic inequality)

**Theorem 9 (K2).** F(g) >= 0 for every n and every real g, with equality if and only if g is constant or g = c x_j.

Proof. Let g_t = P_t g. Delta commutes with d_k, so T g_t = P_t b componentwise, and d/dt F(g_t) = -4 E g_t^3 Delta g_t + 4 E|b_t|^2<b_t, Delta b_t> with b_t = P_t b. By K1 for g_t, d/dt [e^{-16t} F(g_t)] = -4 e^{-16t} [E g_t^3 Delta g_t - E|b_t|^2<b_t,Delta b_t> + 4F(g_t)] <= 0.
As t -> infinity, g_t -> Eg and b_t -> 0, so F(g_t) -> 0. Hence F(g) >= lim e^{-16t}F(g_t) = 0.

*Equality.* If g = c or g = c x_j, then F(g) = 0 (for c x_j, |b| = |c|). Conversely let F(g) = 0. The function e^{-16t}F(g_t) is >= 0, nonincreasing and 0 at t = 0, so it vanishes identically, its derivative at t = 0 is 0, and the left side of (4) is 0. All terms on the right of (4) are >= 0 and the forms are positive definite, so all functions
occurring there vanish. From g0^2 - |b|^2 = 0: 0 = E(g0^2 - |b|^2) = sum_{S != 0} (1 - 1/|S|) g^(S)^2, so g = m + sum_j a_j x_j. From 2 m g0 = 0: m = 0 or g = m. From (E_j b_i)(E_i b_j) = a_i a_j x_i x_j = 0: at most one a_j is nonzero. QED

### 9.3 K3 (interpolation for real functions, constant 1)

Let X, Y be finite sets with positive masses mu, nu, let V be a Euclidean space, and let R be a linear map from the real functions on X to the V-valued functions on Y. For 1 < r < infinity let N_r be the norm of R from L^r(mu) to L^r(nu; V) on *real* functions, and let C = {r in (1, infinity): N_r <= 1}.
(If a general finite measure space has points of mass 0, they can be deleted: a function carried by such points has L^2 norm 0, so its image is 0 almost everywhere.)

**Lemma 10.** If r, s are in C, r' = r/(r-1) and q := 1 + s/r', then q is in C. If moreover ||Rg||_q = ||g||_q for some real g != 0, then ||Rg||_s = ||g||_s for the same g.

Proof. Let M = N_q; we may assume M > 0. By compactness there is a real g with ||g||_q = 1 and ||Rg||_q = M; put y = Rg. For real h the function tau -> int |R(g+tau h)|^q dnu - M^q int |g+tau h|^q dmu is <= 0, vanishes at tau = 0, and is differentiable since q > 1. So its derivative at 0 vanishes:
    int |y|^{q-2} <y, Rh> dnu = M^q int |g|^{q-2} g h dmu     for all real h.
Take h = sgn(g)|g|^{(q-1)(r'-1)}. Since (q-1)r' = s and (r'-1)r = r', the right side is M^q int|g|^s dmu, and ||h||_r^r = int|g|^s dmu. By Hoelder, r in C and s in C, the left side is at most
    (int |y|^{(q-1)r'} dnu)^{1/r'} ||Rh||_r <= (int |Rg|^s dnu)^{1/r'} (int|g|^s dmu)^{1/r} <= (int|g|^s dmu)^{1/r' + 1/r} = int|g|^s dmu .
As int|g|^s dmu > 0, M^q <= 1. If M = 1 and g is any real function with ||Rg||_q = ||g||_q (normalized to 1), then g is such a maximizer and all inequalities in this chain are equalities, so int|Rg|^s dnu = int|g|^s dmu. QED

**Proposition 11 (K3).** If 2 and 4 are in C, then [2, 4] is contained in C.

Proof. N_r is a continuous function of r, because it is the maximum over the compact unit sphere of a ratio that is continuous in (r, g). So C is closed in (1, infinity). If some point of [2,4] is not in C, let (alpha, beta) be the component of [2,4] \ C that contains it; then alpha, beta are in C. Apply Lemma 10 with r = alpha, s = beta:
q = 1 + beta(1 - 1/alpha) is in C. But q - alpha = (beta - alpha)(1 - 1/alpha) > 0 and beta - q = (beta - alpha)/alpha > 0, so q lies in (alpha, beta), a contradiction. QED

(For example (r,s) = (2,4) gives q = 3 and (r,s) = (4,2) gives q = 5/2. The argument is in the spirit of M. Riesz's original proof of his convexity theorem; no complex functions occur.)

### 9.4 K4 (deduction of C3, C1, C2, C4, C6 on the whole range)

**C3 for 2 <= q <= 4.** Let Y be the disjoint union of a point (mass 1) and the cube, X the cube, and Rg = ((Eg, 0, ..., 0) at the point; Tg on the cube), with values in R^n. R is linear and ||Rg||_q^q = |Eg|^q + E|Tg|^q. For q = 2, ||Rg||_2^2 = (Eg)^2 + sum_{S != 0} g^(S)^2/|S| <= E g^2; for q = 4, ||Rg||_4 <= ||g||_4 is K2. By Proposition 11,
|Eg|^q + E|Tg|^q <= E|g|^q for all real g and 2 <= q <= 4.

*Equality for 2 < q <= 4.* For q = 4 this is K2. Let 2 < q < 4 and ||Rg||_q = ||g||_q, g != 0. By Proposition 11, [2,4] is contained in C, so Lemma 10 applies to all r, s in [2,4]. If q >= 3, choose r with r' = 4/(q-1), which lies in (4/3, 2], so r is in [2, 4), and s = (q-1)r' = 4: we get ||Rg||_4 = ||g||_4, that is F(g) = 0, and g = c or
g = c x_j by K2. If q < 3, take r = 2: s = 2(q-1) is in (2, 4), and ||Rg||_s = ||g||_s; here s - 2 = 2(q - 2). After finitely many such steps the exponent lies in [3, 4), and the first case applies. Conversely, constants and c x_j give equality. So C3 holds as stated.

**C1 for 4/3 <= p <= 2.** Let f be real, q = p' in [2, 4], g = |f|^{p-2}f. As in the proof of Theorem 4, E|f|^p = E fg = Ef Eg + E<grad f, Tg>. Hoelder's inequality on the space Y gives
E|f|^p <= (|Ef|^p + E|grad f|^p)^{1/p} (|Eg|^q + E|Tg|^q)^{1/q} <= (|Ef|^p + E|grad f|^p)^{1/p} (E|g|^q)^{1/q} = (|Ef|^p + E|grad f|^p)^{1/p} (E|f|^p)^{1/q}, that is, E|f|^p - |Ef|^p <= E|grad f|^p. If p < 2 and equality holds with f != 0, then |Eg|^q + E|Tg|^q = E|g|^q with 2 < q <= 4, so g = c or g = c x_j, and
f = |g|^{q-2}g has the same form. Conversely these functions give equality. So C1 holds as stated.

**C2, C4, C6, C7.** Given C1 on [4/3, 2], C2 follows as in section 3 (c_p, T_p >= 1 by C1 for f and for f - Ef, and x_1 gives <= 1), C4 as in section 4 (s_{p'} < 1 was proved there for 2 < p' <= 4), and C6 as in section 4 (central limit theorem) for every p in [4/3, 2]. In C7 the upper bound 4/3 for the infimum of the p_1 is now proved.

### 9.5 Comparison with level 1, and disclosure

- The gap of level 1 was the case of all n at q = 4. Two ideas close it: the heat flow with the additional term 4F(g), which gives the certificate strict room and polynomial features, and Lemma 10, which removes the need for complex functions. The inequality (D_4) for complex g and n > 6 stays unproved here; it is not used.
- Not proved here: C5 below p = 54/29 (not claimed in the brief).
- The certificate of Theorem 8 does not use the constructor's one, which I have not seen; from the brief I used the statement of K1 and the hint K1'.
- Reading restrictions: the constructor's report, code and audit were not opened. One accidental sighting: at the start of level 2 a listing of the scratch folder `/tmp/work` showed names of files that I had not created (written by other processes on the same machine). I opened none of them and worked in a new folder.

Files for level 2: `code_blind_A/certificate_K1.py` (exact, self-contained; needs only the standard library and sympy for CHECK 2).
