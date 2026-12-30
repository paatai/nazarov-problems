Curated by Paata Ivanisvili

# STATUS: paper/multilinear-llogl

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 1.0, 29 December 2026, 22:57 PT).

"An m-linear L log L theorem and sparse operators on a weighted space". 8 pages (draft: 8), 14 references (draft: 13), `amsart`. Problem N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14), part A2: one weight, all components, p < 2. Record: `targets/sparse-information-loss-5/AUDIT.md`, section "Part A2".

| | |
|---|---|
| `main.tex` | md5 1c1f5a4eba7c189ed98355dfca486355 (audited draft: facd9390dd9eb59922006f3e10b264f1) |
| `main.pdf` | md5 94e9c9ae48a10f227a083ae9b6570b26 (changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 689ea0d28ea22bad70d2686481a67be0: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 3 cosmetic, 5 optional) |
| Audit 2 | `AUDIT_paper_2.md`, md5 003216805afb25dc2a61b1952566e749: ACCEPT WITH FIXES (0 fatal, 0 major, 3 minor, 4 cosmetic, 3 optional); programs in `code_audit2/` (in the report: `n028_llogl_audit_2_code/`; evidence only) |

Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. The numbers of all theorems, lemmas, equations and sections are those of the draft (35 labels compared); the numbers in the bibliography have changed ([BW] is new). No estimate, exponent or constant was changed. No proof uses a computation.

## Fixes of the two audits (merged by paper auditor 2)

| Item | Place | What was done |
|---|---|---|
| A2 1 (minor) = A1 O1; A1 1 (minor) | Theorem 1, abstract | the hypothesis that f vanishes outside I was never used and is dropped; ∫_I f > 0 in place of "not identically zero"; text of audit 1. No word of the proof changed |
| the same | Corollary 2; first sentence after it | here f = 0 outside I is needed, and it is stated now |
| A1 1 (minor) | first lines of Section 2; proof of Theorem 3(b) | ∫ f > 0 in place of "not identically zero" |
| A1 3 (minor, credit) | Section 1.3, "The case m = 1" | what Stein proves (Theorems 1, 2, 3), and what Jodeit, Kenig and Shaw prove; text of audit 1 |
| A2 2 (minor) | proof of Theorem 4(c) | reference to Section 8.2 of the one-weight paper, where the cubes Q_I are defined, and the reason why the smaller cubes lie in two balls |
| A2 3 (minor) | Section 6, item 2 | the additional hypothesis in the result of the paper on different weights |
| A1 4, A2 6 (cosmetic) | Section 1.2 | pointwise domination: regular kernels, a sum of 3^n operators, number in [CAR]. In the merge "up to a constant factor" was added, and "Section 2" in [CAR], where the multilinear version is proved |
| A1 2 = A2 4 (cosmetic) | proof of Lemma 4.1 | the index set of the sum; text of audit 1 |
| A1 5 = A2 5 (cosmetic) | first lines of Section 5 | reference for N < ∞ |
| A2 7 (cosmetic) | preamble | 22 unused macros removed |
| A1 O2 (optional) | Theorem 4(c) | applied: the statement holds for every ϑ ≤ 1/8. The proof was complete in the draft (the examples are ⅛-porous); both auditors checked it |
| A1 O3 (optional) | Section 6, item 1; bibliography | applied: the theorem of Bourgain and Wolff. Auditor 2 opened the source in the merge |
| A1 O4 (optional) | abstract | applied: "the largest norm of the components" |

**Not applied:** A1 O5 and the remarks of audit 2 on the sheet (the sheet was not changed in this merge; texts in `CHANGES.md` of the merge). Optional items of audit 2 that only one reader has checked: A (Theorem 1 for f ∈ L¹(ℝ), and the converse inequality), B (for n ≥ 2 the inequality (1.3) is needed only for |E| ≥ (1−δ)|J|), C (the paper of Jodeit and Shaw, 1982; for this place the text of audit 1 was taken). The exact texts are in `AUDIT_paper_2.md`, Section 4.

## Sources and earlier checks (records of the draft, shortened)

| | |
|---|---|
| constructor | `targets/sparse-information-loss-5/constructor_A2.md`, md5 af538a486fa1a83abbbf6b4660fe3648 |
| hostile audit | `targets/sparse-information-loss-5/audit_hostile_A2.md`, md5 441548aa4b42f0d594a6b3874b86f4b6: all claims VALID (of the constructor's proofs) |
| blind reconstruction | `targets/sparse-information-loss-5/blind_reconstruction_A2.md`, md5 ddfa40f2710b4dd64f379d40c74f1f8a: Claims 1–5 PROVED, level 1 |
| used without proof | `paper/sparse-information-loss-multilinear`, version 1.0, md5 a7fe03fe42e3dea4f53a186463b12eaf: Section 2.1, Lemma 2.3, Lemma 5.1, (5.2), Proposition 5.3, (5.6), proof of Theorem 2(b), Theorem 2(c), Corollary 4, Sections 8.1–8.4. Both auditors compared the numbers and the statements |

**Which proofs are in the paper.** The proofs of Theorems 1 and 3 and of Proposition 5.1 are those of the blind reconstruction, because they are shorter and give more. The constructor proves Theorem 1 with three area integrals and has the double interval on the right side. So the hostile audit does not cover the proofs in Sections 2 to 4. In the draft they had been read by the integrator only; now both paper auditors have derived them line by line and found no gap. From the constructor and the audited text: Theorem 4 (upper bounds), Corollary 5. From the hostile auditor: Remark 5.2. Corollary 2 was also proved by the blind reader of part B with another argument (Claim 8 there).

**How often the statements were checked.** Theorem 1 with the same interval on both sides, for f that vanishes outside I: blind reconstruction, integrator, two paper audits. Theorem 1 for arbitrary bounded support: two paper audits (the proof is the same). Theorems 3 and 4, Corollaries 2 and 5: blind reconstruction, integrator, two paper audits; the statements on sparse operators also: constructor and hostile audit. The thirteen points that the draft listed for the auditors were answered in both reports (`AUDIT_paper_2.md`, Section 2, one by one).

**Changes against the statements of the constructor.** Theorem 1: the same interval on both sides, and no condition on the support. Theorem 3 (local lower bound) is stated for its own sake; Corollary 2 (maximal function) is new. Theorem 4(c): every ϑ ≤ 1/8.

Continuation (30 December 2026): for n = 3, m = 2 an L log L theorem on cubes, and the exponents of Theorem 4 for all sparse families, are proved in `targets/sparse-information-loss-6` (text A6, computer-assisted; sheet N028, Theorems 11(e) and 12(b)). The local lower bound of Theorem 3(a) for n ≥ 2 (Section 6, item 1) is not decided by it. This paper is not changed.
