Curated by Paata Ivanisvili

# Paper audit 2: "The smallest volume of bodies of constant width in high dimensions"

Audited: `main.tex`, md5 81225c3b2a2e849a8009b23e6e79c046 (draft 1, 14 pages), the same at the start (04:52 PT) and at the end (05:28 PT), 22 December 2026. The report of audit 1 and its folder were not opened.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 1, MINOR 12.** All five theorems are correct as stated and completely proved. No proof needs a change. The one MAJOR point is an "open problem" at the end that is not open.

`code_audit2/fixes.diff` (md5 66c3d88a8c4586b1eadcecc04dea6f02) contains all 13 fixes. It applies with `patch -p1`; the result compiles in 14 pages without warnings.

## 1. The theorems

| Statement | Proof complete and correct | What I checked in particular |
|---|---|---|
| Theorem 1.1 (limit) | yes | The volume of the unknown completion L is bounded by that of the set of all points at distance ≤ 2 from the product set; nothing is assumed about L. From kn to all N by Lemma 3.3, without monotonicity. |
| Theorem 1.2 (0.7919…) | yes | Holds for every body with n > 4·10⁴; independent of Theorem 1.1. |
| Theorem 1.3 (formula) | yes | The infimum is over all n and K. "≤" for every K and t by k → ∞ in (3.2), and this uses Theorem 1.1; "≥" by the minimizers K_n. |
| Theorem 1.4 (sphere) | yes | All w ∈ (0,π), including π/2. For w > π/2 only polars are used, no completion. |
| Theorem 1.5 (symmetric bodies) | yes | (a) for ties, odd blocks, blocks of size 1; (b) uniformity in K; (c) passage to the hyperplane. |

**The places named in STATUS.md, and the other statements with one check or none**

- *Lemma 2.2.* Every set of diameter 2 lies in a complete set, and in Rᴺ every complete set has constant width, for every N (Meissner N = 2, 3; Jessen all N; Chapter 7 of [MMO19], Section 7.2). P has diameter exactly 2, as needed.
- *Lemma 3.1.* Correct. 2 is an interior point of [R,∞), so the supporting line exists; 1+β(s−2) ≥ 0 follows from v ≥ 0. 4√(πt) ≤ 4.632√n, and 1+4.64√n ≤ 6√n for n ≥ 1.
- *Remark 3.4 (not on the sheet).* **Proof complete and correct.** (1+4.64√n)/√(πn) decreases from 3.182 (n = 1) to 2.618, so 4 is allowed.
- *Lemma 4.1 (new proof).* **Correct.** All coefficients recomputed with fractions: constant 4.270933…, h: −1.4784, |p|²: exactly 0, |q|²: 0.594. At h = 0.99 the bound is 3.99532 < 4.
- *Lemma 4.2, Proposition 4.3.* Correct: injectivity of (λ,u) ↦ λS(u), Jacobian, E = −E, spectral gap n−1, Chebyshev.
- *Remark 4.4.* (1) 0.7985 confirmed (0.79851 at α = 0.574, β = 0.268). (2) Correct after fix 4.
- *Lemma 5.1.* **Correct.** A second argument without [HW21]: by the definition, L has constant width τ if and only if L* has constant diameter π−τ. So (i) and (ii) follow from "constant width w ⟺ constant diameter w". This is [Las20, Theorems 2 and 3] for w < π/2, and for w = π/2 it follows from K = K*.
- *Lemma 5.2 (new proof).* **Correct**, with all three ranges of s and the constant 10(N+ℓ+1)².
- *Lemma 6.1, Proposition 6.2 with the subspace V.* **Correct.** Q may leave V; only ⟨P+Q,w⟩ ≤ |P+Q| is used.
- *Lemma 6.3 (new lower bound).* **Correct:** (6.6) from the concavity of the reciprocal gaps, the count in |T|, the last position of a block is always single, (6.7), the order of the choices of m, M and n.
- *Lemma 6.4.* Correct. The source states (5), (6) and Remark 1 in the form used here.
- *Section 6.4 (c).* Correct; a shorter proof is in Section 4 below.

## 2. The number 0.89071…, own interval arithmetic

`code_audit2/r0_interval.py`: integers scaled by 10⁴⁰, every root rounded down and up, no floating point.

- 8x⁶−76x⁴+54x²+1 is positive on [0, 0.89071] and negative at 0.89072. Its least positive root is 0.890711585012455333905490…
- The maximum of ½(a^{2/3}+b^{2/3})^{3/2} over A lies in [0.8907115850124553339054906, 0.8907115850124553339054908]. The lower bound comes from a point of A, the upper bound from a triangle that contains A (Hölder). An independent branch and bound over the whole arc gives [0.89071158, 0.89071169].
- Exact elimination: the maximum is a root of this polynomial.
- r(M_n) from exact sums: 0.89338, 0.89098, 0.89078 for n = 100, 1000, 4000.

## 3. Findings (all in `fixes.diff`)

**MAJOR**

1. *Section 7, (4).* The paper asks whether M_n has the smallest volume among the bodies invariant under all permutations of the coordinates. The answer is no, already by results quoted in the paper. The symmetries of a regular simplex that fix one vertex permute an orthonormal basis; so U_n, suitably placed, belongs to this class. |U_2| = 2.819… < 2.981… = |M_2|, and |U_3| = 0.802…κ₃ < 0.879…κ₃ = |M_3|. The fix states this and asks for the minimizers. (The answer is no for every n ≥ 2, see Section 4.)

**MINOR**

2. *Section 1.3.* "M_n has the same property": say in which class.
3. *Section 1.4, Theorem 1.5.* "the normal of K at X": K can have many normals at X. The proof uses the direction of the gradient of log gap_G. The set of ordered vectors is named C.
4. *Remark 4.4 (2).* 0 is not the centre of the smallest ball of M_n, but Section 4 takes the origin there. The centre has distance ≤ 2√(2/n) from 0, so the conclusion holds; one sentence added.
5. *Section 5.1, proof of (i).* [Las20, Theorem 2] should be [Las20, Theorems 2 and 3].
6. *Section 1.3.* Danzer's conjecture for n = 3 is also refuted by [Pry26, Corollary 2].
7. *Section 1.2.* Reference for "no earlier improvement": Artstein-Avidan and Florentin, arXiv:2505.09200v3, Section 6.3.1, call Schramm's bound the best known one.
8. *Section 1.3.* Missing related work: Falcó and Myroshnychenko, arXiv:2608.05125 (August 2026), minimal area among group-invariant bodies of constant width in the plane.
9. *Section 1.3.* "Question 1.3" without a citation can be read as a reference to this paper: "the question quoted above".
10. *Section 1.2.* The case w = π/2 was a conjecture of Bezdek (see [HPS26, Section 1]).
11. *Section 1.3.* [ABPR25] proves more than is said: ½|M_{n+1}| ≤ |U_n| ≤ ½(n+1)|M_{n+1}|.
12. *Bibliography.* Full title of [Pul26]; date of [Wan26], version 2: 29 October 2026.
13. *Language.* Abstract, "More precisely"; after Theorem 1.3, "these bounds are arbitrarily close".

## 4. Optional changes (separate patches, to be applied after `fixes.diff`, in any order)

Both compile without warnings, alone and together. By the rules they need a second reader before they are used.

- **`optional_short_c.diff`** (md5 a95b7babed1faf9c61b9b96ce4ae4c90): a proof of Theorem 1.5(c) in eight lines. A body with the symmetries of a regular simplex is, in suitable orthonormal coordinates, invariant under all permutations of the coordinates. So the lower bound in (c) is the case of one block of (b); the upper bound for U_n is in [ABPR25]. The subspace V, (6.8) and the body K′ are no longer needed. I recommend it. If it is not used, the exact inequality Φ(K) ≥ Φ(U_n) in every dimension, proved in Section 6.4, deserves a place in Theorem 1.5.
- **`optional_Mn.diff`** (md5 87b50ed2984437de576150199b245acc): a remark with complete proof. For every n ≥ 2, M_n is not even a local minimizer among the bodies invariant under all permutations. For normals in the open positive orthant the boundary is a sphere of radius √2, and opposite to it a sphere of radius 2−√2. A small odd symmetric change of the support function moves the first part inwards and the second outwards; the first variation of the volume is (2^{(n−1)/2} − (2−√2)^{n−1})∫φ < 0. The formula was checked for n = 2 (numerically) and for n = 3 (against the volume formula (A.1) of [ABPR25]). This answers the question in (4) of draft 1.

## 5. Literature and house style

- *Opened and compared:* Schramm 1988 (reprint; both problems word for word, p. 181); arXiv:2405.18501v2 (Claim 3, (5), (6), Remark 1, Claim 6); 2406.18428v2 (Question 1.3 word for word, Theorem 1.4 and the remark after it, Danzer on p. 3); 2606.30960v2 (Theorem 1.1, the sentence on the limit); 1905.09098v2 (Theorem 1, Lemma 2.3); 2004.10110v2; Hexagon 2612.02091v1, 2612.02994v1 (Theorem 1, Corollary 2), 2610.00650v2 (Theorems 1.1 and A.1); Zenodo records of [Liu26] and [Pul26]. The proofs in the unrefereed texts were not checked; the paper marks them as unrefereed.
- *Not opened:* Jessen, Jung, Federer, Schneider, Gardner (standard statements), [MMO19] (table of contents and chapter summary seen). Bibliographic data compared with Crossref.
- *Searches,* 04:58–05:20 PT: arXiv (16 queries, 140 texts, all titles since 2024 read), Hexagon, Zenodo and DataCite, World Research State (12 382 texts), citations of the source in Semantic Scholar (OpenAlex gave no answer), web. New texts of 2025 and 2026 on small volume concern n = 3 and 4 (Nishioka, Jiang, Liu, Wang), conditions for minimizers (Duan and Zhang, arXiv:2610.38257), the plane (item 8) and the sphere ([HPS26], [Rad26], [Pul26]). **None proves the existence of a limit or improves √3−1 in high dimensions.** "New as far as we know" is justified.
- *Abstract and introduction* claim what is proved, not more. The paper goes beyond the sheet in Remark 3.4, in the factor 6√n (the sheet has 8n), in the explicit Proposition 4.3 and in Remark 4.4 (2); all four are proved.
- *House style:* author line and PDF author "Curated by Paata Ivanisvili"; the disclosure sentence exactly once; no other products or companies, no e-mail addresses, no internal words; all references cited, no undefined references, no overfull lines.

## 6. Files in `code_audit2/`

`fixes.diff`, `optional_short_c.diff`, `optional_Mn.diff`; `r0_interval.py` (Section 2); `lemmas_general.py` (Sections 3 and 4 of the paper), `section4_bodies.py` (Lemma 4.1 for M_n up to n = 50 000), `sphere.py` (Section 5), `symmetric.py` (Section 6, U_n against M_n, open problem (4)); outputs in `.txt`. Apart from Section 2 and the fractions for Lemma 4.1 the programs are floating point and evidence only.
