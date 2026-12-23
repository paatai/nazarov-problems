Curated by Paata Ivanisvili

# Status — paper/semi-one-sided, version 4

Status: DRAFT 1 of version 4, waits for two paper audits

- Title: *On the logarithmic factor in Nazarov's semi-one-sided uniqueness theorem*; 31 pages, 28 references. Draft of 22 December 2026, 05:46 PT.
- Problem N134; the question stays open (partial result). New in version 4: the target `semi-one-sided-4`.
- Basis: version 3 (final), `main.tex` md5 `98609c2c1706de8f09e42bdac34c0dfc`. The files of version 3 (`main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`,
  `code/`) were not changed. **The file to audit is `main_v4.tex`.**

| File | md5 |
|---|---|
| `main_v4.tex` | 8851d1101d89e3d1a9410813d02a705a |
| `main_v4.pdf` (31 pages) | b4127d560ca4205b3c596273fce95ad8 |
| `code_v4/check_v4.py`, `check_v4_output.txt` | d643cf7a830161002428eebbb3d7828c, 5896ba5c4baedc99d95e0f0d090b2d47 |
| `targets/semi-one-sided-4/constructor_A.md` (audited text; now with errata) | 9f295a7d9064bc86d0a50e74396211c4 (8aee92242223fcca4c53184d86100516) |
| `targets/semi-one-sided-4/audit_hostile_A.md` | 304b317f9610950fae2b93fc16a0dae4 |
| `targets/semi-one-sided-4/blind_reconstruction_A.md` | 1078f382baa6b68a36eab4acfc541f9d |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main_v4.tex`: no errors, no warnings, no undefined references, no overfull or
underfull boxes; no auxiliary files left. The disclosure sentence occurs exactly once (Acknowledgments). No git command that writes was run.

## New results: source and checks
Notation: the paper writes η = 1/θ for the ratio, because θ is the Euler operator z d/dz in the whole paper. Then R(θ) of the reports is the least r with
η^r < 1−η.

| Statement | Source | Checks |
|---|---|---|
| Lemma 11.1, Proposition 11.2 | Lemma 2.3, Theorem 1 of `constructor_A.md` | audit VALID; blind reconstruction (T1) with another proof |
| Remark 11.3 (prediction; Gram determinants) | second proof: Lemmas 1, 3 of the blind reconstruction; link to prediction theory: the writer, from Bondon's Theorem 3.1 | proof in the text |
| Proposition 11.4 | Theorem 2, with the separation condition only for i > r (blind reconstruction, Remark (a)) | both |
| **Theorem H** | Corollary 3 | both |
| ⌊(3/2)^j⌋ as the case η = 5/7 of Theorem H | the writer (the reports use r = 4 directly) | the bound is in both reports; proof in the text |
| **Corollary H.1** | Corollary 5; proof of the blind reconstruction (Section 5) | both |
| **Theorem I** | Theorem 4; proof and constants of the blind reconstruction (Section 6), which needs no absorption of near intervals | both |
| Lemma 11.5, Proposition 11.6 (every zero set of positive measure) | blind reconstruction, Section 8 (T4⁺, Lemmas 5, 6). The same theorem with another proof: Theorem U, `audit_hostile_A.md`, Section 5 | two independent complete proofs, both read line by line by the writer. The last step (no uniqueness theorem in an annulus is used) is the writer's. `AUDIT.md` still lists it as an addition outside the verified record |
| Remark 12.1(a), (b) (obstruction; bound (12.1) for one block) | Section 5 and Proposition 6 of `constructor_A.md` | audit only (VALID); complete proof in the text |
| Remark 12.1(c) (for long blocks no bound independent of n) | the writer; uses Arutyunyan's theorem as quoted by Olevskii and Ulanovskii, Section 6 | **in no report; must be checked by the paper auditors.** It can be removed without changing anything else |

## Required fixes of the checks
- **F1** (credits for Corollary H.1): Section 1.5, last paragraph (line 295): Zygmund, Jöricke, Anderson–Clunie, Douglas–Shapiro–Shields, Abakumov, Aleksandrov.
- **F2** (the rotation in Theorem G is older than Kozma–Olevskii): Section 1.5 (line 291): Douglas–Shapiro–Shields 1970, Jöricke 1983, then Kozma–Olevskii.
- **F3** (exact condition on the intervals): Theorem I has t_i+ℓ_i ≤ ηt_{i+1}, ℓ_i ≤ c/a_k.
- **F4** (bibliographic data): Saucedo–Tikhonov, Paper No. 308. Cheng–Pourahmadi is not cited. All new entries were compared with Crossref.
- Blind reconstruction: no correction of a statement; its two improvements (condition only for i > r, constants in Theorem I) are used.

## Sentences of version 3 that were outdated (line in version 3 → version 4)
193 → 197 (open cases); 252 → 291 (credit of the rotation); 749 → 793 (heuristic); 865 → 909 (remaining case, example ⌊(3/2)^j⌋);
956 → 1000 (Remark 10.4(d)); 961, 965 → 1219, 1223 (summary, question (1)).

## Changes against version 3
Preamble (three environments, one macro); abstract (rewritten, same claims for the old results, two new sentences); Section 1.3 (Theorems H, I, Corollary H.1 with
discussion, lines 246–277); 1.4 (one sentence, one new paragraph, 282–284); 1.5 (291–295); 1.6 (298); Section 8 (one new item, 778; 793); 9.4 (909); Remark 10.4(d)
(1000); new Sections 11 and 12 (1003–1215); Section 13 (before: 11); 12 new references. All other statements, proofs, constants and all theorem numbers of
Sections 1–10 are unchanged (checked with `diff`).

## Literature: what was opened for version 4
*Read (original or full text):* Douglas–Shapiro–Shields, Section 2.5; Abakumov, Theorem 2.1; Aleksandrov 1998; Aleksandrov 1997 (introduction, open questions: whole circle
or arcs, no general sets of positive measure; he leaves open whether every Hadamard set has his property (R)); Olevskii–Ulanovskii, arXiv version, Sections 1, 2, 6;
Bondon, Theorem 3.1; Pourahmadi–Inoue–Kasahara (introduction); Zygmund, Theorem 6; Kozma–Olevskii, end of § 4 (quotation compared); Saucedo–Tikhonov (introduction).
*Not read in the original:* Jöricke 1983 (Theorem 1 as reported by both checks; the blind reconstructor read the original); Anderson–Clunie, Theorem 3 (zbMATH review);
Nakazi (zbMATH review; the audits of version 3 opened it); Kovrizhkin (abstract, and the description by Saucedo–Tikhonov); Arutyunyan (as quoted by Olevskii–Ulanovskii).

## Numerical and exact tests
`code_v4/check_v4.py` tests the printed formulas: R(η), the example and Step 2 of the proof of Theorem I in rational arithmetic; (11.2)–(11.5), Remark 11.3, (12.1) and
Lemma 11.5 in ball arithmetic. All pass. No proof uses them.

## What a referee should check first
1. Proposition 11.2, property (c): only the coefficients ψ̂(q) with p_i < q ≤ k_i occur in R_i, so no constant is lost in a step.
2. Theorem I, Step 1 (finite far part, the shift by λ) and Step 2 (one lattice point per interval; k_j ≤ η′k_{j+1} for large k).
3. Lemma 11.5, Step 1 (saturation of Γ for a fixed set F), and Proposition 11.6, Step 2 (the four cases for the index n).
4. Remark 12.1(c), including the quotation of Arutyunyan's theorem.
5. Section 1.5: credits for Corollary H.1 and Proposition 11.6.

## Open points
- If the paper auditors confirm Proposition 11.6, Corollary H.1 can be replaced by it.
- Not in the paper: the extension to functions of bounded characteristic (blind reconstruction, Section 8, Remark (3); audit, Section 5, Remark (a)). It would extend the
  theorem of Douglas, Shapiro and Shields to sets of positive measure, and has nothing to do with the logarithm.
