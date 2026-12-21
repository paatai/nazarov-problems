# Blind reconstruction B — target kostlan-lower-tail (N095(b)), claim K5

Curated by Paata Ivanisvili

Role: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusion of K5, from `blind_statements_B.md`).
Sources read: `targets/ROLES.md`, `targets/kostlan-lower-tail/blind_statements_B.md`, the N095 sheet
`problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` (items (1), (2), (8)), published literature.
No other file of `targets/kostlan-lower-tail/` was opened (in particular not `constructor_A.md`, the hostile audits,
`blind_reconstruction_A.md` or `AUDIT.md`).

**K5: VALID**

(Independent reconstruction at level 1 succeeded: a complete proof is written below. Comparison with the written proof was not
performed, because the independence rules of this task forbid opening it; see §13.)

## Summary

For odd n the field is odd, f_n(−x) = −f_n(x), so the cheapest "few components" event is that f_n looks like a smoothed
sign of a linear form: f_n has the sign of x_0 outside a band of width n^{−1/2} around the equator {x_0 = 0} and is strictly
monotone along meridians inside the band. Then Z(f_n) is a graph over the equator, homeomorphic to S^{m−1}, so N(f_n) = 1 for
m ≥ 2 and N(f_n) = 2 for m = 1. The probability of this event is bounded below by

- a **Cameron–Martin shift** by λ·h̃_n with h̃_n = H_n/μ_n, where H_n(x) = ∫ sgn(y_0)(x·y)^n dσ(y) and μ_n = E|Y_0|^n ≍ n^{−m/2}.
  On S^m, h̃_n(x) = G_n(x_0) with G_n(t) = E[Ψ(tR/√(1−t²))], R ~ χ_{n+1}, Ψ = 2Φ − 1: a sigmoid of height 1 with
  transition width n^{−1/2}. Its squared RKHS (Bombieri–Weyl) norm is at most 1/μ_n = O(n^{m/2}), so the cost is e^{−O(n^{m/2})};
- a **small-ball factor** P{sup|f_n| ≤ 1, sup|∇_T f_n| ≤ √n} ≥ e^{−O(n^{m/2})}, from the Gaussian correlation inequality
  (Royen) applied to O(n^{m/2}) caps of radius ≍ n^{−1/2}, together with a cap bound that is uniform in n.

A linear shift λx_0 does not work: it costs λ²·Θ(n^{m/2}), and λ must be at least of order √n to beat the noise gradient at the
equator (Remark 9.1).

---

## 0. Setting and notation

- m ≥ 1, n ≥ 1. P_n = real homogeneous polynomials of degree n in x = (x_0, …, x_m) ∈ ℝ^{m+1}; multi-indices α ∈ ℕ^{m+1},
  |α| = n; D := dim P_n = binom(n+m, m).
- ξ = (ξ_α) ∈ ℝ^D is a standard Gaussian vector; T : ℝ^D → P_n, Tc := Σ_α c_α (n!/α!)^{1/2} x^α, is a linear bijection (the
  monomials form a basis); f_n := Tξ, exactly the ensemble of the brief.
- κ(y) := ((n!/α!)^{1/2} y^α)_α ∈ ℝ^D. The multinomial theorem gives (x·y)^n = Σ_α (n!/α!) x^α y^α = ⟨κ(x), κ(y)⟩; hence
  T κ(y) = (x ↦ (x·y)^n) and E f_n(x) f_n(y) = (x·y)^n.
- ‖p‖_* := |T^{−1}p| (Euclidean norm of the coefficient vector) for p ∈ P_n. This is the Bombieri–Weyl norm, i.e. the
  Cameron–Martin (RKHS) norm of f_n.
- Restriction to S^m is injective on P_n (p(x) = |x|^n p(x/|x|)), and we identify p with its restriction.
- σ is the rotation-invariant probability measure on S^m; Y ~ σ; Z ~ N(0, I_{m+1}). Standard facts: |Z| and Z/|Z| are
  independent and Z/|Z| ~ σ; Y_0 has density c_m(1−t²)^{(m−2)/2} on (−1, 1), c_m = Γ((m+1)/2)/(√π Γ(m/2)); in polar angle
  φ = arccos y_0 the density is c_m sin^{m−1}φ on (0, π).
- μ_n := E|Y_0|^n. Φ, φ are the standard normal distribution function and density; Ψ(z) := 2Φ(z) − 1 (odd, increasing, Ψ' = 2φ).
- For g ∈ P_n and x ∈ S^m: ∇g(x) is the ambient gradient, ∇_T g(x) := ∇g(x) − (∇g(x)·x)x the tangential gradient; for every
  C¹ curve γ in S^m, (g∘γ)' = ∇_T g(γ)·γ'.
- d(x, y) = arccos(x·y); cap(x, r) := {y ∈ S^m : d(x, y) ≤ r}. Z(g) := {x ∈ S^m : g(x) = 0}; N(g) := number of connected
  components of Z(g).
- **Rotation invariance.** For O ∈ O(m+1), f_n∘O has the law of f_n as a random element of P_n. Indeed, f_n∘O is a centred
  Gaussian vector in the finite-dimensional space P_n with covariance function (Ox·Oy)^n = (x·y)^n. The evaluations p ↦ p(x),
  x ∈ S^m, span P_n^* (restriction is injective), and Var(Σ_j c_j X(x_j)) = Σ_{j,k} c_j c_k (x_j·x_k)^n is the same for both
  vectors; a centred Gaussian law on a finite-dimensional space is determined by the variances of all linear functionals.

## 1. What is proved

**Theorem B.** Let m ≥ 1. There is C″ = C″(m) < ∞ such that for every odd n ≥ 9

  P{Z(f_n) is homeomorphic to S^{m−1}} ≥ exp(−C″ n^{m/2}).

Hence, for odd n ≥ 9: P{N(f_n) = 1} ≥ exp(−C″ n^{m/2}) if m ≥ 2. If m = 1, P{N(f_n) = 2} ≥ exp(−C″ n^{m/2}), and
{N(f_n) ≤ 2} = {N(f_n) = 2} almost surely.

This is K5 with n_* = 9; constants are qualitative and not optimised.

**Corollary B (the "Consequently" of K5).** Let 0 < ε < ν_BF and π_n := P{N(f_n) < (ν_BF − ε) vol(S^m) n^{m/2}}. There are
C‴ < ∞ and n_1 with π_n ≥ exp(−C‴ n^{m/2}) for all n ≥ n_1 of either parity. Together with the upper bound of sheet item (8),
for every infinite set 𝒮 of positive integers,

  −∞ < liminf_{n∈𝒮} n^{−m/2} log π_n ≤ limsup_{n∈𝒮} n^{−m/2} log π_n < 0,

so the speed n^{m/2} of the lower tail is optimal along every subsequence of degrees. Also, P{N(f_n) ≤ 2} = exp(−Θ(n^{m/2}))
along odd n.

## 2. External results used, with exact hypotheses

**(GCI) Gaussian correlation inequality** [T. Royen, Far East J. Theor. Stat. 48 (2014) 139–145, arXiv:1408.1028; presented in
R. Latała, D. Matlak, *Royen's proof of the Gaussian correlation inequality*, GAFA Seminar 2014–2016, Lecture Notes in Math.
2169 (2017) 265–275, arXiv:1512.08776, Theorems 1–2].
For every centred Gaussian measure μ on ℝ^d and all closed, convex, origin-symmetric sets K, L ⊂ ℝ^d: μ(K ∩ L) ≥ μ(K) μ(L).

Slab form (Latała–Matlak, Theorem 2): for every centred Gaussian vector (X_1, …, X_k), every 1 ≤ k_1 < k and t_i > 0,
P(|X_i| ≤ t_i ∀ i ≤ k) ≥ P(|X_i| ≤ t_i ∀ i ≤ k_1) · P(|X_i| ≤ t_i ∀ k_1 < i ≤ k).

*Consequence used* (GCI_M): if K_1, …, K_M ⊂ ℝ^d are closed, convex and symmetric, then μ(∩_i K_i) ≥ ∏_i μ(K_i). This
follows by induction on M, since ∩_{i<M} K_i is again closed, convex and symmetric. In our application each K_i is an
intersection of countably many symmetric slabs {|⟨v, ·⟩| ≤ t}, so (GCI_M) also follows from the slab form: apply it to
finite sub-intersections and pass to the limit by monotone continuity of μ.

Nothing else external enters the proof of Theorem B. Everything else (the shift inequality, the Gaussian polar decomposition,
χ² Chebyshev, the covering count) is proved here. Corollary B also uses sheet item (8) (its upper bound, and optionally its
even-degree lower bound, which Remark 9.2 reproves) and ν_BF > 0 (given in the brief).

## 3. Shift inequality and kernel integrals

**Lemma 1 (shift inequality for symmetric sets).** Let A ⊂ P_n be a Borel set with A = −A, and p ∈ P_n. Then
P{f_n ∈ p + A} ≥ exp(−‖p‖_*²/2) · P{f_n ∈ A}.

*Proof.* Put c := T^{−1}p and S := T^{−1}A = −S. With φ_D the standard Gaussian density on ℝ^D,
φ_D(y + c) = φ_D(y) e^{−⟨y,c⟩ − |c|²/2}, so
P{ξ ∈ c + S} = ∫_S φ_D(y + c) dy = e^{−|c|²/2} ∫_S φ_D(y) e^{−⟨y,c⟩} dy. The substitution y ↦ −y preserves S and φ_D, so the
last integral equals ∫_S φ_D(y) cosh⟨y, c⟩ dy ≥ P{ξ ∈ S}. ∎

**Lemma 2 (kernel integrals).** For bounded Borel w : S^m → ℝ put h_w(x) := ∫ w(y)(x·y)^n dσ(y), x ∈ ℝ^{m+1}. Then h_w ∈ P_n
and ‖h_w‖_*² = ∬ w(y) w(y′)(y·y′)^n dσ(y) dσ(y′).

*Proof.* By the multinomial identity, h_w = Tc with c := ∫ w κ dσ (componentwise integral). Then
|c|² = ∬ w(y) w(y′) ⟨κ(y), κ(y′)⟩ dσ dσ = ∬ w w′ (y·y′)^n dσ dσ. ∎

## 4. The sigmoid shift (n odd)

For odd n let H_n := h_w with w(y) = sgn(y_0) (sgn 0 := 0), and h̃_n := H_n/μ_n ∈ P_n.

**Lemma 3.**
(a) For odd n, ‖h̃_n‖_*² ≤ 1/μ_n.
(b) For every n ≥ 2 (either parity), μ_n ≥ c′_m n^{−m/2} with c′_m := c_m/(√2 m) > 0.
(c) For odd n and x ∈ S^m, h̃_n(x) = G_n(x_0), where G_n(±1) = ±1 and, for |t| < 1,

  G_n(t) = E[Ψ(ψ(t) R)],  ψ(t) := t/√(1−t²),

where R has density r^n e^{−r²/2} / (2^{(n−1)/2} Γ((n+1)/2)) on (0, ∞), i.e. R ~ χ_{n+1}.

*Proof.* (a) By Lemma 2, ‖H_n‖_*² = ∬ sgn(y_0) sgn(y′_0)(y·y′)^n ≤ ∬ |y·y′|^n dσ(y′) dσ(y) = μ_n, because for each fixed
y ∈ S^m, ∫ |y·y′|^n dσ(y′) = E|Y_0|^n by rotation invariance of σ. Divide by μ_n².

(b) (1 − 1/n)^n ≥ 1/4 for n ≥ 2, so μ_n ≥ (1/4) P{|Y_0| ≥ 1 − 1/n} = (1/2) c_m ∫_{1−1/n}^1 (1−t²)^{(m−2)/2} dt. For
t ∈ [0, 1), 1 − t² = (1−t)(1+t) with 1 + t ∈ [1, 2], so (1−t²)^{(m−2)/2} ≥ 2^{−1/2}(1−t)^{(m−2)/2} (for m = 1 use
(1+t)^{−1/2} ≥ 2^{−1/2}; for m ≥ 2 use (1+t)^{(m−2)/2} ≥ 1). Also ∫_{1−1/n}^1 (1−t)^{(m−2)/2} dt = (2/m) n^{−m/2}. Hence
μ_n ≥ (1/2) c_m 2^{−1/2} (2/m) n^{−m/2} = c′_m n^{−m/2}.

(c) *Poles:* H_n(±e_0) = ±E[sgn(Y_0) Y_0^n] = ±E|Y_0|^n = ±μ_n, since n is odd.
*Other points:* let x ∈ S^m, t := x_0 ∈ (−1, 1), s := √(1−t²) > 0. Since sgn(Z_0)(x·Z)^n = |Z|^n sgn(Y_0)(x·Y)^n with
Y := Z/|Z| independent of |Z|, we get E[sgn(Z_0)(x·Z)^n] = E|Z|^n · H_n(x) and likewise E|Z_0|^n = E|Z|^n · μ_n.
Put U := x·Z and V := (Z_0 − tU)/s. The pair (U, V) is centred Gaussian with Var U = 1 and Cov(U, Z_0) = t, hence
Cov(U, V) = 0 and Var V = (1 − 2t² + t²)/s² = 1. So U, V are independent N(0, 1), and Z_0 = tU + sV. Conditioning on U,
E[sgn(tU + sV) | U] = P(V > −tU/s | U) − P(V < −tU/s | U) = 2Φ(tU/s) − 1 = Ψ(ψ(t) U).
Therefore E[sgn(Z_0) U^n] = E[U^n Ψ(ψ(t)U)] = E[|U|^n Ψ(ψ(t)|U|)]; the integrand is even in U because n is odd and Ψ is odd.
Since E|Z_0|^n = E|U|^n,

  h̃_n(x) = H_n(x)/μ_n = E[|U|^n Ψ(ψ(t)|U|)] / E|U|^n = E[Ψ(ψ(t) R)],

where R is |U| reweighted by |U|^n / E|U|^n, i.e. has the stated density. ∎

**Lemma 4 (shape of the profile).** Let n ≥ 8 be odd, a ∈ (0, 1], and κ_a := √(2/π) e^{−8a²}/4.
(i) P{√n/2 ≤ R ≤ 2√n} ≥ 1/2.
(ii) G_n is odd on [−1, 1], and G_n(t) ≥ Ψ(a/2)/2 for a/√n ≤ t ≤ 1.
(iii) G_n ∈ C¹(−1, 1) and G_n′(t) ≥ κ_a √n for |t| ≤ a/√n.

*Proof.* (i) R² ~ χ²_{n+1} has mean n+1 and variance 2(n+1). Both {R² < n/4} and {R² > 4n} lie in
{|R² − (n+1)| ≥ 3n/4}, whose probability is ≤ 2(n+1)/(3n/4)² = 32(n+1)/(9n²) by Chebyshev. This bound decreases in n and
equals 1/2 at n = 8.

(ii) ψ and Ψ are odd and G_n(±1) = ±1, so G_n is odd. For a/√n ≤ t < 1 we have ψ(t) ≥ t ≥ a/√n, and Ψ is ≥ 0 and increasing
on [0, ∞). Hence G_n(t) ≥ E[Ψ(ψ(t)R); R ≥ √n/2] ≥ Ψ(a/2) P{R ≥ √n/2} ≥ Ψ(a/2)/2. At t = 1, G_n(1) = 1 ≥ Ψ(a/2)/2.

(iii) On a compact J ⊂ (−1, 1), |∂_t Ψ(ψ(t)R)| = 2φ(ψ(t)R) ψ′(t) R ≤ 2φ(0) max_J ψ′ · R, which is integrable. So G_n ∈ C¹
with G_n′(t) = ψ′(t) E[2φ(ψ(t)R) R]. For |t| ≤ a/√n ≤ 1/√8 < 1/2: ψ′(t) = (1−t²)^{−3/2} ≥ 1 and
|ψ(t)| ≤ |t|/√(3/4) ≤ 2a/√n. On {√n/2 ≤ R ≤ 2√n} we have |ψ(t)R| ≤ 4a, so 2φ(ψ(t)R) ≥ 2φ(4a) = √(2/π) e^{−8a²}, and
R ≥ √n/2. By (i), G_n′(t) ≥ √(2/π) e^{−8a²} · (√n/2) · (1/2) = κ_a √n. ∎

## 5. The deterministic lemma (topology)

**Lemma 5.** Let m ≥ 1, n ≥ 8 odd, a ∈ (0, 1], and λ > 0 with λΨ(a/2)/2 > 1 and λκ_a√3/2 > 1. If g ∈ P_n satisfies
sup_{S^m}|g| ≤ 1 and sup_{S^m}|∇_T g| ≤ √n, then F := λh̃_n + g has Z(F) homeomorphic to S^{m−1}. In particular N(F) = 1 if
m ≥ 2 and N(F) = 2 if m = 1.

*Proof.* Let Γ(θ, e) := (sin θ, cos θ · e) for θ ∈ (−π/2, π/2) and e ∈ S^{m−1} ⊂ ℝ^m (for m = 1, S^0 = {±1}). Γ is a
homeomorphism of (−π/2, π/2) × S^{m−1} onto S^m ∖ {±e_0}, with inverse x ↦ (arcsin x_0, x′/|x′|), x′ := (x_1, …, x_m).
For fixed e, γ_e := Γ(·, e) is a unit-speed curve in S^m: γ_e′(θ) = (cos θ, −sin θ · e). Put θ_a := arcsin(a/√n) ∈ (0, π/6).

*Step 1 (off the band).* If x ∈ S^m and |x_0| ≥ a/√n (this includes ±e_0), then by Lemma 4(ii) and oddness
|λh̃_n(x)| = λ|G_n(x_0)| ≥ λΨ(a/2)/2 > 1 ≥ |g(x)|. Hence F(x) ≠ 0 and sgn F(x) = sgn x_0.

*Step 2 (in the band).* For e ∈ S^{m−1} let u_e(θ) := F(γ_e(θ)), a C¹ function on (−π/2, π/2). For |θ| ≤ θ_a we have
(h̃_n∘γ_e)′(θ) = G_n′(sin θ) cos θ ≥ κ_a√n · √3/2, by Lemma 4(iii) with |sin θ| ≤ a/√n and cos θ ≥ √3/2. Also
|(g∘γ_e)′(θ)| = |∇_T g(γ_e(θ)) · γ_e′(θ)| ≤ √n. Hence u_e′ ≥ (λκ_a√3/2 − 1)√n > 0 on [−θ_a, θ_a]. By Step 1, u_e < 0 on
(−π/2, −θ_a] and u_e > 0 on [θ_a, π/2). So u_e has exactly one zero ϑ(e), and ϑ(e) ∈ (−θ_a, θ_a).

*Step 3 (continuity).* (θ, e) ↦ F(Γ(θ, e)) is continuous. If e_k → e, every limit point θ* ∈ [−θ_a, θ_a] of (ϑ(e_k)) satisfies
F(Γ(θ*, e)) = 0, so θ* = ϑ(e) by uniqueness; by compactness, ϑ(e_k) → ϑ(e).

*Step 4.* By Steps 1–2, Z(F) = {Γ(ϑ(e), e) : e ∈ S^{m−1}}. The map e ↦ Γ(ϑ(e), e) is continuous and injective, from the
compact S^{m−1} into the Hausdorff S^m, so it is a homeomorphism onto Z(F). S^{m−1} is connected for m ≥ 2 and is two points
for m = 1. ∎

(By Step 2, ∇_T F ≠ 0 on Z(F), so Z(F) is a smooth hypersurface: a radial graph over the equator at angular distance
< θ_a from it.)

## 6. The small-ball factor

**Lemma 6.** For n ≥ 1 (either parity) let A_n := {g ∈ P_n : sup_{S^m}|g| ≤ 1, sup_{S^m}|∇_T g| ≤ √n}. There is
C_0 = C_0(m) < ∞ with P{f_n ∈ A_n} ≥ exp(−C_0 n^{m/2}) for all n ≥ 1.

*Proof.* (a) *Closed symmetric convex sets.* For a closed Q ⊂ S^m let A(Q) := {g : sup_Q|g| ≤ 1, sup_Q|∇_T g| ≤ √n}. Then

  A(Q) = ⋂_{x∈Q} {|g(x)| ≤ 1} ∩ ⋂_{x∈Q, v∈S^m} {|∇g(x)·(v − (v·x)x)| ≤ √n},

using |∇_T g(x)| = sup_{v∈S^m} |∇g(x)·(v − (v·x)x)|: "≤" holds because |v − (v·x)x| ≤ 1, and "≥" by taking
v = ∇_T g(x)/|∇_T g(x)|. This is an intersection of symmetric slabs defined by linear functionals of g. So A(Q) is closed,
convex and symmetric, and by continuity in (x, v) it is a countable intersection of such slabs.

(b) *Covering.* Let r := ρ/√n with ρ ∈ (0, 1/2] fixed in (d). Let x_1, …, x_M be a maximal r-separated subset of S^m. The open
caps of radius r/2 around the x_i are disjoint, and σ(cap(s)) = c_m ∫_0^s sin^{m−1}φ dφ ≥ c_m (2/π)^{m−1} s^m/m for
0 < s ≤ π/2. Hence M ≤ C_1(m) ρ^{−m} n^{m/2}. By maximality the caps Q_i := cap(x_i, r) cover S^m, so A_n = ⋂_{i=1}^M A(Q_i).

(c) *Reduction to one cap.* Let Q^0 := cap(e_0, r) and O_i ∈ O(m+1) with O_i e_0 = x_i, so O_i(Q^0) = Q_i. For g ∈ P_n,
sup_{Q_i}|g| = sup_{Q^0}|g∘O_i|. Moreover ∇_T(g∘O_i)(x) = O_i^T ∇_T g(O_i x), because P_x O_i^T = O_i^T P_{O_i x} for the
tangential projections P_x = I − xx^T. Hence sup_{Q_i}|∇_T g| = sup_{Q^0}|∇_T(g∘O_i)|. Thus
{f_n ∈ A(Q_i)} = {f_n∘O_i ∈ A(Q^0)}, and by rotation invariance P{f_n ∈ A(Q_i)} = P{f_n ∈ A(Q^0)}.

(d) *One cap, uniformly in n.* Let x(z) := (1, z)/√(1+|z|²), z ∈ ℝ^m: a diffeomorphism onto {x_0 > 0} with
d(e_0, x(z)) = arctan|z|. For g ∈ P_n, homogeneity gives g(x(z)) = (1+|z|²)^{−n/2} g(1, z). Put Φ_n(u) := x(u/√n) and
G^g(u) := g(Φ_n(u)) = w_n(u) P^g(u), where w_n(u) := (1 + |u|²/n)^{−n/2} and P^g(u) := g(1, u/√n).

- Q^0 = Φ_n({|u| ≤ √n tan(ρ/√n)}) ⊂ Φ_n({|u| ≤ 2ρ}), since tan y ≤ 2y on [0, 1].
- Dx(z)v = (0, v)(1+|z|²)^{−1/2} − (1, z)(z·v)(1+|z|²)^{−3/2}. For v ⊥ z this is (0, v)(1+|z|²)^{−1/2}. For v = z/|z| it is
  (−|z|, z/|z|)(1+|z|²)^{−3/2}, of norm (1+|z|²)^{−1}, and the two images are orthogonal. So the singular values of Dx(z)
  are (1+|z|²)^{−1/2} and (1+|z|²)^{−1}. Hence, for |u| ≤ √n, DΦ_n(u) = n^{−1/2} Dx(u/√n) is an isomorphism of ℝ^m onto
  T_{Φ_n(u)}S^m with smallest singular value ≥ 1/(2√n). Since ∇G^g(u) = DΦ_n(u)^T ∇_T g(Φ_n(u)), we get
  |∇_T g(Φ_n(u))| ≤ 2√n |∇G^g(u)|.
- Consequently A(Q^0) ⊇ {sup_{|u|≤2ρ}|G^g| ≤ 1, sup_{|u|≤2ρ}|∇G^g| ≤ 1/2} ⊇ B_1 ∩ B_2 ∩ B_3, where
  B_1 := {|G^g(0)| ≤ 1/2}, B_2 := {|∇G^g(0)| ≤ 1/4}, B_3 := {sup_{|u|≤1} ‖D²G^g(u)‖ ≤ 1/(8ρ)} (operator norm). The second
  inclusion is Taylor's formula along segments from 0: for |u| ≤ 2ρ ≤ 1, |∇G(u)| ≤ 1/4 + 2ρ/(8ρ) = 1/2, and then
  |G(u)| ≤ 1/2 + 2ρ · (1/2) ≤ 1.
- B_1, B_2, B_3 are closed, convex and symmetric: each is a sublevel set of a seminorm that is a supremum of absolute values of
  linear functionals of g. By (GCI_M), P{f_n ∈ A(Q^0)} ≥ P(B_1) P(B_2) P(B_3), each evaluated at g = f_n.
- *Explicit form.* Writing α = (n − |β|, β) with β ∈ ℕ^m and substituting z = u/√n,
  P^{f_n}(u) = Σ_{|β|≤n} c_{n,β} ξ_{(n−|β|,β)} u^β/√(β!), where c_{n,β}² := n!/((n−|β|)! n^{|β|}) = ∏_{j<|β|}(1 − j/n) ∈ (0, 1].
- G^{f_n}(0) = f_n(e_0) = ξ_{(n,0,…,0)} ~ N(0, 1), so P(B_1) = Ψ(1/2).
- w_n(0) = 1 and ∇w_n(0) = 0, so ∇G^{f_n}(0) = ∇P^{f_n}(0) = (ξ_{(n−1,e_i)})_{i=1}^m ~ N(0, I_m), since c_{n,e_i} = 1. Hence
  P(B_2) = q_m := P{|N(0, I_m)| ≤ 1/4} > 0.
- *Uniform second-derivative bound.* E sup_{|u|≤1}‖D²G^{f_n}(u)‖ ≤ K_m := 7m² S^m, uniformly in n, where
  S := Σ_{k≥0} (1+k)²/√(k!) < ∞. Proof: on |u| ≤ 1 we have 0 < w_n ≤ 1. With ℓ_i := ∂_i log w_n = −u_i/(1+|u|²/n), we have
  |ℓ_i| ≤ 1 and |∂_j ℓ_i| = |−δ_ij/(1+|u|²/n) + 2u_i u_j/(n(1+|u|²/n)²)| ≤ 3. Hence |∂_i w_n| ≤ 1 and
  |∂_ij w_n| = w_n|ℓ_i ℓ_j + ∂_j ℓ_i| ≤ 4. For |γ| ≤ 2 and |u|_∞ ≤ 1, |∂^γ u^β| ≤ ∏_i β_i^{γ_i} ≤ ∏_i (1+β_i)²; with
  E|ξ_·| < 1 and c_{n,β} ≤ 1 this gives E sup_{|u|≤1}|∂^γ P^{f_n}(u)| ≤ Σ_{β∈ℕ^m} ∏_i (1+β_i)²/√(β_i!) = S^m. Finally,
  ‖D²G‖ ≤ Σ_{i,j}|∂_ij G| and ∂_ij G = (∂_ij w_n)P + ∂_i w_n ∂_j P + ∂_j w_n ∂_i P + w_n ∂_ij P.
- Choose ρ := min{1/2, 1/(16 K_m)}. By Markov's inequality, P(B_3^c) ≤ 8ρ K_m ≤ 1/2.

Hence P{f_n ∈ A(Q^0)} ≥ p_0 := Ψ(1/2) q_m / 2 > 0 for every n ≥ 1.

(e) By (GCI_M), (b), (c) and (d), P{f_n ∈ A_n} ≥ p_0^M ≥ exp(−C_1 ρ^{−m} log(1/p_0) · n^{m/2}). ∎

## 7. Proof of Theorem B

Fix a := 1/2 and λ := 1 + max{2/Ψ(1/4), 2/(√3 κ_{1/2})} (numerically λ ≈ 43.8). Then λΨ(a/2)/2 ≥ Ψ(a/2)/2 + 1 > 1 and
λκ_a√3/2 ≥ κ_a√3/2 + 1 > 1. Let n ≥ 9 be odd. Lemma 5 applied to g := f_n − λh̃_n gives
{f_n ∈ λh̃_n + A_n} ⊂ {Z(f_n) ≅ S^{m−1}}. Since A_n = −A_n, Lemma 1, Lemma 3(a)(b) and Lemma 6 give

  P{Z(f_n) ≅ S^{m−1}} ≥ P{f_n ∈ λh̃_n + A_n} ≥ exp(−λ²‖h̃_n‖_*²/2) · P{f_n ∈ A_n} ≥ exp(−(λ²/(2c′_m) + C_0) n^{m/2}).

So C″ := λ²/(2c′_m) + C_0 works.

For m = 1 and odd n, N(f_n) ≥ 2 almost surely. Indeed f_n ≢ 0 a.s., so Z(f_n) is finite: f_n restricted to S^1 is a
nonzero trigonometric polynomial of degree ≤ n. Z(f_n) is nonempty by the intermediate value theorem, because
f_n(−x) = −f_n(x), and it is invariant under x ↦ −x with x ≠ −x. Hence {N ≤ 2} = {N = 2} almost surely, and on the event
above Z(f_n) consists of exactly two antipodal points. ∎

## 8. Proof of Corollary B

Fix 0 < ε < ν_BF and take n_1 ≥ 9 with (ν_BF − ε) vol(S^m) n^{m/2} > 2 for n ≥ n_1. For odd n ≥ n_1, Theorem B gives
π_n ≥ P{N(f_n) ≤ 2} ≥ e^{−C″ n^{m/2}}. For even n ≥ max(n_1, n_*), π_n ≥ P{N(f_n) = 0} ≥ e^{−C′ n^{m/2}}, by sheet item (8)
or independently by Remark 9.2 below. So π_n ≥ exp(−max(C′, C″) n^{m/2}) for all large n. Item (8) gives
π_n ≤ C e^{−c n^{m/2}}. Hence for every infinite 𝒮 ⊂ ℕ,

  −max(C′, C″) ≤ liminf_{n∈𝒮} n^{−m/2} log π_n ≤ limsup_{n∈𝒮} n^{−m/2} log π_n ≤ −c < 0.

For odd n, P{N(f_n) ≤ 2} ≤ π_n as soon as (ν_BF − ε) vol(S^m) n^{m/2} > 2, so P{N(f_n) ≤ 2} = exp(−Θ(n^{m/2})) along
odd n. ∎

## 9. Remarks

**9.1 Why a linear shift fails.** Let w(y) := y_0/E[Y_0^{n+1}] (n odd). The same Gaussian computation as in Lemma 3(c)
gives ∫ y_0 (x·y)^n dσ(y) = E[Y_0^{n+1}] x_0 on S^m, because E[Z_0(x·Z)^n] = E[(tU + sV)U^n] = t E U^{n+1}. Hence h_w = x_0
on S^m and, by Lemma 2,

  ‖x_0‖_*² = ∫ w(y) y_0 dσ = E[Y_0²]/E[Y_0^{n+1}] = 1/((m+1) μ_{n+1}) ≍ n^{m/2}.

At the equator the noise has tangential gradient of order √n, so a shift λx_0 needs λ ≳ √n and costs ≍ n^{m/2+1}. The profile
G_n(x_0) ≈ Ψ(√n x_0) has the right transition width n^{−1/2} and bounded height, and costs ≤ 1/μ_n ≍ n^{m/2}.

**9.2 Even degrees by the same method.** For even n, ∫ (x·y)^n dσ(y) = E[Y_0^n] = μ_n for every x ∈ S^m. So the constant
1 on S^m is h_w/μ_n with w ≡ 1, and ‖1‖_*² = 1/μ_n ≤ n^{m/2}/c′_m. If g ∈ A_n, then 2 + g ≥ 1 > 0 on S^m. Lemmas 1 and 6
give P{N(f_n) = 0} ≥ P{f_n ∈ 2·1 + A_n} ≥ exp(−(2/c′_m + C_0) n^{m/2}) for even n ≥ 2. This reproduces the even-degree
optimality of sheet item (8) by a route independent of Pitt's theorem and the Esary–Proschan–Walkup inequality.

**9.3 Slightly more than K5.** The event in Theorem B is "Z(f_n) is a smooth radial graph over the equator {x_0 = 0} within
angular distance arcsin(1/(2√n))". By rotation invariance the same holds for any fixed great sphere.

## 10. Numerical sanity checks (evidence only; code in `code_blind_B/`)

- `check_identities.py` → `check_identities.out`:
  - (A) The closed form G_n(t) = E[Ψ(ψ(t)R)] agrees with direct quadrature of H_n(x)/μ_n over S^m for m = 1, 2, 3 and
    n = 5, 11, 21: maximal difference 4·10^{−15} for m = 1, 2 and 2·10^{−9} for m = 3 (quadrature tolerance).
  - (B) ‖H_n‖_*², computed from the exact Bombieri–Weyl coefficients via Gaussian moments, equals ∫ sgn(y_0) H_n dσ computed
    from the closed form (to 12 digits), and the ratio ‖H_n‖_*²/μ_n is in [0.62, 0.93] < 1 (m = 1, 2, 3).
  - (C) n^{m/2} μ_n → Γ((m+1)/2) 2^{m/2}/√π: 0.798, 1.000, 1.596, 3.000 for m = 1, 2, 3, 4.
  - (D) With a = 1/2, for n from 11 to 20001: min_{t≥a/√n} G_n(t) ≈ 0.383 (proof bound 0.099) and
    min_{|t|≤a/√n} G_n′(t)/√n ≈ 0.704 (proof bound 0.027).
- `check_shift_polynomial.py` → `check_shift_polynomial.out`: h̃_n is built as an actual polynomial from its coefficient vector
  (m = 1: n = 11, 21, 41; m = 2: n = 11, 21). It matches the closed form to ≤ 2·10^{−14}, and |c|² ≤ 1/μ_n. For 600 (m = 1)
  and 80 (m = 2) Kostlan samples, rescaled into A_n on a grid, F = 45 h̃_n + g had exactly 2 zeros on S^1, respectively
  exactly one sign change on every meridian, in every sample.

These checks only guard against sign and normalisation errors; the proof does not depend on them.

## 11. Weakest points

1. **GCI is the one deep input.** It is Royen's theorem (2014), re-presented and checked by Latała–Matlak (2017). The sets
   used are finitely many closed, convex, symmetric subsets of the coefficient space ℝ^D, each a countable intersection of
   symmetric slabs, so the hypotheses hold exactly. A GCI-free proof of Lemma 6 would need another device, for example a
   finite-range decomposition with independence as in the sketch of item (8); I did not pursue it. The Khatri–Šidák
   inequality alone is not obviously enough: it factorises over single slabs, whereas grouping the constraints by caps is
   what yields only M ≍ n^{m/2} factors, each bounded below uniformly in n.
2. **Uniformity in n of the one-cap bound (Lemma 6(d)).** It rests on the exact coefficient identity
   c_{n,β}² = ∏_{j<|β|}(1 − j/n) ≤ 1 in the rescaled affine chart. This is elementary, but it is the step a referee should
   re-derive.
3. **Topology (Lemma 5).** The global coordinates Γ(θ, e) miss the poles, which Step 1 covers. For m = 1 the "equator" is two
   points and the conclusion is N = 2, as K5 states.
4. **Corollary B uses sheet item (8).** Its upper bound was not re-verified here (not part of K5). Its even-degree lower bound
   is reproved in Remark 9.2.
5. **Constants.** λ ≈ 44, ρ and p_0 are tiny, so C″ is astronomically large. This is irrelevant for the qualitative claim
   (owner directive: no constant chasing).

## 12. Literature check (short)

- **m = 1, even degree.** P{a binomial (Kostlan) random polynomial of degree 2n has no real zeros} =
  exp(−(2π b̂_∞ + o(1))√(2n)): A. Dembo, S. Mukherjee, *No zero-crossings for random polynomials and the heat equation*,
  Ann. Probab. 43 (2015) 85–118, Remark 1.9, eq. (1.25). This confirms the prediction of G. Schehr, S. N. Majumdar, J. Stat.
  Phys. 132 (2008) 235–273. Their eq. (1.24) also gives P{no zeros in [0, ∞)} = exp(−(π b̂_∞ + o(1))√n) for all n. This is
  the m = 1 case of the even-degree optimality in item (8), with the sharp constant.
- **m = 1, odd degree (exactly one real zero, speed √n).** I did not find this stated in a short search. Checked: Dembo–
  Mukherjee 2015 (persistence only); Dembo–Poonen–Shao–Zeitouni, *Random polynomials having few or no real zeros*, J. Amer.
  Math. Soc. 15 (2002) 857–892 (exactly k real zeros, but for Kac polynomials, at rate n^{−b}); Aguirre–Nguyen–Wang, EJP 2025,
  arXiv:2402.08773 (Theorem 2.9 and the remark after it cite only the N_ℝ = 0 persistence result). It is plausibly within
  reach of the persistence methods, and Theorem B covers it directly. **No novelty claimed for m = 1.**
- **m ≥ 2.** I found no lower bound at speed n^{m/2} for P{N(f_n) = 1} (odd n) or P{N(f_n) = 0} (even n). Gayet–Welschinger,
  J. London Math. Soc. 90 (2014) 105–120 (arXiv:1303.3035), show that any given closed affine hypersurface appears in a ball of
  radius O(n^{−1/2}) with probability bounded below. That is a local "barrier" statement and does not control the global
  topology. Gayet–Welschinger, Publ. IHÉS 113 (2011), and Lerario–Lundberg, IMRN 2015, bound many components from above.
  **New for m ≥ 2 as far as I can tell** (short search only; the literature role should confirm).
- **Tools.** GCI: Royen 2014; Latała–Matlak 2017. Cameron–Martin shifts for symmetric sets are classical (Lemma 1 is the
  finite-dimensional version, proved above).

## 13. Comparison with the written proof

Not performed. The independence rules of this task forbid opening `constructor_A.md`, the audits, `blind_reconstruction_A.md`
and `AUDIT.md`. The mechanism here is a Cameron–Martin shift by the sign-kernel sigmoid h̃_n (cost ≤ 1/μ_n ≍ n^{m/2}) plus a
GCI product over n^{−1/2}-caps for the small-ball factor. If the written proof uses a different mechanism (for example the
finite-range truncation of item (8), or positive association on caps of angular radius < π/4), the two are independent
confirmations. The coordinator should compare: (i) the exact event used, in particular how the band near the equator is
handled (derivative control is necessary, see Lemma 5, Step 2); and (ii) how the small-ball/cell product is justified for
odd n, where the covariance (x·y)^n takes negative values, so Pitt's positive association is not available on a hemisphere.

## Log (Pacific time)
- 2026-12-21 02:47 PST — started; read ROLES.md, brief B, N095 sheet; chose the strategy (sign-kernel shift + GCI).
- 2026-12-21 02:48 PST — `check_identities.py` run (nice -n 10, 2 cores): closed form, RKHS norm, μ_n scaling, profile bounds
  all consistent.
- 2026-12-21 02:52 PST — literature check (Dembo–Mukherjee 2015, DPSZ 2002, ANW 2025, Gayet–Welschinger 2014, Royen /
  Latała–Matlak).
- 2026-12-21 03:01 PST — `check_shift_polynomial.py` run: coefficient-built h̃_n matches the closed form; Lemma 5 confirmed on
  random instances (m = 1, 2).
- 2026-12-21 03:03 PST — full proof written; verdict K5: VALID.
- 2026-12-21 03:06 PST — self-review pass (inequalities in §7 stated as "≥", Khatri–Šidák remark softened); final save.
