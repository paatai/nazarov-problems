STATUS (2026-12-07, COMPLETE, self-checked): blind reconstruction B, level 1. Verdicts: B1 VALID, B2 VALID
(lower bound unconditional; upper bound / value of M_3 / non-attainment conditional on the diameter bound for d ≥ 3),
B3 VALID (unconditional), B4 VALID under the precise reading of §4 ("thin tetrahedra" = a specific two-scale family).

# Blind reconstruction B — centers-mean-width (claims B1–B4), level 1

Sources used: `blind_statements_B.md`; `NOTE.md` §§1–5 (lines 1–98) only; general literature (standard facts cited below).
Not opened: `constructor_A.md`, `NOTE.md` §6, any audit file, `blind_statements_A.md`, `code_A/`, any other agent's file.
Own code: `code_blindB/` (evidence only; single-threaded; outputs reproduced in §5). Scratch: `/tmp/cmw_blindB/`.

Tags: [proved] = complete proof written here; [conditional on (H_d)] = proved here from the hypothesis (H_d) below;
[numerical] = evidence only.

## 0. Notation and standard facts used

K ⊂ ℝ^d (d ≥ 2) a convex body; |K| its volume; |∂K| = H^{d−1}(∂K) ∈ (0, ∞); c(K), c(∂K) the centroids of Lebesgue measure on K
and of H^{d−1} on ∂K; h_K(u) = max_{x∈K}⟨x,u⟩; w_K(u) = h_K(u) + h_K(−u); w̄(K) = ∫_{S^{d−1}} w_K dσ (σ the rotation-invariant
probability); γ_d = ∫|u_1| dσ(u). For an affine ℓ ≥ 0, ℓ ≢ 0 on [0,1] put I_j(ℓ) = ∫_0^1 t^j ℓ(t)^{d−2} dt and
f_d(ℓ) = I_2/I_1 − I_1/I_0, so D_d = max_ℓ f_d(ℓ). M_d = sup_K |c(K) − c(∂K)|/w̄(K).

Hypothesis (H_d) (the "diameter bound"): |c(K) − c(∂K)| ≤ D_d diam K for every convex body K ⊂ ℝ^d.
Status (`NOTE.md` §3): d = 2: theorem of NRY (refereed, DCG 2025), since D_2 = 1/6. d ≥ 3: Thm 1.1 of the unrefereed 2026
preprint MRTY (arXiv:2611.11635). Nothing below uses MRTY except where (H_d) is explicitly assumed.

Standard facts (with references):
- (F1) K ⊂ L ⇒ h_K ≤ h_L. For compact convex K, L: sup_{|u|=1}|h_K(u) − h_L(u)| = d_H(K,L) (Hausdorff distance)
  [Schneider, *Convex Bodies*, 2nd ed. 2014, Lemma 1.8.14]. Hence |w̄(K) − w̄(L)| ≤ 2 d_H(K,L), and compact convex sets are
  determined by their support functions.
- (F2) The barycenter of a Borel probability measure carried by a closed convex set K lies in K (if ⟨x,v⟩ ≤ α on K, the
  average of ⟨x,v⟩ is ≤ α; apply to all supporting half-spaces). In particular c(∂K) ∈ K.
- (F3) Brunn's principle: for a convex body K and a unit vector u with ⟨K,u⟩ = [a,b], the function
  φ(s) = H^{d−1}(K ∩ {⟨x,u⟩ = s})^{1/(d−1)} is concave on [a,b]. (Convexity gives K_{(1−θ)s+θs'} ⊇ (1−θ)K_s + θK_{s'} for the
  sections; apply the Brunn–Minkowski inequality in dimension d − 1 [Schneider §7.1; Gardner, Bull. AMS 39 (2002) 355–405, §4].
  For d = 2, φ is the length of the chord and concavity is immediate from the same inclusion.)
- (F4) Minkowski's relation: for a polytope P with facets F and outer unit normals n_F, Σ_F |F| n_F = 0 (divergence theorem
  applied to constant vector fields). Hence |F| ≤ Σ_{G≠F} |G| for every facet F.
- (F5) Closed form of γ_d. The density of u_1 under σ is c_d(1 − s²)^{(d−3)/2} on (−1,1), c_d = Γ(d/2)/(√π Γ((d−1)/2)), so
  γ_d = 2c_d ∫_0^1 s(1−s²)^{(d−3)/2} ds = 2c_d/(d−1) = Γ(d/2)/(√π Γ((d+1)/2)); γ_2 = 2/π, γ_3 = 1/2. Also γ_d = w̄([0,e_1]),
  since w_{[0,e_1]}(u) = |u_1|.

## 1. Claim B1: w̄(K) ≥ γ_d diam K — VALID [proved, unconditional]

**Proof.** By compactness pick x, y ∈ K with |x − y| = diam K =: D > 0, and put e = (x − y)/D, S = [y, x] ⊂ K (convexity).
By (F1), for every u ∈ S^{d−1}: w_K(u) ≥ w_S(u) = |⟨x − y, u⟩| = D|⟨e,u⟩|. Integrating and using the rotation invariance of σ,
w̄(K) ≥ D ∫|⟨e,u⟩| dσ(u) = D ∫|u_1| dσ(u) = γ_d diam K. ∎

**Strictness (used in B2).** For a convex body (nonempty interior) the inequality is strict. If equality held, then
w_K(u) = w_S(u) for σ-a.e. u, hence for all u (both sides are continuous and σ has full support). Since h_K(u) ≥ h_S(u) and
h_K(−u) ≥ h_S(−u), this forces h_K = h_S on S^{d−1}, so K = S by (F1), which has empty interior for d ≥ 2: contradiction. ∎

The constant is sharp: w̄(K_k)/diam K_k → γ_d iff the Hausdorff distance from K_k/diam K_k to the nearest unit segment tends
to 0 ("if": Hausdorff continuity of w̄ and diam; "only if": Blaschke selection applied to translates of K_k/diam K_k, plus the
equality case above, whose proof works for every compact convex set).

## 2. Claim B2 — VALID [lower bound proved unconditionally; upper bound conditional on (H_d), proved]

### 2.1 The constant D_d; the value D_3 = 1 − √(2/3); D_d ≥ 1/6 [proved]

An affine ℓ is ≥ 0 on [0,1] iff ℓ(0), ℓ(1) ≥ 0, so every admissible ℓ is a positive multiple of
ℓ_λ(t) = (1 − λ)(1 − t) + λt, λ ∈ [0,1]; f_d is invariant under ℓ ↦ cℓ (c > 0). Since ℓ_λ > 0 on (0,1), I_0, I_1 > 0, the
I_j are polynomials in λ, so λ ↦ f_d(ℓ_λ) is continuous on [0,1] and the maximum D_d exists. By Cauchy–Schwarz (weight ℓ^{d−2})
I_1² ≤ I_0I_2, so f_d ≥ 0. Note 0 ≤ ℓ_λ ≤ 1 on [0,1].

- ℓ ≡ 1 (λ = 1/2): I_j = 1/(j+1), f_d = (1/3)/(1/2) − (1/2)/1 = 1/6. Hence **D_d ≥ 1/6 for all d**; and D_2 = 1/6 (for d = 2,
  ℓ^0 ≡ 1 for every ℓ).
- d = 3 (weight ℓ_λ itself): with ∫t^j(1−t) = 1/((j+1)(j+2)) and ∫t^{j+1} = 1/(j+2):
  I_0 = 1/2, I_1 = (1 + λ)/6, I_2 = (1 + 2λ)/12. With μ = 1 + λ ∈ [1,2]:
  f_3 = (2μ − 1)/(2μ) − μ/3 = 1 − 1/(2μ) − μ/3, strictly concave in μ, stationary at μ² = 3/2, μ = √(3/2) ∈ [1,2]. There
  1/(2μ) = μ/3 = 1/√6, so **D_3 = 1 − 2/√6 = 1 − √(2/3) ≈ 0.1835034**, attained only at λ* = √(3/2) − 1 ≈ 0.224745,
  i.e. ℓ*(t) ∝ (2 − √(3/2)) + (2√(3/2) − 3)t. Endpoint values: f_3(λ=0) = 1/6 (ℓ = 1 − t), f_3(λ=1) = 1 − 1/4 − 2/3 = 1/12.

### 2.2 The two-scale family and exact formulas for its two centers [proved]

Fix d ≥ 2, n := d − 2, λ ∈ [0,1], ℓ = ℓ_λ, 0 < ε ≤ 1, coordinates x = (t, y, z) ∈ ℝ × ℝ^n × ℝ, and

  K_ε := {(t, y, z) : 0 ≤ t ≤ 1, |y_i| ≤ εℓ(t) (1 ≤ i ≤ n), 0 ≤ z ≤ ε² t}.

(For d = 2 this is the triangle with vertices (0,0), (1,0), (1,ε²).) K_ε is an intersection of finitely many closed
half-spaces (ℓ is affine), bounded, and (1/2, 0, ε²/4) satisfies every inequality strictly (ℓ(1/2) = 1/2), so K_ε is a convex
body (a polytope). It is symmetric under each y_i ↦ −y_i, so both centers have y = 0.

*Volume.* The section at t is the box [−εℓ(t), εℓ(t)]^n × [0, ε²t]. By Fubini, |K_ε| = 2^n ε^{n+2} I_1,
∫_{K_ε} t = 2^n ε^{n+2} I_2, ∫_{K_ε} z = 2^{n−1} ε^{n+4} I_2. Hence, exactly,

  c(K_ε) = (I_2/I_1, 0, ε² I_2/(2I_1)).

*Boundary.* ∂K_ε is the union of the sets of K_ε where one defining inequality is an equality; distinct such sets meet in
H^{d−1}-null sets. Their measures and t-moments:
- bottom {z = 0}: area 2^nε^n I_0, t-moment 2^nε^n I_1;
- top {z = ε²t}: a graph over the same base with area factor √(1+ε⁴): area √(1+ε⁴)·2^nε^n I_0, t-moment √(1+ε⁴)·2^nε^n I_1;
- end {t = 1}: the box [−εℓ(1), εℓ(1)]^n × [0, ε²]: area = t-moment = (2εℓ(1))^n ε² (H^{d−1}-null if n ≥ 1 and ℓ(1) = 0);
- the 2n side facets {y_i = ±εℓ(t)} (n ≥ 1): graphs over {(t, y_{−i}, z) : 0 ≤ t ≤ 1, |y_j| ≤ εℓ(t), 0 ≤ z ≤ ε²t} with area
  factor ρ := √(1 + ε²ℓ'²) (ℓ' = 2λ − 1 is constant): each has area ρ 2^{n−1}ε^{n+1} J_1 and t-moment ρ 2^{n−1}ε^{n+1} J_2,
  where J_k := ∫_0^1 t^k ℓ(t)^{n−1} dt;
- {t = 0} ∩ K_ε = {(0, y, 0)} has dimension ≤ d − 2: H^{d−1}-null.

Dividing by 2^nε^n and writing A := 1 + √(1+ε⁴) ∈ [2, 1+√2]:

  c(∂K_ε)_t = (A I_1 + E_1)/(A I_0 + E_0),  E_0 := ℓ(1)^n ε² + nερ J_1,  E_1 := ℓ(1)^n ε² + nερ J_2,

and c(∂K_ε)_y = 0, c(∂K_ε)_z ∈ [0, ε²] (by (F2), c(∂K_ε) ∈ K_ε ⊂ {0 ≤ z ≤ ε²}).

*Error bound.* 0 ≤ E_1 ≤ E_0 (as J_2 ≤ J_1) and 0 < I_1 ≤ I_0, so
|c(∂K_ε)_t − I_1/I_0| = |I_0E_1 − I_1E_0|/(I_0(AI_0 + E_0)) ≤ I_0E_0/(I_0·2I_0) = E_0/(2I_0) ≤ (ε² + nε/√2)/(2I_0),
using 0 ≤ ℓ ≤ 1, |ℓ'| ≤ 1, ε ≤ 1 (so ρ ≤ √2, J_1 ≤ 1/2, ℓ(1)^n ≤ 1). Therefore

  | |c(K_ε) − c(∂K_ε)| − f_d(ℓ) | ≤ (ε² + nε/√2)/(2I_0) + ε²  →  0  (ε → 0).

*Mean width.* The unit segment S = {(t,0,0) : 0 ≤ t ≤ 1} lies in K_ε, and every point of K_ε is within
√(nε²ℓ² + ε⁴t²) ≤ ε√(n + ε²) of S. So d_H(K_ε, S) ≤ ε√(n+ε²), and by (F1), (F5): |w̄(K_ε) − γ_d| ≤ 2ε√(n+ε²). Also
1 ≤ diam K_ε ≤ 1 + 2ε√(n+ε²).

Consequently |c(K_ε) − c(∂K_ε)|/w̄(K_ε) → f_d(ℓ)/γ_d and |c(K_ε) − c(∂K_ε)|/diam K_ε → f_d(ℓ).

### 2.3 Lower bound M_d ≥ D_d/γ_d [proved, unconditional]

By §2.2, M_d ≥ f_d(ℓ)/γ_d for every admissible ℓ; take ℓ = ℓ_{λ*} a maximizer: **M_d ≥ D_d/γ_d** for every d ≥ 2. (The same
family shows that D_d cannot be lowered in (H_d), consistent with `NOTE.md` §3.) For d = 3 the explicit family is
K_ε = {0 ≤ t ≤ 1, |y| ≤ εℓ*(t), 0 ≤ z ≤ ε²t}, the hexahedron with vertices (0, ±ε(2−√1.5), 0), (1, ±ε(√1.5−1), 0),
(1, ±ε(√1.5−1), ε²), whose ratio tends to 2D_3 = 2 − (2/3)√6 ≈ 0.367007 [verified numerically in §5].

### 2.4 Conditional upper bound, value of M_3, non-attainment [conditional on (H_d), proved]

Assume (H_d). For every convex body K, by (H_d), D_d > 0 (§2.1) and the strict form of B1 (§1):
|c(K) − c(∂K)| ≤ D_d diam K < (D_d/γ_d) w̄(K). Hence M_d ≤ D_d/γ_d; with §2.3, **M_d = D_d/γ_d, and no convex body attains
the supremum** (each ratio is strictly below it; the value is approached by the bodies of §2.2, which degenerate to a segment).
For d = 3: γ_3 = 1/2, so **M_3 = 2D_3 = 2 − 2√(2/3) = 2 − (2/3)√6 ≈ 0.3670068**, not attained.

Dependence: for d = 2, (H_2) is the refereed NRY theorem, so M_2 = (1/6)/(2/π) = π/12 (not attained) holds unconditionally.
For d ≥ 3 the upper bound, the identity M_d = D_d/γ_d, the value of M_3 and the non-attainment all depend on (H_d), i.e. on
the unrefereed preprint MRTY; only the weaker directionless form of its Thm 1.1 (the diameter bound) is needed.
Without (H_d), what is proved here is D_d/γ_d ≤ M_d ≤ (d/(d+1))/γ_d (§2.3, §3); for d = 3: 0.36700 ≤ M_3 ≤ 1.5, and
attainment is then undecided.

## 3. Claim B3: (1/6)/γ_d ≤ M_d ≤ (d/(d+1))/γ_d, M_d ≍ √d — VALID [proved, unconditional]

**Lower bound.** D_d ≥ 1/6 (§2.1, ℓ ≡ 1) and §2.3 give M_d ≥ D_d/γ_d ≥ (1/6)/γ_d. Explicitly, the bodies
{0 ≤ t ≤ 1, ‖y‖_∞ ≤ ε, 0 ≤ z ≤ ε²t} (products of the cube [−ε, ε]^{d−2} with the thin triangle {0 ≤ z ≤ ε²t ≤ ε²}) have
ratio → (1/6)/γ_d. No use of (H_d).

**Lemma (Minkowski–Radon, one-sided).** For a convex body K ⊂ ℝ^d and a unit vector u,
⟨c(K), u⟩ − min_{x∈K}⟨x,u⟩ ≥ w_K(u)/(d+1).
*Proof.* Rotate and translate so that u = e_1 and ⟨K, e_1⟩ = [0, w], w = w_K(u) > 0. With φ as in (F3) (concave, ≥ 0 on [0,w])
and Fubini, c(K)_1 = ∫_0^w sφ(s)^{d−1} ds / ∫_0^w φ^{d−1} ds (the denominator is |K| > 0). Let g(s) = κ(w − s) with κ > 0
chosen so that ∫_0^w g^{d−1} = ∫_0^w φ^{d−1}. The function φ − g is concave and (φ − g)(w) = φ(w) ≥ 0, so its superlevel set
E = {φ − g ≥ 0} is an interval containing w; with s_0 := inf E we have φ < g on [0, s_0) and φ ≥ g on (s_0, w]. Since
r ↦ r^{d−1} is increasing on [0, ∞), (s − s_0)(φ(s)^{d−1} − g(s)^{d−1}) ≥ 0 for s ≠ s_0; integrating,
∫ sφ^{d−1} − ∫ sg^{d−1} ≥ s_0(∫φ^{d−1} − ∫g^{d−1}) = 0. Hence c(K)_1 ≥ ∫_0^w s(w−s)^{d−1}ds / ∫_0^w (w−s)^{d−1}ds = w/(d+1). ∎
(Applied to −u it gives max_K⟨x,u⟩ − ⟨c(K),u⟩ ≥ w_K(u)/(d+1); equality cases are cones, not needed here.)

**Proposition.** For every convex body K and unit u: ⟨c(∂K) − c(K), u⟩ ≤ (d/(d+1)) w_K(u); hence
|c(K) − c(∂K)| ≤ (d/(d+1)) diam K.
*Proof.* By (F2), ⟨c(∂K), u⟩ ≤ h_K(u); by the Lemma, ⟨c(K), u⟩ ≥ −h_K(−u) + w_K(u)/(d+1). Subtract. For the second statement take
u = (c(∂K) − c(K))/|c(∂K) − c(K)| (if nonzero) and use w_K(u) ≤ diam K. ∎

With B1: |c(K) − c(∂K)| ≤ (d/(d+1)) diam K ≤ (d/(d+1)) w̄(K)/γ_d, so **M_d ≤ (d/(d+1))/γ_d**. No use of (H_d).

**Order √d.** For u uniform on S^{d−1}: E u_1² = 1/d and E u_1⁴ = 3/(d(d+2)) (write u = g/|g|, g standard Gaussian, |g| and
u independent: 3 = E g_1⁴ = E|g|⁴ · E u_1⁴ = d(d+2) E u_1⁴). Cauchy–Schwarz gives γ_d = E|u_1| ≤ d^{−1/2}, and Hölder
(E u² ≤ (E|u|)^{2/3}(E u⁴)^{1/3}) gives γ_d ≥ (E u_1²)^{3/2}(E u_1⁴)^{−1/2} = d^{−1/2}√((d+2)/(3d)) ≥ (3d)^{−1/2}. Hence

  √d/6 ≤ (1/6)/γ_d ≤ M_d ≤ (d/(d+1))/γ_d ≤ (d/(d+1))√(3d) < √(3d),

so M_d ≍ √d with absolute constants. Sharper (Wendel's inequality, Amer. Math. Monthly 55 (1948) 563–564, with s = 1/2,
x = d/2): √(2/(πd)) ≤ γ_d ≤ √(2/(πd))·√((d+1)/d), so γ_d ~ √(2/(πd)) and
(1/6)√(πd/2)·√(d/(d+1)) ≤ M_d ≤ (d/(d+1))√(πd/2).

## 4. Claim B4 (ℝ³; bodies converging to a unit segment, so w̄ → γ_3 = 1/2) — VALID under the reading below [proved]

Throughout, if K_ε → a segment of length L in the Hausdorff metric then w̄(K_ε) → L/2 by (F1), (F5). Reading of the claim:
"thin cone" = cone of height 1 over a planar base shrinking to a point; "thin double cone (apex position β)" = convex hull of
two apexes at distance 1 and a planar base perpendicular to the axis at relative position β along it, shrinking to a point
of the axis (β = position of the peak of the tent-shaped profile; β ∈ {0,1} is a single cone); "thin tetrahedra" = the
two-scale tetrahedra T_ε below. (Other thin tetrahedra give other limits, see §4.4.)

### 4.1 Thin cones: limit 1/6 [proved]

Let a ∈ ℝ³, P a fixed plane with h := dist(a, P) > 0, B_ε ⊂ P planar convex bodies with B_ε → {p} (Hausdorff), L := |p − a|,
K_ε := conv({a} ∪ B_ε). Claim: c(K_ε) − c(∂K_ε) → (p − a)/12, hence the ratio → (L/12)/(L/2) = 1/6.

(i) Volume: the section of K_ε at relative distance s ∈ [0,1] from a (parallel to P) is a + s(B_ε − a), of area s²|B_ε| and
centroid a + s(c(B_ε) − a); so c(K_ε) = a + (∫_0^1 s³ds/∫_0^1 s²ds)(c(B_ε) − a) = a + (3/4)(c(B_ε) − a) → a + (3/4)(p − a).

(ii) ∂K_ε = B_ε ∪ Σ_ε, Σ_ε = {a + s(b − a) : s ∈ [0,1], b ∈ ∂B_ε}, overlapping in the H²-null curve ∂B_ε. Parametrize ∂B_ε by
arclength, b = b(r), r ∈ [0, per_ε), unit tangent τ(r) (a.e.), and Φ(s, r) = a + s(b(r) − a), injective on (0,1] × [0, per_ε)
(each ray from a meets P once) and Lipschitz, with Jacobian |∂_sΦ × ∂_rΦ| = s ρ(r), ρ(r) := |(b(r) − a) × τ(r)| =
dist(a, line b(r) + ℝτ(r)) ≥ h (the line lies in P). By the area formula, H²(Σ_ε) = (1/2)∫ρ dr ≥ h·per_ε/2 and
∫_{Σ_ε} x dH² = (a/2)∫ρ dr + (1/3)∫(b − a)ρ dr, so c(Σ_ε) = a + (2/3)(q_ε − a) with q_ε := ∫bρ dr/∫ρ dr ∈ B_ε (a weighted
average of points of ∂B_ε ⊂ B_ε). Hence c(Σ_ε) → a + (2/3)(p − a).

(iii) For a planar convex body B, per(B) ≥ 2 diam B (two boundary arcs join the ends of a diameter) and |B| ≤ (diam B)²
(B lies in a square of side diam B), so |B_ε|/H²(Σ_ε) ≤ diam(B_ε)·(per_ε/2)/(h·per_ε/2) = diam(B_ε)/h → 0. Thus
c(∂K_ε) = (1 − θ_ε)c(Σ_ε) + θ_ε c(B_ε) with θ_ε → 0, and c(∂K_ε) → a + (2/3)(p − a).

(iv) c(K_ε) − c(∂K_ε) → (3/4 − 2/3)(p − a) = (p − a)/12; K_ε → [a, p], so w̄(K_ε) → L/2. For L = 1 the ratio → 1/6. ∎
(So also |c − c(∂K)|/diam → 1/12 for thin cones.) Circular right cones, exactly: c_t = 3/4 and
c(∂K)_t = ((2/3)√(1+ε²) + ε)/(√(1+ε²) + ε), base radius ε, height 1 — the base pulls c(∂K) by O(ε).

### 4.2 Thin double cones: limit |2β − 1|/6 [proved]

Let β ∈ (0,1), B_ε ⊂ P_β = {x_1 = β} planar convex bodies with βe_1 ∈ relint B_ε and r_ε := max_{b∈B_ε}|b − βe_1| → 0, and
K_ε := conv({0, e_1} ∪ B_ε).

(i) K_ε = C_0 ∪ C_1 with C_0 = conv({0} ∪ B_ε) ⊂ {x_1 ≤ β}, C_1 = conv({e_1} ∪ B_ε) ⊂ {x_1 ≥ β}. Indeed C_0 ∪ C_1 ⊂ K_ε, and
for x ∈ C_0, y ∈ C_1 (so x_1 ≤ β ≤ y_1) the point m of [x, y] with m_1 = β is, after writing x = sb + (1−s)·0 and
y = rb' + (1−r)e_1 (b, b' ∈ B_ε), a convex combination αb'' + p_0·0 + p_1e_1 with b'' ∈ B_ε (collect the B_ε
parts), α + p_0 + p_1 = 1, and comparing first coordinates p_1 = β(1 − α), p_0 = (1 − β)(1 − α); hence
m = αb'' + (1 − α)βe_1 ∈ B_ε, so [x, m] ⊂ C_0, [m, y] ⊂ C_1; thus C_0 ∪ C_1 is convex and equals K_ε. ∂K_ε = Σ_0 ∪ Σ_1 (the two
lateral surfaces; relint B_ε ⊂ int K_ε since 0 and e_1 lie on opposite sides of P_β).

(ii) Volume: |C_0| = β|B_ε|/3, |C_1| = (1−β)|B_ε|/3, and by §4.1(i) c(C_0) = (3/4)c(B_ε), c(C_1) = e_1 + (3/4)(c(B_ε) − e_1).
So c(K_ε) = (3/4)c(B_ε) + ((1 − β)/4)e_1, with first coordinate (3/4)β + (1−β)/4 = (2β + 1)/4 exactly; c(K_ε) → ((2β+1)/4)e_1.

(iii) Boundary: by §4.1(ii), c(Σ_0) = (2/3)q_0, c(Σ_1) = e_1 + (2/3)(q_1 − e_1) with q_0, q_1 ∈ B_ε, and H²(Σ_i) = (1/2)∫ρ_i,
where ρ_0 = dist(0, tangent line) ∈ [β, β + r_ε] and ρ_1 = dist(e_1, tangent line) ∈ [1 − β, 1 − β + r_ε] (the tangent lines lie in
P_β and pass within r_ε of βe_1). Hence H²(Σ_0)/(H²(Σ_0) + H²(Σ_1)) → β, and
c(∂K_ε) → β(2/3)βe_1 + (1 − β)((1 + 2β)/3)e_1 = ((1 + β)/3)e_1.

(iv) c(K_ε) − c(∂K_ε) → ((2β + 1)/4 − (1 + β)/3)e_1 = ((2β − 1)/12)e_1, and w̄ → 1/2: the ratio → |2β − 1|/6. ∎
For β ∈ {0, 1} the body is a thin cone, ratio → 1/6 = |2β − 1|/6 by §4.1. All values are ≤ 1/6 ("double cones less").

### 4.3 Thin tetrahedra: limit 1/3 [proved]

T_ε := conv{(0, ±ε, 0), (1, 0, 0), (1, 0, ε²)}. Its section at t is (1 − t)[−ε, ε]×{0} + t{0}×[0, ε²] =
[−ε(1−t), ε(1−t)] × [0, ε²t], so T_ε is exactly the body K_ε of §2.2 with d = 3, λ = 0 (ℓ = 1 − t). By §2.1,
f_3(1 − t) = I_2/I_1 − I_1/I_0 = (1/12)/(1/6) − (1/6)/(1/2) = 1/2 − 1/3 = 1/6, and by §2.2 the ratio → (1/6)/(1/2) = 1/3. ∎
Direct check: c(T_ε) = mean of the vertices = (1/2, 0, ε²/4); the two faces through the edge {t = 0} have areas ε and
ε√(1+ε⁴) and centroids at t = 1/3; the two faces through the edge {t = 1} have areas (ε²/2)√(1+ε²) and centroids at t = 2/3;
so c(∂T_ε)_t = [ε(1+√(1+ε⁴))/3 + (2/3)ε²√(1+ε²)]/[ε(1+√(1+ε⁴)) + ε²√(1+ε²)] → 1/3.

Since 1/3 > 1/6 (and even unconditionally M_3 ≥ 2D_3 ≈ 0.367 > 1/3 by §2.3), **thin cones are not extremal** for the
mean-width normalization in ℝ³, nor are thin double cones.

### 4.4 Supplement: 1/3 is the supremum over all tetrahedra; the phrase "thin tetrahedra" needs the family [proved]

**Proposition.** For every tetrahedron T ⊂ ℝ³ and unit u: |⟨c(T) − c(∂T), u⟩| ≤ w_T(u)/6. Hence |c(T) − c(∂T)| ≤ diam T/6 and,
by strict B1, |c(T) − c(∂T)|/w̄(T) < 1/3; by §4.3 the supremum over tetrahedra is exactly 1/3 and is not attained.
*Proof.* Let v_1..v_4 be the vertices, F_i the face opposite v_i, a_i = |F_i|, w_i = a_i/Σa_k, S = Σv_j. Then c(T) = S/4,
c(F_i) = (S − v_i)/3, c(∂T) = Σ w_i c(F_i) = (S − Σw_iv_i)/3. With t_i = ⟨v_i,u⟩, τ = Σt_i:
⟨c(T) − c(∂T), u⟩ = −τ/12 + (1/3)Σw_it_i. By (F4), w_i ≤ 1/2; with Σw_i = 1, w_i ≥ 0 and t_(1) ≤ … ≤ t_(4) the ordered values,
(t_(1) + t_(2))/2 ≤ Σw_it_i ≤ (t_(3) + t_(4))/2. Hence
(t_(1) + t_(2) − t_(3) − t_(4))/12 ≤ ⟨c(T) − c(∂T), u⟩ ≤ (t_(3) + t_(4) − t_(1) − t_(2))/12, and |…| ≤ 2(t_(4) − t_(1))/12 = w_T(u)/6. ∎

Caveat on wording: not every tetrahedron converging to a unit segment gives 1/3. The thin triangular cone
conv{0, (1, ±ε, 0), (1, 0, ε)} gives 1/6 (§4.1), and conv{(0, ±ε, 0), (1, 0, ±ε)} gives exactly 0 for every ε (it is invariant
under the isometry (t, y, z) ↦ (1 − t, z, y) and under y ↦ −y, z ↦ −z, whose common fixed point is (1/2, 0, 0)). So B4 is correct
for the two-scale family T_ε (the λ = 0 member of the family of §2.2), and 1/3 is the largest possible tetrahedral value.

## 5. Numerical evidence [numerical] (code in `code_blindB/`, outputs in `/tmp/cmw_blindB/*.txt`)

Exact polytope computations (Qhull triangulation; mean width in ℝ³ by w̄ = (1/(4π)) Σ_edges |e|·(exterior dihedral angle),
validated on the cube (3/2) and regular tetrahedron):
- γ_d closed form = quadrature to ≥ 10 digits (d = 2, 3, 4, 5, 10, 50).
- D_d by maximizing over λ (stable Beta-sum evaluation): D_2 = 0.1666667, D_3 = 0.183503419 at λ = 0.224745 (closed form
  1 − √(2/3) = 0.183503419, λ* = 0.224745), D_4 = 0.1893457, D_5 = 0.1923324, D_10 = 0.1974256, D_20 = 0.1996186,
  D_100 = 0.2012332, D_200 = 0.2014271 (increasing; consistent with the limit 0.2016… in `NOTE.md` §3).
- Two-scale family, d = 3, λ*: c_t and c(∂K)_t agree with the closed forms of §2.2 to 9 digits; ratio = 0.30721, 0.34848,
  0.36078, 0.36513 for ε = 0.1, 0.03, 0.01, 0.003 (limit 0.367007). d = 4, 5 (Qhull in ℝ^d, w̄ by Monte Carlo): closed forms
  confirmed to ≤ 2·10⁻⁸ for ε ≤ 0.1, and to 10⁻¹⁵–10⁻¹⁰ (Qhull merging tolerance, no systematic deviation) for
  ε ∈ {0.3, 0.5, 0.9}, λ ∈ {0, 0.3, 0.5, 1}, d ∈ {3, 4, 5}; ratios 0.432 (d=4, ε=0.01; limit 0.4461) and 0.491
  (d=5, ε=0.01; limit 0.5129).
- Thin cones (circular, 720-gon base): ratio 0.0911, 0.1405, 0.1576 (ε = 0.1, 0.03, 0.01) → 1/6, error O(ε); oblique cone
  (base centre (1, 0.5, 0)) 0.1582 at ε = 0.01. Double cones (ε = 0.003): β = 0.1 → 0.13329 (claimed 0.13333), β = 0.25 →
  0.08332 (0.08333), β = 0.5 → 0 (exact), β = 0.75, 0.9 symmetric. Two-scale tetrahedra: 0.31378, 0.32672, 0.33134
  (ε = 0.03, 0.01, 0.003) → 1/3; symmetric tetrahedron: 0 (to rounding); thin triangular cone: 0.1529, 0.1620 → 1/6.
- 20 000 random tetrahedra (log-uniform anisotropic scalings, 65 directions each): max |⟨c − c(∂T), u⟩|/w_T(u) = 0.1576 ≤ 1/6.
- 3000 random 3-polytopes: max ratio 0.204; 12 hill climbs over 5–8 vertices: best ratio 0.3581 < 2D_3 = 0.3670, the climbers
  drifting to three-scale shapes with extents ≈ 1 : 10⁻² : 10⁻⁴, the shape of the extremal family of §2.2 (evidence in favour
  of (H_3) in the form needed here; no proof).

## 6. Dependence on the unrefereed diameter bound (summary)

| statement | status |
|---|---|
| B1, incl. strictness | unconditional |
| B2: M_d ≥ D_d/γ_d; sharpness of D_d in (H_d) | unconditional (explicit family §2.2) |
| B2: M_d ≤ D_d/γ_d, M_d = D_d/γ_d, M_3 = 2 − (2/3)√6, non-attainment | conditional on (H_d) for d ≥ 3 (MRTY, unrefereed); for d = 2 unconditional via NRY (M_2 = π/12) |
| B3 (both bounds, M_d ≍ √d) | unconditional (Minkowski–Radon + c(∂K) ∈ K + B1) |
| B4 (all three limits; 1/3 = sup over tetrahedra) | unconditional |

## 7. Verdicts (level 1; compared only with the summary O1 in `NOTE.md` §4, the written proofs being off-limits)

- **B1 VALID.** Key idea: K contains a diametral segment, h is monotone under inclusion, and w̄(segment) = γ_d·length; strict
  for bodies with interior.
- **B2 VALID.** Lower bound (unconditional): the polytopes {0 ≤ t ≤ 1, ‖y‖_∞ ≤ εℓ(t), 0 ≤ z ≤ ε²t}; the centroid has t-coordinate
  exactly I_2/I_1, the boundary is dominated by the two faces z = 0, z = ε²t (t-density ∝ ℓ^{d−2}), so c(∂K)_t = I_1/I_0 + O(ε),
  while K_ε → unit segment, w̄ → γ_d. Upper bound: (H_d) + B1; strictness of B1 gives non-attainment; D_3 = 1 − √(2/3) by a
  one-variable maximization, so M_3 = 2D_3 under (H_3).
- **B3 VALID** (unconditional). Lower: ℓ ≡ 1 gives 1/6. Upper: c(∂K) ∈ K and Minkowski–Radon give
  ⟨c(∂K) − c(K), u⟩ ≤ (d/(d+1))w_K(u) ≤ (d/(d+1)) diam K, then B1; γ_d ≍ d^{−1/2} by second and fourth moments.
- **B4 VALID** for the precise families of §4: cone (3/4 vs 2/3 along the axis → 1/12), double cone ((2β+1)/4 vs (1+β)/3 →
  |2β−1|/12), two-scale tetrahedron (λ = 0 member of the B2 family, 1/2 vs 1/3 → 1/6); divide by w̄ → 1/2. Wording issue (not an
  error in the mathematics): "thin tetrahedra" must mean the two-scale family; other thin tetrahedra give 1/6 or 0. Supplement:
  every tetrahedron satisfies |⟨c − c(∂T), u⟩| ≤ w_T(u)/6, so 1/3 is the supremum over all tetrahedra.

Agreement with the `NOTE.md` §4 summary O1: same mechanism for B1 and B2 (segment inside K; the MRTY sharpness family; MRTY only
for the upper bound) and the same unconditional bounds for B3; nothing in that summary conflicts with the proofs above.
