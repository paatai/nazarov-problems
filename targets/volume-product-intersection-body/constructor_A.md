Curated by Paata Ivanisvili

# N113: the eighth Busemann–Petty problem has a positive answer in ℝ³

**Target:** volume-product-intersection-body (N112 = fifth, N113 = eighth Busemann–Petty problem). **Constructor pass A.** 22 December 2026, started 06:58 PT, this text 10:35 PT.

**STATUS: PROVED for n = 3 (complete answer to Problem 8 in dimension three, for all origin-symmetric convex bodies, no smoothness, no closeness to the ball). Dimensions n ≥ 4 stay open.** Problem 8 asks whether an origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3, whose curvature function is a constant times vol_{n−1}(K∩u^⊥)^{n+1} must be an ellipsoid. For n = 3 the answer is yes. The proof does not use Conjecture S (|IK||(IK)°| ≥ |K||K°|). It compares two inequalities. (1) If K solves Problem 8, then by Hölder's inequality and the Blaschke–Santaló inequality S(K)³(∫A_K³)⁴ ≤ 144π²|K|²(∫A_K⁴)³ for K and for all its linear images. (2) If K is in isotropic position, the opposite inequality is true, and it is strict unless K is a ball. The second statement is the new inequality (Theorem B); it is a spectral gap estimate on S², in which nothing is assumed to be small. The numerical part is a table with 13 rows, checked in interval arithmetic. **Not claimed:** anything on Problem 5, on Conjecture S or on n ≥ 4 in this file; a local theorem on Conjecture S in all dimensions is in `constructor_A2.md`.

## Claims

Notation. |·| is the volume in the respective dimension. A *body* is an origin-symmetric convex body K ⊂ ℝ³. du is the Lebesgue measure on the unit sphere S² (total mass 4π). A_K(u) = |K∩u^⊥| for u ∈ S². S_K is the surface area measure of K on S², S(K) = S_K(S²) the surface area. K is in *isotropic position* if ∫_K⟨x,u⟩²dx does not depend on u ∈ S²; every body has a linear image in isotropic position.

> **Theorem A (Problem 8 in ℝ³).** Let K ⊂ ℝ³ be an origin-symmetric convex body whose surface area measure is absolutely continuous with respect to du and has the density C·A_K(u)⁴ for almost every u, where C > 0 is a constant. Then K is an ellipsoid.
>
> **Theorem B.** Let K ⊂ ℝ³ be an origin-symmetric convex body in isotropic position. Then
>
> S(K)³·(∫_{S²}A_K³du)⁴ ≥ 144π²·|K|²·(∫_{S²}A_K⁴du)³,
>
> with equality only for balls.
>
> **Proposition 1.** Let K ⊂ ℝ³ be as in Theorem A. Then S(K)³(∫A_K³du)⁴ ≤ 144π²|K|²(∫A_K⁴du)³.

Theorem A follows from Theorem B and Proposition 1: the hypothesis of Theorem A is invariant under linear maps (Section 1), so we may take K in isotropic position; then equality holds in Theorem B, and K is a ball.

*Remark.* For ellipsoids there is equality in Proposition 1 in every position. In isotropic position the quotient of the logarithmic deficits of the two sides in Theorem B is at least 10 for all polytopes that were tested (Section 8), so the inequality has much room.

## Claim ledger

| item | status |
|---|---|
| Theorem A | [proved], Sections 1–6 |
| Theorem B | [proved], Sections 2–6; uses the table in Section 6 (13 rows, interval arithmetic, `code_A/p8_table.py`; it can also be checked by hand) |
| Proposition 1 | [proved], Section 1 |
| numerical illustrations in Section 8 | [numerical], not used |

Theorems that are used: the Blaschke–Santaló inequality for origin-symmetric bodies in ℝ³; the Brunn–Minkowski theorem (the square root of the area of parallel sections is concave); Hölder's and Jensen's inequalities; the eigenvalues k(k+1) of the Laplacian on S² and the Funk–Hecke formula for the mean over great circles. Nothing else.

---

## 1. Proof of Proposition 1, and linear invariance

**1.1.** Let dS_K = C A_K⁴du. Then S(K) = C∫A_K⁴du and 3|K| = ∫h_KdS_K = C∫h_KA_K⁴du, where h_K is the support function. By Hölder's inequality with the exponents 4/3 and 4,

∫A_K³du = ∫(h_KA_K⁴)^{3/4}h_K^{−3/4}du ≤ (∫h_KA_K⁴du)^{3/4}(∫h_K^{−3}du)^{1/4} = (3|K|/C)^{3/4}(3|K°|)^{1/4}.

(|K°| = ⅓∫h_K^{−3}du.) By the Blaschke–Santaló inequality |K||K°| ≤ (4π/3)². So

(∫A_K³)⁴ ≤ 81|K|³|K°|C^{−3} ≤ 81·(16π²/9)|K|²C^{−3} = 144π²|K|²(∫A_K⁴)³/S(K)³. ∎

**1.2. Linear invariance.** For x ≠ 0 let A_K(x) = |x|^{−1}A_K(x/|x|) = ∫_Kδ(⟨x,y⟩)dy. For T ∈ GL(3) one has A_{TK}(x) = |det T|A_K(T^tx). The hypothesis of Theorem A says that 3V(K,K,M) = ∫h_MdS_K = C∫_{S²}h_M(u)A_K(u)⁴du for all convex bodies M (V is the mixed volume). The function h_M(x)A_K(x)⁴ is homogeneous of degree −3, and for a function F that is homogeneous of degree −3, ∫_{S²}F(Lu)du = |det L|^{−1}∫_{S²}F(u)du. Hence

3V(TK,TK,M) = |det T|·3V(K,K,T^{−1}M) = |det T|C∫h_M(T^{−t}u)A_K(u)⁴du = |det T|²C∫h_M(u)A_K(T^tu)⁴du = |det T|^{−2}C∫h_MA_{TK}⁴du.

So TK satisfies the hypothesis with the constant C|det T|^{−2} (as is well known). ∎

## 2. Conventions; Theorem B in normalized form

σ = du/(4π), and E is the mean over S² with respect to σ. ρ = ρ_K is the radial function, h = h_K. For f ∈ L²(S²), ‖f‖² = Ef², and f_k is the projection of f to the spherical harmonics of degree k. R f(u) is the mean of f over the great circle S²∩u^⊥. ∇ is the gradient on S². Thus

A_K = π·R(ρ²), |K| = (4π/3)Eρ³. (2.1)

Put V = S(K)/(4π). As 144π²(4π/3)² = (4π)⁴, the inequality of Theorem B is equivalent to V³(EA_K³)⁴ ≥ (Eρ³)²(EA_K⁴)³, that is to

log V − ⅔ log Eρ³ ≥ J, J := log EA_K⁴ − (4/3) log EA_K³. (2.2)

Both sides do not change if K is replaced by a multiple of K. **From now on K is in isotropic position and is scaled such that**

Eρ² = 1. (2.3)

We assume that the *opposite* of the strict inequality in (2.2) holds,

log V ≤ ⅔ log Eρ³ + J, (2.4)

and we shall show that ρ = 1, so that K is the unit ball. This proves Theorem B (for a ball there is equality in (2.2)).

We use the following quantities:

e = E(ρ−1)², λ = Eρ⁵/Eρ³, r = (3λ/5)^{1/2}.

By (2.3), Eρ = 1 − e/2.

## 3. What isotropy gives

**Lemma 1.** Let f be an even probability density on [−H,H], H > 0, such that f^{1/2} is concave on [−H,H], and let q² = ∫s²f(s)ds. Then

(a) q² ≤ H²/3, (b) q² ≥ H²/10, (c) f(0)²q² ≥ 1/12, (d) f(0)²q² ≤ 9/40.

*Proof.* k = f^{1/2} is even and concave, so f is nonincreasing on [0,H]; this gives (a) (the uniform density has the largest second moment) and, since f ≤ f(0), also (c) (among the densities ≤ f(0) the uniform density on [−1/(2f(0)),1/(2f(0))] has the smallest second moment). (b) As k is concave on [0,H] and k(H) ≥ 0, k(s)/(H−s) is nondecreasing on [0,H). So the quotient of f and the density g(s) = (3/(2H³))(H−|s|)² is nondecreasing on [0,H), and ∫s²f ≥ ∫s²g = H²/10. (d) Let L = 3/(2f(0)) and g(s) = f(0)(1−|s|/L)² on [−L,L]; this is a probability density with g(0) = f(0) and ∫s²g = L²/10 = 9/(40f(0)²). If H > L, then k − g^{1/2} is concave on [0,L], is 0 at 0 and ≥ 0 at L, so f ≥ g on [0,L] and ∫f > 1, a contradiction. So H ≤ L. On [0,H] k − g^{1/2} is concave and vanishes at 0, and ∫₀^L(f−g) = 0 (f = 0 beyond H); so there is s₁ with f ≥ g on [0,s₁] and f ≤ g on [s₁,L], and ∫₀^L(s²−s₁²)(f−g)ds ≤ 0. ∎

Let q² be the common value of |K|^{−1}∫_K⟨x,u⟩²dx. For u ∈ S² let f_u(s) = |K∩{⟨x,u⟩ = s}|/|K|. By the Brunn–Minkowski theorem Lemma 1 applies to f_u with H = h(u), and f_u(0) = A_K(u)/|K|.

**Lemma 2.** (a) (ρ⁵)_2 = 0, and q² = λ/5.
(b) r ≤ h(u) for all u ∈ S², and r ≤ ρ ≤ (2λ)^{1/2} = (10/3)^{1/2}r on S².
(c) 1 ≤ λ ≤ 1.4571. So r ≥ (3/5)^{1/2}, r ≤ 0.9351 and ρ ≤ 1.7072.
(d) e ≤ 0.0854.
(e) Let t = A_K/π − 1. Then Et = 0, −0.3915 ≤ t ≤ 2^{1/2}−1 on S², and Et² ≤ 0.063.

*Proof.* (a) ∫_K⟨x,u⟩²dx = (4π/5)E_w[ρ(w)⁵⟨w,u⟩²] does not depend on u, so ρ⁵ is orthogonal to the functions ⟨·,u⟩²−1/3, which span the harmonics of degree 2. Taking the trace, 3q²|K| = (4π/5)Eρ⁵; with (2.1) q² = Eρ⁵/(5Eρ³).
(b) By Lemma 1(a),(b), 3q² ≤ h(u)² ≤ 10q² for all u. Now min ρ = min h, max ρ = max h, 3q² = r² and 10q² = 2λ.
(c) Eρ⁵ = E(ρ³ρ²) ≥ Eρ³Eρ² (both factors are increasing functions of ρ), so λ ≥ 1. Let X = ρ²/λ. By (b) X ∈ [3/5,2]; EX = 1/λ; and Eχ(X) = 0 for χ(X) = X^{5/2}−X^{3/2}, by the definition of λ. χ is convex on [3/5,2], since χ'' = ¾X^{−1/2}(5X−1) > 0. So 0 = Eχ(X) is at most the value at EX of the affine function that agrees with χ at 3/5 and at 2, that is

1/λ = EX ≥ 3/5 + (7/5)·a/(2·2^{1/2}+a), a = −χ(3/5) = (2/5)(3/5)^{3/2} = 0.18590…, so 1/λ ≥ 0.68634… and λ ≤ 1.45700….

The other two bounds follow: 0.6·1.4571 < 0.9351² and 2·1.4571 < 1.7072².
(d) X^{1/2} is concave, so on [3/5,2] it is at least c₀+c₁X with c₁ = (2^{1/2}−(3/5)^{1/2})/(7/5) = 0.45686… and c₀ = (3/5)^{1/2} − (3/5)c₁ = 0.50047…. Hence Eρ = λ^{1/2}EX^{1/2} ≥ c₀λ^{1/2} + c₁λ^{−1/2}, and the right-hand side is increasing for λ ≥ c₁/c₀, in particular for λ ≥ 1. So Eρ ≥ c₀+c₁ > 0.9573 and e = 2−2Eρ ≤ 0.0854.
(e) By (2.1) and (2.3) A_K/π = R(ρ²), so Et = 0. By Lemma 1(c),(d), |K|/(12^{1/2}q) ≤ A_K(u) ≤ 3|K|/(40^{1/2}q). Here |K|/(πq) = (4/3)Eρ³(5/λ)^{1/2} = (4·5^{1/2}/3)θ with θ = Eρ³/λ^{1/2}. So

bθ ≤ 1+t ≤ 2^{1/2}θ, b = (4/3)(5/12)^{1/2} = 0.86066….

By Hölder's inequality Eρ³ ≤ (Eρ²)^{2/3}(Eρ⁵)^{1/3} = (Eρ⁵)^{1/3}, so θ = (Eρ³)^{3/2}/(Eρ⁵)^{1/2} ≤ 1, and t ≤ 2^{1/2}−1. As Et = 0, 2^{1/2}θ ≥ 1, so t ≥ b/2^{1/2}−1 > −0.3915. A function with mean 0 and values in [−m,m'] has the variance at most mm'; hence Et² ≤ (1−bθ)(2^{1/2}θ−1) ≤ (b+2^{1/2})²/(4·2^{1/2}b) − 1 < 0.063 (the maximum of a quadratic polynomial in θ). ∎

## 4. A lower bound for V

By (2.4) we need a lower bound for V. Let α(w) be the angle between w and the outer normal u of K at the boundary point ρ(w)w (it exists for almost every w). Then cos α = h(u)/ρ(w), |∇ρ| = ρ tan α, and the area formula gives S(K) = ∫ρ²(1+|∇ρ|²/ρ²)^{1/2}dw. So V = E[ρ²sec α], and with (2.3)

D := V − 1 = E[ρ²(sec α − 1)] ≥ 0. (4.1)

Let ω(x) = 2(r(r+x))^{1/2} for x > 0. Then ω'(x)² = r/(r+x), and by Lemma 2(b) sec α = ρ(w)/h(u) ≤ ρ/r. Hence almost everywhere

|∇ω(ρ)|² = r/(r+ρ)·ρ²tan²α = ρ²(sec α−1)·(1+sec α)/(1+ρ/r) ≤ ρ²(sec α−1), so D ≥ E|∇ω(ρ)|². (4.2)

The function ω(ρ) is even and Lipschitz. The eigenvalues of −Δ on even harmonics are 0, 6, 20, 42, …, so

E|∇ω(ρ)|² ≥ 6‖ω(ρ)_2‖² + 20Σ_{k≥4}‖ω(ρ)_k‖² = 20·Var ω(ρ) − 14‖ω(ρ)_2‖². (4.3)

For x > 0 put

S(x) = 2r^{1/2}/((r+x)^{1/2}+(r+1)^{1/2}), P(x) = 1+x+x²+x³+x⁴.

Then ω(x)−ω(1) = (x−1)S(x) =: W(x) and x⁵−1 = (x−1)P(x).

**Lemma 3.** D ≥ E[(ρ−1)²d(ρ)] with d(x) = 20S(x)² − 0.36 − 14(S(x) − P(x)/24)².

*Proof.* By Lemma 2(a) and since constants have no part of degree 2, ω(ρ)_2 = (W(ρ) − (ρ⁵−1)/24)_2, so

‖ω(ρ)_2‖² ≤ E(W(ρ)−(ρ⁵−1)/24)² = E[(ρ−1)²(S(ρ)−P(ρ)/24)²].

Further Var ω(ρ) = EW(ρ)² − (EW(ρ))² and EW(ρ)² = E[(ρ−1)²S(ρ)²]. It remains to show 20(EW(ρ))² ≤ 0.36e. Let ω₁ = ω'(1) = (r/(r+1))^{1/2}. A direct computation gives

½ω₁(x²−1) − W(x) = ω₁(x−1)²·[½ + ((r+x)^{1/2}+(r+1)^{1/2})^{−2}].

[ω₁(x−1)−W(x) = r^{1/2}(x−1)·((r+x)^{1/2}−(r+1)^{1/2})/((r+1)^{1/2}((r+x)^{1/2}+(r+1)^{1/2})) = ω₁(x−1)²/((r+x)^{1/2}+(r+1)^{1/2})², and ½ω₁(x²−1) = ω₁(x−1)+½ω₁(x−1)².] By (2.3) E(ρ²−1) = 0, so −EW(ρ) is the mean of the right-hand side at x = ρ. As ρ ≥ r ≥ (3/5)^{1/2} and r ≤ 0.9351, this mean lies between 0 and 0.453e. Hence 20(EW(ρ))² ≤ 20·0.453²·0.0854·e ≤ 0.36e. ∎

## 5. An upper bound for the right-hand side of (2.4)

**Lemma 4.** J ≤ 3.28·Et².

*Proof.* The factor π cancels in J, so J = log(1+a) − (4/3)log(1+b) with a = E[6t²+4t³+t⁴], b = E[3t²+t³] (use Et = 0). As t ≥ −0.4, a ≥ 0 and b ≥ 0. The quotient (6+4t+t²)/(3+t) is increasing in t for t > −1 and is larger than 1.75 at t = −0.4; so a ≥ 1.75b. With log(1+a) ≤ a−a²/2+a³/3 and log(1+b) ≥ b−b²/2,

J ≤ a − (4/3)b − (a²/2 − a³/3 − (2/3)b²) ≤ E[2t²+(8/3)t³+t⁴] − a²(½ − 0.218 − a/3).

By Lemma 2(e) a ≤ 0.063·(6+4·0.4143+0.4143²) < 0.5, so the last bracket is positive. And 2+(8/3)t+t² is increasing for t > −4/3, so it is at most its value 3.2761… at t = 2^{1/2}−1. ∎

**Lemma 5.** ⅔ log Eρ³ + J ≤ E[(ρ−1)²k(ρ)] with

k(x) = ⅔(x+½) + 3.28·((9/64)(x+1)² + (7/64)(x+1−P(x)/6)²).

*Proof.* By (2.3), Eρ³−1 = E[ρ³−(3/2)ρ²+½] = E[(ρ−1)²(ρ+½)], and log Eρ³ ≤ Eρ³−1. Let y = ρ²−1 = (ρ−1)(ρ+1). Then Ey = 0 and t = R y. By the Funk–Hecke formula R multiplies the harmonics of degree k by P_k(0) (Legendre polynomial; k even), and P_2(0) = −½, P_4(0) = 3/8, |P_{k+2}(0)| = ((k+1)/(k+2))|P_k(0)|. So

Et² = Σ_{k≥2}P_k(0)²‖y_k‖² ≤ (1/4)‖y_2‖² + (9/64)(‖y‖²−‖y_2‖²) = (9/64)‖y‖² + (7/64)‖y_2‖².

By Lemma 2(a), y_2 = (y−(ρ⁵−1)/6)_2, so ‖y_2‖² ≤ E[(ρ−1)²(ρ+1−P(ρ)/6)²]. Insert this into Lemma 4. ∎

## 6. The elementary inequality, and the end of the proof

**Lemma 6.** On the range of ρ, k(ρ) ≤ 4.96 and 0.78·d(ρ) − k(ρ) ≥ 0.29.

*Proof.* By Lemma 2(b),(c), x = ρ(w) lies in [0.77,1.71], r ≥ (3/5)^{1/2} and r ≥ (3/10)^{1/2}x. S(x) = 2/((1+x/r)^{1/2}+(1+1/r)^{1/2}) decreases in x and increases in r. The number d = 20S²−0.36−14(S−P/24)² increases with S for fixed P > 0, because its derivative is 12S+(7/6)P. So for x in an interval [a,c], with

s = 2r₀^{1/2}/((r₀+c)^{1/2}+(r₀+1)^{1/2}), r₀ = max((3/5)^{1/2},(3/10)^{1/2}a),

we have S(x) ≥ s, and as P is increasing,

d(x) ≥ 20s²−0.36−14m², m = max(|s−P(a)/24|,|s−P(c)/24|),
k(x) ≤ ⅔(c+½)+3.28((9/64)(c+1)²+(7/64)q̂²), q̂ = max(|c+1−P(a)/6|,|a+1−P(c)/6|).

The table gives s (rounded down), m and q̂ (rounded up), the resulting lower bound for 0.78d and upper bound for k.

| x in | s ≥ | m ≤ | q̂ ≤ | 0.78 d ≥ | k ≤ | difference ≥ |
|---|---|---|---|---|---|---|
| [0.77, 0.90] | 0.6702 | 0.5382 | 1.3716 | 3.565 | 3.274 | 0.291 |
| [0.90, 1.00] | 0.6606 | 0.4901 | 1.3176 | 3.906 | 3.468 | 0.438 |
| [1.00, 1.10] | 0.6515 | 0.4434 | 1.2668 | 4.197 | 3.677 | 0.520 |
| [1.10, 1.20] | 0.6429 | 0.3888 | 1.1826 | 4.520 | 3.868 | 0.652 |
| [1.20, 1.30] | 0.6348 | 0.3249 | 1.0598 | 4.855 | 4.043 | 0.812 |
| [1.30, 1.40] | 0.6270 | 0.2504 | 0.8929 | 5.170 | 4.210 | 0.960 |
| [1.40, 1.45] | 0.6233 | 0.1674 | 0.6258 | 5.475 | 4.210 | 1.265 |
| [1.45, 1.50] | 0.6244 | 0.1237 | 0.4965 | 5.636 | 4.305 | 1.331 |
| [1.50, 1.55] | 0.6272 | 0.0780 | 0.3522 | 5.792 | 4.411 | 1.381 |
| [1.55, 1.60] | 0.6300 | 0.0288 | 0.1920 | 5.903 | 4.532 | 1.371 |
| [1.60, 1.65] | 0.6326 | 0.0873 | 0.2795 | 5.880 | 4.701 | 1.179 |
| [1.65, 1.68] | 0.6364 | 0.1224 | 0.3851 | 5.875 | 4.820 | 1.055 |
| [1.68, 1.71] | 0.6378 | 0.1615 | 0.5175 | 5.782 | 4.957 | 0.825 |

The numbers were computed in interval arithmetic with outward rounding (`code_A/p8_table.py`, output `code_A/p8_table.txt`), and then rounded to the safe side. ∎

**End of the proof of Theorem B.** Assume (2.4). By Lemmas 5 and 6 and Lemma 2(d) its right-hand side is at most 4.96·e ≤ 4.96·0.0854 < 0.4237 < 0.47 < log 1.6. So V = 1+D < 1.6, that is 0 ≤ D < 0.6. As log(1+D) is concave in D, log(1+D) ≥ (log 1.6/0.6)·D ≥ 0.78·D. With Lemma 3, (2.4) and Lemma 5,

0.78·E[(ρ−1)²d(ρ)] ≤ 0.78·D ≤ log(1+D) = log V ≤ ⅔ log Eρ³ + J ≤ E[(ρ−1)²k(ρ)].

So E[(ρ−1)²(0.78d(ρ)−k(ρ))] ≤ 0. By Lemma 6 the second factor is at least 0.29; hence ρ = 1 almost everywhere, and by continuity everywhere. ∎

**Proof of Theorem A.** Let K be as in Theorem A. By 1.2 we may replace K by a linear image in isotropic position. By Proposition 1 there is equality in Theorem B. So this image is a ball, and K is an ellipsoid. ∎

## 7. How this answers the question, and what stays open

*Verbatim question* (Alfonseca–Nazarov–Ryabogin–Yaskin, Adv. Math. 390 (2021), 107920, p. 1): "Problem 8. If for an origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3, we have f_K(θ) = C(vol_{n−1}(K∩θ^⊥))^{n+1} ∀θ ∈ S^{n−1}, where the constant C is independent of θ, must K be an ellipsoid?" They understand the equation in the most general sense: the surface area measure is absolutely continuous and has this density. **For n = 3 the answer is yes in exactly this sense.** Before, this was known for bodies close to the ball (their Theorem 1) and for bodies invariant under O(p)×O(q) (our sheet N113).

*Open:* n ≥ 4. The analogue of Proposition 1 holds in every dimension: with V = S(K)/(nκ_n), a solution of Problem 8 satisfies V·(EA_K^n)^{(n+1)/n} ≤ (|K|/κ_n)^{(n−1)/n}EA_K^{n+1} in every position (the same proof). The analogue of Theorem B is open. With the crude bounds used here the method does not close for n = 4: Lemma 1 then allows ρ² to vary by the factor (n+1)(n+2)/6, and ρ^{n−1} is too large at the far points for an L² argument. Near the ball the inequality has more and more room as n grows (for harmonics of degree 4 the left side of the analogue of (2.2) is (3n+9)/2 and the right side is 9/(2(n+1)), times ‖φ_4‖², φ = log ρ). Numerically [Monte Carlo, `code_A/p8_dim_n.py`, output `p8_dim_n.txt`] the analogue of Theorem B holds in isotropic position for n = 4, 5, 6 with a quotient of the two sides ≥ 15 (cube, cross-polytope, random symmetric polytopes). So the same route may well give Problem 8 in all dimensions; what is missing is a lower bound for the isoperimetric deficit of bodies with far points.

*Problem 5* is not touched by this method. There the surface area measure is not given by the equation, and there is no analogue of Proposition 1.

## 8. Checks

1. `code_A/p8_check_steps.py` (output `p8_check_steps.txt`), floating point: cube, octahedron, icosahedron, cylinder, double cone and 60 random symmetric polytopes, put into isotropic position with Eρ² = 1. All inequalities of the proof were tested separately: r ≤ ρ ≤ (2λ)^{1/2} (equality for the inradius of the cube and of the cylinder, as it must be), (ρ⁵)_2 = 0, E|∇ω(ρ)|² ≤ D (quotients 0.90–1.00), (4.3) (quotients ≥ 1.62), Et² against its bound in Lemma 5 (quotients 0.66–0.93), J/(3.28Et²) (0.57–0.69), e ≤ 0.016. The quotient (log V − ⅔ log Eρ³)/J was between 10.4 and 40. So Theorem B holds with a large margin, and no single step is close to failing.
2. For ellipsoids in any position there is equality in Proposition 1: for the ellipsoid with the semi-axes 1.6, 1, 0.8 (approximated by a polytope with 800 vertices) the two sides of (2.2) are 0.0642 and 0.0618.
3. Second order at the ball. Let ρ = 1+εφ with φ of degree k (even). Then log V − ⅔ log Eρ³ = ε²(½k(k+1)−1)‖φ‖²+O(ε³) and J = 8ε²P_k(0)²‖φ‖²+O(ε³). For k = 2 both are 2ε²‖φ‖² (ellipsoids), for k = 4 they are 9ε²‖φ‖² and 1.125ε²‖φ‖². This shows why the position (no part of degree 2) is needed and where the room comes from.

## 9. Literature

*Read or checked:* the sheets N112 and N113; Alfonseca–Nazarov–Ryabogin–Yaskin (statement, definition of the weak sense); our papers on Problems 5 and 8. The inequality |K||K°| ≥ |IK||(IK)°| for solutions of Problem 8 (sheet N113, item (ii)) uses the same Hölder inequality, with (IK)° as the test body in Minkowski's inequality; here the test body is the ball, which gives an inequality that can be proved to fail. *Searched on 22 December 2026:* ten arXiv queries (among them "eighth Busemann–Petty problem", "Busemann–Petty problems", "curvature function and central sections") and two web searches: no global result on Problem 8 in any dimension n ≥ 3 was found.

*Verdicts.* Theorem A: NEW AS FAR AS WE CAN TELL. Theorem B: NEW AS FAR AS WE CAN TELL. Proposition 1: short, NEW AS FAR AS WE CAN TELL in this form. Lemma 1 is classical (Hensley, Proc. Amer. Math. Soc. 79 (1980), 619–625; for the forms with the exponent ½ compare our sheet N112, item (x)(c)).

## 10. Steps that an auditor should attack

1. Proposition 1: the direction of Hölder's inequality and of the Blaschke–Santaló inequality, and the constant 144π².
2. (4.2): the pointwise bound sec α ≤ ρ/r. It uses that r is at most the *support function* at the normal u, not only at most ρ.
3. Lemma 3: that only (ρ⁵)_2 = 0 is used to control the part of degree 2, with the fixed coefficient 1/24; and the term (EW)².
4. Lemma 2(c),(d): the use of convexity with E(X^{5/2}−X^{3/2}) = 0.
5. Lemma 4: the elimination of the quadratic terms, and Lemma 2(e), t ≤ 2^{1/2}−1.
6. The table in Section 6, in particular the monotonicity in S and in r that reduces it to one variable.

## 11. Proposed sheet text (N113)

```latex
\item[(iii)] \emph{Dimension three.} \emph{Every origin-symmetric convex body $K\subset\R^3$ that satisfies (2) is an ellipsoid.} No smoothness and no
closeness to the ball is assumed; this answers Problem~8 for $n=3$. The case $n\ge4$ stays open for bodies without symmetries.

\emph{Proof.} Let $\mathbb E$ be the mean over $S^2$, $\varrho=\varrho_K$, $h=h_K$, $A=A_K$, $V=S(K)/4\pi$. Since $dS_K=CA^4du$, we have $V=C\,\mathbb EA^4$ and
$\mathbb E\varrho^3=C\,\mathbb E(hA^4)$. By H\"older's inequality and the Blaschke--Santal\'o inequality
$\mathbb EA^3\le(\mathbb E\,hA^4)^{3/4}(\mathbb Eh^{-3})^{1/4}\le(\mathbb E\,hA^4)^{3/4}(\mathbb E\varrho^3)^{-1/4}$, hence
\begin{equation}\tag{4}
\log V-\tfrac23\log\mathbb E\varrho^3\le J:=\log\mathbb EA^4-\tfrac43\log\mathbb EA^3 .
\end{equation}
Equation (2) is invariant under linear maps, so (4) holds for all linear images of $K$. We take $K$ in isotropic position, with $\mathbb E\varrho^2=1$, and show that (4) then forces
$\varrho=1$. Put $\lambda=\mathbb E\varrho^5/\mathbb E\varrho^3$, $r^2=\frac35\lambda$. The density $f_u$ of $\langle x,u\rangle$, $x$ uniform in $K$, is even, and $f_u^{1/2}$ is concave.
Comparison with the uniform density and with the density of a double cone gives $r\le h\le(\frac{10}3)^{1/2}r$, so $r\le\varrho\le(2\lambda)^{1/2}$, and
$\frac1{12}\le f_u(0)^2\lambda/5\le\frac9{40}$. From this one gets $1\le\lambda\le1.4571$, $e:=\mathbb E(\varrho-1)^2\le0.0854$, and, for $t=A/\pi-1$, $-0.3915\le t\le\sqrt2-1$ and
$\mathbb Et^2\le0.063$; hence $J\le3.28\,\mathbb Et^2$. Isotropy says that $\varrho^5$ has no harmonic part of degree $2$.

\emph{Left side.} If $\alpha$ is the angle between $w$ and the normal at $\varrho(w)w$, then $V-1=\mathbb E[\varrho^2(\sec\alpha-1)]$, $|\nabla\varrho|=\varrho\tan\alpha$ and
$\sec\alpha\le\varrho/r$. So $V-1\ge\mathbb E|\nabla\omega(\varrho)|^2$ with $\omega(x)=2\sqrt{r(r+x)}$. On even functions the eigenvalues of $-\Delta$ are $0,6,20,\dots$; so
$V-1\ge20\operatorname{Var}\omega(\varrho)-14\,\|\omega(\varrho)-\omega(1)-\frac1{24}(\varrho^5-1)\|^2$.
\emph{Right side.} $t$ is the mean of $y=\varrho^2-1$ over great circles; this operator has the eigenvalues $-\frac12,\frac38,-\frac5{16},\dots$ on the harmonics of degree $2,4,6,\dots$; so
$\mathbb Et^2\le\frac9{64}\|y\|^2+\frac7{64}\|y-\frac16(\varrho^5-1)\|^2$; and $\log\mathbb E\varrho^3\le\mathbb E[(\varrho-1)^2(\varrho+\frac12)]$.
All these terms are of the form $\mathbb E[(\varrho-1)^2(\cdot)]$ up to $20(\mathbb E\omega(\varrho)-\omega(1))^2\le0.36\,e$: with
\[
S=\tfrac{2\sqrt r}{\sqrt{r+\varrho}+\sqrt{r+1}},\quad P=1+\varrho+\varrho^2+\varrho^3+\varrho^4,\quad d=20S^2-0.36-14(S-\tfrac P{24})^2,
\]
\[
k=\tfrac23(\varrho+\tfrac12)+3.28\big(\tfrac9{64}(\varrho+1)^2+\tfrac7{64}(\varrho+1-\tfrac P6)^2\big)
\]
we get $V-1\ge\mathbb E[(\varrho-1)^2d]$, and the right side of (4), with $\frac23\log\mathbb E\varrho^3$ added, is at most $\mathbb E[(\varrho-1)^2k]$. For
$\varrho\in[0.77,1.71]$, $r\ge\max(\sqrt{3/5},\sqrt{3/10}\,\varrho)$ one has $k\le4.96$ and $0.78\,d-k\ge0.29$ (a table with $13$ intervals, checked in interval arithmetic). So (4) gives
$\log V\le4.96\,e<\log1.6$, then $\log V\ge0.78(V-1)$, and $\mathbb E[(\varrho-1)^2(0.78\,d-k)]\le0$. Hence $\varrho=1$. \hfill$\square$
```

## Errata after the audit (22 December 2026)

The text above is the audited version (md5 37ffcb93feaa3850c086c29df02af498); it was not changed. Hostile audit A (`audit_hostile_A.md`) found no error in the proofs. Corrections of wording, credits and rounding:

1. *Proposition 1 is known.* With Ω(K) = ∫f_K^{3/4}du = C^{3/4}∫A_K³du it is the classical affine isoperimetric inequality Ω(K)⁴ ≤ 144π²|K|² (Blaschke, Santaló, Petty). The words "NEW AS FAR AS WE CAN TELL in this form" in Section 9 are withdrawn.
2. *Credit for the position.* Isotropic position, and the fact that ρ_K^{n+2} then has no harmonic part of degree 2, are used by Alfonseca, Nazarov, Ryabogin and Yaskin (arXiv:2101.08384, Section 4 and the end of Section 8) for bodies near the ball.
3. *Lemma 6.* The columns "0.78 d", "k" and "difference" were computed from the unrounded s, m, q̂. From the printed rounded entries alone one gets 0.2897 in the first row. Read 0.28 instead of 0.29 in Lemma 6 and in the end of the proof; every positive number is enough.
4. *Numerical remarks.* "At least 10 for all polytopes that were tested" (Claims, Section 8): in all tests of the audit the quotient is at least 7.7; its limit at the ball is 8 for harmonics of degree 4. "≥ 15" in Section 7 (n = 4, 5, 6): read "≥ 14"; for the cross-polytope in ℝ⁴ the quotient is 14.33.
5. *Section 11* (proposed sheet text) is replaced. The sheet N113 contains a complete and shorter proof of Theorem B, found in the blind reconstruction (`blind_reconstruction_A.md`, Section 3), with rounder constants; see `AUDIT.md`.
