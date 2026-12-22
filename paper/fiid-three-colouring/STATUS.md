Curated by Paata Ivanisvili

# STATUS: paper/fiid-three-colouring

**Status: draft 1, before the paper audits.** The results of the target passed a hostile audit and a blind reconstruction (`targets/fiid-three-colouring/AUDIT.md`, verdict VERIFIED).

- Title: *Factor of i.i.d. colourings of regular trees and the measurable chromatic number of F₂*. Problem N193.
- 12 pages, 17 references. Draft finished 23:18 PT, 21 December 2026.

| file | md5 |
|---|---|
| `main.tex` | 115ddbb4c60f5b54f1ff30af7fbbdc61 |
| `main.pdf` | 7999828565728944750c9bd3c8a7d889 |
| `code/check.py` (exact rational arithmetic, standard library only) | 8ddabdff2734ee829ee4316d9d5cc663 |

Sources: `constructor_A.md` (0c404de87c9f95dfb927f045b95a6f54), `audit_hostile_A.md` (232145102756582d598dd95752ac890f), `blind_reconstruction_A.md` (bbc3b04b8f8caa24325821209e79f0cc).

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build.

## Which proof is used
The proof of the upper bounds is the one of the blind reconstruction (one uniformly random order of all vertices, the closed equation x = (1−t)g(x), polynomial condition). It is shorter than the proof in `constructor_A.md` (small time steps, differential equations, finite certificate), and for d = 4, 5, 6 it can be checked by hand. So the lemma on finite influence and the certificates of `constructor_A.md` are not needed. The proof of Theorem 1.4 is the first moment count of the blind reconstruction. The writer checked both proofs line by line.

## What the two checks cover, and what they do not cover
- **Covered by both checks:** Theorem 1.2 for d = 3, 4, 5, 6 (upper and lower bounds); Theorem 1.4; Corollary 1.3 for n = 2, 3 and base [0,1].
- **Theorem 1.1:** proved in the blind reconstruction, read line by line by the hostile auditor (who is also the writer). The hostile audit itself was about the other proof.
- **Theorem 1.2 for 7 ≤ d ≤ 12** (Lemma 3.3 and Lemma 3.5): the condition for (9,5) and (12,6) was decided in the blind reconstruction by Sturm chains ("for information only") and again by the writer, with exact root counts and with the Bernstein coefficients in the text. The upper bound 5 for d ≤ 9 also follows from the certificate in `audit_hostile_A.md`, A4, which is in a separate check.
- **Checked only by the writer; complete proofs are in the text; the paper auditors should read them carefully:** Remark 2.5 (condition (1.2) is almost necessary for the rule), Remark 3.4 (k = d), Proposition 3.6 (large degree), Corollary 1.3 for the approximate chromatic number and for general base spaces. Remark 2.6 (not finitary) is in the blind reconstruction as a sketch; the full proof is new.

## Deviations from the reports
- Not in the paper: 6 colours for d = 13. It needs a rule with priorities and a certificate for a system of differential equations (`audit_hostile_A.md`, A4). With the rule of the paper one gets 7 colours for d = 13.
- Corrections of the hostile audit: F1 (the asymptotic constant is known: Section 1.2, Proposition 3.6), F2 (credits: Sections 1.2, 1.3, Remark 4.1) are in the text; F3 and F4 concern the other proof.
- Added credit: Problem 6.61 of the survey of Kechris and Marks (measurable chromatic number of the shift of F_n for all n).

## Points that a referee should check first
1. Lemma 2.3, Step 1, Case 1: the event Q_i, the case distinction after it, and the factor (1−r)g′(x_{n−1}(r))/(d−1); then Step 2 (small steps in t).
2. The proof of Theorem 1.1: the two applications of (R2).
3. Lemma 3.3: the Bernstein coefficients (`code/check.py`, `code/check.out`).
4. Theorem 1.4, Step 2 (vertices that are not good) and Step 3 (inequality (4.3)).
5. Credits in Section 1.2. The search for earlier exact colourings is described in `audit_hostile_A.md`, Section 3, point 11.
