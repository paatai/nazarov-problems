Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): indicator functions with thin spectrum (N161), second part

Input: `blind_statements_A2.md` only (md5 0c678f5a763ffa24ac25832c4b3e32e3). No other file of the folder, not the sheet N161 and not the paper on this subject were opened. Level 1, no hints. All times Pacific, 22 December 2026: start 05:59, first version with all proofs 06:03, remarks 2.1(3) and 2.1(6) corrected 06:04, literature search from 06:04 on.

*Disclosure.* At about 06:04, after the proofs were on file, a text search that was meant for one downloaded paper ran over a folder of older saved search results and displayed lines of the project file `OPEN_STATUS.md`. One of them concerns this subject: it says that Kislyakov and Perstneva perturb every set of finite measure to a set whose spectrum lies in K ∪ ⋃±I_k with |I_k| → ∞, so that uniform density zero is not reached. Nothing about the statements of this task was shown, and no proof or verdict was changed afterwards. The web searches returned nothing from a copy of the project.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID, but for a trivial reason**: already for one k the hypothesis forces F_k ≡ 0, because F_k is continuous. A version with content (Theorem 1′: only Σ_N\|B_N(t)\| < ∞ for a.e. t is assumed; conclusion B_N = 0 for N ≠ 0) is proved as well | Section 1 |
| Theorem 2 | **VALID**, complete proof. The conclusion holds for every x ∈ Q; α(0) = 0 is only a normalization; the integral condition can be weakened | Section 2 |
| Corollary 3 | **VALID**, complete proof from Theorem 2. "More than 4W" can be replaced by "at least 4W" | Section 3 |

No statement needs a correction.

**Notation.** g = 1_S, ĝ(x) = ∫g(t)e^{−itx}dt, ‖f‖₂² = (1/2π)‖f̂‖₂². If f₁, f₂ ∈ L²(ℝ), then f₁f₂ ∈ L¹ and (f₁f₂)^(z) = (1/2π)∫f̂₁(x)f̂₂(z−x)dx for every z (Parseval).

---

## 1. Theorem 1

**1.1. Proof of Theorem 1.** For f ∈ H¹(ℝ) the continuous representative satisfies ‖f‖_∞ ≤ ‖f‖_{H¹} and f(t) → 0 as |t| → ∞. So Σ_N‖B_N‖_∞ < ∞, and F_k is a uniform limit of continuous functions that vanish at infinity. Hence F_k is continuous and F_k(t) → 0 as |t| → ∞.
The set {t : F_k(t) ∈ D} is closed, since D is finite, and it has full measure, so it is ℝ. Since ℝ is connected, F_k is constant, and because of the limit at infinity **F_k ≡ 0, for every k**.
Now let M ∈ ℤ^{(∞)} and φ ∈ C_c(ℝ). Then
 0 = ∫F_k(t)φ(t)e^{−i(M·λ^{(k)})t}dt = ∫B_Mφ dt + Σ_{N≠M}∫B_N(t)φ(t)e^{i((N−M)·λ^{(k)})t}dt.
For fixed N ≠ M the integral tends to 0 as k → ∞, by the Riemann–Lebesgue lemma, since |(N−M)·λ^{(k)}| → ∞. It is at most ‖B_N‖_∞‖φ‖₁, which is summable in N. So ∫B_Mφ = 0 for all φ, and B_M = 0. ∎

**1.2. What the statement does not say.** An indicator function 1_S with 0 < |S| < ∞ is not equal a.e. to a continuous function. So it is never of the form F_k with Σ‖B_N‖_{H¹} < ∞, and Theorem 1 gives no information about indicator functions beyond this. In 1.1 the finite set may depend on k, and it may be any closed totally disconnected set. The following version does not have this defect; there F_k need not be continuous.

**Theorem 1′.** *Let B_N, N ∈ ℤ^{(∞)}, be measurable functions on ℝ with b(t) := Σ_N|B_N(t)| < ∞ for a.e. t (for instance Σ_N‖B_N‖_p < ∞ for some p ∈ [1,∞]). Let λ^{(k)} and F_k be as in Theorem 1, and let D ⊂ ℂ be a finite set such that F_k(t) ∈ D for a.e. t and every k. Then B_N = 0 a.e. for every N ≠ 0, and B_0(t) ∈ D for a.e. t. If B_0 ∈ H¹(ℝ), then also B_0 = 0.*

*Proof.* Let P(z) = ∏_{d∈D}(z−d). For b(t) < ∞ let G_t(θ) = Σ_NB_N(t)e^{iN·θ}, θ ∈ 𝕋^ℕ, 𝕋 = ℝ/2πℤ. This is an absolutely convergent series, so G_t is continuous on 𝕋^ℕ. Absolutely convergent series can be multiplied, so P(G_t)(θ) = Σ_KC_K(t)e^{iK·θ} with measurable C_K and Σ_K|C_K(t)| ≤ ∏_{d∈D}(b(t)+|d|).
Since F_k(t) = G_t(tλ^{(k)}), we have 0 = P(F_k(t)) = Σ_KC_K(t)e^{i(K·λ^{(k)})t} for a.e. t and every k. Let m > 0, E = {t : |t| ≤ m, b(t) ≤ m}, and let φ be bounded and measurable with φ = 0 outside E. For fixed K,
 ∫C_Kφ dt = −Σ_{K′≠K}∫C_{K′}(t)φ(t)e^{i((K′−K)·λ^{(k)})t}dt.
Each term on the right tends to 0 as k → ∞ (Riemann–Lebesgue), and the terms are dominated by ∫_E|C_{K′}φ|dt, whose sum is at most ‖φ‖_∞∫_E∏_d(b+|d|)dt < ∞. So ∫C_Kφ = 0 for all φ; hence C_K = 0 a.e. on E, and with m → ∞ a.e. on ℝ, for each of the countably many K.
So for a.e. t the function P(G_t) vanishes identically, that is, G_t is a continuous map from the connected space 𝕋^ℕ to the finite set D. It is constant, and by the uniqueness of Fourier coefficients B_N(t) = 0 for N ≠ 0 and B_0(t) ∈ D. If B_0 ∈ H¹(ℝ), then B_0 is continuous with values in D and tends to 0 at infinity, so B_0 = 0. ∎

*The ℓ¹ condition is needed.* Let A ⊂ 𝕋 be an arc, 1_A(θ) = Σ_nc_ne^{inθ}, λ^{(k)} = (k,0,0,…), B_N = c_n1_{[0,1]} for N = (n,0,0,…) and B_N = 0 for the other N. Then F_k(t) = 1_{[0,1]}(t)1_A(kt) (convergence in L²) has only the values 0 and 1, and Σ‖B_N‖₂² < ∞, but B_N ≠ 0.

---

## 2. Theorem 2

Let g = 1_S, 0 < |S| < ∞. As g ∈ L¹, ĝ is continuous, so Q is open; ĝ(0) = |S| > 0, so 0 ∈ Q. Put β(x) = α(x)−x on Q. Then β is measurable, β(0) = 0, and
 (2.1) β(x)+β(y) = β(x′)+β(y′) whenever x, y, x′, y′ ∈ Q, x+y = x′+y′.

**Step 1 (a family of indicator functions).** For θ ∈ ℝ let g_θ ∈ L²(ℝ) be the function with ĝ_θ = e^{iθβ}ĝ on Q and ĝ_θ = 0 outside Q. *Claim: g_θ is the indicator function of a set S_θ, and |S_θ| = |S|.*
By (2.1) there is a function γ on Q+Q with β(x)+β(y) = γ(x+y) for x, y ∈ Q. For every z ∈ ℝ
 (g_θ²)^(z) = (1/2π)∫_{x∈Q, z−x∈Q}e^{iθ(β(x)+β(z−x))}ĝ(x)ĝ(z−x)dx,
and this is e^{iθγ(z)}(g²)^(z) if z ∈ Q+Q, and 0 = (g²)^(z) if z ∉ Q+Q. Now g² = g, so (g²)^(z) = ĝ(z) for every z.
If z ∈ Q, then z = z+0 with z, 0 ∈ Q, so γ(z) = β(z)+β(0) = β(z), and (g_θ²)^(z) = e^{iθβ(z)}ĝ(z) = ĝ_θ(z). If z ∉ Q, then ĝ(z) = 0 and (g_θ²)^(z) = 0 = ĝ_θ(z). So g_θ² ∈ L¹ and g_θ ∈ L² have the same Fourier transform, and g_θ² = g_θ a.e. Hence g_θ has only the values 0 and 1, g_θ = 1_{S_θ}, and |S_θ| = ‖g_θ‖₂² = ‖g‖₂² = |S|.

**Step 2 (a metric).** Let ω(h) = |S_h△S|. Since 1_{S_h}−1_S has only the values 0, ±1,
 (2.2) ω(h) = ‖g_h−g‖₂² = (1/2π)∫_Q|e^{ihβ(x)}−1|²|ĝ(x)|²dx.
In the same way |S_{θ+h}△S_θ| = (1/2π)∫_Q|e^{i(θ+h)β}−e^{iθβ}|²|ĝ|²dx = ω(h) for every θ. As |A△B| is a metric (the distance of 1_A and 1_B in L¹),
 (2.3) ω(h+h′) ≤ ω(h)+ω(h′), and so ω(θ) ≤ nω(θ/n) for all θ ∈ ℝ, n ≥ 1.

**Step 3 (conclusion).** |e^{iu}−1|² ≤ min(4,u²) ≤ 2|u|. So the functions h^{−1}|e^{ihβ}−1|²|ĝ|², h > 0, are bounded by 2|β||ĝ|², which is integrable by hypothesis, and they tend to 0 pointwise as h → 0, since they are at most hβ²|ĝ|². By dominated convergence ω(h) = o(h) as h → 0+. By (2.3), ω(θ) ≤ nω(θ/n) → 0 as n → ∞, for every θ > 0. So ω ≡ 0 on (0,∞).
By (2.2), for every θ > 0 we have e^{iθβ(x)} = 1 for a.e. x ∈ Q. By Fubini's theorem, for a.e. x ∈ Q this holds for a.e. θ > 0, which means β(x) = 0. ∎

**2.1. Remarks on the hypotheses.**
1. *The conclusion holds for every x ∈ Q.* Let z ∈ Q. The set {x ∈ Q : z−x ∈ Q} is open and contains 0, so it has positive measure and contains x with β(x) = β(z−x) = 0. By (2.1), β(z) = β(z)+β(0) = β(x)+β(z−x) = 0.
2. *α(0) = 0 is a normalization.* Without it apply the theorem to α−α(0): the relation is preserved, and the integral stays finite because ĝ ∈ L². The conclusion is then α(x) = x+α(0).
3. *Weaker integral condition.* It is enough that liminf_{h→0+}ω(h)/h = 0, with ω from (2.2). Indeed, let h_j → 0 with ω(h_j) ≤ ε_jh_j, ε_j → 0, and let θ > 0, n_j = ⌊θ/h_j⌋. Then ω(n_jh_j) ≤ n_jε_jh_j ≤ ε_jθ → 0, and n_jh_j → θ; ω is continuous, so ω(θ) = 0. So there is a dichotomy: either α(x) = x on Q, or there are c, h₀ > 0 with ω(h) ≥ ch for 0 < h ≤ h₀. (The argument does not exclude zeros of ω at larger h; they would occur if all values of β lay in a lattice.) In the second case ∫_0^1ω(h)h^{−2}dh = ∞, so ∫_Q|β||ĝ|²dx = ∞.
4. *Special case α = 0.* Then S_h = S+h, ω(h)/h tends to the perimeter of S (possibly ∞), and the theorem says ∫|x||ĝ(x)|²dx = ∞, that is, 1_S ∉ H^{1/2}(ℝ). This is well known. Theorem 2 is the analogue for the motion h ↦ S_h in place of the translation.
5. *The relation (2.1) is used exactly once,* for g_θ² = g_θ. The measurability of α is needed to define g_θ.
6. *Finite-valued functions* (an extension, not part of the claims). *Let f be measurable with values in a finite set D ∋ 0, |{f ≠ 0}| < ∞, ∫f ≠ 0, m = |D| ≥ 2, Q = {f̂ ≠ 0}, and let α: Q → ℝ be measurable with α(0) = 0 and Σ_{i≤m}α(x_i) = Σ_{i≤m}α(y_i) whenever x_i, y_i ∈ Q have equal sums. If ∫_Q|x−α(x)||f̂(x)|²dx < ∞, then α(x) = x a.e. on Q.*
 Proof. Again 0 ∈ Q and β(0) = 0. So there is a function γ on Q+…+Q (m summands) with Σ_{i≤j}β(x_i) = γ(Σ_{i≤j}x_i) for all j ≤ m, x_i ∈ Q (add zeros). Only Step 1 changes, since f̂ need not be integrable enough for multiple convolutions. Let φ̂_n be even, continuous, of compact support, 0 ≤ φ̂_n ≤ 1, such that f_n = f∗φ_n is bounded by C sup|f| and f_n → f in L² (Fejér kernels).
 Then f̂_n ∈ L¹∩L², and for the function f_{n,θ} with Fourier transform e^{iθβ}f̂_n and j ≤ m we get (f_{n,θ}^j)^ = e^{iθγ}(f_n^j)^ as in Step 1, with absolutely convergent integrals. By Plancherel ∫|f_{n,θ}|^{2j}dt = ∫|f_n|^{2j}dt, which is bounded in n for each j ≤ m. As f_{n,θ} → f_θ in L² and is bounded in L^{2m}, it converges in L^r for 2 ≤ r < 2m. Hence, for P(z) = ∏_{d∈D}(z−d), which has no constant term,
 the terms of P(f_{n,θ}) converge to those of P(f_θ), and the terms of P(f_n) to those of P(f) = 0: the term of degree 1 in L², the others in L^{3/2} (for 2 ≤ j ≤ m one has 2 ≤ 3j/2 < 2m). So (P(f_n))^ → 0 in L²+L³ (Hausdorff–Young), the same holds for (P(f_{n,θ}))^ = e^{iθγ}(P(f_n))^, and P(f_θ) = 0: f_θ has values in D.
 In Step 2 use that |{f_θ ≠ f_{θ′}}| is a metric and is comparable with ‖f_θ−f_{θ′}‖₂² = ‖f_{θ−θ′}−f‖₂². ∎

---

## 3. Corollary 3

Suppose |S| > 0. Then Q is open, 0 ∈ Q, and Q ⊂ spec 1_S ⊂ Λ+[−W,W]. If λ ≠ λ′ are in Λ and ν ∈ Λ, then λ+ν ≠ λ′+ν are in Λ+Λ, so |λ−λ′| > 4W. So the intervals [λ−W,λ+W], λ ∈ Λ, are disjoint and at distance > 2W from each other. For x ∈ Q let λ(x) be the unique λ ∈ Λ with |x−λ| ≤ W. The function λ(·) is locally constant on Q, so it is measurable.

*The relation.* Let x, y, x′, y′ ∈ Q and x+y = x′+y′. Then |(λ(x)+λ(y))−(λ(x′)+λ(y′))| ≤ 4W, because each of the four points is at distance ≤ W from its λ. Both sums are elements of Λ+Λ, so they are equal by hypothesis.

*Application of Theorem 2.* Put α(x) = λ(x)−λ(0). Then α(0) = 0, α satisfies the relation, and |x−α(x)| ≤ |x−λ(x)|+|λ(0)| ≤ 2W on Q (|λ(0)| ≤ W, since 0 ∈ Q). So ∫_Q|x−α(x)||ĝ(x)|²dx ≤ 2W·2π|S| < ∞, and Theorem 2 gives α(x) = x for a.e. x ∈ Q.
But if x ∈ Q and |x| ≤ 2W, then |λ(x)−λ(0)| ≤ W+|x|+W ≤ 4W, so λ(x) = λ(0) and α(x) = 0. The set Q∩(−2W,2W) is open and contains 0, so it has positive measure, and there α(x) = 0 ≠ x except at x = 0. This is a contradiction. ∎

**3.1. Remark.** It is enough that distinct elements of Λ+Λ differ by *at least* 4W. Then the intervals [λ−W,λ+W] are still at distance ≥ 2W > 0 from each other. The open set Q contains no end point λ±W, because near an end point one side is not covered. So |x−λ(x)| < W on Q, the four errors add up to less than 4W, and the relation follows as before. In the last step of the proof take |x| < 2W; then |λ(x)−λ(0)| < 4W.

**3.2. Remark (periodic Λ).** The hypothesis allows Λ = Tℤ with T > 4W. For subsets of Tℤ much more is true, and by a classical argument: *if T > 2W, F ∈ L²(ℝ), F = 0 a.e. outside a set S of finite measure, and F̂ = 0 a.e. outside Tℤ+[−W,W], then F = 0.* (For Tℤ+c consider F(t)e^{−ict}.) So the content of the corollary lies in sets Λ that are not contained in a progression with difference > 2W, for instance sparse sets.
Proof. Let P = 2π/T, h_t(x) = Σ_nF̂(x+nT)e^{inTt} for |x| ≤ W, and H_t(u) = (1/2π)∫_{−W}^Wh_t(x)e^{ixu}dx. As ∫_0^P∫_{−W}^W|h_t|²dxdt = PΣ_n∫_{−W}^W|F̂(x+nT)|²dx < ∞, for a.e. t the function H_t is in L²(ℝ) and is entire of exponential type ≤ W. Moreover H_{t+jP} = H_t, and F(t+jP) = H_t(t+jP) for a.e. t and all j ∈ ℤ: this is clear if only finitely many blocks F̂(·+nT) are nonzero,
 and both sides are isometric in F ∈ L², because Σ_j|H(t+jP)|² = ‖H‖₂²/P for functions H of this kind (P < π/W). Since ∫_0^P#{j : t+jP ∈ S}dt = |S| < ∞, for a.e. t the function H_t vanishes at all but finitely many points of t+Pℤ. If H_t ≠ 0, Jensen's formula and |H_t(u)| ≤ C_te^{W|Im u|} give ∫_1^rn(s)ds/s ≤ (2W/π)r+O(log r) for the number n(s) of zeros in |u| < s, while n(s) ≥ (T/π)s−C. This contradicts T > 2W. So H_t = 0 for a.e. t, and F = 0. ∎

---

## 4. Checks

`code_blind_A2/checks.py` (output `checks.out`), evidence only. (1) On ℤ₁₂×ℤ₁₂ the functions g_θ of Step 1 are indicator functions, up to 10⁻¹⁴; (2) if one pair of phases is changed, so that (2.1) fails, this is lost; (3) for an interval and β(x) = −x, ω(h)/h = 2, so the integral condition of Theorem 2 fails, as it must; (4) the ℓ² example after Theorem 1′.

## 5. Literature (searched after the proofs were written down)

- *Subject.* F. Nazarov, A. Olevskii, *A function with support of finite measure and "small" spectrum*, Oper. Theory Adv. Appl., 2018, 389–393, DOI 10.1007/978-3-319-59078-3_19, arXiv:1701.09114 (read completely): there is a set S of finite positive measure for which spec 1_S has density zero, and |spec 1_S ∩ (−R,R)| can grow arbitrarily slowly. The note ends with the question whether the spectrum can have *uniform* density zero, that is, sup_x|Q∩(x−R,x+R)| = o(R).
 S. V. Kislyakov, J. Math. Sci. 243 (2019), 895–899, DOI 10.1007/s10958-019-04589-z (abstract), and S. V. Kislyakov, P. S. Perstneva, J. Fourier Anal. Appl. 27 (2021), DOI 10.1007/s00041-021-09840-3, arXiv:2006.02561 (introduction): every set of finite measure can be changed slightly such that the spectrum lies in K ∪ ⋃_k±I_k, for given disjoint intervals I_k whose lengths tend to infinity. T. Amit, A. Olevskii, *On the annihilation of thin sets*, arXiv:1711.04131 (read): if S has finite measure and periodic gaps and Q has density zero, then no F ≠ 0 supported on S has its spectrum in Q.
- *Corollary 3* concerns the complementary case of intervals of bounded length. If the gaps of Λ tend to infinity, Λ+[−W,W] has uniform density zero. So the corollary gives a negative answer to the question of Nazarov and Olevskii for indicator functions and for those Λ for which Λ+Λ is separated. It says nothing about general functions F with support of finite measure, nor about other sets of uniform density zero. I found no earlier result of this kind.
- *Theorem 2.* The last two steps are a known principle: an integer-valued function that is H^{1/2} regular is constant (R. Hardt, D. Kinderlehrer, F.-H. Lin, Ann. Inst. H. Poincaré Anal. Non Linéaire 5 (1988), 297–322, for p = 2; J. Bourgain, H. Brezis, P. Mironescu; H. Brezis, *How to recognize constant functions*, Russian Math. Surveys 57 (2002), 693–708, Proposition 1 and Corollary 1, where the attribution is given). Here it is applied to the map θ ↦ 1_{S_θ}. The special case α = 0 is the known fact that 1_S ∉ H^{1/2}(ℝ).
 The first step, that phases which respect additive quadruples of the spectrum preserve indicator functions, is elementary; I did not find the theorem in the literature.
- *Theorem 1.* Trivial as stated (Section 1.1), so no question of novelty arises. Theorem 1′ is a standard limit argument with independent frequencies.
- *Verdict.* Theorem 2 and Corollary 3: new as far as I can tell, on the basis of five web searches (06:04–06:06); this was not a systematic review.

---

## 6. Addendum: Theorem 1, version 2 (added 22 December 2026, 06:13 PT, at the request of the coordinator; Sections 0–5 are unchanged)

Source of the statement: `MAIN_READY_A2.txt` (md5 b5f9326d9787376024e643485ca34497), read at 06:10 PT; no other file was opened for it.

> **Theorem 1 (version 2).** Let B_N ∈ H¹(ℝ), N ∈ ℤ^{(∞)}, Σ_N‖B_N‖²_{H¹} < ∞. Let λ^{(k)}, k = 1, 2, …, be real sequences such that (a) |N·λ^{(k)}| → ∞ as k → ∞ for every fixed N ≠ 0, and (b) for every k the numbers N·λ^{(k)}, over the N with B_N ≠ 0, have mutual distances at least 1. Then the series F_k = Σ_NB_N(t)e^{i(N·λ^{(k)})t} converge in L²(ℝ). If every F_k is {0,1}-valued almost everywhere, then all B_N = 0.

**Verdict: VALID**, complete proof below. The statement is not trivial: the F_k need not be continuous, and without (a) it is false (6.5).

Let 𝒩 = {N : B_N ≠ 0}, β(t) = Σ_N|B_N′(t)|² ∈ L¹(ℝ), and for finite R ⊂ 𝒩 let ε_R = Σ_{N∈𝒩∖R}‖B_N‖²_{H¹}. So ε_R → 0 along an increasing sequence of finite sets that exhausts 𝒩.

**6.1. Convergence, uniformly in k.** *Let μ_N, N ∈ 𝒩′ ⊂ 𝒩, be real numbers with mutual distances ≥ 1. Then ‖Σ_{N∈𝒩′}B_Ne^{iμ_Nt}‖₂² ≤ C₀Σ_{N∈𝒩′}‖B_N‖²_{H¹} for finite 𝒩′, C₀ = 1+π coth π.* The Fourier transform of the sum is Σ_NB̂_N(x−μ_N). By the Cauchy–Schwarz inequality its square is at most
 Σ_N|B̂_N(x−μ_N)|²(1+(x−μ_N)²) · Σ_N(1+(x−μ_N)²)^{−1}.
For each integer n ≥ 0 at most two of the μ_N satisfy n ≤ |x−μ_N| < n+1 (one on each side). So the second factor is at most 2Σ_{n≥0}(1+n²)^{−1} = C₀. Integrate over x and use ‖B‖²_{H¹} = (1/2π)∫(1+x²)|B̂(x)|²dx. ∎
By (b) this applies to μ_N = N·λ^{(k)}. So the series F_k converges in L² (unconditionally), and for F_k^R = Σ_{N∈R}B_Ne^{i(N·λ^{(k)})t}
 (6.1) ‖F_k−F_k^R‖₂² ≤ C₀ε_R for every k and every finite R ⊂ 𝒩.

**6.2. The limit object.** On ℝ×𝕋^ℕ, with the product of Lebesgue measure and the normalized Haar measure, let G(t,θ) = Σ_{N∈𝒩}B_N(t)e^{iN·θ} and G_R(t,θ) = Σ_{N∈R}B_N(t)e^{iN·θ}. The characters e^{iN·θ} are orthonormal, so the first series converges in L², and ‖G−G_R‖² = Σ_{N∈𝒩∖R}‖B_N‖₂² ≤ ε_R.
*Claim: if every F_k is {0,1}-valued a.e., then G is {0,1}-valued a.e.* Let D = {0,1} and Φ(t,θ) = η(t)dist(G_R(t,θ),D)², where η ∈ C_c(ℝ), 0 ≤ η ≤ 1. Φ is continuous, depends on finitely many coordinates of θ only, and vanishes for t outside a compact interval J. Hence it is a uniform limit of functions P(t,θ) = Σ_Mψ_M(t)e^{iM·θ} (finite sums, ψ_M ∈ C_c(ℝ) with support in J), for instance of its Fejér means in θ.
For such P, by (a) and the Riemann–Lebesgue lemma, ∫P(t,tλ^{(k)})dt = Σ_M∫ψ_M(t)e^{i(M·λ^{(k)})t}dt → ∫ψ_0dt = ∬P dθdt as k → ∞. So the same limit relation holds for Φ. As G_R(t,tλ^{(k)}) = F_k^R(t) and F_k(t) ∈ D for a.e. t, (6.1) gives
 ∬Φ dθdt = lim_k∫η(t)dist(F_k^R(t),D)²dt ≤ sup_k‖F_k^R−F_k‖₂² ≤ C₀ε_R.
Let η increase to 1: ∬dist(G_R,D)²dθdt ≤ C₀ε_R. Since dist(G,D) ≤ dist(G_R,D)+|G−G_R|, we get ∬dist(G,D)²dθdt ≤ 2(C₀+1)ε_R, and ε_R can be made as small as we like. ∎

**6.3. Conclusion.** For s < t we have |B_N(t)−B_N(s)|² ≤ (t−s)∫_s^t|B_N′|², so by Parseval in θ
 (6.2) ‖G(t,·)−G(s,·)‖²_{L²(𝕋^ℕ)} = Σ_N|B_N(t)−B_N(s)|² ≤ (t−s)∫_s^tβ.
(Σ_N|B_N(t)|² < ∞ for every t, since ‖B_N‖_∞ ≤ ‖B_N‖_{H¹}.) So t ↦ G(t,·) is continuous with values in L²(𝕋^ℕ). By 6.2, G(t,·) is {0,1}-valued a.e. for a.e. t, hence, by continuity, for every t: G(t,·) = 1_{A_t}. The left side of (6.2) is therefore |A_t△A_s|, and this is a metric. Divide [a,b] into n equal intervals:
 |A_b△A_a| ≤ Σ_{i=1}^n|A_{t_i}△A_{t_{i−1}}| ≤ ((b−a)/n)∫_a^bβ → 0 as n → ∞.
So Σ_N|B_N(b)−B_N(a)|² = 0 for all a < b. Every B_N is constant, and B_N ∈ L²(ℝ), so B_N = 0. ∎

**6.4. Remarks.** 1. (b) is used only in (6.1). It is enough that the number of N ∈ 𝒩 with N·λ^{(k)} ∈ [x,x+1] is bounded uniformly in x and k. 2. {0,1} can be replaced by any finite set D ⊂ ℂ: in 6.3 use |{θ : G(t,θ) ≠ G(s,θ)}| ≤ d^{−2}‖G(t,·)−G(s,·)‖², d the smallest distance in D. 3. H¹ can be replaced by H^σ with σ > 1/2: in 6.1 use the weight (1+x²)^σ, and replace 6.3 by Step 3 of Section 2 for
 ω(h) = ∫_ℝ|A_{t+h}△A_t|dt = (1/2π)∫|e^{ihx}−1|²Σ_N|B̂_N(x)|²dx, which is subadditive in h and o(h), because ∫|x|Σ_N|B̂_N(x)|²dx < ∞. 4. It is enough that the F_k are {0,1}-valued for infinitely many k.

**6.5. Hypothesis (a) is needed.** Let S be any set with 0 < |S| < ∞, let B_n, n ∈ ℤ, be the function with Fourier transform (1_S)^(x+n) for |x| ≤ 1/2 and 0 otherwise, and N = (n,0,0,…), λ^{(k)} = (1,0,0,…). Then Σ‖B_n‖²_{H¹} ≤ (5/4)|S|, (b) holds, and F_k = Σ_nB_n(t)e^{int} = 1_S for all k.

**6.6. Relation to the rest of this report.** The case of finitely many N is contained in Theorem 1′. The new point is the replacement of absolute by square summability, which is possible because of (b). Theorem 2 and Corollary 3 are stated in `MAIN_READY_A2.txt` as before; the verdicts above stay. Numerical evidence for 6.1, 6.2 and 6.5: `code_blind_A2/checks_v2.py` (output `checks_v2.out`).
