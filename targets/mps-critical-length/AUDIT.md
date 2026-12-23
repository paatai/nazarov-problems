Curated by Paata Ivanisvili

# AUDIT — target `mps-critical-length` (N138; 22 December 2026, PT)

Problem N138 (P007-Q1): is Δ = 1 allowed in Nazarov's extension of the McGehee–Pigno–Smith inequality to 1-separated real frequencies? Earlier results of the project on it (frequency sets of special form, arbitrary coefficients): `targets/mps-inequality/AUDIT.md`, paper `paper/mps-inequality/` (version 3).

## Verdict (22 December 2026, 02:42 PT): VERIFIED — N138 stays PARTIAL (stronger)

**Theorem A.** There is an absolute c_0 > 0 such that for all L > 0, all real λ_1 < … < λ_N (no separation), all |ω| = 1 and all a_j ∈ C with Re(ω̄a_j) ≥ 0: ∫_{-L/2}^{L/2}|Σa_je^{2πiλ_jt}|dt ≥ c_0 L Σ_j Re(ω̄a_j)/j.

## Second verdict (22 December 2026, 03:31 PT): VERIFIED — Theorem B and its corollaries; N138 stays PARTIAL (stronger)

**Theorem B** (Theorem 7 of `constructor_A3.md`). For L > 0, 0 < ρ < L/2, A > 0 there is c = c(L, ρ, A) > 0: if λ_1 < … < λ_N are real and ∫_{|t|≤L/2−ρ}|Σc_je^{2πiλ_jt}|²dt ≥ AΣ|c_j|² for all c ∈ ℂ^N, then ∫_{|t|≤L/2}|Σa_je^{2πiλ_jt}|dt ≥ cΣ|a_j|/j for all a ∈ ℂ^N.

Consequences for **all complex coefficients**: (B1) Δ = 1 is allowed for all 1-separated sets with at most θR_0 points in every interval of length R_0 (θ < 1, R_0 fixed; constant c(R_0, θ)); (B2) the same for the union of such a set and K lattice runs (constant c(R_0, θ, K)); (B3) every length L > D⁺(Λ) for finite subsets of a separated set Λ. Checks, files and fixes: section "Second result" below.

## Third verdict (22 December 2026, 04:08 PT): VERIFIED — Theorem C and the criterion behind it; N138 stays PARTIAL (stronger)

**Theorem C** (Corollary 14 of `constructor_A4.md`). For every integer K ≥ 0 there is c(K) > 0: if λ_1 < … < λ_N are 1-separated and, for some θ ∈ ℝ, among any K+1 consecutive λ_j at least one lies in θ+ℤ, then ∫_{−1/2}^{1/2}|Σa_je^{2πiλ_jt}|dt ≥ c(K)Σ|a_j|/j for **all** a ∈ ℂ^N. The number and the lengths of the runs in θ+ℤ are arbitrary. Criterion behind it: Theorem 13 (a strictly increasing map m of the other frequencies into free points of θ+ℤ with bounded displacements, bounded partial sums of the displacements, and one more free point near each of them). Checks and files: section "Third result" below.

## Fourth verdict (22 December 2026, 04:55 PT): VERIFIED — Theorem D; N138 stays PARTIAL (stronger)

**Theorem D** (Theorem 18 of `constructor_A5.md`; Theorem 16 there is the case K' = 0). For all integers K ≥ 1, K' ≥ 0 and all 0 < η ≤ 1 there is c(K, K', η) > 0 with the following property. Let Λ = {λ_1 < … < λ_N} be 1-separated and θ ∈ ℝ, and let Λ be the disjoint union of a set Λ_0 and of at most K' lattice runs of Λ (sets of consecutive elements of Λ in one coset of ℤ) that do not meet θ+ℤ. If any K+1 consecutive elements of Λ_0, none of which lies in θ+ℤ, span at least K+η, then ∫_{−1/2}^{1/2}|Σa_je^{2πiλ_jt}|dt ≥ c(K, K', η)Σ|a_j|/j for **all** a ∈ ℂ^N. It contains Theorem C and, for the length 1, (B1) and (B2). Checks and files: section "Fourth result" below.

## The question as printed, and what is settled

F. L. Nazarov, Algebra i Analiz 7 (1995), no. 2, p. 107 (Russian original; the page image was read):

> «Известная гипотеза Литтлвуда состояла в том, что ∫_{-1/2}^{1/2}|Σ_{j=1}^N e^{2πiλ_jt}|dt ⩾ c log N, где λ_1 < λ_2 < ⋯ ∈ ℤ — произвольные целые числа. Она была доказана (независимо) Конягиным [1] и Мак Ги, Пиньо и Смитом [2]; в [2] получен значительно более общий результат: ∫_{-1/2}^{1/2}|Σ_{j=1}^N a_je^{2πiλ_jt}|dt ⩾ c Σ_{j=1}^N |a_j|/j (a_j ∈ ℂ). (1)
> Сейчас мы покажем, что *неравенство* (1) *сохраняет силу и для любых вещественных показателей λ_j, если λ_{j+1} − λ_j ⩾ 1, а интеграл по отрезку [−1/2, 1/2] заменен на интеграл по отрезку I = [−Δ/2, Δ/2] с произвольным Δ > 1, причем константа в правой части зависит лишь от Δ.* (К сожалению, нам неизвестно, можно ли взять Δ = 1).»

Last sentence: "Unfortunately, we do not know whether one can take Δ = 1." The author's English draft (`smith.tex`, lines 73–93) has the same text: "(unfortunately I don't know whether it is possible to take Δ = 1)".

| part of the printed question | status |
|---|---|
| inequality (1) at Δ = 1 for all a_j ∈ ℂ with arguments in an arc of length 2α < π | **settled: yes**, constant c_0 cos α; separation is not needed; the same on every interval [-L/2, L/2], constant c_0 L cos α |
| in particular a_j = 1 (Littlewood's case): ∫_{-1/2}^{1/2}\|Σe^{2πiλ_jt}\|dt ≥ c_0 log N | **settled: yes** |
| inequality (1) at Δ = 1 for all a_j ∈ ℂ, 1-separated sets with at most θR_0 points in every interval of length R_0, also together with K lattice runs | **settled: yes**, constant c(R_0, θ, K) (Theorem B) |
| inequality (1) at Δ = 1 for all a_j ∈ ℂ, 1-separated sets in which any K+1 consecutive elements meet one fixed coset θ+ℤ | **settled: yes**, constant c(K) (Theorem C) |
| inequality (1) at Δ = 1 for all a_j ∈ ℂ, 1-separated sets in which any K+1 consecutive elements outside one fixed coset θ+ℤ span at least K+η, also together with K' lattice runs in other cosets | **settled: yes**, constant c(K, K', η) (Theorem D; contains the two preceding rows) |
| inequality (1) at Δ = 1 for all a_j ∈ ℂ and all 1-separated sets | **open**; equivalent to the case of real a_j of both signs (Proposition 6 of `constructor_A2.md`) |

Status **partial**, because (1) is stated for arbitrary a_j ∈ ℂ and the parenthesis asks for Δ = 1 in (1) as it stands. The source names no special case; the sentence "In particular, is ∫|Σe^{2πiλ_jt}|dt ≥ c log N" stood only in the restatement on our sheet and is now marked as ours.
For L < 1 the theorem cannot hold for all complex coefficients (a_j = (-1)^{j-1}binom(n,j-1), λ_j = j).

## Files (md5)

- `constructor_A.md`: audited version `5a90e1890826f518d6e17c2c7e096356` (01:45 PT); with the section "Errata after the audit" `0e9433834b3b6d0838a78bfd29cf7c26`. `constructor_A_errata.md` `7e5ef163627d1dc31ab7b41445ac7717` (times in the header).
- `constructor_A2.md`: `3f5d3ff121896d91c6cd0200e65cef79` (02:22 PT; Theorems 2–5, Propositions 5, 6).
- `audit_hostile_A.md`: `154aa1cb333514cfb3b1f3237eb35766`; code `code_audit_A/`.
- `blind_statements_A.md` `a800def2df5bbb7bb4f6d81b84f0779a`, `blind_statements_A2.md` `8f11c3fdb5fde1021eb52cae112c05d2`, `blind_reconstruction_A.md` `d88437100fd053808bb5c2cbdf6bea84`; code `code_blind_A/`.
- `code_A/`: numerical evidence of the constructor, not used in any proof.

## Checks

1. **Hostile audit A** (final 02:32 PT): Theorem 1, Corollaries 1–3, Propositions 2, 3, 4 VALID; Theorems 2–5, Propositions 5, 6 of the second report VALID; fixes F1–F5 are wording, F6 cosmetic, F7 optional (stronger form). Numerical attempts to violate the statements failed.
   The audit contains its own proof of the stronger form (its Section 4: transfer to the integers ⌊λ_j⌋). Before it was written, the auditor had received one line by message about the outcome of the blind reconstruction (positive; constant of the form c_0 L cos α without separation), but not its text.
2. **Blind reconstruction A, level 1** (statements only; R1 and R2 on file 01:48 PT, final 02:00 PT): R1 (= Theorem 1) VALID, R2 (= Proposition 2) VALID, R3 (= Proposition 3) VALID, R4 (= Proposition 4) VALID with N_0 = exp(240B/η), independent of A. It proves the stronger form
   (Theorem R1⁺) by a different route: clusters of the frequencies themselves, a Bessel inequality for 1-separated frequencies, Hardy spaces of the half-plane.
3. The recorder read the blind proofs of R1⁺, R3 and R4 line by line after the audit was final: correct. So Theorem A has two independent proofs. The proof printed on the sheet is that of the audit; its key estimates were also tested numerically (`transfer_check.py`, `unseparated_check.py`).
4. **One check only (hostile audit):** Theorems 2–5 and Propositions 5, 6 of `constructor_A2.md`. They are marked so on the sheet ((G1)–(G4)). The symmetrization step of Proposition 6 also occurs in the blind reconstruction. *Update (22 December 2026, 23:18 PT):* Proposition 6 has been checked since then: it is Remark 9.1 of `paper/mps-critical-length`, complete and correct according to both paper audits. Theorems 2–5 and Proposition 5 still have one check only.

## Fixes

F1–F5, F7: applied on the sheet; listed as errata at the end of `constructor_A.md`. F6: errata there too. No fix changes an argument.

## Known and new

- Known: the scheme of the proof (McGehee–Pigno–Smith 1981; Nazarov 1995 for Δ > 1). The step beyond it is small: a cutoff with nonnegative Fourier transform instead of diagonal dominance. The bound with weights by frequency (Proposition 2) is the classical sawtooth test for Hardy's inequality.
  For nonnegative coefficients, all real frequencies and the powers |f|^{2q} the analogous bound is due to Weber (Math. Inequal. Appl. 14 (2011), 529–534).
- New as far as we can tell: Theorem A (for L = 1, for L < 1, and without separation), Theorems 2 and 5, Propositions 3 and 4. Theorem 3 and Propositions 5, 6 are elementary. Both readers searched the literature independently; items not seen: the thesis of C. Saba (Bordeaux 2024) and
  M. Sababheh, Canad. Math. Bull. 54 (2011) (abstract only).
- It does not follow from the case Δ > 1 by comparing intervals (Bonami–Révész 2008, Theorem 5).

## Second result: Theorem B, (B1)–(B4)

**Files (md5).** `constructor_A3.md`: audited version `7a6858c7cdd3d6b8952fc1c04f35d8bc` (03:00 PT); afterwards the author corrected the times in the header line (`eab66525940b629fcbcc815cb919d248`); with the section "Errata after the audit" `0ddb15358c248a2fe999d9362ffc7679`. `blind_statements_A3.md` `6eeade7d7c46205303bd535780eaa82f`. `audit_hostile_A3.md` `91ecade8ac7eb383ed5701dbe8bb52e2`, code `code_audit_A3/`. `blind_reconstruction_A3.md` `304d32d524e6b12e169ba2a4ebaa9c12`, code `code_blind_A3/`.

**Checks.**
1. *Hostile audit A3* (03:03–03:26 PT): Theorem 7, Corollaries 8 and 12 VALID WITH FIXES (F1–F3, wording and citations); Corollaries 9, 10, 11 VALID. Kahane's theorem and the statements of the survey and of the paper on sparse frequencies were compared with the originals. Numerical attempts to violate the inequalities failed.
2. *Blind reconstruction A3, level 1* (statements only; first version 03:08 PT, final 03:15 PT): R5 (= Theorem 7), R6 (= Corollary 10), R7 (= Corollary 12) VALID, complete proofs. Differences: blocks of ratio 4 with constant weights in each block, Hardy space of the half-plane instead of Fourier series, and a **second proof of the uniform L² bound without Kahane's theorem** (its Section 5), so the constant in (B1), (B2) is effective.
3. *Recorder*, who is also the hostile auditor: the audit was closed and its md5 taken before the blind report was opened. The blind proofs, including Section 5, were then read line by line: correct. The proof printed on the sheet combines both (Cauchy–Schwarz for the blocks q ≥ m−1, as in the blind reconstruction; Fourier series on the interval, as in the constructor's text).
4. **One check only (hostile audit):** the exponent 3 in Corollary 8 (marked on the sheet, (B4)). Corollary 9 and the qualitative part of Corollary 11 are immediate from Theorem B and Kahane's theorem; the blind report states them in its Section 7. *Update (22 December 2026, 23:18 PT):* checked since then: Corollary 1.2 of `paper/mps-critical-length`, correct according to both paper audits.
5. Used from earlier work: Theorem D of `paper/mps-inequality` (260.1 for one lattice run), audited in `targets/mps-inequality/AUDIT.md`.

**Fixes.** F1–F4 are applied on the sheet and listed as errata at the end of `constructor_A3.md`. None changes an argument.

**Known and new.** Known: the dual function (McGehee–Pigno–Smith, Nazarov); density < length of the interval gives the L² bound (Kahane 1957, Théorème 4); every length if the gaps tend to infinity, with a constant from a compactness argument (Jaming–Kellay–Saba–Wang). New as far as we can tell: exactly biorthogonal, spectrally localized functions in place of the cutoff; Theorem B, (B1)–(B3); the exponent 3 in place of 15/2 (7+η) as Δ ↓ 1. The step is short and may be known to specialists. Both readers searched independently. Not seen in full: C. Saba's thesis (Bordeaux 2024; abstract only, it mentions no density condition).

## Third result: Theorem C and the criterion

**Files (md5).** `constructor_A4.md` `f4eebe4dd6f988dcd1339a1b99f41c3f` (03:30 PT; audited version, unchanged). `blind_statements_A4.md` `f7ba5d03184b732ab1615db27615fe4c`. `audit_hostile_A4.md` `7344875e52a26cda123ec999056609ac`, code `code_audit_A4/`. `blind_reconstruction_A4.md` `7874b5281211c97fd3dfdb14a4e3411d`, code `code_blind_A4/`.

**Checks.**
1. *Hostile audit A4* (03:34–03:53 PT): Theorem 13 (R9), Corollary 14 (R8), Corollary 15 VALID, no required fix. Attacked: existence of the map m next to long full runs (1-separation leaves |B|+1 free lattice points at every block B of other frequencies), uniformity when a frequency comes close to the coset, the use of the bounded partial sums, the extra free point, numerics on hard sets, comparison with the failure of the L² bound at the critical length, consistency with `paper/mps-inequality`.
2. *Blind reconstruction A4, level 1* (statements only; proof found before 03:57 PT, first version 04:02 PT, final 04:07 PT): R8 and R9 VALID. Complete proofs of both, by a different mechanism: the factors of the McGehee–Pigno–Smith product get additional bumps near t = ±1/2 that damp the leak of the lower blocks, and what is left is corrected through the coefficients of the biorthogonal functions by a fixed point argument (Brouwer). The biorthogonal functions are products of the same type, estimated on the lines Im ξ = ±1. For Corollary 14 whole blocks are rounded up or down. The proof gives slightly more: the inequality holds whenever functions with the bounds of its Lemma 1 exist.
3. *Recorder*, who is also the hostile auditor: the audit was closed and its md5 taken (03:53 PT) before the blind report was opened; the blind proofs were then read line by line: correct. The proof printed on the sheet follows the constructor's text.

**Fixes.** None required. Added on the sheet: the reference to Avdonin's theorem (averaged displacements, L² theory) and the remark that these sets satisfy a lower L² bound on the interval of length 1 itself.

**Known and new.** Known: the dual function for integers (McGehee–Pigno–Smith); generating functions of the type (2.3) in the theory of exponential Riesz bases (Kadec, Avdonin, Pavlov). New as far as we can tell: Theorem C and the criterion; the cancellation of the leakage of the lattice part by functions that vanish on the lattice part and at ±1/2.

## Fourth result: Theorem D

**Files (md5).** `constructor_A5.md`: audited version `b66845eb98998e79deac63a0a33b1a07` (04:11 PT); with the section "Errata after the audit" `cc4cd7ca7f06f615fc41a7f74291c701`. `blind_statements_A5.md` `bebd46c76996d90dd824d06c31fa1e11`. `audit_hostile_A5.md` `473fd51aa6929218c141589679f7a63d`, code `code_audit_A5/`. `blind_reconstruction_A5.md` `c1019a4c263ff8ab759a965ccbe02bba` (final, 04:58 PT; first recorded with `36ac40feed2213b800a9d9e6682c9c32`, since then notation, numerical checks and the literature section), code `code_blind_A5/`.

**Checks.**
1. *Hostile audit A5* (04:13–04:23 PT): Theorem 16 (R10) and Corollaries 17, 19 VALID; Theorem 18 (R11) VALID with one corrected citation (F1). Attacked: the bounded partial sums of the matching at block boundaries and in long sparse blocks, the count of free lattice points, the use of the ranks of Λ for the subset Λ_0, the pointwise bound of the lattice part at the points of the other runs, the sum over one run, uniformity, known limits (Ingham), numerics (exact test of the matching on 1320 adversarial sets, direct minimization of the quotient).
2. *Blind reconstruction A5, level 1* (statements only; first version with complete proofs 04:51 PT): R10 and R11 VALID, no correction. It proves a common form with the constant c(K, η)/(1+K') by a different mechanism: the functions that are biorthogonal to S and vanish on R come from an entire function with one additional complex zero for every group of elements of S with consecutive integer parts (no matching, no partial sums of displacements); then two separate dual functions are used, one for the sum over S with a small constant in front of the sum over R, and one for the sum over R with corrections at the nearby points of S. The report also contains an independent proof, with another absolute constant, of the bound for single lattice runs (Theorem D of the paper). *Disclosure by the reader (added 21:25 PT, 22 December 2026):* he had seen the first part of the sheet N138 (at most 4,200 characters: statement, status, beginning of the earlier results) in an earlier literature sweep on the same day; the constructor's reports were not seen. He noticed this only after his proofs were finished; his report ("no sheet was opened") speaks of the reconstruction itself. The proof uses nothing from the sheet, and its mechanism is different from that of the constructor.
3. *Recorder*, who is also the hostile auditor: the audit was closed and its md5 taken (04:23 PT) before the blind report existed (04:51 PT). The blind proofs, including the one for single runs, were then read line by line: correct. Its main lemma (uniform bounds of the biorthogonal functions) was also tested numerically on sets with up to 6400 elements: `code_audit_A5/recorder_lemma_check.py`. The proof printed on the sheet follows the constructor's text and uses the criterion. The hypothesis in Remark 1 of the blind report (the integer parts of any W consecutive elements outside the coset grow by at least W) looks weaker, but it implies the hypothesis of Theorem D with K = 2(W−1) and η = 1; so the two are equivalent up to constants.

**Fixes.** F1 (citation: Theorem D and Theorem H of the paper instead of Corollaries E and I), F2 (wording): errata at the end of `constructor_A5.md`; the sheet cites the right statement ((v) there). No argument changes.

**Known and new.** Known: as for Theorem C; the bound for single runs is ours (paper, version 3). New as far as we can tell: Theorem D. It is more than the union of the earlier results: sets with arbitrarily many long runs in θ+ℤ and long sparse pieces between them were covered neither by (B1), (B2) nor by Theorem C. The constant of this proof decays at least exponentially in K/η, so nothing can be said about η → 0; the dependence on K' is linear.

## What stays open

C(1) > 0 for all 1-separated sets and arbitrary complex coefficients; equivalently, for real coefficients of both signs. By Theorem B a negative answer needs sets that contain, for every M and δ > 0, M consecutive gaps < 1+δ, and that are not the union of a set as in (B1) with fixed R_0, θ and boundedly many lattice runs. By Theorem C such sets must also contain, for every K and every θ ∈ ℝ, K consecutive elements outside θ+ℤ. Theorem D says more: for all K, K', η and every θ they must contain, also after the removal of any K' lattice runs outside θ+ℤ, K+1 consecutive elements outside θ+ℤ that span less than K+η. The dyadic chains with alternating cosets (Question 9.2 of the paper) are not covered. A family of sums with ∫_I|f|/Σ|a_j|/j → 0 needs coefficients whose arguments fill arcs of length → π or more (Theorem A) and frequency sets with unboundedly many fast changes of the fractional parts (paper, Corollary I).

## Sentences that become outdated (not changed)

- `paper/mps-inequality/main.tex` (md5 `2295cd4fda7e8f4e21ef5a9d6232027d`): **ll. 967–971, Question 9.6: answered, yes to both parts.** l. 939 ("in the Littlewood case … this seems to be the first open case"): settled for a = (1,…,1) and for coefficients with arguments in an arc of length less than π. ll. 45, 68 ("remains open", "We do not
  answer it in general"): true for general coefficients, incomplete. ll. 851, 919 and the end of the abstract ("compatible both with C(1) > 0 and with C(1) = 0"): the minimizers have coefficients of almost constant argument, so they cannot give C(1) = 0. ll. 184–188, 856–857 (Theorem 1.2(b)): true; the order of L_N(1) is now known to be log N.
- `catalog/openness/E1_uncertainty.md`: l. 328 ("for T = 1 and real frequencies, nothing"), l. 339; a dated line was added at the end of the block. `catalog/papers/P007.md`: l. 18 (the bracket "In particular …" is not in the source and is answered), l. 20.
- Sheets N132, N133: nothing.
- *After Theorem B:* `paper/mps-inequality/main.tex` ll. 959 ff. (discussion of Question 9.4) is incomplete: in (a), sets in ℤ ∪ (ℤ+θ) whose runs have bounded length are covered by (B1), also together with boundedly many long runs; in (b), sets in which every M consecutive gaps contain one gap ≥ 1+δ are covered. "Sets with long runs and many junctions are covered by neither" stays true. Question 9.2 (dyadic chains) stays open.
- *After Theorem C:* `paper/mps-inequality/main.tex` ll. 959 ff.: "sets with long runs and many junctions are covered by neither" is no longer true for sets in ℤ ∪ (ℤ+θ) whose runs in one of the two cosets have bounded length; they are covered by Theorem C, with any number of long runs in the other coset. ll. 929–933 (Question 9.1): for such sets the constant does not depend on the number of runs.
- *After Theorem D:* `paper/mps-inequality/main.tex` ll. 959 ff. (discussion of Question 9.4): in (a), sets in ℤ ∪ (ℤ+θ) are also covered if, in one of the two cosets, among any K+1 consecutive elements outside the other coset there is a gap ≥ 2, also together with boundedly many other long runs; in (b), sets in which outside one coset of ℤ any K consecutive gaps contain one gap ≥ 1+η. "Sets with long runs and many junctions are covered by neither" stays true only if both cosets contain unboundedly many long runs. ll. 929–933 (Question 9.1): the constant does not depend on the number of runs in one coset. Question 9.2 (dyadic chains) stays open.
