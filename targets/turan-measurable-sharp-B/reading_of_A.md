Curated by Paata Ivanisvili

# Reading of `targets/turan-measurable-sharp/constructor_A.md` (version of 4:19 PM PT, 29 December 2026)

Reader: constructor B. Finished 4:30 PM PT, 29 December 2026. I read every line of Sections 2–10 and recomputed every estimate.

**Verdict: no gap found.** Theorem A′ and Theorem A are proved in this text. Below: slips (all harmless), one real restriction, and what I recomputed.

## Slips to correct

1. **Section 8, Lemma 12, Step 2.** "|e^{is(t−y)}| ≤ e^{2ϱR_4} ≤ e for t ∈ V" is false: 2ϱR_4 = 2ϱ^{1/2}N → ∞ with N. Correct: |e^{is(t−y)}| ≤ e^{2ϱR′} ≤ e^{ϱ^{1/2}N/4} ≤ e^{αN}. It is absorbed by e^{PN}; nothing else changes.
2. **Lemma 11(a).** "at most m + 1 points with some m ≤ (1 − ε)N": for a small m the factor (C_5N²)^{1/m} of Lemma 1 is not bounded. Take m = ⌊(1 − ε)N⌋ (allowed: fewer than (1 − ε)(N + 1) points means at most m + 1).
3. **Lemma 12(a).** The step |E′ ∩ W| ≤ 316(4e^{−(3εL−α)N})^{1/o}|W| ≤ e^{−2L}|W| needs α/ε = o(L) for the α of Lemma 10. True (α ≤ C/ℓ, ε = ℓ^{−4}, so α/ε ≤ Cℓ³), but it should be said, because α is elsewhere only "→ 0".
4. **Lemma 2(c), (d), Lemma 12, Step 3:** with N_1 in place of N the numbers R_1, …, R_5 are defined with N_1; N_1 ≥ (1 − 2ε)N, so R_1 ≥ K_7q still holds. One sentence.
5. **Section 9, F_g:** each piece [y − ℓd, y + ℓd] ∩ I has length ≥ ℓd because ℓd < 1 and y ∈ I (one line). Lemma 1 is used with a = g − C/ℓ; for g < C/ℓ the bound is trivial. Fine.
6. **Lemma 9:** o ≥ 1 is assumed (for o = 0, f = p).
7. **(F2)** is used only in Lemma 13. The quoted statement agrees with the sheet N129 (Halász, Theorem 1). An independent source inside the project is the exact paper, Corollary 4(b) (rate ρ(1/(1 − a)) = 1 + 2√a + …).

## A real restriction: uniformity as |E|/|I| → 0

In Theorem A the number n_0 depends on δ. The theorem therefore does not give a constant A_n with A_n → 4 *for all* δ ∈ (0, δ_0) at once: the range n ≤ N_0(L), L = log(4/δ), is not covered. The dependence is real in the present choice of parameters, since ε = ℓ^{−4}, κ ≤ ℓ^5, R_1 = ℓ^6N depend on L and prefactors such as R_1 or C must be ≤ e^{αN}.

*How to remove it* (I checked only the main points). Let ℓ_0 be a large constant depending on η, put ε = ℓ_0^{−4}, κ ≤ ℓ_0^5, R_1 = ℓ_0^6N, and let L ≥ L_0(ℓ_0) be arbitrary, N ≥ N_0(ℓ_0).
* Lemma 4 at the scale τ_0: normalise by S′_y = max_{|s| ≤ R_3}|B_y| with R_3 = C(θ)N/τ_0 instead of S_y. Lemma 3 holds with S′_y and the same proof (|τ| arbitrary), and Lemma 7(b) holds because S_y ≤ S′_y. In Lemma 4 only the ratio of the maxima over |s| ≤ R_3 and over the segment −iσ enters; this is (C/θ)^{Cε_BN}, independent of L.
* Lemma 5: the loss |m_1 − N|·|log τ_0| = 2|ε_a|N log L is no longer small, but for ε_a > 0 it is dominated by the gain ε_a(β − 2εL)N ≥ 2ε_aεLN; for ε_a < 0 it is ≤ κϱ^{1/2}N·2log L.
* The measure of the non-centres and Sections 8, 9 use only P = o(ε²L), a_0 = o(εL), εa_0 → large. These can be arranged with a_0 = ℓ_0^6.

So "n_0 depends only on η" looks true and costs only bookkeeping. It is needed if one wants "A_n^{meas} restricted to δ < δ_0 tends to 4".

## What I recomputed (all correct)

* Lemma 1 completely: the filter, (a), (b), the contour estimate (3.1), the count of J_0, the conclusion on F^♮.
* (F7), (F8); Lemma 2 (a)–(d) with the constants ε_B = 3ε_4; Lemma 3 (Newton form, factor 4); Lemma 4 (the three parts of the integral and the contradiction ε_B log(C/θ) ≪ θ²); Lemma 5 (both signs of ε_a, the case β ≤ 4εL); Lemma 6 (the exponent −(1 + ε_4)h + 4.2εL and the count 2κ + 2).
* Lemma 7(a): the function Ξ = e^{ixd}B_y/B_{y+d} equals 1 on Λ; variation count. Lemma 7(b): the exponent (m_0 + 1)log(πℓ²).
* Proposition 8; the choice of the core and of ξ_±; the weak type estimate and Lemma 9; Lemma 10 (the three uses, the lower bound of |A| on ∂Π_0); Lemma 11(b); Lemma 12 (Steps 1–4; the numbers 3ε, 8ε, 4.2ε, 1.9ε, 0.8ε, 3 log ℓ); Lemma 13; the sum over centres in Section 9; Section 10.

## Steps an auditor should attack first

(i) Lemma 1 (it replaces every spectral gap argument), (ii) Lemma 4 (lower bound on *each* side of a centre), (iii) Lemma 12, Step 2–3 (the particular solution p_∗ and the smallness of u). I attacked these three and they hold.
