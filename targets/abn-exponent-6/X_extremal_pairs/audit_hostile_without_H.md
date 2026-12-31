Curated by Paata Ivanisvili

# N131: small parts and near pairs WITHOUT the hypothesis (H): hostile audit of the unconditional form (second reader)

**STATUS: FINAL.** Started Wed Dec 30, 2026, 9:48 PM PST, finished Wed Dec 30, 2026, 10:17 PM PST.
Target: `n131_near_pairs_blind.md`, frozen copy, md5 a6d70366f304dadc5d9f93fd36ff2232 (209 lines, 32511 bytes). Audited: 1.1, 1.2, 2.0, 2.1, 2.2, 2.4, 2.5, 2.6, 3.1, 3.2, 3.3. Skipped, as allowed: 1.3, 2.3, 3.4, 4.
Also read: the frozen texts [Dec], [D], [NP], [B] (Section 0), the statement of Theorem J++ and its proof, Theorem P (POINT_REFLECTION), the statement of Theorem Rw and Corollary W1 (weighted_reflection), Proposition 6 of the published target abn-exponent-3, the earlier hostile audit of the versions with (H).

## 0. Verdicts

| Claim of the target | Verdict |
|---|---|
| Lemma 0, Theorem 1 (decoupling) | **VALID** |
| Tools (T1)-(T8) | **VALID** ((T8) relative to Theorem P; I verified the mirrors directly, Section 3.3) |
| Lemmas 1, 2, 3 | **VALID** |
| **Proposition M** | **VALID** |
| Lemma C, Theorem on small parts without (H), gain .005(f+f') | **VALID** |
| Near pairs, Theorem 1 without (H), gain .007(d(S)+d(T)) | **VALID** |
| Lemma S, Lemma G | **VALID** |
| Near pairs, Theorem 2 without (H), with the case of equality | **VALID WITH FIXES** (E2, E6: one line each, no estimate changes) |

No fatal issue, nothing that touches an estimate or the logic. Section 5 gives the complete text of all fixes.

**Is (H) used anywhere? NO.** I followed every inequality of the form A(.,.) <= ... of the audited sections. The upper bounds for pairs come only from: Nazarov's inequality with the absolute constant C_0 (T5) [Lemma C, contents on J_{a_1} and on P^{++}, contents on S_1 in 3.3]; the bound with the hull (T6); pairs in which one set is an interval ((T7), A(S,K_T) = |K_T|m(S)); and (T8) for S_1 = K u N with N within 1/4 of K. None of them is a statement on "pairs with fewer components". The constructors needed (H) at two places: (a) contents of far parts, <= (1/2)mu|T_eps|; here C_0 mu|T_eps| is enough, because the contents are only needed as O(eta); (b) the pairs (E,F_k) after the second cut; here T is replaced by the slightly larger set J_{a_1} u P^{++}, and the contents on P^{++} are <= C_0 |P^{++}| |F_R+[-e_2,e_2]| = O(eta^{3/4}) O(eta) = o(eta) by (T5) alone.

**On what do eta_0, eta_* depend?** eta_0 of Proposition M: on M and B only. Theorem on small parts: M = C_r/kappa = C(1+2X), B = C_0(1+2X+2e_1), r = 1/1000 fixed; so **eta_0 depends on X only**, not on the number of components, not on gaps or positions. Near pairs, Theorem 1: M = N, B = C_0(2+2N e_1); so **eta_0(N) depends on N only**. Theorem 2: **eta_*(N) depends on N only** (through eta_0(N), C_N, c_N). S, T, their gaps and hulls enter only in the constants C_e, which disappear in limsup_{t}.

## 1. Order of the constants (checked; no circle)
r = 1/1000, C_0 (Nazarov), C_r (Lemmas 1-3 with s = r/2): absolute. Then X or N. Then kappa, M, B. Then q = q(M), kappa_1 = kappa_1(M). Then eta_0. Then S, T, eta; b = B eta, h_1 = b/q, w = 2b/q, A = q^2/b; p, a_1 (they depend on S, T, but lie in fixed intervals). Then e > 0. Then R_0, C_e (depend on S, T, e). Then t >= 1, F. At the end t -> infinity, then e -> 0.

## 2. Table of the steps (first part)

| Step | What I checked | Result |
|---|---|---|
| Lemma 0, one step | phi = (c/pi)(pi/2+s-cos s), increasing; x > D: g du_J >= 0, dw_J <= 0; x < D-l: [g(q-x)-c/pi]/(...)^{1/2} >= 0 iff q-x >= l/2 = c/(pi g); both sides of h = g abs(Im z)-E[phi] differ by a bounded harmonic function with values 0 | correct |
| Lemma 0, sum of steps | monotone majorants are Riemann integrable for y^{-2}dy, so finitely many steps are enough; g_i > 2c_i/(pi D_i) gives l_i < D_i, so H(0) = 0; H uniformly continuous | correct |
| Lemma 0, kernels | Hoermander's Theorem 4.4.2 with the weight 2 pi tH+2log abs(z); v(0) = 0; mean value on discs of radius r gives (1+abs z)^3; factor (sin/...)^6 gives decay 3 and L^2; type pi(tg'+6k) <= pi tg for t >= 1 | correct |
| Theorem 1, uniformity | majorant of m^k <= shifted majorant; it vanishes for y <= dist(x_0,S_1)-k, so the integrals converge to M_[m](x_0); y = x_0+(y-x)+(x-x_0) | correct |
| Theorem 1, end | only R\S_0 in (R\S) u S_1 is used; S_0, S_1 may touch or be cut out of components of S; S_1 has finite measure | correct |
| (T1), (T2), (T3) | strong Markov property; kernel (xi-y)^2+h^2 >= (xi-y)^2; abs(La theta) <= C/(s''-s'), theta(y) = 0 for dist(y,M) >= s'' | correct |
| (T4) | R any finite union in S, not only a union of components: only the bound on R and delta(S\R,tT) are used. Cutting of components is allowed | correct |
| (T5), (T6), (T7) | T6: one frequency interval, any S, cuts do not matter. T7 = Proposition 6(b) (S an interval, any finite union T, constant uniform in x); it follows also from Theorem P with the one mirror c = (y+x_1)/2 | correct |
| (T8) | Section 3.3; the uniformity argument: F(.+x-x') has on R\S^k at most the norm of F on R\S; S^k scaled by (1+2k)^{-1} satisfies the same conditions; finitely many x' | correct |
| Lemma 1 | (a) from T1, T3, s'' = 2s; {dist > s} n (bounded set) has finitely many components; (b) v = 1, M = {abs(y'-y) >= 3/4}, s = 1/4 | correct |
| Lemma 2 | at most C_r/kappa disjoint intervals, because the sum of the measures is <= f | correct |
| Lemma 3 (i), (ii) | circle bound 3 eta/2, harmonic measure (4/pi)arctan(rho'/eta)^{1/2}, constant 6/pi <= 2; density: all four cases of rho; term with abs(z-x) < 1/12: 144 u_W/pi | correct |
| Lemma 3, sum | u_{V_{k+1}}-u_{V_k} = int u_{V_{k+1}}w_{V_k}; int ((1-t)/t)^{1/2} = pi/2; the intervals with an end point of N give eta #N d -> 0. So C_s does not depend on #N | correct; own numerics: (2u-1)/eta^2 <= 1.6 for one piece, smaller for 2, 4 pieces |

## 2. Table of the steps (second part: Proposition M)

| Step | What I checked | Result |
|---|---|---|
| Step 1, q | (.24,.25) has length .01; the forbidden p lie in at most 2M intervals of length 4 eta+4q; q = c/M and eta_0 <= c/M. q depends on M only | correct |
| Step 1, crossing | .24 > r, so (i) covers all points of S near the cut. A component that crosses the cut has points at all distances near p; excluded by the choice of p. So every component of S other than K lies in S_1, F_R or F_L; K is a component of S_1; x-x_c >= 2q on F_R, <= -2q on S_1 and F_L | correct |
| (2.1) | off tT: (F 1_S)^ = -(F 1_{R\S})^, norm <= 1; g_1, h_R, h_L live on {dist >= r}, so (ii) gives C_e e^{2 pi t(b+e)} | correct |
| (2a), bounded z | window norm N: log N <= C+pi t(b+e) on R off tT-[0,h], type pi(1+2r); Phragmen-Lindelöf with u_{tT-[0,h]}(tz) = t(u_T(z)+o(1)), uniformly in C | correct (the reference should be (T6), not (T7)) |
| (2a), large abs(Re z) | U has the bound pi tB_1+C on R with B_1 = A(S,T)+1 for ALL t >= 1 (limsup plus (T5) for bounded t); harmonic measure 4h/(pi R_0) <= 2h/R_0; R_0 >= 2B_1/r depends on S, T only. No uniformity problem in t | correct |
| (2b) | u_T <= C eta on T\J_r from Lemma 1(a) and u_V <= abs(V)/2 = f'/2: no number of components. T n J_r is contained in J_r, so small parts of T within r of K' (of measure up to eta_0, much larger than eta) are harmless. Far part of X_T: C eta·4 eta^{-3/4} | correct |
| (2b), numbers | a_0 = .186222; (1+2r)X = 1.466292; allowed 1.478; room .0117 for the o(1) | correct |
| (2c) | own derivation in 3.1; identity with all signs also tested numerically (12 digits) | correct |
| (2c), L^2 form | for fixed s = xi-xi_0 the norm in L^2(dxi_0; R\T*); g_0: pointwise for abs(xi_0) <= R_0+1, by U for larger abs(xi_0); 1+3r <= 2x_c-2q; Minkowski on the sides | correct |
| (2c), multiplier | 1_{abs(x)<=w}/(x+i0): bound pi+2Si(pi) = 6.85; the Gauss factor averages it | correct |
| (2d), a_1 | bad a_1: at most 2M intervals of length 3 eta^{3/4}+kappa_1 in an interval of length .0005 | correct |
| (2d), P^{++} | Theorem 1 of Section 1 for the pair (Y,-F_R), Y = J_{a_1} u P^{++}: M_[m] <= (4/pi)C_0 eta/kappa_1 < 2e_2; contents <= C_0·3M eta^{3/4}·M(4 eta+2e_2) <= C(M)eta^{7/4}. (T5) only | correct |
| (2d), price | (T7) on J_{a_1}: abs(F_R) u_{J_{a_1}}; on J_{a_1}\K' u <= (a_1(1+a_1))^{1/2} = .47073; R\T lies in (R\J_{a_1}) u (J_{a_1}\K') because K' is in T | correct |
| (2e) | delta(S_1,tT) = 1-norm(P_{S_1}P_{tT})^2 is symmetric in the two sets | correct |
| Step 3 | D_1 >= f_1-C eta_0 f_1; (abs(T)/2)(D_1+f_2)-.471 f_2 >= (1/2)D_1+.029 f_2; (1/2-.014)·.9 = .437 >= .4; .029-.014 = .015 | correct |
| f_2 or f much smaller than eta | each one-sided bound has the error o(eta), which may exceed its own gain; only the mean is used: gain .007(f+f'+...), error o(eta), and eta = f+f' in the applications. So f_2 << f' is no problem | correct |

## 2. Table of the steps (third part: 2.6, 3.1-3.3)

| Step | What I checked | Result |
|---|---|---|
| Lemma C | M_[m] <= 32C_0/(pi r) = 10.2 C_0/r < 12C_0/r; Q = {dist >= r} has distance >= r/2 from S_1, also if a component of S is cut at r/2; (T5) for (S_0,T+[-e_1,e_1]). No (H) | correct |
| 2.6, removal | u_S <= kappa f on R by continuity; price (1+2X)kappa f = .001 f by (T6); then the same for T with S' (hull S' <= 1+2X). Cuts are allowed in (T4), (T6) | correct |
| 2.6, (i), (ii) for (S',T') | S' n {dist > r} lies in M = C_r/kappa intervals of length 4f <= 4 eta; Lemma C is applied to the pair (S',T'), not to (S,T): f(S') <= f <= eta; abs(T'+[-e_1,e_1]) <= 1+2X+2e_1. K, K' remain components | correct |
| 2.6, end | abs(S)abs(T)-abs(S')abs(T') >= abs(R)+abs(R'); (1/2-.007)(abs(R)+abs(R')) >= 0; -.007+.002 = -.005. eta = 0: Proposition M with every eta > 0, M = B = 1 | correct |
| 3.1 | at most N components beyond r, each of length <= f; abs(T+[-e_1,e_1]) <= 2+2N e_1; -.007(f+f')+.001 eta = -.006 eta | correct |
| Lemma S | alternating series of positive kernels, norm < 1; all distances between A and B decrease; closing: the remaining gap is added, then continuity | correct |
| Lemma G | closing the other gaps does not increase d; R <= 1.015 l_1; Green function and the identity (R^2-xy)^2 = R^2(x-y)^2+a^2 (its integral at x = 0 is R: test); G_J >= .108(l/R)^{1/2} (text: .086); 11e = 29.9 <= 30; g_1 log(30l/g_1) <= .208 l; the case g_1 = .03 l: log 1000 = 6.908 <= 10 log 2 | correct; numerics: true d / bound between 28 and 157 for 16 pairs of intervals, >= 32 for 14 random triples |
| (G1) | monotone in l, then in abs(E); shows ga_S -> 0 | correct (order of the two statements: fix E2) |
| (G2) | the smaller side in S^+ is >= l; l -> l/log(2+l/g) is increasing; so l <= C d(S^+)log(1/d(S^+)) | correct |
| (G3) | a gap with small left side cannot lie to the right of a gap with small right side (the measures would sum to < 1). So K_S exists; only the two unfilled gaps next to K_S count; filled gaps on a small side have total length <= N l^4 | correct |
| (3.1) | scaling: A(S^+,T^+) = abs(K_S)abs(K_T)A(scaled pair), gain .007 min(abs(K_S),abs(K_T)) >= .005; number of components does not grow | correct |
| Case 1 | ga_S ga_T/2 <= .01(ga_S+ga_T) if ga <= .02; equality only if d(S^+) = d(T^+) = 0 and ga_S = ga_T = 0, that is for two intervals | correct |
| Case 2, far part of S | S_1 = S n {dist(.,K_S) <= 1/2}, contents <= 2C_0, M_[m] <= 16C_0/pi < 6C_0; so eps = 3C_0 | correct |
| Case 2, (3.2) | Phi_f: contents of S_f for the transform of Phi 1_{T^+}, error of norm <= 1; S\S_f has a hull <= abs(K_S)+2 <= 4; Lemma S: xi' has the distance abs(T^+ n [xi,oo)) <= mu from the end of J | correct |
| Case 2, end | A(S,K_T) <= abs(K_T)m(S) by (T6); d(S) >= c_N ga^{1/4}/log(1/ga) against C_N(ga log(1/ga))^{1/2}: 1/4 < 1/2, so the exponent 4 in the rule abs(E) <= l(E)^4 is what makes it work | correct |
| Very different gaps, equal long components | S = k pieces of length 1/k, gaps 10^{-5}, 10^{-50}, ...: all are filled, S^+ is an interval, R_S is empty, and the gain comes from the longest filled gap alone. Pieces with abs(E) slightly larger than l^4: not filled, (G2) applies | correct |

## 3. The points that decide the validity, with my own derivation

### 3.1. Separation (step (2c))
Let xi_0 be off T*, and let V(z) = e^{2 pi i x_c tz}. h_R lives on x >= x_c+2q, the rest of F 1_S on x <= x_c-2q. So E = h_R^(t.)V decays downwards: for z = xi-ih, abs(e^{-2 pi i(x-x_c)tz}) = e^{-2 pi(x-x_c)th} <= e^{-4 pi qth}. For the parts g_1, h_L of D the same holds upwards. Both are at most e^{pi t(b+e)} in L^2, by (ii). The big part g_0 (its norm can be e^{pi tA(S,T)}) cannot be controlled by its norm. But off tT its transform is at most e^{pi t(b+e)}, and there it grows upwards only with the rate pi t(1+2r)X_T(xi) (Phragmen-Lindelöf, u_T(xi+ih) <= hX_T(xi)). In words: near xi_0 the function g_0^ behaves as if g_0 lived on x <= (1+2r)X_T(xi_0)/2 <= .739 = .74-.001 <= x_c-q. This is the only place where T* matters: outside J_{a_0} the interval J_r gives X <= 1.4634, and the far parts of T, which carry u_T <= C eta, add C eta^{1/4} at distance eta^{3/4}/2. So D(xi+ih) <= C_e exp pi t[b+2e-2qh] for abs(xi-xi_0) <= w.

Cauchy's formula for Ek in Q_- and Cauchy's theorem for Dk in Q_+ at the point xi_0-i0 give, with the top side of Q_- run to the left and the bottom side of Q_+ run to the right,
 E(xi_0) = -(1/2 pi i)int Ek/(x-xi_0+i0)+R_-, 0 = (1/2 pi i)int Dk/(x-xi_0+i0)+R_+;
the difference is the identity of the text. Sizes: height h_1 = b/q, A = q^2/b. Horizontal sides: b-2qh_1+Ah_1^2 = b-2b+b = 0. Vertical sides: b-2qh+Ah^2-Aw^2 <= b-qh-4b <= -3b, because Ah <= q. (All in units pi t, up to 2e.) The common part E+D enters only at real x with abs(x-xi_0) <= w, all off T, where its L^2 norm is <= 1; the kernel 1_{abs(x)<=w}e^{-pi tAx^2}/(x+i0) is a multiplier with the bound pi+2Si(pi). So the L^2(R\T*) norm of E is <= C+C_e e^{2 pi te}: (2.4). h_1, w, A do not depend on t. No property of the number of components of S or T is used. **The separation argument has no gap.**

### 3.2. The price of a far part, and why (H) is not needed
By (2.4) Phi = h_R^(t.) is a function with spectrum in -tF_R and with L^2 norm <= C_e e^{3 pi te} off T*, and T* = J_{a_0} plus at most M short intervals. T itself (possibly thousands of components) has disappeared. For the pair (Y,-F_R), Y = J_{a_1} u P^{++}: every content is <= C_0·2·eta by (T5). The short intervals P^{++} have a distance >= kappa_1 from J_{a_1}, total length <= 3M eta^{3/4}; decoupling with 2e_2 = 2C_0 eta/kappa_1 gives contents <= C_0·3M eta^{3/4}·M(4 eta+2e_2) = O(eta^{7/4}) there. So Phi has the L^2 norm <= C_e e^{pi t(o(eta)+4e)} off the ONE interval J_{a_1}, and (T7) gives abs(Phi(xi)) <= exp pi t[abs(F_R)u_{J_{a_1}}(xi)+o(eta)] inside. On R\T one has abs(xi) >= 1/2 there, so u <= (a_1(1+a_1))^{1/2} <= .471. Now g = F 1_{S_1} satisfies: g^ is <= e^{pi t(.471 f_2+o(eta))} off tT, and the duality delta(S_1,tT)norm(g)^2 <= int_{R\tT}abs(g^)^2 gives A(S,T) <= A(S_1,T)+.471 f_2+o(eta). As .471 < 1/2 <= abs(T)/2, a far part costs less than its share. The gain 1/2-.471 = .029 is a fixed number, the error is C(M,B)eta^{7/4}; so eta_0 depends on M, B only.

### 3.3. (T8), directly from Theorem P
Theorem P (POINT_REFLECTION, published target abn-exponent-4): S, T finite unions, x_1 an interior point of S. A mirror c is right-admissible if z in S, z > c implies 2c-z in S. If all points of R\S are carried to x_1 by boundedly many admissible steps (locally uniformly), then A_{x_1}(S,T) <= |T|u_S(x_1), and the same bound holds for every x in S that is carried to x_1. Its proof is a determinant argument for the one pair (S,T); no other pair occurs, T is arbitrary.
Let S = K u N, N within 1/4 of K, |x_1| <= 1/4, a = 1/2+x_1, a' = 1/2-x_1, h = min(a,a') >= 1/4. *For v in [1/4,1] c = v/2 is right-admissible, c = -v/2 left-admissible:* z in K, z > c goes to [v-1/2,c), in K; z = 1/2+s, 0 < s <= 1/4, goes to v-1/2-s >= -1/2 and < c, in K. *Steps for y = 1/2+s off S:* s <= a': v = a+s <= 1 carries y to x_1. a' < s <= 1+a: v = max(h,s-a) carries y to -1/2-u with 0 < u = s-v <= a, then v' = a'+u in [h,1] carries it to x_1. s > 1+a: v = 1 lowers the distance by 1. The left side is the mirror image. *Points of S:* N is carried to 0 by s <= 1/2; x in K with |x| >= 1/4 is carried to 0 by c = x/2. So A_x(S,T) <= |T|u_S(x) for |x| <= 1/4 and <= |T|u_S(0) for all other x in S. With the uniformity argument of the text this is (T8). QED
*Second source for (T8).* Corollary W1 of weighted_reflection (same target): e_L, e_R <= 1/4, l = 1 satisfy (W1) 3/8 <= 1/2 and (W2) 3/4 <= 1+2g; so A(S_1,T) <= |T|m(S_1) for every finite union T. This is enough for Step 3, because for 1/3 <= |x| <= 1/2 Lemma S gives u_{S_1}(x) <= ((1/6+eta_0)(5/6+eta_0))^{1/2} < .4, so the maximum is attained in |x| <= 1/3, where Lemma 3 holds.

### 3.4. Case 2 of Theorem 2
Let ga = ga_S >= ga_T, D = d(S^+)+d(T^+) < 2ga/c. Then S^+, T^+ are intervals up to mass mu = O(ga log(1/ga)), and the filled length ga is not paid by D. The payment comes from d(S) itself: the longest filled gap E has |E| >= ga/N and l(E) >= |E|^{1/4}, so by Lemma G d(S) >= c_N ga^{1/4}/log(1/ga). On the other side T is replaced by the interval K_T: price sup of the contents of R_T = T^+\K_T in the pair (T^+,S). Points of R_T at distance >= 1 from K_T: decoupling and (T5), O_N(mu). Points nearer than 1: after removal of the frequencies in S beyond distance 1 of K_S (contents O_N(mu)) the hull of the rest is <= 4, and u_{T^+} <= (2mu)^{1/2} there. Total: A(S,T) <= (1+ga)(1-d(S))/2+O_N((ga log(1/ga))^{1/2}) < 1/2 for small ga. No pair with fewer components is used: A(S,K_T) is a pair with an interval.

## 4. Remarks of the auditor (short proofs; not needed for the verdicts, no second reader)
1. *Where the new form is really stronger.* The published theorem on two intervals (targets/abn-exponent-4, part E, computer-assisted) settles every pair in which one set has at most two components. A pair with at most 5 components is always of this kind. So (H) was already known for #S+#T <= 6, and the near-pairs Theorems 1, 2 were unconditional there; the new form gives something new from #S+#T = 7 on, and it does not use the theorem on two intervals. For the Theorem on small parts the gain is larger, because there eta_0 does not depend on the number of components at all.
2. *Compact sets.* Because eta_0(X) does not depend on the number of components, one gets: let S, T be compact, K in S in K+[-X,X], K' in T in K'+[-X,X], |K| = |K'| = 1, |S\K|, |T\K'| <= eta_0(2X)/2. Then A(S,T) <= |S||T|/2. (K need not be a component.) Proof: S_h = S+[-h,h] is a finite union, |S_h| -> |S|; the component K_h of S_h that contains K has a length lambda >= 1, and |S_h\K_h| <= |S_h|-1 <= eta_0(2X) for small h. Scale by 1/lambda and apply the Theorem to (S_h,T_h): A(S,T) <= A(S_h,T_h) <= |S_h||T_h|/2 -> |S||T|/2. With (H) this could not be stated.
3. *Size of eta_0.* The conditions on eta_0 are: M eta <= c (cut), eta^{1/4} <= c/(MB) (w <= eta^{3/4}/2), M^3 eta^{3/4} <= c (contents on P^{++}), eta <= c (rest). So eta_0(M,B) = c(MB)^{-4}, hence eta_0(X) = cX^{-8} and eta_0(N) = cN^{-8} are possible, and eta_*(N) is also at least a power of 1/N. (Own count.)

## 5. Issues and fixes (complete texts)

- **E1 (cosmetic), (2a).** "As in the proof of (T7)" should be "As in the proof of (T6), or of (1.2)".
- **E2 (to be fixed, one line), (G1).** As written, log(1/ga_S) needs ga_S < 1; at this point one knows only |E| <= l(E)^4 <= 1/16, ga_S <= N/16. New text: "The longest filled gap has |E| >= ga_S/N and l(E) >= |E|^{1/4}. Since l/log(2+l/g) increases in l and g^{1/4}/log(2+g^{-3/4}) increases in g, Lemma G gives d(S) >= (1/40)(ga_S/N)^{1/4}/log(2+(N/ga_S)^{3/4}). So ga_S -> 0 as eta_* -> 0; and for ga_S <= 1/2 the right side is >= c_N ga_S^{1/4}/log(1/ga_S)."
- **E3 (to be added), (T8).** The direct proof of Section 3.3, or the citation of Corollary W1 as a second source. Then the reader sees that no hypothesis on other pairs enters.
- **E4 (cosmetic), Step 1.** Add: "A component of S other than K that has points with dist <= p-2q and points with dist >= p+2q would have points at all distances in between. So each component of S other than K lies in one of S_1, F_R, F_L."
- **E5 (cosmetic), 1.2, Lemma C, 2.6.** Add: "Cuts may produce isolated points; they are removed (null sets, no exponent changes)."
- **E6 (cosmetic), (3.1).** Add: "for eta_* so small that |S^+\K_S| <= eta_0(N)|K_S| and |K_S| >= 5/7, and the same for T; .007·5/7 = .005."
- **E7 (cosmetic), Lemma 3, line 2.** "by (T1)" means the bound u_S <= |S|/2 that is quoted in (T1).
- **E8 (cosmetic), wording in the paper.** "Unconditional" means: without (H). The theorems are relative to Theorem P (or Corollary W1) for (T8), Proposition 6(b) for (T7), Nazarov's inequality, Hoermander's theorem and u_S <= |S|/2.

Fatal: none.

## 6. Numerical checks (own code, folder `n131_near_pairs_uncond_audit_code/`; no proof uses them)
- `constants_lemmaG.py`: a_0 = .186222, (1+2r)X_{J_r}(1/2+a_0) = 1.466292 (text: <= 1.4663), allowed 1.478; (a_1(1+a_1))^{1/2} = .470730; |J_{a_1}| = 1.3734. Lemma G for 16 pairs: true d / bound from 28 to 157; `lemmaG_three.py`: 14 random triples, both gaps, quotient >= 32.
- `lemma3.py`: s = .05, eta = .12, .06, .03, one, two, four pieces on one or two sides: (2 max u-1)/eta^2 between .11 and 1.6, decreasing in the number of pieces.
- `step2_rates.py`: delta(S,tT) with 90 digits, t = 8 and 16, 7 examples (far parts .1, .2 at p = .25 to .8): the far part of S raises the growth rate by at most .08 f (claim: .471 f).
- `separation_exact.py`: exact supremum of |h_R^(t xi)| over all F with norm 1 off S (linear system, 140 digits), t = 20, 40, S = K u [.75,.85] or K u [.75,.95], T = K' and two T with far parts: off J_a (a(1+a) = 1/(16p(1+p)), half length .671) the exponents are <= .023 f at t = 40, the slopes in t are <= .065 f and become smaller with the distance; at the end of K' .21 f to .28 f (slopes .33 f to .37 f; limit claimed <= .447 f). So (2.4), (2.5) are confirmed on true extremal functions.
- `T8_random.py`: 36 random T (2 to 4 components, |T| = 1) and three S = K u N: no T beats the interval (difference of the rates <= -.04); `reflection_vector.py`: the vector form of the reflection inequality behind Theorem P (Gram matrices of the parts F_j) for 7 admissible steps, N = 2, 3, t = 10, 20, 30: always satisfied; an inadmissible step violates it clearly.
- `contour_and_many_pieces.py`: the contour identity of (2c) with all signs, 12 digits; multiplier bound 6.845 <= 6.846; 10 random pairs with 3 to 6 small pieces in each set: the bound of the Theorem on small parts holds with the margin .5(f+f').

## 7. Not checked
- The proofs of the quoted inputs: Theorem Rw and Theorem P (I read the statements and the proof of Theorem P, and tested the inequality numerically), Corollary W1, Proposition 6 (read, not audited again), Nazarov's inequality, Hoermander's theorem, u_S <= |S|/2.
- Sections 1.3 (Corollary 2), 2.3 (Lemma 5; it is not used), 3.4, 4 of the target, and its programs.
- The three remarks of Section 4 of this report have no second reader.

## 8. Two paragraphs
**Does it answer the question of the sheet?** No, it is a partial result. The sheet asks whether A(S,T) <= |S||T|/2 (exponent pi) holds for all sets of finite measure. Now it is proved, without any hypothesis on other pairs, (a) for all finite unions that are an interval plus small parts in a bounded region (smallness depends only on the size of the region), with the gain .005(f+f'), and (b) for all pairs with at most N components whose defects are <= eta_*(N), with strict inequality unless both sets are intervals. Open: pairs with max{d(S),d(T)} > eta_*(N) in which both sets have at least three components (if one set has at most two components, the published theorem on two intervals applies). (H) is still needed for the extremal pairs (Theorem 3 (b), (c), existence), which are statements on a minimal counterexample.

**Novelty and credit.** Two short searches (30 December 2026). If one set is an interval, the sharp inequality is due to Abreu and Speckbacher (arXiv:2607.19192), its stability to Zelent (arXiv:2610.01299); extremal sets for that problem: arXiv:2607.20965. I found nothing on pairs in which both sets have several components, beyond this project. The plan (cut, small parts, removal of light parts, filling of tiny gaps) and the forms with (H) are due to the constructors A and D; the reflection tool behind (T8) to A; decoupling to D. New in the target: Proposition M, that is, the separation step (2c) with a locally valid growth rate, the replacement of T by an interval plus short neighbourhoods, and so the removal of (H).
