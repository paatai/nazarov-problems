Curated by Paata Ivanisvili

# INTEGRATION: target `zygmund-exponent-7` (problem N133; 29 December 2026, PT)

Contents: (a) fields for `problems.yaml`; (b) lines for `catalog/openness/E1_uncertainty.md`; (c) files; (d) what was not done; (e) changes of the sheet N133; (f) related sheets; (g) older papers.

**Condition: met.** Both checks are complete (29 December, 9:16 PM PT): hostile audits of versions A, B, C and of the reduction; blind reconstruction of the reduction (level 1) and of the local theorem (level 2). See `AUDIT.md`.

**Base of the sheet:** `problem.tex` of commit 3d23e326f, unchanged at ddd466e5c (md5 ed65f3ae1732f8f302fee339b18d460f).

## (a) Proposed fields for `problems.yaml`

### N133

`progress: full`, `result: solved`, `target: zygmund-exponent-7`; `literature_status` stays `STILL OPEN` (no published answer), `solution_citation` stays empty; `status_refs` unchanged.
`papers`: unchanged for now (`zygmund-exponent`, `rademacher-fourier-exponent-two`, `zygmund-dust-sets`); put `zygmund-exponent-one` in the first place when that paper is published.

`our_status` (complete new field; the earlier partial results are shortened, because the sheet and the older papers keep them):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction, 29 December 2026) — solved: the optimal exponent is β* = 1. There is an absolute constant C such that log C(E,Λ) ≤ C·(R/μ(E))·log^20(2eR/μ(E)) for every measurable set E of positive measure and every spectrum Λ with R(Λ) ≤ R, R ≥ 1, where R(Λ) is the largest number of representations of a nonzero integer as a difference of two elements of Λ. So every exponent larger than 1 is admissible; no exponent smaller than 1 is (Nazarov, 1993), and the order 1/μ(E) is attained by arcs E with R = 1. Second question of the source: for every s < 1 the integral of log^s(1 + 1/|f|) is bounded in terms of s and R(Λ) for all f with ‖f‖₂ = 1 and spectrum in Λ (Nazarov: s < 1/2); for s = 1 it can be infinite, already for one smooth f with R(Λ) = 1 (problem N128). Main tool, a local estimate for sums p of n exponentials with arbitrary real frequencies: if |p| ≤ 1 on an interval 5W outside a set of relative measure at most ρ ≤ 1/100, then log|p| ≤ C·(nρ + 1)·log^17(en) on W; Turán''s lemma alone gives C·n. New as far as we can tell. Earlier results of this project, sharper for special sets and spectra: log C(E,Λ) ≤ C·R²/μ² without logarithm; C·(R/μ)·log(2K) for unions of K arcs; C·(R/μ)·log(2N) for spectra in an interval of length N; the exponent 1, up to one logarithm, for arcs with small holes at any number of scales. Checks: the local estimate has three proofs, each passed a hostile audit, and a fourth one by a blind reader who knew the statements of the key lemmas; the other steps were audited and reconstructed from the statements alone. Open: whether the logarithms are needed, that is, whether log C(E,Λ) ≤ C(R)/μ(E).'
```

`short_title` (complete new field):

```yaml
  short_title: 'Quantitative Zygmund theorem: the optimal exponent of 1/|E| is 1; log^s(1 + 1/|f|) is uniformly integrable exactly for s < 1'
```

`keywords`: add `exponential sums with real frequencies`, `Remez-type inequalities`.

### N128

`progress`, `result`, `literature_status`, `target`, `papers` unchanged. In `our_status` replace the last sentence

    Open: the powers log^s, 1/2 ≤ s < 1

by

    The powers are settled since 29 December 2026: φ(x) = log^s(1 + x) is allowed if and only if s < 1 (for s < 1 by the answer to problem N133). Open: the exact range of φ between log x/(log log x)^a, a > 21, and log x/log log log x

### N127, N132, N233, N080

No field changes. None of these entries quotes the exponent 2 + ε or the power 1/2.

## (b) Lines for `catalog/openness/E1_uncertainty.md`

Block P005-Q4 (N133):

- 2026-12-29 (PT): answered by this project: **β\* = 1** (sheet N133; `targets/zygmund-exponent-7/AUDIT.md`). Literature status unchanged (no published answer; searches of 29 December 2026). Theorem: log C(E,Λ) ≤ C·(R/μ(E))·log^20(2eR/μ(E)) for all measurable E with μ(E) > 0 and all Λ with R(Λ) ≤ R, R ≥ 1; C absolute. Second question of the entry: log^s(1+1/|f|) is uniformly integrable for ‖f‖₂ = 1 and spectrum in Λ if and only if s < 1 (s = 1 fails by the theorem of N128). Open, and not part of the question: whether log C(E,Λ) ≤ C(R)/μ(E). Credit found in the audits: P. Borwein, T. Erdélyi, Math. Ann. 316 (2000), 39–60, DOI 10.1007/s002080050003 (inequalities of Remez type for the span of exponentials with real exponents).

Block P004-Q4 (N128):

- 2026-12-29 (PT): status unchanged (PARTIALLY SOLVED in the literature). By the answer to P005-Q4 (sheet N133) the powers in Havin's question are settled: φ(x) = log^s(1+x) is allowed if and only if s < 1. The exact range of φ stays open.

## (c) Files (all under `integration/n133/`, same relative paths as in the repository)

To publish the sheet copy `problems/` and `targets/`. The folder `paper/` is a draft and comes later.

- `problems/N133-optimal-exponent-in-the-quantitative-zygmund-the/problem.tex`, `problem.pdf`: new version of the sheet (md5 in `SHEET_READY.txt`)
- `targets/zygmund-exponent-7/`: `AUDIT.md`, `INTEGRATION.md`, `apply_notes_sheets.py`, `apply_notes_papers.py`, the code folders `code_audit_A_local`, `code_audit_A_reduction`, `code_audit_B`, `code_audit_C`, `code_integrator`, and these texts (copies from the shared folder; inside the reports the old names `n133_*` occur):

| File | md5 | |
|---|---|---|
| `constructor_A.md` | `4e0b47828af73574977476dee73b75b1` | version A and the reduction |
| `constructor_A_errata.md` | `47ab4f6fb4f0771fc1c3367c03109cd5` | errata E1–E4. (Added on 31 December 2026: since 29 December, 22:28 PT, the file also has E5 to E7, md5 419eb1f508f08d3d446595ee31aae3bd. E5: small points. E6: a credit, Borwein and Erdélyi 2000; it is on the sheet and in `paper/zygmund-exponent-one`. E7: a shorter form of one step; its author says that nobody has checked it) |
| `constructor_B.md` | `c22bf452c2376e770783eab0077e0033` | version B, earlier parts |
| `theorem_LF1_B.md` | `6e2da70ab1c2a480a858d8fbad333236` | version B, local theorem |
| `constructor_C.md` | `cddc212a03cb68c66367a80b14098de6` | version C |
| `comparison_B.md` | `9dd8570122459db40ac08a8a44a740dc` | comparison of A and B |
| `audit_hostile_A_local.md` | `c61e91b41359c6392978dbff5bc15fac` | = n133_A_audit_hostile_local.md |
| `audit_hostile_A_reduction.md` | `625142e88462146667c2f4d92f58b626` | = n133_R_audit_hostile.md |
| `audit_hostile_B.md` | `006f1f40086b35821b426bde2796a73a` | = n133_B_audit_hostile.md |
| `audit_hostile_C.md` | `e439c464ede2a6ceb0a5667532d5e608` | = n133_C_audit_hostile.md |
| `blind_reconstruction_reduction.md` | `c6014a3462f5f161d9eb9541cd890cb5` | = n133_blind_reduction.md, level 1 |
| `blind_reconstruction_local.md` | `aa3764bd8f3c83715944a6a99040090f` | = n133_blind_local_3.md, level 2 |
| `blind_statements_A.md` | `eb21ad5acd41b1621cdd38de25ff14ad` |  |
| `blind_statements_B.md` | `ba62267d058ed0a1bb0dc91c99f39791` |  |
| `blind_statements_C.md` | `57d34286d777701c754f03e10a7f9cea` |  |
| `blind_hints_A.md` | `933742c9a7f2eee32e9fb5f8777eb1f2` | = n133_level2_hints_A.md |
| `blind_hints_B.md` | `d450e6a664b3334b88a0e707b95093fd` | = n133_level2_hints_B.md |

Not copied: logs and partial reports (`log_A.md`, `part*_A.md`, `C/PROGRESS.md`, `C/notes_scheme.md`, `C/COMPARISON.md`, `n133_blind_local_1.md`, `n133_blind_local_2.md`).

## (d) What was not done

- No git command that writes. `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md` and `catalog/openness/*` were not edited. `OPEN_STATUS.md` (lines 29 and 1074–1081), `README.md` (lines 80, 317) and `REPORT.md` (lines 122, 254, 262) quote the old state of N133.
- `STATUS.md` and `REVISIONS.md` of the three older papers were not edited (new md5 sums are needed after the notes).
- The constants and the powers 17 and 20 of the logarithm were not optimized.

## (e) Changes of the sheet N133

The file is a new version, not a patch. Source, area, verbatim statement and literature status are kept. New: header line; Theorems 1 to 4 with the outline of the proof; "What remains open"; "How this was checked". Shortened or moved:

| Old text | Where it is now |
|---|---|
| Proof of the power 2 without loss; proof of the bounds for unions of arcs and for bounded spectra | kept on the sheet (older papers cite the sheet "with proof") |
| Growth lemma for sets without thin gaps; equivalent form with dense regions | statements (e), (f) on the sheet; proofs in `targets/zygmund-exponent-3/blind_reconstruction_A.md` and `second_reading_AB.md` |
| Multi-scale dust, weaker forms with the factor of the length of the arc | statement (d) on the sheet in the form of `paper/zygmund-dust-sets`; weaker forms dropped |
| Periodic sets with holes, explicit constants | statement (c) on the sheet; proofs in `paper/zygmund-exponent` |
| "A related inequality" (from N134) | dropped: it gave no bound for the constant C(E,Λ) |
| "What remains", conditions that would give β* = 1 | replaced by the answer |

## (f) Related sheets

What β\* = 1 changes there, in short:

- **N128 (Havin's question).** The question was already answered (φ(x) = log(1+x) is not allowed). New: the powers left open on the sheet are settled. φ(x) = log^s(1+x) is allowed if and only if s < 1, and for s < 1 there is a bound that depends only on s and R(Λ). The exact range of φ stays open.
- **N127 (Kislyakov-type conjecture).** Status unchanged, both directions. For Zygmund spectra (which are Λ(4)-sets) the uniform integrability that the conjecture predicts for p = 4, log^{1−ε}, is now a theorem; before, only log^{1/2−ε} was known.
- **N132 (union of two spectra).** Status unchanged. For one spectrum the exponent 2 + ε quoted there becomes 1 + ε. The new theorem says nothing about unions.
- **N080 (Rademacher Fourier series, Hadamard gaps).** Status unchanged. For comparison: for the whole Zygmund class the best exponent of 1/μ(E) is 1, so no power of log(1/μ(E)) is possible there.
- **N233 (random spectra).** Status unchanged; the quoted exponent 2 + ε becomes 1 + ε.

These notes refer only to the sheet N133 and can be applied together with it.

Run `python3 apply_notes_sheets.py REPO` (check only) and then with `--write`; it replaces ten passages, each found exactly once at 210d5686e and at ddd466e5c. Checked again at ddd466e5c. Test build of the five changed sheets: no error, no undefined reference, no overfull box above 5 pt.

| Sheet | Passages |
|---|---|
| N128 | header ("Open: ..."); item on general Zygmund spectra; "So in Havin's question ..."; paragraph "What remains" |
| N127 | note on the exponent 2+ε (what the conjecture predicts for p = 4 is now true for Zygmund spectra); "Best known results now" (two places: log^{1−ε}, and p < 4 instead of p < 3) |
| N132, N233 | the parenthesis "the ε can be dropped" becomes "2+ε can be replaced by 1+ε, and 1 is optimal" |
| N080 | item (iii) of "What remains open": a note that for the whole class of Zygmund spectra no power of the logarithm is possible |

N132 stays open: the new theorem concerns one spectrum. N127 stays as it is in both directions.

## (g) Older papers

**Apply these notes together with the paper `zygmund-exponent-one`, not before:** they cite it.

Run `python3 apply_notes_papers.py REPO` in the same way: 13 replacements in three papers, dated notes only; no theorem, proof or number of a statement changes. Test build: no error, no undefined reference, no overfull box.

| Paper | Notes |
|---|---|
| `zygmund-exponent` (1.4 → 1.5) | abstract; Section 1.1 (scope); Section 8 (open problems; last paragraph); reference to the new paper |
| `zygmund-dust-sets` | Section 1; reference |
| `log-integrability-spectra` (1.2 → 1.3) | Section 1 (the range of φ; the note on the ε); reference |

`rademacher-fourier-exponent-two`, Section on open questions, item (3), quotes the exponent 4/p for spectra whose differences form a Λ(p)-set. The exponent 2/p + ε (Theorem 4 of the sheet) has been seen by one reader only. A note should wait for the audit of the new paper; proposed text: "(Note added on DATE: $4/p$ can be replaced by $2/p+\eps$ \cite{ZO}.)"
`zygmund-union`, `zygmund-union-large-sets`, `sidon-spectra-uniform`, `random-spectra-zygmund`, `random-sparse-zygmund` quote Nazarov's bound with 2 + ε as a known theorem. This stays correct; no note is needed.
