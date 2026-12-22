Curated by Paata Ivanisvili

# N196: second reading of Section 2 of Z. Nie, "Measurable perfect matchings in Schreier graphs of free groups"

Second reader, 22 December 2026; started 02:31 PT. Sections 1–6 were written before the first reading (`catalog/recheck/sweep3_C.md`, Section 1.2) was opened. Before that I had seen one line of it by a text search: the recommendation to add a credit after a second reading. So I knew that the first reading is positive, but not its mathematical part.

**Verdict: VALID, no gap, no repair. Theorem 2.1 and Corollary 2.2 are correct. For every 1 ≤ d ≤ ∞ there is an essentially free p.m.p. action of F_d, with every generator ergodic, whose Schreier graph has no measurable perfect matching.**

## 1. Source

Z. Nie, *Measurable perfect matchings in Schreier graphs of free groups*, preprint, version 2.0, dated 13 December 2026, 27 pages; author's page https://ghoulrabbit.github.io/matchings-rotation-factors/.

- Copy read: `paper.pdf`, md5 2e442c7b3c999ff38744e18beeb06209, sha256 73adffe2…b394c (this is also the value printed on the author's page), and its TeX source, md5 698a11625985ae10a32aa27ee404b693. Read as text, as page images (pp. 3–7) and in the source.
- There are two files of version 2.0. The first one was posted on 14 December 2026, 00:45 PT (md5 361948e0011e56dba1987bed45edec4e). The second one, posted on 17 December, 19:38 PT, has a new layout only: Section 2 is the same word by word in the two TeX sources. Version 1 (posted 5 December 2026, PT; other title, 6 pages) does not contain the result.
- I read all of Section 2 (pp. 3–7, Theorem 2.1, Corollary 2.2, Remark 2.3). Sections 3–11 are not needed for Corollary 2.2, and I did not check them.

## 2. The statements, verbatim

> **Theorem 2.1.** On Y = Z × Ω, with Ω a standard atomless probability space and π : Y → Z the projection, there are pmp automorphisms F_i generating an essentially free action with the following properties. 1. For E ∈ 𝒫_i we have F_i(π⁻¹E) = π⁻¹(S_iE). 2. Fix ε ∈ {−1, 1}. Suppose real functions p_i on Y satisfy Σ_i‖p_i‖₁ < ∞, sup_i‖p_i‖₂ < ∞ and Σ_i(p_i∘F_i⁻¹ + εp_i) = g∘π for some g ∈ L¹(Z). Then p_i = f_i∘π with f_i visible for i, for every i.

> **Corollary 2.2.** For every 1 ≤ d ≤ ∞ there is an essentially free pmp action of F_d in which every generator is ergodic and every measurable spanning subgraph of constant finite degree is a union of finitely many generator classes, modulo null sets. In particular the graph has no measurable perfect matching.

Here (Z,ν) is a standard probability space, possibly a point; S_i (i in a finite or countable set I) are p.m.p. automorphisms of Z; for each i the space Z is divided into countably many blocks D = V_D × U_D, each factor a point or the space of fair bits; a function is *visible for i* if it depends only on D and the V_D-coordinate. For Corollary 2.2 one takes Z = a point. Then all visible functions are constant.

## 3. The proof, line by line

Notation: J_n = {0,…,N_n−1}, N_1 = 4, N_{n+1} = N_n³, Ω = ∏J_n, h_n = the n-th digit minus (N_n−1)/2, r(j) = j for ε = −1 and r(j) = N−1−j for ε = +1.

| Step | Verdict | What I checked |
|---|---|---|
| Matching equation (1) | VALID | The action is free, so the 2d edges at y are different. The indicators p_i of "y is matched to F_iy" satisfy Σ_i(p_i(y) + p_i(F_i⁻¹y)) = 1 almost everywhere, and Σ_i‖p_i‖₁ = 1/2 |
| 2.2, map (3): (z,j) ↦ (Pz, r(j)+β(z)), or (Pτz, r(j)) if r(j)+β(z) ∉ J; β = 1_A − 1_B, τ exchanges A and B | VALID | It is (P×id)∘G∘(id×r) with G(z,j) = (z,j+β(z)) or (τz,j). On the columns over a ∈ A, b = τa the map G is one cycle of length 2N: (a,0),…,(a,N−1),(b,N−1),…,(b,0). Elsewhere G is the identity. So (3) is a p.m.p. bijection |
| 2.2, height | VALID | h(j′) + εh(j) = β(z) off the turns, for both signs. At a turn h(j′) + εh(j) = 0, so the error is 1. Turns: one value of j for each z ∈ A∪B, so their measure is (μ(A)+μ(B))/N ≤ 1/N. The old output changes only there; for the inverse map on the image of this set |
| 2.3, order of the tests | VALID | A test is (index i, block D, sign, cylinder C of V_D, resolution k, two cells A ≠ B of U_D × Ω given by the first k bits and digits). These are countably many, so each one can be used at infinitely many levels n > k. At level n only one index has β ≠ 0; all indices use the same r |
| 2.3, limit maps | VALID | Step n changes the old output on a set of measure ≤ 1/N_n, and Σ1/N_n < ∞. Borel–Cantelli: almost every point has an eventually constant Z-coordinate and eventually constant digits, for the maps and for their inverses. Measure is preserved on cylinder sets, hence everywhere. The composition operators and their inverses converge strongly on L² and are isometries, so the products converge; the limits are inverse to each other |
| Theorem 2.1, part 1 | VALID | τ keeps D and the V_D-coordinate, so G preserves π⁻¹E for E ∈ 𝒫_i. Induction gives F_i^{(n)}(π⁻¹E) = π⁻¹(S_iE); the Z-coordinate is eventually constant, so this passes to the limit |
| 2.4, estimate (4): Σ_j‖h_n∘F_j + εh_n − β_j‖₂ ≤ N_n^{−1/2} + N_nΣ_{m>n}N_m^{−1/2} | VALID | Stage n: error 0 for j ≠ i, and error 1 on a set of measure ≤ 1/N_n for j = i. Step m > n: only one generator changes, its n-th output digit by at most N_n−1, on a set of measure ≤ 1/N_m. Triangle inequality at a finite stage, then Fatou (almost everywhere convergence of the digits). The tail is N_n^{−1/2}(1 + N_n^{−3} + …) ≤ 2N_n^{−1/2} |
| 2.4, testing | VALID | Multiply by h_n at a level whose sign is the sign of the equation. ∫(p_j∘F_j⁻¹)h_n = ∫p_j(h_n∘F_j); termwise, since h_n is bounded and Σ‖p_j‖₁ < ∞. ∫(g∘π)h_n = 0 by independence. So |∫p_iβ| ≤ sup_j‖p_j‖₂·Σ_j‖h_n∘F_j + εh_n − β_j‖₂ → 0 along the repetitions of the test. Hence ∫p_iβ = 0 |
| Theorem 2.1, part 2 | VALID | ∫_{C×A}p_i = ∫_{C×B}p_i for all C and all cells of the same resolution. The cells have equal measure, so ∫_{C×A}p_i = ∫_{C×A}p̄_i, where p̄_i(v) is the mean over U_D × Ω. The sets C×A form a π-system that generates the σ-field, so p_i = p̄_i |
| "Consequently the solutions are exactly the pullbacks …" | VALID | Part 1 for the level sets of f_i gives p_i∘F_i⁻¹ = (f_i∘S_i⁻¹)∘π |
| 2.5, sum along a closed walk | VALID | For a word w and y with wy = y the differences of h_n along the walk add up to 0. Each term is ±(h_n∘F_j − h_n) at the source of the forward edge, which is the image of y under a p.m.p. map. By (4) with ε = −1 the signed sum of the β_j is 0 almost everywhere on the fixed set. Countably many words and tests; the union of the exceptional sets has a null saturation |
| 2.5, shortest closed reduced word | VALID | By minimality y_0,…,y_{l−1} are different. The labelled edge of step 1 is not used again: for l ≥ 3 the pairs {y_{k−1},y_k} are different; for l = 2 a second use is in the reverse direction and cancels the letter; for l = 1 there is no other step. Edges with the same label and different sources: finitely many sources, separated by C and fine cells. The number of cells tends to ∞ (here Ω is used if U_D is a point), so a cell B without any source exists. The signed sum is ±1, a contradiction |
| Corollary 2.2, subgraphs of constant degree b | VALID | Z = a point, g = b, ε = +1: Σ‖p_i‖₁ = b/2, 0 ≤ p_i ≤ 1. So every p_i is constant, 0 or 1, and b = 2·#{i : p_i = 1}. So b is even; b = 1 is impossible |
| Corollary 2.2, ergodic generators | VALID | ε = −1, p_i = 1_E with F_iE = E, the other p_j = 0, g = 0: 1_E is constant |
| Text after the corollary (proof without L²) | VALID | W_n = {the n-th input digit is 0 or N_n−1}, V_n = ∪_{m>n}W_m. A turn at level m needs an input in W_m. So the error is ≤ 1_{W_n} + N_n1_{V_n}, for all indices at once (the preprint has the weaker 3N_n). Its mean is ≤ 2/N_n + 4/N_n² ≤ 14/N_n |
| Remark 2.3 | VALID | Turns stay in the block of the source, so (3) can be compared block by block, by induction on the level |

No theorem is cited in these pages. The machine-checked proof that accompanies the preprint was not used and not checked.

*Own program (evidence only, exact integers, 02:36 PT):* map (3) in 4000 random cases with 2–9 old points, 2–9 digits and both signs: always a bijection, height identity correct off the turns, number of turns |A|+|B|. Three levels (4, 8, 64 digits), two or three generators, random tests: the limit construction stopped at level 3 is bijective, and (4) holds with a large margin.

**Attempts to refute.**
(i) *Known positive theorems.* If the Schreier graph of a free action of F_d is measurably bipartite, the generators give perfect matchings. Here it is not: a function f = ±1 with f∘F_i = −f for all i would give the non-constant solution (1+f)/2, i = 1, of the equation with ε = +1.
(ii) *Spectral gap.* An ergodic action with a spectral gap has a perfect matching (Csóka–Lippner, as quoted by Kun). The example has none: at the levels with ε = −1 the functions h_n/‖h_n‖₂ have mean 0, norm 1 and are moved by O(1/N_n) in L². Consistent.
(iii) *Hyperfinite graphs.* Acyclic hyperfinite graphs of degree ≥ 3 have measurable perfect matchings (Conley–Miller 2017). For d ≥ 2 the action is free and p.m.p., so it is not hyperfinite. For d = 1 the graph is a line, and the statement says that −1 is not an eigenvalue of F_1. Consistent.
(iv) *Bernoulli shifts* of F_d, d ≥ 2, have perfect matchings (Lyons–Nazarov) and a spectral gap. The example has no spectral gap, so it is not a Bernoulli shift.

## 4. The weakest points, and why they hold

1. **Both signs on one action.** Freeness and ergodicity use ε = −1, the matching ε = +1. The signs are used at different levels, and the bound for the later levels does not depend on their signs.
2. **All other generators at the same level.** With ε = +1 they reverse the digit exactly, so their error is 0 and not only small. Without this the sum over j in (4) would not tend to 0 for countable rank.
3. **Later levels change the n-th digit by up to N_n.** This is why N_{n+1} = N_n³: N_n·N_{n+1}^{−1/2} = N_n^{−1/2}.
4. **Tests on Ω for Z = a point.** The cells must be fixed before level n; k < n guarantees this, and every pair of cells is used infinitely often.
5. **"Modulo null sets".** The matching is only measurable and defined almost everywhere. The equation holds almost everywhere, because the F_i preserve null sets.

## 5. Match with the printed questions

| Question | Text | Answer |
|---|---|---|
| Kun–Tóth, arXiv:2512.17071v1, Question 5.1 (asked by Thornton) | "Is there an essentially free pmp action of F_d such that its Schreier graphing has no measurable perfect matchings?" The authors "expect a positive answer". | **Yes, for every d: answered completely** |
| Kun, arXiv:2106.02013v3, Question 5.1 | "Which finitely generated groups admit a measurable perfect matching in their Schreier graphing of any pmp free ergodic action with respect to any finite symmetric set of generators?" After it: "We do not know any non-amenable group without this property … One wonders if the free group (with respect to the standard set of generators) is an example." | **Partly answered:** the free groups F_d, 2 ≤ d < ∞, do not have this property (standard generators). The generators are ergodic, so the action is ergodic. These are the first non-amenable examples as far as I can see. For other non-amenable groups the question stays open in general; Kazhdan groups have the property (Kun, loc. cit.) |
| N196 (Lyons–Nazarov; Bowen–Kun–Sabok, Question 1.5) | factors of i.i.d. | Not touched: Bernoulli shifts of F_d have perfect matchings. The status of N196 and Theorems 1–3 of the project do not change |

*Remark (own, not in the preprint, not for the sheet).* The same example settles Γ = Δ ⋊ F_d with Δ finite of odd order and the generating set {all elements that are mapped to a standard generator or its inverse}. Let Γ act on X × (Γ/F_d), with X the action of Corollary 2.2. The action is free and ergodic, and a perfect matching gives the numbers m_i(x) of matching edges between the fibres over x and F_ix. They satisfy Σ_i(m_i(x) + m_i(F_i⁻¹x)) = |Δ|. By Theorem 2.1 they are constant, and |Δ| = 2Σm_i, a contradiction. For d = 1 these are the exceptional amenable groups of Theorem 1 on the sheet.

## 6. Provenance and reception

- One human author. The preprint says that an automated assistant found the questions, developed the constructions and proofs, and wrote the manuscript, a machine-checked proof of Corollary 2.2 and the finite checks: *automated assistance disclosed by the author*. Unrefereed; self-archived in a public repository; not on arXiv (22 December 2026).
- I found no objection, erratum or withdrawal, no independent review, and no other answer to the two questions (arXiv, Crossref, web, the works citing arXiv:2106.02013; 22 December 2026, 02:36 PT).
- By the rules of this project the result counts as known (preprint; proof read by two readers).

## 7. Comparison with the first reading

Opened at 02:38 PT, after Sections 1–6 were saved (md5 of that state e00e523928046c2ea4058b4211c1cbc1; since then only the definition of W_n, V_n and the words "of F_d, d ≥ 2" in Section 3 were added). First reading: `catalog/recheck/sweep3_C.md`, Section 1.2.

- **Same verdict, and no difference in the mathematics.** Both find Corollary 2.2 proved, by the same four steps (map (3), summable changes, test against h_n, the sign −1 for ergodicity and freeness).
- *Only here:* Theorem 2.1 for a general base Z (parts 1 and 2, pullbacks), Remark 2.3 and the proof without L²; the argument for the shortest closed word in detail; the comparison of the two files of version 2.0; attempts to refute; own program; the exact texts of the two questions.
- *Only there:* nothing that is missing here. It quotes the file by its place in the repository; I use the address that the author gives for citations.

## 8. Changes made after both readings (02:41 PT)

- Sheet N196: the item "Most recent confirmation of openness", the paragraph "What remains open", one reference. Rebuilt (8 pages, 0 overfull, 0 undefined).
- `paper/fiid-perfect-matchings`: version 1.1 (one sentence in Section 1.5, one reference, version line; no theorem, proof or statement number changed; 21 pages); `REVISIONS.md` (new), `STATUS.md`.
- `catalog/openness/G_prob_comb.md`, block P061-Q4: one dated line.
- For the coordinator: `/tmp/coord/yaml/N196.yaml` (only `status_refs`, one new reference), `/tmp/coord/log/N196.md`, `/tmp/coord/progress/N196.md`.
- Other sheets: N193 and N194 have no sentence on Question 5.1 of Kun or of Kun–Tóth. N195 has no sheet; its index entry cites Kun only for the failure of the measurable Hall theorem, which is correct. Nothing to change.
