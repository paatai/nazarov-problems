Curated by Paata Ivanisvili

# Hostile audit A4 — target `mps-critical-length` (N138): Theorem 13, Corollaries 14 and 15

- Audited file: `constructor_A4.md`, md5 f4eebe4dd6f988dcd1339a1b99f41c3f. Statements: `blind_statements_A4.md`, md5 f7ba5d03184b732ab1615db27615fe4c.
- Work of 22 December 2026, 03:34 PT to the time at the end. `blind_reconstruction_A4.md` was not opened before this report was closed, nor any other blind file of this round except the statements.
- Code: `code_audit_A4/` (own programs). Third-party papers only in /tmp. The auditor is also the auditor and the recorder of the third report.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| R9 = Theorem 13 (one coset plus a set S with an increasing map m into free lattice points, (M1)–(M3)) | **VALID** |
| R8 = Corollary 14 (every K₀+1 consecutive frequencies meet one coset θ+ℤ; all complex coefficients; constant c(K₀)) | **VALID** |
| Corollary 15 (two properties of sets with small ratio) | **VALID** (uses Corollary 10 of the third report) |

No gap and no required fix. Three optional additions in Section 5. N138 stays **PARTIAL**.
Novelty: new as far as I can tell (Section 6).

## 1. The proof of Theorem 13, line by line

**Free lattice points near S.** λ ∈ S is not an integer (θ = 0) and has distance ≥ 1 from all other elements of Λ, so the nearest integer n(λ) is not in Λ. σ(λ) is well defined, lies in ℤ∖(R∪m(S)), and |σ(λ)−λ| ≤ K₃.

**Lemma 2.1.** P = m(S)∪{σ(λ)} has |S|+1 distinct elements, E_λ/sin(πy) = O(y^{−2}), hence Σρ_n = 0 and Ψ_λ is a trigonometric polynomial with integer frequencies that vanishes at ±1/2. (i) holds because P∩R = ∅ and no μ ∈ S is an integer.
(ii) *First-order terms.* On each side of y the μ ∉ N_y form a terminal (initial) segment of S, because m is increasing. The weights 1/|y−m(μ)| are monotone and at most 1/(2K₁+1). By (M2) the sum of δ_μ over any segment of S is at most 2K₂; leaving out λ costs at most K₁. Abel's inequality gives ≤ 2K₂+K₁ on each side. *Second-order terms:* |log(1+x)−x| ≤ x² for |x| ≤ ½, and Σ(y−m(μ))^{−2} ≤ 2. So L₀ is correct.
*Near factors.* At most 4K₁+3 of them. If y is within ½ of a pole n₀, then sin(πy) removes exactly this pole; every other element of P has distance ≥ ½ from y. I checked the three cases n₀ = m(μ₀), n₀ = m(λ), n₀ = σ(λ) separately. Decay: two poles at bounded distance from λ give 1/(y−λ)². With one pole the decay would be 1/|y−λ| and the sup norm bound would fail; this is what σ is for.
*The constant c_λ.* If λ → n(λ), then sin(πλ) → 0 like |λ−n(λ)|. This is compensated in each case: by the numerator if n(λ) ∈ {m(λ), σ(λ)}, and by the factor μ₀ of Φ_λ(λ) if n(λ) = m(μ₀). These are all cases, by the choice of σ(λ). The bound is uniform in the position of λ.
(iii) The coefficients of Ψ_λ are its values at integers, so the sup norm is ≤ 5C₁, and Schur's test applies in both directions (S is 1-separated).

**The lattice part.** (2.5): only n' ≥ n contribute, because the frequencies of f_q(G_q−1) are −n'+s with s ≥ 0; the sum over 2^{q+1} > r(n) is ≤ 4κε/r(n). Correct.
(2.6): blocks l ≥ q−1 by the Bessel inequality with constant 2, in total 2κ2^{−q/2}. Blocks l ≤ q−2: X_l = λ−max R_l > 2^{q−1}, and e(n_l t)f_l(t)G_l(t) is analytic, since all n' ∈ R_l are ≤ n_l. (2.7) is right: sinc(X+s) = (−1)^s sin(πX)/(π(X+s)), and Fubini holds because v ∈ ℓ². The sum over l can be taken inside the Poisson integral, since e^{−X_lτ} ≤ e^{−Dτ} for all these l and Σ_l|f_l||G_l| ≤ e/ε pointwise. This is the step that gives a bound without a factor log. Total ≤ (2κ+2e/π)2^{−q/2}/ε < 9·2^{−q/2}/ε. Correct.

**Lemma 2.2.** Σ_{S_l}|b_λ| ≤ β by Cauchy–Schwarz and #S_l ≤ 2^l. In (2.8) the terms with s = 0 are exact by (i), for λ ∈ R as well as for λ ∈ S. For s ≥ 1, l ≥ m−1: Parseval on λ+ℤ. For s ≥ 1, l ≤ m−2: λ+s−λ' ≥ 2^{m−1}+s, (Σ_s(2^{m−1}+s)^{−4})^{1/2} ≤ 1.7·2^{−3m/2}. Here only s ≥ 0 occurs, so λ+s moves away from the block. Correct.

**Conclusion.** F_R is fixed first; then t_λ, then F_{b'} with β' = C₃/ε, then F_{b''}. The errors are ¼+⅛+⅛ = ½. ‖F‖_∞ is bounded by constants that depend on K₁, K₂, K₃ only. There is no circularity: ε is chosen without reference to C₄, and η', η'' after ε.

## 2. The points named in the task

**(1) Existence of m.** The question was where an exceptional frequency can go if the runs next to it are long and full. Answer: 1-separation leaves room. If a ∈ R is the last lattice frequency below the block B, then a ≤ min B−1, so ⌊min B⌋ ≥ a+1 is free; in the same way ⌈max B⌉ is free, and all integers between them are free. The interval H_B contains |B|+1 free integers at least, because ⌈max B⌉−⌊min B⌋ > max B−min B ≥ |B|−1. Between two blocks there is an element of R, so the H_B are disjoint and ordered; m is increasing across blocks. No Hall-type argument is needed. At the two ends of Λ there is only more room.
*Partial sums.* The L+1 maps m_p (p elements rounded up) have displacement sums that increase by steps of 1 from a negative to a positive number. So one of them brings the running sum back to [−½,½]. Inside a block it moves by at most |B| ≤ K₀. I checked the end cases p = 0 and p = L.
*(M3).* H_B and W are intervals of integers that both contain ⌊λ⌋ and ⌈λ⌉. In each of the cases H_B ⊃ W, H_B ⊂ W, overlap to one side, H_B∩W has more than |B| elements. Correct, also for blocks with long gaps inside.

**(2) Uniformity in the positions.** See c_λ above. Distance exactly 1 to a lattice frequency is impossible for λ ∉ ℤ. For λ = n+10^{−9} and λ = n+1−10^{−9} the computed constants are C₁ = 2.00, sup|Ψ| = 2.00 (Section 3).

**(3) Use of (M2).** Only through Abel's inequality in Lemma 2.1(ii). It is needed: with m = ⌊·⌋ on long stretches of density < 1 the partial sums grow, and the computed C₁ grows too (7.8, 14.4, 20.5 for three scales).

**(4) The free element σ.** Needed for the decay (1+(y−λ)²)^{−1}; see above. Short blocks always provide it.

**(5) Numerical attack.** Section 3. No counterexample.
*Comparison with L².* Lemma 2.1 implies more than is stated: a_λ = ∫_I fΨ_λ for λ ∈ S gives ‖a|_S‖₂ ≤ C₂‖f‖, and then ‖a|_R‖₂ ≤ (1+√2C₂)‖f‖. So sets as in Theorem 13 satisfy the lower L² bound on the interval of length 1 *itself*, with a constant that depends on K₁, K₂, K₃. This does not contradict the known failure at the critical length: the sets of Ingham's example have two long runs in cosets that differ by about ½, so one of the runs is a block of S of unbounded length. The computed eigenvalues agree: uniform in N for the sets of Corollary 14, and decreasing in L for a block of L points of ½+ℤ between two integer runs.

**(6) Consistency with the paper** (`paper/mps-inequality`, version 3; it has no Remark 9.8, the last item of Section 9 is Question 9.6; I compared with all of Section 9 and with Remarks 6.8, 7.8, 7.10).
- *Question 9.6* (Littlewood's case): Corollary 14 gives c(K₀)log N for these sets, which is weaker than Theorem A of the first report. No conflict.
- *Question 9.1:* the bound 1/(260.1k) for k runs is not improved in general, but for runs of one coset separated by short defects the constant no longer depends on k. "At a bounded cost per junction" describes the method of the paper, not a lower bound for the cost.
- *Question 9.2* (dyadic chains, cosets alternating): not covered, since the runs outside any fixed coset are long. It stays the simplest open case.
- *Question 9.4(a):* answered for sets whose runs in one of the two cosets have bounded length. The sentence "sets with long runs and many junctions are covered by neither" is outdated for them.
- *Theorem 4.3 and Remark 7.10:* no conflict (one concerns windows, the other is a heuristic in the same direction).

## 3. Numerical evidence (own programs; nothing here is used in a proof)

`dual_A4.py` computes Ψ_λ from a linear system instead of the product formula (they agree up to rounding), verifies (M1)–(M3) for the rule of Section 3, and evaluates all pairings exactly from Fourier coefficients. Five phase patterns, ε = 0.05.

| Sets | Result |
|---|---|
| one exception between two runs, f = 10^{−9}, 0.1, 0.5, 0.9, 1−10^{−9} | C₁ ≤ 2.0; largest relative error 0.10 (allowed ½) |
| the same with f = ½ and runs of length 15 to 1000 (N = 61 to 4001) | C₁ = 1.00 for all; the uncorrected leakage r\|t\| grows like a logarithm (2.5, 3.7, 5.0, 6.2), the corrected error stays ≤ 0.104 |
| periodic exceptions, run lengths 1, 3, 10, 40 | C₁ ≤ 2.0; errors ≤ 0.10 |
| random runs, blocks of 2, 4, 8 with random fractional parts | C₁ = 3.6, 5.7, 9.6; errors ≤ 0.10 |
| runs 2^i, blocks of 1, 4, 16 at each dyadic scale | errors ≤ 0.10; for K₀ = 16 the constants are larger (C₁ = 37), as expected |
| Theorem 13 beyond short blocks: long stretches of density < 1 between long runs, three scales (`thm13_general.py`) | K₂ ≤ 2.6, C₁ ≤ 6.8, no growth with the scale; errors ≤ 0.10 |

In all cases the quotients for (2.5) are ≤ 0.54 and for (2.6) ≤ 0.004.

`ratio_gram_A4.py`. (a) Smallest ratios ∫_I|f|/Σ|a_j|/j found by minimization, N ≈ 130: integers 0.462; one exception in the middle 0.463; at rank 8 0.447; periodic exceptions 0.431; one exception per dyadic run 0.437; two long blocks with shift ½ (not covered) 0.448. The values decrease slowly in all families, also for the integers. (b) Smallest eigenvalue of the Gram matrix on I: 0.565 (one exception, runs up to 400), 0.985 (f = 0.01), 0.574 and 0.565 (periodic), 0.426 (blocks of 3), 0.566 (random), stable as N grows. (c) A block of L points of ½+ℤ between two integer runs of length 300: 0.566, 0.390, 0.271, 0.210, 0.200 for L = 1, 4, 16, 64, 256.

The constructor's two programs were rerun; all numbers in Sections 4 and 5 of the report are reproduced. (For blocks of 16 my first run gave a Bessel constant 4.6 instead of 1.5. The reason is a defect block at the very end of Λ, where σ can be far from optimal; with a run behind it the value is 1.54.)

## 4. Small remarks on the text

"At most one integer n₀ ∈ P has |y−n₀| < ½", "at most 4K₁+3 elements", C₃ = 9, "≤ 5C₁": all correct with room. The examples after Corollary 15 are correct. Section 4 of the audited report is marked as heuristic; its growth rates agree with the table (factor 4^{|f−1/2|} for each factor 4 in L; additive for f = ½).

## 5. Optional additions (not required)

- **O1.** Credit for (M2): conditions on averaged displacements from the integers are those of Avdonin's theorem on Riesz bases (S. A. Avdonin, Vestnik Leningrad. Univ. 13 (1974), 5–12; English transl. Vestnik Leningrad Univ. Math. 7 (1979), 203–211). That is L² theory; the report names Avdonin without a reference.
- **O2.** The L² consequence in point (5) above, as a consistency check for the reader.
- **O3.** Theorem 13 is not restricted to short blocks. If S has long stretches of density < 1, a map m with (M1)–(M3) exists in all my tests. A general statement that contains Corollaries 10 and 14 seems possible; it is not proved.

## 6. Novelty

Searches on 22 December 2026 (three web searches with formulations of Corollary 14 and of the product (2.3), and one for the data of Avdonin's paper, besides those of the previous audit; not a complete search): no L¹ inequality of this type at the critical length for sets with unboundedly many non-integer gaps, apart from the project's own results. The dual function of the lattice part is that of McGehee, Pigno and Smith in Nazarov's form; products like (2.3) are classical in the theory of exponential Riesz bases (Kadec, Avdonin, Pavlov). New as far as I can tell: that such functions, which vanish at the end points and on the lattice part, cancel the leakage of the lattice dual onto the other frequencies, and with it Theorem 13 and Corollary 14.

## 7. Wording I accept for the sheet

> **Theorem C.** For every integer K ≥ 0 there is c(K) > 0 with the following property. Let λ_1 < … < λ_N be real, λ_{j+1}−λ_j ≥ 1, and suppose that for some θ ∈ ℝ among any K+1 consecutive λ_j at least one lies in θ+ℤ. Then ∫_{−1/2}^{1/2}|Σa_je^{2πiλ_jt}|dt ≥ c(K)Σ|a_j|/j for all a_1, …, a_N ∈ ℂ.
> The constant does not depend on N, θ, the number and the lengths of the runs in θ+ℤ, or the positions of the other frequencies. K = 0 is the theorem of McGehee, Pigno and Smith. Together with (B1): a negative answer to the question needs sets that contain, for every M and δ > 0, M consecutive gaps < 1+δ, and, for every K and every θ, K consecutive elements outside θ+ℤ.

Do not write that Question 9.4(a) is answered; write "for sets whose runs in one of the two cosets have bounded length".

Final version: 22 December 2026, 03:53 PT.
