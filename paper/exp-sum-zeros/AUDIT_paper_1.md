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
(pending)

## Required changes
(pending)

## Optional suggestions
(pending)
