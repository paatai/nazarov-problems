# Blind reconstruction: best constant in inequality (**) of Nazarov–Ryabogin–Yaskin

**Role:** blind reconstructor. **Level:** 1 (only the original hypotheses and the claimed conclusion were given).
**Source used:** only `data/src/P139/Paper.tex` (arXiv:2305.15646) and `targets/ROLES.md`. Phase 1 below was
written before opening any other file in `targets/nry-constant/`. Code is in `targets/nry-constant/blind_code/`.

**Phase 1 outcome (proved, computer-assisted with exact algebra + ball arithmetic):** the best constant in (**) is
κ = 0.09028658295807028088901409104795…, the unique positive root of
S(k) = 360k⁶+1992k⁵+3876k⁴−1890k³+129k²+34k−3. Every admissible Ω₀ satisfies c_p − c_a < κ (not attained).
The value κ is approached by "infinitely tall" pentagons (and by hexagons in the paper's class). 1/12 is not the best
constant: an explicit admissible polygon gives 0.0888775622905636… > 1/12.

---

## 0. The precise extremal problem

**Paper setting (Section 3 of the paper).** Ω is a convex polygon without vertical sides. Coordinates are chosen so that
the vertical cross-section length ℓ(t) is maximal at x = 0 and the projection of Ω to the x-axis is [−1, ω], ω > 0.
Ω₀ = Ω ∩ {x ≤ 0}; its right vertical side E₀ = Ω ∩ {x = 0} belongs to ∂Ω₀. c_a, c_p are the x-coordinates of the
centroids of Ω₀ (area) and of ∂Ω₀ (arc length). (**) reads c_p − c_a ≤ 1/6.

**Class 𝒦.** Let 𝒦 be the set of convex bodies K ⊂ ℝ² whose projection to the x-axis is [−1, 0] and whose
vertical section length ℓ_K(t) = |K ∩ {x = t}| is nondecreasing on [−1, 0]. For K ∈ 𝒦 put

  F(K) := x-centroid of ∂K (arc length, all of ∂K) − x-centroid of K (area).

**Lemma 0 (the best constant in (**) equals sup_𝒦 F).**
(a) For every admissible (Ω, coordinates) we have Ω₀ ∈ 𝒦.
(b) Every convex polygon K ∈ 𝒦 with a single leftmost point equals Ω₀ for some admissible Ω.
(c) Such polygons are dense in 𝒦 (Hausdorff metric), and F is continuous on 𝒦.

*Proof.* (a) ℓ is concave on [−1, ω] (one-dimensional Brunn principle) and maximal at 0, so it is nondecreasing on
[−1, 0]. (b) Let u, v be the upper and lower boundary functions of K. Since ℓ is nondecreasing, u′(0−) ≥ v′(0−).
Attach the triangle with vertices (0, u(0)), (0, v(0)), (ω, y*), where v(0) < y* < u(0) and ω > 0 is so small that
(y* − u(0))/ω ≤ u′(0−) and (y* − v(0))/ω ≥ v′(0−). The union Ω is a convex polygon. It has no vertical sides,
because E₀ is now interior and the left end of K is a vertex. Also ℓ_Ω(t) < ℓ(0) for t > 0, so ℓ_Ω is maximal at 0.
(c) Fix K ∈ 𝒦, a point q ∈ K ∩ {x = −1} and δ ∈ (0, 1), and set K_δ := conv({q} ∪ (K ∩ {x ≥ −1+δ})). Then
K_δ ⊂ K and K_δ = K on {x ≥ −1+δ}. Its profile is linear on [−1, −1+δ], hence still nondecreasing, and K_δ → K.
Next take an inscribed polygon of K_δ whose vertices include q and both endpoints of E₀. Its profile is concave, at most
ℓ_{K_δ} and equal to ℓ_{K_δ}(0) at 0, so it is nondecreasing. Refining the vertices gives convergence. Perimeter,
boundary centroid and area centroid are continuous under Hausdorff convergence of convex bodies with nonempty interior
(the arc-length measures converge weakly). ∎

So the best constant in (**) is κ_best := sup_{K∈𝒦} F(K).

---

## 1. Statement

**Theorem.** Let κ be the unique positive root of S. (By an exact Sturm count S has exactly one positive root, and
S(1/12) = −7031/41472 < 0 < S(1/11) = 25418/1771561, so 1/12 < κ < 1/11.) Then:
1. F(K) < κ for every K ∈ 𝒦;
2. sup_{K∈𝒦} F(K) = κ.

Hence the best constant in (**) is κ, and it is not attained (neither by polygons nor by general convex bodies).

---

## 2. Notation and three structural lemmas

For K ∈ 𝒦 write K = {(t, y) : −1 ≤ t ≤ 0, v(t) ≤ y ≤ u(t)}, with u concave, v convex and ℓ = u − v. The profile ℓ
lies in

  C := {ℓ : [−1, 0] → [0, ∞) continuous, concave, nondecreasing, ℓ ≢ 0}

(ℓ is continuous on the closed interval: it is concave, so lower semicontinuous at the endpoints, and upper
semicontinuous by compactness). Put A = ∫ℓ, M = ∫tℓ dt and c_ℓ := M/A = c_a. For ℓ ∈ C we have
−1/2 ≤ c_ℓ ≤ −1/3: the lower bound is Chebyshev's inequality, the upper bound follows from the generator formulas in
Section 3.1 (c(h_s) = −(1−s+s²)/(3(1−s)) ≤ −1/3 and c(1) = −1/2).

* **Boundary measure:** μ_K := ℓ(−1)δ₋₁ + ℓ(0)δ₀ + (√(1+u′²) + √(1+v′²)) dt, the push-forward of arc length on ∂K
  to the x-axis. Then c_p = ∫t dμ_K / μ_K([−1, 0]).
* **Tall measure:** ν_K := ℓ(−1)δ₋₁ + ℓ(0)δ₀ + (|u′| + |v′|) dt, the push-forward of |n_x| ds. It is the limit of
  μ_{K^H}/H for the vertical dilation K^H = diag(1, H)K as H → ∞. Put F_tall(K) := c(ν_K) − c_ℓ.
* For p ∈ [−1, 0]: **G_ℓ(p) := −p ℓ(p) + ∫_{−1}^{p} ℓ − ∫_{p}^{0} ℓ.** G_ℓ is linear in ℓ and absolutely continuous
  in p, with G_ℓ′(p) = ℓ(p) − pℓ′(p) > 0 on (−1, 0). So G_ℓ is strictly increasing, with G_ℓ(−1) = ℓ(−1) − A ≤ 0 and
  G_ℓ(0) = A > 0. Let p*(ℓ) be its unique zero.

### Lemma A (structure of the tall measure)
Let α := u′ and β := −v′ (right-continuous versions on (−1, 0)). Then α and β are nonincreasing, ℓ′ = α + β ≥ 0, and

  ν_K = ℓ(−1)δ₋₁ + ℓ(0)δ₀ + (ℓ′ + e) dt,  e := 2α⁻ + 2β⁻,

where e ≥ 0 is nondecreasing and bounded, and e + 2ℓ′ = 2α⁺ + 2β⁺ is nonincreasing.

*Proof.* |α| + |β| = α + β + 2α⁻ + 2β⁻, and x ↦ x⁻ (resp. x⁺) is nonincreasing (resp. nondecreasing), which gives
the monotonicity claims. For boundedness: u′(0−) ≤ u′(−1/2) < ∞ and v′(0−) ≥ v′(−1/2) > −∞, and u′(0−) ≥ v′(0−)
because ℓ′(0−) ≥ 0. So both one-sided slopes at 0 are finite and e ≤ e(0−) < ∞. ∎

### Lemma B (tall bound for a fixed profile)
Let K ∈ 𝒦 and m ∈ (−1/2, 0). Then

  ∫ (t − m) dν_K ≤ −G_ℓ(2m),

and the inequality is strict whenever e(t) > 0 for some t ∈ (−1, 2m).

*Proof.* ℓ is absolutely continuous on [−1, 0], so ∫(t−m)ℓ′ dt = −mℓ(0) + (1+m)ℓ(−1) − A. Hence
∫(t−m) dν_K = −2mℓ(0) − A + J, where J := ∫_{−1}^{0}(t−m) e(t) dt.

Write e(t) = e₀ + λ((−1, t]) with e₀ = e(−1+) ≥ 0 and λ = de ≥ 0 a finite measure. Since d(e + 2ℓ′) ≤ 0 we have
λ ≤ 2ρ, where ρ := −dℓ′ ≥ 0. Let W(s) := ∫_s^0 (t−m) dt = ms − s²/2. By Fubini,
J = e₀W(−1) + ∫_{(−1,0)} W dλ. Now W(−1) = −1/2 − m < 0, W < 0 on (−1, 2m) and W > 0 on (2m, 0). Therefore

  J ≤ ∫_{(2m,0)} W dλ ≤ 2∫_{(2m,0)} W dρ = 2∫_{2m}^{0} (m − s) ℓ′(s) ds = 2mℓ(0) + 2mℓ(2m) + 2∫_{2m}^{0} ℓ.

In the integration by parts the boundary terms vanish, because W(2m) = W(0) = 0 and ℓ′ is bounded on [2m, 0).
Summing up, ∫(t−m) dν_K ≤ −A + 2mℓ(2m) + 2∫_{2m}^{0}ℓ = −G_ℓ(2m). If e(t) > 0 for some t < 2m, then e₀ > 0 or
λ((−1, t]) > 0, and the first inequality is strict. ∎

(Equality holds iff e₀ = 0, λ = 0 on (−1, 2m) and λ = 2ρ on (2m, 0). This is realised by u′ = −e/2,
v′ = −ℓ′ − e/2. Consequently sup over shears of F_tall equals Φ(ℓ) := p*(ℓ)/2 − c_ℓ. This was checked numerically in
`check_reduction.py`, but it is not needed for the upper bound.)

### Lemma C (averaging over vertical shears: a Cauchy–Crofton identity)
For |θ| < π/2 let L_θ(x, y) := (x, y − x tanθ). Then L_θK ∈ 𝒦 has the same profile ℓ (hence the same c_a), and

  μ_K = ½ ∫_{−π/2}^{π/2} cosθ · ν_{L_θK} dθ  (as measures on [−1, 0]).

*Proof.* A shear along the y-axis preserves x-coordinates, convexity and vertical lengths. On the upper graph write
u′ = tanφ. Then ½∫cosθ |u′ − tanθ| dθ = ½∫|sin(θ − φ)| dθ / cosφ = 1/cosφ = √(1+u′²), and the same holds for v. The
vertical sides carry ½∫cosθ dθ = 1 times their length in both measures. Tonelli. ∎

---

## 3. The one-function inequality (Lemma D) and its certificate

**Lemma D.** For every ℓ ∈ C: G_ℓ(2c_ℓ + 2κ) ≥ 0. Equivalently Φ(ℓ) = p*(ℓ)/2 − c_ℓ ≤ κ.

### 3.1 Generators
Every ℓ ∈ C can be written as ℓ(t) = c₀ + ∫_{(−1,0]} h_s(t) dρ(s), with h_s(t) := 1 + min(t, s), c₀ = ℓ(−1) ≥ 0,
and ρ = −dℓ′ on (−1, 0) plus an atom ℓ′(0−) at 0. Here ∫(1−s²)/2 dρ ≤ A < ∞, so Fubini applies to A, M and G.

Exact formulas (verified symbolically in `verify_algebra.py`):
* A(1) = 1, M(1) = −1/2, G₁(p) = 1 + p;
* A(h_s) = (1−s²)/2, M(h_s) = −(1+s³)/6;
* G_{h_s}(p) = (1+s)(p + 1/2 − s/2) if s ≤ p, and G_{h_s}(p) = p + 1/2 + s²/2 if s ≥ p.

Consequences: G_ℓ(−1/2) ≥ 0 for all ℓ (the generator values 1/2, s²/2 and −s(1+s)/2 are all ≥ 0). Hence
**p*(ℓ) ∈ [−1, −1/2]**.

### 3.2 Dual certificate
**Claim.** For every p ∈ (−1, −1/2] there is η = η(p) ≥ 0 with

  R_p(g) := M(g) − (p/2 − κ) A(g) + η G_g(p) ≥ 0  for g = 1 and for g = h_s, s ∈ (−1, 0].

By linearity this gives M(ℓ) − (p/2 − κ)A(ℓ) + ηG_ℓ(p) ≥ 0 for all ℓ ∈ C.

*Proof.* Put z := 1 + p ∈ (0, 1/2] (the code calls this variable x) and q := p/2 − κ.
* R_p(1) = −1/2 − q + ηz.
* For s ∈ [p, 0]: R_p(h_s) = R₂(s) := −s³/6 + (w/2)s² + c₀, with w := q + η and c₀ := −1/6 − q/2 + η(p + 1/2).
* For s ∈ (−1, p]: R_p(h_s) = (1+s) r₁(s), where r₁ is a quadratic with s²-coefficient −1/6, r₁(−1) = R_p(1) and
  z·r₁(p) = R₂(p). Since r₁ is concave, it suffices to show **R_p(1) ≥ 0 and R₂ ≥ 0 on [p, 0]**.

*Regime z ≤ 2κ: take η = 0.* Then R_p(1) = κ − z/2 ≥ 0. Also −q ≥ 1/2, so
R₂(s) ≥ −(1+s³)/6 + (1−s²)/4 = (1+s)²(1−2s)/12 ≥ 0.

*Regime 2κ ≤ z ≤ 1/2: take η = 1/2 − κ/z ≥ 0.* Then R_p(1) = 0, w = z/2 − κ − κ/z and
c₀ = −1/6 + z/4 − κ/2 + κ/(2z). The function w is increasing in z and w(1/2) = 1/4 − 3κ < 0, so w < 0. From
R₂′(s) = s(w − s/2), R₂ decreases on (−∞, 2w] and increases on [2w, 0].
* If 2w ≤ p, which is equivalent to z ≤ z₁ := 2κ/(1−2κ) ≈ 0.22037: min_{[p,0]} R₂ = R₂(p) = z(z²/12 + κ(1−z)/2) > 0.
* If z ≥ z₁: min_{[p,0]} R₂ = R₂(2w) = c₀ + (2/3)w³ = P(z)/(12z³), where

  **P(z) = (z² − 2κz − 2κ)³ + 3z⁴ − (2+6κ)z³ + 6κz².**

It remains to show **P ≥ 0 on [z₁, 1/2]** (computer-assisted, rigorous; `certificate.py`):
1. disc_z(P) = 23887872·κ⁸·S(κ) exactly. So P(·, κ) has a multiple root precisely because S(κ) = 0.
2. The degree-1 subresultant s₁₁(k)z + s₁₀(k) of (P, P_z) over ℤ[k] has s₁₁(κ) ≠ 0. So gcd(P, P_z) = z − z₀ with
   z₀ = −s₁₀(κ)/s₁₁(κ) ∈ ℚ(κ), and P(z₀) = P′(z₀) = 0 is confirmed by exact reduction modulo S. Here
   z₀ = 0.404339788708751589693470442965…, so p₀ = z₀ − 1 = −0.595660211291248410306…
3. P = (z − z₀)²Q with Q a monic quartic, Q ≈ z⁴ + 0.26696z³ + 2.60850z² − 0.28618z − 0.036014. The coefficients
   of Q were enclosed by ball synthetic division (κ enclosed to radius 3·10⁻⁴² by exact rational bisection of S).
   Q > 0 on [z₁ − 10⁻⁶, 1/2] was certified on 2000 subintervals at 300-bit precision (lower bound ≈ 0.0328).

Hence P ≥ 0 on [z₁, 1/2], with equality only at z₀. ∎

**Proof of Lemma D.** Suppose G_ℓ(2c_ℓ + 2κ) < 0 for some ℓ. Then p := p*(ℓ) > 2c_ℓ + 2κ ≥ −1 + 2κ, so
p ∈ (−1, −1/2]. The certificate at p together with G_ℓ(p) = 0 gives M(ℓ) ≥ (p/2 − κ)A(ℓ), i.e.
p ≤ 2c_ℓ + 2κ, a contradiction. ∎

(Where the sextic comes from: the certificate is tight exactly at p₀. There R_{p₀}(1) = 0 and R₂ has a double zero at
s₀ := 2w(z₀) = z₀ − 2κ − 2κ/z₀ = −0.2228210516304186…, which lies in [p₀, 0]. The tightness condition "P has a double
root" is S(κ) = 0.)

---

## 4. Proof of the Theorem

**Part 1 (F(K) < κ).** Let K ∈ 𝒦 with profile ℓ, and set m := c_ℓ + κ ∈ [−1/2 + κ, −1/3 + κ] ⊂ (−1/2, 0). By
Lemmas C and B (each L_θK has profile ℓ),

  ∫(t − m) dμ_K = ½∫cosθ ∫(t−m) dν_{L_θK} dθ ≤ −G_ℓ(2m)·½∫cosθ dθ = −G_ℓ(2m) ≤ 0  (Lemma D).

Hence c_p ≤ m, i.e. F(K) ≤ κ. For strictness fix t₁ ∈ (−1, 2m). For θ close to π/2 with tanθ > u′(t₁), the sheared
copy has α_θ = u′ − tanθ < 0 on [t₁, 0), so e_θ(t₁) > 0. Lemma B is then strict for a set of θ of positive measure,
which gives ∫(t−m) dμ_K < 0, i.e. **F(K) < κ.** ∎

**Part 2 (sharpness).** Let ℓ₀ := c·1 + h_{s₀} with c := −G_{h_{s₀}}(p₀)/G₁(p₀) = −(p₀ + 1/2 + s₀²/2)/z₀ ≈ 0.17519 > 0.
Then G_{ℓ₀}(p₀) = 0. Also cR_{p₀}(1) + R_{p₀}(h_{s₀}) = 0 (both terms vanish), so M(ℓ₀) = (p₀/2 − κ)A(ℓ₀); that is,
c_{ℓ₀} = p₀/2 − κ and Φ(ℓ₀) = κ.

Let T₀ be the pentagon with profile ℓ₀, upper edge horizontal on [−1, s₀] and of slope −1 on [s₀, 0], and straight
lower edge of slope −1. For T₀, e = 2·1_{(s₀,0)} and ρ = δ_{s₀}. With m = c_{ℓ₀} + κ = p₀/2 we have 2m = p₀ < s₀, so
all equality conditions of Lemma B hold. Hence ∫(t − m) dν_{T₀} = −G_{ℓ₀}(p₀) = 0 and **F_tall(T₀) = κ** exactly.

For the vertical dilations, μ_{T₀^H}/H → ν_{T₀} edge by edge (√(Δt² + H²Δy²)/H → |Δy|), while c_a is invariant.
Therefore F(T₀^H) → κ. Lemma 0(b, c) transfers this to the paper's class: replace the left vertical side of T₀^H by
a vertex (hexagons X_{H,d} := conv({(−1, mid)} ∪ (T₀^H ∩ {x ≥ −1+d})), d → 0), then attach a thin right triangle.
So sup = κ. ∎

In the normalisation ℓ(0) = 1 the extremal pentagon has:
* left vertical side a* = 0.18395036308781798…;
* lower edge slope −k*, with k* = 1.05001510736252727978…;
* upper edge horizontal on [−1, −τ*] and parallel to the lower edge on [−τ*, 0], with τ* = 0.22282105163041863839….

The tall-limit value of this pentagon family is
F(k, τ) = k(1−τ)[k(τ³+τ²+τ−3) + 4(τ²+τ+1)] / (12(1+kτ)(2 − k(1−τ)²)), where a = 1 − k(1−τ) ≥ 0. Its interior
maximum is κ: the resultant elimination in `minpoly.py` gives critical values among the roots of κ⁵(9κ²−12κ+1)S(κ).
The quadratic root (2−√3)/3 ≈ 0.0893164 is the trapezoid value (τ = 0); tall isosceles triangles give the paper's
1/12.

**Certified finite examples** (`sharpness.py`, `explicit_example.py`, ball arithmetic):
* With the optimal parameters, F(T₀^H) = 0.0901878331… (H = 10³), 0.0902855954… (10⁵) and 0.0902865828593…
  (10⁹), increasing to κ from below.
* An explicit polygon Ω in the paper's class, a heptagon without vertical sides with vertices
  (−1, 55/6), (−99/100, 55/3), (−2/9, 55/3), (0, −499/100), (1/10, −55), (0, −105), (−99/100, −21/20).
  Its section length is strictly maximal at x = 0 (ℓ(0) = 10001/100) and its projection is [−1, 1/10]. Its Ω₀ is a
  hexagon with c_p − c_a = 0.08887756229056361146… > 1/12.

---

## 5. Reproducibility and the status of each computation

| File | Role | Rigor |
|---|---|---|
| `verify_algebra.py` | generator formulas, certificate algebra, R₂(p), 12z³Ψ = P, Sturm count of S | exact (sympy) |
| `certificate.py` | disc P = c·k⁸S; subresultant root z₀ ∈ ℚ(κ); P(z₀) = P′(z₀) = 0 mod S; Q > 0 on [z₁, 1/2] | exact + ball arithmetic (python-flint/arb) |
| `sharpness.py`, `explicit_example.py` | values of explicit polygons | ball arithmetic |
| `pentagon_family.py`, `minpoly.py` | pentagon tall functional; critical-value polynomial | exact elimination (consistency check) |
| `opt_polygon.py`, `check_reduction.py`, `bruteforce_phi.py`, `recheck_phi_mp.py` | discovery and sanity checks | numerical only |

Run with `python3 <file>` from `blind_code/`; all of them finish in under 6 minutes (`opt_polygon.py 30 0 6` is the
slow one). The brute-force search reported a spurious excess of 1.6·10⁻¹⁰ over κ at a degenerate configuration; a
60-digit recheck gives −1.8·10⁻¹⁰, so it was floating-point roundoff.

**How the extremal regime was found:** a free-height polygon optimizer drove the height to infinity and converged to
the pentagon above. This suggested the tall measure, whose shear structure (Lemma A) makes the inner maximization
explicit (Lemma B). The Cauchy–Crofton average over shears (Lemma C) then removes the finite-height issue entirely.

---

## Phase 2: comparison with `constructor_A.md`

(Written after Phase 1 above was complete.)

**Verdict: VALID. Level 1.** My independent reconstruction proves the same theorem (same constant, same sextic, not
attained, 1/12 not best) with a different mechanism. Every analytic step of constructor A that I checked by hand is
correct. All of A's explicit numbers reproduce with my own code. The conclusion of A's computer-assisted Lemma F
follows from my own one-dimensional certificate.

### P2.1 Statement and precise problem
* Both write-ups solve the same problem: the supremum of c_p − c_a over the sets Ω₀ of admissible Ω.
* A's class 𝒬 (strip condition) equals my 𝒦. By A's Lemma 0(a), the strip condition says that E₀ is a longest chord.
  For a concave profile that means ℓ is nondecreasing.
* A's Lemma 0(c) is my Lemma 0(b): attach a thin triangle on the right.
* Both remove the vertical left side of the extremal pentagons by passing to hexagons.
* κ agrees in all 32 digits I printed, and the polynomial is identical.

### P2.2 Mechanisms compared
1. *From finite height to the limit problem.*
   * A uses the pointwise lifting identity R1. The finite width ε = 1/ℓ is absorbed into
     h = ½(g₋(u) + g₊(λ)) > 0.
   * I average over vertical shears (Lemma C, a Cauchy–Crofton identity) and bound each tall measure.
   * A's "wide limit" (ℓ = |E₀| → ∞) is my "tall limit" (vertical dilation H → ∞).
   * A's class 𝒞 is exactly my tall data, with w = ℓ′ and h = e/2. As ε → 0, h → α⁻ + β⁻. A's conditions
     "h nondecreasing, w + h nonincreasing" are my Lemma A.
   * Conversely, every (w, h) ∈ 𝒞 is the tall data of the body with u′ = −h, v′ = −(w + h). This is the equality
     case of my Lemma B. Its tall functional equals A's J₀(w, h). I checked this symbolically for the whole family
     behind A's formula (4.1).
2. *Solving the limit problem.*
   * A moves unused kinks of W to x = 0 (R2) and applies the Markov–Krein two-atom bound (R3). This leaves a
     3-parameter rational function J(s, t, c), and A certifies J ≤ κ by 3D branch-and-bound (Lemma F, two
     certificates).
   * I solve the inner maximization over shears exactly for each profile (Lemma B: the value is
     Φ(ℓ) = p*(ℓ)/2 − c_ℓ). I then prove Φ ≤ κ by linear-programming duality over the generators 1 and h_s. This
     leaves one polynomial inequality in one variable, P ≥ 0, which I certify with exact algebra and ball arithmetic.
3. *Origin of the sextic.* The same polynomial appears in three ways:
   * in A, as the elimination of the critical point of J(s, t, 0) through p₆;
   * in mine, as the double-root condition disc_z P = 23887872·κ⁸·S(κ);
   * in mine, as a factor of the critical-value resultant κ⁵(9κ² − 12κ + 1)S(κ) of the pentagon family.
4. *Non-attainment.*
   * A: equality in F and R3, together with the form n′ = m_h + βδ₁ from R2, forces h = s*·1_{[−t*,0)}. This
     contradicts h > 0.
   * Mine: Lemma B is strict for steep shears, i.e. for θ near π/2.
   * Both arguments are valid and independent.

### P2.3 Independent confirmation of A's computer-assisted step
* Every point (s, t, c) of A's domain F is J₀(w, h) for some (w, h) ∈ 𝒞, namely w = c + s·1_{(−1,−t)} and
  h = s·1_{(−t,0)}, as A notes after (4.1).
* So my Lemmas B and D give J ≤ κ on F without any 3D search. That is, the inequality in A's Lemma F follows from my
  1D certificate.
* My argument does not cover the uniqueness part of Lemma F (equality only at (s*, t*, 0)), which A uses for
  non-attainment. Non-attainment itself is proved independently in my Part 1.
* Combining A's R1 with my Lemmas B and D also gives a short complete proof. Since h > 0 everywhere, Lemma B is
  strict, which yields the strict bound F(K) < κ directly.
* I also reran A's `code/certify_bb.py` and `code/certify_bb2.py` without modifying them. Both exit with status 0
  and reproduce A's logs:
  * certificate 1: 113,105 boxes plus 1,929 slab boxes, smallest lower bound 4.9·10⁻¹⁰, Hessian region on 302
    sub-boxes;
  * certificate 2: 143,665 boxes.
  * They took about 125 s and 131 s here, not the "about 30 s" A states. I did not audit their code line by line.

### P2.4 Hand checks of A's analytic steps (all correct)
* **R1.**
  * Identity: w + 2h = √(ε²+u²) + √(ε²+λ²).
  * h is nondecreasing, and w + h = ½(g₊(u) + g₋(λ)) is nonincreasing.
  * w ≥ 0 is exactly the strip condition.
* **R2.**
  * The moment identities for 1 − A, M_a + ½, ∫w, H and X, including ∫_{−1}^{r−1}(1−x²)dx = r² − r³/3.
  * μ_w ≥ μ_h follows from w + h being nonincreasing.
  * 2r² ≤ r²(3−r) and r² ≤ r on [0, 1], and H and X do not see the atom at r = 1.
* **R3.**
  * Moments 0, 1 and 2 match.
  * β′ ≥ 0 by Cauchy–Schwarz.
  * (r − r₀)²(r − 1) ≤ 0 on [0, 1].
  * ∂Ψ/∂m₃ = 1/(6A) > 0.
  * The equality case is support on {r₀, 1}.
* **F(i).** J(s, 1, c) = c(4−3c−2s)/(12(1+s)(2−c)) ≤ c(4−3c)/(12(2−c)). The maximum (2−√3)/3 is attained at
  c = 2 − 2/√3.
* **F(ii).**
  * c_a ≥ −½ follows from m₃ ≤ m₂.
  * The numerator (1 − A) + t·s(1 − t) is at most 3/2.
  * The bound s ≤ 16 holds on {st ≤ 8} ∩ F because st ≥ s − 1 there.
* **§6.2.** The equality chain forces n′ = s*·δ_{1−t*}.
* **§6.3.** The bound ‖h − s·1_{(−t,0)}‖_∞ ≤ ε holds.

### P2.5 Numbers reproduced with my own code (`blind_code/phase2_check_A.py`)
* A's Examples 1, 1′, 2 and 3 agree in every digit printed (0.0887471484…, 0.0886507478…, 0.0901416404…,
  0.0901876894…). For Example 1, c_a = −79301/203700.
* The task's "explicit hexagon ≈ 0.08875" is A's Example 1. My own explicit example gives 0.0888776….
* A's pentagon face J(s, t, 0) equals my F(k, τ) identically, and A's full formula (4.1) equals my tall functional.
* A's t* (the root of p₆) equals my τ* = −s₀, and σ(t*) equals my k*.
* A's optimizer table (c_a*, c_p*, A*/ℓ, P*/ℓ, a*) is reproduced from my extremal profile ℓ₀ to 30 digits.
* c_p* = p₀/2 exactly, as the equality case of Lemma B predicts.
* A's minimal polynomials of s* and a* vanish at my k* and a* (residuals below 10⁻⁴³).

### P2.6 Minor remarks (no effect on validity)
* A's Example 3 and the pentagons P_ℓ have a vertical left side, so they lie in 𝒬 but not in the paper's class. A says
  so, and states sharpness for the paper's class through the hexagon modification.
* The Galois group claim (S₆) is computational and marked "not used". I did not check it.
* A's statement that "(**) concerns exactly 𝒬" is a reading of the paper's proof. The precise problem and its answer
  do not depend on it, because A's Lemma 0(d) and my Lemma 0 give the same supremum over the paper's class.
