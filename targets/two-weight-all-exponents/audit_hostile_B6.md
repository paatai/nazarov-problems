Curated by Paata Ivanisvili

# Hostile audit of n017 B6 (N017): from a test criterion for p = 2 to one with an auxiliary weight for every p

**Verdict: Theorem B15 is VALID, given (H₂).** All four steps are correct; no gap. But the text must say more plainly what the theorem is: Maurey's and Rubio de Francia's equivalence "L^p boundedness ⟺ for every v there is u with a weighted L² inequality", known since 1974–1987 for arbitrary operators and for families of operators, with the p = 2 theorem inserted. It is a reduction of p ≠ 2 to p = 2, not a characterization of the pairs σ, w (Section 4). It should not be announced as "a cube-test criterion for every p" (J1–J3, exact texts).

Text audited: constructor_B6.md, md5 1e035f15da19f42bb95469a29bd06c22. Black boxes: (H₂) for one Riesz transform ([B3], Theorem B8: here a hypothesis), [B], Corollary B3, [A], Theorem 2; [A], Lemma 2.3 (read, first half checked). Automated reader. Started Wed Dec 30, 12:00 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| **Theorem B15**, necessity of (W) | **VALID** (does not use (H₂)) |
| **Theorem B15**, sufficiency of (W) | **VALID**, given (H₂) for the pairs u^{−1}σ, vw |
| the case p < 2; norm ≈ best C₂ | VALID |
| (1.1): one ℓ²-inequality for all truncations | VALID, for every kernel |
| "such a quantifier, or test functions other than polynomials, cannot be avoided" | not proved; [B4] excludes only quadratic tests on polynomials (J3) |
| "It is a real-variable criterion" | misleading (J1) |

## 1. Step table

| Step | What I checked | Result |
|---|---|---|
| 1, (1.2), (α) | Marcinkiewicz–Zygmund; 1_E, 1_F only decrease moduli; countable families by monotone convergence. | OK |
| 1, (β) | ψ(\|x−y\|/ϱ) is smooth on ℝ²ⁿ; Fourier series on Q×Q′ after scaling, Σ(1+\|l\|+\|m\|)^{−2n−1} < ∞; at most C partners; e_l, e_m may depend on (i,Q,κ), since (1.2) allows arbitrary g_j. | OK |
| 1, (γ) | for x ∈ Q: 1_{Q*}(y)−η = (1−η)1_{Q*}(y), because η ≠ 0 ⟹ \|x−y\| < 2ϱ ⟹ y ∈ Q*; it lives on ϱ/2 ≤ \|x−y\| ≤ C_nϱ. | OK |
| 1, identity | χχ = 1−(1−χ₁)−(1−χ₂)+(1−χ₁)(1−χ₂); χ(b/s) = η-type function of s/b; last product on a/2 < s < 2a, bounded set of ψ, since 1 < b/a < 4. | OK |
| 2 | (p/2)′ = r; finite sums ≤ H²sup_{u∈B}; separation; weakly closed conditions; one u₁ for all (a,b,f), also uncountably many. | OK |
| 3 | u ≥ u₂/2, u₁ ≤ 2u; h/u ∈ L¹(σ)∩L²(uσ) for bounded supp h; truncation f_j and Fatou; constant √2H. | OK |
| 4 | r(2−p′) = p′; ∫_{g≠0}\|g\|²/v dw = 1; ∫\|fu\|²u^{−1}dσ = ∫\|f\|²u dσ ≤ ‖f‖_p²‖u‖_r. | OK |
| p < 2 | the two tests in 𝐭(μ,ν) are exchanged for T*; (H₂) is symmetric. | OK |

*Constants:* C₂ ≤ √2·C(n,p,χ)·M and M ≤ C₁C₂. No constant depends on a, b, v, σ, w.

## 2. The proof in four lines

(i) Step 1: ‖(Σ|T_{a_i,b_i}f_i|²)^{1/2}‖_{L^p(w)} ≤ H‖(Σ|f_i|²)^{1/2}‖_{L^p(σ)}, because T_{a,b} = N′_b−N_a+S_a, where each term is T_{a₀,b₀}, cut into pieces 1_Q·1_{Q′} and multiplied by unimodular functions. Nothing about k is used.
(ii) (i) ⟺ for every v there is u, ‖u‖_r ≤ ‖v‖_r, with ∫|T_{a,b}f|²v dw ≤ C∫|f|²u dσ for all a, b, f. This is the theorem of Maurey and Rubio de Francia for the family {T_{a,b}}.
(iii) f = h/u: T^σ(h/u) = T^{u^{−1}σ}h and ∫|h/u|²u dσ = ∫|h|²u^{−1}dσ. So the inequality in (ii) is the boundedness of T^{u^{−1}σ}_{a,b}: L²(u^{−1}σ) → L²(vw), an inequality for the pair of measures (u^{−1}σ,vw).
(iv) (H₂) replaces (iii) by tests. B15 = (i)+(ii)+(iii)+(iv). Only (iv) contains harmonic analysis, and it is the case p = 2.

## 3. Answers to the attack points

1. *ℓ²-boundedness for different truncations.* Correct; see the table. The families (i,Q) may come from different grids for different i, since (α) is true for arbitrary Borel sets; for fixed i the Q are disjoint and the Q′_κ(Q), Q* have bounded overlap. A shorter way is not visible: without Step 1 the weight u would depend on a, b, and (H₂) is a statement on sup_{a,b} for one pair of measures.
2. *One u₁.* Correct. The functions u ↦ H²∫Σ|f_i|²u dσ−Σ∫|T_{a_i,b_i}f_i|²v dw are affine and weakly continuous on the weakly compact convex set B; the set of these functions is closed under addition and positive multiples (join the families, multiply f_i by constants); each is ≥ 0 at some point of B; so they have a common point (separation for finitely many, compactness for all). [A], Lemma 2.3 assumes v > 0; its first half does not use it.
3. *f = h/u ∉ L^p(σ).* Correctly treated by f_j = f1_{|f|≤j}; T_{a,b}f_j → T_{a,b}f pointwise, because f ∈ L¹(σ) and k_{a,b} is bounded. For h with unbounded support use that k_{a,b} has bounded range.
4. *Atoms; arbitrary measures.* u^{−1}σ and vw are locally finite and have no other atoms than σ and w. [A], Theorem 2 and [B], Corollary B3 are stated for all pairs of locally finite measures, common point masses allowed; for [B3] this is the hypothesis. So common atoms cause no problem. (H₂) is needed only for pairs μ ≪ σ, ν ≪ w (R1).
5. *v = |g|^{2−p′}.* 2−p′ > 0, so v = 0 where g = 0 (harmless: ν = vw is just smaller, and |g|²/v is integrated over {g ≠ 0}), and v = ∞ only on a w-null set. That u depends on v is no problem for the proof, because C₂ does not depend on v.
6. *Is it only a rewriting?* With "the tests hold for (u^{−1}σ,vw)" replaced by "T is bounded from L²(u^{−1}σ) to L²(vw)", (W) is exactly a rewriting of the boundedness, valid for every linear operator with (1.1). The tests come in only through (H₂). See Section 4.

*Check on an example (block of [B4], Theorem B10; p > 2, k = h_ju_i, σ = K^{−1}Σu_i^{−p′}δ, w = Σh_j^{−p}δ, K₂ points).* For every admissible u the single test q = y₁ (q(y_i) = u_i) gives C₂² ≥ Σh_j²v_jw_j·Σσ_iu_i²/u(i) ≥ K₂^{2/p} for the best v, since 1 = Σσ_iu_i^{p′} ≤ (Σσ_iu_i²/u(i))^{p′/2} by Hölder. So (W) fails uniformly in K, as it must. The optimal weight is u(i) = u_i^{2−p′}; then the test function in terms of σ is q/u = |y₁|^{p′−2}y₁, the extremal function that polynomials miss. The program check_b15 confirms this and, for positive kernels, that the best u for a given v is f^{p−2}, f the extremal function of T: L^p(σ) → L²(vw).

## 4. What a specialist would say; what is known

**Plainly.** "This is not a characterization of the pairs σ, w. It is the standard passage from L^p to weighted L² with the p = 2 theorem put in. The condition asks, for *every* function v in the unit ball of L^{p/(p−2)}(w), for the *existence* of a function u. For given σ, w nobody can check this; to find u for one v is to solve the extremal problem of the inequality itself (for positive kernels u = f^{p−2}, f the extremal function). Logically, boundedness is a statement 'for all f', and (W) is a statement 'for all v there is u such that for all cubes'. As an answer to the question of Nazarov, Treil and Volberg for p ≠ 2 I would not accept it; as a remark it is correct and useful." I agree with this.

**Why it differs from the results for non-degenerate kernels.** There one also uses v and u, but only inside the proof: the quadratic tests on the *fixed* functions 1_R give, by the same separation argument, for every v one u for which the L² tests hold ([A], Lemma 2.3; arXiv:2612.37913, Lemma 2.2); so v and u are eliminated, and the final condition speaks only of σ, w and cubes. For one Riesz transform B10 shows that this elimination cannot start from polynomials. In (W) the test functions are, in terms of σ, 1_Rq/u: the missing information is hidden in u.

**What the theorem does give.** (a) For every p the problem for one Riesz transform is not harder than the problem p = 2 for ALL pairs of measures; this is a good reason to insist on arbitrary measures. (b) A sufficient condition: one map v ↦ u, bounded from the unit ball of L^r(w) to that of L^r(σ), for which the L² tests hold. (c) It shows where the right test functions for p ≠ 2 must come from (example in Section 3).

**Known.**
- B. Maurey (1974) and J. L. Rubio de Francia (1981/82 and later); book of García-Cuerva and Rubio de Francia (1985), Chapter VI. The exact form needed here, for a *family* 𝒯 of operators: J. García-Cuerva, *Factorization of operators and weighted norm inequalities* (Teubner-Texte zur Mathematik, 1990, doi 10.1007/978-3-663-01272-6_1), Theorem 3.14(a): the ℓ²-valued inequality for 𝒯 from L^p to L^p holds if and only if for every u ≥ 0 in L^{(p/2)′} there is v with ‖v‖ ≤ ‖u‖ and ∫|Tf|²u ≤ C²∫|f|²v for all T ∈ 𝒯. This is (ii) of Section 2.
- J. L. Rubio de Francia, *Linear operators in Banach lattices and weighted L² inequalities*, Math. Nachr. 133 (1987), 197–209, states the principle in words: "The boundedness properties of a linear operator depend only on the weighted L² inequalities that it satisfies" (I saw the review, not the paper). B15 is an instance.
- M. Cotlar, C. Sadosky (1983; for the double Hilbert transform 1990), as described in Sadosky's surveys: for p ≠ 2 (stated there for one weight) the criterion is "u-boundedness": for every f there is g ≥ |f| with …; also a condition with the quantifiers "for all, there is". For p = 2 their condition has ONE auxiliary function h for the pair of weights and is pointwise. (W) should be compared with the first, not with the second.
- I found no text that formulates B15 for tests on cubes. As an observation it is very likely known to specialists (I have no reference); no priority should be claimed.

**The sheet.** The item "p ≠ 2, one Riesz transform" stays OPEN in the sense of conditions on fixed test functions; candidates: 1_R and 1_R|y_i−c|^{p′−2}(y_i−c) with quadratic tests. B15 may be added as a remark (J5).

## 5. Issues, with the exact text of each fix (fatal: none)

**J1 (to be fixed; B6.0, "What this is and what it is not").** Replace the paragraph by: "*What this is and what it is not.* It is a reduction of the case p ≠ 2 to the case p = 2 for all pairs of measures; it is not a characterization of the pairs σ, w by conditions that can be checked. That the boundedness of a family of linear operators on L^p, with ℓ²-values, is equivalent to weighted L² inequalities — for every v there is u — is a theorem of Maurey and Rubio de Francia; it is true for arbitrary operators and contains no information on k. By (H₂) each of these L² inequalities can be tested on cubes; this is all that is added. The weight u depends on v and is not explicit, and (W) has the quantifiers 'for all v there is u'. As a sufficient condition (W) is useful: one map v ↦ u is enough. For one Riesz transform and p ≠ 2 quadratic tests on 1_Rq with polynomials q of a fixed degree do not suffice ([B4], Theorem B10); this is no contradiction, because in terms of σ the test functions in (W) are 1_Rq/u. Whether there is a criterion without auxiliary weights, for example with the test functions 1_R and 1_R|y_i−c|^{p′−2}(y_i−c), is open. For non-degenerate kernels [A], Theorem 2 is better: there the weights are eliminated."

**J2 (to be fixed; B6.0, "Why").** Replace "and with an auxiliary weight, as in the theorem of Cotlar and Sadosky an auxiliary function h occurs" by: "and with an auxiliary weight u for every weight v. (The L^p version of the theorem of Cotlar and Sadosky has the same quantifiers; their theorem for p = 2 has one auxiliary function for the pair of weights.)"

**J3 (to be fixed; ledger, second line, and MAIN_READY_B6).** Replace the ledger line by: "quadratic tests on polynomials of a fixed degree do not suffice for one Riesz transform, p ≠ 2 | proved: [B4], Theorem B10. Nothing is proved about other criteria." In MAIN_READY_B6 and in every summary replace "So one Riesz transform has a cube-test criterion for every p; by Theorem B10 the auxiliary weight (or test functions other than polynomials) cannot be avoided" by: "So for one Riesz transform the case p ≠ 2 reduces to p = 2 for all pairs of measures; a criterion for p ≠ 2 without auxiliary weights is open."

**J4 (to be fixed; "Sources").** Replace by the references of Section 4 (Maurey; Rubio de Francia 1987; García-Cuerva 1990, Theorem 3.14(a); Cotlar–Sadosky), and: "No novelty is claimed for the principle."

**J5 (text for the sheet, if B15 is used at all).**
```latex
\begin{remark}[$p\ne2$: reduction to $p=2$] Let $2<p<\infty$, $r=\frac p{p-2}$. By a theorem of Maurey and Rubio de Francia, applied to the family of all truncations, the $T_{a,b}$ are uniformly bounded from $L^p(\sigma)$ to $L^p(w)$ if and only if there is $C$ such that for every $v\ge0$ with $\|v\|_{L^r(w)}\le1$ there is $u>0$ with $\|u\|_{L^r(\sigma)}\le1$ and $u^{-1}\in L^1_{\mathrm{loc}}(\sigma)$ for which the $T_{a,b}$, formed with the measure $u^{-1}\sigma$, are bounded from $L^2(u^{-1}\sigma)$ to $L^2(vw)$ with norm at most $C$. If the case $p=2$ is characterized by tests on cubes for all pairs of measures, the last condition can be replaced by these tests; this applies to one Riesz transform. This is a reduction and not a characterization of the pairs $\sigma,w$: the weight $u$ depends on $v$ and is not explicit. A criterion with fixed test functions for one Riesz transform and $p\ne2$ is not known; polynomials times indicators do not suffice.
\end{remark}
```

**J6 (cosmetic).** Step 2: add "(the assumption v > 0 there is not needed for ℱ)". After (W): "c is the mean of y_i on R with respect to u^{−1}σ for T, of x_i with respect to vw for T*". Step 3: the norm is ≤ √2H. Step 1: say that the kernel k is not used, and that countable families are allowed.

## 6. Optional remarks (mine, not audited)

**R1.** (H₂) is used only for μ = u^{−1}σ ≪ σ and ν = vw ≪ w. So for weights σ, w one needs the case p = 2 only for weights, and for pairs without common atoms only for such pairs.

**R2.** In (W) it is enough to consider v from a class 𝒱 such that every v₀ ≥ 0 in the unit ball has a majorant v ∈ 𝒱, ‖v‖_{L^r(w)} ≤ 2; and u may be replaced by any larger weight of norm ≤ 2. *Proof.* Necessity gives all v; there the L² inequality is monotone in u. In Step 4 take v ≥ |g|^{2−p′}: then ∫|g|²v^{−1}dw ≤ 1. ∎ With the iteration of Rubio de Francia for the maximal function of one dyadic grid with respect to w (σ) one may assume ⟨v⟩_{Q,w} ≤ Cv w-a.e. on Q and ⟨u⟩_{Q,σ} ≤ Cu σ-a.e. on Q for all cubes Q of the grid. This makes (W) a little more concrete; the quantifiers remain.

## 7. Not checked

(H₂) for one Riesz transform beyond my audit of B3 (treated as a hypothesis); [A], Theorem 2 (statement only); the originals of Maurey, Rubio de Francia and Cotlar–Sadosky (I read García-Cuerva's lecture notes, a review of Rubio de Francia's paper and two surveys of Sadosky). The program check_b15 has no proof value.

## 8. Log
- 12:00 PT. Skeleton saved.
- 12:03 PT. Text read completely; first derivation of all steps. Step 1: (α), (β) (Fourier series on pairs of cubes, countable families, bounded overlap), (γ) (kernel of the difference (1−η)1_(Q*)k, zero for s <= ϱ/2 and s >= C_n ϱ), identity for χχ: **OK**; the kernel k itself is never used, only multipliers of |x−y|. Step 2: [A], Lemma 2.3, half ℱ, read: covers an arbitrary family (T_(a,b), f), one u_1: **OK**. Step 3: u >= u_2/2, f in L¹(σ) ∩ L²(uσ), f_j, Fatou: **OK**. Step 4: exponents r(2−p') = p', (p/2)' = r, v = 0 on {g = 0} harmless, v finite w-a.e.: **OK**. p < 2: **OK**.
  Not correct as stated (wording): "such a quantifier, or test functions other than polynomials, cannot be avoided" (B10 excludes only quadratic tests on polynomials); "real-variable criterion".
- 12:03 PT. Literature: J. García-Cuerva, "Factorization of operators and weighted norm inequalities" (Teubner-Texte Math., 1990), Section 3: for a FAMILY of operators the ℓ²-valued inequality is equivalent to "for every weight u there is v with |v| <= |u| and a weighted L² inequality, uniformly in the family" (theorem of Maurey and Rubio de Francia). J. L. Rubio de Francia, Math. Nachr. 133 (1987), 197–209: "The boundedness properties of a linear operator depend only on the weighted L² inequalities that it satisfies". So B15 = this theorem + Step 1 + (H₂).
- 12:04 PT. check_b15.py: finite atomic pairs, positive kernels, p = 2.5, 3, 5: with u = f^(p−2) (f the extremal function for v) the best L² constant for (u^(-1)σ, vw) equals the extremal value, and its maximum over v is ‖T‖² (errors 10^(-15)): exponents and the roles of u, 1/u are right. Block of B10, p = 3: the affine test in (W) gives K_2^(2/p) for the optimal u and more for every other u.
- 12:07 PT. Report written and read once more; example of Section 3 recomputed by hand; LaTeX of J5 compiled.
- Finished Wed Dec 30, 12:07 PT 2026.
