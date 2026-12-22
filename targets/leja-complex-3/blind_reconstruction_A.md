Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): averages of Lagrange polynomials and nodal polynomials for tau-Leja sequences (problem N162)

Work started 22 December 2026, 01:00 PT. Written from `blind_statements_A.md` alone; all proofs were on file at 01:12 PT, the literature search (Section 8) began at 01:18 PT. No copy of this repository was opened, and no search result came from one.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem D.1–D.4 | **VALID**, proved | Sections 3, 4 |
| Theorem E.1–E.3 | **VALID**, proved | Section 5 |
| Proposition F.1, F.2 | **VALID**, proved | Section 6 |

**Corrections and suggestions** (none affects the truth of a claim).
1. The key estimate **M_n ≤ C log² n for n ≥ 2** (Lemma 3; C depends only on A, b, τ, cap K) is not stated in the file, but it is needed for the second half of D.1, for E.1, E.2 and for the bound CB log² n in E.3. It should be stated in Theorem D; as printed, "C as in Theorem D" in E.3 refers to a constant for a_n, not for M_n.
2. The first inequality in D.1 is two-sided: |a_n − M_n| ≤ C log n for n ≥ 2 ((4.1), (4.2)). So "a_n ≤ C log n for all n" and "M_n ≤ C log n for all n" are equivalent.
3. The constant in Theorem D does not depend on diam K.
4. For K ⊂ ℝ, log² n can be replaced by log n in D.1 and E.1–E.3, by a published theorem and F.1 (Section 8).
5. The interpolation step of F.1 and the product formula behind (4.2) are in a preprint of 2026, which should be cited (Section 8).

## 1. Notation and standard facts

c = cap K, D = diam K, ν_n = Σ_{j<n}δ_{x_j}. For z ∈ ℂ let U^σ(z) = ∫log|z−t|dσ(t). All logarithms are natural. Facts used without proof (Frostman's theorem, capacity as minimal energy, the extended maximum principle, Harnack's inequality) are in textbooks, for example T. Ransford, *Potential Theory in the Complex Plane*, Cambridge University Press, 1995.

(P1) By (H), g_K is continuous on ℂ, and it is subharmonic there. By Frostman's theorem g_K = log(1/c) + U^μ outside a polar set; both sides are subharmonic in ℂ, so they agree everywhere. Hence U^μ = log c on K; in particular μ has no atoms.

(P2) *Bernstein–Walsh.* If p is a polynomial of degree ≤ n, then |p(z)| ≤ ‖p‖_K e^{ng_K(z)} for all z ∈ ℂ: the function log|p| − log‖p‖_K − n g_K is subharmonic in Ω ∪ {∞} with boundary values ≤ 0; off Ω use the maximum principle. If p is monic of degree n, then z → ∞ gives ‖p‖_K ≥ cⁿ. So M_n ≥ 0 for all n.

(P3) For m ≥ 0, cap{z : g_K(z) ≤ m} = ce^m. So, by (H), cap K_r ≤ c e^{Ar^b} for 0 < r ≤ 1, where K_r = {z : dist(z,K) ≤ r}. (The Green function of the complement of {g_K ≤ m} is g_K − m.)

(P4) (H) gives c ≥ e^{−A}: choose z with dist(z,K) = 1; then A ≥ g_K(z) = log(1/c) + U^μ(z) ≥ log(1/c), because |z−t| ≥ 1 for t ∈ K.

(P5) *Potential of a circle.* If σ is the uniform probability measure on {|z−y| = r}, then U^σ(z) = log max(|z−y|, r).

Let p_n(z) = log|w_n(z)| − n log c = U^{ν_n}(z) − n log c. On K, p_n ≤ M_n, and ∫_K p_n dμ = Σ_{j<n}(U^μ(x_j) − log c) = 0.

## 2. Two energy inequalities

**Lemma 1.** For pairwise distinct y_0,…,y_{j−1} ∈ K (j ≥ 1),

  2Σ_{i<i′}log|y_i − y_{i′}| ≤ j² log c + Aj + (j/b) log j.

*Proof.* Let r = j^{−1/b} ≤ 1, let σ_i be the uniform probability measure on |z − y_i| = r, and σ = Σ_iσ_i. For i ≠ i′ (P5) and the mean value inequality for the subharmonic function log max(|· − y_i|, r) give ∬log|u−v|dσ_i dσ_{i′} ≥ log max(|y_i − y_{i′}|, r) ≥ log|y_i − y_{i′}|; also ∬log|u−v|dσ_i dσ_i = log r. The probability measure σ/j is carried by K_r, so its logarithmic energy is at least log(1/cap K_r). With (P3): 2Σ_{i<i′}log|y_i − y_{i′}| + j log r ≤ ∬log|u−v|dσdσ ≤ j² log cap K_r ≤ j²(log c + Ar^b). Insert r. ∎

**Lemma 2 (windows).** For all s ≥ 0 and j ≥ 1,

  (1/j)Σ_{i<j}M_{s+i} ≤ M_s + κ_j, κ_j := κ_1 + (1/(2b)) log j, κ_1 := ½|log c| + A/2 + log(1/τ).

*Proof.* Let y_i = x_{s+i}. By the Leja condition (trivially for s+i = 0), log|w_{s+i}(y_i)| ≥ log τ + (s+i) log c + M_{s+i}. On the other hand w_{s+i}(y_i) = w_s(y_i)Π_{i′<i}(y_i − y_{i′}), and log|w_s(y_i)| ≤ s log c + M_s. Sum over i < j and use Lemma 1 for the pairs:

  Σ_{i<j}[log τ + (s+i) log c + M_{s+i}] ≤ j(s log c + M_s) + ½(j² log c + Aj + (j/b) log j).

As Σ_{i<j}(s+i) = sj + j(j−1)/2, the terms with log c leave at most (j/2)|log c| on the right. Divide by j. ∎

With s = 0 and M_0 = 0: **Σ_{m<j}M_m ≤ jκ_j for all j ≥ 1.** (2.1)

## 3. The nodal polynomials: M_n ≤ C log² n

**Lemma 3.** For all n ≥ 1,

  M_n ≤ κ_{n+1} + Σ_{t=1}^n κ_{t+1}/t. (3.1)

In particular M_n ≤ C log² n for n ≥ 2 and M_1 ≤ C, with C depending only on A, b, τ and c.

*Proof.* Fix n and let B_t = (1/(t+1))Σ_{k=n−t}^n M_k for 0 ≤ t ≤ n, the average over the last t+1 indices. Lemma 2 for the window {n−t,…,n} (s = n−t, j = t+1) gives

  B_t ≤ M_{n−t} + κ_{t+1}, 0 ≤ t ≤ n. (3.2)

Since (t+1)B_t = tB_{t−1} + M_{n−t}, we have t(B_t − B_{t−1}) = M_{n−t} − B_t ≥ −κ_{t+1} for 1 ≤ t ≤ n, that is

  B_{t−1} ≤ B_t + κ_{t+1}/t.

Summation over t = 1,…,n gives M_n = B_0 ≤ B_n + Σ_{t=1}^nκ_{t+1}/t, and (3.2) with t = n and M_0 = 0 gives B_n ≤ κ_{n+1}. Finally κ_{t+1} ≤ κ_1 + (1/(2b))log(t+1), so the right-hand side of (3.1) is at most κ_1(2 + log n) + (1/(2b))(log(n+1) + Σ_{t≤n}t^{−1}log(t+1)) ≤ C log² n for n ≥ 2. ∎

*Remarks.* (a) The point is to use Lemma 2 for all windows that end at n, not only for the window starting at 0. The latter gives only the average bound (2.1), and with M_{m+1} ≤ M_m + log(D/c) the pointwise bound O(√(n log n)).
(b) (3.1) gives M_n ≤ (1/(4b) + o(1)) log² n. I do not know whether log² n can be replaced by log n for every K with (H); the window inequalities alone do not give this (Section 7).
(c) If the Leja condition holds only for the indices ≥ m (arbitrary distinct starting points x_0,…,x_{m−1} ∈ K), the same proof, stopped at t = n−m, gives M_n ≤ M_m + κ_{n−m+1} + Σ_{t=1}^{n−m}κ_{t+1}/t for n > m.

## 4. Theorem D

**Lemma 4.** For n ≥ 1 and k < n: ‖w_{n,k}‖_K ≤ e^An^{1/b}‖w_n‖_K, where w_{n,k}(z) = w_n(z)/(z − x_k).

*Proof.* Let r = n^{−1/b} ≤ 1. If z ∈ K and |z − x_k| ≥ r, then |w_{n,k}(z)| ≤ n^{1/b}‖w_n‖_K. If z ∈ K and |z − x_k| < r, the maximum principle on the disc |ζ − x_k| ≤ r and (P2) give |w_{n,k}(z)| ≤ r^{−1}max_{|ζ−x_k|=r}|w_n(ζ)| ≤ n^{1/b}‖w_n‖_K e^{nAr^b}, since g_K(ζ) ≤ A dist(ζ,K)^b ≤ Ar^b = A/n. ∎

Now L_{k,n} = w_{n,k}/w_n′(x_k), and Π_{k<n}|w_n′(x_k)| = Π_{i<k<n}|x_k − x_i|² = Π_{m<n}|w_m(x_m)|². By the Leja condition Σ_{k<n}log|w_n′(x_k)| ≥ 2Σ_{m<n}(log τ + m log c + M_m). With Lemma 4 and S_n := Σ_{m<n}M_m,

  a_n = (1/n)Σ_{k<n}(log‖w_{n,k}‖_K − log|w_n′(x_k)|) ≤ M_n − 2S_n/n + log c + A + (1/b)log n + 2 log(1/τ). (4.1)

*Lower bound.* Since |L_{k,n}(x_n)| = |w_n(x_n)|/(|x_n − x_k||w_n′(x_k)|), the product formula above gives Π_{k<n}|L_{k,n}(x_n)| = |w_n(x_n)|^{n−1}/Π_{m<n}|w_m(x_m)|². The powers of c cancel, and by the Leja condition and (2.1)

  a_n ≥ (1 − 1/n)(M_n − log(1/τ)) − 2S_n/n ≥ M_n − M_n/n − log(1/τ) − 2κ_n. (4.2)

By Lemma 3, M_n/n is bounded. So |a_n − M_n| ≤ C log n for n ≥ 2. (Not needed for Theorem D.)

**D.1.** As S_n ≥ 0, (4.1) gives a_n ≤ M_n + C log n for n ≥ 2, and Lemma 3 gives a_n ≤ C log² n. All terms log‖L_{k,n}‖_K are ≥ 0, so by Markov's inequality at most n a_n/t of them exceed t; take t = (C/ε)log² n. ∎

**D.2.** a_1 = 0. By (4.1) and (2.1), Σ_{n≤N}a_n ≤ Σ_{n≤N}M_n + CN log N ≤ (N+1)κ_{N+1} + CN log N ≤ C′N log N. ∎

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

Since ∫_K p_kdμ = 0 and p_k ≤ M_k on K, ∫_K|p_k|dμ = 2∫_Kp_k⁺dμ ≤ 2M_k; also p_0 = 0. So the left side of the claim is at most B∫(|p_n| + |p_m|)dμ ≤ 2B(M_n + M_m). By Lemma 3 this is ≤ C′B log² n for n ≥ 2 (M_0 = 0 and M_1 ≤ C). ∎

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

## 7. Remarks and tests

1. *Constants.* In Theorem D the constant depends only on A, b, τ and cap K; diam K is not needed. It enters only in Proposition F.
2. *The statements are not trivial.* Without the Leja condition M_n can grow linearly and a_n arbitrarily fast (let the x_j cluster at one point), so D and E really use it. M_n is not bounded in general: for the greedy sequence (τ = 1) on the unit circle x_0,…,x_{2^k−1} are the 2^k-th roots of a unimodular number, so for n = 2^k − 1 we have w_n(z) = (z^{n+1} − x_n^{n+1})/(z − x_n) and M_n = log(n+1).
3. *Limit of the method.* The window inequalities of Lemma 2 alone do not give more than (3.1): for κ_j = 1 + ½ log j and n = 10, 20, 40, 80 the linear program "maximize M_n subject to M_0 = 0, M ≥ 0 and all window inequalities" has the value of the right-hand side of (3.1), up to 10^{−6}. To replace log² n by log n one needs more information on the points.
4. *The parenthesis in (H)* ("every uniformly perfect compact set satisfies (H)") is correct. Short proof: let cap(K ∩ D̄(z₀,r)) ≥ γr for z₀ ∈ K, 0 < r ≤ diam K, let E = K ∩ D̄(z₀,r), L = 1 + (2/γ)² and m(r) = max_{|z−z₀|≤r}g_K. Then g_E ≤ log(2/γ) for |z−z₀| ≤ r and g_E ≥ log(L−1) = 2 log(2/γ) for |z−z₀| = Lr. The extended maximum principle in {|z−z₀| < Lr}∖E gives g_K ≤ m(Lr)g_E/log(L−1), so m(r) ≤ ½m(Lr). Iteration gives m(r) ≤ C r^b with b = log 2/log L, uniformly in z₀ ∈ K.
5. *Degenerate cases.* For n = 1, F.1 says ‖z − x_0‖_K ≤ 2c·diam(K)e^A, which is true because ce^A ≥ 1. For diam K < 1 the term log(diam K) in F.1 is negative and the proof still gives it. In E.3, m = 0 is allowed (M_0 = 0).
6. *Numerics* (`code_blind_A/check_leja.py`, `check_windows.py`; outputs in the same folder). Sets: circles of radius 1, 3, 0.4; [−2,2]; [−2,−1] ∪ [1,2] (cap = √3/2, A computed numerically); the closed disc with a two-dimensional grid, so that for τ < 1 the points may be interior. Sequences up to n = 3000: greedy (τ = 1), random among the points with |w_m| ≥ τ‖w_m‖ (τ = 0.3, 0.05), and adversarial (among these points the one farthest from a fixed target, to build a spike). In all 30 runs Lemma 2 (all s, 2 ≤ j ≤ 400), (3.1), Lemma 4, (4.1), (4.2) and F.1 hold with the explicit constants of the proofs. For 100 ≤ n ≤ 3000 the maxima of M_n/log n lie between 0.89 and 1.78; I saw no growth like log² n. E.3 with dλ = cos(mθ)dμ on the unit circle (m = 1, 2, 3, 7, all index pairs up to 600): the left side is at most 0.36 of 2(M_m + M_n). Remark (c) of Section 3 with 5, 20 or 80 clustered starting points on the circle: holds.

## 8. Literature

*What was known.*
- V. Totik, *The Lebesgue constants for Leja points are subexponential*, J. Approx. Theory 287 (2023), 105863, Theorem 1: Λ_n^{1/n} → 1 for τ-Leja sequences on every compact set of positive capacity. No rate. (I could read only the abstract, the introduction and the section previews on the journal page.)
- V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), 105699 (arXiv:2111.04607), Theorem 2: for K ⊂ ℝ regular and τ-Leja points, Λ_n ≤ (2/τ²) n [(diam K/(τδ)) e^{nG(δ)}]^q for all δ > 0, with q = q(τ) and G(δ) = max{g_K(z) : dist(z,K) ≤ 2δ}. Under (H), δ = n^{−1/b}/2 gives Λ_n ≤ n^{C} for n ≥ 2. By F.1 then M_n ≤ C log n, so for K ⊂ ℝ the proofs above give D.1 and E.1–E.3 with log n in place of log² n. The authors say that their key lemma fails for complex points.
- I. E. Pritsker, *Equidistribution of points via energy*, Ark. Mat. 49 (2011), 149–173, Theorem 2.2 and Corollaries 2.3, 2.5. For the same sets K (Hölder continuous g_K) and Leja points: M_n ≤ C√n log n + 1; |log|w_n| − n(g_K + log c)| ≤ C√n log n where g_K ≥ 1/n; |Σ_{j<n}x_j^m − n∫t^m dμ| ≤ C√(n log n). Lemma 3, E.1 and E.2 replace √n by a power of log n. His proof uses only the energy of the set {x_0,…,x_{n−1}}, and his Example 2.8 (products of cyclotomic polynomials) shows that such information cannot give more than √(n log n). This explains why one has to use the Leja condition in all windows.
- Unit circle, τ = 1: 0 < log‖w_n‖ ≤ log(n+1), with equality only for n = 2^m − 1 (A. López-García, R. E. McCleary, J. Math. Anal. Appl. 508 (2022), 125866, Theorem 1.1). For greedy sequences on the circle with arbitrary starting points, S. Steinerberger (Mathematika 67 (2021), 553–568, Theorem 2) has an average over n of the regularity with bound log² N; Remark (c) in Section 3 gives ∫|log|w_n||dμ ≤ 2M_n ≤ 2M_m + C log² n for every single n.
- C. Pouchol, arXiv:2607.01836v2 (25 September 2026), Section 2: formula (10) is |w_n(x_n)| ≤ (1 + Λ_n) min‖Q‖_K (Q monic of degree n), i.e. the interpolation step of F.1; formulas (11), (12) are the product formula behind (4.2). They are used there for lower bounds of Λ_n. F.1 is (10) together with the bound of Lemma 1 for Fekete points.
- L. Białas-Cież, M. Kosek, M. Stawiska, J. Math. Anal. Appl. 464 (2018), 507–530, Section 5, still quote (log n)/√n as the rate for Leja sequences under a Hölder condition.
- "Uniformly perfect ⇒ (H)": both papers above (2011, 2022) cite L. Carleson, V. Totik, Acta Sci. Math. (Szeged) 70 (2004), 557–608, pp. 562–563. I did not see that source; a proof is in Section 7.
- M. Götz, *On the distribution of Leja–Górski points*, J. Comput. Anal. Appl. 3 (2001), 223–241, has discrepancy estimates on quasiconformal curves and arcs. Only the abstract was accessible to me, so I cannot compare the rate.

*Verdict.* I found no earlier source for Lemma 3 (M_n ≤ C log² n for all n on general sets with (H)), for Theorem D, or for Theorem E with a polylogarithmic error; they appear to be new and improve Pritsker's √n log n. F.1 is a short combination of known steps; F.2 is elementary. Searches: general web searches, the arXiv listings for "Leja" and "greedy energy" up to December 2026, and the papers citing the first three items.
