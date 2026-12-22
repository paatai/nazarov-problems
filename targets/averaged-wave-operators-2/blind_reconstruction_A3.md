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

## 5. The key claim (K): results of level 1

μ is a singular probability measure without atoms.

**5.1. Exact formula for D_N.** For every bounded X, telescoping gives U^nXU^{−n} − U^{−n}XU^n = −Σ_{j=−n}^{n−1}U^j(X − UXU^{−1})U^{−j}, so
(5.1) D_N(X) = −Φ_N∘C, C = [X,U]U^{−1} = X − UXU^{−1},
Φ_N(t) = (1/N)Σ_{n=1}^NΣ_{j=−n}^{n−1}e^{ijt} = e^{−it/2} sin(Nt/2) sin((N+1)t/2)/(N sin²(t/2)).
e^{it/2}Φ_N is real and even, |Φ_N(t)| ≤ C/(Nt²), Φ_N ≥ cN near 0 up to the phase, ∫Φ_N dt/2π = 1. So D_N(X) is the rank ≤ 3 operator C smoothed at scale 1/N. (Checked numerically, `code_blind_A3/check_identity.py`.)

**5.2. Operators with a commutator of rank 2 and a norm bound for free.** Let P₀ = 1 − 1⊗1 and S = P₀U = U − 1⊗U*1. With the conjugation Jf = f̄ one has JUJ = U*, JP₀J = P₀, so S*U* = U*JSJ and p(S)*U*1 = e^{−ix}·conj(p(S)1). Hence for every polynomial p, since p(S) commutes with S,
(5.2) [p(S),U] = p(S)1⊗U*1 − 1⊗p(S)*U*1 has the kernel e^{iy}(v(x) − v(y)), v = p(S)1,
and ‖p(S)‖ ≤ max_{|z|≤1}|p(z)| (von Neumann). Multiplication by a function g from the left gives the kernel e^{iy}g(x)(v(x) − v(y)). (Checked numerically.)

**Lemma 5.3 (gluing of infinitely many scales with rank 3).** Let X_m (m ≥ 1) be compact operators on L²(μ) with ‖X_m‖ ≤ C, X_m → 0 and X_m* → 0 strongly, such that [X_m,U] has the kernel e^{iy}g_m(x)(v_m(x) − v_m(y)) with Lipschitz functions g_m, v_m on 𝕋, |g_m| ≤ 1, and v_m → 0 in μ-measure. Suppose N_m → ∞ and |⟨D_{N_m}(X_m)f₀,g₀⟩| ≥ c > 0 for fixed bounded f₀, g₀. Then there is a bounded X with rank(XU−UX) ≤ 3 such that D_N(X) does not tend to 0 weakly.

Proof. Let B = 1 + ‖f₀‖_∞‖g₀‖_∞ + C and τ_i = min(4^{−i}, 2^{−i}c/(100B²)). Let η₁ ≤ (c/(100B²))². We choose inductively numbers λ_i ∈ (0,2^{−i}), η_i ≤ η_{i−1}/2 and indices m_i; put u_i = λ_ig_{m_i}, v_i = v_{m_i}/λ_i (so u_iv_i = g_{m_i}v_{m_i}), E_i = {|v_{m_i}| ≤ λ_i²}, G_i = E_1∩…∩E_i, E = ∩E_i. At step i:
(1) λ_iΣ_{j<i}(Lip u_j + Lip v_j) ≤ 2^{−i};
(2) η_i ≤ τ_i² and ‖1_FX_{m_j}‖, ‖1_FX_{m_j}*‖ ≤ τ_i for all j < i and all F with μ(F) ≤ 2η_i (possible, X_{m_j} is compact);
(3) m_i so large that μ(𝕋∖E_i) ≤ η_i; ‖X_{m_i}*1_{G_{i−1}}X_{m_j}‖, ‖X_{m_i}1_{G_{i−1}}X_{m_j}*‖ ≤ 4^{−i} for j < i (X_m, X_m* → 0 strongly, X_{m_j} compact); |⟨D_{N_{m_j}}(X_{m_i})1_{G_{i−1}}f₀,1_{G_{i−1}}g₀⟩| ≤ 2^{−i}c/16 for j < i (strong convergence, finitely many fixed N); |⟨D_{N_{m_i}}(1_{G_j}X_{m_j}1_{G_j})f₀,g₀⟩| ≤ 2^{−i}c/16 for j < i (compact operators and N_{m_i} large, Section 4.3).
Then μ(G_i∖E) ≤ Σ_{l>i}η_l ≤ 2η_{i+1} and μ(𝕋∖E) ≤ 2η₁.
Boundedness. Y_i = 1_EX_{m_i}1_E. For j < i, ‖Y_i*Y_j‖ ≤ ‖X_{m_i}*1_{G_{i−1}}X_{m_j}‖ + C‖1_{G_{i−1}∖E}X_{m_j}‖ ≤ (1+C)4^{−i}, similarly ‖Y_iY_j*‖. By the Cotlar–Stein lemma X^{(0)} = ΣY_i converges strongly and is bounded.
The commutator. On E: |u_i|, |v_i| ≤ λ_i. With u = Σu_i, v = Σv_i, W_j = Σ_{l<j}u_l, w = ΣW_jv_j (absolutely convergent on E),
Σ_iu_i(x)(v_i(x) − v_i(y)) = u(x)(v(x) − v(y)) − (w(x) − w(y)) − R(x,y),
R(x,y) = Σ_{l<i}u_i(x)(v_l(x) − v_l(y)) − Σ_j(W_j(x) − W_j(y))v_j(y), |R(x,y)| ≤ |x−y|Σ_iλ_iΣ_{l<i}(Lip u_l + Lip v_l) ≤ |x−y| for x,y ∈ E.
So the operator K₂ on L²(μ|_E) with the kernel e^{iy}R(x,y)/(e^{iy} − e^{ix}) has a bounded kernel and is compact. The series of the commutators [Y_i,U], with kernels e^{iy}u_i(x)(v_i(x) − v_i(y)), converges in the Hilbert–Schmidt norm (|·| ≤ 2λ_i²). Hence X = X^{(0)} + K₂ (extended by 0) has the commutator with the kernel e^{iy}[u(x)(v(x) − v(y)) − w(x) + w(y)] on E×E, that is, rank ≤ 3.
The averages. ⟨D_{N_{m_i}}(X)f₀,g₀⟩: the term Y_i gives at least c − 4B²(2η₁)^{1/2} ≥ 3c/4. For j < i replace 1_E by 1_{G_j}: the error is ≤ 4τ_{j+1}B, and the main part is ≤ 2^{−i}c/16. For j > i replace 1_E by 1_{G_{j−1}}: the error is ≤ 4B²(2η_j)^{1/2} ≤ 8B²τ_j. The sum over j ≠ i is ≤ c/4. D_{N_{m_i}}(K₂) → 0 weakly (compact, no atoms). So |⟨D_{N_{m_i}}(X)f₀,g₀⟩| ≥ c/3 for large i. ∎

So (K) follows from a one-scale statement for operators of the form in Lemma 5.3, for example X_m = g_m p_m(S) minus a multiplication operator.

**Proposition 5.4 (reduction of (K) to one explicit inequality).** For φ analytic in a neighbourhood of the closed disc put L_N(φ) = ⟨D_N(φ(S))1,1⟩ (linear in φ), and for ζ = (1−δ)e^{ix} let κ_ζ(z) = ((1−|ζ|)/(1−ζ̄z))⁴. Suppose there are c > 0, δ_m → 0, N_m → ∞ and finite sets of points x_{m,1}, …, x_{m,q_m} with mutual distances ≥ δ_m, q_mδ_m → 0, such that with ζ_{m,j} = (1−δ_m)e^{ix_{m,j}}
(LB) Σ_j|L_{N_m}(κ_{ζ_{m,j}})| ≥ c for all m.
Then (K) holds.

Proof. (1) Choose |c_j| = 1 with c_jL_{N_m}(κ_{ζ_{m,j}}) ≥ 0 and φ_m = Σ_jc_jκ_{ζ_{m,j}}. For |z| ≤ 1, |κ_ζ(z)| ≤ C(δ/(δ+|arg z − x|))⁴, so ‖φ_m‖_∞ ≤ C₀ (separation), L_{N_m}(φ_m) ≥ c, and ∫_𝕋|φ_m|²dm ≤ C₀Σ_j∫|κ|dm ≤ C q_mδ_m → 0.
(2) S is unitarily equivalent to the compressed shift S_θ on K_θ = H² ⊖ θH² for an inner function θ (Clark; μ singular), with φ(S_θ)F = P_θ(φF), φ(S_θ)*F = P_θ(φ̄F). For bounded F ∈ K_θ (dense), ‖φ_m(S_θ)F‖, ‖φ_m(S_θ)*F‖ ≤ ‖F‖_∞‖φ_m‖₂ → 0. So φ_m(S) → 0 and φ_m(S)* → 0 strongly.
(3) Let F_m be closed with |F_m| = 0, μ(𝕋∖F_m) ≤ 2^{−m} (μ is singular), and let χ ∈ C^∞(𝕋), 0 ≤ χ ≤ 1, χ = 1 on F_m, ∫χ dm = ε_m. Let q_m = exp(−m∫(ξ+z)/(ξ−z)χ(ξ)dm(ξ)). Then q_m ∈ C^∞ on the closed disc, analytic inside, |q_m| ≤ 1, |q_m| = e^{−m} on F_m, and ‖q_m − 1‖₂² ≤ 2 − 2 Re q_m(0) ≤ 2mε_m. For fixed m and N_m, ⟨(φ_m(1−q_m))(S)e^{inx},e^{inx}⟩ = ∫φ_m(1−q_m)|E_n|²dm with E_n ∈ K_θ the image of e^{inx}; as ε_m → 0 these integrals tend to 0 for |n| ≤ N_m (convergence in measure, |1−q_m| ≤ 2). So for ε_m small |L_{N_m}(φ_mq_m) − L_{N_m}(φ_m)| ≤ 2^{−m}. Let p_m be a polynomial with |p_m − φ_mq_m| ≤ 2^{−m} on the closed disc.
(4) X_m = p_m(S) − p_m(U) has finite rank, ‖X_m‖ ≤ 2C₀ + 2, and [X_m,U] has the kernel e^{iy}(v_m(x) − v_m(y)), v_m = p_m(S)1 a trigonometric polynomial (5.2). p_m(S) = φ_m(S)q_m(S) + O(2^{−m}) → 0 strongly, similarly the adjoints, by (2) and ‖q_m(S)‖ ≤ 1. |p_m| ≤ C₀e^{−m} + 2^{−m} on F_m and ≤ C₀+1 elsewhere, so p_m(U) → 0 strongly. Hence X_m, X_m* → 0 strongly, v_m → 0 in L²(μ), and |⟨D_{N_m}(X_m)1,1⟩| = |L_{N_m}(p_m)| ≥ c − 3·2^{−m} (since D_N(p_m(U)) = 0, |L_N(ψ)| ≤ 2‖ψ‖_∞). Lemma 5.3 with g_m = 1, f₀ = g₀ = 1 gives (K). ∎

L_N(κ_ζ) is explicit in terms of G(ζ) = ∫(ξ+ζ)/(ξ−ζ)dμ(ξ): with C_n(ζ) = ∫ξⁿ/(1−ζ̄ξ)dμ(ξ), the formula for the resolvent of the rank-one perturbation S = U − 1⊗U*1 gives
(5.3) ⟨(1−ζ̄S)^{−1}e^{inx},e^{inx}⟩ = ½(1+conj G(ζ)) − 2ζ̄C_{n+1}C_{−n}/(1+conj G(ζ)),
L_N(1/(1−ζ̄z)) = (2ζ̄/(1+conj G(ζ)))·(1/N)Σ_{n=1}^N[C_{n+1}C_{−n} − C_nC_{1−n}],
and κ_ζ is a combination of ζ̄-derivatives of 1/(1−ζ̄z). So (LB) is a statement about the Herglotz function of μ near supp μ.

**5.5. Model case.** Pairs of tight clusters C_j, C_j′ (diameter ≪ r) at distance r, mass 1/(2L) each, the pairs spaced 2π/L ≫ r. Let v = A on C_j′ and 0 on C_j (smooth in between), A = 2rLa. The operator with the kernel (v(x) − v(y))/(1 − e^{i(x−y)}) has norm ≈ a (between the clusters of a pair) + O(A) (rest, a discrete Hilbert transform), and by (5.1) with N = π/r, ⟨D_N(X)1_{∪C_j},1_{∪C_j′}⟩ ≈ −(2/π)a ≠ 0. This is the mechanism: at scale 1/N the measure has two separated parts of comparable mass.

## 6. Level 2: the second model (hints 1–5)

**6.1.** Let P = 1⊗1, V = (1−2P)U (unitary, 1 is cyclic for it), ν = spectral measure of (V,1), Φ: L²(ν) → L²(μ), Φ(e^{inw}) = V^n1 (unitary, intertwines multiplication M by e^{iw} and V).
- If [X,V] has rank ≤ 1, then [X,U] = (1−2P)[X,V] − 2(X1⊗1 − 1⊗X*1)V has rank ≤ 3 (this answers hint 1).
- G_μG_ν = 1 for the Herglotz functions G_μ(ζ) = ∫(e^{ix}+ζ)/(e^{ix}−ζ)dμ: by the formula for the resolvent of a rank-one perturbation, (V−ζ)^{−1}1 = −G_μ(ζ)^{−1}(U−ζ)^{−1}1, and G_ν = 1 + 2ζ⟨(V−ζ)^{−1}1,1⟩ = 1 − (G_μ − 1)/G_μ. In particular ν is singular.
- ψ_n := Φ*(e^{inx}) = e^{inw}(1 + 2Σ_{k=1}^nm_ke^{−ikw}) (n ≥ 0), ψ_{−n} = −e^{−inw}·conj(1 + 2Σ_{k=1}^{n−1}m_ke^{−ikw}) (n ≥ 1), m_k = ∫e^{ikx}dμ. Proof: Φ*UΦ = (1−2·1⊗1)M gives ψ_{n+1} = e^{iw}ψ_n − 2⟨Mψ_n,1⟩ and ⟨Mψ_n,1⟩ = ⟨(1−2P)Ue^{inx},1⟩ = −m_{n+1}. By linearity and density this is hint 2: Φ*u = ∫u dμ − i∫(u(x)−u(w))cot((x−w)/2)dμ(x), and symmetrically with μ ↔ ν.

**6.2. Exact formula for one coefficient.** Let α, β ≥ 0 be bounded with supports at positive distance, T the (Hilbert–Schmidt) operator on L²(ν) with the kernel iβ(z)α(w)/(1 − e^{i(z−w)}), X = ΦTΦ*. [T,M] has the kernel iβ(z)α(w)e^{iw}, rank 1, so rank[X,U] ≤ 3. Put P_n(z,w) = |ψ_n(z) − ψ_n(w)|/(2|e^{iz} − e^{iw}|) (2(ψ_n(z)−ψ_n(w))/(1−e^{i(z−w)}) is the off-diagonal kernel of Φ*U^nΦ). Then exactly
(6.1) −Im(D_N(X)1,1) = (1/N)∬β(z)α(w)[2(P_N² + P_{N+1}²) − ½]dν(z)dν(w).
Proof. (D_N(X)1,1) = (1/N)Σ_n[(Tψ_{−n},ψ_{−n}) − (Tψ_n,ψ_n)]. With E = e^{i(z−w)} and f_n(z,w) = ψ_n(z)·conj ψ_n(w), the integrand of (Tψ_{−n},ψ_{−n}) is K_T·E f_{n−1} and that of (Tψ_n,ψ_n) is K_T·conj f_n. Since E/(1−E) = −1/(1−Ē), −Im of the sum is (1/N)Σ_n∬βα Re[(f_{n−1}+f_n)/(1−Ē)]. From ψ_n(z) − ψ_n(w) = e^{iz}ψ_{n−1}(z) − e^{iw}ψ_{n−1}(w) we get |ψ_n(z)−ψ_n(w)|² − |ψ_{n−1}(z)−ψ_{n−1}(w)|² = 2Re((1−E)f_{n−1}); summing and using ψ_0 = 1, |ψ_1(z)−ψ_1(w)| = |1−E| gives (6.1). ∎ (Checked numerically to 10^{−17}, `code_blind_A3/check_nu_model.py`; there rank[X,U] = 3.)
So the coefficient is a positive quantity up to O(1/N): no cancellation can occur in it.

**Lemma 6.3 (uniform bound at one scale).** Let a ≥ 1, let x_J (J = 1, …, q) be points of 𝕋 with mutual distances ≥ 2s, J ⊂ B(x_J,s) Borel sets, I_J = B(x_J,as). Let 0 ≤ α ≤ 1 vanish on ∪B(x_J,2as) and β = Σ_Jb_J1_{I_J}β_J with |β_J| ≤ 1 and b_J²ν(I_J) ≤ μ(J). Then the operator T of 6.2 satisfies ‖T‖ ≤ C_a, with C_a depending only on a (not on μ, s, q).
Proof. (i) μ(J)·D_J ≤ C with D_J = ∫_{|w−x_J|≥2as}|w−x_J|^{−2}dν(w): for ζ = (1−s)e^{ix_J}, c s D_J ≤ Re G_ν(ζ) ≤ 1/|G_μ(ζ)| ≤ 1/Re G_μ(ζ) ≤ C s/μ(J). (ii) For f ∈ L²(ν), z ∈ I_J and μ-a.e. x ∈ J, by 6.1 (with μ ↔ ν), Φ(αf)(x) = 2∫αf/(1−e^{i(x−w)})dν(w), so ∫αf/(1−e^{i(z−w)})dν = ½Φ(αf)(x) + E_J, |E_J| ≤ C a s∫_{|w−x_J|≥2as}|αf|/|w−x_J|²dν. (iii) Average over x ∈ J: ‖Tf‖² ≤ C_aΣ_Jb_J²ν(I_J)[μ(J)^{−1}∫_J|Φ(αf)|²dμ + sup|E_J|²] ≤ C_a[‖Φ(αf)‖² + Σ_Jμ(J)sup|E_J|²]. By Cauchy–Schwarz and (i), μ(J)|E_J|² ≤ C a²s²∫_{|w−x_J|≥2as}|αf|²|w−x_J|^{−2}dν, and Σ_J1_{|w−x_J|≥2as}|w−x_J|^{−2} ≤ C/(a²s²). Since Φ is unitary, ‖Tf‖² ≤ C_a‖αf‖². ∎

So at each scale there are operators with commutators of rank ≤ 3 and norms ≤ C, and the amplitudes b_J are as large as (μ(J)/ν(I_J))^{1/2}, while ν(I_J) is very small: ν(I_J) ≤ C a s Re G_ν ≤ C a s²/μ(J) (hint 5).

**6.4. What is missing.** (a) A lower bound ∬βα(P_N² + P_{N+1}²)dνdν ≥ cN at a scale s ≈ 1/N where (c) fails (hint 4: compare ‖[U^N,φ(V)]‖²_{HS} computed in L²(ν), where it equals 16∬P_N²|φ(z)−φ(w)|²dνdν, with its value in L²(μ), where the kernel of φ(V) is 2(Φφ(x)−Φφ(y))/(1−e^{i(x−y)})). Two difficulties remained: the transition zone of φ between supp β and supp α, and the size of D_J: it is bounded above by C/μ(J) (Lemma 6.3(i)) but a lower bound D_J ≥ c/μ(J) needs |G_μ| ≲ μ(J)/s at height s over J, i.e. no dominant conjugate part, for enough arcs J.
(b) The sum over infinitely many scales with total rank ≤ 3 (hint 5). Lemma 5.3 does this for commutators of the form e^{iy}g(x)(v(x)−v(y)); the operators of 6.2 have a different form, and with a common α and β = Σβ_k the rank stays ≤ 3 but the uniform bound of Lemma 6.3 does not sum over the scales.
