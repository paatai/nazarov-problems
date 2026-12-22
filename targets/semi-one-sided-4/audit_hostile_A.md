Curated by Paata Ivanisvili

# Hostile audit A — `targets/semi-one-sided-4/constructor_A.md` (problem N134)

Audited file: md5 `9f295a7d9064bc86d0a50e74396211c4` (the same at the start and at the end). Tuesday 22 December 2026, 04:39–05:11 PT. Also read: `blind_statements_A.md`, `MAIN_READY.txt` (both named in the task), `SKETCH.md`, the paper `paper/semi-one-sided` (version 3, md5 98609c2c…; "[SOS]"), the sheet N134, `targets/semi-one-sided*/`. The blind reconstruction was not opened before this report was saved.

## 0. Verdicts

| Claim | Statement | Proof | Verdict |
|---|---|---|---|
| Theorem 1 (product formula) | correct | complete | **VALID** |
| Theorem 2 (separated heads, no dependence on n) | correct | complete | **VALID** |
| Corollary 3 (θ-lacunary heads, \|F\| > R/(R+1); ⌊(3/2)^j⌋ for \|F\| > 4/5; Fibonacci) | correct | complete | **VALID** |
| Theorem 4 (no logarithm; far part = short intervals at lacunary distances) | correct | complete, given [SOS, Lemmas 2.1, 2.3, 2.6] | **VALID** |
| Corollary 5 (uniqueness on 𝕋) | correct | complete | **VALID**; the credits are missing (F1); the condition on the measure is not needed (Section 5) |
| Proposition 6 and Section 5 (obstruction) | correct; the heuristic parts are marked as such | complete | **VALID** |

Overall: **VALID WITH FIXES** F1–F4 (Section 3). No fix concerns a proof or a constant. N134 stays **partial**.

**Addition of the auditor (Section 5, Theorem U).** Corollary 5 holds for *every* set of positive measure, for every Hadamard lacunary Q. The proof is one page and uses the method of the report at a point z₀ near a density point of F instead of the origin. It is mine; it needs an independent check before it is used.

## 1. Line-by-line check

**2.1, 2.2.** log|Ω| = log(1/ρ)χ_F is bounded, Ω(0) = ρ^{−ν}. ‖δ‖² = ρ^{2ν}(νρ^{−2}+1−ν) ≤ ρ^{−2(1−ν)}, because ρ ≤ 1. For |z| ≤ ½ the Poisson kernel is at most 3; log|δ(z)| = log(1/ρ)(∫P_zχ_F−ν) ≥ −2(1−ν)log(1/ρ). Parseval on |z| = ½ gives S_0 ≤ 2^Lρ^{−2(1−ν)}. Correct for every ν ∈ (0,1).

**Lemma 2.3.** ∫h e(−Nx)u = Σ_{m≥0}û(m)ĥ(N−m), absolutely convergent since h, u ∈ L². Terms: m = 0 gives ĥ(N); 1 ≤ m ≤ L: û(m) = 0; L < m ≤ N: p = N−m satisfies 0 ≤ p < N−L, so û(m) = 0 or ĥ(p) = 0; m > N: ĥ(N−m) = 0. The case L = N is included. ∫|h|²|Ω|² ≤ 1+1. Correct.

**Theorem 1.** v_0 is the truncated series of 1/δ, so (δv_0)^(k) = 0 for 1 ≤ k ≤ L. W_i has the frequencies k_{i−1}+1, …, k_i, so δW_i does not touch positions ≤ k_{i−1}, and (δW_i)^(k_i) = −R_i. In R_i only δ_q with P_i < q ≤ k_i occur, because the frequencies of v_{i−1} are at most k_{i−1} (for i = 1: at most L = k_0). W_i ⊥ v_{i−1}. So ‖v_i‖² ≤ ‖v_{i−1}‖²P(k_i)²/P(P_i)². Correct; no constant is lost in a step.

**Theorem 2.** All κ are integers, so P_i ≥ κ_{i−r}. κ is non-decreasing over all indices s ≤ n (0, …, 0, L, k_1, …), g_s ≥ 1, g_s = 1 for s < 0, g_0 = P(L). The factor g_s occurs for s ≤ i ≤ s+r−1, that is, at most r times; Π_{s≤n}g_s = P(k_n). Correct, also for n = 0, n < r and L ≥ 1 (then the exponent is ν−(r+2)(1−ν)).

**Corollary 3.** For i > r the index i−r is at least 1, and k_{i−1} ≥ θ^{r−1}k_{i−r} uses only steps between head distances. For ⌊(3/2)^j⌋: (11/16)(3/2)^{i−4} ≥ 33/32 > 1 for i ≥ 5, so r = 4; r = 3 fails at i = 5. Fibonacci: r = 3. In 3000 random θ-lacunary integer sequences the least r was at most R(θ), with equality in 2850 cases, so R(θ) is the right number for this method.

**Corollary 5.** Step 1: f−g_J has no frequency below −q_J, on F it equals −g_J, and the bound of Corollary 3 does not depend on J; this is where independence of n is needed. If Q is finite or empty the choice N = max(Q ∪ {1}) works. Step 2: q_{i+1}−q_j ≥ θ(q_i−q_j). Step 3: standard. Correct.

**Theorem 4.**
- *Reduction.* I derived [SOS, Lemmas 2.2 and 2.6] again: the weight x·Σ_{x/2<m<x}m^{−2} ≤ 2, 𝔼‖g‖² ≤ 2.375, 𝔼X ≤ 4δ, Markov's inequality with u = u_3 = ¼, ∫_F|h|² ≤ (5/3)δ, |f̂_E(0)| ≤ 2(9.6a)^{1/2}|B̂(L)|. The lemma allows a near window and a far part of finite measure at the same time. All its hypotheses are satisfied by g, E_k, a′ = (r+3)a_k ≥ |E_k|, Λ′, Σ^far_T and δ_k (positive because of ε_k; the truncation at −T makes the measure finite).
- *Step 1.* t_i ≥ θ(t_{i−1}+ℓ_{i−1})−(θ−1)|λ| for both signs of λ; θ−θ′ = (θ−1)/2 absorbs the shift if t_{i−1}+ℓ_{i−1} ≥ 2|λ|, and the remaining case i = i_0 is treated. Λ′ ≤ θ′W+1, t_{i_0} ≥ θ′Λ′, and (c) hold; for (c) one needs ξ+λ < −W+λ ≤ −Λ_k, which is true.
- *Step 3.* |J_i| ≤ 1/(8a′) < 1/(4a′) ≤ ω: at most one lattice point in each interval. k_1 ≥ L+1 by the definition of ℳ, and k_1 ≥ θ′L/2 by (b). The case i = r of the separation condition needs (θ′−1)θ′^{r−1} > 2 and r ≥ 2; both are in the definition of r. N = D ≥ L ≥ 1 for large k, as Setting (S) requires.
- *Step 4.* ν−(r+2)(1−ν) = 1−(r+3)(1−ν) = ½, ρ^{1/2} = ((5/3)δ_k)^{1/4}, L ≤ 4(r+3)a_k(θ′Λ_k+θ′|λ|+1). So C/4 > 4(r+3)θ′log 2 is what is needed. Correct.
- The theorem needs no bound for the number of intervals or for |Σ_k|. It is consistent with the Gaussian threshold (C* ≥ 16·5·log 2 > π).

**Proposition 6.** The identities for c·δ, the duality in ℓ² and the non-vanishing of the denominators (deg c ≤ s−1 ≤ A+s−κ−1, because A ≥ κ) are correct. In 400 random cases the least norm never exceeded the bound, and the bound was attained up to 10⁻⁴; so "exact" in the title is justified.

## 2. What I tried to break

- *Degenerate cases:* ρ = 1 (then δ = 1); n = 0; L = N; k_1 = L+1 (P_1 = 0); intervals that are points, touch each other, contain 0, or lie partly or completely in the window; i_0 = 1 and i_0 = ∞; infinitely many intervals; both signs of λ.
- *Primal extremal problem* (`primal_extremal.py`, own code): max |ĥ(N)| under both quadratic constraints and the head condition, computed by Lagrange duality from the Gram matrix, for 13 heads (also with near blocks L = 1, 2, 3), four sizes of |𝕋∖F|, log(1/ρ) ≤ 5, sets F that are random, arcs, or resonant with the head. 468 cases, no violation of any inequality in Theorems 1 and 2. The test is sharp: the maximum reaches 0.98–0.99 of √2ρ^ν·(least norm of a certificate). The largest ratio of the maximum to the bound of Theorem 2 is 0.83 in these cases and 0.82 after a local search over F at log(1/ρ) = 2 and 5.
- *Combinatorics of Theorem 4* (`check_misc.py`, rational arithmetic): 3481 random spectral sets with a far part and 15 604 lattice points; (a), (b), (c), k_1 ≥ θ′L/2 and the hypothesis of Theorem 2 hold always. (My first version of this test counted lattice points with |m| ≤ L as head terms and "failed"; by Lemma 2.6 they belong to the near block.)
- *Is the hypothesis |F| > R/(R+1) in Corollary 3 needed?* It comes from the method. I have no example which shows that it is needed.

## 3. Required fixes

**F1 (credit; `constructor_A.md` §7, sheet).** Corollary 5 is a statement on pseudocontinuation: f = h̃+g, h̃ ∈ H², g = Σf̂(−q_j)z^{−q_j}, and f = 0 on F says that h̃ continues −g through F. This literature is not mentioned. What it contains (I read the texts, except where noted):
  - R. G. Douglas, H. S. Shapiro, A. L. Shields, Ann. Inst. Fourier 20 (1970), no. 1, 37–76, Theorems 2.5.1 and 2.5.5: a Hadamard lacunary function in H² that is not a polynomial has no pseudocontinuation of bounded characteristic (equality a.e. on 𝕋). For Q = {2^k} by the rotation f(z)−f(λ_kz).
  - B. Jöricke, Zap. Nauchn. Sem. LOMI 126 (1983), 88–96; J. Soviet Math. 27 (1984), 2481–2486, Theorem 1 (read: abstract, hypotheses and definitions; the proof was not accessible): **sets of positive measure**, for spectra with n_{k+1} = α_kn_k, α_k ≥ 2 integers, by rotations. This contains the uniqueness statement for such Q, with no condition on the measure.
  - J. M. Anderson, J. Clunie, Complex Variables Theory Appl. 3 (1984), 33–44, Theorem 3 (read in the zbMATH review): f ∈ L¹ with a negative spectrum of density zero that vanishes on an *interval* is 0.
  - V. Havin, B. Jöricke, The Uncertainty Principle in Harmonic Analysis (1994), Part One, Chapter 1: ℤ₊ ∪ {−n^k} (read as quoted in K. Dyakonov, Integral Equations Operator Theory 95 (2023), no. 2, Paper No. 14).
  - E. Abakumov, Michigan Math. J. 42 (1995), 277–299 (finite unions of lacunary sequences) and A. B. Aleksandrov, J. Math. Sci. 92 (1998), 3550–3559 (Λ(1)-sets), both for equality a.e. on 𝕋. In the second paper he writes that it is not clear whether the arithmetic method (rotations) can be applied to irregular Hadamard sequences; in Algebra i Analiz 9 (1997), no. 1, 3–31, he leaves open whether every Hadamard sequence has the property without the assumption of bounded characteristic, again for the whole circle or an arc.

  For general Hadamard lacunary Q and sets of positive measure I found nothing, also not among the works that cite these papers (OpenAlex, 22 December 2026). So Corollary 5 stays "new as far as we can tell", with these credits.

**F2 (credit; sheet item (7), paper).** The rotation that removes the far terms is attributed on the sheet and in [SOS, §1.7] to Kozma and Olevskii (2013) only. It is in Douglas–Shapiro–Shields (1970, Theorem 2.5.1) and in Jöricke (1983), there exactly for divisibility chains and sets of positive measure. The quantitative form in [SOS, Theorem G] is not affected.

**F3 (wording; proposed sheet text).** "… any number of intervals … whose distances from 0 grow at least like θ^i" is a weaker hypothesis than the one in Theorem 4 (it would allow several intervals per scale, which is the open case), so the sentence claims more than is proved. Write: intervals [−t_i−ℓ_i, −t_i] with 0 ≤ ℓ_i ≤ c/a_k and t_{i+1} ≥ θ(t_i+ℓ_i).

**F4 (bibliography).** Saucedo–Tikhonov: J. Geom. Anal. 36 (2026), no. 9, Paper No. 308. R. Cheng, M. Pourahmadi: Statist. Probab. Lett. 33 (1997), no. 4, 341–346. The other entries agree with the publishers' records. (I did not read the four papers on prediction with missing observations; they are cited for a standard fact.) Cosmetic: the header of `code_A/check_tel.py` says 400 bits, the program uses 1600.

## 4. Novelty

- *Against the project:* the dual certificate and the Gram formula were known (`targets/semi-one-sided`, constructor B §6.4, constructor A §8), and iterated corrections had been tried without success. New is the restriction of each correction to the gap (k_{i−1}, k_i], which makes the costs telescope. Theorem 2 settles the example ⌊(3/2)^j⌋ of [SOS, Section 11] for |F| > 4/5; for ½ ≤ |F| ≤ 4/5 it is still open. Theorem 4 is a new case of Problem Q: [SOS, Theorems C, D] need a bounded number of scales; here the number of scales and of head terms is unlimited, but there is at most one short interval per scale. It is not contained in [SOS, Remark 10.3]: for many head terms no fixed m divides none of the distances.
- *Against the literature:* no bound for prediction with sparse missing observations and no improvement of Nazarov's Theorem 2.4 was found (searches of 22 December 2026: prediction with missing values, Turán-type lemmas for H², gap series and pseudocontinuation, Privalov spectra, punctured Hardy spaces, Logvinenko–Sereda with lacunary spectra). A. Olevskii and A. Ulanovskii (Israel J. Math. 246 (2021), 335–351, arXiv:1912.10665) ask how many frequencies can be removed in the Szegő–Kolmogorov theorem; they show that very sparse sets which contain arbitrarily long intervals cannot always be removed, if the logarithmic integral of the weight diverges because of a set of positive measure. In this language Corollary 5 says that lacunary sets can be removed for weights that vanish on a set F as in the corollary.
- Verdict: Theorems 1, 2, 4 and Corollary 3 **new as far as I can tell**; Corollary 5 new as far as I can tell for Q that are not divisibility chains and sets that contain no interval. The technique is elementary.

## 5. Addition of the auditor: every set of positive measure

For L² functions this extends Jöricke's theorem from divisibility chains to all Hadamard lacunary Q, and the theorem of Douglas, Shapiro and Shields from the circle to sets of positive measure. New as far as I can tell (same searches).

**Theorem U.** Let θ > 1, Q = {q_1 < q_2 < …} ⊂ ℕ, q_{j+1} ≥ θq_j. Let f ∈ L²(𝕋), f̂(−m) = 0 for every m ≥ 1 with m ∉ Q, and f = 0 on a set F with |F| > 0. Then f = 0 a.e.

*Idea.* In Corollary 5 the loss is a power of ρ^{−(1−ν)}, where 1−ν is the harmonic measure of 𝕋∖F at the origin. At a point z₀ near a density point of F this harmonic measure is small. The price is that the growth of the Taylor coefficients is under control only from the position ≈ ε·log(1/ρ)/(1−|z₀|) on. So one treats only high frequencies and shows that the f̂(−q_j) decay exponentially; then f is analytic in an annulus.

**Proof.** We may assume ‖f‖ ≤ 1, Q infinite and |F| < 1. Put c = (θ−1)·min(1, θ−1) and r = min{r ≥ 1 : (θ−1)θ^{r−1} ≥ 3}. For z₀ ∈ 𝔻 let P_{z₀} be the Poisson kernel, s = |z₀|, ε = ∫_{𝕋∖F}P_{z₀} and α = ½(1−s²)^{1/2}. By Fatou's theorem ε → 0 if z₀ → ζ along the radius, for almost every ζ ∈ F. We fix z₀ ≠ 0 with 0 < ε ≤ min{1/(2(r+1)), c/2}. The letter C denotes constants that depend only on θ, s, ε.

*Step 1 (the weight).* Let 0 < ρ ≤ 1 and let Ω be outer, |Ω| = ρ^{−1} on F, |Ω| = 1 on 𝕋∖F. Then |Ω(z₀)| = ρ^{−(1−ε)}. Let d_q = Ω̂(q)/Ω(z₀) for q ≥ 0 and A(x) = (Σ_{0≤q≤x}|d_q|²)^{1/2}. Since ‖Ω‖ ≤ ρ^{−1}, A(x) ≤ A(∞) ≤ ρ^{−ε}. Moreover

  (1) A(x) ≥ α whenever s^xρ^{−ε} ≤ α.

Indeed 1 = Σ_qd_qz₀^q ≤ (1−s²)^{−1/2}(A(x)+s^xA(∞)), by the Cauchy–Schwarz inequality for q ≤ x and for q > x; so A(x) ≥ 2α−s^xρ^{−ε}.

*Step 2 (the dual function).* Let 1 ≤ k_1 < … < k_J be integers, k_0 = 0, P_i = k_i−k_{i−1}−1. We construct v ∈ L²(𝕋) such that u = Ωv satisfies

  (2) û(−n) = z₀^n for all n ≥ 0,  û(k_i) = 0 for 1 ≤ i ≤ J,

  (3) ‖v‖ ≤ ρ^{1−ε}(1−s²)^{−1/2}·Π_{i=1}^J(A(2k_i)+s^{k_i}ρ^{−ε})/A(P_i).

Let K(z) = Σ_{n≥0}z₀^nz^{−n} = z/(z−z₀) on 𝕋 and v_0 = K/Ω(z₀), so ‖v_0‖ = ρ^{1−ε}(1−s²)^{−1/2}. As Ωv_0 = K+z(Ω−Ω(z₀))/((z−z₀)Ω(z₀)) and the last term has only frequencies ≥ 1, (2) holds for −n ≤ 0. Given v_{i−1} with frequencies ≤ k_{i−1}, let R_i = Σ_{m≤k_{i−1}}v̂_{i−1}(m)d_{k_i−m} (so (Ωv_{i−1})^(k_i) = Ω(z₀)R_i) and

  W_i = −(R_i/A(P_i)²)·Σ_{p=0}^{P_i}conj(d_p)z^{k_i−p},  v_i = v_{i−1}+W_i.

W_i has the frequencies k_{i−1}+1, …, k_i, which are ≥ 1. So ΩW_i does not change the coefficients of Ωv_{i−1} at positions ≤ k_{i−1}, and (Ωv_i)^(k_i) = Ω(z₀)(R_i−R_i) = 0. Hence v = v_J satisfies (2). For the norm split the sum R_i at m = −k_i. For −k_i ≤ m ≤ k_{i−1} the index k_i−m lies in [P_i+1, 2k_i]; so this part is at most ‖v_{i−1}‖(A(2k_i)²−A(P_i)²)^{1/2}. For m < −k_i we have v̂_{i−1}(m) = z₀^{|m|}/Ω(z₀), and this part is at most ‖v_0‖s^{k_i}A(∞) ≤ ‖v_{i−1}‖s^{k_i}ρ^{−ε} (note ‖v_{i−1}‖ ≥ ‖v_0‖, because the W_j are orthogonal to each other and to v_0). As ‖W_i‖ = |R_i|/A(P_i) and W_i ⊥ v_{i−1},

  ‖v_i‖²/‖v_{i−1}‖² ≤ 1+[(A(2k_i)²−A(P_i)²)^{1/2}+s^{k_i}ρ^{−ε}]²/A(P_i)² ≤ (A(2k_i)+s^{k_i}ρ^{−ε})²/A(P_i)².

*Step 3 (high frequencies).* For l ≥ 1 let B_l(z) = Σ_{m≥0}f̂(m−q_l)z^m ∈ H². **Claim: |B_l(z₀)| ≤ Cs^{q_l} for all l ≥ l_0.** Let k_i = q_{l+i}−q_l, i ≥ 1; then k_{i+1} ≥ θk_i and k_1 ≥ (θ−1)q_l. Define ρ = ρ_l by s^{cq_l−1}ρ^{−ε} = α; for large l this gives ρ_l ∈ (0,1). Choose J with Σ_{i>J}|f̂(−q_{l+i})|² ≤ ρ², and let h = z^{q_l}f−Σ_{i>J}f̂(−q_{l+i})z^{−k_i}. The spectrum of h lies in {−k_1, …, −k_J} ∪ ℤ_{≥0}, its part with frequencies ≥ 0 is B_l, ‖h‖ ≤ 1, and ∫_F|h|² ≤ ρ², because f = 0 on F. So ∫|h|²|Ω|² ≤ 2, and with v, u from Step 2

  |B_l(z₀)| = |Σ_nĥ(n)û(−n)| = |∫_𝕋hΩv| ≤ √2‖v‖.

We estimate (3). First, P_i ≥ cq_l−1 for all i: P_1 = k_1−1, and P_i ≥ (θ−1)k_{i−1}−1 ≥ (θ−1)²q_l−1 for i ≥ 2. By (1) and the choice of ρ, A(P_i) ≥ α. Since k_i ≥ k_1+i−1 ≥ cq_l−1+i, we have s^{k_i}ρ^{−ε} ≤ αs^i ≤ s^iA(2k_i), so these terms contribute a factor of at most Π_i(1+s^i) ≤ e^{s/(1−s)}. Next, for i > r, P_i ≥ (θ−1)θ^{r−1}k_{i−r}−1 ≥ 3k_{i−r}−1 ≥ 2k_{i−r}, so A(P_i) ≥ A(2k_{i−r}). Hence, with J′ = min(r, J),

  Π_{i≤J}A(2k_i)/A(P_i) ≤ α^{−J′}·Π_{J−J′<i≤J}A(2k_i) ≤ (ρ^{−ε}/α)^{r}.

(Here ρ^{−ε}/α ≥ A(∞)/α ≥ 1.) So |B_l(z₀)| ≤ Cρ^{1−ε−rε} ≤ Cρ^{1/2}. By the choice of ρ, ρ^{1/2} = (s^{cq_l−1}/α)^{1/(2ε)} ≤ Cs^{q_l}, since c/(2ε) ≥ 1.

*Step 4 (conclusion).* Let H_l(z) = z^{−q_l}B_l(z) = Σ_{n≥−q_l}f̂(n)z^n. By the claim |H_l(z₀)| ≤ C for l ≥ l_0. As H_l(z₀)−H_{l−1}(z₀) = f̂(−q_l)z₀^{−q_l}, we get |f̂(−q_l)| ≤ 2Cs^{q_l} for l > l_0. So g(z) = Σ_jf̂(−q_j)z^{−q_j} is analytic in |z| > s, and Φ(z) = Σ_{n≥0}f̂(n)z^n+g(z) is analytic in the annulus s < |z| < 1, with the boundary values f on 𝕋. They vanish on F, |F| > 0, so Φ = 0 by the Lusin–Privalov theorem. By the uniqueness of the Laurent expansion f̂(n) = 0 for all n. ∎

**Remarks.** (a) *Bounded characteristic.* The same proof gives: if Σ|a_j|² < ∞, k is meromorphic of bounded characteristic in 𝔻, and k+Σa_jz^{−q_j} = 0 a.e. on F, |F| > 0, then only finitely many a_j are ≠ 0. Changes: let k = κ/I with I inner and κ in the Smirnov class, choose z₀ with I(z₀) ≠ 0, let |Ω| = min(1, 1/|k|) on 𝕋∖F and use IΩ in place of Ω. Then κΩ ∈ H², |IΩ(z₀)| ≥ c(k, z₀)ρ^{−(1−ε)}, and ∫z^{q_l}k·IΩv = z₀^{q_l}k(z₀). At the end k = −g is meromorphic on the sphere, so g is rational, and a rational function with lacunary expansion at ∞ is a polynomial in 1/z. For F = 𝕋 this is Theorem 2.5.5 of Douglas, Shapiro and Shields. I checked this remark less carefully than Theorem U.
(b) The constants depend on F through z₀ (the scale at which F has a density close to 1). So Theorem U gives no uniform bound of the type (L*), and nothing for N134.
(c) It does not answer the question of Kozma and Olevskii, because there the part with positive frequencies is only a series that converges to a finite sum on F.

*Numerical test* (`uniqueness_any_measure.py`): the construction of Steps 1–3 for F of measure 0.28–0.33 (arcs, arcs with holes, with dust), θ = 2, 2.4, 3, which Corollary 5 does not cover; 12 cases, log(1/ρ_l) up to 221. (2) and (3) hold, with ‖v‖ ≥ 0.6·(bound); A(P_i) ≥ α; √2‖v‖s^{−q_l} is bounded (it decreases fast); the duality was also tested with random h by integration on a grid. Independently of the construction, `primal_theorem_U.py` computes the maximum of |B_l(z₀)| under the constraints of Step 3 from the Gram matrix of the exponentials (three cases with log(1/ρ) ≤ 14, frequencies up to 800): it is 0.65–0.75 of √2‖v‖, so the bound holds and is sharp up to a factor of about 1.5.

*Statement for a blind reconstruction (level 1):* the statement of Theorem U above.

## 6. Accepted wording for the sheet

```latex
\item[(8)] \emph{Lacunary heads} (fourth pass). For $\theta>1$ let $R(\theta)=\min\{r\ge1:(\theta-1)\theta^{r-1}>1\}$; so $R(\theta)=1$ for
$\theta>2$ and $R(\frac32)=3$. Let $h$, $N$ and $\rho$ be as in (4), let $\int_F|h|^2\le\rho^2$, $|F|\ge\nu$, $0<\nu<1$, and let the head be
contained in $\{N-k_1,\dots,N-k_n\}$, $1\le k_1<\dots<k_n\le N$, $k_{i+1}\ge\theta k_i$. Then
$|\hat h(N)|\le\sqrt2\,\rho^{\nu-R(\theta)(1-\nu)}$, with no dependence on $n$. So the inequality in (4) holds for all heads that are lacunary
with a fixed ratio, without arithmetic conditions, when $|F|>R(\theta)/(R(\theta)+1)$; for $k_j=\lfloor(3/2)^j\rfloor$ it holds when
$|F|>\frac45$.

This gives a new case of the problem. For every $\theta>1$ there are $c,C^*>0$ such that the following holds. Let $a_k,\Lambda_k\to\infty$, and let
$\Sigma_k$ be the union of $[-\Lambda_k,0)$ and of finitely or infinitely many intervals $[-t_i-\ell_i,-t_i]$ (they may depend on $k$) with
$t_1\ge0$, $0\le\ell_i\le c/a_k$ and $t_{i+1}\ge\theta(t_i+\ell_i)$. If
$e^{Ca_k\Lambda_k}\bigl(\alpha_f(a_k)+\int_{\R_-\setminus\Sigma_k}|\hat f|^2\bigr)\to0$ for some $C>C^*$, then $f\equiv0$. So the logarithm is not
needed when the far part of the spectral set consists of short intervals at lacunary distances, in any number of scales.

The same bound gives a uniqueness theorem on the circle: if $f\in L^2(\mathbb T)$, $\hat f(-m)=0$ for all $m\ge1$ that are not in a set
$Q=\{q_1<q_2<\dots\}$ with $q_{j+1}\ge\theta q_j$, and $f=0$ on a set of measure larger than $R(\theta)/(R(\theta)+1)$, then $f=0$.
```

*Credit (sheet):* "(8) is new as far as we can tell; the dual extremal problem is standard in prediction theory with missing observations (Nakazi, Bondon, Pourahmadi–Inoue–Kasahara). For the uniqueness theorem on the circle see also Jöricke, who has it for all sets of positive measure when q_{j+1} is a multiple of q_j, Anderson and Clunie (f = 0 on an interval, Q of density zero), and Douglas, Shapiro and Shields (no pseudocontinuation of lacunary series)." The proof in brief of the report can be used as it is.

*Status:* partial. *Still open:* the problem itself; (4) for heads with several terms per scale at unboundedly many scales, in particular for spectral intervals much longer than 1/a at many lacunary distances; (4) for lacunary heads with small ratio when ½ ≤ |F| ≤ R/(R+1). The example k_j = ⌊(3/2)^j⌋ "even for sets F of measure close to 1" must be removed from "Still open".

If Theorem U is confirmed, the last sentence of (8) should be replaced by: "if … and f = 0 on a set of positive measure, then f = 0".

## 7. Outdated sentences elsewhere

- Sheet N134: status line; "Previous results", item on Kozma and Olevskii (add Jöricke 1983 and Douglas–Shapiro–Shields 1970); credit of (7); "Still open".
- `paper/semi-one-sided/main.tex` (version 3): line 252 (credit of the rotation, F2); lines 865 (last sentences), 956 ("For general sets F, even of measure close to 1, we do not know …") and 965 (the example ⌊(3/2)^j⌋). They were true when written.
- `catalog/openness/E1_uncertainty.md`, P005-Q5: new line.

## 8. Files in `code_audit_A/`

`primal_extremal.py`, `primal_grid.txt`, `primal_search.txt`; `check_misc.py`, `.txt`; `uniqueness_any_measure.py`, `.txt`; `primal_theorem_U.py`, `.txt`. No proof depends on them. I compared the numbers quoted in Section 6 of `constructor_A.md` with the outputs in `code_A/`: they agree, except that for the head 2^j and log(1/ρ) = 2n the cost per term does not decrease from n = 4 to n = 6 (0.403 and 0.404). This has no consequence.
