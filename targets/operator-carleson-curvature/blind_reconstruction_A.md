Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): operator measures that embed analytic vector functions

Work of 21–22 December 2026 (Pacific time), started 23:33. Read in this target: only `blind_statements_A.md`. Complete proofs were on file at 23:48; at 23:58 the proof of (a) ⇒ (b) and of Theorem 2 was replaced by the shorter one below. All of Sections 1–8 was written before any literature search (Section 9).

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1: (a) ⇔ (b) ⇔ (c) ⇔ (d) | **VALID** (complete proof; (a), (b), (c) are equivalent for every H; separability is used only for (d)) | §§2–6 |
| Theorem 1: C_a, C_b, C_c, C_d comparable with absolute constants | **VALID** | §6 |
| Theorem 2 (discrete measures, constant 1) | **VALID**; the constant 1 is optimal | §5.4 |
| Theorem 3 (explicit solution Q) | **VALID** (the bound λ ≥ c/C_a presupposes C_a > 0; if C_a = 0, then μ = 0 and every λ is allowed) | §4 |
| Corollary 4 | **VALID** | §7.1 |
| Corollary 5 | **VALID**, given Rydhe's Theorem 1.4 | §7.2 |
| Proposition 6 | **VALID** | §7.3 |

**Route.**
1. (a) implies the embedding for the averaged measure μ{w: ρ(z,w) < R}(1−|z|²)^{−2}dA(z): points may be moved by bounded hyperbolic distances (§2).
2. (a) ⇒ (b) and Theorem 2 (§5): if ν is an embedding measure with norm ≤ θ < 1, let 𝓙 be the operator of the form ∫(dνf,g) on H²(H) and F(z)x = ((1−𝓙)^{−1}x)(z). Then F is outer (iteration as for the wandering subspace of an expansive shift), F(z)^{−1} is a contraction, and Ψ(z)x = b_a(z)h_a(z)F(a)F(z)^{−1}x ∈ L²(ν(a)) is a contractive analytic function; its derivative (for (a) ⇒ (b): together with the derivative of h_a(z)F(a)F(z)^{−1}x) is bounded below; b_a is the Blaschke factor and h_a the normalized Szegő kernel. No factorization theorem, no separation argument, no reduction to finite dimension.
3. (b) ⇒ (c): φ = Ψ*Ψ/(2 sup‖Ψ‖²). (c) ⇒ (d): Itô's formula. (d) ⇒ (a): F_t = f(B_t) (§3).
4. Theorem 3 (§4): Q^{−1} is a normalized reproducing kernel and the curvature term is a Schur complement.

C denotes absolute constants; C(R) depends only on R. "Polynomial" means analytic polynomial with coefficients in H.

---

## 1. Conventions and elementary facts

**1.1 The space L²(μ).** Let μ be a positive operator measure and K ⊂ 𝔻 compact. For a Borel partition (E_q) of K, Σ|μ_{x,y}(E_q)| ≤ Σ(μ(E_q)x,x)^{1/2}(μ(E_q)y,y)^{1/2}, so
 (1.1) |μ_{x,y}|(K) ≤ (μ(K)x,x)^{1/2}(μ(K)y,y)^{1/2}.
Let 𝓕 be the set of all g = Σ_{l≤L}c_ly_l with y_l ∈ H and scalar Borel functions c_l bounded on compact sets. For g, g′ ∈ 𝓕 and Borel E ⊂ K put ⟨g,g′⟩_E = Σ_{l,l′}∫_Ec_l c̄′_{l′}dμ_{y_l,y′_{l′}}. If the c_l, c′_l are constant on the sets E_q of a finite partition of E, this equals Σ_q(μ(E_q)g|_{E_q},g′|_{E_q}); by (1.1) and uniform approximation ⟨·,·⟩_E is a positive semidefinite form for all g, g′ ∈ 𝓕. So E ↦ ⟨g,g⟩_E is a positive measure, finite on compact sets; ‖g‖_μ² ∈ [0,∞] denotes its total mass. For polynomials ‖f‖_μ² = ∫(dμf,f). We use:
- (P1) for a scalar Borel function b, bounded on compact sets, ‖bg‖_μ² = ∫|b|²d⟨g,g⟩ ≤ sup|b|²‖g‖_μ²; functions with disjoint supports are orthogonal;
- (P2) the triangle inequality (on compact sets, then in the limit);
- (P3) if (S,s) is a finite measure space and g_ξ = Σ_lc_l(ξ,·)y_l with bounded measurable c_l on S×K, then ⟨∫g_ξds,∫g_ξds⟩_K ≤ s(S)∫⟨g_ξ,g_ξ⟩_Kds(ξ) (Fubini and Cauchy–Schwarz).

**1.2 Hyperbolic geometry.** φ_w(ξ) = (w−ξ)/(1−w̄ξ) is an involution of 𝔻, φ_w(0) = w, ρ(φ_w(ξ),φ_w(ξ′)) = ρ(ξ,ξ′). The measure dω(z) = (1−|z|²)^{−2}dA(z) is invariant under automorphisms. If b = φ_a(ξ), ρ = |ξ| = ρ(a,b), then a−b = ξ(1−|a|²)/(1−āξ) and 1−|b|² = (1−|a|²)(1−ρ²)/|1−āξ|², so
 (1.2) |a−b| ≤ ρ(1−|a|²)/(1−ρ), (1−ρ)/(1+ρ) ≤ (1−|b|²)/(1−|a|²) ≤ (1+ρ)/(1−ρ).
Also ρ(a,c) ≤ (ρ(a,b)+ρ(b,c))/(1+ρ(a,b)ρ(b,c)), and 1−ρ(a,z)² = (1−|a|²)(1−|z|²)/|1−āz|².

**1.3 Green's formula.** For u ∈ C²(𝔻), 0 < r < 1,
 (1.3) ∫_{|z|<r}∂∂̄u log(r²/|z|²)dA = ∫_𝕋u(rζ)dm−u(0).
(The mean A(s) of u over |z| = s satisfies A′(s) = (2/s)∫_{|z|<s}∂∂̄u dA.) In particular ∫_𝔻‖g′‖²log(1/|z|²)dA = ‖g‖²−‖g(0)‖² for g ∈ H²(H′).

**1.4 A compact set of kernels** (used only for the limit θ → 1 in Theorem 2). Let 𝒦(H) be the set of functions k: 𝔻×𝔻 → B(H) which are positive definite (Σ(k(z_i,z_j)x_i,x_j) ≥ 0), weakly analytic in the first and weakly antianalytic in the second variable, with k(z,z) ≤ I. Put k_{11}(z) = ∂_z∂_{w̄}k(z,w)|_{w=z}.

**Lemma 1.1.** (i) The elements of 𝒦(H) are exactly the functions k(z,w) = Ψ(w)*Ψ(z), Ψ: 𝔻 → B(H,H′) analytic, ‖Ψ(z)‖ ≤ 1, H′ a Hilbert space; and then k_{11} = Ψ′*Ψ′. (ii) 𝒦(H) is compact for pointwise weak convergence on 𝔻×𝔻, and k ↦ (k_{11}(z)x,y) is continuous on it.
*Proof.* (i) If Ψ is given, the statement is immediate. Let k ∈ 𝒦(H). Let H′ be the completion of the space of finitely supported H-valued functions on 𝔻 with the semi-inner product ⟨Σδ_{z_i}x_i,Σδ_{w_j}y_j⟩ = Σ(k(z_i,w_j)x_i,y_j), and Ψ(z)x = [δ_zx]. Then ‖Ψ(z)x‖² = (k(z,z)x,x) ≤ ‖x‖², Ψ(w)*Ψ(z) = k(z,w), and (Ψ(z)x,h′) is analytic for h′ in a dense subspace, hence, by uniform limits, for all h′. So Ψ is analytic. Differentiate (Ψ(z)x,Ψ(w)y) = (k(z,w)x,y). (ii) Positive definiteness gives |(k(z,w)x,y)| ≤ ‖x‖‖y‖, so 𝒦(H) is a subset of a product of compact discs. For fixed x, y the functions (z,w̄) ↦ (k(z,w)x,y) lie in the set of analytic functions on 𝔻² bounded by ‖x‖‖y‖; this set is compact for locally uniform convergence, which therefore coincides on it with the coarser Hausdorff topology of pointwise convergence. So pointwise limits of nets in 𝒦(H) are in 𝒦(H), and the derivatives converge. Tychonoff's theorem gives compactness. ∎

---

## 2. Moving the points

For 0 < R < 1 put μ_R(z) = μ{w: ρ(z,w) < R}. The function z ↦ (μ_R(z)x,x) is lower semicontinuous (Fatou). Note m_μ(z)(1−|z|²)dA = μ_{1/2}(z)dω.

**Lemma 2.1.** For polynomials f,
 (2.1) ∫_𝔻(μ_R(z)f(z),f(z))dω(z) = ∫_{|ξ|<R}‖f(φ_·(ξ))‖_μ²dω(ξ), where f(φ_·(ξ)) is the function w ↦ f(φ_w(ξ));
 (2.2) ‖f‖_μ² ≤ 4∫_𝔻(m_μf,f)(1−|z|²)dA.
*Proof.* (2.1): replace μ by its restriction to a compact set K, write f = Σz^jx_j, use Fubini for the measures μ_{x_j,x_k}, substitute z = φ_w(ξ), and let K ↑ 𝔻. (2.2): f∘φ_w is analytic, so f(w) = 4∫_{|ξ|<1/2}f(φ_w(ξ))dA(ξ). By (P3) with ds = 4dA, ‖f‖_μ² ≤ 4∫_{|ξ|<1/2}‖f(φ_·(ξ))‖_μ²dA(ξ) ≤ 4∫_{|ξ|<1/2}‖f(φ_·(ξ))‖_μ²dω(ξ); use (2.1) with R = ½. ∎

**Lemma 2.2.** Let ‖f‖_μ² ≤ C_a‖f‖² for all polynomials. There is an absolute C_1 ≥ 1 with
 ‖(1−|w|²)^kf^{(k)}(w)/k!‖_μ ≤ C_1^{k+1}C_a^{1/2}‖f‖ for all k ≥ 0 and all polynomials f.
*Proof.* k = 0 is the hypothesis. Let k ≥ 1, A_n = {1−2^{−n} ≤ |w| < 1−2^{−n−1}} (n ≥ 0), f = Σ_{j≥0}Δ_jf, where Δ_0f contains the frequencies 0, 1 and Δ_jf (j ≥ 1) those in [2^j,2^{j+1}). For j ≥ 1
 (Δ_jf)^{(k)}(w)/k! = w^{e}g(w), e = max(2^j−k,0), g(w) = Σ_{l≥k}(l choose k)f̂(l)w^{l−k−e} (l in the j-th block), ‖g‖ ≤ (2^{(j+1)k}/k!)‖Δ_jf‖,
since (l choose k) ≤ l^k/k!. On A_n, 1−|w|² ≤ 2·2^{−n} and |w|^e ≤ exp(−2^{−n−1}(2^j−k)) ≤ e^{k/2}exp(−2^{j−n}/2). By (P1) and the hypothesis for g, with s = j−n,
 (2.3) ‖1_{A_n}(1−|w|²)^k(Δ_jf)^{(k)}/k!‖_μ ≤ α_sC_a^{1/2}‖Δ_jf‖, α_s = 2(4√e)^k2^{sk}e^{−2^s/2}/k!.
For j = 0 the same holds with e = 0 (then 2^s ≤ 1 and 2e^{−2^s/2} ≥ 1). For fixed s ∈ Z the functions 1_{A_n}(1−|w|²)^k(Δ_{n+s}f)^{(k)}/k! (n ≥ 0, n+s ≥ 0) have disjoint supports, so the norm of their sum is ≤ α_sC_a^{1/2}(Σ_n‖Δ_{n+s}f‖²)^{1/2} ≤ α_sC_a^{1/2}‖f‖. Sum over s (on a compact set only finitely many s occur). Since 2^{sk}e^{−2^s/2}log 2 ≤ ∫_{2^s}^{2^{s+1}}x^{k−1}e^{−x/4}dx, we have Σ_s2^{sk}e^{−2^s/2} ≤ (log 2)^{−1}4^k(k−1)!, and Σ_sα_s ≤ 3(16√e)^k. ∎

**Lemma 2.3.** Let ‖f‖_μ² ≤ C_a‖f‖² for all polynomials, 0 < R < 1, and let a: 𝔻 → 𝔻 be a Borel map with ρ(a(w),w) ≤ R for all w. Then ‖f∘a‖_μ² ≤ C(R)C_a‖f‖² for all polynomials f.
*Proof.* For a Borel map a with sup ρ(a(w),w) < 1 let C(a) be the best constant in ‖f∘a‖_μ² ≤ C(a)‖f‖². The image measure μ_a(E) = μ(a^{−1}(E)) is a positive operator measure, and ‖g∘a‖_μ = ‖g‖_{μ_a} for g ∈ 𝓕. *Claim:* if a′ is a second such map and |a′(w)−a(w)| ≤ δ_0(1−|a(w)|²) for all w, δ_0 = 1/(2C_1), then C(a′) ≤ 4C_1²C(a). Indeed, by Taylor's formula (a finite sum) f(a′(w)) = Σ_kb(w)^kg_k(a(w)), g_k(z) = (1−|z|²)^kf^{(k)}(z)/k!, b = (a′−a)/(1−|a|²), |b| ≤ δ_0; and ‖b^k(g_k∘a)‖_μ ≤ δ_0^k‖g_k‖_{μ_a} ≤ δ_0^kC_1^{k+1}C(a)^{1/2}‖f‖ by Lemma 2.2 for μ_a. Sum over k. Now let a_t(w) = φ_w(tφ_w(a(w))), 0 ≤ t ≤ 1. Then a_0(w) = w, a_1 = a, ρ(a_t(w),w) ≤ R and ρ(a_t(w),a_{t′}(w)) ≤ |t−t′|R/(1−R²). By (1.2) there is a number q = q(R) such that the claim applies to each step a_{(j−1)/q} → a_{j/q}. So C(a) ≤ (4C_1²)^qC_a. ∎

**Corollary 2.4.** If ‖f‖_μ² ≤ C_a‖f‖² for all polynomials, then ∫_𝔻(μ_R(z)f(z),f(z))dω(z) ≤ C(R)C_a‖f‖² for all f ∈ H²(H), 0 < R < 1.
*Proof.* For polynomials: (2.1) and Lemma 2.3 for the maps w ↦ φ_w(ξ), ρ(φ_w(ξ),w) = |ξ| < R. For f ∈ H²(H) approximate by polynomials and use Fatou's lemma. ∎

---

## 3. The implications (b) ⇒ (c), (c) ⇒ (a), (c) ⇒ (d), (d) ⇒ (a)

**3.1. (b) ⇒ (c), C_c ≤ 4C_b.** Let B = sup‖Ψ(z)‖. If B = 0, then m_μ = 0; take φ = 0 and any c. Otherwise put φ = Ψ*Ψ/(2B²), so 0 ≤ φ ≤ ½I. Since Ψ is analytic, ∂(Ψ*Ψ) = Ψ*Ψ′, ∂∂̄(Ψ*Ψ) = Ψ′*Ψ′, and
 ∂∂̄φ−(∂φ)*(∂φ) = (2B²)^{−1}Ψ′*Ψ′−(4B⁴)^{−1}Ψ′*ΨΨ*Ψ′ ≥ (4B²)^{−1}Ψ′*Ψ′ ≥ (4B²)^{−1}m_μ.

**3.2. An identity.** Let φ ∈ C²(𝔻;B(H)) be self-adjoint, F_0, G_0 ∈ H, z ∈ 𝔻. The coefficient of |s|² in the expansion of (φ(z+s)(F_0+sG_0),F_0+sG_0) at s = 0 is
 𝓛(z;F_0,G_0) = (∂∂̄φF_0,F_0)+2Re(∂φF_0,G_0)+(φG_0,G_0) (at z),
because (∂̄φG_0,F_0) = (G_0,∂φF_0). If ∂∂̄φ ≥ (∂φ)*(∂φ)+c m_μ, then ‖∂φF_0‖²+2Re(∂φF_0,G_0) ≥ −‖G_0‖² gives
 (3.1) 𝓛(z;F_0,G_0) ≥ c(m_μ(z)F_0,F_0)−((I−φ(z))G_0,G_0).
Let b ≥ 0 be such that I−φ ≤ bI and φ+bI ≥ 0 (b = 1 if 0 ≤ φ ≤ I; b = 1+sup‖φ‖ always works), and b′ = sup‖φ+bI‖ (≤ 2 if 0 ≤ φ ≤ I).

**3.3. (c) ⇒ (a).** For a polynomial f let u = (φf,f)+b‖f‖². By 3.2 with F_0 = f(z), G_0 = f′(z), ∂∂̄u = 𝓛(z;f,f′)+b‖f′‖² ≥ c(m_μf,f), and 0 ≤ u ≤ b′‖f(z)‖². (1.3) gives c∫_{|z|<r}(m_μf,f)log(r²/|z|²)dA ≤ b′‖f‖². Let r → 1 and use log(1/|z|²) ≥ 1−|z|² and (2.2): ∫(dμf,f) ≤ (4b′/c)‖f‖². (This works for every H.)

**3.4. (c) ⇒ (d), C_d ≤ C_c.** *dim H < ∞.* Let (B,F) ∈ 𝓜(H), r < 1, τ_r = inf{t: |B_t| = r}, S_N = inf{t: ‖F_t‖ ≥ N}, U_t = (φ(B_t)F_t,F_t)+b‖F_t‖². Since dB is complex with dB dB = 0, dB dB̄ = 2dt, Itô's formula for t ≤ τ_r∧S_N gives dU = (martingale part)+2[𝓛(B_t;F_t,G_t)+b‖G_t‖²]dt, and the drift is ≥ 2c(m_μ(B_t)F_t,F_t)dt. The integrand of the martingale part is bounded by C_{N,r}(1+‖G_t‖), which is in L²(dt dP) on [0,τ]; so the martingale part has mean 0, and
 2cE∫_0^{τ_r∧S_N}(m_μ(B_t)F_t,F_t)dt ≤ E U_{τ_r∧S_N} ≤ b′E‖F_{τ_r∧S_N}‖² ≤ b′E‖F_τ‖²
(F is a martingale bounded in L²). Let N → ∞, r → 1. *General separable H.* Let P_n be increasing projections of finite rank, P_n → I strongly. P_nφP_n satisfies the inequality in (c) for the measure P_nμP_n on P_nH, because P_n(∂φ)*(∂φ)P_n ≥ (P_n∂φP_n)*(P_n∂φP_n). As P_nF ∈ 𝓜(P_nH), E∫_0^τ(m_μ(B_t)P_nF_t,P_nF_t)dt ≤ (b′/2c)E‖F_τ‖²; let n → ∞ (Fatou). For 0 ≤ φ ≤ I, b′/2c ≤ 1/c. (Measurability: z ↦ (m_μ(z)x,y) is Borel, and (m_μ(B_t)F_t,F_t) is a limit of finite sums in an orthonormal basis.)

**3.5. (d) ⇒ (a), C_a ≤ 8C_d.** Let f be a polynomial, F_t = f(B_{t∧τ}) = f(0)+∫_0^{t∧τ}f′(B_s)dB_s. Then (B,F) ∈ 𝓜(H), and E‖F_τ‖² = ‖f‖² since B_τ is uniformly distributed on 𝕋. The Green function of ½Δ in 𝔻 with pole 0 gives E∫_0^τh(B_t)dt = ½∫_𝔻h log(1/|z|²)dA for Borel h ≥ 0. So ½∫(m_μf,f)log(1/|z|²)dA ≤ C_d‖f‖², and (2.2) gives ‖f‖_μ² ≤ 8C_d‖f‖².

---

## 4. Theorem 3, and (a) ⇒ (c)

**4.1. The number λ.** M(z)(1−|z|²)dA = μ_{7/8}(z)dω. By Corollary 2.4 ∫(Mf,f)(1−|z|²)dA ≤ C_2C_a‖f‖² on H²(H), C_2 = C(7/8). So λ = 1/(2C_2C_a) is admissible (C_a > 0). From now on in this section λ > 0 is any number with λ∫(Mf,f)(1−|z|²)dA ≤ ½‖f‖² on H²(H). Put
 [f,g] = ⟨f,g⟩_{H²}−λ∫(Mf,g)(1−|z|²)dA, ½‖f‖² ≤ [f,f] ≤ ‖f‖².

**4.2. Q and the kernel.** Let e_z: f ↦ f(z), and let * denote adjoints with respect to [·,·]. e_z = Σz^nc_n, c_n the coefficient functionals (norms ≤ √2), converges in norm. L(z) = e_ze_z* is real-analytic in operator norm. (L(z)x,x) = sup{|(f(z),x)|²: [f,f] ≤ 1} lies between (1−|z|²)^{−1}‖x‖² and 2(1−|z|²)^{−1}‖x‖². The minimum of [f,f] over f(z) = x is (L(z)^{−1}x,x). So Q(z) = (1−|z|²)^{−1}L(z)^{−1}, ½I ≤ Q ≤ I, and Q is real-analytic.

**4.3. Notation.** Θ(Q) = ∂∂̄Q−(∂̄Q)Q^{−1}(∂Q). From ∂L^{−1} = −L^{−1}(∂L)L^{−1} one computes Θ(L^{−1}) = −L^{−1}[∂∂̄L−(∂L)L^{−1}(∂̄L)]L^{−1}, and Θ(e^ψh) = e^ψ[Θ(h)+(∂∂̄ψ)h] for real scalar ψ. With ψ = −log(1−|z|²), ∂∂̄ψ = (1−|z|²)^{−2}:
 (4.1) Θ(Q) = (1−|z|²)^{−1}L^{−1}{(1−|z|²)^{−2}L−[∂∂̄L−(∂L)L^{−1}(∂̄L)]}L^{−1}.

**4.4. The point z = 0.** L(0) = c_0c_0*, ∂L(0) = c_1c_0*, ∂̄L(0) = c_0c_1*, ∂∂̄L(0) = c_1c_1*. c_0*(c_0c_0*)^{−1}c_0 is the [·,·]-orthogonal projection onto (ker c_0)^⊥. So ∂∂̄L−(∂L)L^{−1}(∂̄L) = (c_1|_{ker c_0})(c_1|_{ker c_0})* at 0, and ker c_0 = zH²(H), c_1(zg) = g(0). Its inverse is R_1, and L(0)^{−1} = Q(0) = R_0, where
 (R_0x,x) = min{[g,g]: g(0) = x}, (R_1x,x) = min{[zg,zg]: g(0) = x}.
Since [zg,zg] = ‖g‖²−λ∫|w|²(Mg,g)(1−|w|²)dA = [g,g]+λ∫(1−|w|²)²(M(w)g(w),g(w))dA, we get: if a bounded B_0 ≥ 0 satisfies (B_0x,x) ≤ ∫(1−|w|²)²(Mg,g)dA for all g ∈ H²(H) with g(0) = x, then R_1 ≥ R_0+λB_0. Moreover R_1 ≤ I (take g = x) and R_0 ≥ ½I. So X = λR_0^{−1/2}B_0R_0^{−1/2} satisfies 0 ≤ X ≤ R_0^{−1/2}(R_1−R_0)R_0^{−1/2} ≤ R_0^{−1}−I ≤ I, and (I+X)^{−1} ≤ I−½X. By (4.1) at 0
 (4.2) Θ(Q)(0) = R_0(R_0^{−1}−R_1^{−1})R_0 ≥ R_0(R_0^{−1}−(R_0+λB_0)^{−1})R_0 = R_0^{1/2}(I−(I+X)^{−1})R_0^{1/2} ≥ ½λB_0.
If M(w) ≥ M_0 for |w| < 2/3, M_0 ≥ 0 a constant operator, then B_0 = c_3M_0, c_3 = ∫_{|w|<2/3}(1−|w|²)²dA, is allowed, because ‖M_0^{1/2}g‖² is subharmonic and (1−|w|²)² is radial.

**4.5. General z_0.** Let φ(u) = (u+z_0)/(1+z̄_0u). U: f ↦ (φ′)^{1/2}(f∘φ) is unitary on H²(H), and with 1−|φ(u)|² = |φ′(u)|(1−|u|²), λ∫(Mf,f)(1−|z|²)dA = λ∫(M^φUf,Uf)(1−|u|²)dA, M^φ(u) = |φ′(u)|²M(φ(u)). f(φ(u)) = x is equivalent to (Uf)(u) = φ′(u)^{1/2}x; so the operator function Q^φ belonging to M^φ is Q∘φ, and Θ(Q^φ)(0) = |φ′(0)|²Θ(Q)(z_0), φ′(0) = 1−|z_0|². For |u| < 2/3 we have D(z_0) ⊂ {v: ρ(φ(u),v) < 7/8}, because (2/3+1/2)/(1+1/3) = 7/8; so
 M^φ(u) = |φ′(u)|²(1−|φ(u)|²)^{−3}μ_{7/8}(φ(u)) ≥ |φ′(u)|^{−1}μ(D(z_0)) ≥ (1/9)(1−|z_0|²)^{−1}μ(D(z_0)) = (1/9)(1−|z_0|²)²m_μ(z_0),
since |φ′(u)| = (1−|z_0|²)|1+z̄_0u|^{−2} ≤ 9(1−|z_0|²). So (4.2) for M^φ gives (1−|z_0|²)²Θ(Q)(z_0) ≥ ½λ(c_3/9)(1−|z_0|²)²m_μ(z_0), i.e. Θ(Q) ≥ c_0λm_μ with c_0 = c_3/18. **This proves Theorem 3.** ∎

**4.6. (a) ⇒ (c), C_c ≤ C·C_a.** 0 ≤ Q ≤ I gives Q^{−1} ≥ I, so (∂̄Q)Q^{−1}(∂Q) ≥ (∂Q)*(∂Q) (as ∂̄Q = (∂Q)*), and φ = Q satisfies (c) with the constant c_0λ = c_0/(2C_2C_a). ∎

---

## 5. The main construction: (a) ⇒ (b) and Theorem 2

Notation: b_a(z) = (z−a)/(1−āz), h_a(z) = (1−|a|²)^{1/2}/(1−āz) for a, z ∈ 𝔻. Then
 (5.1) |b_a(z)| = ρ(a,z), |b_a′(z)| = (1−ρ(a,z)²)/(1−|z|²), |h_a(z)|² = (1−ρ(a,z)²)/(1−|z|²).

**5.1. Setting.** H is any Hilbert space, σ a σ-finite positive Borel measure on 𝔻, N(a) ∈ B(H), N(a) ≥ 0 (a ∈ 𝔻), a ↦ (N(a)x,y) Borel, and for some θ < 1
 (5.2) ∫(N(a)f(a),f(a))dσ(a) ≤ θ‖f‖² for all f ∈ H²(H).
(It is enough to know this for polynomials: Fatou. Measurability: the values of f lie in a separable subspace.) Let 𝓗_N be the Hilbert space completion of the space of functions g = Σ_{l≤m}c_lf_l, f_l ∈ H²(H), c_l bounded scalar Borel functions, with the semi-inner product ∫(Ng,g′)dσ (null functions are divided out). Multiplication by a bounded scalar Borel function c acts on 𝓗_N with norm ≤ sup|c|.
Let 𝓙 be the operator on H²(H) with ⟨𝓙f,g⟩ = ∫(Nf,g)dσ, so 0 ≤ 𝓙 ≤ θ; [f,g] = ⟨(1−𝓙)f,g⟩, so (1−θ)‖f‖² ≤ [f,f] ≤ ‖f‖². Identify x ∈ H with the constant function x and define
 F(z)x = ((1−𝓙)^{−1}x)(z), z ∈ 𝔻.
F is a B(H)-valued analytic function, Fx ∈ H²(H) for x ∈ H, and
 (5.3) [f,Fx] = ⟨f,x⟩ = (f(0),x) for f ∈ H²(H).
In particular (F(0)x,y) = [Fx,Fy], and (F(0)x,x) = ⟨(1−𝓙)^{−1}x,x⟩ ≥ ‖x‖², i.e. F(0) ≥ I.

**Lemma 5.1 (F is outer).** The functions Σ_{k<n}z^kFx_k (n ≥ 1, x_k ∈ H) are dense in H²(H).
*Proof.* Let f ∈ H²(H), f_0 = f. Given f_k ∈ H²(H) put p_k = F F(0)^{−1}f_k(0) and f_k = p_k+zf_{k+1}, f_{k+1} ∈ H²(H). By (5.3) [zf_{k+1},p_k] = 0, so [zf_{k+1},zf_{k+1}] ≤ [f_k,f_k]. Let d_k = ∫(1−|a|²)(Nf_k,f_k)dσ ≥ 0. Then
 [zf_k,zf_k] = ‖f_k‖²−∫|a|²(Nf_k,f_k)dσ = [f_k,f_k]+d_k, so [f_k,f_k]+d_k ≤ [f_{k−1},f_{k−1}] (k ≥ 1).
Hence [f_n,f_n] ≤ [f,f] and Σ_{k≥1}d_k ≤ [f,f], so lim inf nd_n = 0. As 1−t^n ≤ n(1−t) for 0 ≤ t ≤ 1,
 [z^nf_n,z^nf_n] = [f_n,f_n]+∫(1−|a|^{2n})(Nf_n,f_n)dσ ≤ [f,f]+nd_n.
So z^nf_n is bounded in H²(H) along a subsequence, and there it converges weakly to 0, because its first n Taylor coefficients vanish. Since f−z^nf_n = Σ_{k<n}z^kp_k, f is a weak limit of functions of the stated form; the weak and the norm closure of a linear subspace coincide. ∎

**Lemma 5.2.** For x ∈ H, z ∈ 𝔻 let G(z)x = (F(0)^{1/2}x, h_·(z)Fx) ∈ H⊕𝓗_N; the second component is the function a ↦ h_a(z)F(a)x. There is an analytic function Θ: 𝔻 → B(H,H⊕𝓗_N) with ‖Θ(z)‖ ≤ 1 and Θ(z)F(z) = G(z). Moreover F(z) is invertible and ‖F(z)^{−1}‖ ≤ 1 for every z ∈ 𝔻.
*Proof.* Let 𝓗 = H⊕𝓗_N. Since h_a(z) = Σ_jz^jā^j(1−|a|²)^{1/2}, Gx is an analytic 𝓗-valued function with the Taylor coefficients (δ_{j0}F(0)^{1/2}x, ā^j(1−|a|²)^{1/2}F(a)x). For k ≥ 0, summing Σ_j|a|^{2j}(1−|a|²) = 1,
 ⟨z^kGx,Gy⟩_{H²(𝓗)} = δ_{k0}(F(0)x,y)+∫a^k(N(a)F(a)x,F(a)y)dσ(a),
and by the definition of [·,·] and (5.3)
 ⟨z^kFx,Fy⟩_{H²(H)} = [z^kFx,Fy]+∫a^k(NFx,Fy)dσ = δ_{k0}(F(0)x,y)+∫a^k(NFx,Fy)dσ.
So these inner products agree, and ‖Σ_{k<n}z^kFx_k‖ = ‖Σ_{k<n}z^kGx_k‖. By Lemma 5.1 there is an isometry V: H²(H) → H²(𝓗) with VFx = Gx, Vz = zV. Let Θ(z)x = (Vx)(z). Then (Vf)(z) = Θ(z)f(z) for polynomials and, by continuity of the evaluations, for all f ∈ H²(H); in particular ΘF = G. For w ∈ 𝔻, y ∈ 𝓗, k_w(z) = (1−w̄z)^{−1}: ⟨f,V*(k_wy)⟩ = ((Vf)(w),y) = (f(w),Θ(w)*y) = ⟨f,k_wΘ(w)*y⟩, so V*(k_wy) = k_wΘ(w)*y and ‖Θ(w)*y‖ ≤ ‖y‖.
F(z)H is dense in H: by Lemma 5.1 the constant function y ∈ H is a limit in H²(H) of functions Σz^kFx_k, whose values at z belong to F(z)H. Finally ‖F(z)x‖ ≥ ‖Θ(z)F(z)x‖ = ‖G(z)x‖ ≥ (F(0)x,x)^{1/2} ≥ ‖x‖. So F(z) is bounded below with dense range. ∎

**5.2. The function Ψ.** Let Θ_N(z) ∈ B(H,𝓗_N) be the second component of Θ(z), and B(z) the multiplication by a ↦ b_a(z) on 𝓗_N. Explicitly
 (5.4) (Θ_N(z)x)(a) = h_a(z)F(a)F(z)^{−1}x, (B(z)Θ_N(z)x)(a) = b_a(z)h_a(z)F(a)F(z)^{−1}x.
Θ_N and B are analytic (b_a(z) has a power series in z with coefficients of modulus ≤ 1) and contractive in 𝔻.

**Proposition 5.3.** Let Ψ_1 = 2^{−1/2}(Θ_N,BΘ_N): 𝔻 → B(H,𝓗_N⊕𝓗_N). Then Ψ_1 is analytic, ‖Ψ_1(z)‖ ≤ 1, and for z ∈ 𝔻, x ∈ H
 (5.5) (1−|z|²)³‖Ψ_1′(z)x‖² ≥ ¼∫(1−ρ(a,z)²)³(N(a)p(a),p(a))dσ(a), p(a) = F(a)F(z)^{−1}x; p is analytic and p(z) = x.
*Proof.* B′Θ_Nx = (BΘ_N)′x−BΘ_N′x, so ‖B′(z)Θ_N(z)x‖² ≤ 2‖(BΘ_N)′(z)x‖²+2‖Θ_N′(z)x‖² = 4‖Ψ_1′(z)x‖². By (5.4) and (5.1), ‖B′(z)Θ_N(z)x‖² = ∫|b_a′(z)|²|h_a(z)|²(N(a)p(a),p(a))dσ(a) = (1−|z|²)^{−3}∫(1−ρ(a,z)²)³(Np,p)dσ. ∎

**5.3. Proof of (a) ⇒ (b), C_b ≤ C·C_a.** If C_a = 0, then μ = 0. Let C_a > 0, λ = 1/(2C_2C_a) as in 4.1, σ = A, N(a) = λ(1−|a|²)M(a), so N(a)dA(a) = λμ_{7/8}(a)dω(a), and (5.2) holds with θ = ½ by 4.1. Let z ∈ 𝔻. If ρ(a,z) < 2/3, then μ_{7/8}(a) ≥ μ(D(z)), as in 4.5. By (5.5), with a = φ_z(ξ), and since ξ ↦ ‖μ(D(z))^{1/2}p(φ_z(ξ))‖² is subharmonic with the value (μ(D(z))x,x) at ξ = 0,
 (1−|z|²)³‖Ψ_1′(z)x‖² ≥ (λ/4)∫_{|ξ|<2/3}(1−|ξ|²)(μ(D(z))p(φ_z(ξ)),p(φ_z(ξ)))dA(ξ) ≥ (λ/4)(28/81)(μ(D(z))x,x).
So Ψ = (81/(7λ))^{1/2}Ψ_1 satisfies μ(D(z)) ≤ (1−|z|²)³Ψ′(z)*Ψ′(z) for every z ∈ 𝔻, and sup‖Ψ‖² ≤ 81/(7λ) = (162/7)C_2C_a. ∎

**5.4. Proof of Theorem 2.** Let 0 < θ < 1, σ = Σ_jδ_{z_j}, N(z_j) = θ(1−|z_j|²)A_j. (5.2) is the hypothesis times θ. Let Ψ_θ = BΘ_N; ‖Ψ_θ(z)‖ ≤ 1. As b_{z_j}(z_j) = 0, the component of Ψ_θ′(z_j)x at the atom a = z_j is b_a′(a)h_a(a)F(a)F(a)^{−1}x = (1−|z_j|²)^{−3/2}x. So
 ‖Ψ_θ′(z_j)x‖² ≥ (1−|z_j|²)^{−3}(N(z_j)x,x) = θ(1−|z_j|²)^{−2}(A_jx,x) for all j and x ∈ H.
The kernels Ψ_θ(w)*Ψ_θ(z) lie in 𝒦(H). By Lemma 1.1(ii) they have a cluster point k ∈ 𝒦(H) as θ → 1, and (1−|z_j|²)²(k_{11}(z_j)x,x) ≥ (A_jx,x) for all j, x. By Lemma 1.1(i) k = Ψ(w)*Ψ(z) with a contractive analytic Ψ, and k_{11} = Ψ′*Ψ′. ∎
*Optimality.* For one point the hypothesis says A_1 ≤ I, and (1−|z|²)²Ψ′(z)*Ψ′(z) ≤ I for contractive Ψ (Schwarz–Pick).

**5.5. Remarks.** (i) F(z) = L(z,0), where L(z,w) is the reproducing kernel of (H²(H),[·,·]); so for N(a)dσ = λM(a)(1−|a|²)dA the function Ψ of (b) is given explicitly by the kernel of Theorem 3: (Ψ(z)x)(a) = c·b_a(z)h_a(z)L(a,0)L(z,0)^{−1}x together with c·h_a(z)L(a,0)L(z,0)^{−1}x, and F(0)^{−1} = Q(0). (ii) My first proof of (a) ⇒ (b) and Theorem 2 (on file at 23:48) was different: in dimension n < ∞, maximize ΣTr(N_iT_i) over all embedding measures ΣN_iσ_i with a small weight on a point mass at 0; at the maximum the eigenspace {𝓙f = f} contains the columns of an outer matrix function F (Wiener–Masani, Helson–Lowdenslager), F*F = Σ∫P_aF(a)*N_iF(a)dσ_i on 𝕋, and the same Ψ = BGF^{−1} works; then a separation argument in the compact convex set 𝒦(H) and a passage to infinite dimension. It gives the same results and is an independent confirmation.

---

## 6. Theorem 1: summary
(a) ⇒ (b): 5.3, C_b ≤ C·C_a. (b) ⇒ (c): 3.1, C_c ≤ 4C_b. (c) ⇒ (d): 3.4, C_d ≤ C_c. (d) ⇒ (a): 3.5, C_a ≤ 8C_d. So any two of the four constants are comparable with absolute constants; they vanish simultaneously, exactly for μ = 0. If (c) holds with a general bounded φ, then 3.3 gives (a), and 4.6 (or 5.3 and 3.1) gives a pair with 0 ≤ φ ≤ I; so C_c is an infimum over a nonempty set. (a) ⇔ (b) ⇔ (c) holds for every Hilbert space H, since (a) ⇒ (b) ⇒ (c) ⇒ (a) does not use separability. ∎

---

## 7. Secondary statements

**7.1. Corollary 4.** (i) Let μ̃(E) = μ{z: z̄ ∈ E}. For an antianalytic polynomial f(z) = g(z̄), ∫(dμf,f) = ∫(dμ̃g,g) and ‖f‖ = ‖g‖; μ̃(D(z)) = μ(D(z̄)), m_{μ̃}(z) = m_μ(z̄). Apply (a) ⇔ (b) ⇔ (c) to μ̃, with Ψ̃, φ̃, and put Ψ(z) = Ψ̃(z̄), φ(z) = φ̃(z̄). Then Ψ is antianalytic, (∂̄Ψ)(z) = Ψ̃′(z̄); and (∂φ̃)(z̄) = (∂̄φ)(z) = (∂φ(z))*, so (∂φ̃)*(∂φ̃) at z̄ equals (∂φ)(∂φ)* at z, and (∂∂̄φ)(z) = (∂∂̄φ̃)(z̄). (ii) A harmonic polynomial is f = g+h, g analytic, h antianalytic, h(0) = 0, ‖f‖² = ‖g‖²+‖h‖². If both embeddings hold, ‖f‖_μ ≤ ‖g‖_μ+‖h‖_μ ≤ C^{1/2}(‖g‖+‖h‖) ≤ (2C)^{1/2}‖f‖. Conversely the class of harmonic polynomials contains all analytic and all antianalytic polynomials (a constant is allowed in the analytic part). ∎

**7.2. Corollary 5.** Let W(z) = (D^{1+α}φ)(z̄), an antianalytic B(H)-valued function, and μ(E) = ∫_EW*W(1−|z|²)dA. After z → z̄ the condition of the black box is ∫‖Wf‖²(1−|z|²)dA ≤ C‖f‖², i.e. (a) for μ. *If (a) holds*, let Ψ_0 be as in (b). For x ∈ H, ξ ↦ ‖W(φ_z(ξ))x‖² is subharmonic. With w = φ_z(ξ), dA(ξ) ≤ dω(w), and (1−|w|²)^{−1} ≤ 3(1−|z|²)^{−1} on D(z),
 ‖W(z)x‖² ≤ 4∫_{|ξ|<1/2}‖W(φ_z(ξ))x‖²dA(ξ) ≤ 4∫_{D(z)}‖W(w)x‖²(1−|w|²)^{−2}dA(w) ≤ 108(1−|z|²)^{−3}(μ(D(z))x,x) ≤ 108‖Ψ_0′(z)x‖².
Take Ψ = √108Ψ_0. *Conversely*, if ‖W(z)x‖ ≤ ‖Ψ′(z)x‖ and B = sup‖Ψ‖, then Ψ′f = (Ψf)′−Ψf′ and (1.3) give ∫‖Wf‖²(1−|z|²)dA ≤ ∫‖Ψ′f‖²log(1/|z|²)dA ≤ 2‖Ψf‖²+2B²‖f‖² ≤ 4B²‖f‖². ∎

**7.3. Proposition 6.** Let P(a,z) = (1−|a|²)/|1−āz|², so (1−|z|²)P(a,z) = 1−ρ(a,z)². If z = φ_w(ξ), then 1−āz = ((1−āw)+ξ(ā−w̄))/(1−w̄ξ) and |ā−w̄| ≤ |1−āw|, so P(a,z) and P(a,w) are comparable with constants depending only on R when ρ(z,w) ≤ R < 1.
*(ii) ⇒ (i).* Let ‖x‖ = 1, a ∈ 𝔻. Apply (1.3) (r → 1) to u = (φx,x)∘φ_a: ∂∂̄u ≥ |φ_a′|²(m_μx,x)∘φ_a, so after the substitution z = φ_a(ζ), ∫(m_μ(z)x,x)log(1/ρ(a,z)²)dA(z) ≤ 2sup‖φ‖. As log(1/ρ²) ≥ 1−ρ² = (1−|z|²)P(a,z), and ω(D(w)) = 1/3,
 ∫P(a,w)dμ_{x,x}(w) = 3∬_{ρ(z,w)<1/2}P(a,w)dω(z)dμ_{x,x}(w) ≤ C∫P(a,z)(μ(D(z))x,x)dω(z) = C∫P(a,z)(1−|z|²)(m_μ(z)x,x)dA(z) ≤ 2C sup‖φ‖.
*(i) ⇒ (ii).* Let 𝔦 be the supremum in (i). Let η ∈ C^∞([0,1]), 0 ≤ η ≤ 1, η = 1 on [0,1/4], η = 0 on [49/64,1], and M̃(z) = (1−|z|²)^{−3}∫η(ρ(z,w)²)dμ(w). By (1.1), ‖∫c dμ‖ ≤ sup|c|‖μ(K)‖ for scalar Borel c supported in a compact K; so differentiation under the integral sign shows M̃ ∈ C^∞(𝔻;B(H)) (operator norm). m_μ ≤ M̃ ≤ (1−|z|²)^{−3}μ_{7/8}. Let ‖x‖ = 1. Taking a = w in (i), (μ_{7/8}(w)x,x) ≤ C𝔦(1−|w|²), so (M̃(w)x,x) ≤ C𝔦(1−|w|²)^{−2}. By Fubini and the comparability of P,
 ∫(M̃(w)x,x)(1−ρ(z,w)²)dA(w) ≤ ∬_{ρ(w,v)<7/8}P(z,w)dω(w)dμ_{x,x}(v) ≤ C∫P(z,v)dμ_{x,x}(v) ≤ C𝔦.
Define (φ(z)x,x) = −∫_𝔻log(1/ρ(z,w)²)(M̃(w)x,x)dA(w). For ρ(z,w) ≥ ½, log(1/ρ²) ≤ C(1−ρ²); on D(z) use the pointwise bound and ∫_{|ξ|<1/2}log(1/|ξ|²)dω(ξ) < ∞. So −C𝔦I ≤ φ ≤ 0. *Regularity.* Let 0 < r < 1 and χ_1 ∈ C_c^∞(𝔻), 0 ≤ χ_1 ≤ 1, χ_1 = 1 for |w| ≤ r. As log ρ(z,w)² = log|z−w|²−log|1−w̄z|², we have φ = φ_1+φ_2 on |z| < r, where φ_1(z) = ∫log|z−w|²χ_1(w)M̃(w)dA(w) = ∫log|v|²(χ_1M̃)(z−v)dA(v) is C^∞ in operator norm with ∂∂̄φ_1 = χ_1M̃ = M̃ on |z| < r (∂∂̄log|z|² is the unit mass at 0 with respect to dA), and φ_2 is bounded there with (φ_2x,x) harmonic in |z| < r (an integral of functions harmonic in |z| < r, convergent by the bounds above). A bounded weakly harmonic operator function is the Poisson integral of its values on circles |z| = r′ < r, hence C^∞ in operator norm. So φ ∈ C^∞ and ∂∂̄φ = M̃ ≥ m_μ. ∎

---

## 8. Checks
- *Not trivial.* For dim H = 1, (a) is the Carleson condition. In general (c) contains (∂φ)*(∂φ) and the antianalytic version contains (∂φ)(∂φ)*; these differ for noncommuting values. Without the quadratic term (c) becomes the weaker condition of finite intensity (Proposition 6).
- *Point mass* μ = Aδ_0: C_a = ‖A‖, and in Theorem 2 with one point z_1 = 0 the construction gives F = (1−θA_1)^{−1}, Ψ_θ(z)*Ψ_θ(z) = |z|²θA_1.
- *Dimension.* No constant depends on dim H, and finite dimension is used only in 3.4 (Itô's formula), with a monotone passage to the limit.
- *Which hypothesis is used where.* (a) enters only through Corollary 2.4. The derivative estimate (Lemma 2.2) is needed because the measure m_μ(1−|z|²)dA carries μ(D(z)) at z, not at the points of D(z).
- *Numerics* (not used in the proofs; scripts outside the repository). (1) §5 for random atoms, dim H = 1…5, 2–10 points, θ = 0.5…0.999: F*F−F(0)−Σ|h_{z_j}|²F(z_j)*N_jF(z_j) = 0 on 𝕋 up to 10^{−13}; sup‖F^{−1}‖ ≤ 0.995; sup‖Ψ_θ‖ < 1 (up to 0.9999); the smallest eigenvalue of (1−|z_j|²)²Ψ_θ′*Ψ_θ′−θA_j was ≥ 0 up to 10^{−11}. (2) (5.5) for up to 120 atoms: the ratio of the two sides was ≥ 1.5. (3) Theorem 3, dim H = 2, six random atoms, H² truncated at degree 160: Θ(Q) ≥ 0.79λm_μ; moving the atoms by the hyperbolic distance 0.6 changed C_a by factors between 0.9 and 1.6. (4) The extremal problem of Remark 5.5(ii) by semidefinite programming (dim H = 2, 2–4 points): same conclusions, sup‖Ψ‖ = 1.000000. (5) Lemma 2.3: for given atoms w_j and moved points a_j the best constant over all Hilbert spaces H is the value of a semidefinite program; for 6, 14, 30, 62 points on dyadic circles, R = 0.6 and optimized a_j it was 3.29, 3.63, 3.82, 3.91, below the value (1+R)/(1−R) = 4 of one atom at the boundary; so no growth with the dimension is visible.
- *Remarks on the statements.* No correction is needed. In Theorem 3 the bound λ ≥ c/C_a presupposes C_a > 0. Separability of H is needed only for (d). The theorem on peak sets, the factorization theorem and the Hahn–Banach theorem (listed as allowed) are not needed.
- *Disclosure.* From my earlier sweep of problem N010 I knew its sheet, and in that report I had noted that a curvature inequality for φ is sufficient for the embedding and is related to conformal martingales, and had asked for the converse. The proofs above were found without any other source. At 00:15 on 22 December, after the proofs and the literature section were complete, a status command showed me the name of one other file of the target folder (an audit file); I did not open it.

## 9. Literature (searched on 21–22 December 2026, 23:59–00:06, after the proofs were on file)

**Verdict.** I found no characterization of the operator measures that embed H²(H), and none of the statements of Theorems 1–3 in the literature. This is the result of a limited search (below), not a proof of novelty.

- *Black box of Corollary 5, checked in the source.* E. Rydhe, *Vectorial Hankel operators, Carleson embeddings, and notions of BMOA*, GAFA 27 (2017), arXiv:1604.05505, Theorem 1.4: H separable, α > 0, φ: 𝔻 → B(H) analytic, D^α = multiplication of the n-th coefficient by (1+n)^α; D^αΓ_φ is bounded iff ∫‖(D^{1+α}φ)(z)f(z̄)‖²(1−|z|²)dA is bounded over the unit ball of H²(H), f analytic in a larger disc. By density and Fatou's lemma this is the form used here.
- *The easy half of (b) is known.* In the proof of his Corollary 1.11 Rydhe notes that a bounded analytic φ gives the embedding for (Dφ)*(Dφ)(1−|z|²)dA, Dφ = (zφ)′ (product rule); this is the argument of 7.2. The same corollary gives a bounded analytic φ for which the antianalytic embedding fails; so the two conditions in Corollary 4 are really different. This answered a question of Nazarov–Treil–Volberg (C. R. Acad. Sci. Paris, 1997) and Nazarov–Pisier–Treil–Volberg (J. reine angew. Math., 2002).
- *Finite intensity is not sufficient* for (a) when dim H = ∞: Nazarov–Treil–Volberg 1997 (dyadic form), Nazarov–Pisier–Treil–Volberg 2002 and Rydhe, *Two more counterexamples to the infinite dimensional Carleson embedding theorem*, arXiv:1608.06728 (for H²(H); lower bounds c log N and c(log N)^{1/2} for the ratio of the norms, dim H = N). The last paper says that it is of interest to characterize the measures with bounded embedding, and gives no characterization. This agrees with Proposition 6 and Theorem 1(c).
- *Scalar potentials.* For scalar φ the step (c) ⇒ (a) is the known argument with ∂∂̄(e^φ‖f‖²) (Uchiyama's lemma; see Treil–Wick, arXiv:math/0409494, Theorem 2.1, and Petermichl–Treil–Wick, arXiv:math/0701851). Curvature conditions with a bounded scalar potential occur in Treil–Wick, arXiv:math/0702756, and Kwon–Treil, arXiv:0712.0114. I found no version with an operator-valued potential.
- *Lemma 5.1* is a special case of a known theorem: the shift on (H²(H),[·,·]) is concave ([z²f,z²f]−2[zf,zf]+[f,f] = −∫(1−|a|²)²(Nf,f)dσ ≤ 0), and analytic concave operators have the wandering subspace property (S. Richter, J. reine angew. Math. 386 (1988), Theorem 1, quoted after a later paper; I did not open the original). The proof in §5 is self-contained.
- *Searches.* arXiv interface: 13 queries (operator-valued / vector-valued / matrix-valued Carleson embeddings and measures, Hankel operators and BMOA, curvature, concave operators); a keyword search in titles and abstracts of 11 722 arXiv entries of December 2026; eleven web searches (also: admissible observation operators for shift semigroups, operator-valued subharmonic functions and Bellman functions, Hankel forms on weighted Dirichlet spaces); works citing the papers of 1997, 2002 and 2017 above (26 entries in one open citation index; two other indices were not available). No page containing text of this repository appeared.
