Curated by Paata Ivanisvili

# Hostile audit A of N034: complete description of the Bellman function B on (1, root 3)

Target: `EX/targets/cww-structure/constructor_A.md` (md5 7da2197c4acc82afdd66ea6dc1283dbb), `blind_statements_A.md` (md5 281c5bd79e44089652b2907173ae61c2), `code_A/`.
Started 2026-12-29 17:26 PST. Own programs: `EX/n034_audit_hostile_A_code/`.

## 0. Verdicts

No fatal error was found. The logic is correct, every certified inequality was re-run and certified a second time with own programs, and the final function passes several direct tests (section 5). The fixes (section 2) are small: they concern the range of one certified supremum, four unproved auxiliary constants or remarks in the programs, a missing guard against undefined values, three arguments that are too short, wrong digits in section 11 (numerical, not used), and credits. None of them changes a statement of Theorem A.

| item | verdict |
|---|---|
| Theorem A, 1 (arcs, order, density, q_s<r_s, a_i interior) | VALID WITH FIXES (F1-F6, F8) |
| Theorem A, 2 (exactly one / no extremal splitting) | VALID WITH FIXES (F1-F6, F8) |
| Theorem A, 3 (recursion, equation for the maximiser, analyticity, finite tree, weight p_s) | VALID WITH FIXES (F8) |
| Theorem A, 4 (rates 16^{-n}, 2^{-n}, 8^{-n}) | VALID (given 1-3) |
| Theorem A, 5 (C^1, corner at 1, L absolutely continuous, complement of positive measure) | VALID WITH FIX (wording, F12) |
| Theorem A, 6 (c = 1/(2(Phi(1)-V_0))) | VALID WITH FIXES (F1-F5); credit F11 |
| Certified position of I_1, I_2, I_3 | VALID (recomputed) |
| A1 density | VALID |
| A2 four points | VALID |
| A3 contact chain, c >= c_* | VALID |
| A4 functions H_i | VALID WITH FIX F1 |
| A5 trees, single crossing, strong inequality | VALID WITH FIXES (F7, F9) |
| A6 arcs in one zone | VALID WITH FIXES (F3, F4, F6, F8) |
| A7 global function, minimum principle, B = B-hat, c = c_* | VALID WITH FIXES (F1, F2, F5) |
| A8 fine structure | VALID WITH FIX F8 |

## 1. Table: step - what I checked - result

| step | what I checked | result |
|---|---|---|
| (F1)-(F3) | compared with arXiv:2204.01336, 2.3-2.7 and 3.1, proofs re-read | quoted correctly, no computer used there |
| (1.1)-(1.3) | symbolically; N increasing in h; signs | correct |
| 2.1 | both logarithmic derivatives, the four numerical bounds, w(1,root 3)=0.14687, length 0.29333 | correct |
| 2.2 (A') | steps (i)-(iv) re-derived; 1.045 > e^{R(1,root 3)} = 1.03343 | correct |
| 2.2 (B') | reduction re-derived; second proof with the density omega, own interval program | correct, quotient 1.0739 (theirs), 1.0857 (mine) |
| 2.2 (FI) | derivative in y_2, scaling T^3H^2, order of arguments in P_b; own program | correct, 662 boxes, lower bound 2.98e-4 |
| 2.3 | decomposition by triangles, Cases I and II, both bounds of the loss, strictness in all three cases; 60000 random tests with 60 digits | correct |
| 3.1, 3.2 | self-map of the product of boxes, continuity, tail; own certificate with other boxes | correct, all digits agree |
| 4.1, 4.2 | envelope formula, (4.2), (4.3), propagation of the data | correct; range of sup g_a: F1 |
| 5.1 | sign of n(a), monotone path of maximisers, (5.2), end point cases, recursion for (k, sigma_n), (c), (d) | correct; F7, F9 |
| 5.2-5.5 | exchange, all cases of the induction incl. points left of J_s, exact level of sigma, strictness | correct |
| 6.1 | relative openness, connectedness, order | correct |
| 6.2 | compactness, (6.1), limit 2^k Omega(x_k) | correct |
| 6.3 | (a) optimisation in delta, both runs; (b) both parts; (c) one-sided derivatives | correct; F3, F4, F6, F8 |
| 7.1, 7.2 | (7.1), (7.2) from one-sided derivatives; completeness of the five cases; boundary minima; a=1; i -> infinity | correct; F1, F2, F5 |
| 8.1 | (i)-(iii), (G1), (G2), b >= 20 by hand; own certificates of (G1), (G2) | correct |
| 9.1-9.8 | every line | correct; F8 |
| 11 | table, values at 14 points, coverings | correct to 1e-10 (values to 4e-14), except the last lines (F10) |

**Order of the constants (consistent, no circularity).** Chain (z_j), T_j, a_j, b_j -> V_i^*, c_* -> table (z^-,z^L,z^rho,z^c,zeta) for i=0,1,2,3,>=4 -> by induction on i: K_i, eps_i=0.47/K_i, J_i^R, G_i, H_{i+1}, k_0(i), K_{i+1} (all before any tree is built) -> J_s, by induction on the level: k (lower bound of the curvature on the levels <n), sigma_n, then (a),(b),(c),(d) for level n -> B_i, I_s, r_i, q_{i+1}, Lambda'_i -> B-hat -> V_low, V_up -> (Z8)-(Z12) -> c=c_*, B=B-hat -> section 9. In 5.1 the constants for level n use only levels <n. In 6.3 the first run of (a) (r anywhere in J_i^R) precedes r_i>a_i, which precedes the second run. (b) uses (a). 7.2 uses in zone i the bound Lambda'_{i+1}<=0.16 of the next zone, which is proved in section 6 without section 7.

**Examples tried against the statement.** x=M(1,a_1)=1.179518 (the splitting (1,a_1) is not extremal: x lies outside I_{1/2}, the defect is positive); x near the ends of all arcs of level <=3; pairs with a<1; pairs with a near a_i and b in the next zones; x in the gaps next to 1 and next to I_1; degenerate four-point configurations (two or more equal points, clusters of size 10^{-6}). No contradiction.

## 2. Issues and complete fixes

Marks: [T] = to be fixed (a missing or incomplete argument), [C] = cosmetic. No issue is fatal.

**F1 [T] Range of sup|g_a| (Prop. 4.1(a), (Z0), (Z1b), (Z8b)).** The text uses K_i-sup|g_a|/T_i^3 for all b=b(z), 1/2<=z<=z_i+0.05, but `cert_zones.py` computes the supremum only for z<=z_i+zeta. *Fix.* Define G_i = sup{|g_a(a,b(z))|/T_i^3 : a in J_i^R, 0<=z<=z_i+0.05}; in `run` replace `cells(arb(0), zp, 100)` by `cells(arb(0), self.zi + arb("0.05"), 160)`. I ran this version: G_i <= 2.635, 2.061, 1.955, 1.934, 1.930 (i=1,...,5) and <=1.929 (i>=6), so K_i>20G_i, and all other lines remain ok. (The old values were 2.465, 1.969, 1.877, ....)

**F2 [T] Constant in `RPdiff` (psi for all zones i>=10, used in (Z4)-(Z11)).** The bound |R^(T)-R^(0)|, |P^(T)-P^(0)| <= k^3(40th^2+40k^2+40th k+...)T is called "crude" and has no proof. *Fix (proof).* Let 0<=T<=10^{-6}, theta_a>theta_b, |theta|<=2.5, k=(theta_a-theta_b)/2, th=(theta_a+theta_b)/2. By R(a,b)=-int_a^b R_a(p,b)dp and (1.1), R^(T)=int I(T)dtheta_p over [theta_b,theta_a], where with k'=(theta_p-theta_b)/2, th'=(theta_p+theta_b)/2, mu=root3-T th', h=Tk', d=1+h^2, V=d-mu h:
I(T)=k'^2[mu(root3+mu)th'+3Tk'^2 mu]/(2d^2V), I(0)=3k'^2 th'. Now |mu(root3+mu)-6|<=5.3T|th'|, |1/(d^2V)-1|<=1.8Tk', so |mu(root3+mu)/(2d^2V)-3|<=2.7T|th'|+5.4Tk' and |I(T)-I(0)|<=k'^2T(2.7th'^2+5.4k'|th'|+2.7k'^2). As k'<=k, |th'|<=|th|+k and int k'^2 dtheta_p=2k^3/3, |R^(T)-R^(0)|<=k^3T(1.8th^2+7.2k|th|+7.2k^2). For P replace V by U=d+mu h. (Random tests: the true difference is at most 5% of the bound in the program.)

**F3 [T] `chain_left` in (Z5).** S'(r,q) for r in a ball is enclosed by the values at the two end points of the ball; this needs monotonicity in r, which is only asserted in a comment. *Fix.* Evaluate the chain on sub-balls of r (`for c in cells(tr.lower(), tr.upper(), 4)`, union of the results). I ran this version: Lambda'_i <= 0.16856, 0.14672, 0.13407, 0.13000 (i=0,1,2,3), <=0.12965 (i>=4); all lines ok, the values stated in 6.3(a) remain true.

**F4 [C] Tails of the chains.** (i) `chain_sum` uses "psi^<=2|theta|D^4 crude". *Proof:* the density of psi^ is <= e k'^2 root3 (1.01*2root3+0.55)/4 <= 4.8k'^2, so psi^<=(1.2/12)D^4=0.1D^4; the distances shrink by a factor <=0.6 per step, so the tail after J terms is <=2^{J+1}*0.14D^4, 57 times smaller than what is added. (ii) In (Z4), j>=8, the bound 2.1D^6/k- is not correct for i=0, where w(x)=phi(x)/phi(root3)<=1.69: from R<=2.6((D+delta)/2)^3 one gets for delta<=D the value 1.69w^2D^6/k- <= 4.9D^6/k-, and for delta>D the bracket is negative because 5.2w delta^2<k- for delta<=0.12. With D<=0.71*0.6^8 the sum over j>=8 is <4*10^{-8}, below the 10^{-7} that the program adds.

**F5 [T] Undefined values in the programs.** In `cert_zones.py` and `cert_fourpoint.py` minima and maxima are updated by comparisons such as `x.lower() < worst`; if x is not a number (this happens in the library, e.g. for the square of a ball with midpoint 0), the comparison is False and the cell is silently skipped. So a printed "ok" is a proof only if no undefined value occurs. I replaced every call of `lower`, `upper` in the program by a function that records undefined arguments: they occur only in the adaptive loop of (Z10) (3 calls), where they lead to a subdivision, which is harmless; there are none in the other programs. *Fix.* Add `assert x.is_finite()` in every minimum/maximum update.

**F6 [T] 6.3(b), the case q_{i+1}=J_{i+1}^{L,+}, and "continuous" in 5.4.** At the right end x_+ of D_i, concavity and monotonicity do not exclude a downward jump of B_i, and "which is enough below" hides the sign of l_r=1-e^{-lambda_B(x_+-)}. *Fix (complete).* If q_{i+1}<x_+, then B_i=H_{i+1} near x_+ and there is nothing to prove. Suppose q_{i+1}=x_+=:x. Then all beta_j=x, B_i(x_j)-B_i(x)=2^{-j}(B_i(p)-B_i(x))->0, x_j increases to x; so B_i is continuous at x. Put S_p=sum_j 2^j psi(x_{j-1},x), A=Phi(p)-Phi(x). Then 2^j(Phi(x_j)-Phi(x)) -> A-S_p and (B_i(p)-B_i(x))/c=(1-l_r)(A-S_p)>0, so 0<A-S_p<=A, l_r is finite, and (6.1) reads V_i(p)-V_{i+1}(x)-S_p=l_r(A-S_p). As B_i>=H_{i+1} to the left of x with equality at x, l_r<=l(x). On the other hand p>=a_i and Xi(x)>0 give V_i(p)-V_{i+1}(x)-S_p>l(x)A>0 (l(x)>0 because lambda_{i+1}>0 on J_{i+1}^L). So l_r(A-S_p)>l(x)A, hence l_r>l(x), a contradiction.

**F7 [C] 5.1(a) "one concave corner".** L_s may jump up at several points of J_s (where a or b stays at a jump of L_{s^-}, L_{s^+} or at an end point). Write: "J_s is a finite union of intervals on which H_s is analytic; at the junction points L_s is continuous or jumps up." If a (or b) stays at such a point, the end point formula for kappa_s applies. (a)-(d) and all later arguments are valid with any finite number of upward jumps: in (b), (c) read L_{s^+}(b-)-R<=l<=L_{s^+}(b+)-R.

**F8 [T] Interior points (6.3(c), 9.8).** 6.3(c) gives interior points of D_i, but 9.8 (and L_B=L_s) needs interior points of J_{s^-}, J_{s^+}. *Fix.* Claim: I_s lies in the interior of J_s for s not an integer. Induction on the level. If x=J_s^- is in I_s, the only pair in J_{s^-} x J_{s^+} with mean x is (J_{s^-}^-,J_{s^+}^-), so by 6.2(a) J_{s^+}^- is in I_{s^+}; this contradicts the induction hypothesis, or J_{i+1}^-<q_{i+1} if s^+=i+1. If x=J_s^+ is in I_s, then J_{s^+}^+ is in I_{s^+}, against the induction hypothesis, or b=J_{i+1}^{L,+}, which was excluded by (Z7). For integer partners: a=1 or J_i^{R,-}<a<=r_i<J_i^{R,+}; J_{i+1}^-<q_{i+1}<=b<J_{i+1}^{L,+}. So the maximiser is an interior point of the rectangle (or a=1), n=0 there, and by induction H_{s^-}, H_{s^+} are analytic at a, b.

**F9 [T] 5.1(b), uniqueness of the maximiser when s^-=i.** The text says "kappa_a is so large that dn/da<0"; the program does not check it on the levels 1-4. *Fix.* dn/da=-(kappa_a+g_a)-(M_a/M_b)(kappa_b-g_b)<0 follows from K_i-G_i>sup (M_a/M_b)g_b. Certified for a in J_i^R, b in J_{i+1}^L: (M_a/M_b)g_b<=0.49T_i^3 for all i>=1, while K_i-G_i>=136. (For i=0, a=1 is fixed.) My program checks it on every level.

**F10 [C] Wrong digits in section 11 (status NUMERICAL, not used).** "As i->infinity: q_{i+1}: 0.3166, r_{i+1}: 0.2018 (a_{i+1}: 0.2005), lambda(r_i)/T_i^4->0.1274, lambda(q_{i+1})/T_i^4->0.0939" cannot be right: theta(r_{i+1})>theta(a_{i+1}) would mean r_{i+1}<a_{i+1}, against item 1, and 0.1274 is above the upper bound 0.12736 of `recheck_limit_output.txt`. My values (i=4,...,8, level 6) converge to q_{i+1}: 0.31604, r_{i+1}: 0.20016, lambda(r_i)/T_i^4: 0.12648, lambda(q_{i+1})/T_i^4: 0.09281. All other numbers of section 11 that I compared are correct.

**F11 [T] Credits.** The text says that it does not use Eriksson's working paper, but the weights P, R, the formula (1.1) for R_b (his (5), (12); the program `arcs.py` even cites "Eriksson's formula (12)"), the logarithmic slope L, the contact sequence (his Theorem 1; (3.1) is his equation R+L(m)=0 written twice), the value c=1/(2F(1)), the ratio lim T_{j+1}/T_j (root of 1-5y+8y^5) and lim V_i^*/(phi(root3)T_i^5)=0.0819728 (his H^*) are there. They must be credited. The induction of 5.3 with its two cases is the scheme of the source (Level 3, "the inequality A((s+t)/2)>=M[A(s),A(t)]"), and 2.3 is the analogue on [1,root 3] of its two inequalities for M on [0,1]; say so.

**F12 [C] Wording.** (i) Item 5: instead of "B'(1-)>=-1/2" write "every limit of (B(1)-B(x))/(1-x), x->1-, is >=-1/2" (existence of the left derivative is not shown). (ii) After 2.2: the smallest ratio in (A') is 5.357, not 5.4. (iii) (Z5a) bounds (1-e^{-lambda})/T^4, not lambda/T^4; the difference (<0.0003) is harmless because only lambda_i(r_i)<Lambda_iT_i^4 is used. (iv) `recheck_trees_output.txt` is listed in the README but is missing in the folder (I reproduced it). (v) 5.0: say why max H_{i+1}<max H_i (H_{i+1}(J_{i+1}^-) is the mean of H_i(a) and c Phi(b)<c Phi(root 3)<H_i(a)).

## 3. The points that decide the validity (own derivations)

**3.1 Four points.** Let A_{jk}=|y_j,y_k| in the measure dnu=phi dx, and let w be the density with psi(a,b)=double integral of w over a<p<q<b. Phi of the two nested means differ by Delta=(1/2)(psi_14+psi_23-psi_12-psi_34)+psi(M_14,M_23)-psi(N,N'). Cutting the triangle of (y_1,y_4) and that of (N,N') at y_2, y_3, the term psi_23 cancels and three rectangles and two small triangles remain. If |y_1,y_2|>=|y_3,y_4|: the triangle psi(N,y_2) minus psi(M_14,M_23) is at most (1/2)(1-e^{P(N,y_2)})|N,M_14|, and |N,M_14|=int_{y_2}^{y_4}(1/2)e^{R(y_1,q)}dnu(q); this is <= int a dnu exactly when (A') holds for all q in [y_2,y_4]. What is left is int_{N'}^{y_4} j dnu >= psi(y_3,N')+psi(y_3,y_4) int_{23} w(p,N')dnu(p), which with |N,y_2|>=0.478 alpha, |N',y_4|>=0.478 beta, |y_3,N'|<=0.522 beta is 0.2284>=0.1363+0.0216. If |y_3,y_4|>=|y_1,y_2|: the same with (B'), and the rest is (1/4)alpha^2 w(N,y_3)>=(1/8)alpha^2 w(N,y_2). The competitor (13|24) follows from (FI) by moving y_4 from y_3. All hypotheses (points in [1,root 3], order of the arguments) are satisfied where 2.3 is used, because all means of points of [1,root 3] stay in [1,root 3].

**3.2 Induction (5.4).** Checked separately: the pairs (s^-,t),(s^+,t) and (s^-,t^+),(s^+,t^-) are in S_{n-1}; in Case 1 sigma has exact level n+1 and its neighbours are (s^-+t)/2,(s^++t)/2; in Case 2 sigma is in S_n and 5.1(d) for sigma is needed; the exchange 5.2 keeps every point in the set J of its new label, since J_t^-<=y<=y'<=J_s^+. For a<J_s^- one takes a_1,a_2 at the left ends, M(a_1,a_2)>=a. Finite left sides imply M(a,b)<=J_sigma^+. So (5.4) holds on all levels as soon as 5.1(a),(c),(d) and 2.3 hold.

**3.3 Minimum principle.** Let E<0 somewhere on K={1<=a<=root3, a<=b<=a+2/a} and (a,b) a minimum point. Left/right differences in b give lambda(m-)-lambda(b-)<=R<=lambda(m+)-lambda(b+), and with M fixed lambda(a+)-lambda(b-)<=g<=lambda(a-)-lambda(b+) if a>1; as u-v is continuous on the rectangle of one-sided values, there are values with lambda_m-lambda_b=R, lambda_a-lambda_b=g. b=a is excluded by E=0, b=a+2/a by dE/db>0 from the left, a=root3 by (F3). The five cases cover K: a in [J_i^{R,-},J_{i+1}^{R,-}) for exactly one i; a>=rho_{i+1} is Case 2 (all b); for a<rho_{i+1} the three ranges b<=J_{i+1}^{L,+}, J_{i+1}^{L,+}<b<root3, b>=root3 are Cases 1, 3, 4/5. At a=1 only the b-equation is used (Cases 3 and 5 of zone 0); I checked that the program never uses the a-equation there. A minimum point has a<root 3, hence lies in one zone with a finite index, so no limit i->infinity of minimum points occurs; uniformity is needed only for the certificates.

## 4. Certified part

**Reading.** `zonelib.py`: the series for (R+-P)/(2T^4) with remainder, (root3-M)/T, the derivatives, the cubic bounds and psi^ were re-derived; they are correct (F2 for psi^ at T=0). `cert_chain.py`: the sign tests, the enclosures for all j>=18 and the recursion for V_j^* prove 3.1 and the inputs of the zone "i>=10" (z_i, V_i^*, Lambda_i, T_{i+1}/T_i for all i>=10 at once). `cert_zones.py`: for every label (Z0)-(Z12) I compared the certified inequality with the one used in the text: they agree (exceptions: F1, F3, F9). Parameter domains: all loops use closed cells that cover the closed ranges; in (Z10) theta_a in [theta(rho),1], z in [1/2,1.02 or 1.15], beyond that R<0, R_b<0 are certified at the end of the range and R stays negative; in (Z11) theta_a in [theta(rho),1+eps], theta_b in [0,theta(J^{L,+})]; for a=1 in zone 0 the a-equation is not used. (Z12) covers [rho_{i+1},J_{i+1}^{R,-}].

**Limit i->infinity.** It is treated rigorously: T runs through the ball [0,T_10], T_10=3.0594*10^{-7}; all scaled functions are regular at T=0; the induction K_i>=156 => K_{i+1}>=156 (and <=165) is certified for the whole ball; the remainder is explicit (for psi^: F2). Compactness in i is not used.

**Re-run.** All certified programs reproduce the stored outputs (times apart), also `arc_table.py`, `table_values.py`, `recheck_*.py`, `selfcheck.py`; `check_defect.py` gives again 96 points, 30 with defect 0, no disagreement with "x in an arc"; `cert_zones.py` with F1 and F3 repaired: ALL ZONES CERTIFIED.

**Independent implementation** (written from the formulas of the text after one reading of the target programs; no routine was taken over; other cells, other competitor points, other method):
- `own_fourpoint.py`: (B'), (FI) with vectorised double precision interval arithmetic with outward rounding (no ball library): True; quotient 1.0857; 662 boxes.
- `ownlib.py`, `own_chain.py`, `own_zones.py`: values at midpoints directly from log and erfc with 420 bits, mean value theorem with (1.1), (1.2) on the boxes, dependence on T by the homogeneity defect; for i>=10 the polynomial limit R^=D^3(3theta_a+5theta_b)/32, P^=-D^3(5theta_a+3theta_b)/32, psi^=D^4(theta_a+theta_b)/64 plus a remainder bounded as in F2. All statements (Z0)-(Z12), (Z1b), (Z8b) and the constants of 5.1 are certified for i=0,...,9 and for all i>=10; undefined values stop the program. V_up uses 25 points of the curve, 112 tree points and the point root 3.
- `own_left.py`: (G1), (G2) with double precision interval arithmetic; the constants p_c, p_min, a_1 come from `own_chain.py`: True.
- c_*=1.28611247743893899777215730190321033377..., equal to Eriksson's value C/sqrt(2 pi) in all 39 digits computed.

Smallest margins, natural units (theirs / mine) for i>=10: (Z4) 0.0018 / 0.0039; (Z8) 0.00015 / 0.0044; (Z9) 0.00037 / 0.00084; (Z12) 0.00031 / 0.00032; k_*: 0.171 / 0.175; Lambda': 0.12962 / 0.12800. Zone 0: (Z4) 0.0028 / 0.0080, k_* 9.71 / 9.78. As a check of the bounds themselves, V_low <= V <= V_up was compared with the true V at 200 points in each of the zones 0-3, for both programs: satisfied.

## 5. Direct tests of the final function

1. *Own construction* (`cand2.py`: rule of Theorem A in the dual variable lambda, double precision, scaled). End points of the arcs of level <=2 agree with section 11 to 10^{-10}, the 14 values of B to 4*10^{-14} (level 8); the error at level 6 is 300 times larger than at level 8, as predicted by the rate 16^{-n}.
2. *Against paper/cww-constant.* The file `rf2f.npz` contains certified lower bounds w(xi)<=B(xi). At all 4009 nodes in (1,1.7095): 1.0*10^{-12} <= candidate-w <= 1.2*10^{-9}. If the candidate were not B, this is where one would expect w to exceed it; it never does. At the 14 points of its table the candidate lies inside the enclosures of that paper.
3. *Bellman inequality.* E(x,tau) for 6400 points x and 3300 values tau in (0,1) (all splittings, also a<1 with the dyadic suspension bridge on [0,1], also pairs from different zones): minimum -3*10^{-11} at tau=0.004, the size of the discretisation at level 6.
4. *Extremal splittings.* For the 24 labels of level <=3 in (0,3]: inside I_s the smallest relative defect E/(2c psi) is 0 up to 10^{-7} and the minimising pair lies in I_{s^-} x I_{s^+} (or a in I_i, b>root3); at 0.1|I_s| and 0.5|I_s| outside it is positive, with ratio 25 (quadratic growth). (Four level 3 arcs between 1.64 and 1.70 have very small tau; they were tested in scaled variables, `extremal_scaled.py`, with the same result: partners (2,9/4), (9/4,5/2), (5/2,11/4), (11/4,3).) The six longest arcs (I_1, I_{3/2}, I_2, I_{5/2}, I_3, I_4) are the "six intervals of length at least 10^{-3} with long extremal splittings" that were seen numerically in the earlier work on the sheet.
5. *Lemma 5.1 and (5.4) on complete sets J_s* (`strong.py`, brute force, zones 1 and 2, labels of level <=3, 2*10^5 random pairs, also points left of J_s): smallest value -4*10^{-7} in units phi(root3)T^5, the noise of the minimisation.

## 6. Does Theorem A answer the question of the source; what is still open

The source (arXiv:2204.01336, end of Level 1) says: "Shortly put, this means that we know B exactly for x<=1, know it up to an absolute constant factor for x>=root 3 and do not have any clear idea about what B may be between 1 and root 3." It asks no more precise question; the sheet N034 makes it precise: "Determine B(x) for 1<x<root 3: give a formula, or describe the extremal splittings (the tau for which equality holds in the Bellman inequality)." Theorem A answers this, in the second form, completely: for every x in (1,root 3) it says whether an extremal splitting exists, that it is unique, and in which two arcs its end points lie; it gives an explicit recursion of the type of the suspension bridge that computes B with a proved error C*16^{-n}, and it gives the constant c. It is at the same level of explicitness as the theorem of the source on [0,1] (a dyadic recursion, no closed formula), and like that theorem it depends on a finite computation (here in ball arithmetic).
Still open: a closed formula or a direct characterisation of the end points q_s, r_s (they are defined only through the whole family H_s, or the infinite trajectories of 6.2); a proof without computer (the certified parts are (B'), (FI), the chain and (Z0)-(Z12), (G1), (G2)); explicit constants C; whether the supremum in the definition of B is attained for x outside the arcs. The answer should be called "complete description, computer-assisted, no closed formula".

## 7. Novelty and credit

A short search (web, arXiv, the site of the working paper, the book of Vasyunin and Volberg, which reproduces the source) found no description of B on (1,root 3). The latest statement on it is in L. Eriksson's working paper of 26 December 2026, after his Theorem 1: "We leave the full pointwise identification of B between the contact levels open." New in the audited text are, as far as I can see: the arcs I_s and the rule for the extremal splittings, the four-point lemma on [1,root 3] with its density proof, the use of the sets of pairs (label, threshold) in the induction, the fine structure (C^1, density, positive measure of the complement, rates). Not new, and to be credited: everything listed in F11 (Eriksson: weights P, R, slope function, contact chain, constant c, limit ratios; the source: the function, M, the least supersolution, 1/(1+x^2), the Gaussian range, the induction scheme on the dyadic levels), and Bobkov-Goetze-Houdre for the Gaussian inequality beyond root 3. The remark that item 6 is an independent proof of Eriksson's value is correct (the upper bound c<=c_* is obtained from another majorant), but the chain itself is his.

## 8. What was not checked

The correctness of the library for ball arithmetic itself ((B'), (FI) and the direct tests of section 5 are independent of it; (G1), (G2) use only three constants from it); the digits of section 11 beyond the comparisons above; the `recheck_*` programs were run but not read line by line (they are not part of the proof).

## 9. Log

2026-12-29, PST. 17:26 start; 17:40 quoted facts, section 1, first reading of 2-9 and of the programs; 17:50 interim verdict on the four-point lemma (VALID); 17:54 interim verdict on the zones and the minimum principle (own certificates of (Z0)-(Z12) complete); 18:20 direct tests, (G1), (G2), repaired version of cert_zones.py; 18:40 search for undefined values, comparison of V_low, V_up with the true V, limit values of section 11, credits; second reading of sections 5-9; 18:55 last re-runs, final text. FINAL.
