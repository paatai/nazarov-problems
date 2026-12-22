Curated by Paata Ivanisvili

# Hostile audit A: measures whose principal-value Cauchy transform vanishes almost everywhere on the measure (N054, third target)

**Objects:** `constructor_A.md`, md5 ee91454daf0ba98d5265ca7f1de45c26 (Theorems 1, 3, 4, Corollary 2) and `supplement_A.md`, md5 0289f7f866f57a5403bc4d1391465b81 (Theorems 5, 6). Audit started 22 December 2026, 07:39 PT; the supplement from 08:00 PT. **FIRST VERSION, 08:08 PT.** No `blind_*` file of the folder was opened. The previous target (`pv-cauchy-measures-2`) is used as verified; I know it from my own reconstruction. My programs: `code_audit_A/`.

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

I found no gap. All required fixes concern credit and wording (Section 6). Two results of mine are added: a second proof of Theorem 3(b) with a formula for C(ν) (Section 3.3), and an example which shows that the motion in Theorem 5 cannot be avoided (Section 5.3). The second one has been checked by nobody else.

**Status, my recommendation:** see Section 7.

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
* *Weak type for all complex measures on ℂ*, for the maximal operator: Nazarov, Treil and Volberg 1998, applied to D_n/d_n. The kernel is defined and has the standard estimates on ℂ×ℂ; this is needed and true.
* *Principal values.* The two truncations differ in an annulus of relative width c d_n. Here n is fixed and r → 0, so only the density |g_n(x)| of the rectifiable measure μ_n enters. The error c d_n|g_n(x)| tends to 0 because g_n(x) → g(x). Correct.

### 5.2 "Only if" (S2–S5)
* *(2.2), (2.3).* Recomputed: jumps, limits ∓iπm/s, sin²a − sin²b = sin(a−b)sin(a+b). Q⁰/m is bounded below uniformly also as l → 0.
* *Lemma S1.* G = fT is entire: at an end point G is bounded in the mean, so a pole is excluded. G is bounded in the strip |Im z| ≤ 1 by the maximum principle on the rectangles |Re z − n| ≤ 1/2. A vanishes on ℤ, has type π and the additional decay 1/(1+|Im z|); so A = 0. The transform of u is positive on [−π,π] because l < 1/2. Correct.
* *One segment, (3.1)–(3.4).* (3.1) follows at once by moving the contour to infinity (ρ_jCμ → m). Correct.
* *Lemma S2.* The compactness argument is right. The maximum is not attained at a small segment, since (3.4) gives C kap there. l_j/s stays away from 0. For fixed n the neighbour j+n has l_{j+n} ≥ c/2, so it is regular, and its lengths converge to the **same** l by the grading. ‖h_0‖ = 1 survives, because the functions Q converge uniformly. The tails are C/L + C/N. All constants depend on τ and Λ only.
* *Lemma S3.* Injectivity of P ↦ masses is Lemma S2 with r = 0. Correct.
* *S4.* The order of the choices is ε, τ, (Γ,K,M), N, R, s. (G1) and (G2) hold almost everywhere on K for fixed N and small s. In (C3)(3) the set of integration differs from {|w−x| > Ns} only in an annulus of width 8s, which has mass C|m_j| by (G1); replacing z by x costs C M/N. This is where C(ν) = 0 is used, at one point of the cell. Correct.
* *S5, the arcs g_j.* ∂_y Im I ≥ c and |Im I′| ≤ C(|y|+κ_1) give the function y(t) with |y| ≤ Cκ_1 min(t,π−t), |y′| ≤ Cκ_1. **I(π) = π because the mass is real and prescribed**: this is the reason why the trajectory hits the other end point. On g_j the measure is m_j dI/π with dI > 0. Correct. The arcs are analytic up to their end points, because I is odd in w.
* *The motion.* The sets N_j are disjoint, u_j vanishes at the end points; so Ψ − id has the Lipschitz constant C(κ+κ_1). Ψ preserves the projection to the line of s_j, and so the total variation can be compared there. Correct.
* *Theorem 6.* The cut may be changed from s_j to the subarc G_j even if the two arcs cross infinitely often: the new function is P/ρ̃ with the same polynomial P.

### 5.3 Why a motion is needed (auditor; one check only)
The constructor does not know whether the motion can be avoided. It cannot:

> **Proposition.** There is a positive solution ω without atoms (a probability measure with compact support) such that ω(A) = 0 for every C² arc A. So ‖ω − ν′‖ = 1 + ‖ν′‖ for every positive elementary solution ν′, because ν′ lives on analytic arcs.

*(Proof in the final version of this report.)*

## 6. Required fixes
(in the final version)

## 7. Status
(in the final version)
