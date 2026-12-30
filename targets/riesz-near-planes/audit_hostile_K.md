Curated by Paata Ivanisvili

# Hostile audit of Theorem K*, Theorem 2 (Liouville), Corollaries K1, K2 (N041/N045 circle)

Text audited: EX/n045_EK_audit_version.md (md5 f46966753aa2de1f1540f34464afe2de). Uses [L] = constructor_E_L_v2.md (md5 9879e221...) and Theorem N.
Started 2026-12-30 09:43 PST, finished 09:59 PST. No blind report and no blind input on this target was opened.

## 0. Verdict table (final, 09:59 PST)

**Overall: VALID WITH FIXES, all of them cosmetic (Section 3). No gap.** The statements of Theorem K*, Theorem 2, Corollaries K1, K2 are proved as they stand.

| Claim | Verdict | Remark |
|---|---|---|
| [L] version 2: my six fixes | all included, correctly | K* uses only parts that I found valid; no circle |
| Lemma 1.1, 1.2, Lemma 1.3 (reduction) | VALID | point (viii) checked |
| Lemma 2.1 | VALID | |
| Lemma 2.2 | VALID WITH FIXES | remainder rho^4 (Fix 2); a shorter proof in Section 5 |
| Lemma 2.3 | VALID | |
| Section 3: failing balls, (3.3), (3.4), (3.5), (3.6), densities | VALID | points (i), (ii) checked |
| Section 4: (4.1), (4.2), Lemma 4.1 | VALID WITH FIXES | T >= 60 in place of T >= 10 (Fix 1); point (iv) checked |
| Section 5 | VALID | points (v), (vi), (vii) checked; (5.3) also numerically |
| **Theorem 2** | VALID WITH FIXES | only through Fix 1 and Fix 2; statement unchanged |
| **Theorem K*** | VALID WITH FIXES | only through Theorem 2; the reduction in Section 1 needs no change; statement unchanged |
| **Corollary K1** | VALID | given Theorem K* |
| **Corollary K2** | VALID | given Theorem K* and the facts on [C] quoted in [L] |
| 6.1, last part | sketch, as declared | not audited |

## 1. Log of the steps

### Step 1 (09:49 PST). [L] version 2, and what K* uses from it

I compared [L] version 2 (md5 9879e22183cf9c48600a5c1e7f0d22d0) line by line with the version I had audited (md5 ce9a20ff...). All six fixes are built in, in the form I had written: Fix 1 (majorant n'_j, new constant p after d_1 and before N), Fix 2 (measurable "exceptional"), Fix 3 (ball B(z_0,C r_0) in K(b)), Fix 4 (admissible, tame, Corollary L2, counterexamples in 6.1), Fix 5 (c_j -> c_lambda), Fix 6 (three wordings). Nothing else in the proofs was changed.
The text EK uses: Theorem K(a) and (NM), Lemma 1.1, Section 2 (identities, Proposition 2.1), Lemma 4.2 (i)-(v), Proposition 5.3 Steps 1 to 4, the convention "tame". I had found all of these valid (Lemma 4.2 with Fix 5). It does not use Proposition 4.4 for n = k, Theorem K(b), Theorem L. For (NM) it needs K(a), i.e. Proposition 4.4 for n = m, valid with Fixes 1, 2. No circle: none of these uses K*.

### Step 2 (09:49 PST). Section 1 (reduction to Theorem 2)

* **Lemma 1.1: OK.** (1.1): in the unit r' of Step 1 of [L], 5.3, the shell of radius r_i gives p^{-s}r_i[nu(B(z_j,r_i))r_i^{-s-1}] <= C r_if_i; sum_{i_2<=i<i_1}p^i4^{-(i_1-i)} <= C(4p)^{i_2}4^{-i_1} -> 0; i < i_2: C eps_j; back in the old unit the factor is ~ r' <= 1. Shells between r' and q: masses 4^{-(d+2)l'}nu_j(B(y_j,q)), d+2 > s. The formula for c: F'(x') = (r_j^s/m)[c_j-int(1_{|y-z_j|>r_j}K(z_j-y)-1_{|y|>1}K(-y))dnu_j] = -(r_j^s/m)F_j+O(r_j^s). c' is bounded also if sigma != 0 (lambda != 0 is enough). So |F_j| <= C r_j, against F_j -> c'x_*|x_*|^{k-s-1} != 0. c_j -> 0 is right here because V contains 0. OK.
* **1.2: OK.** The stopping procedure: radii double, <= tau_j, total way <= 2K_jtau_j = tau_j^{1/2}/4. rho_j(x_j) < 1/2, so fl_k = omega there. **The hypothesis of Theorem 2 is satisfied by the limit:** every x in supp lambda is a limit of points of supp nu_j (rescaled), these lie in B(x_j,K_jr_j) for large j, and for t > 2, tr_j <= 1/2, fl_k < omega; t = 2 by continuity. sigma = 0 since k+eta < s+1. lambda != 0 since fl_k(S) = omega is small.
* **Lemma 1.3: OK.** (i)-(iv) of [L], Lemma 4.2 need only 1.1(a),(b),(c) with sigma = 0 and Theorem N; the a priori bound a(q) <= h_j^{-2}C_q holds in Z by 1.1(a). Gain C_3r_*^{s+1-k}, s+1 > k. The iteration goes UP in scale from t = 2, where the hypothesis holds, so h_0(S^{x,2}) = 0. 0 in W: Lemma 1.1 at the places (x_j',Qr_j). OK.

### Step 3 (09:50 PST). Section 2 (planar states at small scales)

* **Lemma 2.1: OK.** Normalization Phi_j(0,1) = 1, Phi_j(0,1/j) >= 1/2. F_j = U_j-U_j' is bounded in L^1 (U_j mean 0 and bounded in H^1; the potential of a mass <= C is bounded in L^1_loc), so grad F_j is bounded inside; energy of lambda_j in B(0,5/8) from testing with eta^2U_j; Theorem N gives strong convergence. Second blow-up: Phi(0,.) is monotone, limit phi_0 >= 1/2, so d_rho U_0 = 0; radial test functions give lambda_0 = 0; U_0 even, L_a-harmonic, constant on rays, hence constant. Contradiction. No use of (NM), of planarity of blow-ups or of any density. (|x-z| <= R: Phi(x,2R) <= C Phi(z,3R).) OK.
* **K compact: OK**, and sigma = 0 is preserved: fl_k(S^{0,t}) <= omega_1 for all t >= 1 gives m_t(0) <= C t^{k+eta}, k+eta < s+1, so the tails are uniformly small.
* **Lemma 2.2: OK**, attack point (iii). f_S is non-decreasing and right continuous (closed balls), so the maximum of r^{-tau}f is attained; r^{-tau}f -> 0 for each S_j since g < alpha = g(O) (here (NM) and [L], Proposition 2.1 are used, for the limit states in Z as well: (NM) is a statement about Z, which is closed). f <= C on K, so r_j -> 0. Exponents: tau <= tau'+1/2 gives g' >= g-1/4; one factor r per change of the cut-off pays 2(g-g') <= 1/2. The remainder of tau(z,r) is C r^4; for alpha near 2 it is not <= C r^{2g+1/2}, only <= C r^{2g} (g < 2); harmless since A_j -> infinity. The antisymmetric term: r^{-s-2g}r^{s+2g'} >= r^{-1/2}, integrable. w_j -> 0 at both ends in case (b), so its variation on [r_j/Q,Qr_j] tends to 0; in case (a) the total mass <= C of the limit measure leaves windows of small mass near q_i -> 0 or infinity. Both cases give a blow-up homogeneous of degree tau/2, not an integer: contradiction. Uniformity over K: S_j varies in K. At most about 4 alpha+4 < 20 induction steps, so 400 -> 200 is enough. OK.
* **Lemma 2.3: OK.** int mu_rho^2 dlambda <= C rho^{2alpha-2eta} (2-2s+2k = 2alpha), exponent -k-alpha+(s-1)+2alpha-2eta = -2eta. OK.

### Step 4 (09:50 PST). Section 3 (failing balls, (3.3), representation, densities)

* (3.1): compactness of the planar states with fl_k <= omega_1; E up to radius 4000 is bounded there. OK. rho(x) <= 2 after shrinking the hypothesis. 3.1 OK.
* **3.2, support not all of R^k: OK.** If p is not in E, q the nearest point of E, a = |p-q|: in S^{q,a} the ball of radius 1/2 around (p-q)/a (length 1) has mass 0, against (3.1) if fl_k <= omega_1. So rho(q) >= a, p in B(q,rho(q)). Holes of the support are covered by failing balls centred IN the support; every point outside all B_i is in E with rho = 0. Vitali with bounded radii. OK.
* **(3.3): OK**, attack point (i). Good p: fl_k(S^{p,t}) < omega_1 for ALL t > 0, so (3.2) with t ~ |y-p| gives |V(y)-V(p)| <= C'|y-p|^{alpha-eta}; N parts: N(L/N)^{alpha-eta} -> 0 exactly because alpha-eta > 1. V is continuous on R^k (Lemma 2.1), so V([x,z]) is an interval. OK.
* **(3.4): OK**, attack point (ii): number of B_i of size 2^{-j} along a segment <= C(1+L)2^j (tube, disjoint balls); sum 2^{j(1-alpha+eta)}. The growth of th(c_i) enters only as (1+|x|)^{2eta} from 3.1 (compare m at the scale |x-0'|). OK.
* **(3.5): OK.** U-P[V] = O(|X|^{alpha+2eta}), next homogeneous degree alpha+1. c_0 = 2 alpha c_1. **(3.6): OK:** (-Delta)^{alpha/2}g has the singularity |u|^{1-alpha} at 0 and decay |u|^{-k-alpha} at infinity (s+1 > k), mean 0; needs 1+2eta' < alpha. th_0 > 0: 3eta < alpha-1. Iteration: X_{i+1} = C(2+X_i)^{1/4}, eta'_{i+1} = eta'_i/4, fixed x, i -> infinity: th <= C th_0. (t >= 2 holds since t^{alpha-1-2eta'} >= 2.) OK.

### Step 5 (09:51 PST). Section 4 (counting pairs)

* **(4.1): OK.** Balls B_l with rho_l >= t: density lambda(E_l)/|B_l|, total mass of the E_l of size 2^{-j} near y <= C2^{-j(k-eta)} because all of them lie in one ball around one centre c_{l'} in E and (3.7) holds from rho(c_{l'}) on; sum_j t^k2^{j eta} <= C t^{k-eta}. Balls with rho_l < t: one ball of radius Ct around one c_{l'}. This is why the random points x^# are needed: lambda itself has no upper bound C r^{k-eta} below the failing scale. OK.
* **(4.2): OK.** Deviation of [x,z] from the line through z and c_i: 2t.5rho_i/(t-5rho_i) <= 13.4rho_i for t > 20rho_i. Near case: rho_i^{2k-4eta} <= rho^{k+1-2eta}rho_i^{k-1-2eta}. OK.
* **Lemma 4.1: OK**, attack point (iv). Case 1 (x in B(c_i,100rho_i), rho_i >= rho): Lemma 2.3 for S^{c_i,rho_i} in K (fl_k <= omega_1 for t >= 1, equality at t = 1); scaling rho_i^{1-k-alpha}m^2.rho_i^{1-s}m, exponent k+1-3eta >= k+b since alpha-1 < 1. Case 2: rho_l, rho_j < rho; |x^#-z^#| <= 21rho; a ball B_i with rho_i >= rho cannot meet [x^#,z^#], since |x-c_i| <= 10rho+21rho+5rho_i <= 36rho_i. The pair (x^#,z^#) has the law lambda^# x lambda^# (independent choices). rho-integrals: int_{rho_l}rho^{-alpha-eta} needs alpha > 1-eta; int_0 rho^{1-alpha-2eta} needs alpha+2eta < 2. OK. (b): only Case 2 because rho_i <= 2 < T. OK.
* **Cosmetic:** all c_i must lie in B_{3R}: |c_i| <= 2R+16T+70, so with R >= 20T one needs T >= 18, not T >= 10; see Fix 1.

### Step 6 (09:51 PST). Section 5

* **5.1: OK.** Compactness of {S' in K: fl_k(S') = omega_1}; I_alpha = 0 lambda''-a.e. gives homogeneity of degree s-1+alpha = k about almost every point, so lambda'' = cH^k on R^k, fl_k = 0. Scaling checked: I_alpha gives rho_i^{k+a-2}(rho_i^{1-s}m)^2 = rho_i^{-s}m^2 (a = s-k), rho^{-k-alpha}drho gives rho_i^{1-k-alpha}, dlambda gives m; -s+1-k-alpha = -2k. OK.
* **5.2: OK.** t^{-k-e}N_t is upper semicontinuous and -> 0, so the supremum over t >= R_1 is attained; if there are only finitely many failing balls, R = R_1. Order: T first, then R_1(T), then R. OK.
* **5.3: OK**, attack point (v). For fixed g < alpha, Lemma 2.2 for finitely many states S^{x,2} (R fixed) gives means of int chi W_g(z,.)dlambda <= C_Rrho^{2alpha-2eta'-2g} -> 0 with eta' < alpha-g. The M-term is bounded for all g <= alpha by the same integral (rho^{-2g} <= rho^{-2alpha} for rho <= 1), factor (rho/R) from chi(z)-chi(x) and antisymmetry. Then g -> alpha: left side continuous in g for fixed r, right side Fatou. OK. It is essential that the limit g -> alpha is taken after r' -> 0; the text does this.
* **5.4: OK**, attack points (vi), (vii). (5.3) derived again: U_f is homogeneous of degree alpha about every z in R^k; Green's formula, U_f = 0 on {y = 0}. Powers of T: second term T^{1-alpha}; G_1: -k-1-alpha+1+a+k+1 = 2-2alpha; G_2: s-k-1-alpha+1+alpha = a, times sum t_j^{1-alpha}(1+t_j/R)^e <= C T^{1-alpha}: 2-2alpha. (5.4): cone of opening rho_i/t'; near balls |c_i| <= 8R: C rho_i^{k-1-2eta}t; far balls: R^kd^{1-k}N^b(B_{2d}) <= C R^{-e}d^{1+e}N_R. "d <= 4t" and "t' <= 3t" need t >= 60 (Fix 1). OK.
* **5.5: OK.** Bounded overlap: disjoint balls of comparable size, constant C_Q. c_3 depends on Q, c_1, not on T. c_3N_R <= C(T^{1-alpha}+T^{2-2alpha})N_R+(C_T/R)N_R. OK.

### Step 7 (09:51 PST). Independent tests

* **(5.3), (3.5) numerically** (n045_EK_audit_code/check_identity_5_3.py): k = 1, V a sum of two Gaussians, U = -|y|^alpha+P[V], lambda from (3.5) with c_0 = 2alpha; no zero field is needed for the identity. alpha = 1.5, r = 0.7: -2.169973 = -2.169975; alpha = 1.5, r = 1.8: -1.295306 = -1.295333; alpha = 1.25: -0.456186 = -0.456160; alpha = 1.8: -1.5598 = -1.5572. Both parts of the right side are of the size of the sum, so signs, factor 1/2 and c_0 are right.
* **Periodic case, own short proof of Theorem 2 (no counting).** Let lambda be periodic, average over z in a period cell with dlambda. The mean of M(z,r) is exactly 0, so by (2.7) the mean w_g(r) of W_g(z,r) is non-decreasing; w_g(0+) = 0 for g < alpha by Lemma 2.2; so w_g >= 0, and w_alpha >= 0 is non-decreasing. V is bounded, so by (5.3) w_alpha(r) = O(r^{-alpha}) in the mean as r -> infinity. Hence w_alpha = 0, I_alpha = 0, lambda = c dx. This confirms the mechanism, the exponent alpha and the role of the order r' -> 0, g -> alpha.
* **Layers of (k-1)-planes** (periodic zero field, flat from far away): there W_alpha(z,r) ~ -c r^{-2} for r -> 0 (degree alpha-1 instead of alpha), so w_alpha(0+) = -infinity and there is no contradiction. So (NM) is indispensable, exactly in Lemma 2.2.
* **Half-space with density x_+^{1-alpha/2}** (zero field, contact set of the thin obstacle problem): fl_k(S^{x,t}) does not become small for t -> infinity; not covered by the hypothesis. Consistent.
* **One bounded hole:** V-V(E) solves (-Delta)^{alpha/2}V = -c in the hole and vanishes outside, so it is of one sign and has a nonzero coefficient of dist^{alpha/2} at the edge (Hopf), i.e. a force on the edge: not a zero field. Consistent with Theorem 2; this is the case N_R = const.
* **Sparse or dense families of failing balls:** the choice (5.1) works for every growth of N_t between bounded and t^k; the exponent b > 3eta leaves room; no lower bound for rho_i is used. OK.

### Step 8 (09:51 PST). Corollaries K1, K2

* **K1: OK.** m_r(x) <= C(r/r_0)^{k-eta}m_{r_0}(x), m_{r_0}(x) <= C m_{r_0}(z_0), D <= C r^{-s}m_r. Field: shells C r^{-s}m_r <= C r^{k-s-eta}, eta < k-s; at points off the support use the nearest point of the support as centre. The field is the normalized one (the constant vector c_nu subtracted).
* **K2: OK.** Laws of [C] are tame ([L], Corollary L2, proof), 0 in supp nu, theta_nu(0,1) = 1, so D(0,2) >= 2^{-s}. K1 with r_0 = R, x = z_0 = 0, r = 2: 2^{-s} <= C R^{-(k-s-eta)}(D+A)(0,R). It is even enough that (D+A)(0,R) stays bounded. A(0,R) <= C sup_{r>=R}D(0,r). Take eta = (k-s)/2. The m-plane part is [L], Theorem K(a). OK.

### Step 9 (09:59 PST). Second reading of the whole text, and one more independent proof

* Read again line by line, all powers recomputed: scaling in 5.1 (m^3rho_i^{-2k}), Case 1 of Lemma 4.1 (rho_i^{k+1-3eta}), (4.1), (4.2), G_1 and G_2 (both T^{2-2alpha}), (5.4) for |c_i| <= 8R and for |c_i| > 8R, the exponent of th in 3.4 (about 1/100, the text allows 1/4). The constants C in 4.1(b) and 5.4 do not depend on T, R; the order of choice is eta, omega_1, (Q,c_1), T, R_1, R. No new point.
* **Special case V = const on E, any number of holes, own proof without counting.** Then M(z,r) = 0 for every z in E, so W_g(z,.) is non-decreasing at every single z in E. For almost every z and g < alpha, W_g(z,0+) = 0 (Lemma 2.2), so W_g(z,r) >= 0, and W_alpha(z,r) >= 0 for g -> alpha. On the other side V-V(z) is bounded, so by (5.3) the means of W_alpha(z,.) are O(r^{-alpha}); hence W_alpha(z,.) = 0, I_alpha = 0, lambda = c dx. So the count of failing balls is needed only because V may take different values on different parts of E. This agrees with the structure of the proof.
* **Consistency with a known theorem.** Jaye and Nazarov (arXiv 1309.6661, Theorem 1.4): the support of a reflectionless measure (growth condition for all balls) is nowhere dense in R^d. For k = d Theorem K* says that a place close to Lebesgue measure stays so at all smaller scales, so the support would contain a ball; so such a place does not exist for these measures. No conflict; for k < d the two statements do not meet.

## 2. Answers to the four extra questions

1. **(NM) for limits.** (NM) is a statement about the closed set Z, so it holds for every limit used: the states S_j in Lemma 2.2 (g(O) = alpha), the limit S in 1.2, S'' in 5.1. It is needed at one place only, "r^{-tau}f(r) -> 0" in Lemma 2.2 (typical dimension k). The contradictions in Lemma 2.2 (tau/2 not an integer) and in 5.1 (degree k) do not need it. It comes from [L], Theorem K(a), which rests on Proposition 4.4 for n = m with the two corrected steps.
2. **Failing balls when supp lambda is not R^k.** Correct (3.2, Step 4): the centres c_i lie in the support, every hole of diameter a lies in a ball B(q,rho(q)) with q in the support and rho(q) >= a, and every point outside all B_i is a point of the support with rho = 0. (3.2), (3.3), (4.1), (4.2) are stated and proved for arbitrary points of R^k where this is needed.
3. **Is "t >= 2 for all x in the support" satisfied by the limit in 1.2?** Yes (Step 2): by (1.2), with K_j -> infinity and r_j -> 0; the stopping procedure is there for this purpose. The threshold is omega <= omega_1.
4. **alpha > 1.** Used in (3.3) (N^{1-(alpha-eta)}), (3.4) (sum 2^{j(1-alpha+eta)}), (3.5)/(3.6) (1+2eta < alpha), the iteration for th (exponent eta/(alpha-1-2eta')), Lemma 4.1(a), G_2 and (5.4) (1-alpha+e < 0), and T^{1-alpha} in 5.5. In each case s is fixed, eta <= (alpha-1)/100 is chosen after s, and the constant is finite; it tends to infinity as s -> k from below (alpha -> 1), with T of the size exp(C/(alpha-1)). Lemma 4.1(a) and 1+2eta < alpha use alpha < 2 as well (eta <= (2-alpha)/100), so the constants also blow up as s -> k-1 from above. **No uniformity in s is claimed, and none is proved.** The text should say so (Fix 3).

## 3. Fixes (exact text)

**Fix 1 (cosmetic, Section 4, first paragraph).** Replace "T>=10 is a large number" by "T>=60 is a large number". Reason: |c_i| <= 2R+16T+70 <= 3R in Lemma 4.1 needs R >= 20T and T >= 18; "|z^#-c_i| <= 3t" in the proof of (5.4) needs t >= 30, "d <= 4t" there needs t >= 60 (from 5d/8 <= 2t+30). Nothing else changes, since T is chosen large anyway.

**Fix 2 (cosmetic, proof of Lemma 2.2, energy estimate).** Replace "+C rho^{2g+1/2}<=C A_jrho^{2g}" by "+C(rho^{2g+1/2}+rho^4)<=C A_jrho^{2g}, and the last two terms are o(A_jrho^{2g}) for rho<=1, because 2g<4 and A_j->oo; for fixed j they are o(rho^{2g}) as rho->0". Reason: for alpha > 7/4 the exponent 2g+1/2 may exceed 4, and the term r^2 in tau(z,r) gives only rho^4.

**Fix 3 (addition to Section 0).** "All constants depend on s and d; they are not bounded as s tends to an integer from either side. They come from compactness arguments and are not explicit."

**Fix 4 (cosmetic, Lemma 2.1).** Add: "Theorem N is applied in R^d to lambda_j|B(0,3/4), regarded as a measure on R^k in R^d; the normal components of K(x-y) vanish on R^k, so G is tangential."

Fix 5 (optional, a shorter end of the proof of Lemma 2.2) is written out in Section 5.

## 4. The points that decide the validity

1. **(3.3):** at every point outside the failing balls V is flat to an order alpha-eta > 1, so V can change only inside failing balls. This converts the oscillation of V into a count of balls.
2. **(5.2):** the averaged energy int chi W_alpha(z,r)dlambda is, up to (C_T/R)N_R, at least the total cost c_2N_R of the failing balls. It needs the starting value 0 at small scales, i.e. typical dimension k with a uniform exponent (Lemma 2.2), and the antisymmetry of M.
3. **(5.3)-(5.4):** the same quantity at the scale T is at most C T^{1-alpha}N_R, because |V(x)-V(z)| at distance T is at most the number of balls seen, and (5.1) controls the balls far away. T large gives N_R = 0.
I derived all three again (Steps 4 to 6), tested the identity behind the third one numerically, and proved the periodic case separately.

## 5. A simplification of Lemma 2.2 (own argument, confirms attack point (iii); 09:53 PST)

The alternatives (a), (b) and Helly's theorem are not needed. For fixed j integrate (2.7) of [L] over (rho_0,1) against chi dlambda_j:
2 int_{rho_0}^1 int chi rho^{1-s-2g}I_g dlambda_jdrho = int chi W_g(z,1)dlambda_j - int chi W_g(z,rho_0)dlambda_j + 2g c_0 int_{rho_0}^1 rho^{-s-2g} int chi M dlambda_jdrho.
The first term is <= C (E(z,2) is bounded on K), the last one is <= C (exponent 2g'-2g >= -1/2), and the second one tends to 0 along a sequence rho_0 -> 0 because g < alpha. So the whole I_g-integral is <= C, uniformly in j, not only <= C A_j. Hence at the scale r' = r_j itself, where int chi mu_{r_j}^2dlambda_j = A_jr_j^{2g}, the I_g-part over [r_j/i',i'r_j] is O(1) = o(A_j) for every i', and Steps 4 and 5 of [L], Proposition 2.1, apply at once: the blow-up is homogeneous of degree tau/2, not an integer, contradiction. I recommend this version.

**Fix 5 (optional).** Delete the text from "Let F_j(q')=" to "is o(A_j), i'->oo." and write: "For fixed j integrate (2.7) of [L] over (rho_0,1) against chi dlambda_j and let rho_0->0 along a sequence with int chi W_g(z,rho_0)dlambda_j->0 (g<alpha). As int chi W_g(z,1)dlambda_j<=C on K, the right side of (2.2) is in fact C/A_j. So at the scale r'=r_j, where r'^{-tau}f_{S_j}(r')=A_j, the I_g-part over [r'/i',i'r'] is at most C=o(A_j) for every i'."

## 6. What the result answers; novelty

*Sheets.* Theorem K* and its corollaries answer none of the questions N041, N045 for a new pair (s,d). They complete the picture near k-planes: [L], Theorem K(b), gave k-dimensional behaviour on a set of positive measure, K* gives it at every point of the support, and K2 says that a cascade (transient law) seen from far away never looks like a k-plane or an m-plane. What stays open: places that are not close to any plane, the size of the set supp nu minus Reg, and hence the transient and the recurrent case. The last part of 6.1 (C^{1,gamma} surfaces) is a sketch, as the text says.

*Novelty and credit (short search, 30 December 2026).* I found no result of this kind for 1 < s < d-1. Tools: extension of Caffarelli and Silvestre; Weiss-type energies for |y|^a (obstacle problem for the fractional Laplacian: Caffarelli-Salsa-Silvestre, arXiv math/0702392, also the Liouville theorem for even L_a-harmonic functions of polynomial growth; Sire-Terracini-Vita, arXiv 1808.01851); tangent measures and reflectionless measures for the s-Riesz transform: Vihtila; Jaye-Nazarov, arXiv 1309.6661 and 1507.08329; Jaye-Nazarov-Reguera-Tolsa, arXiv 1602.02821 (s in (d-1,d); they call the case s in (1,d-1), not an integer, open). The energy at the exponent alpha plays the role of the Pohozaev identity for the fractional Laplacian (Ros-Oton-Serra, arXiv 1207.5986); this should be mentioned. A related recent text, improvement of flatness for stationary nonlocal minimal surfaces (arXiv 2612.16649), treats another equation. New as far as I can see: the Liouville theorem without monotonicity at a single centre (energy averaged over the measure), the count of failing balls, Theorem K*.

*Not checked.* Remark 6.1, last part; [L] beyond the comparison of versions (audited before); Theorem N (used as proved); constructor C (used in K2) beyond the facts quoted in [L], Corollary L2. I did not open EX/blind_inputs/n045_EK* or a blind report.
