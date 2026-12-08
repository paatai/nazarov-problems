STATUS (2026-12-08, blind reconstruction level 1, COMPLETE): H1 VALID, H2 VALID, H3 VALID (independent proof, with the
constant K = 77.47 < K_0 = 90.45), H4 VALID (better constant π β^{−2}; the H^p constant must depend on p, because a p-uniform
bound is equivalent to an H^∞ bound), H5 VALID as stated (no lower bound of better order than 1/β found; only a constant-factor
improvement 1.144/β, and systems of polynomials of degree < k always admit solutions of norm ≤ √k/β). Not compared with
`constructor_A.md` (reading it is forbidden by the task file); notes for the coordinator's comparison are in §7.

# Blind reconstruction — target hinf-large (problem N140), level 1

Read: `targets/ROLES.md`, `blind_statements.md`, `NOTE.md` §§1–5 only, `paper/large-spaces/main.tex`, and Nazarov's published
paper (archived AMS-TeX file `coe.tex`, read from `/tmp`; Part 2 proof, src L375–442, and Part 3 "From boundedness to
continuity", src L621–709). Not read: `constructor_A.md`, `code_A/`, NOTE §6, any audit file. Level 1: only the statements H1–H5
(with their constants) were used; the constants c_1 = φ(1), c_2 suggested the functional Φ below, but every step is my own.

## Verdict table

| Claim | Verdict | Key idea of the proof below |
|---|---|---|
| H3 | **VALID** | Maximize over sign vertices x = (ε_j a_j) the functional Ψ_N(x) = min over anti-analytic polynomials h of degree ≤ N of ∫Φ(Σx_jψ_j + h), Φ(w) = φ(\|w\|), φ' = arctan. At the minimizer u, F = ∇Φ(u) has \|F\| < π/2 and F̂(−m) = 0 for 1 ≤ m ≤ N. The Bang gap is bounded below by weak duality with the test function F − τ ε_k f O, where f is extremal for ψ_k and O is outer with \|O\| = min(1, λ/\|u\|), λ = 8c_2/(e‖ψ_k‖_*²). This gives ε_k Re⟨F, ψ_k⟩ ≥ a_k‖ψ_k‖_*⁴/K with K = 77.47 ≤ K_0. Then N → ∞ (weak* limit, which is analytic). |
| H1 | **VALID** | H3 together with (N_β); rescale by K/β⁴: ‖F‖_∞ ≤ (π/2)K β^{−4} ≈ 121.7 β^{−4} < 142.09 β^{−4}. |
| H2 | **VALID** | Finite systems: dilation F(rz). Infinite systems: Nazarov's averaging trick (his Part 3), with the dual problem over the H^∞ ball replaced by maximization over convex hulls of finitely many dilated near-maximizers (compact subsets of A). These are compared with the truncated problem through Dini's theorem and 1-strong concavity. Any C > (π/2)Kβ^{−4} works, hence any C > (π/2)K_0β^{−4}. |
| H4 | **VALID** (reading: the H^p constant depends on p) | Complex L^∞ by Nazarov's sign maximization with Φ on ℂ: ‖G‖_∞ ≤ π β^{−2}. Then F = P_+G gives ‖F‖_{(H¹)*} ≤ π β^{−2}, Garsia norm sup_z(∫\|F − F(z)\|²P_z)^{1/2} ≤ πβ^{−2} and \|F(0)\| ≤ πβ^{−2} (BMOA), and ‖F‖_{H^p} ≤ π β^{−2}/sin(π/p) ≤ (p/2)π β^{−2} for 2 ≤ p < ∞. A p-uniform bound 3πβ^{−2}, even with F depending on p, would imply C(β) ≤ 3πβ^{−2} (weak limit as p → ∞), which is not proved. |
| H5 | **VALID** (as stated) | C(β) ≥ 1/β from the one-function system ψ = β·1. The H² transfer of Nazarov's example, ψ_j = (2/m)^{1/2}(cos θ_j + sin θ_j z), is solved by (1+iz)/√2, of norm √2, although β ≍ m^{−1/2}. More generally, any system of polynomials of degree < k has solutions of norm ≤ √k/β (Ball's complex plank theorem), so no two-dimensional mechanism transfers. A better order than 1/β: **not found** (only 1.144/β, from Schur's inequality); open as far as I can tell. |

Constants (computed with 20-digit arithmetic, `mpmath`): c_1 = π/4 − ½log 2 = 0.438825, c_2 = 1/(2c_1) = 1.139407,
8c_2²/e = 3.820794, τ_max := e/(32c_2²) = 0.065431, ϑ := tan²τ_max = 0.0042935,
**K := 16(1 + 8c_2²/e)/(1 − ϑ) = 77.4653**, K_R := K/2 = 38.7327, (π/2)K = 121.682; for comparison K_0 = 90.4547, (π/2)K_0 = 142.086.

---------------------------------------------------------------------------------------------------------------------

## 0. Conventions and standing facts

**0.1 Pairing, frequencies, gradients.** ⟨u, v⟩ = ∫u v̄ dm is linear in u and conjugate-linear in v; Re⟨u, v⟩ = Re⟨v, u⟩ =
∫Re(u v̄) dm is the real inner product of L²(𝕋) ≅ L²(𝕋; ℝ²). û(n) = ∫u z̄ⁿ dm. If h ∈ L² has ĥ(n) = 0 for all n ≥ 0 and f ∈ H²,
then ⟨h, f⟩ = Σ_n ĥ(n)\overline{f̂(n)} = 0. For a C¹ function Θ: ℂ → ℝ we identify ∇Θ with the complex number ∂_xΘ + i∂_yΘ, so
that d/dt Θ(w + tv)|_{t=0} = Re(∇Θ(w) v̄).

**0.2 What is used from (B_ℝ).** Only: (i) ‖ψ_j‖_2 ≤ 1 (take c = e_j); (ii) for **real** x ∈ ℓ²(J) the series
g_x := Σ_j x_jψ_j converges in L² (Cauchy criterion) and ‖g_x‖_2 ≤ ‖x‖_2, ‖g_x − g_y‖_2 ≤ ‖x − y‖_2. Complex coefficients are
never used. The sesquilinear pairing enters only through Re⟨F, ψ_k⟩, which is the derivative of the functionals below along the
real coordinate x_k; at the end |⟨F, ψ_k⟩| ≥ |Re⟨F, ψ_k⟩|.

**0.3 The dual norm and the duality H^∞ = (L¹/H¹_0)*.** |⟨f, ψ⟩| ≤ ‖f‖_∞‖ψ‖_1 gives ‖ψ‖_* ≤ ‖ψ‖_1 ≤ ‖ψ‖_2. H^∞ = {f ∈ L^∞ :
∫f z^m dm = 0, m ≥ 1} is the annihilator of H¹_0 in L^∞ = (L¹)* for the bilinear pairing (f, k) ↦ ∫fk dm, hence weak* closed, and
H^∞ = (L¹/H¹_0)* isometrically (so ‖ψ‖_* = dist_{L¹}(ψ̄, H¹_0)). Consequences used below:
(a) *Attainment.* For R > 0 the closed ball R·B_{H^∞} is weak* compact (Banach–Alaoglu) and, L¹ being separable, weak* metrizable;
f ↦ ⟨f, ψ⟩ = ∫f ψ̄ dm is weak* continuous for ψ ∈ L² ⊂ L¹. Hence for ψ ∈ L² there is f ∈ H^∞ with ‖f‖_∞ ≤ 1 and
⟨f, ψ⟩ = ‖ψ‖_* (multiply a maximizer by a unimodular constant).
(b) *Limits.* If F_n ∈ L^∞, ‖F_n‖_∞ ≤ R and F̂_n(−m) = 0 for 1 ≤ m ≤ N_n with N_n → ∞, then a subsequence converges weak* to some
F ∈ L^∞ with ‖F‖_∞ ≤ R and F̂(−m) = lim F̂_n(−m) = 0 for every m ≥ 1, i.e. F ∈ H^∞; moreover ⟨F_n, ψ⟩ → ⟨F, ψ⟩ for every ψ ∈ L².

**0.4 Outer functions** (J. B. Garnett, *Bounded Analytic Functions*, Ch. II §4). If w: 𝕋 → (0, 1] is measurable and
log w ∈ L¹, then O(z) := exp ∫ ((ζ + z)/(ζ − z)) log w(ζ) dm(ζ) is in H^∞, |O(z)| = exp(P[log w](z)) ≤ 1 on 𝔻, its boundary
function satisfies |O| = w a.e., and O(0) = exp ∫log w dm ∈ (0, 1]. Since O ∈ H², ∫O dm = Ô(0) = O(0).

**0.5 The function Φ and its conjugate.** For r ≥ 0 let
  φ(r) = r arctan r − ½ log(1 + r²) = ∫_0^r arctan t dt = r² ∫_0^1 (1 − s)/(1 + r²s²) ds,
so φ(0) = 0, φ' = arctan, φ'' = 1/(1 + r²) ∈ (0, 1], and φ(r) ≤ r²/2. Let Φ(w) = φ(|w|), w ∈ ℂ. By the last formula φ(r) is a
smooth function of r², so Φ ∈ C^∞(ℝ²). Further:
- ∇Φ(w) = arctan(|w|)·w/|w| (= 0 at w = 0), so |∇Φ(w)| = arctan|w| < π/2 and Φ is (π/2)-Lipschitz.
- The Hessian of Φ at w ≠ 0 has eigenvalues φ''(r) = 1/(1 + r²) (radial) and φ'(r)/r = arctan(r)/r (tangential), r = |w|. Since
  d/dr[arctan r − r/(1 + r²)] = 2r²/(1 + r²)² ≥ 0, we get arctan(r)/r ≥ 1/(1 + r²). Hence ⟨∇²Φ(w)v, v⟩ ≥ |v|²/(1 + |w|²) and Φ is
  strictly convex.
- *Conjugate.* Φ*(ζ) := sup_w [Re(w ζ̄) − Φ(w)] = φ*(|ζ|) with φ*(ρ) = sup_{r ≥ 0}[rρ − φ(r)]. For ρ < π/2 the supremum is attained
  at r = tan ρ and φ*(ρ) = ρ tan ρ − φ(tan ρ) = ½ log(1 + tan²ρ) = −log cos ρ. For ρ ≥ π/2, rρ − φ(r) ≥ rπ/2 − r arctan r +
  ½log(1 + r²) ≥ ½log(1 + r²) → ∞, so Φ*(ζ) = +∞. Thus Φ* = −log cos|·| on the open disc D := {|ζ| < π/2}, Φ* = +∞ off D, Φ* ≥ 0,
  and Φ* is convex and lower semicontinuous on ℂ (a supremum of affine functions). On D, Φ* is C^∞ (−log cos ρ is an even
  analytic function of ρ on (−π/2, π/2)), with ∇Φ*(ζ) = tan(|ζ|)·ζ/|ζ|. So ∇Φ: ℂ → D is a bijection with inverse ∇Φ*.
- *Fenchel–Young.* Re(w ζ̄) ≤ Φ(w) + Φ*(ζ) for all w, ζ, with equality if ζ = ∇Φ(w). For ζ = ∇Φ(w): Φ*(ζ) = −log cos(arctan|w|) =
  ½ log(1 + |w|²) ≤ |w|²/2.
- *Hessian of Φ*.* At ζ ∈ D, ρ = |ζ|, its eigenvalues are sec²ρ (radial) and tan(ρ)/ρ (tangential; = 1 at ρ = 0). Since
  sin ρ cos ρ ≤ ρ ≤ tan ρ, we have 1 ≤ tan(ρ)/ρ ≤ sec²ρ. Hence I ≤ ∇²Φ*(ζ) ≤ sec²(|ζ|)·I on D, and sec² is increasing on [0, π/2).
- *(Φ-a) Bregman bound.* For ζ ∈ D and η ∈ ℂ with |ζ| + |η| < π/2 the segment [ζ, ζ + η] lies in D, and Taylor's formula with
  integral remainder gives
  0 ≤ D*(ζ + η, ζ) := Φ*(ζ + η) − Φ*(ζ) − Re(∇Φ*(ζ) η̄) = ∫_0^1 (1 − t)⟨∇²Φ*(ζ + tη)η, η⟩ dt ≤ ½|η|² sec²(|ζ| + |η|).
- *(Φ-b) 1-strong convexity.* For ζ_0, ζ_1 ∈ ℂ and t ∈ [0, 1]:
  Φ*((1 − t)ζ_0 + tζ_1) ≤ (1 − t)Φ*(ζ_0) + tΦ*(ζ_1) − ½t(1 − t)|ζ_0 − ζ_1|²
  (trivial if ζ_0 or ζ_1 ∉ D; on D it follows from ∇²Φ* ≥ I).

**0.6 Elementary inequalities.**
- (E1) φ(r) ≥ c_1 min(r, r²) for r ≥ 0, c_1 = φ(1) = π/4 − ½log 2. Proof: φ(r)/r² = ∫_0^1(1 − s)/(1 + r²s²)ds is nonincreasing,
  so φ(r) ≥ φ(1)r² for r ≤ 1. φ is convex with φ(0) = 0, so φ(r)/r is nondecreasing and φ(r) ≥ φ(1)r for r ≥ 1.
  Consequence: φ(r) ≥ c_1(r − 1) for all r ≥ 0.
- (E2) tan(sx) ≤ s·tan x for s ∈ [0, 1], x ∈ [0, π/2) (tan is convex on [0, π/2) with tan 0 = 0). In particular tan(x)/x is
  nondecreasing, so tan x ≤ (tan τ_max/τ_max)·x ≤ 1.0015x for 0 ≤ x ≤ τ_max.
- (E3) Let r ≥ 0 and δ ∈ [0, π/2) with r tan δ < 1. Then cos(arctan r + δ) = (cos δ − r sin δ)/√(1 + r²) > 0 and
  arctan r + δ ∈ [0, π), so arctan r + δ < π/2 and sec²(arctan r + δ) = (1 + r²)/(cos δ − r sin δ)². If r tan δ ≤ ½, then
  cos δ − r sin δ = cos δ(1 − r tan δ) ≥ ½cos δ, hence sec²(arctan r + δ) ≤ 4(1 + r²)/cos²δ.
- (E4) log y ≤ y/e for y > 0; 1 − e^{−s} ≤ s for s ≥ 0.

---------------------------------------------------------------------------------------------------------------------

## 1. H3 (and H1)

**Theorem 1 (H3 with K = 77.47).** Let ψ_j ∈ H² (j ∈ J) satisfy (B_ℝ), and let a_j ≥ 0 with Σ_j a_j² ≤ 1. Then there is
F* ∈ H^∞ with ‖F*‖_∞ ≤ π/2 and
  |⟨F*, ψ_j⟩| ≥ a_j‖ψ_j‖_*⁴ / K   for every j ∈ J,   K = 16(1 + 8c_2²/e)/(1 − ϑ) = 77.4653 < K_0.
In particular H3 holds as stated (with K_0).

### 1.1 The truncated problem

Fix N ≥ 1 and let V_N := span_ℂ{z̄, z̄², …, z̄^N}. For g ∈ H² put I_g(h) := ∫Φ(g + h) dm (h ∈ V_N) and
  𝓕_N(g) := inf_{h ∈ V_N} I_g(h).
For f ∈ L^∞ put 𝓓(g, f) := Re⟨g, f⟩ − ∫Φ*(f) dm ∈ [−∞, ∞), and 𝒦^N := {f ∈ L^∞ : f̂(−m) = 0 for 1 ≤ m ≤ N}.

**Lemma 1.1.** Let g ∈ H².
(a) The infimum 𝓕_N(g) is attained at some h_N ∈ V_N. Put u := g + h_N and F := ∇Φ(u).
(b) F ∈ L^∞, |F| < π/2 everywhere, and F ∈ 𝒦^N, i.e. F̂(−m) = 0 for 1 ≤ m ≤ N.
(c) 𝓕_N(g) = 𝓓(g, F).
(d) 𝓕_N(g) ≥ 𝓓(g, f) for every f ∈ 𝒦^N. Hence F maximizes 𝓓(g, ·) over 𝒦^N.
(e) 𝓕_N(g) = ∫Φ(u) ≤ ½‖g‖_2², hence ∫min(|u|, |u|²) dm ≤ ‖g‖_2²/(2c_1) = c_2‖g‖_2².
(f) |𝓕_N(g) − 𝓕_N(g')| ≤ (π/2)‖g − g'‖_1 for g, g' ∈ H².

*Proof.* (a) Since Φ(w) ≤ |w|²/2 and g + h ∈ L², I_g is finite. It is convex, and continuous on the finite-dimensional space
V_N because |I_g(h) − I_g(h')| ≤ (π/2)‖h − h'‖_1. By (E1), I_g(h) ≥ c_1(‖g + h‖_1 − 1) ≥ c_1(‖h‖_1 − ‖g‖_1 − 1). Since ‖·‖_1 is a
norm on V_N (a nonzero trigonometric polynomial vanishes only at finitely many points), I_g is coercive and attains its minimum.
(b) |F| = arctan|u| < π/2. For v ∈ V_N the function t ↦ I_g(h_N + tv) is minimal at t = 0. Its difference quotients are dominated
by (π/2)|v|, so by dominated convergence it is differentiable with derivative ∫Re(∇Φ(u + tv) v̄) dm. Hence ∫Re(F v̄) dm = 0 for all
v ∈ V_N. Taking v = z̄^m and v = i z̄^m gives ∫F z^m dm = 0, i.e. F̂(−m) = 0 (1 ≤ m ≤ N).
(c) Fenchel–Young equality holds pointwise: Φ(u) = Re(u F̄) − Φ*(F), and Φ*(F) = ½log(1 + |u|²) ∈ L¹. Integrating,
𝓕_N(g) = Re⟨u, F⟩ − ∫Φ*(F) = Re⟨g, F⟩ + Re⟨h_N, F⟩ − ∫Φ*(F). Here ⟨z̄^m, F⟩ = \overline{F̂(−m)} = 0, so ⟨h_N, F⟩ = 0.
(d) Let f ∈ 𝒦^N with ∫Φ*(f) < ∞ (otherwise 𝓓(g, f) = −∞). For h ∈ V_N, Fenchel–Young gives Φ(g + h) ≥ Re((g + h)f̄) − Φ*(f)
pointwise. Integrating, I_g(h) ≥ Re⟨g, f⟩ + Re⟨h, f⟩ − ∫Φ*(f) = 𝓓(g, f), since ⟨h, f⟩ = Σ_{m=1}^N ĥ(−m)\overline{f̂(−m)} = 0.
Take the infimum over h. With (b) and (c): F ∈ 𝒦^N and 𝓓(g, F) = 𝓕_N(g) ≥ 𝓓(g, f).
(e) Take h = 0: ∫Φ(u) = 𝓕_N(g) ≤ ∫Φ(g) ≤ ½‖g‖_2². Then apply (E1).
(f) Φ is (π/2)-Lipschitz, so |I_g(h) − I_{g'}(h)| ≤ (π/2)‖g − g'‖_1 for each h; take infima. ∎

Note: F is bounded but **not** analytic. Only its Fourier coefficients at −1, …, −N vanish. Analyticity appears only in the
limit N → ∞ (0.3(b)).

### 1.2 The vertex argument (Bang–Nazarov)

Let J = {1, …, n} and a_j > 0. For x ∈ ℝⁿ let g_x = Σx_jψ_j and Ψ_N(x) := 𝓕_N(g_x). The finite set
E := {(ε_ja_j)_j : ε ∈ {±1}ⁿ} contains a maximizer x of Ψ_N. Fix k and let x' := x − 2ε_ka_k e_k ∈ E (flip one sign), so that
Ψ_N(x') ≤ Ψ_N(x). By 0.2, ‖g_x‖_2 ≤ (Σa_j²)^{1/2} ≤ 1 and ‖ψ_k‖_2 ≤ 1. (Convexity of Ψ_N is not needed; only the comparison with the
adjacent vertex x' is used, exactly as in Nazarov's proof, src L376–392.)

**Lemma 1.2 (Bang identity).** Let g := g_x, ψ := ψ_k, ε := ε_k, a := a_k, g' := g_{x'} = g − 2aεψ, and let F = ∇Φ(u) be given by
Lemma 1.1 for g. Put R := 𝓕_N(g') − 𝓓(g', F). Then R ≥ 0 and
  2aε·Re⟨F, ψ⟩ = Ψ_N(x) − Ψ_N(x') + R ≥ R.
*Proof.* Ψ_N(x) = 𝓓(g, F) by Lemma 1.1(c), and 𝓓(g, F) − 𝓓(g', F) = Re⟨2aεψ, F⟩ = 2aε Re⟨F, ψ⟩. This gives the identity.
R ≥ 0 by Lemma 1.1(d) with f = F ∈ 𝒦^N. ∎

### 1.3 The key estimate

**Lemma 1.3.** Let N ≥ 1, g ∈ H² with ‖g‖_2 ≤ 1, ψ ∈ H² with ‖ψ‖_2 ≤ 1 and b := ‖ψ‖_* > 0, ε ∈ {±1}, a ∈ (0, 1]. Let u, F be
given by Lemma 1.1 for g, and g' := g − 2aεψ. Then
  R := 𝓕_N(g') − 𝓓(g', F) ≥ a²b⁴/K_R,   K_R = 8(1 + 8c_2²/e)/(1 − ϑ) = 38.7327.

*Proof.* **(i) Reduction to a test perturbation.** Let φ ∈ H^∞ be such that F + φ takes values in D a.e. and ∫Φ*(F + φ) < ∞.
Then F + φ ∈ 𝒦^N (since φ̂(−m) = 0 for all m ≥ 1), so Lemma 1.1(d) at g' gives
  R ≥ 𝓓(g', F + φ) − 𝓓(g', F) = Re⟨g, φ⟩ − 2aε Re⟨ψ, φ⟩ − ∫[Φ*(F + φ) − Φ*(F)] dm.
Now Re⟨g, φ⟩ = Re⟨u, φ⟩ − Re⟨h_N, φ⟩ = Re⟨u, φ⟩ (h_N has only negative frequencies and φ ∈ H², see 0.1), and u = ∇Φ*(F) (0.5).
Hence
  R ≥ −2aε Re⟨ψ, φ⟩ − ∫D*(F + φ, F) dm.   (1.1)

**(ii) Choice of the test function.** Put
  λ := 8c_2/(e b²) (≥ 8c_2/e = 3.353 > 1, as b ≤ ‖ψ‖_2 ≤ 1),  w := min(1, λ/|u|) (w := 1 where u = 0),  M := 1 + λc_2.
Write r := |u|. On {r > λ} we have r > 1, so r = min(r, r²). By (E4) and Lemma 1.1(e),
  ∫log(1/w) dm = ∫_{r>λ} log(r/λ) dm ≤ (eλ)^{−1}∫_{r>λ} r dm ≤ (eλ)^{−1}∫min(r, r²) dm ≤ c_2/(eλ) = b²/8 < ∞.   (1.2)
So 0.4 applies: let O ∈ H^∞ be outer with |O| = w a.e. and O(0) = exp∫log w > 0. Let f ∈ H^∞ with ‖f‖_∞ ≤ 1 and ⟨f, ψ⟩ = b
(0.3(a)). Put
  φ := −τ ε f O,  τ := ab/(4M).
Then φ ∈ H^∞ and |φ| ≤ τw a.e.

**(iii) Gain.** −2aε Re⟨ψ, φ⟩ = 2aτ Re⟨ψ, fO⟩ = 2aτ Re⟨fO, ψ⟩. By Cauchy–Schwarz, |f| ≤ 1 and ‖ψ‖_2 ≤ 1,
Re⟨fO, ψ⟩ = b − Re⟨f(1 − O), ψ⟩ ≥ b − ‖1 − O‖_2. By 0.4, (E4) and (1.2),
  ‖1 − O‖_2² = 1 − 2O(0) + ∫w² ≤ 2(1 − O(0)) = 2(1 − e^{−∫log(1/w)}) ≤ 2∫log(1/w) ≤ b²/4.
So Re⟨fO, ψ⟩ ≥ b/2, and the gain is at least aτb.

**(iv) Cost.** First, τ ≤ b/(4M) < b/(4λc_2) = e b³/(32c_2²) ≤ τ_max, and λτ ≤ b/(4c_2) ≤ 1/(4c_2) = 0.2194. By (E2),
λ tan τ ≤ 1.0015·0.2194 < ½. Let δ := τw ≤ τ. Then r tan δ ≤ ½ at every point: if r ≤ λ, then w = 1 and r tan δ ≤ λ tan τ; if
r > λ, then w = λ/r < 1 and tan(τλ/r) ≤ (λ/r) tan τ by (E2), so again r tan δ ≤ λ tan τ ≤ ½. Since |F| = arctan r and
|φ| ≤ δ, (E3) gives |F| + |φ| ≤ arctan r + δ < π/2, so F + φ ∈ D. By (Φ-a), monotonicity of sec², and (E3),
  D*(F + φ, F) ≤ ½δ² sec²(arctan r + δ) ≤ ½τ²w²·4(1 + r²)/cos²(τw) ≤ 2τ² sec²τ·w²(1 + r²).
Moreover w²(1 + r²) = w² + min(r, λ)², and min(r, λ)² ≤ λ min(r, r²) for λ ≥ 1 (check the cases r ≤ 1, 1 < r ≤ λ, r > λ).
With Lemma 1.1(e),
  ∫w²(1 + r²) dm ≤ 1 + λ∫min(r, r²) dm ≤ 1 + λc_2 = M,  hence  ∫D*(F + φ, F) dm ≤ 2τ² sec²τ·M.   (1.3)
The integrability hypothesis of (i) also holds: Φ*(F + φ) = ½log(1 + r²) + Re(uφ̄) + D*(F + φ, F), and each term is integrable
(u ∈ L², φ ∈ L^∞, and (1.3)).

**(v) Conclusion.** From (1.1), (iii) and (1.3), with τ = ab/(4M):
  R ≥ aτb − 2τ²M sec²τ = a²b²/(4M) − a²b² sec²τ/(8M) = (a²b²/(8M))(1 − tan²τ) ≥ (1 − ϑ) a²b²/(8M).
Finally M = 1 + 8c_2²/(eb²) = (b² + 8c_2²/e)/b² ≤ (1 + 8c_2²/e)/b², so R ≥ (1 − ϑ)a²b⁴/(8(1 + 8c_2²/e)) = a²b⁴/K_R. ∎

### 1.4 Proof of Theorem 1

*Finite J, all a_j > 0.* Fix N, take the maximizing vertex x = x^{(N)} of §1.2, and let F_N := ∇Φ(u) be given by Lemma 1.1 for
g_x. For each k with b_k := ‖ψ_k‖_* > 0, Lemmas 1.2 and 1.3 (hypotheses: ‖g_x‖_2 ≤ 1, ‖ψ_k‖_2 ≤ 1, a_k ≤ 1) give
  ε_k Re⟨F_N, ψ_k⟩ ≥ R/(2a_k) ≥ a_k b_k⁴/(2K_R) = a_k b_k⁴/K,  hence  |⟨F_N, ψ_k⟩| ≥ a_k b_k⁴/K.
For b_k = 0 this inequality is trivial. Now ‖F_N‖_∞ ≤ π/2 and F_N ∈ 𝒦^N. By 0.3(b) a subsequence converges weak* to some
F* ∈ H^∞ with ‖F*‖_∞ ≤ π/2 and |⟨F*, ψ_k⟩| = lim|⟨F_N, ψ_k⟩| ≥ a_k b_k⁴/K for every k.

*General J.* Indices with a_j = 0 need nothing. J' := {j : a_j > 0} is countable; take finite J_n ↑ J'. Each subsystem
satisfies (B_ℝ), so the finite case gives F_n ∈ (π/2)B_{H^∞} with the bound for j ∈ J_n. A weak* limit point F* ∈ (π/2)B_{H^∞}
(0.3(a)) satisfies the bound for every j ∈ J' (each inequality passes to the limit, since ψ_j ∈ L¹). ∎

**Corollary 2 (H1).** Under (B_ℝ) and (N_β), for every (a_j) with a_j > 0 and Σa_j² = 1, the function F := (K/β⁴)F* is in
H^∞ and satisfies ‖F‖_∞ ≤ (π/2)Kβ^{−4} = 121.68 β^{−4} < (π/2)K_0β^{−4} = 142.09 β^{−4}, and
|⟨F, ψ_j⟩| ≥ a_j‖ψ_j‖_*⁴/β⁴ ≥ a_j. In particular H^∞ is large in H² with respect to every system satisfying (B_ℝ) and (N_β),
uniformly, with C(β) ≤ 121.7 β^{−4}. ∎

**Remarks.** (1) Where each hypothesis enters: real Bessel gives ‖g_x‖_2 ≤ 1, hence ∫Φ(u) ≤ ½, hence the L¹-type bound
∫min(|u|, |u|²) ≤ c_2. That bound controls both the outer-function defect (1.2) and the cost (1.3). It also gives ‖ψ_k‖_2 ≤ 1 for
the Cauchy–Schwarz step in (iii). (N_β) is used only through b_k ≥ β.
(2) The weight must decay like 1/|u|: the perturbation must keep F + φ inside the disc of radius π/2, whose distance from F is
π/2 − arctan|u| = arctan(1/|u|) ≈ 1/|u|. Any weight decaying slower, e.g. |u|^{−1/2}, would push F + φ out of D (Φ* = +∞
there). With the weight ≍ min(1, λ/|u|), the loss β⁴ instead of Nazarov's β² comes from λ ≍ β^{−2}, which is needed to make
‖1 − O‖_2 ≤ β/2.
(3) The truncation V_N replaces the full anti-analytic space \overline{H²_0}, over which the infimum of ∫Φ(g + h) (Φ of linear
growth) need not be attained in L². Only weak duality (Lemma 1.1(d)) is used for the lower bound, so no strong duality theorem is
needed.

---------------------------------------------------------------------------------------------------------------------

## 2. H2 (the disc algebra)

**Theorem 3.** Under (B_ℝ) and (N_β), for every C > (π/2)Kβ^{−4} (in particular every C > (π/2)K_0β^{−4}) and every (a*_j)
with a*_j > 0, Σa*_j² = 1, there is F ∈ A with ‖F‖_∞ ≤ C and |⟨F, ψ_j⟩| ≥ a*_j for all j.

*Finite J.* Write C = (1 + δ)(π/2)Kβ^{−4} with δ > 0. By Corollary 2 there is F_0 ∈ H^∞ with ‖F_0‖_∞ ≤ C and
|⟨F_0, ψ_j⟩| ≥ (1 + δ)a*_j. For r < 1, F_0(r·) ∈ A, ‖F_0(r·)‖_∞ ≤ ‖F_0‖_∞, and F_0(r·) → F_0 in L² as r ↑ 1
(Σ|F̂_0(n)|²(1 − rⁿ)² → 0). So ⟨F_0(r·), ψ_j⟩ → ⟨F_0, ψ_j⟩ for the finitely many j, and some r < 1 works.

*Infinite J.* Then J is countable; write J = ℕ. B_A is not closed in L², so a limit argument does not suffice. I follow Nazarov's
averaging trick for C(T) (src L639–709), with the functionals replaced.

**2.1 Ingredients.** Let 𝓕(g) := sup{𝓓(g, f) : f ∈ H^∞, ‖f‖_∞ ≤ π/2} for g ∈ H².
(α) *𝓕_N ↓ 𝓕 pointwise.* 𝓕 ≤ 𝓕_N by Lemma 1.1(d), since (π/2)B_{H^∞} ⊂ 𝒦^N. 𝓕_N is nonincreasing in N because V_N increases.
Let F_N be the maximizer of Lemma 1.1 for g, so 𝓕_N(g) = 𝓓(g, F_N). Along a subsequence F_N → F_∞ weak* in L^∞, with
F_∞ ∈ (π/2)B_{H^∞} by 0.3(b). Re⟨g, F_N⟩ → Re⟨g, F_∞⟩. On bounded sets weak* convergence in L^∞ implies weak convergence in L².
f ↦ ∫Φ*(f) is convex and norm-lower-semicontinuous on L² (Fatou's lemma along an a.e. convergent subsequence, Φ* ≥ 0 lsc), hence
weakly lsc (Mazur). So lim_N 𝓕_N(g) ≤ 𝓓(g, F_∞) ≤ 𝓕(g).
(β) *Lipschitz.* 𝓕_N and 𝓕 are (π/2)-Lipschitz for ‖·‖_1 (Lemma 1.1(f), and |𝓓(g, f) − 𝓓(g', f)| ≤ ‖f‖_∞‖g − g'‖_1),
hence continuous on L².
(γ) *Compactness and Dini.* Let a be any sequence with a_j > 0 and Σa_j² ≤ 1, Q := {x ∈ ℝ^ℕ : |x_j| ≤ a_j} and
E := {(ε_ja_j)_j : ε ∈ {±1}^ℕ}. Q is compact in ℓ² (closed, bounded, uniformly small tails) and E ⊂ Q is closed. x ↦ g_x is
1-Lipschitz from ℓ² to L² (0.2), so G := {g_x : x ∈ Q} is compact in L². By Dini's theorem (a nonincreasing sequence of continuous
functions converging pointwise to a continuous function on a compact set converges uniformly),
sup_{g ∈ G}(𝓕_N(g) − 𝓕(g)) → 0.
(δ) *Finite-dimensional dual sets inside A.* For every η > 0 there is a compact convex set 𝒦 ⊂ A, contained in a
finite-dimensional subspace, with sup_{|z| ≤ 1}|f(z)| < π/2 for all f ∈ 𝒦 (so 𝒦 ⊂ 𝒦^N for every N), such that
𝓕^𝒦(g) := max_{f ∈ 𝒦}𝓓(g, f) ≥ 𝓕(g) − η for all g ∈ G.
*Proof.* Let g_1, …, g_L be an η/(2π)-net of G in L². For each i pick f_i ∈ (π/2)B_{H^∞} with 𝓓(g_i, f_i) > 𝓕(g_i) − η/4. Then
∫Φ*(f_i) < ∞, so |f_i| < π/2 a.e. on 𝕋. For r < 1, f_i^r := f_i(r·) ∈ A and f_i^r(z) = ∫P_{rz} f_i dm with P_{rz} > 0, so
|f_i^r(z)| < π/2 for |z| ≤ 1; by compactness sup_{|z|≤1}|f_i^r| < π/2. By Jensen's inequality (Φ* convex, P_{rζ}dm a probability
measure) and Fubini, ∫Φ*(f_i^r) dm ≤ ∫Φ*(f_i) dm. Also f_i^r → f_i in L², so liminf_{r→1}𝓓(g_i, f_i^r) ≥ 𝓓(g_i, f_i). Choose
r_i with 𝓓(g_i, f_i^{r_i}) > 𝓕(g_i) − η/2 and let 𝒦 := conv{f_1^{r_1}, …, f_L^{r_L}}. On 𝒦 all sup-norms are ≤ ρ_0 :=
max_i sup|f_i^{r_i}| < π/2, and all norms on span 𝒦 are equivalent. So 𝓓(g, ·) is continuous on the compact set 𝒦 and the max is
attained. For g ∈ G choose i with ‖g − g_i‖_2 ≤ η/(2π). Then
𝓕^𝒦(g) ≥ 𝓓(g, f_i^{r_i}) ≥ 𝓓(g_i, f_i^{r_i}) − η/4 > 𝓕(g_i) − 3η/4 ≥ 𝓕(g) − η. ∎
(ε) *Comparison lemma.* Let N and 𝒦 satisfy 𝓕^𝒦 ≥ 𝓕_N − 2η on G (by (γ) and (δ): take N with 𝓕_N − 𝓕 ≤ η on G and 𝒦 from (δ)
for η). Let x ∈ E, k ∈ ℕ, x' := x − 2ε_ka_ke_k ∈ E, and let F^𝒦 ∈ 𝒦 maximize 𝓓(g_x, ·) over 𝒦. Then
  R^𝒦 := 𝓕^𝒦(g_{x'}) − 𝓓(g_{x'}, F^𝒦) ≥ a_k²b_k⁴/K_R − 2η − 4a_k√η.
*Proof.* Let F_N be the maximizer of 𝓓(g_x, ·) over 𝒦^N (Lemma 1.1 for g_x); note F^𝒦 ∈ 𝒦 ⊂ 𝒦^N. *Strong concavity:* for
f ∈ 𝒦^N, 𝓓(g_x, f) ≤ 𝓓(g_x, F_N) − ½‖f − F_N‖_2². [For t ∈ (0, 1), f_t := F_N + t(f − F_N) ∈ 𝒦^N, and by (Φ-b) integrated,
𝓓(g_x, f_t) ≥ (1 − t)𝓓(g_x, F_N) + t𝓓(g_x, f) + ½t(1 − t)‖f − F_N‖²; together with 𝓓(g_x, f_t) ≤ 𝓓(g_x, F_N), divide by t and
let t → 0. If 𝓓(g_x, f) = −∞ there is nothing to prove.] With f = F^𝒦 and 𝓓(g_x, F^𝒦) = 𝓕^𝒦(g_x) ≥ 𝓕_N(g_x) − 2η =
𝓓(g_x, F_N) − 2η, this gives ‖F^𝒦 − F_N‖_2 ≤ 2√η. Hence
  𝓓(g_{x'}, F^𝒦) = 𝓓(g_x, F^𝒦) + Re⟨g_{x'} − g_x, F^𝒦⟩ ≤ 𝓓(g_x, F_N) + Re⟨g_{x'} − g_x, F^𝒦⟩
  = 𝓓(g_{x'}, F_N) + Re⟨g_{x'} − g_x, F^𝒦 − F_N⟩ ≤ 𝓓(g_{x'}, F_N) + 2a_k·2√η.
Since g_{x'} ∈ G, 𝓕^𝒦(g_{x'}) ≥ 𝓕_N(g_{x'}) − 2η. So R^𝒦 ≥ [𝓕_N(g_{x'}) − 𝓓(g_{x'}, F_N)] − 2η − 4a_k√η, and the bracket is
≥ a_k²b_k⁴/K_R by Lemma 1.3 (with g = g_x, ‖g_x‖_2 ≤ 1, ψ = ψ_k, a = a_k ≤ 1). ∎
(ζ) *Bang identity for 𝒦* (as in Lemma 1.2): 𝓕^𝒦(g_x) − 𝓕^𝒦(g_{x'}) = 2a_kε_k Re⟨F^𝒦, ψ_k⟩ − R^𝒦, and R^𝒦 ≥ 0.

**2.2 The construction.** Fix θ ∈ (0, 1) and σ ∈ (0, 1).
- *Levels.* Choose integers 0 = J_0 < J_1 < J_2 < ⋯ with Σ_{j > J_{l−1}} a*_j² ≤ σ8^{−l} for every l ≥ 2. Put ℓ(j) := l for
  J_{l−1} < j ≤ J_l.
- *Weights.* w_1 := ½, w_l := 2^{−l} (l ≥ 2), so Σ_l w_l = 1, W(l) := Σ_{i ≥ l} w_i satisfies W(1) = 1 and W(l) = 2^{1−l} for l ≥ 2.
- *Enlarged sequence.* a_j := a*_j/(Z·W(ℓ(j))) with Z := (1 + σ/8)^{1/2}. Then
  Σ_j a*_j²/W(ℓ(j))² ≤ 1 + Σ_{l≥2}4^{l−1}Σ_{j>J_{l−1}}a*_j² ≤ 1 + σΣ_{l≥2}2^{−l−2} = 1 + σ/8,
  so a_j > 0 and Σa_j² ≤ 1. Build Q, E, G from this a as in (γ).
- *Accuracies.* For each l choose η_l > 0 with 2η_l + 4a_j√η_l ≤ θa_j²β⁴/K_R for the finitely many j ≤ J_l. Choose N_l and 𝒦_l
  as in (ε) for η_l, so 𝓕^{𝒦_l} ≥ 𝓕_{N_l} − 2η_l on G.
- *Functional.* Ψ(x) := Σ_l w_l 𝓕^{𝒦_l}(g_x) for x ∈ E. Each term is continuous on E (by (β), the bound
  |𝓓(g, f) − 𝓓(g', f)| ≤ (π/2)‖g − g'‖_1 for each f ∈ 𝒦_l, and continuity of x ↦ g_x). Each term lies in [−η_l, ½]:
  𝓕^{𝒦_l} ≥ 𝓕 − η_l ≥ 𝓓(·, 0) − η_l = −η_l, and 𝓕^{𝒦_l} ≤ 𝓕 ≤ 𝓕_1 ≤ ½‖g‖² ≤ ½. So the series converges uniformly, Ψ is
  continuous on the compact set E, and it has a maximizer x.
- *The solution.* For each l let F_l ∈ 𝒦_l maximize 𝓓(g_x, ·) over 𝒦_l, and F := Σ_l w_l F_l. The series converges in sup-norm
  (‖F_l‖_∞ < π/2), so **F ∈ A** and ‖F‖_∞ ≤ π/2.

**2.3 Verification.** Fix j and x' := x − 2ε_ja_je_j ∈ E. By (ζ) for each 𝒦_l, and since Σ_l w_l⟨F_l, ψ_j⟩ = ⟨F, ψ_j⟩ (L²
convergence),
  0 ≤ Ψ(x) − Ψ(x') = 2a_jε_j Re⟨F, ψ_j⟩ − Σ_l w_l R_l,  where R_l := R^{𝒦_l}(x, x') ≥ 0.
For l ≥ ℓ(j) we have j ≤ J_l, so by (ε), the choice of η_l and b_j ≥ β: R_l ≥ a_j²b_j⁴/K_R − θa_j²β⁴/K_R ≥ (1 − θ)a_j²b_j⁴/K_R.
Hence
  ε_j Re⟨F, ψ_j⟩ ≥ (2a_j)^{−1}Σ_{l ≥ ℓ(j)} w_l R_l ≥ (1 − θ)W(ℓ(j)) a_j b_j⁴/(2K_R) = (1 − θ) a*_j b_j⁴/(ZK) ≥ (1 − θ)a*_jβ⁴/(ZK).
So F' := ZK/((1 − θ)β⁴)·F ∈ A satisfies |⟨F', ψ_j⟩| ≥ a*_j for all j and ‖F'‖_∞ ≤ (Z/(1 − θ))(π/2)Kβ^{−4}. Given
C > (π/2)Kβ^{−4}, choose θ, σ so small that Z/(1 − θ) ≤ C/((π/2)Kβ^{−4}). ∎

(Nazarov's original weights 1/(k(k+1)) would also work. The only point is that W(1) = 1 and that the loss W(ℓ(j)) is pushed onto
a tail of a* of arbitrarily small ℓ²-mass, so the constant is preserved up to a factor (1 + σ/8)^{1/2}/(1 − θ).)

---------------------------------------------------------------------------------------------------------------------

## 3. H4 (BMOA and H^p solutions)

**Proposition 4 (complex L^∞).** Assume (B_ℝ) and ‖ψ_j‖_1 ≥ β for all j (implied by (N_β), since ‖ψ‖_* ≤ ‖ψ‖_1). For a_j ≥ 0
with Σa_j² ≤ 1 there is a complex-valued G ∈ L^∞(𝕋) with ‖G‖_∞ ≤ πβ^{−2} and |⟨G, ψ_j⟩| ≥ a_j for every j.

*Proof.* Finite J with all a_j > 0 first (Nazarov's argument, src L376–442, with his even function replaced by Φ on ℂ). Choose
signs maximizing ∫Φ(Σ_jε_ja_jψ_j) dm, let f be the maximizing sum, fix k, and let f' := f − 2ε_ka_kψ_k and f_t := f + t(f' − f).
Pointwise Taylor expansion with integral remainder (Φ ∈ C², ∇²Φ ≤ I) and integration give
  0 ≤ ∫Φ(f) − ∫Φ(f') = 2a_kε_k Re⟨∇Φ(f), ψ_k⟩ − 4a_k² ∫_0^1 (1 − t) ∫⟨∇²Φ(f_t)ψ_k, ψ_k⟩ dm dt.
By 0.5, ⟨∇²Φ(f_t)ψ_k, ψ_k⟩ ≥ |ψ_k|²/(1 + |f_t|²). By Cauchy–Schwarz, ∫|ψ_k|²/(1 + |f_t|²) ≥ ‖ψ_k‖_1²/∫(1 + |f_t|²). By
convexity, |f_t|² ≤ (1 − t)|f|² + t|f'|², and ‖f‖_2, ‖f'‖_2 ≤ 1 by 0.2, so ∫(1 + |f_t|²) ≤ 2. Hence
  2a_kε_k Re⟨∇Φ(f), ψ_k⟩ ≥ 4a_k²·½·β²/2 = a_k²β²,
so ε_k Re⟨∇Φ(f), ψ_k⟩ ≥ a_kβ²/2. G := 2β^{−2}∇Φ(f) has ‖G‖_∞ ≤ πβ^{−2} and |⟨G, ψ_k⟩| ≥ a_k. For general J pass to a weak*
limit in L^∞ along finite J_n ↑ {j : a_j > 0}, as in §1.4 (no analyticity is involved). ∎

(Applying Nazarov's real theorem to the realified system √2·(Re ψ_j, Im ψ_j) on 𝕋 × {1, 2} with the uniform measure on {1, 2}
also works. That system is real Bessel with L¹-norms ≥ β/√2, and it gives 3πβ^{−2}. The direct complex argument saves the factor
3: a factor 2 from the realification and 3/2 from replacing Nazarov's bound ∫(1 + g²) ≤ 3 by ∫(1 + |f_t|²) ≤ 2.)

**Corollary 5 (H4).** Under (B_ℝ) and (N_β), for every (a_j) with a_j > 0, Σa_j² = 1, the function F := P_+G ∈ H² (G from
Proposition 4) satisfies ⟨F, ψ_j⟩ = ⟨G, ψ_j⟩ (as ψ_j ∈ H² and G − P_+G ⊥ H²), so |⟨F, ψ_j⟩| ≥ a_j. Moreover:
- **BMOA:** ‖F‖_{(H¹)*} := sup{|⟨h, F⟩| : h an analytic polynomial, ‖h‖_1 ≤ 1} ≤ ‖G‖_∞ ≤ πβ^{−2}, because ⟨h, F⟩ = ⟨h, G⟩. By
  Fefferman's duality (H¹)* = BMOA this norm is equivalent, with absolute constants, to the BMO norm. So F ∈ BMOA, with
  (H¹)*-norm ≤ πβ^{−2} ≤ 3πβ^{−2}.
  The conformally invariant (Garsia) norm satisfies the same bound with constant 1:
  ‖F‖_G := sup_{z∈𝔻}(∫|F − F(z)|²P_z dm)^{1/2} ≤ ‖G‖_∞ ≤ πβ^{−2}, and |F(0)| = |Ĝ(0)| ≤ πβ^{−2}. *Proof.* Let τ be the disc
  automorphism with τ(0) = z. The image of dm under τ|_𝕋 is P_z dm. Write G = G_+ + G_− with G_+ = P_+G = F, and note that
  \overline{G_−} ∈ H²_0. Then \overline{G_−∘τ} = \overline{G_−}∘τ ∈ H², so G_−∘τ is a constant plus a function with only negative
  frequencies, and hence (F∘τ)^(n) = (G∘τ)^(n) for n ≥ 1. Therefore ∫|F − F(z)|²P_z dm = ‖F∘τ − (F∘τ)(0)‖_2² =
  Σ_{n≥1}|(G∘τ)^(n)|² ≤ ‖G∘τ‖_2² ≤ ‖G‖_∞².
- **H^p:** for 2 ≤ p < ∞, ‖F‖_p ≤ ‖G‖_p/sin(π/p) ≤ πβ^{−2}/sin(π/p) ≤ (p/2)·πβ^{−2}. This uses the norm of the Riesz projection on
  L^p, 1/sin(π/p) (B. Hollenbeck and I. E. Verbitsky, J. Funct. Anal. 175 (2000) 370–392), and sin(π/p) ≥ 2/p. For p ≤ 2,
  ‖F‖_p ≤ ‖F‖_2 ≤ ‖G‖_2 ≤ πβ^{−2}. One F serves all p at once.
- p-uniform bounds: Corollary 2 gives ‖F‖_p ≤ ‖F‖_∞ ≤ 121.7β^{−4} for all p.

*Verdict detail.* With the reading "‖F‖_{BMOA} ≤ 3πβ^{−2} and ‖F‖_{H^p} ≤ c_p·3πβ^{−2}" (the NOTE's §3 item 3 states
c_p = p/2), H4 is VALID, with π in place of 3π. A p-uniform reading is equivalent to an H^∞ bound, even if F may depend on p.
Suppose F_p ∈ H^p with ‖F_p‖_p ≤ B and |⟨F_p, ψ_j⟩| ≥ a_j for a sequence p → ∞. For each q ≥ 2, ‖F_p‖_q ≤ B once p ≥ q, so a
diagonal subsequence converges weakly in every H^q (q = 2, 3, …) to one F. Then ‖F‖_q ≤ B for all q, so ‖F‖_∞ ≤ B, and
⟨F_p, ψ_j⟩ → ⟨F, ψ_j⟩ since ψ_j ∈ L² ⊂ L^{q'}. So that reading with B = 3πβ^{−2} would give C(β) ≤ 3πβ^{−2}. That is much
stronger than H1 and is not proved here. The P_+G bound is ≤ 3πβ^{−2} exactly for 1/sin(π/p) ≤ 3, i.e. p ≤ 9.24.

---------------------------------------------------------------------------------------------------------------------

## 4. H5 (lower bounds)

**(a) C(β) ≥ 1/β.** For β ∈ (0, 1] take the one-function system ψ_1 := β·1. (B_ℝ) holds since ‖ψ_1‖_2 = β ≤ 1, and
‖ψ_1‖_* = β·sup_{‖f‖_∞≤1}|f(0)| = β. For a_1 = 1, |⟨F, ψ_1⟩| = β|F(0)| ≥ 1 forces ‖F‖_∞ ≥ |F(0)| ≥ 1/β. In general,
|⟨F, ψ_j⟩| ≤ ‖F‖_∞‖ψ_j‖_*, so any uniform constant satisfies C(β) ≥ sup_j a_j/‖ψ_j‖_* → 1/β (this is NOTE (A3)).
*Constant-factor improvement:* ψ_1 = β·1, ψ_2 = β·z, a = (1, 1)/√2. (B_ℝ) holds (orthogonal, norms β ≤ 1), and
‖ψ_1‖_* = ‖ψ_2‖_* = β. A solution needs |F̂(0)|, |F̂(1)| ≥ 1/(√2β). With M := ‖F‖_∞, the Schwarz–Pick inequality
|F̂(1)| ≤ M − |F̂(0)|²/M gives M² − M/(√2β) − 1/(2β²) ≥ 0, i.e. M ≥ ((1 + √5)/(2√2))·β^{−1} = 1.1441β^{−1}.

**(b) Nazarov's real example does not transfer.** The natural transfer of his two-point example to H² uses the orthonormal pair
1, z: ψ_j := (2/m)^{1/2}(cos θ_j + sin θ_j·z), θ_j = πj/m, j = 1, …, m.
- (B_ℝ): for real c, ‖Σc_jψ_j‖_2² = (2/m)[(Σc_j cos θ_j)² + (Σc_j sin θ_j)²] = ‖A^T c‖² ≤ ‖c‖², where A: ℝ² → ℝ^m with rows
  (2/m)^{1/2}(cos θ_j, sin θ_j) is an isometry (paper `main.tex`, proof of Theorem 1.5(b)).
- Widths: testing with f = 1 and f = z, ‖ψ_j‖_* ≥ (2/m)^{1/2}max(|cos θ_j|, |sin θ_j|) ≥ m^{−1/2}. Also ‖ψ_j‖_* ≤ ‖ψ_j‖_2 =
  (2/m)^{1/2}. So (N_β) holds with β = m^{−1/2}, and min_j‖ψ_j‖_* ≍ m^{−1/2}.
- For a_j = m^{−1/2} and F := (1 + iz)/√2: ⟨F, α + γz⟩ = αF̂(0) + γF̂(1) for real α, γ, so ⟨F, ψ_j⟩ = m^{−1/2}e^{iθ_j} and
  |⟨F, ψ_j⟩| = a_j, while ‖F‖_∞ = 2/√2 = √2. (F = 1 + iz, of norm 2, gives |⟨F, ψ_j⟩| = (2/m)^{1/2} ≥ a_j.)
In the real setting (real functions on the two-point space with these coordinates) every solution has norm ≳ β^{−2}: Nazarov,
Part 2, Remark 1 (src L336–370) gives ‖F‖_p ≥ π^{−1}β^{−2}, and the ellipsoid version (paper Theorem 1.5(b)) gives
L(K) ≥ (√2/π)m. Here the norm stays ≤ √2 while β → 0, because the phase i decouples the two coefficients: |cos θ·F̂(0) +
sin θ·F̂(1)| is constant in θ when F̂(1) = iF̂(0).

**(c) A better order than 1/β?** I could not prove one; as far as I can tell it is open. Evidence and reasons:
- For the Hilbert-space version (complex coefficients, solutions in H²), the sharp constant is exactly 1/β. This is Ball's complex
  plank theorem (K. Ball, Bull. London Math. Soc. 33 (2001) 433–442; quoted in NOTE §3 item 4, not re-derived): for unit vectors
  v_j in a complex Hilbert space and t_j ≥ 0 with Σt_j² = 1 there is a unit z with |⟨v_j, z⟩| ≥ t_j. With v_j = ψ_j/‖ψ_j‖_2 this
  gives an H²-solution of norm ≤ 1/min_j‖ψ_j‖_2 ≤ 1/β. So complexification removes the β^{−2} obstruction in Hilbert space.
- *Fixed-degree systems cannot beat 1/β by more than √k (a proof, given Ball's theorem).* Let 𝒫_k := span{1, z, …, z^{k−1}}, and
  let ψ_j ∈ 𝒫_k satisfy ‖ψ_j‖_* ≥ β (no Bessel condition is needed). For Σa_j² = 1, apply Ball's theorem in the k-dimensional
  complex Hilbert space 𝒫_k ⊂ H² to v_j := ψ_j/‖ψ_j‖_2 and t_j := a_j. This gives y ∈ 𝒫_k with ‖y‖_2 = 1 and |⟨y, v_j⟩| ≥ a_j. Then
  F := y/β ∈ 𝒫_k satisfies |⟨F, ψ_j⟩| = ‖ψ_j‖_2|⟨y, v_j⟩|/β ≥ a_j, because ‖ψ_j‖_2 ≥ ‖ψ_j‖_* ≥ β, and
  ‖F‖_∞ ≤ Σ_{i<k}|F̂(i)| ≤ √k‖F‖_2 = √k/β.
  For k = 2, every system in span{1, z}, with any complex structure and any number of functions, has a solution of norm ≤ √2/β.
  Together with the Schur example in (a), the best constant over such systems lies in [1.144/β, 1.415/β]. Nazarov's real mechanism
  is two-dimensional, so it cannot give more than a constant factor in the complex problem. An example of better order would need
  systems that do not lie in any fixed 𝒫_k.
- Heuristic, not a proof: the low-rank mechanism behind Nazarov's example gives only order 1/β in the complex case. For v ∈ ℂ^k
  the real quadratic form c ↦ |⟨c, v⟩|² on ℝ^k has rank ≤ 2 (rank 1 in the real case). For m well-spread real directions in ℝ^k,
  the nearest direction to its (k − 2)-dimensional kernel lies at angle ≍ m^{−1/2}, not ≍ m^{−1/(k−1)}. This leads to lower
  bounds ≍ m^{1/2} ≍ 1/β only. A better lower bound for H^∞ would have to use non-Hilbertian features of the H^∞ ball, which I
  did not find.
- So the exponent κ in C(β) ≍ β^{−κ} is known only to satisfy 1 ≤ κ ≤ 4 (lower bound: (a); upper bound: Corollary 2).

---------------------------------------------------------------------------------------------------------------------

## 5. Numerical evidence (not proof)

`code_blind/check_h3.py` (single-threaded, ~3 s): 6 random real-Bessel systems of n = 4 analytic polynomials of degree 6
(normalized so that λ_max(Re Gram) = 1), random a with Σa² = 1, grid M = 2048, truncation N = 24. For each of the 16 vertices it
solves the truncated problem (L-BFGS), takes the maximizing vertex, and checks the conclusions of Lemmas 1.1–1.3. b_k is replaced
by an **upper** bound for ‖ψ_k‖_* (a smoothed L¹ distance from ψ̄_k to span{z, …, z^40}), which makes the test stricter.
Results:
- max|F| ≤ 1.14 < π/2, and max_{1≤m≤N}|F̂(−m)| ≤ 4.3·10^{−9} (first-order condition).
- ε_k Re⟨F, ψ_k⟩ > 0 for all 24 pairs (seed, k), with min ε_k Re⟨F, ψ_k⟩/(a_k b_k⁴) = 1.49 (the proof gives ≥ 1/K = 0.0129).
- min R/(a_k²b_k⁴) = 2.58 (the proof gives ≥ 1/K_R = 0.0258).
So the signs and the direction of every inequality are consistent; the proved constant is pessimistic by a factor ≈ 100 on these
easy examples. Small examples cannot probe the regime of large |u|, which is where the constant comes from (NOTE F6).

`code_blind/check_h3_kernels.py` (single-threaded, ~12 s) probes that regime with spiky systems. It uses n = 5 rotated
normalized reproducing kernels ψ_j = s e^{iα_j}(1 − |λ_j|²)^{1/2}/(1 − λ̄_j z), with |λ_j| ∈ [0.95, 0.985] and clustered
arguments, made real Bessel by s = λ_max(Re Gram)^{−1/2}. Here b_j = s(1 − |λ_j|²)^{1/2} exactly. The grid is M = 8192 and the
truncation N = 96. Results over 4 seeds:
- max|u| up to 7.6, max|F| ≤ 1.44 < π/2, max_{m≤N}|F̂(−m)| ≤ 4·10^{−9}, and ∫min(|u|, |u|²) ≤ 0.32 (Lemma 1.1(e): ≤ c_2 = 1.14).
- ε_k Re⟨F, ψ_k⟩ ≥ 0.076 > 0 in all 20 cases, with min ε_k Re⟨F, ψ_k⟩/(a_k b_k⁴) = 92 and min R/(a_k²b_k⁴) = 125.
- min ε_k Re⟨F, ψ_k⟩/(a_k b_k²) = 3.87. Nothing is claimed here, but on these examples the gain scales like b², not b⁴. This
  suggests that the β⁴ of H1–H3 is an artifact of the proof (Remark (2) in §1.4) and not the true behaviour.

---------------------------------------------------------------------------------------------------------------------

## 6. Precision checklist (as requested in the task)

- *Complex vs real.* The Bessel hypothesis is used only with real coefficients (0.2). The functionals are maximized over real sign
  vertices, and their variation along the real coordinate x_k is Re⟨F, ψ_k⟩ (Lemma 1.2). The bound obtained is for Re⟨F, ψ_k⟩,
  hence for |⟨F, ψ_k⟩|. The pairing ⟨u, v⟩ = ∫u v̄ dm is sesquilinear throughout. Its real part is the real inner product used in
  all convexity and duality arguments.
- *Duality.* H^∞ = (L¹/H¹_0)* is used for attainment of ‖ψ‖_* and for weak* compactness and closedness of balls of H^∞ (0.3).
  The variational duality is only the pointwise Fenchel–Young inequality plus orthogonality of anti-analytic and analytic
  frequencies (Lemma 1.1(c), (d)); no minimax theorem is invoked.
- *Analyticity and boundedness of constructed functions.* F_N = ∇Φ(u): bounded by π/2, not analytic. F*: weak* limit, in H^∞,
  ≤ π/2. f (extremal), O (outer) and the test function φ: in H^∞. F_l ∈ 𝒦_l ⊂ A, and F = Σw_lF_l ∈ A (uniform limit). G
  (Proposition 4): bounded, not analytic. P_+G: analytic, in BMOA and every H^p, possibly unbounded.
- *Constants.* All tracked; K = 77.4653, K_R = K/2, (π/2)K = 121.682 < (π/2)K_0 = 142.086.

---------------------------------------------------------------------------------------------------------------------

## 7. Notes for the comparison with the written proof (which I did not read)

- My constant K = 16(1 + 8c_2²/e)/(1 − ϑ) ≈ 77.5 differs from the stated K_0 = 4(1 + 32√2c_2²/e) ≈ 90.5. Since K < K_0, my proof
  implies H1–H3 exactly as stated. The shape of K_0 (the constants c_2² and 1/e) is consistent with the same architecture: an
  L¹-type bound ∫min(|u|, |u|²) ≤ c_2 and an outer weight with a log(r/λ) ≤ r/(eλ) estimate. The bookkeeping may differ (for
  example the factor 4 from (1 − r tan δ)^{−2} in (E3), or a √2 from ‖1 − O‖_2 ≤ √2‖log w‖_2 instead of my
  ‖1 − O‖_2² ≤ 2∫log(1/w)).
- Points an auditor of the written proof should check, because these are the places where a proof of this type can fail:
  (1) existence of the primal minimizer: Φ has linear growth, so the infimum over all of \overline{H²_0} need not be attained.
  A truncation (as here) or a regularization is needed.
  (2) The test perturbation must keep F + φ in the open disc of radius π/2 pointwise. This forces a weight ≲ 1/|u| at large |u|
  (Remark (2) in §1.4).
  (3) ∫Φ(u) ≤ ½ must come from ‖g_x‖_2 ≤ 1, i.e. from (B_ℝ) applied with real coefficients.
  (4) The step from H^∞ to A for infinite systems needs a direct argument, because B_A is not L²-closed (NOTE F7). Mine is §2.
