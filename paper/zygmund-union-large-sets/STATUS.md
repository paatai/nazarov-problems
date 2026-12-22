Curated by Paata Ivanisvili

# STATUS: `paper/zygmund-union-large-sets`

**Status: draft 1, before the paper audits** (22 December 2026, 09:48 PT)

- **Title:** Zygmund's inequality for unions of spectra: large sets, and sums with few digits
- **Pages:** 18 (18 references)
- **Problem:** N132 (Nazarov 1993, Section 3.4). The question stays open for sets of measure at most 1/2. The paper says so in the abstract, in Sections 1.1 and 1.2, and in Section 1.8.
- **Targets:** `targets/zygmund-union-2/` and `targets/union-two-spectra-2/`

| file | md5 |
|---|---|
| `paper/zygmund-union-large-sets/main.tex` | `4f13929eb173be7f6bd3c7a1c800023d` |
| `paper/zygmund-union-large-sets/main.pdf` | `5986e40ae5c8ec1d7f7d56c1d43641cb` |
| `targets/zygmund-union-2/constructor_A.md` | `f62eb77ad22e1320677f7552bef1ff28` |
| `targets/zygmund-union-2/audit_hostile_A.md` | `50bbf84d2a40113ca7a496fcaa8d1812` |
| `targets/zygmund-union-2/blind_reconstruction_A.md` | `6ae560f3ba31a4e33ccd81c7cebf2e88` |
| `targets/zygmund-union-2/AUDIT.md` | `87272ccb0c3eaa2f7e976afce396b8da` |
| `targets/union-two-spectra-2/constructor_A.md` | `960b1874c4623c195f3ed8aa7cfcd75d` |
| `targets/union-two-spectra-2/audit_hostile_A.md` | `534a00539708405fc4730636632dd2f1` |
| `targets/union-two-spectra-2/blind_reconstruction_A.md` | `91634f405bee357b9e143297c7131704` |
| `targets/union-two-spectra-2/AUDIT.md` | `838f5052f00006a34bc71699b5bb18b1` |
| `problems/N132-quantitative-zygmund-theorem-for-a-union-of-two/problem.tex` | `978fa30f3126ad1acba0a0d74a19df65` |
| `paper/zygmund-union/main.tex` | `0b970c85efea48986cb32ca8106703ac` |
| `paper/log-integrability-spectra/main.tex` | `002f612b37194b2ea863be4f2cb391c4` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; 0 errors, 0 warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

**Why a new paper and not version 3 of `paper/zygmund-union`.** That paper is final (22 pages), and none of its statements is false now. The new proofs do not need it. A reader who wants the answer for measure larger than 1/2 finds it here in about three pages.

## Theorems, and where they come from
| paper | target | checks |
|---|---|---|
| Theorem 1 (mu(E) > 1-1/J for J spectra), first statement; Corollary 2 | `zygmund-union-2`, Theorem 1, Corollary 2 | both checks; the proof in Section 2.2 is the one of the blind reconstruction, also read by a separate reader |
| Theorem 1, explicit bound (1.3) | second proof, constructor, Sections 4 and 5 | **see item 2 below** |
| Section 2.4 (threshold) | Proposition 3 in the wording of fix F1 | example of the hostile audit; it is on the sheet |
| Theorem 3 (no bounded clusters) | `union-two-spectra-2`, Theorem 1 (S1) | both checks |
| Theorem 4(a) | Theorem 3 (S3) | both checks |
| Theorem 4(b), (c), Remark 5.3 | Theorem 4, Proposition 7 (S4, S7) | both checks; **see item 4 below** |
| Theorem 5 (N_j divides N_(j+1)) | supplement S3 of the hostile audit | **one author only; see item 1 below** |
| Corollary 6 (one pair) | Corollary 5 (S5, S7) | both checks |
| Theorem 7 (small balls) | Theorem 2 (S2) | both checks; **new combination of the proof, see item 3 below** |
| Corollary 8 (model on T^n) | Corollary 6 in the wording of fix F3 (S6) | both checks |

The words "sequences of dusty sets" in the task were understood as the sums with few digits (Theorems 4 and 5); the record contains no other class of this kind.

## Not covered by both checks: please check line by line
1. **Theorem 5 and all of Section 7.** This is supplement S3 of the hostile audit; nobody else had checked it. The proof is written out completely. Differences from S3: the uniqueness statement for the limit functions is proved directly (Lemma 7.4) and is not quoted from K. E. Hare; the Berry-Esseen theorem replaces Rogozin's inequality; translations replace the exact coupling. If the auditors find a gap that cannot be closed, Theorem 5 can be removed without any change in the other results: delete Section 7, Theorem 5, the two paragraphs after it that mention it, its paragraph in Section 1.7, one clause of the abstract, and the sentence on divisibility in Section 1.8.
2. **The bound (1.3).** The step with Nazarov's Corollary 3.5' passed the hostile audit (Proposition 4.2 of the constructor). The dependence on J, R and s was only read off before; it is derived here (Section 2.3).
3. **Section 4.** Same scheme as the constructor's proof, which passed the hostile audit. The one-variable estimates (his Lemmas A and B) are replaced by Turan's lemma and the Berry-Esseen theorem, and the statement is given for general independent variables (Proposition 4.5), because Section 7 needs it in this form. The blind reconstruction has a different proof, which is not used.
4. **Theorem 4(b), (c) without the hypothesis N_(j+1) >= (2D+2) N_j.** Found in the blind reconstruction (Section 9), confirmed by the recorder; the proof here is that of the blind reconstruction.
5. **Section 6, second restriction** (points at large Hamming distance): Proposition 4 of `zygmund-union-2`, both checks; it relies on Theorem 5 of the companion paper `paper/log-integrability-spectra` (final).
6. **Lemma 7.2** (fourth moments): part of supplement S1 of the hostile audit, complete proof here for p = 4.

## Fixes of the audits
- `zygmund-union-2`: F1 (threshold only for the counting step), F2 (credits to Horn and Johnson, Audenaert, Fournier), F3 (cube model for fixed parameters), F5 (reference of Kovrizhkin): in the text. F4 (letter F): the function is called M_(J,R). F6: used (Cauchy-Schwarz on the complement of E).
- `union-two-spectra-2`: F1 (credits to Carbery and Wright, Zelenov, Ullrich, Favorov), F2 (simple graphs), F3 (quantifiers in the model on T^n): in the text. F4 (optional) is not used.

## What a referee should check first
1. Lemma 7.4, Step 1 (the pairs of digit vectors that interact through phi agree outside a finite window; this uses divisibility) and Step 2 (translations).
2. Section 7.3, Case 1 (choice of the scales r_n, R_n; the terms with exactly s clusters) and Case 2b (limit, independence of G_n and H_n).
3. Proposition 4.5: only the sets S with |S| = s that meet every group survive in Delta.
4. Section 2.2, Step 2 (the choice of the index k), and Section 2.3 (the numbers in (2.8)).
5. Theorem 3(a), the count of the internal pairs.

Numerical checks of Lemmas 7.1, 7.2 and 7.3 on examples were made while writing; no proof depends on a computation.

## Literature
Compared with the source: the question, Theorem 1.4 and Corollary 3.5' in [N93]; Theorems A and B in [Hare]. All bibliographic data except those of [HJ], [N93], [Zyg] were compared with Crossref on 22 December 2026. [Iv1] and [Iv2] are the companion papers `paper/zygmund-union` and `paper/log-integrability-spectra`. Not opened again for this paper, quoted as on the sheet N132: [Aud], [Fou], [Ull], [Fav] (compared with the texts by the recorders), [CW], [Zel], [Kov] (opened by the auditors), [HJ], [ST], [Sar]. [CTV] and [Wei] were not opened; they are cited for standard facts (the method of decoupling; hypercontractivity of the Poisson semigroup on the circle). [Mik] is cited through [N93] and [Hare]. Two web searches on 22 December 2026 found no earlier uniform result for unions or for sums with few digits.
