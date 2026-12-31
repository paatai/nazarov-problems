Curated by Paata Ivanisvili

# Audit 1 of Part B: Section B1, Statement I, Section B5, Section B6

**Texts.** Read line by line: PARTB_SOURCE.md, md5 739fbbfb1f02b7d5e62b6f668d9ad94b.
New version of the author: PARTB_SOURCE_2.md, md5 80a42e37072ee6b981bf8c63ccf6b0c2. I compared the two files line by line. In the proofs of B1, B5, B6 the only change is the name "Theorem B2'" for Statement I (title in B1; end of Step 7 in B5). The statements of Theorem B4 and of Theorem M are the same. Changed outside of the proofs that I read: B4, F2 (iii), (iv); the numerical table at the end of B6 (three new rows); some lines of the introduction. So this report is valid for both versions.
Definitions and quoted facts: N131_smalldefects_level1.md, md5 6bf8944c3e9e8ee2267cb731defe83c2.

**Result.** I found no error in my part. *If* Theorem M is true as stated (absolute r_5 and c_3, numbers eta_0(n), no (H)) and *if* the five quoted facts (N), (One interval), (Removal), (Decoupling), (Position of the mass) are true, *then* Theorem B7 follows. So the open risk is in Sections B3 and B4. The issues in Section 6 are small omissions; each has a complete fix.

## 1. Table

| Step | Verdict | What I checked |
|---|---|---|
| S1 | correct (not used later) | N(c_{n_{i+1}}) <= n_{i+1}-1; P+n_{i+1} <= 5n_{i-1}; block i has n_{i-1} indices; the blocks are disjoint; the sum over i ends at 0. |
| Lemma B1 | correct | Section 2: levels v(i) = 0, ties, one heavy element (l_{i-1} = l_i), "at most two", factor 5/4, constant 10; tests. |
| Theorem B2, (i) and (ii) | correct | Section 3: every use of (Removal), (Decoupling), (N); roles of S and T; integrals; covers. |
| Theorem B2, conclusions (1), (2) | correct | 10tM = 19200C_0^3 q/eta <= eta s/(4B) <= eta/4; 10 Pi/t = eta/4; 2tP = 640C_0B/eta; last step eta/2+7680C_0^3 qB/(eta s) <= eta/2+eta/10. |
| Statement I (first "Theorem B3", now "Theorem B2'") with Lemma I.1 | correct | Section 4: 2A(S,T) <= 1-.59d(T); c_2 = 10^{-5}/(76800C_0^3) works. |
| Lemma B5 | correct | Same proof: v(i)-v(i+1) <= 5 sum_{D_i} mu. Both types of Lemma B1 are special cases. |
| Hypotheses of Theorem M for (S^h,T^h), (S^1,T^1) | supplied | Section 5. |
| B5 Step 1 | correct | \|S\J_S\| <= 2max{40G, D log(16/G)/.29}; J_S is a component of S#; (1+2G)^2 <= 1+5G for G <= 1/4; \|I\| <= 2c/(1-mu_1) <= 3c. |
| B5 Step 2 | correct with (H); replaced in B6 | (1+2G-\|S_b\|)(1+2G) <= 1+5G-\|S_b\|. |
| B5 Step 3 | correct, no (H) | windows, cover of T^w, sum m_Q <= g'; the constant depends only on C_0, r_5. One smallness condition is not written (Issue 4). |
| B5 Step 4 | correct | all integrals, both covers, both sums of masses, threshold (2380/2400) kappa c. The last count omits 4L (Issue 2). |
| B5 Step 5 | correct | order of the constants: r_5, c_3, C_6; then kappa; then n(kappa); then eta_0(n); then D. No circle. |
| B5 Step 6 | correct | c_3(d(S^1)+d(T^1)) < 4c+5G <= CG. |
| B5 Step 7 | correct | mu_2 = CD^4 log(1/D), D <= Cmu_2^{1/3} is impossible for small D. Two facts are used without words (Issue 3). |
| B6 (1), (2), (3) | correct | \|S^1\|\|T^1\| <= 1+5G-.9g is right. The use of Step 2 inside Step 4 is not mentioned (Issue 1). |
| Theorem B7, Consequence without (H) | correct, from Theorem M | d_* = min{d_0, c_2d_0^3} (Issue 6 gives the full text). |

*No circle between B4 and B5.* B4, F0 (a), uses the proof of B5, Step 3. Step 3 uses only Lemma B5 and the quoted facts, not Theorem M and not (H). The change of r_5 to an absolute r_*/2 is allowed.

## 2. Lemma B1 and Lemma B5

*Levels.* v(i) > v(i+1) >= 0 implies that l_i exists; then l_{i-1} exists too, and D_i is defined. If l_i does not exist, the total weight is <= 2^iP', so N(v(i)) <= 2^iP' is also true for v(i) = 0. For large i v(i) = 0; so the telescoping sum is v(1).
*Ties.* Elements with a value > v_{l_i} have an index < l_i for every order of equal values. Indices i with v(i) = v(i+1) give 0 and are not used.
*Weight.* weight(D_i) = W_{l_i}-W_{l_{i-1}-1} > 2^iP'-2^{i-1}P', also if l_i = l_{i-1}.
*At most two.* Let i < i' be used and let l be in D_i and D_{i'}. Then l_{i'-1} <= l <= l_i. As i' is used, l_{i'-1} and l_{i'} exist, so l_{i+1} exists (i+1 <= i'), and v(i) > v(i+1) gives l_{i+1} > l_i. If i' >= i+2, then l_{i'-1} >= l_{i+1} > l_i, a contradiction. So i' = i+1, and three used sets have no common element.
*Constant.* (5/4)2^{i+1}/2^{i-1} = 5; times 2 gives 10.
*Tests (short scripts).*
(a) 29783 random lists of values (many ties, zeros, geometric and power lists, weights over 6 powers of ten) with the smallest masses that are possible for these values: every inequality of the proof holds, an element is in at most 2 used D_i, the largest ratio threshold/(sum of masses) is 2.20.
(b) Exact worst constants (linear program, values and masses are both free, fixed order and weights). Lemma B5, weights 1: 2.29, 2.39, 2.45, 2.46 for (P,n) = (1,33), (2,65), (4,129), (8,193); with a local search over the weights 2.38. Lemma B1, local search over the order, t, P: 1.15.
(c) Largest solutions for given masses: 24000 tests, no violation, largest ratio .96.
The claim is 10 in all cases, so there is a large reserve.

## 3. Theorem B2

*(i), component Q_k of S_f.* Pair (S,T). Remove from T the components with contents (with respect to the full S) <= w: a_k <= w + (exponents of (S,T^w) on Q_k). (Decoupling) for (S,T^w): S_0 = S n B(y_k,s/2), S_1 = closure of S \ B(y_k,s/2), Q = Q_k; m = C_0 on S_1 by (N) for (S,T^w). dist(Q_k,S_1) >= s/2-q/2 >= 7s/16. The integral is (2/pi) 2C_0 16/(7s) = 2.911C_0/s < 3C_0/s = 2e. The set T^w is thickened by e. (N) for (S_0,T^w+[-e,e]) needs no normalization. Every component of T^w has its midpoint at a distance < R from a selected xi_j with b_j > w, and N_b(w) counts exactly these xi_j. So N_b(w) intervals of length 2R+1+2e = (2+9C_0)/s+1 <= 12C_0/s cover T^w+[-e,e].
*(ii), component I_j of T.* Pair (T,S). Remove from S the components of S_f with contents <= w. (Decoupling) for (T,S^w): the window set is T n B(xi_j,R/2), m = C_0 on the rest of T, distance >= (R-1)/2 >= 3C_0/(2s), integral <= (8/(3 pi))s = .85s < s, S^w is thickened by s/2. |S^w+[-s/2,s/2]| <= |J+[-13s/8,13s/8]|+(25s/8)N_a(w) <= 8B+4sN_a(w) = 4s(P+N_a(w)).
*Sums.* The windows are disjoint; B(y_k,s/2) has a distance >= s/2 from J; so sum m_k <= q and sum p_j <= |T| <= 1.
*Infima.* The definition has beta+eps, so the content itself is admissible. The set {content <= w} is removed at the cost w. There are finitely many components, so finitely many sets T^w, S^w. The inequalities hold for every w >= 0.
*Direction.* If one of the two sets becomes smaller, contents do not increase: for F in PW_{tT'}, T' in T, the same inequality holds; for S' in S the integral over the complement is larger. In B2 this is not needed; in B5 it is used (m <= c for the far components after a removal, second removal in Steps 5 and 6).
*"In J or disjoint from J"* is used for: the length of a component outside J is <= q; S_n in J+[-9s/8,9s/8]; S n B(y_k,s/2) in S\J. It is satisfied in Lemma I.1 (J = hull of consecutive components) and in Step 7 (Issue 3).
*Tests.* All explicit constants of B1, Statement I and B5, Step 4, were tested on a grid (C_0 from 1 to 10^4, s, eta, kappa, d down to 10^{-4}, |J| up to 500): no violation. For random sets I also computed the largest contents that are compatible with (i) and (ii) (true windows, true thickened sets, C_0 = 1): with q = c eta^2 s they are <= .0012 eta; conclusion (1) starts to fail for these systems near q = .1 eta^2 s. So the power eta^2 s is natural for this method.

## 4. Statement I

d = d(T), c = 1/(76800C_0^3), s = eta = d/10, q = (c/2)(d/10)^3, G = q/40, J = hull of the components of S with gap distance < G from x_0.
(Position of the mass) is allowed: d(S) <= c_2d^3 <= 10^{-5} < 1/10, q <= 1/2, G = q/40. If one side had a measure >= q with gap distance >= G, then d(S) >= .29q/log 1280 > .0405q > 2*10^{-5}c d^3 > c_2d^3. So |S\J| < 2q = c eta^2 s, |J| < 1+2G <= 2, B = 1, and Theorem B2 applies.
The components at a distance >= s from J have contents <= eta. The rest lies in an interval J', |J'| <= 1+2G+2s+4q. So
2A(S,T) <= 2eta+(1-d)(1+2G+2s+4q) <= 1-d+.2d+.2d+4.05q <= 1-.59d <= 1-d/5.
c_2 = 10^{-5}c depends only on C_0.

## 5. What Theorem M needs, and what B5 and B6 supply

| Hypothesis | (S^h,T^h), Step 5 | (S^1,T^1), Step 6 and B6 (1) |
|---|---|---|
| K, K' are components, lengths in [1/2,2] | J_S, J_T, lengths in [1-mu_1,1+2G] | the same |
| \|S\K\|, \|T\K'\| small | <= mu_1 <= eta_0(n(kappa)+6), D small after kappa | <= mu_1; 2mu_1 <= r_5 for Theorem B3 (near pieces), or mu_1 <= eta_0(4) for the last sentence of Theorem M |
| n unit intervals | J_S and all components at a distance < 2: at most 6; the heavy very far ones: C/kappa^2 (Step 4) | at most 3 |
| normalization | none is needed; \|S^h\|\|T^h\| <= 1+5G-.9l | none is needed; \|S^1\|\|T^1\| <= 1+5G-.9g |
| small defect (for (Position of the mass) inside B3, B4) | automatic: d(S) <= \|S\K\|, because m(S) >= \|K\|/2 | the same |

*r_5/2 and r_5.* "Far" means distance > r_5. Components with distances in (r_5/2,r_5] are never removed. They stay in S^h, T^h and are counted in f, f'; they stay in S^1, T^1, where all distances <= r_5 are allowed. All removed components are far. So g' = l+f+f' exactly, and Step 3 bounds c by this g'. The thresholds fit together.
*Product.* g = g_S+g_T: |S^1||T^1| = |S#||T#|-g_S|T^1|-g_T|S#| <= 1+5G-(1-mu_1)g_S-g_T <= 1+5G-.9g. The same with l.
*Cost.* First S, then T; so A changes by at most b+b, and 2A by at most 4b.
*Places where B5 uses (H).* Step 2; Step 4 (only g <= 14c); Step 5 (measure of the removed components; Theorem M); Step 6 (measure of the far components; Theorem M). There is no tacit use in Steps 1, 3, 7, in Theorem B2 or in Statement I.

## 6. Issues, with fixes

**Issue 1 (B6 does not mention Step 4).** Step 4 also uses Step 2 ("By Step 2 (w = c) ... g <= 14c"). The claim stays true. *Insert in B6 after (1):* "In Step 4 use (1) in place of Step 2: g <= 5c+6G <= 11c <= 14c, because G <= c there. Nothing else in Step 4 uses (H)."

**Issue 2 (Step 4, last count).** N_1 counts only the selected components of type 1 with a distance >= L. *Replace the last sentence by:* "Every very far component with content > kappa c has its midpoint at a distance < 1 from a selected one of type 1 with content > kappa c; there are at most N_1(kappa c)+4L <= C/e = C/kappa^2 of these."

**Issue 3 (Step 7, two facts without words).** *Insert after the definition of J:* "J contains J_S: otherwise J_S is disjoint from J and |S^1\J| >= |J_S| > 1/2. The components of S^1 have distances <= r_5 from J_S and the far components have distances > r_5; so the far components lie outside of the hull of S^1, which contains J. A component of S is contained in J_S, or it is a component of S^1, or it is far. So it lies in J or is disjoint from J, and S\J is contained in the union of S^1\J and the far components."

**Issue 4 (Step 3, short components).** *Insert:* "Let D be so small that mu_1 <= r_5/16. All components of S#, T# other than J_S, J_T have lengths <= mu_1. So a far component has a distance >= r_5/8 from the complement of its window, and a component that meets the window has a distance > 3r_5/4-mu_1 > r_5/2 from J_S."

**Issue 5 (conventions).** *Insert in Step 1:* "c = 0 and g = 0 if there are no far components." In Step 4 "J" means J_S for components of S# and J_T for components of T#. In S1: M_k >= 0, P >= 1 is an integer, N(w) = #{k : c_k > w}.

**Issue 6 (the proof of the Consequence is one line).** *Insert:* "Let d_* = min{d_0,c_2d_0^3}. By A(S,T) = A(T,S) let d(S) <= d(T), so d(S) <= d_*. If d(T) <= d_0, both defects are <= d_0 and B5 with the changes of B6 applies (if both defects are 0, S and T are intervals and A = 1/2). If d(T) > d_0, then d(S) <= c_2d_0^3 < c_2d(T)^3, and Statement I gives 2A(S,T) <= 1-d(T)/5 < 1."

**Issue 7 (two theorems with the name "Theorem B3"; only in the first version).** The end of B5 means Statement I, B6 (1) means the near pieces. The new version is right.

## 7. Optional: a shorter form of B5 and B6 (Theorem M without n)

This is a second derivation of the same result. It avoids Step 2, the contradiction hypothesis before Step 7, and the list of replacements in B6.

**Claim.** There are absolute eta_1, c_4 > 0: if K, K' are components of S, T, .9 <= |K|,|K'| <= 1.1 and |S\K|,|T\K'| <= eta_1, then 2A(S,T) <= |S||T|-c_4(g'+d(S)+d(T)), g' = measure of all components of both sets at a distance > r_5/2 from K, K'.
*Proof from Theorem M.* Let c_3 <= .8 and C_6 >= 1. Far components, c, g as in B5, for (S,T) and K, K'; f_1 = g'-g. Step 3: c <= C_6g'. Let kappa = c_3/(8C_6), and then eta_1 so small that 2C_6eta_1 <= e/8 (e of Step 4), eta_1 <= r_5/16, eta_1 <= eta_0(4), eta_1 <= eta_0(n(kappa)+6).
(A) Remove all far components. The mean of the two inequalities of Theorem M for the rest, |S^1||T^1| <= |S||T|-.8g, and d(S)+d(T) <= d(S^1)+d(T^1)+g (m is monotone) give
2A <= |S||T|+4c-.4g-(c_3/2)(f_1+d(S)+d(T)). If g >= 14c, then 4c <= .29g and the claim follows.
(B) Let g < 14c. Step 4 uses G only to get g <= 14c, so it holds. Remove the far components with contents <= kappa c, measure l. Theorem M with n = n(kappa)+6: 2A <= 4kappa c+|S||T|-.8l-c_3(f+f') <= |S||T|-(c_3/2)g', because g' = l+f+f' and c <= C_6g'.
Add theta times (A) and 1-theta times (B), theta = min{1/4,c_3/(32C_6)}: 2A <= |S||T|-(c_3/4)g'-(theta c_3/2)(d(S)+d(T)). ∎
*Then:* 1 < 2A(S,T) <= 2A(S#,T#) <= 1+5G-c_4(g'+d(S#)+d(T#)), so d(S#), d(T#) <= CG. Step 7 works with S# in the place of S^1. Issue 3 becomes trivial, because every component of S lies in J_S or is a component of S#.

## 8. Extra tests (outside of my part)

I tried to find a numerical counterexample to A(S,T) <= |S||T|/2 with my own program (independent of the author's; 390 to 880 bits, even functions, t = 20, 30, ..., 80). S = [-1/2,1/2] u +-[1/2+p,1/2+p+m], T of the same form. "Slope" is an estimate of 2A(S,T)-1. It must be <= |S||T|-1.

*Large distances (not in the author's table; the first two rows are a comparison with it).*

| S: p, m | T: p, m | slope | \|S\|\|T\|-1 |
|---|---|---|---|
| .1, .1 | the same | .0275 (author: .0247 for t up to 100) | .44 |
| .3, .1 | the same | .0140 (author: .0142) | .44 |
| 1, .1 | the same | .0024 | .44 |
| 2.5, .1 | the same | .0006 | .44 |
| 1, .1 | 2.3, .1 | .0016 | .44 |
| .05, .1 | 1.5, .1 | .0260 | .44 |
| .5; 1.1; 1.9, each m = .05 | the same | .0028 | .69 |

*Tiny gaps (the budget is used most).* 2m(S), 2m(T) are measured with (One interval). Last column: (|S||T|-2A(S,T))/(d(S)+d(T)); the last sentence of Theorem M says that it is >= c_3.

| S: p, m | T: p, m | slope | 2m(S)2m(T)-1 | \|S\|\|T\|-1 | last column |
|---|---|---|---|---|---|
| 10^{-4}, .05 | the same | .1112 | .1138 | .21 | 1.11 |
| 10^{-3}, .05 | the same | .0758 | .0799 | .21 | 1.10 |
| 10^{-3}, .05 | .05, .05 | .0473 | .0476 | .21 | 1.07 |
| .005, .05 | the same | .0545 | .0578 | .21 | 1.09 |
| 10^{-3}, .1 | the same | .1922 | .1944 | .44 | 1.16 |
| .02, .02 | the same | .0056 | .0055 | .08 | 1.02 |

No counterexample. The slopes have errors of a few units in the third digit after the point (bounded oscillations). These are a few pairs with one to three small pieces on each side. This is not a proof, and it does not test many small components.

## 9. What I did not check

Theorem M (Sections B3 and B4, both versions), in particular whether r_5 and c_3 are absolute (Steps 3 and 5 need that c_3 and C_6 do not depend on n). The five quoted facts. The author's table in B6, except the two rows above. Part A, except Lemma I.1. I did not open the other files of the folder.
