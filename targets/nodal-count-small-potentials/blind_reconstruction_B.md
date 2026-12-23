Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): almost all eigenfunctions of a cluster have few nodal domains

Written 21 December 2026, Pacific time. Read for this work: the common rules file, `blind_statements_A.md`, `blind_statements_B.md` and my own report `blind_reconstruction_A.md` ("report A"); no other file of the repository.

## 0. Verdicts

| Claim | Verdict | Status |
|---|---|---|
| Theorem B | **VALID** | complete proof in Sections 1–5 |
| Corollary | **VALID** | complete proof in Section 6 |
| Addition (n₀ uniform in t ∈ (0,1]) | **VALID** | Theorem B: Sections 2 and 5; Theorem 1 of file A: Section 7 |

Corrections to the statements: none is needed. The proof gives slightly more:

> **Theorem B⁺.** For N ≥ 1 let V₀^{(N)} be the even real polynomial (restricted to S², degree ≤ 2N, see Section 3) whose mean over the great circle ζ^⊥ is
>   K_N(ζ) = (ζ₁²−ζ₂²)(1+ζ₃²+ζ₃⁴+…+ζ₃^{2N−2}).
> For example V₀^{(1)} = 2(x₂²−x₁²), V₀^{(2)} = (8/3)(x₂⁴−x₁⁴).
> For every δ ∈ (0,1) there are N, η > 0 and a compact set W ⊂ (−1,1)∖{0} such that for every V ∈ C^∞(S²;ℝ) with ‖V−V₀^{(N)}‖_{C¹} < η and every T₀ < ∞ there is n₀ = n₀(V,T₀) with the following property. For all n ≥ n₀ and **all t ∈ (0,T₀]**
> (a) every eigenvalue λ of −Δ+tV in the n-th cluster with (λ−n(n+1))/t ∈ W is δ-poor;
> (b) the n-th cluster contains at least (1−δ/2)(2n+1) such eigenvalues (with multiplicity).

So V₀ is explicit, a C¹-neighbourhood is enough, and t may range over any bounded interval (0,T₀].

**Route.** Let φ be the longitude about the axis e₃. On S², K_N = (1−ζ₃^{2N})cos2φ. (1) The mean over great circles multiplies spherical harmonics of even degree l by P_l(0) ≠ 0, so K_N is the mean of a polynomial. (2) For every E ∈ (−1,1), E ≠ 0, the level set {K_N = E} is one pair of antipodal closed curves, the rounded boundaries of two thin or thick lunes with corners at ±e₃: for large N *every* level curve looks like a separatrix, not only the ones near the saddle value as in report A. (3) If |x₃| is not small, the great circle x^⊥ stays away from ±e₃, where K_N ≈ cos2φ. It meets {K_N = E} in exactly four points ±ζ₁, ±ζ₂, transversally, and in the limit N → ∞ the derivatives J_i of K_N along x^⊥ at ζ_i satisfy J₁−J₂ = 4(1−E²)x₁x₂/|x₃| (up to the order of ζ₁, ζ₂). So for all E in a compact W ⊂ (−1,1)∖{0} all x outside a small set are good points in the sense of report A. (4) The energies outside W carry a small proportion of the eigenvalues. (5) Everything is stable under C¹-small perturbations of V. Proposition P of report A then gives D ≤ δn². (6) In the two places where t could spoil the estimates one can divide *exact* identities by t.

## 1. What is used from report A

Notation of report A: γ_x = S²∩x^⊥; K_f(ζ) = mean of f over γ_ζ; Π_n; 𝓕_n; h = (n(n+1))^{−1/2}; ‖f‖_{C¹} = max|f|+max|∇f|; eigenvalues in the n-th cluster of −Δ+tV are written λ = n(n+1)+tE, |E| ≤ ‖V‖_∞.

- (1.1) [A, (2.2)] K_f is even, K_f ∈ C^∞ if f ∈ C^∞, ‖K_f‖_{C¹} ≤ ‖f‖_{C¹}, K_f is linear in f.
- (T) for a real function K ∈ C^∞(S²) and E ∈ ℝ: {K = E} is the disjoint union of C and −C, where C is a connected closed C^∞ curve and ∇K ≠ 0 on {K = E}. "(T) for (V,E)" means (T) for K_V and E.
- 𝒢_{E,V}: the set of x ∈ S² such that (G1) γ_x∩{K_V = E} consists of exactly four points ±ζ₁, ±ζ₂; (G2) J_i := |derivative of K_V along γ_x at ζ_i| > 0; (G3) J₁ ≠ J₂.
- Lemmas L1–L6 and Proposition P of report A. They are proved there for arbitrary V ∈ C^∞(S²;ℝ); closeness of V to a special potential is not used, the only assumption is (T) for (V,E). Proposition P: if ψ_k are real normalized eigenfunctions with eigenvalues n_k(n_k+1)+tE_k in the n_k-th clusters, n_k → ∞, E_k → E and (T) holds for (V,E), then along a subsequence limsup D(ψ_k)/n_k² ≤ 24π·σ(S²∖𝒢_{E,V}).
- Lemma L9 of report A: N(φ) ≤ D(φ)−1 or N(φ) = 0 for real solutions of −Δφ+Qφ = 0, Q ∈ C^∞, with D(φ) < ∞.

## 2. A criterion that is uniform in t

**Proposition C.** Let V ∈ C^∞(S²;ℝ), 0 < T₀ < ∞, δ > 0, and let W ⊂ ℝ be compact such that for every E ∈ W: (T) holds for (V,E) and 24π·σ(S²∖𝒢_{E,V}) < δ. Let ϑ < (1/4π)σ({K_V ∈ int W}). Then there is n₀, depending on V, T₀, W, δ, ϑ but not on t, such that for all n ≥ n₀ and all t ∈ (0,T₀]
(a) every eigenvalue λ of −Δ+tV in the n-th cluster with (λ−n(n+1))/t ∈ W is δ-poor;
(b) at least ϑ(2n+1) of the eigenvalues of the n-th cluster (with multiplicity) satisfy (λ−n(n+1))/t ∈ W.

*Proof.* Write H_t := −Δ+tV. In report A t was fixed. We go through the proofs and check that all constants can be chosen depending only on V and T₀. Let n > T₀‖V‖_∞ throughout.

**Step 1 (L1).** (i) The proof gives ‖(1−Π_n)ψ‖ ≤ (t‖V‖_∞/n)‖ψ‖ ≤ (T₀‖V‖_∞/n)‖ψ‖ for ψ ∈ 𝓕_n. (ii) (−h²Δ−1)ψ = h²t(E−V)ψ for an eigenfunction ψ; multiplication by t(E−V) is bounded on every H_h^s uniformly for t ∈ (0,T₀], |E| ≤ ‖V‖_∞. So ‖ψ‖_{H_h^s} ≤ C_s and ‖(−h²Δ−1)ψ‖_{H_h^s} ≤ C_sh² with C_s = C_s(V,T₀). (iii) The relation (3.2) of report A, Op_h(v)Π_n = Π_nVΠ_n+O(h), does not contain t. Apply Π_n to the identity in (ii): h²tΠ_n(E−V)ψ = 0. This is an **exact** identity, so one may divide by h²t > 0, however small t is: Π_nVψ = EΠ_nψ. With (i): Π_nVΠ_nψ = EΠ_nψ+O(h), and so ‖(Op_h(v)−E)ψ‖ ≤ Ch with C = C(V,T₀).

**Step 2 (L2).** Let n(n+1)+tE_{n,j}(t), 1 ≤ j ≤ 2n+1, be the eigenvalues of H_t in the n-th cluster. For f(s) = s^m the proof of L2 gives, with A = Op_h(v^m),
  (1/(2n+1))Σ_jf(E_{n,j}(t)) = (1/(2n+1))tr(Π_nA)+O(h),
where by Step 1 the constant in O(h) depends only on V, T₀, m. The first term on the right does not depend on t and tends to (1/4π)∫K_V^m dσ. Approximating continuous f by polynomials uniformly on [−‖V‖_∞,‖V‖_∞] we get for every f ∈ C([−‖V‖_∞,‖V‖_∞])
  (2.1) sup_{0<t≤T₀}|(1/(2n+1))Σ_jf(E_{n,j}(t)) − (1/4π)∫_{S²}f(K_V)dσ| → 0, n → ∞.
Choose f continuous with 0 ≤ f ≤ 1_W and (1/4π)∫f(K_V)dσ > ϑ. Then (2.1) gives (b) for n ≥ n₁, n₁ independent of t.

**Step 3 (Proposition P for variable t).** *Let n_k → ∞, t_k ∈ (0,T₀], let ψ_k be real, ‖ψ_k‖ = 1, H_{t_k}ψ_k = λ_kψ_k, λ_k = n_k(n_k+1)+t_kE_k in the n_k-th cluster, E_k → E, and let (T) hold for (V,E). Then along a subsequence limsup D(ψ_k)/n_k² ≤ 24π·σ(S²∖𝒢_{E,V}).*
The proofs of L3–L6 and P apply; besides L1, which is uniform by Step 1, the number t occurs only at three places.
- L3(b), invariance of the measure ν under the flow of K_V: with B = g(hL₁,hL₂,hL₃), which commutes with Δ exactly, t_k[V,B] = [H_{t_k},B] and therefore t_k⟨[V,B]ψ_k,ψ_k⟩ = 0. This is again an exact identity; divide by t_k > 0. The rest of the proof (multiplication by h^{−1}, limit k → ∞) does not contain t_k.
- L5, the rescaled equation: L_k = Δ_{g(h_k·)}+h_k²(λ_k−t_kV(exp_x(h_ky))). Here h_k²λ_k = 1+h_k²t_kE_k = 1+O(h_k²) and h_k²t_kV = O(h_k²), so the coefficients converge to those of Δ+1 at the same rate.
- P, localization of the Dirichlet integral: h_k²(λ_k+t_k‖V‖_∞+m₀/(rh_k)²) ≤ 3 for k large, because h_k²λ_k → 1 and h_k²t_k → 0.

**Step 4.** Suppose (a) fails for every n₀. Then there are n_k → ∞, t_k ∈ (0,T₀], eigenvalues λ_k = n_k(n_k+1)+t_kE_k of H_{t_k} in the n_k-th cluster with E_k ∈ W, and real normalized eigenfunctions ψ_k for λ_k with D(ψ_k) > δn_k². Pass to a subsequence with E_k → E ∈ W. Step 3 gives, along a further subsequence, limsup D(ψ_k)/n_k² ≤ 24πσ(S²∖𝒢_{E,V}) < δ, a contradiction. ∎

## 3. The potentials V₀^{(N)}

**Lemma M1.** Let Y be a spherical harmonic of degree l. Then K_Y = P_l(0)Y, P_l the Legendre polynomial. P_l(0) ≠ 0 for even l. So for every real even polynomial Q on ℝ³ there is a real polynomial V₀ with K_{V₀} = Q on S², of degree at most deg Q.

*Proof.* Fix ζ ∈ S² and let A be the average of Y over all rotations about the axis ζ. A is a spherical harmonic of degree l, invariant under these rotations, so A(y) = cP_l(y·ζ), and c = A(ζ) = Y(ζ). For y ∈ γ_ζ, A(y) = K_Y(ζ). Thus K_Y(ζ) = P_l(0)Y(ζ). From Σ_lP_l(0)s^l = (1+s²)^{−1/2} we see that P_l(0) ≠ 0 for even l. The restriction of an even polynomial Q to S² is a finite sum ΣY_l of real spherical harmonics of even degrees l ≤ deg Q; put V₀ := ΣP_l(0)^{−1}Y_l. ∎

Let Q_N(ζ) := (ζ₁²−ζ₂²)Σ_{i=0}^{N−1}ζ₃^{2i}, K_N := Q_N|_{S²} and V₀^{(N)} the polynomial from Lemma M1 with K_{V₀^{(N)}} = K_N. On S²∖{±e₃} use the coordinates (φ,ζ₃) ∈ (ℝ/2πℤ)×(−1,1), ζ = (ϱcosφ,ϱsinφ,ζ₃), ϱ² = 1−ζ₃². As ζ₁²−ζ₂² = (1−ζ₃²)cos2φ,

(3.1) K_N = (1−ζ₃^{2N})cos2φ on S²∖{±e₃}, K_N(±e₃) = 0.

(Example N = 2: the mean of x_j⁴ over γ_ζ is (3/8)(1−ζ_j²)², so the mean of (8/3)(x₂⁴−x₁⁴) is (1−ζ₂²)²−(1−ζ₁²)² = (ζ₁²−ζ₂²)(2−ζ₁²−ζ₂²) = (ζ₁²−ζ₂²)(1+ζ₃²) = K₂.)

## 4. Level curves

**Lemma M2.** (i) (T) holds for K_N and every E ∈ (−1,1)∖{0}.
(ii) Let 0 < κ < 1/4 and W_κ := [−1+κ,−κ]∪[κ,1−κ]. There is η₁ = η₁(N,κ) > 0 such that (T) holds for K and every E ∈ W_κ whenever K ∈ C^∞(S²;ℝ) is even and ‖K−K_N‖_{C¹} ≤ η₁.

*Proof.* (i) The rotation by π/2 about e₃ maps K_N to −K_N, so let 0 < E < 1. By (3.1) a point of {K_N = E} has cos2φ > 0, that is |φ| < π/4 or |φ−π| < π/4. In the first sector the equation is ζ₃^{2N} = 1−E/cos2φ, which has a solution iff |φ| ≤ φ_E := ½arccos E. So this part is
  C_E := {(φ,ζ₃) : |φ| ≤ φ_E, ζ₃ = ±(1−E/cos2φ)^{1/(2N)}},
the union of two graphs over [−φ_E,φ_E] with common end points; it is connected and compact. On C_E, ∂_φK_N = −2(1−ζ₃^{2N})sin2φ vanishes only for φ = 0 (because 1−ζ₃^{2N} = E/cos2φ > 0), and there ζ₃^{2N} = 1−E ≠ 0, so ∂_{ζ₃}K_N = −2Nζ₃^{2N−1} ≠ 0. Hence ∇K_N ≠ 0 on C_E and C_E is a connected closed C^∞ curve. The antipodal map is (φ,ζ₃) ↦ (φ+π,−ζ₃) and K_N is even, so the part in the other sector is −C_E.

(ii) By symmetry consider E ∈ [a,b] := [κ,1−κ]; the interval [−1+κ,−κ] is treated in the same way. Let s := κ/2 and M := {a−s ≤ K_N ≤ b+s}. By (i) ∇K_N ≠ 0 on the compact set M, so |∇K_N| ≥ m > 0 on M. Let Z be a C^∞ vector field on S² with Z(−ζ) = −Z(ζ) that equals ∇K_N/|∇K_N|² near M (∇K_N is odd; use an even cut-off), and let g_τ be its flow. Along the flow K_N grows with speed 1 as long as the point is in M. So
  Ψ : {K_N = a}×[a−s,b+s] → M, Ψ(p,E') := g_{E'−a}(p), K_N(Ψ(p,E')) = E',
is a diffeomorphism (the inverse follows the flow for the time a−K_N(ζ)), and Ψ(−p,E') = −Ψ(p,E'). Let η₁ := min{s/2,m/2} and ‖K−K_N‖_{C¹} ≤ η₁. Then
  (d/dE')K(Ψ(p,E')) = ∇K·Z = 1+∇(K−K_N)·∇K_N/|∇K_N|² ≥ 1−η₁/m ≥ ½, |K(Ψ(p,E'))−E'| ≤ η₁ < s.
So for E ∈ [a,b] and every p there is exactly one e(p) ∈ [a−s,b+s] with K(Ψ(p,e(p))) = E; e is C^∞ by the implicit function theorem (e(p) lies in the open interval) and e(−p) = e(p), as K is even. Every ζ with K(ζ) = E satisfies |K_N(ζ)−E| ≤ η₁ < s, so ζ ∈ M. Therefore {K = E} = {Ψ(p,e(p)) : p ∈ C_a}∪{Ψ(p,e(p)) : p ∈ −C_a} = C∪(−C) with C connected and compact, C∩(−C) = ∅ because Ψ is injective, and ∇K·Z ≥ ½ on {K = E}, so ∇K ≠ 0 there. ∎

## 5. Great circles, and the proof of Theorem B

Let 0 < r < 1, S_r := {ζ ∈ S² : ζ₁²+ζ₂² ≥ r²}, K_∞ := cos2φ (C^∞ near S_r). For a function K near S_r let ‖K‖_{C¹(S_r)} := max_{S_r}|K|+max_{S_r}|∇K|. For 0 < κ < 1/4 let
  𝒦_{r,κ} := {x ∈ S² : |x₃| ≥ r, |x₁x₂| ≥ κ}.

**Lemma M3.** There is η₂ = η₂(r,κ) ∈ (0,κ/2] with the following property. If K ∈ C^∞(S²;ℝ) is even and ‖K−K_∞‖_{C¹(S_r)} ≤ η₂, then for all x ∈ 𝒦_{r,κ} and E ∈ W_κ: γ_x∩{K = E} consists of exactly four points ±ζ₁, ±ζ₂, the derivatives of K along γ_x at these points are ≠ 0, and their moduli J₁ (at ±ζ₁), J₂ (at ±ζ₂) are different.

*Proof.* Let |x₃| ≥ r. For ζ ∈ γ_x, |ζ₃| = |(e₃−x₃x)·ζ| ≤ (1−x₃²)^{1/2}, so ϱ² = 1−ζ₃² ≥ x₃² ≥ r² and γ_x ⊂ S_r. Let θ be an arclength parameter on γ_x and ' = d/dθ. ζ×ζ' = ±x, and its third component is ϱ²φ'. Choose the orientation with
  (5.1) φ' = |x₃|/ϱ² ∈ [r,1/r].
The projection of γ_x to the (ζ₁,ζ₂)-plane is an ellipse around 0 that is traversed once; so φ is a diffeomorphism from γ_x onto ℝ/2πℤ. The point of γ_x with longitude φ satisfies ϱ(x₁cosφ+x₂sinφ)+x₃ζ₃ = 0, hence
  (5.2) 1/ϱ² = 1+ζ₃²/ϱ² = 1+(x₁cosφ+x₂sinφ)²/x₃².

*Number of points.* Let E ∈ W_κ, f₀ := K_∞−E = cos2φ−E and f := K−E on γ_x; so |f−f₀| ≤ η₂, |f'−f₀'| ≤ η₂. Where |f₀| ≤ κ/2 we have |cos2φ| ≤ 1−κ/2, sin²2φ ≥ κ−κ²/4 ≥ κ/2 and |f₀'| = 2|sin2φ|φ' ≥ 2κ₃, κ₃ := r(κ/2)^{1/2}. Let η₂ ≤ min{κ/2,κ₃}. On each quarter {iπ/2 ≤ φ ≤ (i+1)π/2}, i = 0,1,2,3, f₀ is strictly monotone between ±1−E and ∓1−E, and |±1−E| ≥ κ > η₂. So {|f₀| ≤ η₂} is one compact interval I_i in the interior of the quarter; on I_i f is strictly monotone, |f'| ≥ 2κ₃−η₂ ≥ κ₃; outside I_i f has the sign of f₀. Hence f has exactly one zero in each quarter, it lies in I_i, and |f'| ≥ κ₃ there. As K is even and the antipodal map is φ ↦ φ+π, the four zeros are ±ζ₁ (quarters 0 and 2) and ±ζ₂ (quarters 1 and 3).

*The derivatives for K_∞.* The zeros of f₀ in the quarters 0 and 1 are φ = φ_E and φ = π−φ_E with φ_E = ½arccos E, sin2φ_E = (1−E²)^{1/2}. By (5.1), (5.2) the moduli of f₀' there are J_i^∞ = 2(1−E²)^{1/2}|x₃|(1+(x₁cosφ_i+x₂sinφ_i)²/x₃²), i = 1, 2. With c = cosφ_E, s = sinφ_E,
  (5.3) J₁^∞−J₂^∞ = 2(1−E²)^{1/2}|x₃|^{−1}[(x₁c+x₂s)²−(−x₁c+x₂s)²] = 8(1−E²)^{1/2}|x₃|^{−1}x₁x₂cs = 4(1−E²)x₁x₂/|x₃|.
For x ∈ 𝒦_{r,κ} and E ∈ W_κ, 1−E² ≥ 2κ−κ² ≥ κ, so |J₁^∞−J₂^∞| ≥ 4κ².

*Comparison.* The zero θ_i of f and the zero θ_i^∞ of f₀ in the same quarter both lie in I_i, where |f₀'| ≥ 2κ₃. As |f₀(θ_i)| = |f₀(θ_i)−f(θ_i)| ≤ η₂, |θ_i−θ_i^∞| ≤ η₂/(2κ₃). The second derivative of K_∞ along unit speed great circles in S_r is bounded by a constant C_r. So |J_i−J_i^∞| ≤ |f'(θ_i)−f₀'(θ_i^∞)| ≤ η₂+C_rη₂/(2κ₃) = C(r,κ)η₂. If also η₂ ≤ κ²/C(r,κ), then |J₁−J₂| ≥ 4κ²−2κ² > 0. ∎

**Proof of Theorem B⁺.** Let δ ∈ (0,1).

*Choice of the constants.* σ({|x₃| < r}) = 4πr and σ(S²∖S_r) = 4π(1−(1−r²)^{1/2}) ≤ 4πr². Choose first r ∈ (0,1) with 24π·4πr ≤ δ/4 and r² ≤ δ/8. As κ ↓ 0, the sets {x ∈ S² : |x₁x₂| < κ} and {ζ ∈ S²∖{±e₃} : |cos2φ| ≤ 2κ or |cos2φ| ≥ 1−2κ} decrease to null sets. So choose κ ∈ (0,1/4) with 24πσ({|x₁x₂| < κ}) ≤ δ/4 and (1/4π)σ({|cos2φ| ≤ 2κ or |cos2φ| ≥ 1−2κ}) ≤ δ/8. Put W := W_κ and take η₂ = η₂(r,κ) from M3. By (3.1) K_N−K_∞ = −ζ₃^{2N}cos2φ on S_r, where |ζ₃| ≤ q := (1−r²)^{1/2} < 1, |∇ζ₃| ≤ 1 and |∇φ| = 1/ϱ ≤ 1/r. So
  ‖K_N−K_∞‖_{C¹(S_r)} ≤ q^{2N}+2Nq^{2N−1}+2q^{2N}/r → 0, N → ∞.
Choose N with ‖K_N−K_∞‖_{C¹(S_r)} ≤ η₂/2, then η₁ = η₁(N,κ) from M2 and η := min{η₁,η₂/2}. Let V₀ := V₀^{(N)} and 𝒰 := {V ∈ C^∞(S²;ℝ) : ‖V−V₀‖_{C¹} < η}; 𝒰 contains a C²-ball around V₀.

*Verification of the criterion.* Let V ∈ 𝒰. By (1.1) K_V is even, smooth and ‖K_V−K_N‖_{C¹} ≤ ‖V−V₀‖_{C¹} < η. Let E ∈ W. By M2(ii), (T) holds for (V,E). Since ‖K_V−K_∞‖_{C¹(S_r)} ≤ η₂, M3 gives 𝒦_{r,κ} ⊂ 𝒢_{E,V}, so
  24πσ(S²∖𝒢_{E,V}) ≤ 24π[σ({|x₃| < r})+σ({|x₁x₂| < κ})] ≤ δ/2 < δ.
If K_V(ζ) ∉ int W, then |K_V(ζ)| ≤ κ or |K_V(ζ)| ≥ 1−κ; if moreover ζ ∈ S_r, then |cos2φ| ≤ κ+η₂ ≤ 2κ or |cos2φ| ≥ 1−κ−η₂ ≥ 1−2κ. So (1/4π)σ({K_V ∉ int W}) ≤ r²+δ/8 ≤ δ/4.

*Conclusion.* Proposition C with ϑ := 1−δ/2 < 1−δ/4 ≤ (1/4π)σ({K_V ∈ int W}) gives (a) and (b) for all n ≥ n₀(V,T₀) and all t ∈ (0,T₀]. ∎

**Theorem B** follows: V₀ = V₀^{(N)} is a real polynomial, 𝒰 is a C²-neighbourhood of V₀. For V ∈ 𝒰 and t > 0 apply Theorem B⁺ with T₀ = t: for n ≥ n₀(V,t) at least (1−δ/2)(2n+1) ≥ (1−δ)(2n+1) eigenvalues of the n-th cluster are δ-poor. With T₀ = 1 the number n₀ does not depend on t ∈ (0,1]. ∎

## 6. Proof of the Corollary

Let δ ∈ (0,1), let 𝒰 be the C¹-ball of Section 5 for this δ, and 𝒱_δ := ∪_{s>0}s𝒰. Each s𝒰 is a C¹-ball, so 𝒱_δ is non-empty, open in the C¹- and hence in the C²-topology, and t𝒱_δ ⊂ 𝒱_δ for t > 0.

Let V ∈ 𝒱_δ, V = tV' with t > 0, V' ∈ 𝒰, and let (φ_j) be an orthonormal basis of real eigenfunctions of −Δ+V = −Δ+tV', ordered by the eigenvalues. By min–max |λ_j−n(n+1)| ≤ ‖V‖_∞ for n² < j ≤ (n+1)². So for n > ‖V‖_∞ the indices n² < j ≤ (n+1)² are those of the n-th cluster. Let n₁ > ‖V‖_∞ be such that Theorem B holds for V', t and all n ≥ n₁. For n ≥ n₁ at least (1−δ)(2n+1) of these indices have a δ-poor eigenvalue λ_j, and for them, by L9,
  N(φ_j) ≤ D(φ_j) ≤ δn² ≤ δλ_j, since λ_j ≥ n(n+1)−‖V‖_∞ ≥ n².
For J ≥ (n₁+1)² let m := ⌊√J⌋. Then #{j ≤ J : N(φ_j) ≤ δλ_j} ≥ Σ_{n=n₁}^{m−1}(1−δ)(2n+1) = (1−δ)(m²−n₁²), and J < (m+1)². Hence the liminf is ≥ 1−δ. ∎

## 7. The Addition for Theorem 1 of file A

Let δ > 0, d₁ < d₂ < d₃ and let ε₀, ε, W, 𝒰, c be as in Section 9 of report A. For every V ∈ 𝒰 and every E ∈ W it is shown there that (T) holds for (V,E), that 24πσ(S²∖𝒢_{E,V}) ≤ δ/2 < δ ((9.1) of report A with δ' = δ/(48π)), and that (1/4π)σ({K_V ∈ int W}) ≥ 2c ((9.2)). Proposition C with ϑ = c and T₀ = 1 gives n₀(V) such that for all n ≥ n₀(V) and all t ∈ (0,1] at least c(2n+1) eigenvalues of −Δ+tV in the n-th cluster are δ-poor. The same holds with (0,T₀] for every T₀ < ∞. ∎

(There is no uniformity for all t > 0: for t of order n the n-th cluster is not separated from its neighbours.)

## 8. Special cases, degenerate cases, non-triviality

1. **N = 1.** K₁ = ζ₁²−ζ₂² and V₀^{(1)} is a quadratic form. On every γ_x the function K₁ is constant plus a pure second harmonic, so J₁ = J₂ for all x: no point is good. This is the separable case ε = 0 of file A. So N ≥ 2 is needed, and for small δ the proof takes N large.
2. **What is gained compared with Theorem 1.** For the potentials of file A only energies near the saddle value have level curves of length close to 2π (by the Crofton formula the great circles x^⊥ that meet a convex curve C∪(−C) fill the proportion length(C)/2π of all x). For large N the function K_N is flat near the saddles ±e₃, and the level curves for *all* E outside neighbourhoods of 0, ±1 have length close to 2π. This is why the proportion becomes 1−δ.
3. **Excluded energies.** For E = 0 the set {K_N = 0} is a pair of great circles that cross at ±e₃, (T) fails. For E → ±1 the curves C_E and the two waves collapse (φ_E → 0) and J₁−J₂ → 0. These energies carry a proportion ≤ δ/4 of the eigenvalues.
4. **One potential for all δ?** Not claimed and not obtained: S²∖𝒦_{r,κ} contains the belt |x₃| < r, and for a fixed smooth K_V the great circles that pass near ±e₃ see the smoothing of cos2φ. As δ → 0, N → ∞.
5. **The statement is not trivial and not true for all potentials.** For δ > 0.7 the claim holds for every potential, because limsup D/n² ≤ 4/j₀² ≈ 0.69 by the Faber–Krahn argument of Pleijel. For small δ it fails for every V that depends on ζ₃ only: H_t reduces in the sectors e^{±imφ} to singular Sturm–Liouville operators L_m on (−1,1). For n > t‖V‖_∞ and every |m| ≤ n the n-th cluster contains exactly one eigenvalue of L_m, by min–max the one with index n−|m| (counted from 0), so its eigenfunction f has exactly n−|m| zeros. Therefore D(f(ζ₃)cos(mφ)) = 2m(n−m+1) for 1 ≤ m ≤ n, which is > n²/4 for a proportion ≥ 0.70 of the eigenvalues, for every t > 0 and all large n. So Theorem B is a statement about special open sets of potentials.
6. **t → 0.** The uniformity in t ∈ (0,1] says that nothing is lost for t → 0 at fixed n. In fact the limiting case itself is covered by the same proof: if ψ ∈ 𝓗_n is a real spherical harmonic with Π_nVψ = Eψ, then (−h²Δ−1)ψ = 0, L1(iii) follows from (3.2) of report A, ⟨[V,B]ψ,ψ⟩ = E⟨Bψ,ψ⟩−E⟨Bψ,ψ⟩ = 0 since B and B* map 𝓗_n into itself, and the rest is unchanged. So for V ∈ 𝒰 and large n at least (1−δ)(2n+1) elements of an orthonormal eigenbasis of Π_nVΠ_n in 𝓗_n are spherical harmonics with at most δn² nodal domains. (Not used.) The two identities Π_n(E−V)ψ = 0 and ⟨[V,B]ψ,ψ⟩ = 0 are exact for every t > 0; approximate versions with an error O(h) before the division by t would not be enough.
7. **C¹ versus C².** Only first derivatives of V−V₀ are used. Higher derivatives of V enter only n₀.

## 9. Numerical checks (not part of the proof)

Folder `code_blind_B/`; eigenfunctions of Π_nV₀^{(N)}Π_n (the case t → 0, see 8.6).

- `potentials_B.py`: the great-circle mean of the computed V₀^{(N)} equals K_N up to 10⁻¹³ for N = 1, 4, 12, 30.
- `check_waves_B.py`, geometry: random x with |x₃| ≥ 0.3 and E ∈ (0.1,0.9). x^⊥ meets {K_N = E} in exactly four points in 196 of 210 cases for N = 4, in all 206 for N = 30 and all 222 for N = 100. The difference between |J₁−J₂| and 4(1−E²)|x₁x₂/x₃| has median 10⁻⁹ for N = 30 and maximum 10⁻⁴ for N = 100.
- `check_waves_B.py`, waves: fit of the eigenfunctions near 50 random points by the two predicted plane waves, a_i² = 2c_*/(πJ_i), c_* = 1/(2T), without a free constant. For N = 8 the ratios a_i²(fitted)/a_i²(predicted) lie (10%–90% quantiles) in 0.97–1.02 for n = 100, 0.99–1.03 for n = 200, 0.98–1.01 for n = 400 (E ≈ 0.15, 0.5, 0.85), while the predicted a₁²/a₂² varies between 0.44 and 2.1.
- `count_B.py`: D/n² for all eigenfunctions of the cluster with E ≥ 0 (E ↦ −E is a rotation); n = 192: every fourth one.

| n | N | median of D/n² | maximum of D/n² | max D / n |
|---|---|---|---|---|
| 48 | 4 | 0.0200 | 0.0334 | 1.6 |
| 48 | 12 | 0.0215 | 0.0326 | 1.6 |
| 96 | 4 | 0.0105 | 0.0170 | 1.6 |
| 96 | 12 | 0.0104 | 0.0170 | 1.6 |
| 96 | 30 | 0.0106 | 0.0170 | 1.6 |
| 192 | 12 | 0.0053 | 0.0084 | 1.6 |

(Domains on which |φ| < 10⁻⁸max|φ| are omitted, near-crossings are resolved by the bilinear saddle value.) So here D is of order n for *all* eigenfunctions of the cluster, much less than the theorem claims.

- `check_separable.py`: for N = 1 (separable case) and functions even in all coordinates the nodal set consists of i pairs and j = n/2−i pairs of ovals around two different axes with 8ij crossings, and Euler's formula gives D = 8ij+2 for i, j ≥ 1. This is confirmed for n = 24 (up to D = 290 = 0.50n²).

**Erratum to a numerical remark in report A.** The counts for ε = 0 in Sections 11.2 and 12 of report A (D/n² ≈ 0.30–0.35 near the saddle value) are plain pixel counts. They are too low, because pixel connectivity merges domains at crossings that are diagonal to the grid. By the exact formula D = 8ij+2, i+j = n/2, the maximum of D/n² is about 0.50. The qualitative statement (order n² for ε = 0, largest near the saddle value) is unchanged, and no proof uses these numbers.

## 10. Literature and disclosures

*Literature.* I found no publication that contains or implies Theorem B or its Corollary. Closest results:
- J. Jung, S. Zelditch, *Boundedness of the number of nodal domains for eigenfunctions of generic Kaluza–Klein 3-folds*, Ann. Inst. Fourier 70, no. 3 (2020), p. 971 ff., Theorem 1.5 and Corollary 1.6: for generic Kaluza–Klein metrics on non-trivial circle bundles of dimension 3, eigenfunctions of a subsequence of density one have exactly two nodal domains. The mechanism (complex-valued sections, connected nodal sets in dimension 3) is different, and the authors stress that in dimension 2 the only known sequences of eigenfunctions with a bounded number of nodal domains are the special ones of Lewy and Stern.
- G. Rivière, *Local L^p norms of Schrödinger eigenfunctions on S²* (arXiv:2012.08838), and F. Macià, G. Rivière (Comm. Math. Phys. 345 (2016), arXiv:1505.04945; and arXiv:1702.02066) use the mean over great circles for the concentration of eigenfunctions of −Δ+V; they contain no statement about nodal domains (checked).
- The question about small potentials: F. Nazarov, M. Sodin, Proc. ICM 2010 (arXiv:1003.4237), Section 6.5.
Verdict: apparently new; the tools are standard.

*Disclosures.* (1) Web searches for report A were made between about 21:57 and 22:27 PT on 21 December, before the paragraph on web searches was added to the rules (22:35 PT); the route of report A had been saved at 21:47 PT, the full text was written afterwards. (2) For the present report two searches were made at 23:05 PT, after Sections 1–8 had been written down (22:52 PT). (3) In none of these searches a result or a text from a copy of this repository appeared. (4) At 22:43 PT, when I looked up the times of my own searches, I listed a temporary folder of saved outputs on this computer that also contains outputs of other work. I saw only file names and dates (one text search over the folder printed file names only) and opened none of the files of other work.
