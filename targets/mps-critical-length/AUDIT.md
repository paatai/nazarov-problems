Curated by Paata Ivanisvili

# AUDIT — target `mps-critical-length` (N138; 22 December 2026, PT)

Problem N138 (P007-Q1): is Δ = 1 allowed in Nazarov's extension of the McGehee–Pigno–Smith inequality to 1-separated real frequencies? Earlier results of the project on it (frequency sets of special form, arbitrary coefficients): `targets/mps-inequality/AUDIT.md`, paper `paper/mps-inequality/` (version 3).

## Verdict (22 December 2026, 02:42 PT): VERIFIED — N138 stays PARTIAL (stronger)

**Theorem A.** There is an absolute c_0 > 0 such that for all L > 0, all real λ_1 < … < λ_N (no separation), all |ω| = 1 and all a_j ∈ C with Re(ω̄a_j) ≥ 0: ∫_{-L/2}^{L/2}|Σa_je^{2πiλ_jt}|dt ≥ c_0 L Σ_j Re(ω̄a_j)/j.

## The question as printed, and what is settled

F. L. Nazarov, Algebra i Analiz 7 (1995), no. 2, p. 107 (Russian original; the page image was read):

> «Известная гипотеза Литтлвуда состояла в том, что ∫_{-1/2}^{1/2}|Σ_{j=1}^N e^{2πiλ_jt}|dt ⩾ c log N, где λ_1 < λ_2 < ⋯ ∈ ℤ — произвольные целые числа. Она была доказана (независимо) Конягиным [1] и Мак Ги, Пиньо и Смитом [2]; в [2] получен значительно более общий результат: ∫_{-1/2}^{1/2}|Σ_{j=1}^N a_je^{2πiλ_jt}|dt ⩾ c Σ_{j=1}^N |a_j|/j (a_j ∈ ℂ). (1)
> Сейчас мы покажем, что *неравенство* (1) *сохраняет силу и для любых вещественных показателей λ_j, если λ_{j+1} − λ_j ⩾ 1, а интеграл по отрезку [−1/2, 1/2] заменен на интеграл по отрезку I = [−Δ/2, Δ/2] с произвольным Δ > 1, причем константа в правой части зависит лишь от Δ.* (К сожалению, нам неизвестно, можно ли взять Δ = 1).»

Last sentence: "Unfortunately, we do not know whether one can take Δ = 1." The author's English draft (`smith.tex`, lines 73–93) has the same text: "(unfortunately I don't know whether it is possible to take Δ = 1)".

| part of the printed question | status |
|---|---|
| inequality (1) at Δ = 1 for all a_j ∈ ℂ with arguments in an arc of length 2α < π | **settled: yes**, constant c_0 cos α; separation is not needed; the same on every interval [-L/2, L/2], constant c_0 L cos α |
| in particular a_j = 1 (Littlewood's case): ∫_{-1/2}^{1/2}\|Σe^{2πiλ_jt}\|dt ≥ c_0 log N | **settled: yes** |
| inequality (1) at Δ = 1 for all a_j ∈ ℂ | **open**; equivalent to the case of real a_j of both signs (Proposition 6 of `constructor_A2.md`) |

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
4. **One check only (hostile audit):** Theorems 2–5 and Propositions 5, 6 of `constructor_A2.md`. They are marked so on the sheet ((G1)–(G4)). The symmetrization step of Proposition 6 also occurs in the blind reconstruction.

## Fixes

F1–F5, F7: applied on the sheet; listed as errata at the end of `constructor_A.md`. F6: errata there too. No fix changes an argument.

## Known and new

- Known: the scheme of the proof (McGehee–Pigno–Smith 1981; Nazarov 1995 for Δ > 1). The step beyond it is small: a cutoff with nonnegative Fourier transform instead of diagonal dominance. The bound with weights by frequency (Proposition 2) is the classical sawtooth test for Hardy's inequality.
  For nonnegative coefficients, all real frequencies and the powers |f|^{2q} the analogous bound is due to Weber (Math. Inequal. Appl. 14 (2011), 529–534).
- New as far as we can tell: Theorem A (for L = 1, for L < 1, and without separation), Theorems 2 and 5, Propositions 3 and 4. Theorem 3 and Propositions 5, 6 are elementary. Both readers searched the literature independently; items not seen: the thesis of C. Saba (Bordeaux 2024) and
  M. Sababheh, Canad. Math. Bull. 54 (2011) (abstract only).
- It does not follow from the case Δ > 1 by comparing intervals (Bonami–Révész 2008, Theorem 5).

## What stays open

C(1) > 0 for arbitrary complex coefficients; equivalently, for real coefficients of both signs. A family of sums with ∫_I|f|/Σ|a_j|/j → 0 needs coefficients whose arguments fill arcs of length → π or more (Theorem A) and frequency sets with unboundedly many fast changes of the fractional parts (paper, Corollary I).

## Sentences that become outdated (not changed)

- `paper/mps-inequality/main.tex` (md5 `2295cd4fda7e8f4e21ef5a9d6232027d`): **ll. 967–971, Question 9.6: answered, yes to both parts.** l. 939 ("in the Littlewood case … this seems to be the first open case"): settled for a = (1,…,1) and for coefficients in a half-plane. ll. 45, 68 ("remains open", "We do not
  answer it in general"): true for general coefficients, incomplete. ll. 851, 919 and the end of the abstract ("compatible both with C(1) > 0 and with C(1) = 0"): the minimizers have coefficients of almost constant argument, so they cannot give C(1) = 0. ll. 184–188, 856–857 (Theorem 1.2(b)): true; the order of L_N(1) is now known to be log N.
- `catalog/openness/E1_uncertainty.md`: l. 328 ("for T = 1 and real frequencies, nothing"), l. 339; a dated line was added at the end of the block. `catalog/papers/P007.md`: l. 18 (the bracket "In particular …" is not in the source and is answered), l. 20.
- Sheets N132, N133: nothing.
