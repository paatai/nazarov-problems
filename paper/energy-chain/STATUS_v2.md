Curated by Paata Ivanisvili

# STATUS — paper/energy-chain, version 2

**Status: draft 1, before the paper audits.** The results passed a hostile audit and a blind reconstruction (`targets/energy-chain-2/AUDIT.md`, recorded on sheet N235 at 05:34 PT, 22 December 2026).

Until the merge, version 2 is `main_v2.tex`, `main_v2.pdf` and this file. The files `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`, `code/` belong to version 1 (partial results; it calls the question open). A copy of version 1 is in `version_1/`.

- Title: "A uniform bound for Nazarov's forced energy-preserving chain". 16 pages, `amsart`.
- Question: Nazarov's list, problem 7 (sheet N235), quoted verbatim in Section 1.1.
- md5 `main_v2.tex` 328c1e6c087fa19c20bbf808199a7f37, `main_v2.pdf` 3ae9908437ba8d0912d40da8feba0752 (22 December 2026, 06:12 PT). Three runs of pdflatex: no errors, warnings, undefined references or overfull boxes.

## Results

1. **Theorem 1.** For every measurable f with values in [0,1] and data in [0,1]: 0 ≤ u_j(t) ≤ C for all j ≥ 0, t ≥ 0, C absolute. The value 100 is not proved; the abstract, Section 1.1, the text after Theorem 1 and Section 1.5 say so.
2. **Corollary 2.** Data in [0,M], forcing in [0,M²]: bound CM. Two-sided chain on ℤ with data in [0,M]: exactly one solution bounded on finite time intervals, and bound CM.
3. **Proposition 3.** On a ring every nonnegative solution converges to the constant with the same energy; recurrent solutions are constant.
4. **Lemma 2.2** (from version 1, shorter proof). u_0 ≤ 3/√2 and u_k(t) ≤ 1 + 1.2√(k+5) for all t; so the value 100 holds at the sites k ≤ 6801.

## Sources

`targets/energy-chain-2/`: `constructor_A.md` 38b65aa95ec11266d085a15616fd5f90; `audit_hostile_A.md` 08f3613d20568303296cc6770f58ab63 (VALID, no required fixes); `blind_reconstruction_A.md` 12fdbbf1c3dd3078b50d51bb35312176; `AUDIT.md` da9a3481c887d058acffcd994e0d1333. Version 1: `version_1/main.tex` 656042bd6ac81ec66360740bad0f030b.

## Deviations from the constructor report

- **Two proofs combined.** The frame is the one-scale proof of the constructor. The cone estimate (Proposition 5.1) has the shorter proof of the blind reconstruction (exponential kernel, two-variable function Θ), checked line by line. Its error is C ℓ^{23/25} instead of C ℓ^{82/100}; the later stages only need an exponent below 98/100.
- **Audit remarks.** "At least three sites" is used in the comparison with the periodic Volterra lattice; this comparison now has a short proof by Poincaré recurrence. Cao–Chen is cited.
- **Not included.** The audit's bound n + C n^{99/100} for windows of n sites (its Section 8) was checked only once. Remark 1.1(a) has 2n + C n^{99/100}, which follows from the one-scale estimate.
- **Not carried over from version 1:** the bound of order √t in time, the results for constant forcing, the contraction and the structural facts. They remain in `version_1/`; the merge has to decide whether that is enough.
- **Added in this draft, please check:** the proof of Lemma 2.2 (identity (2.3) for all weights θ^k, ½ ≤ θ < 1), the sentence that the analogue of Corollary 2(b) fails for λ > 1 (Section 1.4), and the comparison with the Volterra lattice after Proposition 3.

## What a referee should check first

1. Lemma 6.1, cases B3 (comparison with the diagonal, W ≤ −v³/16), C2 and C3.
2. Proposition 5.1: derivative of L, Θ ≥ 0, the end points (they use the hypothesis (H2) on long windows).
3. The exact formula (7.7), the estimate (7.8) for sites with large right neighbours, and the cancellation of σΦ.
4. Section 8.4: weights at the ends (8.4), jumps of the moving window, the slack integral. Section 9: change of slope and right end.
5. Hypothesis (H3) and where it is used: v₋₁²v₀ ≤ 3/4 in (G2), and v₋₁ ≤ 1 in Lemma 4.1 and in the boundary terms of Section 7.

## Checks made for this draft (evidence for the transcription, not part of the proofs)

- Computer algebra: all algebraic identities of Sections 1, 2, 5 and 6 as printed, residual 0.
- (7.7) with all boundary terms as printed: 4000 random states, relative residual at most 7·10⁻¹⁶.
- Lemma 6.1 on random points (κ = 10⁷, 10¹⁰, 10¹⁴; Λ from 2048): ΛF₁ ≤ 4.8 for b < B (proved: 200); F ≤ 2.1 Λ𝒦b for b ≥ B (proved: 91).
- Section 11: front, largest value and random data are the values of version 1 (`code/chain_numerics.py` reproduces the first two); window averages from `targets/energy-chain-2/code_A/window_averages.txt`.

## Open

An explicit moderate constant, for instance 100 for the sites k ≥ 6802.
