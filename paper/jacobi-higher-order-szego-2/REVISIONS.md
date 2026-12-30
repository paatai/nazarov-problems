Curated by Paata Ivanisvili

# Revisions — paper/jacobi-higher-order-szego-2

## Version 2 (22 December 2026, 13:54 PT): new Section 8, "Coefficients in ℓ⁶ and zeros of arbitrary multiplicity"

`main.tex` md5 6154e1c9de505107c4d39512005e54c4, `main.pdf` md5 db3612bdde85b55e5aed7240ec6b2450, 26 pages, 22 references. Version 1 is kept as `main_v1.tex`, `main_v1.pdf`.

**New.** Theorem 5 (circle: for α ∈ ℓ⁶ Lukic's modified conjecture is true for all multiplicities), Proposition 8.1 (ℓ⁶ cannot be replaced by the intersection of all ℓ^p, p > 6), Theorem 6 (line: exact condition for zeros of arbitrary multiplicity in (−2,2) if A(±2) ≠ 0 and dj ∈ ℓ⁶), Corollary 8.2 (A = x⁶ in p_n, q_n). Theorems 5 and 6 are Theorem 15 of the sheet N149.

**Unchanged.** All theorems, lemmas and proofs of version 1. Numbers up to Section 7 are the same. The former Sections 8 and 9 are now Sections 9 and 10; so Proposition 8.4 of version 1 is Proposition 9.4, and so on.

The section was read by two auditors independently, before the merge: `AUDIT_paper_v2_1.md` (0 fatal, 0 major, 4 minor) and `AUDIT_paper_v2_2.md` (0 fatal, 0 major, 6 minor), both ACCEPT WITH FIXES. Both found all statements correct and all proofs complete, also in the four places that go beyond the verified files (order ½m_ω in (8.1), remark after Theorem 6, Corollary 8.2, direct proof of Proposition 8.1).

| Item | Place | Change |
|---|---|---|
| 1-V1 | after Proposition 8.1 | For small c₀ the proposition is contained in Theorem 6(a) of the first paper. The direct proof stays. |
| 1-V2 | known results in Section 8.1 | Du's Theorem 5.9 is cited as a result of a preprint. |
| 1-V3 | known results in Section 8.1 | Lukic 2016, Theorem 1.1 (one critical point, any multiplicity, first difference in ℓ²) added. |
| 1-V4 | after (8.4) | "we have" inserted. |
| 2-1, and 1, Section 5 | title, abstract, Sections 1.1, 1.2, 1.3, 1.5, 1.6, 1.7, bibliography | Adapted to the new section. Where both auditors propose a text (abstract, 1.2, 1.7), it is that of audit 1. The reference to the problem sheet in Section 1.7 is replaced by Theorem 6. |
| 2-2 | Section 8.3 | "From now on a weight is …" → "In the rest of this section …". |
| 2-3 | Proposition 8.1 | w is defined as in Theorem 1. |
| 2-4 | Sections 8.1, 8.2, bibliography | Exact places in Yan 2018 (numbering as on arXiv) and in Breuer–Simon–Zeitouni; [Pi] is an unrefereed preprint. |
| 2-5 | Section 8.5 | The sets ℰ_ω are now used for sequences on ℤ. |
| 2-6 | after Theorem 6 | The last condition in Theorem 2(iii) can be replaced by b₂(S)dj ∈ ℓ⁴ (because B(dj) ∈ ℓ³). |

**Where the audits differ: the title.** Audit 1: the old subtitle "zeros of multiplicity at most four" may stay. Audit 2 and the author of the section: it should cover the new results. Now "zeros of higher multiplicity". The first paper cites this one without the subtitle.

Read by one person only (the author of audit 2, who did the merge): the new paragraph at the end of Section 1.3, the pointer in Section 1.5, the paragraph "Coefficients in ℓ⁶" in Section 1.6, the new sentence in Section 1.1, the title, and items 2-2 to 2-5. They contain no new claims. Item 2-6 was also found by the author of the hostile audit of the target (`audit_hostile_A3.md`, remark O1).

## Version 1 (22 December 2026, 12:35 PT): answers to the two paper audits of draft 1

Draft 1: `main.tex` md5 8b283bcc60ddac63974eb207359e5f0b, `main.pdf` md5 1a92aefa0198055a2a85bd06beeb8bc4, 20 pages, 22 references. Audit 1: `AUDIT_paper_1.md` (0 fatal, 0 major, 11 minor); audit 2: `AUDIT_paper_2.md` (0 fatal, 0 major, 6 minor); both ACCEPT WITH FIXES. Both auditors found all statements correct and all proofs complete, also those that had only the writer's check before (Lemmas 3.1, 5.1(a), 5.3, the form of Lemma 6.2 with δ^{1/3}, Proposition 8.4, the truncation in Theorem 4, the example after Corollary 1.1).

Version 1: `main.tex` md5 4f87533b2cee0a04e7f8fdab91e70766, `main.pdf` md5 36dc9904a52c93023481d59100510d29, 21 pages, 23 references.

**No theorem, no proof and no number of a statement, equation or section changed.** All changes are credits, wording, two missing index ranges and one missing assumption on a cut-off function.

| Item | Place | Change |
|---|---|---|
| 1-F1 | Section 1.5 | For the critical points 0, π with multiplicities 2, 1, (iii) ⇒ (i) is stated for complex α in Du's preprint, Corollary 4.26. |
| 1-F2 | before Lemma 2.2 | The quartic symbol is, after symmetrization, the case of degree 4 of Yan 2018, Theorem 2. The direct proof stays. |
| 1-F3 | after Theorem 1 | Conditions of the type (iii), for all multiplicities: Breuer–Simon–Zeitouni, Section 2. |
| 1-F4 | (4.1) | The inequality is due to Simon–Zlatoš (proof of Lemma 4.3); see also Breuer–Simon–Zeitouni, Theorem 2.5. |
| 1-F5 | Section 1.7(1) | "a quadratic correction of dj is not enough" was not proved: now "so terms of degree three have to be taken into account". |
| 1-F6 | Section 4.2 | χ is even (needed for β_{−ω} = conj β_ω in Sections 6 and 7). |
| 1-F7 | before Corollary 1.2 | If the spectrum of J(α) is smaller than [−2,2], Λ_A(J(α)) is defined by (1.1) with X = ∅ and is ∞. |
| 1-F8 = 2-3 | after (1.5) | Range of the indices of B(x)_j. Text of audit 1. |
| 1-F9 | Lemma 3.1, Step 2 | P is chosen with Pθ_k ∈ 2πℤ. |
| 1-F10 = 2-1 | abstract | The failure for multiplicity 3 is known. Text of audit 1. |
| 1-F11 = 2-4 | after Theorem 2 | J ∈ 𝒥 is an assumption on the eigenvalues. Text of audit 1. |
| 2-2 | Section 1.2 | If both multiplicities occur, the right side of (1.2) is not sufficient; example in one line. |
| 2-5 | Corollary 1.1 | Ranges of n for y_{2n} and y_{2n+1}. |
| 2-6 | Section 4.1(b) | ε depends also on the symbol σ. |
| merge | before (1.6) | "matrices with spectrum [−2,2]" → "matrices with spectrum in [−2,2]" (follows from 1-F7). |
| merge | Section 1.5 | Du's Theorem 5.9 (even weights with a zero of order at least 4 at θ = 0, for α ∈ ℓ⁶ and (S−1)α ∈ ℓ³) added to the list of earlier results. For multiplicities at most 2 it is, under these additional assumptions, an earlier case of Theorem 1; it also covers higher multiplicities. Neither audit had noticed it; it was found in the search for Theorem 15 of the sheet. |
| merge | Section 1.7, last paragraph; bibliography [N149] | One sentence: if A(±2) ≠ 0, the condition is also known for all J with dj ∈ ℓ⁶ and zeros of every multiplicity in (−2,2) (Theorem 15 of the sheet N149, recorded at 12:27 PT with a hostile audit and a blind reconstruction, both VALID). Without it the section would leave out a settled case. |

The items 2-2, 2-5, 2-6 and the three changes marked "merge" have been read by one person only, the author of audit 2, who did the merge. They contain no new mathematics except the example in 2-2, a one-line computation.

### Read at the source during the merge

Du, Corollary 4.26, Theorems 5.4, 5.9 and condition (5.40): with P(0) = 0 it says Σ k²a_k = 0, so the zero at θ = 0 has order at least 4 (for even degree it is misprinted, l(l+1) for l(l−1)). Yan 2018, Theorem 2: for k = 2 the formula was expanded by hand; after symmetrization it is (2.5), up to normalization and up to the term of degree 4 of log(1−|α_n|²). Breuer–Simon–Zeitouni, Theorems 2.1, 2.4, 2.5, 2.6. Simon–Zlatoš, Lemma 4.3 and its proof (inequality with the constant 2).

### Not in this version

Theorem 15 of the sheet N149 (a priori ℓ⁶, all multiplicities). The record of the target plans it as a new section of this paper; it was not part of the order for this merge.

## Version 2.1 (21:44 PT, 29 December 2026): an exact condition for every weight is known; the paper stays FINAL

1. `main.tex`, line 240 (end of Section 1.7; inserted)
```
\emph{Note added in version~2.1 (29 December 2026).} For these weights an exact condition for all $J\in\cJ$ is now known \cite[Theorem~1.2]{IV}, and on the circle there is one for every weight \cite[Theorem~1.7]{IV}. They are less explicit than Theorems~\ref{thm:circle} and~\ref{thm:line}. Explicit conditions are not known in general; for zeros of multiplicity $4$ at $2$ or $-2$ only, and for zeros exactly at $\pm2$ with equal multiplicities, see \cite[Theorem~1.6]{IV} and \cite[Theorem~1.2]{III}.
```
2. `main.tex`, line 1182 (references, new entries [III] and [IV]; inserted)
```
\bibitem{III}
Curated by Paata Ivanisvili, \emph{Simon's higher-order Szeg\H{o} conjecture for one critical point of any order, and its Jacobi counterpart at the ends of the spectrum}, companion paper, 2026 (\path{paper/simon-one-critical-point/main.pdf} in the same repository).

\bibitem{IV}
Curated by Paata Ivanisvili, \emph{An exact higher-order Szeg\H{o} condition for every polynomial weight}, companion paper, 2026 (\path{paper/szego-all-weights/main.pdf} in the same repository).
```

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `9f34a2e945e881d64f91abd3e53991a2`, `main.pdf` md5 `13d7a892fb2b31ec46f795cbfa7edcd2`, 27 pages. The text before: `main.tex` md5 `6154e1c9de505107c4d39512005e54c4`, `main.pdf` md5 `db3612bdde85b55e5aed7240ec6b2450`.
