Curated by Paata Ivanisvili

# STATUS: paper/fiid-three-colouring

**Status: draft 1, before the paper audits.** The results of the target passed their checks (`targets/fiid-three-colouring/AUDIT.md`, verdicts VERIFIED for the main results and for the extension).

- Title: *Factor of i.i.d. colourings of regular trees and the measurable chromatic number of F₂*. Problem N193.
- 12 pages, 17 references. Draft finished 23:27 PT, 21 December 2026.

| file | md5 |
|---|---|
| `main.tex` | 8fd20217b7ea4d0ccdc6e99b76ad5ce5 |
| `main.pdf` | f403fef61e1f428ac6abfd99b1fb519c |
| `code/check.py` (integers and fractions of the standard library only; runs in a few seconds; output `code/check.out`) | 1a2b28e86ab46945a17234615fb1c7a0 |

Sources: `constructor_A.md` (0c404de87c9f95dfb927f045b95a6f54), `audit_hostile_A.md` (232145102756582d598dd95752ac890f), `blind_reconstruction_A.md` (bbc3b04b8f8caa24325821209e79f0cc), `audit_extension_B.md` (4a60b2a0b2443a6e114f49eb592381b1).

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build.

## Main statements
1. Theorem 1.1: if x g′(x) < g(x) on (0,1] for the explicit polynomial g = g_(d,k), then T_d has an Aut(T_d)-FIID proper k-colouring.
2. Theorem 1.2: this gives k colours for all k ≥ 3 and 3 ≤ d ≤ 1 + k log k.
3. Theorem 1.3: least number of colours 3 for d = 3, 4; 3 or 4 for d = 5; 4 for d = 6; 4 or 5 for d = 7, 8, 9; 5 or 6 for d = 10, 11, 12.
4. Corollary 1.4: measurable chromatic number of the Bernoulli shifts of F_n (3 for n = 2, 4 for n = 3), exact and approximate.
5. Theorem 1.5: k(1−1/k)^(d/2) ≥ 1 is necessary, also for approximate colourings and for all simply transitive groups.

## Which proofs are used
- *Theorem 1.1:* the proof of the blind reconstruction (one uniformly random order of all vertices). It is shorter than the proof in `constructor_A.md` (small time steps, differential equations, finite certificate). So the lemma on finite influence and the certificates of `constructor_A.md` are not needed in the paper.
- *Theorem 1.2:* a new, shorter proof by the writer (Lemma 3.4, Proposition 3.5). The statement is Theorem B of `audit_extension_B.md`, which has a different proof; the writer has read that proof line by line.
- *Theorem 1.5:* the first moment count of the blind reconstruction.

## What was checked by whom
- **By at least two readers:** Theorem 1.3 for d ≤ 6; Theorem 1.5; Corollary 1.4 for n = 2, 3 and base [0,1]; the statement of Theorem 1.2 (two proofs); condition (1.2) for (9,5) and (12,6) (Sturm chains, exact root counts, Bernstein coefficients).
- **Theorem 1.1:** proved in the blind reconstruction and read line by line by the writer, who is also the author of the hostile audit. The hostile audit itself concerns the other proof of the upper bounds.
- **Checked only by the writer; the paper auditors should read them carefully:** Lemma 3.4 and Proposition 3.5 (the new proof), Remark 2.5 (condition (1.2) is almost necessary for the rule), Corollary 1.4 for the approximate number and for general base spaces. Remark 2.6 (the colouring is not finitary) is a sketch in the blind reconstruction; the full proof is by the writer.

## Deviations from the reports
- Not in the paper: 6 colours for d = 13 (on the sheet N193). It needs type-dependent activation and the certificate for (13,6) with Proposition 7 of `constructor_A.md`. Theorem 1.2 gives 7 colours for d = 13.
- Corrections of the hostile audit: F1 (the asymptotic constant is known) and F2 (credits) are in Sections 1.2, 1.3 and Remark 4.1; F3 and F4 concern the other proof.
- Added credit: Problem 6.61 of the survey of Kechris and Marks.

## Points that a referee should check first
1. Lemma 2.3, Step 1, Case 1: the event Q_i, the case distinction after it, and the factor (1−r)g′(x_(n−1)(r))/(d−1); then Step 2 (small steps in t).
2. The proof of Theorem 1.1: the two applications of (R2).
3. Lemma 3.4 (the convex combination) and Proposition 3.5 (inequality (3.4), the constants 0.51 and 0.45, the integer check for 6 ≤ k ≤ 99).
4. Lemma 3.3: the Bernstein coefficients (`code/check.out`).
5. Theorem 1.5, Step 2 (vertices that are not good) and Step 3 (inequality (4.3)).
6. Credits in Section 1.2. The search for earlier exact colourings is described in `audit_hostile_A.md`, Section 3, point 11.
