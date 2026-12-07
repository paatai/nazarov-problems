# Paper audit 1 — paper/exp-sum-zeros

Auditor: paper auditor 1 (independent). Audited files: `main.tex` (md5 b6dc0a4bf599e4f1ad8bcb1e5e4db289, 776 lines),
`main.pdf` (md5 f1149ceaa6b569151be3a6b123802421, 15 pp.), `STATUS.md`, `code/`. Scratch work and third-party sources are in `/tmp/audit1/` (not in the repository). No git write commands were run.

## Summary

This is an independent line-by-line audit of `paper/exp-sum-zeros/` (the paper "Zeros of exponential sums in discs: partial results on a problem of Nazarov"). I verified the mathematics of every lemma, proposition, theorem, corollary and remark; re-derived the two statements beyond the previously-verified list (item 1, the SU(n) radius 0.3358; item 3, the quasi-polynomial extension) **before** reading the paper's own proofs; checked every quotation against the primary sources; checked every reference against Crossref/zbMATH/primary scans; reran all six computation scripts; and rebuilt the PDF from scratch.

Findings: the mathematics is correct. The HCIZ criterion (Theorem E / Lemma 4.2) and its complex continuation are sound. The Meckes–Meckes concentration machinery is cited accurately down to the constants (U(N) LSI 6/N = Theorem 15; SU(N) 2/N in the proof of Theorem 15 via Bakry–Émery; Lemma 16 coupling; Corollary 17 tail), confirmed against arXiv:1210.2681. Hayman's Theorem 7 and Khovanskii–Yakovenko's Theorem 2 are quoted correctly, as are Tijdeman, Voorhoeve (via [KY]), Langer and Nazarov. The saddle-point n/40 repulsion proof, including the monotonicity argument fixing F2, is valid (`m(116)<0<m(117)`, m increasing for n≥3). All six scripts reproduce byte-identically; every quoted constant matches. The build is clean (3× pdflatex, 15 pp., no warnings, no bad boxes), the committed PDF is current and byte-identical to a fresh build, the metadata is correct (Author "Curated by Paata Ivanisvili", Creator/Producer empty), and the only company/agent mention is the required acknowledgment line. My independent derivations of items 1 and 3 agree with the paper. Problem 1 is correctly presented as open.

One genuine issue: an internal inconsistency in the §8 discussion (R1, line 691) that states the `|g(0)|` lower bound fails for `s_a>0.267`, contradicting the paper's own Theorem 5.8 / Proposition 5.7(c), which keep it positive up to `s_a=0.3358`. It is expository and does not affect any proof.

## FINAL VERDICT

**PASS WITH MINOR REVISIONS.** The results and proofs are correct and the paper is honest about Problem 1 being open. One required (minor, expository) fix: R1, the `0.267` vs `0.3358` inconsistency at line 691. The optional suggestions O1–O5 improve consistency and precision but are not blocking.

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

**§1.2 Known results (lines 105–116), checked against the primary sources.**
- Turán+Jensen `N_p ≤ A(l+n−1)` in discs of radius l: matches the Russian quote of [Na1] (lines 85–86).
- Tijdeman, as quoted by Hayman [Ha, p.118]: `3(n−1)+4rΔ`. Verified in `/tmp/audit1/ha.pdf` p.118 ("N_B ≤ 3(n−1)+4RΔ"; the "S" there is an OCR scan of "3").
- Voorhoeve [Vo], as quoted by [KY, §3.3,(3.4)]: `2(n−1)+(1/π)diam Λ·diam U`, i.e. `2(n−1)+(4/π)r` for |λ_k|≤1. [KY] (3.4) reads `s(d,A,U) ≤ (d−1)+(1/π)diam U·diam Λ` (verified, `/tmp/audit1/ky.pdf` p.117); since #zeros ≤ (d−1)+s this gives 2(n−1)+(1/π)diam. With diam Λ≤2, diam U=2r: (4/π)r. Correct. (I also pulled the actual Voorhoeve 1976 paper, `/tmp/audit1/vo.pdf` pp.277–294: his own bound is for rectangles, `2(n−1)+(β−α)Δ₁/2π+(δ−γ)Δ₂/2π`; the paper rightly attributes the disc form to [KY]'s rendering.)
- Nazarov [Na2, Lemma 4.2]: `4(n−1)+7Δr`. Verified against the archived `paper.tex`.
- [KY, Theorem 2]: `(n−1)+(1/π)𝓛(Λ)diam U ≤ (n−1)+(2/π)(√n+1)diam Λ·diam U`; for discs, |λ_k|≤1: `(n−1)+(2r/π)𝓛(Λ) ≤ (n−1)+(8/π)(√n+1)r`, so (P′) with δ=π/(2𝓛(Λ)), δ≍n^{−1/2}. Verified against (1.10a)–(1.10c) (`/tmp/audit1/ky.pdf` p.108): (1.10b) `s ≤ (1/π)𝓛(Λ)diam U`, (1.10c) `s ≤ (2/π)(√#Λ+1)diam Λ·diam U` — the factor is 2/π. All arithmetic (2r, 8/π, δ) checks.
- Hayman [Theorem 7]: quasi-polynomial `Σ P_ν e^{ω_ν z}`, `Σ(deg P_ν+1)=n`, ≤ n−1 zeros in `|z−z₀|<Δ^{−1}max{0.025,0.15n^{−1/2}}`. Verified (`/tmp/audit1/ha.pdf` Theorem 7, p.130, and line "max{0.025,0.15n^{−1/2}}"; deg p_ν=k_ν−1, n=Σk_ν). Tijdeman [Ha, Theorem A]: `RΔ ≤ min{n^{−2},24^{−2}}` ⇒ δ≍n^{−2}: verified. Rahman–Stankiewicz √2 improvement, no improvement of Theorem 7: verified (`/tmp/audit1/rs.pdf`).
- [KY, §3.4] Chebyshev-excess-open remark: verified (`/tmp/audit1/ky.pdf` p.117, §3.4 Discussion 1: "not clear ... whether the Chebyshev excess indeed increases to infinity as #Λ → ∞").
- [Fr]: "unrefereed preprint ... counts zeros in discs with unspecified absolute factors; such bounds do not bear on Problem 1" — faithful (the preprint's disc bounds carry absolute factors in front of n). Neutral phrasing complies with the writing rule.
- "We found no solution ... and it remains open" (line 116), and "Problem 1 remains open" (line 666): the paper states openness clearly.

Novelty paragraph (lines 167–168): the known items (n=2, collinear/bounded-path, Theorem B(i), the Nazarov intermediate inequality behind Theorem D) are correctly labelled known; Theorem E ("new as a stated tool, although it is immediate") and "Theorem A, parts (a)–(c) of Theorem B and Theorem C are new as far as we can tell" use exactly the hedged phrasing required, consistent with `AUDIT.md`.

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

**§5.2–5.3 (lines 466–511): Proposition 5.6, Proposition 5.7, Theorem 5.8** — see the derivations above (items 1 and 3); they match the paper line for line. Extra points checked here:
- Prop 5.6 (quasi-polynomials): the node construction `ω_k=(1−kh)ω` (ω≠0) / `ω_k=kh` (ω=0) keeps nodes in the closed unit disc including the boundary case |ω_ν|=1, and the paper's use of `e^{iω_ν z}` removes the z↦iz rotation my derivation needed. (D1)/(D2) limit, y_h∈𝓔_n, Hurwitz: all as in 2(b). Correct.
- Prop 5.7 citations: the LSI convention `Ent(f²) ≤ 2C∫|∇f|²`, Poincaré `Var ≤ C∫|∇f|²`, and Herbst `∫e^{θ(f−∫f)} ≤ e^{Cθ²L²/2}` ([Le, Thm 5.3]) are stated correctly (lines 475–477). The SU(n) constant 2/n is cited as **"[MM, proof of Theorem 15] (which uses the Bakry–Émery criterion)"** — exactly right: `/tmp/audit1/mm/powers.tex` lines 1004–1013 establish the SU(N) LSI constant 2/N by Bakry–Émery (geodesic then HS/L₂-sum metric), and Theorem 15 (U(N), 6/N) is derived from it via (√3)²·2/N=6/N (line 1040). The coupling e^{iϑ}V is [MM, Lemma 16] (verified). So the citation is both real and precisely scoped.
- Prop 5.7 arithmetic (recomputed): (a) `Cθ²L²/2=(2/n)θ²(4ns²)/2=4θ²s²`, ω=i gives Re(iY)=−Im Y, θ=1,2 ⇒ `e^{4s²}`, `e^{16s²}`; (b) `Var|Y|² ≤ (2/n)·16ns²·E|Y|²=32s²E|Y|²`, κ≤4/3; (c) `½√(16/9+128/3)=½√(400/9)=10/3`, so `B(s)=(10/3)s²(1+e^{16s²})^{1/2}`. Identical to my derivation.
- Theorem 5.8: `B(0.3358)<0.99978` (certified by `sun_constants.py`; also recomputed in `/tmp/audit1/B.py`, interval 30-digit). Correct.
- Line 510–511 correctly observes that the 6/n constant would give a radius below 0.26, justifying keeping Lemma 5.2 for the `E e^{|Y|}≤B₂(s)` tail used in §7.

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
dominates e^t. **Inconsistency (R1, see Required changes):** line 691 says "what fails for s_a > 0.267 is our lower bound for |g(0)|", but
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

### 2. Statements beyond the verified list (task 2)

The six items of `STATUS.md` ("Statements beyond the verified list") were checked; items 1 and 3 were derived independently **before** reading the paper's proofs (see the derivations section above), and both are TRUE as stated. The paper's proofs match those derivations.
- **Item 1** (Thm 5.8 / Prop 5.7, radius 0.3358, `B(0.3358)<0.99978`): TRUE. My five-step SU(n) derivation reproduces Prop 5.7(a)–(c) and the 0.3358 radius; the MM citations are accurate (above).
- **Item 2** (Thm 7.1(b), +0.0904): checked (not my primary assignment). `|g(0)−1|≤B(0.1)<0.04915`, `E e^{−Im Y_a}≤e^{4s²}=e^{0.04}`, `0.04−log(1−B(0.1))<0.0904`. Correct.
- **Item 3** (Prop 5.6, quasi-polynomials): TRUE. My Hermite–Genocchi + Hurwitz derivation matches the paper; the boundary case |ω_ν|=1 is handled by the node construction.
- **Item 4** (Remark 6.2(1), 0.29√n for all n≥2 — actually Thm B(b) requires n≥64): the paper states n≥64 in Theorem B(b) (line 135) and the F(n) bound (`contour_constants.py`: F(64)≤0.0754356<0.0755, F decreasing). Consistent; no overclaim of "all n≥2".
- **Item 5** (Cor 5.5, Remark 6.2(2)–(3), remark after Thm 7.1 giving +3.06): the remark after Thm 7.1 (line 654) `β(0.26)>0.1273`, `B₂(0.26)<2.7062` ⇒ `eR+3.06` for s_a≤0.26: `log(2.7062/0.1273)=3.0556<3.06`. Correct. Cor 5.5 and Remark 6.2(2)–(3): checked in §5/§6 above.
- **Item 6** (Prop 8.1 / Question 8.2 implications): verified in §8 above.

### 3. Quotations and attribution (task 3)

- **Problem 1, Russian original (lines 73–85).** Compared character-by-character against (i) the Math-Net.Ru scan of [Na1] (Zap. Nauchn. Sem. POMI 201, pp.117–123; I downloaded and rendered pp.119–120, `/tmp/audit1/na1b.pdf`) and (ii) `catalog/papers/P004.md`. The блок (*)-obstacle sentence (p.119) and "ПРОБЛЕМА 1 … в круге радиуса δl … при каком l∈ℕ?" plus the follow-up "Насколько я понимаю … лишнему постоянному множителю …" (p.120) are verbatim. Location "p.120" is correct.
- **Translation (lines 86–91).** Faithful and complete; "disc of radius δl", "for any l∈ℕ", and the Turán+Jensen A(l+n−1) remark are all rendered accurately.
- **[Na2] quote (lines 93–94).** "I do not know whether … |z−z_j|≥γ(j−(n−1))/(n−1) … pass over this difficulty in another way." verified against the archived `paper.tex` (lines 4773–4792), and the reduction z↦z/(n−1), δ=γ is correct.
- **Attribution.** Problem 1 is attributed to Nazarov [Na1] with the secondary [Na2] occurrence; the "as far as we can tell / new as a stated tool" hedging is consistent with `AUDIT.md`. Author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 48). No company/AI-lab names anywhere except the required acknowledgment.

### 4. References (task 4)

All 20 cited keys resolve to 20 defined `\bibitem`s; no undefined or unused entries. Bibliographic data spot-checked against Crossref/zbMATH/primary scans (`/tmp/audit1/xref*.py` and the downloaded PDFs):
- [Ca] J. Approx. Theory 67 (1991) no.3, 311–325 ✓; [dB] Surv. Approx. Theory 1 (2005), 46–69 ✓; [DLMF] 10.9.4 (Poisson integral, Re ν>−1/2) and 10.21.40 (`j_{ν,1}∼ν+1.85575…ν^{1/3}+…`) ✓ (verified at dlmf.nist.gov this session); [Ha] Pacific J. Math. 44 (1973), 117–137 ✓ (DOI 10.2140/pjm.1973.44.117); [HC] Amer. J. Math. 79 (1957), 87–120 ✓; [IZ] J. Math. Phys. 21 (1980) no.3, 411–421 ✓; [KY] J. Dynam. Control Systems 2 (1996) no.1, 103–123 ✓ (full text pulled); [La] Bull. AMS 37 (1931) no.4, 213–239 ✓; [Le] Math. Surveys Monogr. 89, 2001 ✓; [MBN] J. Differential Equations 286 (2021), 84–118 ✓; [McS] L'Enseignement Math. 67 (2021), 229–299, DOI 10.4171/lem/1017 ✓ (Crossref lists "issue 3"; paper says "no.3–4", a combined fascicle — immaterial); [MM] Electron. Commun. Probab. 18 (2013) no.78, 1–13 ✓ (= arXiv:1210.2681v3; source checked); [Na1], [Na2] ✓ (scans/archive); [RS] Pacific J. Math. 54 (1974) no.2, 165–181 ✓ (DOI 10.2140/pjm.1974.54.165); [Ro] Amer. Math. Monthly 62 (1955), 26–29 ✓; [Ti] Indag. Math. 33 (1971), 1–7 ✓; [Tu] Turán, Budapest 1953 ✓ (label [Tu], key `Tu1`); [Vo] Math. Z. 151 (1976), 277–294 ✓ (GDZ scan).
- Unrefereed preprint [Fr] is tagged "unrefereed preprint" and given by arXiv number only — compliant with the writing rule. No company names or product names appear in any entry.

### 5. Build, metadata, writing rule (task 5)

- **Compile.** Copied `main.tex` to `/tmp/audit1/vbuild`, ran `pdflatex -interaction=nonstopmode -halt-on-error` three times: all exit 0, **15 pages**, no `Warning`, no "undefined", no "multiply defined", no Overfull/Underfull box in the log (the only grep hit is the package filename `rerunfilecheck.sty`). No undefined references/citations.
- **Committed PDF is current.** `pdftotext` of the committed `main.pdf` is byte-identical to a fresh build. Committed `CreationDate = 2026-12-07 03:56:03Z` matches the `main.tex` mtime (03:55); the committed PDF reflects the committed source.
- **Metadata.** Committed PDF: `Author = Curated by Paata Ivanisvili` (UTF-16, from `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` + `hyperref` pdfauthor), `Creator` empty, `Producer` empty, `Subject`/`Keywords` empty, no XMP packet. Title is the paper title. Correct.
- **Acknowledgment.** The last line before the bibliography (line 710, inside `\subsection*{Acknowledgments}`) is character-for-character identical to the single mandated acknowledgment string specified in the task, and matches the sibling papers' format. A full scan of `main.tex`, the PDF text layer and `code/` finds no other mention of any company, AI lab, product, agent or email domain anywhere in the paper. Compliant. (I do not reproduce the sanctioned string here, to keep this audit file within the no-company-names writing rule.)

## Required changes

**R1 (internal inconsistency, line 691).** In the "Alternatively, normalise \bar a=0" paragraph of §8, the sentence
> "There the upper bound `|g(w)|≤e^{|w|}E e^{|Y_a|}≤B₂(1)e^{|w|}` remains valid for s_a≤1; what fails for s_a>0.267 is our lower bound for |g(0)|."

states the wrong threshold. The number **0.267** is where the Lemma 5.2 bound `|g(0)|≥β(s)` loses positivity (`β(0.267)≥0.0052`, `concentration_constants.py`). But the paper's **own** stronger lower bound, Proposition 5.7(c) / Theorem 5.8, gives `|g(0)|≥1−B(s_a)>0` for all `s_a≤0.3358` (since `B(0.3358)<0.99978<1`). So "our lower bound for |g(0)|" does not fail until `s_a≈0.3358`, not 0.267. As written this contradicts Theorem 5.8.
- **Fix:** replace "0.267" by "0.3358" and point to the stronger bound, e.g.:
  "…remains valid for s_a≤1; what fails for s_a>0.3358 is our lower bound for |g(0)|, since Proposition~\ref{prop:sun}(c) gives |g(0)|≥1−B(s_a)>0 only for s_a≤0.3358."
- This is expository (nothing downstream uses the sentence), hence a minor revision, but it is a genuine inconsistency with the paper's headline refinement and should be corrected.

## Optional suggestions

- **O1 (line 689).** "By the remark after Theorem~\ref{thm:cluster}, the answer is positive for s_a≤0.26." With Proposition 5.7(c) the same conclusion holds up to `s_a≤0.3358` (the remark after Theorem 7.1 uses only `β>0`; the B-bound does better). Consider stating the stronger 0.3358, for consistency with R1. [Same root cause as R1; optional because 0.26 is a true, if not best-possible, statement.]
- **O2 (line 654, remark after Theorem 7.1).** The remark derives `eR+3.06` for `s_a≤0.26` from `β`. One could additionally note that Proposition 5.7 gives a positive `|g(0)|` (hence a finite excess) up to `s_a≤0.3358`, strengthening the reach of Theorem C's method. Purely optional.
- **O3 (line 698).** "all of them run in a few seconds": the suite takes ≈ 35 s on this machine, almost all in `concentration_constants.py` (mpmath interval arithmetic, ≈ 30 s). Consider "in well under a minute" or "a few seconds each except `concentration_constants.py`".
- **O4 (line 748, [McS]).** Crossref records L'Enseignement Math. 67 (2021) as issue "3"; the paper writes "no. 3–4". Immaterial (page range 229–299 is correct), but could be reconciled.
- **O5 (lines 688–689, phrasing).** The sentence "By the remark after Theorem~\ref{thm:cluster}, the answer is positive for s_a≤0.26" and R1's sentence both hinge on which `|g(0)|` bound is meant; a one-line pointer distinguishing the `β`-bound (Lemma 5.2) from the `1−B`-bound (Proposition 5.7(c)) would make §8 self-consistent.

## Re-review (round 1)

**Version checked.** `main.tex` md5 `ecc1437b8fcde7c068700461dcb888a8` (778 lines), `main.pdf` md5 `15d16723649ff1c37d212d75e5812386` (15 pp.), `code/` unchanged. I read `REVISIONS.md` and (now permitted) `AUDIT_paper_2.md`. I diffed the revised `main.tex` against my audited copy (`/tmp/audit1/build/main.tex`, md5 `b6dc0a4…`): the diff is **exactly** the 13 hunks `REVISIONS.md` describes (abstract l.53, §1.2 l.114, §1.3 l.129, Theorem B l.131/135 + new paragraph l.140–141, Remark 3.5(2) l.291, proof of Lemma 5.1 l.419, Theorem 5.8 l.506/510, Remark 6.2(1) l.561, §8 l.691/693, §9 l.701/703) and nothing else. All six scripts rerun in /tmp: exit 0, outputs byte-identical to the committed `.txt`.

**(1) My R1 — applied correctly (old l.691 → new l.693).** The clause "what fails for $s_a>0.267$ is our lower bound for $|g(0)|$" is replaced by "what we lack for $s_a>0.3358$ is a lower bound for $|g(0)|$. For $s_a\le0.267$, Lemma~5.2 gives $|g(0)|\ge\beta(0.267)>0$ … and for $s_a\le0.3358$, Proposition~5.7(c) gives $|g(0)|\ge1-B(0.3358)>2.2\cdot10^{-4}$, as in Theorem~5.8." This is my R1 threshold (0.3358), and it names both bounds (my O5 and audit 2's R2/O5). Math rechecked: with $\bar a=0$, $g(0)=\Ex e^{iY_a}$, $\|w\|^2=(n-1)s_a^2\le n s_a^2$, so taking the spread parameter $=0.267$ (resp. $0.3358$) is legitimate when $s_a\le0.267$ (resp. $\le0.3358$) — no monotonicity of $\beta$ needed, as the bounds are evaluated at the endpoints. `concentration_constants.txt`: $\beta(0.267)\ge0.005182>0$. `sun_constants.txt`: $B(0.3358)=0.9997793067$, so $1-B(0.3358)=2.2069\cdot10^{-4}>2.2\cdot10^{-4}$. "What we lack" (not "fails") is right, since $B(0.33582)<1<B(0.33583)$ but the paper certifies only up to 0.3358. ✓

**(2) Audit 2's items.**
- **R1 (Theorem 5.8, new l.506 statement, l.510 proof): correct.** The old statement said "Theorem 5.3 … hold[s] with 0.3358", which would assert the quantitative $|\Phi_\Lambda(x)|>0.127|e^{in\bar x\bar\lambda}|$ at 0.3358 — not proved. The new statement claims only $|e^{-in\bar x\bar\lambda}\Phi_\Lambda(x)-1|<0.99978$; hence $|\Phi_\Lambda(x)|>2.2\cdot10^{-4}|e^{in\bar x\bar\lambda}|>0$; the non-vanishing; and "Corollary~5.4 and the displayed inequality of Corollary~5.5 hold with 0.3358 in place of 0.26." Rechecked with `sun_constants.py` (rerun, byte-identical): $B(0.3358)=0.9997793067<0.99978$ ✓ and $1-B(0.3358)=2.2069\cdot10^{-4}>2.2\cdot10^{-4}$ ✓. The proof correctly applies Proposition 5.7(c) with $s=0.3358$ to the $Y$ of (4.2) (valid since $\|w\|^2=ns(x)^2\le n(0.3358)^2$). The displayed inequality of Cor 5.5 with 0.3358, specialised to $a_1=\dots=a_{n-1}$, gives the disc $D(a,0.3358\,n/\sqrt{n-1})$ used in Remark 6.2(2) and the new Theorem B paragraph. Statement now claims exactly what is proved. ✓
- **R3 (drop $n\ge64$ from Theorem B(b)): correct and consistent.** Abstract l.53, Theorem B(b) l.135 now unconditional; attribution l.131 is "[Theorem 6.1, Remark 6.2, Theorem 6.3]"; the inserted paragraph (l.140–141) reads "Part (b) is Theorem 6.1(iii) for $n\ge64$ and Remark 6.2(1) for $2\le n\le63$. It also follows from the refinement of Theorem A: by Theorem 5.8 and Corollary 5.5, $p$ has no zero other than $a$ in the larger disc $D(a,0.3358\,n/\sqrt{n-1})$ (Remark 6.2(2))…". Checks: Remark 6.2(1) (which I and audit 2 blind-checked) proves (b) for every $n\ge2$; $0.3358\,n/\sqrt{n-1}>0.29\sqrt n$ for all $n$ (Remark 6.2(2)); the quantitative clause $|e^{-iu\bar\lambda}\varphi(u)-1|<0.0755$ for $|u|<0.29\sqrt n$, with $p(a+u)=Cu^{n-1}\varphi(u)$, $\varphi(0)=1$, $\bar\lambda$ the frequency mean, is verbatim Theorem 6.1(iii). `rem:smalln` resolves to Remark 6.2 (parts (1),(2) present); clean build, no undefined refs. The remark that Theorem 5.8 gives a larger radius is present and correct. ✓
- **R4 (Hayman 0.025 vs 0.0359; l.114, l.129, abstract l.53): correct, no overstatement.** My own interval check (mpmath.iv, 40 digits): $(\sqrt5-1)/(8e\sqrt5)=0.0254198>0.025$ (Hayman's Theorem-6 deduction, $\approx0.0254$), $(\sqrt5-1)/(4e\sqrt{10})=0.0359490>0.0359$ (with RS Theorem 6′, $e\sqrt{10}$ for $e\sqrt{20}$), ratio exactly $\sqrt2$ ($2\sqrt5/\sqrt{10}=\sqrt2$). The $R=\infty$ deduction does not use $n>36$, so the floor holds for all $n$, and $\max\{0.0359,0.15n^{-1/2}\}\ge0.0359$; thus "$\delta=0.0359$" for $l=1$ is correct. The only factor stated is RS's "about $\sqrt2$" (accurate; exactly $\sqrt2$ for Theorems A′/6′), and the paper states **no** improvement factor for its own 0.26/0.3358 — no sentence overstates anything. "Hayman's deduction of the constant 0.025 … gives $(\sqrt5-1)/(4e\sqrt{10})>0.0359$ in place of $\approx0.0254$" is precise (the $\approx0.0254$ is shown explicitly). ✓

**(3) Optional changes — all correct; no new unproven result.** O3 (l.701, runtime: "`concentration_constants.py` takes about half a minute") matches measured timing; O4 (l.561) makes "$F$ decreasing (proof of (iii))" explicit — $F$'s monotonicity was already proved in Theorem 6.1(iii); O5 (l.419, l.703) changes "beyond $t=40$" to "beyond the last grid point $T\le40$", matching the script, and adds the §9 lines "$\beta(0.267)>0$" and "$\log(B_2/\beta)<3.06$ at $s=0.26$", both of which the script does print (verified in `concentration_constants.txt`); O6 (l.291) adds "in this method", correctly scoping (actually weakening) the $C(\eps)$ claim; O2(i) (l.693) changes $w_0\in D(0,1)$ to $w_0\in\overline D(0,1)$, matching the maximum over $|w|\le1$ (bound unchanged). O1(a) (l.691) adds one new (correct, trivial) sentence: (P′) gives the strengthened Question 8.2 with $K=1/\delta$ — verified ($N_p(D(\bar a,R))\le(n-1)+R/\delta\le(n-1)+(r+R)/\delta$) — so it is a reformulation of (P); and "the answer is positive" → "the answer to Question 8.2 is positive" (disambiguation). The only genuinely new mathematical content anywhere is R4's literature computation (0.0359) and this trivial converse; both are correct and neither is a new unproven result of the paper. Declined suggestions (my O1/O2; audit 2's O1(b)/O2(ii)/O3/O7-first/O8) are reasonably declined in `REVISIONS.md` because they would add new constants/claims; declining them is fine.

**(4) Build, metadata, writing rule.** Copied `main.tex` to `/tmp/rr_build`, ran `pdflatex` 3×: all exit 0, **15 pages**, 0 undefined references/citations, 0 Overfull/Underfull boxes, no warnings (only log hit is `rerunfilecheck.sty`). Committed `main.pdf` text is byte-identical to the fresh build (PDF current). Metadata: `Author = Curated by Paata Ivanisvili`, `Creator`/`Producer`/`Subject`/`Keywords` empty, no XMP; source l.47 `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, l.9 `pdfauthor={Curated by Paata Ivanisvili}`, `pdfcreator={}`, `pdfproducer={}`. The acknowledgment (l.712) is the mandated string, still the last line before `\begin{thebibliography}` (l.714); a full scan of `main.tex` and the PDF text finds no other company/AI-lab/product/agent/email mention. ✓

### Verdict: PASS

My R1 and all of audit 2's R1–R4 are applied correctly; every applied optional change is correct and introduces no error or new unproven result; the build is clean, the committed PDF is current, and metadata and the writing rule are satisfied. No remaining required changes.

## Re-review (round 2)

**Version checked.** `main.tex` md5 `2b9e69e521b93df3c9033f6daef94595` (778 lines), `main.pdf` md5 `6596f0f401912ec412d92a49c2451482` (15 pp.), `code/` unchanged (R4′ is prose-only; no script is touched). Round-1 blob (md5 `ecc1437…`) is at commit `a5f798f`, round-2 blob (`2b9e69e…`) at `a3be133`; I extracted the round-1 blob with `git show a5f798f:…/main.tex` and diffed (all git reads, no writes).

**(1) R4′ is the only change — confirmed.** The round-1→round-2 diff is **exactly three single-line hunks**, at l.53, l.114, l.129, and nothing else:
- **l.53 (abstract):** "the value `$0.0359$` that his proof gives with **a refinement** of Rahman and Stankiewicz" → "the value `$0.0508$` … with **the refinements** of Rahman and Stankiewicz".
- **l.114 (§1.2):** inserts "their Lemma~A$'$ `\cite[(1.5)]{RS}` improves the coefficient bound of `\cite[Lemma~1]{Ha}` that Hayman uses on p.~129 of `\cite{Ha}` to `$|b_k|\le(\sqrt{n/2})^k\rho_0^k$` for `$k>1$`. With both refinements,"; changes the citation "`\cite[p.~130]{Ha}` then" → "`\cite[pp.~129--130]{Ha}`"; and "`$(\sqrt5-1)/(4e\sqrt{10})>0.0359$`" → "`$(\sqrt5-1)/(4e\sqrt5)>0.0508$`", "`$\delta=0.0359$`" → "`$\delta=0.0508$`". The trailing "$(\sqrt5-1)/(8e\sqrt5)\approx0.0254$" and "We did not find a further improvement of Theorem~7" are unchanged.
- **l.129 (after Theorem A):** "`$0.0359$` with **the refinement**" → "`$0.0508$` with **the refinements**".

This matches the "Round 2" section of `REVISIONS.md` exactly. No other line, theorem, constant, or reference changed.

**(2) R4′ computation — independently verified against the page images.** I rendered Hayman pp.129–130 and Rahman–Stankiewicz pp.165–167 (`/tmp/audit1/ha.pdf` PDF pp.14–15, `/tmp/audit1/rs.pdf` PDF pp.2–4) and read the images directly (the OCR text layer is garbled).
- **[Ha] p.129.** For `$y=\sum_\nu p_\nu e^{\omega_\nu z}$`, `$\sum(\deg p_\nu+1)=n$`, with `$\omega_0=\frac1n\sum\omega_\nu$`, `$\omega'_\nu=\omega_\nu-\omega_0$`, `$f=ye^{-\omega_0 z}$` satisfies `$P(D)f=0$`, `$P(D)=\prod_{\nu=1}^n(D-\omega'_\nu)=D^n+b_1D^{n-1}+\cdots+b_n$`, `$\Delta'=\max|\omega'_\nu|\le2\Delta$`, `$\sum\omega'_\nu=0$`; Lemma 1 gives `$|b_k|\le\Delta'^k n^{k/2}$` (`$k\ge2$`), `$b_1=0$`. So the coefficients in question are the `$b_k$` of `$P(D)=\prod(D-\omega'_\nu)$`, i.e. `$b_k=(-1)^k e_k(\omega'_\nu)$`.
- **[Ha] p.130.** `$t_0=\alpha/(2\Delta n^{1/2})$`, `$\alpha=(\sqrt5-1)/2$`, `$\alpha^2+\alpha=1$`; (5.1) `$\sum_{k\ge2}t_0^k|b_k|\le\sum_{k\ge2}(2t_0\Delta n^{1/2})^k<\sum_{k\ge2}\alpha^k=\alpha^2/(1-\alpha)=1$`; then **Theorem 6** gives `$\le n-1$` zeros in `$|z|\le n^{1/2}t_0/(e\sqrt{20})=\alpha/(4e\sqrt5\,\Delta)\doteq(39.3\Delta)^{-1}$` — i.e. Hayman's own value is `$(\sqrt5-1)/(8e\sqrt5)\approx0.0254$`, exactly the number the paper says it replaces.
- **[RS] p.165.** Lemma A hypothesis: `$z_\nu$` complex with `$\max_\nu|z_\nu|=\rho_0$`. Theorem A (= Hayman's) has radius `$\sqrt n/(e\sqrt{20})$`; RS "replace `$\sqrt n/e\sqrt{20}$` by `$\sqrt n/e\sqrt{10}$`".
- **[RS] p.166.** Lemma A: `$\varphi(z)=\{\prod_{\nu=1}^n(1-z_\nu z)\}^\varepsilon=\sum_0 b_k z^k$`, `$b_1=\sum z_\nu=0$`, `$\varepsilon=\pm1$`; (1.4) `$|b_k|<(\sqrt n)^k\rho_0^k$`, `$k>1$`. **Lemma A′ (1.5): `$|b_k|\le\{\sqrt{(n/2)}\}^k\rho_0^k$`, `$k>1$`** — verbatim the inequality the paper quotes.
- **[RS] p.167.** **Theorem 6′** has the *same* hypotheses as [Ha, Theorem 6] (`$t_0$` the positive root of `$\sum\alpha_\nu t^\nu=1$`, `$\alpha_\nu=\sup_{D_0}|a_\nu|$`) and radius `$R'_1=\min\{t_0\sqrt n/(e\sqrt{10}),\,R/(2e(10n)^{1/2})\}$` — `$e\sqrt{10}$` for `$e\sqrt{20}$`. The equivalent form (1.8) `$|b_{k,\varepsilon}|\le\{\sqrt{(n/2)}\}^k$` confirms the normalisation.
- **Lemma A′ applies to Hayman's `$b_k$`.** Taking `$z_\nu=\omega'_\nu$`, RS's `$b_k=(-1)^k e_k(z_\nu)$` (coeffs of `$\prod(1-z_\nu z)$`) equals Hayman's `$b_k=(-1)^k e_k(\omega'_\nu)$` (coeffs of `$\prod(D-\omega'_\nu)$`); both require sum zero (Hayman `$\sum\omega'_\nu=0$`, RS `$b_1=\sum z_\nu=0$`) and the same modulus bound `$\rho_0=\Delta'$`. So (1.5) bounds exactly Hayman's `$b_k$`, giving `$|b_k|\le(\sqrt{n/2}\,\Delta')^k\le(2\Delta\sqrt{n/2})^k=(\Delta\sqrt{2n})^k$`. Choosing `$t_0=\alpha/(\Delta\sqrt{2n})$` makes `$\sum_{k\ge2}t_0^k|b_k|\le\sum_{k\ge2}\alpha^k=1$` (Theorem 6′'s hypothesis), and Theorem 6′ (`$R=\infty$`) gives radius `$t_0\sqrt n/(e\sqrt{10})=\alpha/(e\sqrt{20}\,\Delta)=\alpha/(2e\sqrt5\,\Delta)=(\sqrt5-1)/(4e\sqrt5\,\Delta)$` — exactly the claimed constant.
- **Interval check (`mpmath.iv`, 60 digits, outward rounding).** `$(\sqrt5-1)/(4e\sqrt5)=0.05083968839\ldots\in(0.0508,0.0509)$`, so `$>0.0508$`; it is **exactly 2×** Hayman's `$(\sqrt5-1)/(8e\sqrt5)=0.0254198\ldots$` and **exactly `$\sqrt2$×** the round-1 (Theorem-6′-only) `$(\sqrt5-1)/(4e\sqrt{10})=0.0359491\ldots$`, and `$\alpha^2/(1-\alpha)=1$`. Each refinement contributes `$\sqrt2$`; together a factor 2 over Hayman. The text states only the two constants (and "`$\approx0.0254$`" shown explicitly) — no sentence overstates the factor. The constant is correct and `$\delta=0.0508$` for `$l=1$` holds.
- *Minor, optional (not required).* l.114 quotes RS's symbol `$\rho_0$` without re-defining it in the paper's notation; here `$\rho_0=\max|z_\nu|$` [RS] `$=\Delta'=\max|\omega'_\nu|\le2\Delta$` in Hayman's p.129 setting (and it cancels out of the final constant). It is traceable through the cited `[RS,(1.5)]`/`[Ha, Lemma 1]`; a half-line "`$\rho_0=\Delta'$`" would make the bullet self-contained. Does not affect correctness.

**(3) Build, metadata, writing rule.** Copied `main.tex` to `/tmp/rr2_build`, ran `pdflatex` 3×: all exit 0, **15 pages**, clean log (no `LaTeX Warning`, no Overfull/Underfull, no undefined/multiply-defined, no "rerun"; only grep hit is `rerunfilecheck.sty`). Committed `main.pdf` text is byte-identical to the fresh build (both md5 `491c9b59…`) — PDF current. The R4′ text renders (PDF shows "value 0.0508 … the refinements", "their Lemma A′ [RS, (1.5)] … to `$|b_k|\le(\sqrt{n/2})^k\rho_0^k$` for `$k>1$`", "`$(\sqrt5-1)/(4e\sqrt5)>0.0508$` in place of `$(\sqrt5-1)/(8e\sqrt5)\approx0.0254$`", "`$\delta=0.0508$`"). Metadata **unchanged**: raw `/Info` has `Author` = UTF-16 "Curated by Paata Ivanisvili", `/Creator()`,`/Producer()`,`/Subject()`,`/Keywords()` all empty, Title the paper title, no XMP packet. Writing rule: the only company/product mention in `main.tex` is the mandated acknowledgment (l.712), still the last line before `\begin{thebibliography}` (l.714); no other mention anywhere. ✓

### Verdict: PASS

R4′ is the only change between the round-1 version I passed and this one; it is applied correctly at l.53/114/129 and matches `REVISIONS.md`. The corrected constant `$(\sqrt5-1)/(4e\sqrt5)>0.0508$` is verified against the Hayman and Rahman–Stankiewicz page images (Lemma A′ (1.5) does bound the `$b_k$` of `$P(D)=\prod(D-\omega'_\nu)$`, and with Theorem 6′ the radius is `$(\sqrt5-1)/(4e\sqrt5\,\Delta)$`) and by interval arithmetic (exactly 2× Hayman's 0.0254). The build is clean, the committed PDF is current, and metadata and the writing rule are unchanged. No remaining required changes.

## Re-review (round 3)

**Version checked.** `main.tex` md5 `a7c76bdf591eba4a3a9462ac78e475ba` (778 lines), `main.pdf` md5 `b6c307ecd5df2ee9f61fec7c58a9cfa8` (15 pp.), `code/` unchanged (the edit is prose-only). Round-2 blob (`2b9e69e…`) is at commit `a3be133`, round-3 blob (`a7c76bdf…`) at `b0f9b5b`; extracted and diffed via `git show` (all git reads, no writes). This applies my own round-2 optional note (l.114 used `$b_k$`/`$\rho_0$` without defining them).

**(1) Only one change — confirmed.** The round-2→round-3 diff is **exactly one single-line hunk**, at l.114, and nothing else. The clause
"their Lemma~A$'$ `\cite[(1.5)]{RS}` **improves** the coefficient bound of `\cite[Lemma~1]{Ha}` that Hayman uses on p.~129 of `\cite{Ha}` **to `$|b_k|\le(\sqrt{n/2})^k\rho_0^k$` for `$k>1$`.**"
becomes
"their Lemma~A$'$ `\cite[(1.5)]{RS}` **sharpens** the coefficient bound of `\cite[Lemma~1]{Ha}` that Hayman uses on p.~129 of `\cite{Ha}` **by the factor `$2^{-k/2}$` in the `$k$`-th coefficient (`$k\ge2$`).**"
No other word changes; the surrounding sentence ("Theorem~6$'$ … `$e\sqrt{10}$` in place of `$e\sqrt{20}$`", "With both refinements, … gives `$(\sqrt5-1)/(4e\sqrt5)>0.0508$` in place of `$(\sqrt5-1)/(8e\sqrt5)\approx0.0254$`", "`$\delta=0.0508$`") is untouched. Matches the "Round 3" entry of `REVISIONS.md`. The previously-undefined symbols `$b_k$`,`$\rho_0$` are gone, as my round-2 note suggested.

**(2) "by the factor `$2^{-k/2}$` in the `$k$`-th coefficient" is accurate.** Re-read on the page images (`/tmp/audit1/hap-14.png`, `/tmp/audit1/rsp-03.png`):
- **[Ha] p.129, Lemma 1 (as used):** `$|b_k|\le\Delta'^k n^{k/2}=(\sqrt n\,\Delta')^k$`, `$k\ge2$` (`$b_1=0$`), for the `$b_k$` of `$P(D)=\prod(D-\omega'_\nu)$`, `$\Delta'=\max|\omega'_\nu|$`.
- **[RS] p.166, Lemma A′ (1.5):** `$|b_k|\le\{\sqrt{(n/2)}\}^k\rho_0^k=((n/2)^{1/2}\rho_0)^k$`, `$k>1$`, with `$\rho_0=\max|z_\nu|$`; and RS's own (1.4) `$|b_k|<(\sqrt n)^k\rho_0^k$` is Hayman's Lemma 1 bound in their notation.
- With `$z_\nu=\omega'_\nu$` (so `$\rho_0=\Delta'$`), the ratio of the Lemma A′ bound to the Lemma 1 bound on the `$k$`-th coefficient is `$(n/2)^{k/2}/n^{k/2}=(1/2)^{k/2}=2^{-k/2}$` — independent of `$n$` and of `$\rho_0=\Delta'$`, for every `$k\ge2$` (Hayman states `$k\ge2$`, RS states `$k>1$`, the same range; `$b_0,b_1$` are unaffected). Since `$2^{-k/2}<1$`, "sharpens … by the factor `$2^{-k/2}$`" correctly means the new bound is `$2^{-k/2}$` times Hayman's. The description is exact, and it entails the same `$t_0=\alpha/(\Delta\sqrt{2n})$` and hence the same radius `$(\sqrt5-1)/(4e\sqrt5\,\Delta)>0.0508$` verified in round 2. No downstream number changed.

**(3) Build, metadata, writing rule.** Copied `main.tex` to `/tmp/rr3_build`, ran `pdflatex` 3×: all exit 0, **15 pages**, clean log (no `LaTeX Warning`, no Overfull/Underfull, no undefined/multiply-defined, no "rerun"). Committed `main.pdf` text is byte-identical to the fresh build (both md5 `64087325…`) — PDF current; the new clause renders ("their Lemma A′ [RS, (1.5)] sharpens the coefficient bound of [Ha, Lemma 1] that Hayman uses on p. 129 of [Ha] by the factor `$2^{-k/2}$` in the `$k$`-th coefficient (`$k\ge2$`)"). Metadata **unchanged**: `Author` = UTF-16 "Curated by Paata Ivanisvili", raw `/Creator()`,`/Producer()`,`/Subject()`,`/Keywords()` all empty, Title the paper title, no XMP. Writing rule: the only company/product mention in `main.tex` is the mandated acknowledgment (l.712), still the last line before `\begin{thebibliography}` (l.714); no other mention.

### Verdict: PASS

The single l.114 edit is the only change, matches `REVISIONS.md`, and replaces the undefined `$b_k$`/`$\rho_0$` with an accurate statement of the improvement: Lemma A′ (1.5) sharpens Hayman's Lemma 1 coefficient bound (p.129) by exactly `$2^{-k/2}$` in the `$k$`-th coefficient for `$k\ge2$` (verified on both page images). No number or claim downstream is affected; the build is clean, the committed PDF is current, and metadata and the writing rule are unchanged. No remaining required changes.
