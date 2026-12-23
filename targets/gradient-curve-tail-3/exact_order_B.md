Curated by Paata Ivanisvili

# The exact order of the tail of ℓ_z — target `gradient-curve-tail-3` (problem N064), part B

Written on December 22, 2026 (Pacific time), after `blind_reconstruction_A.md` ("part A" below). For this part I read `paper/gradient-curve-tail/main.tex` (introduction and Theorem D); no constructor or audit file was opened.

## 0. Result

**Theorem E.** There are absolute constants c > 0 and R_0 such that for all z ∈ ℂ and R ≥ R_0
 P{ℓ_z > R} ≤ exp( −c R^{3/2}(log R)^{1/4} ).

With Theorem D of the paper, P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}) for R ≥ 5·10¹¹, this gives

 **c R^{3/2}(log R)^{1/4} ≤ −log P{ℓ_z > R} ≤ 26 R^{3/2}(log R)^{1/4} (R ≥ R_0),**

that is, the order of decay asked for in Question 12.2 of Nazarov–Sodin–Volberg: φ(R) = R^{3/2}(log R)^{1/4}. The lower mechanism of the paper (a crest along a spiral with turns about √(log R) apart) is optimal up to a constant; the upper bound of part A was wasteful in one place, the local bound for the length.

**Corollary F.** For all R ≥ 2, with absolute constants 0 < c' < C', c'R^{3/2}(log R)^{1/4} ≤ −log P{ℓ_z > R} ≤ C'R^{3/2}(log R)^{1/4}. (−log P{ℓ_z > R} is nondecreasing in R, finite, and positive at R = 2, because a point close to a zero has ℓ_z ≤ 2; so bounded R only change the constants.)

*Status.* The proof below is complete, given Theorem D of the paper for the other inequality. It has been checked only by me; Section 12 lists the points that an auditor should look at first.

**Idea.** Three costs: time R²/K; depth K times (area + number of zeros) of the region visited (part A, Proposition 4, no logarithmic loss); and the new *packing inequality*: a gradient curve on which |∇U| is typically ≤ δ = R^{−c} satisfies
 area + number of zeros ≥ c·length·√(log R) (Proposition B9).
Then R²/K = K·R√(log R) gives K = R^{1/2}(log R)^{−1/4} and the cost R^{3/2}(log R)^{1/4}.
The packing inequality is proved as follows. In a disc of radius r = √(log R) the function S = f'/f is, up to R^{−60}, a rational function of degree ≤ N + C log R, N the number of zeros nearby. Critical points of U are the fixed points of the anti-rational map σ = conj(S), because σ(z) = z + ∇U(z), and nondegenerate local maxima of U are *attracting* fixed points. By Fatou's theorem (this is the argument of D. Khavinson and G. Neumann) there are at most 2deg S − 2 of them. Now multiply f by exp(ε cos(kz)) with a very small ε and k = c√(log R): this changes the degree only by C log R, but it creates about k·(length) local maxima along every almost critical crest. So k·(length of the crests in the disc) ≤ C(N + log R).

## 1. Set-up

Notation as in part A: L = log R, F = (f'/f)', D²U = M(F) − Id, f_λ and ζ_k^{(λ)}, n_λ = ν(D(λ,4)), D_λ = D(λ,1), M_t. By translation invariance z = 0. Now
 **K = R^{1/2}L^{−1/4}**, T = R²/(64K) = R^{3/2}L^{1/4}/64, Λ = ℤ[i] ∩ D(0,2R).
E_1 = {U(0) > L}, E_2 = {τ_0 > T}, P(E_1) + P(E_2) = e^{−R²} + e^{−2T}. 𝒢 is the good event of part A for this Λ, P(𝒢^c) ≤ CR²e^{−R²}. C, c are absolute constants; "large R" means R ≥ R_0.

Suppose from now on that ℓ_0 > R, that 𝒢 holds and that E_1, E_2 do not occur. Let Γ* be the initial arc of the trajectory of length R, and Γ_j = Γ* ∩ {−2^{j+1}K < U ≤ −2^jK}, ℓ_j its length, K_j = 2^jK. Section 4 and Lemma 3 of part A use only KT = R²/64, T ≤ R², K ≥ L; so there is 0 ≤ j ≤ CL with
 ℓ_j ≥ R/(4(1+j)²), (1.1)
and by (4.2) of part A Σ_{λ∈V_j}(1+n_λ) ≥ cR/((1+j)³L²). Fix this j.

*Large j.* If 2^j > L⁶, then 2^j(1+j)^{−3} ≥ L⁵ for large R, and Proposition 4 of part A (K̂ = K_j, S = cR/((1+j)³L²)) bounds the probability by exp(−c·min(K_jS, S²)) ≤ exp(−R^{3/2}L²). So from now on **2^j ≤ L⁶**; in particular 1+j ≤ C log L.

*Good points.* Let Γ_j be parametrized by arclength s ∈ [0,ℓ_j], g(s) = |∇U|. Then ∫g ds ≤ K_j and ∫ds/g ≤ T. Let M denote the centred maximal function on [0,ℓ_j] (functions extended by 0), |{Mh > t}| ≤ 3‖h‖₁/t. Put
 δ = 192K_j/ℓ_j, a = ℓ_j/(192T).
The set 𝒮 of all s with Mg(s) ≤ δ and M(1/g)(s) ≤ 1/a has measure ≥ (31/32)ℓ_j. For s ∈ 𝒮: a ≤ g(s) ≤ δ, and for 0 < l ≤ ℓ_j/2 at least one of the arcs [s,s+l], [s−l,s] lies in [0,ℓ_j]; call it Γ(s,l). Then
 ∫_{Γ(s,l)}g ≤ 2δl, ∫_{Γ(s,l)}1/g ≤ 2l/a. (1.2)
By (1.1) and 2^j ≤ L⁶, R^{−1} ≤ δ ≤ R^{−2/5}, and δ/a = 192²K_jT/ℓ_j² ≤ C2^j(1+j)⁴, so C(1+j) dyadic intervals cover [a/8, 8δ].

## 2. A covering lemma (energy method)

**Lemma B1.** Let 0 < κ_0 < ¼. On 𝒢, for every λ ∈ Λ with |λ| ≤ R+1 there is a family 𝒬_λ of dyadic squares Q (side s_Q ≤ 1/8, centre z_Q) in λ+[−1,1]², with disjoint interiors, covering λ+[−1,1]² up to 𝒵, such that f has no zero in D(z_Q,4s_Q),
 |F(z) − F(z')| ≤ κ_0(1+|F(z')|) for z, z' ∈ D(z_Q,2s_Q), (2.1)
and the number of Q ∈ 𝒬_λ with s_Q = 2^{−k} is ≤ C(κ_0)(1+n_λ)(L+k)².

*Proof.* Let λ = 0, n = n_λ. ψ = log(1+|F|) is ≥ 0, subharmonic and locally Lipschitz off 𝒵. Let s = 2^{−k}, k ≥ 3, let a_1,…,a_n be the zeros in D(0,4), χ(z) = min(1,(dist(z,{a_i})/s − 1)⁺), and φ a cutoff function, φ = 1 on D(0,2), supp φ ⊂ D(0,3), |∇φ| ≤ 2. By (2.1) of part A, ψ ≤ C(L+k) on the support of χφ. As ψ ≥ 0 and Δψ ≥ 0 there, testing with ψ(χφ)² gives (Caccioppoli)
 ∫(χφ)²|∇ψ|² ≤ 4·C(L+k)²∫|∇(χφ)|² ≤ C(L+k)²(1+n). (2.2)
 Call a square Q ⊂ [−1,1]² of side s *slow* if f has no zero in D(z_Q,8s) and ∫_{D(z_Q,4s)}|∇ψ|² ≤ η; note D(z_Q,4s) ⊂ D(0,2). Of the squares of level k at most Cn have a zero of f in D(z_Q,8s); by (2.2) at most C(1+n)(L+k)²/η of the others are not slow. *A slow square satisfies (2.1) if η = η(κ_0) is small:* let κ be the mean of ψ over D(z_Q,4s). By Poincaré's inequality and the sub-mean value property ψ ≤ κ + C√η on D(z_Q,3s), and ψ(z_1) ≥ κ − C√η for some z_1 ∈ D(z_Q,s). So with A_0 = exp(κ+C√η): 1+|F| ≤ A_0 on D(z_Q,3s), 1+|F(z_1)| ≥ A_0(1−ε_1), ε_1 → 0 as η → 0. As in Step 2 of Lemma 2 of part A, the Schwarz–Pick lemma in D(z_Q,3s) (pseudohyperbolic distance of z ∈ D(z_Q,2s) and z_1 at most 9/11) gives |F(z) − F(z_1)| ≤ 9ε_1A_0, and (2.1) follows. Let 𝒬_λ be the maximal slow squares (levels k ≥ 3). Every point off 𝒵 lies in one, since ψ is Lipschitz near it. A square of 𝒬_λ of level k ≥ 4 has a parent that is not slow; there are C squares of level 3. ∎

*Tiny squares.* Apply Lemma B1 with κ_0 = 1/200. Let 𝒮_tiny be the set of s ∈ 𝒮 with Γ_j(s) in a square Q ∈ ⋃_{λ∈V_j}𝒬_λ with s_Q ≤ δ^{1/2} (choose for each point one λ with |Γ_j(s) − λ| ≤ 1/√2 and one square). By Lemma 1 of part A (with D_0 = D(z_Q,2s_Q), and C(1+j) dyadic values of |∇U|)
 |𝒮_tiny| ≤ C(1+j)Σ_{λ∈V_j}Σ_{2^{−k}≤δ^{1/2}}2^{−k}(1+n_λ)(L+k)² ≤ C(1+j)δ^{1/2}L²Σ_{λ∈V_j}(1+n_λ) ≤ R^{−1/6}Σ_{λ∈V_j}(1+n_λ).
If Σ_{λ∈V_j}(1+n_λ) ≥ R^{1/10}ℓ_j, then Proposition 4 of part A bounds the probability by exp(−R^{3/2+1/20}). So we may assume the opposite, and then |𝒮_tiny| ≤ ℓ_j/100.

## 3. At good points |F| is close to 1

**Lemma B2.** Let s ∈ 𝒮∖𝒮_tiny, p = Γ_j(s). Then 9/11 < |F(p)| < 11/9.

*Proof.* p ∈ Q with s_Q ≥ δ^{1/2} and (2.1) with κ_0 = 1/200; D(p,s_Q) ⊂ D(z_Q,2s_Q). Let A = 1+|F(p)| and suppose ||F(p)|−1| ≥ A/10. The eigenvalues of D²U(p) are −1±|F(p)|, both of modulus ≥ A/10, and ‖D²U − D²U(p)‖ ≤ A/200 in D(p,s_Q). So |∇U(z) − ∇U(z')| ≥ (A/11)|z−z'| there. Let l = 3·10⁴δ ≤ s_Q/2. For δ' > 0 the set W_{δ'} = {z ∈ D̄(p,l) : |∇U| ≤ δ'} has diameter ≤ 22δ'/A, so U(W_{δ'}) has diameter ≤ (22δ'/A)(δ' + 1.01·22δ') ≤ 520δ'²/A, and the part of Γ(s,l) with δ'/2 < |∇U| ≤ δ' has length ≤ (2/δ')·520δ'²/A ≤ 1040δ'. Summing over δ' = 8δ·2^{−i}, i ≥ 0, the part of Γ(s,l) with |∇U| ≤ 8δ has length ≤ 1.7·10⁴δ. By (1.2) the part with |∇U| > 8δ has length ≤ l/4. So l ≤ l/4 + 1.7·10⁴δ, a contradiction. Hence ||F(p)|−1| < (1+|F(p)|)/10. ∎

## 4. The rational model in a disc of radius √L

Let **r = √L**. Fix q ∈ Λ with |q| ≤ R+r, and write f for f_q, so q becomes 0; N = N_q := ν(D(q,16r)).

**Lemma B3.** On 𝒢 there is a rational function S̃ = P'/P + T, P monic of degree N with the zeros of f in D(0,16r), T a polynomial of degree ≤ 100L, such that with F̃ = S̃' and Ũ = log|P| + Re∫_0^zT − ½|z|²
 |S̃ − f'/f| ≤ R^{−60}, |F̃ − F| ≤ R^{−60}, |Ũ − U − const| ≤ R^{−59} on D(0,3r). (4.1)
F̃ has at most 2N+100L zeros and 2N poles in ℂ, counted with multiplicity.

*Proof.* f = Pe^G in D(0,16r). By the Poisson–Jensen formula in D(0,16r), G'(z) = Σ_{|a|<16r}ā/(256r²−āz) + (1/2π)∫2·16re^{iθ}(16re^{iθ}−z)^{−2}log|f(16re^{iθ})|dθ. By (0.1) of part A, log M_{32r} ≤ CL, so N ≤ CR² and the mean of |log|f|| on |z| = 16r is ≤ CR². So |G'| ≤ CR² on D(0,8r). Let T be the Taylor polynomial of G' of degree ⌊100L⌋. Then |G'−T| ≤ CR²2^{−100L} on D(0,4r), and Cauchy's estimate gives the rest. F̃ = (P''P − P'² + P²T')/P². ∎

∇Ũ = conj(S̃) − z, and D²Ũ = M(F̃) − Id off the zeros of P.

**Lemma B4 (energy).** Let ψ = max(−2, min(2, log|F̃|)). Then ∫_{D(0,2r)}|∇ψ|²dA ≤ C(N+L).

*Proof.* If F̃ is constant, this is trivial. Let c_i run over the zeros and poles of F̃; their number is ≤ 4N+100L. F̃'/F̃ = Σ±1/(z−c_i), so ∫_{D(0,3r)}|∇log|F̃||dA ≤ Σ∫_{D(0,3r)}|z−c_i|^{−1}dA ≤ 6πr(4N+100L). Let φ be a cutoff function, φ = 1 on D(0,2r), supp φ ⊂ D(0,3r), |∇φ| ≤ 2/r. As ∇ψ = ∇log|F̃| or 0 a.e. and Δlog|F̃| = 2πΣ±δ_{c_i}, ∫φ|∇ψ|² = ∫φ∇ψ·∇log|F̃| = −∫φψ dΔlog|F̃| − ∫ψ∇φ·∇log|F̃| ≤ 4π(4N+100L) + (4/r)·6πr(4N+100L). ∎

**The slow radius.** Let η_0 > 0 be a small absolute constant. For p ∈ D(0,r) with |log|F̃(p)|| ≤ 1 let ϱ(p) be the supremum of all ϱ ∈ (0,r/4] such that F̃ has no zero and no pole in D(p,ϱ) and ∫_{D(p,ϱ)}|∇ψ|² ≤ η_0. Then ϱ(p) > 0, and if ϱ(p) < r/4, then D̄(p,ϱ(p)) contains a zero or a pole of F̃, or ∫_{D(p,ϱ(p))}|∇ψ|² = η_0.

**Lemma B5.** |F̃(z)/F̃(p) − 1| ≤ 1/50 on D(p,ϱ(p)/4).

*Proof.* Let ϱ = ϱ(p). By polar coordinates there is t ∈ (ϱ/2,ϱ) with ∫_0^{2π}|∂_θψ(p+te^{iθ})|²dθ ≤ η_0/log 2. So the oscillation of ψ on |z−p| = t is ≤ η_1 := (πη_0/log 2)^{1/2}. The function u = log|F̃| is harmonic in D(p,ϱ), |u(p)| ≤ 1. If u ≥ 2 at a point of the circle, then ψ = 2 there, so ψ ≥ 2−η_1 and u ≥ 2−η_1 on the circle, and u(p) > 1, a contradiction; in the same way u > −2 on the circle. So u = ψ on the circle, and |u − u(p)| ≤ η_1 in D(p,t) by the maximum principle. Let h be the branch of log(F̃/F̃(p)) in D(p,ϱ/2) with h(p) = 0. By the Borel–Carathéodory inequality |h| ≤ 2η_1 on D(p,ϱ/4). Take η_0 small. ∎

## 5. Rough points

Let 𝒮_q be the set of s ∈ 𝒮∖𝒮_tiny with p = Γ_j(s) ∈ D(q,r). By Lemma B2 and (4.1), |log|F̃(p)|| ≤ 0.21 for these p. By Besicovitch's covering theorem there are s_i ∈ 𝒮_q, p_i = Γ_j(s_i), ϱ_i = ϱ(p_i), such that the discs D̄(p_i,ϱ_i/8) cover {Γ_j(s) : s ∈ 𝒮_q} and no point is in more than C_B of them. By Lemma B5 and Lemma 1 of part A (F and F̃ differ by R^{−60}; C(1+j) dyadic values of |∇U| on 𝒮),
 |𝒮_q| ≤ C(1+j)Σ_iϱ_i. (5.1)
Let **k = L^{1/2}/100**, so kr = L/100, and ϱ* = C_1(1+j)/k with an absolute constant C_1 to be chosen; ϱ* < r/4 for large R. We call i *rough* if ϱ_i ≤ ϱ*, and *smooth* otherwise.

**Lemma B6.** Σ_{i rough}ϱ_i ≤ C(1+j)(N+L)/k.

*Proof.* Let s = 2^{−m}. The discs D(p_i,ϱ_i/8) with ϱ_i ∈ (s/2,s] have multiplicity ≤ C_B, so the discs D̄(p_i,ϱ_i) with these i have multiplicity ≤ C. They lie in D(0,2r), and each contains a zero or a pole of F̃ or carries the energy η_0 of ψ. By Lemma B3 and Lemma B4 their number is ≤ C(N+L). Sum s·C(N+L) over the dyadic s ≤ 2ϱ*. ∎

## 6. Smooth points: many local maxima, and Fatou's theorem

Fix a smooth i and write p, ϱ for p_i, ϱ_i; so C_1(1+j)/k < ϱ ≤ r/4. Take orthonormal coordinates (x,y) with origin p in which D²Ũ(p) is diagonal and (0,1) is the eigenvector for −1−|F̃(p)|. By Lemma B2, (4.1) and Lemma B5, in D(p,ϱ/4)
 −2.3 ≤ ∂₂₂Ũ ≤ −1.75, |∂₁₂Ũ| ≤ 0.03, |∂₁₁Ũ| ≤ 0.3. (6.1)
Let X = Y = [−ϱ/16,ϱ/16]; X×Y ⊂ D(p,ϱ/8). Since |∇Ũ(p)| ≤ 2δ and δ is much smaller than ϱ, for x ∈ X the function ∂₂Ũ(x,·) is positive at y = −ϱ/16, negative at y = ϱ/16, and decreasing. Let g(x) be its zero. Then
 |g'| ≤ 0.02, |g(x)| ≤ 2δ + 0.02|x|, u_r(x) := Ũ(x,g(x)) = max_{y∈Y}Ũ(x,y), Ũ(x,y) ≤ u_r(x) − 0.87(y−g(x))². (6.2)

*The arc.* Let s ∈ 𝒮 with p = Γ_j(s), l_1 = ϱ/16, and Γ_p = Γ(s,l_1) the arc of (1.2). It lies in D̄(p,ϱ/16) ⊂ X×Y. Let I_p ⊂ X be its projection to the x-axis, an interval that contains 0. By (1.2) and (4.1), Ũ differs from Ũ(p) by at most δϱ on Γ_p, so
 u_r(x) ≥ Ũ(p) − δϱ for all x ∈ I_p. (6.3)

*I_p is long:* |I_p| ≥ c_1ϱ/(1+j). By (1.2) the parts of Γ_p with |∇U| > 8δ and with |∇U| < a/8 have length ≤ l_1/4 each. For δ' > 0, cover I_p by ≤ |I_p|A/δ'+1 intervals of length δ'/A, A = 1+|F(p)|; as in the proof of Lemma 1 of part A, U maps the points of X×Y with |∇U| ≤ δ' and x in one such interval into an interval of length ≤ 42δ'²/A. So the part of Γ_p with δ'/2 < |∇U| ≤ δ' has length ≤ (2/δ')(|I_p|A/δ'+1)·42δ'²/A ≤ 84(|I_p|+δ'). Summing over the C(1+j) dyadic values, l_1/2 ≤ C(1+j)(|I_p|+δ), and δ is much smaller than ϱ/(1+j).

*Fine abscissas.* Let M_1 = C_2(1+j). Call x ∈ I_p *fine* if there is a point z_x ∈ Γ_p with abscissa x and |∇U(z_x)| ≤ M_1δ. The set of x ∈ I_p that are not fine has measure ≤ length(Γ_p ∩ {|∇U| > M_1δ}) ≤ 2l_1/M_1 = ϱ/(8M_1). For fine x, by (6.1) u_r(x) ≤ Ũ(z_x) + (2M_1δ)²/3.5, so
 u_r(x) ≤ Ũ(p) + δϱ + 2M_1²δ² for fine x. (6.4)

*The perturbation.* For θ ∈ {0,π/2} let V_θ be the Taylor polynomial at q (= 0) of cos(ke^{−iθ}z) of an even degree m_θ ∈ [200L, 201L]. On D(0,2r), |cos(ke^{−iθ}z)| ≤ e^{2kr} = R^{1/50}, and (2ekr/m_θ)^{m_θ} ≤ R^{−200}, so V_θ and its first two derivatives differ from cos(ke^{−iθ}z) and its derivatives by at most R^{−100}. In particular |V_θ'| + |V_θ''| ≤ R^{1/40}. Let **ε = δ^{1/2}** and
 S_θ = S̃ + εV_θ' + β̄, U_θ = Ũ + εRe V_θ + Re(β̄z), |β| ≤ R^{−100},
with β chosen below. ∇U_θ = conj(S_θ) − z. S_θ is a rational function; its degree d is ≥ 2 and
 d ≤ N + 201L, (6.5)
since its finite poles are the ≤ N distinct zeros of P, simple poles, and at ∞ it has a pole of order m_θ−1 (which is larger than deg T).

*Local maxima.* Let α be the angle between the x-axis and the direction e^{iθ}, and suppose |cos α| ≥ 1/√2; for each i this holds for θ = 0 or for θ = π/2. Along the curve (x,g(x)) let x' = Re(e^{−iθ}z), y' = Im(e^{−iθ}z). By (6.2) 0.68 ≤ |dx'/dx| ≤ 1.02 there. And Re cos(ke^{−iθ}z) = cos(kx')cosh(ky'). A *trough* is a maximal interval of x ∈ I_p on which cos(kx') ≤ −½; the troughs that do not touch the ends of I_p have length ≥ 2/k, and between two consecutive troughs there is x_b with cos(kx') = 1. Let T_1, T_2 be two consecutive troughs that contain fine points x_a ∈ T_1, x_c ∈ T_2, x_a < x_b < x_c. By (6.2) for every y ∈ Y and x = x_a, x_c
 U_θ(x,y) ≤ u_r(x) + ε(cos(kx')cosh(ky'))|_{(x,g(x))} + (εR^{1/40})²/3.4 + R^{−50} ≤ Ũ(p) + δϱ + 2M_1²δ² − ε/2 + δR^{1/20} + R^{−50},
while U_θ(x_b,g(x_b)) ≥ Ũ(p) − δϱ + ε − R^{−50} by (6.3). Since ε = δ^{1/2} and δ ≤ R^{−2/5}, the second number is larger. On X×{±ϱ/16} the derivative ∂₂U_θ points into the rectangle. So the maximum of U_θ over [x_a,x_c]×Y is attained at an interior point, which is a local maximum of U_θ and lies in X×Y ⊂ D(p,ϱ/8).
 There are at least 0.68k|I_p|/(2π) − 3 troughs that do not touch the ends of I_p, and at most (ϱ/(8M_1))/(2/k) = kϱ/(16M_1) of them contain no fine point. If C_2 and then C_1 are large enough, then with |I_p| ≥ c_1ϱ/(1+j) and k|I_p| ≥ c_1C_1 we find, taking disjoint pairs of consecutive troughs, at least k|I_p|/50 ≥ c_2kϱ/(1+j) different local maxima of U_θ in D(p,ϱ/8). (6.6)

*Attracting fixed points.* All inequalities above are strict and uniform in |β| ≤ R^{−100}. By Sard's theorem we can choose β such that −β is a regular value of the map z ↦ ∇(Ũ + εRe V_θ)(z); then all critical points of U_θ are nondegenerate. Let z_* be a local maximum of U_θ. Then conj(S_θ(z_*)) = z_*, and D²U_θ(z_*), with the eigenvalues −1 ± |S_θ'(z_*)|, is negative definite; so |S_θ'(z_*)| < 1. Hence z_* is an attracting fixed point of σ = conj∘S_θ.

**Lemma B7 (Fatou; Khavinson–Neumann, Proposition 1).** Let S be a rational function of degree d ≥ 2. The map σ = conj∘S of the sphere has at most 2d−2 fixed points z_* ∈ ℂ with |S'(z_*)| < 1.

*Proof (for completeness).* Q = σ∘σ is a rational function of degree d² ≥ 2, and Q'(z_*) = |S'(z_*)|² < 1. By Fatou's theorem the immediate basin 𝒜(z_*) of the attracting fixed point z_* of Q contains a critical point c of Q (Milnor, *Dynamics in One Complex Variable*, Theorem 8.6). By the chain rule c or σ(c) is a critical point of S. As σ commutes with Q and fixes z_*, σ(𝒜(z_*)) is a connected subset of the basin that contains z_*, so σ(𝒜(z_*)) ⊂ 𝒜(z_*). So 𝒜(z_*) contains a critical point of S. Immediate basins of different attracting fixed points are disjoint, and S has at most 2d−2 critical points on the sphere. ∎

**Lemma B8.** Σ_{i smooth}ϱ_i ≤ C(1+j)(N+L)/k.

*Proof.* Choose θ such that |cos α| ≥ 1/√2 holds for a set of smooth i that carries at least half of Σ_{i smooth}ϱ_i. By (6.6), Lemma B7, (6.5) and since the discs D(p_i,ϱ_i/8) have multiplicity ≤ C_B, Σc_2kϱ_i/(1+j) ≤ C_B(2d−2) ≤ C(N+L) over this set. ∎

## 7. The packing inequality

**Proposition B9.** Let w = 32√L and V⁺ = {λ ∈ ℤ[i] : dist(λ,Γ_j) < w}. In the situation of Sections 1 and 2 (large R)
 Σ_{λ∈V⁺}(1 + n_λ) ≥ c√L·ℓ_j/(1+j)² ≥ c√L·R/(1+j)⁴. (7.1)

*Proof.* By (5.1), Lemma B6 and Lemma B8, |𝒮_q| ≤ C(1+j)²(N_q+L)/√L for every q. Let 𝔮 be a set of points q ∈ ℤ[i] such that the discs D(q,r), q ∈ 𝔮, cover D(0,R), each meets D(0,R), and the discs D(q,16r) have multiplicity ≤ C; let 𝔮_j be the set of those q ∈ 𝔮 for which D(q,r) meets Γ_j. Since |𝒮∖𝒮_tiny| ≥ (31/32)ℓ_j − ℓ_j/100 ≥ ℓ_j/2,
 ℓ_j/2 ≤ Σ_{q∈𝔮_j}|𝒮_q| ≤ C(1+j)²L^{−1/2}Σ_{q∈𝔮_j}(ν(D(q,16r)) + L).
If q ∈ 𝔮_j, then every λ ∈ ℤ[i] within distance 1 of D(q,16r) is at distance < w from Γ_j, and there are ≥ cL of them. So Σ_{q∈𝔮_j}(ν(D(q,16r))+L) ≤ CΣ_{λ∈V⁺}(1+n_λ). Use (1.1). ∎

(In words: area + number of zeros in the √L-neighbourhood of the curve ≥ c·length·√(log R), up to a power of 1+j ≤ C log log R that is harmless because the depth is 2^jK.)

## 8. The cost

**Proposition B10.** There are absolute constants C_0, c such that for R ≥ R_0, K̂ ≥ C_0L², S ≥ C_0L² the following holds, with w = 32√L. The event that 𝒢 occurs and that there is a compact connected set E ⊂ D̄(0,R)∩{U ≤ −K̂} with Σ_{λ∈V⁺(E)}(1+n_λ) ≥ S, V⁺(E) = {λ ∈ ℤ[i] : dist(λ,E) < w}, is contained in an event of probability ≤ exp(−cS·min(K̂,S)).

*Proof.* This is the proof of Proposition 4 of part A with V⁺ = V⁺(E) in place of V. V⁺ is connected in the graph with edges |λ−λ'| < 2, and V⁺ ⊂ Λ. With θ = 67, A = 16θ, V_c = {λ ∈ V⁺ : n_λ ≥ A}, m_0 = ⌈S/(4(1+A))⌉, either (a) |V⁺| ≥ m_0 or (b) Σ_{V_c}n_λ ≥ S/4.
 *(a)* If E ⊂ D(λ,3w) for some λ ∈ V⁺, then |V⁺| ≤ CL < m_0. So (5.1) of part A applies with x = λ, ϱ = w for every λ ∈ V⁺ (E meets D(λ,w), and 400w² = 409600L ≤ K̂) and gives |f_λ(0)| ≤ e^{−K̂/10}. The rest of case (a) is unchanged.
 *(b)* Define ϱ(x), x ∈ V_c, the discs D(x_i,3ϱ_i) and k_i as in part A; so Σk_i ≥ cS and (5.3) of part A holds. Let ϱ_i' = max(ϱ_i,w). *Type 1:* E ⊄ D(x_i,3ϱ_i') and 400ϱ_i'² ≤ K̂. As E meets D(x_i,w), (5.1) of part A with ϱ = ϱ_i' gives |f_{x_i}| ≤ e^{−K̂/10} on D(0,ϱ_i'/2) ⊃ D(0,ϱ_i/2), so |ζ_l^{(x_i)}| ≤ e^{−K̂/10} for l < k_i. *Type 2:* all other i. If 400ϱ_i'² > K̂, then ϱ_i' = ϱ_i and ϱ_i² > K̂/400. If E ⊂ D(x_i,3ϱ_i'), then S ≤ Σ_{V⁺}(1+n_λ) ≤ C(ϱ_i'² + ν(D(x_i,5ϱ_i'))) ≤ Cϱ_i'², because 3ϱ_i'+w+5 ≤ 5ϱ_i' and ν(D(x_i,t)) < θt² for t > ϱ_i; as S ≥ C_0L², this is impossible for ϱ_i' = w, so ϱ_i' = ϱ_i and ϱ_i² ≥ cS. Hence ϱ_i² ≥ c·min(K̂,S) for type 2, and the rest is as in part A. ∎

## 9. End of the proof of Theorem E

Let 2^j ≤ L⁶. The closure E of Γ_j is a compact connected subset of D̄(0,R)∩{U ≤ −K_j}, and by (7.1) Proposition B10 applies with K̂ = K_j and S = S_j := c√L·R/(1+j)⁴ ≥ K_j. The probability is at most exp(−cK_jS_j), and
 K_jS_j = c2^j(1+j)^{−4}·R^{1/2}L^{−1/4}·√L·R ≥ c'R^{3/2}L^{1/4}.
Altogether
 P{ℓ_0 > R} ≤ e^{−R²} + exp(−R^{3/2}L^{1/4}/32) + CR²e^{−R²} + CL·exp(−R^{3/2}L²) + exp(−R^{3/2+1/20}) + C log L·exp(−c'R^{3/2}L^{1/4}) ≤ exp(−cR^{3/2}(log R)^{1/4}). ∎

As in part A, every event on the right is an explicit event on the Gaussian coefficients; the statements about curves, coverings, rational functions and dynamics are deterministic and are used on the event 𝒢 only.

## 10. Which mechanism was wasteful, and remarks

1. *Lower mechanism (the paper).* A crest of length ~R along a spiral, turns ~√L apart, depth from 0 to −K. Cost of depth K on the area R√L: KR√L. Cost of time R²/K. Balance K = R^{1/2}L^{−1/4}: R^{3/2}L^{1/4}.
2. *Upper mechanism.* The same three quantities. Time: exact law. Depth: Proposition B10, sharp up to a constant. Packing: Proposition B9, sharp up to a constant, by the spiral. In part A the packing was estimated by area + zeros ≥ length/L², and in the first report by length/L⁴.
3. *Why √L.* Turns at distance b are separated by zeros with mean spacing a_0, a_0b ~ π (or by more zeros at the same price). They modulate U on the crest by exp(−πb/a_0) = exp(−b²), which must be ≤ R^{−c}. The proof of Proposition B9 makes this rigorous without any assumption on the arrangement of the zeros: a rational function of degree d cannot have more than 2d−2 attracting fixed points, and a crest that is critical up to R^{−c} can be turned into c√L local maxima per unit length by a perturbation that costs only C log R in the degree.
4. *No assumption that zeros are simple or regularly spaced is used;* for example one zero of multiplicity n has the critical circle of radius √n, of length 2π√n, and N+L ≥ c√n√L holds as it must.
5. The constants are not computed. The existence of lim −log P{ℓ_z > R}/(R^{3/2}(log R)^{1/4}) is not claimed.

## 11. Literature for part B

- D. Khavinson, G. Neumann, *On the number of zeros of certain rational harmonic functions*, Proc. Amer. Math. Soc. 134 (2006), 1077–1085, arXiv:math/0401188, Proposition 1 (#{z = conj(r(z)), |r'(z)| ≤ 1} ≤ 2n−2 for a rational function r of degree n > 1); D. Khavinson, G. Świątek, *On the number of zeros of certain harmonic polynomials*, Proc. Amer. Math. Soc. 131 (2003), 409–414: the use of Fatou's theorem to bound the number of attracting fixed points of z ↦ conj(r(z)).
- J. Milnor, *Dynamics in One Complex Variable*, 3rd ed., Theorem 8.6.
- P. Mattila, *Geometry of Sets and Measures in Euclidean Spaces*, Theorem 2.7 (Besicovitch's covering theorem).
- Lower bound: `paper/gradient-curve-tail`, Theorem D (quoted; I read its statement and the outline of its proof, I did not re-prove it).

## 12. Points to check first

1. *Section 6, perturbation.* ε = δ^{1/2} is large compared with the variation δϱ of U along the arc and with the second order terms δR^{1/20}, and small compared with the normal concavity (ε|V''| ≤ R^{−1/6}); here δ ≤ R^{−2/5} is essential, and it is the reason for the case distinction 2^j ≤ L⁶ in Section 1.
2. *Section 6, degree.* k = √L/100 and r = √L give kr = L/100, so |cos(ke^{−iθ}z)| ≤ R^{1/50} in the disc and a Taylor polynomial of degree ≤ 201L is enough. So the created maxima cost only O(L) in the degree, while a disc of radius √L has area πL. This is where √(log R) comes from.
3. *Section 6, projection of the arc.* |I_p| ≥ c_1ϱ/(1+j) uses both maximal function bounds in (1.2) (for |∇U| and for 1/|∇U|).
4. *Sections 4 and 5.* The number of rough discs of each dyadic size is ≤ C(N+L) without a logarithm, because ψ is truncated and F̃ is rational, so that its Dirichlet integral is bounded by the number of zeros and poles.
5. *Section 8.* The cost is K̂·(area + zeros) without a logarithm, because the Taylor coefficients of index l < ϱ²/16 at the centre of a disc of radius ϱ are controlled by the maximum of f on a disc of radius ϱ/2, not of radius ½.
