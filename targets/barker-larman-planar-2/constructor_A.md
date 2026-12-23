Curated by Paata Ivanisvili

# N116, the planar Barker–Larman problem: uniqueness fails

**Problem:** N116 (sheet `problems/N116-the-planar-barker-larman-problem/`), Problem 5 of [ANRY23], after Barker and Larman [BL01].
**Working time:** 21 December 2026, 21:45 PT to 22:40 PT. Constructor A of `targets/barker-larman-planar-2/`.

**STATUS: PROVED (written proof complete; not yet audited).** There are two different convex bodies in the plane that contain the closed unit disc in their interiors and cut chords of equal length from every tangent line of the unit circle. They can be taken centrally symmetric, with C^∞ boundary of positive curvature, rotations of each other by π/2, and as close as we like in C^k to the disc of radius √2. The existence proof is perturbative, by successive explicit corrections. Not
claimed: real-analytic examples, explicit bodies or constants, examples near other discs, anything in dimension ≥ 3.

## 0. Claims

> **Notation.** ℝ² = ℂ, B is the closed unit disc, L_θ = {x : ⟨x, e^{iθ}⟩ = 1} is the tangent line of the unit circle at e^{iθ}. For a convex body K with B ⊂ int K, ℓ_K(θ) = length(K ∩ L_θ), and ρ_K is the radial function. Rot is the rotation by π/2.
>
> **Theorem 1.** For every integer k ≥ 2 and every ε > 0 there is a convex body K ⊂ ℝ² with
> (1) K = −K, and ∂K is a C^∞ curve with positive curvature;
> (2) ‖ρ_K − √2‖_{C^k} < ε, in particular B ⊂ int K if ε < √2 − 1;
> (3) ℓ_K(θ + π/2) = ℓ_K(θ) for all θ, equivalently ℓ_K = ℓ_{Rot K};
> (4) Rot K ≠ K.
> So two different convex bodies, K and Rot K, contain the unit disc in their interiors and have equal chords on every tangent line of the unit circle. The answer to Problem 5 of [ANRY23] is yes, and uniqueness in the planar Barker–Larman problem [BL01] fails.
>
> **Theorem 2 (exact reduction).** Let R > 0 be a π-periodic C² function with |R − 1|, |R'|, |R''| ≤ 1/10. The curve u ↦ (1 + iR(u))e^{iu} bounds a centrally symmetric strictly convex body K_R with B ⊂ int K_R. Put g(S) = 2arctan S − π/2 and D[R](u) = R(θ) − R(u), where θ is the unique solution of θ + g(R(θ)) = u. Then
> ℓ_{K_R}(u + π/2) − ℓ_{K_R}(u) = D[R](u) − D[R(· − π/2)](u) for all u, and Rot K_R = K_{R(· − π/2)}.
> Hence ℓ_{K_R} = ℓ_{Rot K_R} if and only if D[R] = D[R(· − π/2)], if and only if D[R] has period π/2. If f has period π/2 and the graph of R is invariant under F_f(u,S) = (u − g(S + f(u)), S + f(u)), then D[R] = f, and all this holds.

**Claim ledger.**

| Claim | Status |
|---|---|
| Theorem 2 | [proved], Section 1 |
| Proposition 3 (both separatrix loops can be closed by a C^∞ function f) | [proved], Sections 2–8 |
| Theorem 1 | [proved], from Theorem 2 and Proposition 3, Section 9 |
| The error factor of one correction stage is about 4.5·ζ (Section 10) | [numerical], sanity check only, not used |

Only textbook tools are used (implicit function theorem, contraction principle, Cauchy estimates, Schwarz lemma, Arzelà–Ascoli). No computer calculation enters the proof.

**Idea in a few lines.** By Theorem 2 we need a π/2-periodic f for which the twist map F_f has an invariant graph that is not π/2-periodic. Take f₀(u) = −δ² sin 4u. The map F_{f₀} has a hyperbolic fixed point at P = (0,1), modulo π/2 in u, and between neighbouring copies of P an upper and a lower separatrix, each split by O(δ^N) for every N. If both were unsplit, the graph that follows the upper one over [0,π/2] and the lower one over [π/2,π] would
do. We correct f only close to P, to the left of P for the lower separatrix and to the right of P for the upper one. On each side one curve leaves P and one arrives. We prescribe a compactly supported change of the *leaving* curve; this determines the change of f, and the leaving curve is unchanged further out. The change moves the *arriving* curve. Close to P the two dynamics, read on the u-axis, are almost inverse to each other: after
passage to logarithmic time coordinates their difference is a drift a₁(x) ≈ const·κe^{−κx}, which tends to 0 at P. Because of this the effect on the arriving curve is, up to a relative error O(e^{−κx}) and a loss of two derivatives, multiplication by −a₁ and one derivative, so it can be inverted explicitly for every right-hand side. We repeat the correction at places x_j → ∞. The factors e^{−κx_j} tend to 0 and beat the losses of derivatives, measured in Gevrey norms with
slowly decreasing radius. The sum of all corrections is a C^∞ function, flat at P, and both separatrices are closed exactly. Low-frequency data are all that ever has to be inverted; no right inverse of the full linearised operator at high frequencies, and no Nash–Moser theorem, is needed.

**Conventions.** C, c > 0 denote absolute constants, C_N constants that depend only on N; they may change from line to line. "δ is small" means 0 < δ ≤ δ₀ with an absolute δ₀ (or δ_N if N is involved), decreased finitely many times. p denotes absolute positive integers that may grow from line to line, finitely many times.

---

## 1. Proof of Theorem 2

**1.1. The body.** Let x(u) = (1 + iR(u))e^{iu}, u ∈ ℝ. Then x(u + π) = −x(u) and
x'(u) = e^{iu}(−R + i(1 + R')) ≠ 0. Write x'(u) = |x'(u)|e^{i(u + ω(u))}, where ω = arg(−R + i(1 + R')) ∈ (π/2, π) is C¹ and π-periodic. We have
ω' = Im[(−R' + iR'')/(−R + i(1+R'))] = (R'(1+R') − RR'')/(R² + (1+R')²), so |ω'| ≤ (0.11 + 0.11)/(0.81 + 0.81) < 1/2.
Hence the tangent angle u + ω(u) is strictly increasing, and it grows by 2π over a period 2π of u. So x is a closed regular curve with positive curvature and total curvature 2π; it is simple and bounds a strictly convex body K_R. Clearly K_R = −K_R. Since |x(u)| = (1 + R²)^{1/2} ≥ 1.34 and 0 ∈ K_R, we get B ⊂ int K_R. If R ∈ C^∞, then ∂K_R is C^∞ with positive curvature.
The polar angle of x(u) is u + arctan R(u), with derivative 1 + R'/(1+R²) > 0. So with φ = u + arctan R(u)

ρ_{K_R}(φ) = (1 + R(u)²)^{1/2}. (1.1)

**1.2. The chords.** Fix v. The line L_v = {(1 + is)e^{iv} : s ∈ ℝ} contains e^{iv} ∈ int K_R, so it meets ∂K_R in exactly two points, one with s > 0 and one with s < 0. The point x(v) lies on L_v and has s = R(v) > 0. The map θ ↦ θ + 2arctan R(θ) has derivative 1 + 2R'/(1+R²) ≥ 1 − 0.2/1.81 > 0, so it is an increasing homeomorphism of ℝ. Let θ be the solution of θ + 2arctan R(θ) = v and put R₁ = R(θ). Then

x(θ) = (1 + R₁²)^{1/2}e^{i(θ + arctan R₁)} = (1 + R₁²)^{1/2}e^{i(v − arctan R₁)} = (1 − iR₁)e^{iv},

so x(θ) is the point of L_v ∩ ∂K_R with s = −R₁ < 0. Therefore

ℓ_{K_R}(v) = R(v) + R(θ), θ + 2arctan R(θ) = v. (1.2)

**1.3. The difference.** Take v = u + π/2 in (1.2). The equation becomes θ + g(R(θ)) = u, so R(θ) = R(u) + D[R](u) and

ℓ_{K_R}(u + π/2) = R(u) + R(u + π/2) + D[R](u). (1.3)

Let R*(u) = R(u − π/2). Then (1 + iR*(u))e^{iu} = i·x(u − π/2), so K_{R*} = Rot K_R and ℓ_{K_{R*}}(v) = ℓ_{K_R}(v − π/2). Now (1.3) for R* reads
ℓ_{K_R}(u) = R*(u) + R*(u + π/2) + D[R*](u) = R(u + π/2) + R(u) + D[R*](u), because R is π-periodic. Subtracting this from (1.3) gives the formula of Theorem 2. Moreover D[R*](u) = D[R](u − π/2) directly from the definition, so D[R] = D[R*] means that D[R] has period π/2. Finally ℓ_{K_R} = ℓ_{Rot K_R} = ℓ_{K_R}(· − π/2) holds iff the left-hand side of the formula vanishes identically.

**1.4. Invariant graphs.** Let f have period π/2 and let the graph of R be mapped into itself by F_f. For given u put S' = R(u) + f(u) and θ = u − g(S'). Then F_f(u,R(u)) = (θ,S') lies on the graph, so R(θ) = S', θ + g(R(θ)) = u, and D[R](u) = R(θ) − R(u) = f(u). ∎

---

## 2. The dynamical statement and the standard form

Let G(t) = tan(t/2 + π/4), |t| < π/2, the inverse function of g, and

K₊(t) = G(t) − 1, K₋(t) = 1 − G(−t) = −K₊(−t), k_± = (K_±)^{-1}, so k₊(q) = g(1+q), k₋(q) = −g(1−q).

These functions are analytic in |t| ≤ 1 and |q| ≤ 1/2 respectively, K_±(0) = 0, K_±'(0) = 1, K_±''(0) = ±1. For δ ∈ (0,1/4) put

f₀(u) = −δ² sin 4u, φ₀(y) = δ² sin 4y, sinh(κ/2) = δ (κ > 0), λ = e^{−κ}. (2.1)

So κ = 2δ + O(δ³), and δ ≤ κ ≤ 2δ for small δ; λ + λ^{−1} − 2 = 4δ² = φ₀'(0).

**Proposition 3.** There is δ₀ > 0 such that for every δ ∈ (0,δ₀] there are a C^∞ function f of period π/2 and continuous functions U, L on [0,π/2] with U(0) = U(π/2) = L(0) = L(π/2) = 1 and L < 1 < U on (0,π/2), such that F_f maps the graph of U onto itself and the graph of L onto itself, and such that the π-periodic function
R(u) = U(u) for 0 ≤ u ≤ π/2, R(u) = L(u − π/2) for π/2 ≤ u ≤ π,
is C^∞. Moreover, for every k there are C_k and δ(k) > 0 such that ‖R − 1‖_{C^k} ≤ C_kδ for δ ≤ δ(k).

**2.1. Standard form.** For ς ∈ {+,−} and a function φ let

𝔽_{ς,φ}(y,q) = (y + k_ς(q'), q'), q' = q + φ(y). (2.2)

Let A₊(u,S) = (−u, S − 1) and A₋(u,S) = (u, 1 − S). With φ(y) = f(−y) for ς = + and φ(y) = −f(y) for ς = − we have

A_ς ∘ F_f = 𝔽_{ς,φ} ∘ A_ς. (2.3)

Check, with S' = S + f(u), u' = u − g(S'). For ς = +: q' = S' − 1 = q + f(−y) and y' = −u' = y + g(1 + q') = y + k₊(q'). For ς = −: q' = 1 − S' = q − f(y) and y' = u' = y − g(1 − q') = y + k₋(q'). For f = f₀ both choices give φ = φ₀.

**2.2. Invariant curves and second-order recurrences.** Orbits of 𝔽_{ς,φ} satisfy q_n = K_ς(y_n − y_{n−1}) and

K_ς(y_{n+1} − y_n) − K_ς(y_n − y_{n−1}) = φ(y_n). (2.4)

If (y_n) satisfies (2.4), then the reversed sequence z_n = y_{−n} satisfies (2.4) with −ς in place of ς, because K_ς(t) = −K_{−ς}(−t):
φ(z_m) = K_ς(z_{m−1} − z_m) − K_ς(z_m − z_{m+1}) = K_{−ς}(z_{m+1} − z_m) − K_{−ς}(z_m − z_{m−1}). (2.5)

We use *decreasing curves*. Let w be a C¹ function on an interval of positive y, small enough that all expressions make sense, and let M be a C¹ increasing map with M(y) < y and

w(y) = K_ς(y − M^{-1}(y)), φ(y) = w(M(y)) − w(y) = K_ς(M(y) − y) − K_ς(y − M^{-1}(y)). (2.6)

Then the orbits y_{n+1} = M(y_n) satisfy (2.4), and the graph {q = w(y)} is invariant under 𝔽_{ς,φ}, with first coordinate moving by M. We say that w is a decreasing curve of *type* ς for φ. By (2.5), if w̃ is a decreasing curve of type −ς for the same φ, with map N, then

{q = −w̃(N(y)) = −w̃(y) − φ(y)} is invariant under 𝔽_{ς,φ}, with first coordinate moving by N^{-1}, (2.7)

that is, away from 0. Indeed on this orbit y_n − y_{n−1} = y_n − N(y_n), and K_ς(y − N(y)) = −K_{−ς}(N(y) − y) = −w̃(N(y)).

So near the fixed point y = 0 each φ comes with two decreasing curves: type ς describes orbits of 𝔽_{ς,φ} that *arrive* at 0 (with q < 0), and type −ς describes, reversed in time, orbits that *leave* 0 (with q > 0).

**2.3. Potentials.** Let 𝒦_ς' = K_ς, 𝒦_ς(0) = 0, and let V' = φ. If (2.6) holds and 𝒲' = w, then

V(y) = 𝒲(M(y)) − 𝒲(y) − 𝒦_ς(M(y) − y) + const. (2.8)

Indeed the derivative of the right-hand side is w(M)M' − w − K_ς(M − y)(M' − 1), and K_ς(M − y) = w(M) by (2.6), so it equals w(M) − w = φ.

---

## 3. The unperturbed curves near 0

**Lemma 4.** There are absolute constants ρ₀ ∈ (0,1/10), C and δ₀ such that for δ ≤ δ₀ and ς = ± there is a unique analytic function 𝒴_ς(ζ) = ζ + O(ζ²) in |ζ| ≤ ρ₀, real for real ζ, with

K_ς(𝒴_ς(λ²ζ) − 𝒴_ς(λζ)) − K_ς(𝒴_ς(λζ) − 𝒴_ς(ζ)) = φ₀(𝒴_ς(λζ)), |ζ| ≤ ρ₀. (3.1)

Moreover |𝒴_ς(ζ) − ζ| ≤ C|ζ|², 𝒴₋(ζ) = −𝒴₊(−ζ), |𝒴₊(ζ) − 𝒴₋(ζ)| ≤ Cκ|ζ|² for |ζ| ≤ ρ₀/2, and the coefficient of ζ² in 𝒴_ς is
c_ς = ς(1−λ)(1+λ)/(2(1+λ+λ²)).

*Proof.* Write 𝒴 = Σ_{k≥1} c_kζ^k, c₁ = 1, |a|_ρ = Σ|a_k|ρ^k for a power series a; this is a submultiplicative norm. Put μ_k = 1 − λ^k, D₁(ζ) = 𝒴(λ²ζ) − 𝒴(λζ), D₀(ζ) = 𝒴(λζ) − 𝒴(ζ), with coefficients −λ^kμ_kc_k and −μ_kc_k. Let K̃(t) = K_ς(t) − t = Σ_{j≥2}κ_jt^j, |κ_j| ≤ C (the radius of convergence is π/2 > 1), and φ̃(y) = φ₀(y) − 4δ²y.
The coefficient of ζ^k in (3.1) gives, since 4δ² = λ^{-1}(1−λ)²,

d_kc_k = −[K̃(D₁) − K̃(D₀)]_k + [φ̃(𝒴(λ·))]_k, d_k = μ_k² − λ^{k−1}(1−λ)² = (1 − λ^{k−1})(1 − λ^{k+1}). (3.2)

For k = 1 both sides vanish. Let n(𝒴) = Σ_kμ_k|c_k|ρ^k. Then |D₀|_ρ, |D₁|_ρ ≤ n(𝒴), and |𝒴|_ρ ≤ n(𝒴)/μ₁ ≤ 2n(𝒴)/κ, because μ_k ≥ μ₁ ≥ κ/2. Hence, as long as n(𝒴) ≤ κ/4 (so that |𝒴|_ρ ≤ 1/2), the right-hand side of (3.2) has norm |·|_ρ at most
C n(𝒴)² + Cδ²(n(𝒴)/κ)³ ≤ Cκ²(ν² + ν³), ν = ν(𝒴) = n(𝒴)/κ.
For k ≥ 2 we have μ_k/d_k ≤ 1/(1 − λ^{k−1}) ≤ 1/(1−λ) ≤ 2/κ. So the map that sends h = Σ_{k≥2}c_kζ^k to the series with the coefficients given by (3.2) satisfies ν(new h) ≤ C(ν² + ν³), where ν(𝒴) ≤ ρ + ν(h) since μ₁ ≤ κ. The same estimates applied to differences give the Lipschitz constant C(ρ + ν(h)). Hence there is an absolute ρ₀ such that for every ρ ≤ ρ₀ this map is a contraction of the ball
{ν(h) ≤ C'ρ²} into itself. The fixed point is unique (the coefficients are also determined recursively by (3.2)), so it does not depend on ρ, and |h(ζ)| ≤ |h|_{|ζ|} ≤ 2ν(h) ≤ C|ζ|², where ν is taken with ρ = |ζ|. The coefficients are real. By K₋(t) = −K₊(−t) and since φ₀ is odd, −𝒴₊(−ζ) solves (3.1) with ς = −; uniqueness gives 𝒴₋(ζ) = −𝒴₊(−ζ).

*Difference.* Let Δ = 𝒴₊ − 𝒴₋ and E(t) = K₊(t) − K₋(t) = K₊(t) + K₊(−t), an even function with E(t) = O(t²). Subtract the equations (3.2) for ς = ±, with the norm |·|_{ρ/2}, ρ ≤ ρ₀. The terms in which only 𝒴 changes are estimated by the Lipschitz bound, which contributes at most ½ν(Δ). The remaining term is E(D₁) − E(D₀) for 𝒴 = 𝒴₋; it is (D₁ − D₀) times a power series in D₀, D₁ without constant term. The coefficients of D₁ − D₀ are
μ_k²c_k, and μ_k ≤ kκ, so |D₁ − D₀|_{ρ/2} ≤ κ²Σk²2^{−k}|c_k|ρ^k ≤ Cκ²ρ, and |E(D₁) − E(D₀)|_{ρ/2} ≤ Cκ²ρ·κρ. Dividing by κ and using μ_k/d_k ≤ 2/κ we get ν(Δ) ≤ Cκρ² + ½ν(Δ). So |Δ(ζ)| ≤ Cκ|ζ|² for |ζ| ≤ ρ₀/2 (take ρ = 2|ζ|).

*Second coefficient.* For k = 2, d₂ = (1−λ)(1−λ³) and [K̃(D₁) − K̃(D₀)]₂ = (ς/2)(λ²(1−λ)² − (1−λ)²) = −(ς/2)(1−λ)²(1−λ²), while φ̃ has no quadratic term. This gives c_ς. ∎

**3.1. Time coordinates.** Put

Y_ς(x) = 𝒴_ς(e^{−κx}), m_ς(Y_ς(x)) = Y_ς(x+1), w⁰_ς(y) = K_ς(y − m_ς^{-1}(y)). (3.3)

By (3.1), w⁰_ς is a decreasing curve of type ς for φ₀, with map m_ς. Since 𝒴_ς is analytic and univalent near 0 with 𝒴_ς'(0) = 1 (uniformly in δ), m_ς(y) = 𝒴_ς(λ𝒴_ς^{-1}(y)), m_ς^{-1} and w⁰_ς are analytic in |y| ≤ 4c₀ for an absolute c₀ > 0, vanish at 0, and

|w⁰_ς(y)| ≤ Cκ|y|, |(w⁰_ς)'| ≤ Cκ in |y| ≤ 4c₀. (3.4)

(For the first bound: |y − m_ς^{-1}(y)| = |𝒴_ς(ζ) − 𝒴_ς(ζ/λ)| ≤ C(λ^{-1} − 1)|ζ|, where y = 𝒴_ς(ζ).) In the coordinate x,

W_ς(x) := w⁰_ς(Y_ς(x)) = K_ς(Y_ς(x) − Y_ς(x−1)), W_ς(x+1) = W_ς(x) + φ₀(Y_ς(x)), Y_ς(x+1) − Y_ς(x) = k_ς(W_ς(x+1)). (3.5)

From 𝒴₋(ζ) = −𝒴₊(−ζ) we get m₋(y) = −m₊(−y) and

w⁰₋(y) = −w⁰₊(−y) (as analytic functions near 0). (3.6)

**3.2. The drift.** Fix ς and write Y = Y_ς, Ỹ = Y_{−ς}. Let ψ = Ỹ^{-1}∘Y, that is, Y(x) = Ỹ(ψ(x)), and

ψ(x) = x + θ(x), a₁(x) = ψ(x+1) − ψ(x) − 1 = θ(x+1) − θ(x). (3.7)

By Lemma 4, 𝒴_{−ς}^{-1}(𝒴_ς(ζ)) = ζ(1 + κζΘ̂(ζ)) with Θ̂ analytic and bounded by C in |ζ| ≤ c, and Θ̂(0) = (c_ς − c_{−ς})/κ = 2c_ς/κ. Hence, with ζ = e^{−κx},

θ(x) = −κ^{-1}log(1 + κζΘ̂(ζ)) = −ζΘ(ζ), a₁(x) = (1−λ)ζ𝔞(ζ), 𝔞(ζ) = Σ_j ((1−λ^{j+1})/(1−λ))θ_jζ^j for Θ = Σθ_jζ^j. (3.8)

Since (1−λ^{j+1})/(1−λ) ≤ j+1, 𝔞 is analytic and bounded by C in |ζ| ≤ c, and 𝔞(0) = Θ(0) = 2c_ς/κ, which tends to 2ς/3 as δ → 0. So there is an absolute c₁ > 0 with

1/4 ≤ |𝔞(ζ)| ≤ C and Re(ς𝔞(ζ)) > 0 for |ζ| ≤ c₁, |θ(x)| ≤ C|e^{−κx}|. (3.9)

In particular a₁ is real, of constant sign and comparable to κe^{−κx} for real x with e^{−κx} ≤ c₁.

---

## 4. Gevrey norms

For a closed interval I ⊂ ℝ (possibly I = ℝ), 0 < ϱ ≤ 1 and f ∈ C^∞(I) put

‖f‖_{I,ϱ} = Σ_{k≥0} (ϱ^{2k}/k!²) sup_I |f^{(k)}| ∈ [0,∞]. (4.1)

The norm increases with ϱ and with I, and ‖f‖_{I₁∪I₂,ϱ} ≤ ‖f‖_{I₁,ϱ} + ‖f‖_{I₂,ϱ}.

**(G1)** ‖fg‖_{I,ϱ} ≤ ‖f‖_{I,ϱ}‖g‖_{I,ϱ}. *Proof.* |(fg)^{(k)}|/k!² ≤ Σ_i |f^{(i)}||g^{(k−i)}|/(k! i!(k−i)!) and i!(k−i)! ≤ k!.

Consequently, if F(v) = Σ_jF_jv^j with |F_j| ≤ A r^{−j} and ‖v‖, ‖h‖ ≤ r/4 (norm of a fixed (I,ϱ)), then ‖F(v)‖ ≤ 2A and ‖F(v+h) − F(v)‖ ≤ 4(A/r)‖h‖, since v+h and v satisfy ‖(v+h)^j − v^j‖ ≤ j(r/2)^{j−1}‖h‖ and Σ_j j2^{−(j−1)} = 4.

**(G2)** ‖f'‖_{I,ϱ'} ≤ (ϱ − ϱ')^{−2}‖f‖_{I,ϱ} for ϱ' < ϱ. *Proof.* ϱ'^{2k}/k!² = [(k+1)(ϱ'/ϱ)^k]²ϱ^{−2}·ϱ^{2(k+1)}/(k+1)!², and (k+1)t^k ≤ 1/(1−t) for t = ϱ'/ϱ < 1, because (k+1)t^k(1−t) ≤ (1 + t + … + t^k)(1−t) ≤ 1.

**(G3)** Let u ∈ C^∞(I) be real with values in the closed interval J, let f ∈ C^∞(J), and suppose Σ_{k≥1}(ϱ'^{2k}/k!²) sup_I|u^{(k)}| ≤ ϱ². Then ‖f∘u‖_{I,ϱ'} ≤ ‖f‖_{J,ϱ}. In particular this holds if ϱ' < ϱ, u(x) = x + s + ξ(x) with a constant s and ‖ξ‖_{I,ϱ'} ≤ ϱ² − ϱ'². *Proof.* Put N_i = ϱ'^{2i}sup|u^{(i)}|/i!². By the formula of Faà di Bruno
(f∘u)^{(k)}/k! = Σ f^{(m)}(u) Π_i (1/m_i!)(u^{(i)}/i!)^{m_i}, over all (m_i)_{i≥1} with Σ_i i m_i = k, where m = Σ_i m_i. So
(ϱ'^{2k}/k!²) sup|(f∘u)^{(k)}| ≤ Σ (1/k!) sup|f^{(m)}| Π_i (1/m_i!)(i! N_i)^{m_i}. We have m! Π_i i!^{m_i} ≤ k!: the multinomial coefficient k!/Π_i i!^{m_i} counts the words of length k in m letters in which the letters have prescribed positive multiplicities, and at least m! of these words begin with a permutation of the m letters. Hence the
sum over k is at most Σ_m (sup|f^{(m)}|/m!)·(1/m!)(Σ_iN_i)^m ≤ Σ_m (ϱ^{2m}/m!²) sup|f^{(m)}|. For u = x + s + ξ, Σ_{k≥1}(ϱ'^{2k}/k!²)sup|u^{(k)}| ≤ ϱ'² + ‖ξ‖_{I,ϱ'}. ∎

**(G3')** With u = x + s + ξ as in (G3), and J an interval containing x + s + tξ(x) for all x ∈ I, t ∈ [0,1]: ‖f∘u − f(· + s)‖_{I,ϱ'} ≤ ‖ξ‖_{I,ϱ'}‖f'‖_{J,ϱ}. *Proof.* f(x+s+ξ) − f(x+s) = ξ∫₀¹f'(x+s+tξ)dt; apply (G1), and (G3) to tξ.

**(G4)** Let u(x) = x + s + ξ(x) on I = [a,b], ε := ‖ξ‖_{I,ϱ} ≤ ϱ² − ϱ'² and sup|ξ'| ≤ 1/2. Then u is injective, u(I) ⊃ [a+s+ε, b+s−ε] =: I'', and u^{−1}(x̄) = x̄ − s + ξ̌(x̄) on I'' with ‖ξ̌‖_{I'',ϱ'} ≤ ε. *Proof.* The first two statements are clear. ξ̌ is the fixed point of ξ̌ ↦ −ξ∘(x̄ − s + ξ̌) on I''. Start with ξ̌₀ = 0. If ‖ξ̌_k‖_{I'',ϱ'} ≤ ε, then x̄ − s + ξ̌_k maps
I'' into I and (G3) gives ‖ξ̌_{k+1}‖_{I'',ϱ'} ≤ ‖ξ‖_{I,ϱ} = ε. The sequence converges uniformly (the map is a contraction with factor 1/2 in the sup norm), and all derivatives are bounded uniformly in k, so by Arzelà–Ascoli the derivatives converge as well, and the bound passes to the limit (Fatou for the sum over k).

**(G5)** If f is analytic with |f| ≤ A in the complex r-neighbourhood of I, r ≥ 1, then sup_I|f^{(k)}| ≤ k!A and ‖f‖_{I,ϱ} ≤ Ae^{ϱ²} ≤ 3A for all ϱ ≤ 1. If A bounds |f| in the 2-neighbourhood, s is a constant such that the 2-neighbourhood of I + s is still in the domain, and ‖ξ‖_{I,ϱ}, ‖η‖_{I,ϱ} ≤ 1/8, then
‖f(· + s + ξ)‖_{I,ϱ} ≤ 6A and ‖f(· + s + ξ + η) − f(· + s + ξ)‖_{I,ϱ} ≤ CA‖η‖_{I,ϱ}. *Proof.* Expand f(x+s+v) = Σ_k f^{(k)}(x+s)v^k/k!; by Cauchy's estimate f^{(k)}/k! is bounded by A in the 1-neighbourhood, so its norm is at most 3A; now argue as after (G1) with r = 1.

**(G6)** If f = g' on a bounded I and g vanishes at a point of I, then ‖g‖_{I,ϱ} ≤ (|I| + 1)‖f‖_{I,ϱ}. (Immediate from (4.1).)

**(G7)** There are an absolute ϱ_* ∈ (0,1/2) and χ ∈ C_c^∞(ℝ) with χ ≥ 0, supp χ ⊂ [−0.2, 1.2], Σ_{m∈ℤ}χ(t+m) = 1 for all t, and ‖χ‖_{ℝ,ϱ_*} < ∞. *Proof.* For t > 0, Cauchy's estimate on the disc |z − t| ≤ t/2, where ϱe(1/z) ≥ 2/(9t), gives |∂^k e^{−1/t}| ≤ k!(2/t)^ke^{−2/(9t)} ≤ k!2^k(9k/(2e))^k ≤ 9^kk!². So t ↦ e^{−1/t}1_{t>0} has finite norm for ϱ² < 1/9.
By (G1) and scaling there is a non-negative ϑ ∈ C_c^∞ with support [−0.2,0.2], integral 1 and finite norm for some ϱ_*. Take χ = ϑ * 1_{[0,1]}; then sup|χ^{(k)}| ≤ sup|ϑ^{(k)}|. ∎

---

## 5. One step in the time coordinate

Fix ς and write Y, W, w⁰, m, K, k for Y_ς, W_ς, w⁰_ς, m_ς, K_ς, k_ς. Let X ≥ 0 be so large that ζ := e^{−κX} ≤ c₁/4, with c₁ from (3.9), where we also assume c₁ ≤ min(ρ₀, c₀) and c₁ so small that the power series in Y used below converge. We work on [X, X+20]; δ is small enough to have e^{25κ} ≤ 2. On the complex 2-neighbourhood of [X−1, X+20] we have |e^{−κx}| ≤ 2ζ, hence by Lemma 4, (3.4) and (3.9)

|Y| ≤ Cζ, |Y|^{−1} ≤ C/ζ, |Y'| ≤ Cκζ, |Y'|^{−1} ≤ C/(κζ), |W| ≤ Cκζ, |θ| ≤ Cζ, |a₁| ≤ Cκζ, |a₁|^{−1} ≤ C/(κζ), (5.1)

and the same for Y_{−ς}, W_{−ς}. By (G5) the norms ‖·‖_{[X−1,X+20],ϱ}, ϱ ≤ 1, of these functions have the same bounds.

**Orbits.** Let φ = φ₀ + φ₁, and consider points of the plane with first coordinate y = Y(x) and second coordinate q = W(x) + r. We call x the *position* and r the *deviation*. Let I be an interval and let x_n(x) = x + n + ξ_n(x) and r_n(x), x ∈ I, be the position and the deviation of a family of points. The images under 𝔽_{ς,φ} have, by (2.2) and (3.5),

s_n = r_n + φ₁(Y(x_n)), q' = W(x_n) + φ₀(Y(x_n)) + s_n = W(x_n+1) + s_n,
y' = Y(x_n) + k(W(x_n+1) + s_n) = Y(x_n+1) + h_n, h_n = k(W(x_n+1) + s_n) − k(W(x_n+1)), (5.2)
Y(x_{n+1}) = Y(x_n+1) + h_n, ξ_{n+1} = ξ_n + η_n, r_{n+1} = W(x_n+1) + s_n − W(x_{n+1}).

Put also

J_n = ∫_{Y(x_n+1)}^{Y(x_{n+1})} [w⁰(z) − K(z − Y(x_n))] dz. (5.3)

**Lemma 5.** There is an absolute c > 0 with the following property. Let I ⊂ [X, X+5], 0 ≤ n ≤ 14, ϱ ≤ 1, and let all norms be ‖·‖_{I,ϱ}. If ‖ξ_n‖ ≤ 1/16 and ‖s_n‖ ≤ cκζ, then x_{n+1} is well defined by (5.2) and

‖h_n‖ ≤ C‖s_n‖, ‖η_n‖ ≤ C‖s_n‖/(κζ) ≤ 1/16, ‖r_{n+1}‖ ≤ C‖s_n‖, ‖J_n‖ ≤ C‖s_n‖². (5.4)

*Proof.* By (G5) and (5.1), ‖W(x_n+1)‖ ≤ Cκζ, ‖Y(x_n+1)‖ ≤ Cζ, ‖Y(x_n+1)^{−1}‖ ≤ C/ζ. Since k is analytic with coefficients bounded by C, the remark after (G1) gives ‖h_n‖ ≤ C‖s_n‖. Put y₁ = Y(x_n+1). Write 𝒴_ς^{−1}(y) = yω(y) with ω analytic and non-zero near 0; then −κx = log y + log ω(y) for y = Y(x), so (5.2) says
η_n = −κ^{−1}[log(1 + h_n/y₁) + log ω(y₁+h_n) − log ω(y₁)].
As ‖h_n/y₁‖ ≤ C‖s_n‖/ζ ≤ 1/4, this defines η_n, and ‖η_n‖ ≤ (C/κ)(‖h_n‖/ζ + ‖h_n‖) ≤ C‖s_n‖/(κζ). By (G5), ‖W(x_n+1+η_n) − W(x_n+1)‖ ≤ Cκζ‖η_n‖ ≤ C‖s_n‖, which gives the bound for r_{n+1}. In (5.3) put z = y₁ + th_n. The integrand vanishes at t = 0, because w⁰(y₁) = W(x_n+1) = K(Y(x_n+1) − Y(x_n)). Since w⁰ and K are analytic with bounded coefficients near 0, the remark after (G1)
shows that the integrand has norm at most C‖h_n‖ for every t ∈ [0,1], and J_n = h_n∫₀¹(…)dt. ∎

**Lemma 6 (potentials along orbits).** Let V₁' = φ₁. Let E ∈ C^∞(I) satisfy E' = r₀Y'(x_0)x_0' for the initial family (n = 0), and put
𝖤_n(x) = E(x) + Σ_{i<n}[V₁(Y(x_i(x))) − J_i(x)]. (5.5)
Then ∂_x𝖤_n = r_n·∂_x[Y(x_n)] for every n for which the orbit is defined.

*Proof.* Write y = Y(x_n), y₁ = Y(x_n+1), y' = Y(x_{n+1}) and d for the differential in x. The integrand in (5.3) vanishes at z = y₁, and at z = y' it equals W(x_{n+1}) − (W(x_n+1) + s_n) = −r_{n+1}. Hence
dJ_n = −r_{n+1}dy' + (∫_{y₁}^{y'}K'(z−y)dz)dy = −r_{n+1}dy' + (K(y'−y) − K(y₁−y))dy = −r_{n+1}dy' + s_ndy.
So d(𝖤_{n+1} − 𝖤_n) = φ₁(y)dy + r_{n+1}dy' − s_ndy = r_{n+1}dy' − r_ndy. The claim follows by induction. ∎

**Windows.** Let e > 0 and ϱ ≤ 1. We say that a function r ∈ C^∞([X,X+3]) satisfies the *window condition* 𝖶(X,ϱ,e) if, with E(x) = ∫_X^x rY'dt,

(i) ‖E'‖_{[X,X+3],ϱ} = ‖rY'‖_{[X,X+3],ϱ} ≤ e;
(ii) E(x+1+η(x)) = E(x) − J(x) whenever x and x+1+η(x) both lie in [X,X+3], where η = η₀ and J = J₀ are computed from (5.2), (5.3) with ξ₀ = 0, r₀ = r and φ₁ = 0.

Differentiating (ii) and comparing with Lemma 6 (n = 1) we see that (ii) implies r(x+1+η(x)) = r₁(x), that is, the curve {(Y(x), W(x)+r(x))} is invariant under 𝔽_{ς,φ₀} as far as it goes. Condition (ii) says in addition that no constant appears in the relation between the potentials; this is the exactness of the map, and it is what removes the zero Fourier mode.

---

## 6. One correction stage

Put Ỹ = Y_{−ς}, W̃ = W_{−ς}, K̃ = K_{−ς}, k̃ = k_{−ς}, m̃ = m_{−ς}, w̃⁰ = w⁰_{−ς}. Recall ψ, θ, a₁ from (3.7).

**Lemma 7 (stage lemma).** There are absolute constants p ∈ ℕ, C_* ≥ 1 and c > 0 with the following property. Let δ be small, ζ = e^{−κX} ≤ c, ϱ ∈ [ϱ_*/2, ϱ_*], 0 < Δ ≤ ϱ_*/4, ζ ≤ cΔ, and Λ := (κζΔ)^{−1}. Let r satisfy 𝖶(X,ϱ,e) with e ≤ cΛ^{−p}. Then there is a real function b̂ ∈ C_c^∞(ℝ) with supp b̂ ⊂ [X+5.8, X+7.2] and ‖b̂'‖_{ℝ,ϱ} ≤ Ce/(κζ) such that the following holds.

(a) Let b(Ỹ(s)) = b̂(s). Then w̃ = w̃⁰ + b' is a decreasing curve of type −ς; let N be its map and φ the function that it defines by (2.6). Then φ₁ = φ − φ₀ is supported in Ỹ([X+4.8, X+7.2]) ⊂ Y([X+4.7, X+7.3]), and ‖φ₁∘Y‖_{[X,X+20],ϱ−Δ/4} ≤ Λ^pe.

(b) For x ∈ I' := [X+0.3, X+2.7] let x₀(x) = x, r₀ = r, and let x_n, r_n (n ≤ 13) be the positions and deviations of the images under 𝔽_{ς,φ}. Then ‖x_n − x − n‖_{I',ϱ−Δ/2} + ‖r_n‖_{I',ϱ−Δ/2} ≤ Λ^pe.

(c) The points of (b) with positions in [X+10, X+13] form a graph {(Y(x̄), W(x̄) + r̄(x̄))}, x̄ ∈ [X+10,X+13], and r̄ satisfies 𝖶(X+10, ϱ−Δ, e') with

e' = C_*(ζΔ^{−4} + Λ^pe)e. (6.1)

*Proof.* Put ϱ_i = ϱ − iΔ/16, i = 0,…,16, so ϱ_i² − ϱ_{i+1}² ≥ ϱ_*Δ/32. "O₂" denotes functions whose norm, in the space under consideration, is at most Λ^pe² (p absolute, growing from line to line finitely many times), and the smallness of c in e ≤ cΛ^{−p} is used without comment to ensure that quantities bounded by Λ^pe are as small as the lemmas above require. I = [X,X+3].

*Step 1: definition of b̂.* E is the function of 𝖶(X,ϱ,e), so ‖E‖_{I,ϱ} ≤ 4e. By (3.9) a₁ has constant sign on [X,X+20]. Define

b̂'(s+5) = χ(s−X−1)(E(s)+c_E)/a₁(s+4), c_E = −∫χ(s−X−1)E(s)a₁(s+4)^{−1}ds / ∫χ(s−X−1)a₁(s+4)^{−1}ds. (6.2)

Here s runs over [X+0.8, X+2.2] ⊂ I, and b̂' = 0 elsewhere. Since χ ≥ 0 and a₁ has constant sign, |c_E| ≤ sup|E| ≤ 4e. By the choice of c_E the integral of b̂' vanishes, so b̂(s) = ∫_{−∞}^s b̂' has compact support, supp b̂ ⊂ [X+5.8,X+7.2]. By (G1), (G7), (5.1): ‖b̂'‖_{ℝ,ϱ₀} ≤ Ce/(κζ), and ‖b̂‖_{ℝ,ϱ₀} ≤ Ce/(κζ).

*Step 2: the leaving curve.* Let β(s) = b'(Ỹ(s)) = b̂'(s)/Ỹ'(s); ‖β‖_{ℝ,ϱ₀} ≤ Ce/(κζ)². The curve w̃ has the value W̃(s) + β(s) at the point Ỹ(s). Define N^{−1}(Ỹ(s)) := Ỹ(s) − k̃(W̃(s)+β(s)), as (2.6) requires. For β = 0 this is Ỹ(s−1) by (3.5). As in the proof of Lemma 5 we can write
N^{−1}(Ỹ(s)) = Ỹ(s−1+ν(s)), ‖ν‖_{ℝ,ϱ₀} ≤ C‖β‖/(κζ) ≤ Ce/(κζ)³, ν = 0 outside supp b̂'. (6.3)
So s ↦ s−1+ν(s) is an increasing diffeomorphism; N is well defined, increasing and N(y) < y. By (G4) its inverse is s' ↦ s'+1+ν̃(s') with ‖ν̃‖_{ℝ,ϱ₁} ≤ Ce/(κζ)³ and supp ν̃ ⊂ [X+4.8,X+6.2], because the diffeomorphism is a translation by −1 outside [X+5.8,X+7.2]. So N(Ỹ(s')) = Ỹ(s'+1+ν̃(s')).
(G4 is applied on long intervals; ν vanishes near their ends.)

*Step 3: the potential V₁.* Let V' = φ, V₀' = φ₀. Apply (2.8), with −ς in place of ς, to the pairs (w̃,φ) and (w̃⁰,φ₀), with potentials 𝒲̃⁰ + b and 𝒲̃⁰. Subtraction shows that

V₁(y) := b(N(y)) − b(y) + ∫_{m̃(y)}^{N(y)} [w̃⁰(z) − K̃(z−y)]dz (6.4)

satisfies V₁' = φ₁. For y = Ỹ(s') with s' outside [X+4.8,X+7.2] all terms vanish. So V₁ and φ₁ are supported in Ỹ([X+4.8,X+7.2]). As |θ| ≤ Cζ ≤ 0.1, this set lies in Y([X+4.7,X+7.3]). The integrand in (6.4) vanishes at z = m̃(y), so the integral has norm at most C‖Ỹ(s'+1+ν̃) − Ỹ(s'+1)‖² ≤ C(ζ‖ν̃‖)² = O₂ by (G5) in ‖·‖_{ℝ,ϱ₁}. By (G3'),
‖b̂(s'+1+ν̃) − b̂(s'+1)‖_{ℝ,ϱ₂} ≤ ‖ν̃‖_{ℝ,ϱ₂}‖b̂'‖_{ℝ,ϱ₁} = O₂. Hence

v₁(s') := V₁(Ỹ(s')) = b̂(s'+1) − b̂(s') + g₁(s'), ‖g₁‖_{ℝ,ϱ₂} = O₂, ‖v₁‖_{ℝ,ϱ₂} ≤ Ce/(κζ). (6.5)

By (G2) ‖v₁'‖_{ℝ,ϱ₃} ≤ CΔ^{−2}e/(κζ), so φ₁∘Ỹ = v₁'/Ỹ' has norm ≤ CΔ^{−2}e/(κζ)² for ϱ₃. Since Y = Ỹ∘ψ, ψ = x + θ and ‖θ‖ ≤ Cζ ≤ ϱ₃² − ϱ₄² (this is where ζ ≤ cΔ is used), (G3) gives

‖φ₁∘Y‖_{[X,X+20],ϱ₄} ≤ CΔ^{−2}e/(κζ)², V₁∘Y = v₁∘ψ. (6.6)

This proves (a).

*Step 4: orbits.* Let all norms be ‖·‖_{I',ϱ₅}. We have ‖r₀‖ ≤ ‖E'‖‖1/Y'‖ ≤ Ce/(κζ). As long as ‖ξ_n‖ ≤ ϱ₄² − ϱ₅², (G3) and (6.6) give ‖φ₁(Y(x_n))‖ ≤ CΔ^{−2}e/(κζ)². By Lemma 5 and induction, for n ≤ 13,

‖r_n‖ + ‖s_n‖ ≤ CΔ^{−2}e/(κζ)², ‖ξ_n‖ ≤ CΔ^{−2}e/(κζ)³, ‖J_n‖ = O₂. (6.7)

This proves (b).

*Step 5: the potential after the stage.* Let 𝖤_n be as in (5.5), and let 8 ≤ n ≤ 13. By (G3') and (6.6), V₁(Y(x_i)) − V₁(Y(x+i)) = O₂, because (V₁∘Y)' = (φ₁∘Y)Y'. So, in ‖·‖_{I',ϱ₅},

𝖤_n(x) = E(x) + Σ_{0≤i<n} v₁(ψ(x+i)) + O₂ = E(x) + Σ_{i∈ℤ} v₁(ψ(x+i)) + O₂. (6.8)

The second equality holds because v₁(ψ(x+i)) ≠ 0 forces x+i ∈ [X+4.7,X+7.3], hence 2 ≤ i ≤ 7 for x ∈ I'. (Terms with x+i outside [X−1,X+20] are read as 0.) Now insert (6.5). By (G3), Σ_ig₁(ψ(x+i)) = O₂. In the sum of b̂(ψ(x+i)) we shift the index by one, and ψ(x+i+1) = ψ(x+i) + 1 + a₁(x+i):

Σ_i[b̂(ψ(x+i)+1) − b̂(ψ(x+i))] = −Σ_i[b̂(ψ(x+i)+1+a₁(x+i)) − b̂(ψ(x+i)+1)] = −Σ_i a₁(x+i)b̂'(x+i+1) − 𝖫(x), (6.9)
𝖫(x) = Σ_i a₁(x+i)∫₀¹[b̂'(x+i+1+θ(x+i)+ta₁(x+i)) − b̂'(x+i+1)]dt.

At most six terms are non-zero. Since ‖θ + ta₁‖ ≤ Cζ ≤ ϱ₄² − ϱ₅², (G3') and (G2) give

‖𝖫‖_{I',ϱ₅} ≤ C·κζ·ζ·‖b̂''‖_{ℝ,ϱ₄} ≤ Cκζ²Δ^{−2}‖b̂'‖_{ℝ,ϱ₀} ≤ CζΔ^{−2}e. (6.10)

In the main term we put i = m+4 and use (6.2) with s = x+m; the factor a₁(x+m+4) cancels:

−Σ_i a₁(x+i)b̂'(x+i+1) = −Σ_m χ(x+m−X−1)(E(x+m)+c_E) = −E(x) − c_E − Σ_m χ(x+m−X−1)(E(x+m) − E(x)). (6.11)

For x ∈ I' only m ∈ {−1,0,1} contribute. If x and x+1 lie in I', then 𝖶(ii) gives E(x+1) − E(x) = −(E(x+1+η) − E(x+1)) − J, where η, J are the functions of 𝖶(ii); by Lemma 5 (with φ₁ = 0) and (G3') this is O₂ on {x ∈ I' : x+1 ∈ I'}. The case m = 1 of the last sum in (6.11) is therefore O₂ (χ(x+1−X−1) ≠ 0 only if x+1 ∈ [X+0.8,X+2.2]), and the case m = −1 is
the same statement at the point x−1. Altogether

𝖤_n(x) = −c_E − 𝖫(x) + O₂ on I', in ‖·‖_{I',ϱ₅}, for 8 ≤ n ≤ 13. (6.12)

*Step 6: the new window.* Let Ī = [X+10,X+13] and I'₀ = [X+0.4,X+2.6]. By (6.7) each x_n, 8 ≤ n ≤ 13, is an increasing diffeomorphism of I' onto its image, and x_n(x) − x − n is as small as we like. For x̄ ∈ Ī choose n ∈ {8,…,13} and x ∈ I'₀ with x_n(x) = x̄, and define Ē(x̄) = 𝖤_n(x), r̄(x̄) = r_n(x).
For x̄ ∈ Ī₁ = [X+10,X+11.5] we can take n = 9, for x̄ ∈ Ī₂ = [X+11.5,X+13] we can take n = 11, and by (G4) then x = x̄ − n + ξ̌_n(x̄) with ‖ξ̌_n‖_{Ī_i,ϱ₆} ≤ ‖ξ_n‖_{I',ϱ₅}.

The definitions do not depend on the choice of n and x. Let x_n(x) = x̄ = x_{n+l}(x^♭) with l ≥ 1 and x, x^♭ ∈ I'₀. Positions grow by 1 + (small) in each step, so x_l(x^♭) is as close to x as we like. Hence x^♯ := x_l(x^♭) ∈ I', and the positions x_i(x^♭), i ≤ l, lie in I and below X+4.7, where φ₁ = 0. By 𝖶(ii), applied l times, and its consequence stated after the definition of 𝖶, the l-th image of the point with position x^♭ is the point of the initial curve with position x^♯. So x_n(x^♯) = x_{n+l}(x^♭) = x_n(x), hence x^♯ = x, r_{n+l}(x^♭) = r_n(x) and
𝖤_{n+l}(x^♭) = E(x^♭) − Σ_{i<l}J_i(x^♭) + Σ_{l≤i<n+l}[V₁(Y(x_i(x^♭))) − J_i(x^♭)] = E(x) + Σ_{i<n}[V₁(Y(x_i(x))) − J_i(x)] = 𝖤_n(x).
So r̄ and Ē are well defined and C^∞ on Ī; near X+11.5 both n = 9 and n = 11 are possible, so they are C^∞ there too. By Lemma 6, Ē'(x̄) = r̄(x̄)Y'(x̄). From (6.12), (6.10), (G3) and (G2),

‖Ē'‖_{Ī,ϱ₈} ≤ Σ_{i=1,2}‖(Ē + c_E)'‖_{Ī_i,ϱ₈} ≤ CΔ^{−2}(ζΔ^{−2}e + Λ^pe²) ≤ C_*(ζΔ^{−4} + Λ^pe)e. (6.13)

This is 𝖶(i) for r̄ with the radius ϱ₈ ≥ ϱ − Δ. For 𝖶(ii) let x̄ and x̄+1+η̄(x̄) be in Ī, where η̄, J̄ are computed from r̄ with φ₁ = 0. Then x̄ ≤ X+12.1, and we can write x̄ = x_n(x) with n ∈ {9,10} and x ∈ I'₀. As φ₁ = 0 at positions ≥ X+10, we have x̄+1+η̄(x̄) = x_{n+1}(x), and Ē(x̄+1+η̄(x̄)) = 𝖤_{n+1}(x) = 𝖤_n(x) − J_n(x) = Ē(x̄) − J̄(x̄). A different normalisation of the potential (E is required to vanish at the left end point) does not matter in 𝖶(ii).
Finally x_n is increasing, so the points form a graph over Ī. ∎

**Remark.** The stage works for every right-hand side E; the only loss is the factor Δ^{−4} from four derivatives, and it is compensated by ζ. The reason is visible in (6.9): after the leaving curve is prescribed, the arriving curve only feels the difference of two almost equal translations, whose ratio to one derivative is the small function a₁, and a₁ can be divided out because the correction sits at one place.

---

## 7. Closing one separatrix

Let p, C_* be the constants of Lemma 7 and N₀ := 8p + 10. (Lemma 7 remains true if p is increased, since Λ ≥ 1.)

**Lemma 8.** Let ς = ±, let δ be small, let X₀ satisfy ζ₀ := e^{−κX₀} ∈ (λδ⁶, δ⁶], and let r₀ satisfy 𝖶(X₀, ϱ_*, e₀) with e₀ ≤ δ^{N₀}. Then there are functions φ₁, b, r̂ on (0, π/4], (0, π/4] and (0, Y_ς(X₀)], respectively, of class C^∞, such that φ₁ and b vanish for y ≥ 2δ⁶, and

(a) w̃ = w⁰_{−ς} + b' is a decreasing curve of type −ς for φ = φ₀ + φ₁ (near 0, on (0,c₀]);
(b) w = w⁰_ς + r̂ is a decreasing curve of type ς for φ, it is the initial curve at positions in [X₀,X₀+3], and |r̂| ≤ ½|w⁰_ς|, so w < 0;
(c) φ₁, b', r̂ and all their derivatives tend to 0 as y → 0, faster than every power of y; and for every k there are C_k, δ(k) with sup_{y}(|∂^kφ₁| + |∂^kb'| + |∂^kr̂|) ≤ C_kδ^{−8(k+p)}e₀ for δ ≤ δ(k).

*Proof.* Put, for j ≥ 0,

X_j = X₀ + 10j, ζ_j = e^{−κX_j} ≤ δ⁶e^{−10κj}, Δ_j = (ϱ_*/8)κ(1+κj)^{−2}, ϱ_{j+1} = ϱ_j − Δ_j, ϱ₀ = ϱ_*, e_j = e₀δ^je^{−κj(j−1)}, Λ_j = (κζ_jΔ_j)^{−1}. (7.1)

Since Σ_jκ(1+κj)^{−2} ≤ κ + ∫₀^∞(1+t)^{−2}dt ≤ 2, we have ϱ_j ≥ 3ϱ_*/4. We claim that Lemma 7 can be applied successively at X_j with (ϱ_j, Δ_j, e_j), and gives 𝖶(X_{j+1}, ϱ_{j+1}, e_{j+1}). We have to check three inequalities for every j ≥ 0.

1. ζ_j ≤ cΔ_j: ζ_j/Δ_j ≤ Cδ⁵(1+κj)²e^{−10κj} ≤ Cδ⁵.
2. e_j ≤ cΛ_j^{−p}: as ζ_j ≥ λδ⁶e^{−10κj}, Λ_j ≤ Cδ^{−8}(1+κj)²e^{10κj} ≤ Cδ^{−8}e^{12κj}. Put p' = p+1. Then Λ_j^pe_j ≤ Λ_j^{p'}e_j ≤ C_pδ^{−8p'}e^{12p'κj}e₀δ^j ≤ C_pδ^{N₀−8p'}(δe^{12p'κ})^j = C_pδ²·(δe^{12p'κ})^j. (7.2)
3. C_*(ζ_jΔ_j^{−4} + Λ_j^pe_j) ≤ δe^{−2κj}, so that the number e' of (6.1) is at most δe^{−2κj}e_j = e_{j+1}: the first term is at most C δ⁶κ^{−4}(1+κj)⁸e^{−10κj} ≤ Cδ²e^{−2κj}, because (1+t)⁸e^{−8t} is bounded; the second is at most C_pδ²(δe^{12p'κ})^j ≤ C_pδ²e^{−2κj} if δe^{(12p'+2)κ} ≤ 1.

All three hold for δ small, depending on absolute constants only (p is absolute).

*The functions.* Let b̂_j be the function of Lemma 7 at stage j, with support in [X_j+5.8, X_j+7.2], b̂ = Σ_jb̂_j and b(Y_{−ς}(s)) = b̂(s). The supports are disjoint. The constructions of Steps 2 and 3 of the proof of Lemma 7 are local: the position shift ν(s) in (6.3) depends only on b̂'(s), and φ₁ at the position s' depends only on b̂ near s' and near the position s'+1+ν̃(s') of its image. So w̃ = w⁰_{−ς} + b' has the
map N given by s−1+Σ_jν_j(s) ↦ s, it defines φ = φ₀ + φ₁ by (2.6), and φ₁ = Σ_jφ₁^{(j)}, where φ₁^{(j)} is the function of stage j; at the time coordinate of type ς it is supported in [X_j+4.7, X_j+7.3]. This proves (a). All supports lie in y ≤ Y(X₀+4) ≤ 2δ⁶.

*The arriving curve.* Start with the initial curve at positions [X₀,X₀+3]. By induction, the points of the arriving curve for φ at positions in [X_j+0.4, X_j+13] are those described by Lemma 7(b),(c) for stage j: the functions φ₁^{(i)}, i < j, vanish at positions ≥ X_j−2.7, and those with i > j vanish at positions ≤ X_j+14.7, so in this range φ = φ₀ + φ₁^{(j)}. These ranges cover [X₀+0.4,∞) and consecutive descriptions agree on
the overlaps [X_{j+1}+0.4, X_{j+1}+3], where both give the curve of the window X_{j+1}. So we obtain a function r̂ on (0,Y(X₀)], C^∞, and the map M (position of a point ↦ position of its image) is increasing because each x_n is. Since φ = w(M) − w and w(y) = K_ς(y − M^{−1}(y)) hold by (2.2), this proves (b), except for the last statement. At positions in the range of stage j, |r̂| ≤ Λ_j^pe_j by Lemma 7(b), and Λ_j^pe_j ≤ C_pδ²Λ_j^{−1} ≤ C_pδ²κζ_j by (7.2), while |w⁰_ς(y)| ≥ cκy ≥ cκζ_j there, because w⁰_ς(y) = −κy(1 + O(y+κ)).

*Estimates.* On the range of stage j, Lemma 7 together with (G3), (G4) and (5.1) shows that, as functions of the position x in intervals of length ≤ 2, φ₁, b' and r̂ have norm at most CΛ_j^pe_j with a radius ≥ ϱ_*/2 (b' = b̂'/Y'_{−ς} in the coordinate of type −ς; the change between the two coordinates is x + θ(x)). So their x-derivatives of order ≤ k are at most C_kΛ_j^pe_j. Since d/dy = (1/Y')d/dx and 1/Y' and its x-derivatives are at most C_k/(κζ_j),
the y-derivatives of order k are at most C_k(κζ_j)^{−k}Λ_j^pe_j ≤ C_kΛ_j^{k+p}e_j ≤ C_kδ^{−8(k+p)}e^{12(k+p)κj}e₀δ^je^{−κj(j−1)}. (At positions in [X₀,X₀+3] the bound for r̂ is simply 𝖶(i): |∂_y^kr̂| ≤ C_k(κζ₀)^{−k−1}e₀.) For fixed δ and k this tends to 0 as j → ∞ faster than every power of ζ_j ≍ y, because of the factor e^{−κj²}. If δe^{12(k+p)κ} ≤ 1, it is at most C_kδ^{−8(k+p)}e₀ for all j. ∎

---

## 8. The unperturbed separatrix is almost closed

In this section φ = φ₀ and ς is fixed. We scale q = δP and write

𝔽̂(y,P) = (y + k_ς(δP'), P'), P' = P + δ sin 4y. (8.1)

𝔽̂ is analytic in (y,P,δ) for |Im y| < 1, |P| < 3, |δ| < δ₁, it commutes with y ↦ y + π/2, and it has the fixed points z_s = (π/2,0) and (0,0). Put h₀(y,P) = P²/2 + (cos 4y)/4. Its Hamiltonian vector field is X_{h₀} = (∂_Ph₀, −∂_yh₀) = (P, sin 4y), and 𝔽̂ = id + δX_{h₀} + O(δ²). Note

h₀(y,P) − 1/4 = ½(P² − sin² 2y). (8.2)

**Lemma 9.** For every N ≥ 0 there are functions h₁,…,h_N, analytic in |Im y| < 1/2, |P| < 5/2 and π/2-periodic in y, such that H_N = Σ_{i≤N}δ^ih_i satisfies |H_N∘𝔽̂ − H_N| ≤ C_Nδ^{N+2} for |Im y| ≤ 1/4, |P| ≤ 2, 0 < δ ≤ δ_N.

*Proof.* Let Φ_i be the time-δ map of the vector field of H_i = Σ_{l≤i}δ^lh_l. We construct the h_i such that 𝔽̂ − Φ_i = O(δ^{i+2}) on a complex neighbourhood of {|Im y| ≤ 1/4 + (N−i)/(8N+8), |P| ≤ 2 + (N−i)/(4N+4)} (slightly shrinking domains; all functions are analytic in (y,P,δ) there). For i = 0 this holds. Let it hold for i, and write 𝔽̂ = Φ_i + δ^{i+2}𝐞 + O(δ^{i+3}) with an analytic vector function
𝐞 = (𝐞^y,𝐞^P), π/2-periodic in y. Then Ψ := Φ_i^{−1}∘𝔽̂ = id + δ^{i+2}𝐞 + O(δ^{i+3}).

For real δ consider the 1-form α = P dy on the cylinder (ℝ/(π/2)ℤ) × (−2,2). The map 𝔽̂ is the composition of (y,P) ↦ (y, P + δ sin 4y), which changes α by δ sin 4y dy = d(−δ(cos 4y)/4), and of (y,P) ↦ (y + k_ς(δP), P), which changes α by P d(k_ς(δP)) = d(a function of P). So 𝔽̂*α − α is exact on the cylinder. The same is true for Φ_i, a Hamiltonian flow with a single-valued Hamiltonian, hence for Ψ. Therefore the integral of Ψ*α − α
over each loop {P = const} vanishes for all small δ, and dΨ*α = dα. Expanding in δ, the coefficient of δ^{i+2} of Ψ*α − α, which is the Lie derivative 𝓛_𝐞α = d(P𝐞^y) + 𝐞^Pdy − 𝐞^ydP, is closed and has vanishing periods. So 𝐞^Pdy − 𝐞^ydP = −dh with a single-valued analytic function h on the cylinder, i.e. 𝐞 = X_h. Put h_{i+1} = h, extended analytically to the complex domain. Adding δ^{i+1}h_{i+1} to the Hamiltonian changes the time-δ map by
δ·δ^{i+1}X_h + O(δ^{i+3}). Hence 𝔽̂ − Φ_{i+1} = O(δ^{i+3}).

Finally H_N∘Φ_N = H_N, so H_N∘𝔽̂ − H_N = H_N∘𝔽̂ − H_N∘Φ_N = O(δ^{N+2}). ∎

Put D_N = H_N∘𝔽̂ − H_N. It vanishes at the fixed points z_s and (0,0). By the Schwarz lemma, applied on complex balls of radius 1/4 around these points,

|D_N(z)| ≤ C_Nδ^{N+2}|z − z_*| for |z − z_*| ≤ 1/4, z_* ∈ {z_s, (0,0)}. (8.3)

**Lemma 10 (transit).** There are absolute constants ρ₁, c₂ > 0, ρ₁ ≤ c₁/8, such that for small δ there is a real-analytic function w_in < 0 on [ρ₁/4, π/2) with the following properties.

(a) w_in is a decreasing curve of type ς for φ₀, with map M_in, and M_in^{−n}(y) → π/2 as n → ∞. For 0 < v ≤ ρ₁ we have w_in(π/2 − v) = −K_{−ς}(v − m_ς(v)).
(b) w_in extends analytically to the complex c₂-neighbourhood of [ρ₁/4, π/2 − 3ρ₁/4], and |w_in(y) + δ sin 2y| ≤ Cδ² there.
(c) For every N, |w_in − w⁰_ς| ≤ C_Nδ^N on the complex c₂-neighbourhood of [ρ₁/4, ρ₁] if δ ≤ δ_N.
(d) Let V₀(y) = ∫₀^yφ₀ = δ²(1 − cos 4y)/4 and Ŵ(y) = −∫_y^{π/2}w_in. Then V₀(y) = Ŵ(M_in(y)) − Ŵ(y) − 𝒦_ς(M_in(y) − y).

*Proof.* *Step 1: the leaving curve of z_s.* For |ζ| ≤ ρ₀ put z(ζ) = (π/2 − 𝒴_ς(ζ), δ^{−1}K_ς(𝒴_ς(λζ) − 𝒴_ς(ζ))). Then 𝔽̂(z(λζ)) = z(ζ). Indeed, let y₋, y, y₊ be the first coordinates of z(λ²ζ), z(λζ), z(ζ). The second coordinate of z(λζ), multiplied by δ, is K_ς(y − y₋), that of z(ζ) is K_ς(y₊ − y), and by (3.1)
K_ς(y₊−y) − K_ς(y−y₋) = K_ς(𝒴_ς(λζ) − 𝒴_ς(ζ)) − K_ς(𝒴_ς(λ²ζ) − 𝒴_ς(λζ)) = −φ₀(𝒴_ς(λζ)) = φ₀(π/2 − 𝒴_ς(λζ)) = φ₀(y).
Moreover |z(ζ) − z_s| ≤ C|ζ|. With v = 𝒴_ς(ζ) the second coordinate times δ is K_ς(m_ς(v) − v) = −K_{−ς}(v − m_ς(v)), which is the formula in (a).

*Step 2: values of H_N.* By (8.3), H_N(z(ζ)) − H_N(z_s) = Σ_{n≥1}D_N(z(λ^nζ)) = O_N(δ^{N+2}Σλ^n|ζ|) = O_N(δ^{N+1}|ζ|). For N = 0, (8.2) gives |P² − sin² 2y| ≤ Cδ|ζ| at z(ζ). Also P = −(κ/δ)ζ(1 + O(|ζ|+κ)) and sin 2y = sin 2𝒴_ς(ζ) = 2ζ(1 + O(|ζ|)), κ/δ = 2 + O(δ²). So for |ζ| ≤ ρ₁, ρ₁ a small absolute constant, |P + sin 2y| ≤ ½|sin 2y|, hence |P − sin 2y| ≥ |sin 2y| and
|P + sin 2y| ≤ Cδ at z(ζ), |ζ| ≤ ρ₁. (8.4)

*Step 3: continuation.* Let τ(y) = −½log tan y, so tan y = e^{−2τ}, dτ/dy = −1/sin 2y, and τ increases from −∞ to ∞ as y decreases from π/2 to 0. Fix a small absolute c₃ and put τ₃ = −½log tan(10^{−4}ρ₁),
𝒬 = {(y,P) : ½log ρ₁ − 3 ≤ Re τ(y) ≤ τ₃, |Im τ(y)| ≤ 4c₃, |P + sin 2y| ≤ c₄},
where c₃ is so small that y stays in |Im y| ≤ 1/8 with |sin 2y| ≥ c on 𝒬, and c₄ ≤ ½ inf|sin 2y|. Let x'₁ = κ^{−1}log ρ₁ and Z(x') = z(e^{κx'}) for Re x' ≤ x'₁, |Im x'| ≤ c₃/δ. Then Z(x'+1) = 𝔽̂(Z(x')). As 𝒴_ς is real on the real axis and tan(π/2 − v) = 1/tan v, on the *base* {x'₁ − 1/δ ≤ Re x' ≤ x'₁, |Im x'| ≤ c₃/δ}

τ(y(Z(x'))) = ½log tan 𝒴_ς(ζ) = ½κx' + ½log(tan 𝒴_ς(ζ)/ζ), ζ = e^{κx'}, (8.5)

where the last term is analytic in ζ, real for real ζ and O(|ζ|). Here |ζ| ≥ ρ₁e^{−κ/δ} ≥ ρ₁e^{−2}. So |Im τ| ≤ ½κc₃/δ + Cρ₁|arg ζ| ≤ 2c₃, and ½log ρ₁ − 1.1 ≤ Re τ ≤ ½log ρ₁ + 0.1, if ρ₁ is small.

Now iterate. Let n_T = ⌊(τ₃ − ½log ρ₁ − 1)/δ⌋. We claim that for x' in the base and 0 ≤ n ≤ n_T the points 𝔽̂^nZ(x') are in 𝒬, with |P + sin 2y| ≤ C₁δ. Suppose this holds up to n. By (8.3) for the start and by Lemma 9 (N = 0) for each step, |h₀ − 1/4| ≤ Cδ + nCδ² ≤ Cδ at the n-th point, with C independent of n ≤ n_T. By (8.2) and |P + sin 2y| ≤ c₄ we get |P − sin 2y| ≥ c and |P + sin 2y| ≤ C₁δ, with C₁ independent of n. The next point (y',P') satisfies
P' = P + O(δ), y' = y + k_ς(δP') = y + δP + O(δ²) = y − δ sin 2y + O(δ²), so

τ(y') = τ(y) + δ + O(δ²), |P' + sin 2y'| ≤ C₁δ + Cδ ≤ c₄. (8.6)

Hence |Im τ| ≤ 2c₃ + Cδ ≤ 3c₃ and Re τ ≤ ½log ρ₁ + 0.1 + (n+1)δ(1+Cδ) ≤ τ₃ − 0.8, so the next point is in 𝒬. This proves the claim. So Z extends analytically, by Z(x'+1) = 𝔽̂(Z(x')), to 𝒳 = {x'₁ − 1/δ ≤ Re x' ≤ x'₁ + n_T, |Im x'| ≤ c₃/δ}, with values in 𝒬, and τ̃(x') := τ(y(Z(x'))) satisfies τ̃(x'+1) − τ̃(x') = δ + δ²ℰ(x'), |ℰ| ≤ C.

*Step 4: the curve is a graph.* Let 𝒳' = {x'₁ − 1/(2δ) ≤ Re x' ≤ x'₁ + n_T − 1/(8δ), |Im x'| ≤ c₃/(2δ)}. On the part of 𝒳' in the base, (8.5) gives τ̃' = ½κ(1 + O(ρ₁)), so |τ̃'/δ − 1| ≤ 1/8 (ρ₁, δ small). The function ℰ is analytic and bounded by C on {x'₁ − 1/δ ≤ Re x' ≤ x'₁ + n_T − 1, |Im x'| ≤ c₃/δ}. If x'+1 ∈ 𝒳' and Re x' ≥ x'₁ − 1/(2δ) − 1, the disc of radius c/δ around x' lies in this domain (c absolute), so |ℰ'(x')| ≤ Cδ by Cauchy's estimate. A point of 𝒳' is reached from a point of 𝒳' in the base in at most C/δ steps x' ↦ x'+1, and each step changes τ̃' by δ²ℰ'(x') = O(δ³). Hence

|τ̃'(x')/δ − 1| ≤ 1/4 on 𝒳'. (8.7)

So u(x') = τ̃(x')/δ = x' + s(x'), |s'| ≤ 1/4, s real on ℝ. This map is injective on the convex set 𝒳'. Its image contains 𝒰' = {u : τ₄ ≤ δRe u ≤ τ₅, |Im u| ≤ c₃/(4δ)}, τ₄ = ½log ρ₁ − ¼, τ₅ = τ₃ − 1.7. To see this, note first that on the real axis τ̃ takes at the left end of 𝒳' the value ½log ρ₁ − ½ + O(ρ₁+δ) and at the right end, which is reached from a point of (x'₁−1, x'₁] in at least n_T − 1/(8δ) − 1 steps, a value ≥ ½log ρ₁ − 0.1 − δ + (n_T − 1/(8δ) − 1)δ(1−Cδ) ≥ τ₃ − 1.3, by (8.6). For u ∈ 𝒰'
let x'_∗ be the real solution of u(x'_∗) = Re u, and solve x' = u − s(x') by iteration from x'_∗: the map is a contraction with factor 1/4 of the disc |x' − x'_∗| ≤ 2|Im u| ≤ c₃/(2δ) into itself, and the disc lies in 𝒳' if c₃ ≤ 0.1, since |x' − x'_∗| ≤ |Im u| + ¼|x' − x'_∗|.

Therefore y is a univalent function of x' on the preimage, and the curve {Z(x')} is a graph P = P_in(y) with P_in analytic on {y : τ(y) ∈ δ𝒰'}, which contains a complex c₂-neighbourhood of [ρ₁/4, π/2 − 3ρ₁/4]: at y = π/2 − 3ρ₁/4, τ = ½log ρ₁ + ½log(3/4) + O(ρ₁) > τ₄, and at y = ρ₁/4, τ = −½log(ρ₁/4) + O(ρ₁) < τ₅. There |P_in + sin 2y| ≤ C₁δ. Put w_in = δP_in on this range
and use the formula of (a) for v ≤ ρ₁; both describe the same curve on the overlap. This gives (b). On the real axis τ̃ is increasing, so the first coordinate y decreases along the orbits and M_in, the map y(Z(x')) ↦ y(Z(x'+1)), is increasing with M_in(y) < y; by (2.2) w_in(y) = K_ς(y − M_in^{−1}(y)). For v ≤ ρ₁, w_in(π/2−v) = −K_{−ς}(v − m_ς(v)) < 0, and elsewhere w_in = −δ sin 2y + O(δ²) < 0. This proves (a).

*Step 5: comparison with the arriving curve of (0,0).* For |ζ| ≤ λρ₀ put z^♭(ζ) = (𝒴_ς(ζ), δ^{−1}K_ς(𝒴_ς(ζ) − 𝒴_ς(ζ/λ))), the point of {q = w⁰_ς(y)} with y = 𝒴_ς(ζ). By (3.1) 𝔽̂(z^♭(ζ)) = z^♭(λζ), and |z^♭(ζ)| ≤ C|ζ|. As in Step 2, H_N(z^♭(ζ)) − H_N(0,0) = −Σ_{n≥0}D_N(z^♭(λ^nζ)) = O_N(δ^{N+1}|ζ|), and P = −sin 2y + O(δ) at z^♭(ζ) for cρ₁ ≤ |ζ| ≤ 2ρ₁.
On the other hand H_N(Z(x')) − H_N(z_s) = O_N(δ^{N+1}) on 𝒳, by Step 2 and by adding at most C/δ increments D_N = O_N(δ^{N+2}). And H_N(0,0) = H_N(z_s), because H_N is π/2-periodic in y. So for y in the c₂-neighbourhood of [ρ₁/4,ρ₁] (c₂ decreased if necessary) the numbers P_in(y) and P^♭(y) = w⁰_ς(y)/δ satisfy |H_N(y,P_in(y)) − H_N(y,P^♭(y))| ≤ C_Nδ^{N+1}. On the
segment between them P = −sin 2y + O(δ) and ∂_PH_N = P + O_N(δ), so |∂_PH_N| ≥ c and |P_in − P^♭| ≤ C_Nδ^{N+1}. (For the mean value argument: the derivative of t ↦ H_N(y, P^♭ + t(P_in − P^♭)) is (P_in−P^♭)(−sin 2y + O_N(δ)).) This proves (c).

*Step 6.* By (2.8) the two sides of (d) differ by a constant. As y → π/2, M_in(y) → π/2, Ŵ(y), Ŵ(M_in(y)) and M_in(y) − y tend to 0, and V₀(π/2) = 0. So the constant is 0. ∎

**Lemma 11 (window condition).** Let X₀ = X_* + n₀, where e^{−κX_*} = ρ₁/2 and n₀ ∈ ℕ is chosen such that ζ₀ = e^{−κX₀} ∈ (λδ⁶,δ⁶]. For every N there are C_N, δ_N such that for δ ≤ δ_N the orbit of the curve {q = w_in(y)} under 𝔽_{ς,φ₀} is, at positions in [X₀,X₀+3], a graph {(Y_ς(x), W_ς(x)+r₀(x))} with r₀ satisfying 𝖶(X₀, ϱ_*, e₀), e₀ = C_Nδ^N.

*Proof.* *Start.* For x in the complex 2-neighbourhood of [X_*−1,X_*+4] the points Y(x) lie in the c₂-neighbourhood of [ρ₁/4,ρ₁] if ρ₁ and δ are small. Let r(x) = w_in(Y(x)) − W(x) and E(x) = Ŵ(Y(x)) − 𝒲⁰(Y(x)), 𝒲⁰(y) = ∫₀^yw⁰_ς. By Lemma 10(c), |E'| = |rY'| ≤ C_Nδ^{N} there, so ‖E'‖_{[X_*−1,X_*+4],1} ≤ ē := C_Nδ^N by (G5). For the stable curve (2.8) reads
V₀(y) = 𝒲⁰(m(y)) − 𝒲⁰(y) − 𝒦_ς(m(y)−y), with constant 0 (let y → 0). Subtract this from Lemma 10(d), at y = Y(x):
0 = E(x+1+η(x)) − E(x) + ∫_{m(y)}^{M_in(y)}[w⁰_ς(z) − K_ς(z−y)]dz = E(x+1+η(x)) − E(x) + J(x), (8.8)
with η, J from (5.2), (5.3) (n = 0, φ₁ = 0). So the exactness relation holds on [X_*−1,X_*+4].

*Propagation.* Let I = [X_*−½, X_*+3½], x₀(x) = x, and follow the orbits for n ≤ n₀+1 steps with φ₁ = 0. We have n₀ ≤ Cδ^{−1}log(1/δ) ≤ δ^{−2}. Let t = 1/(2n₀+4), ϱ^{(n)} = 1 − nt ≥ 1/2, ζ^{(n)} = e^{−κ(X_*+n)} ≥ ½δ⁶. We show by induction, with norms ‖·‖_n := ‖·‖_{I,ϱ^{(n)}},

‖r_n‖_n ≤ C₂ē/(κζ^{(n)}) ≤ Cēδ^{−7}, ‖ξ_n‖_n ≤ ēδ^{−18}. (8.9)

For n = 0 this is clear, by (5.1). Suppose it holds for all i ≤ n, and let ē ≤ δ^{30}. By Lemma 5 (with X_*+i−1 in place of X, and with the family of positions (x+i)+ξ_i), for i ≤ n,
‖J_i‖_i ≤ Cē²δ^{−14}, ‖η_i‖_i ≤ C‖r_i‖_i/(κζ^{(i)}) ≤ Cēδ^{−14} ≤ ēδ^{−15}.
The number of terms is at most n₀+2 ≤ 2δ^{−2}, and t ≥ δ³. So ‖ξ_{n+1}‖_{n+1} ≤ Σ_{i≤n}‖η_i‖_i ≤ 2ēδ^{−17} ≤ ēδ^{−18}, and by (G2), with loss at least t in the radius, ‖ξ_{n+1}'‖_{n+1} ≤ 2δ^{−2}·δ^{−6}·ēδ^{−15} ≤ 1/4 and ‖Σ_{i≤n}J_i'‖_{n+1} ≤ 2δ^{−2}·δ^{−6}·Cē²δ^{−14} ≤ ē.
By Lemma 6, r_{n+1} = ∂_x𝖤_{n+1}/(Y'(x_{n+1})(1+ξ_{n+1}')) with ∂_x𝖤_{n+1} = E' − Σ_{i≤n}J_i', whose norm is at most 2ē. With (5.1) and (G5) this gives ‖r_{n+1}‖_{n+1} ≤ C·2ē·2/(κζ^{(n+1)}), where C is the constant in (5.1), (G5). So (8.9) holds for n+1 if C₂ is chosen as 4C. The conditions of Lemma 5 are satisfied throughout, since ēδ^{−18} ≤ 1/16 and Cēδ^{−7} ≤ cκζ^{(n)}.
We have ē ≤ δ^{30} for δ ≤ δ_N if N ≥ 31; for smaller N the statement follows from the one for N = 31.

*The window at X₀.* For x̄ ∈ [X₀,X₀+3] let x ∈ I be the solution of x_{n₀}(x) = x̄, and r₀(x̄) = r_{n₀}(x), Ē(x̄) = 𝖤_{n₀}(x). By Lemma 6, r₀Y' = Ē' = (∂_x𝖤_{n₀}/(1+ξ_{n₀}'))∘x_{n₀}^{−1}. By (G3), (G4) (from radius 1/2 to ϱ_* < 1/2) ‖Ē'‖_{[X₀,X₀+3],ϱ_*} ≤ 4ē. The exactness relation at X₀ follows as in Step 6 of the proof of Lemma 7: if x̄ = x_{n₀}(x) and x̄+1+η̄(x̄) are in [X₀,X₀+3], then x^♯ = x₁(x) lies in [X_*−1,X_*+4]
and is again a position on the initial curve, so x̄+1+η̄(x̄) = x_{n₀+1}(x) = x_{n₀}(x^♯) and, by (8.8), Ē(x̄+1+η̄(x̄)) = 𝖤_{n₀}(x^♯) = 𝖤_{n₀+1}(x) = Ē(x̄) − J̄(x̄). ∎

---

## 9. Proofs of Proposition 3 and Theorem 1

**9.1. The function f.** Let δ be small. For ς = ± apply Lemma 11 with N = N₀ + 1 and then Lemma 8. We get functions φ₁^ς, b_ς, r̂_ς. Put φ_ς = φ₀ + φ₁^ς on [0,π/4], with φ₁^ς(0) = 0; by Lemma 8(c) φ_ς ∈ C^∞([0,π/4]), and φ₁^ς vanishes to infinite order at 0 and vanishes for y ≥ 2δ⁶. Define

f(u) = φ₊(−u) for −π/4 ≤ u ≤ 0, f(u) = −φ₋(u) for 0 ≤ u ≤ π/4, (9.1)

and extend f with period π/2. Since φ₀ is odd, f = f₀ + (a C^∞ function with support in 0 < |u| ≤ 2δ⁶, modulo π/2, flat at 0), so f ∈ C^∞(ℝ).

In the standard form (2.3) the function φ belonging to f is φ(y) = f(−y) for ς = + and φ(y) = −f(y) for ς = −. In both cases, for 0 ≤ y, v ≤ π/4,

φ(y) = φ_ς(y), φ(π/2 − v) = −φ_{−ς}(v). (9.2)

(ς = +: f(−π/2+v) = f(v) = −φ₋(v). ς = −: −f(π/2−v) = −f(−v) = −φ₊(v).)

**9.2. The two loops.** Fix ς. We construct a continuous function w_ς on [0,π/2], w_ς(0) = w_ς(π/2) = 0, w_ς < 0 inside, whose graph is mapped onto itself by 𝔽_{ς,φ}.

*Near (π/2,0).* Let w̃ be the decreasing curve of type −(−ς) = ς for φ_{−ς} given by Lemma 8(a) on the side −ς, and N its map. If v_n = N(v_{n+1}), an increasing sequence, then z_m = v_{−m} is a decreasing orbit, so K_ς(v_{n−1} − v_n) − K_ς(v_n − v_{n+1}) = φ_{−ς}(v_n). With y_n = π/2 − v_n this reads K_ς(y_n − y_{n−1}) − K_ς(y_{n+1} − y_n) = φ_{−ς}(v_n) = −φ(y_n), which is (2.4). So, for small v > 0,

w_ς(π/2 − v) := K_ς(N(v) − v) = w̃(N(v)) = w̃(v) + φ_{−ς}(v) (9.3)

(the second coordinate q = K_ς(y_n − y_{n−1}) with y_n = π/2 − v, y_{n−1} = π/2 − N(v)) defines an invariant curve of 𝔽_{ς,φ} through (π/2,0) along which y decreases. For v ≥ 3δ⁶ we have N(v) = m_ς(v), and (9.3) is the function w_in of Lemma 10(a).

*Middle and arrival.* By Lemma 8 (on both sides) φ = φ₀ at all points with v ≥ 3δ⁶ whose position with respect to (0,0), if it is defined, is at most X₀+4.7. The part of the curve (9.3) with v ∈ [4δ⁶, 5δ⁶] contains full orbit segments of the unperturbed curve q = w_in, since 5/4 > 1/λ, so the images of the curve under 𝔽_{ς,φ} continue as the graph of w_in, down to y = ρ₁/4, and further, by Lemma 11, to the graph with the deviation r₀ at positions [X₀,X₀+3] (positions between X_* and X₀ are covered by the orbits in the proof of Lemma 11, with deviation at most Cēδ^{−7}).
From there Lemma 8(b) continues the curve as the graph of w_ς = w⁰_ς + r̂_ς for 0 < y ≤ Y_ς(X₀), and the points converge to (0,0). So w_ς is defined on (0,π/2), it is C^∞ there, and the graph, together with the two fixed points, is mapped onto itself. It is negative: near π/2 because K_ς(N(v)−v) < 0, in the middle by Lemma 10, between the positions X_* and X₀ because |r| ≤ Cēδ^{−7} ≤ δ^{20} is smaller than |w⁰_ς(y)| ≥ cκy ≥ cδ⁷, and beyond X₀ by Lemma 8(b).

**9.3. The function R.** Define, for 0 ≤ u ≤ π/2,

L(u) = 1 + w₊(π/2 − u), U(u) = 1 − w₋(u). (9.4)

By (2.3) the graph of S = 1 + w₊(−u), −π/2 ≤ u ≤ 0, and the graph of U are mapped onto themselves by F_f. As F_f commutes with the translation by π/2, so is the graph of L. We have L(0) = L(π/2) = U(0) = U(π/2) = 1 and L < 1 < U inside. Let R be as in Proposition 3. R is C^∞ on (0,π/2) and (π/2,π); it remains to look at u = 0 and u = π/2 (modulo π). "flat" denotes C^∞ functions that vanish to infinite order at the point considered.

*At u = 0.* For small u > 0, R(u) = 1 − w₋(u) = 1 − w⁰₋(u) + flat. For small u < 0, R(u) = R(u+π) = L(u+π/2) = 1 + w₊(−u) = 1 + w⁰₊(−u) + flat. By (3.6), −w⁰₋(u) = w⁰₊(−u) as analytic functions near 0. So R is C^∞ near 0.

*At u = π/2.* For u = π/2 − v, v > 0 small, R(u) = 1 − w₋(π/2−v) = 1 − w̃(v) − φ₊(v) by (9.3) with ς = −, where w̃ = w⁰₋ + flat (Lemma 8(a) on the side +). So R(π/2−v) = 1 − w⁰₋(v) − φ₀(v) + flat. For u = π/2 + v, v > 0 small, R(u) = L(v) = 1 + w₊(π/2−v) = 1 + w⁰₊(v) + φ₀(v) + flat, by (9.3) with ς = + and Lemma 8(a) on the side −. The analytic function 1 + w⁰₊(v) + φ₀(v) at the argument −v equals
1 + w⁰₊(−v) + φ₀(−v) = 1 − w⁰₋(v) − φ₀(v), again by (3.6). So R is C^∞ near π/2.

**9.4. Size.** Let k be given. On the range where w_ς = w_in, away from the fixed points, Lemma 10(b) and Cauchy's estimate give |∂^kw_ς| ≤ C_kδ. For |y| ≤ ρ₁ and v ≤ ρ₁ the functions w⁰_ς and v ↦ K_ς(m_ς(v)−v) are analytic with bound Cδ in a disc of radius 4c₀, see (3.4), so their derivatives are at most C_kδ. The corrections are controlled by Lemma 8(c) and, between the positions X_* and X₀, by (8.9): their derivatives of order ≤ k are at most C_kδ^{−8(k+p)−20}e₀ (in the range of Lemma 11, d/dy costs at most
Cδ^{−7} per derivative), where, by Lemma 11 with N depending on k, e₀ ≤ C_kδ^{8(k+p)+21} for δ ≤ δ(k). (The functions f and R do not depend on N; Lemma 11 is an estimate of a given curve.) So for every k

‖R − 1‖_{C^k} ≤ C_kδ for δ ≤ δ(k). (9.5)

For δ ≤ δ(2), decreased if necessary, |R−1|, |R'|, |R''| ≤ 1/10. This completes the proof of Proposition 3. ∎

**9.5. Proof of Theorem 1.** Let k ≥ 2 and ε > 0. Take δ ≤ min(δ(2),δ(k)) small and let f, R be the functions constructed above, K = K_R as in Theorem 2.
(1) holds by Theorem 2 and Section 1.1, because R ∈ C^∞.
(2) By (1.1), ρ_K(φ) = (1+R(u)²)^{1/2}, φ = u + arctan R(u). As δ → 0, R → 1 in C^k by (9.5), so u ↦ φ tends to u + π/4 in C^k, its inverse converges in C^k, and ρ_K → √2 in C^k.
(3) The graph of R is invariant under F_f: over [0,π/2] it is the graph of U, over [π/2,π] the graph of L translated by π/2, and so on with period π. Hence D[R] = f by Theorem 2, f has period π/2, and ℓ_K = ℓ_{Rot K}, which is ℓ_K(θ) = ℓ_K(θ − π/2).
(4) R(π/4) = U(π/4) > 1 > L(π/4) = R(3π/4). So R ≠ R(· − π/2) =: R*. The bodies K_R and K_{R*} = Rot K are different, because the point of ∂K_R on the half line {(1+is)e^{iu} : s > 0} is (1+iR(u))e^{iu}, and for u = 3π/4 it is different from the corresponding point (1+iR*(u))e^{iu} of ∂K_{R*}, R*(3π/4) = R(π/4). ∎

---

## 10. Sanity checks (not part of the proof)

All programs are in `code_A/`; they were run single-threaded with low priority.

0. *Signs and types.* `check_conventions.py` (50 digits, output `check_conventions.txt`): the invariance of the curves of type ς and −ς under 𝔽_{ς,φ₀} (2.7), the leaving curve of (π/2,0) (Lemma 10(a)), (3.6), (9.3), the second coefficient in Lemma 4, the limit in (3.8), and the fact that U and L join to the two smooth invariant curves of F_{f₀} through P hold with errors below 10⁻⁵⁰. [numerical]

1. *Theorem 2, geometrically.* `check_theorem2.py` (output `check_theorem2.txt`): for four random functions R (trigonometric polynomials of degree 8) the chords are found by intersecting the lines L_v with the curve, without formula (1.2). The formula of Theorem 2 holds with an error ≤ 2.8·10⁻¹⁵, while the chord differences themselves are of size 10⁻³. [numerical]
2. *One stage.* `onestep.py` (60 digits): for artificial data E of size 10⁻³⁰ at δ = 0.3, ς = ±, and δ = 0.15, one correction (6.2) reduces the deviation ρ = rY' by the factors 1.96·10⁻³ (e^{−κX} = 0.01) and 4.7·10⁻⁴ (0.0025) for δ = 0.3, and 1.03·10⁻² (0.01) for δ = 0.15. In terms of ζ_b = e^{−κx} at the place of the correction this is about 4.5·ζ_b in all cases, as (6.10) predicts (linear in ζ, constant independent of δ). For data of size
10⁻¹⁶ at e^{−κX} = 0.0025 the quadratic term dominates and the factor is 10⁻². [numerical]
3. *Several stages for the true separatrix.* `multistage.py` (80-bit arithmetic) starts with the true leaving curve of (π/2,0) for f₀, δ = 0.15, and applies consecutive stages (here 4 units of x apart instead of 10). The deviation sup|ρ| is (output `multistage_0.15_plus.txt`, `multistage_0.15_minus.txt`)

| | start | after 1 | after 2 | after 3 | after 4 stages |
|---|---|---|---|---|---|
| ς = + | 7.6·10⁻¹² | 7.6·10⁻¹³ | 3.0·10⁻¹⁴ | 4.3·10⁻¹⁶ | 4.2·10⁻¹⁸ |
| ς = − | 2.1·10⁻¹⁴ | 2.1·10⁻¹⁵ | 8.4·10⁻¹⁷ | 1.1·10⁻¹⁸ | 1.4·10⁻²⁰ |

The factors 0.10, 0.040, 0.014, 0.010 decrease with ζ, as in (6.1), until rounding errors matter. At δ = 0.2 with the same distances the scheme fails at the second stage, because there the deviation is not small compared with a power of κζ_j; this is the condition e ≤ cΛ^{−p} of Lemma 7. [numerical]
4. *Consistency with known necessary conditions.* For the bodies of Theorem 1, R(u) = R(u−π/2) holds only for u ∈ (π/2)ℤ, because L < 1 < U inside (0,π/2). So ∂K and ∂Rot K meet in exactly four points. This is the smallest number allowed by [BL01, Lemma 2] and its extension on the sheet (the rotation number p/N has N even and N ≥ 4, and there are at least N components); here the rotation number is 1/4. The sign of R − R* alternates. There is no conflict with uniqueness
near discs of radius sec(πp/q), q odd, since √2 = sec(π/4). There is also no conflict with the theorem of Barker and Larman for all lines at distances in (1−ε,1), because we only control tangent lines of one disc.
5. *Trivial cases.* If the corrections were not needed (both loops unsplit), the construction would give analytic bodies. If a₁ were 0 (equal kinetic functions K₊ = K₋), the stage would be impossible: V₁ would be a coboundary for the arriving dynamics as well, and nothing could be corrected. So the asymmetry K₊ ≠ K₋, which comes from the geometry of tangent lines, is essential.

---

## 11. What this means for the sheet N116, and what stays open

*Verbatim question* (ANRY23, Problem 5): "Do there exist two convex bodies K₁, K₂ ⊂ ℝ² containing the disc of radius 1 in their interiors such that for every e ∈ S¹, length(K₁ ∩ (e^⊥+e)) = length(K₂ ∩ (e^⊥+e)) but K₁ ≠ K₂? We do not know the answer to any of these questions even in a small neighborhood of the unit ball."

Match check, word by word: "two convex bodies K₁, K₂ ⊂ ℝ²": K and Rot K. "containing the disc of radius 1 in their interiors": Theorem 1(2). "for every e ∈ S¹": Theorem 1(3), all θ. "length … = length …": e^⊥ + e is L_θ for e = e^{iθ}. "but K₁ ≠ K₂": Theorem 1(4). So the first question is **answered: yes, such bodies exist**, and uniqueness fails. The last sentence of the quotation speaks of a neighbourhood of the unit ball; a body with the unit disc in its interior that is close to a disc
is close to a disc of radius > 1, and we get examples in every C^k neighbourhood of the disc of radius √2. We do not get examples close to the unit disc itself, that is, near discs of radius sec β with β → 0.

Barker and Larman asked the question in every dimension. In the plane the answer is now negative for uniqueness. For n ≥ 3 the sheet has to rely on other work (n = 4: Haddad, arXiv:2612.32525; n = 3: an unrefereed manuscript, see Section 12).

*Still open in the plane:* real-analytic counterexamples (our f is C^∞ and flat-perturbed at four boundary points, and analytic pairs are neither constructed nor excluded); examples near discs of radius sec(πp/N) for even N ≥ 6 or near sec β with β/π irrational; uniqueness near odd discs without a bound on the number of intersections; a description of all pairs.

*Relation to the earlier passes in `targets/barker-larman-planar/`.* The reformulation with two families of orbit sums (constructor G, G1) is the linearisation of the present picture. Constructors E, F, G looked for a right inverse of the linearised operator at all frequencies, as Newton schemes require, and reduced the problem to a uniform high-frequency estimate ("Lemma M"). We do not prove Lemma M. We avoid it: the corrections are made only close to the hyperbolic point, where the first-order inverse is explicit for every right-hand
side with a relative error O(ζ), and the losses of derivatives are paid with ζ_j → 0. The certified near-counterexamples of the sheet (item (4)) are not used.

---

## 12. Literature

*Read:* ANRY23 (authors' preprint), Problem 5; Yaskin–Zhang, arXiv:1509.08174; Haddad–Ryabogin, arXiv:2605.00299 (introduction); Haddad, arXiv:2612.32525 (Theorem 1.1); Fish–Ryabogin–Sun–Yaskin, arXiv:2610.10229 (as quoted on the sheet); an unrefereed manuscript with AI assistance disclosed on dimension three, *A counterexample to the Barker–Larman problem in dimension three* (November 2026), introduction and declaration. The original paper [BL01] was not accessible; it is quoted from the sheet and from the papers above.

*Searched (21 December 2026):* arXiv API: "Barker" and "Larman" 8 hits, "non-central sections" 9, "tangent chords"/"tangential chords" 1, sections tangent to a ball since September 2026 3; all postings of 14–22 December 2026 in 19 categories (see `catalog/recheck/sweep2_D.md`); a web search for a planar counterexample. One item found there (DOI 10.6084/m9.figshare.35232295, December 2026) treats *chord measures* in the sense of Minkowski problems, by its abstract; it is a different notion (the file itself was not accessible).
As late as October 2026 the plane is called open: "remains open even in the plane" (arXiv:2610.10229).

*Verdict.* Theorem 1: NEW AS FAR AS WE CAN TELL. Theorem 2: the coordinates (tangent length R, chord map) are those of Barker–Larman and of the sheet; the formulation with an invariant graph of the twist map F_f is new as far as we can tell, but elementary. Method: exponentially small splitting for near-identity analytic maps is classical (Fontich–Simó, Ergodic Theory Dynam. Systems 10 (1990), 295–318, DOI 10.1017/S0143385700005563; we need and prove only O(δ^N)); near-invariant functions by a modified Hamiltonian are
classical in the backward error analysis of symplectic integrators; Gevrey norms with a composition rule as in (G3) are used by Marco and Sauzin (Publ. Math. IHÉS 96 (2003), 199–275, DOI 10.1007/s10240-003-0011-5). The closing of two separatrices at once inside the restricted class of maps F_f, by corrections that accumulate at the hyperbolic point, is new as far as we can tell.

---

## 13. Steps an auditor should attack hardest

1. Lemma 7, Step 5: the index shift in (6.9), the cancellation of a₁ in (6.11), and the claim that all neglected terms are quadratic in e. In particular that E is only needed on [X+0.8,X+2.2], and that E(x+1) − E(x) is quadratic *without a constant* (exactness, 𝖶(ii)).
2. Lemma 7, Steps 2–3: that a compactly supported b gives a leaving curve that is unchanged outside, and that V₁ from (6.4) has compact support.
3. The loss of derivatives: every stage loses radius Δ_j; check that (6.1) really has the form (absolute constant)·ζΔ^{−4}·e with no hidden negative power of κ in the linear term, and the recursion (7.1)–(7.2).
4. Time reversal: (2.5), (2.7), (9.2), (9.3): which curve has type ς and which type −ς, and which side of the fixed point each correction uses.
5. Lemma 10, Steps 3–5, and the constant in Lemma 10(d).
6. The smooth gluing of R at u = 0 and u = π/2, which rests on (3.6).
7. Uniformity in δ of Lemma 4 and of (5.1).

---

## 14. Proposed text for the sheet

```latex
\textbf{Literature status:} the plane: SOLVED (negative for uniqueness) by our result below; see there.\\

\begin{theorem*}[the planar Barker--Larman problem: uniqueness fails]
For every $k\ge2$ and $\varepsilon>0$ there is a centrally symmetric convex body $K\subset\R^2$ with $C^\infty$ boundary of
positive curvature and $\|\rho_K-\sqrt2\|_{C^k}<\varepsilon$ such that $\ell_K(\theta+\frac\pi2)=\ell_K(\theta)$ for all
$\theta$, but $R_{\pi/2}K\ne K$. So $K_1=K$ and $K_2=R_{\pi/2}K$ contain the unit disc in their interiors, have equal chords on
every tangent line of the unit circle, and are different. This answers Problem~5 of \cite{ANRY23}.
\end{theorem*}

\emph{Proof in brief.} Write $\partial K=\{(1+iR(u))e^{iu}\}$, $g(S)=2\arctan S-\frac\pi2$, and
$D[R](u)=R(\theta)-R(u)$ with $\theta+g(R(\theta))=u$. Then
$\ell_K(u+\frac\pi2)-\ell_K(u)=D[R](u)-D[R(\cdot-\frac\pi2)](u)$, and $D[R]=f$ if the graph of $R$ is invariant under the exact
symplectic twist map $F_f(u,S)=(u-g(S+f(u)),S+f(u))$. So it suffices to find a $\frac\pi2$-periodic $f$ whose map $F_f$ has an
invariant graph that is not $\frac\pi2$-periodic. For $f_0=-\delta^2\sin4u$ the upper and the lower separatrix between
neighbouring hyperbolic fixed points are split by $O(\delta^N)$ for every $N$ (near-invariant function). The function $f_0$ is
corrected only near the fixed point $P$, to the left of $P$ for the lower and to the right of $P$ for the upper separatrix. On
each side the leaving curve is changed by a compactly supported generating function $b$, which determines the change of $f$ and
does not alter the leaving curve further out. In logarithmic time coordinates $x$ the arriving curve then feels
$\sum_n[b(\psi(x+n)+1)-b(\psi(x+n+1))]$ to first order, where $\psi(x+1)-\psi(x)-1=a_1(x)\approx\pm\frac23\kappa e^{-\kappa x}$, and
$b'(s+1)=\chi(s)(E(s)+c)/a_1(s)$ removes the deviation $E$ up to a relative error $O(e^{-\kappa x})$ and a loss of derivatives.
Repeating this at places $x_j\to\infty$ gives factors that tend to $0$; they beat the losses in Gevrey norms of slowly decreasing
radius. The sum of the corrections is $C^\infty$ and flat at $P$, both separatrices close exactly, and the graph that follows the
upper one over $[0,\frac\pi2]$ and the lower one over $[\frac\pi2,\pi]$ is the function $R$ of the body $K$.

\emph{Novelty and credit.} New as far as we can tell (searches in December 2026). The tangent-length coordinates and the chord map
are those of Barker and Larman; exponentially small splitting and near-invariant functions are classical.

\emph{Still open:} real-analytic pairs; pairs near discs of radius $\sec(\pi p/N)$, $N\ge6$ even, or $\sec\beta$ with
$\beta/\pi$ irrational; uniqueness near odd discs in general; a description of all pairs.
```

Bibliography entries to be added to the sheet: J. Haddad, *A convex counterexample to the Barker–Larman problem in dimension 4*, arXiv:2612.32525 (2026); E. Fontich, C. Simó, *The splitting of separatrices for analytic diffeomorphisms*, Ergodic Theory Dynam. Systems 10 (1990), 295–318, DOI 10.1017/S0143385700005563.

Bibliography of this report: [ANRY23] M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *Analysis and geometry near the unit ball: proofs, counterexamples, and open questions*, in: Harmonic Analysis and Convexity, Adv. Anal. Geom. 9, De Gruyter, 2023, 445–468, DOI 10.1515/9783110775389-011. [BL01] J. A. Barker, D. G. Larman, *Determination of convex bodies by certain sets of sectional volumes*, Discrete Math. 241 (2001), 79–96, DOI 10.1016/S0012-365X(01)00111-X.

---

## Errata after the audit (22 December 2026)

Added by the recorder. The text above is unchanged (md5 b2d8467c4b6ea5c035b554d7821a1a6d without this section). No step of the proof changes.

1. Section 4, proof of (G7): "ϱe(1/z) ≥ 2/(9t)" must read "Re(1/z) ≥ 2/(9t)". (Audit A, fix 1.)
2. Remark after Lemma 7: "the factor Δ^{−4} from four derivatives" must read "from two derivatives"; each costs Δ^{−2} in the norm (4.1), see (G2). (Audit B, E1.)
3. Section 10, item 0: the errors are below 10⁻⁵⁰ except for the limit in (3.8), see `constructor_A2.md`. (Audit A, fix 5.)
4. Section 11: "our f is C^∞ and flat-perturbed at four boundary points" is inaccurate. f is not analytic at the places of the cut-off functions. These places accumulate at P, and f is C^∞ and agrees with f₀ to infinite order there. (Audit A, fix 3.)
5. Sections 11 and 14, "still open": Theorem 1 concerns bodies near the disc of radius √2 only. The items "pairs near discs of radius sec(πp/N), N ≥ 6 even, or sec β with β/π irrational", "uniqueness near odd discs in general" and pairs near the unit disc are settled by the general theorem (`AUDIT.md`, Section 3): two different bodies with equal tangent chords exist in every C^k neighbourhood of every disc rB, r ≥ 1. (Audit A, fix 4; audit B, E2.)
6. Section 12: the paper [BL01] is accessible and was read by audit A. The question is its Conjecture 2; the necessary condition is its Lemma 2 (N(K) and N(M) are equal and even); the method is attributed there to C. A. Rogers; the authors remark that the conjecture could be rewritten in terms of more than one invariant circle of a given map. Theorem 1 disproves Conjecture 2 for n = 2, already for L a disc. (Audit A, fix 2.)

Optional remarks of the audits: norms on ℝ in Lemma 7 are norms of functions extended by 0; c_E in (6.2) is a normalisation of the potential; p = 7 is enough in Lemma 7; the smoothness of R at u = 0 and u = π/2 also follows from the stable manifold theorem for F_f; K₊''(0) ≠ 0 is used only in (3.9).
