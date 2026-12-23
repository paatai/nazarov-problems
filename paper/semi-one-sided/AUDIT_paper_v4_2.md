Curated by Paata Ivanisvili

# Paper audit 2 — paper/semi-one-sided, version 4 (N134)

Audited file: `main_v4.tex`, md5 `8851d1101d89e3d1a9410813d02a705a` (at the start and at the end), 31 pages. Read 05:51–06:25 PT, 22 December 2026.
Rules: `RULES_PAPERAUDIT4.md`. I did not open the report of the other auditor.

**Disclosure.** I wrote `blind_reconstruction_A.md`. The printed proofs of Corollary H.1 and Theorem I and Steps 1–2 of Section 11.3 follow it. For these statements the independent checks are therefore the hostile audit (Corollary 5, Theorem 4, and Theorem U, which proves Proposition 11.6 by a different method) and the other paper auditor. I derived the printed versions again line by line.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 3

`code_audit2_v4/fixes.diff` contains all fixes. Apply in the paper folder: `patch -p1 < code_audit2_v4/fixes.diff`; it changes `main_v4.tex`. The result compiles in three runs without warnings, 31 pages.

## 1. New statements

| Statement | Proof complete and correct? |
|---|---|
| Lemma 11.1, Proposition 11.2 | yes. No constant is lost in a step, because only ψ̂(q) with p_i < q ≤ k_i enters R_i, and v_{i−1} ⊥ w_i. |
| Remark 11.3 | yes: substitution u = ψv (ψ and 1/ψ are bounded), minimal norm = 1/distance, Gram quotient, second proof of (11.3). F3 for the word "error". |
| Proposition 11.4, Theorem H | yes. The condition is only needed for i > r. |
| ⌊(3/2)^j⌋: ratio 5/7, R(5/7) = 4 | yes, checked again in rational arithmetic. |
| Corollary H.1 | yes |
| Lemma 11.5 | yes. The constants depend on η and on F, and on F only through t in Step 1. |
| Proposition 11.6 | yes. All four cases of the index n in Step 2 are right. Step 3 avoids Privalov's theorem correctly: \|h_n(z)\| ≤ (2max P_z)^{1/2}τ_n^w with w > ½, and τ_n ≤ C′s^{q_{n+1}}. Second, independent proof: Theorem U of the hostile audit, which I checked step by step: correct and complete. F1 for a clash of notation. |
| Theorem I | yes: finite far part by the cut at −T, shift by λ, one lattice point per interval, order of the indices i(j), k_j ≤ η′k_{j+1} for large k, ν−(R+2)(1−ν) = ½, C > 16(R+3)log 2. |
| Remark 12.1(a) | yes |
| Remark 12.1(b), inequality (12.1) | yes: norm of the functional, non-vanishing for A ≥ ϰ, minimal-norm solution, orthogonality of v and w. |
| **Remark 12.1(c)** (in no report before) | **yes, given the quoted theorem.** Details in Section 2; F2. |

So Proposition 11.6 is confirmed. I would keep Corollary H.1 as it is: its short proof is the model for Proposition 11.6 and for Remark 12.1(c).

## 2. Remark 12.1(c), complete check

*The quotation.* [OU, Section 6] says that the spectrum of the corrected function can be localized in any given symmetric set Λ ⊂ ℤ that contains arbitrarily long intervals. This agrees with A. M. Olevskii, Russian Math. Surveys 40 (1985), no. 3, 181–224, Section 1 (remarks after Theorem 1.1): for f ∈ C(𝕋), the corrected function has a uniformly convergent Fourier series and frequencies in Λ. So the sentence in the paper is correct. Original: F. G. Arutyunyan, Mat. Zametki 35 (1984), no. 1, 31–41; Math. Notes 35 (1984), 19–24, doi:10.1007/BF01142289 (not read).

*The argument.* Start with φ ≠ 0 supported in an arc of length ≤ (1−ν)/2, and exceptional measure < min((1−ν)/2, |{φ ≠ 0}|). Then g ≠ 0 and |{g = 0}| ≥ ν. For f = z^{−m_0}g the negative frequencies −m satisfy m_0−m ∈ 𝓑 ∪ (−𝓑). I checked both signs of m_0: m lies in [1, 2max B_{i_0}] or in m_0+B_i with i > i_0. L ≤ η min B′_1 holds because min B′_1 ≥ (4/η−1)max B_{i_0}; max B′_i ≤ η min B′_{i+1} holds for both signs. The truncation as in Corollary H.1 gives h with ĥ(N) = f̂(0) and ∫_F|h|² ≤ ‖T_n‖² → 0. Correct.

*Two weaknesses of the statement (F2).* (1) As it stands, the claim is trivial: take L = 0, f = χ_{𝕋∖F} and truncate at the frequency −s. Then the head lies in the single block [1, s], ĥ(N) = 1−ν for all s, and ∫_F|h|² → 0 as s → ∞. The proof given shows much more: the blocks may be short compared with their distances from N, by any rate. F2 adds this condition; the proof changes only in the choice of 𝓑 and by one clause. (2) "There are no functions G_L" can be read as "for every L"; what is proved is that there is no family.

## 3. Old parts and changed sentences

I read Sections 1–10 once and the diff against version 3 completely. All changed sentences are correct and consistent with the new results: the (L\*) paragraph, Section 8 (new item, heuristic), Section 9.4, Remark 10.4(d), Section 13 and question (1). There are no undefined references, and the numbers used in the text are right. Author line, PDF author and the disclosure sentence (once) are as required; no other product or company names, no e-mail addresses.

## 4. Literature

- *Section 1.5, rotations.* Douglas–Shapiro–Shields, Theorem 2.5.1 (read: rotations by primitive 2^k-th roots of unity) and Theorem 2.5.5; Jöricke, Theorem 1 (read); the quotation from Kozma–Olevskii (read, end of Section 4) is exact.
- *Corollary H.1.* Anderson–Clunie, Theorem 3 (review): negative spectrum of density zero, zero on an interval. Zygmund (review): a lacunary series that converges to 0 on a set of positive measure vanishes. I did not check his theorem number. Aleksandrov 1996 (read): Λ(1)-sets. Aleksandrov 1997 (read): arcs. Abakumov: the review and Aleksandrov's introduction agree with the description; I did not see the theorem number.
- *Prediction.* Bondon (review) and Nakazi (review) agree with the description. The page range of [PIK], 1233–1239, is right.
- Bibliographic data of all new entries compared with Crossref and zbMATH: correct.
- *Novelty.* My own search of 22 December 2026 (blind reconstruction, Section 9) found no source for Theorems H, I, or for Proposition 11.6 with general lacunary Q and general sets of positive measure. The wording "as far as we can tell" is right.

## 5. Fixes (all MINOR; exact text in `fixes.diff`)

- **F1 (lines 1115, 1129, 1153, 1156).** In the proof of Proposition 11.6, Y_0 means both the constant of Lemma 11.5 and Y_0 = log(1/τ_0). The constant is renamed Y_*.
- **F2 (line 1214, Remark 12.1(c)).** Condition #B′_i ≤ ω(min B′_i), with ω → ∞ as slowly as one likes; "family of functions G_L"; one sentence on the trivial case without this condition. The proof changes only in the choice of 𝓑 and by one clause.
- **F3 (line 1064, Remark 11.3).** ρ^ν μ_J is the square root of the mean square error of the prediction. The text says "So it is the error"; it should be "its square is the mean square error".

## 6. Optional: a stronger and self-contained Remark 12.1(c)

`code_audit2_v4/optional_12_1c.diff` (apply after `fixes.diff`) replaces (c) by a version with a complete proof in the text. **It needs a second check before it is used.** It gives the same conclusion without a near block (L = 0), without Arutyunyan's theorem, and for every union 𝓑 of blocks of unbounded length. For 0 < p < 1 it constructs a set E with |E| = p such that all frequencies of χ_E lie in {0} ∪ 𝓑 ∪ (−𝓑): P_0 = p, P_{j+1} = P_j + P_j(1−P_j)cos 2πM_jx, with [M_j−2d_j, M_j+2d_j] in a new block. The increments are orthogonal and 0 ≤ P_j ≤ 1, so ‖P_j(1−P_j)‖ → 0 and P_j → χ_E. The construction is a real variant of Aleksandrov's inner functions with sparse spectra ([Al, Theorem 3.1]), which it credits. As a by-product, Proposition 11.6 is false for 𝓑 in place of Q, for zero sets of measure arbitrarily close to 1. So the gap condition there cannot be relaxed to lacunary blocks of unbounded length.

## 7. Tests (evidence only)

- `check_v4.py` of the author: rerun, all checks pass.
- `code_audit2_v4/check_audit2.py` (output `check_audit2.txt`):
  - (12.1) in 600 random cases; the bound is attained, and for s = 1 it is the step of Proposition 11.2.
  - Step 2 of Theorem I in rational arithmetic for 400 random configurations: no violation.
  - The example ⌊(3/2)^j⌋ for j ≤ 399.
- `code_audit2_v4/check_blocks.py` (output `check_blocks.txt`): the construction of Section 6 up to 8 blocks and degree 335 923. Frequencies outside {0} and the blocks: below 10⁻¹²; mean p and range [0, 1] as proved.
- The fixes and the optional version each compile in three runs without warnings (31 pages).
