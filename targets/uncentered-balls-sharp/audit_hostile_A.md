Curated by Paata Ivanisvili

# Hostile audit A: `targets/uncentered-balls-sharp` (problem N029, question (a) for Euclidean balls)

22 December 2026, PT. Audited versions: `constructor_A.md` md5 e0cdf71e28cef33aaa24694a3c6dd682 (01:07 PT; it differs from the version that I read first, md5 8ee3c7cb52fe09b71a6939fafdad36af, in one number of §8, remark 4: 0.69 instead of 0.80, confirmed by my rerun); addendum `constructor_A2.md` md5 7eb73422a369abc922113f2908ff5b3a. Report complete at 01:37 PT. No `blind_*` file was opened. Read for this audit: the sheets N029, N024; `paper/uncentered-maximal-dimension` (version 5.1), `paper/maximal-lower-bound`; the source [IJN] = Ivanisvili–Jaye–Nazarov, arXiv:1602.05895 (complete); Lerner, arXiv:2601.19272 (complete); Pan–Dong, arXiv:2210.00526 (Sections 1, 3).
Code and outputs: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Lemma 1 (finite sets: the solid angles add up to one) | **VALID** | new as far as I can tell |
| Lemma 2 (approximation) | **VALID** | – |
| Theorem 1 (every bounded open set is a fractional disjoint union of balls that touch its complement) | **VALID** | new as far as I can tell |
| Theorem 2 (∫_{Mf>t} f ≤ t·\|{Mf>t}\| for balls, every n) | **VALID** | new for n ≥ 2 as far as I can tell; n = 1 is the rising sun lemma |
| Theorem 3(a), (b) (the constants p/(p−1) and 1/t for balls, every n) | **VALID** | new for n ≥ 2 as far as I can tell; n = 1: Lerner 2010 (lower bound), N024 (sharpness) |
| Theorem 3(c) (upper bounds for every body K) | **VALID** | elementary; the functions are those of dimension one, see F3 |
| §8, remarks 1, 2, 4 | correct | – |
| §8, remark 3 (hyperbolic space) | correct (checked, see 2.6), but only outlined; not for the sheet | – |
| Theorem A2.1 (weak type (1,1) with constant one for averages over maximal inscribed balls) | **VALID** | new as far as I can tell |
| Theorem A2.2, Corollary A2.3 (gain c/(𝒲²p) for every body, p ≥ 3) | **VALID** | new as far as I can tell; minor |
| "Conjecture c_ball(n,p) → ∞ is false" | correct | – |

I tried to break every step and found no gap. The result is correct, short and complete. All fixes (Section 7) concern scope, credits and wording. Section 3 contains a shorter proof of Theorem 2 (author: the auditor): it follows in three lines from Theorem A2.1. I recommend it for the sheet and for a paper.

## 2. The proofs, line by line

**2.1 Lemma 1.** Correct.
- The formula for T_z; Borel measurability; B_z(ω) ∩ Z = ∅ because dist(z+τω,Z) = τ on [0,T_z) and by continuity at T_z.
- (i) V is open, convex, bounded; the exit point c(θ) depends continuously on θ, so the sets Θ_z are open. If c(θ) lies in no cell, it is equidistant from y and from two sites z ≠ z'. The bisectors of (y,z) and (y,z') are different hyperplanes that do not contain y; the directions from y to their intersection form a null set. For n = 1 the intersection is empty.
- (ii) Both inclusions are right. The decisive point is c = z+τ₀ω: it lies in the open cell C_z because τ₀ < T_z; the affine functions |x−z'|²−|x−y|² are positive at y and ≥ 0 at c, so [y,c) ⊂ V, and c ∉ V. So c is the exit point of the ray from y in the direction ρ_zω. In the converse direction boundedness of V is used only to exclude T_z = ∞. Without boundedness the same argument gives "≤ 1".
- ρ_z is orthogonal, so σ(Ω_z) = σ(Θ_z).

**2.2 Lemma 2.** Correct. (a) Both uses of the net at the radius 2R are right (B(p,R) ⊂ B(a,ρ); ρ ≤ dist(a,Z_k) ≤ 2R+1/k). (b) holds for every c ∈ C_z ∩ U, so (4.1) needs no further exceptional set. (c) The mass βT_zⁿdσ(ω) of the ray is the volume of the ball, so every (z,ω) enters with the weight dσ(ω); only the part with c ∉ U is missing. That part has τ ≤ 1/k because then c ∈ F and τ = dist(c,Z_k); here |c| ≤ 10R is needed and true. 2T_z > |y−z| ≥ d(y). The estimate holds at *every* point y ∈ U, so Theorem 2 is also true for finite measures in place of f.

**2.3 Theorem 2.** Correct. U = {Mf>t} is open and bounded (compact support); the average over b_k(c) is at most t because its closure contains a point of Z_k ⊂ U^c; that b_k(c) may leave U does no harm, since f ≥ 0 and ∫_U f g_k ≤ ∫ f g_k. Dominated convergence with 0 ≤ g_k ≤ 1 on U. Step 2: Mf_j ↑ Mf, both sides increase. If |{Mf>t}| = ∞, nothing is claimed.

**2.4 Theorem 1.** Correct. m has no mass at radius zero because ρ > dist(c,Z_k) ≥ d(c); the test functions Φ are continuous up to ρ = 0; ∫_{U^c} g_k → 0 because the total mass is |U|. The balls in the support satisfy B(a,ρ) ⊂ U, ∂B ∩ U^c ≠ ∅; that is, ρ = d(a). So Theorem 1 says: there is a finite measure m on U such that ∫ 1{|y−a|<d(a)} |B(a,d(a))|⁻¹ dm(a) = 1 for a.e. y ∈ U.
*Medial axis.* For finite U^c all balls are centred on the walls of the Voronoi cells, that is, on the medial axis. **For general U this is false for the measure constructed here, and in general no measure on the medial axis gives an exact tiling:** in a slab (or a long rectangle), averaged in the direction of the slab, balls centred on the medial axis alone give a coverage proportional to the length of the chord; normalized to total mass |U| it is 0.56 at depth 0.05 and 1.27 in the middle (n = 2). The reason is that Lebesgue measure near a smooth piece of the boundary is not of the form τ^{n−1}dτdσ. In the limit the centres are spread over U (numerically: in a square with two holes the radii have the quantiles 0.05, 0.19, 0.25 at 10, 50, 90 per cent). The report claims only existence, which is right. A later text must not speak of "balls centred on the medial axis".

**2.5 Theorem 3.** Correct.
- Lower bounds: Mf ≥ f a.e., Tonelli, p > 1. For 1_E one takes f = 1_E, t < 1.
- Lemma 3: small bodies trivially; for large ones the sets S ∩ B̄₀ form a compact family (Blaschke; degenerate limits have measure zero), and |S| ≥ κ absorbs the error for arbitrarily large S.
- |E_{j+1}| = θ|E_j| because N_{j+1} is a multiple of γN_j. The order of the choices δ₁,N₁,δ₂,N₂,… is consistent: F_{j−1} is fixed before δ_j and N_j are chosen, and the bound for ‖M^K F_J‖_p uses only the distribution of the F_j. The sum and both limits (J → ∞, then θ → 1) are right; I recomputed them.
- *Consistency.* For J → ∞ the quotient is (1/θ)·(1−θ^p)/(1−θ^{p−1}); the sharp dyadic-type constant of Melas–Nikolidakis–Stavropoulos for N = 1/θ is (1−θ^p)/(1−θ^{p−1}). They agree as θ → 1.
- *No contradiction with the first pass* (every tested family grows with n): there the tested functions have few scales. The scales here depend on n.

**2.6 Remarks of §8.** (1), (2) correct; in (2) {M_λf>t} is open for λ > 0, and M_λ ≤ M₁ gives the upper bound, so continuity at λ = 1 follows. (3): cells and V are star-shaped, the balls B(exp_z τω,τ) increase, both by the triangle inequality; the catching time is unique; the reflection in the bisector is an isometry that exchanges y and z, so its differential is an orthogonal map from T_z to T_y; the points equidistant from y, z, z' lie in a totally geodesic subspace of codimension two that does not contain y. The same works on spheres. (4) The weight w is right: the normal of the bisector at c is ω°−θ°.

**2.7 Open and closed balls.** Irrelevant for the operator: sup over open balls containing x, over closed balls containing x, and over open balls whose closure contains x are equal at every point (enlarge the ball a little). In the proof the closed ball is needed once: the touching point lies on the boundary.

**2.8 Addendum A2.** Correct.
- *A2.1.* In the variable v = volume, {v : Φ(v) > λv} ⊂ (0, λ⁻¹sup Φ). The sets ρ_zA_z(y) are disjoint because the exit point determines z. The limit Z_k ↑ dense in U^c: radii decrease to r_U(c) > 0, averages converge, Fatou.
- *Lemma 2* (coverage ≥ ½): κ = s/R(s) is Lipschitz, 1/R ≥ κ'/(1+κ) also where κ' < 0. *Lemma 3*: standard. 
- *A2.2*: (4.2) holds because the closed body S_{U_t}(c) contains a point where M^Kf ≤ t and its interior lies in U_t. (4.3), the Beta integral, (p−1)(p−2) ≥ (2/9)p² for p ≥ 3, the monotonicity of L in x = 1/(p−2) and the final constants are right. r_{U_t}(c) is continuous in c, monotone and right-continuous in t, hence jointly measurable.
- *A2.3*: Stein–Strömberg's bound O(n log n) is for every norm. Right.
- *A remark that is missing:* 𝒲(K) ≥ 1 for *every* K: take φ = 1 on a bounded U; then 𝒜_Uφ = 1 on U. So max(1,𝒲(K)) = 𝒲(K), **𝒲(ball) = 1 exactly**, and random tests with a few point masses ("never larger than 0.57") do not probe the constant. See also 3.2.

## 3. A shorter proof, and what lies behind it (author: the auditor)

**3.1 Theorem A2.1 implies Theorem 2.** Let 0 ≤ f ≤ N have bounded support, 0 < t < N, U = {Mf>t}, a bounded open set. For c ∈ U the closed ball with centre c and radius d(c) contains a point of U^c, so 𝒜_Uf ≤ t on U. Put φ = (N−f)1_U ≥ 0. The open ball lies in U, so 𝒜_Uφ = N−𝒜_Uf ≥ N−t at every point of U. By Theorem A2.1, for every s < N−t,

  s|U| = s|{c ∈ U : 𝒜_Uφ(c) > s}| ≤ ∫_Uφ = N|U|−∫_Uf.

Let s ↑ N−t: ∫_Uf ≤ t|U|. General f by monotone limits as in §5, Step 2. ∎

So the whole theorem needs only the inequality "Σσ ≤ 1" for finite Z, that is, the disjointness of the sets ρ_zA_z(y); no exact identity, no bounded V, no net with quantitative control, no Lemma 2. The complete proof fits on half a page (Section 8).

**3.2 The same argument for a body K.** If 𝒲(K) = 1, then the level set inequality holds for K with constant one. For cubes and n ≥ 2 it is false (second pass, item (ii) of the sheet). Hence **𝒲([−1,1]ⁿ) > 1 for all n ≥ 2**. This answers a small part of the question in A2; whether sup_n 𝒲([−1,1]ⁿ) is finite stays open.

**3.3 Theorem A2.1 implies Theorem 1** (sketch). For φ ∈ C(Ū) apply A2.1 to φ+const ≥ 0: inf_U𝒜_Uφ ≤ avg_Uφ, and the same for −φ. By the Hahn–Banach theorem the functional avg_U lies in the weak* closed convex hull of the averages over the balls B(c,d(c)), c ∈ U. The limit points are averages over such balls and point masses on ∂U; the latter do not occur because avg_U has no mass on ∂U. So 1_U = ∫|B(c,d(c))|⁻¹1_{B(c,d(c))}dm(c).
So for a body K: 𝒲(K) = 1 ⟹ every bounded open set has an exact fractional tiling by maximal inscribed bodies ⟹ the level set inequality holds with constant one. (I do not claim the converse implications.)

## 4. Numerics (evidence only)

- `identity_cones.py`: Ω_z is a polyhedral cone; its solid angle was computed *exactly* (arcs for n = 2, spherical polygons for n = 3), 400 and 200 configurations, including nearly cospherical, lattice-like and very flat ones: |Σ−1| ≤ 2.6·10⁻¹³ (n = 2), ≤ 1.6·10⁻¹⁵ (n = 3). The description by cones agrees with the definition of B_z(ω) in 11996 random directions.
- `tiling_open_set.py`: a square with two holes, nets of 545, 1824, 6804 points, integration over the centres c instead of the directions: g_k between 0.996 and 1.003 (grid error), always above the lower bound of Lemma 2(c).
- `levelset_plane.py`: Mμ computed exactly for sums of point masses, 24 cases: t|{Mμ>t}|/μ(ℝ²) ≥ 2.04. For A2.1: 300 cases, ratio ≤ 0.50.
- `halo_plane.py`: stripes in the unit square, discs, θ = 0.75, t = 0.78, N = 8, 16, 32, 64: |{M1_E>t}|/|E| = 1.434, 1.381, 1.357, 1.345, decreasing to 1/θ = 1.333, always above 1/t = 1.282. This is the behaviour predicted by Theorem 3(b).
- The constructor's three programs were rerun (other seeds); the numbers in the reports are reproduced (`tiling_identity.py`: 0.984–1.009; `sharpness_1d.py`: 2.02; `weaktype_rays.py`: at most 0.55).

## 5. Which question of N029 is answered

| Part of N029 | Status after this pass |
|---|---|
| (a), λ = 1, balls and ellipsoids | **answered completely**: ε*(n,p,1) = (p/(p−1))^{1/p}−1 for every n ≥ 1, 1 < p < ∞; no dependence on n |
| (a), λ = 1, every body K | the order in n is known: c(p) ≤ ε*_K(n,p,1) ≤ (p/(p−1))^{1/p}−1 with c(p) > 0 (lower bound: item (vii); **the upper bound was on the sheet for cubes only**). Exact value open, in particular for cubes and n ≥ 2: the level set inequality with constant one fails, the constant (p/(p−1))^{1/p}−1 itself is not refuted |
| (a), balls, fixed λ < 1 | the order in n is known: item (viii) and M_λ ≤ M₁ give c(p,λ) ≤ ε*(n,p,λ) ≤ (p/(p−1))^{1/p}−1 for all n. *This consequence is not in the report.* Exact value open |
| (a), cubes (bodies with flat caps), fixed λ < 1, large p | open (a lower bound independent of n) |
| (b), λ → 0 | not touched here |

N029 stays **PARTIAL**.
Other places where the project asked for this: `paper/maximal-lower-bound`, Problem 6.2 ("What is c_K(p) for the Euclidean ball? … we do not even know whether c_K(p) ≤ p/(p−1)"): answered, c_ball = p/(p−1). `paper/uncentered-maximal-dimension`, Conjecture on balls: false; open problem 2 (gain inequality, two-sided coverage): for balls true with c = 1, β = 1.

## 6. Literature

*Nothing equivalent found.* Read or checked: [IJN] (Theorem 1 with the Besicovitch constant; (p/(p−1))^{1/p} for parallelepipeds, "We think that the argument presented in [11] … does not extend to high dimensions"); Lerner, J. Anal. Math. 112 (2010) (n = 1, as quoted in [IJN]); Lerner 2026 (cubes, 1+(1−λ)/(B_nλ)); Pan–Dong 2022 (Theorem 3.6: *if* every set {f>t} has a cover by disjoint balls with average t, then the constant is p/(p−1); Theorem 3.7: radially decreasing functions); Pan 2022 (fixed points);
Melas–Nikolidakis–Stavropoulos, Proc. AMS 141 (2013) (dyadic, sharp constant (N^p−1)/(N^p−N), "no uniform lower estimate"); Melas–Nikolidakis 2017 (local lower bounds, dyadic); Ivanisvili–Zbarsky 2019, Zbarsky 2021, Pérez Lázaro 2020 (centred operator); Korry 2001 and Martín–Soria 2006 (fixed points); Grafakos–Montgomery-Smith 1997 (upper norms; exponential growth for balls); Korenovskyy–Lerner–Stokolos 2005 (rising sun lemma for rectangles; "cubes": impossible); Trotter 1985 (tilings by squares and cubes); Andersen–Young 1984 (as described in the report) and Bennett–DeVore–Sharpley 1981 (reverse inequalities and coverings with constants of order 2^{±n});
Ciccone et al., arXiv:2610.10247 (upper norms); Solyanik estimates (Hagelstein–Parissis; arXiv:2609.07880), which concern the *supremum* of |{M1_E>t}|/|E|. The task names "Ivanisvili–Zonis"; I found no such paper and assume that Ivanisvili–Zbarsky is meant.
*Around the identity:* Sibson's identity for Dirichlet tessellations (1980) and natural neighbour coordinates (inserting y into the Voronoi diagram of Z; weights attached to the faces of the new cell) use the same picture, but not the largest empty balls or the reflection; Muller's walk on spheres and the restricted mean value property (Veech, Hansen–Nadirashvili) use the kernel 𝒜_U, but not the preimage of Lebesgue measure; the geometry of the medial axis (Damon 2007) has other weights.
*Searches* (22 December 2026): 31 queries in arXiv abstracts, 9 web searches, the works citing [IJN] (5) and Grafakos–Montgomery-Smith (84) in OpenAlex, MathOverflow. The list of works citing Lerner 2010 (36) was not available (rate limit).
*Novelty verdict:* Theorems 1, 2, 3(a), 3(b), A2.1 are **new as far as I can tell**. The argument is so short that a proof hidden in stochastic geometry cannot be excluded; I found none.

## 7. Required fixes (all minor)

- **F1 (scope).** "No dependence on n" and "question (a) is answered completely" are true for λ = 1 and balls (ellipsoids) only. The sheet must say so in the same sentence. Add the two consequences for the order in n in Section 5 (every K at λ = 1; balls at fixed λ < 1).
- **F2 (addendum).** 𝒲(K) ≥ 1 for every K; so 𝒲(ball) = 1, "max(1,𝒲(K))" can be replaced by 𝒲(K), and the sentence on random tests (ratio ≤ 0.57) is no evidence for a bound of 𝒲. For cubes 𝒲 > 1 if n ≥ 2 (3.2).
- **F3 (credits).** Theorem 3(c): multi-scale functions of this kind are extremal for dyadic maximal operators (Melas–Nikolidakis–Stavropoulos), and iterated sets of this kind were used for n = 1 and for boxes in `paper/maximal-lower-bound` (N024), whose Problem 6.2 asked for balls. For homothets of one body the one-dimensional sets suffice; so (c) is elementary. For the lower bound credit Lerner 2010 (n = 1) and Pan–Dong, Theorem 3.6.
- **F4 (wording).** No statement about balls centred on the medial axis for general U (2.4).
- **F5 (sheet).** In item (iv) delete the conjecture; the facts in (iv) stay (they are about special functions). In `problems.yaml` delete "which suggests that ε*(n,p,1) tends to infinity".
- **F6 (not on the sheet).** Remarks 3 and 4 of §8 (no complete proof in the report) and "eighteenth pass", "second pass" as new jargon.
- *Recommended, not required:* use the proof of Section 3 on the sheet.

*Outdated sentences in earlier papers* (to be changed in a later version, not now): `paper/uncentered-maximal-dimension/main.tex` (md5 ac9d610c…): lines 223 (last sentence: add that the infimum does not grow), 225–227 (conjecture: false), 1266–1269 (evidence for the conjecture; "for balls not even c_ball ≤ p/(p−1) is known"), 1301 (item 2: for balls the gain inequality holds with c = 1 and the two-sided coverage with β = 1). `paper/maximal-lower-bound/main.tex` (md5 a0eaa2dd…): line 568 (Problem 6.2).

## 8. Accepted wording for the sheet N029

**Head line,** first sentence of "partial result": *"question (a) for the uncentered operator (λ = 1): for Euclidean balls and ellipsoids the best constant is known in every dimension, A(n,p,1) = (p/(p−1))^{1/p} for all n ≥ 1 and 1 < p < ∞, so there is no dependence on n; for every symmetric convex body the gain ε\*(n,p,1) lies between a positive constant that does not depend on n and (p/(p−1))^{1/p}−1."* In "Open": *"the sharp constant for λ = 1 and cubes, n ≥ 2, and for λ < 1; cubes at fixed λ < 1 and large p; …"*.

**New item, with a complete proof:**

```latex
\item[(ix)] \emph{Euclidean balls, $\lambda=1$: the exact constant in every dimension.} Let $M=M_1$ for Euclidean balls. For all $n\ge1$,
$0\le f\in L^1_{\rm loc}(\R^n)$ and $t>0$
\[
\int_{\{Mf>t\}}f\,dx\le t\,|\{Mf>t\}| .
\]
Consequently, for every $n\ge1$,
\[
\inf_{0\le f\in L^p,\,f\ne0}\frac{\|Mf\|_p^p}{\|f\|_p^p}=\frac p{p-1}\quad(1<p<\infty),\qquad
\inf_{0<|E|<\infty}\frac{|\{M\mathbf 1_E>t\}|}{|E|}=\frac1t\quad(0<t<1).
\]
So $\varepsilon^*_{\rm ball}(n,p,1)=(\frac p{p-1})^{1/p}-1$ does not depend on $n$; by linear invariance the same holds for ellipsoids. (For cubes and $n\ge2$ the first
inequality is false, see (ii).) The upper bounds hold for every symmetric convex body $K$: $\varepsilon^*_K(n,p,1)\le(\frac p{p-1})^{1/p}-1$.

\emph{Proof of the lower bounds.} Let $\sigma$ be the rotation invariant probability measure on the unit sphere.
\emph{Step 1.} Let $Z\subset\R^n$ be finite and non-empty, $0\le\varphi\in L^1(\R^n)$, and let $\mathcal A\varphi(c)$ be the average of $\varphi$ over the ball
$B(c,\operatorname{dist}(c,Z))$, $c\notin Z$. We claim that $|\{\mathcal A\varphi>s\}|\le\frac1s\int\varphi$ for $s>0$. Let $C_z$, $z\in Z$, be the open Voronoi cells (they cover $\R^n$ up to a null set), and for a
unit vector $\omega$ let $z+\tau\omega$, $0<\tau<T_z(\omega)$, be the points of the ray that lie in $C_z$. For $c=z+\tau\omega$ the ball is $B(z+\tau\omega,\tau)$; these balls
increase with $\tau$. If the volume $v$ of the ball is used as the variable, then $dc=dv\,d\sigma(\omega)$, and the $v$ for which the average is larger than $s$ satisfy
$v<\frac1s\int\varphi(y)\mathbf 1\{\omega\in A_z(y)\}\,dy$, where $A_z(y)$ is the set of all $\omega$ for which one of these balls contains $y$. So
$|\{\mathcal A\varphi>s\}|\le\frac1s\int\varphi(y)\sum_z\sigma(A_z(y))\,dy$, and it is enough to show $\sum_z\sigma(A_z(y))\le1$ for $y\notin Z$. If $\omega\in A_z(y)$, there is a
point $c=z+\tau\omega\in C_z$ with $|c-y|=|c-z|$. The reflection in the bisector of $y$ and $z$ fixes $c$ and exchanges $z$ and $y$; so $c=y+\tau\rho_z\omega$ with an orthogonal
map $\rho_z$ that depends only on $y$ and $z$. Moreover $c$ is the point where the ray from $y$ in the direction $\rho_z\omega$ leaves the convex set
$\{x:|x-y|<\operatorname{dist}(x,Z)\}$. So $\rho_z\omega$ determines $c$, and $c\in C_z$ determines $z$. Hence the sets $\rho_zA_z(y)$, $z\in Z$, are disjoint, and their
measures $\sigma(A_z(y))$ add up to at most $1$.
\emph{Step 2.} Let $U\ne\R^n$ be open and let $\mathcal A_U\varphi(c)$, $c\in U$, be the average over the largest ball with centre $c$ in $U$. Take finite sets
$Z_1\subset Z_2\subset\cdots$ with dense union in $\R^n\setminus U$. By Step 1 and Fatou's lemma $|\{\mathcal A_U\varphi>s\}|\le\frac1s\int\varphi$.
\emph{Step 3.} Let $0\le f\le N$ have bounded support, $0<t<N$, $U=\{Mf>t\}$; this set is open and bounded. For $c\in U$ the largest ball with centre $c$ in $U$ has a point of
$\R^n\setminus U$ on its boundary, so $\mathcal A_Uf\le t$ on $U$. For $\varphi=(N-f)\mathbf 1_U$ this gives $\mathcal A_U\varphi\ge N-t$ on $U$, and by Step 2
$(N-t)|U|\le\int_U(N-f)$, that is, $\int_Uf\le t|U|$. The general case follows by monotone limits.
\emph{Step 4.} As $Mf\ge f$ a.e., $\int_{\{f>t\}}f\le t\,|\{Mf>t\}|$. For $f=\mathbf 1_E$ this is $|\{M\mathbf 1_E>t\}|\ge\frac1t|E|$; in general multiply by $pt^{p-2}$ and
integrate over $t$. \hfill$\square$

\emph{Upper bounds, for every $K$.} Let $0<\theta<1$, let $g_N(x)=\theta^{-1}$ if the fractional part of $Nx_1$ is less than $\theta$ and $g_N(x)=0$ otherwise, $F_0=\mathbf 1_{[0,1)^n}$,
$F_j=F_{j-1}g_{N_j}$. If the integers $N_1,N_2,\dots$ grow fast enough, then up to small errors $M^KF_J\le\max(M^KF_0,\theta^{-1}\max_{j<J}F_j)$, because on large bodies $g_{N_j}$
can be replaced by its mean $1$, and on small ones it is at most $\theta^{-1}$. A computation gives $\limsup_{J\to\infty}\|M^KF_J\|_p^p/\|F_J\|_p^p\le\frac1\theta\cdot\frac{1-\theta^p}{1-\theta^{p-1}}$
(up to the small errors), and this tends to $\frac p{p-1}$ as $\theta\to1$. For the second infimum take $J=1$ and $\theta\uparrow t$.

\emph{Remark.} Step 2 is a weak type $(1,1)$ inequality with constant one in every dimension. By duality it means that for every bounded open $U$ there is a finite measure $m$ on
the balls $B\subset U$ that touch the complement of $U$ with $\int|B|^{-1}\mathbf 1_B\,dm(B)=1$ a.e.\ on $U$: every bounded open set is a fractional disjoint union of such balls.
```

**(iv):** replace the last sentence by *"Numerically every tested family grows with n. The infimum over all f does not grow, see (ix)."*
**(vii), optional addition:** *"For large p and fixed n the right order of ‖M₁f‖_p^p/‖f‖_p^p−1 is 1/p, by the source and (ix). The source has it with the Besicovitch constant, which is exponential in n; it also holds with a constant that is polynomial in n: ‖M₁f‖_p^p ≥ (1+c/((n log(n+1))²p))‖f‖_p^p for p ≥ 3 with an absolute c > 0 (from Stein–Strömberg's bound for the centred operator)."*
**(viii), addition:** *"By (ix) the gain is also bounded above, so for balls and every fixed λ ∈ (0,1] the order in n is 1."*
**Still open:** *"for λ = 1 the sharp value of ε\*(n,p,1) for cubes, n ≥ 2 (whether (p/(p−1))^{1/p}−1 is attained), and for other bodies that are not ellipsoids; the sharp constants for λ < 1; …"* (the other items as before, without "for balls, whether ε\* indeed tends to infinity").
**Credits:** *"(ix): for n = 1 the inequality is Lerner's [Le10] (rising sun lemma). For n ≥ 2 the theorem is new as far as we can tell. A covering of {f>t} by disjoint balls with average t would give the same constant [PD, Theorem 3.6]; such coverings do not exist in general. Functions with many scales are extremal for dyadic maximal operators [MNS] and for boxes (N024)."*
Status word: partial.
