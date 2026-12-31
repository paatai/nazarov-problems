Curated by Paata Ivanisvili

# Blind reconstruction, N131, uniformity statements (Constructor B)

| claim | verdict | level |
|---|---|---|
| R | PROVED | 1 |
| U7 | PROVED (stronger: factor 1, R = 8, C = log 2) | 1 |
| U10 | PROVED (both parts; the example for every c <= 1/2) | 1 |
| U12 | PROVED | 1 |
| U9 | PROVED | 1 |
| U13 | PROVED (given (FC), via U4) | 1 |
| U14 | PROVED (first part unconditional; exponent pi given (FC)) | 1 |
| U1 | PROVED | 1 |
| U2 | PROVED | 1 |
| U3 | PROVED (i.e. the asserted refutation is correct) | 1 |
| U4 | PROVED (given (FC)) | 1 |
| U8 | PROVED (given (FC); R absolute, without the term eps T) | 1 |

Input: blind_inputs/n131_U.md (md5 e66a69a5b37da46a6555eea635ae676b). Report begun: 30 December 2026, 15:25 Pacific. Not opened: n131_U_audit_version, targets/abn-exponent-2/B, targets/abn-exponent-5, briefs/N131_X2_BRIEF.md, all hostile audits of N131. Black boxes used: (N), (TN), (NT); (Z) is not needed. My earlier reports on N131 (BOUND, D2) supplied ideas (glued functions, the mass inequality), but no result from them is used. Order of the text: R, U7, U9, U10, U12, cleaning lemma, U4, U13, U1, U2, U3, U8, U14.

Notation: E(S,Sigma) = log(1/delta(S,Sigma)); norms are L^2 norms; C, c are constants that may change; A, A_0 absolute.

## Claim R — PROVED

By scaling h = 1. Let M_1 < .. < M_m be all the intervals L_i, J_i in their order, F = f^, F_i = transform of f1_{M_i}, F = sum F_i, ||F||_{R minus Sigma^#} = ep. N >= 1 (N = 0 is trivial). E[u](z) = Poisson extension of u to both half planes, z = x+i eta.
**R1 (localisation).** Let 0 < r_0 <= 1/10, H(y) = (sin(pi r_0y)/(pi r_0y))^2: spectrum in [-r_0,r_0], H(0) = 1, 0 <= H <= 1, int H^2 <= 1/r_0. For x in R put N(x)^2 = int_{R minus Sigma^#}|F(y)H(y-x)|^2dy, int N^2dx <= ep^2/r_0. G := F H(.-x)/N(x) = sum G_i, where G_i = F_iH(.-x)/N(x) is the transform of an L^2 function on M_i' = M_i+[-r_0,r_0], G_i(x) = F_i(x)/N(x), int_{R minus Sigma^#}|G|^2 <= 1. The M_i' have lengths l_i <= b_1 := b+2r_0 (<= b'+2r_0 for the J's) and distances >= g := 1-2r_0 >= 4/5.
**R2 (constants).** rho := A_1 log(m+1)/g, A_1 >= 2 absolute; La := (m+1)^{A_3}, A_3 = 2pi A_1+4. mu(x) := log^+(max_i|G_i(x)|/La): continuous, compact support. D(x) = disc of radius rho about x; the mean of |eta| over it is la_0 = 4rho/(3pi). K >= 0 := the kernel with (K*u)(x) = mean of E[u] over D(x); int K = 1.
**R3.** *K*mu >= mu-pi b_1la_0 on R.* Let mu(x) = log(|G_i(x)|/La) > 0, c_i the centre of M_i'. v = log^+(|e(c_iz)G_i(z)|/La) is subharmonic, v <= E[mu]+pi l_i|eta|; so mu(x) = v(x) <= mean of v over D(x).
**R4.** *There is X_0 in R, |X_0| <= 1, such that K*mu(x) >= mu(x)+pi g la_0-log(6m) if mu(x) > 0, dist(x,Sigma^#) >= rho, x not in X_0.*
Proof. For 1 <= k < m let ze_k be the right end of M_k', L_k = sum_{i<=k}G_i, R_k = G-L_k, Ph_k(z) = (1/2pi i)int_{R minus Sigma^#}e(ze_ks)G(s)(s-z)^{-1}ds; ||Ph_k(.+i eta)||_2 <= 1, also for the boundary values Ph_k^+. X_0 := {x off Sigma^# : |G(x)| > m^{1/2} or |Ph_k^+(x)| > m^{1/2} for some k} and a null set; |X_0| <= 1. Let T = max_i|G_i(x)| = La e^{mu(x)} >= La. As G_i = L_i-L_{i-1} and |L_m(x)| = |G(x)| <= m^{1/2} < T/2, there is k < m with |L_k(x)| >= T/2 (for m = 1 the case does not occur). Put Q(z) = e(ze_kz)L_k(z) for eta > 0, Q(z) = -e(ze_kz)R_k(z) for eta < 0. On R the jump of Q is e(ze_kx)G = jump of Ph_k off Sigma^#; so Ps = Q-Ph_k is holomorphic in D(x), and |Ps(x)| >= T/2-m^{1/2} >= 3T/8.
 *Upper bound.* |e(-(s-ze_k)z)| = e^{2pi(s-ze_k)eta}. For eta > 0, i <= k (s <= ze_k): log^+(|e(ze_kz)G_i|/La) <= E[mu]. For eta < 0, i > k (s >= ze_k+g): log^+(|e(ze_kz)G_i|e^{2pi g|eta|}/La) <= E[mu]. So |Q| <= m La exp(E[mu](z)-2pi g|eta|1_{eta<0}), and as E[mu] >= 0,
   log|Ps| <= log(m La)+E[mu]-2pi g|eta|1_{eta<0}+log(1+|Ph_k|e^{2pi g rho}/(m La)).
 The mean of |Ph_k| over D(x) is <= (pi rho^2)^{-1}2rho(2rho)^{1/2} <= 1, and e^{2pi g rho} = (m+1)^{2pi A_1} <= La; by Jensen the mean of the last term is <= log 2. With log|Ps(x)| <= mean of log|Ps|: log(3/8)+log La+mu(x) <= log(2m La)+K*mu(x)-pi g la_0. []
**R5 (measure).** pi g la_0 = (4/3)A_1log(m+1); A_1 is fixed so large that log(6m) <= (1/4)pi g la_0. Z := {mu > 0}, Bad := (Sigma^#+(-rho,rho)) u X_0, |Bad| <= W+2N rho+1 <= W_1 := W+A_2N log(m+1). int(K*mu-mu) = 0; the integrand is >= (3/4)pi g la_0 on Z minus Bad (R4), >= -pi b_1la_0 on Bad (R3), >= 0 where mu = 0. So |Z minus Bad| <= (4b_1/(3g))|Bad| and |Z| <= (1+(5/3)b_1)W_1 <= (1+2b)W_1+4r_0W_1.
**R6 (end).** Z is a finite union of open intervals (|G_i| real analytic, -> 0). v = log^+(|e(c_iz)G_i|/La) is subharmonic, 0 on R minus Z, <= C+pi l_i|eta|; by Phragmen-Lindelof v <= pi l_iu_Z <= pi l_i|Z|/2. For the J's: |F_i(x)|^2 = N(x)^2|G_i(x)|^2 <= La^2e^{pi(b'+2r_0)|Z|}N(x)^2. Take r_0 = min{1/10, 1/((1+b)W_1)}: pi(b'+2r_0)|Z| <= pi b'(1+2b)W_1+C (b' <= b). Integrate over x and add the q <= m intervals J_i:
  int_{u J_i}|f|^2 <= m La^2r_0^{-1}e^{C+pi b'(1+2b)W_1}ep^2,  log(m La^2/r_0) <= A log(m+1)+log(10+(1+b)W_1) <= A_0log(2+m+N+(b+1)W+b). QED

## Claim U7 — PROVED (stronger: factor 1 in place of 1+eps, R = 8, C = log 2)

Two descriptions of delta: delta(S,Sigma) = min int_{R minus S}|F|^2/||F||^2 over F in PW_Sigma = min int_{R minus Sigma}|f^|^2/||f||^2 over f in L^2(S). (P 1_{R minus S} P on PW_Sigma and the same with exchanged roles have the same smallest spectral value; this is delta(S,Sigma) = delta(Sigma,-S).) Both are monotone: larger sets give a smaller delta.
**Lemma W.** For every E_1 >= 0 and a > 0 there is ph in L^2, ||ph|| = 1, with spectrum in [0,a] and int_{|x| > 4l}|ph|^2 <= e^{-E_1}, l := (E_1+1)/a.
*Proof.* Let k be the integer in [E_1+1,E_1+2), so k <= 2(E_1+1), ph_0(x) = e(ax/2)(sin(pi ax/k)/(pi ax/k))^k: spectrum in [0,a]. With u = pi ax/k: ||ph_0||^2 = (k/pi a)int(sin u/u)^{2k}du >= (k/pi a)1.4k^{-1/2} (|u| <= k^{-1/2}, sin u/u >= 1-u^2/6). |x| > 4l means |u| > 4pi(E_1+1)/k, which is >= 2pi =: U; int_{|u|>U}u^{-2k}du = 2U^{1-2k}/(2k-1). The quotient is <= 1.5U^{1-2k} <= 1.5(2pi)^{-1-2E_1} <= e^{-E_1}. []
**Lemma U7'.** *Let S, Sigma have finite measure, l > 0, E_1 >= 0. (i) There is an interval W, |W| = 8l, with delta(S cap W, Sigma+[0,(E_1+1)/l]) <= delta(S,Sigma)+e^{-E_1}. (ii) There is an interval U, |U| = 8l, with delta(S+[0,(E_1+1)/l], Sigma cap U) <= delta(S,Sigma)+e^{-E_1}.* (delta := 1 if a set is a null set.)
*Proof.* (i) a = (E_1+1)/l, ph from Lemma W, F in PW_Sigma, ||F|| = 1, int_{R minus S}|F|^2 = delta := delta(S,Sigma) (or <= delta+o(1)). For x in R let F_x = F ph(.-x) in PW_{Sigma+[0,a]}, W_x = x+[-4l,4l]. By Fubini int||F_x||^2dx = 1 and
  int dx int_{R minus (S cap W_x)}|F_x|^2 <= int_{R minus S}|F|^2 int|ph(y-x)|^2dx dy+int|F(y)|^2int_{|y-x|>4l}|ph(y-x)|^2dx dy <= delta+e^{-E_1}.
 So for some x with F_x != 0: int_{R minus (S cap W_x)}|F_x|^2 <= (delta+e^{-E_1})||F_x||^2. If S cap W_x is a null set, this says delta+e^{-E_1} >= 1. (ii) is (i) for the pair (Sigma,-S), with reflection and translation. []
**U7.** Take E_1 = E(S,Sigma): delta(S cap W,Sigma+[0,(E+1)/l]) <= 2e^{-E}, that is E(S,Sigma) <= E(S cap W,Sigma+[0,(E+1)/l])+log 2 for some W, |W| = 8l; the same with exchanged roles. QED

## Claim U9 — PROVED (R = 8)

U7' (ii) with l = r, E_1 = s-1: (E_1+1)/l = s/r. For some U with |U| = 8r, by (N) and monotonicity,
  c_0e^{-C_0G} <= delta(S+[0,s/r],Sigma cap U) <= delta(S,Sigma)+e^{1-s}
(if Sigma cap U is a null set the left side is <= 1, fine). Let C := 1+log(2/c_0) (c_0 <= 1). If s >= 2C_0G+C, then e^{1-s} <= (c_0/2)e^{-2C_0G} <= (c_0/2)e^{-C_0G}, so delta(S,Sigma) >= (c_0/2)e^{-C_0G} and E(S,Sigma) <= C_0G+log(2/c_0) <= 2C_0G+C. QED

## Claim U10 — PROVED (the counterexample works for every c <= 1/2)

**The estimate.** E = E(S,Sigma), l = tau b/9. By U7 there is W, |W| = 8l < tau b, with E <= E(S cap W,Sigma+[0,a])+log 2, a = 9(E+1)/(tau b). W meets at most one of the intervals, S cap W lies in an interval I, |I| <= b; |Sigma+[0,a]| <= |Sigma|+Na. Theorem for one interval: E <= (pi+eps_1)b(|Sigma|+9N(E+1)/(tau b))+C(eps_1)+log 2. If tau >= C(eps)N, then 9(pi+1)N/tau <= eps_2 and (1-eps_2)E <= (pi+eps_1)b|Sigma|+C; choose eps_1, eps_2 with (pi+eps_1)/(1-eps_2) <= pi+eps. As C(S,Sigma) <= 2e^E, this is the claim. []
**The condition.** Let 0 < c <= 1/2, tau = cN/log(2+N), N -> inf, b > 0, P = (1+tau)b. Let M = [e(1+tau)]+1, k = [(N-1)/(M-1)], p(x) = (sum_{0<=n<M}e(nx/P))^k: a trigonometric polynomial with frequencies n/P, 0 <= n < N. For b/2 <= |x| <= P/2: |sum| <= 1/|sin(pi x/P)| <= P/(2|x|) <= 1+tau, and for |x| <= P/(pi Mk^{1/2}): |p|^2 >= 0.7M^{2k}. So
  de_0 := int_{b/2<=|x|<=P/2}|p|^2 / int_{|x|<=P/2}|p|^2 <= 3Mk^{1/2}((1+tau)/M)^{2k} <= 3Mk^{1/2}e^{-2k}.
 Here M ~ e tau, k ~ log N/(ec), Mk^{1/2} <= N for large N; so de_0 <= 3N^{1-2/(ec)+o(1)} -> 0, as 2/(ec) >= 4/e > 1.
 Let K = 3log N, q > 4(K+1), w = 4(K+1)/(qP) < 1/P, g = the function of Lemma W with a = w, E_1 = K: ||g|| = 1, int_{|x|>qP}|g|^2 <= N^{-3}. Put S = u_{|j|<=q}[jP-b/2,jP+b/2] (intervals of length b, distances tau b), Sigma = u_{0<=n<N}[n/P,n/P+w] (N intervals), F = pg in PW_Sigma. |g|^2 has its spectrum in [-w,w], w < 1/P; so P sum_j|g(y+jP)|^2 = 1 for all y. Hence ||F||^2 = mean of |p|^2 =: m_p, the part of int|F|^2 off the infinite comb is de_0m_p, and the part over |x| > qP is <= max|p|^2N^{-3} <= N^{-2}m_p. So delta(S,Sigma) <= de_0+N^{-2} -> 0 (N -> inf), uniformly in q, while b|Sigma| = 4bN(K+1)/(qP) <= 1 for q >= q(N). A bound C(S,Sigma) <= C(1)e^{(pi+1)b|Sigma|} for all these pairs is impossible. QED

## Claim U12 — PROVED

We may take tau <= 1. **Basic inequality.** Let S lie in intervals of length <= b with distances >= tau b, E_1 >= 0, la := log(2+E_1), a := la/b. *There is an interval U, |U| = 16(E_1+1)/(tau b), with*
  (12.1) exp(-C_2[b|(Sigma cap U)+[0,a]|+la]) <= delta(S,Sigma)+2e^{-E_1},  C_2 = C_2(tau).
*Proof.* U7' (ii) with l = 2(E_1+1)/(tau b): S' := S+[0,tau b/2], Sigma_1 := Sigma cap U, delta(S',Sigma_1) <= delta(S,Sigma)+e^{-E_1}. S' lies in intervals of length <= 2b with distances >= tau b/2. U7' (i) for (S',Sigma_1) with l = (E_1+1)b/la: an interval W, |W| = 8(E_1+1)b/la, with delta(S' cap W,Sigma_1+[0,a]) <= delta(S,Sigma)+2e^{-E_1}. W meets m <= 2+2|W|/(tau b) <= C(tau)(1+E_1) of the intervals. Sigma^# := Sigma_1+[0,a] is a disjoint union of N' <= |Sigma^#|/a = b|Sigma^#|/la intervals (each has length >= a). (If Sigma_1 is empty or null, delta = 1 and (12.1) is trivial after replacing it by its points of density.) Claim R without L's (b = b' = 2b, h = tau b/2; it says delta(S' cap W,Sigma^#) >= e^{-D}):
  D <= C(tau)b(|Sigma^#|+N'log(m+1)/b)+A_0log(2+m+N'+3b|Sigma^#|+4/tau) <= C_2(b|Sigma^#|+la),
 because log(m+1) <= C(tau)la, N'log(m+1) <= C(tau)b|Sigma^#|, log(1+N'+3b|Sigma^#|) <= N'+3b|Sigma^#|. []
**First assertion.** E_1 = E: the right side of (12.1) is 3e^{-E}, so E <= C_2[b|(Sigma cap U)+[0,a]|+log(2+E)]+log 3 with a = log(2+E)/b, |U| = 16(E+1)/(tau b).
**N intervals.** |(Sigma cap U)+[0,a]| <= |Sigma|+Na, so E <= C(tau)(b|Sigma|+N log(2+E)), and this gives E <= C(tau)(b|Sigma|+N log(2+N+b|Sigma|)).
**Third assertion.** Let E > X and E_1 = X. The right side of (12.1) is < 3e^{-X}. Our U lies in an interval U^+ of length 32X/(tau b) (X >= 1), log(2+X) <= 2log X for X >= 2; so with C(tau) = 32/tau, by hypothesis b|(Sigma cap U)+[0,a]| <= th b|U^+| = 32thX/tau. Hence X <= log 3+C_2(32thX/tau+log(2+X)). With th = tau/(128C_2) this is false for X >= X_0(tau). So E <= X. QED

## Cleaning lemma (used for U4, U8, U13)

(TN2) *If p has n coefficients, I is an interval, E' in I, |E'| >= ka|I|, then int_I|p|^2 <= (C_3/ka)^{2n+1}int_{E'}|p|^2.* [(TN) for {x in E' : |p|^2 <= 2 mean_{E'}|p|^2}, which has measure >= |E'|/2.]
**Lemma G.** *For eps in (0,1], K >= 1 there are th > 0, C such that: T = |S||Sigma| >= 1, S measurable, Sigma = Sigma_1 u Sigma', Sigma_1 in at most K intervals of length <= K|Sigma|, |Sigma'| <= th|Sigma| imply: there is a union S* of at most C intervals with |S*| <= (1+eps)|S| and delta(S*,Sigma) <= Ce^{eps T}delta(S,Sigma).*
*Proof.* **G1 (parameters).** eps' = eps/20; be in (0,1/8] small (depends on eps'); w_0 = be/|S|; w is random, uniform in [w_0,2w_0]; la, th, ka_0 > 0 will be chosen in this order (depending on eps, K, be); r := ka_0/(4w_0), d := least integer >= la T. S_l := {y in S : |S cap [y-r,y+r]| <= (1-eps')2r} (light points). S* := union of all [y-r,y+r] with |S cap [y-r,y+r]| > (1-eps')2r. A subfamily with overlap <= 2 covers S*, so |S* minus S| <= 4eps'|S*|, |S*| <= (1+eps)|S|; every component of S* has length >= 2r, so there are at most |S*|/2r <= 4be/ka_0 components. S minus S_l is in S*. *It is enough to show* int_{S_l}|f|^2 <= Ce^{eps T}delta for the extremal f in L^2(S), ||f|| = 1, int_{R minus Sigma}|f^|^2 = delta = delta(S,Sigma): if the left side is >= 1/2, then delta >= ce^{-eps T} and nothing is to prove; otherwise f1_{S minus S_l} has norm^2 >= 1/2 and int_{R minus Sigma}|(f1_{S minus S_l})^|^2 <= 2delta+2int_{S_l}|f|^2.
**G2 (periodization).** For s in [0,1): p(x) = p_{w,s}(x) = sum_m f^(w(m+s))e(mx) = w^{-1}sum_j f((x+j)/w)e(-s(x+j)) (Poisson; for a.e. s in L^2(T)). So p = 0 off E_w := wS mod 1. For A in T: int_A int_0^1|p_{w,s}|^2ds dx = w^{-1}int_{y : wy in A mod 1}|f(y)|^2dy. Let p = P+Q, P = the sum over the m with w(m+s) in Sigma. D(s) := ||Q||^2, A(s) := ||p||^2: int_0^1D ds = delta/w, int_0^1A ds = 1/w. Let n'(s) = number of m with w(m+s) in Sigma'; int_0^1n'ds = |Sigma'|/w; Bad_w := {s : n'(s) > 2|Sigma'|/w} has measure <= 1/2; off it n' <= 2th T/be.
**G3 (random w).** Fix y in S_l. (g1) *With probability >= 3/4 the arc I with centre wy and length 2rw (<= ka_0) satisfies |E_w cap I| <= (1-eps'/2)|I|.* For y' in S, |y'-y| = u, a point y' outside [y-r,y+r] is mapped into I only if |u-j/w| <= r for some j >= 1; this needs u >= 1/(4w_0), and the probability is <= sum_j 2rj/((u^2-r^2)w_0) <= C r w_0 (at most w_0u+3w_0r+1 values j, each <= 2w_0(u+r)). So the expected measure of these points is <= C r w_0|S| = Crbe; by Markov's inequality it is <= 4Crbe <= eps' r/2 with probability >= 3/4, if be <= be(eps'); so |E_w cap I| <= w(1-eps')2r+w eps' r/2. (g3) *With probability >= 3/4 at most 8 of the points y+j/w, j in Z, lie in S:* the expected number is <= 1+int_S sum_{j : j/u in [w_0,2w_0]}(j/u^2)w_0^{-1}dy' <= 1+int_S(w_0u+1)(2/u)1_{u>=1/(2w_0)}dy' <= 1+6be <= 2.
**G4 (one arc).** Let s not in Bad_w, |I| <= ka_0, |E_w cap I| <= (1-eps'/2)|I|, x_I the centre of I. The m with w(m+s) in Sigma_1 lie in K intervals of length <= K|Sigma|/w <= KT/be, centres mu_i. Replace e((m-mu_i)(x-x_I)) by its Taylor polynomial of degree < d: error <= (pi KT ka_0/2be)^d/d! <= (5K ka_0/(be la))^d =: z^d. So on I P = p_I+err, |err| <= z^d(K(KT/be+1))^{1/2}A(s)^{1/2}, and p_I has at most Kd+n' coefficients. On I minus E_w: P = -Q. By (TN2) with ka = eps'/2, L := (2C_3/eps')^{2(Kd+n')+1}:
  int_I|p|^2 <= C L( int_I|Q|^2+|I|max|err|^2 ).
 Choose la with 2K la log(2C_3/eps') <= eps/6, th with (4th/be)log(2C_3/eps') <= eps/6, ka_0 with z <= e^{-(C_0+2)/la}. Then L <= C(eps,K)e^{eps T/3} and z^{2d} <= e^{-2(C_0+2)T}.
**G5 (sum).** Let A_w be the set of the centres x of arcs of length 2rw with |E_w cap I| <= (1-eps'/2)|I|. A_w is covered by such arcs with overlap <= 3. So for s not in Bad_w: int_{A_w}|p_{w,s}|^2dx <= CL(D(s)+CTe^{-2(C_0+2)T}A(s)), and int over s not in Bad_w is <= CL(delta+e^{-(C_0+1)T})/w <= C'L delta/w by (N). For x in A_w with at most 8 numbers j with (x+j)/w in S, s -> e(sx)p_{w,s}(x) is a trigonometric polynomial with <= 8 terms; by (NT) int_0^1|p_{w,s}(x)|^2ds <= e^{8C_N}int_{s not in Bad_w}|p_{w,s}(x)|^2ds. With G2:
  int_{y in S : wy in A_w, (g3)}|f|^2dy <= C''L delta.
 Take the mean over w; by G3 every y in S_l occurs with probability >= 1/2: int_{S_l}|f|^2 <= 2C''L delta <= Ce^{eps T}delta. []

## Claim U4 — PROVED (given (FC), as in the claim)

T < 1: (N). T >= 1: Lemma G gives S* (at most M_1 = C(eps,K) intervals, |S*| <= (1+eps)|S|), delta(S*,Sigma) <= Ce^{eps T}delta(S,Sigma). Now apply Lemma G to the pair (Sigma,-S*), i.e. with exchanged roles: S* lies in M_1 intervals of length <= M_1|S*|, no dust, and Sigma is an arbitrary measurable set. We get a union Sigma* of at most M_2 = C(eps,M_1) intervals, |Sigma*| <= (1+eps)|Sigma|, delta(S*,Sigma*) <= Ce^{2eps T}delta(S*,Sigma). (FC): delta(S*,Sigma*) >= c(M_1,M_2,eps)exp(-(pi+eps)(1+eps)^2T). (If |S*||Sigma| < 1, delta(S*,Sigma) >= c_0e^{-C_0} by (N), if S* is empty, delta(S*,Sigma) = 1.) Together delta(S,Sigma) >= c'exp(-(pi+eps)(1+eps)^2T-3eps T), and C(S,Sigma) <= 2/delta. Rename eps; th is the number of the first application. QED

## Claim U13 — PROVED (given (FC); S_1, Sigma_1 may be arbitrary measurable subsets of K intervals)

Scale so that |S| = |Sigma| = M, T = M^2; let T >= 1 (else (N)), K >= 1, c <= 1/(8K).
**V1 (covers).** The components of S_1+(-M/4K,M/4K) have length >= M/2K; join components with a gap < M/4K. This gives p <= 3K^3 intervals L_i containing S_1, of length <= b := 3K^2M, with mutual distances >= M/4K and distance >= M/2K from the intervals J_nu of S'' (which have distance >= M/K from S_1 and from each other; so no J_nu lies in a gap that was closed). In the same way Sigma_1 is covered by <= 3K^3 intervals of total length <= C(K)M.
**V2 (removal of S'').** *Let f in L^2(S), ||f|| = 1, delta_f = int_{R minus Sigma}|f^|^2. Then int_{S''}|f|^2 <= C(c,K)(1+T)^{A_0}e^{C_3(K)cT}(delta_f+e^{-(C_0+1)T}).* The set Sigma may be replaced by any subset, S'' or Sigma'' may be empty.
*Proof.* E_1 := (C_0+1)T, a := cM, ph from Lemma W: spectrum in [0,a], int_{|x|>H}|ph|^2 <= e^{-E_1}, H := 4(E_1+1)/a <= C M/c. For real x: f_x = f ph(.-x) in L^2(S), W_x = [x-H,x+H], g_x = f_x1_{W_x}. The transform of f_x is f^ convolved with a function supported in [0,a]; so off Sigma+[0,a] only the part 1_{R minus Sigma}f^ contributes, and
  int dx int_{R minus (Sigma+[0,a])}|g_x^|^2 <= 2delta_f+2e^{-E_1}.
 Let ps be a function of the frequency variable, ||ps|| = 1, int_{|ze|>H}|ps|^2 <= e^{-E_1}, whose inverse transform is supported in [-a,0] (Lemma W). h = h_{x,xi} := the function with h^ = g_x^ ps(.-xi): it is supported in (S cap W_x)+[-a,0], and int|h_{x,xi}(y)|^2dxi = int|g_x(y-u)|^2|ps^v(u)|^2du (Plancherel in xi). With U = [xi-H,xi+H]:
  int dxi int_{R minus ((Sigma+[0,a]) cap U)}|h^|^2 <= int_{R minus (Sigma+[0,a])}|g_x^|^2+e^{-E_1}||g_x||^2.
 *Claim R for h.* L-intervals: L_i+[-a,0]; J-intervals: those J_nu+[-a,0] that meet W_x+[-a,0], at most C K/c of them (distances >= M/K); b' = 2cM, b <= 4K^2M, distances >= M/4K-cM >= M/8K =: h_0. Sigma^#: the covers of Sigma_1, enlarged by [0,a], and those intervals of Sigma'', enlarged by [0,a], that meet U, at most CK/c of them, each of length <= 2cM: N <= C(K)/c, |Sigma^#| <= C(K)M. So m, N <= C(K)/c and
  D <= 2pi cM C(K)(C(K)M+C(K)N log(m+1)/M)+A_0log(C(K)(1/c+T)) <= C_3(K)cT+C(c,K)+A_0log(1+T).
 int_{u(J_nu+[-a,0])}|h|^2 <= e^Dint_{R minus Sigma^#}|h^|^2. Integrate over xi and x. The right side is <= e^D(2delta_f+3e^{-E_1}); the left side is >= int dx int_{S''}|g_x|^2 >= (1-e^{-E_1})int_{S''}|f|^2. []
**V3 (end).** Let eps_1 > 0, C_3(K)c <= eps_1/2. For the extremal f of (S,Sigma), delta_f = delta(S,Sigma) >= c_0e^{-C_0T}, so int_{S''}|f|^2 <= Ce^{eps_1T}delta(S,Sigma), C = C(eps_1,c,K). Either this is >= 1/2 and E(S,Sigma) <= eps_1T+C; or f1_{S_1} has norm^2 >= 1/2 and delta(S_1,Sigma) <= C'e^{eps_1T}delta(S,Sigma). The same step for the pair (Sigma,-S_1) (roles exchanged; the covers of S_1 are those of V1, S'' is now empty) removes Sigma'': delta(S_1,Sigma_1) <= C'e^{eps_1T}delta(S_1,Sigma), or E(S_1,Sigma) <= eps_1T+C. Add to Sigma_1 an interval Sigma_0 with |Sigma_1 u Sigma_0| = |Sigma|: K+1 intervals of length <= (K+1)|Sigma|. U4 (without dust): E(S_1,Sigma_1) <= E(S_1,Sigma_1 u Sigma_0) <= (pi+eps_1)|S||Sigma|+C. Together E(S,Sigma) <= (pi+3eps_1)T+C(eps_1,K). (c is fixed as a function of eps_1 and K; smaller c are allowed, because intervals of length <= c'|S|, c' <= c, are intervals of length <= c|S|.) QED

## Claim U1 — PROVED

Let Sigma^+ = Sigma+[0,T/l], |Sigma^+| < infinity (otherwise S' = S), c_1 := eps/C_0. Lemma W with a = T/l, E_1+1 = (C_0+2)T: ph, spectrum in [0,T/l], int_{|x|>Hl}|ph|^2 <= e^{-E_1} <= e^{-(C_0+1)T}, H := 4(C_0+2) absolute. Call x light if |S cap [x-Hl,x+Hl]||Sigma^+| <= c_1T. S'' := {y in S : all x with |x-y| <= Hl are light}, S' := S minus S''.
*Number of intervals.* For y in S' there is a non-light x with |x-y| <= Hl, so |S cap [y-2Hl,y+2Hl]| > c_1T/|Sigma^+| = c_1|S||Sigma|/|Sigma^+|. A maximal set of points y_i in S' with mutual distances > 4Hl has at most |Sigma^+|/(c_1|Sigma|) elements, and S' is in the union of the [y_i-4Hl,y_i+4Hl]; so C|Sigma^+|/|Sigma| intervals of length l suffice.
*Estimate.* F in PW_Sigma extremal, ||F|| = 1, F_x = F ph(.-x) in PW_{Sigma^+}. For light x (N) gives ||F_x||^2 <= c_0^{-1}e^{C_0c_1T}int_{R minus (S cap [x-Hl,x+Hl])}|F_x|^2. Integrate over the light x: int_{light}||F_x||^2dx <= Ce^{eps T}(delta+e^{-(C_0+1)T}) <= C'e^{eps T}delta (delta = delta(S,Sigma)). For y in S'' int_{light}|ph(y-x)|^2dx >= 1-e^{-E_1} >= 1/2. So int_{S''}|F|^2 <= 2C'e^{eps T}delta, and delta(S',Sigma) <= int_{R minus S'}|F|^2 <= C''e^{eps T}delta(S,Sigma). QED

## Claim U2 — PROVED

eps' = eps/4, ka := e^{-C'N}/2, grid of intervals I of length r = ka/(B|Sigma|); S* := union of the I with |S cap I| > (1-eps')|I|. |S*| <= |S|/(1-eps') <= (1+eps)|S|, number <= 2|S|/r = 4BTe^{C'N}. Let F in PW_Sigma be extremal, ||F|| = 1, F = sum_{j<=N}e(s_jx)u_j(x), s_j the centres of the N intervals, u_j with spectrum in [-B|Sigma|/2,B|Sigma|/2]. On I replace u_j by its Taylor polynomial of degree < d at the centre: p_I, with at most Nd coefficients. The remainder is <= (r/2)^d sup_I|u_j^{(d)}|/d!; as sup_I|v|^2 <= 2 mean_I|v|^2+2r int_I|v'|^2, Bernstein's inequality and pi rB|Sigma| = pi ka <= 2 give
  sum_I e_I <= 10N(2ka)^{2d},  e_I := int_I|F-p_I|^2.
For the other I, |I minus S| >= eps'|I|, and (TN2) with L = (C_3/eps')^{2Nd+1} gives int_I|F|^2 <= 4L int_{I minus S}|F|^2+(4L+2)e_I. Sum: delta(S*,Sigma) <= int_{R minus S*}|F|^2 <= 4L delta+60LN(2ka)^{2d}. Let d be the least integer >= (C_0+1)T/(C'N): (2ka)^{2d} = e^{-2C'Nd} <= e^{-2(C_0+1)T}, Nd <= (C_0+1)T/C'+N <= ((C_0+1)/C'+c)T. For C' = C'(eps) large and c = c(eps) small L <= Ce^{eps T}; N e^{-2(C_0+1)T} <= C delta. So delta(S*,Sigma) <= Ce^{eps T}delta(S,Sigma). QED

## Claim U3 — PROVED (the refutation is correct)

Let 0 < th <= 1, q >= 2, Sigma_1 = u_{0<=j<q}[j(1+th),j(1+th)+1], Sigma' = the q-1 closed gaps (length th), Sigma = Sigma_1 u Sigma' an interval of length q+(q-1)th =: Lq, th_q := |Sigma'|/|Sigma_1| = th(1-1/q). S = [0,1].
*Lower bound for an interval.* f(x) = e^{-pi Tx^2}1_{|x|<=1/2}, spectrum interval [-T/2,T/2], T >= 1: int_{|xi|>T/2}|f^|^2 <= 2int_{|xi|>T/2}T^{-1}e^{-2pi xi^2/T}dxi+2int_{|x|>1/2}e^{-2pi Tx^2}dx <= Ce^{-pi T/2}, ||f||^2 >= cT^{-1/2}. So log(1/delta) >= (pi/2)T-log(CT); hence log(1/delta(S,tSigma)) >= (pi/2)tLq-log(CtLq).
*Upper bound for the comb* (exchanged roles, tSigma_1: q intervals of length t with gaps th t, eta = 1): log(1/delta(S,tSigma_1)) <= B_th t+C(q,th), B_th := 4(1+th)log cot(pi th/(4(1+th))).
If om existed: (pi/2)tLq-log(CtLq) <= B_th t+om(th_q)tLq+C(q,th). Divide by tLq, t -> infinity: om(th_q) >= pi/2-B_th/(Lq) >= pi/2-B_th/q. For given th choose q >= 2 with B_th/q <= pi/4: om(th_q) >= pi/4 with 0 < th_q <= th. So om does not tend to 0. QED

## Claim U8 — PROVED (given (FC); R absolute, the term eps T is not needed)

T < 1: (N). T >= 1: E = E(S,Sigma) <= C_0T+log(1/c_0), so (E+1)/T <= R_0 absolute. U7 with l_1 = l(E+1)/T: E <= E(S cap W,Sigma+[0,T/l])+log 2, |W| = 8l_1 <= Rl, R := 8R_0. U4 without dust for (S cap W,Sigma^+) (K intervals of length <= K|Sigma^+|): E <= (pi+eps)|S cap W||Sigma^+|+C(eps,K). This is the claim.
*The example.* l := |S|/(2R): |W| = |S|/2 is smaller than the gaps of S, so |S cap W| <= |S|/J. T/l = 2R|Sigma| is larger than the gaps of Sigma, so Sigma^+ is one interval, |Sigma^+| <= (J+2R)|Sigma|. Hence E <= (pi+eps)(1+2R/J)T+C(eps,1). For J >= J_0(eps) this is <= (pi+2eps)T+C, for J < J_0(eps) use (FC) directly. So the exponent is pi, uniformly in J. QED

## Claim U14 — PROVED (first part unconditional, second part given (FC))

C, C_* depend only on Q. S, Sigma in M(Q); S has the data b_k, h_k, nu_k, n and p = prod nu_k components, Sigma the data be_j, h'_j, nu'_j, n' and q components.
**14.1 Normalisation.** If nu_k = 1, delete the family C_k (if k < n give C_{k-1} the distance number h_k, which is correct, since its intervals lie in different intervals of C_k); so all nu_k >= 2. Then the intervals of C_k have lengths in [b_k/2Q,b_k] (k >= 1: length >= (nu_k-1)h_{k-1} >= b_k(nu_k-1)/(Q nu_k)). Mean spacing s_k := b_{k+1}/nu_{k+1} <= Qh_k, s_k >= max(b_k/Q,h_k/2)/2; s_n := h_n := infinity. Counting measure: nu_{k+1}..nu_l b_k/2Q <= b_l for k < l. (*)
**14.2 Counting function.** N_S(r), r >= b_0: N_S = nu_{k+1}..nu_n for b_k <= r <= s_k, and N_S(r) = nu_{k+2}..nu_n b_{k+1}/r for max(b_k,s_k) < r < b_{k+1}; it is non-increasing. al(y) := y-log(p/N_S(b_0e^y)), y >= 0, al^#(y) := max(0, sup_{y'<=y}al(y')). al increases only where b_0e^y is in some [b_k,s_k], it is constant on the ranges (s_k,b_{k+1}), has downward jumps, and al(y_2) >= al(y_1)-C for y_1 < y_2 by (*). So al^# is non-decreasing, 1-Lipschitz, al^#(0) = 0, al <= al^# <= al+C, al^#(y) >= y-log p. The same for Sigma: N_Sigma, be, be^#, with be_0 and q.
 *Density.* For be_0 <= a <= l and every interval U, |U| = l: |(Sigma cap U)+[0,a]| <= C a N_Sigma(a)/N_Sigma(l), that is
  (14.1) |(Sigma cap U)+[0,a]|/|U| <= C exp(-[be^#(log(l/be_0))-be^#(log(a/be_0))]).
 [Let be_k <= a < be_{k+1}, be_i <= l < be_{i+1}. U meets at most 1+l/h'_i <= C max(1,l/s'_i) intervals of C'_i. If k < i, the part of Sigma in one of them, enlarged by [0,a], has measure <= nu'_{k+2}..nu'_i 2min(nu'_{k+1}a,be_{k+1})2; if k = i use min(2a times the number, 2l).] For a < be_0 replace a by be_0 (cost C).
**14.3 Separated scales.** If b_k <= b <= Qh_k (b >= b_n for k = n), S lies in intervals of length <= b with distances >= b/Q. Let X >= X_0(Q), E(S,Sigma) > X. By the third assertion of U12 (tau = 1/Q) there is U, |U| = CX/b, with |(Sigma cap U)+[0,C log X/b]| > th|U|, th = th(Q). Put Y := log(X/(b_0be_0)), La := log X-loglog X-C, b = b_0e^y. By (14.1) be^# increases by at most C_* between Y-y-La and Y-y. Let be~(y) := be^#(Y)-be^#(Y-y), 0 <= y <= Y (be^# = 0 on (-inf,0]).
 A := {y in [0,Y] : b_0e^y in some [b_k,max(b_k,s_k)]}, B := {y in [0,Y] : be_0e^{Y-y} in some [be_j,max(be_j,s'_j)]}: closed; al^# increases only on A, be~ only on B; 0 in A, Y in B. *Rules:*
  (R1) y in A: be~ increases by <= C_* on [y,y+La] cap [0,Y];  (R2) z in B: al^# increases by <= C_* on [z-La,z] cap [0,Y]  (roles exchanged).
**14.4 Scanning lemma.** *Let La >= 2C_*. If Y < La, then al^#(Y)+be~(Y) <= 2C_*. If Y >= La, then al^#(Y)+be~(Y) <= Y-La+4C_*.*
*Proof.* Y < La: (R1) at 0, (R2) at Y. Let Y >= La, Ps(y) := al^#(y)+be~(y)-y.
 (i) z* := min(B cap [La,Y]). be~(z*) <= C_* ((R1) at 0, and no point of B in [La,z*)); al^#(z*) <= (z*-La)+C_* (R2). So Ps(z*) <= 2C_*-La.
 (ii) z in B, y the first point of A in [z,Y] (or y = Y): al^# is constant on [z,y], so Ps(y) <= Ps(z).
 (iii) y in A, y <= Y-2C_*, z := min(B cap [y+2C_*,Y]): be~ increases by <= C_* on [y,z], al^# by <= max(0,z-La-y)+C_*; so Ps(z)-Ps(y) <= 2C_*-min(La,z-y) <= 0.
 (iv) y in A, y > Y-2C_*: Ps(Y)-Ps(y) <= Y-y <= 2C_*.
 Start with (i) and use (ii), (iii) alternately (each (iii) moves by >= 2C_*) until Y is reached, at the end perhaps (iv): Ps(Y) <= 4C_*-La. []
**14.5 End.** Let X = eps T. If X <= X_0 or T <= C, (N) gives E <= C(eps,Q). Suppose E > X. As T = |S||Sigma| >= pq b_0be_0/Q^2, log(pq) <= Y+log(1/eps)+2log Q (if Y < 0, pq <= Q^2/eps). By 14.2 al^#(Y)+be~(Y) >= 2Y-log(pq) >= Y-log(1/eps)-2log Q. Case Y >= La: 14.4 gives La <= log(1/eps)+C, so T <= C(eps,Q). Case Y < La: Y <= log(1/eps)+C, so pq <= C(eps,Q). Thus E(S,Sigma) <= eps T+C(eps,Q), unless pq <= C(eps,Q). In the last case S and Sigma are unions of at most C(eps,Q) intervals, and (FC) gives E <= (pi+eps)T+C(eps,Q). QED

## Summary, checks, and what was not checked

- All twelve claims of the file are proved at level 1. The form of the constants is the one of the file, except: U7 holds with factor 1 (not 1+eps), R = 8, C = log 2; U8 with an absolute R and without the term eps T; the example in U10 works for every c <= 1/2.
- (FC) is used in U4, U8, U13 and in the second part of U14, nowhere else. The theorem for one interval is used in U10, the theorem on combs in U3, both as permitted.
- Main ideas. R: at finite scale, the sum of the parts left of a gap is minus the sum of the parts right of it, up to a small error; the glued function is holomorphic and a disc average gives a gain proportional to the gap; radius log(m+1)/h pays for the m parts. U7: average over the position of one window with spectrum in [0,a]. U12: U7 twice, then R. Lemma G: random periodization; the dust gives few extra terms for most shifts s, and (NT) in the variable s removes the bad shifts, because a point has at most 8 partners for most dilations w. U14: U12 at every separated scale of S and of Sigma, then a scanning argument on the logarithmic scale.
- Checks by computer (not part of the proofs): the tail bound of Lemma W for 0 <= E_1 <= 150 (at most 4 percent of the bound); the quotient de_0 of the example in U10 for N up to 10^6; the scanning lemma 14.4 in a discrete model by integer programming, 9 parameter sets (the bound is attained). The other claims were not tested numerically.
- Quoted, not proved again: the black boxes, Phragmen-Lindelof, u_Z <= |Z|/2, Poisson summation.
- Points for a second reader: R4 and R5; the independence of the constants in G3-G5 (order eps', be, la, th, ka_0); V1, V2 in U13; (14.1) and 14.3.
- Not done: no formal verification, no comparison with the constructor's texts (not opened).

Finished: 30 December 2026, 15:46 Pacific.
