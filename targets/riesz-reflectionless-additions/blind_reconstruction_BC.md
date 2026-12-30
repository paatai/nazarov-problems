Curated by Paata Ivanisvili

# Blind reconstruction of Parts B and C (level 1: statements only)

Role: blind reconstructor. Input used: `blind_statements_A.md` (Parts B, C), `targets/ROLES.md`, the sections "Statement" and "Previous results" of the sheets N055 and
N060, and the published papers listed at the end. No other file about these claims was opened; no hint was asked for, and no comparison with the written proof was made.
Version of the statements: md5 e375985257d8491c8c3e34bbd7e947cf. Started Tue Dec 29 11:56 AM PST 2026; this version Tue Dec 29 12:44:23 PM PST 2026.

## 0. Verdicts (all at level 1)
| claim | verdict | where |
|---|---|---|
| B1 | PROVED | Theorem B.9 with Lemma B.6 (a),(b),(c) |
| B2 | PROVED | Theorem B.9 with Lemma B.6 (a) |
| B3 | PROVED | Theorem B.9 with Lemma B.6 (d) |
| B4 | PROVED (both parts), exact arithmetic | Lemma B.4, Proposition B.5 |
| C1 | PROVED (two proofs) | C.5 |
| C2 | PROVED | C.5, with Theorem 1 of Bogdan–Kulczycki–Kwaśnicki instead of their Lemma 8 |
| C3 | PROVED | C.6 |

Correction needed in the statement of Part C: the word "nice" (growth bound for all balls) has to be replaced by "locally finite", see C.0; the proofs do not use niceness.

**Mechanism of Part B.** Test the stationarity identity with the field x|x|^{−a}, 0 < a < s−1, cut off at infinity. Its quadratic form is diagonalized by the Mellin transform and
spherical harmonics; positivity of the symbol is an inequality for arguments of Gamma functions. Coercivity gives a decay estimate for the energy at every centre p,
r^{−a}E(p,r) ≲ R^{−a}E(p,4R)+tail, hence a bound for the local potential; a bootstrap then shows that μ(B(0,R)) = O(R^g) with g < a forces μ = 0.
**Mechanism of Part C.** The components of F are α-harmonic off supp μ. In C2 the uniform boundary Harnack principle, in C3 the second eigenvalue of a weighted sphere, shows
F = (constant vector)·(nonnegative function). A gradient field of constant direction depends on one variable only, and the problem on the line is elementary.

# Part B

## B.0 Conventions and two elementary bounds
d ≥ 3, 1 < s < d−1, K(x) = x|x|^{−s−1}, τ = (s−1)/2 > 0, σ = (d+1−s)/2 > 1, so σ+τ = d/2. μ is nice with constant Λ. Constants C depend
on d, s, a only, unless other parameters are named. B_r = B(0,r). For p ∈ ℝ^d, r, t > 0 put

E(p,r) = ∬_{B(p,r)×B(p,r)} |x−y|^{1−s} dμ(x)dμ(y),  T_p(t) = ∫_{|y−p|>t} |y−p|^{−s} dμ(y).

(0.1) ∫_{B(x,t)} |x−y|^{1−s}dμ(y) = t^{1−s}μ(B(x,t)) + (s−1)∫_0^t r^{−s}μ(B(x,r))dr ≤ sΛt. Hence E(p,r) ≤ 2sΛ r μ(B(p,r)) < ∞.
(0.2) μ(B(p,r))² ≤ (2r)^{s−1}E(p,r), because |x−y| < 2r on B(p,r)².

## B.1 The stationarity identity
**Lemma B.1.** Let μ be nice, reflectionless, ∫(1+|x|)^{−s}dμ < ∞. Then ∬(φ(x)−φ(y))·K(x−y)dμ(x)dμ(y) = 0 for all φ ∈ Lip_0(ℝ^d;ℝ^d).

This is Jaye–Nazarov II, Lemma 10.1. That lemma has the extra hypothesis "uniformly diffuse at infinity"; by (0.1) the quantity in it is
≤ sΛδ, so it holds for every nice measure. For completeness, here is a direct proof.

*Proof.* For f ∈ Lip_0(ℝ^d) let L(f) = ½∬K(x−y)(f(y)−f(x))dμ(x)dμ(y) ∈ ℝ^d. The integral converges absolutely (near the diagonal by (0.1), at
infinity by ∫(1+|y|)^{−s}dμ < ∞), and it is the pairing ⟨R(fμ),1⟩_μ (under this condition no subtraction at infinity is needed); so L(f) = 0 if ∫f dμ = 0. Let ψ_R(x) = β(|x|/R), β = 1 on [0,1],
β(r) = 2−r on [1,2], β = 0 on [2,∞). Let f be arbitrary, μ ≠ 0, R large. The function f − c_Rψ_R with c_R = ∫f dμ/∫ψ_R dμ has mean zero, so
L(f) = c_R L(ψ_R), and |c_R| ≤ |∫f dμ|/μ(B_R). Let 0 < δ < 1. We have |ψ_R(x)−ψ_R(y)| ≤ |x−y|/R. The pairs in B_{4R}² with |x−y| < δR contribute
to |L(ψ_R)| at most R^{−1}·sΛδR·μ(B_{4R}) by (0.1); those with |x−y| ≥ δR at most R^{−1}(δR)^{1−s}μ(B_{4R})²; the pairs with one point in B_{2R} and the
other outside B_{4R} at most 2^sμ(B_{2R})T_0(4R). So

|L(f)| ≤ |∫f dμ| · (μ(B_{4R})/μ(B_R)) · [ sΛδ + δ^{1−s}R^{−s}μ(B_{4R}) + 2^sT_0(4R) ].

Since ∫(1+|x|)^{−s}dμ < ∞, both R^{−s}μ(B_{4R}) → 0 and T_0(4R) → 0. There are arbitrarily large R with μ(B_{4R}) ≤ 4^{s+1}μ(B_R): otherwise
μ(B_{4^k}) ≥ c4^{k(s+1)} for large k, which contradicts niceness. Let R → ∞ along such R, then δ → 0: L(f) = 0 for all f ∈ Lip_0. For a
vector field φ the double integral in the lemma is −2Σ_j (j-th component of L(φ_j)) = 0. ∎

## B.2 The quadratic form and its symbol
Let 0 < a < s−1, b = a/2 ∈ (0,τ), x_0 = (τ−b)/2 > 0, φ_a(x) = x|x|^{−a}, Q_a(x,y) = (φ_a(x)−φ_a(y))·K(x−y). For a finite measure ν ≥ 0 with compact
support in ℝ^d∖{0} and ∬|x−y|^{1−s}dνdν < ∞ put

B_a(ν) = ∬Q_a dνdν,  N_a(ν) = ∬|x|^{−b}|y|^{−b}|x−y|^{1−s}dν(x)dν(y).

On a compact set 𝒦 ⊂ ℝ^d∖{0} the field φ_a is Lipschitz, so |Q_a(x,y)| ≤ C_𝒦|x−y|^{1−s} on 𝒦².

*Polar coordinates.* Let x = e^tω, y = e^uω', c = ω·ω', D(t,c) = 2cosh t − 2c. Then |x−y|² = |x||y|D(t−u,c), and with v = t−u

(2.1) Q_a(x,y) = (|x||y|)^{−b−τ}q(v,c),  |x|^{−b}|y|^{−b}|x−y|^{1−s} = (|x||y|)^{−b−τ}g(v,c),  g = D^{−τ},

q(t,c) = [2cosh((1−b)t) − 2c·cosh(bt)]D^{−τ−1} = cosh(bt)D^{−τ} − 2 sinh t sinh(bt) D^{−τ−1} = cosh(bt)·g + τ^{−1}sinh(bt)·∂_t g (t ≠ 0).

(Indeed (φ_a(x)−φ_a(y))·(x−y) = |x|^{2−a}+|y|^{2−a}−c(|x|^{1−a}|y|+|x||y|^{1−a}) = (|x||y|)^{1−b}[2cosh((1−b)v)−2c·cosh(bv)], |x−y|^{−s−1} = (|x||y|)^{−τ−1}D^{−τ−1};
and 2cosh((1−b)t) = 2cosh t cosh bt − 2 sinh t sinh bt, ∂_tD^{−τ} = −2τ sinh t·D^{−τ−1}.) The numerator of q is O(D) near (0,1), so |q| ≤ CD^{−τ} there, and
|q|+|g| ≤ Ce^{−ε|t|} for |t| ≥ 1 with ε = ε(a,s) > 0; since 2τ = s−1 < d, both q and g are integrable on ℝ×S^{d−1} (as functions of (t,ω·e)).

For such a kernel k let k_l(t) = |S^{d−2}|∫_{−1}^1 k(t,c)P_l(c)(1−c²)^{(d−3)/2}dc, where P_l is the Gegenbauer polynomial of order (d−2)/2 with P_l(1) = 1, and
k_l^(ξ) = ∫_ℝ k_l(t)e^{−iξt}dt. Funk–Hecke: ∫_{S^{d−1}}k(t,ω·ω')Y(ω')dσ(ω') = k_l(t)Y(ω) for spherical harmonics Y of degree l.

**Lemma B.2.** (i) For |Im z| < τ, with C_τ = π^{d/2}Γ(d/2−τ)/Γ(τ),

g_l^(z) = C_τ Γ((l+τ+iz)/2)Γ((l+τ−iz)/2) / [Γ((l+d−τ+iz)/2)Γ((l+d−τ−iz)/2)]; in particular g_l^(ξ) > 0 for real ξ.

(ii) q_l^(ξ) = τ^{−1} Re[(τ−b+iξ)·g_l^(ξ+ib)] for real ξ. With η = ξ/2, x = x_0+l/2 this reads

(2.2) q_l^(ξ) = (2C_τ/τ)·Re{ (x_0+iη)Γ(x+iη)Γ(x+b−iη) / [Γ(x+σ+iη)Γ(x+σ+b−iη)] }.

(iii) If dν = f dx, f ∈ C_c^∞(ℝ^d∖{0}), f ≥ 0, and F_{lm}(t) = ∫_{S^{d−1}} e^{(d−b−τ)t}f(e^tω)Y_{lm}(ω)dσ(ω) ({Y_{lm}} a real orthonormal basis of spherical
harmonics), then B_a(ν) = Σ_{l,m}(2π)^{−1}∫q_l^(ξ)|F_{lm}^(ξ)|²dξ and N_a(ν) = Σ_{l,m}(2π)^{−1}∫g_l^(ξ)|F_{lm}^(ξ)|²dξ.

*Proof.* (i) Let 0 < w < 2τ (< d), Y = P|_{S^{d−1}} with P a homogeneous harmonic polynomial of degree l, and β = (l+d−w)/2, so that Y(y/|y|)|y|^{w−d} = P(y)|y|^{−2β}. By
Γ(β)(πr²)^{−β} = ∫_0^∞e^{−πκr²}κ^{β−1}dκ we write |x−y|^{−2τ} and |y|^{−2β} as superpositions of Gaussians e^{−πδ|x−y|²}, e^{−πκ|y|²}. Completing the square and using the mean value property of P,
∫e^{−πδ|x−y|²−πκ|y|²}P(y)dy = (δ+κ)^{−d/2}(δ/(δ+κ))^lP(x)e^{−π|x|²δκ/(δ+κ)}. Insert this, put κ = δu; the δ-integral is Γ((l+2τ−w)/2)(π|x|²u/(1+u))^{−(l+2τ−w)/2}, and the remaining integral
∫_0^∞u^{d/2−τ−1}(1+u)^{−(l+w+d−2τ)/2}du = Γ(d/2−τ)Γ((l+w)/2)/Γ((l+w+d−2τ)/2). The powers of π add up to d/2, and we obtain the classical formula

∫|x−y|^{−2τ}Y(y/|y|)|y|^{w−d}dy = C_τ Γ((l+w)/2)Γ((l+2τ−w)/2)/[Γ((l+d−w)/2)Γ((l+w+d−2τ)/2)] · Y(x/|x|)|x|^{w−2τ}.

(Fubini is allowed because ∫|x−y|^{−2τ}|y|^{w−d}dy < ∞ for x ≠ 0.) Both sides are analytic in w, so it holds for 0 < Re w < 2τ. In polar coordinates, by (2.1) for g and Funk–Hecke,
the left side is e^{−τt}∫e^{(w−τ)u}g_l(t−u)du·Y(ω) = |x|^{w−2τ}Y(ω)∫g_l(v)e^{−(w−τ)v}dv = |x|^{w−2τ}Y(ω)g_l^(z) with w = τ+iz. This is (i).

(ii) g_l is even, continuous on ℝ, C^1 off t = 0, and |g_l|+|g_l'| ≤ Ce^{−τ|t|}; near t = 0 we use |g_l'(t)| ≤ C|t|∫_0^π(t²+θ²)^{−τ−1}θ^{d−2}dθ ≤ C(|t|+|t||log|t||+|t|^{d−1−s}) ≤ C
(here s < d−1). Since b < τ, the functions e^{±bt}g_l, e^{±bt}g_l' are integrable and integration by parts gives ∫e^{−iξt}e^{±bt}g_l'(t)dt = i(ξ±ib)g_l^(ξ±ib). By (2.1),
q_l = cosh(bt)g_l+τ^{−1}sinh(bt)g_l', so

q_l^(ξ) = ½[g_l^(ξ+ib)+g_l^(ξ−ib)] + (2τ)^{−1}[(iξ−b)g_l^(ξ+ib) − (iξ+b)g_l^(ξ−ib)] = (2τ)^{−1}[(τ−b+iξ)g_l^(ξ+ib) + (τ−b−iξ)g_l^(ξ−ib)],

and the two terms are complex conjugates because g_l is real and even. For (2.2) insert (i) with z = ξ+ib: (l+τ+iz)/2 = x+iη, (l+τ−iz)/2 = x+b−iη,
(l+d−τ+iz)/2 = x+σ+iη, (l+d−τ−iz)/2 = x+σ+b−iη (use d−2τ = 2σ), and τ−b+iξ = 2(x_0+iη).

(iii) By (2.1), dx = e^{dt}dt dσ and Funk–Hecke, B_a(ν) = Σ_{l,m}∬q_l(t−u)F_{lm}(t)F_{lm}(u)dt du; the sum converges absolutely since ‖q_l‖_{L¹(ℝ)} ≤ ‖q‖_{L¹(ℝ×S^{d−1})}
and Σ‖F_{lm}‖²_{L²} < ∞. Now use Plancherel; the same for N_a. ∎

*Numerical check* (`code_blind_BC/multiplier_check.py`): direct quadrature of q_l^(ξ) from the definition of q agrees with (ii) to relative error 10^{−14}
for (d,s,a) = (3,1.6,0.4), (5,3.2,1.7), (6,4.5,3.3), (9,5.3,4.2), l ∈ {0,1,3,6}, several ξ.

For η > 0 the number in braces in (2.2) is a positive number times e^{iΦ}, where, with θ(y) = θ(y;η) = arg Γ(y+iη),

(2.3) Φ = arctan(η/x_0) − Θ(x;σ,b;η),  Θ(x;σ,b;η) := θ(x+σ)+θ(x+b)−θ(x)−θ(x+σ+b).

So q_l^(ξ) > 0 as soon as 0 < Θ(x;σ,b;η) < π/2+arctan(η/x_0) (then −π/2 < Φ < π/2). For ξ < 0 use that q_l^ is even; for ξ = 0,
q_l^(0) = τ^{−1}(τ−b)g_l^(ib) > 0.

## B.3 Arguments of Gamma functions; proof of B4
Fix η > 0. θ(y) = arg Γ(y+iη), y > 0, is the continuous branch with value 0 at η = 0. From ψ = Γ'/Γ, ψ(z) = −γ+Σ_{n≥0}(1/(n+1)−1/(n+z)):
θ'(y) = Im ψ(y+iη) = Σ_{n≥0}η/((n+y)²+η²), θ''(y) = −m(y), m(y) = Σ_{n≥0}2(n+y)η/((n+y)²+η²)² > 0. So θ is increasing and strictly concave on
(0,∞); it has a finite limit θ(0) := θ(0+) = θ(1)−π/2, because Γ(z+1) = zΓ(z) gives θ(y+1)−θ(y) = arctan(η/y). We read arctan(η/0) = π/2.

**Lemma B.3.** Let x ≥ 0, σ, b > 0, η > 0 (here σ, b are arbitrary positive numbers).
(i) Θ(x;σ,b;η) = ∫_0^σ∫_0^b m(x+u+v)dv du > 0. It is symmetric in σ, b, increasing in σ and in b; for fixed σ+b it is largest at σ = b.
(ii) For n ∈ ℕ: Θ(x;n,b;η) = Σ_{k=0}^{n−1}[arctan(η/(x+k)) − arctan(η/(x+b+k))].

*Proof.* (i) The formula is the fundamental theorem of calculus, twice; for fixed sum, Θ = θ(x+σ)+θ(x+b)+const and θ is concave. (ii) Θ(x;n,b) =
[θ(x+n)−θ(x)] − [θ(x+b+n)−θ(x+b)] and θ(y+n)−θ(y) = Σ_{k<n}arctan(η/(y+k)). ∎

**Lemma B.4.** Ψ(x,η) := Σ_{k=1}^4 arctan(η/(x+k)) − Σ_{k=0}^4 arctan(η/(x+19/4+k)) lies in (−π/2, π/2) for all real x ≥ 0, η ≥ 0.

*Proof (exact arithmetic).* Ψ is the continuous argument, equal to 0 at η = 0, of W = Π_{k=1}^4(x+k+iη)·Π_{k=0}^4(x+19/4+k−iη). So it is enough that
Re W > 0 for all x, η ≥ 0. Expanding (`code_blind_BC/b4_exact.py`), with u = η²:

4^5 Re W = 1024x^9 + 44800x^8 + (4096u+842880)x^7 + (158720u+8920800)x^6 + (6144u²+2385280u+58292052)x^5
 + (207360u²+17842400u+242630115)x^4 + (4096u³+2241920u²+69644888u+639031370)x³
 + (117760u³+9332000u²+131403870u+1017815225)x² + (1024u^4+699520u³+11746052u²+82656530u+878489574)x + q_0(u),
q_0(u) = 24320u^4+410400u³−2175405u²−24507625u+307245960.

All coefficients of x, x², …, x^9 are ≥ 0, and
q_0(u) = 5·[ 4864(u²+(135/16)u−85)² + 45524u² + 2075275u + 26306792 ] > 0 for u ≥ 0.
(Check: 4864·(135/16)² = 346275, 346275−2·85·4864 = −480605 = −435081−45524; 2·(135/16)·85·4864 = 6976800 = 4901525+2075275; 4864·85² = 35142400 =
61449192−26306792; and −2175405/5 = −435081, −24507625/5 = −4901525, 307245960/5 = 61449192, 410400/5 = 82080 = 2·(135/16)·4864.) ∎

**Proposition B.5 (= B4).** If d ≤ 19 and 1 < s < d−1, then 0 < Θ(l/2;σ,τ;η) < π for all integers l ≥ 0 (indeed for all real l ≥ 0) and all η > 0. For d = 20,
s = 11, l = 0, η = 3 one has Θ > π.

*Proof.* The lower bound is Lemma B.3(i). Let x = l/2. Since σ+τ = d/2 ≤ 19/2, Lemma B.3(i) gives
Θ(x;σ,τ) ≤ Θ(x;d/4,d/4) ≤ Θ(x;19/4,19/4) ≤ Θ(x;5,19/4), and by (ii) the last number is arctan(η/x)+Ψ(x,η) < π/2+π/2.
For d = 20, s = 11 we have σ = τ = 5 and Θ(0;5,5;3) = Σ_{k=0}^4[arctan(3/k)−arctan(3/(5+k))] ∈ (0,5π/2) is an argument of
Π_{k=0}^4(k+3i)(5+k−3i) = −17520300 − 8100i, i.e. it is π+arctan(8100/17520300) modulo 2π, hence equal to it, and > π. ∎

(Numerically: sup_{l,η}Θ = 3.0101 for d = 19, s = 10.5, at l = 0, η ≈ 2.64, and 3.14488 = π+0.0033 for d = 20, s = 11, at l = 0, η ≈ 2.82.)

**Lemma B.6 (positivity).** Let 0 < b < τ, x_0 = (τ−b)/2, x ≥ x_0, η > 0, σ = (d+1−s)/2. Then 0 < Θ(x;σ,b;η) < π/2+arctan(η/x_0) in each of the cases
(a) b ≤ 2; (b) σ ≤ 2; (c) σ+b ≤ 19/2; (d) σ ≤ 4 and b ≤ (τ+1)/2.

*Proof.* Use Lemma B.3 and arctan(η/x) ≤ arctan(η/x_0).
(a) Θ(x;σ,b) ≤ Θ(x;σ,2) < arctan(η/x)+arctan(η/(x+1)) < arctan(η/x_0)+π/2. (b) The same with the roles of σ and b exchanged.
(c) As in B4: Θ(x;σ,b) ≤ Θ(x;19/4,19/4) ≤ Θ(x;5,19/4) = arctan(η/x)+Ψ(x,η) < arctan(η/x_0)+π/2.
(d) Θ(x;σ,b) ≤ Θ(x;4,b) = Σ_{k=0}^3[arctan(η/(x+k))−arctan(η/(x+b+k))]. The condition b ≤ (τ+1)/2 means b ≤ 1+2x_0 ≤ 1+2x, so x+b+k ≤ 3x+1+k and
Θ(x;σ,b) ≤ arctan(η/x) + Σ_{k=1}^3[arctan(η/(x+k))−arctan(η/(3x+k))] − arctan(η/(3x+4)).
If v ≤ u ≤ 3v, then arctan u−arctan v = arctan((u−v)/(1+uv)) ≤ arctan(½(√(u/v)−√(v/u))) ≤ arctan(½(√3−1/√3)) = π/6. With u = η/(x+k), v = η/(3x+k) the sum of
the three brackets is ≤ π/2. The last term is negative. ∎

## B.4 Coercivity
**Proposition B.7.** Let 0 < a < s−1 and let b = a/2 satisfy one of (a)–(d) of Lemma B.6. There is c_0 = c_0(d,s,a) > 0 with B_a(ν) ≥ c_0N_a(ν) for every finite
ν ≥ 0 with compact support in ℝ^d∖{0} and ∬|x−y|^{1−s}dνdν < ∞.

*Proof.* Step 1: q_l^(ξ) ≥ c_0 g_l^(ξ) for all l ≥ 0, ξ ∈ ℝ. Put R_l(ξ) = q_l^(ξ)/g_l^(ξ), a continuous even function of ξ. By (2.3) and Lemma B.6 (with x = x_0+l/2 ≥ x_0)
R_l(ξ) > 0 for all l, ξ. We show

(4.1) R_l(ξ) = 1 − b/τ + (2bσ/τ)·ξ²/(l²+ξ²) + O((l²+ξ²)^{−1/2}) as l²+ξ² → ∞.

Since b < τ, this gives R_l(ξ) ≥ (1−b/τ)/2 for l²+ξ² ≥ N², and on the compact set l ≤ N, |ξ| ≤ N the minimum of R_l is positive; so inf R_l > 0.
Proof of (4.1): let ζ = (l+iξ)/2, Re ζ ≥ 0. By Lemma B.2(i) g_l^(ξ+ib)/g_l^(ξ) is the product

Γ(ζ+(τ−b)/2)/Γ(ζ+τ/2) · Γ(ζ̄+(τ+b)/2)/Γ(ζ̄+τ/2) · Γ(ζ+(d−τ)/2)/Γ(ζ+(d−τ−b)/2) · Γ(ζ̄+(d−τ)/2)/Γ(ζ̄+(d−τ+b)/2).

For fixed real A, B, Γ(z+A)/Γ(z+B) = z^{A−B}(1+(A−B)(A+B−1)/(2z)+O(|z|^{−2})) as |z| → ∞, uniformly in |arg z| ≤ π/2 (DLMF 5.11.13). The powers cancel, and the
terms of order one add up to (b/4)[(d−τ−b/2−1)−(τ−b/2−1)]ζ^{−1} + (b/4)[(τ+b/2−1)−(d−τ+b/2−1)]ζ̄^{−1} = (bσ/2)(1/ζ−1/ζ̄) = −2ibσξ/(l²+ξ²). So
g_l^(ξ+ib)/g_l^(ξ) = 1−2ibσξ/(l²+ξ²)+O((l²+ξ²)^{−1}); multiply by (τ−b+iξ)/τ and take the real part.

Step 2: smooth densities. For dν = f dx, f ∈ C_c^∞(ℝ^d∖{0}), f ≥ 0, the claim follows from Step 1 and Lemma B.2(iii).

Step 3: general ν. Let ν_ε = ν*ϱ_ε with a standard mollifier ϱ_ε. For small ε all supports lie in one compact set 𝒦 ⊂ ℝ^d∖{0}. We have
B_a(ν_ε) = ∬Q^ε dνdν, Q^ε(x,y) = ∬Q_a(x+εu,y+εv)ϱ(u)ϱ(v)du dv → Q_a(x,y) for x ≠ y, and |Q^ε(x,y)| ≤ C_𝒦∬|x−y+ε(u−v)|^{1−s}ϱ(u)ϱ(v)du dv ≤ C'|x−y|^{1−s}
(clear if |x−y| ≥ 4ε; if |x−y| < 4ε the integral is ≤ Cε^{−d}∫_{|z|≤6ε}|z|^{1−s}dz = C'ε^{1−s} ≤ C''|x−y|^{1−s}, as 0 < s−1 < d). The diagonal is a ν×ν-null set because the
energy is finite. By dominated convergence B_a(ν_ε) → B_a(ν), and in the same way N_a(ν_ε) → N_a(ν). ∎

(Numerically, `coercivity_check.py`: in all 15 tested cases (d,s,a) with one of (a)–(d) the computed minimum of R_l is ≥ 1−a/(s−1) = lim_{l→∞}R_l(0) up to rounding; for d = 20, s = 11, a = 9.99, where
none of (a)–(d) holds, it is negative, at l = 0, ξ ≈ 5.64.)

## B.5 Decay of the energy
**Proposition B.8.** Let a be as in Proposition B.7, let μ be nice, reflectionless, ∫(1+|x|)^{−s}dμ < ∞. There is C_1 = C_1(d,s,a) with

(5.1) sup_{0<r≤R} r^{−a}E(p,r) ≤ C_1[R^{−a}E(p,4R) + R^{s+1−a}T_p(4R)²] for all p ∈ ℝ^d, R > 0.

*Proof.* The hypotheses are translation invariant; let p = 0, E(r) = E(0,r), T = T_0(4R), φ = φ_a. Let 0 < ρ < R/8 and χ(x) = α(|x|/ρ)β(|x|/R), where α = 0 on [0,1],
α(r) = r−1 on [1,2], α = 1 on [2,∞), and β is as in B.1. So χ = 1 for 2ρ ≤ |x| ≤ R, supp χ ⊂ {ρ ≤ |x| ≤ 2R}, χ²φ ∈ Lip_0(ℝ^d;ℝ^d). Let ν = χμ; its energy is finite by
(0.1). From the algebraic identity

χ(x)²φ(x)−χ(y)²φ(y) = χ(x)χ(y)(φ(x)−φ(y)) + (χ(x)−χ(y))(χ(x)φ(x)+χ(y)φ(y))

and Lemma B.1 for χ²φ (all integrals converge absolutely, cf. the proof of Lemma B.1), and by the symmetry x ↔ y,

B_a(ν) = −2∬(χ(x)−χ(y))χ(x)φ(x)·K(x−y)dμdμ ≤ 2J, J := ∬|χ(x)−χ(y)|χ(x)|x|^{1−a}|x−y|^{−s}dμ(x)dμ(y).

Put A = N_a(ν) < ∞, e = R^{−a}E(4R), S = ∫χ(x)|x|^{1−a}dμ(x), κ = (s+1−a)/2 > 1. In the rest of the proof o(1) is a quantity that tends to 0 as ρ → 0 with R, μ fixed.

*Bound for S.* For 2ρ ≤ r ≤ R/2 let m(r) = μ({r < |x| ≤ 2r}). There χ = 1, so A ≥ (2r)^{−a}(4r)^{1−s}m(r)², m(r) ≤ CA^{1/2}r^{(s−1+a)/2}. Hence the shell r < |x| ≤ 2r contributes
to S at most Cr^{1−a}m(r) ≤ CA^{1/2}r^κ; summing over r = 2^jρ ≤ R/2, j ≥ 1, gives ≤ CA^{1/2}R^κ. The part ρ ≤ |x| ≤ 2ρ gives ≤ Cρ^{1−a}Λ(2ρ)^s = o(1). The part
R/2 ≤ |x| ≤ 2R gives ≤ CR^{1−a}μ(B_{2R}) ≤ CR^{1−a}R^{(s−1)/2}E(4R)^{1/2} = CR^κe^{1/2} by (0.2). So

(5.2) S ≤ CR^κ(A^{1/2}+e^{1/2}) + o(1).

*Bound for J.* (1) |y| > 4R: χ(y) = 0, |x−y| ≥ |y|/2; this part is ≤ 2^sS·T.
For |y| ≤ 4R use |χ(x)−χ(y)| ≤ |β(|x|/R)−β(|y|/R)| + |α(|x|/ρ)−α(|y|/ρ)|.
(2) The β-difference is ≤ min(1,|x−y|/R) and vanishes unless max(|x|,|y|) > R. If |x| ≥ R/2, then |x|^{1−a} ≤ CR^{1−a} on supp χ, and the integral is
≤ CR^{−a}∬_{B_{4R}²}|x−y|^{1−s}dμdμ = Ce. If |x| < R/2, then |y| > R, |x−y| ≥ R/2, and the integral is
≤ C S·R^{−s}μ(B_{4R}) ≤ CS·R^{−s+(s−1)/2}E(4R)^{1/2} = CS·R^{−κ}e^{1/2}.
(3) The α-difference is ≤ min(1,|x−y|/ρ) and vanishes unless min(|x|,|y|) < 2ρ. If |x|, |y| < 4ρ, the integral is ≤ Cρ^{−a}E(4ρ) ≤ Cρ^{−a}Λρ·Λρ^s = o(1). If |x| < 2ρ,
4ρ ≤ |y| ≤ 4R, it is ≤ Cρ^{1−a}μ(B_{2ρ})∫_{4ρ≤|y|≤4R}|y|^{−s}dμ ≤ CΛ²ρ^{s+1−a}(1+log(R/ρ)) = o(1). If |y| < 2ρ, 4ρ ≤ |x| ≤ 2R, it is
≤ Cμ(B_{2ρ})∫_{4ρ≤|x|≤2R}|x|^{1−a−s}dμ(x) ≤ CΛ²ρ^s(ρ^{1−a}+R^{1−a})(1+log(R/ρ)) = o(1). (Dyadic shells: μ({r<|x|≤2r}) ≤ Λ(2r)^s; recall a < s+1.)

*Conclusion.* With T̃ = R^κT, Proposition B.7, (1)–(3) and (5.2),

c_0A ≤ B_a(ν) ≤ 2J ≤ C[ST + e + S R^{−κ}e^{1/2}] + o(1) ≤ C[(A^{1/2}+e^{1/2})(T̃+e^{1/2}) + e] + o(1)(1+A^{1/2}),

(the factor o(1) multiplies T and R^{−κ}e^{1/2}, which do not depend on ρ), so A ≤ C(e+T̃²)+o(1) by Cauchy's inequality. For r ≤ R,
A ≥ r^{−a}∬_{2ρ<|x|,|y|<r}|x−y|^{1−s}dμdμ, which tends to r^{−a}E(r) as ρ → 0 (μ({0}) = 0). This is (5.1). ∎

## B.6 The bootstrap
**Theorem B.9.** Let 1 < s < d−1, 0 < a < s−1, b = a/2, and suppose one of (a)–(d) in Lemma B.6 holds. If μ is nice and reflectionless and
limsup_{R→∞}R^{−g}μ(B(0,R)) < ∞ for some g < a, then μ = 0.

*Proof.* We may increase g, so let 0 < g < a, and μ(B_R) ≤ C_0R^g for R ≥ 1. Below C may depend also on Λ, C_0, g. Since g < s, ∫(1+|x|)^{−s}dμ < ∞, so Proposition B.8 applies.
Let R ≥ 1 and |p| ≤ R. If |y−p| > 8R then |y| > 7R and |y−p| ≥ |y|/2, so T_p(8R) ≤ C∫_{|y|>7R}|y|^{−s}dμ ≤ CR^{g−s}. By (5.1) with 2R in place of R, for 0 < r ≤ 2R

(6.1) r^{−a}E(p,r) ≤ C·M(R)², M(R)² := R^{−a}E(0,9R)+R^{−γ}, γ := (s−1−g)+(a−g) > 0

(B(p,8R) ⊂ B_{9R}, and R^{s+1−a}R^{2g−2s} = R^{−γ}). By (0.2), μ(B(p,r)) ≤ CM r^{(s−1+a)/2} for r ≤ 2R. Put k = (s−1+a)/2; k < s−1 since a < s−1. For x ∈ B_R, by the
layer cake formula and niceness,

∫_{B_R}|x−y|^{1−s}dμ(y) ≤ (s−1)∫_0^∞r^{−s}μ(B(x,r)∩B(x,2R))dr ≤ C∫_0^∞min(1, M r^{k−s})dr ≤ C'M^{1/(s−k)},

because k−s < −1 (split at r = M^{1/(s−k)}). Here s−k = (s+1−a)/2. Integrate over x ∈ B_R:

E(0,R) ≤ CR^g(M(R)²)^{δ}, δ := 1/(s+1−a) ∈ (0,1/2).

So e(R) := R^{−a}E(0,R) satisfies

(6.2) e(R) ≤ CR^{−(a−g)}(e(9R)+R^{−γ})^δ, R ≥ 1.

A priori e(R) ≤ R^{−a}2sΛRμ(B_R) ≤ CR^{β_0}, β_0 := 1. If e(R) ≤ CR^β for all R ≥ 1 with some β ≥ 0, then (6.2) gives e(R) ≤ C'R^{β'} with β' = δβ−(a−g) ≤ β/2−(a−g). After finitely
many steps the exponent is negative, so e(R) → 0 as R → ∞. Now (5.1) with p = 0 and R → ∞ gives, for each fixed r,
r^{−a}E(0,r) ≤ C[e(4R)+R^{−γ}] → 0. So E(0,r) = 0, and μ(B_r) = 0 by (0.2), for every r. ∎

**Proof of B1.** Let g < s−1 and suppose limsup R^{−g}μ(B(0,R)) < ∞. Choose a with max(g,0) < a < s−1; b = a/2 < τ. If s ≤ 5 then b < τ ≤ 2: case (a). If s ≥ d−3 then
σ ≤ 2: case (b). If d ≤ 19 then σ+b < σ+τ = d/2 ≤ 19/2: case (c). By Theorem B.9 μ = 0, a contradiction. ∎
**Proof of B2.** Let s ≥ 5, g < 4. Choose max(g,0) < a < 4 ≤ s−1; b < 2: case (a). ∎
**Proof of B3.** If s = 3 the claim is contained in B1 ((s+1)/2 = 2 = s−1). Let s > 3, s ≥ d−7, g < (s+1)/2. Take a = (s+1)/2 (if g < 0 as well); a < s−1 because s > 3,
b = (s+1)/4 = (τ+1)/2, σ = (d+1−s)/2 ≤ 4: case (d). ∎

**Remarks.** 1. The threshold a < s−1 is natural: 1−a/(s−1) is the minimum of the principal symbol (4.1). 2. Case (c) with b < min(τ, 19/2−σ) proves a little more than the
statements: for every d and 1 < s < d−1, limsup R^{−g}μ(B(0,R)) = ∞ for all g < min(s−1, s+18−d). For d ≤ 19 this is B1; for d = 20, for example, it gives all g < s−2,
which is better than B2 and B3 for 6 < s < 17.

# Part C

## C.0 Hypotheses and a correction
d ≥ 2, d−1 < s < d, α = d+1−s ∈ (1,2), s' = s−d+1 = 2−α ∈ (0,1). So s−1 = d−α and K = −(s−1)^{−1}∇|x|^{α−d}. The standing hypothesis is

(H) μ ≥ 0 is a locally finite Borel measure, μ ≠ 0, ∫(1+|x|)^{−s−1}dμ < ∞; F(x) = ∫[K(x−y)−1_{|y|>1}K(−y)]dμ(y)+κ_0 is a.e. equal to a continuous function, again
called F, and F = 0 on Λ := supp μ.

**Correction to the statement.** With "nice" as in the section Notation (μ(B(x,r)) ≤ Λr^s for *all* balls) the hypotheses of Part C exclude the measures in the
conclusions: m_d(B(0,r)) = cr^d, and (x_d)_+^{(s−d+1)/2}dx gives B(0,r) the mass cr^{(s+d+1)/2}; both exponents are > s. So C1–C3, read literally, are true but only say
that no such μ exists. The word "nice" should be replaced by "locally finite". (A bound μ(B(x,r)) ≤ Λr^s for r ≤ 1 only is still too strong for the half-space measure, whose
density is unbounded; it would have to be local, with Λ depending on the bounded region.) Below niceness is never used; C1–C3 are proved under (H), and this contains
the literal statements.

Notation: Ω = ℝ^d∖Λ (open), D_R = Ω∩B_R. (−Δ)^{α/2} is the fractional Laplacian, Δ^{α/2} = −(−Δ)^{α/2}. For v with ∫|v|(1+|x|)^{−d−α}dx < ∞ the distribution
(−Δ)^{α/2}v is ϕ ↦ ∫v(−Δ)^{α/2}ϕ dx, ϕ ∈ C_c^∞; recall |(−Δ)^{α/2}ϕ(x)| ≤ C_ϕ(1+|x|)^{−d−α} and ∫(−Δ)^{α/2}ϕ dx = 0.
[BKK] = Bogdan–Kulczycki–Kwaśnicki, PTRF 140 (2008), numbers as in arXiv:math/0607561v2.

## C.1 The equation
**Lemma C.1.** Assume (H). (i) The integral in F converges absolutely for a.e. x, and ∫|F(x)|(1+|x|)^{−d−α}dx < ∞.
(ii) There is A = A(d,s) > 0 with ∫F_j(−Δ)^{α/2}ϕ dx = A∫∂_jϕ dμ for ϕ ∈ C_c^∞(ℝ^d), that is, (−Δ)^{α/2}F_j = −A∂_jμ in 𝒟'(ℝ^d). In particular (−Δ)^{α/2}F_j = 0 in 𝒟'(Ω).
(iii) ∂_iF_j = ∂_jF_i in 𝒟'(ℝ^d). (iv) If F is constant, then μ = c·m_d.
(v) F ∈ C^1(Ω), and for a unit vector e, ∂_e(F·e)(x) = ∫(∂_e(K·e))(x−y)dμ(y) for x ∈ Ω.

*Proof.* (i) Let h(y) = ∫|K(x−y)−1_{|y|>1}K(−y)|(1+|x|)^{−d−α}dx. By Tonelli it is enough that h(y) ≤ C(1+|y|)^{−s−1}. For |y| ≤ 1 this is clear (s < d). Let |y| > 1. For |x| ≤ |y|/2,
|K(x−y)−K(−y)| ≤ C|x||y|^{−s−1}, and ∫|x|(1+|x|)^{−d−α}dx < ∞ because α > 1. For |x| > |y|/2 the integrand is at most (|x−y|^{−s}+|y|^{−s})C|x|^{−d−α}, and the integral of this over
|y|/2 < |x| ≤ 2|y| and over |x| > 2|y| is ≤ C|y|^{−s−α} ≤ C|y|^{−s−1}.
(ii) Let g = (−Δ)^{α/2}ϕ. By (i), Fubini and ∫g = 0, ∫F_jg dx = ∫(∫K_j(x−y)g(x)dx)dμ(y). By [BKK, (11),(12)], ∫|x−y|^{α−d}g(x)dx = A_0ϕ(y), A_0 = 1/𝒜_{d,α} > 0. As
K_j = −(s−1)^{−1}∂_j|·|^{α−d} is locally integrable (s < d), ∫K_j(x−y)g(x)dx = (s−1)^{−1}∂_{y_j}∫|x−y|^{α−d}g(x)dx = A∂_jϕ(y), A = A_0/(s−1).
(iii) K is the gradient of a W^{1,1}_loc function, so ∫[K_j(x−y)∂_iϕ(x)−K_i(x−y)∂_jϕ(x)]dx = 0 for every y; constants also integrate to 0 against ∂_iϕ. Use Fubini.
(iv) By (ii) all ∂_jμ vanish, since ∫(−Δ)^{α/2}ϕ dx = 0. So μ is translation invariant. (v) For x, x' in a ball B with closure in Ω, F(x)−F(x') = ∫[K(x−y)−K(x'−y)]dμ(y), and
|∇K(x−y)| ≤ C|x−y|^{−s−1} ≤ C_B(1+|y|)^{−s−1} for y ∈ Λ, x ∈ B; differentiate under the integral. ∎

## C.2 The mean value property
In this section and in C.3 the dimension is n ≥ 1 (we need n = d and n = 1), 1 < α < 2, Ω ⊂ ℝ^n is open, D_R = Ω∩B_R. For a bounded open D and x ∈ D let ω_D^x be the
harmonic measure, i.e. the law of X_{τ_D} for the isotropic α-stable process started at x; P_D(x,y) is the Poisson kernel of D. We use from [BKK]:
(22) if D ⊂ D', D' a ball, then ω_D^x(dy) = P_D(x,y)dy on D'^c; (19) ω_U^x ≤ ω_D^x on D^c if U ⊂ D; (18) for U ⊂ D, ω_D^x(A) = ω_U^x(A)+∫_{D∖U}ω_D^y(A)ω_U^x(dy), A ⊂ D^c;
(20) ∫_D G_D(x,v)Δ^{α/2}ϕ(v)dv = ∫[ϕ(y)−ϕ(x)]ω_D^x(dy) for ϕ ∈ C_c^∞(ℝ^n); and: if D_k ↑ D (bounded), then ω_{D_k}^x → ω_D^x weakly (quoted there before (20) from Landkof).
By (19), (22) and the explicit kernel (3) of the ball: if D ⊂ B_R then ω_D^x(dy) ≤ C(x,R)|y|^{−n−α}dy on |y| ≥ 2R.

**Lemma C.2.** Let v ∈ C(ℝ^n), ∫|v|(1+|x|)^{−n−α}dx < ∞, v = 0 on Ω^c, (−Δ)^{α/2}v = 0 in 𝒟'(Ω). Then v(x) = ∫v dω^x_{D_R} for all R > 0, x ∈ D_R (absolutely convergent).

*Proof.* Step 1: U open, Ū ⊂ Ω compact, x ∈ U. Let v^ε = v*ϱ_ε. It is smooth, has the same integrability, and for small ε (−Δ)^{α/2}v^ε = 0 pointwise on a neighbourhood of Ū. Let
ζ_N ∈ C_c^∞, 0 ≤ ζ_N ≤ 1, ζ_N = 1 on B_N. For w ∈ U and large N, |Δ^{α/2}(ζ_Nv^ε)(w)| = |Δ^{α/2}((ζ_N−1)v^ε)(w)| ≤ C∫_{|y|>N}|v^ε(y)||y|^{−n−α}dy → 0 uniformly in w. Put ϕ = ζ_Nv^ε in (20)
(D = U; ∫G_U(x,w)dw < ∞) and let N → ∞; by the bound for ω_U^x at infinity and dominated convergence, v^ε(x) = ∫v^εdω_U^x. Let ε → 0: v^ε → v locally uniformly, and
∫_{|y|>N}|v^ε||y|^{−n−α}dy ≤ C∫_{|y|>N−1}|v||y|^{−n−α}dy is small uniformly in ε < 1. So v(x) = ∫v dω_U^x.
Step 2: apply this to U_k = {y ∈ D_R: dist(y,D_R^c) > 1/k} ↑ D_R. As v is continuous, ω^x_{U_k} → ω^x_{D_R} weakly and the tails |y| > N are uniformly small, we may let k → ∞. ∎

## C.3 Nonnegative solutions are unique up to a factor
Let 𝓗(Ω) be the set of Borel functions u: ℝ^n → [0,∞) with u = 0 on Ω^c and u(x) = ∫u dω^x_{D_R} for all R > 0, x ∈ D_R.

**Lemma C.3.** Any two elements of 𝓗(Ω)∖{0} are proportional, and they are > 0 on Ω.

*Proof.* Let u ∈ 𝓗(Ω). Since D_R^c = B_R^c∪Ω^c and u = 0 on Ω^c, (22) gives for x ∈ D_R

(3.1) u(x) = ∫_{B_R^c}P_{D_R}(x,y)u(y)dy = P_{D_R}[λ_R](x), λ_R = 1_{B_R^c}u dy.

By Harnack's inequality [BKK, Lemma 3: P_D[λ](x_1) ≤ c_{x_1,x_2}P_D[λ](x_2) for all x_1, x_2 ∈ D, D open, not necessarily connected], u ≡ 0 if u vanishes at one point of Ω.
Let u_1, u_2 ∈ 𝓗(Ω)∖{0}, x_1, x_2 ∈ Ω, R > 2max(|x_1|,|x_2|). The uniform boundary Harnack principle [BKK, Theorem 1 in the form (44): P_D[λ](x_1)P_D[ρ](x_2) ≤
C_{n,α}P_D[ρ](x_1)P_D[λ](x_2) for x_1, x_2 ∈ D∩B_{R/2} and nonnegative measures λ, ρ on B_R^c, with C_{n,α} independent of D and R], applied to D = D_R and (3.1), gives
u_1(x_1)u_2(x_2) ≤ C u_2(x_1)u_1(x_2). So the function h = u_1/u_2 on Ω satisfies sup h ≤ C inf h; hence m := inf h ∈ (0,∞). The function w = u_1−mu_2 is ≥ 0 and belongs
to 𝓗(Ω). If w ≠ 0, the same inequality for the pair w, u_2 gives inf_Ω(w/u_2) ≥ C^{−1}sup_Ω(w/u_2) > 0; but inf(w/u_2) = inf h − m = 0. So w = 0. ∎

(This replaces the use of Lemma 8 of [BKK], which is a refinement of the same principle.)

## C.4 Rigidity: a field of constant direction
**Lemma C.4.** Assume (H) and F = cM with a constant vector c ≠ 0 and a continuous M: ℝ^d → [0,∞), M ≢ 0. Then, after a rigid motion, μ = C(x_d)_+^{(s−d+1)/2}dx and
F = C'((x_d)_−)^{α/2}e_d with constants C, C' > 0.

*Proof.* (a) Let e = c/|c|, t = x·e, and v ⊥ e. As F·v = 0, Lemma C.1(ii) gives ∂_vμ = 0; so μ is invariant under translations in e^⊥, μ = ν⊗m_{d−1} in the coordinates
(t,x') ∈ ℝ×e^⊥, ν ≠ 0 locally finite on ℝ. By Lemma C.1(iii) ∂_v(F·e) = ∂_e(F·v) = 0; so F·e = f(t) with f = |c|M ≥ 0 continuous on ℝ. Let S = supp ν; Λ = S×e^⊥, S is
closed and nonempty, f = 0 on S, S ≠ ℝ since f ≢ 0. Integrating (H) and Lemma C.1(i) in x' we get ∫(1+|t|)^{−s'−1}dν < ∞ and ∫|f|(1+|t|)^{−1−α}dt < ∞.
(b) *f is strictly decreasing on each component of ℝ∖S.* Let ω = ∫_{ℝ^{d−1}}(1+|w|²)^{−(s+1)/2}dw < ∞ (s+1 > d−1). Then ∫_{e^⊥}(K·e)(t,x')dx' = ω sgn(t)|t|^{−s'} for t ≠ 0, and by Lemma C.1(v)
and Fubini (|∇K| ≤ C|·|^{−s−1} is integrable on the planes t = const ≠ 0) f'(t) = −s'ω∫|t−u|^{−s'−1}dν(u) < 0 for t ∉ S.
(c) *S = [p,∞).* If (p,q) is a bounded component of ℝ∖S, then f(p) = f(q) = 0 contradicts (b). If (q,∞) is a component, q ∈ S, then f(q) = 0 and (b) give f < 0 on (q,∞), a
contradiction to f ≥ 0. So ℝ∖S = (−∞,p). Translate so that p = 0. Then f > 0 on (−∞,0), f = 0 on [0,∞).
(d) *f = C'(t_−)^{α/2}.* For ϕ ∈ C_c^∞(ℝ^d) put Φ(t) = ∫_{e^⊥}ϕ(t,x')dx'. Then ∫_{e^⊥}(−Δ)^{α/2}ϕ dx' = (−d²/dt²)^{α/2}Φ (Fourier transform on the line ξ' = 0). So Lemma C.1(ii) for the
direction e reads

(4.1) (−d²/dt²)^{α/2}f = −Aν' in 𝒟'(ℝ).

Hence f satisfies the hypotheses of Lemma C.2 with n = 1 and Ω = (−∞,0), and f ∈ 𝓗((−∞,0)). The function h(t) = (t_−)^{α/2} is also in 𝓗((−∞,0)): it is continuous, 0 on [0,∞),
its growth is α/2 < α, and (−d²/dt²)^{α/2}h = 0 in 𝒟'((−∞,0)). For the last claim: by [BKK, (24)] s_r(t) = b_α(−t(2r+t))_+^{α/2} is s_D(t) = ∫G_D(t,u)du for D = (−2r,0), so
∫s_r(−d²/dt²)^{α/2}ϕ dt = ∫ϕ dt for ϕ ∈ C_c^∞(D) by (11) there; (2r)^{−α/2}s_r → b_αh pointwise, with the bound b_α|t|^{α/2}; so ∫h(−d²/dt²)^{α/2}ϕ dt = lim(2r)^{−α/2}b_α^{−1}∫ϕ dt = 0.
By Lemma C.3 f = C'h, C' > 0.

(e) *ν.* For t > 0, (−d²/dt²)^{α/2}h(t) = −𝒜∫_{−∞}^0|u|^{α/2}(t−u)^{−1−α}du = −𝒜B t^{−α/2}, with 𝒜 = 𝒜_{1,−α} > 0, B = ∫_0^∞w^{α/2}(1+w)^{−1−α}dw. By (4.1) ν' = (C'𝒜B/A)t^{−α/2} on (0,∞), so
ν = C t_+^{1−α/2}dt + C_3 1_{t>0}dt + a_0δ_0 with C = C'𝒜B/(A(1−α/2)) > 0 (ν = 0 on (−∞,0)). Then ν' = C(1−α/2)t_+^{−α/2} + C_3δ_0 + a_0δ_0'. By (4.1) ν' is homogeneous of degree
α/2−α = −α/2, like t_+^{−α/2}; δ_0 and δ_0' are homogeneous of degree −1 and −2, and −α/2 ∈ (−1,−1/2). So C_3 = a_0 = 0. Finally 1−α/2 = (s−d+1)/2. ∎

(The fact on the line that the statement allows to use is therefore not needed: here f has one sign, and this makes the classification on the line elementary.)

## C.5 Proof of C2 and C1
**Proof of C2 (under (H) and (G)).** If Ω = ∅ then F ≡ 0 and μ = c·m_d by Lemma C.1(iv). Let Ω ≠ ∅, x_0 ∈ Ω the point in (G). Fix j. By Lemma C.1 the function F_j satisfies the
hypotheses of Lemma C.2 (n = d). For R > 0 let u_R(x) = ∫|F_j|dω^x_{D_R} for x ∈ D_R, u_R = |F_j| elsewhere. For x_0 ∈ D_R, u_R(x_0) = E_{x_0}|F_j(X_{τ(R)})|.
 – |F_j| ≤ u_R, by Lemma C.2.
 – For R < R' and x ∈ D_R, (18) with U = D_R, D = D_{R'} gives u_{R'}(x) = ∫u_{R'}dω^x_{D_R}. So u_{R'} ≥ ∫|F_j|dω^x_{D_R} = u_R on D_R; elsewhere u_{R'} ≥ |F_j| = u_R.
So u := lim_{R→∞}u_R exists in [0,∞], u ≥ |F_j|, u = 0 on Λ, and by monotone convergence u(x) = ∫u dω^x_{D_R} for all R and x ∈ D_R. By (G) u(x_0) < ∞. As in (3.1),
u = P_{D_R}[1_{B_R^c}u dy] on D_R, so Harnack's inequality [BKK, Lemma 3] gives u(x) ≤ c_{x,x_0}u(x_0) < ∞ for all x ∈ Ω. Hence u ∈ 𝓗(Ω), and also F_j+u ∈ 𝓗(Ω) (it is ≥ 0, zero on Λ,
and satisfies the mean value property by Lemma C.2). By Lemma C.3 there is one function M ∈ 𝓗(Ω), the same for all j, such that F_j+u and u are multiples of M; so
F_j = c_jM with c_j ∈ ℝ, i.e. F = cM, c = (c_1,…,c_d). If c = 0 (or 𝓗(Ω) = {0}), then F ≡ 0 and μ = c·m_d. If c ≠ 0, M = |F|/|c| is continuous; if M ≢ 0, Lemma C.4 gives
μ = C(x_d)_+^{(s−d+1)/2}dx after a rigid motion. ∎

**Proof of C1.** If F is bounded, (G) holds with the bound sup|F|. So C2 applies. In the second case |F| = C'((x_d)_−)^{α/2} is unbounded. So μ = c·m_d. ∎

**Second proof of C1, without the boundary Harnack principle.** Let F be bounded, Ω ≠ ∅, X the α-stable process, τ = inf{t ≥ 0: X_t ∈ Λ}, h(x) = P_x(τ = ∞). By Lemma C.2 and
the strong Markov property F_j(X_{t∧τ(R)}) is a bounded martingale under P_x; let R → ∞ (τ(R) = min(τ, exit time of B_R), and the exit times of B_R tend to ∞): F_j(X_{t∧τ}) is a bounded
martingale. It converges a.s. and in L¹, on {τ < ∞} to F_j(X_τ) = 0. Let L = limsup_{t→∞, t∈ℚ}F_j(X_t), a bounded variable invariant under time shifts, and v(x) = E_xL. By the
Markov property v = p_t*v for rational t > 0 (p_t the transition density), so |v(x)−v(x')| ≤ ‖v‖_∞‖p_t(x−·)−p_t(x'−·)‖_{L¹} → 0 as t → ∞ by scaling. So v ≡ c_j is constant, and
L = lim_{t→∞}E_x[L|𝓕_t] = lim v(X_t) = c_j a.s. (Lévy). On {τ = ∞} the limit of the martingale is L = c_j. Hence F_j(x) = c_jP_x(τ = ∞), that is, F = c·h with h ≥ 0. Suppose
F ≢ 0. Then c ≠ 0, h = |F|/|c| is continuous, and part (a) of the proof of Lemma C.4 (which uses only the equation and the curl condition) shows Λ = S×e^⊥ with e = c/|c| and
S ⊂ ℝ closed, nonempty. But X·e is a one-dimensional symmetric α-stable process with 1 < α < 2, and it hits every point a.s. Indeed, |t|^{α−1} is continuous, vanishes at 0 and is
α-harmonic on ℝ∖{0}: by scaling and symmetry look at t = 1, where the inversion u → 1/u on |u| > 1 turns PV∫(1−|u|^{α−1})|1−u|^{−1−α}du into
∫_{−1}^1[(1−|u|^{α−1})+(|u|^{α−1}−1)]|1−u|^{−1−α}du = 0. So Lemma C.2 (n = 1, Ω = ℝ∖{0}) gives |t|^{α−1} ≥ R^{α−1}P_t(exit from (−R,R) before hitting 0), and we let R → ∞.
Hence τ < ∞ a.s. and h ≡ 0, a contradiction. So F ≡ 0 and μ = c·m_d. ∎

## C.6 Proof of C3
Assume (H) and μ(rE) = r^gμ(E) for all r > 0 and Borel E.

**Step 1 (F is homogeneous).** Λ is a closed cone, so 0 ∈ Λ and F(0) = 0. Substituting y = ry' in the integral for F(rx) one finds F(rx) = r^β(F(x)+k_r) with β = g−s and a constant
vector k_r (the truncation 1_{|y'|>1/r} differs from 1_{|y'|>1} on a set where K(−y')dμ has a finite integral, y' ranging in an annulus), first for a.e. x and by continuity for all x. For
x = 0 we get k_r = 0. So F(rx) = r^βF(x). If F ≡ 0, then μ = c·m_d. Let F ≢ 0. Continuity at 0 and F(0) = 0 give β > 0. Since μ(B_r) = r^gμ(B_1), 0 < μ(B_1) < ∞, g > s > 0,
the integral ∫(1+|x|)^{−s−1}dμ is finite only if g < s+1. So **0 < β < 1**.

**Step 2 (key claim).** For every e ∈ S^{d−1} the function v = F·e satisfies v ≥ 0 on ℝ^d or v ≤ 0 on ℝ^d.
Here v is continuous, homogeneous of degree β ∈ (0,1), v = 0 on Λ, (−Δ)^{α/2}v = 0 in 𝒟'(Ω). Let a = 1−α ∈ (−1,0) and let V be the Caffarelli–Silvestre extension

V(x,y) = ∫_{ℝ^d}P_y(x−z)v(z)dz (y > 0), P_y(x) = c_{d,α}y^α(|x|²+y²)^{−(d+α)/2}, ∫P_y = 1; V(x,0) = v(x), V(x,−y) = V(x,y).

(2a) V is continuous on ℝ^{d+1} (P_y is an approximate identity and |v(z)| ≤ C|z|^β, β < α), V(rX) = r^βV(X), and div(|y|^a∇V) = 0 for y ≠ 0.
(2b) *Near Ω×{0}.* v ∈ C^∞(Ω) (Step 1 in the proof of Lemma C.2 with U a ball, and (3)), and (−Δ)^{α/2}v = 0 pointwise there. For x in a compact subset of Ω and y > 0,
V(x,y)−v(x) = (c_{d,α}/2)y^αI(x,y), I(x,y) = ∫(|z|²+y²)^{−(d+α)/2}δ_z v(x)dz, δ_zv(x) = v(x+z)+v(x−z)−2v(x), |δ_zv(x)| ≤ C min(|z|²,1+|z|^β).
As y → 0, I(x,y) → ∫|z|^{−d−α}δ_zv(x)dz = −C(−Δ)^{α/2}v(x) = 0 and |y∂_yI| ≤ Cy²∫(|z|²+y²)^{−(d+α)/2−1}min(|z|²,1+|z|^β)dz ≤ C(y^{2−α}+y²) → 0, uniformly. So
y^a∂_yV = (c_{d,α}/2)(αI+y∂_yI) → 0 locally uniformly on Ω, and ∇_xV is bounded near compact subsets of Ω×{0} (split v = ηv+(1−η)v with a cut-off η). In particular ∫|y|^a|∇V|² is finite near such sets
(|∂_yV| ≤ C|y|^{−a} and −a > 0). Integration by parts in {|y| > δ}, δ → 0, shows: if ψ is bounded, with compact support in O := ℝ^{d+1}∖(Λ×{0}), locally
Lipschitz for y ≠ 0 and ∫|y|^a|∇ψ|² < ∞, then ∫|y|^a∇V·∇ψ dX = 0.
(2c) *Energy of V^±.* Let ζ ∈ C_c^∞(ℝ^{d+1}), ε > 0. The support of (V−ε)_+ is contained in {V ≥ ε}, a closed set disjoint from Λ×{0}. So ψ = ζ²(V−ε)_+ is admissible:
∫|y|^aζ²|∇(V−ε)_+|² = −2∫|y|^aζ(V−ε)_+∇ζ·∇(V−ε)_+, hence ∫|y|^aζ²|∇(V−ε)_+|² ≤ 4∫|y|^a(V−ε)_+²|∇ζ|². Let ε → 0: V^+ ∈ H^1_loc(ℝ^{d+1},|y|^a). (Here |y|^a is locally
integrable, a > −1.) Using ψ = ζ(V−ε)_+ and ε → 0 we get

(6.1) ∫|y|^a[ζ|∇V^+|²+V^+∇V^+·∇ζ]dX = 0 for ζ ∈ C_c^∞(ℝ^{d+1}); the same for V^− (replace v by −v).

Write V = ρ^βw(ϑ), ρ = |X|, ϑ ∈ S^d, ω(ϑ) = |ϑ_{d+1}|^a. For ζ = ζ(ρ) ∈ C_c^∞((0,∞)), with W = ∫_{S^d}(w^+)²ω, E = ∫_{S^d}|∇_Sw^+|²ω, (6.1) reads
(β²W+E)∫ρ^{2β−2+a+d}ζdρ + βW∫ρ^{2β−1+a+d}ζ'dρ = 0, and an integration by parts gives

(6.2) ∫_{S^d}|∇_Sw^±|²ω = λ∫_{S^d}(w^±)²ω, λ = β(2β−1+a+d)−β² = β(β+d−1+a).

(2d) *Spectral gap.* **Lemma C.5.** Let −1 < a < 1, w ∈ C(S^d) even in ϑ_{d+1}, locally Lipschitz off the equator {ϑ_{d+1} = 0}, or more generally weakly differentiable there,
with ∫|∇_Sw|²ω < ∞ and ∫wω dσ = 0. Then ∫_{S^d}|∇_Sw|²ω ≥ (d+a)∫_{S^d}w²ω.
*Proof.* Let P_n be the space of homogeneous polynomials of degree n in (x,y) ∈ ℝ^{d+1} that are even in y, Δ_a = Δ+(a/y)∂_y = |y|^{−a}div(|y|^a∇·). Δ_a maps P_n to P_{n−2}. Let
H_n = P_n∩ker Δ_a. For h ∈ H_n we get in polar coordinates div_S(ω∇_Sh) = −λ_nωh off the equator, λ_n = n(n+d−1+a). As ω∂_yh = O(|y|^{a+1}) → 0 at the equator, integration by parts
over {|ϑ_{d+1}| > δ}, δ → 0, gives

(6.3) ∫∇_Sw·∇_Sh ω = λ_n∫wh ω for h ∈ H_n and all w as in the lemma (w is bounded).

So H_n ⟂ H_m in L²(S^d,ω) for n ≠ m (the λ_n are different). Claim: P_n = H_n⊕|X|²P_{n−2}. By induction P_{n−2}|_S is spanned by H_m|_S with m ≤ n−2; so if |X|²p ∈ H_n, p ∈ P_{n−2},
then p|_S is orthogonal to itself and p = 0. So the sum is direct, and dim H_n ≥ dim P_n−dim P_{n−2} shows that it is all of P_n. Hence the spaces H_n|_S span all
polynomials even in y, which are uniformly dense in the continuous functions on S^d even in ϑ_{d+1} (Stone–Weierstrass), hence dense in L²_{even}(S^d,ω). Let {h_i} be an orthonormal
basis of L²_{even}(S^d,ω) of elements of ∪H_n, h_i ∈ H_{n(i)}, h_0 = const. By (6.3) the fields λ_{n(i)}^{−1/2}∇_Sh_i, i ≥ 1, are orthonormal in L²(ω), so Bessel's inequality and (6.3)
give ∫|∇_Sw|²ω ≥ Σ_{i≥1}λ_{n(i)}(∫wh_iω)² ≥ λ_1Σ_{i≥1}(∫wh_iω)² = λ_1∫w²ω, λ_1 = d+a. ∎

(2e) *Conclusion of Step 2.* Suppose that v takes both signs. Then w^+ ≢ 0 and w^− ≢ 0 (V = v on {y = 0}, V continuous). Choose q > 0 such that w_q = w^+−qw^− has ∫w_qω = 0. The
functions w^± are even in ϑ_{d+1}, continuous, and have disjoint supports up to null sets, so by (6.2) ∫|∇_Sw_q|²ω = λ∫w_q²ω. Lemma C.5 gives λ ≥ d+a. But t ↦ t(t+d−1+a) is strictly increasing
on [0,∞) (d−1+a > 0) and equals d+a at t = 1, and 0 < β < 1; so λ < d+a, a contradiction. This proves Step 2.

**Step 3.** Let F(x_1) ≠ 0, e_1 = F(x_1)/|F(x_1)|. If F(x_2) ≠ 0 and e_2 = F(x_2)/|F(x_2)| ≠ e_1, then for e = (e_1−e_2)/|e_1−e_2| we have F(x_1)·e > 0 > F(x_2)·e, against Step 2. So
F = e_1|F|, and Lemma C.4 with c = e_1, M = |F| gives, after a rigid motion, μ = C(x_d)_+^{(s−d+1)/2}dx. Precisely, supp μ = {x·e_1 ≥ p}; it is a cone, so p = 0, and the
rigid motion is a rotation. ∎

(In words: a solution of degree β < 1 cannot change sign, because the second eigenvalue of the weighted sphere, with the linear functions x_j as eigenfunctions,
corresponds to the degree 1; growth below degree 1 is exactly the condition ∫(1+|x|)^{−s−1}dμ < ∞.)

# Numerical and exact checks (folder `code_blind_BC/`)
1. `b4_exact.py` (sympy) and `b4_exact.gp` (PARI/GP), exact arithmetic, two independent systems: the expansion of 4^5 Re W, the certificate for q_0, no real root of q_0 in
[0,∞) (Sturm), and Π_{k=0}^4(k+3i)(5+k−3i) = −17520300−8100i. By hand: (9+15i)(15+15i)(23+15i)(33+15i)(45+15i) gives the same number.
2. `multiplier_check.py`: Lemma B.2(ii) against direct quadrature of the kernel q, 20 cases, relative error ≤ 5·10^{−14}.
3. `coercivity_check.py`: inf_{l,ξ}R_l(ξ) > 0 for 15 parameter triples satisfying (a)–(d), and the asymptotic formula (4.1) at four points.
4. `form_montecarlo.py`: B_a(ν)/N_a(ν) computed directly from the kernels for 48 random positive measures (clusters, shells): between 0.45 and 0.90, always above c_0; and the
algebraic identity in the proof of Proposition B.8.
5. `partC_check.py`: (1) the density u_+^{s'/2} on the line has renormalized field 0 on t > 0 (error 10^{−9}) and C|t|^{α/2}, C > 0, on t < 0, for s' = 0.3, 0.5, 0.8; (2) Lemma C.5 for d = 2,
a = −0.2, −0.5, −0.8, 300 random even polynomials each: the Rayleigh quotients are ≥ d+a; (3) d = 2, Dirichlet condition on a sector of half-angle θ of the equator of the weighted
hemisphere, α = 1.2, 1.5, 1.8 and θ = 0.05, π/4, π/2, 3π/4, 2.9: the degree of the first eigenfunction varies (0.17 to 1.80, and equals α/2 up to discretization for the half-plane
θ = π/2), the degree of the second one is ≥ 1 in all 15 cases (smallest value 1.001 for the thin sector). This is Step 2 of C3.

# Weakest points; what a checker should look at first
- B: Proposition B.8 (the cut-off terms). The only delicate pairs are those with |x| ≪ R ≤ |y|, where the singular weight |x|^{1−a} (a > 1) is large near the centre; they are absorbed
by (5.2), i.e. by the coercive term itself. All other steps are an explicit symbol computation, an exact polynomial inequality and an iteration.
- B: only a growth statement along a sequence of radii is obtained. The proof does not give a bound for all large R.
- C2 rests on one deep external theorem, the uniform boundary Harnack principle for arbitrary open sets ([BKK, Theorem 1]; used with the domain D_R, also in dimension one).
C1 (second proof) and Steps 1–2 of C3 do not use it; Lemma C.4(d) uses it on the line. In C3 this use can be avoided: there f(t) = C'(t_−)^β with 0 < β < 1, and
(−d²/dt²)^{α/2}(t_−)^β = 0 on t < 0 holds in this range only for β = α/2 (its value at t = −1 is, up to a positive factor,
∫_0^1[1+u^{α−1}−u^β−u^{α−1−β}](1−u)^{−1−α}du+1/α, a strictly concave function of β, symmetric about (α−1)/2, with zeros α/2 and α/2−1).

# Corrections to the statements
1. Part C: replace "nice" by "locally finite" (C.0). No other change is needed; the constant in F is determined by F = 0 on supp μ ≠ ∅.
2. Part B: none. The sentence on Lemma 10.1 of Jaye–Nazarov II omits its hypothesis of uniform diffuseness at infinity, which holds automatically for nice measures (B.1).
3. Not needed for the claims, but obtained by the same proof: for all d and 1 < s < d−1 the growth statement holds for every g < min(s−1, s+18−d).

# References used
- B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II: Wolff potentials and rectifiability*, J. Eur. Math. Soc. 21 (2019); arXiv:1507.08329: Lemma 10.1 (re-proved in B.1).
- Standard facts: Funk–Hecke formula; the formula for Riesz potentials of |x|^{w−d}Y is proved in Lemma B.2.
- NIST DLMF 5.11.13 (ratio of Gamma functions).
- K. Bogdan, T. Kulczycki, M. Kwaśnicki, *Estimates and structure of α-harmonic functions*, Probab. Theory Related Fields 140 (2008), 345–381; arXiv:math/0607561v2: (3), (11), (12), (18)–(22), (24), Lemma 3, Theorem 1 in the form (44).
- L. Caffarelli, L. Silvestre, *An extension problem related to the fractional Laplacian*, Comm. PDE 32 (2007) (the extension; the facts used are proved in C.6).
