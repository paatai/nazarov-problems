Curated by Paata Ivanisvili

# STATUS: "The coefficient problem in general Banach spaces"

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Date:** draft 1 04:50 PT, final version 05:35 PT, 22 December 2026. **Pages:** 11, 16 references. **Problems:** N141 (duality conjecture) and N142 (finite subfamilies), F. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287, pp. 273 and 282. Both stay open; the paper says so in the abstract and in Sections 1.1 and 1.5.
- **Paper audits of draft 1:** `AUDIT_paper_1.md`, `AUDIT_paper_2.md` (code: `code_audit1/`, `code_audit2/`). FATAL 0, MAJOR 0; MINOR 6 and 8, about the abstract, credits and wording, half a sentence in two proofs (n ≥ 1) and a direct proof in Section 3.5. Every finding is answered in `REVISIONS.md`; the optional additions are checked in `SECOND_CHECK_optional.md`.
- **Target:** `targets/large-spaces-3/` (hostile audit and blind reconstruction of level 1: all claims VALID; `AUDIT.md`).
- **md5:**

| File | md5 |
|---|---|
| `main.tex` | 01efe5eb87d35e8f2331a753f54b27b1 |
| `main.pdf` (11 pages; the md5 changes with every build) | 630cc006bdbe70d1c60ee0fc58553f03 |
| `AUDIT_paper_1.md` | 130f256ade750279bc4ca1ad4ac9715f |
| `AUDIT_paper_2.md` | 1db428012eedff2fc9885139a22a6110 |
| audited draft 1, `main.tex` | d2abd1ff94f6b992b9758dc53a651364 |

- **Compilation:** `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.
- The paper relies on no computation; there is no folder `code/`. The proof of Section 2 was run as a program against an adversary (`targets/large-spaces-3/code_audit_A/t10_sheet_proof.py`); the constants C₃, κ, κ′ and those of Section 3.1(a) were compared numerically with the inequalities they have to satisfy.
- **The writer** is the author of the hostile audit of the target and of the texts on the sheets. The two paper audits were the first reading of this text by other people. Paper audit 2 and the merge have the same author.

## Results

1. **Theorem 1.** Dual condition with constant c, Bessel inequality, any Banach space, γ > 2 + 4 log₂(1/c), arbitrary shifts z_j: (a) |z_j+x_j(F)| ≥ a_j(ln(e/a_j))^(−γ/2) for all Σa_j² ≤ 1; (b) |z_j+x_j(F)| ≥ a_j if Σa_j²(ln(e/a_j))^γ ≤ 1; ‖F‖ ≤ C(c,γ).
2. **Theorem 2.** For all Σa_j² ≤ 1 no loss outside a set of mass s, at the cost 9c⁻³s^(−1/2), or C′(c,γ)(ln(e/s))^(γ/2).
3. **Corollary 3** (dimension m: L(V) ≤ C″(ln(em))^(γ/2)), **Corollary 4** (Ball's question for cotype 2), **Corollary 5** (finite subfamilies, γ > 2 + 4 log₂C₀).
4. **Theorem 6.** Finite solvability by means of operators from duals of convex spaces of order 2 passes to infinite families without a loss.
5. **Proposition 7.** Example in ℝ ⊕ c₀: without the Bessel inequality Theorem 1 and Corollary 5 are false (real scalars; for complex scalars we do not know it).
6. **Remark 3.1** (new in the final version). Ball's question, read for every infinite sequence separately, has a positive answer also for a space without finite cotype; with uniform constants the property implies cotype r for every r > 2.

## Which checks cover what

C, H, B = `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` of the target; P1, P2 = the paper audits. **P1 and P2 read every proof of draft 1 line by line and derived it again, and both found every statement correct.** So the parts that had been read by the writer only now have two more readers. The table shows the state before these two audits; Remark 3.1 is new.

| Paper | Proof used | Checks before the paper |
|---|---|---|
| Lemmas 2.1–2.3, Proposition 2.4 | B, Lemmas 1–3 and Proposition 3.1, with a general ratio R > 2/c₀² and a general exponent θ < 2 (B, Remark 3.3) | B is a blind reconstruction, read line by line by H; the general R and θ: **B and one check (H, Section 10)** |
| Theorem 1(b), γ ≥ 2 ln(2+16/c²)/ln(3/2) | as above | two independent proofs (C, audited by H; B) |
| Theorem 1(b), every γ > 2 + 4 log₂(1/c) | as above | **B, Remark 3.3, and one check (H, Section 10)** |
| Theorem 1(a) | equivalent form of (b); with Σa_j² ≤ 1/e and θ = 3/2 it is the conclusion of B, Proposition 3.1 | B and H as for (b); **the passage from 1/e to 1 and the derivation of (b) from (a) are written new here** |
| Theorem 2, first bound | B, Lemma 3 with F = 0 | sheet N141 (c); stated by H; **the text here has been read by its writer only** |
| Theorem 2, second bound | B, inequality (i)_s | B; a second proof in H, Section 7 |
| Section 3.1 (a), (b), (c) | C, Corollary 2; `ADDENDUM_A.md`; B, Section 4.1 | C, B, H; **(a) with the explicit dependence on Q is new in form** |
| Corollary 3 | Theorem 1(a) | C and B have another short proof from Theorem 1(b); **the derivation from (a) is new** |
| Corollaries 4 and 5 | B, Sections 4.1 and 4.3 | C, B, H |
| Bound √m/d(V), Section 3.2 | Ball's plank theorem | H, Section 5; B, Section 7 |
| Section 3.5 | Theorem 1; the dual condition now with a direct proof (P2, finding 3) | **new here**; it carries out remark 2 of the recorder in the target's `AUDIT.md`. P1 and P2 checked it with the dual condition quoted from `paper/coefficient-problem-u`, Section 8, (2). The direct proof (five lines) has one reader, the author of P2 and of the merge; it is another proof of the quoted fact |
| Theorem 6, complex scalars | B, Section 5 | C, B, H |
| Theorem 6, real scalars | the same text, mean over ±1 | **new in form** |
| Remark 3.1 | P1, optional addition 2 | P1 (author) and the merger (`SECOND_CHECK_optional.md`) |
| Remark 4.1 | C, remark in Section 4, with the partition of unity written out | **no written check**; H only tested spaces of this type numerically (`code_audit_A/t4_theorem5.py`); the details are new |
| Proposition 7 | C, Section 5 | C, H; B has another example |

## Deviations from the paper audits

- P1, finding 2: "In complex Hilbert spaces it is not needed" has the addition "if z_j = 0 for all j". Finding 3: the condition on A(·) is written as an inequality. Finding 6 and P2, finding 1, concern the same words of the abstract and are merged.
- P2, finding 3: the mean over the signs is written as an expectation.
- One new sentence after Corollary 5: the bound for m functionals holds for spaces of infinite dimension, too. The abstract needs it after P1, finding 5.
- *Not in the paper:* P1, optional addition 1 (one element F for all levels, a stronger form of Theorem 1(a) and of the second bound of Theorem 2; checked, correct; not part of the task of the merge); P2, Sections 5 and 6 (Theorem 6 with shifts; with shifts a loss in one stage cannot be avoided), which have only one reader.

## Deviations from the reports and from the sheets

- Theorem 1 has the two equivalent forms (a) and (b); the sheets have (b). Real and complex scalars are treated together, also in Theorem 6; Proposition 7 is for real scalars only.
- All fixes of H are included: F1–F3 (credits) in Section 1.3, F4 (wording) in the abstract and in Section 1.2, R1 in Section 2.1, R2 after Proposition 7, R3 in Section 3.1(c).
- *Not in the paper:* the first proof (potential of C); the bound for complex scalars in item (vi) of the sheet N141, which is better for small c; the by-products 10.1 and 10.2 of B (random signs; a weaker integral condition in the theorem of de Leeuw, Katznelson and Kahane): one proof and one check each, no search of the literature, not part of the task.

## What a referee should check first

1. Lemma 2.2 and the choice (2.6): this is where the exponent 2 + 4 log₂(1/c) comes from.
2. Step 1 in Section 2.4: the least n with (2.8), and the estimate of Rⁿ.
3. The use of the dual condition with every constant smaller than c (Section 2.1) in Corollaries 4 and 5.
4. Theorem 6: T_N*x_j ∈ Y_N by reflexivity, also for j > N; one functional φ for all j.
5. The statements on earlier work in Sections 1.1 and 1.3.

## Sources and bibliography

- *Nazarov 1997:* the English text of the author (archived `coe.tex`) was read; both quotations were compared with it. The page numbers of the Russian original are those of `paper/coefficient-problem-u`, where they had been compared with the text at Math-Net.Ru; 272 is the first page of the article, and the page heads 273, 282 and 284 are visible in that text. The scheme of de Leeuw, Katznelson and Kahane, the proof for C(T) and the remark on Ball's theorem are cited by parts (1, 3 and 5), without pages; the parts were compared with the English text.
- *Added at the merge:* Ball, The complex plank problem (read, Theorem 2); Maurey and Pisier 1976 (read, Définition 0.4 and Théorème 1.1). Bibliographic data compared with Crossref and zbMATH.
- *Read for this paper:* Ball 1991 (arXiv:math/9201218, Theorems 1 and 2); Ball's chapter, Section 3.4 (author's version); Lust-Piquard, last section; Kislyakov 1988, Part II, Section 1 ("Theorem on Massiveness", which refers to Kislyakov 1981, Section 2); MathOverflow 22587; Verreault's survey, Sections 3 and 5.3.
- *Not seen by the writer:* Kislyakov 1981, de Leeuw–Katznelson–Kahane 1977, Davis–Garling–Tomczak-Jaegermann 1984 (cited as in `paper/coefficient-problem-u`), Bang 1951.
- Bibliographic data compared with Crossref and zbMATH on 22 December 2026 (Kislyakov 1981: as in `paper/coefficient-problem-u`).
- Searches for earlier work: H, Section 5 (arXiv, DataCite with Zenodo, two servers for preprints, works citing Lust-Piquard 1997 and Ball 1991, web); again in P1 and P2, with the same result: nothing on the two questions for general spaces.

## Relation to other papers of this repository

- Cited with numbers: `paper/large-spaces` as [5] (Question 1.4, Theorem 1.5, Proposition 3.7), `paper/coefficient-problem-u` as [6] (Theorems 1, 3, 5, 8(a), Corollaries 4, 6, Propositions 4.2, 5.1, (1.7), Sections 1.5, 5.4, 8), `paper/hinf-large` as [7] (Corollary 1.5, Lemma 2.2). The numbers were taken from the present PDFs, and both paper audits compared them. If they change, this paper must be changed too.
- Theorem 2 improves Theorem 8(a) of `paper/coefficient-problem-u`, and Section 3.5 improves the implication (ii) ⟹ (iii) of its Proposition 4.2. These papers were not changed.

## md5 of the sources of draft 1

The two sheets were changed at the merge: a sentence that links this paper, and "for real scalars" where they say that Bessel's inequality cannot be omitted.

| File | md5 |
|---|---|
| `targets/large-spaces-3/AUDIT.md` | 96d971c911dc00da2804f5d47ea15a67 |
| `targets/large-spaces-3/constructor_A.md` | 749067c3a479561318bb5c4c88b89a27 |
| `targets/large-spaces-3/audit_hostile_A.md` | 73a547fd046b036a10f635023c19f8aa |
| `targets/large-spaces-3/blind_reconstruction_A.md` | bd332f94b9e63026b43c09d213d8b323 |
| `targets/large-spaces-3/blind_statements_A.md` | 283db502f13c30c75c488fe29c5e68b1 |
| `targets/large-spaces-3/ADDENDUM_A.md` | 4d5b9109fb363228d1315ae18b696e49 |
| `problems/N141-duality-characterization-of-large-spaces-believe/problem.tex` | 1cee0a021b89d0419f9b05a5316718ef |
| `problems/N142-is-largeness-determined-by-finite-subsystems/problem.tex` | c39ca6fcd4a49a7a6ca5b0221d19f56b |
