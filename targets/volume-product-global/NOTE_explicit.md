Curated by Paata Ivanisvili

# NOTE: which dimensions can the high-dimensional scheme reach with explicit constants? (Problems 5 and 8, N112 and N113)

Constructor of `volume-product-global`, Tuesday 22 December 2026, 13:15 PT, last change 14:01 PT. [A], [A2], …, [A5] are the files `constructor_A*.md`.
Tags: [proved] = proof here or in the file quoted; [heuristic] = sizes, not proved; [numerical] = floating point only. **No explicit n₀ is claimed.**

**Answer in three lines.**
1. The *local* part of the scheme is now explicit in every dimension n ≥ 3: [A4, Theorem 6] for Problem 5 (Banach–Mazur distance ≤ 1+1/(90n²), for n ≥ 7 ≤ 1+3/(5n²)) and [A5, Theorem 10] for Problem 8 (≤ 1+min{1/(4n(n+6)), 10/n³}, n ≥ 4).
2. The *global* part cannot give a moderate n₀. The first step needs that the marginals of K have, on average over the directions of K itself, kurtosis close to 3. The only known proof uses the Poincaré constant P of K; with the constants of [A, Lemma 4] it needs n ≥ 864P², and P ≥ 1 always. The best explicit bound for P is of order n, so with explicit constants the step does not close in any dimension.
3. For the middle dimensions one should replace the scheme by one inequality. Section 3 has a new candidate for Problem 5, (G), for n ≥ 5. Near the ball it is true exactly for n ≥ 4 (proved, Proposition N1). For n = 4 it fails for some bodies at a moderate distance from the ball (numerical); for n ≥ 5 all tests support it. Section 4 splits the inequality (I) of the coordinator into two for n ≥ 4.

**Notation** as in [A4]: r = ρ_K^{n−1}/Eρ_K^{n−1}, a = 𝓡r, λ_k, E_k = k(k+n−2), 𝒩 = {6,10,14,…}; position r_2 = 0. S = E|∇a|². E_r f = E[rf].

---

# 1. Table of losses, Problem 5

Let q = 8‖r_4‖²/((n+4)(n+6)). [proved] q is the mean, over directions u with the density r, of n(n+2)E_r⟨w,u⟩⁴/3−1, i.e. of "kurtosis/3 minus 1", and the part of degree 4 of S is 4.5(n+2)(n+4)(n+6)q/(n²−1)² ≈ 4.5q/n.
"True size" [heuristic, n large]: for a product body with excess kurtosis κ of the coordinates ‖r_4‖² ≈ κ²n/24, q ≈ κ²/(3n), n²S ≈ 1.5κ²: cube (κ = −1.2) q ≈ 0.48/n, n²S ≈ 2.2; ball of ℓ₁ⁿ (κ = 3) q ≈ 3/n, n²S ≈ 13.5.

| Step of [A] | What it needs | With the proof of [A] | True size: cube / ℓ₁-ball |
|---|---|---|---|
| 1. S small for every K (Lemma 4) | E[d·|Δa|] is absorbed, i.e. ‖Δa‖² ≈ 4nS ≈ 18q ≤ ¼, q ≤ 1/72 | ‖r_4‖² ≤ 1.5P²n, so q ≤ 12P²/n: **n ≥ 864P²** | n ≥ 35 / n ≥ 216 |
| without a Poincaré constant | the same | log-concavity gives only q ≤ 1 (kurtosis ≤ 6): **never** | |
| 2. n·b ≤ C·nS, volume deficit | δ = E|r−1| ≤ (2nb)^{1/2} ≤ 1/10, nb ≤ 1/200 | nS ≤ (54P²+170)/n: n ≥ 4.5·10⁴ for P = 1 | n ≥ 430 / n ≥ 2700 |
| 3. ‖r_k‖ ≤ C_{k,q}δ^{1−1/q} | reverse Hölder inequality for polynomials of degree 4, 6, … on K (Carbery–Wright) | constants of the form (Cq)^k; not computed | Gaussian size 3^{k/2} for q = 4 |
| 4. from δ to max |log a| (Section 6, Step 4) | max a/min a ≤ (1+n²/140)^{1/(n−1)} [A4]; δ of order (2 log n/n)^{3/2} | one more turn of Step 3 | n = 10³: δ ≤ 10^{−3} |
| 5. local part | — | **explicit, every n ≥ 3** [A4] | |

*What is known about P.* For every log-concave measure P ≤ 4E|X−EX|²/(log 2)² ≈ 8.3n (isotropic; Kannan, Lovász and Simonovits). For a solution of Problem 5 in isotropic position max h_K ≤ √6·min h_K ≤ √6·(n+2)^{1/2}, so P ≤ (diam K)²/π² ≤ 24(n+2)/π² ≈ 2.4n (Payne and Weinberger). Klartag's P ≤ C log n has no explicit C. Step 1 needs P ≤ (n/864)^{1/2}. So the conclusion is the same for every bound that is explicit today.

*What a solution gives for free* [proved in a few lines, but not sufficient]: S ≤ (4.5q+o(1))/n with q ≤ 1, so log h_K = const−log a has variance O(1/n²) on S: in most directions h_K is constant up to a factor 1+O(1/n), without any deep theorem. The missing point is a statement of this kind for ρ_K.
*Where the Poincaré constant is really used* [heuristic]. If the relative entropy Ent(r) is bounded, then the harmonics of r of fixed degree are bounded by the Carbery–Wright inequality alone, and the bootstrap of [A, Section 6] starts. For larger entropy, P_r(|g| > s) ≤ (Ent(r)+log 2)/log(1/σ(|g| > s)) for g ∈ H_6 gives ‖r_6‖² ≤ C·Ent(r)⁶, and with [A4, Lemma 7(a)] Ent(r) ≤ C·Ent(r)⁶/n². So only the range n^{2/5} ≲ Ent(r) ≲ n has to be excluded with a bound for P.

*The gap in a fixed dimension* (Problem 5). On the other side there is an a priori bound for all solutions. Let K be a solution in isotropic position and let F_u be the density of ⟨X,u⟩/h_K(u), X uniform in K. Then F_u is an even probability density on [−1,1], F_u^{1/(n−1)} is concave, F_u(0) = c₀ does not depend on u, and h_K(u)² is a constant divided by the second moment of F_u. For given c₀ the second moment is largest if F_u^{1/(n−1)} is linear on [0,1], and smallest if it is constant on [0,s] and then linear to 0 at 1 (one crossing) [proved; the same argument as in Theorem E of `busemann-petty-5-reductions/constructor_A2.md`, where n = 3 is done]. The supremum over c₀ gives max h_K/min h_K ≤ q_n (`code_explicit/a_priori_ratio.py`, floating point). So K lies between an ellipsoid and its q_n-fold multiple:

| n | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 20 | 50 | ∞ |
|---|---|---|---|---|---|---|---|---|---|---|
| all solutions: d_BM ≤ q_n | 1.300 | 1.412 | 1.506 | 1.586 | 1.655 | 1.715 | 1.814 | 2.084 | 2.306 | √6 |
| only ellipsoids: d_BM ≤ 1+ε_n [A4] | 1.0013 | 1.0062 | 1.0099 | 1.0116 | 1.0122 | 1.0093 | 1.0060 | 1.0015 | 1.0002 | |
| the same in the position r_2 = 0: max ρ/min ρ ≤ R_n | 1.0036 | 1.0185 | 1.0335 | 1.044 | 1.051 | 1.055 | 1.061 | 1.073 | 1.061 | 1 |

---

# 2. Problem 8

The chain of [A2] starts from the same quantity: the volume deficit of K is at most that of (IK)°, i.e. at most n·b((IK)°) ≤ C·nS. So the rows 1 and 2 of the table are the same, and no explicit n₀ results. The local part is explicit in every dimension by another, elliptic argument: [A5, Theorem 10] (`constructor_A5.md`): Banach–Mazur distance ≤ 1+min{1/(4n(n+6)), 10/n³}, i.e. 1.0062, 1.0045, 1.0034 for n = 4, 5, 6.

---

# 3. A candidate that contains Problem 5 for n ≥ 5

> **(G)** (n ≥ 5) For every origin-symmetric convex body K ⊂ ℝⁿ in the position r_2 = 0, with h = h_K, ρ = ρ_K:
>  −E⟨∇a,∇r⟩ = −Σ_{k≥4}E_kλ_k‖r_k‖² ≤ (n−1)·E[ra(1−ρ/h)], with equality only for the ball.

**(G) in dimension n implies Problem 5 in dimension n** [proved]: for a solution the opposite inequality holds [A4, Lemma 7(a)] (this is Proposition 3 of `busemann-petty-5-linear`), and every K has a linear image with r_2 = 0.

*Other forms* [proved by a computation]. Let F(t) be the mean of r(w)r(w′) over all pairs with ⟨w,w′⟩ = t. Then F = Σ_k‖r_k‖²P_k with the normalized Gegenbauer polynomials P_k, and the left side of (G) is F″(0). With X = ∇log ρ_K, (G) reads
 (n−1)·𝔼[r(u)r(v)⟨X(u),v⟩⟨X(v),u⟩] ≤ 𝔼[r(u)r(v)(1−ρ(u)/h(u))], 𝔼 = mean over orthogonal pairs u ⊥ v.
If the condition u ⊥ v is replaced by independent u, v, the left side is a multiple of tr(Q²), Q = E[r u⊗X], and Q = 0 exactly because r_2 = 0. The next term (degree 4) has the good sign.

**Proposition N1 [proved].** *(G) holds near the ball exactly for n ≥ 4. If n ≥ 4, there is ε(n) > 0 such that (G) holds, with strict inequality unless K is a ball, for every K with r_2 = 0 and max ρ_K/min ρ_K ≤ 1+ε(n); no smoothness is assumed. For n = 3 it fails for K = {ρ ≤ exp(εY)}, Y harmonic of degree 6, ε → 0 (after a linear map Id+O(ε²) that restores r_2 = 0).*

*Proof.* Let φ = log ρ_K with Eφ = 0, ψ = log h_K, d = ψ−φ, ε = osc φ → 0; C depends on n, C_m on n and m.
(i) *For every fixed m, E d ≥ ½Σ_{k≤m}E_k‖φ_k‖²−C_m‖φ‖³.* Let g = Σ_{k≤m}φ_k; all derivatives of g are ≤ C_m‖φ‖. As h_K(u) ≥ ρ_K(w)⟨u,w⟩, with w = T(u) = exp_u(∇g(u)) we get d(u) ≥ φ(T(u))−φ(u)+log cos|∇g(u)|. T is a diffeomorphism with Jacobian 1+Δg+O(C_m‖φ‖²), so E φ(T) = −E φΔg+O(C_m‖φ‖³) = E|∇g|²+O(C_m‖φ‖³).
(ii) *E d ≥ c_nE|∇φ|² with some c_n > 0.* Let φ be differentiable at z, u the outer normal at ρ_K(z)z, α the angle between z and u, so tan α = |∇φ(z)| ≤ C√ε, and let x = (z+u)/|z+u|. Then ψ(x) ≥ φ(z)+log cos(α/2), φ(x) ≤ ψ(u)−log cos(α/2) and ψ(u) = φ(z)+log cos α. So d(x) ≥ log(½(1+1/cos α)) ≥ (¼−Cε)|∇φ(z)|². For two such points ⟨ρ_K(z)z−ρ_K(z′)z′,u−u′⟩ ≥ 0 by convexity, hence ⟨z−z′,u−u′⟩ ≥ −Cε|z−z′||u−u′|, and |x−x′|² ≥ (¼−Cε)(|z−z′|²+|u−u′|²). So the inverse map x ↦ z has a Lipschitz constant ≤ 2+Cε, and E d ≥ (2+Cε)^{−(n−1)}(¼−Cε)E|∇φ|².
(iii) As r−1 = (n−1)φ+O(ε|φ|+ε‖φ‖) and ∇r = (n−1)(1+O(ε))∇φ, the left side of (G) is ≤ (n−1)²Σ_{k∈𝒩}E_k|λ_k|‖φ_k‖²+CεE|∇φ|², and the right side is ≥ (n−1)(1−Cε)E d. For θ ∈ (0,1) combine (i) with the weight 1−θ and (ii) with the weight θ. It remains to see that (1−θ)/2 > (n−1)|λ_k| for k ∈ 𝒩, k ≤ m, and θc_n > (n−1)|λ_k| for k > m. The first is true for small θ, because (n−1)|λ_6| = 15/((n+1)(n+3)) < ½ for n ≥ 4; the second for large m, because λ_k → 0. The errors are ≤ (Cε+C_mε)E|∇φ|². ∎
For C²-small perturbations of degree k one has E d = ½E_k‖φ‖²(1+o(1)), so the quotient (left side)/(right side) tends to 2(n−1)|λ_k| if k ∈ 𝒩; for k = 6 this is 30/((n+1)(n+3)) = 1.25, 0.86, 0.63, 0.48, 0.38, 0.21 for n = 3, 4, 5, 6, 7, 10. ∎

*Remarks.* (1) With [A4, Lemma 7(a)] this is a short proof of the local theorem for Problem 5 in dimension n ≥ 4 (not explicit; the explicit form is [A4, Theorem 6]). (2) `N112_middle.md`, item 5, uses E d = ¼(E|∇φ|²+E|∇ψ|²) for small amplitude. This formula is right for n ≤ 3 only (for the ball cut by small caps E d = E|∇φ|²/n and E|∇ψ|² = 2E|∇φ|²/(n(n−1))); but it is not needed: by (i) every fixed degree enters E d with the full weight ½, and so Proposition 3 of `busemann-petty-5-linear` alone excludes all small solutions for every n ≥ 4 (not only for n ≥ 6).
*Tests* [numerical, `code_explicit/`]:

| Bodies | n | quotient |
|---|---|---|
| **bodies of revolution**, hill climbing from exp(±εP_6) (`G_revolution.py`; best body checked on a finer grid) | 3, **4**, 5, 6, 7 | 1.38, **1.046** (max ρ/min ρ = 1.13), 0.82 (two starts), 0.65, 0.54 |
| balls of ℓ_pⁿ, p = 1, 1.3, 3, 6, 20 | 3, 4, 6, 8, 12 | negative (degree 4 dominates) |
| ball cut by 12 caps (icosahedron) | 3 | up to 1.34: (G) is false for n = 3 |
| convex hulls of {ρ ≤ exp(−εY)}, Y of degree 6 with the symmetry of the 24-cell | 4 | 0.85 for small ε, then decreasing to 0.77 |
| ball cut by 24 caps (24-cell); 24-cell | 4 | up to 0.67; 0.55 |
| ball cut by 54 caps (weights of E₆) | 6 | up to 0.53 |
| ball cut by 56 caps (weights of E₇); 14 polytopes and hulls as above with this symmetry | 7 | up to 0.72; up to 0.39; up to 0.51 |
| polytopes with the symmetry of E₈, of the 600-cell | 8, 4 | negative (first harmonic of degree 8, 12) |

The groups were chosen because they have no invariant harmonic of degree 4. **For n = 4 (G) is false** (numerical, first line of the table: quotient 1.046 on grids with 500 and 1500 points), although it is true near the ball. For n ≥ 5 no body with a quotient ≥ 1 was found; the largest values are 0.82, 0.65, 0.72 for n = 5, 6, 7. The searches are short, so this is weak evidence for n = 5.
*For n ≥ n₀* (G) is a consequence of the method of [A], [A3] at least for bodies that are not close to the ball; I did not write this out.
*What a proof needs.* In (G) both sides are linear in the pair measure r(u)r(v), and no volume product and no stability theorem occurs. The left side is a tensor of order 6: it is at most (15W/n²)·E_r|X|² with W = sup n⁵E_r|V(w,w,w,w,w,·)|²/120 over symmetric traceless V of order 6 with ‖V‖ = 1 (W = 1+o(1) for the ball). The right side of (G) is at least of the order E_r|X|²/n for bodies with bounded gradient X. So one may lose a factor of order n/30 in W, instead of the factor n/864 in Section 1; but bounds for polynomials of degree 5 on K enter again [heuristic].

---

# 4. The inequality (I) splits for n ≥ 4

(I) (`/tmp/coord/N112_master.md`): E_{ν°}w ≥ E_νw, w = log(h_KA_K), ν and ν° the normalized cone measures of K and K° on the directions of normals of K. The number κ_{n−1}|K|/κ_n (value of h_KA_K for the ellipsoids of the same volume) lies between the two sides to second order at the ball:

> **(J⁻)** E_ν log(h_KA_K) ≤ log(κ_{n−1}|K|/κ_n), **(J⁺)** E_{ν°} log(h_KA_K) ≥ log(κ_{n−1}|K|/κ_n).

Second order for log h_K = ψ harmonic of degree k, ‖ψ‖ = 1, μ = (n−1)λ_k [proved; exact arithmetic in `code_explicit/second_order.py`]:
 (J⁻): −E_k(½+μ)+½(1+2nμ−μ²), negative for all even k ≥ 4 if n ≥ 4; for n = 3 only k = 6 is bad (+3.7).
 (J⁺): ½E_k+½(1−4n−2nμ−μ²), positive for all even k ≥ 4 and n ≥ 3, but only 1.9 (n = 4) to 1.7 (n = 10) for k = 4.
Both vanish for k = 2.
*Test* [numerical, `code_explicit/J_revolution.py`]: hill climbing among bodies of revolution (position r_2 = 0, α the angle between a boundary point and its normal), values relative to N = E_ν log(1/cos α): (J⁻) for n = 4: difference of the two sides ≤ −0.18·N (1200 bodies; near the ball −0.20·N for degree 6); (J⁺): ≥ 0.147·N for n = 4 and ≥ 0.121·N for n = 5 (1400 and 1700 bodies). The search always moved towards the ball, where the second order formula decides. No violation was found. Short searches, only bodies of revolution.
So (J⁻) has much room, and (J⁺) is as delicate as the stability of the Blaschke–Santaló inequality. An exact form of (J⁻): with cos α = h/|x| at the boundary point x = ρ(w)w, r_* = ρⁿ/Eρⁿ and L(s) = log E r^s,
 E_ν log(h_KA_K)−log(κ_{n−1}|K|/κ_n) = E[r_* log cos α]+E_ν log a+T, T = L′(q)/(n−1)−L(q), q = n/(n−1), 0 ≤ T ≈ ½Var(log ρ).
The first term is ≈ −½E|∇log ρ|², so a Poincaré inequality with a constant of order 1 (not 1/(2n)) on S with the weight r would suffice for the term T.
For a solution of Problem 5, h_KA_K = c, and n·log(cκ_n/(κ_{n−1}|K|)) = (volume deficit of K)−(deficit of K in Busemann's intersection inequality) [proved]; (J⁻) says that this is ≤ 0.

---

# 5. Recommendation

(1) Record [A4] and [A5] (explicit neighbourhoods; a computer-assisted proof in a fixed dimension can stop at their boundary). (2) For Problem 5 in the dimensions n ≥ 6, where the tests leave some room, try to prove (G); the bodies to be considered have max h_K/min h_K ≤ q_n in the isotropic position. For n = 3 and n = 4 (G) is false; there one has to combine it with [A4, Lemma 7(c)], which a solution satisfies too. (3) For both problems at once: (J⁻) and (J⁺) for n ≥ 4; in contrast to (G) they passed the tests also for n = 4.
