Curated by Paata Ivanisvili

# Hostile audit A2 of `constructor_A2.md` (N114: a global theorem for polars of zonoids)

22 December 2026, 07:40–08:20 PT; final version. Audited: `constructor_A2.md`, md5 `2252f4d93381babaf41609a6eb102e4a`, and `code_A/verify_theorem4.py`, md5 `ef5f7e3c8bf00cbe0a935b9529eee849`. Part 1 (`constructor_A.md`) is used as verified. No `blind_*` file of part 2 was opened.
Notation: ρ = ρ_K, y = log ρ, x = |∇y|, avg = mean over S², D = avg x², M₀ = (π²/4−1)^{1/2} = 1.2113…, C = cosine transform (𝒞 in the file), R = Funk transform.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 4** (K° a zonoid, all central sections of the same perimeter ⇒ K is a ball; no closeness to the ball) | **VALID** (computer-assisted: three elementary inequalities, verified again with an own program and another method) |
| **Theorem 5** (the same in a Hausdorff neighbourhood of this class, per_K ≡ 2π) | **VALID** |
| **Proposition 6** (per_K ≡ 2π and 𝒯(K) ≥ 0 ⇒ K is a ball) | **VALID** |
| The expectation "𝒯(K) ≥ 0 for all convex K" (ledger, Sections 6.1, 6.3, last line of the sheet text; labelled open) | **FALSE** (Section 5; my remark). Theorems 4, 5 and Proposition 6 are not affected |
| Examples (ellipsoids, ℓ_p³ for 1 ≤ p ≤ 2, polars of zonotopes) | correct |
| Novelty of Theorems 4 and 5 | **NEW AS FAR AS WE CAN TELL** |
| Proposed sheet text | VALID WITH FIXES (F1, F4, F5); wording in Section 7 |

N114 stays partial: the class of polars of zonoids is closed and has no interior points in the space of convex bodies, and nothing is claimed for general convex bodies far from the ball.

## 2. Line-by-line check

- **(1.1), (1.2).** per_K ≥ Rρ. The mean of per_K over u is 2π·avg[ρ𝓔(x)] (incidence formula; the derivative of ρ in the direction orthogonal to u is |∇ρ| cos ψ). 1 ≤ 𝓔(x) ≤ (1+x²/2)^{1/2} ≤ 1+x²/4. Correct.
- **(1.3).** Rhombus with vertices ±Mx_M, ±ρ(e)e: 4(M²+ρ(e)²)^{1/2} ≤ 2π. So K∩x_M^⊥ lies in a disc of radius (π²/4−M²)^{1/2}, and its perimeter is 2π. Correct; needs per_K ≡ 2π only.
- **(1.4).** All cases checked. (i) The supporting plane of K at μx_m is orthogonal to x_m because μB ⊂ K touches there. (ii) A direction e ⊥ x_m with ρ(e) ≤ 1 exists by (1.1). (iii) The supporting line of the section S at (r,0), r = ρ(e), is not {s = 0}, since (0,±μ) ∈ S are on both sides; so it is a − cs = r, and by symmetry S ⊂ {|a−cs| ≤ r} ⊂ {|a−cs| ≤ 1}. (iv) S ⊂ {|s| ≤ μ}, S ⊂ M₀B.
  So S ⊂ Π_c with c ≥ 0 (reflection), and per S = 2π. (v) c ≤ c_s = 0.1324…: the parallelogram lies in the disc, half perimeter ≤ 3.1298. c_s ≤ c ≤ 3: exactly two opposite vertices are cut off; the other two lie in the disc, and the line a − cs = 1 meets the circle a second time only at s₂ < −0.56 (both checked with interval arithmetic), so the formula for the half perimeter is right. c ≥ 3: strip of half-width ≤ 1/√10, half perimeter ≤ 2.979. Compared with a direct polygon computation for 67 values of c in [0,50]: difference ≤ 6·10⁻⁹, largest half perimeter 3.126 on that grid.
- **Lemma 2.1.** Signs and constants: Rb = Δw+2w for w = Cb; ∫Cb = π∫b; ρ∇p = −p∇ρ, so −∫⟨∇ρ,∇p⟩ = ∫x²; ∫b_δ = 4 avg p. If p = ½∫|⟨·,u⟩|dν, the mollified measure has a smooth density ≥ 0, equal to b_δ by injectivity of C on even functions. The limit δ → 0 needs only ∇p_δ → ∇p in L², true for Lipschitz p (continuity of rotations in L²). ρ is not mollified. (2.1) is correct. Tested on a random polynomial p: both identities to 10 digits.
- **Lemma 3.1.** Step 1: correct. Step 2: ½ − (k/4)e^y ≥ ½ − 1.612·M₀/4 > 0; φ_k is concave, so m_k ≤ avg y ≤ log avg ρ ≤ 0. (3.2) and the inequality of the arithmetic and geometric means give m_k ≥ −0.4, with the same k in (3.2) and in m_k. Step 3: k ↦ m_k is continuous; h(1) ≤ 0 because m₁ ≤ 0 and T ≥ 1; h(1.612) ≥ 0 because T(m)e^{−m} is decreasing in m and at most 1.08e^{0.4} = 1.61118.
  So the order is: y given → m_k for all k → k with ke^{m_k} = T(m_k) → m, τ. No circle. Step 4: the bracket in (3.3) equals e^{−y}−1+k(e^y−1) (recomputed); τe^z = ke^y < 2 in the whole range. Step 5: (a) gives 1 − avg ρ ≤ ¼avg[ρx²]; Poincaré with the eigenvalue 6 for even functions; the term 0.93mΦ has mean 0. Equality P = 0 only at m = z = 0. Correct. Expansion at 0: P = ½m²+0.035|m|z+½z²+…, positive definite.
- **Both range ends** ρ = 0.56 and ρ = M₀ occur in (3.2) and (3.3) and are covered. The smallest value of P/(m²+z²) on a grid is 0.027, at m = −0.4, ρ = M₀; so the constants are not wasteful but there is room.
- **Theorem 5.** (1.3) and (1.4) hold for every convex body with per_K ≡ 2π, so all K_n lie between 0.56B and M₀B; Blaschke's selection theorem; sections by u^⊥ converge because all bodies contain a fixed ball; polarity is continuous there; the class of zonoids is closed; Theorem 4 and then Theorem 1 of part 1. Correct.
- **Proposition 6.** With per_K ≡ 2π, 𝒯(K) = 8π(avg(1/ρ) − 1 − ½D), and (b) of Lemma 3.1 is 𝒯(K) ≥ 0. Correct. (6.1) is correct (tested on a random polynomial: 10 digits).

## 3. The interval arithmetic
`verify_theorem4.py` rerun: identical output. Reading: trapezoidal and midpoint rule bound the integral of the concave integrand from below and from above; monotonicity in z; mean value form in z; the formulas for the second derivatives of P (recomputed) and the critical point (0,0) are right. Two harmless blemishes: a few interval end points are rounded to nearest (10⁻¹⁵, against margins ≥ 10⁻⁵), and the parameters (s,ℓ′) are computed but not printed.

**Own verification** (`code_audit_A2/verify_own.py`, Arb ball arithmetic, 1 second): Φ in closed form, Φ(z) = ½[Ψ(√(2−τe^z)) − Ψ(√(2−τ))] with Ψ(t) = 2t − √2 log((√2+t)/(√2−t)); in (3.2) the left side is convex in ρ and the right side monotone in ρ and k; in (3.3) a mean value form in both variables on both sides of the kink m = −0.16; near (0,0) an own computation of the Hessian (det ≥ 0.647). All of (V1), (V2), (V3) hold.
Parameters for (3.2), k-intervals [1+0.02i, 1.02+0.02i], last one [1.60,1.612], s/ℓ′: 1.59/3.185 1.58/3.168 1.58/3.188 1.58/3.209 1.58/3.231 1.58/3.253 1.58/3.276 1.57/3.259 1.57/3.283 1.57/3.307 1.57/3.332 1.56/3.316 1.56/3.342 1.56/3.368 1.56/3.396 1.55/3.381 1.55/3.410 1.55/3.439 1.55/3.470 1.54/3.457 1.54/3.489 1.54/3.523 1.53/3.512 1.53/3.548 1.52/3.537 1.52/3.577 1.52/3.618 1.51/3.611 1.51/3.656 1.50/3.652 1.50/3.687.

## 4. Fixes (none affects Theorems 4, 5 or Proposition 6)
- **F1 (required).** Ledger ("𝒯(K) ≥ 0 for all convex K [open; numerical support]"), Section 6.1 ("we may ask for its sign"), 6.3 (first item) and the last sentence of the sheet text ("in numerical experiments this quantity is positive for all convex bodies"): positivity for all convex bodies is false, see Section 5. Say "for all bodies that were tested", and do not present the sign of 𝒯 as the remaining problem.
- **F2.** Section 6.4 ("it is enough to show 𝒯(K) ≥ −cD"): this is the right form of the reduction, but it is stated without proof. It holds with c = 8π/200, see Section 5(c).
- **F3.** (3.2): print the parameters (table above).
- **F4.** Remark at the end of Section 4: add the hypothesis that K° is a zonoid. In elementary form Proposition 6 reads: per_K ≡ 2π and avg(1/ρ) ≥ 1+½avg|∇log ρ|² imply K = B. This form should be on the sheet; it needs no cosine transform.
- **F5.** Examples: zonotopes with interior points; "C^k, k ≥ 4" (then C⁻¹p is close to 1/π in C⁰). For ℓ_p, 1 ≤ p ≤ 2, quote the embedding of L_p into L_1 (Bretagnolle, Dacunha-Castelle, Krivine 1966).
- **F6 (context).** Zonoids with interior points are exactly the projection bodies (Minkowski), so the class of Theorem 4 is the class of polar projection bodies, known from the Busemann–Petty problem (Meyer; Koldobsky: unit balls of subspaces of L_1 are intersection bodies). One sentence helps the reader.

## 5. Remark: 𝒯 is not nonnegative on all convex bodies (mine; one reader; (b) with a numerically computed derivative)
(a) *Let K₀ be the unit ball with finitely many pairwise disjoint pairs of opposite caps cut off by planes. Then 𝒯(K₀) = 0.* Indeed per_K − 2π = Σ_i E_i, where E_i(u) depends on |⟨u,v_i⟩| only and vanishes if u^⊥ does not meet the i-th caps. So E_i = Rg_i with an even function g_i that is supported in these caps (Abel's equation) and vanishes on their boundary. As C⁻¹R = Δ+2, ∫E_i C⁻¹p = ∫g_i d(Δp+2p) = 0, because Δp+2p vanishes inside the facets.
Hence ∫per_K C⁻¹p = 8π avg p and 𝒯(K₀) = 8π(avg p − 1 − ½D), and for one cap with cos of the opening angle c both 4π avg(p−1) and 2πD equal 2π(1−c)²/(2c)·(number of caps).
(b) *𝒯 takes negative values near such a K₀ with several pairs of caps.* Let K_ε be the body {|x| ≤ 1+εP(x/|x|)} with the same planes, P smooth and even. In (6.1) the local term is O(ε²) (it is 0 for K₀ and quadratic in the tangential derivatives). The nonlocal term changes in first order, by the integral over the edge circles of εP/tan r times G(θ) = ∫_{C_θ}(F−ρ)²/(2ρ)·C⁻¹p du; G has mean 0 on each circle but is not 0 (frequencies ≥ 4, from the other caps).
Example: K₀ = B∩[−c,c]³, P = x₁⁴+x₂⁴+x₃⁴−3/5. d𝒯/dε at ε = 0 is 1.6358·10⁻² for c = 0.75 and 3.3213·10⁻² for c = 0.72 (two independent methods agree in 5 digits: formula (5.3) of part 1, and the explicit singular density of C⁻¹p). So 𝒯(K_ε) < 0 for small ε < 0. Computed at finite ε (`negative_T.py`, local term minus nonlocal term, no linearization): c = 0.75: 𝒯 = −3.0·10⁻⁵, −6.5·10⁻⁵, −9.5·10⁻⁵ for ε = −0.002, −0.005, −0.01 and +3.5·10⁻⁵ for ε = +0.002; c = 0.72: −1.5·10⁻⁴ for ε = −0.005. The values are tiny (about −10⁻⁵·8πD), which explains why experiments did not show them.
(c) *Room in Lemma 3.1.* If (b) of Lemma 3.1 is replaced by avg(1/ρ) ≥ 1+(½−c₀)D with c₀ = 1/200, the same proof works (√(2−τe^s) becomes √(2−4c₀−τe^s), and avg ρ²·(1−β+β avg(1/ρ)) ≥ 1 with β = 1/(1−2c₀)); the inequalities were verified with `code_audit_A2/verify_variant.py`. So per_K ≡ 2π and 𝒯(K) ≥ −(8π/200)D imply that K is a ball. This, and not the sign, is the useful form of the reduction.

## 6. Novelty (22 December 2026)
arXiv (20 queries: zonoids with perimeters, sections, central sections, L_1 and sections, polar projection bodies, Funk transform with Poincaré inequality, surface area versions of the Busemann–Petty problem, all papers on zonoids since June 2026), two web searches, Gardner's update of 14 September 2026, and the searches of part 1: no result on perimeters of central sections of polars of zonoids. Nearest: König–Koldobsky, arXiv:1806.08659 (perimeters of sections of the cube); Tao, arXiv:2612.32832 (Busemann–Petty problem for quermassintegrals); Koldobsky (unit balls of subspaces of L_1 are intersection bodies). **Verdict: new as far as we can tell.** The proof is short and elementary apart from the numerical verification.

## 7. Accepted wording for the sheet N114
(The numbering follows the present sheet, which has Theorems 1 and 2.)

```latex
\textbf{Theorem 3 (a global result).} Let $K\subset\R^3$ be an origin-symmetric convex body whose polar body is a zonoid; equivalently, $K$ is the unit ball of a three-dimensional subspace of $L^1$. If $\mathrm{per}_K$ is constant, then $K$ is a ball. Moreover, there is $\varepsilon_1>0$ such that $K=B$ for every origin-symmetric convex body $K$ with $\mathrm{per}_K\equiv2\pi$ whose Hausdorff distance from some body of this class is at most $\varepsilon_1$.

No closeness to the ball is assumed in the first part. The class contains all ellipsoids, the unit balls of $\ell_p^3$ for $1\le p\le2$, and the polars of zonotopes, for example the octahedron and the cuboctahedron.

\emph{Proof.} Let $\mathrm{per}_K\equiv2\pi$, $\rho=\rho_K=e^y$, $x=|\nabla y|$, and let $\operatorname{avg}$ be the mean over $S^2$.
\emph{(1) Bounds} (for every convex $K$ with $\mathrm{per}_K\equiv2\pi$): $0.56\le\rho\le M_0:=(\frac{\pi^2}4-1)^{1/2}<1.2114$. If $\rho(a)=\max\rho=M$, then for every unit vector $e\perp a$ the rhombus with vertices $\pm Ma$, $\pm\rho(e)e$ lies in $K$, so $4(M^2+\rho(e)^2)^{1/2}\le2\pi$. Hence $K\cap a^\perp$ lies in a disc of radius $(\frac{\pi^2}4-M^2)^{1/2}$, and this number is at least~$1$. Suppose $\rho(a)=\min\rho=\mu<0.56$. Then $|\langle z,a\rangle|\le\mu$ on $K$, and there is a unit vector $e\perp a$ with $\rho(e)\le1$, because $\int_{S^2\cap a^\perp}\rho\le2\pi$. So for some $c\ge0$ the section of $K$ by the plane of $e$ and $a$ lies in $\{te+sa:|s|\le0.56,\ |t-cs|\le1,\ t^2+s^2\le M_0^2\}$ (up to the sign of $a$). The perimeter of this set is less than $2\pi$ for every $c$, a contradiction.
\emph{(2) Mean value.} The mean of $\mathrm{per}_K$ over $S^2$ is $2\pi\operatorname{avg}[\rho\,\mathcal E(x)]$ with $\mathcal E(x)=\frac1{2\pi}\int_0^{2\pi}(1+x^2\cos^2\psi)^{1/2}d\psi\in[1,(1+\frac{x^2}2)^{1/2}]$. So $\operatorname{avg}[\rho\,\mathcal E(x)]=1$.
\emph{(3) Zonoids.} Let $1/\rho(\theta)=\frac12\int_{S^2}|\langle\theta,u\rangle|\,d\nu(u)$ with an even measure $\nu\ge0$. The Funk transform satisfies $R\rho\le\mathrm{per}_K=2\pi$. For smooth densities $b$ and $w(\theta)=\frac12\int|\langle\theta,u\rangle|b(u)\,d\sigma(u)$ one has $Rb=\Delta w+2w$. By approximation $\int R\rho\,d\nu=\int_{S^2}(2+x^2)\,d\sigma$, and $\int d\nu=4\operatorname{avg}\rho^{-1}$. Hence
\[\operatorname{avg}\rho^{-1}\ge1+\tfrac12\operatorname{avg}|\nabla\log\rho|^2.\tag{$*$}\]
\emph{(4) The opposite inequality.} For $1\le k\le1.612$ let $\varphi_k(t)=\int_0^t(\frac12-\frac k4e^s)^{1/2}ds$. By (2), $1-\operatorname{avg}\rho\le\frac14\operatorname{avg}[\rho x^2]$, so $(*)$ gives $\operatorname{avg}|\nabla\varphi_k(y)|^2=\operatorname{avg}[x^2(\frac12-\frac k4\rho)]\le\operatorname{avg}[e^{-y}-1+k(e^y-1)]$. On even functions the first nonzero eigenvalue of $-\Delta$ is~$6$. So, with $\varphi_k(m_k)=\operatorname{avg}\varphi_k(y)$ and $\Phi=\varphi_k(y)-\varphi_k(m_k)$,
\[6\operatorname{avg}\Phi^2\le\operatorname{avg}\bigl[e^{-y}-1+k(e^y-1)\bigr],\qquad\operatorname{avg}\Phi=0.\]
By (2) and $(*)$, $\operatorname{avg}\rho^2\operatorname{avg}\rho^{-1}\ge1$; from this one gets $-0.4\le m_k\le0$, and by continuity there is a $k$ with $ke^{m_k}=1+\frac12\min(-m_k,0.16)$. For this $k$ and $m=m_k$ the function $6\Phi^2+0.93\,m\,\Phi-[e^{-y}-1+k(e^y-1)]$ is positive for all $y$ in the range~(1), except for $y=m=0$. Its mean is at most $0$, so $y\equiv0$. (For small $y$ this is the fact that $\frac14>\frac16$: up to terms of higher order, $(*)$ and (2) give $\operatorname{avg}y^2\ge\frac14\operatorname{avg}x^2$, and the eigenvalue $6$ gives $\operatorname{avg}y^2\le\frac16\operatorname{avg}x^2$.) The three elementary inequalities used here (the perimeter in~(1), the bound for $m_k$, and the last one) have one or two real variables and were verified by interval arithmetic with two independent programs.
\emph{(5)} The second part follows by compactness from the bounds~(1), the first part and Theorem~1. $\square$

For a general convex body only $(*)$ is missing: by (1), (2) and (4), an origin-symmetric convex body $K$ with $\mathrm{per}_K\equiv2\pi$ and $\operatorname{avg}\rho_K^{-1}\ge1+\frac12\operatorname{avg}|\nabla\log\rho_K|^2$ is the ball $B$.
```

Credits: "Theorem 3 is new as far as we can tell. Integration against the generating measure of the polar body is a standard device for the Busemann–Petty problem and its variants. By a theorem of Minkowski the bodies of Theorem 3 are the polar projection bodies." References to add: Bolker 1969; Koldobsky 2005.
What remains open: "convex bodies that are not close to a ball or to a polar of a zonoid". Not to be claimed: that the quantity 𝒯(K) is nonnegative or positive for all convex bodies.

## 8. Programs (`code_audit_A2/`)
`verify_own.py`, `verify_variant.py` (rigorous); `check_formulas.py` (geometry of (1.4), P, Lemma 2.1, (6.1), Lemma 3.1 on 1500 random polars of zonotopes: gap ≥ 0.117D in the range of (1.3), (1.4), ≥ 0.065D for all of them); `long_bodies.py` (homogeneous form of Lemma 3.1 for long and flat bodies: holds, with a gap that tends slowly to 0 for needles); `negative_T.py` (Section 5(b) at finite ε).
