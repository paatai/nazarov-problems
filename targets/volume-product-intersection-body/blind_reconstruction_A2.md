Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): the volume product and the intersection body near ellipsoids (Part 2)

**State of this file: first version, 22 December 2026, in progress.** Statements: `blind_statements_A.md`, Part 2, md5 1e40d4e678b7478e816cb6740b97b0bd. Part 1 is not treated.

| Statement | Verdict | Where |
|---|---|---|
| 2.1, upper bound for every `c > (3/(n+1))^2` | **VALID**, complete proof | Sections 1–7 |
| 2.1, the constant cannot be smaller | **VALID**, complete proof | Section 8 |
| 2.2, cases (i) and (ii) | **VALID**, complete proof (from 2.1) | Section 9.1 |
| 2.3 | **VALID**, complete proof (from 2.1) | Section 9.2 |
| 2.4 | **VALID**, complete proof (from 2.1) | Section 9.3 |

*Corrections to the statements:* none is needed. No hints were used (level 1).

*Route.* Write `ρ_K = e^a`, `h_K = e^b`, `G = b-a >= 0`. To second order `𝒟(K) = n⟨G⟩-n^2 Var(a)`, and for smooth `a` also `⟨G⟩ ≈ ½⟨|∇a|^2⟩`. In spherical harmonics this gives the weights `w_l = (n/2)(l(l+n-2)-2n)`, which vanish for `l = 2`, and `K → IK` multiplies the component of degree `l` by `μ_l`, `|μ_2| = 1`, `μ_4 = 3/(n+1)`, `|μ_l| < μ_4` for `l >= 6`. For bodies that are not smooth `⟨G⟩` is *not* close to `½⟨|∇a|^2⟩` (Section 10), so Taylor's formula is not enough. It is replaced by two estimates that hold for all bodies near the ball, `c_0⟨|∇a|^2⟩ <= ⟨G⟩`, and `⟨G⟩ <= (½+2s)⟨|∇(low part of a)|^2⟩+C_s⟨|∇(high part of a)|^2⟩`. Both follow from convexity and the maximal theorem. The high part is harmless, because the Radon transform makes it small (`μ_l → 0`, here `n >= 3` is used).

## 0. What was read
- Read: the rules, `blind_statements_A.md` (both parts are in one file), the sheets N112 and N113. The papers named on these sheets were not opened. No other file of the target was opened.
- Disclosure: at 10:23 PT, in the same command that printed the rules, I listed the target folder. So I saw the names and sizes of its files before I had read that this is not allowed.
- I had worked before on another local theorem of this collection (N118, volumes of k-intersection bodies near ellipsoids). Nothing was copied from there; the estimates of Sections 3 and 5 below were found for this task.

## 1. Conventions and facts
`S = S^{n-1}`, `n >= 3`, `m = n-1`; `σ` is the rotation invariant *probability* measure on `S`; `⟨f⟩ = ∫f dσ`; `‖f‖` is the norm of `L^2(σ)`; `Var f = ‖f-⟨f⟩‖^2`; `d(u,v)` is the angle; `∇`, `Δ` are taken on `S`. All functions on `S` are even. `f = Σ_{l=0,2,4,…} f_l` is the expansion in spherical harmonics, `ν_l = l(l+n-2)`, `-Δf_l = ν_l f_l`, `P_L f = Σ_{l<=L} f_l`. For Lipschitz functions
 (1.1) `E(f) := ⟨|∇f|^2⟩ = Σ_l ν_l‖f_l‖^2`.
`C` and `c_0, c_1` are positive constants that depend only on `n`; `C_L`, `C_s` depend also on `L`, `s`. They may change from line to line. `Mf(v) = sup_{0<r<=π} ⨍_{B(v,r)}|f|dσ` is the maximal function on `S` (`B(v,r)` geodesic balls, `⨍` the average). `‖Mf‖ <= C‖f‖` by the Hardy–Littlewood maximal theorem, because `σ` is doubling.

**Bodies.** For a body `K` let `a = a_K = log ρ_K`, `b = b_K = log h_K` on `S`, and `G = G_K = b-a >= 0`. For `u,v ∈ S` with `⟨u,v⟩ > 0`: `ρ_K(u)⟨u,v⟩ <= h_K(v)`, with equality if and only if `v` is an outer normal of `K` at `ρ_K(u)u`. Hence
 (1.2) `b(v) = max_u [a(u)+log⟨u,v⟩]`.
As `|K| = κ_n⟨ρ_K^n⟩` and `|K°| = κ_n⟨h_K^{-n}⟩`,
 (1.3) `𝒟(K) = -log⟨e^{na}⟩-log⟨e^{-nb}⟩`.
`K` is called *η-round* if `|a|, |b| <= η` on `S`, that is `e^{-η}B ⊂ K ⊂ e^ηB`. Then `0 <= G <= 2η`, and in (1.2) only `u` with `-log cos d(u,v) = a(u)-b(v) <= 2η` can give the maximum. As `-log cos t >= t^2/2`:
 (1.4) if `v` is a normal of an η-round body at `ρ_K(u)u`, then `d(u,v) <= 2√η`.

**Linear maps.** `𝒟(TK) = 𝒟(K)` for `T ∈ GL(n)`. With `ρ_{IK}(x) = |K∩x^⊥|/|x| = lim_{ε→0}(2ε)^{-1}|{y ∈ K: |⟨x,y⟩| <= ε}|` one sees `ρ_{I(TK)}(x) = |det T|ρ_{IK}(T^*x)`. So `I(TK) = |det T|(T^*)^{-1}IK` and `𝒟(I(TK)) = 𝒟(IK)`.

**Radon transform.** `Rf(u)` is the average of `f` over the great sphere `S∩u^⊥`. So `A_K = κ_{n-1}R(ρ_K^{n-1})`. `R` commutes with rotations and multiplies harmonics of even degree `l` by the value at `0` of the Legendre polynomial of degree `l` in dimension `n`, normalized to be `1` at `1` (Funk–Hecke):
 (1.5) `λ_l = (-1)^{l/2} (1·3···(l-1))/((n-1)(n+1)···(n+l-3))`, `λ_0 = 1`.
(With `α = (n-2)/2` it is `C_l^α(0)/C_l^α(1)`, `C_{2j}^α(0) = (-1)^j(α)_j/j!`, `C_{2j}^α(1) = (2α)_{2j}/(2j)!`, `(2α)_{2j} = 4^j(α)_j(α+½)_j`, `(2j)! = 4^j j!(½)_j`; so `λ_{2j} = (-1)^j(½)_j/((n-1)/2)_j`.) Let `μ_l = (n-1)λ_l`. Then `μ_2 = -1`, `μ_4 = 3/(n+1)`, and `|μ_{l+2}| = |μ_l|(l+1)/(l+n-1)`. For `n >= 3` the sequence `|μ_l|`, `l >= 2`, is decreasing, and it tends to `0`, because `Σ_l (n-2)/(l+n-1) = ∞`. So with `μ := 3/(n+1)`
 (1.6) `μ_l^2 <= μ^2` for `l >= 4`, and `ε_L := sup_{l>L} μ_l^2 → 0` for `L → ∞`.

**Imported theorems.** Busemann: `IK` is convex for a body `K`. Blaschke–Santaló: `𝒟(K) >= 0`, with equality only for ellipsoids. John: every body has a linear image between `B` and `√n B`. Minkowski's first inequality for mixed volumes. Blaschke's selection theorem, Rademacher's theorem, the maximal theorem, and Poincaré's inequality `⨍_Q|f-f_Q| <= C r⨍_Q|∇f|` for balls `Q ⊂ R^m` of radius `r`.

## 2. The functional 𝒟 to second order
**Lemma 1.** *There is `C` such that for every η-round body, `η <= 1`:* `|𝒟(K)-(n⟨G⟩-n^2 Var a)| <= C√η(⟨G⟩+Var a)`.

*Proof.* Let `f` be continuous, `|f| <= η <= 1`, `f_0 = f-⟨f⟩`. From `|e^x-1-x-x^2/2| <= |x|^3e^{|x|}` with `x = nf_0`, `|x| <= 2nη`, we get `⟨e^{nf_0}⟩ = 1+(n^2/2)Var f+r`, `|r| <= CηVar f`. Since `Var f <= η^2` and `⟨e^{nf_0}⟩ >= 1`, taking logarithms gives
 `log⟨e^{nf}⟩ = n⟨f⟩+(n^2/2)Var f+r'`, `|r'| <= CηVar f`.
We use this for `f = a` and for `f = -b` in (1.3): `𝒟(K) = n⟨G⟩-(n^2/2)(Var a+Var b)+r''`, `|r''| <= Cη(Var a+Var b)`. Now `b-⟨b⟩ = (a-⟨a⟩)+(G-⟨G⟩)` and `‖G-⟨G⟩‖^2 <= ⟨G^2⟩ <= 2η⟨G⟩`. Hence
 `|Var b-Var a| <= 2(Var a)^{1/2}(2η⟨G⟩)^{1/2}+2η⟨G⟩ <= √η Var a+4√η⟨G⟩`. ∎

## 3. The gap controls the full energy
**Lemma 2.** *There are `c_0 > 0` and `η_0 ∈ (0,1)` such that `⟨G⟩ >= c_0E(a)` for every η_0-round body.*

*Proof.* `a` is Lipschitz, so it is differentiable at almost every `u ∈ S`. Let `u` be such a point and `v` the outer unit normal of `K` at `ρ_K(u)u`. The gauge function `N(x) = |x|e^{-a(x/|x|)}` has at `u` the gradient `v/h_K(v)`; its part tangential to `S` is `-e^{-a(u)}∇a(u)` and its radial part is `N(u) = e^{-a(u)}`. So with `r = d(u,v)`
 (3.1) `|∇a(u)| = tan r`, and `r <= 2√η_0 <= 1` by (1.4).
For `w ∈ S` with `⟨u,w⟩, ⟨v,w⟩ > 0` we have `h_K(w) >= ρ_K(u)⟨u,w⟩` and `ρ_K(w)⟨w,v⟩ <= h_K(v) = ρ_K(u)⟨u,v⟩`. Dividing,
 (3.2) `e^{G(w)} = h_K(w)/ρ_K(w) >= ⟨u,w⟩⟨v,w⟩/⟨u,v⟩`.
Let `z` be the midpoint of the arc `uv` and `d(w,z) <= r/8`. With a unit vector `e ⊥ z`, `u = cos(r/2)z+sin(r/2)e` and `v = cos(r/2)z-sin(r/2)e`. So
 `⟨u,w⟩⟨v,w⟩ = cos^2(r/2)⟨z,w⟩^2-sin^2(r/2)⟨e,w⟩^2 >= cos^2(r/2)cos^2(r/8)-sin^2(r/2)sin^2(r/8) = cos(5r/8)cos(3r/8) = ½(cos r+cos(r/4))`,
and by (3.2), as `cos(r/4)/cos r >= 1+cos(r/4)-cos r`,
 `e^{G(w)} >= 1+½(cos(r/4)-cos r) = 1+sin(5r/8)sin(3r/8) >= 1+cr^2`.
Hence `G >= c_1r^2` on `B(z,r/8)`. This ball lies in `B(u,r)`, and its measure is at least `cσ(B(u,r))`. With (3.1)
 `|∇a(u)| <= 2r <= C⨍_{B(z,r/8)}√G dσ <= C⨍_{B(u,r)}√G dσ <= C·M(√G)(u)` for almost every `u`.
(For `r = 0` this is trivial.) By the maximal theorem in `L^2`, `E(a) <= C‖√G‖^2 = C⟨G⟩`. ∎

*Remark.* Pointwise nothing of this kind is true: near a point where the normal jumps, `G` can be small although `|∇a|` is not. Therefore one has to use the average over the ball, and the square root (the maximal operator is bounded on `L^2`, not on `L^1`).

## 4. Low frequencies from below, with the sharp constant
**Lemma 3.** *For every `L >= 2` there are `C_L` and `η(L) > 0` such that for every η-round body with `η <= η(L)`:* `⟨G⟩ >= ½E(P_La)-C_LηVar a`.

*Proof.* Let `q = a-⟨a⟩` and `g = P_Lq`. Then `g` lies in the finite-dimensional space `𝓗_L` of the harmonics of even degree between `2` and `L`. All norms on `𝓗_L` are equivalent, so `‖g‖_{C^3(S)} <= C_L‖g‖ <= C_L‖q‖ <= C_Lη`. For `g ∈ 𝓗_L` let
 `T_g(v) = (v+∇g(v))/|v+∇g(v)|`; so `⟨v,T_g(v)⟩ = (1+|∇g(v)|^2)^{-1/2}`, because `∇g(v) ⊥ v`.
If `‖g‖` is small, then `T_g` is `C^1`-close to the identity, hence a diffeomorphism of `S`. Let `J_g` be the density of the image of `σ` under `T_g`: `∫f∘T_g dσ = ∫fJ_g dσ`. The map `(g,x) ↦ J_g(x)` is smooth for small `g`, and `J_0 = 1`. Its derivative with respect to `g` at `g = 0` is `g ↦ -Δg`, because for smooth `f`
 `(d/dt)∫f∘T_{tg}dσ|_{t=0} = ∫⟨∇f,∇g⟩dσ = -∫fΔg dσ`.
By Taylor's formula `|J_g-1+Δg| <= C_L‖g‖^2` on `S` if `‖g‖ <= c_L`. Now we take `u = T_g(v)` in (1.2), with `g = P_Lq`:
 `b(v) >= a(T_g(v))-½log(1+|∇g(v)|^2) >= a(T_g(v))-½|∇g(v)|^2`.
We integrate over `v`. As `⟨q⟩ = 0`,
 `⟨G⟩ = ⟨b⟩-⟨a⟩ >= ∫q∘T_g dσ-½E(g) = ∫qJ_g dσ-½E(g) >= -∫qΔg dσ-C_L‖g‖^2‖q‖-½E(g) = ½E(g)-C_L‖g‖^2‖q‖`,
since `-∫qΔg dσ = Σ_{l<=L}ν_l‖q_l‖^2 = E(g)`. Finally `E(g) = E(P_La)` and `‖g‖^2‖q‖ <= ηVar a`. ∎

## 5. The gap from above: sharp for low frequencies, bounded for high ones
**Lemma 4.** *For every `L >= 2` and `0 < s <= 1/4` there are `C_s` (independent of `L`) and `η(L,s) > 0` such that for every η-round body with `η <= η(L,s)`:* `⟨G⟩ <= (½+2s)E(P_La)+C_sE(a-P_La)`.

*Proof.* Let `g = P_La`, `e = a-g`. As in Section 4, `‖g-⟨g⟩‖_{C^2(S)} <= C_Lη`. By (1.2) and (1.4) the maximum that gives `b(v)` is attained at a point `u` with `d(u,v) <= r_0 := 2√η`. As `log cos t <= -t^2/2`,
 `G(v) <= max_{d(u,v)<=r_0}[a(u)-a(v)-½d(u,v)^2] <= Φ(v)+Ψ(v)`,
 `Φ(v) = max_{d(u,v)<=r_0}[g(u)-g(v)-½(1-s)d(u,v)^2]`, `Ψ(v) = max_{d(u,v)<=r_0}[e(u)-e(v)-½s d(u,v)^2]`.
*The low part.* Taylor's formula along the geodesic gives `g(u)-g(v) <= |∇g(v)|d+C_Lηd^2`. If `C_Lη <= s/2`, then
 `Φ(v) <= max_{t>=0}[|∇g(v)|t-½(1-2s)t^2] = |∇g(v)|^2/(2(1-2s)) <= (½+2s)|∇g(v)|^2`.
*The high part.* We claim
 (5.1) `Ψ(v) <= C_s(M(|∇e|)(v))^2` for every `v ∈ S`.
With the maximal theorem this gives `⟨Ψ⟩ <= C_sE(e)`, and the lemma follows.

*Proof of (5.1).* Fix `v`. For `y ∈ v^⊥`, `|y| <= 1`, let `u(y) = (v+y)/√(1+|y|^2)` (central projection). For a function `f` on `S` let `f~(y) = f(u(y))`. The map `y ↦ u(y)` does not increase distances, it maps `{|y| < τ}` onto `B(v,arctan τ)`, and on `{|y| <= 1}` the measures `dy` and `dσ` are comparable.

(i) *`a~(y)-(3/2)|y|^2` is concave on `{|y| <= 1}`, if `η <= 1/6`.* With the gauge function `N`, `a~(y) = ½log(1+|y|^2)-log N(v+y)`. The Hessian of the first term is at most `Id`. `N` is convex; it is the support function of `K° ⊂ e^ηB`, so its Lipschitz constant is at most `e^η`; and `N(v+y) >= e^{-η}`. If `N` is of class `C^2`, then `D^2(-log N) = -D^2N/N+DN⊗DN/N^2 <= e^{4η}Id <= 2Id`. In general apply this to convolutions of `N` with smooth kernels and pass to the limit.

(ii) `g~` has a Hessian `>= -C_Lη Id >= -Id`. So `e~(y)-2|y|^2` is concave on `{|y| <= 1}`.

(iii) Let `u(y_1)` be a point where the maximum `Ψ(v)` is attained, and `t = |y_1| = tan d(u(y_1),v) <= tan r_0 <= 1/3`. Let `k = e~-e~(0)`. As `arctan t >= (π/4)t` for `t <= 1`, and `(π/4)^2 >= ½`,
 `k(y_1) = Ψ(v)+½s(arctan t)^2 >= Ψ(v)+(s/4)t^2 >= (s/4)T^2`, where `T := max(t,Ψ(v)^{1/2})`.
We may assume `T > 0`. `Ψ(v) <= max e-min e <= C_Lη`, so `T <= 1/3` if `η` is small. The points `0` and `y_1` lie in `{|y| <= T}`.

(iv) *Upper bound for `k(y_1)-k(0)`.* The function `φ(y) = 2|y|^2-k(y)` is convex on `{|y| <= 1}`. Let `0 < θ <= 1` and `λ = θT`; all balls below lie in `Q := {|y| < 3T}`. For a ball `B'` let `k_{B'}` be the mean of `k`. The mean of `|y|^2` over the ball `B(p,λ) ⊂ R^m` is `|p|^2+c_mλ^2`, `c_m = m/(m+2) < 1`. From `φ(y_1) >= 2φ(y_1+z)-φ(y_1+2z)`, averaged over `|z| < λ`,
 `k(y_1) = 2|y_1|^2-φ(y_1) <= 2k_{B(y_1,λ)}-k_{B(y_1,2λ)}+4c_mλ^2`;
from `φ(0) <= φ_{B(0,λ)}` we get `k(0) >= k_{B(0,λ)}-2c_mλ^2`. So
 `k(y_1)-k(0) <= 2k_{B(y_1,λ)}-k_{B(y_1,2λ)}-k_{B(0,λ)}+6λ^2`.
The sum of the coefficients of the three means is `0`. By Poincaré's inequality each mean differs from `k_Q` by at most `(3/θ)^m⨍_Q|k-k_Q| <= C(3/θ)^m T⨍_Q|∇k|`. Hence
 `(s/4)T^2 <= k(y_1)-k(0) <= C_θT⨍_Q|∇e~|dy+6θ^2T^2`.
We choose `θ` with `6θ^2 = s/8` and get `T <= C_s⨍_Q|∇e~|dy <= C_s⨍_{B(v,arctan 3T)}|∇e|dσ <= C_sM(|∇e|)(v)`. Since `Ψ(v) <= T^2`, (5.1) is proved. ∎

*Remark.* For `L = 0` and `s = 1/4` the same proof gives `⟨G⟩ <= CE(a)`. So `⟨G⟩` and `E(a)` are comparable for all bodies near the ball, but no better: see Section 10.

## 6. The intersection body, and the position of K
**Lemma 5.** *Let `K` be η-round, `η <= η_0`, `⟨a⟩ = 0`. Then `K' = κ_{n-1}^{-1}IK` is an nη-round body, and* `a_{K'} = (n-1)Ra+f` *with* `E(f) <= Cη^2E(a)`.

*Proof.* `ρ_{K'} = R(e^{(n-1)a})` takes values in `[e^{-(n-1)η},e^{(n-1)η}]`, so `e^{-(n-1)η}B ⊂ K' ⊂ e^{(n-1)η}B`; `K'` is convex by Busemann's theorem. Let `p = R(e^{(n-1)a})-1`, `F = e^{(n-1)a}-1-(n-1)a`. Then `p = (n-1)Ra+RF`, `|p| <= Cη`. `R` maps Lipschitz functions to Lipschitz functions, and by (1.1) and `|λ_l| <= 1`, `E(Rf) <= E(f)`. As `∇F = (n-1)(e^{(n-1)a}-1)∇a`, `E(RF) <= E(F) <= Cη^2E(a)`, so also `E(p) <= CE(a)`. Finally `a_{K'} = log(1+p)` and
 `∇a_{K'}-(n-1)∇Ra = ∇p((1+p)^{-1}-1)+∇RF`. ∎

**Lemma 6.** *Let `d_BM(K,B) <= 1+δ`, `0 < δ <= δ_0`. There is `T ∈ GL(n)` such that `K_1 = TK` is η-round with `η = Cδ`, `⟨a⟩ = 0` for `a = a_{K_1}`, and* `‖a_2‖^2 <= Cη^2Σ_{l>=4}‖a_l‖^2`.

*Proof.* There is an ellipsoid `𝓔` with `𝓔 ⊂ K ⊂ t𝓔`, `t = 1+2δ`. By a linear map we may assume `𝓔 = B`. Let `β = κ_n/(n+2)`, so `∫_B x⊗x dx = βId`, and `Mat = ∫_K x⊗x dx`. Then `βId <= Mat <= t^{n+2}βId`. Let `A = (Mat/β)^{-1/2}`, so `t^{-(n+2)/2}Id <= A <= Id`. The body `AK` satisfies `∫_{AK}x⊗x dx = det(A)A Mat A = det(A)βId` and `t^{-(n+2)/2}B ⊂ AK ⊂ tB`. A dilation gives `⟨a⟩ = 0`; it changes `a` and `b` by a constant of absolute value at most `½(n+2)log t`. So the new body `K_1` is η-round with `η = (n+2)log t <= 2(n+2)δ`. For `K_1` the integral
 `∫_{K_1}⟨x,θ⟩^2dx = (κ_n n/(n+2))∫_S e^{(n+2)a(v)}⟨v,θ⟩^2dσ(v)`
does not depend on `θ ∈ S`. The functions `⟨·,θ⟩^2-1/n` span the harmonics of degree `2`, so the component of degree `2` of `e^{(n+2)a}` is `0`. With `F = e^{(n+2)a}-1-(n+2)a`, `|F| <= C|a|^2 <= Cη|a|`, this says `(n+2)a_2 = -F_2`. So `‖a_2‖ <= Cη‖a‖`, and `‖a‖^2 = ‖a_2‖^2+Σ_{l>=4}‖a_l‖^2`. For small `η` the claim follows. ∎

## 7. Statement 2.1, upper bound
Let `c > μ^2 = (3/(n+1))^2`; we may assume `c <= 1`. Let `d_BM(K,B) <= 1+δ`. Both `𝒟(K)` and `𝒟(IK)` are invariant under linear maps of `K`. So by Lemma 6 we may assume: `K` is η-round with `η = Cδ`, `⟨a⟩ = 0`, and `‖a_2‖^2 <= Cη^2Σ_{l>=4}‖a_l‖^2`. We choose `s ∈ (0,1/16]`, then `L >= 4`, then `η`, in this order; "for small η" means `η <= η(n,s,L)`. Put
 `w_l = (n/2)(ν_l-2n) = (n/2)ν_l-n^2`, `W = Σ_{4<=l<=L}w_l‖a_l‖^2`, `H = Σ_{l>L}ν_l‖a_l‖^2`.
For `l >= 4` we have `ν_l >= 4(n+2) >= 4n`, so `(n/4)ν_l <= w_l <= (n/2)ν_l`. For `l = 2`: `ν_2 = 2n`, `w_2 = 0`. Therefore
 (7.1) `Σ_{l>=4}‖a_l‖^2 <= W+H`, `‖a_2‖^2 <= Cη^2(W+H)`, `E(a) <= C(W+H)`.

**Lower bound for 𝒟(K).** *With `c_1 = nc_0/8`: if `sc_0ν_L >= 8n` and `η` is small, then*
 (7.2) `𝒟(K) >= (1-9s)W+c_1sH`.
By Lemma 1, for small `η`, `𝒟(K) >= n(1-s)⟨G⟩-(n^2+s)‖a‖^2`. By Lemmas 2 and 3
 `⟨G⟩ = (1-s)⟨G⟩+s⟨G⟩ >= (1-s)(½E(P_La)-C_Lη‖a‖^2)+sc_0E(a)`.
So if `nC_Lη <= s`,
 `𝒟(K) >= Σ_{2<=l<=L}[(n/2)(1-s)^2ν_l-n^2-2s]‖a_l‖^2+Σ_{l>L}[n(1-s)sc_0ν_l-n^2-2s]‖a_l‖^2`.
- `4 <= l <= L`: the bracket is at least `w_l-nsν_l-2s >= w_l-2nsν_l >= (1-8s)w_l`.
- `l > L`: the bracket is at least `(n/2)sc_0ν_l-2n^2 >= (n/4)sc_0ν_l`.
- `l = 2`: the bracket is at least `-2n^2s-2s >= -n^2`, and `n^2‖a_2‖^2 <= Cη^2(W+H)`.

Together `𝒟(K) >= (1-8s)W+2c_1sH-Cη^2(W+H)`, which gives (7.2) for small `η`.

**Upper bound for 𝒟(IK).** *For small `η`*
 (7.3) `𝒟(IK) <= (1+Cs)μ^2W+C_sε_LH+C_sη^2(W+H)`.
Let `K' = κ_{n-1}^{-1}IK`, `a' = a_{K'}`, `G' = G_{K'}`; `𝒟(IK) = 𝒟(K')`. By Lemma 5, `K'` is nη-round, `a'_l = μ_la_l+f_l` for `l >= 2`, and `Σν_l‖f_l‖^2 <= Cη^2E(a)`. By Lemma 1 and Lemma 4 for the body `K'`, for small `η`,
 `𝒟(K') <= (n+s)⟨G'⟩-(n^2-s)Var a'`, `⟨G'⟩ <= (½+2s)E(P_La')+C_sE(a'-P_La')`.
By `‖x+y‖^2 <= (1+s)‖x‖^2+(2/s)‖y‖^2` and `‖x+y‖^2 >= (1-s)‖x‖^2-(1/s)‖y‖^2`
 `E(P_La') <= (1+s)Σ_{2<=l<=L}ν_lμ_l^2‖a_l‖^2+C_sη^2E(a)`,
 `E(a'-P_La') <= 2ε_LH+Cη^2E(a)`,
 `Var a' >= (1-s)Σ_{2<=l<=L}μ_l^2‖a_l‖^2-C_sη^2E(a)`.
So `𝒟(IK) <= Σ_{2<=l<=L}B_lμ_l^2‖a_l‖^2+C_sε_LH+C_sη^2E(a)`, where
 `B_l = (n+s)(½+2s)(1+s)ν_l-(n^2-s)(1-s) <= (n/2)ν_l-n^2+Csν_l`.
For `4 <= l <= L` this is at most `(1+Cs)w_l`, and `μ_l^2 <= μ^2`. For `l = 2` it is at most `C`, and `‖a_2‖^2 <= Cη^2(W+H)`. With (7.1) this proves (7.3).

**Conclusion.** The constants `C` in (7.3) and `c_1` depend only on `n`. Choose first `s` with `(1+Cs)μ^2 < c(1-9s)`; then `L` with `C_sε_L <= ½c·c_1s` (possible by (1.6)) and `sc_0ν_L >= 8n`; then `η`, that is `δ`, so small that (7.2) and (7.3) hold and
 `(1+Cs)μ^2+C_sη^2 <= c(1-9s)`, `C_sη^2 <= ½c·c_1s`.
Then `𝒟(IK) <= c[(1-9s)W+c_1sH] <= c𝒟(K)`. ∎

## 8. Statement 2.1, the constant is sharp
Let `Y ≠ 0` be a real spherical harmonic of degree `4`, and let `K_ε` be the set with `ρ = e^{εY}`. Its gauge function `|x|exp(-εY(x/|x|))` is even, positively homogeneous of degree `1` and smooth outside `0`; on `x^⊥`, `|x| = 1`, its Hessian is `Id+O(ε)`. So `K_ε` is a body for small `ε > 0`. It is η-round with `η = ε max|Y|` (`max b = max a`, `min b >= min a`), and `d_BM(K_ε,B) <= e^{2η} → 1`. We have `a = εY`, `⟨a⟩ = 0`, `P_4a = a`. All `o(1)` are for `ε → 0`.

*`𝒟(K_ε)`.* By Lemma 4 with `L = 4` and any fixed `s`, `⟨G⟩ <= (½+2s)E(a)` for small `ε`. So `⟨G⟩ <= (½+o(1))E(a)`, and by Lemma 1
 `𝒟(K_ε) <= (n/2+o(1))E(a)-(n^2-o(1))‖a‖^2 = (w_4+o(1))ε^2‖Y‖^2`.
It is positive, because it is `0` only for ellipsoids, and by Lemmas 1 and 3 also `𝒟(K_ε) >= (w_4-o(1))ε^2‖Y‖^2 > 0`.

*`𝒟(IK_ε)`.* By Lemma 5, `a' = εμY+f`, `E(f) <= Cη^2E(a) = O(ε^4)`. So `E(P_4a') = (1+o(1))ε^2μ^2ν_4‖Y‖^2` and `Var a' = (1+o(1))ε^2μ^2‖Y‖^2`. By Lemma 3 with `L = 4`, `⟨G'⟩ >= ½E(P_4a')-o(1)Var a'`, and by Lemma 1
 `𝒟(IK_ε) >= (n-o(1))⟨G'⟩-(n^2+o(1))Var a' >= (w_4-o(1))μ^2ε^2‖Y‖^2`.
Hence `liminf 𝒟(IK_ε)/𝒟(K_ε) >= μ^2`. If `c < μ^2`, then `𝒟(IK_ε) > c𝒟(K_ε)` for all small `ε`. ∎

## 9. Statements 2.2, 2.3 and 2.4
### 9.1 Statement 2.2
In both cases we show
 (9.1) `|IK||(IK)°| <= (C_2/C_1)^n|K||K°|`, that is `𝒟(IK) >= 𝒟(K)-n log(C_2/C_1)`.
With `𝒟(IK) <= c𝒟(K)` from 2.1 this gives `(1-c)𝒟(K) <= n log(C_2/C_1)`.

*(i)* `ρ_{K°} = 1/h_K`, so the assumption says `C_1ρ_{K°} <= ρ_{IK} <= C_2ρ_{K°}`, that is `C_1K° ⊂ IK ⊂ C_2K°`. So `|IK| <= C_2^n|K°|`, and `(IK)° ⊂ C_1^{-1}K` gives `|(IK)°| <= C_1^{-n}|K|`.

*(ii)* `L := (IK)°` is a convex body with `h_L = 1/ρ_{IK} = 1/A_K` (Busemann). By Minkowski's first inequality
 `|K|^{(n-1)/n}|L|^{1/n} <= (1/n)∫h_L dS_K = (1/n)∫A_K^{-1}f_K du <= (C_2/n)∫A_K^n du = C_2|IK|`.
By `A_K^n <= C_1^{-n/(n+1)}f_K^{n/(n+1)}`, Hölder's inequality with the exponents `(n+1)/n`, `n+1`, and `|K| = (1/n)∫h_Kf_K du`,
 `|IK| <= C_1^{-n/(n+1)}(1/n)∫(h_Kf_K)^{n/(n+1)}h_K^{-n/(n+1)}du <= C_1^{-n/(n+1)}|K|^{n/(n+1)}|K°|^{1/(n+1)}`.
So `|K|^{n-1}|(IK)°| <= C_2^n|IK|^n` and `|IK|^{n+1} <= C_1^{-n}|K|^n|K°|`. The product of the two is (9.1). ∎

*Check.* For `C_1 = C_2` we get `𝒟(K) = 0`: a body near the ball that satisfies the equation of Problem 5 or of Problem 8 is an ellipsoid. This is the theorem of Alfonseca, Nazarov, Ryabogin and Yaskin quoted on the sheets.

### 9.2 Statement 2.3
As `3/(n+1) <= 3/4`, it is enough to treat `(3/(n+1))^2 < c < 1` (a smaller `c` gives a stronger statement). Let `δ` be as in 2.1 for this `c`.
(a) *There is `ε > 0` such that `𝒟(L) <= ε` implies `d_BM(L,B) <= 1+δ`.* Otherwise there are bodies `L_j` with `𝒟(L_j) → 0`, `d_BM(L_j,B) > 1+δ`. By John's theorem we may assume `B ⊂ L_j ⊂ √n B`, and by Blaschke's selection theorem `L_j → L`. `𝒟` and `d_BM(·,B)` are continuous, so `𝒟(L) = 0`, `L` is an ellipsoid, and `d_BM(L_j,B) → 1`, a contradiction.
(b) *If `d_BM(K,B) <= 1+δ'`, then `𝒟(K) <= n log(1+2δ')`*, because `𝓔 ⊂ K ⊂ t𝓔` implies `|K||K°| >= |𝓔||(t𝓔)°| = t^{-n}κ_n^2`.
Let `δ' <= δ` with `n log(1+2δ') <= ε`. If `d_BM(K,B) <= 1+δ'`, then by induction `𝒟(I^mK) <= c^m𝒟(K) <= ε` for all `m >= 0`: from this and (a), `d_BM(I^mK,B) <= 1+δ`, and 2.1 for the body `I^mK` (convex by Busemann's theorem, and `= -I^mK`) gives `𝒟(I^{m+1}K) <= c𝒟(I^mK) <= c^{m+1}𝒟(K)`. ∎

### 9.3 Statement 2.4
*(b) ⇒ (a).* `𝒟(IK) <= c_n𝒟(K) <= 𝒟(K)`, because `𝒟(K) >= 0`; this is the inequality in (a). If there is equality, then `(1-c_n)𝒟(K) <= 0`, so `𝒟(K) = 0` and `K` is an ellipsoid. (For ellipsoids there is equality, both sides are `κ_n^2`.)
*(a) ⇒ (b).* Fix `c` with `(3/(n+1))^2 < c < 1` and the `δ` of 2.1. For `d_BM(K,B) <= 1+δ` we have `𝒟(IK) <= c𝒟(K)`. Let `𝒦` be the set of the bodies `K` with `B ⊂ K ⊂ √n B` and `d_BM(K,B) >= 1+δ`. It is compact in the Hausdorff metric, and every body with `d_BM(K,B) > 1+δ` has a linear image in `𝒦`. On `𝒦` the functions `𝒟(K)` and `𝒟(IK)` are continuous (`ρ_K`, `h_K`, `A_K`, `h_{IK}` depend continuously on `K` in the uniform norm), `𝒟(K) > 0`, and `𝒟(IK) < 𝒟(K)` by (a). So `c' = max_𝒦 𝒟(IK)/𝒟(K) < 1`, and `c_n = max(c,c')` has the property (b). (If `𝒦` is empty, take `c_n = c`.) ∎
