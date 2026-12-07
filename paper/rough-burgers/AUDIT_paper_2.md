**Status line (2026-12-07 16:02 UTC): IN PROGRESS — duty 1 done (items 9–16 all VALID); duty 2 done (proofs correct; one wording slip R1; code rerun identical); duty 5 done; duty 4 in progress; duty 3 pending.**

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

**Fixes from `AUDIT.md` — all applied:** F-1 ((P1)), F-2 (Theorem 3.3(e)), C-1 (Theorem 4.1(b)), C-2 (Remark 4.2(i); wording slip R1),
C-3 (Remark 4.2(ii)), L-1 (§1.4, see duty 3), hostile B's F1 (Corollary 6.2(b)), F2 (Remark 6.3), F3 (Step 0 of Theorem 1.6, proof of
Proposition 1.7), F4 (no 𝒲^∞ clause; Remark 8.2 instead), F5 (Remark 6.4(c)), F6 (Lemma M stated plainly), F7 (Remark 7.2(c)); blind B's
θ = 1 point (Remark 6.3 non-claim).

## Duty 3 — Wording versus status

(pending)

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

(continued below)

## Duty 5 — Build and writing rules

- Three `pdflatex -interaction=nonstopmode -halt-on-error` passes on a copy in `/tmp/rbp_audit2/build/` (TeX Live 2023): exit 0 each;
  the final log has no warnings, no undefined references or citations, no overfull or underfull boxes (only the package banner line
  of `infwarerr` matches "warning"). 18 pages.
- The committed `main.pdf` (15:40:41 UTC, 3 s after `main.tex`) matches the source: `pdftotext -layout` of the committed PDF and of my
  build are identical (empty diff); same page count.
- PDF metadata: Title as in `\title`; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; Subject and Keywords empty.
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` exactly; no affiliation, address or e-mail.
- The last line before `\begin{thebibliography}` (l. 729, under `\subsection*{Acknowledgments}`) is exactly
  "This work was done with Grok Bot and Cursor agents." A case-insensitive grep of `main.tex` for company, lab, product and agent
  names (openai, anthropic, google, deepmind, meta, microsoft, xai, grok, cursor, claude, gpt, gemini, llama, copilot, mistral, agent,
  "language model", LLM, AI, bot) finds only that line.
- The companion paper is cited in the required form "Curated by Paata Ivanisvili, …, companion paper, 2026".

## Verdict

(pending)
