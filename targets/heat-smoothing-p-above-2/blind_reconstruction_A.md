Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): heat smoothing on the Hamming cube for p > 2 (N213)

Input: `blind_statements_A.md` (md5 7e0578f3fa0f7744c6edfba36da5b980), opened 03:31 PT, 22 December 2026, and the common rules; nothing else on this problem was read. Complete text of all proofs: 03:39 PT; final version after a second reading, with Section 10: 03:43 PT.

## 0. Verdicts

| Claim | Verdict | Remark | Where |
|---|---|---|---|
| Theorem E, both statements | **VALID** | equality for f = w_S, \|S\| = d | Section 2 |
| Theorem F | **VALID** | stronger: factor 1−δ instead of 1−3δ/2, for all δ < 1 | Section 3 |
| Theorem B | **VALID** | stronger: the term −δ/2 can be omitted | Section 4 |
| Theorem A | **VALID** | explicit constants in both directions | Section 5 |
| Theorem D, both implications | **VALID** | explicit constants | Section 6 |
| Theorem C | **VALID** | by one Chebyshev polynomial and duality | Section 7 |
| Proposition G | **VALID** | stronger: λ ≥ (2/π)a log a, for all a > 1 | Section 8 |

No correction is needed. The three stronger forms (Theorems F⁺, B⁺, Proposition G⁺) are proved here with the same effort. Nothing below decides (HS_p), (P_p), (ED_s) or (ML_p).

**Common idea of E, F, B, A, D.** For f ∈ T_d the function H = M_{p/2}(f) must be far from low degree polynomials, because f𝒫_j is orthogonal to 𝒫_i for i+j < d and H has a large component in the space f·(simple functions).

## 1. Common tools

τ_iu = u^{(i)}, u^{(i)}(x) = u(x^{(i)}). dist is the distance in L²(Ω_n). H = M_{p/2}(f) for a given f; so |H|² = |f|^p, H = f|f|^{p/2−1}. (Zeros of f cause no problem, since p > 2.)

(1.1) N = Σ_i½(1−τ_i), hence E uNv = ¼Σ_iE(u−u^{(i)})(v−v^{(i)}), and E|u|N|u| ≤ E uNu because ||a|−|b|| ≤ |a−b|.

(1.2) *E|f|^{p−2}f·Nf ≥ (4(p−1)/p²)·E HNH.* For real a > b, M_{p/2}(a)−M_{p/2}(b) = (p/2)∫_b^a|t|^{p/2−1}dt, so by the Cauchy–Schwarz inequality (M_{p/2}(a)−M_{p/2}(b))² ≤ (p²/4)(a−b)∫_b^a|t|^{p−2}dt = (p²/(4(p−1)))(a−b)(M_{p−1}(a)−M_{p−1}(b)). Apply (1.1).

(1.3) *E HNH = Σ_{j=0}^{n−1}dist(H,𝒫_j)²*, because dist(H,𝒫_j)² = Σ_{|S|>j}Ĥ(S)².

(1.4) *If U, V ⊂ L² are orthogonal subspaces, then dist(H,U)²+dist(H,V)² ≥ ‖H‖_2²*, because the projections satisfy ‖Π_UH‖²+‖Π_VH‖² ≤ ‖H‖². *If f ∈ T_d and i+j < d, then 𝒫_i ⊥ f𝒫_j*, because E f·(PG) = 0 for P ∈ 𝒫_i, G ∈ 𝒫_j.

(1.5) *Let ‖u‖_2, ‖v‖_2 ≤ 1 on some probability space. Then ‖M_b(u)−M_b(v)‖_q ≤ 2√2‖u−v‖_2.* As 1 < b < 2, |M_b(x)−M_b(y)| ≤ b|x−y|max(|x|,|y|)^{b−1}. Since 1/q = b/2 = 1/2+(b−1)/2, Hölder's inequality gives the bound b‖u−v‖_2‖max(|u|,|v|)‖_2^{b−1} ≤ b·2^{(b−1)/2}‖u−v‖_2 ≤ 2√2‖u−v‖_2. Also ‖M_b(u)‖_q = ‖u‖_2^{b}, because bq = 2.

(1.6) *M_b(H) = M_{p−1}(f)*, since (p/2)b = p−1. So E M_b(H)f = E|f|^p.

(1.7) *If f ∈ T_1 and ‖f‖_p = 1, then E HNH ≥ Var H ≥ 1/8.* Let h_0 = E H; |h_0| ≤ ‖H‖_2 = 1. M_b(h_0) is constant and E f = 0, so 1 = E(M_b(H)−M_b(h_0))f ≤ 2√2‖H−h_0‖_2 by (1.6), (1.5). The first inequality is (1.3) with j = 0.

## 2. Theorem E: VALID

*Proof.* Let R = |H| = |f|^{p/2} and s = 2/p, so R^s = |f|. Multiplication by sgn f gives dist(R,R^s𝒫_j) = dist(H,f𝒫_j) (both sides only involve points where f ≠ 0). For 0 ≤ j ≤ d−1, (1.4) applies to 𝒫_j and f𝒫_{d−1−j}:
  dist(H,𝒫_j)²+dist(H,f𝒫_{d−1−j})² ≥ E H².
Sum over j = 0,…,d−1. By (1.3) and d ≤ n, E HNH+𝔇_{2/p}(|H|) ≥ d·E H².

If (ED_{2/p}) holds with the constant C, then 𝔇_{2/p}(|H|) ≤ C·E|H|N|H| ≤ C·E HNH by (1.1). So E HNH ≥ (d/(1+C))E|f|^p, and (1.2) gives the second statement. ∎

*Equality* holds in the first statement for f = w_S, |S| = d.

## 3. Theorem F: VALID, with the better factor 1−δ and for all 0 ≤ δ < 1

**Lemma 1 (products).** Let R(x) = c∏_{i=1}^mr_i(x_i), c, r_i ≥ 0, on Ω_m, 0 < s < 1. Then Σ_{j≥0}dist(R,R^s𝒫_j)² ≤ (1−s)²E RNR. In other words 𝔇_s(R) ≤ (1−s)²E RNR for products.

*Proof.* We may assume c = 1, R ≢ 0. Let μ_i be the probability measure on {±1} proportional to r_i^{2s}, μ = ⊗μ_i, Z = ∏_iE r_i^{2s}, so E R^{2s}F = Z∫F dμ. Then R = R^sG with G = ∏g_i, g_i = r_i^{1−s}, and dist(R,R^s𝒫_j)² = Z·min_{P∈𝒫_j}∫(G−P)²dμ. Let m_i = ∫g_idμ_i, v_i = Var_{μ_i}(g_i). Every function of x_i is affine in x_i, so
  G = ∏_i(m_i+(g_i−m_i)) = Σ_S∏_{i∉S}m_i∏_{i∈S}(g_i−m_i)
is a sum of polynomials of degree |S| that are orthogonal in L²(μ). Taking for P the part |S| ≤ j we get
  Σ_{j≥0}dist(R,R^s𝒫_j)² ≤ ZΣ_S|S|∏_{i∉S}m_i²∏_{i∈S}v_i = ZΣ_iv_i∏_{k≠i}(m_k²+v_k) = E R²·Σ_{i}v_i/(m_i²+v_i),
because Z∏(m_k²+v_k) = Z∫G²dμ = E R². On the other hand (1.1) gives E RNR = E R²·Σ_iVar(r_i)/E r_i² (uniform measure). So it suffices to compare for each i, with the values a, b ≥ 0 of r_i, not both 0,
  v_i/(m_i²+v_i) = a^{2s}b^{2s}(a^{1−s}−b^{1−s})²/((a^{2s}+b^{2s})(a²+b²)) and Var(r_i)/E r_i² = (a−b)²/(2(a²+b²)).
If ab = 0, the first number is 0. Otherwise let a/b = e^{2x}, x ≥ 0 (by symmetry). The claim v_i/(m_i²+v_i) ≤ (1−s)²Var(r_i)/E r_i² becomes, after division by powers of ab,
  sinh²((1−s)x) ≤ (1−s)²sinh²(x)·cosh(2sx),
which is true: sinh is convex on [0,∞) with sinh 0 = 0, so sinh((1−s)x) ≤ (1−s)sinh x, and cosh ≥ 1. ∎

**Theorem F⁺.** Let f ∈ T_d, f ≠ 0, and let T be a decision tree of depth D < d such that |f| is a product on every leaf. Then
  E|f|^{p−2}f·Nf ≥ (2(p−1)/(p²−2p+2))·(d−D)·E|f|^p.
For D ≤ δd this contains Theorem F, because d−D ≥ (1−δ)d ≥ (1−3δ/2)d.

*Proof.* For a leaf ω let F_ω be the set of its free coordinates, 𝒫_j(ω) the polynomials of degree ≤ j in these coordinates, and 𝒬_j = {Σ_ω1_ωG_ω: G_ω ∈ 𝒫_j(ω)}. The function 1_ω has degree ≤ D, so 𝒬_j ⊂ 𝒫_{D+j}, and 𝒫_i ⊥ f𝒬_j for i+j = d−1−D by (1.4). As in Section 2,
  E HNH+Σ_{j≥0}dist(H,f𝒬_j)² ≥ (d−D)E H².
The leaves are disjoint, so dist(H,f𝒬_j)² = Σ_ωdist_ω², where dist_ω² = min_{G∈𝒫_j(ω)}E1_ω(H−fG)² = min_GE1_ω(|H|−|f|G)². On ω, |H| = |f|^{p/2} is a product of functions of the free coordinates and |f| = |H|^{2/p}. Lemma 1 on the cube ω with s = 2/p and (1.1) give
  Σ_{j≥0}dist(H,f𝒬_j)² ≤ (1−2/p)²Σ_ω¼Σ_{i∈F_ω}E1_ω(|H|−|H|^{(i)})² ≤ (1−2/p)²E HNH
(for i ∈ F_ω the points x and x^{(i)} are in the same leaf). So (1+(1−2/p)²)E HNH ≥ (d−D)E|f|^p. By (1.2) the constant is (4(p−1)/p²)/(1+(1−2/p)²) = 4(p−1)/(p²+(p−2)²) = 2(p−1)/(p²−2p+2). ∎

*The last statement of Theorem F* is the case D = 0, together with E|f|^{p−2}f·Nf ≤ ‖f‖_p^{p−1}‖Nf‖_p.

## 4. Theorem B: VALID, without the term −δ/2

**Theorem B⁺.** If f ∈ T_d, f ≠ 0, and T has depth D < d, then E|f|^{p−2}f·Nf ≥ (4(p−1)/p²)·θ_T(f)·(d−D)·E|f|^p.

*Proof.* Let 𝒜 be the span of the functions 1_ω; 𝒜 ⊂ 𝒫_D. The functions f1_ω are orthogonal, and E H·f1_ω = E1_ω|f|^{1+p/2}. So the projection of H on f𝒜 has the squared norm Σ_ω(E1_ω|f|^{1+p/2})²/E1_ωf² = θ_T(f)E|f|^p. For 0 ≤ i ≤ d−1−D, 𝒫_i ⊥ f𝒜 by (1.4), hence dist(H,𝒫_i)² ≥ ‖Π_{f𝒜}H‖_2² = θ_T(f)E|f|^p. Sum over these d−D values of i and use (1.3), (1.2). ∎

Theorem B follows, since d−D ≥ (1−δ)d and (1−δ)θ_T ≥ (1−δ)θ_T−δ/2.

## 5. Theorem A: VALID

**5.1. (P_p) for η = 1/4 implies (HS_p).** Let C ≥ 1 be the constant of (P_p) for η = 1/4. Let f ∈ T_d on Ω_n, ‖f‖_p = 1, H = M_{p/2}(f), ‖H‖_2 = 1. Let k = ⌈d/C⌉−1, so k ≥ 0, Ck < d and k+1 ≥ d/C. Let g be the part of H of degree ≤ k; ‖g‖_2 ≤ 1. There is a polynomial Q of degree ≤ Ck with ‖M_b(g)−Q‖_q ≤ ¼: for k ≥ 1 by (P_p), and for k = 0 one can take Q = M_b(g), which is constant. As deg Q < d, E Qf = 0. By (1.6), Hölder's inequality and (1.5)
  1 = E M_b(H)f = E(M_b(H)−M_b(g))f+E(M_b(g)−Q)f ≤ 2√2‖H−g‖_2+¼.
So ‖H−g‖_2² ≥ (3/(8√2))² = 9/128, and E HNH ≥ (k+1)‖H−g‖_2² ≥ (9/(128C))d. By (1.2) and homogeneity (HS_p) holds with c = 9(p−1)/(32p²C). (Every η < 1 would do.)

**5.2. (HS_p) implies (P_p).** Let c be the constant of (HS_p).

*Decay.* If F ∈ T_m, then F_t = e^{−tN}F ∈ T_m and (d/dt)E|F_t|^p = −pE|F_t|^{p−2}F_t·NF_t ≤ −pcmE|F_t|^p. So ‖e^{−tN}F‖_p ≤ e^{−cmt}‖F‖_p for t ≥ 0.

*Smoothness of M_b(g).* Let g ∈ 𝒫_k, k ≥ 1, ‖g‖_2 ≤ 1, G = M_b(g); ‖G‖_q ≤ 1. Let x, y be uniform on Ω_n such that the pairs (x_i,y_i) are independent and E x_iy_i = e^{−t}; then e^{−tN}G(x) = E(G(y)|x). By Jensen's inequality and (1.5) on this probability space
  ‖G−e^{−tN}G‖_q ≤ ‖M_b(g(x))−M_b(g(y))‖_q ≤ 2√2(E(g(x)−g(y))²)^{1/2} = 2√2(2Σ_S(1−e^{−t|S|})ĝ(S)²)^{1/2} ≤ 4(tk)^{1/2}.

*Duality.* Let 0 < η ≤ 1, t = η²/(64k), and C = 64c^{−1}η^{−2}ln(2/η), m = ⌊Ck⌋+1. If m > n, take Q = G ∈ 𝒫_n. Otherwise the annihilator of 𝒫_{m−1} in L^p is T_m, so by the Hahn–Banach theorem dist_{L^q}(G,𝒫_{m−1}) = max{E GF: F ∈ T_m, ‖F‖_p ≤ 1}. For such F, since e^{−tN} is symmetric,
  E GF = E(G−e^{−tN}G)F+E G·e^{−tN}F ≤ 4(tk)^{1/2}+e^{−cmt} ≤ η/2+e^{−cCη²/64} = η.
So there is Q ∈ 𝒫_{m−1} ⊂ 𝒫_{Ck} with ‖G−Q‖_q ≤ η. ∎

## 6. Theorem D: VALID

Write W = R^{4/p}, i.e. R = W^{p/4} ≥ 0, and s = 2/p. Then W = R^{2s}, W^{(p+2)/4} = R^{1+s}, and for a function G
  (6.1) E W^{p/2} = E R², E WG² = ‖R^sG‖_2², E W^{(p+2)/4}G = E R·(R^sG).

**6.1. (ED_{2/p}) implies (ML_p).** Let C_0 be the constant of (ED_s), E R² = 1, E RNR ≤ k, k ≥ 1. Let m = ⌊2C_0k⌋+1. If m ≤ n, then, as dist(R,R^s𝒫_j) does not increase with j, m·dist(R,R^s𝒫_{m−1})² ≤ 𝔇_s(R) ≤ C_0k, so dist(R,R^s𝒫_{m−1})² ≤ ½. If m > n, this distance is 0, because R = R^s·R^{1−s} and 𝒫_n contains all functions. Let R^sG_0, G_0 ∈ 𝒫_{m−1}, be the orthogonal projection of R on R^s𝒫_{m−1}; its norm ϱ satisfies ϱ² ≥ ½. Put G = G_0/ϱ. By (6.1) E WG² = 1 and E W^{(p+2)/4}G = E R·R^sG = ϱ ≥ 2^{−1/2}. As m−1 ≤ 2C_0k, (ML_p) holds with C = max(1,2C_0), c = 2^{−1/2}.

**6.2. (ML_p) implies (HS_p).** Let C, c be the constants of (ML_p), f ∈ T_d, ‖f‖_p = 1, H = M_{p/2}(f), 𝓔 = E HNH. Apply (ML_p) to W = f² and k = max(1,⌈𝓔⌉) ≤ 𝓔+1: E W^{p/2} = 1, and E W^{p/4}N(W^{p/4}) = E|H|N|H| ≤ 𝓔 ≤ k by (1.1). There is G ∈ 𝒫_{Ck} with ‖fG‖_2² = E WG² ≤ 1 and E H·fG = E|f|^{(p+2)/2}G ≥ c. If i ≥ 0 is an integer with i+Ck < d, then fG ⊥ 𝒫_i, so ‖H−P‖_2 ≥ E(H−P)fG ≥ c for all P ∈ 𝒫_i, i.e. dist(H,𝒫_i) ≥ c. There are at least d−Ck such i, and i ≤ d−1 ≤ n−1; by (1.3)
  𝓔 ≥ c²(d−Ck) ≥ c²(d−C−C𝓔), hence 𝓔 ≥ c²(d−C)/(1+c²C).
If d ≥ 2C, 𝓔 ≥ c²d/(2(1+c²C)). If d < 2C, (1.7) gives 𝓔 ≥ 1/8 ≥ d/(16C). So 𝓔 ≥ c_1d with c_1 > 0 depending on C, c only, and (1.2) gives (HS_p). ∎

*Remark.* The number c in (ML_p) satisfies c ≤ 1 automatically (Cauchy–Schwarz in (6.1)).

## 7. Theorem C: VALID

Let m = d−1 ≥ 1 and Λ = Λ_d. For F ≠ 0 in T_d the left side of the inequality in the definition is ≥ K(t,F;L²,L^∞) > 0, so Λ ≥ 1 and 1+2Λ ≥ 3. As ½e^{114/64} < 2.97, the claim is true for m ≤ 114. **Let m ≥ 115 and Λ < ∞.**

**Step 1 (duality).** *Let t > 0, let φ be a function on Ω_n, P′ ∈ 𝒫_m, ‖φ‖_2 ≤ 1, ‖φ−P′‖_1 ≤ t. Then there is P″ ∈ 𝒫_m with ‖φ−P″‖_2 ≤ Λ and ‖φ−P″‖_1 ≤ Λt.*
Let F ∈ T_d, F = A+B with A, B ∈ T_d. As E BP′ = 0, |E Fφ| ≤ |E Aφ|+|E B(φ−P′)| ≤ ‖A‖_2+t‖B‖_∞. So |E Fφ| ≤ K(t,F;T_d∩L²,T_d∩L^∞) ≤ ΛK(t,F;L²,L^∞) for F ∈ T_d. F ↦ K(t,F;L²,L^∞) is a norm on the space of all functions; by the Hahn–Banach theorem there is φ_1 with E Fφ_1 = E Fφ for F ∈ T_d and |E Fφ_1| ≤ ΛK(t,F;L²,L^∞) ≤ Λmin(‖F‖_2,t‖F‖_∞) for all F. Hence ‖φ_1‖_2 ≤ Λ, ‖φ_1‖_1 ≤ Λt, and P″ := φ−φ_1 is orthogonal to T_d, i.e. P″ ∈ 𝒫_m.

**Step 2 (a linear functional).** For n ≥ m and P ∈ 𝒫_m let ℓ(P) = Σ_{|S|=m}P̂(S). Then
  (7.1) |ℓ(P)| ≤ binom(n,m)^{1/2}‖P‖_2, (7.2) |ℓ(P)| ≤ (2en/m)^{m/2}‖P‖_1.
(7.1) is the Cauchy–Schwarz inequality. For (7.2) let ℓ(P) ≠ 0 and q(λ) = Σ_{k≤m}(iλ)^kΣ_{|S|=k}P̂(S), a polynomial of degree m with the leading coefficient i^mℓ(P). For real λ, q(λ) = E P(x)∏_j(1+iλx_j), and |∏_j(1+iλx_j)| = (1+λ²)^{n/2} ≤ e^{nλ²/2}. So |q(λ)| ≤ e^{nλ²/2}‖P‖_1 on ℝ. Let L > 0 and let ω be the law of L cos ϑ, ϑ uniform in [0,π]. For every z ∈ ℂ, ∫log|λ−z|dω(λ) ≥ log(L/2) (equality on [−L,L]: ω is the equilibrium measure of this interval), and ∫λ²dω = L²/2. Write q as the product of its leading coefficient and m linear factors:
  log|ℓ(P)|+m log(L/2) ≤ ∫log|q|dω ≤ nL²/4+log‖P‖_1.
With L² = 2m/n this is (7.2).

**Step 3 (a Chebyshev polynomial).** Let A = (1.42m)^{1/2}, s_n = n^{−1/2}Σ_jx_j, T_m the Chebyshev polynomial, P′ = T_m(s_n/A) ∈ 𝒫_m, φ = P′1_{|s_n|≤A}, t_n = E|P′|1_{|s_n|>A}. Then |φ| ≤ 1, so ‖φ‖_2 ≤ 1, and ‖φ−P′‖_1 = t_n; t_n > 0 for large n. The leading coefficient of T_m is 2^{m−1}, and (Σx_j)^m = m!Σ_{|S|=m}w_S+(terms of degree < m); so each of the binom(n,m) coefficients with |S| = m is 2^{m−1}A^{−m}n^{−m/2}m!, and ℓ(P′) = 2^{m−1}A^{−m}n^{−m/2}m!·binom(n,m). Take P″ from Step 1 with t = t_n. Then ‖P″‖_2 ≤ 1+Λ and ‖P′−P″‖_1 ≤ (1+Λ)t_n, and Step 2 gives
  2^{m−1}A^{−m}n^{−m/2}m!·binom(n,m) = ℓ(P″)+ℓ(P′−P″) ≤ (1+Λ)[binom(n,m)^{1/2}+(2en/m)^{m/2}t_n].
Divide by binom(n,m)^{1/2} and let n → ∞. We have binom(n,m)n^{−m} → 1/m!, so the left side tends to 2^{m−1}A^{−m}(m!)^{1/2}. By the central limit theorem t_n → t_∞ := E|T_m(γ/A)|1_{|γ|>A}, γ standard normal: all moments of s_n are bounded by Hoeffding's inequality, and |γ| = A has probability 0. We obtain
  (7.3) L_m := 2^{m−1}A^{−m}(m!)^{1/2} ≤ (1+Λ)(1+B_m), B_m := (2e/m)^{m/2}(m!)^{1/2}t_∞.

**Step 4 (numbers).** We use (2πm)^{1/2}(m/e)^m ≤ m! ≤ e·m^{1/2}(m/e)^m.
*L_m:* L_m ≥ ½(2πm)^{1/4}(2/(1.42e)^{1/2})^m ≥ ½exp(m(ln 2−½−½ln 1.42)) ≥ ½e^{0.0178m} ≥ ½e^{m/64}.
*B_m:* For y ≥ 1, 0 ≤ T_m(y) = cosh(m arcosh y) ≤ e^{m arcosh y}. With a² = 1.42 and the substitution u = m^{1/2}y
  t_∞ = (2/(2π)^{1/2})∫_A^∞T_m(u/A)e^{−u²/2}du ≤ (2m/π)^{1/2}∫_a^∞e^{mh(y)}dy, h(y) = arcosh(y/a)−y²/2.
h′(y) = (y²−a²)^{−1/2}−y vanishes at y_0 = ((a²+(a⁴+4)^{1/2})/2)^{1/2} = 1.39155…, and h″ < −1 on (a,∞). So h(y) ≤ h(y_0)−½(y−y_0)², the integral is ≤ (2π/m)^{1/2}e^{mh(y_0)}, and t_∞ ≤ 2e^{mh(y_0)} with h(y_0) = −0.39676… < −0.3967. Moreover (2e/m)^{m/2}(m!)^{1/2} ≤ e^{1/2}m^{1/4}2^{m/2}. Since ½ln 2 < 0.3466, B_m ≤ 2e^{1/2}m^{1/4}e^{−0.0501m}. The right side decreases for m ≥ 5 and is < 0.46 at m = 60. So B_m ≤ ½ for m ≥ 60.
*Conclusion.* (7.3) gives ½e^{m/64} ≤ (3/2)(1+Λ) ≤ 1+2Λ, because Λ ≥ 1. ∎

*Remark.* The rate 1/64 is not optimal: a² = 1.35 instead of 1.42 gives (for large m) the rate ln 2−½−½ln 1.35 > 0.043.

## 8. Proposition G: VALID, with 2/π instead of 1/5 and for all a > 1

**Proposition G⁺.** Let a > 1 and let g be entire of exponential type ≤ λ, g(0) = 1, |g| ≤ 1 on ℝ, |g(x)| ≤ e^{−a|x|} for real x with 1/a ≤ |x| ≤ a. Then λ ≥ (2/π)a log a.

*Proof.* Let y > 0 be so small that e^{λy} < 2. By Bernstein's inequality |g(iy)−1| ≤ ∫_0^yλe^{λu}du = e^{λy}−1, so |g(iy)| ≥ 2−e^{λy} > 0. In the Poisson majorant log|g| ≤ 0 on ℝ, and on 1/a ≤ |x| ≤ a it is ≤ −a|x|. Hence
  log(2−e^{λy}) ≤ λy−(2ay/π)∫_{1/a}^ax/(x²+y²)dx = λy−(ay/π)log((a²+y²)/(a^{−2}+y²)).
The left side is −λy+O(y²). Divide by y and let y ↓ 0: −λ ≤ λ−(a/π)log a⁴, i.e. λ ≥ (2/π)a log a. ∎

As 2/π > 1/5, this contains Proposition G.

## 9. Tests and remarks

1. *Theorem E by computer* (`code_blind_A/test_EF.py`, results in `output.txt`; done before the proofs were written). For n ≤ 5, all d, p = 2.2, 3, 4, 10, random f ∈ T_d and (n ≤ 4) a local minimisation: the smallest value of (E HNH+𝔇_{2/p}(|H|))/(d E H²) was 1.0000, never smaller. So the first inequality is sharp.
2. *Theorem F by computer.* For random products R (n ≤ 5, also with zeros) 𝔇_s(R)/((1−s)²E RNR) ≤ 1, with the value 1 for n = 1 in the limit of small oscillation. For n = 3, 4 and many functions u that are products, or products on each of the half cubes x_1 = ±1 (a tree of depth 1), all sign patterns were searched for functions f ∈ T_d with |f| = u, and up to 200 of them for each u and d were evaluated: in about 42000 cases (p = 2.5, 4, 9) E|f|^{p−2}f·Nf ≥ d·E|f|^p up to rounding. So in these small examples even the constant 1 holds; the proof gives 2(p−1)/(p²−2p+2) < 1.
3. *Theorem C* (`theoremC_constants.py`): all numerical inequalities of Step 4 with 40 digits, and the exact quantities in (7.3): for m = 115, 200, 400 the resulting bound is Λ_d ≥ 18.9, 104, 4409.
4. *Degenerate cases.* d = n in E: allowed, the sum in 𝔇 has n terms. Leaves on which f vanishes: they contribute 0 in F and B. Zero values of u_i in F: covered by the case ab = 0 of Lemma 1. k = 0 in the proof of A and d < 2C in D: the function M_b(const) is constant, which gives (1.7). In (P_p) and (ML_p) the degree Ck may exceed n; then the space contains all functions.
5. *What the hypothesis p > 2 is used for.* b = 2−2/p ∈ (1,2) in (1.5), and 0 < s = 2/p < 1 in Lemma 1 and in 𝔇_{2/p}.

## 10. Literature (searched after the proofs were on file, from 03:41 PT on 22 December 2026; interface of arXiv only)

- *The conjecture:* M. Mendel, A. Naor, Publ. Math. IHÉS 119 (2014), Remark 5.5, quoted from the next paper.
- *Known cases for real functions:* S. Heilman, E. Mossel, K. Oleszkiewicz, *Strong contraction and influences in tail spaces* (arXiv:1406.7855): d = 1 for all 1 < p < ∞, and all d for functions with values in {−1,0,1} (their Theorem 1.3). The second result is related to Theorem B with θ_T = 1 and to Theorem F with constant |f|. The case d = 1 with some constant is also (1.7) with (1.2).
- *Weaker decay in general:* A. Eskenazis, P. Ivanisvili, *Polynomial inequalities on the Hamming cube* (arXiv:1902.02406); A. Volberg (arXiv:2208.00472); K. Domelevo and coauthors (arXiv:2401.07699).
- In these papers I found neither the inequality of Theorem E, nor the equivalence in Theorem A, nor a lower bound for the K-functional constants as in Theorem C. A complete search was not made.
