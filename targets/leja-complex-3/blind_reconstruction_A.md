Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): averages of Lagrange polynomials and nodal polynomials for tau-Leja sequences (problem N162)

Work started 22 December 2026, 01:00 PT. Written from `blind_statements_A.md` alone.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem D.1–D.4 | **VALID**, proved | Sections 3, 4 |
| Theorem E.1–E.3 | **VALID**, proved | Section 5 |
| Proposition F.1, F.2 | **VALID**, proved | Section 6 |

Key estimate, not stated in the file: **M_n ≤ C log² n for n ≥ 2** (Lemma 3). It is needed for the second half of D.1, for E.1 and for the bound CB log² n in E.3. I suggest stating it explicitly in Theorem D. No other correction.

## 1. Notation and standard facts

c = cap K, D = diam K, ν_n = Σ_{j<n}δ_{x_j}. For z ∈ ℂ let U^σ(z) = ∫log|z−t|dσ(t). All logarithms are natural.

(P1) By (H), g_K is continuous on ℂ: near K by (H), and it is harmonic in Ω. Hence g_K(z) = log(1/c) + U^μ(z) for all z ∈ ℂ, and U^μ = log c on K. In particular μ has no atoms.

(P2) *Bernstein–Walsh.* If p is a polynomial of degree ≤ n, then |p(z)| ≤ ‖p‖_K e^{ng_K(z)} for all z ∈ ℂ. If p is monic of degree n, then ‖p‖_K ≥ cⁿ. So M_n ≥ 0 for all n.

(P3) For m ≥ 0, cap{z : g_K(z) ≤ m} = ce^m. So, by (H), cap K_r ≤ c e^{Ar^b} for 0 < r ≤ 1, where K_r = {z : dist(z,K) ≤ r}.

(P4) (H) gives c ≥ e^{−A}: choose z with dist(z,K) = 1; then A ≥ g_K(z) = log(1/c) + U^μ(z) ≥ log(1/c), because |z−t| ≥ 1 for t ∈ K.

(P5) *Potential of a circle.* If σ is the uniform probability measure on {|z−y| = r}, then U^σ(z) = log max(|z−y|, r).

Let p_n(z) = log|w_n(z)| − n log c = U^{ν_n}(z) − n log c. On K, p_n ≤ M_n, and ∫_K p_n dμ = Σ_{j<n}(U^μ(x_j) − log c) = 0.

## 2. Two energy inequalities

**Lemma 1.** For pairwise distinct y_0,…,y_{j−1} ∈ K (j ≥ 1),

  2Σ_{i<i′}log|y_i − y_{i′}| ≤ j² log c + Aj + (j/b) log j.

*Proof.* Let r = j^{−1/b} ≤ 1, let σ_i be the uniform probability measure on |z − y_i| = r, and σ = Σ_iσ_i. For i ≠ i′ (P5) and the mean value inequality for the subharmonic function log max(|· − y_i|, r) give ∬log|u−v|dσ_i dσ_{i′} ≥ log max(|y_i − y_{i′}|, r) ≥ log|y_i − y_{i′}|; also ∬log|u−v|dσ_i dσ_i = log r. The probability measure σ/j is carried by K_r, so its logarithmic energy is at least log(1/cap K_r). With (P3): 2Σ_{i<i′}log|y_i − y_{i′}| + j log r ≤ ∬log|u−v|dσdσ ≤ j² log cap K_r ≤ j²(log c + Ar^b). Insert r. ∎

**Lemma 2 (windows).** For all s ≥ 0 and j ≥ 1,

  (1/j)Σ_{i<j}M_{s+i} ≤ M_s + a_j, a_j := ½|log c| + A/2 + log(1/τ) + (1/(2b)) log j.

*Proof.* Let y_i = x_{s+i}. By the Leja condition (trivially for s+i = 0), log|w_{s+i}(y_i)| ≥ log τ + (s+i) log c + M_{s+i}. On the other hand w_{s+i}(y_i) = w_s(y_i)Π_{i′<i}(y_i − y_{i′}), and log|w_s(y_i)| ≤ s log c + M_s. Sum over i < j and use Lemma 1 for the pairs:

  Σ_{i<j}[log τ + (s+i) log c + M_{s+i}] ≤ j(s log c + M_s) + ½(j² log c + Aj + (j/b) log j).

As Σ_{i<j}(s+i) = sj + j(j−1)/2, the terms with log c leave at most (j/2)|log c| on the right. Divide by j. ∎

With s = 0 and M_0 = 0: **Σ_{m<j}M_m ≤ j a_j for all j ≥ 1.** (2.1)

## 3. The nodal polynomials: M_n ≤ C log² n

**Lemma 3.** There is C, depending only on A, b, τ, c and D, with M_n ≤ C log² n for all n ≥ 2 (and M_1 ≤ C).

*Proof.* (i) *One step.* ‖w_{m+1}‖_K ≤ D‖w_m‖_K, so M_{m+1} ≤ M_m + C₁, C₁ := log⁺(D/c). Hence M_n ≤ nC₁.

(ii) *Layers.* Let n ≥ 1, H = M_n, and assume H > 1 (otherwise there is nothing to prove). For ℓ ∈ [0,H) let s_ℓ = max{s ≤ n : M_s ≤ ℓ}; this exists because M_0 = 0. Then s_ℓ < n, and T_ℓ := n − s_ℓ satisfies 1 ≤ T_ℓ ≤ n; T_ℓ is non-increasing in ℓ and piecewise constant. For s_ℓ < k ≤ n we have M_k > ℓ.

Apply Lemma 2 to the window {s_ℓ,…,n}, which has T_ℓ + 1 ≤ n + 1 elements. Since M_{s_ℓ} ≤ ℓ and a_j is non-decreasing in j,

  Σ_{k=s_ℓ}^n (M_k − ℓ) ≤ (T_ℓ + 1)a_{n+1}.

By (i), M_{s_ℓ} ≥ M_{s_ℓ+1} − C₁ > ℓ − C₁. So, with a := a_{n+1} + C₁,

  Σ_{s_ℓ<k≤n}(M_k − ℓ) ≤ (T_ℓ + 1)a_{n+1} + C₁ ≤ (T_ℓ+1)a ≤ 2aT_ℓ. (3.1)

The terms on the left are positive. If ℓ ≤ ℓ′ < H, then s_{ℓ′} ≥ s_ℓ, and M_k > ℓ′ for all T_{ℓ′} indices k ∈ (s_{ℓ′},n]. By the layer-cake formula the left side of (3.1) is at least G(ℓ) := ∫_ℓ^HT_{ℓ′}dℓ′. Hence

  G(ℓ) ≤ 2aT_ℓ = −2aG′(ℓ) for all ℓ ∈ [0,H) that are no jumps of T. (3.2)

(iii) *Conclusion.* G is continuous, positive and piecewise linear on [0,H), so (3.2) gives log G(0) − log G(H−1) ≥ (H−1)/(2a). As T ≥ 1, G(H−1) ≥ 1, and as T ≤ n, G(0) ≤ Hn ≤ C₁n². So

  M_n = H ≤ 1 + 2a log(C₁n² + 1).

Since a ≤ C log(n+1), this is ≤ C log² n for n ≥ 2, and M_1 ≤ C₁. ∎

*Remark.* Lemma 2 alone gives only the average bound (2.1); together with (i) it gives M_n = O(√(n log n)), because M_k ≥ M_n/2 for M_n/(2C₁) indices k ≤ n. The layers turn the family of windows starting at the low levels ℓ into an exponential growth of G as ℓ decreases, and this gives log² n.

## 4. Theorem D

**Lemma 4.** For n ≥ 1 and k < n: ‖w_{n,k}‖_K ≤ e^An^{1/b}‖w_n‖_K, where w_{n,k}(z) = w_n(z)/(z − x_k).

*Proof.* Let r = n^{−1/b} ≤ 1. If z ∈ K and |z − x_k| ≥ r, then |w_{n,k}(z)| ≤ n^{1/b}‖w_n‖_K. If z ∈ K and |z − x_k| < r, the maximum principle on the disc |ζ − x_k| ≤ r and (P2) give |w_{n,k}(z)| ≤ r^{−1}max_{|ζ−x_k|=r}|w_n(ζ)| ≤ n^{1/b}‖w_n‖_K e^{nAr^b}, since g_K(ζ) ≤ A dist(ζ,K)^b ≤ Ar^b = A/n. ∎

Now L_{k,n} = w_{n,k}/w_n′(x_k), and Π_{k<n}|w_n′(x_k)| = Π_{i<k<n}|x_k − x_i|² = Π_{m<n}|w_m(x_m)|². By the Leja condition Σ_{k<n}log|w_n′(x_k)| ≥ 2Σ_{m<n}(log τ + m log c + M_m). With Lemma 4 and S_n := Σ_{m<n}M_m,

  a_n = (1/n)Σ_{k<n}(log‖w_{n,k}‖_K − log|w_n′(x_k)|) ≤ M_n − 2S_n/n + log c + A + (1/b)log n + 2 log(1/τ). (4.1)

**D.1.** As S_n ≥ 0, (4.1) gives a_n ≤ M_n + C log n for n ≥ 2, and Lemma 3 gives a_n ≤ C log² n. All terms log‖L_{k,n}‖_K are ≥ 0, so by Markov's inequality at most n a_n/t of them exceed t; take t = (C/ε)log² n. ∎

**D.2.** a_1 = 0. By (4.1) and (2.1), Σ_{n≤N}a_n ≤ Σ_{n≤N}M_n + CN log N ≤ (N+1)a_{N+1} + CN log N ≤ C′N log N. ∎

**D.3.** The number of pairs (k,n), k < n ≤ N, with log‖L_{k,n}‖_K > t is at most t^{−1}Σ_{n≤N}n a_n ≤ t^{−1}N·C′N log N. Take t = (C′/ε)log N. ∎

**D.4.** Let E_ε = {n ≥ 2 : a_n > (C/ε)log n} with C ≥ 4C′. For √N ≤ n ≤ N, log n ≥ ½log N; so by D.2 at most (2ε/(C log N))·C′N log N ≤ εN/2 indices in [√N,N] belong to E_ε, and at most √N indices are smaller. Hence the upper density of E_ε is ≤ ε/2. For n ∉ E_ε, Markov's inequality with t = (C/(εε′))log n gives the second statement. ∎

## 5. Theorem E

**E.1.** Let u_n(z) = log|w_n(z)| − n(g_K(z) + log c) for z ∈ Ω∖{∞}. The zeros of w_n lie in K, so u_n is harmonic in Ω∖{∞}. At ∞, log|w_n(z)| = n log|z| + O(1/|z|) and g_K(z) = log|z| − log c + O(1/|z|), so u_n extends harmonically to ∞ with u_n(∞) = 0. By (P2), u_n ≤ M_n in Ω. So v_n = M_n − u_n is a non-negative harmonic function on the domain Ω ∪ {∞} with v_n(∞) = M_n. Harnack's inequality for the compact set F ∪ {∞} gives v_n ≤ C_FM_n on F, with C_F ≥ 1 depending only on F and Ω. Hence |u_n| ≤ C_FM_n on F, and Lemma 3 gives the claim. ∎

**E.2.** Let Γ ⊂ Ω be a finite union of smooth Jordan curves that winds once around every point of K (for instance a level curve {g_K = δ} for a non-critical value δ), and let F′ = {ζ : dist(ζ,Γ) ≤ δ′} ⊂ Ω for some δ′ > 0. For t ∈ K, t^m = (2πi)^{−1}∫_Γζ^m(ζ−t)^{−1}dζ, so

  Σ_{j<n}x_j^m − n∫t^mdμ = (2πi)^{−1}∫_Γζ^mφ_n(ζ)dζ, φ_n(ζ) = Σ_{j<n}(ζ−x_j)^{−1} − n∫(ζ−t)^{−1}dμ(t).

By (P1), log|w_n| − n(g_K + log c) = U^{ν_n − nμ}, and ∂_ζlog|ζ−t| = ½(ζ−t)^{−1}. So φ_n = 2∂_ζu_n on Γ. The gradient estimate for harmonic functions on discs of radius δ′ gives |φ_n| ≤ (C/δ′)max_{F′}|u_n| on Γ, and by E.1 this is ≤ C log² n. ∎

**E.3.** *Continuity.* Let σ = λ⁺ or σ = λ⁻; then 0 ≤ σ ≤ Bμ. The potentials U^σ and U^{Bμ−σ} are upper semicontinuous on K and bounded above there, and their sum is BU^μ = B log c by (P1). So both are finite, and U^σ = B log c − U^{Bμ−σ} is also lower semicontinuous. Hence U^λ is finite and continuous on K.

*The sum.* By (P1), μ and |λ| have no atoms, so the zeros of w_n are |λ|-null. By Fubini's theorem (U^{|λ|} is finite on K)

  Σ_{m≤j<n}U^λ(x_j) = ∫_K log|w_n(t)/w_m(t)|dλ(t) = ∫_K(p_n − p_m)dλ + (n−m)λ(K) log c.

Since ∫_K p_kdμ = 0 and p_k ≤ M_k on K, ∫_K|p_k|dμ = 2∫_Kp_k⁺dμ ≤ 2M_k; also p_0 = 0. So the left side of the claim is at most B∫(|p_n| + |p_m|)dμ ≤ 2B(M_n + M_m). By Lemma 3 this is ≤ C′B log² n for n ≥ 2 (M_0 = 0, M_1 ≤ C₁). ∎

*Comment.* The constant in "≤ CB log² n" is the one of Lemma 3, i.e. the constant for M_n; Theorem D as stated bounds only a_n. With a larger constant the sentence is correct.

## 6. Proposition F

**F.1.** Let y_0,…,y_{n−1} ∈ K maximize Π_{i<i′}|y_i − y_{i′}| (Fekete points; K is infinite). Replacing one point by z ∈ K cannot increase the product, so |Π_{i≠k}(z − y_i)| ≤ Π_{i≠k}|y_k − y_i| on K for every k. Since Π_kΠ_{i≠k}|y_k − y_i| = Π_{i<i′}|y_i − y_{i′}|², some k satisfies, by Lemma 1,

  ‖q‖_K ≤ Π_{i≠k}|y_k − y_i| ≤ (Π_{i<i′}|y_i−y_{i′}|)^{2/n} ≤ cⁿe^An^{1/b}, q(z) = Π_{i≠k}(z − y_i), deg q = n−1.

(For n = 1, q = 1, and 1 ≤ ce^A by (P4).) Let y ∈ K and p(z) = (z−y)q(z), a monic polynomial of degree n with ‖p‖_K ≤ D cⁿe^An^{1/b}. As p − w_n has degree < n and w_n(x_k) = 0, Lagrange interpolation gives p(z) − w_n(z) = Σ_{k<n}p(x_k)L_{k,n}(z), hence ‖w_n‖_K ≤ (1 + Λ_n)‖p‖_K and

  M_n ≤ log(1 + Λ_n) + log D + A + (1/b) log n for all n ≥ 1.

If Λ_n ≤ n^{C₁} for n ≥ 2, the right-hand side is ≤ C₂ log n for n ≥ 2, i.e. ‖w_n‖_K ≤ cⁿn^{C₂}. ∎

**F.2.** By definition ‖L_{k,n}‖_K = ‖w_{n,k}‖_K/|w_n′(x_k)|, and ‖w_n‖_K/D ≤ ‖w_{n,k}‖_K ≤ e^An^{1/b}‖w_n‖_K (the first inequality because |w_n(z)| ≤ D|w_{n,k}(z)| on K, the second by Lemma 4).

(⇒) If Λ_n ≤ n^{C₁}, then |w_n′(x_k)| ≥ ‖w_{n,k}‖_K n^{−C₁} ≥ n^{−C₁}‖w_n‖_K/D ≥ n^{−C₂}‖w_n‖_K for n ≥ 2, C₂ = C₁ + log⁺D/log 2.

(⇐) If |w_n′(x_k)| ≥ n^{−C₂}‖w_n‖_K for all k < n, then ‖L_{k,n}‖_K ≤ e^An^{1/b+C₂}, so Λ_n ≤ n^{1 + 1/b + C₂}e^A ≤ n^{C₁} for n ≥ 2. ∎

F.1 and F.2 use only that the x_k are distinct points of K; the Leja condition is not needed.

