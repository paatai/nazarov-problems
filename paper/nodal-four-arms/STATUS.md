Curated by Paata Ivanisvili

# STATUS of paper/nodal-four-arms

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 14:17 PT: one word; the paper stays FINAL.** In the dated note at the end of Section 12 the word `(draft)` is deleted: the cited paper `nodal-four-arms-projective-2` is final now (version 1.1, two paper audits). No theorem, proof or number changed. `main.tex` md5 `8d052ef8f1dccd0cfdba7c6dd6c6d127` (before: `4817b5d2fcf054ddf4a1338d8f8ee39c`), `main.pdf` md5 `9a223d78da2ecd6500244b88bad7289d` (changes with every build), 26 pages as before.

**30 December 2026, 11:33 PT: dated note in the section on open problems.** In Theorem 1.3 the four-arm probability can be replaced by its square, so the exponent 1/2 in place of 1 is enough in Problem 1 (`paper/nodal-four-arms-projective-2`, draft at that time, final since 13:19 PT; `targets/nodal-large-components-2/AUDIT.md`). No theorem and no proof changed. `main.pdf` has now 26 pages. `main.tex` md5 4817b5d2fcf054ddf4a1338d8f8ee39c (before: d18d0cb17d70f9e807df2ee7260e882c).

"Zero saddles with four arms and the variance of the number of nodal components of random spherical harmonics". Version 1.1, 30 December 2026, 01:39 PT (audited draft: version 1.0, 30 December 2026, 00:17 PT). Problems N096 (Theorems 5 and 6 of the sheet), N225 (item (11)); Theorem 1.1 is also used for N091, item (8). All three stay partial. The proofs use no computation.

| | |
|---|---|
| Pages | 26 (draft: 25), 21 references (18), `amsart` |
| `main.tex` | md5 `d18d0cb17d70f9e807df2ee7260e882c` (draft: `5483fa18cd59c2b026953c3d69a704dc`) |
| `main.pdf` | md5 `24e08e728cd8f5d1e55a808ae5194116` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `c77f54e76e9e6f743acf502e30260ae0`; tests in `code_audit1/` (called `n096_AUDIT_paper_four_arms_1_code/` in the report) |
| `AUDIT_paper_2.md` | md5 `9369bec2028d5a5b8c7e06e1a4b0d06d`; test of the identity (8.3) in `code_audit2/` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references; one vertical overfull box of 1.3 pt.

## Results

1. **Theorem 1.1:** a zero saddle has four arms to the distance r with probability at most C r^(−a), for f_n uniformly in n and for the random plane wave. B. Chen (December 2026, not refereed) proved that this probability tends to 0 for the plane wave, without a rate; the method is his.
2. **Theorem 1.2:** Var N(f_n) ≥ c n^(1+κ), Var N(R;F) ≥ c R^(1+κ) with some κ > 0 (before: order n and R).
3. **Theorem 1.3:** Var N(f_n) ≥ c n^(2−ε) / max_L L π_4(L).
4. **Proposition 8.2:** an exact identity for the covariance of N(f_n) with a test functional.

a = c_Q/4000 and κ < min{a/5, 1/20}, with c_Q from Theorem 8 of `paper/nodal-domains-bounded`; they are not explicit.

## Fixes of the two audits (texts: `REVISIONS.md`)

Both audits derived all proofs again and found no gap. Audit 1: 3 minor, 6 cosmetic. Audit 2: 1 major (credit only), 2 minor, 2 cosmetic. Audit 1 gives the subsections of Section 1 from 1.3 on with a number that is one too low; the numbers here are those of the paper.

| fix | place | what was done |
|---|---|---|
| A1.1 = A2.1 (major, credit) | Section 1.4 | complete list of what is taken from Chen's text. Text of audit 2, which is more complete; from audit 1 the sentence that Chen proves o(R) for the number of large clusters. The splitting is attributed to Nazarov and Sodin again. New reference [15] |
| A1.1 = A2.2 | abstract | "our proof of the estimate uses his method" (text of audit 2) |
| A2.3 | Section 1.4 | known exact covariance formulas, references [7], [8]. One word corrected: "critical points" instead of "saddles", because in both papers extrema count, too |
| A1.2 | Section 1.1 | the exponent 5/2 can be lowered |
| A1.3 | after Theorem 1.2 | earlier bounds for the plane wave |
| A1.4 | proof of Lemma 5.1 | the case in which the critical point lies on the circle |
| A2.4 | Lemma 9.3 | stated for every interval in [a_1,ρ] |
| A1.5 | Section 11.2 | reason for N(R;F) ≤ number of critical points |
| A1.6, A1.7, A1.8 | Sections 1.5, 1.4 | factor δp_0; squares; letter for a general field |
| A1.9 | eight headings | no warnings any more |
| A2.5 | line 1, preamble | first line; unused macro deleted |

Optional items of audit 1 (audit 2 has none):

| item | decision |
|---|---|
| O2: reference to Hutchcroft's two-ghost inequality | done; audit 2 asks for it, too |
| O1 (sample sizes of the simulation), O3 (rectangles in [6]), O4 (exponent 4 in Lemma 2.7), O5 (distance slightly larger than 1 in Section 7.2), O6 (numbering of the conditions in Lemma 9.4) | not done: proposed in one report only, and nothing is wrong without them |

## Sources and earlier checks

- `targets/nodal-variance-power/constructor.md` 36e687e9b7b96684889c6b1d3a728729 with `errata.md`; `audit_hostile.md` d6fc4f04a739c6e93eb700982ad8fa3d (VALID; its six remarks are built in); `blind_reconstruction.md` da0c99f0d15e623e6060c812fa075683 (level 2: statements of the lemmas given, all proofs own; Theorems 1 to 3 PROVED, (Q4) quoted).
- Deviations from this text: order of the material; the plane follows from the sphere (Theorem 1.1) or in a separate section (Theorem 1.2); letters; some exponents of log R. No statement is stronger than there, except that Lemma 9.2 is stated for f_n and F together. Both paper audits checked these places.
- The eleven points of attack of the draft are answered one by one in Section 2 of `AUDIT_paper_1.md`; `AUDIT_paper_2.md` has notes on every section.
- What the proof rests on: Theorem 8 of `paper/nodal-domains-bounded` (final, not refereed; both auditors compared the quotation), and the classical theorems in (Q1)–(Q3), (Q5)–(Q7).

## Tests (evidence only)

- `code_audit1/tests.py`: Lemma 4.1 by exact enumeration, Lemma 9.2 for n = 8 to 300, eigenvalues in Lemma 2.3.
- `code_audit2/identity.py`: Monte Carlo test of (8.3) for n = 5; the numbers are in `AUDIT_paper_2.md`.
- The simulation mentioned in Section 1.3 is `targets/nodal-variance-power/code_audit/four_arm_simulation.py` with `outputs.txt` (4500 samples up to the distance 40, 1500 up to 80).

## Literature

Opened by the auditors: Chen's repository (commit 0f580b33), arXiv:2006.07730, 1905.09759, 1908.10708, 2010.11770; in the merge also arXiv:2303.07823, 1811.08169, 1808.08940 for the three new references (journal data checked). The books and the classical papers were not opened. Chen's list of references gives the number arXiv:1808.08940 with the title of another paper of Hutchcroft; the two-ghost inequality is in the paper with this number.
