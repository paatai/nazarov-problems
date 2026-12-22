Curated by Paata Ivanisvili

# Paper audit 2: paper/reflectionless-first-variation, draft 1

22 December 2026, 10:11–10:31 PT. Audited: `main.tex` md5 68fc8b58a04b61cd1a7a74d637ae833b (812 lines, 17 pages). The file did not change during the audit. The files of the other auditor were not opened before this report was finished.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 6.** `code_audit2/fixes.diff` (md5 5b845db8b8e125ce6a220b45b682810c, 7 replacements) applies with `patch -p1` and compiles without warnings; 17 pages.

## 1. Proofs, read line by line

| Statement | Result | What was derived again |
|---|---|---|
| Lemma 2.1 (monotonicity) | correct | the divergence of Z_r, both signs, the limit of the cut-offs with the boundary cases ρ = r₁, r₂. Numerical test: three weighted half-planes in ℝ⁴ with a first variation ≠ 0, both sides of (2.10) are 4.76641 |
| Lemma 2.2 (compactness) | correct | (i) the telescoping sum with (2.2); (ii) the product of a pointwise bounded limit and a weak-* limit; the null set S |
| Theorem 1(a), Section 3 | correct | (3.1), (3.2) (also numerically), Green's formula (3.4) with all signs, the term at s = s₁, the two shells, the scaling of D and φ, the blow-down |
| Theorem 1(b)–(d), Section 4 | correct | the push-forward argument for θ(u); the contradiction in (c), with constants that depend only on d, n, c₀, C₀, c₁, C₁ |
| Theorem 2, Section 5 | correct | every step; see Section 2 |
| Corollaries 3 and 4 | correct | the restriction of −hV + β to S; Hölder; [HC, Theorem 4(i)] |
| Theorem 5, Section 7 | correct | (7.1); Lemma 7.1(i)–(iii) with absolute convergence for n ≥ 2; μ_{x,r}(A+τx) = μ_{x,r′}(A); the potential of the cross-section |
| Theorem 6, Section 8.1 | correct | (8.1), (8.2), (8.4), the continuation in Step 3 with the pole at ζ = −1 for l = 0, the signs of κ₀(0) and κ₂(0) |
| Theorem 7, Section 8.2 | correct | (a) with (8.7), (b) with the antisymmetry in x and y, (c) |

## 2. Points for which `STATUS.md` asks

- **Section 5 as a merge of two proofs: complete and correct.** The junctions: (5.1) needs only Theorem 1(c). Lemma 5.1(i) gives the vector e, and the class 𝒳 is closed under rescaling at points of S(ν) and under limits. Lemma 5.2 uses (2.10) for W on all of ℝ^d and the upper bound in (5.3). The point y in Lemma 5.3 lies in supp λ = S(ν), so Lemma 5.1(ii) applies to it. (5.6), the flows and Lemma 5.4 use only (5.5) and dim L₀ ≥ n−1. Lemma 5.4 uses Theorem 1(b) with constants that depend on ν; this is allowed and is now said (fix 3).
- **Section 8.1, Step 3, all degrees l ≠ 1 and all τ: complete and correct.** Formula (8.3) agrees with direct quadrature of the kernel (1.8) for (s,d) = (2,5), (2.5,5), (3,7), (1.5,3), l = 0, 2, 3, three values of τ and three pairs (α,β), up to the error of the quadrature (at most 2·10⁻³).
- **Lemma 7.1(iii), potential up to an affine function: complete and correct,** and this is enough for [HC, Theorem 3(i)].

*Statements with one check so far:*

- **List (1.6), Section 7.3: proof complete and correct.** Also by computer from (1.3): (1.4) for d ≤ 400, (1.6) for d ≤ 200.
- **Remark 6.2 (polyhedra): correct after fix 4.** The draft uses two facts without saying so: the tangent space of Σ is parallel to P almost everywhere on Q_P, and Theorem 2 is applied on balls, because |δV| is only locally finite.
- **Remark 6.3 (one minimal component; minimal cones): proof complete and correct.**
- **Theorem 7** is not on the sheets. Its proof is complete and correct; it was checked twice before.

## 3. Citations

- *[Flat], [HC], [RSF]:* the three md5 values of `STATUS.md` are the current ones. All numbers were compared with compiled copies, and the statements were read: [Flat] (2.3), Lemmas 2.1, 2.2, 3.1, Corollary 3.5, Theorems 1, 3, Sections 2.1, 8.3; [HC] (F7), (3.4), (5.2), (5.6), Proposition 2.1, Lemmas 2.3, 2.4, 5.2–5.4, Proposition 5.1(i), Theorems 3, 4(i); [RSF] (1.2), (3.3), (3.7), Theorem 1.2, Corollary 1.3, Sections 1.8, 3.2. They contain what is used, with the hypotheses used. [HC, Lemma 5.3] holds for all 2 ≤ n < d, as the paper says.
- *Opened:* arXiv:1507.08329 (the quotation is exact; Proposition 3.1), 1307.1156 (Proposition 8.5), 2607.16457 (Question 4.10 and the remark after it), 2609.32179, 2501.13869 (Theorem 1.1), 2010.08723 (abstract and introduction). The descriptions are right.
- *Data:* All72, Cho90, DeM21, EGM25, Fed70, JN14, JN19, Mat95, MMV96, NToV14 and UR26 agree with Crossref, DataCite or Numdam, CLL26 with arXiv. For [Fed70] Crossref has the pages 767–772; 767–771 is the usual citation. Not compared: DS93, and volume and pages of Tol26 (both as in the final paper [HC]). Not opened: [Cho90, Lemma 2] and [Mat95, Corollary 2.14] (standard).
- *Novelty:* one web search found no work on the first variation of supports of reflectionless measures. The search interface of arXiv gave no answers today, so this search is weak. The wording "as far as we know" is appropriate.

## 4. Claims, credit, form

Abstract and introduction claim nothing beyond the theorems. The open range 2 ≤ n ≤ d−2 is named in the abstract and in Sections 1.1 and 1.8, and the theorem for n = d−1 is quoted, not claimed. Theorems 1–6 and the corollaries agree with the sheets N051 (Theorems 6, 7) and N052 (Theorem 5). Author line, pdfauthor and disclosure sentence are right. No overfull lines; all pages were looked at in reduced size.

## 5. Issues (all MINOR; old and new text in `fixes.diff`)

1. Proof of Lemma 5.1(ii): (2.9) is about the total variation; (5.2) needs the formula for δV_{a,r}(Z) before it.
2. Proof of Lemma 5.1(i): "In the same way 0 ∈ S(ν)" is not the same argument. The reason is x ∈ S and (P7).
3. Lemma 5.4: say that the constants of the weight depend on ν.
4. Remark 6.2: two missing reasons, see Section 2 (two replacements).
5. Section 1.5: "𝖡_s of [RSF, (1.2)]" is not the notation there; it is B_x(y,z) for x = 0.
6. After Theorem 1: the sentence on (c) is hard to understand; it now names the order r^{n−1}.
