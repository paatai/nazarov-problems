Curated by Paata Ivanisvili

# Blind reconstruction A — Turán's lemma with small exceptional sets (problem N234)

**Input.** Only `blind_statements_A.md` (md5 65b76f3282c18581a54151d093a7184b, opened 22 December 2026, 05:51 PT). No other file of the folder, none of the forbidden files, no sheet, no git history. Level 1. First version 06:12 PT (reductions written; literature not yet searched). Code: `code_blind_A/`.

## 0. Verdicts

All three main statements reduce to one estimate near the end points of I:

**(E) Edge estimate.** For every n ≥ 1, every n-term sum P and every a ∈ (0, 1/4]: sup_I|P| ≤ 30n²e^{6√(2a)n} sup_{[a,1−a]}|P|.

| Statement | Verdict | What is proved |
|---|---|---|
| (E) | @@VE@@ | Section 6 |
| **Proposition R** | @@VR@@ | R follows from (E) in three lines (Section 2). Conversely the proof of R needs an estimate of this kind, see 2.2 |
| **Theorem C** | @@VC@@ | C follows from (E) and (L) (Section 3: complete proof of the interior estimate, by (L) with a random dilation) |
| **Corollary C1** | **VALID given C** | complete deduction from C (Section 4.1) |
| **Corollary C2** | **VALID given C** | complete deduction from C (Section 4.2) |
| **Theorem D** | @@VD@@ | D follows from (E), (L) and (T) (Section 5), even with the better exponent max(|E|^{1/4}, τ^{1/6}) in place of max(|E|^{1/6}, τ^{1/12}) |
| **Corollary D1** | **VALID given D** | complete deduction from D (Section 5.3) |

Conventions: all statements are read with the convention that "M ≤ K m_E" means M = 0 when m_E = 0. P is continuous, so M is attained. β = 128e/π, log β < 4.71.

## 1. Remarks on the statements

- If |E| = 0, then I∖E is dense in I and m_E = M, so every statement is trivial. Below |E| > 0 where needed.
- (L) is applied to f(x) = P(t₀ + σx) for real σ: this is Σ b_je^{λ_jx} with b_j = c_je^{iρ_jt₀} and λ_j = iσρ_j, so (L) applies (it allows complex λ_j).
- In C2 the set N_δ(E) ⊂ ℝ contains (y−δ, y+δ) for every y ∈ E, so |N_δ(E)| ≥ 2δ when E ≠ ∅.

## 2. Proposition R

**2.1 R follows from (E).** Let a = |E|^{1/2} ∈ (0, 1/4]. By (E), M ≤ 30n²e^{6√(2a)n}sup_{[a,1−a]}|P|, and 6√(2a) = 6√2|E|^{1/4}. Let t₀ ∈ [a, 1−a] and f(x) = P(t₀ + ax), x ∈ [−1,1]; f is an n-term sum. Let X = {x ∈ [−1,1] : t₀+ax ∈ E}. X is measurable, |X| = a^{−1}|E ∩ [t₀−a,t₀+a]| ≤ |E|/a = |E|^{1/2} ≤ 1. If x ∈ [−1,1]∖X, then t₀+ax ∈ I∖E. By the hypothesis and the monotonicity of B_c,
 |P(t₀)| = |f(0)| ≤ exp{B_c(|X|)n+ε_n}sup_{[−1,1]∖X}|f| ≤ exp{B_c(|E|^{1/2})n+ε_n}m_E.
Take the supremum over t₀ and insert it into the first inequality. ∎

**2.2 Why an edge estimate is needed.** The hypothesis of R only controls the value at the centre of a symmetric interval. If |P| attains M at a point t* with t* < |E|^{1/2}, a symmetric interval around t* that lies in I has radius ρ ≤ t*, and then |X| can be as large as |E|/t*, which is not controlled by |E|^{1/2}. So the proof of R must compare the values near the end points with the values in the interior, independently of B_c. The constants 30n² and 6√2|E|^{1/4} = 6√(2a), a = |E|^{1/2}, are exactly the constants of (E).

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

**3.2 C follows from (E) and 3.1.** By (E) with a = r ≤ 1/4, M ≤ 30n²e^{6√(2r)n}sup_{[r,1−r]}|P|, and by 3.1 sup_{[r,1−r]}|P| ≤ 64(nr/δ)^{1/2}e^{C₁n|E|/δ}m_E. Together M ≤ 1920n^{5/2}(r/δ)^{1/2}exp{6√(2r)n + C₁n|E|/δ}m_E, which is C. ∎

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

**5.2 D follows from (E) and 5.1.** Let c = 13^{−6}. If |E| ≤ c and τ ≤ c, then V ≤ 1/13 and r = V² ≤ 1/4. By (E) with a = r, M ≤ 30n²e^{6√2Vn}sup_{[r,1−r]}|P|, and by 5.1
 M ≤ 1440n^{5/2}|E|^{−1/2}exp{(6√2+C₂)nV}m_E.
As |E|, τ ≤ 1, V = max(|E|^{1/4}, τ^{1/6}) ≤ max(|E|^{1/6}, τ^{1/12}). This is D, with a better exponent. ∎

**5.3 D1 follows from D.** Let c₀ ∈ (0,1] and let C, c be the constants of D. Choose κ ≤ c so small that Cκ^{1/12} ≤ c₀/4, κ/2 ≤ c₀/4, and log C+(5/2)log n ≤ c₀n/4 for all n ≥ κ^{−1}log(1/κ). Suppose the hypotheses of D1 hold but Λ|E|² < κn. Then τ < κ ≤ c, |E| ≤ κ ≤ c, n ≥ κ^{−1}log(1/|E|) ≥ κ^{−1}log(1/κ), and D gives
 log(M/m_E) ≤ log C+(5/2)log n+½log(1/|E|)+Cnκ^{1/12} ≤ c₀n/4+κn/2+c₀n/4 < c₀n,
a contradiction (if m_E = 0, D gives M = 0, also a contradiction). ∎

## 6. The edge estimate (E)

@@E@@

## 7. Literature

@@LIT@@
