Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (problem N017)

Audited file: `targets/two-weight-t1-corollaries/constructor_A.md`, md5 6c73b4d44b38070c2fdf6f414520ef4d (checked, agrees), and `code_A/`. No file `blind_*` was read. Started Monday 21 December 2026, 21:58 PT. The companion report on the source of (H) is `catalog/recheck/second_check_N017.md`.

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

## 5. Two strengthenings found during the audit (mine; proofs complete, but nobody else has checked them)

They remove the A_2 hypothesis from Theorems A and B and make B a full T1 theorem on the line.

> **A⁺** (conditional on (H)). k ∈ 𝒦(C_0) non-degenerate (c_0), n ≥ 1 ⇒ N ∼ B_n+B_n^t.
> **B⁺** (conditional on (H)). n = 1, k ∈ 𝒦(C_0) non-degenerate (c_0) ⇒ N ∼ 𝒯+𝒯^t. *So for every non-degenerate kernel on the line with two derivatives the two local tests on intervals alone characterize the two-weight inequality.*

For the Hilbert kernel B⁺ is the theorem of Sawyer and Wick (reported in arXiv:2302.13920) and the case n = 1 of Theorem 1.1 of the preprint.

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
