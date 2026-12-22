Curated by Paata Ivanisvili

# STATUS — paper/barker-larman-counterexample

## Version 2 (22 December 2026, 03:24 PT): the new part waits for two paper readings

Version 2 adds bodies with **real-analytic** boundaries: Theorem 3, with a complete proof in the new Section 11. The verified part is not touched: Sections 2–10 are byte for byte the text of the final version 1.

| | `main.tex` | `main.pdf` | State |
|---|---|---|---|
| Version 1 (01:38 PT) | c9571e2afa4d85a2b49484b9a7139d30, 912 lines | 0c39572c4ef41225209043b8bc735abe, 20 pages | **FINAL**, C^∞ boundaries only; in the history of the repository (commit 33850f4c) |
| Version 2 | f2a4716ca0840132d61f1596fdb6ad52, 1289 lines | 9b2748ddcbb6df96c7aa64cdaf347c6d, 28 pages, 21 references | new part not read by anybody except its author |

Build of version 2: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

### Checks

| Statement | Checks so far |
|---|---|
| Theorem 1, Corollary 1, Theorem 2, Sections 2–10, Remarks 12.1–12.3 | as for version 1, see below. After the merge paper auditor 1 also read version 1 itself: ACCEPT, no open issue (`AUDIT_paper_1.md`, Section 6; md5 now 501d4e889afabdc6988753a34aae6c96) |
| Theorem 3 (the statement) | target `barker-larman-analytic`: hostile audit VALID, blind reconstruction of level 1 VALID with own complete proof (`targets/barker-larman-analytic/AUDIT.md`). Formula (1.4) is in the blind reconstruction only; it was recomputed when the result was recorded |
| **Section 11 (the proof as printed)** | combines steps of the two verified proofs in a new form, see `REVISIONS.md`. **Needs two readings, line by line** |
| **Remark 12.4** (f cannot be a trigonometric polynomial; in particular the separatrices of the map for f₀ are really broken) | **new, not part of the target, checked by its author only.** If a reader has doubts it can be deleted without any other change except: the last sentence of the paragraph "The pendulum" in Section 1.4 and the reference [Ush80] |

### What the readers should check first

1. Lemma 11.3(c) and (11.16): the time shift x₁ − x₂ = (4κ/3)(ϑ − π/2) + O(ε), and that each arc of poles lies at least 2 below the strip of the other family.
2. Lemma 11.4: (11.21) for the approximate families; then (11.22), the comparison with the actual families, uniformly in ϱ.
3. Lemma 11.5: the bound for G_μ in the disc |μ| ≤ R, which gives the quadratic error without bounds for derivatives of w; the exponents.
4. Lemma 11.7: the contraction with the factor 1 − ν, and that it also shows uniqueness on each side of the fixed point.
5. Remark 12.4: the Riemann surface 𝒮, and the degrees 4m and mN·deg G.
6. The changed sentences in the abstract and in Sections 1.2–1.5.

Numerical evidence (no proof uses it): `targets/barker-larman-analytic/code_recorder/formal_solution.py` (Lemma 11.2, exact recursion up to X₅ and orders of the remainder), `one_step.py` there (Lemmas 11.4 and 11.5 in the printed form), `code_audit_A/` and `code_blind_A/` (bodies, chords measured by geometry).

### Notes

- Theorem 3 contains Theorem 1. If a shorter paper is wanted, Sections 1, 2, 11 and 12 are enough (about 15 pages). Both proofs are kept, because the mechanisms are different and Sections 3–10 are verified.
- Outdated sentences in another paper, not changed: `paper/barker-larman-planar/main.tex` (version 1.2), line 535 ("Are there two different bodies with real-analytic boundaries and equal tangent chords?": yes) and line 540 (a stability estimate in some class of analytic bodies near √2B: impossible in every class that contains the bodies K_ε and their quarter turns, for instance in the class of line 161, because there equal chords do not imply equal bodies).
- The sheet N116 says that the part on real-analytic boundaries has not passed its paper audits yet. This sentence has to be changed after the two readings.

---

# Record of version 1

Status of version 1: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Tuesday 22 December 2026, 01:39 PT.

- Title: "Planar convex bodies are not determined by the lengths of their chords tangent to a disc". 20 pages, `amsart`, 19 references.
- Target: `targets/barker-larman-planar-2` (problem N116; Problem 5 in Section 7 of Alfonseca–Nazarov–Ryabogin–Yaskin, *Analysis and geometry near the unit ball*, 2023; Conjecture 2 of Barker and Larman, 2001).

| File | md5 |
|---|---|
| `main.tex` (912 lines) | c9571e2afa4d85a2b49484b9a7139d30 |
| `main.pdf` (20 pages) | 0c39572c4ef41225209043b8bc735abe |
| `AUDIT_paper_1.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 5) | 17774ed035704a8855a0aafdb7e71705 |
| `AUDIT_paper_2.md` (ACCEPT WITH FIXES; fatal 0, major 0, minor 4) | 1bc6b4f73b6825c2848260385199e007 |

Both audits read draft 2 (`main.tex` cb33d1031f1ee5b1569c01d0ace60dc4). Neither reports a gap. Both confirm the proofs for all N and p and recommend the promotion of the former Remark 11.1 to the main theorem.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. No computation is used in the proofs, so there is no folder `code/`.

## Applied fixes

- **Promotion.** Theorem 1 is now stated for all even N ≥ 4 and all p < N/2 coprime to N; new Corollary 1 for every radius r ≥ 1, including the unit disc (the local form of Problem 5); Theorem 2 for all N and p. No proof step changed.
- **Audit 1:** M1–M5. **Audit 2:** M1–M4. Every change, with the exact texts or the place where they are: `REVISIONS.md`.

## Deviations from the audits (wording only; `REVISIONS.md`, Section 4)

1. The unrefereed manuscript of October 2026 on dimensions n ≥ 4 "claims" exact counterexamples (audit 1: "contains").
2. One sentence on the constants merges the two different proposals.
3. The abstract says that the unit disc lies in the interior of the bodies.
4. Section 1.5: "This paper does not decide whether …" instead of "We do not know whether …" (real-analytic boundaries), because an unchecked proof has been proposed; see below.
5. One clause in Remark 11.3, and one line of layout on page 1.

## Results and their checks

| Statement | Checks |
|---|---|
| Theorem 1 for N = 4, p = 1 | hostile audits A and B (VALID); blind reconstruction of level 1 (VALID, own proof by a different method); both paper audits |
| Theorem 1 for all N and p; Corollary 1 | both paper audits, complete readings with general N and p; independent derivation in `audit_hostile_A.md`, Section 8. No blind reconstruction of the general case |
| Theorem 2 | hostile audits A and B for N = 4; both paper audits for all N and p |
| Proposition 3.1 and Sections 4–10 | hostile audits A and B for N = 4; both paper audits for all N and p |

The wording of the promoted statements is that of paper auditor 1; paper auditor 2 confirmed an equivalent statement (its Section 6) but did not read this wording. The merger read the whole printed text once, and derived Corollary 1, the proof of Theorem 1 and the three remarks in Section 11 again for general N and p.

## Not in version 1

- **A proposed theorem on real-analytic bodies** (`code_audit2/optional_analytic.diff`, about 230 new lines; numerical evidence in `code_audit2/output_bodies_newton.txt`). It would settle the first open question of Section 1.5. It is not described in the audit report, and nobody has checked it. It needs its own audit.
- From the blind reconstruction: for N = 4 the boundary can be chosen to coincide with the circle of radius √2 outside four short arcs.
- The other optional suggestions of the audits (`REVISIONS.md`, Section 5).

## Notes

- `AUDIT_paper_1.md` still has two unfilled placeholders (the end time and the summary of its numerical tests, Section 4), and `AUDIT_paper_2.md` refers to a Section 7 that it does not contain. Verdicts, issues and fixes are complete in both. The md5 values above belong to the files as they were at 01:38 PT.
- The full text of [BL01] was read by paper auditor 1 and by the author of `audit_hostile_A.md`, not by the merger. The numbers of its theorems and its remark on several invariant curves are quoted from these two readings.
- The bibliographic data were checked by both paper auditors. [Had26b] and [Che26] are unrefereed; [Iv1] is `paper/barker-larman-planar`.
