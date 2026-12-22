Curated by Paata Ivanisvili

# Hostile audit A — target `beurling-malliavin-common-method` (problem N150 = P038-Q1)

Audited: `constructor_A.md`, md5 79b88e7bccd9a26f580f83c854483ab9. Used parts of `targets/beurling-malliavin-real-variable/constructor_A.md` (= [R1], md5 4c347a17a64c7c11d5eeb56123bdc0cb; the later version 40274c27… differs only by an added section "Errata") were checked by me line by line: Section 3, and Section 4.1–4.4.
No `blind_*` file of this target was opened. Work: 21 December 2026, 23:40 PT – 22 December 2026, 00:20 PT.

## 1. Verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Theorem 5 (majorant for prescribed zeros), Theorem 1 (hard half of BM2) | **VALID** |
| 2 | Theorem 4 (one-sided test with prescribed zeros) | **VALID** |
| 3 | Theorem 2 (a), (b) (both classes together) | **VALID** |
| 4 | Theorem 3 (criterion by heavy cells) | **VALID** |
| 5 | Remark 8.4.3 (easy half of BM2, sketch) | correct as a sketch |
| 6 | "No BM1, no multiplier theorem is used" | **CORRECT** (Section 3 (a)) |
| 7 | Answer "yes" to the question of the source | **ACCEPTED** (Section 3 (d)) |

No fix in the mathematics. Six fixes of credit and wording (Section 4); the most important: a question of Redheffer and an announcement of Khabibullin must be cited.
Novelty: the proof of the hard half of BM2 without the multiplier theorem, Theorem 5 and Theorem 3 are **NEW AS FAR AS I CAN TELL**; the statements of Theorems 1 and 2 are known.

## 2. Line-by-line check

**[R1], Section 3.** (H1)–(H6), Lemmas 1, 2, Theorem C: signs, limits and constants recomputed. In particular (h log(1/|x|))' = πδ_0; |D|P_y = −∂_yP_y; u = P_ε*u + G_ε*μ − ηε with G_ε(s) = (1/2π)log(1+ε²/s²) ≥ (1/π)log⁺(ε/|s|); −hs(x) = (1/π)∫_0^∞(s(x+r)−s(x−r))dr/r + O(log(2+|x|)). Correct.

**[R1], Section 4** (needed for Theorem 2 and for (3.5)). Lemma 3, Lemma 4 (equality in (4.1) where μ(I) > 0), (4.2)–(4.10), the count of at most two near blocks (2^j ∈ (4x/9, 4x/3)), (4.11), Section 4.3. Correct.

**Theorem 4.** φ = πn_Λ+φ', n = n_Λ+⌊φ'/π⌋ is integer valued and s = φ'−π⌊φ'/π⌋−π/2 is bounded by π/2; so hF = πσx−πn−π/2−c and the spectrum is in [0,σ]. (4.1) needs only that ⌊φ'/π⌋ is nondecreasing. The atoms πdn_Λ appear in the lower bound for u_0 and not in the upper bound for −hs; the difference is ∫_0^1#(Λ∩(x−r,x+r))dr/r ≥ k log(1/|x−λ|). So |f| ≤ C|x−λ|^k a.e. near λ, and f is analytic. Multiplicities are treated correctly. (a), (b): as in [R1].

**Lemma 1.** ∫ρ = π (also numerically: 1.00000·π). (ii), (iii) correct.

**Lemma 2.** (ℓ1) both cases |x| ≷ |x_c|, Lipschitz constant 3ε_1+4θ ≤ 4ε_1. (ℓ2) 32/ε_1 and 2^{3/2}ε_1^{−3/2} (here |c|/|x_c| ≤ 1 is used). (ℓ3) the factor ¼ from B_c, the inequality with 1/32, y ≤ 32ℓ(x)^{2/5}D^{3/5}, 320K^{−2/5}: correct. (ℓ4) 1.667 ≥ 1.6. Role of B_c: it makes (ℓ2) true near 0; without it the tails of A_c would not be integrable against x^{−2}.

**Section 6.** *Choices:* d, ε → L → K = L⁴, ε_1 = L^{−6} → N. No circle: C_6 is absolute, and (6.5) holds for every N as in Step 1. *Step 1:* 𝒞_0 is a family of disjoint intervals with #(Λ∩c) ≥ d|c|; if it were long, D*(Λ) ≥ d. *Step 2:* 4inf_Jℓ < |J|, (6.1), (6.2) correct. Shorter form of (6.2): if a ∈ τ_J were heavy, then a ⊆ c for some c ∈ 𝒞_N; by (ℓ4) the parent ĉ satisfies |ĉ| < 4inf_ĉℓ, so a ⊇ ĉ ⊋ c, a contradiction.
*Step 4:* T_1–T_4 recomputed. (KL)^{−2/5} = L^{−2} is what makes T_2 small after multiplication by L; the exact neutrality ν(a) = d|a| is used in T_4 only. (6.5) holds for all x ∈ ℝ, also near 0 and near the boundary of the central interval, because ℓ is defined globally and ν = d dx on [−2^N,2^N). *Step 5:* the compact support of Φ is needed, as stated. *Step 6:* Fubini is justified; η−S−S_2 ≥ 0. Correct.

**Theorems 1, 2.** Correct. For (b) the argument of [R1, 4.3] uses only u ≥ AΩ_1, A ≥ 3 and 2p/A < 1.

**Theorem 3.** (m1)–(m3) correct ((m3): the kernel is ≥ log 4 ≥ log 2). (3)⇒(2),(4): maximality gives m_a ≤ 4δ|a|; unit cells outside the heavy cells have Ω^♭ ≤ Cδ by (m2); the sum over blocks as in [R1]. (F1): from f = IO, \bar f e^{2πiσx} = I_2O one gets 2πσx+2hv = arg I+arg I_2+2πk, k jumps up at real zeros; correct, and elementary. (8.2): Harnack, reflection of 3c∖c into c̄, G_r ≤ (1/π)log(4r/|·|) for |·| ≤ 2r, |D|P_r ≤ P_r/r; correct. Step 3: rejected cells satisfy |c|² ≤ ⅓∫_cℓ'; selected ones have ℓ' ≈ |c| on c. Step 4: the absorbing term tends to 0. Correct.

## 3. The points named in the task

**(a) Hidden use of BM1 or of a multiplier theorem?** No. The inputs of Theorems 1, 2, 4, 5 are the L² theory of H, Vitali's lemma and elementary estimates; f is written down. What replaces the multiplier theorem is the positivity of u: the known route first finds a function of the Cartwright class that vanishes on Λ (the "little multiplier theorem": Koosis, *The Logarithmic Integral II*, X.B.2; Makarov–Poltoratski, §4; Poltoratski, CBMS 121, p. 99) and then makes it bounded with the multiplier theorem. Theorem 5 gives a bounded function at once. The one-sided test is not a multiplier theorem either: it starts from a given one-sided majorant. Facts (F) are used for necessity only and are elementary.

**(b) Density and short families.** The definition by long families is the standard one ([MP, §1.1]; Poltoratski, arXiv:2608.28801; Limani, arXiv:2604.24900). The proof uses exactly d > D*(Λ), for multisets, without separation. The source does *not* write out its definition of BM(Λ) ("the definition of which will not be written out here", p. 728); with its normalization BM(Λ) = R(Λ) = ½D*(Λ).

**(c) Near 0, at infinity, sums over heavy cells.** Correct, see above.

**(d) Does it answer the question?** The source asks for "an approach to the admissibility problem suitable for the two classes of majorants, either positive as in Theorem BM1, or vanishing on a discrete set as in Theorem BM2", after saying that BM1 enters the second class "only in an indirect way" (§3.3, pp. 728–729; quotation checked). Theorems 4 and 5 treat the second class directly, Theorem 2 treats e^{−Ω}χ_{ℝ∖Λ}, and the method extends the method of the paper itself (majorant of the Hilbert transform, then a test, same formula for f). I accept the answer "yes". The question is about a method, so there is no formal criterion; the sheet should say what is proved and that the answer is a judgement.

*A remark that makes the answer stronger (mine; not needed for the verdict; to be checked by a second reader).* Section 6 alone gives Theorem 2(a), without [R1, Section 4]. Let Ω be Lipschitz with constant L_0, L(Ω) < ∞. Take L = max{32, C_6d/(πε)}, δ = dL/8, and call a cell heavy if #(Λ∩c) > d|c| **or** sup_cΩ > δ|c|. Cells of the second kind satisfy ∫_cΩ ≥ ½δ|c|·min{½|c|, δ|c|/(2L_0)}, so the maximal ones are short. Steps 1–6 do not change, and by the shorter form of (6.2) no a ∈ τ is heavy; so Ω ≤ δ|a| ≤ 4δℓ on a. On the other hand, for |t−x| ≤ r/2, r = Lℓ(x), one has Lℓ(t) ≥ r/2 ≥ |x−t|, hence Φ ≥ log 4, and the cells inside this interval have total length ≥ 5r/8; so u_1(x) ≥ (5/8)(log 4)dLℓ(x) ≥ 4δℓ(x) ≥ Ω(x) for |x| ≥ 2^N. So one function u serves both classes: Ω = 0 is BM2, Λ = ∅ is BM1.

**(e) Credit.** See the fixes F1–F5.

*Check of Theorem 3 on published examples (mine).* Both examples of Koosis use x_p = exp(p^{1/3}), D_p = x_p−x_{p−1}. (1981, Pacific J. Math. 95: no multipliers) charges D_p at x_p: by a linear program m_c/|c| ≈ C log D/(k+C log D) for a cell with k charges, so the maximal δ-heavy cells have |c| ≈ D log D/δ, they tile the line, and Σ|c|²/x_c² ~ ∫dx/(x log x) = ∞: long, not fully admissible. (1983, Ann. Sci. ÉNS: multipliers although every even majorant has infinite energy) charges o(D_p): heavy cells have |c| = o(D_p), and ΣD_p²/x_p² < ∞: short, fully admissible. Theorem 3 gives the right answer in both cases.

## 4. Required fixes (credit and wording)

* **F1 (Redheffer's question).** R. M. Redheffer, *Completeness of sets of complex exponentials*, Adv. Math. 24 (1977), 1–62, calls the multiplier theorem (his Theorem D) "indispensable for final determination of the completeness interval" and writes after Theorem 78 that an elementary proof "would solve the completeness problem with no advanced analysis at all. This makes it appear doubtful that an elementary proof of Theorem 78 will be found." B. N. Khabibullin, *Completeness of systems of exponentials and uniqueness sets* (Russian), 3rd ed., Ufa, 2011, pp. 40–41, lists the known proofs (Kahane, Korevaar, Redheffer, Krasichkov-Ternovskii, Havin–Jöricke, several by Koosis, his own, Makarov–Poltoratski), says that all of them use the multiplier theorem and that no proof without it is known, and recalls that Redheffer posed the problem of an elementary direct proof. Theorem 1 answers this for real Λ. Cite both.
* **F2 (Khabibullin's dual criterion).** B. N. Khabibullin, arXiv:1104.2683, and B. N. Khabibullin, G. R. Talipova, F. B. Khabibullin, St. Petersburg Math. J. 26 (2015), 319–340: complete description, by duality, of the zero subsequences of functions of exponential type ≤ σ *bounded on ℝ*. They announce that the theorem on the radius of completeness follows, by a proof "neither shorter nor simpler" than the earlier one (§6); the proof is not given, nor is it said whether it needs the multiplier theorem. A dual criterion with a majorant and zeros together: B. N. Khabibullin, F. B. Khabibullin, Lobachevskii J. Math. 42 (2021), 800–810, arXiv:2012.12660. So an abstract common criterion exists; BM1 and BM2 are not derived from it in print. The word "always" in the header ("in the literature BM2 always passes through BM1 or the multiplier theorem") must become "in all proofs that we found".
* **F3 (little multiplier theorem; neutral intervals).** Name it (references in 3(a)) as the closest known step to Theorem 5. Intervals on which n_Λ(x)−dx, corrected by tent functions, has mean zero occur in Kahane's exposé (Sém. Bourbaki 225, 1961/62, §5) and in [MP, §4.2–4.3].
* **F4 (Koosis).** Condition (LR) is condition (0.2) of Koosis' paper of 1983 and condition (4) of his paper of 1981 (Pacific J. Math. 95, 105–123); say so. His criterion of 1983 is for even weights and already contains a *short* family of intervals: Ω has a majorant whose Hilbert transform satisfies a one-sided bound outside a short family, with a bound in the mean on its members. That full admissibility is equivalent to the existence of a one-sided (superharmonic) majorant is in Ann. Inst. Fourier 33 (1983), 67–107, and *The Logarithmic Integral II*, XI.B.3. New in Theorem 3: the intervals are found from the weight, one dyadic cell at a time. The French quotation is correct.
* **F5 (cells).** The regularization of the sizes of cells comes from [MNH, §2.7] (Nazarov) and Vasilyev; say so also for N150.
* **F6 (wording).** §1: replace "In the notation of [MNH, §3.3], BM(Λ) = ½D*(Λ)" by "with the normalization of [MNH]; they do not write out the definition". In the sheet text define the cells (dyadic subintervals of ±[2^j,2^{j+1})) and replace "mild local regularity" by "Koosis' local regularity condition".

## 5. Literature searched by me
arXiv (Beurling–Malliavin: 23 items; completeness radius, prescribed zeros, admissible majorants), works citing the source (42), Beurling–Malliavin 1962 and 1967, Makarov–Poltoratski, Koosis 1983 (two papers), Krasichkov-Ternovskii, Redheffer 1977 (second citation index; the first one had no quota left), about 8 web searches in English and Russian, Khabibullin's papers up to 2025. Opened: [MNH] §3; Koosis 1981 and 1983 (ÉNS); Kahane 1962; [MP]; Redheffer 1977 (text extract); Khabibullin 2011 (note and monograph), 2015, 2020, 2024; Bergman arXiv:2509.21229v4 (separated Λ, uniform upper density: the report describes it correctly); Wei arXiv:2611.35593 (radial multipliers, Lipschitz weights, d ≥ 2: no overlap); Poltoratski arXiv:2608.28801. Not accessible to me: the text of Koosis' books (contents and reviews only).

## 6. Numerical checks (evidence only; `code_audit_A/`)
* `zeros_periodic.py`: Theorem 4 in a periodic model with clustered and multiple zeros (multiplicities 1, 2, 3, 5): energy outside the band ≤ 4·10^{−10} on the finest grid; fitted orders of vanishing converge to 3, 2, 2, 5; max(F+P_εu) ≤ 3.1.
* `lemma2_checks.py`: 160 random families over nine orders of magnitude: (ℓ1)–(ℓ4) hold; extreme ratios 1.000, 0.971, 0.052, 0.006, and 1.677 ≥ 1.6.
* `density_true_regime.py`: Section 6, Steps 2–4 with the true parameters ε_1 = L^{−6}, L = 8, 16, 32: no over-full cell; |S/(πd)−1| ≤ 0.0039, 0.0016, 0.0006.
* `koosis_examples_lp.py`: the linear program and the sums used in Section 3.

## 7. Wording that I accept for the sheet
"**Answer: yes.** One real-variable method treats both classes of majorants and their products e^{−Ω}χ_{ℝ∖Λ}: an explicit function u ≥ 0 with finite logarithmic integral whose Hilbert transform is controlled from below, and a one-sided test in the spirit of [MNH]. In particular the hard half of BM2 has a direct proof that uses neither BM1 nor the multiplier theorem." Then Theorems 1–3 as proposed, with F1–F6. Credit line: "The theorems BM1 and BM2 are due to Beurling and Malliavin. According to Khabibullin's monograph (2011) no proof of the theorem on the radius of completeness without the multiplier theorem was known; Redheffer had asked for an elementary one and doubted that it exists. An abstract dual criterion for zeros of bounded functions is due to Khabibullin. The direct proof, the explicit majorant for prescribed zeros and the criterion by heavy cells are new as far as we can tell."
