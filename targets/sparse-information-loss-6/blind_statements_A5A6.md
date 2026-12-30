Curated by Paata Ivanisvili

# N028, constructor A, fifth part: statements for a blind reconstruction (setting and claims only)

**Setting.** n ≥ 1, m ≥ 2. For f ≥ 0 bounded with bounded support, f ≢ 0, and (x,t) ∈ ℝⁿ×(0,∞) let
 U(x,t) = ∫_{ℝ^{mn}}Πf(y_i)(t²+Σ_{i=1}^m|x−y_i|²)^{−(mn−1)/2}dy, P = −∂_tU > 0, V = −∇_xU, F = (P,V), |DF|² = (∂_tP)²+|∇_xP|²+|D_xV|².
R_j^{(i)} (1 ≤ i ≤ m, 1 ≤ j ≤ n) are the components of the m-linear Riesz transforms, with the kernels (x_j−y_{i,j})|(x−y_1,…,x−y_m)|^{−mn−1}; T(f) = (R_1^{(1)}(f,…,f),…,R_n^{(1)}(f,…,f)). For a cube I let I^* and I^∘ be the cubes with the same centre and the sides 2ℓ(I), (3/2)ℓ(I). ⟨f⟩_I is the mean value.
Sparse operators: A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}Π⟨f_i⟩_R1_R, 𝒮 a Λ-Carleson family of dyadic cubes; norms are taken from L^{mp}(w)×…×L^{mp}(w) to L^p(w). A finite family is ½-thin, if for each of its cubes R the smaller cubes of the family inside R cover at most ½|R|. For w ∈ A_{mp}: σ = w^{−1/(mp−1)}, N_2(w) = max_{i,j}‖R_j^{(i)}‖, p′ = p/(p−1).
A weight σ is η-flat, if |σ(S)−σ(S′)| ≤ ησ(S) for all cubes S, S′ with the same side whose closures meet.

**Claim 1.** For all n ≥ 1, m ≥ 2 there are positive ε_1, K, C, depending only on n and m, such that for every cube I and every bounded f ≥ 0 with f = 0 outside I^*
 ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*}|T(f)|^{1/m}dx+∫_{I^*}f dx+∫∫_𝔅P(x,t)^{1/m}dxdt/t),
 𝔅 = {(x,t): x ∈ I^∘, 0 < t < ℓ(I), t|DF(x,t)| > ε_1P(x,t), |V(x,t)| ≤ KP(x,t)}.

**Claim 2.** For all n ≥ 1, m ≥ 2 there is η_0 = η_0(n,m) > 0 such that for 1 < p < ∞ and every w ∈ A_{mp} with an η_0-flat σ:
(a) Σ_{R∈𝒮,R⊂Q}σ(R) ≤ C max_j‖R_j^{(1)}‖^{1/m}σ(Q) for every finite ½-thin family 𝒮 of dyadic cubes and every dyadic cube Q, C = C(n,m,p);
(b) if p < 2, then for every Λ-Carleson family 𝒮
 ‖A_{𝒮,m}‖ ≤ C[w]_{A_{mp}}^γN_2(w), ‖A_{𝒮,m}‖ ≤ CN_2(w)^β, C = C(n,m,p,Λ),
 γ = max(1/(mp+p′),1/(2mp+p−2)), β = 1+max(1/(m−1+p′),1/(2m)).

---


# N028, constructor A, sixth part: statements for a blind reconstruction (setting and claims only)

**Setting.** n = 3, m = 2. The components of the bilinear Riesz transforms on ℝ³ are R_j^{(i)}, i = 1, 2, j = 1, 2, 3, with the kernels (x_j−y_{i,j})|(x−y_1,x−y_2)|^{−7}. T(f) = (R_1^{(1)}(f,f),R_2^{(1)}(f,f),R_3^{(1)}(f,f)). For a cube I, I^* is the cube with the same centre and twice the side, ⟨f⟩_I the mean value. A_{𝒮,2}(f_1,f_2) = Σ_{R∈𝒮}⟨f_1⟩_R⟨f_2⟩_R1_R for a family 𝒮 of dyadic cubes; 𝒮 is Λ-Carleson, if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all dyadic Q; a finite family is ½-thin, if for each of its cubes R the smaller cubes of the family inside R cover at most ½|R|. Norms are taken from L^{2p}(w)×L^{2p}(w) to L^p(w), 1 < p < ∞, w ∈ A_{2p}, σ = w^{−1/(2p−1)}, p′ = p/(p−1), N_2(w) = max_{i,j}‖R_j^{(i)}‖, [w] = [w]_{A_{2p}}.

**Claim 1.** For every cube I ⊂ ℝ³ and every bounded f ≥ 0 with f = 0 outside I^*: ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*}|T(f)|^{1/2}dx+∫_{I^*}f dx), C an absolute constant.

**Claim 2.** For 1 < p < ∞, w ∈ A_{2p}, every finite ½-thin family 𝒮 of dyadic cubes and every dyadic cube Q: Σ_{R∈𝒮,R⊂Q}σ(R) ≤ C max_j‖R_j^{(1)}‖^{1/2}σ(Q), C = C(p).

**Claim 3.** Let 1 < p < 2, γ = max(1/(2p+p′),1/(5p−2)), β = 1+max(1/(1+p′),1/4). For all w ∈ A_{2p} and all Λ-Carleson families 𝒮: ‖A_{𝒮,2}‖ ≤ C[w]^γN_2(w) and ‖A_{𝒮,2}‖ ≤ CN_2(w)^β, C = C(p,Λ). (γ and β cannot be replaced by smaller numbers; this is part of the first report.)
