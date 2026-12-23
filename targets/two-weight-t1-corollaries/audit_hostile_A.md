Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (problem N017)

Audited file: `targets/two-weight-t1-corollaries/constructor_A.md`, md5 6c73b4d44b38070c2fdf6f414520ef4d (checked, agrees), and `code_A/`. No file `blind_*` was read. Started Monday 21 December 2026, 21:58 PT; final version Tuesday 22 December 2026, 00:01 PT. The companion report on the source of (H) is `catalog/recheck/second_check_N017.md`.

## 1. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| (H) = Theorem 3.1 of arXiv:2612.32079v1, case d = n, t ≡ 0 | quoted correctly; its proof was re-derived completely in the companion report, **no gap found** | the source is an unrefereed preprint, so A, B, C stay "conditional" |
| Theorem A | **VALID** (conditional on (H)) | the term 𝒜_2 is redundant: the proof of Prop. 5.1 gives 𝒜_2 ≤ C(B_0+B_0^t) (Section 5) |
| Theorem B | **VALID** (conditional on (H)) | can be strengthened to N ∼ 𝒯+𝒯^t (Section 5; mine, needs its own check) |
| Theorem C | **VALID** (conditional on (H)) | — |
| Theorem D1 | **VALID** (unconditional) | elementary |
| Theorem D2 | **VALID** (unconditional) | elementary; 𝒜_2 = ∞ in the example, as the author says |
| Props. 5.1, 6.1, 7.3, Lemmas 3.1–3.3, 7.1, 7.2, 9.1 | **VALID** (unconditional) | — |

No mathematical correction is required. Recommended changes of the text: Section 8.
**Novelty:** A, B, C: new as far as I can tell; short corollaries of (H). D1, D2: elementary remarks, not found stated. Details: Section 6.
**Status of N017:** *half* (partial progress), not yellow. Reasons: Section 7.

## 2. The quotation of (H)

Compared word by word with the TeX source of the preprint. (H) is Theorem 3.1 with u = x, d = n and t ≡ 0. Then every cube is "near" (inf_Qt = 0 ≤ ℓ(Q)), 𝒫(Q) = 𝒫_n(u) is the space of all real polynomials of degree ≤ n in all variables, also if u belongs to another orthonormal system. The hypotheses (support a ≤ |x−y| ≤ b, size, difference estimates in both variables for |x−x′| ≤ |x−y|/2, approximation (3.1) for R ≥ C_0s with q(x_0) = k(x_0,y), the same for k(y,x)), the test constants (all cubes with sides parallel to the axes, nonzero denominators, *full* norms over R^n) and the conclusion are the same. The coordinate system of the cubes in the tests and in 𝒜_2 is the same in both. Nothing is lost.
Two remarks. (i) (H) uses closed cubes; the preprint does not say which cubes it means. Its proof uses only dyadic cubes with null boundary, so tests on closed cubes suffice; one sentence should say this. (ii) The preprint allows any C_0 (it enlarges C_0 to 10√n at the start), so the constant C_0′ of Lemma 4.1 is admissible.

## 3. Line-by-line check

| Item | Result | What was checked |
|---|---|---|
| Lemma 3.1 | correct | Generic position of Q′ (each coordinate of its corner ranges over an interval of length ℓ(Q), countably many bad values). P_1∩P_2 null ⇒ w(P_1)σ(P_2) ≤ C(n)Aℓ(P)^{2n}. Σ_j2^{jn}(2^{−j}L)^{2n} converges. So A alone, or A* alone, bounds M(Q); this is slightly better than (2.1) of the preprint. |
| Lemma 3.2 | correct | Hilbert–Schmidt on I×I′ off the diagonal; overlap of the I′ at most 4^n; dyadic sum of finitely many scales. Gives ‖T_τ‖ < ∞ for fixed τ if 𝒜_2 < ∞. |
| Lemma 3.3 | correct | (1) max(|x|,|y|) > 2^{l−1}. (2) 2^i+|x| ≤ 2^{j+1} on E_j, j ≥ i, so u_iΣ_{j≥i}v_j ≤ 4A*; grouping gives 16A*u_m; the level sets of the maximal function over a chain are its members; constants 64 and 16 correct. (3) symmetric. *Atoms at z:* the pairs (z,y), (x,z) with x, y ≠ z are in (3), (2); (z,z) is excluded. No assumption σ({z}) = 0 or w({z}) = 0 is used: u_j may have a positive limit as j → −∞, and (3.1) is still summable because Σ_{j≥i}v_j ≤ 4A*/u_i. |
| Lemma 4.1 | correct | Derivatives of χ(r/a) live on a ≤ r ≤ 2a, those of χ(b/r) on b/2 ≤ r ≤ b, both O(r^{−j}) with constants depending on χ, n only. If b < 4a both cut-offs can vary at the same r; the product rule needs no separation, so the constant is the same; if b is close to a the kernel is just small or zero. All segments used stay at distance ≥ r/2 (difference) or ≥ R (Taylor) from y. The case 𝒜_2+B_n(τ)+B_n^t(τ) = ∞ is trivial. Components: B_T ≤ B_n(τ), B_{T*} ≤ B_n^t(τ). |
| (4.1) | correct | T_τ^tg = (T_τ^*(ge_i))_i, so ‖T^t_τ‖ ≤ √m‖T_τ‖. |
| Prop. 5.1, Step 1 | correct | ½√nℓC_0(½|x−c_Q|)^{−n−1} ≤ ½c_0|x−c_Q|^{−n} by the choice of Λ; the truncation is inactive on X_L×Q (½Λℓ ≥ 2a, 2L ≤ b/2). Vector values are allowed: |∫k| ≥ |k(x,c_Q)|σ(Q)−… |
| Prop. 5.1, Step 2 | correct | For x ≠ y the scale j with Λ′ℓ_j ≤ |x−y| < 2Λ′ℓ_j exists and j ≥ 1. For x′ ∈ J_1: |x′−c_{J_2}| ≥ (Λ′−(3/2)√n)ℓ_j ≥ Λℓ_j, so (5.1) for the cube J_2 applies on all of J_1. Every off-diagonal pair is covered; at most C2^{jn} pairs of cubes at scale j; Σ_j2^{jn}2^{−2jn} < ∞. |
| Prop. 5.1, Steps 3, 4 | correct | x ∉ Q and |x−c_Q| < Λℓ ⇒ x ∈ Q′. Transposed operator with the bound for D_xk. |
| Theorem A | correct | — |
| Prop. 6.1, far part | correct | |x−z| = s(x) ≤ θ^{−1}|x−y|; three Hardy operators. |
| Prop. 6.1, (b) | correct | |x−y| ≤ 4.5h_l ≤ 0.045 s(x) ≤ s(x)/20 for y ∈ J. J contains no point of 𝒵, is connected and contains x ∈ I, so J lies in the interior of I. |
| Prop. 6.1, (c) | correct | |x−z_0| ≥ s(x) ≥ 2^l and |J| = 8θ2^l; ratio of values in [19/20,21/20], so sup_J|p| ≤ (21/19)inf_J|p|. |
| Prop. 6.1, *local* tests only | correct | E ⊂ J, so only ‖1_JT_τ1_J‖ ≤ 𝒯σ(J)^{1/2} is used, with the same τ; J is a closed interval. F_near = 0 outside I because an end point of I separates x from y. F_2, F_3 use M(J) only. Overlap 27. |
| Theorem B | correct | Only n = 1 (degree ≤ 1) of (H) is used. |
| Lemma 7.1 | correct | (b) Q′ and Q′+2ℓ(Q′)e_1 are disjoint, both in 5Q′, comparable masses; 5^jQ′ ⊂ 2Q. (c) ⅓P̄ lies in P and misses Z_{j+1}; the other faces by symmetry. (d) the set {|p| ≥ P_0/2} contains a cube of side c′ℓ(Q). |
| Lemma 7.2 | correct | — |
| Prop. 7.3, order of the choices | correct | (7.1) has a constant C_δ in front of 𝒜_2 only. First j (then the number 2^{jn/2} is fixed), then δ. The closed subcubes overlap in σ-null sets by Lemma 7.1(c). ε in terms of C_H, m only, C_H from (H) for the fixed class 𝒦(C_0): no circle. |
| Prop. 7.3, finiteness | correct | ‖T_τ‖ < ∞ for each fixed τ by Lemma 3.2, since 𝒜_2 ≤ CA_2^{1/2} < ∞; the absorption is done for fixed τ, then the supremum over τ. |
| Theorem C, necessity | correct | Q ⊂ (2Λ+2)Q′; |k(x,y)−k(c_{Q′},c_Q)| ≤ ½c_0(Λℓ)^{−n}. |
| Theorem D1 | correct | |v/|v|−θ_0| ≤ 2|u|/t_j (Dunkl–Williams inequality in a Hilbert space); Hilbert–Schmidt norm ≤ CΣ4^{−j}+CΣ_{i≠j}4^{−n max(i,j)}. The cube of side 2ρ_j misses B′_j. |
| Lemma 9.1 (signs) | correct | At most q² index sets, union bound ≤ ½, (D+1)t² ≤ 4(D+1)log(4(D+1)q). |
| Theorem D2, (9.1), norm ≥ 1 | correct | ‖T_{q,τ}f‖² = ‖f‖² = q^M for f = Ση_j1_{B_j}, if a ≤ ¼, b ≥ 8. |
| Theorem D2, (9.2), truncations that cut through supp k | correct | On [½,4] the functions H_τ are bounded in C² uniformly in τ (four cases for a, b). The Bernstein polynomial of degree m = ⌈q^{1/3}⌉ makes the truncation a polynomial factor up to 1/m, and Lemma 9.1 is used with degree m+d. Exponents: q^{−1}·q^{1/6}(log q)^{1/2} on ∪B′_i, w_q-mass q^M, ‖·‖²_{σ_q} = q^{M−1}Σav ⇒ ϑ_q = Cq^{−1/3}(log q)^{1/2}. |
| Theorem D2, |𝒥′| ≤ 2n | correct | A cube B_j that is cut by Q meets one of 2n hyperplanes; two different j on the same hyperplane would differ by ≤ 1/8. This uses that all coordinates of e are equal to 1/√n ≠ 0. |
| Theorem D2, superposition | correct | Block l scales the norm by λ_l and the test ratios by λ_lϑ_{q_l} ≤ 1; restrictions of p1_Q to blocks are again of this form (translated cube, translated polynomial). |

## 4. Attack points of the task, answers in one line each

1. *(H) in the special case:* nothing lost (Section 2).
2. *Lemma 4.1:* constants uniform in τ, also for b < 4a.
3. *Prop. 6.1:* (b), (c) correct, only local tests.
4. *Lemma 3.3 with atoms:* correct.
5. *Prop. 5.1, Step 2:* covering complete.
6. *Prop. 7.3:* j before δ; the norm is finite a priori.
7. *D2:* truncations through the support are covered by the Bernstein step.
8. *Consistency:* for k = 1/(x−y), B is the theorem of Lacey–Sawyer–Shen–Uriarte-Tuero, Lacey and Hytönen (𝒜_2 with holes, local tests). For σ = w = dx, C is the theorem of David and Journé for smooth kernels. The flattened Hilbert transform of Sawyer, Shen, Uriarte-Tuero (bounded, energy condition violated) is no counterexample to B, because (H) uses no energy condition.

## 5. Two strengthenings found during the audit (mine, except where credited; proofs complete, but nobody else has checked them)

They remove the A_2 hypothesis from Theorems A and B and make B a full T1 theorem on the line.

> **A⁺** (conditional on (H)). k ∈ 𝒦(C_0) non-degenerate (c_0), n ≥ 1 ⇒ N ∼ B_n+B_n^t.
> **B⁺** (conditional on (H)). n = 1, k ∈ 𝒦(C_0) non-degenerate (c_0) ⇒ N ∼ 𝒯+𝒯^t. *So for every non-degenerate kernel on the line with two derivatives the two local tests on intervals alone characterize the two-weight inequality.*

For the Hilbert kernel B⁺ is the theorem of Sawyer and Wick (reported in arXiv:2302.13920) and the case n = 1 of Theorem 1.1 of the preprint. The step "local tests ⇒ A_2" for the Hilbert transform is Lemma 3 of E. T. Sawyer, arXiv:2302.13920v14 (6 December 2026); its proof (adjacent intervals Q, Q′, T1_Q = T1_{Q∪Q′}−T1_{Q′} on Q′) uses only that the kernel has a constant sign on Q×Q′ and modulus ≥ c/|Q∪Q′|. A real non-degenerate kernel on the line is continuous and without zeros on the connected sets {x > y}, {x < y}, so for real k that proof applies word for word and gives Lemma R1 below in a few lines (sum over dyadic pairs of adjacent intervals). Lemma R1 also covers kernels with values in R^m whose direction turns, e.g. e^{i log|x−y|}/|x−y|.

**Proof of A⁺.** In Step 1 of the proof of Proposition 5.1 the number N is used only through ‖T_τ1_Q‖_{L²(w)} ≤ Nσ(Q)^{1/2}. So (5.1) holds with B_0 instead of N, and Steps 2, 3 give A* ≤ CB_0². Step 4 uses only ‖T_τ^t1_Q‖_{L²(σ)} ≤ B_0^tw(Q)^{1/2}; so A ≤ C(B_0+B_0^t)². Hence 𝒜_2 ≤ C(B_0+B_0^t) ≤ C(B_n+B_n^t), and Theorem A gives the claim. ∎

**Lemma R1.** Let n = 1, k ∈ 𝒦(C_0), |k(x,y)| ≥ c_0|x−y|^{−1}. Then M(I) ≤ C(𝒯+𝒯^t)²|I|² for every bounded interval I, C = C(C_0,c_0).
*Proof.* Let 𝒯+𝒯^t < ∞. *Half-open intervals.* The local tests hold for I = [α,β) with the same constants: for I_i = [α,β−1/i], T_τ1_{I_i} → T_τ1_I pointwise (k_τ(x,·) is bounded with bounded support, σ is locally finite); use Fatou's lemma.
Let Λ ≥ max(1,4C_0/c_0) be an integer. As in Step 1 of Proposition 5.1, for an interval J and |x−c_J| ≥ Λ|J| we have |∫_Jk(x,y)dσ(y)| ≥ ½c_0|x−c_J|^{−1}σ(J), and the same for ∫_Jk(y,x)dw(y).
Let I = [α,α+L), K = 8Λ, ℓ = L/K, and let I_1, …, I_K be the consecutive half-open pieces of length ℓ with centres c_1, …, c_K. Let σ(I_j) and w(I_i) be maximal; so σ(I_j) ≥ σ(I)/K, w(I_i) ≥ w(I)/K. Put N_2 = {x ∈ I: |x−c_j| < Λℓ}, N_1 = {y ∈ I: |y−c_i| < Λℓ}. We claim
 (1) σ(I)w(I∖N_2) ≤ C𝒯²L², (2) w(I)σ(I∖N_1) ≤ C(𝒯^t)²L².
For (1) let σ(I) > 0, I^− = ∪_{l<j}I_l, I^+ = ∪_{l>j}I_l, and τ = (a,b) with a ≤ Λℓ/4, b ≥ 2L. The sets I^− and I^−∪I_j are intervals, and T_τ1_{I_j} = T_τ1_{I^−∪I_j}−T_τ1_{I^−}. Therefore ‖1_{I^−}T_τ1_{I_j}‖_{L²(w)} ≤ 𝒯σ(I^−∪I_j)^{1/2}+𝒯σ(I^−)^{1/2} ≤ 2𝒯σ(I)^{1/2}; the same on I^+. If x ∈ I∖N_2, then x ∉ I_j, and for y ∈ I_j we have 2a ≤ Λℓ/2 ≤ |x−y| ≤ L ≤ b/2, so k_τ(x,y) = k(x,y) and |T_τ1_{I_j}(x)| ≥ ½c_0|x−c_j|^{−1}σ(I_j) ≥ c_0σ(I)/(2KL). Hence (c_0/(2KL))²σ(I)²w(I∖N_2) ≤ 8𝒯²σ(I). This is (1); (2) is the same for T_τ^t.
*Case 1: |i−j| ≥ Λ+1.* Then |x−c_j| ≥ (Λ+½)ℓ on I_i, so I_i ⊂ I∖N_2 and M(I) ≤ σ(I)w(I) ≤ Kσ(I)w(I_i) ≤ C𝒯²L² by (1).
*Case 2: |i−j| ≤ Λ.* Then N_1∪N_2 ⊂ {x ∈ I: |x−c_j| < 2Λℓ}, and 4Λℓ = L/2; so there is a half-open interval I′ ⊂ I with |I′| = L/2 and N_1∪N_2 ⊂ I′. If x ≠ y in I, then x ∈ I∖N_2 or y ∈ I∖N_1 or x, y ∈ I′. By (1), (2), M(I) ≤ C(𝒯+𝒯^t)²L²+M(I′).
Iterate with I′ instead of I. If Case 1 occurs at some step, the process ends; otherwise we get I ⊃ I′ ⊃ I″ ⊃ … with lengths 2^{−s}L, and M(I^{(s)}) → (w×σ){(x,y) ∈ E×E: x ≠ y} = 0, because E = ∩I^{(s)} has at most one point. So M(I) ≤ C(𝒯+𝒯^t)²L²Σ_s4^{−s}. A closed interval lies in a half-open one of twice its length. ∎

**Lemma R2.** Let n ≥ 1, k ∈ 𝒦(C_0) non-degenerate (c_0), 𝔪 = sup_QM(Q)ℓ(Q)^{−2n}. Then A* ≤ C(𝒯²+𝔪) and A ≤ C((𝒯^t)²+𝔪).
*Proof.* This is Step 2 of the proof of Lemma 2.1 of the preprint with a larger number of near indices. Let σ(Q) > 0, P_i = 2^iQ, 0 ≤ i ≤ N. Starting with i = 0 let j ≤ N be maximal with σ(P_j) ≤ (1+δ)σ(P_i), and continue with j+1. For one group put P = P_i, B = P_j, W_k = P_{k+1}∖P_k, r = ℓ(P_k), i ≤ k ≤ min(j,N−1). Let 2^{K_0−1} ≥ Λ, Λ from Proposition 5.1, K_0 ≥ 2. For the at most K_0+2 indices k < i+K_0 or k ≥ j−1: σ(P)∫_{W_k}|x−c_Q|^{−2n}dw ≤ (2/r)^{2n}M(P_{k+1}) ≤ C𝔪. Let i+K_0 ≤ k ≤ j−2. Cover W_k by closed cubes J of a grid of side r/128 that meet W_k; then 3J ⊂ B∖P, with bounded overlap over all J and k. With τ = (ℓ(P)/1024,4√nℓ(B)) the truncation is inactive for x ∈ J, y ∈ B∖3J. For x ∈ J∩W_k: |x−c_Q| > r/2 ≥ 2^{K_0−1}ℓ(P) ≥ Λℓ(P), so |T_τ1_P(x)| ≥ ½c_0|x−c_Q|^{−n}σ(P) ≥ cr^{−n}σ(P), while |T_τ(1_B−1_{3J}−1_P)(x)| ≤ C_0(128/r)^nσ(B∖P) ≤ Cδr^{−n}σ(P). Fix δ = δ(n,C_0,c_0) such that |T_τ(1_B−1_{3J})(x)| ≥ (c/2)r^{−n}σ(P). Square, integrate over disjoint Borel parts of the sets J∩W_k and sum: σ(P)²Σ_k∫_{W_k}|x−c_Q|^{−2n}dw ≤ C(‖1_BT_τ1_B‖²+Σ_J‖1_{3J}T_τ1_{3J}‖²) ≤ C𝒯²σ(B) ≤ C𝒯²σ(P). So each group contributes at most C(𝒯²+𝔪)/σ(P), and σ(P) grows by the factor 1+δ from group to group. This gives A* ≤ C(𝒯²+𝔪). For A exchange the roles; the bound for D_xk is used. ∎

**Proof of B⁺.** R1 (𝔪 ≤ C(𝒯+𝒯^t)²) and R2 give 𝒜_2 ≤ C(𝒯+𝒯^t). Theorem B gives N ≤ C(𝒯+𝒯^t); the converse is (4.1). ∎

*Remark.* The device in R1 (differences of nested intervals with a common end point are intervals) has no analogue for cubes in R^n, n ≥ 2. By R2, for non-degenerate kernels the one-tailed conditions may always be replaced (in the presence of the local tests) by the simpler off-diagonal condition sup_Q|Q|^{−2}(w×σ){(x,y) ∈ Q×Q: x ≠ y} < ∞.

## 6. Novelty and the literature section

*Corrigendum.* Crossref: M. Alexis, E. T. Sawyer, I. Uriarte-Tuero, *Corrigendum to "A T1 theorem for general Calderón–Zygmund operators with doubling weights, and optimal cancellation conditions, II" [J. Funct. Anal. 285 (2023) 110139]*, J. Funct. Anal. 287 (2024), no. 8, 110531, registered as an erratum of 110139. Its abstract (author's page of the university, read; the text itself is behind a paywall, not read): "We first give a precise description of an error in our paper … We then provide an overview of the correction needed, pointing to details appearing in the corrected (and retitled) paper 'A weak to strong type T1 theorem for general smooth Calderón–Zygmund operators with doubling weights, II' in arXiv:2111.06277v5." The comment on v5 says: "we thank a referee for pointing out an error in Lemma 4 of the previous version. The conclusion of our main theorem is thus weakened". (Lemma 4 of v4 is the Pivotal Lemma for a product R(x)T(φν) with a polynomial R; multiplication by R destroys vanishing moments.)
*What exactly was weakened* (v4, September 2022, compared with v5, February 2024; both read): v4, Theorem 1: for doubling σ, ω and every smooth kernel, N ≤ C(A_2^{1/2}+𝔗_T+𝔗_{T*}) with the two *cube* tests, and equivalence for Stein elliptic kernels. This is Theorem C (there with α-fractional kernels, and with a number of derivatives that grows with the doubling constant). v5, Theorem 2 and Remark 8: one of the two cube tests is replaced by the stronger *indicator/cube test* sup_Qσ(Q)^{−1/2}sup_{E⊂Q}‖1_QT1_E‖ over all measurable E ⊂ Q; Corollary 4: weak type (2,2) and one cube test imply strong type (2,2). So the sentence of `constructor_A.md` ("the weak-type inequality is an additional hypothesis") is correct, but should name the second form as well.
*Theorem C elsewhere.* arXiv:2308.15739, v1 and v2 (August, September 2023), Theorem 1, also stated the p = 2 case of Theorem C (all smooth kernels, scalar tests); from v3 (September 2024) on, and in the published version (J. Lond. Math. Soc. 2026), the theorem is restricted to the vector Riesz transform, and the introduction (v4, November 2025) speaks of "partial progress towards a T1 theorem for Calderón–Zygmund operators". arXiv:2309.03743v2 (18 October 2024), Section 5, calls the Stein elliptic case for doubling measures a conjecture (quotation checked). So C is not in the literature at present.
*Theorem B.* arXiv:1607.06071v3, Theorem 5 and p. 4 (quotation checked; published as IMRN 2021, 16273–16358): T1 theorem on the line for kernels that are elliptic and gradient elliptic; without the latter "either the T1 theorem fails, or its proof requires a completely new idea". B and B⁺ cover all elliptic kernels with two derivatives. Two manuscripts cited in the preprint as "submitted" (Li, Shen, Wick, Wen, *Two-weight Cauchy integrals on Lipschitz graphs*; Li, Shen, Wick, Wu, *A full rank-one Dunkl–Riesz two-weight theorem*) are not public; an overlap with special cases of B cannot be excluded.
*Theorem A.* Not stated in the preprint or elsewhere; immediate from (H) and the classical necessity argument.
*D1.* The papers on necessity of A_2 assume ellipticity in all directions (e.g. arXiv:1505.07816v3, Theorem 1(2)); the failure for one zero direction is not stated there; it is folklore at most (two atoms on the zero direction suffice). *D2.* Not found.
*Searches (21 December 2026):* arXiv listing abs:"two-weight" in math.CA (60 newest, titles read), web searches on: the preprint, the corrigendum, T1 theorems for doubling measures 2025–2026, elliptic kernels on the line without energy conditions, single Riesz transform and A_2, the two unpublished manuscripts; arXiv:2302.13920v14 (6 December 2026) opened: Hilbert transform only (its Lemma 3 is used in Section 5).

## 7. Match with the sheet and status

*Verbatim question (a):* for Calderón–Zygmund operators beyond the Hilbert transform "no 'real variable' necessary and sufficient condition is known"; "No generalization of this [Cotlar–Sadosky] condition to other Calderón–Zygmund operators is known". *(b):* "find a necessary and sufficient condition on the weights u and v such that a Calderón–Zygmund operator T: L^p(u) → L^p(v) is bounded".

| Part of the question | State after this audit |
|---|---|
| p = 2, Hilbert transform | solved in the literature (refereed) |
| p = 2, vector of Riesz transforms, all measures | solved in the preprint (Theorem 1.1); checked twice here |
| p = 2, n = 1, every elliptic kernel | Theorem B (B⁺), conditional on (H) |
| p = 2, doubling measures, every smooth Stein elliptic kernel | Theorem C, conditional on (H) |
| p = 2, n ≥ 2, elliptic kernels, all measures | Theorem A (A⁺): tests on polynomials; indicator tests open |
| p = 2, degenerate kernels (one Riesz transform), all measures | open; D1: A_2 is not the right condition |
| p ≠ 2 | open beyond quadratic tests for doubling measures and the Riesz vector |
| Cotlar–Sadosky analogue | open; nothing in this target |

**Recommendation: half.** *Not yellow:* the question asks for general operators, all p, and an analogue of the Helson–Szegő type criterion; the preprint settles one operator for p = 2. *Not red:* the project has theorems that answer natural parts of the question (B, C), two unconditional negative remarks, and the literature has moved. The half status should carry the words "conditional on Theorem 3.1 of an unrefereed preprint, whose proof was checked twice in this project". If the coordinator's rule for "half" demands unconditional theorems only, the unconditional part (D1, D2 and the reductions 5.1, 6.1, 7.3) is too thin, and the sheet should stay red with an updated literature section until the preprint is refereed.

## 8. Changes of the text

*Required (wording only, no mathematics):*
1. Section 2 (ledger), Section 11, Section 13: "(H) … needs its own audit" → "its proof was re-derived by two readers of this project; no gap found; the source is not refereed" (`catalog/recheck/sweep2_A.md`, `catalog/recheck/second_check_N017.md`).
2. Section 1, after (H): add "The proof in the preprint uses only cubes with null boundary, so tests on closed cubes suffice."
3. Section 12 and Section 14: describe the corrigendum as in Section 6 above ("one of the two cube tests is replaced by tests on all subsets of cubes, or by the weak-type inequality"); delete "bibliographic data only seen" or replace it by "abstract and arXiv v5 read"; add arXiv:2308.15739v1–v2 as a second place where C was stated and later restricted.
4. Section 14, item *Limits*: "can only be expected for non-degenerate kernels" → "for arbitrary measures can only be expected for non-degenerate kernels" (for doubling measures one elliptic direction is enough by C).
5. Section 12: mention the two unpublished manuscripts cited in the preprint.

*Optional:* replace A by A⁺ (one line of proof), and B by B⁺ after an independent check of Lemmas R1, R2.

## 9. Wording I accept for the sheet

Status line: "**Literature status:** PARTIALLY SOLVED. **Our progress:** partial results for p = 2, conditional on Theorem 3.1 of arXiv:2612.32079 (unrefereed; its proof was checked twice in this project)."

```latex
\item \emph{$p=2$, vector of Riesz transforms, arbitrary measures (December 2026, unrefereed).} Li, Shen, Volberg and Wick \cite{LSVW} prove the two-weight $T1$
theorem for the vector of Riesz transforms and arbitrary Radon measures: the norm of the truncations is comparable with the two testing constants on indicators
of cubes. Their Theorem~3.1 bounds every truncated operator whose kernel has $n+1$ derivatives of Calder\'on--Zygmund type by the one-tailed $A_2$ constants and the
tests of the operator and of its transpose on $p\mathbf 1_Q$, $\deg p\le n$. (The proof was checked twice in this project; no gap was found.)
\item \emph{Corollaries (this project, conditional on that theorem), $p=2$; tests are for $T$ and its transpose.} (a) For kernels with $|k(x,y)|\ge c|x-y|^{-n}$ (e.g.\ Beurling--Ahlfors) the one-tailed
$A_2$ condition and the tests on $p\mathbf 1_Q$, $\deg p\le n$, are necessary and sufficient. (b) For $n=1$ and all such kernels the one-tailed $A_2$ condition and the
tests on indicators of intervals are necessary and sufficient. (c) For doubling measures, all smooth kernels and all $n$, the classical $A_2$ condition and the tests
on indicators of cubes are sufficient; they are necessary if the kernel is Stein elliptic (e.g.\ one Riesz transform).
\item \emph{Correction.} Statement (c) was announced in \cite{AST23}; a corrigendum (J.~Funct.\ Anal.\ \textbf{287} (2024), 110531; arXiv:2111.06277v5) replaces one of
the two cube tests by tests on all subsets of cubes, or by the weak-type inequality.
\item \emph{Limits (elementary).} If a homogeneous kernel vanishes in some direction (e.g.\ one Riesz transform, $n\ge2$), then the $A_2$ condition is not necessary for
arbitrary measures. For every $d$ there are a smooth kernel, bounded on $L^2(dx)$, and a pair of measures for which all tests on $p\mathbf 1_Q$, $\deg p\le d$, are
bounded although the operator is not (there $A_2$ fails). So for arbitrary measures a characterization by $A_2$ and tests can only be expected for non-degenerate kernels.
\item \emph{Open.} $p\ne2$ (beyond quadratic tests for doubling measures); indicator tests for non-degenerate kernels other than the Riesz vector in $\mathbb R^n$, $n\ge2$;
degenerate kernels and arbitrary measures; a Cotlar--Sadosky type criterion.
```
This wording replaces Section 14 of `constructor_A.md`. If A⁺ and B⁺ are confirmed by a second reader, (a) and (b) may be shortened: "(a) … the tests on p1_Q, deg p ≤ n, alone are necessary and sufficient (the A_2 conditions follow). (b) For n = 1 and all such kernels the two local tests on indicators of intervals alone are necessary and sufficient."
Bibliography: [LSVW] J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (2026), preprint. Add the corrigendum: M. Alexis, E. Sawyer, I. Uriarte-Tuero, J. Funct. Anal. 287 (2024), no. 8, 110531.

## 10. Numerics (evidence only)

- `code_A/check_signs.py` was run again: same output; the maximum of (test ratio)·q^{1/3}(log q)^{−1/2} lies between 0.48 and 0.80, as stated in Section 10 of `constructor_A.md`.
- `code_A/check_line.py`: run again with one process and 4 seconds per search: largest values 0.45, 0.63, 0.61 for B_1/(𝒜_2+𝒯) and 0.34, 0.41, 0.38 for N/(𝒜_2+𝒯+𝒯^t); this agrees with the stated 0.49, 0.64, 0.62 and 0.36, 0.43, 0.41 of a longer search. No growth with the number of atoms.
- `code_audit_A/t1_search.py` (own code, gradient ascent over the masses; atomic measures on Cantor-type point sets with 1–5 (in two cases 6) levels, a quarter of the points common to both measures, up to 80+64 atoms; suprema over all intervals spanned by pairs of points, no truncation):
  - mode 1, N/(𝒜_2+𝒯+𝒯^t) for non-degenerate kernels, levels 1, …, 5: 1/(x−y): 0.37–0.43; 1/|x−y|: 0.37–0.41; (1+0.95 sin(6.3 log|x−y|))/(x−y): 0.43–0.54; a kernel with different sizes on the two sides: 0.33–0.54; a non-convolution kernel: 0.47–0.51. No growth with the level. (The optimizer finds larger values than the random search of `check_line.py`; the statement there about "largest values found" is about that search only.)
  - mode 4, the same quotient for *degenerate* kernels (this tests (H) together with Proposition 6.1): sin(6 log|x−y|)/(x−y): 0.33–0.41; kernels with random signs at all scales (a multi-scale version of D2): 0.35–0.56 at levels 1–5 and at most 0.52 at level 6.
  - mode 3, the strengthening B⁺: N/(𝒯+𝒯^t) ≤ 1.20 and 𝒜_2/(𝒯+𝒯^t) ≤ 2 for kernels with |k| = |x−y|^{−1} (also for an R²-valued kernel whose direction turns with log|x−y|: 1.8–2.0); for kernels with a smaller constant c_0 the second quotient is of order 1/c_0, as it must be (two atoms).
  - mode 2, Theorem 1.1 of the preprint, n = 2: 𝔑/(T_0+T_0^*) ≤ 0.99 for 4, 16, 32 atoms per measure.

## 11. Files written

`targets/two-weight-t1-corollaries/audit_hostile_A.md`, `targets/two-weight-t1-corollaries/code_audit_A/` (`part1_checks.py`, `core_socp.py`, `t1_search.py`), `catalog/recheck/second_check_N017.md`.

## 12. Addendum, 22 December 2026, 00:10 PT (after Sections 1–11 were final and the blind reconstruction had been opened)

`blind_reconstruction_A.md` (level 1) proves A, B, C, D1, D2 by other arguments and has the same verdicts. No contradiction. Points that change credits, not verdicts (sources checked by me):
1. *D1 is known in substance.* E. T. Sawyer, C.-Y. Shen, I. Uriarte-Tuero, arXiv:1310.4484v3, Remark 1: for σ, w on the x-axis of the plane the second Riesz transform is the zero operator, so boundedness of one Riesz transform does not imply the A_2 condition. New in D1 is only the form (locally bounded densities, every Lipschitz Ω with a zero). This replaces the sentence on D1 in Section 6.
2. *Prop. 6.1 and Prop. 7.3 have predecessors.* E. T. Sawyer, arXiv:1907.10734v2, Lemma 2 (n = 1) and Theorem 3 (all n, with a small multiple of the norm): tests on indicators control tests on polynomials with the normalization sup_Q|p|·σ(Q)^{1/2}. For doubling measures this normalization is equivalent to ‖p1_Q‖_{L²(σ)}, so Prop. 7.3 is known in substance; for arbitrary measures it is weaker, and Prop. 6.1 is needed.
3. *Necessity of A_2 for Stein elliptic kernels and doubling measures:* Lemma 10 of arXiv:2111.06277v4 (its proof does not use the erroneous Lemma 4).
4. The one point that the blind reconstruction could not check (the meaning of 𝒫(Q) and of 𝒜_2 in Theorem 3.1 of the preprint for d = n, t ≡ 0) is checked in Section 2 above.
5. The example for D2 in the blind reconstruction, k(x,y) = Σ_jλ_j^{−j}sin(λ_jx_1)ψ(x−z_j)sin(λ_jy_1)ψ(y−z_j−2e_1), is simpler and gives one kernel, with all derivatives bounded, and one pair of measures for all degrees d. I checked its proof: integration by parts in y_1 on the box Q∩F_j, and |Q∩F_j| ≤ r_1 for short sides. I recommend it for the sheet.
