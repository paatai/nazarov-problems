Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): operator measures that embed analytic vector functions

Monday 21 December 2026, from 23:33 PT. Read in this target: only `blind_statements_A.md`. Everything in Sections 1–8 was found and written before any literature search (Section 9).

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1: (a) ⇔ (b) ⇔ (c) ⇔ (d) | **VALID** (complete proof; (a), (b), (c) are equivalent for every H, separability is used only for (d)) | §§2–6 |
| Theorem 1: C_a, C_b, C_c, C_d comparable with absolute constants | **VALID** | §6 |
| Theorem 2 (discrete measures, constant 1) | **VALID**; 1 is optimal (one point) | §5 |
| Theorem 3 (explicit solution Q) | **VALID** (for C_a > 0; if C_a = 0 then μ = 0 and every λ is allowed) | §4 |
| Corollary 4 | **VALID** | §7.1 |
| Corollary 5 | **VALID**, given Rydhe's Theorem 1.4 | §7.2 |
| Proposition 6 | **VALID** | §7.3 |

**Route.** (a) ⇒ averaged measure is also an embedding measure (points can be moved by bounded hyperbolic distances, §2). (a) ⇒ (b): maximize ΣTr(N_iT_i) over embedding measures; at the maximum there is an outer matrix function F with 𝓙F = F, hence F*F is a Poisson integral on the circle, G F^{-1} is inner for an explicit G, and multiplying its components by Blaschke factors b_a gives Ψ with a large derivative (§5). (b) ⇒ (c): φ = Ψ*Ψ/(2‖Ψ‖²_∞). (c) ⇒ (d): Itô. (d) ⇒ (a): F_t = f(B_t). Theorem 3: Q^{-1} is a normalized reproducing kernel, and the curvature term is a Schur complement (§4).

C denotes absolute constants; C(R) depends only on R. "Polynomial" means analytic polynomial with coefficients in H.

---

## 1. Conventions and elementary facts

**1.1 L²(μ).** Let μ be a positive operator measure, K ⊂ 𝔻 compact. For a Borel partition (E_q) of K, Σ|μ_{x,y}(E_q)| ≤ Σ(μ(E_q)x,x)^{1/2}(μ(E_q)y,y)^{1/2}, so
 (1.1) |μ_{x,y}|(K) ≤ (μ(K)x,x)^{1/2}(μ(K)y,y)^{1/2}.
Let 𝓕 be the set of all g = Σ_{l≤L}c_ly_l with y_l ∈ H and scalar Borel functions c_l bounded on compact sets. For g, g′ ∈ 𝓕 and Borel E ⊂ K put ⟨g,g′⟩_E = Σ_{l,l′}∫_Ec_l c̄′_{l′}dμ_{y_l,y′_{l′}}. If the c_l, c′_l are constant on the sets E_q of a finite partition of E, this is Σ_q(μ(E_q)g|_{E_q},g′|_{E_q}); by (1.1) and uniform approximation, ⟨·,·⟩_E is a well defined positive semidefinite form in general. So E ↦ ⟨g,g⟩_E is a positive measure, finite on compact sets; ‖g‖_μ² denotes its total mass in [0,∞]. For polynomials, ‖f‖_μ² = ∫(dμf,f). We use:
- (P1) for a scalar Borel function b, bounded on compact sets, ‖bg‖_μ² = ∫|b|²d⟨g,g⟩ ≤ sup|b|²‖g‖_μ²; functions with disjoint supports are orthogonal;
- (P2) the triangle inequality (on compact sets, then in the limit);
- (P3) if (S,s) is a finite measure space and g_ξ = Σ_lc_l(ξ,·)y_l with bounded measurable c_l on S×K, then ⟨∫g_ξds,∫g_ξds⟩_K ≤ s(S)∫⟨g_ξ,g_ξ⟩_Kds(ξ) (Fubini, Cauchy–Schwarz).

**1.2 Hyperbolic geometry.** φ_w(ξ) = (w−ξ)/(1−w̄ξ), an involution of 𝔻, φ_w(0) = w, ρ(φ_w(ξ),φ_w(ξ′)) = ρ(ξ,ξ′). dλ(z) = (1−|z|²)^{−2}dA(z) is invariant under automorphisms. If b = φ_a(ξ), |ξ| = ρ(a,b) = ρ, then a−b = ξ(1−|a|²)/(1−āξ) and 1−|b|² = (1−|a|²)(1−ρ²)/|1−āξ|², so
 (1.2) |a−b| ≤ ρ(1−|a|²)/(1−ρ), (1−ρ)/(1+ρ) ≤ (1−|b|²)/(1−|a|²) ≤ (1+ρ)/(1−ρ).
Also ρ(a,c) ≤ (ρ(a,b)+ρ(b,c))/(1+ρ(a,b)ρ(b,c)).

**1.3 Green's formula.** For u ∈ C²(𝔻), 0 < r < 1:
 (1.3) ∫_{|z|<r}∂∂̄u log(r²/|z|²)dA = ∫_𝕋u(rζ)dm−u(0).
(The mean A(s) of u over |z| = s satisfies A′(s) = (2/s)∫_{|z|<s}∂∂̄u dA.) In particular ∫_𝔻‖g′‖²log(1/|z|²)dA = ‖g‖²−‖g(0)‖² for g ∈ H²(H′).

**1.4 Kernels.** 𝒦(H) is the set of functions k: 𝔻×𝔻 → B(H) which are positive definite (Σ(k(z_i,z_j)x_i,x_j) ≥ 0), analytic in the first and antianalytic in the second variable (weakly), with k(z,z) ≤ I. Put k_{11}(z) = ∂_z∂_{w̄}k(z,w)|_{w=z}.

**Lemma 1.1.** (i) If Ψ: 𝔻 → B(H,H′) is analytic with ‖Ψ(z)‖ ≤ 1, then k(z,w) = Ψ(w)*Ψ(z) ∈ 𝒦(H), k_{11} = Ψ′*Ψ′. Every k ∈ 𝒦(H) is of this form. (ii) 𝒦(H) is convex, and compact for pointwise weak convergence on 𝔻×𝔻; k ↦ (k_{11}(z)x,y) is continuous on it.
*Proof.* (i) The first statement is immediate. Let k ∈ 𝒦(H), and let H′ be the completion of the space of finitely supported H-valued functions on 𝔻 with the semi-inner product ⟨Σδ_{z_i}x_i,Σδ_{w_j}y_j⟩ = Σ(k(z_i,w_j)x_i,y_j), Ψ(z)x = [δ_zx]. Then ‖Ψ(z)x‖² = (k(z,z)x,x) ≤ ‖x‖², Ψ(w)*Ψ(z) = k(z,w), and (Ψ(z)x,h′) is analytic for h′ in a dense subspace, hence (uniform limits) for all h′; so Ψ is analytic. Differentiate (Ψ(z)x,Ψ(w)y) = (k(z,w)x,y). (ii) Convexity is clear from the definition. Positive definiteness gives |(k(z,w)x,y)| ≤ ‖x‖‖y‖. So 𝒦(H) is a subset of a product of compact discs. For fixed x, y the functions (z,w̄) ↦ (k(z,w)x,y) belong to the set of analytic functions on 𝔻² bounded by ‖x‖‖y‖, which is compact for locally uniform convergence (Montel); on this compact set the coarser Hausdorff topology of pointwise convergence is the same. So a pointwise limit of a net in 𝒦(H) is again in 𝒦(H), and the derivatives converge. Tychonoff's theorem gives compactness. ∎

---

## 2. Moving the points

For 0 < R < 1 put μ_R(z) = μ{w: ρ(z,w) < R}. z ↦ (μ_R(z)x,x) is lower semicontinuous (Fatou). Note m_μ(z)(1−|z|²)dA = μ_{1/2}(z)dλ.

**Lemma 2.1.** For polynomials f,
 (2.1) ∫_𝔻(μ_R(z)f(z),f(z))dλ(z) = ∫_{|ξ|<R}‖f(φ_·(ξ))‖_μ²dλ(ξ), where f(φ_·(ξ)) is the function w ↦ f(φ_w(ξ));
 (2.2) ‖f‖_μ² ≤ 4∫_𝔻(m_μf,f)(1−|z|²)dA.
*Proof.* (2.1): replace μ by its restriction to a compact K, write f = Σz^jx_j, use Fubini for the measures μ_{x_j,x_k}, substitute z = φ_w(ξ), and let K ↑ 𝔻. (2.2): f∘φ_w is analytic, so f(w) = 4∫_{|ξ|<1/2}f(φ_w(ξ))dA(ξ). By (P3), ‖f‖_μ² ≤ 16·¼∫_{|ξ|<1/2}‖f(φ_·(ξ))‖_μ²dA(ξ) ≤ 4∫_{|ξ|<1/2}‖f(φ_·(ξ))‖_μ²dλ(ξ), and (2.1) with R = ½. ∎

**Lemma 2.2.** Let ‖f‖_μ² ≤ C_a‖f‖² for all polynomials. There is an absolute C_1 ≥ 1 with
 ‖(1−|w|²)^kf^{(k)}(w)/k!‖_μ ≤ C_1^{k+1}C_a^{1/2}‖f‖ for all k ≥ 0 and all polynomials f.
*Proof.* k = 0 is the hypothesis. Let k ≥ 1, A_n = {1−2^{−n} ≤ |w| < 1−2^{−n−1}} (n ≥ 0), f = Σ_{j≥0}Δ_jf, where Δ_0f contains the frequencies 0, 1 and Δ_jf (j ≥ 1) those in [2^j,2^{j+1}). For j ≥ 1
 (Δ_jf)^{(k)}(w)/k! = w^{e}g(w), e = max(2^j−k,0), g(w) = Σ_l(l choose k)f̂(l)w^{l−k−e}, ‖g‖ ≤ max_{l<2^{j+1}}(l choose k)‖Δ_jf‖ ≤ (2^{(j+1)k}/k!)‖Δ_jf‖.
On A_n, 1−|w|² ≤ 2·2^{−n} and |w|^e ≤ exp(−2^{−n−1}(2^j−k)) ≤ e^{k/2}exp(−2^{j−n}/2). By (P1) and the hypothesis for g, with s = j−n,
 (2.3) ‖1_{A_n}(1−|w|²)^k(Δ_jf)^{(k)}/k!‖_μ ≤ α_sC_a^{1/2}‖Δ_jf‖, α_s = 2(4√e)^k2^{sk}e^{−2^s/2}/k!.
For j = 0 the same holds with e = 0 (then 2^s ≤ 1 and 2e^{−2^s/2} ≥ 1). For fixed s ∈ Z the functions 1_{A_n}(1−|w|²)^k(Δ_{n+s}f)^{(k)}/k! (n ≥ 0, n+s ≥ 0) have disjoint supports, so the norm of their sum is ≤ α_sC_a^{1/2}(Σ_n‖Δ_{n+s}f‖²)^{1/2} ≤ α_sC_a^{1/2}‖f‖. Sum over s (on a compact set only finitely many s occur): Σ_s2^{sk}e^{−2^s/2} ≤ (log 2)^{−1}Σ_s∫_{2^s}^{2^{s+1}}x^{k−1}e^{−x/4}dx = (log 2)^{−1}4^k(k−1)!. So Σα_s ≤ 3(16√e)^k. ∎

**Lemma 2.3.** Let ‖f‖_μ² ≤ C_a‖f‖² for all polynomials, 0 < R < 1, and let a: 𝔻 → 𝔻 be a Borel map with ρ(a(w),w) ≤ R for all w. Then ‖f∘a‖_μ² ≤ C(R)C_a‖f‖² for all polynomials f.
*Proof.* For a Borel map a with sup ρ(a(w),w) < 1 let C(a) be the best constant in ‖f∘a‖_μ² ≤ C(a)‖f‖². The image measure μ_a(E) = μ(a^{−1}(E)) is a positive operator measure, and ‖g∘a‖_μ = ‖g‖_{μ_a} for g ∈ 𝓕. *Claim:* if |a′(w)−a(w)| ≤ δ_0(1−|a(w)|²) for all w, δ_0 = 1/(2C_1), then C(a′) ≤ 4C_1²C(a). Indeed, by Taylor's formula (a finite sum) f(a′(w)) = Σ_kb(w)^kg_k(a(w)), g_k(z) = (1−|z|²)^kf^{(k)}(z)/k!, b = (a′−a)/(1−|a|²), |b| ≤ δ_0; and ‖b^k(g_k∘a)‖_μ ≤ δ_0^k‖g_k‖_{μ_a} ≤ δ_0^kC_1^{k+1}C(a)^{1/2}‖f‖ by Lemma 2.2 for μ_a. Sum over k. Now let a_t(w) = φ_w(tφ_w(a(w))), 0 ≤ t ≤ 1. Then a_0(w) = w, a_1 = a, ρ(a_t(w),w) ≤ R, and ρ(a_t(w),a_{t′}(w)) ≤ |t−t′|R/(1−R²). By (1.2) there is a number q = q(R) such that the claim applies to each step a_{(j−1)/q} → a_{j/q}. So C(a) ≤ (4C_1²)^qC_a. ∎

**Corollary 2.4.** If ‖f‖_μ² ≤ C_a‖f‖² for all polynomials, then ∫_𝔻(μ_R(z)f(z),f(z))dλ(z) ≤ C(R)C_a‖f‖² for all f ∈ H²(H), 0 < R < 1.
*Proof.* For polynomials: (2.1) and Lemma 2.3 for the maps w ↦ φ_w(ξ), ρ(φ_w(ξ),w) = |ξ| < R. For f ∈ H²(H) approximate by polynomials and use Fatou's lemma. ∎

---

## 3. The implications (b) ⇒ (c), (c) ⇒ (a), (c) ⇒ (d), (d) ⇒ (a)

**3.1. (b) ⇒ (c), C_c ≤ 4C_b.** Let B = sup‖Ψ(z)‖. If B = 0, then m_μ = 0; take φ = 0 and any c. Otherwise φ = Ψ*Ψ/(2B²), so 0 ≤ φ ≤ ½I. Since Ψ is analytic, ∂(Ψ*Ψ) = Ψ*Ψ′, ∂∂̄(Ψ*Ψ) = Ψ′*Ψ′, and
 ∂∂̄φ−(∂φ)*(∂φ) = (2B²)^{−1}Ψ′*Ψ′−(4B⁴)^{−1}Ψ′*ΨΨ*Ψ′ ≥ (4B²)^{−1}Ψ′*Ψ′ ≥ (4B²)^{−1}m_μ.

**3.2. An identity.** Let φ ∈ C²(𝔻;B(H)) be self-adjoint, F_0, G_0 ∈ H, z ∈ 𝔻. The coefficient of |s|² in the expansion of (φ(z+s)(F_0+sG_0),F_0+sG_0) at s = 0 is
 𝓛(z;F_0,G_0) = (∂∂̄φF_0,F_0)+2Re(∂φF_0,G_0)+(φG_0,G_0) (at z),
because (∂̄φG_0,F_0) = (G_0,∂φF_0). If ∂∂̄φ ≥ (∂φ)*(∂φ)+c m_μ, then ‖∂φF_0‖²+2Re(∂φF_0,G_0) ≥ −‖G_0‖² gives
 (3.1) 𝓛(z;F_0,G_0) ≥ c(m_μ(z)F_0,F_0)−((I−φ(z))G_0,G_0).
Let b ≥ 0 be such that I−φ ≤ bI and φ+bI ≥ 0 (b = 1 if 0 ≤ φ ≤ I; b = 1+sup‖φ‖ always works), and b′ = sup‖φ+bI‖ (≤ 2 if 0 ≤ φ ≤ I).

**3.3. (c) ⇒ (a).** For a polynomial f let u = (φf,f)+b‖f‖². By 3.2 with F_0 = f(z), G_0 = f′(z), ∂∂̄u = 𝓛(z;f,f′)+b‖f′‖² ≥ c(m_μf,f), and 0 ≤ u ≤ b′‖f(z)‖². (1.3) gives c∫_{|z|<r}(m_μf,f)log(r²/|z|²)dA ≤ b′‖f‖². Let r → 1 and use log(1/|z|²) ≥ 1−|z|² and (2.2): ∫(dμf,f) ≤ (4b′/c)‖f‖². (This works for every H.)

**3.4. (c) ⇒ (d), C_d ≤ C_c.** *dim H < ∞.* Let (B,F) ∈ 𝓜(H), r < 1, τ_r = inf{t: |B_t| = r}, S_N = inf{t: ‖F_t‖ ≥ N}, U_t = (φ(B_t)F_t,F_t)+b‖F_t‖². Since dB is complex with E|dB|² = 2dt, Itô's formula for t ≤ τ_r∧S_N gives dU = (martingale part)+2[𝓛(B_t;F_t,G_t)+b‖G_t‖²]dt, and the drift is ≥ 2c(m_μ(B_t)F_t,F_t)dt. The integrand of the martingale part is bounded by C_{N,r}(1+‖G_t‖), which is in L²(dt dP) on [0,τ]; so the martingale part has mean 0, and
 2cE∫_0^{τ_r∧S_N}(m_μ(B_t)F_t,F_t)dt ≤ E U_{τ_r∧S_N} ≤ b′E‖F_{τ_r∧S_N}‖² ≤ b′E‖F_τ‖²
(F is a martingale bounded in L²). Let N → ∞, r → 1. *General separable H.* Let P_n be increasing projections of finite rank, P_n → I strongly. P_nφP_n satisfies the inequality in (c) for the measure P_nμP_n on P_nH: P_n(∂φ)*(∂φ)P_n ≥ (P_n∂φP_n)*(P_n∂φP_n). As P_nF ∈ 𝓜(P_nH), E∫_0^τ(m_μ(B_t)P_nF_t,P_nF_t)dt ≤ (b′/2c)E‖F_τ‖²; let n → ∞ (Fatou). For 0 ≤ φ ≤ I, b′/2c ≤ 1/c. (Measurability: z ↦ (m_μ(z)x,y) is Borel, and (m_μ(B_t)F_t,F_t) is a limit of finite sums in an orthonormal basis.)

**3.5. (d) ⇒ (a), C_a ≤ 8C_d.** Let f be a polynomial, F_t = f(B_{t∧τ}) = f(0)+∫_0^{t∧τ}f′(B_s)dB_s. Then (B,F) ∈ 𝓜(H), E‖F_τ‖² = ‖f‖², since B_τ is uniformly distributed on 𝕋. The Green function of ½Δ in 𝔻 with pole 0 gives E∫_0^τh(B_t)dt = ½∫_𝔻h log(1/|z|²)dA for Borel h ≥ 0. So ½∫(m_μf,f)log(1/|z|²)dA ≤ C_d‖f‖², and (2.2) gives ‖f‖_μ² ≤ 8C_d‖f‖².

---

## 4. Theorem 3, and (a) ⇒ (c)

**4.1. The number λ.** M(z)(1−|z|²)dA = μ_{7/8}(z)dλ. By Corollary 2.4 ∫(Mf,f)(1−|z|²)dA ≤ C_2C_a‖f‖², C_2 = C(7/8). So λ = 1/(2C_2C_a) is admissible (C_a > 0). From now on λ > 0 is any number with λ∫(Mf,f)(1−|z|²)dA ≤ ½‖f‖² on H²(H). Put
 [f,g] = ⟨f,g⟩_{H²}−λ∫(Mf,g)(1−|z|²)dA, ½‖f‖² ≤ [f,f] ≤ ‖f‖².

**4.2. Q and the kernel.** Let e_z: f ↦ f(z), and let * denote adjoints with respect to [·,·]. e_z = Σz^nc_n, c_n the coefficient functionals (norms ≤ √2), converges in norm. L(z) = e_ze_z* is real-analytic in operator norm. (L(z)x,x) = sup{|(f(z),x)|²: [f,f] ≤ 1} lies between (1−|z|²)^{−1}‖x‖² and 2(1−|z|²)^{−1}‖x‖². The minimum of [f,f] over f(z) = x is (L(z)^{−1}x,x). So Q(z) = (1−|z|²)^{−1}L(z)^{−1}, ½I ≤ Q ≤ I, and Q is real-analytic.

**4.3. Notation.** Θ(Q) = ∂∂̄Q−(∂̄Q)Q^{−1}(∂Q). From ∂L^{−1} = −L^{−1}(∂L)L^{−1} one computes Θ(L^{−1}) = −L^{−1}[∂∂̄L−(∂L)L^{−1}(∂̄L)]L^{−1}, and Θ(e^ψh) = e^ψ[Θ(h)+(∂∂̄ψ)h] for real scalar ψ. With ψ = −log(1−|z|²), ∂∂̄ψ = (1−|z|²)^{−2}:
 (4.1) Θ(Q) = (1−|z|²)^{−1}L^{−1}{(1−|z|²)^{−2}L−[∂∂̄L−(∂L)L^{−1}(∂̄L)]}L^{−1}.

**4.4. The point z = 0.** L(0) = c_0c_0*, ∂L(0) = c_1c_0*, ∂̄L(0) = c_0c_1*, ∂∂̄L(0) = c_1c_1*. c_0*(c_0c_0*)^{−1}c_0 is the [·,·]-orthogonal projection onto (ker c_0)^⊥. So ∂∂̄L−(∂L)L^{−1}(∂̄L) = (c_1|_{ker c_0})(c_1|_{ker c_0})* at 0, and ker c_0 = zH²(H), c_1(zg) = g(0). Its inverse is R_1, and L(0)^{−1} = Q(0) = R_0, where
 (R_0x,x) = min{[g,g]: g(0) = x}, (R_1x,x) = min{[zg,zg]: g(0) = x}.
Since [zg,zg] = ‖g‖²−λ∫|w|²(Mg,g)(1−|w|²)dA = [g,g]+λ∫(1−|w|²)²(M(w)g(w),g(w))dA, we get: if B_0 ≥ 0 satisfies (B_0x,x) ≤ ∫(1−|w|²)²(Mg,g)dA for all g ∈ H²(H) with g(0) = x, then R_1 ≥ R_0+λB_0. Moreover R_1 ≤ I (take g = x), R_0 ≥ ½I. So X = λR_0^{−1/2}B_0R_0^{−1/2} satisfies 0 ≤ X ≤ R_0^{−1/2}(R_1−R_0)R_0^{−1/2} ≤ I, and (I+X)^{−1} ≤ I−½X. By (4.1) at 0
 (4.2) Θ(Q)(0) = R_0(R_0^{−1}−R_1^{−1})R_0 ≥ R_0(R_0^{−1}−(R_0+λB_0)^{−1})R_0 = R_0^{1/2}(I−(I+X)^{−1})R_0^{1/2} ≥ ½λB_0.
If M(w) ≥ M_0 for |w| < 2/3, M_0 ≥ 0 a constant operator, then B_0 = cM_0, c = ∫_{|w|<2/3}(1−|w|²)²dA, is allowed, because ‖M_0^{1/2}g‖² is subharmonic and (1−|w|²)² is radial.

**4.5. General z_0.** Let φ(u) = (u+z_0)/(1+z̄_0u). U: f ↦ (φ′)^{1/2}(f∘φ) is unitary on H²(H), and with 1−|φ(u)|² = |φ′(u)|(1−|u|²), λ∫(Mf,f)(1−|z|²)dA = λ∫(M^φUf,Uf)(1−|u|²)dA, M^φ(u) = |φ′(u)|²M(φ(u)). f(φ(u)) = x is equivalent to (Uf)(u) = φ′(u)^{1/2}x; so the operator function Q^φ belonging to M^φ is Q∘φ, and Θ(Q^φ)(0) = |φ′(0)|²Θ(Q)(z_0), φ′(0) = 1−|z_0|². For |u| < 2/3, D(z_0) ⊂ {v: ρ(φ(u),v) < 7/8}, because (2/3+1/2)/(1+1/3) = 7/8; so
 M^φ(u) = |φ′(u)|²(1−|φ(u)|²)^{−3}μ_{7/8}(φ(u)) ≥ |φ′(u)|^{−1}μ(D(z_0)) ≥ (1/9)(1−|z_0|²)^{−1}μ(D(z_0)) = (1/9)(1−|z_0|²)²m_μ(z_0),
since |φ′(u)| = (1−|z_0|²)|1+z̄_0u|^{−2} ≤ 9(1−|z_0|²). So (4.2) for M^φ gives (1−|z_0|²)²Θ(Q)(z_0) ≥ ½λ(c/9)(1−|z_0|²)²m_μ(z_0), i.e. Θ(Q) ≥ c_0λm_μ with c_0 = c/18. **This proves Theorem 3.** ∎

**4.6. (a) ⇒ (c), C_c ≤ C·C_a.** 0 ≤ Q ≤ I gives Q^{−1} ≥ I, so (∂̄Q)Q^{−1}(∂Q) ≥ (∂Q)*(∂Q) (∂̄Q = (∂Q)*), and φ = Q satisfies (c) with the constant c_0λ = c_0/(2C_2C_a). ∎

---

## 5. The extremal problem: Theorem 2 and (a) ⇒ (b)

**5.1. Setting.** Let H = C^n, I a finite set, and σ_i (i ∈ I) finite positive Borel measures ≠ 0 with compact supports in 𝔻 ("cells"). For N = (N_i)_{i∈I}, N_i ∈ M_n, N_i ≥ 0, let 𝓙_N be the operator on H²(C^n) with ⟨𝓙_Nf,g⟩ = Σ_i∫(N_if,g)dσ_i. It is positive and compact (restriction to a compact subset of 𝔻 is compact). N is *admissible* if 𝓙_N ≤ I. Put
 b_a(z) = (z−a)/(1−āz), h_a(z) = (1−|a|²)^{1/2}/(1−āz); on 𝕋: |b_a| = 1, |h_a(ζ)|² = P_a(ζ), the Poisson kernel.
*Property (★)_γ of a pair (i,z), i ∈ I, z ∈ 𝔻, γ > 0:* for all M ∈ M_n, M ≥ 0, and all analytic p, q: 𝔻 → C^n
 ∫‖M^{1/2}[(b_ah_a)′(z)p(a)+(b_ah_a)(z)q(a)]‖²dσ_i(a) ≥ γ(1−|z|²)^{−2}(Mp(z),p(z)).

**Lemma 5.1.** (i) If σ_i = (1−|z_i|²)δ_{z_i}, then (i,z_i) has (★)_1. (ii) Let 0 < δ < ½, a_i ∈ 𝔻, dσ_i(a) = (1−|a|²)^{−1}1_{{ρ(a,a_i)<2δ}}dA(a). Then (i,z) has (★)_γ with γ = δ²(1−δ²)² for every z with ρ(z,a_i) < δ.
*Proof.* (i) For a = z = z_i: b_a(z) = 0, (b_ah_a)′(z) = (1−|z|²)^{−3/2}. (ii) The disc {ρ(a,z) < δ} lies in {ρ(a,a_i) < 2δ}. Parametrize it by a = (ξ+z)/(1+z̄ξ), |ξ| < δ. Then 1−āz = (1−|z|²)/(1+zξ̄), z−a = −ξ(1−|z|²)/(1+z̄ξ), and a computation gives, with κ = h_a(z)(1+zξ̄)/(1+z̄ξ), |κ|² = |h_a(z)|² = (1−|ξ|²)/(1−|z|²),
 (b_ah_a)(z) = −κξ, (b_ah_a)′(z) = h_a(z)(1−āz)^{−1}(1+2āb_a(z)) = κ(1−|z|²)^{−1}(1−2|ξ|²−z̄ξ),
 dσ_i(a) = (1−|z|²)(1−|ξ|²)^{−1}|1+z̄ξ|^{−2}dA(ξ).
Put p̃(ξ) = M^{1/2}p(a)/((1−|z|²)(1+z̄ξ)), q̃(ξ) = z̄p̃(ξ)+M^{1/2}q(a)/(1+z̄ξ): analytic functions of ξ. The left side of (★) is at least
 ∫_{|ξ|<δ}‖(1−2|ξ|²)p̃(ξ)−ξq̃(ξ)‖²dA(ξ) ≥ δ^{−2}‖∫_{|ξ|<δ}[(1−2|ξ|²)p̃−ξq̃]dA‖² = δ^{−2}(δ²−δ⁴)²‖p̃(0)‖²,
because ξq̃(ξ) has mean 0 over the disc and 1−2|ξ|² is radial; and ‖p̃(0)‖² = (1−|z|²)^{−2}(Mp(z),p(z)). ∎

**Proposition 5.2 (extremal function).** Let T_i ∈ M_n, T_i ≥ 0 (i ∈ I), ε > 0. Add to I an index 0 with σ_0 = δ_0 (unit mass at the origin) and T_0 = εI_n; I_0 = I∪{0}. Let N* maximize Σ_{i∈I_0}Tr(N_iT_i) over all admissible families for I_0, and let τ be the maximum. Then there is F ∈ H²(M_n) with outer determinant and 𝓙_{N*}F = F (columnwise).
*Proof.* The set of admissible families is convex and compact (test 𝓙_N ≤ I on constants), so N* exists; τ ≥ εn > 0 since (I_n,0,…,0) is admissible. 𝓙 = 𝓙_{N*} has the largest eigenvalue 1, otherwise a multiple of N* would be better. Let E be the eigenspace {𝓙f = f}, dim E < ∞.
*Claim: {f(0): f ∈ E} = C^n.* Suppose a unit vector y is orthogonal to all f(0), f ∈ E. Let 𝓧 be the operator ⟨𝓧f,g⟩ = (f(0),y)(y,g(0)); 𝓧 = 0 on E. If θ < 1 is the norm of 𝓙 on E^⊥, then for a unit vector f = g+h, g ∈ E, h ∈ E^⊥, and t > 0: ⟨(𝓙+t𝓧)f,f⟩ ≤ ‖g‖²+θ‖h‖²+t‖h‖² ≤ 1 for t ≤ 1−θ (𝓧g = 0, ‖𝓧‖ ≤ 1). So N*+t(yy*,0,…,0) is admissible, and it has the value τ+tε > τ. Contradiction.
Let f_1, …, f_r be an orthonormal basis of E and F_1 = (f_1,…,f_r) ∈ H²(M_{n,r}). F_1(0) has rank n, so some n×n minor g of F_1 has g(0) ≠ 0; g is a sum of products of n functions of H², so log|g| ∈ L¹(𝕋). Let V = F_1F_1* ∈ L¹(𝕋;M_n). det V ≥ |g|² (Cauchy–Binet) and log⁺det V ∈ L¹, so log det V ∈ L¹(𝕋). The factorization theorem applied to V^T gives V^T = F_2*F_2 with F_2 ∈ H²(M_n) outer; for F = F_2^T we have V = FF* a.e. on 𝕋 and det F = det F_2 is an outer function (a square matrix function is outer iff its determinant is outer). Θ_1 = F^{−1}F_1 is analytic in 𝔻 with entries in the Smirnov class and Θ_1Θ_1* = I a.e. on 𝕋; so ‖Θ_1(z)‖ ≤ 1 and F_1(z)F_1(z)* ≤ F(z)F(z)* in 𝔻. With F^{(l)} the columns of F,
 Σ_l⟨𝓙F^{(l)},F^{(l)}⟩ = Σ_i∫Tr(N*_iFF*)dσ_i ≥ Σ_i∫Tr(N*_iF_1F_1*)dσ_i = Σ_l⟨𝓙f_l,f_l⟩ = Σ_l‖f_l‖² = ∫_𝕋Tr V dm = Σ_l‖F^{(l)}‖².
As 𝓙 ≤ I, ⟨(I−𝓙)F^{(l)},F^{(l)}⟩ = 0 and so 𝓙F^{(l)} = F^{(l)} for every l. ∎

**Proposition 5.3 (the function Ψ).** Let N be an admissible family for a finite set of cells, F ∈ H²(M_n) with outer determinant and 𝓙_NF = F. Then there are a Hilbert space 𝓗 and an analytic Ψ: 𝔻 → B(C^n,𝓗) with ‖Ψ(z)‖ ≤ 1 and (1−|z|²)²Ψ′(z)*Ψ′(z) ≥ γN_i for every pair (i,z) with property (★)_γ.
*Proof.* *Step 1.* For a.e. ζ ∈ 𝕋
 (5.1) F(ζ)*F(ζ) = Σ_i∫P_a(ζ)F(a)*N_iF(a)dσ_i(a).
Indeed for u, v ∈ C^n and k ≥ 0 the k-th Fourier coefficient of (Fu,Fv) is ⟨Fu,z^kFv⟩ = ⟨𝓙_NFu,z^kFv⟩ = Σ_i∫ā^k(N_iF(a)u,F(a)v)dσ_i(a), and P_a(ζ) = Σ_{k≥0}ā^kζ^k+Σ_{k≥1}a^kζ̄^k; for k < 0 exchange u and v.
*Step 2.* Let 𝓗 = ⊕_iL²(σ_i;C^n) and (G(z)u)_i(a) = h_a(z)N_i^{1/2}F(a)u. G is analytic in a neighbourhood of the closed disc, because the supports of the σ_i are compact in 𝔻, and by (5.1) ‖G(ζ)u‖ = ‖F(ζ)u‖ for all u, a.e. ζ. Let Θ(z) = G(z)F(z)^{−1} (det F has no zeros in 𝔻). For x ∈ C^n, y ∈ 𝓗, (Θ(z)x,y) = (G(z)(adj F(z))x,y)/det F(z) is in the Smirnov class and has boundary values of modulus ≤ ‖G(ζ)F(ζ)^{−1}x‖‖y‖ = ‖x‖‖y‖. So ‖Θ(z)‖ ≤ 1 in 𝔻.
*Step 3.* Let (Ψ(z)x)_i(a) = b_a(z)(Θ(z)x)_i(a). Ψ is analytic and ‖Ψ(z)x‖ ≤ ‖Θ(z)x‖ ≤ ‖x‖. As (Ψ(z′)x)_i(a) = (b_ah_a)(z′)N_i^{1/2}F(a)F(z′)^{−1}x, differentiation at z′ = z gives
 (Ψ′(z)x)_i(a) = N_i^{1/2}[(b_ah_a)′(z)p(a)+(b_ah_a)(z)q(a)], p(a) = F(a)F(z)^{−1}x, q(a) = F(a)(F^{−1})′(z)x.
p, q are analytic in a and p(z) = x. If (i,z) has (★)_γ, ‖Ψ′(z)x‖² ≥ γ(1−|z|²)^{−2}(N_ix,x). ∎

**Proposition 5.4 (separation).** Let N be admissible for I, and let Z be a finite set of pairs (i,z), i ∈ I, with property (★)_γ. Then there is k ∈ 𝒦(C^n) with (1−|z|²)²k_{11}(z) ≥ γN_i for all (i,z) ∈ Z.
*Proof.* Let 𝒞 be the image of 𝒦(C^n) under k ↦ ((1−|z|²)²k_{11}(z))_{(i,z)∈Z}; by Lemma 1.1 it is compact and convex. Let 𝒫 be the cone of families of positive semidefinite matrices. If the claim is false, (γN_i)_{(i,z)∈Z} is not in the closed convex set 𝒞−𝒫, and there are Hermitian T_{i,z} with
 γΣ_ZTr(N_iT_{i,z}) > sup_{k∈𝒦(C^n)}Σ_Z(1−|z|²)²Tr(k_{11}(z)T_{i,z})+sup_{P∈𝒫}(−Σ_ZTr(P_{i,z}T_{i,z})).
So T_{i,z} ≥ 0. Put T_i = Σ_{z:(i,z)∈Z}T_{i,z}. For ε > 0 take N*, F from Proposition 5.2 and Ψ from Proposition 5.3 (for the cells I_0 and N*), k = Ψ*Ψ. Then
 Σ_Z(1−|z|²)²Tr(k_{11}(z)T_{i,z}) ≥ γΣ_{i∈I}Tr(N*_iT_i) = γ(τ−εTr N*_0) ≥ γ(Σ_{i∈I}Tr(N_iT_i)−εn),
because (0,N) is admissible for I_0, and N*_0 ≤ I (test on constants). Let ε → 0: contradiction. ∎

**5.2. Proof of Theorem 2.** Let H be arbitrary. For a finite-dimensional subspace L ⊂ H and a finite set J of indices consider the cells σ_j = (1−|z_j|²)δ_{z_j} and N_j = P_LA_j|_L, j ∈ J. The hypothesis says that this family is admissible (polynomials are dense in H²(L)). By Lemma 5.1(i) and Proposition 5.4 with γ = 1 there is k^{L} ∈ 𝒦(L) with (1−|z_j|²)²k^L_{11}(z_j) ≥ P_LA_j|_L, j ∈ J. Extend it by k_{L,J}(z,w) = k^L(z,w)P_L ∈ 𝒦(H). By Lemma 1.1(ii) the net (k_{L,J}), directed by inclusion, has a cluster point k ∈ 𝒦(H), and (1−|z_j|²)²(k_{11}(z_j)x,x) ≥ (A_jx,x) for all j and x ∈ H, since this holds as soon as x ∈ L, j ∈ J. Write k = Ψ*Ψ by Lemma 1.1(i). ∎
(The constant 1 cannot be improved: for one point the hypothesis is A_1 ≤ I, and (1−|z|²)²Ψ′(z)*Ψ′(z) ≤ I for contractive Ψ by the Schwarz–Pick lemma.)

**5.3. Proof of (a) ⇒ (b), C_b ≤ C·C_a.** If C_a = 0, then μ = 0. Let C_a > 0, δ = 1/8, and let (a_i) be a maximal subset of 𝔻 with ρ(a_i,a_j) ≥ δ for i ≠ j. So every z ∈ 𝔻 has an index i(z) with ρ(z,a_{i(z)}) < δ, and each point of 𝔻 lies in at most C_3 of the sets Δ_i = {ρ(a,a_i) < 2δ} (the discs {ρ(·,a_i) < δ/2} are disjoint; compare λ-measures). Let dσ_i = (1−|a|²)^{−1}1_{Δ_i}dA,
 N_i = κ(1−|a_i|²)^{−1}μ{w: ρ(w,a_i) < 10/17}, κ > 0.
10/17 = (½+δ)/(1+½δ), so D(z) ⊂ {ρ(·,a_i) < 10/17} if ρ(z,a_i) < δ; and {ρ(·,a_i) < 10/17} ⊂ {ρ(·,a) < 7/8} for a ∈ Δ_i, because (10/17+1/4)/(1+(10/17)/4) = 57/78 < 7/8. For f ∈ H²(H), using (1.2) in Δ_i and Corollary 2.4,
 Σ_i∫(N_if,f)dσ_i ≤ (5/3)κΣ_i∫_{Δ_i}(μ_{7/8}(a)f(a),f(a))dλ(a) ≤ (5/3)κC_3C_2C_a‖f‖² = ‖f‖² for κ = 3/(5C_2C_3C_a).
Let L ⊂ H be a finite-dimensional subspace and Z ⊂ 𝔻 finite. The family (P_LN_i|_L), i ∈ {i(z): z ∈ Z}, is admissible, and by Lemma 5.1(ii) the pairs (i(z),z) have (★)_γ, γ = δ²(1−δ²)². Proposition 5.4 gives k^L ∈ 𝒦(L) with (1−|z|²)²k^L_{11}(z) ≥ γP_LN_{i(z)}|_L for z ∈ Z. As in 5.2 there is k ∈ 𝒦(H) with (1−|z|²)²k_{11}(z) ≥ γN_{i(z)} for **every** z ∈ 𝔻. By (1.2) N_{i(z)} ≥ κ(1−|a_{i(z)}|²)^{−1}μ(D(z)) ≥ κ((1−δ)/(1+δ))(1−|z|²)^{−1}μ(D(z)). Write k = Ψ_0*Ψ_0 and Ψ = (γκ(1−δ)/(1+δ))^{−1/2}Ψ_0. Then μ(D(z)) ≤ (1−|z|²)³Ψ′(z)*Ψ′(z) for all z ∈ 𝔻, and sup‖Ψ‖² ≤ C·C_a. ∎

---

## 6. Theorem 1: summary
(a) ⇒ (b): 5.3, C_b ≤ C·C_a. (b) ⇒ (c): 3.1, C_c ≤ 4C_b. (c) ⇒ (d): 3.4, C_d ≤ C_c. (d) ⇒ (a): 3.5, C_a ≤ 8C_d. So any two of the four constants are comparable with absolute constants; they vanish simultaneously, exactly for μ = 0. If (c) holds with a general bounded φ, 3.3 gives (a), and then 4.6 (or 5.3 and 3.1) gives a pair with 0 ≤ φ ≤ I; so C_c is an infimum over a nonempty set. (a) ⇔ (b) ⇔ (c) holds for every Hilbert space H. ∎

---

## 7. Secondary statements

**7.1. Corollary 4.** (i) Let μ̃(E) = μ{z: z̄ ∈ E}. For an antianalytic polynomial f(z) = g(z̄), ∫(dμf,f) = ∫(dμ̃g,g), and ‖f‖ = ‖g‖; μ̃(D(z)) = μ(D(z̄)), m_{μ̃}(z) = m_μ(z̄). Apply (a) ⇔ (b) ⇔ (c) to μ̃, with Ψ̃, φ̃, and put Ψ(z) = Ψ̃(z̄), φ(z) = φ̃(z̄). Then Ψ is antianalytic, (∂̄Ψ)(z) = Ψ̃′(z̄); and (∂φ̃)(z̄) = (∂̄φ)(z) = (∂φ(z))*, so (∂φ̃)*(∂φ̃) at z̄ equals (∂φ)(∂φ)* at z, and ∂∂̄φ(z) = (∂∂̄φ̃)(z̄). (ii) A harmonic polynomial is f = g+h, g analytic, h antianalytic, h(0) = 0, ‖f‖² = ‖g‖²+‖h‖². If both embeddings hold, ‖f‖_μ ≤ ‖g‖_μ+‖h‖_μ ≤ C^{1/2}(‖g‖+‖h‖). Conversely the class of harmonic polynomials contains all analytic and all antianalytic polynomials (a constant is allowed in the analytic part). ∎

**7.2. Corollary 5.** Let W(z) = (D^{1+α}φ)(z̄), an antianalytic B(H)-valued function, and μ(E) = ∫_EW*W(1−|z|²)dA. After z → z̄ the condition of the black box is ∫‖Wf‖²(1−|z|²)dA ≤ C‖f‖², i.e. (a) for μ. *If (a) holds*, let Ψ_0 be as in (b). For x ∈ H, ‖W(w)x‖² is subharmonic. So with w = φ_z(ξ), dA(ξ) ≤ dλ(w), and (1−|w|²)^{−1} ≤ 3(1−|z|²)^{−1} on D(z)
 ‖W(z)x‖² ≤ 4∫_{|ξ|<1/2}‖W(φ_z(ξ))x‖²dA(ξ) ≤ 4∫_{D(z)}‖W(w)x‖²(1−|w|²)^{−2}dA(w) ≤ 108(1−|z|²)^{−3}(μ(D(z))x,x) ≤ 108‖Ψ_0′(z)x‖².
Take Ψ = √108Ψ_0. *Conversely*, if ‖W(z)x‖ ≤ ‖Ψ′(z)x‖ and B = sup‖Ψ‖, then Ψ′f = (Ψf)′−Ψf′ and (1.3) give ∫‖Wf‖²(1−|z|²)dA ≤ ∫‖Ψ′f‖²log(1/|z|²)dA ≤ 2‖Ψf‖²+2B²‖f‖² ≤ 4B²‖f‖². ∎

**7.3. Proposition 6.** Let P(a,z) = (1−|a|²)/|1−āz|², so (1−|z|²)P(a,z) = 1−ρ(a,z)². If z = φ_w(ξ), then 1−āz = ((1−āw)+ξ(ā−w̄))/(1−w̄ξ), so P(a,z) and P(a,w) are comparable with constants depending only on R when ρ(z,w) ≤ R < 1.
*(ii) ⇒ (i).* Let ‖x‖ = 1, a ∈ 𝔻. Apply (1.3) (r → 1) to u = (φx,x)∘φ_a: ∂∂̄u ≥ |φ_a′|²(m_μx,x)∘φ_a, so after the substitution z = φ_a(ζ), ∫(m_μ(z)x,x)log(1/ρ(a,z)²)dA(z) ≤ 2sup‖φ‖. As log(1/ρ²) ≥ 1−ρ² = (1−|z|²)P(a,z), and λ(D(w)) = 1/3,
 ∫P(a,w)dμ_{x,x}(w) = 3∬_{ρ(z,w)<1/2}P(a,w)dλ(z)dμ_{x,x}(w) ≤ C∫P(a,z)(μ(D(z))x,x)dλ(z) = C∫P(a,z)(1−|z|²)(m_μ(z)x,x)dA(z) ≤ 2C sup‖φ‖.
*(i) ⇒ (ii).* Let 𝔦 be the supremum in (i). Let η ∈ C^∞([0,1]), 0 ≤ η ≤ 1, η = 1 on [0,1/4], η = 0 on [49/64,1], and M̃(z) = (1−|z|²)^{−3}∫η(ρ(z,w)²)dμ(w). By (1.1), ‖∫c dμ‖ ≤ sup|c|‖μ(K)‖ for scalar Borel c supported in a compact K; so differentiation under the integral sign shows M̃ ∈ C^∞(𝔻;B(H)) (operator norm). m_μ ≤ M̃ ≤ (1−|z|²)^{−3}μ_{7/8}. Let ‖x‖ = 1. Taking a = w in (i), (μ_{7/8}(w)x,x) ≤ C𝔦(1−|w|²), so (M̃(w)x,x) ≤ C𝔦(1−|w|²)^{−2}. By Fubini and the comparability of P,
 ∫(M̃(w)x,x)(1−ρ(z,w)²)dA(w) ≤ ∬_{ρ(w,v)<7/8}P(z,w)dλ(w)dμ_{x,x}(v) ≤ C∫P(z,v)dμ_{x,x}(v) ≤ C𝔦.
Define (φ(z)x,x) = −∫_𝔻log(1/ρ(z,w)²)(M̃(w)x,x)dA(w). For ρ(z,w) ≥ ½, log(1/ρ²) ≤ C(1−ρ²); on D(z) use the pointwise bound and ∫_{|ξ|<1/2}log(1/|ξ|²)dλ(ξ) < ∞. So −C𝔦I ≤ φ ≤ 0. *Regularity.* Let 0 < r < 1 and χ_1 ∈ C_c^∞(𝔻), 0 ≤ χ_1 ≤ 1, χ_1 = 1 for |w| ≤ r. For |z| < r, log ρ(z,w)² = log|z−w|²−log|1−w̄z|², and φ = φ_1+φ_2, where φ_1(z) = ∫log|z−w|²χ_1(w)M̃(w)dA(w) = ∫log|v|²(χ_1M̃)(z−v)dA(v) is C^∞ in operator norm with ∂∂̄φ_1 = χ_1M̃ = M̃ on |z| < r (∂∂̄log|z|² is the unit mass at 0 with respect to dA), and φ_2 is bounded on |z| ≤ r with (φ_2x,x) harmonic in |z| < r (an integral of harmonic functions, convergent by the bounds above). A bounded weakly harmonic operator function is the Poisson integral of its values on circles |z| = r′ < r, hence C^∞ in operator norm. So φ ∈ C^∞ and ∂∂̄φ = M̃ ≥ m_μ. ∎

---

## 8. Checks
- *Not trivial.* For dim H = 1, (a) is the Carleson condition. In general (c) contains (∂φ)*(∂φ) and the antianalytic version (∂φ)(∂φ)*: the two conditions differ for noncommuting values, as they must, because there are measures that embed analytic but not antianalytic functions. Without the quadratic term, (c) becomes the weaker condition of finite intensity (Proposition 6).
- *Point mass* μ = Aδ_0: C_a = ‖A‖, and Ψ(z) = (4/3)^{3/2}zA^{1/2} satisfies (b).
- *Dimension.* No constant depends on n: the only use of finite dimension is qualitative (compactness of 𝓙_N, factorization, separation).
- *Numerics* (not used in the proofs; scripts outside the repository). (1) Theorem 2, n = 2, 2–4 random points, random T_j: semidefinite programming for the maximum; the dual optimum gives F, which was square without zeros of det F in 𝔻; (5.1) holds with error ≤ 10^{−7}; sup‖Ψ‖ = 1.000000; the smallest eigenvalue of (1−|z_j|²)²Ψ′*Ψ′−A_j was ≥ −2·10^{−9}. (2) Lemma 5.1(ii), δ = 1/8: minimum over random p and optimized q of the ratio is 0.0151419, the bound is 0.0151405. (3) Theorem 3, n = 2, six random atoms, H² truncated at degree 160: the ratio of Θ(Q) to λm_μ was ≥ 0.79; moving the atoms by hyperbolic distance 0.6 changed C_a by factors between 0.9 and 1.6.
- *Remarks on the statements.* No correction is needed. In Theorem 3 the bound λ ≥ c/C_a presupposes C_a > 0. Separability of H is needed only for (d). In Corollaries 4 and 5, "C" in the embedding means "for some C".

## 9. Literature
(To be added; search not yet started at the time of this version.)
