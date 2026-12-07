# exp-sum-zeros — Hostile audit (with literature duty) of constructor_A.md (save 14)

Role: hostile auditor with literature duty (`targets/ROLES.md`). Date: 2026-12-07.

**Version audited.** `constructor_A.md` save 14 (31359 bytes, mtime 2026-12-07 02:02, sha256 prefix `e48e84856910952a`);
`code_A/` and `NOTE.md` as of the same time. No git write command was run. Files written in the repository: this file and
`code_audit/recheck_constants.py`, `code_audit/stress_tests.py` (both < 10 kB). Third-party sources were kept in /tmp only.
Status of this file: COMPLETE (save 4).

## Summary

No [proved] claim is wrong. Every proof of A1–A7 was checked line by line. All constants were recomputed independently
(`code_audit/recheck_constants.py`, mpmath, exact breakpoints, no reuse of `code_A`). The three external inputs were read
in the original texts and match their use:
- the Khovanskii–Yakovenko Rolle lemma (A3);
- the displayed inequality in the proof of Nazarov's Lemma 4.2 (A4);
- the Meckes–Meckes concentration inequality on U(n) (A6, A7).

Stress tests (`code_audit/stress_tests.py`) found nothing inconsistent: the exact HCIZ determinant against Monte Carlo, an
adversarial search at RMS spread 0.26, and the first zero after an (n−1)-fold zero for n = 64, 120, 200.

Two claims need small, fully specified fixes. A3 needs its "audit item" replaced by the verified citation. A6s needs the
monotonicity-in-n argument, which the code does not supply. The remaining remarks concern wording or attribution.

**Novelty.**
- **Known.** A1, A2 and A3 are known; A3 is exactly Khovanskii–Yakovenko 1996, Theorem 2.
- **Routine re-optimisation.** A4 re-optimises one parameter in Nazarov's 1993 proof of Lemma 4.2; at ε = 1 it is
  weaker than Voorhoeve 1976.
- **A5.** The identity is the classical HCIZ (Harish-Chandra) formula, valid for complex arguments. The zero-set
  criterion follows at once; it was not found stated anywhere.
- **New as far as we can tell.** A6 (Hayman's constant 0.025 raised to 0.26), A6′(ii)–(iii), A6s, A6u and A7.
- **A6′(i)** is classical (Hermite–Genocchi / B-spline). Its confluent two-point case (Kummer function, Bessel zeros)
  already appears in the time-delay literature on "multiplicity-induced dominancy".

Nazarov's Problem 1 appears to be **open**: no solution was found, and Khovanskii–Yakovenko (1996, §3.4) list the closely
related question (is the Chebyshev excess bounded as #Λ → ∞?) as unsettled.

## FINAL VERDICT per claim

| claim | verdict | novelty | reason (details below) |
|---|---|---|---|
| A1 (n = 2) | **VALID** | KNOWN (elementary; n = 2 case of Langer's lemma; sharpness by sin z is folklore) | exact count ⌈2r/π⌉ checked; (P) iff δ ≤ π/2 checked against NOTE (P) (N ≤ l+n−2) |
| A2 (collinear) | **VALID** | KNOWN (Langer 1931; Nazarov 1993 Lemma 1.3; also Voorhoeve 1976 and KY 1996 Thm 2 with ℒ = diam Λ) | rotation/shift reduction and strip width 2r checked |
| A3 (path length) | **VALID WITH FIXES** (F1) | KNOWN: Khovanskii–Yakovenko 1996, Theorem 2 (+ Corollary 2 of Theorem 1, Corollary of Lemma 4) | (V4) holds exactly as used, constant 1, under weaker hypotheses than stated; citation must replace "audit item" |
| A4 ((1+ε)(n−1)) | **VALID** (wording F3) | method KNOWN (proof of Nazarov 1993 Lemma 4.2); the (1+ε)(n−1) + C(ε)r corollary was not found stated: NEW AS FAR AS WE CAN TELL as a statement, but routine; the ε = 1 case is beaten by Voorhoeve 1976 | displayed inequality matches draft lines 4642–4677 (up to a sign typo in the draft); K = 25 constants recomputed |
| A5 (HCIZ criterion) | **VALID** (wording F5) | identity KNOWN (Harish-Chandra 1957; Itzykson–Zuber 1980; Harish-Chandra's formula holds on the complexified Cartan subalgebra); criterion: immediate, NEW AS FAR AS WE CAN TELL as a stated tool | continuation, confluent case, Remarks (a)–(c) (Weingarten E\|Y\|², Lipschitz) checked by hand; formula checked numerically against the exact determinant |
| A6 (RMS-Hayman, 0.26) | **VALID** (completeness F4) | NEW AS FAR AS WE CAN TELL (Hayman 1973 Thm 7: 0.025; the refinements of Hayman's constants that I located improve them by factors ≤ 2) | (C_12) is exactly MM Cor. 17 (k = 1); constant 12, HS metric, LSI 6/N verified; β(0.26) = 0.12742 recomputed; s ≤ ρ checked |
| A6′ ((n−1)-fold zero) | **VALID** | (i) KNOWN (Hermite–Genocchi; B-spline/Dirichlet average; two-point confluent case in the time-delay literature); (ii), (iii) NEW AS FAR AS WE CAN TELL | Jensen step, Lukacs reduction, moment and MGF bounds, B(0.29) ≤ 0.857 for n ≥ 64 recomputed |
| A6s (n/40) | **VALID WITH FIXES** (F2) | NEW AS FAR AS WE CAN TELL | saddle (Rouché), Bromwich contour, the six bounds re-derived; margin recomputed (> 0 iff n ≥ 117); monotonicity in n must be stated |
| A6u (ℓ¹-Hayman) | **VALID** | NEW AS FAR AS WE CAN TELL (its disc corollary is not new, as the constructor says) | convexity reduction to one Dirichlet row checked; constant 0.7334 ≤ 0.74 recomputed |
| A7 (tight cluster) | **VALID** | NEW AS FAR AS WE CAN TELL | rank/determinant reduction (incl. multisets), Jensen step, C_1 = 0.276 / 0.121, δ = 0.1535 recomputed |

A8 (numerics) and A9 (open lemma) are not [proved] claims. Spot checks of A8 agree with my own values: R_3 = 1.84981,
R_4 = π/√2, and the Bessel-zero location of the first zero (below). One caveat on A8(ii): its range "≈ 0.6n–1.4n" for
the next zero after an (n−1)-fold zero is not universal (optional fix F9).
- For the n-th roots of unity, h_m(λ) = 1 if n | m and 0 otherwise, so φ is a power series in (iu)^n. Its first zero is
  ≈ ((2n−1)!/(n−1)!)^{1/n} → 4n/e ≈ 1.47n.
- For equispaced real nodes the first zero is exactly π(n−1).

Neither affects Conjecture A6″, which is a lower bound. A9 is consistent with the literature (§L3).

## Detailed checks

Notation as in `constructor_A.md`. "Recomputed" means computed by my own code (`code_audit/recheck_constants.py`), not by
rerunning `code_A`. I also reran `code_A/constants.py` and `code_A/saddle_constants.py`; both agree with the recomputation.

### A1 (n = 2) — VALID
- Zeros of c_1e^{iλ_1z} + c_2e^{iλ_2z} form one arithmetic progression z_* + kh·u, with h = 2π/|λ_1 − λ_2| ≥ π, all simple.
- An open chord of length ≤ 2r contains at most ⌈2r/h⌉ points; this includes the integer case 2r/h = m, where the open
  segment holds ≤ m points.
- NOTE (P) reads N ≤ l + n − 2 = l for n = 2, and ⌈2δl/π⌉ ≤ l iff δ ≤ π/2. The sin z example (zeros 0 and π in
  D(π/2, δ), δ > π/2) is correct.
- Special case through A5: for n = 2, Φ_Λ(x) = 0 iff (x_1 − x_2)(λ_2 − λ_1) ∈ 2πℤ∖{0}. This is the same progression.

### A2 (collinear spectra) — VALID
- Langer's lemma is quoted correctly from the draft (statement lines 888–893, proof 1046–1093): an open vertical strip of
  width h holds at most (n−1) + μh/(2π) zeros for real exponents spanning [0, μ].
- If λ_k = μ_0 + e^{iα}t_k with t_k ∈ [0, μ] and μ ≤ 2, then e^{−iμ_0z}p(z) = q(e^{iα}z), with q a real-exponent sum; a
  disc of radius r lies in an open strip of width 2r. Hence N ≤ (n−1) + 2r/π.
- "(P′), hence (P), with δ = π/2" is correct, by an openness argument I checked. The zeros in the open disc D(z_0, δl) lie
  in D(z_0, r′) for some r′ < δl, so N ≤ (n−1) + r′/δ < (n−1) + l, i.e. N ≤ l + n − 2. This also confirms NOTE §2's
  "(P) ⇔ (P′), same δ" for open discs.

### A3 (path length) — VALID WITH FIXES
- (V1)–(V3) are correct. For (V3): arg e^{iμz} = Re(μz) + const and ∫_0^{2π} r|μ||sin(θ + β)| dθ = 4r|μ|, so
  V = 2r|μ|/π.
- (V4) checked in the source. Khovanskii–Yakovenko, J. Dynam. Control Systems 2 (1996) 103–123: Theorem 1 holds for f
  meromorphic in a neighbourhood of Γ, and Corollary 2 reads: "If Γ is the boundary of a convex bounded plane domain,
  then V_Γ(f) ≤ V_Γ(f′) + 1". V_Γ is extended by continuity to functions with zeros on Γ. So the constant is exactly 1,
  and zero-freeness of f, f′ on Γ is not even needed; the circle-perturbation step in A3 is harmless but unnecessary.
- The elimination chain g_{j+1} = e^{−i(λ_{j+1}−λ_j)z}g_j′ is correct. g_j′ ≢ 0 for j < n because g_j has ≥ 2 distinct
  exponents and the c_k^{(j)} are non-zero. Summing gives N ≤ (n−1) + (2r/π)Σ|λ_{j+1} − λ_j|.
- Path-length bound, redone: the within-strip cost is 2m + hn − 2 and the transitions cost (m−1)(2 + 2h) = 2m + 2 − 2h, so
  ℓ ≤ 4m + hn ≤ 4√2·√n + 4 ≤ 6√n + 8. Correct, though weaker than KY's ℒ_ℂ(Λ) < 2(√#Λ + 1)·diam Λ ≤ 4√n + 4.
- Known result. KY Theorem 2 gives Chebyshev excess s(d, Λ, U) ≤ (1/π)ℒ_U(Λ) for bounded convex U; for a disc of
  radius r, ℒ_U = 2rℒ_ℂ. That is exactly A3. The constructor's tag "known result" is right, but the "audit item" text must
  be replaced (F1).
- Unit circle: ℓ ≤ 2π gives δ = 1/4. Correct.

### A4 ((1+ε)(n−1)) — VALID
- Draft lines 4632–4683 (Lemma 4.2: "≤ 4(n−1) + 7λr"; Friedland–Yomdin, Studia Math. 218 (2013), quote it as 4m + 7λr
  for m + 1 terms) were checked step by step:
  - **Turán step.** The interval Turán lemma with constant 4e (draft lines 4590–4598, derived from Turán's power-sum lemma
    (1.2), lines 628–702, with the factor e^{|I| max|Re λ_k|} absorbing complex exponents) gives
    M ≤ {4e(R+r)/(2r)}^{n−1} e^{λ(R+r)} m on the segments I_ζ ⊃ J_ζ.
  - **Blaschke step.** The pseudo-hyperbolic distance of two points of the disc of radius r/R is ≤ 2(r/R)/(1 + r²/R²),
    so max_{D_r}|B_ξ| ≤ 2rR/(R²+r²). The draft says "is equal to"; it should be "≤", and the supremum is not attained
    for ξ in the open disc.
  - **Comparison step.** This gives N ≤ [(n−1) log(4e(R+r)/(2r)) + λ(R+r)] / log((R²+r²)/(2rR)). The draft prints the
    reciprocal of log(2rR/(R²+r²)), which is negative: a sign typo. A4 has the correct sign.
- Recomputed: Nazarov's choice R = 6r gives 3.2318(n−1) + 6.2166 r (≤ 4(n−1) + 7r ✓); K = 25 gives ratio 1.95908 and
  C = 10.28755, so 2(n−1) + 10.3 r ✓. The ratio log(2e(K+1))/log((K²+1)/(2K)) = 1 + log(4e)/log(K/2) + o(1) → 1, so
  C(ε) grows like exp(c/ε). Correct as stated (C(ε) is not claimed to be polynomial).
- The consequences for (P′) and (P) (l ≥ 2ε(n−1), with δ ≤ 1/(2C(ε))) and the choice K ≍ n/r giving
  O((n + r)/log(2 + n/r)) were checked.
- Literature (see §L3): Voorhoeve 1976 gives 2(n−1) + (4/π)r in a disc, better than A4 at ε = 1. A4 is useful only for
  ε < 1.

### A5 (HCIZ criterion) — VALID
- **HCIZ identity.** Correct, with the correct normalisation ∏_{p<n} p!. For complex a, b, Harish-Chandra's formula is
  stated on the complexified Cartan subalgebra (McSwiggen's survey, eq. (1.2)), so no new argument is needed. The
  constructor's continuation argument (identity theorem on the connected set {Δ(a)Δ(b) ≠ 0}, agreement on its real points,
  a totally real submanifold of full dimension) is also correct; it should be spelled out in one sentence (F5).
- **n = 2 by hand.** d_1 = λ_1 + t(λ_2 − λ_1) with t = |U_12|² uniform on [0,1]. Computing E e^{i(x_1d_1+x_2d_2)} gives
  exactly det/(Δ(ix)Δ(λ)), with sign conventions Δ(x) = ∏_{i<j}(x_j − x_i).
- **Numerical check.** `stress_tests.py hciz` compares Monte Carlo (2·10^5 Haar samples) with the exact determinant
  formula (mpmath) for complex x, λ: |difference| = 5.9·10^{−4} at n = 3 and 1.5·10^{−3} at n = 4. Both are within the
  sampling error.
- **Criterion.** With distinct λ, Δ(λ) ≠ 0, so the matrix is singular iff Φ_Λ = 0. Confluent case: x ↦ det[e^{iλ_kx_j}]/Δ(x)
  is entire and symmetric. At a multiset with distinct values y_a of multiplicities m_a it equals ± (confluent determinant
  with rows ∂^q e^{iλ_kz}/q!) / ∏_{a<b}(y_b − y_a)^{m_am_b}. The criterion with multiplicities follows.
- **Remark (b), redone.** E|U_11|⁴ = 2/(n(n+1)), same row or column 1/(n(n+1)), otherwise 1/(n²−1). The cross sums are
  Σ_{k≠k′}λ′_k\bar λ′_{k′} = −‖λ′‖² and likewise for w, so E|Y|² = ‖w‖²‖λ′‖²(a − 2b + c) = ‖w‖²‖λ′‖²/(n²−1). ✓
  Since ‖λ′‖² ≤ n, E|Y|² ≤ n²s²/(n²−1) ≤ (4/3)s² for n ≥ 2. ✓
- **Remark (c).** Y(U) − Y(V) = tr(W(U−V)ΛU*) + tr(WVΛ(U−V)*), hence the Lipschitz constant 2‖W‖_HS‖Λ‖_op = 2√n·s. ✓

### A6 (RMS-Hayman) — VALID
- **Cited input.** Read in the source: E. Meckes, M. Meckes, Electron. Commun. Probab. 18 (2013), arXiv:1210.2681,
  Appendix. Theorem 15: U(N) with Haar measure and the HS metric satisfies LSI with constant 6/N, where LSI(C) means
  Ent(f²) ≤ 2C∫|∇f|². Corollary 17 (k = 1): P[F ≥ EF + t] ≤ e^{−Nt²/(12L²)} for F L-Lipschitz in the HS metric. The
  shared theorem/corollary counter was checked, so items 15 and 17 are the right ones. (C_12) is exactly this statement.
- **Application.** F = |Y|, L = 2√n·s, N = n gives P(|Y| > m_1 + t) ≤ e^{−t²/(48s²)} (κ = 12), using E|Y| ≤ √v = m_1.
  Chebyshev gives v/t². Then:
  - |e^{iX} − 1 − iX + X²/2| ≤ ψ_3(|X|) for complex X;
  - EY = 0 because E d_j = λ̄;
  - |EY²| ≤ E|Y|² ≤ v;
  - Eψ_3(|Y|) = ∫(e^t − 1 − t)P(|Y| > t)dt.
  So β(s) is a valid lower bound. T(t; s) is nondecreasing in s for each t, so β decreases and B_2 increases in s, which
  justifies "s ≤ 0.1 ⇒ C_1 = 0.28" in A7.
- **Recomputed values.**

| s | β(s) | B_2(s) |
|---|---|---|
| 0.05 | 0.996531 | 1.12469 |
| 0.10 | 0.975539 | 1.28551 |
| 0.25 | 0.277298 | — |
| 0.26 | **0.127422** | 2.70611 |
| 0.265 | 0.041717 | — |
| 0.267 | 0.00521 | — |
| 0.268 | −0.01354 | — |

  So "β(0.26) = 0.127, β > 0 up to 0.267" is exact.
- **Corollary (a).** n points in an open disc of radius 0.26 have s < 0.26 (s² ≤ (1/n)Σ|x_j − c|²). ✓
  **Corollary (b).** s(x)² = ((n−1)/n)(s_a² + |u|²/n) for x = (a, ā+u); the cross term vanishes because Σ(a_j − ā) = 0. ✓
  The radius √n·(0.26² − s_a²)^{1/2} follows. A coincidence w = a_j is handled by the multiset criterion. ✓
- **Hayman's setting.** Hayman's Theorem 7 is stated for quasi-polynomials (repeated frequencies with polynomial
  coefficients). A6 is proved for 𝓔_n. The extension is a two-line Hurwitz argument, which should be added (F4); without
  it the sentence "this is Hayman's Theorem 7 with 0.025 replaced by 0.26" covers only the distinct-frequency case.
  Hayman's other branch is irrelevant: 0.26 > 0.15n^{−1/2} for all n ≥ 1.
- **Adversarial numerics** (`stress_tests.py a6`: Nelder–Mead over spectra in the unit disc and zero shapes, at
  s(x) = 0.26 exactly). Minimal |E e^{iY}| found:

| n | min \|E e^{iY}\| | note |
|---|---|---|
| 2 | 0.95554 | equals sin(0.52)/0.52, the exact n = 2 value |
| 3 | 0.96656 | |
| 4 | 0.96443 | |
| 5 | 0.96663 | |

  All are far above the proved 0.1274. The bound is very conservative, but not wrong.

### A6′ ((n−1)-fold zero) — VALID
- **(i)** The conditions p^{(m)}(0) = 0 for m ≤ n−2 form a rank n−1 Vandermonde system, and p_0 = [λ_1..λ_n](e^{iz·})
  solves it. Hermite–Genocchi over the simplex of volume 1/(n−1)! gives p_0(z) = (iz)^{n−1}φ(z)/(n−1)!. ✓
  - n = 2: φ(u) = (e^{iuλ_2} − e^{iuλ_1})/(iu(λ_2−λ_1)). Its zeros at |u| = 2πk/|λ_2 − λ_1| ≥ π are consistent with (ii).
- **(ii)** |φ(u)| ≤ e^{|u|}, φ(0) = 1; Jensen in D(0, eR) gives N_φ(D(0,R)) ≤ eR. ✓
- **(iii)** Every step was checked:
  - Lukacs independence of t = E/T and T gives E|Z|^k = E|S|^k/E T^k with E T^k ≥ n^k.
  - Then Eψ(|u||Z|) ≤ Eψ(v|S|), and the convexity split into Re and Im.
  - MGF: −x − log(1−x) ≤ x² for |x| ≤ 1/2, used with |τ| ≤ 1/4 and |b_k| ≤ 2.
  - E G⁴ = 6Σb_k⁴ + 3(Σb_k²)² ≤ 24n + 3n², from the central moments 1, 2, 9 of Exp(1).
  - ψ(x) ≤ (x²/2)e^x, then Cauchy–Schwarz with E e^{2θ|G|} ≤ 2e^{4nθ²} (needs 2θ ≤ 1/4, i.e. θ ≤ 1/8).
  - For |u| = c√n: θ = 2c/√n ≤ 0.0725 when n ≥ 64, c = 0.29.
  - Recomputed B(0.29) = 2√2c²(3 + 24/n)^{1/2}e^{8c²}: n = 64: 0.856389; n = 65: 0.855657; n = 100: 0.839087;
    n = 10^6: 0.807415. B is decreasing in n and increasing in c, so "≤ 0.857 for n ≥ 64" is correct.
- **Bessel formula and first-zero stress test.** For the two-point confluent spectrum, Kummer's second formula gives
  ₁F₁(a; 2a; 2iu) = Γ(a + ½)e^{iu}(u/2)^{½−a}J_{a−½}(u). `stress_tests.py first` computes the first zero of φ (Taylor
  series, argument principle, bisection):

| n | n/40 | 0.29√n | two-point {±1} confluent | unit circle | random in disc | real equispaced |
|---|---|---|---|---|---|---|
| 64 | 1.60 | 2.32 | 37.688 = j_{31.5,1} | 93.67 | 67.56 | none ≤ 1.6n (exact first zero π(n−1)) |
| 120 | 3.00 | 3.18 | 67.009 = j_{59.5,1} | 176.07 | 114.48 | none ≤ 1.6n |
| 200 | 5.00 | 4.10 | 108.322 = j_{99.5,1} | 293.79 | 194.03 | none ≤ 1.6n at adaptive precision (exact first zero π·199 = 625.17); the 80-digit run gave 307.54, a precision artifact of my test code |

  The first three n = 200 values are reliable. The two-point value matches the Bessel zero. For the unit circle the Taylor
  terms are O(1). The random-disc values were reproduced exactly at adaptive precision (`disc` mode: 67.557, 114.483,
  194.031). The equispaced value at n = 200 is not reliable. Its Taylor terms reach ~e^{R} ≈ 10^{139} at R = 1.6n, while |φ| is
  ~10^{−41} near the real axis, which needs more than 80 digits. For equispaced nodes the closed form
  φ(u) = e^{iuλ_1}((e^{iuh} − 1)/(iuh))^{n−1} gives the first zero at π(n−1). `stress_tests.py` now sets the precision to
  0.4343(R_max + n) + 60 digits, and its `equisp` mode cross-checks the closed form.

  At 80 digits a count can fail only where the largest Taylor term (≤ e^{R}) exceeds min|φ| on the circle by about
  10^{75}. For these spectra that means R ≳ 140; for the equispaced spectrum, min|φ| is attained near the real axis,
  where |φ| = |sin(u/(n−1))/(u/(n−1))|^{n−1}. So every count
  at the radii that matter (n/40 ≤ 5, 0.29√n ≤ 4.1) is reliable. **In all tested cases (n = 64, 120, 200; four spectra)
  the first zero after an (n−1)-fold zero lies far beyond the proved radii n/40 and 0.29√n,** consistent with the
  conjectured ≈ n/2 (A6″).

### A6s (n/40) — VALID WITH FIXES
- **Step 1.** Re-derived: 1/(1+τ−η) = 1 − (τ−η) + (τ−η)²/(1+τ−η). On |τ| = 2c, |∫η dμ + ∫(τ−η)²/(1+τ−η)dμ| ≤ c + 9c²/(1−3c),
  which is < 2c iff c < 1/12. Rouché gives a unique τ* with |τ*| < 2c. Σ1/r_k = ∫dμ/(1+τ*−η) = 1. ✓
- **Step 2.** For a rational function with n ≥ 2 poles, the Bromwich integral to the right of all poles equals the sum of
  residues, i.e. the divided difference; closing the contour to the left is legitimate. The expansion of L(y) with
  remainder |R(x)| ≤ |x|³/(3(1−|x|)) is correct. So are v_lo = 1 − (6c + 9c²)/(1−3c)² (from Re (1+ε)^{−2} ≥ 1 − |2ε + ε²|/|1+ε|²)
  and v_hi = (1−3c)^{−2}. ✓
- **Step 3.** Each of the six bounds was re-derived:
  - (a) x_0 = 12c/(1−3c) = 0.3243. n²β = 0.62329, and v_lo/(4n²β) = 0.3281 ≥ 12c = 0.3, so β|y|³ ≤ y²Re V/4. ∫β|y|³e^{−y²Re V/4} = 16β/(Re V)².
  - (b) |r_k + iy|² ≥ |r_k|² + y²/2 once |y| ≥ 4|Im r_k|. Then log(1+x) ≥ x/2 on [0,1], and the 2^{−(n−2)/2} tail with
    ∫(1 + y²/A²)^{−1} = πA.
  - (c) |J_0| = |2πV|^{−1/2} ≥ (n/(2πv_hi))^{1/2}, together with the Gaussian tail of J_0.
- **Recomputed margin for c = 1/40.** At n = 120: main 4.04243, E_1 2.37152, E_2 0.01564, E_3 + E_4 1.52498, margin
  **0.130293**.

| n | 116 | 117 | 120 | 140 | 200 | 1000 |
|---|---|---|---|---|---|---|
| margin | −0.000687 | 0.032423 | 0.130293 | 0.732 | 2.147 | 9.298 |

  For c = 1/50, the margin is 0.0048 at n = 137 and 0.1035 at n = 140. For c = 1/100 it is 0.0088 at n = 371. So the
  thresholds n ≥ 120 (n/40), n ≥ 140 (n/50) and n ≥ 371 (n/100) hold. The first could be lowered to 117.
- **Gap (minor; F2).** The proof says "positive for all n ≥ 117", but `saddle_constants.py` only evaluates sampled n. The
  missing sentence: main term ∝ √n increases; E_1 does not depend on n; E_2, E_3 decrease; E_4 = 2^{−(n−2)/2}(1+3c)n/√2
  decreases for n ≥ 3. So the margin is increasing and a single evaluation at n_0 certifies all n ≥ n_0. I checked this
  monotonicity, so with the sentence added the proof is complete.

### A6u (ℓ¹-Hayman) — VALID
- **Reduction.** Rows of the unistochastic matrix (|U_jk|²) are uniform on the simplex, so Z_j has the law of Z in
  A6′(iii). Jensen's convexity inequality with weights |w_j|/‖w‖_1 gives Eψ(|Y|) ≤ Eψ(‖w‖_1|Z_1|) ≤ B(c). ✓
- **(a).** |x_j − x̄| ≤ 2ρ, and ‖w‖_1 = 2(n−1)|u|/n for x = (a,…,a,a+u). ✓
- **(b).** E e^{θ′|Z|} ≤ 1 + θ′(E|Z|²)^{1/2} + B(c), with E|Z|² = Σ|λ′_k|²/(n(n+1)) ≤ 1/(n+1), so θ′(E|Z|²)^{1/2} ≤ c.
  Recomputed log((1 + 0.2 + B(0.2))/(1 − B(0.2))) = **0.733439** ≤ 0.74, with B(0.2) = 0.286231 at n = 64 (decreasing
  in n). ✓
- **Disc corollary.** Radius 0.145/√n is weaker than Hayman's constant branch for n ≥ 64, as the constructor states.

### A7 (tight cluster) — VALID
- **Reduction.** If G ≢ 0, the (n−1)×n matrix of (confluent) rows of a has rank n−1, otherwise the n×n determinant would
  vanish identically in w. So the p vanishing on a form a one-dimensional space spanned by the cofactor expansion, which
  equals const·∏(w − a_j)·G(w). The confluent normalisation was checked as in A5. ✓
- **Bounds.** G(ā+u) = e^{iā trΛ}E exp(iY_a + iu d_n) uses Σd_j = trΛ. W_a = diag(a − ā, 0) is trace-free with
  ‖W_a‖²_HS = (n−1)s_a². Hence E|Y_a|² ≤ ns_a²/(n+1) ≤ s_a² and L ≤ 2√n·s_a, and A6's tail bound applies with s = s_a. ✓
- **Recomputed.** log(B_2/β) = 0.275919 (s = 0.1) and 0.120983 (s = 0.05). For discs with |z_0 − ā| ≤ r,
  N ≤ (n−1) + 2er + 0.28; for r ≥ 0.26 this is ≤ (n−1) + r/δ with δ = 1/(2e + 0.28/0.26) = 0.153528, and A6 covers
  r < 0.26. ✓

### Sources verified against the original texts
- **Hayman**, *Differential inequalities and local valency*, Pacific J. Math. 44 (1973) 117–137. Theorem 7 (p. 123): "If
  y(z) is the exponential polynomial (1.3) then y(z) has at most n − 1 zeros in |z − z_0| < Δ^{−1} max{0.025, 0.15n^{−1/2}}",
  where (1.3) is y = Σ p_ν(z)e^{ω_νz} with Σ(deg p_ν + 1) = n and Δ = max|ω_ν|. The NOTE.md §3 quote is CORRECT; note
  that it covers quasi-polynomials. Proof: n > 36 from Theorem 6, n ≤ 36 from Kim's Theorem C / Theorem E.
- **Tijdeman**, Indag. Math. 33 (1971) 1–7. Verified only as quoted by Hayman (p. 118) and by Waldschmidt's 2003 lecture
  slides: N_R ≤ 3(n−1) + 4RΔ, and [Tijdeman, Thm 2] = Hayman's Theorem A, N_R ≤ n − 1 if RΔ ≤ min{n^{−2}, 24^{−2}}.
  Turán's ICM 1970 lecture, as quoted by Waldschmidt, states Tijdeman's bound as 6n + 4RM, with M the maximal distance
  between the characteristic roots (a weaker, translation-invariant variant). The original paper was not accessible (publisher site paywalled); the
  NOTE quote agrees with Hayman's.
- **Meckes–Meckes** (A6): see above.
- **Khovanskii–Yakovenko** (A3): see above. KY §3.3 also quotes Voorhoeve (Math. Z. 151 (1976) 277–294) in their (3.4):
  in a disc, N ≤ 2(d−1) + (1/π)·diam Λ·diam U.
- **Nazarov**, Algebra i Analiz 5:4 (1993) (St. Petersburg Math. J. 5 (1994)), archived AMS-TeX draft in /tmp: Lemma 4.2
  (lines 4632–4683), the interval Turán lemma (4590–4598), Turán's lemma (1.2) (628–702), Langer's Lemma 1.3 (888–893,
  proof 1046–1093).
- **Rahman–Stankiewicz**, *Differential inequalities and local valency*, Pacific J. Math. 54 (1974) 165–181 (scan in /tmp).
  Lemma A′ improves Hayman's Lemma A. This gives Theorem A′ (Hayman's Theorem 3 with a better radius) and Theorems 4′, 6′.
  For example, Theorem 4′ has radius CR/(e√10(p+1)^{1/2}). Hayman's Theorem 4 has CR/(12.2(p+1)^{1/2}) there, and his
  Theorem 3 has n^{1/2}/(e√20) < n^{1/2}/12.2 (both checked in Hayman's scan, pp. 121–122). So the gain is a factor √2.
  No restatement of Theorem 7 was found. Since Hayman derives Theorem 7 (n > 36) from Theorem 6, this suggests (not
  verified) a gain of about √2 in Theorem 7's constant branch, far below 0.26.

## Literature

### L1. Searches performed (2026-12-07)
1. **OpenAlex citing lists** (`filter=cites:`), read in full:
   - Hayman 1973 (W2050912742): 87 citing works;
   - Tijdeman 1971 (W2027109253): 68;
   - Khovanskii–Yakovenko 1996 (W2032587018): 35;
   - Voorhoeve 1976 (W1983442720): 27;
   - Voorhoeve–van der Poorten–Tijdeman 1975 (W2084583661): 17;
   - Wielonsky 2001 (W1989298941): 26;
   - Nazarov 1992/1996 J. Math. Sci. (W1992191271): 1.
   Nazarov 1993 (St. Petersburg Math. J.) is not indexed by OpenAlex or by a second bibliographic index I tried; its
   descendants were reached through Friedland–Yomdin 2013 and the 2026 preprint below.
2. **zbMATH Open API** keyword searches: Frank 1972 and Knab 1976/1978/1980/1984 (local value distribution of solutions
   of linear ODEs), Singh–Goel, Stolarsky 1982, Kozhevnikov. The API returned review texts only for some records (e.g.
   Singh–Goel), none for Frank 1972, Knab 1980 or Stolarsky 1982, and the web interface refused automated access. The
   Kozhevnikov searches gave no relevant hit.
3. **arXiv API**, all 2026-dated or older:
   - "multiplicity-induced-dominancy" (11 hits);
   - "maximal multiplicity" AND quasipolynomial;
   - Harish-Chandra / Itzykson–Zuber AND zeros / zero-free / "exponential polynomial";
   - "exponential polynomial(s)" / "exponential sums" / quasipolynomial AND zeros AND disc / disk;
   - Voorhoeve; disconjugacy AND complex AND constant.
4. **General web searches**:
   - Nazarov's problem on l + n − 1 zeros in discs of radius δl;
   - improvements of Hayman's disconjugacy constant for exponential polynomials;
   - HCIZ / det[e^{a_ib_j}] non-vanishing for complex nodes;
   - exponential Vandermonde unisolvence in a disc;
   - van der Poorten's "Some determinants that should be better known".
5. **Full texts read**:
   - Hayman 1973; Rahman–Stankiewicz 1974; Khovanskii–Yakovenko 1996; Meckes–Meckes 2013; Nazarov 1993 draft;
   - Friedland–Yomdin, Studia Math. 218 (2013) (quotes Nazarov's Lemma 4.2);
   - M. Laurent, *Interpolation determinants of exponential polynomials*, Publ. Math. Debrecen 56 (2000) 457–473;
   - C. McSwiggen, *The Harish-Chandra integral: an introduction with examples*, Enseign. Math. 67 (2021), arXiv:1806.11155;
   - O. Friedland, an unrefereed 2026 preprint, arXiv:2606.24823 (disc zero counting with unspecified absolute constants);
   - Voorhoeve's 1979 preprint *Angular variation and the zeros of certain functions* (CWI report);
   - abstracts of the MID papers arXiv:2002.06128, 2107.11348, 2208.06459, 2209.06757.
6. **Not accessible**: Tijdeman 1971 and Voorhoeve–van der Poorten–Tijdeman 1975 (publisher paywall); Voorhoeve 1976 and
   his 1977 thesis; Singh–Goel 1992 (journal site 403; only its zbMATH record seen); Frank 1972 and Knab 1980 (no review
   text obtainable).

### L2. Hayman's Theorem 7 and Tijdeman, as quoted
Both are quoted correctly in NOTE.md §3 (see "Sources verified"). Later refinements of Hayman's constants:
- **Rahman–Stankiewicz 1974**: about a factor √2 in the radii of Hayman's Theorems 3, 4, 6; no explicit Theorem 7.
- **Goel's 1991 announcement and Singh–Goel 1992**: constant 0.424/e in the analogue of Hayman's Theorem 3. The text was
  not accessible, so the effect on Theorem 7 is unknown, but the size of the improvement in Theorem 3 makes a jump to
  0.26 implausible.
- **Knab 1984** (*Zur lokalen Werteverteilung von Exponentialpolynomen*, Results Math.): local valency radii in terms of
  the central index. Different type; no explicit constant comparable to 0.025 was located.
- **Kim 1969/70** (Hayman's Theorem C): Hayman himself uses it (through his Theorem E) for the branch n ≤ 36 of Theorem 7.
  It yields nothing beyond Theorem 7's constants.

No published or preprint improvement of Hayman's Theorem 7 to a constant ≥ 0.26 was found.

### L3. Known bounds for zeros of exponential sums in discs (for NOTE.md §3)
- **Tijdeman 1971**: 3(n−1) + 4RΔ.
- **Voorhoeve 1976**: N ≤ 2(n−1) + (1/π)·diam Λ·diam U for convex U. For |λ_k| ≤ 1 and a disc of radius r this is
  2(n−1) + (4/π)r.
- **Nazarov 1993, Lemma 4.2**: N ≤ 4(n−1) + 7λr.
- **Khovanskii–Yakovenko 1996, Theorem 2**: N ≤ (n−1) + (1/π)ℒ_U(Λ) = (n−1) + (2r/π)ℒ_ℂ(Λ), with
  ℒ_ℂ < 2(√n + 1)·diam Λ.
- **KY 1996 §3.4** states as unclear whether the Chebyshev excess stays bounded as #Λ → ∞ for fixed U and Λ in a fixed
  compact. That is A9's (L_1) and the heart of Nazarov's Problem 1.
- The 2026 preprint above proves N ≤ C(n + σr) with unspecified C. Not better.

### L4. Novelty per claim
- **A1, A2: KNOWN.** Langer's lemma (R. E. Langer 1931) as Lemma 1.3 of Nazarov 1993; collinear spectra also in Voorhoeve
  1976 (his 1979 preprint, Remark 1, refers to [Voorhoeve 1976] for the straight-segment case) and in KY Theorem 2 with
  ℒ_ℂ = diam Λ.
- **A3: KNOWN.** Exactly KY 1996, Theorem 2 with Corollary 2 and the Corollary of Lemma 4.
- **A4: method KNOWN.** Nazarov 1993, proof of Lemma 4.2. The explicit "(1+ε)(n−1) + C(ε)r for every ε > 0" was not found
  stated anywhere, so it is NEW AS FAR AS WE CAN TELL as a statement, but it is a routine re-optimisation. At ε = 1 it is
  dominated by Voorhoeve 1976.
- **A5.** The identity is KNOWN: HCIZ (Harish-Chandra 1957; Itzykson–Zuber 1980), stated for complex arguments in
  McSwiggen eq. (1.2). Laurent 2000 uses the equivalent Schur-function expansion of det[e^{X_iY_j}] for upper bounds, and
  for non-vanishing only for REAL nodes (a form of Pólya's theorem). The use of the Haar-integral representation as a
  zero-set criterion for exponential sums with complex nodes was not found: NEW AS FAR AS WE CAN TELL (as a
  formulation; mathematically immediate).
- **A6: NEW AS FAR AS WE CAN TELL.** A concentration-of-measure proof of a Hayman-type theorem with constant 0.26. That
  is a factor > 10 over Hayman's 0.025. If the refinements of Rahman–Stankiewicz (factor √2) or Singh–Goel (0.424/e
  against Hayman's 1/(e√20) ≈ 0.224/e in Theorem 3, factor ≈ 1.9) transferred to Theorem 7, which I have not verified,
  the gain would still be a factor ≥ 5.
- **A6′.** (i) is KNOWN:
  - p_0 is the divided difference, so φ is the Fourier–Laplace transform of the B-spline with knots λ_k, equivalently a
    Dirichlet average of exponentials (Hermite–Genocchi; cf. Carlson, J. Approx. Theory 67 (1991));
  - the confluent two-point case with a root of maximal multiplicity, factorised through Kummer's ₁F₁, is used in the
    multiplicity-induced-dominancy literature: G. Mazanti, I. Boussaada, S.-I. Niculescu, J. Differential Equations
    (2021), doi:10.1016/j.jde.2021.03.003, arXiv:2002.06128, and sequels. There it is applied to real-part dominance,
    not to distances.

  (ii) and (iii) are NEW AS FAR AS WE CAN TELL; (ii) is a two-line Jensen argument.
- **A6s: NEW AS FAR AS WE CAN TELL.** No linear-in-n repulsion radius for general complex spectra was found. The MID
  papers treat one or two delays and real parts.
- **A6u, A7: NEW AS FAR AS WE CAN TELL.**

### L5. Is Nazarov's Problem 1 still open?
As far as we can tell, yes. No paper or preprint claiming (P), or a counterexample, was found in the citing lists of
Hayman, Tijdeman, Voorhoeve, VPT 1975 and KY 1996, in the arXiv and web searches above, or in the 2026 Turán–Nazarov
literature (Friedland's 2026 preprint proves only O(n + σr) for discs). KY 1996 §3.4 explicitly leaves open the
boundedness of the Chebyshev excess, which (P) at l ≍ 1 would imply. The literature search covered n-independent
improvements; a solution published under a different name (for example as a "Bernstein index" or "valency" statement) cannot be
excluded, but the citing lists of the natural sources show none.

## Required fixes (fully specified)

**F1 (A3; required).** In `constructor_A.md` §A3, replace item (V4), including the bold "Audit item", by:

"(V4) [Khovanskii–Yakovenko, J. Dynam. Control Systems 2 (1996) 103–123, Theorem 1 and Corollary 2; checked against the
source] If Γ is the boundary of a bounded convex domain and f is meromorphic in an open neighbourhood of Γ, then
V_Γ(f) ≤ V_Γ(f′) + 1, where V_Γ is extended by continuity to functions with zeros on Γ."

Also make these changes:
- Change the tags of A3 (section header and summary table) to "[proved; cited lemma checked; known: Khovanskii–Yakovenko
  1996, Theorem 2]".
- Add after the proof: "This is KY 1996, Theorem 2 (s ≤ (1/π)ℒ_U(Λ), ℒ_U = 2rℒ_ℂ for a disc of radius r); KY also prove
  ℒ_ℂ(Λ) < 2(√n + 1)·diam Λ ≤ 4√n + 4, sharper than 6√n + 8."
- Remove "Audit item" from the audit checklist line for A3.

**F2 (A6s; required).** After the sentence "code_A/saddle_constants.py evaluates these bounds: …", insert:

"Monotonicity. Write the margin as m(n) = (n/(2πv_hi))^{1/2} − E_1 − E_2(n) − E_3(n) − E_4(n), where
- E_1 = 8n²β/(πv_lo²) (independent of n, since n²β is),
- E_2(n) = e^{−(12c)²nv_lo/2}/(12πcv_lo),
- E_3(n) = (8(1+3c)²/(24πc))e^{−(12c)²n/(8(1+3c)²)},
- E_4(n) = 2^{−(n−2)/2}(1+3c)n/√2.
The first term increases with n; E_1 is constant; E_2 and E_3 decrease; E_4 decreases for n ≥ 3 since
E_4(n+1)/E_4(n) = (n+1)/(√2·n) < 1. Hence m is increasing for n ≥ 3. For c = 1/40, m(117) = 0.032 > 0, so the
conclusion holds for all n ≥ 117. Similarly m(137) = 0.0048 > 0 for c = 1/50 and m(371) = 0.0088 > 0 for c = 1/100."

Optionally replace "n ≥ 120" by "n ≥ 117".

**F3 (A4; wording).** In the description of the draft's proof:
- Write "the maximum of |B_ξ| on D_r is ≤ 2rR/(R²+r²)".
- Add "(the draft prints {log(2rR/(R²+r²))}^{−1}, a sign typo; the correct factor, used here, is {log((R²+r²)/(2rR))}^{−1})".
- Add after the K = 25 example: "For comparison, Voorhoeve (Math. Z. 151 (1976); quoted in KY 1996, (3.4)) gives
  N ≤ 2(n−1) + (1/π)·diam Λ·diam D ≤ 2(n−1) + (4/π)r, better than the ε = 1 instance; A4 matters only for ε < 1."

**F4 (A6; completeness of the comparison with Hayman).** After Corollary (a), add:

"The same holds for quasi-polynomials q(z) = Σ_ν P_ν(z)e^{iω_νz} with Σ_ν(deg P_ν + 1) = n and |ω_ν| ≤ 1 (Hayman's
setting). z^je^{iωz} = lim_{h↓0} (j!/i^j)·[ω_0, …, ω_j](e^{i·z}), with distinct nodes ω_k = (1 − kh)ω (or ω_k = kh if
ω = 0) in the closed unit disc, locally uniformly in z. So q is a locally uniform limit of exponential sums with n
distinct frequencies in the closed unit disc. If q ≢ 0 had n zeros in an open disc of radius 0.26, Hurwitz's theorem
would give an approximant with n zeros in a slightly smaller concentric disc, contradicting A6."

**F5 (A5; wording).** Replace "both sides are entire … so the identity holds for complex a, b" by:

"the right side is holomorphic on the connected open set {Δ(a)Δ(b) ≠ 0} ⊂ ℂ^{2n} and coincides with the entire left
side on its real points (a totally real submanifold of full dimension), hence on the whole set; so it extends to an
entire function. (Harish-Chandra's formula is in fact stated on the complexified Cartan subalgebra; see C. McSwiggen,
Enseign. Math. 67 (2021), arXiv:1806.11155, eq. (1.2).)"

**F6 (A6′; attribution).** After "Kummer's formula for ₁F₁(a;2a;2iu)", add:

"The identity (i) is the Hermite–Genocchi formula: φ is the Fourier–Laplace transform of the B-spline with knots λ_k
(a Dirichlet average of exponentials). The confluent two-point case, a quasi-polynomial with a root of maximal
multiplicity factorised through Kummer's ₁F₁, is used in the time-delay literature on multiplicity-induced dominancy
(Mazanti–Boussaada–Niculescu, J. Differential Equations 2021, arXiv:2002.06128)."

**F7 (status lines).** In the summary table, entry A6, replace "(Hayman's Theorem 7 has 0.025; later literature not
checked systematically)" by "(Hayman's Theorem 7 has 0.025; no later improvement to ≥ 0.26 found, see audit_hostile.md
§L2)".

**F8 (NOTE.md §3; recommendation to the note-writer, not a constructor fix).** Add the known disc bounds of §L3 (Voorhoeve
1976; Nazarov 1993 Lemma 4.2; KY 1996 Theorem 2) and the Rahman–Stankiewicz 1974 refinements of Hayman's Theorems 3, 4, 6.

**F9 (A8(ii); optional wording).** In the summary table entry A8, replace "(ii) after an (n−1)-fold zero the next zero is
at distance ≈ 0.6n–1.4n (all tested spectra), exactly j_{(n−1)/2,1} ≈ n/2 for the two-point spectrum {±1}" by:

"(ii) after an (n−1)-fold zero the next zero is at distance ≥ j_{(n−1)/2,1} ≈ n/2 in all tested spectra, with equality
for the two-point spectrum {±1}. The distance depends strongly on the spectrum: ≈ 4n/e ≈ 1.47n for the n-th roots of
unity, exactly π(n−1) for equispaced real nodes."

No fix is required for A1, A2, A6u or A7.

## Reproducibility
- `code_audit/recheck_constants.py` (mpmath, 30 digits) recomputes all constants quoted above for A4, A6, A6′, A6u, A6s
  (margin as a function of n for c = 1/40, 1/50, 1/100) and A7. It integrates T(t) exactly piecewise between its
  breakpoints.
- `code_audit/stress_tests.py` has five modes (`python3 stress_tests.py <mode>`, fixed seed 2026):
  - `hciz`: Monte Carlo against the exact HCIZ determinant formula;
  - `a6`: Nelder–Mead minimisation of |E e^{iY}| at s = 0.26, n ≤ 5;
  - `first`: first zero of φ for n = 64, 120, 200, computed from the Taylor coefficients (iu)^m h_m(λ)(n−1)!/(m+n−1)!
    by the argument principle and bisection. The logged run used 80 digits; the code now sets 0.4343(R_max + n) + 60
    digits (see the A6′ table).
  - `equisp`: the equispaced real spectrum at n = 120, 200 at adaptive precision, against the closed-form first zero
    π(n−1);
  - `disc`: the random-disc spectra of a fresh `first` run (same draws, same order) at adaptive precision.
  Logs are in /tmp (not persisted). Each mode runs in minutes, except `first` (about 20 minutes, mostly n = 200) and
  `disc` (about 10 minutes).
