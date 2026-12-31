Curated by Paata Ivanisvili. Level 2 request answered (S1, S2 received 31 December 2026, 03:11 AM Pacific): S1 is proved and Theorem 2(b) holds for 2 < p <= 4 with ONE logarithm (section 8). No statement of the task is open.

# Blind reconstruction, N213 T8: heat smoothing on product spaces (Theorems 1, 2, 3)

| statement | verdict | level | where |
|---|---|---|---|
| Theorem 1(a) (cube => all products, same c_0) | PROVED | 1 | section 6 |
| Theorem 1(b) (Poisson space) | PROVED | 1 | sections 6, 7 |
| Theorem 2(a) (rate after the time t_p) | PROVED | 1 | section 1 |
| Theorem 2(b), p > 4 (power k >= 2) | PROVED | 1 | section 5 (Theorem A: power 2 of the logarithm for every p > 2) |
| Theorem 2(b), 2 < p <= 4 (ONE logarithm), with the energy form d/log(ed) | PROVED | 2 (S1, S2 were given as statements; without them I had the power 2) | section 8 |
| Theorem 2(c), p > 4 | PROVED | 1 | sections 5, 7 |
| Theorem 2(c), 2 < p <= 4 | PROVED | 2 | sections 7, 8 |
| Theorem 3 (every p > 2; proved on every product space, not only on the cube) | PROVED | 1 | section 5 |
| S1 (two times, fair cube) | PROVED | proof mine, statement from level 2 | 8.1 to 8.4 |
| S2 (from fair bits to {0,1}^m) | PROVED | proof mine, statement from level 2 | 8.5 |
| S1 for 2^k < p <= 2^{k+1} (squares iterated k times) and 2(b) with the power k from it | PROVED | my answer to the additional question of level 2 | 8.2, 8.4, 8.6 |

Input: only blind_inputs/N213_T8_level1.md (md5 e82f3e0e28ce82821a2b5ef070263be8), from 03:12 AM also blind_inputs/N213_T8_level2.md (md5 d71f6a97ae6fe2706857582c31904f61), and the two rule files. Task received 31 December 2026, 01:03 AM Pacific; skeleton saved 01:21; level 2 requested 02:52; finished 03:34 AM.
Known from earlier tasks: my own blind reports on N213 (W, W2: Gauss space; STAR: coordinate averages E_A, exponential decay by a holomorphic contraction and the Schwarz lemma; LARGEP: large p on the cube; negative N1 to N7: general reversible chains). No other report on N213 was read.

## 1. Theorem 2(a)

Let f ∈ T_d, f = Σ_{k≥d}f_k with f_k the Efron–Stein component of order k (k ≤ n), and for ω ∈ ℂ let T_ωf = Σ_kω^kf_k, a polynomial in ω with coefficients in L^p. So P_zf = T_ωf with ω = e^{−z}. N has integer spectrum, therefore P_{z+2πi} = P_z. By the sector theorem P_z is a contraction of L^p (complex functions) for |Im z| ≤ (Re z)·2(p−1)^{1/2}/(p−2). For Re z = t_p the right side is π. So ‖P_zf‖_p ≤ ‖f‖_p on the whole line Re z = t_p, that is ‖T_ωf‖_p ≤ ‖f‖_p for |ω| = e^{−t_p}. ω^{−d}T_ωf is a polynomial in ω; the maximum principle (apply it to E(ω^{−d}T_ωf)g, ‖g‖_{p′} ≤ 1) gives for |ω| = e^{−t} ≤ e^{−t_p}
‖P_tf‖_p ≤ e^{−dt}e^{dt_p}‖f‖_p. **Theorem 2(a) is proved.** ∎

## 2. Plan for 2(b) and 3 (carried out in sections 3, 4, 5)

Step 1 (one coordinate, any probability space, Hilbert space valued φ, m = ∫φ, g = ‖φ‖², A = ∫g, θ ∈ ℂ, α = Re θ > 0): for a = C|θ|²/α ≤ 1/2 and real s,
∫s²‖φ−θ(φ−m)‖²/((1−a)g+aA) ≤ ∫s² + C_1a(∫s²−(∫s)²).
Step 2 (tensorisation, log x ≤ x−1): E_Q log|P_zf|² ≤ E_Q log(P_σ|f|²) + C_1a·E√Q N√Q for every probability density Q, θ = 1−e^{−z}, e^{−σ} = 1−a.
Step 3: Q = |P_sf|^p/E|P_sf|^p at a time s ∈ [t/2,t] of small energy; V(z) = E_Q log|P_zf/P_sf| is subharmonic, V(s) = 0; harmonic measure in the sector |arg z| < π/2−1/(1+log(1/t)).
Expected result: ‖P_tf‖_p ≤ exp(−c_p d t/(1+log(1/t))²)‖f‖_p for EVERY p > 2 on EVERY product space. This contains Theorem 3 and Theorem 2(b) for p > 4 (k ≥ 2). For 2 < p ≤ 4 (one logarithm) a further idea is needed (section 8, level 2).

## 3. A lemma on one coordinate (any probability space)

**Lemma 1.** (X,ν) a probability space, H a complex Hilbert space, φ ∈ L²(X;H), m = ∫φ, φ_0 = φ−m, g = ‖φ‖², A = ∫g > 0. Let θ ∈ ℂ, Re θ > 0, a := 8|θ|²/Re θ ≤ 1/2, G = (1−a)g+aA. Then for all real s ∈ L²(ν)
∫s²‖φ−θφ_0‖²/G dν ≤ ∫s² + 135a(∫s²−(∫s)²).
*Proof.* Let 1−η = θ/a, e = |1−η|. Then e = Re θ/(8|θ|) ≤ 1/8 and Re(1−η) = (Re θ)²/(8|θ|²) = 8e², so |η|² = 1−15e². Let Kφ = φ−(1−η)φ_0 = m+ηφ_0, k = ‖Kφ‖², κ = k−A. Then ∫k = ‖m‖²+|η|²∫‖φ_0‖², so ∫κ = −15e²∫‖φ_0‖². As φ−θφ_0 = (1−a)φ+aKφ, convexity gives ‖φ−θφ_0‖² ≤ (1−a)g+ak = G+aκ. So it is enough to show ∫s²w ≤ 135(∫s²−(∫s)²) for w = κ/G. Let w̃ = max(w,−2) ≥ w. *Claim:*
(3.1) w̃ ≤ κ/A − w̃²/128 + 10e²‖φ_0‖²/A, and |w̃| ≤ 7.
We use ‖Kφ‖ ≤ (1+e)√g+e√A (as ‖m‖ ≤ √A) and κ ≥ −A.
(i) *Points with g ≤ A/16.* √k ≤ (1.125/4+0.125)√A, so k ≤ 0.17A, κ ≤ −0.83A. G ≤ (1/16+1/2)A, so w ≤ 1.77κ/A ≤ κ/A−0.6, and κ/A−0.6 ≥ −2. So −2 ≤ w̃ ≤ κ/A−0.6 and w̃²/128 ≤ 4/128 < 0.6.
(ii) *Points with g > A/16.* Here g/G ≤ 2, A/G ≤ 32. As G−A = (1−a)(g−A) = (1−a)(κ+g−k),
w = κ/A−κ(G−A)/(AG) = κ/A−(1−a)[κ²+κ(g−k)]/(AG) ≤ κ/A−κ²/(4AG)+(g−k)²/(2AG).
|g−k| ≤ e‖φ_0‖(‖φ‖+‖Kφ‖) and (‖φ‖+‖Kφ‖)² ≤ 2(2+e)²g+2e²A ≤ 20G. κ²/(AG) = w²G/A ≥ w²/32. So w ≤ κ/A−w²/128+10e²‖φ_0‖²/A. This is (3.1) if w ≥ −2. If w < −2, then w̃ = −2 < −1−4/128 ≤ κ/A−w̃²/128. Also w ≤ k/G ≤ (2(1+e)²g+2e²A)/G ≤ 7. The claim is proved.
Integrate (3.1): ∫w̃ ≤ (−15+10)e²∫‖φ_0‖²/A−(1/128)∫w̃² ≤ −(1/128)∫w̃². Let σ = ∫s, s_0 = s−σ. Then
∫s²w ≤ ∫s²w̃ = σ²∫w̃+2σ∫s_0w̃+∫s_0²w̃ ≤ σ²∫w̃+(σ²/128)∫w̃²+128∫s_0²+7∫s_0² ≤ 135∫s_0², and ∫s_0² = ∫s²−(∫s)². ∎

## 4. Tensorisation, and two standard inequalities for complex functions

Notation: a_p = |a|^{p−2}a, R(a) = |a|^{p/2−1}a for a ∈ ℂ; T_ωf = Σ_Sω^{|S|}f_S, f_S the Efron–Stein components, so P_z = T_ω with ω = e^{−z}.

**Lemma 2.** Let f ∈ L²(Ω), f ≠ 0, Q a probability density on Ω, Re θ > 0, a = 8|θ|²/Re θ ≤ 1/2, e^{−σ} = 1−a. Then
E Q log(|T_{1−θ}f|²/P_σ|f|²) ≤ 135a·E√Q N√Q.
*Proof.* Let R_i = I−θ(I−E_i), 𝒜_i = (1−a)I+aE_i. Then T_{1−θ} = R_1⋯R_n, P_σ = 𝒜_1⋯𝒜_n. Put Ψ_j = 𝒜_1⋯𝒜_j|R_{j+1}⋯R_nf|², so Ψ_0 = |T_{1−θ}f|², Ψ_n = P_σ|f|². Fix j and all coordinates except x_j. Let H = L² of the measure ⊗_{i<j}((1−a)δ_{x_i}+aν_i), and let φ(x_j) ∈ H be the function R_{j+1}⋯R_nf of the first j−1 variables. Then Ψ_j = (1−a)‖φ‖²+a∫‖φ‖²dν_j and Ψ_{j−1} = ‖φ−θ(φ−∫φ)‖². By log x ≤ x−1 and Lemma 1 with s = √Q,
∫Q log(Ψ_{j−1}/Ψ_j)dν_j ≤ ∫Q(Ψ_{j−1}/Ψ_j−1)dν_j ≤ 135a(∫Q dν_j−(∫√Q dν_j)²).
Integrate over the other coordinates and add over j; Σ_jE√Q(I−E_j)√Q = E√QN√Q. (If Ψ_j = 0 at a point, then φ = 0 and Ψ_{j−1} = 0, …, Ψ_0 = 0 there. So if Ψ_0 > 0 Q-almost everywhere, all quotients are defined; otherwise the left side is −∞. All quotients are ≤ 1+7a.) ∎

**(4.1)** For a, b ∈ ℂ: (4(p−1)/p²)|R(a)−R(b)|² ≤ Re (a−b)‾(a_p−b_p) ≤ 2|R(a)−R(b)|², where ‾ is the conjugate of the second factor.
*Proof.* For real a, b: left, a > b: (R(a)−R(b))² = (∫_b^a(p/2)|t|^{p/2−1}dt)² ≤ (a−b)∫_b^a(p²/4)|t|^{p−2}dt. Right, a, b ≥ 0: a^p+b^p−ab^{p−1}−ba^{p−1} ≤ a^p+b^p−2(ab)^{p/2}; a ≥ 0 ≥ b = −β: (a+β)(a^{p−1}+β^{p−1}) ≤ 2(a^p+β^p) ≤ 2(a^{p/2}+β^{p/2})². For complex a, b let κ = Re ab̄/|ab|. Then the middle is |a|^p+|b|^p−κ(|a||b|^{p−1}+|b||a|^{p−1}) and |R(a)−R(b)|² = |a|^p+|b|^p−2κ|ab|^{p/2}. All is affine in κ ∈ [−1,1], and κ = ±1 is the real case. ∎
**(4.2)** E|f|^{p/2}N|f|^{p/2} ≤ E R̄NR ≤ (p²/(4(p−1)))Re E f̄_pNf, R = R(f). (By (4.1) and E ūNv = ½Σ_iE∫(u−u′)‾(v−v′), u′ = value with a new i-th coordinate.)
**(4.3)** For t > 0: Re E f̄_p(I−P_t)f ≤ 2E R̄(I−P_t)R ≤ 2tE R̄NR ≤ (p²/(2(p−1)))·t·Re E f̄_pNf. (I−P_t has a symmetric positive kernel too; 1−e^{−tk} ≤ tk.)

## 5. Theorem A (every p > 2, every product space): the rate with two logarithms

**Theorem A.** For p > 2 there is c_p > 0, depending on p only, with ‖P_tf‖_p ≤ exp(−c_pdt/(1+log(1/t))²)‖f‖_p for f ∈ T_d, d ≥ 1, 0 < t ≤ 1.
*Proof.* Let f ≠ 0. For t ≥ 1/66 use ‖P_tf‖_p ≤ ‖P_{1/66}f‖_p; so let t ≤ 1/66. T_ω is invertible for ω ≠ 0, so P_sf ≠ 0. Let ‖P_tf‖_p = e^{−ρ}‖f‖_p, ρ ≥ 0.
*Step 1.* −(d/ds)log‖P_sf‖_p = Re E(P_sf)‾_pNP_sf/E|P_sf|^p ≥ 0 has integral ≤ ρ over [t/2,t], so for some s ∈ [t/2,t] it is ≤ 2ρ/t. Fix s, Q = |P_sf|^p/E|P_sf|^p. By (4.2) E√QN√Q ≤ (p²/(2(p−1)))ρ/t.
*Step 2.* V(z) = E Q log(|P_zf|/|P_sf|), V(s) = 0. For z in a compact set |P_zf| ≤ g ∈ L^p and log^+(g/|P_sf|) ≤ (g/|P_sf|)^p/p is Q-integrable; so by Fatou and Fubini V is subharmonic on ℂ. By Jensen V(z) ≤ log(‖P_zf‖_p/‖P_sf‖_p). Let φ_p = arctan(2(p−1)^{1/2}/(p−2)). By the sector theorem and section 1
(5.1) V(z) ≤ ρ for |arg z| ≤ φ_p, and V(z) ≤ ρ−d(Re z−t_p) for Re z ≥ t_p.
Let θ = 1−e^{−z}, a = 8|θ|²/Re θ ≤ 1/2. Lemma 2 and log E Q(P_σ|f|²)/|P_sf|² ≤ log(‖P_sf‖_p^{p−2}‖P_σ|f|²‖_{p/2}/‖P_sf‖_p^p) ≤ 2ρ give V(z) ≤ ρ+C_paρ/t, C_p = 135p²/(4(p−1)). For 0 < Re z ≤ 1 we have |θ| ≤ |z|, Re θ ≥ 1−e^{−Re z} ≥ Re z/2. So with ξ = 1/z, Re ξ = Re z/|z|²,
(5.2) V(z) ≤ ρ(1+16C_p/(t Re ξ)) for Re ξ ≥ 32.
*Step 3 (a fixed set where V is very negative).* Let M = (t_p+1)/cos(φ_p/2). In {|arg z| < φ_p, |z| < M} V ≤ ρ, and V ≤ ρ−d on the arc |z| = M, |arg z| ≤ φ_p/2. So V ≤ ρ−c_3d for 1/34 ≤ |z| ≤ 1/33, |arg z| ≤ φ_p/2, with c_3 = c_3(p) > 0 = the minimum of the harmonic measure of the arc on this compact set.
*Step 4 (comparison).* Write ξ = 33+ζ. Let λ = 1/log(2/t) (≤ 0.21), 𝒮 = {|arg ζ| < π/2−λ}, w_0(ζ) = Re(log(ζ+e)/(ζ+e)). For ζ+e = re^{iϕ}, Re ζ ≥ 0: w_0 = (cos ϕ log r+ϕ sin ϕ)/r ≥ (cos ϕ+ϕ sin ϕ)/r ≥ 1/r. In 𝒮 Re ξ ≥ 33+|ζ|sin λ ≥ |ζ+e| sin λ, so by (5.2)
U := V−ρ−(16C_pρ/(t sin λ))w_0(ζ) ≤ 0 on the closure of 𝒮, U is subharmonic and bounded above, and U ≤ −c_3d for ζ = e^{iϕ}, |ϕ| ≤ τ := min(1,φ_p) (then |arg ξ| ≤ τ/33, 33 ≤ |ξ| ≤ 34).
Y = ζ^{−γ}, γ = π/(π−2λ) ∈ [1,2], maps 𝒮∩{|ζ| > 1} onto the half disc Re Y > 0, |Y| < 1. By the maximum principle (Y = 0 is one exceptional boundary point) U ≤ −c_3d·u(Y), u = the harmonic measure of {e^{iϕ}: |ϕ| ≤ τ} in the half disc. By odd reflection, for 0 < δ ≤ ½
u(δ) = (1/2π)∫_{−τ}^{τ}4δcos ϕ(1−δ²)/((1+δ²)²−4δ²cos²ϕ)dϕ ≥ τδ/4.
*Step 5.* z = s is ζ = R = 1/s−33, 1/(2s) ≤ R ≤ R+e ≤ 1/s ≤ 2/t. So w_0(R) ≤ 2s log(1/s) ≤ 2t log(2/t), 1/sin λ ≤ (π/2)log(2/t), and R^{−γ} ≥ (t/2)(t/2)^{γ−1} ≥ t/(2e), because γ−1 = 2λ/(π−2λ) ≤ λ. Hence
0 = V(s) ≤ ρ+16πC_pρ log²(2/t)−c_3dτt/(8e), so ρ ≥ c_pdt/(1+log(1/t))². ∎

**Consequences.** (i) **Theorem 2(b) for p > 4** (k ≥ 2). (ii) By (4.3) with t = 1/d and Re E f̄_pP_tf ≤ ‖f‖_p^{p−1}‖P_tf‖_p: Re E f̄_pNf ≥ (2(p−1)/p²)d(1−exp(−c_p/(1+log d)²))E|f|^p ≥ c′_pd(1+log d)^{−2}E|f|^p, for every p > 2 on **every** product space. **This contains Theorem 3.** ∎

## 6. Theorem 1(a): from the cube to every product space, with the same constant c_0

*Idea.* Replace each factor Ω_i by 2^m independent sample points, indexed by a cube with m bits. A random function on {−1,1}^m lives on Walsh functions of degree about m/2; the noise 2t/m on the bits keeps the sample point with probability about e^{−t} and otherwise averages over many independent points. (dm/2)·(2t/m) = dt.

*Setting.* Let f = Σ_{|S|≥d}f_S ∈ T_d∩L^p(Ω), t > 0, 0 < δ < 1/2. For m ≥ 1 let x_i^j (i ≤ n, j ∈ {−1,1}^m) be independent points, x_i^j with law ν_i; X = all these points; ε = (ε^1,…,ε^n) ∈ {−1,1}^{nm}, uniform and independent of X. For h ∈ L^p(Ω) let ĥ(X,ε) = h(x_1^{ε^1},…,x_n^{ε^n}). For fixed ε the points x_i^{ε^i} are independent with laws ν_i, so ‖ĥ‖_{L^p(X,ε)} = ‖h‖_p.
For a kernel K on {−1,1}^m let K^{(i)}u(X,ε) = Σ_jK(ε^i,j)u(X, ε with ε^i replaced by j), and κ(K) = max_εΣ_jK(ε,j)².

**(6.1)** Let i ∈ S and u = K_1^{(i_1)}⋯K_r^{(i_r)}f̂_S with i, i_1,…,i_r different. Then ‖K^{(i)}u‖_p ≤ C_pκ(K)^{1/2}‖u‖_p in L^p(X,ε).
*Proof.* Fix ε and all points except x_i^j, j ∈ {−1,1}^m. The numbers Y_j = u(X, ε^i→j) are y(x_i^j) with one function y, ∫y dν_i = 0; so they are independent, equally distributed, with mean 0. The inequality of Marcinkiewicz and Zygmund and Hölder with the weights |K(ε^i,j)|² give E|Σ_jK(ε^i,j)Y_j|^p ≤ C_p^pE(Σ_j|K(ε^i,j)|²|Y_j|²)^{p/2} ≤ C_p^pκ(K)^{p/2}E|Y_1|^p. Integrate. ∎

*High degrees.* Let L be the kernel of the projection onto the Walsh functions of degree < (½−δ)m on {−1,1}^m. Then κ(L) = 2^{−m}#{B ⊂ [m]: |B| < (½−δ)m} → 0 for m → ∞. Let g̃ = Σ_SΠ_{i∈S}(I−L^{(i)})f̂_S. Expand the products and use (6.1) repeatedly: ‖g̃−f̂‖_p ≤ Σ_SΣ_{∅≠B⊂S}(C_pκ(L)^{1/2})^{|B|}‖f_S‖_p → 0. For fixed X, in Π_{i∈S}(I−L^{(i)})f̂_S only products of Walsh functions occur which have degree ≥ (½−δ)m in every block i ∈ S. So g̃(X,·) ∈ T_{d_m} on the cube {−1,1}^{nm}, d_m = ⌈d(½−δ)m⌉.
*The semigroup.* Let P^□_τ be the semigroup of this cube, τ = 2t/m. In one block its kernel is p_τ(ε,j) = Π_l(1±e^{−τ})/2. The diagonal is q_m = ((1+e^{−2t/m})/2)^m → e^{−t}. Outside of the diagonal p_τ(ε,j) ≤ (1−e^{−τ})/2 ≤ t/m, so the rest O of the kernel has κ(O) ≤ t/m. By (6.1) ‖P^□_τf̂_S−q_m^{|S|}f̂_S‖_p → 0, hence ‖P^□_τf̂−(P_tf)^‖_p → 0, (P_tf)^ = ĥ for h = P_tf.
*End.* Use the definition of c_0 for each fixed X and integrate the p-th powers over X:
‖P_tf‖_p = ‖(P_tf)^‖_p ≤ ‖P^□_τg̃‖_p+‖f̂−g̃‖_p+o(1) ≤ e^{−c_0d_mτ}‖g̃‖_p+o(1) → e^{−c_0d(1−2δ)t}‖f‖_p (m → ∞).
Let δ → 0. **Theorem 1(a) is proved.** ∎
(The same proof transfers every bound ‖P_tf‖_p ≤ F(dt)‖f‖_p with continuous F from the cube to all product spaces. Note that τ → 0 here: only small times on the cube are used.)

## 7. Poisson space: Theorem 1(b) and Theorem 2(c)

Let η be a Poisson process with σ-finite intensity measure μ on 𝕏, J_q the projection onto the q-th chaos, T_ω = Σω^qJ_q, P_t = T_{e^{−t}} (a symmetric Markov semigroup, by Mehler's formula).
**Proposition 7.1.** Let p > 2, d ≥ 1, t > 0. If ‖P_tf‖_p ≤ A‖f‖_p for all f ∈ T_d on all finite products of probability spaces, then the same holds for all F ∈ T_d∩L^p on Poisson space.
*Proof.* *Exponentials.* For bounded h with support of finite measure let 𝓔(h) = e^{−∫h dμ}Π_{x∈η}(1+h(x)) = Σ_qI_q(h^{⊗q})/q!. Then T_ω𝓔(h) = 𝓔(ωh), and all moments are finite. The span D_0 of the 𝓔(e^{−v}−1) = const·e^{−η(v)}, v ≥ 0 bounded with support of finite measure, is an algebra of bounded functions which generates the σ-field, so it is dense in L^p.
*Reduction.* As in section 1, T_ω is a contraction of L^p for |ω| = e^{−t_p}; Cauchy's formula gives ‖J_q‖_{p→p} ≤ e^{qt_p}. If F ∈ T_d∩L^p and D_0 ∋ F_j → F, then F_j−Σ_{q<d}J_qF_j → F in L^p. So we may assume F = F_0−Σ_{q<d}J_qF_0, F_0 = Σ_ja_j𝓔(h_j) ∈ D_0 (finite sum). Let all h_j vanish outside B, μ(B) < ∞.
*Product spaces.* Let η_1,…,η_K be independent Poisson processes with intensity μ|_B/K. On this product space with K factors let T_ω^{(K)}, P_t^{(K)}, Π_q^{(K)} (projection onto the order q) be the objects of the setting. Σ_iη_i has the law of η|_B.
*Claim:* for h = h_j, T_ω^{(K)}[𝓔(h)(Ση_i)]−𝓔(ωh)(Ση_i) → 0 in L^p, uniformly for |ω| ≤ 1, when K → ∞. Let c = ∫h dμ, 𝓔_i(h) = e^{−c/K}Π_{x∈η_i}(1+h(x)), ξ_i = 𝓔_i(h)−1, so Eξ_i = 0. The two functions are ΠA_i and ΠB_i, A_i = 1+ωξ_i, B_i = 𝓔_i(ωh). If η_i = ∅, A_i−B_i = O(K^{−2}); if η_i has one point (probability O(1/K)), A_i−B_i = O(1/K); two or more points have probability O(K^{−2}), and there |A_i|+|B_i| ≤ C^{1+|η_i|}. So E|A_i−B_i| = O(K^{−2}). Since E ξ_i = 0, E B_i = 1 and E|ξ_i|^r, E|B_i−1|^r = O(1/K) for r ≥ 2, E|A_i|^r and E|B_i|^r are ≤ 1+C_r/K, so all partial products are bounded in L^{2p} and in L¹. The telescoping sum ΠA_i−ΠB_i = Σ_iA_1⋯A_{i−1}(A_i−B_i)B_{i+1}⋯B_K and independence give ‖ΠA_i−ΠB_i‖_1 = O(1/K). Interpolation between L¹ and L^{2p} gives the claim.
By Cauchy's formula on |ω| = 1 also Π_q^{(K)}[𝓔(h)(Ση_i)]−(J_q𝓔(h))(Ση_i) → 0 in L^p.
*End.* F^{(K)} := F_0(Ση_i)−Σ_{q<d}Π_q^{(K)}[F_0(Ση_i)] is in T_d of the product space, F^{(K)}−F(Ση_i) → 0 and P_t^{(K)}F^{(K)}−(P_tF)(Ση_i) → 0 in L^p. So ‖P_tF‖_p = lim‖P_t^{(K)}F^{(K)}‖_p ≤ A lim‖F^{(K)}‖_p = A‖F‖_p. ∎

**Theorem 1(b)** follows from 1(a) with A = e^{−c_0dt}. **Theorem 2(c)** follows from 2(a), 2(b) in the same way (what is proved for product spaces is proved for Poisson space; for 2 < p ≤ 4 see the end of section 8). The inequality for Re E|F|^{p−2}F̄NF (F, NF ∈ L^p) follows from the semigroup bound with t = 1/d as in section 5, because (4.1)–(4.3) hold for every symmetric Markov semigroup (pass from (I−P_s)/s to N for s → 0).

## 8. Level 2: proof of S1, its version for every k, and Theorem 2(b) with the power k (ONE logarithm for 2 < p <= 4)

Given (level 2 file, md5 d71f6a97ae6fe2706857582c31904f61, opened 03:12 AM Pacific): the statements S1 and S2, no proofs. All proofs below are my own.

### 8.1 Notation on the fair cube {−1,1}^n
D_ig = g−E_ig = (g−g∘(flip of x_i))/2, N = ΣD_i, D_i² = D_i; the D_i commute with each other and with P_t. |D_ig|² does not depend on x_i. One coordinate at a time one checks for all functions h, k
(8.1) h̄Nk+kNh̄ = N(h̄k)+2Σ_iD_ih̄·D_ik.

**Lemma 3 (the noise kernel at one point).** Let τ > 0, x a point of the cube, μ_x the probability measure with ∫g dμ_x = P_τg(x), c_τ = 1/(e^{2τ}−1) ≤ 1/(2τ), and 𝒩_x = (1−e^{−2τ})^{−1}Σ_i(I−E_i^x), E_i^x = mean over y_i with respect to μ_x. Then
(8.2) ⟨𝒩_xh,k⟩ = P_τ(Σ_iD_ih·D_ik̄)(x), ‖𝒩_xh‖² = P_τ(Σ_{i,j}|D_iD_jh|²+c_τΣ_i|D_ih|²)(x) in L²(μ_x).
*Proof.* μ_x is a product measure, y_i has the probabilities p_± = (1±e^{−τ}x_i)/2. For functions of one bit ∫(g−E^xg)(k−E^xk)‾dμ_x = p_+p_−(g(+)−g(−))(k(+)−k(−))‾ = (1−e^{−2τ})D_ig·D_ik̄. Q_i = I−E_i^x are commuting orthogonal projections, and Q_i commutes with D_j for j ≠ i. So ⟨ΣQ_ih,k⟩ = Σ⟨Q_ih,Q_ik⟩ = (1−e^{−2τ})P_τΣD_ihD_ik̄, and ‖ΣQ_ih‖² = Σ_{i≠j}‖Q_iQ_jh‖²+Σ‖Q_ih‖² = (1−e^{−2τ})²P_τΣ_{i≠j}|D_iD_jh|²+(1−e^{−2τ})P_τΣ|D_ih|². Divide by (1−e^{−2τ})² and use D_iD_i = D_i, 1/(1−e^{−2τ})−1 = c_τ. ∎

### 8.2 Triples
Call (R,S,T) an (a,ε)-triple (a ≥ 0 a number, ε = ε(s) ≥ 0) if R > 0, S ≥ 0, T are real functions on the cube, smooth in s > 0, with
(8.3) R′ = −aNR−2S, S′ = −aNS−2T, T ≥ S²/R−εS (′ = d/ds).
**Lemma 4.** (i) Let f ≠ 0 be complex, h = P_sf, b > 0. Then R = P_{bs}|h|², S = P_{bs}Σ_i|D_ih|², T = P_{bs}Σ_{i,j}|D_iD_jh|² is a (1+b, 1/(2bs))-triple.
(ii) If (R,S,T) is an (a,ε)-triple and b > 0, then R̃ = P_{bs}(R²), S̃ = P_{bs}(aΣ_i(D_iR)²+2RS), T̃ = P_{bs}(a²Σ_{i,j}(D_iD_jR)²+4aΣ_iD_iR·D_iS+2S²+2RT) is an (a+b, max(ε, a/(2bs)))-triple.
*Proof.* (i) P_s is injective and P_{bs} has a positive kernel, so R > 0. By (8.1) with k = h: (|h|²)′ = −N|h|²−2Σ|D_ih|², so R′ = −(1+b)NR−2S. The same formula for D_ih = P_s(D_if) and summation give S′ = −(1+b)NS−2T. By (8.2) with τ = bs and Cauchy–Schwarz, at every point x: S² = ⟨𝒩_xh,h⟩² ≤ ‖h‖²‖𝒩_xh‖² = R(T+c_τS). So T ≥ S²/R−S/(2bs).
(ii) By (8.1) (R²)′ = −2aR·NR−4RS = −aN(R²)−2[aΣ(D_iR)²+2RS]. This gives R̃′. Again by (8.1) ((D_iR)²)′ = 2D_iR(−aND_iR−2D_iS) = −aN(D_iR)²−2aΣ_j(D_jD_iR)²−4D_iR·D_iS, and (2RS)′ = −2a(S·NR+R·NS)−4S²−4RT = −aN(2RS)−4aΣD_iR·D_iS−4S²−4RT. Together (aΣ(D_iR)²+2RS)′ = −aN(aΣ(D_iR)²+2RS)−2[a²Σ(D_iD_jR)²+4aΣD_iRD_iS+2S²+2RT], which gives S̃′. For the last condition fix x, τ = bs, and put g = a𝒩_xR+2S ∈ L²(μ_x). By (8.2) ⟨g,R⟩ = S̃(x), so S̃² ≤ R̃‖g‖², and
‖g‖² = P_{bs}(a²Σ(D_iD_jR)²+a²c_τΣ(D_iR)²+4aΣD_iRD_iS+4S²). As 2RT ≥ 2S²−2εRS, T̃ ≥ ‖g‖²−P_{bs}(ac_τ·aΣ(D_iR)²+ε·2RS) ≥ S̃²/R̃−max(a/(2bs), ε)S̃. ∎

### 8.3 An inequality for four points
**Lemma 5.** Let 0 < α ≤ 1 and R > 0 on the cube. Then αE R^{α−1}(NR)²+(1−α)E NR·N(R^α)−E R^{1−α}(N(R^α))² ≥ 0.
*Proof.* Insert N = ΣD_i. The left side is Σ_{i,j}K_ij, K_ij = E[αR^{α−1}D_iR·D_jR+½(1−α)(D_iR·D_jR^α+D_jR·D_iR^α)−R^{1−α}D_iR^α·D_jR^α]. We show K_ij ≥ 0. Let i ≠ j and fix the other coordinates; let a, b, c, d be the values of R at (+,+), (+,−), (−,+), (−,−). For a point with value r and the two neighbours n_1, n_2 (flip x_i, flip x_j) the bracket is ¼ of
½(1+α)[r(n_1^α+n_2^α)−r^α(n_1+n_2)]+αr^{α−1}n_1n_2+½(1−α)(n_1n_2^α+n_2n_1^α)−r^{1−α}(n_1n_2)^α.
In the sum over the four points the first term cancels (it is antisymmetric on every edge). With P = bc, Q = ad, U = a^{1−α}+d^{1−α}, V = b^{1−α}+c^{1−α} the rest is
U[αPQ^{α−1}+(1−α)Q^α−P^α]+V[αQP^{α−1}+(1−α)P^α−Q^α] ≥ 0,
because P^α = (PQ^{α−1})^α(Q^α)^{1−α} ≤ αPQ^{α−1}+(1−α)Q^α, and the same with P, Q exchanged. For i = j take n_1 = n_2 = n: this is the case a = d, b = c of the same sum, up to a positive factor. ∎
(Here q ≤ 2 enters, that is p ≤ 4 for k = 1: for α = q−1 > 1 both brackets have the opposite sign.)

### 8.4 The differential inequality (S1 and its version for every k)
**Proposition 8.1.** Let (R,S,T) be an (a,ε)-triple on the cube, 1 < q ≤ 2, Φ = E R^q, D = −(log Φ)′. Then D ≥ 0 and D′ ≤ 2εD.
*Proof.* α = q−1 ∈ (0,1]. E_Q = mean with the density R^q/Φ; ν = NR/R, ν_* = N(R^α)/R^α, σ = S/R ≥ 0, κ = αν+ν_*. N is symmetric, so E_Qν_* = Φ^{−1}E R·N(R^α) = Φ^{−1}E R^αNR = E_Qν and E_Qκ = qE_Qν. Hence D = Φ^{−1}qE R^α(aNR+2S) = q(aE_Qν+2E_Qσ) = E_Q(aκ+2qσ). Here E_Qν = Φ^{−1}ΣE D_i(R^α)D_iR ≥ 0, so D ≥ 2qE_Qσ ≥ 0.
R″ = a²N²R+4aNS+4T, so E R^αR″ = E[a²N(R^α)NR+4aN(R^α)S+4R^αT] ≥ ΦE_Q[a²ν_*ν+4aν_*σ+4σ²−4εσ]. Therefore
Φ″/Φ = qαE_Q(aν+2σ)²+qΦ^{−1}E R^αR″ ≥ E_Q[4q²σ²+4qaκσ+a²(qαν²+qνν_*)]−4qεE_Qσ
= E_Q(aκ+2qσ)²+a²E_Q(ν−ν_*)(αν+ν_*)−4qεE_Qσ (because qαν²+qνν_* = κ·qν = κ(κ+ν−ν_*)).
The middle term is a²Φ^{−1} times the left side of Lemma 5, so it is ≥ 0. The first term is ≥ (E_Q(aκ+2qσ))² = D². And 4qεE_Qσ ≤ 2εD. So D′ = D²−Φ″/Φ ≤ 2εD. ∎
**S1 is proved:** Lemma 4(i) with b = Λ gives ε = 1/(2Λs), so D′ ≤ D/(Λs). ∎
**S1 for every k.** Let Λ > 0, k ≥ 1, R_1 = P_{Λs}|P_sf|², R_j = P_{Λ_js}(R_{j−1}²) with Λ_j = Λ(1+Λ)^{j−1} (2 ≤ j ≤ k), 1 < q ≤ 2, Φ = E(R_k)^q. Then D ≥ 0 and D′ ≤ D/(Λs). *Proof.* By Lemma 4 and induction R_j is the first member of an ((1+Λ)^j, 1/(2Λs))-triple: (1+Λ)^{j−1}+Λ_j = (1+Λ)^j and (1+Λ)^{j−1}/(2Λ_js) = 1/(2Λs). Use Proposition 8.1. ∎

### 8.5 From fair bits to every product space (S2)
Let G = {0,1}^m with the uniform measure, M = 2^m−1, c = 2^{m−1}, and φ: {0,1}^M → G, φ(y) = Σ_{v∈G, v≠0}y_vv (mod 2). For a character χ_u of G, u ≠ 0, χ_u∘φ = Π_{v: ⟨u,v⟩=1}(−1)^{y_v} is a Walsh function of degree exactly c. So φ maps the uniform measure to the uniform measure, and on G^n, with E_i = mean over the i-th group, N_cube(F∘φ^{⊗n}) = c·(NF)∘φ^{⊗n}. So Φ for F on G^n at the time s is Φ for F∘φ^{⊗n} on the cube at the time s/c, with the same Λ (and Λ_j). D′ ≤ D/(Λs) does not change under a change of the time scale. **So S1 for every k holds on G^n, for all m and n.** (S2 is proved.)
**Approximation.** Suppose ‖P_tf‖_p ≤ A‖f‖_p for all f ∈ T_d on all G^n, m, n ≥ 1. Then this holds on every product space. *Proof.* Let f ∈ T_d∩L^p(ΠΩ_i). (1) For finite algebras 𝓕_i on Ω_i the conditional expectation E^𝓕 with respect to ⊗𝓕_i commutes with all E_i, so it maps T_d into T_d and commutes with P_t; finite sums of indicators of rectangles are dense in L^p, so E^𝓕f → f in L^p for suitable 𝓕. So we may assume that all Ω_i are finite with positive probabilities ν_i. (2) Let ν_i^{(m)} → ν_i be positive with values in 2^{−m}ℤ, and let f^{(m)} be the part of order ≥ d of f with respect to ⊗ν_i^{(m)}. All spaces are finite, so f^{(m)} → f, and norms and P_t converge. (Ω_i,ν_i^{(m)}) is an image of G; the composition with these maps commutes with the E_i, keeps T_d and the norms. So the bound holds for f^{(m)}, and in the limit for f. ∎

### 8.6 Theorem 2(b) for every p > 2, with the power k
**Theorem B.** Let 2^k < p ≤ 2^{k+1}, k ≥ 1, f ∈ T_d on a product space, d ≥ 1, 0 < t ≤ 1. Then
‖P_tf‖_p ≤ exp(−C^{−1}dt/(2+log(1/t))^k)‖f‖_p, C = e^{k+1}(1+t_p)², t_p = π(p−2)/(2(p−1)^{1/2}).
*Proof.* By 8.5 let f ≠ 0 live on G^n. Let q = p/2^k ∈ (1,2], Λ = 1+log(1/t) ≥ 1, s = t/(1+Λ)^k, S_0 = 1+t_p, a_j = (1+Λ)^j.
(1) Φ(v) ≤ ‖P_vf‖_p^p for v > 0: contractivity gives ‖R_k‖_q ≤ ‖R_{k−1}‖_{2q}², …, ‖R_1‖_{p/2} ≤ ‖P_vf‖_p².
(2) Φ(s) ≥ ‖P_tf‖_p^p: Jensen gives R_1 ≥ |P_{a_1s}f|², and R_j ≥ (P_{Λ_js}R_{j−1})² ≥ (P_{Λ_js}|P_{a_{j−1}s}f|^{2^{j−1}})² ≥ |P_{a_js}f|^{2^j}; and a_ks = t.
(3) F(v) = log(‖f‖_p^p/Φ(v)) ≥ 0, F(0+) = 0, F′ = D. By (1) and section 1 F(S_0) ≥ pd(S_0−t_p) = pd.
(4) By 8.4 v^{−1/Λ}D(v) does not increase. With λ = S_0/s ≥ 1: F(S_0) = λ∫_0^sD(λv)dv ≤ λ^{1+1/Λ}F(s). And log λ = log S_0+k log(1+Λ)+log(1/t) ≤ log S_0+(k+1)Λ, so λ^{1/Λ} ≤ e^{k+1}S_0.
So F(s) ≥ pd·s/(S_0²e^{k+1}) = pdt/(C(1+Λ)^k), and by (2) ‖P_tf‖_p ≤ e^{−F(s)/p}‖f‖_p. ∎
As 2+log(1/t) ≤ 2(1+log(1/t)), this is Theorem 2(b) with c_p = 2^{−k}e^{−k−1}(1+t_p)^{−2}.

**For 2 < p ≤ 4 (k = 1) this is Theorem 2(b) with ONE logarithm.** t_p ≤ π/3^{1/2}, so C ≤ 59 for all these p: the constant depends neither on n, d, nor on the spaces, nor on p ∈ (2,4].
*The energy form (k = 1).* By (4.3) with t = 1/d and Re E f̄_pP_tf ≤ ‖f‖_p^{p−1}‖P_tf‖_p: Re E f̄_pNf ≥ (2(p−1)/p²)d(1−exp(−1/(C(2+log d))))E|f|^p ≥ ((p−1)/(2Cp²))·(d/log(ed))·E|f|^p (use 1−e^{−x} ≥ x/2 on [0,1]). For 2 < p ≤ 4 this is ≥ (1/640)(d/log(ed))E|f|^p. **Theorem 2(b) is proved.** ∎
**Theorem 2(c)** for 2 < p ≤ 4 with one logarithm: Proposition 7.1 with A = exp(−C^{−1}dt/(2+log(1/t))). ∎

## 9. Remarks

1. *What is level 1, what is level 2.* Sections 1 to 7 were written before I saw the level 2 file (afterwards I changed only two cross references, in sections 2 and 7). They give the power 2 of the logarithm for every p > 2, so together with section 8: power 1 for 2 < p ≤ 4, power 2 for p > 4. The two-times function E(P_{Λs}|P_sf|²)^q and the inequality D′ ≤ D/(Λs) are from the level 2 file; I had not found them.
2. *What is more than asked.* Theorem A (two logarithms, every p > 2) and Theorem 3 hold on every product space. Theorem B has explicit constants. S1 has a version for every k (8.4).
3. *Where the hypotheses enter.* Fair bits: in (8.1) and (8.2), because there |D_ig|² does not depend on x_i. (On a general space 2D_ih̄·D_ik in (8.1) becomes D_ih̄·D_ik+E_i(D_ih̄·D_ik); I did not look for a direct proof there.) The other spaces come only through 8.5. Theorem 2(a) enters only in step (3) of the proof of Theorem B. The bound q ≤ 2, that is p ≤ 2^{k+1}, enters only in Lemma 5.
4. *Withdrawn.* The "missing inequality (8.1)" of the version of 02:52 AM (a comparison of three times for E_Q log M_s) is not needed and I do not claim it.
5. *Numerical checks (not part of the proofs; random real and complex f).* Fair cubes, n ≤ 4, 6000 samples: T ≥ S²/R−S/(2Λs) (largest relative excess 1e-16, rounding), Lemma 5 (smallest relative value 6e-4), S1 and its version k = 2 (D′−D/(Λs) < 0 in all samples). Fair cubes, n ≤ 5, 1500 samples: Lemma 4(ii) at every point, and its derivative formulas (relative error 1e-8). Products of biased bits (bias down to 1/1024) and of spaces with three points, n ≤ 4, 6000 samples: S1 for k = 1, 2, no violation; this is a test of 8.5.
