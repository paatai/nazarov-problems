STATUS: constructor A, first pass, COMPLETE draft (2026-12-07 23:57 UTC); not audited, self-checked once (§§1–4 and
Thm 4.7). §§1–5 written; §3 numerics final for this pass, plus the s = 1 cap scans. No counterexample found. New results:
* Theorem 2.6: the sharp planar constant is exactly ρ_m(s) for m−1 ≤ s < m.
* Theorem 4.1: s = 1 on spheres.
* Theorem 4.5: C*(d,s) ≥ ρ_m(s) → ∞ as s ↑ m for each integer m ≤ d−1, in particular as s ↑ d−1.
* Theorem 4.7: C*(d,s) ≥ (1+ρ_m(s)²)^{1/2}, so flat sheets are not extremal; C*(3,1) ≥ (1+π²/4)^{1/2} = 1.862.
* Prop. 5.1: untruncated Menger identity, s = 1.
Missing lemmas (ML_s), (ML_1) in §5.3.

# Constructor A — maximum principle for s-Riesz transforms below codimension 1 (N047)

Mechanism A: counterexample search first (d = 3, s ∈ [1,2)), then a special class / structural reduction, then the missing lemma.
Notation as in `NOTE.md` §2: K(x) = K_s(x) = x|x|^{−s−1}, R^sμ(x) = ∫K(y−x)dμ(y), θ_μ = sup_{x,r} μ(B(x,r))/r^s,
𝒜_d = measures with continuous compactly supported density ρ ≥ 0, ρ ≢ 0, C*(d,s) = best constant in MP(d,s) (∈ [1,∞]).
Balls B(x,r) are open; closed balls are covered by μ(B̄(x,r)) ≤ θ_μr^s (Remark 1.2′). ω_d = |B(0,1)|,
σ_{d−1} = dω_d = |S^{d−1}|.

**Results at a glance.**
* Not refuted. Numerical counterexample search in ℝ³ [numerical, §3]. It used axisymmetric surface densities with LP and
  post-check: 19 regions at s = 1 and 1.5, and disc scans at s = 1.25 and 1.75. There was also an exact homogeneous
  double-cone family at s = 1.5 and 1.9, and spherical caps at s = 1. All ratios are bounded and saturate under
  refinement. The largest LP ratios are 1.844 (s = 1, 60° cap), 1.85 (s = 1.25), 2.31 (s = 1.5) and 2.98 (s = 1.75).
  Every one stays below the explicit lower bound of Theorem 4.7. Among double cones the flat plane is the sharp
  maximiser.
* [proved] Density reformulation with explicit constants (Prop. 1.2, Lemma 1.3, Cor. 1.4). Heredity C*(m,s) ≤ C*(d,s)
  (Prop. 2.1). Planar class for m−1 ≤ s < m (Thm 2.3); in ℝ³ this covers every s ∈ [1,2). Spheres for s = 1 (Thm 4.1).
  Isolated clusters excluded (Prop. 4.3). Menger identity for s = 1 (Prop. 5.1).
* [proved] **Sharp planar constant** (Thm 2.6). For m−1 ≤ s < m, measures with continuous density on an m-plane in ℝ^d
  satisfy the principle with constant exactly ρ_m(s). In ℝ³ this is ρ_2(s) for every s ∈ [1,2), e.g. π/2 at s = 1. The
  proof represents the off-plane field as an integral of the in-plane field, via the Caffarelli–Silvestre-type identity
  (2.6.2), and closes with a weighted Cauchy–Schwarz inequality.
* [proved] **Lower bound** (Thm 4.5). C*(d,s) ≥ ρ_m(s) for 1 < s < m ≤ d−1 and for 0 < s < m = 1. In ℝ³,
  C*(3,s) ≥ (√π/2)Γ(1−s/2)/Γ((3−s)/2) ~ 1/(2−s), and C*(3,1) ≥ π/2. So the constant must blow up as s ↑ d−1, while
  C*(d,s) = 1 on [d−1,d). More generally it blows up as s ↑ m for every integer m ≤ d−1, which includes the constant of
  the solved case 0 < s < 1 [EN18].
* [proved] **Curvature boost** (Thm 4.7). C*(d,s) ≥ (1+ρ_m(s)²)^{1/2} in the same ranges. The construction lays the
  planar profile at the pole of a round sphere carrying a uniform background, whose field is normal on the sphere. On the
  support the two fields add in quadrature; just off the pole they add linearly. So no planar measure is extremal. In ℝ³:
  C*(3,1) ≥ (1+π²/4)^{1/2} = 1.8621, and 2.172, 2.806, 4.761 at s = 1.25, 1.5, 1.75. The s = 1 cap LP rediscovers the
  mechanism numerically (1.844).
* Missing lemma (§5.3): for non-integer s, nonexistence of s-reflectionless measures with bounded density in ℝ³ (N052(a))
  plus the compactness step. For s = 1, instability of the line (ML_1), which is equivalent to MP(3,1) modulo the
  reflectionless theory.

---------------------------------------------------------------------------------------------------------------------------
## 1. The density reformulation

We work in a class slightly larger than 𝒜_d, so that singular "planar" measures (§2) are covered by the same proofs.

**Definition.** 𝒢_d(s) is the set of finite positive compactly supported Borel measures μ ≠ 0 on ℝ^d such that
* (G1) Λ_μ := sup_{w∈ℝ^d} ∫|y−w|^{−s}dμ(y) < ∞;
* (G2) R^sμ is continuous on ℝ^d;
* (G3) the set S_0(μ) := {z ∈ supp μ : lim_{t→0} μ(B(z,t))/μ(B(z,t/4)) exists and is < 2·4^d} is dense in supp μ;
* (G4) μ(∂B(z,τ)) = 0 for every z ∈ supp μ and τ > 0.

(G1) gives θ_μ ≤ Λ_μ < ∞ (since μ(B(w,r))r^{−s} ≤ ∫_{B(w,r)}|y−w|^{−s}dμ) and absolute convergence of every integral below.
𝒜_d ⊂ 𝒢_d(s) for 0 < s < d: (G1) because ρ is bounded with compact support; (G2) standard (dominated convergence; |y−w|^{−s}
is locally integrable); (G3) with S_0 ⊃ {ρ > 0}, which is dense in supp μ, because μ(B(z,t)) = ρ(z)ω_d t^d(1+o(1)) as t → 0,
so the ratio tends to 4^d; (G4) by absolute continuity.

**Lemma 1.1 (elementary kernel bounds).** Let 0 < s < d, μ positive with θ_μ ≤ θ.
(a) If |a−b| ≤ |b|/2 then |K(a)−K(b)| ≤ C_K|a−b|/|b|^{s+1}, C_K := max(1,s)·2^{s+1}.
(b) For z ∈ ℝ^d, t > 0: ∫_{|y−z|≥t}|y−z|^{−s−1}dμ(y) ≤ (s+1)θ/t.
(c) For w ∈ ℝ^d, t > 0: ∫_{B(w,t)}|y−w|^{1−s}dμ(y) ≤ max(1,s)θt.

*Proof.* (a) DK(x) = |x|^{−s−1}(I − (s+1)x̂x̂^T) has operator norm max(1,s)|x|^{−s−1}; on the segment [a,b] one has
|x| ≥ |b|/2. (b) With G(u) = μ(B(z,u)) ≤ θu^s: ∫_{|y−z|≥t}|y−z|^{−s−1}dμ = ∫_{[t,∞)}u^{−s−1}dG(u) ≤ (s+1)∫_t^∞G(u)u^{−s−2}du
≤ (s+1)θ/t (the boundary term −t^{−s−1}G(t) is ≤ 0; at ∞ it vanishes since μ is finite). (c) For s ≥ 1:
∫_{[0,t)}u^{1−s}dG = t^{1−s}G(t) + (s−1)∫_0^t u^{−s}G(u)du ≤ θt + (s−1)θt = sθt (u^{1−s}G(u) ≤ θu → 0 at 0).
For s < 1: u^{1−s} ≤ t^{1−s} and G(t) ≤ θt^s. ∎

**Proposition 1.2 (Cotlar-type bound; the weak form (V3)) [proved].** Let 0 < s < d and μ ∈ 𝒢_d(s). Put
A := sup_{supp μ}|R^sμ| and θ := θ_μ. Then for every x ∈ ℝ^d
  |R^sμ(x)| ≤ A + C_1θ,  C_1 = C_1(d,s) := 2·4^s + 2^s + 8·4^d·max(1,s) + C_K(s+1).

*Proof.* For z ∈ ℝ^d and τ > 0 write R_τμ(z) := ∫_{|y−z|>τ}K(y−z)dμ(y). For fixed τ the map z ↦ R_τμ(z) is continuous at
every z ∈ supp μ: if z_n → z, the integrands K(y−z_n)1_{|y−z_n|>τ} are bounded by τ^{−s} and converge to K(y−z)1_{|y−z|>τ} at
every y ∉ ∂B(z,τ), i.e. μ-a.e. by (G4); dominated convergence (μ is finite).

*Step 1: for z ∈ supp μ and τ > 0, |R_τμ(z)| ≤ A + C_0θ, C_0 := 2·4^s + 8·4^d·max(1,s) + C_K(s+1)/2.*
By continuity of R_τμ and density of S_0(μ) it suffices to take z ∈ S_0(μ). Put b := 2·4^d, τ_k := 4^{−k}τ,
a_k := μ(B(z,τ_k)) > 0 (z ∈ supp μ). Since a_k/a_{k+1} has a limit < b, the index k* := min{k ≥ 0 : a_k ≤ b·a_{k+1}} exists.
For k < k*, a_{k+1} < a_k/b, hence a_k ≤ b^{−k}a_0 ≤ b^{−k}θτ^s, and
  |R_τμ(z) − R_{τ_{k*}}μ(z)| ≤ Σ_{k<k*} ∫_{τ_{k+1}<|y−z|≤τ_k}|y−z|^{−s}dμ ≤ Σ_{k<k*} τ_{k+1}^{−s}a_k
  ≤ 4^sθ Σ_{k≥0}(4^s/b)^k ≤ 2·4^sθ     (4^s/b ≤ 1/2).
Let τ′ := τ_{k*}, B′ := B(z,τ′); then μ(B′) ≤ b·μ(B(z,τ′/4)). Let φ(w) := min{1, max{0, 2 − 4|w−z|/τ′}}: 0 ≤ φ ≤ 1, φ = 1 on
B(z,τ′/4), φ = 0 off B(z,τ′/2), Lip φ = 4/τ′; Φ := ∫φdμ ≥ μ(B(z,τ′/4)) ≥ μ(B′)/b > 0.
For w ∈ B̄(z,τ′/2) split R^sμ(w) = L(w) + ∫_{ℝ^d∖B′}K(y−w)dμ(y), L(w) := ∫_{B′}K(y−w)dμ(y). For y ∉ B′ we have
|w−z| ≤ τ′/2 ≤ |y−z|/2, so by Lemma 1.1(a),(b)
  |∫_{ℝ^d∖B′}K(y−w)dμ(y) − R_{τ′}μ(z)| ≤ C_K(τ′/2)(s+1)θ/τ′ = C_K(s+1)θ/2.
Integrating against φ dμ and dividing by Φ:
  |R_{τ′}μ(z)| ≤ Φ^{−1}|∫R^sμ φ dμ| + Φ^{−1}|∫Lφ dμ| + C_K(s+1)θ/2.
First term: φμ is carried by supp μ, where |R^sμ| ≤ A; so it is ≤ A. Second term: ∫Lφdμ = ∬_{B′×B′}K(y−w)φ(w)dμ(y)dμ(w)
(absolutely convergent by (G1)); exchanging the names y, w and using K(−x) = −K(x),
  ∫Lφdμ = ½∬_{B′×B′}K(y−w)(φ(w)−φ(y))dμ(y)dμ(w),  so  |∫Lφdμ| ≤ ½·(4/τ′)∬_{B′×B′}|y−w|^{1−s}dμdμ.
For w ∈ B′, B′ ⊂ B(w,2τ′) and Lemma 1.1(c) gives ∫_{B′}|y−w|^{1−s}dμ(y) ≤ 2max(1,s)θτ′. Hence
|∫Lφdμ| ≤ 4max(1,s)θμ(B′) and Φ^{−1}|∫Lφdμ| ≤ 4max(1,s)bθ = 8·4^d max(1,s)θ. Collecting,
|R_τμ(z)| ≤ A + [2·4^s + 8·4^d max(1,s) + C_K(s+1)/2]θ.

*Step 2: x ∉ supp μ.* Let r := dist(x, supp μ) > 0 and x* ∈ supp μ with |x−x*| = r. Then
  R^sμ(x) − R_{2r}μ(x*) = ∫_{|y−x*|≤2r}K(y−x)dμ(y) + ∫_{|y−x*|>2r}[K(y−x) − K(y−x*)]dμ(y).
Every y ∈ supp μ has |y−x| ≥ r, so the first integral is ≤ r^{−s}μ(B̄(x*,2r)) ≤ 2^sθ. In the second, |x−x*| = r ≤ |y−x*|/2,
so by Lemma 1.1(a),(b) it is ≤ C_K r(s+1)θ/(2r) = C_K(s+1)θ/2. With Step 1 at z = x*, τ = 2r:
|R^sμ(x)| ≤ A + (C_0 + 2^s + C_K(s+1)/2)θ = A + C_1θ. For x ∈ supp μ the bound is trivial. ∎

*Remark 1.2′.* (G4) is used only for the continuity of R_τμ at points of supp μ (Step 1). Open versus closed balls never matter
for the growth bounds, since μ(B̄(x,r)) = lim μ(B(x,r+1/n)) ≤ θr^s. (G4) holds for 𝒜_d, for the planar measures of §2 (a sphere
meets an m-plane in an (m−1)-sphere, a point or ∅, all H^m-null) and for the spherical measures of §4 (a sphere centred at a
point of S² meets S² in a circle, a point or ∅). It can fail for a sphere centred off the support, e.g. ∂B(0,1) for
μ = σ on S²; this is harmless.

*Remark.* [EN18, p. 5] states this inequality (with an unspecified C in front of sup_{supp}) as a consequence of
[NTV98, Thm 7.1]; the proof above is self-contained, has constant 1 in front of A, and needs no a priori growth hypothesis
beyond θ_μ < ∞.

**Lemma 1.3 (flux bound; one half of [EN18, Lemma 2.2]) [proved].** Let 0 < s < d−1 and μ ∈ 𝒜_d. For every ball B = B(x_0,r),
  μ(B) ≤ c_2 r^s sup_{∂B}|R^sμ|,  c_2 = c_2(d,s) := d·2^{s+1}/(d−s−1).  In particular θ_μ ≤ c_2 sup_{ℝ^d}|R^sμ|.

*Proof.* Since s+1 < d, ∇K is locally integrable and the distributional gradient of K has no singular part at 0 (the flux of K
through ∂B(0,ε) is O(ε^{d−1−s}) → 0); hence R^sμ = K̃∗ρ with K̃(x) = K(−x) is C¹, and
div R^sμ(x) = −(d−s−1)W(x), W(x) := ∫|x−y|^{−s−1}dμ(y), pointwise. By the divergence theorem,
|∫_{∂B}R^sμ·n dσ| = (d−s−1)∫_B W dx ≥ (d−s−1)∫_B∫_B|x−y|^{−s−1}dx dμ(y) ≥ (d−s−1)μ(B)ω_d r^d(2r)^{−s−1},
because |x−y| < 2r for x, y ∈ B. The left side is ≤ σ_{d−1}r^{d−1}sup_{∂B}|R^sμ| = dω_d r^{d−1}sup_{∂B}|R^sμ|. ∎

**Corollary 1.4 (MP ⟺ density form (V4)) [proved].** Let 0 < s < d−1.
(a) If θ_μ ≤ C′ sup_{supp μ}|R^sμ| for all μ ∈ 𝒜_d, then MP(d,s) holds with C* ≤ 1 + C_1C′.
(b) If MP(d,s) holds with constant C, then θ_μ ≤ c_2 C sup_{supp μ}|R^sμ| for all μ ∈ 𝒜_d.
Consequently a counterexample to MP(d,s) is exactly a sequence μ_n ∈ 𝒜_d with θ_{μ_n} = 1 and sup_{supp μ_n}|R^sμ_n| → 0;
along it sup_{ℝ^d}|R^sμ_n| ∈ [1/c_2, C_1 + o(1)].

*Proof.* (a) Prop. 1.2. (b) Lemma 1.3. The last sentence: rescale so that θ = 1, then Lemma 1.3 and Prop. 1.2. ∎

**Lemma 1.5 (far-field bound) [proved].** Let s ≥ 1, μ finite positive with compact support, R^sμ defined (absolutely) on
supp μ, D := diam supp μ, M := μ(ℝ^d). There is z_0 ∈ supp μ with |R^sμ(z_0)| ≥ M/(2D^s). Consequently, if
dist(x, supp μ) ≥ λD then |R^sμ(x)| ≤ M(λD)^{−s} ≤ 2λ^{−s} sup_{supp μ}|R^sμ|.

*Proof.* Take z_0, z_1 ∈ supp μ with |z_0 − z_1| = D, e := (z_0−z_1)/D. For w ∈ supp μ, |w−z_1| ≤ D expands to
2(z_0−w)·(z_0−z_1) ≥ |z_0−w|², i.e. (z_0−w)·e ≥ |z_0−w|²/(2D). Hence
−R^sμ(z_0)·e = ∫(z_0−w)·e |z_0−w|^{−s−1}dμ(w) ≥ (2D)^{−1}∫|z_0−w|^{1−s}dμ(w) ≥ (2D)^{−1}D^{1−s}M, using 1−s ≤ 0 and
|z_0−w| ≤ D. The second claim: |R^sμ(x)| ≤ ∫|y−x|^{−s}dμ ≤ M dist(x,supp μ)^{−s}. ∎

So a counterexample must live at points within o(diam supp μ) of the support, at scales where the measure is much more
concentrated than at the top scale.

---------------------------------------------------------------------------------------------------------------------------
## 2. Lower-dimensional planes: heredity and the planar class

Fix 1 ≤ m < d, write ℝ^d = ℝ^m × ℝ^{d−m}, x = (x′,x″). For f ≥ 0 continuous with compact support on ℝ^m, f ≢ 0, let
μ_f := f(x′)dx′ ⊗ δ_0(x″) (planar measure) and R_m f := R^s(f dm_m) computed in ℝ^m. For s < m:
* On the plane: R^sμ_f(x′,0) = (R_m f(x′), 0) (the kernel restricted to the plane is the kernel of ℝ^m).
* Off the plane, at (x′,h), h ∈ ℝ^{d−m}∖{0}: R^sμ_f(x′,h) = (T_h f(x′), N(x′,h)), where
  T_h f(x′) := ∫(y′−x′)(|y′−x′|²+|h|²)^{−(s+1)/2}f(y′)dy′ and N(x′,h) := −h∫(|y′−x′|²+|h|²)^{−(s+1)/2}f(y′)dy′.
* μ_f ∈ 𝒢_d(s): (G1) since |y−w| ≥ |y′−w′| and |z′|^{−s} ∈ L¹_loc(ℝ^m); (G3) at points with f(z′) > 0 the ratio tends to 4^m;
  spheres meet the plane in null sets. (G2): T_h f → R_m f uniformly as h → 0 (dominated convergence with the L¹_loc majorant
  |y′−x′|^{−s}, uniformly in x′ because f is bounded with compact support), and |N(x′,h)| ≤ ‖f‖_∞|h|∫_{|z′|<D}(|z′|²+|h|²)^{−(s+1)/2}dz′
  → 0 uniformly (it is O(|h|), O(|h| log(1/|h|)) or O(|h|^{m−s}) according as s+1 <, =, > m); continuity off the plane is clear.

**Proposition 2.1 (heredity) [proved].** For s < m ≤ d: C*(m,s) ≤ C*(d,s). In words: a counterexample family in ℝ^m gives one
in ℝ^d; MP(d,s) implies MP(m,s).

*Proof.* (m = d trivial.) Let f be as above. Choose g_δ ≥ 0 continuous on ℝ^{d−m}, supp g_δ = B̄(0,δ), ∫g_δ = 1, and put
μ_δ := f ⊗ g_δ ∈ 𝒜_d. By Fubini R^sμ_δ(x′,x″) = ∫g_δ(u)R^sμ_f(x′,x″−u)du. R^sμ_f is continuous and tends to 0 at ∞, hence
uniformly continuous with a modulus ω; so ‖R^sμ_δ − R^sμ_f‖_∞ ≤ ω(δ). Also supp μ_δ = supp f × B̄(0,δ). Therefore
sup_{supp μ_δ}|R^sμ_δ| ≤ sup_{supp f×{0}}|R^sμ_f| + 2ω(δ) = sup_{supp f}|R_m f| + 2ω(δ), and
sup_{ℝ^d}|R^sμ_δ| ≥ sup_{ℝ^m×{0}}|R^sμ_f| − ω(δ) = sup_{ℝ^m}|R_m f| − ω(δ). Since sup_{supp f}|R_m f| > 0 (Lemma 1.5 for s ≥ 1;
for s < 1 sum the two diametral inequalities, using a^{1−s}+b^{1−s} ≥ (a+b)^{1−s}), letting δ → 0 gives
C*(d,s) ≥ sup_{ℝ^m}|R_m f| / sup_{supp f}|R_m f|. Take the supremum over f; the class of continuous f is the class 𝒜_m. ∎

**Lemma 2.2 (in-plane principle and in-plane growth for m−1 ≤ s < m) [proved; the s ∈ (m−1,m) part is the ENV argument].**
Let m ≥ 2, m−1 ≤ s < m, f ∈ C_c(ℝ^m), f ≥ 0, f ≢ 0, ν := f dm_m, A_m := sup_{supp f}|R_m f|. Then
(a) sup_{ℝ^m}|R_m f| = A_m;
(b) ν(B(x′,r)) ≤ c_g r^s A_m for all x′, r, with c_g = 1 if s = m−1 and c_g = c_g(m,s) < ∞ if m−1 < s < m.

*Proof.* (a) s = m−1: each component of R_m f is harmonic off supp f and tends to 0 at ∞; for a unit vector e the function
e·R_m f has its supremum over the closure of each component of ℝ^m∖supp f on the boundary or at ∞ (value 0); boundaries lie in
supp f. Hence sup_{ℝ^m} e·R_m f ≤ max(0, sup_{supp f} e·R_m f) ≤ A_m, and sup|R_m f| = sup_e sup e·R_m f ≤ A_m.
s ∈ (m−1,m), first for f ∈ C_c^∞: u := e·R_m f = (s−1)^{−1}∫|x−y|^{1−s}∂_e f(y)dy (integrate by parts in y; e·K(y−x) =
∂_{e,y}|y−x|^{1−s}/(1−s)). With α := m−s+1 ∈ (1,2), |x|^{1−s} = |x|^{α−m} is a positive multiple of the kernel of the Riesz
potential I_α, so u = c I_α(∂_e f), c > 0, u ∈ C^∞, u(x) = O(|x|^{−s}) at ∞, and (−Δ)^{α/2}u = c ∂_e f, where for such u
(−Δ)^{α/2}u(x) = c_{m,α} P.V.∫(u(x)−u(y))|x−y|^{−m−α}dy with c_{m,α} > 0. If sup u > 0 it is attained at some x_0 (u → 0 at ∞);
there the integrand is ≥ 0 and not a.e. 0, so ∂_e f(x_0) ≠ 0 and x_0 ∈ supp f. Thus sup_{ℝ^m}e·R_m f ≤ max(0, sup_{supp f}e·R_m f),
and as before sup|R_m f| ≤ A_m. For continuous f: mollify, f_n := f∗η_{1/n} ∈ C_c^∞, supp f_n ⊂ (supp f)_{1/n},
‖f_n − f‖_∞ → 0 with supports in a fixed compact set; then ‖R_m f_n − R_m f‖_∞ ≤ C‖f_n−f‖_∞ → 0 (|z|^{−s} ∈ L¹_loc), so
sup_{ℝ^m}|R_m f| = lim sup_{ℝ^m}|R_m f_n| ≤ lim sup_{(supp f)_{1/n}}|R_m f_n| = sup_{supp f}|R_m f| by uniform convergence and
continuity of R_m f.
(b) s = m−1: the field of a unit point mass at y, (y−x)|y−x|^{−m}, has flux −σ_{m−1} through every sphere around y and 0 through
spheres not enclosing y; integrating against ν (ν charges no sphere), ∫_{∂B}R_m f·n = −σ_{m−1}ν(B), whence
σ_{m−1}ν(B(x′,r)) ≤ σ_{m−1}r^{m−1}sup_{∂B}|R_m f| ≤ σ_{m−1}r^sA_m by (a).
s ∈ (m−1,m): put 2β := s+1−m ∈ (0,1). For g ∈ C_c^∞ let φ := I_{2β}g (Riesz potential, φ̂ = |ξ|^{−2β}ĝ). Fourier calculus
(K̂ is a positive multiple of −iξ|ξ|^{−α}, α = m−s+1, α + 2β = 2) gives ∫_{ℝ^m}R_m f·∇φ dm = κ∫g dν with κ = κ(m,s) > 0;
all integrals converge absolutely because |∇φ(x)| ≲ (1+|x|)^{2β−m−1} ∈ L¹ (as 2β < 1). Take g = g_1((·−x′)/r) with g_1 ∈ C_c^∞,
0 ≤ g_1 ≤ 1, g_1 = 1 on B(0,1); by scaling ‖∇I_{2β}g‖_{L¹} = r^{m−1+2β}‖∇I_{2β}g_1‖_{L¹} = r^s C_g. Hence
κν(B(x′,r)) ≤ κ∫g dν ≤ C_g r^s sup_{ℝ^m}|R_m f| = C_g r^s A_m by (a); c_g := C_g/κ. ∎

**Theorem 2.3 (planar class) [proved].** Let 2 ≤ m < d, m−1 ≤ s < m, f ∈ C_c(ℝ^m), f ≥ 0, f ≢ 0, μ := μ_f. Then
  sup_{ℝ^d}|R^sμ| ≤ (1 + C_1(d,s)c_g(m,s)) sup_{supp μ}|R^sμ|.
For s = m−1 the constant can be taken (1 + c_N(s)²)^{1/2} with c_N(s) := √π Γ(s/2+1)/Γ((s+1)/2); for s = 1 (m = 2, any d ≥ 3)
this is (1+π²/4)^{1/2} ≈ 1.862. Theorem 2.6 improves the constant to the sharp value ρ_m(s) for all m−1 ≤ s < m
(π/2 for s = 1). In particular, **in ℝ³ every measure with continuous density on a plane satisfies the maximum
principle for every s ∈ [1,2)**, and by thickening (proof of Prop. 2.1) no family of thin slabs around a plane, with a fixed
continuous profile f, can be a counterexample in ℝ³.

*Proof.* On supp μ = supp f × {0} we have |R^sμ| = |R_m f|, so sup_{supp μ}|R^sμ| = A_m. Also θ_μ = θ_ν (balls of ℝ^d meet the
plane in balls of ℝ^m of no larger radius, and balls centred on the plane give equality), so θ_μ ≤ c_g A_m by Lemma 2.2(b).
Proposition 1.2 applies to μ ∈ 𝒢_d(s) and gives sup_{ℝ^d}|R^sμ| ≤ A_m + C_1θ_μ ≤ (1 + C_1c_g)A_m.
Better constant for s = m−1. (i) Poisson subordination: for h > 0, P_h(z′) := c h²(|z′|²+h²)^{−(m+2)/2} with c chosen so that
∫P_h = 1. For s = m−1 ≥ 2 a direct computation gives Δ_{z′}(|z′|²+h²)^{(1−s)/2} = −(m−2)m h²(|z′|²+h²)^{−(m+2)/2} (and for
m = 2, s = 1: Δ ½log(|z′|²+h²) = 2h²(|z′|²+h²)^{−2}), so (|z′|²+h²)^{(1−s)/2} is the Newtonian potential in ℝ^m of a positive
multiple of P_h, the multiple being fixed by the behaviour at ∞; differentiating, T_h f = P_{|h|}∗(R_m f). Hence
|T_h f| ≤ sup_{ℝ^m}|R_m f| = A_m by Lemma 2.2(a). (ii) Normal part: with G(t) := ν(B(x′,t)) ≤ θ_ν t^s and
ψ(t) := |h|(t²+|h|²)^{−(s+1)/2} decreasing, |N(x′,h)| = ∫ψ(|y′−x′|)dν(y′) = ∫_0^∞(−ψ′)G dt ≤ θ_ν∫_0^∞ψ(t)s t^{s−1}dt
= θ_ν s∫_0^∞u^{s−1}(1+u²)^{−(s+1)/2}du = θ_ν (s/2)B(s/2,1/2) = c_N(s)θ_ν ≤ c_N(s)A_m (c_g = 1 for s = m−1).
The two parts are orthogonal: |R^sμ(x′,h)|² ≤ A_m²(1 + c_N²). ∎

*Remark 2.4.* For s ∈ (m−1,m) the same subordination holds with the fractional Poisson kernel
P_h = c h^{α}(|z′|²+h²)^{−(m+α)/2}, α = m−s+1 ∈ (1,2) (Caffarelli–Silvestre extension; (|z′|²+y²)^{(α−m)/2} is the fundamental
solution of div(y^{1−α}∇·)). This is proved in Theorem 2.6, Step 1(ii), identity (2.6.2), and Theorem 2.6 gives the sharp
constant.

*Remark 2.5 (what the planar class does and does not say).* For m−1 ≤ s < m the in-plane problem is the solved range, so the
planar class in ℝ³ is a genuinely "codimension > 1" class (s < d−1 = 2) on which the principle holds with an explicit constant.
It cannot be pushed to measures with continuous density in a slab of fixed thickness: the proof uses that the normal component
of R^sμ vanishes on the support, which fails in the interior of a slab at scales below the thickness. Heredity shows conversely
that planar counterexamples for s < m−1 would be counterexamples in ℝ^m; so planar classes never give new counterexamples.

**Theorem 2.6 (sharp planar constant) [proved].** Let 2 ≤ m < d, m−1 ≤ s < m, f ∈ C_c(ℝ^m), f ≥ 0, f ≢ 0, μ := μ_f. Then
  sup_{ℝ^d}|R^sμ| ≤ ρ_m(s) sup_{supp μ}|R^sμ|,  ρ_m(s) = Γ((m−s)/2)Γ((m+1)/2) / (Γ(m/2)Γ((m+1−s)/2)),
and ρ_m(s) is sharp (Theorem 4.5(a),(b)). So the best constant for measures with continuous density on an m-plane is exactly
ρ_m(s). In ℝ³ it is ρ_2(s) = (√π/2)Γ(1−s/2)/Γ((3−s)/2) for every s ∈ [1,2): π/2 at s = 1, 2.622 at s = 1.5, and ~ 1/(2−s).
At s = m−1, ρ_m(m−1) = c_N(m−1).

*Proof.* Put α := m−s+1 ∈ (1,2], E := R_m f and A := sup_{supp f}|E| = sup_{ℝ^m}|E| (Lemma 2.2(a)). Let
w_h(z) := (|z|²+h²)^{−(m+α)/2} and J_k := ∫_{ℝ^m}w_1|z|^k dz = (σ_{m−1}/2)B((m+k)/2, (α−k)/2) for −m < k < α. Put
c := 1/J_0 and P_h := c h^α w_h, so that P_h > 0 and ∫P_h = 1. Fix an off-plane point; by translation it is (0, he) with
e a unit normal and h > 0. The field there is (T, Ne) with T ∈ ℝ^m.

*Step 1 (representation).* We claim
  T = c h^α∫w_h(y)E(y)dy = (P_h∗E)(0),  N = c h^{α−1}∫w_h(y) y·E(y)dy.   (2.6.1)
(i) Case s = m−1 (α = 2, c = m/σ_{m−1}). Let u := (m−2)^{−1}∫|x−y|^{2−m}f(y)dy (m ≥ 3), or u := −∫log|x−y|f(y)dy (m = 2).
Then u ∈ C¹, ∇u = E, and Δu = −σ_{m−1}f in the sense of distributions. Directly,
T = ∫y(|y|²+h²)^{−m/2}f dy and N = −h∫(|y|²+h²)^{−m/2}f dy. Put G := (|y|²+h²)^{(2−m)/2}/(2−m) (or ½log(|y|²+h²) if m = 2),
so ∇G = y(|y|²+h²)^{−m/2} and ΔG = mh²w_h. Insert f = −Δu/σ_{m−1} and integrate by parts; for T also use ∂_jE_i = ∂_iE_j.
This is justified with a cutoff: E = O(|y|^{1−m}), u = O(|y|^{2−m}) or O(log|y|), and the kernels and their derivatives
decay fast enough. The result is (2.6.1).
(ii) Case m−1 < s < m (so s > 1). Let Ũ(x) := (s−1)^{−1}∫|x−y|^{1−s}dμ(y), so R^sμ = ∇Ũ, and u := Ũ(·,0), so ∇u = E. The
extension identity is
  P_h ∗ |·|^{α−m} = (|·|²+h²)^{(α−m)/2}  on ℝ^m  (0 < α < m).   (2.6.2)
To prove it, put p := (m+α)/2 and q := (m−α)/2, so p + q = m. Write both factors by Gaussian subordination,
(|z|²+h²)^{−γ} = Γ(γ)^{−1}∫_0^∞t^{γ−1}e^{−t(|z|²+h²)}dt (also with h = 0), and use
e^{−t|·|²}∗e^{−τ|·|²}(x) = (π/(t+τ))^{m/2}e^{−tτ|x|²/(t+τ)}. By Tonelli (all integrands are positive) the left side at x is
  cπ^{m/2}h^αΓ(p)^{−1}Γ(q)^{−1}∫_0^∞∫_0^∞t^{p−1}τ^{q−1}(t+τ)^{−m/2}e^{−th²−tτ|x|²/(t+τ)}dτdt.
Substitute τ = tσ and integrate in t; the power of t is m/2 − 1. The double integral becomes
  Γ(m/2)∫_0^∞σ^{q−1}(h² + σ(h²+|x|²))^{−m/2}dσ = Γ(m/2)h^{−α}(h²+|x|²)^{−q}B(q, α/2),
by the substitution σ = h²u/(h²+|x|²). Since B(q,α/2) = Γ(q)Γ(α/2)/Γ(m/2), the left side of (2.6.2) equals
cπ^{m/2}Γ(α/2)Γ(p)^{−1}(h²+|x|²)^{−q}. The constant is 1 because 1/c = J_0 = π^{m/2}Γ(α/2)/Γ(p). Since α − m = 1 − s,
(2.6.2) and Tonelli give Ũ(x′, he) = (P_h∗u)(x′). Hence T = P_h∗E, and N = ∂_h(P_h∗u) = (∂_hP_h)∗u. A direct computation gives
∂_h(h^αw_h) = h^{α−1}(|z|²+h²)^{−(m+α)/2−1}(α|z|² − mh²) = −h^{α−1}div Z_h, where Z_h(z) := z w_h(z). Integrating by
parts (Z_h = O(|z|^{1−m−α}), u = O(|z|^{α−m})) gives N = −c h^{α−1}(Z_h∗·E)(0), which is (2.6.1).

*Step 2 (Cauchy–Schwarz).* By (2.6.1) and the substitution y = hz, for a ∈ ℝ^m and β ∈ ℝ,
  a·T + βN = c∫w_1(z)(a + βz)·E(hz)dz,  so  |a·T + βN| ≤ cA∫w_1|a + βz|dz.
By Cauchy–Schwarz with the weight |z|, (∫w_1|a+βz|)² ≤ J_1·∫w_1|z|^{−1}|a+βz|² = J_1(|a|²J_{−1} + β²J_1); the cross term
vanishes by oddness. Now J_{−1}/J_1 = Γ((m−1)/2)Γ((α+1)/2)/(Γ((m+1)/2)Γ((α−1)/2)) = (α−1)/(m−1) = (m−s)/(m−1) ≤ 1,
because s ≥ 1. Hence |a·T + βN| ≤ cJ_1A(|a|²+β²)^{1/2}, with cJ_1 = J_1/J_0 = Γ((m+1)/2)Γ((α−1)/2)/(Γ(m/2)Γ(α/2)) =
ρ_m(s). Taking the supremum over unit (a,β) gives |R^sμ(0,he)| ≤ ρ_m(s)A. On the plane |R^sμ| = |E| ≤ A, and
sup_{supp μ}|R^sμ| = A. ∎

*Remarks.* (a) The proof uses positivity only through Lemma 2.2(a), i.e. |E| ≤ A on all of ℝ^m. The Cauchy–Schwarz step is
exact in the normal direction (a = 0). It needs s ≥ 1 only through J_{−1} ≤ J_1, which is an equality exactly when s = 1.
(b) (2.6.1) says that the tangential part is a Poisson-type average of E, and the normal part is the integral of E against
a constant-sign radial kernel of total mass ρ_m(s). This is the planar mechanism; it has no analogue off a plane.
(c) For s < m−1 the planar class contains the open problem MP(m,s) (heredity, Prop. 2.1). So m−1 ≤ s < m is the full
range in which the planar class can be settled, and there the answer is now exact.
*Checks [numerical].*
* `check_planar_sharp.py` (s = 1, m = 2): for a sum of three Gaussian bumps, (2.6.1) agrees with direct quadrature to 15
  digits. The norm (1/π)∫w_1|a+βz|dz on |a|² + β² = 1 increases monotonically from 1 (tangential) to π/2 (normal).
* `check_extension.py`: (2.6.2) holds to 12 digits at s = 1.25, 1.5, 1.75 (m = 2), at three points each; also
  J_1/J_0 = ρ_2(s) and J_{−1}/J_1 = 2−s.
* The disc LP of §3 stays below ρ_2(s): 1.547, 1.845, 2.304 and 2.984 at s = 1, 1.25, 1.5 and 1.75.

---------------------------------------------------------------------------------------------------------------------------
## 3. Numerical counterexample search (d = 3) [numerical]

**Set-up** (`code_A/ringfield.py`, `code_A/lp_axisym.py`, `code_A/scan_pole.py`). Axisymmetric measures μ = w(t)dA carried by
surfaces of revolution about the z-axis. Their meridian curves are arcs and segments, and w is piecewise constant on arclength
panels. The field of a ring is computed from its closed form through ₂F₁. Near the ring we use the connection formula at k = 1,
plus an explicit series for the cancelling part of the radial component. This was validated against brute-force and 40-digit
quadrature: relative error ≤ 2·10^{−14} away from the ring and ≤ 7·10^{−8} at distance 3·10^{−6}. Panel integrals use 8-point
Gauss–Legendre quadrature far away and 2×24-point graded quadrature (t = t_c ± ℓu^q, q = max(2, 1/(2−s))) near or on the panel.
Further checks: for s = 1 the uniform sphere has normal component −M/2 and tangential component 0 on S² (error 10^{−15}).
For a random positive density on the southern hemisphere the normal component is −M/2 to 10^{−14} (`check_sphere_s1.py`),
as Theorem 4.1(a) predicts.

For a region (union of meridian curves), an off-support point x_0 and a direction e, the LP is
  maximize e·R^sμ(x_0) over w ≥ 0, subject to |R_r|, |R_z| ≤ 1 at all panel edges, midpoints and quarter points of the region.
(e, x_0) runs over 8 directions and a grid of step 0.25 in the meridian half-plane. The constraints are imposed on the whole
region, so smaller regions allow more. The LP optimum is then **re-checked**: sup_{supp}|R| (Euclidean norm) on 7–9 points
per active panel, and sup off the support on a grid of step 0.1, the zero-weight panels and near-surface points. Only this
post-check ratio is reported. A piecewise constant density with ratio ρ is a limit, in every L^p, of continuous densities
supported inside its support, and the field depends continuously on the density in sup norm. Hence each reported ratio is (up
to the post-check discretisation) a lower bound for C*(3,s).

**Results, first pass** (16 panels per unit length; post-check ratios):

| region (axisymmetric) | s = 1 | s = 1.5 |
|---|---|---|
| unit sphere S² | 1.52 | 1.74 |
| lower hemisphere | 1.52 | 1.71 |
| two polar caps (60°) | 1.56 | 1.70 |
| equatorial band (±30°) | 1.29 | 1.38 |
| two coaxial unit discs, distance 0.6 | 1.46 | 1.66 |
| cylinder r = 1, |z| ≤ 1 | 1.25 | 1.47 |
| sphere + equatorial disc | 1.52 | 1.74 |
| two unit spheres, centres ±1.3e_z | 1.40 | 1.47 |
| cone | 1.14 | 1.20 |
| hemisphere + small central disc | 1.52 | 1.71 |
| annulus 0.5 ≤ r ≤ 1.5 + small disc above the hole | 1.48 | 1.46 |
| three concentric spheres (radii 1, 0.5, 0.25) | 1.52 | 1.74 |
| three nested lower hemispheres (radii 1, 0.6, 0.36) | 1.52 | 1.71 |
| five coaxial unit discs (spacing 0.2) | 1.34 | 1.45 |
| truncated double cone (half-angle 45°, r ≤ 1) | 1.06 | 1.13 |
| tower of discs of radius 2^{−k} at height 2^{−k}, k = 0, …, 3 | 1.18 | 1.29 |

The multi-component regions do not help. Nested spheres and hemispheres reproduce, to 10^{−3}, the value of the outermost
component alone, and stacks and towers of discs do worse than one disc.

Refinement to 32 panels per unit length: hemisphere 1.517 → 1.532 (s = 1) and 1.705 → 1.729 (s = 1.5); two caps
1.557 → 1.561 and 1.703 → 1.722. In every case the maximising off-support point is the grid point closest to the support,
just outside a pole or the centre of a disc, at distance 0.1 (see the targeted scans below).

**Targeted scans** (`scan_pole.py`, 48 panels graded quadratically toward the axis; the LP maximises e_z·R at
x_0 = p − h e_z, h from 0.4 down to 0.01; post-check includes axis points down to distance 0.003). The scans saturate as
h → 0 and do not grow:

| support | s = 1 | s = 1.5 |
|---|---|---|
| flat unit disc, p = centre | 1.547 (sup_supp = 1.000) | 2.304 |
| lower unit hemisphere, p = south pole | 1.766 | 2.249 |

The disc optimum puts a singular density at the centre and has its maximum just above the centre (`fit_profile.py`, h = 0.02).
For s = 1 the optimal weights follow w ∝ r^{−1} = r^{s−2} exactly (fitted exponent −1.000 on 3h < r < 0.5). For s = 1.5 and
1.75 the profile is steeper (exponents −0.67 and −0.55 instead of −0.5 and −0.25) because of the edge of the disc. This led
to Theorem 4.5. The profile is the planar s-homogeneous model, with ratio ρ(s) = π/2 = 1.5708 (s = 1), 1.928 (s = 1.25) and
2.622 (s = 1.5). The LP approaches these from below; the disc scan for s = 1.25 gives 1.845. Its graded mesh resolves only
about three decades of scales.

**Spherical caps, s = 1** (`scan_pole.py s capNN N [h [K]]`, cap of half-angle NN° around the south pole of the unit
sphere). The hemisphere value 1.766 > π/2 led to a scan over opening angles at 48 panels:

| half-angle | 30° | 45° | 60° | 75° | 90° | 120° | 150° |
|---|---|---|---|---|---|---|---|
| ratio (48 panels) | 1.741 | 1.793 | 1.814 | 1.803 | 1.766 | 1.757 | 1.749 |

For every cap the LP returns the same density for all h; it puts most of its mass near the pole, and the maximum sits on
the axis just below the pole. At fixed N the comparison between caps is confounded by resolution near the pole, because the
panels are graded over the whole arc. Refining the 60° cap gives 1.8137, 1.8358, 1.8417 and 1.8438 at N = 48, 96, 144
and 192: increasing, with differences 0.022, 0.006, 0.002. This is the mechanism of Theorem 4.7: a concentrated planar
profile at the pole on top of a curved background, with limit (1+π²/4)^{1/2} = 1.8621 on the full sphere. The LP uses the
square |R_r|, |R_z| ≤ 1 as its constraint, which penalises the full sphere: there the optimiser uses the corners
(sup_supp = √2), and the post-check ratio is only 1.795 (N = 192) and 1.798 (N = 288). With a regular 16-gon constraint
(K = 8) and test points down to distance 10^{−5}, the true support maximum is sec(π/16) = 1.0196 times the LP
bound. The ratios are then: full sphere 1.8343, 1.8349, 1.8360 at N = 192, 288, 384, with the off-support maximum on the
axis 0.0095–0.011 below the pole, inside the test grid; 60° cap 1.8355 at N = 192. All of these are below 1.8621. The
shortfall (1.4%) is the same as for the disc LP against π/2 (1.547 vs 1.5708): the graded mesh resolves only a few decades
of the homogeneous profile.

**Line-like structures** (LP with test points hugging the tube; ratio = LP value at x_0 / refined sup on the support):

| region | s = 1 | s = 1.5 |
|---|---|---|
| thin torus (major radius 1, minor radius 0.05) | 1.30 | 1.42 |
| two coaxial thin tori (minor radius 0.04, distance 0.3) | 1.45 | 1.31 |
| thin straight tube surface (radius 0.05, length 2) | 1.09 | 1.08 |

These are consistent with Prop. 4.4: line-like structures are not where the ratio is large.

**Homogeneous double cones** (`cone_model.py`): density |x|^{s−2} on the double cone of half-angle φ, which is exactly
scale-invariant, with the log-scale integrals converging absolutely. φ = 90° is the plane and reproduces ρ(s) to 4 digits.

| φ | 90° | 88° | 85° | 75° | 60° | 45° | 30° | 15° |
|---|---|---|---|---|---|---|---|---|
| s = 1 | 1.571 | 1.554 | — | 1.425 (80°), 1.269 (70°) | 1.136 | 1.146 | 1.325 | — |
| s = 1.25 | 1.928 | — | 1.760 | 1.386 (70°) | — | 1.208 | — | — |
| s = 1.5 | 2.622 | 2.324 | 2.069 | 1.665 | 1.325 | 1.299 | 1.413 | 1.366 |
| s = 1.9 | 10.68 | 2.370 | — | 2.059 (80°) | 1.747 | — | — | — |

At s = 1 and 1.25 the plane again reproduces ρ_2(s) (π/2 and 1.928) and is the maximiser. So the s = 1 cap values above
π/2 do not come from a scale-invariant shape. They come from a concentrated planar profile at the pole sitting on a
background that is curved at the cap scale (Theorem 4.7). Among homogeneous cones the plane is a sharp maximum. Bending the sheet by 2° switches on a normal component on the support of size ≍ c′(s), which
drops the s = 1.9 ratio from 10.7 to 2.4. So the large ratios of Theorem 4.5 need exact flatness, and no cone is
reflectionless: the radial component on the cone never vanishes.

**The homogeneous construction, directly** (`homog_planar.py`). For f = |x′|^{s−2}g(log|x′|) on a plane, with g a trapezoid
(plateau |v| ≤ 1, linear ramps of length W), we compute sup_{supp}|R| and the normal field at height 1 above the centre by
1D quadrature of the exact ring kernel. The constants c(s), c′(s) of Theorem 4.5, computed numerically from the
absolutely convergent log-scale convolution, agree with the closed forms to 8 digits at s = 1, 1.25, 1.5, 1.75, 1.9. Ratios
for the compactly supported construction:

| W | 3 | 6 | 12 | 24 | limit ρ(s) |
|---|---|---|---|---|---|
| s = 1.5 | 1.876 | 2.193 | 2.396 | 2.505 | 2.622 |
| s = 1.9 | 2.638 | 4.237 | 6.147 | 7.836 | 10.677 |

The error is O(1/W), as the proof of Theorem 4.5 predicts (sup_{supp}|F| − c(s) ≈ 5/W for s = 1.9).

A reference value that can be checked by hand: for the uniform sphere and s = 1, the radial field at radius ρ > 1 is
(M/2)·g(ρ) with g(ρ) = 1/ρ + ((ρ²−1)/(2ρ²))·log((ρ+1)/(ρ−1)), while |R| = M/2 on S². Here max g = g(1.20…) = 1.1997. By the
thickening argument of Prop. 2.1 this gives C*(3,1) ≥ 1.1997 [proved, modulo this one-variable maximisation]. g is the
elementary integral ∫_{−1}^{1}(ρ−t)(1+ρ²−2ρt)^{−1}dt.

---------------------------------------------------------------------------------------------------------------------------
## 4. Further special classes and structural facts

**Theorem 4.1 (measures on a round sphere, s = 1) [proved].** Let f ∈ C(S²), f ≥ 0, f ≢ 0, μ := f dσ on the unit sphere
S² ⊂ ℝ³, M := μ(S²), A := sup_{supp μ}|R^1μ|. Then
(a) R^1μ(x)·x = −M/2 for every x ∈ S²;
(b) sup_{S²}|R^1μ| = A, and A ≥ M/2;
(c) θ_μ ≤ 4A;
(d) sup_{ℝ³}|R^1μ| ≤ (1 + 4C_1(3,1))A, where C_1(3,1) = 530 (Prop. 1.2).
The same holds, by scaling and translation, for every round sphere. Consequently (thickening as in Prop. 2.1) thin
spherical shells with a fixed continuous angular profile are not counterexamples for s = 1.

*Proof.* (a) For x, y ∈ S², (y−x)·x = x·y − 1 = −|y−x|²/2, so K_1(y−x)·x = −1/2. Integrate; the integral converges
absolutely because ∫_{S²}|y−x|^{−1}dσ(y) = 4π min(1,1/|x|) (Newton).
(b) Put U(x) := −∫log|x−y|dμ(y). Since ∇_x(−log|x−y|) = K_1(y−x) and |x−y|^{−1} is uniformly integrable for σ
(∫_{B(x,δ)}|x−y|^{−1}dσ(y) ≤ 8πδ, from σ(B(x,t)) ≤ 4πt²), U ∈ C¹(ℝ³) with ∇U = R^1μ, which is continuous. The tangential part
T(x) := R^1μ(x) − (R^1μ(x)·x)x of the field on S² is the surface gradient ∇_{S²}u of u := U|_{S²}. For y ∈ S² the function
x ↦ −log|x−y| = −½log 2 − ½log(1−x·y) is zonal; with t = x·y and g(t) = −½log(1−t),
Δ_{S²}g(x·y) = (1−t²)g″(t) − 2tg′(t) = (1+t)/(2(1−t)) − t/(1−t) = ½  (x ≠ y).
Hence u is real-analytic on W := S²∖supp μ with Δ_{S²}u = M/2 there. Bochner's formula on the unit sphere (Ric = g),
½Δ|∇u|² = |∇²u|² + ⟨∇u,∇Δu⟩ + |∇u|², shows that |T|² = |∇u|² is subharmonic on W. Every component W_i of W is a proper open
subset of the connected S², so ∅ ≠ ∂W_i ⊂ supp μ, and |T|² is continuous on W̄_i. By the maximum principle
sup_{W_i}|T| ≤ max_{∂W_i}|T|. Thus sup_{S²}|T| = sup_{supp μ}|T|, and since |R^1μ|² = |T|² + M²/4 on S² by (a), (b) follows.
(c) Gauss law on caps. For p ∈ S² and 0 < ρ < 2 let C := S² ∩ B(p,ρ). By Archimedes σ(C) = πρ², and ∂C is a circle of
length 2πρ(1−ρ²/4)^{1/2} ≤ 2πρ. Let n be the outer unit conormal of ∂C in S². For y ∈ S²∖∂C put g_y(x) := −log|x−y|, so that
∇_{S²}g_y = −½cot(γ/2)∂_γ, where γ is the geodesic distance to y. Its flux through the geodesic circle of radius ε around y is
−2π cos²(ε/2) → −2π. The divergence theorem on C∖B̄_ε(y) (or on C, if y ∉ C̄), with Δ_{S²}g_y = ½, gives
∫_{∂C}∇g_y·n dℓ = ½σ(C) − 2π·1_C(y). Integrate in dμ(y). Fubini applies since |∇g_y(x)| ≤ |x−y|^{−1} and
∫|x−y|^{−1}dμ(y) ≤ 4π‖f‖_∞, and μ(∂C) = 0. This yields ∫_{∂C}T·n dℓ = (M/2)σ(C) − 2πμ(C), hence by (b)
  μ(C) ≤ Mρ²/4 + ρ sup_{S²}|T| ≤ (ρ²/2 + ρ)A.
Let x ∈ ℝ³ and r > 0. If r ≥ 1, then μ(B(x,r)) ≤ M ≤ 2A ≤ 2rA. If r < 1 and p ∈ B(x,r) ∩ S², then
B(x,r) ∩ S² ⊂ S² ∩ B(p,2r), so μ(B(x,r)) ≤ (2r² + 2r)A ≤ 4rA.
(d) μ ∈ 𝒢_3(1). (G1): Λ_μ ≤ 4π‖f‖_∞. (G2): as in (b). (G3): at z with f(z) > 0, μ(B(z,t)) = πf(z)t²(1+o(1)), so the ratio
tends to 16 < 2·4³, and {f > 0} is dense in supp μ. (G4): see Remark 1.2′. Prop. 1.2 and (c) give
sup|R^1μ| ≤ A + C_1θ_μ ≤ (1+4C_1)A. C_1(3,1) = 2·4 + 2 + 8·64 + 4·2 = 530. Thickening: the field of
μ_δ := ∫g_δ(t)(dilation by t of μ)dt, with g_δ ≥ 0 a continuous probability density on [1, 1+δ], converges uniformly to
R^1μ; argue as in Prop. 2.1. ∎

*Remark 4.1′ (s ∈ (1,2) on S²).* (a) becomes R^sμ(x)·x = −½∫|y−x|^{1−s}dμ(y), no longer constant but bounded by sθ_μ·2^{2−s}
(Lemma 1.1(c) with t = 2). The tangential principle should follow from the ENV argument on S²: for a rotation field X = e×x one
has X·T = c·I_α^{S²}(Xf) with α = 3−s, and the chordal Riesz kernel |x−y|^{α−2} is the Green function of the conformal
fractional Laplacian on S², which has the positive-maximum property (via stereographic projection and
(−Δ)^{α/2}(1+|X|²)^{−(2−α)/2} = c(1+|X|²)^{−(2+α)/2}, c > 0). An in-sphere growth bound as in Lemma 2.2(b) is also needed.
Both are [conditional on these standard facts plus a sphere version of Lemma 2.2(b)]; not written out.

**Lemma 4.2 (two-point diametral bound, robust to constant background fields) [proved].** Let s > 0 and ν a finite positive
measure with compact support, D := diam supp ν > 0, R^sν defined absolutely on supp ν. For every constant vector V ∈ ℝ^d,
  sup_{supp ν}|R^sν + V| ≥ ν(ℝ^d)/(4D^s)   (for V = 0 Lemma 1.5 gives the better ν(ℝ^d)/(2D^s) when s ≥ 1).
*Proof.* Take z_0, z_1 ∈ supp ν with |z_1 − z_0| = D and e := (z_1−z_0)/D. For w ∈ supp ν, |w−z_1| ≤ D gives
(w−z_0)·e ≥ |w−z_0|²/(2D), and symmetrically (z_1−w)·e ≥ |z_1−w|²/(2D). Hence
e·(R^sν(z_0) − R^sν(z_1)) ≥ (2D)^{−1}∫(|w−z_0|^{1−s} + |w−z_1|^{1−s})dν(w) ≥ (2D)^{−1}D^{1−s}ν(ℝ^d). For s ≥ 1 this is
because both distances are ≤ D; for s < 1 because a^{1−s} + b^{1−s} ≥ (a+b)^{1−s} ≥ D^{1−s}. The left side is at most
|R^sν(z_0) + V| + |R^sν(z_1) + V|, so one of the two is ≥ ν(ℝ^d)/(4D^s). ∎

**Proposition 4.3 (isolated clusters are harmless) [proved].** Let 0 < s < d, μ ∈ 𝒢_d(s) with θ_μ ≤ θ, x ∈ ℝ^d, ρ > 0,
Λ ≥ 2. If supp μ ∩ {ρ ≤ |y−x| < Λρ} = ∅, then
  sup_{supp μ}|R^sμ| ≥ 2^{−s−2}μ(B(x,ρ))ρ^{−s} − C_K(s+1)θ/Λ.
In particular, in a counterexample sequence (θ = 1, sup_{supp}|R^sμ_n| → 0) a ball with μ_n(B(x,ρ)) ≥ cρ^s can be separated
from the rest of the support by an empty annulus of ratio at most Λ_0 = 2^{s+3}C_K(s+1)/c, once
sup_{supp}|R^sμ_n| ≤ 2^{−s−3}c. In short, counterexamples must be "connected across scales".
*Proof.* Put μ_in := μ|_{B(x,ρ)} and μ_far := μ − μ_in, which is carried by {|y−x| ≥ Λρ}. For z ∈ B(x,ρ) and
|y−x| ≥ Λρ ≥ 2|z−x|, Lemma 1.1(a),(b) give |R^sμ_far(z) − R^sμ_far(x)| ≤ C_Kρ(s+1)θ/(Λρ). Apply Lemma 4.2 to ν = μ_in
(diam ≤ 2ρ) with V := R^sμ_far(x), at the two diametral points z_0, z_1 ∈ supp μ_in ⊂ supp μ ∩ B̄(x,ρ). The points of
∂B(x,ρ) are harmless: there the same Lemma 1.1 bound holds. ∎

**Proposition 4.4 (straight tubes, s = 1; model computation) [proved for the infinite product].** Let ν be a finite positive
measure on ℝ² with compact support and λ := H^1|_ℝ ⊗ ν on ℝ × ℝ² = ℝ³. Integrating along the line in principal value,
R^1λ(t,z) = (0, π F(z)) with F(z) := ∫(w−z)|w−z|^{−1}dν(w) (the s′ = 0 field in ℝ²). Then sup_{ℝ³}|R^1λ| = πν(ℝ²) (F → ν(ℝ²)
in norm at ∞, and |F| ≤ ν(ℝ²)), while sup_{supp λ}|R^1λ| ≥ πν(ℝ²)/4 by Lemma 4.2 with s = 0. (The proof of Lemma 4.2 works
verbatim for s = 0, using |w−z_0| + |w−z_1| ≥ D.) So straight tubes and bundles of parallel lines, with any transversal
profile, have ratio ≤ 4. The line measure H^1|_ℝ itself is reflectionless (R^1 = 0 on the line, = π·unit vector off it), but
it cannot be approximated by straight tubes with small field on the support.

**Theorem 4.5 (explicit lower bounds; the constant degenerates as s ↑ m for every integer m ≤ d−1) [proved].** Let
d ≥ 2 and 1 ≤ m ≤ d−1. Put ρ_m(s) := Γ((m−s)/2)Γ((m+1)/2) / (Γ(m/2)Γ((m+1−s)/2)).
(a) For m ≥ 2 and 1 < s < m: C*(d,s) ≥ ρ_m(s).
(b) For s = 1 and m = 2 (so d ≥ 3): C*(d,1) ≥ ρ_2(1) = π/2.
(c) For m = 1 and 0 < s < 1 (any d ≥ 2): C*(d,s) ≥ ρ_1(s) = Γ(s/2)tan(πs/2)/(√πΓ((s+1)/2)) ~ 2/(π(1−s)).
For m = 2, ρ_2(s) = (√π/2)Γ(1−s/2)/Γ((3−s)/2). In ℝ³ this gives C*(3,s) ≥ 1.571, 1.928, 2.622, 4.654, 10.68 at
s = 1, 1.25, 1.5, 1.75, 1.9, and C*(3,s) ≥ (1+o(1))/(2−s) as s → 2⁻. In general (m = d−1)
C*(d,s) ≥ ρ_{d−1}(s) ~ 2Γ(d/2)/(√π Γ((d−1)/2)(d−1−s)) → ∞ as s ↑ d−1, although C*(d,s) = 1 for d−1 ≤ s < d (Lemma 2.2(a)
with m = d; [EN18, §1], [ENV]). So no maximum principle with a constant uniform in s near d−1 exists. Any proof for s < d−1
must lose a factor ≳ (d−1−s)^{−1}; in particular the ENV mechanism, which gives constant 1 for s ∈ [d−1,d), cannot be
continued below d−1 with bounded constants. For d ≥ 4 the same blow-up happens as s ↑ m at the interior integers
m = 2, …, d−2 of the range [1, d−1). By (c), the non-explicit constant of [EN18, Thm 2.3] (0 < s < 1) also blows up as
s ↑ 1, in every dimension. By Theorem 2.6 the lower bound (a)/(b) is attained: for m−1 ≤ s < m the best constant
for measures on an m-plane equals ρ_m(s) exactly (at s = m−1, ρ_m(m−1) = c_N(m−1)). Theorem 4.7 improves (a), (b) and
(c) to (1+ρ_m(s)²)^{1/2} by laying the same profiles on a round m-sphere carrying a uniform background.

*Proof.* Work on ℝ^m × {0} ⊂ ℝ^d. For g ∈ C_c(ℝ) with 0 ≤ g ≤ 1 and Lipschitz constant L_g put
f_g(x′) := |x′|^{s−m}g(log|x′|). This is continuous, ≥ 0, supported in an annulus; let μ_g := f_g dx′ ⊗ δ_0.
*In-plane field.* By symmetry R^sμ_g(x′,0) = (−F_g(|x′|)x̂′, 0). Here F_g(r) = ∫_0^∞k(r,t)t^{s−1}g(log t)dt, and k(r,t) is
(−1)× the radial component at |x′| = r of the field of the sphere {|y′| = t} ⊂ ℝ^m carrying mass σ_{m−1}. Homogeneity gives
k(r,t) = r^{−s}k(1,t/r), so with t = re^u,
  F_g(r) = ∫_ℝ κ(u)g(log r + u)du,  κ(u) := e^{su}k(1,e^u).
κ satisfies |κ(u)| ≤ σ_{m−1}2^s e^{su} for u ≤ −log 2 (a sphere of radius t ≤ 1/2 is at distance ≥ 1/2), and
|κ(u)| ≤ σ_{m−1}C_K e^{−u} for u ≥ log 2. For the latter: the field of a centred sphere vanishes at 0, and Lemma 1.1(a)
bounds its variation over B(0,1) by C_K t^{−s−1} per unit mass. Near u = 0 the singularity is |1−e^u|^{m−1−s} (or
logarithmic when s = m−1), which is integrable because s < m. Hence κ ∈ L¹ and m_1 := ∫|u||κ(u)|du < ∞. Put c_m(s) := ∫κ.
Then |F_g(r) − c_m(s)g(log r)| ≤ ∫|κ(u)||g(log r+u) − g(log r)|du ≤ L_g m_1, so
  sup_{supp μ_g}|R^sμ_g| ≤ |c_m(s)| + L_g m_1.
*Normal field.* At x = (0,e), e a unit normal vector, symmetry kills the in-plane part and
|R^sμ_g(x)| = ∫(|y′|²+1)^{−(s+1)/2}f_g dy′ = ∫_ℝ λ(u)g(u)du with λ(u) := σ_{m−1}e^{su}(e^{2u}+1)^{−(s+1)/2} > 0 and
∫λ = σ_{m−1}·½B(s/2,1/2) =: c′_m(s).
*Choice of g.* Take g_n(v) := min{1, max{0, (2n − |v|)/n}}: L_{g_n} = 1/n, g_n = 1 on [−n,n], so ∫λg_n → c′_m(s). Thus
sup_{ℝ^d}|R^sμ_{g_n}| / sup_{supp}|R^sμ_{g_n}| ≥ ∫λg_n/(|c_m(s)| + m_1/n) → c′_m(s)/|c_m(s)|.
*Thickening.* The proof of Prop. 2.1 gives ‖R^sμ_δ − R^sμ_f‖_∞ ≤ ω(δ) on all of ℝ^d, not only on the plane. Hence
C*(d,s) ≥ sup_{ℝ^d}|R^sμ_f|/sup_{supp μ_f}|R^sμ_f| for every planar f ∈ C_c(ℝ^m), and C*(d,s) ≥ c′_m(s)/|c_m(s)|.
*The constants.* For s = 1, m = 2, Gauss's law (proof of Lemma 2.2(b)) gives F_g(r) = ν(B(0,r))/r, which is ≡ 2π for
g ≡ 1, so c_2(1) = 2π. Also c′_2(1) = πB(1/2,1/2) = π², whence (b). For 1 < s < m, c_m(s) = lim_{ε↓0}∫κ(u)e^{−εu}du by
dominated convergence; κ decays exponentially at both ends. The ε-integral is the radial field at |x′| = 1 of the density
|y′|^{−β}, β = m−s+ε, and this field converges absolutely for β ∈ (m−s, m). For β ∈ (m−s+1, m) the potential
P_β(x′) := ∫|x′−y′|^{1−s}|y′|^{−β}dy′ also converges absolutely. Here the Riesz composition formula applies (Landkof,
*Foundations of modern potential theory*, (1.1.3); hypotheses: kernels |·|^{a−m}, |·|^{b−m} with a, b > 0, a+b < m;
here a = m−s+1, b = m−β). It gives P_β = γ(β)|x′|^{m−s+1−β} with
γ(β) = π^{m/2}Γ((m−s+1)/2)Γ((m−β)/2)Γ((β−m+s−1)/2)/(Γ((s−1)/2)Γ(β/2)Γ((2m−s+1−β)/2)).
So the field (s−1)^{−1}∇P_β equals γ(β)(m−s+1−β)(s−1)^{−1}|x′|^{−s−β+m}·x̂′. Both sides are analytic in β on the strip of
absolute convergence of the field. On the right, the pole of Γ((β−m+s−1)/2) at β = m−s+1 is cancelled by the factor
m−s+1−β, since (m−s+1−β)Γ((β−m+s−1)/2) = −2Γ((β−m+s+1)/2). So the identity persists down to β ↓ m−s. Letting ε ↓ 0 (all
Gamma factors stay finite; Γ(−1/2) = −2√π) gives
  c_m(s) = π^{(m+1)/2}Γ((m−s+1)/2)Γ(s/2) / (Γ((s+1)/2)Γ((m−s)/2)Γ((m+1)/2)),
and with c′_m(s) = π^{(m+1)/2}Γ(s/2)/(Γ(m/2)Γ((s+1)/2)) the ratio is ρ_m(s). Asymptotics: Γ((m−s)/2) ~ 2/(m−s).
*Case (c), m = 1.* The steps above (κ bounds with σ_0 = 2, the normal field, the choice of g, thickening) apply verbatim;
the "sphere" of radius t is {±t}, and the singularity of κ at u = 0 is |1−e^u|^{−s}. Only the constant needs another
route, because the composition formula needs a = 2−s < m = 1. For β ∈ (1−s, 1) the outward field at x = 1 of |y|^{−β} on ℝ
is the absolutely convergent integral
  I(β) = ∫_1^∞(y−1)^{−s}y^{−β}dy − ∫_0^1(1−y)^{−s}y^{−β}dy − ∫_0^∞(1+y)^{−s}y^{−β}dy
       = B(s+β−1, 1−s) − B(1−β, 1−s) − B(1−β, s+β−1)
(substitute y = 1/v in the first integral). With ε := s+β−1 ↓ 0, B(ε,1−s) − B(s−ε,ε) = Γ(ε)[Γ(1−s)/Γ(1−s+ε) − Γ(s−ε)/Γ(s)]
→ ψ(s) − ψ(1−s) = −π cot(πs), and B(s−ε,1−s) → π/sin(πs). Hence c_1(s) = −lim I = π(1+cos πs)/sin πs = π cot(πs/2).
Also c′_1(s) = σ_0·½B(s/2,1/2) = √πΓ(s/2)/Γ((s+1)/2), and the ratio is ρ_1(s). By the reflection formula this equals the
general expression ρ_m(s) at m = 1. ∎

*Checks [numerical].* For m = 2 the closed form of c_2(s) matches the numerical value of ∫κ to 8 digits at five values of s
(§3). The compactly supported construction reaches 2.505 (s = 1.5) and 7.84 (s = 1.9) at W = 24 (§3). The LP of §3 found
this profile independently: exactly for s = 1, and an edge-corrected version for s > 1. Among homogeneous double cones the
plane is the sharp maximiser (§3).

*Check of (c) [numerical]* (`check_line_d2.py`, desingularised 30-digit quadrature): c_1(s) = π cot(πs/2) and
ρ_1(s) = 1.6693, 2.9631, 6.7970, 64.102 at s = 0.5, 0.75, 0.9, 0.99, to 12 digits.

*Remark 4.6 (integer dimensions are where the constant degenerates).* At s = m the m-plane carries the reflectionless
measure H^m (field 0 on the plane in principal value). For s < m the homogeneous models r^{s−m}g(log r) approximate it with
continuous fields and ratio ρ_m(s) → ∞. At s = m the field jumps across the plane, so thickened sheets see the off-plane
value on their support: tubes have ratio ≤ 4 for s = m = 1 (Prop. 4.4), and C*(d,d−1) = 1. So the bounds of Theorem 4.5 are
compatible with C*(d,m) < ∞. They say nothing about the open case s = 1 itself (the line blow-up ends at s = 1⁻), but they
show that C*(d,·) cannot be bounded on any interval (m−δ, m) with m ≤ d−1 an integer.

**Theorem 4.7 (curvature boost; flat sheets are not extremal) [proved].** Let d ≥ 2, 1 ≤ m ≤ d−1, and let (m,s) be as in
Theorem 4.5(a), (b) or (c). Then
  C*(d,s) ≥ (1 + ρ_m(s)²)^{1/2}.
In ℝ³ this gives C*(3,s) ≥ 1.8621, 2.1718, 2.8063, 4.7606, 10.724 at s = 1, 1.25, 1.5, 1.75, 1.9. At s = 1 the bound is
(1+π²/4)^{1/2} > π/2. For m = 1 it gives C*(d,s) ≥ 1.9459, 3.1273, 6.8702 at s = 0.5, 0.75, 0.9. For m−1 ≤ s < m,
Theorem 2.6 shows that no measure on an m-plane exceeds ρ_m(s) < (1+ρ_m(s)²)^{1/2}. So near-extremal measures cannot be
flat.
Mechanism: on a round sphere the uniform measure has a field that is normal to the sphere at every point of the sphere. A
concentrated planar profile laid on the sphere has a field that is tangential on the sheet but normal just off it. On the
support the two fields add in quadrature, while just off the sheet they add linearly.

*Proof.* Notation of the proof of Theorem 4.5: f_n := f_{g_n} (continuous, radial, supported in the annulus
e^{−2n} ≤ |x′| ≤ e^{2n} of ℝ^m), E_n := R_m f_n, c := c_m(s) > 0, c′ := c′_m(s). That proof gives
|F_g(r) − c g(log r)| ≤ L_g m_1 for every r > 0, not only on the support. With 0 ≤ g_n ≤ 1 this yields
|E_n| ≤ a_n := c + m_1/n on all of ℝ^m. It also gives N_n := ∫(|y′|²+1)^{−(s+1)/2}f_n(y′)dy′ = ∫λg_n → c′.
Write ℝ^{m+1} = ℝ^m × ℝ ⊂ ℝ^d, e := e_{m+1}, S := the unit sphere of ℝ^{m+1}, σ its surface measure, p := −e. So e is
the inward unit normal of S at p. For |z| < 1 put Φ(z) := (z, −(1−|z|²)^{1/2}) = p + (z, ψ(z)) with
ψ(z) := 1 − (1−|z|²)^{1/2} = |z|²/(1+(1−|z|²)^{1/2}). Then 0 ≤ ψ(z) ≤ |z|², |∇ψ(z)| = |z|(1−|z|²)^{−1/2} ≤ 2|z| for
|z| ≤ 1/2, and |Φ(z) − p| ≥ |z|.
*Step 0 (bulk).* For q, y ∈ S, (y−q)·q = −|y−q|²/2. Hence R^sσ(q)·q = −B_s with B_s := ½∫_S|y−q|^{1−s}dσ(y) > 0. This
is independent of q, and the integral converges because s < m. Invariance under the orthogonal maps of ℝ^{m+1} fixing q
(for instance reflections in hyperplanes through q), and under the reflection of ℝ^d in ℝ^{m+1}, makes R^sσ(q) parallel
to q. So R^sσ(q) = −B_s q on S. It is normal, of constant length B_s, and R^sσ(p) = B_s e.
*Step 1 (the measures).* Fix n and b ≥ 0. For small ε > 0 let ν_ε := Φ_#(ε^{s−m}f_n(z/ε)dz), a measure on S carried by
S ∩ B(p, 2εe^{2n}) with mass ε^s‖f_n‖_1, and μ_ε := bσ + ν_ε. With y′ = z/ε and K(λv) = λ^{−s}K(v),
  R^sν_ε(x) = ∫K(Φ(εy′) − x)ε^s f_n(y′)dy′.   (4.7.1)
*Step 2 (just off the pole).* Let x_ε := p − εe, a point outside the sphere. Then
Φ(εy′) − x_ε = ε(y′,1) + (0, ψ(εy′)) with |ψ(εy′)| ≤ ε²e^{4n} ≤ ε|(y′,1)|/2 once εe^{4n} ≤ 1/2. Lemma 1.1(a) gives
|K(Φ(εy′) − x_ε) − ε^{−s}K((y′,1))| ≤ C_Kε^{1−s}e^{4n}. In (4.7.1) the ℝ^m-component of ∫K((y′,1))f_n dy′ vanishes
because f_n is radial, so R^sν_ε(x_ε) = N_n e + O(C_Kεe^{4n}‖f_n‖_1). R^sσ is continuous (Step 4), so
R^sμ_ε(x_ε) = (bB_s + N_n)e + o(1) as ε → 0.
*Step 3 (on the support).* Put η := ε^{1/2} and take ε so small that η ≤ 1/4 and 2εe^{2n} ≤ η/2. Let q ∈ S. Every point
of supp μ_ε lies on S.
(i) Suppose |q − p| ≥ η. Then dist(q, supp ν_ε) ≥ η/2, so |R^sν_ε(q)| ≤ ε^s‖f_n‖_1(η/2)^{−s} = 2^sε^{s/2}‖f_n‖_1. Hence
|R^sμ_ε(q)| ≤ bB_s + 2^sε^{s/2}‖f_n‖_1.
(ii) Suppose |q − p| < η. Then q lies in the open lower hemisphere, so q = Φ(εx′) with |εx′| ≤ |q − p| < η. For
y′ ∈ supp f_n, |εy′| ≤ εe^{2n} < η. So the segment [εx′, εy′] lies in B(0,η), and
|ψ(εy′) − ψ(εx′)| ≤ 2η·ε|y′−x′|. Thus Φ(εy′) − Φ(εx′) = ε(y′−x′, 0) + εv with |v| ≤ 2η|y′−x′| ≤ |y′−x′|/2.
Lemma 1.1(a) gives |K(Φ(εy′) − Φ(εx′)) − ε^{−s}K((y′−x′,0))| ≤ 2C_Kηε^{−s}|y′−x′|^{−s}. By (4.7.1),
|R^sν_ε(q) − (E_n(x′),0)| ≤ 2C_KηΛ_n, where Λ_n := sup_w∫|y′−w|^{−s}f_n(y′)dy′ < ∞. Also
bR^sσ(q) = −bB_s q = bB_s e − bB_s(q−p). Since (E_n(x′),0) ⊥ e,
  |R^sμ_ε(q)| ≤ ((bB_s)² + a_n²)^{1/2} + (2C_KΛ_n + bB_s)η.
So sup_{supp μ_ε}|R^sμ_ε| ≤ ((bB_s)² + a_n²)^{1/2} + o(1) as ε → 0.
*Step 4 (regularity, thickening).* A cap S ∩ B(q,r) with q ∈ S is a geodesic ball of radius ≤ πr/2, so
σ(B(w,t)) ≤ ω_m(πt)^m for all w ∈ ℝ^d and t > 0. ν_ε has density ≤ ε^{s−m}‖f_n‖_∞ with respect to σ, because the
Jacobian of Φ is ≥ 1. Hence μ_ε(B(w,t)) ≤ Ct^m and sup_w∫_{B(w,t)}|y−w|^{−s}dμ_ε → 0 as t → 0 (s < m). So R^sμ_ε is
continuous on ℝ^d (split near and far parts, using Lemma 1.1(a),(b) for the far part), and |R^sμ_ε(x)| ≤
μ_ε(ℝ^d)dist(x,S)^{−s} → 0 at ∞. The thickening argument of Prop. 2.1 applies to μ_ε∗η_δ, with η_δ ≥ 0 a continuous
probability density on B̄(0,δ). It uses only the uniform continuity of the field, the identity R^s(μ∗η_δ) = η_δ∗R^sμ
(Fubini, absolute convergence) and supp(μ∗η_δ) ⊂ (supp μ)_δ. It gives
C*(d,s) ≥ sup_{ℝ^d}|R^sμ_ε| / sup_{supp μ_ε}|R^sμ_ε|.
*Step 5 (limits).* Let ε → 0 in Steps 2–4: C*(d,s) ≥ (bB_s + N_n)/((bB_s)² + a_n²)^{1/2} for every n and b ≥ 0. Let
n → ∞ and put β := bB_s ≥ 0: C*(d,s) ≥ (β + c′)/(β² + c²)^{1/2}. By Cauchy–Schwarz, β + c′ = (β,c)·(1,c′/c) ≤
(β²+c²)^{1/2}(1 + c′²/c²)^{1/2}, with equality at β = c²/c′. With c′/c = ρ_m(s) (Theorem 4.5) this gives
C*(d,s) ≥ (1 + ρ_m(s)²)^{1/2}. ∎

*Remarks.* (a) Take s = 1, m = 2. Then B_1 = 2π (Theorem 4.1(a): M/2 with M = 4π), c = 2π and c′ = π², so b = 2/π: the
uniform density 2/π on S² plus a concentrated planar profile at the south pole. The value (1+π²/4)^{1/2} equals the
non-sharp planar constant of Theorem 2.3 at s = 1. On a plane the tangential and normal bounds used there cannot be
attained together (Theorem 2.6); on a sphere they can.
(b) Only two features of S were used: (i) the field of the bulk measure at p is normal to S and has maximal length over
the support; (ii) S is C² near p. Any C² sheet with such a bulk measure gives the same bound. To go beyond
(1+ρ_m(s)²)^{1/2} one needs a different local mechanism, for example a non-flat local profile at singular points of the
support. That is untested, except for the homogeneous double cones of §3, which are bulk-free.
*Check [numerical].* The s = 1 cap LP of §3 finds this mechanism by itself. It puts 74–79% of the mass in the innermost
tenth of the arc, and the maximum sits just below the pole. On a 60° cap its ratio is 1.814, 1.836, 1.842, 1.844 at
N = 48, 96, 144, 192 panels. On the full sphere with a 16-gon constraint it is 1.834, 1.835, 1.836 at N = 192, 288, 384.
Both increase under refinement and stay below 1.8621, with the same 1.4% resolution shortfall as the disc LP against π/2.

---------------------------------------------------------------------------------------------------------------------------
## 5. Where the argument stops; the smallest missing lemma

**5.1 What is reduced [proved].** MP(3,s) ⟺ the density form θ_μ ≤ C sup_{supp μ}|R^sμ| (Cor. 1.4). Heredity (Prop. 2.1)
makes d = 3, s ∈ [1,2) the minimal open case. A counterexample sequence μ_n (θ = 1, A_n := sup_{supp}|R^sμ_n| → 0) must
have the following properties:
* concentration at scales ≪ diam supp μ_n, since μ_n(ℝ³) ≤ 2A_n(diam)^s (Lemma 1.5);
* no dense cluster isolated by an empty annulus of ratio ≥ Λ_0 (Prop. 4.3);
* not planar, at any fixed thickness profile (Thm 2.3);
* for s = 1: not spherical, and not a thin spherical shell (Thm 4.1);
* for s = 1: not a straight tube or parallel bundle in the infinite model (Prop. 4.4);
* not radial [EN18, Prop. 3.1].
Any valid constant satisfies C*(3,s) ≥ (1+ρ_2(s)²)^{1/2} > ρ_2(s) ≍ (2−s)^{−1} (Thms 4.5, 4.7). The numerical search
(§3) found these largest ratios:
* 1.844 for s = 1 (60° cap, 192 panels), above ρ_2(1) = π/2 and below the curved bound 1.862 of Thm 4.7;
* 1.85 for s = 1.25 (disc), below ρ_2 = 1.93;
* 2.31 for s = 1.5 (disc), below ρ_2 = 2.62;
* 2.98 for s = 1.75 (disc), below ρ_2 = 4.65.
The values of ρ_2 are approached only as slowly as the mesh resolves more decades of scales. None of the ratios grows under
refinement or as the test point approaches the support.

**Proposition 5.1 (Menger identity, s = 1) [proved].** Let d ≥ 2 and μ ∈ 𝒢_d(1), e.g. μ ∈ 𝒜_d. Then
  ∫|R^1μ|²dμ = c²(μ)/6,  c²(μ) := ∭c(x,y,z)²dμ(x)dμ(y)dμ(z),
where c(x,y,z) is the inverse circumradius (0 for collinear triples). Hence c²(μ) ≤ 6A²μ(ℝ^d) with A = sup_{supp μ}|R^1μ|,
and every counterexample sequence for s = 1 has c²(μ_n) = o(μ_n(ℝ^d)) while θ_{μ_n} = 1.
*Proof.* Absolute convergence: ∭|K_1(y−x)||K_1(z−x)|dμ³ = ∫(∫|y−x|^{−1}dμ(y))²dμ(x) ≤ Λ_μ²μ(ℝ^d) by (G1); μ has no atoms,
so coincidences are μ³-null. Hence ∫|R^1μ|²dμ = ∭K_1(y−x)·K_1(z−x)dμ³ and we may symmetrize over the 6 permutations of
(x,y,z). Take a triangle with sides a = |y−z|, b = |x−z|, c₀ = |x−y|, angles α, β, γ at x, y, z, and circumradius R. Then
K_1(y−x)·K_1(z−x) + K_1(x−y)·K_1(z−y) + K_1(x−z)·K_1(y−z) = (a cos α + b cos β + c₀ cos γ)/(abc₀).
Since a cos α + b cos β + c₀ cos γ = R(sin 2α + sin 2β + sin 2γ) = 4R sin α sin β sin γ and abc₀ = 8R³ sin α sin β sin γ,
this equals 1/(2R²) = c²/2; for collinear triples it is 0. So the 6-term sum is c², and the identity follows. ∎

This is the untruncated Melnikov–Verdera identity. No error term appears because all integrals converge absolutely in 𝒢_d(1).

**5.2 Conditional reductions.**
* (C_s) *compactness*: weak limits of translated and dilated counterexample sequences, normalised by
  μ_n(B̄(0,1)) ≥ 1/2, are nonzero s-reflectionless measures ν with θ_ν ≤ 1, in the weak sense of [JN14] (P091). [EN18, Thm 2.3]
  carries this out for s < 1. Per NOTE §3 item 3, its ingredients other than Prat–Tolsa do not use s < 1. Not re-verified
  here: **[conditional]**.
* Non-integer s ∈ (1,2): MP(3,s) ⟸ (C_s) + (F_s), where (F_s) := "every s-reflectionless ν in ℝ³ with θ_ν < ∞ is 0"
  (= N052(a), open) **[conditional on (C_s), (F_s)]**. Thm 4.5 shows that such a contradiction argument cannot yield
  constants bounded as s → 2⁻; this is consistent, since it is non-quantitative.
* s = 1: (F_1) is false (lines). With (C_1) and (Fl_1) := "every 1-reflectionless ν in ℝ³ with θ_ν < ∞ is λH^1|_L for a
  line L" (reported for s = 1, Tolsa ICM 2026 Q4.10; hypotheses not re-verified), blow-ups of a counterexample at its dense
  balls are lines λH^1|_L with λ ∈ [1/4, 1/2]. Lines are scale-invariant, so the normalisations available give no
  contradiction (checked: choosing the minimal scale at which μ(B(x,r)) ≥ r/2 still allows the limit (1/4)H^1|_L).

**5.3 The smallest missing lemma.**

* **(ML_s), non-integer s ∈ (1,2):** (F_s) itself (N052(a) in ℝ³), together with the verification of (C_s). Nothing smaller
  was isolated. The special classes of §§2, 4 are the cases in which the missing positive-maximum mechanism can be replaced:
  in-plane ENV, Gauss law, Bochner on S².
* **(ML_1), s = 1, instability of the line:** there is ε_0 > 0 such that no μ ∈ 𝒜_3 with θ_μ ≤ 1 satisfies both
  (i) |R^1μ| ≤ ε_0 on supp μ and (ii) |∫φdμ − λ∫_Lφ dH^1| ≤ ε_0 for all 1-Lipschitz φ supported in B(0,1/ε_0), for some
  line L ∋ 0 and λ ∈ [1/8, 1/2].
  MP(3,1) ⟹ (ML_1) [proved: testing (ii) with the tent φ = (1−|x|)_+ gives μ(B(0,1)) ≥ λ − ε_0, so θ_μ ≥ 1/10 for
  ε_0 ≤ 1/40, and Cor. 1.4(b) gives sup_{supp}|R^1μ| ≥ (10c_2C*)^{−1} > ε_0 for small ε_0]. (ML_1) ⟹ MP(3,1) [conditional on
  (C_1) and (Fl_1): a blow-up limit at a ball with μ_n(B) ≥ r/2 is λH^1|_L with λ ∈ [1/4,1/2]; after translating by ≤ 1 and
  dilating by 2, condition (ii) holds for large n while (i) holds since A_n → 0]. So, modulo the reflectionless theory, MP(3,1) is exactly the statement that the line is not a limit of
  continuous-density measures with vanishing field on their support.
  *Why (ML_1) is plausible (heuristic, not proved).* Near the line, μ must pass from linear density λ ≍ 1 at scale 1 to
  bounded 3-dimensional density at small scales. A single straight tube costs |R| ≥ πλ_{tube}/4 on the support (Prop. 4.4),
  so at the tube scale the linear density must be ≲ ε_0. Spreading into a strip costs ≍ πλ at the strip edge (Gauss law,
  Thm 2.3). Splitting into parallel or branching sub-lines costs ≍ λ on the outer sub-line (Lemma 4.2 with s′ = 0).
  Wiggling through J scales at angle η lengthens the curve by e^{O(Jη²)}, but costs Menger curvature ≍ Jη²μ(B), which by
  Prop. 5.1 must be ≲ ε_0²μ(ℝ³).
  *What a proof would need.* (a) A localized Prop. 5.1:
    ∫_B|R^1μ|²dμ ≥ c²(μ|_B)/6 − Cθ²μ(ΛB).
  The constant part of the far field drops out exactly, since ∫R^1(μ|_B)dμ|_B = 0 by antisymmetry, but the O(θ log Λ)
  mid-range field does not; this is where it stops. (b) A Jones-type lower bound c²(μ|_B) ≳ μ(B)log(λ_top/λ_bottom) for
  measures that are flat at all scales, without AD-regularity. Neither is available.

**5.4 Status of the question.** Not refuted. No counterexample exists in any of the classes searched or proved (planar,
spherical for s = 1, radial, axisymmetric surfaces numerically). The answer to "is there C(d,s)" remains open for
d = 3, s ∈ [1,2). New negative information (Thm 4.5): C(d,s) must be ≥ ρ_{d−1}(s) → ∞ as s ↑ d−1, so the ENV-type
constant-1 principle has no bounded-constant continuation below codimension 1. More generally C(d,s) ≥ ρ_m(s) → ∞ as s ↑ m
for every integer m ≤ d−1. On the planar class ρ_m(s) is attained exactly (Thm 2.6). Laying the same s-homogeneous planar
profile on a round sphere with a uniform background beats every planar measure, and gives C(d,s) ≥ (1+ρ_m(s)²)^{1/2}
(Thm 4.7). Homogeneous bending at the concentration point (cones) destroys the effect (§3). For use in ENV/NToV schemes,
the usable substitutes proved here are:
* (V3) with explicit constants (Prop. 1.2);
* the class results (Thms 2.3, 2.6, 4.1). The sharp planar constant ρ_m(s) is the benchmark that any general constant must
  meet.

*Heuristic conjecture (not proved).* C*(3,s)·(2−s) → 1 as s ↑ 2: near codimension 1 the s-homogeneous planar profile,
flat or laid on a curved background, is extremal. The evidence is Theorems 2.6, 4.5 and 4.7: the lower bounds ρ_2(s) and
(1+ρ_2(s)²)^{1/2} are both ~ 1/(2−s), and the planar class gives exactly ρ_2(s). Further evidence is the cone family, where
bending lowers the ratio sharply, and the LP search, with no ratio above ρ_2(s) for s > 1. The flat sheet itself is not
extremal for any s: Theorem 4.7 gives (1+ρ_2(s)²)^{1/2} > ρ_2(s) [proved], and at s = 1 the cap LP finds 1.844 > π/2
[numerical].
