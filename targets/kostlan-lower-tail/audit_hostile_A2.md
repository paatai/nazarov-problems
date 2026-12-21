# Hostile audit A2 — kostlan-lower-tail, Proposition 6.1 (odd n) of blind reconstruction A

Curated by Paata Ivanisvili.

Audited version: `blind_reconstruction_A.md`, md5 `8b09da1893cdd7c2842317c8f884dadb`, 497 lines; §6.2 (Proposition 6.1) and the
parts it uses (§0 charts, §1 [GCI] and [CM], §5.0, Lemma 5.6(iii), §6.1(ii)). Protocol: `targets/ROLES.md` (hostile auditor).
I did not open `blind_reconstruction_B.md` or `blind_statements_B.md`. Scratch code: `code_audit_A2/` (each script run with
`OMP_NUM_THREADS=1 nice -n 10`, one process at a time).

Timestamps (from `TZ=America/Los_Angeles date`): started Mon Dec 21 02:39 AM PST 2026; saves 02:44 and 02:52 AM PST; completed
02:58 AM PST.

**Status of this file: COMPLETE.**

## Verdict

**Proposition 6.1: VALID WITH FIXES.** The proof is correct. Every step and every lemma it uses checks line by line, and there is
no logical gap. The fixes are two wrong numerical constants in step (2) and one wrong cross-reference. None of them affects a
conclusion: step (3) only needs h > 1 off the band and ∂_φh > √n in the band, and the exact values are h ≥ 0.197T and
∂_φh ≥ 0.773T√n, with T = 16.

- **F1 (step (2)).** Φ̄(1/(4√2)) = 0.4298419…, so "≤ 0.4298" is false (rounded down). Write ≤ 0.4299, or < 0.43.
- **F2 (step (2)).** "P{χ²_{n+1} < n/2} ≤ e^{−0.0966(n+1)}" is false for every n ≥ 239387 (exact computation; at n = 10⁶ the true
  log-probability exceeds −0.0966(n+1) by 19.4).
  - Chernoff gives P{χ²_k ≤ ak} ≤ (ae^{1−a})^{k/2}. With k = n+1 and a = n/(2(n+1)) < 1/2, this is
    ≤ e^{−1/4}·e^{−k(ln 2 − 1/2)/2}, and (ln 2 − 1/2)/2 = 0.0965736 < 0.0966.
  - This exponent is sharp: the true probability is e^{−0.0965736k + O(log k)}.
  - Fix: write e^{−0.0965(n+1)}. With F1 and F2, the chain gives 1 − 2(0.4299 + e^{−0.0965·72}) = 0.1383 ≥ 0.13 at n = 71, and
    ≥ 0.13 for all n ≥ 55, so "h ≥ 0.13T for n ≥ 71" stands.
- **F3 (cross-reference).** §1 [GCI] says "Used only for odd n (§6.3)". There is no §6.3; the odd case is §6.2.

Optional improvements (no fix needed):
- **O1 (closed form; step (2) for every odd n ≥ 1).** For every m, h(x)/T = W_n(φ)/W_n(π/2), with W_n(φ) = ∫_0^φ cos^n t dt and
  x·e = sin φ (§2, step (2c)). Two lines then give h ≥ 0.193T at latitudes ≥ 1/(4√n) and ∂_φh ≥ 0.77T√n in the band, for every
  odd n ≥ 1. This removes n ≥ 71, Wendel and Chernoff, and with them F1 and F2.
- **O2 (norm).** ‖h‖²_H = Tc_n∫|h| by the reproducing property. So step (1) is just |h| ≤ T, and the bound
  T²/E_unif|y_{m+1}|^n is sharp to leading order.
- **O3 (margins).** T = 16 is generous. Given O1, any T > 5.2 works in step (3).

Literature: for m = 1 the even-degree persistence probability is known with the exact constant (Dembo–Mukherjee 2015,
Remark 1.9). This confirms the reconstruction's §2 attribution and answers the question my first audit left open about
Proposition B for m = 1. I found no odd-degree ("exactly one real root") statement for elliptic polynomials; the analogue for
Kac polynomials is classical (Dembo–Poonen–Shao–Zeitouni 2002). Details in §4.

## 1. Claim under audit

Proposition 6.1: for every m ≥ 1 there are C″ and n_* such that for all odd n ≥ n_*, P{N(f_n) ≤ 2} ≥ exp(−C″n^{m/2}). On the event
constructed, N(f_n) = 1 if m ≥ 2 and N(f_n) = 2 if m = 1. Hence the speed n^{m/2} of Theorem A (K1) is optimal along all n.

The proof shifts by h = Tc_n∫σ(y)(y·x)^n dy, with σ = sgn(y·e), c_n = (∫|y·e|^n dy)^{−1} and T = 16. Its five steps:
1. a norm bound for h;
2. the shape of h;
3. the event ‖f_n − h‖_n ≤ 1 forces Z(f_n) ≅ S^{m−1};
4. a small-ball bound via Royen's Gaussian correlation inequality (GCI) over caps and the Bargmann–Fock limit;
5. Cameron–Martin for a symmetric set.

## 2. Step-by-step audit

### Step (1), the norm bound: VALID
- h is a Bochner integral of the continuous map y ↦ K_n(y,·) into the finite-dimensional space P_n|_{S^m}. So h lies in the
  Cameron–Martin space H, and ‖h‖²_H = T²c_n²∫∫σ(y)σ(z)K_n(y,z) by the reproducing property and bilinearity.
- |∫∫σσK_n| ≤ ∫∫|y·z|^n = vol(S^m)∫|y·e|^n dy (rotation invariance in y for fixed z) = vol(S^m)/c_n. So
  ‖h‖²_H ≤ T²c_n vol(S^m) = T²/E_unif|y_{m+1}|^n ✓.
- E_unif|y_{m+1}|^n = Γ((n+1)/2)Γ((m+1)/2)/(√πΓ((n+m+1)/2)) ✓. This follows from the polar factorization
  M_n = E|g|^n·E_unif|y_{m+1}|^n, with M_n = E|N(0,1)|^n = 2^{n/2}Γ((n+1)/2)/√π and E|g|^n = 2^{n/2}Γ((n+m+1)/2)/Γ((m+1)/2).
  The Gamma ratio is ≥ c_m n^{−m/2} ✓.
- **Independent identity (O2).** ⟨h, h⟩_H = Tc_n∫σ(y)⟨K_n(y,·), h⟩dy = Tc_n∫σh = Tc_n∫|h|, because h has the sign of the
  latitude (step (2)). Hence ‖h‖²_H = T²·(E_unif|h|/T)/E_unif|y_{m+1}|^n.
  - The ratio to the proof's bound is E_unif|h|/T → 1.
  - Computed values (`check_norm.py` (2)): 0.998, 0.997 and 0.997 at n = 10⁵ for m = 1, 2, 3. The bound divided by n^{m/2} tends
    to √π/(Γ((m+1)/2)2^{m/2}).
  - So ‖h‖²_H ≍ T²n^{m/2}: the odd shift costs the same order as the even shift h ≡ T.
- Coefficient check (`check_norm.py` (1), m = 1, 2, n ≤ 15): the coefficients a_α = ⟨h, b_α⟩_H = Tc_n∫σb_α were computed by
  quadrature. Σa_α² equals Tc_n∫|h| to 10 digits.

### Step (2), the shape: VALID, with F1 and F2
**(2a)** h is zonal and odd ✓. It vanishes on the equator ✓: the reflection ρ in e^⊥ fixes x ⊥ e and satisfies σ∘ρ = −σ, so the
substitution y ↦ ρy gives h(x) = −h(x).

**(2b) Gaussian coordinates ✓.** Take x = cosφ u + sinφ e with φ ∈ (0, π/2] and x′ = −sinφ u + cosφ e. Then x′ is the unit tangent
of the meridian, x′ ⊥ x, and e = sinφ x + cosφ x′. With g standard in R^{m+1} and g = |g|y:
- for odd n, h(x)/T = E[sgn(g·e)(g·x)^n]/E|g·x|^n = 1 − 2E[|X|^n·1{sgn(sinφX + cosφY) ≠ sgn X}]/E|X|^n, where X = g·x and
  Y = g·x′ are iid N(0,1);
- under the tilted law dP̃ ∝ |X|^n dP, X² ~ χ²_{n+1}, independent of Y;
- P̃(sgn ≠ | X) = P(Y·sgnX < −|X|tanφ) = Φ̄(|X|tanφ).

So c_n∫_{D_x}|y·x|^n = Ẽ[Φ̄(|X|tanφ)], as written.

**(2c) Closed form (O1).** In polar coordinates (X, Y) = R(cosθ, sinθ), sgn(g·e) = sgn sin(θ+φ). For odd n:
- ∫_0^{2π}sgn(sin(θ+φ))cos^nθ dθ = 2∫_{−φ}^{π−φ}cos^nθ dθ = 4W_n(φ). The first equality uses θ ↦ θ+π. The second uses
  ∫_φ^{π−φ}cos^n = 0, by θ ↦ π−θ.
- ∫_0^{2π}|cosθ|^n dθ = 4W_n(π/2).
- Hence, **for every m ≥ 1**,
  h(x)/T = W_n(φ)/W_n(π/2) = sgn(φ)·I_{sin²φ}(1/2, (n+1)/2) = sgn(φ)·P{|t_{n+1}| ≤ √(n+1)·tan|φ|},
  and ∂_φh = T cos^nφ/W_n(π/2).
- The last expression is the reconstruction's 1 − 2Ẽ[Φ̄(|X|tanφ)] rewritten, since Z√(n+1)/|X| ~ t_{n+1}.
- Numerically (`check_shape.py` (c)): the W-ratio, the incomplete beta and a direct χ_{n+1} quadrature of
  1 − 2Ẽ[Φ̄(|X|tanφ)] agree to 38 digits. The coefficient expansion agrees with the closed form to 10⁻¹³ for m = 1 and m = 2
  (`check_norm.py` (1)). This confirms both the reconstruction's computation and the independence from m.

**(2d) Lower bound off the band ✓ (constants: F1, F2).**
- tanφ ≥ φ ≥ 1/(4√n). Splitting on {X² ≥ n/2} gives
  Ẽ[Φ̄(|X|tanφ)] ≤ Φ̄(√(n/2)/(4√n)) + P{χ²_{n+1} < n/2} = Φ̄(1/(4√2)) + P{χ²_{n+1} < n/2} ✓. Using Φ̄ ≤ 1/2 on the small event
  would halve the second term.
- Exact value (`check_shape.py` (d)): h/T at φ = 1/(4√n) is nonincreasing in n, with limit 2Φ(1/4) − 1 = 0.19741. Checked for
  all odd n ≤ 2001 and on a logarithmic grid up to 10⁷.
- Rigorous version for every odd n ≥ 1, via O1:
  - cos t ≤ e^{−t²/2} on [0, π/2] gives W_n(π/2) ≤ √(π/(2n));
  - cos t ≥ 1 − t²/2 and Bernoulli give cos^n t ≥ (1 − 1/(32n))^n ≥ 31/32 on [0, 1/(4√n)];
  - so h/T ≥ (1/(4√n))(31/32)/√(π/(2n)) = (31/128)√(2/π) ≥ 0.193 at latitudes ≥ 1/(4√n).

**(2e) Slope ✓.**
- d/dφ h(x(φ)) = Tc_n n∫σ(y)(y·x)^{n−1}(y·x′)dy, with x′ = dx/dφ ✓.
- Rotate by R with Rx = e: z = Ry, a = z·e = y·x, b = z·Rx′. Then y·e = a sinφ + b cosφ ✓.
- sgn(a sinφ + b cosφ)·b ≥ |b| − 2|a|tan|φ| ✓. If the sign differs from that of b ≠ 0, then |b|cosφ ≤ |a|sin|φ|. The argument
  is symmetric in the sign of φ.
- With a^{n−1} ≥ 0 and c_n∫|a|^n = 1: d/dφ h ≥ Tn[c_n∫|a|^{n−1}|b| − 2tan|φ|] ✓.
- c_n∫|a|^{n−1}|b| = M_{n−1}M_1/M_n (polar factorization) = Γ(n/2)/(√πΓ((n+1)/2)) ✓. At φ = 0 the bound is exact:
  nM_{n−1}M_1/M_n = 1/W_n(π/2) (`check_shape.py` (c)).
- Wendel's inequality Γ(x+1/2)/Γ(x) ≤ x^{1/2}, at x = n/2, gives ≥ (2/(πn))^{1/2} ✓ (checked for n ≤ 2000 and n = 10⁴…10⁷).
- In the band: n(2/(πn))^{1/2} = 0.79788√n ✓. 2n·tan(1/(4√n)) ≤ 0.5053√n for n ≥ 2 (the factor decreases to 1/2) ✓. So
  d/dφ h ≥ 0.29T√n ≥ 0.28T√n > 4√n ✓.
- Exact (O1): ∂_φh = T cos^nφ/W_n(π/2) ≥ (31/32)√(2/π)·T√n ≥ 0.77T√n in the band, for every odd n ≥ 1. The computed minimum,
  0.7733, tends to e^{−1/32}√(2/π).

### Step (3), the event and Z(f_n) ≅ S^{m−1}: VALID
- Every x ∉ {±e} is x(φ, u) = cosφ u + sinφ e for a unique (φ, u) ∈ (−π/2, π/2) × S^{m−1}. The poles have latitude ±π/2, so on E
  they are not zeros (f_n(e) > 0 > f_n(−e)).
- On E: |f_n − h| ≤ 1 and |∂_φ(f_n − h)| ≤ |∇_S(f_n − h)| ≤ √n, since x′ is a unit tangent vector ✓.
- For φ ≥ 1/(4√n): f_n ≥ h − 1 > 0 ✓.
- For φ ≤ −1/(4√n): f_n(x) = −f_n(−x) < 0 ✓, because f_n is odd for odd n and −x has latitude −φ.
- In the band: ∂_φf_n ≥ ∂_φh − √n > 0 ✓. Only ∂_φh > √n is needed; the proof has 4√n.
- So for each u, φ ↦ f_n(x(φ, u)) has exactly one zero φ_0(u), and it lies in the band ✓.
- φ_0 is continuous ✓: the implicit function theorem (∂_φf_n ≠ 0 at the zero) gives a local C¹ solution, which equals φ_0 by
  uniqueness.
- u ↦ x(φ_0(u), u) is a continuous bijection from the compact S^{m−1} onto the Hausdorff Z(f_n), hence a homeomorphism ✓.
  - N = 1 for m ≥ 2, since S^{m−1} is connected.
  - N = 2 for m = 1, an antipodal pair, i.e. exactly one real root of the univariate polynomial, counting the root at infinity.
  - Every zero is regular.
- Deterministic sanity test (`check_m1.py` (A), m = 1, n = 1…151): 6,570 perturbations g in P_n with ‖g‖_n ≤ 0.99, random and
  single-frequency. In every case h + g has exactly one zero in [0, π).

### Step (4), the small ball via GCI and the local limit: VALID
- **Caps (§6.1(ii)) ✓.**
  - A maximal ρ₁-separated set is a ρ₁-net, so the closed caps D̄_j cover S^m.
  - The balls B(x_j, ρ₁/2) are disjoint, so J ≤ vol(S^m)/V_m(ρ₁/2).
  - ρ₁ = arctan(1/√n) ≥ π/(4√n) (concavity of arctan on [0,1]), and V_m(b) ≥ (2/π)^{m−1}ω_m b^m for b ≤ π/2. So J ≤ C_m n^{m/2}.
- {‖v‖_n ≤ 1} = ∩_jB_j ✓, because the caps cover.
- **The sets B_j are symmetric, convex and closed ✓.** B_j is the intersection, over x ∈ D̄_j and unit w ∈ T_xS^m, of the closed
  symmetric slabs {ξ : |f_ξ(x)| ≤ 1} and {ξ : |∂_wf_ξ(x)| ≤ √n} in R^D.
- **GCI ✓.** Royen's GCI applies to the centred measure N(0, I_D), and is iterated J − 1 times (intersections stay in the class).
  GCI is genuinely needed here: Šidák's inequality would multiply over infinitely many slabs.
- P(B_j) = q_n for all j ✓: the law of f_n is O(m+1)-invariant, and the norm is rotation-equivariant.
- **Charts ✓.**
  - ψ = ψ_{x_j,e} maps B̄_1 onto D̄_j.
  - With w = u/√n, the map w ↦ (x+w)/(1+|w|²)^{1/2} has singular values (1+|w|²)^{−1} (radial) and (1+|w|²)^{−1/2} (the other
    m − 1 directions). So the singular values of √n dψ(u) lie in [(1+1/n)^{−1}, 1] ⊂ [0.8, 1] for |u| ≤ 1 and n ≥ 4.
  - Hence |∇_Sf(ψ(u))|/√n ≤ |∇Φ_n(u)|/0.8, and {‖Φ_n‖_{C¹(B̄_1)} < 0.8} lies inside the event of B_j ✓. This holds for the
    max-norm and the sum-norm alike.
- **Lemma 5.6(iii) ✓.**
  - Λ(a,b) = −|a−b|²/2 + O(|(a,b)|⁴): only even orders occur.
  - n^{1−k/2}∂^kΛ_4 = O(1/n) for every k, so K^♯_n → e^{−|u−v|²/2} in C^k(B̄_ρ²).
  - Uniform C^{2,2} bounds give E|∂^αΦ_n(u) − ∂^αΦ_n(u′)|^{2p} ≤ C|u−u′|^{2p} for |α| ≤ 1.
  - Kolmogorov–Chentsov then gives tightness of (Φ_n, ∇Φ_n) in C(B̄_ρ)^{1+m}, hence in C¹(B̄_ρ). Together with convergence of the
    finite-dimensional laws, Φ_n → F_BF in law ✓.
- **Portmanteau** applies to the open set U = {‖v‖_{C¹(B̄_1)} < 0.8} ✓.
- **q_BF > 0 ✓.** The topological support of a centred Gaussian measure on a separable Banach space is the closure of its
  Cameron–Martin space (Bogachev, Thm 3.6.1, as cited in §6.1(i)). That closure is a linear subspace, so it contains 0. F_BF has
  real-analytic paths.
- So liminf q_n ≥ q_BF, q_n ≥ q_BF/2 for n ≥ n_1, and P{‖f_n‖_n ≤ 1} ≥ (q_BF/2)^{C_m n^{m/2}} ✓.

### Step (5), Cameron–Martin for a symmetric set: VALID
- In coefficients, μ = N(0, I_D), H = R^D, and h corresponds to a vector a with |a| = ‖h‖_H.
- μ(B + a) = e^{−|a|²/2}∫_B e^{−⟨a,ξ⟩}dμ(ξ), by translating the density.
- For symmetric B, ∫_B e^{−⟨a,ξ⟩}dμ = ∫_B cosh⟨a,ξ⟩dμ ≥ μ(B) ✓. Here B = {‖v‖_n ≤ 1} is symmetric, and E = {f_n ∈ h + B}.
- Assembly ✓: P{N(f_n) ≤ 2} ≥ P(E) ≥ exp(−C_mT²n^{m/2}/2)(q_BF/2)^{C_m n^{m/2}} for odd n ≥ max(71, n_1). The event {N ≤ 2} is
  measurable by §5.0.
- The "Hence" sentence ✓: for odd n, 2 < (ν_BF − ε)vol(S^m)n^{m/2} once n is large; even n is §6.1.
- The parenthetical even-n variant ✓: h ≡ T, since c_n∫(y·x)^n dy = 1 for even n, with the same norm bound, and f_n ≥ T − 1 > 0 on
  E. This gives §6.1 without Pitt and Esary–Proschan–Walkup.

## 3. Parts of the file used by §6.2: VALID (one cross-reference, F3)
- **§0 charts:**
  - ψ_{x,e} is a diffeomorphism onto the open hemisphere H_x;
  - the angle between x and ψ(u) is arctan(|u|/√n), so ψ(B_R) = B(x, arctan(R/√n));
  - dψ(0) = n^{−1/2}·(isometry);
  - K^♯_n is correct (direct computation).
- **§1 [GCI]:** the statement is correct (Royen 2014; exposition Latała–Matlak 2017). Its pointer "§6.3" should read "§6.2" (F3).
- **§1 [CM]:** correct, including the sign convention and the cosh averaging.
- **§5.0:** correct. Only the measurability of N(f_n) is used.
- **Lemma 5.6(iii)** and **§6.1(ii):** as above.

## 4. Literature check
- **m = 1, even degree: known, with the exact constant.**
  - Source: Dembo–Mukherjee, Ann. Probab. 43(1) (2015); arXiv:1208.2382. I read the arXiv v4 source, `\label{rmk-binom}`, which
    is Remark 1.9 of the published version, eqs. (1.24)–(1.25).
  - The remark treats "Binomial random polynomials", E a_i² = C(n, i). This is Kostlan's ensemble for m = 1.
  - (1.24): lim n^{−1/2}log p_{[0,∞)}(n) = −πb̂_∞ (no zero on the half-line; all n).
  - (1.25): lim (2n)^{−1/2}log p_R(2n) = −2πb̂_∞.
  - Here b̂_∞ is the persistence exponent of the stationary Gaussian process with covariance e^{−τ²/8}. Their substitution
    x = tan(s/(2√n)) gives correlations cos((t−s)/(2√n))^n.
  - The arXiv abstract mentions only regularly varying variances; the binomial case is in the body.
  - So the reconstruction's §2 sentence ("Dembo–Mukherjee give P(no real roots) = exp(−Θ(√n)), cited by ANW as [16]") is correct.
  - It also settles the point my first audit left open (`audit_hostile_A.md`, §4, Proposition B for m = 1 "may be known"): it is
    known.
- **m = 1, odd degree.**
  - Dembo–Mukherjee only note p_R(2n+1) = 0. I found no statement of P(exactly one real root) for odd-degree elliptic polynomials.
  - For Kac polynomials (i.i.d. coefficients), the odd-degree analogue is classical: Dembo–Poonen–Shao–Zeitouni, J. Amer. Math.
    Soc. 15 (2002), arXiv:math/0006113. They prove P(exactly k real zeros) = n^{−b+o(1)} as n → ∞ through n ≡ k (mod 2), with the
    same b as for no real zeros.
  - Schehr–Majumdar (arXiv:0705.2648, physics) treat a regularly varying class (exactly k zeros in [0, 1]).
  - Proposition 6.1 (m = 1) together with Theorem A therefore gives P(exactly one real root) = e^{−Θ(√n)} for odd-degree elliptic
    polynomials, the natural analogue of DPSZ.
- **m ≥ 2.** With the searches of my first audit (§4 there: no bound on P(N(f_n) = 0) or on small counts for Kostlan with m ≥ 2),
  I found nothing for either parity.
- **Method.** A Cameron–Martin shift of the mean followed by a small-ball estimate is the usual way to prove such lower bounds.
  Multiplying the cap events by Royen's GCI replaces the association argument (Pitt), which fails for odd n because K_n changes
  sign.

## 5. Novelty assessment
- Proposition 6.1 is a short, correct complement to K2. It removes the parity restriction from the statement that the speed
  n^{m/2} is optimal.
- For m ≥ 2 it is new as far as I can tell. The only small-count lower bound I know for Kostlan with m ≥ 2 is the reconstruction's
  own §6.1, for even n.
- For m = 1 the odd-degree statement is not in the sources I checked, while the even-degree analogue is known exactly
  (Dembo–Mukherjee).
- Mathematically it is elementary given the tools (Cameron–Martin, GCI, the local limit of Lemma 5.6). It is a useful remark,
  not a major result.

## 6. Numerical checks (`code_audit_A2/`, evidence for the constants; no step of the proof relies on them)
- **`check_shape.py` → `check_shape.out`** (exact, 40-digit arithmetic; 5 s):
  - (a) Φ̄(1/(4√2)) = 0.429841897599 (F1); max_{n≥2} 2√n·tan(1/(4√n)) = 0.505274; Wendel's bound holds.
  - (b) log P{χ²_{n+1} < n/2} against −c(n+1): with c = 0.0966 the bound first fails at n = 239387, with margin +19.4 at n = 10⁶
    and +255.9 at n = 10⁷ (F2). With c = 0.0965 it holds at every n tested up to 10⁷, and for all n by Chernoff.
  - (c) the W-ratio, the incomplete beta and the Gaussian-coordinates integral agree to 38 digits, and the Student-t form agrees
    to double precision.
  - (d) exact margins: min h/T at φ = 1/(4√n) is 0.197413; min band slope/(T√n) is 0.773336. Both are nonincreasing in n along the
    1016 values tested, and lie above the rigorous all-n bounds 0.193238 and 0.772951 of O1. The proof's bounds hold for n ≥ 71 and
    lie below the exact values.
- **`check_norm.py` → `check_norm.out`** (2 s):
  - coefficient-level verification of h and of ‖h‖²_H for m = 1, 2;
  - ‖h‖²_H/T² against the bound for m = 1, 2, 3 and n up to 10⁵.
- **`check_m1.py` → `check_m1.out`** (m = 1; 24 s):
  - (A) the deterministic test of step (3);
  - (B) Monte Carlo of P{N(f_n) = 2} for odd n, on a grid of 32(n+1) points per half-circle (a grid can miss close pairs of
    zeros, so these values are slight overestimates):

| n (odd) | samples | P{N = 2} | −log P/√n |
|---|---|---|---|
| 5 | 2·10⁵ | 4.17·10⁻¹ | 0.39 |
| 9 | 2·10⁵ | 2.03·10⁻¹ | 0.53 |
| 15 | 3·10⁵ | 8.41·10⁻² | 0.64 |
| 25 | 4·10⁵ | 2.40·10⁻² | 0.75 |
| 37 | 6·10⁵ | 7.09·10⁻³ | 0.81 |
| 51 | 8·10⁵ | 2.05·10⁻³ | 0.87 |

  These are consistent with speed √n. The slow rise of −log P/√n resembles the even-n persistence numbers for m = 1 in the
  reconstruction's §7 (1.00–1.24 for n = 4–64, 1.33 at n = 100); the location of the single root plausibly contributes a
  polynomial factor.

## 7. Verdicts

| Item | Verdict |
|---|---|
| Step (1), norm bound | VALID |
| Step (2), shape of h | VALID WITH FIXES (F1, F2; conclusions unaffected; O1 gives all odd n ≥ 1) |
| Step (3), Z(f_n) ≅ S^{m−1} on E | VALID |
| Step (4), GCI over caps, liminf q_n ≥ q_BF > 0 | VALID |
| Step (5), Cameron–Martin for a symmetric set | VALID |
| §0 charts, §1 [GCI] and [CM], §5.0, Lemma 5.6(iii), §6.1(ii) | VALID (F3: cross-reference) |
| **Proposition 6.1** | **VALID WITH FIXES (F1–F3, cosmetic)** |
| §2 attribution to Dembo–Mukherjee | correct (Remark 1.9, exact constant) |

## Progress log
- 02:44: file created; audit of steps (1)–(5) under way.
- 02:52: steps (1)–(5) and the lemmas they use read line by line, with no logical gap found. Exact checks run
  (`check_shape.py`, `check_norm.py`): the closed form h(x)/T = W_n(φ)/W_n(π/2) holds for every m, and the margins of step (2) hold
  with room to spare. Two quoted constants are wrong but harmless: Φ̄(1/(4√2)) = 0.4298419 > 0.4298, and
  P{χ²_{n+1} < n/2} ≤ e^{−0.0966(n+1)} is false for n ≥ 239387. Literature: Dembo–Mukherjee (Ann. Probab. 2015), Remark 1.9,
  treats the binomial (Kostlan, m = 1) case, for even degree and the half-line only.
- 02:58: m = 1 checks done (`check_m1.py`); literature finished (Dembo–Poonen–Shao–Zeitouni for the Kac analogue); verdict
  written. Status COMPLETE.
