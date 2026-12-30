Curated by Paata Ivanisvili

# Blind reconstruction B: Theorem R (from stratified profiles to smooth metrics on S^n)

Level of all work: 1. Only the statements file, the brief and two published (unrefereed) manuscripts were read:
[S] "Smooth counterexamples to Yau's nodal upper bound in dimensions three and four", DOI 10.83295/duty-da3s;
[P] "Power-law violations of Yau's nodal upper bound", DOI 10.83295/pfjx-26d3.
From [S] (Section 4–6) I took the pattern "scalar correction, positive factor, repair in a clean annulus, simplicity with the eigenfunction fixed, iteration"; from [P] (Sections 4, 5.1) the pattern "polynomial phases below an envelope and random coefficients". Everything used is proved again below, for all n ≥ 3. New here: the envelope on S^n (Section 3), the insertion of the profile, the islands and the saddles (Sections 2.2, 4), the zero in the right place (Section 7).

## 0. Verdicts

| Claim | Verdict | Level |
|---|---|---|
| Part 3 (one profile) | PROVED (proof below) | 1 |
| Part 1 (finite version) | PROVED | 1 |
| Part 2 (power version) | PROVED, with the stated exponent c = (1−ε₁)min(1,c_V)/50 | 1 |

**Idea.** Near a point p of the sphere {x′ = 0} use the scale λ^{−1/2}. The eigenfunction Re(x_1+ix_2)^N is replaced, for |x′| below a fixed radius R_c, by a random sum of waves e^{S} with moduli touching a prescribed envelope e^{Φ} from below; Φ = N log|x′| at |x′| = R_c, Φ = Hφ+const in Q₀, H ≍ N^{1−ε₁}. On the islands the function is −N^{C}e^{Hℓ_i}w₀ with a positive solution w₀; this dominates the waves there, and is dominated by them slightly outside. The sum U solves the equation up to O(N^{−D}) times the envelope, and |U|+|∇U| ≥ N^{−B}·envelope with B independent of D. So a change of the metric of size N^{−P} makes U/v̂, v̂ > 0, an exact eigenfunction. Finally the eigenvalue is made simple and the construction is iterated.

## 1. Conventions and the one-step proposition

**1.1 Notation.** x = (x′,x″) ∈ ℝ²×ℝ^{n−1}, r = |x′|, z = x_1+ix_2, u_N = Re z^N on S^n, λ = λ_N = N(N+n−1), k = √λ. Since u_N is the restriction of a homogeneous harmonic polynomial of degree N, −Δ_{g_*}u_N = λu_N. κ := 1/8. p := e_{n+1} ∈ {x′ = 0}. Complex vectors: a·b is the complex *bilinear* product, |a| the Hermitian norm. A cut-off χ: [0,∞)→[0,1] is fixed, χ = 1 on [0,1], χ = 0 on [2,∞), nonincreasing, smooth. Derivatives of functions on S^n are measured in a fixed finite atlas.

**1.2 Chart at p.** For a metric g close to g_* let ξ = (ξ′,ξ″) ∈ ℝ²×ℝ^{n−2} be g-normal coordinates at p for the g(p)-orthonormal frame obtained by the Gram–Schmidt process from (e_3,…,e_n,e_1,e_2) (the vectors e_1,e_2 give ξ′). So {ξ′ = 0} is tangent to {x′ = 0} at p; for g = g_* one has x′ = ξ′ sin|ξ|/|ξ|. The *y-chart* is y = kξ/κ, i.e. x = exp_p^g(κy/k). The metric g_N := (k/κ)²g satisfies in the y-chart, for |y| ≤ 10,

(1.1) g_N = δ + O(N^{−2}|y|²), |∂^αg_N| ≤ C_αN^{−max(2,|α|)} (α ≠ 0), and (κ/k)²(Δ_g+λ) = Δ_{g_N}+κ².

**1.3 Constants of the envelope.** h₀ := 1/2 and H = H_N := h₀N(κ/k)^{ε₁}; so cN^{1−ε₁} ≤ H ≤ N^{1−ε₁}. Put 𝒦 := {y : |y′| = 5/16, y″ = 0} (a circle), and 𝒵 := {y : | |y′|−5/16 | < 1/50, |y″| < 1/50}.

**Proposition 1 (one step).** Let n ≥ 3, ε₁ ∈ (0,1), r₀ ∈ (0,1/8]. There is a C⁴-neighbourhood 𝒰 of g_* depending only on n,ε₁,r₀ with the following property. Let g ∈ 𝒰 be smooth, g = g_* on {r ≥ R}, 1/2 ≤ R < R′ < 3/4, let c₀, C_j (j ≥ 1) be constants as in the definition of a profile, m ∈ ℕ and ε′ > 0. Then there is N_0 such that for every N ≥ N_0 and every stratified profile with the constants c₀, C_j and fineness

(1.2) τ ≥ H_N^{−1/24}

there are a smooth metric ĝ and a real f ∈ C^∞(S^n) with

- (a) ‖ĝ−g‖_{C^m} ≤ ε′ and ĝ = g_* on {r ≥ R′};
- (b) −Δ_ĝ f = λ_N f, and λ_N is a simple eigenvalue of −Δ_ĝ;
- (c) in the y-chart of g: f < 0 on I_1 ∪ … ∪ I_m, and there is a ball 𝔹 ⊂ 𝒵 on which f takes positive and negative values.

For a fixed profile, (1.2) holds for all large N. Sections 2–7 prove Proposition 1, Section 8 deduces Theorem R.

**1.4 Order of the constants.** n,ε₁,r₀ → η → δ → 𝒰 (Section 3) → the data g,R,R′,c₀,(C_j),m,ε′. "C, c" denote positive constants depending only on these data. *Exponents* written Γ_0,Γ_1,…,M_0,M_1,B depend only on n (they do not depend on the accuracy). Then: the accuracy (J_0,D) (Section 6) → the order (J,T_1) of the critical waves → the small exponent s ∈ (0,1), Λ := N^s → the order T of the other waves → N_0. In particular N ≥ N_0 may be used to absorb every constant C by a factor N^{small} or Λ^{small}.

## 2. Local waves

### 2.1 Noncritical centres

**Normalised data.** G is a smooth metric on the unit ball of ℝⁿ with G(0) = I, ∂G(0) = 0, ½I ≤ G ≤ 2I, |D^jG| ≤ C_j; ψ is a real smooth function there with ψ(0) = 0, |D^jψ| ≤ C_j (j ≥ 1), b := |∇ψ(0)| ≤ 1; K ≥ 1; e_1,v are orthonormal, ∇ψ(0) = be_1, and

(2.1) b²D²ψ(0)(e_1,e_1) + D²ψ(0)(v,v) ≥ θ, 0 < θ ≤ 1;  (2.2) b ≥ b_1 or θ ≥ b_1 (b_1 ∈ (0,1] a constant).

Put 𝓛 := Δ_G + K²(1−b²), P := be_1+iv; so P·P = b²−1 and 1 ≤ |P|² ≤ 2.

**Lemma 2.1 (phase Hessian).** There are real symmetric U,D with (U+iD)P = 0, D²ψ(0)−U ≥ (θ/4)I, |U|+|D| ≤ C(n,C_2,b_1).

*Proof.* Write h = D²ψ(0), |h| ≤ C_2, indices 1, v, E for e_1, v, {e_1,v}^⊥. The equation means Dv = bUe_1 and bDe_1 = −Uv. Put M := C_2+1+2C_2²/b_1 and b_2 := min(b_1,(b_1/(4(C_2+M)))^{1/2}).

*Case b ≥ b_2.* Let ϑ_0 := (b²h_{11}+h_{vv})/(1+b²) ≥ θ/2, U := h−ϑ_0I. Then b²U_{11}+U_{vv} = 0, and D with D_{11} = −U_{1v}/b, D_{1v} = bU_{11} = −U_{vv}/b, D_{vv} = bU_{1v}, D_{1E} = −U_{vE}/b, D_{vE} = bU_{1E}, D_{EE} = 0 is symmetric and satisfies both equations.

*Case b < b_2.* Then b < b_1, so θ ≥ b_1. Let U := −M(I−v⊗v)+b²M v⊗v, D := −bM(e_1⊗v+v⊗e_1). Then bUe_1 = −bMe_1 = Dv and bDe_1 = −b²Mv = −Uv. For h−U−(θ/4)I: the v-entry is ≥ θ−b²(C_2+M)−θ/4 ≥ θ/2 (use h_{vv} ≥ θ−b²C_2 and b² ≤ θ/(4(C_2+M))), the block on v^⊥ is ≥ M−C_2−1 ≥ 2C_2²/θ, the off-diagonal part has norm ≤ C_2. By the Schur complement the matrix is ≥ 0. ∎

**Lemma 2.2.** Let e_1,v,m_3,…,m_n be an orthonormal basis. For every T ≥ 3 there are C_T ≥ 1 (depending on T,n,b_1,(C_j) only) and complex polynomials S,a_1,…,a_n of degree ≤ T with coefficients bounded by C_T such that

- (i) S(0) = 0, ∇S(0) = P, and Re S(X) ≤ ψ(X)−(θ/16)|X|² for |X| ≤ θ/(16C_T);
- (ii) a_1(0) = 1, |∇a_1(0)| ≤ C_T; a_l(0) = 0 for l ≥ 2, ∇a_2(0) = e_1+ibv+O(1/K), ∇a_l(0) = m_l+O(1/K) for l ≥ 3;
- (iii) |D^j𝓛(e^{KS}a_l)| ≤ C_TK^{j+2}(|X|^{T−j}+K^{−T})e^{K Re S} for |X| ≤ 1/2, 0 ≤ j ≤ T/2.

*Proof.* Let 𝒫_m be the complex homogeneous polynomials of degree m. P·∇: 𝒫_{m+1} → 𝒫_m has a right inverse bounded by C(m,n): extend polynomials to ℂⁿ, write X = tP/|P|+X_⊥ with X_⊥ in the Hermitian orthogonal complement of P, so that P·∇ = |P|∂_t, and integrate in t from 0.

*Phase.* Let 𝓔(S) := G^{ij}∂_iS∂_jS+1−b². Put S = P·X+½(U+iD)(X,X)+S_3+…+S_T, S_m ∈ 𝒫_m. The part of 𝓔(S) of degree 0 is P·P+1−b² = 0; the part of degree 1 is 2((U+iD)P)·X = 0, since ∂G(0) = 0. For 2 ≤ m ≤ T−1 the part of degree m is 2P·∇S_{m+1}+(terms determined by S_1,…,S_m and the Taylor coefficients of G), so S_{m+1} can be chosen successively. Then 𝓔(S) = O(|X|^T), coefficients bounded.

*Amplitudes.* For smooth a, e^{−KS}𝓛(e^{KS}a) = K²𝓔(S)a+K𝒯a+Δ_Ga, 𝒯a := 2G^{ij}∂_iS∂_ja+(Δ_GS)a. The part of degree m of 𝒯a is 2P·∇a_{(m+1)}+(terms determined by the homogeneous parts a_{(0)},…,a_{(m)}). Hence (comparing Taylor coefficients of degree 0,…,T−1) one can solve 𝒯a = F+O(|X|^T), for smooth F, by a polynomial a of degree ≤ T with prescribed a(0) and with prescribed ∇a(0) = w as long as 2P·w+(Δ_GS)(0)a(0) = F(0). Let a = Σ_{h=0}^T K^{−h}a^{(h)}, 𝒯a^{(0)} = O(|X|^T), 𝒯a^{(h)}+Δ_Ga^{(h−1)} = O(|X|^T), a^{(h)}(0) = 0 for h ≥ 1. For a_1 take a^{(0)}(0) = 1; for a_l, l ≥ 2, take a^{(0)}(0) = 0 and ∇a^{(0)}(0) = w_l with w_2 = e_1+ibv, w_l = m_l (l ≥ 3); this is allowed since P·w_2 = b+i·ib = 0 and P·m_l = 0. This gives (ii). Moreover e^{−KS}𝓛(e^{KS}a) = K²𝓔(S)a+K𝒯a^{(0)}+Σ_{h=1}^TK^{1−h}(𝒯a^{(h)}+Δ_Ga^{(h−1)})+K^{−T}Δ_Ga^{(T)}; all terms but the last vanish to order T at 0, and a derivative of e^{KS} costs C_TK. This is (iii).

(i): ψ−Re S = ½(D²ψ(0)−U)(X,X)+O(C_T|X|³) ≥ (θ/8)|X|²−C_T|X|³ (first order terms agree; C_T is enlarged if necessary). ∎

**Corollary 2.3 (cut-off).** Let in addition Λ = N^s, Kθ³ ≥ Λ, K ≤ N^4, and put r_c := (Kθ)^{−1/2}Λ^{1/4}. For every J_0 and N ≥ N_0(T,s,J_0) the functions w_l := χ(|X|/r_c)e^{KS}a_l (l = 1,…,n) satisfy: supp w_l ⊂ {|X| ≤ 2r_c}, 2r_c ≤ 2θΛ^{−1/4}; and for 0 ≤ j ≤ min(J_0,T/2)

(2.3) |D^jw_l| ≤ N K^je^{Kψ}, |D^j𝓛w_l| ≤ N K^{j+3}(Λ^{−T/8}+e^{−Λ^{1/2}/16})e^{Kψ};

(2.4) among the 2n real functions Re w_l, Re(iw_l) there are n+1 whose 1-jets (value, gradient) at X = 0 have a determinant of modulus ≥ K/2.

*Proof.* Kθ³ ≥ Λ gives (Kθ)^{−1/2} ≤ θΛ^{−1/2}, hence r_c ≤ θΛ^{−1/4} ≤ θ/(32C_T) for large N, so (i) holds on the support. For |X| ≥ r_c: K(Re S−ψ) ≤ −Kθr_c²/16 = −Λ^{1/2}/16. In |X| ≤ 2r_c, j ≤ T/2: |X|^{T−j}+K^{−T} ≤ C Λ^{−T/8} (K ≥ Λ). Constants are absorbed by N. (2.4): the jets of Re w_1, Re(iw_1), Re w_2, Re w_l (l ≥ 3) are (1,Kbe_1+O(1)), (0,−Kv+O(1)), (0,e_1+O(1/K)), (0,m_l+O(1/K)). ∎

### 2.2 Critical centres (here n ≥ 3 is used)

Let γ := (1−ε₁)/2. Work in the y-chart. Let |c| ≤ 3, H̃ ∈ [N^γ,N^4], X := H̃^{1/2}(y−c). Let e,e′,m_3,…,m_n be an orthonormal basis of ℝⁿ, ω := e+ie′ (so ω·ω = 0), Z := ω·X, f(Z) := βZ−(σ/2)Z² with β ∈ ℂ, |β| ≤ C_*Λ, σ ∈ [0,1]. Put a_1^0 := 1, a_2^0 := ω·X, a_l^0 := m_l·X (3 ≤ l ≤ n). For the flat Laplacian Δ in X,

(2.5) e^{−f}Δ(e^{f(Z)}a) = L_0a := Δa+2f′(Z)ω·∇a (because ω·ω = 0), and L_0a_l^0 = 0 for all l.

**Lemma 2.4.** For all J_0,D there is s_0 = s_0(J_0,D,n,ε₁) > 0 such that for 0 < s ≤ s_0 and N ≥ N_0 there are polynomials a_1,…,a_n in X with, for |X| ≤ 2Λ = 2N^s,

- (i) |D^j(a_l−a_l^0)| ≤ N^{−γ/4} (j ≤ J_0+2);
- (ii) |D_X^j[(Δ_{g_N}+κ²)(e^{f(Z)}a_l)]| ≤ N^{−D}e^{Re f(Z)} (j ≤ J_0).

The numbers s_0,N_0 are uniform in c,H̃, the basis, β,σ.

*Proof.* Choose J with γJ/2 ≥ D+8 and T_1 with (T_1+1)γ/4 ≥ D+8; let s ≤ γ/4, s ≤ 1/(J_0+2).

*The operator.* By (1.1), H̃^{−1}(Δ_{g_N}+κ²) = Δ_X+Σ_{1≤|α|≤2}e_α(X)∂_X^α+κ²H̃^{−1} with |D^je_α| ≤ C_jN^{−2}H̃^{−j/2} for |X| ≤ H̃^{1/2}. Let ē_α be the Taylor polynomial of e_α of degree T_1 at 0. For |X| ≤ 2Λ and j ≤ J_0 (take T_1 ≥ J_0)

(2.6) |D^j(e_α−ē_α)| ≤ C H̃^{−(T_1+1)/2}(2Λ)^{T_1+1} ≤ C N^{−(T_1+1)(γ/2−s)} ≤ C N^{−(T_1+1)γ/4}.

Put Ea := e^{−f}Σē_α∂^α(e^fa)+κ²H̃^{−1}a. Since ∂_i(e^fa) = e^f(∂_ia+(β−σZ)ω_ia), E maps polynomials of degree ≤ d to polynomials of degree ≤ d+T_1+2, and for the maximum norm ‖·‖ of the coefficients ‖Ea‖ ≤ C_{d,T_1}Λ²N^{−γ}‖a‖.

*Right inverse of L_0.* Let X_1 = e·X, X_2 = e′·X, X_l = m_l·X, I := ∫_0^{X_3}dX_3 and T_0 := L_0−∂_3² = (∂_1²+∂_2²)+Σ_{l≥4}∂_l²+2(β−σZ)(∂_1+i∂_2). In the variables Z,Z̄,X_3,X_4,… one has ∂_1²+∂_2² = 4∂_Z∂_{Z̄} and ∂_1+i∂_2 = 2∂_{Z̄}. So T_0 commutes with I and ∂_3, does not raise the total degree, and each application of T_0 lowers the degree in (Z̄,X_4,…,X_n) by at least one; thus T_0^h = 0 on polynomials of degree < h. Hence the finite sum

(2.7) ℛ_0a := Σ_{h≥0}(−1)^hT_0^hI^{2h+2}a satisfies L_0ℛ_0a = Σ_h(−1)^hT_0^hI^{2h}a+Σ_h(−1)^hT_0^{h+1}I^{2h+2}a = a,

and for degree a ≤ d: degree ℛ_0a ≤ 3d+2, ‖ℛ_0a‖ ≤ C_dΛ^{d}‖a‖.

*Correction.* Let a := Σ_{h=0}^J(−ℛ_0E)^ha^0 with a^0 = a_l^0. As L_0a^0 = 0, (L_0+E)a = E(−ℛ_0E)^Ja^0. All polynomials here have degree ≤ d_* = d_*(J,T_1), and ‖(ℛ_0E)^ha^0‖ ≤ (C_{**}Λ^{q_*}N^{−γ})^h with q_* = q_*(J,T_1). Take s ≤ γ/(8(q_*+d_*+2)). Then Λ^{q_*}N^{−γ} ≤ N^{−7γ/8} and (2Λ)^{d_*} ≤ C N^{γ/8}. So for |X| ≤ 2Λ all derivatives of a−a^0 are ≤ C N^{−7γ/8+γ/8} ≤ N^{−γ/4}, and those of (L_0+E)a are ≤ C N^{−7γJ/8+γ/8} ≤ N^{−γJ/2}. Finally (Δ_{g_N}+κ²)(e^fa) = H̃e^f(L_0+E)a+H̃Σ(e_α−ē_α)∂^α(e^fa); H̃ ≤ N^4, a derivative of e^f costs ≤ CΛ, hence at most C Λ^{J_0+3} ≤ N² altogether. This and (2.6) give (ii). ∎

**Corollary 2.5 (cut-off).** Let ψ be a real function on {|X| ≤ 2Λ} with Re f(Z) ≤ ψ(X)−c_*|X|², c_* > 0 constant. Then w_l := χ(|X|/Λ)e^{f(Z)}a_l satisfies for j ≤ J_0, N ≥ N_0: |D^jw_l| ≤ N²e^ψ, |D^j[(Δ_{g_N}+κ²)w_l]| ≤ 2N^{−D}e^ψ, and among the functions Re w_l, Re(iw_l) there are n+1 whose 1-jets at X = 0 have a determinant of modulus ≥ 1/2.

*Proof.* Where Dχ ≠ 0, |X| ≥ Λ and e^{Re f} ≤ e^{ψ−c_*Λ²}, smaller than any power of N. By (i) the jets at 0 of Re w_1, Re w_2, Re(iw_2), Re w_l (l ≥ 3) are (1,∗), (0,e), (0,−e′), (0,m_l) up to errors O(N^{−γ/4}); ∗ = O(Λ). ∎

## 3. The envelope outside the profile

**3.1 The functional 𝒥 and good centres.** For a metric g, a real C² function Φ and k > 0 put Q := (k²+|∇Φ|²)^{1/2} and

𝒥_g(Φ;x) := max{∇²Φ(∇Φ,∇Φ)/Q²+∇²Φ(v,v) : |v| = 1, v ⊥ ∇Φ(x)} (all unit v if ∇Φ(x) = 0).

Let Φ be smooth on B_g(c,ϱ), Q = Q(c), K := ϱQ. The centre c is called *(ϱ,θ)-good* (with constants C_j′,b_1) if in g-normal coordinates x = exp_c(ϱX), |X| < 1,

(3.1) |D_X^jΦ| ≤ C_j′K (j ≥ 1); 𝒥_g(Φ;c) ≥ θK/ϱ²; and |∇Φ(c)| ≥ b_1Q or θ ≥ b_1.

Then G(X) := (g_{ij}(ϱX)), ψ := (Φ−Φ(c))/K are normalised data as in 2.1 (ϱ small), with b = |∇Φ(c)|/Q, since D²ψ(0) = ϱ²∇²Φ(c)/K, so the left side of (2.1) is ϱ²𝒥/K; and 𝓛 = ϱ²(Δ_g+k²). In the y-chart the same definitions with g_N,κ instead of g,k give the same K,θ (ϱ = κρ/k, Q_y = κQ/k).

**3.2 Definition of Φ.** Let σ_1 ∈ C^∞([0,∞)) be nondecreasing, σ_1(t) = t for t ≤ 1, σ_1 = 2 for t ≥ 4. Let χ_Q ∈ C_c^∞(ℝⁿ;[0,1]) be 1 near {3r₀/4 ≤ |y′| ≤ 3/2, |y″| ≤ 3/2} and 0 off {r₀/2 < |y′| < 2, |y″| < 2}. For small η,δ put

r̂² := χ(|ξ|/δ)|ξ′|²+(1−χ(|ξ|/δ))r², 𝒮 := δ²σ_1(|ξ|²/δ²)+κ²/k², q := r̂²+η𝒮(1−χ_Q(y)), Φ := N(h₀q^{ε₁/2}+h_1)

(𝒮 = 2δ²+κ²/k² and r̂² = r² where |ξ| ≥ 2δ or outside the chart; h_1 ∈ ℝ is chosen in Section 5). For |y| ≤ δk/κ:

(3.2) q = (κ/k)²q_y, q_y = |y′|²+η(1+|y|²)(1−χ_Q(y)), Φ = HΨ+Nh_1, Ψ := q_y^{ε₁/2}; in particular Ψ = |y′|^{ε₁} in a neighbourhood of ∂Q₀ (even of closure Q₀), and dist(supp(1−χ_Q),Q₀) ≥ r₀/4.

**Lemma 3.1.** One can choose η,δ,t₀ > 0 (t₀ ≤ r₀/8) and a C⁴-neighbourhood 𝒰 of g_*, depending only on n,ε₁,r₀, so that for smooth g ∈ 𝒰 and N ≥ N_0:

- (a) 𝒥_g(Φ;x) ≥ cNq(x)^{ε₁/2−1} if r(x) ≤ 3/4;
- (b) every c with r(c) ≤ 3/4 outside {|y| < t₀} is (ϱ,θ_1)-good for Φ, ϱ = c_3q(c)^{1/2}, with constants θ_1,c_3,C_j′, b_1 = θ_1, and c N^{1−ε₁} ≤ K ≤ CN;
- (c) in {|y| ≤ 2t₀}: ∇Ψ(0) = 0, D²Ψ ≥ cI;
- (d) on {1/2 ≤ r ≤ 3/4}, Φ/N−log r is a function of r with derivative ≤ −1/3.

*Proof of (a).* Fix x_0, r(x_0) ≤ 3/4, q_0 := q(x_0) (≤ 2). Normalise: p̂ := (ε₁/2)q_0^{−1/2}∇q, Â := (ε₁/2)[∇²q−(1−ε₁/2)q_0^{−1}∇q⊗∇q], k̂ := kq_0^{(1−ε₁)/2}/(Nh₀); these are ∇Φ, ∇²Φ, k in the units q_0^{1/2} (length) and Nh₀q_0^{ε₁/2} (values), and

𝒥(Φ;x_0) = Nh₀q_0^{ε₁/2−1}𝒥̂, 𝒥̂ := max_v[Â(p̂,p̂)/(k̂²+|p̂|²)+Â(v,v)].

*Models.* Replace q by q^{(0)} = r_0²+m, m ≥ 0 constant, m = q_0−r_0(x_0)², where (flat) r_0 = |ξ′| in ℝⁿ, or (round) r_0 = |x′| = sin a on (S^n,g_*), whose metric is da²+sin²a dϑ²+cos²a dω². Let t := r_0(x_0)/q_0^{1/2} ∈ [0,1]. A direct computation (Hessian of a function F(a): F″, F′cot a, −F′tan a in the directions a, ϑ, ω) gives, with unit vectors e_r (or e_a), e_ϑ, e_ω,

- flat: p̂_0 = ε₁t e_r, Â_0 = ε₁[(1−(2−ε₁)t²)e_r⊗e_r+e_ϑ⊗e_ϑ];
- round: p̂_0 = ε₁t cos a e_a, Â_0 = ε₁[(cos²a−sin²a−(2−ε₁)t²cos²a)e_a⊗e_a+cos²a e_ϑ⊗e_ϑ−sin²a Σe_ω⊗e_ω].

With v = e_ϑ and b² = |p̂_0|²/(k̂²+|p̂_0|²) ≤ 1: flat: 𝒥̂_0 ≥ ε₁(1−(1−ε₁)b²) ≥ ε₁². Round: 𝒥̂_0 ≥ ε₁[cos²a−b²((1−ε₁)cos²a+r_0²)]. Let w := |p̂_0|²/k̂², b² = w/(1+w). Since k ≥ N, h₀ = 1/2, r_0² = t²q_0 ≤ q_0 ≤ 2: wr_0² ≤ ε₁²t²cos²a·r_0²q_0^{ε₁−1}/4 ≤ ½cos²a. So (1+w)[cos²a−b²((1−ε₁)cos²a+r_0²)] = (1+ε₁w)cos²a−wr_0² ≥ (½+ε₁w)cos²a ≥ ½ε₁(1+w)cos²a, and as cos²a ≥ 7/16: 𝒥̂_0 ≥ θ_0 := 7ε₁²/32 in both cases.

*Nearly critical points of the models.* Let ω_0 := ε₁²/100. If |p̂_0| ≤ ω_0, then t ≤ ε₁/50, and on the 2-plane 𝖳 spanned by e_r (or e_a) and e_ϑ (the x′-plane if t = 0) Â_0 ≥ ε₁/2, while Â_0 ≥ −ε₁²/64 on the whole space (sin²a ≤ 2t²).

*Stability.* There is ϵ_1 = ϵ_1(n,ε₁) > 0 such that |p̂−p̂_0|+|Â−Â_0|+|g(x_0)−g_0(x_0)| ≤ ϵ_1 (g_0 the metric of the model, the same k̂) implies 𝒥̂ ≥ θ_0/4. Indeed, if |p̂_0| ≥ ω_0, let v be the normalised g-projection of e_ϑ to p̂^⊥; |v−e_ϑ| ≤ Cϵ_1/ω_0, and p ↦ p⊗p/(k̂²+|p|²) has derivative ≤ 4/|p|, uniformly in k̂; so the value for v is ≥ θ_0−Cϵ_1/ω_0. If |p̂_0| < ω_0, take a unit v ∈ 𝖳 orthogonal to p̂ (dim 𝖳 = 2): the value is ≥ −ε₁²/64−Cϵ_1+ε₁/2−Cϵ_1 ≥ ε₁/4.

*Closeness, zone |ξ| ≤ δ.* Use the coordinates ξ and the flat model. Here q = |ξ′|²+η(|ξ|²+κ²/k²)(1−χ_Q) and m = q_0−|ξ_0′|² ≥ 0. Off supp χ_Q the function η𝒮 has gradient 2ηξ and Hessian 2η, and q_0 ≥ η|ξ|²; so |p̂−p̂_0|+|Â−Â_0| ≤ C√η. On supp χ_Q (y-units; r₀²/4 ≤ q_y ≤ 5) the difference is ≤ C(r₀)η. The metric is δ+O(|ξ|²) with Christoffel symbols O(|ξ|), uniformly in 𝒰: this changes p̂,Â,g by O(δ).

*Closeness, zone |ξ| ≥ δ (and outside the chart).* Round model, first g = g_*. Then r̂² = r²(1+χe), e := (|ξ|/sin|ξ|)²−1 ∈ [0,C|ξ|²], so m = q_0−r(x_0)² ≥ 0. In δ ≤ |ξ| ≤ 2δ we have r ≤ q_0^{1/2}, r ≤ 2δ, |∇^j(χe)| ≤ Cδ^{2−j}; hence |∇(r²χe)| ≤ Cδ²q_0^{1/2}, |∇²(r²χe)| ≤ Cδ². Further |∇(η𝒮)| ≤ Cηδ ≤ C√η q_0^{1/2} (as q_0 ≥ η𝒮 ≥ ηδ²), |∇²(η𝒮)| ≤ Cη. So the difference is ≤ C(√η+δ²). For g ∈ 𝒰 the function q and the Christoffel symbols change in C² (resp. C⁰) by ≤ C(η,δ)·(C⁴-radius of 𝒰).

Choose first η, then δ, then 𝒰 so small that the total difference is ≤ ϵ_1. This proves (a), c = θ_0h₀/4.

*(b).* On {r ≤ 3/4} one has |D^jq| ≤ C_jq^{1−j/2}, j ≥ 0 (in ξ-coordinates for |ξ| ≤ δ: the derivatives of order ≥ 3 come only from χ_Q, where q ≍ k^{−2}; for |ξ| ≥ δ, q ≥ ηδ²). So q^{1/2} is C-Lipschitz, q ≍ q(c) on B_g(c,ϱ) for small c_3, and |D^jΦ| ≤ C_jNq(c)^{ε₁/2−j/2} there. Next

(3.3) cNq(c)^{(ε₁−1)/2} ≤ Q(c) ≤ CNq(c)^{(ε₁−1)/2} for r(c) ≤ 3/4, c ∉ {|y| < t₀}.

The upper bound is clear (q ≤ 2). The lower one is clear for |ξ| ≥ δ since Q ≥ k ≥ N, q ≥ ηδ². For |ξ| ≤ δ, |∇Φ| = ½ε₁Nh₀q^{ε₁/2−1}|∇q|, and in y-units |∇q_y| ≥ c q_y^{1/2} for |y| ≥ t₀: off supp χ_Q, ∇q_y = 2((1+η)y′,ηy″); on supp χ_Q, |∇q_y| ≥ 2|y′|−C(r₀)η ≥ r₀/2. By (3.3), K = ϱQ ≍ Nq(c)^{ε₁/2}, which lies in [cN^{1−ε₁},CN] because q ≥ ck^{−2}. So |D_X^jΦ| ≤ C_jNq(c)^{ε₁/2} ≤ C_j′K, and 𝒥 ≥ cNq^{ε₁/2−1} ≥ θ_1K/ϱ².

*(c).* For |y| ≤ r₀/4: χ_Q = 0, Ψ = (|y′|²+η+η|y|²)^{ε₁/2}, ∇Ψ(0) = 0, D²Ψ(0) = ε₁η^{ε₁/2−1}diag(1+η,1+η,η,…,η) > 0; choose t₀ by continuity.

*(d).* There |ξ| ≥ 2δ, so q = r²+m_*, m_* = η(2δ²+κ²/k²) ≤ 7/16, q ≤ 1, and r∂_r(Φ/N) = h₀ε₁r²q^{ε₁/2−1} ≤ ½. So ∂_r(Φ/N−log r) ≤ −1/(2r) ≤ −2/3. ∎

*Remark.* The flat estimates above hold for every k̂ ≥ 0 (if p̂ ≠ 0). So for y ≠ 0, |y| ≤ 6, with ν = ∇Ψ/|∇Ψ| there is a Euclidean unit vector v ⊥ ν with

(3.4) D²Ψ(y)(ν,ν)+D²Ψ(y)(v,v) ≥ c; also c|y| ≤ |∇Ψ(y)| ≤ C|y| and |D^jΨ| ≤ C_j for |y| ≤ 6.

## 4. Inserting the profile

Let g ∈ 𝒰 be smooth and let a profile with constants c₀,(C_j) and fineness τ ≥ H^{−1/24} be given; N ≥ N_0. Distances and balls without index are Euclidean in the y-chart. 𝐈 := I_1∪…∪I_m. We may assume C_2 ≥ 1.

**4.1 Change of φ at the saddles.** Put χ(t) := 1 for t < 0. For L ≥ 1 and x := y−p_k let χ^L := χ(3+L^{−1}log(|x|/ρ_k)); so χ^L = 1 for |x| ≤ ρ_ke^{−2L}, χ^L = 0 for |x| ≥ ρ_ke^{−L}, and |D^jχ^L| ≤ C_jL^{−1}|x|^{−j} (j ≥ 1). Let 𝖣 := D²φ(p_k), e_− a unit eigenvector for −a₂, 𝖣̃ := A_kI−(A_k+a₂)e_−⊗e_− (eigenvalues −a₂, A_k,…,A_k), T_3 := φ−φ(p_k)−½𝖣(x,x), and

φ̃ := φ+χ^L·(½(𝖣̃−𝖣)(x,x)−T_3) on B_k (all k), φ̃ := φ elsewhere.

**Lemma 4.1.** There is L = L(n,c₀,C_2,C_3), e^{−L} ≤ 1/(8C_2), such that φ̃ = φ(p_k)+½𝖣̃(x,x) for |x| ≤ ρ_ke^{−2L}, φ̃ = φ for |x| ≥ ρ_ke^{−L}, and on B_k, with constants C_j′ depending on n,c₀,(C_j): |D^jφ̃| ≤ C_j′A_kρ_k^{2−j} (j ≥ 2), (c₀/2)A_k|x| ≤ |∇φ̃| ≤ C_2′A_k|x|, and for x ≠ 0, D²φ̃(ν,ν)+D²φ̃(v,v) ≥ (c₀/2)A_k for a unit v ⊥ ν = ∇φ̃/|∇φ̃|.

*Proof.* *Claim.* Let 𝖣′ be symmetric with 𝖣′e_− = −a₂e_−, with eigenvalues in [0,A] on e_−^⊥, the largest being A. Then for each unit ν there is a unit v ⊥ ν with 𝖣′(ν,ν)+𝖣′(v,v) ≥ A−a₂. Indeed let 𝖣′e_+ = Ae_+, e_+ ⊥ e_−, and ν = αe_−+βe_++γw with a unit w ⊥ e_−,e_+ (n ≥ 3). On V := span(e_−,e_+,w) the form 𝖣′ is diagonal with entries −a₂, A, 𝖣′(w,w). The planes V∩ν^⊥ and span(e_−,w) of V have a common unit vector 𝗆, and 𝖣′(𝗆,𝗆) ≤ 𝖣′(w,w). Let v ∈ V be a unit vector orthogonal to ν and 𝗆. Then 𝖣′(ν,ν)+𝖣′(v,v) = tr_V𝖣′−𝖣′(𝗆,𝗆) ≥ A−a₂.

By (S4), |D^jT_3| ≤ CA_kρ_k^{−1}|x|^{3−j} for j ≤ 3, |D^jT_3| ≤ C_jA_kρ_k^{2−j} for j ≥ 3. For |x| ≤ ρ_ke^{−L} put 𝖣_x := 𝖣+χ^L(x)(𝖣̃−𝖣); its eigenvalues are −a₂ (on e_−) and, on e_−^⊥, numbers in [c₀A_k,A_k] with maximum A_k. As φ̃ = φ(p_k)+½𝖣_x(x,x)+(1−χ^L)T_3,

∇φ̃ = 𝖣_xx+O(A_k|x|(L^{−1}+e^{−L})), D²φ̃ = 𝖣_x+O(A_k(L^{−1}+e^{−L})), |𝖣_xx| ≥ c₀A_k|x|.

The claim with 𝖣′ = 𝖣_x, A−a₂ = A_k−a₂ ≥ c₀A_k, and ν = 𝖣_xx/|𝖣_xx|+O((L^{−1}+e^{−L})/c₀) give the lower bounds if L is large. For j ≥ 2 and ρ_ke^{−2L} ≤ |x| ≤ ρ_ke^{−L}, |D^jφ̃| ≤ C_jA_k|x|^{2−j} ≤ C_je^{2Lj}A_kρ_k^{2−j}. ∎

**4.2 The glued envelope.** ∂I_i and ∂Q₀ lie in closure(Ω) ⊂ G; so closure(Q₀)∖G is a compact subset of the interior of 𝐈. On the open set 𝒢 := S^n∖(closure(Q₀)∖G) define

(4.1) Φ̂ := Hφ̃+Nh_1 on closure(Q₀)∩G (y-chart), Φ̂ := Φ on S^n∖Q₀.

By (S2) and (3.2) both formulas give H|y′|^{ε₁}+Nh_1 near ∂Q₀; so Φ̂ ∈ C^∞(𝒢). Moreover Φ̂ = Hφ̃+Nh_1 at all points of G at distance < r₀/4 from Q₀, since φ = |y′|^{ε₁} on G∖Q₀. Put Φ_i := Hℓ_i+Nh_1.

**Lemma 4.2 (islands).** Let c_4 := min(1/(2C_2), r₀/16).

- (a) If y ∉ I_i and dist(y,I_i) ≤ c_4τ, then y ∉ 𝐈, y ∈ G and Φ̂(y) ≥ Φ_i+½Hτ²dist(y,I_i). The sets {dist(·,I_i) ≤ c_4τ/2} are pairwise disjoint.
- (b) If y ∈ I_i and dist(y,∂I_i) ≤ c_4τ, then y ∈ G and Φ̂(y) ≤ Φ_i.

*Proof.* Let x_0 ∈ ∂I_i. As B_k ⊂ Ω, x_0 ∈ closure(Ω)∖⋃B_k and (S3) holds at x_0: A_0 := |∇φ(x_0)| ≥ τ², ρ(x_0) ≥ τ. As φ = ℓ_i on ∂I_i and φ > ℓ_i outside near x_0, 𝗇 := ∇φ(x_0)/A_0 is the outer unit normal of I_i. By (S3), |∇φ−∇φ(x_0)| ≤ C_2A_0|y−x_0|/ρ(x_0) ≤ A_0/2, so ∇φ·𝗇 ≥ A_0/2, on B(x_0,c_4τ) closed. The points in (a),(b) are at distance ≥ ρ_k−ρ_ke^{−L}−c_4τ > 0 from {φ̃ ≠ φ}∩B_k, so φ̃ = φ there, and Φ̂ = Hφ+Nh_1 (distance to Q₀ ≤ c_4τ < r₀/4).

(b) Let x_0 be a point of ∂I_i nearest to y, d = |y−x_0|. The ball B(y,d) lies in I_i, so y = x_0−d𝗇 and φ(y) ≤ ℓ_i−A_0d/2.

(a) Let x_0 ∈ ∂I_i be nearest to y, d = |y−x_0|; then y = x_0+d𝗇, φ(y) ≥ ℓ_i+A_0d/2. Suppose x_0+t𝗇 ∈ I_l for some t ∈ (0,d], l ≠ i, and take t minimal; y_0 := x_0+t𝗇 ∈ ∂I_l, and ∇φ(y_0) is a positive multiple of the outer normal 𝗇′ of I_l at y_0. From ∇φ(y_0)·𝗇 > 0 we get 𝗇·𝗇′ > 0, so x_0+t′𝗇 ∈ I_l for t′ < t close to t, a contradiction. Hence y ∉ 𝐈. If dist(y,I_i), dist(y,I_l) ≤ c_4τ/2 with l ≠ i, some y′ ∈ I_l has dist(y′,I_i) ≤ c_4τ, contradicting what was proved. ∎

**4.3 Good and critical centres.** Fix R_w < 3/4 and 𝒲 := {x ∈ S^n : r(x) ≤ R_w}∖int 𝐈. For a constant C_♯ let

𝒞_0 := {|y| ≤ C_♯H^{−1/2}Λ^{1/2}}, 𝒞_k := {|y−p_k| ≤ C_♯(HA_k)^{−1/2}Λ^{1/2}} (k = 1,2,…).

**Lemma 4.3.** There are constants C_♯,c_5 and constants C_j′,b_1 such that for 0 < s ≤ (1−ε₁)/4 and N ≥ N_0(s) every centre c ∈ 𝒲∖⋃_{k≥0}𝒞_k is (ϱ,θ)-good for Φ̂ with some ϱ ∈ [N^{−2},1], θ ∈ (0,1], such that Kθ³ ≥ Λ, K ≤ N^4. If c is in the chart and |y(c)| < 4, then ϱ = κρ/k where either B(c,2ρ)∩𝐈 = ∅, or 4θρ ≤ c_4τ/2.

*Proof.* **Criterion.** Let |y(c)| < 4, 0 < ρ ≤ 1, Φ̂ = Hφ̂+const on B(c,2ρ), a := |∇φ̂(c)|, |D^jφ̂| ≤ C_jaρ^{1−j} on B(c,2ρ) (j ≥ 1), and D²φ̂(c)(ν,ν)+D²φ̂(c)(v,v) ≥ θ̂a/ρ, v ⊥ ν = ∇φ̂(c)/a, with (Ha)²θ̂ ≥ Λ^{1/2}, θ̂ ≥ N^{−1}. *Then c is (κρ/k,θ)-good for every θ ≤ θ̂/8, ½Hρa ≤ K ≤ 2Hρa, b ≥ ½.* Indeed by (1.1) the g_N-normal coordinates at c scaled by ρ are y = c+ρ𝖤X+O(N^{−2}) with all derivatives, 𝖤 = orthogonal+O(N^{−2}); this gives the derivative bounds. Q_y² = κ²+H²a²(1+O(N^{−2})), and Ha ≥ Λ^{1/4} ≥ 1. In 𝒥 the covariant Hessian differs from HD²φ̂ by O(N^{−2}Ha), unit vectors change by O(N^{−2}), and the factor |∇Φ̂|²/Q_y² differs from 1 by ≤ κ²/(Ha)²+O(N^{−2}); so 𝒥_{g_N}(Φ̂;c) ≥ Hθ̂a/ρ−CH(a/ρ)((Ha)^{−2}+N^{−2}) ≥ ½Hθ̂a/ρ ≥ (θ̂/4)K/ρ². ∎(Criterion)

Below "c" also denotes y(c), and c, c′ in estimates are constants. In each case Kθ³ is computed with K ≥ ½Hρa.

**(0)** *c outside {|y| < 4}.* As q^{1/2} ≤ C dist_g(c,p) there, for small c_3 the ball B_g(c,ϱ) of Lemma 3.1(b) does not meet Q₀, so Φ̂ = Φ there, θ = θ_1, K ≥ cN^{1−ε₁} ≥ Λθ_1^{−3}.

**(1)** *|c| < 4, d := dist(c,Q₀) > c_6τ* (c_6 is fixed in (2)). Let ρ := min(d/2,|c|/8). Then B(c,2ρ)∩Q₀ = ∅ (closures may touch), φ̂ = Ψ. By (3.4), a ≍ |c|; as ρ ≤ |c|/8, ρ ≤ 1, |D^jΨ| ≤ C_j ≤ C_j′|c|ρ^{1−j} for j ≥ 2; and the Hessian condition holds with θ̂ = c′ρ/|c|. If ρ = |c|/8: θ̂ = const, a ≥ c′C_♯H^{−1/2}Λ^{1/2}, (Ha)² ≥ c′C_♯²HΛ, Kθ̂³ ≥ c′H|c|² ≥ c′C_♯²Λ. If ρ = d/2 < |c|/8: then |c| ≥ r₀/2 (otherwise d ≥ r₀−|c| ≥ |c|, so ρ = |c|/8), θ̂ ≥ c′τ, Kθ̂³ ≥ c′Hτ⁴.

**(2)** *|c| < 4 and either c ∈ closure(Ω)∖⋃B_k (put c* := c), or c ∉ closure(Q₀), dist(c,Q₀) ≤ c_6τ (let c* ∈ ∂Q₀ be nearest to c).* (S3) holds at c*; ρ* := ρ(c*) ≥ τ, A* := |∇φ(c*)| ≥ τ². Put c_7 := min(1/(16C_2), r₀/32), c_6 := c_7, ρ := c_7ρ*. Then |c−c*| ≤ ρ, B(c,2ρ) ⊂ B(c*,3c_7ρ*) ⊂ G. On B(c*,ρ*/(2C_2)) one has |∇φ| ≥ A*/2. So p_k ∉ B(c*,ρ*/(2C_2)); also |c*−p_k| ≥ ρ_k. Hence {|y−p_k| ≤ ρ_ke^{−L}} does not meet B(c*,3c_7ρ*): if ρ_k ≥ ρ*, its distance from c* is ≥ ρ_k(1−e^{−L}) > ρ*/2; if ρ_k < ρ*, it is ≥ ρ*/(2C_2)−ρ*/(8C_2) > 3c_7ρ*. So φ̂ = φ on B(c,2ρ), a ∈ [A*/2,2A*], and |D^jφ| ≤ C_jA*(ρ*)^{1−j} ≤ C_j′aρ^{1−j}. Hessian condition: in the first case (S3) gives it with θ̂ = c_7τ. In the second case φ = |y′|^{ε₁} near c, with v = e_ϑ: D²φ(ν,ν)+D²φ(v,v) = ε₁²|y′|^{ε₁−2} = ε₁a/|y′| ≥ (ε₁/2)a, so θ̂ = ε₁ρ/2 ≥ ½ε₁c_7τ. In both cases Ha ≥ ½Hτ²; choose θ := c_5τ, c_5 small: then Kθ³ ≥ c′Hτ·τ²·τ³ = c′Hτ⁶, and 4θρ ≤ c_4τ/2.

**(3)** *c ∈ B_k∖𝒞_k, x := c−p_k, d := ρ_k−|x| > c_7τ.* Let ρ := ¼min(d,|x|), φ̂ = φ̃ on B(c,2ρ) ⊂ B_k (so B(c,2ρ)∩𝐈 = ∅). By Lemma 4.1 a ≍ A_k|x|, |D^jφ̃| ≤ C_j′A_kρ_k^{2−j} ≤ C_j″aρ^{1−j}, and the Hessian condition holds with θ̂ = c′ρ/|x|. (Ha)² ≥ c′(HA_k|x|)² ≥ c′C_♯²HA_kΛ. If ρ = |x|/4: θ̂ = const, Kθ̂³ ≥ c′HA_k|x|² ≥ c′C_♯²Λ. If ρ = d/4: θ̂ ≥ c′τ, Kθ̂³ ≥ c′HA_kρ⁴ ≥ c′Hτ⁶.

**(4)** *c ∈ B_k∖𝒞_k, d = ρ_k−|x| ≤ c_7τ.* Let c* ∈ ∂B_k be nearest to c, |c−c*| = d. c* ∈ closure(Ω)∖⋃B_l since the B_l are open and disjoint. Choose ρ := c_7ρ(c*) as in (2); again φ̂ = φ on B(c,2ρ), a ≍ |∇φ(c*)| ≥ τ². By (S4) at c: D²φ(ν,ν)+D²φ(v,v) ≥ c₀A_k and a ≤ C_2A_k|x| ≤ C_2A_k; so θ̂ = (c₀/C_2)ρ ≥ c′τ; take θ := c_5τ, as in (2).

All cases: since τ ≥ H^{−1/24}, Hτ⁶ ≥ H^{3/4} ≥ cN^{3(1−ε₁)/4}, which exceeds CΛ if s ≤ (1−ε₁)/4 and N is large; and C_♯ is chosen so that c′C_♯²Λ·8^{−3} ≥ Λ in (1),(3). The condition (Ha)²θ̂ ≥ Λ^{1/2} holds in all cases. Finally ρ ≥ c′min(τ,H^{−1/2}Λ^{1/2},(HA_k)^{−1/2}Λ^{1/2}) ≥ N^{−2/3} (A_k ≤ τ^{−4}) and Ha ≤ CHτ^{−4} ≤ N^{3/2}, so ϱ ≥ N^{−2}, K ≤ N^4. The cases cover 𝒲. ∎

**4.4 The family of waves.**

**Proposition 4.4.** There is an exponent Γ_0 depending only on n such that for all J_0,D there are s > 0 and N_0 with the following property for N ≥ N_0. For every c ∈ 𝒲 there are W_{c,1},…,W_{c,n} ∈ C_c^∞(𝒢;ℂ) (extended by 0 to S^n) with

- (W1) |D^jW_{c,l}| ≤ N^{Γ_0(j+1)}e^{Φ̂} for j ≤ J_0+2; the support lies in B_g(c,N^{−s/8});
- (W2) |D^j(Δ_g+λ)W_{c,l}| ≤ N^{−D}e^{Φ̂} for j ≤ J_0;
- (W3) among the 2n functions Re W_{c,l}, Re(iW_{c,l}) there are n+1 whose 1-jets at c (value and gradient) have a determinant of modulus ≥ N^{−Γ_0}e^{(n+1)Φ̂(c)};
- (W4) if x ∈ I_i ∩ supp W_{c,l}, then x ∈ 𝒢 and Φ̂(x) ≤ Φ_i.

*Proof.* First fix s: s ≤ s_0(J_0+2,D+30+8J_0,n,ε₁) of Lemma 2.4, s ≤ (1−ε₁)/8 and s ≤ 1/100. Then choose T with Ts/8 ≥ D+30+8J_0, T ≥ 2J_0+4.

*Good centres (c ∉ ⋃𝒞_k).* Take (ϱ,θ) from Lemma 4.3, ψ := (Φ̂−Φ̂(c))/K in the coordinates X, x = exp_c(ϱX), the functions w_l of Corollary 2.3 (with J_0+2 for J_0), and W_{c,l} := e^{Φ̂(c)}w_l. Since e^{Φ̂(c)}e^{Kψ} = e^{Φ̂} and Δ_g+λ = ϱ^{−2}𝓛, (2.3) with ϱ^{−1} ≤ N², K ≤ N^4 gives (W1) with Γ_0 = 9 and (W2); here Λ^{−T/8} = N^{−sT/8} and e^{−Λ^{1/2}/16} is smaller than every power of N. The support is contained in |X| ≤ 2r_c ≤ 2θΛ^{−1/4}. (W3) is (2.4); passing from X to atlas coordinates multiplies gradients by ϱ^{−1} ≥ 1 and by a matrix bounded together with its inverse. (W4): let x ∈ I_i∩supp W_{c,l}. Then |y(c)| < 4 and B(c,2ρ)∩𝐈 ≠ ∅, so by Lemma 4.3 |y(x)−y(c)| ≤ 4θΛ^{−1/4}ρ ≤ c_4τ/2. As c ∉ int 𝐈, the segment from y(c) to y(x) meets ∂I_i, so dist(y(x),∂I_i) ≤ c_4τ, and Lemma 4.2(b) applies.

*Critical centres near 0.* Let |c| ≤ C_♯H^{−1/2}Λ^{1/2}, H̃ := H, X = H^{1/2}(y−c), a := |∇Ψ(c)| ≤ C|c|, e a unit vector with ∇Ψ(c) = ae, e′ ⊥ e, ω = e+ie′, f(Z) := H^{1/2}aZ (σ = 0). The coefficient is ≤ CC_♯Λ^{1/2}. For |X| ≤ 2Λ we are in {|y| ≤ 2t₀}, where D²Ψ ≥ cI; so

Φ̂(y)−Φ̂(c) = H(Ψ(y)−Ψ(c)) ≥ H∇Ψ(c)·(y−c)+(c/2)H|y−c|² = Re f(Z)+(c/2)|X|².

*Critical centres near p_k.* Let |c−p_k| ≤ C_♯(HA_k)^{−1/2}Λ^{1/2}, H̃ := HA_k; by (S4) and (1.2), H̃ ∈ [Hτ²,Hτ^{−4}] ⊂ [N^γ,N^4] (Hτ² ≥ H^{11/12}). For |X| ≤ 2Λ, X = H̃^{1/2}(y−c), we have |y−p_k| ≤ CΛH^{−11/24} ≤ τe^{−2L} ≤ ρ_ke^{−2L}, so there φ̃ = φ(p_k)+½𝖣̃(y−p_k,y−p_k). Write c−p_k = x_1e_−+x_⊥, x_⊥ ⊥ e_−; let e := e_−, e′ := x_⊥/|x_⊥| (any unit vector ⊥ e_− if x_⊥ = 0), ω := e+ie′, Z = ω·X, α := a₂/A_k ∈ [c₀,1−c₀], and

f(Z) := βZ−(σ/2)Z², β := H̃^{1/2}(−αx_1−i|x_⊥|), σ := (1+α)/2.

Then |β| ≤ CΛ^{1/2}. With X = X_ee+X_{e′}e′+X^⊥: Re f = H̃^{1/2}(−αx_1X_e+|x_⊥|X_{e′})−(σ/2)(X_e²−X_{e′}²), and

Φ̂(y)−Φ̂(c) = H̃^{1/2}(−αx_1X_e+|x_⊥|X_{e′})+½(−αX_e²+X_{e′}²+|X^⊥|²),

(4.2) Φ̂(y)−Φ̂(c)−Re f = ½(σ−α)X_e²+½(1−σ)X_{e′}²+½|X^⊥|² ≥ ¼(1−α)|X|² ≥ (c₀/4)|X|².

In both critical cases Corollary 2.5 applies with ψ(X) = Φ̂(y)−Φ̂(c) (and with D+30+8J_0, J_0+2 instead of D, J_0); put W_{c,l} := e^{Φ̂(c)}w_l. As Δ_g+λ = (k/κ)²(Δ_{g_N}+κ²) and an x-derivative is ≤ CN·H̃^{1/2} ≤ N^4 times an X-derivative, (W1)–(W3) follow. The supports have y-radius ≤ 2ΛH̃^{−1/2}, lie in {|y| ≤ 2t₀} or in B_k, and do not meet 𝐈. The radius bound in (W1): 2r_cϱ ≤ 2Λ^{−1/4} for good centres. ∎

## 5. The approximate eigenfunction

**5.1 Definition.** Let g,R,R′ be as in Proposition 1. Fix R < R_1 < R_2 < R_c < R_w < t_2 < R′ (< 3/4). Choose h_1 in Section 3.2 so that Φ = N log r at r = R_c. By Lemma 3.1(d)

(5.1) Φ ≥ N log r+(N/3)(R_c−r) for ½ ≤ r ≤ R_c, Φ ≤ N log r−(N/3)(r−R_c) for R_c ≤ r ≤ 3/4.

Let χ_* be a smooth function of r, χ_* = 0 for r ≤ R_1, χ_* = 1 for r ≥ R_2.

*The positive solution w₀.* Let w₀ solve Δ_gw₀+λw₀ = 0 in {|y| < 4}, w₀ = 1 for |y| = 4, i.e. (Δ_{g_N}+κ²)w₀ = 0 in the y-chart. *For N ≥ N_0, w₀ exists, 3/4 ≤ w₀ ≤ 5/4, and |D_y^jw₀| ≤ C_j.* Indeed for the flat metric ζ := cos(y_1/8) satisfies Δζ+κ²ζ = 0 and ζ ≥ cos(1/2) > 0 for |y| ≤ 4, so κ² is below the first Dirichlet eigenvalue and Δ+κ² obeys the maximum principle; for the flat solution w^♭ we get w^♭−1 ≥ 0 since (Δ+κ²)(w^♭−1) = −κ² < 0, and w^♭ ≤ ζ/cos(1/2) ≤ 1.15. By (1.1) g_N → δ in C^∞, so w₀ → w^♭ in C^∞({|y| ≤ 4}).

*Collars.* t_1 := (log N)²/(Hτ²); by (1.2), t_1/τ ≤ (log N)²H^{−7/8} → 0, so 4t_1 ≤ c_4τ/2. Let χ_i ∈ C_c^∞ be 1 on {dist(y,I_i) ≤ t_1}, 0 on {dist(y,I_i) ≥ 2t_1}, |D_y^jχ_i| ≤ C_jt_1^{−j}. By Lemma 4.2 the supports are pairwise disjoint and

(5.2) Φ̂ ≥ Φ_i+½(log N)² where Dχ_i ≠ 0; Φ̂ ≥ Φ_i on {0 < dist(y,I_i) ≤ 2t_1}.

*Exponents.* Γ_0 from Proposition 4.4; M_1 := (2n+5)Γ_0+n+10; Γ_1 := nM_1+Γ_0+3; Γ_2 := Γ_1+Γ_0+3; Γ_3 := Γ_1+Γ_0+4. Let 𝒞 be a maximal N^{−M_1}-separated subset of 𝒲; #𝒞 ≤ CN^{nM_1}. M := N^{Γ_1}. For complex numbers |γ_{c,l}| ≤ 1 put

(5.3) U := χ_*u_N−MΣ_ie^{Φ_i}χ_iw₀+U_w, U_w := Re Σ_{c∈𝒞}Σ_{l=1}^nγ_{c,l}W_{c,l}.

*Weight.* Φ^♯ := Φ̂ on {r ≤ 3/4}∖𝐈, Φ^♯ := Φ_i on I_i, and

𝖶 := 1_{r≥R_1}r^N+1_{r≤3/4}e^{Φ^♯}+MΣ_ie^{Φ_i}1_{dist(y,I_i)≤2t_1}.

**Lemma 5.1.** For N ≥ N_0 and all choices of the γ_{c,l}:

- (a) |D^jU| ≤ N^{Γ_2(j+1)}𝖶 (j ≤ J_0+2); |D^jU_w| ≤ N^{Γ_1−2+Γ_0j}e^{Φ^♯}, and supp U_w ⊂ {r < t_2};
- (b) |D^j(Δ_g+λ)U| ≤ N^{−D+Γ_1}𝖶 (j ≤ J_0);
- (c) U = u_N on {r ≥ t_2};
- (d) U ≤ −½Me^{Φ_i} < 0 on I_i.

*Proof.* (W1),(W4) and #𝒞 give the bound for U_w, on I_i with e^{Φ̂(x)} ≤ e^{Φ_i}; the supports have radius ≤ N^{−s/8} and centres with r ≤ R_w < t_2. For r ≥ R_1 ≥ ½, |D^ju_N| ≤ C_jN^jr^N. An x-derivative of χ_iw₀ costs ≤ CN(1+t_1^{−1}) ≤ N^{5/2}. This proves (a), (c). (d): on I_i, χ_* = 0, χ_i = 1, w₀ ≥ 3/4 and |U_w| ≤ N^{−2}Me^{Φ_i}.

(b) Since g = g_* on {r ≥ R}, (Δ_g+λ)(χ_*u_N) = [Δ_g,χ_*]u_N lives in R_1 ≤ r ≤ R_2, where by (5.1) r^N ≤ e^{Φ−(N/3)(R_c−R_2)}. Next (Δ_g+λ)(χ_iw₀) = 2⟨∇χ_i,∇w₀⟩+w₀Δ_gχ_i lives where Dχ_i ≠ 0, where Me^{Φ_i} ≤ N^{Γ_1}e^{−(log N)²/2}e^{Φ̂}. Both are smaller than every power N^{−D}e^{Φ^♯}, with j derivatives. The waves contribute ≤ n#𝒞N^{−D}e^{Φ^♯} ≤ N^{−D+Γ_1−1}e^{Φ^♯} by (W2),(W4). ∎

**Lemma 5.2 (lower bound of the 1-jet).** There is an exponent B depending only on n such that for N ≥ N_0 the coefficients |γ_{c,l}| ≤ 1 can be chosen with

(5.4) |U(x)|+|∇U(x)| ≥ N^{−B}𝖶(x) for all x ∈ S^n.

*Proof.* **Step 1 (minors near a centre).** For c ∈ 𝒲, |∇Φ̂| ≤ N^7 on B_g(c,N^{−7}) (Lemma 4.3 and (3.1) for good centres: |∇Φ̂| ≤ CK/ϱ; the critical centres are clear). Let dist(x,c) ≤ N^{−M_1}. The 1-jets of the W_{c,l} at points of the segment are ≤ N^{2Γ_0+1}e^{Φ̂(c)}, their derivatives ≤ N^{3Γ_0+1}e^{Φ̂(c)}. So the minor of (W3) changes between c and x by at most C N^{(2Γ_0+1)n+3Γ_0+1−M_1}e^{(n+1)Φ̂(c)} ≤ ½N^{−Γ_0}e^{(n+1)Φ̂(c)}. Hence at x it is ≥ N^{−Γ_0−1}e^{(n+1)Φ̂(x)} in modulus. By maximality of 𝒞 every x ∈ 𝒲 has such a centre c = c(x) ∈ 𝒞.

**Step 2 (one point).** Let the γ_{c,l} be independent and uniformly distributed in the unit disc. Let x ∈ 𝒲 and 𝖩(x) := (U(x),∇U(x)) ∈ ℝ^{1+n}. Fix all γ except γ_{c(x),1},…,γ_{c(x),n}. Since Re(γW) = Re γ·Re W+Im γ·Re(iW), 𝖩(x) = v+𝖳γ⃗ with v fixed, γ⃗ ∈ ℝ^{2n} uniform in a product of discs and a matrix 𝖳 having an (n+1)-minor as in Step 1. Fixing the other n−1 real variables and changing variables,

(5.5) P(|𝖩(x)| ≤ ϵ) ≤ C(n)ϵ^{n+1}N^{Γ_0+1}e^{−(n+1)Φ̂(x)}, whatever v is.

**Step 3 (𝖶 is locally almost constant).** 𝖶(z) ≤ 8𝖶(x) if dist(x,z) ≤ N^{−8}. In fact N log r and Φ^♯ are Lipschitz with constant ≤ N^7 (Φ^♯ is continuous across ∂I_i), and where an indicator function in 𝖶 jumps the corresponding term is dominated by another one: at r = R_1 by e^Φ, at r = 3/4 by r^N (see (5.1)), at dist(y,I_i) = 2t_1 by e^{Φ̂} (see (5.2)).

**Step 4 (covering).** Let 𝒲_1 := {x ∈ 𝒲 : 𝖶(x) ≤ N^{Γ_3}e^{Φ^♯(x)}}; on 𝒲, Φ^♯ = Φ̂. Let Γ_4 := Γ_0+1+(n+1)(Γ_3+3Γ_2+3), M_0 := Γ_4+10, B′ := M_0−3Γ_2−2, and let 𝒩 be a maximal N^{−M_0}-separated subset of 𝒲_1, #𝒩 ≤ CN^{nM_0}. By (5.5) with ϵ = 2N^{−B′}𝖶(x′) ≤ 2N^{Γ_3−B′}e^{Φ̂(x′)},

P(∃x′ ∈ 𝒩: |𝖩(x′)| ≤ 2N^{−B′}𝖶(x′)) ≤ C N^{nM_0+Γ_0+1+(n+1)(Γ_3−B′)} ≤ C N^{−M_0+Γ_4} < 1.

Fix γ outside this event. For x ∈ 𝒲_1 there is x′ ∈ 𝒩 with dist ≤ N^{−M_0}; by Lemma 5.1(a) (j = 2) and Step 3, |𝖩(x)−𝖩(x′)| ≤ CN^{−M_0+3Γ_2}𝖶(x′) ≤ N^{−B′}𝖶(x′). So |𝖩(x)| ≥ N^{−B′}𝖶(x′) ≥ N^{−B′−1}𝖶(x).

**Step 5 (points outside 𝒲_1).** (i) x ∈ I_i: 𝖶 ≤ 2Me^{Φ_i} ≤ 4|U| by Lemma 5.1(d).

(ii) x ∈ 𝒲∖𝒲_1, x ∉ 𝐈. If 0 < dist(y,I_i) ≤ 2t_1, then r(x) < R_1 and 𝖶 ≤ (1+M)e^{Φ̂} by (5.2), so x ∈ 𝒲_1, a contradiction. So 𝖶 = 1_{r≥R_1}r^N+e^{Φ̂} > N^{Γ_3}e^{Φ̂}; hence r ≥ R_1 and r^N ≥ ½N^{Γ_3}e^{Φ̂} > e^Φ, so r > R_c by (5.1), and U = u_N+U_w near x. On the round sphere

(5.6) |∇u_N|² = N²(r^{2N−2}−u_N²)

(the Euclidean gradient of Re z^N has length Nr^{N−1} and radial part Nu_N). So u_N²+|∇u_N|² ≥ r^{2N−2} ≥ r^{2N}, while |U_w|+|∇U_w| ≤ 2N^{Γ_1−2+Γ_0}e^{Φ̂} ≤ 4N^{−6}r^N. Thus |U|+|∇U| ≥ ½r^N ≥ 𝖶/4.

(iii) r(x) > R_w: the same argument, since by (5.1) |U_w|+|∇U_w| ≤ N^{Γ_1+Γ_0}e^{−(N/3)(R_w−R_c)}r^N, and 𝖶 ≤ 2r^N.

(Atlas norms and metric norms differ by constants.) So (5.4) holds with B := B′+2. ∎

## 6. The exact correction

(The scheme is that of [S], Section 4, written there for n = 3 and a scalar conductivity; here for all n ≥ 3.)

**Proposition 6.1.** Let g be a smooth metric on S^n with g = g_* on {r ≥ R}, R < t_2 < t_3 < 3/4, and let exponents B,Γ_2 ≥ 1 be given. For all m,P ∈ ℕ there are J_0,D′ depending only on n,m,P,B,Γ_2 such that for N ≥ N_0: if U ∈ C^∞(S^n;ℝ) and 𝖶: S^n → (0,∞) satisfy (5.4), |D^jU| ≤ N^{Γ_2(j+1)}𝖶 (j ≤ J_0+2), |D^j(Δ_g+λ)U| ≤ N^{−D′}𝖶 (j ≤ J_0) and U = u_N on {r ≥ t_2}, then there are a smooth metric ĝ and v̂ ∈ C^∞(S^n), ½ ≤ v̂ ≤ 2, such that f := U/v̂ satisfies −Δ_ĝf = λf, and

‖ĝ−g‖_{C^m}+‖v̂−1‖_{C^m} ≤ N^{−P}; ĝ = g_*, v̂ = 1, f = u_N on {r ≥ t_3}.

In particular f and U have the same sign at every point.

*Proof.* Gradients, divergences and norms are those of g. Γ_6,Γ_7,Γ_8 are exponents depending on n,B,Γ_2 only; constants are absorbed by powers of N.

**Step 1 (two scalar coefficients).** 𝖱 := (Δ_g+λ)U, 𝖣 := λU²+|∇U|² ≥ ½(|U|+|∇U|)² ≥ cN^{−2B}𝖶² > 0, F := 𝖱/𝖣,

b := 1−FU, s := 1−FU+λ^{−1}div(F∇U).

Then (6.1) div(b∇U)+λsU = 0: the left side is ΔU−U∇F·∇U−F|∇U|²−FUΔU+λU−λFU²+U∇F·∇U+UFΔU = 𝖱−F𝖣 = 0. Every term of D^j(𝖣^{−1}) is a constant times 𝖣^{−1−i}D^{j_1}𝖣⋯D^{j_i}𝖣, j_1+…+j_i = j, i ≤ j; |D^a𝖣| ≤ N^{C(a+1)}𝖶², so |D^j(𝖣^{−1})| ≤ N^{C(j+1)}𝖶^{−2}. The powers of 𝖶 cancel and

(6.2) ‖b−1‖_{C^j}+‖s−1‖_{C^j} ≤ N^{−D′+Γ_6(j+1)} for j ≤ J_0−1. Moreover b = s = 1 where 𝖱 = 0, in particular on {r ≥ t_2}.

**Step 2 (a positive factor).** Let 𝗉 := n/(n−2), 𝗊 := (n+2)/(n−2), so 𝗊+1 = 2𝗉. *There is a smooth v > 0 with*

(6.3) −div(b∇v)+λ(b^𝗉v^𝗊−sv) = 0, ‖v−1‖_{C^j} ≤ N^{−D′+Γ_7(j+1)} for j ≤ J_0−3.

Let ϵ := sup|b^𝗉−1|+sup|s−1|. For a constant v = 1±C_nϵ the left side is λv(b^𝗉v^{4/(n−2)}−s), which for suitable C_n (and ϵ ≤ ϵ(n)) is > 0 for the sign + and < 0 for the sign −. These are a super- and a subsolution of (6.3); monotone iteration gives a solution v ∈ [1−C_nϵ,1+C_nϵ], smooth by elliptic regularity. h := v−1 satisfies −div(b∇h) = −λ(b^𝗉(1+h)^𝗊−s(1+h)). Since b is close to 1 in C^{J_0−2}, the L^p- and Schauder estimates hold with constants independent of N: ‖h‖_{C^{1,1/2}} ≤ C(λϵ+‖h‖_{C⁰}) ≤ Cλϵ, and, as long as ‖h‖_{C^{i,1/2}} ≤ 1,

‖h‖_{C^{i+2,1/2}} ≤ C_iλ(‖b−1‖_{C^{i+1}}+‖s−1‖_{C^{i+1}}+‖h‖_{C^{i,1/2}}).

Induction on i and (6.2) give (6.3), when D′ is large.

*Division identity.* For every smooth v > 0 and u := U/v: bv²∇u = b(v∇U−U∇v), so by (6.1)

(6.4) div(bv²∇u)+λ(sv²+λ^{−1}v div(b∇v))u = 0.

**Step 3 (cut-off and repair of the determinant).** Let t_2 < a < a′ < t_3, χ_0 a smooth function of r, χ_0 = 1 for r ≤ a, χ_0 = 0 for r ≥ a′. Put

v̂ := 1+χ_0(v−1), f := U/v̂, q̂ := bv̂², ρ̂ := sv̂²+λ^{−1}v̂ div(b∇v̂).

By (6.4), div(q̂∇f)+λρ̂f = 0 on S^n. For r < a, (6.3) gives ρ̂ = b^𝗉v^{𝗊+1} = q̂^𝗉; for r > a′, q̂ = ρ̂ = 1. So ζ := (ρ̂^{n−2}q̂^{−n})^{1/(n−1)} is a smooth positive function, equal to 1 off 𝖠 := {a ≤ r ≤ a′}, and q̂−1, ρ̂−1, ζ−1 are ≤ N^{−D′+Γ_8(j+1)} in C^j, j ≤ J_0−5.

On {t_2 < r < t_3} we have f = u_N/v̂ and, by (5.6), |∇u_N| ≥ N r^{N−1}(1−r²)^{1/2} ≥ ½Nr^N; hence |∇f| ≥ ½|∇u_N|−4|∇v̂|r^N ≥ (N/8)r^N, |D^j∇f| ≤ C_jN^{j+1}r^N. So P^⊥ := I−|∇f|^{−2}∇f⊗∇f (the projection onto ∇f^⊥) is smooth there with |D^jP^⊥| ≤ C_jN^j. Define the g-symmetric positive endomorphism field

A := q̂(I+(ζ−1)P^⊥) on {t_2 < r < t_3}, A := q̂I elsewhere.

It is smooth, A∇f = q̂∇f, and det A = q̂^nζ^{n−1} = ρ̂^{n−2} everywhere. Let ĝ(X,Y) := ρ̂ g(A^{−1}X,Y). Then det_gĝ = ρ̂^n/det A = ρ̂², so dV_ĝ = ρ̂dV_g, ∇_ĝw = ρ̂^{−1}A∇w, and

(6.5) Δ_ĝw = ρ̂^{−1}div_g(A∇_gw) for all w; Δ_ĝf = ρ̂^{−1}div(q̂∇f) = −λf.

(This is where n ≥ 3 enters: det A = ρ̂^{n−2} can be prescribed.) On {r ≥ t_3}: ĝ = g = g_*, v̂ = 1. Finally ‖ĝ−g‖_{C^m} ≤ N^{−D′+Γ_8(m+2)+m+1}. Take J_0 := m+10 and D′ large. ∎

## 7. Sign change, simplicity, proof of Proposition 1

**Lemma 7.1.** The circle 𝒦 = {|y′| = 5/16, y″ = 0} contains a point of Ω.

*Proof.* 𝒦 ⊂ Q₀ is connected and the I_i are disjoint compact sets. So otherwise 𝒦 ⊂ I_1, say. Let 𝕏 := {|y′| ≤ 6/5, |y″| ≤ 6/5} and let Θ: 𝕏 → ℝ be φ on Ω, ℓ_i on I_i, |y′|^{ε₁} on 𝕏∖Q₀; Θ is continuous. Outside I_i, near I_i, it is > ℓ_i with nonzero gradient (Lemma 4.2, for φ). On 𝕏∖(𝐈∪{y′ = 0}) it is smooth and by (S3),(S4) its critical points are the p_k, nondegenerate of index 1. Near {|y″| = 6/5} the gradient is tangential to this part of ∂𝕏, near {|y′| = 6/5} it points outwards. Θ has no local maximum in Ω and none at ∂I_i relative to closure(Ω), so Θ ≤ 1 on Q₀. Hence 𝕏^a := {Θ ≤ a} equals 𝕏 for a = (6/5)^{ε₁}. Let Crit be the finite set of the values 0, ℓ_i, φ(p_k).

*Claim: for a < b not in Crit, H_1(𝕏^a;ℤ) → H_1(𝕏^b;ℤ) is injective.* If [a,b]∩Crit = ∅, the flow of −∇Θ/|∇Θ|² deforms 𝕏^b into 𝕏^a. If c₁ ∈ Crit is the only critical value in [a,b] and a,b are close to c₁, then (Milnor, Morse Theory, Theorem 3.2) 𝕏^b is homotopy equivalent rel 𝕏^a to the disjoint union of 𝕏^a∪(one 1-cell for each p_k with φ(p_k) = c₁), of the I_i with ℓ_i = c₁, and of {y′ = 0}∩𝕏 if c₁ = 0 (near I_i the set {Θ ≤ ℓ_i+ϵ} is I_i with a collar ≅ ∂I_i×[0,1] attached, since ∇Θ ≠ 0 there, and {Θ < ℓ_i} has no points near I_i; similarly for the axis). For Y′ = Y∪(1-cells), H_2(Y′,Y) = 0, so H_1(Y) → H_1(Y′) is injective by the exact sequence of the pair. The claim follows by composition.

As 𝕏 is convex, H_1(𝕏^a) = 0 for every a ∉ Crit. Take a = ℓ_1+ϵ, 0 < ϵ < c_4τ³/4, a ∉ Crit. By Lemma 4.2(a) (for φ) Θ ≥ ℓ_1+c_4τ³/4 > a at distance c_4τ/2 from I_1. So the component of 𝕏^a containing 𝒦 ⊂ I_1 lies in {dist(y,I_1) < c_4τ/2} ⊂ {y′ ≠ 0}. Its H_1 is a direct summand of H_1(𝕏^a) = 0, so 𝒦 is null-homologous in it, hence in {y′ ≠ 0}; but its winding number around {y′ = 0} is ±1, a contradiction. ∎

**Lemma 7.2 (sign change).** Let U be as in Lemma 5.2 and ĝ,v̂,f as in Proposition 6.1 (m ≥ 2, P ≥ 3). For N ≥ N_0 there is a ball 𝔹 = B(y_1,t) ⊂ Ω∩𝒵 on which f takes positive and negative values.

*Proof.* **Choice of the ball.** Let y_* ∈ 𝒦∩Ω. We find y_1, t = c_9τ (c_9 > 0 a constant) and a unit vector 𝗇 such that B(y_1,t) ⊂ Ω∩𝒵 and

(7.1) φ̃(z_+)−φ̃(z_−) ≥ c τ⁴ for z_± := y_1±(t/5)𝗇.

*(i) y_* ∉ ⋃B_k, dist(y_*,𝐈) ≥ c_4τ/4.* y_1 := y_*, t := c_4τ/8, 𝗇 := ∇φ(y_*)/|∇φ(y_*)|. By (S3) ∇φ·𝗇 ≥ τ²/2 on B(y_1,t).

*(ii) y_* ∉ ⋃B_k, dist(y_*,I_i) < c_4τ/4.* Let x_0 ∈ ∂I_i be nearest to y_*, 𝗇 the outer normal, A_0 = |∇φ(x_0)|, y_1 := x_0+(c_4τ/2)𝗇, t := c_4τ/8. On B(x_0,c_4τ), ∇φ·𝗇 ≥ A_0/2 and |∇φ| ≤ 3A_0/2. So φ > ℓ_i+A_0c_4τ/4−(3/2)A_0t > ℓ_i on B(y_1,t); by Lemma 4.2(b) this ball does not meet I_i, and by Lemma 4.2(a) it does not meet 𝐈. In (i),(ii) φ̃ = φ on B(y_1,t), since |y_*−p_k| ≥ ρ_k ≥ τ.

*(iii) y_* ∈ B_k.* Let c_10 := 1/200 and let y_1 = p_k+x_1 be on the ray from p_k through y_* (any ray if y_* = p_k) with |x_1| the number of [c_10τ,ρ_k−c_10τ] nearest to |y_*−p_k|. By Lemma 4.1, |∇φ̃(y_1)| ≥ ½c₀c_10A_kτ and |D²φ̃| ≤ C_2′A_k; so for t = c_9τ, c_9 small, B(y_1,t) ⊂ B_k and ∇φ̃·𝗇 ≥ ¼c₀c_10A_kτ on it, 𝗇 := ∇φ̃(y_1)/|∇φ̃(y_1)|. As A_k ≥ τ², (7.1) follows.

In all cases |y_1−y_*|+t < 1/100, so B(y_1,t) ⊂ 𝒵 ∩ Q₀.

**Harnack.** In the y-chart f solves (Δ_{ĝ_N}+κ²)f = 0, ĝ_N = (k/κ)²ĝ, and ĝ_N−δ is small in C¹. Suppose f has no zero in 𝔹. Then the Harnack inequality and the interior gradient estimate (t ≤ 1) give

sup_{B(y_1,t/2)}|f| ≤ C_n inf_{B(y_1,t/2)}|f|, |∇_yf(z_+)| ≤ C_nt^{−1}sup_{B(y_1,t/2)}|f|.

Since U = v̂f, (5.4) at z_+ yields N^{−B}e^{Φ̂(z_+)} ≤ C(|f(z_+)|+N|∇_yf(z_+)|) ≤ N²τ^{−1}sup_{B(y_1,t/2)}|f|. On the other hand 𝖶 ≤ (1+M)e^{Φ̂} on 𝔹 by (5.2), so inf_{B(y_1,t/2)}|f| ≤ 2|U(z_−)| ≤ N^{Γ_2+Γ_1+1}e^{Φ̂(z_−)}. Together e^{H(φ̃(z_+)−φ̃(z_−))} ≤ N^{C}, while H(φ̃(z_+)−φ̃(z_−)) ≥ cHτ⁴ ≥ cH^{5/6}. This is impossible for N ≥ N_0. So f has a zero in 𝔹. If f did not change sign in 𝔹, then by the Harnack inequality for nonnegative solutions f ≡ 0 on 𝔹, contradicting (5.4). ∎

**Lemma 7.3 (simplicity with f fixed).** Let g_1 be a smooth metric on S^n, −Δ_{g_1}f = λf, g_1 = g_* and f = u_N on {r ≥ t_3}, t_3 < R′ < 1. For every m and ε″ > 0 there is a smooth metric ĝ, equal to g_1 off a compact subset of 𝖮 := {t_3 < r < R′}, with ‖ĝ−g_1‖_{C^m} ≤ ε″, −Δ_ĝf = λf, such that λ is a simple eigenvalue of −Δ_ĝ.

*Proof.* Let 𝓑 be the linear space of smooth g_*-symmetric endomorphism fields 𝖡 with compact support in 𝖮, 𝖡∇f = 0 and tr 𝖡 = 0. For 𝖡 ∈ 𝓑 put A_τ̃ := exp(τ̃𝖡) (τ̃ real, small) and g_τ̃(X,Y) := g_1(A_τ̃^{−1}X,Y). As det A_τ̃ = 1, (6.5) with ρ̂ = 1 gives Δ_{g_τ̃}w = div(A_τ̃∇w), the volume form does not change, and Δ_{g_τ̃}f = div ∇f = −λf. Let E := ker(Δ_{g_1}+λ), E_0 := E∩f^⊥ (in L²(dV_{g_1})), and 𝓠_𝖡(w,w′) := ∫g_1(𝖡∇w,∇w′)dV. The operators −Δ_{g_τ̃} form an analytic family with fixed form domain and leave f^⊥ invariant; by perturbation theory (Kato) their eigenvalues on f^⊥ near λ are, counted with multiplicity, λ+τ̃μ_i+O(τ̃²), μ_i the eigenvalues of 𝓠_𝖡 on E_0. So if 𝓠_𝖡|_{E_0} is nondegenerate, λ is a simple eigenvalue of −Δ_{g_τ̃} for small τ̃ ≠ 0, and ĝ := g_τ̃ is as required.

*(α) If w ∈ E_0 and 𝓠_𝖡(w,w) = 0 for all 𝖡 ∈ 𝓑, then w = 0.* On 𝖮, ∇f ≠ 0 by (5.6). Let 𝗓 be the component of ∇w orthogonal to ∇f. If 𝗓(x) ≠ 0 at some x ∈ 𝖮, take 𝖡 := h(|𝗓|^{−2}𝗓⊗𝗓−P^⊥/(n−1)) with P^⊥ the projection to ∇f^⊥ and a cut-off h ≥ 0 supported near x; 𝖡 ∈ 𝓑 and g_1(𝖡∇w,∇w) = h|𝗓|²(1−1/(n−1)) ≥ 0, not ≡ 0, as n ≥ 3. Contradiction; so dw ∥ df on 𝖮, and on a small ball 𝖮′ ⊂ 𝖮 w = 𝖥(f) with a smooth 𝖥. There −λ𝖥(f) = Δw = −λf𝖥′(f)+|∇f|²𝖥″(f), |∇f|² = N²(r^{2N−2}−f²). At points with sin Nϑ ≠ 0, dr∧df ≠ 0, so r varies on the level sets of f; hence 𝖥″ = 0 and 𝖥(f) = f𝖥′(f), i.e. w = const·f on an open set. By unique continuation (Aronszajn) w = const·f on S^n, and w ⊥ f gives w = 0.

*(β) A linear space 𝓜 of symmetric forms on a finite-dimensional real space 𝖵 such that for every v ≠ 0 some 𝖬 ∈ 𝓜 has 𝖬(v,v) ≠ 0 contains a nondegenerate form.* Let 𝖬 ∈ 𝓜 have maximal rank, and suppose 0 ≠ v ∈ ker 𝖬; 𝖵 = 𝖸⊕ker 𝖬. Take 𝖬′ ∈ 𝓜, 𝖬′(v,v) ≠ 0. The determinant of 𝖬+ϵ𝖬′ on 𝖸⊕ℝv is ϵ det(𝖬|_𝖸)𝖬′(v,v)+O(ϵ²) ≠ 0 for small ϵ ≠ 0; the rank has increased, a contradiction.

(α),(β) for 𝓜 = {𝓠_𝖡|_{E_0}} finish the proof. ∎

**Proof of Proposition 1.** 𝒰 is the neighbourhood of Lemma 3.1. Given g,R,R′,c₀,(C_j),m,ε′ (m ≥ 2), fix R < R_1 < R_2 < R_c < R_w < t_2 < t_3 < R′. The exponents Γ_0,Γ_2,B depend only on n. Let P := 3 (N^{−P} ≤ ε′/2 for large N), take J_0,D′ from Proposition 6.1 for m,P,B,Γ_2, put D := D′+Γ_1, and take s,N_0 from Proposition 4.4 for J_0,D. For N ≥ N_0 and an admissible profile let U be the function of Lemma 5.2. By Lemmas 5.1, 5.2 the hypotheses of Proposition 6.1 hold; it gives g_1 with ‖g_1−g‖_{C^m} ≤ ε′/2, g_1 = g_* and f = u_N on {r ≥ t_3}. Lemma 7.3 (ε″ = ε′/2) gives ĝ with (a) and (b), and the same f. (c): f < 0 on 𝐈 by Lemma 5.1(d) (f and U have the same sign); the ball 𝔹 is given by Lemma 7.2 (applied to g_1,f). ∎

## 8. Proof of Theorem R

**8.1 Persistence.** *Let g_1 be a smooth metric, λ a simple eigenvalue of −Δ_{g_1} with eigenfunction f, and ϵ > 0. There is σ > 0 such that every smooth metric g′ with ‖g′−g_1‖_{C⁴} < σ has an eigenvalue λ′ with |λ′−λ| < ϵ and an eigenfunction f′ with sup|f′−f| < ϵ.* Otherwise there are g^{(l)} → g_1 in C⁴ without this property. By the min–max principle the eigenvalues of g^{(l)} converge to those of g_1; so for large l exactly one eigenvalue λ^{(l)} (counted with multiplicity) lies near λ, λ^{(l)} → λ. L²-normalised eigenfunctions f^{(l)} are bounded in C^{2,1/2} by elliptic estimates; a subsequence converges in C² to a normalised eigenfunction of g_1 for λ, i.e. to ±f/‖f‖; after multiplication by ±‖f‖ we get a contradiction. ∎

**8.2 Iteration.** Let 𝒪 be a C^∞ neighbourhood of g_*; choose m_0 ≥ 4 and ε_0 > 0 so that every smooth metric g with ‖g−g_*‖_{C^{m_0}} ≤ ε_0 lies in 𝒪∩𝒰. Put g_0 := g_*, 𝖱_j := 3/4−2^{−j−2} (𝖱_0 = 1/2). We construct smooth metrics g_j, functions f_j, integers N_1 < N_2 < … and profiles 𝔭_j with volumes V_j as follows. Given g_{j−1} with g_{j−1} = g_* on {r ≥ 𝖱_{j−1}} and ‖g_{j−1}−g_*‖_{C^{m_0}} ≤ (1−2^{−(j−1)})ε_0, apply Proposition 1 with g = g_{j−1}, R = 𝖱_{j−1}, R′ = 𝖱_j, m = m_0+j, ε′ = ε_j, where

(8.1) 0 < ε_j ≤ 2^{−j}min(ε_0,σ_1,…,σ_{j−1}),

N = N_j sufficiently large and a profile 𝔭_j (chosen in 8.3), and call the result g_j = ĝ, f_j = f, λ_{(j)} := λ_{N_j}, k_j := λ_{(j)}^{1/2}. Then let σ_j > 0 be so small that every smooth g′ with ‖g′−g_j‖_{C⁴} < 2σ_j has an eigenvalue λ′_j, |λ′_j−λ_{(j)}| < 1, with an eigenfunction f′_j satisfying

- (i) f′_j < 0 on the islands of 𝔭_j; (ii) f′_j takes both signs in the ball 𝔹_j of Proposition 1(c)

(both in the y-chart of g_{j−1}, y = k_jξ/κ). This is possible by 8.1: f_j is ≤ −const < 0 on the compact set 𝐈 and has a positive and a negative value in 𝔹_j.

By (8.1), g_j → g in C^m for every m, g is a smooth metric (‖g−g_*‖_{C^{m_0}} ≤ ε_0, and 𝒰 consists of metrics), g ∈ 𝒪, and ‖g−g_j‖_{C⁴} ≤ Σ_{i>j}ε_i ≤ σ_j < 2σ_j. So for every j the metric g has an eigenvalue λ_j := λ′_j, |λ_j−λ_{(j)}| < 1, with an eigenfunction 𝖿_j having the properties (i),(ii). λ_j → ∞.

*The balls.* By (ii) there is x_j with 𝖿_j(x_j) = 0, y(x_j) ∈ 𝔹_j ⊂ 𝒵. Let r_j := λ_j^{−1/2}/128 and D_j := B_g(x_j,r_j). In the y-chart of g_{j−1}, (k_j/κ)²g = δ+O(N_j^{−2})+O(‖g−g_{j−1}‖_{C⁰}) for |y| ≤ 4, and ‖g−g_{j−1}‖_{C⁰} ≤ C2^{−j}ε_0. Decreasing ε_0 and taking the N_j large, we may assume for all j: D_j ⊂ B(y(x_j),1/15), Vol_g(𝖤) ≤ 2(κ/k_j)ⁿ|y(𝖤)| for measurable 𝖤 ⊂ {|y| ≤ 4}, Vol_g(D_j) ≥ ½ω_n(κ/(16k_j))ⁿ, where ω_n = |B(0,1)| (note r_jk_j/κ ≈ 1/16). As y(x_j) ∈ 𝒵, the points of D_j satisfy

r₀ ≤ 1/8 < 5/16−1/50−1/15 < |y′| < 5/16+1/50+1/15 < 1/2, |y″| < 1/50+1/15 < 1/2,

in particular D_j ⊂ Q₀. By (i), {𝖿_j > 0}∩D_j ⊂ {y ∈ Ω : |y′| < ½, |y″| < ½}, Ω the set of the profile 𝔭_j. So for all j

(8.2) Vol_g({𝖿_j > 0}∩D_j) ≤ C_nV_jVol_g(D_j), C_n := 4·16ⁿ/ω_n; λ_j^{−1/2}/128 = r_j ≤ λ_j^{−1/2}.

The constant c = 1/128 is absolute.

**8.3 The three parts.** *Part 3.* Take 𝔭_j := the given profile for all j. Its fineness τ and constants are fixed, so (1.2) holds for large N, and Proposition 1 applies at every step. (8.2) is the claim, V_j = V.

*Part 1.* Take for 𝔭_j a profile with V_j ≤ 1/j. At step j its fineness and its constants are fixed before N_j is chosen; so again (1.2) and N_j ≥ N_0(j) hold for large N_j. (8.2) gives the claim.

*Part 2.* All profiles 𝔭^{(i)}, i = 1,2,…, have the same constants c₀,C_j; so the number N_0 of Proposition 1 at step j does not depend on i. For large i let N(i) be the least integer N with H_N^{−1/24} ≤ τ_i. As H_N increases to ∞ with H_{N+1}/H_N → 1, we have N(i) → ∞ and H_{N(i)}^{−1/24} ≤ τ_i ≤ 2H_{N(i)}^{−1/24}. At step j choose i so large that N_j := N(i) ≥ max(N_0,N_{j−1}+1,…), and 𝔭_j := 𝔭^{(i)}. Then, with H ≥ cN^{1−ε₁} and c₁ := min(1,c_V),

C_nV_j ≤ C_nC_Vτ_i^{c_V} ≤ C H_{N_j}^{−c_V/24} ≤ C N_j^{−(1−ε₁)c₁/24}, whereas λ_j^{−(1−ε₁)c₁/50} ≥ (3N_j²)^{−(1−ε₁)c₁/50} ≥ ½·N_j^{−(1−ε₁)c₁/25}.

As 1/24 > 1/25, the first number is smaller than the second if N_j is large, which we may require at every step. So Vol_g({𝖿_j > 0}∩D_j) ≤ λ_j^{−c}Vol_g(D_j), c = (1−ε₁)min(1,c_V)/50, for all j. ∎

## 9. Standard facts used, and remarks

Used without proof: existence and regularity for linear and semilinear elliptic equations with smooth coefficients (Dirichlet problem, L^p and Schauder estimates, monotone iteration between constant sub- and supersolutions), Harnack inequality and interior gradient estimate (Gilbarg–Trudinger, Theorems 8.20 and 8.32 or 9.11), first order perturbation theory of an isolated eigenvalue (Kato), unique continuation (Aronszajn 1957), the main theorems of Morse theory (Milnor, Theorems 3.1, 3.2).

Where the hypotheses enter: the inequality in (S3) = existence of a complex phase whose real part touches the envelope from below (Lemma 2.1); (S4) with A_k−a₂ ≥ c₀A_k = the plane harmonic functions e^{−s(x_1+ix_2)²} fit below the envelope at the saddle, after the other positive eigenvalues have been raised to A_k (Lemmas 4.1, 2.4); index 1 of the saddles = no island contains an essential loop of Q₀ (Lemma 7.1), so that a zero exists in the right place; φ = ℓ_i on ∂I_i, φ > ℓ_i outside = the positive solution w₀ can be glued in (Lemmas 4.2, 5.1); n ≥ 3 = Lemma 2.4 (a third variable), Proposition 6.1 (determinant), Lemma 7.3 (trace-free tensors orthogonal to ∇f); the behaviour |y′|^{ε₁} with 0 < ε₁ < 1 near ∂Q₀ = the envelope can be continued to macroscopic distances with angular momentum below N (Lemma 3.1).

The number 24 in (1.2) is not optimal: the proof needs only Hτ⁶ ≥ N^{const}, t_1 ≪ τ and Hτ² ≥ N^γ.

Checks by computer (`blind_code_B/checks.py`, not used in the proof): the formulas of Lemma 2.1 and the claim in Lemma 4.1 on random data; the lower bound of 𝒥̂ for the function Φ of Section 3.2 on the round S³ (ε₁ = 0.2, 0.5, 0.8; η = 10^{−3}, δ = 0.03): the minima found are 0.040, 0.231, 0.376, above θ_0/4 = 0.0022, 0.0137, 0.0350; the normalised left side of (3.4) for r₀ = 1/8, η = 10^{−7}, ε₁ = 0.1, 0.2, 0.5, 0.8: minima 0.0098, 0.0395, 0.249, 0.638, i.e. ≈ ε₁² as the proof predicts. (For η = 10^{−3} and r₀ = 1/8 it fails in the thin layer where χ_Q varies: η really has to be small depending on r₀.)

Not claimed and not used: existence of stratified profiles.
