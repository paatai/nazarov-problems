Curated by Paata Ivanisvili

# NOTE: Problem 8 of Busemann and Petty (N113) in a fixed dimension: which explicit inequality is enough

Constructor of `busemann-petty-8-large-n`, 22 December 2026, 12:19 PT, revised 12:25 PT. **No theorem on Problem 8 is claimed here.** The case n ≥ n₀ is in `volume-product-global/constructor_A2.md`; my check of its sketch is `CHECK_sketch.md`.
Tags: [proved] = proof given here; [numerical] = floating point only.

Notation: K ⊂ ℝⁿ an origin-symmetric convex body, σ the uniform measure on S, E the mean, h = h_K, A = A_K, b = A^{n+1}/E A^{n+1}, vr = (|K|/κ_n)^{1/n}, IK the intersection body. *Solution*: dS_K = C·A^{n+1}du.

## 1. The criterion [proved]

> **(V_n)** For every origin-symmetric convex body K ⊂ ℝⁿ that is not an ellipsoid, some linear image K′ satisfies ∫h_{K′}A_{K′}^{n+1}du / ∫A_{K′}^{n+1}du > (|K′|/κ_n)^{1/n}.

**If (V_n) holds, Problem 8 has a positive answer in ℝⁿ.** *Proof.* Linear images of a solution are solutions. For a solution n|K| = C∫hA^{n+1} and S(K) = C∫A^{n+1}, so E[bh] = n|K|/S(K), and this is ≤ vr by the isoperimetric inequality. ∎

* It is weaker than the inequality of Theorem B in `volume-product-intersection-body/constructor_A.md` (general n), which replaces E[bh] by the lower bound e^{−J/n}vr, J/n = log E A^{n+1} − ((n+1)/n) log E Aⁿ (Hölder and Blaschke–Santaló).
* *Meaning.* Let N be the body with dS_N = A_K^{n+1}du. Then E[bh] = nV(N,…,N,K)/S(N). So (V_n) says: N is closer to the ball than to K (deficits in Minkowski's inequality).
* *Corollary* (Urysohn: E h ≥ vr). In no position can a solution that is not a ball have Cov_σ(A^{n+1},h) ≥ 0.
* A version without a position: **(F_n)** (n^{−1}∫hA^{n+1}du)ⁿ·|(IK)°| ≥ |IK|ⁿ|K|, equality only for ellipsoids. It is invariant under linear maps, it follows from Conjecture S by Hölder's inequality, and it answers *both* problems: for a solution of
  Problem 8 Minkowski's inequality for V(K,…,K,(IK)°) gives the opposite inequality, and for a solution of Problem 5 (hA = c) both sides are equal.

## 2. How much room there is

*Near the ball* [proved to second order; `code_A/check_second_order.py`]. For h = 1+η, η ∈ H_k: E[bh]/vr − 1 = [½(k−1)(n+k−1) + (n²−1)λ_k]·‖η‖²+…, λ_k the multipliers of the Radon transform. The first term is Urysohn's deficit, the second one the covariance:
(3/2)(n+3)+3 for k = 4, (5/2)(n+5)−15/(n+3) for k = 6, −(n+1)/2 for k = 2. So a position that removes the degree 2 is needed, and for k = 4 the covariance *helps*.
*Far from the ball* [numerical, Monte Carlo, `code_A/check_criterion.py`]: cube, cross-polytope, double cone, cylinder, random polytopes in isotropic position for n = 3, 4, and the first three for n = 5: E[bh]/vr between 1.06 and 1.40; the covariance was positive in every case; the factor e^{−J/n} lost by Theorem B is 0.984–0.998.

## 3. An explicit estimate for all solutions and all n [proved]

**Proposition.** Let s = (Var h)^{1/2}/E h and β = (Var b)^{1/2}. (a) If h has no part of degree 2 (position of minimal mean width; every K has one, Giannopoulos–Milman), then E h/vr ≥ 1+(3(n+3)/n)·s². (b) For a solution in this position s ≤ (n/(3(n+3)))·β; in every position s ≤ (n/(n+1))·β.
*Proof.* Let w_j = V(K[j],B[n−j])/κ_n; w₀ = 1, w₁ = E h, w₂ = E h²−E|∇h|²/(n−1), w_n = |K|/κ_n. By Aleksandrov–Fenchel log w_j is concave, so w_n ≤ w₁(w₂/w₁)^{n−1} = w₁ⁿ(w₂/w₁²)^{n−1}. The eigenvalues on even functions are 2n, 4(n+2), …; so
w₂/w₁² ≤ 1−c s² with c = 4(n+2)/(n−1)−1 = 3(n+3)/(n−1) in case (a), c = 2n/(n−1)−1 = (n+1)/(n−1) in general. Hence vr/E h ≤ (1−cs²)^{(n−1)/n} ≤ 1−((n−1)/n)cs². This is (a). For a solution vr/E h ≥ E[bh]/E h ≥ 1−βs. ∎
*Use.* The support function of a solution is as close to a constant (in L²) as A^{n+1} is. Linearized at the ball β = 3s for k = 4, and 3·n/(3(n+3)) = n/(n+3) < 1: this estimate alone contracts for every n ≥ 3, without the sign in Section 2. Not proved: β < (3(n+3)/n)s for all K. It is close to
false for the double cone, n = 4 (5.1 against 5.25), so it should not be used in place of (V_n).

## 4. Why 5 ≤ n < n₀ is not covered

1. *Volume.* Let V = S(K)/(nκ_nEρ^{n−1}), v = (|K|/κ_n)^{(n−1)/n}/Eρ^{n−1}. The route of `busemann-petty-8-small-n` needs log V−log v > J/n. For a solution with isotropic S_K, A_K ≤ κ_{n−1}P, P = |K|u^⊥|/κ_{n−1} = V·Tb (normalized by Eρ^{n−1} = 1), and the cosine transform gives ‖P/V−1‖₂ ≤ β/((n+1)(n+3)); so A_K is almost bounded by a constant. For two-valued laws of A/(κ_{n−1}V) ≤ 1
   the largest J/n is 0.42·log V if n = 5, V ≤ 1.2 [numerical]. So log v ≤ 0.55 log V would be enough in this range. With the one-dimensional constraints of that route the linear programs give this for n = 5 with a factor 1.4–2.2 to spare, for n = 6 only with 1.0–1.05 [numerical, coarse grids]. So I do not expect that method to pass n = 6.
   (The error term from P/V−1 is not controlled here for V → 1.)
2. *Explicit n₀.* As far as I can see, moment bounds for log-concave densities alone give only Var(A_K)/(E A_K)² ≤ C/n² (estimate for the part of degree 4, C of order 1, not written out). The high-dimensional proof needs o(1/n²), and gets it from Klartag's bound for the Poincaré constant. So an explicit n₀ needs an explicit constant there.
3. *Problem 5.* (F_n) is an equality for its solutions, so there it is not easier than the problem. For a solution (hA = c) one has (E h^p)^{1/p} = c(E A^{−p})^{1/p} and c ≤ κ_{n−1}vr^{n−1}(κ_n/|K°|)^{1/n} (Busemann). So it would be enough that
   (E h^p)^{1/p}·(|K°|/κ_n)^{1/n} > κ_{n−1}vr^{n−1}·(E A^{−p})^{1/p} for one p and all isotropic K. At the ball all gradient terms cancel and there is room, ((p+1)/2)(1−9/(n+1)²)·‖η‖² for k = 4. **But this is false for the cube**: quotient of the two sides for p = 1:
   .9995 (n = 3, within the error), .992 (n = 5), .973 (n = 8), .938 (n = 20); also for p = 2 and 8 from n = 8 on [numerical, `code_A/check_problem5_candidate.py`]. The version max_u h(u)A(u) ≥ κ_{n−1}vr^{n−1}(κ_n/|K°|)^{1/n} of the coordinator's notes is not affected (cube: 1.27 for n = 3).

**What I would try next.** (V_n) for 5 ≤ n ≤ 8 for bodies near the ball, where the sign of the covariance removes the degree 4 and leaves 15/(n+3) against (5/2)(n+5). Far from the ball it is not clear that (V_n) is easier than Theorem B: the covariance is linear in λ₆, while J is
quadratic in λ₄, and ρ^{n−1} is large at far points. There the volume term (Section 4.1) is the real obstacle.
