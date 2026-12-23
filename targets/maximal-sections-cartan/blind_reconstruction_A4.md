Curated by Paata Ivanisvili

# Blind reconstruction A4: Sp(3)-invariant convex bodies in ℝ¹⁴ (N110)

Source: `blind_statements_A4.md` (md5 3808ad40956162af1eeabaf8ee75d826). Read at 13:33 PT, first version 13:45 PT, final version 13:52 PT, 22 December 2026. **Level 1:** the hints file was not opened.

## Verdicts

| Statement | Verdict | Level | What is proved here |
|---|---|---|---|
| 1 (P_K, M_K constant ⇒ ball, in ℝ¹⁴) | VALID, in a stronger form | 1 | complete proof (Sections 2-6), no smoothness, no closeness. It is enough that P_K - M_K is constant in a neighbourhood of {u: Re tr u³ = 0} |
| 2 (section formula, m = 1, 2, 4) | VALID | 1 | complete proof (Section 1) |
| 3 (A_K(q) and the lower bound for (P_K-A_K)(q)) | VALID | 1 | complete proof (Section 3), with an exact formula for (P_K-A_K)(q), (3.4) |

No corrections. From parts A and A3 only the elementary facts in Section 0 are used. The "known result" at the end of the statements file is not needed: Section 4 proves the relation directly for every invariant convex body; it agrees with the quoted one.
The integrals in (2.1) and (4.3) are rational functions; they were computed by exact symbolic integration (`code_blind_A/sp3_check.py`). Everything else is by hand.

## 0. Notation and the graph

Σ is the plane of real traceless diagonal matrices λ = diag(λ_1,λ_2,λ_3), 𝒞 = {λ_1 ≥ λ_2 ≥ λ_3} ⊂ Σ, with the coordinates ξ = ⟨q,λ⟩, η = ⟨q',λ⟩. So
λ_1-λ_3 = √2ξ, λ_2 = √(2/3)η, (λ_1-λ_2)(λ_2-λ_3) = ½(ξ²-3η²), 𝒞 = {ξ ≥ √3|η|}, and Δ(λ) := (λ_1-λ_2)(λ_2-λ_3)(λ_1-λ_3) = ξ(ξ²-3η²)/√2.
Let n = 3m+1, G = O(3), U(3), Sp(3) for m = 1, 2, 4. Facts (part A, Section 1): every x is G-conjugate to a point of 𝒞; for λ in the open chamber the orbit Gλ has the normal space Σ and the volume kΔ(λ)^m with k = k_m > 0; the other orbits form a set of codimension m+1 ≥ 2; G has no fixed vector ≠ 0. Hence for a convex body K that is invariant, 0 is an interior point, and with the Haar probability measure dg

(0.1) ∫_K φ dx = k∫_{K∩𝒞}Δ(λ)^m∫_G φ(gλg*)dg dξdη.

**Lemma 0.** The points of ∂K in the open chamber form the graph of a function ξ(η), η_- < η < η_+, with |ξ'| ≤ 1/√3 (Lipschitz), η_- < 0 < η_+, inf ξ > 0; z = ξ²-3η² is positive on (η_-,η_+) and z(η_±) = 0; K∩𝒞 = {√3|η| ≤ ξ ≤ ξ(η), η_- ≤ η ≤ η_+}. At almost every η the outer normal of K at x = (ξ(η),η) is a positive multiple of (1,-ξ'(η)) ∈ 𝒞.
*Proof.* Let x ∈ ∂K be in the open chamber and ν an outer normal of K at x. As Gx ⊂ K, ν is orthogonal to the orbit, so ν ∈ Σ. If x' arises from x by exchanging λ_i, λ_j (i < j), then x' ∈ K and 0 ≤ ⟨ν,x-x'⟩ = (n_i-n_j)(λ_i-λ_j), where n_1, n_2, n_3 are the diagonal entries of ν. So ν ∈ 𝒞, i.e. |ν_2| ≤ ν_1/√3 for its coordinates ν_1 = ⟨q,ν⟩, ν_2 = ⟨q',ν⟩. For two such points x = (ξ,η), x̃ = (ξ̃,η̃), ⟨x̃-x,ν⟩ ≤ 0 gives ξ̃-ξ ≤ |η̃-η|/√3, and by symmetry |ξ̃-ξ| ≤ |η̃-η|/√3. So on the curve ∂K∩𝒞, parametrized by the angle ψ ∈ [-30°,30°] of the point, η is injective, hence increasing, and the curve is a graph as stated; its end points lie on the walls ξ = √3|η|. If (ξ_1,η) ∈ K∩𝒞, let r ≥ 1 be such that r(ξ_1,η) ∈ ∂K. Then η_- ≤ rη ≤ η_+, so η_- ≤ η ≤ η_+, and rξ_1-ξ(η) ≤ (r-1)|η|/√3 ≤ (r-1)ξ_1/3, so ξ_1 ≤ ξ(η). The converse inclusion holds by convexity, since the wall points (√3|η|,η), η_- ≤ η ≤ η_+, are in K. ∎

The point (ξ(η),η) has Δ = zξ/√2. So for the surface measure, with x = (ξ(η),η) and ν dℓ = (1,-ξ')dη,

(0.2) ∫_{∂K}φ(x,ν)dℋⁿ = k∫_{η_-}^{η_+}(zξ/√2)^m∫_G φ(gxg*,gνg*)dg √(1+ξ'²)dη.

## 1. Statement 2

Let u be as in Statement 2, λ = (ξ,η) in the open chamber, g ∈ G Haar distributed, X = g*ug. Then ⟨u,gλg*⟩ = Re tr(g*ugλ) = Σλ_jX_jj.

*Step 1.* Let μ_1 ≥ μ_2 be the eigenvalues of the 2×2 block of X with the indices 1, 3. *Their joint density on u_1 ≥ μ_1 ≥ u_2 ≥ μ_2 ≥ u_3 is c_m'(μ_1-μ_2)Π_{i,j}|μ_i-u_j|^{m/2-1}(ab(a+b))^{1-m}, c_m' = Γ(3m/2)/Γ(m/2)³* (Dixon, Anderson). Proof: μ_1, μ_2 are the eigenvalues of the compression of u to v^⊥, where v = ge_2 is uniformly distributed on the unit sphere of 𝔽³. (u-μ)y = vα with v*y = 0 gives Σ_j|v_j|²/(u_j-μ) = 0. So Σ_jw_jΠ_{i≠j}(μ-u_i) = (μ-μ_1)(μ-μ_2) with w_j = |v_j|², that is w_j = Π_i(u_j-μ_i)/Π_{i≠j}(u_j-u_i). The vector w has the Dirichlet density ∝ Πw_j^{m/2-1} on the simplex, and |∂(w_1,w_2)/∂(μ_1,μ_2)| = (μ_1-μ_2)/(ab(a+b)) (Cauchy determinant). As Π_jΠ_{i≠j}|u_j-u_i| = (ab(a+b))², this gives the density.
Put μ_1 = u_2+x, μ_2 = u_2-y, 0 ≤ x ≤ a, 0 ≤ y ≤ b. Then Π|μ_i-u_j| = W, μ_1-μ_2 = x+y, X_11+X_33 = 2u_2+x-y = -X_22.

*Step 2.* The law of X is invariant under conjugation by unitary matrices acting on the coordinates 1, 3. So, given μ, the block is h·diag(μ_1,μ_2)h* with a Haar distributed unitary h, and X_11-X_33 = (x+y)c, where c = |h_11|²-|h_12|² has the density c_m''(1-c²)^{m/2-1} on [-1,1]. As λ_1+λ_3 = -λ_2 and (3/2)λ_2 = ℓ,

(1.1) ⟨u,gλg*⟩ = -ℓ(2u_2+x-y) + (ξ/√2)(x+y)c.

*Step 3.* The value t is attained for c = √2(T+ℓ(x-y))/(ξ(x+y)), T = t+2ℓu_2. Put p = ½(ξ²-3η²) = ½ξ²-ℓ² and

(1.2) 𝗀 = (T+2ℓx)(T-2ℓy)/(x+y)² = (T+ℓ(x-y))²/(x+y)² - ℓ².

Then 1-c² = (2/ξ²)(p-𝗀). So, given x, y, the density of ⟨u,gλg*⟩ at t is a constant times ξ^{1-m}(x+y)^{-1}(p-𝗀)_+^{m/2-1}. For fixed η, Δ^mdξ = 2^{m/2}ξ^{m-1}p^mdp. Multiply by the density of (x,y) from Step 1: all powers of ξ and of x+y cancel, and (0.1) with Lemma 0 (0 ≤ p ≤ z(η)/2) gives the formula of Statement 2 for almost every t, with C depending only on m.

*Step 4: every t.* The left side is continuous in t: inside the support interval by the Brunn-Minkowski theorem, and at its ends because K has no facet orthogonal to u (otherwise it would have a facet for each of the uncountably many normals gug*). The right side is continuous by dominated convergence: for m = 2, 4 the integrand is bounded and continuous in t for almost all (η,x,y,p) (for m = 4 note W|𝗀| ≤ C, since xy ≤ (x+y)²/4). For m = 1 the inner integral J(𝗀) = ∫_0^{z/2}p(p-𝗀)_+^{-1/2}dp is a continuous function of 𝗀 with 0 ≤ J ≤ C (for 𝗀 ≤ 0, J ≤ ∫p^{1/2}dp; for 𝗀 > 0 it is (2/3)w³+2𝗀w, w = (z/2-𝗀)_+^{1/2}), and W^{-1/2} is integrable. So the formula holds for every t. ∎

For m = 4 the constants are c' = 120, c'' = 3/4, and

(1.3) C = k·4·120·¾·2√2 = 720√2·k.

## 2. The section function near (0,0) for m = 4

From now on m = 4, n = 13, G = Sp(3). Let u_ε = cos ε q+sin ε q', S = sin ε, a(ε,t) = vol_13(K∩(u_ε^⊥+tu_ε)). For u_ε
a = (cos ε-√3S)/√2, b = (cos ε+√3S)/√2, a+b = √2cos ε, a-b = -√6S, ab = ½(1-4S²), 2ℓu_2 = 2ηS, T = t+2ηS.
All integrals over η are from η_- to η_+.

**Exact integrals** (over 0 ≤ x ≤ a, 0 ≤ y ≤ b):

(2.1) ∬W = (ab)³(a+2b)(2a+b)/144, ∬W/(x+y)² = (ab)³/12, ∬W(x-y)/(x+y)² = (ab)³(a-b)/36, ∬Wxy/(x+y)² = (ab)⁴/72.

(There are no logarithms: with f(x) = x(a-x)(b+x), W = -f(x)f(-y), and f(-y) = f(x)-(x+y)f'(x)+½(x+y)²f''(x)+(x+y)³; the logarithmic terms cancel by partial integration.)

**Lemma 2.1.** Uniformly in η, for small ε and |T| ≤ 1,
∫_0^{z/2}p⁴∬W(𝗀-p)_+dxdydp = (ab)²T⁴z⁴/1536 + O(|T|⁵).
*Proof.* Let T > 0 (otherwise change the signs of T and ℓ). For p' > 0 and κ = (p'+ℓ²)^{1/2} > |ℓ| we have by (1.2) 𝗀 > p' if and only if |T+ℓ(x-y)| > κ(x+y), i.e. (κ-ℓ)x+(κ+ℓ)y < T. This is a triangle E(p') with the legs T/(κ-ℓ), T/(κ+ℓ), and ∬_{E(p')}xy = (1/24)(T²/(κ²-ℓ²))² = T⁴/(24p'²). Integrating over p' > p: ∬_{x,y>0}xy(𝗀-p)_+ = T⁴/(24p). For p' ≥ p the triangle lies in {x,y ≤ T/(κ_p-|ℓ|)}, and 1/(κ_p-|ℓ|) = (κ_p+|ℓ|)/p ≤ C_K/p for p ≤ z/2. We have W = xyω with 0 ≤ ω ≤ C, |ω-(ab)²| ≤ C(x+y) on the rectangle. So ∬W(𝗀-p)_+ is at most CT⁴/p, and for p ≥ C_1T, where the triangle lies in the rectangle, it differs from (ab)²T⁴/(24p) by at most CT⁵/p². Multiply by p⁴ and integrate; the interval p ≤ C_1T contributes O(T⁸), and ∫_0^{z/2}p³/24 dp = z⁴/1536. ∎

**Proposition 2.2.** With C' = C/(7680√2), for (ε,t) → 0,

(2.2) a(ε,t) = (C'/cos³ε)∫{ (5/48)(3-4S²)z⁶ - [2t²+4tηS-η²(1-4S²)]z⁵ + 5(t+2ηS)⁴z⁴/(1-4S²) }dη + O((|ε|+|t|)⁵).

*Proof.* In Statement 2 write (p-𝗀)_+ = (p-𝗀)+(𝗀-p)_+. As ∫_0^{z/2}p⁵ = z⁶/384, ∫_0^{z/2}p⁴ = z⁵/160 and (x+y)²𝗀 = T²+2ℓT(x-y)-4ℓ²xy, the first part gives by (2.1)
(a+b)^{-3}{ (z⁶/384)(a+2b)(2a+b)/144 - (z⁵/160)[T²/12+ℓT(a-b)/18-ℓ²ab/18] }.
Here (a+2b)(2a+b) = 2(a+b)²+ab = (9-12S²)/2, ℓ(a-b) = -3ηS, ℓ²ab = ¾η²(1-4S²), so the square bracket is t(t+2ηS)/12-η²(1-4S²)/24. The second part is given by Lemma 2.1 and equals T⁴z⁴/(768(1-4S²)(a+b)³)+O(|T|⁵). Multiply by C, with (a+b)³ = 2√2cos³ε, and take out the factor 1/3840. ∎

## 3. Statement 3

*A_K(q).* For ε = t = 0 we have 𝗀 ≤ 0, so (2.2) is exact: A_K(q) = C'∫[(5/16)z⁶+η²z⁵]dη = (C'/16)∫z⁵(5z+16η²)dη = (C'/16)∫z⁵(5ξ²+η²)dη. So the first formula holds with

(3.1) U = 4C' = (3/8)k.

*P_K-A_K.* Let Θ(x) = ∫_G|⟨q,gxg*⟩|dg. It is convex, invariant and homogeneous of degree 1. For x ≠ 0 the function g ↦ ⟨q,gxg*⟩ is analytic and not identically 0 on the connected group G, so its zero set has measure 0, and Θ is of class C¹ outside 0 with ∇Θ(x) = ∫_G sgn⟨g*qg,x⟩g*qg dg. As K is invariant, P_K(q) = ½∫_{∂K}|⟨q,ν⟩| = ½∫_{∂K}Θ(ν). The divergence theorem for the constant field q on K∩{⟨q,x⟩ > 0} and on K∩{⟨q,x⟩ < 0} gives ∫_{∂K}sgn⟨q,x⟩⟨q,ν⟩ = 2A_K(q); averaging over G, A_K(q) = ½∫_{∂K}⟨∇Θ(x),ν⟩. Hence

(3.2) (P_K-A_K)(q) = ½∫_{∂K}[Θ(ν)-⟨∇Θ(x),ν⟩]dℋ¹³(x).

*Θ on 𝒞.* Use (1.1) with u = q (a = b = 1/√2, u_2 = 0) and λ = (1,τ), |τ| ≤ 1/√3, and replace x, y by x/√2, y/√2. The density of (x,y) ∈ [0,1]² is 15(x+y)w, w = xy(1-x²)(1-y²), and ⟨q,gλg*⟩ = ½[(x+y)c-√3τ(x-y)] = ½(x+y)(c-β), β = √3τ(x-y)/(x+y), |β| ≤ 1. Since ¾∫_{-1}^1|c-β|(1-c²)dc = ¾(½+β²-β⁴/6),
Θ(1,τ) = (45/8)∬w[½(x+y)²+3τ²(x-y)²-(3/2)τ⁴(x-y)⁴/(x+y)²]dxdy,
and with ∬w(x+y)² = 139/1800, ∬w(x-y)² = 11/1800, ∬w(x-y)⁴/(x+y)² = 1/600

(3.3) Θ(1,τ) = f(τ) := (139+66τ²-9τ⁴)/640, Θ(ν_1,ν_2) = ν_1f(ν_2/ν_1) on 𝒞.

Now use (0.2) and (3.2); ∇Θ(x) ∈ Σ for x in the open chamber, because Θ is invariant. With σ = η/ξ and τ = -ξ', both in [-1/√3,1/√3], Θ(ν)dℓ = f(τ)dη and ⟨∇Θ(x),ν⟩dℓ = [f(σ)+(τ-σ)f'(σ)]dη. The difference is
f(τ)-f(σ)-(τ-σ)f'(σ) = (τ-σ)²[66-9(τ²+2τσ+3σ²)]/640 ≥ (τ-σ)²(66-18)/640 = (3/40)(τ-σ)²,
and (τ-σ)² = (ξξ'+η)²/ξ² = (½z'+4η)²/ξ². As (zξ/√2)⁴ = z⁴ξ⁴/4,

(3.4) (P_K-A_K)(q) = (k/8)∫z⁴ξ⁴[f(τ)-f(σ)-(τ-σ)f'(σ)]dη ≥ (3k/320)∫ξ²z⁴(½z'+4η)²dη = (U/40)∫ξ²z⁴(½z'+4η)²dη. ∎

## 4. A relation of order four between P_K and A_K

For a function w(ε) with an expansion w = f_0+f_1S+f_2S²+f_3S³+f_4S⁴+o(S⁴), S = sin ε, let

(4.1) Λ(w) = f_0-(260/729)f_2+(8/243)f_4.

(With s = √6Re tr u_ε³ = -sin 3ε = -(3S-4S³) we have S² = s²/9+(8/243)s⁴+..., and Λ(w) = [w]_0-4[w]_2+(8/3)[w]_4 for even C⁴ functions of s. This is the functional ℓ_4 of part A.)

**Proposition 4.1.** For every invariant convex body K ⊂ ℝ¹⁴ the functions ε ↦ P_K(u_ε), A_K(u_ε) have such expansions, and
Λ(P_K(u_ε)) = Λ(A_K(u_ε)) = (160U/2187)∫z⁴ξ⁴dη.

*Proof for A_K.* By (2.2) with t = 0, A_K(u_ε) = C'cos^{-3}ε∫{(5/48)(3-4S²)z⁶+(1-4S²)η²z⁵+80S⁴η⁴z⁴}dη+O(|ε|⁵), and cos^{-3}ε = 1+(3/2)S²+(15/8)S⁴+... So
(3-4S²)cos^{-3}ε = 3+½S²-(3/8)S⁴+..., Λ = 3-130/729-1/81 = 2048/729;
(1-4S²)cos^{-3}ε = 1-(5/2)S²-(33/8)S⁴+..., Λ = 1+650/729-11/81 = 1280/729; Λ(80S⁴) = 640/243.
Hence Λ(A_K) = C'(640/2187)∫z⁴[z²+6zη²+9η⁴]dη = C'(640/2187)∫z⁴ξ⁴dη, because z+3η² = ξ².

*Proof for P_K.* As in Section 3, P_K(u_ε) = ½∫_{∂K}Θ_ε(ν) = (k/8)∫z⁴ξ⁴Θ_ε(1,-ξ')dη, Θ_ε(x) = ∫_G|⟨u_ε,gxg*⟩|dg. By (1.1), for |τ| ≤ 1/√3,
Θ_ε(1,τ) = 90(ab(a+b))^{-3}∬(x+y)W·((x+y)/√2)j(β)dxdy, β = √3τ(2u_2+x-y)/(x+y),
j(β) = ∫_{-1}^1|c-β|(1-c²)dc = ½+β²-β⁴/6+(|β|-1)_+³(|β|+3)/6.
*The last term contributes O(|ε|⁵), uniformly in τ:* |β| ≤ (2|u_2|+|x-y|)/(x+y), so |β| > 1 only if min(x,y) < |u_2|, and (|β|-1)_+ ≤ 2|u_2|/(x+y). So the contribution to the integrand is at most C(x+y)²xy(|u_2|/(x+y))³(1+|u_2|/(x+y)) ≤ C|u_2|³(min(x,y)+|u_2|) ≤ C|u_2|⁴, on a set of area ≤ C|u_2|. Therefore

(4.2) Θ_ε(1,τ) = 90[ (1/(2√2))i_0+(3√2/2)τ²i_2-(3√2/4)τ⁴i_4 ]+O(|ε|⁵),

where i_0, i_2, i_4 are the integrals of W(x+y)², W(2u_2+x-y)², W(2u_2+x-y)⁴/(x+y)² divided by (ab(a+b))³. With u_2 = (b-a)/3, exact integration gives

(4.3) (a+b)³i_0 = [10(a⁴+b⁴)+35ab(a²+b²)+49a²b²]/1800,
(a+b)³i_2 = [10(a⁴+b⁴)+35ab(a²+b²)+9a²b²]/16200,
(a+b)³i_4 = [190(a⁴+b⁴)-535ab(a²+b²)+771a²b²]/48600.

Inserting a, b and expanding in S, Θ_ε(1,τ) = f_0+f_2S²+f_4S⁴+O(|S|⁵) with
f_0 = (139+66τ²-9τ⁴)/640, f_2 = (-7+342τ²-483τ⁴)/1280, f_4 = (53-1218τ²-18743τ⁴)/5120,
and Λ(Θ_ε(1,τ)) = 160/729 for all τ: the coefficients of τ² and τ⁴ cancel. So Λ(P_K) = (k/8)(160/729)∫z⁴ξ⁴dη, and k = 8U/3. ∎

## 5. The function M_K-A_K near q

Let N(ε) = M_K(u_ε)-A_K(u_ε) = max_t a(ε,t)-a(ε,0), and

A_0 = ∫z⁵dη, h = (1/A_0)∫ηz⁵dη, J = ∫z⁴[(2η-h)⁴-16η⁴]dη.

**Proposition 5.1.** N(ε) = C'cos^{-3}ε{2h²A_0S²+5JS⁴}+O(|ε|⁵).
*Proof.* The function a is continuous in (ε,t) (Section 1, Step 4). a(0,·) is even, because -q ∈ Gq, and a(0,·)^{1/13} is concave on its support; by (2.2) a(0,t) = a(0,0)-2C'A_0t²+O(t⁴). So t = 0 is the only maximum of a(0,·), and the maxima t(ε) of a(ε,·) tend to 0. By (2.2)
(cos³ε/C')(a(ε,t)-a(ε,0)) = -2A_0t²-4hA_0tS+5∫z⁴[(t+2ηS)⁴-16η⁴S⁴]dη+O((|ε|+|t|)⁵).
At t = t(ε) this is ≥ 0, so |t(ε)| ≤ C|ε|. Put t = τS with bounded τ. The right side is S²[2h²A_0-2A_0(τ+h)²]+5S⁴∫z⁴[(τ+2η)⁴-16η⁴]dη+O(|S|⁵). For bounded τ the second integral differs from its value J at τ = -h by at most C|τ+h|, and -2A_0S²(τ+h)²+5CS⁴|τ+h| ≤ 25C²S⁶/(8A_0). So the maximum over τ is 2h²A_0S²+5JS⁴+O(|S|⁵). ∎

**Corollary 5.2.** Suppose that P_K(u_ε)-M_K(u_ε) = c+o(ε⁴) with a constant c. Then c = (P_K-A_K)(q) and

(5.1) (P_K-A_K)(q) = (2U/729)·𝓑, 𝓑 = 56h²A_0+15∫z⁴[16η⁴-(2η-h)⁴]dη.

*Proof.* N(0) = 0, so c = (P_K-A_K)(q). P_K-A_K = c+N+o(ε⁴), so by Proposition 4.1 0 = c+Λ(N), where N has f_2 = 2C'h²A_0 and f_4 = C'(3h²A_0+5J). So c = C'[(520/729-72/729)h²A_0-(40/243)J] = (8C'/729)[56h²A_0-15J]. ∎

## 6. The inequality; proof of Statement 1

Let g = ½z'+4η = ξξ'+η and D = ∫ξ²z⁴g²dη. For a Lipschitz function φ, ∫(z⁵φ)' = 0 and z' = 2g-8η give

(6.1) ∫z⁴ηφ dη = ¼∫z⁴gφ dη+(1/40)∫z⁵φ'dη, and in the same way ∫z⁵η dη = ¼∫z⁵g dη.

**Lemma 6.1.** 𝓑 = 80h²A_0+120h∫z⁴gη²dη-15h²∫z⁴[(h-4η)²+8η²]dη.
*Proof.* 16η⁴-(2η-h)⁴ = 32hη³-h²(24η²-8hη+h²), and by (6.1) with φ = η², ∫z⁴η³ = ¼∫z⁴gη²+(1/20)hA_0. ∎

**Lemma 6.2.** ∫z⁴η⁴ξ^{-2}dη ≤ (2/133)A_0 < A_0/64.
*Proof.* Let σ = η/ξ, |σ| ≤ 1/√3, and S_j = ∫ξ²z⁴|σ|^jdη. Then A_0 = ∫z⁴(ξ²-3η²) = S_0-3S_2, and the integral of the lemma is S_4. Integrate (z⁵η)' and (z⁵η³ξ^{-2})', with z' = 2ξξ'-6η:
33S_2 = S_0+10∫ξ²z⁴ξ'σ dη, 39S_4 = 3S_2+∫ξ²z⁴ξ'(8σ³+6σ⁵)dη.
With |ξ'|, |σ| ≤ 1/√3 and the Cauchy-Schwarz inequality,
33S_2 ≤ S_0+(10/√3)(S_0S_2)^{1/2}, 37S_4 ≤ 3S_2+(8/√3)(S_2S_4)^{1/2}.
The first inequality fails for S_2 ≥ (2/25)S_0 (33·2/25 = 2.64 > 1+2√(2/3) = 2.633, and 33y²-1-(10/√3)y is increasing for y ≥ 1/10), so S_2 ≤ (2/25)S_0. The second one fails for S_4 ≥ S_2/7 (37/7 > 5.28 > 3+8/√21 = 4.75, with the same monotonicity), so S_4 ≤ S_2/7. Hence A_0 ≥ (19/25)S_0 and S_4 ≤ (2/175)S_0 ≤ (2/175)(25/19)A_0 = (2/133)A_0. ∎

**Proposition 6.3.** 𝓑 ≤ (35/4)D for every invariant convex body.
*Proof.* As z ≤ ξ², (6.1) gives 4|h|A_0 = |∫z⁵g| ≤ (∫ξ²z⁴g²)^{1/2}(∫z⁶ξ^{-2})^{1/2} ≤ (DA_0)^{1/2}. So h²A_0 ≤ D/16. By Lemma 6.2 |∫z⁴gη²| ≤ D^{1/2}(∫z⁴η⁴ξ^{-2})^{1/2} ≤ D^{1/2}A_0^{1/2}/8. The last term in Lemma 6.1 is ≤ 0. So 𝓑 ≤ 80D/16+120·(D^{1/2}/(4A_0^{1/2}))·D^{1/2}A_0^{1/2}/8 = 5D+(15/4)D. ∎

**Theorem 6.4.** Let K ⊂ ℝ¹⁴ be an Sp(3)-invariant convex body such that P_K(u_ε)-M_K(u_ε) is constant up to o(ε⁴) for ε → 0. Then K is a ball.
*Proof.* By (3.4), Corollary 5.2 and Proposition 6.3
(U/40)D ≤ (P_K-A_K)(q) = (2U/729)𝓑 ≤ (35U/1458)D.
As 35/1458 < 35/1400 = 1/40, D = 0. So g = 0 almost everywhere, (ξ²+η²)' = 2g = 0, and |x| is constant on ∂K∩𝒞. As K is invariant, K is a ball. ∎

This contains Statement 1. The set {u ∈ S¹³: Re tr u³ = 0} is the orbit of q (eigenvalues μ, 0, -μ), so it is enough that P_K-M_K is constant in a neighbourhood of this set. ∎

## 7. Remarks

1. *Together with part A, Section 7:* if Γ ⊂ O(14) is a closed group with an orbit of codimension at most one in S¹³, then every Γ-invariant convex body in ℝ¹⁴ with P_K and M_K constant is a ball. No closeness is needed in dimension 14, as in dimension 8 (part A3).
2. The estimates leave much room. For 4000 convex polygons K∩Σ (the triangle and random ones) the quotient of the right and the left side of (5.1), (2U/729)𝓑/(P_K-A_K)(q), is at most 0.39 (numerical); for a body that is not a ball and has P_K-M_K constant it would have to be 1.
3. Section 6 uses only |ξ'| ≤ 1/√3 and z(η_±) = 0, not the concavity of ξ.
4. For F_4 (m = 8, ℝ²⁶) the relation of Section 4 has order 8, so the expansion of Section 2 would be needed up to order 8. I did not try this. For SO(3) (m = 1) the relation is not local (part A).

## 8. Programs, sources

`code_blind_A/sp3_check.py` (output `sp3_check_output.txt`), exact symbolic computation: the integrals (2.1), (4.3) and those of Section 3, the algebra in (2.2), the functional Λ, Corollary 5.2, the identities of Lemmas 6.1 and 6.2, and the final numbers.
`code_blind_A/sp3_numeric.py` (output `sp3_numeric_output.txt`), floating point, no proof depends on it: (1.1) against Haar distributed matrices of O(3), U(3), Sp(3); Statement 2 for the unit ball (m = 1, 2, 4; the constant C does not depend on u and t) and, for m = 4 and the body {λ_3 ≥ -1, λ_1 ≤ 1.2}, against a Monte Carlo integration in ℝ¹⁴ (four sections, all within 2.1 standard errors); A_K(q) and P_K(q) for this body from (2.2), (3.4) against a Monte Carlo integration in ℝ¹⁴; (2.2) and Proposition 5.1 for this body; the inequalities of Section 6 for random bodies.
Read: the rules, the statements file, my reports of parts A, A2, A3. Not opened: `blind_hints_A4.md`, `constructor_A4.md`, `code_A4/`, `audit_hostile_A4.md`, `code_audit_A4/`.
Literature: one search at 13:50 PT, after the first version was saved (constant brightness and constant maximal sections, compact groups, quaternionic matrices). I found no source for these results. For general convex bodies the question whether P_K and M_K can both be constant for a body that is not a ball is open (references in part A, Section 9). No text of this repository was seen.
