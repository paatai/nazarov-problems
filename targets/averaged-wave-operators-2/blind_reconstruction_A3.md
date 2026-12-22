Curated by Paata Ivanisvili

# Blind reconstruction A3: averages of the past and of the future, commutators of rank at most 3 (N013)

## 0. Status, what was read, times

All times are Pacific time, 22 December 2026.

- Start 07:07 with `blind_statements_A3.md` only (level 1).
- Partial version saved 08:15: Sections 1–4 are complete, Section 5 (the key direction) is open.
- Level 1 ended 08:37 (90 minutes). State at that moment: Sections 1–4, the gluing Lemma 5.1, the exact Identity 5.2, the model case and the plan in Section 5 (all saved before 08:36, md5 01641028aaf9680600ace30c460b5795). The key claim (K) was not proved.
- `blind_hints_A3.md` (level 2, md5 5ad404d4b8decd9dac2304199828ee8d) opened at 08:37.
- First version (this one) 08:45.
- Not opened: every other file of the folder (in particular `blind_hints_A.md`, which hint 1 mentions, and any other reconstruction), the sheet N013, the paper on almost intertwiners, git history. No literature search so far.

## 1. Verdict table (partial version)

| Claim | Verdict so far |
|---|---|
| (c) ⇒ (a) | VALID, proof in Section 3 |
| (a) ⇒ (b₃) | trivial |
| (b₃) ⇒ (c) | NOT RECONSTRUCTED in this version: reduced to the key claim (K) (Section 4), and (K) to a one-scale statement (Lemma 5.1); the one-scale statement is open |
| A₃′ | conditional on (K) (Section 4.3), hence NOT RECONSTRUCTED in this version |

Key claim (K): if μ is singular, has no atoms and (c) fails, then there is a bounded X on L²(μ) with rank(XU−UX) ≤ 3 such that D_N(X) does not tend to 0 weakly.

## 2. Conventions

For a function m(t) = Σ_n m̂(n)e^{int} with Σ|m̂(n)| < ∞ and a bounded operator X put m∘X = Σ_n m̂(n) U^n X U^{−n}. Then ‖m∘X‖ ≤ Σ|m̂(n)|·‖X‖. If X is an integral operator with kernel k(x,y), then m∘X has the kernel m(x−y)k(x,y). So D_N(X) = s_N∘X with
s_N(t) = (2i/N) Σ_{n=1}^N sin nt = (i/N)[cot(t/2)(1 − cos Nt) + sin Nt], and ‖D_N(X)‖ ≤ 2‖X‖.

(2.1) If m vanishes at all differences x − y, x ∈ A, y ∈ B, then 1_A(m∘X)1_B = 0 for every bounded X. For X of finite rank this follows from the formula for the kernel. In general let R_α be finite rank projections increasing to 1; R_αXR_α → X weakly and boundedly, and the series for m∘X converges absolutely.

XU − UX has the kernel k(x,y)(e^{iy} − e^{ix}). Multiplication operators commute with U.

## 3. (c) implies (a)

**Lemma 3.1.** Let (c) hold, K ≥ 2, η > 0. For all sufficiently small r > 0 there are finitely many arcs J_i = B(x_i, r) with mutual distances ≥ Kr and μ(𝕋 ∖ ∪J_i) ≤ η.

Proof. Let ε = η/(2μ(𝕋)) and L = 4K; we may take K to be a power of 2. The quotient μ(B(x,Lr))/μ(B(x,r)) is a product of log₂L quotients as in (c). So the set of x ∈ supp μ with μ(B(x,Lr)) > (1+ε)μ(B(x,r)) has measure ≤ η/2 for small r. Let G be its complement in supp μ, and let x_1, …, x_n be a maximal subset of G with mutual distances ≥ 2Kr. The arcs J_i = B(x_i,r) have mutual distances ≥ 2Kr − 2r ≥ Kr. The arcs B(x_i,2Kr) cover G, and μ(B(x_i,2Kr) ∖ J_i) ≤ εμ(J_i). Hence μ(𝕋∖∪J_i) ≤ η/2 + εΣμ(J_i) ≤ η. ∎

**Proof of (a).** Let 0 < δ < 1, N ≥ 1, r = δ/(2N), K ≥ 2/δ² a power of 2 (K ≤ 4/δ²), and take the arcs of Lemma 3.1. Let P_i be the multiplication by 1_{J_i} and P = ΣP_i.

Inside the clusters: |e^{inx} − e^{inx_i}| ≤ nr on J_i, so ‖P_i(U^nXU^{−n} − X)P_i‖ ≤ 2nr‖X‖, hence ‖P_iD_N(X)P_i‖ ≤ 4Nr‖X‖ = 2δ‖X‖. The operator Σ_iP_iD_N(X)P_i is block diagonal, so its norm is ≤ 2δ‖X‖.

Between the clusters: |x−y| ≥ ρ := Kr ≥ 1/(δN) for x ∈ J_i, y ∈ J_j, i ≠ j. Let c_ρ be the odd 2π-periodic function that equals cot(t/2) for ρ ≤ |t| ≤ π and is linear on [−ρ,ρ]. Then ‖c_ρ‖₂² ≤ C/ρ and ‖c_ρ′‖₂² ≤ C/ρ³, so Σ|ĉ_ρ(n)| ≤ C(‖c_ρ‖₂‖c_ρ′‖₂)^{1/2} ≤ C/ρ. Let z(t) = (i/N)[c_ρ(t)(1 − cos Nt) + sin Nt]. Its coefficient sum is ≤ (C/ρ + 1)/N ≤ C(δ + 1/N), and z = s_N for |t| ≥ ρ. By (2.1), Σ_{i≠j}P_iD_N(X)P_j = Σ_{i≠j}P_i(z∘X)P_j = P(z∘X)P − Σ_iP_i(z∘X)P_i, with norm ≤ 2C(δ+1/N)‖X‖.

So ‖PD_N(X)P‖ ≤ C(δ + 1/N)‖X‖. For bounded f, g we have ‖(1−P)f‖ ≤ ‖f‖_∞η^{1/2}, and therefore limsup_N |⟨D_N(X)f,g⟩| ≤ C_{f,g}(δ + η^{1/2})‖X‖. Since δ, η are arbitrary, bounded functions are dense and ‖D_N(X)‖ ≤ 2‖X‖, (a) follows. ∎

## 4. (b₃) implies (c), and A₃′: reductions

**4.1. Absolutely continuous part.** If μ_a = w dx ≠ 0, let V: L²(μ_a) → L²(𝕋), Vf = √w f (isometric, VU = UV), and X = V*P₊V on L²(μ_a), 0 on L²(μ_s). P₊ is the projection onto the closed span of e^{inx}, n ≥ 0; P₊U − UP₊ has rank 1. So rank(XU−UX) ≤ 1. U^nP₊U^{−n} → 0 and U^{−n}P₊U^n → 1 strongly, so D_N(X) → −1_{L²(μ_a)} ≠ 0. Hence (b₃) fails. So in (b₃) ⇒ (c) we may assume that μ is singular.

**4.2. Atoms.** Let μ = μ_d + μ_c (atomic and continuous part) and suppose that μ_c = 0 or that μ_c satisfies (c). Then μ satisfies (c). Proof: let ε, η > 0 and let A be a finite set of atoms with μ_d(𝕋∖A) ≤ η. For small r no point of A belongs to the exceptional set of (c). The other atoms have total mass ≤ η. If x is outside the exceptional set of μ_c with ε/2, dist(x,A) > 2r and x is in the exceptional set of μ, then μ′(B(x,2r)) > c_εμ_c(B(x,2r)) with μ′ = μ_d|_{𝕋∖A}; by a covering with bounded overlap the set of such x has μ_c-measure ≤ C_εη. Finally μ_c{dist(x,A) ≤ 2r} → 0. ∎
So if μ is singular and (c) fails for μ, then μ_c ≠ 0 and (c) fails for μ_c. L²(μ_c) reduces U; an operator X on L²(μ_c), extended by 0, has the same rank of the commutator and D_N(X⊕0) = D_N(X)⊕0. So (b₃) ⇒ (c) follows from (K).

**4.3. From rank ≤ 3 to every rank r ≥ 3.** Let X₀ be as in (K), C₀ = X₀U − UX₀. By the quoted theorem rank C₀ = 3. Let r > 3, let A, B be disjoint closed arcs of positive measure, let u_1, …, u_{r−3} ∈ L²(μ|_A) be linearly independent modulo Ran C₀ and v_1, …, v_{r−3} ∈ L²(μ|_B) linearly independent modulo Ran C₀* (possible, the spaces are infinite dimensional since μ has no atoms). The operator Y with the kernel Σu_j(x)v̄_j(y)/(e^{iy} − e^{ix}) is Hilbert–Schmidt, and YU − UY = Σu_j⊗v_j. Hence rank((X₀+Y)U − U(X₀+Y)) = r. For compact Y, D_N(Y) → 0 weakly: for Y = a⊗b, ⟨U^nYU^{−n}f,g⟩ is a product of Fourier coefficients of two measures without atoms, and Wiener's theorem gives the averages. So D_N(X₀+Y) does not tend to 0. So A₃′ follows from (K).

## 5. The key claim (K): reduction to one scale (level 1)

Let μ be a probability measure on 𝕋 without atoms, singular. P₀ = 1 − 1⊗1 (projection orthogonal to the constants in L²(μ)) and S = P₀U. S is a contraction, S = U − 1⊗U*1. For a polynomial p the operator p(S) − p(U) has finite rank, p(S)1 is a trigonometric polynomial v_p, and since p(S) commutes with S,

(5.1) [p(S),U] has the kernel e^{iy}(v_p(x) − v_p(y)), v_p = p(S)1; ‖p(S)‖ ≤ max_{|z|≤1}|p(z)| (von Neumann).

**Lemma 5.1 (gluing).** Suppose there are c > 0, f₀, g₀ ∈ L²(μ), N_m → ∞, polynomials p_m with |p_m| ≤ C on the disc and max_{supp μ}|p_m| → 0, and C¹ functions g_m with |g_m| ≤ 1, such that X_m = g_m·(p_m(S) − p_m(U)) satisfies X_m → 0 and X_m* → 0 strongly and |⟨D_{N_m}(X_m)f₀,g₀⟩| ≥ c. Then (K) holds.

Proof. X_m has finite rank, ‖X_m‖ ≤ 2C, and [X_m,U] has the kernel g_m(x)e^{iy}(v_m(x) − v_m(y)), v_m = v_{p_m}. v_m = p_m(S)1 → 0 in L²(μ) because X_m → 0 strongly for g_m replaced by 1 as well (we assume this too; it holds in the application). Choose inductively m_1 < m_2 < … and numbers λ_i ↓ 0, and sets E_i with μ(𝕋∖E_i) ≤ η2^{−i} such that |v_{m_i}| ≤ λ_i² on E_i, where λ_i is prescribed before m_i is chosen. Put E = ∩E_i, u_i = λ_ig_{m_i}, v_i = v_{m_i}/λ_i; on E both are ≤ λ_i in modulus and both are C¹. Let X_i′ = 1_EX_{m_i}1_E on L²(μ|_E).
(1) Since X_{m_i} is of finite rank and X_m, X_m* → 0 strongly, ‖X_iʼX_jʼ*‖ and ‖X_iʼ*X_jʼ‖ can be made ≤ 4^{−i−j} for i ≠ j (with 1_E in between one uses the sets E^{(i−1)} = E_1∩…∩E_{i−1} known before the choice of m_i and the smallness of the later exceptional sets). By the Cotlar–Stein lemma X^{(0)} = ΣX_i′ converges strongly.
(2) Put u = Σu_i, v = Σv_i, W_j = Σ_{i<j}u_i, w = ΣW_jv_j. Then
Σ_iu_i(x)(v_i(x) − v_i(y)) = u(x)(v(x) − v(y)) − (w(x) − w(y)) − R(x,y),
R(x,y) = Σ_{j<i}u_i(x)(v_j(x) − v_j(y)) − Σ_j(W_j(x) − W_j(y))v_j(y).
|R(x,y)| ≤ |x−y| Σ_iλ_i Σ_{j<i}(Lip v_j + Lip u_j), and the sum is finite if λ_i is chosen small after u_j, v_j, j < i. So the operator K₂ with the kernel e^{iy}R(x,y)/(e^{iy} − e^{ix}) has a bounded kernel and is compact. X = X^{(0)} + K₂ has the commutator with the kernel e^{iy}[u(x)(v(x) − v(y)) − w(x) + w(y)], which has rank ≤ 3.
(3) ⟨D_{N_{m_j}}(X)f₀,g₀⟩: the term i = j is ≥ c/2 in modulus if η is small. The terms i < j and K₂ are compact and give o(1) as N_{m_j} → ∞ (Section 4.3). The terms i > j are small if m_i is chosen large after N_{m_j}. So D_N(X) does not tend to 0. ∎ (To be polished: the role of 1_E in (1) and (3).)

So one scale at a time an operator with a commutator of rank 2 is enough; the third dimension is used only for the gluing (the function w).

**Identity 5.2 (exact).** For every bounded X,
U^nXU^{−n} − U^{−n}XU^n = Σ_{j=−n}^{n−1}U^j(UXU^{−1} − X)U^{−j} (telescoping), hence
D_N(X) = −Φ_N∘C, C := [X,U]U^{−1} = X − UXU^{−1}, Φ_N(t) = (1/N)Σ_{n=1}^N Σ_{j=−n}^{n−1}e^{ijt} = e^{−it/2} sin(Nt/2) sin((N+1)t/2)/(N sin²(t/2)).
Φ_N is a Fejér-type kernel: e^{it/2}Φ_N is real and even, Φ_N(t) ≥ c N for |t| ≤ 1/N, |Φ_N(t)| ≤ C/(N t²), and ∫Φ_N dt/2π = 1. So D_N(X) only sees the rank ≤ 3 operator C, smoothed at scale 1/N. For C with kernel v(x) − v(y): D_N(X) has the kernel −Φ_N(x−y)(v(x) − v(y)).

**Model case (computed).** Pairs of tight clusters C_j, C_j′ at distance r, each of mass 1/(2L), pairs spaced 2π/L ≫ r; v = A on C_j′, 0 on C_j, smooth, A = 2rLa. The operator X with kernel (v(x)−v(y))/(1 − e^{i(x−y)}) has norm ≈ a (pair part) + O(A) (rest), and for N = π/r, ⟨D_N(X)1_{∪C_j}, 1_{∪C_j′}⟩ ≈ −(2/π)a ≠ 0.

**Direction of attack for one scale (level 1, not finished).** Let θ be the inner function with (1+θ(z))/(1−θ(z)) = ∫(ξ+z)/(ξ−z)dμ(ξ) (μ singular probability measure). By Clark theory S ≅ the compressed shift on K_θ, S^M1 has on supp μ the values e^{iMx}·conj(1 − θ_M(x)) (θ_M = Taylor polynomial of degree M), and (1 − ζ̄S)^{−1}1 = (1 − conj θ(ζ))/(1 − ζ̄e^{ix}) on supp μ. So φ(S)1 automatically has the local amplitude |1 − θ(ζ)| = 2/|1+H(ζ)|, H(ζ) = ∫(ξ+ζ)/(ξ−ζ)dμ, which is about δ/μ(B(α,δ)) for ζ = (1−δ)e^{iα} — exactly the amplitude at which (v(x)−v(y))/(1−e^{i(x−y)}) is bounded — while ‖φ(S)‖ ≤ ‖φ‖_∞. Plan: φ = Σ_kε_k((1−|ζ_k|)/(1−ζ̄_kz))⁴ with points α_k at distance ~Kδ near the exceptional set of (c) at scale δ = r_m, N ~ 1/δ, and g = conj sgn of D_N(φ(S))1. Then −D_N(φ(S))1(x) = ∫Φ_N(x−y)(v(x)−v(y))dμ(y) should be ≳ ε on a fixed fraction of the exceptional set, and the gluing lemma gives (K). Open points: control of the conjugate part Im H (the amplitude can be smaller than δ/μ(B(x,δ)) if |Im H| ≫ Re H), and a lower bound for the integral without cancellation.

**What is missing at this point:** a construction of (p_m, g_m, N_m) when (c) fails. In the model case "equal pairs of clusters at distance r, the pairs equally spaced at distance 1/L ≫ r" the operator X = g(E_L − E_d), g = ±1 on the two halves of each pair, E_L = averages over the pairs, E_d = projection onto fixed low frequencies, has all the properties, and N ~ 1/r.
