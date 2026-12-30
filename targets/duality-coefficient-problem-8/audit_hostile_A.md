Curated by Paata Ivanisvili

# N141/N142 (duality approach to coefficient problems), part 8: hostile audit

Start: 2026-12-29 23:18 PT. Object: targets/duality-coefficient-problem-8/constructor_A.md, md5 30902f016010575ff7ee596b4e359d72. Read before: sheets N141, N142 (repository state 2a1b7ae2d). End: 2026-12-29 23:41 PT.

## Summary

| Claim | Verdict |
|---|---|
| Theorem 1, Corollary 2.3, Remarks 2.1, 2.2 | VALID; the sentence after Theorem 1 is false as it stands (exact text: A1) |
| "a counterexample needs uncountably many sign classes modulo finite changes" | VALID (for every choice of signs a' ↦ s(a')) |
| Theorem 2, Corollaries 3.1, 3.2 | VALID WITH FIXES (complex scalars B1; wording of the examples B2); the operators in all named examples exist and are compact |
| Proposition 3, Lemma 4.1 | VALID |
| Proposition 4 as a theorem on the level game | VALID |
| Proposition 4 as a statement on the correction method (table, headings, (i), 6.2) | **WRONG**: the game forbids corrections with 0 < b_j < \|w_j\|; with them the same method gives L(K) ≤ C(ln(em))^{Cε ln(1/ε)} for d(K) ≥ 1−ε (Theorem E, proof in part E), which is below the asserted loss (ln m)^{η/3}, η² = 2ε, for small ε. Exact text: F |

Main points of attack: A_s is closed, U is complete, the interior is relative to U, and only directions h ≥ 0 are used: no gap. Convergence in X: absolutely convergent series, completeness of X. Theorem 2 uses no weak limits; Corollary 3.1 uses only a weak* cluster point in X** and Gantmacher's theorem. N141 and N142 remain open.
Theorem E is a by-product of this audit; it improves item (x) of the sheet N141 and needs an independent check.
Not checked: 6.1(c) (called a sketch in the text), the quoted facts on three permutations, the sheets' items (iii), (xi), the upper bound (ln m)^{C√ε} of the paper.

## A. Theorem 1, Remarks 2.1, 2.2, 2.4, Corollary 2.3

| Step | What I checked | Result |
|---|---|---|
| ζ_s, A_s | ‖ζ_s(y)‖ ≤ \|y\| by Bessel; A_s is an intersection of closed half-spaces with {a ≥ 0, \|a\| ≤ 1}, so closed in the norm of ℓ²; (S) ⇒ a ∈ A_s | correct |
| Step 1 | U = {a' ≥ a, \|a'\| ≤ 1} is norm closed in ℓ², so complete, and a ∈ U; Baire gives one A_s∩U with interior points *relative to U*; a_1 = (1−τ)a_0+τa has \|a_1\| < 1 because \|a\| < 1; a_1+h ∈ U for all h ≥ 0, \|h\| ≤ ρ, and only such h are used | correct |
| (2.1) | from h = ρc/\|c\|; extension to c ∈ ℓ²_+ by truncation, since ζ_s: ℓ² → X* is continuous | correct |
| Step 2 | Q is convex and contains −te_i, so y ≥ 0; (s_jx_j(F))_j ∈ ℓ² (Bessel) lies in Q; sup over the ball = C‖ζ_s(y)‖ (X real); only (2.1) for y ≥ 0 is needed although g_0 may have negative entries | correct |
| Step 3 | \|e_{k+1}−a_1\| ≤ ρ(1−2^{−k−1}); a_1 = Σ2^{−k−1}g_k in ℓ²; ΣF_k2^{−k−1} converges absolutely in X (completeness is used here), ‖F‖ ≤ C; the inequalities g_{k,j} ≤ s_jx_j(F_k) add up because all weights are ≥ 0 | correct |
| "in particular" | apply the result to (C/C')a and multiply by C'/C | correct |
| Remark 2.1 | cluster points of sign patterns satisfy (S); (2.1) fails iff some a_1+h ∉ A_s; the graph of S is closed (for finitely supported c, ζ_s(c) depends on finitely many s_j); Fort's theorem on the complete space U; a class modulo finite changes is countable | correct |
| Remark 2.2 | uses item (xi) of N141 with N = i, ε = 2^{−i}; dual norm on one block = support function of K_i; c_0/i ≤ C2^{−i} fails for large i | correct |
| Corollary 2.3 | (2.1) with C = 1/c, a_1 = a for every ρ ≤ 1−\|a\|; Steps 2, 3 use nothing else | correct |
| Remark 2.4 | real-linear version for complex X | correct for k ≥ 3 (for k = 2 the loss is infinite) |

**Verdict: Theorem 1, Corollary 2.3, Remarks 2.1, 2.2: VALID.** The assertion "a counterexample needs uncountably many sign classes modulo finite changes" is proved, in this sense: for every choice a' ↦ s(a') ∈ S(a'), a' ∈ U, the values s(a') lie in uncountably many classes.

**Issue A1 (to be fixed: the sentence after Theorem 1 is false as it stands).** "N142 has a positive answer … whenever the signs of the finite solutions can be chosen from a countable list that does not depend on the finite subsystem." The list of all sign sequences with finitely many entries −1 is countable, does not depend on the subsystem, and contains the signs of every finite solution; so the sentence would prove N142 for all X. In Theorem 1 the order is: for every a there is s ∈ 𝒮 such that for all n. *Replace by:*
> So N142 has a positive answer, without any loss, whenever there is a countable list of sign sequences such that for every target a one and the same sequence s from the list serves all finite subsystems. (It is not enough that every finite solution has signs from a countable list: the restrictions of the sequences with finitely many entries −1 give all finite sign patterns.)

In the table of claims write "if for every target one sign sequence from a countable list serves all finite subsystems".
**Issue A2 (cosmetic).** Section 1: "see Remark 2.3" must be "Remark 2.4"; in Remark 2.4 add "k ≥ 3"; in Remark 2.2 "exactly" is too strong (write: "every counterexample needs signs that depend on the target in an uncountable way").

## B. Theorem 2, Corollaries 3.1, 3.2

| Step | What I checked | Result |
|---|---|---|
| Theorem 2, constants | λ_i = θΛ_i, Mλ_i = Λ_iM/(8M+8) ≤ Λ_i/8, Λ_i ≤ (8/7)Λ_{i+1} because θ ≤ 1/8 | correct |
| choice of E_1, k_1, E_2, k_2, … | (α) from a_j/\|v_j\| → 0; (β) concerns only the finitely many k_l, l ≤ i−1, chosen before E_i; (γ) concerns a finite set; i ∈ E_i makes ∪E_i = ℕ | correct |
| estimate on E_{i+1}∖E_i | ½−1/7−1/8 = 13/56 > 1/5; the sum over l ≤ i−1 has total weight ≤ 1 | correct |
| convergence | Σλ_iF_{k_i} converges absolutely in X; no weak limit is used in Theorem 2, so reflexivity plays no role | correct |
| Cor. 3.1, weak limit | F_n has \|x_j(F_n)\| ≥ w_ja_j for j ≤ n; F** is a weak* cluster point in X** (it exists for every X); \|F**(x_j)\| ≥ w_ja_j is a closed condition; v_j ≠ 0; a_j/\|v_j\| ≤ 1/w_j → 0 | correct |
| back to X | T weakly compact ⇒ T**(X**) ⊂ X (Gantmacher); x_j(T_n**F**) = F**(T_n^*x_j) = t_{nj}v_j; ‖G_n‖ ≤ B_0(1+2δ)C | correct |
| end | C' ≥ (1+2δ)B_0C/(1−δ) for small δ | correct |
| Cor. 3.2 | (P_tf,ψ_j) = e^{−tλ_j}(f,ψ_j); t_{nj} ∈ (0,1], → 1 in n, → 0 in j; M = 0 | correct |

**The examples.** *Closed Riemannian manifold:* the heat kernel is continuous, so P_t maps bounded sets of C(T) into relatively compact sets; ‖P_t‖ ≤ 1; the restriction to an invariant closed subspace is compact in that subspace; finite multiplicities give λ_j → ∞. Correct. *Spherical harmonics:* the space C_Λ(S^d) is closed and invariant. Correct. *Compact metrizable group:* for a central real k with k(g^{−1}) = k(g), k∗ acts on the isotypic component of π as t_π = d_π^{−1}∫kχ̄_π, real, |t_π| ≤ ‖k‖₁; such k_n ≥ 0 exist: powers p^m/∫p^m of p = ½(1+Re χ_ρ/d_ρ) with ρ separating the unit from the complement of a neighbourhood; k_n∗ has finite rank because dim H_π = d_π² < ∞; k_n∗ is a Bochner integral of translations, so ‖k_n∗‖_{X→X} ≤ 1; an orthonormal system meets each H_π finitely often, so t_{nj} → 0. Correct with M = 1. So "weakly compact operators that tend to the identity" exist in every example named (they are even compact).

**Verdict: Theorem 2, Corollaries 3.1, 3.2: VALID.** The hypothesis on X (invariance under P_t, resp. homogeneity) is essential; nothing is proved for the test cases named on the sheet, C_Λ ⊂ C(𝕋) with systems whose elements mix many frequencies.

**Issue B1 (to be fixed: complex scalars).** Section 1 takes X real, Remark 2.4 treats only Theorem 1, but example (b) needs complex X (characters, matrix coefficients). *Add after Theorem 2:*
> Complex scalars: Theorem 2 holds for complex X and complex v_j ≠ 0 if (1) is read as t_{ij} → 1 and t_{ij} is replaced by Re t_{ij} in (2), (3). In the proof one estimates Re(x_j(F)/v_j) in the same way and uses |x_j(F)| ≥ |v_j| Re(x_j(F)/v_j). In Corollaries 3.1 and 3.2 the numbers t_{nj} are real; so both hold for complex X with the same proofs.

**Issue B2 (to be fixed: wording of the examples).** (i) For X = C(T) the result is not new: finite C-largeness gives ‖ψ_j‖_{X*} ≥ 1/C, and this implies largeness for every Bessel system (Nazarov; sheet N142, (vii)). (ii) "The sheet names the spaces C_Λ … for spherical harmonics the answer is yes" suggests that the test case of the sheet is settled. *Replace this sentence by:*
> For X = C(T) this is known for all Bessel systems (Nazarov). New are the invariant subspaces, for example C_Λ(S^d) with spherical harmonics. The test cases of the sheet, C_Λ ⊂ C(𝕋) with systems whose elements mix infinitely many frequencies, are not covered.

**Issue B3 (cosmetic).** Example (a): "compact Riemannian manifold without boundary, μ the normalized volume". Remark 3.3: "(1) and (2) can usually be arranged" is not proved: (x_j(F_n))_j and v are both only in ℓ², so (2) is a real restriction; write "(1) holds; (2) and (3) are missing".

## C. Proposition 3, Lemma 4.1

| Step | What I checked | Result |
|---|---|---|
| f_β | linear in β, seminorm in w; from d(K) ≥ c: b_j = β_j/a_j, \|b\| ≥ Σa_jb_j = 1 | correct |
| Prop. 3 | A_j closed; on the face Δ_J one of the numbers \|w_j(β)\|/a_j, j ∈ J, is ≥ 1; KKM covering condition for every J | correct |
| Lemma 4.1 | f(u_i) ≥ √2\|sin(θ_i−π/4)\|, so \|θ_i−π/4\| < 10.2°; sin θ_2·u_1+sin θ_1·u_2 = sin(θ_1+θ_2)w; 0.93 > ½ | correct |

**Verdict: VALID.** (The converse of Proposition 3 is trivial: a constant map. So it is a reformulation, not progress towards FD-Q3; the text says so.)

## D. Proposition 4 (level game)

| Step | What I checked | Result |
|---|---|---|
| parameters | ln(1/q) ≥ θ gives n ≤ (4/η)ln(4Λ)+1; 4 ln 2 < 2.8; 64/κ < (80Λ/η)²; mp_k ≥ e for k ≤ n; N_n ≥ 3 | correct |
| R_0 | ‖x‖ ≤ (1+η)Λ also before δ is named; #{x_j > t_0} ≤ m/4; \|R_0\| ≥ 5m/8 | correct |
| supplies | κN_{k−1}/m ≤ 1/8; all takings from R_0 together ≤ 2ΣN_k ≤ m/4; A, B are handled for both signs of ε | correct |
| energy | normal: 2(2η/7)² = 0.1633η²; exceptional: ≤ η²/6; sum 0.33η² | correct |
| invariant | total loss of R_k ≤ (16/7)Λκ^{1/2}N_k ≤ 0.12N_k | correct |
| last step | a winning strategy costs ≥ 1/(1+η), so small m only change c(η) | correct |

**Verdict: as a theorem on the game LG(η,m) Proposition 4 is VALID.**

**Is the game a model of the method? No (Issue D1, the main issue of this audit).** In the game a coordinate that is used must be overwritten: the new level y_j costs y_j. In the method one may take any b ≥ 0, also 0 < b_j < |w_j|. Then for either sign one part of the coordinates goes up by b_j and the other part goes down, at the price b_j instead of |w_j|+b_j. The text notes this in (iv), but it treats it as a detail, and (i) and the table forget it. It is decisive:

*Doubling.* Let the coordinates in S have mass μ and levels in [(1−θ)t, t), θ ≤ ¼, and let |v| = b exactly. Use b = 2^pθt, p = 0, 1, …, on the coordinates which are still below t; with the better sign at least half of their mass reaches t, and the rest is at distance ≤ 2^{p+1}θt. Step p costs ≤ 2^{p/2}θt√μ. When 2^pθ ∈ [¼,½), overwrite the rest (mass ≤ 4θμ, cost ≤ 4√θ·t√μ). The total cost is ≤ 6√θ·t√μ; in the game it is ≥ t√μ. So the errors that the adversary may place are smaller by the factor 6√θ, and his replacement of N_k elements (which needs √2·θt√μ) is possible only if √2θ ≤ 6η√θ, that is θ ≤ 18η². The strategy in the proof has θ = η/4, so it fails against such corrections for η < 1/72.

## E. The method beats the lower bound of Proposition 4 (by the auditor; needs an independent check)

**Theorem E.** There are absolute constants C, ε_0 > 0 such that for 0 < ε ≤ ε_0, every m and every compact symmetric convex K ⊂ B_2^m with d(K) ≥ 1−ε: L(K) ≤ C(ln(em))^{Cε ln(1/ε)}. In particular L(K) ≤ C' if ln(em) ≤ exp(c/(ε ln(1/ε))).
The proof uses successive corrections w ± v and of every new vector only ||v|−b| ≤ η|b|, η² = 2ε. Since η² ln(1/η) ≪ η/3 for small η, **the loss (ln m)^{η/3} is not a loss of this method.** (Known before: (ln m)^{C√ε}, and L(K) bounded for ln(em) ≤ exp(c_0/√ε), item (x) of the sheet N141.)

*Notation.* a is a unit vector; replacing a_j by ((a_j²+1/m)/2)^{1/2} ≥ a_j/√2 we may assume π_j := a_j² ≥ 1/(2m). x_j = |w_j|/a_j, ‖u‖² = Σπ_ju_j², D_T(w) = Σπ_j(T−x_j)_+². A correction with β ≥ 0: b_j = a_jβ_j, v ∈ ‖β‖K, |v_j| = a_j(β_j+δ_j), ‖δ‖ ≤ η‖β‖; it costs ‖β‖.

**Lemma E1 (one attack).** Let 0 < s ≤ T/2, N = ⌈log₂(T/2s)⌉, s ≥ 32(N+1)Tη², S = {j : x_j < T−s}, Y = Σ_Sπ_j(T−x_j) > 0. There are R > 0 and w' ∈ w+RK with D_T(w')+λR ≤ D_T(w)−¼sY, λ = s√Y/(16(N+1)√T).
*Proof.* Steps p = 0,…,N, all signs independent and random. U_0 = S, B_j = T−x_j ≥ s. Let U_p be the set of the unfinished j; for them T−B_j ≤ x_j < T and B_j ≥ 2^ps. Take β_j = B_j if p < N and B_j ≤ T/2, otherwise β_j = T+x_j (overwriting), and β_j = 0 for j ∉ U_p. After the correction: an overwritten j has level ≥ T−|δ_j| for both signs. If β_j = B_j, then for one sign the level is ≥ T−|δ_j|; for the other sign it is ≥ T−2B_j−|δ_j|, and if it is < T, then j stays unfinished with 2B_j+|δ_j| in place of B_j. All others are finished. At p = N everything is overwritten.
(1) Y_p := Σ_{U_p}π_jB_j. ‖β‖² ≤ 8TY_p, and π(U_p) ≤ Y_p/(2^ps). So E(Y_{p+1} | past) ≤ Y_p+½Σ_{U_p}π_j|δ_j| ≤ Y_p(1+½η(8T/2^ps)^{1/2}), and E Y_p ≤ 2Y for all p. Hence the total cost R has E R ≤ 4(N+1)(TY)^{1/2}.
(2) For φ(u) = (T−|u|)_+² we have ½(φ(u+h)+φ(u−h)) ≤ φ(u)+h². So the mean of the sum of π_jφ over the finished and the outer indices grows in step p by at most ‖δ‖² ≤ 8Tη²Y_p, altogether by ≤ 16(N+1)Tη²Y ≤ ½sY. At the start this sum is D_T(w)−Σ_Sπ_j(T−x_j)² ≤ D_T(w)−sY.
So E(D_T(w')+λR) ≤ D_T(w)−½sY+¼sY, and some choice of the signs is as good as the mean. ∎

**Lemma E2.** For T, s, N as in E1 and v > 0 there is w' ∈ w+RK with R ≤ 16(N+1)√T·D_T(w)/(s√v) and Σ_{x'_j<T−s}π_j(T−x'_j) ≤ v.
*Proof.* Apply E1 as long as Y > v. Each time D_T decreases by at least ¼sv, so this ends; and by at least λR_i ≥ s√v·R_i/(16(N+1)√T), which bounds ΣR_i. ∎

*Proof of Theorem E.* Let σ = C_1η² ln(e/η), C_1 so large that σ ≥ 32(N+1)η² for N = ⌈log₂(1/2σ)⌉; η is small. Let Λ ≥ 1.
*Start.* Take one correction with β = 4Λ (all j), then for i = 1,…,7 overwrite (β_j = 4Λ+x_j) the set S_i = {x_j < (4−i/4)Λ}. An index gets into S_{i+1} only by an error ≥ Λ/4. So π(S_1) ≤ 256η², π(S_{i+1}) ≤ 1024η²π(S_i), and at the end π{x_j < 2Λ} ≤ (1024η²)⁸. The cost is ≤ 5Λ.
*Descent.* Let T_r = 2Λ(1−σ)^r, V_0 = 2(1024η²)⁸, V_{r+1} = V_r^{3/2}. We find w_r with Q_r := Σ_{x_j<T_r}π_j(T_{r−1}−x_j) ≤ T_rV_r. For r = 0 this holds. Given w_r, D_{T_r}(w_r) ≤ T_rQ_r ≤ T_r²V_r. E2 with T = T_r, s = σT_r, v = T_{r+1}V_{r+1} gives w_{r+1} at the cost ≤ 16(N+1)T_r^{3/2}V_r/(σ(T_{r+1}V_{r+1})^{1/2}) ≤ 23(N+1)σ^{−1}T_rV_r^{1/4}. As (N+1)/σ ≤ 1/(32η²) and V_0^{1/4} ≤ Cη⁴, all these costs together are ≤ Λ.
*End.* If some x_j < T_r, then T_rV_r ≥ Q_r ≥ π_jσT_r ≥ σT_r/(2m). So V_r < σ/(2m) implies x_j ≥ T_r for all j. This holds for r = r_0, the least integer with (3/2)^{r_0} ≥ 4 ln(em) (V_0 ≤ min(σ,1/e) for small η). Choose Λ = max(1,½(1−σ)^{−r_0}); then T_{r_0} ≥ 1, w_{r_0} ∈ 6ΛK, and L(K) ≤ 6√2Λ ≤ C(ln(em))^{5σ}. If (1−σ)^{r_0} ≥ ½, that is if ln(em) ≤ exp(c/σ), then Λ = 1. ∎

*Checks.* Lemma E1 was tested in floating point: about 15500 random states with adaptive errors of several types (spread out, concentrated on the unfinished set, on levels near T, on one index), exact means over all sign sequences: E Y_p ≤ 1.05Y, E(D_T(w')−D_T(w)) ≤ −0.99sY, E R ≤ 0.34 of the bound. (Program: n142_A8_audit_code/test_lemma_E1.py; not a part of the proof.)
*Where the gain comes from.* An index at the level x is brought to T at the expected quadratic price T²−x² (a martingale), not at the price (T+x)². With the functional of the sheet (item (x)) one stage lowers the level by the factor 1−C√ε, here by 1−Cε ln(1/ε).

## F. Exact text for the fixes of Section 5 (Issue D1)

1. *Table, row Proposition 4:* "level game: lower bound (ln m)^{η/3} for corrections that overwrite". *Title of the document and heading of Section 5:* replace "why successive corrections lose a logarithm (a power of the logarithm)" by "a lower bound for overwriting corrections".
2. *Motivation, last sentence:* replace "The following game contains exactly this information … only for y" by
> The following game models corrections that overwrite: every coordinate which is used gets a new level y_j at the price y_j. Corrections with 0 < b_j < |w_j|, which raise or lower |w_j| by b_j at the price b_j, are not moves of this game.
3. *Replace (i) and (ii) by:*
> (i) It is a statement about the game, not about N141 and not about the method of successive corrections in general. By the same proof (cost 2|b| in place of |b|, η/2 in place of η) corrections with b_j = 0 or b_j ≥ |w_j| for every j, which use of every new vector only ||v|−b| ≤ η|b|, have a total cost of at least c(η)(ln m)^{η/6} in the worst case. (ii) Corrections with 0 < b_j < |w_j| do better: they give L(K) ≤ C(ln(em))^{Cε ln(1/ε)} for d(K) ≥ 1−ε (Theorem E of the audit). No lower bound is known for them; whether they can give a bounded L(K) is open.
4. *Delete in (i):* "so for this method the form is right" and "cannot give a bounded L(K)" (the first is false, the second is not proved). In 6.2 delete "Proposition 4 is the quantitative form of this loss"; in 6.2 write "compact symmetric convex K".

Proof of the first claim in 3. x_j = |w_j|√m. If b_j > 0, the possible levels are b_j±x_j ≤ 2b_j. An index j ∈ R_k is counted as lost if 2b_j > t_k; otherwise all its possible levels are ≤ t_k. So m^{−1}Σl_kt_k² ≤ (2c)², c = |b|. R_0 is the set of the other j whose possible levels are all ≤ t_0. In the supply the adversary treats indices with b_j = 0 as before. For b_j > 0 he chooses the sign of v_j so that the level b_j−x_j occurs for ε = 1 if j ∈ A and for ε = −1 if j ∈ B, and δ_j = −(b_j−x_j−t_k)_+; then |v_j| = b_j+δ_j ≥ 0, and |δ_j| ≤ t_{k−1}−t_k in the normal case, ≤ t_0 in the exceptional case. The rest of the proof holds with 2c for c, η/2 for η and 2Λ for Λ. ∎

## G. Novelty and credit

*Theorem 1.* Not found. Steps 2 and 3 are classical: Q is closed under convergent convex series, and for such sets int(cl Q) = int Q (E. A. Lifshits, Ideally convex sets, Funct. Anal. Appl. 4 (1970), 330–331; G. J. O. Jameson, Convex series, Proc. Cambridge Philos. Soc. 72 (1972), 37–47; also the theorem of Robinson and Ursescu). They should be cited. New, as far as a short search shows, is the use of Baire's theorem for a countable list of signs; Corollary 2.3 is the classical part alone. *Theorem 2* seems new; for M = 0 Corollaries 3.1 and 3.2 are the known argument "multiplier with slowly decreasing coefficients" (de Leeuw–Katznelson–Kahane 1977; B. Heiman, Proc. Amer. Math. Soc. 87 (1983), for C(G) on compact groups; Lust-Piquard 1997; sheet N142 for the circle) with convolutions replaced by diagonal weakly compact operators. I found no statement for general X. So 3.2 should be called "an extension of the known argument". *Proposition 3* is the KKM theorem. *Proposition 4* is new as a game. *Theorem E* improves item (x) of the sheet N141 and was not found.
