Curated by Paata Ivanisvili

# STATUS: paper/sparse-information-loss-different-weights-2

**Status: DRAFT, paper audit pending** (version 0.1, 30 December 2026, 10:46 PT).

"Multilinear sparse operators and multilinear Riesz transforms with different weights, II: all components". 15 pages, 6 references, `amsart`. Problem N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14). It continues `paper/sparse-information-loss-different-weights` (Part I, final, not changed) and uses its lemmas by number. Record: `targets/sparse-information-loss-6/AUDIT.md`.

| | |
|---|---|
| `main.tex` | md5 15a739288a4e776ce3d2450f600cd154 |
| `main.pdf` | md5 a4260ecfcd54c79a48a6293b246c1e43 (contains a time stamp, changes with every build) |
| sources | `constructor_B2.md` fc2e30835ea9d282f16297bebf7309fe, `constructor_B3.md` 7a4c5fadaa9c080f79bb0adaa8eed595 (in the exchange folder: `n028_B2_audit_version.md`, `n028_B3_audit_version.md`) |
| hostile audit | `audit_hostile.md` (= `n028_more_audit_hostile.md`): Theorems 4, 5 and Corollary 1 of the sources VALID, nothing to be fixed |
| blind reconstruction | `blind_reconstruction.md` (= `n028_more_blind_reconstruction.md`), Sections 1 to 7: all claims PROVED at level 1, with smaller powers of the logarithm |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes above 5 pt.

## How often the statements were checked

| Statement of the paper | Hostile audit (constructor's proof) | Blind reconstruction (own proof) | Printed proof |
|---|---|---|---|
| Theorem 1(a), exponent | VALID, with log^m | PROVED, with the first power of the logarithm | blind reader, Sections 2, 3 |
| Theorem 1(b) | VALID, with log^(-2) | PROVED, with log^(-3/2) | blind reader, Section 4 (the constructor's example in another notation) |
| Corollary 2, m ≥ 5, m = 3, m = 4 | VALID | PROVED (for m = 4 with the condition 1/q₁+1/q₂ ≥ ½) | blind reader, Section 5; the weaker condition for m = 4: hostile auditor, Section 7, item 1 |
| Corollary 2, "in all other cases different" | m = 3, 4: VALID | not a claim | auditor; m = 2: integrator (three lines) |
| Theorem 3(a) | VALID, with log^(m+1) | PROVED, with log² | blind reader, Section 6 |
| Theorem 3(b), Corollary 4 | VALID | PROVED | blind reader, Sections 4.8, 7 |
| Theorem 3(c), n = 1, m = 2 | VALID; computer-assisted through Part I, Lemma 6.3 | PROVED, with the same lemma | blind reader, Section 7 |

So every exponent has two independent proofs. **The printed proofs of Theorems 1(a), 3(a), 3(c) and the smaller powers of the logarithm were read, besides their author, only by the integrator.**

## Integrator's checks

Every printed step was derived again while writing. All identities and inequalities between the exponents were tested in exact arithmetic for 6000 random exponent vectors and all index sets (`targets/sparse-information-loss-6/code_integrator/exponents.py`); the proofs do not use this. Bibliographic data: DOI records of the five published references, opened on 30 December 2026.

## Planned with the next version

The words "computer-assisted" in Theorem 3(c) (issue 3 of the hostile audit; now only in Remark 5.6).

## Points that a paper auditor should attack

1. Section 2: do the statements agree with Part I (Lemmas 2.1, 2.2, 2.4, 3.4, 5.1, Section 5.3)? In the case (β) the sets H_R are contained in E_R.
2. Lemma 3.1 and Lemma 3.2: the cubes F ∈ 𝒱_z in F₀ lie in children of F₀; π_i(R) ⊊ R₀.
3. Lemma 3.3: the sets E′_R are disjoint; the count of the cubes with the same stopping cube; Hölder's inequality with the exponent 1/T.
4. Proposition 3.5: e(I) ≥ 𝔢, also for |I| = 1.
5. Section 4.4: which terms are local and which are separated; the factor with one χ less. Section 4.5: (d) the cancellation if several functions have the core; (f) the chain of nodes.
6. Lemma 5.1: the number of the classes 𝒱_z. Lemma 5.2(b): the test on all generations at once; Carleson's theorem for p_i > 2.
7. Lemma 5.5(b): the sum over the levels a. Section 5.4: Proposition 5.3 is used for the balanced intervals of the second kind of Part I.
8. Section 6.2: the equivalences for m = 2, 3, 4.
