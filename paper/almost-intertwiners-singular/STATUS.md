Curated by Paata Ivanisvili

## Version 1.2 (09:30 PT, 22 December 2026): a dated note, both questions of Section 1.5 are answered; the paper stays FINAL

The paper listed two questions as open. Both are answered in `paper/averaged-wave-operators` (final): the first in the negative, with a criterion for the measures for which the conjecture is true; the second in the affirmative, for every rank r ≥ 3. Changed: the sentence before the two questions; a second dated note at the end of Section 1.5; half a sentence in Section 1.2, where the picture by the rank was incomplete (both averaged wave operators can exist and be different); reference [AWO] added, so four later references are renumbered.
No theorem, proof or number of a statement changed. The author line and the acknowledgment are unchanged. **The new sentences were not read by the auditors of this paper**; their text agrees with the theorems of the new paper, and it was checked by one of the auditors of that paper. The sentence on rank three rests on three complete readings of one proof, by two readers; there is no second, independent proof of it (see `STATUS.md` of the new paper). Exact old and new text: `REVISIONS.md`, section "Version 1.2".
16 pages. `main.tex` md5 `908cef667cdcfad643615c45076caf8b`, `main.pdf` md5 `f53580a36c7e1f7d5a60ae8fa59a4879`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `90cbd684dc886f59e63b7ebce33bf509`, `main.pdf` md5 `3d350b7050cf0f3d2a66166e85e587f0`; its record follows.

## Version 1.1 (01:57 PT, 22 December 2026): a dated note on the operators X (sheet N013, Part A); the paper stays FINAL

Section 1.5 said that the paper does not describe the operators X for a given rank of K and that in this sense the question of Nazarov and Volberg remains open. Such a description has been found since (sheet N013, Part A, `targets/almost-intertwiners-rank-r/AUDIT.md`). Changed: this sentence; a dated note at the end of Section 1.5 with the structure theorem, the examples with X = I for every rank r ≥ 3 (they complement Remark 4.2, which is unchanged) and what is still missing for r ≥ 2; reference [N013] added, so three later references are renumbered. The two questions listed in Section 1.5 are still open (true for version 1.1; see above).
No theorem, proof or number of a statement changed. The author line is unchanged, the acknowledgment is the standard acknowledgment sentence (it was there before), and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
16 pages. `main.tex` md5 `90cbd684dc886f59e63b7ebce33bf509`, `main.pdf` md5 `3d350b7050cf0f3d2a66166e85e587f0`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `517fc370fa7d9b00b32f14e40dc8a520`, `main.pdf` md5 `e6b7f0fdf69d07392890c73dc1624ab0`; its record follows.

# STATUS — paper/almost-intertwiners-singular

**Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)** (21 December 2026, PT).

**Dated notes added.** 29 December 2026, 23:00 PT, version 1.3: one dated note in Section 1 and one reference: the criterion that was called missing in the note of version 1.1 has been found (problem sheet N013, Part D; paper `matrix-two-weight-cauchy`). No theorem and no proof changed. Now `main.tex` md5 f01e6631a2618a3ba40c78fbcb78870c, `main.pdf` md5 170aaf410a3bd98c465789cc42a8132b (other values in this file belong to the version before).

- Title: "Almost intertwiners of singular unitary operators and a conjecture of Kapustin". 16 pages, `amsart`.
- Target: `targets/singular-almost-intertwiners` (problem N013; Nazarov–Volberg 2002, §7, item 1).
- Checks of the results: they passed the hostile audit A (all items VALID, fixes F1–F5 on credits and wording) and the blind reconstruction A, level 1 (P1–P4 VALID);
  coordinator's verdict of 21 December 2026, 16:03 PT: VERIFIED. They are recorded on the problem sheet N013.

| File | md5 |
|---|---|
| `main.tex` (732 lines) | 517fc370fa7d9b00b32f14e40dc8a520 |
| `main.pdf` (16 pages) | e6b7f0fdf69d07392890c73dc1624ab0 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Changes after the two paper audits (21 December 2026, 17:48 PT)

1. **Theorem 2 is now stated and proved for every rank r ≥ 3 and for a measure whose Fourier coefficients tend to zero** (it was: r ≥ 4, no statement on the Fourier coefficients). Source: Section 7 of `AUDIT_paper_2.md`; complete proof in `targets/singular-almost-intertwiners/supplement_S.md`.
   Checks: hostile audit S of the proof and of the text of this change (`audit_hostile_S.md`: VALID; the change was applied as given in `code_audit_S/option_theoremS_rebased.diff`), blind reconstruction S, level 1 (`blind_reconstruction_S.md`: VALID, by a different construction); coordinator's verdict of 17:48 PT. The questions (3) and (4) of Section 1.5 are answered by it and were removed.
   The gluing theorem (Theorem 4) is stated for blocks with small row and column sums; Section 5 is new.
2. Correction K1 of the third reader (`CONFIRM.md`): the criterion of Kapustin 2015 quoted in Section 1.5 is for measures without atoms.

The sections "Paper audits", "Merging decisions" and "Main decision" below describe the version before these changes (`main.tex` md5 72b216ed9ad0fabdbb5cc153e78f6cc8).

## Paper audits

Both audits read the version with md5 d0117cdd08a26747b1792b7209e00f81 (`main.tex`, 14 pages).

| Audit | md5 of the report | Verdict |
|---|---|---|
| `AUDIT_paper_1.md` | a29381d7d81217449227f91fbf1f1c0b | ACCEPT WITH FIXES: FATAL 0, MAJOR 0, MINOR 7 (F1–F7) |
| `AUDIT_paper_2.md` | f6eab42ccb2b1db9131bc0acdbc97e77 | ACCEPT WITH FIXES: FATAL 0, MAJOR 0, MINOR 9 (m1–m9) |

**Applied fixes: all of F1–F7 and m1–m9.** Credits (F1, m1, m4, m7), proof of the sentence after Proposition A.1 (F2), singular U_2 in rank two (F3), rank exactly six in Remark 4.2 (F4), wording (F5, F6, m2, m3),
the measure of Theorem 1 is not a Rajchman measure (m5), literature (m6, m8), titles of two translations (F7, m9). No theorem, lemma or proof was changed otherwise.

Merging decisions:
- F1 and m7 overlap. The text says that the mutual singularity in Proposition A.1(a) "follows from" assertion 4) of the main theorem of Kapustin 2005 (F1), because that theorem is about multiplication operators on L² spaces, i.e. simple spectra.
- m5 is stated with its reasons (D consists of integers, ℓ_j = π/(6N_j), condition (3.3)); the patch of audit 2 used these facts without saying so.
- The four questions of Section 1.5 are unchanged; one sentence was added after question (2) (m4) and the remark m5 after question (4).
- Not in the paper: Section 7 of `AUDIT_paper_2.md`, which concerns questions (3) and (4). It has not been checked by anybody else. The optional deletion in Section 7 of `AUDIT_paper_1.md` was not made.

## Source versions

C = `constructor_A.md` (md5 3df0b55655405a8236ed15e35098aa13); H = `audit_hostile_A.md` (md5 a9217c94d6bc3bd4df51e6d93c480e75);
B = `blind_reconstruction_A.md`, final version (md5 05e113415df39e03f65242cc7854435c).

## Main decision: the proofs are those of B, not those of C

C proves Theorem 1 with M points distributed by the semicircle law, whose row and column sums vanish only asymptotically (Hilbert's inequality, principal values, edges), and
Theorem 2 with a different Toeplitz pattern. B has one gluing theorem for both, exact cancellation, and a block of four points for rank three. This is shorter and easier to check, and
RULES_WRITER allows it. The writer read every line of B §2–§4 and re-derived every estimate. Consequences:

- H audited the proofs of C, not these proofs. The proofs in Sections 3–5 of the paper were read by B (author of the proof), by the writer and by both paper auditors, who derived every estimate again.
- The limit in Theorem 1 is −(9/(2π))U^{−1} (weakly, as operators) instead of −64/(15π) on the pair (z,1), which is the value on the problem sheet.

## Map: statements of the paper → sources

| Paper | Source |
|---|---|
| Theorem 1, r = 3 | B Theorem 1; C Theorem 1 (other example) |
| Theorem 1, r > 3, same measure without atoms | B §3, Remark 2(ii) (C: direct sums) |
| Theorem 2 | B Theorem 2; C Theorem 2 (other example); every r ≥ 4: H S1 (direct sums, for the example of C) |
| Corollary 3 | B Theorem 3(ii); C Corollary (ii); wording of H F4 |
| Section 1.4, formula with the Fejér kernel | C "The idea" and (5.1); credit to Bessonov, Lemmas 4 and 5: H F1 |
| Theorem 4 (gluing) | B Theorem A |
| Lemma 3.1 (Wiener) | B Lemma W |
| Lemma 3.2 (lower bound for the rank) | B, proof of Theorem 1, "Rank" |
| Lemma 3.3 (raising the rank) | B §3, Remark 2(ii) |
| Lemma 4.1 | B Lemma 1 |
| Section 4.3, first paragraph (neither averaged wave operator exists) | H S2 for the example of C; here a proof for the example of the paper |
| Remark 4.2 (X = I, rank 6) | B §3, Remark 4 (rank ≤ 6); rank exactly 6: paper audit 1, F4 |
| Lemma 5.1 | B Lemma 2 |
| Remark 5.2 (Abel means) | C Corollary (iii); H S3 |
| Section 1.5, remark after question (4) | paper audit 2, m5 |
| Proposition A.1 | C Proposition 7; B Theorem 4; H on Proposition 7; credits of H F3, B §8, paper audits F1 and m7 |
| Text after Proposition A.1 | paper audit 1, F2; paper audit 2, m8 |

## Corrections from the checks of the results

F1 (Bessonov's formula), F2 (original form of the conjecture: one operator, Abel means, trace class allowed), F3 (rank one is known: Kapustin 2005; 2010, Theorems 5.1, 6.1, 7.1),
F4 (the span question is answered only for the measure constructed here) and F5 (exact rank; neither averaged wave operator exists) of H are in the text. B §9: kernels in Corollary 3 are
those of commutators of class S_2. The paper says that the question of Nazarov and Volberg itself stays open (H §10).

## Where the text goes beyond the sources

All seven items were checked by both paper audits.

1. Section 3.1: the four smallness conditions (C1)–(C4) of B are replaced by the single condition (3.3), with non-decreasing L_j; the consequences are (3.4). All later
   constants were recomputed: (3.9)–(3.11), (3.17)–(3.19).
2. The second limit in (1.3) is taken at N = 2N_j (ρ = π/3, S(π/3) = 0); B uses ρ = π/4 with finer scales.
3. Theorem 2 is stated for every r ≥ 4 with exact rank r and one measure, by Lemma 3.3 and rank ≤ 4. The exact rank of the operator before Lemma 3.3 is not needed.
4. Section 4.3, first paragraph: M_* is real, so e_*(−x) is the conjugate of e_*(x).
5. Remark 4.2 comes from B alone.
6. Proposition A.1(d): the localization uses two cut-off functions with disjoint supports instead of the support argument of C and H.
7. The explicit matrix (4.2).

## What a referee should check first

1. Step 1 of Section 3.3: the cancellation of the terms with β_{i,j}. This is the reason for the second term in δ.
2. Step 4: X_j = Π_jX_jΠ_j uses that row and column sums vanish exactly.
3. Steps 6–9: (3.15), and (3.19), which has to hold for all N, not only for N of the form ρ/ℓ_j. Theorem 2 needs this.
4. Lemma 4.1(a), or directly the matrix (4.2); the signs in Lemma 4.1(c) and in the proof of Theorem 1.
5. Lemma 5.1(c): the supremum over all N. This gives convergence of all averages in the direction of the future.

## Numerical checks by the writer (evidence only; not mentioned in the paper, no files kept)

Own program, 260 digits, truncated products with two levels and scales that satisfy (3.3), X and κ computed from the definitions of Section 3.
Four-point block: ((A_N^- − A_N^+)z,1) = −1.43239449 at N = N_1, N_2 (−9/(2π) = −1.43239449) and 0 up to 10^{−8} at 2N_1, 2N_2; exactly three non-zero singular values of κ; ‖X‖ = 5.1352 = ‖M_*‖.
Formula (3.8) agrees to six digits for random f, g and both signs, in both examples. The identities in Remark 4.2 and the Fejér formula of Section 1.4 were tested on random finite models.
Theorem 2, blocks with 12 and 14 points: past −0.277i, −0.336i (limits −0.323i, −0.381i), future at most 0.055 in absolute value.
The programs of paper audit 1 are in `code_audit1/`.

*Observation, not in the paper (confirmed by both paper audits):* every single block of Section 5 with n ≥ 3 has a kernel of rank three, since b·v(b) is a linear combination of 1, b and v(b); the fourth dimension comes from the gluing.
This is no answer to open question (3).

## Bibliography

All 15 entries are cited. Data of the 11 entries of the audited version: Crossref and zbMATH (writer), Crossref (paper audit 2, and again when the audits were merged); Hardy's book: the publisher's table of contents.
New after the audits: Gamal′ 2020, Kapustin 2013, Kapustin 2015, Poltoratski 2000; compared with Crossref when the audits were merged (Kapustin 2013 also with MathNet, Gamal′ also with arXiv).
The titles of the two translations were compared with Crossref: "Boundary values of Cauchy type integrals" (Kapustin 2005) and "Averaged wave operators on singular spectrum" (Kapustin 2012).

- *Read by the writer:* Bessonov (arXiv:1106.5203, Theorem 1, Lemmas 4 and 5); Bessonov–Kapustin (arXiv:1504.03820, complete); Kapustin 2012 (Russian original: introduction, main theorem);
  Kapustin 2010 (page images of the Russian original: Conjecture 1.2, Theorems 5.1, 6.1 and 7.1).
- *Opened when the audits were merged, for the new citations:* Kapustin 2010 (p. 50 and Theorem 7.1), Kapustin 2004/05 (Russian original, assertion 4) of the main theorem), Kapustin 2013 (Russian original, Lemma 5.1),
  Kapustin 2015 (Theorem 1.1 and its formula (1.3)), Poltoratski 2000 (Theorem 1); of Gamal′ only the abstract.
- *Not opened:* Wiener, Hardy, Lacey, Lacey–Sawyer–Shen–Uriarte-Tuero, Hytönen. The quotation from Nazarov–Volberg is taken from the authors' preprint (both audits compared it word for word); the journal version was not available.

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the version with md5 72b216ed9ad0fabdbb5cc153e78f6cc8 completely (`CONFIRM.md`, md5 e535749f51de4c48e61f8d7ade244c30). Verdict: **CONFIRMED WITH CORRECTIONS**. Correction applied: K1 (the criterion of Kapustin 2015 holds for measures without atoms). The new Theorem 2 and Section 5 were not part of that version; they were checked by hostile audit S and by blind reconstruction S.
