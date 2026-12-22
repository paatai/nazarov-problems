Curated by Paata Ivanisvili

# N233, fourth pass — constructor A: obstruction report, with a no-go theorem for deterministic criteria

Problem N233 (catalog W001-Q5): uniform Zygmund-type inequality for random sparse spectra, |A| = n^p, 1/2 < p < 1. Folder `targets/random-sparse-zygmund-4/`. Started 04:35 PT on 22 December 2026; this report 07:10–08:40 PT. Ideas and points of failure: `SKETCH.md`.

**Status: OBSTRUCTION.** The question of the sheet is not settled in either direction; a positive answer remains the expected one. Proved in this pass:

1. **Theorem 1 (planted cubes: a no-go theorem for deterministic criteria).** For k_n → ∞ with 2^{k_n} ≤ log_2 n there are dissociated Hilbert cubes Q_n ⊂ [1,n] of dimension k_n such that every finite set containing Q_n violates the uniform inequality at every level m < 1 (by a factor ≥ 2^{k_n/2}) and has unbounded Λ(q) constant for every q > 2. But adding Q_n to a set changes none of the local statistics on which the earlier positive results rest: the number of points in segments of ⌊n^{1−p−ε}⌋ terms of arbitrary progressions, the clusters for generalized progressions of fixed rank and size, the representation function on short intervals and globally, the additive energy, and the Fourier coefficients (all up to a bounded or O(log n) change). So no criterion built from these statistics implies the inequality, not even for sets E of measure close to 1. Every proof of the question must use a property of A_n that log_2 n added points can destroy, such as a Λ(q) bound with q > 2.
2. **Proposition 2.** Of the three deterministic conditions named in the task, two are impossible for every N-subset of [n] when p > 1/2 (a bounded representation function after removing o(N) elements; O(N^2) additive quadruples). The third, Λ(q), holds for A_n for q < 2/p and fails for every N-subset for q > 2/p; whether it implies the inequality is open (it is the weak form of direction (i) of the Kislyakov conjecture, sheet N127).
3. **Proposition 3.** The only bound for all adaptive sets that I can prove: with probability ≥ 1 − η, log C(E,A_n) ≤ C(p,η) μ(E)^{−3} n^{4p−2} log(2n/μ(E)) for every measurable E (Nazarov's expansion scheme with the Hilbert–Schmidt count). For fixed μ(E) it is better than Turán's bound exactly when p < 2/3. It does not answer the question.

Not claimed: any answer to the question of the sheet, in either direction.

## 1. Notation

T = R/Z with normalized Lebesgue measure μ; e(y) = e^{2πiy}, e_r(x) = e(rx) for r ∈ Z; [1,n] = {1,...,n}. For a finite Λ ⊂ Z: L²_Λ is the space of f = Σ_{λ∈Λ} c_λ e_λ; for measurable E with μ(E) > 0, C(E,Λ) is the least constant with ‖f‖²_2 ≤ C ∫_E |f|² dμ for all f ∈ L²_Λ (finite, because a nonzero trigonometric polynomial has finitely many zeros); λ_q(Λ) = sup{‖f‖_q/‖f‖_2 : 0 ≠ f ∈ L²_Λ}; N_Λ(r) = #{(λ,λ') ∈ Λ² : λ − λ' = r}; R(Λ) = max_{r≠0} N_Λ(r); 𝓔(Λ) = Σ_r N_Λ(r)² (additive energy); Λ^(ξ) = Σ_{λ∈Λ} e(−λξ).

Segments: P(D,y,W) = {y + jD : 0 ≤ j < W} for D ∈ N, y ∈ Z, W ∈ N. For D ∈ Z^K and L ∈ N: S_L(D) = {ν·D : ν ∈ Z^K, ‖ν‖_∞ ≤ L}. The (D,L)-graph on a finite set X joins x ≠ x' when x − x' ∈ S_L(D); its connected components are the (D,L)-clusters of X.

For d = (d_1,...,d_k) ∈ N^k: Q(a;d) = {a + ε·d : ε ∈ {0,1}^k} (a cube of dimension k). d is h-dissociated if u·d ≠ 0 for every u ∈ {−h,...,h}^k \ {0}.

A_n is a uniformly random subset of [1,n] with N = ⌊n^p⌋ elements, 1/2 < p < 1, δ = N/n. The *question* (sheet N233): is there F : (0,1] → (0,∞), independent of n, with C(E,A_n) ≤ 1/F(μ(E)) for all measurable E, with probability ≥ 0.99, for all large n?

References inside the project (all verified): [P] = `paper/random-sparse-zygmund/main.pdf` (version 2.1); [B] = `targets/random-sparse-zygmund/constructor_B.md`; [ZU] = `paper/zygmund-union/main.pdf`.

## 2. Claims (self-contained)

**Theorem 1.** Let 1/2 < p < 1, 0 < ε < 1 − p, W_n = ⌊n^{1−p−ε}⌋, and let k_n ∈ N with k_n → ∞ and 2^{k_n} ≤ log_2 n. There is n_0 such that for every n ≥ n_0 there is d ∈ N^k, k = k_n, for which Q_n = Q(1;d) has the following properties.

(a) Q_n ⊂ [1,n]; d is 2-dissociated; #Q_n = 2^k; every segment P(D,y,W_n) contains at most two points of Q_n; two distinct points of Q_n are at distance at least n^{2(1−p)}. If p > 3/4, also every segment P(D,y,⌊n^{2(1−p)}⌋) contains at most two points of Q_n.

(b) Let Λ ⊂ Z be finite, Λ ⊃ Q_n, and k > 55. For every m ∈ (0, 1 − 55/k] there is a measurable E ⊂ T with μ(E) = m and C(E,Λ) ≥ 2^{k/2}/m. For every q > 2, λ_q(Λ)² ≥ ½ (k/55)^{1−2/q}.

(c) Let A ⊂ [1,n] and A' = A ∪ Q_n.
- (c1) If every segment P(D,y,W_n) contains at most s points of A, then every such segment contains at most s + 2 points of A'; if moreover W_n ≥ s + 3, then A' contains no arithmetic progression with s + 3 terms.
- (c2) Let K, L, s ∈ N. If, for every D ∈ Z^K, every (D,2L)-cluster of A has at most s points, then, for every D ∈ Z^K, every (D,L)-cluster of A' has at most (1 + s²)·3^{(2(s+1)L+1)^K} points.
- (c3) For every interval I of fewer than n^{2(1−p)} integers and every r ≠ 0, N_{A'∩I}(r) ≤ N_{A∩I}(r) + 2. If p > 3/4, the same holds for every segment I = P(D,y,⌊n^{2(1−p)}⌋) with +4 in place of +2.
- (c4) R(A') ≤ R(A) + 2 log_2 n; 𝓔(A')^{1/4} ≤ 𝓔(A)^{1/4} + (log_2 n)^{3/4}; sup_ξ |A'^(ξ) − A^(ξ)| ≤ log_2 n; and #(A'∩P(D,y,J)) ≤ #(A∩P(D,y,J)) + log_2 n for all D, y, J.

(d) (Consequence.) Let 0 < ε ≤ (1−p)/2, s = ⌊(1+p)/ε⌋ + 1, t = ⌈4/ε⌉, and fix finitely many triples (K,L,s') with (s'+1)(1−p) > K + 1. With probability tending to 1, A_n satisfies: the hypothesis of (c1) with this s; the hypothesis of (c2) for each of the fixed triples (K,L,s'); R(A_n∩I) ≤ 2t − 1 for every interval I of at most n^{2(1−p)−ε} integers; and R(A_n) ≤ 16N²/n. Whenever A_n has these properties and #(A_n \ Q_n) ≥ #(Q_n \ A_n), let A'_n be obtained from A_n by deleting #(Q_n \ A_n) elements of A_n \ Q_n and adding Q_n (so #A'_n = N). Then A'_n has the same properties with the parameters changed as in (c), and sup_{μ(E)=m} C(E,A'_n) ≥ 2^{k_n/2} for every fixed m < 1 and all large n. Consequently, for no m_0 < 1, K_0 < ∞ and no choice of fixed parameters do these properties of a set Λ ⊂ [1,n] with N elements imply that C(E,Λ) ≤ K_0 for all E with μ(E) ≥ m_0.

**Proposition 2.** Let n ≥ 2 and A ⊂ [1,n] with #A = N ≥ 2 (any set).
(a) R(A) ≥ N(N−1)/(2(n−1)). If B ⊂ A and R(A \ B) ≤ R_0, then #(A \ B) ≤ 1 + (2(n−1)R_0)^{1/2}.
(b) 𝓔(A) ≥ N⁴/(2n−1), while the trivial solutions of a − b = c − d number 2N² − N. If R(A) ≤ ρN²/n, then 𝓔(A) ≤ N² + ρN⁴/n.
(c) λ_q(A) ≥ ½ N^{1/2} (3n)^{−1/q} for every q > 2.
In particular, for N = ⌊n^p⌋ with 1/2 < p < 1: a bounded representation function requires the removal of all but O(n^{1/2}) = o(N) elements; 𝓔(A) ≥ N² · n^{2p−1}/8 for large n, and with probability tending to 1 𝓔(A_n) ≤ N² + 16N⁴/n, so A_n has the minimal order of energy; λ_q(A) → ∞ as n → ∞ for q > 2/p, for every choice of A.

**Proposition 3.** Let 1/2 < p < 1 and η ∈ (0,1). There are C = C(p,η) and n_0 such that for n ≥ n_0, with probability at least 1 − η, every measurable E ⊂ T with m = μ(E) > 0 satisfies log C(E,A_n) ≤ C m^{−3} n^{4p−2} log(2n/m).

## 3. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T1(a)–(c) | Theorem 1, deterministic parts | [proved] |
| T1(d) | consequence for A_n | [proved, using P Lemma 5.1, B Lemma B3(ii), P Lemma 8.3 (D = 1), all verified in the project, and Lemma 4.1 below] |
| P2 | the three deterministic conditions of the task | [proved; elementary] |
| P3 | bound for all adaptive sets, exp(C m^{-3} n^{4p-2} log(2n/m)) | [proved modulo ZU Prop. 3.4 (Nazarov's scheme; verified) and P Thm 1.9(a) (Bourgain–Talagrand)] |
| ML | the missing lemma of Section 6 | [open] |
| — | the question of the sheet | [open] |

<!-- END-PART-1 -->
