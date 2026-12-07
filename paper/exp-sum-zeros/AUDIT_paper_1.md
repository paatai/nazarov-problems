# Paper audit 1 — paper/exp-sum-zeros

Auditor: paper auditor 1 (independent). Audited files: `main.tex` (md5 b6dc0a4bf599e4f1ad8bcb1e5e4db289, 776 lines),
`main.pdf` (md5 f1149ceaa6b569151be3a6b123802421, 15 pp.), `STATUS.md`, `code/`.

(Work in progress — saved early; sections below are being filled in.)

## Summary
(pending)

## FINAL VERDICT
(pending)

## Derivations done before reading the paper's proofs (task 2)

Written after reading §§1–4 and §5 up to Corollary 5.5 (lines 1–466), and before reading lines 467–512
(Proposition 5.6, Proposition 5.7, Theorem 5.8). Notation as in the paper: for distinct λ in the closed unit disc,
Φ_Λ(x) = e^{in x̄ λ̄} E e^{iY}, Y(V) = tr(W V Λ V*), W = diag(w), w_j = x_j − x̄, ‖w‖² = n s², s = s(x) (Remark 4.4(2),
Lemma 4.6). n ≥ 2.

### 2(a) Item 1: radius 0.3358 via SU(n)

**Step 1 (same law).** Let V be Haar on SU(n) and θ uniform on [0, 2π/n], independent. Then e^{iθ}V is Haar on U(n)
([MM, Lemma 16]; direct proof: for g ∈ U(n) write g = ζh with ζ^n = det g, h ∈ SU(n); ω := e^{iθ}·(uniform n-th root of unity)
is uniform on the circle and (ζω, hV) has the law of (ω, V), so g·ωV has the law of ωV, and the Haar probability measure is
the unique left-invariant one; finally the n-th root of unity can be absorbed into V). Since (e^{iθ}V)Λ(e^{iθ}V)* = VΛV*,
the law of UΛU* (U Haar on U(n)) equals the law of VΛV* (V Haar on SU(n)). Hence Φ_Λ(x) = e^{in x̄ λ̄} E_{SU(n)} e^{iY(V)},
and Lemma 4.6(a) holds verbatim on SU(n): E Y = 0, E|Y|² ≤ v := (4/3)s².

**Step 2 (Lipschitz).** Lemma 4.6(b) restricted to SU(n): |Y(V) − Y(V′)| ≤ L‖V − V′‖_HS, L = 2√n s. So Re Y, Im Y, |Y| are
L-Lipschitz for the Hilbert–Schmidt distance, and the metric slope satisfies |∇|Y|²| ≤ 2L|Y| (from
||Y(V′)|² − |Y(V)|²| ≤ L‖V′ − V‖_HS (|Y(V′)| + |Y(V)|)).

**Step 3 (LSI on SU(n)).** SU(N), N ≥ 2, with Haar measure and the HS metric satisfies Ent(f²) ≤ 2C∫|∇f|² with C = 2/N
(Bakry–Émery with Ric ≥ N/2: [AGZ, Thm 4.4.27 and Cor. 4.4.28]; stated in the proof of [MM, Theorem 15], with the
convention (E:LSI) of the [MM] appendix). Two standard consequences with the same C:
- Herbst [Le, Thm 5.3]: for real L-Lipschitz F, E e^{θ(F − EF)} ≤ e^{Cθ²L²/2}, θ ∈ ℝ.
- Poincaré (apply the LSI to 1 + εg, ε → 0): Var g ≤ C E|∇g|².

With C = 2/n and L² = 4ns²: CL² = 8s².
- F = Im Y (mean 0), θ = −2: **E e^{−2 Im Y} ≤ e^{16 s²}**.
- g = |Y|²: Var|Y|² ≤ (2/n)·4L²·E|Y|² = 32 s² E|Y|² ≤ (128/3)s⁴, so **E|Y|⁴ = Var|Y|² + (E|Y|²)² ≤ (128/3 + 16/9)s⁴ = (400/9)s⁴**.

**Step 4 (pointwise bound).** For y ∈ ℂ, e^{iy} − 1 − iy = (iy)²∫₀¹(1−t)e^{ity}dt and |e^{ity}| = e^{−t Im y} ≤ max(1, e^{−Im y}),
so |e^{iy} − 1 − iy| ≤ ½|y|² max(1, e^{−Im y}) ≤ ½|y|²(1 + e^{−2 Im y})^{1/2}.

**Step 5.** Since E Y = 0, by Cauchy–Schwarz
|E e^{iY} − 1| = |E(e^{iY} − 1 − iY)| ≤ ½(E|Y|⁴)^{1/2}(1 + E e^{−2 Im Y})^{1/2} ≤ **B(s) := (10/3)s²(1 + e^{16s²})^{1/2}**.
B is increasing. Interval arithmetic (mpmath.iv, 30 digits, `/tmp/audit1/B.py`):
B(0.3358) ∈ [0.99977930674876148209…, 0.99977930674876148210…] **< 0.99978**; B(s) = 1 at s = 0.3358208…; B(0.26) = 0.4478.
Hence for s(x) ≤ 0.3358: |Φ_Λ(x)| ≥ (1 − B(s))|e^{in x̄ λ̄}| ≥ 2.2·10⁻⁴|e^{in x̄ λ̄}| > 0. By Remark 4.4(1) no p ∈ 𝓔_n vanishes
on such x, and (as in Corollaries 5.4, 5.5) every open disc of radius 0.3358 has ≤ n−1 zeros; an (n−1)-fold zero a has no other
zero in D(a, 0.3358 n/√(n−1)); if s_a ≤ 0.1, N_p(D(ā, ρ√n)) = n−1 for ρ² ≤ 0.3358² − 0.01 = 0.10276 (e.g. ρ = 0.32;
0.1√(n−1) < 0.32√n so the a_j lie in the disc).

Remarks. (i) With the U(n) constant 6/N the same crude chain gives only s ≈ 0.2243 (CL² = 24s², E|Y|⁴ ≤ (1168/9)s⁴,
mgf e^{48s²}) — consistent with `AUDIT.md`. (ii) Nothing in Steps 1–5 depends on n beyond n ≥ 2 (n²/(n²−1) ≤ 4/3, and
SU(N) Ricci bound N/2 for N ≥ 2). (iii) The SU(N) constant 2/N is not a numbered statement of [MM]: it is a sentence in the
proof of Theorem 15 (Bakry–Émery, with a pointer to [AGZ, §4.4, App. F]). A citation should name the proof (or [AGZ]).
(iv) The mgf bound (not only the tail bound of [MM, Cor. 17]) is needed in Step 3; it is the first conclusion of
[Le, Thm 5.3] (Herbst).

**Conclusion of my derivation: item 1 is TRUE as stated (radius 0.3358, with B(0.3358) < 0.99978), by an argument that uses
only Lemma 4.6, the [MM] coupling/SU(N) LSI, Herbst and Poincaré.**

### 2(b) Item 3: Hayman's quasi-polynomials

Claim: let q(z) = Σ_{ν=1}^m P_ν(z)e^{iω_ν z} ≢ 0 with distinct ω_ν, |ω_ν| ≤ 1, polynomials P_ν with
Σ_ν (deg P_ν + 1) ≤ n (P_ν ≢ 0). Then every open disc of radius 0.26 (also 0.3358, given Theorem 5.8) contains at most
n−1 zeros of q.

**Step 1 (approximation).** For an entire F and distinct nodes μ_0, …, μ_k, Hermite–Genocchi (D1)–(D2) applied to
μ ↦ e^{iμz}: e_z[μ_0, …, μ_k] = Σ_j e^{iμ_j z}/Π_{l≠j}(μ_j − μ_l) = ∫_{Σ_{k+1}} (iz)^k e^{i(Σ t_jμ_j)z} dt. As all μ_j → ω,
the integrand converges to (iz)^k e^{iωz} uniformly for z in compacts, so e_z[μ_0, …, μ_k] → (iz)^k e^{iωz}/k! locally uniformly
in z. Hence z^k e^{iωz} = lim (k!/i^k)·e_z[μ_0, …, μ_k], each approximant being an exponential sum with frequencies μ_0, …, μ_k.

**Step 2 (nodes in the closed unit disc).** Let d_ν = deg P_ν. For h > 0 small choose distinct nodes ω_{ν,j}(h), 0 ≤ j ≤ d_ν,
in the closed unit disc with ω_{ν,j}(h) → ω_ν, e.g. ω_{ν,j} = (1 − jh)ω_ν if ω_ν ≠ 0 and ω_{ν,j} = jh if ω_ν = 0. Nodes
belonging to different ν are distinct for small h because the ω_ν are distinct. (Alternative: allow frequencies in the disc of
radius 1 + η and use the scaling remark of §1.1, radius 0.26/(1 + η), then η → 0. Either way, the boundary case |ω_ν| = 1 needs
a word.) Write P_ν(z) = Σ_k a_{ν,k} z^k and q_h = Σ_ν Σ_{k≤d_ν} a_{ν,k}(k!/i^k) e_z[ω_{ν,0}(h), …, ω_{ν,k}(h)]. Then q_h is an
exponential sum whose frequencies lie in the set {ω_{ν,j}(h)} of exactly Σ_ν(d_ν + 1) ≤ n points of the closed unit disc, and
q_h → q locally uniformly on ℂ.

**Step 3 (Hurwitz).** Since q ≢ 0, q_h ≢ 0 for small h, so q_h ∈ 𝓔_n. Suppose q had n zeros (with multiplicity) in an open disc
D(z_0, 0.26). They lie in D̄(z_0, r′) with r′ < 0.26; choose r″ ∈ (r′, 0.26) with q ≠ 0 on |z − z_0| = r″. By Hurwitz's theorem
(Rouché on the circle |z − z_0| = r″, where |q| ≥ c > 0 and q_h → q uniformly), q_h has ≥ n zeros in D(z_0, r″) ⊂ D(z_0, 0.26)
for small h, contradicting Corollary 5.4. The same proof transfers Theorem 5.8's disc statement (radius 0.3358) and, using the
slack β(s) > 0 for s slightly above 0.26 or s(x_h) → s(x), the RMS statement for s(x) < 0.26 (the endpoint s(x) = 0.26 needs
β > 0 a bit beyond 0.26, which holds: β > 0 up to s ≈ 0.267 per `AUDIT.md`, or use B(s) < 1 up to 0.3358).

**Conclusion of my derivation: item 3 is TRUE (for Hayman's normalisation with e^{ω_ν z} instead of e^{iω_ν z}, by rotation
z ↦ iz). Points a written proof must contain: distinct nodes inside the closed unit disc (boundary case |ω_ν| = 1);
q_h ≢ 0; the strict-inequality/open-disc bookkeeping in Hurwitz; deg-count Σ(deg P_ν + 1) = n frequencies.**

## Detailed checks

### 1. Mathematics, line by line (task 1)

**§1–§2 (lines 58–219).** Lemma 2.1(a),(b), Lemma 2.2 ((P) ⟺ (P′), same δ; integer rounding correct in both directions),
Proposition 2.3 (zeros of a two-term sum form an arithmetic progression with step 2π/|μ| ≥ π; (m−1)h < 2r ⇒ m ≤ ⌈2r/π⌉;
sin z attains it; δ ≤ π/2 iff (P)), the n = 2 instance of Theorem E (d₂ − d₁ = (λ₂ − λ₁)(1 − 2|U₁₂|²), |U₁₂|² uniform,
Φ = sin w/w — recomputed), Corollary 2.4 (rotation, shift, merging, Langer in a vertical strip of width 2r), Example 2.5
(p_n has frequencies −1 + jh, zeros π(n−1)ℤ of order n−1; disc of radius π(n−1)/2 + ε has 2(n−1) zeros vs. the bound
2(n−1) + 2ε/π; p₂ = 2i sin z): all correct.

**§3 (lines 221–290).** Lemma 3.2: t_{m+n} = β, t_{m+1} ≥ α ⟺ (m+1)h ≥ d(n−1), m + n − 1 ≤ (n−1)|I|/|J|, |z_k| ≥ 1, S_j = q̃(t_j):
correct. Theorem 3.3: Turán step (σ ≤ 1 for exponents iλ_kζ; |I| = (K+1)r, |J| = 2r, 4e|I|/|J| = 2e(K+1)), maximum principle,
Blaschke factors b_j = (Z − ξ′_j)/(1 − ξ̄′_jZ), bound 2K/(K²+1): correct. Corollary 3.4: (K−1)/(K²+1) ≤ 0.2071 so
K(K+1)/(K²+1) ≤ 1.21, log(4e) + log 1.21 = 2.577 < 2.8, (K²+1)/(2K) > K/2; (b) (ε/2)(n−1) < εn/2 ≤ l/2: correct.
Remark 3.5 constants (K = 6: 3.2318125, 6.2166341; K = 25: 1.9590829, 10.287547 — rerun) rounded upward correctly.

**§4 (lines 292–400).** (D1)–(D4) and their derivations; Lemma 4.1 (Newton–Hermite: induction by (D4); the order count at
y = x_{j₀}); Lemma 4.2 (HCIZ: sign-consistent, since Δ(a)Δ(b) is invariant under a common change of the Vandermonde sign
convention; continuity to ℝ^{2n}; H entire by local uniform boundedness; identity theorem on ℝ^{2n} ⊂ ℂ^{2n}); Theorem 4.3
(N = LF with det L = 1/Δ(x), Δ(ix) = i^{n(n−1)/2}Δ(x), κ_Λ; (b), (c)); Remark 4.4; Lemma 4.5 (cofactor expansion, rank n−1,
N_aC = 0 by equal rows, (4.1) with n−1 nodes); Lemma 4.6(a) (Dirichlet moments 2/(n(n+1)), 1/(n(n+1)), and 1/(n²−1) for
j ≠ j′, k ≠ k′ via the row-sum identity; total ‖w‖²‖μ‖²/(n²−1) — recomputed term by term), (b) (|tr(WA)| ≤ ‖W‖_HS‖A‖_HS and
the HS/operator norm inequality), (c): all correct. The Monte Carlo checks in `evidence_checks.txt` agree (n = 2, 3, 4, 5).

**§5.1 (lines 402–466): Lemma 5.1, Lemma 5.2, Theorem 5.3, Corollaries 5.4, 5.5.** Lemma 5.2: Chebyshev; |Y| is L-Lipschitz
(L = 2√n s); [MM, Cor. 17] with k = 1, N₁ = n gives exp(−nt²/(12L²)) = exp(−t²/(48s²)) — **checked in the source
(arXiv:1210.2681v3 = ECP 18 (2013) no. 78; Corollary 17 is stated for products of unitary groups with the L²-sum of HS
metrics, P[F ≥ EF + t] ≤ e^{−Nt²/12L²}, N = min N_j)**; E|Y| ≤ m₁; |e^{iy} − 1 − iy + y²/2| ≤ ψ(|y|); layer-cake formula with
ψ′ ≥ 0: correct. Lemma 5.1 is certified by `concentration_constants.py`; I read the script: the split τ_s ≤ 1 on [0, q],
τ_s ≤ v/t² on [q, t*], τ_s ≤ g on [t*, ∞) is valid for every q ≤ t*; closed form on [0, q]; the series for
∫(e^t−1−t)/t² with a correct (generous) tail bound; upper Riemann sums f(b)g(a)(b−a) with f increasing and g decreasing on
[t*, ∞) (t* ≥ m₁ asserted); the tail ∫_{T}^∞ e^t g ≤ e^{−T} under (t − m₁)² ≥ 96s²t, checked at T and with monotonicity beyond
m₁ + 48s²; outward-rounded mpmath.iv. Outputs: β(0.26) ≥ 0.12739737, β(0.1) ≥ 0.9755387, B₂(0.1) ≤ 1.2855097,
β(0.05) ≥ 0.9965305, B₂(0.05) ≤ 1.1246907, B₂(0.26) ≤ 2.7061312, β(0.267) ≥ 0.0052 — all consistent with the paper.
Theorem 5.3, Corollary 5.4 (strict inequality s(x) < 0.26 for points of the open disc), Corollary 5.5 (item 5 — see §2 below).

**§5.2–5.3 (lines 466–511): Proposition 5.6, Proposition 5.7, Theorem 5.8** — see §2 below (items 1 and 3).

**§6 (lines 513–628).**
- Theorem 6.1(i): order exactly n−1 by Lemma 2.1(a); Vandermonde kernel spanned by b*_k = Π_{j≠k}(λ_k − λ_j)^{−1} (divided
  differences of ζ^r vanish for r ≤ n−2); q(u) = C′E_u[λ] = C′i^{n−1}u^{n−1}φ(u)/(n−1)!; uniform density (n−1)! on Σ_n: correct.
- (ii): φ(0) = 1, |φ(u)| ≤ e^{|u|} (|⟨t, λ⟩| ≤ 1), Jensen on |u| = eR gives ≤ eR zeros in D(0, R), and none for R < 1/e:
  correct.
- (iii): μ_k = λ_k − λ̄, |μ_k| ≤ 2, Σ|μ_k|² ≤ n; ρ = (n−1)/r > 2 since 2c√n < n−1 for n ≥ 3 (2·0.29·√3 = 1.005 < 2);
  Π(ζ − μ_k) = ζ^n e^{−h(ζ)} using Σμ_k = 0; |h| ≤ Σ|μ_k|²/(2ρ²(1 − 2/ρ)); residue (iu)^{n−1}/(n−1)!; mean of
  |e^{iuρe^{iθ}}| = I₀(rρ); Robbins and I₀(x) ≤ e^x√(π/(8x)) (from 1 − cos θ ≥ 2θ²/π² on [0, π]) give the factor
  (π/2)e^{1/(12(n−1))}; H < H̄_n; F decreasing (n/(n−1), √n/(n−1) decrease): correct. F(64) ≤ 0.0754356 < 0.0755
  (rerun; my hand value 0.07544).
- Paragraph after Theorem 6.1 (Hermite–Genocchi, B-splines, Carlson, [MBN]; g(w) = e^{ia tr Λ} E e^{i(w−a)d_n}): correct
  (d_n = ⟨t, λ⟩ with t = (|U_{nk}|²)_k uniform on Σ_n).
- Remark 6.2(1)–(3): see §2 below (items 4, 5).
- **Theorem 6.3 (n/40, n ≥ 117; fix F2).** Step 1: identity 1/(1+x) = 1 − x + x²/(1+x); |F(τ) + τ| ≤ c + 9c²/(1−3c) < 2c iff
  c < 1/12; Rouché gives one zero τ_*; Σ1/r_k = F(τ_*) + 1 = 1; |ε_k| < 3c. Step 2: Re s_* ≥ n(1−2c) > cn ≥ max Re ζ_k;
  contour deformation with left arcs (|e^s| ≤ e^{Re s_*}, integrand O(|s|^{−2}) since n ≥ 2); s = s_* + iy, ds = i dy gives
  I = e^{s_*}Πr_k^{−1}J. Step 3: (1+ε)^{−2} = 1 − (2ε+ε²)/(1+ε)², so n Re V ≥ v_lo, n|V| ≤ v_hi; |y/r_k| ≤ x₀ on |y| ≤ Y₂;
  L(y) = −y²V/2 − ΣR(iy/r_k) (the linear terms cancel by Σ1/r_k = 1); γ; the condition 12c ≤ v_lo/(4n²γ) (0.3 ≤ 0.328125);
  |e^L − e^{−y²V/2}| ≤ γ|y|³e^{−y²ReV/4}; ∫y³e^{−ay²} = 1/(2a²) gives 16γ/(Re V)² and E₁ = 8n²γ/(πv_lo²). Step 4:
  |y| ≥ 4|Im r_k| ⇒ |r_k + iy|² ≥ |r_k|² + y²/2; log(1+x) ≥ x/2 on [0, 1]; split at x = 1; E₃, E₄ recomputed. Step 5:
  J₀ = (2πV)^{−1/2}, |J₀| ≥ (n/(2πv_hi))^{1/2}; Gaussian tail and monotonicity in Re V give E₂. **Monotonicity (F2):** main
  term increasing, E₁ constant (n²γ independent of n), E₂, E₃ decreasing, E₄(n+1)/E₄(n) = (n+1)/(√2 n) < 1 for n ≥ 3; so m is
  increasing on n ≥ 3 and m(117) > 0 certifies all n ≥ 117: correct. Rerun: m(116) ∈ −0.000687…, m(117) = 0.0324230 > 0.032
  (my hand values −0.0007 and 0.0325).
- Remark 6.4: aggregation property of the Dirichlet law (T ~ Beta(n/2, n/2)), DLMF 10.9.4 Poisson integral gives
  φ(u) = Γ((n+1)/2)(u/2)^{(1−n)/2}J_{(n−1)/2}(u) (recomputed with the Beta normalisation), j_{ν,1} = ν + O(ν^{1/3}) (10.21.40),
  approximation by distinct frequencies in the closed disc, Hurwitz: correct.

**§7 (lines 630–662).** Theorem 7.1(a): (a₁, …, a_{n−1}, 0) has zero sum (ā = 0) and squared norm (n−1)s_a² ≤ n(0.1)²;
|g(0)| ≥ β(0.1), |g(w)| ≤ e^{|w|}B₂(0.1) (|d_n| ≤ 1); Lemma 4.5; Jensen; log(1.2856/0.9755) = 0.27603 < 0.28 (script:
≤ 0.27592), log(1.1247/0.9965) = 0.12102 < 0.13: correct. (b): item 2 of STATUS (not assigned to me specifically, but
checked): |g(0) − 1| ≤ B(0.1) = 0.0491428 < 0.04915, E e^{−Im Y_a} ≤ e^{4s²} = e^{0.04} (Prop. 5.7(a), θ = 1),
0.04 − log(1 − B(0.1)) = 0.0903914 < 0.0904: correct. Corollary 7.2: δ = 1/(2e + 0.28/0.26) = 0.1535276 > 0.1535; case
split r < 0.26 / r ≥ 0.26: correct.

**§8 (lines 664–696).** Proposition 8.1 (item 6): case split r < 0.26; 1 ≤ εn, r ≤ εn (radius-1 disc for r < 1 needs
1 ≤ εn, which is assumed); otherwise εn < max{r, 1} ≤ r/0.26 and Corollary 3.4(a) gives a strict bound; final
1/δ = max{K, 1}/0.26 + C(ε): correct. (8.2) is necessary for (P′): correct. Question 8.2 ⇒ (8.2) (s_a < 1, |ā − z₀| < 1,
D(z₀, 1) ⊂ D(ā, 2), excess ≤ 3K) and the r-scaled version ⇒ (8.1) ⇒ (P) (excess ≤ 3Kr): correct. The Jensen remark
(centre w₀ ∈ D̄(0, 1), radius e(R+1); count ≤ e(R+1) + 1 + log(B₂(1)/η)): correct; B₂(1) < ∞ because the Gaussian factor
dominates e^t. **Inconsistency (R2):** line 691 says "what fails for s_a > 0.267 is our lower bound for |g(0)|", but
Proposition 5.7(c) gives |g(0) − 1| ≤ B(s) < 1 whenever (n−1)s_a²/n ≤ 0.3358², i.e. for all s_a ≤ 0.3358. Similarly line 689
("positive for s_a ≤ 0.26") is true but not the best the paper proves (with Prop. 5.7: |g(0)| ≥ 1 − B(s), |g(w)| ≤ e^{|w|+4s²},
giving +4s² − log(1 − B(s)): +0.87 at s_a = 0.26, +8.9 at s_a = 0.3358) — optional.
§8.1: ρ₂ = π/2; P₃ = 3Σ(iz)^{3m}/(3m)!, zeros at w = iz = −R₃ω^k, i.e. z = R₃e^{i(π/2 + 2πk/3)} = the stated set; R₃ = 1.849812…
(script; my check of 2cos(√3t/2) + e^{−3t/2} at t = 1.84981: −0.03118 + 0.03118); P₄ = 2cos z + 2cosh z vanishes at
(π/2)(±1 ± i), |·| = π/√2 = 2.22144 < 2.2215: correct; labelled "not used in any proof"; the closing expectation is
labelled as such.

**§9.** Script descriptions match the scripts. All six scripts rerun in /tmp (`python3`, mpmath 1.3.0): exit code 0,
outputs byte-identical to the committed `.txt` files; total run time ≈ 35 s (≈ 30 s of it `concentration_constants.py`;
"run in a few seconds" is slightly optimistic — optional).

## Required changes
(pending)

## Optional suggestions
(pending)
