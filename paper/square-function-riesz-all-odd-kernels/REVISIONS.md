Curated by Paata Ivanisvili

# Revisions — paper/square-function-riesz-all-odd-kernels

## Version 1 (22 December 2026): answers to the two paper audits of draft 1, and the larger range of positive pairs

- Draft 1: `main.tex` md5 2d6f9cfb08d85f4dda80af25f18b6549, 28 pages, 29 references. Audit 1: `AUDIT_paper_1.md` (0 fatal, 2 major, 4 minor); audit 2: `AUDIT_paper_2.md` (0 fatal, 1 major, 6 minor); both ACCEPT WITH FIXES. Both auditors found all proofs complete and correct.
- Version 1: `main.tex` md5 41fc56decfdd8865c67984d182c8848b, `main.pdf` md5 abd5a4734b45e8a885a577c6af599229, 30 pages, 31 references.

**Numbering.** All numbers of theorems, propositions, lemmas and sections of draft 1 are unchanged. Proposition 4.2 has a new content; Lemma 4.3, Proposition 4.4 and the headings 4.1, 4.2, 4.3 are new. Equations: the old (1.3) (the set Σ) is gone, so (1.4)–(1.9) of draft 1 are now (1.3)–(1.8); (4.1)–(4.7) are new.

**Statements that changed.**

| Statement | Draft 1 | Version 1 |
|---|---|---|
| Theorem 1.2 | (a) min(s,d−s) ≤ 13; (b) d ≤ 51; (c) s integer, d ≤ 53; (d) pairs from a list Σ | (a) min(s,d−s) ≤ 14; (b) d ≤ 58; (c) s integer, d ≤ 59; (d) s an odd integer, d = 60 |
| Theorem 1.8(a), second sentence | "(1.1) holds if the d homogeneous kernels are bounded; C depends also on the norms" | "if R^s_μ is bounded with norm N, then ∫_Q W dμ ≤ CN²μ(Q)" |
| Proposition 4.2 | one kernel of order 13 for all d ≥ 19 and 13 kernels for the pairs of Σ | eight kernels in dimension 60, of the orders 15, 17, 19, 21, 23, 25, 27, 31 |

## A. For the reader of the new passages: complete list

Only these places differ from draft 1 (and two macros in the preamble, lines 35–36, and the heading in line 530). Line numbers refer to `main.tex` of version 1. **A1–A4 contain new mathematics; A5–A13 are sentences, credits and references.**

| No. | Lines | Page | Passage | Source, and who checked it before |
|---|---|---|---|---|
| **A1** | 566–664 | 14–16 | **Section 4.2 (completely new): order 14 in every dimension.** Polynomials 𝒩, 𝒟 in (4.1); Lemma 4.3 (series for the multipliers of the kernel after integration over one variable); Proposition 4.4 | supplement A5 of `targets/riesz-null-forms-integer` (hostile audit VALID, blind reconstruction VALID), in a simpler form: only one additional variable, order 14 only, no condition d > 2s. Written and checked line by line at the merge. Audit 1 derived formula (4.3) independently (`code_audit1/optional_A5_A6/`: its Lemma 4.2 together with the formula for m_n(τ) in Step 1 of its Proposition 4.5); the two results agree, constants included |
| **A2** | 543–558 | 13 | **Proposition 4.2, its proof, Table 1:** eight kernels in dimension 60 | supplement A6 (hostile audit VALID, blind reconstruction VALID) for the orders 17–31; the order 15 is the kernel of A1, and (C3) for it in dimension 60 was found by audit 1. All eight are verified by four programs (see B) |
| **A3** | 666–673 | 16 | **Section 4.3: proof of Theorem 1.2** from the rules (R1), (R3) | audit 1 (optional text), rewritten and checked at the merge; repeated as a computation in `code_merge/check_merged.py` |
| **A4** | 125–129, 131 (first three sentences) | 2–3 | Theorem 1.2, the sentence before it and the text after it | follows from A1–A3 |
| A5 | 64 | 1 | Abstract: the ranges; "eight explicit kernels by finite computations in exact arithmetic" | as A4 |
| A6 | 93 | 2 | Section 1.1, parenthesis: how conditions (ii) and (iv) are stated in [JNT18, Theorem 1.3] | audits 1 (F4) and 2 (m1) |
| A7 | 189 | 4 | Theorem 1.8(a), second sentence (statement on the Riesz transform alone, constant CN²) | audit 1 (F1a); it is [RSF, Theorem 1.4(b)] |
| A8 | 201 | 4–5 | After Theorem 1.8: (1) the question of Jaye and Nazarov is answered for all non-integer s in [HKW]; (2) codimension one is [DT26, Theorem 1.2]; (3) the last three sentences, on Ahlfors–David regular measures (N046) | (1), (2): audits 1 (F1b, F2) and 2 (M1). (3) is new at the merge, for sheet N046. It is no new claim: Section 6 of draft 1 says that Theorem 1.6 of [RSF] holds for all positive pairs, and its part (a) follows from its part (c), which is (d) here, by [DS91] (nine lines in [RSF]) |
| A9 | 207 | 5 | Section 1.6, last two sentences: Tolsa's theorem for s = 1, d = 2 | audits 1 (F3) and 2 (m4) |
| A10 | 216 | 5 | Section 1.7, the last two sentences of "Positive kernels" | as A1, A2 |
| A11 | 229 | 6 | Section 1.8: pairs that are not listed; pairs without a positive kernel (also s = 61, d ≥ 97 and s = 31, d ≥ 91, by Proposition 5.4; no regular kernel for s ≥ 60, d−s ≥ 32, by Theorem 1.3); homogeneous kernels [HKW] | audits 1 (F1c, G1) and 2 (M1, m3) |
| A12 | 232; 437; 560; 819 | 6; 10; 13; 20 | Section 1.9: Theorem 1.5 also uses Proposition 6.1. (3.3): κ now denotes a constant. Section 4.1: the printed kernel for (15,56) is now an example that is not needed. Section 6, item 3: wording | audit 2 (m2, m5); audit 1 (F5) |
| A13 | 1303–1305; 1362–1364 | 30 | References [HKW], [Tol04] | both audits |

**What to check first.**
1. Lemma 4.3, Step 1 (decay e^{−|t|} for complex γ with |γ| ≤ θ), Step 2 (analytic continuation in w to w = 0), Step 3 (the constants in (4.6)), Step 4 (monotone convergence with finitely many negative terms).
2. Proposition 4.4: F_n ≥ T·G_n; the factor T in the denominator for l = 1; the choice T+7 ≤ m < T+8 for |τ| ≥ 1.
3. Section 4.3: the case d = 58, where [s+1,s+2] may contain no odd integer. Here the paper claims more than the record in `targets/riesz-null-forms-integer/AUDIT.md`, which has all real s only for d ≤ 57. There the duality from the smaller to the larger order is proved only for sums of monomials. Here (R1) holds for all regular kernels (Theorem 1.3), and (R3) gives regular kernels; both paper auditors checked these two proofs. Example: (31,60) → (29,60) by (R1) → (27.5,58) by (R3) with j = 1.5 → (30.5,58) by (R1). The steps for regular kernels (Lemma 3.2; Step 1 of the proof of Theorem 1.3; "Regularity" in the proof of (R3)) were derived once more at the merge.

**The criterion in a fixed dimension** (Proposition 1 of `constructor_A6.md`) is Proposition 4.1 of the paper, for every K with (s+1)/2 ≤ K < d/2. It was in draft 1 with its proof, is unchanged, and was checked by both paper auditors. The two versions use different variables: a_j there is A_j in (2.10) here, and "K = 2" there means K = (s+5)/2 here.

## B. Programs and certificates

`anc/certificates.json` (new) has the eight kernels of Proposition 4.2, ten points at which 𝒩₁(ξ_n,·) is negative (n = 3,…,12; a remark that no proof uses), the printed example (15,56), and the two dual certificates of Proposition 5.5 (unchanged). The kernels of A5 and A6 are written as sums of monomials ⟨a,b;c⟩; the conversion was checked exactly.

| Program | Method | Result |
|---|---|---|
| `anc/verify.py`, output `anc/verify.txt` | (C1), (C2); (C3) by non-negative coefficients for l ≥ 80 and Sturm's theorem for l < 80; Proposition 4.4 by Sturm's theorem for n ≤ 321 and non-negative coefficients of a multiple for n ≥ 321; Proposition 5.5 | ALL CERTIFICATES VERIFIED (3 minutes) |
| `code_merge/check_merged.py`, output `check_merged.txt` | other formulas, Bernstein subdivision; the bookkeeping of Theorem 1.2 for d ≤ 60, s ∈ ⅛ℤ | ALL CHECKS PASSED |
| `code_audit1/optional_A5_A6/anc/verify.py`, `code_audit1/recheck.py`, `code_audit1/optional_A5_A6/check_order15.py` | programs of audit 1 for the same kernels (Sturm; Bernstein subdivision and finite differences) | all verified |
| `code_merge/check_series.py`, output `check_series.txt` | numerical test of (4.3) with its constant, order 3 → 2 (evidence only) | agreement up to the length of the series |

## C. Places where the text of an audit was not taken word for word

1. *Audit 1, optional text for A5 and A6 (`optional_A5_A6.diff`).* Its range (d ≤ 58; odd s for d = 60), its list of eight kernels and its proof of Theorem 1.2 are used. For the order 14 the paper has Section 4.2 as described in A1. It uses the same kernel and the same finite checks; the formulas are equivalent.
2. *Printed kernel.* Audit 1 proposes to drop the printed kernel for (15,56). It is kept as an example, because it is the only kernel in the paper that can be checked by hand.
3. *Sentence on the pairs without positive kernel (Section 1.8).* The text of audit 2 (m3) is used, with "for most of the other pairs we do not know" from audit 1.
4. Where both audits propose nearly the same sentence (N056, [JNT18], Tolsa), the text of audit 1 is used.
5. The kernel of order 13 and the 13 kernels of draft 1 are no longer needed and are not in the certificate file.

## Dated note, 2026-12-30, 00:56 PT

Inserted at the end of Section 1.8 ("What stays open"): `\emph{Note added on 30 December 2026.} For all pairs $(s,d)$, $0<s<d$, a proof of (iii)$\Rightarrow$(i) and of (ii)$\Rightarrow$(iii)$\Rightarrow$(i) that does not use the energies is now given in the companion paper \emph{From a square function to singular integrals: averages with cancellation in place of energies}. It uses Sections~8 and~9 of this paper, and it bounds the averages with cancellation by a compactness argument. For the pairs that are not listed in Theorem~\ref{thm:range} the following stays open: a proof without compactness, and whether the Riesz transform alone suffices.` From `main.tex` md5 41fc56decfdd8865c67984d182c8848b to 4917a1c361754a19cbe83146ff157b43. Nothing else changed.

## 30 December 2026, 21:37 PT: a dated note on the range (no change of version)

From `main.tex` md5 `4917a1c361754a19cbe83146ff157b43` to `40eaec6813814506d17a528dc7f5c588`. The old text occurs exactly once in the old file; the new text is the old one with the note added at its end.

Old:
```latex
For the pairs that are not listed in Theorem~\ref{thm:range} the following stays open: a proof without compactness, and whether the Riesz transform alone suffices.
```
New:
```latex
For the pairs that are not listed in Theorem~\ref{thm:range} the following stays open: a proof without compactness, and whether the Riesz transform alone suffices.

\emph{Second note added on 30~December 2026.} There are more positive pairs. One explicit kernel of order $15$, with exponents in $\frac12\Z$, is positive in every dimension $d\ge16$; this is proved with a computer, in exact rational and ball arithmetic. With integration over additional variables and with the duality it follows that $(s,d)$ is positive for all real $s>1$ and integers $d>s$ with $\min(s,d-s)\le15$. Seventeen more kernels, each in a fixed dimension and verified in the same way, give all integers $1<s<d\le64$, all real $1<s<d\le62$, and further pairs. So Theorem~\ref{thm:conseq} holds for these pairs, too, and what is said above about the remaining pairs concerns only the others; the present list of pairs is on problem sheet N041 of the same collection.
```
