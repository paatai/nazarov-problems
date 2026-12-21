# Blind reconstruction A — target `kostlan-variance` (problem N094), claims K1–K4

Curated by Paata Ivanisvili.

- Role: blind reconstructor, level 1 (statements only: `blind_statements_A.md`).
- Read: the brief, `targets/ROLES.md`, `problems/N094-*/problem.tex`, `paper/nodal-variance/main.tex` (N096, used as published
  input), `targets/nodal-variance/` (NOTE.md, AUDIT.md, the Kostlan side remark §9.3 of its constructor file), and the literature.
- Not read: every file of `targets/kostlan-variance/` other than the brief (only the directory listing was seen).
- Started: Sun Dec 20 11:28 PM PST 2026.

## Status log
- 2026-12-20 23:29 PST — file created; working plan below. Verdicts are provisional until §8.
- 2026-12-20 23:34 PST — two-point structure computed in closed form and checked against an independent symbolic
  computation (agreement 5e-51, `code_blind_A/twopoint_check.py`, outputs `twopoint_*_output.txt`). Provisional findings:
  (i) the N096 near-diagonal argument (Minkowski's determinant inequality + det S ≳ ρ^{2m+6}) gives an integrable
  majorant only for m = 2; for m = 3 it diverges logarithmically and for m ≥ 4 like a power. (ii) Replacement: the time
  integral is controlled by the second-smallest eigenvalue λ₂ of the conditional covariance S alone,
  ∫₀¹ det(Σ_t)^{-1/2} dt ≤ C_m (1 + λ₂^{-(m-1)/2}), and for Kostlan λ₂ ≥ c·min(ρ, π√n − ρ, 1)² explicitly, uniformly in
  n ≥ 3. This gives a near-diagonal integrand ≍ ρ^{-(m-1)}, integrable in every dimension. Full proofs to follow.
- 2026-12-20 23:45 PST (status) — Monte Carlo on S² (n = 16 … 1600) finished: Var N/n ≈ 0.36–0.41, flat in n. Writing
  the proofs now.
- 2026-12-20 23:59 PST (status) — §§1–6 written (K4, K3, K1, K2 proofs; N096 question decided). S² Monte Carlo
  complete; S³ Monte Carlo running. Next: numerics summary, literature, verdicts.
- 2026-12-21 00:03 PST (status) — §§7–9 written (numerics, literature, verdicts); proofread; S³ Monte Carlo
  (`mc_kostlan_s3.py`) still running, results to be added to §7.4.
- 2026-12-21 00:17 PST (final) — S³ Monte Carlo finished and added as §7.4; literature references re-checked against
  the downloaded papers and search logs. All jobs stopped. Verdicts in §9 are final: K1 VALID, K2 VALID, K3 VALID
  (all parts), K4 VALID for n ≥ 3 in the precise form (K4-i)–(K4-iii) (false for n ≤ 2, not needed); N096
  near-diagonal argument works only for m = 2, replaced by Lemma 2.5 with Proposition 2.4; literature: no variance
  bound for Kostlan component counts in print.

## 0. Working plan
1. Setting and normalisation (sphere of radius √n, coefficient space, two-point matrices).
2. K2 (topology: nodal domains = N + 1).
3. K3 (discriminant, local structure, jumps, BV, variance identity) — adapt the N096 proof to S^m and to Morse
   indices 0..m.
4. K4 (two-point non-degeneracy): qualitative (all n ≥ 3, q ≠ ±p) and quantitative (uniform in n).
5. K1: two-point Kac–Rice bound. Check whether the N096 near-diagonal argument (Minkowski + det S ≳ ρ^{10}) extends
   to m ≥ 3; if not, replace it.
6. Numerics in `code_blind_A/` (evidence only).
7. Literature check.
8. Verdicts.

(Sections below are numbered by topic; the claims are treated in the order K4 → K3 → K1 → K2, because K1 and K3 use K4.)

---

## 1. Setting, normalisation and standing facts

Throughout m ≥ 2. Work on the sphere of radius √n,
𝕊 := S^m(√n) = {x ∈ R^{m+1} : |x| = √n}, with the round metric, volume dV and geodesic distance d.
Put f(x) := f_n(x/√n) on 𝕊. Then E f(x)f(y) = K(x,y) := (x·y/n)^n = cos^n(d(x,y)/√n), and N(f_n) = N(f).
Points at distance ρ on 𝕊 correspond to unit vectors at angle θ = ρ/√n, so ρ ∈ [0, π√n].

**Coefficient space.** Index set {α ∈ N^{m+1} : |α| = n}, D = C(n+m, m). Let Y_α(x) := (n!/α!)^{1/2}(x/√n)^α,
Y = (Y_α) : 𝕊 → R^D, and f_ξ := ⟨ξ, Y⟩ for ξ ∈ R^D. If ξ is standard Gaussian then f_ξ is our field.
By the multinomial theorem ⟨Y(x), Y(y)⟩ = K(x,y); in particular |Y(x)| = 1. The map ξ ↦ f_ξ is a linear bijection of
R^D onto the space of n-homogeneous polynomials (restricted to 𝕊).

**Frames.** For p ∈ 𝕊 and an orthonormal basis e_1, …, e_m of T_p𝕊, let M(p) be the (m+1)×D matrix with rows
Y(p), e_1Y(p), …, e_mY(p) (first derivatives of Y along e_i). Then U_ξ(p) := M(p)ξ = (f_ξ(p), ∇f_ξ(p)) and
L_p := ker M(p) = {ξ : f_ξ(p) = 0, ∇f_ξ(p) = 0}. Let C_0(ξ) := {p ∈ 𝕊 : f_ξ(p) = 0, ∇f_ξ(p) = 0} (singular zeros) and
Δ := {ξ : C_0(ξ) ≠ ∅}, the discriminant (its image on the unit sphere is the Δ of the brief).

**(G1) One-point covariance.** M(p)M(p)^T = Cov(f(p), ∇f(p)) = I_{m+1}, for every n ≥ 1.
*Proof.* By rotation invariance (G4) take p = √n e_0 and e_i the coordinate vectors. E f(p)² = K(p,p) = 1;
E f(p)∂_i f(p) = ∂_{y_i}(x·y/n)^n|_{x=y=p} = (p·p/n)^{n−1} p_i = 0; E ∂_i f(p)∂_j f(p) =
∂_{x_i}∂_{y_j}(x·y/n)^n|_{x=y=p} = (1 − 1/n)(p·p/n)^{n−2} p_j p_i + (p·p/n)^{n−1} δ_ij = δ_ij. ∎
Consequently rank M(p) = m+1 and Π_p := I − M(p)^T M(p) is the orthogonal projection of R^D onto L_p.

**(G2) Hessian.** For F a homogeneous polynomial with f_ξ(x) = F(x/√n), and p̂ = p/√n,
Hess f_ξ(p)(e_i, e_j) = (1/n) D²F(p̂)(e_i, e_j) − F(p̂) δ_ij.
(For g on R^{m+1} restricted to the sphere of radius R with outer normal ν, Hess(g|)(X,Y) = D²g(X,Y) − R^{−1}⟨∇g, ν⟩⟨X,Y⟩;
here ⟨∇g, ν⟩ = n^{−1/2} p̂·∇F(p̂) = √n F(p̂) by Euler's formula.) For the Gaussian field at p̂ = e_0:
E[D²F(e_i,e_j) D²F(e_k,e_l)] = n(n−1)(δ_ik δ_jl + δ_il δ_jk), E[D²F(e_i,e_j)F(e_0)] = 0 (checked symbolically in
`code_blind_A/aux_checks.py`, item 2). Hence H := (Hess f(p)(e_i,e_j)) is a centred Gaussian matrix with
Var H_ii = 3 − 2/n ≤ 3, Var H_ij = 1 − 1/n ≤ 1 (i ≠ j), so E‖H‖_F² ≤ m² + 2m ≤ 3m². For a centred Gaussian vector G with
covariance Γ, Jensen's inequality applied to the weights λ_i/tr Γ gives E|G|^{2m} ≤ (2m−1)!! (tr Γ)^m; hence
E‖H‖_F^{2m} ≤ C_H := (2m−1)!! (3m²)^m, uniformly in n and p.

**(G3) Antipodal symmetry.** Y(−x) = (−1)^n Y(x). Hence f_ξ(−x) = (−1)^n f_ξ(x), Z(f_ξ) and C_0(ξ) are invariant under
x ↦ −x, and K(−x, y) = (−1)^n K(x, y). For w ∈ T_q𝕊 = T_{−q}𝕊 (both equal q^⊥): ∂_w f_ξ(−q) = −(−1)^n ∂_w f_ξ(q).

**(G4) Invariance.** For R ∈ O(m+1) the map ξ ↦ (coefficient vector of f_ξ∘R^{−1}) is linear and carries the standard
Gaussian to the centred Gaussian with covariance kernel K(R^{−1}x, R^{−1}y) = K(x, y), i.e. to itself; so it is an orthogonal
map ϱ(R) of R^D with f_{ϱ(R)ξ} = f_ξ∘R^{−1}. All one- and two-point laws are invariant; two-point quantities depend only on
ρ = d(p,q).

**(G5) Homogeneity.** N(f_{λξ}) = N(f_ξ) for λ ≠ 0, and Δ is a cone.

**(G6) Boundedness of N at fixed n.** sup_{ξ ∉ Δ} N(f_ξ) < ∞ for each n.
*Proof.* (i) Milnor, "On the Betti numbers of real varieties", Proc. AMS 15 (1964), 275–280, Theorem 2 (quoted as
in the literature; the AMS server only returned a verification page, so I could not re-read the original): if V ⊂ R^k is
the common zero set of real polynomials of degree ≤ d, then the sum of the (mod 2) Betti numbers of V is at most
d(2d−1)^{k−1}. Hypotheses: V = Z(f_ξ) ∩ S^m = {F = 0, |x|² − 1 = 0} ⊂ R^{m+1}, polynomials of degree ≤ max(n,2). So
N = b_0(V) ≤ max(n,2)(2max(n,2)−1)^m. (The O(d^k) form of this bound is quoted in Lerario–Lundberg, IMRN 2015,
arXiv:1212.3823, Remark 3, and Basu–Lerario–Natarajan, arXiv:1911.13256, §2, which I did read.)
(ii) Independent argument: Δ is the projection of the real algebraic set {(x, ξ) : |x|² = 1, F_ξ(x) = 0,
∇F_ξ(x) − (x·∇F_ξ(x))x = 0}, hence semialgebraic (Tarski–Seidenberg), so R^D ∖ Δ is semialgebraic and has finitely many
connected components (Bochnak–Coste–Roy, *Real Algebraic Geometry*, Theorem 2.4.4). By Lemma 3.7(a) below N is
constant on each of them. Only finiteness is used, never the size of the bound. ∎

**Two-point matrices.** For p ≠ ±q choose frames adapted to the great circle through p and q: e_1 at p is the unit
tangent of the minimising geodesic towards q, τ at q is the unit tangent of the same geodesic (forward direction), and
e_2, …, e_m are common to both points (they are orthogonal to the plane of p, q). Let B := M(p)M(q)^T = Cov(U(p), U(q)),
with rows (f(p), ∂_{e_1}f(p), ∂_{e_2}f(p), …) and columns (f(q), ∂_τ f(q), ∂_{e_2}f(q), …).

**Lemma 1.1 (closed form).** With θ = ρ/√n ∈ (0, π), c = cos θ, s = sin θ,
B = [[k, k′, 0], [−k′, −k″, 0], [0, 0, g I_{m−1}]], where
k = c^n, k′ = dk/dρ = −√n c^{n−1}s, k″ = d²k/dρ² = (n−1)c^{n−2}s² − c^n, g = c^{n−1}.
*Proof.* Let γ be the unit-speed great circle with γ(0) = p, γ(ρ) = q and X(r) := f(γ(r)); X is stationary with
covariance k(r − r′). Then E f(p)f(q) = k(ρ), E f(p)X′(ρ) = k′(ρ), E X′(0)f(q) = −k′(ρ), E X′(0)X′(ρ) = −k″(ρ). For
j ≥ 2, with e_j ⊥ span(p, q): ∂_{x_j}∂_{y_j}(x·y/n)^n = (1−1/n)(x·y/n)^{n−2}y_j x_j + (x·y/n)^{n−1}, which equals c^{n−1}
at (p, q); all mixed entries vanish because they carry a factor p_j, q_j or τ_j = 0. ∎ (Checked against direct symbolic
differentiation of (u·v)^n: agreement 5·10^{−51}, `code_blind_A/twopoint_check.py`, Part A.)

The covariance of (U(p), U(q)) is Σ = [[I, B], [B^T, I]], and the conditional covariance of U(q) given U(p) is
S := I − B^T B = S_2 ⊕ (1 − g²) I_{m−1}, S_2 := I_2 − B_2^T B_2, B_2 = [[k, k′], [−k′, −k″]].
A direct computation (aux_checks item 4) gives, with σ := s² and N := n − 1,
tr S_2 = 2 − k² − 2k′² − k″² = 2 − 2c^{2n−2} − (n−1)² c^{2n−4} s⁴ = T_N(σ), T_N(σ) := 2 − 2(1−σ)^N − N²σ²(1−σ)^{N−1},
and 1 − g² = 1 − (1−σ)^N.

**Time-t covariance.** For X, X̃ independent standard Gaussian in R^D and X^t := tX + √(1−t²) X̃, the covariance of
(U_X(p), U_{X^t}(q)) is Σ_t = [[I, tB], [tB^T, I]], with
det Σ_t = det(I − t²B^TB) = det((1−t²)I + t²S) = Π_{i=1}^{m+1} (1 − t² + t² λ_i(S)),
where 0 ≤ λ_1(S) ≤ … ≤ λ_{m+1}(S) ≤ 1 (since 0 ≤ S ≤ I).

---

## 2. Claim K4 (two-point non-degeneracy)

What K1 and K3 need is the following.
- (K4-i) [qualitative, used for H^{D−1}(Δ_sing) = 0 in K3(b)] For n ≥ 3 and q ≠ ±p, Σ is positive definite, i.e. the
  2(m+1)×D matrix [M(p); M(q)] has full rank; equivalently S(ρ) > 0 for 0 < ρ < π√n.
- (K4-ii) [quantitative, used for K1] For n ≥ 3 and 0 < ρ < π√n,
  λ_2(S(ρ)) ≥ c_* · min(ρ, π√n − ρ, 1)², with c_* = 1/20,
  where λ_2 is the second-smallest eigenvalue. This is uniform in n ≥ 3.
- (K4-iii) [time integral, used for K1] For all n ≥ 1, p, q and t ∈ [0, 1): det Σ_t ≥ (1−t²)^{m+1} > 0, and
  ∫_0^1 det(Σ_t)^{−1/2} dt ≤ 2^{m/2+1} (1 + λ_2(S)^{−(m−1)/2}).
- (K4-iv) [N096-type determinant bound; not needed for K1, used only to decide the N096 question in §6] For n ≥ 3:
  λ_1(S(ρ)) ≤ (15/144) ρ⁶ and det S(ρ) ≤ (15/72) ρ^{2m+6} for all ρ; and det S(ρ) ≥ (1/324)(0.17)^{m−1} ρ^{2m+6} for
  0 < ρ ≤ 0.048.

The qualitative statement fails for n ∈ {1, 2} (Lemma 2.1(c)) and at q = ±p; neither matters: K1 is trivial for n ≤ 2
(§4.4), and the antipodal degeneration is handled by Lemma 2.2.

**Lemma 2.1 (rank).** (a) rank M(p) = m+1 for all n ≥ 1. (b) For n ≥ 3 and q ≠ ±p, rank [M(p); M(q)] = 2(m+1).
(c) The rank is < 2(m+1) if n ∈ {1, 2} (any p ≠ ±q) or if q = ±p.
*Proof.* (a) is (G1). (b) Full rank means that ξ ↦ (U_ξ(p), U_ξ(q)) is onto R^{2(m+1)}, i.e. that for every
(a, α, b, β) ∈ R × T_{p̂} × R × T_{q̂} there is an n-homogeneous F with F(p̂) = a, ∇_T F(p̂) = α, F(q̂) = b,
∇_T F(q̂) = β (∇_T = tangential gradient on the unit sphere; the factors √n from the rescaling are harmless). Since
q̂ ≠ ±p̂, the vectors p̂, q̂ are linearly independent; pick linear forms ℓ_0, ℓ_1 with ℓ_0(p̂) = 1, ℓ_0(q̂) = 0,
ℓ_1(p̂) = 0, ℓ_1(q̂) = 1. For a linear form λ(x) = ⟨w, x⟩ put F_λ := ℓ_0^{n−1}λ. Since n − 1 ≥ 2, F_λ vanishes to second
order at q̂: F_λ(q̂) = 0, ∇F_λ(q̂) = 0. At p̂: F_λ(p̂) = λ(p̂) = ⟨w, p̂⟩ and ∇_T F_λ(p̂) = (n−1)⟨w, p̂⟩∇_T ℓ_0 + w_T, where
w_T is the tangential part of w. Choosing ⟨w, p̂⟩ = a and w_T = α − (n−1)a∇_Tℓ_0 realises the data (a, α, 0, 0). The
symmetric construction ℓ_1^{n−1}λ realises (0, 0, b, β). Add the two.
(c) n = 1: D = m+1 < 2(m+1). n = 2: F(x) = x^TQx. If F(p̂) = 0 and ∇_T F(p̂) = 0, then Qp̂ ∥ p̂ and p̂^TQp̂ = 0, so
Qp̂ = 0. Write p̂ = cos θ q̂ + sin θ w with w the unit tangent at q̂ towards p̂ (sin θ ≠ 0). Pairing Qp̂ = 0 with q̂ gives
cos θ · F(q̂) + (sin θ/2) ∂_w F(q̂) = 0, a nontrivial linear relation on the q-data of every F with zero p-data; hence
the rank is < 2(m+1). q = ±p: by (G3), U_ξ(−p) = (−1)^n diag(1, −I_m) U_ξ(p). ∎

**Lemma 2.2 (antipodal symmetry).** S(π√n − ρ) is orthogonally similar to S(ρ). Hence λ_i(S(π√n − ρ)) = λ_i(S(ρ)).
*Proof.* The point −q is at distance π√n − ρ from p, and by (G3) U(−q) = O U(q) with O = (−1)^n diag(1, −I_m),
orthogonal, in the frame e_1, …, e_m of T_q𝕊 = T_{−q}𝕊. So Cov(U(−q) | U(p)) = O S(ρ) O^T. Changing frames at a point
conjugates S by an orthogonal matrix. ∎

**Lemma 2.3 (one-variable inequalities).** For N ≥ 2 and σ ∈ [0, 1]:
(a) T_N(σ) ≥ 0.38 · min(Nσ, 1); (b) 1 − (1−σ)^N ≥ (1 − e^{−1}) min(Nσ, 1) ≥ 0.63 min(Nσ, 1);
(c) T_N(σ) ≤ 2Nσ and 1 − (1−σ)^N ≤ Nσ.
*Proof.* (b) 1 − (1−σ)^N ≥ 1 − e^{−Nσ}, and 1 − e^{−x} ≥ (1 − e^{−1}) min(x, 1) by concavity. (c) T_N ≤ 2(1 − (1−σ)^N)
≤ 2Nσ (Bernoulli). (a) Case Nσ ≤ 1/2: 1 − (1−σ)^N = σ Σ_{j<N}(1−σ)^j ≥ Nσ(1−σ)^{N−1}, so
T_N ≥ (1−σ)^{N−1}(2Nσ − N²σ²) ≥ (3/2)Nσ(1−σ)^{N−1} ≥ (3/2)Nσ(1 − Nσ) ≥ (3/4)Nσ.
Case Nσ > 1/2, N ≥ 3: T_N = 2 − (1−σ)^{N−1}(2(1−σ) + N²σ²) ≥ 2 − e^{−2x/3}(2 + x²) with x := Nσ (using
(N−1)σ ≥ 2x/3). The function h(x) = e^{−2x/3}(2 + x²) has h′(x) = −(2/3)e^{−2x/3}(x−1)(x−2), so on [1/2, ∞) its maximum is
max(h(1/2), h(2)) = max(2.25e^{−1/3}, 6e^{−4/3}) = max(1.6122, 1.5816). Hence T_N ≥ 0.387.
Case Nσ > 1/2, N = 2: T_2(σ) = 2σ(2 − 3σ + 2σ²) ≥ (7/4)σ = (7/8)Nσ. ∎
(Numerically, min T_N(σ)/min(Nσ, 1) decreases from 1.00 (N = 2) to 0.90 (N = 10⁵); `twopoint_B_output.txt`.)

**Proposition 2.4 (K4-ii).** For n ≥ 3 and 0 < ρ < π√n, with d := min(ρ, π√n − ρ):
λ_2(S(ρ)) ≥ min(T_{n−1}(σ)/2, 1 − g²) ≥ 0.19 · min((n−1) sin²(ρ/√n), 1) ≥ (1/20) min(d, 1)².
*Proof.* S = S_2 ⊕ (1−g²)I_{m−1} with m − 1 ≥ 1. Let λ_a ≤ λ_b be the eigenvalues of S_2. The m+1 eigenvalues of S are
λ_a, λ_b and m−1 copies of 1 − g², so λ_2(S) ≥ min(λ_b, 1 − g²) ≥ min(tr S_2/2, 1 − g²). Lemma 2.3(a),(b) with
N = n − 1 ≥ 2 give the middle inequality. Finally sin θ ≥ (2/π) min(θ, π − θ) on [0, π], so
(n−1) sin²(ρ/√n) ≥ ((n−1)/n)(4/π²) d² ≥ (8/(3π²)) d² for n ≥ 3, and 0.19 · min(0.27 d², 1) ≥ 0.0513 min(d, 1)². ∎
Numerically (`twopoint_B_output.txt`): min_ρ λ_2/min(ρ, 1)² ranges from 0.507 (n = 3) to 0.69 (n = 10⁴) for
ρ ≤ π√n/2, so the true constant is about ten times better; constants are not chased.

**Lemma 2.5 (K4-iii, time integral).** Let 0 ≤ λ_1 ≤ λ_2 ≤ … ≤ λ_{m+1} ≤ 1 and P(t) := Π_i (1 − t² + t²λ_i). Then
P(t) ≥ (1−t²)^{m+1}, and ∫_0^1 P(t)^{−1/2} dt ≤ 2^{m/2}(1 + (m/(m−1)) λ_2^{−(m−1)/2}) ≤ 2^{m/2+1}(1 + λ_2^{−(m−1)/2}).
*Proof.* Each factor is ≥ 1 − t². On [0, 1/√2] each factor is ≥ 1/2, contributing at most 2^{(m+1)/2}/√2 = 2^{m/2}. On
[1/√2, 1] substitute s = 1 − t² ∈ [0, 1/2], dt = ds/(2t) ≤ ds/√2; the first factor is ≥ s, the others are
≥ s + t²λ_2 ≥ s + μ with μ := λ_2/2. Thus the contribution is at most
(1/√2) ∫_0^∞ s^{−1/2}(s + μ)^{−m/2} ds ≤ (1/√2)[∫_0^μ s^{−1/2}μ^{−m/2} ds + ∫_μ^∞ s^{−(m+1)/2} ds]
= (1/√2)(2 + 2/(m−1)) μ^{−(m−1)/2} = 2^{m/2} (m/(m−1)) λ_2^{−(m−1)/2}. ∎
The point is that only the second-smallest eigenvalue enters: the smallest one, which degenerates like ρ⁶ (K4-iv), costs
only the integrable factor s^{−1/2}. Numerically the bound is sharp up to a factor in [0.6, 1.3] (`twopoint_CD_output.txt`).

**Proposition 2.6 (K4-iv).** Let n ≥ 3.
(a) λ_1(S(ρ)) ≤ (15/144)ρ⁶, tr S_2 ≤ 2ρ², 1 − g² ≤ ρ², hence det S(ρ) ≤ (15/72) ρ^{2m+6} for all 0 < ρ < π√n.
(b) det S_2(ρ) ≥ ρ⁸/324 and det S(ρ) ≥ (1/324)(0.17)^{m−1} ρ^{2m+6} for 0 < ρ ≤ 0.048.
*Proof.* Let X(r) = f(γ(r)) be the great-circle process; k(r) = cos^n(r/√n) = E cos(Z_n r) with
Z_n := (n − 2 Bin(n, 1/2))/√n (expand ((e^{ir/√n} + e^{−ir/√n})/2)^n). Its spectral moments m_{2j} := E Z_n^{2j} are
m_0 = m_2 = 1, m_4 = 3 − 2/n, m_6 = 15 − 30/n + 16/n², m_8 = 105 − 420/n + 588/n² − 272/n³ (aux_checks item 3); in
particular m_4 ≤ 3, m_6 ≤ 15, m_8 ≤ 105. Also ‖X^{(j)}(a) − X^{(j)}(b)‖²_{L²} = 2E[Z^{2j}(1 − cos Z(a−b))] ≤ m_{2j+2}(a−b)².
(a) S_2 is the conditional covariance of (X(ρ), X′(ρ)) given (X(0), X′(0)) (the orientation of e_1 and τ is the forward
one). For v = (1, −ρ/2): v^TS_2v ≤ Var(X(ρ) − X(0) − (ρ/2)(X′(0) + X′(ρ))). By the Peano form of the trapezoid rule
applied to X′, this variable equals −(1/2)∫_0^ρ r(ρ−r) X‴(r) dr, whose L² norm is ≤ (1/2)(ρ³/6)√m_6. So
λ_1(S) ≤ λ_a ≤ v^TS_2v/|v|² ≤ m_6 ρ⁶/144 ≤ (15/144)ρ⁶. With σ = sin²θ ≤ θ² and N = n−1: Nσ ≤ ρ², and Lemma 2.3(c) gives
tr S_2 ≤ 2ρ² and 1 − g² ≤ ρ². Then det S = λ_a λ_b (1−g²)^{m−1} ≤ λ_a · tr S_2 · (1−g²)^{m−1}.
(b) det S_2 = det G_4 with G_4 := Cov(X(0), X′(0), X(ρ), X′(ρ)) (Schur complement, since the (X(0), X′(0)) block is I_2).
Pass to divided differences: ψ_0 = X(0), ψ_1 = X′(0), ψ_2 = X[0,0,ρ], ψ_3 = X[0,0,ρ,ρ]; the change of variables is
triangular with determinant ρ^{−4}, so det G_4 = ρ⁸ V(ρ)², V(ρ) := Gram volume of ψ_0, …, ψ_3 in L². By the
Hermite–Genocchi formula, ψ_2 = ∫_{Σ_2} X″(τ_2ρ) dτ, ψ_3 = ∫_{Σ_3} X‴((τ_2+τ_3)ρ) dτ (Σ_k the standard simplex, mass
1/k!), so ‖ψ_2(ρ) − X″(0)/2‖ ≤ √m_6 ρ ∫_{Σ_2}τ_2 = ρ√m_6/6 and ‖ψ_3(ρ) − X‴(0)/6‖ ≤ √m_8 ρ ∫_{Σ_3}(τ_2+τ_3) = ρ√m_8/12. With
‖ψ_0‖ = ‖ψ_1‖ = 1, ‖ψ_2‖ ≤ √m_4/2 ≤ √3/2, ‖X‴(0)/6‖ = √m_6/6, writing V = ‖ψ_0∧ψ_1∧ψ_2∧ψ_3‖ and using
multilinearity of the wedge product together with Hadamard's inequality ‖a∧b∧c∧d‖ ≤ ‖a‖‖b‖‖c‖‖d‖,
|V(ρ) − V(0)| ≤ (√105/12)(√3/2)ρ + (√15/6)(√15/6)ρ ≤ 1.157ρ. Also V(0)² = det Cov(X, X′, X″/2, X‴/6)(0) = D_4/144 with
D_4 = (m_4 − 1)(m_6 − m_4²) = 12(1 − 1/n)²(1 − 2/n) ≥ 16/9 (n ≥ 3, increasing in n; aux_checks item 3), so V(0) ≥ 1/9.
For ρ ≤ 0.048, 1.157ρ ≤ 1/18 ≤ V(0)/2, so V(ρ) ≥ 1/18 and det S_2 ≥ ρ⁸/324. Finally 1 − g² ≥ 0.63 · min(Nσ, 1) ≥
0.63 · (8/(3π²)) ρ² ≥ 0.17ρ² (Lemma 2.3(b), as in Proposition 2.4). ∎
Numerically det S/ρ^{2m+6} → 1/12 (m = 2, large n) and λ_1/ρ⁶ → 1/24 (`twopoint_B_output.txt`), consistent with (a), (b).

**Remark 2.7 (θ near π).** At q = −p the pair (U(p), U(−p)) is degenerate by (G3), and λ_2(S(ρ)) → 0 as ρ → π√n; at
the same time |K(p, q)| → 1 there, so the antipodal region is not negligible. Lemma 2.2 transfers every near-diagonal
estimate to it, with ρ replaced by π√n − ρ; this is why min(ρ, π√n − ρ) appears in (K4-ii).

**Verdict on K4: VALID** in the precise form (K4-i)–(K4-iii) (for n ≥ 3; the qualitative statement is false for n ≤ 2,
where it is not needed). Proofs: Lemma 2.1, Proposition 2.4, Lemma 2.5, with (K4-iv) as a complement.

---

## 3. Claim K3 (discriminant, jumps, BV, variance identity)

This follows the N096 scheme (its Lemmas 3.1–3.8 and Theorem 4.1), redone on S^m. The differences are: Morse indices
0, …, m all occur (on S² with harmonics only saddles occur), the Kostlan normalisation A = I (no factor 2 in the area
formula), and the jump analysis in general dimension (Lemma 3.7). n ≥ 3 except in Lemma 3.1.

**Lemma 3.1 (discriminant; all n ≥ 1).** W := {(p, ξ) ∈ 𝕊 × R^D : ξ ∈ L_p} is a smooth vector bundle over 𝕊 of rank
D − m − 1, hence a closed (D−1)-dimensional submanifold of 𝕊 × R^D. Δ = π(W), π(p, ξ) = ξ, is a closed cone. For
ξ ∉ Δ, Z(f_ξ) is a smooth closed hypersurface of 𝕊 with finitely many components.
*Proof.* By (G1), Π_p = I − M(p)^TM(p) is a smooth (in a local frame) family of orthogonal projections of constant rank
D − m − 1 onto L_p, so p ↦ L_p is a smooth subbundle. W is closed because |M(p)ξ| is frame-independent and continuous.
π restricted to the closed set W is a closed map since 𝕊 is compact. If ξ ∉ Δ, 0 is a regular value of f_ξ. ∎

**Lemma 3.2 (area formula).** For every Borel g ≥ 0 on 𝕊 × R^D,
∫_{R^D} Σ_{p ∈ C_0(ξ)} g(p, ξ) dH^{D−1}(ξ) = ∫_𝕊 ∫_{L_p} g(p, ξ) |det ∇²f_ξ(p)| dH^{D−m−1}(ξ) dV(p),
where ∇²f_ξ(p) is the Hessian matrix in an orthonormal frame (its determinant is frame-independent).
*Proof.* On an open U ⊂ 𝕊 with a smooth orthonormal frame e_1, …, e_m, choose a smooth orthonormal frame b_1(p), …,
b_{D−m−1}(p) of L_p (Gram–Schmidt applied to Π_p b_j^0). Then {e_1Y(p), …, e_mY(p), Y(p), b_j(p)} is an orthonormal basis
of R^D by (G1). Let F(p, z) := Σ_j z_j b_j(p) on U × R^{D−m−1}. Differentiating ⟨b_j(p), Y(p)⟩ = 0 and
⟨b_j(p), e_iY(p)⟩ = 0 along v ∈ T_p𝕊 gives, at ξ = F(p, z): ⟨∂_vF, Y(p)⟩ = −∂_v f_ξ(p) = 0 and
⟨∂_vF, e_iY(p)⟩ = −∂_v(e_i f_ξ)(p) = −∇²f_ξ(p)(v, e_i) (the term (∇_v e_i)f_ξ vanishes because ∇f_ξ(p) = 0);
∂_{z_j}F = b_j(p). In these orthonormal bases DF = [[−∇²f_ξ(p), 0], [0, 0], [∗, I]], so the Jacobian is
J_F = √det(DF^T DF) = |det ∇²f_ξ(p)|. The area formula ([Fed69, Theorems 3.2.3 and 3.2.5]; [EG92, §3.3]; hypotheses:
F is smooth, hence locally Lipschitz, from the (D−1)-dimensional manifold U × R^{D−m−1} to R^D, and g ≥ 0 is Borel)
gives ∫_{U × R^{D−m−1}} g(p, F) J_F = ∫_{R^D} Σ_{(p,z) ∈ F^{−1}(ξ)} g(p, ξ) dH^{D−1}(ξ), and F^{−1}(ξ) ↔ C_0(ξ) ∩ U.
Since F(p, ·) is a linear isometry onto L_p, this is the claim over U; sum over a countable Borel partition of 𝕊. ∎

**Corollary 3.3.** (a) H^{D−1}(Δ ∩ B_R) ≤ C_n R^{D−1} for all R > 0; in particular Δ is Lebesgue-null.
(b) Δ_deg := {ξ : some p ∈ C_0(ξ) has det ∇²f_ξ(p) = 0} is closed and H^{D−1}(Δ_deg) = 0.
*Proof.* (a) Take g = 1_{B_R}(ξ): the left side is ≥ H^{D−1}(Δ ∩ B_R), the right side is
≤ Vol(𝕊) ω_{D−m−1} R^{D−m−1} sup_{p, |ξ| ≤ R} |det ∇²f_ξ(p)| ≤ C_n R^{D−1}, the determinant being a form of degree m in ξ.
(b) Δ_deg = π(W ∩ {det ∇²f_ξ(p) = 0}) is closed as in Lemma 3.1. Take g = 1{det ∇²f_ξ(p) = 0}: the right side
vanishes, and the integrand on the left is ≥ 1 on Δ_deg. ∎

**Lemma 3.4 (K3(b), measure part).** Let Δ_reg := {ξ ∈ Δ : C_0(ξ) = {p, −p} for some p with det ∇²f_ξ(p) ≠ 0} and
Δ_sing := Δ ∖ Δ_reg. For n ≥ 3, H^{D−1}(Δ_sing) = 0.
*Proof.* Let ξ ∈ Δ_sing ∖ Δ_deg. Then C_0(ξ) is non-empty, finite (non-degenerate critical points are isolated),
antipodally symmetric (G3), and not a single pair; so it contains p, q with q ≠ ±p, i.e. ξ ∈ π_3(W_2) with
W_2 := {(p, q, ξ) : q ≠ ±p, ξ ∈ L_p ∩ L_q}. By Lemma 2.1(b) (this is where n ≥ 3 enters), L_p ∩ L_q =
ker [M(p); M(q)] has constant dimension D − 2(m+1), so W_2 is a smooth vector bundle over the 2m-manifold
{(p, q) : q ≠ ±p}, of dimension D − 2. A locally Lipschitz image of a σ-compact (D−2)-manifold is H^{D−1}-null
([Fed69, 2.10.11], or directly: H^{D−1}(φ(E)) ≤ Lip(φ)^{D−1} H^{D−1}(E) = 0 on compact pieces E). So
H^{D−1}(Δ_sing) ≤ H^{D−1}(Δ_deg) + H^{D−1}(π_3(W_2)) = 0 by Corollary 3.3(b). ∎

**Lemma 3.5 (K3(b), local structure and indices).** Let ξ_0 ∈ Δ_reg with C_0(ξ_0) = {±p_0}. There are a
neighbourhood 𝒰 of ξ_0 and smooth maps p : 𝒰 → 𝕊, c : 𝒰 → R such that for ξ ∈ 𝒰:
(i) p(ξ) is a non-degenerate critical point of f_ξ and c(ξ) = f_ξ(p(ξ));
(ii) C_0(ξ) = {±p(ξ)} if c(ξ) = 0 and C_0(ξ) = ∅ otherwise; hence Δ ∩ 𝒰 = {c = 0} ⊂ Δ_reg;
(iii) ∇c(ξ) = Y(p(ξ)), a unit vector; so Δ ∩ 𝒰 is a smooth hypersurface with unit normal ν(ξ) := Y(p(ξ));
(iv) 𝒰 can be taken so that 𝒰_± := 𝒰 ∩ {±c > 0} are connected.
In particular Δ_reg is open in Δ (so Δ_sing is closed) and is a smooth hypersurface. Moreover, for every
i ∈ {0, 1, …, m}, the set of ξ ∈ Δ_reg at which f_ξ has Morse index i at p(ξ) has positive H^{D−1}-measure (at −p(ξ)
the index is i for n even and m − i for n odd).
*Proof.* In a chart around p_0, the coordinate gradient G(p, ξ) of f_ξ has ∂_pG(p_0, ξ_0) = coordinate Hessian, which
is non-degenerate since ∇²f_{ξ_0}(p_0) is and p_0 is critical. The implicit function theorem gives V ∋ p_0, 𝒰 ∋ ξ_0
and a smooth p(ξ), the unique critical point of f_ξ in V, non-degenerate after shrinking. Then
∇c(ξ) = Y(p(ξ)) + Dp(ξ)^T ∇f_ξ(p(ξ)) = Y(p(ξ)). By (G3), −p(ξ) is the unique critical point in −V (shrink V so that
V ∩ −V = ∅), with f_ξ(−p(ξ)) = (−1)^n c(ξ). On the compact set 𝕊 ∖ (V ∪ −V), |f_{ξ_0}| + |∇f_{ξ_0}| > 0, so after
shrinking 𝒰 no f_ξ, ξ ∈ 𝒰, has a singular zero there. This gives (i)–(iii). For (iv) straighten c by a local
diffeomorphism Ψ : (−ε, ε) × B → 𝒰 with c(Ψ(κ, w)) = κ (B a ball in R^{D−1}) and take 𝒰 := Ψ((−ε, ε) × B).
Indices: for n ≥ 2 the polynomial F_i(x) = x_0^{n−2}(−x_1² − … − x_i² + x_{i+1}² + … + x_m²) satisfies, in the
coordinates y = (x_1, …, x_m) near e_0 on the unit sphere, F_i = (1 − |y|²)^{(n−2)/2} Q_i(y) = Q_i(y) + O(|y|⁴); so e_0 is
a non-degenerate critical zero of index i. Hence W_i := {(p, ξ) ∈ W : ∇²f_ξ(p) non-degenerate of index i} is a
non-empty open subset of W. Lemma 3.2 with g = 1_{W_i} gives ∫ #{p : (p, ξ) ∈ W_i} dH^{D−1}(ξ) = ∫_{W_i} |det ∇²f| > 0,
so H^{D−1}(π(W_i)) > 0, and H^{D−1}(π(W_i) ∩ Δ_reg) > 0 by Lemma 3.4. The index at −p(ξ) follows from
f_ξ(−x) = (−1)^n f_ξ(x). ∎

**Lemma 3.6 (isotopy, any dimension).** Let M′ be a compact smooth m-manifold, possibly with boundary, I ⊂ R an open
interval, F ∈ C^∞(M′ × I), and assume that for every s ∈ I, 0 is a regular value of F_s and of F_s|_{∂M′}. Fix s_0 ∈ I.
Then there are diffeomorphisms φ_s of M′, continuous in s, with φ_{s_0} = id, φ_s(∂M′) = ∂M′ and φ_s(Z(F_{s_0})) = Z(F_s).
*Proof.* Exactly the proof of N096 Lemma 3.5, which is dimension-free except for the boundary chart: in a boundary
chart (x′, x_m), M′ = {x_m ≥ 0}, regularity of F_{s_1}|_{∂M′} gives ∇_{x′}F ≠ 0 nearby, and one takes
W = −(∂_sF) ∇_{x′}F/|∇_{x′}F|², which is tangent to ∂M′. Interior charts use W = −(∂_sF)∇F_s/|∇F_s|², points off
F^{−1}(0) use W = 0; glue by a partition of unity (both requirements, tangency to ∂M′ and ∂_sF + dF_s(W) = 0 on
F^{−1}(0), are convex), flow, and conclude with the Hadamard-lemma argument of N096. ∎

**Lemma 3.7 (K3(a) and K3(c)).** (a) N is locally constant on R^D ∖ Δ. (b) Let ξ_0 ∈ Δ_reg and 𝒰, c, 𝒰_± as in
Lemma 3.5. Then N ≡ N_± on 𝒰_±, and J(ξ_0) := N_+ − N_− satisfies |J(ξ_0)| ≤ 2. Replacing p(ξ) by −p(ξ) multiplies ν
and J by (−1)^n, so Jν is well defined on Δ_reg.
*Proof.* (a) For a ball B ⊂ R^D ∖ Δ and ξ_0, ξ_1 ∈ B, Lemma 3.6 with M′ = 𝕊 and F(x, s) = f_{ξ_0 + s(ξ_1 − ξ_0)}(x)
shows Z(f_{ξ_0}) ≅ Z(f_{ξ_1}). Constancy on 𝒰_± follows from (a), since 𝒰_± ⊂ R^D ∖ Δ is connected.
(b) Let v_0 := Y(p_0), k_0 := f_{v_0} = K(p_0, ·), f_κ := f_{ξ_0 + κ v_0} = f_{ξ_0} + κ k_0. Since
c(ξ_0 + κv_0) = κ + o(κ), N_± = N(f_{±κ}) for small κ > 0.
*Step 1 (local model).* k_0(±p_0) = (±1)^n, so near ±p_0, Z(f_κ) = {g = −κ} with g := f_{ξ_0}/k_0, and g(−x) = g(x).
At p_0, g has a non-degenerate critical zero, of some index i ∈ {0, …, m}. By the Morse lemma ([Mil63, Lemma 2.2]:
near a non-degenerate critical point p of a smooth function f there are coordinates with
f = f(p) − y_1² − … − y_λ² + y_{λ+1}² + … + y_m², λ the index) there are coordinates x = (x′, x″) ∈ R^i × R^{m−i} near
p_0 with g = −|x′|² + |x″|²; transport them to −p_0 by the antipodal map. Let E_+ := {|x| ≤ δ}, E_− := −E_+, disjoint.
For 0 < |κ| < δ²/2, Q_κ^± := Z(f_κ) ∩ E_± is {|x′|² − |x″|² = κ, |x| ≤ δ}; it meets ∂E_± transversally in
Γ_±(κ) = {|x′|² = (δ²+κ)/2, |x″|² = (δ²−κ)/2} ≅ S^{i−1} × S^{m−i−1} (empty if i ∈ {0, m}). Its shape:
- i = 0 (g = |x|²): a small sphere for κ < 0, empty for κ > 0; i = m: the same with κ ↦ −κ. Γ_± = ∅.
- 2 ≤ i ≤ m−2: Q^± ≅ S^{i−1} × D^{m−i} (κ > 0) or D^i × S^{m−i−1} (κ < 0), connected; Γ_± connected.
- i = 1, m ≥ 3: Γ_± has two components (sign of x_1); for κ > 0, Q^± has two components (x_1 > 0, x_1 < 0), each
  containing one; for κ < 0, Q^± is connected (x″ runs over spheres S^{m−2}). i = m−1, m ≥ 3: the same with κ ↦ −κ.
- i = 1, m = 2: Γ_± has four points (±, ±) (signs of x_1, x_2); for κ > 0 the two branches of the hyperbola pair them
  by the sign of x_1, for κ < 0 by the sign of x_2.
*Step 2 (outside).* Let M′ := 𝕊 ∖ int(E_+ ∪ E_−). There is κ_0 ∈ (0, δ²/2) such that ∇f_κ ≠ 0 on Z(f_κ) ∩ M′ for
|κ| < κ_0 (otherwise a limit point would lie in C_0(ξ_0) ∩ M′ = ∅), and 0 is a regular value of f_κ|_{∂M′} by Step 1.
Lemma 3.6 gives diffeomorphisms φ_κ of M′ with φ_κ(P_0) = P_κ, P_κ := Z(f_κ) ∩ M′. The boundary Γ(κ) := Γ_+(κ) ⊔ Γ_−(κ)
moves by the explicit homeomorphisms ψ_κ(x′, x″) = (a_κx′, b_κx″) of Step 1 (and their antipodal images); the set
⋃_κ {κ} × Γ(κ) is a product (−κ_0, κ_0) × Γ(0) via ψ, so for each x in a component C of Γ(0) the path κ ↦ (κ, φ_κ(x))
stays in (−κ_0, κ_0) × ψ_κ(C). Label the components of Γ(κ) by L := π_0(Γ(0)) via ψ_κ. Then the following do not depend
on κ ∈ (−κ_0, κ_0): the partition π_P of L induced by the components of P_κ (two labels in one block iff the boundary
components lie in one component of P_κ), and the number c_P of components of P_κ disjoint from ∂M′.
*Step 3 (count).* For 0 < |κ| < κ_0 let π_Q(κ) be the partition of L induced by the components of
Q_κ := Q_κ^+ ⊔ Q_κ^−, and c_Q(κ) the number of components of Q_κ disjoint from Γ(κ). Then
N(f_κ) = c_P + c_Q(κ) + |π_P ∨ π_Q(κ)|,
where ∨ is the join of partitions and |·| the number of blocks. Indeed, a component of Z(f_κ) missing Γ(κ) lies in
int M′ or in int(E_+ ∪ E_−) and is a component of P_κ or Q_κ, and conversely (a compact boundaryless (m−1)-submanifold of
the (m−1)-manifold Z(f_κ) is open in it); and for a block β of π_P ∨ π_Q, the union of the components of P_κ and Q_κ
carrying labels in β is connected (chain argument), closed, and its complement in Z(f_κ) is a finite union of closed
sets (P_κ ∩ Q_κ = Γ(κ), and each boundary component carries one label), so it is a component.
Partition lemma: if σ′ is obtained from σ by merging two blocks, then |τ ∨ σ| − |τ ∨ σ′| ∈ {0, 1} for every τ.
Now π_Q = σ^+ ∨ σ^− and c_Q = c^+ + c^−, the contributions of the two balls. Changing the sign of κ in the ball E_+ only
(keeping σ^−, c^− and π_P) changes c^+ + |τ ∨ σ^+|, τ := π_P ∨ σ^−, by at most 1: for i ∈ {0, m} only c^+ changes, by
exactly 1; for 2 ≤ i ≤ m−2 nothing changes; for i ∈ {1, m−1}, m ≥ 3, σ^+ changes by one merge; for i = 1, m = 2, both
pairings are obtained from the one-block partition {L_+} by one split, so |τ ∨ σ_a| − |τ ∨ σ_b| ∈ {−1, 0, 1}. The same for
E_−. Hence |N_+ − N_−| ≤ 2. The sign rule: replacing p by −p multiplies v_0 = Y(p_0) and c by (−1)^n, i.e. swaps 𝒰_+
and 𝒰_− when n is odd. ∎

**Lemma 3.8 (BV; K3(d), first half).** N ∈ BV_loc(R^D), with
∫_{R^D} N div ψ dξ = −∫_{Δ_reg} J ⟨ν, ψ⟩ dH^{D−1} for ψ ∈ C_c^1(R^D; R^D),
so ∇N = Jν H^{D−1}⌊Δ_reg and |∇N|(B_R) ≤ 2H^{D−1}(Δ ∩ B_R) ≤ C_n R^{D−1}. Also sup |N| < ∞ (G6).
*Proof.* If supp ψ ∩ Δ_sing = ∅, use a partition of unity subordinate to boxes 𝒰 around points of Δ_reg (Lemma 3.5)
and to balls in R^D ∖ Δ; in a box, N = N_± on 𝒰_±, and the divergence theorem gives
N_+∫_{𝒰_+} div ψ + N_−∫_{𝒰_−} div ψ = (N_− − N_+)∫_{{c=0}} ⟨ψ, ν⟩ dH^{D−1}. In general, Δ_sing ∩ supp ψ is compact and
H^{D−1}-null, so for every δ > 0 it is covered by finitely many balls B(z_j, r_j) with r_j < δ and Σ r_j^{D−1} < δ. Let
χ_δ = 1 − Π_j(1 − χ_j) with χ_j ∈ C_c^∞(B(z_j, 2r_j)), χ_j = 1 on B(z_j, r_j), |∇χ_j| ≤ 2/r_j. Apply the first case to
(1 − χ_δ)ψ. Then |∫ N div(χ_δψ)| ≤ sup|N| Σ_j (‖div ψ‖_∞ + 2‖ψ‖_∞/r_j)|B(z_j, 2r_j)| ≤ C Σ_j r_j^{D−1} → 0, and
∫_{Δ_reg} J⟨ν, χ_δψ⟩ → 0 by dominated convergence (χ_δ → 0 off Δ_sing, |J| ≤ 2, H^{D−1}(Δ ∩ supp ψ) < ∞). ∎

**Theorem 3.9 (variance identity; K3(d)).** Let X, X̃ be independent standard Gaussian vectors in R^D,
X^t := tX + √(1−t²)X̃, γ_t the density of (X, X^t) on R^D × R^D (0 ≤ t < 1), and Φ(t) := E[N(X)N(X^t)]. Then
Φ ∈ C([0,1]) ∩ C^1((0,1)), Φ′ ≥ 0 on (0,1), Var N = ∫_0^1 Φ′(t) dt, and for 0 < t < 1
Φ′(t) = ∬_{Δ_reg × Δ_reg} J(ξ)J(η) K(p(ξ), p(η)) γ_t(ξ, η) dH^{D−1}(ξ) dH^{D−1}(η),
using ⟨ν(ξ), ν(η)⟩ = ⟨Y(p(ξ)), Y(p(η))⟩ = K(p(ξ), p(η)).
*Proof.* The integrand is well defined by the sign rule. Continuity on [0,1]: N is bounded, X ∉ Δ a.s.
(Corollary 3.3(a)), N is locally constant off Δ, X^t → X; dominated convergence. Per coordinate, the density
g_t(a, b) = (2π√(1−t²))^{−1} exp(−(a² − 2tab + b²)/(2(1−t²))) satisfies ∂_t g_t = ∂_a∂_b g_t (aux_checks item 1), hence
∂_tγ_t = Σ_i ∂_{ξ_i}∂_{η_i} γ_t. Differentiating under the integral (N bounded, Gaussian bounds locally uniform in
t ∈ (0,1)) gives Φ′(t) = Σ_i ∬ N(ξ)N(η) ∂_{ξ_i}∂_{η_i}γ_t. For fixed η, ξ ↦ ∂_{η_i}γ_t(ξ, η) is smooth with Gaussian
decay, so Lemma 3.8 extends to it by a cutoff (using sup|N| < ∞ and |∇N|(B_R) ≤ CR^{D−1}): ∫ N(ξ)∂_{ξ_i}h(ξ) dξ =
−∫_{Δ_reg} Jν_i h dH^{D−1}. Fubini (justified by the polynomial growth of H^{D−1}(Δ ∩ B_R) against Gaussian decay) and
a second application in η give the formula. Mehler: for Hermite polynomials, E[H_α(X)H_β(X^t)] = δ_{αβ} α! t^{|α|};
since (F, G) ↦ E[F(X)G(X^t)] is bounded on L²(γ_D) (Cauchy–Schwarz, X^t ~ X), Φ(t) = Σ_k t^k ‖Π_kN‖² with Π_k the
projection on the k-th Wiener chaos (cf. [Jan97]); so Φ′ ≥ 0. By monotone convergence,
∫_0^1 Φ′ = Φ(1) − Φ(0) = E N² − (E N)². ∎

**Verdict on K3: VALID** in all four parts, for every m ≥ 2 and n ≥ 3: (a) Lemma 3.7(a); (b) Lemmas 3.4–3.5 (all
indices 0, …, m occur with positive measure); (c) Lemma 3.7(b); (d) Lemma 3.8 and Theorem 3.9. The only place where n ≥ 3
is used is Lemma 3.4 (via Lemma 2.1(b)). For n ∈ {1, 2} the measure statement in (b) is not needed (K1 is trivial there).

---

## 4. Claim K1 (Var N ≤ C_m n^{m/2})

**Proposition 4.1 (Kac–Rice bound for Φ′).** For n ≥ 3 and 0 < t < 1,
Φ′(t) ≤ ∬_{𝕊×𝕊} |K(p, q)| p_t(p, q) dV(p) dV(q), where
p_t(p, q) := (2π)^{−(m+1)} det Σ_t(p, q)^{−1/2} · E[ |det ∇²f_X(p)| |det ∇²f_{X^t}(q)| | U_X(p) = 0, U_{X^t}(q) = 0 ].
*Proof.* By Theorem 3.9 and |J| ≤ 2, Φ′(t) ≤ 4∬_{Δ_reg²} |K(p(ξ), p(η))| γ_t. On Δ_reg², by (G3),
Σ_{p ∈ C_0(ξ)} Σ_{q ∈ C_0(η)} |K(p, q)| = 4|K(p(ξ), p(η))|; and Δ_sing is null (Lemma 3.4). Hence
Φ′(t) ≤ ∬_{Δ×Δ} Σ_p Σ_q |K(p, q)| γ_t(ξ, η) dH^{D−1} dH^{D−1}. Lemma 3.2 in each variable (Tonelli) turns this into
∬_{𝕊²} |K(p, q)| [∫_{L_p × L_q} |det ∇²f_ξ(p)| |det ∇²f_η(q)| γ_t(ξ, η) dH^{2(D−m−1)}] dV dV. Disintegration (N096
Lemma 5.1; proof: the coarea formula for the linear map T): for a non-degenerate Gaussian vector W in R^{2D} with
density γ_t and the linear surjection T(ξ, η) = (M(p)ξ, M(q)η), ∫_{ker T} φ γ_t dH = √det(TT^*) p_{TW}(0)
E[φ(W) | TW = 0]. Here TT^* = I_{2(m+1)} by (G1), and TW = (U_X(p), U_{X^t}(q)) has covariance Σ_t, which is
non-degenerate for t < 1 by (K4-iii). ∎

**Lemma 4.2 (Hessian factor).** The conditional expectation in p_t is ≤ C_H = (2m−1)!!(3m²)^m for all n, p, q and
t ∈ [0, 1).
*Proof.* Cauchy–Schwarz and |det H| ≤ ‖H‖_F^m reduce it to E[‖H‖_F^{2m} | U_X(p) = 0, U_{X^t}(q) = 0] for H the Hessian
of f_X at p (or of f_{X^t} at q; X^t is standard Gaussian too). The conditional law of H is centred Gaussian with
covariance ≤ the unconditional one (Schur complement). If Γ′ ≤ Γ, write G = G′ + G″ with G′ ~ N(0, Γ′), G″ ~ N(0, Γ − Γ′)
independent; Jensen gives E|G|^{2m} ≥ E|G′|^{2m}. Conclude with (G2). ∎

**Theorem 4.3 (K1 for n ≥ 3).** For every m ≥ 2 there is C_m < ∞ with Var N(f_n) ≤ C_m n^{m/2} for all n ≥ 3.
*Proof.* By Theorem 3.9, Proposition 4.1, Lemma 4.2, Tonelli and Lemma 2.5,
Var N = ∫_0^1 Φ′ ≤ (2π)^{−(m+1)} C_H ∬ |K(p, q)| ∫_0^1 det Σ_t^{−1/2} dt dV dV
≤ (2π)^{−(m+1)} C_H 2^{m/2+1} ∬ |K(p, q)| (1 + λ_2(S(d(p, q)))^{−(m−1)/2}) dV(p) dV(q).
By Proposition 2.4, with d̃ := min(ρ, π√n − ρ), 1 + λ_2^{−(m−1)/2} ≤ 1 + c_*^{−(m−1)/2} min(d̃, 1)^{−(m−1)}. By
invariance, ∬ F(d(p, q)) dV dV = |S^m| n^{m/2} · |S^{m−1}| ∫_0^{π√n} F(ρ) (√n sin(ρ/√n))^{m−1} dρ. Both
F(ρ) = |cos(ρ/√n)|^n (1 + c_*^{−(m−1)/2} min(d̃, 1)^{−(m−1)}) and the weight are symmetric under ρ ↦ π√n − ρ, so the
ρ-integral is twice the integral over [0, π√n/2]. There |cos θ|^n ≤ e^{−nθ²/2} = e^{−ρ²/2} (log cos θ ≤ −θ²/2 on
[0, π/2)), the weight is ≤ ρ^{m−1}, and ρ^{m−1} min(ρ, 1)^{−(m−1)} = max(ρ, 1)^{m−1}. Hence
Var N ≤ (2π)^{−(m+1)} C_H 2^{m/2+1} |S^m| |S^{m−1}| I_m · n^{m/2},
I_m := 2∫_0^∞ e^{−ρ²/2} (ρ^{m−1} + c_*^{−(m−1)/2} max(ρ, 1)^{m−1}) dρ < ∞. ∎

The near-diagonal region contributes ∫_0 ρ^{m−1} · ρ^{−(m−1)} dρ < ∞ in every dimension; the antipodal region is the
mirror image (Lemma 2.2, Remark 2.7). No compactness argument is needed in the middle range: Proposition 2.4 is explicit
for all ρ.

**4.4 Small n.** n = 1: Z(f_1) ∩ S^m is a great (m−1)-sphere a.s., connected, so N ≡ 1. n = 2: f = x^TQx with Q a.s.
non-singular of signature (a, b), a + b = m + 1 ≥ 3; Z ∩ S^m is empty if ab = 0, and otherwise homeomorphic to
S^{a−1} × S^{b−1} via (y, z) ↦ (y/‖y‖_Q, z/‖z‖_Q) in eigencoordinates, so N ∈ {0, 1, 2} (a = b = 1 is impossible).
Thus Var N ≤ 1 for n ≤ 2.

**Verdict on K1: VALID.** Var N(f_n) ≤ max(C_m, 1) n^{m/2} for all n ≥ 1 and every m ≥ 2 (Theorem 4.3 and 4.4).
Constants are explicit but not optimised.

---

## 5. Claim K2 (nodal domains = N + 1)

**Proposition 5.1.** For ξ ∉ Δ (hence almost surely), the number of components of S^m ∖ Z(f_ξ) equals N(f_ξ) + 1.
Hence Var(#nodal domains) = Var N, and K1 holds for nodal domains with the same constant.
*Proof.* Z := Z(f_ξ) ⊂ S^m is a smooth closed hypersurface with components Z_1, …, Z_N (Lemma 3.1). If N = 0, S^m ∖ Z = S^m
is connected. If N ≥ 1, apply Alexander duality [Hatcher, *Algebraic Topology*, Theorem 3.44]: "If K is a compact,
locally contractible, nonempty, proper subspace of S^n, then H̃_i(S^n − K; Z) ≈ H̃^{n−i−1}(K; Z) for all i."
Hypotheses: K = Z is compact, a manifold (so locally contractible), non-empty, and proper (ξ ≠ 0, so f_ξ ≢ 0). With
n = m and i = 0: H̃_0(S^m ∖ Z) ≅ H̃^{m−1}(Z) = H^{m−1}(Z) (since m − 1 ≥ 1) = ⊕_j H^{m−1}(Z_j). Each Z_j is a closed
connected (m−1)-manifold, orientable because ∇f_ξ is a nowhere-vanishing normal field to Z_j in the oriented S^m; so
H^{m−1}(Z_j; Z) ≅ Z (Poincaré duality [Hatcher, Theorem 3.30] gives H^{m−1}(Z_j) ≅ H_0(Z_j) ≅ Z). So H̃_0(S^m ∖ Z) ≅ Z^N,
i.e. S^m ∖ Z has N + 1 path components, which are its components because it is an open subset of a manifold. ∎

**Verdict on K2: VALID.**

---

## 6. The N096 near-diagonal argument in dimension m

The N096 near-diagonal step (its Lemma 5.4 and Corollary 6.5) bounds the time integral by Minkowski's determinant
inequality, det((1−t²)I + t²S) ≥ ((1−t²) + t²β)^{m+1} with β := (det S)^{1/(m+1)}, and then uses det S ≥ c ρ^{2m+6}
(ρ^{10} for m = 2). Put Mink(β) := ∫_0^1 ((1−t²) + t²β)^{−(m+1)/2} dt.

**Proposition 6.1.** (a) m = 2: the argument works near the diagonal for Kostlan: by Proposition 2.6(b),
det S ≥ c ρ^{10} for ρ ≤ 0.048 uniformly in n ≥ 3, so Mink ≤ C ρ^{−5/3} and the near-diagonal integrand
ρ^{m−1} · Mink ≲ ρ^{−2/3} is integrable.
(b) m ≥ 3: for every n ≥ 3 the Minkowski majorant is not integrable near the diagonal:
Mink(β(ρ)) ≥ c_m ρ^{−(m−1)(m+3)/(m+1)} for 0 < ρ ≤ ρ_m, and ∫_𝕊 |K(p, q)| Mink(β(d(p, q))) dV(q) = +∞.
*Proof.* (a) Lemma 2.5 with all eigenvalues equal to β gives Mink(β) ≤ C_m(1 + β^{−(m−1)/2}), and
β^{−1/2} ≤ C ρ^{−10/6} for m = 2. (b) On [1/√2, 1] put s = 1 − t², so 1 − t² + t²β ≤ s + β and dt ≥ ds/2:
Mink(β) ≥ (1/2)∫_0^{1/2} (s + β)^{−(m+1)/2} ds ≥ (1/(m−1))(β^{−(m−1)/2} − 2^{(m−1)/2}). Proposition 2.6(a) gives
β ≤ ((15/72) ρ^{2m+6})^{1/(m+1)}, whence the lower bound for small ρ. For ρ ≤ 1, |K| = cos^n(ρ/√n) ≥ 1 − ρ²/2 ≥ 1/2 and
the volume weight is ≥ (2ρ/π)^{m−1}, so the integral is ≥ c ∫_0^{ρ_m} ρ^{m−1} ρ^{−(m−1)(m+3)/(m+1)} dρ, whose exponent
is −2(m−1)/(m+1) ≤ −1 exactly when m ≥ 3 (logarithmic divergence for m = 3, power divergence for m ≥ 4). ∎

The loss comes from replacing the m+1 eigenvalues of S by their geometric mean: λ_1 ≍ ρ⁶ while λ_2, …, λ_{m+1} ≍ ρ²
(numerically λ_1/ρ⁶ → 1/24 and λ_2/ρ² → 1), so β ≍ ρ^{(2m+6)/(m+1)} ≪ ρ². The true time integral behaves like
λ_2^{−(m−1)/2} ≍ ρ^{−(m−1)}, exactly cancelled by the volume factor ρ^{m−1}.

Numerical confirmation (`twopoint_CD_output.txt`, n = 100): ρ^{m−1}∫_0^1 det Σ_t^{−1/2} dt tends to 1.32, 0.79, 0.61
(m = 2, 3, 4) as ρ → 0, while the Minkowski majorant times ρ^{m−1} grows like ρ^{−2/3}, ρ^{−1}, ρ^{−6/5}. The truncated
near-diagonal integrals ∫_ε^{0.5} (true vs Minkowski) are, for ε = 10^{−2}, 10^{−3}, 10^{−4}:
m = 2: 0.660, 0.671, 0.672 vs 2.68, 3.21, 3.45; m = 3: 0.445, 0.451, 0.451 vs 3.81, 5.98, 8.16 (≈ +2.2 per decade,
logarithmic); m = 4: 0.347, 0.352, 0.352 vs 5.03, 10.30, 18.66 (power growth).

**Verdict on the N096 question.** The N096 near-diagonal integrability argument works for m = 2 only. It fails for
every m ≥ 3 and every n (Proposition 6.1(b)), so it cannot give K1 there. Replacement: Lemma 2.5 (only λ_2 matters)
together with Proposition 2.4 (λ_2 ≥ c min(ρ, π√n − ρ, 1)², explicit and uniform in n), which works in every dimension
and also covers the middle and antipodal ranges without compactness.

---

## 7. Numerics (evidence only; no proof uses them)

All code is in `code_blind_A/`; jobs ran with `nice -n 10`, one thread each, at most two at a time.

**7.1 Two-point checks** (`twopoint_check.py`; outputs `twopoint_A_output.txt`, `twopoint_B_output.txt`,
`twopoint_CD_output.txt`). Closed form of B (Lemma 1.1) against symbolic differentiation of (u·v)^n: agreement
5·10^{−51}. Scans over n ∈ {3, …, 10⁴} and ρ: λ_2/min(ρ,1)² ≥ 0.507 (Proposition 2.4 proves ≥ 0.05);
det S/ρ^{2m+6} → 1/12 for m = 2 (0.0082 at n = 3); λ_1/ρ⁶ → 1/24. Time integrals and the Minkowski majorant: §6.

**7.2 Auxiliary symbolic checks** (`aux_checks.py`, output `aux_checks_output.txt`): the heat equation for the
bivariate normal density; the Kostlan Hessian covariances used in (G2); the spectral moments m_4, m_6, m_8 and
D_4 = 12(1 − 1/n)²(1 − 2/n) used in Proposition 2.6; the closed form of tr S_2. All pass.

**7.3 Monte Carlo on S²** (`mc_kostlan_s2.py`, drivers `run_mc.sh`, `run_mc2.sh`, logs `mc_run_a.log`, `mc_run_b.log`,
`mc_run2_a.log`, `mc_run2_b.log`). Exact Legendre expansion of the Kostlan kernel, (u·v)^n = Σ_l c_l P_l(u·v), truncated
at l ≤ 8√n + 10 (discarded variance ≤ 10^{−15}); synthesis on a latitude–longitude grid with about 10 points per
correlation length 1/√n (`res` 30), checked against the exact kernel (error ≤ 1.2·10^{−13}); N = (number of nodal
domains) − 1 by K2, domains counted with 8/4 connectivity and the seam and pole identifications.

| n | samples | E N | E N / n | Var N / n (± s.e.) |
|---|---|---|---|---|
| 16 | 4000 | 5.45 | 0.341 | 0.360 ± 0.009 |
| 25 | 20000 | 6.84 | 0.274 | 0.363 ± 0.004 |
| 36 | 4000 | 9.89 | 0.275 | 0.355 ± 0.008 |
| 50 | 15000 | 13.01 | 0.260 | 0.382 ± 0.005 |
| 64 | 3000 | 16.03 | 0.251 | 0.364 ± 0.010 |
| 100 | 10000 | 24.00 | 0.240 | 0.390 ± 0.006 |
| 196 / 200 | 2000 / 6000 | 44.6 / 45.9 | 0.228 / 0.230 | 0.398 ± 0.012 / 0.390 ± 0.007 |
| 400 | 5000 | 89.33 | 0.223 | 0.378 ± 0.008 |
| 800 | 3000 | 176.1 | 0.220 | 0.397 ± 0.010 |
| 1600 | 1500 | 350.2 | 0.219 | 0.383 ± 0.014 |

Resolution check at n = 400 (grid parameter 20 / 30 / 50): E N = 89.29 / 89.33 / 89.27 and
Var N/n = 0.368 ± 0.010 / 0.378 ± 0.008 / 0.383 ± 0.010. Conclusion: Var N/n stays in [0.35, 0.40] while n grows by a
factor 100. This agrees with K1 for m = 2 and suggests Var N ≍ n there (the lower bound is not part of K1–K4).

**7.4 Monte Carlo on S³** (`mc_kostlan_s3.py`, driver `run_mc3.sh`, logs `mc_s3_run_a.log`, `mc_s3_run_b.log`,
self-test `mc_s3_selftest_output.txt`). Hopf coordinates z = x_1 + i x_2 = sin η e^{iφ_1}, w = x_3 + i x_4 = cos η e^{iφ_2}.
The Bombieri–Weyl inner product is unitarily invariant, so f_n has the exact expansion
Σ_{a+b+c+d=n} 2^{−n/2}(n!/(a!b!c!d!))^{1/2} ζ_{abcd} z^a z̄^b w^c w̄^d with standard complex Gaussians, ζ_{badc} = ζ̄_{abcd}
(real when a = b, c = d). Since z^a z̄^b w^c w̄^d = sin^{a+b}η cos^{c+d}η e^{i((a−b)φ_1+(c−d)φ_2)}, each η-slice is a
trigonometric polynomial, synthesised by FFT. Frequencies are truncated at |a − b|, |c − d| ≤ min(n, ⌈8√n⌉ + 10)
(discarded variance ≤ 1.5·10^{−13}). The grid spacing is at most π/res in the metric of 𝕊 = S³(√n), where the correlation
length is 1. Domains are components of {f > 0} with 26-connectivity and of {f < 0} with 6-connectivity, a dual pair,
with the periodic and degenerate-circle identifications; N = (number of domains) − 1 by K2. Checks: kernel and FFT
synthesis exact to 2·10^{−15}; counter correct on test shapes (great sphere 1, Clifford torus 1, two caps 2, three
caps 3) and on n = 1 (N ≡ 1) and n = 2 (N ∈ {1, 2}).

| n | samples | E N | (E N − 1)/n^{3/2} | Var N / n^{3/2} (± s.e.) |
|---|---|---|---|---|
| 16 | 4000 | 1.43 | 0.0067 | 0.0144 ± 0.0007 |
| 36 | 3000 | 2.34 | 0.0062 | 0.0132 ± 0.0004 |
| 64 | 2000 | 4.20 | 0.0063 | 0.0137 ± 0.0005 |
| 100 | 1500 | 7.18 | 0.0062 | 0.0137 ± 0.0006 |
| 196 | 800 | 18.22 | 0.0065 | 0.0143 ± 0.0008 |
| 400 | 200 | 51.26 | 0.0064 | 0.0148 ± 0.0014 |

All rows use res 10. Resolution check at n = 64 (res 10 / 14 / 20): E N = 4.20 / 3.95 / 3.82 and
Var N/n^{3/2} = 0.0137 ± 0.0005 / 0.0113 ± 0.0006 / 0.0128 ± 0.0009. So res 10 overestimates both by roughly 10–20%;
the bias should not depend on n, since the grid is fixed in units of the correlation length. Typically the zero set has one
giant component plus small bubbles, as expected in dimension 3. Conclusion: at fixed resolution Var N/n^{3/2} stays in
[0.013, 0.015] while n^{3/2} grows by a factor 125. This agrees with K1 for m = 3 (constants not chased).

---

## 8. Literature check

**Question of the brief: is a variance bound of order n^{m/2}, or any bound better than trivial, for Kostlan component
counts already in print?** I found none. (Benchmarks: (E N)² ≍ n^m; and Var N ≤ (sup N)², which is polynomial in n by
Milnor's bound, (G6). Anything o(n^m) would already be nontrivial.)
What is in print about Kostlan component counts:

- Nazarov–Sodin, J. Math. Phys. Anal. Geom. 12 (2016) 205–278 (arXiv:1507.02017), the source of N094: law of large
  numbers in mean, E N = (n_∞ + o(1))L^m with L = √n; the variance is stated to be open (§1.5.2).
- Beliaev–Muirhead–Rivera, Ann. Probab. 48 (2020) (arXiv:1811.08169), the only second-order-type results specific to
  Kostlan that I found. Corollary 2.16 (Strong mixing for the Kostlan ensemble): "For each pair of disjoint stratified
  sets B1, B2 ⊂ S^d that are contained in an open hemisphere, there exist c1, c2 > 0 such that, for each n ≥ 1,
  α_{n;top}(B1, B2) ≤ c1 e^{−c2 n}." Corollary 2.18 (Lower concentration for topological counts of the Kostlan ensemble):
  for a super-additive topological count with a law of large numbers, "for every stratified set B ⊂ S^d and every
  ε > 0, there exist c1, c2 > 0 such that, for every n ≥ 1, P[N_n(B)/(n^{d/2} Vol(B)) ≤ c_N − ε] ≤ c1 e^{−c2 n^{d/(d+2)}}",
  applying in particular to the number of components of {f_n = 0}. Neither bounds Var N: the first is a mixing bound
  between fixed separated sets inside a hemisphere, the second is a one-sided (lower-tail) bound. Their Corollary 2.19
  (decorrelation Cov(N_1(B_1), N_2(B_2)) ≤ 8c^{2/(2+δ)} α_top^{δ/(2+δ)}) is stated for affine sets in R^d and needs
  2+δ moments.
- Diatta–Lerario, "Low degree approximation of random polynomials" (arXiv:1812.10137), Theorem 8: for
  M_{α,d} = {p : b(Z(p)) ≥ α d^n} (sphere S^n, degree d), P(M_{α,d}) ≤ γ1(α) e^{−γ2(α) d}. This is an upper tail at the
  scale d^n of the deterministic maximum, far above the typical scale d^{n/2}; it gives nothing better than trivial for
  the variance.
- Gayet–Welschinger, "Exponential rarefaction of real curves with many components", Publ. Math. IHÉS 113 (2011),
  69–96: concerns curves with nearly maximal numbers of components only.
- Nazarov–Sodin, J. Math. Phys. 61 (2020) 123302 (arXiv:2006.07730): Var N(f_L) ≥ L^σ for "regular" isotropic ensembles
  on S²(L), where regular means (1) C^{3+} smoothness uniform in L and (2) |K_L(x,y)| ≲ (1 + d_L(x,y))^{−γ} for all
  0 ≤ d ≤ πL. Kostlan on S²(√n) violates (2) near antipodal pairs (|K| = 1 at d = π√n), as spherical harmonics do;
  the paper treats harmonics by an RP² modification in its last section but does not state the Kostlan case. A lower
  bound only.
- Expectations only: Gayet–Welschinger (arXiv:1107.2288, J. Eur. Math. Soc. 18 (2016); E b_i = O(d^{n/2})); Lerario–Lundberg,
  "Statistics on Hilbert's sixteenth problem" (IMRN 2015, arXiv:1212.3823); Fyodorov–Lerario–Lundberg (J. Geom. Phys. 95
  (2015), arXiv:1404.5349); Wigman (Anal. PDE 14 (2021) 1797–1816, arXiv:1903.00538); Kişisel–Bayraktar
  (arXiv:2604.18350, large components and nests of Kostlan curves).
- Muirhead–Wigman (arXiv:2406.09659): the giant component of excursion sets of Kostlan's ensemble and other spherical
  ensembles (existence, uniqueness, volume concentration), not component counts at the nodal level.
- Euclidean (stationary) results, which apply to the Bargmann–Fock field, the local limit of Kostlan, but not to Kostlan
  on S^m: Beliaev–McAuley–Muirhead, Ann. Probab. (2024) (arXiv:2205.09085; CLT, Var ≍ R^d), Ann. IHP Probab. Stat. 61
  (2025) 713–745 (arXiv:2303.07823; Var/R^d → σ²), and arXiv:1908.10708 (planar fluctuations);
  McAuley, arXiv:2601.04002 (2026), which explicitly leaves manifolds as a possible route ("the covariance formula in
  [bmr20] was actually proven on general manifolds, which may offer a route ..."); Cheng–Liu–Shao–Xu, arXiv:2610.37240
  (unbounded excursion component).
- Local (additive) functionals of Kostlan, not component counts: Letendre (arXiv:1608.05658) and Letendre–Puchol
  (arXiv:1707.09771) (variance of the volume of the zero set); Armentano–Azaïs–Dalmao–León (arXiv:1801.06331,
  arXiv:1808.02967), Ancona–Letendre (arXiv:1911.12182), Ancona–Gass–Letendre–Stecconi (arXiv:2501.10226), Subag
  (arXiv:2303.11924).

Searches (arXiv API, Dec. 20–21, 2026): `Kostlan AND variance` (7 hits), `Kostlan AND components` (10),
`nodal domains AND (Kostlan OR homogeneous polynomials) AND (variance OR fluctuations OR concentration)` (0),
`"real algebraic" AND components AND variance` (0), `"Bargmann-Fock" AND components AND (variance OR fluctuations)` (2),
`nodal AND components AND variance AND sphere` (3), `Kostlan AND "central limit"` (6), plus reading the papers above.
This agrees with the N094 sheet ("Nothing was found for Kostlan's ensemble on S^m").

**External results used in the proofs, with hypotheses.**
- Area formula, [Fed69] Theorems 3.2.3 and 3.2.5 (Lipschitz f : R^k → R^N, k ≤ N, g ≥ 0 measurable) — applied on
  coordinate patches of the (D−1)-manifold U × R^{D−m−1} with the smooth map F (Lemma 3.2), and Lipschitz images of
  (D−2)-dimensional sets being H^{D−1}-null, [Fed69] 2.10.11 (Lemma 3.4).
- Morse lemma, [Mil63] Lemma 2.2 (smooth function, non-degenerate critical point) — Lemma 3.7.
- Alexander duality, Hatcher, *Algebraic Topology*, Theorem 3.44 (compact, locally contractible, non-empty, proper
  K ⊂ S^n), and Poincaré duality, Theorem 3.30 (closed orientable manifolds) — Proposition 5.1.
- Milnor, Proc. AMS 15 (1964), Theorem 2, or semialgebraic finiteness (Tarski–Seidenberg; Bochnak–Coste–Roy,
  Theorem 2.4.4) — only finiteness of sup N at fixed n, (G6).
- Hermite–Genocchi formula for divided differences (f ∈ C^k; applied pathwise to the real-analytic X) and the Peano
  kernel of the trapezoid rule — Proposition 2.6 (only for K4-iv and §6).
- Divergence theorem on Lipschitz boxes, implicit function theorem, Mehler's formula (derived from
  E[H_α(X)H_β(X^t)] = δ_{αβ} α! t^{|α|}, which follows from the generating function) — Lemma 3.8, Theorem 3.9.

---

## 9. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| K1: Var N(f_n) ≤ C_m n^{m/2}, all n ≥ 1, every m ≥ 2 | **VALID** | Theorem 4.3, §4.4 |
| K2: #nodal domains = N + 1 a.s.; K1 for nodal domains | **VALID** | Proposition 5.1 |
| K3(a)–(d) (n ≥ 3, every m ≥ 2) | **VALID** (all parts) | Lemmas 3.4–3.8, Theorem 3.9 |
| K4: two-point non-degeneracy, uniform near-diagonal form | **VALID** for n ≥ 3, in the form (K4-i)–(K4-iii) | Lemma 2.1, Proposition 2.4, Lemma 2.5 |

- K4 is false as stated for n ∈ {1, 2} (Lemma 2.1(c)) and degenerates at q = −p; neither case is needed.
- N096 near-diagonal argument: works for m = 2 only; fails for every m ≥ 3 (Proposition 6.1). Replacement: Lemma 2.5
  with Proposition 2.4.
- Literature: no variance bound of order n^{m/2}, and no upper bound better than trivial, for Kostlan component counts
  was found in print (§8).

References used: [Fed69] H. Federer, *Geometric Measure Theory*, 1969; [EG92] L. C. Evans, R. F. Gariepy, *Measure
Theory and Fine Properties of Functions*, 1992; [Mil63] J. Milnor, *Morse Theory*, 1963; [Jan97] S. Janson, *Gaussian
Hilbert Spaces*, 1997; A. Hatcher, *Algebraic Topology*, 2002; J. Bochnak, M. Coste, M.-F. Roy, *Real Algebraic
Geometry*, 1998; the N096 paper `paper/nodal-variance/main.tex`; the papers listed in §8.
