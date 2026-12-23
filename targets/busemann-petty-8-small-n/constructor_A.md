Curated by Paata Ivanisvili

# N113: the eighth Busemann–Petty problem has a positive answer in ℝ⁴

**Target:** busemann-petty-8-small-n (Problem 8 in small dimensions). **Constructor pass A, part 1.** 22 December 2026, started 10:26 PT, this text 11:29 PT.

**STATUS: PROVED for n = 4** (all origin-symmetric convex bodies, no smoothness, no closeness to the ball), with a finite computation in interval arithmetic: 24 one-dimensional cells, about 3 seconds, checked a second time by an independent program. The route is the one of `targets/volume-product-intersection-body/constructor_A.md` (n = 3, called [V] below): for a solution an isoperimetric deficit is at most a Jensen gap of the section function, and in isotropic position the opposite inequality is true. New here: (1) moment inequalities for the radial function that come from the concavity of all one-dimensional marginals (Lemma 2 (d)); (2) the remaining inequality is treated as a linear program for the distribution of the radial function, and its dual gives pointwise inequalities in one variable. All lemmas are stated for general n ≥ 3. **Not claimed:** anything for n ≥ 5 (Section 8 says where this version stops), anything on Problem 5.

## 1. Claims

*Notation.* A *body* is an origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3; |·| is the volume in the respective dimension; κ_n = |Bⁿ|; du is the Lebesgue measure on S^{n−1} (total mass nκ_n); A_K(u) = |K∩u^⊥|; S_K is the surface area measure, S(K) = S_K(S^{n−1}). K is *isotropic* if ∫_K⟨x,u⟩²dx does not depend on u ∈ S^{n−1}; every body has an isotropic linear image.

> **Theorem A.** Let K ⊂ ℝ⁴ be an origin-symmetric convex body whose surface area measure is absolutely continuous with respect to du and has the density C·A_K(u)⁵ for almost every u ∈ S³, C > 0 a constant. Then K is an ellipsoid.
>
> **Theorem B.** Let K ⊂ ℝ⁴ be an isotropic origin-symmetric convex body. Then
> S(K)⁴·(∫_{S³}A_K⁴du)⁵ ≥ 256π⁴·|K|³·(∫_{S³}A_K⁵du)⁴, with equality only for balls.
>
> **Proposition 1 (all n ≥ 3).** Let K ⊂ ℝⁿ be a body with dS_K = C·A_K^{n+1}du. Then S(K)ⁿ(∫A_Kⁿdu)^{n+1} ≤ n^{n+1}κ_n²|K|^{n−1}(∫A_K^{n+1}du)ⁿ.

For n = 4, n^{n+1}κ_n² = 4⁵(π²/2)² = 256π⁴. Theorem A follows: the hypothesis is invariant under linear maps (Section 2), so let K be isotropic; by Proposition 1 there is equality in Theorem B, so K is a ball.

## 2. Proposition 1 and linear invariance

*Proof of Proposition 1.* S(K) = C∫A_K^{n+1}du and n|K| = ∫h_K dS_K = C∫h_KA_K^{n+1}du. By Hölder's inequality with the exponents (n+1)/n and n+1,
 ∫A_Kⁿ = ∫(h_KA_K^{n+1})^{n/(n+1)}h_K^{−n/(n+1)} ≤ (n|K|/C)^{n/(n+1)}(n|K°|)^{1/(n+1)}, since |K°| = (1/n)∫h_K^{−n}du.
By the Blaschke–Santaló inequality |K||K°| ≤ κ_n². So (∫A_Kⁿ)^{n+1} ≤ n^{n+1}κ_n²|K|^{n−1}C^{−n}, and C = S(K)/∫A_K^{n+1}. ∎

*Linear invariance.* Extend A_K by A_K(x) = |x|^{−1}A_K(x/|x|) = ∫_Kδ(⟨x,y⟩)dy. Then A_{TK}(x) = |det T|A_K(T^tx) for T ∈ GL(n). The hypothesis says nV(K,…,K,M) = ∫h_MdS_K = C∫_{S^{n−1}}h_MA_K^{n+1}du for all convex bodies M. The integrand is homogeneous of degree −n, and ∫_{S^{n−1}}F(Lu)du = |det L|^{−1}∫_{S^{n−1}}F du for such functions F. So nV(TK,…,TK,M) = |det T|·nV(K,…,K,T^{−1}M) = |det T|C∫h_M(T^{−t}u)A_K(u)^{n+1}du = |det T|²C∫h_M(u)A_K(T^tu)^{n+1}du = |det T|^{1−n}C∫h_MA_{TK}^{n+1}du. ∎

## 3. Normalisation, and what isotropy gives

σ = du/(nκ_n), E is the mean over S^{n−1}; ρ, h are the radial and the support function of K; f_k is the projection of f ∈ L²(S^{n−1}) to the spherical harmonics of degree k; R f(u) is the mean of f over the great subsphere S^{n−1}∩u^⊥. Then A_K = κ_{n−1}R(ρ^{n−1}) and |K| = κ_nEρⁿ. Both sides of Theorem B scale in the same way, so we assume

(3.1)  Eρ^{n−1} = 1, and put a = A_K/κ_{n−1} = R(ρ^{n−1}), t = a−1, V = S(K)/(nκ_n), D = V−1, J = log E a^{n+1} − ((n+1)/n)log E aⁿ.

Then E a = 1, E t = 0, and Theorem B says

(3.2)  log V − ((n−1)/n)log Eρⁿ ≥ J, with equality only for the ball.

**Lemma 1 (marginals).** Let f be an even probability density with support [−H,H] such that f^{1/(n−1)} is concave on [−H,H], and q² = ∫s²f. Let H₀ = ((n+1)(n+2)/2)^{1/2}q and let g(s) = (n/(2H₀))(1−|s|/H₀)₊^{n−1} be the density of a double cone. Then (a) √3·q ≤ H ≤ H₀; (b) f(0) ≤ g(0) = n/(2H₀); (c) ∫|s|^pf ≤ ∫|s|^pg for p > 2, and ∫|s|^pf ≥ ∫|s|^pg for 0 < p < 2.

*Proof.* ∫s²g = 2H₀²/((n+1)(n+2)) = q². f is nonincreasing on [0,H], so q² ≤ H²/3. Let d = f^{1/(n−1)} − g^{1/(n−1)}; g^{1/(n−1)} is linear on [0,H₀]. Let f ≠ g.
Suppose H > H₀. Then d is concave on [0,H₀] and d(H₀) ≥ 0, so {d ≥ 0}∩[0,H₀] is an interval that contains H₀, and f ≥ 0 = g beyond H₀. So f−g changes its sign once, from − to +; with ∫(f−g) = 0 this gives ∫s²(f−g) > 0, a contradiction. So H ≤ H₀. Now {d ≥ 0}∩[0,H] is an interval [s₁,s₂], and f = 0 ≤ g beyond H. If s₁ = 0, then f−g changes its sign once, from + to −, and ∫s²(f−g) < 0, a contradiction. So d(0) < 0, which is (b), and f−g is ≤ 0 on [0,s₁), ≥ 0 on [s₁,s₂], ≤ 0 on (s₂,∞), 0 < s₁ < s₂. Choose α, β such that e(s) = s^p−α−βs² vanishes at s₁ and s₂. As a function of s², s^p is convex for p > 2; so e ≥ 0 outside of [s₁,s₂] and e ≤ 0 inside, and ∫s^p(f−g) = ∫e(f−g) ≤ 0 (integrals over [0,∞)). For 0 < p < 2 the function is concave and the sign is reversed. ∎

**Lemma 2.** Let K be isotropic with (3.1), and λ = Eρ^{n+2}/Eρⁿ, r = (3λ/(n+2))^{1/2}, R = ((n+1)λ/2)^{1/2}.
(a) (ρ^{n+2})_2 = 0. (b) r ≤ h, and r ≤ ρ ≤ R on S^{n−1}. (c) Eρⁿ ≥ 1, (Eρⁿ)² ≤ λ and 1 ≤ λ ≤ (n+2)/3.
(d) Let e_p = E|⟨w,u⟩|^p (u fixed) and c_p = ((n+p)/(n e_p))·(p! n!/(n+p)!)·((n+1)/2)^{p/2}. Then Eρ^{n+p} ≤ c_pλ^{p/2}Eρⁿ for p > 2, and Eρ^{n+p} ≥ c_pλ^{p/2}Eρⁿ for 0 < p < 2. (For integers p; for example c_4 = 2(n+1)/(n+3).)
(e) a ≤ M_n·min(1, Eρⁿ/√λ), M_n = (κ_n/κ_{n−1})·n/(2(n+1))^{1/2}. (M_4 = 1.49018….)

*Proof.* Let q² = |K|^{−1}∫_K⟨x,u⟩²dx. In polar coordinates this is Eρ^{n+2}(w)⟨w,u⟩²·n/((n+2)Eρⁿ); it does not depend on u, which gives (a) and, taking the trace, q² = λ/(n+2). For u ∈ S^{n−1} let f_u(s) = |K∩{⟨x,u⟩ = s}|/|K|. By the Brunn–Minkowski theorem Lemma 1 applies with H = h(u), and H₀² = ((n+1)(n+2)/2)·λ/(n+2) = R². So r = √3q ≤ h ≤ R; K contains the ball of radius min h, and ρ ≤ h. This is (b).
(c) Let μ = ρ^{n−1}σ, a probability measure. E_μρ = Eρⁿ ≥ (Eρ^{n−1})^{n/(n−1)} = 1, and (E_μρ)³ ≤ E_μρ³ = λE_μρ. As r ≤ ρ and Eρ^{n−1} = 1, r ≤ 1.
(d) By Lemma 1 (c), for p > 2, |K|^{−1}∫_K|⟨x,u⟩|^pdx ≤ ∫|s|^pg = (p! n!/(n+p)!)·R^p. The mean of the left side over u is e_p|K|^{−1}∫_K|x|^pdx = e_p·(n/(n+p))·Eρ^{n+p}/Eρⁿ. The same with ≥ for p < 2.
(e) f_u(0) = A_K(u)/|K| = κ_{n−1}a(u)/(κ_nEρⁿ) ≤ n/(2R); and Eρⁿ ≤ √λ by (c). ∎

## 4. A lower bound for D

**Lemma 3.** Let 0 < r₀ ≤ r and let ω be the function on (0,∞) with ω'(x)² = r₀x^{n−3}/(r₀+x), ω(1) = 0. Then D ≥ E|∇ω(ρ)|².

*Proof.* As in [V], Section 4: for almost every w let α be the angle between w and the outer normal u at ρ(w)w. Then sec α = ρ(w)/h(u) ≤ ρ/r₀, |∇ρ| = ρ tan α and V = E[ρ^{n−1}sec α]. So D = E[ρ^{n−1}(sec α−1)], and |∇ω(ρ)|² = (r₀ρ^{n−3}/(r₀+ρ))·ρ²tan²α = ρ^{n−1}(sec α−1)·(1+sec α)/(1+ρ/r₀) ≤ ρ^{n−1}(sec α−1). ∎

Put Q(x) = x^{n+2}−1, y(x) = x^{n−1}−1. So E y(ρ) = 0, and (Q(ρ))_2 = 0 by Lemma 2 (a).

**Lemma 4.** For all real c, k: D ≥ 4(n+2)[Eω² − (Eω)²] − (2n+8)·E(ω−cQ−k)², where ω, Q are taken at ρ. Moreover Eω(ρ) ≤ 0.

*Proof.* ω(ρ) is even and Lipschitz, and the eigenvalues of −Δ on even harmonics are 0, 2n, 4(n+2), …; so E|∇ω(ρ)|² ≥ 4(n+2)Var ω − (4(n+2)−2n)‖ω_2‖². And ω_2 = (ω−cQ−k)_2. As a function of x^{n−1}, ω is concave (ω'(x)/x^{n−2} is decreasing), so Eω(ρ) ≤ ω(1) = 0 by (3.1). ∎

## 5. An upper bound for J

**Lemma 5.** Let a ≤ a_* on S^{n−1} and C_* = (1/n)Σ_{j=1}^n j·a_*^{j−1}. For all real c', k' let
 U(x) = ν_4²y(x)² + (ν_2²−ν_4²)(y(x)−c'Q(x)−k')², ν_2² = 1/(n−1)², ν_4² = 9/((n−1)²(n+1)²).
Then J ≤ C_*·E t² ≤ C_*·E U(ρ).

*Proof.* Let α = (E aⁿ)^{1/n} ≥ E a = 1 and G(x) = x^{n+1} − ((n+1)/n)xⁿ + 1/n = (x−1)²·(1/n)Σ_{j=1}^n j x^{j−1} ≥ 0. As log s ≤ s−1, J = log E(a/α)^{n+1} ≤ (E a^{n+1}−α^{n+1})/α^{n+1} = (E G(a)−G(α))/α^{n+1} ≤ E G(a) ≤ C_*E t².
By the Funk–Hecke formula R multiplies the harmonics of degree k (k even) by ν_k, |ν_k| = (1·3⋯(k−1))/((n−1)(n+1)⋯(n+k−3)), and |ν_k| decreases in k. As t = R y(ρ), E t² ≤ ν_2²‖y_2‖² + ν_4²(E y²−‖y_2‖²), and y_2 = (y−c'Q−k')_2. ∎

## 6. The final inequality as a linear program

Suppose that (3.2) or its strictness fails for an isotropic K with (3.1) that is not a ball:

(6.1)  log V ≤ ((n−1)/n)log Eρⁿ + J.

Let N₁ ≥ Eρⁿ, v ≥ E U(ρ), B ≥ −Eω(ρ), T = ((n−1)/n)log N₁ + C_*v. By (6.1) and Lemma 5, log(1+D) ≤ T; so log(1+D) ≥ c_*D with c_* = T/(e^T−1), because log is concave. By Lemma 4 and (Eω)² ≤ B·(−Eω), and since log s ≤ s−1 and E y = 0, (6.1) implies E F(ρ) ≤ 0 for

(6.2)  F(x) = c_*{4(n+2)[ω(x)²+Bω(x)] − (2n+8)(ω(x)−cQ(x)−k)²} − C_*U(x) − [(n−1)(xⁿ−1) − n(x^{n−1}−1)]/n.

So we get a contradiction if E F(ρ) > 0. Only the distribution of ρ enters. For λ in an interval [λ_a,λ_b] we know: ρ ∈ [r(λ_a),R(λ_b)], E y(ρ) = 0, and E H(ρ) ≤ 0 for the functions

(6.3)  x^{n+2}−λ_bxⁿ, λ_axⁿ−x^{n+2}, x^{n+p}−c_pλ_b^{p/2}xⁿ (p > 2), c_pλ_a^{p/2}xⁿ−x^{n+p} (p < 2).

**Certificates.** *If m₀, m₁ ∈ ℝ, η_j ≥ 0 and f(x) ≤ m₀+m₁y(x)+Σ_jη_jH_j(x) for all x ∈ [r(λ_a),R(λ_b)], then E f(ρ) ≤ m₀.* We use this for f = xⁿ−1 (gives N₁), f = U (gives v), f = −ω (gives B), and f = −F with m₀ < 0 (gives E F ≥ |m₀| > 0). If the inequality holds with f = 0 and m₀ = −1, then no body has λ ∈ [λ_a,λ_b]. In all cases r₀ = r(λ_a), and a_* = M_n·min(1,N₁/√λ_a) (Lemma 2 (e)).

**Near λ = 1** a positive lower bound cannot exist, since E F = 0 for the ball. There we take k = k' = 0 and replace Bω(x) in (6.2) by −B·W(x), W = (ω'(1)/(n−1))y−ω. This is allowed since E W = −Eω. Now F and W have a double zero at x = 1, and we show F(x) ≥ ½(x−1)² for all x in the range. Then E F(ρ) ≤ 0 gives ρ = 1.

## 7. n = 4: the computation, and the end of the proof

For n = 4: 4(n+2) = 24, 2n+8 = 16, ν_2² = 1/9, ν_4² = 1/25, r² = λ/2, R² = 5λ/2, 1 ≤ λ ≤ 2, and ω(x) = ω₀(x)−ω₀(1) with ω₀(x) = √r₀·[(x(x+r₀))^{1/2} − r₀ log((√x+(x+r₀)^{1/2})/√r₀)]. The exponents p = 1, 3, 4, 6, 8, 12, 20, 40 are used in (6.3).

**Proposition 6.** Let n = 4.
(i) For 1 ≤ λ ≤ 1.02, with c = 0.0266, c' = 0.2008, k = k' = 0: Eρ⁴ ≤ 1.0074, C_* ≤ 5.97, c_* ≥ 0.990, B ≤ 0.0028, and F(x) ≥ ½(x−1)² on [0.7071,1.5970] ⊃ [r,R].
(ii) [1.02, 1.76852] is the union of 21 intervals; for λ in each of them E F(ρ) ≥ m > 0 with suitable constants c, k, c', k' (the smallest m is 0.00060, for the first interval; the largest is 0.0156).
(iii) There is no isotropic body in ℝ⁴ with 1.76852 ≤ λ ≤ 2 (three intervals).

*Proof.* `code_A/p8_n4.py`. The multipliers m₁, η_j are found by a linear program in floating point. Then each of the inequalities is proved in ball arithmetic (python-flint, 80 bits) by adaptive bisection of [r(λ_a),R(λ_b)] with first order Taylor forms; only this part belongs to the proof. In (i), F(1) = F'(1) = 0 exactly, F'' > 0 is verified on [0.96,1.04], and F > ½(x−1)² elsewhere. Output: `code_A/p8_n4.txt` (10010 intervals, 3 seconds). All constants and multipliers are stored in `code_A/p8_n4_certificates.json`.
*Second verification.* `code_A/verify_n4.py` reads this file and proves all inequalities again, with other arithmetic (mpmath intervals), without linear programming and without Taylor forms (naive enclosures and bisection, 290391 intervals); in (i) it bounds the exact quotient F(x)/(x−1)² from below. ∎

**Proof of Theorem B.** Let K be isotropic with (3.1) and suppose (6.1). By Lemma 2 (c) 1 ≤ λ ≤ 2, and by Section 6 E F(ρ) ≤ 0. By (iii) λ < 1.76852, by (ii) λ < 1.02, and by (i) ½E(ρ−1)² ≤ E F(ρ) ≤ 0. So ρ = 1 almost everywhere, hence everywhere, and K is the unit ball. For the ball there is equality in (3.2). In the original notation (3.2) is the inequality of Theorem B: V = S(K)/(nκ_n), |K| = κ_nEρⁿ, ∫A_K^pdu = nκ_nκ_{n−1}^pE a^p. ∎

**Proof of Theorem A.** See Section 1. ∎

## 8. How this answers the question, and what stays open

*Verbatim question* (Alfonseca–Nazarov–Ryabogin–Yaskin, Adv. Math. 390 (2021), 107920, p. 1): "Problem 8. If for an origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3, we have f_K(θ) = C(vol_{n−1}(K∩θ^⊥))^{n+1} ∀θ ∈ S^{n−1}, where the constant C is independent of θ, must K be an ellipsoid?" With [V] the answer is yes for n = 3 and, by Theorem A, for n = 4, in the most general (measure) sense.

*n ≥ 5.* The version above does not close for n = 5 (floating point: the minimum of the linear program is negative, also for the best parameters), because C_* is too large (10.8 instead of the ideal value 3) and because of far points of ρ. Improvements that use more of the equation are described in `SKETCH.md`; they will be written in a separate file if they lead to a proof.

## 9. Claim ledger

| item | status |
|---|---|
| Proposition 1, Lemmas 1–5, the reduction in Section 6 | [proved], all n ≥ 3 |
| Proposition 6 | [proved, interval arithmetic, two programs] |
| Theorems A, B | [proved], n = 4 |
| tests in Section 10, the remark on n = 5 | [numerical], not used |

Theorems that are used: the Blaschke–Santaló inequality for origin-symmetric bodies, the Brunn–Minkowski theorem, Hölder's and Jensen's inequalities, the spectrum of the Laplacian on S^{n−1}, the Funk–Hecke formula.

## 10. Checks (floating point, not used)

`code_A/check_bodies.py` puts the cube, the cross-polytope, a cylinder, a double cone and seven random polytopes of ℝ⁴ into isotropic position with (3.1) and tests each inequality separately: Lemma 2 (b), (c), (d) for p = 1, 4, 12, and (e); D ≥ E|∇ω(ρ)|² (quotients 0.87–1.00); the bound of Lemma 4 (about half of D); E t² ≤ E U (quotients 0.6–0.9); J ≤ C_*E t². All hold. The left side of (3.2) is between 14 and 30 times J, and λ is between 1.04 and 1.13; so Theorem B is far from being sharp except near the ball.

## 11. Literature

As in [V], Section 9 (searches of 22 December 2026): no global result on Problem 8 in any dimension was found; known are bodies close to the ball (Alfonseca–Nazarov–Ryabogin–Yaskin, Theorem 1) and bodies with symmetries (sheet N113). *Verdict:* Theorems A and B: NEW AS FAR AS WE CAN TELL. Lemma 1 is classical in substance (Hensley, Proc. Amer. Math. Soc. 79 (1980), 619–625, and the literature on marginals of convex bodies); its use through averages (Lemma 2 (d)) was not found in this context.

## 12. Steps that an auditor should attack

1. Lemma 1: the sign patterns, in particular the cases H > H₀ and s₁ = 0. Lemma 2 (d): the average over u and the constant c_p.
2. Section 6: the direction of every estimate that leads from (6.1) to E F ≤ 0; that N₁, v, B, C_*, c_* are valid for all λ in the interval, and that r₀ = r(λ_a) is allowed.
3. (6.3): which end of [λ_a,λ_b] is used for which p.
4. Section 6, near λ = 1: that F and W vanish to second order.
5. The programs: the certificates (own code is easy: only inequalities between explicit functions of one variable).

## Errata after the audit (22 December 2026)

The text above is the audited version (md5 f05faaf7c57d12653b9513a79c62e834); it was not changed. Hostile audit A (`audit_hostile_A.md`) found no error in the proofs. Corrections of credits and wording:

1. *Proposition 1 is known.* For f_K = C·A_K^{n+1} it is the classical affine isoperimetric inequality Ω(K)^{n+1} ≤ n^{n+1}κ_n²|K|^{n−1}, Ω(K) = ∫f_K^{n/(n+1)}du = C^{n/(n+1)}∫A_K^n du (Blaschke, Santaló, Petty). Add it to the theorems named in Sections 2 and 9.
2. *Credit for the position.* Isotropic position, and the fact that ρ_K^{n+2} then has no harmonic part of degree 2, are used by Alfonseca, Nazarov, Ryabogin and Yaskin (arXiv:2101.08384) for bodies near the ball.
3. *Proposition 6 (i).* The inequality F ≥ ½(x−1)² is verified on [r(1),R(1.02)] = [0.70710…,1.59687…]. Read "on [r(1),R(1.02)] ⊂ [0.7071,1.5970]".
4. *Lemma 1.* Add after the description of the signs of f−g: if {d ≥ 0} has at most one point, then f ≤ g, so f = g almost everywhere.
5. *Header.* With the region 1 ≤ λ ≤ 1.02 there are 25 cells, not 24.
