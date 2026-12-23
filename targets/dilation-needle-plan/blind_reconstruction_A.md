Curated by Paata Ivanisvili

# Blind reconstruction A: transference plans in every dimension (N105)

**State of this file: final version, 22 December 2026, 06:57 PT** (first version with the same proofs: 06:50 PT). Statements: `blind_statements_A.md`, md5 7272e00ea7bd15df905431802081a08e.

| statement | verdict | where |
|---|---|---|
| **Theorem 1 (a)** | **VALID**, complete proof | Sections 1–5 |
| **Theorem 1 (b)** | **VALID**, complete proof, given (F1) and (F2) | Sections 4, 5 |
| **Corollary 2** | **VALID** | Section 6 |
| **Proposition 3 (i)** | **VALID**, without a moment condition | Section 7 |
| **Proposition 3 (ii)** | **VALID** | Section 7 |

*Level:* 1. Only the statements file was used; the hints were not opened. Used without proof: (F1), (F2), and textbook facts (weak convergence of empirical measures, Rademacher's theorem, area formula, Whitney's extension theorem for functions with Lipschitz gradient, disintegration of measures, a continuous injective image of a Borel set is Borel).
The published localization theorems (F3) are not needed; the decomposition into needles is proved here for every convex open set and every 1-Lipschitz function.

*Corrections to the statements:* none is needed. (`n >= 2` in Proposition 3 is not used; the inequality in Corollary 2 is a known theorem, see Section 9.)

*Route.* (1) A cyclically monotone plan `γ` from `μ_C` to `μ` exists without moments; it has a 1-Lipschitz potential `u`. (2) Lebesgue measure on `K` is decomposed along the transport rays of `u`; the density on almost every ray is a product of `n-1` positive affine functions. (3) So `μ` is decomposed into κ-concave measures on segments, and `γ` splits accordingly:
every ray has the same proportion `μ(C)` of `C`, and mass moves in the direction of decreasing `u`. (4) `T` is the monotone map on each ray; (F2) is applied on each ray and integrated. (5) Uniqueness: if `u_1, u_2` are two potentials, `u_1-u_2` has the same distribution under `μ_C` and `μ`; this replaces the comparison of costs.

## 0. What was read, and when
- 06:41 PT: the rules and `blind_statements_A.md`. Nothing else in the target folder was opened or listed.
- *Disclosure.* At 06:10 PT, in the previous task (on another problem), a search over the whole repository for the word "truncat" printed three lines of an older report on the same subject, `targets/dilation-transport/blind_reconstruction_B.md` (lines 21, 248, 266). They say that for smooth positive densities with a finite first moment the inequality was proved with Klartag's needle theorem and the one-dimensional theorem on each needle, and that truncation and smoothing were used for the rest. I did not open that file. So the idea to work on needles was known to me; it is also visible in the statements themselves (transport rays, (F3)). The proofs below use neither smoothing nor a truncation of the measure.
- The literature was searched only after the proofs were on file, see Section 9.

## 1. Conventions and reductions
`|.|` is the Euclidean norm. For `a, b > 0`, `λ ∈ (0,1)`: `M_p(a,b) = (λa^p + (1-λ)b^p)^{1/p}`, `M_0(a,b) = a^λ b^{1-λ}`, `M_∞ = max`. A positive function `h` on a convex set is *p-concave* if `h(λx+(1-λ)y) >= M_p(h(x),h(y))` for all `x, y, λ`.

**(F1), in the form that is used.** A κ-concave probability measure `μ` on `R^n`, `κ <= 1`, is a point mass, or there are an affine subspace `H`, `h = dim H >= 1`, `κ <= 1/h`, a relatively open convex set `K ⊂ H` and a `θ`-concave function `ρ: K → (0,∞)`, `θ = κ/(1-hκ)` (`θ = ∞`, that is `ρ` constant, if `κ = 1/h`), such that `μ(B) = ∫_{B∩K} ρ dH^h`.
Conversely, a probability density on an open interval that is `κ/(1-κ)`-concave defines a κ-concave measure on the line.

**Reductions.** (R1) If `μ` is the point mass at `a`, then `a ∈ C`; let `T = a` on `C` and `u = 0`. In (b), `μ(C∖A) = 0` gives `a ∈ A` and `μ(A) = 1`. (R2) If `μ(C) = 1`, let `T(x) = x`, `u = 0`; in (b), `μ(A) >= μ(C) = 1 = φ_{κ,δ}(1)`.
(R3) If `h < n`, we work in `H ≅ R^h` with `C∩K`. The potential `u` on `H` is extended to `R^n` by `u∘P_H` (`P_H` the orthogonal projection), which is 1-Lipschitz, and `T` is a constant on the null set `C∖K`.
So from now on: **`K ⊂ R^n` is open and convex, `n >= 1`, `κ <= 1/n`, `μ = ρ dx` on `K` with `ρ > 0` and `ρ` `θ`-concave, `θ = κ/(1-nκ)`, and `s := μ(C) ∈ (0,1)`, `C ⊂ K`.** `Π(μ_0,μ_1)` is the set of plans with these marginals. On `K` the measure `μ` and Lebesgue measure have the same null sets.

**The last part of (a).** It follows from the first one. If `∫|x|dμ < ∞`, then `u` is integrable for `μ` and `μ_C`, and for every Borel `S` with `S_#μ_C = μ`: `∫|x-S(x)|dμ_C >= ∫(u(x)-u(S(x)))dμ_C = ∫u dμ_C - ∫u dμ = ∫(u(x)-u(T(x)))dμ_C = ∫|x-T(x)|dμ_C`.

## 2. A plan and a potential without moments
**Lemma 1.** Let `μ_0, μ_1` be Borel probability measures on `R^n`. There are `γ ∈ Π(μ_0,μ_1)` and a 1-Lipschitz function `u: R^n → R` with `u(x)-u(y) = |x-y|` for all `(x,y) ∈ supp γ`.

*Proof.* Let `X_i`, `Y_i` be independent samples of `μ_0`, `μ_1` for which the empirical measures converge weakly (this holds almost surely). For every `N` let the permutation `σ` minimize `Σ_{i<=N}|X_i-Y_{σ(i)}|`, and let `γ_N` be the uniform measure on the pairs `(X_i,Y_{σ(i)})`, `i <= N`. The sequence is tight; let `γ` be a weak limit of a subsequence. Then `γ ∈ Π(μ_0,μ_1)`.
*Cyclic monotonicity.* For all `(x_1,y_1),…,(x_k,y_k) ∈ supp γ` (with `y_{k+1} = y_1`)
 (2.1) `Σ_j|x_j-y_j| <= Σ_j|x_j-y_{j+1}|`.
Every neighbourhood of `(x_j,y_j)` contains for large `N` (in the subsequence) a pair `(X_{i_j},Y_{σ(i_j)})`. So it is enough to have (2.1) for these pairs. The closed walk `i_1 → i_2 → … → i_k → i_1` splits into simple cycles, and for a simple cycle (2.1) says that `σ` is not better after a cyclic exchange of the partners; this is the minimality of `σ`.
*Potential.* Fix `(x_0,y_0) ∈ supp γ` and put
 `u(z) = inf{ |z-y_k|-|x_k-y_k| + |x_k-y_{k-1}|-|x_{k-1}-y_{k-1}| + … + |x_1-y_0|-|x_0-y_0| }`,
the infimum over `k >= 0` and `(x_i,y_i) ∈ supp γ`, `1 <= i <= k`. As an infimum of 1-Lipschitz functions `u` is 1-Lipschitz if it is finite at one point; `u(x_0) >= 0` by (2.1), and `u(x_0) <= 0` (`k = 0`). If `(x,y) ∈ supp γ`, one more step with `(x,y)` gives `u(z) <= |z-y|-|x-y|+u(x)` for all `z`. With `z = y`: `u(x)-u(y) >= |x-y|`, so equality holds. ∎

## 3. Transport rays and needles of Lebesgue measure
Let `u: R^n → R` be 1-Lipschitz. The *rays* are the maximal sets `J ⊂ K` with `|u(x)-u(y)| = |x-y|` for `x, y ∈ J`.

**3.1 Elementary facts.** (A) If `u(x)-u(y) = |x-y| = l > 0` and `e = (x-y)/l`, then `u(y+te) = u(y)+t` for `0 <= t <= l`, since `u` is 1-Lipschitz. (B) In this case `u` is differentiable at every `z` in the open segment `(y,x)`, with `∇u(z) = e`: we have `u(x)-|x-w| <= u(w) <= u(y)+|w-y|` for all `w`, with equality at `w = z`, and both bounds are smooth near `z` with gradient `e` at `z`.
(C) Let `S ⊂ K` be the set of all points that lie in an open segment `(y,x)` as in (A) with `x, y ∈ K`. For `z ∈ S` let `N(z) = ∇u(z)`, a unit vector. If `w ∈ K`, `w ≠ z` and `|u(w)-u(z)| = |w-z|`, then the derivative of `u` at `z` in the direction `(w-z)/|w-z|` is `±1` by (A), so `w-z` is parallel to `N(z)` and `u(w) = u(z)+N(z)·(w-z)`.
Hence `J(z) = {w ∈ K: |u(w)-u(z)| = |w-z|}` is an interval on the line `z+RN(z)`, relatively closed in `K`, with `z` in its relative interior `J°(z)`; `u` has slope one on it in the direction `N(z)`; it is a ray, and it is the only ray that contains `z`. If `z' ∈ J°(z)`, then `z' ∈ S`, `N(z') = N(z)`, `J(z') = J(z)`. So the sets `J°` form a partition of `S`.
For `z ∈ S` let `a(z) < 0 < b(z)` be the (possibly infinite) numbers with `J°(z) = {z+tN(z): a(z) < t < b(z)}`; `u(z+tN(z)) = u(z)+t` there.
Let `D_0` be the set of the points `x ∈ K` for which `{x}` is a ray, and `E = K∖(S∪D_0)`. A point of `E` belongs to a segment as in (A) but not to `S`, so it is an endpoint of a ray `J(z)`, `z ∈ S`.

**3.2 Measurability.** For `r > 0` let `S_r` be the set of all `x ∈ K` for which there are `y, z ∈ K` with `u(y)-u(x) = |y-x| = r` and `u(x)-u(z) = |x-z| = r`. It is a finite intersection of projections of relatively closed subsets of `K×K`, so it is a countable union of compact sets. `S_r` decreases in `r`, and `S = ∪_k S_{1/k}`. In the same way `{z ∈ S: b(z) > t}`, `{z ∈ S: a(z) < -t}` (`t > 0`) and `D_0`, `E` are Borel sets.

**3.3 Regularity.** *For `x ∈ S_r` and all `x' ∈ R^n`*
 (3.1) `|u(x')-u(x)-N(x)·(x'-x)| <= |x'-x|²/(2r)`, *and for `x, x' ∈ S_r`* (3.2) `|N(x)-N(x')| <= |x-x'|/r`.
*Proof.* Put `e = N(x)`, `v = x'-x`. Since `u(x-re) = u(x)-r`, `u(x') <= u(x)-r+|v+re| <= u(x)+e·v+|v|²/(2r)`, because `(r²+A)^{1/2} <= r+A/(2r)`. Since `u(x+re) = u(x)+r`, `u(x') >= u(x)+r-|v-re| >= u(x)+e·v-|v|²/(2r)`. This is (3.1).
Let `e' = N(x')`, `d = x-x'`, `p = r(e+e')`. Then `u(x)-u(x')+2r = u(x+re)-u(x'-re') <= |p+d|` and `u(x')-u(x)+2r = u(x'+re')-u(x-re) <= |p-d|`. So `16r² <= (|p+d|+|p-d|)² <= 4(|p|²+|d|²) = 4(4r²-r²|e-e'|²+|d|²)`, which is (3.2). ∎

**3.4 Coordinates (`n >= 2`).** Let `c` be a rational number, `r = 1/k` with an integer `k >= 1`, and let `z_0` run through a countable dense subset of `S_r∩{u = c}`. For every triple `j = (c,k,z_0)` let `Z_j = S_r∩{u = c}∩{|z-z_0| <= r/4}`, a countable union of compact sets. For `z, z' ∈ Z_j` (3.1) gives `|N(z)·(z'-z)| <= |z'-z|²/(2r) <= |z'-z|/4`, and (3.2) gives `|N(z)-N(z_0)| <= 1/4`. So `|N(z_0)·(z'-z)| <= |z'-z|/2`.
Let `π_j` be the orthogonal projection onto the hyperplane `N(z_0)^⊥ ≅ R^{n-1}`. Then `|π_j(z'-z)| >= |z'-z|/2`: `π_j` is injective on `Z_j`, `Y_j = π_j(Z_j)` is a bounded Borel set, and `ζ_j = (π_j|Z_j)^{-1}` and `n_j = N∘ζ_j` are Lipschitz on `Y_j`. Let
 `G_j(y,t) = ζ_j(y)+t n_j(y)`, `W_j = {(y,t): y ∈ Y_j, a_j(y) < t < b_j(y)}`, `a_j = a∘ζ_j`, `b_j = b∘ζ_j` (Borel functions, `a_j <= -r`, `b_j >= r`).
A ray meets `{u = c}` at most once, so `G_j` is injective on `W_j`; its image `B_j` is the union of those `J°` that meet `Z_j`, a Borel set (injective continuous image of a Borel set). On `W_j`: `u(G_j(y,t)) = c+t` and `N(G_j(y,t)) = n_j(y)`. We have `S = ∪_j B_j`, because `u` takes a rational value at some point `z` of every `J°`, and `z ∈ S_{1/k}` for large `k`.
Number the triples, let `B'_j = B_j∖∪_{i<j}B_i` (a union of whole `J°`), `Y'_j = {y ∈ Y_j: ζ_j(y) ∈ B'_j}`, and let `Q` be the disjoint union of the Borel sets `Y'_j`. The map `R: S → Q` that sends `G_j(y,t)`, `y ∈ Y'_j`, to `y` is Borel, and its fibres are the sets `J°`. We write `J°_y` for the fibre over `y ∈ Q`.

**Lemma 2 (needles of Lebesgue measure).** Let `n >= 2`. Then `|E| = 0`, and for every Borel function `f >= 0`
 (3.3) `∫_S f dx = Σ_j ∫_{Y'_j} ∫_{a_j(y)}^{b_j(y)} f(G_j(y,t)) g_j(y,t) dt dy`,
where for almost every `y ∈ Y'_j` there are a constant and real numbers `λ_1,…,λ_{n-1}`, `t_0` with
 (3.4) `g_j(y,t) = const · Π_i (1+(t-t_0)λ_i)`, *all factors and the constant being positive on `(a_j(y),b_j(y))`*. So `g_j(y,·)^{1/(n-1)}` is concave on this interval.

*Proof.* Extend `ζ_j` and `n_j` to Lipschitz maps on `R^{n-1}`; then `G_j` is locally Lipschitz on `R^{n-1}×R`. *Endpoints:* every point of `E` is `G_j(y,b_j(y))` or `G_j(y,a_j(y))` for some `j` and `y ∈ Y_j` with a finite value of `b_j` or `a_j`. The graphs of `a_j` and `b_j` are null sets in `R^n`, and so are their images under the locally Lipschitz map `G_j`.
*Formula (3.3)* is the area formula for `G_j` on `W_j∩(Y'_j×R)`, with `g_j = |det DG_j|`.
*Formula (3.4).* Fix `j`, `r = 1/k`. Let `y` be a density point of `Y'_j` at which `ζ_j` and `n_j` are differentiable; almost every `y ∈ Y'_j` is of this kind. Then for every `t`: `DG_j(y,t) = [Dζ_j(y)+tDn_j(y) | n_j(y)]`.
(i) If `y' ∈ Y_j`, `|t| < r/2`, then `G_j(y',t) ∈ S_{r/2}`. By (3.2) the map `x ↦ (π_j(x-(u(x)-c)N(x)), u(x)-c)` is Lipschitz on bounded subsets of `S_{r/2}`, and it inverts `G_j` there. So `G_j` is bi-Lipschitz on `Y_j×(-r/2,r/2)`. Hence preimages of null sets are null sets there, and `det DG_j(y,t) ≠ 0` for `|t| < r/2` (`(y,t)` is a density point of `Y'_j×(-r/2,r/2)`).
(ii) Let `B` be a ball that contains `G_j(Y_j×(-r/2,r/2))`. The inequalities (3.1), (3.2) for `x, x' ∈ S_{r/2}∩B` extend to the closure of this set by continuity. So by Whitney's extension theorem there is a function `ũ ∈ C^1(R^n)` with a Lipschitz gradient such that `ũ = u` and `∇ũ = N` on `S_{r/2}∩B`. (One can also take the semiconvex function `sup_{x∈S_{r/2}∩B}(u(x)+N(x)·(x'-x)-|x'-x|²/r)`, which by (3.1) is at most `u` and agrees with `u` to first order on `S_{r/2}∩B`, and Alexandrov's theorem.) By Rademacher's theorem `∇ũ` is differentiable almost everywhere, and its derivative is symmetric almost everywhere. By (i) and Fubini's theorem we can choose, for almost every `y`, a number `t_0 ∈ (-r/2,r/2)` such that `x_0 = G_j(y,t_0)` is a density point of `S_{r/2}∩B` and `∇ũ` has a symmetric derivative `H` at `x_0`.
(iii) Let `N = n_j(y)`, `A = Dζ_j(y)+t_0Dn_j(y)`. For `y' ∈ Y'_j` we have `n_j(y') = ∇ũ(G_j(y',t_0))`. Since `y` is a density point of `Y'_j`, we may differentiate: `Dn_j(y) = HA`. For small `|τ|` we have `∇ũ(x_0+τN) = N`, so `HN = 0`. Hence `Dζ_j(y)+tDn_j(y) = A+(t-t_0)HA` and
 `DG_j(y,t) = (I+(t-t_0)H)[A | N]`, `det DG_j(y,t) = det DG_j(y,t_0) · Π_{i<=n-1}(1+(t-t_0)λ_i)`,
where `λ_1,…,λ_{n-1}` are the eigenvalues of `H` on `N^⊥`.
(iv) *Signs.* Let `ω ⊥ N` be a unit vector. There are `v → 0` with `v/|v| → ω`, `x_0+v ∈ S_{r/2}∩B`, and `u(x_0+v) = ũ(x_0+v) = u(x_0)+N·v+½v·Hv+o(|v|²)`. Let `0 < τ < b_j(y)-t_0`. The point `x_0+τN` lies on `J°_y`, so, as in the proof of (3.1), `u(x_0+v) >= u(x_0)+τ-|v-τN| >= u(x_0)+N·v-|v|²/(2τ)`. Hence `ω·Hω >= -1/τ`. In the same way `ω·Hω <= 1/τ` for `0 < τ < t_0-a_j(y)`.
So `-1/(b_j(y)-t_0) <= λ_i <= 1/(t_0-a_j(y))` (`1/∞ = 0`), and `1+(t-t_0)λ_i > 0` for all `t ∈ (a_j(y),b_j(y))`. The geometric mean of `n-1` positive affine functions is concave. ∎

*Dimension one.* If `n = 1`, then `S` is a union of at most countably many disjoint open intervals `J°`, `E` is countable, and the same notation is used with a countable set `Q` and `g = 1`.

## 4. Needles of μ, and the plan on the needles
**Lemma 3.** Let `γ ∈ Π(μ_C,μ)` and let `u` be 1-Lipschitz with `u(x)-u(x') = |x-x'|` for `γ`-almost all `(x,x')`. Then `μ(S) = 1`, and there are a probability measure `q` on `Q` and probability measures `μ_y`, `y ∈ Q`, such that `μ = ∫ μ_y dq(y)` and, for `q`-almost every `y`:
(i) `μ_y` lives on `J°_y`, it has a positive density on this open segment, and it is κ-concave as a measure on the line; (ii) `μ_y(C) = s`; (iii) `γ = ∫ γ_y dq(y)`, where `γ_y` lives on the set of the pairs `(x,x') ∈ J°_y×J°_y` with `u(x') <= u(x)`, and has the marginals `ν_y := s^{-1}μ_y(·∩C)` and `μ_y`; (iv) `ν_y({u < v}) <= μ_y({u < v})` for all `v`.

*Proof.* *`μ(D_0) = 0`.* For `γ`-almost all `(x,x')` both points are in `K`; if one of them is in `D_0`, then `x' = x`. So `μ_C(B) = μ(B)` for all Borel `B ⊂ D_0`. For `B = D_0∩C` this is `s^{-1}μ(D_0∩C) = μ(D_0∩C)`, and `s < 1`, so `μ(D_0∩C) = 0` and `μ(D_0) = μ_C(D_0) = 0`. With `|E| = 0` we get `μ(S) = 1`.
*Needles.* Let `h_y(t) = ρ(G_j(y,t))g_j(y,t)` for `y ∈ Y'_j` and `m(y) = ∫h_y dt`. By (3.3) with `f = ρ1_{B}`, `m(y) ∈ (0,∞)` for almost every `y`, and `dq = m(y)dy`, `dμ_y = m(y)^{-1}h_y dt` have the required integral. *κ-concavity:* on the segment `ρ` is `θ`-concave and `g_j` is `1/(n-1)`-concave. We claim that the product is `η`-concave, `1/η = 1/θ+n-1 = (1-nκ)/κ+n-1 = (1-κ)/κ`, `η = κ/(1-κ)`; then (F1) gives (i).
We need `M_θ(a,b)M_p(c,d) >= M_η(ac,bd)`, `p = 1/(n-1)`. For `κ > 0` (`θ, η > 0`) this is Hölder's inequality with `η/θ+η/p = 1`; for `κ = 1/n`, `ρ` is constant and `η = p`. For `κ = 0`: `M_0(a,b)M_p(c,d) >= M_0(a,b)M_0(c,d) = M_0(ac,bd)`. For `κ < 0` put `θ = -θ'`, `η = -η'`; then `1/θ' = 1/η'+1/p`, and Hölder's inequality gives
 `λa^{-θ'}+(1-λ)b^{-θ'} = λ(ac)^{-θ'}c^{θ'}+(1-λ)(bd)^{-θ'}d^{θ'} <= (λ(ac)^{-η'}+(1-λ)(bd)^{-η'})^{θ'/η'}(λc^p+(1-λ)d^p)^{θ'/p}`; the power `-1/θ'` of this is the claim. (If `n = 1`, `μ_y` is a normalized restriction of `μ` to an interval, and (i) is clear.)
*The plan.* For `γ`-almost all `(x,x')`: `x, x' ∈ S` and `x' ∈ J(x)`; by (C) `J(x)` is the only ray that contains `x' ∈ S`, so `J(x') = J(x)`, `x' ∈ J°(x)`, `R(x') = R(x)`, and `u(x') <= u(x)`. Hence the image of `γ` under `(x,x') ↦ R(x)` is `R_#μ_C = R_#μ = q`. Let `γ = ∫γ_y dq(y)` be the disintegration with respect to this map. For Borel sets `B ⊂ K`, `B' ⊂ Q`:
 `∫_{B'}γ_y(x ∈ B)dq = μ_C(B∩R^{-1}(B')) = ∫_{B'}s^{-1}μ_y(B∩C)dq`, `∫_{B'}γ_y(x' ∈ B)dq = γ(x' ∈ B, R(x') ∈ B') = μ(B∩R^{-1}(B')) = ∫_{B'}μ_y(B)dq`.
With a countable algebra of sets `B` that generates the Borel sets, (iii) follows. The first marginal has mass one, this is (ii). `{u(x) < v} ⊂ {u(x') < v}` up to a `γ_y`-null set, this is (iv). ∎

## 5. Proof of Theorem 1
Let `γ, u` be as in Lemma 1 for `μ_0 = μ_C`, `μ_1 = μ`, and take `q, μ_y, ν_y` from Lemma 3. For `y ∈ Q` as in Lemma 3 let `P_y(v) = μ_y({u < v})`. By (i) it is a continuous, strictly increasing bijection from the open interval `u(J°_y)` onto `(0,1)`. For `x ∈ C∩J°_y` let `p(x) = ν_y({u < u(x)})`, and if `0 < p(x) < 1`, let
 (5.1) `T(x)` = the point of `J°_y` with `P_y(u(T(x))) = p(x)`.
*`T` is defined almost everywhere:* the sets of all `x ∈ C∩J°_y` with `p(x) = 0` or `p(x) = 1` are `ν_y`-null sets, since `ν_y` has no atoms. *Measurability:* `(y,v) ↦ μ_y(C∩{u < v})` and `(y,v) ↦ P_y(v)` are Borel in `y`, monotone and left continuous in `v`, hence Borel; so `p` is Borel, and `u(T(x)) <= v` if and only if `P_{R(x)}(v) >= p(x)`. So `u(T(x))` and `T(x) = G_j(R(x),u(T(x))-c)` are Borel, and `T` is a Borel map on a Borel set `C' ⊂ C` with `μ(C∖C') = 0`; let `T` be constant on `C∖C'`.
*`T_#μ_C = μ`:* under `ν_y` the function `p(x)` is uniformly distributed on `(0,1)`, so `u(T(x))` has the distribution function `P_y`, that is `T_#ν_y = μ_y`. Integrate over `q`.
***(a)*** By (iv) `p(x) <= P_y(u(x))`, so `u(T(x)) <= u(x)`. Both points lie on `J°_y`, so `|x-T(x)| = u(x)-u(T(x))` for `x ∈ C'`. The statement on minimality was proved in Section 1. `T` depends on `μ` and `C` only (and on the choice of `u`), not on `δ` or `A`.
***(b)*** Let `A, δ` be as in (b). There is a Borel set `D ⊂ C'∩A` with `μ(C∖D) = 0` such that `|A∩[x,x']| >= (1-δ)|x-x'|` for all `x ∈ D`, `x' ∈ [x,T(x)]`. For `q`-almost every `y` we have `μ_y(C∖D) = 0`, so `μ_y(D) = s ∈ (0,1)`, and in (5.1) the set `C` can be replaced by `D`. Orient the line of `J°_y` by increasing `u`. Then `T` is on `D∩J°_y` the nondecreasing map of (F2) for `m = μ_y`, `I = J°_y` and the set `D∩J°_y ⊂ A∩J°_y`, and the hypothesis of (F2) holds. So `μ_y(A) >= φ_{κ,δ}(s)`. We integrate over `q`: `μ(A) >= φ_{κ,δ}(μ(C))`. ∎

## 6. Proof of Corollary 2
`A_δ` is measurable for the completion of `μ`: the function `(y,z) ↦ |A∩[y,z]| = |y-z|∫_0^1 1_A(y+τ(z-y))dτ` is Borel, so `A∖A_δ` is a projection of a Borel set (for segments that are not closed, approximate by closed ones). Let `C ⊂ A_δ` be Borel with `μ(C) = μ(A_δ) > 0`, and `T` the map of Theorem 1. `C ⊂ A`. Since `T_#μ_C = μ` and `μ(K) = 1`, `T(x) ∈ K` for `μ`-almost every `x ∈ C`. For these `x` and `y ∈ [x,T(x)]` the segment `[x,y]` lies in the convex set `K` and contains `x ∈ A_δ`, so `|A∩[x,y]| >= (1-δ)|x-y|`. This is the hypothesis of (b), and (b) gives `μ(A) >= φ_{κ,δ}(μ(C)) = φ_{κ,δ}(μ(A_δ))`. ∎

## 7. Proof of Proposition 3
Here `μ` has a density that is positive on `K`, `s = μ(C) ∈ (0,1)`, and `C` can be replaced by `C∩K`. By (F1) the density can be taken `θ`-concave on `K` (two open convex sets that agree up to a null set are equal), so Sections 3 and 4 apply. In (ii), "almost every ray" means that the union of the exceptional rays is a `μ`-null set.

**(i)** *Step 1: `u_2` is also a potential for `γ_1`.* Let `w = u_1-u_2`. For `γ_1`-almost all `(x,x')`: `u_1(x)-u_1(x') = |x-x'| >= u_2(x)-u_2(x')`, so `w(x) >= w(x')`. For `γ_2`-almost all `(x,x')` in the same way `w(x) <= w(x')`. Hence for every `c ∈ R`
 `μ(w > c) = γ_1(w(x') > c) <= γ_1(w(x) > c) = μ_C(w > c) = γ_2(w(x) > c) <= γ_2(w(x') > c) = μ(w > c)`.
All terms are equal, so `γ_1(w(x) > c >= w(x')) = 0` for all rational `c`, and `w(x) = w(x')` for `γ_1`-almost all `(x,x')`. So `u_2(x)-u_2(x') = u_1(x)-u_1(x') = |x-x'|` for `γ_1`-almost all `(x,x')`. No integrability was used.
*Step 2.* Apply Lemma 3 to `(γ_1,u_1)`. Let `Γ ⊂ K×K` be a Borel set with `γ_1(Γ) = 1` and `u_i(x)-u_i(x') = |x-x'|` on `Γ`, `i = 1, 2`. For `q`-almost every `y` we have `γ_y(Γ) = 1`. Let `F_y(v) = μ_y({u_1 < v})-ν_y({u_1 < v})`. By (iii), and since `ν_y` has no atoms, `F_y(v) = γ_y(u_1(x') < v < u_1(x))`.
On the interval `u_1(J°_y)` the function `F_y` is absolutely continuous, with the derivative `h(1-s^{-1}1_C)`, where `h > 0` is the density of `μ_y` (in the coordinate `u_1`). Because `0 < s < 1`, this derivative is different from zero almost everywhere. On `{F_y = 0}` the derivative is zero almost everywhere, so `{F_y = 0}` is a null set. For all other `v` there is a pair `(x,x') ∈ Γ∩(J°_y×J°_y)` with `u_1(x') < v < u_1(x)`, and the point `z ∈ J°_y` with `u_1(z) = v` lies in the open segment `(x',x)`. By (B), applied to `u_1` and to `u_2`, both functions are differentiable at `z` and `∇u_1(z) = ∇u_2(z) = (x-x')/|x-x'|`.
So `∇w = 0` at `μ`-almost every point, hence at Lebesgue-almost every point of the open connected set `K`, and the Lipschitz function `w` is constant on `K`. ∎

**(ii)** Let `γ_i` be the image of `μ_C` under `x ↦ (x,T_i(x))`. By (i) `u_1-u_2` is constant on `K`. So `u_1` and `u_2` have the same rays and the same order on them, and Lemma 3 can be applied to `(γ_1,u_1)` and to `(γ_2,u_1)`. The objects `S, R, q, μ_y, ν_y` depend only on `u_1`, `μ` and `C`, so they are the same in both cases. By (iii) `(T_i)_#ν_y = μ_y` for `q`-almost every `y`, `i = 1, 2`. For `q`-almost every `y` the map `T_i` is nondecreasing on `C∩J°_y` (or on a subset of full measure) in the order of `u_1`. Then for `ν_y`-almost every `x`
 `{x': u_1(T_i(x')) < u_1(T_i(x))} ⊂ {x': u_1(x') < u_1(x)} ⊂ {x': u_1(T_i(x')) <= u_1(T_i(x))}`, up to null sets, so `P_y(u_1(T_i(x))) <= ν_y({u_1 < u_1(x)}) <= P_y(u_1(T_i(x)))`, because `μ_y` has no atoms. As `P_y` is strictly increasing, `T_i(x)` is the point (5.1), for `i = 1` and `i = 2`. So `T_1 = T_2` almost everywhere on `C`. ∎

## 8. Remarks and tests
1. `n >= 2` is not used in Proposition 3; `0 < μ(C) < 1` is needed: for `μ(C) = 1` every 1-Lipschitz function is a potential of the plan on the diagonal.
2. By Section 5 the map of Theorem 1 is nondecreasing on the rays. So, if `μ` has a density as in Proposition 3 and `0 < μ(C) < 1`, it is the only map with the properties in (ii), and up to a constant `u` is unique on `K`.
3. *Test (sharpness).* `μ` uniform on the unit ball of `R^n` (`κ = 1/n`), `C` the ball of radius `ϱ`: `u(x) = -|x|`, the needles are the radii with density `n r^{n-1}`, `μ_y(C) = ϱ^n`, `T(x) = x/ϱ`. For `A` = ball of radius `α`, the condition in (b) is `α-ϱ >= (1-δ)(1-ϱ)`, and for equality `μ(A) = (δϱ+1-δ)^n = φ_{1/n,δ}(ϱ^n)`.
4. *Tests without a first moment.* For the density `c(1+|x|)^{-n-1}` on `R^n` (`κ = -1`) and `C` a ball around the origin the potential is again `-|x|` and `T` is radial, although every plan has infinite cost.
5. *Numerical tests* (`code_blind_A/`, evidence only). `check_needles.py`: (1) the densities of Lemma 3, `n <= 4`, `κ` between `-6` and `1`, are `κ/(1-κ)`-concave up to rounding (260 random needles); (2) the one-dimensional fact (F2) on these needles: 31200 pairs of sets, found by a search that tries to violate the inequality, no violation; equality occurs for the uniform density.
 `check_plane.py`: uniform measure on the square, 8 sets `C`, optimal plan by linear programming with 20×20 and 30×30 pixels: the dual potential satisfies (a) up to 10^{-15}; for 320 sets `A` the smallest value of `μ(A)-φ_{1/2,δ}(μ(C))` is 0.017 and 0.019. (A first version of this test ignored short pieces of segments that need not lie in `A`; it gave a value of -0.026 for `A = C`. This was an error of the test, not of the theorem: for `A = C` the hypothesis fails for every `δ < 1`.)

## 9. Literature (searched 06:53–06:57 PT, after the proofs; four web searches; no result came from a copy of this repository)
- S. G. Bobkov, F. L. Nazarov, *Sharp dilation-type inequalities with fixed parameter of convexity*, Zap. Nauchn. Sem. POMI 351 (2007), 54–78. Theorem 1.1 is the inequality of Corollary 2 for all `-∞ < κ <= 1` (and `δ ∈ [0,1]`); the proof uses the localization lemma of Lovász and Simonovits. On p. 56: "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one." Theorem 1 answers this in every dimension, given (F2).
 The same inequality in the language of dilated sets: M. Fradelizi, *Concentration inequalities for s-concave measures of dilations of Borel sets and applications* (arXiv:0807.0080), Theorem 1 (`δ = 2/(t+1)`), also by localization.
- B. Klartag, *Needle decompositions in Riemannian geometry* (arXiv:1408.6322). Theorem 1.4: for every 1-Lipschitz `u` on a geodesically convex weighted manifold of class CD(κ,N) with a *smooth* density, `N ∈ (-∞,1)∪[n,∞]`, the measure on the union of the open rays is an integral of CD(κ,N)-needles. For `K` with Lebesgue measure (CD(0,n)) this is the concavity of `g_j^{1/(n-1)}` in Lemma 2; since the density `ρ` is multiplied afterwards, no smoothness of `ρ` is needed. So Lemma 2 agrees with a published theorem; the extension with a Lipschitz gradient is used there in the same way (Theorems 2.10 and 2.13).
 Theorem 1.5 there (needles with `∫f dμ_I = 0`) assumes `∫|f(x)|d(x_0,x)dμ < ∞`; Lemma 3 has no such assumption.
- M. Feldman, R. J. McCann, *Uniqueness and transport density in Monge's mass transportation problem*, Calc. Var. 15 (2002), 81–113, Theorem 1.2: for two densities with *compact support* there is exactly one optimal map that is monotone along rays. Proposition 3 (ii) is the version for the pair `(μ_C,μ)` without a moment condition. Existence of optimal maps for the cost `|x-y|` with a finite first moment is classical (see the references there).
- *Verdict.* The inequality of Corollary 2 and, for compactly supported densities, the structure in (a) and the uniqueness in Proposition 3 (ii) are known. I found no earlier proof of the sharp dilation inequality by a transference plan, no statement like Theorem 1 (b), and no version of (a) and of Proposition 3 without a moment condition: **new as far as I can tell**. Once (F2) is known, the step to dimension `n` is a combination of (F2) with the needle decomposition; the parts that need an argument of their own are the absence of moments, smoothness and full dimension.
