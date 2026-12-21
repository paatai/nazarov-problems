Curated by Paata Ivanisvili

# Blind reconstruction A — target `trig-variance` (problem N094, trigonometric ensembles on 𝕋^m)

Role: blind reconstructor, level 1 (statements only, from `targets/trig-variance/blind_statements_A.md`). The written proof
(`constructor_A.md`) was not opened, so this file contains no comparison with it; that comparison is left to the coordinator.

## Reading record (Pacific time)
- 2026-12-21 02:07 PT — read `targets/ROLES.md` and the brief `targets/trig-variance/blind_statements_A.md`.
- Files in `targets/trig-variance/` other than the brief: NOT opened (no `constructor_A.md`, no `code_A/`, no `AUDIT.md`,
  no `audit_*`). `targets/SIXTH_PASS_CANDIDATES.md`, `targets/SEVENTH_PASS_CANDIDATES.md`: NOT opened.
- 02:10 PT — read the problem sheets `problems/N094-*/problem.tex` and `problems/N096-*/problem.tex` (allowed).
- 02:12 PT — read (allowed) `targets/kostlan-variance/constructor_A.md`, `targets/kostlan-variance/AUDIT.md`,
  `targets/kostlan-variance/audit_hostile_A.md`, and `targets/nodal-variance/NOTE.md`. These are used only as a template; every
  step below is re-proved or re-checked for the torus.
- 02:20 PT — downloaded to `/tmp` (not into the repository) and read: NS16 (arXiv:1507.02017: §1.2–1.5, §2.1, references) and
  BMM25 (arXiv:2303.07823v2: §1, Assumption 1, Theorems 1–4, Remark 3, Remark 14, Lemma 6, proof of Theorem 4, Corollary 2).
- by 02:29 PT — read McAuley arXiv:2601.04002 in `/tmp` (introduction and survey of variance results, Assumption (Basic),
  decay assumptions, outlook). arXiv API keyword searches and OpenAlex citing-work searches (details in §7). Ran
  `code_blind_A/two_point_scan.py` and `code_blind_A/kernel_l1.py`; started `code_blind_A/mc_torus2d.py`.
- 02:33 PT — OpenAlex: works citing McAuley 2601.04002 (2 found, neither relevant). Re-read the brief, and §2–§5 of
  `targets/kostlan-variance/constructor_A.md` to cite the transplanted statements exactly. NS16 Theorem 3, §1.5.2, §2 and
  the reference list re-read in `/tmp`.
- 02:37 PT — ran `code_blind_A/identities_check.py`. Writing this file.
- 02:43 PT — re-read NS16 §1.6.3 in `/tmp` for the exact quotation in §7.
- 02:55 PT — `code_blind_A/mc_torus2d.py` finished (table in §9). File complete; no further reading.

## Verdicts

| Claim | Verdict | Proof in one line |
|---|---|---|
| T1 | **VALID** | Interpolation (pivotal) identity on coefficient space, jump \|J\| ≤ 1 across the discriminant, two-point Kac–Rice formula (the λ-factors cancel), Hessian factor ≲ L^{4m}, λ^{−m} ≲ L^{−2m}, the time-integral lemma, then T3(b). |
| T2(a) | **VALID** | ‖K_L‖_1 = (∫\|D_L\|/(2L+1))^m and ∫_{−π}^{π}\|D_L\| ≤ 6 + 2π log(πL). |
| T2(b) | **VALID** | Spherical Lebesgue constant ‖Σ_{\|k\|≤R} e^{ik·x}‖_{L¹} ≤ C_m R^{(m−1)/2}, proved by smoothing at scale 2^j on dyadic shells, Poisson summation, the Bessel bound and a lattice-point count in spherical shells. |
| T3(a) | **VALID** for L ≥ 2 (false at L = 1 for both cutoffs) | Vanishing of a + i b·k + e^{ik·w}(c + i d·k) at k = 0, e_j, 2e_j, e_i + e_j. |
| T3(b) | **VALID** (non-effective c) | Near the diagonal, the variance of a Hessian entry under μ_L is bounded below. In the middle range, use the Euclidean limit field and compactness; in the far range, use T3(c). |
| T3(c) | **VALID** (C = 3π/2 for the cube) | Abel summation in the coordinate j with \|w_j\| = \|w\|_∞. |
| T4 | **VALID** | NS16 Theorem 3 with φ ≡ 1 gives E\|N/L^m − c\| → 0; with N ≤ (4m)^m L^m + m this gives o(L^{2m}). The bound N ≤ (4m)^m L^m + m is Milnor's bound after the half-angle substitution. |
| T5 | **No contradicting source found (new as far as we can tell); BMM25 Thm 4 does not apply** | See §7. |

**Does T1 need T3?** Yes, two parts of it:
- **T3(a)** gives H^{D−1}(Δ_sing) = 0, which the pivotal identity needs (Lemma 2.4).
- **T3(b)** is the two-point bound (§4).

T3(c) enters only as a tool in the proof of T3(b). A weaker substitute for T3(a) would do (as in the Kostlan proof, where rank 2m + 1
off a countable set of distances suffices), but T3(a) holds for L ≥ 2, and L = 1 is trivial for T1.

---

## 0. Notation and standing facts

Throughout, m ≥ 2, L ≥ 1, Λ = Λ_L (cube or ball), D = #Λ.

- **Feature map.** Y(x) := D^{−1/2}(1, √2 cos(k·x), √2 sin(k·x))_{k∈Λ^+} ∈ ℝ^D and f_ξ := ⟨ξ, Y⟩ for ξ ∈ ℝ^D, so f_L = f_X with
  X ~ N(0, I_D). ⟨Y(x), Y(y)⟩ = D^{−1}(1 + 2Σ_{k∈Λ^+} cos k·(x−y)) = K_L(x − y); in particular |Y(x)| = 1. ξ ↦ f_ξ is a linear
  isomorphism of ℝ^D onto V_L := {real trigonometric polynomials with spectrum in Λ}. For ξ ∉ Δ (below), N(ξ) := number of components
  of Z(f_ξ); N(f_L) = N(X).
- **Symmetry.** Λ is invariant under coordinate permutations and sign changes. Hence ∇K_L(0) = 0, −∇²K_L(0) = λ I with
  λ := D^{−1}Σ_{k∈Λ} k_1², and the law of f_L is invariant under translations and under x ↦ Px for signed permutation matrices P.
- **F1 (one-point covariance).** Let M(p) be the (m+1) × D matrix with rows Y(p), ∂_1Y(p), …, ∂_mY(p), so that
  U_ξ(p) := (f_ξ(p), ∇f_ξ(p)) = M(p)ξ. Then A := M(p)M(p)^T = Cov U_X(p) = diag(1, λ, …, λ) > 0; in particular rank M(p) = m + 1.
  Cube: λ = L(L+1)/3 ∈ [L²/3, 2L²/3]. Ball: c_m L² ≤ λ ≤ L²/m. (For L ≥ L_1(m) at least a quarter of the points of Λ have
  |k| ≥ L/2, so λ = (mD)^{−1}Σ|k|² ≥ L²/(16m); for L < L_1 use λ ≥ 2/D > 0.) For the rescaled field F_L, λ' := λ/L² ∈ [c_λ, 1], c_λ = c_λ(m, cutoff) > 0.
- **F2 (Hessian entries).** Var ∂_{ij}f_X(p) = D^{−1}Σ_{k∈Λ} k_i²k_j² ≤ μ_4 := D^{−1}Σ|k|⁴ ≤ m²L⁴.
- **F3 (a-priori bound, all ξ ∉ Δ).** N(ξ) ≤ M_L := d(2d−1)^{m−1} + m with d = 2mL; so M_L ≤ (4m)^m L^m + m.
  *Proof.* Substitute x_j = 2 arctan s_j (s ∈ ℝ^m ↔ x ∈ (−π,π)^m). For |k_j| ≤ L,
  e^{ik_jx_j}(1+s_j²)^L = (1+is_j)^{L+k_j}(1−is_j)^{L−k_j}, so P_ξ(s) := ∏_j(1+s_j²)^L f_ξ(x(s)) is a polynomial of total degree
  ≤ d; it is real on ℝ^m, hence has real coefficients. {P_ξ = 0} is the diffeomorphic image of Z(f_ξ) ∩ (−π,π)^m, so by Milnor
  [Mil64, Thm 2] the latter has at most d(2d−1)^{m−1} components. A component γ of Z(f_ξ) missing (−π,π)^m lies in
  ∪_j T_j, T_j := {x_j = π}. By Baire, γ contains a relatively open subset of some T_j (invariance of domain), so the real-analytic
  f_ξ|_{T_j} vanishes on an open set, hence on the connected torus T_j; then T_j ⊂ Z(f_ξ) is a closed connected (m−1)-manifold inside the
  (m−1)-manifold Z(f_ξ), i.e. a whole component. So at most m components miss the open cell; each other component contains a component
  of Z(f_ξ) ∩ (−π,π)^m, and distinct components contain disjoint ones. □ [`identities_check.py`(2) checks the half-angle identity.]
- **F4 (homogeneity).** N(sξ) = N(ξ) and sΔ = Δ for s ≠ 0.
- **Rescaling.** U_{F}(u) = diag(1, L^{−1}I) U_f(u/L). Since this diagonal factor commutes with A, the normalized matrix
  S̃ = A^{−1/2} S A^{−1/2} is the same for f at displacement x and for F_L at w = Lx. Below, "S̃(w)" always refers to the rescaled
  displacement w ∈ Q_L.
- **Spectral representation.** μ_L := D^{−1}Σ_{k∈Λ} δ_{k/L} is the spectral measure of F_L: k_L(w) = ∫ e^{iξ·w} dμ_L(ξ) and
  ∂^α k_L(w) = ∫ (iξ)^α e^{iξ·w} dμ_L. The Gaussian space of F_L is isometric to L²(μ_L) (complex), with
  ∂^αF_L(u) ↦ (iξ)^α e^{iξ·u}. A conditional variance given finitely many of these variables is the squared distance from the image to
  the *real* linear span of their images. supp μ_L ⊂ K' := [−1,1]^m, and |ξ| ≤ √m (cube) or ≤ 1 (ball) on supp μ_L.
- **Two-point matrices.** For w = q − p, B(w) := Cov(U(p), U(q)) has entries Cov(∂^αF(p), ∂^βF(q)) = (−1)^{|α|} ∂^{α+β}k_L(w)
  (|α|, |β| ≤ 1). S = A − B^T A^{−1} B, B̃ := A^{−1/2} B A^{−1/2}, S̃ = I − B̃^T B̃. Since S̃ is congruent to a covariance matrix and
  S̃ ≤ I, its eigenvalues satisfy 0 ≤ σ̃_1 ≤ … ≤ σ̃_{m+1} ≤ 1.
- **Euclidean limit.** μ_L → μ_∞ weakly, where μ_∞ is the normalized Lebesgue measure on K = [−1,1]^m (cube) or on the closed unit
  ball (ball). This is the convergence of Riemann sums over (L^{−1}ℤ^m) ∩ K, valid since ∂K is Lebesgue-null; also D/L^m → |K|.
  F_∞ denotes the stationary Gaussian field on ℝ^m with spectral measure μ_∞ (covariance ∏_j sin w_j / w_j for the cube, and
  c_m J_{m/2}(|w|)/|w|^{m/2} for the ball). A_∞, B_∞, S̃_∞ are defined as above.

---

## 1. Claim T3

### 1.1 T3(a): exact two-point non-degeneracy for L ≥ 2

**Lemma 1.1.** Let L ≥ 2 (either cutoff), w ∈ 𝕋^m ∖ {0}, a, c ∈ ℝ, b, d ∈ ℝ^m, and suppose
a φ(0) + b·∇φ(0) + c φ(w) + d·∇φ(w) = 0 for every φ ∈ V_L. Then a = c = 0 and b = d = 0.

Equivalently, Y(0), ∂_iY(0), Y(w), ∂_iY(w) are linearly independent in ℝ^D. So U(p), U(p + w) are linearly independent, the matrix
[[A, B],[B^T, A]] is positive definite, and σ̃_1(w) > 0. This is T3(a); the gradient rescaling does not affect independence, and
𝐌_L ∖ {0} corresponds to 𝕋^m ∖ {0}.

*Proof.* The functional is real-linear and V_L ⊗ ℂ = span_ℂ{e^{ik·x} : k ∈ Λ}, so the hypothesis is equivalent to

  Φ(k) := a + i b·k + e^{ik·w}(c + i d·k) = 0 for all k ∈ Λ. (1.1)

- (i) k = 0 gives c = −a.
- (ii) Let j satisfy w_j ∉ 2πℤ, and put z := e^{iw_j} ≠ 1. Both e_j and 2e_j lie in Λ for L ≥ 2, for either cutoff. (1.1) at
  k = e_j and k = 2e_j, with c = −a, reads b_j + z d_j = i a(1 − z) and b_j + z² d_j = (i/2) a(1 − z²). Subtracting,
  z(z − 1) d_j = −(i/2) a (1 − z)², i.e. d_j = (i a/2)(z̄ − 1) = (a/2) sin w_j + (i a/2)(cos w_j − 1). Since d_j is real and
  cos w_j ≠ 1, a = 0. Then d_j = 0 and b_j = −z d_j + i a(1 − z) = 0. So a = c = 0, and b_j = d_j = 0 for every j with
  w_j ∉ 2πℤ.
- (iii) Let i satisfy w_i ∈ 2πℤ, and fix j with w_j ∉ 2πℤ (it exists since w ≠ 0). (1.1) at k = e_i gives b_i + d_i = 0. At
  k = e_i + e_j it gives b_i + e^{iw_j} d_i = 0, using b_j = d_j = 0. Here e_i + e_j ∈ Λ because |e_i + e_j|_∞ = 1 and
  |e_i + e_j| = √2 ≤ L. Hence (e^{iw_j} − 1) d_i = 0, so d_i = b_i = 0. □

**L = 1 (T3(a) is false there, for both cutoffs).**
- *Cube, L = 1, w = (π, 0, …, 0).* (a, b, c, d) = (0, e_1, 0, e_1) satisfies (1.1), since k_1(1 + e^{iπk_1}) = 0 for
  k_1 ∈ {−1, 0, 1}. So ∂_1 f(p) + ∂_1 f(p + w) ≡ 0. Numerically S̃ has eigenvalues (0, 0.889, 0.889) for m = 2, 3
  (`two_point_scan.py`); `identities_check.py`(4) checks the identity on random polynomials.
- *Ball, L = 1.* Λ_1 = {0, ±e_i}, so D = 2m + 1 < 2m + 2, and the 2m + 2 vectors are dependent for every w.

At L = 2 the same torus point is harmless: at w = (2π, 0, …) the smallest eigenvalue σ̃_1 is 0.64 (cube) and 0.82–0.85 (ball), for m = 2, 3.

### 1.2 T3(c): derivative decay 1/|w|_∞

**Lemma 1.2 (Abel summation).** Let M_1 ≤ M_2 be integers, c_n ∈ ℂ, and θ ∈ [−π, π] ∖ {0}. Then
|Σ_{n=M_1}^{M_2} c_n e^{inθ}| ≤ (|c_{M_2}| + Σ_{n=M_1}^{M_2−1} |c_{n+1} − c_n|) · π/|θ|.

*Proof.* The partial sums S_N := Σ_{n=M_1}^{N} e^{inθ} satisfy |S_N| ≤ 2/|e^{iθ} − 1| = 1/|sin(θ/2)| ≤ π/|θ|. Summation by
parts gives Σ c_n e^{inθ} = c_{M_2} S_{M_2} − Σ_{n<M_2} (c_{n+1} − c_n) S_n. □

**Proof of T3(c).** ∂^α k_L(w) = D^{−1} Σ_{k∈Λ} (ik/L)^α e^{ik·w/L}. Pick j with |w_j| = |w|_∞ ∈ (0, πL], put θ := w_j/L, and write
k = (k_j, k'). For fixed k', k_j runs over an integer interval I(k') ⊂ [−L, L]: all of [−L, L] for the cube, and
|k_j| ≤ (L² − |k'|²)^{1/2} for the ball. On I(k'), (ik/L)^α = (a constant of modulus ≤ 1) · (k_j/L)^{α_j}. Since α_j ≤ 2, the sequence
n ↦ (n/L)^{α_j} has sup ≤ 1 and total variation ≤ 2 on I(k'). By Lemma 1.2 each inner sum is at most 3π/|θ| = 3πL/|w|_∞. Hence
|∂^α k_L(w)| ≤ D^{−1} · #{k'} · 3πL/|w|_∞.
- *Cube:* #{k'} = (2L+1)^{m−1} and D = (2L+1)^m, so |∂^α k_L(w)| ≤ 3πL/((2L+1)|w|_∞) ≤ (3π/2)/|w|_∞.
- *Ball:* #{k'} ≤ (2L+1)^{m−1} and D ≥ (2⌊L/√m⌋ + 1)^m ≥ c_m L^m for all L ≥ 1, so C = C_m. □

In addition, |∂^α k_L| ≤ 1 everywhere. Numerically, sup_w |w|_∞ · max_{|α|≤2} |∂^α k_L(w)| is at most 1.89 (cube) and 2.42 (ball), for
m = 2, 3 and 2 ≤ L ≤ 40 (`two_point_scan.py`, last column).

**Remark (|k_L| small, derivatives not).** Along an axis, w = (s, 0, …, 0), the cube kernel is k_L(w) = d_L(s) with
d_L(s) = sin((2L+1)s/2L) / ((2L+1) sin(s/2L)) ≈ sin s / s for 1 ≪ s ≪ L.
- At the zeros of d_L, k_L = 0 while ∂_1 k_L ≈ ±1/s. So the vanishing of k_L says nothing about B(w).
- T3(c) is sharp in order: the decay is only 1/|w|_∞, not ∏_j 1/|w_j|.
- The proof below never infers smallness of B from smallness of k_L. The far range is defined by |w|_∞ ≥ R_0, where every entry of B
  is small by T3(c). Points with |w|_∞ ≤ R_0 are handled by compactness and exact non-degeneracy.
- In T1, |k_L| enters only as the weight ⟨v(ξ), v(η)⟩ of the pivotal identity; derivatives of k_L enter only through σ̃_2.

### 1.3 T3(b): uniform lower bound on σ̃_2

**The constant c_1.** Put c_1 := inf_{L≥2} min_{|v|=|u|=1} Var_{μ_L}((v·ξ)(u·ξ)). Then c_1 > 0, for two reasons.
- *Each fixed L ≥ 2.* If (v·ξ)(u·ξ) were μ_L-a.s. constant, the constant would be 0, because ξ = 0 is an atom. The atoms e_i/L and
  (e_i + e_j)/L (both in supp μ_L for L ≥ 2) give v_iu_i = 0 and v_iu_j + v_ju_i = 0, i.e. vu^T + uv^T = 0. That is impossible for
  u, v ≠ 0: applying it to v gives u|v|² = −(u·v)v, so u = sv with s ≠ 0, and then vu^T + uv^T = 2s vv^T ≠ 0. By continuity on
  S^{m−1} × S^{m−1}, the minimum over (v, u) is positive for each L.
- *L → ∞.* μ_L → μ_∞ weakly with supports in K'. The family {(v·ξ)(u·ξ)}_{v,u} is equicontinuous, so the variances converge
  uniformly in (v, u) to Var_{μ_∞}((v·ξ)(u·ξ)). That limit is positive for each (v, u), because μ_∞ is absolutely continuous and a
  nonzero quadratic form is not a.e. constant; its minimum over (v, u) is positive.

**Lemma 1.3 (near diagonal, all L ≥ 2).** Put r_0 := √c_1 / m^{3/2}. For |w| ≤ r_0 and v ∈ ℝ^m,
Var(v·∇F(w) | U(0)) ≥ (c_1/4)|v|²|w|². Consequently σ̃_2(w) ≥ (c_1/4)|w|².

*Proof.* In L²(μ_L), v·∇F(w) − v·∇F(0) ↦ i(v·ξ)(e^{iξ·w} − 1) = −g(ξ) + ρ(ξ), where g := (v·ξ)(w·ξ) and
|ρ(ξ)| = |v·ξ| · |e^{iξ·w} − 1 − iξ·w| ≤ ½|v·ξ|(ξ·w)² ≤ ½ m^{3/2}|v||w|². The images of U(0) span (over ℝ) the functions
α + iβ·ξ, α ∈ ℝ, β ∈ ℝ^m. Since g, α and β·ξ are real, ∫|g + α + iβ·ξ|² dμ_L = ∫(g + α)² dμ_L + ∫(β·ξ)² dμ_L ≥ Var_{μ_L}(g).
So the distance from −g to the span is √Var_{μ_L} g ≥ √c_1 |v||w|. Since v·∇F(0) lies in the span, the distance from the image of
v·∇F(w) to the span is at least √c_1 |v||w| − ½ m^{3/2}|v||w|² ≥ ½√c_1 |v||w| for |w| ≤ r_0. For x = (0, v),
x^T S̃ x = λ'^{−1} Var(v·∇F(w) | U(0)) ≥ (c_1/4)|w|²|x|², using λ' ≤ 1. The subspace {(0, v)} has dimension m, so
Courant–Fischer gives σ̃_2 ≥ (c_1/4)|w|². □

**Lemma 1.4 (the limit field is two-point non-degenerate).** For every w ∈ ℝ^m ∖ {0}, U_∞(0) and U_∞(w) are linearly
independent; in particular σ̃_{2,∞}(w) ≥ σ̃_{1,∞}(w) > 0.

*Proof.* A linear relation means a + i b·ξ + e^{iξ·w}(c + i d·ξ) = 0 for μ_∞-a.e. ξ. The left side is entire in ξ and vanishes on
the interior of K, so it vanishes for all ξ ∈ ℝ^m. Put e := w/|w| and ξ = ξ_0 + τe with τ ∈ ℝ:
(a + i b·ξ_0 + iτ b·e) + e^{iξ_0·w} e^{iτ|w|}(c + i d·ξ_0 + iτ d·e) = 0 for all τ. If the second bracket were a nonzero polynomial in
τ, then e^{iz|w|} would agree with a rational function off a finite set, hence be a rational entire function, i.e. a polynomial; this
is false for |w| > 0. So c + i d·ξ_0 = 0 for every ξ_0 ∈ ℝ^m, which gives c = 0 and d = 0. Then a + i b·ξ ≡ 0 gives a = 0 and
b = 0. □

**Lemma 1.5 (C² convergence on compacts).** For every R' < ∞, sup_{|w|≤R'} max_{|α|≤2} |∂^α k_L(w) − ∂^α k_∞(w)| → 0 as
L → ∞, and A_L → A_∞ > 0.

*Proof.* ∂^α k_L(w) = ∫(iξ)^α e^{iξ·w} dμ_L(ξ). The family {(iξ)^α e^{iξ·w} : |w| ≤ R'} is uniformly bounded and equi-Lipschitz on
K'. Weak convergence is uniform over such a family, since by Arzelà–Ascoli it is totally bounded in C(K'). □

**Proof of T3(b).** Let C be the constant of T3(c), and put R_0 := √2 (m+1) C / c_λ.
- *Near range, |w| ≤ r_0, all L ≥ 2.* Lemma 1.3 gives σ̃_2 ≥ (c_1/4)|w|².
- *Far range, |w|_∞ ≥ R_0, all L.* The entries of B are ±∂^γ k_L(w) with |γ| ≤ 2. So ‖B‖ ≤ (m+1)C/|w|_∞ and
  ‖B̃‖ ≤ ‖A^{−1/2}‖² ‖B‖ ≤ (m+1)C/(c_λ R_0) = 1/√2. Hence S̃ = I − B̃^T B̃ ≥ ½ I.
- *Middle range for large L.* Let s_∞ := min{σ̃_{2,∞}(w) : r_0 ≤ |w| ≤ √m R_0}; it is positive by Lemma 1.4 and continuity. By
  Lemma 1.5, S̃_L → S̃_∞ uniformly on the annulus {r_0 ≤ |w| ≤ √m R_0}. By Weyl's inequality there is L_0 with πL_0 > √m R_0 and
  σ̃_{2,L} ≥ s_∞/2 on that annulus for L ≥ L_0. For L ≥ L_0 the middle range {w ∈ Q_L : |w| ≥ r_0, |w|_∞ ≤ R_0} lies in the annulus.
- *2 ≤ L < L_0 (finitely many L).* By Lemma 1.1 and continuity, σ̃_{2,L} ≥ σ̃_{1,L} has a positive minimum s_L on the compact set
  {w ∈ 𝐌_L : dist(0, w) ≥ r_0}.

So σ̃_2(w) ≥ c min(|w|, 1)² for all L ≥ 2 and w ∈ Q_L ∖ {0}, with c := min(c_1/4, 1/2, s_∞/2, min_{2≤L<L_0} s_L). For
|w| ≥ r_0 we used min(|w|, 1)² ≤ 1. The constant depends only on m and the cutoff and is not effective (compactness), which the
brief allows. □

*Numerics (evidence).* `two_point_scan.py` scans the fundamental domain 0 ≤ w_m ≤ … ≤ w_1 ≤ πL, which suffices because the spectrum
of S̃ is invariant under signed permutations of w.
- min_w σ̃_2(w)/min(|w|,1)² is 0.127–0.160 for the cube (m = 2, 3; L = 2…40) and 0.069–0.153 for the ball (m = 2, 3; L = 2…40),
  always attained near |w| = 1, with no drift in L.
- On |w| ≥ 1, the minimum of σ̃_1 is about 10^{−4} and stays positive. σ̃_1 is much smaller than σ̃_2, and only σ̃_2 is used.

---

## 2. Discriminant, jump, BV structure, pivotal identity (torus versions)

Notation: C_0(ξ) := {p ∈ 𝕋^m : U_ξ(p) = 0} is the set of critical points on the zero level, and L_p := ker M(p).
- Δ := {ξ : C_0(ξ) ≠ ∅}.
- Δ_reg := {ξ ∈ Δ : C_0(ξ) = {p} for a single p, and det H_ξ(p) ≠ 0}, where H_ξ = ∇²f_ξ.
- Δ_sing := Δ ∖ Δ_reg.
- X, X̃ are independent N(0, I_D), X^t := tX + √(1−t²) X̃, γ_t is the density of (X, X^t), and Φ(t) := E[N(X)N(X^t)].

Each statement below names the Kostlan statement (`targets/kostlan-variance/constructor_A.md`) whose proof is reused, and lists exactly
what changes on the torus. §8 collects the hypothesis checks.

**Lemma 2.1 (regular part) [TRANSPLANTED: Kostlan Lemma 3.1 = N096 Lemma 3.1].**
- (a) For every L ≥ 1, Δ is closed, conic and Lebesgue-null.
- (b) Let ξ_0 ∈ Δ_reg with C_0(ξ_0) = {p_0}. There are an open 𝒰 ∋ ξ_0 and a smooth p : 𝒰 → 𝕋^m with the following properties.
  - p(ξ) is a non-degenerate critical point of f_ξ.
  - c(ξ) := f_ξ(p(ξ)) satisfies ∇c(ξ) = Y(p(ξ)), a unit vector.
  - Δ ∩ 𝒰 = {c = 0} ∩ 𝒰 ⊂ Δ_reg.

  Hence Δ_reg is a smooth hypersurface with unit normal v(ξ) = Y(p(ξ)), and Δ_sing is closed. 𝒰 can be straightened so that
  𝒰_± := {±c > 0} ∩ 𝒰 are connected.

*Proof / torus check.* (a) W := {(p, ξ) : M(p)ξ = 0} is a vector bundle of rank D − m − 1 over 𝕋^m, because rank M(p) = m + 1 for
every p (F1). It is a (D−1)-manifold, so its smooth image Δ = π_2(W) is Lebesgue-null; Δ is closed because 𝕋^m is compact; conic by
F4.

(b) Apply the implicit function theorem to G(p, ξ) = ∇f_ξ(p), whose p-derivative at (p_0, ξ_0) is H_{ξ_0}(p_0), invertible. Then
∂_ξ c = Y(p(ξ)) + (∇_p f_ξ)(p(ξ)) ∂_ξ p = Y(p(ξ)), and |Y| = 1. By compactness of 𝕋^m and continuity, f_ξ has no level-0 critical
point outside a small neighbourhood of p_0 for ξ near ξ_0.

The only change from Kostlan is that there is no antipodal partner: Kostlan F3 is not used, C_0 = {p} instead of {±p}, and
v(ξ) = Y(p(ξ)) is canonically defined, with no sign rule. □

**Lemma 2.2 (area formula) [TRANSPLANTED: Kostlan Lemma 3.2 (★), with a new Jacobian].** For Borel g ≥ 0 on 𝕋^m × ℝ^D,

  ∫_{ℝ^D} Σ_{p∈C_0(ξ)} g(p, ξ) dH^{D−1}(ξ) = ∫_{𝕋^m} ∫_{L_p} g(p, ξ) |det H_ξ(p)| λ^{−m/2} dH^{D−m−1}(ξ) dp. (★_𝕋)

*Proof / torus check.* Parametrize F(p, z) = Σ_j z_j b_j(p), with (b_j(p)) an orthonormal frame of L_p, and repeat Kostlan's
computation. For ξ = F(p, z) and v ∈ ℝ^m, w_v := ∂_v F satisfies ⟨w_v, Y(p)⟩ = −∂_v f_ξ(p) = 0 and
⟨w_v, ∂_iY(p)⟩ = −H_ξ(p)(v, e_i). By F1, (∂_1Y/√λ, …, ∂_mY/√λ, Y, b_1, …, b_{D−m−1}) is an orthonormal basis (Kostlan had λ = 1).
So the top block of DF is −H_ξ(p)/√λ, and the Schur complement gives J_F = |det H_ξ(p)| λ^{−m/2}. The rest is Federer's area
formula, as in Kostlan. □

**Corollary 2.3 [TRANSPLANTED: Kostlan Cor. 3.3].**
- (a) H^{D−1}(Δ ∩ B_R) = R^{D−1} H^{D−1}(Δ ∩ B_1) < ∞.
- (b) Δ_deg := {ξ : ∃ p ∈ C_0(ξ), det H_ξ(p) = 0} is H^{D−1}-null.

*Proof.* Take g = 1_{B_R}(ξ), respectively g = 1{det H_ξ(p) = 0}, in (★_𝕋). Here |det H_ξ(p)| ≤ C_L|ξ|^m, and the torus has finite
volume. □

**Lemma 2.4 (singular part is null), L ≥ 2 [replaces Kostlan Lemma 3.4′; this is N096's original route, with (ND) supplied by
Lemma 1.1].** H^{D−1}(Δ_sing) = 0.

*Proof.* If ξ ∈ Δ ∖ Δ_deg and #C_0(ξ) = 1, then ξ ∈ Δ_reg. Hence Δ_sing ⊂ Δ_deg ∪ π_3(W_2), where
W_2 := {(p, q, ξ) : p ≠ q, M(p)ξ = 0 = M(q)ξ}. By Lemma 1.1, the 2m + 2 rows of [M(p); M(q)] are linearly independent for every
p ≠ q, so W_2 is a vector bundle of rank D − 2m − 2 over the 2m-manifold Ω := {(p, q) : p ≠ q}. (D ≥ 2m + 2 is part of that
statement.) So W_2 is a (D−2)-manifold, its smooth image π_3(W_2) has σ-finite H^{D−2} measure, and therefore
H^{D−1}(π_3(W_2)) = 0. Combine with Cor. 2.3(b). □

At L = 1 the ball has D = 2m + 1 < 2m + 2 and this argument fails. T1 at L = 1 is handled by F3 instead (§4).

**Lemma 2.5 (constancy and jump) [TRANSPLANTED: Kostlan Lemma 3.5′ with Lemmas 3.5′.E (Ehresmann with boundary) and 3.5′.G
(gluing); one ball instead of two].**
- (a) N is locally constant on ℝ^D ∖ Δ (every L ≥ 1).
- (b) For L ≥ 2 and ξ_0 ∈ Δ_reg, N ≡ N_± on 𝒰_±, and J(ξ_0) := N_+ − N_− satisfies |J(ξ_0)| ≤ 1. Here + is the side into which
  v = ∇c points.

*Proof / torus check.*

(a) On a ball B ⊂ ℝ^D ∖ Δ, {(x, ξ) ∈ 𝕋^m × B : f_ξ(x) = 0} is a manifold, because ∂_ξ f_ξ(x) = Y(x) ≠ 0. Its projection to B is a
proper submersion, because 𝕋^m is compact and ∇_x f_ξ ≠ 0 on the zero set. By Ehresmann it is a trivial fibration.

(b) Follow Kostlan's Steps 1–4 with one ball E around p_0.
- *Step 1.* k_0 := f_{v_0} = K_L(· − p_0) has k_0(p_0) = 1 and |k_0| ≥ ½ near p_0. Put g := f_{ξ_0}/k_0. Then g(p_0) = 0,
  ∇g(p_0) = 0 and Hess g(p_0) = H_{ξ_0}(p_0), non-degenerate of some index k ∈ {0, …, m}. The Morse chart gives the model
  Q = −|y'|² + |y''|², and f_κ := f_{ξ_0} + κ k_0 satisfies Z(f_κ) ∩ E = {g = −κ}. Since c(ξ_0 + κ v_0) = κ + o(κ),
  N_± = N(f_{±κ}). The model facts (M1)–(M3) concern Q only and hold verbatim.
- *Step 2.* M' := 𝕋^m ∖ int E is a compact manifold with boundary ∂E. For small |κ|, ∇f_κ ≠ 0 on Z(f_κ) ∩ M'; otherwise a limit
  point would be a level-0 critical point of f_{ξ_0} outside E, contradicting C_0(ξ_0) = {p_0}. Transversality to ∂E is (M1). So
  Lemma 3.5′.E applies, and the port labelling is as in Kostlan.
- *Step 3.* Lemma 3.5′.G (pure topology).
- *Step 4.* Cases (α)–(δ) show that switching the model inside one ball changes b_0 of the gluing graph by at most 1:
  - k ∈ {0, m}: change exactly 1;
  - 2 ≤ k ≤ m − 2: change 0;
  - k ∈ {1, m − 1} with m ≥ 3: change ≤ 1;
  - m = 2, k = 1: perfect matchings, change ≤ 1.

  Kostlan switched two balls, E_+ and E_−, and so got |J| ≤ 2. Here there is one ball, so |J| ≤ 1.

The parity facts used by Kostlan (g even; a common index at ±p_0) serve only to set up the second ball and are not needed. □

**Lemma 2.6 (BV structure), L ≥ 2 [TRANSPLANTED: Kostlan Lemma 3.6, with M_L in place of M_{n,m} and |J| ≤ 1].**
N ∈ BV_loc(ℝ^D) ∩ L^∞, DN = J v H^{D−1}⌞Δ_reg, and |DN|(B_R) ≤ H^{D−1}(Δ ∩ B_R) ≤ C_L R^{D−1}.

*Proof.* Kostlan Lemma 3.6 verbatim:
- Gauss–Green on the boxes 𝒰_± of Lemma 2.1, plus local constancy (Lemma 2.5(a)), for test fields supported off the closed set Δ_sing;
- removal of the compact H^{D−1}-null set Δ_sing ∩ B̄_R (Lemma 2.4) with cut-offs φ_δ satisfying ∫|∇φ_δ| ≤ C_D δ; the error term is
  ≤ M_L ‖ψ‖_∞ C_D δ (F3);
- dominated convergence, with |J| ≤ 1 and Cor. 2.3(a).

No step depends on the base manifold beyond the facts cited. □

**Theorem 2.7 (pivotal identity), L ≥ 2 [TRANSPLANTED: Kostlan §4 = N096 §4].**

  Var N(f_L) = ∫_0^1 Φ'(t) dt,   Φ'(t) = ∬_{Δ_reg × Δ_reg} J(ξ) J(η) K_L(p(ξ) − p(η)) γ_t(ξ, η) dH^{D−1}(ξ) dH^{D−1}(η),

with an absolutely convergent integrand for each t < 1.

*Proof / torus check.* Kostlan §4 verbatim:
- *Continuity of Φ on [0, 1].* Δ is closed and null (2.1(a)), N is locally constant off Δ (2.5(a)), and |N| ≤ M_L (F3).
- *Heat identity.* ∂_t g_t = ∂_a∂_b g_t for the bivariate normal density with correlation t; dimension-free;
  `identities_check.py`(1) verifies it symbolically. It gives Φ ∈ C¹(0, 1) with Φ' = Σ_i ∬ N N ∂_{x_i}∂_{y_i} γ_t.
- *Two integrations by parts* against DN = J v H^{D−1}⌞Δ_reg, using |N| ≤ M_L and |DN|(B_R) ≤ C_L R^{D−1} (Lemma 2.6).
- ⟨v(ξ), v(η)⟩ = ⟨Y(p(ξ)), Y(p(η))⟩ = K_L(p(ξ) − p(η)).
- *Mehler's formula* gives Φ' ≥ 0 and ∫_0^1 Φ' = Φ(1) − Φ(0) = Var N. □

---

## 3. Two-point Kac–Rice bound on the torus

**Lemma 3.1 (Gaussian disintegration) [TRANSPLANTED unchanged: Kostlan Lemma 5.1 = N096 Lemma 5.1].** For W ~ N(0, Γ) on ℝ^a with
Γ > 0, T : ℝ^a → ℝ^b linear and onto, and φ ≥ 0:
∫_{ker T} φ γ_W dH^{a−b} = √(det TT*) · p_{TW}(0) · E[φ(W) | TW = 0].

**Proposition 3.2 (two-point formula), L ≥ 2, 0 < t < 1 [TRANSPLANTED: Kostlan Prop. 5.2; constants recomputed].**

  ∬_{Δ_reg²} |K_L(p(ξ) − p(η))| γ_t dH^{D−1} dH^{D−1} = ∬_{𝕋^m × 𝕋^m} |K_L(p − q)| p_t(p, q) dp dq,

  p_t(p, q) := (2π)^{−(m+1)} (det Σ_t)^{−1/2} E[ |det H_X(p)| |det H_{X^t}(q)| | U_X(p) = 0, U_{X^t}(q) = 0 ],

  Σ_t := [[A, tB], [tB^T, A]],  B = B(q − p).

*Proof / torus check.*
- On Δ_reg, C_0(ξ) = {p(ξ)}, so the double sum over C_0(ξ) × C_0(η) has a single term (Kostlan had 4 terms and a factor ¼). Δ_sing is
  null (Lemma 2.4).
- Apply (★_𝕋) in ξ and then in η (Tonelli); each application contributes λ^{−m/2}.
- Lemma 3.1 with W = (X, X^t), Γ = [[I, tI], [tI, I]] > 0 and T = M(p) ⊕ M(q): T is onto by F1, √(det TT*) = det A = λ^m,
  TW = (U_X(p), U_{X^t}(q)) has covariance Σ_t, and p_{TW}(0) = (2π)^{−(m+1)} (det Σ_t)^{−1/2}.
- The λ-factors cancel: λ^{−m/2} · λ^{−m/2} · λ^m = 1. □

**Lemma 3.3 (Hessian factor) [TRANSPLANTED: Kostlan Lemma 5.3′, with variance bound μ_4 in place of 3].** The conditional
expectation in p_t is at most c^H_m μ_4^m ≤ c^H_m m^{2m} L^{4m}, where c^H_m := (m!)²(2m−1)!!.

*Proof.* Conditional variances of the Hessian entries are at most the unconditional ones, which are ≤ μ_4 by F2 (also for X^t, since
X^t ~ N(0, I_D)). Then expand the determinant, apply Cauchy–Schwarz and Hölder, and use Gaussian moments, exactly as in Kostlan. □

**Lemma 3.4 (time integral) [TRANSPLANTED: Kostlan Lemma 5.4′, applied to S̃].** For q ≠ p,
det Σ_t = (det A)² ∏_{i=1}^{m+1} (1 − t² + t² σ̃_i) = λ^{2m} ∏_i (1 − t² + t² σ̃_i), and

  ∫_0^1 ∏_i (1 − t² + t² σ̃_i)^{−1/2} dt ≤ C^{(1)}_m σ̃_2^{−(m−1)/2},  C^{(1)}_m = ½(4/3)^{(m+1)/2} + 2^m ∫_0^∞ (1+u²)^{−m/2} du.

*Proof.* By the Schur complement, det Σ_t = det A · det(A − t² B^T A^{−1} B) = (det A)² det(I − t² B̃^T B̃)
= (det A)² det((1 − t²)I + t² S̃). `identities_check.py`(3) checks this numerically. S̃ = I − B̃^T B̃ is symmetric with eigenvalues
in [0, 1], which are exactly the hypotheses of Kostlan's Lemma 5.4′ (stated there for S = I − B^T B); its proof applies verbatim. □

---

## 4. Proof of T1

*L = 1.* By F3, 0 ≤ N(f_1) ≤ M_1 a.s., so Var N(f_1) ≤ M_1², a constant depending only on m.

*L ≥ 2.* By Theorem 2.7, |J| ≤ 1 (Lemma 2.5) and Proposition 3.2,

  Var N(f_L) ≤ ∫_0^1 ∬_{Δ_reg²} |K_L(p(ξ) − p(η))| γ_t ≤ ∫_0^1 ∬_{𝕋^m × 𝕋^m} |K_L(p − q)| p_t(p, q) dp dq dt.

By Lemmas 3.3 and 3.4 (Tonelli for the t-integral), with x = q − p and w = Lx,

  ∫_0^1 p_t dt ≤ (2π)^{−(m+1)} c^H_m μ_4^m λ^{−m} C^{(1)}_m σ̃_2(w)^{−(m−1)/2} ≤ C_m L^{2m} σ̃_2(w)^{−(m−1)/2},

since μ_4/λ ≤ m² L⁴ / (c_λ L²). The double integral of a function of p − q is (2π)^m times its integral over [−π, π]^m, so

  Var N ≤ C_m L^{2m} ∫_{[−π,π]^m} |K_L(x)| σ̃_2(Lx)^{−(m−1)/2} dx = C_m L^m ∫_{Q_L} |k_L(w)| σ̃_2(w)^{−(m−1)/2} dw. (4.1)

By T3(b), σ̃_2(w)^{−(m−1)/2} ≤ c^{−(m−1)/2} max(1, |w|^{1−m}). Using |k_L| ≤ 1 on |w| ≤ 1,

  ∫_{Q_L} |k_L| σ̃_2^{−(m−1)/2} ≤ c^{−(m−1)/2} ( ∫_{|w|≤1} |w|^{1−m} dw + ∫_{Q_L} |k_L| ) = c^{−(m−1)/2} ( |S^{m−1}| + L^m ‖K_L‖_1 ).

Hence Var N(f_L) ≤ C_m L^m (1 + L^m ‖K_L‖_1) for all L ≥ 1. □

*Remarks.*
1. (4.1) is the real content. Only |k_L| appears as a weight, coming from ⟨v(ξ), v(η)⟩. The derivatives of k_L enter only through
   σ̃_2, and T3(b) bounds σ̃_2 below uniformly in L. In BMM25 the weight is K̃(x) = sup_{|y−x|≤1} |K(y)|, which comes from the
   boundary strata of the box; on the torus there is no boundary.
2. The near-diagonal region contributes C_m L^m, the order of E N; the rest contributes L^m ∫_{|w|>1} |k_L|.
3. Constants are not chased. The only non-effective one is c of T3(b).

---

## 5. Claim T2: the kernel bounds

**Lemma 5.1 (cube).** For L ≥ 1, ‖K_L‖_1 = (ℓ_L/(2L+1))^m, where ℓ_L := ∫_{−π}^{π} |D_L(θ)| dθ and
D_L(θ) = Σ_{|n|≤L} e^{inθ} = sin((L+½)θ)/sin(θ/2). Moreover ℓ_L ≤ 6 + 2π log(πL). Hence
‖K_L‖_1 ≤ ((6 + 2π log(πL))/(2L+1))^m ≤ C_m ((1 + log L)/L)^m.

*Proof.* K_L(x) = ∏_j D_L(x_j)/(2L+1) because the cube is a product, and |D_L(θ)| ≤ min(2L+1, π/|θ|) on [−π, π]. So
ℓ_L ≤ 2∫_0^{1/L} (2L+1) dθ + 2∫_{1/L}^{π} π/θ dθ ≤ 6 + 2π log(πL). □

`identities_check.py`(5) checks the bound for L ≤ 1000, and `kernel_l1.py` gives L^m ‖K_L‖_1/(1+log L)^m decreasing to about
(4/π)^m for L ≤ 16384. The order is sharp: ℓ_L = (8/π) log L + O(1), the classical Lebesgue constant.

**Lemma 5.2 (ball: spherical Lebesgue constant).** For R ≥ 1 and D°_R(x) := Σ_{k∈ℤ^m, |k|≤R} e^{ik·x},
∫_{[−π,π]^m} |D°_R| ≤ C_m R^{(m−1)/2}. Hence ‖K_L‖_1 = D^{−1}‖D°_L‖_1 ≤ C_m L^{(m−1)/2}/(c_m L^m) = C'_m L^{−(m+1)/2}.

*Proof.* Write G_g(y) := ∫_{ℝ^m} g(ξ) e^{iξ·y} dξ. Fix a radial ρ ∈ C_c^∞(B_1) with ρ ≥ 0 and ∫ρ = 1, and put ρ_h := h^{−m}ρ(·/h).
Four standard facts:
- (F-a) Bessel bound. I_R(y) := G_{1_{B_R}}(y) = (2πR/|y|)^{m/2} J_{m/2}(R|y|). With |J_{m/2}(s)| ≤ C_m min(s^{m/2}, s^{−1/2}) this
  gives |I_R(y)| ≤ C_m R^{(m−1)/2} |y|^{−(m+1)/2} for all y ≠ 0.
- (F-b) |G_ρ| ≤ 1 and |G_ρ(z)| ≤ C_m (1+|z|)^{−2m}.
- (F-c) Shell count. #{k ∈ ℤ^m : R − h ≤ |k| ≤ R + h} ≤ C_m R^{m−1} h for 1 ≤ h ≤ R: the unit cubes centred at these points are
  disjoint and lie in a shell of width 2h + √m.
- (F-d) Poisson summation. For g ∈ C_c^∞, Σ_k g(k) e^{ik·x} = Σ_{ν∈ℤ^m} G_g(x + 2πν).

If R < 2, the bound is trivial (|D°_R| ≤ C_m). Let R ≥ 2, and for 1 ≤ h ≤ R/2 put χ_h := 1_{B_R} ∗ ρ_h ∈ C_c^∞. Then 0 ≤ χ_h ≤ 1,
χ_h = 1_{B_R} off the shell R − h ≤ |ξ| ≤ R + h, and G_{χ_h}(y) = I_R(y) G_ρ(hy). Split D°_R = P_h + E_h with
P_h := Σ_k χ_h(k) e^{ik·x} and E_h := Σ_k (1_{B_R} − χ_h)(k) e^{ik·x}.
- ‖E_h‖²_{L²([−π,π]^m)} = (2π)^m Σ_k |1_{B_R} − χ_h|²(k) ≤ C_m R^{m−1} h, by (F-c).
- For x ∈ [−π,π]^m and ν ≠ 0, |x + 2πν| ≥ π|ν|_∞. By (F-a), (F-b) and (F-d),
  |P_h(x)| ≤ |I_R(x)| + C_m R^{(m−1)/2} Σ_{ν≠0} |ν|_∞^{−(m+1)/2}(1 + h|ν|_∞)^{−2m} ≤ |I_R(x)| + C'_m R^{(m−1)/2} h^{−2m}.

Let J := max{j ≥ 0 : 2^j ≤ R/2}, A_j := {2^{−j−1} < |x| ≤ 2^{−j}} for 0 ≤ j ≤ J, B_* := {|x| ≤ 2/R} (which contains
{|x| ≤ 2^{−J−1}}), and A_out := [−π,π]^m ∩ {|x| > 1}. Then:
- *On B_*:* |D°_R| ≤ C_m R^m and |B_*| ≤ C_m R^{−m}, so the contribution is ≤ C_m.
- *On A_j, with h = 2^j:* ∫_{A_j} |D°_R| ≤ |A_j|^{1/2} ‖E_h‖_2 + ∫_{A_j} |I_R| + C'_m R^{(m−1)/2} |A_j|. This is at most
  C_m [ (2^{−jm} R^{m−1} 2^j)^{1/2} + R^{(m−1)/2} 2^{j(m+1)/2} 2^{−jm} + R^{(m−1)/2} 2^{−jm} ] ≤ C_m R^{(m−1)/2} 2^{−j(m−1)/2}.
  The sum over j converges because m ≥ 2.
- *On A_out, with h = 1:* similarly ≤ C_m R^{(m−1)/2}. □

`kernel_l1.py`: L^{(m+1)/2} ‖K_L‖_1 is 23–25.6 for m = 2 (L = 4…256, drifting up slowly, about 1% per doubling; consistent with
lower-order terms) and 108.8–111 for m = 3 (L = 4…32). The N = 8L vs 16L grid control changes the values by < 0.1%. The order
R^{(m−1)/2} is the classical order of the spherical Lebesgue constants (Il'in; Babenko). I did not consult those sources; the proof
above is self-contained.

**Proof of T2.** Insert the lemmas into T1:
- (a) cube: C_m L^m (1 + C(1 + log L)^m) ≤ C'_m L^m (1 + log L)^m;
- (b) ball: C_m L^m (1 + C L^{(m−1)/2}) ≤ C'_m L^{(3m−1)/2}.

Both hold for all L ≥ 1 (L = 1 by F3). □

Both kernel bounds are sharp in order, so these are the best exponents T1 can give. Whether Var N is really that large is a
separate question. The Monte Carlo in §9 suggests Var N ≍ L² for m = 2, for both cutoffs (evidence only).

---

## 6. Claim T4

**T4 is VALID.**
- NS16 §2.1 treats exactly the cube ensemble (on ℝ^m/ℤ^m with e^{2πiν·x}, |ν|_∞ ≤ n; the dilation x ↦ x/2π identifies it with
  ours and preserves N), with scaling parameter L = n. It verifies the conditions of Theorem 3 through the convergence of the scaled
  kernels, with all derivatives, to ∏_j sin 2π(u_j − v_j)/(2π(u_j − v_j)), whose spectral measure is the normalized Lebesgue
  measure on [−1,1]^m.
- NS16 Theorem 3(i) applies with φ ≡ 1 ∈ C_0(𝕋^m), since 𝕋^m is compact (this is NS16 §1.5.2). It gives
  E*|L^{−m} N(f_L) − c| → 0 with c := n_∞(𝕋^m).
- N(f_L) is measurable (locally constant off the closed null set Δ, Lemma 2.1), so E* = E.
- With 0 ≤ N(f_L) ≤ M_L ≤ C_m L^m a.s. (F3):
  Var N ≤ E(N − cL^m)² ≤ ‖N − cL^m‖_∞ · E|N − cL^m| ≤ (C_m + c) L^m · o(L^m) = o(L^{2m}).
- Theorem 3 carries no rate, so neither does this. NS16 §1.5.2 itself says that "finding an asymptotic formula (or even a decent
  estimate) for the variance of the total number of nodal components in such regimes remains an open problem".

For the ball cutoff the same deduction should go through, using the band-limited framework (Sarnak–Wigman, NS16 ref. [28]). That is
not part of T4 and I did not check it in detail.

---

## 7. Claim T5: literature check

**Finding.** I found no source giving Var N(f_L) ≤ C L^{2m−δ}, for any δ > 0, for the cube or the ball ensemble (m ≥ 2).
BMM25 Theorem 4 does not apply to these ensembles. T5 is therefore consistent with the literature I could find: new as far as we
can tell. It is a negative statement, and its limits are listed at the end of this section.

**Sources and what they give.**
1. **NS16** (arXiv:1507.02017).
   - Theorem 3 with §1.5.2 gives N(f_L) = (n_∞ + o(1))L^m in mean, with no rate.
   - §1.5.2 states that the variance question (even "a decent estimate") is open.
   - In §1.6.3, after recalling exponential concentration for random spherical harmonics (and Rozenshein's arithmetic random
     waves), NS16 writes: "We were unable to prove the exponential concentration for other ensembles considered here. The
     difficulty is caused by the small components, which do not exist when f_L is an eigenfunction of the Laplacian."
2. **BMM25** (arXiv:2303.07823v2), Theorem 4: Var N_⋆(R) ≤ c R^d ∫_{Λ_{2R}} K̃, with K̃(x) = sup_{|y−x|≤1} |K(y)|, for
   stationary fields on ℝ^d under Assumption 1. Checked against the periodic field F_L (equivalently f_L):
   - (i) Assumption 1(2) requires max_{|α|≤2} |∂^α K(x)| → 0 as |x| → ∞. It fails: k_L(2πLν) = 1 for all ν ∈ ℤ^m.
   - (ii) Assumption 1(3) requires the spectral support to contain an open set or a sphere. It fails: μ_L has finite support.
   - (iii) Even the weakest non-degeneracy used (Remark 14) requires (f(0), ∇f(0), f(x), ∇f(x)) to be non-degenerate for every
     x ≠ 0. This fails at the periods x ∈ 2πLℤ^m ∖ {0}, where U(x) = U(0).
   - (iii′) BMM25 states that "Assumption 1 is used in only one place (in the proof of Lemma 6)". Lemma 6 asserts
     DC(f(0), f^t(x), ∇_{I_1}f(0), ∇_{I_2}f^t(x)) ≥ c for |x| ≥ 1, uniformly in t ∈ [0, 1), with c "depending only on the
     field f"; its proof uses ∂^α K(x) → 0. For a periodic field this is false: at a period x, f(x) = f(0), so the determinant tends
     to 0 as t → 1. On the torus, T3(b) together with the time-integral Lemma 3.4 replaces Lemma 6.
   - (iii″) BMM25 Remark 3 says that R^d ∫_{Λ_{2R}} K̃ may be replaced by ∬|K(x − y)| over Λ_R × Λ_R *and its boundary faces of all
     dimensions*. This confirms that K̃ comes from boundary strata, which the torus does not have.
   - (iv) N_⋆(R) counts components contained in the box Λ_R ⊂ ℝ^d. A non-contractible component on the torus lifts to an unbounded
     set and is never counted, and a contractible one lifts to infinitely many copies. So the quantity is not N(f_L).
   - (v) Uniformity. The constant of Theorem 4 depends on the field (Remark 3: c′(1 + ℓ^{2d}) with c′ "depending only on the
     field f"; Lemma 6's constant comes from compactness for one fixed field). No uniformity along a sequence of fields (F_L)_L is
     stated. Supplying it is exactly the role of T3(b).

   *Credit note.* My proof of T1 has the BMM25 / N096 structure: an interpolation (covariance) formula, Kac–Rice on the
   discriminant, and the time integral. Applied to the Euclidean limit fields F_∞ (which do satisfy Assumption 1), BMM25 Theorem 4
   gives R^m (log R)^m for the sinc-product field (K̃(x) ≍ ∏_j min(1, 1/|x_j|)) and R^{(3m−1)/2} for the ball field
   (|K(x)| ≲ |x|^{−(m+1)/2}). These are the same exponents as T2. So T1/T2 are the torus, sequence-uniform counterparts of known
   Euclidean bounds. The new inputs are uniformity in L (T3) and the absence of boundary terms (weight |K| instead of K̃).
3. **BMR20** (arXiv:1811.08169). A covariance formula for topological (increasing) events; per McAuley it holds on general
   manifolds. It gives no variance bound for N(f_L).
4. **BMM24** (arXiv:2205.09085). CLT for the number of excursion-set components of Euclidean stationary fields with decaying
   correlations; it does not cover torus ensembles.
5. **McAuley** (arXiv:2601.04002).
   - Euclidean only. Assumption (Basic)(3), sup_{|α|≤2} |∂^α K| → 0, and (4), spectral support containing an open set, both fail for
     periodic fields.
   - Its survey of variance results lists only Euclidean results (variance asymptotics for integrable covariances, and R^{2d−α}
     bounds under power-law decay).
   - It also lists concentration for Laplace eigenfunctions on the sphere and the torus, noting that these "rely heavily on specific
     properties of Laplace eigenfunctions".
   - Its outlook names "ensembles of Gaussian fields on manifolds with suitable stationary local limits" as a possible future
     direction.
6. **Arithmetic random waves** (Rozenshein, arXiv:1604.00638). Exponential concentration of N for monochromatic waves on 𝕋²
   (spectrum on a circle). This is a different ensemble from both cutoffs, and concentration at fixed ε does not give a power saving
   in the variance.
7. **Searches.**
   - arXiv API keyword queries combining: nodal components, nodal domains, number of connected components, variance, fluctuations,
     random trigonometric polynomials, torus, band-limited, Riemannian random waves.
   - OpenAlex citing-work lists of NS16 (167 citing works), BMM25, BMR20, BMM24, Nazarov–Sodin 2020 ("Fluctuations in the number
     of nodal domains") and McAuley 2026 (2 citing works). The union is about 180 works, filtered by (torus | trigonometric |
     band-limited | random wave | periodic) and (variance | fluctuation | concentration | second moment | CLT).

   Nothing relevant came up. The near misses are all different functionals or ensembles:
   - Stecconi–Todino 2607.09946: variance of the nodal volume for Riemannian random waves, a local functional;
   - Gass 2005.06389: almost-sure nodal volume;
   - Angst–Poly–Pham 1610.05360: nodal length of trigonometric polynomials;
   - Priya 2012.10302: monochromatic waves;
   - Huang–Su–Wang 2610.16986: zeros in dimension 1;
   - Cheng–Liu–Shao–Xu 2610.37240: the unbounded component, Euclidean;
   - Gass et al. 2512.17076: non-Gaussian random waves;
   - Coppini–Ruszel 2610.04452: linear statistics of lattice fields.

   The N094 problem sheet also records that no variance bound is stated for trigonometric ensembles on 𝕋^m.

**Limits of this check.** The searches are keyword- and citation-based. A paper indexed under other words, not citing these seeds,
or not in English could be missed. MathSciNet and zbMATH were not searched.

---

## 8. Transplanted statements and their hypotheses on the torus

"Kostlan" refers to `targets/kostlan-variance/constructor_A.md`, whose proofs are in turn N096's (verified by the Kostlan audit).

| Kostlan statement | Used here as | What its proof needs | Check on 𝕋^m |
|---|---|---|---|
| Lemma 3.1 (regular part of Δ) | Lemma 2.1 | rank M(p) = m+1 ∀p; compact base; \|Y\| ≠ 0 | F1: A = diag(1, λ, …) > 0. 𝕋^m compact. \|Y\|² = K_L(0) = 1. Antipodal symmetry (Kostlan F3) not used: C_0 = {p}. |
| Lemma 3.2 (★) area formula | Lemma 2.2 (★_𝕋) | an orthonormal basis built from Y, e_iY | The basis is (∂_iY/√λ, Y, b_j); the Jacobian becomes \|det H\| λ^{−m/2}. |
| Cor. 3.3 | Cor. 2.3 | (★), homogeneity | ✓ |
| Lemma 3.4′ (Δ_sing null) | replaced by Lemma 2.4 | rank of [M(p); M(q)] for p ≠ q | Rank 2m + 2 for all p ≠ q when L ≥ 2 (Lemma 1.1), stronger than Kostlan's. False at L = 1, where T1 is trivial. |
| Lemma 3.5′ (+ 3.5′.E Ehresmann with boundary, 3.5′.G gluing) | Lemma 2.5 | Morse chart at each level-0 critical point; compactness; transversality; the gluing-graph count | One critical point, so one ball and \|J\| ≤ 1 (Kostlan: two balls, \|J\| ≤ 2). Parity facts not needed. |
| Lemma 3.6 (BV) | Lemma 2.6 | a-priori bound on N; Δ_sing null; \|J\| bounded; H^{D−1}(Δ ∩ B_R) ≲ R^{D−1} | F3 (Milnor after the half-angle substitution, plus the cut-locus argument); Lemma 2.4; Lemma 2.5; Cor. 2.3. |
| §4 (pivotal identity) | Theorem 2.7 | Δ closed and null; N locally constant and bounded; BV; ⟨v, v⟩ = kernel | ✓; ⟨Y(p), Y(q)⟩ = K_L(p − q). |
| Lemma 5.1 (disintegration) | Lemma 3.1 | linear algebra | unchanged |
| Prop. 5.2 (two-point formula) | Prop. 3.2 | (★); Δ_sing null; T onto | Constant 1 instead of ¼. λ^{−m/2} · λ^{−m/2} · det A = 1. |
| Lemma 5.3′ (Hessian factor) | Lemma 3.3 | bound on entry variances | μ_4 ≤ m² L⁴ instead of 3. |
| Lemma 5.4′ (time integral) | Lemma 3.4 | S = I − B^T B with eigenvalues in [0, 1] | Applied to S̃ = I − B̃^T B̃; det Σ_t = (det A)² det((1−t²)I + t² S̃). |

Not transplanted, new here:
- T3(a)–(c) (Lemmas 1.1–1.5);
- F3 (a-priori bound on the torus);
- both kernel bounds (Lemmas 5.1–5.2);
- the deduction of T4.

---

## 9. Numerics (evidence only; no step of any proof depends on them)

All runs used `nice -n 10` and at most 2 cores. Outputs are in `code_blind_A/*.out`, all small text files.

1. **`two_point_scan.py`** (T3). Exact trigonometric sums; the fundamental domain of Q_L is scanned on a fine grid near the origin and
   a coarse grid far away, plus 14 log-spaced radial families down to |w| = 10^{−3}.
   - m = 2, cube, L ∈ {2, …, 40}: min σ̃_2/min(|w|,1)² = 0.160 → 0.127.
   - m = 2, ball: 0.069 (L = 2), then 0.140–0.153.
   - m = 3, cube (L ≤ 6): 0.142–0.160. m = 3, ball (L ≤ 8): 0.109–0.130.
   - All minima are attained near |w| = 1. The minimum of σ̃_1 on |w| ≥ 1 is 3·10^{−5} to 3·10^{−4}, positive.
   - Decay constant sup |w|_∞ max_{|α|≤2} |∂^α k_L|: ≤ 1.89 (cube; the bound 3π/2 ≈ 4.71 is proved) and ≤ 2.42 (ball).
   - L = 1 controls: σ̃_1 = 0 at w = (π, 0, …) for the cube, and everywhere for the ball. L = 2 at w = (2π, 0, …): σ̃_1 ≥ 0.64.
2. **`kernel_l1.py`** (T2).
   - Cube: L^m ‖K_L‖_1/(1 + log L)^m decreases from 9.0 (m = 2) and 27.2 (m = 3) at L = 1 to 2.33 and 3.56 at L = 16384.
   - Ball: L^{3/2} ‖K_L‖_1 ∈ [14.6, 25.6] for m = 2 (L ≤ 256), and L² ‖K_L‖_1 ∈ [76, 111] for m = 3 (L ≤ 32).
3. **`identities_check.py`**:
   - the heat identity (symbolic residual 0);
   - the half-angle identity (error ≤ 1.5·10^{−15});
   - the det Σ_t factorization and σ̃_i ∈ [0, 1] (error ≤ 1.6·10^{−15});
   - the L = 1 cube relation (≤ 3·10^{−15});
   - the bound ∫|D_L| ≤ 6 + 2π log(πL) (L ≤ 1000).
4. **`mc_torus2d.py`**: Monte Carlo of N(f_L) on 𝕋², counting components by periodic marching squares on a 16L × 16L grid.
   Sanity checks on explicit functions give the correct counts (2, 2, 1, 8, 2). Resolution control at L = 16, comparing 16L with
   32L on the same samples: for the ball the mean change is 0.00 and the maximum 2; for the cube the mean change is −0.27 on N ≈ 43,
   the maximum 6, and 61% of samples change. The variance estimates are therefore good to a few percent only.

   Results (m = 2; seed 20261221; ± is the normal-theory standard error v·√(2/(n − 1)) of the sample variance v):

   | cutoff | L | samples | E N/L² | Var N/L² | Var N/(L²(1 + log L)²) | Var N/L^{5/2} |
   |---|---|---|---|---|---|---|
   | cube | 4 | 20000 | 0.264 | 0.154 ± 0.002 | 0.0270 | 0.0770 |
   | cube | 8 | 20000 | 0.193 | 0.146 ± 0.001 | 0.0154 | 0.0517 |
   | cube | 16 | 10000 | 0.169 | 0.139 ± 0.002 | 0.0098 | 0.0348 |
   | cube | 32 | 5000 | 0.161 | 0.133 ± 0.003 | 0.0067 | 0.0235 |
   | cube | 64 | 2500 | 0.158 | 0.135 ± 0.004 | 0.0051 | 0.0169 |
   | cube | 128 | 800 | 0.156 | 0.132 ± 0.007 | 0.0039 | 0.0117 |
   | ball | 4 | 20000 | 0.187 | 0.090 ± 0.001 | 0.0159 | 0.0451 |
   | ball | 8 | 20000 | 0.133 | 0.092 ± 0.001 | 0.0097 | 0.0324 |
   | ball | 16 | 10000 | 0.120 | 0.094 ± 0.001 | 0.0066 | 0.0236 |
   | ball | 32 | 5000 | 0.118 | 0.095 ± 0.002 | 0.0048 | 0.0167 |
   | ball | 64 | 2500 | 0.117 | 0.098 ± 0.003 | 0.0037 | 0.0123 |
   | ball | 128 | 800 | 0.117 | 0.096 ± 0.005 | 0.0028 | 0.0085 |

   Var N/L² levels off for both cutoffs. For the cube it decreases from 0.154 to about 0.133 and is flat within error for L ≥ 32;
   for the ball it stays between 0.090 and 0.098. The ratios against the T2 rates,
   Var N/(L²(1 + log L)²) for the cube and Var N/L^{5/2} for the ball, decrease steadily. This suggests Var N ≍ L^m for m = 2, well
   inside T2. It is evidence only, subject to the resolution caveat above (mainly for the cube).

---

## 10. Weakest points

1. **T3(b)'s constant is non-effective.** It rests on three compactness steps: the uniform positivity of c_1 (weak convergence
   μ_L → μ_∞), the middle range (C² convergence to the limit field plus its exact non-degeneracy, Lemma 1.4), and finitely many small
   L (Lemma 1.1). Each step is standard, but no explicit c is produced. Numerics give c ≈ 0.07–0.16.
2. **The topological jump |J| ≤ 1 and the BV / integration-by-parts machinery are transplanted.** These are Kostlan Lemmas 3.5′
   (with 3.5′.E, 3.5′.G), 3.6 and §4, which go back to N096. I re-checked every hypothesis on the torus (§8) but did not re-derive the
   gluing-graph case analysis (α)–(δ) line by line. The torus case needs only one ball, which is the simpler half of Kostlan's
   argument.
3. **The λ-bookkeeping in Proposition 3.2 is my own.** An error there would change the power of L, not only a constant. I checked it
   twice: a factor λ^{−m/2} per point from the area formula, √(det TT*) = λ^m, and det Σ_t = λ^{2m} ∏(…). As a consistency check, the
   near-diagonal part of (4.1) is of order L^m, the order of E N.
4. **The ball kernel bound quotes standard facts without proof:** the Bessel bound |J_ν(s)| ≲ min(s^ν, s^{−1/2}), Poisson
   summation, and the shell count.
5. **T4 relies on NS16 Theorem 3 and NS16's verification of its conditions for the cube ensemble in §2.1.** I did not re-verify the
   proof of NS16 Theorem 3.
6. **T5 is a negative literature statement,** with the limits listed at the end of §7.
7. **The numerics are evidence only.** The Monte Carlo grid resolution matters at the percent level for the cube cutoff.

---

## 11. Summary for the coordinator

- T1 is VALID. It needs T3(a) and T3(b); T3(c) is used only to prove T3(b). The key formula is (4.1):
  Var N ≤ C_m L^m ∫_{Q_L} |k_L| σ̃_2^{−(m−1)/2}.
- T2 is VALID. Both kernel bounds are proved and both are sharp in order.
- T3 is VALID for L ≥ 2. T3(a) and T3(b) fail at L = 1 for both cutoffs (explicit relations above); T3(c) holds for all L ≥ 1.
- T4 is VALID.
- T5: no prior power-saving bound was found. BMM25 Theorem 4 does not apply (§7, items 2(i)–(v)). In particular, its Lemma 6, the
  only place where its Assumption 1 is used, is false at the periods of a periodic field, and its constant is not uniform along a
  sequence of fields. Applied to the Euclidean limit fields, it gives the same exponents as T2, which a write-up should acknowledge.
- The md5 of this file is reported in the final message; it cannot be recorded inside the file.
