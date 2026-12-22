Curated by Paata Ivanisvili

# Paper audit 2 — `paper/averaged-wave-operators/main.tex` (N013)

22 December 2026, 08:55–09:15 PT. Audited version: md5 589bbee4e3a89502b32f40df75ed4efd (27 pages; the same md5 at the beginning and at the end). The report of the other paper audit was not opened.

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 14. All fixes are in `code_audit2/fixes.diff` (md5 2cdabf9f6bef34782900060dcad945af). It applies with `patch -p1`; the result (md5 a318315b99262ff5595b20152771214a) compiles in three runs without warnings, overfull or underfull boxes, 27 pages.

**One reservation, about the number of checks and not about a gap:** the number *three* in Theorem 1 (b), the last sentence of Theorem 1, Corollary 2 and Theorem 6 (i) has been confirmed by one reader only, and that reader is the author of this report (Section 2).

## 1. What was checked, and how

Every step of every proof was derived again from the text of the paper. "Correct" means: complete and correct as printed.

| Statement | Checks before this audit | Result here |
|---|---|---|
| Lemmas 2.1–2.3, Section 2.2 | new form | correct |
| Theorem 1, (c) ⇒ (d) ⇒ (a) (Section 3), with the last sentence of Section 3 (uniform convergence) | two; the last sentence one | correct |
| Section 4 (reduction, Lemma 4.1) | two (with rank 5) | correct |
| Section 5 (dual measure, Lemmas 5.1–5.3) | see Section 2 | correct |
| **Sections 6–8 (rank three: Lemmas 6.1, 7.1, 7.2, 8.1, the stages, the operator)** | **one** | correct |
| Corollaries 2 and 3 | two (Corollary 2 with rank 5) | correct |
| Remark 9.1 | none by a third person | correct |
| **Theorem 4 (Sections 10–14)**: new text, read by its writer only | the method: two | correct, see Section 3 |
| Theorem 5 (Section 15) | two | correct |
| Theorem 6 (Section 16) | two; the number three in (i) one | correct |
| Remark 16.1 | none by a third person | correct |
| Theorem 7, Corollary 8, Remarks 17.2, 17.3 | two | correct |
| Theorem A (Bessonov), short proof | known | correct |

Remarks 9.1 and 16.1 go back to observations in the hostile audit of the target, that is, to the author of this report. The writer has derived them again, and the proofs in the paper are complete.

## 2. Rank three in Theorem 1

- `blind_reconstruction_A.md` proves the criterion with rank ≤ 5. `blind_reconstruction_A3.md` (verdict table marked "final", file of 09:13 PT, md5 849476decfebba7042aece08e6881664) says of (b) ⇒ (c) with rank three: NOT RECONSTRUCTED, "no sign that it is false"; its Theorem 5.6 proves the statement for every r ≥ 3 for a special class (sufficiently lacunary Bernoulli measures), by another method.
- That report nevertheless confirms, with its own derivations, a part of the route of the paper: rank(XU − UX) ≤ 3 if rank(TV − VT) ≤ 1 (Lemma 5.3 (b)), G_μG_ν = 1 (Lemma 5.1 (c)), the formula for Φ* (Lemma 5.1 (a)), and the exact formula without cancellation (Lemma 5.3 (c)). What it does not reach is the lower bound at one scale (Section 6), the choice of α_J, β_J with bounded norms (Section 7), and the sum over the scales (Section 8).
- I found no gap in these sections, neither in the audit of the target nor now, when I derived them again from the text of the paper. This is still one reader.
- **Before the paper is final, a second reader should confirm Sections 6–8 (with Section 4) line by line.** These are about six pages. If this is not possible, the paper has to state Theorem 1 with rank ≤ 5, and then Sections 5–8 have to be replaced by another proof. That would be new text, which needs its own audit.

Points where a second reader should look first: in Lemma 6.1 the constants of Case 3 (the product is 126/125 > 1) and the sign of the product of sines in Cases 2 and 3; in Lemma 7.1 the order of the constants (K; K₁, b, ε; ε₂, c₁, C₃; then ε₁; then L₁), the claim (7.3), and 𝔪_J ≤ Cρ_J in Case II; in Lemma 7.2 the comparison with the conjugation operator; in Section 8.3 that d_m is fixed before j_m, and j_m before K_m.

## 3. The proof of Theorem 4

It is a rewritten form of the proof in `blind_reconstruction_A.md`, with another example for one generation. I derived everything by hand: the matrix of Lemma 10.1, its row and column sums, −22/36 twice for the signed sum, the four conditions for (u, v) and the determinant −2310; the expansion (11.4) with all cancellations of h_{[ℓ−1]}; the weights in Lemma 11.1 (a)–(c); all cases of Lemma 12.1; the equation 𝓛_v = Λ + Ξ_v, the contraction, and the locality estimate (k = 0, 1 ≤ k ≤ r′, k > r′; the induction for Z_r); in Section 14 the replacement of the kernels E_N, the use of (13.3) for ν = 2, the renewal step and the value of λ₁. No gap.

`code_audit2/check_section_10_14.py` is an independent program (the programs of the target folder were not read). Results: Lemma 10.1 exactly; (11.4) for random families up to 2·10⁻¹⁷; on trees with 256 points the iteration of Proposition 13.1 converges, and all numbers 𝔼_n s_n, 𝔼_n s_n* vanish up to 10⁻¹²; the numerator has rank three; the norms of X_n stay near 1; the value −i∫Φ¹_v dr/r tends to the predicted −(π/16)(11/9) = −0.2400 (−0.2332, −0.2441, −0.2444, −0.2513 for the four levels at κ = 5·10⁻⁵); the locality quotient falls below 1. Evidence only.

## 4. Issues (all MINOR; exact texts in `fixes.diff`)

1. **Credit.** Lemma 5.1 (a) is the representation theorem of C. Liaw and S. Treil (*Clark model in the general situation*, J. Anal. Math. 130 (2016), 287–328; Theorem 8.1 in arXiv:1308.3298) for the parameter α = −1: 𝒱f(z) = f(z) + 2∫(f(ξ) − f(z))/(1 − ξ̄z) dμ(ξ). The text was opened, and the two formulas were compared by hand and numerically. The paper has to cite it. New entry in the bibliography.
2. Remark 17.2: the kernel form of (1.4) is elementary and holds for every μ. One sentence says so, so that the reader sees what Theorem 7 adds.
3. Abstract: "it is known that … the conjecture is false" refers to an unrefereed preprint of the same author line. Now: "In an earlier preprint it was shown …".
4. Section 1.2: "agree" → "agree asymptotically"; "of rank three" → "of rank at most three" (μ may have an absolutely continuous part, and then the rank is one).
5. Section 1.3: the Riesz projection is defined; the orientation matters for the two limits.
6. Section 1.3: "It is important" → "It is important for our proof". What happens for commensurable ratios is not discussed.
7. Section 1.3: μ_{1/3} is the classical Cantor measure only up to the factor ½. The proofs do not depend on the scaling (in Step 2 of Section 16.2 only r = 3^{−ℓ} changes).
8. Section 1.4: "only the function m is free" → m is unique up to a bounded function (X₁ − X₂ commutes with U).
9. Section 1.4: the theorem of Bessonov and Kapustin that is quoted for one term assumes that μ has no atoms.
10. Section 1.7: Theorem 6 (i) uses Corollary 3 (ii) besides Theorem 1.
11. Section 8.4: M denotes the number of stages and, in the same paragraph, the multiplication operator (TM − MT). The number of stages is now n.
12. Section 13: e_ℓ denotes integrals of the kernel, but e_n(x) = e^{inx} is fixed in Section 1.7. The integrals are now 𝖾_ℓ.
13. Section 14.2: the estimate of cot(t/2) − 2/t needs |t| ≤ 1; it is said now why this holds (|t| ≤ 20κ).
14. Proof of Corollary 3 (ii): the computation is for r = 2^{−n}; monotonicity gives all r.

## 5. Abstract, introduction, credit

The abstract and the introduction claim nothing beyond the theorems. The paper goes beyond the problem sheet only in Remarks 9.1 and 16.1 and in the last sentence of Section 3, all with complete proofs. The sentence "As far as we know, all theorems and corollaries except Theorem A are new, up to the special cases mentioned above" is fair with item 1. The author line, the pdf data and the acknowledgment follow the house style; there are no remarks on audits or working files.

*Searches of today:* ten arXiv queries (averaged wave operators; wave operators and singular spectrum; commutators and singular measures; intertwining of singular unitary operators; Clark measures and wave operators; truncated Toeplitz operators and commutators; the authors Kapustin and Bessonov) and three web searches, one of them for condition (c). The only new item is that of issue 1.

## 6. Sources

*Opened for this audit or for the record of this morning:* Kapustin 2012 (introduction and Section 4: Theorem 4.3 and its proof support the sentence on rank two, for every singular μ without atoms), Kapustin 2013 (Theorems 3.1, 3.2, 4.4, Corollary 4.2 with its proof: all quoted correctly), Kapustin 2010 (p. 50), Bessonov–Kapustin (Theorem and p. 4), Bessonov (Theorem 1), Cima–Ross–Wogen (Theorem 1.18), Sarason (Section 12), Liaw–Treil (Section 8). *Not opened:* Kapustin 2005, 2015 and Kapustin 2010, Theorems 6.1 and 7.1 (quoted as in the earlier paper, where they were checked), Feller, Mattila, Stein, Kakutani, Wiener, Donoghue, Hytönen, Lacey et al.; I know the quoted statements, and the places in Feller (XI.1), Mattila (Theorem 2.12) and Stein (VII.2) agree with my knowledge of these books.

*Bibliographic data:* all entries except the books of Feller and Stein were compared with Crossref; no error.

## 7. The dated note for `paper/almost-intertwiners-singular`

The text prepared in `STATUS.md` agrees with the theorems of this paper. Its sentences on rank three depend on Section 2 above. In addition, line 116 there ("it may happen that exactly one of the two averaged wave operators exists") should get the words "or that both exist and are different (see the note at the end of Section 1.5)".
