**Status line (2026-12-07 16:14 UTC): RE-REVIEW ROUND 1 — PASS (paper may be marked final). All requested changes (R1, R2, O1, O3–O9; audit 1's R1, R2, O2, O4, O5) applied correctly; build clean; PDF matches source. Original audit (16:07 UTC): PASS WITH MINOR REVISIONS, items 9–16 all VALID.**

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

### 1.1 Comparison with the paper, and verdicts

| Item | Location | Verdict |
|---|---|---|
| 9 | Remark 5.1(a) | **VALID** |
| 10 | Remark 4.3 | **VALID** |
| 11 | Remark 6.3 | **VALID** |
| 12 | Remark 6.4(c); paragraph after Corollary 6.2 | **VALID** |
| 13 | Lemma 7.1 (written Galerkin proof; endpoint smoothness) | **VALID** |
| 14 | Proposition 8.1 | **VALID** |
| 15 | Remark 8.2 | **VALID** (optional wording O-item below) |
| 16 | §8, evidence item (1) | **VALID** |

**Item 9.** The paper uses I(z) = (z − a)/(1 − az) (so I(0) = −a, matching my convention) and writes e^{2πix} = (1 + iτ)/(1 − iτ),
τ = tan πx; then I(e^{2πix}) = ((1 − a) + i(1 + a)τ)/((1 − a) − i(1 + a)τ), i.e. τ′ = ((1 + a)/(1 − a))τ — correct. The JD comparison:
tan πx = A tan πx′ ⇒ sinh ξ = tan πx′; injectivity of y ↦ 2y/(1 − y²) on (−1, 1) gives tanh(ξ/2) = tan(πx′/2) (both lie in (−1, 1) for
|x′| < ½); (cosh ξ + 1)/(cosh ξ − 1) = coth²(ξ/2); so φ_x = −(2/π) sgn(x′) log|cot(πx′/2)| = −V(x′), and for |x′| < ½ indeed
V(x′) = (2/π) sgn(x′) log|cot(πx′/2)|. Correct, and the same as my derivation. I checked in the JD source (arXiv:0806.4338v1,
`manuscript_vf.tex`, compiled in /tmp to read the numbers): eq. (35) = label `eq:4.10` in §IV, verbatim as the paper renders it
(with X = 2πx); the parameter is A ≡ tanh(B_max/2) = sin(πNν) with 0 ≤ 2Nν ≤ 1 (their (31) and the end of §V), so the range 0 < A ≤ 1
is right; A = 1 is their TFH profile πφ_x = −2 sign(x) log|cot x/4| (stated right after (35), in §IV). JD's equation (1) is
φ_t + ½φ_x² = νφ_xx + I(φ) with I(e^{ikx}) = |k|e^{ikx}, as the paper says (ν = 0: "inviscid"); their §V checks the steady equation
"for x ≠ 0 at least" — the paper's "they checked the equation formally for x ≠ 0" is accurate. Independent numerics
(`code_audit2/audit2_checks.py`, part A): |u_a − V(x′)| ≤ 5·10⁻³⁰ and |−u_a − JD(35)| ≤ 5·10⁻²⁸ for a ∈ {0, .05, .4, .8, .97}, seven
points each, with ξ computed directly from tan(X/2) = A sinh ξ (not through the half-angle step). Part B checks
½u² + H̃u = Re q(−a) − ½ for a = 0.4 and a = −0.3 through Fourier coefficients ((½u²)^(k) = i sgn(k) û(k), k = ±1, 2, 3, 5; residual
≤ 2·10⁻²²; no principal-value integrals), ∫u = 0 = Im q(−a), and ½‖u‖₂² = Re q(−a) − ½ to 12 digits. Caveat: only the arXiv
numbering of JD was checked (the journal version was not accessible); see §4 for the bibliography entry.

**Item 10.** The paper's Remark 4.3 does exactly the change of variables I did, for (kns) on ℝ/Pℤ with (−Δ)^{1/2} of symbol |ξ|,
ξ ∈ (2π/P)ℤ: the three terms acquire P^{−1}, both sides of (D) are multiplied by P (dx dt = P² dy ds; datum term dx = P dy). It claims
only "the non-uniqueness statement ... with the datum U(x/P)" and preservation of L^p/H^s continuity, boundedness for t > 0 and the
KNS weak formulation (I checked the last: d/dt(u_P, φ) = (u, φ̃)_s and the right side scales the same way). It does not claim the
constant 1/(2t) of Theorem 1.3(c) on ℝ/Pℤ (it would be P/(2t)), so nothing is wrong. Remark 6.4(a) uses that the scaling does not
change the values of solutions, so (6.x) with c(t/P) and θ is preserved — correct (the L² stability constant changes, but only
uniqueness is claimed).

**Item 11.** The paper's formula is explicitly for the ratio of SQUARED norms, ‖𝒦f‖²/‖f‖² = 1 − 2(1 − e^{−L})/L + (1 − e^{−2L})/(2L)
≥ 1 − 2/L with L = 2π|k|T — identical to my derivation; ρ_k is defined in the proof of Theorem 1.5 (l. 577). The per-mode bound
1 − e^{−2π|k|T} < 1 (Young) gives "not attained". Numerics (part D): the formula agrees with quadrature to 12 digits (L = 0.5, 2, 10,
100); the discretized per-mode norms 0.263, 0.658, 0.961, 0.9993 lie between √ratio and 1 − e^{−L}. The closing sentence ("does not
show that θ < 1 is necessary; we make no claim about the endpoint θ = 1") is the required non-claim.

**Item 12.** Paragraph after Corollary 6.2: uses (P4) for the upper bound (implicitly, through Corollary 6.2(b)) and a.e.
convergence along subsequences (S1) for the lower semicontinuity — the same argument as mine, stated tersely ("osc S(t)u₀ → δ₀"
needs both halves; the upper half is in Corollary 6.2(b)). Remark 6.4(c): identical to my derivation (mean between essinf and esssup
by (P2), then a.e.-convergent subsequence by (S1)); "→ ∞" follows because every sequence t_j → 0 has unbounded oscillations.
Numerics (part E, coarse pseudo-spectral, evidence only): for u₀ = 0.6 sgn sin 2πx, osc S(t)u₀ = 1.198, 1.176, 0.964, 0.420 at
t = 5·10⁻⁴, 5·10⁻³, 0.05, 0.2 (osc u₀ = 1.2).

**Item 13.** The written proof (time reversal, Galerkin system on |k| ≤ N, H^m energy estimates using that P_N is self-adjoint and
commutes with ∂_x and the identity ∫b̃∂^{m+1}φ∂^mφ = −½∫b̃_x(∂^mφ)², Gronwall uniformly in N, bounds on ∂_sφ^N from the equation,
Arzelà–Ascoli + compact embeddings + diagonal argument, passage to the limit in the integral equation, C¹([0, S]; H^m) for all m,
differentiation of the equation in s for higher time derivatives) is the argument I sketched and is complete. Two small points that
are correct but implicit: (1) φ^N stays in the range of P_N, which is what makes ∫∂^mP_N(F)∂^mφ^N = ∫∂^mF∂^mφ^N; (2) the convergence
P_N(b̃φ^N_x) → b̃φ̃_x in C([0, S]; H^m) uses that (I − P_N) → 0 uniformly on the compact set {b̃φ̃_x(s)} ⊂ H^m. Endpoint smoothness:
C¹([0, S]; H^m) has one-sided derivatives at s = 0, S, and the induction ∂_s^jφ̃ ∈ C¹([0, S]; H^m) uses only b̃ ∈ C^∞(𝕋 × [0, S]); fine.
(i) and (ii) are proved by the Lipschitz-maximum argument (M′(s) = φ̃_s(x_s, s) at points of differentiability), with [Iva26, Lemma 2.2]
for Λφ̃ ≥ 0 at a maximum, and Q ≥ 0 from ∫ϑ = 0. All signs check (at a negative minimum, ϑ_s ≥ b̃_xϑ ≥ −κQ̃).

**Item 14.** Same as my derivation; "Theorem 1.6 with p = 2" is legitimate since v(t₁) ∈ L^∞ ⊂ L².

**Item 15.** Same as my derivation. Two implicit points: |v(t)| ≤ M for every t (not only a.e. t) follows from C([0, T]; L¹), and is
needed for ‖v(t) − v(s)‖_p ≤ (2M)^{1−1/p}‖v(t) − v(s)‖₁^{1/p}; the remark's "since ‖f‖_p ≤ ‖f‖_∞^{1−1/p}‖f‖₁^{1/p}" is applied to
f = v(t) − v(s). Acceptable as is. The sentence "Lemma M assumes continuity in L¹, which is not automatic for bounded distributional
solutions" asserts a negative fact that the paper does not prove; see O-items.

**Item 16.** Same as my derivation; "Corollary 6.2(a) applies" gives equality a.e. in (x, s), and the passage to every t uses the
L¹ continuity of v (hypothesis of Lemma M) and of S(·)v(t₁) — implicit but immediate.

## Duty 2 — Verified core as written

I read Theorems 1.3–1.6, Proposition 1.7 and every proof in §§2–8 line by line (including §2, although items 1–8 are not
assigned to me, because the core uses Lemmas 2.1–2.4).

**§2.** Lemma 2.1 (traces): the mollified ramps are admissible (support in [t₁ + δ/2, t₂ − δ/2], resp. t ≤ δ + 1/n); the limits n → ∞,
δ → 0 are justified by continuity of g, boundedness of φ_t, φ_x, Λφ and v ∈ L²; (c) follows from (b) with ψ(t₂) = 0. Correct. Lemma 2.2:
the expansion leaves λφ̃_t − ½λ²φ̃_y − λΛφ̃, whose integrals give −λ∫φ(·,0); correct. Lemma 2.3: Tonelli on N ⊂ 𝕋 × (0, 1) and the
measure-preserving shear (x, h) ↦ (x + h, h); correct, and its "a.e. h" hypothesis is exactly what the Tonelli step in Theorem 1.6
(Step 0) produces from (O). (P1) = fix F-1, as specified by hostile A. (P2)–(P5) correct ((P3) depends on the hypotheses of
[Iva26, Lemma 2.3] for the non-Lipschitz function s ↦ |s|^{q−2}s, 1 < q < 2 — checked in §4 below). Lemma 2.4: (a) the interpolation
‖u‖₂² ≤ ‖u‖_∞^{2−p}‖u‖_p^p with (P5) is integrable at 0 since 2 − p < 1; the integration by parts on [ε, T₁] and the limit ε → 0 are right;
(b) weak convergence + norms + uniform convexity (Radon–Riesz); (c) the energy identity gives ∫_ε^τ Σ_{k≠0}|k||û|² ≤ ‖u₀‖₂²/(4π), plus
∫|û(0, t)|² ≤ T‖u₀‖₂², giving (T + 1/(4π))‖u₀‖₂². All correct.

**§3 (explicit solution).** Lemma 3.1(a): the Cauchy product (2m + 1) + (2n − 2m − 1) = 2n gives O_n/n; the bounds ½log(2n + 1) ≤ O_n ≤
1 + ½log(2n − 1) by integral comparison; q ∈ H². (b): M(w) = (1 + w)/(1 − w), L = Log∘M = 2 artanh, L odd, z ↦ 1 + (2/π²)L(w)² well
defined and continuous on D̄∖{1}; M(e^{iθ}) = i cot(θ/2); L(e^{iπx}) = (π/2)V(x) + iπ/2; q(e^{2πix}) = 1 + (2/π²)(ℓ² − π²/4 + iπℓ) =
½ + ½V² + iV. I recomputed every step; correct. (c) correct. Lemma 3.2: injectivity via oddness of L; the identity
X′ − Y′²/π² + π²/4 = (σ² + π²/4)(1 − 4τ²/π²) (expanded and checked) gives ψ(𝔻) = P and q(𝔻) = Ω; the boundary bijection and
|q(z)| → ∞ as z → 1 give the homeomorphism (compact → Hausdorff). Correct. Theorem 3.3: (a) the bounds (3.1) from 1 ≤ cot y ≤ 1/y and
cot y ≥ cos(π/4)/y on (0, π/4]; exponential class iff c < π/2; (b) V̂(k) = −(4i/π²) sgn(k) O_{|k|}/|k| and ‖V‖²_{H^s} = (32/π⁴)Σ n^{2s−2}O_n²;
(c) H̃V = 1 − Re q* (from H̃ sin = −cos), so ½V² + H̃V = ½ and ‖V‖₂ = 1; (d) the weak form via (2.1)–(2.2); (e) the jump of 2V(h/2) at
x = −h/2, with the F-2 wording exactly as specified by hostile A. All correct. My numerics (part C): ‖V‖₂² = 1.0000000000000000000,
b₁ = 0.810569469138702 = 8/π², b₂ = (8/π²)(2/3), b₃ = (8/π²)(23/45), b₁₀ — all match (b).

**§4 (non-uniqueness).** Reduction to (B) with u_KNS(t) = −S(t)V (S4, U has mean zero) is right. Theorem 4.1(a): the two half-identities
∫_0^{t₀}(…) = ∫Vφ(t₀) − ∫Vφ(0) and ∫_{t₀}^∞(…) + ∫Vφ(t₀) = 0 add up to (D) with datum V; continuity in L^p (all p, Lemma 2.4(b)) and
H^s (s ∈ (0, ½), (S8)) with matching value V at t₀. (b): g = ∂_x(½w²) − Λw ∈ C([0, T]; H⁻¹), ‖g‖_{H⁻¹} ≤ π‖V‖₄² + 2π‖V‖₂ by (2.3) and (P3)
(I checked (2.3): ‖∂_xf‖²_{H⁻¹} = 4π²Σ_{k≠0}|f̂(k)|²); Lemma 2.1(b) with a time-independent φ gives w(t₂) − w(t₁) = ∫g in H⁻¹, so w ∈
C¹([0, T]; H⁻¹), no singular part at t₀ (fix C-1, in a stronger form), and (w, φ)_t = −½(w², φ_x) − (w, Λφ) for every t: this is KNS's
Definition (sign checked against u_t = uu_x − Λu). (c): ‖S(t)V‖_∞ ≤ 1/(2t) by (P5) since ∫V = 0; distinctness since V ∉ L^∞. The last
assertion via (S4), (S7). Proof of Theorem 1.3: correct. My numerics (part E, coarse pseudo-spectral from the datum V on 2048 points;
evidence only): ‖S(t)V‖_∞ = 0.886, 0.569, 0.205, 0.042, 0.0018 at t = 0.05, 0.1, 0.25, 0.5, 1 — far below 1/(2t), and in agreement with
hostile A's table (0.569, 0.042, 0.0018 at t = 0.1, 0.5, 1). Remark 4.2: (i) C-2 applied, but see R1 (the sentence "The whole family
{u^{t₀}} is excluded …" is literally false for u⁰ = u_KNS, which lies in 𝒲^b_p(T) and ℰ(T)); (ii) C-3 applied; the BMO bound
(1/r)∫_0^r V ≥ (2/π)(log(√2/(πr)) + 1) recomputed from (3.1) — correct (for r ≤ ½). Remark 4.3: see item 10.

**§5 (inner functions).** (i) ⇔ (i′) ⇔ (ii): correct (including C = ½‖u‖₂² and u ∈ L⁴). (ii) ⇒ (iii): Ĝ*(k) = 0 for k < 0 (since
(H̃u)^(k) = iû(k) for k < 0), G* ∈ ∂Ω a.e., Poisson + Cauchy–Schwarz give G(𝔻) ⊂ Ω̄, open mapping + convexity give G(𝔻) ⊂ Ω, and the
boundary homeomorphism of Lemma 3.2 makes q⁻¹∘G inner. (iii) ⇒ (ii): (H5) (item 6; I checked it: |F|² ≤ P[|F*|²], h∘ω harmonic, mean
value, Harnack) gives q∘I ∈ H²; nontangential limits; (H4) gives C = Re q(I(0)) − ½ and ∫u = Im q(I(0)). Bounded ⇒ constant: the
harmonic measure h = P[1_J] of an arc around 1 and the null sets {I* = ζ₀}; correct. All as in the verified Proposition 3 (blind A used
Löwner's lemma; the paper's harmonic-measure argument is an equivalent, self-contained route).

**§6.** Lemma 6.1 (weak ODE with initial term): the extension to H¹ test functions, ψ = e^Bχ, and the du Bois-Reymond step are correct.
Theorem 1.5: c ∈ L²(0, T) (|c| ≤ ‖a(·, t)‖₂ + θ); the mode-k identity (signs of φ_x = −2πikφ, Λφ = 2π|k|φ checked); the drift contributes a
unimodular factor; Young with ‖ρ_k‖_{L¹(0,T)} = 1 − e^{−2π|k|T} ≤ 1; Minkowski in ℓ²(L²); (1 − θ)‖w‖ ≤ T^{1/2}‖w₀‖₂. Correct. Corollary 6.2:
measurability of esssup_x via L^j norms; c = ¼(m + M); (b) has δ ∈ [δ₀, 4 − δ₀) (hostile B's F1). Remark 6.3: hostile B's F2 and blind B's
correction (no claim at θ = 1; "cannot be relaxed" removed) applied. Remark 6.4(c): F5 applied (the bound is the sharper 1/t from (P5)).
**No θ = 1 claim anywhere** (grep for "theta=1", "\theta\le1", "theta = 1": only the non-claim in Remark 6.3).

**§7.** Lemma 7.1: item 13. Theorem 1.6: Step 0 (v(0) = u₀ via Lemma 2.1(a) — hostile B's F3 — and boundedness for t > ε via
Lemma 2.3); Step 1 (duality identity with a = ½(u + v), one-sided bound with κ = max(κ_ε, 1/ε)); Step 2 (extension by zero keeps the
one-sided bound because κh ≥ 0; mollification gives a^μ_x ≤ κ; the error term ‖w‖_∞‖a − a^μ‖_{L¹}e^{κ(τ−ε)}‖ψ′‖_∞ → 0 as μ → 0 with ε
fixed; the first term ≤ ‖w(ε)‖₁‖ψ‖_∞ by Lemma 7.1(i)); Step 3 (ε → 0). Correct, and the same argument as constructor A's Theorem 5 with
F3. Remark 7.2(c) = F7.

**§8.** Proposition 8.1 (item 14), Proposition 1.7 (Lemma 2.1(a),(c), Lemma M on [ε, T], L¹-contraction (S1) and semigroup (S2),
ε → 0; F3 applied; no 𝒲^∞ clause — F4), Remark 8.2 (item 15), evidence (1) (item 16), (2) from Theorem 1.4 and Remark 5.1(b), (3)–(4)
marked heuristic; F6: Lemma M is stated without any entropy reformulation. Correct.

**Code (`code/`).** `check_rough_burgers.py` rerun with OMP/OPENBLAS/MKL_NUM_THREADS=1 (Python 3, mpmath), output to /tmp: about 2 s,
byte-identical to the stored `check_rough_burgers.txt` (`cmp`), 42 lines ending in "ok", "all checks passed (42 checks)". I read the
script: H̃ is computed as a symmetric principal-value integral with the singular points as breakpoints, and the JD check computes ξ
directly from tan(X/2) = A sinh ξ, so the checks are not circular. My independent checks (`code_audit2/audit2_checks.py`, 8 KB,
single-threaded; parts A–E cited above) agree with the paper everywhere.

**Fixes from `AUDIT.md` — all applied:** F-1 ((P1)), F-2 (Theorem 3.3(e)), C-1 (Theorem 4.1(b)), C-2 (Remark 4.2(i); wording slip R1),
C-3 (Remark 4.2(ii)), L-1 (§1.4, see duty 3), hostile B's F1 (Corollary 6.2(b)), F2 (Remark 6.3), F3 (Step 0 of Theorem 1.6, proof of
Proposition 1.7), F4 (no 𝒲^∞ clause; Remark 8.2 instead), F5 (Remark 6.4(c)), F6 (Lemma M stated plainly), F7 (Remark 7.2(c)); blind B's
θ = 1 point (Remark 6.3 non-claim).

## Duty 3 — Wording versus status

I compared the abstract, §1 (statements, Table 1, §1.4), all remarks, §8 and §9 with the status table in STATUS.md (VERIFIED /
BEYOND / heuristic) and with what I verified above.

- **No θ = 1 claim.** Theorem 1.5, Corollary 6.2 and Table 1 have θ < 1 (osc u + osc v ≤ 4θ < 4); Remark 6.3 ends with the explicit
  non-claim. The abstract's "whose sum stays within distance less than 2 of a function of time" is correct when "distance" means the
  L^∞ distance (‖u + v − 2c‖_∞ < 2 is the same as θ < 1); a reader could take it pointwise, which would include the unverified endpoint
  (|u + v − 2c| < 2 a.e. with essential supremum 2). O1 removes the ambiguity.
- **Abstract.** Every sentence matches a verified statement: Theorem 1.3 (non-uniqueness in C([0,T]; L^p), all p, and for KNS weak
  solutions), Theorem 1.3(a) (U ∈ L^p, p < ∞, U ∈ H^s, s < ½, identity (1.5)), Theorem 1.3(c) (bounded for t > 0; the family u^{t₀}),
  Lemmas 3.1–3.2 (conformal map), Theorem 1.4 (inner functions; bounded stationary solutions constant), Theorems 1.5 and 1.6,
  Proposition 1.7 with Lemma M open, energy class open. It does not claim U as new. (It does not mention the formal flame-front origin
  of U either; §1.4 does. Optional O7.)
- **§1.1–§1.3.** The KNS statements (Theorems 3.1, 3.2, 2.8, 5.3; the two quotes; Kiselev's item 2) are accurate (duty 4). Theorem 1.3's
  final sentence (pairwise distinct restrictions for 0 ≤ t₀ ≤ T) is proved. "The constant 1 in θ < 1 is the exact L² norm of the
  critical Duhamel operator" is Remark 6.3 (item 11, VALID). Lemma M is labelled "open" and "which we have not been able to prove";
  the equivalence with a one-sided bound is Proposition 8.1 (item 14). Proposition 1.7 is stated conditionally.
- **Table 1.** Each row matches its reference. "no" in the row for 𝒲_p(T), C([0,T]; H^s) and KNS weak solutions means failure for some
  datum (U), not for every datum; the paragraph after the table and Problem 9.4 say so (bounded or smooth data open). The KNS
  Theorem 2.8 row states its extra hypothesis (data in H^s, s > ½). The open rows are open.
- **Paragraph after Table 1.** "The counterexample … lies outside 𝒲^b_p(T) and outside ℰ(T): for t₀ > 0 the solution u^{t₀} is unbounded
  on (0, t₀] …" — correct as phrased (the members with t₀ > 0 are outside; u⁰ is the KNS solution itself). Remark 4.2(i) says the same
  thing incorrectly ("The whole family {u^{t₀}} is excluded"): R1.
- **§1.4.** Credits for U/V are accurate and complete (TFH 1985 as an integral; JD 2008 closed form, formal check for x ≠ 0, family
  (35)); the paper says these works give no proof and do not consider the Cauchy problem (true of JD as far as I read it). q is credited
  to Ma–Minda and Rønning. Novelty is phrased "As far as we can tell, … are new" and "Theorem 1.5 is elementary; we did not find it in
  the literature" — as required. Theorem 1.6 is not called new; it is described as "a statement of this kind" relative to AA's Remark
  3.1 — fair. **One overstatement:** "At the critical order λ = 1 a stationary discontinuity must have infinite one-sided limits
  (Remark 3.4)" is stated as a fact, but Remark 3.4 is titled "heuristic", ends with "We do not use this remark", and STATUS.md lists
  it as "heuristic, marked, not used". Theorem 1.4 alone does not give it: it excludes bounded non-constant stationary solutions,
  not a finite jump of a stationary solution that is unbounded elsewhere. R2.
- **Remarks.** Remark 3.4 and §8 evidence items (3), (4) are marked heuristic. Remark 4.2(ii)–(iii), 4.3, 5.1, 6.3, 6.4, 7.2, 8.2:
  wording matches what is proved (items 9–15). Remark 8.2's "which is not automatic for bounded distributional solutions" states a
  negative fact that the paper does not prove (O4).
- **§8 literature paragraph.** Accurate and carefully hedged: AA's sentence is quoted verbatim, read as concerning strong classes, and
  the paper says it found no proof of Lemma M in the cited works; DDL "only the abstract".
- **§9.** Problems 9.1–9.4 are precise and consistent with Table 1: 9.1 (Lemma M / uniqueness in 𝒲^b_p(T)), 9.2 (energy class), 9.3
  (bounded, large oscillation; with and without continuity in time; equivalent to Lemma M with t₁ = 0 for L¹-continuous solutions,
  since S(·)u₀ is itself a bounded solution), 9.4 (bounded or smooth datum; density). The closing sentence on [KNS, Theorem 2.8] is an
  honest "not examined".
- **Writing.** No internal labels (V1/A1, "hostile", "constructor", item numbers) appear in the paper; the paper's own numbering is used
  throughout.

## Duty 4 — Citations and quotations

Sources used (all outside the repository except the git-ignored `data/`): `data/src/P046/main.tex` and `data/pdf/P046.txt` (KNS arXiv
v1); arXiv sources downloaded to `/tmp/rbp_audit2/`: 0806.4338 (JD), 1009.0540 (Kiselev), 0907.3695v3 (AA, compiled to read the
numbering); the companion `paper/burgers-continuity/main.tex`, compiled in `/tmp/rbp_audit2/comp/` to read its numbers.

**KNS quotes and locations.** All four quotes are verbatim (TeX → rendered text):
- introduction, TeX l. 305–310, on p. 4 of the arXiv PDF ("Section~\ref{rough}" renders as "Section 5"); correct;
- Remark 2, TeX l. 2065–2069, p. 31 of the arXiv PDF, immediately after Theorem 5.3 (and after Remark 1); correct;
- the Definition, TeX l. 215–222 (the cited range 215–229 in STATUS.md includes the following "Note that…"), p. 2, with
  (1) and (2) as in the PDF; correct;
- Theorem 5.3 with (95)–(97), "(79)" and "(85)", TeX l. 2036–2056, p. 31; correct. The weak-plus-norm argument quoted as
  "[KNS, p. 31]" in Lemma 2.4(b) is on p. 31 ("uniform concavity of the space L^p … weak convergence and convergence of norms imply
  convergence in the norm sense").
- KNS Theorems 1.2, 2.8, 3.1, 3.2 (PDF pp. 3, 9, 12): the paper's descriptions (conditional uniqueness for data in H^s, s > 3/2 − 2α
  = ½, in C([0,T], L²) ∩ L^{3/(2δ)}([0,T], H^δ), δ ∈ (½, 1]; global solution in C([0,∞), H^s) for s > ½, real analytic for t > 0) match.
- Not checked by me: the journal page "p. 237" and the journal equation numbers (80), (96)–(98) (no access to the journal PDF in
  this run). The journal page range 211–240 is consistent with Crossref (see below).

**Kiselev's survey** (arXiv:1009.0540, TeX l. 1614, §"Conclusions and some open problems"): "2. Prove or disprove uniqueness of
solutions to Burgers or SQG equation with rough ($L^p$) initial data." — verbatim as quoted in §1.1.

**Companion paper [Iva26]** (compiled aux): Lemma 2.2 = `lem:kernel` (Λf(x₀) ≥ 0 at a maximum, f ∈ C²), Lemma 2.3 = `lem:positivity`
(∫φ(w)Λw ≥ 0 for w ∈ C² and ANY non-decreasing φ — so its use in (P3) with s ↦ |s|^{q−2}s, 1 < q < 2, is legitimate), Definition 2.4
= `def:smooth`, Lemma 2.6 = `lem:smooth`, Lemma 4.1 = `lem:limit` (with the uniqueness clause used for (P1)), Proposition 4.2(a)–(f)
= `prop:S`, Remark 4.3 = `rem:uniqueness`, Lemma 4.4(ii) = `lem:rough`(ii), Theorem 8.2(d) = `thm:main`(d) = Theorem A. Each of
(S1)–(S8) restates the cited item faithfully (I compared them clause by clause; (S5) combines Prop. 4.2(f) with the smoothness
sentence of Remark 4.3, as cited). The bibliography entry reproduces the companion's title and uses the required author form.

**Alibaud–Andreianov** (arXiv:0907.3695v3, compiled; numbering within sections, separate counters): Theorem 1.1 (λ ∈ (0, 1), data in
L^∞(ℝ), non-uniqueness of weak solutions), Definition 2.2 (weak solutions, u ∈ L^∞(ℝ⁺ × ℝ) — "bounded by definition" is right),
Proposition 3.1 (Oleinik inequality ∂_xu(t) ≤ 1/t for the entropy solution, u₀ ∈ L^∞), Remark 3.1 ("we think that the Oleĭnik
inequality gives a necessary and sufficient condition for a weak solution to be an entropy solution"), Proposition 5.2 (bounded
stationary weak solution violating ∂_xv ≤ 1/c for every c) with (5.3) = `v-traces` in its proof (averages over (0, h), (−h, 0) tend to
±1). The introduction sentence quoted in §8 is verbatim, and [24], [15], [27], [12] are indeed KiNaSh08, DoDuLi09, MiWu08, ChCz08 in
the compiled v3 bibliography; it follows the DGV sentence for λ > 1, as the paper says ("after recalling this result"). The
introduction's "we focus on the range of exponent λ ∈ (0, 1)" is consistent with the paper's §1.4.

**Flame-front credits (§1.4, Remark 5.1(a)).** In the JD source, §IV: "P(B) = (1/(π²ν)) log coth(|B|/4) obtained by TFH *via* Fourier
transformations" (their eq. (32) = `eq:4.7`), the slope as the integral (34) of cot((x − iB)/2) against P(B), and "the TFH solution,
eq. (32), has πφ_x = −2 sign(x) log|cot x/4|" right after (35); §V: "To show they do, for x ≠ 0 at least, …". So the paper's sentences
"Thual, Frisch and Hénon obtained the slope of the steady periodic front of maximal amplitude as an integral against an explicit pole
density", "Joulin and Denet [JD, Section IV] gave its closed form … they checked the equation formally for x ≠ 0, and they found a
one-parameter family of such profiles [JD, eq. (35)]" are accurate. I checked πφ_x = −2 sgn(x) log|cot(x/4)| = πU(x/2π) on both
half-periods, and the reduction "(½s²)_x = I(s), after x ↦ 2πx the stationary form of (kns)" (with u(y) = s(2πy): uu_y − Λu =
2π[(½s²)_x − I(s)](2πy)). Not checked by me: the TFH equation number (4.22) (the publisher page returns 403 and the HAL copy is behind
a bot challenge, which I did not try to get around); the paper relies on hostile A's reading of the scan, and JD's description agrees
with the content attributed to TFH. The journal (PRE) equation numbering of JD was not checked either (see O3).

**Other cited results.**
- [MM92], [Røn93]: q(z) = 1 + (2/π²)(log((1 + √z)/(1 − √z)))² = 1 + (8/π²)(artanh√z)² is the Riemann map of 𝔻 onto
  {Re w > |w − 1|} = {X > ½ + ½Y²} = Ω used by Ma–Minda (uniformly convex functions) and Rønning (parabolic starlike functions);
  the paper's description is correct (standard; I did not re-read the two papers).
- [Ali07]: "entropy solutions are unique" — this is how AA's introduction describes [Ali07] (well-posedness of entropy solutions in
  the L^∞ framework); consistent.
- [DGV03]: "for λ > 1 bounded weak solutions are unique". AA's introduction says that for λ > 1 "the notion of weak solution (i.e. a
  solution in the sense of distributions …) is sufficient to ensure the uniqueness and stability result, see … [DrGaVo03]". I could
  not open DGV (publisher bot check) and did not check which notion of solution DGV use; the sentence agrees with AA's account (O8).
- [CdR15]: arXiv:1403.2349 abstract: "… replace the Kruzkov-type entropy inequalities by an Oleinik-type estimate and prove uniqueness
  via a nonlocal adjoint problem" — matches "A nonlocal adjoint problem was used in a uniqueness proof for the Ostrovsky–Hunter
  equation".
- [CC10]: Crossref abstract: "show existence of smooth solutions given any initial datum in L²(ℝ^N)" — matches §1.4 and §8.
- [MW09]: arXiv:0805.3465 abstract: global well-posedness of u_t + uu_x + Λu = 0 in Ḃ^{1/p}_{p,1}(ℝ), 1 ≤ p < ∞ — consistent with
  "well-posedness … in strong classes" and "uniqueness within its Besov solution class".
- [DDL09]: not checked (not on arXiv as far as the arXiv API shows; the journal site was unreachable from this environment). The paper
  states openly that only the abstract was checked.
- [Ole57]: duality method — standard attribution; [Dur70]: Hardy-space facts (H1)–(H5), chapters 1–2, no theorem numbers.

**Bibliographic data (Crossref, queried 2026-12-07).** All sixteen entries agree with Crossref or with the publisher/arXiv metadata:

| Entry | Crossref / source | Paper |
|---|---|---|
| AA10 | AIHP C 27(4) 997–1016 (2010), 10.1016/j.anihpc.2010.01.008 | same; + arXiv:0907.3695v3 |
| Ali07 | J. Evol. Equ. 7(1) 145–175 (online 2006, vol. 2007) | same |
| CC10 | AIHP C 27(2) 471–501 (2010) | same |
| CdR15 | J. Math. Anal. Appl. 423(1) 162–190 (2015) | same (issue not given; fine) |
| DDL09 | Indiana Univ. Math. J. 58(2) 807–822 (2009) | same |
| DGV03 | J. Evol. Equ. 3(3) 499–521 (2003) | same |
| JD08 | Phys. Rev. E 78(1) 016315 (2008); Crossref title without the leading "The"; arXiv title with it | arXiv title; fine |
| Kis10 | Math. Model. Nat. Phenom. 5(4) 225–255 (2010) | same |
| KNS08 | Dyn. PDE 5(3) 211–240 (2008) | same |
| MM92 | Ann. Polon. Math. 57(2) 165–175 (1992) | same |
| MW09 | J. Differential Equations 247(6) 1673–1693 (2009) | same |
| Røn93 | Proc. AMS 118(1) 189– (1993) (Crossref gives first page only; 189–196 is standard) | same |
| TFH85 | J. Physique 46(9) 1485–1494 (1985) | same |
| Ole57 | Uspekhi Mat. Nauk 12 no. 3(75) 3–73; AMS Transl. (2) 26 (1963) 95–172 (not in Crossref; standard data) | same |
| Dur70 | Theory of H^p spaces, Pure Appl. Math. 38, 1970 (book; publisher omitted in the paper) | acceptable |
| Iva26 | companion (`paper/burgers-continuity`) title verbatim | same |

Not checked by me: the KNS journal page "p. 237" and the journal equation numbers (80), (96)–(98) (STATUS.md says they were read from
the journal PDF). STATUS.md also says that (85) is shifted by one in the journal version, but the sentence in §1.1 lists only
(79) and (95)–(97) (see O2).

## Duty 5 — Build and writing rules

- Three `pdflatex -interaction=nonstopmode -halt-on-error` passes on a copy in `/tmp/rbp_audit2/build/` (TeX Live 2023): exit 0 each;
  the final log has no warnings, no undefined references or citations, no overfull or underfull boxes (only the package banner line
  of `infwarerr` matches "warning"). 18 pages.
- The committed `main.pdf` (15:40:41 UTC, 3 s after `main.tex`) matches the source: `pdftotext -layout` of the committed PDF and of my
  build are identical (empty diff); same page count.
- PDF metadata: Title as in `\title`; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; Subject and Keywords empty.
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` exactly; no affiliation, address or e-mail.
- The last line before `\begin{thebibliography}` (l. 729, under `\subsection*{Acknowledgments}`) is exactly
  "This work was done with Grok Bot and Cursor agents." A case-insensitive whole-word grep of `main.tex` for company, lab, product and
  agent names (openai, anthropic, google, deepmind, meta, microsoft, xai, grok, cursor, claude, gpt, chatgpt, gemini, llama, copilot,
  mistral, nvidia, amazon, apple, ibm, facebook, twitter, agent(s), bot(s), AI, LLM(s)), plus "language model", "artificial
  intelligence" and "@", finds only that line.
- The companion paper is cited in the required form "Curated by Paata Ivanisvili, …, companion paper, 2026".
- The PDF Info dictionary still has the engine key `/PTEX.Fullbanner` ("This is pdfTeX, Version 3.141592653-2.6-1.40.25 (TeX Live
  2023/Debian) …"). This names no company and does not break the Creator/Producer rule; the companion paper removes it with
  `\pdfsuppressptexinfo=-1` (O6, optional, as in earlier audits in this project).
- No internal labels (constructor/hostile/blind, fix numbers, target or problem codes, file paths) occur in the rendered text; the
  only matches of such patterns are the LaTeX label names `eq:F1`, `eq:F2`, which are not printed.

## Verdict

**PASS WITH MINOR REVISIONS.**

The mathematics is correct as written. Items 9–16 are all VALID (blind derivations agree with the paper), and the verified core
(Theorems 1.3–1.6, Proposition 1.7, §§2–8) matches `constructor_A.md` with every fix of `AUDIT.md` (F-1, F-2, C-1, C-2, C-3, L-1;
hostile B's F1–F7; blind B's θ = 1 point). The code reproduces its stored output exactly. Quotations and theorem numbers are correct,
the bibliographic data agree with Crossref, the build is clean, and the writing rules hold. Two sentences need a wording change.

### Required changes

- **R1 (Remark 4.2(i), `main.tex` l. 505).** The sentence "The whole family {u^{t₀}} is excluded …" is literally false: u⁰ = u_KNS lies in
  𝒲^b_p(T) and in ℰ(T) (the same paragraph says u⁰ ∈ ℰ(T)). Replace
  `The whole family $\{u^{t_0}\}$ is excluded by the condition $u\in L^\infty(\T\times(\eps,T))$ for every $\eps>0$, that is, by $\W^b_p(T)$: for $t_0>0$, $u^{t_0}$ is unbounded on $(0,t_0]$. It is also excluded by the energy class:`
  with
  `All members $u^{t_0}$ with $t_0>0$ are excluded by the condition $u\in L^\infty(\T\times(\eps,T))$ for every $\eps>0$, that is, by $\W^b_p(T)$: for $t_0>0$, $u^{t_0}$ is unbounded on $(0,t_0]$. They are also excluded by the energy class:`
- **R2 (§1.4, `main.tex` l. 221).** A heuristic is stated as a fact. Replace
  `At the critical order $\lambda=1$ a stationary discontinuity must have infinite one-sided limits (Remark~\ref{rem:heuristic}), and by`
  with
  `At the critical order $\lambda=1$ a heuristic computation (Remark~\ref{rem:heuristic}) indicates that a stationary jump discontinuity must have infinite one-sided limits, and by`

### Optional changes

- **O1 (abstract, l. 48).** `whose sum stays within distance less than $2$ of a function of time` → `whose sum stays within uniform
  distance less than $2$ of a function of time` (rules out a pointwise reading, which would include the unverified endpoint θ = 1).
- **O2 (§1.1, l. 56).** STATUS.md says (85) is also shifted in the journal version. If the journal PDF confirms it, write
  `the equations (79), (85) and (95)--(97) cited below are numbered (80), (86) and (96)--(98)`.
- **O3 (bibliography, [JD08]).** Append `(equation numbers cited from the arXiv version)`, as for [AA10]; eqs. (32), (35) were checked in
  arXiv:0806.4338 only (or check the PRE numbering).
- **O4 (Remark 8.2, l. 695).** `which is not automatic for bounded distributional solutions` asserts a negative fact that is not proved.
  Suggested: `which we cannot derive from the definition for bounded distributional solutions (the definition gives weak continuity in $L^2$ after correction on a null set of times)`.
- **O5 (paragraph after Corollary 6.2, l. 602).** Make the upper bound explicit: `since $\osc S(t)u_0\le\delta_0$ by (P4) and every sequence $t_j\to0$ has a subsequence …`.
- **O6 (PDF).** Add `\pdfsuppressptexinfo=-1` as the first line (as in the companion paper) to remove `/PTEX.Fullbanner`.
- **O7 (abstract).** Credit the formal origin of U, e.g. `The function $U(x)=\frac2\pi\log\tan\frac{\pi x}2$, $0<x<1$, which appears at a formal level in flame-front theory, lies in every …`.
- **O8 (§1.4 l. 221 and §8 l. 706).** `For $\lambda>1$ bounded weak solutions are unique \cite{DGV}` → add `(see the introduction of \cite{AA})`;
  STATUS.md records only bibliographic data for [DGV] (copied from the companion paper), and I could not open it, so the sentence
  rests on AA's account.
- **O9 (Remark 8.2, l. 695).** Add that ‖v(t)‖_∞ ≤ ‖v‖_{L^∞(𝕋×(0,T))} for every t (by continuity in L¹), which the interpolation
  argument for v ∈ C([0, T]; L^p) uses.

## Re-review (round 1)

Checked 2026-12-07, 16:12–16:14 UTC. Inputs: `REVISIONS.md`; `diff /tmp/rbp_main_before_rev.tex main.tex`. The pre-revision file is
byte-identical to the version I audited (`git show caf67e3:…/main.tex`), and the working `main.tex`/`main.pdf` equal HEAD (ac752e2),
with the md5 sums stated in `REVISIONS.md` (87c6befd…, a5513437…). The diff has exactly the 11 hunks listed in `REVISIONS.md` and
nothing else. `code/` is unchanged (`git diff caf67e3 HEAD` touches only main.tex, main.pdf, STATUS.md, REVISIONS.md and
AUDIT_paper_1.md). Line numbers below are those of the revised file (all shifted by +1 because of the new first line).

### (1) My requests

| Request | Revised location | Result |
|---|---|---|
| R1 | Remark 4.2(i), l. 506 | Applied verbatim ("All members $u^{t_0}$ with $t_0>0$ are excluded … They are also excluded by the energy class: …"). The paragraph is now literally true: u⁰ = u_KNS ∈ 𝒲^b_p(T) ∩ ℰ(T), and the rest of the paragraph is unchanged. |
| R2 | §1.4, l. 222 | Applied, merged with audit 1's R1: "a heuristic computation (Remark 3.4) indicates that a stationary jump discontinuity must have infinite one-sided limits, and by Theorem 1.4 non-constant stationary solutions in $L^2$ are unbounded". Correct: Remark 3.4 is heuristic, and Theorem 1.4 is stated for real u ∈ L²(𝕋), with "every bounded u satisfying (i) is constant". |
| O1 | abstract, l. 49 | Applied ("within uniform distance less than 2"). |
| O3 | bibliography [JD08], l. 759 | Applied: "(equation and section numbers cited from the arXiv version)". Accurate for all three JD citations: Section IV (closed form), Section V (formal check) and eq. (35) refer to the arXiv numbering (revtex, sections I–V as in the source). |
| O4 + O9 | Remark 8.2, l. 696 | Applied. Both new statements are correct. ‖v(t)‖_∞ ≤ ‖v‖_∞ holds for every t ∈ [0, T]: the slice bound holds for a.e. t, and L¹ limits of slices bounded by M are bounded by M (a.e.-convergent subsequence). Weak L² continuity after correction on a null set of times also holds. Testing (D) with ψ(t)χ(x) shows that t ↦ (v(t), χ) has a Lipschitz representative with value (u₀, χ) at 0, since its derivative ½(v², χ′) − (v, Λχ) is bounded. With a countable dense set of χ and ‖v(t)‖₂ ≤ M this gives a representative in C_w([0, T]; L²). |
| O5 | after Corollary 6.2, l. 603 | Applied ("since osc S(t)u₀ ≤ δ₀ by (P4) and every sequence …"). |
| O6 | l. 1 | Applied (`\pdfsuppressptexinfo=-1`); `/PTEX.Fullbanner` is gone from the committed PDF. |
| O7 | abstract, l. 49 | Applied ("which appears at a formal level in flame-front theory"). Consistent with §1.4. |
| O8 | §1.4, l. 222; §8, l. 707 | Applied at both places. (In §8 the parenthesis is followed by "The introduction of [AA] states, after recalling this result: …", a harmless repetition.) |

O2 was applied as audit 1's R2; see (2).

### (2) Audit 1's changes

- **R1** (§1.4, l. 222; merged with my R2): correct, see above. Audit 1's addition "in $L^2$" makes the reference to Theorem 1.4
  exact.
- **R2** (§1.1, l. 57): "(79), (85) and (95)–(97) cited below are numbered (80), (86) and (96)–(98)". This was "not checked" in my
  first report. I have now checked it against the journal text extract `/tmp/kns_journal.txt` (Dyn. PDE 5(3), 211–240). There (80)
  is u_t = uu_x − (−Δ)^{1/2}u, (86) is the definition of F, Theorem 5.3 carries (96)–(98), and it ends "Here F is defined in (86)."
  at the foot of p. 236. Remark 2 ("Another interesting open question …") is on p. 237, so the paper's "p. 237 of the journal version"
  is also confirmed. Correct.
- **O2** (§1.4, l. 220): "they checked the equation formally for $x\ne0$ [JD, Section V]". Correct: in the JD source the sentence
  "To show they do, for x ≠ 0 at least, …" is in §V ("Flame speed from continuous pole-density"), not in §IV.
- **O4** (§8, l. 707): "the conditional uniqueness theorem stated in Section 1.1". Correct, since §1.1 paraphrases KNS Theorem 2.8 rather
  than quoting it.
- **O5** = my O6: see above. Audit 1's O1 (mean zero in the abstract) was not applied. That is acceptable: it was optional, the
  abstract mirrors the wording of KNS's Theorem 5.3, and §1.1 states the mean-zero convention and the Galilean reduction.
- None of the changes introduces an error, an overclaim or a θ = 1 statement. The only occurrence of the endpoint is still the
  non-claim in Remark 6.3 (l. 614).

### (3) Build, PDF, metadata

- Three `pdflatex -interaction=nonstopmode -halt-on-error` passes on a copy in `/tmp/rbp_audit2/build_r1/`: exit 0 each; the final log
  has no warnings (the only match is the `infwarerr` package banner), no undefined references or citations, and no overfull or
  underfull boxes. 18 pages, 476 670 bytes (same size as the committed PDF).
- `pdftotext -layout` of the committed `main.pdf` and of my build are identical. The PDFs differ only in bytes (time stamps and ID). I
  read all eleven revised passages in the rendered text, and all are typeset correctly.
- Metadata: Title unchanged; Author "Curated by Paata Ivanisvili"; Creator, Producer, Subject and Keywords empty; no
  `/PTEX.Fullbanner`. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` unchanged (l. 43). "This work was done with an AI assistant Bot and
  an AI assistant agents." is still the last line before `\begin{thebibliography}` (l. 730). The whole-word name grep finds only that line, and
  there are no internal labels.

### Verdict (round 1)

**PASS.** All requested changes (my R1, R2, O1, O3–O9; audit 1's R1, R2, O2, O4, O5) are applied correctly and introduce no error.
The build is clean, the committed PDF matches the source, and the metadata, author line and acknowledgment are as required. No
remaining required changes. The paper may be marked final.
