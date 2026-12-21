Curated by Paata Ivanisvili

# N225, eleventh pass, rank 3: component-count variance of order R^{2d−α} for long-range white-noise fields (Theorem S)

Constructor A, folder `targets/longrange-variance-order/`. Version 1.

**STATUS: PROVED** (constructor's claim; hostile audit and blind reconstruction pending). Theorem S (a)–(c) and the example
are proved in every dimension d ≥ 2, under a corrected form (LF) of the plan's low-frequency hypothesis (§1.2). The plan's
literal (LF) is false for the example (proved for d = 3, β = 2 in Remark 1.3): at x = 0 it forces K∗ψ_T(0) = λσ_T²
exactly, with λ independent of T. The corrected (LF) replaces λ by m_T(0) := K∗ψ_T(0)/σ_T² and only asks for flatness
of K∗ψ_T/σ_T² on the cube in sup norm.
It holds for every regularly varying kernel, isotropic or not, including the example q = (1+|x|²)^{−β/2} with
d/2 < β < d/2 + 1.

Summary (§ numbers refer to this file).

1. §2, Deliverable 1. The Cameron–Martin space of F = q∗W is H = {q∗φ : φ ∈ L²(ℝ^d)}, with
   ‖h‖²_H = (2π)^{−d}∫_{q̂≠0}|ĥ|²/|q̂|². Equivalently, H = q∗G with G = {φ ∈ L² : φ̂ = 0 a.e. on {q̂ = 0}}.
   The Cameron–Martin formula holds on C²(Ū). Consequence (a Hammersley–Chapman–Robbins inequality): for every Borel
   Φ ≥ 0 on C²(Ū), |EΦ(F + q∗φ) − EΦ(F)| ≤ √Var Φ(F)·√(e^{‖φ‖²} − 1). With φ = s(q̃∗ψ_T)/σ_T², this is the plan's
   bound |EΦ(F + s m_T) − EΦ(F)| ≤ √Var Φ(F)·√(e^{s²/σ_T²} − 1). No smoothness of Φ is needed.
2. §3, Deliverable 2. Path sensitivity bound. For deterministic u_0, u_1 ∈ C³ with C²-norms on the cube at most M (the
   brief says C¹; C³ is what the Morse-theoretic inputs need, see Remark 3.5(3)):
   E|N_⋆(Λ; F+u_1) − N_⋆(Λ; F+u_0)| ≤ C(1+|ℓ|+M)^d (R+2)^d sup_Λ|u_1 − u_0|. Every change of N_⋆ along
   θ ↦ F + u_0 + θ(u_1 − u_0) is counted, in the bulk and on every boundary stratum. The proof uses [WN] Corollary 6.3,
   [WN] Lemma 5.4, [BMM25] Lemma 12, and the Kac–Rice computation of [WN] Lemma 7.2. Every hypothesis is checked under
   (H′) through [LR] Lemma 4.1′.
3. §4, Deliverable 3. For both counts, ν_⋆ = sup_R R^{−d}E N_⋆(R,ℓ) is finite, locally Lipschitz, and positive at
   every level ([LR] Lemma 8.1′). It satisfies ν_⋆(ℓ) ≤ C(1+|ℓ|)^d e^{−ℓ²/(2Λ_0)}. The uniform sandwich
   R^dν_⋆(ℓ) − C(1+|ℓ|)^{d−1}R^{d−1} ≤ E N_⋆(R,ℓ) ≤ R^dν_⋆(ℓ) holds for every ℓ ∈ ℝ and every R ≥ 1.
4. §5, Theorem S(a), in every d ≥ 2. Under (LF): Var N_⋆(R,ℓ) ≥ cR^{2d−α}L(R) for R ≥ R_0, at every level ℓ where one
   one-sided Dini derivative of ν_⋆ is strictly sign-definite (D⁺ < 0, D₊ > 0, D⁻ < 0, or D₋ > 0).
5. §6, Theorem S(b). For every a ∈ ℝ, the levels ℓ > a with ν_⋆′(ℓ) < 0 form a set of positive Lebesgue measure; so do
   the levels ℓ < a with ν_⋆′(ℓ) > 0. In particular {ℓ : D⁺ν_⋆(ℓ) < 0} is uncountable. This also follows from
   continuity, positivity and decay via the Dini–Zygmund monotonicity lemma [Saks37, Ch. VI §7, pp. 203–204], which is
   stated and proved in §6.
6. §7. (RV) implies (LF), where (RV) means K(x) = |x|^{−α}L(|x|)(Θ(x/|x|) + o(1)), α ∈ (0, min(2,d)), Θ > 0
   continuous; no isotropy is needed. For the example, K(x)|x|^{2β−d} increases to c_{d,β} ∈ (0,∞) as |x| → ∞, so (RV)
   holds with α = 2β − d and L ≡ 1.
7. §8, Theorem S(c). The matching upper bound Var N_⋆(R,ℓ) ≤ CR^{2d−α}L(R) holds under its own hypotheses: q ∈ C⁴ with
   the (H′) decay up to order 4, and an open set in the spectral support.
   - For radial K, including the example, it is [BMM25] Corollary 2(1) verbatim, with remainder r ↦ r^αK(re_1).
   - [BMM25]'s definition of regular variation is the radial form K(x) = |x|^{−β}L(|x|). For anisotropic kernels (Θ not
     constant) we use [BMM25] Theorem 4 plus Karamata's theorem instead.
   Hence Var N_⋆(R,ℓ) ≍ R^{2d−α}L(R) at every level of (a). For the example, Var N_⋆(R,ℓ) ≍ R^{3d−2β}.
8. §9–§10, scope and novelty. For d = 2 the result is essentially [BMM22, Theorem 2.7(2)]. For d ≥ 3 it is NEW AS FAR AS
   WE CAN TELL: no written proof was found. It is expected, though. [BMM22] say their method "in principle works equally
   well for Gaussian fields in higher dimensions", and two 2026 papers of McAuley state the d-dimensional two-sided bound
   in their introductions while citing only the planar [BMM22] for the lower half. The route is the one of [BMM22]: shift the level by an
   approximately constant Cameron–Martin vector, and use the Dini condition. The proof here is different and uses only
   first moments: the Hammersley–Chapman–Robbins inequality replaces Chatterjee's lemma plus second moments of critical
   points.

Not reached: α ≥ 2 (the boundary term R^{d−1} is not o(R^dσ_T)); levels where (DC) fails (for instance, presumably,
the nodal level of the level-set count); explicit levels in d ≥ 3; balls and other domains (§9).

## 0. Status log (PT)

- 2026-12-21 09:50 PST. Folder created. Header, ledger, §1–§2 written.
- 2026-12-21 09:55 PST. §3 (path sensitivity) and §4 (mean density, sandwich) written.
- 2026-12-21 09:57 PST. §5 (proof of (a)) and §6 ((b), Dini–Zygmund) written.
- 2026-12-21 09:58 PST. §7 ((RV) ⟹ (LF), example) and §8 ((c)) written.
- 2026-12-21 10:01 PST. §9–§13 (d = 2, literature, auditor list, sheet text, references) written. Complete version 1.
- 2026-12-21 10:03 PST. Self-review: Remark 1.3 now proves that the plan's (LF) fails (d = 3, β = 2).
- 2026-12-21 10:07 PST. Self-review completed for the whole file. Changes:
  - §5 Remark 3 now says precisely what weaker Dini conditions give;
  - Remark 3.5(3) records that the sensitivity bound is stated for C³ perturbations, not C¹;
  - §9 item 1 (α ≥ 2) is made precise;
  - the [BMM25] numbering is pinned to the arXiv v2 source;
  - small wording fixes.
  Version 1 final.

## Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Prop 2.1: Cameron–Martin space H = q∗G of F, G = {φ : φ̂ = 0 a.e. on {q̂=0}}, ‖h‖²_H = (2π)^{−d}∫_{q̂≠0}|ĥ|²/|q̂|²; H ⊂ C³_b, reproducing kernel K | [proved] |
| C2 | Prop 2.2: Cameron–Martin formula E G(F+q∗φ) = E[G(F)e^{W(φ)−‖φ‖²/2}] for Borel G ≥ 0 on C²(Ū) | [proved] |
| C3 | Cor 2.3: |EΦ(F+q∗φ) − EΦ(F)| ≤ √VarΦ(F)·√(e^{‖φ‖²}−1); with φ = s g_T/σ_T², the bound √(e^{s²/σ_T²}−1) | [proved] |
| C4 | Prop 3.1: path sensitivity bound E|N_⋆(Λ;F+u_1) − N_⋆(Λ;F+u_0)| ≤ C(1+|ℓ|+M)^d(R+2)^d sup_Λ|u_1−u_0| | [proved] (uses the published [BMM25] Lemmas 2, 12 through [WN]) |
| C5 | Lemma 4.1: superadditivity; ν_⋆ = lim = sup_R R^{−d}E N_⋆(R,ℓ), both counts | [proved] |
| C6 | Lemma 4.2: E N_⋆(R,ℓ) ≤ C(1+|ℓ|)^d e^{−ℓ²/(2Λ_0)}(R+2)^d + C; ν_⋆(ℓ) ≤ C(1+|ℓ|)^d e^{−ℓ²/(2Λ_0)} | [proved] |
| C7 | Lemma 4.3: |ν_⋆(ℓ) − ν_⋆(ℓ′)| ≤ C(1+|ℓ|+|ℓ′|)^d|ℓ−ℓ′| | [proved] |
| C8 | Lemma 4.4: ν_⋆(ℓ) > 0 for every ℓ ∈ ℝ, both counts | [proved] (= [LR] Lemma 8.1′, verified) |
| C9 | Prop 4.5: uniform sandwich R^dν_⋆ − C(1+|ℓ|)^{d−1}R^{d−1} ≤ E N_⋆(R,ℓ) ≤ R^dν_⋆, all ℓ, R ≥ 1 | [proved] |
| C10 | Theorem S(a): under (LF), Var N_⋆(R,ℓ) ≥ cR^{2d−α}L(R) at every (DC) level, every d ≥ 2 | [proved] |
| C11 | Theorem S(b): positive-measure sets of (DC) levels in every half-line; {D⁺ν_⋆ < 0} uncountable | [proved] |
| C12 | Lemma 6.1: Dini–Zygmund lemma (continuous g with D⁺g ≥ 0 off a countable set is nondecreasing) | [proved] (proof given; source [Saks37]) |
| C13 | Prop 7.1: (RV) ⟹ (LF), with σ_T² ~ I_Θ(ψ)T^{−α}L(T) | [proved] |
| C14 | Prop 7.2: the example satisfies (H′) in every order, (RV) with α = 2β−d, L ≡ 1, Θ ≡ c_{d,β}, and (S) | [proved] |
| C15 | Theorem S(c): Var N_⋆(R,ℓ) ≤ CR^{2d−α}L(R) under (RV) + C⁴ + (S); hence ≍ at (DC) levels; example ≍ R^{3d−2β} | [proved] (uses the published [BMM25] Theorem 4) |
| C16 | d = 2: same statements; essentially contained in [BMM22, Thm 2.7(2)] for fields satisfying its hypotheses | [proved] (the comparison is a reading of [BMM22]) |
| C17 | The plan's literal (LF) for the example | [failed] (proved false at x = 0 for d = 3, β = 2 with any radially nonincreasing bump, Remark 1.3; replaced by (LF)) |
| C18 | Extension of (a) to α ≥ 2 by this method | [failed] (boundary term; not attempted beyond this observation) |
| C19 | Novelty: d = 2 KNOWN (essentially); d ≥ 3 NEW AS FAR AS WE CAN TELL, with the caveat of §10 | literature report |

No numerics were needed; `code_A/` is not created.

## 1. Setting, hypotheses, statements

### 1.1 Notation

- d ≥ 2. W is white noise on ℝ^d, i.e. an isonormal process: a linear isometry φ ↦ W(φ) from L²(ℝ^d) into a space of
  centred Gaussian variables.
- (H′): q is real, q ∈ C³(ℝ^d), |∂^αq(x)| ≤ A(1+|x|)^{−β} for |α| ≤ 3, β > d/2, and q ≢ 0. Then ∂^αq ∈ L² for
  |α| ≤ 3, since 2β > d.
- F(x) := W(q(x−·)), taken in the version with C² paths of [LR] Lemma 4.1′(b). Then ∂^αF(x) = W((∂^αq)(x−·)) for
  |α| ≤ 2.
- K(x) := E F(x)F(0) = ∫q(x+z)q(z)dz = (q∗q̃)(x), with q̃(z) := q(−z). Also
  K(x) = (2π)^{−d}∫e^{ix·ξ}|q̂(ξ)|²dξ and |K| ≤ K(0) = ‖q‖²₂.
- λ_0, Λ_0 are the constants of [LR] Lemma 4.1′(c): λ_0 I_{d+1} ≤ Cov(F(x), ∇F(x)) ≤ Λ_0 I_{d+1} and
  Var ∂_a∂_bF(x) ≤ Λ_0 for unit vectors a, b.
- Λ(R) := [−R/2, R/2]^d. A closed box B is stratified by its open faces: the interior B° and the relatively open faces
  of dimensions d−1, …, 0.
- X_LS(u) := {u = ℓ} and X_ES(u) := {u ≥ ℓ}. N_⋆(B; u) is the number of connected components of X_⋆(u) contained in
  B°, i.e. meeting B but not ∂B, as in [WN] §2.
- We write N_⋆(B; u; ℓ) when the level matters. The identity used repeatedly is N_⋆(B; u + c; ℓ) = N_⋆(B; u; ℓ − c)
  for constants c.
- N_⋆(R,ℓ) := N_⋆(Λ(R); F; ℓ), a_⋆(R,ℓ) := E N_⋆(R,ℓ), and ν_⋆(ℓ) := lim_{R→∞} R^{−d}a_⋆(R,ℓ), which exists and is
  finite by Lemmas 4.1–4.2.
- ℓ-regularity, as in [WN] §2: u ∈ C²(U), with U ⊃ B open, is ℓ-regular on B if no point x of any stratum f of B
  satisfies u(x) = ℓ and ∇_f u(x) = 0. Here ∇_f is the gradient along f, and at a vertex v the condition reads
  u(v) ≠ ℓ. Such points are the stratified critical points at level ℓ (every vertex is a stratified critical point by
  convention).
- Strong non-degeneracy, as in [WN] §2 (following [BMM25]): a stratified critical point x ∈ f with dim f ≥ 1 is
  non-degenerate if det ∇²_f u(x) ≠ 0 and P_{T_{f′}}∇u(x) ≠ 0 for every stratum f′ ≠ f with x ∈ closure(f′). It is
  strongly non-degenerate if it is non-degenerate and, when it is a vertex, also P_{T_{f′}}∇u(x) ≠ 0 for every stratum
  f′ ≠ {x} with x ∈ closure(f′). In Lemma 3.2 it is verified through ∂_e u(x) ≠ 0 for every coordinate direction e
  normal to f, which implies the conditions on P_{T_{f′}}∇u(x).
- Dini derivatives of g at ℓ:
  - D⁺g(ℓ) := limsup_{δ↓0}(g(ℓ+δ) − g(ℓ))/δ and D₊g(ℓ) := liminf_{δ↓0}(g(ℓ+δ) − g(ℓ))/δ;
  - D⁻g(ℓ) := limsup_{δ↓0}(g(ℓ) − g(ℓ−δ))/δ and D₋g(ℓ) := liminf_{δ↓0}(g(ℓ) − g(ℓ−δ))/δ.

**Dini condition (DC) at ℓ.** One of D⁺ν_⋆(ℓ) < 0, D₊ν_⋆(ℓ) > 0, D⁻ν_⋆(ℓ) < 0, D₋ν_⋆(ℓ) > 0 holds. This is our
reading of "ν_⋆ has a sign-definite one-sided Dini derivative at ℓ". It holds whenever ν_⋆′(ℓ) exists and is ≠ 0.

**Lemma 1.1.** If (DC) holds at ℓ, there are ε ∈ {+1, −1}, c_1 > 0 and δ_0 > 0 with
|ν_⋆(ℓ + εδ) − ν_⋆(ℓ)| ≥ c_1δ for all δ ∈ (0, δ_0].

*Proof.* If D⁺ν(ℓ) < 0, put ε = +1 and c_1 := min(1, −D⁺ν(ℓ)/2) (or c_1 := 1 if D⁺ν(ℓ) = −∞). By the definition of
limsup there is δ_0 > 0 with (ν(ℓ+δ) − ν(ℓ))/δ ≤ −c_1 for 0 < δ ≤ δ_0. If D₊ν(ℓ) > 0, the definition of liminf gives
(ν(ℓ+δ) − ν(ℓ))/δ ≥ c_1 := min(1, D₊ν(ℓ)/2) for small δ. The left-hand cases are the same with ε = −1. ∎

(A condition such as D₊ν(ℓ) < 0 alone gives a linear decrease only along a sequence δ_n ↓ 0. In general this yields
the bound of (a) only for some radii; see §5, Remark 3.)

### 1.2 The low-frequency hypothesis

Fix ψ ∈ C_c^∞(ℝ^d) with ψ ≥ 0 and ∫ψ = 1, and set ψ_T(x) := T^{−d}ψ(x/T). Define

- g_T := q̃∗ψ_T ∈ L²;
- σ_T² := ‖g_T‖²₂ = ∫∫ψ_T(x)ψ_T(y)K(x−y)dxdy = (2π)^{−d}∫|ψ̂(Tξ)|²|q̂(ξ)|²dξ;
- m_T := (K∗ψ_T)/σ_T² ∈ C^∞_b(ℝ^d).

The identity ‖g_T‖² = ∫∫ψ_Tψ_T K(x−y) holds because ⟨q̃(·−x), q̃(·−y)⟩ = ∫q(x−z)q(y−z)dz = K(x−y), with Fubini
justified by ∫∫∫|q(x−z)q(y−z)|ψ_T(x)ψ_T(y) ≤ ‖q‖²₂. The Fourier form is Plancherel, using ĝ_T(ξ) = q̂(−ξ)ψ̂(Tξ) and
|q̂(−ξ)| = |q̂(ξ)|.

**Lemma 1.2.** 0 < σ_T² ≤ K(0) for every T > 0, and σ_T → 0 as T → ∞. Moreover
|∂^α(K∗ψ_T)| ≤ K(0)T^{−|α|}‖∂^αψ‖_{L¹} for every multi-index α.

*Proof.* ψ̂ extends to an entire function with ψ̂(0) = 1, so ψ̂(T·) is a real-analytic function on ℝ^d that is not
identically zero. Its zero set is therefore Lebesgue-null. Since q ≢ 0, the set {q̂ ≠ 0} has positive measure. Hence
the integrand |ψ̂(Tξ)|²|q̂(ξ)|² is positive on a set of positive measure, and σ_T² > 0. The upper bound follows from
|ψ̂| ≤ ∫ψ = 1. As T → ∞, ψ̂(Tξ) → 0 for every ξ ≠ 0 (Riemann–Lebesgue), with domination by |q̂|² ∈ L¹, so σ_T → 0.
The last claim is ∂^α(K∗ψ_T) = K∗∂^αψ_T together with |K| ≤ K(0). ∎

**(LF).** There are α ∈ (0,2), a measurable slowly varying L : [1,∞) → (0,∞), constants c_0 > 0 and
0 < λ_* ≤ λ^* < ∞, and T_0 ≥ 1 such that:

- (LF1) σ_T² ≥ c_0 T^{−α}L(T) for T ≥ T_0;
- (LF2) λ_* ≤ |m_T(0)| ≤ λ^* for T ≥ T_0;
- (LF3) lim_{κ→∞} limsup_{T→∞} η(κ,T) = 0, where η(κ,T) := sup_{|x|_∞ ≤ T/κ}|m_T(x) − m_T(0)|.

The main case is L ≡ 1. (LF) does not depend on the choice of ψ for the kernels of §7; we do not need this.

**Remark 1.3 (the plan's (LF) and why it is changed).** The plan (§3 of `ELEVENTH_PASS_CANDIDATES.md`) asks for
σ_T² ≥ c_0T^{−α_K}, and "for some λ ≠ 0 and all |x| ≤ T, |(K∗ψ_T)(x) − λσ_T²| ≤ Cσ_T²|x|/T and
|∇(K∗ψ_T)(x)| ≤ Cσ_T²/T".

At x = 0 the first inequality says K∗ψ_T(0) = λσ_T² exactly for all large T, with λ independent of T. This fails for
the example, for instance when d = 3, β = 2 and ψ is any radially nonincreasing bump (ledger C17).

*Proof.* Here q̂(ξ) = 2π²e^{−|ξ|}/|ξ|, and the radial Fourier formula gives K(x) = 2π² arctan(|x|/2)/|x|.

- r ↦ arctan(r/2)/r is even and analytic in the strip |Im r| < 2. So T ↦ K∗ψ_T(0) = ∫K(Ty)ψ(y)dy and
  T ↦ σ_T² = ∫∫K(T(x−y))ψ(x)ψ(y)dxdy are real-analytic on (0,∞), and so is their ratio.
- As T → 0 the ratio tends to K(0)/K(0) = 1.
- As T → ∞ it tends to U(0)/I = ∫|y|^{−1}ψ(y)dy/∫∫|x−y|^{−1}ψ(x)ψ(y)dxdy, by Prop 7.1 with α = 1 and Θ constant.
- U = |·|^{−1}∗ψ is radially nonincreasing, as a convolution of two radially nonincreasing functions. It is not
  constant on supp ψ, since ΔU = −4πψ and ψ(0) > 0. Hence I = ∫Uψ < U(0), so the limit is > 1.
- A real-analytic function on (0,∞) that is constant on [T_0,∞) is constant, which is incompatible with the two
  different limits. ∎

The plan's (LF) implies ours: m_T(0) = λ, and η(κ,T) ≤ C√d/κ. Ours holds for every regularly varying kernel
(Prop 7.1). The plan's gradient bounds are not needed. The sensitivity bound (Prop 3.1) is in sup norm, and the
C²-norms of the perturbation enter only through a constant, which is bounded because Tσ_T → ∞ (§5).

### 1.3 Theorem S

**Theorem S.** Let d ≥ 2, assume (H′), and let ⋆ ∈ {LS, ES}.

- (a) Assume (LF), and that ν_⋆ satisfies (DC) at ℓ. Then there are c > 0 and R_0 such that
  Var N_⋆(R,ℓ) ≥ cR^{2d−α}L(R) for all R ≥ R_0.
- (b) ν_⋆ is locally Lipschitz on ℝ, ν_⋆(ℓ) > 0 for every ℓ, and ν_⋆(ℓ) → 0 as |ℓ| → ∞. Consequently, for every
  a ∈ ℝ, the sets E⁻_a := {ℓ > a : ν_⋆′(ℓ) exists and is < 0} and E⁺_a := {ℓ < a : ν_⋆′(ℓ) exists and is > 0} have
  positive Lebesgue measure. (DC) holds at each of their points. In particular {ℓ : D⁺ν_⋆(ℓ) < 0} ⊇ E⁻_a is
  uncountable. Part (b) needs no (LF).
- (c) Assume (RV) of §7, q ∈ C⁴ with |∂^αq(x)| ≤ A(1+|x|)^{−β} for |α| ≤ 4, and (S): the support of the spectral
  measure |q̂(ξ)|²dξ contains a non-empty open set. Then (LF) holds with the α and L of (RV). Moreover, for every ℓ there
  are C and R_0 with Var N_⋆(R,ℓ) ≤ CR^{2d−α}L(R) for R ≥ R_0. Hence Var N_⋆(R,ℓ) ≍ R^{2d−α}L(R) at every (DC) level,
  in particular on the sets E^±_a of (b).
- (d) For q(x) = (1+|x|²)^{−β/2} with d/2 < β < d/2 + 1, all hypotheses of (a)–(c) hold with α = 2β − d and L ≡ 1.
  So Var N_⋆(R,ℓ) ≍ R^{3d−2β} at every (DC) level, for both counts and in every d ≥ 2.

For d ≥ 3 this is the statement asked for. For d = 2 the same proof works verbatim; see §9 for the comparison with
[BMM22].

## 2. Deliverable 1: the Cameron–Martin space and the Cameron–Martin bound

**Proposition 2.1 (Cameron–Martin space of q∗W).** Assume (H′). Let G be the closed linear span in L²(ℝ^d) of
{q(x−·) : x ∈ ℝ^d}, P_G the orthogonal projection onto G, and H := {q∗φ : φ ∈ L²(ℝ^d)}.

- (i) For φ ∈ L², q∗φ ∈ C³_b(ℝ^d) and ∂^α(q∗φ) = (∂^αq)∗φ for |α| ≤ 3. Also q∗φ = q∗P_Gφ, and φ ↦ q∗φ is a
  bijection from G onto H.
- (ii) G = {φ ∈ L² : φ̂ = 0 a.e. on {q̂ = 0}}.
- (iii) With ‖q∗φ‖_H := ‖P_Gφ‖₂ = min{‖φ′‖₂ : q∗φ′ = q∗φ}, H is a Hilbert space and
  ‖h‖²_H = (2π)^{−d}∫_{q̂≠0}|ĥ(ξ)|²/|q̂(ξ)|²dξ, where ĥ = q̂φ̂ ∈ L¹. K(·−y) ∈ H, and ⟨h, K(·−y)⟩_H = h(y) for h ∈ H,
  y ∈ ℝ^d. So H is the reproducing kernel Hilbert space of K.
- (iv) H is the Cameron–Martin space of F: the closed linear span H_1(F) of {F(x) : x ∈ ℝ^d} in L²(P) equals W(G), and
  ξ ↦ E[F(·)ξ] is an isometry from H_1(F) onto H. Explicitly, E[F(·)W(φ)] = q∗φ for φ ∈ G. This is the description
  of the Cameron–Martin space through the closure of the dual in L²(P) ([Bog98, Ch. 2–3]). Nothing below depends on
  the abstract identification: Prop 2.2 is proved directly.

*Proof.* (i) By (H′), ∂^αq ∈ L² for |α| ≤ 3. Translation is continuous in L², so x ↦ (∂^αq)(x−·) ∈ L² is continuous.
For |α| ≤ 2 and a coordinate e_i, (∂^αq)(x+te_i−·) − (∂^αq)(x−·) = ∫_0^t(∂_i∂^αq)(x+θe_i−·)dθ as an L²-valued
Bochner integral (pointwise this is the fundamental theorem of calculus; both sides are in L²). Pairing with φ and using
the continuity of the integrand in θ gives ∂_i((∂^αq)∗φ) = (∂_i∂^αq)∗φ. Induction gives the derivative formula, and
|(∂^αq)∗φ| ≤ ‖∂^αq‖₂‖φ‖₂ gives boundedness.

For the rest of (i): q∗φ(x) = ⟨q(x−·), φ⟩ vanishes for every x iff φ ⊥ G. Hence q∗(φ − P_Gφ) = 0, and the map G → H
is injective.

(ii) By Parseval with q, φ real, q∗φ(x) = (2π)^{−d}∫φ̂(ξ)q̂(ξ)e^{ix·ξ}dξ, and q̂φ̂ ∈ L¹. By Fourier uniqueness in L¹,
q∗φ ≡ 0 iff q̂φ̂ = 0 a.e. So G^⊥ = {φ : φ̂ = 0 a.e. on {q̂ ≠ 0}}. By Plancherel, the orthogonal complement of
{φ : φ̂ = 0 a.e. on E} is {φ : φ̂ = 0 a.e. off E}, which gives (ii).

(iii) The norm is well defined by (i), and the minimum is attained at P_Gφ. With ĥ = q̂φ̂,
‖P_Gφ‖²₂ = (2π)^{−d}∫|φ̂|²1_{q̂≠0} = (2π)^{−d}∫_{q̂≠0}|ĥ|²/|q̂|². H is complete as an isometric image of G.

For the reproducing property, K(x−y) = ∫q(x−z)q(y−z)dz = (q∗φ_y)(x) with φ_y := q(y−·) ∈ G. Then
⟨q∗φ, K(·−y)⟩_H = ⟨P_Gφ, φ_y⟩ = ⟨φ, φ_y⟩ = (q∗φ)(y).

(iv) W is an isometry carrying span{q(x−·)} onto span{F(x)}, hence G onto H_1(F). For φ ∈ G,
E[F(x)W(φ)] = ⟨q(x−·), φ⟩ = (q∗φ)(x), and ‖W(φ)‖_{L²(P)} = ‖φ‖₂ = ‖q∗φ‖_H. ∎

**Proposition 2.2 (Cameron–Martin formula on C²).** Assume (H′). Let U be a bounded open cube, and let
E := C²(Ū) be the Banach space of functions on Ū whose derivatives of order ≤ 2 extend continuously to Ū, with norm
max_{|α|≤2}sup_Ū|∂^αf|. Let φ ∈ L², h := q∗φ, and ρ := exp(W(φ) − ‖φ‖²/2). Then for every Borel G : E → [0, ∞],
with F and h restricted to Ū,

  E[G(F + h)] = E[G(F)ρ].

*Proof.*

1. *E is separable, and its Borel σ-algebra is generated by the evaluations.* f ↦ (∂^αf)_{|α|≤2} is an isometric
   embedding of E into a finite product of copies of C(Ū). That product is separable, and subspaces of separable metric
   spaces are separable. Let 𝓑 be the σ-algebra generated by the maps e_{α,x}(f) := ∂^αf(x), for |α| ≤ 2 and
   x ∈ Ū ∩ ℚ^d. The norm ‖f − f_0‖ is the supremum of the countably many 𝓑-measurable functions |e_{α,x}(f − f_0)|,
   because Ū ∩ ℚ^d is dense in Ū. So open balls lie in 𝓑. By separability every open set is a countable union of open
   balls, so Borel(E) ⊆ 𝓑. The converse holds because each e_{α,x} is continuous.
2. *Measurability.* F|_Ū (in the version with C² paths, set to 0 on the exceptional null set) is an E-valued random
   variable, since each ∂^αF(x) = W((∂^αq)(x−·)) is a random variable. By
   Prop 2.1(i), h ∈ C³_b, so F + h is an E-valued random variable too.
3. *Two probability measures on (E, 𝓑).* Let μ_1(A) := P(F + h ∈ A) and μ_2(A) := E[1_A(F)ρ]. Both are probability
   measures, since Eρ = e^{‖φ‖²/2 − ‖φ‖²/2} = 1. The cylinder sets {f : (e_{α_i,x_i}(f))_{i≤n} ∈ B}, with B ⊂ ℝ^n
   Borel, form a π-system generating 𝓑. By Dynkin's π–λ theorem it suffices to show μ_1 = μ_2 on cylinder sets.
4. *Finite-dimensional identity.* Fix (α_i, x_i)_{i≤n}. Put X := (∂^{α_i}F(x_i))_i = (W((∂^{α_i}q)(x_i−·)))_i and
   Z := W(φ). Then (X, Z) is a centred Gaussian vector, with Var Z = ‖φ‖² =: s² and
   Cov(X_i, Z) = ((∂^{α_i}q)∗φ)(x_i) = ∂^{α_i}h(x_i) =: c_i by Prop 2.1(i).
   - We claim that E[g(X + c)] = E[g(X)e^{Z − s²/2}] for every bounded Borel g on ℝ^n. Both sides are integrals of g
     against probability measures, so it suffices to compare characteristic functions.
   - For real (u, v), E e^{u⟨t,X⟩ + vZ} = exp(½E(u⟨t,X⟩ + vZ)²). Both sides are entire in (u, v) ∈ ℂ², so the
     identity holds at u = i, v = 1: E e^{i⟨t,X⟩ + Z} = exp(−½tᵀΣt + i⟨t, c⟩ + ½s²), with Σ := Cov X.
   - Multiplying by e^{−s²/2} gives the characteristic function exp(−½tᵀΣt + i⟨t,c⟩) of X + c.
   With g = 1_B this is μ_1 = μ_2 on the cylinder set.
5. Hence μ_1 = μ_2 on 𝓑 = Borel(E). For Borel G ≥ 0 the claim follows by monotone convergence from simple functions. ∎

**Corollary 2.3 (Cameron–Martin variance bound).** Under the hypotheses of Prop 2.2, let Φ : E → [0, ∞) be Borel with
E Φ(F)² < ∞. Then

  |E Φ(F + q∗φ) − E Φ(F)| ≤ √Var Φ(F) · √(e^{‖φ‖²₂} − 1),

and the right side may be computed with P_Gφ, i.e. with ‖q∗φ‖_H in place of ‖φ‖₂.

In particular, take φ := s g_T/σ_T² with s ∈ ℝ. Then q∗φ = s(K∗ψ_T)/σ_T² = s m_T and ‖φ‖₂ = |s|/σ_T, so

  |E Φ(F + s m_T) − E Φ(F)| ≤ √Var Φ(F) · √(e^{s²/σ_T²} − 1).

*Proof.* By Prop 2.2, E Φ(F + q∗φ) = E[Φ(F)ρ], which is finite because E Φ(F)² < ∞ and
Eρ² = E e^{2W(φ) − ‖φ‖²} = e^{‖φ‖²} < ∞. Since E(ρ − 1) = 0,

  E Φ(F + q∗φ) − E Φ(F) = E[(Φ(F) − EΦ(F))(ρ − 1)],

and Cauchy–Schwarz gives the bound, with E(ρ − 1)² = Eρ² − 1 = e^{‖φ‖²} − 1. Replacing φ by P_Gφ leaves q∗φ unchanged
(Prop 2.1(i)) and does not increase ‖φ‖₂.

For the special case: q∗(q̃∗ψ_T) = (q∗q̃)∗ψ_T = K∗ψ_T by Fubini (∫∫|q(x−y)q(z−y)|ψ_T(z) ≤ ‖q‖²₂), and
‖g_T‖² = σ_T². ∎

*Remarks.*

1. Corollary 2.3 is the Hammersley–Chapman–Robbins inequality [Ham50, CR51] for the Gaussian location family
   {law of F + θh}. The step from it to a variance lower bound is a level shift realised as an approximately constant
   Cameron–Martin vector, as in [BMM22, §3.2]. [BMM22] use Chatterjee's lemma on total variation distance together with
   a second-moment bound for critical points in shrinking height windows. The inequality above needs neither: it bounds
   the variance directly, and only first moments of N_⋆ enter (§5).
2. The relevant vector is h = s m_T with |s| = σ_T, so ‖φ‖₂ = 1. The only cost is the constant √(e − 1).

## 3. Deliverable 2: the path sensitivity bound

### 3.1 Verified statements used, and their hypotheses under (H′)

All are read-only from the verified bases. [LR] item A21 records that the [WN] statements below involve no property of
q. They concern a Gaussian field Φ with locally C^{2,γ} paths, λI ≤ Cov(Φ,∇Φ) ≤ ΛI and Var∂_a∂_bΦ ≤ Λ, and
deterministic C³ perturbations. Under (H′), Φ = F satisfies all of this with λ = λ_0 and Λ = Λ_0, by [LR] Lemma 4.1′(b),(c).

| Used | Exact content (abridged faithfully) | Hypotheses | Check here |
|---|---|---|---|
| [LR] Lemma 4.1′ | (H′) ⟹ (b) C² paths, ∂^αF(x) = W(∂^αq(x−·)) for \|α\| ≤ 2, each ∂^αF locally γ-Hölder for all γ < 1; (c) λ_0I ≤ Cov(F,∇F) ≤ Λ_0I, Var∂_a∂_bF ≤ Λ_0 | (H′) | assumed |
| [WN] §2 measurability | Reg := {u ∈ C²(Ū) ℓ-regular on the box} is open in C¹; N_⋆(box;·) is locally constant on Reg, hence Borel | u ∈ C² | all fields are C² |
| [WN] Lemma 5.2 | components meeting a box B: #meet_⋆(u;B) ≤ #Tan_v(u;B°) + Σ_{f⊂∂B, dim f≥2}(d−dim f)!#Tan_{v_f}(u;f) + Σ_e(d−1)!(#(e∩{u=ℓ})+1); recursive form (b) for closed faces | u ∈ C¹ near B, ℓ-regular on B | a.s., by [WN] Cor 6.3(a) |
| [WN] Lemma 5.3(a),(b) | superadditivity over disjoint open sets; locality | deterministic | — |
| [BMM25] Lemma 12 | if g, h ∈ C²(U) and g + th has no level-ℓ stratified critical point in B for t ∈ [0,1], then N_⋆(B; g+th) is constant | C² | yes |
| [WN] Lemma 5.4 | if the level-ℓ stratified critical points of g in B are finitely many strongly non-degenerate x_1,…,x_r with k(x_i) ≠ 0, then \|N_⋆(B;g+κk) − N_⋆(B;g−κk)\| ≤ r for 0 < κ < κ_0 | g, k ∈ C²(U) | yes; [proved, conditional on the published BMM25 Lemmas 2, 12] |
| [WN] Cor 6.3 | genericity along γ_s = Φ + (tχ + s(1−χ))ψ: a.s. endpoints ℓ-regular; event set finite, in I°×Λ, k_* ≠ 0 at events, events strongly non-degenerate | Φ Gaussian, locally C^{2,γ}, Cov(Φ,∇Φ) ≥ λI; ψ ∈ C³ | Φ := F + u_0 (no centring is assumed in Cor 6.3), ψ := u_1 − u_0, χ :≡ 0, s_0 = 0, t = 1 |
| [WN] Lemma 7.1 | E#(Tan_v(Φ+μ;O) ∩ S) ≤ C(k,λ,Λ)∫_S(1+\|μ−ℓ\|+\|μ\|_2)^k e^{−((μ−ℓ)²+\|P∇_Vμ\|²)/(2Λ)}dσ_V | Φ centred, locally C^{2,γ}, λI ≤ Cov(Φ,∇_VΦ) ≤ ΛI, Var∂_a∂_bΦ ≤ Λ; μ ∈ C³ | Φ = F |
| [WN] Lemma 7.2 | Kac–Rice for path events, mean path μ_s = sψ when χ ≡ 0 | as Lemma 7.1 | used literally when u_0 is constant (Remark 3.4); otherwise its proof is repeated in Lemma 3.3 |
| [LR] Lemma 8.1′ | E N_⋆(Q°;F) ≥ c_*(ℓ)L^d for every closed cube Q of side L ≥ 4, every ℓ, both ⋆ | q ∈ L² real, q ≢ 0, F continuous | yes |
| [RM] Lemma 6.1 | superadditivity and ν = sup_t t^{−d}E N (stated for level sets) | stationarity, Lemma 5.3(a) | used for both counts (Lemma 4.1) |

Notation: |f|_2(x) := |f(x)| + |∇f(x)| + ‖∇²f(x)‖.

### 3.2 The bound

**Proposition 3.1 (path sensitivity bound).** Assume (H′). Let Λ be a closed cube of side R ≥ 1, ⋆ ∈ {LS, ES},
ℓ ∈ ℝ, and let u_0, u_1 ∈ C³(ℝ^d) be deterministic with M := max_{i=0,1} sup_{x∈Λ}|u_i|_2(x). Put k := u_1 − u_0,
u_θ := u_0 + θk and γ_θ := F + u_θ. Then a.s. every change of θ ↦ N_⋆(Λ; γ_θ) on [0,1] happens at one of the finitely
many path events

  𝓔 := {(θ, x) ∈ [0,1] × Λ : x is a stratified critical point of γ_θ at level ℓ},

and at each event time the count changes by at most the number of events at that time. These events lie in the bulk
(x ∈ Λ°, ∇γ_θ(x) = 0), on boundary strata (x in a face f, ∇_fγ_θ(x) = 0), or at vertices (γ_θ(v) = ℓ). Consequently

  E|N_⋆(Λ; F+u_1) − N_⋆(Λ; F+u_0)| ≤ E#𝓔
   ≤ Σ_{f: dim f≥1} C(dim f, λ_0, Λ_0) ∫_0^1∫_f |k(x)|(1 + |u_θ(x) − ℓ| + |u_θ|_2(x))^{dim f} dσ_f(x)dθ
     + (2πλ_0)^{−1/2} Σ_{v vertex} |k(v)|
   ≤ C_1(d, λ_0, Λ_0)(1 + |ℓ| + M)^d (R + 2)^d sup_Λ|u_1 − u_0|.

In particular the left side is ≤ C_1(1+|ℓ|+M)^d(R+2)^d‖u_1 − u_0‖_{C¹(Λ)}, which is the plan's bound, in path form and
with the sup norm.

The proof is in three steps: genericity (Lemma 3.2), the deterministic counting (Step 2 below), and Kac–Rice (Lemma 3.3).

**Lemma 3.2 (genericity along the path).** In the setting of Prop 3.1, almost surely:

- (a) γ_0 and γ_1 are ℓ-regular on Λ;
- (b) 𝓔 is finite and contained in (0,1) × Λ; and for each (θ, x) ∈ 𝓔, k(x) ≠ 0 and x is strongly non-degenerate for
  γ_θ.

*Proof.* Apply [WN] Corollary 6.3 with the following substitutions:

- its Φ := F + u_0, a Gaussian field with locally C^{2,γ} paths by [LR] Lemma 4.1′(b) and u_0 ∈ C³, and with
  Cov(Φ(x),∇Φ(x)) = Cov(F(x),∇F(x)) ≥ λ_0 I_{d+1} by [LR] Lemma 4.1′(c);
- ψ := k ∈ C³, s_0 := 0, t := 1;
- χ :≡ 0, which satisfies its requirements (C^∞, 0 ≤ χ ≤ 1, χ = 0 off B°) for any closed box B ⊂ Λ°.

Then its γ_s equals our γ_s, its h_s also equals γ_s, its k_* equals k, and I = [0,1]. Its conclusion (a) gives our (a):
h_0 = γ_0 and h_1 = γ_1 are ℓ-regular on Λ. Its conclusion (b), hypothesis (ii) of [WN] Prop 5.5, is our (b).

Corollary 6.3 does not assume that Φ is centred. Its proof uses only two things: the density bound (2πλ)^{−(m+1)/2} for
(u(x) − ℓ, ∇_f u(x)) with u = Φ + μ, μ deterministic, which holds for any mean; and the C^{1,γ} regularity of
(s, x) ↦ (γ_s(x), ∇_fγ_s(x)). (When u_0 is constant, which is the only case used in §§4–5, one may instead take its
Φ := F, centred, at the level ℓ − u_0; see Remark 3.4.) ∎

**Step 2 (deterministic counting).** On the event of Lemma 3.2, |N_⋆(Λ;γ_1) − N_⋆(Λ;γ_0)| ≤ #𝓔.

This is step (1) of the proof of [WN] Proposition 5.5, repeated here for χ ≡ 0. Let θ_1 < ⋯ < θ_n be the distinct times
occurring in 𝓔; all lie in (0,1).

- On a closed interval J = [a, b] ⊂ [0,1] containing no θ_i, γ_θ = γ_a + (θ − a)k has no level-ℓ stratified critical
  point in Λ for θ ∈ J. So [BMM25] Lemma 12, with g := γ_a and h := (b − a)k, both C², shows that N_⋆(Λ;γ_θ) is
  constant on J.
- At θ_i, the level-ℓ stratified critical points of γ_{θ_i} in Λ are the finitely many x with (θ_i, x) ∈ 𝓔. They are
  strongly non-degenerate with k(x) ≠ 0 (Lemma 3.2(b)), and γ_{θ_i}, k ∈ C². So [WN] Lemma 5.4 gives κ_0 > 0 with
  |N_⋆(Λ;γ_{θ_i+κ}) − N_⋆(Λ;γ_{θ_i−κ})| ≤ r_i := #{x : (θ_i, x) ∈ 𝓔} for 0 < κ < κ_0, since γ_{θ_i} ± κk = γ_{θ_i±κ}.
- Chaining the constant pieces and the jumps gives |N_⋆(Λ;γ_1) − N_⋆(Λ;γ_0)| ≤ Σ_i r_i = #𝓔.

The same argument gives the path statement: N_⋆(Λ;γ_θ) is locally constant off {θ_i}, and jumps by at most r_i at θ_i.

**Lemma 3.3 (Kac–Rice for the path events; the computation of [WN] Lemma 7.2).** In the setting of Prop 3.1, for a
stratum f of Λ with m := dim f ≥ 1,

  E#{(θ, x) ∈ (0,1) × f : γ_θ(x) = ℓ, ∇_fγ_θ(x) = 0} ≤ C(m,λ_0,Λ_0) ∫_0^1∫_f |k(x)|(1 + |u_θ(x) − ℓ| + |u_θ|_2(x))^m dσ_f dθ.

For a vertex v, E#{θ ∈ [0,1] : γ_θ(v) = ℓ} ≤ (2πλ_0)^{−1/2}|k(v)|.

*Proof.* Let Z_f(θ, x) := (γ_θ(x) − ℓ, ∇_fγ_θ(x)) on (0,1) × f, an open subset of ℝ^{m+1}.

1. *The field Z_f.* It is Gaussian, with mean (u_θ(x) − ℓ, ∇_f u_θ(x)) and with covariance a principal submatrix of
   Cov(F(x),∇F(x)), hence between λ_0 I and Λ_0 I and independent of θ. Its paths are C^{1,γ}.
2. *Kac–Rice applies.* By [WN] Lemma 6.2 on compact exhaustions, a.s. it has no degenerate zeros, so the Kac–Rice formula
   [AW09, Thm 6.2] applies. (Both sides of Kac–Rice are monotone in the domain.)
3. *Jacobian at a zero.* At a zero, DZ_f has first row (∂_θγ_θ, ∇_fγ_θ) = (k(x), 0) and lower blocks
   (∇_f k(x), ∇²_fγ_θ(x)). So |det DZ_f| = |k(x)||det ∇²_fγ_θ(x)|.
4. *Density.* p_{Z_f(θ,x)}(0) ≤ (2πλ_0)^{−(m+1)/2}, by [WN] fact (D).
5. *Conditional determinant.* Condition on (F(x), ∇_fF(x)) = −(u_θ(x) − ℓ, ∇_f u_θ(x)). By [WN] fact (R), each entry of
   ∇²_fγ_θ(x) is then Gaussian, with variance ≤ Λ_0 and mean of absolute value at most
   ‖∇²u_θ(x)‖ + √(Λ_0/λ_0)(|u_θ(x) − ℓ| + |∇u_θ(x)|).
   Expand det ∇²_fγ_θ into m! products of m entries, and apply Hölder's inequality to each product. This gives
   E[|det ∇²_fγ_θ(x)| | Z_f = 0] ≤ C(m,λ_0,Λ_0)(1 + |u_θ(x) − ℓ| + |u_θ|_2(x))^m.
   Since k is deterministic, the conditional expectation of |det DZ_f| is |k(x)| times this.
6. *Vertices.* θ ↦ γ_θ(v) is affine with slope k(v). If k(v) ≠ 0 it has at most one zero, and a zero in [0,1] forces
   ℓ − F(v) to lie in an interval of length |k(v)|. Since F(v) has density ≤ (2πλ_0)^{−1/2}, the bound follows. If
   k(v) = 0, then γ_θ(v) = γ_0(v) ≠ ℓ a.s.

This is word for word the proof of [WN] Lemma 7.2, with its mean path μ_s replaced by u_θ. That proof uses only that the
mean is a deterministic C³ function of x, jointly smooth in the path parameter. ∎

*Proof of Proposition 3.1.* The path statement and the first inequality are Lemma 3.2 and Step 2. The events with
θ ∈ {0,1} have probability 0 (Lemma 3.2(a)), so Lemma 3.3 bounds E#𝓔 stratum by stratum. On Λ,
|u_θ − ℓ| + |u_θ|_2 ≤ |ℓ| + 2M, because |u_θ|_2 ≤ (1−θ)|u_0|_2 + θ|u_1|_2. Hence each stratum of dimension m ≥ 1
contributes at most C(m,λ_0,Λ_0)2^d(1+|ℓ|+M)^d R^m sup_Λ|k|, and each vertex at most (2πλ_0)^{−1/2} sup_Λ|k|. A
d-cube has C(d,m)2^{d−m} faces of dimension m, and Σ_m C(d,m)2^{d−m}R^m = (R+2)^d. ∎

**Remark 3.4 (literal use of the verified statements when u_0 is constant).** If u_0 ≡ c is constant, then
N_⋆(Λ; F + c + θk; ℓ) = N_⋆(Λ; F + θk; ℓ − c). So Lemma 3.2 is [WN] Corollary 6.3 with its Φ := F
(centred), ψ := k, s_0 = 0, t = 1, χ ≡ 0, at level ℓ − c. Lemma 3.3 is [WN] Lemma 7.2 with the same choices
(μ_s = sk). Both uses below are of this kind: in Lemma 4.3, u_0 = 0 and u_1 is a constant; in §5, u_0 = s m_T(0) is a
constant and u_1 = s m_T.

**Remark 3.5 (what the bound does and does not say).**

1. Only the sup norm of u_1 − u_0 on Λ enters linearly. The C² norms of u_0, u_1 enter only through the constant
   (1+|ℓ|+M)^d. In §5, M stays bounded because Tσ_T → ∞.
2. The bound counts every path event, in the bulk and on every boundary stratum, including vertices. No cut-off χ is
   used. This differs from [WN] Prop 5.5, where the perturbation was localised in a small box B and the boundary of B
   had to be accounted for separately.
3. *Deviation from the brief.* The brief asks for deterministic C¹ perturbations. The Morse-theoretic inputs
   ([BMM25] Lemma 12, [WN] Lemma 5.4) need C² functions, and the genericity lemma needs C³ means (so that Z_f has
   C^{1,γ} paths). So the bound is stated for C³ perturbations, with a constant depending on their C² norms. The
   difference enters only through its sup norm, which is weaker than the C¹ norm. All perturbations used here are
   constants or s m_T ∈ C^∞.

## 4. Deliverable 3: the mean density ν_⋆

**Lemma 4.1 (superadditivity).** Let ℓ ∈ ℝ and ⋆ ∈ {LS, ES}. For 1 ≤ t ≤ t′,
a_⋆(t′,ℓ) ≥ ⌊t′/t⌋^d a_⋆(t,ℓ). Hence ν_⋆(ℓ) = lim_{R→∞}R^{−d}a_⋆(R,ℓ) exists and equals sup_{R≥1}R^{−d}a_⋆(R,ℓ).
It is finite by Lemma 4.2.

*Proof.* This is the argument of [RM] Lemma 6.1, written there for level sets, with [WN] Lemma 5.3(a) supplying the
superadditivity for both counts. With n := ⌊t′/t⌋, the open cube Λ(t′)° contains n^d pairwise disjoint open
translates of Λ(t)°. By [WN] Lemma 5.3(a), N_⋆(Λ(t′)°; F) is at least the sum of the counts in these translates. By
stationarity each of them has mean a_⋆(t,ℓ), which is finite by Lemma 4.2.

Hence (t′)^{−d}a_⋆(t′) ≥ (n t/t′)^d t^{−d}a_⋆(t), and n t/t′ → 1 as t′ → ∞. So liminf_{t′} (t′)^{−d}a_⋆(t′) is at least
sup_t t^{−d}a_⋆(t), which is at least the limsup. ∎

**Lemma 4.2 (first-moment bounds).** For R ≥ 1 and ℓ ∈ ℝ,

  a_⋆(R,ℓ) ≤ C_2(1+|ℓ|)^d e^{−ℓ²/(2Λ_0)}(R+2)^d + d2^{d−1}(d−1)!.

Hence ν_⋆(ℓ) ≤ C_2(1+|ℓ|)^d e^{−ℓ²/(2Λ_0)}, and ν_⋆(ℓ) → 0 as |ℓ| → ∞.

*Proof.* A.s. F is ℓ-regular on Λ(R) ([WN] Cor 6.3(a) with ψ = 0). Components contained in Λ(R)° meet Λ(R), so
[WN] Lemma 5.2(c) bounds N_⋆(Λ(R)°;F) by tangency counts on the strata plus (d−1)! per edge. [WN] Lemma 7.1 with Φ = F
and μ = 0 bounds the expected number of tangency points on a stratum f of dimension k ≥ 1 by
C(k,λ_0,Λ_0)(1+|ℓ|)^k e^{−ℓ²/(2Λ_0)}σ_f(f). For an edge, Tan = e ∩ {F = ℓ}. Summing over the faces as in the proof of
Prop 3.1 gives the claim; the constant term comes from the d2^{d−1} edges. Divide by R^d and let R → ∞. ∎

**Lemma 4.3 (local Lipschitz continuity).** For all ℓ, ℓ′ ∈ ℝ and R ≥ 1,
|a_⋆(R,ℓ) − a_⋆(R,ℓ′)| ≤ C_1′(1+|ℓ|+|ℓ′|)^d(R+2)^d|ℓ − ℓ′|. Hence
|ν_⋆(ℓ) − ν_⋆(ℓ′)| ≤ C_1′(1+|ℓ|+|ℓ′|)^d|ℓ − ℓ′|.

*Proof.* N_⋆(Λ(R); F; ℓ′) = N_⋆(Λ(R); F + (ℓ − ℓ′); ℓ). Apply Prop 3.1 at level ℓ with u_0 = 0 and u_1 ≡ ℓ − ℓ′
(constant; Remark 3.4), so M = |ℓ − ℓ′| and 1 + |ℓ| + M ≤ 2(1+|ℓ|+|ℓ′|). Then
|a_⋆(R,ℓ) − a_⋆(R,ℓ′)| ≤ E|N_⋆(R,ℓ) − N_⋆(R,ℓ′)|. Divide by R^d and let R → ∞ (Lemma 4.1). ∎

**Lemma 4.4 (positivity at every level, both counts).** For every ℓ ∈ ℝ and ⋆ ∈ {LS, ES}, ν_⋆(ℓ) ≥ c_*(ℓ) > 0.

*Proof.* [LR] Lemma 8.1′ (verified; hypotheses q ∈ L² real, q ≢ 0, F continuous, all implied by (H′)) gives
a_⋆(L,ℓ) ≥ c_*L^d for L ≥ 4. Then use ν_⋆ = sup_L L^{−d}a_⋆(L,ℓ) (Lemma 4.1). ∎

So the plan's alternative ("adapt [RM] Prop 8.1 for ES, or state (a) for LS only") is not needed. [RM] Prop 8.1 (via
[NS16]) gives the LS case independently.

**Proposition 4.5 (uniform sandwich).** There is C_3 = C_3(d, λ_0, Λ_0) such that for every ℓ ∈ ℝ and R ≥ 1,

  R^dν_⋆(ℓ) − C_3(1+|ℓ|)^{d−1}R^{d−1} ≤ a_⋆(R,ℓ) ≤ R^dν_⋆(ℓ).

In particular E N_⋆(R,ℓ) = R^dν_⋆(ℓ) − O(R^{d−1}), uniformly for ℓ in compacts (indeed with the explicit factor
(1+|ℓ|)^{d−1}).

*Proof.* The upper bound is ν_⋆ = sup_R R^{−d}a_⋆(R) (Lemma 4.1).

Lower bound. Fix R ≥ 1 and m ∈ ℕ. Tile Λ(mR) by m^d closed cubes Q_i of side R. A.s. F is ℓ-regular on every Q_i,
stratified by its own faces (Lemma 6.1 of [WN] on each of the countably many strata, as in Cor 6.3(a)).

1. *Decomposition.* Let Y be a component of X_⋆(F) contained in Λ(mR)°. If Y meets no ∂Q_i, then Y is contained in
   ⋃_i Q_i°, a disjoint union of open sets. By connectedness Y ⊂ Q_i° for one i, and Y is then counted by N_⋆(Q_i°;F).
   Otherwise Y meets ∂Q_i for some i. Hence
   N_⋆(Λ(mR)°;F) ≤ Σ_i N_⋆(Q_i°;F) + Σ_i #{components of X_⋆(F) meeting ∂Q_i}.
2. *Components meeting ∂Q.* For a closed cube Q on which F is ℓ-regular, every component of X_⋆(F) meeting ∂Q contains
   a component of X_⋆(F) ∩ Q′ for some facet Q′ (the one through a meeting point). Choosing one facet per component makes
   this map injective, since distinct components are disjoint. So the number is ≤ Σ_{facets Q′} b_0(X_⋆(F) ∩ Q′).
3. *Bounding b_0 on a facet.* [WN] Lemma 5.2(b), unwound from the (d−1)-dimensional closed face Q′, gives
   b_0(X_⋆(F) ∩ Q′) ≤ Σ_{faces f ⊂ Q′, dim f ≥ 2}(d−1−dim f)!#Tan_{v_f}(F;f) + Σ_{edges e ⊂ Q′}(d−2)!(#(e∩{F=ℓ}) + 1).
   For d = 2, Q′ is an edge and the bound is #(e∩{F=ℓ}) + 1.
4. *Expectation.* By [WN] Lemma 7.1 with Φ = F and μ = 0, and since R ≥ 1, the expectation of the right side is at most
   C_3(1+|ℓ|)^{d−1}R^{d−1}.
5. *Limit.* Taking expectations and using stationarity, a_⋆(mR) ≤ m^d a_⋆(R) + m^d C_3(1+|ℓ|)^{d−1}R^{d−1}. Divide by
   (mR)^d and let m → ∞: ν_⋆(ℓ) ≤ R^{−d}a_⋆(R) + C_3(1+|ℓ|)^{d−1}R^{−1}. ∎

## 5. Proof of Theorem S(a)

Fix ⋆ and a level ℓ at which (DC) holds, and let ε ∈ {±1}, c_1 > 0 and δ_0 > 0 be as in Lemma 1.1. Let C_1 be the
constant of Prop 3.1 and C_3 that of Prop 4.5. If Var N_⋆(R,ℓ) = ∞ there is nothing to prove, so assume it is finite.

**Step 0 (parameters).** Let κ ≥ 1, to be fixed in Step 4, and put T := κR. Assume κR ≥ T_0. Set

  s := −ε·sgn(m_T(0))·σ_T,  δ_T := |m_T(0)|σ_T,

so that s m_T(0) = −εδ_T and, by (LF2), λ_*σ_T ≤ δ_T ≤ λ^*σ_T.

**Step 1 (Cameron–Martin).** Let U be an open cube containing Λ(R), E := C²(Ū), and Φ := N_⋆(Λ(R); ·; ℓ) on the
set Reg of functions ℓ-regular on Λ(R), extended by 0 off Reg. Φ is Borel on E: Reg is open in the C¹ topology and
N_⋆ is locally constant on it ([WN] §2), and the C² topology is finer.

A.s. F and F + s m_T belong to Reg (Lemma 3.2(a)). So Corollary 2.3 with φ := s g_T/σ_T² (‖φ‖₂ = 1, q∗φ = s m_T)
gives

  |E N_⋆(Λ(R); F + s m_T; ℓ) − a_⋆(R,ℓ)| ≤ √(e − 1)·√Var N_⋆(R,ℓ).  (5.1)

**Step 2 (the level shift).** Since s m_T(0) = −εδ_T is a constant,
N_⋆(Λ(R); F + s m_T(0); ℓ) = N_⋆(R, ℓ + εδ_T). Write a_⋆(R,ℓ′) = R^dν_⋆(ℓ′) − e(ℓ′), with
0 ≤ e(ℓ′) ≤ C_3(1+|ℓ′|)^{d−1}R^{d−1} (Prop 4.5). If δ_T ≤ min(δ_0, 1), Lemma 1.1 gives

  |a_⋆(R, ℓ+εδ_T) − a_⋆(R,ℓ)| ≥ R^d|ν_⋆(ℓ+εδ_T) − ν_⋆(ℓ)| − max(e(ℓ), e(ℓ+εδ_T)) ≥ c_1λ_*σ_T R^d − C_5R^{d−1},  (5.2)

with C_5 := C_3(2+|ℓ|)^{d−1}.

**Step 3 (flatness).** Apply Prop 3.1 on Λ = Λ(R) with the constant u_0 :≡ s m_T(0) and u_1 := s m_T ∈ C^∞
(Remark 3.4). Since Λ(R) ⊂ {|x|_∞ ≤ R/2} ⊂ {|x|_∞ ≤ T/κ},

  |E N_⋆(Λ(R); F + s m_T; ℓ) − a_⋆(R, ℓ+εδ_T)| ≤ C_1(1+|ℓ|+M_T)^d (3R)^d σ_T η(κ,T).  (5.3)

Here M_T := max(|s m_T(0)|, sup_{Λ(R)}|s m_T|_2). By (LF2), the definition of η and Lemma 1.2, on Λ(R):

- |s m_T| ≤ σ_T(λ^* + η(κ,T));
- |∇(s m_T)| ≤ K(0)‖∇ψ‖_1/(Tσ_T);
- ‖∇²(s m_T)‖ ≤ K(0)Σ_{a,b}‖∂_a∂_bψ‖_1/(T²σ_T).

By (LF1), T²σ_T² ≥ c_0T^{2−α}L(T) → ∞, because α < 2 and t^γL(t) → ∞ for every γ > 0 [BGT87, Prop 1.3.6(v)].
Together with σ_T → 0 (Lemma 1.2), this gives M_T ≤ M_* := 3 + λ^* as soon as T is large and η(κ,T) ≤ 1.

**Step 4 (conclusion).** Put C_6 := 3^dC_1(1+|ℓ|+M_*)^d. By (LF3), fix κ ≥ 1 with
limsup_{T→∞}η(κ,T) < min(1, c_1λ_*/(4C_6)). Then there is R_2 such that for R ≥ R_2 (with T = κR):

- κR ≥ T_0;
- η(κ,κR) ≤ min(1, c_1λ_*/(4C_6));
- δ_{κR} ≤ λ^*σ_{κR} ≤ min(δ_0, 1);
- M_{κR} ≤ M_*.

For such R, (5.1)–(5.3) and the triangle inequality give

  √(e−1)·√Var N_⋆(R,ℓ) ≥ c_1λ_*σ_T R^d − C_5R^{d−1} − C_6σ_T R^d η(κ,T) ≥ (3/4)c_1λ_*σ_{κR}R^d − C_5R^{d−1}.

Since Rσ_{κR} → ∞ (Step 3), there is R_0 ≥ R_2 with C_5R^{d−1} ≤ (1/4)c_1λ_*σ_{κR}R^d and L(κR) ≥ L(R)/2 for
R ≥ R_0 (slow variation). For R ≥ R_0,

  Var N_⋆(R,ℓ) ≥ (c_1λ_*)²/(4(e−1)) · R^{2d}σ²_{κR} ≥ (c_1λ_*)²c_0κ^{−α}/(8(e−1)) · R^{2d−α}L(R). ∎

**Remarks.**

1. *Where α < 2 enters.* Only through Rσ_{κR} → ∞ (the sandwich error R^{d−1} is o(R^dσ_T)) and Tσ_T → ∞ (bounded C²
   norms of the perturbation). For α ≥ 2 the boundary error dominates and the method gives nothing (ledger C18).
2. *Where d enters.* Nowhere, beyond d ≥ 2 in the verified lemmas. In particular the proof is the same for d = 2 and
   d ≥ 3.
3. *On the form of (DC).* For |s| ≤ σ_T the Cameron–Martin cost √(e^{s²/σ_T²} − 1) is ≍ |s|/σ_T. Every term above
   except the boundary error C_5R^{d−1} is linear in |s|.
   - So any shift δ with C/R ≪ δ ≤ λ_*σ_{κR} gives the same bound, provided |ν_⋆(ℓ+εδ) − ν_⋆(ℓ)| ≥ c_1δ for that δ.
   - (DC) guarantees this for all small δ.
   - A weaker condition such as D₊ν_⋆(ℓ) < 0 guarantees it only along a sequence δ_n ↓ 0. It then gives the bound for
     those R for which some δ_n lies in [C/R, λ_*σ_{κR}]. This is every large R if δ_{n+1}/δ_n is bounded below, but
     not in general.
4. *Constants.* c depends on ℓ (through c_1, δ_0, C_5, C_6), on q (through λ_0, Λ_0, K(0)), on ψ, and on the constants
   in (LF).

## 6. Theorem S(b): such levels exist

**Lemma 6.1 (Dini–Zygmund monotonicity lemma).** Let g : [a,b] → ℝ be continuous, and suppose D⁺g(x) ≥ 0 for every
x ∈ [a,b) outside a countable set N. Then g is nondecreasing on [a,b].

*Source.* [Saks37, Ch. VI, §7, pp. 203–204]. Saks gives Dini's theorem with a countable exceptional set, and Zygmund's
extension: if g is continuous on [a,b] and the set of values g takes at the points where D⁺g ≤ 0 contains no
non-degenerate interval, then g is nondecreasing. Lemma 6.1 follows from Zygmund's form applied to g(x) + ηx, η > 0,
whose set of such points lies in N. We give a self-contained proof.

*Proof.* Fix η > 0 and put g_η(x) := g(x) + ηx. Then D⁺g_η = D⁺g + η > 0 on [a,b) ∖ N. It suffices to show that each
g_η is nondecreasing, and then let η ↓ 0.

Suppose g_η(x_1) > g_η(x_2) for some a ≤ x_1 < x_2 ≤ b. The interval (g_η(x_2), g_η(x_1)) is uncountable and g_η(N)
is countable, so choose y in the interval with y ∉ g_η(N). The set {x ∈ [x_1,x_2] : g_η(x) ≥ y} is closed and contains
x_1. Let c be its maximum. Then c < x_2, g_η(c) ≥ y, and g_η < y on (c, x_2].

If g_η(c) > y, continuity would give g_η > y just to the right of c, which is impossible. So g_η(c) = y. Hence c ∉ N,
since y ∉ g_η(N). But g_η(x) − g_η(c) < 0 for x ∈ (c, x_2], so D⁺g_η(c) ≤ 0, contradicting D⁺g_η(c) > 0. ∎

**Proof of Theorem S(b).**

(i) ν_⋆ is locally Lipschitz (Lemma 4.3), positive everywhere (Lemma 4.4), and tends to 0 at ±∞ (Lemma 4.2).

(ii) *Positive measure.* Fix a ∈ ℝ. By (i) there are b > a and b′ < a with ν_⋆(b) < ν_⋆(a) and ν_⋆(b′) < ν_⋆(a).
- ν_⋆ is Lipschitz on [b′, b], hence absolutely continuous and differentiable a.e., with ν_⋆(y) − ν_⋆(x) = ∫_x^y ν_⋆′
  (Lebesgue's theorem for absolutely continuous functions).
- Since ∫_a^b ν_⋆′ < 0, the set {ℓ ∈ (a,b) : ν_⋆′(ℓ) exists and is < 0} has positive measure. Since
  ∫_{b′}^a ν_⋆′ > 0, so does {ℓ ∈ (b′,a) : ν_⋆′(ℓ) exists and is > 0}.
- At a point with ν_⋆′(ℓ) < 0 we have D⁺ν_⋆(ℓ) = ν_⋆′(ℓ) < 0. At a point with ν_⋆′(ℓ) > 0 we have
  D₊ν_⋆(ℓ) = ν_⋆′(ℓ) > 0. In both cases (DC) holds.

(iii) *Uncountability from continuity alone, via Lemma 6.1, as in the plan.*
- If {ℓ ∈ [a,b) : D⁺ν_⋆(ℓ) < 0} were countable, then D⁺ν_⋆ ≥ 0 on [a,b) off a countable set. Lemma 6.1 would make
  ν_⋆ nondecreasing on [a,b], contradicting ν_⋆(b) < ν_⋆(a).
- Likewise, apply Lemma 6.1 to x ↦ ν_⋆(−x) on [−a, −b′], using D⁺[ν_⋆(−·)](x) = −D₋ν_⋆(−x). This shows that
  {ℓ ∈ (b′, a] : D₋ν_⋆(ℓ) > 0} is uncountable.
∎

**Remarks.**

1. The levels of (b) are not explicit. Certifying a specific level would need a monotonicity statement for ν_⋆, of the
   kind proved in the plane for some fields in [BMM20]. We know of none in d ≥ 3.
2. If F is symmetric (always the case here, since F and −F have the same law), then ν_LS is even. At ℓ = 0 this gives
   D⁻ν_LS(0) = −D₊ν_LS(0), so (DC) can hold at the nodal level only if ν_LS has a corner there. This is not expected
   ([BMM22, Remark 2.9] make the same point for differentiable c_LS). So the nodal level of the level-set count is, in
   all likelihood, not covered.

## 7. (LF) for regularly varying kernels, and the example

**(RV).** For |x| ≥ 1, K(x) = |x|^{−α}L(|x|)(Θ(x/|x|) + ε(x)), where:

- α ∈ (0, min(2,d));
- L : [1,∞) → (0,∞) is measurable and slowly varying, i.e. L(λt)/L(t) → 1 as t → ∞ for every λ > 0;
- Θ : S^{d−1} → (0,∞) is continuous;
- ε(x) → 0 as |x| → ∞.

Write Θ_max := max Θ, V(w) := |w|^{−α}Θ(w/|w|) for w ≠ 0 (V ∈ L¹_loc, since α < d), ρ_ψ for a radius with
supp ψ ⊂ B(0,ρ_ψ), U := V∗ψ, and I := ∫Uψ = ∫∫ψ(x)ψ(y)V(x−y)dxdy.

**Proposition 7.1 ((RV) ⟹ (LF)).** Assume (H′) and (RV). Then 0 < I < ∞, 0 < U(0) < ∞, and as T → ∞:

- (i) T^αL(T)^{−1}σ_T² → I;
- (ii) sup_{|z|≤1}|T^αL(T)^{−1}(K∗ψ_T)(Tz) − U(z)| → 0;
- (iii) U is Lipschitz with constant C_U := Θ_max‖∇ψ‖_∞∫_{|w|≤ρ_ψ}|w|^{−α}dw.

Consequently (LF) holds with the α and L of (RV):

- (LF1) with c_0 := I/2;
- (LF2), since m_T(0) → U(0)/I ∈ (0,∞);
- (LF3), since limsup_{T→∞}η(κ,T) ≤ C_U√d/(κI) for κ ≥ √d.

*Proof.* Put τ_T(w) := T^αL(T)^{−1}K(Tw) for w ≠ 0.

*Claim A: τ_T(w) → V(w) for every w ≠ 0.* For T|w| ≥ 1,
τ_T(w) = |w|^{−α}(L(T|w|)/L(T))(Θ(w/|w|) + ε(Tw)), and L(T|w|)/L(T) → 1.

*Claim B: for every D ≥ 1 and δ ∈ (0, d−α) there are C_B, T_B with |τ_T(w)| ≤ C_B|w|^{−α−δ} for 0 < |w| ≤ D and
T ≥ T_B.* Potter's theorem [BGT87, Thm 1.5.6(i)] gives X ≥ 1 with L(y)/L(x) ≤ 2max((y/x)^δ, (x/y)^δ) for x, y ≥ X.
Take X_1 ≥ X with |ε(x)| ≤ Θ_max for |x| ≥ X_1, and let T ≥ X_1.

- If T|w| ≥ X_1, then |τ_T(w)| ≤ |w|^{−α}·2max(|w|^δ, |w|^{−δ})·2Θ_max ≤ 4Θ_maxD^{2δ}|w|^{−α−δ}.
- If T|w| < X_1, then |K(Tw)| ≤ K(0) and |w|^{−α−δ} > (T/X_1)^{α+δ}. So
  |τ_T(w)| ≤ K(0)X_1^{α+δ}T^{−δ}L(T)^{−1}|w|^{−α−δ}. By Potter with x = X and y = T, L(T) ≥ L(X)(X/T)^δ/2, so
  T^{−δ}/L(T) ≤ 2/(X^δL(X)).

*(i).* Changing variables, T^αL(T)^{−1}σ_T² = ∫∫ψ(x)ψ(y)τ_T(x−y)dxdy. The integrand converges for x ≠ y (Claim A) and
is dominated by C_Bψ(x)ψ(y)|x−y|^{−α−δ}, with D = 2ρ_ψ (Claim B). This bound is integrable since α + δ < d. Dominated
convergence gives the limit I, finite by the same bound and positive since V > 0, ψ ≥ 0 and ∫ψ = 1.

*(ii).* Put u_T(z) := T^αL(T)^{−1}(K∗ψ_T)(Tz) = ∫τ_T(w)ψ(z−w)dw. For |z| ≤ 1 the integrand is supported in
|w| ≤ 1 + ρ_ψ, so dominated convergence (Claim B with D = 1 + ρ_ψ) gives u_T(z) → U(z) pointwise. The u_T are
equi-Lipschitz on {|z| ≤ 1} for T ≥ T_B: |∇u_T(z)| ≤ ‖∇ψ‖_∞C_B∫_{|w|≤1+ρ_ψ}|w|^{−α−δ}dw. Pointwise convergence of
equi-Lipschitz functions on a compact set is uniform.

*(iii).* ∇U(z) = ∫V(w)∇ψ(z−w)dw, so |∇U(z)| ≤ ‖∇ψ‖_∞Θ_max∫_{B(z,ρ_ψ)}|w|^{−α}dw. Moreover
∫_{B(z,ρ)}|w|^{−α} ≤ ∫_{B(0,ρ)}|w|^{−α}: the sets B(z,ρ)∖B(0,ρ) and B(0,ρ)∖B(z,ρ) have equal measure, and
|w|^{−α} ≤ ρ^{−α} on the first and > ρ^{−α} on the second. Also U(0) = ∫V(−y)ψ(y)dy ∈ (0,∞).

*Consequences.* Let I_T := T^αL(T)^{−1}σ_T². Then m_T(Tz) = u_T(z)/I_T.

- (LF1) holds for T large, since I_T → I.
- (LF2): m_T(0) = u_T(0)/I_T → U(0)/I. Take λ_* := U(0)/(2I) and λ^* := 2U(0)/I.
- (LF3): for |x|_∞ ≤ T/κ with κ ≥ √d, z := x/T has |z| ≤ √d/κ ≤ 1, and
  |m_T(x) − m_T(0)| ≤ (|U(z) − U(0)| + 2sup_{|z′|≤1}|u_T − U|)/I_T. The limsup of the right side as T → ∞ is at most
  C_U√d/(κI). ∎

*Remark.* No isotropy is needed: Θ is any positive continuous function on the sphere. The only use of α < 2 here is
that (LF) asks for it; Prop 7.1(i)–(iii) hold for every α ∈ (0,d).

**Proposition 7.2 (the example).** Let d ≥ 2, q(x) := ⟨x⟩^{−β} := (1+|x|²)^{−β/2}, and d/2 < β < d/2 + 1.

- (i) |∂^αq(x)| ≤ C_α⟨x⟩^{−β−|α|} for every multi-index α. In particular q ∈ C^∞ satisfies (H′) in every order, and the
  hypotheses of [LR] Corollary LR hold for every k ≥ 1.
- (ii) K(x)|x|^{2β−d} = J(|x|), where J(r) := ∫(r^{−2} + |e_1+w|²)^{−β/2}(r^{−2} + |w|²)^{−β/2}dw. J is nondecreasing,
  and J(r) ↑ c_{d,β} := ∫|e_1+w|^{−β}|w|^{−β}dw ∈ (0,∞) as r → ∞. So (RV) holds with α = 2β − d ∈ (0,2), L ≡ 1,
  Θ ≡ c_{d,β}, and ε(x) = J(|x|) − c_{d,β}. Note α < d, because β < d/2 + 1 ≤ d.
- (iii) (S) holds: the support of |q̂|²dξ contains a non-empty open set.

*Proof.*

(i) By induction, ∂^α⟨x⟩^{−β} = P_α(x)⟨x⟩^{−β−2|α|}, with P_α a polynomial of degree ≤ |α|. Indeed,
∂_j(P⟨x⟩^{−γ}) = ((∂_jP)⟨x⟩² − γx_jP)⟨x⟩^{−γ−2}, and the bracket has degree ≤ deg P + 1. Since |P_α(x)| ≤ C⟨x⟩^{|α|},
the bound follows, and ⟨x⟩ ≍ 1 + |x|.

(ii) For x ≠ 0, substitute z = |x|w in K(x) = ∫⟨x+z⟩^{−β}⟨z⟩^{−β}dz, and use ⟨|x|v⟩ = |x|(|x|^{−2} + |v|²)^{1/2}. This
gives K(x) = |x|^{d−2β}∫(|x|^{−2} + |x/|x| + w|²)^{−β/2}(|x|^{−2} + |w|²)^{−β/2}dw. By rotation invariance the
integral depends only on |x|, and equals J(|x|).
- The integrand increases as r = |x| increases, to |e_1+w|^{−β}|w|^{−β}. Monotone convergence gives J(r) ↑ c_{d,β}.
- c_{d,β} < ∞: near w = 0 and w = −e_1 the singularities |w|^{−β} are integrable since β < d. At infinity the
  integrand is ≤ C|w|^{−2β}, integrable since 2β > d.

(iii) By (i) and [LR] Corollary LR (verified), q̂ has a continuous representative g on ℝ^d∖{0} with g ≢ 0. Then {g ≠ 0}
is a non-empty open set on which |q̂|² > 0 a.e., so it lies in the support of |q̂|²dξ. ∎

## 8. Theorem S(c): the matching upper bound

**Cited theorem ([BMM25, Theorem 4, "Variance upper bound"]).** *Suppose Assumption 1 holds and let ℓ ∈ ℝ and
⋆ ∈ {ES, LS}. Then there exists c > 0 such that, for all R ≥ 1, Var[N_⋆(R)] ≤ cR^d∫_{Λ_{2R}}K̃(x)dx, where
K̃(x) = sup_{y:|y−x|≤1}|K(y)|.*

Here N_⋆(R) counts the components contained in Λ_R = [−R/2, R/2]^d, i.e. our N_⋆(R,ℓ). [BMM25, Assumption 1]
("General conditions on the field") reads:

1. f is C³-smooth almost surely;
2. as |x| → ∞, max_{|α|≤2}∂^αK(x) → 0;
3. the support of the spectral measure μ contains either (i) an open set, or (ii) a scaled sphere a𝕊^{d−1} for some
   a > 0.

**Cited corollary ([BMM25, Corollary 2(1)]).** *Suppose Assumption 1 holds, let ℓ ∈ ℝ and ⋆ ∈ {ES, LS}. If f is
regularly varying with index β ∈ (0,d) and remainder L, there exists a c > 0 such that, for all R ≥ 1,
Var[N_⋆(R)] ≤ cR^{2d−β}L(R).*

"Regularly varying with index β and remainder L" is defined in [BMM25, §1.2.1] as K(x) = |x|^{−β}L(|x|) with L slowly
varying. This is a radial condition.

**Proposition 8.1.** Assume (H′₄), i.e. (H′) with q ∈ C⁴ and the decay bound for |α| ≤ 4. Assume also (S) and (RV).
Then for every ℓ and ⋆ there are C and R_0 with Var N_⋆(R,ℓ) ≤ CR^{2d−α}L(R) for R ≥ R_0. If K is radial and
positive (as for the example, a convolution of positive functions), this is [BMM25, Corollary 2(1)] verbatim, with
remainder L̄(r) := r^αK(re_1) > 0.

*Proof.* We check Assumption 1 for f = F.

- (1) Under (H′₄), ∂^αq ∈ L² for |α| ≤ 4. The proof of [LR] Lemma 4.1′(b), run with one more derivative, gives C³
  paths. This is the same remark as for [WN] Cor B.
- (2) ∂^αK = (∂^αq)∗q̃ for |α| ≤ 3 (Prop 2.1(i), with φ := q̃). So
  |∂^αK(x)| ≤ A²P(x) with P(x) := ∫(1+|x−y|)^{−β}(1+|y|)^{−β}dy. Split ℝ^d into {|y| ≥ |x|/2} and
  {|x−y| ≥ |x|/2}, which cover ℝ^d. On the first, Cauchy–Schwarz bounds the integral by
  ‖(1+|·|)^{−β}‖₂·(∫_{|y|≥|x|/2}(1+|y|)^{−2β}dy)^{1/2} → 0, and the second is symmetric. So ∂^αK → 0 for |α| ≤ 2.
- (3)(i) is (S). The spectral measure of F is (2π)^{−d}|q̂|²dξ; a different normalisation of the Fourier transform
  dilates it, which does not affect "contains an open set".

*Radial case.* For radial K, Θ is constant (let r → ∞ in Θ(ŵ) + ε(rŵ) = Θ(e_1) + ε(re_1)). So
L̄(r) := r^αK(re_1) satisfies L̄(r)/(ΘL(r)) → 1. Hence L̄ is slowly varying, K(x) = |x|^{−α}L̄(|x|) for x ≠ 0, and
Corollary 2(1) applies with L̄ ~ ΘL.

*General case.* By (RV) there is r_1 ≥ 1 with |K(y)| ≤ 2Θ_max|y|^{−α}L(|y|) for |y| ≥ r_1.
- For |x| ≥ r_1 + 2, K̃(x) ≤ 2Θ_max(|x|−1)^{−α}sup_{|t−|x||≤1}L(t) ≤ C|x|^{−α}L(|x|). This uses the uniform convergence
  theorem [BGT87, Thm 1.2.1] (sup_{λ∈[1/2,2]}|L(λt)/L(t) − 1| → 0, for measurable L) for large |x|, and enlarges r_1 if
  necessary.
- K̃ ≤ K(0) everywhere.
- Hence ∫_{Λ_{2R}}K̃ ≤ ∫_{|x|≤√dR}K̃ ≤ C + C|S^{d−1}|∫_{r_1+2}^{√dR}t^{d−1−α}L(t)dt.
- By Karamata's theorem [BGT87, Prop 1.5.8], since d−1−α > −1, the integral is ~ (√dR)^{d−α}L(√dR)/(d−α), and
  L(√dR) ~ L(R).
- Since R^{d−α}L(R) → ∞, the constant term is absorbed for R ≥ R_0.
Then [BMM25, Theorem 4] gives Var N_⋆(R,ℓ) ≤ cR^d·C′R^{d−α}L(R). ∎

**Proof of Theorem S(c) and (d).**

- (c): by Prop 7.1, (RV) implies (LF) with the same α and L. So Theorem S(a) gives the lower bound
  cR^{2d−α}L(R) at every (DC) level, and Prop 8.1 gives the upper bound. By (b), the (DC) levels include positive-measure
  sets in every half-line.
- (d): by Prop 7.2, the example satisfies (H′₄) (indeed every order), (S), and (RV) with α = 2β − d and L ≡ 1. Its K is
  radial, so [BMM25, Corollary 2(1)] applies directly. Hence Var N_⋆(R,ℓ) ≍ R^{2d−(2β−d)} = R^{3d−2β} at every (DC)
  level. ∎

*Remark (why not quote Corollary 2(1) for all of (c)).* For a non-radial K, "K(x) = |x|^{−β}L(|x|)" fails as written.
The proof of Corollary 2(1) (Theorem 4 plus Karamata) goes through unchanged, which is what Prop 8.1 records.

*Remark (the [BMM25] restatement of [BMM22]).* [BMM25, §1.2.1] recalls the planar lower bound of [BMM22] as
"Var[N_⋆(R)] ≥ cR^{2−β}L(R)". With β the decay index of K in d = 2, the order proved in [BMM22] is R²g(1/R) ≍ R^{4−β}
(up to L). The displayed exponent 2−β is a typo for 4−β = 2d−β.

## 9. The case d = 2, and what is not reached

**d = 2.** Theorem S holds verbatim for d = 2: no step uses d ≥ 3. Compare [BMM22, Theorem 2.7]. Its hypotheses are:

- [BMM22, Assumption 2.1]: f is C³, normalised by Var f = 1 and Cov∇f = cI_2 (a linear change of variables achieves
  this, turning rectangles into parallelograms); ∂^αK → 0 for |α| ≤ 2; ∇²f(0) and (f(x), f(0), ∇f(x), ∇f(0)), x ≠ 0,
  are non-degenerate.
- [BMM22, Assumption 2.5]: a spectral density ρ on a neighbourhood V of 0 with inf_V ρ > 0.
- Case (2): g(r) := inf_{B(2r)}ρ → ∞ as r → 0.

At levels where c_⋆ has "a positive lower Dini derivative … (or a negative upper Dini derivative)", it gives
fluctuations of order at least R√g(1/R) on rectangles D_R, hence Var ≥ cR²g(1/R). By the Abel–Tauberian correspondence
of [BMM22, Remark 2.10], ρ(ξ) ≍ |ξ|^{α−2} near 0 corresponds to K ≍ |x|^{−α}. Then R²g(1/R) ≍ R^{4−α}, the order of
Theorem S(a).

For the example in d = 2 (1 < β < 2): q̂(ξ) ≍ |ξ|^{β−2} near 0, so ρ ≍ |ξ|^{2β−4}. Then [BMM22, Theorem 2.7(2)] applies
and gives R^{6−2β} = R^{3d−2β}. Explicit levels come from [BMM18, Corollary 1.19] (|ℓ| > √2/χ), as the N225 sheet
already records under item (8).

So for d = 2 we claim nothing substantially new. The differences are technical:

- the hypothesis is the physical-space (LF), which holds for every (RV) kernel including anisotropic ones (Prop 7.1),
  whereas [BMM22] need a spectral density bounded below near 0 and blowing up there;
- F only needs to be C² (q ∈ C³) for (a)–(b);
- the proof uses first moments only;
- on the other hand, the conclusion is weaker: a variance bound rather than a fluctuation (anti-concentration) bound.

**Not reached.**

1. *α ≥ 2* (possible for d ≥ 3 with 2 ≤ α < d). Prop 7.1(i) holds for every α ∈ (0,d), so σ_T² ≍ T^{−α}L(T). The
   level-shift effect R^dσ_{κR} ≍ R^{d−α/2}L(R)^{1/2} is then at most of the order R^{d−1}L(R)^{1/2}. The boundary error
   R^{d−1} of Prop 4.5 is no longer negligible, and the argument gives nothing. Here only the upper bound R^{2d−α}
   [BMM25] and the volume-order lower bound of N225 item (8) are known. (Plan, "Rejected" item 3.)
2. *Levels where (DC) fails*, for instance (presumably) the nodal level of the level-set count (§6, Remark 2). The
   method needs a linear change of ν_⋆; a quadratic one is not enough, as noted in [BMM22, §2.3].
3. *Explicit levels in d ≥ 3.* (b) gives positive-measure sets of levels in every half-line but certifies no specific
   level. An analogue of [BMM18, Corollary 1.19] (negative upper right Dini derivative at high levels, via a Kac–Rice
   count of local maxima) in d ≥ 3 would certify explicit levels. We did not attempt it.
4. *Balls and other domains.* Prop 3.1 and Prop 4.5 are written for cubes. For the ball one would combine the ball
   versions of the stratified Morse lemmas (N225 item (8), [LR] §8) with a ball sandwich. Not claimed.
5. *Fluctuation bounds* in the sense of [BMM22] (anti-concentration at scale R^{d−α/2}): not claimed.

## 10. Literature and novelty

**Verbatim quotes.**

1. [BMM22] (arXiv:1908.10708), last paragraph of §2 (§2.3, "Outline of the method"):
   "We also believe that this method could be useful to prove fluctuations bounds on other 'non-local' (or even
   'local') geometric functionals of Gaussian fields, and in principle works equally well for Gaussian fields in higher
   dimensions or on manifolds."
2. [McA26] (arXiv:2601.04002), §1.1:
   "For fields with slower covariance decay (i.e., long-range dependence), precise asymptotics have not been established,
   but lower and upper bounds are known. Specifically if K(x) ∼ |x|^{−α} for some α ∈ (0,d) as |x| → ∞ and some
   additional regularity assumptions hold, then [6, 8] there exist c_2 > c_1 > 0 such that
   c_1R^{2d−α} ≤ Var[Φ(Λ_R,ℓ)] ≤ c_2R^{2d−α} for all R ≥ 1. The upper bound here is valid for all ℓ, while the lower
   bound requires some condition which should hold for generic ℓ."
   In the source the two citations are the keys bmm22 and bmm24b, i.e. [BMM22] (planar) and [BMM25].
3. [McA26b] (Ann. Appl. Probab. 2026, arXiv:2403.03033), §1:
   "upper and lower variance bounds of the conjectured order have been established for the component count of smooth
   fields [8, 10]". Its reference list identifies [8] as [BMM22], "Fluctuations of the number of excursion sets of
   planar Gaussian fields", and [10] as [BMM25]. The same paper poses, as its Question 3, the analogous question for the
   unbounded excursion component.
4. [BMM25, §1.2.1]: "Outside of the short-range correlated fields covered by the result in [7], the existing
   second-order results are limited to variance bounds which are mostly sub-optimal and apply only to planar fields."

**Searches done** (21 December 2026):

- Web search, "variance number of excursion set components lower bound long-range dependence Gaussian field dimension
  d≥3 R^{2d-alpha}". Hits: [McA26], [BMM25], the CLT paper [BMM24], [BMM22]. No lower bound in d ≥ 3.
- Web search, "fluctuations number of connected components level sets Gaussian fields higher dimensions regularly
  varying covariance super-volume variance 2025 2026 arXiv". Hits: [BMM25] (version dated 24 August 2026), [McA26b],
  [McA26]. None proves a super-volume lower bound in d ≥ 3; [McA26b] states it as a question for a related functional.
- Read in source form: [BMM22], [BMM25], [McA26], [McA26b]. We checked their statements of the d-dimensional lower
  bound; each cites the planar [BMM22].
- The bibliography of the N225 sheet (Sod16, MRV23, Ale96, BMM24, BMM22, BMM25, BMM20, BMM18, McA26, MV20, HLR24,
  MM25, NS20, Pri26, DST, NS09) was already screened for item (8). The sheet's "What remains" records that R^{2d−α} is
  known as a lower bound only in the plane.
- Not searched: MathSciNet and zbMATH (no access), theses, and conference proceedings.

**Verdict.**

- d = 2: KNOWN, essentially. [BMM22, Theorem 2.7(2)], with [BMM18, Corollary 1.19] for explicit levels, gives
  R^{4−α}-type lower bounds; §9 lists the minor differences.
- d ≥ 3: NEW AS FAR AS WE CAN TELL. We found no written proof of Var N_⋆ ≥ cR^{2d−α} (or of any super-volume lower
  bound) for these counts in d ≥ 3.

**Novelty caveat, stated plainly.** The result is expected, and specialists may regard it as known:

- [BMM22] say their method should work in higher dimensions;
- [McA26] and [McA26b] state the d-dimensional two-sided bound as established, citing only the planar [BMM22] for the
  lower half;
- the strategy (shift the level by an approximately constant Cameron–Martin vector, then use the Dini condition) is that
  of [BMM22].

What this file adds is the following:

- a complete proof in every dimension, with a different and shorter mechanism: the Hammersley–Chapman–Robbins form of
  the Cameron–Martin bound plus a first-moment path sensitivity bound, replacing Chatterjee's lemma and second moments
  of critical points;
- local Lipschitz continuity, Gaussian decay and positivity at every level of ν_⋆ in d dimensions, which make (DC) hold
  on positive-measure sets of levels in every half-line;
- a physical-space low-frequency hypothesis that covers anisotropic regularly varying kernels;
- the white-noise class under (H′) (q ∈ C³, β > d/2) instead of C³ fields with spectral-density hypotheses.

A referee could reasonably call the d ≥ 3 statement a routine extension of [BMM22]. The sheet text below says so.

## 11. Steps an auditor should attack hardest

1. **The Cameron–Martin step (Prop 2.2, Cor 2.3, Step 1 of §5).**
   - Is Φ = N_⋆(Λ(R);·)1_Reg Borel on C²(Ū)?
   - Is F + s m_T in Reg a.s., so that Φ(F + s m_T) is the count?
   - Is the identity Cov(∂^αF(x), W(φ)) = ∂^α(q∗φ)(x) correct for |α| ≤ 2?
   - Is the case split Var = ∞ / Var < ∞ legitimate?
   The blind reconstruction should rebuild Cor 2.3 first (plan, Note 3).
2. **Genericity with χ ≡ 0 (Lemma 3.2).**
   - Check that [WN] Corollary 6.3 really allows χ ≡ 0 and a non-centred Φ = F + u_0, or use Remark 3.4 (Φ = F at the
     level ℓ − c), which covers every use in §§4–5.
   - Check that vertex events have k(v) ≠ 0 and are handled by [WN] Lemma 5.4 (m = 0).
3. **Deterministic counting (Step 2 of §3).**
   - At an event time θ_i, are all level-ℓ stratified critical points of γ_{θ_i} in Λ events? (Yes, by the definition of
     𝓔.)
   - Does Lemma 5.4's κ_0 interact with the neighbouring constancy intervals correctly?
4. **The sandwich (Prop 4.5).**
   - The decomposition of components of Λ(mR)° into those inside one tile and those meeting a tile boundary.
   - The injectivity of "component meeting ∂Q ↦ component of X ∩ facet".
   - The factorials (d−1−k)! when [WN] Lemma 5.2(b) is unwound from a facet.
   - Simultaneous ℓ-regularity on all tiles.
5. **Order of choices in §5, Step 4.** C_6 depends on M_* = 3 + λ^*, not on κ. κ is then fixed by (LF3), and R_2, R_0
   afterwards. Check that there is no circularity, and that η(κ,T) ≤ 1 is ensured before M_T ≤ M_* is used.
6. **Prop 7.1.**
   - Potter's bound for measurable slowly varying L, and the case T|w| < X_1 in Claim B.
   - Uniform convergence on |z| ≤ 1 via equi-Lipschitz bounds.
   - That (LF2) needs U(0) > 0, which needs Θ > 0.
7. **The reading of (DC).** The task says "a sign-definite one-sided Dini derivative". We require D⁺ < 0, D₊ > 0,
   D⁻ < 0 or D₋ > 0, and explain what weaker readings give (§5, Remark 3).
8. **(c) hypotheses.**
   - C³ paths from q ∈ C⁴ via [LR] Lemma 4.1′(b) with one more derivative.
   - ∂^αK → 0.
   - The spectral-support condition through [LR] Corollary LR for the example.
   - Karamata and the uniform convergence theorem for K̃.
9. **Novelty.** Look for a d ≥ 3 super-volume lower bound in print (theses, recent arXiv), and decide whether [McA26]
   intends its sentence to cover d ≥ 3 with a proof we missed.
10. **Remark 1.3** (the plan's (LF) fails for the example). This is not used, but the claim should be checked if the
    sheet repeats it.

## 12. Proposed text for the N225 sheet

(Item number left as (N); to be inserted after item (8) and its credit paragraph.)

```latex
\begin{quote}
\textbf{Partial result (Q2, long-range white-noise fields in every dimension): variance of order $R^{2d-\alpha}$ at generic levels.}

Let $d\ge2$ and $F=q*W$ with $q$ as in (8) (that is, $q\in C^3$ real, $q\not\equiv0$, $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for $|\alpha|\le3$,
$\beta>d/2$; the hypothesis on $\tilde q$ is not needed here). Let $K=q*\check q$ be the covariance, and assume that
$K(x)=|x|^{-\alpha}L(|x|)\bigl(\Theta(x/|x|)+o(1)\bigr)$ as $|x|\to\infty$, where $0<\alpha<\min(2,d)$, $L$ is slowly varying and $\Theta>0$ is
continuous on the sphere. Let $\nu_\star(\ell):=\lim_{R\to\infty}R^{-d}\,\mathbb E N_\star(R)$ be the mean number of components per unit volume.
\begin{itemize}
\item[(N)] \emph{Super-volume lower bound at generic levels.} $\nu_\star$ is locally Lipschitz, positive at every level, and tends to $0$ at
$\pm\infty$. At every level $\ell$ where $\nu_\star$ has a strictly signed one-sided Dini derivative ($D^+\nu_\star(\ell)<0$,
$D_+\nu_\star(\ell)>0$, $D^-\nu_\star(\ell)<0$ or $D_-\nu_\star(\ell)>0$) there are $c>0$ and $R_0$ with
$\operatorname{Var}N_\star(R)\ge cR^{2d-\alpha}L(R)$ for $R\ge R_0$. These levels include sets of positive measure in every half-line.
If moreover $q\in C^4$ with the same decay for $|\alpha|\le4$ and the support of the spectral measure contains an open set, then
$\operatorname{Var}N_\star(R)\asymp R^{2d-\alpha}L(R)$ at these levels.
\end{itemize}
For $q=(1+|x|^2)^{-\beta/2}$ with $d/2<\beta<d/2+1$ this gives $\operatorname{Var}N_\star(R)\asymp R^{3d-2\beta}$ at these levels, for both counts.
More generally, the lower bound holds under a low-frequency hypothesis: with $\psi_T=T^{-d}\psi(\cdot/T)$ a fixed bump at scale $T$ and
$\sigma_T^2=\iint\psi_T(x)\psi_T(y)K(x-y)\,dx\,dy$, one needs $\sigma_T^2\ge c_0T^{-\alpha}L(T)$ with $\alpha<2$, and that
$K*\psi_T/\sigma_T^2$ be bounded away from $0$ and $\infty$ at the origin and almost constant on $\{|x|_\infty\le T/\kappa\}$ for large $\kappa$.
\end{quote}

\noindent\emph{Proof in brief of (N).}
\begin{itemize}
\item \emph{Cameron--Martin.} The Cameron--Martin space of $q*W$ is $\{q*\varphi:\varphi\in L^2\}$. For $\varphi\in L^2$ and every functional
$\Phi\ge0$ of the field, $|\mathbb E\Phi(F+q*\varphi)-\mathbb E\Phi(F)|\le\sqrt{\operatorname{Var}\Phi(F)}\,\sqrt{e^{\|\varphi\|_2^2}-1}$
(a Hammersley--Chapman--Robbins inequality). With $\varphi$ proportional to $\check q*\psi_T$, $T=\kappa R$, the shift $q*\varphi$ is
$\sigma_T K*\psi_T/\sigma_T^2$, almost a constant $\pm\delta_T$ with $\delta_T\asymp\sigma_T$ on the cube, at the cost $\|\varphi\|_2=1$.
\item \emph{Sensitivity.} For deterministic $C^3$ perturbations $u_0,u_1$ with bounded $C^2$ norms,
$\mathbb E|N_\star(F+u_1)-N_\star(F+u_0)|\le CR^d\sup|u_1-u_0|$. Every change of the count along $u_0+\theta(u_1-u_0)$ happens at a
stratified critical point at level $\ell$, in the bulk or on a boundary face, and these are counted by Kac--Rice. The ingredients are those
of (3): genericity, the stratified Morse lemmas of \cite{BMM25}, and the multi-point jump lemma.
\item \emph{Mean count.} $R^d\nu_\star(\ell)-C(1+|\ell|)^{d-1}R^{d-1}\le\mathbb EN_\star(R)\le R^d\nu_\star(\ell)$ for all $\ell$
(superadditivity and a tiling), $\nu_\star$ is locally Lipschitz (sensitivity with constant shifts), positive (the support-theorem gain
of (8)), and has Gaussian decay (Kac--Rice).
\item \emph{Conclusion.} The shift changes the mean count by at least $cR^d\delta_T-CR^{d-1}-\varepsilon_\kappa R^d\sigma_T\ge c'R^d\sigma_T$,
where $\varepsilon_\kappa\to0$ as $\kappa\to\infty$ (of order $1/\kappa$ for the kernels above). This uses the Dini condition, a large
$\kappa$, and $R^{d-1}=o(R^d\sigma_T)$, which is where $\alpha<2$ is used. Hence
$\operatorname{Var}N_\star(R)\ge cR^{2d}\sigma_{\kappa R}^2\ge cR^{2d-\alpha}L(R)$. The levels exist by Lebesgue's theorem for the
Lipschitz function $\nu_\star$ (or by the Dini--Zygmund lemma). The upper bound is \cite[Theorem~4]{BMM25} with Karamata's theorem.
\end{itemize}

\noindent\emph{Novelty and credit for (N).}
\begin{itemize}
\item For $d\ge3$, (N) is new as far as we can tell: we found no written proof of a super-volume lower bound for these counts in $d\ge3$.
It is, however, expected. \cite[\S2.3]{BMM22} write that their method ``in principle works equally well for Gaussian fields in higher
dimensions'', and \cite[\S1.1]{McA26} states $c_1R^{2d-\alpha}\le\operatorname{Var}\le c_2R^{2d-\alpha}$ in every dimension, citing
\cite{BMM22,BMM25}, whose lower bound is planar. The strategy (shift the level by an almost constant Cameron--Martin vector, and use a
non-zero Dini derivative of the mean count) is that of \cite{BMM22}; the first-moment mechanism above replaces their total-variation
argument and second-moment bounds.
\item In the plane, (N) is essentially \cite[Theorem~2.7]{BMM22} (with \cite[Corollary~1.19]{BMM18} for explicit levels); our hypothesis is
stated in physical space and covers non-isotropic kernels, but our conclusion is a variance bound rather than a fluctuation bound.
\item Not covered: $\alpha\ge2$, levels where every one-sided Dini derivative of $\nu_\star$ fails the sign condition (presumably the nodal
level of $N_{\mathrm{LS}}$), explicit levels in $d\ge3$, and balls.
\end{itemize}
```

Proposed change to "What remains", third bullet: "For long-range white-noise fields, the order of the variance. By (N) it
is R^{2d−α}L(R) at levels where ν_⋆ has a strictly signed one-sided Dini derivative, when α < 2. Open: α ≥ 2, where only
(8) and the upper bound of [BMM25, Corollary 2] are known; the remaining levels, including the nodal level of the
level-set count; and explicit levels in d ≥ 3."

Proposed audit-record addition: "item (N): \texttt{targets/longrange-variance-order/AUDIT.md}".

## 13. References

- [WN] `targets/whitenoise-variance-lower/constructor_A.md`, version 2 (verified; AUDIT.md: VERIFIED, N225 items (3)–(4)).
- [LR] `targets/whitenoise-longrange/constructor_A.md` (verified; AUDIT.md: VERIFIED, N225 item (8)).
- [RM] `targets/rm-lower-tail/constructor_A.md` (verified).
- [AW09] J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley, 2009 (Kac–Rice,
  Theorem 6.2).
- [BGT87] N. H. Bingham, C. M. Goldie, J. L. Teugels, *Regular Variation*, Cambridge Univ. Press, 1987 (Thm 1.2.1
  uniform convergence; Prop 1.3.6; Thm 1.5.6 Potter; Prop 1.5.8 and Thm 1.5.11 Karamata).
- [BMM18] D. Beliaev, M. McAuley, S. Muirhead, *On the number of excursion sets of planar Gaussian fields*, Probab.
  Theory Related Fields 178 (2020), 655–698 (arXiv 2018).
- [BMM20] D. Beliaev, M. McAuley, S. Muirhead, *Smoothness and monotonicity of the excursion set density of planar
  Gaussian fields*, Electron. J. Probab. 25 (2020); arXiv:1905.09759.
- [BMM22] D. Beliaev, M. McAuley, S. Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian
  fields*, Probab. Math. Phys. 3 (2022), 105–144; arXiv:1908.10708.
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of
  Gaussian fields*, Ann. Probab. 52 (2024), 882–922.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of
  Gaussian fields and applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 713–745; arXiv:2303.07823.
  Numbering as in the arXiv v2 source (October 2025), where each environment is numbered consecutively:
  - Assumption 1, "General conditions on the field";
  - Theorem 4, "Variance upper bound", and Corollary 2;
  - Lemma 2, "Change near critical points";
  - Lemma 12, the isotopy lemma of the topological section (no critical points along g + th ⟹ constant count).
- [Bog98] V. I. Bogachev, *Gaussian Measures*, Amer. Math. Soc., 1998.
- [CR51] D. G. Chapman, H. Robbins, *Minimum variance estimation without regularity assumptions*, Ann. Math. Statist.
  22 (1951), 581–586.
- [Ham50] J. M. Hammersley, *On estimating restricted parameters*, J. Roy. Statist. Soc. Ser. B 12 (1950), 192–240.
- [McA26] M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*,
  arXiv:2601.04002 (2026).
- [McA26b] M. McAuley, *Three central limit theorems for the unbounded excursion component of a Gaussian field*, Ann.
  Appl. Probab. (2026); arXiv:2403.03033.
- [NS16] F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of
  zero sets of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016), 205–278.
- [Saks37] S. Saks, *Theory of the Integral*, 2nd ed., Monografie Matematyczne 7, Warsaw, 1937, Ch. VI §7, pp. 203–204
  (Dini's theorem with a countable exceptional set; Zygmund's lemma).
