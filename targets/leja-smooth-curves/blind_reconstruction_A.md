Curated by Paata Ivanisvili

# Blind reconstruction A — target `leja-smooth-curves` (problem N162), level 1

Version 3, 22 December 2026 (Pacific time). First version saved at 00:12 PT. §§1–6 were on disk at 00:28 PT (md5 70322a2d686cf4584dd0c143b0875265), before any literature search. §7 and the literature section were added after it: the source paper then turned out to contain the Key Lemma used in §7.

## 0. Result

| Claim (Theorem 1) | Verdict | What is proved here |
|---|---|---|
| The points x_j are pairwise distinct | **VALID** | §1 |
| **Theorem 1 when Γ lies on a line or on a circle** (discs, annuli, finite unions of intervals, arcs of one circle, …) | **VALID** | §7, from the Key Lemma of the source paper and a Möbius map |
| Item 1, ‖w_n‖_K ≤ C n^C cap(K)^n, for general sets with (S) | **NOT RECONSTRUCTED** | weaker, for all n: ‖w_n‖_K ≤ e^{C√n log n} cap(K)^n (Theorem W, §2). Polynomial for all n < N outside a set of size ≤ ηN (§3) |
| Item 2, \|w_n′(x_k)\| ≥ C⁻¹n^{−C} cap(K)^n, general (S) | **NOT RECONSTRUCTED** | weaker, for all n and k: \|w_n′(x_k)\| ≥ e^{−C√n log n} cap(K)^n (Theorem W). Polynomial for most pairs (n,k) (§3) |
| Item 3, Λ_n ≤ C n^C, general (S) | **NOT RECONSTRUCTED** | weaker, for all n: Λ_n ≤ e^{C√n log n} (Theorem W); equivalent to items 1 and 2 together (§4) |

Nothing I found contradicts Theorem 1. The numerical experiments (§6), including adversarial choices for τ < 1, show growth like a small power of n. For general smooth curves and arcs the missing step is a decoupling between different parts of the set. In a dyadic model of the problem, where neighbouring parts do not interact, the polynomial bound has a short proof (§5). It shows precisely which lemma is missing. When Γ lies on a line or on a circle, a Möbius map replaces the decoupling, and the Key Lemma of the source paper gives the theorem (§7).

**Theorem W.** *Let K ⊂ ℂ be compact, and suppose that every connected component of its polynomial hull K̂ has diameter at least d_0 > 0. (Every set satisfying (S) has this property.) Let 0 < τ ≤ 1, and let (x_j) be a τ-Leja sequence of K; no condition on the position of the x_j is needed. Then there is C = C(K,τ) such that for all n ≥ 2 and 0 ≤ k ≤ n−1*
 ‖w_n‖_K ≤ e^{C√n log n} cap(K)^n, |w_n′(x_k)| ≥ e^{−C√n log n} cap(K)^n, Λ_n ≤ e^{C√n log n}.

**Imported facts.** (T1) Koebe's growth theorem: if f is univalent in 𝔻 and f(0) = 0, then |f(ζ)| ≤ |f′(0)| |ζ|/(1−|ζ|)². (T2) For compact connected E, cap(E) ≥ diam(E)/4; for a monic polynomial p of degree k, ‖p‖_K ≥ cap(K)^k (Ransford, Thms 5.3.2 and 5.5.4). (T3) If K is regular, the equilibrium measure μ satisfies U^μ = V on K̂ and U^μ = V − g on Ω, with V = log(1/cap(K)) (Frostman). (T4) If λ is a real measure with compact support, λ(ℂ) = 0 and finite energy, then I(λ) = ∬log(1/|u−v|)dλdλ ≥ 0, and ∫_ℂ|∇U^λ|²dA = 2πI(λ) (Saff–Totik, Ch. I, Lemma 1.8 and its proof). (T5) The Separation Lemma of the source paper, as quoted in the statements file.

Notation: U^ν(z) = ∫log(1/|z−u|)dν(u); g is extended by 0 to K̂; μ is the equilibrium measure of K. Constants C depend only on K and τ, and may change from line to line.

---

## 1. Preliminaries

**Distinct points.** For j ≥ 1, |w_j(x_j)| ≥ τ‖w_j‖_K > 0, since K is infinite. So x_j ≠ x_i for all i < j. (For τ = 1, j ≥ 1: if x_j were not on Γ = ∂K̂, it would be an interior point of K̂, where |w_j| is smaller than its maximum over Γ. This confirms the remark in the statement.)

**Lemma 1 (Green function near K).** If dist(z,K) ≤ d_0/16, then g(z) ≤ (8 dist(z,K)/d_0)^{1/2}. Hence K is regular.
*Proof.* Let z ∈ Ω and let p ∈ K̂ be a nearest point, so |z−p| = dist(z,K̂) = dist(z,K). Let E be the component of K̂ containing p. E is connected with diam E ≥ d_0. It is also polynomially convex: a bounded component W of ℂ̂∖E would lie in K̂, because ∂W ⊂ E ⊂ K̂, and then W∪E would be a connected subset of K̂ larger than E. So Ω ⊂ ℂ̂∖E, ℂ̂∖E is simply connected, and g ≤ g_E, the Green function of ℂ̂∖E. Let Ψ : {|w| > 1} → ℂ̂∖E be conformal with Ψ(w) = cap(E)w + b_0 + O(1/w). For a ∈ E the function f(ζ) = 1/(Ψ(1/ζ)−a) is univalent in 𝔻 with f(0) = 0 and f′(0) = 1/cap(E). By (T1) with ζ = 1/w,
 |Ψ(w)−a| = 1/|f(1/w)| ≥ cap(E)(|w|−1)²/|w|, so dist(Ψ(w),E) ≥ cap(E)(|w|−1)²/|w|.
Write z = Ψ(w) and d = |z−p|, so d ≤ d_0/16 ≤ cap(E)/4. If |w| ≥ 2, then (|w|−1)²/|w| ≥ |w|/4 ≥ 1/2, which contradicts d/cap(E) ≤ 1/4. So |w| < 2 and (|w|−1)² ≤ 2d/cap(E), whence g_E(z) = log|w| ≤ |w|−1 ≤ (2d/cap(E))^{1/2} ≤ (8d/d_0)^{1/2}. Since g(z) → 0 as z approaches Γ, every point of Γ is regular. ∎

**Lemma 2 (Separation).** There is c_1 = c_1(K,τ) ∈ (0,1] with |x_i−x_j| ≥ 2c_1n^{−2} for 0 ≤ i ≠ j < n, n ≥ 1.
*Proof.* Apply (T5) with δ = n^{−2}. For n ≥ n_1 Lemma 1 gives G(n^{−2}) = max{g : dist(z,K) ≤ 2n^{−2}} ≤ C/n, so |x_i−x_j| ≥ τn^{−2}e^{−C}. For n < n_1 use the bound for n_1. ∎

From now on let n ≥ 2, ε = c_1n^{−2}, let σ_j be the normalised arc length measure on the circle |u−x_j| = ε, 0 ≤ j < n, and
 λ = Σ_{j<n}σ_j − nμ.
So λ(ℂ) = 0, λ has compact support in D(z,R) for every z ∈ K, where R = diam K + 2, and its energy is finite.

**Lemma 3 (Energy).** 0 ≤ I(λ) ≤ 2n log n + Cn.
*Proof.* For a point x and the uniform measure σ on |u−x| = ε, ∫log(1/|u−v|)dσ(v) = log(1/max(|u−x|,ε)) ≤ log(1/|u−x|). Applying this twice, ∬log(1/|u−v|)dσ_idσ_j ≤ log(1/|x_i−x_j|) for i ≠ j, and the energy of σ_j is log(1/ε) = 2log n + C. On the circle |u−x_j| = ε we have dist(u,K) ≤ ε, so g ≤ C√ε ≤ C/n by Lemma 1 (for large n; small n are covered by the constant), and ∫U^μdσ_j ≥ V − C/n by (T3). Also I(μ) = V. Therefore
 I(λ) ≤ 2Σ_{i<j}log(1/|x_i−x_j|) + n(2log n+C) − 2n(nV − C) + n²V. (1)
On the other hand Π_{i<j}|x_i−x_j| = Π_{k<n}|w_k(x_k)| ≥ Π_{k<n}τ‖w_k‖_K ≥ τ^ncap(K)^{n(n−1)/2} by the Leja condition and (T2). So Σ_{i<j}log(1/|x_i−x_j|) ≤ ½n(n−1)V + n log(1/τ). Inserting this in (1) gives I(λ) ≤ −nV + 2n log n + Cn ≤ 2n log n + Cn. The lower bound is (T4). ∎

---

## 2. Proof of Theorem W

For z ∈ K let ψ_z(u) = log(R/max(|u−z|,ε)) for |u−z| ≤ R and ψ_z(u) = 0 otherwise. ψ_z is continuous with compact support and piecewise C¹, and ∫_ℂ|∇ψ_z|²dA = ∫_ε^R t^{−2}·2πt dt = 2πlog(R/ε).

**Lemma 4.** |∫ψ_zdλ| ≤ C√n log n for all z ∈ K.
*Proof.* Since −ΔU^λ = 2πλ and ψ_z ∈ W^{1,2} has compact support, ∫ψ_zdλ = (1/2π)∫∇ψ_z·∇U^λdA. By Cauchy–Schwarz and (T4), |∫ψ_zdλ| ≤ (2π)^{−1}(2πlog(R/ε))^{1/2}(2πI(λ))^{1/2} = (log(R/ε)I(λ))^{1/2}. By Lemma 3 this is ≤ ((2log n+C)(2n log n+Cn))^{1/2} ≤ C√n log n. ∎

*Item 1.* Let z ∈ K. By the mean value inequality for the subharmonic function log|z−·|, log|z−x_j| ≤ ∫log|z−u|dσ_j(u) ≤ ∫log max(|z−u|,ε)dσ_j(u). All u in the supports satisfy |u−z| ≤ R, so log max(|z−u|,ε) = log R − ψ_z(u) there. Hence
 Σ_{j<n}log|z−x_j| ≤ ∫log max(|z−u|,ε)d(λ+nμ)(u) = −∫ψ_zdλ + n∫log max(|z−u|,ε)dμ(u),
using λ(ℂ) = 0. Now ∫log|z−u|dμ(u) = −U^μ(z) = log cap(K) by (T3), and
 0 ≤ ∫[log max(|z−u|,ε)−log|z−u|]dμ(u) = ∫_0^ε μ(D(z,t))dt/t ≤ (1/2π)∫_0^{2π}g(z+εe^{iθ})dθ ≤ C√ε ≤ C/n.
(The first equality is layer cake; the inequality is Jensen's formula for the subharmonic function g, whose Riesz measure is μ and which vanishes at z ∈ K̂.) So log‖w_n‖_K ≤ n log cap(K) + max_{z∈K}|∫ψ_zdλ| + C ≤ n log cap(K) + C√n log n by Lemma 4.

*Item 2.* Let 0 ≤ k < n. For j ≠ k, |x_k−x_j| ≥ 2ε by Lemma 2, so ∫log|x_k−u|dσ_j(u) = log|x_k−x_j|, and |x_k−u| ≥ ε on the supports of all σ_j, including σ_k. Therefore
 log|w_n′(x_k)| = Σ_{j≠k}log|x_k−x_j| = Σ_{j<n}∫log max(|x_k−u|,ε)dσ_j(u) − log ε
 = −∫ψ_{x_k}dλ + n∫log max(|x_k−u|,ε)dμ(u) − log ε ≥ −C√n log n + n log cap(K),
because log max ≥ log|·|, ∫log|x_k−u|dμ = log cap(K), and −log ε ≥ 0.

*Item 3.* Let z ∈ K, 0 ≤ k < n, and q(ζ) = w_n(ζ)/(ζ−x_k), a polynomial. On the circle |ζ−z| = 2n^{−2} we have dist(ζ,K) ≤ 2n^{−2}, so |w_n(ζ)| ≤ ‖w_n‖_Ke^{ng(ζ)} ≤ C‖w_n‖_K by the Bernstein–Walsh inequality and Lemma 1. If |z−x_k| ≥ n^{−2}, then |q(z)| ≤ n²‖w_n‖_K. If |z−x_k| < n^{−2}, then |ζ−x_k| ≥ n^{−2} on that circle, and the maximum principle gives |q(z)| ≤ Cn²‖w_n‖_K. In both cases |L_{k,n}(z)| = |q(z)|/|w_n′(x_k)| ≤ Cn²‖w_n‖_K/|w_n′(x_k)|, so
 Λ_n ≤ Cn³ max_k ‖w_n‖_K/|w_n′(x_k)|. (2)
Items 1 and 2 give Λ_n ≤ e^{C√n log n}. ∎

---

## 3. Polynomial bounds for most n and most pairs (n,k)

**Proposition 5.** Under the hypotheses of Theorem W, put M_n = log(‖w_n‖_K/cap(K)^n) ≥ 0. Then Σ_{n<N}M_n ≤ N log N + CN for all N ≥ 1. Consequently, for every A > 0, at most (1+C/log N)N/A of the n < N satisfy ‖w_n‖_K > N^Acap(K)^n.
*Proof.* (1) and I(λ) ≥ 0 give log Π_{i<j<N}|x_i−x_j| ≤ ½N²log cap(K) + N log N + CN. The product equals Π_{n<N}|w_n(x_n)| ≥ τ^NΠ_{n<N}‖w_n‖_K. Hence Σ_{n<N}M_n ≤ N log N + CN, and M_n ≥ 0 by (T2). The second statement is Chebyshev's inequality. ∎

**Proposition 6.** If M_n ≤ A log n and n ≥ 2, then for every B > 0 the number of k < n with |w_n′(x_k)| < n^{−B}cap(K)^{n−1} is at most (A+2+C/log n)n/B.
*Proof.* Put D_k = log|w_n′(x_k)| − (n−1)log cap(K). Then Σ_{k<n}D_k = 2log Π_{i<j<n}|x_i−x_j| − n(n−1)log cap(K) ≥ −2n log(1/τ), by the lower bound for the product in Lemma 3. On the other hand, w_n′(x_k) is the value at x_k of q from the proof of item 3, so |w_n′(x_k)| ≤ Cn²‖w_n‖_K and D_k ≤ (A+2)log n + C. So Σ_kmax(0,−D_k) ≤ Σ_kmax(0,D_k) + 2n log(1/τ) ≤ n((A+2)log n + C), and Chebyshev's inequality gives the claim. ∎

By Propositions 5 and 6: for every η > 0 there is B such that, for large N, items 1 and 2 hold with exponent B for all but ηN of the n < N, and for each such n item 2 holds for all but ηn of the k. Item 3 does not follow for these n, because it needs item 2 for *all* k.

---

## 4. Items 1 and 2 are equivalent to item 3

*Items 1 and 2 ⇒ item 3:* inequality (2).
*Item 3 ⇒ items 1 and 2,* provided the Chebyshev polynomials T_n of K satisfy ‖T_n‖_K ≤ Cn^Ccap(K)^n; for sets with (S) this is a known theorem (see §8). The polynomial T_n−w_n has degree < n, so it is reproduced by interpolation: w_n = T_n − Σ_kT_n(x_k)L_{k,n}. Hence ‖w_n‖_K ≤ (1+Λ_n)‖T_n‖_K, which is item 1. Let z ∈ K be a point where |w_n(z)| = ‖w_n‖_K. Then |w_n′(x_k)| = |w_n(z)|/(|z−x_k||L_{k,n}(z)|) ≥ cap(K)^n/(diam(K)Λ_n), which is item 2.

*A recurrence.* For every n ≥ 1, L_{k,n+1} = L_{k,n} − L_{k,n}(x_n)w_n/w_n(x_n) for k < n (both sides have degree ≤ n and agree at x_0,…,x_n), and L_{n,n+1} = w_n/w_n(x_n). As |w_n| ≤ |w_n(x_n)|/τ on K, summation gives
 Λ_{n+1} ≤ Λ_n + (1+λ_n(x_n))/τ, λ_n(z) = Σ_{k<n}|L_{k,n}(z)|.
So Theorem 1 is equivalent to a polynomial bound for the numbers λ_n(x_n), the Lebesgue function at the next Leja point. Numerically λ_n(x_n) is of the size of Λ_n, so the recurrence does not give the bound by itself.

---

## 5. A dyadic model in which the polynomial bound is true, and the missing lemma

**Model.** Let T be the complete binary tree of height L. A configuration is a finite multiset of leaves ("points"). For a leaf ℓ let S(ℓ) be the sum of the numbers of points in all subtrees that contain ℓ and are different from T, the subtree {ℓ} being counted twice. S has mean t over the leaves if there are t points. So f(ℓ) = t − S(ℓ) has mean 0. It is the analogue of log(|w_t|/cap^t): a point at ℓ′ contributes to −f(ℓ) the number of levels where ℓ and ℓ′ are in the same subtree, minus a constant, as log(1/|x−y|) does. *Rule:* the next point is placed at a leaf ℓ with S(ℓ) ≤ min S + s (s plays the role of log(1/τ)).

**Theorem M.** *For every sequence that follows the rule, max f ≤ (1+s/2)L at all times.* In other words, ‖w_t‖ ≤ N^{C(1+s)} for a model with N = 2^L leaves, uniformly in t.
*Proof.* For a subtree v let m(v) be the number of its points, and for a leaf ℓ in v let S^v(ℓ) be the sum of the numbers of points in the subtrees strictly inside v that contain ℓ, {ℓ} counted twice; for a leaf v = {ℓ}, S^v(ℓ) = m(v). Put Δ(v) = m(v) − min_{ℓ∈v}S^v(ℓ). Then Δ = 0 for leaves and Δ(T) = max f. If v has children v_0, v_1, then S^v(ℓ) = m(v_i) + S^{v_i}(ℓ) for ℓ ∈ v_i, so
 Δ(v) = max(Q_0,Q_1), Q_i = m(v_{1−i}) − m(v_i) + Δ(v_i).
We show by induction on the height h of v that Δ(v) ≤ (1+s/2)h at all times. Initially Q_0 = Q_1 = 0. A point placed outside v changes nothing. Let a point be placed at a leaf ℓ ∈ v_i. The scores S^{v_i} do not decrease and m(v_i) grows by 1. So Δ(v_i) grows by at most 1 and Q_i does not grow. Q_{1−i} grows by exactly 1. For two leaves of v the terms of S coming from outside v are equal, so the rule, compared with the minimiser of S^{v_{1−i}} on v_{1−i}, gives before the placement
 2m(v_i) − Δ(v_i) ≤ m(v_i)+S^{v_i}(ℓ) ≤ 2m(v_{1−i}) − Δ(v_{1−i}) + s.
Hence after the placement Q_{1−i} ≤ ½(Δ(v_0)+Δ(v_1)+s) + 1, with the values before the placement, and this is ≤ (1+s/2)(h−1)+s/2+1 = (1+s/2)h by induction. So Q_0 and Q_1 never exceed (1+s/2)h. ∎

*What is missing for Theorem 1.* The model differs from the logarithmic kernel in one respect: points outside two sibling subtrees act equally on both of them. On a curve this is false. Points just outside an arc J near one of its end points act much more strongly on the near end of J. Theorem 1 would follow from the model argument if the following could be proved:

**Missing Lemma (decoupling).** There is C_0 = C_0(K,τ) such that, whenever the τ-Leja rule places x_n in one of two neighbouring arcs J, J′ of equal length (in the parametrisation by equilibrium measure), and y is a near-maximum of |w_n| on the other arc, the points x_j, j < n, outside J∪J′ contribute to log|w_n(x_n)| − log|w_n(y)| at most C_0 more than the equilibrium measure would.

I could neither prove nor disprove it. A second attack uses the exact formula for |w_n| on the circle: a real trigonometric polynomial with only real zeros, one local maximum per gap, and each new point splits the highest gap. It runs into the same coupling. Heuristically, deviations of the density at large scales double at each doubling of n until they reach size about log n, and only then does the rule correct them; this explains the size of M_n in §6, but it is not a proof.

---

## 6. Numerical experiments (`code_blind_A/`)

`leja_num.py` computes τ-Leja sequences on fine grids of the outer boundary, parametrised by the exterior conformal map, up to n = 1023. Let M_n = log(max|w_n|/cap^n), m_n = min_klog(|w_n′(x_k)|/cap^{n−1}), and log Λ_n.
* Exact Leja sequences (τ = 1) on the circle, an ellipse, a non-symmetric analytic curve, the interval [−1,1], and two unions of two intervals (masses 1/2, 1/2 and 2/3, 1/3). At n = 1023: M_n between 4.3 and 6.9, log Λ_n between 4.5 and 6.9 (log n = 6.9), and m_n > 0. For the circle M_n = log(n+1) at n = 2^k−1, as known.
* τ = 0.5 and τ = 0.1 on the circle and the interval, with rules chosen to do harm: the admissible point closest to an earlier point, the admissible point with the smallest parameter, a random admissible point. At the checkpoints n = 2^k−1 ≤ 1023: M_n ≤ 8.0, log Λ_n ≤ 8.5, m_n ≥ −1.2 (the extremes are for τ = 0.1); no sign of growth faster than C log n, with larger constants for smaller τ.
* `lebesgue_at_leja.py`: λ_n(x_n) is of the size of Λ_n.
* `tree_game.py`: in the model of §5 with s = 0 the counts of sibling subtrees never differ by more than 1, for every tie-breaking rule tried; with s = 3 they differ by at most 4, and the deficits grow linearly with the height.

* The strongest rule tried, with τ = 0.5 and 0.1 on the circle and the interval: among 48 sampled admissible points, take the one that makes the next maximum largest. Up to n = 511: M_n ≤ 6.6, log Λ_n ≤ 7.1, m_n ≥ 0.7.

---

## 7. Theorem 1 when Γ lies on a line or on a circle

**Theorem C.** *Theorem 1 is true for every set K with (S) whose outer boundary Γ is contained in a line or in a circle.*

**Key Lemma (Andrievskii–Nazarov, arXiv:2111.04607, Lemma 2).** *Let x_0,…,x_q ∈ ℝ, q ≥ 1, |x_0−x_j| ≤ D for 1 ≤ j ≤ q and |x_0−x_j| ≥ Δ for 1 ≤ j ≤ q−1, with D ≥ Δ > 0. Put*
 I_τ(x_0,…,x_q) = min τ^{−m} Π_{l=0}^{m−1}Π_{n_l≤j<n_{l+1}}|x_{n_{l+1}}−x_j| / Π_{j=1}^q|x_0−x_j|,
*the minimum over all 0 = n_0 < n_1 < … < n_m = q. Then I_τ(x_0,…,x_q) ≤ (2/τ²)(D/Δ)^{9/8+2λ⁻¹log(1/τ)}, where λ = 0.2456… is an absolute constant.*

*A line.* Then K̂ has no interior, so K = K̂ = Γ, a finite union of disjoint segments; by an affine map K ⊂ ℝ. Theorem 2 of the source paper (a consequence of the Key Lemma) says Λ_n ≤ (2/τ²)n[diam(K)e^{nG(δ)}/(τδ)]^{9/8+2λ⁻¹log(1/τ)} for every δ > 0. With δ = n^{−2} and Lemma 1, nG(δ) ≤ C, so Λ_n ≤ Cn^C. This is item 3; items 1 and 2 follow by §4.

*A circle.* By an affine map the circle is 𝕋. Either Γ = 𝕋 and K̂ is the closed unit disc, or Γ ≠ 𝕋, ℂ∖Γ is connected and K = K̂ = Γ is a finite union of disjoint arcs. Let 1 ≤ k < n and x ∈ Γ∖{x_0,…,x_{n−1}}, and put x_n := x. By the choice rule at the times n_1,…,n_{m−1} and k (these are ≥ 1), as in §3 of the source paper, for all k = n_0 < … < n_m = n
 |L_{k,n}(x)| ≤ τ^{−m} (|X_k−x_k|/|x−x_k|) Π_{j=k+1}^{n−1}|X_j−x_j|/|x_k−x_j|, X_j := x_{n_{l+1}} for n_l ≤ j < n_{l+1}. (3)
All points here are on 𝕋, since k ≥ 1. By Lemma 2 the points x_k,…,x_{n−1} have mutual distances ≥ 2c_1n^{−2}. So the arc {w ∈ 𝕋 : |w+x_k| ≤ 1/n} contains a point p with |p−x_j| ≥ cn^{−2} for k ≤ j ≤ n, because the excluded points cover an arc length ≤ Cn·cn^{−2} < 1/n for small c. Then |x_k−p|² = 4−|x_k+p|² ≥ 4−n^{−2}, so |x_k−p| ≥ 2−n^{−2}.
Let T(w) = κ(w−x_k)/(w−p), |κ| = 1. Since (w−x_k)/(w−p) − (v−x_k)/(v−p) = (x_k−p)(w−v)/((w−p)(v−p)), T maps 𝕋 to a line through T(x_k) = 0, and for a suitable κ this line is ℝ. Put y_j = T(x_j). Then |x_j−x_k| = |y_j||x_j−p| and |X−x_j| = |Y−y_j||X−p||x_j−p|/|x_k−p| for Y = T(X), so
 |X−x_j|/|x_j−x_k| = (|Y−y_j|/|y_j|)·|X−p|/|x_k−p| ≤ (1+n^{−2})|Y−y_j|/|y_j|, (4)
because |X−p| ≤ 2. In the same way |X_k−x_k|/|x−x_k| = (|Y_k|/|y_n|)|X_k−p|/|x−p| ≤ Cn²|Y_k|/|y_n|. Hence the right side of (3) is at most Cn²(1+n^{−2})^n times the same expression for the real numbers 0, y_{k+1},…,y_n, and minimising over n_1,…,n_{m−1}
 |L_{k,n}(x)| ≤ Cn² I_τ(0,y_{k+1},…,y_n).
Here c_1n^{−2} ≤ |x_j−x_k|/2 ≤ |y_j| for k < j < n and |y_j| ≤ 2/|x_j−p| ≤ Cn² for k < j ≤ n. The Key Lemma gives |L_{k,n}(x)| ≤ Cn^C for 1 ≤ k < n and x ∈ Γ (for x = x_j the value is 0 or 1). For k = 0 use Σ_{k<n}L_{k,n} = 1: |L_{0,n}| ≤ 1+Σ_{1≤k<n}|L_{k,n}| ≤ Cn^C on Γ, also if x_0 is an interior point of the disc. Finally Σ_k|L_{k,n}| is subharmonic, so its maximum over K ⊂ K̂ is its maximum over Γ. This is item 3. Items 1 and 2 follow by §4; for Γ = 𝕋 the polynomials T_n(z) = z^n satisfy ‖T_n‖_K = 1 = cap(K)^n. ∎

**Why this does not extend directly to other curves.** (4) is the point: on a line or a circle a suitable Möbius map makes *every* ratio |X−x_j|/|x_j−x_k| essentially at most the corresponding ratio of real numbers. On a general smooth Jordan curve Γ, with the exterior conformal map Φ, |z−ζ| = cap(K)|Φ(z)−Φ(ζ)|e^{h(z,ζ)} with h ∈ C^∞(Γ×Γ), symmetric and ∫h(z,ζ)dμ(ζ) = 0. So (3) acquires the factor exp Σ_j[h(X_j,x_j)−h(x_k,x_j)]. It is under control if the points of every index block are equidistributed up to O(log n) with respect to smooth test functions. This is again a decoupling statement between far parts of Γ, of the kind of the Missing Lemma in §5.

---

## 8. Literature

Searched after 00:28 PT, when §§1–6 were on disk. No search result came from this repository.

* V. Andrievskii, F. Nazarov, *A simple upper bound for Lebesgue constants associated with Leja points on the real line*, J. Approx. Theory 275 (2022), 105699, arXiv:2111.04607. Theorem 2 there: Λ_n is polynomially bounded for (quasi-)τ-Leja sequences of uniformly perfect sets K ⊂ ℝ. So item 3 for sets on a line is known. The authors say that it is unclear how to generalise the result to the complex setting, because the Key Lemma fails for complex points.
* J.-P. Calvi, Phung Van Manh, J. Approx. Theory 163 (2011), 608–622: polynomial growth for exact Leja sequences of the unit disc.
* R. Taylor, V. Totik, IMA J. Numer. Anal. 30 (2010), 462–486; V. Andrievskii, arXiv:1612.00519; V. Totik, J. Approx. Theory 287 (2023), 105863: subexponential growth, Λ_n^{1/n} → 1, in the last paper for every non-polar compact set. So the qualitative content of Theorem W is known; I did not find its explicit rate.
* S. Pouchol, arXiv:2607.01836 (2026): lower bounds for Λ_n in terms of the Widom factors, and explicit exponents for finite unions of intervals.
* H. Widom, Adv. Math. 3 (1969), 127–232: ‖T_n‖_K ≤ C cap(K)^n for finite unions of smooth Jordan curves and arcs, the fact used in §4. I know it as quoted in later papers of Totik and did not check the original.

For smooth curves and arcs that do not lie on a line or a circle I found no polynomial bound in the literature.
