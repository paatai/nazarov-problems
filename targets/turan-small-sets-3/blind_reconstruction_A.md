Curated by Paata Ivanisvili

# Blind reconstruction A — Turán's lemma with small exceptional sets (problem N234)

**Input.** Only `blind_statements_A.md` (md5 65b76f3282c18581a54151d093a7184b, opened 22 December 2026, 05:51 PT). No other file of the folder, none of the forbidden files, no sheet, no git history. Level 1. First version 06:12 PT (Sections 2–5; the edge estimate was missing). Literature search from 06:13 PT; Section 6 added 06:17 PT. Final version 06:18 PT. Code: `code_blind_A/`.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| **Proposition R** | **VALID** (even with √(2n)·e^{8|E|^{1/4}n} in place of 30n²·e^{6√2|E|^{1/4}n}) | Sections 2, 6 |
| **Theorem C** | **VALID** (even with n in place of n^{5/2} and 8√r in place of 6√(2r)) | Sections 3, 6 |
| **Corollary C1** | **VALID** | Section 4.1 |
| **Corollary C2** | **VALID** | Section 4.2 |
| **Theorem D** | **VALID** (even with n in place of n^{5/2} and max(|E|^{1/4}, τ^{1/6}) in place of max(|E|^{1/6}, τ^{1/12})) | Sections 5, 6 |
| **Corollary D1** | **VALID** | Section 5.3 |

No correction of the statements is needed.

**Route.** (1) *Edge estimate* (Section 6): for a ∈ (0,1/4], sup_I|P| ≤ √(2n)·e^{8√a·n}·sup_{[a,1−a]}|P|. This reduces everything to points t₀ at distance ≥ r from the end points. (2) *Interior estimate* (Sections 3, 5): apply (L) on the lattice t₀ ± srk/N with a random dilation s ∈ [1/2,1]. Lattice points in E become holes; their expected number is O(N|E|/r). The 8n−2 outermost points can never be holes. In C they avoid E because |N_δ(E)| is small; in D they are handled by (T) on two short intervals, which is where the spread enters.

**Provenance of step (1).** My own attempts to prove the edge estimate before the literature search did not succeed (05:52–06:12 PT). The proof in Section 6 follows R. Zhang, *Optimal extrapolation bounds for sparse Fourier sums*, arXiv:2607.10501v2 (13 October 2026), found in the search after 06:13 PT. This is a preprint, so the complete proof is reproduced here, with the sup norm, and I checked it line by line and numerically (`check_lemma_E.py`). Everything else is my own.

Conventions: all statements are read with the convention that "M ≤ K m_E" means M = 0 when m_E = 0. P is continuous, so M is attained. β = 128e/π, log β < 4.71.

## 1. Remarks on the statements

- If |E| = 0, then I∖E is dense in I and m_E = M, so every statement is trivial. Below |E| > 0 where needed.
- (L) is applied to f(x) = P(t₀ + σx) for real σ: this is Σ b_je^{λ_jx} with b_j = c_je^{iρ_jt₀} and λ_j = iσρ_j, so (L) applies (it allows complex λ_j).
- In C2 the set N_δ(E) ⊂ ℝ contains (y−δ, y+δ) for every y ∈ E, so |N_δ(E)| ≥ 2δ when E ≠ ∅.

## 2. Proposition R

**2.1 Proof.** Let a = |E|^{1/2} ∈ (0, 1/4]. By the edge estimate (E) of Section 6, M ≤ 30n²e^{6√(2a)n}sup_{[a,1−a]}|P|, and 6√(2a) = 6√2|E|^{1/4}. Let t₀ ∈ [a, 1−a] and f(x) = P(t₀ + ax), x ∈ [−1,1]; f is an n-term sum. Let X = {x ∈ [−1,1] : t₀+ax ∈ E}. X is measurable, |X| = a^{−1}|E ∩ [t₀−a,t₀+a]| ≤ |E|/a = |E|^{1/2} ≤ 1. If x ∈ [−1,1]∖X, then t₀+ax ∈ I∖E. By the hypothesis and the monotonicity of B_c,
 |P(t₀)| = |f(0)| ≤ exp{B_c(|X|)n+ε_n}sup_{[−1,1]∖X}|f| ≤ exp{B_c(|E|^{1/2})n+ε_n}m_E.
Take the supremum over t₀ and insert it into the first inequality. ∎

**2.2 Remark.** The hypothesis of R controls only the centre of a symmetric interval. If |P| attains M at a point t* < |E|^{1/2}, a symmetric interval around t* inside I has radius ≤ t*, and |X| can be as large as |E|/t*. So some estimate near the end points that does not use B_c is unavoidable. With 6.2 below, R holds in the form M ≤ √(2n)·exp{8|E|^{1/4}n+B_c(|E|^{1/2})n+ε_n}·m_E.

## 3. Theorem C

**3.1 Interior estimate (complete proof).** *Let n ≥ 1, P an n-term sum, E ⊂ I measurable, 0 < δ ≤ r ≤ 1/4, |N_δ(E)| ≤ r/32, and t₀ ∈ [r, 1−r]. Then |P(t₀)| ≤ 64(nr/δ)^{1/2}e^{C₁n|E|/δ}m_E with C₁ = 872 log β.*

*Proof.* Let N = 16n⌈r/δ⌉, an integer with 16n ≤ N ≤ 32nr/δ. For s ∈ [1/2,1] let f_s(x) = P(t₀+srx) and x_k^± = x_k^±(s) = t₀ ± srk/N, 1 ≤ k ≤ N. All x_k^± lie in [t₀−r, t₀+r] ⊂ I. Let O = {N−8n+3, …, N} (the 8n−2 outer indices) and
 J(s) = {k ≤ N−8n+2 : x_k^+ ∈ E or x_k^− ∈ E}, h(s) = |J(s)|.
Let s be uniformly distributed in [1/2,1] (density 2).

(i) *The outer points.* For k ∈ O, |x_k^+ − (t₀+sr)| = sr(N−k)/N ≤ r(8n−3)/N < δ/2. So if some x_k^+, k ∈ O, lies in E, then t₀+sr ∈ N_δ(E). As s ↦ t₀+sr has derivative r, this has probability ≤ 2|N_δ(E)|/r ≤ 1/16. The same holds for the points x_k^−. So with probability ≥ 7/8 no outer point lies in E.

(ii) *The holes.* For fixed k the point x_k^+ has the density 2N/(rk) on [t₀+rk/(2N), t₀+rk/N]. Let E⁺ = (E−t₀)∩(0,r]. Then
 Σ_kP(x_k^+ ∈ E) ≤ ∫_{E⁺}Σ_{k≥1: Ny/r ≤ k ≤ 2Ny/r}(2N/(rk))dy ≤ (1+ln 2)(2N/r)|E⁺|,
because for A = Ny/r the sum Σ_{A≤k≤2A, k≥1}1/k is 0 if A < 1/2 and at most 1/⌈A⌉+ln(2A/⌈A⌉) ≤ 1+ln 2 otherwise. With the same bound for x_k^−, E h(s) ≤ 2(1+ln 2)N|E|/r ≤ 3.4N|E|/r ≤ 109n|E|/δ. By Markov's inequality h(s) ≤ 436n|E|/δ with probability ≥ 3/4.

(iii) Fix s with both properties (probability ≥ 5/8). Then J(s) ⊂ {1, …, N−8n+2}, and for every k ∉ J(s) both points x_k^± lie in I∖E (for k ∈ O by (i), for the other k by the definition of J(s)). (L) for f_s with J = J(s) gives
 |P(t₀)| = |f_s(0)| ≤ (128N)^{1/2}β^{2h(s)}max_{k∉J(s)}max(|P(x_k^+)|,|P(x_k^−)|) ≤ (128·32nr/δ)^{1/2}β^{872n|E|/δ}m_E. ∎

(The measurability in s is clear: s ↦ 1_E(t₀ ± srk/N) is measurable.)

**3.2 Proof of C.** By the edge estimate (E) of Section 6 with a = r ≤ 1/4, M ≤ 30n²e^{6√(2r)n}sup_{[r,1−r]}|P|, and by 3.1 sup_{[r,1−r]}|P| ≤ 64(nr/δ)^{1/2}e^{C₁n|E|/δ}m_E. Together M ≤ 1920n^{5/2}(r/δ)^{1/2}exp{6√(2r)n + C₁n|E|/δ}m_E, which is C. (With 6.2 directly: M ≤ 64√2·n(r/δ)^{1/2}exp{8√r·n+C₁n|E|/δ}m_E.) ∎

**3.3 Remarks.** The hypothesis |N_δ(E)| ≤ r/32 is used only in (i): the 8n−2 outer points of (L), which can never be holes, must avoid E. The term Cn|E|/δ is the cost of the holes, and (r/δ)^{1/2} comes from (128N)^{1/2}. No assumption on the frequencies is used.

## 4. The corollaries of C

**4.1 C1.** Let E be a union of at most m intervals, ε := m|E| ≤ c. If |E| = 0 the claim is trivial (Section 1). Otherwise let δ = (|E|²/m)^{1/3} and r = 32|E|+64mδ. N_δ(E) is contained in the union of the ≤ m intervals enlarged by δ on both sides, so |N_δ(E)| ≤ |E|+2mδ = r/32. Next δ ≤ r, and r = 32|E|+64(m|E|)^{2/3} ≤ 96ε^{2/3} ≤ 1/4 for c small (|E| ≤ m|E| = ε). Theorem C gives the exponent 6√(2r)n + Cn|E|/δ with √r ≤ √(96)ε^{1/3} and |E|/δ = (m|E|)^{1/3}, and the factor (r/δ)^{1/2} = (32|E|/δ+64m)^{1/2} ≤ (32ε^{1/3}+64m)^{1/2} ≤ 10m^{1/2}. This is C1. ∎

**4.2 C2.** Let r = max(δ, 32|N_δ(E)|). Then 0 < δ ≤ r ≤ 1/4 (as δ ≤ 1/4 and 32|N_δ(E)| ≤ 1/4) and |N_δ(E)| ≤ r/32. By C,
 log(M/m_E) ≤ log C + (5/2)log n + ½log(r/δ) + 6√(2r)n + Cn|E|/δ.
Since E ≠ ∅, |N_δ(E)| ≥ 2δ, so √r ≤ √δ+√32|N_δ(E)|^{1/2} ≤ 7|N_δ(E)|^{1/2}. Moreover ½log(r/δ) ≤ log(1/δ), and log C+(5/2)log n ≤ C′log(n/δ) because log(n/δ) ≥ log 8 for n ≥ 2, δ ≤ 1/4. This is C2. ∎

## 5. Theorem D

**5.1 Interior estimate with small spread (complete proof).** *Let n ≥ 2, P an n-term sum with spread Λ, E ⊂ I measurable, 0 < |E|, τ = Λ|E|²/n, V := max(|E|^{1/4}, τ^{1/6}) ≤ 1/13, r := V², and t₀ ∈ [r, 1−r]. Then |P(t₀)| ≤ 48(n/|E|)^{1/2}e^{C₂nV}m_E with an absolute C₂.*

*Proof.* Let K = max{16, ⌈τ/(|E|V³)⌉} and N = Kn. Since τ ≤ V⁶ and |E| ≤ V⁴ ≤ 1:
 K ≤ 17+V³/|E| ≤ 18/|E|, K|E|/r ≤ 17|E|/V²+τ/V⁵ ≤ 17V²+V ≤ 3V.
Let ℓ = 8nr/N = 8r/K ≤ r/2 and θ = 16|E|/r. Take s uniform in [1/2,1], the points x_k^± and J(s), h(s) as in 3.1, and the intervals J⁺(s) = [t₀+sr−ℓ, t₀+sr], J⁻(s) = [t₀−sr, t₀−sr+ℓ] ⊂ [t₀−r,t₀+r] ⊂ I. For k ∈ O the point x_k^± lies in J^±(s), since sr(8n−3)/N < ℓ.
(i) y ∈ J⁺(s) means t₀+sr ∈ [y, y+ℓ], which has probability ≤ 2ℓ/r. So E|E∩J⁺(s)| ≤ 2ℓ|E|/r and P(|E∩J⁺(s)| > θℓ) ≤ 2|E|/(rθ) = 1/8; the same for J⁻.
(ii) As in 3.1, E h(s) ≤ 3.4N|E|/r, so h(s) ≤ 13.6N|E|/r with probability ≥ 3/4.
(iii) Fix s with |E∩J^±(s)| ≤ θℓ and h(s) ≤ 13.6N|E|/r (probability ≥ 1/2). Rescale J^±(s) to [0,1]: Q(σ) = P(α+ℓσ) is an n-term sum with spread ℓΛ, and its exceptional set has measure ≤ θ. In (T), with x = θ,
 √θ = 4|E|^{1/2}/V ≤ 4V, ℓΛθ/(n−1) ≤ 2·128Λ|E|/(Kn) = 256τ/(K|E|) ≤ 256V³,
so u ≤ 6.35V ≤ 1/2, and (T) gives sup_{J^±(s)}|P| ≤ e^{7.2u(n−1)}sup_{J^±(s)∖E}|P| ≤ e^{46nV}m_E. Now (L) with J = J(s): for k ∉ J(s) and k ≤ N−8n+2 both points are in I∖E; for k ∈ O both points are in J^±(s). So
 |P(t₀)| ≤ (128N)^{1/2}β^{2h(s)}e^{46nV}m_E, with 128N ≤ 2304n/|E| and 2h(s)log β ≤ 27.2·4.71·nK|E|/r ≤ 385nV. ∎

**5.2 Proof of D.** Let c = 13^{−6}. If |E| ≤ c and τ ≤ c, then V ≤ 1/13 and r = V² ≤ 1/4. By the edge estimate (E) of Section 6 with a = r, M ≤ 30n²e^{6√2Vn}sup_{[r,1−r]}|P|, and by 5.1
 M ≤ 1440n^{5/2}|E|^{−1/2}exp{(6√2+C₂)nV}m_E.
As |E|, τ ≤ 1, V = max(|E|^{1/4}, τ^{1/6}) ≤ max(|E|^{1/6}, τ^{1/12}). This is D, with a better exponent. (With 6.2 directly the prefactor is 48√2·n|E|^{−1/2}.) ∎

**5.3 D1 follows from D.** Let c₀ ∈ (0,1] and let C, c be the constants of D. Choose κ ≤ c so small that Cκ^{1/12} ≤ c₀/4, κ/2 ≤ c₀/4, and log C+(5/2)log n ≤ c₀n/4 for all n ≥ κ^{−1}log(1/κ). Suppose the hypotheses of D1 hold but Λ|E|² < κn. Then τ < κ ≤ c, |E| ≤ κ ≤ c, n ≥ κ^{−1}log(1/|E|) ≥ κ^{−1}log(1/κ), and D gives
 log(M/m_E) ≤ log C+(5/2)log n+½log(1/|E|)+Cnκ^{1/12} ≤ c₀n/4+κn/2+c₀n/4 < c₀n,
a contradiction (if m_E = 0, D gives M = 0, also a contradiction). ∎

## 6. The edge estimate

**(E)** *For every n ≥ 1, every n-term sum P and every a ∈ (0, 1/4]: sup_I|P| ≤ 30n²·e^{6√(2a)n}·sup_{[a,1−a]}|P|.*

**6.1 Lemma.** *Let g(t) = Σ_{j=1}^kv_je^{iλ_jt} with λ_j ∈ ℝ, v_j ∈ ℂ, k ≥ 1, and let ϑ ≥ 0. Then |g(1+ϑ)| ≤ √(2k)·e^{4k√ϑ}·sup_{[−1,1]}|g|.*

(In the preprint: Proposition 3.7, with 2√2·k·e^{4k√ϑ}‖g‖_{L²[−1,1]} on the right.)

*Proof.* Equal frequencies can be merged, which only decreases k; so let the λ_j be distinct and g ≢ 0. Put α = 4k, w(t) = e^{α(t−1)}, S = sup_{[−1,1]}|g|, and 𝓔(f) = ∫_{−∞}^1w|f|²dt for bounded continuous f.

*Step 1: removing one frequency.* Let f be a finite sum of exponentials with real frequencies and λ ∈ ℝ. Put
 b(t) = α∫_0^∞e^{−αs}e^{iλs}f(t−s)ds, h = f−b.
If f = e^{iμt}, then b = α/(α+i(μ−λ))·f and h = i(μ−λ)/(α+i(μ−λ))·f. So b and h have the frequencies of f, the coefficient of e^{iλt} in h is 0, b is bounded, and b′ = iλb+αh. Since |f|² = |h|²+|b|²+2Re(h·conj b) and (|b|²)′ = 2Re(b′·conj b) = 2αRe(h·conj b),
**(6.1)** |f|² = |h|²+|b|²+α^{−1}(|b|²)′.
Multiply by w and integrate over (−∞,1]. As ∫w(|b|²)′ = |b(1)|²−α∫w|b|²,
**(6.2)** 𝓔(f) = 𝓔(h)+α^{−1}|b(1)|².
Multiply (6.1) by (1−t)w instead. Integration by parts gives ∫(1−t)w(|b|²)′ = 𝓔(b)−α∫(1−t)w|b|² (the boundary terms vanish at t = 1 and at −∞), so
**(6.3)** ∫_{−∞}^1(1−t)w(|f|²−|h|²)dt = α^{−1}𝓔(b).

*Step 2: removing all frequencies.* Let f₀ = g and f_{j+1} = f_j−b_j, where b_j is the function b of Step 1 for f = f_j and λ = λ_{j+1}. Then f_j has its frequencies in {λ_{j+1}, …, λ_k}, and f_k = 0. By (6.2) α𝓔(g) = Σ_{j<k}|b_j(1)|² and 𝓔(f_j) ≤ 𝓔(g). By (6.3), summed over j, and 𝓔(b_j) ≤ 2𝓔(f_j)+2𝓔(f_{j+1}) ≤ 4𝓔(g),
 ∫_{−∞}^1(1−t)w|g|²dt ≤ (4k/α)𝓔(g) = 𝓔(g).
For t ≤ −1 we have 1 ≤ (1−t)/2. So ∫_{−∞}^{−1}w|g|² ≤ ½𝓔(g), hence 𝓔(g) ≤ 2∫_{−1}^1w|g|² ≤ 2S²/α, and
**(6.4)** Σ_{j=0}^{k−1}|b_j(1)|² ≤ 2S².

*Step 3: reconstruction.* From b_j′ = iλ_{j+1}b_j+αf_{j+1}, for r ≥ 0, b_j(1+r) = e^{iλ_{j+1}r}b_j(1)+α∫_0^re^{iλ_{j+1}(r−s)}f_{j+1}(1+s)ds. As f_j = b_j+f_{j+1},
 |f_j(1+r)| ≤ |b_j(1)|+|f_{j+1}(1+r)|+α∫_0^r|f_{j+1}(1+s)|ds.
Let Φ_m(r) = Σ_{ℓ=0}^mC(m,ℓ)(αr)^ℓ/ℓ!; by Pascal's rule Φ_{m+1}(r) = Φ_m(r)+α∫_0^rΦ_m(s)ds. Since f_k = 0, induction on k−j gives |f_j(1+r)| ≤ Σ_{m=j}^{k−1}|b_m(1)|Φ_{m−j}(r). By C(m,ℓ) ≤ m^ℓ/ℓ! and (ℓ!)² ≥ (2ℓ)!/4^ℓ, for m ≤ k−1
 Φ_m(r) ≤ Σ_ℓ(mαr)^ℓ/(ℓ!)² ≤ Σ_ℓ(2√(mαr))^{2ℓ}/(2ℓ)! ≤ e^{2√(mαr)} ≤ e^{4k√r}.
With j = 0, r = ϑ, the Cauchy–Schwarz inequality and (6.4): |g(1+ϑ)| ≤ (Σ|b_m(1)|²)^{1/2}(Σ_{m<k}Φ_m(ϑ)²)^{1/2} ≤ √2·S·√k·e^{4k√ϑ}. ∎

**6.2 Proof of (E), in a stronger form.** *For a ∈ (0,1/4]: sup_I|P| ≤ √(2n)·e^{8√a·n}·sup_{[a,1−a]}|P|.* Let H = (1−2a)/2 and t* ∈ I. For t* ∈ [a,1−a] nothing is to prove. For t* > 1−a let g(x) = P(½+Hx); this is an n-term sum with real frequencies, [−1,1] corresponds to [a,1−a], and t* to x* = (t*−½)/H ≤ 1/(1−2a) = 1+2a/(1−2a) ≤ 1+4a. By 6.1, |P(t*)| = |g(x*)| ≤ √(2n)·e^{4n√(4a)}·sup_{[a,1−a]}|P|. For t* < a use g(x) = P(½−Hx). Since 8√a ≤ 6√(2a) and √(2n) ≤ 30n², (E) follows. ∎

**6.3 Numbers.** `edge_growth.py` (Lawson's algorithm for fixed frequencies, then optimization over the frequencies; n = 4, 6, 8, 10; a = 0.05, 0.02) finds a largest ratio |P(0)|/sup_{[a,1−a]}|P| close to the value T_{n−1}(1/(1−2a)) for polynomials of degree n−1 (at most 1.2 times this value), with near-extremal frequencies close together. This is far below the bound. Polynomials are limits of n-term sums, so the exponent cannot be better than (2+o(1))√a·n; the factor √a is right.

## 7. Literature

Searched after the first version (06:12 PT) was saved. No text from a copy of this repository appeared.

- *Edge estimate.* R. Zhang, arXiv:2607.10501v2, Theorem 1.1: |g(x)| ≤ C k e^{4k·arcosh x}‖g‖_{L²[−1,1]} for x ≥ 1 and k-term sums with arbitrary real frequencies; optimal in the exponent up to a constant. Before it: X. Chen, E. Price (ICALP 2019), with the exponent O(k²log k·ϑ). The concentration step (Step 2) has a variant in T. Erdélyi, *Inequalities for exponential sums*, arXiv:1602.02315, Theorem 3.1 (see also Sb. Math. 208 (2017), 433–464).
- *Real exponents.* P. Borwein, T. Erdélyi, *Pointwise Remez- and Nikolskii-type inequalities for exponential sums*, Math. Ann. 316 (2000), 39–60: Remez-type inequalities for sums Σa_je^{λ_jt} with real λ_j. Such results are for real exponents; Erdélyi (2017) notes that the Descartes system methods behind them work only for real exponents.
- *Turán's lemma.* F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, St. Petersburg Math. J. 5 (1994), 663–717: sup_I|p| ≤ (A|I|/|E|)^{n−1}sup_E|p| for all measurable E ⊂ I. This loses A^{n−1} even when E is almost all of I. F. L. Nazarov, *Complete version of Turán's lemma for trigonometric polynomials on the unit circumference*, Oper. Theory Adv. Appl. 113 (2000), 239–246: for n-term trigonometric polynomials (integer frequencies) on the circle 𝕋 and μ(E) ≥ 1/3, ‖p‖_{L^q(𝕋)} ≤ e^{A(n−1)μ(𝕋∖E)}‖p‖_{L^q(E)}, 0 ≤ q ≤ 2. This is a periodic analogue, in L^q with q ≤ 2, of the question of the sheet.
- I found no result that contains Theorem C or Theorem D, and none for general measurable E ⊂ I with arbitrary real frequencies.
