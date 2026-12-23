Curated by Paata Ivanisvili

# N076 (P067-Q6): the exact constants in the Jancovici–Lebowitz–Manificat law for 1 < α ≤ 2

Target `jlm-constants-2`. Constructor A, Monday 21 December 2026, 21:38–21:41 PT.

**Status: PROVED (awaiting hostile audit and blind reconstruction).** For the number n(r) of zeros of the Gaussian entire function in {|z|<r}: L(α,δ) = −(2/3)δ³ for every α ∈ (1,2), δ > 0 (one-sided limits as well), and for α = 2 the tail version with the constants Z_p of Ghosh and Nishry. The proof is complete and uses no published theorem on the subject. Not claimed: anything for α ≤ 1.

---

## 1. Claims

> **Notation.** ζ_0,ζ_1,… independent standard complex Gaussian (density π^{−1}e^{−|w|²}), F(z) = Σ_{k≥0}ζ_kz^k/√k!, n(r) = number of zeros in {|z|<r}. ψ(x) = x log x−x+1 for x > 0, ψ(0) = 1. For p ≥ 0, p ≠ 1: Z_p = ∫_0^∞(ψ(p)−ψ(x))_+dx.
>
> **Theorem 1.** For 1 < α < 2 and δ > 0,
>  lim_{r→∞}r^{−(3α−2)}log P{n(r)−r² > δr^α} = lim_{r→∞}r^{−(3α−2)}log P{n(r)−r² < −δr^α} = −(2/3)δ³.
> Hence L(α,δ) = lim r^{−(3α−2)}log P{|n(r)−r²| > δr^α} exists and equals −(2/3)δ³.
>
> **Theorem 2.** lim r^{−4}log P{n(r) ≤ pr²} = −Z_p for 0 ≤ p < 1, and lim r^{−4}log P{n(r) ≥ pr²} = −Z_p for p > 1. Hence L(2,δ) = lim r^{−4}log P{|n(r)−r²| > δr²} equals −min(Z_{1−δ},Z_{1+δ}) for 0 < δ < 1 and −Z_{1+δ} for δ ≥ 1.
>
> **Lemma 0.** Z_p = |∫_p^qx log x dx|, where q = e if p = 0; q ≠ p, q(log q−1) = p(log p−1) if p ∈ (0,1)∪(1,e); q = 0 if p ≥ e.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Lemma 0, Theorems 1 and 2 | [proved], §§3–7 |
| α = 1 | not claimed (open) |

## 3. Preliminaries
C denotes constants that depend only on the fixed parameters (α, δ, p, K); r is large.

**Lemma 0, proof.** ψ' = log x: ψ decreases on [0,1] from 1 to 0 and increases on [1,∞); ψ(e) = 1. So {x ≥ 0 : ψ(x) < ψ(p)} is an interval with endpoints p and q, q as in the statement (ψ(q) = ψ(p) means q log q−q = p log p−p; for p ≥ e, ψ(p) ≥ 1 = ψ(0) and the interval is [0,p) or (0,p)). Integrating by parts over this interval (a,b), Z_p = [x(ψ(p)−ψ(x))]_a^b+∫_a^bx log x dx, and the boundary terms vanish. ∎ Z_p is continuous in p ∈ [0,∞), by dominated convergence.

*Stirling.* Let λ_k = λ_k(r) = e^{−r²}r^{2k}/k!, so Σ_kλ_k = 1. As log k! = k log k−k+½log(2πk)+ϑ_k, 0 < ϑ_k < 1/12, for k ≥ 1,
 (3.1) −log λ_k = r²ψ(k/r²)+½log(2πk)+ϑ_k (k ≥ 1), −log λ_0 = r²ψ(0).
We write log⁺(2πk) := log(2πk) for k ≥ 1 and 0 for k = 0.

*The process on the circle.* g_r(θ) = e^{−r²/2}F(re^{iθ}) = Σ_kζ_k√λ_k e^{ikθ}, A_r = (1/2π)∫_0^{2π}log|g_r(θ)|dθ (finite almost surely).

**Two sums.** For S > 0 let W_S = {k ∈ ℤ, k ≥ 0 : r²ψ(k/r²) ≤ S}; by convexity of ψ it consists of consecutive integers. Let M_S = |W_S|, Σ_S = Σ_{k≥0}(S−r²ψ(k/r²))_+.
 (3.2) If S = S(r) → ∞ and S = o(r²): M_S = (1+o(1))2r√(2S), Σ_S = (1+o(1))(4√2/3)rS^{3/2}.
 (3.3) If S = r²ψ(p)+o(r²), p ≥ 0 fixed: M_S = O(r²), and Σ_S = r⁴Z_p+o(r⁴).
 (3.4) M_S ≥ r√S−1 for all S > 0.
*Proof.* ψ(1+x) = ½x²(1+O(|x|)) for |x| ≤ ½ and ψ is bounded below by a positive constant for |x| ≥ ½. In (3.2) therefore W_S ⊂ {|k−r²| ≤ r²/2}, and with y = k−r², r²ψ(k/r²) = (y²/2r²)(1+O(√S/r)) on W_S, where |y| ≤ r√(2S)(1+o(1)). The number of such k is 2r√(2S)(1+o(1)) (note r√S → ∞), and Σ_S = Σ_{|y|≤r√(2S)}(S−y²/2r²)+O(M_S·S·√S/r) + O(S) = 2(S·r√(2S)−(r√(2S))³/(6r²))+o(rS^{3/2}) = (4√2/3)rS^{3/2}+o(rS^{3/2}); here the error S² is o(rS^{3/2}) since √S = o(r), and the comparison of the sum with the integral costs O(S) (monotone on each side of r²). (3.3): the functions x ↦ (S/r²−ψ(x))_+ are bounded and of bounded variation, uniformly in r, with uniformly bounded support, so r^{−2}Σ_k(S/r²−ψ(k/r²))_+ = ∫_0^∞(S/r²−ψ(x))_+dx+O(r^{−2}) → Z_p. (3.4): ψ(1+x) = (1+x)log(1+x)−x ≤ (1+x)x−x = x² for x ≥ 0; so r²ψ(k/r²) ≤ (k−r²)²/r² ≤ S for all integers k with 0 ≤ k−r² ≤ r√S, and there are at least r√S−1 of them. ∎

## 4. Upper bounds, step 1: Jensen's formula
**Lemma 1.** Let m > 0, m ≠ r², ρ = √m, s_0 = (r²/2)ψ(m/r²). If m < r² and n(r) ≤ m, or if m > r² and n(r) ≥ m, then A_r ≤ A_ρ−s_0.
*Proof.* Jensen's formula for r_1 < r_2 (F(0) ≠ 0 almost surely): (1/2π)∫log|F(r_2e^{iθ})|dθ−(1/2π)∫log|F(r_1e^{iθ})|dθ = ∫_{r_1}^{r_2}n(t)dt/t; so A_{r_2}−A_{r_1} = ∫_{r_1}^{r_2}n(t)dt/t−½(r_2²−r_1²). If n(r) ≤ m < r², then n(t) ≤ m for ρ ≤ t ≤ r, and A_r−A_ρ ≤ m log(r/ρ)−½(r²−m) = −½(m log(m/r²)−m+r²) = −s_0. If n(r) ≥ m > r², then n(t) ≥ m for r ≤ t ≤ ρ, and A_ρ−A_r ≥ m log(ρ/r)−½(m−r²) = s_0. ∎

**Lemma 2.** P{A_ρ ≥ 3 log r} ≤ e^{1−r⁶/2} for all ρ > 0, r ≥ 1.
*Proof.* By Jensen's inequality and Parseval's identity 2A_ρ ≤ log((1/2π)∫|g_ρ|²dθ) = log Σ_kλ_k(ρ)|ζ_k|². As −log(1−x) ≤ 2x for 0 ≤ x ≤ ½, E exp(½Σλ_k|ζ_k|²) = Π_k(1−λ_k/2)^{−1} ≤ exp(Σλ_k) = e. Use Chebyshev's inequality at the level r⁶. ∎

## 5. Upper bounds, step 2: few points on the circle
**Lemma 3.** Let s ≥ 1, M ∈ ℕ, and let W be a set of M consecutive non-negative integers. Then
 P{A_r ≤ −s} ≤ e^{−2Ms+M}(1+2s)^M Π_{k∈W}(Mλ_k)^{−1}.
*Proof.* Let ω_j = 2πj/M, G_j = g_r(ω_j), 0 ≤ j < M. By periodicity A_r = (1/2π)∫_0^{2π}(1/M)Σ_jlog|g_r(φ+ω_j)|dφ. Let 0 < τ < 2. By convexity of exp, e^{−τMA_r} ≤ (1/2π)∫_0^{2π}Π_j|g_r(φ+ω_j)|^{−τ}dφ, and since the law of F is rotation invariant, E e^{−τMA_r} ≤ E Π_j|G_j|^{−τ}.
(G_j) is a centred complex Gaussian vector with covariance matrix Γ_{jl} = E G_jḠ_l = Σ_kλ_ke^{ik(ω_j−ω_l)}, Γ_{jj} = 1. Γ is circulant; its eigenvalues are Σ_jΣ_kλ_ke^{2πij(k−l)/M} = MΣ_{k≡l(M)}λ_k > 0, 0 ≤ l < M. Since W contains exactly one element of each residue class, det Γ ≥ Π_{k∈W}(Mλ_k).
As |x|^{−τ} ≤ |x|^{−τ}1_{|x|≤1}+1, Π_j|G_j|^{−τ} ≤ Σ_JΠ_{j∈J}|G_j|^{−τ}1_{|G_j|≤1}, J running over the subsets of {0,…,M−1}. The density of G_J = (G_j)_{j∈J} is at most (π^{|J|}det Γ_J)^{−1}, and ∫_{|w|≤1}|w|^{−τ}dA(w) = 2π/(2−τ). By the inequalities of Fischer and Hadamard, det Γ ≤ det Γ_J·Π_{j∉J}Γ_{jj} = det Γ_J. So E Π_j|G_j|^{−τ} ≤ Σ_J(2/(2−τ))^{|J|}/det Γ = (1+2/(2−τ))^M/det Γ. Take τ = 2−1/s ∈ [1,2). By Chebyshev's inequality P{A_r ≤ −s} ≤ e^{−τMs}(1+2s)^M/det Γ = e^{−2Ms+M}(1+2s)^M/det Γ. ∎

**Proposition 4.** Let K ≥ 1. There is C_K such that for r ≥ 10 and 1 ≤ s ≤ Kr²:
 log P{A_r ≤ −s} ≤ −Σ_{2s}+C_KM_{2s}(1+log s).
*Proof.* Apply Lemma 3 with W = W_{2s}, M = M_{2s} ≥ r√(2s)−1 ≥ r by (3.4) with S = 2s (r ≥ 10). By (3.1), −log(Mλ_k) ≤ r²ψ(k/r²)+½log⁺(2πk)+1−log M. For k ∈ W, ψ(k/r²) ≤ 2K, so k ≤ C_Kr² and ½log⁺(2πk) ≤ log r+C_K ≤ log M+C_K. So log P{A_r ≤ −s} ≤ −2Ms+M+M log(1+2s)+Σ_{k∈W}r²ψ(k/r²)+C_KM, and Σ_{k∈W}(2s−r²ψ(k/r²)) = Σ_{2s}. ∎

The point of the proposition is that M_{2s} ≍ r√s when s ≪ r²: only as many points are used on the circle as there are coefficients that matter. (With ≍ r² points the error term would be ≍ r²log r, which is not negligible for α ≤ 4/3.)

## 6. Proof of the upper bounds
**Theorem 1.** Let m = r²±δr^α. The events {n(r)−r² > δr^α}, {n(r)−r² < −δr^α} are contained in {n(r) ≥ m} (sign +), {n(r) ≤ m} (sign −; m > 0 for large r). In Lemma 1, s_0 = (r²/2)ψ(1±δr^{α−2}) = (δ²/4)r^{2α−2}(1+o(1)). Put s = s_0−3log r. As α > 1, s → ∞ and s = (δ²/4)r^{2α−2}(1+o(1)); as α < 2, s = o(r²). By Lemmas 1, 2 the probability of each event is at most e^{1−r⁶/2}+P{A_r ≤ −s}. By Proposition 4 and (3.2) with S = 2s, Σ_{2s} = (1+o(1))(4√2/3)r(2s)^{3/2} = (1+o(1))(16/3)rs^{3/2} = (1+o(1))(16/3)(δ³/8)r^{3α−2} = (1+o(1))(2/3)δ³r^{3α−2}, and M_{2s}(1+log s) = O(r^αlog r) = o(r^{3α−2}) because α > 1. Since 3α−2 < 4 < 6, the first term is negligible. So limsup r^{−(3α−2)}log P ≤ −(2/3)δ³ for both events.
**Theorem 2.** Let p ∈ (0,1)∪(1,∞), m = pr², s = (r²/2)ψ(p)−3log r. In the same way, with (3.3) for S = 2s = r²ψ(p)−6log r, the probability of {n(r) ≤ pr²} (p < 1) or {n(r) ≥ pr²} (p > 1) is at most e^{1−r⁶/2}+exp(−Z_pr⁴+o(r⁴)+O(r²log r)). For p = 0: P{n(r) = 0} ≤ P{n(r) ≤ p'r²} for every p' > 0, and Z_{p'} → Z_0. So limsup r^{−4}log P ≤ −Z_p in all cases. ∎

## 7. Proof of the lower bounds
**Lemma 5.** For integers m ≥ 0 let Ω_m be the event |ζ_m| ≥ 1, |ζ_k|√λ_k ≤ √λ_m/(4(k−m)²) for all k ≥ 0, k ≠ m. On Ω_m, n(r) = m; and
 −log P(Ω_m) = 1−Σ_{k≠m}log(1−e^{−t_k²}), t_k² = λ_m/(16(k−m)⁴λ_k).
*Proof.* On |z| = r: |Σ_{k≠m}ζ_kz^k/√k!|e^{−r²/2} ≤ Σ_{k≠m}|ζ_k|√λ_k ≤ √λ_m·¼·2·(π²/6) < √λ_m ≤ |ζ_mz^m/√m!|e^{−r²/2}. By Rouché's theorem F has as many zeros in {|z|<r} as ζ_mz^m/√m!, i.e. m. The formula follows from P{|ζ| ≥ 1} = e^{−1}, P{|ζ| ≤ t} = 1−e^{−t²} and independence. ∎

*Elementary bounds:* −log(1−e^{−x}) ≤ log(2/x) for 0 < x ≤ 1 (since 1−e^{−x} ≥ x−x²/2 ≥ x/2), and −log(1−e^{−x}) ≤ 2e^{−x} for x ≥ 1.

**Proposition 6.** Let m = m(r) ≥ 0 be integers with m ≤ C_0r², and Q = r²ψ(m/r²). Then for large r
 −log P(Ω_m) ≤ Σ_Q+C·M_{Q+C log r}·log r+C, C = C(C_0).
*Proof.* By (3.1), with an absolute constant c_1,
 (7.1) log(1/t_k²) = log(λ_k/λ_m)+log 16+4log|k−m| ≤ Q−r²ψ(k/r²)+½log⁺(2πm)−½log⁺(2πk)+4log|k−m|+c_1.
Fix C_2 = C_2(C_0) ≥ e² such that ψ(x) ≥ ½x log x for x ≥ C_2 and ½C_2log C_2 ≥ 4 max_{0≤x≤C_0}ψ(x)+8.
(i) *k > C_2r².* Then r²ψ(k/r²) ≥ ½k log C_2 ≥ k, and r²ψ(k/r²) ≥ ½C_2log C_2·r² ≥ 4Q; so by (7.1) log(1/t_k²) ≤ −¾r²ψ(k/r²)+C log k ≤ −½k for large r; t_k² ≥ e^{k/2} ≥ k, and these k contribute at most Σ2e^{−k} ≤ 1.
(ii) *k ≤ C_2r².* Then 4log|k−m|, ½log⁺(2πm) and ½log⁺(2πk) are ≤ C log r, so log(1/t_k²) ≤ Q−r²ψ(k/r²)+C_3log r. If r²ψ(k/r²) > Q+(C_3+1)log r, then t_k² ≥ r, and these k contribute at most (C_2r²+1)·2e^{−r} ≤ 1. The remaining k belong to W_{Q+(C_3+1)log r}; for them −log(1−e^{−t_k²}) ≤ max{log(2/t_k²),1} ≤ (Q−r²ψ(k/r²))_++C_3log r+1. Their sum is at most Σ_Q+M_{Q+(C_3+1)log r}(C_3log r+1). ∎

**Theorem 1.** For the first event take m = ⌊r²+δr^α⌋+1, for the second m = ⌈r²−δr^α⌉−1 (≥ 0 for large r). Then P(event) ≥ P(Ω_m). Here Q = r²ψ(1±δr^{α−2}+O(r^{−2})) = (δ²/2)r^{2α−2}(1+o(1)); as α > 1, Q/log r → ∞. By (3.2) with S = Q: Σ_Q = (1+o(1))(4√2/3)r(δ²/2)^{3/2}r^{3α−3} = (1+o(1))(2/3)δ³r^{3α−2}, and M_{Q+C log r}log r = O(r^αlog r) = o(r^{3α−2}). So liminf r^{−(3α−2)}log P ≥ −(2/3)δ³. With §6, both one-sided limits are −(2/3)δ³; the two-sided statement follows since max(P_+,P_−) ≤ P_++P_− ≤ 2max(P_+,P_−). **Theorem 1 is proved.** ∎

**Theorem 2.** Let m = ⌊pr²⌋ if 0 ≤ p < 1, and m = ⌈pr²⌉ if p > 1. The event in question contains Ω_m. Q = r²ψ(p)+O(1) (for p = 0, m = 0 and Q = r²ψ(0) exactly). By (3.3), Σ_Q = r⁴Z_p+o(r⁴), and M_{Q+C log r}log r = O(r²log r). So liminf r^{−4}log P ≥ −Z_p. *The two-sided form.* For 0 < δ < 1, P{n(r)−r² < −δr²} lies between P{n(r) ≤ (1−δ')r²} for any δ' ∈ (δ,1) and P{n(r) ≤ (1−δ)r²}; by continuity of Z its logarithm divided by r⁴ tends to −Z_{1−δ}. In the same way P{n(r)−r² > δr²} gives −Z_{1+δ} for every δ > 0. For δ ≥ 1 the event {n(r) < (1−δ)r²} is empty. **Theorem 2 is proved.** ∎

## 8. Edge cases and sanity checks
1. p = 0: Z_0 = ∫_0^e(x−x log x)dx = e²/4, Nishry's constant for the hole probability. The lower bound uses m = 0 (the constant term dominates).
2. *Matching of the two theorems:* ψ(1+x) ~ x²/2 gives Z_{1±δ} = ∫(δ²/2−x²/2)_+dx(1+o(1)) = (2/3)δ³(1+o(1)) as δ → 0, in agreement with Theorem 1 as α ↑ 2.
3. *Where α > 1 is used:* s_0 ≫ log r (Lemma 2 costs 3log r in s) and r^αlog r ≪ r^{3α−2}. *Where α < 2 is used:* s = o(r²), so that ψ may be replaced by its quadratic approximation.
4. *α ≤ 4/3:* nothing special happens; the number of points M ≍ r√s ≍ r^α is what matters, not r².
5. *Point probabilities.* The proof gives P{n(r) = m} ≥ exp(−(2/3)|b|³r^{3α−2}(1+o(1))) for m = r²+br^α+O(1), 1 < α < 2, and the matching upper bound: Theorem 5.2 of Ghosh–Nishry 2018 extended to 1 < α ≤ 4/3, with uniformity for b in compact subsets of ℝ∖{0}.
6. For p ≠ 0 the proof gives the error term O(r²log r) in Theorem 2.
7. *Numerical check made during the sweep (evidence only):* for r = 400, s = 5, 20, 80, 320 the ratio of max_M(2Ms+log det Γ) to (16/3)rs^{3/2} is 1.21, 1.08, 1.02, 1.00.

## 9. Match with the sheet
Verbatim: "to show that for α ≤ 2 and for δ > 0 there exists the limit lim_{r→∞}log P{|n(r)−r²| > δr^α}/r^{φ(α)} and to find its value", φ(α) = 3α−2 for 1 ≤ α ≤ 2. **Answered for 1 < α ≤ 2**: existence and value, tail version, one-sided versions included. For ½ < α < 1 the project's earlier verified theorem gives −δ²/(2c_1). *Stays open:* α = 1 (existence and value), where not even a conjectural value is known; and α = ½, which the source does not treat as a deviation regime. The sheet's items "existence and value for ½ < α ≤ 4/3" (now only α = 1 remains) and "the tail versions for 4/3 < α ≤ 2" are settled.

## 10. Literature and novelty
*Read:* S. Ghosh, A. Nishry, Constr. Approx. 48 (2018) 101–136, arXiv:1810.03268, §§2, 5, 6: Theorem 5.2 (4/3 < a < 2, point probabilities), and the remark that the lower bound "can, in fact, be shown to hold for a ∈ (1,2), and it is plausible that the results hold in this range"; S. Ghosh, A. Nishry, Comm. Pure Appl. Math. 72 (2019) 3–62, arXiv:1609.00084, Theorem 6; F. Nazarov, M. Sodin, A. Volberg, Comm. Math. Phys. 284 (2008) 833–865 (exponents). *Searched (21 December 2026):* full-text and abstract searches in OpenAlex and arXiv for "Jancovici" "Lebowitz" "Manificat" (23 items since 2024), large charge fluctuations of the one-component plasma (49), Weyl polynomials and large deviations (29), counting statistics of zeros of Gaussian functions (8); recent related work: A. Nishry, O. Yakir (hierarchical gas, 2025), and overcrowding results for hyperbolic and Ginibre models. Nothing on the constants for 1 < α ≤ 4/3 or on tail versions.
*Verdict:* Theorem 1 for 1 < α ≤ 4/3 and in the tail version for 4/3 < α < 2; Theorem 2 in the tail version: NEW AS FAR AS WE CAN TELL. *Credit:* the constants Z_p and the point asymptotics for α = 2 and 4/3 < α < 2 are due to Ghosh and Nishry; the lower bound for 1 < α < 2 was announced by them; the use of Jensen's formula and of the density of a Gaussian vector goes back to Sodin–Tsirelson (2005) and Nishry (2010); the new point is the number of sample points in Lemma 3 and Proposition 4.

## 11. Steps an auditor should attack hardest
1. Lemma 1: the direction of the inequality for excess (ρ > r), and that A_ρ is controlled by Lemma 2 for ρ = √m.
2. Lemma 3: expansion over subsets J, Fischer's inequality, and τ = 2−1/s; that W may be any block of consecutive integers.
3. Proposition 4: −log M cancels ½log(2πk) because M ≥ r; the constant is uniform in s.
4. Proposition 6(ii): the k with r²ψ(k/r²) > Q+C log r contribute O(1) in total, not O(r²).
5. (3.2): uniformity of the quadratic approximation.

## 12. Proposed sheet text
```latex
\textbf{Theorem.} For $1<\alpha<2$ and $\delta>0$,
\[
\lim_{r\to\infty}\frac{\log\mathbb P\{n(r)-r^2>\delta r^\alpha\}}{r^{3\alpha-2}}=\lim_{r\to\infty}\frac{\log\mathbb P\{n(r)-r^2<-\delta r^\alpha\}}{r^{3\alpha-2}}
=-\tfrac23\delta^3 ,
\]
so $L(\alpha,\delta)=-\frac23\delta^3$. For $\alpha=2$, $L(2,\delta)=-\min(Z_{1-\delta},Z_{1+\delta})$ if $0<\delta<1$ and $L(2,\delta)=-Z_{1+\delta}$ if
$\delta\ge1$, with the constants $Z_p$ of Ghosh and Nishry.

\emph{Proof in brief.} Let $A_r$ be the mean of $\log|F|-\frac12r^2$ over $|z|=r$. By Jensen's formula a deviation of $n(r)$ to $m$ zeros forces
$A_r\le A_{\sqrt m}-\frac{r^2}2\psi(m/r^2)$, $\psi(x)=x\log x-x+1$, and $A_{\sqrt m}$ is at most $3\log r$ up to a negligible event. The probability that
$A_r\le-s$ is estimated by the density of the Gaussian vector of values of $F$ at $M$ equidistant points; its covariance matrix is circulant, and
with $M\asymp r\sqrt s$, the number of Taylor coefficients whose size matters, the bound is
$\exp(-\sum_k(2s-r^2\psi(k/r^2))_++O(M\log s))$. For the lower bound one Taylor term dominates on the circle.

\emph{Still open:} $\alpha=1$.
```

---

## Errata after the audit
Added 21 December 2026, 23:54 PT, by the recorder. The text above is unchanged; no step of a proof is changed. Numbers 1–7 as in `audit_hostile_A.md`, Section 7.

**1 (Sections 1, 10, 12; Theorem 2 is not new).** The tail version at α = 2 is in print: S. Ghosh, A. Nishry, Comm. Pure Appl. Math. 72 (2019) 3–62, arXiv:1609.00084. The upper bound in their Theorem 6 is proved for the events {n(r) ≤ pr²}, p < 1, and {n(r) ≥ pr²}, p > 1 (Section 4.4, (4.13); for p > 1 the details are left to the reader), and Section 7.3 uses log P{n(r) ≤ pr²} ≥ −Z_pr⁴ + O(r² log² r). No uniformity in p is needed. Section 7 above is a second proof.

**2 (Theorem 2 and Section 12; simplification).** Z_{1+δ} < Z_{1−δ} for 0 < δ ≤ 1, because ψ(1−δ) − ψ(1+δ) = −∫_0^δ log(1−u²)du > 0 and Z_p is an increasing function of ψ(p). So L(2,δ) = −Z_{1+δ} for every δ > 0; the minimum and the case distinction at δ = 1 can be dropped.

**3 (Section 10, novelty).** New as far as we can tell is only the range 1 < α ≤ 4/3: the upper bound for the probability with the constant 2/3, hence the limit, and a written proof of the lower bound, which Ghosh and Nishry announced for all 1 < α < 2. For 4/3 < α < 2 the constant is theirs (point probabilities, stated without a written proof).

**4 (Sections 5 and 10, credit).** The estimate of Lemma 3 (a negative moment of the values at equidistant points, with exponent close to 2, and a circulant covariance matrix) is a variant of the method of J. Buckley, A. Nishry, R. Peled, M. Sodin, Probab. Theory Related Fields 171 (2018) 377–430, arXiv:1602.03076, Section 2.1 and Lemmas 10 and 15; there, too, the number of points is adapted to the problem.

**5 (Section 9).** α = ½ is not open: L(½,δ) = log P{|N(0,1)| > δ/√c_1} by the central limit theorem (Nazarov–Sodin, ICM 2010, Corollary 1.2) and Var n(r) ~ c_1r. Only α = 1 is open.

**6 (Section 9, α = 1).** For zeros of the Gaussian entire function no explicit value is known or conjectured at α = 1. For the Ginibre ensemble the rate function at α = 1 is explicit: Jancovici–Lebowitz–Manificat 1993, (2.9a)–(2.9b); M. Fenzl, G. Lambert, IMRN 2022, no. 10, 7420–7494, Proposition 1.2.

**7 (minor).** Section 12: the error term is O(M(1+log s)). Section 8, item 7: with a finer grid in M the last two ratios are 1.03 and 1.01.

**8 (addition of the recorder; Section 10).** For 1 < α < 2 the order r^(3α−2) of −log P was known, without r^(±ε): the proof in F. Nazarov, M. Sodin, A. Volberg, Comm. Math. Phys. 284 (2008), Section 3, ends with P ≤ exp(−cr^(3α−2)), c > 0 unspecified, and Krishnapur (2006), Theorem 4, has the lower bound exp(−γ³r^(3α−2)(1+o(1))) for the excess γr^α.
