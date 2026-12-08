# Revisions — paper/sat-composition

## Revision 1
Written on 2026-12-08 against `AUDIT_paper_1.md` (PASS WITH FIXES: M1–M3, C1–C2, P1–P2) and `AUDIT_paper_2.md` (PASS WITH FIXES:
C1–C4, P1). Both audits were made on revision 0: `main.tex` md5 65669d12a39c74b719f36a23dee34baa, `main.pdf` md5
475212468dabf716fd115f04d8a0c28e, 13 pp. Revision 1: `main.tex` md5 b915598a2a34448d87d7437b828d565f, `main.pdf` md5
ae3de05d31f734c07575ce03a264667a, 13 pp.

Every required fix of both audits is applied with the auditors' replacement text. Where both audits address the same passage,
the texts are merged as stated in the table. The theorem statements, proofs, numbering of all statements and equations, and the
page count are unchanged. The hedge about [LMMN] is unchanged (§1.5 and the end of Remark 7.2).

### Required fixes
| # | Audit, item | Location | New text (in brief) |
|---|---|---|---|
| 1 | Audit 1 M1 | Abstract, sentence "As consequences we obtain …", part before the semicolon | Block M1 verbatim: "for maps other than rotations that extend continuously to an open set V of the circle on which they are unimodular and that have radial limits of modulus less than 1 almost everywhere off V, the criterion \|φ′\| ≤ 1 on V, which sharpens a sufficient condition of Nazarov and Shapiro;" |
| 2 | Audit 1 M2 | §1.3, paragraph after Theorem B | Block M2 verbatim: "For φ other than the identity, whether C_φ is SAT depends only on E and on β restricted to E." |
| 3 | Audit 1 M3 | §1.3, first bullet | Block M3 verbatim: "(take V the interior of the arc J ≠ 𝕋)" |
| 4 | Audit 2 C1 | §1.1, locator of the outline quote | Verbatim: "[NS, Introduction; p. 2 of the authors' preprint dated December 1, 2005]" (was "§1; …"). |
| 5 | Audit 1 C2 = Audit 2 C2 | §1.2, fourth bullet | Identical texts: "[NS, p. 15 of the preprint]" (was "[NS, p. 15]"). |
| 6 | Audit 1 C1(i) = Audit 2 C3(b) | §1.2, last sentence | Identical texts: "… and weighted composition operators on H² [Sa] and on Banach spaces of holomorphic functions [LMMN]." |
| 7 | Audit 1 C1(ii) + Audit 2 C3(a), merged | Remark 7.2, before "We do not know whether this remark is contained in [LMMN]." | Audit 2's S-C3a verbatim, "For \|φ\| < 1 a.e. on 𝕋, where W is SAT, and for φ(0) = 0, where W is SAT if and only if \|φ\| < 1 a.e. on 𝕋, this is due to Salehi Sarvestani [Sa, Propositions 3.1 and 3.2]", followed by audit 1's C1(ii), "; for φ(0) = 0 the equivalence also follows from these propositions together with Corollary 8.2." In audit 1's sentence the repeated citation "[Sa, Propositions 3.1 and 3.2]" is replaced by "these propositions". |
| 8 | Audit 1 C1(iii) = Audit 2 C3(c) | Bibliography, between [Ru] and [Sh1] | Identical texts: new item [Sa] M. Salehi Sarvestani, *Toeplitzness of weighted composition operators*, Math. Anal. Contemp. Appl. 2 (2020), no. 1, 1–8, doi:10.30495/MACA.2020.679850. Bibliographic data verified (see below). Nineteen items now. |
| 9 | Audit 2 C4 | Sentence before Lemma 8.5 | S-C4 verbatim: "For inner functions we use the following partial-sum form of Littlewood's subordination theorem. It is classical: Nazarov and Shapiro quote it as a corollary of Littlewood's subordination theorem (from Littlewood's *Lectures on the Theory of Functions*, Theorem 215) and derive (8.7) below from it [NS, proof of Theorem 3.3]. We include the short proof." |
| 10 | Audit 1 P1 | §1.2, sentence on [WAT] | Block P1 verbatim: "The proofs of Theorems A and B use two lemmas from [WAT], whose short proofs we recall, but not its main theorem; the latter is used only in the illustration after Corollary 8.10." (was "We use two lemmas from [WAT], but not its main theorem."). |
| 11 | Audit 1 P2 + Audit 2 P1, merged | §9, Problem 1, "can decay arbitrarily slowly." | Audit 2's S-P1 verbatim: "can decay arbitrarily slowly: if φ = zG with G outer, \|G\| = e^{−h} on 𝕋 and 0 < h ≤ 1 a.e., then m(E) = 0, so the limit is 0 by Corollary 8.2, while T_n1 = Gⁿ and ‖T_n1‖² = ∫_𝕋 e^{−2nh} dm ≥ e^{−2} m{h < 1/n}, which tends to 0 as slowly as we like for a suitable h", followed by the closing clause of audit 1's P2, ", since \|G\| on 𝕋 can be prescribed." Both audits use the same example (audit 1's u is audit 2's G); audit 2's text contains the lower bound that proves the claim. |

Verification of [Sa] (third-party files in /tmp only): the DOI is registered with the mEDRA agency, not with Crossref, and
resolves through doi.org to the journal's article page. The mEDRA record gives the author (Massoud Salehi Sarvestani), the title,
the journal (*Mathematical Analysis and its Contemporary Applications*), volume 2, issue 1, April 2020, and lists the article first
in the issue. The journal's article page metadata gives pages 1–8, and the article's own header reads "Volume 2, Issue 1, 2020,
pp. 1-8, doi: 10.30495/MACA.2020.679850". In the article PDF, Proposition 3.1 states that W = C_{ψ,φ} is SAT with zero symbol if
|φ| < 1 on the circle, and Proposition 3.2 states that if φ ≠ z, φ(0) = 0, ψ ≠ 0 and W is SAT, then |φ| < 1 a.e. This matches
both audits and the new sentence in Remark 7.2.

### Optional suggestions taken (wording only; no statement, proof or scope changed)
| Audit, item | Location | New text (in brief) |
|---|---|---|
| Audit 1 O2 | Example 8.11, proof of g < π | "because sin x + cos x ≤ √2 < π/2 ≤ (π/2)(1 + cos x)" (makes the use of cos x ≥ 0 explicit). |
| Audit 1 O3 | §9, Problem 2 | "our proof uses the Hilbert space structure mainly through Lemma 3.2, Lemma 3.3 (via [NS, Theorem 2.2]) and the Cauchy–Schwarz inequality in Lemma 4.2" (was "only through Lemma 3.2 and the Cauchy–Schwarz inequality in Lemma 4.2"; corrects the description of the proof in an open-problem remark). |
| Audit 1 O4 | §1.1, definition of WAT | "only" deleted ("If the sequence converges in the weak operator topology, T is weakly asymptotically Toeplitz"). |
| Audit 1 O5 | §2.3, (F1) | "[ABR, Theorems 6.13 and 6.39]" (was "Theorem 6.39"), as in [WAT]. |
| Audit 2 O2 | Proof of Corollary 8.3 | "Since \|φ\| = 1 on V, V ⊂ E, and β = \|φ′\| on V by (8.1);" (was "By (8.1), β = \|φ′\| on V, so V ⊂ E;"). |
| Audit 2 O3 | Remark 8.4(c), end | Added: "This is only a sketch of an alternative proof; Corollary 8.3 is proved above." |
| Audit 2 O4 | `STATUS.md` only | "§1" replaced by "the unnumbered Introduction" in the description of the outline quote. No change to the paper. |

### Optional suggestions not taken
- Audit 1 O1 (Remark 8.4(c), an expanded argument using [NS, Proposition 2.3] and finitely many components of V): it adds an
  argument and a citation. The sketch is labelled as a sketch instead (audit 2 O3).
- Audit 2 O1 (the sentence "The second formula is used in [NS, (16)]." after Lemma 3.1): it adds a statement that no fix needs.

### Build
Three pdflatex passes (stable after the third): no errors, no warnings, no undefined references or citations, no overfull or
underfull boxes; 13 pages. PDF Author "Curated by Paata Ivanisvili", Creator and Producer empty. Auxiliary files removed. The
author line and the acknowledgment line are unchanged.
