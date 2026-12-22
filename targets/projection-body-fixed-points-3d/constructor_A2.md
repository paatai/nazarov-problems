Curated by Paata Ivanisvili

# N108, n = 3, additions to `constructor_A.md`: comparison of solutions; ellipsoids attract a neighbourhood in the Banach–Mazur metric; leads for the strictly convex case

Problem id: N108. Constructor A. 22 December 2026, 03:15 PT. Numbering continues that of `constructor_A.md` (Theorems 1, 3, Proposition 4 there).

**Status: Theorems 6 and 7 PROVED** (complete proofs below; not yet audited). Section 4 contains reductions [proved] and numerical evidence [numerical], and no claim about the open question (are strictly convex solutions ellipsoids?).

## 1. Claims

Notation: V̄_K is the cone-volume probability measure, dV̄_K = h_KdS_K/(3|K|). ⟨·⟩ is the mean over S². A solution means Π²K = cK (then K = −K).

> **Theorem 6 (comparison of solutions).** Let K, N ⊂ R³ be convex bodies with Π²K = c_KK and Π²N = c_NN. Then
>  ∫ log(h_N/h_K) dV̄_K ≥ ⅓ log(c_N/c_K).
> If K is not a prism, equality holds only if N is a dilate of K. In particular, for every solution K and every ellipsoid E (centre 0): ∫ log(h_E/h_K)dV̄_K ≥ ⅓log(3π²|E|/(4c_K)), and for every prism N: ∫ log(h_N/h_K)dV̄_K ≥ ⅓log(8|N|/c_K).
>
> **Theorem 7.** There is ε₀ > 0 such that the following holds for every convex body K ⊂ R³ for which there is an ellipsoid E with centre x and x+(1−ε₀)(E−x) ⊂ K ⊂ x+(1+ε₀)(E−x):
> (a) the iterates Π^mK converge to the ball in the Banach–Mazur distance, with an exponential rate;
> (b) if Π²K = cK, then K is an ellipsoid;
> (c) |ΠK| ≥ (3π²/4)|K|², with equality only if K is an ellipsoid.

*Comments.* Theorem 6 strengthens the non-nesting principle of the project (two solutions with the same c are never nested): there the pointwise inequality h_N ≤ h_K is excluded, here the inequality is excluded on average. Theorem 7 needs no regularity. The known local results assume that the curvature function of a linear image of K is close to a constant in L^∞ (Saroglou–Zvavitch, all dimensions) or that K is C²-close to a ball (Ivaki). So the ellipsoids form an isolated family among all solutions in the Banach–Mazur metric (n = 3).

## 2. Proof of Theorem 6

**Planar log-Minkowski inequality** (Böröczky–Lutwak–Yang–Zhang, Adv. Math. 231 (2012), Theorem 1.4): for planar convex bodies C = −C, D = −D
(2.1) ∫log(h_D/h_C)dV̄_C ≥ ½log(|D|/|C|), dV̄_C = h_Cds_C/(2|C|), s_C the length measure,
with equality only if C, D are dilates or parallelograms with parallel sides.

Put K' = c_K^{−1/3}K, N' = c_N^{−1/3}N. Then Π²K' = K', Π²N' = N', V̄_{K'} = V̄_K, and the claim becomes ∫log(h_{N'}/h_{K'})dV̄_{K'} ≥ 0. So let c_K = c_N = 1, L = ΠK, K = ΠL, |K| = |L|.

**Step 1.** *For every convex body M = −M ⊂ R³*
(2.2) ∫log(h_M/h_K)dV̄_K ≥ ½∫log(h_{ΠM}/h_L)dV̄_L.
For X ∈ S² let K/X = K|X^⊥; its support function is h_K restricted to X^⊥, its area is h_L(X). Apply (2.1) with C = K/X, D = M/X and multiply by 2|C| = 2h_L(X):
 ∫_{X^⊥}log(h_M/h_K)h_K ds_{K/X} ≥ h_L(X)log(h_{ΠM}(X)/h_L(X)).
Integrate with respect to dS_L(X). As 3V(K,M',[−X,X]) = 2V(K/X,M'/X) = ∫h_{M'}ds_{K/X} for all convex M', s_{K/X} is the mixed area measure S(K,[−X,X];·). By linearity ∫S(K,[−X,X];·)dS_L(X) = S(K,Z;·), where h_Z = ∫|·X|dS_L(X) = 2h_{ΠL} = 2h_K; so the integral is 2S_K. Hence 2∫log(h_M/h_K)h_KdS_K ≥ ∫log(h_{ΠM}/h_L)h_LdS_L. Divide by 6|K| = 6|L|.

**Step 2.** Apply (2.2) to K with M = N, and to the solution L (ΠL = K) with M = ΠN. With Π²N = N,
 A := ∫log(h_N/h_K)dV̄_K ≥ ½∫log(h_{ΠN}/h_L)dV̄_L ≥ ¼∫log(h_{Π²N}/h_K)dV̄_K = ¼A.
So A ≥ 0.

**Equality.** Let A = 0 and let K not be a prism. Then equality holds in (2.1) for S_L-almost every X. By Theorem 1, K is strictly convex and S_L has full support. So K/X is strictly convex, not a parallelogram, and M/X = N/X is a dilate of K/X for a dense set of X, hence for all X by continuity. So h_N/h_K is constant on each great circle; any two great circles meet, so N is a dilate of K.

**Constants.** ΠB = πB, so Π²E = (3π²/4)|E|E for ellipsoids; Π²N = 8|N|N for prisms. ∎

(If K is a prism, equality can occur for N ≠ K: two boxes with parallel edges and the same volume.)

## 3. Proof of Theorem 7

‖·‖ is the norm of L²(S²,σ), ∇ the gradient on S², Rφ(X) = (1/2π)∫_{X^⊥}φdλ, C a constant that may change, always independent of the body. φ_m denotes the component of φ of degree m in spherical harmonics. For φ even, (Rφ)_m = P_m(0)φ_m, and |2P_m(0)| ≤ ¾ for even m ≥ 4, 2P_2(0) = −1.

### 3.1 The key lemma

> **Proposition 8.** For every ε > 0 there is η > 0: if N = −N is a convex body with (1−η)B ⊂ N ⊂ (1+η)B and ⟨h_N⟩ = 1, then
>  ‖∇(π^{−1}h_{ΠN}−2Rh_N)‖ ≤ ε‖∇h_N‖.

*Proof.* Let 0 < η ≤ 1/100, δ = 3√η. h = h_N, ρ = radial function of N. For almost every ω ∈ S² the boundary point y = ρ(ω)ω has a unique outer unit normal ν = ν(ω).

**(i) Pointwise facts.** cos∠(ω,ν) = h(ν)/ρ(ω) ≥ (1−η)/(1+η) ≥ 1−2η. So |ω−ν(ω)| ≤ 2√η ≤ δ. In the same way |∇h| ≤ δ almost everywhere, because h(u)u+∇h(u) is the boundary point with the normal u. Also |h−1|, |ρ−1| ≤ η ≤ δ, and with g := ∇log ρ
(3.1) ν = (ω−g)/√(1+|g|²), |ω−ν| ≤ |g|.
Next,
(3.2) 0 ≤ h(ω)−ρ(ω) ≤ 2|∇h(ω)||ω−ν(ω)| for a.e. ω.
Indeed let x = h(ω)ω+∇h(ω) be the point of N with the normal ω. Then (x−y)·ω = h(ω)−ρ(ω) ≥ 0 and (x−y)·ν ≤ 0, so h(ω)−ρ(ω) ≤ (x−y)·(ω−ν) ≤ (h(ω)−ρ(ω)+|∇h(ω)|)|ω−ν|, and |ω−ν| ≤ ½.

**(ii)** ‖g‖ ≤ C‖∇h‖ and ‖ρ−1‖ ≤ C‖∇h‖, ‖h−1‖ ≤ ‖∇h‖.
The last inequality is Poincaré's (⟨h⟩ = 1). Let v = 1/ρ, the support function of N°. So Δv+2v ≥ 0 (it is twice a mixed area measure). As v ≥ 1/h, h+v−2 ≥ h+1/h−2 ≥ 0. Hence
 0 ≤ ∫(h+v−2)d(Δv+2v) = −∫∇h·∇v−‖∇v‖²+2∫(h+v−2)v.
Now h+v−2 = (h−1)²/h+(h−ρ)/(hρ) ≤ 2(h−1)²+2(h−ρ), v ≤ 2, and by (3.2), (3.1) h−ρ ≤ 2|∇h||g| ≤ 4|∇h||∇v|. So ‖∇v‖² ≤ C‖∇h‖‖∇v‖+C‖∇h‖², i.e. ‖∇v‖ ≤ C‖∇h‖, and |g| = |∇v|/v ≤ 2|∇v|. Finally ‖ρ−1‖ ≤ ‖h−1‖+‖h−ρ‖.

**(iii) Reduction to a dual estimate.** Let 𝒞φ(X) = ½∫|X·a|dφ(a). Then h_{ΠN} = 𝒞S_N. Since (Δ_a+2)|X·a| = 2λ_{X^⊥} (arc length on the circle X^⊥), 𝒞[(Δ+2)φ] = ∫_{X^⊥}φdλ = 2πRφ. Hence π^{−1}h_{ΠN}−2Rh = π^{−1}𝒞Σ with the finite even signed measure Σ = S_N−(Δh+2h). On even harmonics of degree m ≥ 2, 𝒞 is the multiplication by 2πP_m(0)/(2−m(m+1)), which is O(m^{−5/2}). So
 ‖∇𝒞Σ‖ ≤ C sup{∫ψdΣ : ψ an even spherical polynomial, ∫ψdσ = 0, ‖ψ‖_{3/2} ≤ 1}, ‖ψ‖²_{3/2} = Σ_m(1+m)³‖ψ_m‖².
The integral operator Gφ(p) = ∫_{S²}|p−ξ|^{−1/2}φ(ξ)dσ(ξ) (p ∈ R³) acts on S² as a multiplier γ_m > 0 with γ_m ≥ c(1+m)^{−3/2} (Funk–Hecke: γ_m = 2^{3/2}πΓ(¾)Γ(m+¼)/(Γ(¼)Γ(m+7/4))). So ψ = Gφ with a polynomial φ, ‖φ‖ ≤ C‖ψ‖_{3/2} ≤ C.
For continuous ψ put, with μ := ρ²/(ν·ω) = ρ²√(1+|g|²),
(3.3) ℱ(ψ) = ∫[ψ(ν(ω))μ(ω)−ψ(ω)]dσ(ω)+∫∇ψ·∇h dσ−2∫ψ(h−1)dσ.
S_N is the image of the measure μdσ under ω ↦ ν(ω). So ℱ(ψ) = ∫ψdS_N−∫ψ d(σ+Δh+2(h−1)) = ∫ψdΣ if ∫ψdσ = 0. It is enough to show
(3.4) |ℱ(Gφ)| ≤ ε‖∇h‖‖φ‖ if η is small enough.
Fix Λ ≥ 1 and a smooth cut-off χ, χ = 1 on [0,1], χ = 0 on [2,∞). Split |p−ξ|^{−1/2} = χ(Λ|p−ξ|)|p−ξ|^{−1/2}+(1−χ(Λ|p−ξ|))|p−ξ|^{−1/2} and accordingly Gφ = ψ''+ψ'.

**(iv) The smooth part.** ‖ψ'‖_{C²(S²)} ≤ C(Λ)‖φ‖. By (3.1) and Taylor's formula ψ'(ν)−ψ'(ω) = −∇ψ'(ω)·g+O(C(Λ)‖φ‖|g|²), and ψ'(ν)(μ−1) = 2ψ'(ω)(ρ−1)+O(C(Λ)‖φ‖(|g|²+(ρ−1)²)). So
 ℱ(ψ') = ∫∇ψ'·∇(h−log ρ)dσ+2∫ψ'(ρ−h)dσ+O(C(Λ)‖φ‖(‖g‖²+‖ρ−1‖²)).
The first integral is −∫Δψ'·(h−1−log ρ), and |h−1−log ρ| ≤ (h−ρ)+(ρ−1)². By (3.2), (ii) and ‖∇h‖ ≤ Cδ all terms are at most C(Λ)δ‖φ‖‖∇h‖.

**(v) A Schur estimate.** *Let p: S² → {|x| ≤ 2} be measurable with |p(ω)−p(ω')| ≥ κ|ω−ω'| for almost all pairs, 0 < κ ≤ 1. Then for a, b ≥ 0 in L²(S²)*
 ∬_{|p(ω)−ξ|≤2/Λ}a(ω)|p(ω)−ξ|^{−3/2}b(ξ)dσ(ω)dσ(ξ) ≤ CΛ^{−1/4}κ^{−3/4}‖a‖‖b‖.
For fixed ω the integral of the kernel over ξ is ≤ CΛ^{−1/2}, because the part of S² in a ball of radius s has area ≤ Cs². Fix ξ. There is ω* ∈ S² with |p(ω)−ξ| ≥ (κ/3)|ω−ω*| for a.e. ω: if I = inf|p−ξ| > 0 (essential infimum), take ω* with |p(ω*)−ξ| ≤ 2I and use κ|ω−ω*| ≤ |p(ω)−ξ|+|p(ω*)−ξ| ≤ 3|p(ω)−ξ|; if I = 0, take a limit point ω* of points ω_j with p(ω_j) → ξ. So the integral over ω is ≤ Cκ^{−3/2}. Schur's test gives the claim.

**(vi) The singular part.** ψ'' is C¹ on R³ and |∇ψ''(p)| ≤ C∫_{|p−ξ|≤2/Λ}|p−ξ|^{−3/2}|φ(ξ)|dσ(ξ); |ψ''| ≤ CΛ^{−1/2}‖φ‖ by the Cauchy–Schwarz inequality. Write y = ρ(ω)ω and
 ψ''(ν)−ψ''(ω) = [ψ''(ν)−ψ''(y)]+[ψ''(y)−ψ''(ω)].
*First bracket.* Let p_τ(ω) = (1−τ)y+τν, 0 ≤ τ < 1. For two boundary points y, y' with normals ν, ν' convexity gives (ν−ν')·(y−y') ≥ 0. So (p_τ−p_τ')·(y−y') ≥ (1−τ)|y−y'|² and |p_τ−p_τ'| ≥ (1−τ)|y−y'| ≥ (1−τ)|ω−ω'|/3. By (v) with a = |ν−y| ≤ |g|+|ρ−1|,
 |∫[ψ''(ν)−ψ''(y)]dσ| ≤ ∫_0^1dτ∫|∇ψ''(p_τ)||ν−y|dσ ≤ CΛ^{−1/4}∫_0^1(1−τ)^{−3/4}dτ·‖φ‖‖∇h‖.
*Second bracket.* The same with the path ω+τ(y−ω), κ = 1/3, a = |ρ−1|: at most CΛ^{−1/4}‖φ‖‖∇h‖.
*Other terms of ℱ(ψ'').* |∫ψ''(ν)(μ−1)| ≤ CΛ^{−1/2}‖φ‖∫(|ρ−1|+|g|²) ≤ CΛ^{−1/2}‖φ‖‖∇h‖; |∫∇ψ''·∇h| ≤ CΛ^{−1/4}‖φ‖‖∇h‖ by (v) with p(ω) = ω, κ = 1; |2∫ψ''(h−1)| ≤ CΛ^{−1/2}‖φ‖‖∇h‖.
Altogether |ℱ(ψ'')| ≤ CΛ^{−1/4}‖φ‖‖∇h‖.

With (iv): |ℱ(Gφ)| ≤ (CΛ^{−1/4}+C(Λ)δ)‖φ‖‖∇h‖. Choose first Λ and then η. ∎

### 3.2 One step of the iteration

For η > 0 let 𝒩_η be the set of convex bodies N = −N with ⟨h_N⟩ = 1, (h_N)_2 = 0 and |h_N−1| ≤ η. Put E(N) = ‖∇h_N‖.

(3.5) *If N = −N is a convex body, B' ↦ ⟨h_{B'N}⟩ is minimal among positive definite symmetric matrices of determinant 1 at B' = I, then (h_N)_2 = 0.* For a symmetric traceless matrix B let q(u) = u·Bu. Then d/ds|_{s=0}⟨h_N(e^{sB}u)⟩ = ⟨h_Nq+∇h_N·½∇q⟩ = ⟨h_Nq⟩−½⟨h_NΔq⟩ = 4⟨h_Nq⟩, and the functions q are the harmonics of degree 2.

> **Lemma 9.** There is η₀ > 0 such that for every N ∈ 𝒩_{η₀} there is a dilate N' of a linear image of ΠN with ⟨h_{N'}⟩ = 1, (h_{N'})_2 = 0 and E(N') ≤ (4/5)E(N).

*Proof.* Let ε > 0 be small and η₀ = η₀(ε) small. N₁ = π^{−1}ΠN satisfies (1−η₀)²B ⊂ N₁ ⊂ (1+η₀)²B. By Proposition 8, ∇h_{N₁} = 2∇Rh_N+e with ‖e‖ ≤ εE(N). As (h_N)_2 = 0, ‖2∇Rh_N‖ ≤ ¾E(N) and ‖(h_{N₁})_2‖ ≤ ‖e‖. So
(3.6) ‖∇h_{N₁}‖ ≤ (¾+ε)E(N), ‖(h_{N₁})_2‖ ≤ εE(N).
Let A = e^B (B symmetric, traceless) minimise ⟨h_{AN₁}⟩; a minimiser exists since ⟨h_{AN₁}⟩ ≥ (1−η₀)²⟨|Au|⟩ → ∞ as |A| → ∞, and |B| ≤ 1 if η₀ is small, since ⟨|Au|⟩ > 1 for A ≠ I. Let j(s) = ⟨h_{N₁}(e^{sB}u)⟩. Then j'(1) = 0 and j'(0) = 4⟨h_{N₁}q_B⟩ ≥ −C|B|εE(N). Moreover j'' ≥ c|B|² on [0,1] (as distributions): with z = e^{sB}u, the second derivative of h_{N₁}(e^{sB}u) is D²h_{N₁}(z)(Bz,Bz)+∇h_{N₁}(z)·B²z, where D²h_{N₁} ≥ 0 and ∇h_{N₁}(z) is a boundary point of N₁ at distance O(√η₀) from z/|z|; so the mean is at least ⟨|Bz|²/|z|⟩−C√η₀|B|² ≥ c|B|². So 0 = j'(1) ≥ −C|B|εE(N)+c|B|², i.e. |B| ≤ CεE(N).
The boundary point of AN₁ with the normal u is Ax, where x = h_{N₁}(w)w+∇h_{N₁}(w), w = Au/|Au|. Its component orthogonal to u is ∇h_{AN₁}(u). So |∇h_{AN₁}(u)| ≤ C|Aw−u|+|A||∇h_{N₁}(w)| ≤ C|B|+(1+C|B|)|∇h_{N₁}(w)|, and since the Jacobian of u ↦ w is 1+O(|B|), ‖∇h_{AN₁}‖ ≤ (1+C|B|)‖∇h_{N₁}‖+C|B| ≤ (¾+Cε)E(N). Let N' = AN₁/⟨h_{AN₁}⟩, where ⟨h_{AN₁}⟩ ≥ (1−η₀)². By (3.5) (h_{N'})_2 = 0. For ε and η₀ small, E(N') ≤ (4/5)E(N). ∎

### 3.3 End of the proof

**Uniform control.** For every η > 0 there is E₀ > 0: if N = −N is a convex body with ⟨h_N⟩ = 1 and ‖∇h_N‖ ≤ E₀, then |h_N−1| ≤ η. Indeed if x ∈ N, then 1 = ⟨h_N⟩ ≥ ⟨|x·u|⟩ = |x|/2; so h_N has the Lipschitz constant 2, and by Poincaré's inequality h_N → 1 in L² and hence uniformly if ‖∇h_N‖ → 0.

**(a)** Let η₀ be as in Lemma 9 and E₀ the corresponding number for η = η₀. ΠK is symmetric and does not change under translations of K; and ΠE' is an ellipsoid if E' is one. So, replacing K by ΠK and ε₀ by Cε₀, we may assume K = −K and that E is centred at 0, and by a linear map E = B. As in the proof of Lemma 9, a linear image of K that minimises the mean width is close to B if ε₀ is small. After a dilation we get a linear image N₀ of K with ⟨h_{N₀}⟩ = 1, (h_{N₀})_2 = 0, |h_{N₀}−1| ≤ η₁, where η₁ → 0 as ε₀ → 0. So E(N₀) ≤ C√η₁ ≤ E₀ and N₀ ∈ 𝒩_{η₀} if ε₀ is small. Lemma 9 gives linear images N_m of Π^mK (Π(AK) is a linear image of ΠK) with E(N_m) ≤ (4/5)^mE(N₀) ≤ E₀, as long as N_{m−1} ∈ 𝒩_{η₀}; and N_m ∈ 𝒩_{η₀} by the choice of E₀. So E(N_m) → 0 exponentially. Then |h_{N_m}−1| → 0, exponentially as well, because a function on S² with Lipschitz constant 2, mean 1 and ‖h−1‖ ≤ t satisfies |h−1| ≤ C√t.
**(b)** If Π²K = cK, then all Π^{2m}K are dilates of K. By (a) the Banach–Mazur distance of K to the ball is 1.
**(c)** P(M) = |ΠM|/|M|² is invariant under affine maps and continuous, and P(ΠM) ≤ P(M) with equality only if Π²M is homothetic to M (Schneider's class reduction). By (a) P(K) ≥ lim P(Π^mK) = P(B) = 3π²/4. If P(K) = P(B), then P(ΠK) = P(K), so Π²K = cK+x and all Π^{2m}K are homothetic to K. By (a) K is an ellipsoid. ∎

## 4. Leads for the remaining question

### 4.1 Reductions [proved]

(4.1) *If Ψ is an affine invariant functional on the symmetric convex bodies (or on the zonoids) of R³ with Ψ(ΠK) ≥ Ψ(K), and equality only for ellipsoids and prisms, then the solutions of Π²K = cK are exactly the ellipsoids and the prisms.* For a solution Ψ(K) ≤ Ψ(ΠK) ≤ Ψ(Π²K) = Ψ(K).

(4.2) Let S_min(K) and w_min(K) be the minima of S(AK) and of ⟨h_{AK}⟩ over A ∈ SL(3), and R_K(e) = (∫|K∩(e^⊥+te)|^{1/2}dt)²/(h_K(e)|K|). *Suppose that for every zonoid K ⊂ R³*
 max_e 4R_K(e) ≥ S_min(K)³/(64·w_min(K)³|K|), *with equality only for ellipsoids and prisms.*
*Then the solutions are exactly the ellipsoids and the prisms.* Proof. By Cauchy's formula ⟨h_{ΠK}⟩ = S(K)/4, and Π(AK) = A^{−t}ΠK for det A = 1; so w_min(ΠK) = S_min(K)/4. Put b(K) = w_min(K)³/|K|. For a solution, |ΠK| = c|K| and c/|K| ≥ 4R_K(e) for all e ((9.2) of `constructor_A.md`). So b(ΠK) = S_min(K)³/(64c|K|) ≤ S_min(K)³/(64·max_e4R_K(e)|K|²) ≤ b(K). Applied to K and to ΠK (b(Π²K) = b(K)) this gives equality everywhere. ∎

(4.3) *Exact form of the entropy method.* Let g > 0 be an even continuous function on S², K = Z(g/2), f the density of S_K, M = ΠK, and
 Q(g) = ∫log(f h_K⁴)dV̄_K−∫log(g h_M⁴)·g h_M dσ/(3|K|)+log(|M|/|K|).
Then Q(g) = D(p‖p')−4I, where p ∝ g(X)g(Y)g(Z)|det(X,Y,Z)| is the law of a random triangle, p' ∝ f(a)f(b)f(c)|det(a,b,c)| the law built from the sides, D the relative entropy and I the conditional mutual information of the lines XY and YZ given X. If K is a solution, then the sum of Q for K and for ΠK is 0. So, if Q ≤ 0 with equality only for ellipsoids, then every solution for which S_K has a positive continuous density is an ellipsoid. (Proof of the identity: insert p = ggg|det|/(6|K|), p' = fff|det|/(6|M|), dadbdc = (|det(a,b,c)|/|det(X,Y,Z)|)³dXdYdZ, |det(a,b,c)| = |det(X,Y,Z)|²/(|X×Y||Y×Z||Z×X|), and the formula for H(XY|X)−H(XY|X,YZ), in which the map Y ↦ XY has the Jacobian |X·a'|/|X×Y|², a' ⊥ Y, Z.) In the discrete setting of Theorem 3 one has I = H(side)−H(X); there D(p‖p') ≤ 4I, which we have only tested, would be stronger than Theorem 3.

### 4.2 Numerical evidence [numerical]

`code_A2/` tests, for random bodies, whether Π improves affine invariants:

| functional | tests | result |
|---|---|---|
| volume product: |ΠK||(ΠK)°| ≥ |K||K°| | 3000 random polytopes, zonotopes, perturbed prisms | no violation (smallest ratio 1−6·10⁻⁸, attained at prisms) |
| b(ΠK) ≤ b(K) (4.2) | 340 random polytopes and zonotopes | no violation (equality at prisms up to 10⁻⁴) |
| ∫log(f_Kh_K⁴)dV̄_K−2log|K| decreases under Π | 100 smooth densities g | no violation |
| Q(g) ≤ 0 (4.3) | 100 smooth densities, 9 near prisms | no violation |
| hypothesis of (4.2) | 21 random polytopes and zonotopes, 10 near the ball | no violation; clear slack except near ellipsoids and prisms |

Near the ball each statement holds to second order, because the component of degree m of h_K−⟨h_K⟩ is multiplied by 2P_m(0) under the normalised Π, and |2P_m(0)| < 1 for m ≥ 4 (degree 2 is the direction of the ellipsoids). Each of the first two statements would finish the classification by (4.1). The first one, *Π increases the volume product of symmetric convex bodies in R³*, looks the most natural to us; we did not find it in the literature.

## 5. Literature for the additions

Planar log-Minkowski inequality: Böröczky–Lutwak–Yang–Zhang (2012). Local results: Saroglou–Zvavitch, J. Funct. Anal. 272 (2017), Theorems 1.1, 1.3 (curvature function close to a constant in L^∞, all d ≥ 3); Ivaki, Mathematika 64 (2018) (C²). The global inequality in Theorem 7(c) for all convex bodies in R³ is claimed in the unrefereed preprint of Chen, Feng, Li, Xi and Xu (August 2026); it is not used here. Theorem 6 and Theorem 7(a),(b): not found (searches as in `LITERATURE.md`, and "log-Minkowski" with "projection body", "volume product" with "projection body").

## 6. Hints for the auditor

1. Step 1 of Section 2: ∫S(K,[−X,X];·)dS_L(X) = 2S_K uses ΠL = K. The two directions of the chain use (2.2) for K and for L.
2. Proposition 8: (3.2); the sign in (ii) (Δv+2v ≥ 0 tested against h+v−2 ≥ 0); the target functional (3.3) contains −∫ψ, so that constants are treated correctly; the exponent count in (v)–(vi): the kernel of G is |·|^{−1/2}, its gradient |·|^{−3/2}, and (1−τ)^{−3/4} is integrable (this is where n = 3 is used).
3. Lemma 9: the convexity of j; only |B| ≤ CεE(N) is needed.

## 7. Text for the sheet (LaTeX)

```latex
\item[(xii)] \emph{Comparison of solutions.} If $\Pi^2K=c_KK$ and $\Pi^2N=c_NN$ in $\R^3$, then $\int\log(h_N/h_K)\,h_K\,dS_K\ge|K|\log(c_N/c_K)$; if $K$
is not a prism, equality holds only for dilates. (Planar log-Minkowski inequality of B\"or\"oczky, Lutwak, Yang and Zhang on all projections of $K$ along
directions $X$, integrated against $S_{\Pi K}$, and iterated.)
\item[(xiii)] \emph{Neighbourhood of the ellipsoids without regularity.} There is $\varepsilon_0>0$ such that for every convex body $K\subset\R^3$ whose
Banach--Mazur distance to the ball is at most $1+\varepsilon_0$ the iterates $\Pi^mK$ converge to the ball in the Banach--Mazur distance; if $\Pi^2K=cK$, then
$K$ is an ellipsoid. Known before under the assumption that the curvature function is close to a constant (Saroglou--Zvavitch) or that $K$ is $C^2$-close to a
ball (Ivaki).
```

## Errata after the audit
Added at the record, 22 December 2026, 04:01 PT. The text above is the audited version (md5 b80a6ba7149e64e5901569279de4a7ab).
1. *Lemma 9 and Section 3.3(a) (F1).* (3.5) is applied to AN₁ (and to N₀), where A minimises ⟨h_{AN₁}⟩ among positive definite symmetric matrices of determinant 1. Every G ∈ SL(3) is G = OP with O orthogonal and P = (G^tG)^{1/2}, and ⟨h_{GN₁}⟩ = ⟨h_{N₁}(PO^tu)⟩ = ⟨h_{PN₁}⟩. So A is a minimiser over all of SL(3), and (3.5) applies.
2. *Theorem 6, credits (F2).* Solutions are zonoids, and for a zonoid K ⊂ ℝⁿ and every convex body N = −N van Handel proved ∫log(h_N/h_K)dV̄_K ≥ (1/n)log(|N|/|K|) (arXiv:2202.09429, Corollary 1.6). The bound of Theorem 6 is better if and only if c_N/|N| > c_K/|K|. For ellipsoids N it is not better, if Petty's conjectured inequality for n = 3 is granted (unrefereed preprint of Chen, Feng, Li, Xi and Xu). The method of Step 1 is that of D. Xi, arXiv:2307.04266, Section 4.3.
3. *Theorem 7, credits (F3).* The scheme (linear normalisation that removes degree 2, contraction of the higher degrees) is that of Fish–Nazarov–Ryabogin–Zvavitch (2011) for intersection bodies and of Saroglou–Zvavitch (2017). New is Proposition 8. Saroglou and Zvavitch remark after their Theorem 1.3 that one might hope for |ΠK||K|^{1−d} ≥ |ΠB||B|^{1−d} under closeness in the Banach–Mazur distance, and explain why their proof does not give it; for d = 3 Theorem 7(c) does.
4. *Section 1, "3π²|E|/(4c_K)".* See 2.
5. The blind reconstruction has a shorter proof of Proposition 8 with the rate Cη^{1/10}; the sheet follows it.
