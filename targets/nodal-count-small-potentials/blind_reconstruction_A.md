Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): nodal domains of eigenfunctions of −Δ+tV on the round sphere

Written 21 December 2026, Pacific time. Read for this work: the common rules file and `blind_statements_A.md`; no other file of the repository.

## 0. Verdicts

| Claim | Verdict | Status |
|---|---|---|
| Theorem 1 (main claim) | **VALID** | complete proof in Sections 2–9 |
| Corollary 2 | **VALID** | complete proof in Section 10 |

Corrections to the statements: none is needed. The proof gives slightly more than claimed:

> **Theorem 1⁺.** Let d₁ < d₂ < d₃ and δ > 0. There are ε₀ > 0, a compact interval W ⊂ ℝ with non-empty interior and c > 0, all depending only on d₁, d₂, d₃, δ, such that for every ε with 0 < |ε| < ε₀ there is η > 0 with the following property. If V ∈ C^∞(S²;ℝ), ‖V−V_ε‖_{C¹} < η and t > 0, then for all n ≥ n₀(V,t)
> (a) every eigenvalue λ of −Δ+tV in the n-th cluster with (λ−n(n+1))/t ∈ W is δ-poor;
> (b) the n-th cluster contains at least c(2n+1) such eigenvalues (with multiplicity).

So a C¹-neighbourhood is enough (it contains a C²-neighbourhood), and c does not even depend on ε. Black boxes 2, 3 and 4 of the statements file (averaging theorem, semiclassical measures on Zoll manifolds, Faber–Krahn on S²) are not used, and neither is Egorov's theorem; the parts of them that are needed are proved here in a few lines.

**Route.** K_V(ζ) is the mean of V over the great circle ζ^⊥. (1) An eigenfunction ψ with eigenvalue n(n+1)+tE satisfies, with h = (n(n+1))^{-1/2}, two equations with errors O(h) in L²: (−h²Δ−1)ψ ≈ 0 and (Op_h(K_V(x×ξ/|ξ|))−E)ψ ≈ 0. (2) If the great circle x^⊥ meets {K_V = E} transversally in exactly four points ±ζ₁, ±ζ₂, the two equations force ψ to be, near x, a sum of two real waves 2Re(A_i e^{iS_i/h}) with A_i bounded in H¹, hence compact in L². (3) Invariance of the semiclassical measure under the geodesic flow and under the Hamiltonian flow of K_V gives |A_i(x)|² = const/J_i(x), J_i = |derivative of K_V along x^⊥ at ζ_i|, with the same constant for i = 1, 2. (4) If J₁(x) ≠ J₂(x), then at scale 1/n the eigenfunction is C¹-close to a₁cos u + a₂cos v with a₁ ≠ a₂, whose nodal lines are graphs; a disc of radius r/n meets only O(r) nodal domains instead of O(r²). (5) A localized area bound gives D(ψ) ≤ C(area of the exceptional set + 1/r)n². (6) Geometry: for E close to the saddle value of K_V almost every great circle meets {K_V = E} in four points, and for V_ε with ε ≠ 0 one has J₁ ≠ J₂ outside an explicit null set. Both facts are stable under C¹-small perturbations of V, with constants that do not see higher derivatives. All semiclassical limits are taken for one fixed pair (V,t); they influence only n₀.

## 1. References used

- [DZ] S. Dyatlov, M. Zworski, *Mathematical Theory of Scattering Resonances*, GSM 200, AMS 2019, Appendix E (author's file; statements checked there).
- [GT] D. Gilbarg, N. Trudinger, *Elliptic Partial Differential Equations of Second Order*, Theorems 3.5 and 9.11 (checked).
- [NS] F. Nazarov, M. Sodin, Amer. J. Math. 131 (2009) 1337–1357, Theorem 1.1 (checked in arXiv:0706.2409): there is a > 0 with P(|N(f_n)/n²−a| > ε) ≤ C(ε)e^{−c(ε)n}. Used only for the existence of a > 0 in Corollary 2.

## 2. Notation and black boxes

### 2.1 Notation

‖·‖ and ⟨·,·⟩ are the norm and the scalar product of L²(S²,σ). D(x,s) is the open geodesic disc; for 0 < s ≤ 1, 2s² ≤ σ(D(x,s)) = 2π(1−cos s) ≤ πs². For x ∈ S², z ∈ T_xS² = x^⊥: exp_x(z) = cos|z|·x + (sin|z|/|z|)z. ‖f‖_{C¹} := max|f| + max|∇f|.

By the metric T*S² = {(x,ξ) ∈ ℝ³×ℝ³ : |x| = 1, ξ·x = 0}; S*S² = {|ξ| = 1}. Put ℓ(x,ξ) := x×ξ. The geodesic flow on S*S² is Φ_s(x,ξ) = (cos s·x+sin s·ξ, −sin s·x+cos s·ξ), it is 2π-periodic. For ζ ∈ S² let γ_ζ := {y ∈ S² : y·ζ = 0} (great circle).

(2.1) ℓ∘Φ_s = ℓ, and for ζ ∈ S² the fibre ℓ^{-1}(ζ) ∩ S*S² = {(y,ζ×y) : y ∈ γ_ζ} is exactly one orbit of Φ. For fixed x the map ξ ↦ x×ξ is an isometry of the circle S*_xS² onto γ_x, with inverse ζ ↦ ζ×x.

Let m_ζ be the Φ-invariant probability measure on the orbit ℓ^{-1}(ζ).

For a ∈ ℝ³ let R_a be the vector field R_a(x) = a×x on S² (infinitesimal rotation), R_j := R_{e_j}. As R_af(x) = a·(x×∇f(x)), we have |∇f(x)| = max_{|a|=1}|R_af(x)|.

### 2.2 Great-circle means

For f ∈ C(S²) put K_f(ζ) := (1/2π)∫_{γ_ζ} f. K_f is even, and K_{f∘g} = K_f∘g for g ∈ SO(3). Differentiating along rotations, R_aK_f = K_{R_af} for f ∈ C¹(S²). Hence

(2.2) ‖K_f‖_{C¹} ≤ ‖f‖_{C¹}, and K_f ∈ C^∞(S²) if f ∈ C^∞(S²).

For V ∈ C^∞(S²;ℝ) put V̄(x,ξ) := K_V(ℓ(x,ξ)/|ξ|), ξ ≠ 0. For |ξ| = 1 this is the mean of V over the orbit of Φ through (x,ξ). Let Y_V(ζ) := ζ×∇K_V(ζ), a tangent vector field on S². Because e_j·(ζ×∇K_V) = ∇K_V·(e_j×ζ),

(2.3) e_j·Y_V = R_jK_V = K_{R_jV}; moreover Y_VK_V = 0 and Y_V(−ζ) = Y_V(ζ) (∇K_V is odd).

### 2.3 Semiclassical calculus

Ψ_h^k is the class of semiclassical pseudodifferential operators on the compact manifold S² ([DZ, Def. E.12]; all operators are automatically properly and compactly supported), σ_h the principal symbol, Op_h the quantization of [DZ, Prop. E.15] (with Op_h(1) = I), H_h^s the semiclassical Sobolev norms, {a,b} = ∂_ξa·∂_xb − ∂_xa·∂_ξb. "O(h)" for operators means the norm L² → L². Facts:

- (C1) [Prop. E.16, E.17] σ_h : Ψ_h^k → S^k(T*S²) is onto with kernel hΨ_h^{k−1}. If A ∈ Ψ_h^k, B ∈ Ψ_h^m, then AB ∈ Ψ_h^{k+m}, σ_h(AB) = σ_h(A)σ_h(B), h^{-1}[A,B] ∈ Ψ_h^{k+m−1} has symbol (1/i){σ_h(A),σ_h(B)}, and σ_h(A*) = conj σ_h(A).
- (C2) [Prop. E.22] A ∈ Ψ_h^k is bounded H_h^s → H_h^{s−k} uniformly in h.
- (C3) [Thm. E.33 and Remark 2] If P ∈ Ψ_h^k is elliptic on WF_h(A), A ∈ Ψ_h^0, then ‖Au‖_{H_h^s} ≤ C‖Pu‖_{H_h^{s−k}} + O(h^∞)‖u‖_{H_h^{−N}}. Ellipticity is also required at fibre infinity. For A = Op_h(a), WF_h(A) ⊂ ess-supp a.
- (C4) [Thm. E.42, E.43, E.44] If ‖u_j‖ ≤ C and h_j → 0, a subsequence has a semiclassical measure: a Radon measure μ ≥ 0 on T*S² with ⟨Au_j,u_j⟩ → ∫σ_h(A)dμ for all A ∈ Ψ_h^comp. If Pu_j → 0 in some H_h^{−N}, then μ({σ_h(P) ≠ 0}) = 0. If P = P*, σ_h(P) = p and Pu_j = o(h_j), then ∫{p,b}dμ = 0 for all b ∈ C_c^∞(T*S²).
- (C5) Symbols may depend on h (or on a further parameter) as long as all derivative bounds are uniform; the constants in the L²-bounds and in (C1) depend only on finitely many seminorms [(E.1.6), Prop. E.8, Prop. E.19, Remark 1 after Prop. E.17].
- (C6) −h²Δ ∈ Ψ_h^2 has symbol |ξ|²; multiplication by V has symbol V(x); hL_j := (h/i)R_j ∈ Ψ_h^1 has symbol ξ·(e_j×x) = ℓ_j(x,ξ). For A ∈ Ψ_h^k the operator A^c u := conj(A(conj u)) is in Ψ_h^k with symbol conj(σ_h(A)(x,−ξ)) (clear for the standard quantization in charts).

### 2.4 Other standard facts

- (E1) [GT, Thm. 9.11] Interior estimate ‖w‖_{W^{2,p}(Ω')} ≤ C(‖w‖_{L^p(Ω)}+‖Lw‖_{L^p(Ω)}), Ω' ⋐ Ω, 1 < p < ∞, for L = a^{ij}∂_{ij}+b^i∂_i+c with continuous a^{ij} and bounded b^i, c; C depends only on p, Ω', Ω, the ellipticity and boundedness constants and the moduli of continuity of a^{ij}. In the plane W^{2,2} ⊂ C⁰ and W^{2,4} ⊂ C¹ on discs.
- (E2) Rellich's theorem.
- (E3) For compactly supported Lipschitz w on ℝ²: ∫w² ≤ ¼(∫|∇w|)². (|w(y)| ≤ ½∫|∂₁w|dy₁ and |w(y)| ≤ ½∫|∂₂w|dy₂; multiply and integrate.)

## 3. Two equations for an eigenfunction

Fix V ∈ C^∞(S²;ℝ), t > 0, H := −Δ+tV. For n > t‖V‖_∞ put h = h_n := (n(n+1))^{-1/2}; let Π_n be the orthogonal projection onto the space 𝓗_n of spherical harmonics of degree n and 𝓕_n the (2n+1)-dimensional sum of the eigenspaces of H for the n-th cluster. Eigenvalues in this cluster are written λ = n(n+1)+tE; then |E| ≤ ‖V‖_∞. Constants in O(·) in Sections 3–7 depend on V, t and on fixed cut-offs. Fix Θ ∈ C_c^∞((1/8,8)), Θ = 1 on [1/4,4], and

  v(x,ξ) := Θ(|ξ|²)V̄(x,ξ) ∈ C_c^∞(T*S²).

**Lemma L1.** (i) ‖(1−Π_n)ψ‖ ≤ Ch‖ψ‖ for ψ ∈ 𝓕_n.
(ii) If Hψ = λψ, λ = n(n+1)+tE in the n-th cluster, ‖ψ‖ = 1, then (−h²Δ−1)ψ = h²t(E−V)ψ and ‖ψ‖_{H_h^s} ≤ C_s for every s ≥ 0; so ‖(−h²Δ−1)ψ‖_{H_h^s} ≤ C_s h².
(iii) For the same ψ: ‖(Op_h(v)−E)ψ‖ ≤ Ch.

*Proof.* (i) Let ψ = Σc_jψ_j with orthonormal eigenfunctions ψ_j, eigenvalues n(n+1)+tE_j. Then (−Δ−n(n+1))ψ = tΣc_jE_jψ_j − tVψ has norm ≤ 2t‖V‖_∞‖ψ‖. On the range of 1−Π_n the operator |−Δ−n(n+1)| is ≥ 2n, since |m(m+1)−n(n+1)| ≥ 2n for integers m ≠ n, m ≥ 0. Hence ‖(1−Π_n)ψ‖ ≤ (t‖V‖_∞/n)‖ψ‖.

(ii) The identity is the eigenvalue equation times h². From (1−h²Δ)ψ = (2+h²t(E−V))ψ and (C3) for the everywhere elliptic operator 1−h²Δ (A = I) we get ‖ψ‖_{H_h^{s+2}} ≤ C_s‖ψ‖_{H_h^s}; induct from s = 0.

(iii) *Step 1.* Put X₀ := Op_h(Θ(|ξ|²)). The operator −h²Δ−1 is elliptic on the essential support of 1−Θ(|ξ|²) (including fibre infinity) and annihilates 𝓗_n, so (1−X₀)Π_n = O(h^∞) by (C3), and by (C1)
  Π_nVΠ_n = Π_nVX₀Π_n + O(h^∞) = Π_nOp_h(VΘ(|ξ|²))Π_n + O(h).

*Step 2 (homological equation).* On S*S² let f := V−V̄, so ∫₀^{2π}f(Φ_sρ)ds = 0. Put G₀(ρ) := (1/2π)∫₀^{2π}s f(Φ_sρ)ds. Integrating by parts, d/dr|_{r=0}G₀(Φ_rρ) = (1/2π)∫₀^{2π}s ∂_s[f(Φ_sρ)]ds = f(ρ). Put G(x,ξ) := Θ(|ξ|²)(2|ξ|)^{-1}G₀(x,ξ/|ξ|) ∈ C_c^∞(T*S²). The Hamiltonian field of |ξ|² annihilates |ξ| and equals 2|ξ| times the generator of the unit speed flow, hence {|ξ|²,G} = Θ(|ξ|²)(V−V̄) = VΘ−v. By (C1), Op_h(VΘ)−Op_h(v) = ih^{-1}[−h²Δ,Op_h(G)]+O(h). Because −h²ΔΠ_n = Π_n = Π_n(−h²Δ), we have Π_n[−h²Δ,Op_h(G)]Π_n = 0. Therefore
  (3.1) Π_nVΠ_n = Π_nOp_h(v)Π_n + O(h).

*Step 3.* {|ξ|²,v} = 0, because V̄ and |ξ| are constant along geodesics. By (C1), [−h²Δ,Op_h(v)] = O(h²). For u ∈ 𝓗_n: (−h²Δ−1)Op_h(v)u = [−h²Δ,Op_h(v)]u = O(h²)‖u‖. On the range of 1−Π_n, |−h²Δ−1| ≥ 2nh² ≥ h. So (1−Π_n)Op_h(v)Π_n = O(h), and with (3.1)
  (3.2) Op_h(v)Π_n = Π_nVΠ_n + O(h).

*Step 4.* Apply Π_n to the identity in (ii): Π_nVψ = EΠ_nψ. By (i), Π_nVΠ_nψ = EΠ_nψ+O(h), and by (3.2) and (i), Op_h(v)ψ = Op_h(v)Π_nψ+O(h) = EΠ_nψ+O(h) = Eψ+O(h). ∎

## 4. Distribution of the eigenvalues inside a cluster

**Lemma L2** (A. Weinstein; short proof). Let n(n+1)+tE_{n,j}, 1 ≤ j ≤ 2n+1, be the eigenvalues of H in the n-th cluster. For every f ∈ C([−‖V‖_∞,‖V‖_∞]):
  (1/(2n+1))Σ_jf(E_{n,j}) → (1/4π)∫_{S²}f(K_V)dσ, n → ∞.

*Proof.* By Weierstrass it suffices to take f(s) = s^m, m ≥ 1 (m = 0 is trivial). Let ψ_{n,j} be an orthonormal basis of 𝓕_n of eigenfunctions and P_n the projection onto 𝓕_n. By L1(iii) and (C1), ⟨Op_h(v^m)ψ_{n,j},ψ_{n,j}⟩ = E_{n,j}^m+O(h), uniformly in j. So (1/(2n+1))ΣE_{n,j}^m = (1/(2n+1))tr(P_nA)+O(h), A := Op_h(v^m). By L1(i), ‖P_n−Π_n‖²_{HS} = 2Σ_j(1−‖Π_nψ_{n,j}‖²) = 2Σ_j‖(1−Π_n)ψ_{n,j}‖² = O(nh²); P_n−Π_n has rank ≤ 2(2n+1), so its trace norm is O(n^{1/2}·n^{1/2}h) = O(nh) and |tr((P_n−Π_n)A)| = O(nh). Hence P_n may be replaced by Π_n with an error O(h).

Claim: for A ∈ Ψ_h^comp and any ρ₀ ∈ S*S², (1/(2n+1))tr(Π_nA) → ∫_{SO(3)}σ_h(A)(gρ₀)dg, where g(x,ξ) = (gx,gξ) and dg is the Haar probability measure. Let U_gu = u∘g^{-1} and let Y_n ∈ 𝓗_n be any unit vector. As 𝓗_n is an irreducible representation of SO(3), Schur's lemma gives tr(Π_nA)/(2n+1) = ∫_{SO(3)}⟨AU_gY_n,U_gY_n⟩dg. From any subsequence choose a further one along which Y_n has a semiclassical measure μ_Y; since (−h²Δ−1)Y_n = 0, μ_Y is a probability measure on S*S² (see the proof of L3(a)). For fixed g, U_g^{-1}AU_g ∈ Ψ_h^comp has symbol σ_h(A)∘g, so the integrand tends to ∫σ_h(A)(gρ)dμ_Y(ρ), and it is bounded by ‖A‖. By dominated convergence and Fubini the limit is ∫(∫_{SO(3)}σ_h(A)(gρ)dg)dμ_Y(ρ). SO(3) acts transitively on S*S², so the inner integral does not depend on ρ. This proves the claim.

For A = Op_h(v^m): on S*S², v = K_V∘ℓ and ℓ(gρ₀) = gℓ(ρ₀), so the limit is ∫_{SO(3)}K_V(gζ₀)^m dg = (1/4π)∫_{S²}K_V^m dσ. ∎

## 5. Semiclassical measures

In Sections 5–7 we fix V, t and a sequence of **real** eigenfunctions ψ_k, ‖ψ_k‖ = 1, Hψ_k = λ_kψ_k, λ_k = n_k(n_k+1)+tE_k in the n_k-th cluster, n_k → ∞, E_k → E; h_k := h_{n_k}. After passing to a subsequence, ψ_k has a semiclassical measure μ. Let ν := ℓ_*μ.

**Lemma L3.** (a) μ is a probability measure on S*S²∩{V̄ = E} and ∫b dμ = ∫_{S²}(∫b dm_ζ)dν(ζ) for b ∈ C(S*S²). So ν is a probability measure on {K_V = E}.
(b) ν is invariant under ζ ↦ −ζ and under the flow of Y_V.
(c) Suppose

 (T) {K_V = E} is the disjoint union of C and −C, where C is a connected closed C^∞ curve and ∇K_V ≠ 0 on C.

Then ν = c_*(τ_C+τ_{−C}), where τ_{±C} is the time measure ds of the flow of Y_V on ±C and c_* = 1/(2T) > 0, T being the period of this flow on C.

*Proof.* (a) Let ϑ ∈ C_c^∞((1/2,2)), ϑ = 1 on [3/4,3/2], and X := Op_h(ϑ(|ξ|²)). By (C3) for −h²Δ−1 and L1(ii),
  (5.1) ‖(1−X)ψ_k‖_{H_h^s} = O(h_k²) for every s ≥ 0.
So 1 = ⟨Xψ_k,ψ_k⟩+O(h_k²) → ∫ϑ(|ξ|²)dμ. By (C4) with P = −h²Δ−1 and with P = Op_h(v)−E (L1(iii), E_k → E), μ is carried by {|ξ|² = 1}∩{v = E}, thus μ(T*S²) = 1. By (C4) with P = −h²Δ−1 = P*, Pψ_k = O(h_k²), μ is Φ-invariant. Averaging b over Φ_s, 0 ≤ s ≤ 2π, gives the formula, as the orbit through ρ is ℓ^{-1}(ℓ(ρ)). As V̄ = K_V∘ℓ on S*S², ν lives on {K_V = E}.

(b) *Evenness.* ψ_k is real, so conj⟨Aψ_k,ψ_k⟩ = ⟨A^cψ_k,ψ_k⟩, and by (C6) μ is invariant under (x,ξ) ↦ (x,−ξ); ℓ(x,−ξ) = −ℓ(x,ξ).
*Flow.* Let g be a polynomial on ℝ³ of degree m, and let B := g(hL₁,hL₂,hL₃) with some fixed order of the factors in each monomial. B ∈ Ψ_h^m has symbol g∘ℓ and commutes with Δ **exactly**, because the R_j generate isometries. Therefore t[V,B] = [H,B] and, since H is symmetric and Hψ_k = λ_kψ_k with real λ_k, ⟨[V,B]ψ_k,ψ_k⟩ = 0. The operator h^{-1}[V,B] ∈ Ψ_h^{m−1} has symbol (1/i){V,g∘ℓ} = −(1/i)Σ_j∂_jg(ℓ)·∂_xV·∂_ξℓ_j = iΣ_j∂_jg(ℓ(x,ξ))(R_jV)(x). By (5.1) and (C2), 0 = ⟨h^{-1}[V,B]ψ_k,ψ_k⟩ = ⟨h^{-1}[V,B]Xψ_k,ψ_k⟩+O(h_k²), and h^{-1}[V,B]X ∈ Ψ_h^comp. Let k → ∞ and use (a) and (2.3):
  0 = ∫Σ_j∂_jg(ℓ)(R_jV)(x)dμ = ∫_{S²}Σ_j∂_jg(ζ)K_{R_jV}(ζ)dν(ζ) = ∫_{S²}(Y_Vg)dν.
Polynomials are dense in C¹(S²), so ∫Y_Vg dν = 0 for all g ∈ C¹(S²). If φ_s is the flow of Y_V, then d/ds∫g∘φ_s dν = ∫Y_V(g∘φ_s)dν = 0.

(c) By (2.3) Y_V is tangent to ±C and has no zeros there, so C is one periodic orbit and the invariant finite measures on C are the multiples of τ_C; the same holds for −C. By (2.3) again, ζ ↦ −ζ maps integral curves of Y_V to integral curves of −Y_V, so it maps τ_C to τ_{−C}. By evenness ν has the same multiple on both, and 2c_*T = 1. ∎

## 6. Two-wave structure at good points

**Definition (good points).** 𝒢 = 𝒢_{E,V} is the set of x ∈ S² such that
 (G1) γ_x∩{K_V = E} consists of exactly four points ±ζ₁(x), ±ζ₂(x);
 (G2) J_i(x) := |∂_τK_V(ζ_i(x))| > 0 for i = 1, 2, where ∂_τ is the arclength derivative along γ_x (the value at −ζ_i is the same, as K_V is even);
 (G3) J₁(x) ≠ J₂(x).

By the implicit function theorem and compactness of γ_x, 𝒢 is open, and near each of its points the ζ_i can be chosen as C^∞ functions of x. Put η_i(x) := ζ_i(x)×x ∈ S*_xS², so that x×η_i = ζ_i. In terms of V̄: for x ∈ 𝒢, {ω ∈ S*_xS² : V̄(x,ω) = E} = {±η₁(x),±η₂(x)}, and these zeros of V̄(x,·)−E are simple.

**Lemma L4 (two waves).** Assume (T). Every x₀ ∈ 𝒢 has an open neighbourhood B ⊂ 𝒢 (a disc that depends only on V, E, x₀) such that, after passing to a subsequence,
  ψ_k = Σ_{i=1,2}2Re(A_ie^{iS_{i,k}/h_k}) + r_k on B, ‖r_k‖_{L²(B)} → 0,
where A_i ∈ L²(B), S_{i,k} ∈ C^∞(B;ℝ) is bounded in C²(B), ∇S_{i,k} → η_i uniformly on B, and
  (6.1) |A_i(x)|² = c_*/(2πJ_i(x)) for almost every x ∈ B, with c_* from L3(c) (independent of i and x₀).

*Proof.* **Step 1 (coordinates in the fibres).** Since the four zeros of V̄(x₀,·)−E are simple and are the only ones, there are κ ∈ (0,1/4) and a disc B₁ ∋ x₀, contained in a coordinate chart with coordinates (x₁,x₂), such that for all x in the closure of B₁ the set {ω ∈ S*_xS² : |V̄(x,ω)−E| < κ} is the union of four open arcs I_{±1}(x), I_{±2}(x), depending smoothly on x, with disjoint closures, I_{−i} = −I_i, ±η_i(x) ∈ I_{±i}(x), on each of which V̄(x,·) is a diffeomorphism onto (E−κ,E+κ) with non-vanishing derivative. (Take disjoint closed arcs around the four zeros on which ∂_ωV̄(x₀,·) ≠ 0. Outside them and at their end points |V̄(x₀,·)−E| ≥ 2κ for some κ > 0. For x near x₀ the derivative still does not vanish on the arcs, |V̄(x,·)−E| ≥ κ outside them, and V̄(x,·)−E runs monotonically from beyond ∓κ to beyond ±κ on each of them.) Let N_{±i} := {(x,rω) : x ∈ B₁, |r²−1| < κ, ω ∈ I_{±i}(x)}. As V̄ is homogeneous of degree 0 in ξ, the map
  (x,ξ) ↦ (x,y), y = (|ξ|²−1, V̄(x,ξ)−E),
is a diffeomorphism from N_i onto B₁×(−κ,κ)². Write its inverse as ξ = Ξ_i(x,y); components ξ_j, Ξ_{i,j} of covectors at x ∈ B₁ refer to dx₁, dx₂. For |E'−E| < κ put η_i(x,E') := Ξ_i(x,(0,E'−E)), the unique point of I_i(x) with V̄ = E'; η_i(x,E) = η_i(x).

**Step 2 (phases).** For fixed E' the 1-form η_i(·,E') on B₁ is closed. Indeed, its graph Λ is the part in N_i of {|ξ|² = 1, V̄ = E'}; there d|ξ|² and dV̄ are linearly independent (already on the fibres), and {|ξ|²,V̄} = 0. Hence the Hamiltonian fields of |ξ|² and V̄ are tangent to Λ, span TΛ, and the symplectic form vanishes on them; so Λ is Lagrangian, i.e. the form is closed. As B₁ is a disc, η_i(·,E') = d_xS_i(·,E') with S_i ∈ C^∞(B₁×(E−κ,E+κ);ℝ). Put S_{i,k} := S_i(·,E_k).

**Step 3 (microlocal decomposition).** Only k with |E_k−E| < κ/4 are considered.

(∗) *Let b_k ∈ C_c^∞(T*S²) be supported in a fixed compact subset of {1/4 < |ξ|² < 4}, and b_k = b_{1,k}(|ξ|²−1)+b_{2,k}(V̄−E_k) with b_{1,k}, b_{2,k} supported in the same set, everything bounded in C^∞ uniformly in k. Then ‖Op_h(b_k)ψ_k‖ = O(h_k).* (Below the symbols depend on k only through E_k, and they are smooth functions of (x,ξ,E') for |E'−E| ≤ κ/4; so the uniformity is clear.) In fact v = V̄ on {1/4 ≤ |ξ|² ≤ 4}, so by (C1), (C5) Op_h(b_k) = Op_h(b_{1,k})(−h²Δ−1)+Op_h(b_{2,k})(Op_h(v)−E_k)+O(h), and L1 applies.

Let β ∈ C_c^∞((−κ,κ)²), β = 1 on [−κ/2,κ/2]²; ω₁ ∈ C_c^∞(B₁), 0 ≤ ω₁ ≤ 1, ω₁ = 1 on a smaller disc B ∋ x₀, B ⊂ 𝒢. Put χ_{±i} := ω₁(x)β(|ξ|²−1,V̄(x,ξ)−E) on N_{±i} and 0 elsewhere. Then χ_{±i} ∈ C_c^∞(T*B₁), and χ_{−i}(x,ξ) = χ_i(x,−ξ).

 (6.2) ω₁ψ_k = Σ_{i=1,2}(Op_h(χ_i)+Op_h(χ_{−i}))ψ_k + O(h_k) in L².
By (5.1), ω₁ψ_k = Op_h(ω₁ϑ(|ξ|²))ψ_k+O(h_k). The symbol b := ω₁ϑ(|ξ|²)−Σ_iχ_i−Σ_iχ_{−i} vanishes where ||ξ|²−1| ≤ κ/2 and |V̄−E| ≤ κ/2. So on supp b the function m_k := (|ξ|²−1)²+(V̄−E_k)² is ≥ (κ/4)², and b = [b(|ξ|²−1)/m_k](|ξ|²−1)+[b(V̄−E_k)/m_k](V̄−E_k). Apply (∗).

 (6.3) ‖(hD_{x_j}−∂_{x_j}S_{i,k})Op_h(χ_i)ψ_k‖_{L²(B₁)} = O(h_k), j = 1, 2 (D = −i∂).
The operator equals Op_h((ξ_j−∂_{x_j}S_{i,k})χ_i)+O(h) (cut off outside supp ω₁ in B₁, at the cost of O(h^∞)). On N_i, with y_k := (0,E_k−E), the Taylor formula on the square (−κ,κ)² gives ξ_j−∂_{x_j}S_{i,k}(x) = Ξ_{i,j}(x,y)−Ξ_{i,j}(x,y_k) = Σ_{l=1,2}(y−y_k)_l∫₀¹∂_{y_l}Ξ_{i,j}(x,y_k+s(y−y_k))ds, and (y−y_k)₁ = |ξ|²−1, (y−y_k)₂ = V̄−E_k. Apply (∗).

**Step 4 (compactness).** Let ω₂ ∈ C_c^∞(B₁), ω₂ = 1 near supp ω₁, ψ_{i,k} := ω₂Op_h(χ_i)ψ_k; replacing Op_h(χ_i)ψ_k by ψ_{i,k} costs O(h^∞). Put A_{i,k} := e^{−iS_{i,k}/h_k}ψ_{i,k}. Then ‖A_{i,k}‖ = O(1), and hD_{x_j}A_{i,k} = e^{−iS_{i,k}/h_k}(hD_{x_j}−∂_{x_j}S_{i,k})ψ_{i,k} = O(h_k) in L² by (6.3), i.e. **∇A_{i,k} is bounded in L²**. (This is the only place where the errors in L1 have to be O(h) and not just o(1). The semiclassical measure alone would only control the mean of |A_{i,k}|² over small discs, not the modulus at most points.) The supports lie in a fixed compact subset of B₁. By Rellich a subsequence of A_{i,k} converges in L²(B₁) to some A_i. As ψ_k is real, (C6) gives Op_h(χ_{−i})ψ_k = conj(Op_h(χ_i)ψ_k)+O(h_k). So (6.2) yields on B: ψ_k = Σ_i2Re(A_{i,k}e^{iS_{i,k}/h_k})+O(h_k) = Σ_i2Re(A_ie^{iS_{i,k}/h_k})+o(1) in L²(B).

**Step 5 (modulus of A_i).** Let b₀ ∈ C_c^∞(T*S²;ℝ) be supported in {(x,ξ) ∈ N_i : x ∈ B, y ∈ (−κ/2,κ/2)²}, where χ_i = 1. The symbol [b₀(x,ξ)−b₀(x,η_i(x,E_k))]χ_i vanishes for y = y_k, so as in (6.3) it has the form required in (∗). Therefore Op_h(b₀)ψ_k = Op_h(b₀χ_i)ψ_k = b₀(x,η_i(x,E_k))ψ_{i,k}+O(h_k), and
  ∫b₀²dμ = lim‖Op_h(b₀)ψ_k‖² = lim∫b₀(x,η_i(x,E_k))²|A_{i,k}|²dσ = ∫_Bb₀(x,η_i(x))²|A_i(x)|²dσ(x).
Squares of such b₀ are uniformly dense in the non-negative continuous functions with compact support in this open set. So the projection to B of the restriction of μ to graph(η_i|_B) is |A_i|²dσ.

Compute the same measure from L3. ζ_i(B) lies in one component C' ∈ {C,−C}. Let ζ(s) be an integral curve of Y_V on C', u(s) a smooth unit vector field (locally in s) orthogonal to ζ(s), and x(s,θ) := cosθ·u(s)+sinθ·ζ(s)×u(s). Then ∂_θx = ζ(s)×x, so (s,θ) ↦ (x,∂_θx) parametrizes ℓ^{-1}(C'), and by L3 the measure μ is c_*ds dθ/2π there. The vectors x, ∂_θx, ζ are orthonormal, ∂_sx ⊥ x and ∂_sx·ζ = −x·ζ'(s), so the Jacobian of (s,θ) ↦ x is
  |∂_sx×∂_θx| = |x·ζ'(s)| = |x·(ζ×∇K_V(ζ))| = |∇K_V(ζ)·(x×ζ)| = |∂_τK_V(ζ)|,
because x×ζ is the unit tangent vector of γ_x at ζ. On the part of ℓ^{-1}(C') that is the graph of η_i|_B this is J_i(x) > 0 and the map to B is a diffeomorphism. So the projected measure is c_*/(2πJ_i(x))dσ(x), which proves (6.1). ∎

For x ∈ 𝒢 put a_i(x) := 2(c_*/(2πJ_i(x)))^{1/2}. The pairs (a_i(x),±η_i(x)), i = 1, 2, are defined on all of 𝒢 up to the order of i, depend continuously on x, and a₁(x), a₂(x) > 0, a₁(x) ≠ a₂(x), η₁(x) ≠ ±η₂(x).

**Lemma L5 (scale h).** Assume (T). After passing to a subsequence of (ψ_k) the following holds for all R ≥ 1 and κ > 0. For k ≥ k₀(R,κ) there is a measurable set 𝒢_k ⊂ 𝒢 with σ(𝒢∖𝒢_k) ≤ κ such that for every x ∈ 𝒢_k there are θ₁, θ₂ ∈ ℝ with
  ‖ψ_k(exp_x(h_ky))−Σ_{i=1,2}a_i(x)cos(η_i(x)·y+θ_i)‖_{C¹({y ∈ T_xS² : |y| ≤ R})} ≤ κ.

*Proof.* 𝒢 is covered by countably many discs B^{(m)} as in L4; by a diagonal argument L4 holds on all of them along one subsequence. Finitely many compact sets B' ⊂ B^{(m)} cover 𝒢 up to measure κ/2, so it suffices to prove the assertion on one B' ⊂ B = B^{(m)} (with an exceptional set of measure κ/(2M) if M sets are used). Identify T_xS² with ℝ² by a smooth orthonormal frame on B and let T_y(x) := exp_x(h_ky). For |y| ≤ R+2 and large k, T_y maps B' diffeomorphically into B, with Jacobian in [1/2,2]. Put θ_{i,k}(x) := S_{i,k}(x)/h_k+arg A_i(x), F_{k,x}(y) := Σ_ia_i(x)cos(η_i(x)·y+θ_{i,k}(x)) = Σ_i2Re(A_i(x)e^{iS_{i,k}(x)/h_k+iη_i(x)·y}) (a.e. x). Then
  Q_k := ∫_{B'}∫_{|y|≤R+2}|ψ_k(T_yx)−F_{k,x}(y)|²dy dσ(x) → 0:
the contribution of r_k(T_yx) is ≤ C_R‖r_k‖²_{L²(B)}; ∫_{B'}|A_i(T_yx)−A_i(x)|²dσ(x) → 0 uniformly in |y| ≤ R+2 (approximate A_i in L² by continuous functions); and S_{i,k}(T_yx)/h_k = S_{i,k}(x)/h_k+∇S_{i,k}(x)·y+O(h_k) with ∇S_{i,k} → η_i uniformly. By Chebyshev's inequality, outside a set of measure ≤ Q_k^{1/2} of points x ∈ B' we have ∫_{|y|≤R+2}|ψ_k(exp_x(h_ky))−F_{k,x}(y)|²dy ≤ Q_k^{1/2}.

For such x let u(y) := ψ_k(exp_x(h_ky)) and w := u−F_{k,x}. In normal coordinates the metric of S² has coefficients g_{ij}(z) = δ_{ij}+O(|z|²) that do not depend on x. So u solves L_ku = 0, L_k := Δ_{g(h_k·)}+h_k²(λ_k−tV(exp_x(h_ky))), and the coefficients of L_k converge to those of Δ+1 with all derivatives on {|y| ≤ R+2}, with rate O(h_k), uniformly in x. As (Δ+1)F_{k,x} = 0 and the a_i are bounded on B', L_kw = −(L_k−Δ−1)F_{k,x} = O(h_k) uniformly. By (E1) with p = 2 and then p = 4, ‖w‖_{C¹(|y|≤R)} ≤ C_R(Q_k^{1/4}+h_k) → 0. ∎

## 7. Counting nodal domains

**Lemma L6 (unequal amplitudes).** Let a₁ > a₂ > 0, let η₁, η₂ ∈ ℝ² be unit vectors, s := |det(η₁,η₂)| > 0, ρ ≥ 1, R₀ := (2ρ+π)/s. There is κ₀ > 0, which can be chosen as a continuous function of (a₁,a₂,s), such that for all θ₁, θ₂ and all f ∈ C¹({|y| ≤ R₀}) with ‖f−F‖_{C¹} ≤ κ₀, F(y) = a₁cos(η₁·y+θ₁)+a₂cos(η₂·y+θ₂), the disc {|y| ≤ ρ} is contained in a set Q ⊂ {|y| ≤ R₀} for which {f ≠ 0}∩Q has at most ρ+3 connected components.

*Proof.* Use the affine coordinates u = η₁·y+θ₁, v = η₂·y+θ₂; ∂_u (v fixed) is the derivative along a vector of length 1/s. Put s₀ := (1−((a₁+a₂)/(2a₁))²)^{1/2} > 0 and κ₀ := min{(a₁−a₂)/2, a₁s₀s/2}. If |F| ≤ κ₀ at a point, then |cos u| ≤ (a₂+κ₀)/a₁ ≤ (a₁+a₂)/(2a₁), so |∂_uF| = a₁|sin u| ≥ a₁s₀. Hence at every zero of f, where |F| ≤ κ₀,
  (7.1) |∂_uf| ≥ a₁s₀−κ₀/s ≥ a₁s₀/2 > 0 and ∂_uf has the sign of ∂_uF = −a₁sin u.
Choose integers m₋ < m₊ with θ₁−ρ−π < πm₋ ≤ θ₁−ρ and θ₁+ρ ≤ πm₊ < θ₁+ρ+π, and Q := {πm₋ ≤ u ≤ πm₊, |v−θ₂| ≤ ρ}. Clearly {|y| ≤ ρ} ⊂ Q. For y ∈ Q, |η₁·y| ≤ ρ+π and |η₂·y| ≤ ρ, so |y| ≤ (2ρ+π)/s = R₀. Fix v with |v−θ₂| ≤ ρ. For integers m ∈ [m₋,m₊], at u = πm we have (−1)^mF ≥ a₁−a₂ ≥ 2κ₀, so (−1)^mf > 0. On (πm,π(m+1)) the function f(·,v) changes sign, and by (7.1) all its zeros have ∂_uf of the same sign; so there is exactly one zero g_m(v), and g_m is continuous by the implicit function theorem. Therefore {f ≠ 0}∩Q is the union of the m₊−m₋+1 connected sets between consecutive graphs (the first and last bounded by u = πm₋ and u = πm₊), and m₊−m₋+1 < (2ρ+2π)/π+1 ≤ ρ+3. ∎

**Proposition P.** Assume (T). After passing to a subsequence, limsup_{k→∞}D(ψ_k)/n_k² ≤ 24π·σ(S²∖𝒢_{E,V}).

*Proof.* Fix r ≥ 7 and κ > 0, write h = h_k. "k large" may depend on r, κ, V, t and the sequence.

*Discs.* Let {x_j} be a maximal set of points of S² with mutual distances ≥ rh. The discs D(x_j,rh/2) are disjoint and have area ≥ r²h²/2; the discs D(x_j,rh) cover S². So there are at most 8π/(r²h²) points x_j, and every x lies in at most m₀ := 39 of the discs D(x_j,2rh) (the corresponding discs D(x_j,rh/2) are disjoint subsets of D(x,5rh/2), whose area is ≤ 25πr²h²/4). Let φ_j(x) := max(0,min(1,2−dist(x,x_j)/(rh))) and χ_j := φ_j/(Σ_iφ_i²)^{1/2}. Then supp χ_j is contained in the closure of D(x_j,2rh), Σχ_j² = 1, and Σ_j|∇χ_j|² ≤ Σ_j|∇φ_j|² ≤ m₀/(rh)² a.e., because Σφ_i² ≥ 1.

*Every nodal domain has a substantial part in one disc.* Let U be a nodal domain of ψ_k and u := ψ_k1_U. u is Lipschitz (ψ_k vanishes on ∂U), and testing the equation with u gives ∫|∇u|² = ∫(λ_k−tV)u². As Σχ_j∇χ_j = 0,
  Σ_j∫|∇(χ_ju)|² = ∫|∇u|²+∫u²Σ_j|∇χ_j|² ≤ (λ_k+t‖V‖_∞+m₀/(rh)²)∫u² ≤ (3/h²)Σ_j∫(χ_ju)²
for k large, since h²λ_k → 1 and m₀ ≤ r². So there is an index j = j(U) with w := χ_ju ≢ 0 and ∫|∇w|²dσ ≤ (3/h²)∫w²dσ. In geodesic polar coordinates (ϱ,θ) at x_j, dσ = sinϱ dϱdθ, |∇w|² = w_ϱ²+w_θ²/sin²ϱ, and ½ ≤ sinϱ/ϱ ≤ 1 for ϱ ≤ 2rh, k large. Hence, for w as a function on the plane with Lebesgue measure, ∫|∇w|²dy ≤ (6/h²)∫w²dy. By (E3) and the Cauchy–Schwarz inequality ∫w²dy ≤ ¼|{w ≠ 0}|∫|∇w|²dy, so |{w ≠ 0}| ≥ 2h²/3 and
  (7.2) σ(U∩D(x_j,2rh)) ≥ h²/3 for j = j(U).
(Up to the null set ∂D(x_j,2rh).) The sets U∩D(x_j,2rh) are disjoint for different U and σ(D(x_j,2rh)) ≤ 4πr²h². So for every j at most 12πr² nodal domains U have j(U) = j.

*Good discs.* Choose a compact set 𝒢' ⊂ 𝒢 with σ(𝒢∖𝒢') ≤ κ. On 𝒢' the continuous functions a_i, |a₁−a₂| and |det(η₁,η₂)| are bounded and bounded away from 0. So the numbers κ₀ of L6 for ρ = 3r (with the larger amplitude first) have a positive lower bound κ' on 𝒢', and R₀ ≤ R' < ∞ on 𝒢'. Let 𝒢_k be the set of L5 for R = R' and min(κ,κ'). Let x ∈ 𝒢'∩𝒢_k. By L6 for f(y) = ψ_k(exp_x(hy)) the disc D(x,3rh) is contained in a set in which {ψ_k ≠ 0} has at most 3r+3 components; every nodal domain that meets D(x,3rh) contains one of them. So at most 3r+3 nodal domains meet D(x,3rh). If D(x_j,rh/2) contains such a point x, then D(x_j,2rh) ⊂ D(x,3rh), and at most 3r+3 nodal domains U have j(U) = j.

*Summation.* The number of j for which D(x_j,rh/2) does not meet 𝒢'∩𝒢_k is at most σ(S²∖(𝒢'∩𝒢_k))/(r²h²/2) ≤ 2(σ(S²∖𝒢)+2κ)/(r²h²). Therefore, for k large,
  D(ψ_k) ≤ (8π/(r²h²))(3r+3)+(2(σ(S²∖𝒢)+2κ)/(r²h²))·12πr² = h^{-2}[24π(r+1)/r²+24π(σ(S²∖𝒢)+2κ)].
Since h_k²n_k² → 1, let k → ∞, then r → ∞ and κ → 0. (The subsequence of L5 does not depend on r, κ.) ∎

## 8. Geometry of K_V for V near V_ε

Let d₁ < d₂ < d₃, Σ := d₁+d₂+d₃, q(ζ) := d₁ζ₁²+d₂ζ₂²+d₃ζ₃², and V₀ = q|_{S²}. If u, w is an orthonormal basis of ζ^⊥, the mean of (cos s·u_j+sin s·w_j)² is ½(u_j²+w_j²) = ½(1−ζ_j²), and the mean of (cos s·u₁+sin s·w₁)⁴ is (3/8)(1−ζ₁²)². So

(8.1) K₀ := K_{V₀} = ½(Σ−q), K_{V_ε} = ½(Σ−q)+(3ε/8)(1−ζ₁²)².

**Lemma L7 (window).** For every δ' > 0 there are, depending only on d₁, d₂, d₃, δ': a compact set 𝒦 ⊂ S² with σ(S²∖𝒦) < δ'/2, a compact interval W ⊂ ℝ with non-empty interior, and constants η₁ > 0, κ₃ > 0, c > 0 such that for every even K ∈ C^∞(S²;ℝ) with ‖K−K₀‖_{C¹} ≤ η₁:
(i) for every E ∈ W the set {K = E} is the disjoint union of C and −C, where C is a connected closed C^∞ curve on which ∇K ≠ 0;
(ii) for every x ∈ 𝒦 and E ∈ W, γ_x∩{K = E} consists of exactly four points ±ζ₁, ±ζ₂. If γ_x is parametrized by arclength θ and θ₁, θ₂ are the parameters of ζ₁, ζ₂, then θ₁−θ₂ ∉ πℤ, |∂_θK(θ_i)| ≥ κ₃ and ∂_θK(θ₁), ∂_θK(θ₂) have opposite signs;
(iii) σ({K ∈ int W}) ≥ 8πc.

*Proof.* Let μ₁(x) ≤ μ₂(x) be the eigenvalues of the quadratic form q on the plane x^⊥; they are continuous and d₁ ≤ μ₁ ≤ d₂ ≤ μ₂ ≤ d₃ (interlacing). If x₂ ≠ 0, then x^⊥ contains a vector of the form (1,b,0), and q(1,b,0)−d₂|(1,b,0)|² = d₁−d₂ < 0, so μ₁(x) < d₂. So {μ₁ = d₂} ⊂ {x₂ = 0} is a null set, and σ({μ₁ > s}) → 0 as s ↑ d₂. Choose s₀ ∈ (d₁,d₂) with σ({μ₁ > s₀}) < δ'/2, put 𝒦 := {μ₁ ≤ s₀}, choose s₀ < s₁ < s₂ < d₂ and W := [½(Σ−s₂),½(Σ−s₁)]. For E = ½(Σ−s) ∈ W, s ∈ [s₁,s₂], we have K₀−E = ½(s−q). Below η₁ is taken small enough, depending only on d_i, s₀, s₁, s₂.

(i) Write ζ = (cosα,sinα cosβ,sinα sinβ), 0 ≤ α ≤ π. Then q = d₁+(d_β−d₁)sin²α with d_β := d₂cos²β+d₃sin²β ∈ [d₂,d₃]. Let s₋ := ½(d₁+s₁), s₊ := ½(s₂+d₂). Where s₋ ≤ q ≤ s₊, (s₋−d₁)/(d₃−d₁) ≤ sin²α ≤ (s₊−d₁)/(d₂−d₁) < 1, so |∂_αq| = 2(d_β−d₁)sinα|cosα| ≥ 4κ₂ with κ₂ > 0. Let η₁ ≤ min{κ₂,(s₁−s₋)/8,(s₊−s₂)/8}. Fix β. On [0,π/2] q increases strictly from d₁ to d_β ≥ d₂, so {s₋ ≤ q ≤ s₊} is an interval [α₋,α₊] ⊂ (0,π/2). For α ≤ α₋, K−E ≥ ½(s−s₋)−η₁ > 0; for α₊ ≤ α ≤ π/2, K−E ≤ ½(s−s₊)+η₁ < 0; on [α₋,α₊], ∂_αK ≤ −2κ₂+η₁ < 0. So there is exactly one zero α(β) ∈ (0,π/2) of K−E, and α(·) is C^∞ and 2π-periodic by the implicit function theorem. C := {α = α(β)} is a simple closed curve in {ζ₁ > 0}, {K = E} has no point with ζ₁ = 0, and by evenness its part in {ζ₁ < 0} is −C.

(ii) Let x ∈ 𝒦 and let θ be an arclength parameter on γ_x with q = ½(μ₁+μ₂)−½(μ₂−μ₁)cos2θ. Put f₀ := K₀−E = ½(s−q) and f := K−E on γ_x; |f−f₀| ≤ η₁, |f'−f₀'| ≤ η₁. We have (f₀')² = ¼(μ₂−μ₁)²sin²2θ = (q−μ₁)(μ₂−q). Where |f₀| ≤ η₁, |q−s| ≤ 2η₁, so q−μ₁ ≥ s₁−s₀−2η₁ and μ₂−q ≥ d₂−s₂−2η₁; for η₁ small, |f₀'| ≥ 2κ₃ there with κ₃ := ¼((s₁−s₀)(d₂−s₂))^{1/2} > 0; let also η₁ ≤ κ₃. On [0,π/2] f₀ decreases strictly from ½(s−μ₁) ≥ ½(s₁−s₀) > η₁ to ½(s−μ₂) ≤ −½(d₂−s₂) < −η₁. On the interval {|f₀| ≤ η₁} we have f' ≤ −κ₃; before it f > 0, after it f < 0. So f has exactly one zero in [0,π/2], it lies in the interval {|f₀| ≤ η₁}, and f' ≤ −κ₃ there. In the same way f has exactly one zero in [π/2,π], and f' ≥ κ₃ there. By evenness the zeros in [π,2π] are the antipodal points.

(iii) If 8η₁ ≤ s₂−s₁, then {K ∈ int W} ⊃ {s₁+2η₁ < q < s₂−2η₁}, a non-empty open set that depends only on d_i, s₁, s₂, η₁. Let 8πc be its area. ∎

For K as in L7, x ∈ 𝒦, E ∈ W put j_K(x,E) := |J₁−J₂| = |∂_θK(θ₁)+∂_θK(θ₂)|. If K = K_V, then for E ∈ W

(8.2) {x ∈ 𝒦 : j_{K_V}(x,E) > 0} ⊂ 𝒢_{E,V}.

*Continuity.* (α) For fixed K the function j_K is continuous on 𝒦×W, because the four zeros are simple. (β) Let K, K̃ both be as in L7 and ‖K−K̃‖_{C¹} ≤ η. Then |j_K−j_{K̃}| ≤ 2η+2ϖ(η/κ₃) on 𝒦×W, where ϖ is the modulus of continuity of the derivative of K̃ along great circles, uniform over all great circles. Indeed the zeros θ_i, θ̃_i lie in one interval on which |∂_θK̃| ≥ κ₃ with constant sign, and |K̃(θ_i)−E| = |K̃(θ_i)−K(θ_i)| ≤ η, so |θ_i−θ̃_i| ≤ η/κ₃ and |∂_θK(θ_i)−∂_θK̃(θ̃_i)| ≤ η+ϖ(η/κ₃).

**Lemma L8 (asymmetry).** Let 0 < |ε| < d₃−d₁ and ‖K_{V_ε}−K₀‖_{C¹} ≤ η₁. There is a closed null set Z_ε ⊂ S², independent of E, such that j_{K_{V_ε}}(x,E) > 0 for all x ∈ 𝒦∖Z_ε and all E ∈ W.

*Proof.* Let ρ := 1−x₁² ≠ 0, f₁ := (e₁−x₁x)/√ρ, f₂ := x×f₁ = (x×e₁)/√ρ, an orthonormal basis of x^⊥, and ζ(θ) := cosθf₁+sinθf₂. Then ζ₁(θ) = √ρcosθ. Let q₁₁, q₂₂, q₁₂ be the matrix elements of q in this basis:
  ρq₁₁ = d₁−2d₁x₁²+x₁²q(x), ρq₂₂ = d₂x₃²+d₃x₂², ρq₁₂ = (d₃−d₂)x₁x₂x₃.
By (8.1) and (1−ρcos²θ)² = const+(½ρ²−ρ)cos2θ+(ρ²/8)cos4θ, the function F(θ) := K_{V_ε}(ζ(θ)) is
  F(θ) = b+Re(z e^{−2iθ})+κ₄cos4θ, κ₄ = 3ερ²/64,
  ρ Im z = −½(d₃−d₂)x₁x₂x₃, ρ Re z = P_ε(x) := −¼[d₁−2d₁x₁²+x₁²q(x)−d₂x₃²−d₃x₂²]+(3ε/8)(½ρ³−ρ²).
Let Z_ε := {x ∈ S² : (1−x₁²)·x₁x₂x₃·P_ε(x) = 0}. Each factor is a polynomial that does not vanish identically on S²; for the last one, P_ε(e₂) = ¼(d₃−d₁)−3ε/16 > 0. So Z_ε is closed, and it is a null set (zero set of a non-zero real-analytic function on the connected surface S²).

Let x ∈ 𝒦∖Z_ε, E ∈ W and suppose j = 0. Then z = Ae^{2iα} with A > 0, κ₄ ≠ 0 and sin4α = 2Re z·Im z/A² ≠ 0. By L7(ii) F(θ₁) = F(θ₂) = E, F'(θ₁)+F'(θ₂) = 0 and θ₁−θ₂ ∉ πℤ. Put m := ½(θ₁+θ₂), w := ½(θ₁−θ₂); sin2w ≠ 0. With F(θ) = b+Acos(2θ−2α)+κ₄cos4θ,
  0 = F(θ₁)−F(θ₂) = −2sin2w[X+Ycos2w], 0 = F'(θ₁)+F'(θ₂) = −4[Xcos2w+Ycos4w],
  X := Asin(2m−2α), Y := 2κ₄sin4m.
Eliminating X: Y(cos4w−cos²2w) = −Ysin²2w = 0. So Y = 0, X = 0, that is sin4m = 0 and 2m−2α ∈ πℤ. Hence sin4α = sin4m = 0, a contradiction. ∎

## 9. Proof of Theorem 1

Let δ > 0 and δ' := δ/(48π). Take 𝒦, W, η₁, κ₃, c from L7 and put ε₀ := min{d₃−d₁, η₁/(2‖x₁⁴‖_{C¹(S²)})}. These depend only on d₁, d₂, d₃, δ.

*Choice of 𝒰.* Let 0 < |ε| < ε₀. By (2.2) ‖K_{V_ε}−K₀‖_{C¹} ≤ |ε|‖x₁⁴‖_{C¹} < η₁/2, so L8 applies. Let O ⊃ Z_ε be open with σ(O) < δ'/2. On the compact set (𝒦∖O)×W the continuous function j_{K_{V_ε}} is positive, hence ≥ 2κ_ε for some κ_ε > 0. Choose η ∈ (0,η₁/2) with 2η+2ϖ(η/κ₃) ≤ κ_ε, ϖ the modulus for K̃ = K_{V_ε}. Let 𝒰 := {V ∈ C^∞(S²;ℝ) : ‖V−V_ε‖_{C¹} < η}. It contains a C²-ball around V_ε. For V ∈ 𝒰, (2.2) gives ‖K_V−K_{V_ε}‖_{C¹} < η and ‖K_V−K₀‖_{C¹} < η₁. So L7 holds for K = K_V, and by (β) and (8.2), for **every V ∈ 𝒰 and every E ∈ W**:

(9.1) (T) holds, and σ(S²∖𝒢_{E,V}) ≤ σ(S²∖𝒦)+σ(O) < δ'.
(9.2) σ({K_V ∈ int W}) ≥ 8πc.

Only first derivatives of V−V_ε were used.

*Number of eigenvalues in the window.* Fix V ∈ 𝒰, t > 0. Apply L2 to continuous functions 0 ≤ f ≤ 1_W that increase to 1_{int W}: liminf_n(1/(2n+1))#{j : E_{n,j} ∈ W} ≥ (1/4π)σ({K_V ∈ int W}) ≥ 2c. So for n ≥ n₁(V,t) at least c(2n+1) eigenvalues λ of the n-th cluster satisfy (λ−n(n+1))/t ∈ W.

*They are δ-poor for large n.* Suppose not. Then there are n_k → ∞, eigenvalues λ_k = n_k(n_k+1)+tE_k in the n_k-th cluster with E_k ∈ W, and real eigenfunctions ψ_k, ‖ψ_k‖ = 1, for λ_k with D(ψ_k) > δn_k². Pass to a subsequence with E_k → E ∈ W. By (9.1), (T) holds for (V,E), and Proposition P gives, along a subsequence, limsup D(ψ_k)/n_k² ≤ 24πσ(S²∖𝒢_{E,V}) ≤ 24πδ' = δ/2, a contradiction. (Multiple eigenvalues need no special treatment: ψ_k is an arbitrary real eigenfunction for λ_k.) So there is n₂(V,t) such that for n ≥ n₂ all eigenvalues of the n-th cluster with (λ−n(n+1))/t ∈ W are δ-poor. Take n₀ := max(n₁,n₂). This proves Theorem 1⁺, hence Theorem 1. ∎

## 10. Proof of Corollary 2

**Lemma L9.** Let φ ≢ 0 be a real C^∞ solution of −Δφ+Qφ = 0 on S², Q ∈ C^∞(S²;ℝ), with D(φ) < ∞. Then N(φ) ≤ D(φ)−1 or Z(φ) = ∅ (and then N(φ) = 0).

*Proof.* Let Z = Z(φ) ≠ ∅ and let N' be a finite number ≤ N(φ). In a compact Hausdorff space distinct components are separated by open-closed sets, so Z = K₁⊔…⊔K_{N'} with non-empty compact K_j. For a compact K ⊊ S² let b(K)+1 be the number of components of S²∖K, i.e. b(K) = rank H̃₀(S²∖K).

(1) b is additive on disjoint compact sets K, K': Mayer–Vietoris for S² = (S²∖K)∪(S²∖K') with H₁(S²) = 0 = H̃₀(S²) gives H̃₀(S²∖(K∪K')) ≅ H̃₀(S²∖K)⊕H̃₀(S²∖K').

(2) b(K_j) ≥ 1. Otherwise S²∖K_j is connected. Let Ω be an open neighbourhood of K_j that does not meet the other K_i. Mayer–Vietoris for S² = Ω∪(S²∖K_j) gives H̃₀(Ω∖K_j) ≅ H̃₀(Ω); so every component of Ω contains exactly one component of Ω∖K_j. Let Ω₀ be a component of Ω that meets K_j. Then Ω₀∖K_j is non-empty and connected, and φ has no zeros there; say φ > 0 on it. So φ ≥ 0 in Ω₀, φ vanishes at a point of Ω₀, and Δφ−Q⁺φ = −Q⁻φ ≤ 0 in Ω₀. The strong maximum principle [GT, Thm. 3.5] (L elliptic with bounded coefficients in a domain, zero order coefficient c ≤ 0, Lu ≤ 0, u attains a non-positive minimum in the interior ⟹ u constant), applied in charts to L = Δ−Q⁺, shows that φ is constant in Ω₀. So φ ≡ 0 there, a contradiction.

So D(φ)−1 = b(Z) = Σb(K_j) ≥ N'. ∎

*Proof of Corollary 2.* Let (d₁,d₂,d₃) = (1,2,3), δ := a/2 > 0, fix ε with 0 < |ε| < ε₀ and let 𝒰 be the C¹-ball found in Section 9, c the constant there. Put 𝒱 := ∪_{s>0}s𝒰. Each s𝒰 is open in the C¹-topology, hence in the C²-topology; so 𝒱 is non-empty, open, and t𝒱 ⊂ 𝒱 for t > 0.

Let V ∈ 𝒱, V = tV' with t > 0, V' ∈ 𝒰, and let (φ_j) be an orthonormal basis as in the statement. By min–max |λ_j−n(n+1)| ≤ ‖V‖_∞ for n² < j ≤ (n+1)². So for n > ‖V‖_∞ the indices n² < j ≤ (n+1)² are exactly those of the n-th cluster, and an eigenvalue of multiplicity m belongs to m indices. By Theorem 1 for n ≥ n₀(V',t) at least c(2n+1) of these j have a δ-poor eigenvalue. For them L9 gives, if n is large, N(φ_j) ≤ D(φ_j) ≤ (a/2)n² ≤ (2a/3)λ_j, because λ_j ≥ n(n+1)−‖V‖_∞ ≥ (3/4)n². Let n₁ be such that all this holds for n ≥ n₁. For J > (n₁+1)² let m := ⌊√J⌋; then
  #{j ≤ J : N(φ_j) ≤ (2a/3)λ_j} ≥ Σ_{n=n₁}^{m−1}c(2n+1) = c(m²−n₁²), J < (m+1)²,
so the liminf in the statement is ≥ c > 0.

If N(φ_j) = (a+o(1))λ_j held along a set Λ of indices of density one, then N(φ_j) > (2a/3)λ_j for all large j ∈ Λ (as a > 0), so the set {j : N(φ_j) ≤ (2a/3)λ_j} would have density zero, a contradiction. ∎

## 11. Special cases, degenerate cases, uniformity

1. **Uniformity.** V ∈ 𝒰 enters the constants c, σ(S²∖𝒢_{E,V}) and (T) only through ‖K_V−K_{V_ε}‖_{C¹} ≤ ‖V−V_ε‖_{C¹}. Higher derivatives of V enter the constants of L1 and the speed of convergence in L4, L5, thus only n₀(V,t). The compactness argument in Section 9 is made for one fixed (V,t), so no uniformity of n₀ is claimed or needed.
2. **ε = 0 and non-triviality.** If ε = 0, then κ₄ = 0 in L8, F is symmetric about the direction α, and J₁ = J₂ for every x with (G1), (G2). So 𝒢_{E,V₀} = ∅ for all E and the argument says nothing about V₀. For a window at the saddle value this has to be so: for V₀ the variables μ₁(x), μ₂(x) of L7 separate (sphero-conal coordinates, q = Σ−μ₁−μ₂), the eigenspaces are spanned by products M(μ₁)N(μ₂), nodal lines cross, and D/n² is largest, about 0.30–0.35, exactly near the saddle value (Section 12). So assertion (a) of Theorem 1⁺ fails for V₀ and small δ, and η has to tend to 0 as ε → 0. The weaker conclusion of Theorem 1 is not violated by V₀: near the two extreme values of K₀ one of the factors M, N has few zeros, so there a small fixed proportion of the eigenvalues is δ-poor. But this uses the product structure and is special to separable potentials (V₀, or V depending on x₃ only). For an open set of potentials and E near an extreme value of K_V the great circles with normals in {K_V = E} cover only a narrow band; in the large rest (the "shadow") ψ is only known to be small, and no bound for the number of nodal domains there, except the trivial one by area, comes out of the present method. This is why the window is placed at the saddle value, where the shadow has small area, and why the asymmetry J₁ ≠ J₂, i.e. ε ≠ 0, is needed. (This item is not used in the proof.)
3. **δ large.** For δ > 1 the claim is trivial by Courant's theorem (D(φ) ≤ (n+1)² for the n-th cluster). The content is in small δ. As δ → 0 the window W of the proof shrinks to the saddle value K₀(e₂) = ½(d₁+d₃) and c → 0. This is why the proof gives a fixed proportion for each δ, and not o(n²) for one fixed V.
4. **t.** For fixed n and t → 0 the eigenfunctions converge to those of Π_nVΠ_n (if its spectrum is simple); the theorem needs t fixed and n → ∞, and n₀ depends on t through L1. Large t is allowed.
5. **Constant K_V** (for instance V odd or constant): excluded, as K_{V_ε} is not constant and 𝒰 is a small C¹-ball.
6. **Reality and multiplicity.** Reality of ψ is used twice: the waves with phases ±S_{i,k} have conjugate amplitudes, and ν is even, so that the two antipodal curves ±C carry the same mass. Without (T) different components of {K_V = E} could carry different masses and (6.1) would have different constants; this is why (T) is checked for all V ∈ 𝒰, E ∈ W.

## 12. Numerical checks (not part of the proof)

Folder `code_blind_A/`; the first four scripts named below run without arguments, the counts come from `python3 count_nodal.py 60,120,240 0,0.5,2 1.2,1.45 16`. Data: d = (0,1,2.3) and, unless stated otherwise, eigenfunctions of Π_nV_εΠ_n (the limit t → 0 at fixed n). `check_geometry.py`: formula (8.1), the formulas for F, z, κ₄ and the criterion of L8 agree with direct computation to 10⁻¹⁵; the shadow area tends to 0 at the saddle value. `check_matrix.py`: matrix elements against quadrature (10⁻¹⁴). `check_amplitudes.py`: least-squares fit of the eigenfunction by the two predicted waves at 60 random good points, compared with a_i² = 2c_*/(πJ_i), c_* = 1/(2T), no free constant:

| n | ε | a_i²(fitted)/a_i²(predicted), 10%–90% quantiles | predicted a₁²/a₂², 10%–90% | median relative residual of the fit |
|---|---|---|---|---|
| 100 | 2 | 0.98–1.06 | 0.74–1.34 | 0.083 |
| 400 | 2 | 0.993–1.004 | 0.75–1.34 | 0.017 |
| 800 | 2 | 0.998–1.002 | 0.74–1.34 | 0.008 |
| 800 | 0.5 | 0.998–1.006 | 0.88–1.12 | 0.009 |
| 800 | 0 | 0.993–1.002 | 1–1 | 0.008 |

`check_full_operator.py`: the same comparison for true eigenfunctions of −Δ+tV_ε, ε = 2, t = 5, with the coupling of the degrees n−6,…,n+6. The L²-mass outside degree n is 4.0·10⁻⁵, 1.0·10⁻⁵, 2.5·10⁻⁶ for n = 60, 120, 240 (∼ n^{−2}, as in L1(i)), the ratios a_i²(fitted)/a_i²(predicted) lie in 0.94–1.08, 0.96–1.02, 0.99–1.01 (10%–90% quantiles), while the predicted a₁²/a₂² varies over 0.74–1.51.

`count_nodal.py`: number of nodal domains (sector even in x₂, x₃; domains on which |φ| stays below 10⁻⁸max|φ| are omitted, because in the shadow the computed values are rounding errors; near-crossings are resolved by the sign of the bilinear saddle value; for ε = 0, where nodal lines cross, by plain pixel connectivity):

| n | ε = 0, E ≈ 1.21 / 1.45 | ε = 0.5, E ≈ 1.20 / 1.45 | ε = 2, E ≈ 1.21 / 1.45 |
|---|---|---|---|
| 60 | D/n² = 0.339 / 0.207 | 0.028 / 0.017 | 0.017 / 0.031 |
| 120 | 0.339 / 0.208 | 0.014 / 0.008 | 0.007 / 0.018 |
| 240 | 0.334 / 0.212 | 0.007 / 0.003 | 0.003 / 0.012 |

For ε = 0 the count is of order n², for ε ≠ 0 it grows roughly like n. Over the whole range of E, for ε = 0 and n = 80 (K₀(e₃) = 0.5, saddle 1.15, K₀(e₁) = 1.65): D/n² ≈ 0.01, 0.11, 0.21, 0.31–0.35, 0.25, 0.10, 0.03 at E ≈ 0.53, 0.69, 0.90, 1.15, 1.40, 1.55, 1.62.

## 13. Literature

- The question is in the literature: F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines* (Proc. ICM 2010, arXiv:1003.4237), Section 6.5: instead of perturbing the round metric "one can add a small potential V to the Laplacian on the sphere. The question remains just as hard." They do not formulate a conjecture for potentials; for metrics they write that it is "tempting to expect" the random behaviour.
- The mechanism is known heuristically in physics: G. Blum, S. Gnutzmann, U. Smilansky, Phys. Rev. Lett. 88 (2002) 114101 (separable systems, D of order n²); Y. Elon, S. Gnutzmann, C. Joas, U. Smilansky, J. Phys. A 40 (2007) 2689–2707 ("when a separable system is slightly perturbed, all nodal crossings will open").
- L3(b) is contained in F. Macià, G. Rivière, Comm. Math. Phys. 345 (2016), Proposition 2.2(iii); L2 is A. Weinstein's theorem (Duke Math. J. 44 (1977)).
- M. Ingremeau (arXiv:1612.01911) proves lower bounds ch^{−2} for sums of two distorted plane waves; there infinitely many waves pass through a point. It does not concern the present situation.
- I found no publication that contains or implies Theorem 1 or Corollary 2 (web and arXiv search on 21 December 2026). Verdict: apparently new; the tools are standard.
