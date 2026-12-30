Curated by Paata Ivanisvili

# N130, constructor B (Theorem B, Theorem C, Corollary D): blind reconstruction

Start time: Wed Dec 30 12:25:51 AM PST 2026.

## Status table (updated 00:28 PT)

| claim | verdict | level | where |
|---|---|---|---|
| Theorem C | PROVED as stated (also with intervals of length 17a, 17b for T, S, for all A_0, B_0 >= 0, and with norm of g at most 1) | 1, with the printed hint | Sections 1-4, Appendix |
| Theorem B, both statements | PROVED as stated (c_* = 1/(16 C_1^2), C_* = 12 C_1) | 1, with the printed hint | Section 5 |
| Corollary D | PROVED as stated | 1 | Section 6 |

No extra hypothesis was needed. Quoted, not proved: the corona theorem for countably many functions with a power bound (see (1.4) in the Appendix). No numerical test was made. The proofs were checked only by their author (one re-reading).

*Read:* only targets/one-sided-distribution-4B/blind_statements_B.md (md5 0c6681933019b9344bb6073394a2c19a), and my own report n130_U_blind_reconstruction.md (md5 049a2c2b7ab398f4d3bd975a79a9221b), whose Lemmas 1-4 are used.
*Note on the hint:* the statements file ends with a printed hint (cut E and Sigma into pieces with |E_i||Sigma_j| <= c, induction over the corners). I read it together with the statements, and the proof follows it.

## Plan

Corner (T,S): the quadrant {x < T, xi < S} of the phase plane. Say that a corner is *clean* if P_{<S}(f 1_{(-inf,T)}) and 1_{(-inf,T)} P_{<S} f are tiny.
1. The two conditions are equivalent up to a power, if T and S are points of small density of E and Sigma ("transfer").
2. If the corners (T',S), (T,S'), (T',S') with T' < T, S' < S are clean, then P_{>S'}(f 1_{(T',inf)}) sees only E cap (T',T) and Sigma cap (S',S). If |E cap (T',T)||Sigma cap (S',S)| <= c, the sparse lemma (Lemma 4 of the
   earlier report) shows that (T,S) is clean, with a loss of a constant factor in M.
3. Cut E into about (ab)^{1/2} pieces and Sigma into about (ab)^{1/2} pieces. The corner (n,m) is reached after n+m = O(1+(ab)^{1/2}) steps, although there are about ab corners. So M' = M exp(-C(1+(ab)^{1/2})).
4. Theorem B: let T, S -> -infinity; then h -> 0, and Jensen's inequality for g at the height 1/|S| gives f = 0.

## 1. Tools

*Conventions.* 1_{<T} is the indicator of (-infinity,T); P_{>S} = I - P_{<S}; eps in (0,1]; C >= 1 is absolute. Lemmas 1-4 and formulas (0.1), (1.2), (1.3) are proved in the Appendix; (1.4) there is the corona theorem, which is quoted and not proved.

**Two symmetries.** (S1) If u(x) = e^{-2 pi i S x} v(x+T), then |u^(xi)| = |v^(xi+S)| and ||P_-(u 1_{R_-})|| = ||P_{<S}(v 1_{<T})||, ||1_{R_-} P_- u|| = ||1_{<T} P_{<S} v||. (S2) If g = conj(v^), then g^ = conj(v), and

  ||P_{<T}(g 1_{<S})|| = ||1_{<T} P_{<S} v||,   ||1_{<S} P_{<T} g|| = ||P_{<S}(v 1_{<T})||,

because (g 1_{<S})^(x) = conj((P_{<S}v)(x)) and g^ 1_{<T} = conj(v 1_{<T}). So every statement has a dual one, in which (v,E,T) and (v^,Sigma,S) are exchanged.

*Good points.* T is *good for E* if |E cap (T-s,T)| <= s/16 for all s > 0. With (S1) and (S2) Lemmas 3 and 4 become the following statements. In all of them ||v|| <= 1, E in (-inf,T), Sigma in (-inf,S), and

  (1.5)  int_{(-inf,T) \ E} |v|^2 <= eps^2,   int_{(-inf,S) \ Sigma} |v^|^2 <= eps^2.

**(L4) sparse.** If T is good for E and |E| <= c_5/b_0, |Sigma| <= b_0 for some b_0 > 0 (c_5 = 1/2400), then ||P_{<S}(v 1_{<T})|| <= C eps^{1/4}.

**(L3) dense in x.** If T is good for E, v = 0 on (-inf,T-w), |Sigma| <= b and log(1/eps) >= 200 w b, then ||P_{<S}(v 1_{<T})|| <= 11 eps^{1/14}.

**(L3*) dense in xi.** If S is good for Sigma, v^ = 0 on (-inf,S-w), |E| <= a and log(1/eps) >= 200 w a, then ||1_{<T} P_{<S} v|| <= 11 eps^{1/14}.

**Lemma 5 (transfer).** Let (1.5) hold.
(i) If T is good for E and ||1_{<T} P_{<S} v|| <= eps, then ||P_{<S}(v 1_{<T})|| <= 6 eps^{7/16}.
(ii) If S is good for Sigma and ||P_{<S}(v 1_{<T})|| <= eps, then ||1_{<T} P_{<S} v|| <= 6 eps^{7/16}.

*Proof.* (ii) is the dual of (i). For (i) let T = S = 0 by (S1). A = P_+ v is in H^2(C_+), ||A|| <= 1, and A = v - P_- v; so ||A||_{L^2(R_- \ E)} <= 2 eps. Lemma 2 with kappa = 2 eps and B = 2 gives
(int_0^inf |A(iy)|^2 dy)^{1/2} <= 4 eps^{7/16} (the proof of Lemma 2 gives the constant 2 instead of 3, and 2 (2 eps)^{7/16} 2^{9/16} = 4 eps^{7/16}). For G in H^2(C_+), ||G|| <= 1, formula (1.3) with k = 1, the
Cauchy-Schwarz inequality and (1.2) give |int_{R_-} A G dx| <= int_0^inf |A(iy) G(iy)| dy <= 4 eps^{7/16}; that is, ||P_-(A 1_{R_-})|| <= 4 eps^{7/16}. Finally P_-(v 1_{R_-}) = P_-(A 1_{R_-}) + P_-(1_{R_-} P_- v). []

## 2. Cutting at good points

**Lemma 6.** Let E in R_-, |E| <= a, a_* > 0 and A_0 >= 0. There are T in [-A_0-17a, -A_0] and -inf = T_0 < T_1 < ... < T_n = T such that T_1,...,T_n are good for E, n <= 1 + 2a/a_*, and for each i = 1,...,n

  (sparse) |E cap (T_{i-1},T_i)| <= a_*,   or   (dense) T_{i-1} > -inf and T_i - T_{i-1} <= 16a.

*Proof.* Let 𝒢 be the set of the good points x <= 0, U = (-inf,0] \ 𝒢, phi(x) = 16|E cap (-inf,x)| - x and phi_*(x) = min_{x' <= x} phi(x'). The function phi is continuous and tends to +inf at -inf, and x in 𝒢 if and only if phi(x) = phi_*(x).
So 𝒢 is closed, and every point where a minimum phi_*(x) is attained lies in 𝒢. Hence to the left of every x in U there is a point of 𝒢, and a component I of U has a left end point alpha > -inf, alpha in 𝒢. On I we have phi_* = phi(alpha) < phi, that
is, 16|E cap (alpha,x)| > x - alpha for x in I. This gives |I| <= 16|E cap I| <= 16a, and |U| <= 16a. So 𝒢 is unbounded from below and meets the interval [-A_0-17a,-A_0] of length 17a; let T be a point of this intersection.

Let T_{i-1} in 𝒢 cup {-inf}, T_{i-1} < T, be defined, and Y = {x in 𝒢 : T_{i-1} < x <= T, |E cap (T_{i-1},x)| <= a_*}. If Y is not empty, let T_i = max Y (it exists, because 𝒢 is closed); this is a sparse step. If Y is empty, then T_{i-1} > -inf, since
|E cap (-inf,x)| -> 0 as x -> -inf and 𝒢 is unbounded from below; and 𝒢 has no points in (T_{i-1},T_{i-1}+s) for some s > 0. So T_{i-1} is the left end point of a component I of U. As T in 𝒢, T_i := sup I <= T, and T_i in 𝒢. This is a dense step:
T_i - T_{i-1} = |I| <= 16a. Moreover |E cap (T_{i-1},T_i)| > a_*, because T_i is not in Y. We stop when T_n = T.

*Number of steps.* Consider two consecutive steps, from T_{i-1} to T_i and from T_i to T_{i+1}. If the first one is dense, then |E cap (T_{i-1},T_i)| > a_*. If it is sparse, then T_{i+1} is a point of 𝒢 in (max Y, T], so
|E cap (T_{i-1},T_{i+1})| > a_*. In both cases E has measure > a_* in (T_{i-1},T_{i+1}). Counting disjoint pairs of steps we get (n-1)/2 <= a/a_*; in particular the process stops. []

The same lemma holds for Sigma (with b, b_*, B_0, S_j, m in place of a, a_*, A_0, T_i, n).

## 3. One corner

Let f, E, Sigma, a, b be as in Theorem C and eps = e^{-M}. For T, S in [-inf,0] put

  e(T,S) = max( ||P_{<S}(f 1_{<T})||, ||1_{<T} P_{<S} f|| ),   e(T,S) = 0 if T = -inf or S = -inf.

By (S2) this quantity is self-dual: for g = conj(f^) one gets the same number at the corner (S,T).

**Proposition 7.** Let -inf <= T' < T <= 0 and -inf <= S' < S <= 0, T good for E, S good for Sigma. Suppose that delta := eps + e(T',S) + e(T,S') + e(T',S') <= 1 and that one of the following conditions holds:

  (A) |E cap (T',T)| <= c_5/b_0 and |Sigma cap (S',S)| <= b_0 for some b_0 > 0;
  (B) T' > -inf, T - T' <= 16a, log(1/delta) >= 3200 ab;
  (C) S' > -inf, S - S' <= 16b, log(1/delta) >= 3200 ab.

Then e(T,S) <= C_3 delta^{1/32}, with an absolute constant C_3 >= 1.

*Proof.* Let u = f 1_{(T',inf)} = f - f 1_{<T'}. Then ||u|| <= 1, u = 0 on (-inf,T'), int_{(-inf,T) \ E}|u|^2 <= eps^2, and since u^ = f^ - (f 1_{<T'})^,

  (3.1)  ||u^||_{L^2((-inf,S) \ Sigma)} <= eps + ||P_{<S}(f 1_{<T'})|| <= eps + e(T',S) <= delta.

*Case (A).* Let v = P_{>S'} u, E_0 = E cap (T',T), Sigma_0 = Sigma cap (S',S). On (-inf,S') we have v^ = 0, and v^ = u^ on (S',S); so ||v^||_{L^2((-inf,S) \ Sigma_0)} <= delta by (3.1). In x-space, u - v = P_{<S'}u = P_{<S'}f - P_{<S'}(f 1_{<T'}), hence

  (3.2)  ||(u-v) 1_{<T}|| <= e(T,S') + e(T',S') <= delta,   ||v||_{L^2((-inf,T) \ E_0)} <= eps + e(T,S') + e(T',S') <= delta.

So v satisfies (1.5) at the corner (T,S) with E_0, Sigma_0 and delta, and T is good for E_0. By (L4), ||P_{<S}(v 1_{<T})|| <= C delta^{1/4}. As f 1_{<T} = f 1_{<T'} + v 1_{<T} + (u-v) 1_{<T}, we get

  (3.3)  ||P_{<S}(f 1_{<T})|| <= e(T',S) + C delta^{1/4} + delta <= (C+2) delta^{1/4}.

Now Lemma 5(ii) for the function f itself, with E, Sigma and min(1,(C+2)delta^{1/4}) in place of eps, gives ||1_{<T} P_{<S} f|| <= C delta^{7/64}; here it is used that S is good for Sigma.

*Case (B).* By (3.1), u satisfies (1.5) with E, Sigma cap (-inf,S) and delta, it vanishes to the left of T - w, w = T-T' <= 16a, and |Sigma| <= b; so (L3) gives ||P_{<S}(u 1_{<T})|| <= 11 delta^{1/14}, and
||P_{<S}(f 1_{<T})|| <= e(T',S) + 11 delta^{1/14} <= 12 delta^{1/14}. By Lemma 5(ii) as in case (A), ||1_{<T} P_{<S} f|| <= 6 (12 delta^{1/14})^{7/16} <= C delta^{1/32}.

*Case (C)* is the dual of case (B). []

## 4. Proof of Theorem C

It holds for all A_0, B_0 >= 0, with T in [-A_0-17a,-A_0] and S in [-B_0-17b,-B_0]. Let r = (ab/c_5)^{1/2}, a_* = a/r, b_* = b/r; so a_* b_* = c_5. Lemma 6 gives points T_0 < ... < T_n = T for E (with a_*, A_0) and S_0 < ... < S_m = S for
Sigma (with b_*, B_0), and

  (4.1)  n <= 1 + 2r,  m <= 1 + 2r.

Let 1 <= i <= n, 1 <= j <= m and (T',T,S',S) = (T_{i-1},T_i,S_{j-1},S_j) in Proposition 7. If steps i and j are both sparse, (A) holds with b_0 = b_*. If step i is dense, (B) holds as soon as log(1/delta) >= 3200ab; if step j is dense, the same is
true for (C). Let L_k = max{ e(T_i,S_j) : i+j <= k, 0 <= i <= n, 0 <= j <= m }, and D_k = eps + 3L_k. If i+j <= 1, then i = 0 or j = 0 and e(T_i,S_j) = 0; so D_1 = eps. If i, j >= 1 and i+j = k, then delta <= D_{k-1}, because the three other corners
have index sums k-1, k-1, k-2. Hence, as long as log(1/D_{k-1}) >= 3200 ab,

  (4.2)  L_k <= max(L_{k-1}, C_3 D_{k-1}^{1/32}),   D_k <= D_{k-1} + 3C_3 D_{k-1}^{1/32} <= 4C_3 D_{k-1}^{1/32}.

With Lambda_k = log(1/D_k) this reads Lambda_1 = M, Lambda_k >= Lambda_{k-1}/32 - log(4C_3), and therefore

  (4.3)  Lambda_k >= 32^{-k} M - 2 log(4C_3)   for 1 <= k <= n+m,

as long as Lambda_j >= 3200ab for all j < k. By (4.1), 32^{n+m} <= exp(C(1+(ab)^{1/2})). If C_1 is large enough, then M >= exp(C_1(1+(ab)^{1/2})) implies 32^{-(n+m)} M >= 4 log(4C_3) + 6400 ab (an exponential of (ab)^{1/2} dominates ab). Then
Lambda_k >= (1/2) 32^{-(n+m)} M >= 3200 ab for all k <= n+m, all steps are possible, and Lambda_{n+m} >= (1/2) 32^{-(n+m)} M >= M exp(-C_1(1+(ab)^{1/2})) = M'. So

  e(T,S) = e(T_n,S_m) <= D_{n+m} <= e^{-M'}.

These are the two estimates of the theorem. []

*The point of the argument:* there are nm = O(1+ab) corners, but the errors are propagated only along paths of length n+m = O(1+(ab)^{1/2}).

**The decomposition.** Let g = P_{>S}(f 1_{(T,inf)}) and h = f - g. Then g^ = 0 on (-inf,S), ||g|| <= 1, and h = P_{<S} f + P_{>S}(f 1_{<T}), so ||h|| <= ||f^ 1_{(-inf,S)}|| + ||f 1_{<T}||. On (-inf,T) we have
g = -P_{<S}(f 1_{(T,inf)}) = -P_{<S} f + P_{<S}(f 1_{<T}); hence ||g 1_{<T}|| <= 2e^{-M'}. []

## 5. Proof of Theorem B

**Proposition 8.** Let f in L^2(R), T_k -> -inf, S_k -> -inf, N_k > 0 with N_k/(|T_k||S_k|) -> infinity, and let g_k in L^2(R) with g_k^ = 0 on (-inf,S_k), ||g_k|| <= 2, ||g_k 1_{<T_k}|| <= 2e^{-N_k} and ||f - g_k|| -> 0. Then f = 0.

*Proof.* Let y_k = 1/|S_k| and G_k(x) = e^{-2 pi i S_k x} g_k(x). Then G_k in H^2(C_+), |G_k| = |g_k| on R, and

  e^{2 pi i S_k x} G_k(x+iy_k) = int m_k(xi) g_k^(xi) e^{2 pi i x xi} dxi,   m_k(xi) = 1_{xi > S_k} e^{-2 pi (xi - S_k)/|S_k|} = 1_{xi > S_k} e^{-2 pi} e^{-2 pi xi/|S_k|}.

Since 0 <= m_k <= 1, m_k -> e^{-2 pi} pointwise and g_k -> f in L^2, these functions converge to e^{-2 pi} f in L^2(R). So for every R >= 1

  (5.1)  int_{-R}^R |G_k(x+iy_k)|^2 dx -> e^{-4 pi} int_{-R}^R |f|^2 dx.

Let k be so large that |T_k| >= 2R and |S_k| >= 1. For |x| <= R the harmonic measure of (-inf,T_k) at x+iy_k is (1/pi) arctan(y_k/(x-T_k)) >= y_k/(2 pi (x-T_k)) >= theta_k := 1/(3 pi |T_k||S_k|), as 0 < x - T_k <= (3/2)|T_k|. Lemma 1 gives
|G_k(x+iy_k)| <= 2 p^{theta_k} rho^{1-theta_k}, where p = P_{x+iy_k}[1_{<T_k}|G_k|] <= (2 pi y_k)^{-1/2} 2e^{-N_k} <= |S_k|^{1/2} e^{-N_k} by the Cauchy-Schwarz inequality, and rho = rho(x) = P_{x+iy_k}[|G_k|], ||rho||_{L^2(R)} <= 2. Hence

  int_{-R}^R |G_k(x+iy_k)|^2 dx <= 4 |S_k|^{theta_k} e^{-2 theta_k N_k} int_{-R}^R (1+rho^2) dx <= 4(2R+4) |S_k|^{theta_k} e^{-2 theta_k N_k} -> 0,

because theta_k log|S_k| -> 0 and theta_k N_k -> infinity. By (5.1) f = 0 on (-R,R) for every R. []

**The second statement of Theorem B.** Let c_* = 1/(16 C_1^2) with the constant C_1 of Theorem C. Let f be not 0; replacing f by f/||f|| changes only M by a constant in A(M) and B(M), so we may assume ||f|| = 1. (A(M), B(M) are finite, since alpha_f(a) -> 0 and
beta_f(b) -> 0 at infinity.) Suppose that the lower limit is < c_*. Then there are M_k -> infinity such that a_k = 1+A(M_k), b_k = 1+B(M_k) satisfy a_k b_k <= c_* log^2 M_k. Since alpha_f(a_k), beta_f(b_k) <= e^{-2M_k} < e^{-2(M_k-1)}, there are E_k, Sigma_k
in R_- with |E_k| <= a_k, |Sigma_k| <= b_k for which the two integrals in Theorem C are at most e^{-2(M_k-1)}. We have

  exp(C_1(1+(a_k b_k)^{1/2})) <= e^{C_1} M_k^{1/4} <= (M_k-1)^{1/2}   for large k.

So Theorem C applies with M = M_k - 1, A_0 = 2000a_k + log M_k, B_0 = 2000b_k + log M_k, and M' >= (M_k-1)^{1/2} =: N_k. Here T_k, S_k -> -inf, and |T_k||S_k| <= (2200a_k + log M_k)(2200b_k + log M_k) <= C log^4 M_k, since a_k, b_k >= 1. So
N_k/(|T_k||S_k|) -> infinity. For the decomposition f = g_k + h_k we have ||h_k|| <= ||f 1_{<T_k}|| + ||f^ 1_{(-inf,S_k)}|| -> 0. Proposition 8 gives f = 0, a contradiction. So the lower limit is >= c_*. []

**The first statement of Theorem B.** Let C_* = 3 c_*^{-1/2} (= 12 C_1). Let f satisfy the hypothesis; there are a_k, b_k -> infinity with exp(exp(C_* (a_k b_k)^{1/2}))(alpha_f(a_k)+beta_f(b_k)) -> 0. Put M_k = (1/2) exp(C_* (a_k b_k)^{1/2}). For large
k we have alpha_f(a_k), beta_f(b_k) <= e^{-2M_k}, that is, A(M_k) <= a_k and B(M_k) <= b_k, and log M_k = C_* (a_k b_k)^{1/2} - log 2 >= (C_*/1.2)(a_k b_k)^{1/2}. So for large k, when a_k, b_k >= 1,

  (1+A(M_k))(1+B(M_k))/log^2 M_k <= 4 a_k b_k * 1.44/(C_*^2 a_k b_k) = 5.76 c_*/9 < c_*.

By the second statement f = 0. []

## 6. Proof of Corollary D

Let f* be the decreasing rearrangement of |f| on R_-. If Phi majorizes |f| in distribution on R_-, then f* <= Phi almost everywhere, and there is E in R_- with |E| <= a and int_{R_- \ E}|f|^2 = int_a^infinity (f*)^2; so alpha_f(a) <= int_a^infinity Phi^2.
Let p > 0. The function e^{eps t^p} has a derivative that tends to infinity (also for p < 1); so e^{eps t^p} >= e^{eps a^p} + (t-a) for t >= a >= a_0, and

  alpha_f(a) <= C int_a^infinity exp(-2e^{eps t^p}) dt <= C exp(-2 e^{eps a^p}) <= exp(-e^{eps a^p})   for large a.

Hence for large M: A(M) <= (eps^{-1} log(2M))^{1/p}, and in the same way B(M) <= (eps^{-1} log(2M))^{1/q}. So (1+A(M))(1+B(M)) <= C' (log M)^{1/p+1/q} = o(log^2 M), because 1/p+1/q < 2, and f = 0 by Theorem B. []

## 7. Remarks

1. *Quoted result.* The only deep quoted theorem is the corona theorem for countably many functions with a bound C delta^{-C} (used once, in Lemma 4). The rest is proved here or in the Appendix.
2. *What was not needed.* A_0 >= 2000a and B_0 >= 2000b are not needed: every A_0, B_0 >= 0 is allowed, and T, S can be found in intervals of length 17a, 17b. In Theorem C one gets ||g|| <= 1.
3. *Relation to Theorem U.* Theorem B contains Theorem U of my earlier report (with (ab)^{1/2} in place of ab), and Corollary D contains Corollary V. The earlier induction is the case m = 1 of the one here (Sigma is not cut).
4. *Limit of the method.* A path from the corner (0,0) to (n,m) with cells |E_i||Sigma_j| <= c has at least about (ab)^{1/2} steps if E and Sigma are spread evenly, and every step costs a constant factor in M. So this argument does not give more
   than exp(exp(C (ab)^{1/2})).

## Appendix. Lemmas 1-4 with proofs

(Copied without changes from Sections 0-3 of my earlier report n130_U_blind_reconstruction.md, md5 049a2c2b7ab398f4d3bd975a79a9221b; only the headings were renumbered.)

### A.0 Notation

P_+ and P_- are the orthogonal projections of L^2(R) to the functions with frequencies in (0,infinity) and in (-infinity,0); so H^2(C_+) = P_+ L^2(R). A function h in H^2(C_+) is extended to C_+ by h(z) = int_0^infinity h^(xi) e^{2 pi i z xi} dxi.
The complex conjugates of the functions in P_- L^2 are the functions of H^2(C_+); hence for every v in L^2(R)

  (0.1)  ||P_- v|| = sup { |int_R v G dx| : G in H^2(C_+), ||G|| <= 1 }.

For z = x+iy in C_+ let P_z(t) = (1/pi) y/((x-t)^2+y^2), P_z[g] = int P_z(t) g(t) dt, omega_z(S) = P_z[1_S] (harmonic measure). C, C_0 >= 1 are absolute constants. All sets E, Sigma may be taken to be Borel sets.

### A.1 Tools

**Lemma 1 (two constants).** Let A in H^2(C_+), S in R measurable, z in C_+, 0 < theta <= omega_z(S). Then |A(z)| <= 2 p^theta (p+r)^{1-theta} with p = P_z[1_S |A|], r = P_z[1_{R \ S}|A|].

*Proof.* Let omega = omega_z(S). If 0 < omega < 1, Jensen's inequality log|A(z)| <= int log|A| P_z dt and the concavity of log on S and on R \ S give |A(z)| <= (p/omega)^omega (r/(1-omega))^{1-omega} <= 2 p^omega r^{1-omega}, since
omega^{-omega}(1-omega)^{-(1-omega)} <= 2. And p^omega r^{1-omega} = p^theta p^{omega-theta} r^{1-omega} <= p^theta (p+r)^{1-theta}. If omega = 1, then |A(z)| <= p. []
The same holds for the lower half-plane.

**Lemma 2 (vertical line at a good point).** Let E in R_- be measurable and |E cap (-s,0)| <= s/16 for all s > 0. Let A in H^2(C_+), ||A|| <= B, and int_{R_- \ E}|A|^2 dx <= kappa^2, kappa <= B. Then

  (1.1)  ( int_0^infinity |A(iy)|^2 dy )^{1/2} <= 3 kappa^{7/16} B^{9/16}.

*Proof.* Let m(s) = |E cap (-s,0)|. Integration by parts gives omega_{iy}(E) = (1/pi) int_0^infinity m(s) 2ys/(y^2+s^2)^2 ds <= (1/(16 pi)) int_0^infinity 2ys^2/(y^2+s^2)^2 ds = (1/(16 pi)) (pi/2) = 1/32. So omega_{iy}(R_- \ E) >= 1/2 - 1/32 > 7/16.
Lemma 1 with S = R_- \ E, theta = 7/16 and Hoelder's inequality give int|A(iy)|^2 dy <= 4 (int p(y)^2 dy)^{7/16} (int (p+r)^2 dy)^{9/16}. For g >= 0 in L^2(R)

  (1.2)  ( int_0^infinity P_{iy}[g]^2 dy )^{1/2} <= ||g|| :

P_{iy}[g] = (1/pi) int_0^infinity (g(yt)+g(-yt)) dt/(1+t^2), and by Minkowski's inequality the norm is at most (1/pi) int_0^infinity t^{-1/2} dt/(1+t^2) (||g 1_{R_+}|| + ||g 1_{R_-}||) = 2^{-1/2}(||g 1_{R_+}|| + ||g 1_{R_-}||) <= ||g||.
Hence int |A(iy)|^2 dy <= 4 kappa^{14/16} B^{18/16}. []

**(1.3) Cauchy's theorem in the quadrant.** Let A, G in H^2(C_+), and let k be bounded and analytic in Q = {Re z < 0, Im z > 0} and continuous on its closure. Then int_{-infinity}^0 k A G dx = -i int_0^infinity k(iy) A(iy) G(iy) dy.
(AG is in H^1(C_+). Use rectangles (-R_j,0) x (eta,T); for fixed T, int dR int_0^T |AG(-R+iy)| dy <= T ||A|| ||G||, so the left sides tend to 0 for suitable R_j -> infinity; |AG(x+iT)| <= C/T; then T -> infinity and eta -> 0. The integral over
iR_+ converges absolutely, by |A(iy)| <= P_{iy}[|A|], the same for G, and (1.2).)

**(1.4) Corona theorem for countably many functions (quoted).** Let F = (F_j)_{j>=1} be a sequence in H^infinity(C_+) with delta^2 <= sum_j |F_j(z)|^2 <= 1 for all z in C_+, 0 < delta <= 1/2. Then there are G_j in
H^infinity(C_+) with sum_j F_j G_j = 1 in C_+ and sup_z (sum_j |G_j(z)|^2)^{1/2} <= C_0 delta^{-3}.
*References:* M. Rosenblum, Integral Equations Operator Theory 3 (1980), 125-137; V. A. Tolokonnikov, Zap. Nauchn. Sem. LOMI 113 (1981), 178-198 (there is an English translation in J. Soviet Math.; its page data were not checked), with the bound
C delta^{-2} (log 1/delta)^{3/2}; A. Uchiyama (preprint 1980), with C delta^{-2} log(1/delta); proofs with this last bound: T. T. Trent, J. Funct. Anal. 189 (2002), 267-282 (Theorems A and B with n = 1, m = infinity);
the statement in this form is (1.1) in S. Treil, B. D. Wick, arXiv:1208.3410. (These are for the disc; use a conformal map.)
We use it for functions with values in 𝓗 = L^2([1,2],dL): if F: C_+ -> 𝓗 is analytic and delta <= ||F(z)|| <= 1, expand F(z) in an orthonormal basis of real functions of 𝓗. We get an analytic G: C_+ -> 𝓗, z -> (g_L(z))_L, with
||G(z)|| <= C_0 delta^{-3} and int_1^2 F_L(z) g_L(z) dL = 1.

### A.2 The dense portion (used as (L3) and (L3*))

**Lemma 3.** Let b > 0, w >= 0, 0 < eps <= 1. Let u in L^2(R), ||u|| <= 1, u = 0 a.e. on (-infinity,-w); let E, Sigma in R_-, |E cap (-s,0)| <= s/16 for all s > 0, |Sigma| <= b, and

  int_{R_- \ E} |u|^2 <= eps^2,  int_{R_- \ Sigma} |u^|^2 <= eps^2.

If log(1/eps) >= 200 w b, then ||P_-(u 1_{R_-})|| <= 11 eps^{1/14}.

*Proof.* The function g(zeta) = int_{-w}^infinity u(x) e^{-2 pi i (x+w) zeta} dx belongs to H^2 of the lower half-plane, and |g| = |u^| on R. Let eta = 2b and B = e^{2 pi w eta} = e^{4 pi w b}. For xi <= 0 the harmonic measure of S = R_- \ Sigma at
xi - i eta is at least 1/2 - b/(pi eta) = 1/2 - 1/(2 pi) > 1/3. Lemma 1 (theta = 1/3), Hoelder's inequality and ||P_eta * h|| <= ||h|| give

  int_{-infinity}^0 |g(xi - i eta)|^2 dxi <= 4 (eps^2)^{1/3} (||g||^2)^{2/3} <= 4 eps^{2/3}.

Let v(x) = e^{-2 pi eta x} u(x). Then v = 0 on (-infinity,-w), ||v|| <= B, and |v^(xi)| = B |g(xi - i eta)|. So ||P_- v|| <= 2B eps^{1/3}. Let V = P_+ v; so ||V|| <= B. On R_- we have |v| <= B|u|; hence
||V||_{L^2(R_- \ E)} <= B eps + 2B eps^{1/3} <= 3B eps^{1/3}. Lemma 2 (with kappa = 3B eps^{1/3} and with 3B in place of B) gives (int_0^infinity |V(iy)|^2 dy)^{1/2} <= 9 B eps^{7/48}.
Let G in H^2(C_+), ||G|| <= 1. On R_- we have u = e^{2 pi eta x} V + e^{2 pi eta x} P_- v, and e^{2 pi eta x} <= 1. By (1.3) with k(z) = e^{2 pi eta z}, |k| <= 1 in Q, and since int_0^infinity |G(iy)|^2 dy <= 1 by (1.2),

  |int_{R_-} u G dx| <= int_0^infinity |V(iy)||G(iy)| dy + ||P_- v|| <= 9B eps^{7/48} + 2B eps^{1/3} <= 11 B eps^{7/48}.

By hypothesis B <= eps^{-4 pi/200} <= eps^{-0.063}, and 7/48 - 0.063 > 1/14. Now use (0.1). []

### A.3 The sparse portion (used as (L4))

**Lemma 4.** There is an absolute constant C such that the following holds. Let b > 0, 0 < eps <= 1, u in L^2(R), ||u|| <= 1; let E, Sigma in R_- be measurable, |E| <= 1/(2400 b), |E cap (-s,0)| <= s/16 for all s > 0,
|Sigma| <= b, and

  (3.1)  int_{R_- \ E} |u|^2 <= eps^2,  int_{R_- \ Sigma} |u^|^2 <= eps^2.

Then ||P_-(u 1_{R_-})|| <= C eps^{1/4}. (No assumption on the number or the position of the pieces of E.)

*Proof.* **(a) Normalization.** The hypotheses and the claim do not change if u(x), E, Sigma are replaced by r^{1/2} u(rx), r^{-1}E, r Sigma. With r = 1/(64b) we may assume |Sigma| <= 1/64 and |E| <= 2/75. Let eps < 1, m = log(1/eps),
gamma = (3/2)|E| <= 1/25 and B = e^{m/31} = eps^{-1/31}. L always denotes a number in [1,2].

**(b) The multiplier (Nazarov).** Let T = R/Z and Sigma_L = {L xi mod 1 : xi in Sigma}; |Sigma_L| <= L|Sigma| <= 1/32. Let q_L(theta) = sum_{k>=0} q_k e^{-2 pi i k theta} be the boundary function of the outer function in the variable
e^{-2 pi i theta} with |q_L| = e^{-m} on Sigma_L and |q_L| = exp(m|Sigma_L|/(1-|Sigma_L|)) on T \ Sigma_L. The mean value of log|q_L| is 0, so we can normalize q_0 = 1. We have |q_L| <= B. (q_k depends on L.) Let T_L be the operator with
(T_L u)^(xi) = q_L(L xi) u^(xi); so ||T_L|| <= B, and since the Fejer means of q_L converge boundedly almost everywhere,

  (3.2)  T_L u = lim_{n -> infinity} sum_{0<=k<n} (1-k/n) q_k u(. - kL)  in L^2(R).

**(c) Approximation by functions of H^2(C_+).** Put Phi_L = P_+ T_L u, r_L = P_- T_L u. By (3.1), ||r_L||^2 <= B^2 eps^2 + e^{-2m} = (B^2+1) eps^2, and ||Phi_L|| <= B. Let

  e_L = R_- cap union_{k>=1} (E + kL),   u_0 = u 1_{R_- \ E},  ||u_0|| <= eps.

If x in R_- \ e_L and k >= 1, then x - kL lies in R_- \ E, so u(x-kL) = u_0(x-kL). Hence by (3.2) T_L u = u + (T_L u_0 - u_0) almost everywhere on R_- \ e_L, and there u - Phi_L = r_L - (T_L u_0 - u_0). So

  (3.3)  ||u - Phi_L||_{L^2(R_- \ e_L)} <= 2(B+1) eps <= 4B eps,   ||u - Phi_L|| <= 1 + B <= 2B.

**(d) Most L are good.** For every x < 0

  (3.4)  |{L in [1,2] : x in e_L}| <= sum_{k>=1} (1/k) |E cap [x-2k,x-k]| = int_E sum_{k: k <= x-s <= 2k} (1/k) ds <= gamma,

because sum_{k>=1, tau/2<=k<=tau} 1/k is 0 for tau < 1, 1 for 1 <= tau < 2, 3/2 for tau = 2 and at most 1/2 + log 2 for tau > 2. Consequently int_1^2 omega_z(e_L) dL <= gamma for all z in C_+.

**(e) Gluing by the corona theorem.** Let O_L be the outer function in C_+ with |O_L| = eps on e_L and |O_L| = 1 on R \ e_L; so |O_L(z)| = exp(-m omega_z(e_L)) <= 1. The map F: z -> (O_L(z))_{1<=L<=2} is analytic with values in
𝓗 = L^2([1,2],dL), and by Jensen's inequality for the probability measure dL

  (3.5)  1 >= ||F(z)||^2 = int_1^2 exp(-2m omega_z(e_L)) dL >= exp(-2m int_1^2 omega_z(e_L) dL) >= e^{-2 m gamma} = eps^{2 gamma}.

By (1.4) with delta = min(1/2, eps^gamma) there is an analytic G: C_+ -> 𝓗, G(z) = (g_L(z))_L, with

  (3.6)  int_1^2 g_L(z) O_L(z) dL = 1,  ||G(z)|| <= C_4 eps^{-3 gamma},  C_4 = 8 C_0.

**(f) The function A.** Put A(z) = int_1^2 g_L(z) O_L(z) Phi_L(z) dL for z in C_+. The 𝓗-valued function W(z) = (O_L(z) Phi_L(z))_L is analytic, and int_R ||W(x+iy)||^2 dx <= int_1^2 ||Phi_L||^2 dL <= B^2 for all y > 0. So A is analytic,
int_R |A(x+iy)|^2 dx <= C_4^2 eps^{-6 gamma} B^2, that is,

  (3.7)  A in H^2(C_+),  ||A|| <= C_4 B eps^{-3 gamma} <= C_4 eps^{-0.153}.

By Fatou's theorem for Hilbert space valued functions G, F and W have strong boundary values almost everywhere (along a sequence y_n -> 0), those of F and W are (O_L(x))_L and (O_L(x)Phi_L(x))_L. Hence for almost every x in R:
int g_L(x) O_L(x) dL = 1, ||G(x)|| <= C_4 eps^{-3 gamma}, and A(x) = int g_L(x) O_L(x) Phi_L(x) dL. Therefore

  u(x) - A(x) = int_1^2 g_L(x) O_L(x) (u(x) - Phi_L(x)) dL   for a.e. x in R_-,

and by the Cauchy-Schwarz inequality |u-A|^2 <= C_4^2 eps^{-6 gamma} int_1^2 |O_L|^2 |u - Phi_L|^2 dL on R_-. By (3.3), and because |O_L| = 1 on R_- \ e_L and |O_L| = eps on e_L,

  int_{R_-} |O_L|^2 |u-Phi_L|^2 dx <= 16 B^2 eps^2 + eps^2 4B^2 = 20 B^2 eps^2.  So

  (3.8)  ||u - A||_{L^2(R_-)} <= 5 C_4 B eps^{1-3 gamma} <= 5 C_4 eps^{0.847}.

(3 gamma + 1/31 <= 0.12 + 0.0323 < 0.153.) This is the main point: *on the whole half-line R_- the function u is a function of H^2(C_+) up to a small error*, although |E| may be spread over infinitely many scales.

**(g) End of the proof.** By (3.1) and (3.8), ||A||_{L^2(R_- \ E)} <= 6 C_4 eps^{0.847}. Lemma 2 with kappa = 6C_4 eps^{0.847} and with 6 C_4 eps^{-0.153} in place of B gives
(int_0^infinity |A(iy)|^2 dy)^{1/2} <= 18 C_4 eps^{0.28}, since 0.847 * 7/16 - 0.153 * 9/16 > 0.28. For G' in H^2(C_+), ||G'|| <= 1, we get from (1.3) with k = 1 and from (1.2)

  |int_{R_-} u G' dx| <= ||u-A||_{L^2(R_-)} + |int_{R_-} A G' dx| <= 5 C_4 eps^{0.847} + int_0^infinity |A(iy) G'(iy)| dy <= 23 C_4 eps^{1/4}.

By (0.1) this is the claim. []

*Measurability.* E and Sigma are Borel sets, so {(x,L): x in e_L} and {(theta,L): theta in Sigma_L} are Borel sets (countable unions); log|q_L| and its conjugate function, hence q_L(theta), T_L u, Phi_L(x) and O_L(z), are jointly measurable.
