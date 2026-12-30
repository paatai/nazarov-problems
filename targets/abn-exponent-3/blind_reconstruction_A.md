Curated by Paata Ivanisvili

# N131, third round, constructor A: blind reconstruction

Start time: Wed Dec 30 12:51:32 AM PST 2026 (skeleton saved: Wed Dec 30 01:02:07 AM PST 2026).

## Status table

| claim | verdict | level | where |
|---|---|---|---|
| Theorem 1 | PROVED (stronger: Sigma' need not be enlarged) | 1 | Section 1 |
| Corollaries 2, 3 | PROVED, from Theorem 1 and the quoted facts (R), (O), (M2) | 1 | Section 2 |
| Theorem 4 | PROVED as stated | 1 | Section 3 |
| Theorem 5 (i), (ii), (iii) | PROVED as stated; (iii) uses (R) | 1 | Section 5 |
| Proposition 6, with max u_S <= |S|/2 | PROVED as stated | 1 | Section 4 |

No extra hypothesis was needed. The proofs were checked only by their author.

*Read:* only blind_inputs/n131_A3_blind_statements.md (md5 e4dec697e65ac73091f0c96242ee09f9).

## Plan

1. *Theorem 1.* Convolve F with a product of difference operators that vanish to the order n = (small constant) T at the centres of the R_j; the step h is random. The R_j-part is killed, S is enlarged by nqh, and the rest survives, unless F lives
   near the centres, where (N) gives a large lower bound.
2. *Theorem 4.* There is a rational B(x) = x + c - sum c_k/(x-p_k), c_k > 0, with B^{-1}(J) = S. It preserves Lebesgue measure and maps the upper half-plane into itself. The transfer operator g(y) = sum_{B(x)=y} f(x)/B'(x) maps L^2(S) to L^2(J),
   keeps the integral and does not increase any of the high-frequency energies.
3. *Theorem 5.* Compactness of the shapes: small components are removed by Theorem 1, far clusters decouple (new lemma, local polynomial approximation), fixed shapes depend continuously on their end points (Remez inequality).
4. *Proposition 6.* Sigma an interval: maximum principle in the slit plane, averaged over a small enlargement of S. S an interval: Theorem 4. The bound max u_S <= |S|/2 follows from u_S <= u_J o B.

## 1. Theorem 1

I prove more: **delta(S,Sigma) >= C^{-1} e^{-eps T} delta(S^#,Sigma')**, without the enlargement of Sigma'. This implies the claim, because Sigma' is a subset of Sigma' + [0,eps|Sigma'|] and delta decreases when a set grows.

*Normalization and constants.* By dilation let |S| = 1; so T = |Sigma'|, |R_j| <= rho T, and S^# = S + [-eps/M,0]. S^# is a union of at most M intervals, and |S^#| <= 1 + eps. Let c_j be the centre of R_j. With c_0, C_0 from (N) put

  eta = eps^2/(24 C_0 M q^2),  K = C_0 + 1,  rho = min(1/q, M q eta e^{-K/eta}/(2^{q-1} pi eps)),  T_* = max(1/eta, log(128/c_0^2)).

If T <= T_*, then |Sigma| <= (1+q rho)T <= 2T_* and (N) gives delta(S,Sigma) >= c_0 e^{-2C_0 T_*}, which is enough, since delta(.,.) <= 1. Let T > T_*, and n = ceil(eta T), h_0 = eps/(Mqn). So eta T <= n <= 2 eta T.

*The operators.* For h in [h_0/2,h_0] let nu = nu_h be the convolution of the measures (delta_0 - e(-c_j h) delta_{-h})^{*n}, j = 1,...,q. It is supported in [-qnh,0], a subset of [-eps/M,0], its total variation is at most 2^{qn}, and

  (1.1)  nu^(xi) = prod_j (1 - e(h(xi-c_j)))^n.

Let F in PW_Sigma, ||F|| = 1, int_{R \ S}|F|^2 = delta := delta(S,Sigma), and G = F * nu. If x is not in S^# and y in supp nu, then x-y is not in S. So by Minkowski's inequality

  (1.2)  ||G||_{L^2(R \ S^#)} <= 2^{qn} delta^{1/2}.

*On R_j:* |xi-c_j| <= rho T/2, hence |nu^(xi)| <= 2^{(q-1)n} (pi h_0 rho T)^n <= (2^{q-1} pi rho eps/(Mq eta))^n <= e^{-Kn/eta} <= e^{-KT}, as h_0 T = eps T/(Mqn) <= eps/(Mq eta).

*Near the centres.* Let Z be the union of the intervals {|xi-c_j| < 1/h_0}; |Z| <= 2q/h_0 = 2Mq^2 n/eps. By the choice of eta

  (1.3)  C_0|Z| + 4nq <= (4 C_0 M q^2/eps + 8q) eta T <= (1/2) eps T.

Let mu >= 0, mu^2 = int_{R \ Z}|F^|^2.

*Case 1: mu <= (1/4)(c_0 e^{-C_0|Z|})^{1/2}.* Let F_Z be the part of F with frequencies in Z; ||F_Z||^2 = 1-mu^2 >= 15/16. By (N) for (S,Z), delta^{1/2} >= ||F_Z||_{L^2(R \ S)} - mu >= ((15/16)^{1/2} - 1/4)(c_0 e^{-C_0|Z|})^{1/2} >= (1/2)(c_0 e^{-C_0|Z|})^{1/2}.
So delta >= (c_0/4) e^{-eps T/2}, and the claim holds.

*Case 2: mu > (1/4)(c_0 e^{-C_0|Z|})^{1/2}. The choice of h.* Let h be uniformly distributed in [h_0/2,h_0]. If xi is not in Z, then |xi-c_j| h_0 >= 1 for all j, and v = h|xi-c_j| is uniformly distributed in an interval V of length >= 1/2. With
k_0 = int_0^1 log^-|2 sin pi v| dv <= 2 int_0^{1/6} log(1/(6v)) dv = 1/3 (because sin pi v >= 3v on [0,1/6]) we get E log|1-e(h(xi-c_j))| = |V|^{-1} int_V log|2 sin pi v| dv >= -k_0 ceil(|V|)/|V| >= -2k_0 >= -1. So
E log|nu_h^(xi)|^2 >= -2nq for xi not in Z, and there is an h with

  mu^{-2} int_{R \ Z} log|nu^|^2 |F^|^2 dxi >= -2nq,   hence   ||G||^2 >= int_{R \ Z} |nu^|^2 |F^|^2 >= mu^2 e^{-2nq} >= (c_0/16) e^{-L},  L := C_0|Z| + 2nq,

by Jensen's inequality for the probability measure mu^{-2}|F^|^2 dxi on R \ Z.

*Removal of the R_j.* Let G' be the orthogonal projection of G to PW_{Sigma'}. G - G' has its frequencies in the union of the R_j, so ||G-G'|| <= e^{-KT}. As L <= T/2 and T > T_* >= log(128/c_0^2), K = C_0+1, we have

  (1.4)  e^{-2KT} <= (c_0^2/128) e^{-L-2C_0T} <= (c_0/32) e^{-L}.

So ||G'||^2 = ||G||^2 - ||G-G'||^2 >= (c_0/32) e^{-L}, and with (1.2)

  (c_0/32) e^{-L} delta(S^#,Sigma') <= int_{R \ S^#}|G'|^2 <= 2 * 4^{qn} delta + 2e^{-2KT}.

By (N), delta(S^#,Sigma') >= c_0 e^{-C_0(1+eps)T} >= c_0 e^{-2C_0T}; so by (1.4) the last term is at most half of the left side. Therefore, using L + qn log 4 <= C_0|Z| + 4nq and (1.3),

  delta >= (c_0/128) e^{-L} 4^{-qn} delta(S^#,Sigma') >= (c_0/128) e^{-eps T/2} delta(S^#,Sigma'). []

*Remarks.* The positions of the R_j, S and Sigma' play no role. S may be any measurable set, if S^# = S + [-(eps/M)|S|,0] has finite measure; the hypothesis on S is only used for |S^#| <= (1+eps)|S|.
The dual form (roles of S and Sigma exchanged, delta(S,Sigma) = delta(Sigma,-S)) is used below: small components of S can be removed at the cost of an enlargement of Sigma.

## 2. Corollaries 2 and 3

Let eps' = eps'(eps) in (0,1] be so small that (pi+eps')(1+eps')^2 + eps'(1+eps') + eps' <= pi + eps. Let m = q+1 (Corollary 2) or m = q+2 (Corollary 3), let Q, C_R be the constants of (R) for m and eps', and let rho be the constant of Theorem 1 for
q, M = Q and eps'. Put Sigma' = I, resp. Sigma' = I_1 cup I_2, b = |I|, resp. b = |I_1|, and Sigma_1 = Sigma' cup R_1 cup ... cup R_q. Then |R_j| <= rho b <= rho|Sigma'|, and Sigma_1 is contained in m intervals of length <= b. Let S be measurable,
0 < |S| < infinity. By monotonicity and (R)

  delta(S,Sigma) >= delta(S,Sigma_1) >= C_R^{-1} e^{-eps' b|S|} delta(S*,Sigma_1),   S* a union of at most Q intervals, |S*| <= (1+eps')|S|.

(If |S*| = 0, the last delta is 1 and nothing is left to prove.) By Theorem 1 in the form of Section 1, delta(S*,Sigma_1) >= C^{-1} e^{-eps'|S*||Sigma'|} delta((S*)^#,Sigma') with |(S*)^#| <= (1+eps')^2|S|. For Corollary 2, (O) gives

  delta((S*)^#,I) >= c(eps') exp(-(pi+eps')(1+eps')^2 |S||I|).

For Corollary 3 we use (M2) for the two intervals I_1, I_2 of the same length (if they overlap, I_1 cup I_2 is an interval of length <= |I_1|+|I_2| and (O) applies); |Sigma'| <= |I_1|+|I_2|. In both cases the exponents add up to at most
(pi+eps)|S||I|, resp. (pi+eps)|S|(|I_1|+|I_2|), and C(S,Sigma) <= 2/delta(S,Sigma). The constants depend only on q and eps. []

(With Theorem 1 as stated on the sheet one uses Sigma' + [0,eps'|Sigma'|], which is again an interval, resp. a union of two intervals of equal length.)

The roles of S and Sigma can be exchanged, since P_S P_Sigma and P_Sigma P_{-S} have the same norm up to the unitary equivalence given by the Fourier transform.

## 3. Theorem 4

**Lemma A (a measure preserving map).** Let S be the union of the disjoint intervals [a_i,b_i], a_1 < b_1 < a_2 < ... < b_m, and l = |S|. There is a rational function

  (3.1)  B(z) = z + c - sum_{k=1}^{m-1} c_k/(z-p_k),  c real, c_k > 0, p_k in R \ S,

such that for real x (not a pole) B(x) lies in [0,l] if and only if x in S. B maps the upper half-plane C_+ into itself. For every y in R the equation B(x) = y has m simple real solutions x_1(y),...,x_m(y), and sum_i 1/B'(x_i(y)) = 1. Consequently
int_R u(B(x)) dx = int_R u(y) dy for u in L^1(R).

*Proof.* Let R(z) = prod_i (z-a_i)/(z-b_i) = 1 + sum_i r_i/(z-b_i). In r_i = prod_j (b_i-a_j)/prod_{j != i}(b_i-b_j) numerator and denominator have m-i negative factors each; so r_i > 0, and Im R < 0 in C_+. Put B = l R/(R-1) = l (1 + 1/(R-1)). Then
Im B > 0 in C_+. Since sum r_i = lim z(R(z)-1) = sum (b_i-a_i) = l, we have B(z) = z + O(1) at infinity. A rational function that is real on R and maps C_+ into itself has only simple real poles, with negative residues; this gives (3.1). For real x,
B(x) in [0,l] means -1 <= 1/(R(x)-1) <= 0, that is, R(x) <= 0 or R(x) = infinity, and this is true exactly for x in S. (At a pole of B we have R = 1; so p_k is not in S.)
B(x) = y is a polynomial equation of degree m. It has no solution in C_+ or in its complex conjugate, so all m solutions are real. They are simple, because B' = 1 + sum c_k/(x-p_k)^2 > 0. The sum of the solutions is y - c + sum p_k (coefficient of
x^{m-1} in (x+c-y) prod (x-p_k) - ...); differentiation in y gives sum 1/B'(x_i(y)) = 1. The last claim follows by the substitution y = B(x) on the m intervals between the poles. []

**Lemma B.** For f in L^2(R) let (Lf)(y) = sum_i f(x_i(y))/B'(x_i(y)). Then L is a contraction of L^2(R), it maps L^2(S) into L^2([0,l]), int Lf = int f for f in L^2(S), and for all alpha, beta >= 0

  (3.2)  int_beta^infinity |(Lf)^|^2 <= int_beta^infinity |f^|^2,   int_{-infinity}^{-alpha} |(Lf)^|^2 <= int_{-infinity}^{-alpha} |f^|^2.

*Proof.* By Lemma A the map u -> u o B is an isometry of L^2(R), and the substitution y = B(x) gives <f, u o B> = <Lf, u>; so L is its adjoint, a contraction. If y is not in [0,l], then no x_i(y) lies in S; so Lf = 0 there for f in L^2(S). With u = 1 the
substitution gives int Lf = int f for f in L^1(R).
*Composition keeps high frequencies high.* Let beta >= 0, and let h in L^2(R) have its spectrum in [beta,infinity); so h(x) = e(beta x) h_0(x) with h_0 in H^2(C_+). We claim that the spectrum of h o B lies in [beta,infinity), too. By (3.1)

  h o B = e(beta x) * e(beta c) prod_k e(-beta c_k/(x-p_k)) * (h_0 o B).

Each function e(-beta c_k/(z-p_k)) is analytic in C_+ and has modulus exp(-2 pi beta c_k Im z/|z-p_k|^2) <= 1 there. For u bounded and continuous on R the function P[u](B(z)) (P = Poisson extension) is bounded and harmonic in C_+ with the boundary
values u o B; so P[u] o B = P[u o B], and by density and the isometry this holds for all u in L^2(R). For u = h_0 the left side is analytic; so h_0 o B is in H^2(C_+). A bounded analytic function times H^2(C_+) is in H^2(C_+), and the claim follows.
If the spectrum of h lies in (-infinity,-alpha], apply this to the complex conjugate; as B is real on R, the spectrum of h o B lies in (-infinity,-alpha].

*Proof of (3.2).* Let Q_beta be the projection to the frequencies in [beta,infinity). For h in Q_beta L^2, ||h|| <= 1, we have |<Lf,h>| = |<f,h o B>| = |<Q_beta f, h o B>| <= ||Q_beta f||. So ||Q_beta Lf|| <= ||Q_beta f||. The other half is the same. []

**Proof of Theorem 4.** We may assume that the closed components of S are disjoint and that J = [0,l], l = |S|, since a translation of J does not change |g^|. Let f in L^2(S) and g = Lf in L^2(J). Then g^(0) = int g = int f = f^(0). For s > 0 the set
{xi > 0 : rho(xi) > s} is an interval (beta_s,infinity) or [beta_s,infinity) (or empty), because rho is nondecreasing on (0,infinity), and {xi < 0 : rho(xi) > s} is a left half-line. So by (3.2), integrated over s,

  int |g^|^2 rho = int_0^infinity ( int_{rho > s} |g^|^2 ) ds <= int_0^infinity ( int_{rho > s} |f^|^2 ) ds = int |f^|^2 rho,

also if rho takes the value infinity. Hence |f^(0)|^2 = |g^(0)|^2 <= K int |g^|^2 rho <= K int |f^|^2 rho. [] (rho is the weight that the sheet calls "varrho".)

*Remark.* The map f -> Lf does not depend on rho. It shows more: for all intervals I containing 0, int_{R \ I}|(Lf)^|^2 <= int_{R \ I}|f^|^2.

## 4. Proposition 6

*Notation.* D_S = C \ (R \ S). (MP) is the extended maximum principle: a subharmonic function in D_S that is bounded above and has boundary values <= 0 at all finite boundary points is <= 0, since the point infinity has harmonic measure 0 (the boundary is
not polar). If S is a subset of S', then u_S <= u_{S'} in D_S, by (MP) for u_S - u_{S'}, which is bounded near infinity. For an interval J of length l with centre x_0, u_J(z) = Re (l^2/4 - (z-x_0)^2)^{1/2}; so max u_J = l/2.

**(a) max u_S <= |S|/2.** Let B be as in Lemma A, J = [0,|S|]. B maps D_S into D_J. So v = u_J o B is positive and harmonic in D_S, and v(z) = |Im B(z)| + O(1) = |Im z| + O(1) at infinity; so u_S - v is bounded above near infinity. At every point of R \ S, also at the poles p_k, the upper
limit of u_S - v is <= 0, because u_S tends to 0 there and v >= 0. By (MP), u_S <= u_J o B; in particular u_S <= |S|/2 on S.

**(b) Harmonic measure near the end points.** Let g_0 <= 1 be a lower bound for the gaps of S, 0 < eta_0 <= g_0/8, eta in [eta_0,2eta_0], S_eta = S + (-eta,eta), and let p_x^eta(s) ds be the harmonic measure of D_{S_eta} at x in S. Then

  (4.1)  p_x^eta(s) <= C(S) (eta_0 dist(s,S_eta))^{-1/2}   for x in S, s in R \ S_eta.

Let k be the component of R \ S_eta that contains s. By monotonicity in the domain, p_x^eta(s) is at most the density for the complement of k. If k = [beta,infinity) and x < beta, this density is (1/pi)(beta-x)^{1/2}(s-x)^{-1}(s-beta)^{-1/2} <=
((beta-x)(s-beta))^{-1/2}, and beta-x >= eta_0. If k = [beta,gamma] and x < beta, it is

  (1/pi) ((beta-x)(gamma-x))^{1/2} / ( (s-x) ((s-beta)(gamma-s))^{1/2} ).

Here gamma-beta >= g_0/2 and eta_0 <= beta-x <= diam S + 1. If s is nearer to beta, then (gamma-x)/(gamma-s) <= C(S) and s-x >= beta-x; so the density is at most C(S)((beta-x)(s-beta))^{-1/2}. If s is nearer to gamma, then s-x >= (gamma-x)/2,
s-beta >= g_0/4, and it is at most C(S)(gamma-s)^{-1/2}. The other cases follow by reflection. This proves (4.1).

**(c) Continuity.** u_{S_eta} <= u_S + C(S) eta^{1/2} on S for 0 < eta <= g_0/8. By (MP) in D_S, u_{S_eta} - u_S is at most the maximum of u_{S_eta} over S_eta \ S. Let s = beta-d in S_eta \ S, d <= eta, where beta is an end point of a component of
R \ S_eta. In the disc |z-beta| < r = g_0/4 the function u_{S_eta} vanishes on the slit [beta,beta+r), and u_{S_eta} <= C(S), by comparison with an interval that contains S_{1}. The harmonic measure of the circle in the slit disc at beta-d is
(4/pi) arctan((d/r)^{1/2}). So u_{S_eta}(s) <= C(S) eta^{1/2}.

**(d) Sigma is an interval.** Let l = |Sigma|, F in PW_{t Sigma}, t >= 1. A modulation does not change |F| on R; so let Sigma = [-l/2,l/2]. Then F is entire and |F(z)| <= C_F e^{pi t l |Im z|}. For eta in [eta_0,2eta_0] the function
log|F| - pi t l u_{S_eta} is subharmonic and bounded above in D_{S_eta}, and its boundary values on R \ S_eta are at most log|F|. So for x in S

  log|F(x)| <= pi t l u_{S_eta}(x) + int_{R \ S_eta} log|F(s)| p_x^eta(s) ds,   hence   |F(x)|^2 <= e^{2 pi t l u_{S_eta}(x)} int_{R \ S_eta} |F(s)|^2 p_x^eta(s) ds

by Jensen's inequality. As u_{S_eta} <= u_{S_{2 eta_0}}, we may average over eta in [eta_0,2eta_0]. For fixed s in R \ S we have dist(s,S_eta) = dist(s,S) - eta if s is not in S_eta; so by (4.1)

  (1/eta_0) int_{eta_0}^{2eta_0} p_x^eta(s) 1_{s not in S_eta} deta <= C(S) eta_0^{-3/2} int_{eta_0}^{2eta_0} (dist(s,S)-eta)_+^{-1/2} deta <= 2C(S)/eta_0,

and |F(x)|^2 <= (2C(S)/eta_0) exp(2 pi t l u_{S_{2 eta_0}}(x)) int_{R \ S} |F|^2. By (c) we can choose eta_0 = eta_0(S,l,eps) with 2 pi l (u_{S_{2 eta_0}} - u_S) <= eps on S. So

  (4.2)  |F(x)|^2 <= C(S,l,eps) exp(2 pi t l u_S(x) + eps t) int_{R \ S} |F|^2   for t >= 1, x in S, F in PW_{t Sigma}, Sigma an interval of length l.

**(e) S is an interval, Sigma a finite union of intervals.** Let l = |Sigma|, x in S, F in PW_{t Sigma}, and let f(xi) = F^(-xi) e(-x xi). Then f in L^2(-t Sigma) and f^(y) = int F^(xi') e(xi'(x+y)) dxi' = F(x+y). Let the weight be 1 on R \ (S-x) and 0
on S-x. Since S-x is an interval that contains 0, the weight is nondecreasing on (0,infinity) and nonincreasing on (-infinity,0), and int |f^|^2 (weight) = int_{R \ S}|F|^2. For an interval J of length tl the hypothesis of Theorem 4 holds with
K = C(S,l,eps) exp(2 pi t l u_S(x) + eps t): this is (4.2) for an interval in place of Sigma. Theorem 4 for the finite union -t Sigma, which has the measure tl, gives

  |F(x)|^2 = |f^(0)|^2 <= K int_{R \ S}|F|^2 .   This proves Proposition 6. []

*Remark.* In case (e) the constant depends only on S, |Sigma| and eps, not on the number or the position of the components of Sigma; in case (d) it depends on S, |Sigma| and eps.

## 5. Theorem 5

X^{(r)} := X + [-r,r]. We use delta(S,t Sigma) = min{ int_{R \ t Sigma}|f^|^2 : f in L^2(S), ||f|| = 1 } and the duality delta(S,t Sigma) = delta(Sigma,-tS).

**5.1. Three facts on polynomials.** Let V be an interval and p a polynomial of degree <= n.
(P1) sup_V |p|^2 <= ((n+1)^2/|V|) int_V |p|^2.
(P2) Let V' be a subinterval of V with |V'| = (1-th)|V|, 0 < th <= 1/2. By Chebyshev's inequality sup_V|p| <= T_n((1+th)/(1-th)) sup_{V'}|p| <= e^{7n th^{1/2}} sup_{V'}|p|. With (P1): int_V|p|^2 <= 2(n+1)^2 e^{14 n th^{1/2}} int_{V'}|p|^2.
     If V' is the middle half of V, then sup_V|p| <= T_n(2) sup_{V'}|p| <= 4^n sup_{V'}|p|, and for n >= 1, int_V|p|^2 <= 2 * 64^n int_{V'}|p|^2.
(P3) *Separated clusters.* Let n, P >= 1, let p_1,...,p_P be polynomials of degree <= n-1, and |x_i-x_j| >= D for i != j. If D|V| >= C_P n, C_P = 23552 P, then

  sum_i int_V |p_i|^2 <= 4 * 64^n int_V |sum_i e(-x_i xi) p_i(xi)|^2 dxi .

*Proof of (P3).* Let V', V'' be the middle half and the middle three quarters of V. Convolving the indicator of the middle interval of length 5|V|/8 with n uniform probability densities on intervals of length |V|/(8n) we get psi with 0 <= psi <= 1, psi = 1 on
V', supp psi in V'', |psi^{(j)}| <= (16n/|V|)^j for j <= n. Let r = p_i conj(p_j), of degree <= 2n. In the disc |z-x_V| <= |V|/2 around the centre of V we have |r| <= (1+2^{1/2})^{2n} sup_V|r| <= 6^n sup_V|r| (Bernstein-Walsh); so by Cauchy's
estimates |r^{(j)}| <= j! (8/|V|)^j 6^n sup_V|r| on V''. We integrate by parts n times:

  |int psi r e(-(x_i-x_j)xi) dxi| <= (2 pi D)^{-n} int_{V''} |(psi r)^{(n)}| <= |V| (2 pi D)^{-n} (24n/|V|)^n 6^n sup_V|r| <= n^2 (23n/(D|V|))^n (int_V|p_i|^2)^{1/2} (int_V|p_j|^2)^{1/2},

with (P1) for the degree n-1. By the last statement of (P2), int psi|p_i|^2 >= (1/2) 64^{-n} int_V|p_i|^2. So int_V |sum e(-x_i xi)p_i|^2 >= int psi |sum ...|^2 >= ( (1/2)64^{-n} - P n^2 (23n/(D|V|))^n ) sum_i int_V|p_i|^2, and the second term is at
most P n^2 (1024 P)^{-n} <= 64^{-n} n^2 16^{-n} <= (1/4) 64^{-n}. []

**5.2. Lemma D (far clusters decouple).** For all M, N, A >= 1 and eps in (0,1] there are D_0, C with the following property. Let S = S^(1) cup ... cup S^(P), P <= M, 0 < |S^(i)|, |S| <= 2, where S^(i) lies in an interval of length A with centre x_i, and
|x_i-x_j| >= D_0 for i != j. Let Sigma be a union of at most N intervals, 0 < |Sigma| <= 2. Then for t >= 1

  delta(S,t Sigma) >= C^{-1} e^{-eps t} min_i delta(S^(i), t Sigma^{(eps)}).

*Proof.* Constants: C_7 = 4C_0(1+N), so that delta(S^(i),t Sigma^{(eps)}) >= c_0 e^{-C_7 t} by (N), since |Sigma^{(eps)}| <= 2+2N; K = C_7+1; eta = eps/10, n = ceil(eta t), so 64^n <= 64 e^{eps t/2}; th = min(eps, (eta/(5A)) e^{-K/eta});
D_0 = 2C_M/th with C_M from (P3). Then D_0 th t >= 2C_M t >= C_M n.

Let f in L^2(S), ||f|| = 1, F = f^, int_{R \ t Sigma}|F|^2 = delta := delta(S,t Sigma). Let phi_i(x) = (f 1_{S^(i)})(x+x_i), supported in [-A/2,A/2], P_i = phi_i^, F_i = (f 1_{S^(i)})^ = e(-x_i xi) P_i(xi); so F = sum F_i and sum ||phi_i||^2 = 1.
Let V_l = [l th t, (l+1) th t) with centre xi_l, l in Z, and let p_{i,l} be the Taylor polynomial of P_i of degree n-1 at xi_l, e_{i,l} = P_i - p_{i,l} on V_l.

*Taylor remainders.* If H is the Fourier transform of phi in L^2([-A/2,A/2]), then sum_l |H(xi_l)|^2 <= (A + 1/(th t)) ||phi||^2: divide [-A/2,A/2] into ceil(A th t) pieces of length <= 1/(th t), use Parseval's identity for each piece and the
Cauchy-Schwarz inequality. For P_i^{(k)}, the transform of (-2 pi i x)^k phi_i, this gives (sum_l |P_i^{(k)}(xi_l)|^2)^{1/2} <= (A+1/(th t))^{1/2} (pi A)^k ||phi_i||. With k! >= (k/e)^k,

  (sum_l sup_{V_l}|e_{i,l}|^2)^{1/2} <= sum_{k>=n} ((th t/2)^k/k!) (A+1/(th t))^{1/2} (pi A)^k ||phi_i|| <= 2 (A+1/(th t))^{1/2} (e pi A th t/(2n))^n ||phi_i|| <= 2 (A+1/(th t))^{1/2} e^{-Kt} ||phi_i||,

because e pi A th t/(2n) <= 4.28 A th/eta <= e^{-K/eta} <= 1/2 (and K n/eta >= Kt). So sum_l int_{V_l}|e_{i,l}|^2 <= 4(A+1) t e^{-2Kt}||phi_i||^2 (as th <= 1 <= t).

*Conclusion.* Let l be such that V_l is not contained in t Sigma^{(eps)}. Then V_l does not meet t Sigma, because th t <= eps t. By (P3) on V = V_l,

  sum_i int_{V_l}|F_i|^2 <= 2 sum_i int_{V_l} (|p_{i,l}|^2+|e_{i,l}|^2) <= 8*64^n int_{V_l} |F - sum_i e(-x_i xi)e_{i,l}|^2 + 2 sum_i int_{V_l}|e_{i,l}|^2 <= 16*64^n int_{V_l}|F|^2 + 18M 64^n sum_i int_{V_l}|e_{i,l}|^2.

Summing over these l and using the definition of delta(S^(i),.) for f 1_{S^(i)}, we get with d := min_i delta(S^(i),t Sigma^{(eps)})

  d <= sum_i int_{R \ t Sigma^{(eps)}} |F_i|^2 <= 16*64^n delta + 72M(A+1) 64^n t e^{-2Kt}.

Since d >= c_0 e^{-C_7t} and 2K = 2C_7+2, the last term is at most d/2 for t >= t_0(M,N,A,eps). So delta >= d/(32*64^n) >= 2^{-11} e^{-eps t/2} d for t >= t_0. For 1 <= t <= t_0 use delta >= c_0 e^{-4C_0 t_0}. []

**5.3. Lemma E (continuity in the shape).** Let S, Sigma be nonempty finite unions of compact intervals of positive length. For every eps in (0,1] there are zeta in (0,1) and C with

  delta(S^{(zeta)}, t Sigma^{(zeta)}) >= C^{-1} e^{-eps t} delta(S,t Sigma)   for t >= 1.

*Proof.* *Step 1.* Let H >= 1 and let Sigma_1 be a set of positive measure in an interval of length 2H. Let S have m components, let g_0 <= 1 be a lower bound for its gaps, and r = g_0/2. I claim that there are C', C'' >= 1, which depend only on S and
H, such that

  (5.1)  delta(S,t Sigma_1) <= C' t^2 e^{C'' zeta^{1/2} t} delta(S^{(zeta)},t Sigma_1)   for 0 < zeta <= r/2, t >= 1.

Let F in PW_{t Sigma_1}, ||F|| = 1, int_{R \ S^{(zeta)}}|F|^2 = delta_1 := delta(S^{(zeta)},t Sigma_1). By (N), delta_1 >= c_0 e^{-C_8 t} with C_8 = C_0(|S|+2m)2H. Let beta be a right end point of a component of S, V = [beta,beta+r],
V' = [beta+zeta,beta+r]. Then V' does not meet S^{(zeta)} except at its end point, because g_0 - zeta >= r. After a modulation F has its spectrum in [-tH,tH], and |F^{(k)}| <= (2 pi t H)^k (2tH)^{1/2}. Let n = ceil(K_2 t) with K_2 = max(24H, C_8+1), and let p be the
Taylor polynomial of F of degree n-1 at the centre of V. As e pi t H r/n <= 1/e, the remainder e = F - p satisfies |e| <= sum_{k>=n} (pi t H r)^k (2tH)^{1/2}/k! <= 2(2tH)^{1/2} e^{-K_2 t} on V. By (P2) with th = zeta/r <= 1/2

  int_beta^{beta+zeta}|F|^2 <= 2 int_V|p|^2 + 2 int_V|e|^2 <= 8(n+1)^2 e^{14n(zeta/r)^{1/2}} ( int_{V'}|F|^2 + 2 int_V|e|^2 ) <= 8(n+1)^2 e^{14n(zeta/r)^{1/2}} ( delta_1 + 16 tH e^{-2K_2 t} ).

Since 2K_2 >= C_8 + K_2 and t e^{-K_2 t} <= 1, the last bracket is at most C(H) delta_1. The same holds at the left end points. Adding these 2m estimates to int_{R \ S^{(zeta)}}|F|^2 = delta_1, we get int_{R \ S}|F|^2 <= C' t^2 e^{C'' zeta^{1/2}t} delta_1,
which is (5.1).

*Step 2.* We apply (5.1) to Sigma_1 = Sigma^{(zeta)}, with 2H = diam Sigma + 2: delta(S,t Sigma^{(zeta)}) <= C' t^2 e^{C'' zeta^{1/2} t} delta(S^{(zeta)},t Sigma^{(zeta)}). By duality, delta(S,t Sigma) = delta(Sigma,-tS), (5.1) for the pair (Sigma,-S)
gives delta(S,t Sigma) <= C'_1 t^2 e^{C''_1 zeta^{1/2} t} delta(S,t Sigma^{(zeta)}). The constants do not depend on zeta. Choose zeta with (C''+C''_1) zeta^{1/2} <= eps/2 and use t^4 <= C(eps) e^{eps t/2}. []

**5.4. Lemma F (compactness of the shapes).** Let S_k, Sigma_k be unions of at most M, resp. N intervals, |S_k| = |Sigma_k| = 1, t_k -> infinity. After passing to a subsequence there is a finite set 𝒫 of pairs (S_*,Sigma_*) of finite unions of
compact intervals of positive length, with at most M, resp. N components and |S_*|, |Sigma_*| <= 1, such that for every eps in (0,1] there are C and k_0 with

  delta(S_k,t_k Sigma_k) >= C^{-1} e^{-eps t_k} min_{(S_*,Sigma_*) in 𝒫} delta(S_*,t_k Sigma_*)   for k >= k_0.

*Proof.* *The pairs.* Pass to a subsequence such that the number of components of S_k is constant and the length of the i-th component converges for every i. The component is *big* if the limit is positive, otherwise *small*. The limits have the sum 1, so
there are big components. Pass to a further subsequence such that the gaps between consecutive big components converge in [0,infinity]. A cluster is a maximal set of consecutive big components with finite limits of the gaps between them. A cluster converges,
after translations that depend on k, to a finite union S_* of compact intervals (components with the limit gap 0 are united), with at most M components and |S_*| <= 1. The distances between different clusters tend to infinity. We do the same for Sigma_k. 𝒫 is the
set of all pairs (limit of a cluster of S_k, limit of a cluster of Sigma_k). Let S_k^b be the union of the big components of S_k, S_k^c, c = 1,2,..., its clusters; similarly Sigma_k^b, Sigma_k^{c'}.

*The estimate.* Let eps be given. By Lemma E there are zeta in (0,1), C with delta(S_*^{(zeta)},t Sigma_*^{(zeta)}) >= C^{-1} e^{-eps t/2} delta(S_*,t Sigma_*) for all pairs in 𝒫 and t >= 1. Let s = min(zeta/4, eps/16, 1/(4(M+N))). Let rho_2 be the number rho of Theorem 1
for (q,M,eps) replaced by (M,N,s), and s_1 = min(s, M rho_2/4). Below k is large, and C depends only on M, N, eps and 𝒫.

(1) *Small components of Sigma_k.* Their lengths tend to 0 and |Sigma_k^b| -> 1. By Theorem 1 with the parameter s_1, applied to S_k, Sigma' = t_k Sigma_k^b and the small components of t_k Sigma_k,

  delta(S_k,t_k Sigma_k) >= C^{-1} e^{-s_1 t_k} delta(S_k + [-s_1/M,0], t_k Sigma_k^b).

(2) *Small components of S_k.* S_k + [-s_1/M,0] is the union of S_k^b + [-s_1/M,0] and of at most M intervals of length <= 2s_1/M <= rho_2/2 (enlarged small components). Since |S_k^b| >= 1/2, these intervals can be removed by the dual form of
Theorem 1 with the parameter s, in which -(S_k^b + [-s_1/M,0]) plays the role of Sigma' and t_k Sigma_k^b (at most N components) the role of S. The measure of the first set is at most 1+s_1 <= 2, and |t_k Sigma_k^b| <= t_k; so with (1)

  delta(S_k,t_k Sigma_k) >= C^{-1} e^{-(s_1+2s)t_k} delta( (S_k^b)^{(s)}, t_k (Sigma_k^b)^{(s)} ).
(If there are no small components, (1) and (2) hold by monotonicity.)

(3) *Far clusters.* The sets (S_k^c)^{(s)} lie in intervals of a fixed length A, and their distances tend to infinity; the measures of (S_k^b)^{(s)} and (Sigma_k^b)^{(2s)} are at most 1+4(M+N)s <= 2. Lemma D with the parameter s, and then its dual
form for the clusters of Sigma_k, give

  delta((S_k^b)^{(s)}, t_k(Sigma_k^b)^{(s)}) >= C^{-1} e^{-s t_k} min_c delta((S_k^c)^{(s)}, t_k(Sigma_k^b)^{(2s)}) >= C^{-1} e^{-2s t_k} min_{c,c'} delta((S_k^c)^{(2s)}, t_k(Sigma_k^{c'})^{(2s)}).

(4) *Limits.* For large k, after translations, S_k^c is contained in S_*^{(s)} and Sigma_k^{c'} in Sigma_*^{(s)} for the corresponding limits. As 3s <= zeta, monotonicity and the choice of zeta give

  delta(S_k,t_k Sigma_k) >= C^{-1} e^{-5s t_k} min_𝒫 delta(S_*^{(zeta)},t_k Sigma_*^{(zeta)}) >= C^{-1} e^{-(5 eps/16 + eps/2) t_k} min_𝒫 delta(S_*,t_k Sigma_*). []

**5.5. Proof of Theorem 5.** *Preliminaries.* By (N), kappa(S,Sigma) <= C_0|S||Sigma| < infinity. If |S|, |Sigma| > 0, then S = |S| S_0, Sigma = |Sigma| Sigma_0 with |S_0| = |Sigma_0| = 1, and delta(S,t Sigma) = delta(S_0, t|S||Sigma| Sigma_0); so

  (5.2)  kappa(S,Sigma) = |S||Sigma| kappa(S_0,Sigma_0) <= |S||Sigma| kappa_{M,N}.

Moreover kappa_{M,N} > 0: for S = Sigma = [-1/2,1/2] and t = 2n, the function F(x) = (sin(2 pi x)/(2 pi x))^n lies in PW_{t Sigma}, |F(x)| <= (2 pi |x|)^{-n} for |x| >= 1/2, and |F| >= 1/2 on an interval of length c n^{-1/2}. So
delta(S,2n Sigma) <= C n^{1/2} pi^{-2n}, and kappa(S,Sigma) >= log pi.

*(ii)* By dilation we may assume |S| = |Sigma| = 1 and consider delta(S,t Sigma), t > 0 (t is the product of the measures). Suppose that (ii) fails for some eps in (0,1]. Then for every k there are S_k, Sigma_k with |S_k| = |Sigma_k| = 1, at most M, N
components, and t_k > 0 with delta(S_k,t_k Sigma_k) < k^{-1} e^{-(kappa_{M,N}+eps)t_k}. By (N) the left side is at least c_0 e^{-C_0 t_k}; so t_k -> infinity. Take the subsequence and the set 𝒫 of Lemma F. For each of the finitely many pairs in 𝒫,
(5.2) gives kappa(S_*,Sigma_*) <= kappa_{M,N}, hence delta(S_*,t Sigma_*) >= e^{-(kappa_{M,N}+eps/3)t} for all large t. Lemma F with eps/3 gives delta(S_k,t_k Sigma_k) >= C^{-1} e^{-(kappa_{M,N}+2eps/3)t_k} for large k. This is a contradiction, since
t_k -> infinity. []

*(i)* Let kappa(S_k,Sigma_k) -> kappa_{M,N}, |S_k| = |Sigma_k| = 1, at most M, N components. By the definition of the upper limit there are t_k >= k with t_k^{-1} log(1/delta(S_k,t_k Sigma_k)) >= kappa(S_k,Sigma_k) - 1/k. By Lemma F, for a subsequence and
every eps in (0,1],

  kappa(S_k,Sigma_k) - 1/k <= eps + t_k^{-1} log C(eps) + max_𝒫 t_k^{-1} log(1/delta(S_*,t_k Sigma_*))   for large k.

Let k -> infinity: kappa_{M,N} <= eps + max_𝒫 kappa(S_*,Sigma_*). Since 𝒫 is finite and does not depend on eps, there is a pair in 𝒫 with kappa_{M,N} <= kappa(S_*,Sigma_*) <= |S_*||Sigma_*| kappa_{M,N}, by (5.2). As kappa_{M,N} > 0 and
|S_*|, |Sigma_*| <= 1, both measures are 1, and the supremum is attained at (S_*,Sigma_*). []

*(iii)* Let kappa_{M,N} = pi for all M. Let Sigma have at most N components, S be measurable, 0 < |S| < infinity, and eps' in (0,1] with (pi+eps')(1+eps') + eps' <= pi + eps. By (R) with m = N and b = |Sigma| there is a union S* of at most Q = Q(N,eps')
intervals, |S*| <= (1+eps')|S|, with delta(S,Sigma) >= C^{-1} e^{-eps'|S||Sigma|} delta(S*,Sigma). (If |S*| = 0, the last delta is 1.) By (ii) for (Q,N), delta(S*,Sigma) >= C^{-1} e^{-(pi+eps')(1+eps')|S||Sigma|}. So
C(S,Sigma) <= 2/delta(S,Sigma) <= C(N,eps) e^{(pi+eps)|S||Sigma|}. []

## 6. Remarks

1. *Quoted facts.* Used without proof: (N) (Theorem 1, Lemmas D, E, Theorem 5), (O) and (M2) (Corollaries 2, 3), (R) (Corollaries 2, 3, Theorem 5(iii)). (TN) is not used; Chebyshev's and Bernstein-Walsh's inequalities for polynomials suffice. Theorem 4 and
   Proposition 6 use none of these facts. The existence of u_S is taken from the statement.
2. *Stronger than the sheet.* In Theorem 1 the set Sigma' need not be enlarged. In Theorem 4 one linear map L, independent of the weight, works for all weights at once. In Proposition 6 (S an interval) the constant depends only on S, |Sigma| and eps.
3. *The case that stays open.* If S and Sigma both have gaps, the proof of Proposition 6 stops: the maximum principle uses only the convex hull of Sigma, and Lemma B needs an interval on the side of the weight.
4. *Numerical test* (evidence only, `n131_A3_blind_code/check_thm4.py`): for 400 random S (2 to 4 components) and random weights sum w_j 1_{R \ I_j} the ratio of the best constants K_S/K_J was always below 1; the inequality for the energies off an interval
   I containing 0 held in 3000 random cases. The other claims were not tested numerically.
