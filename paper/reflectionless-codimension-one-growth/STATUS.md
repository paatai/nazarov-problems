Curated by Paata Ivanisvili

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

# STATUS of the paper `reflectionless-codimension-one-growth`

*Reflectionless measures of codimension one without a lower mass bound* (N052, part (b); N051). **Version 1.1, final**, 30 December 2026, 07:08 PT. Target `targets/reflectionless-codimension-one-growth`.

| | |
|---|---|
| Pages | 18, 20 references, `amsart` |
| `main.tex` | md5 `5c211d210df1693722b0cf4821df700c` |
| `main.pdf` | md5 `8a1c27a4749aec8ec29278ad2d4840c0` (contains a time stamp) |
| version 1.0, read by both auditors | md5 `7f04450f9572b70cfc7dd9add2f27a54` |
| `AUDIT_paper_1.md` | md5 `2b0b04c0ca495f2d62540e19ced34421`: 0 fatal, 0 major, 4 minor (one of them on the sheets, one found during the merge); program `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `b7e09ef1e66d0dd94143f729f0891441`: 0 fatal, 0 major, 3 minor, 3 cosmetic; program `code_audit2/` (called `n051_X_audit2_code/` in the report) |

- **Result:** Theorem 1 (d >= 2): every nonzero measure with mu(B(x,r)) <= C r^(d-1) that is reflectionless for the (d-1)-Riesz transform is c H^(d-1) on a hyperplane. This answers Question 4.10 of Tolsa's survey (ICM 2026) for n = d-1, in both versions of the question. Corollary 2: the same for every n, if the support lies in an (n+1)-plane. Theorem 3: a Liouville theorem for Lipschitz functions, from which Theorem 1 follows.
- **Open, and said so in the paper:** 2 <= n <= d-2, in both versions.
- **Readers:** both auditors derived every statement and every step of the printed proofs again and found no gap. The merger is the author of audit 1. All readers are automated readers, not human referees.
- **Build:** four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull boxes. All labels keep the numbers of version 1.0. Every changed place was read again in the PDF.

## Changes from version 1.0 to version 1.1

The literal texts are in `REVISIONS.md`.

| Place in version 1.1 | What was done | Source |
|---|---|---|
| Abstract; 1.2 | the case of Ahlfors regular measures "was proved in a companion paper" (before: "it was known") | A1-2, A2-3 |
| 1.3, *The question* | Theorem 1.2 of Chen, Liu and Liu needs a density between two positive constants, so the measure is Ahlfors regular in that case; their Theorem 1.1 is mentioned; new in the list: a measure is flat if its potential attains its infimum on the support | A1-1, A1-2, A2-1, A2-O1 (one text from both reports) |
| 1.3, *Tools of Jaye and Nazarov* | "at Lebesgue almost every point"; uniform growth constants for weak limits | A2-6, A1-O1 |
| 1.3, *Stationary functions*; references | the preprint arXiv:2503.23318 was withdrawn by its author; it is not cited any more | A2-2 |
| 1.3 (two places), Remark 9.3 | **numbers of two theorems of the companion paper `flat-reflectionless-measures`: Theorem 3 (one flat blow-down) and Theorem 4 (infimum attained)**; version 1.0 had Theorem 2 and Theorem 3 | A1-4, found by the merger; not in the report of auditor 2 |
| Proposition 5.2, Step 4 | Lemma 5.1 is used with 2s = tau/32 | A2-4 |
| Proposition 6.1, Step 2 | radii of the balls for the mean values | A1-O2 |
| proof of Lemma 7.1 | i >= 2; reason for S_i < infinity | A2-5, A1-O3 |
| 8.2, Case B (iii) | which optimal pairs are used at the point 0 | A2-O4 |
| 9.2, text after Lemma 9.4 | W_z is nondecreasing and W_z(0+) = 0 | A1-O4 |
| Sheets N051 and N052 | the paper is named in the list of papers | A1-3; A2, Section 4 |

Every fix of both reports is applied. **Not applied, all optional:** a half-sentence on n = 1 in Section 1.1 (A2-O2; the text says already that Tolsa writes that this case is known); the address of the repository (A2-O3; all papers of the project say "in the same repository", so this should be decided for all of them); a remark that R_j > r_j in 8.2, Step 2 (A2-O5; it is contained in the next sentence there).

**Not opened by either auditor:** Mattila, Mattila-Preiss, Huovinen, Tavares-Terracini, Weiss, Nazarov-Tolsa-Volberg (Acta Math.); of Simon-Wickramasekera only the introduction (auditor 2). They are cited as background only; no proof uses them. The numbers of all other cited theorems were compared with the compiled PDFs (arXiv, and the two companion papers).

# Record of version 1.0 (30 December 2026, 06:39 PT)

## Sources (md5)

| Text | md5 |
|---|---|
| second proof: `blind_reconstruction_X2.md` (this is the proof in the paper) | d554290a447f6aa869c6efe3b15f8ad6 |
| first proof: `constructor_X.md` / hostile audit `audit_hostile_X.md` | 288ef9f3e59273d158147d88b89a2fdf / 26eb55dca5bfc7fdc05ab828ef0d5c08 |
| basic facts: `paper/reflectionless-below-codimension-one/main.tex`, version 1.1 (final) | 5c0006421223ce76757730aef855971f |

The first two rows are in `targets/reflectionless-codimension-one-growth`.

## Why the second proof

It is shorter, it does not use the regularity results of `paper/flat-reflectionless-measures`, and with Section 2 the paper is complete in itself: only one published fact is quoted, the boundedness of the field of a reflectionless measure (Jaye and Nazarov, part I, Corollary 7.2). The first proof is described in Section 9.2, with a full proof of its main identity.

## Where the proofs come from, and what is new in the paper

| Section | Source | New in the paper (read with special care by both auditors) |
|---|---|---|
| 2.1, limits | blind text, 1.1, 1.2 | Lemma 2.1: strong convergence of the gradients from the energy identity |
| 2.2, 2.3 | `reflectionless-below-codimension-one`, Section 2 and Lemma 5.1 | Lemma 2.2: the localized equation (2.3) for every Lipschitz function with Δw ≥ 0; it gives at once "reflectionless implies div T = 0" (Lemma 2.3) and the tool for Lemma 2.6. The converse direction (blind text, 1.3) is not needed any more |
| 2.3, d = 2 | hostile audit, item 4 | – |
| 2.4 (no dust) | the same paper, Section 3 | written for u in place of the measure; Lemma 2.5 (representation of F by a Liouville argument) replaces the renormalized field; Corollary 2.7(iii) |
| 3 (attained supremum) | the same paper, Lemma 6.1 | end of Step 2: a jump condition for T replaces the reflection argument |
| 4, 5, 6, 7 | blind text, Sections 2 to 5 | written out in full; no change of the method |
| 8.1 | blind text, Lemma 6.1 | constants written out |
| 8.2 | blind text, 6.2 | Case B (ii): 0 ∈ G_v from Corollary 2.7(iii) |
| 9.1 | hostile audit, Step 11; `flat-reflectionless-measures`, Section 8.2 | – |
| 9.2 | first proof, (2.7), with the proof of the hostile audit, Step 4 | – |

## Corrections of the hostile audit

| Item of `audit_hostile_X.md`, Section 3 | In the paper |
|---|---|
| 1, 2, 3 (three places in the first proof) | these steps do not occur in the paper: the proof in the paper is the second one |
| 4 (d = 2) | included: Section 2.3, "The case d = 2" |
| 5 (credits) | included: Sections 1.3 and 2.4 |
| 6 (two outdated sentences of `paper/flat-reflectionless-measures`) | not a point of this paper; Section 1.3 says that the case was left open there |
| 7 (short proof of the identity (2.7)) | included: Lemma 9.4 |

## Checks made for the paper

- `code/check_identities.py` (result: `code/out_check_identities.txt`): the identities (4.5) and (9.1) for random harmonic polynomials, d = 3 and 4, and (9.1) for u = |x·a − b| with a measure that is not zero. All differences are of the size of rounding errors.
- Question 4.10 was compared with the printed version (SIAM, doi 10.1137/25M1804054, pages 313–340) and with arXiv:2607.16457: same number, same wording; the definitions of "reflectionless" and "n-flat" there are quoted in Section 1.1.
- Looked up in the original texts on 30 December 2026: Jaye–Nazarov I (Corollaries 6.5, 6.6, 7.2, 8.5; numbers of arXiv:1409.8556) and II (Question 1.2(b), Proposition 3.1); Tolsa, arXiv:2512.14534, Corollary 1.4 and the sentence before it; Chen–Liu–Liu, arXiv:2609.32179, Theorems 1.2 and 1.3. From abstracts, reviews or later papers only: Nazarov–Tolsa–Volberg (two papers), Prat–Puliatti–Tolsa, Dąbrowski–Tolsa, Mattila, Mattila–Preiss, Huovinen (Huovinen's symmetric measure on three lines was also checked by hand). Rodiac, Tavares–Terracini, Cheng–Wang and Simon–Wickramasekera are quoted as in `flat-reflectionless-measures` and in the hostile audit. Bibliographic data: Crossref and arXiv.
- Search for newer papers on reflectionless measures (arXiv, 30 December 2026): nothing after arXiv:2609.32179 that concerns the question.
