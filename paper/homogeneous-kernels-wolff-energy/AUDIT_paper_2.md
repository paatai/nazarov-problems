Curated by Paata Ivanisvili

# Paper audit 2 — `paper/homogeneous-kernels-wolff-energy/main.tex` (N056)

Audit: 22 December 2026, 08:55–09:16 PT; final. Audited version: md5 63da7878e1b57bd3c8294f5d276ff497, 797 lines, 16 pages. (The order named md5 ad2864c5281d3d9995d86b022747ff92; the coordinator confirmed that the version of 08:52 PT is the one to audit.) The files of the other auditor were not opened. I am the author of the blind reconstruction of the target; so I knew a second proof of Theorem 1.2 and Proposition 1.5.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 1, MINOR 5. All statements are correct as printed, and all proofs in the text are complete. The major point is not an error: for 1 < s < 3 Theorem 1.2, and for 1 < s ≤ 3 Proposition 1.5, are not proved in the paper but quoted from an unpublished companion paper.

| File in `code_audit2/` | Content | md5 |
|---|---|---|
| `fixes.diff` | the five minor fixes, against the audited `main.tex` | see Section 7 |
| `selfcontained.diff` | the repair of the major point, on top of `fixes.diff`; **it needs a second check** | see Section 7 |
| `check_formulas.py`, `.txt` | numerical evidence only | |

Both patches were applied with `patch -p1` to a copy and built three times: no warning, no undefined reference, no overfull or underfull box; 16 pages after the first patch, 17 after both.

## 2. Statements that had only one check, or none, before this audit

| Statement | Result of my line-by-line check |
|---|---|
| Lemma 2.2 (new proof by Gaussian functions) | proof complete and correct. I also derived the formula in another way (Section 3) |
| Lemma 2.3, formula (1.9) | correct |
| Proposition 1.4(a), closed form (1.4) | proof complete and correct |
| Proposition 1.4(b), Lemmas 3.1–3.3 for the explicit kernel | proofs complete and correct |
| Corollary 1.3 | proof complete and correct (Mattila, Theorem 6.9(1), has the constant 2^s, which is harmless) |
| Lemma 5.1 (partial sums of the power series) | proof complete and correct |
| Lemma 5.2, Proposition 6.3 (two-sided comparison) | proofs complete and correct |
| Lemma 7.3 (growth, short proof) | proof complete and correct; it uses s > 1 |
| Section 8.5 (1 < s ≤ 3) | correct, given the quoted results |

## 3. What was checked

- *Section 2.* Funk–Hecke and Plancherel in Lemma 2.1; Fubini in Step 1 of Lemma 2.2 (the bound 6|y||z||y−z|^(−2), 2 < d); the decay of j_l and j_l′ and the strip −(d−3)/2 < Re ζ < 1 (this needs d ≥ 4); evenness of |k_l(iτ)|²; integration by parts and Hecke's identity for Re ζ < 0; the continuation to ζ = iτ, where the pole of Γ(−ζ/2) for l = 0 is cancelled by ζ. In Lemma 2.3 the algebraic identity and the three cases l = 0, l = 1, l ≥ 2 near τ = 0. *Second derivation of Lemma 2.2:* E = ∂_t² log(2cosh t−2c) = Σ_n c^n e_n(t) with ê_n(τ) = τ²2^(n−1)|Γ((n+iτ)/2)|²/n! > 0. This shows the positivity in every dimension at once, and the sum over n agrees numerically with the closed formula.
- *Section 3.* Heron's formula and the vertex sum; the two cases of Lemma 3.2(a) and the exponents in (b)–(d); mollification (s > 2, d > 2); the sum over the odd powers with absolute convergence.
- *Section 4.* Rigidity, compactness, the three kinds of pairs, measurability, the constants; the passage to 𝒬 in Corollary 4.4 (only t ≥ δ, |y−x| > ϱ_0δ).
- *Sections 5, 6.* The cancellation between the two vertices of the shortest side, concavity of the sine, the third vertex; the sine of the angle as a metric on lines, the number C/ϑ of balls, bounded overlap, 40ϑ/7 < 6ϑ; the sum over k with the factor 2^(−k).
- *Section 7.* Order of the constants: C_0, ϱ_0, C_1 depend on d and s only, then n is chosen. W_δ(ν) < ∞ before the absorption.
- *Section 8.* Invariance of J under the inversion; the radial exponent ε_* in (8.3); dominated convergence for the sum over k; the regularization and its limit; Fatou's lemma; uniqueness.
- *Quotations.* Both companion papers were opened: `riesz-square-function` (md5 b8ca2dae…, final): Theorem 1.4(b), Corollary 1.3(a), (1.2), (1.3), (1.5), Lemma 2.1, Proposition 6.3 are quoted correctly. `square-function-riesz-all-odd-kernels` (md5 2d6f9cfb…, draft 1): Theorem 1.4, Section 5 and the ranges are quoted correctly; the numbers must be compared again with its final version. The quotation from arXiv:1604.02014, p. 3, is exact, including the italics. [CP16, Theorem 1.1] and its use of the Wolff energy (Section 5 there), [JNT18, Sections 1.1, 1.4, Theorems 1.3 and 3.1]: checked at the source. Volumes, years and pages of nine references: compared with Crossref, correct.
- *House style.* Author line, `pdfauthor`, the Acknowledgments sentence (once): correct. There is no sentence that calls the result unchecked; only `STATUS.md` still has the word "draft".

## 4. MAJOR

**M. Dependence on an unpublished text.** Section 1.2 says "For 1 < s < 3 this is [RSF, Theorem 1.4(b) and Corollary 1.3(a)]. So it remains to prove Theorem 1.2 for s > 3", and Section 8.5 takes the kernel, its size and the sign of its multipliers from the same companion paper. A referee cannot check this part of the two main statements.

*Repair (`selfcontained.diff`, mine).*
1. **Theorem 1.2 for 1 < s < 3 is reduced to the case s+2 > 3 in ℝ^(d+2).** The inequality of Proposition 7.2 is applied to the product of ν with the Lebesgue measure on [0,L]², divided by L², and L → ∞. The new measure has growth of order s+2; its Wolff energy is at least cL² times the one of ν, up to scales r > L/2; and ∫_(ℝ²)K′_lm(u,w)dw is a combination of the kernels K_(l′m′) with odd l′ ≤ l. The boundary of the square costs O(L). So Proposition 7.2 holds for all s ∈ (1,d)∖ℤ, and the proof of Theorem 1.2 needs no case distinction. Length: 30 lines. No new kernel is needed.
2. **Proposition 1.5 is stated for 3 < s < d only.** This is the range in which the question of Section 1.4 arises. The case 1 < s ≤ 3 stays as a short remark in Section 8.5 with the reference to the companion paper; it is not used.

After this change all theorems, propositions and corollaries depend on published sources and on the text itself. (The equivalence in Section 1.2 uses Theorem 1.1 of arXiv:1604.02014 for the known converse; see also the published [JN19, Appendix A].)

*Why not the version of my blind reconstruction (its Section 7)?* It proves the positivity of the kernel of order s for 1 < s ≤ 3 and gives D = 1 there, but it needs about one page of new material and a second kernel. The reduction is shorter, uses only what is already in the paper, and D = 1 for 1 < s < 3 can still be quoted as a known sharper statement. The proof for s > 3 in the draft (explicit kernel, partial sums of the power series) is shorter than mine and should stay.

*Section 4* could be replaced by [JNT18, Theorem 3.1] and a mollification (blind reconstruction, 7.5). I advise against it: the present proof is complete, and it gives the truncated form directly.

## 5. MINOR (all in `fixes.diff`)

| No. | Place | Fix |
|---|---|---|
| m1 | Section 4, after Proposition 4.1 | Credit: "Similar results are …" is too weak. [JNT18, Theorem 3.1] is an inequality of this kind with one function uφ(\|u\|) and all t > 0. New wording; the origin of the proof is named as before |
| m2 | Section 1.5 | "are new for the other pairs, and so are Propositions 1.4 and 1.5" can be misread; "and Propositions 1.4 and 1.5 are new" |
| m3 | Section 1.4 | the reference to the formula with G is used for general odd polynomials F: "this is seen as in …, with F in place of G" |
| m4 | Section 8.4 | ψ is not continuous at (0,e): "and by continuity everywhere except at (0,e)" |
| m5 | Section 1.5, (1) | "For s > 3 we do not know …": the restriction is not needed |

## 6. For the coordinator

1. `selfcontained.diff` contains a new argument (the reduction). It was checked by me only; the *statement* (Theorem 1.2 for 1 < s < 3) is verified in the target. A second reader should check the "Proof for 1 < s < 3" in Section 7, one page.
2. Outdated sentence in another paper: `paper/riesz-square-function/main.tex`, line 252 (Section 1.8), calls "the intermediate problem of [JN16, p. 3]" open for the pairs that are left. It is solved here for all non-integer s. Also line 212 of `paper/square-function-riesz-all-odd-kernels/main.tex` (draft) names this question only for positive pairs; a reference to the present paper would be useful there.
3. `STATUS.md`: "draft 1, before the paper audits" is to be changed at the merge.

## 7. md5

`main.tex` (audited) 63da7878e1b57bd3c8294f5d276ff497; after `fixes.diff` f49a3d10341e7870d87f60084d322913; after both patches a6f252f4e2a48b1506be32979dde9cbe. `fixes.diff` 7b7caa4065f44f0cb0f9e50f9ad7930b; `selfcontained.diff` 470ae5c86cf966ab9156c35355327e32.
