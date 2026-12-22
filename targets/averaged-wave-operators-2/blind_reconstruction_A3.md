Curated by Paata Ivanisvili

# Blind reconstruction A3: averages of the past and of the future, commutators of rank at most 3 (N013)

## 0. Status, what was read, times

All times are Pacific time, 22 December 2026.

- Start 07:07 with `blind_statements_A3.md` only (level 1).
- Partial version saved 08:15: Sections 1–4 are complete, Section 5 (the key direction) is open.
- Not opened so far: `blind_hints_A3.md`, every other file of the folder, the sheet, the paper on almost intertwiners, git history. No literature search.

## 1. Verdict table (partial version)

| Claim | Verdict so far |
|---|---|
| (c) ⇒ (a) | VALID, proof in Section 3 |
| (a) ⇒ (b₃) | trivial |
| (b₃) ⇒ (c) | reduced to the key claim (K) in Section 4; (K) NOT YET RECONSTRUCTED |
| A₃′ | reduced to the same key claim (K) in Section 4 |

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

## 5. The key claim (K)

Open in this version.
