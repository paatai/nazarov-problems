Curated by Paata Ivanisvili

# N066, blind reconstruction of Theorem 6 and Corollary 9 (statements file n066_A3_blind_statements.md, md5 4662f3a13b7cbffa94509822dafa22da)

Started 30 December 2026, 06:06 PST (level 1 until 07:08 PST). Level 2 opened 08:09 PST. Finished 30 December 2026, 08:16 PST.

## 1. Verdicts

| claim | verdict | level | where |
|---|---|---|---|
| Claim 1 (Theorem 6) | PROVED, with (2.1)-(2.7) of the level 2 file (results of the first and second text) as given facts | 2 | Sections 7-15 |
| Lemma 33 (many legs) | PROVED | statement level 2, proof mine | Section 8 |
| Rice bounds | PROVED | statement level 2, proof mine | Section 9 |
| Addition to (2.4) | PROVED | statement level 2, proof mine | Section 10 |
| Proposition 34 (R), (N) | PROVED | statement level 2, proof mine | Sections 11, 14 |
| Lemma 35, Lemma 36 | PROVED | statement level 2, proof mine | Sections 12, 13 |
| Claim 2 (Corollary 9) | PROVED from Claim 1; the bound comes out as C exp(-3T/7) | deduction level 1 | Section 4 |

No change of the claims. The level 1 attempt (Section 5) did not reach Claim 1: I looked for a lower bound of the first variation V_g. According to the level 2 file the first variation can be arbitrarily small at regular saddles, and there the second variation is used instead ((2.6), (2.7a)); at nearly degenerate saddles the first variation is large (Lemma 35).

## 2. What was read

- Level 2: n066_A3_level2.md (complete), opened 30 December 2026, 08:09 PST. The audited text and the audit reports were not opened.
- Level 1: n066_A3_blind_statements.md (complete); the sheet problems/N066-*/problem.tex (complete, state of the branch at 02:56 PST; it does not mention Theorem 6, Corollary 9 or this target); paper/near-saddle-connections/main.tex (introduction and preliminaries only). The texts constructor_A.md and constructor_A2.md named in fact (6) lie in a folder that I may not open; so of fact (6) only the statement of Theorem 4 printed in the statements file is available to me.

## 3. Regularity along a high separatrix

E(M,T) denotes the event of Claim 1 (clock at K^{-5}, K = C_1M^2). For w in C let f_w be as in fact (2), so log|f_w(zeta)| - |zeta|^2/2 = U(w+zeta). C, c > 0 are absolute constants that may change. All curves are taken for functions f with the almost sure properties (1).

**(3.0) Size of U.** P{max_{|z|<=rho} U > M} <= C rho^2 exp(-c e^{2M}) for rho >= 1 ([NSV07, Lemma 4.1], quoted as (N1) in the paper near-saddle-connections). For M >= C, T <= e^M and rho <= 10(MT)^{1/2} this is <= C e^{-2T}, because c e^{2M} - 2 log rho - C >= 2e^M >= 2T. So we may always assume
(3.1) U <= M on D(0,10(MT)^{1/2}).

**Lemma A.** There is an absolute constant C_1 such that the following holds with K = C_1M^2, M >= 1. Let F be holomorphic in D(0,2), log|F| <= M+2 there, log|F(0)| >= -M, and let Q in D(0,1/4) closed be a connected set that contains 0 and a point of modulus 1/4, with log|F| <= log|F(0)|+1/32 on Q. Then F has no zero in |zeta| < 2/K, |F| <= e^2|F(0)| there, and |F^{(j)}(0)/F(0)| <= j! K^j for j >= 1.
Proof. Let om(zeta) be the harmonic measure of |zeta| = 1/4 in D(0,1/4)\Q at zeta. By Beurling's projection theorem om(zeta) <= C|zeta|^{1/2}. The function log|F/F(0)| is subharmonic, <= 1/32 on Q and <= 2M+2 on |zeta| = 1/4. So log|F(zeta)/F(0)| <= 1/32 + (2M+2)C|zeta|^{1/2} <= 1 for |zeta| <= c_1/M^2, on Q as well as off Q. By the Schwarz lemma for F/F(0) - 1, which is bounded by e+1 in |zeta| < c_1/M^2 and vanishes at 0, |F/F(0) - 1| <= 4|zeta|M^2/c_1 < 1 for |zeta| < c_1/(4M^2). Cauchy's estimates give the last claim if C_1 >= 8/c_1. []

**Corollary A'.** Assume (3.1). Let gamma be a trajectory (or a descending separatrix together with its saddle s), w a point of it (w = s allowed) with |w| <= 5(MT)^{1/2} and U(w) >= -M, and suppose that the part of gamma after w has diameter >= 1/2. Then Lemma A holds for F = f_w. In particular X is real analytic in D(w,2/K), |X(w)| <= K, and |D^jX| <= C_jK^{j+1} in D(w,1/K).
Proof. The part of gamma after w leaves D(w,1/4), and U decreases along it: log|f_w(zeta)| <= U(w)+|zeta|^2/2 <= log|f_w(0)|+1/32 for w+zeta on it, |zeta| <= 1/4. (3.1) gives log|f_w| <= M+2 on D(0,2). X(w+zeta) = zeta - conj(f_w'/f_w(zeta)). []

**(3.2) Length.** If gamma(r), 0 <= r <= T, satisfies U >= -M, then int_0^T|X|^2 dr = U(gamma(0))-U(gamma(T)) <= 2M, so the length of gamma([0,T]) is <= (2MT)^{1/2}. So for s in D(0,1) everything up to the time T happens in D(0,5(MT)^{1/2}).

## 4. Claim 2 follows from Claim 1

**Lemma B (escape from the saddle).** There is an absolute constant C such that for M >= C: if Corollary A' holds at w = s for a saddle s and its descending separatrix gamma, and rho(r) = |gamma(r)-s|, then as long as rho <= K^{-5} the function rho increases and d/dr log rho >= lambda - CK^{-2} >= 2 - CK^{-2}. Here lambda = 1+|c_2|, -mu = 1-|c_2|, c_2 = f_s''(0)/f_s(0), are the eigenvalues of DX(s), 1 < |c_2| <= 2K^2.
Proof. f_s'(0) = 0, so by Lemma A f_s'/f_s(zeta) = c_2 zeta + O(K^3|zeta|^2) for |zeta| <= 1/K, and X(s+zeta) = zeta - conj(c_2 zeta) + O(K^3|zeta|^2). The linear part is symmetric with the eigenvalues 1+-|c_2|; s is a saddle iff |c_2| > 1. In coordinates zeta = x+iy along the eigendirections, x' = lambda x + O(K^3 rho^2), y' = -mu y + O(K^3 rho^2), and y/x -> 0 for r -> -oo on the descending separatrix. Let q = y/x. While |q| <= 1 and rho <= K^{-5}, q' = -(lambda+mu)q + O(K^3 rho), lambda+mu = 2|c_2| >= 2. As q -> 0 for r -> -oo, |q(r)| <= CK^3 sup_{r'<=r}rho(r') <= CK^{-2} < 1; so |q| <= 1 persists. Moreover (rho^2)'/2 = lambda rho^2 - (lambda+mu)y^2 + O(K^3 rho^3), and (lambda+mu)y^2 <= 4K^2 q^2 rho^2 <= CK^{-2}rho^2 [with |q| <= CK^{-2}, 4K^2q^2 <= CK^{-2}], K^3 rho <= K^{-2}. So rho'/rho >= lambda - CK^{-2}. []

**Proof of Claim 2, given Claim 1.** Let c_6 = 1/(2C_6) and M = T^{c_6}. For T <= C the claim is trivial. For T >= C we have M >= C, M^{C_6} = T^{1/2} <= 6T/7, T <= e^M and e^{-T/4} <= K^{-5}, K = C_1M^2. Let the event of Claim 2 occur and let (3.1) hold (it fails with probability <= Ce^{-2T}). By Corollary A' (w = s) and Lemma B the separatrix gamma (clock at e^{-T/4}) reaches the distance K^{-5} from s for the first time at a time
r_1 <= log(e^{T/4}K^{-5})/(2-CK^{-2}) <= T/7.
In the clock at K^{-5} the point gamma(T) has the time T-r_1 >= 6T/7. U decreases along gamma, and the part of gamma after the time 6T/7 (clock K^{-5}) contains gamma([T,tau)) (clock e^{-T/4}). So the event of Claim 1 occurs for (M,6T/7), and by Claim 1 the outer probability is at most Ce^{-2T} + Ce^{-3T/7} <= Ce^{-T/3}. []

## 5. Claim 1: the level 1 attempt (not used in the final proof, kept as a record)

**(5.1) Rotation and speed.** Let g be a GEF independent of f, f_th = cos th f + sin th g, g_th = -sin th f + cos th g; (f_th,g_th) has the law of (f,g). For a saddle s of U_{f_th} with descending separatrix gamma (clock K^{-5}) let gamma_th(r) be its continuation in th. The added field is dX = d_th X = -conj((g_th/f_th)'). For J(r) = X ^ d_th gamma (a ^ b = Im(conj(a)b)) the equation J' = (div X)J + X ^ dX = 2J + X ^ dX and J -> 0 (r -> -oo) give
(5.2) J(r) = e^{2r}A(r), A(r) = int_{-oo}^r e^{-2r'} (X ^ dX)(gamma(r')) dr' that is, up to sign, A(r) = Im int_gamma e^{-2r'} d(g_th/f_th).
The integral converges at -oo, because |X| = O(e^{lambda r'}) with lambda > 2. Integration by parts: up to sign
(5.3) A(oo) = Im 2 int_{-oo}^oo (h(gamma(r))-h(s)) e^{-2r}dr, h = g_th/f_th.
Given f_th, A is a real Gaussian variable, linear in g_th; let V = V(f_th,s,gamma) be its variance.

**(5.4) Area formula.** Fix th_0 in (0,1], a > 0. For x let N(x) be the number of triples (th,s,r), th in [0,th_0], s in D(0,1), r in [T-1,T], such that gamma_{th,s}(r) = x, the event of Claim 1 occurs for (f_th,s,gamma) and |A(r)| >= a for r in [T-1,T]. By stationarity in th and the area formula for (th,r) -> gamma_th(r), whose Jacobian is |J(r)| = e^{2r}|A(r)|,
P*{E(M,T) with |A| >= a on [T-1,T]} <= (1/th_0) E int_0^{th_0} #{s} dth <= (e^2/(th_0 a)) e^{-2T} E int_{D(0,5(MT)^{1/2})} N(x) dA(x).
(Folds of the curve of the critical points in th do no harm: the area formula is applied on the curve {(th,s)}, with the measure |dth|.)

**(5.5) Heuristic value of N.** A second passage of the separatrix through x within th in [0,th_0] is possible only if the backward trajectory of x changes its way at an intermediate saddle s', i.e. passes s' with an offset O(th_0 e^{o(T)}) from its descending separatrix. By Corollary A' lambda(s') <= CK^2, so such a passage lasts at least c log(1/th_0)/K^2. If th_0 = e^{-eps T}, there are at most CK^2/eps such passages in the time T. This suggests N <= exp(M^C) = e^{o(T)} for T >= M^{C_6}. So the part of the event with |A| >= a would have probability at most e^{-(2-eps)T+o(T)}/a, which is <= e^{-T/2} even for a = e^{-1.4T}.

**(5.6) The exact point where I am stuck: transversality.** (5.4) and (5.5) control the event only where |A| is not too small. Given f, P(|A| < a) <= a V^{-1/2}. So the following is needed (or something that replaces it):
(S) *There is a_T with a_T >= e^{-1.4T} such that P*{E(M,T) and V(f,s,gamma) <= e^{T}a_T^2} <= Ce^{-T/2}.*
A deterministic bound V >= exp(-M^C) for all regular (f,s,gamma) would be more than enough, but I cannot prove it and do not believe that it holds:
 - By (5.3), V^{1/2} is the norm of the functional phi -> 2 int (phi/f(gamma(r)) - phi/f(s))e^{-2r}dr on the Hilbert space of entire functions with the norm (pi^{-1}int|phi|^2e^{-|z|^2})^{1/2}. It is an integral of phi/f against a *positive* measure on gamma minus an evaluation near s (at s - 2rho u/(lambda-2) to first order, rho = K^{-5}, u the unstable direction).
 - It vanishes to high accuracy if the measure e^{-2r}dr on gamma is close to the harmonic measure of a region that contains s and is enclosed, up to a corridor, by a later part of gamma. By regularity a corridor has width >= M^{-C} and length <= M^C, so the harmonic measure of its end can be as small as exp(-M^C); polynomials phi of degree n see s only for n >= exp(M^C). So I can exclude V = 0, but the lower bound that I get is only exp(-exp(M^C)), which is useless for M^{C_6} <= T <= exp(M^C).
 - What helps partly: d/dth (g_th/f_th) = -(1+h^2). So if A vanishes at th = 0 to the order k-1, the further orders are governed by the same functional on h^2, h^3, ..., and the alive set has the thickness e^{-2T/k} in th. Some h^k with k <= M^C is always large enough (take g large at s and small on the rest of gamma). This explains a bound exp(-T/M^C) as in Theorem 4, and it gives e^{-T/2} wherever the order is k <= 4. I do not see how to exclude or to estimate higher orders.
 - Points f at Hilbert space distance >= D from the complement of the alive set have probability <= e^{-D^2} (Gaussian isoperimetry), so D^2 = T/2 would fit the claim; but small V at f gives insensitivity only to first order.

**(5.7) Second open point (technical).** A complete proof of N(x) <= e^{o(T)} in (5.5) when saddles with a small eigenvalue mu occur on the way. I expect this to be provable: outside probability e^{-0.55T}M^C all critical points in the region have | |c_2|-1 | >= e^{-0.55T}, and the offsets are real analytic in th, so they have boundedly many zeros; but it is not written out.

## 6. Level 2 request (30 December 2026, 07:08 PST; answered, see Section 7)

Claim 2 is reduced to Claim 1 (Section 4, complete). For Claim 1 the regularity (Section 3) is complete. I ask for *statements* (no proofs) of the key lemmas on the following points.
 1. **Transversality.** Which lower bound (or which probability of a small value) is used for the transversal speed A of the separatrix under f_th = cos th f + sin th g, or under another perturbation, and under which hypotheses on (f,s,gamma)? In particular: how is the case treated in which s is enclosed by a later part of gamma, so that V in (5.3) can be extremely small? If the lemma is one of the results of the first or second text (fact (6)), its statement is enough; I may use it but cannot read it.
 2. **Multiplicity.** The statement of the lemma that bounds how often the separatrix can pass through a given point x at times in [T-1,T] when th runs through [0,th_0] (or the substitute for it), and the choice of th_0.
 3. **Theorem 4.** At which point of the proof of Theorem 6 is Theorem 4 used, and with which T and M?
With the answers to 1 and 2 I expect to complete the proof along Section 5.

## 7. Level 2: definitions and results taken over

The level 2 file EX/blind_inputs/n066_A3_level2.md (md5 67abe07b5ac3910566823e31c40b4d05) was opened on 30 December 2026, 08:09 PST. **Everything in this section is level 2**: the definitions of its Section 1 (constants, good pair, leg, slow interval, stop, V_g, normal form (1.1), W, phi, box, window, classes) are used without repeating them, and its statements (2.1)-(2.7) (results of the first and second text) are used without proof. The lemmas of its Section 3 (Lemma 33, Rice bounds, Proposition 34, addition to (2.4), Lemmas 35, 36) are proved below; their *statements* are level 2, the *proofs* are mine. Numbers (2.x) from here on refer to the level 2 file.

Remarks on the constants: K^{60}Delta <= T/100, T^{10}, e^{10M}, e^{m_0}, e^{K^{10}} <= G^{1/1000}, Delta = ceil(10^4 log G), so G^{a} <= e^{a Delta/10^4} for a >= 0. O(.) and C are absolute, or powers of K where this is said.

## 8. Proof of Lemma 33 (many legs)

By (2.1) (f,gamma) is a good pair up to T. Let R(r) = max_{[0,r]}rho. R(0) = -log x(0) <= 5 log K, and R(T) >= rho(T) = T - log x(T) >= T - log K. Let I = [i_0,i_1] be a slow interval. By (2.2) c_R' <= -1 where |c_R| <= 1/2; so if c_R < 1/2 at a time of I, then also at all later times of I. Let t_I be the stop of I, or i_1 if there is none. Then c_R > 0 on [i_0,t_I), c_R >= 1/2 at the times <= t_I-1 of I, and c_R <= 0 on I after t_I. So rho increases strictly on [i_0,t_I], and new maxima of rho in I occur only there. Put R_I = max_{[0,i_0]}rho, S_I = max(R_I,rho(t_I)).

*Existence of legs.* Let j >= K^4 be an integer with
(8.1) R_I + 16K^2 Delta <= j Delta, (j+1)Delta <= S_I - 2K^2(K+1).
There are r_a < r_2 in [i_0,t_I] with rho(r_a) = jDelta, rho(r_2) = (j+1)Delta, and rho < jDelta on [0,r_a). As 0 <= rho' = c_R <= 2K^2 on [i_0,t_I], r_a - i_0 >= 16K^2Delta/(2K^2) = 8Delta and t_I - r_2 >= K+1. So x <= 2eta on [r_a-8Delta,r_2+K], c_R >= 1/2 on [r_a,r_2+K], and r_2 <= T-K. Hence gamma has the leg j.

*Counting.* Let y >= 0, y' = max(y,K^4Delta). The levels in (y',R(T)] are attained as new maxima; those attained outside of the slow intervals have the measure <= 2K^2 * K^{41}, because the complement of the slow intervals has a length <= K^{41} and |c_R| <= 2K^2. So the sum over I of the lengths of (max(R_I,y'),S_I] is >= R(T)-y'-2K^{43}. For each I the number of integers j with (8.1) and jDelta >= y' is at least (length of this interval - 16K^2Delta - 2K^2(K+1))/Delta - 2. There are at most m_0 = K^{44} slow intervals. As y' <= y+K^4Delta and K^{60} <= Delta, the number of j in J(gamma) with jDelta >= y is at least
(T - log K - y - K^4Delta - 2K^{43})/Delta - K^{44}(16K^2 + 1 + 2) >= (T-y-K^{52}Delta)/Delta.

*Structure.* jDelta = rho(r_a) <= R(0)+2K^2T <= T^2, so j <= T^2. Let gamma have the leg j. [r_a-8Delta,r_2+K] is an interval of length > K^{41} with x <= 2eta, so it meets a slow interval and, by maximality, lies in it. For a fixed I let j < j' < j'' be integers, j and j'' legs in I. As c_R >= 1/2 at r_2(j'')+K, c_R >= 1/2 at all earlier times of I. So rho increases strictly on I up to r_2(j'')+K; r_a(j'), r_2(j') exist between r_a(j) and r_2(j''), and all conditions for the leg j' hold. So the legs in I are consecutive integers, and J(gamma) is a union of at most m_0 sets of consecutive integers <= T^2. There are at most (2T^2)^{2m_0} such sets, and 2m_0 log(2T^2) <= 6K^{45} <= log G. []

## 9. Rice bounds and measurability

**Lemma 9.1.** For 0 <= u <= 1/100: E N^{(u),R}_empty <= C, E N^{(u),delta}_empty <= C delta^2 (0 < delta < 1), and the expected number of saddles s in D(0,1) with delta_s < kappa is <= C kappa^2 (0 < kappa < 1).
Proof. The critical points of U are the zeros of G(z) = f'(z) - conj(z)f(z). By fact (2) the expected number of the critical points in a set A with a property that depends on (f_s(0),f_s''(0)) is |A| times the density at 0. At z = 0: G = xi_1, dG/dz = f''(0) = 2^{1/2}xi_2, dG/dconj(z) = -xi_0, so the Jacobian is 2|xi_2|^2-|xi_0|^2, and |F(0)| = 2^{1/2}|xi_2|/|xi_0| given xi_1 = 0. The density of xi_1 at 0 is 1/pi, and xi_0, xi_1, xi_2 are independent. The Rice formula gives the density
(1/pi) E[ |xi_0|^2 | |F|^2-1 | ; property ].
Without a property this is <= (1/pi)E(2|xi_2|^2+|xi_0|^2) <= 1. Let tau = |xi_2|^2/|xi_0|^2, |F|^2 = 2tau. E[|xi_0|^2 ; tau in dtau] = (int_0^oo a^2 e^{-(1+tau)a}da) dtau = 2(1+tau)^{-3}dtau <= 2dtau. If 0 < delta_s <= 3delta < 3, then |F|^2-1 = delta_s(2+delta_s) <= 15delta. The set of tau with (1-u)delta <= (2tau)^{1/2}-1 <= (2+u)delta has a length <= Cdelta. So the density of the saddles counted in N^{(u),delta}_empty is <= Cdelta^2; the same computation with 0 < delta_s < kappa gives Ckappa^2. Every saddle has two descending separatrices, and N_empty counts at most these pairs. []

**9.2 Measurability.** (Taken from the level 2 file; I add the reason.) On the set of full measure of fact (1) saddles, separatrices and all quantities in the definition of a good pair with given legs depend continuously on f in the topology of locally uniform convergence, as long as the saddle is nondegenerate and up to a time before the separatrix reaches a zero; the conditions in the classes are countable Boolean combinations of open and closed conditions on them. So the counting functions are Borel, and those formed with (F_theta,G_theta) are Borel in (theta,f,g). P_g(B(F_theta,gamma_theta)) is Borel by Fubini's theorem.

## 10. Addition to (2.4)

**Lemma 10.1.** In the situation of (2.4) the normal form (1.1) holds for complex |theta| <= 4l (l = e^{-Y}G^{-10}) up to the time r_a+2K, analytic in theta, with |omega|+|sigma| <= G^{-7}. For real theta the points gamma_theta(r+sigma) and gamma(r) differ by <= G^{-7}x(r), the speeds by a relative error <= G^{-6}, c and rho by <= G^{-6}.
Proof. Write th for the parameter. Facts on gamma: x = e^{r-rho}; rho <= Y on [0,r_a], so x >= e^{-Y} there. On I = [r_a,r_a+2K] we have 1/2 <= c_R <= 2K^2 (r_2-r_a >= Delta/(2K^2) > 2K), so Y <= rho <= Y+4K^3 and x >= e^{-Y-4K^3}. Hence on [0,r_a+2K]
(10.2) |th|/x <= 4G^{-10}e^{4K^3} <= G^{-9.9}.
|h'| <= H^2 along gamma for h = g/f, because ||g||_* <= M and |f| is >= e^{-M} in the normalization f_w. So |V_g'| = e^{-2r}|h'|x <= H^2 e^{-2rho}/x, as e^{-2r}x^2 = e^{-2rho}. On I this is <= H^2e^{-Y+4K^3}.
At r_a (2.4) gives |q(r_a)| <= 4l G^{1/20}e^{-Y} + 16l^2G^{1/2} <= 5G^{-9.95}e^{-2Y}, q = e^{-2rho}omega. Let r* be the largest time in I up to which (1.1) holds with |omega| <= G^{-7}. By (10.2) the hypotheses of (2.3) hold up to r*, and there
|q'| <= 4l H^2e^{-Y+4K^3} + CK^{10}H^2e^{-2Y}(G^{-14}+G^{-7}G^{-9.9}+G^{-19.8}) <= G^{-9.9}e^{-2Y}.
So |q| <= G^{-9.8}e^{-2Y} and |omega| = e^{2rho}|q| <= e^{8K^3}G^{-9.8} <= G^{-9.7} < G^{-7}; hence r* = r_a+2K. The normal form is the solution of an ordinary differential equation that is analytic in th, so analyticity continues. Also |sigma'| <= C(K^2G^{-9.7}+K^4G^{-19}+HG^{-9.9}) <= G^{-9.5}, so |sigma| <= 2G^{-8}.
For real th: gamma_th(r+sigma)-gamma(r) = i omega X. The field of f+th g at gamma_th differs from X(gamma) by at most |DX||omega|x + CH^3|th| <= x(K^2G^{-8}+CH^3G^{-9.9}) for r <= r_a+2K (use |omega| <= G^{-8} on [0,r_a] by (2.4)); this gives the statement on the speeds, and on the arguments alpha. F = (f'/f)' changes by <= K^3|omega|x+CH^4|th|, so c changes by <= G^{-7}; rho = r-log x changes by <= |sigma|+2G^{-7}. []

## 11. Proposition 34 (R)

Let J not be empty, j = j_n, Y = jDelta, l = e^{-Y}G^{-10}, J' = J\{j}, u' = u+G^{-3}. The statements (2.x) are used with constants changed by at most one percent, as allowed.

**Lemma 11.1 (stability).** Let f, g be entire, F_th = cos th f + sin th g, G_th = -sin th f + cos th g, th in [0,l], let (s,gamma) be counted in N^{(u),R}_J(F_th) and G_th in B(F_th,gamma), ||G_th||_* <= M. Then the pair (s_0,gamma_0) of f that belongs to the same family (2.7b) is counted in N^{(u'),R}_{J'}(f).
Proof. f = cos th (F_th - tan th G_th). The factor cos th changes U by a constant of modulus <= l^2 and does not change X. So gamma_0 is the curve of F_th + vG_th with v = -tan th, |v| <= 2l, and (2.4) with Lemma 10.1 applies: up to the time r_a(j)+2K of gamma all points, speeds, c, rho of gamma_0 differ from those of gamma by at most G^{-6}, after a shift of the time by <= G^{-4} (change of the clock included).
Let j' be the largest element of J' (if J' is empty, only the times r <= 0 and s matter). r_2(j') <= r_a(j): on [r_a(j'),r_2(j')] rho increases from j'Delta to (j'+1)Delta <= jDelta, and r_a(j') < r_a(j) since rho reaches j'Delta first; so the first time r_a(j) with rho = jDelta is not in [r_a(j'),r_2(j')). Hence r_2(j')+K <= r_a(j)+K, and everything that the definition of N_{J'} requires happens before r_a(j)+2K. For the times r <= 0: both curves are the strong unstable curves of saddles at a distance <= G^{-9}, for fields that differ by <= H^3l; in D(s,10rho_0) they are graphs over the unstable direction, attracted with the rate 2|F(s)| >= 2 (proof of Lemma B), so they differ by <= G^{-8} there. Each condition of the class (u) for gamma holds for gamma_0 in the class (u'), because u'-u = G^{-3} is much larger than the errors G^{-4}K^3: this concerns |U|, x <= 2eta(1+u), c_R >= 1/2-u, rho < j''Delta+u on [0,r_a), and the times (8-u)Delta, (1-u)K. The levels rho = j''Delta, (j''+1)Delta are attained by gamma_0 at times that differ by <= G^{-4}K^3 from those of gamma, because rho' = c_R >= 1/2-u there. The bounds in (7.2) and (g1) for f follow from those for F_th, since |f-F_th| <= 2l(|F_th|+|G_th|) and |F_th| e^{-|z|^2/2} >= e^{-M-1} near the points used; only upper bounds are needed in (g1). Finally |s_0-s|, |delta_{s_0}-delta_s| <= G^{-9} by (2.7b), so s_0 in D(0,1+u') and delta_{s_0} >= (1-u')G^{-c_*}. []

**Proof of (R).** Let f, g be independent GEFs. For each th (F_th,G_th) has the law of (f,g); in particular G_th is independent of F_th. For a pair (s,gamma) counted in N^{(u),R}_J(F_th) let P_g(B), P_g(B^good) be formed for (F_th,gamma). By (2.7a) P_g(B^good) >= 0.1P_g(B) > 0 and P_g(B) >= e^{-T^3}. So with a = a(F_th,gamma) defined by e^{-a-1} < P_g(B) <= e^{-a}, 0 <= a <= T^3,
E N^{(u),R}_J = E sum_{(s,gamma)} 1 <= 10 sum_a e^{a+1} E #M_{a,th}, M_{a,th} = {(s,gamma) counted in N^{(u),R}_J(F_th) : a(F_th,gamma) = a, G_th in B^good(F_th,gamma)};
here the expectation over G_th given F_th was taken for each pair. The left side does not depend on th; average over th in [0,l]. By (2.7b) every pair of M_{a,th} belongs to exactly one family b over [0,l], and th is in the set T_b of (2.7b) for this a. By Lemma 11.1 the pair of f in this family is counted in N^{(u'),R}_{J'}(f). So
(1/l)int_0^l #M_{a,th}dth <= CG^{38}e^{-Delta} #{pairs (s_0,gamma_0) counted in N^{(u'),R}_{J'}(f) whose family has T_b not empty}.
Take the expectation, first over g for fixed f: by (2.7b) each pair contributes at most 2^{8m_0}e^{-a}. Hence
E N^{(u),R}_J <= 10 sum_{a<=T^3} e^{a+1} CG^{38}e^{-Delta}2^{8m_0}e^{-a} E N^{(u'),R}_{J'} <= CT^3 2^{8m_0}G^{38}e^{-Delta}E N^{(u'),R}_{J'} <= G^{40}e^{-Delta}E N^{(u'),R}_{J'}. []

## 12. Lemma 35 (first variation at a nearly degenerate saddle)

**Lemma 12.1.** For a good pair let p(v) = gamma(v)-s, lambda = 2+delta_s, e_b the unit vector in the direction in which gamma leaves s. There is eta_* in [rho_0/2,2rho_0], depending on f and gamma only, with
p(v) = eta_*e^{lambda v}e_b + O(K^3rho_0^2e^{4v}), p'(v) = lambda eta_*e^{lambda v}e_b + O(K^6rho_0^2e^{4v}) for v <= 0.
Proof. By (2.1) |p| <= rho_0e^{3v/2} for v <= 0. By the proof of Lemma B p = x(e_b+O(K^3|p|)) with a real x > 0 and x' = lambda x+O(K^3x^2). So (log(e^{-lambda v}x))' = O(K^3x) is integrable at -oo, e^{-lambda v}x -> eta_* for v -> -oo, and x = eta_*e^{lambda v}(1+O(K^3sup_{v'<=v}x)). At v = 0 |p| = rho_0 = K^{-5}, so eta_* = rho_0(1+O(K^{-2})). As lambda >= 2, x <= 3rho_0e^{2v}; this gives the first formula, and the second one follows from p' = DX(s)p+O(K^3|p|^2). []

**Proof of Lemma 35.** Let ||g||_* <= M and h = g/f. In the normalization at a point w of gamma h(w+zeta) = g_w(zeta)/f_w(zeta), |g_w|, |g_w'|, |g_w''| <= CM, |f_w| >= e^{-M-1} on |zeta| <= 1/K; so |h|, |h'|, |h''| <= CMK^3e^{2M} <= H/K along gamma. For v <= 0 h'(gamma(v)) = h'(s)+O(Hrho_0e^{2v}). By Lemma 12.1
V_g(0) = int_{-oo}^0 e^{-2v}h'(gamma)p'dv = lambda eta_*h'(s)e_b int_{-oo}^0 e^{(lambda-2)v}dv + O(H) = lambda eta_*h'(s)e_b/delta_s + O(H),
since all other products contain a factor e^{4v} and lambda-2 = delta_s. For 0 <= r <= r_2, |V_g(r)-V_g(0)| <= int_0^r e^{-2v}|h'|x dv <= H. This is the first statement.
*Probability.* s is a critical point, so f_s'(0) = 0 and h'(s) = g_s'(0)/f_s(0), where g_s'(0) is a standard complex Gaussian variable. As U(s) <= M+u, |f_s(0)| <= e^{M+1}. So P_g{|Im(h'(s)e_b)| < 0.05e^{-M-1}} <= P{|N(0,1/2)| < 0.05} <= 0.06. Outside this event, since delta_s <= 2.01delta and lambda >= 2,
|Im V_g(r)| >= 2(rho_0/2)0.05e^{-M-1}/(2.01delta) - CH^2 >= e^{-2M}/delta - CH^2 >= e^{-3M}/delta for 0 <= r <= r_2,
because 1/delta > G^{c_*} = exp(Lambda^{12}/2000) is much larger than H^2e^{3M}. As P_g{||g||_* <= M} >= 1/2, the probability is >= 0.44 >= 0.4. []

## 13. Lemma 36 (window at a nearly degenerate saddle)

Write th for the complex parameter, f_th = f+th g, ||g||_* <= M; (z,conj z) is complexified, so that all objects are analytic in th. C_0, C are absolute.

**Step 1 (initial values).** Let |th| <= th_1 := delta^3e^{-C_0M}. In D(s,1/K) the field X_{f_th} differs from X by <= H|th| with two derivatives, |D^2X| <= K^3, and |DX(s)^{-1}| <= 1/delta_s. By the implicit function theorem (Newton's method, H|th|K^3 <= delta_s^2/100) there is exactly one zero s_th with |s_th-s| <= 2|th|H/delta_s, analytic in th. DX_{f_th}(s_th) differs from DX(s) by <= 3K^3H|th|/delta_s <= delta^2e^{-M}; its eigenvalues lambda_th, -delta_th are close to 2+delta_s, -delta_s, and their distance is >= 1.9, so the eigendirections are analytic in th and change by <= delta^2.
In eigencoordinates (a,b) at s_th the field is (lambda_th a+N_1, -delta_th b+N_2), |N_i| <= CK^3(|a|+|b|)^2. The strong unstable curve is the graph b = Psi_th(a), |a| <= 3rho_0, |Psi_th| <= CK^3|a|^2: it is the fixed point of (a,b)(v) -> (e^{lambda_th v}a_0 - int_v^0 e^{lambda_th(v-v')}N_1dv', int_{-oo}^v e^{-delta_th(v-v')}N_2dv') in the space of functions on v <= 0 with the norm sup e^{-1.8v}|(a,b)|. This map is a contraction for |a_0| <= 3rho_0 = 3K^{-5}, with constants that do not depend on delta, because N_i = O(e^{3.6v}) and |Re delta_th| <= 0.1; so Psi_th is analytic in th. The curve crosses the normal line {gamma(0)+i omega X(gamma(0))} transversally, near omega = 0. So omega_th(0) is analytic and |omega_th(0)| <= 1 for |th| <= th_1.
Let E(th) = e^{-2rho(0)}omega_th(0), e^{-2rho(0)} = x(0)^2 <= 1. For real th the derivative d_th gamma_th at th = 0 has X ^ d_th gamma = x^2 domega/dth, and by (5.2) this is Im V_g(0). So E(0) = 0, E'(0) = Im V_g(0), and Cauchy's estimate for E'' gives for |th| <= th_1/2
(13.1) e^{-2rho(0)}omega_th(0) = th Im V_g(0) + O(|th|^2 delta^{-6}e^{2C_0M}).

**Step 2 (up to the time r_a+2K).** Let |th| <= 4l_N, l_N = delta e^{-2Y}G^{-5}, Y >= 2 log(1/delta), so e^{-2Y} <= delta^4 and 4l_N <= th_1/2. By Lemma 35 |V_g(r)| <= H^2/delta on [0,r_2], so
(13.2) |th V_g| <= 4H^2G^{-5}e^{-2Y} <= G^{-4.9}e^{-2Y}, and |th|^2delta^{-6}e^{2C_0M} <= 16 delta^{-4}e^{-4Y}G^{-10}e^{2C_0M} <= G^{-9.9}e^{-2Y}.
On [0,r_a+2K]: rho <= Y+1+4K^3 and x = e^{r-rho} >= e^{-Y-1-4K^3} (as in Lemma 10.1); so |th|/x <= G^{-4.9}, and e^{-2rho}/x^2 = e^{-2r} <= 1. Let r* be the largest time up to which (1.1) holds with |omega| <= G^{-4}, and q = e^{-2rho}omega. As long as |q| <= 2G^{-4.9}e^{-2Y}, the right side of (2.3) is at most
CK^7H^2(1+|c_I|+x)( e^{2rho}|q|^2 + |q||th|/x + |th|^2 ) <= CK^7H^2e^{8K^3+2}(1+|c_I|+x)G^{-9.7}e^{-2Y}.
By (2.2) int_0^{r_a+2K}(1+|c_I|+x)dr <= T^2. So by (13.1), (13.2)
q(r) = th Im V_g(r) + O(G^{-9.5}e^{-2Y}), |q| <= 1.1G^{-4.9}e^{-2Y}, |omega| = e^{2rho}|q| <= e^{8K^3+3}G^{-4.9} <= G^{-4.8}.
So neither bound is reached before r_a+2K, r* = r_a+2K, and the formula of the lemma holds. Finally |sigma| <= C int(|c_I||omega|+K^3x|omega|^2+H|th|/x)dr <= CK^3HT^2G^{-4.8} <= G^{-4.5}. Analyticity in th continues along the differential equation. []

**Consequence.** For real th, |th| <= 4l_N: up to the time r_a+2K the points, speeds, c and rho of gamma_th and gamma differ by <= G^{-4.3} (as in Lemma 10.1), and |delta_{s_th}-delta_s| <= CK^3H|th|/delta <= G^{-4}delta, |s_th-s| <= G^{-4}.

## 14. Proposition 34 (N)

Let j = j_n, Y = jDelta >= 2 log(1/delta), l_N = delta e^{-2Y}G^{-5}, u' = u+G^{-3}. As Y >= K^4Delta, l_N <= l = e^{-Y}G^{-10}. Let f, g be independent GEFs and (F_th,G_th) as in Section 11, now 0 <= th <= l_N. For a pair (s,gamma) counted in N^{(u),delta}_J(F_th) let
A(F_th,gamma) = {g : ||g||_* <= M, |Im V_g(r)| >= e^{-3M}/delta for 0 <= r <= r_2}, V_g formed with (F_th,gamma).

**Families.** Let (s,gamma) be such a pair at th_0 and ||G_{th_0}||_* <= M. For th in [0,l_N], F_th = cos(th-th_0)(F_{th_0}+tan(th-th_0)G_{th_0}); so Lemma 36 gives a C^1 family (s_th,gamma_th), 0 <= th <= l_N, through it. As |delta_{s_th}-delta_s| <= G^{-4}delta, the saddle stays nondegenerate, so the continuation is unique, and two families that agree for one th agree for all th. By the consequence of Lemma 36 and the argument of Lemma 11.1 (errors <= G^{-4}, relaxation G^{-3}; r_2(j') <= r_a(j) for the largest j' in J') the pair (s_0,gamma_0) of f = F_0 is counted in N^{(u'),delta}_{J'}(f).

**The set of angles.** For a family b let T_b be the set of th in [0,l_N] for which (s_th,gamma_th) is counted in N^{(u),delta}_J(F_th) and G_th is in A(F_th,gamma_th). *Claim: |T_b| <= G^{7.5}e^{-2Delta}l_N.*
Let th_1, th_2 be in T_b and v = tan(th_2-th_1), |v| <= 2l_N. Apply (2.5) with f = F_{th_1}, g = G_{th_1}, theta_0 = l_N; its hypothesis is Lemma 36. The function phi is analytic in |v| <= 2l_N, |phi| <= 2G^{-4}e^{-2Y}, phi(0) = 0, |phi'(0)| = |Im V_g(r_2)| >= e^{-3M}/delta. By Cauchy |phi''| <= CG^{-4}e^{-2Y}l_N^{-2} for |v| <= l_N. If |v| <= v_1 := G^{-1.1}l_N, then
|phi(v)-phi'(0)v| <= CG^{-4}e^{-2Y}l_N^{-2}G^{-1.1}l_N|v| = CG^{-0.1}delta^{-1}|v| <= |phi'(0)v|/2,
because e^{-2Y}l_N^{-1} = G^5/delta and e^{3M} <= G^{1/1000}. Since (F_{th_2},gamma_{th_2}) is also a good pair with the leg j, (2.5) gives |phi(v)| <= Ge^{-2(Y+Delta)}. So
|v| <= 2delta e^{3M}Ge^{-2Y-2Delta} = 2e^{3M}G^6e^{-2Delta}l_N.
Hence T_b has a diameter <= 3e^{3M}G^6e^{-2Delta}l_N in every interval of length v_1/2. There are at most 3G^{1.1} such intervals in [0,l_N]. This proves the claim.

**Proof of (N).** By Lemma 35 P_g(A(F_th,gamma)) >= 0.4 for every pair counted in N^{(u),delta}_J(F_th). G_th is independent of F_th, and F_th has the law of f. So for every th
E N^{(u),delta}_J <= 2.5 E #{(s,gamma) counted in N^{(u),delta}_J(F_th) : G_th in A(F_th,gamma)}.
Average over th in [0,l_N]. Each pair belongs to one family, so the average is at most 2.5 E sum_b |T_b|/l_N <= 2.5G^{7.5}e^{-2Delta}E #{b : T_b not empty} <= 2.5G^{7.5}e^{-2Delta}E N^{(u'),delta}_{J'}(f). []

## 15. Proof of Claim 1 (Theorem 6)

Let M >= C, M^{C_6} <= T <= e^M. (g1) fails with probability <= Ce^{-T}. Let (g1) hold and let (s,gamma) be as in Claim 1, s in D(0,1). By (2.1) (f,gamma) is a good pair up to the time T; let J(gamma) be the set of its legs (Lemma 33). For every subset J of J(gamma) the pair is counted in N^{(0)}_J(f), since r_2(j)+K <= T for every leg j. So the probability of the event is at most Ce^{-T} plus the expected numbers in the following three cases.

*Case 1: delta_s < e^{-T/4}.* By Lemma 9.1 the expected number of such saddles in D(0,1) is <= C(e^{-T/4})^2 = Ce^{-T/2}.

*Case 2: delta_s >= G^{-c_*}.* By Lemma 33 (y = 0) J(gamma) is one of at most G sets J, and n = |J| >= (T-K^{52}Delta)/Delta, n <= T^2. Apply Proposition 34 (R) n times, starting with u = 0; the last u is nG^{-3} <= T^2G^{-3} <= 1/100-G^{-3}. By Lemma 9.1 and G^{40} <= e^{Delta/250}
E N^{(0),R}_J <= (G^{40}e^{-Delta})^n C <= C exp(-0.996(T-K^{52}Delta)) <= Ce^{-0.99T},
because K^{60}Delta <= T/100. The sum over the at most G <= e^{T/1000} sets J is <= Ce^{-0.98T}.

*Case 3: e^{-T/4} <= delta_s < G^{-c_*}.* Let delta = 2^i e^{-T/4} <= delta_s < 2delta, i >= 0 an integer, delta < G^{-c_*}; there are at most T values of i. Let L = log(1/delta) <= T/4, and let J_L be the set of the j in J(gamma) with jDelta >= 2L. By Lemma 33 (y = 2L) n = |J_L| >= (T-2L-K^{52}Delta)/Delta > 0; J_L is again a union of at most m_0 sets of consecutive integers <= T^2, so it is one of at most G sets. All its elements satisfy the hypothesis of (N), and so do those of the sets that remain after the removal of the largest element. So n applications of (N) and Lemma 9.1 give, with G^8 <= e^{Delta/1000},
E N^{(0),delta}_{J_L} <= (G^8e^{-2Delta})^n Cdelta^2 <= C exp(-2L-1.999(T-2L-K^{52}Delta)) <= C exp(-1.997T+2L) <= Ce^{-1.49T}.
The sum over i and over the sets J_L is <= CTGe^{-1.49T} <= Ce^{-T}.

Altogether P*{event of Claim 1} <= Ce^{-T/2}. The only contribution of this order comes from Case 1, the saddles with delta_s < e^{-T/4}, which are only counted. **Claim 1 is proved** (level 2: with (2.1)-(2.7) as given facts). With Section 4 **Claim 2 is proved**.

## 16. Remarks

**Points that decide the validity.** (1) The legs are removed from the largest to the smallest, and r_2(j') <= r_a(j) for j' < j: so the window for the leg j does not disturb the smaller legs. (2) In (R) the unknown size of P_g(B) cancels: the factor e^{a+1} from the conditioning on B^good against the factor e^{-a} in (2.7b). (3) In (N) no box is needed, because the first variation has the size 1/delta (Lemma 35), and l_N delta^{-1} is small against e^{-2Y}; this uses Y >= 2 log(1/delta). (4) The exponent T/2 comes only from the saddles with delta_s < e^{-T/4}, whose expected number is of the order e^{-T/2}.

**Not checked.** The given facts (2.1)-(2.7), in particular Proposition 25 (2.6) and (2.7), which carry the main difficulty for regular saddles; the measurability statement (only the reason in 9.2); novelty and credit.
