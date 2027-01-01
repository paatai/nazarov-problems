Curated by Paata Ivanisvili

# N131: the determinant of the components and the common peak: two exact inequalities, and what symmetry of the critical pairs would give (line H, 31 December 2026)

**Status.** Final text, 31 December 2026: `H_common_peak.md` (line H, md5 6863a81589d946c1cbae64ca097dc021) with the fixes of the hostile audit (reports/peak_audit_hostile.md), marked [FIX ...]. Blind reconstruction at level 1: reports/peak_blind_reconstruction.md; all statements of its list (Theorems 1 and 2, Theorem 3 (a) and (c)) are proved there. Lemma E was not in the list; its proof is from the hostile audit and was checked by the second reader of the sheet. Sections 1 to 4 are complete proofs, except for remark (4) in Section 3, which is not used there; the inequalities are exact for every size of |S||T|. They use only the one-interval theorem (1.1). No computer is used in them. Section 5: numerical facts, one conjecture, and what is missing for the finite case (question (A) of the sheet N131); nothing in Section 5 is proved except where it says so.
*Theorem 1 is not the best result on two equal intervals:* the paper `paper/abn-two-intervals` has the exact inequality ε(S,T) ≥ ε_{|S||T|} for T = two intervals of equal length at any distance and every measurable S. Theorem 1 is another short proof of the exponent, with a weaker factor.

## 0. Notation
e(u) = e^{2πiu}, F̂(ω) = ∫F(x)e(−ωx)dx, PW_T = {F ∈ L²(ℝ): F̂ = 0 off T}. S and T are finite unions of bounded intervals ("components"), Q_T = the projection onto PW_T.
λ_0(S,T) = max{∫_S|F|²/∫|F|² : F ∈ PW_T, F ≠ 0} < 1, ε(S,T) = 1−λ_0(S,T); F_0 = a function in PW_T for which the maximum is attained (top function). ε_n = ε(two intervals with product of lengths n); ε_n decreases in n and ε_n ~ 2π(2n)^{1/2}e^{−πn}. A(S,T) = limsup_{t→∞}(2πt)^{−1}log(1/ε(S,tT)) [FIX F1: this definition was missing]. S is symmetric if S = c−S for some c; its centre is c/2. T is optimal for S if ε(S,T′) ≥ ε(S,T) for all measurable T′ with |T′| = |T|.

## 1. Tools
**(1.1) One-interval theorem** (Abreu, Speckbacher, arXiv:2607.19192, Theorem 1.1; another short proof of the exponent: `../Q_one_interval/ONE_INTERVAL_v2.md`). *If I is an interval and E has finite measure, then ∫_{ℝ∖E}|W|² ≥ ε_{|E||I|}∫|W|² for all W ∈ PW_I.* (That other text proves the inequality with e^{−π|E||I|} in place of ε_{|E||I|}. If one uses it, all results below hold with e^{−πn′} in place of ε_n′ (and with t^{−1} in place of t^{−1/2} in the consequence of (2.1)), so the exponent does not depend on the theorem that is quoted here.)

**(1.2)** If W ∈ PW_I, then |W(x)|² ≤ |I|·‖W‖² for all x.

**(1.3)** If F_j ∈ PW_{T_j}, T_j intervals, j = 1, …, N, then every product F_1(x+s_1)⋯F_N(x+s_N) is in PW_I with I = T_1+…+T_N, an interval of length |T_1|+…+|T_N|.

**(1.4) Phase at a maximum point.** Let G ∈ PW_{[α,β]} and |G(x_1)| = max_ℝ|G| > 0. Then 2πα ≤ Im(G′/G)(x_1) ≤ 2πβ.
*Proof.* G_1(z) = G(z)e(−αz) is bounded in the upper half-plane, so |G_1(x_1+iy)| ≤ max_ℝ|G_1| = |G_1(x_1)| for y > 0. Hence 0 ≥ ∂_y log|G_1(x_1+iy)| at y = 0, which is −Im(G_1′/G_1)(x_1) = −Im(G′/G)(x_1)+2πα. The other inequality: the same with G(z)e(−βz) in the lower half-plane. ∎

## 2. Theorem 1 (T = two equal intervals, S arbitrary)
**Let T = (−β,−α)∪(α,β), 0 < α < β, and let S be a union of M bounded intervals. For 0 < h ≤ (3α/β)^{1/2}/(2πβ):**
 (2.1) **ε(S,T) ≥ λ_0(S,T)·(2παh)²/(16|S||T|)·ε_n′, n′ = (|S|+Mh)|T|.**
In particular (take h = min{(3α/β)^{1/2}/(2πβ), 1/(M|T|)}) for fixed S and T: ε(S,tT) ≥ c(S,T)t^{−1/2}e^{−πt|S||T|}, t ≥ 1; so A(S,T) ≤ ½|S||T|. The same with S and T exchanged, and for all translates of T.

*Proof.* T = −T, so complex conjugation maps PW_T to itself; real and imaginary part of a top function are zero or again top functions. So there is a real top function F; ‖F‖ = 1. Let F_1 be its part with spectrum in (α,β); then F = F_1+F̄_1. Let m = max|F_1| = |F_1(x_1)|. Put
 W(x) = F_1(x+h/2)·conj F_1(x−h/2)−conj F_1(x+h/2)·F_1(x−h/2).
(i) By (1.3) W ∈ PW_{(−(β−α),β−α)}; this interval has length 2(β−α) = |T|.
(ii) Adding and subtracting conj F_1(x+h/2)·conj F_1(x−h/2) gives W(x) = F(x+h/2)·conj F_1(x−h/2)−conj F_1(x+h/2)·F(x−h/2), so |W(x)|² ≤ 2m²(|F(x+h/2)|²+|F(x−h/2)|²). Let E = (S−h/2)∪(S+h/2), |E| ≤ |S|+Mh. If x ∉ E, then x±h/2 ∉ S; hence ∫_{ℝ∖E}|W|² ≤ 4m²∫_{ℝ∖S}|F|² = 4m²ε(S,T).
(iii) k(s) = F_1(x_1+s/2)·conj F_1(x_1−s/2) is a function of s with spectrum in [α,β], |k| ≤ m², k(0) = m². Let q = Im k; W at x_1 (with h = s) is 2iq(s). q is odd, q′(0) = m²·Im(F_1′/F_1)(x_1) ≥ 2παm² by (1.4), |q‴| ≤ (2πβ)³m² (Bernstein). So q(h) ≥ 2παhm²−(2πβh)³m²/6 ≥ παhm² for the h in the theorem, and |W(x_1)| ≥ 2παhm².
(iv) (1.1), (1.2): 4m²ε(S,T) ≥ ε_n′‖W‖² ≥ ε_n′|W(x_1)|²/|T| ≥ ε_n′(2παh)²m⁴/|T|. Finally λ_0 = ∫_S|F|² ≤ |S|(2m)², so m² ≥ λ_0/(4|S|). ∎

## 3. Theorem 2 (common peak)
Let T be cut (up to finitely many points) into N intervals T_1 < T_2 < … < T_N, Σ|T_j| = |T|; neighbours may touch. Let F ∈ PW_T, ‖F‖ = 1, ∫_{ℝ∖S}|F|² = ε, S a union of M intervals. **Assume that there are c ∈ ℝ and constants σ_j, |σ_j| = 1, with**
 (3.1) **F̂(ω) = σ_je(−cω)p(ω) for ω ∈ T_j, p ≥ 0, m_j = ∫_{T_j}p > 0.**
(So F = ΣF_j, F_j ∈ PW_{T_j}, and every |F_j| has its maximum m_j at the same point c.) For 0 < η ≤ 1/|hull T| let
 (3.2) **Δ(η) = ∫…∫Π_{j<k}2 sin(πη(ω_k−ω_j))·Π_j(p(ω_j)/m_j)dω_j, ω_j ∈ T_j** (all factors are ≥ 0). Then
 (3.3) **ε ≥ (1−ε)·Δ(η)²/(N^{N+2}|S||T|)·ε_n′, n′ = (|S|+M(N−1)η)|T|.**

*Proof.* We may take c = 0. Let h_i = (i−(N+1)/2)η, i = 1, …, N, and W(x) = det(F_j(x+h_i))_{i,j=1..N}.
(i) By (1.3) W ∈ PW_I with an interval I of length Σ|T_j| = |T|.
(ii) Let j* be an index with m_{j*} = max m_j. The determinant does not change if column j* is replaced by the sum of all columns, that is, by (F(x+h_i))_i. [FIX C2: words] The other columns have Euclidean norm at most N^{1/2}m_j. Hadamard's inequality: |W(x)|² ≤ N^{N−1}Π_{j≠j*}m_j²·Σ_i|F(x+h_i)|². Let E = ∪_i(S−h_i); then |E| ≤ |S|+M(N−1)η, and x ∉ E means x+h_i ∉ S for all i. So ∫_{ℝ∖E}|W|² ≤ N^NΠ_{j≠j*}m_j²·ε.
(iii) W(0) = Πσ_j·∫…∫Πp(ω_j)·det(e(h_iω_j))dω. With z_j = e(ηω_j) the determinant is Π_jz_j^{−(N−1)/2}·det(z_j^{i−1}) = Π_{j<k}(z_k−z_j)(z_jz_k)^{−1/2} = Π_{j<k}2i sin(πη(ω_k−ω_j)), and 0 ≤ η(ω_k−ω_j) ≤ 1. So **nothing cancels:** |W(0)| = Δ(η)Πm_j.
(iv) (1.1), (1.2): N^NΠ_{j≠j*}m_j²·ε ≥ ε_n′‖W‖² ≥ ε_n′Δ²Πm_j²/|T|, that is ε ≥ ε_n′Δ²m_{j*}²/(N^N|T|). And 1−ε = ∫_S|F|² ≤ |S|(Σm_j)² ≤ |S|N²m_{j*}². ∎

*Remarks.* (1) Size of the factor. If 2η|hull T| ≤ 1, then 2 sin(πηd) ≥ 4ηd, so Δ(η) ≥ Π_{j<k}4ηd_{jk} with d_{jk} = dist(T_j,T_k). With η = min{1/(M(N−1)|T|), 1/(2|hull T|)} one has n′ ≤ |S||T|+1. Let N ≥ 2, n = |S||T| ≥ 1, and let g be the smallest gap of T. Then |T| ≤ |hull T| and 1/(4ηg) ≤ MN|hull T|/(2g). One may assume ε ≤ ½, because otherwise log(1/ε) ≤ log 2; so 1−ε ≥ ½. (F need not be a top function here.) So for fixed N and M the loss is a power of n and of the relative gaps: log(1/ε) ≤ π|S||T|+O(N²log(e+nMN|hull T|/g)) with an absolute constant. If pieces touch, g = 0 and this remark says nothing. [FIX C3; the formula in this form is on the sheet] For fixed shapes S, tT (t → ∞) with pieces that do not touch, and η = const/t, Δ is bounded below, and the loss is the factor const·t^{−1}.
(2) For very short T_j near the points of an arithmetic progression with step d and η = 1/(Nd) the matrix is nearly the discrete Fourier matrix: Δ² ≈ N^N, and the determinant costs almost nothing.
(3) S and T may be exchanged, up to a reflection: G = 1_SF_0/‖1_SF_0‖ is a top function of the pair (T,S) (functions supported in S, transform concentrated on T).
(4) In (iv) the number ½|E||T| can be replaced by |T|u_E(c) (Martin function of ℂ∖(ℝ∖E), u_E ≤ |E|/2), after a further small enlargement of E [Jensen's inequality for the harmonic measure; not written out]. For sets with many gaps u_E(c) is much smaller than |E|/2.

## 4. When the assumption holds
**(4.1) Bathtub [known].** *If S is optimal for T (ε(S′,T) ≥ ε(S,T) for all |S′| = |S|), then for every top function F of (S,T): S = {|F|² > λ} with some λ > 0, up to a null set.* Proof: ∫_{S′}|F|² ≤ λ_0(S′,T) ≤ λ_0(S,T) = ∫_S|F|² for all |S′| = |S|; the level sets {|F|² = λ} are null sets (F is analytic); |S| < ∞ gives λ > 0. In particular **F has no zero on S.** In the same way, if T is optimal for S: T = {|Φ|² > μ}, Φ = (1_SF)^, and Φ = λ_0F̂ on T; so F̂ has no zero on T. If S is bounded, then Φ is entire and tends to 0 at infinity; so T is, up to a null set, a bounded open set with finitely many components, and Φ has no zero on their closures.

**Lemma E (existence)** [FIX F2: added; the proof is from the hostile audit]. *Let S be bounded, |S| > 0, τ > 0. There is a set T, |T| = τ, that is optimal for S.* By (4.1) every such T is, up to a null set, a finite union of bounded intervals.
*Proof.* Let L = sup{λ_0(S,T′): |T′| = τ}. λ_0(S,T′) is the maximum of ∫_{T′}|ĝ|² over g ∈ L²(S), ‖g‖ = 1. Take g_n, T_n with ∫_{T_n}|ĝ_n|² → L. As S is bounded, the ĝ_n are uniformly bounded and uniformly Lipschitz, and sup|ĝ_n|² ≥ L/(2τ) for large n. After modulations of g_n (translations of T_n) |ĝ_n(0)| ≥ c > 0, and for a subsequence g_n → g weakly and ĝ_n → ĝ locally uniformly; so g ≠ 0. Put a = ‖g‖², r_n = g_n−g. Then ‖r_n‖² → 1−a and r̂_n → 0 locally uniformly, so there are ρ_n → ∞ with ∫_{|ω|<ρ_n}|r̂_n|² → 0, and ∫_{|ω|>ρ_n}|ĝ|² → 0. By Schwarz' inequality on |ω| < ρ_n and on |ω| > ρ_n the mixed term ∫_{T_n}ĝ·conj r̂_n tends to 0. Hence ∫_{T_n}|ĝ_n|² ≤ ∫_{T_n}|ĝ|²+∫_{T_n}|r̂_n|²+o(1) ≤ ∫_{T_n}|ĝ|²+(1−a)L+o(1), and liminf ∫_{T_n}|ĝ|² ≥ aL. ĝ ≠ 0 is entire and tends to 0 at infinity. So for μ > 0 the measure of {|ĝ|² > μ} is finite and depends continuously on μ (the sets {|ĝ|² = μ} are finite); it is 0 for large μ and tends to ∞ for μ → 0, because ĝ has only countably many zeros. So there is μ > 0 for which T = {|ĝ|² > μ} has measure τ, and ∫_T|ĝ|² ≥ ∫_{T_n}|ĝ|² for all n. So ∫_T|ĝ|² ≥ L‖g‖², and λ_0(S,T) = L. ∎
For an interval S the existence is known: F. Nicola, F. Riccardi, P. Tilli, arXiv:2607.20965, Theorem 1.3. Not known is the existence of an optimal PAIR for a given product |S||T|, where both sets vary.

**(4.2) Theorem 3.** *(a) Let S = c−S (symmetric), M components, and let T be optimal for S, with N components. Then for every top function the assumption (3.1) holds with the components T_j and with the point c/2 [FIX C1] in place of c, and*
 *ε(S,T′) ≥ ε(S,T) ≥ (bound (3.3)) for EVERY T′ with |T′| = |T|.*
*(b) Let T = c′−T, with N components, and let S be optimal for T, with M components. Then the same with S and T exchanged* [FIX F3: the formula was not written]: *for 0 < η ≤ 1/|hull S|*
 *ε(S,T) ≥ (1−ε(S,T))·Δ_S(η)²/(M^{M+2}|S||T|)·ε_n″, n″ = (|T|+N(M−1)η)|S|,*
*where Δ_S is formed as in (3.2) with |F_0| on the components of S.*
*(c) If both sets are symmetric and each is optimal for the other one, one may use the set with fewer components* [FIX F3: "gaps" and the constants were not defined]: *let K ≥ 2 be the number of its components, H the length of its hull, g its smallest gap, and K′ the number of components of the other set; let n = |S||T| ≥ 1. Then*
 *log(1/ε(S,T)) ≤ πn+C·K²log(e+nKK′H/g), C absolute.*
*Proof.* (a) Take c = 0. JF(x) = conj F(−x) maps PW_T to itself, preserves ∫_S|F|², and its transform is conj F̂. So the space of top functions is invariant under J, and it contains a function F ≠ 0 with F̂ real (F_0+JF_0 or i(F_0−JF_0)), also if λ_0 is a multiple eigenvalue. By (4.1) F̂ = Φ/λ_0 ≠ 0 on T, and Φ is continuous without zeros on the closed components, so F̂ has a constant sign on every T_j. This is (3.1) with σ_j = ±1. *λ_0 is a simple eigenvalue:* if there were two linearly independent top functions, a linear combination F ≠ 0 of them would have Φ = 0 at a given point inside T, against (4.1), which holds for every top function. So every top function is a multiple of this one, and (3.1) holds for it, too. The first inequality is the definition of "optimal". (b) is (a) for the pair (T,S). (c) If the set with fewer components is T, use (a), if it is S, use (b), both with remark (1). ∎
*Without optimality of T:* if S = −S and F̂_0 (real) has Z sign changes inside the components of T, then (3.3) holds with N+Z pieces; the pieces may touch.

**(4.3) Fixed shapes** [FIX F1: a sequence t → ∞ that is not chosen for the limsup is not enough]. Let S = −S and T be fixed finite unions of intervals whose components do not touch. If for all large t [or for one sequence t_k → ∞ with (2πt_k)^{−1}log(1/ε(S,t_kT)) → A(S,T)] there is a top function of (S,tT) with real F̂_0 without a sign change inside the components of tT, then A(S,T) ≤ ½|S||T|. *Proof.* N is fixed; for η = const/t the numbers ηd_{jk} do not depend on t; (3.3) and remark (1) give log(1/ε(S,tT)) ≤ πt|S||T|+O(log t). ∎

## 5. Consequences for the finite case (FC), numerical facts, and what is missing
(FC) is question (A) of the sheet: κ(E,Σ) ≤ π|E||Σ| for all pairs of finite unions of intervals.
**(5.1) Conjecture (SYM): a pair (S,T) in which each set is optimal for the other one is symmetric: S = c−S, T = c′−T.**
*Numerical evidence* (alternating maximization S ← {|F_0|² > λ}, T ← {|Φ|² > μ}; random starts with 1 to 4 components in each set and NO symmetry; n = 2: 267 starts, n = 4: 128 starts): 213 limits are pairs of intervals, 182 are not; all 182 are symmetric up to 1.2·10^{−5} (stopping tolerance 2·10^{−5}), and F̂_0 has a constant phase about the centre of S on every component of T up to 8·10^{−6}. All 18 critical pairs that were computed before (up to 4 × 4 components) are symmetric; there the deviation of the phase is ≤ 3·10^{−15}.
*What is false (numerically):* for a fixed T alone the best S need not be symmetric: n = 2, T = (0,.352)∪(.396,.747)∪(1.013,1.728)∪(2.711,3.293), |S| = 1: best S found (268 starts) = (0,.3212)∪(.7259,1.4048), ε = .2053; best symmetric one that was found: ε = .2234, two intervals of length .5 with the gap .369 [FIX F4: the number was .23086; 709 symmetric starts in the audit]. (In 354 of 355 random cases the best S is symmetric.)
*Added on 31 December 2026, after the run (numerical):* for n = 5, 6 and 8 there are pairs of level sets without symmetry. In all known examples one of the two sets has a better partner, so they do not contradict (5.1). See the dated note in `../AUDIT.md`, part P.
*Added on 31 December 2026, 20:25 PT (numerical):* there are also such pairs for n < 4, and for some of them (for example n = 2.3718, 2.7398, 3) no better partner was found, neither for S nor for T. So (5.1) is numerically false as it stands. The examples are far from the smallest ε for their n and say nothing against (ii) in (5.2). See the second note on (5.1) in `../AUDIT.md`, part P, and `code/unsymmetric_pairs.py`.

**(5.2) So (FC) follows from:** (i) existence of a minimizing pair for given n = |S||T| [or a substitute]; (ii) (SYM) for minimizing pairs; (iii) for these pairs K = min{M,N} so small, and the gaps so large, that the loss in (3.3) is e^{o(n)}: K² log(e+nKK′H/g) = o(n) as in Theorem 3 (c), or a sharper use of (3.3) for K ~ n^{1/2}.
*To (iii):* for the grid states (K × K, n ~ K²) remark (4), if it holds (its proof is not written out), leaves room: with the best η the bound 2π|T|u_E(c)−2 log Δ+2 log N! (N! can be improved to N^{N/2}) is, for these pairs, 9.36 (πn = 9.42) for 2 × 2 at n = 3; 16.05 (15.71), 26.91 (25.13) for 3 × 3 at n = 5, 8; 16.78 (15.71), 22.40 (21.99), 25.32 (25.13) for 4 × 4 at n = 5, 7, 8: already at these small n of the size πn, with the polynomial factors included. Gaps that are very small cost nothing in |E|. A proof for all K is not written.

**(5.3) Why non-critical pairs are different (heuristic, not proved).** If T has components T_2, … that only serve to free a gap of S at a point y ≠ c, then F_2 has its peak near y, not at c; the peaks are not common, W(c) is small, and for such a FIXED T the interval is not the best S. If moreover S is made symmetric, F̂_0 oscillates on T_2 (peaks at ±y); if T is then optimal, T_2 has a gap at every zero of F̂_0, N ~ n, but S has few components and (b), (c) of Theorem 3 apply from the other side when T is symmetric and S is optimal for T.

**(5.4) Limit form (heuristic, not proved).** Let λ_j(x) be the level of F_j and Λ = the sum of all N levels (of the sheets) over x. Then Λ(x) ≤ |T|u_S(x)+E_x[Λ at the exit from S]. If all components have a common peak at c, this gives V ≤ |T|u_S(c). In general V = |T|u_S(x_0)+Σ_{k≥2}(δ_k(x_0)−E_{x_0}[δ_k at the exit]), δ_k = V−(k-th level): the defect of (FC) is exactly the lack of a common peak.

## 6. Numerical checks (no part of the proofs)
By the author of the text: (3.3) with N!² in place of N^N, a weaker inequality for N ≥ 3, for the 18 critical pairs of Section 5: the bound is below ε in all cases. (2.1) for 200 random S (1 to 4 components, n ≤ 7): the largest quotient bound/ε is .018.
In the hostile audit, with own programs: (2.1) for 1500 random S (1 to 5 components, n ≤ 6.3), largest quotient .069; (3.3) for 1435 pairs with symmetric S, T cut at the sign changes of F̂_0, and for 1500 functions with (3.1) that are not top functions: no violation. The programs are not published.
