STATUS (2026-12-20 23:00 PT): complete for this run. G1 not decided; G2 no counterexample (exact dual flat on q:dyadic, jumps ½); G3 answered in §6 (missing lemma = q:dyadic for jumps ½ in dual form, which must be non-local; the q:junction route fails in MPS form numerically). All sections §0–§8 written; all runs finished; raw numbers in code_D/RESULTS.txt.

# Constructor D (continuation run): N138, Nazarov's L¹ inequality at Δ = 1

Curated by Paata Ivanisvili

Tags: [proved] = complete proof written here; [conditional on X]; [numerical] = floating-point evidence only, never proof;
[failed] = tried and did not work; [heuristic] = argument with an identified gap.

Notation as in `paper/mps-inequality/main.tex` (version 3): I = [−1/2, 1/2], e_x(t) = e(xt) = e^{2πixt}, f = f_{Λ,a} = Σ a_λ e_λ,
R(λ) = rank of λ in Λ, W(a) = Σ |a_λ|/R(λ), ρ(Λ, a) = ∫_I|f| / W(a), C(1) = inf ρ over finite 1-separated Λ. ‖x‖ = dist(x, Z).
Paper labels: Lemma 6.1 (absorption), 6.2 (Bessel), 6.3 (contour identity), 6.4 (MPS pieces), 6.5 (cutoffs), 6.6 (J bound),
Proposition 6.7 (dual of a lattice run); q:junction = Question "an L¹ junction estimate" of §9. sinc(x) = sin(πx)/(πx) = ∫_I e_x.

## Summary (current)

* **G1 (decide C(1) > 0 / prove q:junction): not decided.** For a single junction of jump ½ with the worst alternating targets,
  the conditions of Question q:junction are met numerically by an explicit, r-independent family of analytic multipliers
  (ρ0 → 0.68, leakage constant ≤ 0.7, θ = ½, r up to 4096; §4.5), and the logarithmic obstruction is removed *provably* in the
  constant-weight two-run model by a "copy" and a "Hilbert profile" in the upper multiplier (§4.1–4.3).
* **G2 (negative search): no counterexample.** For the dyadic sets of Question q:dyadic with jumps ½ and the worst phases of §2.2
  the *exact* dual constant ν(Λ, u) is flat (1.83, 1.84, 1.84 for N = 247, 502, 1013) and from N = 247 on is below the integer
  control (1.87 at N = 502; §5.1).
* **New obstruction (G1/G3):** on the same sets, every dual of the MPS form T = Σ f_j G_j with analytic G_j (one per run or per
  dyadic piece, |G_j| ≤ ν exp(−η Σ_{l>j}|f_l|)) needs ν growing geometrically, ≈ 1.2–1.3 per junction (ν* ≈ 5.9 at 8 junctions),
  and the best *approximate* error tends to 1 geometrically; the same with junction ranks growing by the factor 4, with "phantom"
  continuations, and with multipliers allowed negative frequencies down to −c·(scale), c ≤ 8, which only delays the growth (§5.2–5.6).
  So the route "q:junction, then combine as in Theorem G" fails for q:dyadic with jumps ½ [numerical], although its single-junction
  step holds; an identified mechanism is that the copy at one junction lands on the same-coset run two steps below (§6.2).
* **G3:** the missing lemma is Lemma 6.1 (q:dyadic for jumps ½ in dual form), with the structural constraint that its dual must be
  non-local (Remark 6.3 and §5.5); the smallest open local question is q:junction for general targets (§6.3).

## 0. Claims so far

| # | claim | tag | section |
|---|---|---|---|
| 1 | Exact dual: inf_a ρ(Λ,a) = 1 / max_u ν(Λ,u), so C(1) > 0 iff the interpolation constants ν(Λ,u) are bounded | [proved] (standard) | 2.1 |
| 2 | Phase rule at a jump ½: the cross pairings of the natural pieces have real part −sin ψ times a positive Hilbert sum, ψ = relative phase of the two runs; ψ = π/2 is the worst case | [proved] | 2.2 |
| 3 | Lemma 6.1 needs only the real part of the pairings (one-sided version) | [proved] | 2.3 |
| 4 | The leakage bound in q:junction forces (f_lo G_lo)(−1) = 0 at a jump ½ (for alternating targets: G_lo(−1) = 0) | [proved] | 2.4 |
| 5 | Two-run identities: own pairings are partial sums of G(−z), cross pairings are Hilbert-type sums of them | [proved] | 2.5 |
| 6 | For one junction with the worst targets, the optimal q:junction ansatz has ν*(r) = 1.71, 1.81, 1.90, 1.98, 2.05, 2.10 (r = 16 … 512, no vanishing at −1) and ≈ 1.83, 1.99, 2.12, 2.27, 2.34, 2.4–2.55 (r = 16 … 512, with G_lo(−1) = 0); ρ0 = 1 − 1/ν* | [numerical] | 3 |
| 7 | Window identity Σ_{i=1−m}^{m} 1/(i − d − ½) = −Σ_{k=\|m−d\|+1}^{m+d} 1/(k − ½); the "copy" G₊(−z) = 1 + z^L cancels the cross logarithm onto the lower run exactly up to a term ≤ 2d/(L−d) | [proved] | 4.1 |
| 8 | The Hilbert profile z^L S_N, S_N = Σ_{m≤N}(z^{−m} − z^m)/m, has sup ≤ 2 Si(π) < 3.71, adds c(H_N − H_j) to the own pairings, and its cross pairings onto the lower run are bounded by 70\|c\|/π, uniformly in L, N, d (via D(m) = A_d(m) + A_{L−d}(m), Σ_m \|A_e(m)\|/m ≤ 35) | [proved] | 4.2 |
| 9 | Constant-weight two-run model (L₊ = 2L₋, any relative phase): explicit analytic multipliers G₋ = α(1 − (−z)^P), G₊ = copy + Hilbert profile, with sup ≤ C(\|α\| + \|a_0\|) and G₋(−1) = 0, make every pairing equal to a constant plus an error bounded uniformly in the run lengths (no logarithm survives) | [proved] | 4.3 |
| 10 | Hardy–Nehari: coefficients prescribed on K ⊂ [0, L) with \|γ_k\| ≤ c/(L − k) extend to G ∈ H^∞ with ‖G‖∞ ≤ πc | [proved] | 4.4 |
| 11 | An explicit 21-shape family (shapes rescaled with r, coefficients by an SOCP) meets all conditions of q:junction at one junction with the worst alternating targets: ρ0 = 0.603, 0.640, 0.657, 0.667, 0.673, 0.676, 0.678, 0.680 (r = 32 … 4096), leakage ≤ 0.70 min(R/r, r/R)^{1/2} (≤ 0.65 for r ≥ 64), G_lo(−1) = 0; ρ0(r) of a fixed family converges | [numerical]; convergence [heuristic] | 4.5 |
| 12 | Exact dual for the q:dyadic sets with jumps ½ and worst phases: ν = 1.73, 1.79, 1.82, 1.82, 1.83, 1.84, 1.84–1.85 (m = 3 … 9, N ≤ 1013); integer controls 1.52 … 1.87 (m = 3 … 8), larger from m = 7 on | [numerical] | 5.1 |
| 13 | MPS-form duals on the same sets: ν* = 1.56, 1.89, 2.34, 2.77, 3.53, 4.4–4.5, 5.8–6.0 per run (m = 3 … 9), 1.56 … 3.5 per dyadic piece (m = 4 … 8); with junction ranks ×4: 1.22, 1.42–1.47, 2.14–2.40 (m = 2, 3, 4); integer controls 1.02–1.04 | [numerical] | 5.2, 5.3 |
| 14 | Phantom continuations (1.29 … 2.14, m = 4 … 7) and multipliers with negative frequencies down to −c·scale (c = 1, 2, 4; for c = 8 the values start rising at m = 7, 8) lower ν* but do not stop the growth; approximate pairings: ρ_apx = 0.355, 0.459, 0.555, 0.623, 0.704 (m = 3 … 7) → 1 | [numerical] | 5.4–5.6 |
| 15 | Same-coset images: in a chain with alternating cosets the copy term a z^L of the multiplier of run i+1 contributes exactly a R(λ)/R(λ+L) ū_λ u_{λ+L} to the relative pairing at λ ∈ run i−1 (= −a R(λ)/R(λ+L) for the worst phases) | [proved] (one line); the resulting cascade [heuristic] | 6.2 |
| 16 | The telescoping bound \|Σ f_j G_j\| ≤ ν e^{ηB}/η needs only \|G_j\| ≤ ν e^{−ηΣ_{l>j}\|f_l\|}, not analyticity; so Lemma 6.2 (two-sided local multipliers) would imply q:dyadic for jumps ½ | [proved] | 6.3 |
| 17 | With unrestricted spectrum the form Σ f_j G_j, \|G_j\| ≤ ν e^{−ηS_j}, contains every bounded T (ν ≤ ‖T‖ η/(1 − e^{−η})) | [proved] | 6.3 (Remark 6.3) |
| 18 | The route "q:junction + combination in MPS form as in Theorem G" for q:dyadic with jumps ½ | [failed] (numerically; §5.2–5.6) | 6.2 |
| 19 | Missing lemma: Lemma 6.1 (= q:dyadic for jumps ½ in dual form), non-local; open local question (Q): q:junction for general targets | [open] | 6.3 |

## 1. Literature check (arXiv API and OpenAlex, 2020–2026)

Queries (titles/abstracts): "Littlewood conjecture" with "L1" / "exponential sums" / "non-integer frequencies"; "McGehee Pigno Smith";
"Konyagin" with "L1 norm"; "Nazarov" with "L1" / "exponential sums" / "real frequencies"; "Ingham inequality L1"; "Hardy inequality exponential sums";
"Kadec 1/4" with "L1" / "L^p"; "half-integer" / "junction" with "exponential sums". Relevant hits:

* P. Jaming, K. Kellay, C. Saba, *The Littlewood problem and non-harmonic Fourier series*, arXiv 2303.10919, and P. Jaming, K. Kellay, C. Saba, Y. Wang, arXiv 2409.07093:
  Nazarov-type L¹ lower bounds for Δ-separated real frequencies with Δ > 1, weighted versions, and examples; the case Δ = 1 is left open.
* P. Jaming, C. Saba, survey arXiv 2311.17714: states the question of a uniform constant as Δ ↓ 1 as open.
* arXiv 2610.14981 (Kahane's conjecture on L¹ norms of exponential sums): uses the weighted inequality of 2303.10919 for Δ > 1; nothing at Δ = 1.
* arXiv 2603.15193 ("curved" Ingham inequalities): L² only.
* Arefev–Semenov (J. Math. Anal. Appl. 2026), exactness of weighted exponential systems with a defect: completeness/exactness (Kadec-type), not L¹ sums.
* Bloom–Green arXiv 2602.16482 and Alsalem arXiv 2612.03970: integer frequencies (inverse and strong forms of Littlewood); not the real-frequency case.
* Classical background used below: Hardy's inequality Σ_{n≥0}|ĥ(n)|/(n+1) ≤ π‖h‖_{L¹(T)} for h ∈ H¹ (Duren, *Theory of H^p spaces*, §3.6);
  Levinson's and Ingham's examples at shift ½ (the extremal case of Kadec's ¼ theorem); Lyubarskii–Seip (1997) on |x|^{α} weights and A_p for
  sampling/interpolation in Paley–Wiener spaces, which is the L^p analogue of the criticality of the shift ½ (A_2 fails exactly there).

Nothing found states or proves C(1) > 0, a junction estimate of the type of Question q:junction, or an L¹ estimate across a half-integer shift.
The statements below marked [proved] are elementary; I did not find them stated in this form, but I do not claim novelty for §2.1, which is
the standard Hahn–Banach duality.

## 2. Exact reformulations

### 2.1 The exact dual [proved, standard]

For finite Λ and unimodular u = (u_λ) put
ν(Λ, u) = min { ‖T‖_{L^∞(I)} : ∫_I e_λ T = u_λ / R(λ) for all λ ∈ Λ }.

**Claim 1.** inf_{a≠0} ρ(Λ, a) = 1 / max_u ν(Λ, u). Hence C(1) > 0 if and only if sup ν(Λ, u) < ∞ over all finite 1-separated Λ and unimodular u.

*Proof.* Let E = span{e_λ : λ ∈ Λ} ⊂ L¹(I) and, for fixed u, let ℓ_u(Σ a_λ e_λ) = Σ a_λ u_λ / R(λ) (well defined: the e_λ are linearly
independent on I). If T ∈ L^∞(I) has ∫_I e_λ T = u_λ/R(λ) for all λ, then ℓ_u(f) = ∫_I f T, so ‖ℓ_u‖_{E→C} ≤ ‖T‖_∞. Conversely, by the
Hahn–Banach theorem ℓ_u extends to L¹(I) with the same norm, and (L¹)^* = L^∞ gives such a T with ‖T‖_∞ = ‖ℓ_u‖. So the minimum exists and
ν(Λ, u) = ‖ℓ_u‖.
(≥) Given a ≠ 0 put u_λ = ā_λ/|a_λ| (u_λ = 1 if a_λ = 0). Then ℓ_u(f) = W(a), so W(a) ≤ ν(Λ, u) ∫_I|f|, i.e. ρ(Λ, a) ≥ 1/ν(Λ, u) ≥ 1/max_u ν.
(≤) Fix u. E is finite dimensional, so there is f = Σ a_λ e_λ with ∫_I|f| = 1 and ℓ_u(f) = ‖ℓ_u‖ (multiply by a unimodular constant).
Then W(a) ≥ |Σ a_λ u_λ/R(λ)| = ν(Λ, u), so ρ(Λ, a) ≤ 1/ν(Λ, u). The maximum over u exists because ν(Λ, ·) is continuous on the torus. ∎

So every proof of C(1) > 0 must, in effect, interpolate the data u_λ/R(λ) on Λ by Fourier transforms of bounded functions on I with a
uniform bound; the MPS dual functions do this approximately, and Lemma 6.1 absorbs the error.

### 2.2 Cross pairings at the jump ½: the phase rule [proved]

**Lemma 2.2.** If x ∈ ½ + Z then e(−x/2) ∫_I e_x = −i/(πx).

*Proof.* e(−x/2) sinc(x) = (cos πx − i sin πx) sin πx / (πx), and cos πx = 0, sin²πx = 1 for x ∈ ½ + Z. ∎

Consider a lattice run Γ⁻ ⊂ c + Z below a lattice run Γ⁺ ⊂ c + ½ + Z, with *alternating* targets u_λ = φ₋ e(λ/2) on Γ⁻ and u_μ = φ₊ e(μ/2) on Γ⁺
(|φ±| = 1), and write φ₊ φ̄₋ = e^{iψ}. Take the natural pieces f₋ = Σ_{λ∈Γ⁻} u_λ e_{−λ}/R(λ), f₊ = Σ_{μ∈Γ⁺} u_μ e_{−μ}/R(μ).

**Claim 2.** For λ ∈ Γ⁻ and μ ∈ Γ⁺,
R(λ) ū_λ ∫_I e_λ f₊ = i e^{iψ} (1/π) Σ_{μ'∈Γ⁺} R(λ)/(R(μ')(μ'−λ)),  R(μ) ū_μ ∫_I e_μ f₋ = −i e^{−iψ} (1/π) Σ_{λ'∈Γ⁻} R(μ)/(R(λ')(μ−λ')).
Both sums are positive. Hence the real parts of both relative cross pairings equal −sin ψ times a positive sum, which near the junction is
≈ (1/π) log(r/d) at rank distance d from the junction (r = rank of the junction).

*Proof.* ū_λ u_{μ'} = e^{iψ} e((μ'−λ)/2) and λ − μ' ∈ ½ + Z, so by Lemma 2.2 with x = λ − μ':
ū_λ u_{μ'} ∫_I e_{λ−μ'} = e^{iψ} e(−x/2) sinc(x) = −i e^{iψ}/(π(λ−μ')) = i e^{iψ}/(π(μ'−λ)). Sum over μ' with weights R(λ)/R(μ').
Similarly ū_μ u_{λ'} = e^{−iψ} e((λ'−μ)/2), and with x = μ − λ' ∈ ½ + Z, e(−x/2) sinc(x) = −i/(πx). Finally Re(i e^{iψ}) = Re(−i e^{−iψ}) = −sin ψ. ∎

So ψ = π/2 (the upper run's phase is i times the alternating continuation of the lower run's phase) is the worst case: the natural dual
then *undershoots* by ≈ (1/π) log(r/d) on both sides; ψ = −π/2 overshoots on both sides (harmless for the one-sided criterion of §2.3);
ψ ∈ {0, π} gives purely imaginary cross terms. This matches the numerics (§3: the optimal ρ0 at r = 16 is 0.41 at ψ = π/2 and 0 for
ψ ∈ [240°, 300°]).

### 2.3 One-sided absorption [proved]

**Claim 3.** Lemma 6.1 remains true if its first hypothesis is replaced by Re(ū_λ ∫_I e_λ T) ≥ (1 − ρ0) w_λ (λ ∈ Γ) — here u_λ is as in
Lemma 6.1, i.e. u_λ = ā_λ/|a_λ|, and the hypothesis is read with this u.

*Proof.* The proof of Lemma 6.1 uses the first hypothesis only through Re Σ_{λ∈Γ} a_λ ∫_I e_λ T ≥ (1−ρ0) Σ_{λ∈Γ} |a_λ| w_λ.
Since a_λ u_λ = |a_λ| and |u_λ| = 1 we have a_λ = |a_λ| ū_λ, so Re(a_λ ∫_I e_λ T) = |a_λ| Re(ū_λ ∫_I e_λ T) ≥ (1−ρ0)|a_λ| w_λ. ∎

(Trivial, but it matters for the junction: by §2.2 only the phase ψ ≈ π/2 is a genuine obstruction for the natural pieces.)

### 2.4 The leakage condition of q:junction forces vanishing at z = −1 [proved]

**Claim 4.** In the setting of Question q:junction let Γ⁻ ⊂ c + Z lie below Γ⁺ ⊂ c + ½ + Z, let Z⁻ = Z ∩ Γ⁻ (the "lower piece" frequencies) and
write the part of T built from Z⁻ as V_- = f_lo G_lo with f_lo = Σ_{λ∈Z⁻} u_λ e_{−λ}/R(λ). Let s_0 = max Z⁻ and V := e_{s_0} V_- ∈ H^∞.
Then for every μ ∈ c + ½ + Z with μ > s_0,
∫_I e_μ V_- = (sin π(μ − s_0)/π) ∫_0^1 ρ^{μ−s_0−1} V(−ρ) dρ,  and  (μ − s_0) |∫_I e_μ V_-| → |V(−1)|/π as μ → ∞,
because |sin π(μ − s_0)| = 1 and V is continuous on [−1, 0] (V is a polynomial times G_lo; for G_lo ∈ H^∞ use the radial limit).
The pieces built from Γ⁺ ∩ Z pair to zero with every μ ∈ Γ⁺ above the zone (same coset, one-sided spectrum, Lemma 6.4(iv) of the paper).
Hence, if Γ⁺ continues far above the zone (consecutive half-integers, so R(μ)/(μ − s_0) → 1), the bound |∫ e_μ T| ≤ (C/R(μ))(r/R(μ))^θ of q:junction forces
V(−1) = 0, i.e. (f_lo G_lo)(−1) = 0. For alternating targets f_lo(−1) = Σ_{λ∈Z⁻} 1/R(λ) ≈ log 2 ≠ 0, so G_lo(−1) = 0.

*Proof.* The first identity is Lemma 6.3 (contour identity) applied to V and s = μ − s_0 > 0, since e_μ V_- = e_{μ−s_0} V. For the limit,
∫_0^1 ρ^{s−1} V(−ρ) dρ = V(−1)/s + ∫_0^1 ρ^{s−1}(V(−ρ) − V(−1)) dρ and the last integral is o(1/s) by continuity of V at −1 (dominated
convergence after the substitution ρ = 1 − v/s). The value f_lo(−1): at t = 1/2, e_{−λ}(1/2) = e(−λ/2) and u_λ = φ e(λ/2) for alternating
targets, so f_lo(−1) = φ Σ 1/R(λ). ∎

This is why the paper's cutoffs vanish at z = −1; any construction for q:junction at a jump ½ needs G_lo(−1) = 0 (or f_lo(−1) = 0).

### 2.5 Two-run identities [proved]

Model: Γ⁻ = {J − L₋, …, J − 1} ⊂ Z and Γ⁺ = {J + ½, …, J + ½ + L₊ − 1} ⊂ Z + ½ (consecutive elements of each coset, gap 3/2 at the junction),
alternating targets as in §2.2, pieces f± as in §2.2, multipliers G± ∈ H^∞ with Taylor coefficients ĝ±_k, and h±_k := (−1)^k ĝ±_k (the
Taylor coefficients of G±(−z)). Put w = e^{iψ}. Then, with all sums finite when G± are polynomials:

(a) own pairings: for λ' ∈ Γ⁻ with n = #{λ ∈ Γ⁻ : λ ≥ λ'},  R(λ') ū_{λ'} ∫_I e_{λ'} f₋ G₋ = Σ_{k=0}^{n−1} h⁻_k R(λ')/R(λ'+k);
and the same on Γ⁺ with h⁺.

(b) cross pairing onto Γ⁺:  R(μ) ū_μ ∫_I e_μ f₋ G₋ = −i w̄ (1/π) Σ_{k≥0} h⁻_k N_μ(k),  N_μ(k) = Σ_{λ∈Γ⁻} R(μ)/(R(λ)(μ − λ + k)) > 0.

(c) cross pairing onto Γ⁻:  R(λ) ū_λ ∫_I e_λ f₊ G₊ = −i w (1/π) Σ_{k≥0} h⁺_k M_λ(k),  M_λ(k) = Σ_{μ∈Γ⁺} R(λ)/(R(μ)(λ − μ + k)).

*Proof.* ∫_I e_x = δ_{x,0} for x ∈ Z, which gives (a) since ū_{λ'} u_{λ'+k} = e(k/2) = (−1)^k. For (b), with x = μ − λ + k ∈ ½ + Z,
ū_μ u_λ ĝ_k = w̄ e((λ − μ)/2) ĝ_k = w̄ e((k − x)/2) ĝ_k = w̄ h_k e(−x/2), and Lemma 2.2 gives e(−x/2) sinc(x) = −i/(πx).
(c) is the same computation with x = λ − μ + k. ∎

Consequences used below. With constant weights (R ≡ r on the zone, the local model), (a) says the own pairing at rank distance n from the
top of a run is the partial sum S_n = Σ_{k<n} h_k; (b) has a kernel that is positive, decreasing in k, with
N_μ(0) ≈ log(L₋/d) at distance d from the junction; summation by parts gives Σ_k h⁻_k N_μ(k) = Σ_{n≥1} S⁻_n (N_μ(n−1) − N_μ(n)) with
positive weights summing (over n ≤ L₋) to ≈ log(L₋/d): **the cross pairing of the lower piece onto the upper run is a positive average, over
the logarithmic scales between d and L₋, of the lower own partial sums.** If those are ≈ 1 (which the lower targets require unless the upper
piece carries the lower run's moments), this cross term is ≈ −i w̄ (1/π) log(L₋/d) whatever G₋ is: the lower multiplier cannot cancel its own
cross logarithm, and the upper multiplier must do it through its own pairings, i.e. its partial sums S⁺_n must contain a term
≈ (1/π) log(L₊/(L₊ − n)) as n ↑ L₊. In (c) the kernel M_λ(k) = Σ_{j=k−L₊+1}^{k} 1/(j − a) (constant weights, a = rank distance + ½) is a
discrete Hilbert transform of the indicator of the run: it is ≈ −log(L₊/a) at k = 0 and ≈ +log(L₊/a) at k = L₊, which is what makes the
"copy" mechanism of §4 work.

## 3. Numerical test of Question q:junction at one junction [numerical]

Set-up (`code_D/qjunction_socp.py`, `code_D/qjunction_lawson.py`): Λ = {0, 1, …, r−2} ∪ (r − 1/2 + {0, 1, …, n₊−1}), so the rank of the
first half-integer is r; zone Z = {r/2 ≤ R < 2r}; pieces f_lo (ranks [r/2, r), integers) and f_hi (ranks [r, 2r), half-integers) — these
are exactly the dyadic pieces of q:junction when r is a power of 2. Multipliers G_lo, G_hi are polynomials of degree K = 4r (K = 2r, 3r, 6r
tested), |G_lo| ≤ ν exp(−η|f_hi|) (η = 0.03), |G_hi| ≤ ν on a grid of 8(K+1) points. ν*(r) = least ν for which the zone pairings are
*exactly* u_λ/R(λ); then T/ν* satisfies q:junction's zone condition with ρ0 = 1 − 1/ν*, and conversely the SOCP optimum of the relative
error (which allows inexact pairings) agrees with 1 − 1/ν* to 3 decimals (it equioscillates: all zone pairings ≈ (1 − ρ0) u_λ/R(λ)).
Lawson's algorithm gives a certified bracket for ν* on the grid (lower bound from the weighted L² dual, upper bound from the iterate).
Targets: "altp90" = alternating targets with ψ = π/2 (worst case by §2.2).

| r | ν* (free) | ρ0 (free) | ν* (G_lo(−1) = 0) | ρ0 (G_lo(−1) = 0) |
|---|---|---|---|---|
| 8 | 1.590 (SOCP) | 0.371 | 1.660 (SOCP) | 0.398 |
| 16 | [1.708, 1.713] | 0.415 | [1.832, 1.838] | 0.455 |
| 32 | [1.810, 1.814] | 0.448 | [1.982, 1.990] | 0.496 |
| 64 | [1.900, 1.907] | 0.474 | [2.114, 2.136] | 0.529 |
| 128 | [1.977, 1.983] | 0.495 | [2.227, 2.315] | 0.55–0.57 |
| 256 | [2.042, 2.049] | 0.511 | [2.321, 2.368] | 0.57–0.58 |
| 512 | [2.096, 2.104] | 0.523 | [2.399, 2.554] | 0.58–0.61 |

Further observations [numerical]: (i) other targets are much easier: at r = 32, ρ0 = 0.065 for u ≡ 1, 0.057 for random phases, 0.24 for
ψ = 0, 0.45 for ψ = π/2; a phase scan at r = 16 gives the maximum at ψ = π/2 and ρ0 = 0 for ψ ∈ [240°, 300°], as predicted by §2.2.
(ii) Increasing K beyond 4r changes ν* little (r = 32: ρ0 = 0.484, 0.456, 0.446, 0.438 for K = 2r, 3r, 4r, 6r). (iii) With C = 1, θ = ½ the
leakage condition of q:junction is not binding once G_lo(−1) = 0 is imposed (leakage ratios 0.59, 0.66, 0.71 at r = 8, 16, 32).
(iv) The optimal G_hi has a block of large coefficients at k ≈ r + 1 (a "copy" of the constant term, see §4) and its partial sums of
G_hi(−z) rise like a logarithm as k ↑ r; the optimal G_lo has G_lo(−1) ≈ −0.92 when G_lo(−1) is not constrained.

Reading of the table: the increments of ν* per doubling of r are 0.10, 0.09, 0.08, 0.065, 0.055 (free), i.e. decreasing roughly like
0.5/log₂ r. This is consistent both with convergence (a geometric fit gives ν*(∞) ≈ 2.4 free, ≈ 2.8 with vanishing) and with growth like
0.5 log log r; the table alone cannot distinguish these. §4.5 settles this numerically in favour of boundedness: an explicit family of
multipliers whose shapes are rescaled with r (a subset of the ansatz above) already gives ρ0(r) ≤ 0.680 for all r ≤ 4096, with
increments that decrease geometrically; since the optimum over the full ansatz is at least as good, ρ0*(r) ≤ 0.69 for r ≤ 4096.

## 4. One junction: how bounded analytic multipliers remove the logarithm

Model for §4.1–4.3: the two-run model of §2.5 with constant weights (every ratio R(·)/R(·) replaced by 1), Γ⁻ = {J − L₋, …, J − 1},
Γ⁺ = {J + ½, …, J + ½ + L₊ − 1}, alternating targets with relative phase w = e^{iψ}, and h±_k = Taylor coefficients of H±(z) := G±(−z),
S±_n = Σ_{k<n} h±_k. For λ = J − d ∈ Γ⁻ (1 ≤ d ≤ L₋) and μ = J + ½ + j ∈ Γ⁺ (0 ≤ j < L₊) the kernels of §2.5(b), (c) are
M(k) = Σ_{i=0}^{L₊−1} 1/(k − a − i) (a = d + ½) and N(k) = Σ_{d'=1}^{L₋} 1/(j + d' + ½ + k), and the own pairings are S⁻_d at λ and
S⁺_{L₊−j} at μ. In the zone of q:junction (r = rank of the junction, a power of 2) the two dyadic pieces are the last r/2 elements of
Γ⁻ and the first r elements of Γ⁺, so the model relevant for the zone has L₋ = r/2, L₊ = r. Write g(k) = 1/(k − ½), H_n = Σ_{m≤n} 1/m.

### 4.1 The window identity and the copy [proved]

**Lemma 4.1.** For integers e, m ≥ 1,  A_e(m) := Σ_{i=1−m}^{m} 1/(i − e − ½) = −Σ_{k=|m−e|+1}^{m+e} g(k).

*Proof.* With k = i − e, A_e(m) = Σ_{k=1−m−e}^{m−e} g(k). Since g(1 − k) = −g(k), Σ_{k=1−n}^{n} g(k) = 0 for every n ≥ 0, so
A_e(m) = Σ_{k=1−(m+e)}^{m+e} g − Σ_{k=m−e+1}^{m+e} g = −Σ_{k=m−e+1}^{m+e} g. If m ≥ e every index of the last sum is ≥ 1. If m < e, the
indices from m − e + 1 = 1 − (e − m) to e − m contribute 0, and what remains is Σ_{k=e−m+1}^{e+m} g. ∎
(Also checked in exact rational arithmetic for e < 12, m < 40.)

**Corollary 4.1 (the copy).** M(k) = Σ_{i=k−L₊+1}^{k} 1/(i − a) (substitute i ← k − i), hence M(0) + M(L₊) = Σ_{i=1−L₊}^{L₊} 1/(i − a) =
A_d(L₊), and for d ≤ L₊/2:  |M(0) + M(L₊)| = Σ_{k=L₊−d+1}^{L₊+d} g(k) ≤ 2d/(L₊ − d + ½) ≤ 2.

So if H₊ has the coefficients a_0 at both k = 0 and k = L₊ (the "copy" a_0(1 + z^{L₊})), the cross pairing §2.5(c) onto Γ⁻ contains
a_0(M(0) + M(L₊)), bounded, instead of a_0 M(0) ≈ −a_0 log((L₊ + d)/d); the own pairings on Γ⁺ (partial sums S⁺_n, n ≤ L₊) do not see
the coefficient at L₊; and |1 + z^{L₊}| ≤ 2. The cancellation uses that the window [1 − L₊, L₊] is symmetric about ½, i.e. the half-integer
offset. For d close to L₊ (ranks R(λ) = r − d ≪ r, below the zone) A_d(L₊) ≈ −log(4L₊); with the true weights the relative pairing there
carries the factor R(λ)/R(μ) ≈ R(λ)/r, which is why the leakage condition of q:junction survives it (§4.5).

### 4.2 The Hilbert profile [proved]

For N ≥ 1 put S_N(z) := Σ_{m=1}^{N} (z^{−m} − z^{m})/m.

**Lemma 4.2.** (a) sup_{|z|=1} |S_N(z)| ≤ 2 Si(π) < 3.71 for all N, where Si(π) = ∫_0^π (sin x/x) dx ≈ 1.852.
(b) If H₊ contains the term c z^{L₊} S_N with N ≤ L₊, this term adds c(H_N − H_j) to the own pairing S⁺_{L₊−j} at μ = J + ½ + j when
j < N, and nothing when j ≥ N.
(c) It adds −i w (c/π) Σ_{m=1}^{N} D(m)/m to the cross pairing at λ = J − d, where D(m) := M(L₊ − m) − M(L₊ + m). For 1 ≤ d < L₊,
D(m) = A_d(m) + A_{L₊−d}(m), and Σ_{m≥1} |A_e(m)|/m ≤ 35 for every e ≥ 1; hence |Σ_{m=1}^{N} D(m)/m| ≤ 70, uniformly in N, L₊, d.

*Proof.* (a) For z = e^{iθ}, S_N = −2i Σ_{m≤N} sin(mθ)/m, and the partial sums of Σ sin(mθ)/m are bounded by Si(π) (the classical
Gibbs bound; Fejér, Jackson, Gronwall).
(b) z^{L₊} S_N has coefficient 1/m at L₊ − m and −1/m at L₊ + m (1 ≤ m ≤ N). S⁺_{L₊−j} = Σ_{k<L₊−j} h⁺_k contains the coefficient at
L₊ − m iff m > j.
(c) The first statement is §2.5(c) for these coefficients. As functions of i ∈ Z, 1_{[1−m, L₊−m]} − 1_{[1+m, L₊+m]} =
1_{[1−m, m]} − 1_{[L₊−m+1, L₊+m]} (check the cases 2m ≤ L₊ and 2m > L₊), so by the form of M in Corollary 4.1, D(m) = A_d(m) − B(m)
with B(m) = Σ_{i=L₊−m+1}^{L₊+m} 1/(i − a) = Σ_{k=L'−m+1}^{L'+m} g(k), L' := L₊ − d ≥ 1. The reflection argument of Lemma 4.1 gives
B(m) = Σ_{k=|m−L'|+1}^{m+L'} g(k) = −A_{L'}(m). Now fix e ≥ 1. |A_e(m)| = Σ_{k=|m−e|+1}^{m+e} g(k) has min(2m, 2e) terms.
If m ≤ e/2, each term is ≤ 1/(e − m + ½) ≤ 2/e, so |A_e(m)|/m ≤ 4/e, and these m contribute ≤ 2.
If m ≥ 2e, each term is ≤ 1/(m − e + ½) ≤ 2/m, so |A_e(m)|/m ≤ 4e/m², and these m contribute ≤ 4e/(2e − 1) ≤ 4.
If e/2 < m < 2e: for integers 1 ≤ p ≤ q, Σ_{k=p}^{q} g(k) ≤ g(p) + ∫_p^q dx/(x − ½) ≤ 2 + log(2q/(2p − 1)); with p = |m − e| + 1 and
q = m + e < 3e this gives |A_e(m)| ≤ 2 + log(6e/(|m − e| + 1)). There are fewer than 3e/2 such m, 1/m < 2/e, and each value
j = |m − e| ∈ [0, e] occurs at most twice, so these m contribute at most (2/e)[3e + 2 Σ_{j=0}^{e} log(6e/(j + 1))]; and
Σ_{j=0}^{e} log(6e/(j+1)) = (e+1) log(6e) − log((e+1)!) ≤ (e+1)(log(6e/(e+1)) + 1) ≤ 2e(log 6 + 1) < 5.6e (using log n! ≥ n log n − n).
So these m contribute < 2(3 + 11.2) = 28.4, and the total is < 35. ∎

(Numerically Σ_m |A_e(m)|/m ≈ 4.9 for large e; in the continuum limit A_e(xe) → log(|1 − x|/(1 + x)), whose integral against dx/x over
(0, ∞) is −π²/2, and over (0, 1) is −π²/4. So for 1 ≪ d ≪ L₊ and N = L₊, Σ_m D(m)/m ≈ −π²/2 − π²/4 = −3π²/4 ≈ −7.40 [heuristic];
computed directly from the definition of M, Σ_{m=1}^{L₊} D(m)/m lies in [−7.8, −6.5] for all L₊ ≤ 200, d ≤ L₊/2 tested, and the identities
of Corollary 4.1 and Lemma 4.2(c) hold to rounding error.)

### 4.3 The constant-weight two-run model: no logarithm survives [proved]

**Proposition 4.3.** In the model with L₊ = 2L₋ (as in the zone), let α, a_0 ∈ C, P ≥ L₋, c := i w̄ α/π, and
H₋(z) = α(1 − z^P),  H₊(z) = a_0(1 + z^{L₊}) + c z^{L₊} S_{L₊}(z),  G±(z) = H±(−z).
Then |G₋| ≤ 2|α|, |G₊| ≤ 2|a_0| + 3.71|c|, G₋(−1) = 0, and the total relative pairings (own + cross) are
on Γ⁻:  α + E⁻(d),  |E⁻(d)| ≤ (2|a_0| + 70|c|)/π  (1 ≤ d ≤ L₋);   on Γ⁺:  a_0 + c E⁺(j),  |E⁺(j)| ≤ 3  (0 ≤ j < L₊),
uniformly in L₋. Without the copy and the profile (H₊ ≡ a_0) the errors are ≈ (|a_0|/π) log(L₊/d) on Γ⁻ and ≈ (|α|/π) log(L₋/j) on Γ⁺.

*Proof.* On Γ⁻: the own pairing at λ = J − d is S⁻_d = α because d ≤ L₋ ≤ P. The coefficients of H₊ are a_0 + c/L₊ at 0, a_0 at L₊,
c/m at L₊ − m and −c/m at L₊ + m (1 ≤ m ≤ L₊; the term m = L₊ is the c/L₊ at 0), so Σ_k h⁺_k M(k) = a_0(M(0) + M(L₊)) +
c Σ_{m=1}^{L₊} D(m)/m, and §2.5(c), Corollary 4.1 (d ≤ L₋ = L₊/2) and Lemma 4.2(c) give the bound. On Γ⁺: the own pairing at
μ = J + ½ + j is S⁺_{L₊−j} = a_0 + c(H_{L₊} − H_j) by Lemma 4.2(b) (the copy coefficient at L₊ is not in S⁺_n for n ≤ L₊). By §2.5(b),
the cross pairing is −i w̄ (α/π)(N(0) − N(P)) = −c(N(0) − N(P)). So E⁺(j) = H_{L₊} − H_j − N(0) + N(P), where
N(0) = Σ_{m=j+1}^{j+L₋} 1/(m + ½). Now 0 ≤ Σ_{m≥1}(1/m − 1/(m + ½)) ≤ Σ_m 1/(2m²) < 1; |Σ_{m=j+1}^{L₊} 1/m − Σ_{m=j+1}^{j+L₋} 1/m| ≤
|log(L₊/(j + L₋))| ≤ log 2 because L₊/2 ≤ j + L₋ < 3L₊/2; and 0 ≤ N(P) ≤ L₋/(P + ½) < 1. So |E⁺| < 3. The sup bounds follow from
|1 ± z^n| ≤ 2 and Lemma 4.2(a), and G₋(−1) = H₋(1) = 0. ∎

So in the model every logarithm is removed by bounded analytic multipliers: the copy kills the cross logarithm of the upper piece, the
profile's own pairings cancel the cross logarithm of the lower piece (which the lower multiplier cannot cancel itself, §2.5), and the
profile's own cross pairing is bounded. The proposition gives bounded errors, not errors < 1: for α = a_0 = 1, ψ = π/2, the heuristic
continuum value gives E⁻ ≈ −3/4 in the bulk. Making the errors < 1 with the true weights is done numerically in §4.5.

### 4.4 A general extension lemma [proved]

**Lemma 4.4.** Let L ≥ 1, K ⊂ {0, …, L − 1}, and γ_k ∈ C with |γ_k| ≤ c/(L − k) (k ∈ K). Then there is G ∈ H^∞ with Ĝ(k) = γ_k (k ∈ K)
and ‖G‖∞ ≤ πc.

*Proof.* Let H¹₀ = {φ ∈ L¹(T): φ̂(n) = 0 for n ≤ 0}. Its annihilator in L^∞ under ⟨G, φ⟩ = ∫_T Gφ dm is H^∞ (∫Gz^n = Ĝ(−n) = 0 for
all n ≥ 1), so (L¹/H¹₀)* = H^∞ isometrically. On the subspace of L¹/H¹₀ spanned by the classes of z̄^k (k ∈ K) define
ℓ(Σ β_k z̄^k) = Σ β_k γ_k. If p = Σ_{k∈K} β_k z̄^k and φ ∈ H¹₀, then q := p − φ has q̂(−k) = β_k for k ∈ K and q̂(n) = 0 for n < −(L−1),
so F := z^{L−1} q ∈ H¹ with ‖F‖₁ = ‖q‖₁ and F̂(L − 1 − k) = β_k. Hardy's inequality Σ_{n≥0} |F̂(n)|/(n + 1) ≤ π‖F‖₁ gives
|ℓ(p)| ≤ c Σ_{k∈K} |β_k|/(L − k) ≤ πc‖p − φ‖₁. Taking the infimum over φ, ‖ℓ‖ ≤ πc; extend ℓ by Hahn–Banach and represent it by
G ∈ H^∞, ‖G‖∞ ≤ πc; then Ĝ(k) = ⟨G, z̄^k⟩ = γ_k. ∎

Use: with the true weights (R between r/2 and 2r on the zone) the profile that the upper multiplier needs below L₊ has coefficients
≈ (bounded weight factor)/(π(L₊ − k)); Lemma 4.4 shows that every such pattern is realized by a bounded analytic multiplier, with the
coefficients at k ≥ L₊ left free. It gives no control of the cross pairings of the extension onto Γ⁻; the explicit antisymmetric
extension z^{L₊} S_N (norm ≤ 3.71c instead of πc) does, by Lemma 4.2(c).

### 4.5 Explicit r-independent multipliers with the true weights [numerical]

Script `code_D/qjunction_explicit.py`. Same Λ, zone, pieces and constraints as §3 (true weights 1/R(λ), worst targets ψ = π/2,
|G_lo| ≤ exp(−η|f_hi|) with η = 0.03, |G_hi| ≤ 1, G_lo(−1) = 0 imposed, |Γ⁺| = 8r), but G_lo, G_hi are restricted to linear
combinations of fixed shapes rescaled with r, in the variable −z: monomials z^{⌊pr⌋} and profiles z^{⌊pr⌋} S_{⌊nr⌋} (sharp or linearly
tapered). Family C = the five shapes of Proposition 4.3 (lower: 1, z^{r/2}; upper: 1, z^r, z^r S_r); family A = 12 shapes; family B =
21 shapes (lists in the script). The coefficients minimize max_{λ∈Z} |R(λ) ∫_I e_λ T − u_λ| (a second-order cone program) with the
sup constraints on 8(K+1) grid points; the sup ratios are then measured on a finer grid (all ≤ 1.003, so dividing T by 1.003 changes
ρ0 by ≤ 0.003), and the leakage constant is max_{λ∉Z} R(λ)|∫_I e_λ T| / min(R(λ)/r, r/R(λ))^{1/2}.

| r | ρ0, family C (5) | ρ0, family A (12) | ρ0, family B (21) | leakage constant (B), θ = ½ | R|∫e_λT| at R = 9r (B) |
|---|---|---|---|---|---|
| 32 | | | 0.6030 | 0.693 | 0.011 |
| 64 | 0.6949 | 0.6579 | 0.6398 | 0.649 | 0.006 |
| 128 | | | 0.6570 | 0.635 | 0.001 |
| 256 | 0.7292 | 0.6891 | 0.6671 | 0.632 | 0.002 |
| 512 | | | 0.6725 | 0.629 | 0.003 |
| 1024 | 0.7518 | 0.7033 | 0.6760 | 0.630 | 0.004 |
| 2048 | 0.7603 | 0.7068 | 0.6782 | 0.631 | 0.004 |
| 4096 | 0.7672 | 0.7092 | 0.6800 | 0.631 | 0.004 |

The increments of ρ0 (family B) per doubling of r are 0.037, 0.017, 0.010, 0.005, 0.004, 0.002, 0.002, and the optimal coefficients are
stable (e.g. lower constant 0.285 / 0.277 and upper copy 0.660 / 0.663 at r = 2048 / 4096). For a fixed family the pairings at a fixed
relative rank R/r, and at a fixed rank distance from the junction, converge as r → ∞ (Riemann sums of scale-invariant kernels, as in
the continuum limits after Lemma 4.2), so ρ0(r) of a fixed family should converge [heuristic]; the extrapolated limit for B is
≈ 0.685–0.69. Without G_lo(−1) = 0, family B gives ρ0 = 0.601 at r = 1024 but far leakage 0.19 instead of 0.004 at R = 9r, as §2.4 predicts.
Family C is Proposition 4.3 with free coefficients; at r = 4096 its optimum is H_lo = 0.384(1 − z^{r/2}) and
H_hi = 0.271 + 0.464 z^r + 0.182 z^r S_r: the copy is ≈ 1.7 times the constant and the profile ≈ 1.5 α/π (both factors are 1 in the
constant-weight model; the rank weights 1/R change by about a factor 2 between a point and its image), and ρ0 = 0.767.

**Conclusion for one junction** [numerical; mechanism proved in the model]: for one junction with jump ½ and the worst alternating
targets, all conditions of Question q:junction (zone accuracy, leakage decay, the form T = Σ f_j G_j with the bounds on G_j) are met,
with ρ0 ≈ 0.69, C ≈ 0.7, θ = ½, η = 0.03, for all r ≤ 4096 tested (|Γ⁻| = r − 1, |Γ⁺| = 8r), by an explicit construction: lower multiplier ≈ constant × (vanishing factor at −1), upper multiplier = constant +
copy at z^r + Hilbert profile ending at z^r, plus small corrections. Missing for a proof at one junction: (i) a rigorous r → ∞ limit and a
certified evaluation of the limiting max error (a finite-dimensional problem); (ii) general targets u: then the own pairings are no longer
partial sums of the multiplier's coefficients, and the copy/profile cancellation would have to be combined with the paper's outer-function
multipliers exp(−η|f|); (iii) other run lengths (|Γ⁺| < r, short lower runs), not tested.

## 5. Many junctions: the dyadic sets of Question q:dyadic with jumps ½ [numerical]

Sets: Λ_m = ∪_{i=1}^{m} (θ_i + {2^i, …, 2^{i+1} − 2}), θ_i = 0 for odd i and ½ for even i ("half"; every junction has jump ½), or all θ_i = 0
("int"). N = |Λ_m| = 2^{m+1} − m − 2. Targets: "worst" u_λ = e(λ/2) i^i on block i, i.e. alternating on each block with relative phase
ψ = π/2 at every junction (the worst case of §2.2 at every junction); "one" u ≡ 1; "best" ψ = −π/2; "randblk" independent uniformly
random phases per block. All brackets are Lawson brackets for the discretized problems (sup norm on a grid of 8× the number of
coefficients, polynomial degree fixed as stated); the upper value is attained by an explicit trigonometric polynomial up to the grid.
Raw output: `code_D/RESULTS.txt`.

### 5.1 The exact dual stays bounded (`code_D/exact_dual_lawson.py`)

ν(Λ, u) = min{‖T‖∞ : ∫_I e_λ T = u_λ/R(λ), λ ∈ Λ} (Claim 1), with T a trigonometric polynomial of degree ≤ 2 max Λ + 8.

| m | N | ν, jumps ½, worst u | ν, integers, u ≡ 1 |
|---|---|---|---|
| 3 | 11 | [1.724, 1.730] | [1.520, 1.524] |
| 4 | 26 | [1.789, 1.793] | [1.633, 1.637] |
| 5 | 57 | [1.815, 1.819] | [1.713, 1.716] |
| 6 | 120 | [1.822, 1.827] | [1.775, 1.778] |
| 7 | 247 | [1.832, 1.836] | [1.825, 1.829] |
| 8 | 502 | [1.839, 1.843] | [1.868, 1.872] |
| 9 | 1013 | [1.842, 1.848] | |

The increments per block are 0.064, 0.026, 0.007, 0.010, 0.007, 0.004 for jumps ½, against 0.113, 0.080, 0.062, 0.050, 0.043 for the integer
sets (θ_i ≡ 0: integers with one missing integer at each junction), and from m = 7 on the jump-½ set with the worst phases is *below*
the integer set with u ≡ 1. So for
these targets the junctions cost nothing in the limit,
consistent with the paper's observation (ratio to consecutive integers increasing from 0.890 to 0.964 for N = 31 … 1023 in sets with
jump ½ at every junction, minimized over a). Other targets on the jump-½ sets: u ≡ 1 gives [1.692, 1.697], [1.752, 1.756], [1.814, 1.818]
and u = e(λ/2) gives [1.564, 1.568], [1.580, 1.584], [1.587, 1.591] for m = 5, 6, 7; so u ≡ 1 grows at the rate of the integer sets (for
which ν is bounded by the theorem of McGehee–Pigno–Smith and Konyagin), and the worst phases of §2.2 are flat. No sign of C(1) = 0 here
(goal G2). (These are values for particular u; inf_a ρ(Λ, a) = 1/max_u ν(Λ, u) also involves the other u.)

### 5.2 MPS-form duals grow geometrically (`code_D/dyadic_mps_lawson.py`)

Ansatz: T = Σ_p f_p G_p over pieces p (one per run, or one per dyadic piece = run ∩ [2^k, 2^{k+1}) in rank, the pieces of q:junction),
f_p = Σ_{λ∈p} u_λ e_{−λ}/R(λ), G_p analytic polynomials of degree 4·(scale of p) + 4, |G_p| ≤ ν exp(−η Σ_{q>p}|f_q|) (η = 0.03),
exact interpolation on all of Λ. ν*(m) = least such ν. Then T/ν* is an MPS-form dual with relative errors ρ0 = 1 − 1/ν* on all of Λ, and
|T| ≤ ν* E_η by the telescoping bound; a bounded ν*(m) is exactly what the route "q:junction + combination as in Theorem G" would
produce for q:dyadic.

| m | N | per run, jumps ½, worst | per dyadic piece, jumps ½, worst | per run, integers, u ≡ 1 | per run, jumps ½, best (ψ = −π/2) |
|---|---|---|---|---|---|
| 3 | 11 | [1.557, 1.561] | | [1.015, 1.018] | |
| 4 | 26 | [1.884, 1.893] | [1.556, 1.561] | [1.018, 1.024] | [0.824, 0.829] |
| 5 | 57 | [2.336, 2.352] | [1.846, 1.854] | [1.020, 1.031] | |
| 6 | 120 | [2.767, 2.775] | [2.234, 2.295] | [1.021, 1.037] | [0.743, 0.756] |
| 7 | 247 | [3.523, 3.544] | [2.753, 2.806] | [1.021, 1.037] | |
| 8 | 502 | [4.394, 4.535] | [3.478, 3.540] | [1.021, 1.036] | [0.767, 0.793] |
| 9 | 1013 | [5.806, 5.987] | | | |

Ratios of consecutive values (per run, worst): 1.21, 1.24, 1.18, 1.27, 1.26, 1.32; per dyadic piece: 1.19, 1.22, 1.23, 1.26. The integer
controls are flat (the MPS form is essentially optimal for them, ν* ≈ 1.02–1.04), and with the favourable phase ψ = −π/2 at every
junction ν* < 1. So the growth is caused by the junctions with the unfavourable phase, and the bracket widths exclude a numerical artefact
of the size of the effect. Random block phases (independent uniform phases per block, one seed): [1.735, 1.745], [2.294, 2.308],
[2.527, 2.544], [2.681, 2.726] for m = 5, 6, 7, 8 (slower growth, ratios 1.32, 1.10, 1.06). Sensitivity at m = 6 (per run, worst):
η = 0.001 instead of 0.03 gives [2.732, 2.746]; degree 8·2^i instead of 4·2^i gives [2.653, 2.670]; so neither the factor
exp(−η Σ|f|) nor the degree causes the growth.

### 5.3 Junction ranks growing by the factor 4

Blocks θ_i + {4^i, …, 4^{i+1} − 2} (so r_{i+1} ≈ 4 r_i, the spacing assumed in the paper's heuristic combination), jumps ½, worst phases.
| m | N | per run, jumps ½, worst | per dyadic piece, jumps ½, worst | per dyadic piece, integers, u ≡ 1 |
|---|---|---|---|---|
| 2 | 58 | [2.313, 2.318] | [1.216, 1.222] | [1.018, 1.032] |
| 3 | 249 | [2.651, 2.661] | [1.422, 1.472] | [1.019, 1.036] |
| 4 | 1016 | | [2.141, 2.405] | [1.012, 1.042] |

So spacing the junctions further apart does not stop the growth of the MPS-form constant (the m = 4 bracket is wide because Lawson's
iteration had not converged after 300 steps; its lower end is the certified one).

### 5.4 Phantom continuations (`code_D/dyadic_phantom_lawson.py`)

Every run except the top one gets an extra MPS piece: its own alternating targets continued on the free positions of its coset inside the
span of the next run (virtual ranks), ordered between the run and the next run, with an analytic multiplier; exact interpolation is
required on Λ only. ν* = [1.285, 1.289], [1.499, 1.503], [1.749, 1.756], [2.126, 2.154] for m = 4, 5, 6, 7 (ratios 1.17, 1.17, 1.22):
lower than without phantoms, but still growing geometrically.

### 5.5 Two-sided multipliers

As §5.2 (one multiplier per run), but G_i may have negative frequencies down to −c·2^i (2^i ≈ length of run i), so the image of a run
can be moved upward by up to c times its length. The bound |G_i| ≤ ν exp(−η Σ_{l>i}|f_l|) is kept (it gives |T| ≤ ν e^{η}/η without
analyticity, §6.3), but the one-sided structure of Lemma 6.4(iv) of the paper is lost.

| m | c = 0 (§5.2) | c = 1 | c = 2 | c = 4 |
|---|---|---|---|---|
| 4 | [1.884, 1.893] | [1.404, 1.410] | [1.263, 1.269] | [1.097, 1.104] |
| 5 | [2.336, 2.352] | [1.604, 1.614] | [1.394, 1.401] | [1.130, 1.151] |
| 6 | [2.767, 2.775] | [2.081, 2.091] | [1.665, 1.677] | [1.145, 1.173] |
| 7 | [3.523, 3.544] | [2.598, 2.649] | [2.098, 2.119] | [1.204, 1.226] |
| 8 | [4.394, 4.535] | [3.316, 3.369] | [2.745, 2.832] | [1.594, 1.722] |

c = 8: [1.074, 1.087], [1.077, 1.083], [1.111, 1.210], [1.170, 1.344] for m = 5, 6, 7, 8 (400 iterations; the certified lower end
at m = 8 exceeds the upper end at m = 6, so the values have started to rise one junction later than for c = 4).
Integer control with c = 2: [0.771, 0.775], [0.771, 0.792] for m = 5, 7. For c = 1, 2 the growth is geometric (ratios ≈ 1.25–1.3 for
m ≥ 6). For c = 4 (the image of a run may reach about two runs up) the values stay near 1.1–1.25 up to m = 7 and then jump at m = 8 (the
certified lower end 1.594 exceeds the m = 7 upper end 1.226); so a fixed negative extent only delays the growth, and the onset moves
later as c grows (roughly by one junction per doubling of c, as far as m ≤ 8 shows).

### 5.6 Approximate instead of exact pairings (`code_D/dyadic_mps_socp.py`)

The absorption lemma needs only |pairing − target| ≤ ρ0 · target with ρ0 < 1, so the relevant MPS-form quantity is
ρ_apx(m) = min max_λ |R(λ) ū_λ ∫_I e_λ T − 1| over T = Σ f_p G_p with |G_p| ≤ exp(−η Σ_{q>p}|f_q|) (a second-order cone program; trivially
ρ_apx ≤ 1 − 1/ν*). One multiplier per run, jumps ½, worst phases:

| m | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| ρ_apx | 0.355 | 0.459 | 0.555 | 0.623 | 0.704 |
| 1 − 1/ν* (§5.2) | 0.359 | 0.470 | 0.573 | 0.639 | 0.717 |

Integer control (m = 6, u ≡ 1): ρ_apx = 0.021. So 1 − ρ_apx decays geometrically (0.645, 0.541, 0.445, 0.377, 0.296; ratios ≈ 0.82):
allowing inexact pairings does not rescue the MPS form.

## 6. G3: the smallest missing lemma

### 6.1 What the evidence says

(a) [proved, §2.1] C(1) > 0 if and only if the exact dual constant ν(Λ, u) is bounded over all finite 1-separated Λ and unimodular u.
(b) [numerical, §3–4] One junction with jump ½ is not an obstruction: for the worst alternating targets the conditions of q:junction are
met with ρ0 ≈ 0.69, C ≈ 0.7, θ = ½ (r ≤ 4096), and in the constant-weight model the logarithm is removed provably (Proposition 4.3).
(c) [numerical, §5.1] Chains of jump-½ junctions (q:dyadic) are not an obstruction either for the exact dual: ν ≤ 1.85 up to N = 1013,
no larger than for integer sets.
(d) [numerical, §5.2–5.6] Every *MPS-form* dual tested on the same chains (one-sided analytic multipliers per run or per dyadic piece,
bounded by ν exp(−η Σ_{later}|f|); also with phantom pieces, or with junction ranks growing by the factor 4) needs ν growing geometrically
in the number of junctions, and the best *approximate* error ρ_apx tends to 1 geometrically. Allowing the multipliers negative frequencies
down to −c·(scale of the piece) only delays the growth (c = 1, 2, 4, 8 tested; §5.5).

### 6.2 Why the per-junction route fails in MPS form [heuristic, supported by (d)]

The route suggested after q:junction in the paper (prove q:junction, then combine the junction functions as in the proof of Theorem G)
produces an MPS-form dual: every dyadic piece multiplied by an analytic G_j with |G_j| ≤ ν exp(−η Σ_{l>j}|f_l|). The global optimum over
*all* such duals is what §5.2 computes (exact pairings) and §5.6 computes (approximate pairings, the form the absorption lemma uses), and
both deteriorate geometrically; so (if the numerics are right) no choice of junction functions can make that route work for q:dyadic with
jumps ½, also not with junction ranks growing by the factor 4 (§5.3), even though the single-junction step holds. Two
mechanisms are visible in the explicit construction of §4:
(i) Constants. With leakage C min(R/r_i, r_i/R)^θ from every junction r_i = 4^i r_0, the total error at λ is about
ρ0 + C Σ_{k≥1} 2 (2·4^{−k})^θ = ρ0 + 2√2 C for θ = ½, so one needs C < (1 − ρ0)/2.83 ≈ 0.11; the explicit family has C ≈ 0.63.
(ii) Same-coset images. The copy that removes the logarithm at the junction between runs i and i+1 (§4.1) is the term a z^L in the
multiplier of the upper piece, L = its length ≈ r. In a chain with alternating cosets, run i−1 lies on the coset of run i+1, and for
λ ∈ run i−1 with λ + L ∈ run i+1 (true for i ≥ 3) the copy contributes exactly a (R(λ)/R(λ + L)) ū_λ u_{λ+L} to the relative pairing
at λ, because ∫_I e_{λ−μ+L} = δ_{μ,λ+L} on one coset [proved, one line]. So it changes the *own* pairings of run i−1 by a fixed fraction,
R(λ)/R(λ + L) ∈ [1/5, 1/3] times a (a ≈ 0.66 in family B, whose relative pairings lie in [0.32, 1.68]), instead of producing a Hilbert tail.
For the worst phases ū_λ u_{λ+L} = e(L/2) i^{(i+1)−(i−1)} = −1 (L even), so this always *decreases* those pairings; the multiplier of
run i−1 must compensate, which scales its own copy, and so on down the chain: a geometric cascade [heuristic]. With random block phases
the signs vary and the growth is slower (§5.2). The two-run statement of q:junction cannot see (ii), since Λ there has no third run.

### 6.3 The missing lemma

**Lemma 6.1** [open; equivalent to Question q:dyadic for jumps ½ by Claim 1]. Let Λ_m be the sets of §5 with jumps ½. There is ν < ∞ such
that for every m and every unimodular u on Λ_m there is T ∈ L^∞(I) with ‖T‖∞ ≤ ν and ∫_I e_λ T = u_λ/R(λ) for all λ ∈ Λ_m.

Evidence for: (c) for the worst phases of §2.2 and for every N ≤ 1013 tested; the paper's minimization over a for related sets (ratio to
integers 0.964 at N = 1023); the single-junction mechanism (b). Evidence against: none found; the only growth we saw is in restricted
ansatzes (d).

Lemma 6.1 is the smallest open case named in the paper, and we could not find a smaller *local* statement that both (1) is supported
by our numerics and (2) would imply it by a known combination argument: the natural local statement, q:junction, is supported by (b) but by
(d) and §6.2 it does not imply Lemma 6.1 through MPS-form combination. What a proof of Lemma 6.1 must contain, according to the data, is a
dual function that is **not triangular** across junctions: the multiplier of a run must be allowed negative frequencies (anti-analytic
parts, which move the image of the run upward), so that the logarithm at a junction can be cancelled by reflecting the *lower* run upward
onto the free positions of its own coset (in a chain these lie in the span of the next run, below the next run of the same coset, so
the reflected image meets no run of its coset), instead of copying the upper run downward onto the run two steps below. The cheapest
version of this that we can state and test is:

**Lemma 6.2** [open; for c ≤ 4 its version with exact pairings and one multiplier per run fails numerically (§5.5); undecided otherwise]. There are c, η, ν < ∞ and ρ0 < 1 such that for every m
and every unimodular u on Λ_m there are
G_j ∈ L^∞(T) with spectrum in [−c·2^{k(j)}, ∞), where 2^{k(j)} is the scale of the dyadic piece f_j, and |G_j| ≤ ν exp(−η Σ_{l>j}|f_l|)
on T, such that T = Σ_j f_j G_j satisfies |∫_I e_λ T − u_λ/R(λ)| ≤ ρ0/R(λ) for every λ ∈ Λ_m.

Lemma 6.2 implies the conclusion of q:dyadic for jumps ½ [proved]: the telescoping bound |T| ≤ ν Σ_j |f_j| e^{−η S_j} ≤ ν e^{ηB}/η, where
S_j = Σ_{l>j}|f_l| and B ≥ sup_j ‖f_j‖∞ (B ≤ 1 for dyadic pieces), uses only the bounds on |G_j|, not analyticity (write |f_j| ≤ e^{ηB}
(1 − e^{−η|f_j|})/η and telescope e^{−ηS_j} − e^{−ηS_{j−1}}); then Lemma 6.1 of the paper (absorption, which needs only a bounded T with
these pairings) gives ρ(Λ_m, a) ≥ (1 − ρ0) η e^{−ηB}/ν for all a. For c = 0 Lemma 6.2 is the MPS form and fails numerically (§5.2, §5.6);
for c = 1, 2, 4, 8 the growth is only delayed (§5.5), the onset moving later as c grows, which suggests that no fixed c works and that the dual
must couple each run with *all* runs above it (as the exact dual can), not only with a bounded number of neighbours.

So the honest answer to G3 is: the smallest missing statement we can isolate is Lemma 6.1 itself (q:dyadic for jumps ½ in dual form),
together with the structural information that its proof cannot go through any dual of the form Σ_j f_j G_j with one-sided or boundedly
two-sided multipliers controlled by exp(−η Σ_{l>j}|f_l|) — the form behind Lemma 6.4 and behind the combination step after q:junction.

*Remark 6.3 (c = ∞ is no restriction)* [proved]. If the multipliers may have unrestricted spectrum, the form T = Σ_j f_j G_j with
|G_j| ≤ ν e^{−η S_j}, S_j = Σ_{l>j}|f_l|, contains every bounded function: Φ := Σ_j |f_j| e^{−ηS_j} ≥ (1/η) Σ_j (1 − e^{−η|f_j|}) e^{−ηS_j}
= (1 − e^{−η S_0})/η by telescoping (S_0 = Σ_l |f_l|), and S_0 ≥ |f_1| = 1 because the piece of rank 1 is a single term u e_{−λ_1}; so
Φ ≥ (1 − e^{−η})/η, and for bounded T the choice G_j = T (f̄_j/|f_j|) e^{−ηS_j}/Φ gives Σ_j f_j G_j = T and
|G_j| ≤ ‖T‖∞ η/(1 − e^{−η}) e^{−ηS_j}. So Lemma 6.2 with c = ∞ is equivalent to the existence of bounded (approximate) duals, i.e. to
Lemma 6.1; all its content is in the spectral restriction, and the data (c ≤ 4 fails, c = 8 starts to grow at m = 7, 8)
suggest that the anti-analytic part of the multiplier of a run must reach up to the top of Λ: the dual is genuinely non-local.

The smallest concrete sub-question that the data leave open on the local side is:
(Q) Single junction with general targets: do the conditions of q:junction hold for all unimodular u, not only for the alternating ones?
Our numerics cover the alternating targets with every relative phase, u ≡ 1 and random phases at r = 32 (§3), and the worst alternating
targets up to r = 4096 (§4.5). By §6.2 a positive answer would not by itself give q:dyadic through an MPS-form combination; it would be the
local input for a non-local combination step that is still missing.

## 7. Approaches that failed [failed]

1. **Per-junction estimates combined in MPS form** (the route after q:junction): the best MPS-form dual on q:dyadic with jumps ½ grows
   geometrically in the number of junctions (§5.2, §5.3, §6.2), also with junction ranks growing by the factor 4. [failed, numerically]
2. **Phantom continuations** (each run continued, with its own alternating targets, on the free positions of its coset above the junction,
   as an extra MPS piece): lowers ν* but the growth remains (§5.4). [failed, numerically]
3. **Two-sided multipliers with bounded negative extent** (negative frequencies down to −c·scale, c = 1, 2, 4, 8): the growth is
   delayed, not removed (§5.5; for c = 8 only its onset is visible at m ≤ 8). [failed, numerically]
3a. **Approximate instead of exact pairings in the MPS form**: ρ_apx → 1 geometrically (§5.6). [failed, numerically]
4. **Lower multiplier cancelling its own cross logarithm**: impossible in the two-run model, because the cross kernel N_μ(k) of §2.5(b) is
   positive and decreasing in k, so the cross term is a positive average of the lower own partial sums, which the lower targets force to
   be ≈ 1. [failed; the identity is proved in §2.5, the conclusion "≈ (1/π) log" is the heuristic reading of it]
5. **Untwisting a half-integer run** by the factor e_{∓1/2}: on I its Fourier coefficients are sinc(n ± ½) = ±(−1)^n/(π(n ± ½)), the same
   Hilbert kernel as the junction cross terms, so the logarithm reappears in the untwisted problem. [failed]
6. **Induction on the number of junctions with a fixed loss per junction**: gives only C^{(k)} ≥ c^k, weaker than Corollary E. [failed]
7. **Explicit copy-and-profile multipliers transplanted to chains**: the copy of each junction hits the same-coset run two steps below
   (§6.2(ii)); this is the identified mechanism of item 1. [failed, heuristic explanation]

## 8. Files (all in `targets/mps-inequality/code_D/`; Python 3 with numpy, scipy; the cone programs need clarabel,
installed with `pip install --target /tmp/pylib clarabel` and run with `PYTHONPATH=/tmp/pylib`)

* `qjunction_socp.py` — the single-junction ansatz of §3 as a second-order cone program (targets: worst, alternating with any ψ, u ≡ 1,
  random); optional G_lo(−1) = 0.
* `qjunction_lawson.py` — Lawson brackets for ν* in §3 (Toeplitz weighted least squares).
* `qjunction_profile.py` — coefficients, partial sums and errors of the optimal multipliers (§3, observation (iv)).
* `qjunction_explicit.py` — the explicit r-independent families A, B, C of §4.5.
* `exact_dual_lawson.py` — the exact dual constant ν(Λ, u) of Claim 1 for the q:dyadic sets (§5.1).
* `dyadic_mps_lawson.py` — MPS-form duals on the q:dyadic sets: per run or per dyadic piece, any base, optional negative frequencies
  (§5.2, §5.3, §5.5).
* `dyadic_phantom_lawson.py` — MPS-form duals with phantom continuations (§5.4).
* `dyadic_mps_socp.py` — the same MPS-form class with approximate pairings, as a second-order cone program (§5.6).
* `RESULTS.txt` — raw output of the runs quoted in §3–§5.
