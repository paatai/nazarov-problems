Curated by Paata Ivanisvili

# Blind reconstruction A — target `longrange-variance-order` (problem N225)

Role: BLIND RECONSTRUCTOR, **level 1** (statements only, from `blind_statements_A.md`; no lemma statements of the target were seen).
Started 2026-12-21 10:10 PT. All times are Pacific (from `TZ=America/Los_Angeles date`).

## Verdicts

| Claim | Verdict | Main route (own proof unless an import is named) |
|---|---|---|
| P1 | **VALID** | Superadditivity over sub-boxes (limit = sup, upper bound); every component contains a "tangency point" (F = ℓ, ∇F ∥ e₁), counted by a Kac–Rice upper bound with Gaussian decay in ℓ (finiteness, decay, ℓ-uniform constants); Cameron–Martin shift plus Anderson's inequality and density of the Cameron–Martin space (positivity); path-jump lemma plus a Kac–Rice crossing count for the path F − t(ℓ′ − ℓ) (local Lipschitz); a face recursion for components meeting internal facets (the R^{d−1} defect). |
| P2 | **VALID** | Gaussian regression F = F^⊥ + Z m_T, Z = ∫Fψ_T; Cameron–Martin identity E[N·(e^{tZ−t²σ²/2} − 1)] = E N(F + tσ_T²m_T) − E N(F); Cauchy–Schwarz; the shift tσ_T²m_T is a constant level shift a ≍ σ_T plus an error w with sup|w| ≤ |a|η on the box (LF3), whose effect is bounded by the path-jump lemma and a Kac–Rice crossing count O(|a|ηR^d); the constant shift is handled exactly by P1 (mean R^dν(ℓ − a) up to O(R^{d−1})) and (DC). α < 2 is used to make |a|R^d ≍ R^{d−α/2}L^{1/2} beat the boundary defect R^{d−1}, and to make the first two derivatives of w small. |
| P3 | **VALID** | P1: ν is locally Lipschitz, hence absolutely continuous, positive, and tends to 0 at ±∞; so ∫_a^b ν′ = ν(b) − ν(a) < 0 for large b (and > 0 on (b′, a) for b′ ≪ a). |
| P4 | **VALID** | Scaling u = x/T in σ_T² and K∗ψ_T; uniform convergence theorem and Potter bounds for L; dominated convergence (α < d); continuity of J_Θ(z) = ∫|z − u|^{−α}Θ(·)ψ(u)du for (LF3). Limit T^αL(T)^{−1}σ_T² → ∫∫ψ(u)ψ(v)|u − v|^{−α}Θ((u − v)/|u − v|) du dv ∈ (0, ∞). |
| P5 | **VALID** | BMM25 (arXiv:2303.07823v2) Theorem 4, whose Assumption 1 is checked, plus K̃(x) ≤ C|x|^{−α}L(|x|) (uniform convergence theorem) and Karamata's theorem. BMM25 Corollary 2(1) is not applicable as stated (it needs K = |x|^{−β}L(|x|) exactly, with no angular factor), so the computation is done here. |
| P6 | **VALID** | K(x)|x|^{2β−d} → ∫|e + w|^{−β}|w|^{−β}dw by monotone convergence (RV with Θ constant, L ≡ 1, α = 2β − d ∈ (0, 2)); q̂ > 0 off the origin from the Gamma-function subordination formula (S); symbol estimates (H′) with |α| ≤ 4. |
| P7 | **first sentence: VALID (with precisions); second sentence: VALID for fields on ℝ^d as far as my searches can tell, INVALID as literally worded ("any field")** | BMM22 (arXiv:1908.10708v2) Theorem 2.7 is the planar analogue of P2 under a spectral hypothesis (density bounded below near 0, blowing up), with the same four one-sided Dini conditions as (DC); upper bounds are BMM25. In d ≥ 3, for continuous fields only attributions without proof were found (McA26 §1.1, MM25 §1.3, a remark in BMM22). But McAuley–Muirhead (arXiv:2501.14707, Theorem 1.4, v1 Jan 2025) prove Var ∼ βµ′(ℓ)²R^{d+2} = R^{2d−α}, α = d − 2, for the lattice Gaussian free field in d ≥ 3. See §9. |

## 0. Reading record

- Read: `targets/longrange-variance-order/blind_statements_A.md` (my brief) and `targets/ROLES.md`; the N225 sheet
  `problems/N225-large-components-and-component-count-variance-fo/problem.tex` (whole) and, in the N095 sheet, items (11), (12) and (20)
  with the proof summary of (11); in the verified records: `targets/whitenoise-longrange/AUDIT.md`, §§2–4.6 of
  `targets/whitenoise-longrange/blind_reconstruction_A.md` (called **LRB** below), and in
  `targets/whitenoise-variance-lower/`: `AUDIT.md` (verdict lines only) and §§3–4 of `blind_reconstruction_A.md` (called **SRB** below).
  I did not open `targets/rm-lower-tail/` beyond its file list (not needed).
- Literature downloaded to `/tmp/lro_blindA/` (never into the repository): BMM25 = arXiv:2303.07823**v2** (dated October 10, 2025),
  BMM24 = arXiv:2205.09085v2, BMM18 = arXiv:1807.10209, BMM20 = arXiv:1905.09759, McAuley arXiv:2601.04002v2, McAuley–Muirhead
  arXiv:2501.14707v2; further items are listed in §9.
- Not opened: any other file of `targets/longrange-variance-order/`, the folders `algebraic-upper-tail`, `algebraic-variance-limit`,
  `fiid-o2`, any `*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`; no git command of any kind was run.

## 1. Conventions

- F(x) = W(q(x − ·)), K(x) = E F(x)F(0) = ∫q(x + z)q(z)dz, which is even and |K(x)| ≤ K(0) (Cauchy–Schwarz). f̂(ξ) = ∫f e^{−iξ·x}dx;
  K̂ = |q̂|², and σ_T² = ‖ψ_T ∗ q̃‖₂² = (2π)^{−d}∫|ψ̂(Tξ)|²|q̂(ξ)|²dξ.
- Λ(R) = [−R/2, R/2]^d, a closed box stratified by its open faces of all dimensions (strata). For a closed set X and an open bounded D,
  "components of X contained in D" are those meeting D but not ∂D. For g ∈ C(ℝ^d): X_ES(g) = {g ≥ ℓ}, X_LS(g) = {g = ℓ};
  N_⋆(D, g) = number of components of X_⋆(g) contained in D; N_⋆(R, ℓ) = N_⋆(Λ(R)°, F) at level ℓ.
- For g ∈ C¹ and the box B, a **stratified critical point at level ℓ** is x ∈ B in a stratum S with g(x) = ℓ and ∇_S g(x) = 0
  (a vertex v counts if g(v) = ℓ). For a path g_t = G + s + tw (t ∈ [0, 1]) a **crossing** is a pair (t, x) with x a stratified critical
  point of g_t at level ℓ. Ξ(x) := max_{|β| ≤ 2}(|∂^β s(x)| + |∂^β w(x)|).
- The verified records use the box (−R, R)^d; everything below is applied to translates of Λ(R) = their box with R/2, which changes
  nothing (their statements are for an arbitrary closed coordinate box; their constants are uniform in R ≥ 1 or in the side length,
  as said where used).

## 2. Imported results (exact statements and hypothesis checks)

**From the verified record of N225 item (8)** (`targets/whitenoise-longrange/`, blind reconstruction A, verified by the coordinator on
2026-12-21 09:02 PT; setting exactly (H′), β > d/2):
- **I1 = LRB Lemma 4.1 (regularity).** "F has a version which is C² and whose second derivatives are γ-Hölder on every unit cube for every
  γ < 1. For |α| ≤ 2, ∂^αF(x) = W((∂^αq)(x − ·)); the γ-Hölder seminorm of ∇²F on a unit cube Q and sup_Q |∂^αF| have finite moments of
  all orders, bounded independently of Q." Hypothesis: (H′) (the proof uses only ∂^αq ∈ L², |α| ≤ 3). Same argument with one more
  derivative: if q ∈ C⁴ with ∂^αq ∈ L² for |α| ≤ 4, F has a C³ version (used in P5).
- **I2 = LRB Lemma 4.2 (non-degeneracy).** "(a) For distinct x_1, …, x_n the Gaussian vector (∂^αF(x_k))_{k≤n, |α|≤2} is non-degenerate.
  (b) For every r > 0 there is θ(r) > 0 such that Cov(F(x), ∇F(x), F(y), ∇F(y)) ≥ θ(r)I whenever |x − y| ≥ r; and
  Σ₀ := Cov((F, ∇F, ∇²F)(x)) is positive definite." Hypothesis: q ∈ L² with ∂^αq ∈ L² (|α| ≤ 3), q ≢ 0: holds under (H′).
  The proof also gives ∂^αK(h) = ⟨(∂^αq)(· + h), q⟩ → 0 as |h| → ∞ for |α| ≤ 2 (and for |α| ≤ 3 when ∂^αq ∈ L², |α| ≤ 3).
- Consequence: F satisfies SRB's (H1)–(H2) (stated next), with constants uniform on ℝ^d by stationarity.

**From the verified record of N225 items (3)–(4)** (`targets/whitenoise-variance-lower/`, blind reconstruction A = SRB, verified
2026-12-21 05:28 PT). SRB §4 works with "a centred Gaussian field G on ℝ^d with C² paths such that (H1) for some fixed
γ ∈ (2d/(2d+1), 1), a.s. ∇²G is γ-Hölder on every compact set; (H2) on every compact set, Cov((G, ∇G, ∇²G)(x)) ≥ cI; and on every
compact subset of {(x, y) : x ≠ y}, Cov(G(x), ∇G(x), G(y), ∇G(y)) ≥ cI", with deterministic s, w ∈ C^∞ and g_t := G + s + tw, and a
closed box B. By I1–I2, G = F satisfies (H1)–(H2) under (H′); LRB Lemma 4.7 records the same check.
- **I3 = SRB Lemma 4.1 (Bulinskaya, Hölder version).** "Let D ⊂ ℝ^k be open and Ψ : D → ℝ^n a random field with continuous paths such
  that, for every compact K ⊂ D, (i) for z ∈ K, Ψ(z) has a density bounded by C_K, and (ii) a.s. Ψ is α-Hölder on K, where αn > k. Then
  a.s. Ψ has no zero in D."
- **I4 = SRB Lemma 4.2 (genericity of affine paths).** Under (H1)–(H2), almost surely: (G0) g_0 and g_1 have no stratified critical point
  at level ℓ in B; (G1) at every crossing (t, x), x ∈ S, dim S = m: w(x) ≠ 0, det ∇²_S g_t(x) ≠ 0 (if m ≥ 1), and ∂_k g_t(x) ≠ 0 for every
  coordinate direction e_k normal to S; (G2) no two crossings with x ≠ x′ have the same t; (G3) the set of crossings is finite;
  (G4) every critical point of g_0 (and of G) is non-degenerate.
- **I5 = SRB Lemma 4.3(a) (path-jump lemma).** "Let g, w ∈ C²(ℝ^d), g_t = g + tw, and assume (G0)–(G3) (with the full (G1)). Then for
  ⋆ ∈ {ES, LS}: N_⋆(g_1) − N_⋆(g_0) = Σ_c ε_c over the crossings c, with ε_c ∈ {−1, 0, 1}; in particular
  |N_⋆(g_1) − N_⋆(g_0)| ≤ #crossings." (N_⋆ for the open box B°.) SRB proves it from BMM25's isotopy lemma and its "change near critical
  points" lemma, which in the version I read (arXiv:2303.07823v2) are **Lemma 12** and **Lemma 2** (SRB quotes them as Lemmas 4.1
  and 2.2 of another version; the wording is identical: Lemma 12: g, h ∈ C²(U), g_t = g + th without stratified critical points in B at
  level ℓ for all t ∈ [0, 1] ⇒ a stratified isotopy and N_⋆(B, g_t, ℓ) constant; Lemma 2: at a non-degenerate stratified critical point
  at level ℓ the counts after ∓δh, h ∈ C²_c(W), h(x) > 0, are k, k′ with |k − k′| ≤ 1). Hypotheses are (G0)–(G3), supplied by I4.
  Independent backup: **LRB Lemma 4.8(a)** proves the same with |ε_c| ≤ 4 by its own isotopy/local-change lemmas (no BMM25). Only "some
  constant bound per crossing" is used below; I write the constant as J ∈ {1, 4}.
- **I6 = SRB Lemma 4.4 (Kac–Rice upper bound via the area formula).** "Let D ⊂ ℝ^k be open, Ψ : D → ℝ^k a.s. C¹, Y : D → ℝ^p a.s.
  continuous, with (Ψ(z), DΨ(z), Y(z)) jointly Gaussian (any mean) and Ψ(z) non-degenerate for each z. Let y₀ ∈ ℝ^k and O ⊂ ℝ^p open,
  and assume that a.s. every z ∈ D with Ψ(z) = y₀ and Y(z) ∈ O has det DΨ(z) ≠ 0. Put 𝔍(z, y) := E[|det DΨ(z)|1_O(Y(z)) | Ψ(z) = y]
  p_{Ψ(z)}(y). Then for every ε₀ > 0, E #{z ∈ D : Ψ(z) = y₀, Y(z) ∈ O} ≤ ∫_D sup_{|y − y₀| ≤ ε₀} 𝔍(z, y) dz." (Mark Y omitted when
  not needed: p = 0.)
- **I7 = SRB Lemma 4.6, first step.** "By Lemma 4.1 applied to (∇F, F − ℓ) on ℝ^d (C¹, d < d + 1), a.s. F has no critical point at level
  ℓ in ℝ^d." Also the cylinder lemma **LRB Lemma 4.4(d)**: "Let u ∈ C¹ near x, u(x) = ℓ, κ := |∇u(x)| > 0, e := ∇u(x)/κ, and let ρ > 0 be
  such that |∇u − ∇u(x)| ≤ κ/4 on B(x, 4ρ). Put W := {x + y + τe : y ⊥ e, |y| < ρ, |τ| < 2ρ}. Then … {u ≥ ℓ} ∩ W̄ and {u = ℓ} ∩ W̄ are
  connected and non-empty", and in its proof {u ≥ ℓ} ∩ W̄ = {τ ≥ τ*(y)}, {u = ℓ} ∩ W̄ = {τ = τ*(y)} (a C¹ graph). It is a statement in
  ℝ^d and applies verbatim in any affine subspace (used in §3.3 for faces).
- **I8 = LRB Lemma 4.4(a).** "Let X ⊂ ℝ^d be closed and D open and bounded. A component C of X is contained in D iff C is a component of
  X ∩ D̄ and C ∩ ∂D = ∅." (Also valid inside an affine subspace with relative topology; same proof.)

**Published and standard results.**
- **I9 (BMM25 = arXiv:2303.07823v2, dated October 10, 2025).** Setting: f a smooth stationary centred Gaussian field on ℝ^d,
  K(x) = E[f(0)f(x)] = ∫e^{it·x}µ(dt). "Assumption 1. (1) f is C³-smooth almost surely; (2) As |x| → ∞, max_{|α|≤2} ∂^αK(x) → 0;
  (3) The support of the spectral measure µ contains either (i) an open set, or (ii) a scaled sphere aS^{d−1}." N_⋆(R) = N_⋆(Λ_R),
  Λ_R = [−R/2, R/2]^d, components "contained in D (i.e. which intersect D but not its boundary)". "**Theorem 4** (Variance upper bound).
  Suppose Assumption 1 holds and let ℓ ∈ ℝ and ⋆ ∈ {ES, LS}. Then there exists a c > 0 such that, for all R ≥ 1,
  Var[N_⋆(R)] ≤ cR^d ∫_{Λ_{2R}} K̃(x)dx, where K̃(x) = sup_{y:|y−x|≤1}|K(y)|." Corollary 2(1) there assumes "K(x) = |x|^{−β}L(|x|)"
  exactly, which (RV) does not give (angular factor Θ + ε), so I do not use it.
- **I10 (regular variation; Bingham–Goldie–Teugels 1987).** L measurable, positive, L(λx)/L(x) → 1 for every λ > 0. (UCT, Theorem 1.2.1)
  the convergence is uniform for λ in compact subsets of (0, ∞); hence L is locally bounded on [X, ∞) for X large. (Potter, Theorem
  1.5.6(i)) for A > 1, δ > 0 there is X(A, δ) with L(y)/L(x) ≤ A max((y/x)^δ, (y/x)^{−δ}) for x, y ≥ X. (Proposition 1.3.6(v))
  x^δL(x) → ∞ and x^{−δ}L(x) → 0 for every δ > 0. (Karamata, Proposition 1.5.8) if L is locally bounded on [X, ∞) and ρ > −1, then
  ∫_X^x t^ρL(t)dt ∼ x^{ρ+1}L(x)/(ρ + 1).
- **I11 (Lebesgue/Saks).** A Lipschitz function on [a, b] is absolutely continuous, differentiable almost everywhere, and
  g(b) − g(a) = ∫_a^b g′ (Saks, *Theory of the Integral*, Ch. IV, §7 and Ch. VII; or any real-analysis text).
- **I12 (Gaussian facts).** (i) Regression: if (X, V) is jointly Gaussian and V non-degenerate, X − E[X | V] is independent of V and
  E[X | V] is linear in V. (ii) Anderson's inequality: for a centred Gaussian measure µ on a separable Banach space E and a symmetric
  convex Borel set A, µ(A + x) ≤ µ(A) for every x ∈ E. (iii) The law of a random element of a separable metric space gives full mass to
  its (closed) support, so the support is non-empty. (iv) Hahn–Banach and the Riesz representation of C(K)*. (v) Hadamard's inequality
  and Gaussian moments: for a k × k Gaussian matrix M with entries of mean ≤ m and variance ≤ s², E|det M| ≤ C_k(m + s)^k.
- **Measurability.** For a bounded open U ⊃ B, the set A_ℓ of g ∈ C¹(Ū) without stratified critical points at level ℓ in B is open,
  and g ↦ N_⋆(B°, g) is locally constant on it (BMM25 v2 Lemma 1, "Stability away from critical points", or I5 applied to
  g + t(g′ − g)). So N_⋆ is Borel on A_ℓ; every random C² field used below lies in A_ℓ almost surely (I4 (G0)), so all counts are
  random variables (the verified records treat this as standard too).

## 3. P1 — VALID

Throughout, (H′) holds; constants C, c depend only on d and q unless said otherwise.

### 3.1 A Kac–Rice crossing bound with sup|w| only (Lemma K)

**Lemma K.** Let G = F, let s, w ∈ C^∞ be deterministic, g_t = F + s + tw, B a closed coordinate box, S a stratum of B of dimension
m ≥ 1. Then E #{crossings in [0, 1] × S} ≤ C_K ∫_S |w(x)|(1 + |ℓ| + Ξ(x))^m dv_S(x), and E #{crossings at a vertex v} ≤ C_K|w(v)|,
where C_K depends only on d and q.

*Proof.* This is SRB Corollary 4.5(b) with the factor ψ̄ = |w| + |∇w| replaced by |w|; I re-derive it from I6. Identify S with an open
subset of ℝ^m and apply I6 on D = (0, 1) × S (a.s. no crossing at t ∈ {0, 1} by (G0)) with Ψ(t, x) = (∇_S g_t(x), g_t(x)) ∈ ℝ^{m+1},
y₀ = (0, ℓ), no mark. Ψ is a.s. C¹; Ψ(t, x) = (∇_S F(x), F(x)) + deterministic is non-degenerate (I2(a)); at a zero of Ψ − y₀ the Jacobian
matrix [[∇_S w, ∇²_S g_t], [w, (∇_S g_t)ᵀ]] has determinant ±w(x)det ∇²_S g_t(x) ≠ 0 a.s. by (G1). Given Ψ(t, x) = y = (y′, y″), the last
row of DΨ is (w(x), y′ᵀ); expanding along it and using Hadamard,
|det DΨ| ≤ (|w(x)| + m|y′||∇_S w(x)|)(1 + ‖∇²_S g_t(x)‖)^m. For |y − y₀| ≤ ε₀ ≤ 1 we have |y′| ≤ ε₀, |y″| ≤ |ℓ| + 1. By I12(i) and
stationarity, given Ψ = y, ∇²F(x) is Gaussian with mean linear in (y′ − ∇_S s − t∇_S w, y″ − s − tw)(x) (fixed coefficients) and covariance
≤ Var ∇²F(0); so E[(1 + ‖∇²_S g_t‖)^m | Ψ = y] ≤ C(1 + |ℓ| + Ξ(x))^m, and p_{Ψ(t,x)}(y) ≤ (2π)^{−(m+1)/2}det Cov((∇_S F, F)(0))^{−1/2} ≤ C.
Hence E #{crossings in (0,1) × S} ≤ C ∫_S (|w| + mε₀|∇w|)(1 + |ℓ| + Ξ)^m dv_S for every ε₀ ∈ (0, 1]. The left side does not depend on ε₀
and the integral of |∇w|(1 + Ξ)^m over the bounded S is finite; let ε₀ → 0. Vertex: a crossing at v forces
F(v) ∈ ℓ − s(v) − [0, 1]w(v), of probability ≤ C|w(v)|, and by (G0) there is at most one (t ↦ g_t(v) is affine). ∎

For the top stratum S = B° (m = d) the same proof applies with ∇_S = ∇. Summing over the strata of a box of side R ≥ 1 (there are
2^{d−m}C(d, m) strata of dimension m, each of m-volume R^m):

  E #crossings ≤ 3^d C_K (1 + |ℓ| + sup_B Ξ)^d · sup_B |w| · R^d.   (3.1)

### 3.2 Superadditivity: the limit exists and equals the supremum; E N ≤ R^dν

Let 0 < R ≤ R′ and n := ⌊R′/R⌋. The box Λ(nR) ⊂ Λ(R′) is tiled by n^d translates z + Λ(R); their interiors are disjoint open sets
inside Λ(R′)°. A component of X_⋆ contained in z + Λ(R)° is contained in Λ(R′)°, and components contained in different open sub-boxes are
different. Hence N_⋆(R′, ℓ) ≥ Σ_z N_⋆(z + Λ(R)°, F), and by stationarity E N_⋆(R′, ℓ) ≥ n^d E N_⋆(R, ℓ) ≥ (R′/R − 1)^d E N_⋆(R, ℓ).
Therefore liminf_{R′→∞} R′^{−d}E N_⋆(R′, ℓ) ≥ R^{−d}E N_⋆(R, ℓ) for every R > 0, i.e.

  liminf_{R→∞} R^{−d}E N_⋆(R, ℓ) ≥ sup_{R>0} R^{−d}E N_⋆(R, ℓ) ≥ limsup_{R→∞} R^{−d}E N_⋆(R, ℓ).

So the limit ν_⋆(ℓ) exists in [0, ∞] and equals sup_{R>0} = sup_{R≥1} (the limit is ≥ sup_{R≥1} ≥ limsup). In particular
E N_⋆(R, ℓ) ≤ R^dν_⋆(ℓ) for every R > 0.

### 3.3 Tangency points: finiteness and decay in ℓ (Lemma T)

Let A be an affine subspace of dimension k ≥ 1 parallel to coordinate directions e_{i_1}, …, e_{i_k}; write i := i_1 and, for x ∈ A,
Ψ_A(x) := (F(x), ∂_{i_2}F(x), …, ∂_{i_k}F(x)) ∈ ℝ^k (for k = 1, Ψ_A = F), y₀ := (ℓ, 0, …, 0). Put X_A := {x ∈ A : F(x) = ℓ} (LS) or
{x ∈ A : F(x) ≥ ℓ} (ES).

**Lemma T.** (a) Almost surely F|_A has no critical point at level ℓ, and every x ∈ A with Ψ_A(x) = y₀ has det D_AΨ_A(x) ≠ 0.
(b) For every bounded relatively open P ⊂ A, E #{x ∈ P : Ψ_A(x) = y₀} ≤ ρ_k(ℓ) vol_k(P), where
ρ_k(ℓ) := C(2 + |ℓ|)^k exp(−(|ℓ| − 1)_+²/(2λ_k)) with C, λ_k depending only on d, q (so sup_ℓ ρ_k < ∞ and ρ_k(ℓ) → 0 as |ℓ| → ∞).
(c) Almost surely, for every bounded relatively open P ⊂ A, every component of X_A contained in P contains a point x ∈ P with
Ψ_A(x) = y₀ (for k = 1: a zero of F − ℓ), and distinct components contain distinct such points.

*Proof.* (a) First claim: I3 for x ↦ (∇_A F(x), F(x) − ℓ) ∈ ℝ^{k+1} on A ≅ ℝ^k (C¹, density bounded by I2(a) and stationarity).
For k = 1 the second claim is the first. For k ≥ 2: at a zero, ∇_A F(x) = ∂_iF(x)e_i with ∂_iF(x) ≠ 0. If D_AΨ_A(x)u = 0 for a unit
u ∈ span(e_{i_1}, …, e_{i_k}), the first row gives ∂_iF(x)u_i = 0, so u_i = 0, and the other rows give (∇²_A F(x)u)_{i_j} = 0, j ≥ 2.
So (x, u) is a zero of Φ(x, u) := (F(x) − ℓ, (∂_{i_j}F(x))_{j≥2}, ((∇²F(x)u)_{i_j})_{j≥2}) ∈ ℝ^{2k−1}, u in the unit sphere of
span(e_{i_2}, …, e_{i_k}) (dimension k − 2; for k = 2 it is {±e_{i_2}}). In finitely many smooth charts of that sphere, Φ is γ-Hölder on
a domain of dimension 2k − 2 (I1), and γ(2k − 1) > 2k − 2 for γ close to 1. Its Gaussian part is L_u(F, ∇F, ∇²F)(x) with
L_u(f, p, H) = (f, (p_{i_j})_{j≥2}, ((Hu)_{i_j})_{j≥2}), which is onto with a right inverse bounded uniformly in u: for a target
(b, c, v) with v ∈ span(e_{i_2}, …, e_{i_k}) take f = b, p = Σ c_j e_{i_j}, and H := uvᵀ + vuᵀ − (u·v)uuᵀ, so Hu = v. With Σ₀ > 0 (I2(b))
the density of Φ(x, u) is bounded uniformly, and I3 gives no zero a.s.
(b) Apply I6 on D = P with Ψ = Ψ_A, ε₀ = 1, no mark; (a) supplies the non-degeneracy hypothesis. By stationarity 𝔍(x, y) does not depend
on x. Ψ_A(x) has a non-degenerate covariance Σ_k (I2(a)), so p(y) ≤ (2π)^{−k/2}(det Σ_k)^{−1/2}exp(−|y|²/(2λ_k)), λ_k = λ_max(Σ_k), and
|y| ≥ (|ℓ| − 1)_+ when |y − y₀| ≤ 1. Given Ψ_A = y, the entries of D_AΨ_A (rows ∇_AF, ∇_A∂_{i_j}F) are Gaussian with means linear in y and
bounded variances (I12(i)), so E[|det D_AΨ_A| | Ψ_A = y] ≤ C(1 + |y|)^k ≤ C(2 + |ℓ|)^k (I12(v)).
(c) Work on the full-measure event of (a). k = 1: a component of X_A contained in the open segment P is (LS) a point of {F = ℓ}, or
(ES) a closed interval whose endpoints are zeros of F − ℓ. k ≥ 2, LS: a component Γ ⊂ P of X_A is compact; let x* ∈ Γ maximize x_i over Γ.
By I7 (cylinder lemma in A, u = F|_A, ∇_AF(x*) ≠ 0), near x* the set {F|_A = ℓ} is a connected C¹ graph through x*, contained in Γ; x_i
restricted to this hypersurface has a local maximum at x*, so e_i is normal to it at x*, i.e. ∂_{i_j}F(x*) = 0 for j ≥ 2: Ψ_A(x*) = y₀.
ES: a component C ⊂ P of X_A is compact; let x* ∈ C maximize x_i over C. Points of C with F > ℓ are relative interior points of C (a small
ball of A around them lies in {F ≥ ℓ} and is connected to them), and a relative interior point cannot maximize x_i; so F(x*) = ℓ. By I7,
near x*, {F|_A ≥ ℓ} ∩ W̄ = {τ ≥ τ*(y)} is connected and contains x*, hence lies in C, and its boundary piece {F|_A = ℓ} ∩ W̄ lies in C; x*
maximizes x_i on that piece, so again Ψ_A(x*) = y₀. Distinct components are disjoint. ∎

**Finiteness and decay.** With A = ℝ^d (k = d), P = Λ(R)°: N_⋆(R, ℓ) ≤ #{x ∈ Λ(R)° : Ψ(x) = y₀} a.s. by Lemma T(c), so
E N_⋆(R, ℓ) ≤ ρ_d(ℓ)R^d and, by §3.2, ν_⋆(ℓ) ≤ ρ_d(ℓ). Hence ν_⋆(ℓ) < ∞, sup_ℓ ν_⋆(ℓ) < ∞, and ν_⋆(ℓ) → 0 as |ℓ| → ∞.

### 3.4 Positivity

Let B̄ = B̄(0, 1/4) ⊂ Λ(1)° and H := {q ∗ g : g ∈ L²} (the Cameron–Martin space: for g ∈ L², Z_g := W(g) satisfies
Cov(F(x), Z_g) = (q ∗ g)(x)).
- *H is dense in C(B̄).* If a finite signed measure µ on B̄ annihilates H, then φ_µ(y) := ∫q(x − y)dµ(x) satisfies ⟨φ_µ, g⟩ = 0 for all
  g ∈ L², so φ_µ = 0 in L² (φ_µ ∈ L² by Minkowski). Its Fourier transform is φ̂_µ(ξ) = µ̂(ξ)q̂(−ξ), so µ̂ = 0 a.e. on {q̂(−·) ≠ 0}, a set of
  positive measure (‖q̂‖₂ > 0). µ̂ is real-analytic (µ has compact support), so µ̂ ≡ 0 and µ = 0. By Hahn–Banach and Riesz (I12(iv)),
  H|_{B̄} is dense in C(B̄).
- *Small balls.* Let µ_F be the law of F|_{B̄} on the separable Banach space C(B̄) (centred Gaussian). Its support is non-empty (I12(iii));
  for x₀ in it and ε > 0, µ_F(x₀ + εU) > 0 (U the open unit ball), and by Anderson (I12(ii)) µ_F(εU) ≥ µ_F(x₀ + εU) > 0.
- *Shift.* For h = q ∗ g ∈ H, g ≠ 0: F = F^⊥ + Z_g h/‖g‖² with F^⊥ := F − Z_g h/‖g‖² independent of Z_g (I12(i)); hence
  F − h = F^⊥ + (Z_g − ‖g‖²)h/‖g‖², and since N(−‖g‖², ‖g‖²) and N(0, ‖g‖²) are equivalent laws, P(sup_{B̄}|F − h| < ε) > 0 iff
  P(sup_{B̄}|F| < ε) > 0 (Fubini over the independent pair). So P(sup_{B̄}|F − h| < ε) > 0 for every h ∈ H and ε > 0.
- Take φ(x) := ℓ + 2 − 64|x|² (so φ(0) = ℓ + 2 and φ = ℓ − 2 on |x| = 1/4), h ∈ H with sup_{B̄}|h − φ| < 1/2, and the event
  E := {sup_{B̄}|F − h| < 1/2}, P(E) > 0. On E: F(0) > ℓ + 1 and F < ℓ − 1 on the sphere |x| = 1/4. The component C of {F ≥ ℓ} containing
  0 is connected and misses that sphere, so C ⊂ B(0, 1/4) ⊂ Λ(1)°: N_ES(1, ℓ) ≥ 1. C is compact, non-empty and ≠ ℝ^d, so it has a boundary
  point x, and F(x) = ℓ (a point of C with F > ℓ is interior); the component of {F = ℓ} through x misses the sphere, so it lies in
  B(0, 1/4): N_LS(1, ℓ) ≥ 1.
Hence E N_⋆(1, ℓ) ≥ P(E) > 0 and ν_⋆(ℓ) ≥ E N_⋆(1, ℓ) > 0 by §3.2.

### 3.5 Local Lipschitz continuity

Let ℓ < ℓ′ ≤ ℓ + 1 and R ≥ 1. Since {F ≥ ℓ′} = {F − (ℓ′ − ℓ) ≥ ℓ} and {F = ℓ′} = {F − (ℓ′ − ℓ) = ℓ}, N_⋆(R, ℓ′) is the level-ℓ count of
g_1 for the path g_t := F + t w, w :≡ −(ℓ′ − ℓ) (s ≡ 0), on B = Λ(R). By I4 the path satisfies (G0)–(G4) a.s.; by I5,
|N_⋆(R, ℓ′) − N_⋆(R, ℓ)| ≤ J · #crossings; by (3.1) with sup|w| = ℓ′ − ℓ and Ξ ≤ 1,

  |E N_⋆(R, ℓ′) − E N_⋆(R, ℓ)| ≤ J 3^d C_K (2 + |ℓ|)^d (ℓ′ − ℓ) R^d.

Divide by R^d and let R → ∞: |ν_⋆(ℓ′) − ν_⋆(ℓ)| ≤ J3^dC_K(2 + |ℓ|)^d|ℓ′ − ℓ| for |ℓ′ − ℓ| ≤ 1. So ν_⋆ is Lipschitz on every bounded interval.

### 3.6 The boundary defect: E N_⋆(R, ℓ) ≥ R^dν_⋆(ℓ) − C R^{d−1}, C independent of ℓ

For a closed coordinate k-box P (side s, affine span A) put M_⋆(P) := number of components of X_A ∩ P (k ≥ 1), M_⋆(vertex) := 1.

*Recursion (a.s.).* k = 1: LS, X_A ∩ P is a finite set of zeros of F − ℓ (they are simple by Lemma T(a), hence isolated); ES, X_A ∩ P is a
finite union of closed intervals, each of which except the leftmost starts at a zero of F − ℓ; so M_⋆(P) ≤ 1 + #{zeros of F − ℓ in P}.
k ≥ 2: a component of X_A ∩ P either lies in the relative interior P° — then by I8 (in A) it is a component of X_A contained in P°, and by
Lemma T(c) it contains its own point of {Ψ_A = y₀} ∩ P° — or it meets a facet Q of P, and then it contains the whole component of
X_A ∩ Q (= X_{A_Q} ∩ Q) through a point of the intersection; distinct components of X_A ∩ P are disjoint, so these assignments are
injective. Hence M_⋆(P) ≤ #{x ∈ P° : Ψ_A(x) = y₀} + Σ_{facets Q} M_⋆(Q).

*Expectation.* Unrolling the recursion (Lemma T(b) for the interior terms, the case k = 1 at the bottom),
E M_⋆(P) ≤ Σ_{j=1}^{k} (k − j)! f_j(k)(1 + ρ̄)(1 + s)^j, where f_j(k) = 2^{k−j}C(k, j) is the number of j-faces of a k-box, (k − j)! the
number of chains of successive facets from P down to a given j-face, and ρ̄ := max_j sup_ℓ ρ_j(ℓ) < ∞. So E M_⋆(P) ≤ C_M(1 + s)^{k} with
C_M independent of ℓ.

*Decomposition.* Let n ≥ 1 and tile Λ(nR) by n^d translates z + Λ(R). A component of X_⋆ contained in Λ(nR)° either avoids the d(n − 1)
internal facets P_{j,i} := Λ(nR) ∩ {x_j = −nR/2 + iR} (i = 1, …, n − 1) — then it is connected, avoids all these hyperplanes, and lies in
one open sub-box, as a component of X_⋆ contained in it — or it meets some P_{j,i} and then contains a component of X_⋆ ∩ P_{j,i}
(injectively, as above). So N_⋆(nR, ℓ) ≤ Σ_z N_⋆(z + Λ(R)°, F) + Σ_{j,i} M_⋆(P_{j,i}), and by stationarity, for nR ≥ 1,

  E N_⋆(nR, ℓ) ≤ n^d E N_⋆(R, ℓ) + d(n − 1)C_M(2nR)^{d−1}.

Divide by (nR)^d and let n → ∞ (§3.2): ν_⋆(ℓ) ≤ R^{−d}E N_⋆(R, ℓ) + 2^{d−1}dC_M/R. So for all R > 0 and all ℓ,

  R^dν_⋆(ℓ) − C_B R^{d−1} ≤ E N_⋆(R, ℓ) ≤ R^dν_⋆(ℓ),   C_B := 2^{d−1}dC_M independent of ℓ and R.

This implies the bound of P1 with C(1 + |ℓ|)^{d−1}, C = C_B. **P1 is VALID.**

## 4. P2 — VALID

Assume (H′), (LF) and (DC) at ℓ; fix ⋆. Write N := N_⋆(R, ℓ) and N(g) for the level-ℓ count of g in Λ(R)°. If E N² = ∞ there is
nothing to prove; assume E N² < ∞.

*Step 1 (Dini condition, uniform form).* There are c_D > 0, δ_D > 0 and a sign σ ∈ {±1} such that
|ν(ℓ − a) − ν(ℓ)| ≥ c_D|a| for all a with σa ∈ (0, δ_D). Indeed, D⁺ν(ℓ) < 0 means limsup_{δ↓0}(ν(ℓ + δ) − ν(ℓ))/δ < −2c_D for some
c_D > 0, so ν(ℓ + δ) − ν(ℓ) ≤ −c_Dδ for small δ > 0 (take a = −δ); D₊ν(ℓ) > 0 gives ν(ℓ + δ) − ν(ℓ) ≥ c_Dδ (a = −δ); D⁻ν(ℓ) < 0 gives
ν(ℓ − δ) − ν(ℓ) ≥ c_Dδ (a = δ); D₋ν(ℓ) > 0 gives ν(ℓ − δ) − ν(ℓ) ≤ −c_Dδ (a = δ). (All four are finite by P1, which is not even needed.)

*Step 2 (decomposition and Cameron–Martin identity).* Let T ≥ T₀ and Z := ∫F(x)ψ_T(x)dx. Then Z = W(ψ_T ∗ q̃) (W commutes with the
L²-valued Bochner integral x ↦ ψ_T(x)q(x − ·); the pathwise integral is the L² limit of Riemann sums), Var Z = σ_T² > 0 (LF1), and
Cov(F(x), Z) = (K ∗ ψ_T)(x) = σ_T²m_T(x); m_T ∈ C^∞ because K is bounded and continuous. Put F^⊥ := F − Zm_T: a C² Gaussian field
independent of Z (I12(i)). For t ∈ ℝ and Y_t := e^{tZ − t²σ_T²/2} − 1 (E Y_t = 0, Var Y_t = e^{t²σ_T²} − 1), Fubini over the independent
pair (F^⊥, Z) and φ_{σ²}(z − tσ²)/φ_{σ²}(z) = e^{tz − t²σ²/2} (φ_{σ²} the N(0, σ²) density) give, for the non-negative functional N,

  E N(F + tσ_T²m_T) = E[N(F)e^{tZ − t²σ_T²/2}],  hence  E[N·Y_t] = E N(F + tσ_T²m_T) − E N(F),

and by Cauchy–Schwarz, (E[N·Y_t])² ≤ Var N · (e^{t²σ_T²} − 1).

*Step 3 (choice of the shift).* Put a := σσ_T|m_T(0)| (so σa > 0) and t := a/(σ_T²m_T(0)); then t²σ_T² = 1, Var Y_t = e − 1 < 2, and
tσ_T²m_T = a h̄ with h̄ := m_T/m_T(0), h̄(0) = 1. Bounds:
- σ_T → 0 (dominated convergence in σ_T² = (2π)^{−d}∫|ψ̂(Tξ)|²|q̂|²: |ψ̂| ≤ 1 and ψ̂(Tξ) → 0 for ξ ≠ 0), so |a| ≤ λ^*σ_T < δ_D for T ≥ T₁.
- |a| ≥ λ_*c₀^{1/2}T^{−α/2}L(T)^{1/2} by (LF1)–(LF2).
- On Λ(R), if R ≤ 2T/κ: |h̄(x) − 1| ≤ η_κ(T)/λ_*, where η_κ(T) := sup_{|x|_∞≤T/κ}|m_T(x) − m_T(0)|.
- For 1 ≤ |β| ≤ 2: |∂^β(a h̄)| = |K ∗ ∂^βψ_T|/σ_T ≤ K(0)‖∂^βψ‖₁T^{−|β|}/σ_T ≤ C T^{α/2−|β|}L(T)^{−1/2} → 0 (**α < 2** and I10).

*Step 4 (comparison with the constant shift).* Write F + a h̄ = g_1 for the path g_u := F + a + u w, w := a(h̄ − 1) ∈ C^∞, s :≡ a, on
B = Λ(R), with T := κR. Then sup_B|w| ≤ |a|η_κ(T)/λ_*. If moreover η_κ(T) ≤ λ_*, then on B: |s| + |w| ≤ 2|a| ≤ 2λ^*K(0)^{1/2}
(σ_T² ≤ K(0)), and |∂^βw| = |∂^β(a h̄)| ≤ 1 for 1 ≤ |β| ≤ 2 once T ≥ T₂ (Step 3); so Ξ ≤ C_Ξ := 2λ^*K(0)^{1/2} + 1, independent of κ.
By I4 (G0)–(G4) hold a.s.; by I5 and (3.1),

  |E N(F + a h̄) − E N(F + a)| ≤ J · E #crossings ≤ C₃ |a| η_κ(T) R^d,  C₃ := J3^dC_K(1 + |ℓ| + C_Ξ)^d/λ_*,

with C₃ independent of κ, R and T. And N(F + a) = N_⋆(R, ℓ − a) exactly ({F + a ≥ ℓ} = {F ≥ ℓ − a}), so by P1 (§3.6, C_B independent of
the level)

  |E N(F + a) − E N(F) − R^d(ν(ℓ − a) − ν(ℓ))| ≤ C_B R^{d−1}.

*Step 5 (choice of κ and assembly).* By (LF3) choose κ with limsup_{T→∞}η_κ(T) < min(λ_*, c_D/(2C₃)); then
η_κ(T) ≤ min(λ_*, c_D/(2C₃)) for T ≥ T₃(κ).
Put T := κR (so Λ(R) ⊂ {|x|_∞ ≤ T/κ}) and let R be so large that κR ≥ max(T₀, T₁, T₂, T₃). By Steps 1–4,

  |E[N·Y_t]| ≥ c_D|a|R^d − (c_D/2)|a|R^d − C_B R^{d−1} = (c_D/2)|a|R^d − C_B R^{d−1}.

Since |a| ≥ λ_*c₀^{1/2}κ^{−α/2}R^{−α/2}L(κR)^{1/2} and R^{1−α/2}L(κR)^{1/2} → ∞ (**α < 2**, I10: x^{2−α}L(x) → ∞, x = κR), for R ≥ R₀ we
get C_B R^{d−1} ≤ (c_D/4)|a|R^d, hence |E[N·Y_t]| ≥ (c_D/4)|a|R^d and

  Var N ≥ (c_D/4)²a²R^{2d}/(e − 1) ≥ (c_D²/32)λ_*²c₀ κ^{−α} R^{2d−α} L(κR) ≥ c R^{2d−α}L(R),

using L(κR)/L(R) → 1 and c := c_D²λ_*²c₀κ^{−α}/64. This holds for both counts and every d ≥ 2. **P2 is VALID.**

**Where α < 2 is used, and what fails for α ≥ 2.**
1. (Essential.) Step 5: the covariance E[N·Y_t] equals R^d(ν(ℓ − a) − ν(ℓ)) ≍ R^d|a| up to the boundary defect of the mean, which is only
   known to be O(R^{d−1}) (P1; it depends on ℓ, and nothing better than O(R^{d−1}) is known about its ℓ-dependence). The admissible shift
   size is |a| ≍ σ_T (a larger shift makes Var Y_t ≥ e^{a²/(σ_T²m_T(0)²)} − 1 explode). Under (LF1) only σ_T ≥ c T^{−α/2}L(T)^{1/2} is known,
   and R^d σ_{κR} ≫ R^{d−1} needs R^{1−α/2}L(R)^{1/2} → ∞, i.e. α < 2 (or α = 2 with L → ∞). For α > 2, or α = 2 with L bounded, the
   signal R^dσ_T is at most of the order of the boundary defect R^{d−1} and the argument gives nothing. (For α ≥ 2 the target order
   R^{2d−α} is also at most R^{2d−2}, the square of the boundary defect.)
2. (Technical, used only under (LF) without (RV).) Step 3: the first two derivatives of the shift profile a h̄ are O(T^{α/2−|β|}L^{−1/2}),
   small because α < 2; they enter only through Ξ in the Kac–Rice constant (3.1). Under (RV) they are O(T^{−|β|}) by P4-type scaling.
3. (LF) itself is only assumed for α ∈ (0, 2).

## 5. P3 — VALID

By P1, ν = ν_⋆ is positive, locally Lipschitz, and ν(b) → 0 as |b| → ∞. Fix a ∈ ℝ; choose b > a with ν(b) < ν(a). By I11,
∫_a^b ν′(x)dx = ν(b) − ν(a) < 0, so E₊ := {x ∈ (a, b) : ν′(x) exists and ν′(x) < 0} has positive Lebesgue measure. Choose b′ < a with
ν(b′) < ν(a): ∫_{b′}^a ν′ = ν(a) − ν(b′) > 0, so E₋ := {x ∈ (b′, a) : ν′(x) exists, ν′(x) > 0} has positive measure. At x ∈ E₊ ∪ E₋ all
four Dini derivatives equal ν′(x) ≠ 0, so (DC) holds (D⁺ν(x) < 0 on E₊, D₊ν(x) > 0 on E₋). Sets of positive measure are uncountable.
**P3 is VALID** (for each ⋆ separately).

## 6. P4 — VALID

Assume (RV). Set I(T) := T^αL(T)^{−1}σ_T² = ∫∫ψ(u)ψ(v)T^αL(T)^{−1}K(T(u − v))du dv and, for z ∈ ℝ^d,
J_T(z) := T^αL(T)^{−1}(K ∗ ψ_T)(Tz) = ∫T^αL(T)^{−1}K(T(z − u))ψ(u)du, so m_T(Tz) = J_T(z)/I(T). Let
Φ(w) := |w|^{−α}Θ(w/|w|) (locally integrable, α < d), I_Θ := ∫∫ψ(u)ψ(v)Φ(u − v)du dv ∈ (0, ∞) (Θ > 0, ψ ≥ 0, ψ ≢ 0) and
J_Θ(z) := ∫Φ(z − u)ψ(u)du, continuous in z (convolution of L¹_loc with a bounded compactly supported function) and positive.

**Claim:** J_T → J_Θ uniformly on {|z| ≤ √d}, and I(T) → I_Θ.
Fix δ ∈ (0, d − α), and X ≥ 1 such that the Potter bound (I10, A = 2) holds on [X, ∞) and |ε(x)| ≤ 1 for |x| ≥ X. Let D := √d +
diam supp ψ + sup_{supp ψ}|u|. For |w| ≤ D, write k_T(w) := T^αL(T)^{−1}K(Tw).
- If T|w| ≥ X and T ≥ X: |k_T(w)| = |w|^{−α}(L(T|w|)/L(T))|Θ + ε| ≤ 2(‖Θ‖_∞ + 1)max(D, 1)^{2δ}|w|^{−α−δ} =: C₄|w|^{−α−δ} (|w| ≤ D;
  Potter gives L(T|w|)/L(T) ≤ 2max(|w|^δ, |w|^{−δ}) ≤ 2max(D, 1)^{2δ}|w|^{−δ}).
- If T|w| < X: |k_T(w)| ≤ K(0)T^αL(T)^{−1}.
Split ∫ = ∫_{|z−u|<η} + ∫_{|z−u|≥η}. The first part of |J_T(z) − J_Θ(z)| is ≤ ‖ψ‖_∞[∫_{|w|<η}(C₄|w|^{−α−δ} + ‖Θ‖_∞|w|^{−α})dw +
K(0)T^αL(T)^{−1}ω_d(X/T)^d] = O(η^{d−α−δ}) + O(T^{α−d}/L(T)), uniformly in z; the last term → 0 (α < d, I10). On η ≤ |w| ≤ D,
k_T(w) − Φ(w) = |w|^{−α}[(L(T|w|)/L(T))(Θ + ε(Tw)) − Θ] → 0 uniformly (UCT for L on [η, D]; ε(Tw) → 0 uniformly for |w| ≥ η). Let T → ∞,
then η → 0. The same argument in the variables (u, v) gives I(T) → I_Θ. ∎

Consequences: (LF1) σ_T² = I(T)T^{−α}L(T) ≥ (I_Θ/2)T^{−α}L(T) for T ≥ T₀, and T^αL(T)^{−1}σ_T² → I_Θ ∈ (0, ∞). (LF2) m_T(0) =
J_T(0)/I(T) → J_Θ(0)/I_Θ ∈ (0, ∞), so λ_* := J_Θ(0)/(2I_Θ) ≤ m_T(0) ≤ 2J_Θ(0)/I_Θ =: λ^* for T ≥ T₀. (LF3) For |x|_∞ ≤ T/κ write
x = Tz, |z|_∞ ≤ 1/κ: |m_T(Tz) − m_T(0)| ≤ |J_T(z) − J_T(0)|/I(T) ≤ [|J_Θ(z) − J_Θ(0)| + 2 sup_{|z′|≤√d}|J_T − J_Θ|(z′)]/I(T), so
limsup_T sup_{|x|_∞≤T/κ}|m_T(x) − m_T(0)| ≤ sup_{|z|≤√d/κ}|J_Θ(z) − J_Θ(0)|/I_Θ → 0 as κ → ∞ by continuity of J_Θ. Same α and L.
**P4 is VALID.**

## 7. P5 — VALID

Assume (RV), (S), and (H′) with q ∈ C⁴ and the decay bound for |α| ≤ 4. *Assumption 1 of BMM25 (I9):* (1) F has a C³ version (I1 with
one more derivative: ∂^αq ∈ L² for |α| ≤ 4 since 2β > d); (2) ∂^αK(h) = ⟨(∂^αq)(· + h), q⟩ → 0 for |α| ≤ 2 (I2's proof: f̂ ĝ ∈ L¹ for
f, g ∈ L², Riemann–Lebesgue); (3) the spectral measure is (2π)^{−d}|q̂(ξ)|²dξ (K = q ∗ q̃, K̂ = |q̂|²), and (S) says its support contains a
non-empty open set. BMM25's count is ours (same box Λ_R = [−R/2, R/2]^d, same notion of "contained in"). So Theorem 4 gives
Var N_⋆(R, ℓ) ≤ cR^d∫_{Λ_{2R}}K̃ for R ≥ 1, at every level ℓ.
*Bound for K̃.* By (RV) and I10 there is X′ with |K(y)| ≤ (‖Θ‖_∞ + 1)|y|^{−α}L(|y|) for |y| ≥ X′ − 1 and
sup_{r∈[ρ−1, ρ+1]}L(r) ≤ 2L(ρ) for ρ ≥ X′ (UCT). For |x| ≥ X′ ≥ 2: K̃(x) ≤ (‖Θ‖_∞ + 1)(|x|/2)^{−α}·2L(|x|) =: C₅|x|^{−α}L(|x|); and
K̃ ≤ K(0) everywhere. Λ_{2R} ⊂ B(0, √dR), so ∫_{Λ_{2R}}K̃ ≤ K(0)|B(0, X′)| + C₅ω_{d−1}∫_{X′}^{√dR}r^{d−1−α}L(r)dr, and by Karamata (I10,
ρ = d − 1 − α > −1, L locally bounded on [X′, ∞)) the last integral is ∼ (√dR)^{d−α}L(√dR)/(d − α) ≤ 2d^{(d−α)/2}R^{d−α}L(R)/(d − α) for
large R. Since R^{d−α}L(R) → ∞, Var N_⋆(R, ℓ) ≤ C R^{2d−α}L(R) for R ≥ R₀. With P2 (whose hypotheses follow from (H′) and P4),
Var N_⋆(R, ℓ) ≍ R^{2d−α}L(R) at every (DC) level. **P5 is VALID.**

## 8. P6 — VALID

q(x) = ⟨x⟩^{−β}, ⟨x⟩ := (1 + |x|²)^{1/2}, d/2 < β < d/2 + 1 (so β < d for d ≥ 2).
- (H′), C⁴ version: q ∈ C^∞ and ∂^αq = Σ_j P_{α,j}(x)⟨x⟩^{−β−2j} with deg P_{α,j} ≤ 2j − |α| (induction), so |∂^αq| ≤ C_α⟨x⟩^{−β−|α|}
  ≤ C_α(1 + |x|)^{−β}; q ≢ 0.
- (RV) with α = 2β − d ∈ (0, 2), α < d, L ≡ 1, Θ ≡ c_{d,β}: substituting z = |x|w,
  K(x)|x|^{2β−d} = ∫(|x|^{−2} + |x̂ + w|²)^{−β/2}(|x|^{−2} + |w|²)^{−β/2}dw ↑ ∫|x̂ + w|^{−β}|w|^{−β}dw =: c_{d,β} (monotone convergence), and
  c_{d,β} is finite (β < d at w = 0, −x̂; 2β > d at infinity), positive, and independent of x̂ by rotation invariance. So ε(x) → 0.
- (S): (1 + |x|²)^{−β/2} = Γ(β/2)^{−1}∫_0^∞ t^{β/2−1}e^{−t}e^{−t|x|²}dt; pairing with Schwartz functions and Tonelli (justified by
  ∫q|φ̂| < ∞ and ∫e^{−|ξ|²/4t}|φ(ξ)|dξ ≤ ‖φ‖_∞(4πt)^{d/2}) gives q̂(ξ) = Γ(β/2)^{−1}π^{d/2}∫_0^∞t^{(β−d)/2−1}e^{−t−|ξ|²/(4t)}dt > 0 for ξ ≠ 0.
  So supp |q̂|²dξ = ℝ^d.
Hence P2–P5 apply (P4 gives (LF) with α = 2β − d ∈ (0, 2)), and P3 gives (DC) levels: Var N_⋆(R, ℓ) ≍ R^{2d−α} = R^{3d−2β} at every (DC)
level, for both counts and every d ≥ 2. **P6 is VALID.**

## 9. P7 — literature check

**Verdict.** First sentence ("for d = 2 these statements are essentially in BMM22"): **VALID**, with the precisions of §9.2.
Second sentence: **VALID for stationary Gaussian fields on ℝ^d** (the counts N_⋆ of the brief), as far as my searches can tell
(§9.3(a)); **as literally worded ("for any field with a non-integrable covariance") it is contradicted by a lattice result**:
McAuley–Muirhead [MM25, Theorem 1.4, already in v1 of 24 Jan 2025] prove Var N_R(ℓ) ∼ β_{d,1} µ′(ℓ)² R^{d+2} for the cluster count of the
Gaussian free field on ℤ^d, d ≥ 3, at every non-critical level with µ′(ℓ) ≠ 0; here the covariance G(x) ∼ c_d|x|^{2−d} is non-integrable
and d + 2 = 2d − α with α = d − 2 (§9.3(b)). The sentence must be restricted to fields on ℝ^d, and MM25 cited as the discrete precedent.

### 9.1 Sources read (versions)

- BMM22 = arXiv:1908.10708v2 (2 Dec 2020), *Fluctuations of the number of excursion sets of planar Gaussian fields*: abstract; §2
  (Assumptions 2.1, 2.5, 2.6; Theorems 2.2, 2.3, 2.7, 2.15; Definition 2.4; Remark 2.8; Corollaries 2.12, 2.14); §2.5 (outline of proof,
  closing remark on other dimensions); §3 (definitions of the Dini derivatives).
- BMM25 = arXiv:2303.07823v2 (8 Oct 2025): §1 survey of variance bounds, Assumption 1, Theorem 4, Corollary 2.
- McA26 = arXiv:2601.04002v2 (25 Feb 2026), *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*:
  §1.1 survey paragraph; statements of Theorems 2.2–2.8 (all variance results there assume integrable covariance, (CovDecay-Int) or
  (CovDecay-Pol(β))).
- MM25 = arXiv:2501.14707, v1 (24 Jan 2025) and v2 (12 Oct 2026), *Limit theorems for the number of sign and level-set clusters of the
  Gaussian free field*: §1.1–§1.3, Assumptions 1.8–1.9, Theorem 1.10.
- McAuley's other papers from 2024–2026 found (arXiv listing): 2403.03033 (CLTs for the unbounded excursion component), 2305.18062
  (conformal welding of multiplicative chaos): titles/abstracts only; neither concerns the component count.
- BMM18 (1807.10209v2), BMM20 (1905.09759v2), BMM24 (2205.09085v2): downloaded; not needed beyond what BMM22/BMM25 quote.

### 9.2 d = 2: what BMM22 proves, and how it compares with P1–P6

- **BMM22 Theorem 2.7.** Hypotheses: Assumption 2.1 (f: ℝ² → ℝ stationary, C³ almost surely; E f = 0, Var f(x) = 1, Cov ∇f(x) = cI₂;
  max_{|β|≤2}|∂^βκ(x)| → 0; ∇²f(0) and (f(x), f(0), ∇f(x), ∇f(0)), x ≠ 0, non-degenerate) and Assumption 2.5 (the spectral measure has a
  density ρ on a neighbourhood V of 0 with inf_V ρ > 0); g(r) := inf_{B(2r)} ρ; D an open rectangle centred at 0; and either (1) the
  four-arm saddle bound (Assumption 2.6) or (2) g(r) → ∞ as r → 0. Conclusion: if c_ES has a positive lower or a negative upper Dini
  derivative at ℓ (right or left; §3 of BMM22 treats all four cases, which is exactly (DC)), then N_ES(D_R, ℓ) has fluctuations of order
  at least R g(1/R)^{1/2}, hence Var N_ES(D_R, ℓ) ≥ cR² g(1/R); the same for N_LS, c_LS.
- If ρ(ξ) ≍ |ξ|^{α−2}L(1/|ξ|) near 0 (the spectral counterpart of (RV) with α ∈ (0, 2)), then g(1/R) ≍ R^{2−α}L(R) and R²g(1/R) ≍
  R^{4−α}L(R) = R^{2d−α}L(R): the d = 2 case of P2. BMM22 Theorem 2.2 (quoted there from NS16, BMM18 and another source) gives
  E N_⋆(D_R, ℓ) = c_⋆(ℓ)·Area(D)·R² + O(R) with O-constants independent of ℓ (the d = 2 case of the last display of P1), and BMM22 notes that c_ES, c_LS
  are absolutely continuous (the d = 2 case of the regularity used in P3). The method is the same in spirit as P2 (a Cameron–Martin shift
  by an approximately constant function, against a non-zero derivative of the mean), but the route differs: BMM22 uses Chatterjee's lemma,
  a second-moment bound for quasi-critical points in shrinking height windows and a total-variation bound, which gives fluctuations (a
  stronger conclusion than a variance bound); P2 uses the Cameron–Martin covariance identity and Cauchy–Schwarz.
- **Precisions.** (i) BMM22's hypotheses are spectral (a pointwise lower bound on a spectral density near 0, which blows up), while (LF)
  is on the covariance side and needs no spectral density; BMM25 §1 calls the two "roughly equivalent", but they are not literally
  comparable, so for general (LF) fields in d = 2 P2 is "essentially", not literally, in BMM22. (ii) BMM22 assumes C³ sample paths
  and the normalisation Cov ∇f = cI₂; reducing a general field to it by a linear change of variables turns the squares Λ(R) into parallelograms, which Theorem 2.7 (rectangles) does not literally
  cover; (H′) with q ∈ C³ gives C² paths (I1), not necessarily C³. (iii) The matching upper bounds (P5) are BMM25, not BMM22. (iv) For the
  example of P6 in d = 2 (1 < β < 2), BMM22 applies literally: ρ = |q̂|² is continuous and positive on ℝ² ∖ {0} with ρ(ξ) ∼ c|ξ|^{2β−4} → ∞
  as ξ → 0 (from (S)), F is C^∞ and isotropic (so Cov ∇F = cI₂ after scaling the amplitude), and the spectral support is ℝ²; Theorem
  2.7(2) gives Var ≥ cR^{6−2β} = cR^{3d−2β} at (DC) levels. (v) BMM25 §1 restates BMM22's regularly varying bound as "Var[N_⋆(R)] ≥
  cR^{2−β}L(R)" (line 259 of my text of v2); by Theorem 2.7 this is a misprint for R^{4−β}L(R) = R²g(1/R).

### 9.3 d ≥ 3

(a) **Continuous fields on ℝ^d.** I found no proof of Var N_⋆(R, ℓ) ≥ cR^{2d−α}, or of any lower bound of larger order than R^d, for a
stationary Gaussian field on ℝ^d, d ≥ 3, with non-integrable covariance. What exists:
- McA26 §1.1: "if K(x) ∼ |x|^{−α} for some α ∈ (0, d) as |x| → ∞ and some additional regularity assumptions hold, then [9, 11] there
  exist c₂ > c₁ > 0 such that c₁R^{2d−α} ≤ Var[Φ(Λ_R, ℓ)] ≤ c₂R^{2d−α} … the lower bound requires some condition which should hold for
  generic ℓ", with [9] = BMM22 (planar only) and [11] = BMM25 (upper bounds only). This is an attribution in a survey paragraph, without
  proof; the cited lower bound is planar.
- BMM22, end of §2.5: the method "in principle works equally well for Gaussian fields in higher dimensions or on manifolds" (a remark).
- BMM25 §1: outside the short-range case the existing second-order results "apply only to planar fields".
- MM25 §1.3: "Translated to the setting of the GFF, [BMM25] showed … Var[N_R(ℓ)] ≤ c₁R^{d+2}, and [BMM22] showed that, if µ′(ℓ) ≠ 0,
  Var[N_R(ℓ)] ≥ c₂R^{d+2}", adding that the smooth-field proofs "can be adapted to the (simpler) setting of discrete fields without much
  difficulty". Again an attribution of a d-dimensional form of BMM22, not a written proof.

(b) **Lattice fields.** MM25 Theorem 1.4 (in v1 and v2): for the GFF on ℤ^d, d ≥ 3 (G(x) ∼ c_d|x|^{2−d}), and N_R(ℓ) the number of
components of {f > ℓ} and of {f < ℓ} that meet [−R, R]^d ∩ ℤ^d but not its inner boundary: for ℓ ∉ {±ℓ_c},
Var N_R(ℓ) ∼ β_{d,1}µ′(ℓ)²R^{d+2} if µ′(ℓ) ≠ 0 (all d ≥ 3), with smaller orders at levels where µ′(ℓ) = 0; µ′(ℓ) ≠ 0 at all
sufficiently high levels. MM25 Theorem 1.6: c₁R^d ≤ Var N_R(ℓ_c) ≤ c₂R^{d+2}, and Var N_R(ℓ_c) ≥ β_{d,1}µ′(ℓ_c)²R^{d+2}(1 + o(1)) if
µ′(ℓ_c) ≠ 0. MM25 Theorem 1.10 extends this to stationary fields on ℤ^d with K(x) = c|x|^{2−d} + O(|x|^{−d}), K ≥ 0, symmetric under
coordinate reflections and permutations, with an independent i.i.d. component (equivalently, spectral density bounded below on the
torus), at levels in an open set where truncated arm decay holds uniformly. Only α = d − 2 is covered there.

(c) **Consequence.** The order R^{2d−α} in d ≥ 3 is published (with asymptotics) for one value α = d − 2 and lattice fields. For
continuous fields on ℝ^d it is, as far as I can tell, not: P2 (with P4, P5) would be the first such lower bound. The N225 sheet's
sentence "The only long-range result we found in d ≥ 3 is for the lattice Gaussian free field [MM25], through an independent i.i.d.
component of the lattice field" undersells MM25: it should say that MM25 proves the order R^{d+2} = R^{2d−α} (α = d − 2) for the
lattice GFF at levels with µ′(ℓ) ≠ 0.

### 9.4 Searches done (2026-12-21, 10:20–10:36 PT)

arXiv API (https://export.arxiv.org/api/query, sorted by submission date):
1. a title search for BMM22 → 1908.10708 (BMM22), with 1807.10209, 1905.09759.
2. au:McAuley AND cat:math.PR → 2601.04002, 2501.14707, 2403.03033, 2305.18062, 2303.07823, 2205.09085, 1908.10708, 1905.09759,
   1807.10209. (au:McAuley_M and au:Beliaev_D AND abs:Gaussian returned nothing: name format.)
3. abs:"component count" AND abs:variance → 2303.07823 and unrelated papers.
4. abs:"number of components" AND abs:"long-range" AND abs:Gaussian → nothing.
5. abs:"level set" AND abs:components AND abs:"long-range correlations" → 1212.2885 (chemical distances in percolation), unrelated.
6. abs:"excursion set" AND abs:variance AND abs:"regularly varying" → nothing.
7. abs:"nodal domains" AND abs:variance AND abs:"lower bound" → nothing; abs:"nodal domains" AND abs:variance → 0903.2129 (physics),
   unrelated.
8. abs:"connected components" AND abs:variance AND abs:"Gaussian field" → 1908.10708 only.
9. abs:"Betti numbers" AND abs:variance AND abs:Gaussian → 2411.11429, 1807.11018 and others; none on component counts under
   long-range dependence.
10. abs:"excursion sets" AND abs:"long-range" → 2604.21364, 2005.11830; no variance bounds for counts.
11. abs:"cluster count" → unrelated (other fields).
12. au:Beliaev AND cat:math.PR → adds 2606.15630 (excursion volumes, a local functional), 2602.20434 (local maxima); no counts.
13. au:Muirhead AND cat:math.PR → adds 2612.04062 (disconnection), 2605.20587 (persistence with spectral singularity), 2605.20700,
    2605.22146, 2604.22567; only MM25 concerns the cluster-count variance.
14. abs:excursion AND abs:components AND abs:fluctuations AND cat:math.PR → 2610.37240 (CLTs for the unbounded component), 2406.09659,
    1908.10708.
15. abs:"level sets" AND abs:"number of components" AND cat:math.PR → 1908.10708 only.
Two general web searches ("variance number of excursion set components Gaussian field long-range dependence higher dimensions lower
bound R^{2d-alpha}"; "fluctuations number of nodal domains or level set components stationary Gaussian field dimension three variance
lower bound 2025 2026") returned only McA26, BMM25, BMM22, MM25, NS20 and 2008.00761 (local functionals of subordinated long-range
fields). The automatic summaries attached to those results misattributed several results and were disregarded; only the primary texts
listed in §9.1 were used.

## 10. Numerics (evidence only, not used in any proof)

`code_blind_A/p6_covariance_check.py` (output in `code_blind_A/p6_covariance_check.out`; run with `nice -n 10`, one core, about 2 s)
checks the covariance asymptotics behind P6 in d = 3 for q(x) = (1 + |x|²)^{−β/2}. It computes K(r) = ∫q(y)q(y − x)dy, |x| = r, by
the radial reduction (the angular integral is explicit), in 30-digit arithmetic. It compares K(r)r^{2β−3} with
c_{3,β} = ∫|e + w|^{−β}|w|^{−β}dw, computed both directly and from the Riesz composition formula
c_{d,β} = π^{d/2}Γ((d−β)/2)²Γ(β − d/2)/(Γ(β/2)²Γ(d − β)).

| β (α = 2β − 3) | c_{3,β} closed / direct | ratio at r = 10 | 10² | 10³ | 10⁴ |
|---|---|---|---|---|---|
| 1.6 (0.2) | 74.22014 / 74.22013 | 0.9809 | 0.99915 | 0.999965 | 0.999998 |
| 1.8 (0.6) | 35.23297 / 35.23297 | 0.9347 | 0.99568 | 0.999726 | 0.999983 |
| 2.2 (1.4) | 33.75076 / 33.75076 | 0.7939 | 0.96752 | 0.994859 | 0.999185 |
| 2.4 (1.8) | 42.41836 / 42.41836 | 0.6848 | 0.92185 | 0.980390 | 0.995074 |

The ratios increase to 1. The deficit decays roughly like r^{β−3}, consistent with K(x) − c|x|^{3−2β} ≈ 2|x|^{−β}∫(q − |·|^{−β}) < 0.
This agrees with (RV) for this q with Θ ≡ c_{3,β}, L ≡ 1, α = 2β − 3, as proved in §8.

## 11. Progress log (PT)

- 10:10 read brief and `targets/ROLES.md`; skeleton created.
- 10:13–10:20 read the N225 sheet, N095 items (11), (12), (20); the AUDIT of `whitenoise-longrange`; LRB §§2–4.6; SRB §§3–4.
- 10:21 downloaded BMM25 v2 and related papers to `/tmp/lro_blindA/`; checked BMM25 v2 numbering (Assumption 1, Theorem 4,
  Corollary 2, Lemmas 1, 2, 12).
- 10:24–10:30 wrote §§0–8 (P1–P6 proofs).
- 10:30–10:36 literature check for P7: read BMM22 §2, McA26 §1.1, MM25 §1 (v1 and v2); further arXiv and web searches; wrote §9.
- 10:35–10:37 numerics: `code_blind_A/p6_covariance_check.py` (nice -n 10, one core); wrote §10.
- 10:37–10:40 re-checked §§3–8 line by line against the brief's definitions. Fixes: the chain count (k − j)! in the face recursion of
  §3.6 and the Potter constant max(D, 1)^{2δ} in §6 (neither changes a conclusion); wording of §9.2(i). Verdicts unchanged. Done.
