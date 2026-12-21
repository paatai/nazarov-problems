STATUS: FINAL (2026-12-21 05:24 PST) — P1 VALID; P2 VALID; P3: clause (a) (∫q = 0) NEW AS FAR AS WE CAN TELL, clause (b)
(d < β ≤ 5d/2 with ∫q > 0) INCORRECT AS STATED for d = 2 (partly KNOWN: BMM22 + BMM20a + MV20) and NEW AS FAR AS WE CAN TELL for
d ≥ 3; no missing lemma.

# Blind reconstruction A — target `whitenoise-variance-lower` (problem N225, Q2)

Curated by Paata Ivanisvili.

Level 1 (hypotheses and claimed conclusions only, from `blind_statements_A.md`). No level-2 statements were requested or used.

---

## 1. Reading record

Read inside the repository: `targets/ROLES.md`; `targets/whitenoise-variance-lower/blind_statements_A.md` (the brief);
`problems/N225-large-components-and-component-count-variance-fo/problem.tex`; `targets/kostlan-variance-lower/AUDIT.md` and
`targets/kostlan-variance-lower/blind_reconstruction_A.md`, used only as a template for the overall architecture (no step below is
cited from them). Nothing else in `targets/whitenoise-variance-lower/` was opened, nor `targets/plane-wave-level/`, the pass-candidate
files, `STATE.md`, `PROGRESS.md`, or any git history. No git write command was run.

Literature (downloaded to `/tmp/wnblindA_lit/`, outside the repository):
- BMM25 = Beliaev–McAuley–Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
  applications*, AIHP 61 (2025), arXiv:2303.07823. Read: introduction, Assumption 1, Theorems 1–4, Question 1, §2.1 (Lemmas 2.1–2.3),
  §4 (Lemma 4.1 and the proofs of Lemmas 2.1, 2.2), Appendix A (Lemma A.1).
- BMM24 = the same authors, *A central limit theorem for the number of excursion set components of Gaussian fields*, Ann. Probab. 52
  (2024), arXiv:2205.09085. Read: Assumption 1.1, Theorems 1.2–1.3, Remark 1.4, §3.3 (positivity proof and the remark after it),
  Remark 3.12.
- BMM22 = the same authors, *Fluctuations of the number of excursion sets of planar Gaussian fields*, Probab. Math. Phys. 3 (2022),
  arXiv:1908.10708. Read: §1–2 (Assumptions 1.1, 2.2, 2.3, Theorem 2.4 / "t:fluctuations general", Corollaries).
- BMM20a = the same authors, *Smoothness and monotonicity of the excursion set density of planar Gaussian fields*, EJP 25 (2020),
  arXiv:1905.09759. Read: the assumptions, the differentiability theorem and the four-arm corollary.
- MV20 = Muirhead–Vanneuville, *The sharp phase transition for level set percolation of smooth planar Gaussian fields*, AIHP (2020),
  arXiv:1806.11545. Read: assumptions and Theorems 1.1–1.3.
- HLR = Hirsch–Lachièze-Rey, arXiv:2411.11429 (assumptions); McAuley, arXiv:2601.04002 (§1–2); McAuley–Muirhead, arXiv:2501.14707
  (skimmed: discrete Gaussian free field); NS20 (abstract).

---

## 2. Setting, notation, and three basic lemmas

**Setting (from the brief).** d ≥ 2; W is white noise on ℝ^d; q ∈ C³(ℝ^d), q ≢ 0, |∂^α q(x)| ≤ A(1+|x|)^{−β} for |α| ≤ 3 with
β > d; F = q∗W, F(x) = ∫ q(x−y) dW(y), with covariance K(x) = ∫ q(x+z) q(z) dz. No condition on ∫q. Fix ℓ ∈ ℝ.

**Box and counts.** B = B_R := [−R, R]^d, B° := (−R, R)^d. For g ∈ C¹ on a neighbourhood of B, N_ES(g) (resp. N_LS(g)) is the
number of connected components of {g ≥ ℓ} (resp. {g = ℓ}) contained in B°. This is exactly BMM25's N_⋆(B, g, ℓ) ("components which
intersect B but not its boundary"), and N_⋆(R) := N_⋆(F).

**Stratification (BMM25 §2.1).** The strata of B are the open faces of all dimensions m = 0, …, d (B° is the unique stratum of
dimension d; the 2^d vertices are the strata of dimension 0). For x in a stratum S, ∇_S g(x) is the gradient of g|_S and ∇²_S g(x) its
Hessian. A *stratified critical point* of g is a point x ∈ S with ∇_S g(x) = 0; every vertex is a stratified critical point. BMM25's
non-degeneracy: det ∇²_S g(x) ≠ 0 and, for every stratum S' of higher dimension with x ∈ closure(S'), ∇_{S'} g(y) ↛ 0 as y → x in S';
vertices are non-degenerate by convention. For a coordinate box, the directions normal to S (inside the affine span of B) are the
coordinate directions e_k not tangent to S; if every normal partial ∂_k g(x) is non-zero, then for every higher stratum S' ∋ closure
point x, ∇_{S'} g(y) → ∇_{S'} g(x) ≠ 0, so the second condition holds.

**Lemma 2.1 (regularity).** F has a version with C² paths, ∂^αF(x) = ∫ ∂^α q(x−y) dW(y) a.s. for |α| ≤ 2, and for every
γ ∈ (0,1), p < ∞: sup_{z∈ℝ^d} E ‖F‖^p_{C^{2,γ}(B(z,1))} < ∞. The same holds, with the same constants, for every centred Gaussian field G
with C² version such that for |α| ≤ 2, Var ∂^αG(x) ≤ Var ∂^αF(x) and E|∂^αG(x) − ∂^αG(x')|² ≤ E|∂^αF(x) − ∂^αF(x')|².

*Proof.* For |α| ≤ 3, ∂^α q is bounded by A(1+|x|)^{−β}, hence in L¹ ∩ L². Put G_α(x) := ∫ ∂^α q(x−y) dW(y), |α| ≤ 2. Then
E|G_α(x) − G_α(x')|² = ‖∂^α q(x−·) − ∂^α q(x'−·)‖²_{L²} ≤ |x−x'|² Σ_k ‖∂_k ∂^α q‖²_{L²} (fundamental theorem of calculus along the
segment and Minkowski's inequality; |α|+1 ≤ 3). Gaussianity gives E|G_α(x) − G_α(x')|^{2p} ≤ C_p |x−x'|^{2p}, so by the
Kolmogorov–Chentsov theorem each G_α has a continuous version which is γ-Hölder on compacts for every γ < 1, with all moments of the
Hölder seminorm and of the sup-norm on unit balls finite (uniformly in the centre by stationarity). The L²-identity
G_α(x + h e_k) − G_α(x) = ∫_0^h G_{α+e_k}(x + s e_k) ds (|α| ≤ 1) holds a.s. for each (x, h), hence for all (x, h) by continuity, so
F := G_0 is C² with ∂^αF = G_α. The last sentence follows because only the increment and one-point variance bounds were used. ∎

**Lemma 2.2 (non-degeneracy).** (a) For distinct x_1, …, x_n ∈ ℝ^d the Gaussian vector (∂^αF(x_k))_{k ≤ n, |α| ≤ 2} is
non-degenerate. (b) For every r > 0 there is θ(r) > 0 such that the covariance matrix of (F(x), ∇F(x), F(y), ∇F(y)) is ≥ θ(r) I for all
|x − y| ≥ r; the covariance of (F, ∇F, ∇²F)(x) is a fixed positive definite matrix Σ₀.

*Proof.* (a) This is BMM25 Lemma A.1(1): "Suppose f is stationary and let μ be its spectral measure. Let x_1, …, x_n be distinct points
… If the support of μ contains an open set, the Gaussian vector (D^{A_i} f(x_i))_{1≤i≤n} is non-degenerate." Hypothesis check: F is
stationary and its spectral measure is (2π)^{−d} |q̂(ξ)|² dξ, where q̂ is continuous (q ∈ L¹) and not identically zero (q ≢ 0 and the
Fourier transform is injective on L¹), so the support contains an open set. (Direct argument: if Var Σ c_{k,α} ∂^αF(x_k) = 0 then by
Plancherel the exponential polynomial Σ c_{k,α} (iξ)^α e^{−iξ·x_k} vanishes on the open set {q̂ ≠ 0}; it is real-analytic, so it vanishes
identically, and the functions ξ^α e^{−iξ·x_k} with distinct x_k are linearly independent.) (b) The covariance matrix Σ(h), h = x − y, is
continuous in h and is positive definite for h ≠ 0 by (a). As |h| → ∞, ∂^αK(h) = ∫ ∂^α q(h+z) q(z) dz → 0 for |α| ≤ 2 (dominated
convergence with the decay of q), so Σ(h) → diag(Σ₁, Σ₁) with Σ₁ = Cov(F, ∇F)(0) positive definite. Hence λ_min(Σ(h)) is bounded below
on {|h| ≥ r} (compactness on r ≤ |h| ≤ M, the limit beyond). ∎

**Lemma 2.3 (exact white-noise split).** Fix e₀ ∈ C_c^∞(B(0, 1/2)), e₀ ≢ 0, ‖e₀‖_{L²} = 1, an integer L ≥ 2, y_j := Lj (j ∈ ℤ^d),
e_j := e₀(· − y_j) (orthonormal: disjoint supports), P := the orthogonal projection onto span{e_j}, and δ ∈ (0, 1/2]. On one probability
space take independent: a centred Gaussian process W₁ indexed by L²(ℝ^d) with covariance ⟨φ, (I − δ²P)φ'⟩, and i.i.d. standard normal
ζ_j, ζ'_j (j ∈ ℤ^d). Then W := W₁ + δ Σ_j ζ_j ⟨e_j, ·⟩ is a white noise. With ψ₀ := q∗e₀, ψ_j := ψ₀(· − y_j) = q∗e_j and F₁ := q∗W₁
(C² version, Lemma 2.1),

  F = F₁ + δ Σ_j ζ_j ψ_j  a.s., the series converging in C^k_loc for every k.

Moreover: (i) ψ₀ ∈ C^∞, |∂^αψ₀(x)| ≤ C_α (1+|x|)^{−β} for every α, and ψ₀ ≢ 0; (ii) **Property (P):** for every finite family T of
functionals g ↦ ∂^{α_k} g(x_k) (|α_k| ≤ 2), (1 − δ²) Cov(TF) ≤ Cov(TF₁) ≤ Cov(TF); the same two-sided bound holds for conditional
covariances (Schur complements) of sub-blocks; (iii) F₁ satisfies the hypotheses of the last sentence of Lemma 2.1.

*Proof.* The covariance of W is (I − δ²P) + δ²P = I. For each x, ∫ q(x−y) dW(y) = F₁(x) + δ Σ_j ζ_j ⟨q(x−·), e_j⟩ in L², and
⟨q(x−·), e_j⟩ = ψ_j(x). (i) ∂^αψ₀ = q∗∂^αe₀, and for |y| ≤ 1/2, (1+|x−y|)^{−β} ≤ 2^β (1+|x|)^{−β}; ψ̂₀ = q̂ ê₀ ≢ 0 because q̂ ≢ 0 is
continuous and ê₀ is entire and ≢ 0, hence non-zero on a dense open set. Local C^k convergence: E Σ_j |ζ_j| sup_{B(z,1)} |∂^αψ_j| ≤
C Σ_j (1 + dist(y_j, B(z,1)))^{−β} < ∞. (ii) Cov(TF₁) = T q (I − δ²P) q^* T^*, and (1 − δ²) I ≤ I − δ²P ≤ I because P is an orthogonal
projection. If M ≥ M' > 0 then M^{−1} ≤ M'^{−1}, so the Schur complement S(M) = ((M^{−1})_{22})^{−1} ≥ S(M'); this gives the conditional
statement. (iii) Increments and point values of ∂^αF₁ are images of those of ∂^αF under (I − δ²P)^{1/2}, a contraction. ∎

The variance of N_⋆ only depends on the law of the C² field, so we may and do work on this probability space. All objects defined from
(F₁, ζ, ζ') below are measurable (for N_⋆ on the full-measure set of generic fields this is standard; BMM24/BMM25 treat N_⋆ as a random
variable).

**Consequences used below.** By Property (P) with δ ≤ 1/2, every non-degeneracy statement of Lemma 2.2 holds for F₁ with the constants
multiplied by 3/4, uniformly in δ ∈ (0, 1/2], L ≥ 2 and the base point (F₁ is Lℤ^d-periodic in law). In particular, for any
deterministic shift s, the vectors (∇_S F₁(x) + ∇_S s(x), F₁(x) + s(x)), (F₁, ∇F₁, ∇²F₁)(x) + shift, and the two-point vectors at
separation ≥ r have densities bounded by constants independent of the shift.

---

## 3. Published results used, stated exactly, with hypothesis checks

**3.1 BMM25 Lemma 4.1.** "Let B be a stratified box and U an open neighbourhood of B. Let g and h be functions in class C²(U), and
define g_t = g + th for t ∈ [0,1]. Suppose that g_t has no (stratified) critical points in B at level ℓ for all t ∈ [0,1]. Then there
exists a stratified isotopy H : B × [0,1] → B such that, for all t ∈ [0,1], H({g = ℓ} × {t}) = {g_t = ℓ}. In particular N_⋆(B, g_t, ℓ)
is constant over t ∈ [0,1] for ⋆ ∈ {ES, LS}."
*Use and check.* We apply it only to affine paths u ↦ G₀ + u G₁ with G₀ = F + (deterministic C^∞ function) ∈ C²(ℝ^d) and
G₁ ∈ C^∞(ℝ^d) (U = ℝ^d), after verifying that no member of the path has a stratified critical point at level ℓ in B. Since vertices
are always stratified critical points, this verification always includes "g(v) ≠ ℓ at the 2^d vertices".

**3.2 BMM25 Lemma 2.2.** "Suppose g ∈ C²(U) has a non-degenerate stratified critical point at x at level ℓ. Then there exists a unique
pair (k, k') ∈ ℕ₀ × ℕ₀, with |k − k'| ≤ 1, satisfying the following: for any sufficiently small open neighbourhood W of x, any function
h ∈ C²_c(W) such that h(x) > 0, and every sufficiently small δ > 0, N_⋆(B, g − δh, ℓ) = k and N_⋆(B, g + δh, ℓ) = k'."
*Use and check.* Used only for the bound |k − k'| ≤ 1 at crossings other than the designated one (Lemma 4.3(a)); the exact jump at the
designated crossing is proved directly (Lemma 4.3(b)). Non-degeneracy in BMM25's sense is verified through the genericity Lemma 4.2:
det ∇²_S g(x) ≠ 0 and all normal partials non-zero (§2); vertices are covered by convention and also have non-zero normal partials.
(Remark: BMM25's printed proof of this lemma has an apparent sign/indexing slip in the boundary case; the statement is a special case of
the Main Theorem 3.5.4 of Goresky–MacPherson, *Stratified Morse Theory*, as BMM25 note. The argument below would survive with any
absolute bound |k − k'| ≤ C_d in place of 1.)

**3.3 BMM25 Assumption 1 and Theorem 3 (for P2).** Assumption 1: "(1) f is C³-smooth almost surely; (2) as |x| → ∞,
max_{|α|≤2} ∂^αK(x) → 0; (3) the support of the spectral measure μ contains either (i) an open set, or (ii) a scaled sphere." Theorem 3
(numbered Theorem 1.7 in some versions): "Suppose Assumption 1 holds and let ⋆ ∈ {ES, LS} and ℓ ∈ ℝ. If f is short-range correlated
(i.e. K ∈ L¹(ℝ^d)) then as R → ∞, Var[N_⋆(R)] = σ²R^d + o(R^d), where σ² ∈ [0, ∞) is the constant defined [by the stationary pivotal
intensities]." BMM25's box: "N_⋆(R) = N_⋆(Λ_R), where Λ_R = [−R/2, R/2]^d", components "contained in D (i.e. which intersect D but not
its boundary)". Question 1 (Question 1.8 in some versions): "Is the constant σ² ≥ 0 in Theorem 3 strictly positive in general?" The
hypothesis check for our class is in §6.

**3.4 Standard tools.** (i) Area formula (Federer, *Geometric Measure Theory*, 3.2.3 and 3.2.5): for Φ : ℝ^k ⊃ A → ℝ^k Lipschitz,
A measurable, and measurable u ≥ 0, ∫_A u(z) |det DΦ(z)| dz = ∫_{ℝ^k} Σ_{z ∈ A ∩ Φ^{−1}(y)} u(z) dy. (ii) Kolmogorov–Chentsov
continuity theorem. (iii) Gaussian regression: if (X, V) is jointly Gaussian with V non-degenerate, then X = X^⊥ + 𝔼[X | V] with X^⊥
independent of V and 𝔼[X | V] linear in V; conditional laws given V = v are the laws of X^⊥ + 𝔼[X | V = v] for every v. (iv) Hadamard's
inequality |det M| ≤ Π_j |M_j| (columns), which gives, for a Gaussian matrix M with entries of mean ≤ m and variance ≤ s²,
E|det M|^p ≤ C(k, p)(m + s)^{kp}.

---

## 4. Self-contained lemmas

Throughout §4, G denotes a centred Gaussian field on ℝ^d with C² paths such that
- (H1) for some fixed γ ∈ (2d/(2d+1), 1), a.s. ∇²G is γ-Hölder on every compact set;
- (H2) on every compact set, Cov((G, ∇G, ∇²G)(x)) ≥ c I; and on every compact subset of {(x, y) : x ≠ y},
  Cov(G(x), ∇G(x), G(y), ∇G(y)) ≥ c I (c depending on the compact set).

F and F₁ satisfy (H1)–(H2) by Lemmas 2.1–2.3 (Kolmogorov gives every γ < 1). s, w ∈ C^∞(ℝ^d) are deterministic, and
g_t := G + s + t w. A **crossing** of the path is a pair (t, x) ∈ [0,1] × B with x in a stratum S, ∇_S g_t(x) = 0 and g_t(x) = ℓ
(for a vertex v: g_t(v) = ℓ).

**Lemma 4.1 (Bulinskaya-type lemma, Hölder version).** Let D ⊂ ℝ^k be open and Ψ : D → ℝ^n a random field with continuous paths such
that, for every compact K ⊂ D, (i) for z ∈ K, Ψ(z) has a density bounded by C_K, and (ii) a.s. Ψ is α-Hölder on K, where αn > k. Then
a.s. Ψ has no zero in D.

*Proof.* It suffices to treat a compact cube K ⊂ D and the event E_Λ = {[Ψ]_{α,K} ≤ Λ}, Λ ∈ ℕ (then take unions over Λ and over a
countable exhaustion of D by cubes). Split K into at most C ε^{−k} cubes Q of diameter ≤ ε with centres z_Q. On E_Λ, a zero in Q
forces |Ψ(z_Q)| ≤ Λ ε^α, an event of probability ≤ C_K ω_n Λ^n ε^{αn}. Hence P(E_Λ ∩ {zero in K}) ≤ C ε^{αn−k} → 0 as ε → 0. ∎

**Lemma 4.2 (genericity of affine paths).** Almost surely:
- (G0) g_0 and g_1 have no stratified critical point at level ℓ in B;
- (G1) at every crossing (t, x), x ∈ S, dim S = m: w(x) ≠ 0; det ∇²_S g_t(x) ≠ 0 (if m ≥ 1); and ∂_k g_t(x) ≠ 0 for every coordinate
  direction e_k normal to S;
- (G2) no two crossings with x ≠ x' have the same t;
- (G3) the set of crossings is finite;
- (G4) every critical point of g_0 in ℝ^d (and of G itself) is non-degenerate.

*Proof.* Each item is an application of Lemma 4.1 to a map whose value at a point is a non-degenerate Gaussian vector plus a
deterministic shift; by (H2) its density is bounded on compacts uniformly in the shift. Identify an open m-face S with an open subset
of ℝ^m and use the open time interval (−1, 2) ⊃ [0,1].
- (G0): x ↦ (∇_S g_t(x), g_t(x) − ℓ), S → ℝ^{m+1}, is C¹ (α = 1 > m/(m+1)); for a vertex, g_t(v) has a density.
- Normal partials in (G1): (t, x) ↦ (∇_S g_t(x), g_t(x) − ℓ, ∂_k g_t(x)), (−1,2) × S → ℝ^{m+2}, is C¹ and m + 1 < m + 2; the vector
  (∇_S G, G, ∂_k G)(x) is a sub-vector of (G, ∇G)(x).
- Hessians in (G1), m ≥ 1: cover the unit sphere S^{m−1} by finitely many smooth charts φ_c : V_c → S^{m−1}, V_c ⊂ ℝ^{m−1} open, and
  consider (t, x, σ) ↦ (∇_S g_t(x), g_t(x) − ℓ, ∇²_S g_t(x) φ_c(σ)) ∈ ℝ^{2m+1} on (−1,2) × S × V_c, a domain of dimension 2m. It is
  γ-Hölder on compacts, and γ(2m+1) > 2m because γ > 2d/(2d+1) ≥ 2m/(2m+1). Its Gaussian part is L_u (G, ∇G, ∇²G)(x), u = φ_c(σ), with
  L_u(f, p, H) = (p_S, f, H_{SS} u) surjective (for u ≠ 0 the map H ↦ Hu on symmetric m×m matrices is onto: H = (u v^⊤ + v u^⊤)/|u|²
  − (u·v) u u^⊤/|u|⁴ gives Hu = v), so its covariance is ≥ c λ_min(L_u L_u^⊤) ≥ c' > 0 uniformly in u. No zero means: at a crossing,
  ∇²_S g_t(x) has no unit null vector.
- w(x) ≠ 0 in (G1). Let (t, x) be a crossing with x ∈ S and w(x) = 0. If ∇_S w(x) = 0 then ∇_S g_0(x) = ∇_S g_t(x) − t∇_S w(x) = 0 and
  g_0(x) = g_t(x) − t w(x) = ℓ, which (G0) excludes. If ∇_S w(x) ≠ 0 (so m ≥ 1), x lies in M := {y ∈ S : w(y) = 0, ∇_S w(y) ≠ 0}, an
  embedded C^∞ submanifold of S of dimension m − 1 (regular value theorem). Cover M by countably many C^∞ charts φ : V → M,
  V ⊂ ℝ^{m−1} open, and consider (σ, τ) ↦ (∇_S g_0(φ(σ)) + τ ∇_S w(φ(σ)), g_0(φ(σ)) − ℓ) ∈ ℝ^{m+1} on V × (−1, 2): it is C¹ on a domain
  of dimension m, and the crossing gives the zero (σ, τ) = (φ^{−1}(x), t) because g_t = g_0 at points where w = 0. For a vertex with
  w(v) = 0, g_t(v) = g_0(v) ≠ ℓ by (G0).
- (G2): (t, x, x') ↦ (∇_S g_t(x), g_t(x) − ℓ, ∇_{S'} g_t(x'), g_t(x') − ℓ) on (−1,2) × {(x, x') ∈ S × S' : x ≠ x'}: C¹, domain of
  dimension 1 + m + m' < m + m' + 2; densities bounded on compacts by the two-point part of (H2).
- (G4): (x, σ) ↦ (∇g_0(x), ∇²g_0(x) φ_c(σ)) on ℝ^d × V_c, domain dimension 2d − 1, target 2d, γ-Hölder, 2dγ > 2d − 1; same for G.
- (G3): suppose there are infinitely many crossings. By compactness of [0,1] × B they accumulate at some (t̄, x̄), along a sequence
  (t_n, x_n) of distinct crossings lying in one stratum S. By continuity ∇_S g_{t̄}(x̄) = 0 and g_{t̄}(x̄) = ℓ. Let S̄ be the stratum of x̄
  (S̄ ⊂ closure(S)); since the tangent space of S̄ is contained in that of S, (t̄, x̄) is a crossing. If S̄ ≠ S, some e_k normal to S̄ is
  tangent to S and ∂_k g_{t̄}(x̄) = lim ∂_k g_{t_n}(x_n) = 0, contradicting (G1). If S̄ = S, the map Ψ_S(t, x) = (∇_S g_t(x), g_t(x) − ℓ)
  has Jacobian matrix [[∇²_S g_t, ∇_S w], [(∇_S g_t)^⊤, w]], whose determinant at a zero is w(x) det ∇²_S g_t(x) ≠ 0 by (G1), so Ψ_S is
  injective near (t̄, x̄) (inverse function theorem): contradiction. At a vertex, t ↦ g_t(v) − ℓ is affine and not constantly zero by (G0),
  so there is at most one crossing. ∎

**Lemma 4.3 (path-jump lemma).** Let g, w ∈ C²(ℝ^d), g_t = g + t w, and assume (G0)–(G3) of Lemma 4.2 (with the full (G1)). Then for
⋆ ∈ {ES, LS}:
- (a) N_⋆(g_1) − N_⋆(g_0) = Σ_c ε_c over the crossings c, with ε_c ∈ {−1, 0, 1}; in particular |N_⋆(g_1) − N_⋆(g_0)| ≤ #crossings.
- (b) If c = (t*, x*) is a crossing with x* ∈ B° and ∇²g_{t*}(x*) negative definite (a non-degenerate interior local maximum at level
  ℓ), then ε_c = sign w(x*), for both ES and LS.

*Proof.* Let 0 < t_1 < … < t_K < 1 be the crossing times ((G0), (G2), (G3)). On every closed interval [a, b] free of crossing times,
N_⋆(g_t) is constant by BMM25 Lemma 4.1 applied to g_a + u (b − a) w, u ∈ [0, 1]. So it suffices to show that for each crossing
c = (t₀, x), ε_c := N_⋆(g_{t₀+s}) − N_⋆(g_{t₀−s}) (constant for small s > 0) lies in {−1, 0, 1}, and equals sign w(x) in case (b).

*Claim R (localisation).* Let S be the stratum of x. There is an open ball W₀ ∋ x such that for every χ ∈ C_c^∞(W₀) with
0 ≤ χ ≤ 1 and χ ≡ 1 on a neighbourhood V of x, and all sufficiently small s ≠ 0, N_⋆(g_{t₀+s}) = N_⋆(g_{t₀} + s χ w).
*Proof of Claim R.* Choose W₀ so small that: W₀ meets only S and the strata S' whose closure contains S; on closure(W₀),
|∇_{S'} g_{t₀}| ≥ c₀ > 0 on every such S' ≠ S (possible because some normal partial ∂_k g_{t₀}(x), e_k tangent to S', is non-zero by
(G1)); if m ≥ 1, x is the only zero of ∇_S g_{t₀} in closure(W₀) ∩ S and det ∇²_S g_{t₀} ≠ 0 there; and w ≠ 0 on closure(W₀).
Put G(s, u) := g_{t₀} + s χ w + u (1 − χ) w, so G(s, s) = g_{t₀+s} and G(s, 0) = g_{t₀} + s χ w. (i) On V, G(s, u) = g_{t₀} + s w. Its
stratified critical points in V ∩ B: none in strata S' ≠ S for |s| ‖w‖_{C¹} < c₀; in S (m ≥ 1), by the inverse function theorem a
unique one x_s, with |x_s − x| = O(s) and level g_{t₀}(x_s) + s w(x_s) = ℓ + s w(x) + O(s²) ≠ ℓ for small s ≠ 0 (because
∇_S g_{t₀}(x) = 0); if x is a vertex, the level at x is ℓ + s w(x) ≠ ℓ. (ii) On the compact set B ∖ V, g_{t₀} has no crossing ((G2)),
so ε₀ := inf_{y ∈ B∖V} (|∇_{S_y} g_{t₀}(y)| + |g_{t₀}(y) − ℓ|) > 0: if the infimum were 0, a minimizing sequence in a fixed stratum S'
would converge to y ∈ B ∖ V in a stratum S_y ⊂ closure(S'), and |∇_{S_y} g(y)| ≤ lim |∇_{S'} g(y_n)| = 0, g(y) = ℓ, a crossing.
Hence G(s, u) has no crossing on B ∖ V once (|s| + |u|) ‖w‖_{C¹(B)} (1 + ‖χ‖_{C¹}) < ε₀/2. So for small s ≠ 0 and all u between 0 and s,
G(s, u) has no stratified critical point at level ℓ in B, and BMM25 Lemma 4.1 applied to u ↦ G(s, 0) + u (1 − χ) w gives
N_⋆(G(s, s)) = N_⋆(G(s, 0)). ∎

(a) By Claim R, ε_c = N_⋆(g_{t₀} + s χ w) − N_⋆(g_{t₀} − s χ w) for small s > 0. Apply BMM25 Lemma 2.2 to g := g_{t₀} (non-degenerate
stratified critical point at x at level ℓ, by (G1) and §2), with W ⊂ W₀ as small as that lemma requires, supp χ ⊂ W, and
h := sign(w(x)) χ w ∈ C²_c(W), h(x) = |w(x)| > 0. It gives N_⋆(g + s h) = k', N_⋆(g − s h) = k for small s > 0, with |k − k'| ≤ 1; so
ε_c = ±(k' − k) ∈ {−1, 0, 1}.

(b) Suppose w(x*) > 0 (the other case is symmetric, with the roles of ± exchanged). Choose ρ > 0 with B(x*, 2ρ) ⊂ B° ∩ W₀,
∇²g_{t₀} ≤ −λ' I and w > 0 on B(x*, 2ρ), and χ ≡ 1 on B(x*, ρ), supp χ ⊂ B(x*, 2ρ) =: W. Taylor's formula along segments gives
g_{t₀}(y) ≤ ℓ − (λ'/2)|y − x*|² on W. Let g^± := g_{t₀} ± s χ w, s > 0 small. Then:
- g^− ≤ g_{t₀} < ℓ on W ∖ {x*} and g^−(x*) = ℓ − s w(x*) < ℓ, so {g^− ≥ ℓ} ∩ W = ∅;
- {g^+ ≥ ℓ} ∩ W ⊂ B(x*, (2 s ‖w‖_∞/λ')^{1/2}) ⊂ B(x*, ρ/2), and on B(x*, ρ), g^+ = g_{t₀} + s w has Hessian ≤ −λ'/2 I (s small), so
  E^in := {g^+ ≥ ℓ} ∩ W is a compact convex set containing a neighbourhood of x* (g^+(x*) = ℓ + s w(x*) > ℓ);
- g^+ = g^− off W.
Hence {g^+ ≥ ℓ} = {g^− ≥ ℓ} ⊔ E^in, where E^in = {g^+ ≥ ℓ} ∩ B(x*, ρ/2) is open and closed in {g^+ ≥ ℓ}, connected, and contained in
B°. So the components of {g^+ ≥ ℓ} are those of {g^− ≥ ℓ} (with the same "contained in B°" status) plus E^in: N_ES(g^+) =
N_ES(g^−) + 1. Likewise {g^+ = ℓ} = {g^− = ℓ} ⊔ ∂E^in: inside B(x*, ρ) a point with g^+ = ℓ < max g^+ has ∇g^+ ≠ 0 (strict concavity),
so {g^+ = ℓ} ∩ W is exactly the topological boundary of the convex body E^in, which is homeomorphic to S^{d−1} and connected because
d ≥ 2; so N_LS(g^+) = N_LS(g^−) + 1. By Claim R (with s and −s), ε_c = N_⋆(g^+) − N_⋆(g^−) = +1. ∎

**Lemma 4.4 (Kac–Rice upper bound via the area formula).** Let D ⊂ ℝ^k be open, Ψ : D → ℝ^k a.s. C¹, Y : D → ℝ^p a.s. continuous,
with (Ψ(z), DΨ(z), Y(z)) jointly Gaussian (any mean) and Ψ(z) non-degenerate for each z. Let y₀ ∈ ℝ^k and O ⊂ ℝ^p open, and assume
that a.s. every z ∈ D with Ψ(z) = y₀ and Y(z) ∈ O has det DΨ(z) ≠ 0. Put 𝔍(z, y) := E[|det DΨ(z)| 1_O(Y(z)) | Ψ(z) = y] p_{Ψ(z)}(y)
(regression version). Then for every ε₀ > 0,

  E #{z ∈ D : Ψ(z) = y₀, Y(z) ∈ O} ≤ ∫_D sup_{|y − y₀| ≤ ε₀} 𝔍(z, y) dz.

*Proof.* Let Z be the counted set and n(y) := #{z ∈ D : Ψ(z) = y, Y(z) ∈ O}. A.s. each point of Z is a non-degenerate zero of
Ψ − y₀; for any finite subset {z_1, …, z_N} ⊂ Z the inverse function theorem and continuity of Y give disjoint neighbourhoods U_j with
Y(U_j) ⊂ O and Ψ(U_j) ⊃ B(y₀, ε₁), so n(y) ≥ N for |y − y₀| < ε₁. Hence #Z ≤ liminf_{y→y₀} n(y) ≤ liminf_{ε→0} ∫ φ_ε(y − y₀) n(y) dy for
continuous probability densities φ_ε supported in B(0, ε). By the area formula (on compact subsets of D, then monotone convergence),
∫ φ_ε(y − y₀) n(y) dy = ∫_D φ_ε(Ψ(z) − y₀) 1_O(Y(z)) |det DΨ(z)| dz. By Fatou and Tonelli,
E #Z ≤ liminf_ε ∫_D ∫ φ_ε(y − y₀) 𝔍(z, y) dy dz ≤ ∫_D sup_{|y−y₀|≤ε₀} 𝔍(z, y) dz. ∎

**Corollary 4.5 (the counts used below).** Let G, s, w be as at the start of §4, put ψ̄ := |w| + |∇w| and
Ξ(x) := max_{|α| ≤ 2} (|∂^α s(x)| + |∂^α w(x)|). There is C, depending only on d, ℓ and the constants in (H1)–(H2) (and on r' and
δ̄ in (c)), such that:
- (a) N_c(g_0; B°), the number of critical points of g_0 in B°, satisfies E N_c ≤ C ∫_{B°} (1 + Ξ(x))^d dx.
- (b) For each stratum S of B (dimension m ≥ 1), E #{crossings in [0,1] × S} ≤ C ∫_S ψ̄(x) (1 + Ξ(x))^m dv_S(x); for a vertex v,
  E #{crossings at v} ≤ C |w(v)|.
- (c) For an open set O_v ⊂ ℝ^d, δ' ∈ (0, δ̄] and r' > 0, let Π be the number of pairs (v, c) where v ∈ O_v is a critical point of G
  with |G(v) − ℓ| < δ' and c = (t, x) is a crossing with |x − v| > r'. Then
  E Π ≤ C δ' |O_v| [ Σ_{S : m ≥ 1} ∫_S ψ̄(x) (1 + Ξ(x))^{2d} dv_S(x) + Σ_{vertices u} |w(u)| ].

*Proof.* All zeros counted are a.s. non-degenerate by Lemma 4.2 ((G4) for critical points; (G1) for crossings, whose Jacobian
determinant is w(x) det ∇²_S g_t(x) at a zero; for pairs the Jacobian matrix is block-triangular with determinant
det ∇²G(v) · w(x) det ∇²_S g_t(x)). Apply Lemma 4.4 with ε₀ = 1.
(a) Ψ = ∇g_0, no mark. Given ∇g_0(x) = y, ∇²G(x) is Gaussian with covariance ≤ Var ∇²G(x) and mean linear in y − ∇s(x) with bounded
coefficients; Hadamard gives E[|det ∇²g_0(x)| | ·] ≤ C(1 + Ξ(x))^d, and p_{∇g_0(x)} ≤ C by (H2).
(b) Ψ(t, x) = (∇_S g_t(x), g_t(x)), y₀ = (0, ℓ), D = (0,1) × S (no crossing at t ∈ {0,1} by (G0)). Given Ψ = y = (y', y''), the last
row of DΨ is (y'^⊤, w(x)); expanding along it and using Hadamard, |det DΨ| ≤ (|w(x)| + m |y'| |∇_S w(x)|)(1 + ‖∇²_S g_t(x)‖)^m, and
the conditional moments of ∇²_S g_t(x) are ≤ C(1 + |ℓ| + Ξ(x))^m as in (a); p_Ψ ≤ C. For a vertex, a crossing at v means
G(v) ∈ ℓ − s(v) − [0,1] w(v), of probability ≤ C|w(v)|, and there is at most one.
(c) Ψ(v, t, x) = (∇G(v), ∇_S g_t(x), g_t(x)) on {(v, t, x) ∈ O_v × (0,1) × S : |x − v| > r'}, mark Y = G(v), O = (ℓ − δ', ℓ + δ').
The vector (G(v), ∇G(v), ∇_S G(x), G(x)) is a sub-vector of the two-point vector, non-degenerate uniformly on |x − v| ≥ r' by (H2)
(for F₁: Lemma 2.2(b) and Property (P), uniformly on the whole space). So p_Ψ ≤ C and the conditional density of G(v) given Ψ is ≤ C;
integrating the mark over an interval of length 2δ' and bounding the conditional moments of the two determinants (Cauchy–Schwarz,
Hadamard) gives 𝔍 ≤ C δ' ψ̄(x)(1 + Ξ(x))^{2d}. Vertices: Ψ = ∇G(v), mark (G(v), G(u)) in an open neighbourhood of
(ℓ − δ', ℓ + δ') × (ℓ − s(u) − [0,1] w(u)) of measure ≤ 2δ' (|w(u)| + η') with η' ↓ 0, and the joint conditional density of
(G(v), G(u)) given ∇G(v) is bounded. ∎

**Lemma 4.6 (component counts are dominated by critical points).** A.s., N_ES(F) + N_LS(F) ≤ 2 N_c(F; B°); in particular
E N_⋆(R) ≤ C R^d < ∞.

*Proof.* By Lemma 4.1 applied to (∇F, F − ℓ) on ℝ^d (C¹, d < d + 1), a.s. F has no critical point at level ℓ in ℝ^d.
ES: a component C ⊂ B° of {F ≥ ℓ} is compact; let x_C be a maximum point of F on C. If F(x_C) = ℓ, then C ⊂ {F = ℓ}; but near any
x ∈ C we have ∇F(x) ≠ 0, so every neighbourhood of x contains points of {F > ℓ} joined to x by a segment in {F ≥ ℓ}, and these points
belong to C: contradiction. So F(x_C) > ℓ, a ball around x_C lies in {F > ℓ}, hence in C, and x_C is a local maximum of F, a critical
point in B°. Distinct components give distinct points. LS: a component Σ ⊂ B° of {F = ℓ} is a compact connected C² hypersurface; by the Jordan–Brouwer
separation theorem ℝ^d ∖ Σ has exactly two components, and the bounded one, U_Σ, lies in B° (the connected set ℝ^d ∖ B° does not meet
Σ and is unbounded). On a thin inner collar of Σ (connected), F − ℓ ≠ 0; let O_Σ be the component of {F ≠ ℓ} containing it. Then
O_Σ ⊂ U_Σ, F = ℓ on ∂O_Σ and F − ℓ has constant sign on O_Σ, so |F − ℓ| has an interior maximum: a critical point in O_Σ. The map
Σ ↦ O_Σ is injective: if O_Σ = O_{Σ'} =: O with Σ ≠ Σ', then Σ' ⊂ closure(O) ∖ Σ ⊂ U_Σ; the connected unbounded set ℝ^d ∖ U_Σ misses
Σ', so it lies in the unbounded component of ℝ^d ∖ Σ', i.e. U_{Σ'} ⊂ U_Σ; then Σ ⊂ closure(O) ⊂ U_{Σ'} ∪ Σ' ⊂ U_Σ, which is
impossible. Distinct O_Σ are disjoint, so the critical points found are distinct. Finally Corollary 4.5(a) with s = w = 0 gives E N_c(F; B°) ≤ C R^d. ∎

---

## 5. Proof of P1

**Theorem P1.** In the setting of §2 (d ≥ 2, q ∈ C³, q ≢ 0, |∂^α q| ≤ A(1+|x|)^{−β} for |α| ≤ 3, β > d, no condition on ∫q), for
every ℓ ∈ ℝ and ⋆ ∈ {ES, LS} there are c > 0 and R₀ < ∞ such that Var N_⋆(R) ≥ c R^d for all R ≥ R₀.

By Lemma 4.6, E N_⋆(R) < ∞. If E N_⋆(R)² = ∞ the variance is infinite and there is nothing to prove, so assume E N_⋆(R)² < ∞. Write
N(g) := N_⋆(B_R, g, ℓ).

### 5.1 Fixed objects and the order of the constants

1. e₀ as in Lemma 2.3. Since ψ₀ = q∗e₀ ≢ 0, fix x₀ with ψ₀(x₀) ≠ 0; replacing e₀ by −e₀ we may assume ψ₀(x₀) > 0. Put
   a₀ := ψ₀(x₀)/2, choose ρ₀ ∈ (0, 1] with ψ₀ ≥ a₀ on B(x₀, 2ρ₀), and put η₀ := a₀/2.
2. λ₀ := 1, c_H := 2, 𝓗 := {H ∈ Sym_d : H ≤ −λ₀ I, ‖H‖ ≤ c_H}, with interior 𝓗° = {H < −λ₀ I, ‖H‖ < c_H} ∋ −(3/2) I.
3. Λ < ∞ as in Lemma 5.2 below; it depends only on d, q, e₀, ℓ, c_H, γ.
4. r ∈ (0, ρ₀] with Λ r^γ ≤ λ₀/4; K₀ := (1 + ρ₀/r)^d bounds the number of r-separated points in a ball of radius ρ₀/2.
5. c₅ (Lemma 5.2) and C₁, C₂, C_L (Lemma 5.5) depend on the objects above and not on δ ∈ (0, 1/2], L ≥ L₀ := 2|x₀| + 6, R or i.
6. δ ∈ (0, 1/2] satisfying (δ1) 2δ(3‖ψ₀‖_{C²} + η₀) ≤ λ₀/4, δ(3‖ψ₀‖_{C²} + η₀) < λ₀ r/8 and δ a₀ ≤ 1, and (δ2) δ ≤ c_T/(16 C₁), with
   c_T := p₀² c₅, p₀ := P(ζ ∈ [2, 3]) for ζ ~ N(0,1). (Here ‖φ‖_{C²(U)} := Σ_{|α|≤2} sup_U |∂^α φ|, so that |∇φ| ≤ ‖φ‖_{C²} and the
   operator norm satisfies ‖∇²φ‖ ≤ 2‖φ‖_{C²}.)
7. An integer L ≥ L₀ with 2 C_L L^{−β} ≤ 1/4 and 2 C₂ (C_L L^{−β})^{1/2} ≤ c_T/8.
8. R₀ := 2L.

With these δ and L take the split of Lemma 2.3: F = F₁ + δ Σ_j ζ_j ψ_j. Put z_i := y_i + x₀, U_i := B(z_i, 2ρ₀),
η_i := Σ_{j≠i} ζ_j ψ_j, so F = F₁ + δ ζ_i ψ_i + δ η_i and ψ_i ≥ a₀ on U_i. Let
J_R := {j ∈ ℤ^d : |y_j|_∞ ≤ R − L/2}. For i ∈ J_R and x ∈ U_i, |x − y_i|_∞ ≤ |x₀| + 2 < L/2, so U_i ⊂ B°. For R ≥ 2L,
#J_R = (2⌊R/L − 1/2⌋ + 1)^d ≥ (2R/L − 2)^d ≥ (R/L)^d.

### 5.2 Variance reduction

For i ∈ J_R let F^{(i)} := F + δ(ζ'_i − ζ_i) ψ_i (the field with ζ_i replaced by ζ'_i; it has the law of F),
D_i := N(F) − N(F^{(i)}), and H_i := σ(F₁, (ζ_j)_{j ∉ J_R}, ζ_i, ζ'_i).

**Lemma 5.1.** Var N(F) ≥ ½ Σ_{i ∈ J_R} E[(E[D_i | H_i])²].

*Proof.* Put X₀ := (F₁, (ζ_j)_{j ∉ J_R}); it is independent of the i.i.d. family (ζ_j)_{j ∈ J_R}, and N(F) is a square-integrable function
of (X₀, (ζ_j)_{j∈J_R}). By the law of total variance, Var N ≥ E Var(N | X₀). Conditionally on X₀, the variables
N_i := E[N | X₀, ζ_i] − E[N | X₀] (i ∈ J_R) are orthogonal projections of N − E[N | X₀] onto mutually orthogonal subspaces (functions of
ζ_i with zero conditional mean; orthogonal by independence of the ζ_i), so Σ_i E[N_i² | X₀] ≤ Var(N | X₀) (Bessel). With
a_i(z) := E[N | X₀, ζ_i = z] we get 2 E[N_i² | X₀] = E[(a_i(ζ_i) − a_i(ζ'_i))² | X₀], and a_i(ζ_i) − a_i(ζ'_i) = E[D_i | H_i] because
(ζ_j)_{j ∈ J_R ∖ {i}} is independent of (X₀, ζ_i, ζ'_i). ∎

For any event T ∈ H_i and any H_i-measurable σ with |σ| = 1 on T, writing E[D_i | H_i] = −σ + E[D_i + σ | H_i] and using
(b + e)² ≥ b² − 2|b||e| and conditional Jensen,

  E[(E[D_i | H_i])²] ≥ P(T) − 2 E[|D_i + σ| 1_T].   (5.1)

### 5.3 Near-level local maxima of the background F₁ (Kac–Rice lower bound)

For i ∈ ℤ^d define the closed-mark count

  n_i := #{v ∈ B̄(z_i, ρ₀/2) : ∇F₁(v) = 0, |F₁(v) − ℓ| ≤ δ a₀, ∇²F₁(v) ∈ 𝓗} on the event {[∇²F₁]_{γ, U_i} ≤ Λ},

and n_i := 0 off that event; let A_i(δ) := {n_i ≥ 1}. A point counted by n_i is called a *designated maximum*.

**Lemma 5.2 (lower bound).** There is Λ < ∞ (depending on d, q, e₀, ℓ, c_H, γ only) such that for all v, i, δ ∈ (0, 1/2], L ≥ 2,
|u − ℓ| ≤ 1 and ‖H‖ ≤ c_H, P([∇²F₁]_{γ, U_i} < Λ | (F₁, ∇F₁, ∇²F₁)(v) = (u, 0, H)) ≥ 1/2 (regression version). With r and K₀ as in
§5.1: n_i ≤ K₀, and P(A_i(δ)) ≥ c₅ δ with c₅ > 0 independent of δ ∈ (0, 1/2] with δa₀ ≤ 1, L ≥ 2 and i.

*Proof.* *Choice of Λ.* Let V := (F₁, ∇F₁, ∇²F₁)(v) and b_v(x) := Cov(F₁(x), V) Var(V)^{−1}, so F₁ = F₁^⊥ + b_v(·) V with F₁^⊥
independent of V. By Property (P), Var(V)^{−1} is bounded uniformly; by the increment bound of Lemma 2.1, x ↦ Cov(∂^α F₁(x), V)
(|α| ≤ 2) is Lipschitz with a uniform constant, so [∇²b_v]_{γ, U_i} ≤ C. Hence E[∇²F₁^⊥]_{γ,U_i} ≤ E[∇²F₁]_{γ,U_i} + C E|V| ≤ C', and
the conditional law in question is that of [∇²F₁^⊥ + ∇²b_v · (u, 0, H)]_{γ,U_i}, whose mean is ≤ C' + C(|ℓ| + 1 + c_H). Markov's
inequality gives the claim with Λ := 2(C' + C(|ℓ| + 1 + c_H)).

*Separation.* Let y ∈ ℝ^d and let v ≠ v' in B̄(z_i, ρ₀/2) satisfy ∇F₁(v) = ∇F₁(v') = y, ∇²F₁(v), ∇²F₁(v') ∈ 𝓗, on
{[∇²F₁]_{γ,U_i} ≤ Λ}. On B(v, r) ⊂ U_i we have ∇²F₁ ≤ (−λ₀ + Λ r^γ) I ≤ −(3/4)λ₀ I, so x ↦ F₁(x) − y·x is strictly concave there with
critical point v, hence has no other critical point in B(v, r): |v − v'| ≥ r. Thus the count n(y) of such points with
|F₁(v) − ℓ| ≤ δ a₀ satisfies n(y) ≤ K₀ for every y, and n(0) = n_i.

*Upper semicontinuity at y = 0.* If y_k → 0 and n(y_k) ≥ m for all k, choose m counted points for each y_k; by compactness and
r-separation they converge (along a subsequence) to m distinct points, which are counted by n(0) because all the marks are closed
conditions, continuous in v. Hence limsup_{y→0} n(y) ≤ n(0).

*Reverse Fatou.* Let φ_ε be continuous probability densities supported in B(0, ε) and n_ε := ∫ φ_ε(y) n(y) dy ≤ K₀. Then
limsup_ε n_ε ≤ n(0), so E n_i ≥ limsup_ε E n_ε. By the area formula on K := B̄(z_i, ρ₀/2),
n_ε = ∫_K φ_ε(∇F₁(v)) 1_𝓜(v) |det ∇²F₁(v)| dv, where 1_𝓜(v) is the indicator of the closed marks. Conditioning on ∇F₁(v) by regression
(F₁ = F₁^{⊥v} + a_v(·) ∇F₁(v), F₁^{⊥v} independent of ∇F₁(v)), E n_ε = ∫_K ∫ φ_ε(y) 𝔍(v, y) dy dv with
𝔍(v, y) = E[1_𝓜 |det ∇²F₁| evaluated on F₁^{⊥v} + a_v y] p_{∇F₁(v)}(y). Replace 1_𝓜 by the indicator 1_{𝓜°} of the open marks
(|F₁(v) − ℓ| < δ a₀, ∇²F₁(v) ∈ 𝓗°, [∇²F₁]_{γ,U_i} < Λ), which is smaller and is lower semicontinuous in y pointwise (all marks depend
continuously on y). Fatou's lemma, first in y and then in (v, ω), gives E n_i ≥ ∫_K 𝔍°(v, 0) dv, where

  𝔍°(v, 0) ≥ λ₀^d p_{∇F₁(v)}(0) P(|F₁(v) − ℓ| < δ a₀, ∇²F₁(v) ∈ 𝓗°, [∇²F₁]_{γ,U_i} < Λ | ∇F₁(v) = 0)
          ≥ λ₀^d p_{∇F₁(v)}(0) · ½ ∫_{|u−ℓ|<δa₀} ∫_{𝓗°} p_{(F₁(v), ∇²F₁(v)) | ∇F₁(v)=0}(u, H) dH du ≥ c δ,

using |det H| ≥ λ₀^d on 𝓗, the choice of Λ, and the fact that the centred Gaussian densities involved have covariances bounded above
and below uniformly (Property (P), Schur complements), hence are bounded below on the compact set [ℓ − 1, ℓ + 1] × 𝓗 (of positive
measure). So E n_i ≥ c δ |K| and P(A_i(δ)) ≥ E n_i / K₀ ≥ c₅ δ. ∎

### 5.4 The events

  T_i := A_i(δ) ∩ {ζ_i ∈ [−3, −2], ζ'_i ∈ [2, 3]},   L_i := {‖η_i‖_{C²(U_i)} > η₀},   σ_i := sign(ζ'_i − ζ_i).

T_i ∈ σ(F₁, ζ_i, ζ'_i) ⊂ H_i, σ_i is H_i-measurable and σ_i = +1 on T_i, P(T_i) = p₀² P(A_i(δ)) ≥ c_T δ, and L_i ∈ σ(ζ_j : j ≠ i) is
independent of T_i.

### 5.5 The local mechanism

**Lemma 5.3 (deterministic local mechanism).** Assume (δ1) and i ∈ J_R. On T_i ∩ L_i^c let v be a designated maximum and consider the
path g_t := F + t w, w := δ(ζ'_i − ζ_i) ψ_i, t ∈ [0, 1] (so g_0 = F and g_1 = F^{(i)}). Then:
- (a) for every t, ∇²g_t ≤ −(λ₀/2) I on B(v, r), and g_t has exactly one critical point x_t in B(v, r); moreover x_t ∈ B(v, r/2);
- (b) h(t) := g_t(x_t) is continuous and strictly increasing, with h(0) < ℓ < h(1);
- (c) the path has exactly one crossing (t*, x*) with x* ∈ B(v, r). It satisfies x* ∈ B(v, r/2) ⊂ B°, ∇²g_{t*}(x*) ≤ −(λ₀/2) I and
  w(x*) ≥ 4δ a₀ > 0.

*Proof.* B(v, r) ⊂ B(z_i, 3ρ₀/2) ⊂ U_i ⊂ B°. On U_i, g_t = F₁ + δ u(t) ψ_i + δ η_i with u(t) := ζ_i + t(ζ'_i − ζ_i) ∈ [−3, 3].
(a) On B(v, r), ∇²F₁ ≤ −(3/4)λ₀ I (as in Lemma 5.2) and ‖δ u(t) ∇²ψ_i + δ ∇²η_i‖ ≤ 2δ(3‖ψ₀‖_{C²} + η₀) ≤ λ₀/4 by (δ1) and L_i^c, so
∇²g_t ≤ −(λ₀/2) I there and g_t has at most one critical point in B(v, r). Since ∇F₁(v) = 0,
|∇g_t(v)| ≤ δ(3‖ψ₀‖_{C²} + η₀) < λ₀ r/8. For |x − v| = r/2, Taylor's formula gives
g_t(x) ≤ g_t(v) + |∇g_t(v)| r/2 − (λ₀/4)(r/2)² < g_t(v), so the maximum of g_t on B̄(v, r/2) is attained at an interior critical point,
which is x_t.
(b) h(t) = max_{B̄(v, r/2)} g_t is continuous. For t < t', h(t') ≥ g_{t'}(x_t) = h(t) + (t' − t) w(x_t) > h(t), since
w = δ(ζ'_i − ζ_i) ψ_i ≥ 4δ a₀ on U_i. As F₁ is strictly concave on B(v, r) with ∇F₁(v) = 0, F₁ ≤ F₁(v) ≤ ℓ + δa₀ there; with
ζ_i ≤ −2, ψ_i ≥ a₀ and |η_i| ≤ η₀ = a₀/2: h(0) = g_0(x_0) ≤ ℓ + δa₀ − 2δa₀ + δa₀/2 < ℓ. Likewise, with ζ'_i ≥ 2 and
F₁(v) ≥ ℓ − δa₀: h(1) ≥ g_1(v) ≥ ℓ − δa₀ + 2δa₀ − δa₀/2 > ℓ.
(c) B° is the top stratum, so a crossing (t, x) with x ∈ B(v, r) is a critical point of g_t in B(v, r) at level ℓ, i.e. x = x_t with
h(t) = ℓ. By (b) there is exactly one such t* ∈ (0, 1). The rest follows from (a) and w ≥ 4δa₀ on U_i. ∎

**Lemma 5.4.** Let V_i := {v' ∈ B(z_i, ρ₀) : ∇F₁(v') = 0, |F₁(v') − ℓ| < 2δa₀}, and let Π_i be the number of pairs (v', c) with
v' ∈ V_i and c = (t, x) a crossing of the path of Lemma 5.3 with |x − v'| > r/2. Let M_i be the total number of crossings of that path.
Almost surely: |D_i| ≤ M_i; and on T_i ∩ L_i^c, |D_i + σ_i| ≤ Π_i.

*Proof.* Conditionally on (ζ, ζ'), the path is G + s + t w with G = F₁ and deterministic s := δ ζ_i ψ_i + δ η_i, w ∈ C^∞, so by
Lemma 4.2 and Fubini (F₁ is independent of (ζ, ζ')), a.s. the path satisfies (G0)–(G4). By Lemma 4.3(a),
N(F^{(i)}) − N(F) = Σ_c ε_c with |ε_c| ≤ 1, so |D_i| ≤ M_i. On T_i ∩ L_i^c, fix a designated maximum v and the crossing c* = (t*, x*) of
Lemma 5.3(c). It is an interior non-degenerate local-maximum crossing, so ε_{c*} = sign w(x*) = +1 = σ_i by Lemma 4.3(b). Every other
crossing (t, x) has x ∉ B(v, r) by Lemma 5.3(c), so |x − v| ≥ r > r/2; and v ∈ V_i. Hence
|D_i + σ_i| = |Σ_{c ≠ c*} ε_c| ≤ #{c ≠ c*} ≤ Π_i. ∎

(If several designated maxima exist, each produces its own +1 crossing; all but one of them are counted in Π_i, which is consistent.)

### 5.6 Error terms

**Lemma 5.5.** There are C₁, C₂, C_L, independent of δ ∈ (0, 1/2], L ≥ L₀, R and i ∈ J_R, such that:
- (i) E Π_i ≤ C₁ δ²;
- (ii) E[(E[M_i | ζ, ζ'])²]^{1/2} ≤ C₂ δ;
- (iii) P(L_i) ≤ C_L L^{−β}.

*Proof.* By Lemma 2.3(i), |∂^α ψ_j(x)| ≤ C(1 + |x − y_j|)^{−β} for |α| ≤ 2. Hence ψ̄ := |w| + |∇w| ≤ C δ |ζ'_i − ζ_i| (1 + |x − y_i|)^{−β},
and Ξ(x) := max_{|α|≤2}(|∂^α s(x)| + |∂^α w(x)|) ≤ C(|ζ_i| + |ζ'_i| + Θ(x)), Θ(x) := Σ_j |ζ_j| (1 + |x − y_j|)^{−β}. Since β > d and the
y_j form a lattice of spacing L ≥ 2, Σ_j (1 + |x − y_j|)^{−β} ≤ C uniformly in x and L, so ‖Θ(x)‖_{L^p} ≤ C_p and
E[|ζ'_i − ζ_i|^2 (1 + Ξ(x))^{4d}] ≤ C uniformly. For every face S of dimension m ≤ d < β,
∫_S (1 + |x − y_i|)^{−β} dv_S(x) ≤ ∫_{ℝ^m} (1 + |x'|)^{−β} dx' < ∞, and there are 3^d faces. All constants of Corollary 4.5 are uniform in δ, L
and the base point, because F₁ satisfies (H1)–(H2) with constants controlled by Property (P) and Lemma 2.3(iii).
(i) Corollary 4.5(c), applied conditionally on (ζ, ζ') with G = F₁, O_v = B(z_i, ρ₀), δ' = 2δa₀ ≤ a₀ =: δ̄, r' = r/2, gives
E[Π_i | ζ, ζ'] ≤ C δ [Σ_S ∫_S ψ̄ (1 + Ξ)^{2d} dv_S + Σ_u |w(u)|]; taking expectations with the bounds above, E Π_i ≤ C₁ δ².
(ii) Corollary 4.5(b) gives E[M_i | ζ, ζ'] ≤ C Σ_S ∫_S ψ̄ (1 + Ξ)^d dv_S + C Σ_u |w(u)|; Minkowski's integral inequality in L²(P) and the
bounds above give ‖E[M_i | ζ, ζ']‖_{L²} ≤ C₂ δ.
(iii) For x ∈ U_i and j ≠ i, |x − y_j| ≥ L|i − j| − |x₀| − 2 ≥ L|i − j|/2 (L ≥ L₀). So
P(L_i) ≤ η₀^{−1} Σ_{j≠i} E|ζ_j| ‖ψ_j‖_{C²(U_i)} ≤ C Σ_{k ≠ 0} (L|k|/2)^{−β} = C_L L^{−β}, the sum converging because β > d. ∎

### 5.7 Assembly

Fix i ∈ J_R and apply (5.1) with T = T_i, σ = σ_i. Split 1_{T_i} = 1_{T_i ∩ L_i^c} + 1_{T_i ∩ L_i}. By Lemma 5.4,
E[|D_i + σ_i| 1_{T_i ∩ L_i^c}] ≤ E Π_i ≤ C₁δ², and |D_i + σ_i| ≤ 1 + M_i, so, using the independence of T_i and L_i, the
σ(ζ)-measurability of L_i and Cauchy–Schwarz,

  E[|D_i + σ_i| 1_{T_i ∩ L_i}] ≤ P(T_i) P(L_i) + E[E[M_i | ζ, ζ'] 1_{L_i}] ≤ C_L L^{−β} P(T_i) + C₂ δ (C_L L^{−β})^{1/2}.

Therefore, by the choices (δ2) and 7 in §5.1 and P(T_i) ≥ c_T δ,

  E[(E[D_i | H_i])²] ≥ P(T_i)(1 − 2C_L L^{−β}) − 2C₁δ² − 2C₂δ(C_L L^{−β})^{1/2} ≥ (3/4)c_T δ − c_T δ/8 − c_T δ/8 = c_T δ/2.

By Lemma 5.1 and #J_R ≥ (R/L)^d for R ≥ R₀ = 2L,

  Var N_⋆(R) ≥ ½ · #J_R · c_T δ/2 ≥ (c_T δ / (4 L^d)) R^d.   ∎

### 5.8 Remarks on the proof

- **∫q is never used.** The only properties of q that enter are the regularity and decay (Lemmas 2.1 and 2.3(i), and the
  summability Σ_j (1+|x−y_j|)^{−β} < ∞, which needs β > d) and q ≢ 0 (non-degeneracy, through the support of |q̂|², and ψ₀ ≢ 0).
  So the proof covers ∫q = 0, e.g. q = Δ(e^{−|x|²/2}) or any derivative of a Schwartz function. It covers ℓ = 0 and every ℓ ≠ 0
  (ℓ enters only through Λ and the lower bound on a Gaussian density near level ℓ), and both counts ES and LS.
- **Mechanism.** The variance is produced by the exact Gaussian split F = F₁ + δ Σ ζ_j ψ_j. Resampling one coefficient ζ_i moves the
  value of an isolated, strongly concave local maximum of the background across ℓ. That creates or destroys exactly one small component
  (ES) or one small level sphere (LS), and the jump is computed exactly by Lemma 4.3(b). All other effects of the resampling are of
  order δ² (Lemma 5.5(i), a two-point Kac–Rice bound) or come from rare large contributions of the other coefficients
  (Lemma 5.5(ii)–(iii)). No level shift, chaos expansion or first-chaos projection is used. In particular nothing requires the
  "level-shift" coefficient ∫q (equivalently K̂(0)) to be non-zero.
- **Where d ≥ 2 enters:** only in Lemma 4.3(b) for LS (the boundary of a small convex body is connected). For ES the proof works
  verbatim in d = 1 (not claimed).
- **Uniformity:** all constants are uniform in L and δ by Property (P). That is what makes the order "δ small, then L large" legitimate.

---

## 6. P2: positivity of the BMM25 limiting variance

Assume in addition q ∈ C⁴ and |∂^α q(x)| ≤ A(1+|x|)^{−β} for |α| ≤ 4 (β > d), q ≢ 0.

*Hypotheses of BMM25 Theorem 3 (§3.3).*
- Assumption 1(1): F has a C³ version. This is the argument of Lemma 2.1 with one more derivative: ∂^α q ∈ L¹ ∩ L² for |α| ≤ 4, so the
  fields ∫ ∂^α q(x−y) dW(y), |α| ≤ 3, have Lipschitz L² increments, continuous versions, and are the derivatives of F.
- Assumption 1(2): ∂^α K(x) = ∫ ∂^α q(x+z) q(z) dz → 0 as |x| → ∞ for |α| ≤ 2 (dominated convergence, as in Lemma 2.2(b)).
- Assumption 1(3): the spectral measure is (2π)^{−d}|q̂(ξ)|² dξ with q̂ continuous and ≢ 0, so its support contains an open set.
- Short range: |K| ≤ |q| ∗ |q(−·)|, so ‖K‖_{L¹} ≤ ‖q‖²_{L¹} < ∞.

Hence BMM25 Theorem 3 applies for every ℓ ∈ ℝ and ⋆ ∈ {ES, LS}: Var N_⋆(Λ_R) = σ²_⋆(ℓ) R^d + o(R^d), with BMM25's box
Λ_R = [−R/2, R/2]^d of volume R^d, and BMM25's count (components "which intersect D but not its boundary", i.e. contained in the
interior) is our count. In our notation, N_⋆(Λ_R) = N_⋆(R/2).

*Positivity.* The P2 class is contained in the P1 class (C⁴ ⊂ C³, decay to order 4 implies decay to order 3). By Theorem P1, for
R/2 ≥ R₀, Var N_⋆(Λ_R) = Var N_⋆(R/2) ≥ c (R/2)^d. Therefore σ²_⋆(ℓ) = lim_{R→∞} Var N_⋆(Λ_R)/R^d ≥ c 2^{−d} > 0.

So BMM25's Question 1 ("Is the constant σ² ≥ 0 in Theorem 3 strictly positive in general?") has a positive answer for all
white-noise fields q∗W with q ∈ C⁴, q ≢ 0 and |∂^α q| ≤ A(1+|x|)^{−β}, |α| ≤ 4, β > d, at every level and for both counts, in
every dimension d ≥ 2. This answers the question for this class only. Every stationary field with a spectral density ρ is q∗W for
q = F^{−1}[√ρ], but short-range fields for which this q lacks the C⁴ smoothness or the polynomial decay of order β > d up to four
derivatives are not covered, and neither are fields whose spectral measure is singular.

**Verdict P2: VALID** (given P1).

---

## 7. P3: literature check

**Claim P3.** "Before this work, no lower bound of volume order (equivalently, σ² > 0) for these component counts was known for any
q∗W with ∫q = 0, and none in the range d < β ≤ 5d/2 even when ∫q > 0."

(The parenthetical equivalence holds whenever BMM25 Theorem 3 applies, e.g. in the P2 class: a volume-order lower bound gives
σ² > 0, and σ² > 0 gives Var ≍ R^d.)

### 7.1 What is known, stated precisely

- **BMM24, Theorem 1.3** ("t:posvar"): "Suppose that Assumption 1.1 holds, and in addition that ∫ q(x) dx > 0. Let ⋆ ∈ {ES, LS} and
  ℓ ∈ ℝ. Then σ_⋆(ℓ) > 0", where σ comes from Theorem 1.2: Var[N_⋆(R, ℓ)]/Vol(Λ_R) → σ². Assumption 1.1: q ≠ 0; ∂^α q ∈ L¹ ∩ C
  for |α| ≤ 4 and K = q∗q ∈ C^{10}; decay max_{|α|≤2} |∂^α q(x)| ≤ c|x|^{−β} for |x| ≥ 1 with **β > 9d**. Since q∗W and (−q)∗W have the
  same law, ∫q > 0 may be replaced by ∫q ≠ 0. BMM24's remark after Theorem 1.3 says this condition "is quite natural given that our
  proof generates fluctuations in the component count by exploiting level shifts".
- **BMM24, Remark 3.17 (after the positivity proof):** "the proof of Theorem [1.3] only requires that Assumption [1.1] holds for β > 5d/2
  (taking (3.34) as the definition of σ)". With all moments of critical points finite, it would require only β > d. This is a
  statement about the positivity of the expression (3.34), not a theorem about Var N_⋆. Identifying (3.34) with lim Var/R^d goes
  through the martingale CLT, which BMM24 proves for β > 9d. By BMM24 Remark 3.12 and the moment bounds cited there, it extends to
  β > 3kd/(k−2) for C^{k+1} fields, hence never below β > 3d. This is the origin of the threshold 5d/2 in P3.
- **BMM22, Theorem 2.4** (planar, d = 2). It assumes Assumption 1.1 there (C³ field, normalised, ∂^α κ → 0 for |α| ≤ 2,
  non-degeneracy) and Assumption 2.2 (spectral density bounded below on a neighbourhood of 0; for K ∈ L¹ this means
  ∫K = (∫q)² > 0, i.e. ∫q ≠ 0). It also assumes either the four-arm decay Assumption 2.3 or a spectral singularity at 0. Conclusion:
  if c_⋆ has a positive lower Dini derivative (or a negative upper one) at ℓ, then Var N_⋆(D_R, ℓ) ≥ c R², for open rectangles D
  centred at 0.
- **BMM20a** (planar): under its Assumptions "minimal", "regularity" (max_{|k|≤3} |∂^k K(t)| ≤ c|t|^{−(1+ν)} for |t| ≥ 1, and spectral
  density bounded below near 0) and "Arm decay" (P(Arm₀(r, R)) ≤ c₁(r/R)^{c₂}): c_ES and c_LS are C¹ (main theorem), and the four-arm
  bound of BMM22 Assumption 2.3 holds (Corollary "c:Four arm", numbered 2.12 in BMM22's citation).
- **MV20, Theorem 1.3** ("Sharpness of the phase transition"): for q ∈ L², q(−x) = q(x), q ∈ C³ with |∂^α q| ≤ c|x|^{−(1+ε)}
  (|α| ≤ 3), spectral support containing an open set, D₄ symmetry, weak positivity κ = q∗q ≥ 0, and |∂^α q(x)| < c|x|^{−β} for
  |α| ≤ 1 with **β > 2**: P(Arm₀(r, R)) < c₁(r/R)^{c₂}.
- **HLR** (Hirsch–Lachièze-Rey, *Functional central limit theorem for topological functionals of Gaussian critical points*,
  arXiv:2411.11429): CLTs with non-degenerate limiting variance for Betti numbers of excursion sets under ∫q ≠ 0 ("a condition we
  use to show the positivity of the limiting variance") and decay η > 255d².
- **NS20** (Nazarov–Sodin): a lower bound R^{η} with small η, which is far from volume order. **McAuley, arXiv:2601.04002** (2026):
  "Sufficient conditions for positivity of σ(ℓ) when Φ is an excursion/level-set functional can be found in [bmm22, bmm24, hlr24]",
  all of which need ∫q ≠ 0 (or spectral density positive at 0). **McAuley–Muirhead, arXiv:2501.14707**: the discrete Gaussian
  free field (not of the form q∗W). **BMM25** itself: "At present we only know how to verify σ² > 0 for a restricted class of fields
  [bmm22, bmm23]".

### 7.2 Findings

- **(a) ∫q = 0:** **NEW AS FAR AS WE CAN TELL.** Every volume-order lower bound found (BMM22, BMM24, HLR) assumes ∫q ≠ 0
  (equivalently a spectral density bounded below at the origin), and the authors describe this as intrinsic to their level-shift
  mechanism. BMM25 (2025) and McAuley (2026) list no other positivity criteria. NS20's lower bound is only polynomial with a small
  exponent.
- **(b) "none in the range d < β ≤ 5d/2 even when ∫q > 0":** **INCORRECT AS STATED for d = 2 (partly KNOWN).** Combining BMM22
  Theorem 2.4 with BMM20a (four-arm bound and C¹ densities) and MV20 Theorem 1.3 (arm decay) gives Var N_⋆(R) ≥ c R² for every
  level ℓ with c'_⋆(ℓ) ≠ 0. This applies to planar fields q∗W with q symmetric, D₄-symmetric, κ ≥ 0, ∫q > 0 and polynomial decay
  β > 2 = d (with three decaying derivatives). Example: q(x) = c(1+|x|²)^{−β/2}, 2 < β ≤ 5: it is radial, positive, smooth, with
  |∂^α q| ≤ C(1+|x|)^{−β−|α|}, and K ∈ L¹ with spectral density continuous and positive at 0. Since c_⋆ is C¹ and tends to 0 at
  ±∞, c'_⋆ ≠ 0 on a non-empty open set of levels. **NEW AS FAR AS WE CAN TELL** for d ≥ 3 (BMM22 is planar, and BMM24 needs β > 9d
  at theorem level and in no form goes below 3d). It is also new in d = 2 for levels with c'_⋆(ℓ) = 0 (e.g. ℓ = 0 for LS, where
  c_LS is even) and for fields outside the symmetric, positively correlated class. For d ≥ 3 the novelty range is in fact larger
  than P3 states: no volume-order bound was found for 5d/2 < β ≤ 3d either, and none at theorem level for β ≤ 9d.

### 7.3 Searches done (2026-12-21)

- arXiv API, title searches: "excursion set density" with author Beliaev; "Quasi-independence for nodal lines"; "sharp phase
  transition for level set percolation of smooth planar"; "Crossing probabilities for planar percolation"; "Fluctuations in the
  number of nodal domains"; "Smooth Gaussian fields and percolation".
- arXiv API, abstract searches sorted by submission date: excursion ∧ components ∧ variance; "nodal domains" ∧ variance ∧ "lower
  bound"; "component count" ∧ Gaussian; "level set components" ∧ variance; "nodal domains" ∧ variance; "excursion sets" ∧
  fluctuations ∧ number; "Betti numbers" ∧ excursion ∧ variance; "white noise" ∧ excursion ∧ components; "component count" ∧
  variance; "excursion set components"; "number of components" ∧ "Gaussian field" ∧ variance; "volume order" ∧ components;
  "nodal count" ∧ variance. Author searches for Muirhead with percolation.
- Citing-works lists. From an open scholarly citation database: works citing BMM24 (18 entries) and works citing BMM22 (15 entries);
  the query for works citing BMM25 was rate-limited. From a second open citation index: works citing BMM25 (3 entries); the query
  for works citing BMM24 was rate-limited. Beyond the works discussed above, none of the citing works concerns lower bounds for the
  variance of component counts. They are on critical points, nodal volumes, the unbounded component, random waves, surveys and
  the discrete Gaussian free field. The 2026 journal paper "Functional central limit theorem for topological functionals of
  Gaussian critical points" is HLR.
- Two general web searches, on the variance of component counts of white-noise Gaussian fields and on BMM25 Question 1. They
  returned BMM24, BMM25, arXiv:2501.14707, arXiv:2403.03033 (CLTs for the unbounded component, not component counts),
  arXiv:2606.15630 (fluctuations of excursion volumes, not component counts) and arXiv:2601.04002. One summary stated that the
  general case without ∫q ≠ 0 remains open.
- Full texts read: BMM25, BMM24, BMM22, BMM20a, MV20 (relevant sections); HLR (assumptions); arXiv:2601.04002 (§1–2).

**Verdict P3:** clause (a) NEW AS FAR AS WE CAN TELL; clause (b) INCORRECT AS STATED for d = 2 (KNOWN for a natural class of
planar fields at generic levels, via BMM22 + BMM20a + MV20), and NEW AS FAR AS WE CAN TELL for d ≥ 3.

---

## 8. Numerical evidence (not part of any proof)

`code_blind_A/sim_variance.py` (run with one thread at `nice -n 10`; output `code_blind_A/sim_variance_results.json`, 5 kB). It uses
a planar field q∗W with q = Δ(e^{−|x|²/2}), so ∫q = 0 and the spectral density ∝ |ξ|⁴ e^{−|ξ|²} vanishes at the origin. The field is
generated by spectral synthesis on a periodic 4096² grid with spacing 0.15 and normalised to unit variance. The counts are the
components contained in the interiors of square boxes of side s tiling the grid (8-connectivity for {F ≥ ℓ}, 4-connectivity for
{F < ℓ}; in d = 2, #LS = #ES + #components of {F < ℓ} inside). The run used 30 independent samples; the error bars are standard
errors across samples.

| ℓ | ⋆ | Var N/s², s = 12 | s = 24 | s = 48 | s = 96 |
|---|---|---|---|---|---|
| 0 | ES | 0.00268 ± 0.00002 | 0.00426 ± 0.00006 | 0.00565 ± 0.00015 | 0.00653 ± 0.00029 |
| 0 | LS | 0.00483 ± 0.00003 | 0.00682 ± 0.00008 | 0.00797 ± 0.00020 | 0.00891 ± 0.00044 |
| 0.5 | ES | 0.01627 ± 0.00009 | 0.01974 ± 0.00021 | 0.02120 ± 0.00042 | 0.02041 ± 0.00109 |
| 0.5 | LS | 0.01626 ± 0.00010 | 0.01970 ± 0.00022 | 0.02114 ± 0.00041 | 0.02042 ± 0.00108 |
| 1 | ES | 0.01703 ± 0.00007 | 0.01640 ± 0.00018 | 0.01555 ± 0.00037 | 0.01447 ± 0.00069 |
| 1 | LS | 0.01703 ± 0.00007 | 0.01640 ± 0.00018 | 0.01555 ± 0.00037 | 0.01446 ± 0.00069 |

At ℓ = 0.5 and ℓ = 1 the normalised variance is stable and clearly positive. At ℓ = 0, the critical level of this symmetric planar
field, it is positive and still increasing with s. That is consistent with slowly decaying boundary effects (the mean count per area
also increases, from 0.0027 to 0.0053 for ES) and gives no sign of sub-volume-order variance. This is consistent with P1 at ∫q = 0,
including ℓ = 0 for both counts, but it is evidence only.

---

## 9. Weakest points (self-assessment)

1. **Black boxes from BMM25.** Lemma 4.1 (stratified isotopy along affine paths without stratified critical points at level ℓ) is used
   as stated. Lemma 2.2 is used only for |k − k'| ≤ 1 at non-designated crossings; any bound |k − k'| ≤ C_d would do, at the cost of a
   factor C_d in the error terms. The exact jump at the designated crossing (Lemma 4.3(b)) is proved directly, so the possible slip in
   BMM25's printed proof of Lemma 2.2 does not affect the main term.
2. **Hölder exponent.** Lemma 4.2's Hessian genericity uses an augmented map, which needs ∇²F₁ to be γ-Hölder with
   γ > 2d/(2d+1). This holds because q ∈ C³ with decaying third derivatives gives C^{2,γ} for every γ < 1. Under C² hypotheses this
   step would need another argument.
3. **Uniformity in δ and L.** The whole construction depends on c₅, C₁, C₂, C_L being independent of δ and L. This rests on Property
   (P) (two-sided covariance comparison, including Schur complements) and on the lattice sums Σ_j (1 + |x − y_j|)^{−β} ≤ C. I checked
   both.
4. **Measurability** of N_⋆ and of the genericity events is treated as standard (as in BMM24/BMM25), not proved in detail.
5. **Kac–Rice in inequality form only.** No Kac–Rice equality is needed. The upper bound (Lemma 4.4) is proved from the area formula
   and Fatou. The lower bound (Lemma 5.2) is proved from closed/open marks, r-separation and reverse Fatou.

---

## 10. Verdicts

- **P1: VALID.** My own complete proof (§§2–5), for every d ≥ 2, every β > d, every ℓ ∈ ℝ, both ES and LS, with no condition on ∫q;
  in particular for ∫q = 0 at ℓ = 0 and at every ℓ ≠ 0. Var N_⋆(R) ≥ (c_T δ/(4L^d)) R^d for R ≥ 2L.
- **P2: VALID.** BMM25 Assumption 1 and short-range correlation hold for the C⁴ class. With BMM25's box Λ_R = [−R/2, R/2]^d,
  σ²_⋆(ℓ) ≥ c 2^{−d} > 0, which answers BMM25 Question 1 for this class.
- **P3:** clause (a), ∫q = 0: **NEW AS FAR AS WE CAN TELL**. Clause (b), d < β ≤ 5d/2 with ∫q > 0: **INCORRECT AS STATED for
  d = 2**. It is KNOWN for D₄-symmetric planar q∗W with κ ≥ 0, ∫q > 0, β > 2, at levels with c'_⋆(ℓ) ≠ 0, by BMM22 Theorem 2.4 +
  BMM20a (four-arm corollary, C¹ densities) + MV20 Theorem 1.3; e.g. q = (1+|x|²)^{−β/2}, 2 < β ≤ 5. It is **NEW AS FAR AS WE CAN
  TELL for d ≥ 3**, and in d = 2 at levels with c'_⋆(ℓ) = 0 or outside that class.
- **Missing lemmas:** none.

This is a level-1 reconstruction: only the hypotheses and claimed conclusions in `blind_statements_A.md` were used.

---

## 11. Progress log (Pacific time)

- 2026-12-21 04:25 PST — started; read the brief, ROLES.md, the problem statement and the literature.
- 2026-12-21 05:03 PST — sections 1–3 written (reading record, setting and Lemmas 2.1–2.3, published results with hypothesis checks).
- 2026-12-21 05:11 PST — section 4 written (Lemmas 4.1–4.6).
- 2026-12-21 05:17 PST — section 5 written (proof of P1).
- 2026-12-21 05:21 PST — sections 6–7 written (P2; P3 literature check, including the d = 2 correction to clause (b)).
- 2026-12-21 05:22 PST — numerics run (30 samples) and sections 8–11 written.
- 2026-12-21 05:24 PST — proofreading fixes: δ' bound in Corollary 4.5(c), δa₀ ≤ 1 added to (δ1), exact citing-works record in §7.3;
  status set to FINAL.
