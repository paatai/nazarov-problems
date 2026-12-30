Curated by Paata Ivanisvili

# STATUS of paper/nodal-four-arms-projective

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 14:17 PT: one word; the paper stays FINAL.** In the dated note at the end of Section 9 the word `(drafts)` is deleted: the cited papers `nodal-four-arms-projective-2` and `nodal-lines-topology-transport` are final now (version 1.1 each, two paper audits each). No theorem, proof or number changed. `main.tex` md5 `15d6d5f522feeffaa0a42582b40d7bde` (before: `8e22a31fed34bba7baa5a6354cc94004`), `main.pdf` md5 `d5906a2401d37289a9d9c445cd050ab8` (changes with every build), 21 pages as before.

**30 December 2026, 11:33 PT: dated note in the section on open problems.** Problem 5 of the list is answered (the mean number of sign changes tends to infinity), and there are partial answers to Problems 1, 2 and 4 (`paper/nodal-four-arms-projective-2`, `paper/nodal-lines-topology-transport`, drafts at that time, final since 13:19 PT and 12:13 PT; `targets/nodal-large-components-2/AUDIT.md`). No theorem and no proof changed. `main.pdf` has now 21 pages. `main.tex` md5 8e22a31fed34bba7baa5a6354cc94004 (before: 491857f45b38a25accd7d2dd264a5592).

"Four arms on the projective plane and large nodal components of random spherical harmonics". Version 2.1, 30 December 2026, 02:16 PT (audited draft: version 2.0, 30 December 2026, 01:14 PT). Problem N091 (Nazarov and Sodin 2010, Question 6.2), items (7) to (10) of the sheet; it stays partial. The proofs use no computation.

| | |
|---|---|
| Pages | 20 (draft: 20), 20 references (19), `amsart` |
| `main.tex` | md5 `491857f45b38a25accd7d2dd264a5592` (draft: `ff48eb6845d20b4af2fb1a712634a01a`) |
| `main.pdf` | md5 `b5956512f1fc5808e6af6b75ab453fed` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `0971414d17241fcc9fbf4d5cf471fdee`; test in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `fba10c83404132795d7a76b5ac3efa1d`; its only test is described there, without a program |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes.

## Results

1. **Theorem 1.1:** c n²R^(−C) ≤ E N_R(f_n) ≤ C n²R^(−1−c) for all n ≥ 1 and 1 ≤ R ≤ cn; the same for the random plane wave in the disc of radius T ≥ C R^C. The upper bound is known in this collection (sheet N091, item (1)); here it has a short proof from the theorem on arcs.
2. **Corollary 1.2:** components with a diameter between R/n and R^(C_*)/n; diameters of at least n^(−α); the plane wave.
3. **Theorem 1.3:** for even n ≥ 4 a zero saddle has four arms to every distance with probability at least 2/((n−1)(n+2)). **Theorem 1.4:** lower bound c r^(−C) for the plane wave and for all n.
4. **Theorem 1.5:** E N_R ≥ c n²R^(−5/2) π_4(4R)^11 − C; E N_R ≥ c n^(1/6) π_4(4R) − C for R ≤ n^(2/3).

The constants are not explicit.

## Fixes of the two audits (texts: `REVISIONS.md`)

Both audits derived all proofs again and found no gap. Audit 1: 3 minor, 2 cosmetic. Audit 2: 6 minor, 5 cosmetic.

| fix | place | what was done |
|---|---|---|
| A1.1 = A2.1 | Section 1.2 | the range of r in the quoted upper bound for four arms (without it the sentence contradicts Theorem 1.3); not used in the paper. Text of audit 2, which has the theorem number |
| A1.2 | Corollary 1.2, Section 8.4 | new part (c): the plane wave. The sheet says that the paper contains it |
| A1.3 = A2.9 | Section 8.4 | the case in which R^(C_*) lies between cn and n (text of audit 2) |
| A1.4 = A2.10 | Section 9, (1) | one component, for even n at least two, with the reason (text of audit 2) |
| A1.5 | line 1, preamble | first line; two unused macros deleted |
| A2.2 | Section 8.2, Step 3 | the hypothesis that the C² norm of F is at most log n, which was used and not written, and its probability |
| A2.3 | proof of Lemma 4.1 | the quoted formula is stated for arguments larger than 1; why it holds for cos(r/N) |
| A2.4 | Section 1.1 | Question 6.2 quoted verbatim |
| A2.5 | Section 1.1 | "of diameter at least R/n" |
| A2.6 | Section 1.3 | crossing estimates need the symmetries of the square; new reference [12] |
| A2.7, A2.8 | abstract; proof of Theorem 1.5 | n ≥ 4; the case p = 0 |
| A2.11 | heading of Section 3.2 | no warnings any more |

Optional items:

| item | decision |
|---|---|
| A1.O1: value of T_0(R) in Theorem 1.1(b) | done: "all T ≥ C R^C"; audit 2 derived the same value in its notes on Section 8.3 |
| A2, 1: Corollary 1.2(a) for the plane wave | done together with A1.2 |
| A2, 3, 4, 5: one reason each in Section 7.4, in Step 3 of Lemma 7.8 and in Section 8.3 | done, with the reasons that audit 2 gives |
| A2, 2: constant 5.4 in Lemma 4.1 | not done: every such constant works, no gain |
| A1.O2: second derivation of the number (n−1)(n+2) by the theorem of Poincaré and Hopf | not done: proposed and derived in one report only; the proof in Section 3.4 is complete. The derivation is kept in `AUDIT_paper_1.md`, notes on Section 3.4 |

Changes by the merger: "version 1.1" in the reference to `paper/nodal-four-arms`; the last page is 26 pt longer, so that the references end on page 20.

## Cross references with `paper/nodal-four-arms` (version 1.1, final)

- Here [15, Theorem 1.1] is the upper bound for four arms, for n ≥ 2 and 1 ≤ r ≤ κ_0 n and for the plane wave for r ≥ 1. This agrees with version 1.1 (its `main.tex` has md5 `d18d0cb17d70f9e807df2ee7260e882c`).
- There this paper is cited as [11], with the same title and without theorem numbers, for the lower bound π_4(r) ≥ c r^(−C) and for its consequences for large components. This is Theorem 1.4, and Theorems 1.1 and 1.5. Nothing has to change there.
- The two papers do not depend on each other. Quoted for proofs: Theorem 8 of `paper/nodal-domains-bounded` (final), only for the upper bound in Theorem 1.1; Theorem 4(a) of `paper/large-nodal-components-lower` (final), only for the lower bound at scales R ≥ n^(β_0). Both auditors compared the two quotations.

## Sources and earlier checks

- `targets/nodal-large-components-uncond` (Theorems 1.3 and 1.4) and `targets/large-components-flips` (Theorems 1.1 and 1.5): hostile audit VALID, blind reconstruction PROVED.
- Version 1.0 (15 pages, md5 `c6439dc44750b40ff77040bb3ec8cd15`) was never audited; it needed the upper bound for four arms.
- Sections 2 to 6 follow the constructor of the first target; the exact count, the path from f to −f and (3.2) are from the blind reconstruction.
- **Section 7 is a third proof**, made by the integrator out of the two checked ones: critical points with |f| ≤ s^1.12 belong to the bad set, so near a good face no critical value changes its sign except at its own corners. Sections 8.2 and 8.3 are new, too. Before the paper audits nobody else had read these sections. Both paper auditors derived them again step by step and found no gap.
- The ten points of attack of the draft (STATUS of version 2.0) are covered by the notes in `AUDIT_paper_1.md` and in Sections 3 and 4 of `AUDIT_paper_2.md`.

## Tests (evidence only)

- Audit 1 (`code_audit1/`): n² max|Q_k − J_k| stays bounded (Lemma 4.1); for n = 4, 6, 8, 10 the simulated probability that no two sectors of a zero saddle are joined on the whole sphere is 0.356, 0.209, 0.156, 0.115 (errors at most 0.008), above the bounds of Theorem 1.3: 0.111, 0.050, 0.029, 0.019.
- Audit 2: mean number of zero saddles on the path for n = 4: 17.7 ± 0.65 (exact 18); n = 6: 38.9 ± 1.0 (exact 40; a few points were missed).

## Not checked

- The proofs of the quoted theorems of the companion papers (they have their own audits). The books [1], [2], [20] and the texts of [6] and [11] were not opened in the paper audits, that of [19] not in audit 2.
- Novelty: no new literature search in the paper audits; see the sheet N091 and the records of the two targets.
- Numerically: Sections 5, 7 and 8.
