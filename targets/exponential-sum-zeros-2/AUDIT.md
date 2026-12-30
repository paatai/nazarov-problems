Curated by Paata Ivanisvili

# AUDIT — target `exponential-sum-zeros-2` (problem N125; follow-up of `exp-sum-zeros`; 22 December 2026, PT)

**Question.** F. Nazarov, Zap. Nauchn. Sem. POMI 201 (1992), Problem 1, p. 120: is there an absolute constant δ > 0 such that no exponential polynomial p(z) = Σ_{k=1}^n c_k e^{iλ_k z} with λ_k ∈ ℂ, |λ_k| ≤ 1, has l+n−1 zeros in a disc of radius δl, for any l ∈ ℕ? The same question in another form: Algebra i Analiz 5 (1993), §4.1.

**Answer: yes.**

**Claims.**
1. (Theorem 1) There is an absolute constant C (C = 3500 is admissible) such that every nonzero solution of Q(D)p = 0, deg Q = n, all roots of Q in a closed disc of radius Δ, has at most (n−1) + CΔr zeros, counted with multiplicity, in every closed disc of radius r > 0. In particular this holds for sums of n exponentials with frequencies in that disc.
2. (Corollary 2) Problem 1 has a positive answer with every δ < 1/C, for all n, l ∈ {1, 2, …}, for open and closed discs.
3. (Corollary 3) |z−z_j| ≥ γ(j−(n−1))/(n−1) with an absolute γ > 0: the inequality of the paper of 1993, for all zeros z_j and all z ∈ ℂ.
4. (Corollary 4) (a) At most (n−1) + Cdd′ zeros in a set of diameter d if the frequencies lie in a set of diameter d′. This answers a question of Khovanskii and Yakovenko (1996, §3.4, item 1): the Chebyshev excess is bounded for bounded sets. (b) An estimate for the growth of the means of log|p| over circles.

## 1. Files
| File | md5 | Time (PT) |
|---|---|---|
| `constructor_A.md` (audited version) | 1371f2cb0c2ed142c3adeb8998c2c3e2 | 22 Dec, 04:53 |
| `constructor_A.md` (with the section "Errata after the audit") | 067d6cc3e1d64a92a3156f83a5d4c662 | 22 Dec, 06:39 |
| `blind_statements_A.md` | 06b049ba13bc8d26ff05424b9a309a00 | 22 Dec, 04:53 |
| `blind_hints_A.md` (level 2) | 6638aeaa7ae4ce05d6366624ff8eb4a5 | 22 Dec, 04:53 |
| `audit_hostile_A.md` | 9913d89cc6c431dc3980d0d811a09b7c | 22 Dec, 05:40 |
| `blind_reconstruction_A.md` | e658d208e037a5934efd1e30ac47eeb4 (final). The record was made with the version of 06:36 PT, which had all verdicts (md5 2ae859306b16f6a8ff7510005af64a81); after that the sections on numerics and literature were written | 22 Dec, 06:44 |
| sheet `problems/N125-…/problem.tex` | 2a66a5692241322f90ca5dd2dadc99a6 | 22 Dec, 06:39 |

`code_audit_A/`, `code_blind_A/`: numerical evidence only, not used in any proof. `code_audit_A/fixed_point.py` was added after the audit report (06:03 PT): on functions that really have many zeros (sin z; Σω^k e^{ω^k z} for n = 3,…,6) the key identity (2.1) holds with relative error 10^{−59}, and the norm of the contraction is at least 1.065 for every radius tested, as it must be.

## 2. Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction A |
|---|---|---|
| 1 (Theorem 1) | VALID, C = 3500 | VALID, level 2: complete own proof with C = 12800 |
| 2 (Corollary 2) | VALID; complete positive answer to Problem 1 | VALID (l ≥ 1 is needed) |
| 3 (Corollary 3) | VALID | VALID |
| 4 (Corollary 4 (a), (b)) | VALID | VALID |

- **Hostile audit A** (04:56–05:40 PT): every line and every constant derived again; no gap, no required fix, four optional remarks. Problem 1 was compared with the scan of the original page.
- **Blind reconstruction A** (04:56–06:36 PT). Level 1 (statements only, until 06:11 PT): the corollaries given Theorem 1, and of Theorem 1 the small-disc case (at most n−1 zeros for Δr ≤ ρ₀), collinear frequencies, (n−1) + (2/π)ℓr for a path of length ℓ through the frequencies, and (3/2)(n−1) + CΔr. Level 2 (after opening the hints): a complete proof of Theorem 1. It differs from the constructor's proof in the details: the equation Q(D)p = 0 enters through a contour integral of the generating function Σ p^{(k)}(0)ζ^{−k−1} (instead of the division with remainder modulo Q), the coefficients of Q are estimated on the circle |ζ| = M/2, and the cases are N ≤ 2n and N > 2n (instead of r ≤ n/960 and r > n/960).
- *Third reading.* The recorder is the hostile auditor. After his own report was final he read the blind reconstruction (version of 06:36 PT) completely: Lemma 3.2, Lemma 3.3 with all factors, both cases of Section 3.4 and all constants. No error found.
- *Fourth reading (added on 22 December 2026, 21:50 PT).* A reader who had no part in this target read the complete proof of the constructor line by line (06:20 PT) and later the shortened proof on the sheet: VALID, no correction; the identity of Lemma 2.1 and the constants were tested with an own program (`catalog/recheck/status_audit_3.md`, N125; `catalog/recheck/code_status_audit_3/n125_check.py`). He had seen the first lines of the hostile audit, so this is a second reading of the proof and not a blind reconstruction.

*Disclosure.* The hints file gives the plan of the proof (divided differences and the Hermite–Genocchi formula, the use of Q(D)p = 0, Cauchy's estimates on two circles, centring, Mρ a small multiple of n) and leaves the choice of M and ρ as a question. So the two complete proofs of Theorem 1 are independent in their estimates, but not in their plan. The auditor opened no reconstruction before 05:40 PT; afterwards, for the text of the record, he read `sheet_proposal_A.md`, `SKETCH.md` and `blind_hints_A.md`.

## 3. Remarks and their treatment
| Remark | Source | Treatment |
|---|---|---|
| Corollary 3 for \|z−z_j\| = 0 | audit, R1 | erratum E1; on the sheet |
| C ≥ 1, so δ ≤ 1 is necessary in Problem 1 | audit, R2 | erratum E2; on the sheet ("Sharpness") |
| The thesis of Voorhoeve (1977) was not seen | audit, R3 | erratum E3; on the sheet ("Searches") |
| Voorhoeve's bound 2(n−1) + (4/π)Δr | audit, R4 | on the sheet ("Previous results") |
| Corollary 2 needs l ≥ 1 | blind reconstruction, Section 4 | erratum E4; on the sheet ℕ = {1, 2, …} |

## 4. Known and new
- **Known before.** At most (1+ε)(n−1) + C(ε)Δr zeros (Tijdeman 1971); 2(n−1) + (4/π)Δr (Voorhoeve 1976); (n−1) + (2r/π)·ℓ(Λ), ℓ(Λ) the length of the shortest polygonal line through the frequencies, hence (n−1) + C√n·Δr in general and (n−1) + O(r) for frequencies on a curve of bounded length (Khovanskii–Yakovenko 1996); at most n−1 zeros for Δr ≤ 0.025 (Hayman 1973), for Δr < 1/8 and n > 4 (Voorhoeve, reported by van der Poorten 1977), and for Δr < 0.26 (`targets/exp-sum-zeros`).
- **New as far as we can tell:** claims 1–4. Searches: `audit_hostile_A.md`, Section 5, and the blind reconstruction (06:40–06:42 PT): no earlier source for claim 1; closest are the results of Tijdeman, Voorhoeve, Hayman and Khovanskii–Yakovenko listed above.
- The tools are classical. The use of two radii, one for the frequencies and one for the zeros, was not found in the literature.

## 5. What stays open
Nothing of Problem 1. Not claimed: the best constant, and the stronger hypothesis (H): at most n−1 zeros in every disc of radius εn (stable non-vanishing of the HCIZ integral; see `targets/hciz-stable-nonvanishing/NOTE.md`). **Since 30 December 2026 (H) is proved:** `../turan-constant-four-T`, Theorem Q, and `paper/turan-canonical-mean`, Theorem 4.1.

## 6. Papers and older texts
- `paper/exponential-polynomial-zeros` (draft 1, 05:52 PT) contains the theorem and its consequences.
- `paper/exp-sum-zeros` (final): version 1.3 (05:51 PT) has a dated note that Problem 1 is solved; its theorems stay correct.
- `targets/exp-sum-zeros/AUDIT.md`: the statement that Problem 1 remains open is outdated; the file was not changed.

**Note (22 December 2026, 15:52 PT).** Voorhoeve's older bound, as reported by van der Poorten (1977, p. 28), holds for Δr ≤ 1/8 and n ≥ 4, as on the sheet, not for Δr < 1/8 and n > 4 as printed above.

**Note (22 December 2026, 22:12 PT).** `blind_reconstruction_B.md` is a stopped attempt of a second reader: it has no verdict and is not counted as a check. The independent proof of Theorem 1 is the one of `blind_reconstruction_A.md`, which used the hints (level 2). Section 6 describes the state of 06:39 PT; `paper/exponential-polynomial-zeros` is final since 06:49 PT and `paper/exp-sum-zeros` is now version 1.5.
