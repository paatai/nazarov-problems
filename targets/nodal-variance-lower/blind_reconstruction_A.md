Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): a lower bound for the variance of invariant functionals of random spherical harmonics

Work started 21 December 2026, 21:47 PT; first version saved 21:54 PT; final version 21 December 2026, 22:28 PT. Written from `blind_statements_A.md` alone. Code: `code_blind_A/`.

## 0. Verdict table

| Claim | Verdict | Where | Comment |
|---|---|---|---|
| Theorem 1 | **VALID**, proved | Section 2 | Cameron–Martin density averaged over SO(3) × {±1}, second chaos removed, Cauchy–Schwarz |
| Theorem 2, inequality for all n ≥ 2, s > 0 | **VALID**, proved | Section 4 | cosh x − 1 − x²/2 ≤ (x⁴/24) cosh x and ∫₀¹P_n⁴dt ≤ 4 log n/n²; C = 1/6 is enough |
| Theorem 2, asymptotics (s⁸/16π²)(log n)/n² + O_s(n^{−2}) | **VALID**, proved | Section 5 | from the integral representation of Stieltjes type in Section 3 |
| Corollary 3 (i) | **VALID**, proved | Section 6 | from Theorem 2 |
| Corollary 3 (ii) | **VALID**, proved | Section 6 | from Theorem 2 |

No correction of the statements is necessary and no extra hypothesis is used. The proofs below are self-contained: apart from elementary facts, only the two facts about N(u) that the statements file allows (N(u) ≤ n², N is a Borel function) are used, and only in Corollary 3.

## 1. Preliminaries

d = 2n+1 = dim ℋ_n, f = f_n, γ = law of f, K_x = P_n(x·(·)), so u(x) = ⟨u,K_x⟩. F is an invariant functional; its value at 0 is irrelevant, because f ≠ 0 and f + w ≠ 0 almost surely.

**(1a) Shift.** For w ∈ ℋ_n the law of f + w has the density u ↦ e^{⟨w,u⟩−|w|²/2} with respect to γ (compare the Gaussian densities in ℝ^d). So 𝔼|F(f+w)| = 𝔼|F(f)|e^{⟨w,f⟩−|w|²/2} ≤ (𝔼F(f)²)^{1/2}e^{|w|²/2} < ∞ and 𝔼F(f+w) = 𝔼F(f)e^{⟨w,f⟩−|w|²/2}.

**(1b) Second moments.** For v, v′ ∈ ℋ_n put E_v(u) = e^{⟨v,u⟩−|v|²/2} and Q_v(u) = ½(⟨v,u⟩² − |v|²). Then

  𝔼E_v(f)E_{v′}(f) = e^{⟨v,v′⟩}, 𝔼E_v(f)Q_{v′}(f) = ½⟨v,v′⟩², 𝔼Q_v(f)Q_{v′}(f) = ½⟨v,v′⟩², 𝔼E_v(f) = 1, 𝔼Q_v(f) = 0.

The first identity is the formula 𝔼e^{⟨v+v′,f⟩} = e^{|v+v′|²/2}. Replace v′ by yv′ in it. The coefficient of y² of E_{yv′} is Q_{v′}, and the coefficient of y² of e^{y⟨v,v′⟩} is ½⟨v,v′⟩²; this is the second identity (differentiation under the expectation is allowed, all functions are of exponential type). In the same way the third one follows from the second one with v replaced by xv.

**(1c) An invariant quadratic form.** ∫_{SO(3)}⟨gw,u⟩²dg = |w|²|u|²/d for all u, w ∈ ℋ_n.

*Proof.* Let B(u,u′) = ∫⟨gw,u⟩⟨gw,u′⟩dg. For fixed y the function x ↦ B(K_x,K_y) = ∫(gw)(x)(gw)(y)dg is in ℋ_n and is invariant under the rotations that fix y. Such functions in ℋ_n are multiples of P_n(x·y). For x = y the value is ∫w(g^{−1}y)²dg = (4π)^{−1}∫_{S²}w²dσ = |w|²/d. So B(K_x,K_y) = (|w|²/d)⟨K_x,K_y⟩ for all x, y. The K_x span ℋ_n, because u ⟂ K_x for all x means u = 0. ∎

## 2. Theorem 1

Let F be invariant, w ≠ 0, m = 𝔼F(f).

**Averaging the density.** Let g ∈ SO(3) and ς ∈ {1,−1}. The map u ↦ ςgu preserves γ and F(ςgu) = F(u). So 𝔼F(f)e^{⟨w,f⟩} = 𝔼F(ςgf)e^{⟨w,ςgf⟩} = 𝔼F(f)e^{ς⟨g^{−1}w,f⟩}. Averaging over ς and g (Fubini is justified by 𝔼|F(f)|cosh⟨gw,f⟩ ≤ (𝔼F(f)²)^{1/2}e^{|w|²}, uniformly in g) and (1a) give

  𝔼F(f+w) = 𝔼F(f)Φ(f), Φ(u) := e^{−|w|²/2}∫_{SO(3)} cosh⟨gw,u⟩ dg.

With F ≡ 1 we get 𝔼Φ(f) = 1, so D_F(w) = 𝔼(F(f) − m)(Φ(f) − 1).

**Removing the second chaos.** Put Ψ(u) := ∫_{SO(3)} Q_{gw}(u)dg = ½∫(⟨gw,u⟩² − |w|²)dg. By (1c), Ψ(u) = (|w|²/(2d))(|u|² − d). Since F(cu) = F(u) for c > 0, F(f) = F(f/|f|) is a function of f/|f|, which is independent of |f|. So 𝔼(F(f)−m)Ψ(f) = 𝔼(F(f)−m)·𝔼Ψ(f) = 0, and

  D_F(w) = 𝔼(F(f) − m)(Φ(f) − 1 − Ψ(f)). (2.1)

By Cauchy–Schwarz D_F(w)² ≤ Var F(f)·𝔼(Φ − 1 − Ψ)².

**The second factor.** Φ is the average of E_{ςgw} over (ς,g), and Ψ is the average of Q_{ςgw}. By (1b), and because ⟨gw,g′w⟩ = ⟨w,g^{−1}g′w⟩ and dg is invariant,

  𝔼Φ² = ∫cosh⟨w,gw⟩dg, 𝔼ΦΨ = 𝔼Ψ² = ½∫⟨w,gw⟩²dg, 𝔼Φ = 1, 𝔼Ψ = 0.

Hence 𝔼(Φ−1−Ψ)² = 𝔼Φ² − 1 − 2𝔼ΦΨ + 𝔼Ψ² = ∫_{SO(3)}(cosh⟨w,gw⟩ − 1 − ½⟨w,gw⟩²)dg =: I(w).

**Positivity.** k(x) := cosh x − 1 − x²/2 ≥ x⁴/24 ≥ 0. The function g ↦ k(⟨w,gw⟩) is continuous and non-negative, and at g = 1 it is ≥ |w|⁸/24 > 0. So I(w) > 0. Division by I(w) gives Theorem 1. ∎

*Remark.* (2.1) shows that D_F(w)²/(I(w)Var F) is the square of the correlation of F(f) with Φ − 1 − Ψ. For w = Z_s, Φ(u) = e^{−s²/2}·(mean of cosh(su(x)) over x ∈ S²), and the lowest term of Φ − 1 − Ψ is (s⁴/24) times the spherical mean of H_4(f(x)) = f⁴ − 6f² + 3, the so-called trispectrum.

## 3. Legendre polynomials

**Lemma L.** Let n ≥ 0 and 0 < θ < π. With the principal branch of (·)^{−1/2},

  P_n(cos θ) = (2/π) Re{ e^{−inθ} ∫_0^1 tⁿ(1−t)^{−1/2}(t − e^{2iθ})^{−1/2}dt }. (3.1)

*Proof.* For |z| < 1, Σ_n P_n(cos θ)zⁿ = (1 − 2z cos θ + z²)^{−1/2} = (1 − ze^{−iθ})^{−1/2}(1 − ze^{iθ})^{−1/2} =: G(z). With principal branches G is analytic outside the two disjoint rays L_± = {re^{±iθ} : r ≥ 1}. So P_n(cos θ) = (2πi)^{−1}∮_{|z|=1/2}G(z)z^{−n−1}dz. The integrand is O(|z|^{−n−2}) at infinity and O(|z − e^{±iθ}|^{−1/2}) at the end points of the rays. So the circle can be deformed into the boundary of the two cuts. On L_+ at the side arg z = θ ± 0 we have 1 − ze^{−iθ} = −(r−1) ∓ i0, hence (1 − ze^{−iθ})^{−1/2} = ±i(r−1)^{−1/2}; the side θ+0 is traversed outwards and the side θ−0 inwards. The two sides together contribute

  (2πi)^{−1}·2i∫_1^∞(r−1)^{−1/2}(1 − re^{2iθ})^{−1/2}(re^{iθ})^{−n−1}e^{iθ}dr = π^{−1}e^{−inθ}∫_1^∞(r−1)^{−1/2}(1 − re^{2iθ})^{−1/2}r^{−n−1}dr.

The substitution r = 1/t turns this into π^{−1}e^{−inθ}∫_0^1tⁿ(1−t)^{−1/2}(t − e^{2iθ})^{−1/2}dt. The ray L_− gives the same expression with −θ in place of θ, that is, the complex conjugate. ∎

**Lemma M.** Let n ≥ 1, 0 < θ < π.

- (a) |P_n(cos θ)| ≤ (4/(π(n+½) sin θ))^{1/2}.
- (b) P_n(cos θ) = A_n(sin θ)^{−1/2}{cos((n+½)θ − π/4) + r_n(θ)} with |r_n(θ)| ≤ 1/((2n+3) sin θ) and 2/(π(n+1)) ≤ A_n² ≤ 2/(π(n+½)).

*Proof.* For 0 ≤ t ≤ 1: |t − e^{2iθ}| ≥ sin θ. Indeed |t − e^{2iθ}|² = 1 − 2t cos 2θ + t²; if cos 2θ ≤ 0, this is ≥ 1; if cos 2θ > 0, it is ≥ sin²2θ = 4sin²θ cos²θ ≥ 2sin²θ, since cos²θ = (1+cos 2θ)/2 ≥ ½. Let b_n = ∫_0^1tⁿ(1−t)^{−1/2}dt = √π Γ(n+1)/Γ(n+3/2). As log Γ is convex, Γ(n+1)² ≤ Γ(n+½)Γ(n+3/2) = Γ(n+3/2)²/(n+½) and Γ(n+3/2)² ≤ Γ(n+1)Γ(n+2) = (n+1)Γ(n+1)²; so π/(n+1) ≤ b_n² ≤ π/(n+½).

(a) By (3.1), |P_n(cos θ)| ≤ (2/π)(sin θ)^{−1/2}b_n.

(b) We have 1 − e^{2iθ} = 2 sin θ·e^{i(θ−π/2)} with |θ − π/2| < π/2, so (1 − e^{2iθ})^{−1/2} = (2 sin θ)^{−1/2}e^{−i(θ/2−π/4)}. If (t − e^{2iθ})^{−1/2} in (3.1) is replaced by its value at t = 1, the result is (2/π)b_n(2 sin θ)^{−1/2}cos((n+½)θ − π/4) = A_n(sin θ)^{−1/2}cos((n+½)θ − π/4) with A_n = (√2/π)b_n. The error of this replacement in the integrand is at most ½(1−t)max_{t≤τ≤1}|τ − e^{2iθ}|^{−3/2} ≤ ½(1−t)(sin θ)^{−3/2}. Since ∫_0^1tⁿ(1−t)^{1/2}dt = b_n/(2n+3), the total error is at most (1/π)(sin θ)^{−3/2}b_n/(2n+3) = A_n(sin θ)^{−1/2}·1/(√2(2n+3) sin θ). ∎

**Lemma F.** For n ≥ 2: ∫_0^1P_n(t)⁴dt ≤ 4 log n/n², ∫_0^1P_n(t)⁶dt ≤ 3/n², and

  ∫_0^1P_n(t)⁴dt = (3/(2π²))·(log n)/n² + O(1/n²). (3.2)

*Proof.* Substitute t = cos θ, dt → sin θ dθ, 0 ≤ θ ≤ π/2. The part θ ≤ 1/n contributes at most ∫_0^{1/n}θdθ = 1/(2n²), as |P_n| ≤ 1. Further ∫_{1/n}^{π/2}dθ/sin θ = log cot(1/(2n)) ≤ log(2n), ∫_{1/n}^{π/2}dθ/sin²θ = cot(1/n) ≤ n, and sin θ ≥ 2θ/π.

By Lemma M(a), ∫_0^1P_n⁴ ≤ 1/(2n²) + (16/(π²n²))log(2n) ≤ (1/(2 log 2) + 32/π²)log n/n² ≤ 4 log n/n², and ∫_0^1P_n⁶ ≤ 1/(2n²) + (4/(πn))³n ≤ 3/n².

For (3.2) use Lemma M(b) on [1/n, π/2]; write c = cos φ, φ = (n+½)θ − π/4. There sin θ ≥ 2/(πn), so |r_n| ≤ πn/(2(2n+3)) < 1 and |(c+r_n)⁴ − c⁴| ≤ 32|r_n|. So

  ∫_{1/n}^{π/2}P_n(cos θ)⁴ sin θ dθ = A_n⁴∫_{1/n}^{π/2}(c + r_n)⁴dθ/sin θ = A_n⁴{∫_{1/n}^{π/2}c⁴dθ/sin θ + O(1)},

because ∫_{1/n}^{π/2}|r_n|dθ/sin θ ≤ n/(2n+3). Next c⁴ = 3/8 + ½cos 2φ + ⅛cos 4φ. The function 1/sin θ is positive and decreasing on [1/n,π/2]; by the second mean value theorem |∫_{1/n}^{π/2}cos 2φ dθ/sin θ| ≤ (πn/2)·2/(2n+1) ≤ π/2, and in the same way for cos 4φ. And log cot(1/(2n)) = log n + O(1). So the bracket is (3/8)log n + O(1). Finally A_n⁴ = (4/(π²n²))(1 + O(1/n)), and (4/π²)(3/8) = 3/(2π²). ∎

## 4. Theorem 2, the inequality

⟨Z_s,gZ_s⟩ = s²⟨P_n(e·(·)),P_n(ge·(·))⟩ = s²P_n(e·ge). If g is Haar distributed, then ge is uniformly distributed on S², and e·ge is uniformly distributed on [−1,1]. As k is even and P_n(−t) = (−1)ⁿP_n(t),

  I_n(s) := I(Z_s) = ∫_0^1 k(s²P_n(t))dt, k(x) = cosh x − 1 − x²/2. (4.1)

For j ≥ 2 we have (2j)! ≥ 24(2j−4)!, so k(x) = Σ_{j≥2}x^{2j}/(2j)! ≤ (x⁴/24)cosh x. With |P_n| ≤ 1 and Lemma F, for all n ≥ 2 and s > 0,

  I_n(s) ≤ (s⁸/24) cosh(s²) ∫_0^1P_n(t)⁴dt ≤ s⁸e^{s²}log n/(6n²).

Theorem 1 with w = Z_s gives Var F(f_n) ≥ D_F(s)²/I_n(s) ≥ n²D_F(s)²/(C s⁸e^{s²}log n) with C = 1/6. ∎

## 5. Theorem 2, the asymptotics

For j ≥ 3, (2j)! ≥ 720(2j−6)!, so 0 ≤ k(x) − x⁴/24 ≤ (x⁶/720)cosh x. By (4.1) and Lemma F

  0 ≤ I_n(s) − (s⁸/24)∫_0^1P_n(t)⁴dt ≤ (s¹²e^{s²}/720)·3/n²,

and by (3.2), (s⁸/24)∫_0^1P_n⁴dt = (s⁸/24)(3/(2π²))(log n)/n² + O(s⁸/n²). Since (1/24)·3/(2π²) = 1/(16π²),

  I_n(s) = (s⁸/16π²)(log n)/n² + O((s⁸ + s¹²e^{s²})/n²),

with an absolute constant in O. For fixed s this is the claim. ∎

## 6. Corollary 3

N(cu) = N(u) for c ≠ 0, N(gu) = N(u), and 0 ≤ N ≤ n²; so N is an invariant functional and Theorem 2 applies with D_F(s) = D_n(s). Let C be the constant of Theorem 2.

(i) Let n ≥ 3, 0 < s² ≤ ε log n and |D_n(s)| ≥ n^{−ε}. As s ↦ s⁸e^{s²} is increasing, s⁸e^{s²} ≤ (ε log n)⁴n^ε ≤ (log n)⁴n^ε. So

  Var N(f_n) ≥ n²·n^{−2ε}/(C(log n)⁵n^ε) = n^{2−3ε}/(C(log n)⁵) ≥ n^{2−4ε} as soon as n^ε ≥ C(log n)⁵,

which holds for all n larger than a constant that depends only on ε.

(ii) For fixed s and c, Var N(f_n) ≥ n²c²(log n)²/(Cs⁸e^{s²}log n) = c′n² log n with c′ = c²/(Cs⁸e^{s²}), for all n ≥ 2 with |D_n(s)| ≥ c log n. ∎

## 7. Special cases, necessity of the hypotheses, sharpness

**Small n and extreme s.** For n = 1 the group SO(3) acts transitively on the unit sphere of ℋ_1, so every invariant functional is constant and both sides of Theorem 1 are 0. For n = 2, u(x) = xᵀAx with tr A = 0, and for almost every u the cone xᵀAx = 0 cuts S² in two ovals; so N(f_2) = 2 almost surely and D_2 ≡ 0. For s → 0, (2.1) gives D_F(s) = O(s⁴), so the factor s⁸ in the denominator does no harm; with T(u) = (4π)^{−1}∫_{S²}H_4(u(x))dσ(x), H_4(y) = y⁴ − 6y² + 3, the limit s → 0 of Theorem 1 for w = Z_s is Var F ≥ Cov(F,T)²/Var T, that is, the variance is at least the variance of the projection to the trispectrum T. For fixed n, bounded F and s → ∞ the lower bound tends to 0, so it is trivial there.

**The hypotheses on F are needed.** (a) Homogeneity: F(u) = |u|² is invariant under rotations and under u ↦ −u, Var F(f_n) = 2(2n+1), D_F(s) = s²; the inequality of Theorem 2 is false for it for fixed s and large n. (It has a second-chaos part.) (b) Rotation invariance: F(u) = u(e)²/|u|² for fixed e is homogeneous of degree 0, Var F(f_n) ~ 1/(2n²), but 𝔼F(f_n+Z_s) − 𝔼F(f_n) ~ s²/(2n), and the inequality of Theorem 2 is false for it as well.

**Sharpness (given published results).** For each fixed s the inequality of Theorem 2 is sharp up to a factor that depends only on s, and Theorem 1 with w = Z_s is even asymptotically an equality, for the nodal length L(u) = length{u = 0}, which is an invariant functional.

*Proof.* From e^{−s²/2}cosh(sy) = Σ_j s^{2j}H_{2j}(y)/(2j)! one gets Φ − 1 − Ψ = (s⁴/24)T + R_s with R_s orthogonal to T. By the formula for Hermite polynomials Var T = 24∫_0^1P_n⁴dt, so by Section 5 𝔼R_s² = I_n(s) − (s⁸/24)∫_0^1P_n⁴dt = O_s(1/n²). By D. Marinucci, M. Rossi, I. Wigman, Ann. Inst. Henri Poincaré Probab. Stat. 56 (2020), 374–390, Var L(f_n) = (log n)/32 + O(1) (this is due to I. Wigman, Comm. Math. Phys. 298 (2010), 787–831) and Cov(L,M_n) = (log n)/32 + O(1) for M_n = −¼(n(n+1)/2)^{1/2}(1/24)∫_{S²}H_4(f_n)dσ = −(π/24)(n(n+1)/2)^{1/2}T(f_n). Hence by (2.1)

  D_L(s) = (s⁴/24)Cov(L,T) + O_s((log n)^{1/2}/n) = −(s⁴/(16√2 π))(log n)/n·(1 + O_s((log n)^{−1/2})),

and D_L(s)²/I_n(s) = (1/32)log n·(1 + o_s(1)) = Var L(f_n)·(1 + o_s(1)). ∎

This is a strong test of the constant s⁸/(16π²) in Theorem 2: with a smaller constant Theorem 1 would contradict the published variance of the nodal length.

**The scale log n in Corollary 3(ii) is natural.** The number N^c of critical points is also an invariant functional, Var N^c(f_n) = n²log n/(27π²) + O(n²) (V. Cammarota, I. Wigman, Stochastic Process. Appl. 127 (2017), 3825–3869), and N^c is asymptotically fully correlated with T (V. Cammarota, D. Marinucci, J. Theoret. Probab. 2021, arXiv:1907.05810). The computation above then gives |D_{N^c}(s)| = (s⁴/(12√3 π²) + o_s(1))log n. For the number N of nodal components nothing of this kind is known to me, in agreement with the "not claimed" part of the statements file.

## 8. Numerical checks (no part of the proofs)

- `check_denominator.py`: n²∫_0^1P_n⁴ − (3/(2π²))log n = 0.3398, 0.3936, 0.4024, 0.4036 for n = 10, 10², 10³, 10⁴, so it converges; n²I_n(s) − s⁸log n/(16π²) stays bounded for s = 0.5, 1, 1.5, 2 and 2 ≤ n ≤ 20000; the largest value of I_n(s)n²/(s⁸e^{s²}log n) found for 48 values of n between 2 and 2000 and 140 values of s between 0.05 and 26 is 0.0206 (< 1/6); max_θ|r_n(θ)|(2n+3) sin θ ≤ 0.34 (< 1) for ten values of n between 0 and 5000.
- `check_theorem1_low_degree.py` (deterministic quadrature): for n = 1 the identity 𝔼(Φ−1−Ψ)² = I(w) holds to 12 digits; for n = 2, F = (tr A³)²/(tr A²)³ and twelve shifts w, zonal and non-zonal, with |w| ≤ 3, D_F(w) computed from the definition and from (2.1) agree to 7 digits or better, 𝔼(Φ−1−Ψ)²/I(w) = 1 up to 3·10^{−6}, and D_F(w)²/(I(w)Var F) ≤ 0.001.
- `check_nodal_length.py`: D_L(s) from the Kac–Rice formula for 2 ≤ n ≤ 10⁴ and 0.3 ≤ s ≤ 3: D_L(s)²/I_n(s) is always below (1/32)log n; its slope in log n increases to 0.0274 between n = 3000 and n = 10⁴ for s ≤ 1 (limit 1/32 = 0.03125, logarithmically slow).
- `mc_nodal_count.py` (Monte Carlo, only an illustration): for n = 5, 10, 20, 40 (20000, 5000, 5000, 2500 samples) the estimates are Var N(f_n) ≈ 2.64, 11.7, 48.9, 190 and D_n(1) ≈ −0.0022(4), −0.0068(8), −0.0107(10), −0.0123(14), with the standard error of the last digits in brackets. The lower bound D_n(1)²/I_n(1) of Theorem 1 is then 0.2 %, 1.4 %, 2.7 %, 3.2 % of Var N(f_n). The estimate from (2.1) agrees with the direct one within the errors, for instance −0.26(6) and −0.24(6) for n = 10, s = 3. So D_n(1) seems to be small and negative. These data do not decide whether |D_n(s)| grows like log n, and they do not support or refute the hypotheses of Corollary 3 for large n.

## 9. Literature

- F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020), 123302 (arXiv:2006.07730): Var N(f_n) ≥ n^σ for some σ > 0 and large n; known upper bound n^{4−σ}; predicted size n^{2+o(1)}. Corollary 3 would give much more, but only under a hypothesis on the mean D_n(s) that is not verified. No published bound on D_n(s) was found.
- Theorem 1 is of the type of the Hammersley–Chapman–Robbins inequality (D. G. Chapman, H. Robbins, Ann. Math. Statist. 22 (1951), 581–586): Var_P F ≥ (𝔼_QF − 𝔼_PF)²/χ²(Q|P). Here Q is the average of the laws of ±g(f + w), and χ²(Q|P) = ∫cosh⟨w,gw⟩dg − 1. The additional point is that homogeneity removes the term ½∫⟨w,gw⟩²dg, which would be of order s⁴/n and would dominate. I did not find this formula in the literature.
- ∫_0^1P_n(t)⁴dt ~ (3/(2π²))(log n)/n² is Lemma 3.2 of D. Marinucci, I. Wigman, Comm. Math. Phys. 327 (2014), 849–872 (arXiv:1209.1841). It agrees with (3.2), which is proved here with the error term O(1/n²).
- Lower bounds for the fluctuations of the number of level or excursion set components of planar Gaussian fields by a Cameron–Martin argument: D. Beliaev, M. McAuley, S. Muirhead, Prob. Math. Phys. 3 (2022), 105–144 (arXiv:1908.10708). There the shifts are functions that are nearly constant on the domain. The authors point out that such functions do not exist in the Cameron–Martin space of the random plane wave, and the nodal level is excluded in their results on the random plane wave. So the method is related, but the results do not overlap.
- Verdict: Theorems 1, 2 and Corollary 3 appear to be new in this form; the proofs are short and use standard tools; for N(f_n) the result is conditional.
