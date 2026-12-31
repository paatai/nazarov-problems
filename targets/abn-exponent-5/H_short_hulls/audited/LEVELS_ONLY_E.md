Curated by Paata Ivanisvili

# N131: sets S with small hull and small level are good against EVERY T; any number of components of S and T, no noise theory (line E)

**Status.** 30 December 2026. The reduction (Sections 1–5) is proved completely. The remaining statements (Q0)–(Q3) are explicit inequalities for the function u of unions of AT MOST THREE intervals (at most 4 real parameters); they were checked in floating point on graded grids, with rounding in the safe direction and the safety factors stated in Section 6 (no interval arithmetic). So: [proved, computer-assisted; the computer part is finite and low-dimensional].

Quoted: (S1), (S3) of `../energy/near_intervals.md`, Lemma 13; Theorem 1 and Lemma 2 of `FEW_COMPONENTS_E.md` ("[FC]"). No ∂̄, no reflections, no bound of `../one_set_D` is used.

## 0. Notation and result
u_T, M_T = 2max u_T, w_T(K) = 2max_K u_T (level of the component K), H_T = |hull T|. S and T are finite unions of bounded closed intervals.

**Theorem 1.** *Let (M,H) be one of the pairs*
 (.92,1.03), (.91,1.05), (.87,1.10), (.84,1.15), (.81,1.20), (.76,1.25), (.72,1.30), (.68,1.35), (.61,1.40).
*Let |S| = 1, M_S ≤ M, H_S ≤ H. Then A(S,T) ≤ ½|S||T| for every finite union T.*

**Corollary 2 (windows).** *Let |S| = 1, S = S_0∪S_1 (unions of components), 2A_x(S,T) ≤ c < 1 uniformly on S_1 for all T with |T| = 1. If M_{S_0} ≤ (1−c)M and H_{S_0} ≤ (1−c)H for one pair of the list, then S is good: A(S,T) ≤ ½|T| for all T.*

In terms of the defect d(S) = 1−M_S and the total gap length G_S = H_S−1: S is good if d(S) ≥ .08, .09, .13, .16, .19, .24, .28, .32, .39 for G_S ≤ .03, .05, .10, .15, .20, .25, .30, .35, .40. (Examples: two intervals of lengths .6, .4 have M_S = .68, .65, .63, .62 for the gaps .05, .1, .2, .3, two intervals .7, .3 have .76, .74, .72, .72. But the point is that S and T may have any number of components.)

*Proof of Corollary 2.* As in Theorem 2 of TWO_NUMBERS_E.md it is enough to show 2A(S_0,T) ≤ 1−c =: θ for |T| = 1. The proof of Theorem 1 below uses only that 2A(S_0,T) is at most each of the numbers (1.1); if 2A(S_0,T) > θ, then (1.1) holds with > θ, and division by θ gives (1.1) for the numbers M_{S_0}/θ ≤ M, H_{S_0}/θ ≤ H. ∎

## 1. Failing sets T
Let |T| = 1 (scaling), M, H as in Theorem 1 and suppose 2A(S,T) > 1. A *window* J is the hull of some consecutive components of T; ω(J) is the largest level w_T(K) of the components K ⊄ J, ω(hull T) := 0. By (S3) and (S1) (see (α), (β) in PAIR_METHOD_E.md) 2A(S,T) ≤ H·M_T and 2A(S,T) ≤ |J|M+Hω(J) for all windows J. So
 (1.1) H·M_T > 1, |J|M+Hω(J) > 1 for every window J.
Put λ = M/H, ρ = 1/H, D_0 = 1/M−1, η = H_T−1/M. The window hull T gives η > 0. For a window J let μ(J) be the measure of T outside J and Γ(J) the total length of the gaps of T outside J; |J| = H_T−μ(J)−Γ(J). So (1.1) is
 (1.2) M_T > ρ; ω(J) > λ(Γ(J)−η+μ(J)) for every window J.
The total length of all gaps of T is H_T−1 = D_0+η. We call sets T with (1.2) *failing* and show that there are none.

## 2. Moving gaps
**Lemma 1.** *Let b be a component of T, I ≠ ∅ a set of gaps on one side of b with total length c, Q a set of gaps on the other side with total length ≥ c′ > 0 (or Q = ∅). For j ∈ I, j′ ∈ Q let T_{jj′} be the set that arises from T if all gaps except j, j′ are closed and these two get the lengths c, c′ (only j, if Q = ∅). Then w_T(b) ≤ max_{j,j′} (level of the block of T_{jj′} that contains b).*
*Proof.* Close all gaps not in I∪Q and shorten the gaps of Q proportionally until their sum is c′; the level of b does not decrease ([FC], Theorem 1 and Lemma 2). Let now g = ((g_j)_{j∈I},(g_{j′})_{j′∈Q}), Σ_Ig_j = c, Σ_Qg_{j′} = c′, all coordinates > 0. Then g = Σ_{j,j′}(g_j/c)(g_{j′}/c′)·(ce_j+c′e_{j′}) is a convex combination. The level W of the block of b is a convex function of the gaps in the open orthant. Apply this to the points (1−ε)(ce_j+c′e_{j′})+εg, whose mean with the same weights is g, and let ε → 0; by [FC], Lemma 2, the limits are at most the levels in T_{jj′}. ∎

*Levels of few blocks.* [x_1|g_1|x_2|g_2|x_3] denotes the union of consecutive intervals of lengths x_i with gaps g_i. Let
 V_2(x;c) = level of the right block of [1−x|c|x]; V_3(x,y;c,c′) = level of the middle block of [1−x−y|c|x|c′|y], V_3(x,0;c,c′) := V_2(x;c);
 V̂_2(μ;c) = sup_{0<x≤μ}V_2(x;c), V̂(x̄,μ;c,c′) = sup{V_3(x,y;c,c′) : 0 < x ≤ x̄, y ≥ 0, x+y ≤ μ};
 V_c(m_2,m_1;l,r) = sup of the level of the middle block of [y_2|l|1−y_1−y_2|r|y_1] over y_1 ≥ m_1, y_2 ≥ m_2, y_1+y_2 < 1 (if l = 0 or r = 0, the outer block on this side is joined to the middle one).
All of them are nonincreasing in the gaps. *Outer mass* of a gap on the right (left) of a window or component: the measure of T to the right (left) of the gap.

## 3. A crude bound for the gaps outside of a window
**Lemma 3.** *Let T be failing, J a window, G = Γ(J)−η > 0. Then λG/2 < V̂_2(μ(J);G/4).*
*Proof.* Let J_1 = J; as long as J_i ≠ hull T let b_i be a component outside J_i of level ω(J_i) and J_{i+1} = hull(J_i∪b_i). The last window is hull T, where Γ−η = −η < 0. Let i be the largest index with Γ(J_i)−η ≥ G/2. Then Γ(J)−Γ(J_{i+1}) > G/2, so on one side of J the gaps in J_{i+1}∖J have a total length > G/4. Let l ≤ i be the last index for which b_l lies on this side. The gaps between J and b_l have the total length c > G/4, and w_T(b_l) = ω(J_l) > λ(Γ(J_l)−η) ≥ λ(Γ(J_i)−η) ≥ λG/2. Lemma 1 (I = the gaps between J and b_l, Q = ∅) gives w_T(b_l) ≤ max_jV_2(m_j;c), m_j ≤ μ(J) the outer mass of the gap j. ∎

## 4. The sharp bound for the gaps outside of a window
Let 0 < μ_0 < μ_1 < … < μ_K < 1, 0 < Φ_0 ≤ Φ_1 ≤ … ≤ Φ_K, and let Φ be the step function Φ(0) = 0, Φ(μ) = Φ_0 for 0 < μ ≤ μ_0, Φ(μ) = Φ_k for μ_{k−1} < μ ≤ μ_k. Let 0 < ζ < ½. For k ≥ 1 let μ_k^- be the largest μ_j, 0 ≤ j < k, with Φ_j < (1−2ζ)Φ_k (0, if there is none), and n_k = λ((1−2ζ)Φ_k+μ_k^-).

**Proposition 4.** *Suppose that*
 (Q0) V̂_2(μ_0;Φ_0/4) ≤ λΦ_0/2;
 (Q1) V̂_2(μ_k;Φ_k) ≤ n_k for k = 1,…,K;
 (Q2) *for k = 1,…,K and every c ∈ [ζΦ_k,Φ_k) either V̂_2(μ_k;c) ≤ n_k, or there is m ∈ {0,μ_0,…,μ_{k−1}} with c′ := Φ_k−c−Φ(m) > 0 and V̂(μ_k−m,μ_k;c,c′) ≤ n_k.*
*Then Γ(J)−η ≤ Φ(μ(J)) for every failing T and every window J with μ(J) ≤ μ_K.*

*Proof.* Induction on the number of components outside J. If there is none, −η ≤ 0. Let μ = μ(J) > 0 and suppose G := Γ(J)−η > Φ(μ). If μ ≤ μ_0, Lemma 3 gives λΦ_0/2 < λG/2 < V̂_2(μ_0;G/4) ≤ V̂_2(μ_0;Φ_0/4), a contradiction to (Q0). Let μ_{k−1} < μ ≤ μ_k, k ≥ 1. Take the windows J_1 = J, J_2, … and components b_1, b_2, … of the proof of Lemma 3, and let l be the first index for which the gaps between J and b_l have a total length c ≥ ζΦ_k. It exists: otherwise Γ(J) < 2ζΦ_k < G (look at the last window hull T).
*Lower bound for w(b_l).* On both sides the gaps in J_l∖J have a total length < ζΦ_k; so Γ(J_l)−η > G−2ζΦ_k > (1−2ζ)Φ_k. If l = 1, μ(J_l) = μ > μ_{k−1} ≥ μ_k^-. If l ≥ 2, there are fewer components outside J_l than outside J, and the induction hypothesis gives Φ(μ(J_l)) > (1−2ζ)Φ_k, hence μ(J_l) > μ_k^- (Φ is nondecreasing). So (1.2) gives w(b_l) = ω(J_l) > n_k.
*Upper bound.* Let b_l be on the right of J, let μ_R, μ_L be the masses on the right and on the left of J, μ_R+μ_L = μ, I = the gaps between J and b_l; their outer masses are ≤ μ_R. If c ≥ Φ_k, Lemma 1 with Q = ∅ gives w(b_l) ≤ V̂_2(μ_k;Φ_k) ≤ n_k, a contradiction. If c < Φ_k, use (Q2). In its first case the contradiction is the same. In the second case let m, c′ be as there.
 (i) m ≤ μ_L. Lemma 1 with Q = ∅: b_l lies in a block of length ≤ μ_R ≤ μ_k−m, so w(b_l) ≤ V̂(μ_k−m,μ_k;c,c′) ≤ n_k, a contradiction.
 (ii) m > μ_L. Let m′ = m−μ_L, Q = the gaps on the right of b_l with outer mass > m′; the other gaps on the right of b_l have outer mass ≤ m′, they are the outermost ones; let r_1 be their total length. Let J″ be the window that begins with J and ends before the first of these outermost gaps (at the end of hull T, if there are none). J″ contains J and b_l, μ(J″) ≤ m′+μ_L = m, Γ(J″) = r_1+Γ_L, Γ_L = the gaps on the left of J. By the induction hypothesis r_1+Γ_L−η ≤ Φ(m). So the gaps of Q have the total length Γ(J)−Γ_L−c−r_1 ≥ Γ(J)−η−c−Φ(m) = G−c−Φ(m) > c′ > 0. Lemma 1 with I, Q, c, c′: w(b_l) ≤ max V_3(m_j−m_{j′},m_{j′};c,c′), where m_j ≤ μ_R, m_{j′} > m′; so m_j−m_{j′} ≤ μ_R−m′ = μ−m ≤ μ_k−m and m_j ≤ μ_k. Hence w(b_l) ≤ V̂(μ_k−m,μ_k;c,c′) ≤ n_k, a contradiction. ∎
*Remark.* For one block of length μ at the distance G from the rest (1.2) says λ(G+μ) < V_2(μ;G) (η = 0). The functions Φ found in Section 6 are only 3–6 % larger than the solution of this equation: one block is the best way to carry a long gap. In (Q2) the choice of m is essential: gaps with outer mass ≤ m are short by induction, so the rest of the gaps beyond b_l separates a mass > m from b_l.

## 5. End of the proof
Let a be a component with w_T(a) = M_T > ρ. For m ≥ 0 let R(m), L(m) be the total length of the gaps on the right, on the left of a with outer mass > m. These functions are nonincreasing.
 (5.1) R(m_1)+L(m_2) ≥ D_0−Φ(m_1+m_2), if m_1+m_2 ≤ μ_K;
 (5.2) ρ < V_c(m_2,m_1;L(m_2),R(m_1)) for all m_1, m_2 ≥ 0.
*Proof.* (5.1): let J be the window around a that ends on the right before the first gap with outer mass ≤ m_1 and on the left before the first one with outer mass ≤ m_2. μ(J) ≤ m_1+m_2, Γ(J) = D_0+η−R(m_1)−L(m_2); Proposition 4. (5.2): Lemma 1 for b = a, I and Q the gaps counted in L(m_2) and R(m_1) (if one of the sets is empty, or both, the outer block is joined to the middle one). ∎
 (Q3) *There are no nonincreasing functions R, L ≥ 0 with (5.1) and (5.2).*
This is checked by elimination on a grid m_i = ih: let lo_i, up_i be a lower and an upper bound that hold for R(m_i) and for L(m_i) (at the start 0 and ∞). As V_c is nonincreasing in l and r, (5.2) gives L(m_j) ≤ sup{l : V_c(m_j,m_i;l,lo_i) > ρ} for every i, and the same bound for R(m_j) by symmetry; (5.1) gives L(m_j), R(m_j) ≥ D_0−Φ(m_i+m_j)−up_i. Repeat, use the monotonicity in i, stop with a contradiction when lo_j > up_j for some j. If (Q0)–(Q3) hold, there is no failing T, and Theorem 1 is proved. ∎

## 6. The computation
**Programs** (folder `code/levels_only/`): `lev3.h` (levels of at most 4 intervals: the period equations for u′ = Q/√∏(x−a_i)(x−b_i), graded Gauss–Legendre panels, so that gaps down to 10^{−9} are resolved; compared with a second program and with the asymptotic formula for a short interval, relative differences ≤ 10^{−4}), `verify_out.c` (Q0)–(Q2), `verify_center.c` (Q3), `mono.c`.
**Suprema over lengths.** In V̂_2, V̂, V_c the suprema were reduced by the following monotonicities, which were tested on 60 000 random samples each (smallest ratio 1.000000): V_2(x;c) increases in x; V_3(x,s−x;c,c′) increases in x for fixed s; the level of the middle block of [y_2|l|1−y_1−y_2|r|y_1] decreases in y_1 and y_2 (in addition it was evaluated on a grid of (y_1,y_2) with step .05 in all cases with a value < ρ at the corner; the maximum was always at the corner y_i = m_i). So V̂(x̄,μ;c,c′) = max_yV_3(x̄,y;c,c′), 0 ≤ y ≤ μ−x̄, or V_2; y was taken on a grid of 9 points (the maximum was at y = 0 or y = μ−x̄ in 99.6 % of the cases; comparison with 65 points on 6000 random samples (`ygrid.c`): relative error ≤ 1.1·10^{−3}, less than the reserve .002 of the factor .998).
**Tables Φ.** For each λ of the list below μ_k = 10^{−5}·1.03^k up to .7 (K = 378), ζ = .004, c in cells of ratio 1.03; in a cell [c_−,c_+] the level is computed with c_− and c′ with c_+ (safe, the levels are nonincreasing in the gaps); all inequalities are required with the factor .998. Φ_k is increased from Φ_{k−1} in steps of .3 % until (Q1), (Q2) hold. Examples: λ = .5385: Φ(.25) = .295, Φ(.5) = .484 (one block: .282, .464); λ = .6667: .211, .314 (one block: .199, .296).
**Elimination.** Grid m_i = .02i, i ≤ 25; ρ is replaced by ρ−10^{−4}. A table for λ_0 may be used for all M/H ≥ λ_0 (failing sets for M/H satisfy (1.2) with λ_0). Result (contradiction lo_j > up_j at m = m_j):
 (M,H) = (.92,1.03): λ_0 = .8571, m = .02, .0285 > .0004; (.91,1.05): .8571, m = .04, .0080 > .0076 [(.90,1.05) with an independent coarser table: .0438 > .0001]; (.87,1.10): .7727, m = .04, .0435 > .0147; (.84,1.15): .7083, m = .08, .0273 > .0131; (.81,1.20): .6667, m = .10, .0334 > .0156; (.76,1.25): .5833, m = .12, .0415 > .0249; (.72,1.30): .5385, m = .14, .0480 > .0202; (.68,1.35): .5000, m = .16, .0457 > .0410; (.61,1.40): .4286, m = .16, .1023 > .0482.
 Further pairs, used in SHORT_HULLS_E.md: (.90,1.06): .8182, m = .04, .0227 > .0002; (.89,1.08): .8182, m = .04, .0250 > .0190.
With coarser tables (ratio 1.04, cells 1.05, ζ = .006, factor .995, 12 lengths instead of the monotonicities) and the grid .025 the pairs (.9,1.05), (.85,1.1), (.8,1.2), (.7,1.2), (.7,1.3), (.65,1.35), (.6,1.4) were obtained as well. *Independent check:* a separate program (closure.py, center.py; other quadrature, Φ := 1.1·(one-block solution)) confirms (Q1), (Q2) in the limit form (ζ → 0) with a reserve ≥ 4 % for μ = 10^{−4}…½, and the elimination for (.7,1.2), (.7,1.3), (.8,1.2), (.8,1.15), (.85,1.1), (.9,1.05).
**How sharp is it?** The supremum over all T of the smallest of the numbers (1.1) is attained by two intervals (search with 2 to 6 components): it is .950 for (.8,1.2), .925 for (.7,1.3), .914 for (.6,1.4), .968 for (.85,1.15), .986 for (.8,1.3), 1.005 for (.88,1.2). So with (S1), (S3) alone the limit is about M = .87, .81, .73 for H = 1.2, 1.3, 1.4. With the noise bound B⁺ added (V* in TWO_NUMBERS_E.md) it is .88, .85, .81, .78, .70 for H = 1.2, 1.3, 1.5, 1.7, 2.

## 7. Remarks
(1) Proposition 4 holds for every pair (S,T) with 2A(S,T) > 1, with λ = M_S/H_S for the gaps of T, and with the roles exchanged for the gaps of S. It says that in a counterexample outer parts are never dust: a total gap length G outside of a window needs at least the mass of the single block that would carry it, up to 6 %. It may be used in the other parts of the proof (weights of the reflection tests, windows) to remove the number of components.
(2) The same scheme works for any list of tests that are built from levels, lengths and exit weights on intervals that move with the components, because all these functionals are convex in the gaps.
