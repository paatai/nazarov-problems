Curated by Paata Ivanisvili

*Status words in this file ("unchecked", "being checked", "sketch") are those of the time of writing. For every result that `report.md` names, the status given there is the valid one.*

# N138: the answer to the question is NO. The interval of length exactly 1 is not allowed

*Question* (F. L. Nazarov, Algebra i Analiz 7 (1995), no. 2, p. 107; sheet N138, "Precise restatement"): is there an absolute constant c > 0 with ∫_{−1/2}^{1/2}|Σ_ja_je(λ_jt)|dt ≥ cΣ_j|a_j|/j for all finite real sequences with λ_{j+1}−λ_j ≥ 1 and all a_j ∈ ℂ? The sheet writes C(1) for the best constant. **Theorem N: C(1) = 0.**

**Status (29 December 2026, 18:26 PT).** Three proofs, by three searchers. *Part I* (searcher B, 18:00 PT): derived again step by step by the coordinator of the search; searcher A compared it line by line with his own proof (18:13 PT); searcher D, who had been working on a proof of the opposite, made a hostile check (18:22 PT) and derived the critical step 5 in two other ways, with its exact asymptotic constant: no gap. *Part II* (searcher A): written before he read the text of Part I. *Part III* (searcher D): found before he had seen Part I; derived again by the coordinator. All parts of the integral were also computed for N up to 2^40; they behave as in the proofs. **The project has the same answer from its own target `targets/mps-critical-length-2`, found earlier (first complete text 16:56 PT) and verified by a hostile audit and a blind reconstruction (17:55 and 18:03 PT).** That target also has a better rate and stronger results for cosets of ½ℤ and ⅓ℤ. Searchers B and D have confirmed that they had not seen anything of that target when they found their proofs. The texts below are not audited by the project. Parts IV–VII are about the positive side: how large the loss is.

"Own" = derived here, not found in the literature. e(x) = e^{2πix}, I = [−½,½].

## Part I. Theorem N (searcher B)

*The tool* is Proposition B of `notes_J.md`, Part II (complete proof there). Let w(x) = 1 for 0 ≤ x ≤ ½, 2−2x for ½ ≤ x ≤ 1, 0 for x ≥ 1, and h(x) = (2πx/(e^{2πx}−1))^{1/2}, h(0) = 1. For real β, τ, an integer n_0 > max(0,−β), λ_n = n+β log n and a_n = (−1)^nn^{iτ}w(n/N),
 ∫_I|Σ_{n=n_0}^Na_ne(λ_nt)|dt = (log N/2π)[h(τ−πβ)+h(−τ−πβ)]+O(1), N → ∞, with O(1) depending only on β, τ, n_0.

> **Theorem N.** For every δ > 0 there are a finite sequence λ_1 < λ_2 < … of real numbers with λ_{j+1}−λ_j ≥ 1 and real a_j ≠ 0 with
>  ∫_{−1/2}^{1/2}|Σ_ja_je(λ_jt)|dt ≤ δ Σ_j|a_j|/j.
> So Δ = 1 is not allowed in Nazarov's theorem: C(1) = 0, and his constants c(Δ) tend to 0 as Δ ↓ 1 (item (i) of the sheet).

**Idea.** By Proposition B the inequality fails for the frequencies n−β log n (gaps ≥ 1−β/n) with a_n = (−1)^nb(n), by the factor h(πβ) ~ e^{−π²β}. Round log n down so that the whole drift is made in n_k ≈ C·k log k jumps per octave [2^k,2^{k+1}): the gaps are then 1, except for n_k gaps 1−η per octave. **Remove one frequency at each of these places**: now all gaps are ≥ 1. In L²(I) this costs only (Σ_kn_kb_k²)^{1/2}. With b_k = 1/(k log k) this is (CΣ_k1/(k log k))^{1/2}, but Σ|a_j|/j ≈ Σ_kb_k = Σ1/(k log k) → ∞. The rounding costs k·log n_k/n_k per octave in L¹(I), and this is small.

### Proof

Notation: e(x) = e^{2πix}; h(x) = (2πx/(e^{2πx}−1))^{1/2}; w as in Proposition B; C, C_2 are absolute constants. Let β ≥ 1 and 0 < c_0 ≤ 1 (chosen at the end), K_1 an integer that is large depending on β and c_0, and K_0 > K_1 (K_0 → ∞ at the end).

**0. The objects.** For K_1 ≤ k < K_0 let B_k = [2^k,2^{k+1})∩ℤ, q_k = ⌈log_2(k log k/c_0)⌉, n_k = 2^{q_k}, D_k = 2^{k−q_k}. So k log k/c_0 ≤ n_k < 2k log k/c_0. For large K_1: D_k ≥ 4 (so D_k is a multiple of 4), n_k ≥ β and q_k ≤ 4 log k. Let H_k be the set of the n_k multiples of D_k in B_k (2^k is one of them), H = ∪H_k, and for n ∈ B_k let [n] = D_k⌊n/D_k⌋ ∈ H_k.
 Let b_k = 1/(k log k)−1/(K_0 log K_0), K_1 ≤ k ≤ K_0; this decreases to b_{K_0} = 0. Let b(n) be the piecewise linear function with b(2^k) = b_k. Let T = Σ_{k=K_1}^{K_0}b_k; T → ∞ as K_0 → ∞.
 All sums over n are over 2^{K_1} ≤ n < 2^{K_0}. Let
 f̃(t) = Σ_n(−1)^nb(n)e((n−β log n)t), f′(t) = Σ_n(−1)^nb(n)e((n−β log[n])t), P(t) = Σ_{n∈H}b(n)e((n−β log n)t),
 **f(t) = Σ_{n∉H}(−1)^nb(n)e((n−β log[n])t)**. For n ∈ H we have [n] = n and n is even. So f = f′−P.

**1. The frequencies of f are 1-separated.** Let n < n′ be consecutive integers outside of H. If n′ = n+1, then [n′] = [n] and the gap is 1. Otherwise n′ = n+2 and n+1 = m ∈ H (elements of H are at distance ≥ 4), [n′] = m, and [n] is the element of H before m, so m/[n] ≤ 1+1/n_k for some k. The gap is 2−β log(m/[n]) ≥ 2−β/n_k ≥ 1.

**2. The sum.** The rank of the frequency with the number n is ≤ n. In B_k there are 2^k−n_k ≥ (3/4)2^k integers outside of H, and there b(n)/n ≥ b_{k+1}2^{−k−1}. Hence S := Σ_j|a_j|/j ≥ (3/8)Σ_{k=K_1}^{K_0−1}b_{k+1} ≥ (3/8)(T−1).

**3. The removed terms.** The frequencies of P are 1-separated (distances ≥ 3), and ∫_I|Σc_je(ν_jt)|²dt ≤ 2Σ|c_j|² for 1-separated ν_j (Ingham's direct inequality). So
 ∫_I|P| ≤ (∫_I|P|²)^{1/2} ≤ (2Σ_kn_kb_k²)^{1/2} ≤ (2Σ_k(2k log k/c_0)·b_k/(k log k))^{1/2} = (4T/c_0)^{1/2}.

**4. The smooth drift.** For n ∈ [2^k,2^{k+1}): w(n/2^j) = 1 for j ≥ k+2, w(n/2^{k+1}) = 2−n/2^k, w(n/2^j) = 0 for j ≤ k. Therefore b(n) = Σ_{j=K_1+1}^{K_0}μ_jw(n/2^j) with μ_j = b_{j−1}−b_j ≥ 0. So f̃ = Σ_jμ_jf_j, f_j(t) = Σ_{2^{K_1}≤n≤2^j}(−1)^nw(n/2^j)e((n−β log n)t), and Proposition B (drift −β, τ = 0, n_0 = 2^{K_1} > β, N = 2^j ≥ 2n_0) gives ∫_I|f_j| ≤ (j log 2/π)h(πβ)+C_1(β,K_1). Since Σμ_j = b_{K_1} ≤ 1 and Σjμ_j = (K_1+1)b_{K_1}+Σ_{K_1<k<K_0}b_k ≤ T+2,
 ∫_I|f̃| ≤ (log 2/π)·h(πβ)·(T+2)+C_1(β,K_1).

**5. The rounding. Claim: ∫_I|f′−f̃| ≤ C_2β²c_0T.** The coefficients are real, so it is enough to integrate over t = ½−s, 0 < s ≤ ½, and to double. As (−1)^ne(n/2) = 1, (f′−f̃)(½−s) = Σ_kE_k(s) with, for h ∈ H_k, 0 ≤ m < D_k, n = h+m, α = 2πβ(½−s) ∈ [0,πβ],
 E_k(s) = Σ_{h∈H_k}Σ_{m=0}^{D_k−1}e(−hs)e(−ms)Φ(h,m), Φ(h,m) = b(h+m)[h^{−iα}−(h+m)^{−iα}].
 With h^{−iα}−y^{−iα} = iα∫_h^yx^{−iα−1}dx, |b| ≤ b_k, |b′| ≤ b_k2^{−k} and b″ = 0 on the block, one finds (y = h+m, m ≤ D_k = 2^k/n_k)
 |Φ| ≤ αb_k/n_k, |∂_mΦ| ≤ 2αb_k/2^k, |∂_hΦ| ≤ 2α(1+α)b_kD_k/2^{2k}, |∂_h∂_mΦ| ≤ 4α(1+α)b_k/2^{2k}.
 So |Φ|, the total variation of Φ in each variable (the other one fixed at its last value) and the total variation of the mixed differences are all ≤ 4α(1+α)b_k/n_k ≤ Cβ²b_k/n_k. The partial sums of e(−hs) over H_k (step D_k) are ≤ min(n_k,1/‖D_ks‖), those of e(−ms) are ≤ min(D_k,1/s). Summation by parts in both variables gives
 (E) |E_k(s)| ≤ Cβ²(b_k/n_k)·min(n_k,1/‖D_ks‖)·min(D_k,1/s), 0 < s ≤ ½.
 On |D_ks−j| ≤ ½ the last factor is ≤ 2D_k/max(1,j), and the integral of the middle factor is D_k^{−1}∫_{−1/2}^{1/2}min(n_k,1/|u|)du ≤ C(1+log n_k)/D_k. Sum over 0 ≤ j ≤ D_k/2+1:
 ∫_0^{1/2}|E_k(s)|ds ≤ Cβ²(b_k/n_k)(1+log n_k)(1+log D_k) ≤ Cβ²b_k·k·q_k/n_k ≤ Cβ²b_k·k·(4 log k)·c_0/(k log k) = 4Cβ²c_0b_k.
 Sum over k. ∎(claim)

**6. End.** ∫_I|f| ≤ ∫_I|f̃|+∫_I|f′−f̃|+∫_I|P| ≤ [(log 2/π)h(πβ)+C_2β²c_0]·T+(4T/c_0)^{1/2}+C(β,K_1), and S ≥ (3/8)(T−1). With β, c_0, K_1 fixed let K_0 → ∞, so T → ∞:
 limsup ∫_I|f|/S ≤ (8/3)[(log 2/π)h(πβ)+C_2β²c_0].
 h(πβ) = (2π²β/(e^{2π²β}−1))^{1/2} → 0 for β → ∞. Given δ choose first β, then c_0, then K_1, then K_0. ∎

### Comments

1. *Why this does not contradict the positive results.* Consecutive runs lie in cosets that differ by η_k ≈ β/n_k → 0, always downwards; so c(B,η) of Theorem R degenerates, the sets are not in finitely many cosets, Theorem E does not apply (k log k runs per octave), (vi) needs a drift ≤ 10^{−3}log(k/i), here it is β log. The a_j are real with both signs (case G1/G2 with τ = 0).
2. *Why no computation can see it.* S ≈ T ≈ log log K_0 = log log log_2 N. One needs T ≫ 1/(c_0δ²). (Remark without proof: with smooth transitions between the octaves one may be able to avoid log n_k, see 7; then n_k ≈ k/c_0 and T ≈ log log N.) The numerical minima ≥ 0.23 for N ≤ 512 are consistent with this.
3. *Constant coefficients.* If |a_j| is about constant on all octaves, the removed terms cost (Σ_kn_k)^{1/2} ≥ cΣ_k1, and the construction fails; with b_k = 1/n_k the cost is (Σ1/n_k)^{1/2} against Σ1/n_k. For |a_j| = 1 (Littlewood's case with arbitrary signs) the question stays open.
4. *Numerical check of (E)* (b = 1; own program): ∫_0^{1/2}|E_k|ds for β = 1, k = 10, q = 2,…,6: 0.805, 0.428, 0.217, 0.105, 0.048, that is (0.16, 0.11, 0.09, 0.07, 0.05)·kq/2^q; similar for β = ½, 2 and k = 8. h(πβ)/π for β = 0.2, 0.3, 0.5, 1: 0.089, 0.040, 0.0072, 7·10^{−5} (Proposition B, checked numerically for β = 0.1, 0.2).
5. *Large N* (FFT in s, Chebyshev interpolation in α; b = 1, n_k constant; it reproduces the direct sums for N = 2^11). β = 0.3, octaves 8..12, 8..15, 8..18: ∫|f̃| = 2.697, 2.833, 2.924 (increase per octave → 0.03; formula h(πβ)log 2/π = 0.028); ∫|f′−f̃| = 0.425, 0.761, 1.160 for n_k = 8 and 0.103, 0.202 for n_k = 32 (so ∝ 1/n_k); ∫|P| = 3.45, 4.97, 6.25 for n_k = 8 (square root of the number of octaves); S = 8.5, 10.7, 12.7 (linear). This is exactly the structure of the proof: the linear terms have small coefficients, the only large term grows like a square root.
6. *Slightly longer intervals.* For Δ = 1+δ take f as above with 2^{K_0} ≤ 1/δ. On ½ < |t| ≤ ½+δ/2 we have |f| ≤ Σ|a_j| ≤ 2^{K_0}, so this part adds at most 1 to the integral. So c(1+δ) ≤ (∫_I|f|+1)/S → 0 as δ → 0, with an explicit (extremely slow) rate. This answers the first half of Question 2 of Jaming–Saba (arXiv:2311.17714): the condition T > 1 is necessary, and the constants degenerate. The right rate stays open (known from below: (T−1)^{7+η}).
7. *Rate (sketch, not needed).* If the drift is distributed over the octaves with a smooth partition of unity θ_k (family k: jumps ∫_{h−D_k}^hβθ_k(x)dx/x at the multiples h of D_k in [2^{k−1},2^{k+1}]; D_k | D_{k+1}), one can sum by parts twice in h, and log n_k disappears from step 5. Then n_k ≈ k/c_0, b_k = 1/k, T ≈ log K_0 = log log_2N.

## Part II. A second proof of Theorem N, written without the text of Part I (searcher A)

He had read only the statement, the paragraph "Idea" and the first lines on the objects. This proof does not use Proposition B; Lemma 1 takes its place.

Notation: e(x) = e^{2πix}, I = [−½,½], ‖x‖ = distance to ℤ, h(x) = (2πx/(e^{2πx}−1))^{1/2}, h(0) = 1; h(x) ≤ (2πx)^{1/2}e^{−πx}(1−e^{−2πx})^{−1/2} → 0 for x → ∞. C are absolute constants. Let β ≥ 1.

**The sequence.** Let B ∈ C²(ℝ), 0 ≤ B ≤ 1, supp B ⊂ [K_1 ln 2, K_0 ln 2], b(x) = B(ln x). For K_1 ≤ k < K_0 let n_k be a power of 2, 2β+1 ≤ n_k ≤ 2^{k−2}, D_k = 2^k/n_k ≥ 4, and [n] = D_k⌊n/D_k⌋ for 2^k ≤ n < 2^{k+1}. Let H be the set of the n with n = [n], λ_n = n−β ln[n], a_n = (−1)^nb(n), and
 f(t) = Σ_{n∉H}a_ne(λ_nt).
*Gaps.* If n−1, n ∉ H, then [n−1] = [n] and the gap is 1. If n ∈ H, then n−1, n+1 ∉ H (as D_k ≥ 4), [n+1] = n and [n−1] is the preceding element of H, n(1−1/l) with l ≥ n_k (also at n = 2^k); so λ_{n+1}−λ_{n−1} = 2+β ln(1−1/l) ≥ 2−β/(l−1) ≥ 1. So the remaining frequencies are increasing with all gaps ≥ 1.
*Weights.* The rank of n ∉ H is at most n. So Σ|a_j|/j ≥ Σ_{n∉H}b(n)/n.
*Splitting.* f = f_0+Σ_kE_k−R with
 f_0 = Σ_na_ne((n−β ln n)t), E_k = Σ_{2^k≤n<2^{k+1}}a_n(e(−β ln[n]t)−e(−β ln n t))e(nt), R = Σ_{n∈H}a_ne(λ_nt).

**Lemma 1 (smooth drift).** ∫_I|f_0| ≤ (1/π)∫h(πβ−2πβe^{−u})B(u)du+C(1+β²)(‖B′‖₁+‖B″‖₁+‖B‖_{C²}2^{−K_1}).
*Proof.* Let t = ½−s, 0 < s ≤ ½. As (−1)^ne(n/2) = 1, f_0(½−s) = Σ_ng(n)e(−ns), g(x) = b(x)x^{iy}, y = −2πβ(½−s) ∈ [−πβ,0]. At the other end, |f_0(−½+s)| is the same number (complex conjugate; b is real, and y changes its sign). By Poisson's formula the sum is Σ_mĝ(s+m), ĝ(ξ) = ∫g(x)e(−xξ)dx. For m ≠ 0, |s+m| ≥ ½, and two integrations by parts give |ĝ(ξ)| ≤ (2πξ)^{−2}∫|g″| with ∫|g″| ≤ C(1+y²)‖B‖_{C²}∫_{2^{K_1}}^∞x^{−2}dx. So these terms add up to at most C(1+β²)‖B‖_{C²}2^{−K_1}.
For m = 0 put x = e^v/s, ℓ = ln(1/s): ĝ(s) = s^{−1−iy}∫B(v+ℓ)Ψ(v)dv, Ψ(v) = e^{(1+iy)v}e(−e^v). Let Θ(v) = ∫_{−∞}^vΨ = ∫_0^{e^v}u^{iy}e(−u)du. For v ≤ 0, |Θ(v)| ≤ e^v. For v > 0, Θ(v) = M−T(v), where M = ∫_0^∞u^{iy}e(−u)du = Γ(1+iy)(2πi)^{−1−iy} (Abel means; the integral over the ray u ∈ −iℝ₊) and T(v) = e^{iyv}e(−e^v)/(2πi)+O((1+|y|)e^{−v}). Integration by parts gives
 ∫B(v+ℓ)Ψdv = −∫B′(v+ℓ)Θdv = M·B(ℓ)+∫_{v>0}B′(v+ℓ)T(v)dv−∫_{v<0}B′(v+ℓ)Θ(v)dv.
In the second term one more integration by parts (the phase e^v has the derivative e^v) gives at most C(1+β)(|B′(ℓ)|+∫_{v>0}(|B′|+|B″|)(v+ℓ)e^{−v}dv); the third is at most ∫_{v<0}|B′(v+ℓ)|e^vdv. Now |M|² = (2π)^{−2}|Γ(1+iy)|²e^{πy} = (2π)^{−2}·2πy/(1−e^{−2πy}) = (h(−y)/2π)². [|(2πi)^{−1−iy}| = (2π)^{−1}e^{πy/2}, |Γ(1+iy)|² = πy/sinh πy.] So |f_0(½−s)| ≤ s^{−1}(h(−y)B(ℓ)/2π+err(ℓ)) with ∫err dℓ ≤ C(1+β²)(‖B′‖₁+‖B″‖₁), and ds/s = dℓ. The two ends give the factor 2. ∎
*Sign.* The drift −β (gaps slightly below 1) gives y → −πβ at t = +½, so e^{πy/2} and |Γ| both decrease: h(πβ) ≈ (2π²β)^{1/2}e^{−π²β}. With +β one gets h(−πβ) ≥ 1. The value of M is evaluated only at s ≤ 2^{−K_1}.

**Lemma 2 (rounding).** Let b_k be numbers with b(x), |xb′(x)|, |x²b″(x)| ≤ b_k on [2^k,2^{k+1}]. Then ∫_I|E_k| ≤ Cβ²·b_k·ln(2D_k)·ln(2n_k)/n_k ≤ Cβ²b_k·k·ln(2n_k)/n_k.
*Proof.* Fix t ∈ I, τ = t−½; then (−1)^ne(nt) = e(nτ), and τ runs once through ℝ/ℤ. Write n = lD+r, D = D_k, n_k ≤ l < 2n_k, 0 ≤ r < D: E_k = Σ_le(lDτ)S_l, S_l = Σ_{r<D}α_l(r/D)e(rτ), α_l(ρ) = b((l+ρ)D)·[e(−βt ln(lD))−e(−βt ln((l+ρ)D))]. The function α_l is bounded by Cb_kβ/l and has a total variation of at most Cb_kβ/l on [0,1]; α_{l+1}−α_l is bounded by Cb_kβ²/l², and so is its variation. By Abel summation in r, |S_l| ≤ Cb_k(β/n_k)min{D,1/‖τ‖} and |S_{l+1}−S_l| ≤ Cb_k(β²/n_k²)min{D,1/‖τ‖}. By Abel summation in l,
 |E_k| ≤ Cb_k(β²/n_k)·min{D,1/‖τ‖}·min{n_k,1/‖Dτ‖}.
On the interval of length 1/D around j/D, |j| ≤ D/2, the first minimum is at most CD/(1+|j|), and the integral of the second one is (2+2ln(n_k/2))/D. Sum over j. ∎
(The estimate holds for each fixed t, so it does not matter that the phases depend on t.)

**Lemma 3 (removed frequencies).** ∫_I|R| ≤ (2Σ_{n∈H}b(n)²)^{1/2} ≤ (2Σ_kn_kb_k²)^{1/2}.
*Proof.* The λ_n, n ∈ H, are 1-separated (their gaps are at least D_k−β/n_k ≥ 3). The inequality of Montgomery and Vaughan gives ∫_I|R|² ≤ (1+1)Σ_Hb(n)². ∎

**Conclusion.** Let δ ∈ (0,1). Choose β with h(πβ)/π ≤ δ/8. For u = κ ln 2 let B(u) = 1/(κ ln κ) for K_1+1 ≤ κ ≤ K_0−1, continued smoothly to 0 in one unit of κ at both ends (positive inside, with derivatives of the size of the values nearby). Then ‖B′‖₁, ‖B″‖₁, ‖B‖_{C²} are bounded, b_k = C/(k ln k) is admissible in Lemma 2, and S := Σb(n)/n = ∫B+O(1) = ln 2·lnln K_0+O_{K_1}(1) → ∞ as K_0 → ∞. Let n_k be the power of 2 in [Ak ln k,2Ak ln k), A = A(β,δ) large; K_1 is so large that 2β+1 ≤ n_k ≤ 2^{k−2} and ln(2n_k) ≤ 3ln k. Then
- Lemma 1: ∫|f_0| ≤ (δ/8)(1+o(1))S+C_β, with o(1) → 0 for K_1 → ∞;
- Lemma 2: Σ_k∫|E_k| ≤ Cβ²Σ_kb_k·3k ln k/(Ak ln k) ≤ (C′β²/A)S+C ≤ (δ/8)S+C;
- Lemma 3: ∫|R| ≤ (2Σ_k2Ak ln k·C/(k ln k)²)^{1/2} ≤ (C″A·S+C)^{1/2} = o(S).
The removed terms have Σ_Hb(n)/n ≤ Σ_kn_kb_k2^{−k} ≤ C. So for large K_0: ∫_I|f| ≤ (δ/2)S ≤ δΣ_{n∉H}b(n)/n ≤ δΣ|a_j|/j (if terms with b(n) = 0 are left out, all a_j ≠ 0; the remaining set is a set of consecutive n without H, so the gaps are not changed). ∎

*Why it had to be like this.* The three costs are main term e^{−π²β}S, rounding β²Σb_k·k ln n_k/n_k, removal (Σn_kb_k²)^{1/2}. By Cauchy–Schwarz (Σb_k)² ≤ Σk ln k·b_k²·Σ1/(k ln k); so the choice b_k = 1/(k ln k) is forced by these estimates, and the gain is only 1/(lnln K_0)^{1/2}, N = 2^{K_0}.

*Where the mass goes (searcher A).* Beyond the end point, s = ½−t < 0, the same formula gives |f_0(½+|s|)| ≈ h(−πβ)b(1/|s|)/(2π|s|) with h(−πβ) ≈ (2π²β)^{1/2}: the mass in L¹ is there, but outside of I. For the positive drift +β it is inside. So the drift makes the singularities at ±½ one-sided, and for Δ > 1 there is no contradiction.

*Tests (own programs of searcher A).* 2∫_0^{1/2}|E_k|ds with b = 1, β = 1, k = 12: 1.080, 0.565, 0.285, 0.139, 0.0650, 0.0290 for n_k = 8, 16, 32, 64, 128, 256; divided by k·ln(2n_k)/n_k this is 0.260, 0.217, 0.183, 0.152, 0.125, 0.099 (for k = 10: 0.247, 0.200, 0.161, 0.126, 0.093, 0.061). The coordinator found with a third program, β = ½ and n_k = 4, 16, 64: 0.846, 0.227, 0.050 for k = 10 and 1.243, 0.368, 0.096 for k = 14, that is, growth in k not faster than linear.

## Part III. A third proof, shorter and with a better growth: weights 1/log n, no octaves (searcher D)

He found this construction between 17:35 and 17:56 PT, before he had seen Part I, while he was working on a proof of the opposite; it was written down at 18:19 PT. The coordinator derived every step again (18:26 PT): no gap. The idea is the same (drift −B log n, jumps, one removed term per jump). Different are the coefficients a_n = (−1)ⁿ/log n, the number of jumps (about Bk/ε in [2^k,2^{k+1})), and the estimate for the jumps (large sieve on dyadic shells, no arithmetic progressions). Here Σ|a_j|/j is about log log N, not log log log N. **For a paper this version is the simplest one.**

**Theorem N′.** *For every c > 0 there are real numbers λ_1 < … < λ_N with λ_{j+1}−λ_j ≥ 1 and real a_j ≠ 0 with ∫_I|Σa_je(λ_jt)|dt < cΣ|a_j|/j. More exactly, for the sets below limsup_{N→∞}∫_I|f|/Σ(|a_j|/j) ≤ C[B^{1/2}e^{−(3/4)π²B}+(Bε)^{1/2}].*

Notation: I = [−½,½], e(x) = e^{2πix}, log = natural logarithm, u(x) = 1/log x, L = log log N. C = absolute constants ≥ 1, C_1 = constants that depend only on B, ε, n_0.

**Large sieve (LS).** If ν_r are real with |ν_r−ν_s| ≥ δ for r ≠ s, then ∫_A|Σc_re(ν_rt)|²dt ≤ (|A|+1/δ)Σ|c_r|² for every interval A (majorant of Beurling and Selberg).

### Construction

Let B ≥ 1, 0 < ε ≤ 1, and let n_0 ≥ 3 be an integer that is large depending on B and ε. Let
 n_{i+1} = n_i+ℓ_{i+1}, ℓ_{i+1} = ⌊εn_i/(B log n_i)⌋ (i ≥ 0), N = n_M, β_i = B log n_i, η_{i+1} = β_{i+1}−β_i.
ℓ_{i+1} is non-decreasing in i, 2 ≤ ℓ_{i+1} ≤ n_i, ℓ_{i+1} ≥ εn_i/(2B log n_i), and
 (1) η_{i+1} = B log(1+ℓ_{i+1}/n_i) ≤ ε/log n_i ≤ 1.
Λ = {n−β_i: n_i < n < n_{i+1}, 0 ≤ i < M}. The gaps are 1, and 2−η_{i+1} ≥ 1 at n = n_{i+1}. So Λ is 1-separated. Let
 f(t) = Σ_{i<M}Σ_{n_i<n<n_{i+1}}a_ne((n−β_i)t), a_n = (−1)^nu(n).
We use often: on [n_i,n_{i+1}] we have x ≤ 2n_i and log x ≤ 2log n_i, so Σ_ig(n_i) = Σ_i∫_{n_i}^{n_{i+1}}g(n_i)dx/ℓ_{i+1} with 1/ℓ_{i+1} ≤ 2B log n_i/(εn_i) ≤ 4B log x/(εx).

**The sum.** The rank of n−β_i in Λ is ≤ n. So S := Σ|a_λ|/r(λ) ≥ Σ_{n_0<n<N}1/(n log n)−Σ_{i≥1}1/(n_i log n_i) ≥ L−C_1, because Σ_i1/(n_i log n_i) ≤ Σ_i∫(2B/ε)dx/n_i² ≤ 8B/(εn_0).

**Decomposition.** f = F+E_2−E_1 with
 F(t) = Σ_{n_0≤n<N}a_ne((n−B log n)t), E_1(t) = Σ_{i<M}a_{n_i}e((n_i−β_i)t),
 E_2(t) = Σ_iΣ_{n_i≤n<n_{i+1}}a_n[e((n−β_i)t)−e((n−B log n)t)].
All coefficients are real, so ∫_I|g| = 2∫_0^{1/2}|g(½−s)|ds for g = f, F, E_1, E_2. Moreover (−1)^ne(n(½−s)) = e(−ns).

### Step 1: the removed terms, ∫_I|E_1| ≤ 4((B/ε)L)^{1/2}

The frequencies n_i−β_i have distances ℓ_{i+1}−η_{i+1} ≥ 1. By (LS) ∫_I|E_1|² ≤ 2Σ_iu(n_i)² ≤ 2Σ_i∫(2B/ε)dx/(n_i log n_i) ≤ (16B/ε)∫_{n_0}^Ndx/(x log x). ∎ (This is why u = 1/log n. With u = 1 the bound is of the order (B/ε)^{1/2}log N, which is not smaller than S.)

### Step 2: the jumps, ∫_{1/N}^{1/2}|E_2(½−s)|ds ≤ C(Bε)^{1/2}(1+L)

Let δ_n = B log(n/n_i) ∈ [0,η_{i+1}) for n_i ≤ n < n_{i+1}. Then e((n−β_i)t)−e((n−B log n)t) = e((n−β_i)t)(1−e(−δ_nt)), so
 E_2(t) = −Σ_{k≥1}((−2πit)^k/k!)G_k(t), G_k(t) = Σ_iΣ_{n_i<n<n_{i+1}}a_nδ_n^ke((n−β_i)t)
(δ_{n_i} = 0, so only frequencies of Λ occur). Let A_j = [2^{−j−1},2^{−j}]; the A_j with 1 ≤ j ≤ log_2N cover [1/N,½].

> **Claim.** ∫_{A_j}|G_k(½−s)|ds ≤ C(k+1)(Bε)^{1/2}/j for k ≥ 1, 1 ≤ j ≤ log_2N.

As |2πt|^k ≤ π^k and Σπ^k(k+1)/k! < ∞, the claim gives the bound for E_2 (Σ1/j ≤ 1+log(log_2N) ≤ C(1+L)).

*Proof.* Call the run i near if ℓ_{i+1} < 2^j, far if ℓ_{i+1} ≥ 2^j. The near runs come first; let X_j be the end of the last near run.

(a) *Near runs.* Let x be the beginning of the last near run. εx/(B log x) < 2^j+1, so X_j ≤ 2x ≤ 2^{j+2}(B/ε)log X_j. Also X_j ≥ 2^j: if there is a far run, the first one begins at X_j and 2^j ≤ ℓ ≤ X_j; otherwise X_j = N. By (1) δ_n^k ≤ δ_n ≤ ε/log n_i ≤ 2ε/log n. So
 Σ_{near}|a_nδ_n^k|² ≤ 4ε²Σ_{n_0≤n<X_j}log^{−4}n ≤ Cε²X_j/log⁴X_j ≤ CBε2^j/log³X_j ≤ CBε2^jj^{−3}.
By Cauchy–Schwarz and (LS) on I the near runs contribute ≤ |A_j|^{1/2}(2CBε2^jj^{−3})^{1/2} ≤ C(Bε)^{1/2}j^{−3/2}.

(b) *Far runs.* Let ψ(n) = u(n)δ_n^k on n_i ≤ n < n_{i+1}; ψ(n_i) = 0. Let q = e(−s). Then a_nδ_n^ke((n−β_i)(½−s)) = e(−β_i(½−s))ψ(n)q^n, and
 (1−q)Σ_{n_i≤n<n_{i+1}}ψ(n)q^n = Σ_{n_i<n<n_{i+1}}(ψ(n)−ψ(n−1))q^n−ψ(n_{i+1}−1)q^{n_{i+1}}.
Hence (1−q)·(far part of G_k)(½−s) = U_1(s)−U_2(s), where
 U_1 has the frequencies −(n−β_i), n_i < n < n_{i+1} (1-separated) and coefficients of modulus |ψ(n)−ψ(n−1)|;
 U_2 has the frequencies −(n_{i+1}−β_i) and coefficients of modulus ψ(n_{i+1}−1) ≤ u(n_i)η_{i+1}. Consecutive ones have the distance ℓ_{i+2}−η_{i+1} ≥ 2^j−1 ≥ 2^{j−1}.
(Here the factor e(β_is) is part of the exponentials. This is where real frequencies are used.) By (LS) on A_j, |A_j| = 2^{−j−1}:
 ∫_{A_j}|U_2|² ≤ 3·2^{−j}Σ_{far}u(n_i)²η_{i+1}².
For U_1: |ψ′| ≤ |u′|δ^k+ukδ^{k−1}B/x ≤ (k+1)u(n_i)η_{i+1}^{k−1}B/n_i, and B/n_i ≤ 2η_{i+1}/ℓ_{i+1} because log(1+x) ≥ x/2 on [0,1]. So |ψ(n)−ψ(n−1)| ≤ 2(k+1)u(n_i)η_{i+1}/ℓ_{i+1}. A far run gives fewer than ℓ_{i+1} terms, and ℓ_{i+1} ≥ 2^j, so
 ∫_{A_j}|U_1|² ≤ 2Σ_{far}4(k+1)²u(n_i)²η_{i+1}²/ℓ_{i+1} ≤ 8(k+1)²2^{−j}Σ_{far}u(n_i)²η_{i+1}².
By (1), and since far runs have n_i ≥ ℓ_{i+1} ≥ 2^j,
 Σ_{far}u(n_i)²η_{i+1}² ≤ ε²Σ_{far}log^{−4}n_i ≤ ε²Σ_{far}∫2B dx/(εn_i log³n_i) ≤ CBε∫_{2^j}^∞dx/(x log³x) ≤ CBεj^{−2}.
On A_j we have |1−q| ≥ 4s ≥ 2^{1−j}. So the far runs contribute at most
 2^{j−1}|A_j|^{1/2}(∫_{A_j}|U_1−U_2|²)^{1/2} ≤ 2^{j−1}·2^{−(j+1)/2}·C(k+1)2^{−j/2}(Bε)^{1/2}/j ≤ C(k+1)(Bε)^{1/2}/j. ∎

### Step 3: the smooth drift, ∫_{1/N}^{1/2}|F(½−s)|ds ≤ CB^{1/2}e^{−(3/4)π²B}(L+2)+C_1

F(½−s) = Σ_{n_0≤n<N}u(n)n^{iy}e(−ns), y = −2πB(½−s) ∈ [−πB,0].

(a) *Powers.* For 0 ≤ v ≤ ½, −πB ≤ y ≤ 0, N ≥ 2B, 1/N ≤ s ≤ ½:
 (2) |Σ_{n_0≤n<N}n^{−v+iy}e(−ns)| ≤ C(1+|y|)^{1/2}e^{−π|y|}(2πs)^{v−1}+C_1+CN^{−v}/s.
Let z = σ+2πis, σ → 0+. For |z| < 2π: Σ_{n≥1}n^{−v+iy}e^{−zn} = Γ(1−v+iy)z^{−1+v−iy}+Σ_{k≥0}ζ(v−iy−k)(−z)^k/k!, and here |z| → 2πs ≤ π, so the last series is O(1) uniformly in v, y, s (B fixed). In the limit |z^{−1+v−iy}| = (2πs)^{v−1}e^{πy/2} = (2πs)^{v−1}e^{−π|y|/2}, and |Γ(1−v+iy)| ≤ C(1+|y|)^{1/2}e^{−π|y|/2}. The terms n < n_0 are ≤ n_0. For the terms n ≥ N the phase φ(x) = −sx+(y/2π)log x has φ′ = −s−|y|/(2πx), monotone, **both parts with the same sign**, s ≤ |φ′| ≤ s+B/(2N) ≤ ¾. So φ′ has distance ≥ s/2 from ℤ, the sums Σe(φ(n)) are ≤ C/s (Kusmin–Landau), and partial summation with n^{−v}e^{−σn} gives CN^{−v}/s. ∎

(b) *The weight.* 1/log n = ∫_0^{1/2}n^{−v}dv+n^{−1/2}/log n. The second term gives a sum that is ≤ C_1s^{−1/2}: by (2) with v = ½ (and trivially for less than 1/s or 2B terms) the partial sums of n^{−1/2+iy}e(−ns) are ≤ C_1s^{−1/2}, and 1/log n decreases. This is integrable. For the first term integrate (2) over v: ∫_0^{1/2}(2πs)^{v−1}dv ≤ 1/(2πs log(1/2πs)) for 2πs < 1, ∫_0^{1/2}N^{−v}dv ≤ 1/log N. For s ≤ 1/8 we have |y| ≥ (3/4)πB, so (1+|y|)^{1/2}e^{−π|y|} ≤ CB^{1/2}e^{−(3/4)π²B}. With w = log(1/2πs)
 ∫_{1/N}^{1/8}ds/(2πs log(1/2πs)) = (1/2π)∫_{log(4/π)}^{log(N/2π)}dw/w ≤ (1/2π)(L+2), ∫_{1/N}^{1/2}ds/(s log N) ≤ 1.
For 1/8 ≤ s ≤ ½ (2) gives |F| ≤ C_1. ∎

### Conclusion

For 0 < s < 1/N use |f| ≤ Σ_{n<N}u(n) ≤ C_1+CN/log N; this part of the integral is ≤ C_1. Together
 (3) ∫_I|f| ≤ [CB^{1/2}e^{−(3/4)π²B}+C(Bε)^{1/2}]L+4((B/ε)L)^{1/2}+C_1, S ≥ L−C_1.
Let M → ∞ with B, ε, n_0 fixed (so L → ∞):
 (4) limsup ∫_I|f|/S ≤ C[B^{1/2}e^{−(3/4)π²B}+(Bε)^{1/2}].
Choose B large, then ε small. ∎

### Remarks

1. *Comparison with Theorem N.* In the k-th octave there are about Bk/ε jumps here, k log k/c_0 there. Both numbers n_k satisfy the two conditions that the method needs: k/n_k small (jumps) and Σ1/n_k = ∞ (removed terms: Σb_k ≤ (Σn_kb_k²)^{1/2}(Σ1/n_k)^{1/2}). S ≈ log log N here, log log log N there.
2. *Rate (a remark; not written out, not checked).* With B ≈ π^{−2}log L and ε = L^{−1/2} the bound (3) gives a ratio ≤ C(log log N)^{−1/4}(log log log N)^{1/2}, if C_1 is estimated by e^{π²B/2} and by the L² norm of the first n_0 terms. On an interval of length 1+1/N the integral grows by at most Σ|a_j|/N → 0; so the same bound holds for Nazarov's constant at Δ = 1+1/N. The lower bound of the sheet is c(Δ−1)³.

## Part IV. Theorem S (searcher B): sets without small downward changes of the coset; the inequality holds

**Status.** Own; found by searcher B (18:00 PT). The coordinator derived every step S1–S6 again (18:11 PT): no gap. (S3) is trivial for D ≤ 2; for D ≥ 2 the path in its proof has bounded hyperbolic length. A hostile check by searcher D (18:46 PT), who derived every line again, found no gap; his additions are at the end. Lemma 1 is the one of `notes_L.md`. Together with Theorem N this shows where the border is: what is dangerous are *small downward* changes of the coset.

> **Theorem S.** Let 0 < η ≤ ½. There is C(η) with the following property. Let Λ = {λ_1 < … < λ_N} be 1-separated, and suppose that for all λ < λ′ in Λ the fractional part of λ′−λ lies in [0,1−η]. Then for all a ∈ ℂ^N
>  Σ_j|a_j|/(1+λ_j−λ_1) ≤ C(η)∫_{−1/2}^{1/2}|Σ_ja_je(λ_jt)|dt.
> If λ_j−λ_1 ≤ Qj for all j, then Σ_j|a_j|/j ≤ (Q+1)C(η)∫_I|f|.

The hypothesis holds if Λ lies in finitely many cosets of ℤ with mutual distances ≥ η. **For every 1-separated Λ ⊂ ℤ∪(½+ℤ) (η = ½) the constant in the first inequality is absolute: no condition on runs, lengths, holes, gaps.** For the weights 1/j of the question one needs λ_j−λ_1 ≤ Qj. (Theorems R and E restrict the lengths of the runs.)

**Idea.** F = Σ_λ(ε_λ/λ)G_λ with Mordell's functions G_λ interpolates exactly. It is not bounded, but its BMO norm is ≤ C(η), because Mordell's jump measures do not concentrate (a Herglotz function whose argument stays below (1−c)π grows at most like a power 1−c). Near ±½ the low frequencies of F are small. On each Whitney interval of I one can then use the duality of H¹ and BMO, because f has only positive frequencies. No damping, no windows of fixed size.

### Proof

Let λ_1 = 1 (translation). C, c > 0 depend only on η. BMO and H¹ are those of ℝ.

**S1. Mordell's functions.** Fix λ_0 ∈ Λ. Add to Λ−λ_0 the points −(n+½), n_0 ≤ n ≤ n_1, n_0 = ⌈λ_0−½⌉ (they are ≤ λ_1−λ_0−1 = −λ_0), n_1 ≥ λ_N large. In the resulting 1-separated set … < x_{−1} < 0 < x_1 < … let μ_r = ⌊x_r⌋ (r > 0), μ_r = −⌊|x_r|⌋ (r < 0). Lemma 1 of `notes_L.md` gives ν_s ≥ 0, Σν_s = 1−1/A_0, and the function
 G_{λ_0}(t) = e(−λ_0t)[1−Σ_sν_s(−1)^{μ_s}e(−μ_st)], t ∈ ℝ,
with |G_{λ_0}| ≤ 2 on ℝ, ∫_IG_{λ_0}(t)e(λt)dt = δ_{λλ_0} for λ ∈ Λ. Let ν^{λ_0} = Σ_sν_sδ_{λ_0+μ_s}, a positive measure of mass < 1 (the "jumps").

**S2. Tails and ends.** Π(ρ)² ≤ ∏_{n=n_0}^{n_1}(1+ρ²/(n+½)²)/(1+ρ²/n²). With q(x) = 2ρ²/(x(x²+ρ²)) (decreasing) the logarithm of the n-th factor is −∫_n^{n+1/2}q ≤ −½∫_n^{n+1}q, so Π(ρ) ≤ (1+ρ²/n_0²)^{−1/4}(1+ρ²/(n_1+1)²)^{1/4} ≤ C(λ_0/ρ)^{1/2} for λ_0 ≤ ρ ≤ n_1+1. By Lemma 1
 (S2a) ν^{λ_0}{x: |x−λ_0| ≥ ρ} ≤ C(λ_0/ρ)^{1/2} for all ρ ≥ λ_0 (it is 0 for ρ > n_1);
 (S2b) |G_{λ_0}(±(½−s))| ≤ C(λ_0s)^{1/3}+C(λ_0/n_1)^{1/2} for 0 ≤ s ≤ 1/λ_0 (take ρ = min(λ_0^{1/3}s^{−2/3},n_1+1) in 5Π(ρ)+2πρs).

**S3. No concentration.** *There is c = c(η) ∈ (0,½] such that for every interval R with |R| ≥ 1 and D := dist(λ_0,R) ≥ |R|/2*
 (S3) ν^{λ_0}(R) ≤ C(|R|/D)^c.
*Proof.* Let R lie on the right of λ_0 (the other case is symmetric); R−λ_0 ⊂ [D,3D]. Let
 N_+(z) = ∏_{r>0}(1−z/x_r)/(1−z/μ_r), N_−(z) = ∏_{r<0}(1−z/x_r)/(1−z/μ_r); N_+N_− = xR(x)/A_0 = 1/A_0+Σν_sμ_s/(μ_s−x).
 For Im z > 0 the argument of (x_r−z)/(μ_r−z) is the angle under which [μ_r,x_r] is seen from z. The intervals [μ_r,x_r], r > 0, are disjoint. So 0 ≤ arg N_+ ≤ π in ℂ_+, N_+ = N_+(∞)+Σσ_s/(μ_s−z) with σ_s ≥ 0, N_+(∞) ≥ 0. As 0 < N_−(x) ≤ 1 for x > 0, ν_sμ_s = N_−(μ_s)σ_s ≤ σ_s. So ν^{λ_0}(R) ≤ D^{−1}σ(R−λ_0).
 By hypothesis x_r−⌊x_r⌋ ≤ 1−η, and every [n,n+1) contains at most one x_r. So the complement of E = ∪_{r>0}[μ_r,x_r] has measure ≥ η in every [n,n+1). For y ≥ ½ the Poisson kernel y/(π((x−u)²+y²)) varies by at most a factor 6 on [n,n+1). Hence arg N_+(z) = π·(harmonic measure of E at z) ≤ (1−c)π for Im z ≥ ½, c = η/6.
 So W(ζ) = N_+(ζ+i/2)^{1/(1−c)} maps ℂ_+ into the closed upper half-plane, and by Schwarz–Pick |∇log|W|| ≤ |W′|/|W| ≤ |W′|/Im W ≤ 1/Im ζ (trivial if W is constant). Moreover |N_+(iρ)| = ∏_{r>0}[(1+ρ²/x_r²)/(1+ρ²/μ_r²)]^{1/2} ≤ 1. Let y = |R| ≥ 1 and x ∈ R−λ_0. Going from iD horizontally to x+iD and then vertically to x+i(y−½) one gets |W(x+i(y−½))| ≤ CD/y, i.e. |N_+(x+iy)| ≤ (CD/y)^{1−c}. Finally Im N_+(x+iy) = Σσ_sy/((μ_s−x)²+y²) ≥ σ(R−λ_0)/(2y), so σ(R−λ_0) ≤ 2y(CD/y)^{1−c} ≤ C′D(y/D)^c. ∎

**S4. The function F.** J_k = {λ ∈ Λ: 2^k ≤ λ < 2^{k+1}}, k ≥ 0. For |ε_λ| = 1 let F_k = Σ_{λ∈J_k}(ε_λ/λ)G_λ, F = Σ_kF_k. Then |F_k| ≤ 2(2^k+1)/2^k ≤ 4 on ℝ and **∫_IF(t)e(λt)dt = ε_λ/λ for all λ ∈ Λ.** F_k(t) = ∫e(−xt)dγ_k(x) with |γ_k| ≤ Γ_k := Σ_{λ∈J_k}λ^{−1}(δ_λ+ν^λ), Γ_k(ℝ) ≤ 4. For an interval R of length r, 1 ≤ r ≤ 2^k,
 (S4) Γ_k(R) ≤ C(r/2^k)^c:
the λ ∈ J_k at distance < r/2 from R are at most 2r+1; for the others use (S3) and Σ_{λ∈J_k}2^{−k}(r/dist(λ,R))^c ≤ C2^{−k}r^c(2^k)^{1−c}.

**S5. BMO.** *For every m, F_{≥m} := Σ_{k≥m}F_k has ‖F_{≥m}‖_{BMO(ℝ)} ≤ C.* Let Q be an interval, |Q| = 1/r. If r ≥ 1 and 2^k ≤ r: for t,t′ ∈ Q
 |F_k(t)−F_k(t′)| ≤ ∫min(2,2π|x|/r)dΓ_k(x) ≤ C2^k/r+CΣ_{λ∈J_k}λ^{−1}∫min(1,|x−λ|/r)dν^λ(x) ≤ C(2^k/r)^{1/3}
by (S2a), splitting at |x−λ| = λ^{1/3}r^{2/3}. If r ≥ 1 and 2^k > r: with a majorant ψ ≥ 1_Q, ψ̂ supported in [−r,r], |ψ̂| ≤ C/r,
 |Q|^{−1}∫_Q|F_k|² ≤ CΣ_iΓ_k([ir,(i+1)r))² ≤ C·max_iΓ_k([ir,(i+1)r))·Γ_k(ℝ) ≤ C(r/2^k)^c.
The sum over k of the oscillations and of the L² means is ≤ C. If |Q| > 1, cover Q by intervals of length 1 and use the second estimate for all k. ∎

**S6. Whitney decomposition.** Let 1 = Σ_Qφ_Q on (−½,½), φ_Q ∈ C_c^∞(−½,½), 0 ≤ φ_Q ≤ 1, φ_Q(t) = φ^{(Q)}((t−t_Q)/ℓ_Q) with φ^{(Q)} from a bounded set of C_c^∞(−1,1), ℓ_Q ∈ {2^{−j}}, dist(t,{±½}) ∈ [ℓ_Q/4,4ℓ_Q] on supp φ_Q if ℓ_Q is not maximal, and at most C of the Q for each ℓ_Q. Choose ε_λ with ε_λa_λ = |a_λ| and let S = Σ|a_λ|/λ. By S4, S = ∫_IFf = Σ_Q∫Ffφ_Q (F, f bounded). Let H ≥ 4 be a power of 2, to be chosen depending on η. For fixed Q let F = F_<+F_>, F_> = Σ_{2^k>H/ℓ_Q}F_k.
 (a) **|F_<| ≤ C(H) on supp φ_Q:** for 2^k ≤ 1/ℓ_Q by (S2b) |F_k| ≤ C(2^kℓ_Q)^{1/3}+C(2^k/n_1)^{1/2}, summable; the remaining ≤ log_2H+1 terms are ≤ 4 each. So |∫F_<fφ_Q| ≤ C(H)∫|f|φ_Q.
 (b) **Low frequencies of F_>.** Let m ∈ C_c^∞(−½,½) be even, m = 1 on [−¼,¼], and let 𝓛 be the Fourier multiplier m(ξℓ_Q/H). For λ ≥ 2^k > H/ℓ_Q the exponential e(−λt) is annihilated, and by (S3) with R = [−H/2ℓ_Q,H/2ℓ_Q] (|R| ≥ 1, dist(λ,R) ≥ λ/2 ≥ |R|/2) |𝓛F_>| ≤ CΣ_{2^k>H/ℓ_Q}(H/(ℓ_Q2^k))^c ≤ C. So |∫(𝓛F_>)fφ_Q| ≤ C∫|f|φ_Q.
 (c) **The main part.** ∫((1−𝓛)F_>)fφ_Q = ∫F_>h_Q, h_Q := (1−𝓛)(fφ_Q), a Schwartz function with ‖h_Q‖_1 ≤ C∫|f|φ_Q. The Fourier transform of fφ_Q is Σ_λa_λφ̂_Q(ξ−λ). For ξ < 0 the factor 1−m(ξℓ_Q/H) vanishes unless ξ ≤ −H/4ℓ_Q; then |ξ−λ|ℓ_Q ≥ H/4+λℓ_Q. So the part P_−h_Q with negative frequencies has (rescale by ℓ_Q; the symbol is smooth) ‖P_−h_Q‖_1 ≤ Cℓ_QΣ_λ|a_λ|(H+λℓ_Q)^{−2}. As the Hilbert transform of h is −i(h−2P_−h), ‖h_Q‖_{H¹} ≤ C∫|f|φ_Q+Cℓ_QΣ_λ|a_λ|(H+λℓ_Q)^{−2}. By Fefferman's inequality (F_> is bounded) and S5, |∫F_>h_Q| ≤ C‖h_Q‖_{H¹}.
 **Sum over Q:** Σ_Qℓ_Q(H+λℓ_Q)^{−2} ≤ CΣ_{j≥0}2^{−j}(H+λ2^{−j})^{−2} ≤ C/(Hλ). Hence S ≤ C(H)∫_I|f|+(C(η)/H)·S. With H ≥ 2C(η): S ≤ 2C(H)∫_I|f|. Since λ = 1+λ−λ_1, this is the theorem. ∎

### Comments
1. Only the pairs λ < λ′ with λ′−λ slightly **below** an integer are excluded; small upward changes of the coset are allowed. In Theorem N all changes are small and downward.
2. It is enough that for each λ_0 the exceptional λ (fractional part of |λ−λ_0| in (1−η,1)) leave free in every interval of a fixed length ℓ_0 a set of measure ≥ η (replace ½ by ℓ_0 in S3); then C = C(η,ℓ_0). So a counterexample must contain, for all ℓ_0 and η, two stretches of length ≥ ℓ_0 without free places, the higher one in a coset lower by less than η.
3. C(η) from this proof: BMO norm ≤ C/c with c = η/6, H ≈ C/c.

### Additions of the hostile reader

*The constant.* The proof gives C(η) ≤ C/η with an absolute C: in S3 the constants are absolute and c = η/6; the constants in S6(a) and (c) depend neither on η nor on H; η enters only through ‖F_>‖_{BMO} ≤ C/c and through (b); H = C/c, so C(η) ≤ C(log(1/c)+1/c).

*Comparison with Theorem 5 of `targets/mps-critical-length-2/constructor_A4.md` (the residues of nλ, for some n ≥ 1, lie in an arc shorter than ½).*

- *Covered by S and not by A4:* sets whose residues **rise** with λ through an arc of length ≥ ½ (up to 1−η) in arbitrarily many small steps, for instance runs in the cosets θ_1 < θ_2 < … < θ_m of [0,½], in this order, with m → ∞: the constant of S is absolute, and for every n the residues of nλ fill an arc of length ≥ ½. (Also: the constant for m cosets with distances ≥ η is ≤ C/η; the one of A4 is not explicit in m.)
- *Covered by A4 and not by S:* sets whose residues lie in short arcs around the points of (1/n)ℤ **in arbitrary order**, for instance ℤ∪(θ+ℤ) uniformly for θ → 0: the downward change −θ makes C(η) with η ≤ θ useless, and A4 with n = 1 gives a constant that does not depend on θ.

*C(η) must tend to ∞ for η → 0.*

The sets of `constructor_A5.md` (same target) with integers R_k have differences in (1/(2jk))ℤ for blocks j ≤ k ≤ K; so they satisfy the hypothesis of S with η = 1/(2K²), λ_j−λ_1 ≤ 3j, and the quotient there is ≤ C_κ(log K)^{−(1−κ)/2}. Hence C(η) ≥ c_κ(log(1/η))^{(1−κ)/2} for every κ > 0.

*Remarks on the wording.*

1. S3: say that the path goes upwards if D < |R|−½. 2. S5: say that for 2^k ≤ r < λ the bound is trivial. 3. S6(a): the ≤ 5 values of k near log_2(1/ℓ_Q). 4. (S3) for the left side: mention η ≤ ½.

## Part V. The border: a criterion with a sharp exponent, a lower bound for all 1-separated sets, and intervals of length 1+δ (searcher D)

**Status.** Own; found by searcher D (18:50 PT). The coordinator derived every step again (18:53 PT): Lemma 2 with the harmonic conjugate, Proposition 3, Theorem 1, the corollaries, Proposition 4 (with Section 4 of the project's `constructor_A5.md`, read and derived again for this purpose; it holds for all shifts R_b, because it uses only |u_k| and |v_k|), and Theorem 5: no gap. A hostile reader then derived every step again, together with Sections 2–4 of `constructor_A5.md`*, and tested the lemmas with own programs (19:17 PT): no gap. His four small corrections are entered in the text below (marked [R1]–[R4]); his additions are at the end of this part. The inequalities of Theorems 1 and 5 themselves were not tested numerically. The scheme (a function in BMO, Whitney intervals, H¹) is that of Part IV. Files marked with * are in `targets/mps-critical-length-2`.

**What is proved.** I = [−½,½]; S = Σ_j|a_j|/(1+λ_j−λ_1); C, c are absolute constants. For all finite 1-separated sets and all complex a_j:
1. *Theorem 1 (criterion).* S ≤ C(1+𝔄)^{1/2}∫_I|f|, where 𝔄 is a sum over the octaves of the concentration of Mordell's jump measures.
2. *Corollary 1 (all 1-separated sets).* S ≤ C(1+K)^{1/2}∫_I|f|, K = number of octaves that contain elements of Λ−λ_1+1. So for N frequencies with λ_j−λ_1 ≤ Qj: **∫_I|f| ≥ c_Q(log N)^{−1/2}Σ|a_j|/j.** Before: c/log N (Ingham).
3. *Corollary 2.* Theorem S with C(η) ≤ Cη^{−1/2} (before: C/η).
4. *Corollary 3 .* If Λ loses the coherence with λ+ℤ at the distance 2^k/n_k from the λ of the k-th octave (precisely: (8)), then S ≤ C(1+Σ_k1/n_k)^{1/2}∫_I|f|.
5. *Proposition 4 (sharp).* For the sets of `constructor_A5.md`* (n_k = ⌈k(log k)^κ⌉ jumps in the k-th block) the best constant lies between c(1+M)^{−1/2} and C_κM^{−1/2}, M = Σ_k1/n_k.
6. *Theorem 5 (length 1+δ).* ∫_{|t|<(1+δ)/2}|f| ≥ c(log(4/δ))^{−1/2}·S for 0 < δ ≤ 1. Before: c(log(4/δ))^{−3} (`constructor_A7.md`*). [R4: the bounds that are powers of δ, δ^{15/2} and δ^{7+η} in the literature and δ³ in `paper/mps-critical-length`, are for the weights 1/j. For sets with large gaps these are larger than the weights here. So the comparison is fair only if λ_j−λ_1 ≤ Qj.]

Not proved: rank weights 1/j for sets with arbitrary gaps; any bound of the order (log log N)^{−C} for all sets.

---

### 0. Notation, and what is used

Λ is finite and 1-separated, λ_1 = 1 (translation), so 1+λ_j−λ_1 = λ_j. J_k = Λ∩[2^k,2^{k+1}), k ≥ 0. f = Σa_λe(λ·).

For every λ ∈ Λ choose a finite 1-separated set Λ(λ) ⊃ Λ: it contains the points λ−(n+½), ⌈λ−½⌉ ≤ n ≤ n_1, and no other points below λ_1; between and above the elements of Λ points may be added; all points have distance ≤ n_1+½ from λ; n_1 ≥ λ_N is large. Choose integers μ_r for Λ(λ)−λ as in Lemma 1, with μ = −n for the point −(n+½). Lemma 1 gives G_λ, the positive measure ν^λ (jumps at λ+μ_r), ν^λ(ℝ) < 1, and Π_λ(ρ) ≤ 1, decreasing in ρ. From S1 and S2 of Theorem S:
 (1) |G_λ| ≤ 2 on ℝ, ∫_IG_λ(t)e(μt)dt = δ_{λμ} for μ ∈ Λ, G_λ(t) = e(−λt)−∫(±1)e(−xt)dν^λ(x);
 (2) ν^λ{|x−λ| ≥ ρ} ≤ 2Π_λ(ρ), and Π_λ(ρ) ≤ C(λ/ρ)^{1/2} for λ ≤ ρ ≤ n_1+1;
 (3) |G_λ(±(½−s))| ≤ C(λs)^{1/3}+C(λ/n_1)^{1/2} for 0 ≤ s ≤ 1/λ.

### 1. The low end

**Lemma 2.** ν^λ([−h,h]) ≤ C(h/λ)^{1/2} for all λ ∈ Λ and h ≥ 1.

*Proof.* Let h ≤ λ/2 (otherwise trivial). Let u_r = |x_r|, m_r = |μ_r| for the points on the left of λ, E = ∪[m_r,u_r] (disjoint), N(z) = ∏_r(1−z/u_r)/(1−z/m_r). As in S3, arg N(x+iy) = ∫_E y du/((x−u)²+y²) ∈ [0,π] for y > 0, N(z) = N(∞)+Σσ_r/(m_r−z) with σ_r ≥ 0, ν^λ({λ−m_r}) ≤ σ_r/m_r, |N(iy)| ≤ 1. The jumps in [−h,h] have m_r ∈ [λ−h,λ+h], so m_r ≥ λ/2 and
 ν^λ([−h,h]) ≤ (2/λ)σ([λ−h,λ+h]) ≤ (2/λ)·2h·Im N(λ+ih) ≤ (4h/λ)|N(λ+ih)|.
It remains to show |N(λ+ih)| ≤ C(λ/h)^{1/2}. Let N = e^{U+iV}, V = arg N. By the equations of Cauchy and Riemann ∂_xU = ∂_yV, ∂_yU = −∂_xV.
*From iλ to λ+iλ:* |∂_yV(x+iλ)| = |∫_E((x−u)²−λ²)/((x−u)²+λ²)²du| ≤ 1/λ, because the positive and the negative part of this kernel have the integral 1/λ each. So U grows by at most 1.
*From λ+iλ down to λ+ih:* U(λ+ih)−U(λ+iλ) = ∫_h^λ∂_xV(λ+iy)dy, and
 ∂_xV(λ+iy) = ∫_E2y(u−λ)/((u−λ)²+y²)²du ≤ ∫_{E∩(λ,∞)}g_y(u−λ)du, g_y(v) = 2yv/(v²+y²)².
**On (λ,∞) the set E consists only of the intervals [n,n+½] of the added points** (the elements of Λ have u ≤ λ−1). [R1: the first of these intervals can contain λ; so continue g_y by 0 to v < 0, it stays continuous.] So the last integral is ≤ ½∫_0^∞g_y+¼Var(g_y) ≤ 1/(2y)+C/y². Integrate over y ∈ [h,λ], h ≥ 1: U grows by at most ½log(λ/h)+C. ∎

Let Γ_k = Σ_{λ∈J_k}λ^{−1}(δ_λ+ν^λ), a positive measure with Γ_k(ℝ) ≤ 4. Let A_0 = {|x| < 1}, A_j = {2^{j−1} ≤ |x| < 2^j}. Then
 (4) Γ_k(A_j) ≤ C2^{−|j−k|/2} for all j, k ≥ 0:
for j ≤ k by Lemma 2 (h = 2^j; and λ ∉ A_j), for j ≥ k+3 by (2) with ρ = 2^{j−2} ≥ 2^{k+1}, otherwise trivially. **So Γ_k lives on |x| ≈ 2^k, for every 1-separated set.**

### 2. Orthogonality of the octaves

For r ≥ 1 let M_k(r) = sup{Γ_k(R): R an interval of length r} (≤ 4), and
 (5) 𝔄 = 𝔄(Λ) = sup_{r≥1}Σ_{k: 2^k>r, J_k≠∅}M_k(r).
[R3: 𝔄, and Π_k, W_k below, depend on the choice of the sets Λ(λ) and of the integers μ_r, not only on Λ. Theorem 1 and Corollary 3 hold for every choice.]

**Proposition 3.** Let r ≥ 1, R_i = [ir,(i+1)r). Then Σ_{i∈ℤ}(Σ_{k: 2^k>r}Γ_k(R_i))² ≤ C(1+𝔄).

*Proof.* By Minkowski's inequality in ℓ²(ℤ) the square root of the left side is ≤ Σ_{l∈ℤ}T_l, T_l² = Σ_i(Σ_{k: 2^k>r}Γ_k(R_i∩A_{k+l}))². Fix l.
*The k with 2^{k+l} ≤ r < 2^k.* There are at most |l|+1 of them (l < 0), A_{k+l} ⊂ R_{−1}∪R_0, and Γ_k(A_{k+l}) ≤ C2^{−|l|/2}. Their part of T_l is ≤ C(|l|+1)2^{−|l|/2}.
*The k with 2^{k+l} > r.* Each R_i meets at most 3 of the sets A_j with 2^j > r. So their part of T_l² is at most 3Σ_kΣ_iΓ_k(R_i∩A_{k+l})² ≤ 3Σ_kM_k(r)Γ_k(A_{k+l}) ≤ C2^{−|l|/2}𝔄.
Sum over l. ∎

### 3. The criterion

**Theorem 1.** Σ_{λ∈Λ}|a_λ|/λ ≤ C(1+𝔄(Λ))^{1/2}∫_I|f| for all a.

*Proof.* Let |ε_λ| = 1, ε_λa_λ = |a_λ|, F_k = Σ_{λ∈J_k}(ε_λ/λ)G_λ, F = ΣF_k. By (1) |F_k| ≤ 4 on ℝ, ∫_IFf = S, and F_k(t) = ∫e(−xt)dγ_k(x) with |γ_k| ≤ Γ_k.

**(a) BMO.** *‖Σ_{k≥m}F_k‖_{BMO(ℝ)} ≤ CY for all m, Y := (1+𝔄)^{1/2}.* Let |Q| = 1/r ≤ 1. For 2^k ≤ r the oscillation of F_k on Q is ≤ C(2^k/r)^{1/3} (S5, it uses only (2)); the sum over these k is ≤ C. For the sum F_> of the F_k with k ≥ m, 2^k > r: let ψ ≥ 1_Q with ψ̂ supported in [−r,r], |ψ̂| ≤ C/r; then
 |Q|^{−1}∫_Q|F_>|² ≤ CΣ_i(Σ_{2^k>r}Γ_k(R_i))² ≤ CY² (Proposition 3).
If |Q| > 1, cover Q by intervals of length 1 and use this with r = 1 (and |F_0| ≤ 4).

**(b) Whitney intervals.** Let φ_Q, ℓ_Q, H, F = F_<+F_>, m, 𝓛 be as in S6 of Theorem S (F_> = sum of the F_k with 2^k > H/ℓ_Q). Then:
 (b1) |F_<| ≤ C(1+log H) on supp φ_Q, by (3) (S6(a), no hypothesis on Λ is used);
 (b2) |𝓛F_>| ≤ CΣ_{2^k>H/ℓ_Q}Γ_k([−H/2ℓ_Q,H/2ℓ_Q]) ≤ CΣ(H/(ℓ_Q2^k))^{1/2} ≤ C **by Lemma 2** (in S6(b) this was (S3));
 (b3) h_Q = (1−𝓛)(fφ_Q) satisfies ‖h_Q‖_{H¹} ≤ C∫|f|φ_Q+Cℓ_QΣ_λ|a_λ|(H+λℓ_Q)^{−2} (S6(c), no hypothesis on Λ), so by Fefferman's inequality and (a) |∫F_>h_Q| ≤ CY‖h_Q‖_{H¹}.
Sum over Q, with Σ_Qℓ_Q(H+λℓ_Q)^{−2} ≤ C/(Hλ): S ≤ C(1+log H+Y)∫_I|f|+C(Y/H)S. Take H = a power of 2 between 2CY and 4CY+4. ∎

### 4. Consequences

**Corollary 1 (all 1-separated sets).** Let K be the number of k ≥ 0 with J_k ≠ ∅. Then S ≤ C(1+K)^{1/2}∫_I|f|. If λ_j−λ_1 ≤ Qj for all j ≤ N, then Σ_j|a_j|/j ≤ C(Q+1)(1+log(QN+1))^{1/2}∫_I|f|.
*Proof.* M_k(r) ≤ 4, so 𝔄 ≤ 4K. ∎

**Corollary 2.** Under the hypothesis of Theorem S (fractional part of λ′−λ in [0,1−η] for λ < λ′): S ≤ Cη^{−1/2}∫_I|f|.
*Proof.* (S4): M_k(r) ≤ C(r/2^k)^{c}, c = η/6; so 𝔄 ≤ CΣ_{j≥0}2^{−cj} ≤ C/η. ∎

**Corollary 3 (loss of coherence).** Let Π_k(d) = sup_{λ∈J_k}Π_λ(d), W_k = Σ_{1≤d≤2^k}Π_k(d) (≤ 2^k) and n_k = 2^k/W_k (≥ 1). Then M_k(r) ≤ C(r/2^k+1/n_k), and
 (6) S ≤ C(1+Σ_{k: J_k≠∅}1/n_k)^{1/2}∫_I|f|.
*Proof.* Let |R| = r. At most r+3 elements λ ∈ J_k have distance < 1 from R; they give ≤ (r+3)2^{1−k}. For the others Γ_k gets λ^{−1}ν^λ(R) ≤ 2^{1−k}Π_k(dist(λ,R)) by (2); on each side of R the i-th of them has distance ≥ i. Their sum is ≤ 2^{2−k}W_k. ∎
 *In words:* −2 log Π_λ(ρ) = Σ_r∫_{μ_r}^{x_r}q_ρ, q_ρ(u) = 2ρ²/(u(u²+ρ²)). If from the distance ρ_k on the points of Λ(λ) have, on the average over the two sides, displacements x_r−μ_r (fractional parts of |λ′−λ|) of mean value ≥ γ/2 with γ > 1, that is
 (8) Π_λ(d) ≤ C_0(ρ_k/d)^γ for ρ_k ≤ d ≤ 2^k, λ ∈ J_k,
then W_k ≤ C(C_0,γ)ρ_k, and 1/n_k can be replaced by ρ_k/2^k. This is the case for small downward jumps: there the displacements are close to 1 on both sides.

### 5. The exponent ½ is sharp

**Proposition 4.** Let 0 < κ < 1, L_b = 2^b, a_b = 1/(2b), P_b = L_b+1−a_b, n_b = ⌈b(log b)^κ⌉ for 10 ≤ b ≤ B, R_{10} = 1, R_{b+1} = R_b+n_bP_b+3/2, and let Λ be the union of the blocks {R_b+iP_b+l: 0 ≤ i < n_b, 0 ≤ l < L_b}. Let M = Σ_b1/n_b. The best constant c(Λ) in ∫_I|f| ≥ c(Λ)Σ|a_λ|/λ satisfies c(1+M)^{−1/2} ≤ c(Λ) ≤ C_κM^{−1/2}.

*Proof.* *Upper bound:* `constructor_A5.md`*, Section 4 (it holds for all shifts R_b that keep the blocks 1-separated; ranks and λ are comparable).
*Lower bound:* Let λ = R_b+iP_b+l, and take the smallest integers μ_r > x_{r−1} (r > 0; symmetric for r < 0) [R3: but keep μ = −n for all added points −(n+½)]. In its own block, for 1 ≤ m < 2b, the elements of the m-th run to the right and to the left have the displacement ≥ 1−ma_b. In the next block (run i′) the residue of λ′−λ is ½−(n_b−i)a_b−i′a_{b+1} (this is the reason for the shift 3/2), so the displacement is ≥ ¼ as long as the subtracted terms are ≤ ¼; the same for the block before. So up to the distance bP_b/16 the displacements are ≥ ¼ on both sides, and on one side the own block goes on for at least bP_b/2, so there they are ≥ 1−(u/P_b+1)/(2b) at the distance u. With ∫_{P}^{d}(u/(bP))du/u ≤ 1 for d ≤ bP this gives Π_λ(d) ≤ C(P_b/d)^{5/4} for P_b ≤ d ≤ bP_b/16, and Π_λ(d) ≤ Cb^{−5/4} for larger d. An octave meets a bounded number of blocks, and P_b ≤ C2^k/n_b for these. [R2: this fails for the first block; it meets at most 16 octaves, and there one uses 1/n_k ≤ 1. The same for the boundedly many octaves near the end of the last block, where no elements stand on the right.] So 1/n_k(octave) = 2^{−k}W_k ≤ C(1/n_b+b^{−5/4}), and (6) gives the lower bound. ∎

So for this family 1/n_k, the reciprocal of the number of jumps in the k-th octave, is the right quantity, and Σ1/n_k = ∞ is exactly the border. The same holds for the sets of Theorem N and of Theorem N′ (Part III): (6) shows that the term ((B/ε)L)^{1/2} of the removed frequencies there cannot be improved.

### 6. Intervals of length 1+δ

**Theorem 5.** Let 0 < δ ≤ 1, λ_{j+1}−λ_j ≥ 1. Then ∫_{|t|<(1+δ)/2}|Σa_je(λ_jt)|dt ≥ c(log(4/δ))^{−1/2}Σ_j|a_j|/(1+λ_j−λ_1).

*Proof.* By t = (1+δ)τ we may take the interval I and (1+δ)-separated frequencies, λ_1 = 1. Let k_0 be the smallest integer with 2^{k_0} ≥ 16/δ². For k < k_0 let F_k be as before. For λ ∈ J_k, k ≥ k_0, replace G_λ by a function T_λ with support in {|t| ≤ ½−δ/8}, |T_λ| ≤ 4,
 (7) T̂_λ(μ) = δ_{λμ} (μ ∈ Λ), |T̂_λ(y)| ≤ C(1+δ|y−λ|)^{−3}, |T_λ′| ≤ Cλ, where T̂(y) = ∫T(t)e(yt)dt:
the frequencies are 1-separated for the interval I′ of length 1−δ/2, since (1+δ)(1−δ/2) ≥ 1. Take Mordell's function T⁰_λ on I′ (|T⁰_λ| ≤ 2/|I′| ≤ 4) and T_λ(t) = ∫T⁰_λ(t−u)e(−λu)g(u)du with g ∈ C_c^∞(−δ/8,δ/8), g ≥ 0, ∫g = 1. (As in `constructor_A7.md`*, Lemma 1. For T_λ′: T_λ(t)e(λt) = ∫T⁰_λ(w)e(λw)g(t−w)dw has a derivative ≤ C/δ ≤ Cλ.)

*BMO.* ‖Σ_{k≥m}F_k‖_{BMO} ≤ CY, Y = (log(4/δ))^{1/2}. For k < k_0 this is (a) above with 𝔄 ≤ 4k_0. Let k ≥ k_0, dΓ_k(y) = Σ_{λ∈J_k}λ^{−1}|T̂_λ(y)|dy, B_k = [2^{k−1},2^{k+2}]. By (7)
 Γ_k(ℝ) ≤ C/δ, Γ_k(R) ≤ C|R|2^{−k}/δ, Γ_k(ℝ∖B_k) ≤ Cδ^{−3}2^{−2k} ≤ C2^{−k/2}.
Let |Q| = 1/r ≤ 1. For 2^k ≤ r the oscillation on Q is ≤ C2^k/r. For 2^k > r let F_k′ (not a derivative) be the part of F_k with frequencies in B_k; |F_k−F_k′| ≤ C2^{−k/2}, so |F_k′| ≤ C. For k′ ≥ k+4 the distance of B_k and B_{k′} is ≥ 2^{k+2} > r. With ψ as above the mixed terms vanish, and
 |Q|^{−1}∫_Q|ΣF_k′|² ≤ CrΣ_k∫ψ|F_k′|².
Each term is ≤ C; for 2^k > rδ^{−4} it is also ≤ CΣ_iΓ_k(R_i)² ≤ C·(r2^{−k}/δ)·(1/δ). So the sum is ≤ C(1+log(1/δ))+Cδ². For |Q| > 1 cover Q by unit intervals.

*Whitney intervals.* (b1): for k ≥ k_0, 2^k ≤ H/ℓ_Q and s = dist(t,{±½}): if s < δ/8, then F_k(t) = 0; if s ≥ δ/8, then ℓ_Q ≥ δ/32 and 2^k ≤ 32H/δ, while 2^k ≥ 16/δ²; so there are at most log_2H+2 such k. (b2): for k ≥ k_0 use Γ_k(ℝ∖B_k) ≤ C2^{−k/2}. (b3) is unchanged. The conclusion is the same, S ≤ CY∫_I|f|. ∎

**The behaviour of Nazarov's constants (Question 2 of Jaming and Saba).** For sequences with λ_j−λ_1 ≤ Qj (Q ≥ 3 fixed) the best constant on intervals of length 1+δ lies between c_Q(log(1/δ))^{−1/2} and C_κ(log log(1/δ))^{−(1−κ)/2} (upper bound: `constructor_A5.md`*).

### 7. What is missing between (log N)^{−1/2} and (log log N)^{−1/2}

*(Written at 18:50 PT. Part VII, found later, closes this gap in another way, with positive jumps only.)*

By Theorem 1 the constant is ≥ c(log log N)^{−1/2} for a set for which M_k(r) ≤ C/(1+log(2^k/r)); this is the bound conjectured in `NOTE_sharp_order.md`*. For Mordell's functions it is false: if λ+ℤ and Λ agree down to a point p and Λ continues below p in a coset higher by a small a, then the displacement jumps from 0 to 1−a at p, and ν^λ has the mass ≈ (r/|λ−p|)^a on intervals of length r around p (numerically up to 0.98 for r = 1). One needs functions G_λ whose jump measures have both signs (fill the hole at p, displacement −a) and an average over such choices. Theorem 1 holds word for word for any such family with (1)–(3), Lemma 2 and total variation ≤ C. I have no proof that they exist.

### 8. Additions of the hostile reader (19:17 PT)

- *Lemma 2* holds with C = 15.1, and its exponent ½ cannot be improved: for the integers ν^λ([−h,h]) ≈ (2/π)(h/λ)^{1/2} for 1 ≪ h ≪ λ. (There N(z) = c·Γ(λ−z)/Γ(λ+½−z), with the residues ≈ λ^{1/2}/(π√j) at λ+j; derived again by the coordinator.)
- *Why Lemma 2 needs no hypothesis:* on the way down from λ+iλ to λ+ih the points u > λ increase |N| and the points u < λ decrease it. All elements of Λ lie on the harmless side.
- *Proposition 3:* each R_i meets at most 2 of the sets A_j with 2^j > r.
- *The hypothesis of Theorem S* enters Part IV only through (S3), at two places; Proposition 3 and Lemma 2 replace both. The constants in (a) and (b) do not depend on H, so the choice of H is not circular.
- *The last paragraph of Section 5, for Theorem N′ (his derivation):* the displacements are ≥ 7/8 on both sides for ℓ ≤ u ≤ n/(16B); so 1/n_k ≤ C(ε/(Bk)+(ε/k)^{7/4}) and ∫_I|f| ≥ c((B/ε)L)^{1/2} for large L.
- *Tests (own programs, exact products).* Integers, random gaps, small downward jumps, a new coset in each octave, sparse sets, λ_N ≤ 256: sup ν^λ([−h,h])(λ/h)^{1/2} = 0.84; left side of Proposition 3 ≤ 0.70(1+𝔄). Proposition 4 for b = 40, …, 200 with shorter runs: Π_λ(d)(d/P_b)^{5/4} ≤ 0.30 up to d = bP_b/16. The lemmas on one block in `constructor_A5.md`* for L ≤ 4096. No violation.

## Part VI. Remark (coordinator): the inequality fails even if all gaps lie in [1,G], for every G > 1

**Status.** Own, 29 December 2026, 18:58 PT. A hostile reader derived it again and checked exact lists of frequencies for G = 1.04, 1.1, 1.3, 1.5 (19:17 PT): correct, also for the jumps at the borders of the octaves, and it answers the question as it is printed. It rests on Proposition B of `notes_J.md`, which had its own hostile check (17:16 PT). It answers Question 5.3(b) ("residues and gaps", label `q:arc`) of the draft `paper/mps-critical-length-counterexample` (version of 18:13 PT; the final version of 20:02 PT proves the same itself, Proposition 3.2, and uses this label for another question): *is there for 1 < G < 2 a constant c(G) > 0 such that the inequality holds for all finite sequences with 1 ≤ λ_{j+1}−λ_j ≤ G?* **No, for no G > 1.**

*Construction.* Let G > 1, k′ = ⌈1/(G−1)⌉. Take the example of Part I with this change: at every h ∈ H remove not only h, but the k′ integers h, h+1, …, h+k′−1 (k′ ≤ D_k/4 for large K_1), and put k′−1 new frequencies into the hole at equal distances, *with the coefficient 0*. The hole between (h−1)−β log h⁻ and (h+k′)−β log h (h⁻ the element of H before h) has the length k′+1−η, η = β log(h/h⁻) ∈ [0,1]. So all gaps in it are 1+(1−η)/k′ ∈ [1,1+1/k′] ⊂ [1,G]; all other gaps are 1.
*Estimates.* The function is f′−P_G, where P_G contains the k′n_k removed terms of the k-th octave. Their frequencies are 1-separated, so ∫_I|P_G| ≤ (2k′Σ_kn_kb_k²)^{1/2} ≤ (4k′T/c_0)^{1/2} = o(T). Fewer frequencies are inserted than removed, so the rank of the frequency with the number n is still ≤ n, and S ≥ (3/8)(T−1) for large K_1. The rest of the proof is unchanged. ∎ (If all a_j have to be ≠ 0, replace the coefficients 0 by very small numbers.) The same change can be made in Part III and in the example of `targets/mps-critical-length-2`.

*On the other open questions of that draft.* Question 5.2 (label `q:cosets`; finitely many cosets, λ_j−λ_1 ≤ Qj): **yes**, by Theorem S in Part IV, with c ≥ c_0η/(Q+1), η the smallest distance of two of the cosets on ℝ/ℤ, c_0 absolute (with Corollary 2 of Part V, c_0η^{1/2}/(Q+1)); also by Corollary 6 of `constructor_A4.md` in the target, with a constant that is not explicit. Question 5.1 (label `q:order`; the order of the loss): the lower bounds of Part V, (log N)^{−1/2} if λ_j−λ_1 ≤ Qj, and (log 1/δ)^{−1/2} for intervals of length 1+δ, with the weights 1/(1+λ_j−λ_1), so with the weights 1/j if λ_j−λ_1 ≤ Qj. Question 5.3(a), residues in an arc of length between ½ and 1, stays open.

*The rate (addition of the hostile reader; derived again by the coordinator, 19:21 PT).* Let 0 < κ < 1 and 1 < G ≤ 2. **The best constant for N frequencies with all gaps in [1,G] is at most C_κ(G−1)^{−1/2}(log log N)^{−(1−κ)/2} for N ≥ N_0(G,κ).** By Corollary 1 of Part V it is at least c(log N)^{−1/2}.
*Proof.* Take the blocks of `constructor_A5.md` in `targets/mps-critical-length-2`, Section 4 (runs R_k+iP_k+{0,…,L_k−1}, 0 ≤ i < n_k, P_k = L_k+1−a_k, coefficients of modulus ≤ δ_k = 1/n_k), only those with L_k ≥ 8k′, k′ = ⌈1/(G−1)⌉ ≤ 2/(G−1). In every run with i ≥ 1 remove the first k′−1 elements. The hole has the length (2−a_k)+(k′−1) = k′+1−a_k; put k′−1 frequencies with the coefficient 0 into it at equal distances. The gaps are 1+(1−a_k)/k′ ∈ [1,G]. Choose the shifts R_k such that the gaps between the blocks are 1; the proof there uses only |u_k|, |v_k| and the mean over the signs, so all shifts are allowed. The removed terms are 1-separated; so for all signs their norm in L¹(I) is ≤ (2k′Σ_kn_kδ_k²)^{1/2} = (2k′M)^{1/2}, M = Σ1/n_k. At every place as many frequencies are inserted as removed, so the ranks do not change; at least 7/8 of each run remain, so Σ|a_λ|/rank ≥ cM. The quotient is ≤ C_κ(k′/M)^{1/2}, and M ≥ c(log log N)^{1−κ} for large N. ∎
*Remark (coordinator).* As in Theorem 8 there, the same sets show for intervals of length 1+δ: for every fixed Q > 1 the best constant for sequences with λ_j−λ_1 ≤ Qj is ≤ C_{κ,Q}(log log 1/δ)^{−(1−κ)/2} for small δ.

## Part VII. The order of the loss: the lower bound (log log N)^{−1/2} for all 1-separated sets, and (log log 1/δ)^{−1/2} on intervals of length 1+δ (searcher D)

**Status.** Own; found by searcher D (19:35 PT). The coordinator derived every step again (19:45 PT): (1.1)–(1.8), the interlacing and (2.1)–(2.3), (3.1), (3.2), Lemma 3 in all four cases, (4.1), (4.2), (5.1)–(5.5), (b1)–(b3) and Theorem B; no gap. A hostile check by the reader of Parts V and VI (20:04 PT), who derived every line from the text, found no gap and no circle in the constants; his remarks are at the end. Not audited by the project. It builds on Parts IV and V (scheme: BMO, Whitney intervals, H¹), which had their hostile checks.

**Theorem A.** There is an absolute C such that for all K ≥ 2, all 1-separated λ_1 < … < λ_N with 1+λ_N−λ_1 < 2^K and all a ∈ ℂ^N
 S := Σ_j|a_j|/(1+λ_j−λ_1) ≤ C(1+log K)^{1/2}∫_{−1/2}^{1/2}|Σ_ja_je(λ_jt)|dt.
If λ_j−λ_1 ≤ Qj for all j, then ∫_I|f| ≥ c_Q(log log(N+10))^{−1/2}Σ_j|a_j|/j.

**Theorem B.** For 0 < δ ≤ 1, 1-separated λ_j and all a: S ≤ C(log log(16/δ))^{1/2}∫_{|t|<(1+δ)/2}|Σ_ja_je(λ_jt)|dt.

By `constructor_A5.md` in `targets/mps-critical-length-2` (sets with λ_j−λ_1 ≤ 3j) both are sharp up to C_κ(·)^{κ/2} for every κ > 0: **the best constant for N frequencies is (log log N)^{−1/2+o(1)}, and Nazarov's constant on intervals of length 1+δ is (log log(1/δ))^{−1/2+o(1)}**, both for sequences with λ_j−λ_1 ≤ Qj, Q ≥ 3 fixed. (Second part of Question 2 of Jaming and Saba; conjecture in `NOTE_sharp_order.md`.) Not proved: rank weights for arbitrary gaps.

**Idea.** The criterion of Part V fails to give this only because the jumps of Mordell's function of λ can concentrate in one point p: this happens if λ+ℤ and Λ agree up to p and Λ continues beyond p in a coset that is lower by a small a (then the "displacement" jumps from 0 to 1−a). If the lattice λ+ℤ is replaced by a lattice whose points at the distance u from λ are shifted towards λ by ζH(u), ζ ∈ [0,1/8], then for ζH > a the displacement goes from ζH to ζH−a, and nothing happens at p. For fixed p this fails only for ζ in a set of measure ~ a/H. The mean over ζ of the mass at p is therefore ≲ min(1,a)·(r/D)^a ≤ C/log(D/r). A lattice with a small variable shift costs only a bounded factor, if ∫H(u)du/u < ∞; so H may be of the order (log(2^k/u))^{−3} for u < 2^k. All displacements stay in [0,1), so all jumps stay positive.

Notation: C, c absolute constants; I = [−½,½]; λ_1 = 1, Λ ⊂ [1,2^K); J_k = Λ∩[2^k,2^{k+1}); f = Σa_λe(λ·); log_+ = max(log,0). C_2 ≥ 40 and C_1 ≥ 4C_2 are absolute constants, fixed in Section 6; k_1 is the smallest integer with 2^{k_1} ≥ C_1K².

---

### 1. The symbol and the modulated lattice

Let k_1 ≤ k < K, U = 2^k. Let 𝒥 be the largest integer with 2^𝒥 ≤ U/(C_2K) (so 𝒥 ≥ 0), s_j = 2^j/U and ϵ_j = c_𝒥(1+j)^{−3} for 0 ≤ j ≤ 𝒥, Σϵ_j = 1. All s_j are ≤ s_𝒥 ≤ 1/(C_2K). For 0 ≤ ζ ≤ 1/8 let
 b(w) = ∏_j(1+s_jw)^{2ζϵ_j} (w ∉ (−∞,−1/s_𝒥]), B(ξ) = b(2πiξ), B̃(ξ) = b(−2πiξ).
For real ξ: B̃ = conj B, B(ξ) = |B(ξ)|e^{iα(ξ)}, **α(ξ) = 2ζA(ξ), A(ξ) = Σ_jϵ_jarctan(2πs_jξ)**: odd, increasing, |α| ≤ πζ.

(1.1) *Size.* b increases on [0,∞), b(w+w′) ≤ b(w)b(w′), and b(w) ≤ C(1+w/U)^{1/4} (because b(U) = ∏(1+2^j)^{2ζϵ_j} ≤ exp(CΣ(1+j)ϵ_j) ≤ C and 1+s_jw ≤ (1+s_jU)w/U for w ≥ U). |B(ξ)| ≤ Cb(|ξ|).

(1.2) *Representation.* b(w) = 1+∫_0^∞(1−e^{−ws})κ(s)ds with κ(s) = π^{−1}∫_{1/s_𝒥}^∞Im b(−x+i0)e^{−xs}dx ≥ 0.
*Proof.* For Im w > 0 we have 0 < arg b(w) < 2ζπ, b is analytic off (−∞,−1/s_𝒥] and O(|w|^{1/4}); so b(w)−b(0) = π^{−1}∫(w/(x(x+w)))Im b(−x+i0)dx, and w/(x+w) = ∫_0^∞(1−e^{−ws})xe^{−xs}ds. Im b(−x+i0) ≥ 0 since arg b(−x+i0) = 2ζπΣ_{s_jx>1}ϵ_j ∈ [0,π/4]. ∎
So B̃(z) = 1+∫_0^∞(1−e(zs))κ(s)ds for Im z ≥ 0. Let ω(v) = 1+∫_v^∞κ. κ is decreasing, and (testing (1.2) with w = 1/v)
 (1.3) ω(v) ≤ 2b(1/v), ∫_0^vsκ(s)ds ≤ 2v b(1/v), |κ^{(i)}(v)| ≤ C_iv^{−i−1}b(1/v);
 (1.4) ∫_v^∞κ ≤ Cε_* for v ≥ ¼, ε_* := e^{−C_2K/4} (κ(s+s′) ≤ e^{−s′/s_𝒥}κ(s), and ω(s_𝒥) ≤ 2b(1/s_𝒥) ≤ 2b(U) ≤ C).

(1.5) *The lattice.* Let S_0(ξ) = Im[e^{iπξ}B(ξ)] = |B(ξ)|sin(πξ+α(ξ)) (ξ ∈ ℝ). Its zeros are the points e_m, m ∈ ℤ, with πe_m+α(e_m) = πm. e_0 = 0, e_{−m} = −e_m, 0 ≤ m−e_m ≤ 1/8 for m ≥ 0, and **7/8 ≤ e_{m+1}−e_m ≤ 1, because α increases by at most π/8.** S_0′(0) = πc_0, 1 ≤ c_0 ≤ 2.

(1.6) *Dependence on ζ.* Let 0 ≤ ζ < ζ′ ≤ 1/8, e = e_m^ζ, e′ = e_m^{ζ′}, m ≥ 1. Then c(ζ′−ζ)A(e′) ≤ e−e′ ≤ 1/8. (π(e−e′) = 2(ζ′−ζ)A(e′)−2ζ(A(e)−A(e′)) and 0 ≤ A′ ≤ 1 on [½,∞), since 2πs/(1+(2πsx)²) ≤ 1/(2x).) For x ≥ C_2K we have A(x) ≥ cH(x), H(x) := (1+log_+(U/x))^{−3} (terms with s_jx ≥ ½; there are some, since 2^{𝒥+1} > U/(C_2K)).

(1.7) *The dual functions.* For p ∈ {e_m} let Ξ_p be the inverse Fourier transform (∫…e(−ξt)dξ) of S_0(ξ)/(π(ξ−p)). For |t| < ½, v = ½+t:
 Ξ_p(t) = e(−pv)β_p(v)+∫_{1−v}^∞κ(s)e(p(1−v−s))ds, **β_p(v) = ω(v)+∫_0^vκ(s)(1−e(ps))ds**; and |Ξ_p(t)| ≤ ∫_{|t|+1/2}^∞κ for |t| > ½.
*Proof.* S_0(ξ) = (1/2i)[e(ξ/2)B(ξ)−e(−ξ/2)B̃(ξ)]. Move the path to Im ξ = 0+, insert (1.2) for B and B̃, and use (1/2πi)∫e(ξx)dξ/(ξ−p) = 0 for x > 0, = −e(px) for x < 0. For |t| > ½ the terms without κ-tails add up to a multiple of S_0(p) = 0. ∎
So Ξ_p lives on I up to an error Cε_*. (For B = 1: Ξ_p(t) = e(−pv) on I.)
 (1.8) |β_p(v)| ≤ Cb(max(1/v,|p|)) (split the integral at 1/|p|, (1.3)).

For k < k_1 put B = 1, e_m = m, S_0 = sin πξ, Ξ_p = e(−p(½+t))1_I.

### 2. The functions G_λ

Let λ ∈ J_k. Let x_1 < x_2 < … be the numbers λ′−λ, λ′ ∈ Λ, λ′ > λ, and u_1 < u_2 < … the numbers λ−λ′, λ′ < λ, followed by the *free points* e_n+½, n ≥ n_0 := min{n: e_n ≥ λ−½}. For x > 0 let m(x) = max{m: e_m ≤ x}.

**As Λ is 1-separated and the cells [e_m,e_{m+1}) have length ≤ 1, every cell contains at most one x_r and at most one u_r** (the points of Λ have u_r ≤ λ−1, and e_{n_0} ≥ λ−½; free points: 7/8 > ½). As x_1 ≥ 1 ≥ e_1 and u_1 ≥ 1 or u_1 = e_1+½, we have m(x_r), m(u_r) ≥ 1. Let p_r = e_{m(x_r)}, q_r = e_{m(u_r)}; so 0 < p_1 ≤ x_1 < p_2 ≤ x_2 < …, and the same for q, u. Let
 N = N_+N_−, N_+(z) = ∏_r(1−z/x_r)/(1−z/p_r), N_−(z) = ∏_r(1+z/u_r)/(1+z/q_r)
(finite; convergent since Σ|1/u_r−1/q_r| < ∞). By interlacing, exactly as in Lemma 1 of `notes_L.md` (finite products first, then the limit),
 (2.1) N(z)/z = 1/z−Σ_{p∈P}ν_p/(z−p), P = {p_r}∪{−q_r}, **ν_p ≥ 0**, Σν_p = 1.
(Σν_p = 1−lim N(iy) = 1 by (3.1).) Define
 G_λ(t) = c_0^{−1}e(−λt)[Ξ_0(t)−Σ_{p∈P}ν_pΞ_p(t)], that is ∫_ℝG_λ(t)e(ξt)dt = S_0(ξ−λ)N(ξ−λ)/(πc_0(ξ−λ)).
This is 1 at ξ = λ and 0 at all other ξ ∈ Λ (zeros of N, or, if x_r = p_r, zeros of S_0). (Convergence: ‖Ξ_p‖_2 ≤ Cb(|p|) and (3.1).) By (1.7), (3.1)
 (2.2) |∫_IG_λ(t)e(μt)dt−δ_{λμ}| ≤ Cε_* for μ ∈ Λ.
For −½ < t ≤ ¼, v = ½+t, up to an error Cε_*,
 (2.3) c_0e(λt)G_λ(t) = β_0(v)−Σ_pν_pe(−pv)β_p(v), β_0 = ω;
and G_λ(−t) = conj G_λ(t) for all t, since the transform of e(λt)G_λ(t) is real.

Let ν^λ = Σ_pν_pδ_{λ+p}. G_λ, ν^λ depend on ζ. **𝔼 = mean over ζ ∈ [0,1/8].**

### 3. The jumps

**(3.1) Upper tail.** ν^λ{|x−λ| ≥ ρ} ≤ C(λ/ρ)^{1/2} for ρ > 0. *Proof.* As in Lemma 1 of `notes_L.md`, ν^λ{…} ≤ 2|N(iρ)|, and |N(iρ)|² ≤ ∏_{free}(1+ρ²/(e_n+½)²)/(1+ρ²/e_n²) ≤ exp(−½∫_{e_{n_0}}^∞q_ρ) = (1+ρ²/e_{n_0}²)^{−1/2}, because e_{n+1} ≤ e_n+1; e_{n_0} ≤ λ+½. ∎

**(3.2) Low end.** ν^λ([−h,h]) ≤ C(h/λ)^{1/2} for h ≥ 1. *Proof.* Lemma 2 of Part V. On (λ,∞) the set E = ∪[q_r,u_r] consists of the intervals [e_n,e_n+½] only; Σ_n(1−(e_{n+1}−e_n)) ≤ 1/8, so ∫_{E∩(λ,∞)}g_y(u−λ)du ≤ 1/(2y)+C/y² as before. ∎

**Lemma 3 (concentration).** Let k ≥ k_1, λ ∈ J_k, R an interval, |R| = r ≥ 1, D = dist(λ,R) ≥ max(64r,2C_2K). Then
 𝔼ν^λ(R) ≤ C·H(D)^{−1}·min(1,λ/D)^{1/2}/log(D/r).

*Proof.* **(a) R on the right.** Let x_0 ∈ R−λ, E = ∪_r[p_r,x_r] ⊂ (0,∞) (disjoint). As in S3 of Part IV: N_+ = N_+(∞)+Σσ_r/(p_r−z), σ_r ≥ 0, ν_{p_r} = N_−(p_r)σ_r/p_r, so
 ν^λ(R) ≤ sup_{x≥D}N_−(x)·D^{−1}σ(R−λ) ≤ C min(1,λ/D)^{1/2}·(2r/D)·|N_+(x_0+ir)|,
because N_−(x) ≤ ∏_{free} ≤ (1+x/e_{n_0})^{−1/2} for x > 0. With V = arg N_+ = ∫_Ev du/((x−u)²+v²) (z = x+iv) and the equations of Cauchy and Riemann:
 |N_+(iD)| ≤ 1; from iD to x_0+iD log|N_+| changes by at most x_0/D ≤ 2;
 log|N_+(x_0+ir)|−log|N_+(x_0+iD)| = ∫_r^D∫_E2v(u−x_0)/((u−x_0)²+v²)²du dv ≤ ∫_{E∩(x_0,∞)}W(u)du, W(u) = ∫_r^D2vw dv/(w²+v²)² = w/(w²+r²)−w/(w²+D²), w = u−x_0.
∫_{x_0}^∞W = log(D/r). So with **F = (x_0,∞)∖E and Ψ = Ψ_ζ = ∫_FW(u)du** we get |N_+(x_0+ir)| ≤ e²(D/r)e^{−Ψ} and
 (3.3) ν^λ(R) ≤ C min(1,λ/D)^{1/2}e^{−Ψ_ζ}.

*(b) Two values of ζ.* Let L = log(D/r). **Claim: if ζ < ζ′, Ψ_ζ ≤ τ, Ψ_{ζ′} ≤ τ and L ≥ C, τ ≤ cL, then ζ′−ζ ≤ Cτ/(H(D)L).**
Let x = x_r with w = x−x_0 ∈ [r,D], and let e = e^ζ_{m+1} be the first point > x of the lattice for ζ, φ = e−x ∈ (0,1]. The interval (x,x+φ) lies in F_ζ, because the next interval of E begins at a lattice point ≥ e. Let d = e^ζ_{m+1}−e^{ζ′}_{m+1}; by (1.6) c(ζ′−ζ)H(D) ≤ d ≤ 1/8 (e ∈ [D,3D]).
 *Either φ > d, or φ ≤ d; in the second case the point m+1 of the lattice for ζ′ is ≤ x, and the first lattice point > x is e^{ζ′}_{m+2} ≥ x+φ−d+7/8 ≥ x+¾, so (x,x+¾) ⊂ F_{ζ′}.*
As W ≥ c/w on (x,x+1), in both cases x contributes ≥ cd/w to Ψ_ζ+Ψ_{ζ′}. Hence
 2τ ≥ c(ζ′−ζ)H(D)·Σ_{r: w_r∈[r,D]}1/w_r.
On the other hand E ⊂ ∪[x_r−1,x_r], so L−log 2 ≤ ∫_{w∈[r,D]}W ≤ CΣ_{w_r∈[r,D]}1/w_r+C+Ψ_ζ. So the last sum is ≥ c(L−C−τ) ≥ c′L. ∎(Claim)
So {ζ ∈ [0,1/8]: Ψ_ζ ≤ τ} has measure ≤ Cτ/(H(D)L) for τ ≤ cL, and 𝔼e^{−Ψ} = 8∫_0^∞e^{−τ}|{Ψ_ζ < τ}|dτ ≤ 8∫_0^{cL}e^{−τ}Cτ/(H(D)L)dτ+e^{−cL} ≤ C/(H(D)L). With (3.3) this is the lemma. (If L ≤ C, there is nothing to prove, by (3.1).)

**(c) R on the left, D ≤ 2λ.** The same with u_r, q_r, N_−(−z) in place of x_r, p_r, N_+. The only difference: some u_r are free points (they depend on ζ). Above a free point e_n+½ the set F contains (e_n+½,e_{n+1}), of length ≥ 3/8. So Ψ_ζ ≥ c∫_{u>λ, w∈[r,D]}W−C, and the last estimate becomes L ≤ CΣ_{Λ-points}1/w_r+C+CΨ_ζ. The rest is unchanged.
**(d) R on the left, D > 2λ.** Near R−λ the set E consists of the intervals [e_n,e_n+½], so ∫_E2v(u−x_0)/(…)²du ≤ C/v²+Cv/D²+(terms with Σ(1−(e_{n+1}−e_n)) ≤ 1/8), whose integral over [r,D] is ≤ C; and |N_−(−iD)| ≤ C(λ/D)^{1/2}. So ν^λ(R) ≤ C(r/D)(λ/D)^{1/2} for every ζ. ∎

### 4. Local form of G_λ

Let 0 < ℓ ≤ ½ and let 𝒱 be {t ≤ ¼: ℓ/100 ≤ ½+t ≤ 100ℓ} or its image under t ↦ −t. **On 𝒱, up to an error Cε_*,**
 (4.1) G_λ(t) = c_λ(t)e(−λt)+Σ_{|p|ℓ>1}ν_pc_{λ,p}(t)e(−(λ+p)t), |∂_t^ic_λ| ≤ Cℓ^{−i}b(1/ℓ), |∂_t^ic_{λ,p}| ≤ Cℓ^{−i}b(|p|), i ≤ 3.
*Proof.* The first case, by (2.3); the second one by complex conjugation. For |p|ℓ ≤ 1 the function e(−pv)β_p(v) is of the first kind, since β_p′ = −e(pv)κ(v), by (1.3). Let |p|ℓ > 1. From a point v_* of 𝒱: β_p(v) = β_p(v_*)−∫_{v_*}^vκ(s)e(ps)ds. Integrate by parts M = 6 times: ∫κe(p·) = Σ_{i<M}(−1)^iκ^{(i)}e(p·)/(2πip)^{i+1}+remainder. The boundary terms at v, multiplied by e(−pv), are Σ±κ^{(i)}(v)/(2πip)^{i+1}: no oscillation, first kind, ≤ Cb(1/ℓ)/(|p|ℓ). The constants belong to c_{λ,p}. The remainder ϱ(v) = ±(2πip)^{−M}∫_{v_*}^vκ^{(M)}e(p·) satisfies |ϱ^{(i)}| ≤ Cℓ^{−i}(|p|ℓ)^{−M+i}b(1/ℓ), i ≤ 3; it belongs to c_{λ,p}. Σν_p ≤ 1. ∎

(4.2) *Size.* |G_λ| ≤ C on {dist(t,{±½}) ≥ 2^{−k}}, and |G_λ(±(½−v))| ≤ C(2^kv)^{1/4}+Cε_* for 0 < v ≤ 2^{−k}.
*Proof.* The first by (1.8): ≤ CΣν_pb(max(1/v,|p|)) ≤ C+CΣν_p(|p|/2^k)^{1/4} ≤ C by (3.1). For v ≤ 2^{−k} use Σν_p = 1: c_0G_λe(λ·) = Σν_p[β_0(v)−e(−pv)β_p(v)], and the bracket is ≤ C|p|v b(1/v) for |p|v ≤ 1 (by (1.3)) and ≤ Cb(|p|) for |p|v > 1. With (3.1) and b(w) ≤ C(1+w/2^k)^{1/4} the sum is ≤ C(2^kv)^{1/2}(2^kv)^{−1/4}. ∎

### 5. The blocks

Let |ε_λ| = 1, ε_λa_λ = |a_λ|, **F_k = Σ_{λ∈J_k}(ε_λ/λ)𝔼G_λ** (0 ≤ k < K), F = ΣF_k. Let
 Γ_k = Σ_{λ∈J_k}λ^{−1}(δ_λ+𝔼Σ_pν_pb(|p|)δ_{λ+p}), M_k(r) = sup_{|R|=r}Γ_k(R).
(5.1) Γ_k(ℝ) ≤ C and Γ_k(A_j) ≤ C2^{−|j−k|/4} (A_j = {2^{j−1} ≤ |x| < 2^j}, A_0 = {|x| < 1}): (3.1), (3.2), and b(|p|) ≤ C(1+|p|/2^k)^{1/4}.

(5.2) **M_k(r) ≤ C/(1+log(2^k/r)) for k ≥ k_1, 1 ≤ r < 2^k.**
*Proof.* Let U = 2^k, Y = 1+log(U/r) ≤ K+1; we may assume that Y ≥ C. The λ ∈ J_k with dist(λ,R) < U/Y are at most 2U/Y+r+1; they contribute ≤ C(1/Y+r/U+1/U) ≤ C/Y. For the others D ≥ U/Y ≥ 64r and D ≥ C_1K²/(K+1) ≥ 2C_2K. At most C2^{−i}U of them have D ∈ (2^{−i−1}U,2^{−i}U] (0 ≤ i ≤ 1+log_2Y); there log(D/r) ≥ Y/2 and H(D)^{−1} ≤ C(1+i)³, so by Lemma 3 they contribute ≤ C2^{−i}(1+i)³/Y. For D > U Lemma 3 gives 𝔼ν^λ(R) ≤ C(U/D)^{1/2}/Y, and b(|p|) ≤ C(D/U)^{1/4}. The sum is ≤ C/Y. ∎
Hence
 (5.3) 𝔄 := sup_{r≥1}Σ_{k: 2^k>r}M_k(r) ≤ Ck_1+CΣ_{1≤j≤K}1/j ≤ C(1+log K). **Let 𝒴 = (1+log K)^{1/2}.**

(5.4) For r ≥ 1, R_i = [ir,(i+1)r): Σ_i(Σ_{k: 2^k>r}Γ_k(R_i))² ≤ C𝒴². (Proposition 3 of Part V; its proof uses only (5.1), with any positive exponent.)

(5.5) *Let Q ⊂ 𝒱, |Q| = 1/r ≤ ℓ/32. Then the oscillation of Σ_{2^k≤r}F_k on Q is ≤ C, and |Q|^{−1}∫_Q|Σ_{k∈𝒦}F_k|² ≤ C𝒴² for every set 𝒦 of k with 2^k > r.*
*Proof.* By (4.1) F_k = ∫c_θ(t)e(−X_θt)dμ_k(θ)+O(ε_*), |∂^ic_θ| ≤ ℓ^{−i}w_θ, where the image of w_θμ_k under X_θ is ≤ CΓ_k as long as b(1/ℓ) ≤ C, that is 2^k ≥ 1/ℓ. For 2^k > r: expand c_θ, cut off smoothly to 2Q, in a Fourier series of period ≈ 1/r; the coefficients are ≤ Cw_θ(1+n²)^{−1}. So by the usual majorant with transform in [−r,r] the mean of |ΣF_k|² is ≤ CΣ_i(ΣΓ_k(R_i))². Now (5.4). For 1/ℓ ≤ 2^k ≤ r: the oscillation of F_k is ≤ C∫min(1,|X|/r)dΓ_k+C/(ℓr) ≤ C(2^k/r)^{1/4}+C/(ℓr); there are ≤ log_2(ℓr)+1 of these k. For 2^k < 1/ℓ: |F_k| ≤ C(2^kℓ)^{1/4} on 𝒱 by (4.2). (Kε_* is negligible.) ∎

### 6. Conclusion

*Biorthogonality.* By (2.2) ∫_IFf = S+O(CKε_*Σ|a_λ|), and Σ|a_λ| ≤ 2^KS. Fix C_2 such that CK2^Kε_* ≤ ¼. So ¾S ≤ |∫_IFf|.

*Whitney intervals.* Let 1 = Σφ_Q, ℓ = ℓ_Q ≤ 1/32, m, 𝓛, H be as in S6 of Part IV, now H ≥ 64 a power of 2. For each Q let F = F_<+F_>, F_> = Σ_{2^k>H/ℓ}F_k, χ_Q ∈ C_c^∞(−½,½), χ_Q = 1 on supp φ_Q, χ_Q supported in the ℓ/16-neighbourhood of supp φ_Q, |χ_Q^{(i)}| ≤ C_iℓ^{−i} (so the ℓ/64-neighbourhood of supp χ_Q lies in one of the sets 𝒱 of Section 4), F̃ = χ_QF_>, h_Q = (1−𝓛)(fφ_Q). Then
 ∫Ffφ_Q = ∫F_<fφ_Q+∫(𝓛F̃)fφ_Q+∫F̃h_Q.
(b1) |F_<| ≤ C(1+log H) on supp φ_Q, by (4.2) (the k with 2^kℓ ≤ ¼ are summable, ≤ log_2H+3 others).
(b2) |𝓛F̃| ≤ C. By (4.1) F̃ = ∫χ_Qc_θe(−X_θ·)dμ. 𝓛 has the symbol m(ξℓ/H), supported in |ξ| ≤ H/2ℓ. For |X_θ| ≤ H/ℓ the contribution is ≤ Cw_θ; for |X_θ| > H/ℓ it is ≤ ∫_{|ξ|≤H/2ℓ}|(χ_Qc_θ)^(ξ+X_θ)|dξ ≤ CH(ℓ|X_θ|)^{−3}w_θ. By (5.1) Σ_{2^k>H/ℓ}Γ_k(|X| ≤ 2^iH/ℓ) ≤ C(1+i). So |𝓛F̃| ≤ C+CΣ_iH(2^iH)^{−3}(2+i) ≤ C.
(b3) ‖F̃‖_{BMO(ℝ)} ≤ C𝒴. For intervals of length < ℓ/64 that meet supp χ_Q use (5.5) (and |χ_Q′| ≤ C/ℓ, |F_k| ≤ C, at most log_2(ℓr) values of k with H/ℓ < 2^k ≤ r). For longer intervals cover supp χ_Q by C intervals of length ℓ/64: all 2^k > H/ℓ ≥ 64/ℓ, so (5.5) bounds the mean of |F̃|².
By S6(c) of Part IV ‖h_Q‖_{H¹} ≤ C∫|f|φ_Q+Cℓ_QΣ_λ|a_λ|(H+λℓ_Q)^{−2}. By Fefferman's inequality and Σ_Qℓ_Q(H+λℓ_Q)^{−2} ≤ C/(Hλ)
 ¾S ≤ C(1+log H+𝒴)∫_I|f|+C(𝒴/H)S.
With H ≈ 4C𝒴+64: S ≤ C𝒴∫_I|f|. This is Theorem A (for λ_j−λ_1 ≤ Qj: 2^K ≈ QN, 1+λ_j−λ_1 ≤ (1+Q)j). ∎

### 7. Proof of Theorem B

Let 2^K ≥ 16·4/δ² > 2^{K−1}, I_δ = {|t| < (1+δ)/2}, A = ∫_{I_δ}|f|. By Ingham |a_λ| ≤ 2A.
*Low frequencies.* Let ψ be a Schwartz function with ψ̂(ξ) = 1 for |ξ| ≤ 1 and 0 for |ξ| ≥ 2, ψ_K(u) = 2^Kψ(2^Ku), f_1 = Σa_λψ̂(λ2^{−K})e(λ·) = f∗ψ_K. For t ∈ I split ψ_K smoothly at |u| = δ/2. The part |u| < δ/2 uses f on I_δ only. The other part has a Fourier transform ≤ C_M(2^Kδ)^{−M}(1+|ξ|2^{−K})^{−M}, so it contributes ≤ CA·2^K(2^Kδ)^{−M} ≤ CA (2^Kδ ≥ 2^{K/2}, M = 2). So ∫_I|f_1| ≤ CA, and Theorem A for f_1 (frequencies < 2^{K+1}) gives Σ_{λ≤2^K}|a_λ|/λ ≤ C(1+log K)^{1/2}A.
*High frequencies.* As in Theorem 5 of Part V dilate to I and (1+δ)-separated frequencies, and take for λ ∈ J_k, k ≥ K−1, the functions T_λ there: ∫T_λe(μ·) = δ_{λμ} for μ ∈ Λ, |T_λ| ≤ 4, T_λ = 0 if dist(t,{±½}) < δ/8, and **T_λ(t) = e(−λt)τ_λ(t) with |τ_λ^{(i)}| ≤ C_iδ^{−i}** (τ_λ is a convolution with g). For F_k = Σ_{J_k}(ε_λ/λ)T_λ the frequencies are the λ themselves, with symbols that are smooth on the scale δ. So for |Q| = 1/r the mean of |Σ_{2^k>r}F_k|² over Q is ≤ C(1+Σ_{2^k>r, k≥K−1}(r+1/δ)2^{−k}) ≤ C, and |F_k′| ≤ C2^k. The argument of Section 6 with F = Σ_{k≥K−1}F_k: (b1) as in Theorem 5, at most log_2H+C values of k; (b2) for ℓ ≥ δ/64 the transform of χ_Qτ_λ at distance ≥ λ/2 is ≤ Cℓ(δλ)^{−3}, so |𝓛F̃| ≤ CΣ_kH(δ2^k)^{−3} ≤ CΣ_k2^k2^{−3k/2} ≤ C, because H < 2^kℓ and δ2^k ≥ 2^{k/2}; for ℓ < δ/64 F̃ = 0; (b3) BMO norm ≤ C. In S6(c) all frequencies of f occur, so the result is S_high ≤ C(1+log H)A+(C/H)S, S = S_low+S_high. With a fixed large H: S ≤ C(1+log K)^{1/2}A, and log K ≤ C log log(16/δ). ∎

### 8. Remarks

Consistency: for the sets of `constructor_A5.md` with n_k = k(log k)^κ Theorem A gives (log K)^{−1/2}, the example (log K)^{−(1−κ)/2}.
Numerics (own program; U = 256, 𝒥 = 3; Λ = 99 points in the coset a, a hole, then 411 integers; λ at the distance 152 above the hole; 26 values of ζ): all ν_p ≥ 0. Mass of ν^λ within 0.75 of the hole:

| a | 0.02 | 0.05 | 0.2 |
|---|---|---|---|
| ζ = 0 (Mordell) | 0.570 | 0.494 | 0.237 |
| mean over ζ | 0.106 | 0.208 | 0.196 |

a = 0.02, ζ = 0, 0.05, 0.125, G_λ from (2.3) (jumps with |p| < 3000): the transform is 1.000 at λ and < 0.001 at nine other points of Λ; |G_λ| ≤ 1.6, 1.2, 1.1 at the distances ≥ 2^{−k} from the ends. Formula (1.7) was compared with S_0(ξ)/(π(ξ−p)) for ζ = 0.1, p = e_0, e_3, e_40 and four ξ: differences ≤ 10^{−5}.

*Remarks of the coordinator.*
- (3.2): the cells have the lengths l_n = e_{n+1}−e_n ∈ [7/8,1]. Comparing ∫_{e_n}^{e_n+1/2}g with ½∫_{e_n}^{e_{n+1}}g costs in addition ½Σ(1−l_n)·max g_y ≤ (1/16)max g_y ≤ C/y².
- Lemma 3 (b): W = w(D²−r²)/((w²+r²)(w²+D²)) ≥ c/w for r ≤ w ≤ D+1, because D ≥ 64r. The intervals (x_r,x_r+φ_r) for different r lie in different gaps of E, so their contributions can be added.
- Lemma 3 is used for D ≥ 2C_2K only, and Λ enters through the points x_r, u_r, which do not depend on ζ. This is why one can compare two values of ζ.
- "Q ≥ 3 fixed" in the comparison with the upper bound can be replaced by "Q > 1 fixed", by the rate in Part VI.
- *Own program* (one dangerous jump at one place, and many jumps at many scales; U = 256, 1024, 4096; 33 values of ζ; r = 2): all ν_p ≥ 0, all cells ≤ 1, and 𝔼ν^λ(R)·H(D)·log(D/r)/min(1,λ/D)^{1/2} ≤ 0.32. This is no violation of Lemma 3, but weak evidence: for such small U the factor 1/H(D) hides the gain 1/log(D/r); the largest mean masses are still 0.4 to 0.5 (for ζ = 0: 0.7 to 0.8).

*Remarks of the hostile reader (20:04 PT).*
- [R1] (5.5): the amplitudes c_θ are used on 2Q; so 2Q ⊂ 𝒱 is needed. In Section 6 this holds.
- [R2] Lemma 3 (b): the intervals for different r are disjoint, because they lie in different gaps of Λ; e′ ≥ D−1/8 ≥ C_2K, so H(e′) ≥ cH(D).
- [R3] Section 2: Σν_p = 1 needs that (3.1) holds uniformly for the partial products, so that no mass is lost at infinity. This is so.
- [R4] (4.1): the bound C(|p|ℓ)^{−M+i} is for i ≤ 3 < M. The frequency λ gets the total weight Cb(1/ℓ)/λ; this is used in (5.5).
- *Why the averaging works, numerically.* For the worst type of sets (integers up to the distance D = 0.9U, a hole, then a coset lower by a = q/log D, the best of q = ¼, ½, 1, 2) the quantity ν^λ(R)·H(D)·log(D/r) is 2.23, 3.35, 4.46, 5.29 for Mordell's functions and U = 2^8, 2^12, 2^16, 2^19; for the mean over ζ it is 1.15, 1.29, 1.39, 1.45. So the modulation removes the growth ~ log D. (Theorem A itself cannot be tested: (log K)^{1/2} < 2 for all sizes within reach.)
