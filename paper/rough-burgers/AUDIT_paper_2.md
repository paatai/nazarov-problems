**Status line (2026-12-07 16:05 UTC): IN PROGRESS — blind derivations of items 9–16 recorded (before reading the paper's proofs); comparison with the paper pending.**

# Paper audit 2 — `paper/rough-burgers/main.tex` (version 1, 2026-12-07)

Auditor: paper auditor 2 (independent of auditor 1; auditor 1's report not read).
Scratch: `/tmp/rbp_audit2/`. Own check code: `paper/rough-burgers/code_audit2/`.

## Duty 1 — Blind checks of items 9–16 (STATUS.md, "Statements beyond the verified list")

Procedure: for each item I read only the statement (STATUS.md wording; for Lemma 7.1, Proposition 8.1 and Corollary 6.2 the
statement in `main.tex`, not the proof), derived it, recorded the derivation below, and only then read the paper's proof.

### 1.0 Blind derivations (written before reading the paper's proofs)

**Item 9 (Remark 5.1(a), Möbius members and Joulin–Denet).** For real a ∈ (−1,1) let I(z) = (z − a)/(1 − az). For |z| = 1,
(1 − I)/(1 + I) = ((1 + a)/(1 − a))·(1 − z)/(1 + z), and (1 − e^{iθ})/(1 + e^{iθ}) = −i tan(θ/2). Hence I(e^{2πix}) = e^{2πix′} with
tan πx′ = ((1 + a)/(1 − a)) tan πx, x′ ∈ (−½, ½) when x ∈ (−½, ½). (With the opposite convention I(z) = (z + a)/(1 + az) the factor is
inverted; the paper must use I(0) = −a for its formula.) The stationary solution of (B) is u = Im q(I*) = V(x′), and that of (kns) is
−V(x′) = U(x′). By Theorem 1.4, C = Re q(−a) − ½ and ∫u = Im q(−a) = 0 (q is real on (−1, 1); q(−a) = 1 − (8/π²) arctan²√a for a ≥ 0),
so ‖u‖₂² = 2C = 1 − (16/π²) arctan²√a → 0 as a → 1.
Joulin–Denet (arXiv:0806.4338, §IV; I downloaded the source to /tmp and compiled it to read the equation numbers): eq. (35) is
φ_x(x) = −(1/π) sign(ξ) log((cosh ξ + 1)/(cosh ξ − 1)), tan(x/2) ≡ A sinh ξ, for −π ≤ x ≤ π, with A ≡ tanh(B_max/2) = sin(πNν)
(their (31)), so 0 < A ≤ 1, and A = 1 (B_max = ∞, 2Nν = 1) is the TFH profile π φ_x = −2 sign(x) log|cot(x/4)|. With A = 1,
sinh ξ = tan(x/2) gives coth(ξ/2) = cot(x/4), hence φ_x^{(1)}(2πy) = U(y) on |y| < ½. For general A, put tan πy′ = tan(πy)/A; then
sinh ξ_A = tan πy′, so φ_x^{(A)}(2πy) = φ_x^{(1)}(2πy′) = U(y′). Comparing, 1/A = (1 + a)/(1 − a): A = (1 − a)/(1 + a) ∈ (0, 1] exactly
for a ∈ [0, 1); a ∈ (−1, 0) gives A > 1, outside JD's range. So the identification, as stated in STATUS.md, is correct
(provided the paper's I has I(0) = −a and the comparison is made for (kns), i.e. with U, or with the sign flip for (B)).

**Item 10 (Remark 4.3, circles of every length).** If u solves (B) on ℝ/ℤ, then u_P(x, t) = u(x/P, t/P) solves (B) on ℝ/Pℤ: each of
∂_t, u∂_x and Λ (homogeneous of degree 1; symbol 2π|k|/P on ℝ/Pℤ) produces a factor 1/P; H̃ is invariant (degree 0). At the level of
(D) this is the change of variables (x, t) = (Py, Ps) in the test function, which maps C_c^∞(ℝ/ℤ × [0, T)) onto
C_c^∞(ℝ/Pℤ × [0, PT)). C([0, T]; L^p) and C([0, T]; H^s) are mapped onto the corresponding spaces on [0, PT]; U_P(x) = U(x/P) satisfies
½U_P² − H̃U_P = ½; the KNS solution is mapped to the KNS solution on ℝ/Pℤ (smooth approximating solutions are mapped to smooth
solutions, or use the characterization in the smooth class). The bound of Theorem 1.3(c) becomes ‖u_KNS,P(t)‖_∞ ≤ P/(2t). So
Theorem 1.3 holds on every circle, with U(x/P) and the bound P/(2t) (the constant changes; the remark must say so or avoid the
constant).

**Item 11 (Remark 6.3).** Per Fourier mode k ≠ 0 the Duhamel operator is f̂(k, ·) ↦ i sgn(k)·(a e^{−aτ}1_{τ>0}) ∗ f̂(k, ·) on L²(0, T),
a = 2π|k|. After the scaling σ = at, it is the Volterra convolution with e^{−σ} on L²(0, L), L = 2π|k|T. For g ≡ 1 on (0, L):
(Kg)(σ) = 1 − e^{−σ}, ‖Kg‖² = ∫_0^L (1 − e^{−σ})² dσ = L − 2(1 − e^{−L}) + (1 − e^{−2L})/2, ‖g‖² = L. So the ratio of the SQUARED norms is
ρ(L) = 1 − 2(1 − e^{−L})/L + (1 − e^{−2L})/(2L) ≥ 1 − 2/L, and the ratio of the norms is √ρ(L) ≥ ρ(L) ≥ 1 − 2/L (L ≥ 2). Both readings of
"ratio" give the bound 1 − 2/L; the remark must say which ratio is meant. Each mode has norm ≤ ‖e^{−σ}‖_{L¹(0,L)} = 1 − e^{−L} < 1,
so the norm 1 is not attained.

**Item 12 (Remark 6.4(c); comment after Corollary 6.2).** By the Oleinik bound S(t)u₀(x + h) − S(t)u₀(x) ≤ h/t and Lemma 2.3,
|S(t)u₀ − ∫u₀| ≤ 1/(2t), so osc S(t)u₀ ≤ 1/t. If osc S(t_n)u₀ ≤ M along t_n → 0, then |S(t_n)u₀ − ∫u₀| ≤ M a.e. (the mean lies between
essinf and esssup), and the L¹ limit u₀ satisfies |u₀ − ∫u₀| ≤ M, so u₀ ∈ L^∞. Hence osc S(t)u₀ → ∞ for u₀ ∉ L^∞. For bounded data,
osc S(t)u₀ ≤ δ₀ by (P4), and along any sequence t_n → 0 a subsequence converges a.e., giving esssup u₀ ≤ liminf esssup S(t_n)u₀ and
essinf u₀ ≥ limsup essinf S(t_n)u₀; so osc S(t)u₀ → δ₀. (Monotonicity of t ↦ osc S(t)u₀ via the semigroup property is not needed.)
VALID as derived; only (P4), (P2), the Oleinik bound (S6) and S(t)u₀ → u₀ in L¹ are used.

**Item 13 (Lemma 7.1).** Reverse time, τ = t₂ − t: ϕ_τ = b̃ϕ_x − Λϕ, ϕ(0) = ψ, a linear nonlocal parabolic equation with coefficient
smooth up to τ = 0 and τ = t₂ − t₁. Galerkin approximations (Fourier modes |k| ≤ N) satisfy, for every m, d/dτ‖∂^mϕ_N‖² ≤ C_m‖ϕ_N‖²_{H^m}
(the top-order term ⟨∂^mϕ, b̃∂^{m+1}ϕ⟩ = −½⟨b̃_x∂^mϕ, ∂^mϕ⟩; P_N is self-adjoint and commutes with ∂_x; the dissipation has the good
sign), uniformly in N. With ∂_τϕ_N bounded in H^{m−1}, a subsequence converges (Arzelà–Ascoli in C([0, τ*]; H^{m−1})) to a solution
with ϕ ∈ C([0, τ*]; H^m) ∩ C¹([0, τ*]; H^{m−1}) for all m; differentiating the equation in τ gives ∂_τ^jϕ ∈ C([0, τ*]; H^m) for all j, m,
with one-sided derivatives at the endpoints, i.e. ϕ ∈ C^∞(𝕋 × [t₁, t₂]) in the paper's sense. (i): at a spatial maximum, ϕ_x = 0 and
Λϕ ≥ 0, so the maximum is non-increasing in τ (Dini derivative argument); same for the minimum. (ii): w = ϕ_x solves
w_τ = b̃w_x + b̃_xw − Λw; at a positive maximum, w_τ ≤ b̃_xw ≤ κw; at a negative minimum, w_τ ≥ b̃_xw ≥ κw; so ‖w(τ)‖_∞ ≤ e^{κτ}‖ψ′‖_∞.
VALID as stated (uniqueness of φ is not claimed and not needed).

**Item 14 (Proposition 8.1).** (a) ⇒ (b): S(t)u₀ satisfies S(t)u₀(x + h) − S(t)u₀(x) ≤ h/t ((S6), the Oleinik estimate of the companion
paper), so κ_ε = 1/ε works on (t₁ + ε, t₂). (b) ⇒ (a): s ↦ v(t₁ + s) is a distributional solution on [0, t₂ − t₁) in
C([0, t₂ − t₁]; L¹) ∩ L^∞ ⊂ L²_loc with datum v(t₁) ∈ L^∞ ⊂ L^p, and (b) is (O) after the shift; Theorem 1.6 gives
v(t₁ + s) = S(s)v(t₁) for all s. VALID (two lines).

**Item 15 (Remark 8.2).** If v ∈ L^∞(𝕋 × (0, T)) ∩ C([0, T]; L¹) is a distributional solution with datum u₀, then v(0) = u₀ (Lemma 2.1(a));
|v(t)| ≤ M a.e. for EVERY t (L¹ limits of a.e.-t bounded slices), so u₀ ∈ L^∞; ‖f − g‖_p^p ≤ (2M)^{p−1}‖f − g‖₁ gives v ∈ C([0, T]; L^p);
so v ∈ 𝒲^b_p(T) for every p ∈ (1, ∞). Uniqueness under Lemma M is either Proposition 1.7 or, more directly, Lemma M itself with t₁ = 0.
VALID.

**Item 16 (§8 evidence (1)).** With u(t) = S(t − t₁)v(t₁): by (P4), osc u(t) ≤ osc v(t₁); so osc u(t) + osc v(t) ≤ osc v(t₁) +
esssup_t osc v(t) =: 4θ < 4 for a.e. t, and Corollary 6.2(a) (choose c(t) = ¼(esssup + essinf of u(t) and v(t)), measurable in t)
gives u = v a.e., hence for all t by continuity in L¹. VALID.

## Duty 2 — Verified core as written

(pending)

## Duty 3 — Wording versus status

(pending)

## Duty 4 — Citations and quotations

(pending)

## Duty 5 — Build and writing rules

(pending)

## Verdict

(pending)
