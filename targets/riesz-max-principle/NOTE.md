STATUS: locked note v1.0 (2026-12-07), first version by note-writer A. The §6 ledger was updated at the end of constructor
A's first pass (2026-12-07 23:57 UTC). Nothing audited. Not refuted. New rigorous lower bounds: C*(d,s) ≥ ρ_m(s) → ∞ as s ↑ m
for every integer m ≤ d−1, in particular as s ↑ d−1 (L14, L17). ρ_m(s) is exactly the planar constant (L19), and curved
sheets beat it: C*(d,s) ≥ (1+ρ_m(s)²)^{1/2}, e.g. C*(3,1) ≥ 1.862 (L20).

# NOTE — target `riesz-max-principle` (problem N047; catalogue P118-Q1 / P083-Q3 / P082-Q2; ATT-eiderman-nazarov-riesz-maximum-principle)

## 1. Source (verbatim, exact locations)

**(1) [EN18]** V. Eiderman, F. Nazarov, *On the maximum principle for the Riesz transform*, in: 50 Years with Hardy Spaces
(A Tribute to Victor Havin), Oper. Theory Adv. Appl. 261, 2018, 257–266, DOI 10.1007/978-3-319-59078-3_12;
arXiv:1701.04500. Text used: `data/src/P118/main.tex` (arXiv v1; arXiv PDF has 9 pp.).

* Abstract, p. 1:
  > Let μ be a measure in ℝ^d with compact support and continuous density, and let
  > R^sμ(x)=∫ (y−x)/|y−x|^{s+1} dμ(y), x,y∈ℝ^d, 0<s<d. We consider the following conjecture:
  > sup_{x∈ℝ^d}|R^sμ(x)| ≤ C sup_{x∈supp μ}|R^sμ(x)|, C=C(d,s). This relation was known for d−1≤s<d, and is still an open
  > problem in the general case. We prove the maximum principle for 0<s<1, and also for 0<s<d in the case of radial measure.
  > Moreover, we show that this conjecture is incorrect for non-positive measures.
* §1, Conjecture 1.1, p. 1:
  > We consider the following well-known conjecture.
  > **Conjecture 1.1.** Let μ be a nonnegative finite Borel measure with compact support and continuous density with respect to
  > the Lebesgue measure in ℝ^d. There is a constant C such that sup_{x∈ℝ^d}|R^sμ(x)| ≤ C sup_{x∈supp μ}|R^sμ(x)|.  (f2)

  (p. 1: "By C, c, possibly with indexes, we denote various constants which may depend only on d and s.")
* §1, p. 2 (motivation):
  > The obstacle for extension of this result to all noninteger s between 1 and d−1 is the lack of the maximum principle. The
  > same issue concerns the quantitative version of Theorem 1.2 obtained by Jaye, Nazarov, and Volberg [JNV].

  > At the same time the validity of the maximum principle itself remained open even for 0<s<1. It is especially interesting
  > because the analog of (f2) does not hold for each component of R^sμ when 0<s<d−1 unlike the case d−1≤s<d.

**(2) [JNV13]** B. Jaye, F. Nazarov, A. Volberg, *The fractional Riesz transform and an exponential potential*,
St. Petersburg Math. J. 24 (2013), 903–938; arXiv:1204.2135. Text: `data/src/P083/JNVJul2012.tex`.
* Introduction, p. 3:
  > However, in another part of the argument we will make use of a certain maximum principle for the Riesz transform with
  > s ≥ d−1 (see Proposition 6.8), and we do not know if some analogue of this result is available for s < d−1.

  (A commented-out line in the TeX, not printed, links this to "the Agmon-Miranda maximum principle, but these do not appear
  applicable in our set-up".)
* Proposition 6.8 (`maxp`, quoted there from Section 17 of [ENV11]), p. 39:
  > Let s∈(d−1,d). Suppose ω is a measure with a smooth compactly supported density with respect to m_2 [sic], and suppose g is
  > a smooth vector field. Then max_{ℝ^d}[V(R(ω))+R^*(gω)] = max_{supp(ω)}[V(R(ω))+R^*(gω)], provided the left hand side is
  > positive.

  Its proof rests on max_{ℝ^d}R^*(ν) = max_{supp ν}R^*(ν) for vector ν with C_0^∞ density, via the inversion formula
  p = ϰ P.V.∫(u(y)−u(x))|y−x|^{−(2d+1−s)}dy; "For s<d−1, the analogue of this inversion formula involves the Laplacian of u,
  and appears difficult to work with."

**(3) [NToV14]** F. Nazarov, X. Tolsa, A. Volberg, Acta Math. 213 (2014), 237–321; arXiv:1212.5229. Introduction, p. 3
(`data/src/P082/main.tex`, lines 196–199):
  > The main limitation of our approach, which doesn't allow us to extend our result to codimensions greater than 1, comes from
  > the reliance of the [ENV] scheme on a certain maximum principle, of which no analogue is known in codimensions higher than 1.
  > Extending or bypassing this maximum principle could possibly lead to the full solution of the problem.

**(4) [Jay17]** B. Jaye (joint work with F. Nazarov), talk abstract *Reflectionless measures and the s-Riesz transform*,
Oberwolfach Report 34/2017 (quoted from `problems/N047-*/problem.tex`):
  > **Question.** Fix s∈(1,d−1), and set K(x)=x/|x|^{s+1} to be the s-Riesz kernel. Is there a constant C>0 such that whenever
  > f is a non-negative smooth function with compact support, max_{ℝ^d}|K∗f| ≤ C max_{Support of f}|K∗f|. The answer to this
  > question is 'yes' in the range s∈(0,1)∪[d−1,d). The answer is 'no' in general if one drops the assumption that the function
  > f is non-negative.

**(5) Most recent confirmation of openness.** X. Tolsa, ICM 2026, Proc. Vol. 2, 313–340 (arXiv:2607.16457): "The main obstacle to
answer this question by the same techniques as in [NToV] is the absence of a suitable maximum principle for functions of the
form ℛ^nη for n<d−1." Citation database search: 0 works citing [EN18] (openness check `catalog/openness/B_riesz.md`,
2026-12-06).

## 2. Precise statement (interpretation fixed here)

* d ≥ 2, 0 < s < d, K_s(x) = x/|x|^{s+1}. For a finite positive Borel measure μ: **R^sμ(x) = ∫ K_s(y−x) dμ(y)** (the sign
  convention of [EN18]; [JNV13], [Jay17] use K∗f = −R^s(f dm), irrelevant for |·|).
* Class **𝒜_d** = {μ = ρ dm_d : ρ ≥ 0 continuous, compactly supported, ρ ≢ 0}; supp μ = closure of {ρ > 0}. For μ ∈ 𝒜_d,
  R^sμ is defined by an absolutely convergent integral at every point, is continuous, and tends to 0 at ∞; for s < d−1 it is
  C¹ with div R^sμ(x) = −(d−s−1)∫|x−y|^{−s−1}dμ(y) < 0 everywhere.
* **Density** θ_μ := sup_{x∈ℝ^d, r>0} μ(B(x,r))/r^s (finite for μ ∈ 𝒜_d).
* **MP(d,s)**: there is C < ∞ with sup_{ℝ^d}|R^sμ| ≤ C sup_{supp μ}|R^sμ| for all μ ∈ 𝒜_d. Best constant C*(d,s) ∈ [1,∞].
* **Problem (P118-Q1).** For d ≥ 3 and 1 ≤ s < d−1 (integer or not): is C*(d,s) < ∞? Main instance attacked: **d = 3,
  s ∈ [1,2)**. ([Jay17]: s ∈ (1,d−1) and smooth ρ; smooth vs continuous makes no difference to C*, by uniform approximation of
  ρ with supports converging in the Hausdorff metric.)
* Variants (to be kept apart):
  - (V1) componentwise: sup_{ℝ^d} e·R^sμ ≤ C sup_{supp μ}|e·R^sμ| — **false** for 0 < s < d−1 [EN18, Prop. 2.1].
  - (V2) signed densities — **false** [EN18, §4] (d = 5, s = 2, radial C^∞ density).
  - (V3) density-penalized weak form: sup_{ℝ^d}|R^sμ| ≤ C sup_{supp μ}|R^sμ| + C′θ_μ — **true** for all 0 < s < d
    ([EN18, p. 5], citing [NTV98, Thm 7.1] "for a more general result"; self-contained proof: constructor_A §1).
  - (V4) density form: θ_μ ≤ C sup_{supp μ}|R^sμ|. For 0 < s < d−1, (V4) ⟺ MP(d,s) (by (V3) and the flux bound of
    [EN18, Lemma 2.2]); constructor_A §1.
  - (V5) singular classes: μ = f dH^m restricted to an affine m-plane L, s < m ≤ d, f ≥ 0 continuous with compact support on L.
    Then R^sμ is continuous on ℝ^d, and MP(d,s) with constant C implies the same inequality for such μ (thickening).
  - (V6) P083-Q3: an analogue for s < d−1 of [JNV13, Prop. 6.8] (max of V(R(ω)) + R^*(gω) on supp ω), even with a constant.
  - (V7) P082-Q2: an analogue, for n-Riesz transforms in ℝ^d with n ≤ d−2, of the codimension-1 principle
    max R^*(ψ m) = max_{supp ψ} R^*(ψ m) (vector field ψ, signed). By (V2), (V6)–(V7) must be read as "some usable substitute";
    any substitute must use positivity. Not attacked in this pass beyond remarks.

## 3. Known results (exact statements; verified in the sources unless marked)

1. **s = d−1** [EN18, §1]: R^sμ = ∇U^s_μ, each component harmonic off supp μ, so (f2) holds componentwise with C = 1.
2. **d−1 < s < d** [EN18, §1], proved in [ENV] (= Eiderman–Nazarov–Volberg, J. Anal. Math. 122 (2014), arXiv:1109.2260,
   §17 per [JNV13]) for ρ ∈ C^∞: (f2) holds for each component with C = 1. Mechanism: e·R^sμ = c·I_{α}(e·∇ρ),
   α = d−s+1 ∈ (1,2), and (−Δ)^{α/2} has the positive-maximum property. "This method does not work for s<d−1."
3. **0 < s < 1** [EN18, Thm 2.3]: MP holds, C = C(d,s) not explicit. Proof: contradiction + blow-up; ingredients (i) Lemma 2.2
   (θ_{μ} ≤ C sup_{ℝ^d}|R^sμ| for s < d−1), (ii) Cotlar-type (V3), (iii) [JN, Lemma 8.4] (weak limits), (iv) Vihtilä's bound
   R^{s,*}μ ≤ ‖R^sμ‖_{L^∞(m_d)} + C under growth, (v) nonhomogeneous T1 [NTV03], (vi) **Prat–Tolsa** [PT15]: no nonzero
   reflectionless measures with growth for 0<s<1. Only (vi) uses s < 1, so **for every s ∈ (0,d−1): MP(d,s) ⟸ "every
   reflectionless measure ν with ν(B(x,r)) ≤ Cr^s is 0"** (= problem N052(a) for non-integer s; open for s > 1).
4. **Radial densities** dμ = h(|x|)dm_d, all 0 < s < d [EN18, Prop. 3.1], via the two-sided flux estimate
   [EN18, Lemma 2.2]: for 0<s<d−1 and every ball B = B(x_0,r),
   |∫_{∂B} R^sμ·n dσ| ≈ r^{d−s−1}μ(B) + r^d∫_r^∞ dμ(B(x_0,t))/t^{s+1}.
5. **Componentwise failure** [EN18, Prop. 2.1]: for d ≥ 2, 0 < s < d−1, every M there is μ ≥ 0 with C^∞ density and
   sup|R_1^sμ| > M sup_{supp μ}|R_1^sμ| (μ uniform on a δ-neighbourhood of the (d−1)-disc {x_1 = 0, |x′| ≤ 1}).
6. **Signed failure** [EN18, §4]: d = 5, s = 2: radial signed ν_ε with C^∞ density in {1−ε ≤ |x| ≤ 1+ε}, |R²ν| < ε on supp ν,
   |R²ν| > a > 0 on |x| = 2 (built from u = 2/3 in the ball, 1/|x| − 1/(3|x|³) outside, Δ²u = 0 off the sphere, ∇u = 0 on it).
   Remark there: the same for the positive kernel 1/|x| in ℝ⁵ with signed measures. Disproves [VE13, Conj. 7.3].
7. [Jay17]: "yes" for s ∈ (0,1) ∪ [d−1,d), "no" for signed f.
8. **Integer s**: flat reflectionless measures exist (c H^s on an s-plane: R^s = 0 on the plane, |R^s| ≡ const ≠ 0 off it), so
   item 3's route is blocked. For s = 1 the flatness of reflectionless measures is reported as known (Tolsa ICM 2026, Q. 4.10:
   "Only in the case n=1 is the answer to this question known"; the planar AD-regular case is [JN14] = P091, Prop. 9.1);
   exact hypotheses in ℝ^d **not re-verified here**.
9. s = 1, any d: the Melnikov–Verdera symmetrization holds for K_1 = x/|x|² (three points are coplanar), so curvature methods
   exist for s = 1 but not for s > 1 ([EN18, p. 2]: "this tool is absent for s>1").

## 4. Case split / sub-questions

* (A) **d = 3, s = 1** (integer; flat reflectionless measures = lines). Any counterexample must blow up to a flat measure at
  the density-carrying scales (conditional on item 8), with fine structure making |R| small on the support.
* (B) **d = 3, s ∈ (1,2)** non-integer: MP ⟸ N052(a) (item 3). A counterexample would produce a nonzero reflectionless measure.
* (C) **Special classes in d = 3**: radial (known); planar measures on 2-planes (in-plane problem is (2,s) with s ∈ [1,2),
  known); thin tubes around curves (line × profile); axially symmetric measures; measures on spheres/surfaces of revolution;
  two-shell and non-concentric configurations.
* (D) **Dimension**: MP(d,s) ⟹ MP(m,s) for s < m ≤ d (constructor_A §2), so for s ∈ [k,k+1) the minimal open dimension is
  d = k+2; d = 3, s ∈ [1,2) is the first open case.
* (E) Substitutes (V6), (V7): low tractability in this pass.
* Tractable now: structural reductions (V3)/(V4), special classes in (C), numerical counterexample search in (A)/(B)/(C).

## 5. Forbidden / false routes

* Componentwise maximum principles (false, item 5); anything valid for signed measures (false, item 6).
* Harmonicity/subharmonicity off the support: for s < d−1, U^s_μ = (s−1)^{−1}∫|x−y|^{1−s}dμ is superharmonic on all of ℝ^d
  (ΔU = −(d−s−1)∫|x−y|^{−s−1}dμ), its maximum can be off supp μ, and components of R^sμ are not harmonic there.
* The ENV inversion: for s < d−1, R^sμ = ∇I_α ρ with α = d−s+1 > 2; (−Δ)^{α/2} has no positive-maximum property.
* Agmon–Miranda-type principles for higher-order PDE ("do not appear applicable", [JNV13], commented-out line).
* Flux/average bounds (item 4) bound averages of |R| over spheres from below; they do not bound sup|R| from above.
* Compactness + reflectionless for **integer** s: flat reflectionless measures exist; the blow-up limit is flat, no contradiction.
* Infinite flat measures H^s|_L are not in 𝒜_d; their thickenings have |R| ≍ const on the support.
* Constructions that are planar (any continuous profile on a 2-plane, fixed thin thickening), spherical for s = 1, or straight
  "line × cross-section" tubes (infinite model) cannot give counterexamples in d = 3 (constructor_A Thms 2.3, 2.6, 4.1,
  Prop. 4.4). The best constant for planar measures in ℝ³ is exactly ρ_2(s) (Thm 2.6).
* Any argument giving a constant bounded uniformly as s ↑ d−1 (e.g. a perturbation of the s = d−1 harmonic case): impossible,
  C*(d,s) ≥ ρ_{d−1}(s) → ∞ (constructor_A Thm 4.5). The same holds as s ↑ m for every integer m ≤ d−1, including m = 1, so
  the constant of [EN18, Thm 2.3] also blows up as s ↑ 1.
* Looking for counterexamples among bent or conical sheets: the flat s-homogeneous plane is the sharp maximiser among
  homogeneous double cones (constructor_A §3). Curvature at a fixed larger scale does help, but only by a bounded factor.
  A planar profile at the pole of a sphere with a uniform background gives (1+ρ_m(s)²)^{1/2} > ρ_m(s) (constructor_A
  Thm 4.7).
* Assuming the flat sheet is extremal: false for every s in the ranges of Thm 4.5 (constructor_A Thm 4.7).
* A singular-class positive result does not imply the absolutely continuous case at fixed thickness (thickening transfers
  counterexamples upward, not positive results downward).

## 6. Claim ledger (constructor A, first pass; nothing audited)

| # | Claim | Tag | Where |
|---|-------|-----|-------|
| L1 | (V3) for μ ∈ 𝒜_d, 0<s<d: sup_{ℝ^d}|R^sμ| ≤ sup_{supp μ}|R^sμ| + C_1(d,s)θ_μ, C_1 explicit | [proved] | constructor_A §1, Prop. 1.2 |
| L2 | for 0<s<d−1: θ_μ ≤ c_2 sup_{ℝ^d}|R^sμ|, c_2 = d·2^{s+1}/(d−s−1) | [proved] | constructor_A §1, Lemma 1.3 |
| L3 | for 0<s<d−1: MP(d,s) ⟺ (V4); C* ≤ 1 + C_1C′, C′ ≤ c_2C* | [proved] | constructor_A §1, Cor. 1.4 |
| L4 | far-field bound: s ≥ 1, |R^sμ(x)| ≤ 2(diam supp μ / dist(x, supp μ))^s sup_{supp μ}|R^sμ| | [proved] | constructor_A §1, Lemma 1.5 |
| L5 | hereditary: C*(m,s) ≤ C*(d,s) for s < m ≤ d | [proved] | constructor_A §2, Prop. 2.1 |
| L6 | planar class: μ = f dH^m on an m-plane, 2 ≤ m < d, m−1 ≤ s < m: sup_{ℝ^d}|R^sμ| ≤ (1 + C_1c_g) sup_{supp μ}|R^sμ|; s = m−1: C = (1+c_N(s)²)^{1/2}, c_N(s) = √π Γ(s/2+1)/Γ((s+1)/2), c_N(1) = π/2 | [proved] (the s ∈ (m−1,m) case reproduces the ENV positive-maximum argument in-plane, Lemma 2.2) | constructor_A §2, Thm 2.3 |
| L7 | in d = 3 every measure with continuous density on a 2-plane satisfies the inequality for every s ∈ [1,2) | [proved] | constructor_A §2, Thm 2.3 |
| L19 | **sharp planar constant**: for 2 ≤ m < d, m−1 ≤ s < m, μ = f dH^m on an m-plane: sup_{ℝ^d}|R^sμ| ≤ ρ_m(s) sup_{supp μ}|R^sμ|, and ρ_m(s) is attained (L14); in ℝ³ the planar constant is exactly ρ_2(s) for all s ∈ [1,2) (π/2 at s = 1). Proof: off-plane field = explicit integrals of the in-plane field (extension identity P_h∗|·|^{α−m} = (|·|²+h²)^{(α−m)/2}, α = m−s+1) + weighted Cauchy–Schwarz (needs s ≥ 1) + in-plane principle (Lemma 2.2(a)) | [proved] (identity and constants checked numerically to 12–15 digits) | constructor_A §2, Thm 2.6 |
| L8 | line × cross-section model (s = 1, infinite): ratio ≤ 4; straight tubes and parallel bundles have |R| ≥ πλ/4 on the support | [proved] (model statement, infinite product) | constructor_A §4, Prop. 4.4 |
| L9 | non-integer s: a counterexample sequence yields a nonzero reflectionless measure | [conditional on the compactness step (C_s) of EN18 Thm 2.3, not re-verified for s > 1] | NOTE §3 item 3; constructor_A §5.2 |
| L10 | LP search, axisymmetric piecewise-constant surface densities in ℝ³ (19 regions: spheres, caps, bands, discs, cylinders, cones, two spheres, nested spheres and hemispheres, disc stacks and towers, annulus + disc, thin tori and tubes) at s ∈ {1, 1.5}, plus disc scans at s ∈ {1.25, 1.75}, with post-check: largest ratios 1.85 (s = 1.25), 2.31 (s = 1.5), 2.98 (s = 1.75), all below ρ_2(s); at s = 1, spherical caps: 1.844 (60° cap, 192 panels; increasing under refinement 1.814, 1.836, 1.842, 1.844) and 1.836 (full sphere, 16-gon constraint, 384 panels), above π/2 and below the curved bound 1.862 of L20 (same 1.4% resolution shortfall as the disc LP against π/2); stable under refinement, saturating as the test point approaches the support; no growth | [numerical] | constructor_A §3 |
| L11 | missing lemma: (ML_s) = N052(a) in ℝ³ for non-integer s ∈ (1,2) (plus (C_s)); (ML_1) = instability of the line (no μ ∈ 𝒜_3 with θ ≤ 1, |R^1μ| ≤ ε_0 on supp μ, and μ ε_0-close to λH^1 on a line, λ ∈ [1/8,1/2]). MP(3,1) ⟹ (ML_1) [proved]; (ML_1) ⟹ MP(3,1) [conditional on compactness + flatness of 1-reflectionless measures] | open | constructor_A §5.3 |
| L12 | s = 1, measures f dσ on a round sphere in ℝ³: normal component ≡ −M/2 on the sphere; sup over the sphere = sup over the support (Bochner); θ_μ ≤ 4A; sup_{ℝ³}|R^1μ| ≤ (1 + 4C_1(3,1))A = 2121·A; thin shells are not counterexamples | [proved] | constructor_A §4, Thm 4.1 |
| L13 | two-point diametral bound robust to constant fields: sup_{supp ν}|R^sν + V| ≥ ν(ℝ^d)/(4 diam^s); isolated dense clusters cannot occur in counterexamples | [proved] | constructor_A §4, Lemma 4.2, Prop. 4.3 |
| L14 | **explicit lower bound**: for d ≥ 3, 2 ≤ m ≤ d−1, 1 < s < m: C*(d,s) ≥ ρ_m(s) = Γ((m−s)/2)Γ((m+1)/2)/(Γ(m/2)Γ((m+1−s)/2)); C*(d,1) ≥ π/2; in ℝ³: C*(3,s) ≥ (√π/2)Γ(1−s/2)/Γ((3−s)/2) (= 2.62 at s = 1.5, 10.68 at s = 1.9); C*(d,s) ≥ ρ_{d−1}(s) → ∞ as s ↑ d−1 although C*(d,s) = 1 on [d−1,d); for d ≥ 4 also blow-up as s ↑ m at interior integers m ∈ [2, d−2]; improved to (1+ρ_m(s)²)^{1/2} by L20 | [proved] (closed form via the Riesz composition formula, Landkof (1.1.3), analytically continued; checked numerically to 8 digits) | constructor_A §4, Thm 4.5(a),(b); §3 |
| L15 | s = 1, any d, μ ∈ 𝒢_d(1): ∫|R^1μ|²dμ = c²(μ)/6 exactly (untruncated Melnikov–Verdera); counterexamples for s = 1 have c²(μ_n) = o(μ_n(ℝ^d)) | [proved] | constructor_A §5, Prop. 5.1 |
| L16 | uniform sphere, s = 1: sup_{ℝ³}|R^1σ| / sup_{S²}|R^1σ| = max_{ρ>1} g(ρ) = 1.1997, so C*(3,1) ≥ 1.1997 (superseded by L14, L20) | [proved] (one-variable maximisation) | constructor_A §3 |
| L17 | lines, any d ≥ 2, 0 < s < 1: C*(d,s) ≥ ρ_1(s) = Γ((1−s)/2)/(√πΓ(1−s/2)) ~ 2/(π(1−s)) → ∞ as s ↑ 1; so the constant of [EN18, Thm 2.3] is unbounded near s = 1 | [proved] (in-line constant c_1(s) = π cot(πs/2) by Beta integrals; checked numerically to 12 digits) | constructor_A §4, Thm 4.5(c) |
| L18 | homogeneous double cones in ℝ³, density |x|^{s−2}: ratio maximal at the flat plane (half-angle 90°): 2.62 vs ≤ 2.32 for half-angle ≤ 88° at s = 1.5; 10.68 vs ≤ 2.37 at s = 1.9 | [numerical] | constructor_A §3 |
| L20 | **curvature boost**: in the ranges of L14/L17 (1 < s < m, 2 ≤ m ≤ d−1; s = 1, m = 2; 0 < s < m = 1): C*(d,s) ≥ (1+ρ_m(s)²)^{1/2}. In ℝ³: 1.8621 (s = 1), 2.172 (1.25), 2.806 (1.5), 4.761 (1.75). Construction: the uniform measure bσ on a round m-sphere (field −bB_s q, normal) plus the homogeneous planar profile of L14 rescaled to size ε at the south pole. On the support |R| ≤ ((bB_s)² + c²)^{1/2} + o(1) (orthogonal fields); at distance ε below the pole |R| ≥ bB_s + c′ − o(1); optimal bB_s = c²/c′. So no planar measure is extremal (cf. L19) | [proved] (s = 1 cap LP approaches it from below: 1.844) | constructor_A §4, Thm 4.7 |
