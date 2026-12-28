Curated by Paata Ivanisvili

# REVISIONS: "Bounded orthonormal bases for exponential sums with arbitrary frequencies"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | bac6b093a9312d2828c2e441cb6aaf4f | audited by both paper auditors |
| revision 1 | 549b102c60c9370409dd01cd7f608efa | fixes of the first audits; confirmed word by word by both |
| revision 2 | e8ea304fa45f861cb6cee5b5e5b67633 | new main theorem; audited by both (0 fatal, 0 major) |
| **final** | 8b3fcbe43be03ba27dd7cc27c5977110 | final version (03:53 PT, 22 December 2026) |
| with a note | 4f9895c5fbbec4c399c446ae475b6386 | 13:01 PT, 28 December 2026: one paragraph at the end of Section 1.5 and one reference (J. Sun, arXiv:2612.40884v1); nothing else changed |

## Final version against revision 2

A1 = `AUDIT_paper_1.md`, last part (R1–R7; `code_audit1/fixes_rev2.diff`). A2 = `AUDIT_paper_2.md`, Section 10 (R1–R8; `code_audit2/fixes_rev2.diff`). All points of both lists are answered here.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Section 1.2, Proposition 2.10 and its proof | the inner product now lies exactly between those of L²(I) and L²(3I); constant 1/5 in place of 1/4 | R5 (wording "up to a factor 2") | R3 | A2, because then the word "between" is true without a factor; the constants 3/5, 1/5, 1/10, 1/20 were computed again |
| Section 1.5 | one *real* frequency ξ; the factor e^(iξx) in front of the Legendre polynomials | R2 | R2 | identical |
| Section 1.5 | "with C = 1 [BE, formula (3)]" | – | R5 | A2; formula (3) was read in the author's version |
| Sections 1.5, 1.6 | "of the arXiv version" after Theorems 7.1 and 7.2 of [Er] | R3 | R6 | identical |
| Section 1.5, bibliography | He, Wang, Zhang and Zhu (arXiv:2611.41316) for spherical harmonics of a fixed degree; [DR] for odd dimensions | – | R4 | A2; title, authors and Theorem 1.1 were read at arXiv, also the abstract of [DR] |
| Section 1.6 (called 1.7 in A2) | the question on single eigenvectors of ½(D+D*) is answered (no) and is removed as an open question | R7 | R8 | see below |
| After Lemma 2.4 | "a *real* point with multiplicity N" | R1 | R1 | identical |
| After Proposition 2.9 | "by an *absolute* multiple" | R4 | – | A1 |
| Proof of Proposition 5.8 | the density of dV in the coordinates z_p lies between c and C | R6 | – | A1 |
| Bibliography | [DR] before [De] | – | R7 | A2 |

**Section 1.6.** The question printed in revision 2 has a negative answer (both auditors, with different examples). The text now says this and refers to the new Proposition 2.11. What is still open is the question for the average over the eigenbasis at s = 0; it is stated in the words of A1, R7.

## Optional additions

| Diff | Content | Decision |
|---|---|---|
| `code_audit2/optional_E.diff` | Proposition 2.11: real frequencies with mutual distances of at least π for which a normalized eigenvector of ½(D+D*) is large | **included**, text of A2. Second check by the auditor of A1 (`SECOND_CHECK_D_E.md`): VALID. Read line by line at the merge; an independent numerical test with n = 5, 20, 60 agrees with the formula for v(0) |
| `code_audit2/optional_D.diff` | Proposition 5.9: subspaces of the sums E_Λ of Laplace eigenfunctions on compact Riemannian manifolds | **included**, text of A2 with the corrections D1–D3 below. Second check: VALID. Read line by line at the merge. Reason: it is a short consequence of Proposition 5.7 inside Section 5.5 (about half a page and four references); outside that section it changes only two sentences in Section 1.5 |
| `code_audit1/second_check_fixes_D.diff` | D1–D3: quantifier of ε in the sentence on [MOC]; numbers of the arXiv version of [OCP]; earlier results for one function, [DTU] and [Kus] | **applied**. One change of wording in D3: "this follows from [DTU, Theorem 2.3 …]" instead of "see", because that theorem is stated for frequencies in a box, and those of E_Λ lie in a ball that fills a fixed proportion of the box |
| `code_audit1/second_check_optional.diff` | O1–O4: the eigenvalue 0 in Proposition 2.11 is simple; distances 2π−ε; Proposition 5.9 is best possible; random bases | not included: one author, no second check, not part of the order |
| `code_audit1/optional_E2.diff` | Proposition 2.12: separated real frequencies, *every* s in [0,1], sup d·abs(v)² ≥ cN | not included, for the same reasons. It is stronger than Proposition 2.11 and would show that Haar matrices are needed for every s |
| `code_audit1/optional_rev2.diff` | older form of Proposition 2.12, with multiple frequencies | not included; replaced by `optional_E2.diff` according to its author. It was read line by line at the merge, and no gap was found |

The older optional diffs (`optional_1`, `optional_2`, `optional_A`, `optional_B`, `optional_C`) were decided in revision 2.

No theorem or proof was changed otherwise. The numbers of Theorems 1, 3, 5 and Corollaries 2, 4 are the same as in revision 2; `paper/bounded-onb-exponentials` (version 3.2) cites Corollary 2 and Theorem 5.
