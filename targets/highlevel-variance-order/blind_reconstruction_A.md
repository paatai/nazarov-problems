Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `highlevel-variance-order`, problem N225

Role: blind reconstructor, level 1 (hypotheses and claimed conclusions only). Date: Dec 21, 2026. All times are Pacific.
Log: 12:32 start; 12:42 reading finished, writing started (times of later saves in §16).

## 0. Reading record

Opened, in this order:

1. `targets/highlevel-variance-order/blind_statements_A.md` (the brief) and `targets/ROLES.md`.
2. `problems/N225-large-components-and-component-count-variance-fo/problem.tex`.
3. `targets/longrange-variance-order/` (item (9)): `blind_statements_A.md` and `constructor_A.md`, complete. Cited as **[S9]**.
4. `targets/whitenoise-variance-lower/` (item (3)): `constructor_A.md`, complete. Cited as **[S3]**.
5. `targets/whitenoise-longrange/` (item (8)): `constructor_A.md`, §4–§5.1 and §8 (lines 195–339 and 598–772) and its list of
   headings. Cited as **[S8]**.
6. Only the lists of headings of `AUDIT.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` in the three folders of 3–5 (extracted by a
   search; these files were not read).
7. Literature, downloaded to /tmp or read online: see §12 (Kac–Rice) and §13 (P7) for the list and what was read.

Not opened: every other file of `targets/highlevel-variance-order/`, every other folder under `targets/`, all planning notes,
`STATE.md`, `PROGRESS.md`, the git history. Directory listings were restricted to the folders in 2–5.

## 1. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| P1 | **VALID** (with a slightly stronger error term: C R^{d−1}δ, no factor (1+\|ℓ\|+δ)^{d−1}) | §6 |
| P2 | **VALID** | §7 |
| P3 | **VALID** (formula verified, general and isotropic) | §8 |
| P4 | **VALID** (immediate from item (9) and P2; also a special case of P5) | §9 |
| P5 | **VALID** for every 0 < α < d; it needs only p_d − p_{d−1} − 1{LS}p_0 > 0 at the single level ℓ | §10 |
| P6 | **VALID** | §11 |
| P7 | **VALID WITH CORRECTIONS**: the novelty statements hold as far as the searches show; four corrections of attribution or wording are needed (none concerns P1–P6) | §13 |

The core is one inequality (Theorem A, §5) for the change of the mean count when a deterministic function h > 0 is subtracted from
F. For constant h it is P1; for h a Cameron–Martin vector of the size of the low-frequency fluctuation of F it gives P5. It holds for
cubes and balls with the same proof, and its boundary error is proportional to sup h.

## 2. Setting and notation

**Domains.** D is the closed cube [−R, R]^d or the closed ball {|x| ≤ R}, with R ≥ 1; D° is its interior and |D| its volume. The
strata of the cube are its open faces of dimensions 0, …, d. The strata of the ball are D° and the sphere S_R. For x in a stratum f,
T_xf is the tangent space ({0} if dim f = 0), and ∇_f u(x) is the orthogonal projection of ∇u(x) to T_xf. A *stratified critical
point* of u is a point x ∈ D with ∇_f u(x) = 0, f being the stratum of x (so every vertex of the cube is one); its *level* is u(x).

**Counts.** X_ES(u) := {u ≥ ℓ}, X_LS(u) := {u = ℓ}, and N_⋆(D; u) is the number of connected components of X_⋆(u) contained in D°. With
the notation of the brief, N_⋆(R; ℓ) = N_⋆([−R,R]^d; F), and for constants c, N_⋆(D; F − c) is the count of F at level ℓ + c.

**A function that detects stratified critical points.** Put A(x) := diag(1 − x_i²/R²) for the cube and A(x) := I − xxᵀ/R² for the
ball, and for u ∈ C¹

  Q_u(x) := ∇u(x) · A(x)∇u(x),  G_u(x) := |u(x) − ℓ| + Q_u(x).

(2.1) *For x ∈ D, Q_u(x) ≥ 0, with equality iff x is a stratified critical point of u. So G_u is a continuous function, G_u ≥ 0 on D, and
its zeros in D are exactly the stratified critical points of u at level ℓ.*

Proof. For x ∈ D the matrix A(x) is symmetric and positive semi-definite, and its kernel is the orthogonal complement of T_xf. For the
cube this is clear (the i-th entry vanishes iff |x_i| = R). For the ball, A(x) is the orthogonal projection to x^⊥ = T_xS_R if |x| = R,
and has the eigenvalues 1 and 1 − |x|²/R² > 0 if |x| < R. For a positive semi-definite matrix, y·Ay = 0 iff Ay = 0, i.e. here iff
∇u(x) ⊥ T_xf. ∎

u is called *regular* (on D, at level ℓ) if G_u > 0 on D.

**Imported results** (exact hypotheses in §12): (I1) regularity and non-degeneracy of F under (H′), [S8, Lemma 4.1′]; (I2) two
Bulinskaya-type lemmas, [S3, Lemmas 6.1, 6.2]; (I3) the Kac–Rice formula with marks, [AW09, Theorems 6.2, 6.4]; (I4) Potter's bounds,
the uniform convergence theorem and Karamata's theorem, [BGT87]; (I5) the variance upper bound [BMM25, Theorem 4]; (I6) item (9), only
for the first proof of P4. The stratified Morse lemmas of [BMM25] (Lemmas 1, 2, 12), [S3, Lemma 5.4], [S8, §8] and the sensitivity
bound and mean-count bounds of [S9] are **not** used: Lemmas 1–6 below replace them.

## 3. Deterministic part: how the count changes

**Lemma 1 (isotopy).** *Let U ⊃ D be open, u_0, u_1 ∈ C²(U), u_t := u_0 + t(u_1 − u_0). If every u_t, t ∈ [0,1], is regular, there is a
homeomorphism Φ of D, mapping every stratum onto itself, such that sign(u_1(Φ(x)) − ℓ) = sign(u_0(x) − ℓ) for x ∈ D. Hence
N_⋆(D; u_0) = N_⋆(D; u_1) for both ⋆.*

*Proof.* Put w := u_1 − u_0. (t,x) ↦ G_{u_t}(x) is continuous and positive on [0,1]×D; let 4η > 0 be its minimum. If x ∈ D and
|u_t(x) − ℓ| ≤ 2η, then Q_{u_t}(x) ≥ 2η. By compactness there is a bounded open D′ ⊃ D with closure in U such that Q_{u_t}(x) ≥ η whenever
x ∈ D′, t ∈ [0,1] and |u_t(x) − ℓ| ≤ 3η/2 (otherwise a limit point (t,x) of a sequence of counterexamples has x ∈ D,
|u_t(x) − ℓ| ≤ 3η/2 and Q_{u_t}(x) ≤ η). Take ζ ∈ C_c^∞((−3η/2, 3η/2)) with 0 ≤ ζ ≤ 1 and ζ = 1 on [−η, η], and define on D′

  V_t(x) := −ζ(u_t(x) − ℓ) w(x) A(x)∇u_t(x)/Q_{u_t}(x)  (:= 0 where ζ(u_t(x) − ℓ) = 0).

V is continuous in (t,x) and C¹ in x with ∇_xV continuous, because u_t, w ∈ C². Moreover ∇u_t·V_t = −ζ(u_t − ℓ)w.

*The flow preserves the strata.* Let x(t) solve ẋ = V_t(x) with x(0) ∈ D. For the cube, the i-th component of V_t contains the factor
1 − x_i²/R², so along the solution d/dt (R ∓ x_i) = (R ∓ x_i)·b_i^±(t) with a locally bounded function b_i^±. Hence R ∓ x_i(t) is either
identically 0 or never 0. For the ball, x·A(x)y = (1 − |x|²/R²)(x·y), so R² − |x(t)|² satisfies an equation of the same form. So x(t)
stays in the stratum of x(0) (for the cube, in the same open face), hence in the compact set D, and exists on [0,1]. The same holds
backward in time. So the time-1 map Φ is a homeomorphism of D which maps every stratum onto itself.

*Signs.* Put g(t) := u_t(x(t)) − ℓ. Then g′ = w(x(t))(1 − ζ(g(t))), so g′ = 0 whenever |g| ≤ η. If g(0) = 0, the set of t with g = 0 on
[0,t] is open and closed, so g ≡ 0. If g(0) ≠ 0 and g had a first zero t_1, then |g| < η on an interval (t_1 − ε, t_1], where g would be
constant, equal to 0; a contradiction. So the sign of g is constant.

So Φ maps X_⋆(u_0) ∩ D onto X_⋆(u_1) ∩ D and ∂D onto ∂D. By Lemma 2, N_⋆(D;u) is the number of components of X_⋆(u) ∩ D that do not meet
∂D, which Φ preserves. ∎

**Lemma 2 (locality).** *Let U ⊃ D be open and X a relatively closed subset of U. The components of X contained in D° are exactly the
components of X ∩ D contained in D°.* (So N_⋆(D; u) depends only on u|_D.)

*Proof.* Let Y := X ∩ D, a compact set. If C ⊂ D° is a component of X, the component of Y containing C is connected in X, so it equals C.
Conversely let C′ ⊂ D° be a component of Y. In a compact Hausdorff space a component is the intersection of the clopen sets containing it.
Since C′ misses the compact set Y ∩ ∂D, some clopen V ⊂ Y contains C′ and misses ∂D. V is closed in X, and V is open in Y ∩ D° = X ∩ D°,
which is open in X. So V is clopen in X, and the component C of X containing C′ lies in V ⊂ D°. Then C ⊂ Y, so C = C′. ∎

*Finiteness.* If u ∈ C²(U) is regular on D, then N_⋆(D; u) < ∞. Indeed, a component C ⊂ D° of X_⋆(u) is compact and contains a point of {u = ℓ}
(for ES: otherwise C would be open, closed, bounded and non-empty in ℝ^d). At every y ∈ D with u(y) = ℓ one has ∇u(y) ≠ 0 by regularity, so y has a
neighbourhood Z_y in which X_⋆(u) ∩ Z_y is connected (a piece of a hypersurface or of a domain with C² boundary). Finitely many Z_y cover the compact
set {u = ℓ} ∩ D, and each of them meets only one component.

**Lemma 3 (separation).** *Let E be a compact metric space and A, B ⊂ E closed. If no component of E meets both A and B, then
E = E′ ⊔ E″ with E′, E″ clopen, A ⊂ E′, B ⊂ E″.*

*Proof.* For a ∈ A the component of a is the intersection of the clopen sets containing a, and it misses B; by compactness some clopen
V_a ∋ a misses B. Finitely many V_a cover A; let E′ be their union. ∎

**Lemma 4 (gluing).** *Let Y = P ∪ E with P, E compact, Σ := P ∩ E, and let K ⊂ Y be closed with K ∩ P = ∅ (later K = Y ∩ ∂D). Let a := 1 if no
component of E meets both Σ and K, and a := 0 otherwise. Let n be the number of components of Y that meet P and do not meet K.*

- *(a) The components of Y that do not meet P are exactly the components of E that do not meet Σ.*
- *(b) If P is connected and Σ ≠ ∅, then n = a.*
- *(c) If P has exactly two components and both meet Σ, then n ∈ {a, a+1}.*

*Proof.* (a) A component C of Y with C ∩ P = ∅ is a connected subset of E, so it lies in a component C′ of E; C′ is connected in Y, so
C′ = C, and C misses Σ ⊂ P. Conversely let C′ be a component of E missing Σ. By Lemma 3 there is a clopen E′ ⊂ E with C′ ⊂ E′ and
E′ ∩ Σ = ∅. Then E′ ∩ P = ∅, and Y∖E′ = (E∖E′) ∪ P is closed. So E′ is clopen in Y, the component of Y containing C′ lies in E′ ⊂ E, and
it equals C′; it does not meet P.

(b) Exactly one component C of Y meets P, and C ⊃ P. If a = 0, some component of E meets Σ ⊂ C and K; it lies in C, so C meets K and
n = 0. If a = 1, Lemma 3 gives E = E′ ⊔ E″ with Σ ⊂ E′ and K ∩ E = K ⊂ E″. Then P ∪ E′ and E″ are closed, disjoint (E″ ∩ P ⊂ E″ ∩ Σ = ∅) and
cover Y. So C ⊂ P ∪ E′ misses K, and n = 1.

(c) Let P_1, P_2 be the components of P and Σ_i := P_i ∩ Σ ≠ ∅. If some component of E meets both Σ_1 and Σ_2, exactly one component of Y
meets P, and the argument of (b) gives n = a. Otherwise Lemma 3 gives a clopen partition E = E_1 ⊔ E_2 with Σ_i ⊂ E_i, and
Y = (P_1 ∪ E_1) ⊔ (P_2 ∪ E_2) is a clopen partition of Y (P_1 ∩ E_2 ⊂ Σ_1 ∩ E_2 = ∅, etc.). Apply (b) to each part: n = a_1 + a_2, where a_i = 1
iff no component of E_i meets both Σ_i and K. The components of E_i are the components of E contained in E_i. So a = 1 iff a_1 = a_2 = 1, and
then n = 2; and if a = 0, then n ∈ {0, 1}. ∎

**Lemma 5 (one-point jumps).** *Let U ⊃ D be open, g, h ∈ C²(U), h > 0 on D, and let x_0 ∈ D be the only stratified critical point of g in D
at level ℓ. For small κ > 0 let Δ := N_⋆(D; g − κh) − N_⋆(D; g + κh) (the change of the count when the level passes the critical value
upwards).*

- *(B) Let x_0 ∈ ∂D, with stratum f, and suppose that x_0 is a non-degenerate critical point of g|_f (void if dim f = 0) and that
  P_{T f′}∇g(x_0) ≠ 0 for every stratum f′ ≠ f with x_0 in its closure (in particular ∇g(x_0) ≠ 0). Then Δ exists for small κ and
  |Δ| ≤ 1.*
- *(I) Let x_0 ∈ D° with ∇²g(x_0) invertible of index k (k negative eigenvalues). Then Δ exists for small κ and lies in the set J_⋆(k) of
  the following table.*

| index k | J_ES(k) | J_LS(k), d ≥ 3 | J_LS(k), d = 2 |
|---|---|---|---|
| d (local maximum) | {−1} | {−1} | {−1} |
| d − 1 | {0, 1} | {0, 1} | {−1, 0, 1} |
| 2 ≤ k ≤ d − 2 | {0} | {0} | — |
| 1, if d ≥ 3 (k = 1 ≠ d − 1) | {0} | {−1, 0} | — |
| 0 (local minimum) | {0} | {1} | {1} |

*Proof of (B).* *Step 0 (localization).* Let ρ ∈ C_c^∞(ℝ^d), 0 ≤ ρ ≤ 1, ρ = 1 near x_0, with support in a neighbourhood Z of x_0 fixed in Step 1.
We claim: for small κ_0, all functions w = g + κ[(1−τ)h + τρh] with 0 < |κ| < κ_0 and τ ∈ [0,1] are regular. Near x_0 (where ρ = 1),
w = g + κh. In the strata f′ ≠ f near x_0, |∇_{f′}g| is bounded below by a positive constant, so g + κh has no critical point there for
small κ. If dim f ≥ 1, the implicit function theorem in a chart of f gives for small κ a unique critical point y(κ) of (g + κh)|_f near
x_0, C¹ in κ, with y(0) = x_0, and its value c(κ) := (g + κh)(y(κ)) satisfies c(0) = ℓ and
c′(κ) = h(y(κ)) + ∇_f(g + κh)(y(κ))·y′(κ) = h(y(κ)) > 0. So c(κ) ≠ ℓ for κ ≠ 0. If x_0 is a vertex, the value is ℓ + κh(x_0) ≠ ℓ. So in some
neighbourhood W of x_0 (independent of small κ and of τ) w has no stratified critical point at level ℓ. On the compact set D∖W, G_g is
bounded below by a positive constant ((2.1); x_0 is the only zero of G_g in D), and |G_w − G_g| ≤ C|κ|. The claim follows. By Lemma 1,
N_⋆(D; g ± κh) = N_⋆(D; g ± κρh) for 0 < κ < κ_0.

*Step 1 (one piece near x_0).* Let e := ∇g(x_0)/|∇g(x_0)|, c_1 := |∇g(x_0)|/2 and Z := {x_0 + z + te : z ⊥ e, |z| < r, |t| < r}, with r so small
that the closure of Z lies in U, ∂_e g ≥ c_1 on Z and |g(x_0 + z) − ℓ| ≤ c_1r/4 for z ⊥ e, |z| < r (possible since g(x_0 + z) − ℓ = O(|z|²)). For small κ
the function u = g ± κρh satisfies ∂_e u ≥ c_1/2 on Z and |u(x_0 + z) − ℓ| ≤ 3c_1r/8 < (c_1/2)r. So for every z the function t ↦ u(x_0 + z + te) is
increasing on (−r, r) and takes the value ℓ exactly once, at a point t = τ_u(z) which depends continuously on z. Hence X_⋆(u) ∩ Z is the set
{t = τ_u(z)} or {t ≥ τ_u(z)}, which is connected and non-empty: **exactly one component of X_⋆(u) meets Z.**

*Step 2 (nothing changes elsewhere).* Put X^± := X_⋆(g ± κρh) and S := supp ρ ⊂ Z. We claim that the components of X^+ contained in D° and
disjoint from Z are the same as those of X^−. Let C be such a component of X^+, and y ∈ C. Then y ∈ D°∖S, g ± κρh = g near y, and y is not a
critical point of g at level ℓ. So near y the set X_⋆(g) is a C² hypersurface, a domain with C² boundary, or a full neighbourhood; in
particular X^+ is locally connected at y. So C is open in X^+, hence open in X^+∖S = X^−∖S, which is open in X^−. Being compact, C is also
closed in X^−. So C is a component of X^−. The converse is symmetric.

So N_⋆(D; g ± κρh) = N_1 + n_±, with N_1 independent of the sign and n_± ∈ {0, 1}, and |Δ| ≤ 1.

*Proof of (I).* *Step 1 (exactly quadratic near x_0).* Let H := ∇²g(x_0), λ_H := min_{|y|=1}|Hy| > 0, T(x) := ℓ + ½(x−x_0)·H(x−x_0), and
χ ∈ C^∞([0,∞)) with 0 ≤ χ ≤ 1, χ = 1 on [0,1], χ = 0 on [2,∞), |χ′| ≤ 2. For small r let ε(r) := sup_{|y|≤2r}‖∇²g(x_0+y) − H‖ and
g_s := g + sχ(|x − x_0|/r)(T − g), s ∈ [0,1]. For |y| ≤ 2r, |∇g(x_0+y) − Hy| ≤ ε(r)|y| and |(T − g)(x_0+y)| ≤ ½ε(r)|y|², so

  |∇g_s(x_0+y) − Hy| ≤ ε(r)|y| + (2/r)·½ε(r)|y|² ≤ 3ε(r)|y|.

Fix r with the closed ball B(x_0, 2r) contained in D° and 3ε(r) ≤ λ_H/2. Then |∇g_s(x_0+y)| ≥ ½λ_H|y| for |y| ≤ 2r. Let b_0 := h, and let b_1 ∈ C²(U)
be any function with b_1(x_0) > 0; put b_s := (1−s)b_0 + sb_1. *Claim: for small κ > 0 and all s ∈ [0,1] the functions g_s ± κb_s are
regular.* In B(x_0, 2r), a critical point x_0 + y of g_s ± κb_s has |y| ≤ 2κ sup|∇b_s|/λ_H = O(κ), and its value differs from
ℓ ± κb_s(x_0) by O(κ²), so it is not ℓ, because b_s(x_0) ≥ min(b_0(x_0), b_1(x_0)) > 0. On D∖B(x_0, 2r), g_s = g, G_g is bounded below, and
the perturbation is O(κ) in C¹. Since s ↦ g_s ± κb_s is affine, Lemma 1 gives for small κ > 0

  N_⋆(D; g ± κh) = N_⋆(D; g_1 ± κb_1),  and g_1 = T on B(x_0, r).  (3.1)

*Step 2 (normal form).* There is an invertible linear map L and t_0 > 0 with T(x_0 + Lz) = ℓ + t_0²q(z), q(z) := |z″|² − |z′|²,
z = (z′, z″) ∈ ℝ^k × ℝ^{d−k}, and with Ω := x_0 + L{|z| ≤ 2} ⊂ B(x_0, r) (diagonalize H and scale). Let ϑ ∈ C^∞([0,∞)) be non-increasing
with ϑ(0) = 1 and ϑ = 0 on [1,∞), and let b_1(x_0 + Lz) := t_0²ϑ(|z|²), extended by 0. Then with u_± := g_1 ± κb_1,

  u_± − ℓ = t_0²(q(z) ± κϑ(|z|²)) on Ω,  u_± = g_1 off the interior of Ω and on ∂Ω.

Take κ so small that also κ sup|ϑ′| < 1. Then s ↦ s − κϑ(s) is strictly increasing, and it has a unique zero s_κ, with 0 < s_κ < 1.

Put Y^± := X_⋆(u_±) ∩ D, P^± := X_⋆(u_±) ∩ Ω, E := X_⋆(g_1) ∩ (D∖int Ω) and Σ := X_⋆(g_1) ∩ ∂Ω. Then Y^± = P^± ∪ E and P^± ∩ E = Σ, where E, Σ do not
depend on the sign. We use Lemma 4 with K := Y^± ∩ ∂D = E ∩ ∂D, also independent of the sign, and P^± ∩ K = ∅. By Lemma 2, N_⋆(D; u_±) is the number
of components of Y^± not meeting K. By Lemma 4(a) those which do not meet P^± are the same for both signs. So Δ = n_− − n_+, with n_±
as in Lemma 4, and the same number a for both signs. Hence:

(3.2) *If Σ ≠ ∅ and P^± have m_± ∈ {1, 2} components, each meeting Σ, then n_± = a if m_± = 1 and n_± ∈ {a, a+1} if m_± = 2. So Δ = 0 if
(m_+, m_−) = (1,1), Δ ∈ {0,1} if (1,2), Δ ∈ {−1,0} if (2,1), Δ ∈ {−1,0,1} if (2,2).*

*Step 3 (the pieces).* Below, P^± is described in the coordinates z, |z| ≤ 2, by q(z) ± κϑ(|z|²) ≥ 0 (ES) or = 0 (LS).

- **k = d.** q = −|z|². Σ = ∅ (q = −4 on ∂Ω). P^− = ∅. P^+ is the ball {|z|² ≤ s_κ} (ES) or the sphere {|z|² = s_κ} (LS), connected because d ≥ 2, and
  contained in int Ω ⊂ D°. As Σ = ∅, P^+ and E are clopen in Y^+, so n_+ = 1, n_− = 0 and Δ = −1.
- **k = 0, LS.** The same with the signs exchanged: P^+ = ∅ and P^− = {|z|² = s_κ}. Δ = +1.
- **k = 0, ES.** Σ = ∂Ω, P^+ = Ω, P^− = {s_κ ≤ |z|² ≤ 4}. Both are connected (d ≥ 2) and contain Σ. Δ = 0.
- **1 ≤ k ≤ d − 1, ES.** Move z to (sz′, z″), s decreasing from 1 to 0. The derivative of −s²|z′|² + |z″|² ± κϑ(s²|z′|² + |z″|²) in s is
  −2s|z′|²(1 ∓ κϑ′) ≤ 0, so the value does not decrease along the path, and the path stays in P^±. It ends in {z′ = 0}. The set
  P^+ ∩ {z′ = 0} = {|z″| ≤ 2} is convex, so P^+ is connected. The set P^− ∩ {z′ = 0} = {s_κ ≤ |z″|² ≤ 4} is connected if d − k ≥ 2; if d − k = 1 it
  consists of two segments, z″ > 0 and z″ < 0. On P^−, |z″|² ≥ |z′|² + κϑ(|z|²) forces z″ ≠ 0, so for d − k = 1 the sign of z″ separates P^−
  into exactly two components. Every component of P^± contains a point (0, z″) with |z″| = 2, which lies in Σ. So (m_+, m_−) = (1, 1) if k ≤ d − 2
  and (1, 2) if k = d − 1.
- **1 ≤ k ≤ d − 1, LS.** P^−: |z″|² − |z′|² = κϑ(|z|²). With s := |z|² this says |z″|² = (s + κϑ(s))/2 and |z′|² = (s − κϑ(s))/2, which is possible
  iff s ∈ [s_κ, 4]. So P^− is the continuous image of [s_κ, 4] × S^{k−1} × S^{d−k−1} under (s, ω′, ω″) ↦ (|z′|ω′, |z″|ω″). At s = s_κ one has z′ = 0. So all
  points with the same ω″ are joined in P^− to the point (0, s_κ^{1/2}ω″). Hence P^− is connected if S^{d−k−1} is, i.e. if d − k ≥ 2. If d − k = 1
  it has exactly two components, separated by the sign of z″ ≠ 0. All components reach s = 4, i.e. meet Σ. By the symmetry z′ ↔ z″ (k ↔ d − k),
  P^+ is connected if k ≥ 2, and has exactly two components if k = 1, all meeting Σ. So m_+ = 1 + 1{k = 1} and m_− = 1 + 1{k = d − 1}.

With (3.2) this gives the table. ∎

**Lemma 6 (path formula).** *Let u, h ∈ C²(ℝ^d), h > 0 on D, v_θ := u − θh for θ ∈ [0,1], and let*

  *ℰ := {(θ,x) ∈ [0,1]×D : x is a stratified critical point of v_θ at level ℓ}  ("events").*

*Suppose: (i) ℰ is finite and no event has θ ∈ {0,1}; (ii) distinct events have distinct θ; (iii) at every event (θ,x), g = v_θ and x_0 = x
satisfy the hypotheses of Lemma 5 (B) or (I). Let ℰ_k be the set of events with x ∈ D° and ∇²v_θ(x) of index k, and ℰ_∂ the set of events with
x ∈ ∂D. Then*

  *N_⋆(D; u) − N_⋆(D; u − h) ≥ #ℰ_d − #ℰ_{d−1} − 1{⋆=LS}#ℰ_0 − #ℰ_∂,  and  |N_⋆(D; u) − N_⋆(D; u − h)| ≤ #ℰ.*

*Proof.* On intervals without event times the count N_⋆(D; v_θ) is constant by Lemma 1 (v_θ is affine in θ). At an event time θ_i there is exactly
one event (θ_i, x_i), so x_i is the only level-ℓ stratified critical point of v_{θ_i}, and Lemma 5 with g := v_{θ_i} (v_{θ_i ± κ} = g ∓ κh) gives the jump
Δ_i = N_⋆(D; v_{θ_i+κ}) − N_⋆(D; v_{θ_i−κ}). So N_⋆(D; u) − N_⋆(D; u−h) = −Σ_iΔ_i. By the table: Δ = −1 on ℰ_d; Δ ≤ 1 on ℰ_{d−1} and on ℰ_∂; for the level
set Δ = 1 on ℰ_0 and Δ ≤ 0 on ℰ_k for 1 ≤ k ≤ d − 2; for the excursion set Δ = 0 on ℰ_k for 0 ≤ k ≤ d − 2. (For d = 2 the indices d, d−1, 0 are all
the indices.) And |Δ| ≤ 1 always. ∎

## 4. Probabilistic part

**(I1), [S8, Lemma 4.1′].** Under (H′), F has a version with C² paths whose derivatives of order ≤ 2 are locally γ-Hölder for every γ < 1, with
∂^γF(x) = W((∂^γq)(x − ·)) for |γ| ≤ 2; ∂^γq ∈ L² for |γ| ≤ 3; {q̂ ≠ 0} has positive measure; and Cov(F(x), ∇F(x)) is block diagonal,
diag(σ², Λ), and positive definite.

**Lemma 7.** *Assume (H′). (a) For x ≠ y the Gaussian vector (F(x), ∇F(x), F(y), ∇F(y)) is non-degenerate. (b) For every x, ∇²F(x) = −σ^{−2}F(x)Λ + Z_x,
where Z_x is independent of (F(x), ∇F(x)) and has the law of Z.*

*Proof.* (a) By Plancherel, the variance of aF(x) + b·∇F(x) + a′F(y) + b′·∇F(y) is (2π)^{−d}∫|e(ξ)|²|q̂(ξ)|²dξ with
e(ξ) = (a + ib·ξ)e^{ix·ξ} + (a′ + ib′·ξ)e^{iy·ξ}. If it is 0, the real-analytic function e vanishes on the set {q̂ ≠ 0} of positive measure, so e ≡ 0.
On each line ξ = ξ_0 + t(x − y), t ∈ ℝ, after division by e^{iy·ξ}, this is a linear relation between the functions e^{it|x−y|²}, te^{it|x−y|²}, 1, t, which
are linearly independent. So a + ib·ξ_0 = 0 and a′ + ib′·ξ_0 = 0 for all ξ_0, and a = a′ = 0, b = b′ = 0.
(b) By Plancherel, E∂_iF ∂_j∂_kF = −i(2π)^{−d}∫ξ_iξ_jξ_k|q̂(ξ)|²dξ = 0, because |q̂|² is even (q is real) and the integrand is odd and integrable
(|ξ|³ ≤ |ξ|² + |ξ|⁴, and |ξ|q̂, |ξ|²q̂ ∈ L²); and E F∂_j∂_kF = −(2π)^{−d}∫ξ_jξ_k|q̂|² = −Λ_{jk}. So Z_x := ∇²F(x) + σ^{−2}F(x)Λ is uncorrelated with F(x) and ∇F(x), hence independent of
them. Stationarity gives the law. ∎

So, given F(x) = u and ∇F(x) = b (any b), ∇²F(x) has the law of H_u = −(u/σ²)Λ + Z. For u ∈ ℝ, b ∈ ℝ^d, S ∈ Sym_d define

  P_k(u, b, S) := (2π)^{−d/2}(det Λ)^{−1/2} φ_σ(u) e^{−b·Λ^{−1}b/2} E[|det(H_u − S)| 1{ind(H_u − S) = k}],  P_k(u, 0, 0) = p_k(u).

(4.1) *P_k is continuous on ℝ × ℝ^d × Sym_d; in particular p_k is continuous.* Indeed H ↦ |det H|1{ind H = k} is continuous: the index is locally constant
where det H ≠ 0, and the function tends to 0 where det H = 0. It is bounded by ‖H‖^d, and Z has all moments; use dominated convergence.

**(I2), [S3, Lemmas 6.1 and 6.2].** Let O ⊂ ℝ^n be open, K ⊂ O compact and Y : O → ℝ^{n′} a random field with C¹ paths such that Y(x) has a density
bounded by a constant, uniformly in x ∈ O, on the unit ball. (Bul) If n′ > n, then a.s. Y has no zero in K. (ND) If n′ = n and the paths are
locally C^{1,γ} for some γ > 0, then a.s. there is no x ∈ K with Y(x) = 0 and det DY(x) = 0.
(Short proofs. On the event that DY is bounded by M and has Hölder constant ≤ M near K: a zero in K forces |Y| ≤ ε on a ball of volume ≥ c(ε/M)^n, while the
expected volume of {|Y| ≤ ε} is ≤ Cε^{n′}. At a degenerate zero, |Y| ≤ 5ε on a set of volume ≥ c_M ε^{n−1}ε^{1/(1+γ)}, which is ≫ ε^n. Use Markov's
inequality, ε → 0, M → ∞.)

**Parametrizations.** A face f of the cube is parametrized by the identity of its affine hull. The sphere S_R is covered by a number of caps
depending only on d, each a rotation of ω(y) = (y, (R² − |y|²)^{1/2}), |y| ≤ R/2, and ω is defined and smooth on |y| < R/√2, where
I ≤ DωᵀDω ≤ 2I and |D²ω| ≤ C_d/R ≤ C_d. For u ∈ C², ∇(u∘ω)(y) = Dω(y)ᵀ∇u(ω(y)) vanishes iff ∇_{S_R}u(ω(y)) = 0, and then ∇²(u∘ω)(y) is the Hessian of
u|_{S_R} in this chart. In all cases ω denotes the parametrization and m = dim f.

**Lemma 8 (genericity).** *Assume (H′), let h ∈ C³(ℝ^d), h > 0 on D, and v_θ := F − θh. Almost surely the hypotheses (i)–(iii) of Lemma 6 hold for u = F.*

*Proof.* The covariances below do not depend on θ, because h is deterministic. A vector obtained from a non-degenerate Gaussian vector by a surjective
linear map is non-degenerate, and its density is bounded, uniformly on compact sets of parameters, by continuity of the covariance.

1. *Hessians.* For a stratum f with m ≥ 1 let Y_f(θ,y) := (v_θ(ω(y)) − ℓ, ∇_y(v_θ∘ω)(y)) ∈ ℝ^{1+m}, for θ ∈ ℝ and y in the domain of ω, dimension 1 + m. Its
   covariance is that of (F, ∇(F∘ω)) and is non-degenerate ((I1), Dω injective); its paths are locally C^{1,γ} (F ∈ C^{2,γ}_loc, h ∈ C³). By (ND), a.s.
   all zeros of Y_f with θ ∈ [0,1] and ω(y) ∈ closure of f are non-degenerate (for faces of the cube, Y_f is defined on ℝ × aff f). At a zero, the
   first row of DY_f is (−h, 0), so |det DY_f| = h|det ∇²_y(v_θ∘ω)|, and the Hessian of v_θ|_f at x = ω(y) is non-degenerate.
2. *Transversality.* If f ≠ f′ are strata and f lies in the closure of f′ (for the ball: f = S_R, f′ = D°), then dim f′ > dim f = m, and
   (θ,y) ↦ (v_θ(ω(y)) − ℓ, P_{T f′}∇v_θ(ω(y))) maps a (1+m)-dimensional space to ℝ^{1+dim f′}. By (Bul), a.s. it has no zero with θ ∈ [0,1] and
   ω(y) in the closure of f. (For the cube T f′ is constant; for the ball T f′ = ℝ^d.)
3. *End points.* For θ ∈ {0,1} fixed, y ↦ Y_f(θ,y) maps ℝ^m to ℝ^{1+m}: by (Bul), a.s. no zero. For a vertex v, P(v_θ(v) = ℓ) = 0.
4. *Finiteness.* For a vertex v, θ ↦ v_θ(v) is affine with slope −h(v) ≠ 0, so there is at most one event. If there were infinitely many events in a stratum
   f with m ≥ 1, they would accumulate at a point of the compact set {θ ∈ [0,1], ω(y) ∈ closure of f}, a zero of Y_f by continuity. By 1 this zero is
   non-degenerate, hence isolated; a contradiction.
5. *Distinct times.* For strata f_1, f_2 (possibly equal) of dimensions m_1, m_2 ≥ 0 consider
   (θ, y_1, y_2) ↦ (Y_{f_1}(θ,y_1), Y_{f_2}(θ,y_2)) ∈ ℝ^{2+m_1+m_2} on the open set {ω_1(y_1) ≠ ω_2(y_2)}, of dimension 1 + m_1 + m_2 (for a vertex, Y_f(θ) := v_θ(v) − ℓ).
   By Lemma 7(a) it is non-degenerate at each point. By (Bul) on a compact exhaustion of this open set, a.s. it has no zero with θ ∈ [0,1] and
   ω_i(y_i) in the closure of f_i. So two distinct events never have the same θ.

1 and 2 give hypothesis (iii): (I) for x ∈ D°, and (B) for x ∈ ∂D. ∎

**(I3) Kac–Rice formula with marks, [AW09, Theorems 6.2 and 6.4].** Let O ⊂ ℝ^n be open, Z : O → ℝ^n a Gaussian field with C¹ paths, Z(x) non-degenerate for every x,
P(∃x ∈ O: Z(x) = 0, det DZ(x) = 0) = 0. Let M be a random field on O with values in ℝ^p, with a.s. continuous paths, such that for every x ∈ O the family
((Z(y))_{y∈O}, M(x)) is Gaussian, and let G : O × ℝ^p → ℝ be bounded and continuous. Then for every compact K ⊂ O,
E Σ_{x∈K, Z(x)=0}G(x, M(x)) = ∫_K E[|det DZ(x)|G(x, M(x)) | Z(x) = 0] p_{Z(x)}(0) dx.
By monotone convergence the formula holds for indicator functions of open sets in the variable M(x), and with K replaced by O.

**Lemma 9 (first moments).** *Assume (H′), h ∈ C³(ℝ^d), h > 0 on D, B := sup_D(|∇h| + ‖∇²h‖). With ℰ_k, ℰ_∂ as in Lemma 6 for u = F:*

- *(a) E#ℰ_k = ∫_0^1∫_D h(x) P_k(ℓ + θh(x), θ∇h(x), θ∇²h(x)) dx dθ for 0 ≤ k ≤ d;*
- *(b) E#ℰ_∂ ≤ C_0(1 + B)^{d−1}R^{d−1} sup_D h for R ≥ 1, with C_0 = C_0(q, d) independent of ℓ, h and R.*

*Proof.* (a) Apply (I3) with n = d + 1, O = (0,1) × D°, Z(θ,x) := (v_θ(x) − ℓ, ∇v_θ(x)), mark M(θ,x) := ∇²v_θ(x) = ∇²F(x) − θ∇²h(x), and the indicator of the open
set {det M ≠ 0, ind M = k}. The hypotheses hold by (I1) and step 1 in the proof of Lemma 8. At a zero |det DZ| = h(x)|det ∇²v_θ(x)|. The density of Z(θ,x)
at 0 is (2π)^{−d/2}(det Λ)^{−1/2}φ_σ(ℓ + θh)e^{−θ²∇h·Λ^{−1}∇h/2}, because F(x) and ∇F(x) are independent. By Lemma 7(b), given Z(θ,x) = 0, i.e. F(x) = ℓ + θh(x) and
∇F(x) = θ∇h(x), the matrix ∇²v_θ(x) has the law of H_{ℓ+θh(x)} − θ∇²h(x).

(b) *Vertices:* an event at v requires F(v) ∈ [ℓ, ℓ + h(v)], which has probability ≤ (2π)^{−1/2}σ^{−1}h(v). *Strata of dimension 1 ≤ m ≤ d−1:* apply the unmarked formula to
Y_f on (0,1) × {y}. For points y with ω(y) = x put u := ℓ + θh(x) and b := θ∇_y(h∘ω), so |b| ≤ √2 B. The covariance of (F(x), ∇_y(F∘ω)(y)) lies between c I and C I
with constants depending on q, d only, so p_{Y_f}(0) ≤ C exp(−c(u² + |b|²)). Given (F(x), ∇_y(F∘ω)(y)) = (u, b), the entries of ∇²_y(F∘ω)(y) are Gaussian with variances
≤ C and means ≤ C(|u| + |b|) (linear regression), and |∇²_y(h∘ω)| ≤ CB. So E[|det ∇²_y(v_θ∘ω)| | Y_f = 0] ≤ C(1 + |u| + B)^m. Since
(1 + |u| + B)^m e^{−cu²} ≤ C(1 + B)^m, the integrand of the Kac–Rice formula is at most C(1 + B)^m sup_D h. Finally dy ≤ dσ_f (DωᵀDω ≥ I), and the faces of the
cube of dimension m, resp. the sphere, have total measure ≤ C_dR^m ≤ C_dR^{d−1}. ∎

**Lemma 10 (finite means, measurability).** *Under (H′), E N_⋆(D; F) ≤ C R^d with C = C(q, d) independent of ℓ, and E N_⋆(D; F − h) < ∞ for h as in Lemma 9.
N_⋆(D; ·) is locally constant, hence Borel, on the open set Reg ⊂ C²(Ū) of regular functions (U an open ball containing D), and F, F − h ∈ Reg a.s.*

*Proof.* Take h ≡ n ∈ ℕ in Lemmas 6 and 8. A.s., for all n simultaneously, |N_⋆(D; F) − N_⋆(D; F − n)| ≤ #ℰ^{(n)}, and N_⋆(D; F − n) = 0 for n > max_D F − ℓ. So
N_⋆(D; F) ≤ liminf_n #ℰ^{(n)}. By Lemma 9(a), Σ_kE#ℰ_k^{(n)} = |D|∫_ℓ^{ℓ+n}Σ_kp_k(u)du ≤ |D|∫_ℝΣ_kp_k < ∞. In the proof of Lemma 9(b) with B = 0, keep the
factor e^{−cu²}: E#ℰ_∂^{(n)} ≤ CR^{d−1}∫_0^1 n(1 + |ℓ+θn|)^{d−1}e^{−c(ℓ+θn)²}dθ + C ≤ C′R^{d−1}. Fatou's lemma gives the first claim, and then
E N_⋆(D; F − h) ≤ E N_⋆(D; F) + E#ℰ < ∞. If u is regular, m := min_DG_u > 0, and u′ is C¹-close to u, then all u + t(u′ − u) are regular, and Lemma 1 gives
N_⋆(D; u′) = N_⋆(D; u). By step 3 of Lemma 8, F and F − h are regular a.s. ∎

## 5. Theorem A

**Theorem A.** *Assume d ≥ 2 and (H′). Let D be the cube [−R,R]^d or the closed ball of radius R, R ≥ 1, let h ∈ C³(ℝ^d) with h > 0 on D, and
B := sup_D(|∇h| + ‖∇²h‖). For every ℓ ∈ ℝ and ⋆ ∈ {ES, LS},*

  *E N_⋆(D; F) − E N_⋆(D; F − h) ≥ ∫_0^1∫_D h(x)[P_d − P_{d−1} − 1{⋆=LS}P_0](ℓ + θh(x), θ∇h(x), θ∇²h(x)) dx dθ − C_0(1+B)^{d−1}R^{d−1} sup_D h,*

*where C_0 depends only on q and d.*

*Proof.* By Lemma 8 the first inequality of Lemma 6 holds a.s. for u = F. Take expectations (all terms are integrable, Lemmas 9 and 10) and insert Lemma 9. ∎

## 6. P1 — VALID

**Finite R, cube or ball.** Take h ≡ δ > 0 in Theorem A. Then B = 0, N_⋆(D; F − δ) is the count at level ℓ + δ, and
∫_0^1∫_D δ p_k(ℓ + θδ)dx dθ = |D|∫_ℓ^{ℓ+δ}p_k(u)du. So for all ℓ ∈ ℝ, δ > 0, R ≥ 1,

  E N_⋆(D; ℓ) − E N_⋆(D; ℓ+δ) ≥ |D|∫_ℓ^{ℓ+δ}(p_d − p_{d−1} − 1{⋆=LS}p_0)(u)du − C_0R^{d−1}δ.  (6.1)

For the cube |D| = (2R)^d. This is P1 at finite R, with an error uniform in ℓ and δ (the brief allows the larger C(1+|ℓ|+δ)^{d−1}R^{d−1}δ). Since
Σ_{k<d}p_k ≥ p_{d−1} + p_0 for d ≥ 2 (the indices d−1 ≥ 1 and 0 differ), the same holds with p_d − Σ_{k<d}p_k.

**Densities.** Divide (6.1) for the cube by (2R)^d and let R → ∞: ν_⋆(ℓ) − ν_⋆(ℓ+δ) ≥ ∫_ℓ^{ℓ+δ}(p_d − p_{d−1} − 1{⋆=LS}p_0)du. The limits ν_⋆ exist and are finite by
item (9) ([S9, Lemmas 4.1, 4.2]); this also follows from Lemma 10 and superadditivity: Q_{R′} contains ⌊R′/R⌋^d disjoint translates of Q_R, components contained in
disjoint open sets are distinct, so E N_⋆(R′;ℓ) ≥ ⌊R′/R⌋^dE N_⋆(R;ℓ), and (2R)^{−d}E N_⋆(R;ℓ) converges to its supremum over R ≥ 1. ∎

*Remark.* For d ≥ 3 the index-1 points contribute with the favourable sign to the level-set count (J_LS(1) = {−1,0}), so they can be dropped, as P1 does. For
d = 2 they cannot, and P1 subtracts p_1 = p_{d−1}.

## 7. P2 — VALID

Let μ > 0 and M be the smallest and largest eigenvalues of Λ/σ², and κ_Λ := (2π)^{−d/2}(det Λ)^{−1/2}. Let u > 0.

*Lower bound for p_d.* If ‖Z‖ < uμ/2 (operator norm), then H_u ≤ −(uμ/2)I, so ind H_u = d and |det H_u| ≥ (uμ/2)^d. So
p_d(u) ≥ κ_Λφ_σ(u)(uμ/2)^dP(‖Z‖ < uμ/2) ≥ cu^dφ_σ(u) for u ≥ u_0, where P(‖Z‖ < u_0μ/2) ≥ 1/2.

*Upper bound for the other indices.* If ind H_u < d, then H_u is not negative definite, so ‖Z‖ ≥ uμ. By Cauchy–Schwarz and the Gaussian tail
P(‖Z‖ ≥ uμ) ≤ Ce^{−2cu²},
Σ_{k<d}p_k(u) ≤ κ_Λφ_σ(u)(E(uM + ‖Z‖)^{2d})^{1/2}P(‖Z‖ ≥ uμ)^{1/2} ≤ C(1+u)^de^{−cu²}φ_σ(u).

So the continuous function ϖ := p_d − Σ_{k<d}p_k satisfies ϖ(u) ≥ (c/2)u^dφ_σ(u) > 0 for u ≥ ℓ_0, with ℓ_0 = ℓ_0(q) large.

*Consequences for ν_⋆.* For ℓ ≥ ℓ_0 put m_ℓ := min_{[ℓ,ℓ+1]}ϖ > 0. By P1, ν_⋆(ℓ+δ) − ν_⋆(ℓ) ≤ −m_ℓδ for 0 < δ ≤ 1 and both ⋆. So D⁺ν_⋆(ℓ) ≤ −m_ℓ < 0. For ℓ_0 ≤ ℓ < ℓ′,
ν_⋆(ℓ) − ν_⋆(ℓ′) ≥ ∫_ℓ^{ℓ′}ϖ > 0, so ν_⋆ is strictly decreasing on [ℓ_0, ∞). Since −F has the law of F and {−F = −ℓ} = {F = ℓ}, ν_LS is even. For ℓ ≤ −ℓ_0 and
0 < δ ≤ 1, ν_LS(ℓ) − ν_LS(ℓ−δ) = ν_LS(|ℓ|) − ν_LS(|ℓ|+δ) ≥ m_{|ℓ|}δ, so D₋ν_LS(ℓ) ≥ m_{|ℓ|} > 0.

*Finite R.* By (6.1), E N_⋆(D;ℓ) − E N_⋆(D;ℓ+δ) ≥ (m_ℓ|D| − C_0R^{d−1})δ ≥ ½m_ℓ|D|δ for ℓ ≥ ℓ_0, 0 < δ ≤ 1 and R ≥ R_1(ℓ) := max(1, C_dC_0/m_ℓ), for cubes and balls. ∎

These arguments use only that ϖ > 0 on [ℓ, ℓ+1]. If ϖ(ℓ) > 0 at a single level ℓ, the same conclusions hold for 0 < δ ≤ δ(ℓ); in particular
D⁺ν_⋆(ℓ) ≤ −ϖ(ℓ) < 0. (7.1)

## 8. P3 — VALID

Let ‖·‖_F be the Frobenius norm, s² = E‖Z‖_F², t := uμ. Assume u > ℓ_*, i.e. t > 2√2 s and t^{2d} > 2^{d+1}(1 + M/μ)^d(2d−1)!! s^{2d}.

- On {‖Z‖_F < t/2}, H_u ≤ −(t/2)I, so ind H_u = d and |det H_u| ≥ (t/2)^d. By Chebyshev P(‖Z‖_F ≥ t/2) ≤ 4s²/t² ≤ 1/2. So
  E[|det H_u|; ind H_u = d] ≥ 2^{−d−1}t^d.
- On {ind H_u < d}, ‖Z‖ ≥ t, so |det H_u| ≤ (uM + ‖Z‖)^d = (tM/μ + ‖Z‖)^d ≤ (1 + M/μ)^d‖Z‖^d ≤ (1 + M/μ)^dt^{−d}‖Z‖_F^{2d}. So
  E[|det H_u|; ind H_u < d] ≤ (1 + M/μ)^dt^{−d}E‖Z‖_F^{2d}.
- E‖Z‖_F^{2d} ≤ (2d−1)!! s^{2d}: diagonalizing the covariance of Z, ‖Z‖_F² = Σ_iλ_iξ_i² with ξ_i i.i.d. N(0,1), λ_i ≥ 0, Σλ_i = s², and Minkowski's inequality in L^d
  gives (E‖Z‖_F^{2d})^{1/d} ≤ Σλ_i(Eξ_i^{2d})^{1/d} = s²((2d−1)!!)^{1/d}.

So Σ_{k<d}p_k(u) < p_d(u) as soon as (1 + M/μ)^d(2d−1)!! s^{2d}t^{−d} < 2^{−d−1}t^d, which is the assumption. So ϖ > 0 on (ℓ_*, ∞). This is the stated formula for ℓ_*.

*Other conclusions at ℓ > ℓ_*.* The conclusions of P2 at ℓ were derived from ϖ > 0 on [ℓ, ℓ+1] ⊂ (ℓ_*, ∞); those of P4 from D⁺ν_⋆(ℓ) < 0 (or D₋ν_LS > 0); those of P5
(§10) from ϖ(ℓ) > 0. The level-set statements at ℓ < −ℓ_* follow by symmetry.

*Isotropic case.* K(x) = k(|x|²), k(0) = 1. (By (H′) the spectral measure has a finite sixth moment, so K ∈ C⁶ and k is C² at 0.) Then σ = 1, Λ = −∇²K(0) = 2|k′(0)|I,
μ = M = 2|k′(0)|, and ∂_i∂_j∂_k∂_lK(0) = 4k″(0)(δ_ijδ_kl + δ_ikδ_jl + δ_ilδ_jk). So E‖∇²F(0)‖_F² = 4k″(0)Σ_{i,j}(1 + 2δ_ij) = 4d(d+2)k″(0). Since ∇²F(0) = −F(0)Λ + Z with F(0), Z
independent, s² = 4d(d+2)k″(0) − ‖Λ‖_F² = 4(d(d+2)k″(0) − dk′(0)²). Hence s/μ = (d(d+2)k″(0) − dk′(0)²)^{1/2}/|k′(0)|. The second factor is
max(2√2, (2^{2d+1}(2d−1)!!)^{1/(2d)}) = max(2√2, 2(2(2d−1)!!)^{1/(2d)}), and 2(2d−1)!! ≥ 2^d for d ≥ 2 (each factor 3, 5, …, 2d−1 is ≥ 2), so the maximum is the second
entry. This is the stated formula. ∎

Example (numbers only as a check): Bargmann–Fock, k(r) = e^{−r/2}, d = 2: s/μ = √6 and ℓ_* = 2·6^{1/4}·√6 ≈ 7.67.

## 9. P4 — VALID

Item (9) (statement in the problem sheet; [S9, Theorem S(a),(c)]): under (H′) and (RV_d) with 0 < α < min(2,d), at every ℓ at which D⁺ν_⋆(ℓ) < 0, D₊ν_⋆(ℓ) > 0, D⁻ν_⋆(ℓ) < 0 or
D₋ν_⋆(ℓ) > 0 there are c > 0 and R_0 with Var N_⋆(R;ℓ) ≥ cR^{2d−α}L(R) for R ≥ R_0, and under the additional hypotheses of (9) Var N_⋆(R;ℓ) ≍ R^{2d−α}L(R).

- ⋆ = ES, ℓ ≥ ℓ_0, and ⋆ = LS, ℓ ≥ ℓ_0: D⁺ν_⋆(ℓ) < 0 by P2.
- ⋆ = LS, ℓ ≤ −ℓ_0: D₋ν_LS(ℓ) > 0 by P2.
- Components of {F ≤ ℓ} = {−F ≥ −ℓ} in Q_R, ℓ ≤ −ℓ_0: since −F has the law of F, this count has the law of N_ES(R; −ℓ), and −ℓ ≥ ℓ_0.

So P4 follows. It is also contained in P5 (§10), whose proof does not use item (9). ∎

## 10. P5 — VALID for every 0 < α < d

**Theorem B.** *Assume d ≥ 2, (H′) and (RV_d) with 0 < α < d. Let D = D_R be the cube [−R,R]^d or the closed ball of radius R, and suppose that*

  *ϖ_⋆(ℓ) := p_d(ℓ) − p_{d−1}(ℓ) − 1{⋆=LS}p_0(ℓ) > 0.*

*Then there are c > 0 and R_0 with Var N_⋆(D_R; F) ≥ cR^{2d−α}L(R) for R ≥ R_0.*

Since ϖ_⋆ ≥ ϖ and ϖ > 0 on [ℓ_0, ∞) (P2) and on (ℓ_*, ∞) (P3), this gives the lower bound of P5 for ⋆ = ES, LS and ℓ ≥ ℓ_0. The cases LS, ℓ ≤ −ℓ_0, and {F ≤ ℓ}, ℓ ≤ −ℓ_0, follow from
the symmetry F ↔ −F as in §9.

*Proof.* **Step 1 (a variance bound; Hammersley–Chapman–Robbins).** *Let φ ∈ L²(ℝ^d), h := q∗φ ∈ C³. If F and F − h are regular a.s., then
|E N_⋆(D; F − h) − E N_⋆(D; F)| ≤ (Var N_⋆(D; F))^{1/2}(e^{‖φ‖₂²} − 1)^{1/2}.*
Let ρ := exp(−W(φ) − ½‖φ‖₂²), so Eρ = 1 and Eρ² = e^{‖φ‖₂²}. Cameron–Martin formula: EΨ(F − q∗φ) = E[Ψ(F)ρ] for every Borel Ψ ≥ 0 on C²(Ū). For Ψ depending on finitely many values of
derivatives of order ≤ 2, this follows by comparing characteristic functions, since Cov(∂^γF(x), W(φ)) = ⟨(∂^γq)(x−·), φ⟩ = ∂^γ(q∗φ)(x). Such cylinder sets form a π-system
which generates the Borel σ-field of the separable Banach space C²(Ū), so the formula holds for all Borel Ψ ≥ 0. Apply it to Ψ := N_⋆(D; ·)1_Reg (Lemma 10):
E N_⋆(D; F−h) − E N_⋆(D; F) = E[(Ψ(F) − EΨ(F))(ρ − 1)], and use Cauchy–Schwarz (if the variance is infinite there is nothing to prove). (h ∈ C³ because
∂^γ(q∗φ) = (∂^γq)∗φ for |γ| ≤ 3, continuous as ∂^γq, φ ∈ L².)

**Step 2 (the shift).** Fix ψ ∈ C_c^∞({|x| < 1}), ψ ≥ 0, ∫ψ = 1, and put ψ_R := R^{−d}ψ(·/R), q̃(z) := q(−z), σ_R := ‖q̃∗ψ_R‖₂, φ_R := σ_R^{−1}q̃∗ψ_R and
h_R := q∗φ_R = σ_R^{−1}K∗ψ_R. So ‖φ_R‖₂ = 1 and σ_R² = ∬ψ_R(x)ψ_R(y)K(x−y)dxdy, because q∗q̃ = K. Write a_R := R^{−α}L(R).
*Claim. There are 0 < c_1 ≤ C_1 and R_2 such that for R ≥ R_2 and x ∈ D_R: c_1a_R^{1/2} ≤ h_R(x) ≤ C_1a_R^{1/2} and |∂^γh_R(x)| ≤ C_1a_R^{1/2}R^{−|γ|} for |γ| = 1, 2.*

Put τ_R(w) := K(Rw)/a_R and V(w) := |w|^{−α}Θ(w/|w|). Fix η ∈ (0, d − α) and M_0 := √d + 2.

- τ_R(w) → V(w) for every w ≠ 0, by (RV_d) and L(R|w|)/L(R) → 1.
- There are C and R_3 with |τ_R(w)| ≤ C|w|^{−α−η} for 0 < |w| ≤ M_0 and R ≥ R_3. By Potter's theorem [BGT87, Theorem 1.5.6(i)] there is X with
  L(y)/L(x) ≤ 2max((y/x)^η, (x/y)^η) for x, y ≥ X, and we may assume |K(x)| ≤ 2(max Θ)|x|^{−α}L(|x|) for |x| ≥ X. If R|w| ≥ X, then
  |τ_R(w)| ≤ 2(max Θ)|w|^{−α}L(R|w|)/L(R) ≤ 4(max Θ)|w|^{−α}max(|w|^η, |w|^{−η}) ≤ C|w|^{−α−η}. If R|w| < X, then
  |τ_R(w)| ≤ K(0)R^α/L(R) and |w|^{−α−η} ≥ (R/X)^{α+η}, so |τ_R(w)| ≤ K(0)X^{α+η}(R^ηL(R))^{−1}|w|^{−α−η}, and R^ηL(R) → ∞.
- |w|^{−α−η} is locally integrable, because α + η < d. **This is the only place where an upper bound on α is used, and it is α < d.**

By dominated convergence, σ_R²/a_R = ∬ψ(x)ψ(y)τ_R(x−y)dxdy → I := ∬ψ(x)ψ(y)V(x−y)dxdy ∈ (0,∞). For z ∈ ℝ^d with |z| ≤ √d,
a_R^{−1}(K∗ψ_R)(Rz) = ∫τ_R(w)ψ(z−w)dw, and its distance to (V∗ψ)(z) is at most ‖ψ‖_∞∫_{|w|≤M_0}|τ_R − V|dw → 0, uniformly in z. V∗ψ is continuous and positive (V > 0), so
it lies between two positive constants on {|z| ≤ √d}. Finally a_R^{−1}R^{|γ|}∂^γ(K∗ψ_R)(Rz) = ∫τ_R(w)(∂^γψ)(z−w)dw is bounded by
‖∂^γψ‖_∞∫_{|w|≤M_0}C|w|^{−α−η}dw. Since h_R = σ_R^{−1}K∗ψ_R and D_R ⊂ {R z : |z| ≤ √d}, the claim follows. (h_R ∈ C^∞, as K is bounded.)

**Step 3 (conclusion).** Since α > 0, a_R → 0. So sup_{D_R}h_R → 0 and sup_{D_R}(|∇h_R| + ‖∇²h_R‖) → 0, and the arguments (ℓ + θh_R, θ∇h_R, θ∇²h_R) in Theorem A tend to (ℓ, 0, 0) uniformly
in x ∈ D_R and θ ∈ [0,1]. By (4.1), [P_d − P_{d−1} − 1{⋆=LS}P_0] ≥ ½ϖ_⋆(ℓ) at these arguments for R ≥ R_4. Theorem A with h = h_R gives

  E N_⋆(D_R; F) − E N_⋆(D_R; F − h_R) ≥ ½ϖ_⋆(ℓ)c_1a_R^{1/2}|D_R| − 2^{d−1}C_0R^{d−1}C_1a_R^{1/2} ≥ ¼ϖ_⋆(ℓ)c_1a_R^{1/2}|D_R|

for R ≥ R_5, because both terms are proportional to a_R^{1/2} and R^{d−1}/|D_R| = O(1/R). By Step 1 (‖φ_R‖₂ = 1),
Var N_⋆(D_R; F) ≥ (e − 1)^{−1}(¼ϖ_⋆(ℓ)c_1)²|D_R|²a_R ≥ cR^{2d−α}L(R). ∎

**The matching upper bound.** Let q ∈ C⁴ with the decay for |γ| ≤ 4, and let the support of |q̂|²dξ contain a non-empty open set. Then Assumption 1 of [BMM25] holds: (1) F ∈ C³ a.s.
(the proof of (I1) with one more derivative in L²); (2) ∂^γK = (∂^γq)∗q̃ is a convolution of two L² functions, so it tends to 0 at infinity, |γ| ≤ 2; (3) the spectral
measure is a constant times |q̂|²dξ, and its support contains an open set. [BMM25, Theorem 4] gives for every ℓ and R ≥ 1 (their Λ_R is [−R/2,R/2]^d, so our cube is Λ_{2R})
Var N_⋆(R;ℓ) ≤ CR^d∫_{Λ_{4R}}K̃(x)dx, K̃(x) = sup_{|y−x|≤1}|K(y)|. By (RV_d) and the uniform convergence theorem [BGT87, Theorem 1.2.1], K̃(x) ≤ C|x|^{−α}L(|x|) for |x| ≥ r_1,
and K̃ ≤ K(0). By Karamata's theorem [BGT87, Proposition 1.5.8], which needs only d − 1 − α > −1, ∫_{Λ_{4R}}K̃ ≤ C + C∫_{r_1}^{2√dR}t^{d−1−α}L(t)dt ≤ C′R^{d−α}L(R). So
Var N_⋆(R;ℓ) ≤ C″R^{2d−α}L(R) for large R, at every level, for all 0 < α < d. With the lower bound, ≍ holds at the levels of P4. The count of {F ≤ ℓ} is covered by symmetry.

**The example.** q(x) = (1+|x|²)^{−β/2}, d/2 < β < d. All derivatives satisfy |∂^γq(x)| ≤ C_γ(1+|x|)^{−β}. Substituting z = |x|w,
K(x)|x|^{2β−d} = ∫(|x|^{−2} + |e + w|²)^{−β/2}(|x|^{−2} + |w|²)^{−β/2}dw, e = x/|x|, which depends only on |x| and increases to c_{d,β} = ∫|e_1+w|^{−β}|w|^{−β}dw as |x| → ∞. This constant is finite, since β < d
(local singularities) and 2β > d (infinity). So (RV_d) holds with α = 2β − d ∈ (0,d), L ≡ 1, Θ ≡ c_{d,β}. And (1+|x|²)^{−β/2} = Γ(β/2)^{−1}∫_0^∞t^{β/2−1}e^{−t(1+|x|²)}dt, so q̂(ξ) is a.e. equal to
Γ(β/2)^{−1}∫_0^∞t^{β/2−1}e^{−t}(π/t)^{d/2}e^{−|ξ|²/(4t)}dt > 0, and the spectral support is ℝ^d. So Var N_⋆ ≍ R^{2d−α} = R^{3d−2β} at the levels of P4. ∎

**Where α < 2 is used in item (9), and why it is not needed here.** In [S9, §5] α < 2 enters twice.

1. *Step 4: "Rσ_{κR} → ∞", i.e. R^{d−1} = o(R^dσ_{κR}).* There the finite-volume means at the two levels ℓ and ℓ + δ_T are both compared with (2R)^dν_⋆, and each comparison costs the boundary error
   O(R^{d−1}) of the mean-count bounds ([S9, Prop. 4.5]), which does not shrink with the shift δ_T ≍ R^{−α/2}L(R)^{1/2}. For α ≥ 2 it can exceed the main term R^dδ_T.
   Here ν_⋆ is not used. The means of N_⋆(D;F) and N_⋆(D;F−h) are compared directly in the same domain; the boundary contributes only through stratified critical points on ∂D which cross
   the level during the shift, and their expected number is O(R^{d−1} sup h) (Lemma 9(b)). So the boundary term is smaller than the main term by a factor O(1/R), whatever the size of h.
2. *Step 3: bounded C² norms of the shift, via T²σ_T² → ∞.* There ∂^γ(K∗ψ_T) was bounded crudely by K(0)T^{−|γ|}‖∂^γψ‖₁. Regular variation gives the better bound
   O(T^{−|γ|}a_T) in Step 2 above, so ∂^γh_R = O(R^{−|γ|}a_R^{1/2}) → 0 for every α ∈ (0,d).

Also the large parameter κ of [S9] (flatness of the shift) is not needed: Theorem A allows non-constant h, and only c_1a_R^{1/2} ≤ h_R ≤ C_1a_R^{1/2} and small derivatives are used.

## 11. P6 — VALID

Lemmas 1–10 and Theorem A were proved for the closed ball D as well as for the cube. So: (6.1) with |D| = |B(0,R)| is P1 at finite R for the ball; the last paragraph of §7 is the finite-R part of P2 for
the ball; and Theorem B with D_R the ball is the lower bound of P5 for the ball, with |D_R|² ≍ R^{2d}. The components of X_⋆ contained in the open ball B(0,R) are exactly what N_⋆(D;·) counts. ∎

## 12. Imported results and their hypotheses

**(I1) [S8, Lemma 4.1′]** (item (8); verified). *Hypothesis:* (H′), word for word the (H′) of the brief. *Used:* F has a version with C² paths,
∂^γF(x) = W((∂^γq)(x−·)) and ∂^γF locally γ′-Hölder for every γ′ < 1, |γ| ≤ 2; ∂^γq ∈ L² for |γ| ≤ 3; {q̂ ≠ 0} has positive measure;
Cov(F(x), ∇F(x)) ≥ λ_0I with λ_0 > 0 and block diagonal. For the upper bound in P5 the same proof with one more derivative (q ∈ C⁴, ∂^γq ∈ L² for |γ| ≤ 4) gives
C³ paths. The two-point non-degeneracy (Lemma 7(a)) is proved here.

**(I2) [S3, Lemmas 6.1 and 6.2]** (item (3); verified). Statements and short proofs in §4. They involve no property of q. Hypotheses checked in Lemma 8: C¹ (resp. C^{1,γ})
paths and locally bounded densities.

**(I3) Kac–Rice with marks: [AW09]** J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, 2009, Theorems 6.2 and 6.4 (read in the authors' manuscript of the book, and in
arXiv:math/0607041, Theorems 1 and 2, same text). *Theorem 6.2:* Z : U → ℝ^n, U ⊂ ℝ^n open, (i) Z Gaussian, (ii) a.s. C¹, (iii) Z(t) non-degenerate for each t, (iv) P(∃t: Z(t) = u, det Z′(t) = 0) = 0;
then E N_u(Z,B) = ∫_BE[|det Z′(t)| | Z(t) = u]p_{Z(t)}(u)dt for every Borel B ⊂ U. *Theorem 6.4 (weighted roots):* moreover, for each t a field Y^t : W → ℝ^{n′} on a topological space W, with
Y^t(w) measurable in (ω,t,w) and a.s. continuous in (t,w), such that (s,w) ↦ (Z(s), Y^t(w)) is Gaussian for each t, and g : U × C(W,ℝ^{n′}) → ℝ bounded and continuous (uniform convergence on compacts); then for compact I ⊂ U,
E Σ_{t∈I,Z(t)=u}g(t,Y^t) = ∫_IE[|det Z′(t)|g(t,Y^t) | Z(t) = u]p_{Z(t)}(u)dt. *Use:* W a single point and Y^{(θ,x)} := ∇²(F − θh)(x). No joint non-degeneracy of Z and the mark is required, which matters because ∇²F(x) and
F(x) may be linearly dependent. Indicators of open sets by monotone limits. The same use of Theorem 6.4 (index and height as marks) is made in Azaïs–Delmas, arXiv:1911.02300, Appendix A. Checks: (i),(ii) (I1), h ∈ C³; (iii) Cov(F,∇F) > 0; (iv) step 1 of Lemma 8.

**(I4) [BGT87]** Bingham–Goldie–Teugels, *Regular Variation* (quoted as in [S9]; the book itself was not re-read): Theorem 1.2.1 (uniform convergence, L measurable), Proposition 1.3.6(v) (t^ηL(t) → ∞ for η > 0), Theorem 1.5.6(i) (Potter),
Proposition 1.5.8 (Karamata: ∫_X^xt^pL(t)dt ~ x^{p+1}L(x)/(p+1) for p > −1). Used with η < d − α and p = d − 1 − α > −1. "Slowly varying" includes measurability and positivity, as in item (9).

**(I5) [BMM25, Theorem 4]** (arXiv:2303.07823v2). *Hypotheses (Assumption 1):* f stationary centred Gaussian, (1) C³ a.s.; (2) max_{|γ|≤2}|∂^γK(x)| → 0; (3) the support of the spectral measure contains an open set or a scaled sphere. *Statement:* for ℓ ∈ ℝ,
⋆ ∈ {ES, LS} there is c with Var N_⋆(R) ≤ cR^d∫_{Λ_{2R}}K̃(x)dx for R ≥ 1, K̃(x) = sup_{|y−x|≤1}|K(y)|, where N_⋆(R) counts components in Λ_R = [−R/2,R/2]^d not touching the boundary. Checked in §10. Their Corollary 2(1) is the radial case K(x) = |x|^{−β}L(|x|), 0 < β < d.

**(I6) Item (9)** (problem sheet; [S9, Theorem S(a),(c), Lemmas 4.1, 4.2]; verified). Used only in the first proof of P4 and, optionally, for the existence of ν_⋆ (reproved in §6). Its hypotheses are those of P4.

**Stratified Morse lemmas of [BMM25]: not used.** For the record, as read in v2: Lemma 12 (g, h ∈ C²(U), g + th without stratified critical points in the box B at level ℓ for all t ∈ [0,1]; then there is a stratified isotopy and N_⋆(B, g+th, ℓ) is constant) is
contained in Lemma 1 above, which also covers the ball. Lemma 2 (a non-degenerate stratified critical point at level ℓ changes the count by at most one) carries no sign. Its proof discusses the interior case by index, but with the index convention reversed relative
to its display (54): with (54), i = d (not i = 0) is the case where a small ball appears or disappears, and i = d − 1 (not i = 1) is the case where the number of excursion components can change. This does not affect their lemma, but that passage should not be quoted for the signs
needed in P1. The table of Lemma 5 was derived from scratch.

**General facts:** components equal quasi-components in compact Hausdorff spaces; inverse and implicit function theorems; flows of C¹ vector fields; C²(Ū) is separable and its Borel σ-field is generated by evaluations.

## 13. P7 — literature check: correct as far as the searches show, with four corrections of wording

**Versions read (numbering as there):** BMM18 = arXiv:1807.10209v2; BMM20 = arXiv:1905.09759v2; BMM22 = arXiv:1908.10708v2; BMM24 = arXiv:2205.09085v2; BMM25 = arXiv:2303.07823v2; McA26 = arXiv:2601.04002v2; MM25 = arXiv:2501.14707v2; Gayet = arXiv:2104.05276v1;
Azaïs–Delmas = arXiv:1911.02300v3; M. McAuley's thesis *Excursion sets of planar Gaussian fields* (Oxford, 2020); Beliaev–Hegde = arXiv:2602.20434v1. I read the statements and their hypotheses; of the proofs only those of [BMM18, Corollary 1.19], [BMM22, Lemma 3.4], [BMM25, Lemmas 2 and 12] and [Gayet, §2.1–2.2].

### d = 2

1. *Densities in P1.* [BMM18, Theorem 1.9], under their Conditions 1.1: c_ES(ℓ) = ∫_ℓ^∞(p_{m+} − p_{s−}), c_LS(ℓ) = ∫_ℓ^∞(p_{m+} − p_{s−} + p_{s+} − p_{m−}), with p_{m+} = p_2, p_{m−} = p_0, p_{s+} + p_{s−} = p_1. Hence both density inequalities of P1. The conditions hold for every
   field satisfying (H′) (after dividing by σ): C^{2+ν} paths by (I1); ∇²F(0) non-degenerate, since a quadratic form vanishing on a set of positive measure is 0; (F(t)−F(0), ∇F(t), ∇F(0)) non-degenerate by Lemma 7(a). The constants do not depend on the domain (their Remark 1.4).
   **Confirmed for the densities.**
   *Correction 1.* The finite-R inequality of P1 does not follow from Theorem 1.9, nor from Theorems 1.2–1.3, whose errors are O(R) and not proportional to δ. The closest printed statement is [McAuley's thesis, Corollary 2.4.7], quoted as [BMM22, Lemma 3.1 and Remark 3.2]: the increment of the count between
   ℓ_1 < ℓ_2 equals N_{m+} − N_{s−} (plus N_{s+} − N_{m−} for LS) up to 2N_{4-arm} + 4N_{tang}, all counted in the window of levels (N_{tang}: critical points of the field restricted to the boundary; N_{4-arm}: saddles whose four level arms reach the boundary). In mean the four-arm term is only known to be O(R), or, under [BMM22, Assumption 2.6], O(min(o(1)R²δ, R)); neither is O(Rδ). The inequality of P1 at finite R is implicit in the proof (a four-arm saddle changes nothing, and it is one of the saddles counted by p_1), but it is not stated.
2. *P2, isotropic.* [BMM18, Corollary 1.19]: c_ES and c_LS are strictly decreasing for ℓ > √2/λ, λ := −√3K″(0)/√K⁗(0) (κ(x) = K(|x|)); the proof bounds the increment by the integral of an explicit negative function, which gives D⁺ < 0. In the notation of P3, λ = |k′(0)|/k″(0)^{1/2}, and since
   λ² ≤ 2, ℓ_* ≥ 2√2·6^{1/4}·(√2/λ) > 4.4·(√2/λ). So their threshold is better. **Confirmed.** (For non-isotropic planar fields P2 is not stated there; it follows from their Theorem 1.9 and the estimate of §7.)
3. *P4, isotropic.* D⁺ν_⋆(ℓ) < 0 for ℓ > √2/λ by the proof of Corollary 1.19, so item (9) applies. **Confirmed.**
   *Correction 2.* The alternative "(or [BMM22, Theorem 2.7])" needs hypotheses that are not in (9): C³ paths (their Assumption 2.1; (H′) with q ∈ C³ only gives C²), a spectral density ρ bounded below near 0 (Assumption 2.5), and the bound it gives is R²g(1/R), g(r) = inf_{B(2r)}ρ. This is of order
   R^{4−α}L(R) only if ρ(ξ) is at least of order |ξ|^{α−2}L(1/|ξ|) near 0, which does not follow from (RV_2) without a regularity assumption (their Remark 2.10: "up to some regularity assumptions").

### d ≥ 3

4. *P1.* [BMM18, Remark 1.11] says: "We also believe Theorems 1.2, 1.3 and 1.9 could be generalised to higher dimensions, with the analogues of (1.2) and (1.3) still valid once the saddle points defining p_{s+} and p_{s−} are replaced with critical points of index 1 and d − 1 respectively", and that they do not
   pursue this; McAuley's thesis repeats it. **Confirmed.** I found no proof of P1 for d ≥ 3. Closest: [Gayet, Theorem 2.4(4)] (on a closed manifold a critical point can destroy a component only if it has the relevant index 1, i.e. d − 1 for excursion sets) and [Gayet, Corollaries 2.5, 2.7, 4.18, 4.23], which compare
   the number of components at **one** level with the number of extrema, up to a constant times the number of all other critical points. In mean, for excursion sets, this is P1 with δ = ∞ and p_d − Σ_{k<d}p_k (up to boundary terms). The increments are not considered.
5. *P2.* [Gayet, Theorem 1.11] (covariance C⁸, (∇f, ∇²f) non-degenerate, stationary, unit variance, covariance → 0): the density of nodal components satisfies c_Z(u) = (2π)^{−(n+1)/2}(det Λ)^{1/2}H_{n−1}(u)e^{−u²/2}(1 + O(e^{−cu²})).
   *Correction 3.* The brief says that this "does not control its increments". Because the relative error is exponentially small, it does control them down to an exponentially small scale. With m(u) := H_{n−1}(u)e^{−u²/2}, −m′ = H_n(u)e^{−u²/2}, so m(u) − m(u+δ) ≥ c_1min(δu, 1)m(u) for large u, and therefore
   c_Z(u+δ) < c_Z(u) for u ≥ u_0 and all δ ≥ Ce^{−cu²}/u. What it does not give is any information for δ → 0 at a fixed level: neither a sign of D⁺c_Z(u) nor monotonicity, hence neither P2 nor P4. Proposed wording: "which controls its increments only at scales δ ≥ e^{−cℓ²}, not its Dini derivatives".
6. *P4, P5.* No proof of a lower bound cR^{2d−α}L(R) for a field on ℝ^d with d ≥ 3 was found apart from item (9), and none at explicit levels or for 2 ≤ α < d. [BMM25, §1.2.1]: outside the short-range case the existing second-order results "apply only to planar fields". **Confirmed.**
   *Correction 4 (should be mentioned).* (a) [McA26, §1.1] *states* c_1R^{2d−α} ≤ Var ≤ c_2R^{2d−α} for K(x) ~ |x|^{−α} and every α ∈ (0,d), the lower bound under "some condition which should hold for generic ℓ", citing BMM22 and BMM25; the lower bound cited is planar, with α < 2. (b) The lattice analogue of P2 and P5, including
   α ≥ 2, is published: for the Gaussian free field on ℤ^d, d ≥ 3 (α = d − 2, so α ≥ 2 for d ≥ 4), [MM25, Theorem 1.4] gives Var N_R(ℓ) ~ β_{d,1}μ′(ℓ)²R^{d+2} = R^{2d−α} at non-critical levels with μ′(ℓ) ≠ 0, and [MM25, Lemma 4.2] shows μ′(ℓ) ≠ 0 for all |ℓ| ≥ ℓ_0. So "not published for any field on ℝ^d" is right,
   but the phenomenon at high levels is known on ℤ^d.
7. *Upper bound in P5:* known, [BMM25, Theorem 4 and Corollary 2(1)].

**Searches done (Dec 21, 2026).** Four web searches: monotonicity of excursion-set densities in d ≥ 3; variance lower bounds R^{2d−α} for component counts in d ≥ 3 and explicit or high levels; level dependence of the Nazarov–Sodin constant in higher dimensions; older literature (Swerling 1962, Nosko 1969, Hasofer 1976, Adler–Hasofer 1976: first moments at one level). Lists of citing works from a
citation index for BMM18 (18 works), BMM20 (11), BMM22 (16), BMM24 (18), BMM25 (5), Gayet (4), titles screened. Text searches for component counts in Beliaev–Hegde (Poisson limit for high maxima as the level tends to infinity; no increments of component densities), Hirsch–Lachièze-Rey arXiv:2411.11429, arXiv:2501.10226, arXiv:2512.17076, arXiv:2610.37113, arXiv:2610.37240; abstract of
the 2025 Oxford thesis *Geometry of smooth Gaussian fields*. Nothing implies P1, P2, P4 or P5 for d ≥ 3. Not searched: the two main review databases (no access), other theses.

## 14. Attempts to break the claims

1. *Signs of the jumps.* The table of Lemma 5 was derived for every index and d ≥ 2, including components that touch ∂D before or after the critical level (this is the role of K and a in Lemma 4). For the level set and d = 2 the saddles can contribute −1, 0 or +1, so the full p_1 must be subtracted, as P1 does. For d ≥ 3 an index-1 point can only
   merge level-set components when the level increases, which is favourable, so leaving p_1 out of the level-set inequality is right. The local minima contribute +1 to the level-set count and 0 to the excursion-set count: right in P1. The jump table was also tested by exact combinatorial computations (§15, no violation); every value listed in it was
   attained.
2. *Critical points on ∂D.* The count can change by ±1 when the level passes the value at a stratified critical point on a face, an edge, a vertex or the sphere. These events are O(R^{d−1}δ) in mean, and the subtraction −CR^{d−1}δ cannot be dropped. For the excursion sets the boundary jumps are always 0 or +1 (the set {F ≥ t} shrinks as t increases, so a component that touched ∂D can
   detach from it, while a component in D° stays in D°), i.e. they always go in the unfavourable direction. In the simulation of §15 the increments in a cube of side 12.4 are well below the bulk bound.
3. *Two critical points at the same level, periodic fields.* Excluded under (H′) by Lemma 7(a) (absolutely continuous spectrum).
4. *Degenerate situations.* Z may be degenerate (its entries linearly dependent); P2 and P3 use only that Z is Gaussian, and (I3) does not need non-degenerate marks. For s = 0 the formula of P3 would give ℓ_* = 0, which is consistent (H_u is then negative definite for u > 0).
5. *α ≥ 2.* The only constraints on α in §10 are α > 0 (so that sup h_R → 0) and α < d (local integrability of |w|^{−α−η}, and p > −1 in Karamata's theorem). At α = d the scaling σ_R² ~ I·a_R fails (V is not locally integrable), so the range is the natural one. Consistency: 2d − α > d for α < d, the upper bound holds in the same range, and the lattice results of [MM25]
   have the same order for α = d − 2.
6. *Sign of the shift.* In §10 F − h_R raises the level; Theorem A is one-sided, and only a lower bound for E N(F) − E N(F−h_R) is needed. At levels where ϖ_⋆(ℓ) ≤ 0 nothing is claimed.
7. *Θ > 0* is used: it makes h_R > 0 on D_R, which Theorem A requires. For a Θ that changes sign the argument would need a different bump.
8. *P3:* the constant was re-derived; the isotropic and the general formulas agree numerically for d = 2, …, 5.
9. *P4 for excursion sets at ℓ ≤ −ℓ_0* is not claimed in the brief and does not follow: there P1 only gives a negative lower bound.

No counterexample or gap was found in P1–P6.

## 15. Numerics (evidence only, not used in any proof)

One core, `nice -n 10`; code in `code_blind_A/`.

- `jump_table_test.py`: random smooth functions sampled on a grid and interpolated linearly on the Freudenthal triangulation of the box. The components of {f ≥ t} and {f = t} that do not touch the boundary of the box are counted exactly, just below and just above every simple interior critical vertex; the index is read off from the homology of the lower link. Values of Δ (number of
  occurrences):

| d | index | ES | LS |
|---|---|---|---|
| 2 | 2 | −1 (317) | −1 (317) |
| 2 | 1 | 0 (370), +1 (264) | −1 (263), 0 (107), +1 (264) |
| 2 | 0 | 0 (316) | +1 (316) |
| 3 | 3 | −1 (322) | −1 (322) |
| 3 | 2 | 0 (843), +1 (232) | 0 (843), +1 (232) |
| 3 | 1 | 0 (1030) | −1 (197), 0 (833) |
| 3 | 0 | 0 (285) | +1 (285) |
| 4 | 4 | −1 (36) | −1 (36) |
| 4 | 3 | 0 (125), +1 (22) | 0 (125), +1 (22) |
| 4 | 2 | 0 (243) | 0 (243) |
| 4 | 1 | 0 (162) | −1 (25), 0 (137) |
| 4 | 0 | 0 (36) | +1 (36) |

  No violation of the table of Lemma 5. For vertices on the boundary of the box (part (B)) the observed jumps are, for d = 2: ES 0 (1813), +1 (59), LS −1 (55), 0 (1758), +1 (59); for d = 3: ES 0 (3040), +1 (8), LS −1 (11), 0 (3029), +1 (8). So |Δ| ≤ 1, as in (B), and both signs occur for the level set.
- `index_densities.py`: Monte Carlo for E[|det H_u|; ind H_u = k], covariance e^{−x·Bx/2}. The formula for s² is confirmed. p_d − Σ_{k<d}p_k changes sign between u = 1 and 1.5 for d = 2, between 1.5 and 2 for d = 3, and between 2 and 2.5 for d = 4, and is positive at all larger levels tested; ℓ_* = 7.67, 12.21, 17.45. So ℓ_* is a safe but far from sharp threshold.
- `mean_increment_d3.py`: d = 3, covariance e^{−|x|²/2}, 60 samples on a torus of side 19.2. Increments of the density of components (standard errors about 2·10⁻⁴ or less) against the bulk bound of P1: levels 2 → 2.5: 0.00450 against 0.00445 (ES and LS); 2.5 → 3: 0.00356 against 0.00358, i.e. equal within the error; 1.5 → 2: 0.00101 against −0.00029; lower levels: far above the bound. So P1 is nearly sharp at
  high levels. In a cube of side 12.4 inside the torus, without components touching its boundary, the increments are 0.00281 and 0.00241: the boundary term of P1 is real.

## 16. Summary of corrections and log

**Corrections and remarks on the statements.** P1–P6 are correct as stated. Stronger forms obtained here: the error in P1 at finite R is CR^{d−1}δ uniformly in ℓ and δ; P5 (lower bound) and P6 hold at every level ℓ with p_d(ℓ) − p_{d−1}(ℓ) − 1{⋆=LS}p_0(ℓ) > 0; P4 is a special case of P5. P7 needs the four corrections of wording in §13:
(1) for d = 2 only the density inequalities of P1 follow from [BMM18, Theorem 1.9]; (2) the route through [BMM22, Theorem 2.7] needs C³ paths and a pointwise lower bound for the spectral density near 0; (3) [Gayet, Theorem 1.11] controls increments at scales δ ≥ e^{−cℓ²}, but no Dini derivative; (4) the statement in [McA26, §1.1] and the lattice results of [MM25] (which include α ≥ 2 and
all high levels) should be mentioned.

**Log (Pacific time, Dec 21, 2026).**

- 12:32 start; 12:42 reading of the allowed repository files finished; 12:45 first save (proofs of P1–P6).
- 12:46–12:54 literature check for P7, numerics; 12:55 first complete version.
- 12:55–12:59 self-audit of every proof (Lemmas 1–10, Theorems A, B), test of the boundary jumps, versions of the cited papers fixed, wording; 12:59 final version.
