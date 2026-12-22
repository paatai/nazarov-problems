Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): semi-one-sided uniqueness, sparse initial segments of Taylor series (problem N134)

Work started 21 December 2026, 21:47 PT. First version saved 21 December 2026, about 22:05 PT. Written from `blind_statements_A.md` alone.

STATUS: FIRST VERSION (complete proofs in short form; numerical checks and source checks still to be added).

## 0. Verdict table

| Claim | Verdict | Comment |
|---|---|---|
| Theorem 1 | VALID, proved | Jensen + one translation per exceptional coefficient, no loss of the exponent in n |
| Corollary 1 | VALID, proved | elementary |
| Theorem 2 | VALID, proved | averaging over the m-th roots of unity + Jensen |
| Theorem 3 | VALID, proved | averaging, then Theorem 1; a small monotonicity point has to be treated |
| Theorem 4 | VALID, proved | random periodization; the proof gives the claim already for C_Q > 4 log C/(δϑ) |

No extra hypothesis is needed.

## 1. The two-level Jensen lemma

**Lemma A.** Let G ∈ H², l ≥ 0 an integer with Ĝ(k) = 0 for 0 ≤ k < l, B ⊂ 𝕋 measurable, 0 < τ ≤ M, ‖G‖ ≤ M and ∫_B|G|² ≤ τ². Then for every κ ∈ [0,|B|]: |Ĝ(l)| ≤ √2 M^{1−κ}τ^κ.

*Proof.* Let Ĝ(l) ≠ 0. G_1 = z^{−l}G ∈ H², |G_1| = |G| on 𝕋, G_1(0) = Ĝ(l). By Jensen 2 log|Ĝ(l)| ≤ ∫_𝕋 log|G|². Put q = |B|. Concavity of log gives ∫_B log|G|² ≤ q log(τ²/q) and ∫_{𝕋∖B} log|G|² ≤ (1−q) log(M²/(1−q)) (empty terms are 0). The sum is ≤ 2q log τ + 2(1−q) log M + log 2, because −q log q − (1−q) log(1−q) ≤ log 2. So |Ĝ(l)| ≤ √2 M(τ/M)^q ≤ √2 M(τ/M)^κ. ∎

## 2. Theorem 2

G(x) = (1/m) Σ_{j=0}^{m−1} e(−jN/m) h(x + j/m) has Ĝ(k) = ĥ(k) if m | k − N, and Ĝ(k) = 0 otherwise. Put F′ = ∩_{j=0}^{m−1}(F − j/m), |F′| ≥ 1 − mβ > 0. Then ‖G‖ ≤ 1 and, by |G(x)|² ≤ (1/m)Σ_j|h(x+j/m)|² and F′ + j/m ⊂ F, ∫_{F′}|G|² ≤ ρ². For 0 ≤ k < N with m | N − k the number N − k is not in K, so Ĝ(k) = 0. Lemma A (l = N, M = 1, τ = ρ, κ = 1 − mβ) gives |ĥ(N)| ≤ √2ρ^{1−mβ}. ∎

## 3. Theorem 1

Let c_j = ĥ(N − k_j).

*Step 1: |c_j| ≤ √(8/3) ρ^{1−2β} for all j.* For j = n use Lemma A for h with l = N − k_n: |c_n| ≤ √2ρ^{1−β}. Let j < n, d = gcd(k_{j+1},…,k_n), d ∤ k_j, k_j/d = p/q in lowest terms, q ≥ 2. Choose a ∈ ℤ with ap ≡ ⌊q/2⌋ mod q and t = a/d. Then G(x) = e(−Nt)h(x+t) − h(x) has Ĝ(k) = ĥ(k)(e((k−N)t) − 1), which vanishes for k = N − k_i, i > j, and hence for all k < N − k_j; and |Ĝ(N−k_j)| = 2 sin(π⌊q/2⌋/q)|c_j| ≥ √3|c_j|. On F ∩ (F − t), of measure ≥ 1 − 2β, the L² norm of G is ≤ 2ρ, and ‖G‖ ≤ 2. Lemma A gives √3|c_j| ≤ 2√2ρ^{1−2β}.

*Step 2.* h̃ = h − Σ_j c_j z^{N−k_j}: ‖h̃‖ ≤ 1, ‖h̃‖_{L²(F)} ≤ ρ + n√(8/3)ρ^{1−2β} ≤ 3nρ^{1−2β} =: τ, and h̃ has no coefficients below N. If τ ≥ 1 the claim is trivial. If τ < 1, Lemma A gives |ĥ(N)| ≤ √2τ^{1−β}. ∎

## 4. Corollary 1

(a) gcd(k_{j+1},…,k_n) = k_{j+1} > k_j. (b) The exponent of p in gcd(k_{j+1},…,k_n) is that of k_{j+1}, which exceeds that of k_j. If β ≤ 1/4, then √2(3n)^{1−β}ρ^{(1−2β)(1−β)} ≤ 3√2nρ^{3/8} ≤ 5nρ^{3/8}. ∎

## 5. Theorem 3

G and F′ as in Section 2: setting (S) holds for G, F′, K_m, β′ = 1 − |F′| ≤ mβ < 1/2. Replace F′ by a subset of measure exactly 1 − mβ and apply Theorem 1. ∎

## 6. Theorem 4

Random periodization g(t) = v^{−1/2}Σ_k f((t+k)/v)e(−ξ(t+k)/v) with v uniform in [V,2V], V = δ/(2a), and ξ uniform in a bounded set A on which |f̂| is bounded and bounded away from 0. (Details in the next version.)
