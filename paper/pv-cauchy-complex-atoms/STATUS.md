Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-complex-atoms (problem N054)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 2, 30 December 2026, 00:55 PT).

**30 December 2026, 23:23 PT: note on a later paper.** The sentence “For the complex ones we still do not know one.” in the note of 07:16 PT in Section 5 is replaced: the complex solutions have a parametrization now, too, by planar flat surfaces with a sign and embeddings of them (`paper/cauchy-planar-flat-surfaces`, Theorems 1.1 and 1.2, final). With atoms the equation itself remains at every atom, for positive and for complex solutions. This is the note that is announced at the end of this file. One reference added, [PF]; [CC] is cited as version 1.2 now (only Theorem 1.6 is used, its number is the same). No theorem, no proof and no number of a statement changed; the paper stays final. The new sentences were not read by the paper auditors; one more reader compared them with the cited theorems. `main.tex` md5 2573ec5528c8610b3f80e2eb315e9a38 (before: c87d61502b4913ad3a8f5a67ca75dee2), `main.pdf` md5 e662c25bd04b6eccd27d14388dcdc35f, 10 pages.

**30 December 2026, 07:16 PT: note on a later paper.** Dated note in Section 5: the positive solutions are described by folded combs and conformal embeddings of them; for complex ones nothing changes (`paper/cauchy-combs`, Theorem 1.6, version 1.1, final). One reference added; no theorem and no proof changed. `main.tex` md5 c87d61502b4913ad3a8f5a67ca75dee2 (before: 5dc02be74da0a5cc054fc86e73e64686), `main.pdf` 10 pages.

"Complex measures with vanishing Cauchy transform: a criterion, and the atoms of the solutions". 10 pages (version 1: 9), 15 references, `amsart`. Target: `targets/cauchy-transform-zero-3`. Merged by paper auditor 1. History: `REVISIONS.md`.

| | |
|---|---|
| `main.tex` | md5 5dc02be74da0a5cc054fc86e73e64686 (audited version 1: 998249a16a89df4c82a6355d0af124db) |
| `main.pdf` | md5 38ddf06dfb6f774674fab752cef2499e (changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 393f84bb3db801d1f4e6078396f66811: ACCEPT WITH FIXES (0 fatal, 0 major, 3 minor, 4 cosmetic, 3 optional); programs with output in `code_audit1/` (in the report: `n054_atoms_paper_audit1_code/`; they only look for errors) |
| Audit 2 | `AUDIT_paper_2.md`, md5 e43b647284f079b6e343c682ce005d03: ACCEPT WITH FIXES (0 fatal, 0 major, 1 minor, 2 cosmetic, 4 optional); its script was not kept |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull or underfull boxes. The numbers of all theorems, lemmas, remarks, equations and sections are those of version 1. No statement and no constant was changed; the proofs have three added explanations (A2.o1, A2.o2, A2.o3) and one added normalization (A1.7).

## Fixes of the two audits (A1, A2 = audits 1, 2; o = optional item)

| Item | Place | What was done |
|---|---|---|
| A2.1 (minor, credit) | Section 1.4, "Structure" | positive solutions: Tolsa's theorem **and** [Z, Theorem 1], which excludes a part of zero linear density; complex solutions: [S, Theorem 1] |
| A1.3 (minor) | same place | the structure theorem is used in one direction of Theorem 1.1 and in Corollary 1.5 |
| A1.1 (minor, credit) | Section 1.2 | the criterion for atoms plus a density on a rectifiable set is [S, Remark 10.2] |
| A1.2 (minor, credit) | Section 1.4, new paragraph | [L, Theorem 1.7]: positive masses at given points plus a small density on arcs |
| A1.4 | Section 1.1 | "almost every point of every vortex sheet" |
| A2.3 | Section 1.1 | quotation from [JN] with "[t]he" |
| A1.5 | Section 1.4 | the circulations in Chapter 8 of [ON] are real; no conflict with Theorem 1.3(c) |
| A2.2 | Section 1.4 | [NO]: "suitable complex circulations, not all zero" |
| A1.6 | Section 1.2 | \|A\| is the length for A ⊂ ℝ |
| A1.7 | Section 4.2 | η_0 ≤ 1/4, needed for (4.2) |
| A2.o1 | Section 2.3, Step 3 | why a(r) is continuous: a(r) = \|G∩B(x,r)\|/(πr²) with a fixed set G |
| A2.o2 | Section 2.1, proof of Remark 1.2 | the last term tends to 0 in measure |
| A2.o3 | Section 4.2, end | positive mutual distances of the points and the sets A_j (with the bound for dist(z_c,A_j), which Section 4.4 uses, too) |
| A1.o1 | Section 4.5(b) | the three points are a case of [NO] |
| A1.o2 | Section 5 | some of the undecided families have an equilibrium: six masses 1, three masses −1 |
| A1.o3 | Section 1.2 | the identity (𝒞ν)² = 2𝒞(C(ν)ν), [MPV, Theorem 2.2], with its hypotheses |

A2.o4 concerns the sheet only; see `CHANGES.md` of the merge. Everything was applied; nothing was refused. The two reports do not contradict each other. After the fixes every changed place was read again in the compiled PDF (pages 1 to 5, 7, 9, 10).

## Older record (version 1, 30 December 2026, 00:01 PT; shortened)

Sources: A = `constructor_A.md` with `errata_A.md` (md5 9e79c1aa2faeb55956be047d0c26e6de), H = hostile audit (all claims VALID; 2a9a4d62fe68929205238bb734e2f67c), B = blind reconstruction (Theorems 1 to 5 PROVED, level 1; 2fef49f5aae2d4f1aae96630d4188141), I = integrator.

| Statement | Printed proof | Checked by |
|---|---|---|
| Theorem 1.1 (criterion), Remark 1.2 | B, Steps 1 to 4; in Step 3 the function a(r) is A's; the remark is A's | H (A's proof), B, I, both paper audits |
| Theorem 1.1(c) (pointwise form, density) | from the same proof; item 6 of H | H, B, I, both paper audits |
| Remark 2.2 | H, Section 2 | H, I, both paper audits |
| Theorem 1.3(a) (infinite families) | B (atoms placed one after the other); A's proof is different and was checked by H | B, I, both paper audits |
| Theorem 1.3(b), existence | O'Neil; compactness as in A and B | H, B, I, both paper audits |
| Theorem 1.3(c), four masses | B (with 1/z_i) | H (A's proof), B, I, both paper audits |
| Theorem 1.4 (prescribed masses on a set) | B (product of functions Φ_j, Tychonoff); A's proof is different and was checked by H | B, I, both paper audits; numerical test in `code_audit1/check_prescribed_masses.py` |
| Corollary 1.5 | A, B | H, B, I, both paper audits |

Deviations from the audited text of the target: Theorem 2 of the target (approximation by elementary solutions with exactly the same large atoms) is not in the paper, because its proof depends on the approximation theorem of `targets/pv-cauchy-measures-3`, which is in no paper; it is on the sheet, (I)(b). A solution may be 0 in this paper. O'Neil's Theorem 8.1.1 is quoted for real masses, as he means it.

Quoted results: [S] and [Z] are final papers of the project. [L] is quoted for comparison only (Section 1.1, Theorem 1.3(a), and [L, Theorem 1.7]); both of its paper audits found Theorems 1.6 and 1.7 valid. If the numbers in [L] change, Section 1.4 has to be changed. (Added on 31 December 2026: compared with the final version of [L], `paper/pv-cauchy-level-domains`; the numbers have not changed.)

**Added on 2026-12-30, 15:27 PT.** The sentence in Section 5 of the paper that no parametrization of the complex solutions is known, except on a line and on a Lipschitz graph, describes the state before Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom). The paper itself is not changed; a dated note can follow when the papers with these proofs are final.
