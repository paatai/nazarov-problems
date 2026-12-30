Curated by Paata Ivanisvili

# N162: Lebesgue constants of Leja sequences in the plane: polynomial growth on convex polygons, polygonal arcs and piecewise smooth curves with convex corners; the bound exp(C log⁸ n) for all uniformly perfect sets

Problem N162 (Lebesgue constants of Leja points in the complex plane; source: V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), 105699, arXiv:2111.04607, quoted as [AN]). Constructor A. Started 07:57 PT, Tuesday 29 December 2026. (Times of the versions at the end of the file.)

**STATUS: PARTIAL for the main question; the "first case" (boundary of a square) is PROVED.** All proofs are the constructor's and not yet audited.
(A) *Polynomial growth* (Theorems 1, 1′, 3, 6): for every compact K whose outer boundary is a finite disjoint union of boundaries of convex polygons and of polygonal Jordan arcs, and more generally of piecewise C^{1,1} Jordan curves with convex corners and piecewise C^{1,1} arcs without cusps, every Leja sequence (and every τ-Leja sequence with nodes on the outer boundary; in the case of polygons and polygonal arcs every τ-Leja sequence, Theorem 1′) satisfies Λ_n ≤ Cn^C and |w_n′(x_k)| ≥ C^{-1}n^{-C}‖w_n‖_K for all k < n. This contains the boundary of a square and all bent segments [e^{iβ},0]∪[0,1], 0 < β < π; before, only exp(C log^C n) was known there. The same holds if the outer boundary is any uniformly perfect subset of such curves (Theorem 6), e.g. a Cantor set on the sides of a square.
(B) *Every uniformly perfect K* (Theorem 4, Corollary 5): |w_n′(x_k)| ≥ ‖w_n‖_K exp(−C log⁸n) and Λ_n ≤ exp(C log⁸n) for every τ-Leja sequence, 0 < τ ≤ 1. Before, exp(C√n log n) was the best bound for general uniformly perfect K. There is also an explicit version for every regular compact K, with a constant that depends only on τ.
Not claimed: polynomial growth for general uniformly perfect K; for closed polygons with a re-entrant corner (interior angle > π); at branch points; an explicit exponent.

---

## 0. Claims

**Definitions.** K ⊂ ℂ is compact, Ω the unbounded component of ℂ∖K, Γ = ∂Ω the outer boundary. w_m(z) = ∏_{j<m}(z−x_j), w_0 = 1. (x_j)_{j≥0} ⊂ K is τ-Leja (0 < τ ≤ 1) if |w_j(x_j)| ≥ τ‖w_j‖_K for all j ≥ 1; x_0 ∈ K is arbitrary; τ = 1 is a Leja sequence. Λ_n is the Lebesgue constant of interpolation at x_0,…,x_{n−1} on C(K).

**Class (P).** Γ is the union of finitely many pairwise disjoint sets Γ_1,…,Γ_N, and each Γ_i is either the boundary of a convex polygon (with interior points) or a polygonal Jordan arc (a simple, non-closed arc that consists of finitely many segments).

> **Theorem 1.** Let K satisfy (P), 0 < τ ≤ 1. There is a constant C, depending only on K and τ, such that for every τ-Leja sequence of K with x_j ∈ Γ for all j ≥ 1 and for all n ≥ 2:
> 1. |w_n(z)| ≥ C^{-1}(n^{-1}·min(1,dist(z,{x_0,…,x_{n−1}})))^{C}‖w_n‖_K for all z ∈ Γ;
> 2. |w_n′(x_k)| ≥ C^{-1}n^{-C}‖w_n‖_K for 0 ≤ k < n;
> 3. Λ_n ≤ Cn^C and ‖w_n‖_K ≤ Cn^C cap(K)^n.
>
> For τ = 1 the condition x_j ∈ Γ (j ≥ 1) holds automatically.
>
> **Theorem 1′** (Section 7′). For K with (P) the same is true for every τ-Leja sequence of K; nodes inside the polygons are allowed.

> **Corollary 2.** Leja sequences with any starting point have Λ_n ≤ Cn^C on: the boundary of a square and the closed square; every convex polygon and its boundary; every bent segment [e^{iβ},0]∪[0,1], 0 < β < π; every simple polygonal arc; every finite disjoint union of such sets (for closed polygonal regions: outside each other).

> **Theorem 3** (Section 8). Theorem 1 holds for all K whose outer boundary is a finite disjoint union of piecewise C^{1,1} Jordan curves with convex corners and piecewise C^{1,1} Jordan arcs without cusps (for arcs the corners may have any angle in (0,π)).

> **Theorem 6** (Section 8′). Let Γ be a finite disjoint union of piecewise C^{1,1} Jordan curves and arcs without cusps, and let K be a compact set whose outer boundary F is a uniformly perfect subset of Γ. Suppose that every closed curve Γ_i ⊂ F has only convex corners. Then |w_n′(x_k)| ≥ C^{-1}n^{-C}‖w_n‖_K (k < n), Λ_n ≤ Cn^C and ‖w_n‖_K ≤ Cn^C cap(K)^n for n ≥ 2 and every τ-Leja sequence of K with x_j ∈ F for j ≥ 1 (automatic for τ = 1); C depends only on K, Γ, τ. (Theorems 1 and 3 are the case F = Γ.)

> **Theorem 4** (Section 9). There is C = C(τ) such that for every regular compact K with diam K = 1, every τ-Leja sequence of K (0 < τ ≤ 1, nodes anywhere in K), every n ≥ 2 and every 0 < d ≤ 1 with nG(d) ≤ 1, G(d) = max{g(z): dist(z,K) ≤ 2d}: with l = log(en/d),
>  |w_n′(x_k)| ≥ e^{−Cl⁸}‖w_n‖_K (k < n), Λ_n ≤ e^{Cl⁸}.
> **Corollary 5.** If the outer boundary of K is uniformly perfect, then Λ_n ≤ exp(C log⁸n) and |w_n′(x_k)| ≥ ‖w_n‖_K exp(−C log⁸n) for n ≥ 3, k < n, with C depending only on K and τ.

**Claim ledger.**

| Claim | Tag |
|---|---|
| Lemmas 1, 2 (two references on a line, at a vertex) | [proved] |
| Lemma 3 (no obstruction), Lemma 4 (duality), Lemma 5 (duality on a cone) | [proved] |
| Lemmas 6, 7 (far references for side points and for vertices) | [proved] |
| Lemma 8 (descent), Propositions 9, 10 (one step), Theorem 1 | [proved] |
| Theorem 1′ (nodes inside the polygons, Section 7′) | [proved] |
| Theorem 3 (curved sides, Section 8) | [proved] |
| Theorem 6 (uniformly perfect subsets of curves, Section 8′) | [proved] |
| Theorem 4, Corollary 5 (all regular sets, all uniformly perfect sets, Section 9) | [proved] |
| Failure of Lemma 7 at re-entrant corners (Remark 10.1) | [proved] (obstruction to this method only) |
| Linear programmes for the far references on the square, test of the descent | [numerical] (`code_A/lp_scales.py`, `code_A/lp_vertex.py`, `code_A/descent_check.py`), not used |

**Main idea of (A).** As in [AN], log|w_m(y)| is compared with the values of log|w_m| at reference points; going down in the index, references are moved to nodes that come close to y. In the plane, two references near y on the side of y have a positive cost at the nodes that are seen from y under an angle between π/4 and 3π/4 with the side, and the number of these nodes is not bounded. New here: (i) a small part of the reference mass, of size ab·λ if the two references have distances a, b from y, stays on a fixed measure λ on Γ; linear duality, the minimum principle and Hopf's lemma show that λ can be chosen such that the cost of EVERY node outside the switching interval is ≤ 0; (ii) nothing has to be known about |w_m| at these far references: the depth log(‖w_m‖/|w_m|) there is at most its supremum H, and a fixed part s of the initial mass can be put at the point where |w_m| is maximal. This gives H ≤ (1−s)H + C log n.

**Main idea of (B).** As in the doubling case on the sheet, the reference points are distributed like Brownian motion from y stopped at small discs about the later nodes, and the total cost is Σ_jG_j(y), G_j the Green function of the complement of the later discs, evaluated at x_j. For the nodes x_j with 2^k ≤ m−j < 2^{k+1} the path is cut into *stages*; a stage ends when the path leaves a disc that contains about H nodes of this block, H the supremum of the depth. From every point there is a node of the following block at a distance comparable to the radius of the stage; a superharmonic function (a concave function of the logarithm of the distance to these nodes) then bounds the mean number of stages before the path meets one of their discs by C log²n, for every K. In one stage the cost is ≤ C(H+1)^{1/2}log n by the inequality ΣG_j² ≤ C log²n of the sheet. So H ≤ C(H+1)^{1/2}log⁴n.

---

## 1. Conventions

By scaling, diam K = 1 (this changes |w_n′(x_k)|/‖w_n‖_K by a constant factor and nothing else). So **all distances between points of K are ≤ 1**. A *side* is a maximal segment contained in Γ; two consecutive sides are not parallel. V is the finite set of *vertices*: corners, and end points of arcs. At a corner c with the two sides starting in the unit directions e_1, e_2 let ω_c ∈ (0,π) be the angle between e_1 and e_2. For y ∈ Γ∖V let I_y be the side that contains y and ρ(y) := the distance from y to the nearer end point of I_y.

κ := 1/5, c_κ := 0.19, C_κ := 10. ℓ := log(1/τ) ≥ 0. C, c, C_1, … are positive constants that depend only on Γ and τ. V_m := log|w_m| (V_0 = 0), M_m := max_K V_m, and for z ∈ Γ
 h_m(z) := M_m − V_m(z) ∈ [0,∞].

**Topology.** The arcs do not separate the plane and Γ ⊂ Ω̄, so the components of ℂ∖Γ are Ω and the interiors D_i of the convex polygons. Hence, *for every p ∈ Γ there is an open sector S_p ⊂ Ω with vertex p and opening θ_p ≥ π*: a half-disc if p is an interior point of a side, opening 2π−ω_c at a corner, 2π at an end point of an arc. (For a corner of a polygon this uses that the polygon is convex.) By the maximum principle |w| attains its maximum over K on Γ for every polynomial w, and if w is not constant, only on Γ. So for τ = 1, x_j ∈ Γ for j ≥ 1.

**Green function and separation.** Every Γ_i is a continuum with more than one point; so the Green function g of Ω (0 on ℂ∖Ω) satisfies g(z) ≤ C dist(z,K)^{1/2} for dist(z,K) ≤ 1 (Beurling's estimate). With the Bernstein–Walsh inequality and Cauchy's estimate this gives, for n ≥ 2 and m ≤ n (see [AN, Lemma 1]; the proof there holds in ℂ), with Δ_n := c_1τn^{-2}, 0 < c_1 ≤ 1:
 (1.1) |x_i − x_j| ≥ Δ_n for 0 ≤ i ≠ j < n; and if |w_m(ζ)| = ‖w_m‖_K, ζ ∈ Γ, 1 ≤ m ≤ n, then |ζ − x_i| ≥ Δ_n for i < m;
 (1.2) ‖w_n/(·−x_k)‖_K ≤ Cn²‖w_n‖_K for k < n.
(For (1.2): it is clear where |z−x_k| ≥ n^{-2}; in D(x_k,n^{-2}) use the maximum principle and |w_n| ≤ ‖w_n‖_Ke^{ng} ≤ C‖w_n‖_K.)

---

## 2. Two references

**Lemma 1.** Let a, b > 0, α = b/(a+b), β = a/(a+b) (so α+β = 1, αa = βb, αa²+βb² = ab), and Φ(t) := α log|t+a| + β log|t−b| − log|t| for real t ≠ 0.
(i) Φ(t) ≤ −c_κ ab/(t(t+a)) for t ≥ e^{-κ}b, and Φ(t) ≤ −c_κ ab/(|t|(|t|+b)) for t ≤ −e^{-κ}a.
(ii) Φ(t) ≤ C_κ[log(b/t) + log(min(a,b)/min(a,t))] for 0 < t < e^{-κ}b, and Φ(t) ≤ C_κ[log(a/|t|) + log(min(a,b)/min(|t|,b))] for −e^{-κ}a < t < 0. All logarithms here are ≥ 0.
(iii) α log|x+a| + β log|x−b| − log|x| ≤ ab/(2|x|²) for all x ∈ ℂ∖{0}.

*Proof.* (iii) For u ∈ ℂ, log|1−u| = ½log(1−2Re u+|u|²) ≤ −Re u + ½|u|². Apply this with u = −a/x and u = b/x and use αa = βb.
(i) By symmetry let t > 0. If t ≥ b, then log(1+u) ≤ u − u²/(2(1+u)) (u ≥ 0) and log(1−v) ≤ −v − v²/2 (0 ≤ v ≤ 1) give
 Φ(t) ≤ (αa−βb)/t − αa²/(2t(t+a)) − βb²/(2t²) ≤ −(αa²+βb²)/(2t(t+a)) = −ab/(2t(t+a)).
If e^{-κ}b ≤ t < b, then log(1+a/t) ≤ a/t and (b−t)/t ≤ e^κ−1, so Φ(t) ≤ αa/t + β log(e^κ−1) = β(b/t + log(e^κ−1)) ≤ β(e^κ + log(e^κ−1)) < −0.286β. Since t ≥ e^{-κ}b and t+a ≥ e^{-κ}(a+b), ab/(t(t+a)) ≤ e^{2κ}β, and 0.286e^{-2κ} > 0.19.
(ii) By symmetry let 0 < t < e^{-κ}b; then log(b/t) > κ, and Φ(t) ≤ α log(1+a/t) + β log(b/t). If a ≤ t, then Φ(t) ≤ log 2 + log(b/t) ≤ (1+5log 2)log(b/t). If a > t, then Φ(t) ≤ log 2 + log(a^αb^β/t) and a^αb^β ≤ αa+βb = 2ab/(a+b) ≤ 2min(a,b), so Φ(t) ≤ log 4 + log(min(a,b)/t), where t = min(a,t). If min(a,b) ≥ e^κt, then log 4 ≤ 5log 4·log(min(a,b)/t). Otherwise min(a,b) = a < e^κt (as b > e^κt), and Φ(t) ≤ log 4 + κ ≤ (5log 4+1)log(b/t). Finally 5log 4+1 < 8. ∎

**Lemma 2 (references at a vertex).** Let c ∈ V, and write x for x−c, i.e. let c = 0.
*Corner:* A, B > 0, α = B/(A+B), β = A/(A+B), ε := AB/(A+B) (= αA = βB), and Φ^c(x) := α log|x−Ae_1| + β log|x−Be_2| − log|x|. Put χ := 1+cos ω_c ∈ (0,2), c_c := min(χ/4, c_κ/2).
*End point* (one side, direction e_2): B > 0, ε := B, Φ^c(x) := log|x−Be_2| − log|x|, c_c := 1.
(i) Φ^c(te_2) ≤ −c_cε/t for t ≥ e^{-κ}B, and (corner) Φ^c(te_1) ≤ −c_cε/t for t ≥ e^{-κ}A.
(ii) Φ^c(te_2) ≤ C_κ[log(B/t)+log(min(A,B)/min(A,t))] for 0 < t < e^{-κ}B, similarly on the other side; at an end point Φ^c(te_2) ≤ log(B/t) for 0 < t < e^{-κ}B.
(iii) Φ^c(x) ≤ 2ε/|x| + (A+B)ε/(2|x|²) for all x ≠ 0 (at an end point: ≤ ε/|x| + Bε/(2|x|²)).

*Proof.* (iii) As in Lemma 1(iii), with αA+βB = 2ε and αA²+βB² = AB = (A+B)ε.
*Corner.* |te_2−Ae_1| ≤ t+A, so Φ^c(te_2) ≤ Φ(t) with the function Φ of Lemma 1 for (a,b) = (A,B); this gives (ii). For (i) let t ≥ e^{-κ}B. We have |te_2−Ae_1|² = (t+A)² − 2χtA, so Φ^c(te_2) = Φ(t) + ½α log(1−2χtA/(t+A)²) ≤ Φ(t) − χεt/(t+A)². If t ≥ A, then Φ(t) ≤ 0 and t/(t+A)² ≥ 1/(4t). If t < A, then Φ(t) ≤ −c_κAB/(t(t+A)) ≤ −c_κB/(2t) ≤ −c_κε/(2t). By symmetry the same holds on the other side.
*End point.* For t > B, log(1−B/t) ≤ −B/t. For e^{-κ}B ≤ t ≤ B, log((B−t)/t) ≤ log(e^κ−1) < −1.5 < −e^κ ≤ −B/t. For t < e^{-κ}B, |t−B| ≤ B. ∎

---

## 3. Far references exist: duality and Hopf's lemma

For a finite positive measure ξ′ with compact support, U^{ξ′}(z) := ∫log|z−x|dξ′(x); it is subharmonic on ℂ, harmonic off supp ξ′, and (1/2π)∫_0^{2π}U^{ξ′}(p+re^{iθ})dθ = U^{ξ′}(p) + ∫_0^rξ′(D̄(p,t))dt/t if U^{ξ′}(p) > −∞, because the mean of log|p+re^{iθ}−x| is log max(|p−x|,r).

**Lemma 3 (no obstruction).** Let p ∈ Γ, and let ξ′ be a finite positive measure on Γ with ξ′({p}) = 0, ∫|x−p|^{-1}dξ′(x) < ∞ and U^{ξ′}(Y) ≥ U^{ξ′}(p) for all Y ∈ Γ. Then ξ′ = 0.

*Proof.* Suppose ξ′ ≠ 0. U^{ξ′}(p) is finite, since |log|x−p|| ≤ C|x−p|^{-1}. Let u := U^{ξ′} − U^{ξ′}(p); so u(p) = 0 and u ≥ 0 on Γ.
*(a) u ≥ 0 on ℂ.* Let Y_0 ∈ Γ and Y → Y_0, and let Y′ ∈ Γ be a point of Γ nearest to Y. For x ∈ Γ, |x−Y′| ≤ |x−Y|+|Y−Y′| ≤ 2|x−Y|. So for every r > 0
 u(Y) ≥ u(Y) − u(Y′) = ∫log(|x−Y|/|x−Y′|)dξ′(x) ≥ −(log 2)ξ′(D(Y_0,r)) + ∫_{|x−Y_0|≥r}log(|x−Y|/|x−Y′|)dξ′(x),
and the last integral tends to 0. ξ′ has no atom at Y_0, because u(Y_0) ≥ 0 > −∞. Letting r → 0 we get liminf_{Y→Y_0}u(Y) ≥ 0. Moreover u → +∞ at ∞. The minimum principle in the components of ℂ∖Γ gives u ≥ 0.
*(b) Lower bound.* In Ω, u is harmonic, ≥ 0 and not constant, so u > 0. Let S ⊂ S_p be the sector with the same vertex and bisector, opening θ_p ≥ π and radius r_0 ≤ 1. The map z ↦ (z−p)^{π/θ_p} (suitable branch) maps S onto a half-disc, bisector to the inner normal at 0. A positive harmonic function U on {|ζ|<R, Im ζ>0} satisfies U(iσ) ≥ (2σ/R)U(iR/4) for 0 < σ ≤ R/4 by Harnack's inequality in the disc D(iR/4,R/4). So, if z_r is the point of the bisector with |z_r−p| = r, then u(z_r) ≥ c r^{π/θ_p} ≥ cr for small r, with c > 0.
*(c) Upper bound.* Put κ_p(t) := ∫_{D̄(p,t)}|x−p|^{-1}dξ′(x); this tends to 0 as t → 0, and ξ′(D̄(p,t)) ≤ tκ_p(t). As u is subharmonic and ≥ 0, the Poisson integral over |w−p| = 2r and the formula for the means give u(z_r) ≤ 3·(mean of u over |w−p| = 2r) = 3∫_0^{2r}ξ′(D̄(p,t))dt/t ≤ 6rκ_p(2r). With (b), c ≤ 6κ_p(2r) → 0, a contradiction. ∎

**Lemma 4 (duality).** Let p ∈ Γ, and let ψ: Γ∖{p} → ℝ be continuous such that lim_{x→p}|x−p|ψ(x) exists and is negative. Then there are a finitely supported measure λ ≥ 0 on Γ and η ∈ (0,1) such that
 ψ(x) + ∫log((|x−Y|+η)/|x−p|)dλ(Y) < 0 for all x ∈ Γ∖{p}, (3.1)
and |x−p| times the left side is bounded away from 0 on Γ∖{p}.

*Proof.* Let −b < 0 be the limit. For finitely supported λ ≥ 0 on Γ and η ∈ (0,1) let f_{λ,η}(x) be |x−p| times the left side of (3.1) for x ≠ p, and f_{λ,η}(p) := −b. Then f_{λ,η} ∈ C(Γ), and f_{λ,η} is affine in λ. We have to find (λ,η) with max f_{λ,η} < 0. Suppose there is none. For fixed η the convex set {f_{λ,η}} does not meet the open convex cone 𝒩 of the strictly negative functions in C(Γ). By the Hahn–Banach theorem there is a real measure ξ_η ≠ 0 on Γ with sup_{f∈𝒩}∫f dξ_η ≤ inf_λ∫f_{λ,η}dξ_η. Hence ξ_η ≥ 0, we may assume ξ_η(Γ) = 1, the supremum is 0, and ∫f_{λ,η}dξ_η ≥ 0 for all λ. Taking λ = 0, and λ = sδ_Y with s → ∞, we get
 ∫f_0dξ_η ≥ 0 (f_0(x) = |x−p|ψ(x), f_0(p) = −b), and ∫k_{Y,η}dξ_η ≥ 0 for all Y ∈ Γ, k_{Y,η}(x) := |x−p|log((|x−Y|+η)/|x−p|), k_{Y,η}(p) := 0.
Let ξ be a weak-* limit of ξ_η for a sequence η → 0. For fixed η′, k_{Y,η} ≤ k_{Y,η′} if η ≤ η′, so ∫k_{Y,η′}dξ ≥ 0; now let η′ ↓ 0 (monotone convergence; the functions are bounded above): ∫k_{Y,0}dξ ≥ 0. Let ξ′ be the measure |x−p|·ξ on Γ∖{p}. Then ∫|x−p|^{-1}dξ′ ≤ 1, ξ′({p}) = 0, and ∫k_{Y,0}dξ = U^{ξ′}(Y) − U^{ξ′}(p) ≥ 0 for all Y ∈ Γ. By Lemma 3, ξ′ = 0. So ξ = δ_p and ∫f_0dξ = −b < 0. But ∫f_0dξ = lim∫f_0dξ_η ≥ 0, a contradiction. ∎

**Cones.** Let e_1, e_2 be unit vectors with the angle ω ∈ (0,π), R_i := {te_i: t ≥ 0}, and let 𝒞 := R_1∪R_2 (two rays), or 𝒞 := R_2 (one ray). Let p := e_2.

**Lemma 5 (duality on a cone).** Let ψ: 𝒞∖{p} → ℝ be continuous, with a negative limit of |x−p|ψ(x) for x → p and with |x|ψ(x) → 0 for |x| → ∞. Then there are a finitely supported λ ≥ 0 on 𝒞, η ∈ (0,1) and c′ > 0 with
 ψ(x) + ∫log((|x−Y|+η)/|x−p|)dλ(Y) ≤ −c′/|x−p| for all x ∈ 𝒞∖{p}. (3.2)

*Proof.* Add to 𝒞 the end points ∞_i of the rays R_i; the result 𝒞̂ is compact. Define f_{λ,η} on 𝒞 as in Lemma 4 and f_{λ,η}(∞_i) := ∫(η−(Y−p)·e_i)dλ(Y). Since |te_i−Y| = t−Y·e_i+O(1/t), f_{λ,η} is continuous on 𝒞̂. We need (λ,η) with max f_{λ,η} < 0. If there is none, we argue as in Lemma 4 (the kernels k_{Y,η} are now extended by k_{Y,η}(∞_i) := η−(Y−p)·e_i and are again increasing in η) and get a probability measure ξ on 𝒞̂ with ∫f_0dξ ≥ 0, where f_0(∞_i) = 0, f_0(p) < 0, and, with ξ_i := ξ({∞_i}) and ξ′ := |x−p|·ξ on 𝒞∖{p},
 u(Y) − Σ_iξ_i(Y−p)·e_i ≥ 0 for all Y ∈ 𝒞, u(Y) := ∫log(|x−Y|/|x−p|)dξ′(x). (3.3)
Here ∫|x−p|^{-1}dξ′ ≤ 1. So the integral u(Y) converges for every Y ∈ ℂ (to a value in [−∞,∞)): |log(|x−Y|/|x−p|)| ≤ C_Y/|x−p| for large |x|. u is subharmonic on ℂ, harmonic off 𝒞, and u(p) = 0.
*Step 1: ξ_i = 0.* Since log(|x−Y|/|x−p|) ≤ log(1+|Y−p|/|x−p|), u(te_j) ≤ ∫log(1+(t+1)/|x−p|)dξ′(x) = o(t) for t → ∞ by dominated convergence (after division by t ≥ 1 the integrand is at most 2/|x−p|). So (3.3) gives v·e_j ≤ 0 for each ray, where v := Σξ_ie_i. Hence |v|² = Σξ_jv·e_j ≤ 0, v = 0, and all ξ_i = 0 since e_1, e_2 are linearly independent. So u ≥ 0 on 𝒞.
*Step 2: u ≥ 0 on ℂ.* For r > 0, a direction e and a point x = se_i of R_i, |re−x|² = (r−s)²+4rsz with z = sin²(½∠(e,e_i)). Write ξ′ = ξ′_1+ξ′_2 with ξ′_i on R_i. So u(re) = F_1(z_1)+F_2(z_2), z_i = sin²(½∠(e,e_i)), where F_i(z) := ½∫[log((r−s)²+4rsz) − log|x−p|²]dξ′_i(x) is nondecreasing and concave in z ∈ [0,1].
 *One ray:* u(re) = F_2(z) ≥ F_2(0) = u(re_2) ≥ 0.
 *Two rays, the sector of opening 2π−ω.* Let Z := sin²(ω/2) ∈ (0,1). Then F_1(Z)+F_2(0) = u(re_2) ≥ 0 and F_1(0)+F_2(Z) = u(re_1) ≥ 0; in particular F_i(0) > −∞. Put A_i := F_i(Z)−F_i(0) ≥ 0. Then F_1(0)+F_2(0) ≥ −min(A_1,A_2). Let e be the direction with angle ϑ ∈ [0,2π−ω] from e_2, measured away from e_1. Then z_2 = sin²(ϑ/2), z_1 = sin²((ϑ+ω)/2), so z_1+z_2 = 1−cos(ϑ+ω/2)cos(ω/2) ≥ 1−cos²(ω/2) = Z, because ϑ+ω/2 ∈ [ω/2,2π−ω/2]. If z_1 ≥ Z, then u(re) ≥ F_1(Z)+F_2(0) ≥ 0; if z_2 ≥ Z, then u(re) ≥ F_1(0)+F_2(Z) ≥ 0. Otherwise concavity gives F_i(z_i) ≥ F_i(0)+(z_i/Z)A_i, and u(re) ≥ −min(A_1,A_2)+min(A_1,A_2)(z_1+z_2)/Z ≥ 0.
 *Two rays, the sector of opening ω.* Here F_i(z_i) ≥ F_i(0) gives u(re) ≥ −A_1(r), A_1(r) = ½∫log(1+4rsZ/(r−s)²)dξ′_1(se_1). For T ≥ 1, ∫_T^{2T}log(1+4rs/(r−s)²)dr is at most Cs for s ≤ T/2, at most CT for T/2 ≤ s ≤ 4T, and at most CT²/s for s ≥ 4T. As dξ′ ≤ (s+1)dξ, the mean of A_1 over [T,2T] is at most CT[∫_{s≤T/2}(s(s+1)/T²)dξ + 5ξ(s>T/2)] = o(T). So there are T_k → ∞ with A_1(T_k) = o(T_k). By the argument in (a) of Lemma 3, liminf u ≥ 0 at all points of the two rays. The minimum principle in the part |Y| < T_k of the sector gives u(Y) ≥ −A_1(T_k)·ω_k(Y), ω_k the harmonic measure of the arc |Y| = T_k; and ω_k(Y) ≤ C(|Y|/T_k)^{π/ω} with π/ω > 1 (map the sector to a half-plane). For k → ∞ we get u(Y) ≥ 0.
*Step 3.* If u = 0 on ℂ∖𝒞, then u = 0 a.e., and ξ′ = Δu/(2π) = 0. Otherwise u > 0 in a component of ℂ∖𝒞, which contains a half-disc with centre p. Then (b) with θ_p = π and (c) of the proof of Lemma 3 apply (ξ′({p}) = 0 and ∫|x−p|^{-1}dξ′ < ∞) and give a contradiction. So ξ′ = 0, ξ = δ_p, and ∫f_0dξ < 0, a contradiction. ∎

---

## 4. Far references for vertices and for side points

Fix r_c ∈ (0,1/4] such that for every vertex c the set Γ∩D̄(c,2r_c) consists of the initial segments (of length 2r_c) of the sides at c.

**Lemma 6 (vertices).** For every c ∈ V and every ε_0 ∈ (0,1), Q ≥ 1 there are a finitely supported λ ≥ 0 on Γ and η ∈ (0,1) with
 N(x) := ∫log((|x−Y|+η)/|x−c|)dλ(Y) ≤ ε_0/|x−c| for x ∈ Γ∖{c}, and N(x) ≤ −Q for x ∈ Γ, |x−c| ≥ r_c.

*Proof.* Lemma 4 with p = c and ψ(x) = −ε_0/|x−c| for |x−c| ≤ r_c/2, ψ(x) = Q for |x−c| ≥ r_c, and ψ an affine function of |x−c| in between; so N < −ψ, and −ψ ≤ ε_0/|x−c| everywhere. ∎

**Lemma 7 (side points).** There are Λ_* ≥ 1 and η_*, c_* ∈ (0,1), depending only on Γ, with the following property. Let y ∈ Γ∖V, ρ = ρ(y). There is a finitely supported λ = λ_y ≥ 0 on Γ with |λ| := λ(Γ) ≤ Λ_*ρ^{-2} such that, with t = |x−y| and N(x) := ∫log((|x−Y|+η_*ρ)/|x−y|)dλ(Y),
 (4.1) N(x) ≤ −1/t² − c_*/(ρt) for x ∈ Γ∖I_y,
 (4.2) N(x) ≤ c_κ/(4t(t+ρ)) − c_*/(ρt) for x ∈ I_y∖{y}.

*Proof.* **(a) y close to a vertex.** Let c be the end point of I_y nearest to y, e_2 the direction of I_y at c, and, if c is a corner, e_1 the direction of the other side at c. Let 𝒞 = R_1∪R_2 (corner) or 𝒞 = R_2 (end point), p = e_2. Define ψ on 𝒞∖{p}, with T = |x−p|, by
 ψ(x) = 2/T² for x ∈ R_1∖{0}, ψ(se_2) = −(c_κ/8)/(T(T+1)) + (1−2s)^+·(2/T²+(c_κ/8)/(T(T+1))) for s ≥ 0, s ≠ 1.
ψ is continuous (at 0 both formulas give 2), T·ψ → −c_κ/8 at p and |x|ψ(x) → 0 at ∞. Lemma 5 gives λ̃, η̃, c′, which depend only on the angle at c. Let supp λ̃ ⊂ D(0,r̃), r̃ ≥ 1. Put
 C_5 := (16+16(r̃+2)|λ̃|)/r_c, ε_0 := min(1/2, c′/(16C_5)), and let (λ_c,η_c) be given by Lemma 6 for c, ε_0 and Q = 1.
For ρ < ρ_1, ρ_1 small, let λ := ρ^{-2}S_*λ̃ + C_5ρ^{-1}λ_c, S(z) := c+ρz. For ρr̃ ≤ r_c this is a measure on Γ, and |λ| ≤ ρ^{-2}(|λ̃|+C_5|λ_c|). Let η_* ≤ min(η̃,η_c). Then N ≤ N_1+N_2,
 N_1(x) = ρ^{-2}∫log((|x−S(Y)|+η̃ρ)/t)dλ̃(Y), N_2(x) = C_5ρ^{-1}∫log((|x−Y|+η_c)/t)dλ_c(Y).
*Case 1: |x−c| ≤ r_c.* Then x = S(X) with X ∈ 𝒞, T = |X−p| = t/ρ, and (3.2) gives N_1(x) ≤ −ρ^{-2}ψ(X) − c′/(ρt). If t < 2ρ, then N_2(x) ≤ C_5ρ^{-1}|λ_c|log(2/t) ≤ c′/(2ρt), because C_5|λ_c|t log(2/t) ≤ c′/2 for t ≤ 2ρ_1, if ρ_1 is small. If t ≥ 2ρ, then |x−c| ≥ t−ρ ≥ t/2 and |x−c| ≤ t+ρ, so by Lemma 6
 N_2(x) ≤ C_5ρ^{-1}[ε_0/|x−c| + |λ_c|log(|x−c|/t)] ≤ (C_5/(ρt))(2ε_0+|λ_c|ρ) ≤ c′/(4ρt),
if C_5|λ_c|ρ_1 ≤ c′/8. So N(x) ≤ −ρ^{-2}ψ(X) − c′/(2ρt). For x ∉ I_y, ρ^{-2}ψ(X) = 2/t²; for x ∈ I_y, −ρ^{-2}ψ(X) ≤ c_κ/(8t(t+ρ)). This gives (4.1) and (4.2) with c_* ≤ c′/2.
*Case 2: |x−c| ≥ r_c.* Then t ≥ r_c−ρ ≥ r_c/2. As |x−S(Y)| ≤ t+ρ(1+r̃), N_1(x) ≤ ρ^{-2}|λ̃|·ρ(r̃+2)/t ≤ 2(r̃+2)|λ̃|/(ρr_c). By Lemma 6 (Q = 1), N_2(x) ≤ C_5ρ^{-1}[−1+|λ_c|ρ/t] ≤ −C_5/(2ρ), if ρ_1|λ_c| ≤ r_c/4. By the choice of C_5, N(x) ≤ −C_5/(4ρ) ≤ −4/(ρr_c). Since 1/t² ≤ 4/r_c² ≤ 2/(ρr_c) for ρ ≤ r_c/2, and c_*/(ρt) ≤ 2/(ρr_c), we get (4.1), and also (4.2).
There are finitely many vertices and sides, so (a) holds with uniform constants for all y with ρ(y) < ρ_1, for a suitable ρ_1 = ρ_1(Γ) > 0.
**(b) ρ(y) ≥ ρ_1.** Let I be a side with the end points a_1, a_2. For y in the interior of I, x ∈ Γ∖{y}, t = |x−y|, put
 ψ_y(x) := 2/t²+2/t for x ∉ I; ψ_y(x) := −(c_κ/8)/(t(t+ρ)) + (1−(2/ρ)min_i|x−a_i|)^+·(2/t²+2/t+(c_κ/8)/(t(t+ρ))) for x ∈ I, ρ = ρ(y).
The second summand vanishes for |x−y| < ρ/2. So |x−y|ψ_y(x), with the value −c_κ/(8ρ(y)) for x = y, is a continuous function of (x,y) ∈ Γ×int I. For fixed y_0 let (λ,η) be given by Lemma 4 for p = y_0, ψ = ψ_{y_0}. By continuity and compactness of Γ, the inequality ψ_y(x)+∫log((|x−Y|+η)/|x−y|)dλ(Y) < 0 holds for all x ∈ Γ∖{y} and all y ∈ I in a neighbourhood of y_0. Finitely many such neighbourhoods cover {y: ρ(y) ≥ ρ_1}. So there are Λ′, η′ such that for all y with ρ(y) ≥ ρ_1 there is λ with |λ| ≤ Λ′ and ∫log((|x−Y|+η′)/t)dλ(Y) ≤ −ψ_y(x), which is −2/t²−2/t for x ∉ I_y, and at most c_κ/(8t(t+ρ)) for x ∈ I_y. If η_* ≤ η′ and c_* ≤ c_κρ_1/16, then c_*/(ρt) ≤ 1/t and c_*/(ρt) ≤ c_κ/(8t(t+ρ)) (note t+ρ ≤ 2), and (4.1), (4.2) follow. ∎

---

## 5. States

Let 2 ≤ n, 1 ≤ m ≤ n, and let δ, δ_2 be the numbers
 δ_2 := Δ_n/(100n), δ := c_6δ_2/n, (5.1)
with a small constant c_6 = c_6(Γ) ∈ (0,1). The constant c_1 in Δ_n = c_1τn^{-2} may be decreased; we take it so small, depending on Γ, that δ_2 is smaller than the constants r_c, ρ_1 (Section 4) and r_* (below) and than one hundredth of the length of every side. A point z ∈ Γ is **good** if |z−x_i| ≥ δ for all i < m. The points of a segment that are not good form at most n intervals of length ≤ 2δ; so *every segment in Γ of length > 2nδ = 2c_6δ_2 contains a good point*. Put
 H_m := max{h_m(z): z ∈ Γ good} < ∞. (5.2)

**Side states.** Let y ∈ Γ∖V, ρ = ρ(y) ≥ δ_2, λ = λ_y. Choose c_2 ∈ (0,1/2], depending only on Γ, with c_2²Λ_* ≤ 1/100. Identify the line of I_y with ℝ, y = 0. For 0 < a, b ≤ 1.01c_2ρ with −a, b ∈ I_y let
 π_{a,b} := (1−ab|λ|)[b/(a+b)·δ_{−a} + a/(a+b)·δ_b] + ab·λ′, (5.3)
where λ′ is obtained from λ by moving every atom Y to a point Y′ ∈ Γ with |Y−Y′| ≤ η_*ρ. For a probability measure π on Γ and x ≠ y the **cost** of x is Φ_π(x) := ∫log|x−z|dπ(z) − log|x−y|.
- *Cost outside the switching interval J_{a,b} := (−e^{-κ}a,e^{-κ}b):* for all x ∈ Γ∖J_{a,b},
 (5.4) Φ_{π_{a,b}}(x) ≤ −c_*ab/(ρ|x−y|).
 Indeed |x−Y′| ≤ |x−Y|+η_*ρ, so the part of λ′ contributes at most ab·N(x). If x ∉ I_y, Lemma 1(iii) and (4.1) give Φ ≤ ab/(2t²) − ab/t² − c_*ab/(ρt). If x ∈ I_y, Lemma 1(i), 1−ab|λ| ≥ 0.98 and max(a,b) ≤ ρ give Φ ≤ −0.98c_κab/(t(t+ρ)) + abc_κ/(4t(t+ρ)) − c_*ab/(ρt).
- *Cost in J_{a,b}:* for x = t ∈ J_{a,b}, t ≠ 0, as all distances are ≤ 1, Φ_{π_{a,b}}(x) is at most the bound of Lemma 1(ii) plus ab|λ|log(1/|t|).
- *Monotonicity:* for a′ ≤ a, b′ ≤ b the masses of π_{a′,b} at b and on λ′ are at most those of π_{a,b}, and similarly for π_{a,b′}. Indeed the mass at b is (1−ab|λ|)a/(a+b), whose derivative in a has the sign of (1−ab|λ|) − |λ|a(a+b) ≥ 0.98−2.1c_2²Λ_* > 0.
- *Slack:* if a, b ∈ [0.99c_2ρ,1.01c_2ρ] and a′ ≤ e^{-κ}a, then the masses of π_{a′,b} at b and on λ′ are at most 0.95 times those of π_{a,b}: the ratios are at most (1/0.98)·a′(a+b)/(a(a′+b)) ≤ 0.93 and a′/a ≤ 0.82. The same holds with a and b exchanged.

**Vertex states.** Let c ∈ V be a corner. Lemma 6 with ε_0 = c_c/4 and Q = 1+2/r_c+1/r_c² gives λ_c and η_c. Let r_* ∈ (0,r_c] with r_*|λ_c| ≤ 1/100. For 0 < A, B ≤ 1.01r_*, with ε = AB/(A+B) and the directions e_1, e_2 of the sides at c, let
 π^c_{A,B} := (1−ε|λ_c|)[B/(A+B)·δ_{c+Ae_1} + A/(A+B)·δ_{c+Be_2}] + ελ_c′, (5.5)
where λ_c′ is obtained from λ_c by moving the atoms by at most η_c. The switching set J^c_{A,B} consists of the points c+te_1, 0 < t < e^{-κ}A, and c+te_2, 0 < t < e^{-κ}B. Put Φ_π(x) := ∫log|x−z|dπ(z)−log|x−c|. For x ∈ Γ∖(J^c_{A,B}∪{c})
 (5.6) Φ_{π^c_{A,B}}(x) ≤ −c_7ε/|x−c|, c_7 := min(c_c/2,r_c).
Indeed, for |x−c| ≤ r_c Lemma 2(i) and Lemma 6 give at most −0.98c_cε/|x−c|+c_cε/(4|x−c|); for |x−c| ≥ r_c Lemma 2(iii) (with A+B ≤ 2) and Lemma 6 give at most ε(2/r_c+1/r_c²)−εQ = −ε. In J^c_{A,B} the cost is at most the bound of Lemma 2(ii) plus ε|λ_c|log(1/|x−c|). Monotonicity and slack hold as before: ε is increasing in A and B; the mass at c+Be_2 is (1−ε|λ_c|)A/(A+B), its derivative in A has the sign of 1−2ε|λ_c| > 0; and for A, B within 1% of each other and A′ ≤ e^{-κ}A the ratios are at most 0.93 and A′(A+B)/(A(A′+B)) ≤ 0.91.
If c is an end point of an arc, let π^c_B := (1−B|λ_c|)δ_{c+Be_2}+Bλ_c′ and ε = B; (5.6), monotonicity (only the mass on λ_c′ matters) and slack (ratio B′/B ≤ 0.82) hold again.

**Choice of the points.** If c_6 is small enough, depending on c_2, η_*, the numbers η_c, r_* and the lengths of the sides, then for ρ ≥ δ_2 and r ≥ δ_2 (r ≤ r_*): there are good points among the points −a and among the points b with a, b ∈ [0.99c_2ρ,1.01c_2ρ]; every atom Y of λ_y (of λ_c) can be moved to a good point Y′ with |Y−Y′| ≤ η_*ρ (≤ η_c); there are good points c+Ae_1, c+Be_2 with A, B ∈ [0.99r,1.01r]; and there is a good point on every side at c at distance ≤ δ_2 from c. We always choose the references in this way, so that **all references of the initial measures below are good points**.

---

## 6. Descent

**Lemma 8.** Let 1 ≤ m ≤ n, y ∈ Γ, E ⊂ {0,…,m−1}, and x_j ≠ y for j ∉ E. Let π_m, π_{m−1}, …, π_0 be probability measures on Γ with finite support such that, for every 0 ≤ j < m, either π_j = π_{j+1}, or j ≥ 1 and π_j({z}) ≤ π_{j+1}({z}) for all z ≠ x_j ("switch at j": mass is moved only to x_j). Let N_s be the number of switches. Then
 M_m − Σ_{j<m, j∉E}log|y−x_j| ≤ ∫h_mdπ_m + Σ_{j<m, j∉E}Φ_{π_{j+1}}(x_j) + ℓN_s, Φ_π(x) = ∫log|x−z|dπ(z) − log|x−y|. (6.1)

*Proof.* We may assume ∫h_mdπ_m < ∞. For 0 ≤ j < m, V_{j+1} = V_j+log|·−x_j| gives ∫V_{j+1}dπ_{j+1} = ∫V_jdπ_{j+1}+∫log|z−x_j|dπ_{j+1}(z). At a switch, π_{j+1}−π_j = ν−|ν|δ_{x_j} with a positive measure ν, |ν| ≤ 1, on Γ ⊂ K, and V_j(x_j) ≥ max_KV_j−ℓ, so ∫V_jdπ_{j+1} ≤ ∫V_jdπ_j+ℓ. Since V_0 = 0, summation over j gives ∫V_mdπ_m ≤ Σ_{j<m}∫log|z−x_j|dπ_{j+1}(z)+ℓN_s. The terms with j ∈ E are ≤ 0, because distances are ≤ 1. Subtract Σ_{j∉E}log|y−x_j| and use M_m−∫V_mdπ_m = ∫h_mdπ_m. ∎

In the rest of this section 2 ≤ n, 1 ≤ m ≤ n, and L := (1+ℓ)²log n. By (1.1) and (5.1), log(1/Δ_n), log(1/δ) ≤ C(1+ℓ)log n. If x_0 ∉ Γ, the index 0 is always put into E.

**Proposition 9 (step from a side point).** There is s_0 = s_0(Γ) ∈ (0,1/20] with the following property. Let y ∈ Γ∖V, ρ = ρ(y) ≥ δ_2, let E contain all j with x_j = y, and 0 if x_0 ∉ Γ, and let 0 < d ≤ 1/2 be such that |y−x_j| ≥ d for all j ∉ E. Then
 M_m − Σ_{j∉E}log|y−x_j| ≤ H_m + C(1+ℓ)log(1/d), (6.2)
and for every good X ∈ Γ∖{y} such that |X−y| ≤ 2ρ or ρ ≥ ρ_1 (ρ_1 the constant of Lemma 7)
 M_m − Σ_{j∉E}log|y−x_j| ≤ (1−s_0)H_m + s_0h_m(X) + C(1+ℓ)log(1/d). (6.3)

*Proof.* Let s := s_0 := min(1/20, 0.4c_*c_2²ρ_1) for (6.3), and s := 0 for (6.2). Choose a_0, b_0 ∈ [0.99c_2ρ,1.01c_2ρ] and λ′ as in Section 5 and start with π_m := (1−s)π_{a_0,b_0}+sδ_X. For x ∈ Γ∖J_{a_0,b_0}, x ≠ y, (5.4) and log(|x−X|/|x−y|) ≤ |X−y|/|x−y| give
 Φ_{π_m}(x) ≤ [−0.95·0.98c_*c_2²ρ + s|X−y|]/|x−y| ≤ 0,
since |X−y| ≤ 2ρ, or |X−y| ≤ 1 ≤ ρ/ρ_1. Now let j go down from m−1 to 0. The current measure is π_m or a measure π_{a,b}, with switching interval J_{a_0,b_0} or J_{a,b}. If j ∉ E, j ≥ 1 and x_j is in the switching interval, we switch to π_{a,t} if x_j = t > 0, and to π_{|t|,b} if x_j = t < 0. By the monotonicity and, for the first switch, by the slack (1−s ≥ 0.95) of Section 5, this moves mass only to x_j. Otherwise the measure is not changed.
*Costs.* If j ∉ E and x_j is not in the switching interval, the cost is ≤ 0 by (5.4) or by the estimate above. If 0 ∉ E and x_0 is in the switching interval, its cost is ≤ log(1/|x_0−y|) ≤ log(1/d). At a switch from (a,b) to (a′,b′) the cost is at most C_κ[log(ab/(a′b′))+log(min(a,b)/min(a′,b′))]+ab|λ|log(1/d), and for the first switch there is the additional term s log(1/d). The first sum telescopes. In the final state (a_f,b_f), a_f = a_0 or a_f ≥ d, and similarly for b_f; so the sum is at most 3C_κlog(1/d). The products ab decrease by a factor ≤ e^{-κ} at each switch, so the terms ab|λ|log(1/d) have a sum ≤ log(1/d), and N_s ≤ κ^{-1}·2log(1/d). Finally ∫h_mdπ_m ≤ (1−s)H_m+sh_m(X), because all references are good. Insert this in (6.1). ∎

**Proposition 10 (step from a vertex).** There is s_1 = s_1(Γ) ∈ (0,1/20] with the following property. Let c ∈ V, let X ∈ Γ be good with |X−c| ≥ δ_2, and let E_c be the set of the j < m with |x_j−c| < Δ_n/4, together with 0 if x_0 ∉ Γ. Then
 M_m − Σ_{j∉E_c}log|c−x_j| ≤ (1−s_1)H_m + s_1h_m(X) + CL. (6.4)
Moreover, for z ∈ Γ with |z−c| ≤ δ_2, Σ_{j∉E_c}|log|z−x_j|−log|c−x_j|| ≤ 1; so if z is good, then
 h_m(z) ≤ (1−s_1)H_m + s_1h_m(X) + CL. (6.5)

*Proof.* Let r := min(r_*,|X−c|) ≥ δ_2, s := s_1 := min(1/20, 0.4c_7r_*), choose A_0, B_0 ∈ [0.99r,1.01r] as in Section 5 and start with π_m := (1−s)π^c_{A_0,B_0}+sδ_X (at an end point: π^c_{B_0}). Here ε_0 = A_0B_0/(A_0+B_0) ≥ 0.49r (≥ 0.99r at an end point) and |X−c| ≤ r/r_*. So for x ∈ Γ∖{c} outside the switching set, by (5.6), Φ_{π_m}(x) ≤ [−0.95·0.49c_7r+sr/r_*]/|x−c| ≤ 0. We go down as in the proof of Proposition 9: if j ∉ E_c, j ≥ 1 and x_j = c+te_i is in the switching set, then A := t (i = 1) or B := t (i = 2). The other costs are ≤ 0, except possibly the one of x_0, which is ≤ log(4/Δ_n). At a switch the cost is at most C_κ[log(AB/(A′B′))+log(min(A,B)/min(A′,B′))]+ε|λ_c|log(4/Δ_n) (+ s log(4/Δ_n) for the first one). The first sum telescopes and is ≤ 3C_κlog(4/Δ_n), since all t are ≥ Δ_n/4. Since ε ≤ min(A,B) ≤ (AB)^{1/2} and AB decreases by a factor ≤ e^{-κ} at each switch, Σε ≤ C, and N_s ≤ κ^{-1}·2log(4/Δ_n). With (6.1) this gives (6.4).
For j ∉ E_c, |c−x_j| ≥ Δ_n/4 ≥ 25nδ_2 (or j = 0 ∈ E_c). So |log|z−x_j|−log|c−x_j|| ≤ 2δ_2/|c−x_j| ≤ 1/n. By (1.1) at most two indices are in E_c, and for good z, log(1/|z−x_j|) ≤ log(1/δ) ≤ CL. This gives (6.5). ∎

**Proposition 11.** H_m ≤ CL for all 1 ≤ m ≤ n, with C = C(Γ).

*Proof.* Let ζ ∈ Γ with |w_m(ζ)| = ‖w_m‖_K. By (1.1) ζ is good, and h_m(ζ) = 0. Let y be a good point with h_m(y) = H_m. If y ∉ V and ρ(y) ≥ δ_2, (6.3) with E = ∅ or E = {0} and d = δ gives for the X allowed there
 h_m(y) ≤ (1−s_0)H_m+s_0h_m(X)+CL (6.6)
(if 0 ∈ E, the term log(1/|y−x_0|) ≤ log(1/δ) is added). We may assume ζ ≠ y.
*Case 1: ρ(y) ≥ ρ_1.* (6.6) with X = ζ gives H_m ≤ (1−s_0)H_m+CL.
*Case 2: δ_2 ≤ ρ(y) < ρ_1.* Let c be the nearest end point of I_y. If |ζ−c| ≤ ρ(y), then |ζ−y| ≤ 2ρ(y), and (6.6) with X = ζ gives the claim. Otherwise let z ∈ I_y be a good point with |z−c| ≤ δ_2. Then |z−y| ≤ 2ρ(y); if z = y we go to Case 3, otherwise (6.6) with X = z gives h_m(z) ≥ H_m−CL/s_0. As |ζ−c| ≥ δ_2, (6.5) with X = ζ gives h_m(z) ≤ (1−s_1)H_m+CL. So s_1H_m ≤ CL.
*Case 3: y ∈ V or ρ(y) ≤ δ_2.* Then |y−c| ≤ δ_2 for a vertex c. If |ζ−c| ≥ δ_2, (6.5) with z = y, X = ζ gives H_m ≤ (1−s_1)H_m+CL. If |ζ−c| < δ_2, let X_1 be a good point near the midpoint of a side at c, with ρ(X_1) ≥ ρ_1 (we may assume that ρ_1 is less than a quarter of the length of every side). (6.5) with z = y, X = X_1 gives h_m(X_1) ≥ H_m−CL/s_1, and (6.6) with X_1 in place of y and X = ζ gives h_m(X_1) ≤ (1−s_0)H_m+CL. So s_0H_m ≤ CL. ∎

---

## 7. Proof of Theorem 1

Let n ≥ 2, m = n. By Proposition 11, h_n(z) ≤ CL for good z ∈ Γ.

**Part 1.** Let z ∈ Γ be not good. Then |z−x_i| < δ for some i, and i is unique by (1.1). There is a good point z′ on the side of z with |z−z′| ≤ 4nδ. For j ≠ i, |z−x_j| ≥ Δ_n/2, so Σ_{j≠i}|log|z−x_j|−log|z′−x_j|| ≤ n·2·4nδ/(Δ_n/2) ≤ 1. Since log|z′−x_i| ≤ 0,
 V_n(z) ≥ V_n(z′)−1+log|z−x_i| ≥ M_n−CL−1−log(1/|z−x_i|). (7.1)
With h_n(z) ≤ CL for good z this gives part 1.

**Part 2.** *x_k ∈ Γ, x_k ∉ V, ρ(x_k) ≥ δ_2.* Apply (6.2) with y = x_k, E = {k} (∪{0} if x_0 ∉ Γ), d = Δ_n/2: Σ_{j∉E}log|x_k−x_j| ≥ M_n−H_n−CL. If 0 ∈ E∖{k}, add log|x_k−x_0| ≥ log Δ_n. So log|w_n′(x_k)| = Σ_{j≠k}log|x_k−x_j| ≥ M_n−CL.
*x_k ∈ Γ, |x_k−c| ≤ δ_2 for a vertex c.* Apply (6.4) with some good X (h_m(X) ≤ H_m) and the comparison before (6.5) with z = x_k: Σ_{j∉E_c}log|x_k−x_j| ≥ M_n−H_n−CL−1. Here k ∈ E_c, and by (1.1) E_c∖{k} contains at most the index 0 with x_0 ∉ Γ, for which |x_k−x_0| ≥ Δ_n. Again log|w_n′(x_k)| ≥ M_n−CL.
*k = 0, x_0 ∉ Γ.* Then x_0 lies in the interior D of a convex polygon Γ_i. Let ω be the harmonic measure of D at x_0, and W(z) := Σ_{1≤j<n}log|z−x_j|; so W(x_0) = log|w_n′(x_0)|. For j ≥ 1, log|x_0−x_j| = ∫log|z−x_j|dω(z): this is clear if x_j ∉ D̄; if x_j ∈ ∂D, take an interior point o of D and x^ε := x_j+ε(x_j−o); D lies in a half-plane with x_j on its boundary line, from which x^ε has distance ≥ cε, so |z−x^ε| ≥ c|z−x_j| for z ∈ ∂D, and we let ε → 0. On ∂D, W = V_n−log|·−x_0| ≥ V_n, and W(z) ≥ M_n−CL−1 also if |z−x_0| < δ, by (7.1). So by (7.1)
 W(x_0) = ∫W dω ≥ M_n−CL−1−Σ_{1≤i<n}∫_{|z−x_i|<δ}log(1/|z−x_i|)dω(z).
|x_0−x_i| ≥ Δ_n, so ω(D(x_i,s)) ≤ C(s/Δ_n)^{1/2} for s ≤ Δ_n (Beurling's projection theorem), and the sum is at most Cn(δ/Δ_n)^{1/2}(1+log(1/δ)) ≤ CL, as δ/Δ_n ≤ n^{-2}. So log|w_n′(x_0)| ≥ M_n−CL.
In all cases |w_n′(x_k)| ≥ C^{-1}n^{-C}‖w_n‖_K.

**Part 3.** By (1.2), ‖L_{k,n}‖_K = ‖w_n/(·−x_k)‖_K/|w_n′(x_k)| ≤ Cn^C, and Λ_n ≤ Σ_k‖L_{k,n}‖_K. Let μ be the equilibrium measure of K. All points of K are regular, so ∫log|z−x|dμ(z) = log cap K for x ∈ K, and ∫V_ndμ = n log cap K. By (7.1), and since μ(D(x,s)) ≤ Cs^{1/2} (by g(z) ≤ C dist(z,K)^{1/2}), n log cap K ≥ M_n−CL−1−Cnδ^{1/2}log(1/δ) ≥ M_n−CL. ∎

Corollary 2 is the case τ = 1; for a closed polygonal region K, Γ = ∂K.

---

## 7′. τ-Leja sequences with nodes inside the polygons

For τ < 1 a τ-Leja sequence of K may have nodes in the interiors of the polygons Γ_i, if these belong to K. We remove the hypothesis x_j ∈ Γ (j ≥ 1) of Theorem 1.

> **Theorem 1′.** Let K satisfy (P), 0 < τ ≤ 1. Then parts 1, 2, 3 of Theorem 1 hold, with C depending only on K and τ, for every τ-Leja sequence of K.

Sections 1–4 do not change; (1.1), (1.2) hold for all nodes in K. For a node x_j ∉ Γ, j ≥ 1 (an *interior node*), let D be the interior of the convex polygon that contains it, ω_x the harmonic measure of D at x ∈ D and G_D its Green function. By the Poisson–Jensen formula V_j(x_j) = ∫_{∂D}V_jdω_{x_j} − Σ_{i<j,x_i∈D}G_D(x_j,x_i), and V_j(x_j) ≥ M_j−ℓ; so
 (7.2) ∫_{∂D}h_jdω_{x_j} + Σ_{i<j, x_i∈D}G_D(x_j,x_i) ≤ ℓ.
Hence: (a) if G_D ≥ c′ on S×S for a set S ⊂ D, then S contains at most 1+ℓ/c′ nodes; and G_D(x_i,x_j) ≤ ℓ for any two nodes in D. (b) For λ_0 ≥ 1 let 𝒢_j := {s ∈ ∂D: h_j(s) ≤ λ_0ℓ}; then ω_{x_j}(𝒢_j) ≥ 1−1/λ_0.
*Lemma 8 holds with switches of a second kind:* if x_j is an interior node, mass may be moved to points of 𝒢_j. Then ∫V_jdπ_{j+1} ≤ ∫V_jdπ_j+λ_0ℓ, and (6.1) holds with λ_0ℓ in place of ℓ. The constant c_2 of Section 5 is decreased, depending on Γ, such that Γ∩D(y,5c_2ρ(y)) ⊂ I_y for all y ∈ Γ∖V. The constants c_8, λ_0 below depend only on Γ; c_8 is small (compared with the constants of Sections 4 and 5), and then λ_0 is large. κ_1 := 0.23; e^{κ_1}+log(e^{κ_1}−1) < −0.09.

**Side points.** Let y ∈ Γ∖V, ρ = ρ(y) ≥ δ_2, y = 0, the line of I_y = ℝ, and let (a,b) be a state as in Section 5, F(x) := α log|x+a|+β log|x−b|−log|x|, N(x) := ∫log(|x−Y|/|x|)dλ′(Y); so Φ_{π_{a,b}} = (1−ab|λ|)F+abN. Let x be an interior node in D. If y ∉ ∂D, then Φ_{π_{a,b}} is harmonic in D and ≤ 0 on ∂D by (5.4), so the cost of x is ≤ 0. Let y ∈ ∂D, D ⊂ {Im > 0}, t := |x|, η := dist(x,Γ). Since λ consists of a part of mass ≤ Cρ^{-2} at distance ≤ Cρ from y and a part of mass ≤ Cρ^{-1},
 (7.3) N ≤ C[ρ^{-2}log(1+Cρ/|·|)+ρ^{-1}log(2/|·|)] on D̄.

*(A) η ≥ c_8t.* If t < a/2, a is replaced by |s| for some s ∈ 𝒢_j∩(−t,−t/2), and if t < b/2, b is replaced by some s ∈ 𝒢_j∩(t/2,t). Such s exist: t < 0.51c_2ρ, so D∩D(0,4t) is a half-disc, and the two intervals have harmonic measure > 1/λ_0 at x. *Cost:* F(x) ≤ α log(1+a/t)+β log(1+b/t). If there is no switch, then ab ≤ min(4t²,Cρ²), and with (7.3) the cost is ≤ C. If there is a switch from (a,b) to (a′,b′), the cost is ≤ C[log(ab/(a′b′))+log(min(a,b)/min(a′,b′))]+Cab|λ|log(2/t), as in Lemma 1(ii). *Number:* in {x ∈ D: t_0 ≤ |x| < 2t_0, dist(x,Γ) ≥ c_8|x|} we have G_D ≥ c (D is convex, Harnack); so by (a) it contains at most C(1+ℓ) nodes.

*(B) η < c_8t.* Let s_0 ∈ ∂D with |x−s_0| = η and P_1 := ∂D∩D(s_0,√c_8 t).
*Estimate of N(x).* N is harmonic in D, so N(x) = ∫N dω_x. As D lies in a half-plane with s_0 on its boundary, ω_x(∂D∖D(s_0,R)) ≤ Cη/R; so ω_x(∂D∖P_1) ≤ C√c_8. Outside D(0,t/2) we use (4.1), (4.2). In I_y∩D(0,t/2) the density of ω_x is ≤ C√c_8/t (the path has to leave D(s_0,√c_8t) first, and then compare with the half-plane), and by (7.3) and (4.2) ∫_{|s|<t/2}N^+(s)ds ≤ C/ρ if t ≥ ρ, and ≤ Ct ρ^{-2}log(Cρ/t) ≤ C/ρ if t < ρ. Hence, for small c_8,
 (7.4) N(x) ≤ (1+C√c_8)c_κ/(4t(t+ρ)) − (c_*/4)/(ρt) in all cases, and N(x) ≤ −¾t^{-2}−(c_*/4)/(ρt) if P_1∩I_y = ∅.
*(B1) P_1∩I_y = ∅.* By Lemma 1(iii) and (7.4) the cost is ≤ ab/(2t²)−¾ab/t²−(c_*/4)ab/(ρt) < 0.
*(B2) P_1∩I_y ≠ ∅.* Then Im x ≤ 2√c_8t. Let ξ := Re x, and let ξ > 0 (the case ξ < 0 is symmetric).
If ξ < e^{−κ_1}b, then b is replaced by some s ∈ 𝒢_j∩I_y with |s−ξ| ≤ t/100, which exists because D∩D(0,4t) is a half-disc, so η = Im x < c_8t and ω_x(D(ξ,t/100)) ≥ 1−Cc_8 > 1/λ_0; so s ≤ e^{−κ}b. The cost is bounded as in (A).
If ξ ≥ e^{−κ_1}b, there is no switch, and *the cost is ≤ −(c_*/4)ab/(ρt)*. By (7.4) it suffices that F(x) ≤ −0.055ab/(t(t+a)). Let v := Im x and first ξ ≥ 2b. By concavity of log, F(x)−F(ξ) ≤ ½[αp_1+βp_2−u]^+ with u = v²/ξ², p_1 = v²/(ξ+a)², p_2 = v²/(ξ−b)². From (1+z)^{-2} ≤ min(1,1−2z+3z²) (z ≥ 0), (1−z)^{-2} ≤ 1+2z+8z² (0 ≤ z ≤ ½) and αa = βb we get αp_1+βp_2−u ≤ 16u·ab/(ξ(ξ+a)), and F(ξ) ≤ −ab/(2ξ(ξ+a)) by the proof of Lemma 1; since u ≤ Cc_8, this suffices. Now let e^{−κ_1}b ≤ ξ < 2b and z := b/ξ ∈ (½,e^{κ_1}]. Then F(x) ≤ αa/ξ+β log((|ξ−b|+v)/ξ) = β[z+log(|1−z|+v/ξ)] ≤ −0.09β if c_8 is small, and β ≥ e^{−2κ_1}ab/(t(t+a)) ≥ 0.63ab/(t(t+a)).

So Proposition 9 holds for all τ-Leja sequences: the interior nodes add at most C(1+ℓ)log(2/d) to the cost (at most C(1+ℓ) nodes of kind (A) without a switch for each dyadic value of t ∈ [d/2,1], each with cost ≤ C), the switching costs telescope as before (all distances of the references stay ≥ d/2), and the number of switches is ≤ C log(2/d). For (6.3) the initial measure contains sδ_X, which adds s log(|x−X|/|x−y|) ≤ s|X−y|/t to the cost of x before the first switch. In (B) this is compensated by −(c_*/4)a_0b_0/(ρt), if s_0 is small; in (A) without a switch t ≥ a_0/2 ≥ cρ, and the additional cost is ≤ C.

**Vertices.** Let c = 0 be a corner of the polygon ∂D and let (A,B) be a state as in Section 5, but with λ_c from Lemma 6 for a smaller ε_0 = ε_0(Γ). If c is not a corner of ∂D (in particular if c lies on an arc), the cost of the nodes in D is ≤ 0 by (5.6) and the maximum principle. Let x ∈ D be an interior node, t := |x|, η := dist(x,Γ), Φ := Φ_{π^c_{A,B}}, ε = AB/(A+B). Recall ω_c < π.
*(C) t ≥ r_c/2.* On J^c_{A,B} we have Φ(s) ≤ Cε/|s|, because Φ^c(se_2) ≤ α log(1+A/s)+β log(B/s) ≤ 2ε/s for 0 < s < B, and similarly on the other side. Near c the density of ω_x is ≤ C|s|^{π/ω_c−1}. With (5.6), Φ(x) ≤ Cεr_*^{π/ω_c−1}−½c_7ε ≤ −¼c_7ε, if r_* is small.
*(A) t < r_c/2, η ≥ c_8t.* As for side points: if t < A/2 or t < B/2, the reference on this side is replaced by a point of 𝒢_j at distance between t/2 and t from c; at most C(1+ℓ) nodes for each dyadic value of t; cost ≤ C without a switch.
*(B) t < r_c/2, η < c_8t.* Let x be close to the side with direction e_2; the angle φ between x and e_2 is ≤ 2c_8. If t < e^{−κ_1}B, then B is replaced by |s|, s ∈ 𝒢_j, |s−te_2| ≤ t/50. If t ≥ e^{−κ_1}B, the cost is ≤ −c_13ε/t, c_13 = c_13(Γ) > 0: we have |x−Ae_1| ≤ |te_2−Ae_1|. If t ≥ 2B, then |x−Be_2|² ≤ (t−B)²+tBφ², so Φ^c(x) ≤ Φ^c(te_2)+2βBφ²/t ≤ (−c_c+8c_8²)ε/t by Lemma 2(i). If e^{−κ_1}B ≤ t < 2B, then Φ^c(x) ≤ β[z+log(|1−z|+4c_8)] ≤ −0.09β ≤ −0.07ε/t with z = B/t. Moreover N(x) = ∫log(|x−Y|/|x|)dλ_c′ ≤ ∫ε_0|s|^{-1}dω_x(s) ≤ 2ε_0/t as in the estimate of N for side points, since the density of ω_x in D(0,t/2) is ≤ C√c_8|s|^{π/ω_c−1}t^{−π/ω_c} and π/ω_c > 1. So a small ε_0 suffices.
For the initial measure with sδ_X (|X| ≤ r/r_*, A_0, B_0 ≈ r) the additional cost s|X|/t is compensated in (B) and (C), if s_1 is small, and is ≤ C in (A) without a switch. So Proposition 10 holds for all τ-Leja sequences, and hence Proposition 11.

**End of the proof.** Part 1 and, for x_k ∈ Γ, part 2 are proved as in Section 7. Let x_k ∈ D be an interior node (or k = 0, x_0 ∈ D), and W := V_n−log|·−x_k|. By the Poisson–Jensen formula
 log|w_n′(x_k)| = W(x_k) = ∫_{∂D}W dω_{x_k} − Σ_{j≠k, x_j∈D}G_D(x_k,x_j).
The integral is ≥ M_n−CL, as in Section 7. *The sum is ≤ CL:* map D conformally onto the unit disc with x_k ↦ 0, x_j ↦ z_j; G_D(x_k,x_j) = log(1/|z_j|). By (a) every hyperbolic disc of radius 1 contains at most C(1+ℓ) of the z_j, so there are at most C(1+ℓ)2^r of them with 2^{−r−1} ≤ 1−|z_j| < 2^{−r}. Those with |z_j| ≤ ½ contribute ≤ C(1+ℓ)ℓ, those with 1/n ≤ 1−|z_j| < ½ at most C(1+ℓ)log n, the others at most 2. So log|w_n′(x_k)| ≥ M_n−CL. Part 3 is proved as before; U^μ = log cap K also at the interior nodes. ∎

---

## 8. Curved sides

**Class (S).** Γ is the union of finitely many pairwise disjoint sets Γ_i, each a Jordan curve or a Jordan arc. Each Γ_i consists of finitely many *sides*: a side I has an arc-length parametrization γ:[0,|I|] → ℂ, injective (except that γ(0) = γ(|I|) if Γ_i is a closed curve with exactly one corner), with Lipschitz continuous derivative (γ ∈ C^{1,1}); a closed curve without corners is one side with a periodic parametrization. Two consecutive sides meet at a *corner* c; the unit tangent vectors e_1, e_2 at c that point into the two sides form an angle ω_c ∈ (0,π); if Γ_i is a Jordan curve, the sector of opening ω_c is on its inner side (the corner is convex). Vertices are the corners and the end points of arcs.

> **Theorem 3.** Theorem 1 holds, with C depending only on K and τ, for all K whose outer boundary Γ is of class (S).

Class (S) contains (P), all C^{1,1} Jordan curves and arcs and their finite disjoint unions (so it contains all sets with smooth outer boundary), and for instance the half-disc, circular sectors of opening < π, lenses, the stadium, and arcs composed of finitely many C^{1,1} pieces with corners of any angle in (0,π).

*Proof.* The proof of Theorem 1 is used with the following changes. C_γ, C_8, … depend only on Γ, and C_8 ≥ C_γ. By scaling all sides have length ≤ 1 and diam K ≤ 1. For y = γ(s_0) on a side I let I_y := {γ(s_0+t) ∈ I: |t| ≤ |I|/2} (this is all of I if I is a closed curve without corners). For x = γ(s_0+t) ∈ I_y we have |x−y| ≤ |t| ≤ C|x−y|, and more generally |γ(s_0+t)−γ(s_0+σ)| ≥ c|t−σ| if |σ| is small; the restriction |t| ≤ |I|/2 is needed only if the two ends of I meet in one corner. Points of I∖I_y are treated like points of other sides.

**8.1. Topology, Lemmas 3, 4, 5.** For p ∈ Γ not a vertex, Ω contains a disc that touches Γ at p (γ ∈ C^{1,1}); for a vertex p, Ω contains a straight sector with vertex p and opening > π. In the proof of Lemma 3 the first case replaces (b) by Harnack's inequality in the touching disc: u(p+rν) ≥ cr, ν the direction of its centre. Otherwise Lemma 3 and its proof do not change; nor do Lemma 4 and Lemma 5.

**8.2. Lemma 1.** Let y = γ(s_0), X_− = γ(s_0−a), X_+ = γ(s_0+b) on a side I, α, β as in Lemma 1, and Φ_2(x) := α log|x−X_−|+β log|x−X_+|−log|x−y|. Then
 (8.1) Φ_2(x) ≤ Φ(t) + C_γ min(ab/|t|, min(a,b)) for x = γ(s_0+t) ∈ I_y∖{y}, if a, b are small;
 (8.2) Φ_2(x) ≤ C_8ab/|x−y|² for all x ∈ Γ∖{y} (a, b ≤ 1).
*(8.1):* Let r(t,σ) := log(|γ(s_0+t)−γ(s_0+σ)|/|t−σ|) = log|∫_0^1γ′(s_0+σ+θ(t−σ))dθ|. Then Φ_2(x) = Φ(t)+Σ_iπ_i(r(t,σ_i)−r(t,0)), with (σ_i,π_i) = (−a,α), (b,β). The integral has modulus ≥ c. So r is Lipschitz in σ with a constant C, and this gives the bound C(αa+βb) = 2Cab/(a+b). The derivative of the integral with respect to σ is ∫_0^1(1−θ)γ″(s_0+σ+θ(t−σ))dθ = (t−σ)^{-2}∫_σ^t(t−q)γ″(s_0+q)dq, which is Lipschitz in σ with constant C/|t| for |σ| ≤ |t|/2. Hence |r(t,σ)−r(t,0)−σr_σ(t,0)| ≤ Cσ²/|t| for |σ| ≤ |t|/2, and also for |σ| > |t|/2, because the left side is ≤ 2C|σ|. Since Σπ_iσ_i = 0 and Σπ_iσ_i² = ab, (8.1) follows.
*(8.2):* With u_i = (X_i−y)/(x−y), log|1−u_i| ≤ −Re u_i+½|u_i|², Σπ_i(X_i−y) = Σπ_iσ_iγ′(s_0)+O(Σπ_iσ_i²) = O(ab), and Σπ_i|X_i−y|² ≤ ab.

**8.3. Lemma 2.** Let c be a corner, γ_1, γ_2 the arc-length parametrizations of the sides at c with γ_i(0) = c, X_1 = γ_1(A), X_2 = γ_2(B), and Φ^c(x) := α log|x−X_1|+β log|x−X_2|−log|x−c|. Let Φ^c_{str} be the function of Lemma 2 for straight sides. If r_c is small, then for x = γ_i(t), 0 < t ≤ 2r_c, and A, B ≤ 2r_c
 (8.3) Φ^c(x) ≤ Φ^c_{str}(te_i)+Cε.
Indeed, let i = 2. The term with X_2 differs from the straight one by β(r(t,B)−r(t,0)) = O(βB) (8.2). For the term with X_1 put z = (X_1−c)/(x−c), z_0 = Ae_1/(te_2) (complex quotients). Then |z−z_0| ≤ C|z_0|(A+t) and |1−z_0| ≥ c·max(1,|z_0|), because z_0 has the argument ±ω_c. So |log|1−z|−log|1−z_0|| ≤ C(A/t)(A+t)/max(1,A/t) ≤ 2CA, and αA = βB = ε. At end points only the first remark is needed. So, for small r_c, Lemma 2(i) holds for |x−c| ≤ r_c with c_c/2 in place of c_c and t = |x−c|, Lemma 2(ii) with an additional term Cε, and Lemma 2(iii) as it stands (|X_1−c| ≤ A, |X_2−c| ≤ B).

**8.4. Section 4.** Lemma 6 does not change. Let ρ_max := min(c_κ/(64C_γ), 1/4), and for y = γ(s_0) on a side I let ρ(y) := min(ρ_max,s_0,|I|−s_0) (ρ(y) := ρ_max on a closed curve without corners). Lemma 7 is replaced by: *there is λ_y with |λ_y| ≤ Λ_*ρ^{-2} and, with N as in Lemma 7,*
 (8.4) N(x) ≤ −C_8/|x−y|²−c_*/(ρ|x−y|) for x ∈ Γ∖I_y; N(x) ≤ c_κ/(4t(t+ρ))−C_γ/t−c_*/(ρt) for x = γ(s_0±t) ∈ I_y∖{y}.
*Proof of (8.4) for ρ(y) ≥ ρ_1* as in part (b), with the following function. Let B_y(x) := 2C_8/|x−y|²+2/|x−y| for x ∈ Γ∖{y}, A_y(x) := −(c_κ/8)/(t(t+ρ))+2C_γ/t for x = γ(s_0±t) ∈ I_y, and χ_y(x) := max(0, 1−(2/ρ)s(x), 4t/|I|−1) ≤ 1 for x ∈ I_y, where s(x) is the distance along I from x to the nearer end point of I (this term is omitted on closed curves without corners). Put ψ_y := B_y on Γ∖I_y and ψ_y := A_y+χ_y(B_y−A_y) on I_y. Since C_8 ≥ C_γ and |x−y| ≤ t, B_y ≥ A_y; so −ψ_y ≤ −A_y on I_y. ψ_y is continuous, also at the ends of I_y, where χ_y = 1. The limit of |x−y|ψ_y(x) at y is −c_κ/(8ρ)+2C_γ ≤ −c_κ/(16ρ) < 0, by the choice of ρ_max.
*Proof of (8.4) for ρ = ρ(y) < ρ_1.* Now y = γ_2(ρ), c = γ_2(0) a vertex. We use Lemma 5 with ψ as in part (a), where 2/T² is replaced by 8C_8/T² in both formulas, and get λ̃, η̃, c′, r̃. By (3.2) and the continuity on 𝒞̂ (Section 3), ∫(η̃−(Y−p)·e_i)dλ̃(Y) ≤ −c′ for each ray. Let S(se_i) := γ_i(ρs). For Y ∈ supp λ̃ and x = γ_i(ρs) = S(X), X = se_i, 0 ≤ ρs ≤ r_c:
 – If s ≤ R (R ≥ 2r̃ a constant), then |x−S(Y)| ≤ ρ(|X−Y|+CρR²) and |x−y| ≥ ρ|X−p|(1−CρR²). So for ρ ≤ ρ_1(R), by (3.2),
 ∫log((|x−S(Y)|+½η̃ρ)/|x−y|)dλ̃(Y) ≤ ∫log((|X−Y|+η̃)/|X−p|)dλ̃(Y)+C|λ̃|ρR² ≤ −ψ(X)−c′/(2|X−p|).
 – If s ≥ R, let w := (x−y)/|x−y|. Then |x−S(Y)| ≤ |x−y|−(S(Y)−y)·w+|S(Y)−y|²/(2|x−y|), S(Y)−y = ρ(Y−p)+O(ρ²), and w = e_i+O(1/s+ρs). With log(1+v) ≤ v the integral is at most
 (ρ/|x−y|)[∫(½η̃−(Y−p)·e_i)dλ̃(Y)+C(1/R+r_c+ρ)] ≤ −c′ρ/(2|x−y|), if R is large, r_c small and ρ_1 small.
 Since |x−y| ≥ cρR in this case, 8C_8/|x−y|² ≤ c′/(8ρ|x−y|) if R is large.
So with N_1(x) := ρ^{-2}∫log((|x−S(Y)|+½η̃ρ)/|x−y|)dλ̃(Y) and a constant c″ > 0: N_1(x) ≤ −2C_8/|x−y|²−c″/(ρ|x−y|) if x = γ_1(ρs) is on the other side at c, and N_1(x) ≤ c_κ/(6t(t+ρ))−c″/(ρ|x−y|) if x = γ_2(ρs) (here t = ρ|s−1| = ρ|X−p|). (For s ≤ R note that |x−y|/(ρ|X−p|) = 1+O(ρR²).) Now R and r_c are fixed. Put C_5 := C_9/r_c with a large C_9 depending on |λ̃|, r̃, C_8, choose ε_0 small compared with c″/C_5, take (λ_c,η_c) from Lemma 6 (Q = 1), and let λ_y := ρ^{-2}S_*λ̃+C_5ρ^{-1}λ_c, ρ_1 small. The estimates of N_2 in Case 1 and of N_1, N_2 in Case 2 of the proof of Lemma 7 do not change (they use only |x−S(Y)| ≤ |x−y|+Cρ). The term −C_γ/t in (8.4) is absorbed by −c″/(ρ|x−y|) for small ρ_1.

**8.5. Section 5.** A subarc of Γ of length ≥ C_{10}nδ contains a good point, because a disc of radius δ contains only a part of Γ of length ≤ Cδ; so the choice of the points is possible if c_6 is small. The references of the side states are γ(s_0−a), γ(s_0+b), J_{a,b} is defined by the parameter, and (5.4) holds, with a smaller c_*: for x ∉ I_y by (8.2) and (8.4), for x ∈ I_y by (8.1), Lemma 1(i), a, b ≤ ρ and (8.4), where the sum is at most −0.98c_κab/(t(t+ρ))+C_γab/t+ab[c_κ/(4t(t+ρ))−C_γ/t−c_*/(ρt)]. In J_{a,b} the cost has the additional term C_γmin(a,b). The vertex states change in the same way: (5.6) holds with c_7 := min(c_c/8,r_c) if λ_c is taken from Lemma 6 with ε_0 = c_c/8, and in the switching set there is the additional term Cε. Monotonicity and slack concern only the masses and do not change.

**8.6. Sections 6 and 7.** The additional costs at the switches are at most C Σmin(a,b) ≤ C Σ(ab)^{1/2} and CΣε ≤ C Σ(AB)^{1/2}; these are geometric sums. Everything else is as before; ρ(y) ≥ ρ_1 in Case 1 of Proposition 11 includes all points of closed curves without corners. (There, if Γ_i has no vertices, Case 1 is the only one for y ∈ Γ_i. In (6.3) with ρ ≥ ρ_1, X is an arbitrary good point.) In Section 7, for k = 0 and x_0 in a bounded component D of ℂ∖Γ: if x_j ∈ ∂D, there is a sector of opening ≥ c and radius c with vertex x_j outside D; for its bisector direction ν, the point x^ε = x_j+εν has distance ≥ cε from D̄, so again |z−x^ε| ≥ c|z−x_j| on ∂D. ∎

---

## 8′. Uniformly perfect subsets of curves

> **Theorem 6.** Let Γ be a finite union of pairwise disjoint piecewise C^{1,1} Jordan curves and Jordan arcs without cusps, let K be compact, let its outer boundary F be contained in Γ, and let g(z) ≤ A dist(z,K)^b for dist(z,K) ≤ 1, with some A ≥ 1, 0 < b ≤ 1 (this holds if F is uniformly perfect). Suppose that every closed curve Γ_i ⊂ F has only convex corners. Then there is C, depending only on K, Γ and τ, such that every τ-Leja sequence of K with x_j ∈ F for all j ≥ 1 (automatic for τ = 1) satisfies for n ≥ 2: |w_n(z)| ≥ C^{-1}n^{-C}min(1,dist(z,{x_0,…,x_{n−1}}))‖w_n‖_K (z ∈ K), |w_n′(x_k)| ≥ C^{-1}n^{-C}‖w_n‖_K (k < n), Λ_n ≤ Cn^C, ‖w_n‖_K ≤ Cn^C cap(K)^n.

Examples: every uniformly perfect compact subset of the boundary of a convex polygon, of a polygonal arc, of a circle, an ellipse or any other C^{1,1} curve; Cantor sets on the sides of a square; every uniformly perfect K ⊂ ℝ. Theorems 1 and 3 are the case F = Γ.

*Reduction.* If a closed curve Γ_i is not contained in F, we remove from it an open subarc that does not meet F; the rest is an arc. If Γ_i ⊂ F, then no other component of Γ that meets F lies inside Γ_i, because F is the outer boundary; components of Γ that do not meet F are omitted. So we may assume that Γ is of class (S), and by scaling that diam Γ = 1 (diam K may be smaller). Then all statements of Sections 2–4 and 8.1–8.4 hold for Γ; they do not involve K. The idea is that the nodes lie in F ⊂ Γ, so the costs are ≤ 0 as before, while the *initial* references may be arbitrary points of Γ. C may now depend on K.

**(a) Changes of notation.** Let M_m := max_KV_m = max_FV_m and
 h_m := M_m+mg−V_m ≥ 0 on ℂ (Bernstein–Walsh); on F this is the old h_m.
Let Δ_n := c_1τn^{−1/b}, δ_2 := Δ_n/(100n), δ := c_6δ_2/n. With small c_1: ng ≤ 1 at distance ≤ Δ_n from K, (1.1) holds, and (1.2) with n^{1/b} in place of n². L = (1+ℓ)²log n; log(1/δ) ≤ C(1+ℓ)log n. A point z ∈ Γ is good if |z−x_i| ≥ δ for i < m. Let
 H_m := sup{h_m(z): z ∈ ℂ, |z−x_i| ≥ δ for all i < m}, 𝒟_m(y) := M_m−Σ_{j<m, x_j≠y}log|y−x_j|.
h_m is subharmonic on ℂ̂ off the nodes, so H_m is attained with |z−x_i| = δ for some i. For j ≠ i, |log|z−x_j|−log|x_i−x_j|| ≤ 2δ/Δ_n; hence
 (8.5) H_m ≤ 2+log(1/δ)+max_{i<m}𝒟_m(x_i).

**(b) Lemma 8.** (6.1) holds for all y ∈ Γ, with the new h_m. Indeed put Ṽ_j := V_j−jg. Then Ṽ_j ≤ M_j on ℂ and Ṽ_j(x_j) = V_j(x_j) ≥ M_j−ℓ for x_j ∈ F; so moving mass from any points of Γ to x_j costs at most ℓ. Moreover Ṽ_{j+1} = Ṽ_j+log|·−x_j|−g ≤ Ṽ_j+log|·−x_j|, Ṽ_0 = 0 and M_m−∫Ṽ_mdπ_m = ∫h_mdπ_m. The rest of the proof is the same.

**(c) Propositions 9 and 10.** (6.2), (6.3), (6.4) hold for all base points y ∈ Γ∖V with ρ(y) ≥ δ_2, resp. c ∈ V, and good X ∈ Γ, because the references of the initial measures are good points of Γ, where h_m ≤ H_m, and all nodes (except possibly x_0) lie in Γ. In (6.3) ρ_1 may be replaced by any smaller positive constant (s_0 depends on it). If y ∈ Γ satisfies dist(y,F) ≤ Δ_n and is good, then h_m(y) ≤ 1+𝒟_m(y).

**(d) Proof of H_m ≤ CL.** *Claim: there is s > 0 such that for every y ∈ F that is good or a node*
 (8.6) 𝒟_m(y) ≤ (1−s)H_m+CL.
Let ζ ∈ F with V_m(ζ) = M_m; by (1.1) ζ is good, and h_m(ζ) = 0. We may assume y ≠ ζ. A point of Γ with a distance ≤ Δ_n from F is called *near F*. F has no isolated points. Let ρ_1 be so small that for y ∈ F with ρ(y) < ρ_1 the nearest vertex c belongs to F (the vertices outside F have a positive distance from F). For every vertex c ∈ F fix a point X_c ∈ F∖{c} so close to c that it lies in the interior of a side at c, and let ρ_1 also be smaller than all ρ(X_c)/2.
*Case 1: ρ(y) ≥ ρ_1.* (6.3) with X = ζ gives (8.6).
*Case 2: δ_2 ≤ ρ(y) < ρ_1.* Let c ∈ F be the nearest vertex. If |ζ−c| ≤ ρ(y), use (6.3) with X = ζ. Otherwise let z ∈ I_y be a good point with |z−c| ≤ δ_2. It is near F, since c ∈ F. If z = y, see Case 3. If z ≠ y, (6.3) with X = z gives 𝒟_m(y) ≤ (1−s_0)H_m+s_0h_m(z)+CL, and (6.4) with X = ζ gives h_m(z) ≤ 1+𝒟_m(z) ≤ (1−s_1)H_m+CL, as in the proof of (6.5).
*Case 3: |y−c| ≤ δ_2 for a vertex c.* Then c ∈ F, since δ_2 < ρ_1. As in the proof of (6.5), (6.4) gives 𝒟_m(y) ≤ (1−s_1)H_m+s_1h_m(X)+CL for every good X with |X−c| ≥ δ_2. If |ζ−c| ≥ δ_2, take X = ζ. If |ζ−c| < δ_2, let X be a good point of Γ with |X−X_c| ≤ δ_2; it is near F and ρ(X) ≥ ρ_1, so h_m(X) ≤ 1+𝒟_m(X) ≤ (1−s_0)H_m+CL by (6.3) with base point X and with ζ in place of X.
This proves (8.6) with s = s_0s_1. If x_0 ∉ F, then x_0 lies in a bounded component D of ℂ∖F. This is the interior of a closed curve Γ_i ⊂ F, because compact subsets of arcs do not separate the plane. As in Section 7 (and 8.6), W := Σ_{1≤j<m}log|·−x_j| satisfies W(x_0) = ∫W dω, ω the harmonic measure of D at x_0. Let z ∈ ∂D = Γ_i ⊂ F. If z is good, then W(z) ≥ V_m(z) ≥ M_m−(1−s)H_m−CL by (8.6). If |z−x_i| < δ, there is a good point z′ ∈ ∂D ⊂ F with |z−z′| ≤ Cnδ, and as in (7.1) W(z) is at least the same quantity minus 1, and minus log(1/|z−x_i|) if i ≥ 1. As in Section 7 the logarithmic terms contribute at most CL to the integral. So 𝒟_m(x_0) ≤ (1−s)H_m+CL. Now (8.5) gives H_m ≤ (1−s)H_m+CL, i.e. H_m ≤ CL.

**(e) End of the proof.** For |z−x_k| = δ, |w_n(z)| ≥ e^{−H_n}‖w_n‖_K, and w_n/(·−x_k) has no zeros in D(x_k,δ), so |w_n′(x_k)| ≥ e^{−H_n}‖w_n‖_K. For z ∈ K with |z−x_i| < δ, h_n(z) ≤ H_n+log(δ/|z−x_i|) by the maximum principle; this gives the bound for |w_n(z)|. Λ_n ≤ Σ_k‖w_n/(·−x_k)‖_K/|w_n′(x_k)| ≤ Cn^C. Finally n log cap K = ∫V_ndμ ≥ M_n−H_n−Σ_i∫_{|z−x_i|<δ}log(δ/|z−x_i|)dμ(z) ≥ M_n−CL, since μ(D(x,r)) ≤ Cr^b. ∎

*Remark.* The constant depends on F: if F contains a point close to a vertex c ∉ F, ρ_1 has to be small. So the theorem does not contradict 10.1: an L-shaped polygon with a small open subarc removed is a polygonal arc, and the constant for it tends to ∞ when the subarc shrinks.

---

## 9. All regular sets, in particular all uniformly perfect sets

In this section K is an arbitrary regular compact set, diam K = 1, 0 ∈ K; Ω is the unbounded component of ℂ∖K, g its Green function with pole at ∞ (g = 0 on ℂ∖Ω), μ the equilibrium measure, so Δg = 2πμ. As in [AN] let G(d) := max{g(z): dist(z,K) ≤ 2d}. (x_j) is an arbitrary τ-Leja sequence of K, 0 < τ ≤ 1; nodes inside the outer boundary are allowed.

> **Theorem 4.** There is a constant C = C(τ), which does not depend on K, with the following property. Let n ≥ 2, 0 < d ≤ 1 and nG(d) ≤ 1, and put l := log(en/d). Then
> 1. |w_n′(x_k)| ≥ e^{−Cl⁸}‖w_n‖_K for all k < n;
> 2. |w_n(z)| ≥ e^{−Cl⁸}·min(1, dist(z,{x_0,…,x_{n−1}}))·‖w_n‖_K for all z ∈ K;
> 3. Λ_n ≤ e^{Cl⁸}.

> **Corollary 5.** If the outer boundary of K is uniformly perfect, or more generally if g(z) ≤ A dist(z,K)^b near K, then Λ_n ≤ exp(C log⁸n) and |w_n′(x_k)| ≥ ‖w_n‖_K exp(−C log⁸n) for n ≥ 3, k < n, with C depending only on A, b and τ (diam K = 1).

(For the corollary take d = cn^{−1/b}; uniformly perfect sets satisfy the hypothesis by Carleson–Totik, see the sheet.) For these K the sheet has exp(C√n log n), and exp(C log^C n) only if μ is doubling and the nodes lie on the outer boundary; it states that no bound exp(C log^C n) is known without the doubling hypothesis. For K ⊂ ℝ Theorem 1 of [AN] gives more: Λ_n ≤ 2n[d^{−1}e^{nG(d)}]^{9/8}. The proof follows the proof of the doubling case on the sheet; Step 4 is new and replaces the use of the doubling property. The exponent 8 is not optimized.

*Notation.* B(a,r) are open discs; C, c > 0 depend only on τ. Brownian motion runs on the Riemann sphere ℂ̂; G_W is the Green function of a domain W ⊂ ℂ̂. Let δ := c_τ d n^{−3} with a small constant c_τ. Then ng ≤ 1 at distance ≤ 9δ from K, and log(1/δ) ≤ Cl. If p is a polynomial of degree ≤ n and |p(x)| ≥ σ‖p‖_K, x ∈ K, σ ∈ {τ,1}, then |p| ≤ e‖p‖_K on B(x,d) (Bernstein–Walsh), so |p(z)−p(x)| ≤ 2e‖p‖_K|z−x|/d there (Schwarz lemma), and |p| ≥ (σ/2)‖p‖_K on B(x,8δ). With p = w_j, x = x_j (1 ≤ j < n) we get
 (9.1) |w_j| ≥ (τ/2)‖w_j‖_K on B(x_j,8δ), and |x_i−x_j| > 8δ for i ≠ j.
For m ≤ n let h_m := log‖w_m‖_K + mg − log|w_m| ≥ 0 on ℂ; Δh_m = 2π(mμ−ν_m), ν_m the counting measure of x_0,…,x_{m−1}. Let H be the supremum of h_m(z) over all m ≤ n and z ∈ ℂ with |z−x_i| ≥ δ for all i < m. We show H ≤ Cl⁸.

*Step 0 (reduction).* H ≤ 3 + max h_m(z_0), where the maximum is over 1 ≤ m ≤ n, i < m and |z_0−x_i| = 3δ. Indeed h_m is subharmonic on ℂ̂ off the nodes, so H is attained with |z−x_i| = δ for some i. The function u := log|w_m/(·−x_i)| is harmonic in B(x_i,8δ), so u(z) ≥ u(z_0) for some z_0 with |z_0−x_i| = 3δ, and h_m(z) ≤ log‖w_m‖_K+1−log δ−u(z_0) ≤ 1+log 3+h_m(z_0).

*Step 1 (windows).* Let r_* := d/e. There is L = C_1(H+1) such that for 0 ≤ s < t ≤ n, z ∈ ℂ, r ≥ r_*/8 the number N_{s,t}(z,r) of the i ∈ [s,t) with x_i ∈ B(z,r) satisfies
 (9.2) N_{s,t}(z,r) ≤ (t−s)μ(B(z,3r)) + L, N_{s,t}(z,3r) ≥ (t−s)μ(B(z,r)) − L.
For this integrate 2π(ν_t−ν_s−(t−s)μ) = Δ(h_s−h_t) against a smooth function between the indicators of B(z,r) and B(z,3r) with Laplacian ≤ C/r². Near a node, h_m(y) ≤ H+log(δ/|y−x_i|) for |y−x_i| < δ (maximum principle), and nδ² ≤ r_*². Moreover
 (9.3) μ(B(z,ϱ)) ≤ 1/n for z ∈ ℂ, ϱ < r_*.
Indeed, if a ∈ K ∩ B(z,ϱ), then ∫_0^{2d}μ(B(a,t))dt/t is the mean of g over the circle |w−a| = 2d, so it is ≤ G(d) ≤ 1/n, and hence μ(B(z,ϱ)) ≤ μ(B(a,2d/e)) ≤ 1/n.

*Step 2 (descent).* Let m ≤ n, |z_0−x_{i_0}| = 3δ for some i_0 < m, and ζ ∈ K with |w_m(ζ)| = ‖w_m‖_K. Then |w_m| ≥ ½‖w_m‖_K on B(ζ,8δ), so |ζ−x_i| > 8δ for i < m; and if |z_0−ζ| < 2δ, then h_m(z_0) ≤ 2. Otherwise, for −1 ≤ j < m let W_j be the complement in ℂ̂ of the closed δ-discs about ζ and about x_i, j < i < m. For z ∈ ℂ put G_j(z) := G_{W_j}(z,x_j), and G_j(z) := 0 if z ∉ W_j. *Then*
 (9.4) h_m(z_0) ≤ 2 + (3+log(1/τ)) Σ_{j<m}G_j(z_0).
Let X_j be the point where Brownian motion from z_0 leaves W_j (one path for all j). The function log|z−x_j| + G_{W_j}(z,x_j) − G_{W_j}(z,∞) is bounded and harmonic in W_j, so E log|X_j−x_j| ≤ log|z_0−x_j| + G_j(z_0). If X_{j−1} ≠ X_j, then |X_{j−1}−x_j| = δ. This has probability ≤ G_j(z_0), since G_{W_j}(·,x_j) ≥ log 7 > 1 on this circle. In this case |w_j(X_{j−1})| ≥ (τ/2)‖w_j‖_K if j ≥ 1, and always |w_j(X_j)| ≤ e‖w_j‖_K. So E log|w_j(X_j)| ≤ E log|w_j(X_{j−1})| + (1+log(2/τ))G_j(z_0) for j ≥ 1. With w_{j+1} = (·−x_j)w_j, w_0 = 1 and |w_m(X_{m−1})| ≥ ½‖w_m‖_K, summation over j gives (9.4).

*Step 3 (squares).* For every z with |z| ≤ 2 and distance ≥ 2δ from ζ and from all x_i (i < m)
 (9.5) Σ_{j<m}G_j(z)² ≤ C l².
Let γ_j := lim_{w→z}(G_{W_j}(w,z)+log|w−z|). Then γ_j−γ_{j−1} is the integral of G_{W_j}(·,z) over the circle |w−x_j| = δ against the harmonic measure of W_{j−1} seen from z. On this circle G_{W_j}(·,z) ≥ ⅓G_j(z) (Harnack in B(x_j,2δ)). The harmonic measure of the circle is ≥ cG_j(z)/l, because G_{W_j}(·,x_j) ≤ Cl on it (compare with the complement of the disc about ζ). So G_j(z)² ≤ Cl(γ_j−γ_{j−1}), and γ_{m−1} ≤ Cl, γ_{−1} ≥ log δ.

*Step 4 (blocks).* For k ≥ 0 let J_k := {j < m: 2^k ≤ m−j < 2^{k+1}}. **Claim:** Σ_{j∈J_k}G_j(z_0) ≤ Cl³(L+1)^{1/2} for every k and every z_0 as in Step 2.
If 2^{k−1} < L+1, then |J_k| ≤ 2(L+1), and the claim follows from (9.5) and the Cauchy–Schwarz inequality. Let 2^{k−1} ≥ L+1 and J_k ≠ ∅; then |J_{k−1}| = 2^{k−1} ≤ n/2. Let U be the complement of the closed δ-discs about the x_i, i ∈ J_{k−1}; so W_j ⊂ U for j ∈ J_k. Put
 r(z) := inf{ϱ > 0: 2^{k−1}μ(B(z,ϱ)) ≥ L+1}.
Then r(z) ≤ |z|+1, and r(z) ≥ r_* by (9.3). By (9.2):
 (a) B(z,r(z)/4) contains at most 2^kμ(B(z,3r(z)/4))+L ≤ 3L+2 of the nodes x_j, j ∈ J_k;
 (b) the closed disc of radius 3r(z) about z contains a node x_i with i ∈ J_{k−1}.
*Stages.* For |z| ≤ 2 let D_z := B(z,R(z)), where R(z) ∈ [r(z)/8,r(z)/4] is chosen such that the circle ∂D_z has distance ≥ 2δ from ζ and from all x_i, i < m (possible, as nδ is much smaller than r_*). For |z| > 2 let D_z := {|w| > 3/2}∪{∞}. Let σ_0 := 0, Z_i := B_{σ_i}, B_0 = z_0, and let σ_{i+1} be the first time after σ_i when the Brownian motion B leaves D_{Z_i}. Let T_U and T_{W_j} be the exit times of U and W_j. The formula G_W(z,x) = G_{W∩D}(z,x)+E_z[G_W(B_{σ},x); σ < T_W], σ the exit time of an open set D ∋ z, and iteration give for j ∈ J_k
 G_j(z_0) = Σ_{i≥0}E[G_{W_j∩D_{Z_i}}(Z_i,x_j); σ_i < T_{W_j}] ≤ Σ_{i≥0}E[G_j(Z_i)1{x_j ∈ D_{Z_i}}; σ_i < T_U].
(The remainder E[G_j(Z_N);σ_N < T_{W_j}] tends to 0, because G_j(Z_N) ≤ Cl and P(σ_N < T_U) → 0 by (9.6).) For |Z_i| > 2 no node is in D_{Z_i}. For |Z_i| ≤ 2, (a), (9.5) and the Cauchy–Schwarz inequality give Σ_{j∈J_k}G_j(Z_i)1{x_j∈D_{Z_i}} ≤ (3L+2)^{1/2}Cl. Hence
 Σ_{j∈J_k}G_j(z_0) ≤ Cl(L+1)^{1/2}·E#{i: σ_i < T_U},
and the claim follows from
 (9.6) E#{i ≥ 0: σ_i < T_U} ≤ Cl².
*Proof of (9.6).* Let 𝒯 := {x_i: i ∈ J_{k−1}} and Λ_1 := log(4/δ) ≤ Cl. The function F(s) := s(2Λ_1−s) is concave and increasing on [0,Λ_1]; put F := Λ_1² on [Λ_1,∞). For a ∈ 𝒯 let f_a(w) := F(log(|w−a|/δ)) for |w−a| ≥ δ, and f := min_{a∈𝒯}f_a on Ū. So 0 ≤ f ≤ Λ_1², and for |w| ≤ 3, |w−a| > δ
 ½Δf_a(w) = ½F″·|w−a|^{−2} = −|w−a|^{−2}.
*Interior stages.* Let |z| ≤ 2 and let a be a point of 𝒯 nearest to z. By (b), |w−a| ≤ 3r(z)+r(z)/4 ≤ 4r(z) for w ∈ D_z. Let σ be the exit time of D_z for the Brownian motion started at z, and p_h(z) := P_z(T_U < σ). Itô's formula gives
 E_zf(B_{σ∧T_U}) ≤ E_zf_a(B_{σ∧T_U}) ≤ f_a(z) − (4r(z))^{−2}E_z[σ∧T_U], f_a(z) = f(z).
Here E_zσ = ½R(z)², and E_z[σ−T_U; T_U < σ] ≤ p_h(z)·2R(z)². So if p_h(z) ≤ 1/8, then E_z[σ∧T_U] ≥ ¼R(z)² ≥ r(z)²/256, and f decreases in the mean by at least c_0 := 2^{−12}.
*Exterior stages.* Let |z| > 2 and σ the exit time of {|w| > 3/2}∪{∞}, a as before. Then E_zlog|B_σ−a| ≤ log|z−a|, because log|·−a| is harmonic in this domain up to a positive pole at ∞. As F is concave and increasing, E_zf(B_σ) ≤ E_zf_a(B_σ) ≤ f_a(z) = f(z).
So Σ_iP(σ_i < T_U, |Z_i| ≤ 2, p_h(Z_i) ≤ 1/8) ≤ f(z_0)/c_0 ≤ Cl². Moreover Σ_iP(σ_i < T_U, |Z_i| ≤ 2, p_h(Z_i) > 1/8) ≤ 8Σ_iP(σ_i < T_U < σ_{i+1}) ≤ 8. Finally, a stage with |Z_i| > 2 is followed by a stage with |Z_{i+1}| = 3/2. This proves (9.6). ∎(Claim)

*Step 5 (end).* There are at most 2l+1 nonempty blocks J_k. By (9.4) and the claim, h_m(z_0) ≤ 2+Cl⁴(L+1)^{1/2} ≤ Cl⁴(H+1)^{1/2}, and Step 0 gives H ≤ Cl⁴(H+1)^{1/2}, i.e. H ≤ Cl⁸. For |z−x_k| = δ we have |w_n(z)| ≥ e^{−H}‖w_n‖_K, and w_n/(·−x_k) has no zero in B(x_k,δ); so |w_n′(x_k)| ≥ δ^{−1}e^{−H}‖w_n‖_K. Part 2 is the definition of H if |z−x_i| ≥ δ for all i, and follows from h_n(z) ≤ H+log(δ/|z−x_i|) if |z−x_i| < δ. By the maximum principle ‖w_n/(·−x_k)‖_K ≤ eδ^{−1}‖w_n‖_K. Hence Λ_n ≤ ne^{1+H}. ∎

*Remarks.* 1. With H ≤ Cl⁸, (9.2) says: for every uniformly perfect K the nodes of every window [s,t) are distributed like (t−s)μ up to an error C log⁸n, at all scales r ≥ cn^{−1/b}. 2. Where doubling was used before: to show that the nodes of J_k which matter lie in one disc about z_0 with polylogarithmically many nodes. For general μ they may lie in many places, each of which is reached with small probability. What counts is only that one *stage* sees at most 3L+2 nodes of J_k, and that there are on average O(l²) stages before a node of J_{k−1} is met, because from every point z there is such a node at distance ≤ 3r(z); see the superharmonic function f in the proof of (9.6). 3. As in 10.3, the Leja property is used only in the form |w_j(x_j)| ≥ τ‖w_j‖_K.

---

## 10. Remarks and limits

**10.1. Re-entrant corners.** Let Γ be a Jordan polygon and c a corner with interior angle > π, i.e. the angle θπ of Ω at c satisfies θ < 1. *Then Lemma 6 is false at c for small ε_0.* The equilibrium measure μ has a density ≍ |x−c|^{1/θ−1} on Γ near c, so ∫|x−c|^{-1}dμ < ∞. For x_0, Y ∈ Γ, ∫log|x−Y|dμ(x) = log cap K. Hence ∫N dμ ≥ 0 for the function N of Lemma 6 (it is 0 for η = 0), while N ≤ ε_0/|x−c| and N ≤ −Q for |x−c| ≥ r_c would give ∫N dμ ≤ ε_0∫|x−c|^{-1}dμ − Qμ(|x−c| ≥ r_c) < 0 for small ε_0. In Lemma 3 the measure ξ′ = μ is an obstruction. So near re-entrant corners two near references and far references of small weight cannot make all costs ≤ 0. This is a limit of the method; no lower bound for Λ_n follows. For such polygons the bounds exp(C log^C n) of the sheet and exp(C log⁸n) of Theorem 4 are the best known ones. `code_A/lp_vertex.py` shows the same: the linear programme for λ is feasible at a corner of the square and infeasible at the re-entrant corner of an L-shape.

**10.2. Every other point of a Jordan polygon.** Lemma 7(b) and Proposition 9 with ρ(y) ≥ ρ_1 hold for every Jordan polygon, also with re-entrant corners. So for every Jordan polygon and every ρ_1 > 0 there is s > 0 such that h_m(y) ≤ (1−s)H_m+C(1+ℓ)²log n for all good y at distance ≥ ρ_1 from the vertices: if H_m is large compared with log n, it is attained near a re-entrant corner.

**10.3. What the proofs use.** The Leja property is used only at the switches, in the form |w_j(x_j)| ≥ τ max_Γ|w_j|, for one m at a time. So the estimates hold for all sequences with this property, whatever the order of the nodes. The constant in Theorems 1 and 3 is H_m ≤ C(Γ)(1+log(1/τ))²log n.

**10.4. Consistency.** For K = [−1,1] and for the circle the theorem is contained in [AN] and in the results of the sheet. The lower bound of Pouchol (limsup Λ_n(W_n/n)^{1/2} > 0) does not contradict it. The Key Lemma for separated points is false on the closed disc; the proof here does not bound I_τ, because the far references are not nodes.

---

## 11. Checks and numerics

- Lemma 1(i): e^{1/5}+log(e^{1/5}−1) = −0.28637, 0.286·e^{-2/5} = 0.1917.
- `code_A/lp_scales.py`: linear programme for Lemma 7 on the boundary of the unit square, y = (ρ,0), with N ≤ c_s/(t(t+ρ)) on the side of y and N ≤ −1/t² on the other sides; the atoms of λ may have distance ≥ ρ·lo from y, and the inequalities are tested on a finer grid. For ρ = 0.5 it is feasible for c_s = 0.4 and 0.35 (lo = 10^{-3}), 0.3 (lo = 10^{-4}), 0.25 (lo = 10^{-6}), and infeasible for larger lo. This is what the duality argument predicts: for every c_s > 0 there is a λ, but λ has atoms at many scales near y, and |λ| grows very fast for c_s → 0. So the constant C of the proof is finite but very large. [numerical]
- `code_A/descent_check.py`: the descent of Section 6 on the boundary of the unit square with λ from the linear programme, for τ-Leja sequences with τ = 1, 0.3, 0.1 (random and adversarial choices), m = 400, y at distance 0.5, 0.2, 0.05 from the corner. In all 12 runs all costs outside the switching interval are negative and (6.1) holds, often with a small margin (for example 2.04 ≤ 2.08). [numerical]
- `code_A/lp_vertex.py`: linear programme for Lemma 6: feasible for a corner of the square for ε_0 = 0.3, 0.05, 0.01, infeasible for the re-entrant corner of an L-shape. [numerical]
- `code_A/leja_shapes.py`: D_n := max_{m≤n}max_{k<m}log(‖w_m‖/|w_m′(x_k)|) for Leja sequences (τ = 1, one random starting point) on grids with 24000 points (Cantor dust: 4096 points). For n = 1600: square 0.61, L-shape 1.80, 10-gon with 5 re-entrant corners (star) 1.76, Koch snowflake (level 4) 0.91, letter T 1.07, four nested circles with small gaps 4.84 (here D_n ≈ 0.66 log n for 50 ≤ n ≤ 1600); Cantor dust 1.28 for n = 800. So polynomial growth is plausible for all these sets, and the true growth is much smaller than the bounds proved here. [numerical]
- `code_A/greedy_network.cpp`, `greedy_grid.cpp`, `adversary_grid.cpp`, `climb_network.cpp`: an abstract model of the general problem, a symmetric Green kernel on a weighted network with a greedy (or adversarial, up to an additive tolerance) choice of the nodes; the question is whether the depth stays bounded by a multiple of the largest effective resistance R_max. Hill climbing over the weights gives depth/R_max ≤ 1.31 for the greedy rule (12 and 24 sites, 6×6 torus). With an adversarial tolerance tol on three-dimensional tori of side 6, 8, 10 depth/(R_max+tol) is 2.31, 2.65, 2.89 for tol = 1 and 1.24, 1.39, 1.45 for tol = 0.2 (1.51 for side 12). So no mechanism for superpolynomial growth was found. [numerical]
- Known values (sheet, `leja-complex-5`): D_n ≤ 1.4 for n ≤ 1000 on the square.

---

## 12. Bearing on the question, and what stays open

The sheet asks for polynomial growth of Λ_n for Leja and τ-quasi Leja sequences on uniformly perfect K ⊂ ℂ, for rates on regular K, and for a substitute for the Key Lemma.
- Theorems 1 and 3 give polynomial growth for all K whose outer boundary is a finite disjoint union of piecewise C^{1,1} curves with convex corners and piecewise C^{1,1} arcs without cusps, for Leja sequences and for τ-Leja sequences on the outer boundary; by Theorem 1′ all τ-Leja sequences are covered if the outer boundary consists of convex polygons and polygonal arcs. The items "boundary of a square" and "bent segment with 0 < β < 3π/4" of the list "Still open" are settled. The substitute for the Key Lemma is Lemma 8 with the reference measures of Section 5.
- Theorem 6 gives polynomial growth also for all K whose outer boundary is a uniformly perfect subset of such curves (known before on lines, circles and convex arcs of turning ≤ π/4), for example for Cantor sets on the sides of a square or on a polygonal arc.
- Corollary 5 gives Λ_n ≤ exp(C log⁸n) for every uniformly perfect K. It settles the item "nor is a bound Λ_n ≤ exp(C log^C n) without the doubling property" of the list; it replaces (rate) for these K, removes the doubling hypothesis in (doubling), and allows τ-Leja sequences with nodes inside the outer boundary.
- Theorem 4 gives a rate for every regular K: log Λ_n ≤ C(τ)log⁸(en/d) for every d with nG(d) ≤ 1. For K ⊂ ℝ, [AN, Theorem 1] is better.

**Open:** polynomial growth for general uniformly perfect K, i.e. |w_n′(x_k)| ≥ n^{-C}‖w_n‖_K; Jordan polygons with a re-entrant corner; corners of opening 0 (cusps); branch points (letter T); polynomial growth for τ-Leja sequences (τ < 1) with nodes inside a curved outer boundary (known for the disc, and here for convex polygons); explicit exponents. No example with superpolynomial growth is known.

---

## 13. Literature

- *Read:* [AN] (statement of the Key Lemma, Separation Lemma, Elementary Inequality 1, through the reports of this project); the sheet N162; the reports `leja-smooth-curves`, `leja-complex-5` (constructor_A, constructor_A2). In constructor_A2, Section 4, the route "extra references with small weights elsewhere could cancel this, but in an arbitrary configuration such references need not exist" is rejected; here the far references are fixed points of Γ, not nodes, and the missing information about |w_m| there is absorbed by H.
- *Searches on 29 December 2026* (web; "Lebesgue constants, Leja points, complex plane, polygon, corners, uniformly perfect, 2020-2026", "greedy energy sequences, Green kernel, effective resistance"): V. Totik, J. Approx. Theory 287 (2023), 105863 (subexponential growth, no rate); C. Pouchol, arXiv:2607.01836 and hal-05676129v2 (2026; lower bound for all K, better exponents on the real line, polynomial bounds only for K ⊂ ℝ; states that an extension to K ⊂ ℂ requires significantly new ideas); arXiv:2311.06511 (numerical Lebesgue constants of discrete Leja points on polygons and piecewise smooth curves, no bounds). On greedy sequences: S. Steinerberger's papers (arXiv:1902.03269, 1908.11228); Bilyk, Kryvonos, Matzke, Saff, arXiv:2604.14326 (greedy Riesz and Green energy on spheres); Denktaş, arXiv:2612.03754 (Bernoulli kernel on the circle); a preprint of December 2026 on greedy points on compact surfaces (doi 10.5281/zenodo.25558934: the mean over k < n of the maximal depth is log n/(8π)+O(1)). None of them bounds Lebesgue constants of Leja points on sets with corners or on general uniformly perfect sets.
- *Verdict:* Theorems 1, 1′, Corollary 2, Theorem 3, Theorem 6, Theorem 4, Corollary 5: NEW AS FAR AS WE CAN TELL. (For smooth outer boundaries Theorem 3 is result (b) of the sheet, with a different proof. For K ⊂ ℝ Theorem 4 is weaker than [AN].)
- *Credit.* The switching of references and Elementary Inequality 1 (Lemma 1(i)) are from [AN]; two references with balanced weights are in [AN], in C. Pouchol, arXiv:2607.01836, and in `leja-smooth-curves`. New here: far references of weight O(ab) that are chosen by duality and make all costs ≤ 0, and the absorption of the unknown depth at the references. In Section 9 the reference points distributed by harmonic measure, (9.4), (9.5) and the way to bound H in terms of itself are from the doubling case on the sheet (`leja-complex-5`); new is Step 4, the decomposition into stages, which works without doubling.

---

## 14. Where an auditor should attack

1. Lemma 5, Step 2 (positivity of u in the two sectors) and the compactification at infinity (the values f(∞_i)).
2. Lemma 7(a): the order of the constants λ̃ → C_5 → ε_0 → (λ_c,η_c) → ρ_1, and the two cases.
3. Lemma 4: the passage to the limit η → 0 and the use of Lemma 3 with ∫|x−p|^{-1}dξ′ < ∞.
4. Section 5: the balance αa = βb is not disturbed by λ′ (the mass on λ′ is taken from both near references proportionally), monotonicity and slack.
5. Lemma 8: only the inequality V_j(z) ≤ V_j(x_j)+ℓ for z ∈ Γ is used at a switch.
6. Proposition 11: all references of the initial measures are good points, so that h_m ≤ H_m there; the case distinction near the vertices.
7. Section 8: (8.1) for C^{1,1} curves; the cone approximation in 8.4; closed curves with exactly one corner.
8. Section 7′: the estimate (7.4) of N at interior points close to Γ, and the case (B2); (C) for vertices. Section 8′: the initial references may lie in Γ∖F, where only h_m ≤ H_m is known, with H_m the supremum over the whole plane; (8.5).
9. Section 9, Step 4: the formula for G_j(z_0) as a sum over stages; the estimate (9.6) of the number of stages (the superharmonic function f, and the stages in which U is left with probability > 1/8); the use of (9.5) for the random starting points Z_i (they have distance ≥ 2δ from all nodes); (9.3) for regular K.

---

## 15. Proposed sheet text (LaTeX)

```latex
\item\label{it:corners} \textbf{Piecewise smooth outer boundaries without re-entrant corners.} \emph{Let the outer boundary $\Gamma$ of $K$ be a finite union of pairwise disjoint Jordan curves and
arcs, each composed of finitely many $C^{1,1}$ arcs that meet at angles in $(0,\pi)$; for the closed curves let these be the interior angles, so that all corners are convex. Let $x_j\in\Gamma$ for all $j\ge1$; for $\tau=1$ this is
automatic. Then there is $C$, depending only on $K$ and $\tau$, such that for all $n\ge2$}
\[
\Lambda_n\le Cn^C,\qquad|w_n'(x_k)|\ge\frac{\|w_n\|_K}{Cn^C}\quad(0\le k<n),\qquad\|w_n\|_K\le Cn^C(\operatorname{cap}K)^n.
\]
This applies to the boundary of a square and the closed square, to every convex polygon, to every polygonal arc, in particular to all bent segments $[e^{i\beta},0]\cup[0,1]$ with $0<\beta<\pi$, and
to finite disjoint unions of such sets. If $\Gamma$ consists of convex polygons and polygonal arcs, the condition $x_j\in\Gamma$ is not needed. More generally, the outer boundary of $K$ may be
any uniformly perfect subset $F$ of a finite union $\Gamma$ of disjoint piecewise $C^{1,1}$ Jordan curves and arcs without cusps, if the closed curves contained in $F$ have only convex corners
\textup{(}$x_j\in F$ for $j\ge1$, $C$ depends on $K$, $\Gamma$ and $\tau$\textup{)}; for example, every uniformly perfect subset of the boundary of a convex polygon or of a polygonal arc.
```

*Proof in brief.* Let $h=\log(\|w_m\|_K/|w_m|)$ on $\Gamma$ and $H$ its maximum over the points of $\Gamma$ that are not too close to a node. For $y$ on a side of $\Gamma$ one goes down in the index with a reference *measure* $(1-ab|\lambda|)(\frac b{a+b}\delta_{y-a}+\frac a{a+b}\delta_{y+b})+ab\lambda$; the two near references are moved to nodes that come closer to $y$, as in \cite{AN}. The cost of a node $x$ is $\int\log|x-z|\,d\pi(z)-\log|x-y|$. The two near references give a cost $\le-c\,ab/|x-y|^2$ on the side of $y$, but only $\le ab/(2|x-y|^2)$ elsewhere. The fixed measure $\lambda\ge0$ on $\Gamma$ is chosen such that all costs outside $(y-e^{-1/5}a,y+e^{-1/5}b)$ are $\le0$. By linear duality it exists unless there is a measure $\xi\ne0$ on $\Gamma$ with $\int|x-y|^{-1}d\xi<\infty$ whose potential $\int\log|x-\cdot|\,d\xi$ is minimal over $\Gamma$ at $y$; by the minimum principle it is then minimal over $\mathbb C$ at $y$, and Hopf's lemma in the exterior domain gives a contradiction, since the exterior angle at $y$ is at least $\pi$. Near a vertex the same is done on the limiting cone, and at a vertex with one reference on each side. So the total cost is $O(\log n)$. Nothing is known about $h$ at the references, but $h\le H$ there, and a fixed part $s$ of the initial mass can be put at the point where $|w_m|$ is maximal, or on the way to it at the nearest vertex. This gives $H\le(1-s)H+C\log n$.

```latex
\item\label{it:general} \textbf{All regular sets, all uniformly perfect sets.} \emph{For every $\tau\in(0,1]$ there is $C$ such that for every regular compact $K\subset\C$ with
$\operatorname{diam}K=1$, every $\tau$-Leja sequence of $K$ \textup{(}points inside the outer boundary are allowed\textup{)}, all $n\ge2$ and all $\delta\in(0,1]$ with $nG(\delta)\le1$}
\[
\Lambda_n\le\exp\Bigl(C\log^8\frac{en}\delta\Bigr),\qquad|w_n'(x_k)|\ge\|w_n\|_K\exp\Bigl(-C\log^8\frac{en}\delta\Bigr)\quad(0\le k<n).
\]
So for every uniformly perfect $K$ there is $C$, depending only on $K$ and $\tau$, with
\[
\Lambda_n\le\exp(C\log^8n),\qquad|w_n'(x_k)|\ge\|w_n\|_K\exp(-C\log^8n)\qquad(n\ge3,\ 0\le k<n).
\]
For these $K$ this improves (\ref{it:rate}), and in (\ref{it:doubling}) it removes the hypothesis that $\mu$ is doubling and the restriction on the points $x_j$. The window estimate
\eqref{eq:window} holds for every uniformly perfect $K$ with the error $C\log^8n$.
```

*Proof in brief.* The proof of (\ref{it:doubling}) is used up to \eqref{eq:squares}, with discs of radius $r_0=c\,\delta n^{-3}$; let $l=\log(en/\delta)$ and let $H$ be the supremum of $h_m$ off these discs. The use of the doubling property in Step 4 is replaced as follows. Fix a block $J_k$ and let $U$ be the complement of the discs about the nodes $x_i$, $i\in J_{k-1}$. With $L=C(H+1)$ let $r(z)$ be the infimum of all $\rho$ with $2^{k-1}\mu(B(z,\rho))\ge L+1$. By Step 1, $B(z,r(z)/4)$ contains at most $3L+2$ of the nodes $x_j$, $j\in J_k$, and some $x_i$ with $i\in J_{k-1}$ has distance at most $3r(z)$ from $z$. Cut the Brownian path into stages: a stage that starts at $z$ ends when the path leaves a disc about $z$ with radius between $r(z)/8$ and $r(z)/4$. By \eqref{eq:squares}, applied at the starting point of the stage, and the Cauchy--Schwarz inequality, one stage contributes at most $C(L+1)^{1/2}l$ to $\sum_{j\in J_k}G_j(x_j)$. The mean number of stages before the path leaves $U$ is at most $Cl^2$: let $f$ be the minimum over $i\in J_{k-1}$ of $s_i(2\Lambda-s_i)$, where $s_i=\log(|z-x_i|/r_0)$ and $\Lambda=\log(4/r_0)$ is the largest value of $s_i$ that matters. Since the Laplacian of $s_i(2\Lambda-s_i)$ is $-2|z-x_i|^{-2}$ and the nearest $x_i$ has distance at most $3r(z)$, the mean of $f$ decreases in each stage by at least a positive constant, except in the stages in which the path leaves $U$ with probability larger than $1/8$, of which there are on average at most $8$; and $0\le f\le\Lambda^2\le Cl^2$. Summation over the $O(l)$ blocks gives $H\le C+Cl^4(H+1)^{1/2}$, that is, $H\le Cl^8$.

---

**Versions.** First complete version (Theorems 1, 3) 11:08 PT; Theorem 4 (Section 9) 13:06; Theorem 1′ (Section 7′) 13:29; new proof of (9.6) 13:35; Theorem 6 (Section 8′) 14:05.
