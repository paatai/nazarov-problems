Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/constructor_M.md` (md5 ea7399fce7d6a967f8c27e300e6699d6). The fixes MF1, MF2 and the addition C4 of the hostile audit T are carried out with the texts of the auditor and marked [FIX T-...]. No statement is changed. **This text has the hostile audit only (Lemmas 1, 2, 3, 5 valid, Theorem 4 valid as an implication); there is no blind reconstruction of it. The hypothesis (DR) of Theorem 4, as a statement about all pairs on the circle, is false (counterexample in Section 3: resonant pairs). The proof needs it only for generic v, θ; whether it is true there is open.** "Prop. 13(b) of A" is in `../../abn-exponent-4/E_two_intervals/near_intervals.md`, "Theorem U4" in `../../abn-exponent-4/U_uniformity/uniformity_v2.md`. See `../AUDIT.md`.

# N131, (X2)/(U), line M: ghost zones, content of one cluster, removal without accumulation of costs

Notation. E(S,Sigma) = log 1/delta(S,Sigma), delta = inf{ int_{R minus S}|F|^2 : ||F||_2 = 1, F^ = 0 off Sigma }, T = |S||Sigma|. X^{+r} = X+[-r,r]. Lambda = |d/dx| on R. P_y[phi] = Poisson integral; for phi >= 0 bounded on R let
Pphi(x+iy) = P_{|y|}[phi](x), Pphi = phi on R. D(x,r) = open disc. PW_Sigma = {F in L^2 : F^ = 0 off Sigma}. (N): delta(S,Sigma) >= c_0e^{-C_0|S||Sigma|} (Nazarov). C, c: absolute constants.

## 1. No accumulation of costs [proved]

**Lemma 1 (level sets).** Let F in PW_Sigma, ||F|| = 1, int_{S^c}|F|^2 = delta' , |S| < infinity, lambda >= 0, S_lambda = {x in S : |F(x)|^2 > e^lambda delta'}. Then delta(S_lambda,Sigma) <= (1+|S|)e^lambda delta'. The same for Sigma: for f in L^2(S), ||f|| = 1, int_{Sigma^c}|f^|^2 = delta',
Sigma_lambda = {xi in Sigma : |f^|^2 > e^lambda delta'}: delta(S,Sigma_lambda) <= (1+|Sigma|)e^lambda delta'.
*Proof.* int_{(S_lambda)^c}|F|^2 <= delta'+|S|e^lambda delta'. QED
*Meaning.* It is enough to show that every single piece of dust has content <= eps T (that is |F|^2 <= e^{eps T}delta' there) for ONE function F. Then all dust of all scales is removed at once, at the total cost eps T+log(1+|S|); the costs of different scales are not added.
[FIX T-C4, an addition of the auditor:] The integral bounds of T can be used in the same way. For the extremal pair P_SF = (1-delta)^{1/2}f, f in L^2(S), ||f|| = 1, int_{Sigma^c}|f^|^2 = delta. Let S_1,...,S_n in S be classes of light clusters with int_{S_j}|f|^2 <= e^{D_j}delta, each bound proved for the ORIGINAL pair (for example T5 for n different values of h). Then int_{R minus (S minus union S_j)}|F|^2 <= delta(1+sum e^{D_j}), so E(S,Sigma) <= E(S minus union S_j,Sigma)+max_j D_j^+ +log(n+1): the costs of the classes are not added.

## 2. The ghost zone of one cluster [proved]

**Definition.** Let J in R, H >= 0, g > 0. A bounded continuous function w >= 0 on R is *admissible* for (J,H,g) if w >= H on J and z = x+iy -> Pw(z)-pi g|y| is superharmonic in C (equivalently Lambda w >= -pi g in the sense of distributions).

**Lemma 2.** Let F in PW_Sigma, |Sigma| < infinity, ||F||_2 <= M, int_{R minus S}|F|^2 <= 1. Let p <= q, g > 0, and suppose that Sigma does not meet (p-g,p) and (q,q+g). Let D = Sigma cap [p,q], F_D = the part of F with frequencies in D, rho = 6/g, and let w be admissible for (S^{+2rho},H,g/2) with
H = log^+( (2 rho|Sigma|)^{1/2}M ). Then for every x in R:   ( (1/2rho) int_{|t|<=rho}|F_D(x+t)|^2dt )^{1/2} <= 2 rho^{-1/2} e^{12 pi+w(x)}.
**Nothing is assumed about Sigma minus D, about the inner structure of D, or about the number of pieces of S or Sigma.**

*Proof.* Let A, B be the parts of F with frequencies <= p-g and >= q+g; F = A+F_D+B. |A|, |A+F_D|, |B|, |F_D+B| <= |Sigma|^{1/2}M. Let c_1 = p-g/2, c_2 = q+g/2, e_c(x) = e^{2 pi icx},
 u = (e_{-c_1}A, e_{-c_2}(A+F_D)), v = (e_{-c_1}(F_D+B), e_{-c_2}B);  u has frequencies <= -g/2, v has frequencies >= g/2, u+v = (e_{-c_1}F, e_{-c_2}F), |F_D| <= 2^{1/2}|u|.
Let bold letters denote the functions with values in the Hilbert space L^2([-rho,rho],dt/2rho; C^2): bu(x) = u(x+.), etc. bu extends to a bounded analytic function in C_-, bv in C_+, and for y > 0
 (2.1) log||bu(x-iy)|| <= P_y[log||bu||](x)-pi gy,   log||bv(x+iy)|| <= P_y[log||bv||](x)-pi gy,
because bu(z)e^{pi igz} is bounded and analytic in C_- (log of the norm of an analytic function is subharmonic), similarly bv(z)e^{-pi igz}.
*Gluing.* Let l = (u+v)1_{S^c}, ||l||_2 <= 2^{1/2}, C(z) = (1/2 pi i)int l(t)(t-z)^{-1}dt, bC(z) = C(z+.). On every horizontal line, and for the boundary values from both sides, ||C||_{L^2} <= 2^{1/2}, so ||bC(z)|| <= rho^{-1/2}. Let G = bu in C_-, G = -bv in C_+, G_1 = G+bC. The jump of G_1 across R at x is
-(u+v)(x+.)+l(x+.) = -((u+v)1_S)(x+.), and this is 0 if dist(x,S) > rho. So G_1 is analytic in C minus {x in R : dist(x,S) <= rho}.
*One step.* lam := -(1/2)log rho, phi := max(log||bu||,log||bv||), phi_1 := (phi-lam)^+. By (2.1) log||G|| <= lam+Pphi_1-pi g|y|, hence log||G_1(z)|| <= lam+log 2+(Pphi_1(z)-pi g|y|)^+. Let dist(x,S) > 2rho. The mean value property on D(x,rho) and ||bu(x)||, ||bv(x)|| <= ||G_1(x)||+rho^{-1/2} give
 phi_1(x) <= 2+mean_{D(x,rho)}(Pphi_1-pi g|y|)^+.
Let kappa = pi g rho = 6 pi, phi_2 = (phi_1-2kappa)^+. As Pphi_1 <= 2kappa+Pphi_2 and pi g|y| <= kappa on D(x,rho), the positive part is <= 2kappa+Pphi_2-pi g|y|; the mean of |y| over D(x,rho) is 4rho/(3pi). So
 (2.2) phi_2(x) <= mean_{D(x,rho)}Pphi_2-8+2   if phi_2(x) > 0 and dist(x,S) > 2rho.
*Comparison.* w is admissible for the sink g/2: w(x) >= mean_{D(x,rho)}Pw-4 for all x. Let N = sup(phi_2-w) and suppose N > 0. If dist(x,S) <= 2rho, then phi_2(x) <= log(2^{1/2}|Sigma|^{1/2}M)-lam = log((2rho|Sigma|)^{1/2}M) <= H <= w(x). If dist(x,S) > 2rho and phi_2(x) > 0, then (2.2) gives
phi_2(x) <= mean Pw+N-6 <= w(x)+N-2. Where phi_2 = 0, phi_2-w <= 0. So N <= max(0,N-2), a contradiction. Hence phi_2 <= w, phi <= lam+12 pi+w, and |F_D| <= 2^{1/2}|u|. QED

**Lemma 3 (size of the zone; there is always a logarithm to gain).** Let J_1,...,J_m be disjoint bounded intervals, |J_i| = r_i > 0, H_i >= 0, g > 0, and let R_i >= r_i satisfy 2gR_i log(R_i/r_i) = H_i. There is w with w >= H_i on J_i for all i, Lambda w >= -pi g, w >= 0 continuous with compact support, and |{w > 0}| <= 2 sum_i R_i.
Moreover R_i <= max( e r_i, (H_i/g)/log(H_i/(2g r_i)) ).
*Proof.* Let nu_i = 2 pi gR_i r_i^{-1}1_{J_i}, nu = sum nu_i. [FIX T-MF1; version 1 took the minimizer over a closure that is not a space of functions in one dimension, and did not prove the compact support:]
Let all J_i lie in [-e_1,e_1] (after a translation), c# = max_i 2 pi gR_i/r_i (so nu <= c#), e_2 = e_1exp(c# log 2/(pi g)), and
 w#(x) = (pi g/log 2)int_{e_1}^{e_2}((s^2-x^2)_+)^{1/2}ds/s.
Lambda(s^2-x^2)_+^{1/2} is 1 for |x| < s and 1-|x|(x^2-s^2)^{-1/2} for |x| > s, and int_0^1((1-tau^2)^{-1/2}-1)dtau/tau = log 2. Hence Lambda w# = c# on (-e_1,e_1) and Lambda w# >= -pi g for |x| > e_1. So w# >= 0 is continuous with support [-e_2,e_2], and Lambda w# >= nu-pi g on R.
Let w be the minimizer of (1/2)<v,Lambda v>-int(nu-pi g)v over the closed convex set of all v in H^{1/2}(R) with v >= 0 and v = 0 off [-2e_2,2e_2]; on this set <v,Lambda v> >= c||v||_2^2 with c = c(e_2) > 0, so w exists. The competitor min(w,w#) gives <Lambda(w-w#),(w-w#)^+> <= 0, hence w <= w# and supp w in [-e_2,e_2]. By the Lewy-Stampacchia inequality nu-pi g <= Lambda w <= (nu-pi g)^+ on (-2e_2,2e_2). For |x| > e_2 we have Lambda w(x) = -(1/pi)int w(y)(x-y)^{-2}dy, which increases with |x|; so Lambda w >= -pi g = nu-pi g also for |x| >= 2e_2. Thus Lambda w is bounded and O(x^{-2}), w' in L^p for 1 < p < infinity, w is continuous, Lambda w = nu-pi g on the open set {w > 0}, and Lambda w(x) = -(1/pi)int w(y)(x-y)^{-2}dy <= 0 at almost every x with w(x) = 0.
As int Lambda w = 0: 0 <= int_{w>0}Lambda w = nu({w>0})-pi g|{w>0}|, so |{w>0}| <= nu(R)/(pi g) = 2 sum R_i. [Lambda w is bounded and O(x^{-2}).]
*w >= H_i on J_i:* let J_i be centred at 0, z(x) = g int_{-R_i}^{R_i}log|x-t|dt - 2gR_i r_i^{-1}int_{J_i}log|x-t|dt. Since Lambda(-(1/pi)log|x|) = delta_0, Lambda z = nu_i-pi g1_{[-R_i,R_i]}. For |x| >= R_i the function t -> log|x-t| is concave on (-R_i,R_i), so z(x) <= 0. By Kato's inequality
Lambda(z^+) <= 1_{z>0}Lambda z <= nu_i-pi g on {z>0}. As Lambda w >= nu_i-pi g everywhere, testing with (z^+-w)^+ gives <Lambda(z^+-w),(z^+-w)^+> <= 0, so z^+ <= w. On J_i: r_i^{-1}int_{J_i}log|x-t|dt <= log r_i-1 (largest at the end points), int_{-R_i}^{R_i}log|x-t|dt >= 2R_i(log R_i-1) (convex and even in x). So z >= 2gR_i log(R_i/r_i) = H_i on J_i.
*Last claim:* if H_i > 2eg r_i, put L = log(H_i/(2g r_i)) >= 1, R = H_i/(gL): log(R/r_i) = L+log 2-log L >= L/2, so 2gR log(R/r_i) >= H_i and R_i <= R. Otherwise R_i <= e r_i. QED

## 3. Point (ii), periodization [the implication (DR) => (U) is proved, BUT (DR) AS STATED IS FALSE; under repair]

**Counterexample to (DR) for arbitrary pairs on the circle:** E = q equidistant arcs of measure 1/q, q > 1/mu_0, Lambda = (q/v)Z cap [0,qT] (exact symmetry (E,Lambda) -> (q^{-1}E,qLambda)): E(E,Lambda) = pi T+O(log T), all cells of E are light. (DR) can only be true for pairs that come from the line with a generic v.

For a set X in R (or in a circle) and mu > 0 let X_lt(mu) = {x in X : |X cap [x-1,x+1]| <= mu} (*light part*). X minus X_lt(mu) is contained in at most 1+|X|/mu intervals of length 4 (take a maximal set of points of X minus X_lt(mu) with mutual distances > 2).

**Statement (DR), eps in (0,1].** There are mu_0 in (0,1], T_0 such that for all T >= T_0, all v in [T^2,2T^2], theta in R, every measurable E in the circle R/vZ with |E| <= 1, every Lambda in theta+v^{-1}Z with #Lambda <= 8vT, and all p = sum_{lambda in Lambda}c_lambda e^{2 pi i lambda x}:
  int_{E_lt(mu_0)}|p|^2 <= e^{eps T} int_{(R/vZ) minus E}|p|^2.
(|p| is v-periodic. The "measure" #Lambda/v of Lambda is <= 8T, every point of Lambda has the measure 1/v >= T^{-2}/2. So the cell masses of Lambda lie in at most 3log_2T+4 dyadic classes.)

**Theorem 4 (transfer).** Suppose that (DR) holds for eps. Then there is C = C(eps) such that for all measurable S, Sigma in R with |S| = 1, |Sigma| = T >= C:
  E(S,Sigma) <= max{ eps T+C, E(S_h,Sigma)+eps T+C },  S_h = S minus S_lt(mu_0/2), which is contained in at most 1+2/mu_0 intervals of length 4.
Consequently, given (FC) (Prop. 13(b) of A, or Theorem U4 with Sigma' empty): E(S,Sigma) <= (pi+2eps)T+C' for ALL measurable pairs, that is kappa* = pi, if (DR) holds for every eps.
*Use of the theorem:* the hypothesis is false for resonant pairs on the circle (see above), so it can only be used in the form "(DR) for the pairs (S mod v, Sigma cap (theta+v^{-1}Z)) for most v, theta"; the proof below needs no more than this. T^2 may be replaced by any V_0(T) >= C/mu_0 in the choice v in [V_0,2V_0].

*Proof.* Let f in L^2(S), ||f|| = 1, int_{Sigma^c}|f^|^2 = delta = delta(S,Sigma). Let v be uniformly distributed in [T^2,2T^2] and, given v, theta uniformly in [0,1/v]. Put p(x) = sum_{k in Z} f(x+kv)e^{-2 pi i theta kv} = sum_m v^{-1}f^(m/v+theta)e^{2 pi i(m/v+theta)x},
|p| is v-periodic, E = S mod v, |E| <= 1, p = 0 off E. Let q be the part of p with frequencies in Lambda = Sigma cap (theta+v^{-1}Z).
(a) For g >= 0: the mean over theta of v^{-1}sum_m g(m/v+theta) is int g. So the mean of #Lambda/v is T, and the mean of ||p-q||^2 = v^{-1}sum_{m/v+theta not in Sigma}|f^(m/v+theta)|^2 (norm of L^2(R/vZ)) is delta. By Markov #Lambda <= 8vT and ||p-q||^2 <= 8delta with probability >= 3/4.
(b) Let x in S, |y-x| = r > 0. For k in Z minus 0 the number kv has at y-x the density 1/(|k|T^2) if r/|k| in [T^2,2T^2], and 0 otherwise. If there is such a k, then r >= T^2, every such k (they have one sign) satisfies |k| >= r/(2T^2), and there are at most r/(2T^2)+1 of them; so the sum of the densities over k is <= (r/(2T^2)+1)(2/r) <= 3/T^2. Hence
P(x+kv in S for some k != 0) <= 3/T^2, and the mean of sum_{k != 0}|S cap ([x-1,x+1]+kv)| is <= 6/T^2.
So for x in S_lt(mu_0/2) the event A_x = {x+kv not in S for all k != 0, |E cap [x-1,x+1]| <= mu_0} has probability >= 1-3/T^2-12/(mu_0T^2). On A_x: |p(x)| = |f(x)| and x mod v in E_lt(mu_0). (Different points x with this property have different images mod v.) So the mean of int_{S_lt(mu_0/2)}1_{A_x fails}|f|^2dx is at most (3+12/mu_0)T^{-2}int_{S_lt(mu_0/2)}|f|^2, and by Markov, for large T, with probability >= 3/4
  int_{E_lt(mu_0)}|p|^2 >= (1/2)int_{S_lt(mu_0/2)}|f|^2.
(c) Take v, theta for which (a) and (b) hold. q = -(p-q) off E, so int_{E^c}|q|^2 <= 8delta, and by (DR) int_{E_lt}|q|^2 <= 8e^{eps T}delta. Hence int_{S_lt}|f|^2 <= 2int_{E_lt}|p|^2 <= 4·8e^{eps T}delta+4·8delta <= 64e^{eps T}delta.
Let f_h = f1_{S_h}. Then int_{Sigma^c}|f_h^|^2 <= 2delta+128e^{eps T}delta, and ||f_h||^2 >= 1/2 unless delta >= e^{-eps T}/128. QED

**Lemma 5 (dust of E: removal lemmas on the line can be used).** Let p, E, Lambda be as in (DR). Choose once and for all phi_0 with phi_0^ in C_c^infty(-1/4,1/4) (Gevrey class), |phi_0| >= 1 on [0,1], |phi_0(x)| <= C exp(-c|x|^{1/2}). F(x) = p(x)phi_0(x/v) has its spectrum in Sigma' = Lambda+(-1/(4v),1/(4v)), |Sigma'| <= 4T, and with S' = E+vZ, for every
E' in E: int_{E'}|p|^2 <= int_{E'+vZ}|F|^2, int_{R minus S'}|F|^2 <= C int_{E^c}|p|^2. The part of F outside |x| <= T^3v is <= e^{-cT^{3/2}}||p||, which is negligible. So every removal lemma on R for light clusters of S' against Sigma', whose cost depends on |S'| and on the number of clusters of S' only through logarithms, gives the same for E, Lambda.
*For the dust of Lambda* the periodic form is needed (S' = E+vZ has a large measure): all functions are periodic, integrals are taken over one period, int Lambda V = 0 over the circle, and in the last step (NT) int|p_D|^2 <= e^{C|Omega|#D/v}int_{Omega^c}|p_D|^2, |Omega| <= v/2. The cost of a cluster D is then C(#D/v)|Omega| with |Omega| measured on the circle. 
[FIX T-MF2; version 1 said only "Lemmas 2, 3 above hold word for word for periodic functions":] *Periodic form of Lemmas 2 and 3.* Let F = sum_{lambda in Lambda}c_lambda e^{2 pi i lambda x} be as in (DR), norms over one period, E in the place of S, #Lambda/v in the place of |Sigma|, and 2 rho <= v. The components of l = (e_{-c_1}F,e_{-c_2}F)1_{E^c} are periodic up to a factor of modulus 1. Let l_+ and l_- be the parts of l with frequencies >= 0 and < 0, and put C = l_+ in C_+, C = -l_- in C_-. Then C has the jump l, and on every horizontal line its norm over one period is <= ||l|| <= 2^{1/2}; as 2 rho <= v, ||bC(z)|| <= rho^{-1/2}. The rest of the proof of Lemma 2 does not change. In Lemma 3 let first 2 sum R_i < v. Then int(nu-pi g) < 0 over one period, the functional is coercive on {w in H^{1/2}(R/vZ), w >= 0}, and the minimizer w satisfies |{w > 0}| <= 2 sum R_i as before. For w >= H_i consider w as a periodic function on R (Lambda is the same operator) and compare it with the function z^+ of Lemma 3 on the line; (z^+-w)^+ has compact support. If 2 sum R_i >= v, take w = max_iH_i.

**Counting.** In (DR) all classes of E-dust with cell masses <= T^{-C} can be removed in ONE step against the whole of Lambda (main cost T^{-C}|Lambda+[-a,a]| <= T^{-C}·8vT·(2a+1) <= 1), so at most C log T classes of both sets remain, and additive terms C log T per class give C log^2T = o(T) in total.
