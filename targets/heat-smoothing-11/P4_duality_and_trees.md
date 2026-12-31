Curated by Paata Ivanisvili

# N213, line P, 30 December 2026. Duality for reversible chains, and why a universal field cannot exist

**Final version, 31 December 2026** (integrator). Base: the audited text, md5 2058ad401a73b85d066fdbfd4e6ebadb. The fixes of the hostile audit (`audit_hostile_2.md`, I1 to I5 and I7) stand at the marks [Fix …], additions of the integrator at the marks [I]. Checks: `AUDIT.md`.

p > 2, C ≥ 0, a_p = |a|^{p−2}a, Φ(a,b) = (a−b)(a_p−b_p) + C(|a|^{p/2}−|b|^{p/2})². Levels λ_1 < … < λ_L in [d,∞), Λ = diag(λ_i), s(z) = Σz_i for z ∈ ℝ^L.
Finite reversible chain: finite set X, π(x) > 0, w(x,y) = w(y,x) ≥ 0, Nu(x) = π(x)^{−1}Σ_y w(x,y)(u(x)−u(y)), E u = Σπ(x)u(x).

## 1. Duality (complete proof)

**Theorem 1.** For fixed p, C, c > 0 and Λ the following are equivalent.
 (U) For every finite reversible chain and all real f_i with Nf_i = λ_i f_i, f = Σf_i:  E f_pNf + C E|f|^{p/2}N|f|^{p/2} ≥ c d E|f|^p.
 (F) There is g: ℝ^L → ℝ^L with
   (1') ⟨z−z', g(z)−g(z')⟩ ≤ Φ(s(z),s(z')) for all z, z';   (2') ⟨Λz, g(z)⟩ ≥ c d |s(z)|^p for all z.
 In (F) one can take g odd and homogeneous of degree p−1.

*(F) ⇒ (U).* Put z(x) = (f_i(x)). Then E⟨Λz,g(z)⟩ = Σ_iE g_i(z)Nf_i = ½Σw(x,y)⟨z(x)−z(y), g(z(x))−g(z(y))⟩ ≤ ½Σw(x,y)Φ(f(x),f(y)), which is the left side of (U); by (2') the first term is ≥ c d E|f|^p. ∎

*(U) ⇒ (F).* Step 1 (a chain with all jumps). Let A ⊂ ℝ be finite, A = −A, 0 ∈ A ≠ {0}, Z = A^L, 0 < r < λ_1. Let each coordinate z_i change its sign with rate (λ_i−r)/2, and let with rate r the whole vector be replaced by an independent uniform point of Z. This chain is reversible for the uniform measure π°, all w°(z,z') > 0, and Nz_i = (λ_i−r)z_i+rz_i = λ_iz_i.
 Step 2 (Farkas). On Z consider all w = (w_{zz'}) ≥ 0 symmetric, π = (π_z) ≥ 0 with
   (E) Σ_{z'}w_{zz'}(z−z') = π_zΛz for all z ∈ Z.
 J(w,π) = ½Σw_{zz'}Φ(s(z),s(z')) − c dΣπ_z|s(z)|^p is ≥ 0 on this cone: if all π_z > 0 this is (U) for X = Z, f_i(z) = z_i; in general add ε(w°,π°) and let ε → 0. By the lemma of Farkas there are vectors g(z) ∈ ℝ^L such that J(w,π) − Σ_z⟨g(z), Σ_{z'}w_{zz'}(z−z')−π_zΛz⟩ has nonnegative coefficients. The coefficient of w_{zz'} gives (1'), the coefficient of π_z gives (2'), on Z.
 Step 3 (bounds). The set 𝒢_Z of all g on Z with (1'), (2') is closed and convex. If it were unbounded, it would contain a ray g+th, h ≠ 0; then ⟨z−z',h(z)−h(z')⟩ ≤ 0 ≤ ⟨Λz,h(z)⟩ on Z. As Σπ°⟨Λz,h(z)⟩ = ½Σw°⟨z−z',h(z)−h(z')⟩ and all weights are positive, all these numbers are 0. With z' = 0 and h_0 = h−h(0): ⟨z,h_0(z)⟩ = 0, ⟨z,h_0(z')⟩ = −⟨z',h_0(z)⟩; so with z' = ae_j, h_0(z)_j = −⟨z,h_0(ae_j)⟩/a is linear, h_0(z) = Kz, K antisymmetric. 0 = ⟨Λz,h(0)+Kz⟩ for z and −z gives h(0) = 0 and Σ(λ_i−λ_j)K_ijz_iz_j = 0, so K = 0. Contradiction. So 𝒢_Z is compact.
 Step 4 (all points). Take Z_k = (2^{−k}ℤ∩[−2^k,2^k])^L. The restriction maps 𝒢_{Z_{k+1}} → 𝒢_{Z_k} are maps of nonempty compact sets, so there is g on D = ∪Z_k with (1'), (2'). Let z_0 ∈ ℝ^L and let v_1,…,v_m ∈ D be the vertices of a cube around z_0. For z ∈ D near z_0 and every unit vector e, max_j⟨z−v_j,e⟩ ≥ δ > 0; by (1') ⟨z−v_j,g(z)⟩ ≤ Φ+⟨z−v_j,g(v_j)⟩ ≤ C_0; with e = g(z)/|g(z)|: |g(z)| ≤ C_0/δ. So g is locally bounded; for z ∉ D let g(z) be a cluster value of g(z_n), D ∋ z_n → z. (1'), (2') remain true.
 Step 5. The set of all solutions on ℝ^L is convex and compact (pointwise bounds of steps 3, 4). The maps g ↦ t^{1−p}g(t·), t > 0, and g ↦ −g(−·) commute, are affine and preserve it; by Markov–Kakutani there is a common fixed point. ∎

**Versions.** [Fix I5] In (i) and (ii) only (F) ⇒ (U) is claimed. (i) *Semigroup.* For a symmetric Markov operator P with Pf_i = q_if_i, q_i ≤ e^{−τd}, apply Theorem 1 to N = I−P: (1') as before, (2'_τ) Σ(1−q_i)z_ig_i(z) ≥ c(1−e^{−τd})|s|^p give E f_p(f−Pf)+C E|f|^{p/2}(I−P)|f|^{p/2} ≥ c(1−e^{−τd})E|f|^p. Only the ratios of the numbers 1−q_i matter.
(ii) *Diffusions.* If N is the generator of a symmetric diffusion with carré du champ Γ and g is C¹, then E g_i(z)Nf_i = Σ_jE ∂_jg_i(z)Γ(f_i,f_j), so (1') is needed only infinitesimally: ⟨ζ,Dg(z)ζ⟩ ≤ (p−1+Cp²/4)|s(z)|^{p−2}s(ζ)² for all z, ζ.
(iii) *Trajectories.* With u(τ) = Σe^{−λ_iτ}z_i and g_i = ∫e^{−λ_iτ}dg_u(τ): (1') is ∫(u−v)(dg_u−dg_v) ≤ Φ(u(0),v(0)), (2') is −∫u'dg_u ≥ c d|u(0)|^p.

## 2. There is no constant for all reversible chains (complete proof)

**Theorem 2.** Let p > 2, 0 < b ≤ 1. There are a finite reversible chain [Fix I1] (a birth and death chain with one additional state) and a real f in the span of the eigenfunctions of N with eigenvalues ≥ 3 such that E f_pNf ≤ 3b²E|f|^p.
Hence, for every C, the best c in (U) tends to 0 along suitable finite sets Λ (note E|f|^{p/2}N|f|^{p/2} ≤ (p²/(4(p−1)))E f_pNf), and fields g with a constant c > 0 independent of L do not exist.

*Proof.* **The chain.** Let 2 ≤ M < R, X = {1,…,R}, h(y) = e^{b min(y,M)/2}, π = h², α = e^{b/2}+e^{−b/2}. Let S be the matrix on ℝ^X with S_{yy} = α, S_{y,y±1} = −1, and N = h^{−1}Sh, i.e. Nu = h^{−1}S(hu). With h(0) := h(R+1) := 0,
   Nu(y) = Σ_{y'=y±1, y'∈X}(h(y')/h(y))(u(y)−u(y')) + κ(y)u(y),  κ(y) = α−(h(y−1)+h(y+1))/h(y) ≥ 0
(κ = e^{−b/2} at y = 1, 0 for 1 < y < M, e^{b/2}−1 at M, > 0 for y > M). So N generates a symmetric sub-Markov semigroup P_s on L²(π) (killing κ), contractive on all L^r(π). The eigenfunctions are h^{−1}sin(θ_jy), θ_j = πj/(R+1), with eigenvalues α−2cosθ_j. Let θ* = 2π/3, E_low = span{h^{−1}sin(θ_jy): θ_j < θ*}, T = span of the others = the annihilator of E_low; on T all eigenvalues are ≥ α−2cosθ* ≥ 3.
 **The function.** a = b(1/2−1/p), Y_0 = ⌈100/b²⌉ < M, G(y) = sin(πy/Y_0) for 0 ≤ y ≤ Y_0, G = 0 otherwise, g(y) = e^{−by/p}G(y). On {1,…,M} we have π^{1/p} = e^{by/p}, so ‖g‖_p = ‖G‖_{ℓ^p}, and from hg = e^{ay}G
   π^{1/p}Ng (y) = (α−2cosh a)G(y)−e^{a}(G(y+1)−G(y))−e^{−a}(G(y−1)−G(y)).
 As α−2cosh a ≤ 2cosh(b/2)−2 ≤ b²/3, |G(y±1)−G(y)| ≤ π/Y_0 and ‖G‖_p ≥ 2^{−1/2}(Y_0/4)^{1/p}, we get ‖Ng‖_p ≤ (b²/3+33/Y_0)‖g‖_p ≤ b²‖g‖_p.
 **Claim.** For fixed b, p and R = 2M, M → ∞:  η_M := sup{|⟨g,ψ⟩_π| : ψ ∈ E_low, ‖ψ‖_{L^{p'}(π)} ≤ 1} → 0.
 Let φ = hψ = Σ_{θ_j<θ*}m_jsin(θ_jy), a function on ℤ (odd, 2(R+1)-periodic). Since (2−p')/(2p') = 1/2−1/p,
   ‖ψ‖^{p'}_{p'} = Σ_y|φ(y)|^{p'}h(y)^{2−p'} = Σ_{y=1}^R(|φ(y)|e^{a min(y,M)})^{p'} ≤ 1,  so |φ(y)| ≤ e^{−a min(|y|,M)} for |y| ≤ R and |φ| ≤ 1 on ℤ.
 If the claim is false, there are M_k → ∞ and such φ_k with |Σ_{y≤Y_0}g(y)h(y)φ_k(y)| ≥ ε_0 > 0. A subsequence converges at every y ∈ ℤ to φ with |φ(y)| ≤ e^{−a|y|}, φ ≠ 0. Let T(θ) = Σt_ye^{iyθ} be C^∞ on the circle with T = 0 for |θ| ≤ θ*. Then Σ_yt_yφ_k(y) = Σ_jm_j(T(θ_j)−T(−θ_j))/2i = 0, and by dominated convergence Σt_yφ(y) = 0. So the function φ̂(θ) = Σφ(y)e^{−iyθ} vanishes for θ* < |θ| ≤ π. But φ̂ is analytic in |Im θ| < a; so φ̂ = 0 and φ = 0, a contradiction.
 **Conclusion.** Fix M with η_M ≤ ⅛‖g‖_p. By Hahn–Banach there is h_0 with ‖h_0‖_{L^p(π)} ≤ ⅛‖g‖_p and ⟨h_0,ψ⟩ = ⟨g,ψ⟩ on E_low. So f_0 = g−h_0 ∈ T. For s = 1/(4b²): ‖P_sf_0‖_p ≥ ‖g‖_p−s‖Ng‖_p−‖h_0‖_p ≥ (5/8)‖g‖_p, ‖f_0‖_p ≤ (9/8)‖g‖_p. Since −(d/dσ)log‖P_σf_0‖_p = E f_pNf/E|f|^p for f = P_σf_0 ∈ T, for some σ ∈ [0,s] this number is ≤ s^{−1}log(9/5) ≤ 2.4b².
 [Fix I1] **No killing.** Add a state ∂ with mass Π and w(y,∂) = κ(y)π(y). In the coordinates π^{1/2}u the matrix of the new N is S on X; the other entries are −κ(y)(π(y)/Π)^{1/2} and Σκ(y)π(y)/Π. So it tends to S ⊕ 0 as Π → ∞. The eigenvalues that belong to T are ≥ α−2cos θ* = 2cosh(b/2)+1 > 3 and are separated from all other eigenvalues of S ⊕ 0. Let f_Π be the image of (f,0) under the spectral projection of the new N for the eigenvalues near them; these are > 3 for large Π. Then f_Π → f on X, Π^{1/2}f_Π(∂) → 0 and Π^{1/2}(Nf_Π)(∂) → 0. Hence the contributions of ∂ to E|f_Π|^p and to E(f_Π)_pNf_Π are O(Π^{1−p/2}) → 0, and the quotient tends to its value for f in the chain with killing, which is ≤ 2.4b². So it is ≤ 3b² for large Π. ∎

**Remarks.** (a) Numbers [numerical, code/tree.py; distance to the root in a binary tree of depth M, p = 4, smallest k_p/d]: .728, .629, .533, .449, .373, .315 for M = 10, 20, 40, 80, 160, 320; [Fix I2: the printed numbers are upper bounds, the minima are .724, .621, .530, .447, .373 for M = 10, …, 160] In this range (d/k)^{1/2} grows by about .12 per doubling. For a fixed b the quotient does not tend to 0 (binary tree, p = 4: it stays ≥ .017). One has to let b → 0 together with M → ∞; this gives k/d ≤ C_p/log²L (NO_FIELD_AND_SPEEDS.md). So c(L) is not small for small L, and tests with 2 or 3 levels cannot see the effect.
(b) The measure π is log-concave. [heuristic] The same happens for the Gauss measure restricted to a half-line x ≤ x_0 with reflection at x_0 (k ~ x_0², d ~ x_0²log²x_0): so curvature ≥ 1 does not help. What is used is a wall at the thin end: there no function of low energy is localised in L^{p'}.
(c) In E_low the product of two functions of low energy is not of low energy. On the cube deg(uv) ≤ deg u+deg v. This is the property that has to be used.
(d) Theorem 2 was found independently by lines M (22:45, first), Q (22:48), P (22:49), R and Z; the proof above is self-contained [Fix I2] (finite chain; all constants explicit except M, which comes from compactness).

## 3. The cube: two statements that use the product structure

T_d = functions on {−1,1}^n with f̂(S) = 0 for |S| < d; Γ(R) = ¼Σ_k(R−R∘σ_k)², σ_k = change of the k-th sign; P_sf(x) = f(e^{−s}x) for the multilinear extension.

**Theorem 3 (weights which are sums of squares).** Let f ∈ T_d be complex valued, R_1,…,R_m real polynomials of degree ≤ r < d, Σ = ΣR_i². Then
   (d−r) E Σ|f|² ≤ Re E Σ f̄Nf + E|f|²ΣΓ(R_i).
*Proof.* R_if ∈ T_{d−r}, so (d−r)E|R_if|² ≤ E R_if̄N(R_if). For one k, with ′ = ∘σ_k:  E Rf̄(Rf−R′f′)−E R²f̄(f−f′) = E(R²−RR′)f̄f′, real part (symmetrise) ½E(R−R′)²Re f̄f′ ≤ ½E(R−R′)²|f|². Sum over k with the factor ½. ∎
**Corollary.** Let p > 2 and suppose there are A, B, δ > 0 such that for all n, κ ≥ 1 and all real h with ‖Nh‖_p ≤ κ‖h‖_p (no tail condition) there are real polynomials R_i of degree ≤ Aκ with
   (V) ‖Σ‖_{p/(p−2)} ≤ ‖h‖_p^{p−2},  E Σh² ≥ δ‖h‖_p^p,  E h²ΣΓ(R_i) ≤ Bκ‖h‖_p^p.
 Then ‖Nf‖_p ≥ c d‖f‖_p on T_d, [Fix I3] c = c_1δ/(Aδ+1+B), c_1 = (2p−2)/(p²−2p+2) ≤ 1. (If κ > 1, then ‖Nf‖_p/‖f‖_p = κ ≥ dδ/(Aδ+1+B). If κ = 1, then dδ/(Aδ+1+B) ≤ 1, and ‖Nf‖_p ≥ c_1‖f‖_p by the case d = 1 of Heilman, Mossel and Oleszkiewicz.), and the full linear rate holds for p. [For f ∈ T_d put κ = max(1,‖Nf‖_p/‖f‖_p); (d−Aκ)δ ≤ κ+Bκ. The last step: on T_d the numerical range of N lies in a sector of angle < π/2 and N ≥ cd in norm, so ‖P_t‖ ≤ ½ on T_d for t = C_p/(cd) by the Cauchy integral around the sector cut at |ζ| = cd/2.]
 [Fix I4] According to two working texts that are not part of this record (a construction of line T and a theorem of line M; not proved here), hypothesis (V) is false for every p > 2. Theorem 3 itself is correct; the corollary is then empty and is not used. The idea was: the tail condition is replaced by an approximation statement for all smooth functions: |h|^{p−2} has to be visible to a sum of squares of polynomials of degree O(κ). On trees such a statement has no meaning, because the low energy functions do not form a filtered algebra.

**Theorem 4 (smooth coordinate laws).** Let ψ: ℝ → [−1,1] be odd, increasing, with e^{−tN}ψ ≥ e^{−Ct}ψ on (0,∞) for all t > 0 (N = Ornstein–Uhlenbeck; enough: ψ ∈ C^{1,1}, −ψ″+gψ′ ≤ Cψ for g > 0). Let μ be the law of ψ(g), g standard Gaussian, and f = Σ_{|S|≥d}f̂(S)y_S multilinear. Then for p ≥ 2, s ≥ 0
   ‖f(e^{−s}y)‖_{L^p(μ^n)} ≤ e^{−2ds/(Cp)}‖f‖_{L^p(μ^n)}.
*Proof.* F(g) = f(ψ(g_1),…,ψ(g_n)) has only Hermite terms of degree ≥ d, because ψ is odd; e^{−tN}F = f(ψ_t(g_1),…), ψ_t = e^{−tN}ψ. By the theorem in Gauss space (paper/heat-smoothing-gauss-space, Theorem 1.1) ‖e^{−tN}F‖_p ≤ e^{−2dt/p}‖F‖_p. Given |g_i|, the point (e^{−Ct}ψ(g_i))_i is a conditional expectation of (ψ_t(g_i)η_i)_i, η_i independent signs with mean e^{−Ct}|ψ(g_i)|/|ψ_t(g_i)| ≤ 1; f is multilinear, so by Jensen ‖f(e^{−Ct}ψ(g))‖_p ≤ ‖f(ψ_t(g))‖_p. ∎
 Example: ψ = ±1 for |g| ≥ w and smooth in between [Fix I7: for instance ψ(g) = sin(πg/(2w)) for |g| ≤ w; then −ψ''+gψ' ≤ (π²/(4w²)+1)ψ for g > 0, because x cos x ≤ sin x, so C = π²/(4w²)+1]: μ = μ_w has mass 1−O(w) at ±1 and mass O(w) spread over (−1,1); C ~ w^{−2}. So with ANY fixed amount w > 0 of smoothing of the two atoms the full linear rate is a theorem, with constant ~ w²/p. The cube is the limit w → 0. (With ψ = sgn one gets ‖P_sf‖_p ≤ e^{−cds²/p}‖f‖_p for s ≤ 1; [Fix I7] one can take c = 1.2.)
