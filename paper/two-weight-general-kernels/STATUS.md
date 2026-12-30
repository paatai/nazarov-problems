Curated by Paata Ivanisvili

# STATUS: "Two-weight inequalities for Calderón–Zygmund operators with general kernels", version 1.01

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.01, 30 December 2026, 09:40 PT: version 1.0 (02:44 PT; both paper audits merged) with one dated note before the Acknowledgments. Problem N017. Targets: `two-weight-general-kernels` (Theorems 1.1, 1.5), `two-weight-t1-corollaries` (Theorems 1.2, 1.4), `two-weight-tests-2` (Theorem 1.3).

| | |
|---|---|
| Pages | 27, 32 references |
| `main.tex` | md5 `5b88cbd2829e6d1ded0ae97af5cac4ec` |
| `main.tex` of version 1.0 | md5 `8c037c5ac39458a3b2780195da5dcbbd` |
| `main.pdf` | md5 `be558ea7c1806c38a8155734ab7c51d6` (contains a time stamp) |
| `main.tex` of version 0.91, the object of both audits | md5 `3cba0d8b09abbad214d9b5705bc10694` |
| `AUDIT_paper_1.md` | md5 `43ae102acb9ad20fe432af03ac662ed3`; no fatal or major issue, 4 minor changes, 6 optional (3 of them cosmetic); its programs (there called `n017_AUDIT_paper_kernels_1_code/`) with outputs in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `242ac593ea3e9832ac63dd66120b4327`; no fatal or major issue, 4 minor and 2 cosmetic changes, 4 optional |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, four runs; no errors, no warnings, no undefined references; one vertical box (page 1) is 2.0 pt too high, no other overfull or underfull box |

Both auditors derived every step of every proof again. No number of a statement or equation has changed.

## Fixes of the paper audits (version 0.91 to version 1.0)
A1 = audit 1, A2 = audit 2, with the number of the change. Exact old and new texts, and what the merger wrote where a report gives no text: `REVISIONS.md`.

| no. | source | class | place (page of version 1.0) | change |
|---|---|---|---|---|
| 1 | A1.4, A2.1 | minor | abstract (p. 1) | "independent" replaced: another complete proof, which takes several ideas from [LSVW] |
| 2 | A1 optional O1 | optional (credit) | Section 1.1 (p. 1) | the general T1 conjecture [LSU, Conjecture 1.17] is named |
| 3 | A1.1 | minor | (1.6), Section 1.2 (p. 2) | factor 1/2 in the first inequality, which was false without it |
| 4 | A2.1 | minor | after Theorem 1.1 (p. 2) | as 1 |
| 5 | A2.5, A1.2 | minor and cosmetic (credit) | Section 1.7 (p. 4) | [LSSW, Theorem 5.1]; fractional Riesz transforms; tests on polynomials were proposed earlier in [RSW] |
| 6 | A1.3, A2.3, A2 optional 1 | minor and optional (credit) | Section 1.7 (p. 4) | T1 theorems of Sawyer for doubling measures under additional assumptions; what is new in Theorem 1.2(c) |
| 7 | A1 optional O3 | optional (credit) | Section 1.7 (p. 4) | what [SW23], [ASU23, Lemma 10] and [ALS] prove for doubling measures |
| 8 | A2.6 | cosmetic (credit) | Section 1.7 (p. 4) | n = 1 and real-valued kernels: the proof of [Sa26, Lemma 3] applies |
| 9 | A1.2 | minor (credit) | Section 1.8 (p. 5) | tests on polynomials: already in [RSW, Section 4] |
| 10 | A2.2 | minor (credit) | Section 2, beginning (p. 5–6) | Lemmas 2.1(a), 2.2, 2.3 are in [LSVW, Section 2] |
| 11 | A1 optional O4 | cosmetic | Section 4.2, end (p. 10) | which functions are dense |
| 12 | A2 optional 4 | optional | after Lemma 5.1 (p. 13) | the constant 1 is sharp |
| 13 | A1 optional O5 | cosmetic | heading of Section 7.1 (p. 17) | PDF bookmark |
| 14 | A1.1 | minor | Section 8, beginning (p. 18) | as 3 |
| 15 | A2 optional 3 | optional (credit) | before Lemma 9.3 (p. 23) | the step to half the side also occurs in [LSVW, Section 11.1] |
| 16 | A2 optional 2 | optional | (9.13) (p. 24) | \|E\| ≤ 1 in place of \|E\| ≤ 2ⁿ |
| 17 | A2.4 | minor (credit) | end of the proof of Theorem 1.3(i) (p. 24) | the grouping of the cubes is as in [LSVW, Lemma 2.1] |
| 18 | A2.3 | minor (credit) | References (p. 27) | new entry [Sa22] |
| 19 | A1 optional O6 | cosmetic | References (p. 27) | DOI of [SW25] |

**Not applied:** audit 1, optional O2 (a remark that Theorem 1.2 also holds for sharp truncations). It is an additional statement that only auditor 1 derived. All necessary changes and all other optional items of both reports are applied.

**Read again in the PDF after the changes:** pages 1–7, 9–14, 16–19, 22–27.

## How often the statements were checked

| Theorem | Source | Hostile audit | Blind reconstruction | Two paper audits |
|---|---|---|---|---|
| 1.1 (tests on polynomials and one-tailed A₂; all pairs of measures) | constructor_S, Theorem 1; constructor_S2, Theorem 3 | VALID WITH FIXES (one gap, repaired in Lemma 3.1(b)) | PROVED (Claim 3 there; another argument for common point masses), finished 30 December 2026, 01:28 PT | VALID, VALID |
| 1.2 (characterizations), given 1.1 | t1-corollaries, Theorems A⁺, B⁺, C; tests-2, Corollary 4 | VALID | VALID | VALID, VALID |
| 1.3 (local tests and A_p) | tests-2, Theorems 1, 2, 3 | VALID | VALID | VALID, VALID |
| 1.4 (degenerate kernels) | t1-corollaries, blind reconstruction, Section 7 | VALID (another example) | this is its proof | VALID, VALID |
| 1.5 (matrix measures) | constructor_S, Theorem 1 | VALID | PROVED (Claim 1 there), finished 30 December 2026, 01:28 PT | VALID, VALID |
| (1.6), first inequality | – | – | – | audit 1: false without the factor 1/2, with a counterexample; audit 2 does not mention it. Corrected (fixes 3 and 14) |

**The blind reconstruction of Theorems 1.1 and 1.5 is finished** (30 December 2026, 01:28 PT; `targets/two-weight-general-kernels/blind_reconstruction.md` and `AUDIT.md`): all claims are proved. The blind reader had been given the statements of the key lemmas, without proofs (level 2). These hints say nothing about common point masses; there its argument is a different one. Its statements were compared with the two theorems: no difference in the hypotheses or in the constants. `AUDIT_paper_2.md` says that this reconstruction is not finished; that was the state when auditor 2 read the paper, and it is out of date.

The blind reader also read Lemmas 4.4, 4.6, 5.4, 5.6, 6.1, 6.2 and Proposition 6.3 of version 0.91 and found no error; this is not a paper audit. The integrator derived every step of constructor_S and constructor_S2 again and found no further error. All checks were made by automated readers, not by human referees.

**Programs** (evidence only): `code_audit1/check_constant_1_6.py` (the counterexample to the old form of (1.6)), `check_section5.py` (constants in Lemmas 5.1, 5.3, 5.4 and in (5.11), n = 1), `check_line.py` (Theorem 1.1 with Proposition 8.2 on the line). The programs of auditor 2 were not delivered; the results are in the report.

**Dependence.** The proofs use no unrefereed result. The companion paper `paper/two-weight-quadratic-tests-line` (version 1.0, final) uses Theorem 1.1 and quotes Theorems 1.2, 1.3, 1.4 and Proposition 8.2; their numbers and statements have not changed.

**Sources.** Neither auditor opened [Mu] and [NTV03]. Of [LSSU], [L], [CLZ], [ALSU25], [ALSU26] and [BCTW] only the abstracts were read. Of the new reference [Sa22] the merger read parts of the introduction and the main theorems (arXiv:1906.05602v10).

## Older records (versions 0.9 and 0.91)

| Source | md5 |
|---|---|
| `targets/two-weight-general-kernels/constructor_S.md` | `cc35427a79524fd69be50a4b9f8eaa2e` |
| `targets/two-weight-general-kernels/constructor_S2.md` | `42724b53e945be54d2a3b4ede9f43da9` |
| `targets/two-weight-general-kernels/n017_audit_hostile.md` | `c0406449d47efe8c7bda60e89d921607` |
| `targets/two-weight-general-kernels/blind_reconstruction.md` | `92c6d3441d896c27511da1a55e90149f` |
| `targets/two-weight-t1-corollaries/constructor_A.md` | `00bbf6eadfb2fb1558506a2e83b417b5` |
| `targets/two-weight-t1-corollaries/blind_reconstruction_A.md` | `1ad930a7b42b70261b28ac5a21592363` |
| `targets/two-weight-tests-2/constructor_A.md` | `7c488e1d4b13495f5b8ad2134e6c257f` |

Version 0.91 (30 December 2026, 00:12 PT) differs from version 0.9 (29 December 2026, 22:39 PT, md5 2efc7f0cb94f2cdb70c06e4a1a21fe4c) only in credits and in the reference [QL].

Places where the paper differs from the audited target texts; both paper auditors have now read them:
1. Sections 4–7: one proof for both parts of the target, for a pair (μ,ν) ∈ {(σ,w), (w,σ)}. The two directions differ in Lemmas 4.2(c), 4.5 and 4.6.
2. Lemma 2.3 (Hardy operator in ℝⁿ): own proof after Muckenhoupt.
3. Lemma 3.1(b): choice of L, with the repair of the hostile audit.
4. Lemma 3.3: Lemma 10 of the target, shortened by the use of Lemma 2.3.
5. Theorem 1.2(b): the A₂ condition comes from Theorem 1.3(i). The elementary proof for n = 1 with an explicit constant (Lemmas R1, R2 of `targets/two-weight-t1-corollaries/audit_hostile_A.md`) is not in the paper.
6. Theorem 1.4: the example of blind reader A, with λ_j^{-j} in place of λ_j^{-M}, so that one example serves all degrees and all orders of smoothness.

The points that version 0.91 recommended for attack (Lemmas 3.1(c), 3.2, 4.2(c), 4.4(b), 4.6, 5.1, 5.3, 5.4, Proposition 6.3, Section 7, Lemmas 9.1 and 9.5, credits in Section 1.7) are treated in both audits; no gap was found.

## The note of version 1.01

The section "Note added on 30 December 2026" says that the questions called open after Theorem 1.2 and in Section 1.7 (n ≥ 2, arbitrary measures: tests on indicators for p = 2, and all p ≠ 2) are answered in `paper/two-weight-indicator-tests` (target `two-weight-all-exponents`), with global tests. One bibliography item, [IT], is new. No theorem, proof or number has changed. **Condition:** enter this version only after the checks of that target are complete; until then version 1.0 stays valid.
