Curated by Paata Ivanisvili

# N131: one small defect is enough, without the induction hypothesis

**Status.** Integrator, 31 December 2026, version 2: version 1 (md5 546c86e02dfa5e673b14f271ae808df5), which passed the hostile audit (`reports/smalldefect_withoutH_audit.md`: no gap, no false step), with its remarks R1 to R5. No statement and no constant has changed. Complete proof, no computer, from results with hostile audits; none of the quoted results uses the induction hypothesis (H). The idea that (H) is not needed is due to the blind reader of the small defects (`reports/smalldefect_blind_reconstruction.md`, Section B6). His proof is different: it has own proofs of the central inequality (Sections B3, B4). Here the central inequality is Proposition M of [WH].

S, T are finite unions of compact intervals, d(S) = |S|-2m(S) >= 0, m(S) = max u_S. A(S,T), the exponents A_y(S,T) and "A_y(S,T) <= b uniformly on Q" are as in the other files of this folder.

**Theorem U.** *There is an absolute constant d_* > 0 such that A(S,T) <= (1/2)|S||T| for all finite unions S, T with d(S) <= d_*|S| or d(T) <= d_*|T|.*

So one small defect is enough, for every pair, not only for a counterexample with the smallest number of components. There is no condition on numbers of components, hulls, gaps, and no condition at all on the other set.

**Theorem 5+.** *There is an absolute constant d_0 > 0 such that |S| = |T| = 1 and d(S), d(T) <= d_0 imply A(S,T) <= 1/2.*

*Theorem 5+ implies Theorem U.* This is the proof of Corollary 9 of [ONE], with Theorem 5+ in the place of Theorem 5 of [ABS]; Theorem 8 of [ONE] does not use (H). Let |S| = |T| = 1, d_* := min{d_0, c_2 d_0^3/log(2/d_0)}, d(S) <= d_*. If d(T) <= d_0, use Theorem 5+. If d(T) > d_0, then d(S) <= c_2 d(T)^3/log(2/d(T)), and Theorem 8 gives 2A(S,T) <= 1-d(T)/5. The other case follows from A(S,T) = A(T,S). QED

## 0. What is quoted
- **[WH]** = `NEAR_PAIRS_WITHOUT_H_v2.md` (published, `targets/abn-exponent-6/X_extremal_pairs/`; hostile audit `audit_hostile_without_H.md` there: valid, no use of (H)): decoupling (Theorem 1 of Section 1), removal (T4), Nazarov's inequality (T5), Lemma C, Proposition M. r := 1/1000, e_1 := 6C_0/r as there.
- **[SD]** = `SMALL_DEFECTS_FINAL_A.md`: the filled windows (0.1); Step 2 of Section 3; Lemma B. They do not use (H).
- **[ABS]** = `SMALL_DEFECTS_ABSOLUTE_v2.md`: the method of Section 2 and the last step of Section 3. **[ONE]** = `ONE_SMALL_DEFECT_v2.md`: Lemma 6 (sequences), Theorem 8.

C_0 >= 1 is the constant of Nazarov's inequality: A_y(S,T) <= C_0|S||T| uniformly on S. C, C_7, C_8, ... are absolute constants. T_e = T+[-e,e]; if T is covered by n intervals of length 1, then |T_e| <= n(1+2e). M_[m](y) is the integral in the decoupling theorem; if m <= c and m = 0 at distances < D from y, then M_[m](y) <= (4/pi)c/D.
*Removal:* if T_b is a union of components of T with contents <= b (with respect to S), then A_y(S,T) <= b+A_y(S,T\T_b) uniformly on S, and A(S,T) <= b+A(S,T\T_b). [A content is an infimum; so removal is used with every b that is larger than the contents, and then b tends to their maximum.] [The form for A_y: let F be in PW_{tT}, int_{R\S}|F|^2 = 1, F = F_1+F_b, F_b the part with frequencies in tT_b. The transform of F1_S differs from F^ by the transform of F1_{R\S}; so its norm off tT is <= 1, and the contents of T_b give ||F_b|| <= C_eps e^{pi t(b+eps)}. Hence int_{R\S}|F_1|^2 <= C_eps e^{2 pi t(b+eps)}, |F_1(y)|^2 <= C_eps e^{2 pi t(b+A_y(S,T\T_b)+2eps)}, and |F_b(y)|^2 <= t|T_b| ||F_b||^2.] *Monotonicity:* all exponents do not increase if one of the two sets gets smaller (for A_y(S,T): y stays in S).

**Proposition M** ([WH], 2.5). *For all M, B >= 1 there is eta_0(M,B) > 0 such that the following holds. Let K, K' be components of S, T, |K| = |K'| = 1, |S\K|, |T\K'| <= eta_0; f(S) = |S n {dist(.,K) > r/2}|, f(T) = |T n {dist(.,K') > r/2}|; 0 < eta <= 2eta_0, f(S)+f(T) <= eta. Suppose (i) S n {dist(.,K) > r} is covered by at most M intervals of length 4eta, T n {dist(.,K') > r} too; (ii) A_x(S,T) <= B eta uniformly on S n {dist(.,K) >= r}, A_xi(T,S) <= B eta uniformly on T n {dist(.,K') >= r}. Then* A(S,T) <= (1/2)|S||T|-.007(d(S)+d(T)+f(S)+f(T))+.001eta.
**Lemma C** ([WH], 2.6). *Let |S|, |T| <= 2, K a component of S, |K| = 1. Then A_y(S,T) <= C_0 f(S)|T_{e_1}| uniformly on {y in S : dist(y,K) >= r}.*

## 1. Setting
Let |S| = |T| = 1, D := max{d(S),d(T)} <= d_0, and suppose that **2A(S,T) > 1**. D > 0, because A(S,T) = 1/2 for two intervals. Let q_0 in (0,r/100] be an absolute number that is chosen in Section 6; d_0 is chosen after q_0. J_S, J_T are the windows of [SD], Section 0; S^# = S u J_S, T^# = T u J_T. By (0.1) of [SD], for D <= d_0(q_0),
 (1.1) e_S := |S^#\S| <= D^3, e_T := |T^#\T| <= D^3, |S\J_S| < 2q_0, |T\J_T| < 2q_0,
and J_S, J_T are components of S^#, T^#. Put S~ := S^#/|J_S|, T~ := T^#/|J_T|, translated so that K = K' = [-1/2,1/2] are the images of J_S, J_T. dist = distance from K, resp. K'. The other components of S~, T~ have together at most the measure 2.1q_0 <= .021r in each set. Let p := 1/(|J_S||J_T|), so p <= 1.01. As A(aS,bT) = ab A(S,T), we have 2A(S~,T~) = 2pA(S^#,T^#) >= 2pA(S,T) > p and |S~||T~| = p(1+e_S)(1+e_T). Hence
 (1.2) |S~||T~|-2A(S~,T~) < 2.2D^3.
*Far components:* the components of S~, T~ that are contained in {dist >= r}. The components other than K, K' that are not far lie in {dist < 1.03r}. In each set at most two of them contain points with dist > r (one on each side), and these lie in {dist > r/2}.
f := f(S~), f' := f(T~), g := f+f' <= 4.2q_0; g_* := the measure of all far components of both sets; g_1 := g-g_* >= 0.
*Content* a(Q) of a far component Q of S~: the infimum of the b with A_y(S~,T~) <= b uniformly on Q; for T~ in the same way with A_xi(T~,S~). c := the largest content of a far component of both sets (c := 0 if there are none). All exponents of (S~,T~) are <= A_* := 2C_0.

## 2. The set without its far components
Let S_1, T_1 be S~, T~ without their far components. **Claim:**
 (2.1) g_*+.012(d(S_1)+d(T_1)+g_1) < 4c+2.2D^3.
*Proof.* Proposition M applies to (S_1,T_1) with M = 2, B = B_1 := C_0(2+2e_1) and eta = g_1, if g_1 > 0. Indeed f(S_1)+f(T_1) = g_1 <= 4.2q_0 <= 2eta_0(2,B_1), if q_0 is small, and |S_1\K|, |T_1\K'| <= 2.1q_0 <= eta_0(2,B_1). (i): the points of S_1 with dist > r lie in at most two components, of lengths <= f(S_1) <= eta. (ii): Lemma C; T_1 lies in an interval of length 1+2.06r. If g_1 = 0, then (i), (ii) are empty for every eta > 0; let eta -> 0. So A(S_1,T_1) <= (1/2)|S_1||T_1|-.006(d(S_1)+d(T_1)+g_1). We remove first the far components of S~ and then those of T~; each time the price in A is at most c. So 2A(S~,T~) <= 4c+|S_1||T_1|-.012(d(S_1)+d(T_1)+g_1). As |S_1|, |T~| >= 1, |S_1||T_1| <= |S~||T~|-g_*. Now use (1.2). QED

*Consequences.* m(S~) >= m(S_1), so d(S~) <= |S~\S_1|+d(S_1), and the same for T~.
 (2.2) *If c <= D^3, then g <= 520D^3 and d(S~)+d(T~) <= 520D^3.*
 (2.3) *If c > D^3, then g_* <= 6.2c and g <= 520c.*

## 3. The number of heavy far components
**Lemma 1.** *Let c > D^3. For every k in (0,1): if g_* <= g(k) := 10^{-8}k^2/C_0^2, then the far components Q of S~ and those of T~ with a(Q) > kc are covered by n(k) <= C/k^2 intervals of length 1. The number n(k) depends only on k (and C_0).*
*Proof.* This is Section 2 of [ABS] with Nazarov's inequality in the place of (H). Put
 rho := max{32c^{1/2}, k/(832C_0)}, Delta := 4A_*/rho+8rho+8, P := the smallest integer >= Delta/rho.
(3.1) (4/pi)(c/rho+2A_*/Delta) < 2rho, because c/rho <= rho/1024 and 2A_*/Delta <= rho/2.
(3.2) g_* <= rho/4. [Otherwise g_*^2 > 64c >= (64/6.2)g_*, so g_* > 10; but g_* <= 4.2q_0.]
*Outer components:* the far components that are contained in {dist >= Delta}. Go through the outer components of S~ in the order of decreasing contents and select Q if it has a distance >= 2rho from all components selected before; do the same with T~. Let Q_1, ..., Q_N be all selected components of both sets, with contents c_1 >= c_2 >= ... >= c_N, c_j := 0 for j > N; m_j := the measure of the set (S~ or T~) to which Q_j belongs in the closed rho-neighbourhood of Q_j; m_j := 0 for j > N; N(w) := #{j : c_j > w}.
(3.3) sum m_j <= g_*. [For each set the neighbourhoods have at most end points in common, and they lie in {dist >= Delta-rho}, where there are only far components.]
(3.4) Every outer component with content > w lies in the (2rho+g_*)-neighbourhood of a selected component of the same set with content > w.
*Claim:* c_j <= w+8C_0 rho m_j(P+N(w)) for all j and all w >= 0. For j > N this is trivial. Let Q_j be in S~ (the other case is the same). Let T^ be T~ without its outer components with contents <= w. By removal A_y(S~,T~) <= w+A_y(S~,T^) on S~. Let S_0 be the part of S~ in the closed rho-neighbourhood of Q_j, S_r the closure of the rest. The exponents of (S~,T^) on S_r are <= c on far components, at a distance >= rho from Q_j, and <= A_* on the other ones, which lie in {dist < 1.03r}, at a distance >= Delta/2 from Q_j. By (3.1) and the decoupling theorem (with rho as the thickening) and Nazarov's inequality A_y(S~,T^) <= A_y(S_0,T^_rho) <= C_0 m_j|T^_rho| uniformly on Q_j. The components of T^ that are not outer have lengths <= 1 and meet {dist < Delta}; with their rho-neighbourhoods they lie in an interval of length 1+2(Delta+1+rho) <= 3Delta. The outer components of T^ have contents > w; by (3.4) and (3.2) they contribute at most N(w)(g_*+2(2rho+g_*)+2rho) <= 7rho N(w). So |T^_rho| <= 8rho(P+N(w)). This is the claim.
Lemma 6 of [ONE] with M_j = 8C_0 rho m_j gives c_{2P} <= 64C_0 rho g_*. This is <= kc: if rho = k/(832C_0), it is kg_*/13 <= kc by (2.3); if rho = 32c^{1/2} >= k/(832C_0), then c^{1/2} >= k/(26624C_0), and 2048C_0 c^{1/2}g_* <= kc follows from g_* <= g(k). So fewer than 2P selected components have contents > kc. By (3.4) the outer components with contents > kc lie in fewer than 2P intervals of length 5rho for each of the two sets. The other far components lie in {dist <= Delta+1}. As k/(832C_0) <= rho <= 32A_*^{1/2}+1, we have rho <= C, Delta <= C/k, P <= C/k^2. Explicitly: rho_k := k/(832C_0), R := 32(2C_0)^{1/2}+1, Delta_k := 8C_0/rho_k+8R+8, P_k := Delta_k/rho_k+1. Then rho_k <= rho <= R, Delta <= Delta_k, P <= P_k, and n(k) := the integer part of 4P_k(5R+1)+2Delta_k+4 is enough. QED

**Lemma 2.** *There is an absolute C_7 >= 1 with c <= C_7 g, if c > D^3 and g_* <= g(1/2).*
*Proof.* Let a(Q) = c, Q in S~ (the other case is the same). Let T^ be T~ without the far components with contents <= c/2. By Lemma 1 T^ is covered by n(1/2)+2 intervals of length 1. By removal and Lemma C for (S~,T^), uniformly on Q, A_y(S~,T~) <= c/2+C_0(n(1/2)+2)(1+2e_1)f. So c <= c/2+C_0(n(1/2)+2)(1+2e_1)g. QED

## 4. The main case: c > D^3
Let k := 1/(800C_7), and g_* <= min{g(1/2),g(k/2)}. Remove from S~ the far components with contents <= kc, and then from T~ those with contents <= kc. The rest is S', T'; l := |S~\S'|+|T~\T'|. So
 (4.1) A(S~,T~) <= 2kc+A(S',T'), |S'||T'| <= |S~||T~|-l, f(S')+f(T') = g-l.
**Claim:** Proposition M applies to (S',T') with eta := 3g (g > 0: as c > D^3 > 0, there are far components, so g >= g_* > 0) and with numbers M, B that are absolute.
*(ii).* By Lemma 1 S' and T' are each covered by n(k)+2 intervals of length 1. Lemma C gives A_y(S',T') <= C_0(n(k)+2)(1+2e_1)g on {y in S' : dist >= r}, and the same for T'. So (ii) holds with B := C_0(n(k)+2)(1+2e_1).
*(i).* Let Q be a far component of S'; so a(Q) > kc. Let T^ be T~ without the far components with contents <= kc/2; by Lemma 1 T^ is covered by n_1 := n(k/2)+2 intervals of length 1, and A_y(S~,T~) <= kc/2+A_y(S~,T^). So the inequality A_y(S~,T^) <= kc/3 does not hold uniformly on Q. We use decoupling twice.
 *First,* let y in S~, dist(y) >= 3r/4. Divide S~ into the part in {dist <= r/2} and the closure of the rest, which has the measure f. The exponents on the first part are <= A_*, its distance from y is >= r/4, and (4/pi)·4A_*/r < 8A_*/r. So A_y(S~,T^) <= C_0 f n_1(1+8A_*/r) <= C_8 g uniformly for these y.
 *Second,* let I be an interval of length g/2 that meets Q. S_0 := the part of S~ in I+[-g,g], S_r := the closure of the rest. S_r has a distance >= g from I. The exponents of (S~,T^) on S_r are <= C_8 g at the points with dist >= 3r/4, and <= A_* at the other points, which have a distance >= r/8 from I, because I lies in {dist >= r-g/2} and g <= .042r. So M_[m] <= (4/pi)(C_8+8A_*/r) < 2e_2 on I, e_2 := C_8+8A_*/r, and A_y(S~,T^) <= C_0|S_0| n_1(1+2e_2) =: C_9|S~ n (I+[-g,g])| uniformly on I n Q.
 Finitely many such intervals I cover Q. So for one of them |S~ n (I+[-g,g])| >= kc/(3C_9). Choose a point y_Q of I n Q; then |S~ n [y_Q-2g,y_Q+2g]| >= kc/(3C_9). Take a maximal family of points y_1, ..., y_N among the y_Q such that the intervals [y_i-2g,y_i+2g] are disjoint. They lie in {dist > r/2}, so N kc/(3C_9) <= f <= g <= 520c by (2.3), and N <= 1560C_9/k. For every far component Q of S' there is an i with |y_Q-y_i| <= 4g, and |Q| <= g; so Q lies in [y_i-5g,y_i+5g]. The at most two components of S' that are not far and have points with dist > r have lengths <= g. So (i) holds with the smallest integer M >= 1560C_9/k+2 [the intervals have length <= 10g <= 4eta]. The same for T'.
*Conclusion.* Let q_0 be so small that 6.3q_0 <= eta_0(M,B). Then |S'\K|, |T'\K'| <= 2.1q_0 <= eta_0(M,B) and eta = 3g <= 12.6q_0 <= 2eta_0(M,B). Proposition M and (4.1) give
 2A(S~,T~) <= 4kc+|S~||T~|-l-.014(d(S')+d(T')+g-l)+.006g <= |S~||T~|+4kc-.008g-.014(d(S')+d(T')).
By Lemma 2 4kc <= 4kC_7 g = .005g. So (1.2) gives .003g+.014(d(S')+d(T')) < 2.2D^3. As d(S~)+d(T~) <= l+d(S')+d(T') and l <= g,
 (4.2) g <= 734D^3, d(S~)+d(T~) <= 900D^3, c <= 734C_7 D^3.

## 5. End of the proof of Theorem 5+
By (2.2) and (4.2) we have in all cases, with C_10 := 734C_7,
 (5.1) d(S^#)+d(T^#) <= 1000D^3 =: e_3, c <= C_10 D^3.
The rest is the last step of [ABS], Section 3. Let D = d(T) (otherwise exchange S and T). Step 2 of [SD], Section 3, uses only d(S^#) < e_3 (small) and (1.1). It gives a window J_1 of S, the hull of consecutive components of S that contains J_S, with |J_1\S| <= e_S+2s, |S\J_1| <= mu := 100e_3 log(32/s), s := e_3^{1/2}; J_1 consists of the components of S^# whose gap distance from the maximum point is < s, and of the gaps between them. Remove from S and from T all components that have a point at a distance > 10 from J_S, resp. J_T. They correspond to far components of S~, T~; so their contents for (S,T) are <= |J_S||J_T|c <= 1.1c. They do not lie in J_1: J_S has a gap distance < s from the maximum point, and the gaps between J_S and such a component have together a length > 9.9, because the measure of S outside J_S is < 2q_0; so their gap distance is > 9 > s. The remaining sets S_in, T_in have hulls <= 22, and 2A(S_in,T_in) > 1-c_1, c_1 := 4.4c <= 1/2. Lemma B of [SD] for (S_in,T_in), J = J_1, h = 22, and 2m(T_in) <= 2m(T) = 1-D give
 (1-c_1)/(1-D) <= 1+e_S+2s+(12h^2 mu)^{2/3}.
The left side is >= 1+D-2c_1. So D <= 2c_1+D^3+2s+(12h^2mu)^{2/3} <= C(D^3+D^{3/2}+(D^3 log(1/D))^{2/3}) <= CD^{3/2}. This is false for 0 < D <= d_0, if d_0 is small. QED

## 6. Order of the constants
C_0, r, e_1, A_*; B_1, eta_0(2,B_1); n(1/2), g(1/2), C_7; k, n(k), g(k/2), n(k/2), n_1, C_8, e_2, C_9, M, B, eta_0(M,B). Then q_0 with q_0 <= r/100, 6.3q_0 <= min{eta_0(2,B_1),eta_0(M,B)}, 4.2q_0 <= min{g(1/2),g(k/2)}. Then d_0. No constant depends on S or T, and none of the first group depends on q_0.

## 7. Remarks
1. *Where (H) was used before.* In [ABS]: (1.1) g_* <= 13c (now (2.1), from Proposition M for the sets without far components); Lemma 2 there (now Nazarov's inequality; only the constant changes); Proposition A'' (now Section 4, with Proposition M in the place of the theorem of SMALL_PARTS); Corollary 5 there, through Lemma 1(a) of [SF] (now Lemma C); and Proposition A of [SD] in the case without far components (now (2.1) with c = g_* = 0).
2. *Good sets.* Let G be a finite union with d(G) < d_*|G|. For small h > 0 the set G+[-h,h] has the same property, because u_{G+[-h,h]} -> u_G uniformly. So kappa(E,G+[-h,h]) <= pi|E||G+[-h,h]| for all finite unions E, and G is *good* in the sense of the sheet. Hence for every eps > 0 there is C = C(G,eps) with C(E,tG) <= C e^{(pi+eps)t|E||G|} for all t > 0 and every measurable E of finite measure.
3. The number d_* is not computed.
