Curated by Paata Ivanisvili

# Hostile audit A: measures whose principal-value Cauchy transform vanishes almost everywhere on the measure (N054, third target)

**Objects:** `constructor_A.md`, md5 ee91454daf0ba98d5265ca7f1de45c26 (Theorems 1, 3, 4, Corollary 2) and `supplement_A.md`, md5 0289f7f866f57a5403bc4d1391465b81 (Theorems 5, 6). Audit started 22 December 2026, 07:39 PT; the supplement from 08:00 PT. First version 08:08 PT; **FINAL, 08:21 PT.** No `blind_*` file of the folder was opened. The previous target (`pv-cauchy-measures-2`) is used as verified; I know it from my own reconstruction. My programs: `code_audit_A/`.

## 1. Verdicts

| Claim | Validity | Novelty, as far as I can tell |
|---|---|---|
| Theorem 1 (a), (b): solutions = norm closure of the elementary ones | **VALID** | new |
| Theorem 1 (c): on a line, with intervals and real polynomials | **VALID** | new; model on the line: Poltoratski and Remling 2011 |
| Corollary 2: all densities on a given rectifiable set | **VALID** | new |
| Theorem 3 (a): formula for the positive solutions on a line | **VALID**; the words "free sets", "free parameters" must go (F3) | standard |
| Theorem 3 (b): geometric criterion (T) | **VALID** in both directions; second proof in Section 3.3 | criterion (T) new; the correspondence between measures and domains is known (F1) |
| Theorem 3 (c): positive approximation on a line | **VALID** | close to known |
| Theorem 4: one Lipschitz graph | **VALID** | the method is the classical one for Riemann–Hilbert problems (F4); exact statement not found |
| Theorem 5: positive solutions = limits of positive elementary ones after small motions | **VALID**, one slip of wording (F6) | new |
| Theorem 6: approximation by prescribing the masses | **VALID** | new |
| "Theorem 3 (b) answers the Question of Melnikov, Poltoratski and Volberg, p. 306" | **ACCEPTED** | – |

I found no gap. All required fixes concern credit and wording (Section 6). Three additions are mine and have been checked by nobody else:
* a second proof of Theorem 3(b), with a formula for C(ν) in terms of the slope of the boundary (Section 3.3);
* Proposition M: the motion in Theorem 5 cannot be avoided (Section 5.3);
* Remark A: Theorem 5 for positive measures with atoms, outline of the proof (Section 5.4).

**Status, my recommendation: SOLVED, with the sense in the same line** ("characterized as limits of explicit algebraic solutions; explicit on a line"), after the blind reconstruction. If the index cannot carry this qualification, or if Theorem 5 is not confirmed: PARTIAL. Reasons on both sides: Section 7.

## 2. Theorem 1 and Corollary 2

*Sources of the tools.* (T1) is the theorem of Mattila and Melnikov (abstract and introduction read): for every finite complex measure σ on ℂ and every Lipschitz graph Γ the maximal transform is of weak type (1,1) on Γ, and the principal value exists almost everywhere on every rectifiable curve.

**"If" (Section 4).** Correct. The arcs are fixed one at a time, and then n → ∞; so it does not matter that the constant c_Γ depends on the arc. Borel–Cantelli gives C_*(ν−ν_n) → 0 almost everywhere on Γ. The principal value of the limit exists by (T1), not only along a subsequence. If g(x) ≠ 0, then g_n(x) ≠ 0 for large n, so x lies on an arc of ν_n. At the atoms the equation is a hypothesis; points that are atoms of some ν_n but not of ν are |ν|-null.

**"Only if" (Section 5).**

| Step | What I checked | Result |
|---|---|---|
| 1 | Pairwise disjoint arcs although the C¹ curves that cover E may cross: disjoint compact sets K_i first, then neighbourhoods inside a third of their distance; K avoids all atoms (a countable set); Γ avoids z_1,…,z_J | correct |
| 2 | sign in (3.1); dominated convergence by C_*ν ≤ M on K; Fubini; the bound of C_rφ outside K, uniform in r (difference ≤ cA_0, mean over B(y,r/2) ≤ cA_0, |Cφ| ≤ 1 almost everywhere because K has area zero) | correct; this is the only place where C(ν) = 0 is used |
| 3 | weak-* limit: supported on K; |Cφ(z)| ≤ 1 at **all** z ∉ K, also on Γ∖K, since K_n shrinks to K; Λ(φ_n) → Λ(φ) because C(g1_K) ∈ L²(Γ) | correct |
| 4 | W is convex and balanced; T(δ_a) pairs to −Q(a); boundedness of Q near z_j forces t_j = 0; φ ∈ L^{4/3} is bounded by (T2), so φ ∈ B(K′); 2ε against 3ε | correct |
| 5 | order of choices K, M, K′, a_l, ε_1; the matrix is a Cauchy matrix between two invertible diagonal matrices (ρ(a_l), ρ(z_j) ≠ 0) | correct |
| 6 | Lemma 3.2(b) for a density in L^{5/4} | correct |
| 7 | dS_j/dμ_k = (z_j−b_k)^{−2}; the poles of R_2 at c_l cancel; constant term of f_3 at z_j is 0; masses |n_l|(1+o(1)) on the short segments; total 14ε | correct |

*The points named in the task.* **Choice of the arcs:** K′ is chosen after K and depends only on it. **Mass near the ends of the arcs:** the density of ν_2 grows like |w−e|^{−1/2} there, but the constructor never estimates it pointwise. The whole difference ν_2 − ν_1 is the measure σ, and ‖σ‖ ≤ 4ε includes the ends. **Atoms:** an additional condition C(ν)(z) = 0 at each atom is necessary in (b), as the constructor says; the correction with the points b_k is needed because the factors k_{c,c,d} change the constant terms by O(d²).

**Lemmas 3.1, 3.2.** All identities recomputed: (i/π)(R/ρ_+)dw, the splitting ρ = Q_0 + Cκ_1 with C(κ_1) = −Q_0, the formula for ρCν, C(h) = r. Numerical test on three curved arcs (`curved_arcs.py`): principal values below 3·10⁻⁵, C(h) = r up to 3·10⁻⁵.

**Theorem 1(c).** For |Re w| ≤ π/4: |tan w|² = (cosh 2b − cos 2a)/(cosh 2b + cos 2a) ≤ 1 and Re tan w = sin 2a/(cos 2a + cosh 2b) ≤ tan a (w = a+ib). So Q_s is as claimed. π²‖φ‖² ≤ 8L + 4‖φ‖² gives the bound in L², since π² > 4. The complex case (4ε against 5ε) is right.

**Corollary 2.** Correct, also if g vanishes on a part of E.

## 3. Theorem 3

### 3.1 Parts (a) and (c)
Every formula recomputed (the signs of d and of t/(t²+y²) − t/(1+t²); the product formula with the factor (−1)^k; Scheffé's lemma). Correct. Condition (iii) says that there is no singular part. It is a true restriction on (E,F): Nazarov, Volberg and Yuditskii (arXiv:0711.0948) and Li (arXiv:2609.27133) construct sets for which (i) and (ii) hold and ∫g < m. No criterion for (iii) in terms of E and F is known.

### 3.2 Part (b), the constructor's proof
* *Shape of the image.* Φ is univalent because Φ′ = Cν has values in the lower half-plane. The level lines of Im Φ are graphs over y; on them Re Φ is monotone, and it tends to +∞ (ratio |z−t|/|i−t| bounded below, Fatou). H is upper semicontinuous because the image is open. **The value −∞** is treated correctly: if H(v) = −∞, then κ(Φ) tends to a boundary point along the level line, so Φ has no finite angular limit at x(v).
* *End points.* X_v(y) → x(v) for all but countably many v, and (6.1) is the quantile transformation. Correct also with atoms (then x(v) is constant on an interval of v).
* *(T) is necessary.* Rouché's theorem on the circle of radius |z_0−x| sin(a)/2: correct, and the directions ±(π/2−a) give exactly tan a.
* *(T) is sufficient, absolute continuity.* The set V_1, the Lipschitz function h ≥ H with equality on V_1, the Jordan domain O_1 ⊂ O, the theorem of F. and M. Riesz, Lindelöf's theorem for p = Φ^{−1}∘ψ, the function P[k] with infinite limits on a null set: all correct. Only "limsup finite for almost every v" is used.
* *(T) is sufficient, C(ν) = 0.* The union of the two sectors has the opening 3π/2 + α − 2a > π. The bound |p(ζ)−x| ≥ c|ζ| follows from the lemma of Schwarz and Pick for −1/(p−x). Correct.
* *All H occur.* Denjoy–Wolff point at infinity, Im(1/Φ′) ≥ 0, finite total mass: correct.

### 3.3 A second proof, and a formula
Let ν ≥ 0 be absolutely continuous, ν = g dx. For almost every v the function Cν has at x = x(v) an angular limit q = C(ν)(x) − iπg(x) = |q|e^{iα} with 0 < g(x) < ∞, −π < α < 0. By (6.2) and Rouché's theorem the domain contains, for every ε > 0, all points u + iv′ with u > H(v) + cot(α)(v′−v) + ε|v′−v| and |v′−v| < δ(ε). So the Dini derivates satisfy D⁺H(v) ≤ cot α ≤ D₋H(v). By the theorem of Denjoy, Young and Saks (for max(H,−n), an arbitrary finite function) D⁺ < +∞ and D₋ > −∞ imply D⁺ = D₋ for almost every v. Hence **for almost every v**

 D⁺H(v) = D₋H(v) = cot α, that is, C(ν)(x(v)) = −π g(x(v)) · D⁺H(v).

Condition (T) says D⁺H ≤ 0 ≤ D₋H for almost every v; so for absolutely continuous ν it is equivalent to C(ν) = 0 ν-almost everywhere. This proves both directions at once, without the sector of opening greater than π. (Numerical check of the formula for a density that is not a solution: `dini_check.py`.) It also shows what (T) means: *at the end point of almost every horizontal ray the domain has an inner tangent, and this tangent is vertical.*

### 3.4 Does it answer the question of 2008?
Yes. I compared with the published text (Publ. Mat. 52, pp. 305–306). There M_+(ℝ) consists of the finite positive measures with **compact support**, and a comb-like domain lies in {Re w > q} and contains {Re w > r}. Remarks for the sheet:
1. Compact support means that H is bounded above. (If supp ν ⊂ [A,B], then Re Φ ≤ C near [A,B], where all level lines end. If H ≤ r, reflection in the two half-lines on the boundary shows that Im Φ is constant near ±∞.) So (T) answers the question for the class of the source, and for all finite measures.
2. The source also requires H ≥ q. This is an extra restriction: for ν = δ_0 the image is the whole strip, and there are reflectionless ν with H unbounded below. The sentence of the source "comb-like if and only if F′ is a Cauchy potential of μ ∈ M_+(ℝ)" is not exact; also the sign of F′ there belongs to rays to the left. This does not affect the answer.
3. For rectifiable domains (T) is equivalent to condition (19) of the source, because both are equivalent to C(ν) = 0.

## 4. Theorem 4
(L1)–(L4), Lemma 7.1 and both directions checked line by line. ‖u_t‖² ≤ 2e(t)/t because ∫_1^∞ s^{−2}log s ds = 1; ∫min(|G|,t)² = t e_1(t) with e_1(t) → 0 as a Cesàro mean; the product of the two square roots is (e e_1)^{1/2} → 0. The Cauchy formula (L3) needs only G O_t ∈ N⁺ with boundary values in L². Correct. For E = union of arcs one gets G = P/∏(z−a_i), with poles on Γ itself; so G need not continue across Γ, and the theorem is consistent with that (numerical check of g = (1/π)e^{b/2}G: relative error 5·10⁻⁸).

## 5. The supplement: Theorems 5 and 6

### 5.1 "If" (S1)
* θ_n = Ψ_n^{−1} − id has the Lipschitz constant d/(1−d) ≤ 2d. D_n(x,y) = F(a)/(x−y) with F(a) = −a/(1+a), a = (θ_n(x)−θ_n(y))/(x−y), |a| ≤ 2d_n; the smoothness estimate holds with the constant c d_n in both variables on all of ℂ.
* *Norm ≤ c_Γ d_n on L²(Γ).* Write θ_n = d_nθ̃; then D_n = d_n·F_n(…)/(…) with F_n bounded in C^∞ uniformly in n. The theorem of Coifman, McIntosh and Meyer (for smooth F of several variables: Coifman, David and Meyer) gives the linear factor d_n, also on a C¹ arc that is not a graph, because a C¹ arc is a chord-arc curve.
* *Weak type for all complex measures on ℂ*, for the maximal operator: Nazarov, Treil and Volberg 1998, Theorem 3 (statement checked in arXiv:math/9711210), applied to D_n/d_n. The kernel is defined and has the standard estimates on ℂ×ℂ; this is needed and true.
* *Principal values.* The two truncations differ in an annulus of relative width c d_n. Here n is fixed and r → 0, so only the density |g_n(x)| of the rectifiable measure μ_n enters. The error c d_n|g_n(x)| tends to 0 because g_n(x) → g(x). Correct.

### 5.2 "Only if" (S2–S5)
* *(2.2), (2.3).* Recomputed: jumps, limits ∓iπm/s, sin²a − sin²b = sin(a−b)sin(a+b). Q⁰/m is bounded below uniformly also as l → 0.
* *Lemma S1.* G = fT is entire: at an end point G is bounded in the mean, so a pole is excluded. G is bounded in the strip |Im z| ≤ 1 by the maximum principle on the rectangles |Re z − n| ≤ 1/2. A vanishes on ℤ, has type π and the additional decay 1/(1+|Im z|); so A = 0. The transform of u is positive on [−π,π] because l < 1/2. Correct.
* *One segment, (3.1)–(3.4).* (3.1) follows at once by moving the contour to infinity (ρ_jCμ → m). Correct.
* *Lemma S2.* The compactness argument is right. (Numerical value of the constant for chains of 40 to 300 segments: between 1.3 and 2.1 for l/s from 0.3 to 0.48, independent of the length of the chain; `lemma_S2_constant.py`.) The maximum is not attained at a small segment, since (3.4) gives C kap there. l_j/s stays away from 0. For fixed n the neighbour j+n has l_{j+n} ≥ c/2, so it is regular, and its lengths converge to the **same** l by the grading. ‖h_0‖ = 1 survives, because the functions Q converge uniformly. The tails are C/L + C/N. All constants depend on τ and Λ only.
* *Lemma S3.* Injectivity of P ↦ masses is Lemma S2 with r = 0. Correct.
* *S4.* The order of the choices is ε, τ, (Γ,K,M), N, R, s. (G1) and (G2) hold almost everywhere on K for fixed N and small s. In (C3)(3) the set of integration differs from {|w−x| > Ns} only in an annulus of width 8s, which has mass C|m_j| by (G1); replacing z by x costs C M/N. This is where C(ν) = 0 is used, at one point of the cell. Correct.
* *S5, the arcs g_j.* ∂_y Im I ≥ c and |Im I′| ≤ C(|y|+κ_1) give the function y(t) with |y| ≤ Cκ_1 min(t,π−t), |y′| ≤ Cκ_1. **I(π) = π because the mass is real and prescribed**: this is the reason why the trajectory hits the other end point. On g_j the measure is m_j dI/π with dI > 0. Correct. The arcs are analytic up to their end points, because I is odd in w.
* *The motion.* The sets N_j are disjoint, u_j vanishes at the end points; so Ψ − id has the Lipschitz constant C(κ+κ_1). Ψ preserves the projection to the line of s_j, and so the total variation can be compared there. Correct.
* *Theorem 6.* The cut may be changed from s_j to the subarc G_j even if the two arcs cross infinitely often: the new function is P/ρ̃ with the same polynomial P.

### 5.3 The motion cannot be avoided (auditor; checked by nobody else)

> **Proposition M.** There is a positive solution ω without atoms, a probability measure with compact support, such that ω(A) = 0 for every C² arc A.

A positive elementary solution ν′ lives on finitely many analytic arcs. So ‖ω − ν′‖ = 1 + ‖ν′‖ for all of them, and Theorem 5 is false without the motions. The same example shows that the C¹ arcs in Theorem 1 cannot be replaced by C² arcs.

*Notation.* arcsin is the principal branch, a bijection of ℂ∖((−∞,−1]∪[1,∞)) onto {|Re| < π/2}. For 0 < δ ≤ 1/10 let c = 1 − δe^{iπ/4} and Φ_c(u) = πr + arcsin(c sin(u−πr)) for |Re u − πr| < π/2, r ∈ ℤ. C denotes absolute constants.
(a) |Φ_c(u) − u| ≤ C√δ·dist(u,πℤ) for real u; |Φ_c′| ≤ C if |Im u| ≤ √δ/C. (Hölder continuity of arcsin with the exponent 1/2; |1 − c²sin²u| ≥ (δ + cos²u)/C.)
(b) If u is real, dist(u,π/2+πℤ) ≥ b and δ ≤ b²/C, then |Φ_c(u) − u| ≤ Cδ/b and |Φ_c′(u) − 1| ≤ Cδ/b².
(c) Φ_c(u) = u − δe^{iπ/4}tan u + O(δ²) on compact subsets of (−π/2,π/2).
(d) sin²Φ_c(u) = c²sin²u; so p_c(2cos Φ_c(u)) = 2cos 2u for p_c(z) = 2 + (z²−4)/c².

*The approximating solutions.* For δ_j ∈ (0,1/10), k_j ∈ ℕ let c_j = 1 − δ_je^{iπ/4}, N_1 = k_1, N_{j+1} = 2N_jk_{j+1}, S_j(t) = Φ_{c_j}(N_jt)/N_j, and x_n = 2cos∘S_1∘…∘S_n on (0,π) without the *gap points* (N_jt ∈ π/2+πℤ for some j ≤ n). S_j fixes the points of (π/N_j)ℤ, and these include the gap points of all coarser levels i < j. If √δ_j ≤ (4C)^{−j−2} and k_{j+1} ≥ C²/√δ_j, then (a) gives by induction, from the inside to the outside,
 |S_i∘…∘S_n(t) − t| ≤ (1/10) dist(t,(π/N_i)ℤ), i ≤ n.
So the arguments never leave the strips that belong to t. Hence x_n is injective, it extends holomorphically to a neighbourhood of every t that is not a gap point, and x_n′ ≠ 0. Let T_k be the Chebyshev polynomial, T_k(2cos α) = 2cos kα, P_0(z) = z, P_j = p_{c_j}∘T_{k_j}∘P_{j−1}. Then deg P_n = 2N_n, and P_n(x_n(t)) = 2cos(2N_nt) by (d). Let ω_n be the image of dt/π, 0 < t < π, under x_n. For 0 < t < π/(2N_n) the 2N_n points x_n(t′), t′ ≡ ±t mod π/N_n, are different roots of P_n = 2cos 2N_nt, hence all roots. Therefore
 Cω_n(z) = (1/π)∫_0^{π/(2N_n)} P_n′(z)dt/(P_n(z) − 2cos 2N_nt) = P_n′(z)/(2N_n(P_n(z)²−4)^{1/2}).
(Cω_n)² is rational. By (T2) the boundary values of Cω_n from the two sides are different and have the same square, so their mean is 0: ω_n is a positive solution on finitely many analytic arcs.

*The choice of δ_n and k_n.* Let K_n be the set of all t ∈ [2^{−n},π−2^{−n}] with dist(N_jt,π/2+πℤ) ≥ 2^{−n} for j ≤ n, D_n = {t: dist(N_nt,π/2+πℤ) ≥ 2^{−n}}, and Θ_J = K_J ∩ ⋂_{j>J}D_j. Then Θ_J ⊂ K_n for n ≥ J, and |[0,π]∖Θ_J| ≤ (2J+4)2^{−J}. On the compact set K_n we have λ_n|t−t′| ≤ |x_n(t)−x_n(t′)| ≤ Λ_n|t−t′| with λ_n > 0; we take λ_n non-increasing. Let the stage n−1 be given. By (b) S_n − id is on D_n bounded by Cδ_n2^n/N_n and Lipschitz with the constant Cδ_n4^n (for different components of D_n use |t−t′| ≥ 2^{1−n}/N_n). As x_{n−1} is holomorphic near K_{n−1}, we can choose first δ_n so small that x_n − x_{n−1} is on K_{n−1}∩D_n
 (M1) Lipschitz with the constant 2^{−n}λ_{n−1} and bounded by 4^{−n}δ_{n−1}λ_{n−1}/N_{n−1},
and then k_n so large that N_nδ_n ≥ 2^n and
 (M2) x_{n−1}(u) − x_{n−1}(v) = x_{n−1}′(t_0)(u−v)(1 + O(2^{−n}δ_n)) if t_0 ∈ K_{n−1} and |u−t_0|, |v−t_0| ≤ 10/N_n.

*The limit.* On each Θ_J the maps x_n converge uniformly to a map x_∞, and by (M1) |(x_∞−x_n)(t) − (x_∞−x_n)(t′)| ≤ 2^{−n}λ_n|t−t′| ≤ 2^{−n}|x_n(t)−x_n(t′)| for n ≥ J. So x_∞ is injective on ⋃Θ_J, and x_n(t) ↦ x_∞(t), t ∈ Θ_n, extends to a motion Ψ_n of size 2^{1−n} (extend the Lipschitz function x_∞−x_n and truncate it). Let ω be the image of dt/π under x_∞. As Ψ_n∘x_n = x_∞ on Θ_n, ‖(Ψ_n)_*ω_n − ω‖ ≤ (2/π)|[0,π]∖Θ_n| → 0. ω has no atoms. By the "if" part of Theorem 5 ω is a solution.

*C² arcs.* Suppose ω(A) > 0 for a C² arc A. Then there are J and B ⊂ Θ_J with |B| > 0 and x_∞(B) ⊂ A. Let t_0 be a point of density of B. For large n there are r ∈ ℤ and t_i = (πr+u_i)/N_n ∈ B with |t_i−t_0| ≤ 10/N_n and (u_1,u_2,u_3) as close as we like to (0,1/2,1). Let y_i = x_∞(t_i). By (M1), (M2) and (c)
 (y_3−y_1)/(y_2−y_1) = (Φ(u_3)−Φ(u_1))/(Φ(u_2)−Φ(u_1))·(1+O(2^{−n}δ_n)), Φ = Φ_{c_n},
and the imaginary part is −2δ_n sin(π/4)(tan 1 − 2tan(1/2) + o(1)), in modulus at least δ_n/2. On the other hand, y_1, y_2, y_3 lie on A, where the Menger curvature of triples is bounded. So the imaginary part is at most C_A|y_3−y_1||y_3−y_2|/|y_2−y_1| ≤ C′/N_n, with C′ independent of n. This contradicts N_nδ_n ≥ 2^n. ∎

*Numerical test* (`nonanalytic_solution.py`): the formula for Cω_n to 5·10⁻¹⁶; principal values 0 up to the error of the quadrature; imaginary part −0.02005 (predicted −0.01972) and −0.00978 (predicted −0.00986) for well separated scales.

### 5.4 Atoms (auditor; checked by nobody else)
Theorem 5 excludes atoms, but positive solutions with atoms exist (example in `paper/pv-cauchy-structure`, remark on solutions with atoms), and the source does not exclude them. The method covers them:

> **Remark A.** Let ν ≥ 0 be finite. ν is a solution if and only if C(ν)(z) = 0 at every atom z of ν, and for every d > 0 there are a positive elementary solution ν′ (E2) and a motion Ψ of size d with ‖Ψ_*ν′ − ν‖ < d.

*"If"*: S1 off the atoms; the atomic part has density 0 at almost every point of the curves. *"Only if", changes in S4 and S5.* Let z_1,…,z_J be the atoms that carry all atomic mass up to ε. The order of the choices is N, ε_3, R, r_0, ϱ < r_0/10, s. Let r_0 be smaller than half the distance of the z_j from Γ and from each other, and so small that the mass in the punctured discs B(z_j,r_0)∖{z_j}, which we drop, changes the field on K by at most 1/(16MN) and the field at the other atoms by at most ε_3, and that |C_{r_0}(ν)(z_j)| ≤ ε_3. Keep the point charges m_jδ_{z_j}. Their field P is added to ext_j; it is part of the integral in (G2), and l_k|P| ≤ C kap|m_k| for small cells at a distance of at least s from the z_j. Add near each z_j three small segments at z_j + ϱe^{2πi q/3}, q = 0,1,2, with masses a_{jq} ∈ [a_0/2,2a_0] and a fixed length ≤ kap·s·a_0/(2V). Lemma S2 does not change, and Lemma S3 holds with rational functions that have the given residues m_j at z_j. The numbers F_j = C(μ)(z_j) are affine functions of the a_{jq}: F_j = −ϱ^{−1}Σ_q a_{jq}e^{−2πi q/3} + O(ε_3) + O(a_0) + O(s/r_0²), where the constant in O(a_0) depends on z_1,…,z_J. With a_0 = ϱ√ε_3 the first sum covers a disc of radius c√ε_3 about 0. So for small ε_3, then small ϱ and small s there are masses in the given intervals with F_j = 0 for all j. The added mass 3Ja_0 is small, all masses are positive, and the arcs g_k do not meet the z_j. The rest is unchanged.

## 6. Required fixes (none touches a proof)

* **F1 (credit, Theorem 3(b)).** The correspondence between the measures and the pairs (m,H), "every upper semicontinuous H occurs, and ν is determined by it", is known: Eremenko and Yuditskii, *Comb functions*, Section 5, Theorem 5 (regions y > h(x), a < x < b, h upper semicontinuous, against functions with positive real part). For measures with compact support it is stated in the paper of 2008 itself. New is the criterion (T). The report quotes only their Theorem 4.
* **F2 (the class in the source).** In Jaye–Nazarov "measure" means a **non-negative** measure (arXiv version, Section 2: "By a measure, we shall always mean a non-negative locally finite Borel measure"; signed measures "shall always be explicitly identified as such"). So the sentence of the source is, literally, about finite *positive* measures, atoms included. The sentence on p. 290 of the paper of 2008 is about *complex* measures without atoms. The header and Section 8 of `constructor_A.md` mention only the second class. Both must be named; this makes Theorem 5 a main result.
* **F3 (wording, Theorem 3(a)).** E and F are not free: (iii) excludes a singular part, it is not automatic (Section 3.1), and no criterion for it in terms of E, F is known. Write "two sets E, F subject to (i) and (iii)".
* **F4 (credit, Theorem 4 and the line).** (a) s = e^{b/2} is the canonical function of the homogeneous Riemann–Hilbert problem f_+ = −f_− on E, f_+ = f_− elsewhere, and division by it is the classical method (Muskhelishvili, Gakhov; for measurable coefficients and Smirnov classes Danilyuk, *Nonregular boundary value problems in the plane*, Nauka 1975). (b) For bounded E ⊂ ℝ the solutions with density in L^p, 1 < p < 2, are the null space of the finite Hilbert transform on E: it has dimension m for m intervals (H. Widom, Trans. Amer. Math. Soc. 97 (1960), 131–160) and infinite dimension for every other bounded E of positive length (K. Clancey, *On finite Hilbert transforms*, Trans. Amer. Math. Soc. 212 (1975), 347–354). So that every such E carries complex solutions is known since 1975; the sheet (item (4), "Novelty and credit") must say this. (c) Aleksandrov (Math. USSR-Sb. 35 (1979), 301–316): for p < 1 the closure in L^p[−1,1] of the span of the functions 1/(x−a) consists of the functions with equal boundary values from both sides. This is the oldest result of the form of Theorem 1.
* **F5 (question of 2008).** Say that the class of the source is "compact support", that is, H bounded above, and that the additional condition H ≥ q in the source is a restriction (Section 3.4).
* **F6 (supplement, S5).** "As dz/ρ_j = ±i dw (one sign in the whole strip |y|<c)" is wrong as it stands: ρ_j has opposite signs for y > 0 and y < 0, the two sides of s_j. Correct is dz/ρ_j = −i dw for y > 0 and dz/ρ_j = i dw for y < 0. Write: "so the analytic continuation of Cμ dz across s_j is, up to a constant sign, iQ_jdw in the whole strip." This is what the proof uses.
* **F7 (tools).** (T1), (T2) are stated for finite unions of C¹ arcs, but Section 7 uses them on an unbounded Lipschitz graph; add "and on Lipschitz graphs". For the kernels D_n quote also Coifman, David and Meyer (Adv. Math. 48 (1983), 144–148), where F depends on several variables.
* **F8 (supplement, "Why a motion").** Replace "I do not know whether the motion can be avoided" by Proposition M, if the second check confirms it.

**Earlier results that I looked for.**
* *Comb domains.* In the work of Marchenko and Ostrovskii on Hill's equation and in the later work on almost periodic operators the domain is a half-plane or half-strip with slits, H = 0 almost everywhere, and the measure is reflectionless by construction. Eremenko and Yuditskii, Theorem 4: for Green functions absolute continuity ⟺ finite sector condition; nothing about principal values. This agrees with (T): if H ≥ 0 and H(v) = 0, then D⁺H(v) ≥ 0 ≥ D₋H(v), so by Section 3.3 the sector condition alone gives D⁺H = 0 almost everywhere, and an absolutely continuous harmonic measure is a solution. This is Theorem 5.4 of the paper of 2008 (quote the published version; in the arXiv version the hypothesis of absolute continuity is missing in the statement). I found no criterion for general H.
* *Riemann–Hilbert problems, Smirnov classes, finite Hilbert transform:* see F4. In these works p > 1 or p < 1, and there is one curve; countable unions of curves and densities in L¹ do not occur.
* *Approximation.* Poltoratski and Remling 2011, Theorem 1.1 (line, weak topology), and Aleksandrov 1979 (one interval, p < 1) are the closest. For the plane I found nothing.
* *Critical measures.* Martínez-Finkelshtein and Rakhmanov 2011 and the literature on S-curves treat finite sets of poles; no density theorem.

## 7. Status

**What the sources ask.** (A) Jaye–Nazarov: "The full characterization of them is still unknown", for finite positive measures on ℂ (F2). (B) Melnikov–Poltoratski–Volberg, p. 290: "A full description of this class … remains an open problem", for complex measures without atoms. (C) The same paper, p. 306: which comb-like domains correspond to reflectionless positive measures on the line?

**Would a specialist accept the results as a full characterization?**

| Class | Results | Answer |
|---|---|---|
| positive measures on a line | formula (Theorem 3(a)), geometric criterion (Theorem 3(b)), approximation (c) | **yes, without reservation**; question (C) is answered |
| complex measures in the plane | structure theorem; no jump of (Cν)²; Theorem 1, Corollary 2; Theorem 4 on one curve | **yes, in the sense of a closure theorem** |
| positive measures in the plane | the same, and Theorem 5 (with atoms: Remark A) | **yes, in the same sense**; before the supplement I would have said no |

**Arguments for "solved".**
1. Theorems 1 and 5 are equivalences for the classes of (A) and (B), without any further hypothesis on the measure. The other side is an explicit family with finitely many parameters. (For positive measures with atoms: Theorem 1(b), with complex approximating measures; with positive ones Remark A, one check.)
2. The literature contains one proposal for the characterization in the positive case: Conjecture 5.13 of Martínez-Finkelshtein and Rakhmanov (positive solutions of finite energy are critical measures). It is false. Theorem 5 is the corrected statement: they are the limits of critical measures with finite sets, and the notion of limit is the right one, since norm limits are too few (Proposition M) and weak limits are too many.
3. All definite questions on this class that I found in the literature are answered: must a solution be atomic, and which sets force ν = 0 (Tolsa 2006, Problem 4); can the dimension exceed one (paper of 2008, p. 291); the comb-like domains (p. 306); Conjecture 5.13 and its weaker form.
4. A parametrization cannot be expected in general: the carrier is an arbitrary subset of countably many curves. Where function theory exists (line, one Lipschitz graph) there is one.

**Arguments for "partial".**
1. A closure theorem is an approximation theorem. The elementary solutions satisfy the same equation; the theorem gives no parameters and no test that is easier than the equation. Poltoratski, one of the authors of (B), and Remling call their analogous theorem for Jacobi matrices an "approximation result". In the same paper they write that about the dynamics on the set of all reflectionless matrices with a given spectrum "very little is known at present" beyond homogeneous sets. So for them such a theorem does not finish the subject.
2. Which rectifiable sets carry positive solutions is open, and there is no geometric criterion even for smooth arcs. Known: subsets of lines do, subsets of boundaries of convex sets that are not on a line do not, preimages of subsets of a line under polynomials do, and there are examples that meet every C² arc in length zero.
3. In Theorem 5 the approximating measures live on other sets than ν, and this cannot be avoided.

**Recommendation: SOLVED, with the sense in the same line** ("characterized as the closure of explicit algebraic solutions; explicit on a line"), after the blind reconstruction confirms Theorems 1, 3(b) and 5. My reason is argument 1 together with argument 3: the question is open-ended, but nothing that the sources ask is left without a complete answer. Argument 2 for "partial" concerns a natural further question which is not in the sources; it must be named as open. I am not certain: about two specialists out of three would agree, I think. If the index cannot carry the qualification, or if Theorem 5 is not confirmed, my vote is PARTIAL. With Theorems 1, 3, 4 alone I would vote PARTIAL, because of F2.

## 8. Accepted wording for the sheet

*Head line:*
```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- solved in the following sense: the solutions are characterized as limits of explicit algebraic ones. A complex measure without atoms is a solution if and only if it is a limit, in total variation, of solutions $\nu'$ on finitely many disjoint $C^1$ arcs with end points $a_i,b_i$ and $\mathcal C\nu'=P\prod_i((z-a_i)(z-b_i))^{-1/2}$, $P$ a polynomial. A positive measure without atoms is a solution if and only if it is a limit of positive solutions of this kind, in total variation after small Lipschitz motions of the plane. On a line there is a formula for all positive solutions and a geometric criterion for the comb-like domains that belong to them; this answers the question of \cite[p.~306]{MPoV08}. These are approximation theorems; a parametrization is known only on a line and on a Lipschitz graph. Open: which rectifiable sets carry positive solutions. See the section \emph{Our progress} below.
```
*Items (6), (7)(a), (8), (9)* of the two proposed texts are acceptable with these changes. (6): for atoms write "rational functions $R$ with simple poles off the arcs, $R\prod_i(\dots)^{-1/2}=O(1/z)$ at infinity and with constant term $0$ at each pole". (7)(a): after "$\int g=m$" add "(this excludes a singular part; it does not follow from the other conditions)". (8): add "The division by $e^{b/2}$ is the classical method for Riemann--Hilbert problems." (9): "without atoms" stays. After a second check of Proposition M add: "The motions cannot be omitted: there is a positive solution without atoms that gives measure $0$ to every $C^2$ arc, while the measures $\nu_n$ live on analytic arcs."
*Item (7)(b):*
```latex
(b) Let $\nu\ge0$ be a finite measure on $\R$ of mass $m>0$ and $\Phi=\int^z\mathcal C\nu$. The function $\Phi$ maps the upper half-plane conformally onto a domain $\{u+iv:0<v<\pi m,\ u>H(v)\}$ with an upper semicontinuous function $H$, and every such domain occurs (see \cite[Theorem~5]{EY12}); $H$ is bounded above if and only if $\nu$ has compact support. The measure $\nu$ is a solution without atoms if and only if for almost every $v$
\[H(v)>-\infty\qquad\text{and}\qquad\limsup_{v'\to v}\frac{H(v')-H(v)}{|v'-v|}\le0 ,\]
that is, if at the end point of almost every horizontal ray the domain has a vertical inner tangent. This answers the question of \cite[Section~5, p.~306]{MPoV08}, which comb-like domains correspond to reflectionless measures; for rectifiable domains the answer was given there.
```
*After a second check of Section 3.3 one may add:* "If $\nu=g\,dx$, then $C(\nu)(x(v))=-\pi g(x(v))\,D^+H(v)$ for almost every $v$, where $x(v)$ is the point with $\nu((x(v),\infty))=v/\pi$."

*What remains:* "Which rectifiable sets carry positive solutions? By (4) and (9) all subsets of positive length of a line do, and also their preimages under polynomials; subsets of the boundary of a convex set do only if they lie on a line."

*Index:* `result: solved`, `progress: full` only if the qualification stands in `our_status` and in the short title ("characterized as limits of explicit algebraic solutions; explicit on a line"); otherwise `partial`.

*Sentences that become outdated:* `paper/pv-cauchy-structure/main.tex`, "Open questions": "We do not have a description of the weights g …" (now Corollary 2 and Theorem 4); its credit for subsets of a line needs Widom and Clancey (F4). A note is enough.

## 9. Sources and limits of this audit
*Opened:* the paper of 2008 in the published version (pp. 289–291, 304–311) and in the arXiv version; Jaye–Nazarov, arXiv:1409.8556 (Sections 1, 2); Eremenko–Yuditskii, arXiv:1109.1464 (Sections 4, 5); Poltoratski–Remling, arXiv:1005.2149 (Introduction); Li, arXiv:2609.27133 (Introduction, Section 2). *Only abstracts or excerpts:* Mattila–Melnikov, Clancey, Widom, Aleksandrov, Coifman–David–Meyer, Nazarov–Volberg–Yuditskii, Danilyuk (library record). Statements of Theorems 1 and 3 also read: Nazarov–Treil–Volberg, arXiv:math/9711210. *From memory or from quotations in other papers:* the sector theorem of McMillan, the theorem of Denjoy, Young and Saks.
*Searches:* works that cite the paper of 2008 and *Comb functions* (Semantic Scholar); web searches on comb domains and reflectionless measures, Riemann–Hilbert problems in Smirnov classes, finite Hilbert transforms, limits of critical measures. No earlier statement of Theorems 1, 3(b) (T), 5, 6 or Corollary 2 was found. No text from the older public copy of this repository appeared.
*Numerical evidence* (no proof uses it): `curved_arcs.py`, `dini_check.py`, `positive_chain.py`, `lemma_S2_constant.py`, `nonanalytic_solution.py`, with outputs. `positive_chain.py` repeats the construction of S3–S5 with my own discretization for a positive solution on two arcs of a hyperbola: from 80 to 480 segments max|arg Q_j/m_j| decreases from 0.0039 to 0.0007, Re Q_j/m_j ≥ 0.52 everywhere, and |Q_j/Q_j⁰ − 1| on the core decreases like 1/N.
*Times (PT):* start 07:39; Theorems 1, 3, 4 read 07:40–07:58; supplement first reading 08:00–08:08; first version 08:08; own proofs, literature, tests and second reading of S1–S5 08:09–08:21.
