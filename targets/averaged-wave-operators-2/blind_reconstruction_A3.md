Curated by Paata Ivanisvili

# Blind reconstruction A3: averages of the past and of the future, commutators of rank at most 3 (N013)

## 0. Status, what was read, times

All times are Pacific time, 22 December 2026.

- Start 07:07 with `blind_statements_A3.md` only (level 1).
- Level 1 lasted 90 minutes, until 08:37. State saved before that (last version 08:35, md5 01641028aaf9680600ace30c460b5795): Sections 3 and 4 complete; formulas (5.1), (5.2), the model case (5.7) and a first form of the gluing Lemma 5.3 (its complete proof, with the order of the choices, was written at 08:52). The key claim (K) was not proved at level 1.
- `blind_hints_A3.md` (level 2, md5 5ad404d4b8decd9dac2304199828ee8d) opened at 08:37. Section 6 works out hints 1–4 as far as I got. Proposition 5.4 and the statement (OS) were found after 08:37 but do not use the hints.
- First version 08:42, final version 09:14. Theorem 5.6 was found after 09:00; it uses no hint.
- Not opened: every other file of the folder (in particular `blind_hints_A.md`, which hint 1 mentions, and any other reconstruction), the sheet N013, the paper on almost intertwiners, git history.
- Literature: only after Sections 3–6 were written, see Section 7.

## 1. Verdict table (final)

| Claim | Verdict |
|---|---|
| (c) ⇒ (a) | VALID; complete proof in Section 3 |
| (a) ⇒ (b₃) | VALID (trivial) |
| (b₃) ⇒ (c) | NOT RECONSTRUCTED. Reduced to the claim (K) (Section 4), and (K) rigorously to the one-scale statement (OS) (Lemma 5.3, Proposition 5.4). (OS) is the smallest missing step. |
| A₃ | NOT RECONSTRUCTED (because of (b₃) ⇒ (c)); no sign that it is false; the direction (b₃) ⇒ (c) is confirmed for the measures of Theorem 5.6 |
| A₃′ | NOT RECONSTRUCTED in general (follows from (K), Section 4.3). PROVED for sufficiently lacunary Bernoulli measures (Theorem 5.6), for every r ≥ 3 |

No correction of the statements was found necessary. (K): if μ is singular, has no atoms and (c) fails, then there is a bounded X on L²(μ) with rank(XU−UX) ≤ 3 such that D_N(X) does not tend to 0 weakly.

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

## 5. The key claim (K)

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

**Proposition 5.4 (reduction of (K) to one scale at a time).** Let μ be singular without atoms. Suppose there are C₀, c > 0, functions φ_m analytic in a neighbourhood of the closed unit disc with |φ_m| ≤ C₀ there, closed sets F_m with μ(𝕋∖F_m) → 0 and max_{F_m}|φ_m| → 0, Lipschitz functions g_m with |g_m| ≤ 1, and N_m → ∞ such that
(i) |∫g_m·D_{N_m}(φ_m(S))1 dμ| ≥ c,
(ii) φ_m(S)e^{ikx} → 0 and φ_m(S)*(ḡ_me^{ikx}) → 0 in L²(μ) for every k ∈ ℤ.
Then (K) holds.
Proof. Let p_m be polynomials with |p_m − φ_m| ≤ 2^{−m} on the closed disc, X_m = g_m(p_m(S) − p_m(U)). X_m has finite rank, ‖X_m‖ ≤ 2C₀+2, and [X_m,U] has the kernel e^{iy}g_m(x)(v_m(x) − v_m(y)), v_m = p_m(S)1 a trigonometric polynomial (5.2). |p_m| is small on F_m and bounded elsewhere, so p_m(U) → 0 and p_m(U)*ḡ_m → 0 strongly; with (ii), ‖φ_m(S)−p_m(S)‖ ≤ 2^{−m} and density, X_m → 0, X_m* → 0 strongly and v_m → 0 in L²(μ). D_N commutes with the multiplication g_m and D_N(p_m(U)) = 0, so |⟨D_{N_m}(X_m)1,1⟩| ≥ c − 2^{1−m}. Lemma 5.3 with f₀ = g₀ = 1. ∎

So the smallest missing step is
**(OS)** For every singular μ without atoms that does not satisfy (c), find φ_m, F_m, g_m, N_m as in Proposition 5.4.
Natural choice of g_m: a Lipschitz approximation of conj sgn D_{N_m}(φ_m(S))1, so that (i) becomes a lower bound for ‖D_{N_m}(φ_m(S))1‖_{L¹(μ)}. By (5.1) and (5.2), D_N(φ(S))1(x) = −∫Φ_N(x−y)(v(x) − v(y))dμ(y) with v = φ(S)1.

Candidates and what the numerics show (Section 8):
- φ = z^M, M, N ~ 1/r: (i) holds strongly (‖D_N(S^M)1‖_{L¹} ≈ 1 at six consecutive scales for the Cantor measure, ≈ 0.001 for a measure that satisfies (c) at the scale), but the second half of (ii) fails (‖S*^Mḡ‖ ≈ 0.9–1).
- φ = q_a − q_b, q_a(z) = exp(−C∫(ξ+z)/(ξ−z)1_{V_a}dm), V_a = a-neighbourhood of (most of) supp μ, a ≈ r, b ≫ a, C large: |q_a| = e^{−C} on V_a, q_a ≈ 1 at heights ≫ a, so φ(S) behaves like "averages at scale a minus averages at scale b". For a lacunary Bernoulli measure with 4 levels all conditions hold at three consecutive scales: coefficient 0.50, 0.42, 0.36; ‖φ(S)1‖ = 0.69, 0.20, 0.007; ‖φ(S)*ḡ‖ ≤ 0.02. For lacunary measures this can be made rigorous with a different φ, see Theorem 5.6. Heuristic reason: let the level-j pairs have distance r_j with r_{j+1} ≪ r_j. For r_{k+1} → 0 with r_1, …, r_k fixed, S acts on functions that are equal on the level-(k+1) pairs like the operator S of the measure with k levels, and on functions that are odd on these pairs like U. So a function φ that is ≈ 1 near the eigenvalues of S that belong to level k, ≈ 0 near those of the levels < k and on supp μ, gives φ(S) ≈ E_k − E_{k−1} (E_j = averages over the level-j clusters). Then φ(S)1 ≈ 0, φ(S)*(ḡf) ≈ 0 for g = ±1 odd on the level-(k+1) pairs, and for N ~ 1/r_{k+1} the function D_N(φ(S))1 is of size 1 and odd on these pairs.
- With fixed test functions f₀ = g₀ = 1 and no multiplier, sums of localized functions φ (reproducing-kernel powers with optimized phases) do not work: Σ|⟨D_N(κ_J(S))1,1⟩| decays from scale to scale (0.115, 0.032, 0.010, 0.0039, 0.0014 for the Cantor measure), because the contributions within one pair of clusters cancel.

For the general case the obstacles seen so far are: at points where the conjugate part of G(ζ) = ∫(ξ+ζ)/(ξ−ζ)dμ dominates its real part (heavy masses far from x compared with the mass at scale r near x), the amplitude |1−θ(ζ)| = 2/|1+G(ζ)| of φ(S)1 is much smaller than r/μ(B(x,r)); and (ii) must be proved for a general structure of μ at scale r.

**Theorem 5.6 (A₃′ for a class of measures; complete proof).** There are r_1 > r_2 > … > 0 such that the law μ of Σ_jε_jr_j (ε_j independent, uniform on {0,1}) is singular, has no atoms, does not satisfy (c), and for every integer r ≥ 3 there is a bounded X on L²(μ) with rank(XU−UX) = r for which D_N(X) does not tend to 0 weakly.

*Lemma A.* Let ν be the uniform measure on m distinct points e^{iy_1}, …, e^{iy_m}, η > 0. For all sufficiently small ρ > 0, the uniform measure κ on the n = 2m points e^{iy_i}, e^{i(y_i+ρ)} has the following property. There is φ analytic near the closed disc with |φ| ≤ 17 there, |φ| ≤ η on supp κ, |tr φ(S_κ)| ≥ (½ − η)n and ‖φ(S_κ)e^{ijx}‖ ≤ η for |j| ≤ 1/η. (S_κ = P₀U on L²(κ).)
Proof. λ is an eigenvalue of S_κ iff G_κ(λ) = 1 (from (U−λ)f = ⟨Uf,1⟩1), and then |λ| < 1. As ρ → 0, S_κ → S_ν ⊕ U_ν in norm on (functions equal on the pairs) ⊕ (functions odd on the pairs). So m eigenvalues stay in |z| ≤ 1−d, d = d(ν) > 0, and for each i exactly one eigenvalue λ_i tends to ξ = e^{iy_i}. Near ξ, G_κ(z) = (1/n)[(ξ+z)/(ξ−z) + (ξ′+z)/(ξ′−z)] + O_ν(1), ξ′ = e^{i(y_i+ρ)}. If |z−ξ| ≥ 10ρ, or |z−ξ| ≤ ρ/3, or |z−ξ′| ≤ ρ/3, then the two fractions do not cancel and the bracket has modulus ≥ c/min(|z−ξ|,|z−ξ′|). Since λ_i → ξ as ρ → 0, in each of these cases (1/n)[…] at z = λ_i would tend to ∞, which contradicts G_κ(λ_i) = 1. Hence, for small ρ, ρ/3 ≤ |λ_i−ξ|, |λ_i−ξ′| ≤ 11ρ. Since Re G_κ(λ_i) = 1 ≥ (1−|λ_i|²)/(n|ξ−λ_i|²), also 1−|λ_i|² ≤ 121nρ². Put φ = Σ_iκ_i, κ_i(z) = ((1−|λ_i|²)/(1−λ̄_iz))⁴. |κ_i| ≤ 16 on the disc, κ_i(λ_i) = 1, and |κ_i(z)| ≤ (C nρ²/|z−λ_i/|λ_i||)⁴; |1−λ̄_ie^{ix}| = |e^{ix}−λ_i| on the circle. So for ρ → 0: |φ| ≤ 17, |φ| ≤ C(nρ)⁴ + o(1) on supp κ, φ(λ_i) → 1, φ → 0 at the other m eigenvalues, hence tr φ(S_κ) = Σφ(λ) → m (sum over all eigenvalues). ‖φ‖_{L²(𝕋)} → 0. Let F_j^κ be the image of e^{ijx} under the Clark map L²(κ) → K_θ, f ↦ (1−θ)∫f(ξ)/(1−ξ̄z)dκ. Then F_j^κ → F_j^ν pointwise in the disc, with equal norms 1, hence in H². So ‖φ(S_κ)e^{ijx}‖ ≤ ‖φF_j^κ‖₂ ≤ 17‖F_j^κ−F_j^ν‖ + ‖φF_j^ν‖₂ → 0. ∎

*Lemma B.* Let κ (uniform on n points x_i) and φ be as in Lemma A with η ≤ 1/100, A = φ(S_κ) as a matrix in the normalized basis. For all sufficiently small r > 0 the uniform measure κ′ on the points x_i, x_i + r, the number N = ⌊π/r⌋ and the function g(x_i) = γ_i, g(x_i+r) = −γ_i, γ_i = conj(−iA_{ii})/|A_{ii}| (0 if A_{ii} = 0) satisfy |∫g·D_N(φ(S_{κ′}))1 dκ′| ≥ 1/5, ‖φ(S_{κ′})e^{ijx}‖ ≤ 2η, ‖φ(S_{κ′})*(ḡe^{ijx})‖ ≤ 2η for |j| ≤ 1/η.
Proof. As r → 0, S_{κ′} → S_κ ⊕ U_κ (functions equal on the pairs ⊕ odd on the pairs), so φ(S_{κ′}) → A ⊕ φ(U_κ) in norm, and |φ(U_κ)| ≤ η. This gives the last two bounds (ḡe^{ijx} is odd on the pairs up to O(r)). On the pair i, e^{±imx} = e^{±imx_i}(1, e^{±iτ}), τ = mr. The part of U^{−m}φ(S)U^m1 that is odd on the pairs is (i sin τ/2)ψ_m up to η + o(1), and that of U^mφ(S)U^{−m}1 is −(i sin τ/2)ψ_{−m}, where ψ_{±m}(x_i) = Σ_lA_{il}e^{±im(x_l−x_i)}. Since (1/N)Σ_{m≤N}sin(mr)e^{imy} → 2/π for y = 0 and → 0 for y ≠ 0 (Abel summation), the odd part of D_N(φ(S_{κ′}))1 at x_i tends to −(2i/π)A_{ii} (up to 2η), and ∫g D_N1 dκ′ → (2/π)(1/n)Σ|A_{ii}| + O(2η) ≥ (2/π)|tr A|/n − 2η − o(1) ≥ 1/5 (even parts are orthogonal to odd g). ∎

*Proof of the theorem.* Start with two points. At stage k let μ_k be the uniform measure on 2^k points. Lemma A with ν = μ_k, η_k = 2^{−k}/100 and ρ = r_{k+1} gives φ_k on μ_{k+1}; Lemma B with r = r_{k+2} gives g_k, N_k = ⌊π/r_{k+2}⌋ on μ_{k+2}. All conditions on r_{k+2} are of the form "sufficiently small", also those of Lemma A at the next stage. Extend g_k to a C¹ function, |g_k| ≤ 1, constant near each point of supp μ_{k+2}. For fixed k, all quantities in Lemma B depend continuously on the measure (they are limits of polynomials in e^{ix} and its integrals, by von Neumann's inequality), so they change by at most a factor 2 if Σ_{j≥k+3}r_j is small enough; the same holds for max|φ_k| ≤ 2η_k on supp μ. Choose the r_j inductively with these finitely many conditions, and with 2^kr_{k+1} → 0. Then μ is singular (supp μ is covered by 2^k arcs of length ≤ 2r_{k+1}), has no atoms (μ{x} ≤ 2^{−k}), and fails (c): for every x ∈ supp μ and s = 2r_k/3, B(x,s) contains only one half of the level-(k−1) cluster of x and B(x,2s) both, so μ(B(x,2s)) ≥ 2μ(B(x,s)). Proposition 5.4 applies with φ_k, F_k = supp μ, g_k, N_k and c = 1/10 (N_k → ∞, η_k → 0). So (K) holds for μ; by the quoted theorem the rank is exactly 3, and Section 4.3 gives every r ≥ 3. ∎
(The one-step construction was checked numerically, `code_blind_A3/check_one_step.py`: the coefficient equals (2/π)·½ = 0.3183 in all cases.)

**5.7. Model case.** Pairs of tight clusters C_j, C_j′ (diameter ≪ r) at distance r, mass 1/(2L) each, the pairs spaced 2π/L ≫ r. Let v = A on C_j′ and 0 on C_j (smooth in between), A = 2rLa. The operator with the kernel (v(x) − v(y))/(1 − e^{i(x−y)}) has norm ≈ a (between the clusters of a pair) + O(A) (rest, a discrete Hilbert transform), and by (5.1) with N = π/r, ⟨D_N(X)1_{∪C_j},1_{∪C_j′}⟩ ≈ −(2/π)a ≠ 0. This is the mechanism: at scale 1/N the measure has two separated parts of comparable mass.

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
Proof. (i) μ(J)·D_J ≤ C with D_J = ∫_{|w−x_J|≥2as}|w−x_J|^{−2}dν(w): for ζ = (1−s)e^{ix_J}, c s D_J ≤ Re G_ν(ζ) ≤ 1/|G_μ(ζ)| ≤ 1/Re G_μ(ζ) ≤ C s/μ(J). (ii) For f ∈ L²(ν), z ∈ I_J and μ-a.e. x ∈ J, by 6.1 (with μ ↔ ν), Φ(αf)(x) = 2∫αf/(1−e^{i(x−w)})dν(w), so ∫αf/(1−e^{i(z−w)})dν = ½Φ(αf)(x) + E_J, |E_J| ≤ C a s∫_{|w−x_J|≥2as}|αf|/|w−x_J|²dν. (iii) Average over x ∈ J: ‖Tf‖² ≤ C_aΣ_Jb_J²ν(I_J)[μ(J)^{−1}∫_J|Φ(αf)|²dμ + sup|E_J|²] ≤ C_a[‖Φ(αf)‖² + Σ_Jμ(J)sup|E_J|²]. By Cauchy–Schwarz and (i), μ(J)|E_J|² ≤ C a²s²∫_{|w−x_J|≥2as}|αf|²|w−x_J|^{−2}dν, and Σ_J1_{|w−x_J|≥2as}|w−x_J|^{−2} ≤ C/(as²) (the points x_J are 2s-separated). Since Φ is unitary, ‖Tf‖² ≤ C_a‖αf‖². ∎

So at each scale there are operators with commutators of rank ≤ 3 and norms ≤ C, and the amplitudes b_J are as large as (μ(J)/ν(I_J))^{1/2}, while ν(I_J) is very small: ν(I_J) ≤ C a s Re G_ν ≤ C a s²/μ(J) (hint 5).

**6.4. What is missing on this route.** (a) A lower bound ∬βα(P_N² + P_{N+1}²)dνdν ≥ cN at a scale s ≈ 1/N where (c) fails (hint 4: compare ‖[U^N,φ(V)]‖²_{HS} computed in L²(ν), where it equals 16∬P_N²|φ(z)−φ(w)|²dνdν, with its value in L²(μ), where the kernel of φ(V) is 2(Φφ(x)−Φφ(y))/(1−e^{i(x−y)})). Two difficulties remained: the transition zone of φ between supp β and supp α, and the size of D_J: it is bounded above by C/μ(J) (Lemma 6.3(i)) but a lower bound D_J ≥ c/μ(J) needs |G_μ| ≲ μ(J)/s at height s over J, i.e. no dominant conjugate part, for enough arcs J.
(b) The sum over infinitely many scales with total rank ≤ 3 (hint 5). Lemma 5.3 does this for commutators of the form e^{iy}g(x)(v(x)−v(y)); the operators of 6.2 have a different form, and with a common α and β = Σβ_k the rank stays ≤ 3 but the uniform bound of Lemma 6.3 does not sum over the scales.

## 7. Literature (searched 08:53, after Sections 3–6 were written)

- R. V. Bessonov, The past and future wave operators on the singular spectrum, arXiv:1106.5203 (J. Math. Sci. 182 (2012), 587–594), Theorem 1: for singular unitary U₁, U₂ and rank(AU₁−U₂A) ≤ 2 the difference of the averaged future and past wave operators tends weakly to 0. This is the quoted theorem (for U₁ = U₂ = U, Cesàro means).
- V. V. Kapustin, On wave operators on the singular spectrum, J. Math. Sci. 172 (2011), 207–214 (Conjecture 1.2), restated in arXiv:1504.03820 (2015): for singular spectral measures and any commutator of finite rank the Cesàro means of U₂ⁿXU₁⁻ⁿ − U₂⁻ⁿXU₁ⁿ tend to 0; the paper says the question is open for rank three and higher. **Theorem 5.6 refutes this conjecture for every rank ≥ 3 (with U₁ = U₂ = U and a singular measure without atoms).** A₃ would describe exactly the measures for which all averages vanish.
I did not find the statements A₃, A₃′ in the literature. No text from a copy of this repository appeared in the results.

## 8. Numerical checks (evidence only)

All in `code_blind_A3/` (discrete models, exact finite-dimensional formulas):
- `check_identity.py`: (5.1) and (5.2), errors ≤ 10^{−14}; rank[p(S),U] = 2.
- `check_nu_model.py`: G_μG_ν = 1, the formulas for ψ_n, (6.1) (differences ≤ 10^{−17}), rank[X,U] = 3.
- `check_LB.py`: a resolvent formula for S and the decay of the version without multipliers (values above).
- `check_L1.py`: ‖D_N(S^M)1‖_{L¹(μ)} at consecutive scales and the failure of the adjoint condition for φ = z^M.
- `check_cutoff.py`: the operators g(q_a − q_b)(S).
- `check_one_step.py`: the one-step construction of Theorem 5.6 (eigenvalues, trace, smallness, coefficient 0.3183 = 1/π).
