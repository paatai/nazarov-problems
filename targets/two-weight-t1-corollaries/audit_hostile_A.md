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
