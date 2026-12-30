Curated by Paata Ivanisvili

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**Version 1, dated note (13:13 PT, 30 December 2026): a credit is added; the paper stays FINAL.** In the passage on the list of the known cases of the conjecture there is a dated note and three references (Schmidt and Weck 1978, after Weck 1975; Kenig and Zhao 2022). No theorem, proof or number of a statement changed. The new sentence was not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `e9c954d574929331590a49999b320fd6` (before: `35ccf16bd40f67e865c95d37bfb5498e`), `main.pdf` md5 `dc42d3c93889630c3a2725f0ba4c507c` (changes with every build), 9 pages.

# STATUS: Boundary unique continuation in Lipschitz domains of revolution (problem N100)

Version 1, final text of 29 December 2026, 17:42 PT. 9 pages, `amsart`, 16 references. Problem N100 (P132-Q2), Lin's boundary uniqueness conjecture as recalled by Logunov, Malinnikova, Nadirashvili and Nazarov, GAFA 31 (2021), Section 2.1. The paper proves the conjecture for domains of revolution and sets U that are unions of orbits; for general Lipschitz domains, and for sets U that are not invariant, the conjecture stays open.

`main.tex` md5 35ccf16bd40f67e865c95d37bfb5498e; `main.pdf` md5 6ea46a90fc4076ddd5365494d4561fa3 (changes with every build). Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes.

## Paper audits

| report | md5 | verdict |
|---|---|---|
| `AUDIT_paper_1.md` (programs: `code_audit1/`) | 5236521cc97552fada349591700ba090 | ACCEPT WITH FIXES; fatal 0, major 0, minor 3, cosmetic 8 |
| `AUDIT_paper_2.md` (patch: `code_audit2/`) | b5ae06bed66890381e8acf1aff649e7b | ACCEPT WITH FIXES; fatal 0, major 0, minor 3, cosmetic 4 |

Audited text: draft of 29 December 2026, 15:47 PT, `main.tex` md5 1af47c3f1c448adf4fc3ef41ef5cfbef, 8 pages. Both auditors derived all proofs again and found no error in a theorem or a proof. No number of a theorem, lemma, proposition, section or formula changed. New: Section 2.5 with Lemma 2.2 and formula (2.6), Remark 5.3, reference [16].

## Fixes of both audits and where they were made

| place | audit 1 | audit 2 | text in the paper |
|---|---|---|---|
| Abstract, sentence on the known cases | 3 | 3(a) | audit 2 |
| Abstract, last sentence (both factors) | 4 | - | audit 1 |
| 1.1, the plane | optional | 7 | audit 2, with [16] (named in both reports; Crossref record checked at the merge) |
| 1.1, h >= 0 (Dahlberg) | 8 | - | audit 1 |
| 1.1, "nearly flat": meaning, definition, proof for convex and quasiconvex domains | 3 | 3(b) | audit 2 (instead of the footnote of audit 1) |
| 1.2, first sentence (U is invariant) | 1 | 1 | audit 2 |
| 1.2, the axis; Lipschitz domains of R^d; new Section 2.5, Lemma 2.2 | 2 | 2 | audit 2 (the shorter proof of audit 1 by a reflection is in its report) |
| 1.2, example: Gamma named, reason (two orthogonal normals), "nearly flat" | 5 | 3(c) | both |
| Theorem 2(b): Lipschitz part defined, lattice of rank m | 9 | 6 | both |
| End of 1.3: "nowhere nearly flat"; sets U that are not invariant | 1 | 3(d) | both |
| After Proposition 5.2: new Remark 5.3 (analyticity on almost every orbit) | 7 | - | audit 1 |
| 6, Proposition 6.1: closure of the cone | - | 4 | audit 2 |
| 7, case (b): everything modulo the lattice | - | 6 | audit 2 |
| 7.1, barrier with constants | - | 5 | audit 2 |
| 7.1, what changes in Section 4 and Lemma 5.1 | 10 | - | audit 1 |
| 7.2, basis: one of n, -n; the measure | 6 | 6 | both |
| 7.2, Lemma 5.1 | 11 | - | audit 1; the coordinates (x_1, x_2) are now named before this sentence |

## Not applied, and why

* Audit 1, issue 5, second part (another example, with a dense set of re-entrant edges): optional strengthening, in one report only.
* Audit 1, optional reference to Wang (the example of Bourgain and Wolff in C^{1,alpha} domains): optional, in one report only.
* Audit 2, optional remarks: the condition "does not meet the line" in the abstract could be dropped; Theorem 1 holds also if h is bounded only near U. Left out for the same reason.

**Correction to audit 1.** Its issue 3 cites the definition of quasiconvex domains in [Cai] as "Definition 1.1". The right number is 1.2, as in audit 2 and in the paper (arXiv version 3 and the preprint of the submitted version, both seen at the merge). The article in the journal could not be opened; its numbering was not compared.

## Checks at the merge

The source was compared with the audited source word by word: only the places of the table are changed. All 9 pages of the new PDF were read. The proof of Lemma 2.2 (new in the paper, from audit 2) was checked line by line by the merger, who is the author of audit 1 and has an own proof of the same statement. The definition in [Cai] was compared with the condition in Section 1.1. The texts taken from audit 1 (see the table) were written by the merger and had no second reader; the only one with mathematical content is Remark 5.3, which follows from the first part of the proof of Proposition 5.2 and is not used anywhere.

## Contents

* **Theorem 1.** Omega a domain of revolution in R^d, d >= 3, over a planar domain G whose boundary is Lipschitz near Gamma (any constant); h bounded and harmonic, h = 0 on U (all orbits over Gamma), grad h has the nontangential limit 0 on E in U with sigma(E) > 0. Then h = 0. The function h need not be symmetric. By Lemma 2.2 this contains all Lipschitz domains of R^d that are invariant under the rotations, and all invariant open sets U.
* **Theorem 2.** (a) Domains invariant under the rotations of both factors of R^{d_1} x R^{d_2}, d_1, d_2 >= 2. (b) Cylinders G x R^m, h periodic in R^m.
* An example of a domain whose boundary is nowhere nearly flat (Section 1.2), so that no earlier theorem applies.

**Why a new paper.** The papers `boundary-doubling-c1-domains`, `boundary-doubling-cones` and `boundary-sign-changes` treat the doubling index and the sign changes at the boundary (N099), not the set where the gradient vanishes.

## Sources (md5)

| File in `targets/centres-revolution-positivity/` | md5 |
|---|---|
| `constructor_A.md`, Part B | 882c62336eaed83d30e9d772f83049b4 |
| `audit_hostile_A.md`, Part B (VALID WITH FIXES, B-1 to B-5) | 3378248c3d31871b71c82857998549cb |
| `blind_reconstruction_A.md`, B1 (PROVED, level 1) | 26692b0cc9def2f04ecd77b3defe7fd9 |

| Part of the paper | Origin |
|---|---|
| Lemmas 2.1, 3.1, 4.1, 5.1, Proposition 6.1 | blind reconstruction, Steps 0, 1, 2, 3, 5 |
| Proposition 5.2 | blind reconstruction, Step 4, with a shorter proof that the limit function is real-analytic |
| Idea of the whole proof, Theorem 2 | constructor, Part B; fix B-4 of the hostile audit |
| Lemma 2.2, reason for "nearly flat" in Section 1.1 | paper audit 2 |

Fixes B-1 to B-5 of the hostile audit are in the text since the first draft. The three points that were not in the audited targets (general G, the details of Section 7, the example and the sentence on the earlier classes) were checked in both paper audits: correct, the last one with the fixes above.

## References

Crossref records of [AE], [AEK], [BLRR], [BW], [Cai], [Dah], [KN], [Lin], [LMNN], [Tol], [Vit]; arXiv texts of [BLRR] (Remark 4.3.2), [Cai] (Definition 1.2), [CJPP], [JT], [LMNN] (Section 2.1), [QZ], [Tol]; scan of [AEK]; text of [Mat], Theorem 2.12; [Pom], Theorem 6.8, from articles that quote it. No computation is used.
