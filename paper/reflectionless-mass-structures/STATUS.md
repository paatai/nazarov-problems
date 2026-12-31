Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-mass-structures (problem N060)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 2, 30 December 2026, 01:48 PT).

"Reflectionless measures on the line and their ordered masses". 17 pages (version 1: 17), 9 references, `amsart`. Target: `targets/reflectionless-full-description` (R2). Merged by paper auditor 1. History: `REVISIONS.md`.

| | |
|---|---|
| `main.tex` | md5 65fd97ef51dc089a99174e028a676ffd (audited version 1: fd2245209ad895a0a1ac661899c19f79) |
| `main.pdf` | md5 47d9b5e7a06dcb0890a7982d732d84de (changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 07921f864da678426fcac8144482d38e: ACCEPT WITH FIXES (0 fatal, 0 major, 4 minor, 6 cosmetic, 4 optional); programs with output in `code_audit1/` (in the report: `n060_mass_paper_audit1_code/`; tests only, no proof) |
| Audit 2 | `AUDIT_paper_2.md`, md5 a55d426008b4ea87cdba678d544a40f5: ACCEPT WITH FIXES (0 fatal, 0 major, 4 minor, 3 cosmetic, 7 optional; items 8a, 8b concern the sheet); its programs were not kept |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes. The numbers of all theorems, lemmas, remarks, equations, sections and references are those of version 1. No constant and no estimate was changed. The only change of a theorem is the formal one of A2.1 (last atom on the axis (−∞,0)).

## Fixes of the two audits (A1, A2 = audits 1, 2; o = optional item)

| Item | Place | What was done |
|---|---|---|
| A1.1 = A2.1a–d (minor) | after Definition 1.2; Theorem 1.3(b); Section 5, first paragraph; Theorem 5.2 | only the open interval (s,s′) has to lie in the mass axis; on (−∞,0) the interval of a highest atom is (s,0]. Text of A2 |
| A1.2 = A2.3a, 3b (minor) | Section 1.3, first paragraph; [PR] | the parametrization by a point and a sign in each gap needs conditions on the spectrum; [PR] is now arXiv:1005.2149, Theorem 1.5 and §2 |
| A1.3 = A2.2 (minor, credit) | Section 1.3, second paragraph | the question on equal atoms is Benjamini's |
| A1.4 = A2.4 (minor) | Section 1.3, last paragraph | which other results of [RP] are quoted. Text of A2, with "mainly", because a few remarks and the equivalence of the definitions are quoted, too |
| A1.5 | Proposition 2.1(iv) and its proof | hypothesis on the partitions as it is used in Section 6; one clause says how it follows from [RP, Proposition 19.5] |
| A1.6 | Section 6.1 | mass axes (α,∞) and (−∞,α) are explained before Lemma 6.3 |
| A1.7 | proof of Corollary 1.5 | the case S = ∅ |
| A1.8 = A2.7 | source, before Section 10 | working note deleted |
| A1.9 = A2.o5 | Remark 10.2 | "We do not use the first two facts, and we omit their proofs." |
| A1.10 | Proposition 6.5, last sentences | the good labels may be good for further measures; this is used in Section 7 |
| A2.5 | after (1.1) | the identity for W_ν(x) − W_ν(x′) is exact |
| A2.6 | Corollary 1.4 | which measures are meant; c > 0 |
| A1.o1 = A2.o1 | Section 1.3 | Ulam's remark on different masses, after [GK, §1] |
| A1.o2 | Remark 10.1 | alternating masses: [RP, Proposition B] and the uniqueness in Theorem 1.3 |
| A1.o3 | abstract | "finite and not zero" |
| A1.o4 = A2.o4 | Section 1.3 | McCann: convexity on each half-line is enough; references in [RP, Remark 12.2(e)] |
| A2.o2 | Section 1.3 | windows whose end points are good points |
| A2.o3 | Section 1.3 | [RP, Theorem T*(iii)] besides Theorem X |
| A2.o6 | Proposition 5.1, Step 4 | r_n > 0 |
| A2.o7 | preamble | unused macros deleted |

Everything was applied; nothing was refused. The two reports do not contradict each other. After the fixes every changed place was read again in the compiled PDF (pages 1 to 4, 9 to 12, 16, 17). A2.8a, 8b and the other changes of the sheet are in `CHANGES.md` of the merge.

## Older record (version 1, 30 December 2026, 00:51 PT; shortened)

Sources: `targets/reflectionless-full-description/constructor_R2.md` (md5 c8cb280bf7814810ed380321fea313d6, after the fixes of its hostile audit); Remarks 4.4 and 6.7 come from `blind_reconstruction_R2.md` (md5 1c8360a0d7ca8c5251b22b8e44990fe9). Quoted without proof, only from `paper/reflectionless-products` (version 18, final): the facts of Proposition 2.1, Lemma 23.1 (vague limits), Theorem A, Theorem I, Proposition B, Corollary V*, Remarks 2.9 and 3.8, Lemma 3.4, Corollary 21.7. Nothing is quoted from `targets/reflectionless-growth-3`.

Deviations from the audited text R2; both paper audits checked all of them and found them correct:

1. Existence (Theorem 5.2) comes directly from finite equilibria in a trap, for all three mass axes; so Lemmas 4.2, 4.3 and Proposition 5.1 are proved for θ-equilibria.
2. Lemma 6.4 (the strength of the trap tends to 0) is proved by compactness.
3. One identity, (3.2), gives the response of the gaps; one lemma on monotone systems (Lemma 3.3) serves Lemmas 3.4 and 3.5.
4. Empty mass structure on a half-line: uniqueness is quoted (Corollary V*).
5. Theorem 8.1, Step 3: simplified estimate of the slopes, (8.5).
6. Lemma 2.3 (vague limits) is stated for θ_n-equilibria with θ_n → 0.

The author of version 1 had also written the hostile audit of R2; so these deviations had no independent check before the two paper audits.

If theorem numbers of [RP] change, Sections 1, 2, 5, 6, 9 and Remark 10.1 have to be compared again. `paper/reflectionless-undulated-layers` ([UL], a draft at the time of this merge) is cited only in Section 1.1 and Remark 10.3, without theorem numbers. (Added on 31 December 2026: [RP] is still version 18, and all quoted numbers are the same; [UL] is final.)
