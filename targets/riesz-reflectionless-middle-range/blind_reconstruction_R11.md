Curated by Paata Ivanisvili

# Blind check of text R11 (no nonzero reflectionless measure in ℝ³ for all s in (1,7/5+ε₀))

Started 30 December 2026, 12:00 Pacific time; finished 12:23. Level: 1.
Input: blind_inputs/n047_R11_blind_statements.md (md5 2df0bbf4…), blind_inputs/n047_R11_cert_S_1333_1400.txt (md5 ed21dca5…), and my own report and programs for R10 (n047_R10_blind_reconstruction.md, code_n047_R10_blind). Nothing else about this subject was opened.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| (C1) growth conditions, H > 0, M(p;s) > 0 for all p and all s in J = [1.333,1.4] | PROVED (computer-assisted, rigorous interval arithmetic, limits included) | §1 |
| (C2) theorem for 1 < s < 7/5+ε₀ | PROVED, given Theorem R, (B2) and the known result for s ≤ 4/3 | §2 |

## 1. (C1): the data for all s in J

**1.1. Parameters.** s′ = 2.59, e = 0.11, m = 1.54, i₀ = s+0.2, j₀ = s−0.86, η = η₁ = 0.4, η₂ = 0.2; so κ = 2.59−s, n₀ = (s−0.59)/2, N = 3.59, j_d = s+1−e−m = s−0.65, c_z = −2j_d−2+j₀ = −s−1.56. Put sg = s−7/5, s = s_m+h_mz, z ∈ [−1,1]. In every line of the file dl = dj = −1, dg = 2; so every summand is co(s)·Λ^{sg}·f with **one common factor** Λ = G/(r|p|), G = (1+|p|²)/2, and f as for s = 7/5. Since Λ(r/|p|,1/|p|) = G/r, also H₀ = |p|^{e−2.4}·Λ^{sg}·Σco(s)f(r/|p|,1/|p|)·(powers as for s = 7/5): H and H₀ contain the same factor Λ^{sg}.

**1.2. The program** (extension of my R10 program; formulas for the entries of the matrix M′ in the variables (W_r−n₀W/r, W_τ, W, c) as in §2.1 of my R10 report). `gen11.py` expands the scaled entries in exact rational arithmetic, with the coefficients as polynomials in z (degree ≤ 3) and all exponents as linear functions of s. The scaling exponents are: near x ½(s+1, i₀, s+3−η, s+1+η₁); near 0 ½(j₀, j₀, j₀+2, −c_z); near infinity ½(m, m, m+2, N+η₂). Result (exact): in each chart there are only two s-dependent factors, Ψ = (G/P)^{sg} and 1 near x; (G/r)^{sg} and (P/r)^{sg} near 0; the same with G/P², r/P, 1/P near infinity. All exponents of the small variable (r, P, 1/P) are either identically 0 in s or > 0 for all s ∈ J (smallest value 0.085), except
(i) the terms const(s)·(P^e−1)r^{−s−2}, regular after division by r, and
(ii) terms r^{−0.2} in the entries Tc and Wc; the sum of their coefficients at r = 0 vanishes **identically in s**, that is for every power of z. For Tc this is Σ_{B,q=0,l=−2.4}co(s) = n₀(s)e/2: 10^{−9}·21353750 = n₀(s_m)e/2 and 10^{−9}·921250 = h_me/4, exactly.

`cert11.cpp`: own interval arithmetic (`ival.h`, tested for R10), Taylor forms on boxes in (t, angle, z), t = log of the small variable: the coefficient of σ^l, σ = (z−z_c)/h_z, l < 4, is expanded at z = z_c to the degree 7−l in (t,angle) with Lagrange remainder over the box; the coefficient of σ⁴ is enclosed for all z of the box. Test on a box: Gershgorin's condition for RM′Rᵀ, R = inverse approximate Cholesky factor at the centre. Charts, angles and skipped boxes (r < ½) as for R10: r = e^t, t ∈ [−80,−0.693]; P = e^t, t ∈ [−80,0]; 1/P = e^t, t ∈ [−150,0]; and one strip per chart for the limit (small variable in [0,e^{−80}], [0,e^{−80}], [0,e^{−150}]), where the terms with positive exponents are replaced by intervals.

| chart | initial boxes | verified boxes (t,angle,s) | skipped (r < ½) | failed | limit strip: verified / failed |
|---|---|---|---|---|---|
| near x | 768 | 12836 | 0 | **0** | 32 / **0** |
| near 0 | 784 | 19153 | 162 | **0** | 52 / **0** |
| near ∞ | 1344 | 36677 | 185 | **0** | 32 / **0** |

(24 s on 8 cores.) The complete list of the 2896 initial boxes with the numbers of verified sub-boxes is `code_n047_R11_blind/run_deg7_boxes.log`.

*Reproduction:* `python3 gen11.py n047_R11_cert_S_1333_1400.txt terms11.txt; g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o cert11 cert11.cpp; ./cert11 terms11.txt 110`.

**1.3. Growth conditions** (`growth11.py`, exact fractions). All orders and all bounds are linear in s, so the end points of J suffice; the check was made for s = 1.333, 1.4 and also 1.404. At x: F_a = O(r^{−s−1.6}), F_b = O(r^{−s−1}), F_c = O(r^{−s−0.4}), H = O(r^{−s−0.2}), H−H₀ = O(r^{−s+0.8}) (needed: r^{−s−1.8}, r^{−s−1.2}, r^{−s−0.4}, r^{−s−1}, r^{−s}); at 0: |p|^{−j₀−1}, |p|^{−j_d−1}, |p|^{c_z+1}, |p|^{−j₀}, and at infinity |p|^{−2.54}, |p|^{−2.665}, |p|^{−2.79}, |p|^{−1.54}, all with equality. Parameters: 0.4 < κ, 0 ≤ j₀ < 1.59, e+j₀ = s−0.75 < s+1, m < 1.59, 0 < j_d < 1.59, c_z = −s−1.56 > −3.59, s′ < 4−s (s < 1.41). **All hypotheses of (B2) on the growth hold for every s ∈ J** (and for s ≤ 1.404).

**1.4. Tests.** (a) `check_def11.py`: the exact list against the quadratic form computed directly from its definition in ℝ⁴ (numerical derivatives, 60 digits), 30 random points at all scales, s = 1.333, 1.4 and random s: relative difference ≤ 1.2·10^{−42}. (b) `test_box11.py`: 3240 random containment tests of the Taylor forms, a third of the boxes in the limit strips, 200 digits: no violation. (c) The run was repeated with the degrees (6 in (t,angle), 3 in s) and (9, 5): again no failed box (`run_deg6_summary.log`, `run_deg9_summary.log`). (d) Changed data (one coefficient of H by 20 %, the slopes of some terms of F_c by 5 %) are rejected.

**1.5. Conclusion.** The boxes and strips cover {(p,s): p ≠ 0, x, b ≥ 0, s ∈ J}. So for every s ∈ J: H > 0 (it is the entry TT of M′), M(p;s) is positive definite for all (a,b) ≠ (0,0), (1,0), and the scaled matrix M̂(p;s) is ≥ c₀ > 0 with one c₀ for all p and s, including the limits at x, 0, ∞ (compactness). *What is rigorous:* everything, provided that compiler and processor respect the rounding mode (tested with 4000 random operations for R10; same header file). **Verdict (C1): PROVED (computer-assisted, rigorous interval arithmetic).**

## 2. (C2): the theorem for 1 < s < 7/5+ε₀

**2.1. Positivity for 1.333 ≤ s < 7/5+ε₁.** For s ∈ J, (C1) and (B2) give γ₀(s) > 0 with Q_s[m] ≥ γ₀(s)u(e₁)² for all m. For s slightly larger than 7/5 we use the same formulas of the file (sg = s−7/5 > 0).

*Lemma.* There is ε₁ ∈ (0,1/250) such that M(p;s) is positive definite for all p ≠ 0, x and 7/5 ≤ s < 7/5+ε₁.
*Proof.* By 1.2, on each closed chart the entries of the scaled matrix M̂(p;s) are finite sums of terms Ψ·S^{E(s)}·a(s)·k, where S is the small variable, a(s) a polynomial, k a continuous function on the closed chart, Ψ = ψ^{sg} with a positive continuous function ψ on the closed chart, or 1, and E(s) is linear in s, either identically 0 or > 0 at s = 7/5. (The factor (P/r)^{sg} near 0 and its analogue near infinity are of this kind after S^{sg} is included in S^{E(s)}.) Such terms converge uniformly as s → 7/5. There remain (i) const(s)·((P^e−1)/r)·S^{E}, E ∈ {0, 0.2}, which is of the same kind, and (ii) r^{−0.2}g(p;s), where g is smooth in (p,s) near p = x and g(x;s) = 0 for all s, because the sum of the coefficients vanishes identically in s. Hence |g(p;s)−g(p;7/5)| ≤ C|s−7/5|r and r^{−0.2}|g(p;s)−g(p;7/5)| ≤ C|s−7/5|r^{0.8} → 0 uniformly. So M̂(·;s) → M̂(·;7/5) ≥ c₀ uniformly. ∎

By 1.3 the growth conditions hold for s ≤ 1.404. So (B2) gives **Q_s[m] ≥ γ₀(s)u(e₁)² with γ₀(s) > 0 for every s ∈ I := [1.333, 7/5+ε₀), ε₀ := min(ε₁,1/250).**

**2.2. The kernel** (as in §3.3 of my R10 report). Fix s ∈ I. For x, y ≠ 0, x ≠ y let α(x,y) = |x|^{−s−1}|y|^{−e}h₁(|x−y|/|x|,|y|/|x|),
G₂ = Y(y,z)·[K(y−x)−K(z−x)], Y(y,z) = ½|y|^{−e}|z|^{−e}(y−z)|y−z|^{−s′−1}, G₅ = Φ(x,y;z) = |z|^{−e}[α(x,y)φ(y−z)−α(y,x)φ(x−z)], b = Sym_{y,z}(G₂+G₅).
Φ(x,y;z) = −Φ(y,x;z); b is continuous in (y,z) for distinct points. Since α(e₁,y) = |y|^{−e}h₁(y) and α(y,e₁) = |y|^{−s−1}h₁(y/|y|²) = |y|^{−e}h₀(y), and ∇u(y) = −∫(y−z)|y−z|^{−s′−1}dm(z), the antisymmetry of Y gives ∬b(e₁;y,z)ρ(y)ρ(z)dydz = Q_s[m], dm = |y|^{−e}ρdy (absolutely convergent, s′ < 3). b is homogeneous of degree −A, A = 2e+s+s′, and invariant under rotations; so for x = ROe₁ and ρ_R = ρ(RO·) the double integral is R^{6−A}Q_s[|y|^{−e}ρ_Rdy], and (B2) gives

∬[b(x;y,z)−h(x,y)h(x,z)]ρ(y)ρ(z)dydz ≥ 0, h(x,y) = γ₀^{1/2}|x|^{(s′−s−2)/2}φ(x−y)|y|^{−e} > 0,

for all x ≠ 0, ρ ∈ C_c(ℝ³∖{0,x}); h is continuous for x, y ≠ 0, x ≠ y.

**2.3. The parameters of Theorem R for s ∈ I** (1.333 ≤ s < 1.404). A = 2e+s+s′ = 2.81+s, D = A/3: s < D ⇔ s < 1.405, D < (2+2s)/3 ⇔ s > 0.81. σ = (s+s′)/2 ∈ [1.9615, 1.997), so s < σ < 2. b₀ = A−2σ = 2e = 0.22. η_R = n₀(s) = (s−0.59)/2 > 0; σ−η_R = s′−1 = 1.59, σ+η_R = s+1. e₀ = 1.59 ∈ [s,σ). τ = e+j_d = s−0.54 ∈ [0,A−2s) = [0,2.81−s). θ = s′+e−1 = 1.70 > s. (j₀ = s−0.86 < j_d = s−0.65.)

**2.4. |G₂|, |G₅| ≤ C·MM.** From the growth conditions, for |x| = 1: α(x,y) = O(|y|^{−e−j₀}), α(y,x) = O(|y|^{−e−j_d}) for |y| ≤ ½; and |α(x,y)| ≤ C|x−y|^{−s−1}, |α(x,y)−α(y,x)| ≤ C|x−y|^{−s} for 1/16 ≤ |x|,|y| ≤ 16, because h₁−h₀ = n₀(1−|y|^e)|y−e₁|^{−s−1}+H−H₀ = O(|y−e₁|^{−s}) near e₁. By homogeneity let R = |x₃| = 1. We use
(∗) Φ = |z|^{−e}{α(x,y)[φ(y−z)−φ(x−z)]+[α(x,y)−α(y,x)]φ(x−z)}, |Y| ≤ C|y|^{−e}|z|^{−e}|y−z|^{−s′}.

*Regime 1* (|x₂| ≥ 1/8, |x₁| ≥ 1/16; MM = r₁^{−1.59}r₂^{−s−1}, r₂ ≤ r₃ ≤ 2r₂ ≤ 4). If r₁ = |y−z|: |G₂| ≤ Cr₁^{−s′}·r₁r₂^{−s−1}, |Φ| ≤ Cr₂^{−s−1}(r₁^{1−s′}+r₂^{1−s′}). If r₁ = |x−z|: |G₂| ≤ Cr₂^{−s′}r₁^{−s}, |Φ| ≤ Cr₂^{−s−1}(r₂^{1−s′}+r₁^{1−s′}). If r₁ = |x−y|: |G₂| ≤ Cr₂^{−s′}r₁^{−s}, and by (∗) |Φ| ≤ C(r₁^{−s−1}·r₁r₂^{−s′}+r₁^{−s}r₂^{1−s′}) ≤ Cr₁^{−s}r₂^{−s′}. Since r₁^{−s}r₂^{−s′} = MM·(r₁/r₂)^{1.59−s} and 1.59−s > 0, all are ≤ C·MM.

*Regime 2* (|x₂| ≥ 1/8, δ = |x₁| < 1/16; MM = δ^{−τ}ℓ^{−1.59}, ℓ = |x₂−x₃|). x₁ = z: |G₂| ≤ Cδ^{−e}ℓ^{−s}, by (∗) |Φ| ≤ Cδ^{−e}ℓ^{−s}. x₁ = y: |G₂| ≤ Cδ^{−e}(1+ℓ^{−s}), |Φ| ≤ C(δ^{−e−j₀}+δ^{−e−j_d}ℓ^{1−s′}). x₁ = x: |G₂| ≤ Cℓ^{−s′}·ℓ, and Φ(x,y;z) = −Φ(y,x;z) reduces Φ to the case x₁ = y. As s ≤ 1.59, e ≤ τ, e+j₀ ≤ e+j_d = τ: ≤ C·MM.

*Regime 3* (δ = |x₂| < 1/8; MM = δ^{θ−A}q). For the two small points v, w and 0 ≤ a, a′ ≤ τ, 0 ≤ a″ ≤ 1.59: |v|^{−a}|w|^{−a′}|v−w|^{−a″} ≤ Cδ^{−a−a′−a″}q (if |x₁| < δ/8, then |v−w| ≥ 7δ/8; and q ≥ c always).
x₃ = x: |G₂| ≤ C|y|^{−e}|z|^{−e}|y−z|^{1−s′} ≤ Cδ^{−2e+1−s′}q; |Φ| ≤ C|z|^{−e}(|y|^{−e−j₀}|y−z|^{1−s′}+|y|^{−e−j_d}) ≤ C(δ^{−2e−j₀+1−s′}+δ^{−2e−j_d})q.
x₃ = y: |G₂| ≤ C|z|^{−e}|z−x|^{−s} ≤ Cδ^{−e−s}q; Φ by antisymmetry as for x₃ = x.
x₃ = z: |G₂| ≤ C|y|^{−e}|y−x|^{−s} ≤ Cδ^{−e−s}q; α is homogeneous of degree −e−s−1, |φ(y−z)−φ(x−z)| ≤ C|x−y|, so by (∗) |Φ| ≤ Cδ^{−e−s−1}(δ/|x−y|)^s if |x₁| ≥ δ/8, and |Φ| ≤ Cδ^{−e−s−1}(δ/|x₁|)^{e+j_d} if |x₁| < δ/8; in both cases ≤ Cδ^{−e−s−1}q.
As δ < 1, we need θ−A ≤ each exponent, that is θ ≤ min(s+1, s+1−j₀, s+s′−j_d, s′+e, s′+e−1) = min(s+1, 1.86, 3.24, 2.70, 1.70) = 1.70 = θ. ✓.

**2.5. Conclusion.** For s ∈ I all hypotheses of Theorem R hold, so 0 is the only reflectionless measure with μ(B(x,r)) ≤ r^s. For 1 < s ≤ 4/3 this is the known result. Since 1.333 < 4/3, (1,4/3] ∪ I = (1,7/5+ε₀). ∎

**Verdict (C2): PROVED, given Theorem R, (B2) and the known result for 1 < s ≤ 4/3 (allowed facts; (B2) was proved in my R10 report), and (C1).** ε₀ > 0 exists by compactness; it is not computed, and this construction gives at most ε₀ ≤ 1/200, because s < D needs s < 1.405.
