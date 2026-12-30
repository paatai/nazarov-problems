Curated by Paata Ivanisvili

**30 December 2026, 14:17 PT: the legend of the marks; the paper stays FINAL.** Section 1.5 said that the statements marked ‡ "await audit". Both paper audits checked all statements with this mark (audit 1, Section 2, with one correction, R5, which is in the text; audit 2, Section 5), and since then no new one was added. Only one sentence of Remark 6.2 is later: since 22 December 2026 it refers to Theorem 2 of the final paper `bonnesen-counterexample` ([BQ]); the new legend says so. No theorem, proof or number changed. `main.tex` md5 `f6b35b4d17be63dbfabe73acbc3f551c` (before: `7149d44e35441fc9b539800573f48d48`), `main.pdf` md5 `898c0bf8d416081ff0c2c33bcf99c486` (changes with every build), 16 pages as before.

## Version 1.1, one reference updated (04:55 PT, 22 December 2026); the paper stays FINAL

The companion paper `paper/bonnesen-counterexample` is final and has a new title. Only the entry [BQ] of the bibliography changed; the numbers that are cited from it (Theorems 1 and 2, Section 1.4) are the same. `main.tex` md5 `7149d44e35441fc9b539800573f48d48`, `main.pdf` md5 `b9eed533bc6773872cfd5f1a6f984bbd`, 16 pages, no warnings.

## Version 1.1 (03:27 PT, 22 December 2026): the question is answered in a companion paper; the paper stays FINAL

Bonnesen's question has a negative answer in every odd dimension (sheet N109; `targets/constant-sections-projections/AUDIT.md`; `paper/bonnesen-counterexample`, at that time draft 1). The abstract, a dated note in Section 1.1, Sections 1.3 to 1.5 and Sections 6 and 7 say so now. Lemma U and Lemma U$_m$ are marked as false. One reference added ([BQ]). The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page.
What stays right: Theorems A, B and D, Corollary C, Proposition E, Remark 6.3 and case (a) of the conditional Proposition 6.1. Case (b) of Proposition 6.1 is void.
No theorem, proof, number or label changed. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
16 pages. `main.tex` md5 `32bca46edada5e2fe81374f9f0c687d7`, `main.pdf` md5 `12ccbcf0f34c919d8529a8ef19eaad00`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1 (revision 1), the text before: `main.tex` md5 `4131ea2519c36036bb48df451ad5ba76`, `main.pdf` md5 `68760f41230fdc450ed38a993d5412a6`; its record follows. The paper stays FINAL.

# STATUS — `paper/bonnesen-klee-uniqueness/` (N109)

**FINAL (version 1; 2026-12-09 08:45 PT). Version 1, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS → confirmation PASS. `main.tex` md5 4131ea2519c36036bb48df451ad5ba76, `main.pdf` md5 68760f41230fdc450ed38a993d5412a6, 15 pp. History: Version 1: draft (awaiting two paper audits)**

Title: *On Bonnesen's uniqueness question for maximal sections and projections* (amsart).
Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}` (checked in the PDF metadata).
Acknowledgment line exactly as prescribed. No e-mail addresses, affiliations, `\address`, `\email` or `\thanks` (grep over the folder and the PDF text).

**Pages: 15.**

## Files and md5

| File | md5 |
|---|---|
| `main.tex` | `17adf893d694160856e25c51c547f1dd` |
| `main.pdf` | `82ab12f1e353e7ec77d5e4902540d99d` |

Code (`code/`, 26 text files, each under 15 kB; copied byte-identically from `targets/bonnesen-klee-uniqueness/code_*`, with `.out` renamed to `.txt`):

| File | md5 |
|---|---|
| `code/code_A/beta_majorana.py` | `f8460f9b2baa856afd97203134b6aff0` |
| `code/code_A/beta_majorana.txt` | `305b0ab5d16e2a662d9f449ae8ad2471` |
| `code/code_A/bilinear_checks.py` | `7240ba6dd50e57bcdc498661434bb3ee` |
| `code/code_A/bilinear_fixed.txt` | `082764d1a0deadfdc0d98ed56ef13aee` |
| `code/code_A/bilinear_kappa.txt` | `3ae7aca04a7e2d6ae3e90d47b529a610` |
| `code/code_A/bilinear_pair.txt` | `3cff11ef3e5808061ab19e744b920a03` |
| `code/code_A/bilinear_top.txt` | `38baaccc87b2c7db8e538afca1c0d33c` |
| `code/code_A/pair_L13.txt` | `f073e3497bf505ddf01a6831a423cac5` |
| `code/code_A/pair_L15.txt` | `964cf1c3ee1ce2b9bb6408363d11feb6` |
| `code/code_A/pair_L17.txt` | `b7167ac97dc57b3add5e9c1d4d91ea22` |
| `code/code_hostile_A/beta_exact.py` | `a185c98e6466e22d85dd3a5e85b1d17c` |
| `code/code_hostile_A/beta_exact.txt` | `6ca98af41b7984b9d92f4c1003bc13eb` |
| `code/code_hostile_A/indep_B_checks.py` | `269a7cce6e599b96dc41a322e4be3fdc` |
| `code/code_hostile_A/indep_B_checks.txt` | `5fdc6e24951f5a23533d7e7ed7fe2526` |
| `code/code_hostile_A/zonal_ratio_scan.py` | `b7669d3c2aae3f97de9893072efae867` |
| `code/code_hostile_A/zonal_ratio_scan.txt` | `a5c7fed4229770721f2923a9a931f95c` |
| `code/code_hostile_A/zonal_zero_divisor.py` | `83080525297e1ce57374357a3ac64c9e` |
| `code/code_hostile_A/zonal_zero_divisor.txt` | `584496ace59c83a90b88effa457183b0` |
| `code/code_hostile_A/zonal_zero_divisor2.py` | `96fa082fa6996bf438d741039aa558c3` |
| `code/code_hostile_A/zonal_zero_divisor2.txt` | `b94b7f74aab85aa94b4ddc1a0679291e` |
| `code/code_blind_A/check_R1_beta.py` | `7eaa58d9da5a59e232959f2e630c18b4` |
| `code/code_blind_A/check_R1_beta.txt` | `3a3bdffaf3de6d1a196a17b67fa10397` |
| `code/code_blind_A/check_B_bilinear.py` | `5b9bf099b6e68849f3590f43f5833bb1` |
| `code/code_blind_A/check_B_bilinear.txt` | `7f24aba69901bd3fcf3d6a73facf3c21` |
| `code/code_blind_A/check_R3_remainder.py` | `7935ae1e1f90d0b6d9cdfa356c8f7166` |
| `code/code_blind_A/check_R3_remainder.txt` | `5fc709e638831db5b60c3c28cc5cfecb` |

`indep_B_checks.py` reads `../code_A/pair_L*.txt` and imports `../code_A/bilinear_checks.py`; the folder layout keeps this working.

Sources read (all read-only):

| Source | md5 |
|---|---|
| `targets/ROLES.md` | `29591905c29f7e8ce274ec770f358e29` |
| `targets/bonnesen-klee-uniqueness/AUDIT.md` (coordinator's verdict 07:07 PT) | `f25897a8c7e2449cf454db3fd692722a` |
| `targets/bonnesen-klee-uniqueness/NOTE.md` | `1d58ba2ceaed9a9b72808cd2f887c832` |
| `targets/bonnesen-klee-uniqueness/constructor_A.md` | `b3f864829468b610f596976f19561105` (= md5 audited) |
| `targets/bonnesen-klee-uniqueness/audit_hostile_A.md` | `af8b594c3cdf211e1076a7d40481d3ce` (= md5 in AUDIT.md) |
| `targets/bonnesen-klee-uniqueness/blind_reconstruction_A.md` | `aaffa8815845177d6cf41e54849f337a` (= md5 in AUDIT.md) |
| `targets/bonnesen-klee-uniqueness/blind_statements_A.md` | `9056ea43ba26d03834d1a0c9a3a09b4b` |
| `paper/bonnesen-sections/main.tex` (N110, FINAL; cited as [CS]) | `bbd9a1f00c70bd89150ef835094033e5` |

## Build

- Built in `/tmp/bku-build` with three LaTeX passes; only `main.pdf` was copied into this folder.
- No undefined references or citations, and no multiply defined labels.
- **No overfull boxes.** The first build had two, of 30.3pt and 23.9pt (in §6.3 and §7). Both were removed by rewording and a `sloppypar` around the code list.
- One underfull `\vbox` (badness 3088) on p. 11: vertical stretch before §6 starts on a new page. It is harmless.
- PDF creator and producer fields are empty.

## Reproducibility

All 13 runs (the 11 scripts, with `bilinear_checks.py` in four modes) were rerun single-threaded in `/tmp/bku-rerun`, in about 11 minutes in total.

- Every stored output was reproduced exactly, apart from timing lines and the `PAIR-DONE` end marker in `bilinear_pair.txt`, which was added by the original wrapper.
- `pair_L13/15/17.txt` were regenerated byte-identically.

## Numbering map (paper ↔ sources)

The task fixes the paper's Theorem D as the theorem on partners of bodies of revolution (constructor Theorem 6.2). The constructor's "Theorem D" (formal uniqueness) is therefore **Proposition 6.1** here, labelled conditional.

| Paper (page) | constructor_A.md | blind_reconstruction_A.md | hostile verdict |
|---|---|---|---|
| Question 1.1 (p. 1) | — | — | — |
| **Theorem A** (statement p. 3, proof §3, p. 7) | Theorem A (§3.2) | R2 (Lemmas 2.1–2.2) | VALID |
| **Theorem B** (p. 3; proof §4, p. 9) | Theorem B (§4) | R3 (§3.1–3.6) | VALID (m6) |
| **Corollary C** (p. 3; proof p. 9) | Corollary C | R4 | VALID |
| **Theorem D** (p. 3; proof p. 11) | Theorem 6.2 | R5 (Lemma 5.3, Lemma L, 5.6) | VALID |
| **Proposition E** (p. 4; proof p. 10) | Proposition 6.1 | R6 (Lemma 5.1) | VALID |
| Lemma U (p. 4), Lemma U$_m$, Lemma R (p. 12) | Lemmas U, U′, R (§5) | — | m1 |
| Lemma 2.3 (parity) | Lemma 1.1 | §0 standard facts | VALID |
| Proposition 2.4 (second-order system) † | Proposition 3.1 | — | VALID (m7) |
| Remark 2.5 † | Proposition 6.5(b), first sentence | — | VALID |
| **Lemma 3.1** (β_{k,l} ≠ 0) | Lemma 2.1 | R1 | VALID |
| Remark 3.2 ‡ (Chebyshev covariance) | numerical check in `beta_majorana.py` only | — | — |
| Proposition 3.4 (binary-form model; classical) † | Proposition 3.3 | — (R2 uses the null cone directly) | VALID; KNOWN |
| (3.5), the constant c_L | κ_L in Theorem B step (6) | Corollary 2.3 | m3 |
| Remark 3.6 † (descending induction) | Corollary 3.4 | — | VALID |
| Remark 3.7 † (symmetries) | NOTE §4 remark | — | m5 |
| Lemma 4.2 (f ↦ M_{K_f} is C³ on E_L) | (used N110 smoothness) | Lemma 3.3 | — |
| Lemma 4.3 (cubic remainder) | — | Lemma 3.4 | — |
| Lemma 4.4 (difference of an even function) | — | Lemma 3.5 | — |
| Remark 4.7 (both signs; first-derivative bound insufficient) | — | §3.7; `check_R3_remainder` | — |
| Remark 4.8 (1); (2) ‡ | discussion of Corollary C; — | R4; — | — |
| Lemma 5.1 (equality case) | proof of Proposition 6.1 (via N110) | Lemma 5.1 | VALID |
| Lemma 5.2 (linear algebra) | (different proof of Theorem 6.2) | Lemma L | — |
| Lemma 5.3 (latitude lemma) | (different proof of Theorem 6.2) | Lemma 5.3 | — |
| Remark 5.4(1) (Reuleaux prism, sharpness of (∗)) | — | §7, point on R5 | — |
| Remark 5.4(2) † (K_Z + D_0 versus K_Z + D) | Remark 6.3 | — | VALID (m4) |
| Proposition 6.1 † (formal uniqueness; conditional), proof ‡ | Theorem D (§5) | — | correctly labelled conditional (m1) |
| Remark 6.2 ‡ (one polynomial family) | parenthetical after Lemma U′ (§5) | — | — |
| Remark 6.3 † (zonal data; (b) with the S1 hypothesis) | Proposition 6.4 | — | (a) VALID; (b) INVALID as stated → S1 |
| §6.3 numerics, Table 1 | §7.1–7.2 | `check_B_bilinear` (minima for L = 3, 5) | labels correct; reproduced; m2, m3 |
| §7 computations | `code_A/` | `code_blind_A/` | `code_hostile_A/` |

† = checked by the hostile audit only. ‡ = new in this write-up. Both markers are explained in §1.5 of the paper.

## Hostile fixes (`audit_hostile_A.md`), all applied

| Fix | Where | How |
|---|---|---|
| S1 (serious) | Remark 6.3(b) | **Constructor Proposition 6.4(b) is excluded as stated.** It is kept only as a remark labelled with the corrected hypothesis: g and g̃ are real-analytic on (−1,1), i.e. φ and ψ − ℓ are real-analytic on S²∖{±e}. The "analytic near the equator" version is described as not proved, and its flat case is stated to be open, with the hostile zonal scripts as exploratory evidence. Not used elsewhere. |
| m1 | Lemma U$_m$, Proposition 6.1(b) and its proof, §6.1 | Lemma U$_m$ is stated for C^m. For families smooth into every C^k, Lemma U for C^∞ suffices. Only the injectivity of R on even continuous functions is used ("not the invertibility of R on smooth functions"). Case (a) is conditional on Lemma R only, case (b) on Lemmas R and U$_m$. |
| m2 | §6.3 "Reading", §1.4 | Now reads "numerically, no estimate … appears to hold uniformly in L; if this is so, …". The elementary localization example for the gradient normalization is included. The table's content is "the observed rate of decay". |
| m3 | (3.5), §6.3 | Distinct symbols: c_L (sup norm, L²-normalized; enters Theorem B) and ν_L, ν′_L (L² norm; two normalizations). |
| m4 | Remark 5.4(2) | The unknown profile is one-variable, but M and P are functions on S², so the system is overdetermined. |
| m5 | Remark 3.7 | Proved only for spherical polynomials; concerns only the second-order data; symmetry is modulo H₁ (translations). |
| m6 | — | Moot. The paper's proof of Theorem B is the blind route (Lemmas 4.2–4.4) with its own constants. The original proof's constant slips are mentioned in §1.5. |
| m7 | (F4), §1.5 | The defect formula is cited as [CS, Theorem B]. That is N110's final statement, with absolute ε₀ > 0 and C₀, and only the C² norm enters. |

## Item table

| Item in the paper | both | hostile-only | blind-only | new in the paper |
|---|:-:|:-:|:-:|:-:|
| Lemma 3.1 (β_{k,l} ≠ 0, closed form, sign) | ✓ | | | |
| Theorem A (statement; top-degree identity (1.3)) | ✓ | | | |
| Proof of Theorem A via (1.2) V_φ − V_ψ = B(φ−ψ, φ+ψ) and no zero divisors | | | ✓ (route adopted) | |
| Use of the binary-form model and unique factorization in that proof | | ✓ (Prop. 3.4 †, classical) | | |
| (3.5) quantitative form c_L > 0 | | | ✓ | |
| Theorem B (statement) | ✓ | | | |
| Proof of Theorem B: Lemma 4.2 (C³ on E_L), Lemma 4.3, Lemma 4.4, both signs via ‖a‖‖b‖ | | | ✓ (route adopted) | |
| Corollary C (one sign on all of I) | ✓ | | ✓ (whole interval) | |
| Theorem D (a), (b): decoration ω, constant-width faces, revolution iff ω linear, strictly convex case | ✓ | | | |
| Theorem D additions: K₂\|E has constant width; data only on S^{d−1} ∩ E; "revolution" for an arbitrary axis (dense subgroup) | | | ✓ | |
| Theorem D(b): K₂\|E = F(K₂,±e)\|E + (c − r_±)(B³ ∩ E); constant width ⇒ strictly convex, written out | | | | ✓ (immediate) |
| Proposition E (mirror consequence), Lemma 5.1 | ✓ | | ✓ (all d ≥ 2, data at u₀ only) | |
| Lemmas 5.2, 5.3 (blind route to Theorem D) | | | ✓ | |
| Remark 5.4(1) (Reuleaux prism) | | | ✓ | |
| Lemma 2.3 (parity) | ✓ | | | |
| Proposition 2.4 (second-order system), Remark 2.5 | | ✓ | | |
| Proposition 3.4 (binary forms, normalization (e)) | | ✓ | | |
| Remarks 3.6, 3.7 | | ✓ | | |
| Remark 5.4(2) | | ✓ | | |
| Proposition 6.1 statement (constructor's Theorem D, with m1) | | ✓ | | |
| Remark 6.3 (zonal; (b) with S1) | | ✓ | | |
| §6.3 numerics (evidence only) | | ✓ (reproduced) | ✓ (L = 3, 5 minima) | |
| Remark 4.7(2) numerics (`check_R3_remainder`) | | | ✓ | |
| Remark 3.2 (Chebyshev covariance proof of the bracket's positivity) | | | | ✓ ‡ |
| Remark 4.8(2) (C^∞ maps into E_L: one sign to infinite order) | | | | ✓ ‡ |
| Proof of Proposition 6.1 (order counting with Lemma 4.4 in C^m; σ an isometry of C^m) | | | | ✓ ‡ |
| Remark 6.2 (one polynomial family; the equal-order case) | | | | ✓ ‡ |
| Omitted: constructor Proposition 6.5(a) (mean formula and energy identity) | | (hostile VALID) | | omitted. Its first part is N110 Prop. 9.4, cited only in §7. |

None of the ‡ items is used in the proofs of Theorems A, B, D, Corollary C or Proposition E.

## Flagged items

1. **‡ items await audit:** Remark 3.2, Remark 4.8(2), the proof of Proposition 6.1, and Remark 6.2.
2. **Constructor Proposition 6.4(b) is excluded as stated.** It appears only as Remark 6.3(b), with the hostile S1 hypothesis, marked † and titled accordingly. The flat (smooth, non-analytic) zonal case is open.
3. **Conditional result.** Proposition 6.1 (the constructor's "Theorem D") is conditional on Lemma R in case (a), and on Lemmas R and U$_m$ (C^m) in case (b). Lemma R is not proved.
4. **Dropped constructor claim.** The parenthetical after constructor Lemma U′ ("Lemma U′ suffices … whenever the leading odd …") fails when the orders of a and b are equal. It is replaced by Remark 6.2 (‡), and Lemma U′ is not stated.
5. **Numerics are evidence only.**
   - The §6.3 values are upper bounds from local searches, and the search for ν_L stalls for L ≥ 11 (bracketed values in Table 1).
   - Neither c_L nor ε_L is explicit.
   - "c_3 ≥ 0.36" holds only if the computed ν_3 is the true minimum, and is stated that way.
6. **Literature seen only second-hand.**
   - The text of [Gar06] Problem 8.9 was not seen; it is cited via [Gar26, p. 37], quoted from `NOTE.md`.
   - [BF87, p. 51] is cited via the quotations in [NRZ13] and [ANRY23].
   - The NRZ13 and ANRY23 quotations and locators were checked against the local texts.
7. **Locators and bibliographic details not checked against the books.**
   - Locators: [Sch14] §1.7, Thm. 1.7.1, Thm. 1.7.2, Cor. 1.7.3; [Roc70] Thm. 25.5; [ABR01] Ch. 5; [Gar06] Thm. 3.3.6, Cor. 7.2.7 and Ch. 3 (the last three as in N110).
   - Bibliographic details of [Maj32] and [Roc70], and the title and pages of [GV94], are from memory.
   - [GRYZ12], [GSW97] and [RY13] are from `NOTE.md`. [ANRY23], [ABR01], [BF87], [Gar06], [Gar26], [Kle69], [NRZ13], [NRZ14] and [Sch14] match N110's entries.
8. **N110 locators** (§2.1, §2.2, (2.2), (2.3), Lemmas 2.1, 2.4, 4.1, 5.1, 5.2, 5.6, 6.1, 6.3, Thm. 3.1 Steps 1–2, Prop. 9.4, Theorems B and C) were taken from N110 `main.tex` (md5 above). Recheck them if N110 is renumbered.
9. **Source discrepancies.**
   - The output of `indep_B_checks.py` labels the L = 13 and L = 15 values "kappa_17". This is noted in §7.
   - `blind_reconstruction_A.md` §6 lists nine (k,l) pairs and "≤ 4×10⁻¹⁴" for `check_B_bilinear`. Its output has eleven pairs, including (1,3) and (2,3), with a maximum relative error of 2.3×10⁻¹⁴. The paper follows the output.
   - `NOTE.md` has changed since the hostile audit (audited md5 `ed970157…`, current `1d58ba2c…`). The paper uses it only for literature quotations.
10. **Changes from the sources.**
    - The horizontal decoration is written ω, instead of the sources' q, to avoid a clash with the quadratic form q of (F5).
    - For a partner about a non-parallel axis, Theorem D uses the blind 5.6 argument instead of the constructor's appeal to an N110 corollary.
11. **Cosmetic.** "Remark 6.3" (theorem counter) and "§6.3" (subsection) share a number.
12. **Bibliography.** It contains publisher names, as in N110.

No git commands that write were run. PDF builds and reruns were done in `/tmp/bku-build` and `/tmp/bku-rerun` only.
