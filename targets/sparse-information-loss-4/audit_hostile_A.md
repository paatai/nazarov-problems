Curated by Paata Ivanisvili

# Hostile audit A of `sparse-information-loss-4/constructor_A.md` (N028, m-linear sparse operators)

Audited file: md5 6e230f7b76f81062ff989a6e68b9ca73 (08:14 PT). Tuesday 22 December 2026; final version. No `blind_*` file was opened. Own programs: `code_audit_A/`. Notation as in the audited file; [SL1], [SL2], [SL3] are the first three parts, [LN] is the source of the question.

## 0. Verdicts

| Claim | Validity | Novelty (as far as I can tell) |
|---|---|---|
| Theorem 1 (m ≥ 3): ‖A_{𝒮,m}‖_{σ→w} ≤ C‖R_1^{(3)}−R_1^{(2)}‖_{σ→w} for all pairs of weights, 0 < p < ∞ | VALID | new |
| Theorem 2(a) (m = 2): loss at most (log(e+[w]_*))^{1/2} against R_1^{(1)}, R_1^{(2)} | VALID | new |
| Theorem 2(b): the root is sharp for n ≥ 2, p_1 = p = 2, p_2 = ∞ | VALID (given [SL1, Theorem 5(b), Theorem 6]; the quotations are right) | new |
| Theorem 3(a): loss at most (log)^{1/2}[w]^{1/(mp−1)} if all functions carry w ∈ A_{mp} | VALID | new |
| Theorem 3(b): loss at least [w]^{1/((m+1)p−1)} and at least the power 1+1/m of the norm, for kernels with a common zero (u,…,u) | VALID | new |
| Theorem 3(c): [w]_{A_{mp}} ≤ CN^{p(m+1)/m} | VALID | the qualitative statement is known (F1) |
| Theorem 4(a): infinite loss for all m if T(1,f_2,…,f_m) is bounded; pair (w,σ) with T^{\*1} | VALID (given [SL1, Theorem 3]) | corollary of [SL1] |
| Theorem 4(b), (c): m = 2, two weights: infinite loss for R_1^{(1)}, R_1^{(2)} (n ≥ 2); at most (1+log(A/a))^{1/2} | VALID (given [SL1, Lemma 5, 8.3]) | new |

I found no gap. No correction is needed in a proof. Section 5 has four small fixes (credit and wording), Section 6 two additions of mine (A1, A2), which need a second check.

*Does Theorem 1 answer a part of the question completely?* Yes, for one class of inequalities; exact formulation in Section 3.

## 1. Line by line

**1.2, 1.4.** R = R^−+2ℓ(R)e_1 lies in one of the cubes Q+kℓ(Q)e_1, k = 0, 1, 2, if R^− ⊂ Q; R ↦ R^− is injective; so {R^−} is 3Λ-Carleson in the same lattice. ℓ(R) < (x−z)_1 < 3ℓ(R): right. A polynomial of degree 2 in independent signs, *with* a constant term, has comparable moments of all orders in (0,∞): right (Bonami, and Hölder below 2).

**Theorem 1.** This is the main new idea, and I checked it with all quantifiers.
- *The free functions.* v_ε lives on the disjoint sets E_R ⊂ R, u_ε on the disjoint sets G_R ⊂ R^−, with the *same* signs. For every choice of the signs |v_ε| ≤ Mf_2 and |u_ε| ≤ 5ⁿMf_3 (R^− ⊂ 5R), so p_2, p_3 > 1 is needed and p_2, p_3 = ∞ is allowed.
- *A priori bound.* The norm of D is defined by bounded functions with bounded support, and it is used only for such functions: 𝒮 is finite, f_2, f_3 are bounded with bounded support, so v_ε, u_ε are too; f_1 = φσ is bounded by assumption. No extension of D is needed. For sparse operators the restriction to such functions does not change the norm: φ1_{\{φσ ≤ k\}∩B(0,k)} increases to φ.
- *Positivity.* The numerator of D^{(2,3)} is (y_2−y_3)_1; it does not contain x, y_1, y_4,…,y_m. For y_2 ∈ R, y_3 ∈ R^− it is > ℓ(R). So each diagonal term is ≥ 0 at *every* x, also far from R; this is what fails for m = 2, where one of the two variables is x or y_1. The integral is absolutely convergent since |x−y_2|+|x−y_3| ≥ ℓ(R), and it represents D(f_1,1_{E_R},1_{G_R},…) almost everywhere, because the closures of E_R and G_R are disjoint.
- *Size.* For x ∈ R restrict to y_1, y_4,…,y_m ∈ R: ≥ cℓ^{−mn}·|E_R||G_R|·∏∫_Rf_i. Right.
- *From the mean value to the norm.* p ≥ 1: Hölder. p < 1: moments of a polynomial of degree 2. Fubini in (x,ε), a finite set of signs. Right for all 0 < p < ∞, and no relation between p and the p_i is used.
- *The converse* ‖T‖_{σ→w} ≤ C_T sup_𝒮‖A_{𝒮,m}‖_{σ→w}: the families in the pointwise domination depend on f⃗, which is harmless for norms.

**Theorem 2(a).** (3.1): exponents 1/(ps)+1/(p_1′s) = 1 with s = 1+1/q. (3.2): right. (B1): numerator of R_1^{(2)} is (x−y_2)_1 > ℓ(R) for x ∈ R, y_2 ∈ G_R. (B2): the adjoint of D^{(1,2)} in the first function has the kernel (y_1−y_2)_1/B; dual spaces L^{p_1′}(σ), L^{p′}(ν^{1−p′}); ‖ψν‖_{L^{p′}(ν^{1−p′})} = ‖ψ‖_{L^{p′}(ν)}. Right.
(3.4): the two sums are ≤ 4TH^{1/2} each. Lemma A: ⟨σ⟩^{p/p_1}λ^p = c^{p/p_1}λ^{p/p_1′}; the powers of |R_0|: 1−p/(qp_1′) = p/p_1+p/(qp_1); the three Hölder exponents add up to 1; K^{1+p_1′/p_1} = K^{p_1′}. q = ∞ separately: right. The exchange (p_1,p,σ,ν) → (p′,p_1′,ν,σ) turns (B1) into (B2), 1/p = 1/p_1+1/q into 1/p_1′ = 1/p′+1/q and K into K^{p_1′/p}: right.
3.4: π(G) = F for ϖ(R) = G ⊂ F = π(R); a child of F is contained in R or disjoint from R if π(R) = F, so ⟨h_F⟩_R = ⟨h⟩_R; (3.8), (3.9); Hölder with 1/p_1+1/q+1/p′ = 1. Right.

**Lemma B.** μ = c(ξ_{i_0})_1/|ξ⃗| is a symbol of order −1 in τ⃗ for |ξ⃗′| ≈ 1; so the kernel is ≤ C|s⃗|^{−(m−1)} near s⃗ = 0 (m ≥ 2) and decreases rapidly. The partition with one or two dominating frequencies: right; for |A| = 1, |Σξ_j′| ≥ ½|ξ_i′|. The sum over l with the factor 2^{−l} comes from |s⃗|^{−(m−1)}. Approximation of bounded functions by mollification and Fatou: right, because w is locally bounded.

**Proposition C.** (4.2) with M ≥ 2n; the expansion factor 2^{j+2} ≥ 4 covers the window of e_{k,l}, l ≥ 1. (4.3): Carleson measure in x′ for fixed t, then integration in t ∈ 2^{j+3}I_Q: uniform in l. One-third trick with the ratio 8. (4.5): the packing of a_I follows by adding the boxes J_1×I_1, J_1 ⊂ J_0, whose side in x′ is 2^l|I_1|. In one class 𝒥_h: 2^hΣa_I⟨σ_0⟩_I|I| ≤ C⟨σ_0⟩_F2^hΣ|I_i| ≤ C⟨σ_0⟩_F²w_0(F), the I_i are disjoint; at most L_0+1 classes. So the factor L_0 in (4.4) is right.
Types: A = {1}: orthogonal in x′, no logarithm. A = {2}: orthogonal, (4.4). A = {1,2}: not orthogonal, duality and (4.4) for (g,σ). Right. All sums over j converge if M is large compared with C_n.

**4.3.** [SL1, Theorem 5(b)] for n = 1 and [SL1, Theorem 6] for (σ_0,w_0) and (w_0,σ_0): quoted correctly; ‖M‖ ≤ C2^N on both spaces, L_0 ≤ CN. The sparse operator on f = 1⊗f_0: right. Together with (B1) this also shows that N(w) ≈ N^{1/2}2^N for these weights.

**Section 5.** With r = mp > 2. (B1′), (B2′): the numerators (x−y_2)_1 and (y_1−y_2)_1 do not contain y_3,…,y_m. (5.1): σ(R)^{m/r} = σ(R)^{1/p}. Lemma D(i): ⟨σ⟩^{mp}w(R) ≤ K⟨σ⟩|R|. (ii): (m−1)r′ = κr, r′−1/(r−1) = 1, κr−(m−1) = κ, (1−κ)/r′ = 1/p′, κr/r′ = m−1. All recomputed. 5.3: ⟨φσ⟩_R ≤ 2⟨f_G⟩_R; Hölder with p, p′ and mp = r. 5.4: exponents (m−1)(mp−1)/m and p+p/m. Right.

**Section 6 (Theorem 3(b)).** I recomputed everything.
- (6.2), (6.3): ∫g ≈ δ^{n−α} = J^p, ∫|v|^pg ≤ C because n < α < n+p. 6.2: the three cases; if Q meets B_i and s > ρ2^{−i}/√n for all such i, then w(Q) is dominated by the largest ball. [w] ≈ J^{p+r−1} = J^{(m+1)p−1}, attained on [−1,1]ⁿ.
- 6.3: |R_i|^{−1}σ(A_J) ≥ c2^{in}; Σ_i2^{inr}w(B_i) ≥ cJ·J^{p+r−1}, so ‖A‖ ≥ cJ^{(p+r)/p} = cJ^{m+1}.
- 6.4 A: Σ_kw_0(A_k)2^{knr} = Σs_k^{1−r} ≤ CJ^r. The local terms scale correctly (w_0 constant c: c^{1−mp/r} = 1). The region |x| > 1: Hardy. B1: U_k ≤ C because α > n, and ∫g ≤ CJ^p. B2: p/r′ = p−1/m; the exponent is p+r−|𝒜|p ≤ r exactly because |𝒜| ≥ 1. B3: K(p_i,…,p_i) = 0 by homogeneity; first term Σ2^{inr}J^{r−1}2^{−inr} = J^r; second term J^{p+r−1−(p−1/m)+1−1/m} = J^r and J^{p+r−1}2^{−L_0p/2} ≤ J^r for C_2 ≥ 2. n/r′ ≥ ½ uses r ≥ 2.
- So the critical size J^m is reached in A, B2 (|𝒜| = 1) and B3, and it is not exceeded. The zero of the kernel is used only in B3; without it B3 would give J^{m+1}.

**Section 7.** The kernels k_v satisfy the size and smoothness estimates uniformly in v, also with a Dini modulus. R_j^{(1)}: for fixed x and y_2,…,y_m the truncated kernel is odd in x−y, so T_v1 = 0. S_j(f⃗) = c∂_jI(f⃗) with a potential I of order 1, no additional multiple of the pointwise product appears (the kernel of I is even); so T_v^\*1 = 0. 7.2: normalization ab = N^{−1}4^{−N}, masses ≤ 1, the function τ of [SL1, Lemma 5] depends only on the weights, so one τ serves all v. 7.3: σ(R) ≤ a^{−1}⟨σ⟩_R²w(R) and (7.1). Right.

## 2. The points named in the task

1. *Theorem 1:* one operator, all pairs of weights, all 0 < p < ∞; free functions and a priori bound: see above. Right.
2. *Theorem 2(b):* the logarithm in the upper bound for R_1^{(i)} enters only through the number of classes 𝒥_h, once for each of the types {2} and {1,2}, inside a square; so N(w) ≤ C(log)^{1/2}[w]^{1/2}, while the sparse operator has log·[w]^{1/2}. Right.
3. *Theorem 3:* the exponents are 1/((m+1)p−1) from J against [w] = J^{(m+1)p−1}, and 1/(mp−1) from Buckley's bound for M on L^{mp}(w). Right. For m = 1 the first one is the exponent μ_p of [SL3] (p ≤ 2).
4. *Theorem 4:* right.
5. *The question of [LN]:* Section 3.

Degenerate cases that I tried: Theorem 1 with p < 1, with p_1 = 1 or ∞, with σ or w vanishing on open sets, with 𝒮 one cube; m = n = 1 in Theorem 4(a) (F2); p near 1 in Theorem 3; J small; kernels with an additional term b(x)∏f_j (allowed in Theorem 3(b), only the unweighted boundedness is used for local terms).

## 3. The question of the source

*Text of [LN], Section 14, first paragraph:* "… when building the theory of weighted norm inequalities for Calderón–Zygmund operators, we can (at least, as a first approximation) forget about the Calderón–Zygmund theory altogether and just consider sparse operators A_{𝒮,m} instead. How much information will be lost on this way? This question is still awaiting its answer because the fit is pretty tight but not perfectly tight." The operators are m-linear, and the following sections of [LN] treat bounds from L^{p_1}(v_1)×…×L^{p_m}(v_m) to L^p(v) with a weight for every function.

*What Theorem 1 answers.* For m ≥ 3 and for norm inequalities in which two of the functions are measured in L^{p_2}, L^{p_3} without weight, 1 < p_2, p_3 ≤ ∞, the question is answered completely: nothing is lost, for all choices of the other weights, and not only against the class of all operators but against one operator. The bound for that operator, for all m-linear Riesz transforms, for all Calderón–Zygmund operators and for all sparse operators are equivalent, with constants that do not depend on the weights. By A1 the same holds for weak type inequalities and for every reasonable target space.
*What it does not answer.* Inequalities with weights on all functions, or on all but one; there a loss occurs (Theorems 2, 3, 4). The exponents p_2 = 1 or p_3 = 1 are not covered either (M is not bounded on L¹). So the sentence for the sheet should name the class of inequalities, and the status of N028 stays partial.

*Accepted sentence:* "For m ≥ 3 and inequalities in which two of the functions carry no weight and have exponents greater than 1, the question of Lerner and Nazarov has a complete answer: nothing is lost, already for one operator."

## 4. Quoted results

[SL1]: Theorem 1, Theorem 3(a), (b), Theorem 5(b), Theorem 6, Lemma 5, Section 8.3 (test function σ1_{Q_0}, ∫(A(σ1_{Q_0}))²w ≥ cN²4^N, σ(Q_0) ≤ C) compared with the file: quoted correctly. (Theorem 6 was added after the first blind reconstruction; it has a hostile audit and the second check of 22 December.) [SL2]: Lemma 1, Theorem 2(a), Corollary 3(b): right. [SL3], Section 3: the example for m = 1: right.
[LN]: Definition 13.1, Theorem 13.2, Lemma 6.3, Section 14 read. [LOPTT], Theorem 3.11 read (F1). [GT]: the operators R_j^{(i)} are "the Riesz transforms in the i-th variable" there (seen in the authors' preprint and in their survey, Publ. Mat. 2002); [GT], [LMS], [LOPTT]: bibliographic data agree with Crossref. [Buc], [Tre], [St]: standard, [Tre] read in part 2.

## 5. Fixes (credit and wording; no proof changes)

**F1.** That the boundedness of the m-linear Riesz transforms implies the condition for multiple weights is known: [LOPTT, Theorem 3.11], for the sums S_j = Σ_iR_j^{(i)}, which are called "the m-linear Riesz transforms" there. So [w]_\* ≤ CN^p in Theorem 2(a) and Theorem 3(c) are quantitative versions for two components. To be said in Section 10 and on the sheet. The sheet should say "the components R_1^{(i)} of the m-linear Riesz transforms" at the first place.
**F2.** 7.1, T = S_j: the formula with (mn−1)^{−1} needs mn > 1. For m = n = 1, S_1 = H and H^\*1 = 0.
**F3.** Sheet text, (a): add 1 ≤ p_1, p_4,…,p_m ≤ ∞ and that norms are taken over bounded functions with bounded support; (b): "For two weights the loss is unbounded" is proved for n ≥ 2, p = 2; (c): the kernels are in C¹ off 0 and homogeneous of degree −mn.
**F4.** Summary, table: the second line belongs to w ∈ A_{mp} with the *same* weight for all functions; say so in the caption ("diagonal case").

## 6. Additions (mine; they need a second check)

**A1 (Theorem 1, pointwise form and general spaces).** The proof gives more: *for a finite Λ-Carleson family 𝒮 and bounded f_i ≥ 0 with bounded support, almost everywhere*
 A_{𝒮,m}(f_1,…,f_m) ≤ C 𝔼_εD^{(2,3)}(f_1,v_ε,u_ε,f_4,…,f_m), |v_ε| ≤ Mf_2, |u_ε| ≤ 5ⁿMf_3 *for all signs.*
Hence: *let X be a quasi-Banach function lattice that is q-convex for some q ∈ (0,1]* (all Banach function lattices, L^p(w) and L^{p,∞}(w) for 0 < p < ∞, w arbitrary), *Y_2, Y_3 lattices on which M is bounded, Y_1, Y_4,…,Y_m arbitrary normed function lattices (norms over bounded functions with bounded support). Then* ‖A_{𝒮,m}‖_{Y_1×…×Y_m→X} ≤ C‖M‖_{Y_2}‖M‖_{Y_3}‖D^{(2,3)}‖_{Y_1×…×Y_m→X}.
*Proof.* By 1.4 the mean value is ≤ C_q(𝔼|X_ε|^q)^{1/q}, and ‖(𝔼|X_ε|^q)^{1/q}‖_X ≤ C(𝔼‖X_ε‖_X^q)^{1/q} by q-convexity (finite mean values). ∎ By symmetry the two free functions can stand at any two places i ≠ k, with D^{(i,k)}.

**A2 (one free function, any number of weighted functions).** *Let m ≥ 2, m′ = m−1, 1 < p < ∞, r = m′p, w ∈ A_r, and let N be the larger of the norms of R_1^{(1)}, R_1^{(2)} from L^r(w)×L^∞×L^r(w)×…×L^r(w) to L^p(w). Then for all Λ-Carleson 𝒮*
 ‖A_{𝒮,m′}‖_{L^r(w)×…×L^r(w)→L^p(w)} ≤ C(log(e+[w]_{A_r}))^{1/2}N.
For m = 2 this is Theorem 2(a) with p_2 = ∞. (With f_2 = 1 the operator A_{𝒮,m} becomes A_{𝒮,m′}.) *Proof.* Section 5 with v_ε = Σε_R1_{G_R} in the second place, |v_ε| ≤ 1: (B1′), (B2′) hold for the products over j ≠ 2 without the factor 𝔪, and Lemma D and 5.3 hold with m′ in place of m and 1 in place of 𝔪. The exponents used there are 1−m′/r = 1/p′, κ = (m′−1)/(r−1) ∈ [0,1); for r < 2 use σ(R) ≤ CK^{1/(r−1)}σ(E_R). One cube gives K ≤ CN^p. ∎
So in the diagonal case the number k of the functions without weight decides: k ≥ 2: nothing is lost; k = 1: at most the root of a logarithm; k = 0: a power of the characteristic.

*Two remarks on the open points (not proved, not for the sheet).* (i) Exponent in Theorem 3. For p = 2 and weights that depend on x_2 only, the analogue of the example of [SL2, 3.3] gives by my computation only the exponent 1/(2(2m−1)), which is smaller than 1/(2m+1) for m ≥ 2 (for m = 1 it is ½, larger than ⅓). So for m ≥ 2 the example of Section 6 is the better one of the two. I do not know whether a combination of both gives more.
(ii) (O1). By homogenization, a non-constant pair of periodic functions F, G ≥ 0 with mean value 1, mean value of FG less than 1 and (R_j^{(i)})^{\*2}(F,G) = 0 for all i, j would give a counterexample to the inequality in (O1) (products over many scales on a long interval). Near F = G = 1 there is no such pair, because the linearization is injective; a short numerical search for n = 1 found none (the L¹ norm of the two functions stayed above 0.12). This is no evidence for a proof.

## 7. Numerical tests (own programs, not used in the proofs)

*Test 1, `theorem1_pointwise.py`* (n = 1, m = 3; a nested chain, a random family of 25 intervals, two nested chains with three more intervals; random f_1, f_2, f_3 ≥ 0). The diagonal sum (2.3) divided by A_{𝒮,3}(f_1,f_2,f_3) is ≥ 0.0025 at all sampled points of [0,1); every term is ≥ 0 at all sampled points of [−2,3); |v_ε| ≤ 0.87·Mf_2, |u_ε| ≤ 0.59·5Mf_3.

*Test 2, `example_3b.py`* (Theorem 3(b), n = 1, m = 2, p = 2, the operator D^{(1,2)}, the weight of Section 6 with ρ = ¼, L_0 = 2; lower estimates of the norm by a nonlinear power method with five starts, so ‖D‖ is not proved to be bounded by CJ² here).

| J | 6 | 8 | 10 | 12 |
|---|---|---|---|---|
| ‖D‖/J² ≥ | 2.09 | 2.31 | 2.41 | 2.52 |
| ‖A_{𝒮,2}‖/J³ ≥ | 0.55 | 0.79 | 0.92 | 1.01 |
| ‖A_{𝒮,2}‖/(J‖D‖) | 0.26 | 0.34 | 0.38 | 0.40 |

*Test 3, `characteristic_3b.py`* (the same weight, all intervals with endpoints on a graded grid): [w]_{A_4}/J^5 = 11.5, 19.5, 25.6, 29.6, 32.0 and ‖A_{𝒮,2}‖/J³ ≥ 0.92, 1.18, 1.32, 1.40, 1.45 for J = 10, 20, 40, 80, 160. So [w]_{A_4} ≈ J^5 = J^{(m+1)p−1}, as (6.1) says.

## 8. Literature

*Searched (22 December 2026, about 08:26 PT):* m-linear sparse operators and lower bounds by given operators, converse of sparse domination, bilinear Riesz transforms on L^p(w)×L^∞, necessity of multiple weights. *Found:* [LOPTT, Theorem 3.11] (F1); Nieraeth, arXiv:2405.20907 (one linear operator and all sparse operators on one space); Nieraeth and Stockdale, arXiv:2401.15725, and Zorin-Kranich, arXiv:1609.06923 (upper bounds for sparse operators); sparse forms and weight classes (Rev. Un. Mat. Argentina, early view 5648). None of them bounds m-linear sparse operators by given m-linear operators. *Verdict:* as in Section 0.

## 9. Accepted wording for the sheet

The text in Section 12 of the audited file with F1–F4, the sentence of Section 3 above, and in the credit paragraph: "That the boundedness of all m-linear Riesz transforms implies the condition for multiple weights is due to \cite[Theorem~3.11]{LOPTT}." Not to be written: that the exponent in (c) is known; that the root of the logarithm is needed for all bilinear Riesz transforms together; that the question is solved.
