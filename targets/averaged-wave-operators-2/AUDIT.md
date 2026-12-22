Curated by Paata Ivanisvili

# AUDIT — target `averaged-wave-operators-2` (N013, items (a) and (b) of the earlier list "Open"; 22 December 2026, PT)

## Object
U = multiplication by z on L²(μ), μ a finite measure on the circle 𝕋; X bounded on L²(μ); W_N^∓ = averages of UⁿXU⁻ⁿ (past) and of U⁻ⁿXUⁿ (future) over 1 ≤ n ≤ N; D_N = W_N^− − W_N^+; weak operator topology. The target answers the two questions of Section 1.5 of `paper/almost-intertwiners-singular`:

1. *Does every singular μ without atoms admit an X with rank(XU − UX) = 3 for which D_N does not tend to zero?* **No.** Exact criterion: Theorem A.
2. *Can both averaged wave operators exist and be different for a commutator of finite rank?* **Yes**, for every rank r ≥ 3: Theorem B.

## Files
| File | md5 |
|---|---|
| `constructor_A_v2.md` (final version), as audited | 6923084c56540f50c7b9ebb6c7a4045c |
| the same with Section 19, *Errata after the audit* (E1–E10) | ad2cb641b595354130f62c606e11b757 |
| `constructor_A.md` (first version, rank ≤ 5 in Theorem A) | cf789aa6bf67470e4f9640b16f43627b |
| `supplement_A3.md`, `supplement_B3.md` (contained in the final version) | 1e78f4b8d48c4fd91506a8b36e99a37f, 89274656feb42beb2afad1ade1c57919 |
| `supplement_C.md`, `supplement_D.md`, `supplement_E.md` | 0441c7c6ac48d8b44fe140616ff4dd23, f12e81962403884347aa277c76257f33, 1841d9b0cd685dd1c0104cc0d241f9fb |
| `audit_hostile_A.md` (first version and B₃; 06:32 PT) | 19737a73cfd153a6e7fa30d1bbf11dd1 |
| `audit_hostile_A_v2.md` (final version, C, D, E; 07:36 PT) | d18a0fdbce1d5799f0cd85444684c833 |
| `blind_reconstruction_A.md` (proofs written by 07:42 PT) | 7270e9d7d49c5eeed02723602b159b15 |
| `blind_reconstruction_C.md`, `_D.md`, `_E.md` (proofs 07:31, 07:32, 07:40 PT) | 15e83d8daefd876f477b8fe5b09f4f32, 33a97d65384c640e321f50a5371eafbe, 32bff5228f4ee609db4855b5247e2614 |
| `blind_reconstruction_A3.md` (unfinished, still being written; state of 08:30 PT) | 53d99d2d80812f900a73f50b273c630c |

Numerics (evidence only): `code_A/`, `code_audit_A/`, `code_blind_A/`, `code_blind_CD/`. `code_audit_A/check_sheet_formulas.py` checks the formulas of Part C (vi) as they are printed on the sheet.

## Verdicts
All blind reconstructions are of level 1 (statements only, no hints).

| Claim | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem A with rank **≤ 5**: (a) D_N → 0 for all bounded X ⇔ (b) for all X with rank(XU − UX) ≤ 5 ⇔ (c) μ(B(x,2r))/μ(B(x,r)) → 1 in μ-measure ⇔ (d) clusters | VALID | VALID (A) |
| Corollary A′ (two operators), rank ≤ 5; Corollary A″ (examples of both kinds) | VALID | VALID (A) |
| **Theorem A, A′ with rank ≤ 3**, and rank three in Corollary C′ (i) | VALID | **not finished**: the key step is still open in `blind_reconstruction_A3.md` |
| Theorem B: one singular μ without atoms; for every r ≥ 3 an X with rank r, W_N^− → I, W_N^+ → 0 | VALID | VALID (A) |
| Theorem C: a necessary condition on μ for two different limits | VALID | VALID (C) |
| Corollary C′ (ii): Cantor measures with ratio λ < 1/3, the two limits never differ | VALID | VALID (C) |
| Theorem D, formula and converse; Corollary D2 (bounded functions give D_N → 0) | VALID | VALID (D) |
| Theorem E: λ = 1/3, the two limits never differ | VALID | VALID (E) |
| Corollary D1 (existence, a reformulation) | VALID | not among the statements; not on the sheet |

**Rank three in Theorem A has one check only.** `blind_statements_A.md` asks for rank ≤ 5, and `blind_reconstruction_A.md` proves exactly this. The sheet therefore states the criterion with 5 as verified, and 3 as an improvement that "has been checked by one further reader only". Neither answer above depends on it. *When `blind_reconstruction_A3.md` is finished with VALID, change:* sheet N013, Part C, (i) (b) and the sentence after it, (v) ("of finite rank" → "of rank three"), the last sentence of "Known and new", the first item of the summary and the head line ("five" → "three"); this table; `our_status` in `problems.yaml`; the last line of the block P024-Q1 in `catalog/openness/A1_bellman.md`.

## The proofs are different
- *(c) fails ⇒ counterexample.* First version of the constructor: pairs of separated parts of arcs with random signs, two correcting pairs, rank 5. Reconstruction: random dipoles and distant reservoirs, rank 3 + 2. Final version of the constructor: an operator T with rank(TV − VT) = 1 for the perturbation V of U of rank one, rank 3.
- *Theorem B.* Constructor: binary Cantor set with alternating splittings; a quadratic and a linear equation for the functions p and c. Reconstruction: four equal clusters at the positions 0, 9, 10, 12 in every generation; it uses one explicit integer 4×4 matrix.
- *Theorem D2.* The constructor uses Bessonov's theorem; the audit and the reconstruction use the symmetry of α(V) and need no singularity.

## Third reading (recorder)
The reconstructions A, C, D, E were read completely; no gap found. The one finite computation in reconstruction A (Section 6.1: zero row and column sums, S = −462, rank 7 of the derivative) was repeated with own code in exact arithmetic (`code_audit_A/check_blind_generation.py`): confirmed. The recorder is also the hostile auditor.

## Fixes
F1 (the Riesz projection has the two limits in the other order) and F2 (form of the renewal theorem) concern the text only. They and the recommendations R1–R5 are in the errata of `constructor_A_v2.md`, together with the corrections to the supplements C, D, E, whose files are unchanged.
*Found while recording:* in Theorem E and Corollary C′ the measure is the law of e^{ix}, x = Σωᵢλⁱ; for λ = 1/3 the law of x is the classical Cantor measure only up to scaling. The sheet says so.

## Known and new
- *Known:* rank one and two (Kapustin; Bessonov 2012); Σ_j ā_jb_j = 0 μ-a.e. (Kapustin 2010, Theorem 6.1); the pair U, V (Clark); bounded functions of V, and averages of Uⁿq(V)U⁻ⁿ without a limit (Kapustin 2013, Theorem 4.4); for truncated Toeplitz operators on finite-dimensional model spaces a formula like Theorem D (Cima–Ross–Wogen 2008, Theorem 1.18; Sarason 2007, Section 12). These places, and Kapustin 2010, p. 50, and Bessonov–Kapustin, p. 4 of the arXiv version, were opened again while recording.
- *New as far as we can tell:* Theorems A–E with their corollaries. The searches are listed in `constructor_A_v2.md` (Section 15), `audit_hostile_A.md` (Section 7) and `blind_reconstruction_D.md` (Section 7).

## What the source asked, and what is open now
Source: Nazarov–Volberg 2002, §7, item 1.
1. *What can be said about Z if it almost intertwines two singular unitary operators?* Answered for compact ZU₁ − U₂Z by the structure theorem (sheet, Part A); for finite rank on L²(μ) there is in addition the formula of Theorem D.
2. *The same for "up to rank-one operator".* Answered in the literature (Kapustin 2005, 2010; existence: Poltoratski 2000).
3. *What takes the place of the wave operator, which vanishes?* Answered for the averages: rank one, both limits exist and are equal (Kapustin); rank two, they exist or fail together (Bessonov); rank ≥ 3, Theorems A and B.
4. *Criteria for boundedness, to which the source points.* Rank one: answered (two-weight theorems). Rank r ≥ 2: a criterion by one analytic matrix function (Part A); conditions on the spectral measures that can be tested are **open**.

**Recorder's opinion: partial.** The question is open-ended and names no target, and point 4, the direction that the source itself names, is open for r ≥ 2. The three readers of the status panel (`catalog/recheck/panel_1.md`, `panel_2.md`, `panel_3.md`) also say "partial"; `catalog/recheck/reverse_audit_1.md` holds the other view, that in a fair reading nothing is missing.

*Open on the sheet:* (a) testing conditions for r ≥ 2; (b) for which μ the two limits can differ, for example homogeneous Cantor measures with 1/3 < λ < 1/2; (c) the question of Bessonov and Kapustin whether the commutators with a kernel that is symmetric up to a multiplier span all commutators for which the averaged wave operators exist.

## Not recorded on the sheet
- Corollary D1 (see the table).
- The remark at the end of Section 11 of `audit_hostile_A_v2.md` (the necessary condition of Theorem C is not sufficient; example: the classical Cantor measure) and the other remarks of the auditor that nobody else has checked.
- `paper/averaged-wave-operators/` is a draft of this material that has not been audited; the sheet does not refer to it.

## Outdated sentences elsewhere (not changed)
`paper/almost-intertwiners-singular/main.tex` (md5 90cbd684dc886f59e63b7ebce33bf509): lines 149–153 (Section 1.5, "We do not know the answers to the following questions", both items); line 116 is true but incomplete, since both averaged wave operators can also exist and differ.

## Recorded
Sheet N013, Part C (stays partial; literature status PARTIALLY SOLVED), 22 December 2026, 08:32 PT.
