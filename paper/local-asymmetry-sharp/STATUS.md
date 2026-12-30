Curated by Paata Ivanisvili

## Version 1.4 (20:50 PT, 29 December 2026): the bi-Lipschitz factorization exists; the paper stays FINAL

Dated notes at the end of Section 1.3 and in Section 1.7, paragraph "Bi-Lipschitz factorization": the question of Nazarov, Polterovich and Sodin, which this paper avoids and calls open, has the answer yes (problem N082, `targets/bilipschitz-factorization-literal/AUDIT.md`: hostile audits and blind reconstruction passed). New reference [N082]. In Section 1.7, paragraph "Higher dimensions", the sentence that the question is open for smooth metrics now says that it was open when the paper was written; the note of version 1.3 after it is unchanged and refers to `paper/positivity-volume-smooth` (version 3, final; problem N084).
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `a58b40c571be72935c27b73f50ae1220`, `main.pdf` md5 `3a31030b719b950514b686211310e46c`, 22 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `6e10d01449ca4da05e6661bdfa8aeb43`, `main.pdf` md5 `423a218cd32f2fbe88246cf3f7bb4fc0`. The record of that text follows.

## Version 1.3 (19:40 PT, 29 December 2026): smooth metrics in higher dimensions; the paper stays FINAL

A dated note in Section 1.7, paragraph "Higher dimensions": for smooth metrics and n ≥ 3 the answer is not logarithmic (`paper/positivity-volume-smooth`, Theorem 1.1 (draft, paper audit pending; problem N084, `targets/positivity-volume-smooth/AUDIT.md`)); the optimal power of λ is open. New reference [Iv3]. The theorems of this paper concern surfaces and are not affected.
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `6e10d01449ca4da05e6661bdfa8aeb43`, `main.pdf` md5 `423a218cd32f2fbe88246cf3f7bb4fc0`, 22 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `88e95a2c2febe8351644252d0f6c3d37`, `main.pdf` md5 `7abfab07cca73e6073660c627562ae77`. The record of that text follows.

## Version 1.2 (04:17 PT, 22 December 2026): the preprint of Wang has been read; the paper stays FINAL

One sentence in Section 1.7 ("Higher dimensions") attributed the bound for harmonic functions to an unrefereed preprint as a claim. It now names the author of the result and says that the proofs have been read. New: the version line and one entry of the bibliography ([N227]).
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
21 pages. `main.tex` md5 `88e95a2c2febe8351644252d0f6c3d37`, `main.pdf` md5 `7abfab07cca73e6073660c627562ae77`. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `c82d6375421ffbdd0b65290ab0ac7e92`, `main.pdf` md5 `9fae0f1f5c3d1b495a899ddb20aae9cd`; its record follows.

# Status — paper/local-asymmetry-sharp: FINAL

- **FINAL** (21 December 2026, 16:22 PT). Two independent paper audits: `AUDIT_paper_1.md` (ACCEPT WITH FIXES: fatal 0, major 3, minor 6) and `AUDIT_paper_2.md` (ACCEPT WITH FIXES: fatal 0, major 1, minor 8; its Part 2 checks the merged text, fatal 0,
  major 0, minor 9). No error in a theorem or in a proof was found. All fixes are in: `code_audit1/fixes.diff`, then `code_audit2/fixes_after1.diff`. After that only the abstract was shortened (no new statement).
- **Paper:** "The sharp local asymmetry bound for Laplace eigenfunctions on smooth surfaces", author line "Curated by Paata Ivanisvili", 21 pages.
- **Target:** `targets/local-asymmetry-sharp` (problems N081 and N083(a)). The extensions E1 (measurable coefficients, every K) and E2 (log² in Theorem C) are now in the paper; they are verified in the target folder (hostile audit B and blind reconstruction B).
- **Files:** `main.tex` (md5 c82d6375421ffbdd0b65290ab0ac7e92), `main.pdf` (md5 9fae0f1f5c3d1b495a899ddb20aae9cd) (version 1.1; version 1: 1bbf9d0a4a85cb88a33687352ced3b05, b4d48c1bca5d567e2d352133fd73d099). Compiled with `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes, no warnings. No code: the paper contains no numerics.
- The rest of this file describes draft 1 (before the audits); the numbering of some statements has changed since.

## Map from the paper to the sources

`C` = `constructor_A.md`, `HA` = `audit_hostile_A.md`, `BA` = `blind_reconstruction_A.md` (all in `targets/local-asymmetry-sharp/`), `N083` = the sheet of problem N083.

| Paper | Source | Remarks |
|---|---|---|
| Theorem A | C Theorem 3 (§6); BA A2 | the conjecture of the N081 sheet |
| Theorem B, (1.3), (1.4) | C Theorem 2 (§5); BA A1 (§4) | (1.4) is the form of NPS Theorem 3.2 without the double logarithm |
| Theorem C | C Theorem 4 (§7); BA A3 | single logarithm |
| Corollary D (i), (ii) | C Corollary 5, with HA fix F1 (n_i ≥ 1); BA A4 | the "if" part of (ii) uses Theorem B_k of `paper/quasisymmetry-scale` = item (D) of N083 |
| Lemma 2.1 | C Lemma 1 | |
| Lemma 2.2 | C Lemma 2 | |
| (2.3), (2.4), (2.5), unique continuation | C (3.1), (3.2) and the paragraph after them | |
| Lemma 2.3 | C Lemma 3 | |
| Lemma 3.1 | C (O1), (O2) and the sentence after them | |
| Lemma 3.2 | C Lemma 4 | sector lemma of Nazarov–Sodin (2004) |
| Lemma 3.3 | C Lemma 5 | |
| Lemma 3.4 | C Lemma 6 | |
| Lemma 4.1 | C §5, second half of the proof of Theorem 1 | made a lemma because Section 6 uses it again |
| Proposition 4.2 | C Theorem 1 | |
| Lemma 4.3 | C Lemma 7 | |
| (F1)–(F4), Section 5.1 | C §6 (F1)–(F4), HA fix F5 (charts fixed once); BA (5.2) for the method in (F4) | see deviation 3 |
| Lemma 5.1 | C §6, Step 1 | |
| Section 5.3 | C §6, Step 2 | |
| Lemma 6.1 | C §7, Step 1, (7.1) | |
| Lemma 6.2 | C §7, Step 2, (7.2) | |
| (6.7), (6.8) | C §7, Step 3, (7.4) | |
| Lemma 6.3 | C §7, Step 4, (7.5), (7.6) | |
| Lemma 6.4 | C §7, Step 5(ii), first half | see deviation 4 |
| Proposition 6.5 | C §7, Step 5 | the counting step |
| Section 6.4 (end of the proof of Theorem C) | C §7, Step 6 | |
| Remark 6.6 | N083 (G), last sentence, and (D); C §8; HA fix F3 | upper bound: Corollary C of `paper/quasisymmetry-scale` |
| (7.1) | BA Lemma 1.1, last part | with φ normalized by φ(0) = 1 |
| (Q1)–(Q3), (7.2) | BA (Q1)–(Q4), (0.1), (0.2) | exponent K instead of 2 |
| Lemma 7.1 | BA Lemma 2.1 | |
| Lemma 7.2 | BA Lemma 2.3 | concentric discs only |
| Lemma 7.3 | BA Lemma 2.5 | level 0 only |
| Lemma 7.4 (key lemma) | BA Lemma 3.1 | |
| Lemma 7.5 | BA Lemma 4.1 | |
| Second proof of Theorem B | BA Theorem 4.2 and "Proof of A1" | used with K = 2 only |
| Section 1.3, 1.4, 1.6 (history, loss, credits) | sheets N081, N083; HA §9 and fixes F2, F4; NPS §§1, 3, 7 and Nazarov–Sodin §1 read again for the paper | |

## Deviations from the sources

1. **Section 7 is written for an arbitrary fixed K ≥ 1**, with constants depending on K, as requested by the coordinator; the source has K ≤ 2. Changes: Mori's
   theorem gives the exponent K in (7.2); θ = 1 − (τ/16)^K in Lemma 7.2; θ = 1 − 32^(−K) and d_0 = 128^(−K) in Lemma 7.3; the factor K is kept in Step 7 of Lemma 7.4,
   c_1 = π/(8C_5K). The paper draws no conclusion for K > 2; the only application is K = 2.
2. Lemmas 2.2 and 2.4 of BA are not needed for Theorem B and are omitted. Lemma 7.2 is stated for concentric discs, which is all that is used, so (0.3) of BA is not needed either.
   In Step 6 of the key lemma the point x_2 is the first exit time from the disc of radius ρ/2, because |Ψ| increases along the curve.
3. (F4), density of zeros: Green's formula with J_0 on the coordinate disc of radius 4λ^(−1/2), as in BA (5.2), instead of the quadratic form argument of C; the statement is that of C.
4. The path of cells is a separate lemma (Lemma 6.4), and the counting is a separate proposition (Proposition 6.5). The condition (log λ)^(1/3) ≥ log log λ of C is dropped: it is not needed,
   since log κ ≤ κ ≤ (log λ)^(1/3).
5. Notation: the threshold of Theorem C is λ_* (λ_0 in C) and that of (F4) is λ_g (λ_1 in C), because λ_n = n(n+1) and λ_i are also used; the generalized analytic function is w (g in C, where g is also the metric); the radius in wavelengths is κ (K in C and BA); the quasiregular map is Ψ (w in BA); the level on
   the imaginary axis is y (c in BA); the step functions a_p, a_Q are kept.
6. References: for the similarity principle Bers' survey in Bull. Amer. Math. Soc. 62 (1956), §10, is cited instead of his lecture notes of 1953 (the notes could not be found in Crossref or another catalogue).
   New references: Ahlfors, Astala–Iwaniec–Martin, Brüning, Gross, Hayman, Davey–Kenig–Wang, Jakobson–Nadirashvili, Logunov–Malinnikova–Nadirashvili–Nazarov, Mangoubi, Wang.
7. Corollary D(i) has the bound e^(C/b) instead of max(1, e^(C/b)): C > 0 is automatic, since f_i is positive somewhere in D_i. Remark 6.6 has k(c) ≤ ⌈c⌉ instead of max(1, ⌈c⌉), which is the same for c > 0.
8. Section 1.6 mentions the announced joint work of Logunov and Nazarov (lecture abstracts of 2022 and 2024 found by web search on 21 December 2026: University of Chicago, University of Zurich, and
   an analysis seminar on 16 April 2024 whose abstract names "the question of Nazarov, Polterovich and Sodin at which scale quasi-symmetry holds and at which scale quasi-symmetry breaks down").
   The text was not seen. The sheets do not mention it yet.

No error was found in the sources. Before this version the draft was read by two fresh readers (one for Sections 1–5, one for Sections 6–7); they found no mathematical error, and their corrections of wording and notation are included.

## Bibliography check (21 December 2026)

Crossref (title, authors, volume, issue, pages, year, DOI): Ahl, As, AIM, Be, Br, DF, DKW, Gr, Ha, JN, KSW, LM, LMNN, Ma, Na, NPS, Ve (through its Chapter III, pp. 130–220). arXiv API: KX, MW, NS, Wa and the arXiv numbers of
KSW, LM, LMNN, NPS; NS also on the journal page (vol. 11, no. 4, pp. 492–506). Iv: this repository. Theorem and section numbers of NPS, NS, KSW and MW were compared with the arXiv sources; those of LM (§3.7) are quoted from HA and BA,
and those of Ahl and AIM from BA. Bers' §10 was seen on the journal's site.

## Where E1 and E2 would go

- **E1.** Statement after Corollary D as Theorem E; proof: Lemmas 7.1–7.5 as they are, then the last proof of Section 7 with general K; the reduction of div(A∇u) = 0 to a quasiregular map as a new Section 7.5. One sentence each in the
  abstract and in Section 1.4.
- **E2.** Replace Proposition 6.5 (Lemma 6.4(iii) is already stated for arbitrary windows j < k), replace 128 by 2^9 in (6.1) and in Section 6.4, and change the bound in Theorem C, Corollary D(i), Remark 6.6, Sections 1.5 and 1.7 and the abstract.

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 2f36fc9af7b66273cc91a2eccb07ea01). Verdict: **CONFIRMED WITH CORRECTIONS**. Corrections applied: C1 (the item "Higher dimensions" of the open problems now states the result of the companion paper `positivity-volume-analytic`; new reference [Iv2]), C2 (what Donnelly and Fefferman state) and C3 (sharpness of Theorem C on larger discs). No theorem or proof was changed.

## Version 1.1 (status of [KX])

- 21 December 2026, 22:32 PT: **Version 1.1 (one sentence only).** The paper said that an unrefereed preprint of Kukavica and Xu claims that the factor √log|x| in the theorem of Logunov, Malinnikova, Nadirashvili and Nazarov is necessary.
  The proof has been checked independently twice since (sheet N097), and the sentence now says that they show it. No theorem or proof changed. Exact old and new text: `REVISIONS.md`. 21 pages, clean log. The paper stays FINAL.
