Curated by Paata Ivanisvili

# Revisions of `paper/saw-maximal-paths-plane`

## Final version, 22 December 2026, 15:10 PT (28 pages)

`main.tex` md5 d475afc023d91ff6691195e13e8b6632. No theorem was changed. Proposition 6.1 has one more hypothesis, which holds wherever the paper uses it, and one step of its proof has a new paragraph. The other changes are single words, phrases or short remarks.

**Audit 1 (`code_audit1/fixes.diff`, applied)**
- Proof of Lemma 11.5, last sentence: "their *total* probability is at most …" (MINOR 1). For given S and ω′ the bound is needed for the sum over all possible ω.

**Audit 2 (`code_audit2/fixes_from_1333.diff`, applied)**
- Section 6.3, proof of Proposition 6.1, third fact on the set N (MAJOR 2). The old text proved that N ∪ f does not separate Ω from f′. The next sentence needs this for the closed set N̄ ∪ f̄, which also contains the open sites on the boundary of N. The example in `code_audit2/closure_gap.py` satisfies the three old facts, but not the next sentence. The new paragraph proves the statement for the closed set: a separating closed curve with the smallest number of open sites has at most one of them, so it contradicts (H2) or the cut condition (6.4). The wording is the shorter one of the author (`code/fixes_author.diff`).
- Section 1.5: "as far as we can tell" (MINOR 3).
- Section 1.4, Part I: "We join only ends of parts that are not yet connected with each other" instead of "ends of different pieces" (MINOR 4). In the proof of Theorem 3.2 the word "piece" has a narrower meaning.
- MAJOR 1 was already repaired in draft 1; see below.

**Found at the merge** (by separate readers of the merged text; both audits had missed these points)
- Section 6.1: "If ∞ ∈ E, then we suppose that Ω surrounds J." Without this hypothesis Proposition 6.1 is false. Example: J runs through the boundary sites of [−10,10]², E is the outside, all sites of E are open except for those with x₂ = 0, Ω lies far above J, and the only open sites on J are (0,10) and (0,−10). Then no open path in E leads from (0,−10) to Ω. The paper uses the proposition in Section 6.4 and for J₁ in Section 7.2, where E is bounded, and for J₂ in Section 7.2, where Ω surrounds J₂; this is now said there.
- Section 6.3: a foot φ_v lies in N *except for its two ends* (before: "in N ∪ f except for v"). The proof of (6.4) uses that a foot has only one point on f.
- Proposition 6.1: the exceptional ends x₀, x₁ may lie on J, and the other ends of their pieces lie on J. Without the second condition a piece that consists of x₀ only is a counterexample.
- Section 6.3, wording: N is bounded; where the separating curve ζ and the additional arc run; the boundary curves J_i can contain edges of the lattice, but chords meet edges only in sites; the case of two feet that meet is announced before it is treated.
- Section 2.1: which data decide whether s can be changed in Q. The old list did not contain the first site of s. This matters only if the first site lies in the interior of Q and its block can be attached in two ways, or if s lies completely in the interior of Q; the paper never uses such a case.
- Proof of Lemma 2.2: every Q_j contains a site of s, so s has at least bk sites. Section 5: a site belongs to *at most* |B_M| of the balls in which s can be changed.
- Theorem 6.3 (1): s′ and s have the same steps between sites outside of Q (before: only one inclusion; Section 7.3 uses equality, and the proof gives it); the same words were added for t′ in Section 7.3.
- Conventions: a partition of Z² into squares is always a grid. Section 8.1: in a filling a path and the reversed path are not distinguished.
- Section 9.2: k ≥ 0 in the estimate for closed curves; R and t₀ are integers; in the remark after Lemma 9.2 the square Q contains no end of s. Proof of Lemma 10.1: p′ < 1.

**Newer results for d ≥ 3**
- Section 1.2: "For d ≥ 3 and p_c ≤ p < 1 this paper does not answer the question (1.1); for p = p_c it contains no result" instead of "the question is open … we have no result", and the title of Section 1.6 is "What this paper leaves open". Reason: some of these cases have been proved in the meantime (Theorem 6 on the sheet N210 for P(max) ≥ 1 − q₀(d), Theorem 7 for large d and P(max) at and slightly above p_c). The new results are not mentioned in the paper.

## Draft 1, 22 December 2026, 13:33 PT (27 pages)

`main.tex` md5 09e4df4c89555cd9ca7bc4cccb11b0ec. Both paper audits read this version.

Changes against the draft of 13:26 PT (md5 26e27f23627ff5658d31a373934c1825), which was in this folder when the audits began: Section 11 no longer quotes the estimate (5.1) of Grimmett and Marstrand for two sites at any distance, because this form is false. Lemma 11.1 (local uniqueness in two concentric cubes) with a complete proof replaces it, and Section 11.2 uses cubes with a common centre. One sentence of Section 1.4 was adapted. Both audits checked the new text; this settles MAJOR 1 of audit 2.
